# TO_FIX v0.1: what is still left to fix in the Geometry, Granularity and the Collapse, and what the files say is already fixed

Version 0.1, 18 December 2026. An inventory: step 1 of the plan to fix the three objects numerically from particle data. Compiled by a Claude reader. Read only on every source. No web, no Lean run. Nothing here is derived and nothing is judged: each item is listed with the files' own words and their places.

The author's words that set the task, as the brief gives them: "create the fully numerically defined geometry, granularity and collapse"; "We can fix as long as there are parameters to fix. We can never have a rule."; observations are either "Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry."

**Quotations.** Every quotation is copied character for character from the file named with it. Subscripts are written with "_" where the source uses HTML subscripts (the site pages were stripped of their tags before reading). Every number is given at every digit the file prints; nothing here is rounded. Where a file prints "≈" or "about", so does this file.

**States used in the table.**
- **FIXED ON FILE**: a file gives the value (copied at every digit, with its unit) and says what fixed it (quoted).
- **NOT FIXED**: a file says the item is not fixed (or "free", "open", "undetermined", "not yet understood what fixes it").
- **NOT STATED ON FILE**: a file says no file states it; or, where marked "(this reader)", no file read here states it.
- **FILES DISAGREE**: two files (or two pages) give different values, states or choices; each version is given.
- The object files of 2 December have two more states, kept in their own words: **FREE BY RESULT** (a combination no reading fixes) and **pointer** rows ("held by …"), which are listed once, at their home.

**Short names of the sources.**
- GEOM = `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.3.md` (items N…, S…; "§11" = its section 11, "What no file states").
- P2 = `engine_no_textbook\trial1\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md` (items M…).
- SW = `engine_no_textbook\trial1\premise_standing_wave\STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.3.md` (items N…).
- OG, OR, OC = `theory_repo\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, `OBJECT_GRANULARITY_v0.3_candidate.md`, `OBJECT_COLLAPSE_v0.3_candidate.md` (rows of their Layer 3 tables; "l." = line).
- ROOTS = `engine_no_textbook\data\roots.json` (rows by id).
- AN = `LEAN\patterns\reports\unified\axioms_premises\ANCHORS_v0.2.md`; AC2 = `theory_repo\library\ANCHORS_candidate2.json`; CONST = `doc6\reference\CONSTANTS.md`.
- The site: repository `SITES\yang-mass-gap`, HEAD 0e90ef7 (18 December 2026, 07:49 −08:00). Line numbers are those of the HTML source. Pages: **2.5** `docs\the-quark-test\the-quark-test.html`; **2.6** `docs\reconstructing-a-quark\reconstructing-a-quark.html`; **4.0** `docs\particle-reconstruction\index.html`; **4.1** `…\Particle-Reconstruction.html`; **4.2** `…\Particle-Constraints.html`; **4.3** `…\Lepton-Frequencies-and-Lengths.html`; **4.4** `…\Six-Quarks.html`; **4.5** `…\Bosons-and-the-Higgs.html`; **4.6** `…\Standard-Model-Reconstruction.html`; **Inputs.json** `…\particle-reconstruction\Inputs.json`; **5.0** to **5.8** `docs\from-quarks-to-new-particles\` (index, Combining-Quarks, Same-Quarks-Different-Particles, Reconstructing-a-Resonance, Overlap-and-Mass, Doubly-Charmed-Baryons, Exotic-Hadrons, Internal-Excitations, The-Spin-Partner-Test); **L2M** `docs\yang-mills-bridge\length-to-mass.html` (8.15 to 8.20); **TRF** `docs\three-resonant-frequencies\three-resonant-frequencies.html`; **9.2, 9.3, 9.4, 9.9, 9.10** `docs\three-objects\02-object-geometry.html`, `03-object-granularity.html`, `04-object-collapse.html`, `09-collapse-minimum-step.html`, `10-granularity-the-grain.html`. Pages that GEOM quotes but this reader did not open (dimensions = `docs\yang-mills-bridge\dimensions.html`; 9.1 = `docs\three-objects\01-objects-framework.html`) are cited through GEOM.

**The decision of 18 December.** GEOM S3: the author's message msg_2159, whole: "1.", choosing "The site's 16: x, y, z, ct and 12 internal directions (1 charge, 3 spin, 8 colour), with flavour, inertia and the two couplings carried without coordinates of their own." The seven internal spaces (13 dimensions) of the object files of 2 December are superseded for the internal spaces; their internal constants stand in section 1.7. The Granularity and Collapse object files are also written space by space on those seven spaces; their per-space rows stand in compact tables in 1.4 and 1.5, marked so.

---

## 1. The table of everything to fix

Columns: ID · what it is, in the file's words, and its symbol · kind · where it enters · state · the observation a file names to TEST it.

### 1.1 The Geometry: space and time (F-GEO)

| ID | What it is (file's words; symbol) | Kind | Where it enters | State | Test named on file |
|---|---|---|---|---|---|
| F-GEO-01 | "dimension (choice)" of space | a number | OG M3-a (l.435); GEOM N1a | FIXED ON FILE: "3, exact (A1; CB-0's ℝ³)" | none |
| F-GEO-02 | "dimension (choice)" of time | a number | OG 1-a (l.454) | FIXED ON FILE: "1, exact (A1; CB-0's t ∈ ℝ)" | none |
| F-GEO-03 | "topology (choice)" of the events E | a choice | OG M3-b (l.436); GEOM N1c, N3b, §11 item 1 | NOT FIXED: OG "on file only as the stand-ins ℝ³ (CB-0, draft) and `Fin 3 → ℝ`"; "It is not yet understood what fixes it: nothing on file names an observation." GEOM §11 item 1: "NOT STATED ON FILE: the topology, the smooth structure and the orientation of E." GEOM's own proofs take "the **chart premise**" (N3b), "NOT STATED ON FILE (section 11, item 1)" | none |
| F-GEO-04 | "smooth structure (choice)" | a choice | OG M3-c (l.437); GEOM §11 item 1 | NOT FIXED: "SA-2 gives regularity only "where a step names it"; Lean's derivatives use ℝ's standard structure, not stated as physics"; "Not yet understood what fixes it." | none |
| F-GEO-05 | "orientation (choice)" | a choice | OG M3-d (l.438); GEOM §11 item 1 | NOT FIXED: OG "no statement on file"; GEOM "That chart also gives E an orientation, the one of its coordinate order; no file chooses it as a premise." | none |
| F-GEO-06 | "an order of t (choice)" | a choice | OG 1-e (l.458) | NOT FIXED: "CB-0 uses "no order on t""; "Not yet understood whether one is needed or what would fix it. Nothing on file rests on it." | none |
| F-GEO-07 | "signature of A1's "3,1" beyond one event (choice)" | a choice | OG 1-b (l.455); GEOM §11 item 2 | NOT FIXED beyond the class of arrangements that do not change in time. On that class OG: "central result 14 (`still_metric_curvature`, `clock_curv`; REV-9: GENERAL for arrangements that do not change in time) gives ĝ = −C²f²dT² + h with h positive definite, so one time direction and three distance directions wherever f > 0". GEOM item 2: "Beyond it: none." | OG: "Not to be settled from general relativity's one metric (RC-10)." |
| F-GEO-08 | "κ at one event (number)" | a number | OG 1-c (l.456) | FIXED ON FILE: "κ = 1/C² > 0 (SR-L5, SR-L6, SR-L11 with O-MOTION, OBSERVED; registry 3.2, `hκc`)". ROOTS OC-45 (O-MOTION) fixes "The sign κ > 0, not its value" | none |
| F-GEO-09 | "far normalization (convention)" | a convention | OG 1-g (l.460) | FIXED ON FILE: "f → 1 far away (`FarNormalized`, SA-7, DEFINITION)". AN l.97: "Not an anchor: the far normalization f → 1 (`FarNormalized`). It is a choice of unit" | none |
| F-GEO-10 | "scale λ of a moving frame's clocks and rulers (number)" | a number | OG 1-h (l.461) | FIXED ON FILE: "λ = 1, by L-7 with L-4 (`scale_closed_by_unmarked`); the alternative closure, one Planck's action in both frames (SR-L26)" | AN-1 (ROOTS): "SR-L26: ħ read in two frames in relative motion tests the scale λ = 1, not ħ's value." |
| F-GEO-11 | "power n in the count 𝓜/fⁿ (number)" | a number | OG 1-i (l.462) | FIXED ON FILE: "n = 1, by A3 (`update_power_forces_one`, `countCloses_power_iff`)" | SURF (AN-5): "At L/R = 0.3445 it is 20.8% for n = 0 against 23.5% for n = 1 (`redshift_fixes_power`). Not yet made." |
| F-GEO-12 | "one-body clock (function)" f(r); with it the "one-body radial ruler (function)" B(r) | a function | OG 1-j (l.463), M3-f (l.440) | FIXED ON FILE: "f(r) = √(1 − L/r), r > L (OB-6)"; "B(r) = 1/√(1 − L/r), r > L"; "The local factor: w = 1/f, f = √(1 − L/r) for r > L" (given L: F-GEO-14) | Tested (OG 1-j): "Pound and Rebka 1960, −(5.13 ± 0.51) × 10⁻¹⁵ over two-way 148 ft = 45.1104 m; Chou 2010, (4.1 ± 1.6) × 10⁻¹⁷ over 33 cm; Bothwell 2022, −9.8 (2.3) × 10⁻²⁰ per mm"; with "w = g = 9.796 m/s² at every step of each path (the one value on file, Bothwell et al.'s, “rounding to 4 digits”"; "The readings lie 0.4180057899620224539760689874228447977570, 0.3144740104978679387456974869556406343762 and 0.4780521517831505050336457807178721207771 standard errors from them"; "they do not decide between the accounts" |
| F-GEO-13 | "rulers between bodies (function); with them, the odds' local factor for several bodies and for the other forces" | a function | OG M3-g (l.441); OC M-4 (pointer) | NOT FIXED beyond the class of arrangements that do not change in time; on that class OG: "the rulers between any places of N bodies of any arrangement by the bridge of central result 13 (iii) (`bridge_between_two_places` …), h from the integral of f · dr"; "for an arrangement that changes in time, a derivation task … not carried yet" | "TWO, not yet made"; "electric, AN-6, to register; strong and weak, not yet understood what fixes it" |
| F-GEO-14 | "L of a named body (number)", L = 2G𝓜/C² | a number per body | OG 1-k (l.464); AN-5; CONST §3.3 | NOT FIXED on file: "no number for a named body is on file". Anchor named, AN-5: "Newton's law far from the body (L1): orbits far away. Named from memory: the period and radius of an orbit give G𝓜." CONST §3.3: "G·𝓜_inside(S) = lim_{a → ∞} 4π² a³ / T(a)²"; "No value for a chosen arrangement is carried." | SURF (as F-GEO-11) |
| F-GEO-15 | "placement ι_{a,T} of internal points (function per preparation)" | a function | OG M3-h (l.442); GEO-M3-4 | NOT FIXED: "none on file" | none named; OG quotes "Resolve external positions or moments at independently identified internal nodes, phases or orientations" (IIG Appendix D) |
| F-GEO-16 | how the internal space stands over each event: the product E × G/H | a choice | GEOM §11 item 3; N2b, N3a, N7 | NOT STATED ON FILE, in part: "Not stated, in the source files (v0.2): the product as a premise of the Geometry rather than of the site's wave equation. This file itself takes the product as a MODEL PREMISE (N2b, N3a, N7)." | none |
| F-GEO-17 | "a metric on E × G/H that joins the internal directions to the four directions of E, or says that there is none" | a table (a metric) | GEOM §11 item 8; item 5 | NOT STATED ON FILE. GEOM quotes 9.2 line 428: "The projection fixes no angle between spaces." | none |
| F-GEO-18 | "whether the internal Geometry is the same at every event" | a choice | GEOM §11 item 4; OG X-m (l.629) | NOT STATED ON FILE (GEOM: "That the metric (R_S, R_C, R_E, or the 56 numbers of N15a) is the same at every event is not stated as a premise."). OG X-m, "whether a Form's metric or constants vary with x beyond F_G": NOT FIXED, "Not yet understood what fixes it" | none |
| F-GEO-19 | the dimension 16 of the Geometry E × G/H | a number | GEOM N3b, N5b | FIXED ON FILE as mathematics on the chart premise: "Then E × G/H has dimension 4 + 12 = 16." The chart premise: NOT STATED ON FILE (F-GEO-03) | none |
| F-GEO-20 | the time T across separated bodies ("the at-once moment") | a convention or function | OG 1-l (pointer) | held by the Collapse: F-COL-12 | — |

### 1.2 The Geometry: the internal space (F-INT)

| ID | What it is (file's words; symbol) | Kind | Where it enters | State | Test named on file |
|---|---|---|---|---|---|
| F-INT-01 | the covering group and the identification: "G = SU(2) × SU(3) × U(1)", "h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1) and h₂ = (I₂, ζI₃, ζ). H = ⟨h₁, h₂⟩", ζ = exp(2πi/3) | a choice | GEOM §0, S3, N2b, N3a, N9a | FIXED ON FILE by the author's decision of 18 December (msg_2159, "1."; GEOM S3). GEOM: "The option's words give the dimensions 1, 3 and 8; they do not name the group H or the quotient G/H. Those come from the site's pages (S7 to S10)". |H| = 9 (N9d, MATHEMATICS). Site 4.1 l.274: "The choice of H supplies three copies… We chose the subgroup before counting." | 4.2 l.352, l.356: among "K = H or K = ⟨h₁h₂^z⟩, z = 0, 1, 2", "Requiring the absence of even a single specified exotic label, a spin-one colour singlet of charge e/3, selects H uniquely from this list." |
| F-INT-02 | the dimension of G/H | a number | GEOM N5a, N9f | FIXED ON FILE (MATHEMATICS): "dim G/H = dim G = 12" | none |
| F-INT-03 | the metric on G/H: which member of the family that left multiplication keeps, "1 + 10·11/2 = 1 + 55 = 56 real numbers" | a table (an inner product on 𝔤) | GEOM N15a, N15c, §11 "items labelled NOT FIXED" | NOT FIXED (GEOM N15c: "Which metric of the family N15a is the Geometry's."), and FILES DISAGREE: the site uses an "orthogonal product metric with three lengths" (dimensions l.228; 4.3 l.267), "a scalar product metric with equal reference radii R" (9.2 l.398), "Y = (0, D, m/2), M = αI₁₂ + YY^T" (4.1 l.290–291), "R²M = I₁₂ + yyᵀ, where y has spin entries (0, 0, 1), eight colour entries all equal to 1 and electric entry ⅓" (4.3 l.340), "(12/73)I₁₂ + YY^T, Y = (0, diag(−1, 0, 1), ½)" (4.2 l.482), "Fix the orthogonal quotient metric" (L2M l.314) | 4.1 l.227: "A triangle test proves that every invariant metric on this space fails the joint fit under the scalar Laplacian wave law, however the two sets of eigenvectors are oriented." 9.2 l.402: "Even a general invariant metric in the scalar test fails the two fitted quark spectra together." |
| F-INT-04 | R_S, R_C, R_E, "lengths per generator radian" | three numbers | GEOM N13a, N15d | NOT FIXED (GEOM N15d: "Nothing on file fixes the three lengths from an anchor."). Values printed on the site: dimensions l.235 (as GEOM quotes it) "At v = c, a hypothetical 10 meV neutral partner fixes R_S ≈ 17.1 μm per radian. The electron then gives R_E ≈ 1.16 pm per radian." and "Their frequencies leave v/R_C undetermined"; 4.3 l.564 "For v = c and E₀ = 10 meV it gives R_S ≈ 17.1 μm per radian. The three alternatives for R_E are approximately 1.16 pm, 5.60 fm and 0.333 fm per radian respectively."; 4.3 l.487 "at least 1.158 pm per radian for the electric direction" and "at least 9.866 μm per radian along the spin axis" | 4.3 l.564: "One common radius cannot take all three values. In this example the colour radius is unmeasurable with leptons alone." 4.3 l.565: "To obtain lengths in metres we must independently fix a speed, or supply a calibrated length." L2M l.302: "would also require an independent value for the colour length and speed." |
| F-INT-05 | the numbers of Article 4.1's metric: α, p, q, m | numbers | GEOM N15b; 4.1 l.287–294 | FIXED ON FILE (site 4.1, by a fit to the up-type values): "Set α = 12/73 to make this one." (l.287); "p = √(506² − 1), q = √(140,098² − 1)" (l.288); "m = (p + q)/3" (l.290); target "the rounded triple (1, 506, 140,098)" from "(1, 505.6911, 140,097.5610)" (l.240); "Two input ratios have fixed two continuous parameters." (l.294). GEOM N15b gives exactly "YᵀY = … = (961757576262 − 46·√5025314059104105)/36" | TESTED on the down-type values, 4.1 l.306: "The predicted highest-to-lowest down ratio is 1.00725. The comparison gives 1,037.78." Untested predictions, 4.2 l.446: "√(109/73) ≈ 1.222", "√(24/73) ≈ 0.573. Neither number was fitted." |
| F-INT-06 | v, "the internal wave speed"; SPEED-C, "v_a = C for an internal speed (relation)" | a number | GEOM N13a (with R's); OG X-l (l.628); site | NOT FIXED: OG X-l "a HINT (msg_860), a named hypothesis (`SpeedC`)". Site: examples use "v = c" (4.3 l.487, 564, 757); "the common wave speed absorbed into the units" (4.1 l.279); "Assume c and v are fixed positive speeds" (L2M l.323); "a common internal wave speed v_int" with no value (4.5 l.241) | OG X-l: "an internal speed registered on the same rulers and clock as C (SPEED-3 A-MEASURE; DO-12)" |
| F-INT-07 | "The values and the kind of the wave" V | a choice among four | GEOM N17d | NOT FIXED, and FILES DISAGREE: "real (a, its first sentence); complex (b …); a χ-twisted complex function on G (c); a complex one-form with a twist (d). The site uses each in a different place, and S3 does not choose." | none |
| F-INT-08 | the return phase of each wave, χ : H → U(1) ("whether the wave is unchanged on every return (χ = 1) or twisted") | a choice among nine (GEOM N17b: χ(h₁) = x, χ(h₂) = y with x³ = y³ = 1) | GEOM N17a–N17c, §11 item 7 | NOT STATED ON FILE (GEOM §11 item 7). Site choices: quark scalar F "unchanged on both returns" and lepton one-form β "multiplied by ζ⁻¹ on h₁" (9.2 l.345; 4.6 l.270–271: "R_h₁* F = F, R_h₁* β = ζ⁻¹β"); 4.3 l.300 "F(gh₁) = ζ⁻¹F(g) and F(gh₂) = F(g)"; 4.6 l.274 "Choosing these paths, these fields and this definition is a model premise." | none |
| F-INT-09 | which closed paths of G/H the wave must close on (the trip domain Λ) | a set | GEOM §11 item 7; SW N9a | NOT FIXED: see F-GRN-03 | — |
| F-INT-10 | the winding n and the labels j, k, (a,b) given to each particle | discrete labels | GEOM N18b, N27b; site | FIXED ON FILE (site), by the two returns and a minimum, no particle data: 4.4 l.237 "This fixes k = −1 and permits every n = −1 + 3r with integer r."; 4.4 l.241 "This forces r = 0. The lower and upper waves have weights −1 and +2, hence charges −⅓ and +⅔ in units of e. … This comparison uses no mass data."; 4.3 l.612 "the three charged leptons have n = −3 and the three neutrinos have n = 0"; 4.6 l.311 "No measured mass, electric root or preferred colour representation entered."; 9.2 l.361 "The minimization is an extra selection rule." | 2.6 §01 and §03: "Put the measured electric charges of the up and down quarks in a sealed envelope." … "We can open the envelope. The results agree with the standard up-type and down-type assignments. [1]" |
| F-INT-11 | the unit of the electric label, "n = 3Q/e" | a convention | GEOM S2 DIFFERENCE (5); site | FIXED ON FILE (site, by convention): 4.2 l.257 "We adopt n = 3Q/e, where e is the positive elementary charge. This convention fixes the unit and sign of the circle generator."; 2.5 §04 "That normalisation is a choice."; 2.6 §03 "The factor three in n = 3Q is a choice of units." | none |
| F-INT-12 | which quantity the U(1) circle carries: electric charge or hypercharge | a choice of two | GEOM S7–S9 (site 9.1/9.2 "U(1)_electric", "U(1)_charge"); 2.5; 2.6 | FILES DISAGREE: 2.6 §02 "use the abelian circle for the integer hypercharge weight y in the unbroken theory. … It is a modelling choice about the common geometry."; 2.5 §04 an electric circle, "QY_n = (n/3)Y_n"; 2.6's own second route: "Replace the hypercharge circle by an electric angle φ" (§03) | none |
| F-INT-13 | the normalization of the generators, "2 tr(T_iT_j) = δ_ij" | a convention | GEOM N13a, DIFFERENCE (4) under S13–S15 | FILES DISAGREE: GEOM N13a takes "The electric direction is the generator i itself, with θ in radians, as Article 4.1 line 279 / 92 has it ("give the electric angle unit weight")"; read literally, S14 "gives the generator 1/√2 … and the harmonic e^{inθ} the term n²/(2R_E²)"; L2M l.466 "For the fundamental SU(3) representation this metric is one sixth of the previous metric" | none |
| F-INT-14 | the equation the wave obeys on G/H, and the identification of an internal frequency with a rest energy | a function | GEOM S1, S16 DIFFERENCE ("That equation is not part of the Geometry"); site | NOT FIXED on the site's own words, and FILES DISAGREE (the pages use different equations): 4.1 l.279 "Adopt the free scalar equation ∂_t²f + ℒf = 0"; 4.3 l.249 "Equating that frequency to a geometric vibration with common speed is one trial law."; 4.3 Hodge, rough, "A dδ + Bδd", directional and three-scalar forms (l.405–808); 4.4 l.299 "K = 𝒟^†𝒟"; 4.4 l.377 "K_Λ = 𝒟^†𝒟 + Λ²P"; 4.6 l.335 "𝒮 Ψ = (A + B + D) Ψ = 0"; 4.6 l.776–798 a fourth-order equation; L2M l.249 "mc² = ℏω₀" | 4.1 and 4.2: down values (F-INT-05); 4.5 l.257: "approximately −1,857 GeV². The sign rules out this common free scalar law"; 4.3 l.453–455: "f_highest / f_middle ≤ √(37/7) ≈ 2.299 (rough law)" against "f_τ / f_μ ≈ 16.82 (charged data)" |
| F-INT-15 | the quark stiffness matrices "A = diag(a₁, a₂, a₃)", "B = V diag(b₁, b₂, b₃) V^†" | tables | 4.4 l.286–309 | FIXED ON FILE (site 4.4, by a fit): "For the running-parameter comparison take them proportional to the six X values at the same scale." (l.286); "Taking V to be the Cabibbo–Kobayashi–Maskawa (CKM) matrix fits the complex overlap, including its phase." (l.308); "B₁₃/E_∗ ≈ 19.65694 − 47.83528i" (l.309) | 4.4 l.331–333: "J … ≈ 3.2063 × 10^−5"; "Table 2 separately reports J = (3.23 ± 0.08) × 10^−5. The calculation lies within that interval. This is a check on the fitted parameters and conventions." |
| F-INT-16 | the common energy unit E_∗ (4.4) and the conversion κ (4.1) | a number | 4.4 l.266; 4.1 l.240, l.341 | NOT FIXED (no value printed): 4.4 "the same positive energy unit E_∗ for all six"; 4.1 "Set κ = 1 so that frequencies are expressed in X units." | none |
| F-INT-17 | Λ, "one additional energy scale Λ > 0" | a number | 4.4 l.375–382 | NOT FIXED: "Choose Λ above four fifths of the heaviest fitted energy." "Its separation is adjustable." | none |
| F-INT-18 | the lepton constants: ρ, X, Y ("directional stiffness") and γ, X, Y, V ("three scalars") | numbers and tables | 4.3 l.779–808 | FIXED ON FILE (site 4.3, by a fit to six energies and a mixing matrix): "Y = U†(C − N)U, X = U†N U" (l.784–785); "Taking V to be the observed mixing matrix thus reproduces the relative basis by construction." (l.786); script "rho=D('1e-5')"; "X = V diag(x₁², x₂², x₃²) V†," (l.804) | 4.3 l.792: "an additional spin-3/2 charged wave within 7.83 × 10⁻⁶ eV of each fitted charged energy"; l.807: "within 3.92 × 10⁻⁶ eV"; l.808: "It explains neither their values nor the visibility of the extra waves." |
| F-INT-19 | the lengths on the lepton directions Y: "a, b and c₀ are positive lengths per radian and η is real" | numbers | 4.3 l.399–407 | NOT FIXED (no values): "Changing the lengths cannot fix either problem." (l.406) | 4.3 l.406: "Two charged leptons would have identical masses." |
| F-INT-20 | the mixing matrix on the copy index, "an invertible complex 3 × 3 matrix" (unitary for orthonormal bases) | a table | GEOM N27c, N27d | NOT FIXED (GEOM N27d: "No file fixes the entries of the mixing matrix, or the two bases, from the Geometry."; 9.2 l.402 "Their numerical mixing and the energies are inputs."). Site takes data: 4.4 l.316–318 "θ_12 … 0.22704 ± 0.00082 \| θ_23 … 0.04275 ± 0.00042 \| θ_13 … 0.00377 ± 0.00008 \| δ … 1.139 ± 0.023" (Antusch, Hinze and Saad, Table 2); NuFIT 6.1 for the leptons (4.3 l.693; 4.6 l.543) | the J check in F-INT-15 |
| F-INT-21 | "How many copies the Geometry has" | a number | GEOM N27e | NOT STATED ON FILE: "no file states one number of copies for the Geometry as a whole." Site: three per charge (4.1 l.274; 4.6 l.327); 4.3 l.244 "Permit a response along colour … the count rises from three to eleven."; 4.3 table l.816–820 gives 0, 1, 11, 3, 3 by wave kind | 4.5 l.403: "If all eleven were light neutrinos with full weak coupling, they would produce over three times the measured invisible width." |
| F-INT-22 | the definition of "elementary": "the lowest compatible joint internal harmonics" | a choice | site 4.3 l.245; 4.6 l.236; 4.2 l.496 | FIXED ON FILE (site) as "a model premise" (4.2 l.496: "Requiring all three and keeping the complete minimizing space is a model premise.") | none |
| F-INT-23 | the lepton orientation and the chirality sign | choices | 4.6 l.374, l.431–433 | FIXED ON FILE (site 4.6): "r₋ = 3, r₊ = 0" (l.374), from the mixed anomaly; the sign s by data: "The H1 measurement, Table 12, gives electron–proton cross sections of 66.5 and 33.7 picobarns at polarizations −0.258 and +0.360 with the same cuts." (l.431) "Measured ratio ≈ 1.97 Left ≈ 1.97 Right ≈ 0.55." (l.432) "Its orientation is an observation." (l.433) | 4.6 l.412: "This independent test holds the observed lepton charges fixed." |
| F-INT-24 | the neutrino option (Dirac or Majorana), the ordering and the lightest energy | choices and a number | 4.6 l.527, l.543; Inputs.json; 4.3 l.672–685 | FIXED ON FILE (site, by choice): "Choose the Dirac neutrino option here." (4.6 l.527); "choose normal ordering and a lightest rest energy 10 meV" … "The lightest value and ordering are choices." (4.6 l.543); Inputs.json "assumptions": "Dirac, normal ordering, lightest mass chosen", "m1_eV": 0.01. FILES DISAGREE: 4.0 l.370 "Try the two possible orderings."; 4.3 keeps NO and IO throughout | 4.3 l.716: "Effective beta endpoint energy 13.39 meV. Below the 450 meV comparison limit." |
| F-INT-25 | "The response of the whole" (inertia) as mathematics | — | GEOM N27f, N18c, §11 item 10 | NOT STATED ON FILE: "what "the whole" is, as a set of waves or of points, and what responds to what." | none |
| F-INT-26 | mathematics of the Geometry for the last two attributes of A2's earlier list ("require response laws", 9.1 l.328) | — | GEOM N18c, §11 item 10 | NOT STATED ON FILE | none |
| F-INT-27 | a mathematical meaning of "encoded" (A2) and of "carried by" (the approved A2) | definitions | GEOM §11 item 9; N26c | NOT STATED ON FILE | none |
| F-INT-28 | the first colour frequency "ω₀ = √3 v/R_C" and the length "ℓ₀ = c/ω₀ = cR_C/(√3 v)" | numbers | L2M l.317, l.408–409 | NOT FIXED (no value printed): "Let ω₀ > 0 be a proposed lower rest frequency fixed by the internal geometry." (l.408); "Choosing R_C afterwards to reproduce a measured gap would make the match automatic." (l.531) | L2M l.531: "The test becomes predictive when the scale and a lower bound for the rate both have independent derivations." |
| F-INT-29 | the constants the site takes for the interaction between waves: v, g, g′, λ (tree level), g_s, the Yukawa matrices | numbers | 4.5 l.363–374; 4.6 l.538–542 | FIXED ON FILE (site, from data): "v = (√2 G_F)^−½ = 246.2197 GeV", "g = 2m_W/v = 0.65277", "g′ = 2√(m_Z² − m_W²)/v = 0.35005", "λ = m_H²/(2v²) = 0.12914" (4.5 l.369–372); "α_s = 0.1180 ± 0.0009 gives g_s = √(4πα_s) ≈ 1.218" (4.5 l.374); "10⁶Y_u = diag(6.15, 3110, 861600), 10⁶Y_d = V_CKM diag(13.5, 268, 14010), 10⁶Y_e = diag(2.8227, 594.65, 10101)" (4.6 l.539–541). 4.5 l.315: "This is an additional physical law." | 4.5 l.383: "Three give 497.65 MeV and four would give 663.54 MeV. The PDG summary table gives 499.3 ± 1.5 MeV for the invisible width."; l.390: "giving 0.2109. The tabulated value is 0.1515 ± 0.0019." |

### 1.3 The sum over paths (F-PTH)

| ID | What it is (file's words; symbol) | Kind | Where it enters | State | Test named on file |
|---|---|---|---|---|---|
| F-PTH-01 | Ω, "a finite nonempty set: the points"; at Level 3 "a finite set of pairs (event, internal point)" | a set | P2 §0; GEOM N24c, N24d, §11 item 11 | NOT STATED ON FILE (GEOM N24d: "A finite set of points of G/H, and a step table on E × G/H, for that file's Level 3. Looked for in: the site pages read for this file, and the premise-2 file.") | none |
| F-PTH-02 | U, "the step table: U(ω′, ω) is what one step from ω to ω′ adds", on E × G/H | a table | P2 §0, M3a–M3c; GEOM N24d | NOT STATED ON FILE (as F-PTH-01) | none |
| F-PTH-03 | ι, "the coordinates"; at Level 3 "the four coordinates of the event and the internal coordinates" | a set | P2 §0; GEOM N5c | NOT STATED ON FILE (this reader) for the internal coordinates. GEOM N5c: "There is no homeomorphism from G/H onto an open subset of ℝ¹²"; "So the "twelve internal coordinates" are coordinates on parts of G/H." | none |
| F-PTH-04 | ℏ, "a real constant" (ℏ > 0) in the phase of a path | a number | P2 §0, M3f | P2 gives no value; the value on file is AN-1's ħ (F-UNI-01) | as F-UNI-01 |
| F-PTH-05 | τ_i, the turn factors of the place coordinates, "τ_i = ρ_i·e^{iθ_i} with size ρ_i ≥ 0 and phase θ_i" | numbers | P2 M5a, M5b | NOT FIXED (M5b: "The numbers τ_i. In the tested formula (M3f) there is no separate turn factor: it is M5a with τ_i = 1 for the place coordinates, and what a turn in a place coordinate adds is inside the measured tables K.") | P2 S5 DIFFERENCE: "it does not show that another τ would disagree." |
| F-PTH-06 | τ_t, the turn factor in t | a number | P2 M5b, M11c | NOT FIXED: "For i = t nothing on file fixes τ_t." | P2 M11c: "for N = 2, G_2^τ((a, 0), (a, 0)) = τ/2, so the complex value of the wave back at step 0 after two steps fixes τ (its size alone fixes only the size of τ: τ = 1 and τ = −1 give the same size)"; "The complex values of the wave over the steps of t can fix τ, and do at N = 2." |
| F-PTH-07 | τ_i for the internal coordinates | numbers | P2 M5a ("Given τ_i ∈ ℂ for i ∈ ι") | NOT FIXED (M5b names "The numbers τ_i"; no file read here gives one for an internal coordinate) | none |
| F-PTH-08 | the step back in t: V⁻¹ (M16a) or V (M16b) | a choice of two | P2 M11c DIFFERENCE, S16, M16a, M16b | NOT FIXED: "M11c rests on three choices of the lead's, none of them the author's words: the step back in t is V⁻¹; the turn factor does not depend on the place; a step in t and a step in place are taken together as one table."; S16 DIFFERENCE: "The sentence does not say what a step back in t is. With M16a every wave passes the test, so the test selects nothing." | none |
| F-PTH-09 | whether the turn factor depends on the place | a choice | P2 M11c | NOT FIXED (the lead's choice, as F-PTH-08) | none |
| F-PTH-10 | whether a step in t and a step in place are one table | a choice | P2 M11c | NOT FIXED (the lead's choice, as F-PTH-08) | none |
| F-PTH-11 | the meaning of "standing" and of "stable" | a choice of two (M7d, M9b) | P2 M9 DIFFERENCE, M17a | FIXED ON FILE by the author's choice for "stable": M17a "a vector ψ is **stable for C** when Cψ = ψ: one trip leaves the whole wave as it is (M7d, the meaning the author chose)". The same file, M9 DIFFERENCE: "Which one "a valid standing wave" means is not settled by this file." | none |
| F-PTH-12 | which trip table C, and which trips the wave makes | a table and a set | P2 M7d–M7e; SW N9 | NOT FIXED (SW N9a; see F-GRN-03) | — |
| F-PTH-13 | the sizes and phases of the paths in the continuum sums of M15 | a function | P2 M15 DIFFERENCE (3) | NOT STATED ON FILE: "The sentence does not say which sizes and phases the paths have; M15a is one choice." Also (1): "Neither integrand is derived in this file from the finite sum of section 1; that step is not written." | none |
| F-PTH-14 | how the continuous paths in E × G/H relate to the finite-step paths | — | GEOM S24 DIFFERENCE (3) | NOT STATED ON FILE: "nor (v0.3) how the continuous paths here relate to the finite-step paths of the premise-2 file." | none |
| F-PTH-15 | the tested instance (Level 1) | numbers | P2 M3f, M10c, M14 | FIXED ON FILE for the tested formula only (OBSERVED, Wen and others, Sci. Adv. 12(35), eaeh1011 (2026)): "one direction of space, 17 places, M = 5 steps, single photons of 795 nm"; M10c "17 equally spaced places from −48.72 μm to 48.72 μm, steps of size 1 and phase π(Δx)²/(λ·Δz) with λ = 795 nm, Δz = 15 mm"; M14 "Δx = 97.44 μm and Δz = 15 mm, (Δx)⁴/(8Δz³) = 3.338761039… × 10⁻¹² m" | M3f: "Figure 3 demonstrates excellent agreement"; "single steps, fidelity 98.5%, error (8.17 ± 3.50)%; postulate I, 4.45% and 94.4% (the Introduction prints 94.9%); postulate II, 17.4% scatter of the sizes (18.0% in a simulation of the measured noise) and fidelity 94.7%" |
| F-PTH-16 | m and h in the flow "j(x) = (ℏ/(m·h))·Im(conj(ψ(x))·ψ(x + h))", "taken as a DEFINITION here"; momentum | numbers; a definition | P2 M13c, S13 DIFFERENCE | NOT FIXED ("Here m ≠ 0 and h > 0 are real numbers"); NOT STATED ON FILE: "momentum has no definition of its own in this file" | none |

### 1.4 Granularity (F-GRN)

| ID | What it is (file's words; symbol) | Kind | Where it enters | State | Test named on file |
|---|---|---|---|---|---|
| F-GRN-01 | s, "the unit fixed by Planck's action"; one unit for every space | a number; a choice | SW S5, N5b; ROOTS "the standing-wave axiom", A6; OR GRN-5, K-X.2 (pointer to AN-1); OG X-h (pointer) | FIXED ON FILE: one unit, by the axiom; its number is AN-1's ħ (F-UNI-01). OR GRN-5: "One unit, by the axiom (AN-1)". FILES DISAGREE on what fixes the number: SW N5b "The register's row AN-1: s is fixed by Planck's action, from Millikan 1916, Phys. Rev. 7, 355" against AN-1 "Millikan 1916 … and Millikan 1913 … do not fix it: … "ħ fixes, by the axiom; Millikan's two routes test it"" (section 3, D-02) | Millikan's two routes (F-UNI-01); "A direct comparison of the spin step with the electric step is not on file." (OR GRN-5) |
| F-GRN-02 | A, "the trip's action" (A = 2πJ) | a function | SW S5 DIFFERENCE; OR K-X.7 | NOT STATED ON FILE: SW "The trip's action" has no definition in this file: A is a given real number. For the electric turn the Lean on file proves that the action of one trip is 2πJ_Q (`electric_turn_action`)." OR K-X.7 "J = Q, a packet's cycle reads its action (identification)": NOT FIXED (UNTRACED), "not yet understood what fixes it; nothing on file names the data" | none |
| F-GRN-03 | Λ, "which joint trips are closed paths of the Geometry" (TRIP-DOMAIN: "D-SPACE or D-JOINT") | a set (a choice) | SW N9, N9a; OG X-n; OR K-X.1, K-Q.5; OC X-8; GEOM §11 item 7 | NOT FIXED: SW "N9a (NOT FIXED). The set Λ: which joint trips are closed paths of the Geometry." OR: "Which domain is physical is not yet understood" (EP-12). For G/H, GEOM N11c/N11d gives which factors each return needs: "a closed path of G/H whose lift does not close in G moves in at least two of the three factors" | OR K-Q.5 names "EP-12's deciding observation; OC-6, Lee et al. 2002"; OG X-n "the sentence on free fractional-charge searches" |
| F-GRN-04 | "the phase a trip adds, A/s (law)"; "no loss per trip, ‖u‖ = 1 (law)" | relations | OR K-X.3, K-X.4 | FIXED ON FILE "by the AXIOM"; "its derivation from the Geometry is "Proof to write" (AXIOM)" | none |
| F-GRN-05 | "TRIP-SIGN σ = 1 (choice)" | a choice | OR K-X.5 | FIXED ON FILE "by use": "No result of this module uses it with σ ≠ 1" | none |
| F-GRN-06 | "the sense of trips, n ∈ ℕ (choice)" | a choice | OR K-X.6 | FIXED ON FILE "in Lean (HIDDEN CHOICE, DA T-56)" | none |
| F-GRN-07 | "the scale of the unit in the trip predicate (number)" | a number | OR K-X.12 | FREE BY RESULT: "Trip data by themselves supply no SI calibration"; "K-X.11 fixes it" | none |
| F-GRN-08 | "a finite admitted census, or a top frequency ω_max (number)" | a number | OR K-X.13 | NOT FIXED: "B15 OPEN" | GC-INT's test G.T06: "An additional admitted mode defeats an exhaustive list; nondetection does not prove finiteness." |
| F-GRN-09 | "whether "granularity" also names the wave's change (choice)" | a choice | OR K-X.14 | NOT FIXED: "the author's (forms B and C against form A)" | none |
| F-GRN-10 | "the tie from `passes` and `Decay.Granularity.values` to 𝒜_a (function)" | a function | OR K-X.15 | NOT FIXED: "DA T-09: "to define how (c) and (d) come from (a)"" | none |
| F-GRN-11 | "the components of forms B and C (functions)" | functions | OR K-X.10 | NOT FIXED: "the Geometry's connection, metric and tilts in math (Geometry PROSE ONLY, DA T-28)" | none |
| F-GRN-12 | "registry 2.2 in math", its second clause "no finer than an internal space" | a relation | OR K-X.8 (pointer to the registry, entry 2.2) | NOT STATED ON FILE: "Its second clause, "no finer than an internal space": no mathematics on file"; "nothing on file names the data" | none |
| F-GRN-13 | what an option is; the filter `passes` (GRN-OPT; the Collapse file's M-5) | a definition | OR GRN-OPT; OC M-5 (pointer) | NOT FIXED: "What an option is: to define (DA T-10)"; the options "DEFINED TWICE"; the filter "HIDDEN CHOICE" | none |
| F-GRN-14 | "A5, CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 on external rulers (relation)" | a relation | OR K-M3.4; OC M-8 (pointer) | NOT FIXED (UNTRACED): "Not yet understood: what fixes each mode's external wavenumber k_j against its frequency ω_j for a general registered packet"; "General relativity's universal form, GR2′, is not used; the burden is on it." | OR GRN-20: "Timing an indexed mode and measuring its wavelength on independently registered rulers tests CB-INSIDE for that mode." |
| F-GRN-15 | "η and η_max (A4, A7) (numbers)" | numbers | OR K-M3.5; OC X-17 (pointer); ROOTS 2.7 | FILES DISAGREE: OR K-M3.5 NOT FIXED ("η_max = 0 "for literal orthogonality" in the same pairing (MS A7); otherwise "the separation margin throughout the class""); ROOTS row 2.7 (registry note v0.10): "the author reads it literally (msg_1483): no interference at any relative phase … On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives A4 with eta_max = 0." Site examples: 9.10 l.310 "Choose η = 1/√3."; 9.3 panel "Allowed overlap η0.50" | OC X-17's text (at OR K-M3.5): "Test near-aligned preparations as well as phase-orthogonal ones." |
| F-GRN-16 | "E_D^cap, per observer class (number)" | a number | OR K-M3.6; OC X-18 (pointer) | NOT FIXED (UNTRACED): "No numerical observable-universe energy budget has been supplied or inferred here." (MS §6.1) | "Test the bound against independently measured input work, spectra and recipient energies." (II-C Appendix D, as OR quotes it) |
| F-GRN-17 | "Λ, the class-wide gradient bound, quad g a ≤ Λ²d² (number)" | a number | OR K-M3.7 | NOT FIXED (UNTRACED, P6): "their physical source is not yet understood" | none |
| F-GRN-18 | "one step common to every observer and epoch (discrete choice)" | a choice | OR K-M3.8 | NOT FIXED: ""Not derived" (MS §6.3); B30, B31 OPEN. Nothing on file names the data that would fix it." | none |
| F-GRN-19 | "the travelling spin band, L_x and N (numbers)" | numbers | OR K-M3.9 | NOT FIXED: ""N defines the example domain" (II-gran §4)" | none |
| F-GRN-20 | "s_γ, the whole optical action (number)" | a number | OR K-M3.10 | NOT FIXED (PH-P09): "s_γ = \|q_e\|(dV_stop/dν)/(2π) under the stopping-energy conversion (II-gran §4)" | Millikan 1916 stopping voltages (AN-7) |
| F-GRN-21 | "a packet's amplitude scale d in A4 (number)" | a number | OR K-M3.11 | FREE BY RESULT: "(P.rescale d).pairing = P.pairing for every d > 0" | none |
| F-GRN-22 | "E = n s* ω on every clock, complete spin packet (function)"; "the same on the other six spaces (function)" | functions | OR K-1.2, K-1.3 | K-1.2 FIXED ON FILE "(DERIVED, G36–G37)"; K-1.3 NOT FIXED: ""Planck's E = ħω carried to every internal mode. Not derived (gap 4)." (SECONDARY Part 6)" | OR K-1.4: "Simultaneous measurements of a mode's energy and frequency on two registered clocks test the equal conversion factor." |
| F-GRN-23 | "the registered clock ratio f (number per comparison)" | a number | OR K-1.4 | NOT FIXED: ""A registered time ratio suffices"" | as F-GRN-22 |
| F-GRN-24 | "η and E in the pure-time bound (numbers)" | numbers | OR K-1.5 | NOT FIXED: "as K-M3.5, K-M3.6" | none |
| F-GRN-25 | "a floor on free periods (number)" | a number | OR K-1.6 | FIXED ON FILE: "none"; ""At fixed complete action, T_ℓ → 0 through odd ℓ → ∞." (G35)" | none |
| F-GRN-26 | the least step's size, "d_min(P, η) = κ_P(η)·Qc/E" and the site's coefficient 1/M | numbers | OR GRN-20 item 3; 9.9 l.327–335 | FIXED ON FILE as mathematics, per packet: OR "κ_P(η) > 1 − η"; "the spin pair √3Ω, √15Ω, κ = π(√3 + √15)/(2(√15 − √3)) = π(3 + √5)/4 = 4.11239817295252652713607619826 (30 significant digits shown …)"; site 9.9 "u_★ ≈ 2.331122, M ≈ 0.724611." (l.328), "1/M ≈ 1.380050" (l.330), "|t| ≥ (1 − η)Q/(ME) > (5/4)(1 − η)Q/E." (l.335). Two printed forms of the floor: section 3, D-13 | OR GRN-20: "do the displacements cluster at one value d_min = κ_P Qc/E, or spread over S_η above it?"; "No such observation is on file." |
| F-GRN-27 | NEAREST, "the least step itself" (A5's clause "as finely as granularity allows") | a relation | OR GRN-20 item 5, K-X.9 (pointer); site 9.3, 9.9 | FILES DISAGREE on status: OR "label AXIOM in the author's words (msg_1102)"; 9.9 l.357 "The axiom NEAREST selects a least passing step."; 9.3 l.389 "Selecting it, the earlier NEAREST rule, requires an additional law." | none |
| F-GRN-28 | the action floor "Q ≥ ℏ" for a complete packet | a relation | OR GRN-42 (Q = n s*); site L2M l.318, 9.2 l.394, 9.3 l.339–340, 9.9 l.324, 9.10 l.346 | FILES DISAGREE on status (site pages): L2M l.318 "The extra postulate Q ≥ ℏ yields an energy floor."; 9.3 l.339 "CAL sets s★ = ℏ by calibration."; 9.2 l.394 "Identifying a packet’s action with one unit ℏ needs an admission rule."; 9.10 l.346 "the phase return and its calibration give Q = nℏ, n ≥ 1" | none |
| F-GRN-29 | η_col, "the required fraction" of action in colour-dependent modes | a number | site 9.10 l.386–387; L2M l.407 | NOT FIXED: L2M l.407 "§8.11 gives a family with no common positive fraction and a positive lower energy edge."; 9.10 l.383 "An arbitrarily small nonzero fraction alone gives no such guarantee" | none |
| F-GRN-30 | σ, "action at least σ > 0 per occupied band" | a number | site 9.10 l.364 | NOT FIXED: "Whether each band must complete its own action cycle remains open." | none |
| F-GRN-31 | the tick's size | a number | OR K-1.7 (pointer to OC TM-5) | see F-COL-14 | — |

**Granularity's per-space rows, keyed to the seven internal spaces of 2 December (OR Layer 3).** Each row as the file states it; "→" points to the row's home.

| OR row | Item (file's words) | State on file | Value, or what the file says would fix it |
|---|---|---|---|
| K-Q.1 | "the cycle: the signed value-plane turn" | FIXED on the domain D-SPACE (TURN-Q; selected) | "TURN-Q, the turn that reads the charge: unique among the two closed turns on file, on the domain D-SPACE" |
| K-Q.2 | "the trip action ∮Θ = 2πJ_q (function)" | FIXED | `signed_turn_integral` |
| K-Q.3 | "the test J_q/s_q ∈ ℤ (function)" | FIXED (AXIOM) | `whole_turn_charge` |
| K-Q.4 | "the sector set m ∈ ℤ (discrete)" | FIXED | "Every nonzero integer is realized at every n" |
| K-Q.5, K-Q.6, K-Q.9 | domain; s_q; cross terms | pointers | → TRIP-DOMAIN; → AN-1; → OG Q-i |
| K-Q.7 | "a positive-action floor on the electric space (MS A1) (relation)" | NOT FIXED | ""(9) shows why MS A1 does not follow" (II-gran)" |
| K-Q.8 | "ω₁ = πv_q/L_q in E_q ≥ ω₁\|m\|s_q (number)" | NOT FIXED | ""Count the nodes and time one harmonic: v_Q = L_Qω_n/(nπ)" (FORM §1 item 4). Not on file." |
| K-Q.10 | "a lone third's multipliers (numbers)" | FIXED | "e^{2πi/3} = −1/2 + i√3/2, e^{4πi/3} = −1/2 − i√3/2 (`El` 405); √3/2 = 0.8660254037844386467637232 (exact surd, 40-digit evaluation, 25 significant digits shown)" |
| K-Q.11, K-Q.12 | "the action budget"; "the reduced two-forms" | FIXED | "(J_q − I_q)/2 ≤ j′ ≤ (J_q + I_q)/2"; "signed j(dψ − a), period 2πj; common-phase I da, period 2πI" |
| K-S.1, K-S.2 | "the tensor's components"; "the period" | FIXED | "(𝖦_Q)_{θφ} = (Q/2) sin θ"; "2πQ for every Q > 0" |
| K-S.3 | "the comparison (C-LIFT) (law)" | FIXED by the AXIOM | "AXIOM: "C-LIFT is this axiom in that document's words."" |
| K-S.4 | "C-DOMAIN: projective lines of every admitted finite family (choice)" | FIXED as G1's choice (GRN-P07, UNTRACED) | test named: "Compare a projective-line loop with a degree-three orbit and vary the independently measured action." |
| K-S.5, K-S.7, K-S.14 | "S-POS, n ≥ 1"; "the bracket convention"; "M1 … as a physical rotation" | FIXED (UNTRACED) | — |
| K-S.6 | s* | pointer | → AN-1 |
| K-S.8 | "Ω (number)" | NOT FIXED | ""Resolve the next mode to test ω₃/ω₀ = √5" (II-gran App. D). Not on file." |
| K-S.9 | "I_s (number)" | NOT FIXED | ""Changing the raw amplitude unit rescales I_s." (II-gran §4); needs an amplitude standard" |
| K-S.10 | "E_min = √3 Ω s* as a number" | NOT FIXED | "waits on K-S.8" |
| K-S.11 | "the surds of the spectrum (numbers)" | FIXED | "√3 = 1.732050807568877293527446; ω₃/ω₀ = √5 = 2.236067977499789696409174; √15 − √3 = 2.140932538638539591651819" |
| K-S.12, K-S.13 | "the vanishing mixed integrals"; "the y = 1/4 test" | FIXED | "E/(QΩ) = (3√3 + √15)/4 exactly = 2.2672839422285121914 (40-digit evaluation, 20 significant digits shown …)" |
| K-C.1, K-C.3 | "the comparison cycle"; "the admission G_C" | NOT FIXED | "Derive the physical comparison on explicitly prepared complete colour waves and identify its cycle." Not on file. |
| K-C.2, K-C.5, K-C.6, K-C.8 | cycle actions; readings and cone; "the band set m ∈ ℤ + 1/2"; "the infimum of positive action" | FIXED | infimum "FIXED: 0" |
| K-C.7 | "ν_C = v_C/a_C (number)" | NOT FIXED | ""the signed circle gives v_C/a_C = ω_h/h" (II-gran §4): a registered colour frequency. Not on file." |
| K-F.1, K-F.3 | "the comparison cycle"; "the admission G_F" | NOT FIXED | "Construct a complete-wave preparation and its action comparison." Not on file. |
| K-F.2, K-F.5, K-F.6, K-F.8 | cycle actions; readings (11); "the pure-mode index count"; infimum | FIXED | "⌊E_b/(ω₁J)⌋"; infimum "FIXED: 0" |
| K-F.7 | "v_F/L_F (number)" | NOT FIXED | ""An interval line gives v/L = ω_n/(nπ)" (II-gran §4): a registered flavour frequency. Not on file." |
| K-I.1, K-I.3 | "the comparison cycle: common phase or common time"; "the admission G_I" | NOT FIXED | "Derive which operation a reference can compare on an independently complete inertia wave." Not on file. |
| K-I.2, K-I.5, K-I.7 | "the two cycle actions"; readings; infimum | FIXED | "(I₁, I₂) = (s/2, s/4): common phase 3s/4, full time I₁ + 2I₂ = s" |
| K-I.6 | "ν_I = v_I/a_I (number)" | NOT FIXED | ""An integer circle gives v/a = ω_n/n" (II-gran §4). Not on file." |
| K-G.1, K-G.2 | "the receiver closing"; "the admission G_G" | NOT FIXED | "Vary the amplitude at fixed tide and the tide at fixed prepared action". Not on file. |
| K-G.4, K-G.7 | readings (12); infimum | FIXED | "κ_G = v_G/a_G = A = 1, F_G = 9/4, n = 1: I_G = 3/4, E_G = 9/8" |
| K-G.5 | "λ_G (number)" | NOT FIXED | "ω_n²(H)/ω_n²(0) = 1 + λ_G H … A second registered orientation tests the derived slope." (see F-UNI-09) |
| K-G.6 | "v_G/a_G (number)" | NOT FIXED | ""At one unknown tide only (v_G/a_G)√F_G is identified."" |
| K-E.1, K-E.2 | "the receiver closing"; "the admission G_E" | NOT FIXED | "Compare a fundamental with its equal-energy overtone". Not on file. |
| K-E.4, K-E.6 | readings; infimum | FIXED | "at κ_E = c_E/R_E = 1: (n, A) = (1, 1) gives H_E = 1/2, I_E = 1/2" |
| K-E.5 | "c_E/R_E (number)" | NOT FIXED | "an integer circle's v/a = ω_n/n (II-gran §4). Not on file." |

### 1.5 The Collapse (F-COL)

| ID | What it is (file's words; symbol) | Kind | Where it enters | State | Test named on file |
|---|---|---|---|---|---|
| F-COL-01 | "A collapse is an element o ∈ Ω." (in 16 dimensions "one point of all 16") | a definition | P2 S8, M8 | FIXED ON FILE (DEFINITION). M8a: "no number such as 16 is used by the mathematics." | none |
| F-COL-02 | "The external block is in the event (choice)" | a choice | OC M-1 | FIXED ON FILE: "every internal space "and also m3,1" (msg_992)" | none |
| F-COL-03 | "The centre is a place in M3,1 (convention)" | a convention | OC M-2 | FIXED ON FILE: "centre(p, w, x) = Σ_i p_i w_i x_i / Σ_i p_i w_i" | none |
| F-COL-04 | "The step from the offset to an acceleration (function)" | a function | OC M-6 | NOT FIXED: "no data on file names what fixes them: not yet understood" | none |
| F-COL-05 | "The external spatial phase of a pattern (function)" | a function | OC M-7 | NOT FIXED | "Measure independent spatial and temporal phase changes for the same preparation." (II-C Appendix D) |
| F-COL-06 | "The reach of one cycle, r < CΔt (relation)" | a relation | OC M-9 | FIXED ON FILE "on an IMPORT": "on the IP3 clock q² = 1 − V²/C² (IMPORT)" | "the internal clock rate of an identified moving piece compared with √(1 − V²/C²), with V read by time of flight" (COLLAPSE-DEF Appendix C) |
| F-COL-07 | "The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes (a needed zero)" | a zero | OC M-10 | NOT FIXED: "disjoint supports are excluded by C2 (AUDIT_B B-6)" | "resolve both terminal actions in a single trial and compare the outgoing phase against a prepared reference" |
| F-COL-08 | "What the collapse at T sets at frame t + 1 (function)" | a function | OC M-12 | NOT FIXED: "not yet understood what fixes it. msg_46's example (centres (0,0,−.56,−1), (0,0,0.5,0), (0,0,0.52,1) after the collapse; next centre (0,0,0.52) …) and msg_76 (…"We can fix the finer points of the collapse based on observed data from particle decay") point to decay data; none is named as fixing it" | none |
| F-COL-09 | "One event time T for every block and frame (convention)" | a convention | OC TM-1 | FIXED ON FILE: "`Event.after T o`" | none |
| F-COL-10 | "Every frame of the history (choice)" | a choice | OC TM-2 | FIXED ON FILE: "registry 2.3; msg_871" | none |
| F-COL-11 | "The conversion of an apparatus clock to T (function)"; "The zero residual of (T)" | a function; a zero | OC TM-7, TM-8 | FIXED ON FILE: "dτ = f_lab dT; ω_T = fω_u, E_T = fE_u"; "Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 (A3 item 4)" | none |
| F-COL-12 | "Whose time T is across separated bodies (convention)" | a convention | OC TM-3, COL-10; OG 1-l (pointer) | NOT FIXED: "the hint msg_611 (A's time carried inward; a conditional yes)" | "clocked onsets at separated sites" (central result 5; not made); "the swapped-site onset comparison … (lag sum 2d/C against zero …)" |
| F-COL-13 | "One T* for a whole correlated configuration (choice)" | a choice | OC TM-4 | NOT FIXED | "compare the onsets of the local physical changes … at separated participants on registered clocks" (II-C Appendix C); not on file |
| F-COL-14 | "The collapse tick τ (number)" | a number | OC TM-5; OR K-1.7 | NOT FIXED, and FILES DISAGREE on its scale reference: OC TM-5 "stops at registry entry 3.3 (just is) and awaits registration" (D7); OR K-1.7 "RL-622: natural scale π/ω_max, "its scale needs omega_max, from the vacuum's energy, A7""; OR K-1.7: "whether that and RL-622's π/ω_max name one scale is not yet understood" | "Register the cycle against the observer's clock and identify r/Δt for the same piece in SPEED-2" |
| F-COL-15 | "λ_μ = r_μ p_μ for the stopped positive muon (number)" | a number | OC TM-10; AC2 entry C11 | FIXED ON FILE "by an IMPORT anchor": "mean 2.1969803(22) μs (MuLan, an evaluated value, IMPORT); λ_μ = 455170.22(46) s⁻¹ with δλ = δτ/τ²". AC2: "lambda_mu_per_s" "10000000000000/21969803" = "455170.2170474628288656024817336778122225"; "delta_lambda_per_s" "0.4557958382714757267073926242370453603474" | none |
| F-COL-16 | "r_μ and p_μ separately (numbers)" | numbers | OC TM-11 | NOT FIXED: "MuLan's primary positron time histograms, exposure and corrections are needed"; "not on file" | none |
| F-COL-17 | "The survival law's form: constant rate, opportunities Δ apart, or a prepared phase (function)" | a choice of three | OC TM-12 | NOT FIXED | "A survival curve resolved at the opportunity spacing, with tagged survival after each opportunity, decides between them for a named parent" |
| F-COL-18 | "It occurs; Σ odds = 1"; "One label for every block and frame"; "Separate maps"; "Where it acts: every internal space and M3,1"; "Rejected labels have zero odds" | choices; zeros | OC X-1, X-2, X-3, X-5, X-9 | FIXED ON FILE (X-3 "HIDDEN CHOICE, COL-5"; "results that use it depend on which basis the spaces have") | none |
| F-COL-19 | "Per space or per dimension (choice)" | a choice | OC X-4 | FREE BY RESULT: "both reach exactly the candidates" | none |
| F-COL-20 | "Its domain: the particles within the causal boundary, past, present and future (choice)" | a choice | OC X-6; site 9.4 l.305–308 | FILES DISAGREE: OC X-6 NOT FIXED ("I think the cosmology work will be required in order for us to get the complete definition" (msg_992)); site 9.4 l.305 "𝒟_P = {(t, x) \| −∞ < t < +∞, x ∈ B_P(t)}", l.308 "The domain is a premise." | none |
| F-COL-21 | "The odds function (function)" | a function | OC X-7; COL-7; site 9.3 l.381, 9.4 l.331 | FIXED ON FILE in form, on REGION-ACTION (UNTRACED): "one odds since 2 December … by ODDS-JOIN `c3_odds_eq_f1_odds_iff` with every option passing, the physical volume of option i vol_i = V · p_i · w_i"; "what remains is a derivation of REGION-ACTION from the Geometry (not yet understood)". Site pages give two forms (section 3, D-17) | EP-11: "No deciding observation is named in the module" |
| F-COL-22 | "How each conserved total is read on a space, COUNT-FORM (function)" | a function | OC X-11 | NOT FIXED | "the observed conservations constrain it" |
| F-COL-23 | "The scope of a face: one space or the whole closed system (choice)" | a choice of two | OC X-12 | NOT FIXED | "the per-space reading contradicts "the observation that a parent at rest decays into daughters that move apart"" |
| F-COL-24 | "The face condition on the faces the Geometry gives (relation)" | a relation | OC X-13 | FIXED ON FILE "by A3" | "Derive the faces and weights of one collapse, for example one decay, from the Geometry and granularity" (CA-1) |
| F-COL-25 | "The outcome's form (function)" | a function | OC X-14 | NOT FIXED (ALARM 2): "mark anything related to N5 as not solvable until de have fully defined N5" (msg_992) | none |
| F-COL-26 | "Content (definition)"; "The tensor form, not necessarily linear (function)" | a definition; a function | OC X-15, X-16 | NOT FIXED | none |
| F-COL-27 | "The physical pairing of the old and new wave (function)" | a function | OC X-20; OR K-M3.3 (pointer) | NOT FIXED: "the physical identification of old with new is not on file" | II-M Interface 1: "stopped at [the missing physical pairing and transport of that complete pattern]" |
| F-COL-28 | "One parent to separating daughters, the one-to-two map"; "FIBRE-DATA and WHOLES-ARE-PARTS"; "C2's dependence"; "The optical event"; "The position sampling of a decay" | functions; relations | OC X-21 to X-25 | NOT FIXED (X-23: "a proof to write (principles C2), not data") | X-22: "a resolved count of whole units per part for a two-unit preparation through a distinguishing photon"; X-25: "their ratio tests conserved volume" |
| F-COL-29 | the C1 analyser's trigger threshold and branch measure | a number; a function | OC S-1, S-2 (spin, seven-space layout); site 9.4 l.342–346 | FIXED ON FILE "in CE": "𝒜_c = s* (C-TRIG, UNTRACED)"; "the conditional measure of χ is uniform (C-PHASE …)"; site 9.4 l.345 "the first crossing of ∫W dτ = s★ triggers the proposal"; l.346 "Biasing the crossing by z can change the counts." | none |

**The Collapse's per-space rows, keyed to the seven internal spaces of 2 December (OC Layer 3).**

| OC row | Item (file's words) | State on file | Value, or what the file says would fix it |
|---|---|---|---|
| Q-1, Q-2, Q-4 | "The reading the collapse keeps"; "The spectator identity"; "The time floor's form" | FIXED | "J_Q = Σ_n ε(X_n, P_n)"; "A_q = 1"; "\|Δu_q\| ≥ (1 − η)\|m\| s_q/E_q on the nonzero sector" |
| Q-3 | "The charge-initiated event: support, transfer, recipients" | NOT FIXED | "Register before/after quadratures and compensating energy or impulse on the same event." Not on file. |
| Q-5 | "The signed readout of real daughters" | NOT FIXED | "Borexino 2015 (e⁻ → ν + γ) … its readings are not on file" |
| S-3 | "The spin odds" | FIXED | "p_σ = ½ + σ n·S/Q (V1, C-VOL, C-PHASE UNTRACED)" |
| S-4 | "The reset form" | NOT FIXED | "one of COL-16's five forms (ALARM 2)" |
| S-5 | "The worked event's results" | FIXED, derived for the stated preparation | "preparation ω₀ = 10Γ, ε = 9/20, ω̄ = 11Γ/2, 𝒥 = Q/(2Γ), B = ΓQ, E_R = ΓQ/4"; "τ* = 4/(19Γ), (p₊, p₋) = (3/4, 1/4)"; n* "(0.028469982837097795836, 0.17830755624104105342, 0.98356284774517756213) (20 significant digits shown)" |
| S-6 | "The kept spin reading" | FIXED | "the fixed-lattice theorem on a registered complete GT cycle (D6)" |
| S-7 | "A physical minimum-step witness on spin" | NOT FIXED | "Fix the physical action from an independent action-sensitive reading, then test the predicted displacement on a different preparation." |
| S-8 | "The higher-mode conversion χ₃ → φ₊" | NOT FIXED | "ΔE = QΩ(√15 − √3) and ΔS_z = Q are "retained handoff requirements, not a completed filter"" |
| C-1, F-1, I-1, G-1, E-1 | "The reading the collapse keeps" on colour, flavour, inertia, K_G, K_E | NOT FIXED | colour: "candidates: the signed single circuit (values (n + 1/2)s …), 2J_C, I_C, 2E_C/ν"; inertia: "TRIP-1's packet gives Q/s = 3/4 and E*/(νs) = 1, so they differ" |
| C-2, C-3, C-5, F-2, F-3, I-2, I-4, G-2, G-3, E-2, E-3, E-4 | spectator identities, bounds, the driven transfers, one clock, the continuations | FIXED | F-3 "∫\|φ₁φ₂\| dμ = 8/(3π)"; I-4 "on CoLocation, CurvM31, EXT-CLOCK (UNTRACED …)" |
| C-4, F-4, I-5, G-4, E-5 | the intrinsic event on each space | NOT FIXED | "the data of Q-3, on the … fibre" |
| F-5, I-6 | "The spectral cutoff ω_max of an admitted … class" | NOT FIXED | "not yet understood what fixes it" |
| I-3 | "The band angle β of an equal-action rotation" | FREE BY RESULT | "A_I = cos β, the same energy and zero directional reading for every β" |

### 1.6 Units and constants (F-UNI)

| ID | What it is (file's words; symbol) | Kind | Where it enters | State | Test named on file |
|---|---|---|---|---|---|
| F-UNI-01 | "Planck's action ħ" (registry 3.1), "The home of s* = ħ" | a number | AN-1 (via ROOTS); A6; ROOTS 3.1; AC2 AN-1; CONST §4 | FIXED ON FILE: "h = 6.62607015 × 10⁻³⁴ J s exactly (SI defining value, IMPORT; its uncertainty is zero by the SI definition); ħ = h/(2π) = 1.0545718176461563912624280033 × 10⁻³⁴ J s (40-digit evaluation, 29 significant digits shown …)"; also "ħc = hc/(2π) = 3.16152677349668998788973014158×10⁻²⁶ J m and ħc/√2 = 2.23553702044233556441443258561×10⁻²⁶ J m". Label: "Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT)." | AN-1: "the two routes for s_Q are the published-charge route, 1.04549264 × 10⁻²⁷ erg s, and drops 1–57 with the sodium slope, 1.04587872 × 10⁻²⁷ erg s, "with propagated uncertainty 0.00568 × 10⁻²⁷ erg s under the stated apparatus assumptions""; "They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ". FILES DISAGREE on those digits (section 3, D-03) |
| F-UNI-02 | "C, the unit of every speed" (registry 3.2) | a number | AN-2; OG 1-d (pointer); CONST §3.1, §4 | FIXED ON FILE: "In m/s, 299 792 458, SI's defining value (I2, IMPORT)"; CONST: "299 792 458 m s-1" "(exact)". FILES DISAGREE on the label of the number (section 3, D-04) | AN-2: "Bertozzi 1964 …; Ives and Stilwell 1938 …; Alväger and others 1964. Fix on one, test on another." Deciding: "SPEED-2, a whole with positive rest energy at finite H with resolved ∣V∣ ≥ C" |
| F-UNI-03 | "One registered vibration: the size, "what small is"" (registry 3.3; AN-3); the length unit | a number | AN-3 (AN l.87); ROOTS 3.3; OG M3-e, X-k | NOT FIXED: "NOT YET REGISTERED"; with AN-1 and AN-2 "it fixes every unit (`three_fundamental`)". FILES DISAGREE with CONST (the SI metre) (section 3, D-05) | AN-3: "None named, because it is not registered. A candidate: an internal speed registered on the same rulers and clock as C (SPEED-3 A-MEASURE). Question 10 is with the author." |
| F-UNI-04 | the time unit; "Δν_Cs (unit of time)" | a number | OG 1-f; CONST §3.1, §4; AC2 AN-3 "beside_it" | OG 1-f NOT FIXED: "follows from the length unit (M3-e) and C (`three_fundamental`)". CONST: "the unperturbed ground state hyperfine transition frequency of the caesium 133 atom ΔνCs is 9 192 631 770 Hz," "exact (a defining constant)" | none |
| F-UNI-05 | "G (number)" | a number | OG X-j (pointer to AN-4); AN-4; CONST §3.2, §4; AC2 AN-4 | FILES DISAGREE (section 3, D-01): CONST "6.674 30 x 10-11 m3 kg-1 s-2" ± "0.000 15 x 10-11 m3 kg-1 s-2", carried on msg_1225 ("yes", 3 December); OG X-j (errata of 5 December, and "since 8 December 2026, msg_1598, the value below is the comparison side's reading only and G is NOT FIXED"); AN-4 names "Cavendish 1798 torsion readings" and writes no value | AN-4: "No second observation on file tests G alone. Named candidates: a two-source torsion series (TWO)" |
| F-UNI-06 | "α, the electric strength" | a number | AN-6 | NOT FIXED: "To register: a calibrated force between registered charge counts at a registered separation"; "α in K = αħC/d, with F = αħC n_A n_B/d²" | "None named yet." |
| F-UNI-07 | "The charge coupling κ_Q and the elementary charge e" (AN-7's words); κ_Q = 2π/S_V | a number | AN-7; OG Q-d | FIXED ON FILE "through IMPORT reductions": "The 1916 reading fixes κ_Q, through L5. The unit is fixed by the standing-wave axiom, s* = ħ (AN-1), so e = κ_Q s*." OG Q-d: "Millikan 1916 (OBS AN-1): 4.124 × 10⁻¹⁵ V s (Fig. 6), 4.131 × 10⁻¹⁵ V s (Table II), sodium printed 4.128 × 10⁻¹⁵ V s; lithium 4.141 and 4.134 × 10⁻¹⁵ V s." AC2 (not placed): "kappa_Q_1e15_per_V_s": "1.522089463948543235689265205077278529165". FILES DISAGREE inside AN (AN-7 against AN-11) (section 3, D-09) | AN-7: "The 1913 reading, through L6 and the primitive-step identification, then tests the unit"; "A further test: a primary charge reading whose reduction does not use the drag law (L6's replacement, inventory 1b)." |
| F-UNI-08 | "The unit of charge: the proton's charge, e = q_p > 0, Q = q/e" | a convention | AN-8; OG Q-k | FIXED ON FILE (by convention): "the reference UNTRACED, QS-10B, IMPORT, AS-P02" | "Tested: S016CMR, 1.000000000003 ± 0.000000000016 (OBS AN-8)" |
| F-UNI-09 | "λ_G, the receiver's own free-fall response" (registry 3.5) | a number | AN-9; OG G-d (seven-space layout); OR K-G.5 | NOT FIXED: "General relativity's premise is λ_G = 0 (GR1), and the burden is on it." OG G-d: "MICROSCOPE 2022, η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵, with η(Pt, Pt) = (0.0 ± 1.1) × 10⁻¹⁵ (OBS OC-25), and "no document works out what they bound on λ_G"" | "a differential release of two bodies with different s_G in an independently measured varying tide (cG_tide, PILOT-P P7); a rotated held receiver, 1 + λ_Gχ/2. One fixes, another tests." |
| F-UNI-10 | "The spin readout's c/a" | a number | AN-10; OG S-f | FIXED ON FILE: "c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets", from "Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies". AC2 (C9): LH2 "c_over_a" "3.047653115850069760472466749395722403991", "sigma" "0.09182380443658743698060407621892937708300"; CH2 "2.952600301274255515568436530936736968201", "0.1162029144937880387877319152344937594830" | "Both on file: fix on the LH2 sets and test on the CH2 sets, which agree within their bands." |
| F-UNI-11 | "The constants not yet fixed (registry 3.5)"; A6 "and the constants not yet fixed" | a list | AN-11; ROOTS A6; AC2 AN-11 | NOT FIXED: AC2 "the_24": "LQ", "vQ", "αQ", "aC", "νC", "MC", "LF", "vF", "IF", "ΩS", "sS", "aI", "vI", "κI", "C", "aG", "vG", "κG", "lamG", "RE", "cE", "κE", "g", "η" (keyed to the seven spaces) | "Correction 12 asks for a second observation for each; none is named yet." |
| F-UNI-12 | CA-1, "The range of the between-particle overlap" | a number | AC2 candidate_anchors (OBSERVATIONS_v0.1.md:132) | NOT FIXED: "NOT PLACED (a candidate anchor)"; "λ_meas = 5.576 712 99 (99) × 10⁻¹³ m" (Dewey and Kessler 2000, GAMS4) | none |
| F-UNI-13 | CA-2, "p, the odds per attempt" | a number | AC2 candidate_anchors (OBSERVATIONS_v0.1.md:133) | NOT FIXED: "NOT PLACED (a candidate anchor; OUTSIDE)"; value "none on file" | source named: "**DT.** Decay-time bins of one nuclide." |

**Counts of sections 1.1 to 1.6** (138 rows, each counted once by the first state its State column names; counted by script): F-GEO 20 (FIXED ON FILE 8, NOT FIXED 8, NOT STATED ON FILE 3, pointer 1); F-INT 29 (FIXED ON FILE 11, NOT FIXED 11, NOT STATED ON FILE 5, FILES DISAGREE 2; FILES DISAGREE named in 6 rows); F-PTH 16 (FIXED ON FILE 2, NOT FIXED 8, NOT STATED ON FILE 5, value held by AN-1 1); F-GRN 31 (FIXED ON FILE 7, NOT FIXED 16, NOT STATED ON FILE 2, FREE BY RESULT 2, FILES DISAGREE 3, pointer 1; FILES DISAGREE named in 4 rows); F-COL 29 (FIXED ON FILE 12, NOT FIXED 15, FREE BY RESULT 1, FILES DISAGREE 1; named in 2 rows); F-UNI 13 (FIXED ON FILE 5, NOT FIXED 7, FILES DISAGREE 1; named in 4 rows). The compact tables of 1.4, 1.5 and 1.7 are not in these counts.

### 1.7 SUPERSEDED: the internal constants of the Geometry object file of 2 December (seven spaces, 13 dimensions)

Marked superseded by the author's decision of 18 December (GEOM S3; GEOM N2a: "By the author's decision of 18 December (S3) this is superseded for the internal spaces."). Listed as OG states them, so that nothing on file is lost. OG's line: "Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E"; "Count | | 13 (4 outside, 9 inside)".

| OG row | Item (file's words) | State on file | Value, or what the file says would fix it |
|---|---|---|---|
| Q-a | "L_Q, internal length (number)" | NOT FIXED | "a registered endpoint length with a counted degree, v = Lω_n/(nπ) (IIG line 693)" |
| Q-b | "v_Q, internal speed (number)" | NOT FIXED | "a timed ω_n of counted degree, with L_Q"; "SPEED-C (v = C) is a HINT, a named hypothesis only." |
| Q-c | "α_Q, energy·time²/internal length (number)" | NOT FIXED | "μ_Q = 2E/[ω²(A² + B²)], α_Q = 2μ_Q/L_Q, with independently calibrated quadratures and energy" |
| Q-d | "κ_Q, charge/action (number)" | FIXED, through IMPORT reductions | as F-UNI-07 |
| Q-e | "s_Q, action (number)" | pointer → AN-1 | Millikan 1913 kept here: "e = 4.774 ± 0.009 × 10⁻¹⁰ esu; e^(2/3) = 61.13 × 10⁻⁸ and b = 0.0006254 from the graph (four digits)" |
| Q-f | "the Form's choices: dimension 1, interval, fixed ends, oriented value plane, quadratic action with equal coefficients, the turn R_ψ on all modes (choices)" | FIXED by selection | SEL-01: "The Form as a whole: sufficient, not unique." |
| Q-g | "τ_Q's identification with a frame's clock (function)" | NOT FIXED | "FORM gap 41" |
| Q-h, Q-i | "the zero endpoint current"; "the zero cross integrals" | FIXED | DERIVED |
| Q-j | "the common scale b: L_Q, v_Q ↦ bL_Q, bv_Q, α_Q ↦ α_Q/b" | FREE BY RESULT | "preserves frequencies and modal energy at fixed quadratures" |
| Q-k | "the unit of charge (convention)" | FIXED | as F-UNI-08 |
| Q-l | "Free evolution between collapses (function)" | FIXED | "E_Q and J_Q kept (`free_evolution_conserves`), on P1 to P4 (UNTRACED …)" |
| S-a | "Ω, angular distance/time (number)" | NOT FIXED | "A timed lowest mode"; "ω₀ = √3Ω" |
| S-b | "I, energy·time² (number)" | FREE BY RESULT | "(A, I) ↦ (dA, I/d²) leaves the action Q and the energy E unchanged for every d > 0" |
| S-c | "s_*, the spin action unit (number)" | pointer → AN-1 | — |
| S-d | "length per radian (number)" | NOT FIXED | ""A physical length per radian would require an additional length reading" (IIG line 144). Not on file." |
| S-e | "ε, filter strength, dimensionless (number)" | NOT FIXED | "ε = 9Γ/(2ω₀)"; "The registered splitting Γ (IIG line 698). Not on file." |
| S-f | "c/a of the spin readout (number)" | FIXED by AN-10 | as F-UNI-10 |
| S-g | "the Form's choices: S³, round metric, Haar measure, k = 1, M1, continuum dynamics (choices)" | FIXED by selection | "Alternative named: S² = SU(2)/U(1)" |
| S-h, S-i | "the zero cross integral of √2z̄₁, √2z̄₂"; "the sign of a 2π turn" | FIXED | "g = −1 at 2π, +1 at 4π (on M1; DERIVED)" |
| C-a, C-b, C-c | "a_C, radius"; "v_C, speed"; "M_C, energy·time²" | NOT FIXED | "An independently registered circumference gives a = 𝒞/(2π)"; "M_C = E_m/(ω_m²\|a_m\|²)" |
| C-d | "the Form's choices: marked circle, sign-reversing return, real values, metric, measure, quadratic action (choices)" | FIXED by selection | CC-P01, CC-P02 (UNTRACED) |
| C-e | "the colour turn and its reading J (choice)" | NOT FIXED | "PROSE ONLY (DA T-33)" |
| C-f | "τ_C's identification (function)" | NOT FIXED | "supplied clock" |
| C-g, C-i | zero cross integrals; free evolution | FIXED | — |
| C-h | "the common scale of a_C and v_C" | FREE BY RESULT | — |
| F-a | "L_F, internal length (number)" | NOT FIXED | "conditional lower bound: π·c_ns/(5087/960) ≤ L_F, with c_ns = C in length per ns, on SPEED-C (HINT) and the four evaluated windows (MX-P05, IMPORT)" |
| F-b, F-c | "v_F (number)"; "𝓘_F, energy·time² (number)" | NOT FIXED | "a frequency fixes only v_F/L_F" |
| F-d | "the drive w_d and its strength ε_F, time⁻² (functions; preparation data)" | NOT FIXED | "An unknown support or source profile is a function, not one adjustable constant" |
| F-e | "the Form's choices: interval, fixed ends, normalized measure, real values, quadratic action (choices)" | FIXED by selection | — |
| F-f, F-h | zero cross integrals; free evolution | FIXED | — |
| F-g | "τ_F's identification (function)" | NOT FIXED | "supplied clock" |
| I-a, I-b, I-c | "a_I, radius"; "v_I, speed"; "κ_I, energy·time²" | NOT FIXED | "K = 2E/(A²ω²) for a normalized real standing mode" |
| I-d | "the spring K_s, ℓ_s (preparation data)" | NOT FIXED | — |
| I-e | "the Form's choices and the centre coupling IP3 (choices)" | FIXED by selection | — |
| I-f | zero cross integrals | FIXED | — |
| I-g | "the common scale of a_I and v_I" | FREE BY RESULT | — |
| I-h | "the centre's inertial coefficient (derived number)" | FIXED | "E₀/c² at rest (IIG line 326; `rest_derivative`); not a new constant" |
| G-a, G-b, G-c | "a_G, radius"; "v_G, speed"; "κ_G, energy·time²" | NOT FIXED | "a_G = 𝒞_G√F_G/(2π) from a registered circumference" |
| G-d | "λ_G, time² (number)" | NOT FIXED | as F-UNI-09 |
| G-e | "the tide 𝒯, time⁻² (function; preparation data)" | NOT FIXED | "Relative accelerations on independent baselines determine the symmetric tensor" |
| G-f, G-g | the Form's choices; zero cross integrals | FIXED (by selection; DERIVED) | — |
| G-h | "the common scale of a_G and v_G" | FREE BY RESULT | — |
| E-a to E-e | "R_E, radius"; "c_E, speed"; "κ_E, energy·time²"; "g, energy/charge²"; "η, inverse amplitude" | NOT FIXED | "g = −F_z(0)/(q_Qq_sλC_rsη) for nonzero known inputs"; ""A full display cycle gives η = 2π/Δz"" |
| E-f | "marks a, b and the controller λ (preparation data)" | NOT FIXED | "supplied" |
| E-g, E-h | the Form's choices; "the zero pairing of unequal harmonics" | FIXED (by selection; zero) | — |
| E-i | "the common scale of R_E and c_E" | FREE BY RESULT | — |
| X-a, X-b | "the list of seven spaces (choice)"; "one space per attribute (choice)" | FIXED (OG) | superseded by msg_2159 (GEOM S3) |
| X-c | "the basis of the seven (choice)" | NOT FIXED | "out of scope now by the author's word" (msg_966) |
| X-d, X-e | "the comparison between waves, RL-147's dot product B"; "the comparison between spaces, dot product C" | NOT FIXED | "undefined comparison" without registration (ORTH, M) |
| X-f | "the zero cross variation on the free domain" | FIXED | `zero_mixed_derivative` |
| X-g | "the realized joint restriction ρ_a of a named whole (function)" | NOT FIXED | "Compare selective loading and recoil at more than one velocity with an independently read internal change" |

OG's own totals: "All appendices together: 89 items · 34 FIXED · 49 NOT FIXED · 6 FREE BY RESULT" (l.636). OR: "items 76, fixed 38, not fixed 36, free by result 2" (l.461). OC: "75 items; FIXED 35; NOT FIXED 38; FREE BY RESULT 2" (l.498). AC2 (built on the v0.1 files): "the Geometry" FIXED 35, NOT FIXED 51; after its corrections "all three" FIXED 119, NOT FIXED 127, FREE BY RESULT 9, POINTER 27.

---

## 2. The site's fixes, as the pages state them

Repository HEAD 0e90ef7; line numbers of the HTML source. For each page: what it fixes (value as printed), the data it says it used, and its own statement of what it tested. Quoted; not assessed.

### 2.1 4.1 `docs\particle-reconstruction\Particle-Reconstruction.html`, "Can one geometry explain the quark generations?" (Article 4.1)
- **Fixes:** H as in F-INT-01 (l.265–267; "We chose the subgroup before counting.", l.274); "Normalize Hermitian spin and colour generators by 2 tr(T_αT_β) = δ_αβ in each defining representation, and give the electric angle unit weight." (l.279); "Take ω = κX with a common positive constant κ." (l.240), "Set κ = 1 so that frequencies are expressed in X units." (l.341); "Set α = 12/73 to make this one." (l.287); "p = √(506² − 1), q = √(140,098² − 1)" (l.288); "m = (p + q)/3, D = diag(r) − mI₃, Y = (0, D, m/2), M = αI₁₂ + YY^T" (l.290–291); "This fixes the full inverse metric M at the identity." (l.289); "m ≈ 46,868" (l.317). First alternative: radial modes "r = ℓ(ℓ + 8) begin at 20, 48, 84 and 128" (l.434), "The next up frequency is √q_u(128) ≈ 271,296.39." (l.438). Second alternative: "F_u = diag(√(a_i² − 1/4)), F_d = V diag(√(b_i² − 1/16)) V^†" (l.444–445).
- **Data used:** "Let y denote a positive singular value of a running quark Yukawa matrix and write X = 10^6y. We use one set of Standard Model values at 1 TeV [1]." (l.232); table l.237–238: u "6.15 ± 0.14", c "3,110 ± 50", t "861,600 ± 4,300"; d "13.5 ± 0.2", s "268 ± 3", b "14,010 ± 90"; source "[1] S. Antusch, K. Hinze and S. Saad. … arXiv:2510.01312v2, Table 2, p. 13." (l.495). "Dividing by the up value gives (1, 505.6911, 140,097.5610)"; "We use the rounded triple (1, 506, 140,098) as the target of an inverse problem." (l.240).
- **Tested:** down values withheld: "The down values enter only after the fit." (l.240). Outcome: "Down prediction \| 69,796.0005 \| 69,796.0005 \| 70,301.9995" against "Down comparison \| 2.1951 \| 43.5772 \| 2,278.0488" (l.303–304); "The predicted highest-to-lowest down ratio is 1.00725. The comparison gives 1,037.78. Fitting the unrounded up inputs still gives a down ratio below 1.008." (l.306). Two-sector bound: "The top and bottom require L ≥ 861,600 − 14,010 = 847,590. Charm and strange require L ≤ 3,110 + 268 = 3,378. The lower bound exceeds the upper by a factor of about 251." (l.341). Triangle test: "0 of 6 pairings pass. No common side exists." (l.369). Best case: "Using the unrounded central values changes the infimum to 70,048.28." (l.410). Separate down conversion: "ρ ≥ (X_t − X_c)/(X_b + X_s) ≥ 845,440/14,557 > 58" (l.413) against "ρ < … < 13.34" (l.415).
- **Own words on status:** "Two input ratios have fixed two continuous parameters. … agreement within the up sector has no independent predictive content." (l.294); "The target fixes the overall unit and two continuous shape parameters. … No down-type value enters the fitted inverse metric." (l.461); "It gives no absolute internal length." (l.316).

### 2.2 4.2 `…\Particle-Constraints.html`, "Which particles does the geometry allow?" (Article 4.2)
- **Fixes:** "We adopt n = 3Q/e" (l.257); survival "k ≡ n ≡ −τ" (l.284–285); the stabilizer chosen by a count: "There must be exactly three spin-½ colour triplets at n = 2 and exactly three at n = −1." (l.352) and "Requiring the absence of even a single specified exotic label, a spin-one colour singlet of charge e/3, selects H uniquely from this list." (l.356); "K_n = D_n^†D_n, T = ‖t‖, L = 3T." (l.409); example metric "(12/73)I₁₂ + YY^T, Y = (0, diag(−1, 0, 1), ½)." (l.482); weak pair chosen "(−1, 2)" over "(2, 5)": "The first pair achieves one in all three columns. The second costs five in the first two columns" (l.495); "Elementary matter occupies the lowest compatible joint internal harmonics… Requiring all three and keeping the complete minimizing space is a model premise." (l.496).
- **Data used:** "861,600 − 14,010 < L < 3,110 + 268, 847,590 < L < 3,378." (l.425–427; source [4], Antusch, Hinze and Saad, Table 2, first column); "506" and "unrounded ratio 3,110/6.15" (l.450); electron label "n = −3" from PDG [5] (l.308).
- **Tested:** "The contradiction rules out this combination of the scalar Laplacian and the common identification with running couplings." (l.428). Predictions not tested: "The spin-3/2 partner of the lightest up mode would have frequency √(109/73) ≈ 1.222. The neutral spin-one singlet has frequency √(24/73) ≈ 0.573. Neither number was fitted." (l.446); "at least 357 distinct positive neutral singlet frequencies below 506a₁" … "358² − 1 = 128,163 independent components" (l.450).
- **Open, in its words:** "Three copies can therefore give one, two or three distinct eigenvalues. The count alone sets no separation between them." (l.406).

### 2.3 4.3 `…\Lepton-Frequencies-and-Lengths.html`, "Can twelve directions give us three leptons?" (Article 4.3)
- **Fixes:** H, ζ, h₁, h₂ (l.262–264; "Use the compact space of the two preceding articles."); "Normalize the Hermitian generators by 2 tr(T_iT_j) = δ_ij in each defining representation." (l.267); "n = 3Q/e ∈ ℤ" (l.274), leptons "n = −3" and "n = 0" (l.612); orientation "(−1, 0) or (0, +1) … We use the first orientation" (l.381); lepton return "F(gh₁) = ζ⁻¹F(g) and F(gh₂) = F(g)", "selects exactly k = +1" (l.300); three copies: "This single basic one-form supplies exactly three spin-½ colour singlet multiplets at n = −3 and three at n = 0." (l.376); mass link "mc² = hf = ℏvκ and λ_eff = 2π/κ = v/f." (l.248), status "one trial law" (l.249); target "1 ∶ 206.7683 ∶ 3,477.3653" (l.247, l.824). Hypothetical radii: "R_S = √3 ℏv/(2E₀), R_E = 3ℏv/√(E₋² − E₀²)." (l.563); "For v = c and E₀ = 10 meV it gives R_S ≈ 17.1 μm per radian. The three alternatives for R_E are approximately 1.16 pm, 5.60 fm and 0.333 fm per radian respectively." (l.564). Lower bounds: "at least 1.158 pm per radian for the electric direction"; "at least 9.866 μm per radian along the spin axis" (l.487); "At v = c even x = 1 eV needs at least 139 nm per radian." (l.757). Fits: directional stiffness (l.779–786), three scalars (l.801–805); old three-loop fit "(0.008511365535618007, 0.041942335395090668, 3.091156944402989686)" (l.595).
- **Data used:** PDG 2026 lepton tables (l.605): "Electron e^− \| 0.51099895069(16)", "Muon μ^− \| 105.6583755(23) \| 2.1969811(22) μs", "Tau τ^− \| 1776.93(9) \| 290.3(5) fs" (MeV; l.608–610); exact SI "1 eV = 1.602176634 × 10^−19 J, h = 6.62607015 × 10^−34 J s and c = 299792458 m/s" (l.651); NuFIT 6.1 (l.665–670): Δ_21 "7.537 × 10^−5", Δ_31 (NO) "+2.511 × 10^−3", Δ_32 (IO) "−2.483 × 10^−3" eV²; "s_12² = 0.3088 … s_13² = 0.02248 (NO) or 0.02262 (IO)" and "(0.470, 212°) or (0.550, 274°)" (l.693); KATRIN "E_β = m_βc² < 0.45 eV at 90% confidence" (l.688).
- **Tested:** "No common rescaling can repair the discrepancy." (l.455; "f_highest / f_middle ≤ √(37/7) ≈ 2.299" against "f_τ / f_μ ≈ 16.82"); "One common radius cannot take all three values." (l.564); "E_τ − E_e ≤ 2ε ⇒ ε ≥ 888.2 MeV." (l.750), "Thus three light neutrinos are incompatible with this common step." (l.751); "The smallest charged difference in squared rest energies is about 1.116 × 10¹⁶ eV². The largest neutral one is below 0.0026 eV² at the stated best fits. No pairing works." (l.766); "Below the tau there are 6,952 positive modes. Remove the fitted electron and muon, leaving 6,950." (l.593).
- **Own summary:** "The identification of the internal eigenvalue with mass, the choice of the quotient, the lepton phase, the colour conditions and the wave laws are the hypotheses tested here." (l.840); "The six energies and a mixing matrix can be fitted. Extra spin states remain." (l.820); "Even perfect mass data would give time scales and ratios. To obtain lengths in metres we must independently fix a speed, or supply a calibrated length." (l.565).

### 2.4 4.4 `…\Six-Quarks.html`, "Six quarks on one internal space" (Article 4.4)
- **Fixes:** "This fixes k = −1 and permits every n = −1 + 3r with integer r." (l.237); "This forces r = 0. … This comparison uses no mass data." (l.241); "three copies and eighteen complex amplitudes per charge" (l.245); scale "μ = 1 TeV" (l.252); "E_q = E_∗X_q with the same positive energy unit E_∗ for all six" (l.266; no value of E_∗); stiffness matrices and "K = 𝒟^†𝒟" (l.287–301); "B₁₃/E_∗ ≈ 19.65694 − 47.83528i" (l.309); penalty "K_Λ = 𝒟^†𝒟 + Λ²P" (l.377), "Choose Λ above four fifths of the heaviest fitted energy." (l.382).
- **Data used:** y_q at 1 TeV (l.258–263) as in 2.1; CKM "0.22704 ± 0.00082", "0.04275 ± 0.00042", "0.00377 ± 0.00008", "1.139 ± 0.023" (l.316–318); "The couplings and the mixing parameters below come from the first column of Antusch, Hinze and Saad, Table 2. The authors use 2024 PDG inputs" (l.265).
- **Tested:** "L ≥ … 847,590" against "L ≤ 3,110 + 268 = 3,378"; "The bounds are incompatible even when the two eigenbases differ." (l.278–281); J: "≈ 3.2063 × 10^−5" against "Table 2 separately reports J = (3.23 ± 0.08) × 10^−5. The calculation lies within that interval. This is a check on the fitted parameters and conventions." (l.331–333). Moduli displayed l.326–328 (for example "u \| 0.974330 \| 0.225093 \| 0.003770"); no test of them stated.
- **Own summary:** "The quotient supplies the copy count, while the six levels and the relative basis enter the coefficients explicitly." (l.361); "The question of why higher excitations would be physically absent remains open." (l.383).

### 2.5 4.5 `…\Bosons-and-the-Higgs.html`, "The bosons and the Higgs field" (Article 4.5)
- **Fixes:** "Electric charge in units of positive e is q = n/3." (l.235); boson labels "Photon and Z \| (1, 1, 0)", "W⁺ and W⁻ \| (1, 1, ±3)", "Gluons \| (1, 8, 0)", "Physical Higgs \| (0, 1, 0)" (l.244–250; "a trial assignment"); "Put the odd weights at the lower ends. This extra choice reproduces the observed particle orientation." (l.270); "We assign the particle doublets to left-handed spacetime fields." (l.283); the four tree-level constants v, g, g′, λ (l.369–372, as F-INT-29); "s_W² = 1 − m_W²/m_Z² = 0.22334 and e = 0.30849 at this order" (l.374).
- **Data used:** "G_F … 1.1663785(6) × 10⁻⁵ GeV⁻²", "m_W … 80.3625 ± 0.0077 GeV", "m_Z … 91.1879 ± 0.0020 GeV", "m_H … 125.13 ± 0.11 GeV" (l.369–372; "the 2026 Particle Data Group physical constants and gauge and Higgs boson tables", l.364); "α_s = 0.1180 ± 0.0009" (l.374).
- **Tested:** scalar trial "approximately −1,857 GeV². The sign rules out this common free scalar law" (l.257); held-out invisible width: "Each light species contributes 165.88 MeV. Three give 497.65 MeV and four would give 663.54 MeV. The PDG summary table gives 499.3 ± 1.5 MeV for the invisible width." and "The same formula gives 83.89 MeV for one charged lepton, compared with 83.984 ± 0.086 MeV" (l.383); "giving 0.2109. The tabulated value is 0.1515 ± 0.0019." (l.390); "We use both measured masses as inputs and then test a decay rate that we left out of the fit." (l.231); "Any theory with the same light fields and couplings gives the same tree-level result." (l.376).

### 2.6 4.6 `…\Standard-Model-Reconstruction.html`, "Reconstructing the Standard Model" (Article 4.6)
- **Fixes:** ζ, h₁, h₂ under "What we put into the model" (l.267–269); the two waves and their phases (l.270–271; "a model premise", l.274); partner step "T = exp(−3iθ)" (l.273; "Assigning weak partners to that step is a premise."); "Use the normalization 2 tr(t_at_b) = δ_ab." (l.297); "A = J²/3 − ¼, B = t²/9 + C_R/6 − b₀, D = 2N(N + 3)/9 + C_L/3, b₀ = ⅓ for F, b₀ = 1/9 for β." (l.332–334); "every nonzero eigenvalue of 𝒮 is at least 2/9" (l.339); spin "j = ½" (l.276); the charge table l.306–309 ("−3 \| 0 \| 1 \| (−1, 0)", "−2 \| 1 \| 3̄ \| (−⅔, +⅓)", "−1 \| 2 \| 3 \| (−⅓, +⅔)", "0 \| 3 \| 1 \| (0, +1)"); "r₋ = 3, r₊ = 0" (l.374); chirality by H1 (as F-INT-23); weak link "f(X) = 1 − X²" (l.480); hypercharges "h = ½" chosen, then "ℓ = −½ and q = ⅙" (l.664–672); Dirac option (l.527); state counts "28 + 90 = 118" and "28 + 96 = 124" (l.579).
- **Data used:** H1 "66.5 and 33.7 picobarns at polarizations −0.258 and +0.360" (l.431; arXiv 1206.7007); Yukawa matrices and couplings "gₛ = 1.0583, g = 0.63811 and g′ = √(3/5) × 0.467453" (l.539–542; Antusch, Hinze and Saad); neutrino example "approximately 10.00, 13.24 and 51.10" meV with "sin²θ₁₂ = 0.3088, sin²θ₁₃ = 0.02248, sin²θ₂₃ = 0.470 and δ = 212°" (l.543); CKM in the script only, "mixing(.22704,.04275,.00377,1.139)" (l.1664).
- **Tested:** "No measured mass, electric root or preferred colour representation entered." (l.311); "The observed slope chooses the left-handed branch … Its orientation is an observation." (l.433).
- **Own summary:** "The construction reproduces the Standard Model field content under the stated choices … It does not establish that the internal geometry is unique or experimentally confirmed." (l.602); "The angular equation alone fixes none of their values." (l.597).

### 2.7 4.0 `…\particle-reconstruction\index.html`, "Why three generations?" and `Inputs.json`
- **Fixes:** "Requiring the simplest possible variation about every axis selects spin ½." (l.299); "In the chosen units an electric label of one gives one third of a turn on that trip." (l.319); "No masses have entered this calculation. The geometry of the path and the one-unit weak step have." (l.318).
- **Data used:** lepton rest energies "about 0.511, 105.66 and 1,776.93 MeV" (l.277); "499.3 ± 1.5 MeV" (l.385); the 1 TeV numbers "861,600 and 14,010", "3,110 and 268" (l.347), described as "rescaled interaction strengths at a common energy scale" (l.348).
- **Tested:** "Three active497.65 MeV", "Measured499.3 MeV", "Four active663.54 MeV" (l.382–384); "A fourth light neutrino with full ordinary coupling would make the peak much too broad in this comparison." (l.386); one common length across the two quark families: "No number works." (l.347); "The two families gave incompatible answers." (l.345).
- **Inputs.json** (whole, as it stands): "one_TeV_MSbar": "source": "https://arxiv.org/pdf/2510.01312v2#page=14", "table": 2; "Yukawa_eigenvalues": "u": 6.15e-06, "c": 0.00311, "t": 0.8616, "d": 1.35e-05, "s": 0.000268, "b": 0.01401, "e": 2.8227e-06, "mu": 0.00059465, "tau": 0.010101; "CKM_radians": "theta12": 0.22704, "theta23": 0.04275, "theta13": 0.00377, "delta": 1.139; "gauge": "g1_GUT": 0.467453, "g_Y": 0.36208753682693917, "g2": 0.63811, "g3": 1.0583. "on_shell_tree_illustration": "GF_GeV_minus2": 1.1663785e-05, "mW_GeV": 80.3625, "mZ_GeV": 91.1879, "mH_GeV": 125.13, "alpha_s_mZ": 0.118, "held_out_Z_invisible_width_MeV": [499.3, 1.5]. "oscillations": "assumptions": "Dirac, normal ordering, lightest mass chosen", "m1_eV": 0.01, "dm21_eV2": 7.537e-05, "dm31_eV2": 0.002511, "sin2_theta12": 0.3088, "sin2_theta23": 0.47, "sin2_theta13": 0.02248, "delta_degrees": 212.

### 2.8 2.6 `docs\reconstructing-a-quark\reconstructing-a-quark.html`, "Reconstructing a Quark" (Article 2.6; all of the body is on HTML line 219)
- **Fixes:** "y = 3Y_W, t = 2T_W³, n = 3Q, 2n = 3t + y" (formula (1)); "Here we take that result as an input."; "use the abelian circle for the integer hypercharge weight y … It is a modelling choice about the common geometry." (§02); lepton anchor: "Use a neutral neutrino as the lepton anchor. … gives yl=−3." (§03); "3y_q − 3 = 0 ⇒ y_q = 1", "n_u = 2, n_d = −1 ⇒ Q_u = +2/3, Q_d = −1/3" (formulas (5)–(6)), from the mixed anomaly ("We assume this consistency requirement and the specified fermion content"); second route: two returns and a minimum, "Only r = 0 gives H = 3." (§03); "Use a Higgs doublet of weight yh=3" giving "y_u = 4", "y_d = −2", "y_e = −6" (formula (7)); "(θ, s, g) ∈ S¹ × SU(2) × SU(3)" with "twelve internal coordinates" (§04).
- **Data used:** "the observed assignments of the electron and its neutrino" (§01); three colours; PDG 2024 reviews [1], [2], [5]; Foot, Lew and Volkas [8]. No value with decimal digits.
- **Tested:** "Put the measured electric charges of the up and down quarks in a sealed envelope." (§01); "We can open the envelope. The results agree with the standard up-type and down-type assignments. [1]" (§03); "The separate scalar minimum picks the same charge pair under its own assumptions." (§08); "No proton or neutron charge was used to determine the quark hypercharge." … "The resulting colour and electric assignments agree with those of a proton and a neutron." (§06); toy prediction "unity and 1/(1+π²/16)≈0.6185" (§07; "It is not a proposal to send a free quark through a barrier").
- **Own status table (§08):** "Absolute charges \| Conditional \| The neutral lepton and quantum consistency condition fix the offset for this field list."; "Massive quark fields \| Matched \| … The masses are free."; "The most important unresolved choice is how the geometry moves."

### 2.9 2.5 `docs\the-quark-test\the-quark-test.html`, "The Quark Test" (Article 2.5; body on HTML line 219)
- **Fixes:** "Select the fundamental two-component mode of the spin space and identify its left action with physical rotations." (§02); triplet profile and "tr(T^aT^b) = δ^{ab}/2" (§03); electric circle "QY_n = (n/3)Y_n", "three winding units equal one positive elementary charge. That normalisation is a choice." (§04); hypercharges "YW=1/3 gives Qu=1/2+1/6=2/3 and Qd=−1/2+1/6=−1/3" and right-handed "4/3 and −2/3" (§04); "Choose A=σx and B=σz on the copy index." (§05).
- **Data used and test:** "Fan and colleagues measured the positive magnitude ratio g/2=1.00115965218059(13). [7] The tree value is one. The small, precisely resolved excess is where quantum corrections matter. The simple internal construction has not calculated those corrections." (§06); flavour numbers "B=1/3 for each quark, I3=(1/2,−1/2,0) and 𝒮=(0,0,−1)" (§04; [5], [6]).
- **Own status:** "Electric charge \| Conditional \| Higgs vacuum fixes the generator. Hypercharge assignments need an independent constraint." (§07).

### 2.10 L2M `docs\yang-mills-bridge\length-to-mass.html`, "From a colour length to a four-dimensional mass" (8.15 to 8.20; "Research draft · 13 December 2026")
- **Fixes (no values):** "In our symmetric geometry we fix the colour length per radian R_C and the internal wave speed v." (l.310); "take the orthogonal product metric on the finite quotient of U(1) × SU(2) × SU(3), common internal speed v and zero frequency offset." (l.332); "ω_r² = n²ν_E² + j(j + 1)ν_S² + C(a,b)ν_C²,C(a,b) = (a² + ab + b² + 3a + 3b)/3." (l.333); sector "electric winding n = 0", octet "(a,b) = (1,1)" at spin zero (l.317, l.338, l.379); "ω₀ = √3 v/R_C" (l.317); "mc² = ℏω₀ = √3 ℏv/R_C" (l.223); "ℓ₀ = c/ω₀ = cR_C/(√3 v), Δ₀ = ℏc/ℓ₀, m₀ = Δ₀/c²." (l.409); "The extra postulate Q ≥ ℏ yields an energy floor." (l.318).
- **Data used:** none ("a search for MeV, GeV, eV and kg found nothing", the helper reader's note).
- **Tested:** checks of formulas only: "Lean 4.37.0-rc1 with Mathlib checked 14 statements in LengthToMass.lean." (l.544); "On four ct slices of a periodic grid the energy was 3.021930312 against a floor of 1.108512517 in the chosen units." (l.546); "These are checks of formulas and examples. They do not verify the analytic estimates or continuum existence." (l.1054/1067).
- **Open, in its words:** "It predicts a scale to test. It cannot force the answer just by setting the ruler. … Choosing R_C afterwards to reproduce a measured gap would make the match automatic." (l.531); "This is a comparison in specified units. It gives no independent calibration of ω₀." (l.503).

### 2.11 TRF `docs\three-resonant-frequencies\three-resonant-frequencies.html`, "Three resonant frequencies"
- **Fixes:** "f = n v/L, n = 1, 2, 3, …" (l.221); no value of v or L. **Data:** none. **Tested:** "A three-frequency hypothesis tested against one-mode closure and three-colour symmetry." (l.222); outcome: "A single frequency can close on a ring. Three colour components can also share one frequency. A need for three distinct frequencies would have to come from a specific stability law." (l.221).

### 2.12 Section 5 `docs\from-quarks-to-new-particles\` (5.0 to 5.8)
The pages say their numbers do not depend on the internal profiles: 5.1 l.276 "This conclusion survives replacing the internal profiles with ordinary quark labels."; 5.4 l.288 "Replacing the internal profiles with ordinary spin and colour labels changes none of these numbers."; 5.8 l.277 "Replace the internal profiles of 4.4 by ordinary spin and colour labels. Every number survives." No page fixes a constant of the internal space from particle data; the internal labels come from 4.6 (5.1 l.239: "The lowest joint harmonic rule of 4.6 selects the weak pair (−1, 2) in the triplet orientation.").
- **5.2:** a coefficient A ("A has units of MeV", l.239), no value; "The algebra supplies neither the sign nor the size of A." Test: "3096.900 − 2984.09 = 112.81 MeV … A model giving the same energy to every spin coupling of this spatial ground state fails that comparison." (l.249).
- **5.4 (Overlap-and-Mass):** "The first fit gives κ_ucρ = 42.96 MeV." from "Fit uuc \| Σ_c⁺⁺, Σ_c(2520)⁺⁺ \| 2518.41 − 2453.97 = 64.44 ± 0.26" (l.247, l.251); second fit "ssc … 70.7 (+0.8, −0.9)" (l.248). Test: "Check usc \| Ξ′_c⁺, Ξ_c(2645)⁺ \| 2645.17 − 2578.3 = 66.87 ± 0.48" (l.249); "The two fits give a mean gap of 67.57 MeV, high by 0.70 MeV." (l.251). Mass ratio: "the central fit demands r ≈ 125" (l.265); "Matching the central value would require b/a ≈ 124.5." (l.269); "Inverting at the two error limits gives 111 to 140." (l.270); script "near(r,124.524115586)". Test outcome: "Treating the ground wave as unchanged fails this check." (l.278); 5.0 l.270: "We dropped this version of the calculation."
- **5.5 (Doubly-Charmed-Baryons):** anchor "Use LHCb's precision measurement M_u = M(ccu) = 3621.55 ± 0.23 ± 0.30 MeV." (l.248); "M_d = 3621.55 ± 0.38 MeV" (l.249); estimate "≈ 103.96 MeV" (l.256), "M_s ≈ 3725.51 ± 0.40 MeV" (l.257). Test: LHCb "3725.9 ± 1.0 ± 0.2 ± 0.4 ± 0.6" (l.265); "The measured Ω mass exceeds our estimate by just 0.39 MeV, smaller than its statistical uncertainty alone. Yet 103.51 MeV of our 103.96 MeV estimate already came from the spin-zero mesons." (l.282).
- **5.6 (Exotic-Hadrons):** "take the fitted 0.359 MeV deficit as a binding energy ε" (l.283), from "−359 ± 40 (+9, −6) keV" (l.244); "L = ℏc / √(2με) ≈ 197.33 / √(2 × 967 × 0.359) fm ≈ 7.49 fm" (l.284). Test proposed, not made: "Then test the predicted neutral-pion rate and mass distribution." (l.286).
- **5.7 (Internal-Excitations):** "Choose M = 10 TeV for illustration." (l.260); "The excess 2/9 has no units. … would require a new energy scale Λ" (l.240).
- **5.8 (The-Spin-Partner-Test):** "Δ_u ≈ ¾ × 142.014 = 106.5105 MeV" and "Δ_s ≈ ¾ × 143.8 = 107.85 MeV" (l.249); photons "104.99" and "106.33" MeV (l.239–240); "Look for a mean gap near 107.18 MeV and a strange minus up gap difference near +1.34 MeV." (l.242); "We found no reported observation of either spin partner in the public results checked." (l.236); "Fixed decision rule. … reject the exact leading pair at 95% if r^TV^−1r exceeds 5.99. Fit no correction first." (l.276); "Its 64.4–75.9 MeV ccu range and the proposed curve linking the two gaps are both withdrawn." (l.269).
- **Data used across the section:** PDG 2026 baryon and meson tables (for example "938.272 MeV", "134.977 MeV", η_c "2984.09", J/ψ "3096.900", D⁰ "1864.84", D_s "1968.35"); LHCb (arXiv 1707.01621, 1911.08594, 2109.01038, 2603.28456, 2609.21921, 1904.03947); BESIII (arXiv 2203.13782). The script: "All checks passed. These are mathematical checks, not experimental validation." (l.196).

### 2.13 9.2 `docs\three-objects\02-object-geometry.html`, "Geometry of the complete wave"
- **Fixes:** G/H, h₁, h₂, ζ (l.338–343); "Choose one complex scalar F and one complex one-form β." (l.345); quark charges "Thus r = 0, giving charges −e/3 and 2e/3. The minimization is an extra selection rule." (l.361); "the rest frequency is ω_j = v√λ_j/R" (l.387); "Set c = C, s = ct" (l.412); "Normalize f to approach one at infinite distance." (l.430); no values of v or R.
- **Tested:** "(ωR/v)² = ¾ + 4/3 + n² = 37/12 at n = −1, 73/12 at n = 2." (l.400); "All three copies at either charge remain tied. Even a general invariant metric in the scalar test fails the two fitted quark spectra together." (l.402).
- **Open:** "Their numerical mixing and the energies are inputs." (l.402); "Changing v and R by the same factor preserves their ratio." (l.442); "The general choice of an internal clock remains a physical premise." (l.436).

### 2.14 9.3 `…\03-object-granularity.html`, "Granularity and the unit of action"
- **Fixes:** "the proposed return law e^2πiJ/s★ = 1 gives J ∈ s★ℤ" (l.308); "CAL sets s★ = ℏ by calibration." (l.339); "𝒜 = {b in the allowed packet family with Q = Nℏ, N = 1, 2, …} ∪ {0}" (l.340); "If both elementary comparisons are available and calibrated, κ = Q_1 = Q_2 = ℏ." (l.354); odds "P(R) = Σ_o in R F(o)w(o) / Σ_o F(o)w(o)." (l.381); threshold "|A(x,t)| ≤ η, 0 ≤ η < 1" (l.387); worked "At η = ½ the crossing is p★ ≈ 0.271443. For B = 0.3W, shares 0.7 and 0.3 at the band ends give WT ≈ 2.474646." (l.407).
- **Open:** "The observer’s cap, registration window and threshold still need physical values." (l.416); "Selecting it, the earlier NEAREST rule, requires an additional law." (l.389).

### 2.15 9.4 `…\04-object-collapse.html`, "Collapse across the whole history"
- **Fixes:** domain "𝒟_P = {(t, x) | −∞ < t < +∞, x ∈ B_P(t)}" (l.305), "The domain is a premise." (l.308); "There is no fresh draw at each t." (l.307); "w_λ = Σ_j∈Iλ |c_j|²" (l.327); "P_i = m_ip_iv_i / Z, Z = Σ m_jp_jv_j > 0." (l.331); C1 analyser "Γ = 2εω₀/9 and ω̄ = (1 − ε)ω₀ for 0 < ε < 9/10" (l.345); example "p_+ = ¾, W = 19ΓQ/4 and τ★ = 4/(19Γ)" (l.351).
- **Tested:** none on data; "A proposed update should predict the first sign, its recoil, the surviving phase and the later return in the same experiment." (l.406).
- **Open:** "Which readings to match and how to compare the histories across frames remain open." (l.308); "Conservation alone cannot establish which distant events share that reading." (l.337).

### 2.16 9.9 `…\09-collapse-minimum-step.html`, "The minimum collapse step"
- **Fixes:** "d(s) = ‖x‖ + C|t|." (l.306); "d > ℓ_O = (1 − η_max,O)ℏC/E_cap,O" (l.323); "u_★ ≈ 2.331122, M ≈ 0.724611." (l.328), "1/M ≈ 1.380050" (l.330); electron example "E_0 = m_eC² ≈ 0.510999 MeV" ("The mass fit supplies", l.339; NIST electron rest energy, l.383), "ω_0 = E_0/ℏ ≈ 7.76344 × 10^20 s^−1, L = C/ω_0 ≈ 0.386159 pm." (l.340); least steps "4πL/3 ≈ 1.618 pm", "2πL ≈ 2.426 pm", "4πL ≈ 4.853 pm" (l.347–349); "The axiom NEAREST selects a least passing step." (l.357).
- **Tested:** none made; "Decisive test. Fix the modes, the threshold and the allowed displacements independently. … A shorter step than the corresponding bound would then challenge the comparison law." (l.382).

### 2.17 9.10 `…\10-granularity-the-grain.html`, "What the grain resolves"
- **Fixes:** proton spin waves (l.305–307); "Choose η = 1/√3." (l.310), giving "four is exact" (l.312); "τ_O = (1 − η_max,O)ℏ/E_cap,O, ℓ_O = Cτ_O." (l.347); "In the electrically neutral example of §8.16, this frequency is √3 v/R_C" (l.389).
- **Tested:** none on data. **Open:** "The cap and threshold need independent justification." (l.348); "Whether each band must complete its own action cycle remains open." (l.364).

### 2.18 The general-relativity site's Summary pages, as AC2 lists them (not opened by this reader)
AC2 "pages.summaries" (28 rows, from `…\general-relativity\Internal-Spaces\<space>\Summary.html`, seven-space layout): "Fixed" only κ_Q ("By Millikan's 1916 photoelectric measurement"), s_Q ("By Millikan's oil-drop charge step together with κ_Q: s_Q = Δ / κ_Q. It comes out at h/2π.") and G ("By Cavendish's 1798 torsion balance … G = K_tor(θ_2 − θ_1) / (S_2 − S_1)."); I_S "CONVENTION"; every other constant "Not yet fixed", among them s_S and C ("the clock-comparison speed", inertia page). The Fundamental Units page (AC2 "fundamental_units"): "The seven waves carry 27 constants. The historical readings fix three: two constants of the electric space, \(\kappa_Q\) and \(s_Q\), and \(G\)"; "Even \(C\) is on the list: the observations on file do not force its value."

---

## 3. Disagreements between files

Each as two columns, with places. Where a file states which version leads, its words are quoted under the table.

**D-01. G (F-UNI-05).**

| CONST §4 (3 December 2026) | OG X-j (errata 5 December; text of 8 December) and AC2 AN-4 |
|---|---|
| "G \| "6.674 30 x 10-11 m3 kg-1 s-2" \| "0.000 15 x 10-11 m3 kg-1 s-2"" (l.174); "The decision (the author, 3 December 2026, msg_1225: "yes"): G is carried exactly as CODATA 2022 prints it, with its printed standard uncertainty." (l.184) | OG X-j: "since 8 December 2026, msg_1598, the value below is the comparison side's reading only and G is NOT FIXED". AC2: "So G is NOT FIXED until our physics computes the raw torsion-balance readings directly". AN-4 (2 December): anchor "Cavendish 1798 torsion readings", no value. AC2 also lists, not edited: "G. Fixed by torsion-balance readings (Cavendish 1798)." (AXIOMS_GR_v0.4.html:97) |

**D-02. What fixes the unit s (F-GRN-01).**

| SW N5b (18 December) | AN-1 (2 December; via ROOTS) |
|---|---|
| "The register's row AN-1: s is fixed by Planck's action, from Millikan 1916, Phys. Rev. 7, 355 (stopping potentials against the frequencies of spectral lines; the printed slopes are on file, read from page images of the scan)." | "Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT). Millikan 1916 (stopping potentials against spectral lines) and Millikan 1913 (oil-drop timings and voltages) do not fix it: in the object files' words (the Granularity file's K-Q.6), "ħ fixes, by the axiom; Millikan's two routes test it"" |

**D-03. The digits of the Millikan route against ħ (F-UNI-01).**

| AN-1 (ANCHORS_v0.2.md l.85) | AC2, correction C5 and digit check |
|---|---|
| "They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ"; "ħ − 1.04549264 × 10⁻²⁷ erg s = 0.0090791776461563912624 × 10⁻²⁷ erg s"; "Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s" | the published-charge route "(4.774e-10 esu)(4.128e-15 V s)/(300 x 2 pi)", "value_1e-27_erg_s": "1.045492640889294666153855894804367784549"; "percent_below_hbar": "16298900/18931629" = "0.8609348936639314028391323324580256669936"; "hbar_minus_route_1e-27_erg_s": "0.009079176756861725108572108497912960173772"; "times_2pi_1e-27_erg_s": "6.569024 exactly"; verdict: "DIFFERS from the seventh significant digit: the file multiplied the 9-digit display by 2π (E14)"; also "over_bound": "1.736822699993180113210120711996180863398" (route below ħ in Millikan's printed maximum uncertainties) |

**D-04. The label of C's number (F-UNI-02).**

| AN-2 (2 December) | CONST §3.1, §4 (3 December) and AC2 C8 |
|---|---|
| "The number: OBSERVED, named from memory, sources not read in (gap D-5; of `OBSERVATIONS_v0.1.md`, its line 41 …)"; "In m/s, 299 792 458, SI's defining value (I2, IMPORT)" | CONST: "So C has the value N_C m s⁻¹ with zero uncertainty, by construction. … (label: DEFINITION)"; BIPM quoted. AC2 C8: "SI's defining value, DEFINITION (IMPORT), exact; read at its sources"; "gap_D5": "closed for the number; the three test readings stay named from memory" |

Also on C's state: the general-relativity site's inertia Summary page lists a C "Not yet fixed" and the Fundamental Units page says "Even \(C\) is on the list: the observations on file do not force its value." (AC2 F2.4); AN-2: "The author's anchor (msg_872)".

**D-05. The units of length and time (F-UNI-03, F-UNI-04).**

| AN-3, OG M3-e, 1-f, ROOTS 3.3 | CONST §3.1, §4 |
|---|---|
| "One registered vibration … NOT YET REGISTERED"; OG M3-e "The SI metre through C (its value is held by AN-2 …) is a defining value (IMPORT)"; 1-f "follows from the length unit (M3-e) and C" | "The metre … is defined by taking the fixed numerical value of the speed of light in vacuum c to be 299 792 458"; "ΔνCs is 9 192 631 770 Hz," "exact (a defining constant)". AC2 F2.10: "closed **[C2]**: the SI second and metre stand beside AN-3, exact by definition; AN-3 stays NOT YET REGISTERED." |

**D-06. The internal spaces: seven spaces against one quotient (section 1.7; F-INT-01).**

| OG Layer 1 (2 December; msg_1067) | GEOM S3, N2b (18 December; msg_2159) |
|---|---|
| "Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E"; "13 (4 outside, 9 inside)"; X-b "one space per attribute (choice)", FIXED | "The Geometry is E × G/H"; "The mathematics chosen has one internal space, G/H, of dimension 12 (N9f)"; "16". GEOM N2a: "By the author's decision of 18 December (S3) this is superseded for the internal spaces." |

**D-07. "13D" (GEOM S5 DIFFERENCE (2)).**

| dimensions l.217 (as GEOM quotes it) | OG l.41 |
|---|---|
| "Here 13D means the twelve internal coordinates and one time coordinate at a fixed spatial point." | "13 (4 outside, 9 inside)" |

**D-08. The metric on G/H (F-INT-03).**

| Site pages using an orthogonal product or one length | Site pages using a metric that joins directions |
|---|---|
| dimensions l.228 / 4.3 l.267: three lengths R_S, R_C, R_E, "with all reference directions orthogonal"; 9.2 l.398: "equal reference radii R"; L2M l.314, l.332: "the orthogonal product metric" | 4.1 l.290–291: "M = αI₁₂ + YY^T" with "Y = (0, D, m/2)" (GEOM N15b: "M and M⁻¹ join colour directions to the electric one"); 4.2 l.482: "Y = (0, diag(−1, 0, 1), ½)"; 4.3 l.340: "R²M = I₁₂ + yyᵀ" |

GEOM N15c: "Which metric of the family N15a is the Geometry's." is NOT FIXED.

**D-09. κ_Q inside one file (F-UNI-07).**

| AN-7 | AN-11 |
|---|---|
| "The 1916 reading fixes κ_Q, through L5." | "the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)" as "not yet fixed" |

AC2 F2.5: "resolved **[C6]** from the files: AN-7 stands; AN-11's naming of κ_Q is the line in error."

**D-10. The scale of the tick (F-COL-14).**

| OC TM-5 | OR K-1.7 |
|---|---|
| "its scale reference "stops at registry entry 3.3 (just is) and awaits registration" (D7)" | "RL-622: natural scale π/ω_max, "its scale needs omega_max, from the vacuum's energy, A7"; B53 OPEN" |

OR K-1.7: "whether that and RL-622's π/ω_max name one scale is not yet understood. Not a question for the author since CHECK-OBJ (its section 6): a derivation task, `FIX_LOG_2.md`, task T-2." OC TM-5: "whether that and D7's reference name one scale is not yet understood."

**D-11. η_max (F-GRN-15).**

| OR K-M3.5 (4 December) | ROOTS row 2.7 (registry note v0.10) |
|---|---|
| NOT FIXED: "η_max = 0 "for literal orthogonality" in the same pairing (MS A7); otherwise "the separation margin throughout the class"" | "The session's note (v0.10): the author reads it literally (msg_1483): no interference at any relative phase, at other places in time as in space. On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives A4 with eta_max = 0." |

**D-12. The status of NEAREST (F-GRN-27).**

| OR GRN-20 item 5; site 9.9 | site 9.3 |
|---|---|
| OR: "its label (the author's, msg_1102, adopted msg_1107)"; K-X.9 "label AXIOM in the author's words (msg_1102)". 9.9 l.357: "The axiom NEAREST selects a least passing step." | 9.3 l.389: "Selecting it, the earlier NEAREST rule, requires an additional law." |

**D-13. The printed floor of the waiting time and of the step (F-GRN-26).**

| OR GRN-20 / GRN-25; site 9.3, 9.10 | site 9.9 |
|---|---|
| OR "(1 − η)Q/E ≤ \|t\| (MS (32) …)"; "(1 − η)Qc/E ≤ ‖x‖ + c\|t\|"; 9.3 l.391 "\|t\| > (1 − η)Q/E when x = 0"; 9.10 l.340 "\|t\| > τ = (1 − η)Q/E at x = 0" | l.335 "\|t\| ≥ (1 − η)Q/(ME) > (5/4)(1 − η)Q/E."; l.330 "d ≥ (1 − η)QC/(ME)" with "1/M ≈ 1.380050"; l.334 "It strengthens the earlier five-quarters estimate." |

OR GRN-20 item 3 also prints, for pure time at η = 0, "κ ≥ π/2 at η = 0, where MS (32) has 1."

**D-14. R_E and R_S on the site (F-INT-04).**

| 4.3 l.564 (and dimensions l.235 as GEOM quotes it) | 4.3 l.487 |
|---|---|
| "R_S ≈ 17.1 μm per radian"; "The three alternatives for R_E are approximately 1.16 pm, 5.60 fm and 0.333 fm per radian respectively." | "at least 1.158 pm per radian for the electric direction"; "at least 9.866 μm per radian along the spin axis. These are conditional lower bounds on the pure directions, distinct from the optimized quotient lengths." |

**D-15. The U(1) generator's normalization (F-INT-13).**

| GEOM N13a (with 4.1 l.279) | GEOM's literal reading of S14 (4.3 l.267) |
|---|---|
| "The electric direction is the generator i itself, with θ in radians, as Article 4.1 line 279 / 92 has it ("give the electric angle unit weight") and as the term n²/R_E² of Article 4.3 (line 274 / 88) requires" | "Read literally for U(1), this gives the generator 1/√2, a unit generator i/√2 of length R_E per unit of its parameter, and the harmonic e^{inθ} the term n²/(2R_E²)." |

**D-16. What the circle carries, and the hypercharge units (F-INT-12).**

| 2.6 §01–§03 | 2.5 §04 |
|---|---|
| "use the abelian circle for the integer hypercharge weight y"; "y = 3Y_W"; "y_h = 3", "y_q = 1", "y_u = 4", "y_d = −2" | an electric circle, "QY_n = (n/3)Y_n"; "use weak hypercharge YW with the convention in which a Higgs doublet has YW=1"; "YW=1/3" for the left quark doublet; right-handed "4/3 and −2/3" |

**D-17. The odds (F-COL-21).**

| site 9.3 l.381 | site 9.4 l.331 |
|---|---|
| "P(R) = Σ_o in R F(o)w(o) / Σ_o F(o)w(o)." ("the conditional rule") | "P_i = m_ip_iv_i / Z, Z = Σ m_jp_jv_j > 0." |

OC X-7: one odds "in form, on its premises", "(a) = (b) at every option exactly when REGION-ACTION holds (UNTRACED)". 9.4 l.332: "Equal coordinate shares at volumes 1 and 2 give ⅓ and ⅔, while equal channel actions give halves."

**D-18. The neutrino ordering (F-INT-24).**

| 4.0 l.370; 4.3 l.668–674 | 4.6 l.543; Inputs.json |
|---|---|
| "Try the two possible orderings."; 4.3 keeps "NO" and "IO" | "choose normal ordering and a lightest rest energy 10 meV"; "assumptions": "Dirac, normal ordering, lightest mass chosen" |

**D-19. The domain of the Collapse (F-COL-20).**

| OC X-6 | site 9.4 |
|---|---|
| NOT FIXED: ""I think the cosmology work will be required in order for us to get the complete definition" (msg_992); no data named: not yet understood" | l.305 "𝒟_P = {(t, x) \| −∞ < t < +∞, x ∈ B_P(t)}"; l.308 "The domain is a premise." |

**D-20. Pound and Rebka's distance (F-GEO-12).**

| OBSERVATIONS_v0.1.md l.74 (as AC2 quotes it) | OG 1-j; AC2 C7 |
|---|---|
| "0.2, 0.3 and 0.5" | OG: "0.4180057899620224539760689874228447977570, 0.3144740104978679387456974869556406343762 and 0.4780521517831505050336457807178721207771"; AC2: "DOES NOT AGREE: none of the three evaluates to 0.2 (Pound and Rebka 0.42, Chou 0.31, Bothwell 0.48, at two digits)"; AC2 also: "148 ft in metres (0.3048 m/ft)", "“45.11 m”", "45.1104 exactly" |

**D-21. The page of the 1 TeV source.**

| 4.1 l.495 | Inputs.json; 4.4 l.265 link |
|---|---|
| "arXiv:2510.01312v2, Table 2, p. 13" | "https://arxiv.org/pdf/2510.01312v2#page=14" |

**D-22. The general-relativity site's pages against the library (AC2 F2.1, F2.2, F2.6).**

| The library (object files, AN-1) | The general-relativity site's Summary pages (28 to 30 November) |
|---|---|
| s_Q, s_S: the one unit, s = ħ, by the standing-wave axiom (AN-1); OG S-b "I" FREE BY RESULT | s_Q "Fixed" "By Millikan's oil-drop charge step together with κ_Q"; s_S "Not yet fixed"; I_S "CONVENTION" |

AC2 F2.1: "the site pages (28 to 30 November) are behind the library; they are pages to rebuild from the library, not sources for it."

**D-23. The Y of the joined metric (F-INT-03).**

| 4.1 l.291 | 4.1 l.397; 4.2 l.482 |
|---|---|
| "Y = (0, D, m/2)" | "Y(z, t) = (2(2t/3 − z̄)T₃, diag(z) − z̄I₃, t/3)"; "Y = (0, diag(−1, 0, 1), ½)" |

**D-24. The kind of wave (F-INT-07).** GEOM N17d lists four kinds used on four pages (9.2 l.412 real; 4.3 l.238 complex; 4.3 l.300 twisted; 9.2 l.345 one-form). **D-25. The equation of the wave (F-INT-14):** different equations on 4.1, 4.3, 4.4, 4.6, L2M, as listed in the table. **D-26. The status of Q ≥ ℏ (F-GRN-28):** "postulate" (L2M l.318), "calibration" (9.3 l.339), "needs an admission rule" (9.2 l.394).

---

## 4. What this reader did not read

- **The three premise files of 18 December:** read whole (GEOM 478 lines; P2 261; SW 88).
- **OG:** read lines 1 to 260 (Layer 1; Layer 2 for M3, time, electric charge, spin, colour and the head of flavour), 360 to 648 (GEO-X-4 to GEO-X-20; every Layer 3 table; the start of the author's words). Not read: lines 260 to 360 (the Layer 2 blocks of flavour, inertia, the two remaining spaces and GEO-X-1 to GEO-X-3), 648 to 1235 (the author's words beyond item 5, the differences, symbols, cross-space use, what the object does not define, the earlier 26-dimension version, the premise table and the change sections), except the lines a search for "FIXED", "Constants", "Not defined" and "OPEN" returned.
- **OR:** read lines 1 to 462 (Layer 1, every Layer 2 block, every Layer 3 table) and 740 to 755 ("What this object does not define"). Not read: GRN-U and GRN-T (lines 463 to 681), the author's words, cross-space use, differences, symbols, premise table, change sections (681 to 739, 756 to 1190).
- **OC:** read lines 1 to 140 (Layer 1; Layer 2 for M3 and time), 296 to 499 (every Layer 3 table) and 569 to 580. Not read: lines 141 to 295 (the Layer 2 blocks of the internal spaces and "How the spaces sit together", except their "Constants" lines, which a search returned), 500 to 568 and 581 to 974.
- **ROOTS:** read the rows A6, 3.1, 3.2, 3.3, AN-1, AN-2, AN-5, AN-6, the standing-wave axiom, (L), A1, A2, P2, OC-45 in full, and the id and first 140 characters of all 50 rows. Not read: the "excluded" list beyond its first entries; the "sources" list was read.
- **AN:** read whole (AN-1 and AN-2, lines 85 and 86, through ROOTS, which carries their text with a checksum).
- **AC2:** read through extracts made by script: the 11 anchors' summaries, flags and candidate-2 notes; the two candidate anchors; the entry to add (MuLan); the counts; the page lists (summaries, fundamental units, minimum collapse step, patterns A); the 32 flags; the test of the unit; the digit checks that do not agree; and the rows of its 282 constants whose state differs from their file's (only GEO:X-j differs in substance). Not read one by one: the 282 constant rows otherwise, the other 61 digit checks, the 13 corrections' texts, the page-quotation checks.
- **CONST:** read whole.
- **The site:** the pages of section 2 were read in full from their tag-stripped text by eight helper readers (Claude, at this reader's request), each with the same brief; this reader built section 2 from their reports and checked twelve of their quotations against the stripped text (4.1 l.240, l.287, l.288, l.306; 4.3 l.487, l.564; 4.5 l.369, l.383; 4.6 l.431; 5.4 l.251; 5.8 l.242; 9.9 l.328): all twelve agreed character for character. The helper readers opened the original HTML only where a stripped line was unclear. One helper also read `PHYSICS_RULES.md` at the start (the session's hook asked for it).
- **Not opened at all:** `docs\yang-mills-bridge\dimensions.html` and `index.html`, `docs\three-objects\01-objects-framework.html` (quoted here only through GEOM), the other pages of `docs\three-objects\` (05 to 08, 11 to 16, Internal-Spaces-Map, Standing-Waves, index, reviews, sources), `docs\dark-frequencies\` (named by TRF), the check scripts under `docs\particle-reconstruction\Checks\` and `Run-checks.py`, every page of the general-relativity site (known here only through AC2), `PRINCIPLES_DRAFT_v0.7_candidate.md`, `SECONDARY_AXIOMS_v0.7_candidate.md`, `AXIOM_STANDING_WAVES_v0.5.md`, `OBSERVATIONS_v0.1.md`, `THINGS_THAT_JUST_ARE.md`, the ledger `LEDGER_geometry_on_file_2026-12-18.md`, the message files (msg_2149, msg_2159, msg_2160, msg_2162), the IIG and II-gran appendices, `SELECTORS_v0.1.md`, and any Lean file.



