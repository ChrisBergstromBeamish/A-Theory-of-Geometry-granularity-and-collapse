STATE (LIB-ANCHORS, Fri 4 December 2026, 11:43 PST by `date`): DONE, a candidate. THEORY_COMMON read, with the physics instructions handed to this task and the words file; GR_PROMPT.md not read (this file derives nothing: it copies rows and flags where files differ). Read only on every source; three new files under `library\`: this page, `ANCHORS_candidate.json` (the same content, for machines) and `ANCHORS_candidate_build.py` (builds both; every quotation and every value is checked by it against the line it cites). Next: the controlling session's review; the questions of section 9.

# The anchors: a candidate

**What the index promises.** “The anchors. The observations that fix each constant of the Geometry, Granularity and the Collapse, each with its full value, its uncertainty, its unit and its source.” The author (2 December 2026): “Each section should also have a list of all constants in the space, and what is required for it to be unique. We'll show what constants are fixed, and which aren't. For the ones that aren't fixed, we'll show what data would be needed to fix them.”

**What this file is.** A list of what is ON FILE, and only that: the anchors file (`ANCHORS_v0.2.md`), the observations file (`OBSERVATIONS_v0.1.md`), the constants tables (Layer 3) of the three object files, section 5 of the published axioms page, Document 6's reference file of constants, and, on the site, section 4 of the seven “at a Glance” pages, section A of the seven Patterns pages, the Fundamental Units page and the minimum-step page. No value here is new. Each value is copied by the build script from the line it cites, character for character; nothing is rounded and nothing is padded. Where this file adds an evaluation (section 5 only), it says so and shows every digit it computed.

**How to read a row.** Text between “ and ” is the file's own, checked against the line given as `file:line`. Everything else is this file's words. For an `.html` source the line is the page's source line, and the quoted text is that line with its tags removed (a subscript is written with _, a superscript with ^). States are the files' own, read from the first words of each row's State column: FIXED; NOT FIXED; FREE BY RESULT (a constant that a proved result leaves free, so no reading can fix it alone); and POINTER (a row held elsewhere, which its file leaves out of its totals). A fixed row gives its value, uncertainty, unit and anchor; where the row names no observation, the anchor says so, and the row's own words say what fixes it (an axiom, a derivation, a selection, a convention). A row that is not fixed gives the data that would fix it, in the file's words. Rows are grouped by object (the Geometry, Granularity, the Collapse), then by space in the order of the Geometry's line, **M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E**, then what belongs to no single space. The matches between a page's constant and a table's row (section 4) are this file's, by symbol and name; no file states them.

## 0. Sources read, and how much

| Key | File | Read |
|---|---|---|
| AN2 | `LEAN\patterns\reports\unified\axioms_premises\ANCHORS_v0.2.md` | whole |
| OBS | `LEAN\patterns\reports\unified\axioms_premises\OBSERVATIONS_v0.1.md` | whole |
| GEO | `LEAN\patterns\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md` | Layer 3 (lines 429 to 637) |
| GRN | `LEAN\patterns\reports\unified\axioms_premises\OBJECT_GRANULARITY_v0.1.md` | Layer 3 (lines 258 to 461) |
| COL | `LEAN\patterns\reports\unified\axioms_premises\OBJECT_COLLAPSE_v0.1.md` | Layer 3 (lines 298 to 498) |
| AXGR | `GR\AXIOMS_GR_v0.4.html` | section 5 (lines 93 to 99) |
| CONST6 | `GR\doc6\reference\CONSTANTS.md` | whole |
| SUM-Q | `SITES\general-relativity\Internal-Spaces\Electric-Charge\Summary.html` | section 4 (lines 188 to 200) |
| SUM-S | `SITES\general-relativity\Internal-Spaces\Spin-from-Internal-Geometry\Summary.html` | section 4 (lines 216 to 226) |
| SUM-C | `SITES\general-relativity\Internal-Spaces\Color\Summary.html` | section 4 (lines 198 to 208) |
| SUM-F | `SITES\general-relativity\Internal-Spaces\Flavor\Summary.html` | section 4 (lines 191 to 201) |
| SUM-I | `SITES\general-relativity\Internal-Spaces\Inertia\Summary.html` | section 4 (lines 199 to 210) |
| SUM-G | `SITES\general-relativity\Internal-Spaces\Gravitational-Coupling\Summary.html` | section 4 (lines 196 to 209) |
| SUM-E | `SITES\general-relativity\Internal-Spaces\Charge-Coupling\Summary.html` | section 4 (lines 194 to 206) |
| PAT-Q | `SITES\general-relativity\Internal-Spaces\Electric-Charge\Patterns.html` | section A (line 109) |
| PAT-S | `SITES\general-relativity\Internal-Spaces\Spin-from-Internal-Geometry\Patterns.html` | section A (line 114) |
| PAT-C | `SITES\general-relativity\Internal-Spaces\Color\Patterns.html` | section A (line 128) |
| PAT-F | `SITES\general-relativity\Internal-Spaces\Flavor\Patterns.html` | section A (line 108) |
| PAT-I | `SITES\general-relativity\Internal-Spaces\Inertia\Patterns.html` | section A (lines 93 to 96) |
| PAT-G | `SITES\general-relativity\Internal-Spaces\Gravitational-Coupling\Patterns.html` | section A (lines 113 to 116) |
| PAT-E | `SITES\general-relativity\Internal-Spaces\Charge-Coupling\Patterns.html` | section A (line 113) |
| FU | `SITES\general-relativity\Relativity\The-Fundamental-Units-of-Distance-and-Velocity\The-Fundamental-Units-of-Distance-and-Velocity.html` | whole (its index.html is the same file, byte for byte) |
| MCS | `SITES\general-relativity\Bridge\Minimum-Collapse-Step\Minimum-Collapse-Step.html` | section 3.1 and section 6.1 (lines 78 to 88, 278 to 287); the rest by search (its index.html is the same file, byte for byte) |

## 1. How many rows, in each state

| Object | Rows | FIXED | NOT FIXED | FREE BY RESULT | POINTER (left out of the file's totals) |
|---|---|---|---|---|---|
| the Geometry | 97 | 35 | 51 | 5 | 6 |
| Granularity | 95 | 46 | 39 | 2 | 8 |
| the Collapse | 90 | 37 | 38 | 2 | 13 |
| all three | 282 | 118 | 128 | 9 | 27 |

These are the files' own totals, row for row: the Geometry's “91 items · 35 FIXED · 51 NOT FIXED · 5 FREE BY RESULT”, Granularity's “items 87, fixed 46, not fixed 39, free by result 2” and the Collapse's “77 items; FIXED 37; NOT FIXED 38; FREE BY RESULT 2” all come out again when the build script reads the State column of every row. Of the 118 FIXED rows, 14 are fixed by an observation or carry a number that an anchor holds: GEO:1-c, GEO:Q-d, GEO:Q-k, GEO:S-f, GEO:X-h, GRN:K-Q.6, GRN:K-C.4, GRN:K-F.4, GRN:K-I.4, GRN:K-G.3, GRN:K-E.3, GRN:K-X.2, COL:TM-10, COL:S-1. Nine of these carry AN-1's number: the eight rows of the one unit s = ħ (GEO:X-h; GRN:K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3, K-E.3, K-X.2) and the Collapse's trigger threshold 𝒜_c = s* (COL:S-1). Every other FIXED row is a choice, a function, a zero or an identity, fixed by an axiom, a derivation, a selection or a convention, as its row says. The anchors (section 2): AN-1, AN-2, AN-8 and AN-10 carry a fixed value or unit; AN-4, AN-5 and AN-7 name the observation and hold no value for the constant itself in the AX files; AN-3, AN-6, AN-9 and AN-11 are not fixed. Flags (section 8): 32 in all (3 values with no source named; 10 values, states or anchors that two files give differently; 5 constants used that no table lists; 10 values under about ten significant digits with no stated uncertainty; 4 other findings), touching 38 table rows. Digit checks (section 5): 48 run; 1 does not agree; the rest agree as section 5 says.

## 2. The anchors, AN-1 to AN-11 (`ANCHORS_v0.2.md`), the homes of the fixed values

Every entry gives the anchors file's line, its entry in the observations file, and the anchors file's own columns, word for word, in the JSON. Here: the state, the value, its uncertainty, its unit, the anchor, its source, and the tests, quoted.

### AN-1. ħ (s* = s = s_Q, the one unit) · FIXED

- **On file:** `ANCHORS_v0.2.md:85`; `OBSERVATIONS_v0.1.md:29-35`.
- **Value:** “h = 6.62607015 × 10⁻³⁴ J s exactly” (ANCHORS_v0.2.md:85); “ħ = h/(2π) = 1.0545718176461563912624280033 × 10⁻³⁴ J s (40-digit evaluation, 29 significant digits shown” (ANCHORS_v0.2.md:85)
- **Uncertainty:** “its uncertainty is zero by the SI definition” (ANCHORS_v0.2.md:85)
- **Unit:** J s (also erg s on the same line)
- **Anchor:** “Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT).” (ANCHORS_v0.2.md:85)
- **How the unit is fixed:** “**One unit, s = ħ, by the standing-wave axiom:**” (ANCHORS_v0.2.md:85)
- **Source, as the file names it:** “SI defining value, IMPORT” (ANCHORS_v0.2.md:85)
- **Tests:** “the two routes for s_Q are the published-charge route, 1.04549264 × 10⁻²⁷ erg s, and drops 1–57 with the sodium slope, 1.04587872 × 10⁻²⁷ erg s, "with propagated uncertainty 0.00568 × 10⁻²⁷ erg s under the stated apparatus assumptions"; no uncertainty for the published-charge route is given in the source quoted” (ANCHORS_v0.2.md:85); “They lie 0.86093497799148987475% and 0.82432485874311616493% below ħ” (ANCHORS_v0.2.md:85)
- **Flags:** F2.1, F4.4, F4.5.

### AN-2. C · FIXED

- **On file:** `ANCHORS_v0.2.md:86`; `OBSERVATIONS_v0.1.md:37-43`.
- **Value:** “In m/s, 299 792 458, SI's defining value (I2, IMPORT)” (ANCHORS_v0.2.md:86)
- **Uncertainty:** “299 792 458 m s⁻¹, exact” (ANCHORS_v0.2.md:86)
- **Unit:** m/s
- **Anchor:** “The author's anchor (msg_872). Its number: that light moves at the one speed K that composition leaves unchanged (O-LIGHT; SR-L17), read as the measured speed of light.” (ANCHORS_v0.2.md:86)
- **Label of the number:** “The number: OBSERVED, named from memory, sources not read in (gap D-5;” (ANCHORS_v0.2.md:86)
- **Source, as the file names it:** “"299 792 458 m s⁻¹, exact (SI defining value; II-M, NIST SP 330 §2, IMPORT for the number)"” (ANCHORS_v0.2.md:86)
- **Tests:** “SR-1 4.3, named from memory: a body's speed against its energy near C (Bertozzi 1964, through H = γE₀); a moving clock's rate (Ives and Stilwell 1938, through q = √(1 − v²/C²)); light from fast sources (Alväger and others 1964).” (ANCHORS_v0.2.md:86)
- **Flags:** F2.4, F4.2.

### AN-3. one registered vibration (the size) · NOT FIXED

- **On file:** `ANCHORS_v0.2.md:87`; `OBSERVATIONS_v0.1.md:45-51`.
- **Data that would fix it:** “NOT YET REGISTERED” (ANCHORS_v0.2.md:87); “A candidate: an internal speed registered on the same rulers and clock as C (SPEED-3 A-MEASURE). Question 10 is with the author.” (ANCHORS_v0.2.md:87)

### AN-4. G · NAMED, NO VALUE ON FILE in the AX files (the Geometry's row X-j: NOT FIXED on file)

- **On file:** `ANCHORS_v0.2.md:88`; `OBSERVATIONS_v0.1.md:53-59`.
- **Anchor:** “Cavendish 1798 torsion readings: a calibrated torsion contrast, G = κ_tor Δθ/ΔS, through the reductions L7 and L8 (IMPORT)” (ANCHORS_v0.2.md:88)
- **Source, as the file names it:** “Cavendish 1798, Phil. Trans. 88, 469” (OBSERVATIONS_v0.1.md:55)
- **Readings on file:** “the printed mean density of the Earth is 5.48 times that of water (p. 521). Poynting 1894 (p. 45) corrects Cavendish's addition: 5.448 ± 0.033.” (OBSERVATIONS_v0.1.md:55)
- **A value in another file:** “"6.674 30 x 10-11 m3 kg-1 s-2" \| "0.000 15 x 10-11 m3 kg-1 s-2"” (doc6\reference\CONSTANTS.md:174)
- **Established physics, in the file's words:** “**Flag (rule 8):** inside its reduction, one universal G sets the response of every energy. That is GR1, equal fall” (ANCHORS_v0.2.md:88)
- **Flags:** F2.3, F5.4.

### AN-5. L = 2G𝓜/C² · NAMED, NO VALUE FOR A NAMED BODY ON FILE (the Geometry's row 1-k: NOT FIXED on file)

- **On file:** `ANCHORS_v0.2.md:89`; `OBSERVATIONS_v0.1.md:61-77`.
- **Anchor:** “Newton's law far from the body (L1): orbits far away. Named from memory: the period and radius of an orbit give G𝓜.” (ANCHORS_v0.2.md:89)
- **The general form in another file:** “From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED)” (AXIOMS_GR_v0.4.html:98)
- **Tests:** “SURF: a surface spectral line of a compact body with L/R measured without general relativity.” (ANCHORS_v0.2.md:89)
- **Established physics, in the file's words:** “L1's one universal G is GR1 (flag as AN-4).” (ANCHORS_v0.2.md:89)
- **Flags:** F2.8.

### AN-6. α · NOT FIXED

- **On file:** `ANCHORS_v0.2.md:90`; `OBSERVATIONS_v0.1.md:79-85`.
- **Data that would fix it:** “To register: a calibrated force between registered charge counts at a registered separation” (ANCHORS_v0.2.md:90)
- **Flags:** F3.4.

### AN-7. κ_Q and e · FIXED through IMPORT reductions (no value of κ_Q itself on file)

- **On file:** `ANCHORS_v0.2.md:91`; `OBSERVATIONS_v0.1.md:87-93`.
- **Readings on file:** “The printed slopes are dV/dν = 4.124 × 10⁻¹⁵ V s (Fig. 6) and 4.131 × 10⁻¹⁵ (Table II, the mean of the line pairs). The sodium slope is printed as 4.128 × 10⁻¹⁵” (OBSERVATIONS_v0.1.md:31); “Printed result: e = 4.774 ± 0.009 × 10⁻¹⁰ esu.” (OBSERVATIONS_v0.1.md:89)
- **Anchor:** “The 1916 reading fixes κ_Q, through L5.” (ANCHORS_v0.2.md:91)
- **Label:** “OBSERVED raw readings, fixed only through the reductions L5 and L6 (IMPORT) and the primitive-step identification (inventory 4.5)” (ANCHORS_v0.2.md:91)
- **Source, as the file names it:** “Millikan 1913, Phys. Rev. 2, 109” (OBSERVATIONS_v0.1.md:89)
- **Flags:** F2.5.

### AN-8. e = q_p > 0, Q = q/e · FIXED (a unit by convention)

- **On file:** `ANCHORS_v0.2.md:92`; `OBSERVATIONS_v0.1.md:95-101`.
- **Anchor:** “charge readings against the proton's charge” (ANCHORS_v0.2.md:92)
- **Tests:** “1.000000000003 ± 0.000000000016 (OC-8; DISK-L)” (OBSERVATIONS_v0.1.md:100)

### AN-9. λ_G · NOT FIXED

- **On file:** `ANCHORS_v0.2.md:93`; `OBSERVATIONS_v0.1.md:103-109`.
- **Data that would fix it:** “Named: a differential release of two bodies with different s_G in an independently measured varying tide (cG_tide, PILOT-P P7); a rotated held receiver, 1 + λ_Gχ/2. One fixes, another tests.” (ANCHORS_v0.2.md:93)
- **Established physics, in the file's words:** “General relativity's premise is λ_G = 0 (GR1), and the burden is on it.” (ANCHORS_v0.2.md:93)

### AN-10. c/a of the spin readout · FIXED

- **On file:** `ANCHORS_v0.2.md:94`; `OBSERVATIONS_v0.1.md:111-117`.
- **Value:** “c/a = 3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets” (ANCHORS_v0.2.md:94)
- **Uncertainty:** “3.05 ± 0.09 (LH2)” (ANCHORS_v0.2.md:94)
- **Unit:** none stated
- **Anchor:** “Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies” (ANCHORS_v0.2.md:94)
- **Source, as the file names it:** “DISK: `LEAN\patterns\evidence\UNI-41\del\III-delta\pavan2001_TRIUMF_piplus_p_dsdo.csv`.” (OBSERVATIONS_v0.1.md:113)

### AN-11. the constants not yet fixed · NOT FIXED (a list)

- **On file:** `ANCHORS_v0.2.md:95`; `OBSERVATIONS_v0.1.md:119-124`.
- **Data that would fix it:** “each by its named observation, once read (FUND-1 `NotForced.<name>`; T506 to T512)” (ANCHORS_v0.2.md:95)
- **Note:** “the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)” (ANCHORS_v0.2.md:95)
- **Flags:** F2.5.

**Candidate anchors that no document has placed** (`OBSERVATIONS_v0.1.md`, “Candidate anchors that the packets name for a number but no document has placed”):

- **CA-1** (NOT PLACED (a candidate anchor)): constant “The range of the between-particle overlap” (OBSERVATIONS_v0.1.md:132); value “λ_meas = 5.576 712 99 (99) × 10⁻¹³ m” (OBSERVATIONS_v0.1.md:132); source “Dewey and Kessler 2000 (GAMS4)” (OBSERVATIONS_v0.1.md:132); label “OBSERVED through λ = 2d sin θ with the optically calibrated silicon spacing (IMPORT)” (OBSERVATIONS_v0.1.md:132).
- **CA-2** (NOT PLACED (a candidate anchor; OUTSIDE)): constant “p, the odds per attempt” (OBSERVATIONS_v0.1.md:133); value none on file; source “**DT.** Decay-time bins of one nuclide.” (OBSERVATIONS_v0.1.md:133).

## 3. The constants, by object and space (the Layer 3 tables)

### 3.1 The Geometry (`OBJECT_GEOMETRY_v0.1.md`)

#### The Geometry · M³ (“Layer 3. Constants of M3”) · FIXED 2, NOT FIXED 6, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| M3-a | “dimension (choice)” | FIXED | **Value:** “3, exact” **Uncertainty:** exact (a whole number) **Unit:** none (a number of dimensions) **Anchor:** none: no observation; the row names the axiom A1 **Fixed by, in the row's words:** “A1; CB-0's ℝ³” | 435 |  |
| M3-b | “topology (choice)” | NOT FIXED | **Would fix it:** “It is not yet understood what fixes it: nothing on file names an observation. Nothing on file rests on another topology.” **On file now:** “on file only as the stand-ins ℝ³ (CB-0, draft) and `Fin 3 → ℝ`” | 436 |  |
| M3-c | “smooth structure (choice)” | NOT FIXED | **Would fix it:** “Not yet understood what fixes it. Every derivative (the clock step, FD's continuous F) uses it as mathematics.” **On file now:** “SA-2 gives regularity only "where a step names it"; Lean's derivatives use ℝ's standard structure, not stated as physics” | 437 |  |
| M3-d | “orientation (choice)” | NOT FIXED | **Would fix it:** “Not yet understood what fixes it. Nothing on file rests on it.” **On file now:** “no statement on file” | 438 |  |
| M3-e | “length unit (convention or number)” | NOT FIXED | **Would fix it:** “A registered vibration; candidate SPEED-3 (a), a same-tag size and rate pair with the internal ruler registered on the same rulers and clock as C (OBS AN-3; DO-12). Not on file. Every length in metres rests on it.” **On file now:** “AN-3, "one registered vibration": NOT YET REGISTERED (OBS AN-3); with AN-1 and AN-2 it fixes every unit (`three_fundamental`). The SI metre through C (its value is held by AN-2, `ANCHORS_v0.2.md`) is a defining value (IMPORT)” | 439 | F2.10 |
| M3-f | “one-body radial ruler (function); with it, the odds' local factor for gravity, one body (a row of GEO-X-19)” | FIXED | **Value:** “B(r) = 1/√(1 − L/r), r > L; sideways rulers A's (premise 4). The local factor: w = 1/f, f = √(1 − L/r) for r > L” **Uncertainty:** not a number (a function); L per named body is row 1-k, NOT FIXED on file **Unit:** none stated in the row **Anchor:** none for the function's form; L per body: AN-5 **Fixed by, in the row's words:** “(L per body: row 1-k)” | 440 |  |
| M3-g | “rulers between bodies (function); with them, the odds' local factor for several bodies and for the other forces (a row of GEO-X-19)” | NOT FIXED | **Would fix it:** “R7's rulers between two bodies; then "the clock at the place where an accelerometer at rest reads zero, with the arrangement named by measurements" (PR §4 item 4); TWO, not yet made. For the other forces (GEO-X-19): electric, AN-6, to register; strong and weak, not yet understood what fixes it. Rests: G3's two-body line; `eq35_any_arrangement`; the odds' local factor; F1 for every force except one-body gravity; central result 7.” **On file now:** “on file only on RC-1, RC-3 (retired); the two-body w is not on file (GEO-X-19, with the Collapse file's M-4 moved there)” | 441 | F3.4 |
| M3-h | “placement ι_{a,T} of internal points (function per preparation)” | NOT FIXED | **Would fix it:** “"Resolve external positions or moments at independently identified internal nodes, phases or orientations" (IIG Appendix D). Rests: particle size, node separation, daughter locations.” **On file now:** “none on file” | 442 |  |

#### The Geometry · M¹ (“Layer 3. Constants of time (1)”) · FIXED 6, NOT FIXED 4, FREE BY RESULT 0, POINTER 2

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| 1-a | “dimension (choice)” | FIXED | **Value:** “1, exact” **Uncertainty:** exact (a whole number) **Unit:** none (a number of dimensions) **Anchor:** none: no observation; the row names the axiom A1 **Fixed by, in the row's words:** “A1; CB-0's t ∈ ℝ” | 454 |  |
| 1-b | “signature of A1's "3,1" beyond one event (choice)” | NOT FIXED | **Would fix it:** “Not yet understood what fixes it. Not to be settled from general relativity's one metric (RC-10). Nothing on file rests on a global signature (SA-4).” **On file now:** “stated nowhere; on file A1's "3,1" is a count (CB-0; `Fin 4 → ℝ`)” | 455 |  |
| 1-c | “κ at one event (number)” | FIXED | **Value:** “κ = 1/C² > 0” **Uncertainty:** none stated in the row; exact once C is (C is exact by the SI definition, AN-2) **Unit:** not stated in the row **Anchor:** AN-2 (C), by the row's citation of registry 3.2; the sign κ > 0 from O-MOTION **Fixed by, in the row's words:** “SR-L5, SR-L6, SR-L11 with O-MOTION, OBSERVED; registry 3.2, `hκc`” **The anchor's source, as the files name it:** “**C, the unit of every speed** (registry 3.2)” (ANCHORS_v0.2.md:86); “O-MOTION: the energy of motion is not zero. It fixes the sign κ > 0, not its value;” (ANCHORS_v0.2.md:108) | 456 |  |
| 1-d | “C (unit; number)” | POINTER | **Held by:** “held by AN-2 (a pointer; not counted here)” **The row keeps:** “C, the unit of every speed (registry 3.2, msg_872), is held by anchor AN-2 (`ANCHORS_v0.2.md`), which holds its value and its label; this row's text before the correction round is in `OBJECT_GEOMETRY_v0.1.before_CO-7_2026-12-02.md`. Kept here: its observation O-LIGHT is "named from memory, sources not read in" (gap D-5 of `OBSERVATIONS_v0.1.md`, cited at its line 41; not this file's D-5)” **On the site:** Inertia\Summary.html:206 (C, “Not yet fixed”). | 457 | F2.4 |
| 1-e | “an order of t (choice)” | NOT FIXED | **Would fix it:** “Not yet understood whether one is needed or what would fix it. Nothing on file rests on it.” **On file now:** “CB-0 uses "no order on t"” | 458 |  |
| 1-f | “time unit (convention or number)” | NOT FIXED | **Would fix it:** “As M3-e.” **On file now:** “follows from the length unit (M3-e) and C (`three_fundamental`)” | 459 | F2.10 |
| 1-g | “far normalization (convention)” | FIXED | **Value:** “f → 1 far away (`FarNormalized`, SA-7, DEFINITION); choosing A marks no frame (SA-7's one-line derivation, not in Lean)” **Uncertainty:** none stated in the row (the row's kind: convention) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 460 |  |
| 1-h | “scale λ of a moving frame's clocks and rulers (number)” | FIXED | **Value:** “λ = 1” **Uncertainty:** exact **Unit:** none (a scale factor) **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “by L-7 with L-4 (`scale_closed_by_unmarked`)” | 461 |  |
| 1-i | “power n in the count 𝓜/fⁿ (number)” | FIXED | **Value:** “n = 1” **Uncertainty:** exact **Unit:** none (a power) **Anchor:** none: no observation fixes it on file; the row names A3, and the observation that would fix n alone, SURF, not yet made **Fixed by, in the row's words:** “n = 1, by A3 (`update_power_forces_one`, `countCloses_power_iff`)” **Test:** “The observation that would fix n alone: SURF, "at L/R = 0.3445 the surface redshift is 20.8% for n = 0 and 23.5% for n = 1" (the source gives these digits); not yet made” | 462 | F4.10 |
| 1-j | “one-body clock (function)” | FIXED | **Value:** “f(r) = √(1 − L/r), r > L (OB-6)” **Uncertainty:** not a number (a function); L per named body is row 1-k, NOT FIXED on file **Unit:** none stated in the row **Anchor:** none for the function's form; L per body: AN-5 **Fixed by, in the row's words:** “f(r) = √(1 − L/r), r > L (OB-6)” **The anchor's source, as the files name it:** “Pound and Rebka 1960, PRL 4, 337” (OBSERVATIONS_v0.1.md:70); “Chou et al. 2010, Science 329, 1630” (OBSERVATIONS_v0.1.md:71); “Bothwell et al. 2022, Nature 602, 420” (OBSERVATIONS_v0.1.md:72); “Take the survey value on disk, g = 9.796 m/s² (Bothwell, USGS).” (OBSERVATIONS_v0.1.md:74) **Test:** “Tested at first order by clocks at two heights (OBS AN-5): Pound and Rebka 1960, −(5.13 ± 0.51) × 10⁻¹⁵ over two-way 45.11 m; Chou 2010, (4.1 ± 1.6) × 10⁻¹⁷ over 33 cm; Bothwell 2022, −9.8 (2.3) × 10⁻²⁰ per mm; against g/C² = 1.09 × 10⁻¹⁶ per metre with g = 9.796 m/s² (the sources give two to four digits).” | 463 | F4.6 |
| 1-k | “L of a named body (number)” | NOT FIXED | **Would fix it:** “"An orbit's period and radius give G𝓜" (OBS AN-5, MEMORY): no number for a named body is on file. Rests: every numerical clock, ruler and boundary of that body.” **On file now:** “L = 2G𝓜/C², fixed per body by Newton's law far away (AN-5, P9 `NewtonFarAway`)” | 464 |  |
| 1-l | “the moment "at once" between separated bodies (convention or function)” | POINTER | **Held by:** “held by the Collapse, COL-10 with TM-3 (a pointer; not counted here)” **The row keeps:** “MISSING (DA T-18; SR-1 gap D-7); NOT FIXED. Its home since the correction round: COL-10 with TM-3, the Collapse file (msg_1101)” | 465 |  |

#### The Geometry · K_Q (“Layer 3. Constants of electric charge”) · FIXED 6, NOT FIXED 4, FREE BY RESULT 1, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| Q-a | “L_Q, internal length (number)” | NOT FIXED | **Would fix it:** “"The length measurement cannot be dropped" (`Needed.Constants.cQ_len`, line 65): a registered endpoint length with a counted degree, v = Lω_n/(nπ) (IIG line 693). Not on file: "No primary instrument series with an uncertainty reduction was supplied for fixing a physical internal size" (IIG line 689). Rests: every absolute length and speed of K_Q.” **On file now:** “`Unfixed.Constants.LQ` (FORM main line 62)” **On the site:** Electric-Charge\Summary.html:194 (L_Q, “Not yet fixed”). | 477 |  |
| Q-b | “v_Q, internal speed (number)” | NOT FIXED | **Would fix it:** “"The timed harmonic cannot be dropped" (`cQ_mode`, line 66): a timed ω_n of counted degree, with L_Q. Not on file. SPEED-C (v = C) is a HINT, a named hypothesis only.” **On file now:** “`Unfixed.Constants.vQ` (line 63)” **On the site:** Electric-Charge\Summary.html:195 (v_Q, “Not yet fixed”). | 478 |  |
| Q-c | “α_Q, energy·time²/internal length (number)” | NOT FIXED | **Would fix it:** “"The delivered energy cannot be dropped" (`cQ_energy`, line 67): μ_Q = 2E/[ω²(A² + B²)], α_Q = 2μ_Q/L_Q, with independently calibrated quadratures and energy (IIG line 695). Not on file.” **On file now:** “`Unfixed.Constants.αQ` (line 64)” **On the site:** Electric-Charge\Summary.html:196 (α_Q, “Not yet fixed”). | 479 |  |
| Q-d | “κ_Q, charge/action (number)” | FIXED | **Value:** “κ_Q = 2π/S_V” **Inputs on file:** “Millikan 1916 (OBS AN-1): 4.124 × 10⁻¹⁵ V s (Fig. 6), 4.131 × 10⁻¹⁵ V s (Table II), sodium printed 4.128 × 10⁻¹⁵ V s; lithium 4.141 and 4.134 × 10⁻¹⁵ V s.” **Note:** No value of κ_Q itself is written on file: the row gives the relation and the slopes S_V, and does not say which slope fixes it. **Uncertainty:** “The source gives four digits and prints no uncertainty for the slopes ("perhaps as much as 1 per cent" for lithium).” **Decision on it:** “An explicit decision on this uncertainty (RL-148, RL-151) is not on file.” **Unit:** V s for the slopes S_V; κ_Q is charge/action (the row's kind) **Anchor:** AN-7: Millikan 1916's stopping potentials, through the reductions L5 and L8 (IMPORT) **Fixed by, in the row's words:** “Through L5 (photoelectric relation, IMPORT) and a volt conversion with 3 × 10¹⁰ (L8; QS-14).” **The anchor's source, as the files name it:** “The 1916 reading fixes κ_Q, through L5.” (ANCHORS_v0.2.md:91); “Millikan 1916, Phys. Rev. 7, 355: stopping potentials against the frequencies of spectral lines on sodium and lithium surfaces.” (OBSERVATIONS_v0.1.md:31); “DISK: `LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md`, section 2” (OBSERVATIONS_v0.1.md:31) **Test:** “Held out: lithium, 0.23% above sodium.” **On the site:** Electric-Charge\Summary.html:192 (κ_Q, “Fixed”). | 480 | F2.5, F4.1, F4.2 |
| Q-e | “s_Q, action (number)” | POINTER | **Held by:** “held by AN-1 (a pointer; not counted here)” **The row keeps:** “s_Q = s_* = s = ħ by the standing-wave axiom (GEO-X-6; X-h); AN-1 (`ANCHORS_v0.2.md`) holds "One unit for every space: s_Q = s_* = s = ħ", ħ at every digit, the two routes for s_Q (`minimum-scale\README.md`, "Measured action": the published-charge route; drops 1–57 with the sodium slope) with their values, their propagated uncertainty and their distances below ħ; the home's state is the state (before this fix round this row read "DEFINED (one unit; AXIOM; AN-1), counted FIXED", with those six values at every digit; that text is in `OBJECT_GEOMETRY_v0.1.before_CO-8b_2026-12-02.md`). Kept here, because AN-1 does not hold them: Millikan's value is a test of the unit, not a second definition: "under (a), s_Q = ħ follows, and Millikan's step for s_Q becomes a test of the unit" (DA line 286, T-06). The test: s_Q = Δ·S_V/(2π) (main line 59), Δ = κ_Qs_Q the primitive step (step relation, UNTRACED). Millikan 1913 (OBS AN-7): e = 4.774 ± 0.009 × 10⁻¹⁰ esu; e^(2/3) = 61.13 × 10⁻⁸ and b = 0.0006254 from the graph (four digits), through L6 (Stokes's drag with the slip correction, IMPORT). Held out: drop 58. A direct comparison of the spin step with the electric step (s_Q against s_S by a registered packet comparison) is not on file (OBS AN-1; X-h).” **On the site:** Electric-Charge\Summary.html:193 (s_Q, “Fixed”). | 481 | F2.1, F4.3 |
| Q-f | “the Form's choices: dimension 1, interval, fixed ends, oriented value plane, quadratic action with equal coefficients, the turn R_ψ on all modes (choices)” | FIXED | **Value:** “P1 to P4, P6, TURN-Q (UNTRACED; SEL-01 returned on 2 December: "The Form as a whole: sufficient, not unique." and "TURN-Q, the turn that reads the charge: unique among the two closed turns on file, on the domain D-SPACE", `SELECTORS_v0.1.md` lines 15, 21)” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 482 |  |
| Q-g | “τ_Q's identification with a frame's clock (function)” | NOT FIXED | **Would fix it:** “"an identification of τ_Q with a clock in the external preparation" (GEO-page §9); not on file. Rests: Q's rate on A's clock.” **On file now:** “FORM gap 41” | 483 |  |
| Q-h | “the zero endpoint current (a needed zero)” | FIXED | **Value:** “−α_Qv_Q²ε(u, u_ξ) = 0 at ξ = 0, L_Q (P4; DERIVED)” **Uncertainty:** none stated in the row (the row's kind: a needed zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 484 |  |
| Q-i | “the zero cross integrals ∫sin(k_nξ)sin(k_jξ)dξ = 0, n ≠ j (needed zeros)” | FIXED | **Value:** “DERIVED (`sine_orthogonality`)” **Uncertainty:** none stated in the row (the row's kind: needed zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 485 |  |
| Q-j | “the common scale b: L_Q, v_Q ↦ bL_Q, bv_Q, α_Q ↦ α_Q/b” | FREE BY RESULT | **Free by:** “"preserves frequencies and modal energy at fixed quadratures" (IIG line 693)” | 486 |  |
| Q-k | “the unit of charge (convention)” | FIXED | **Value:** “e = q_p > 0, Q = q/e” **Uncertainty:** a unit by convention; its test carries one **Unit:** the proton's charge **Anchor:** AN-8: charge readings against the proton's charge (the reference UNTRACED, IMPORT) **Fixed by, in the row's words:** “(AN-8; the reference UNTRACED, QS-10B, IMPORT, AS-P02)” **The anchor's source, as the files name it:** “charge readings against the proton's charge” (ANCHORS_v0.2.md:92); “PDG 2026 S016CMR compares the antiproton's charge per rest energy with the proton's: 1.000000000003 ± 0.000000000016 (OC-8; DISK-L).” (OBSERVATIONS_v0.1.md:100) **Test:** “Tested: S016CMR, 1.000000000003 ± 0.000000000016 (OBS AN-8)” | 487 |  |
| Q-l | “Free evolution between collapses (function)” | FIXED | **Value:** “E_Q and J_Q kept (`free_evolution_conserves`), on P1 to P4 (UNTRACED; each the output of SEL-01 with the verdict "Sufficient", COL-31). Its Layer 2 entry: GEO-X-20. Moved here in the fix round after the second check, word for word, from the Collapse file's row Q-6 (`OBJECT_COLLAPSE_v0.1.before_CO-8b_2026-12-02.md`), which points here” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 488 |  |

#### The Geometry · K_S (“Layer 3. Constants of spin”) · FIXED 4, NOT FIXED 4, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| S-a | “Ω, angular distance/time (number)” | NOT FIXED | **Would fix it:** “A timed lowest mode; "Use another spin harmonic, an independent angular-impulse reading" (IIG line 696). Not on file.” **On file now:** “ω₀ = √3Ω” **On the site:** Spin-from-Internal-Geometry\Summary.html:220 (Ω_S, “Not yet fixed”). | 500 | F5.1 |
| S-b | “I, energy·time² (number)” | NOT FIXED | **Would fix it:** “Independently calibrated amplitude and action of the packet (IIG line 695). Not on file.” **On file now:** “I = Q/(ω₀\|A\|²)” **On the site:** Spin-from-Internal-Geometry\Summary.html:222 (I_S, “CONVENTION”). | 501 | F2.6 |
| S-c | “s_*, the spin action unit (number)” | POINTER | **Held by:** “held by AN-1 (a pointer; not counted here)” **The row keeps:** “s_* = ħ: its value, at every digit and with its label, is held by anchor AN-1 (`ANCHORS_v0.2.md`), moved there in the correction round; this row's text before it is in `OBJECT_GEOMETRY_v0.1.before_CO-7_2026-12-02.md`. Kept here: CAL, s* = ħ: OBSERVED, used as the anchor (msg_874; AN-1; pending item 2's A6 text, which leads over IIG line 682's UNTRACED). One unit for every space (X-h). The independent route, s_S = ħ by a registered packet comparison (I3), is "not on file" (OBS AN-1)” **On the site:** Spin-from-Internal-Geometry\Summary.html:221 (s_S, “Not yet fixed”). | 502 | F2.2 |
| S-d | “length per radian (number)” | NOT FIXED | **Would fix it:** “"A physical length per radian would require an additional length reading" (IIG line 144). Not on file.” **On file now:** “SIZE-S, Ω = v/a (Dispersion.lean line 69)” | 503 |  |
| S-e | “ε, filter strength, dimensionless (number)” | NOT FIXED | **Would fix it:** “The registered splitting Γ (IIG line 698). Not on file.” **On file now:** “ε = 9Γ/(2ω₀)” | 504 |  |
| S-f | “c/a of the spin readout (number)” | FIXED | **Value:** “3.05 ± 0.09 (LH2) and 2.95 ± 0.12 (CH2) at 193.15 MeV; c > 0 in all 18 sets” **Uncertainty:** “The source gives three digits” **Unit:** none stated (a ratio of the readout's coefficients) **Anchor:** AN-10: Pavan and others, π⁺p elastic cross sections; fix on the LH2 sets, test on the CH2 sets **Fixed by, in the row's words:** “(OBS AN-10; Pavan and others, `LEAN\patterns\evidence\UNI-41\del\III-delta\pavan2001_TRIUMF_piplus_p_dsdo.csv`; through Bethe–Bloch and GEANT corrections, IMPORT)” **The anchor's source, as the files name it:** “Pavan and others, π⁺p elastic cross sections: 107 values in 18 sets at seven energies” (ANCHORS_v0.2.md:94); “Both on file: fix on the LH2 sets and test on the CH2 sets, which agree within their bands.” (ANCHORS_v0.2.md:94) | 505 |  |
| S-g | “the Form's choices: S³, round metric, Haar measure, k = 1, M1, continuum dynamics (choices)” | FIXED | **Value:** “A1 to A3, M1 (UNTRACED). Alternative named: S² = SU(2)/U(1), which "retains the orientation" and loses the phase (GEO-page §10)” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 506 |  |
| S-h | “the zero cross integral of √2z̄₁, √2z̄₂ (a needed zero)” | FIXED | **Value:** “"The phases make their cross integral zero" (IIG line 146)” **Uncertainty:** none stated in the row (the row's kind: a needed zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 507 |  |
| S-i | “the sign of a 2π turn (discrete)” | FIXED | **Value:** “g = −1 at 2π, +1 at 4π” **Uncertainty:** exact **Unit:** none (a sign) **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “(on M1; DERIVED)” | 508 |  |

#### The Geometry · K_C (“Layer 3. Constants of colour”) · FIXED 3, NOT FIXED 5, FREE BY RESULT 1, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| C-a | “a_C, radius (number)” | NOT FIXED | **Would fix it:** “"An independently registered circumference gives a = 𝒞/(2π)" (IIG line 694). Not on file.” **On the site:** Color\Summary.html:202 (a_C, “Not yet fixed”). | 520 |  |
| C-b | “v_C, speed (number)” | NOT FIXED | **Would fix it:** “A timed mode with a registered radius; "Test a second degree, signed return for colour" (IIG line 694). Not on file.” **On file now:** “v = a_eff ω/\|m\| at the actual half-integer degree” **On the site:** Color\Summary.html:203 (ν_C, “Not yet fixed”). | 521 |  |
| C-c | “M_C, energy·time² (number)” | NOT FIXED | **Would fix it:** “Independently calibrated quadratures and energy (IIG line 695). Not on file.” **On file now:** “M_C = E_m/(ω_m²\|a_m\|²)” **On the site:** Color\Summary.html:204 (M_C, “Not yet fixed”). | 522 |  |
| C-d | “the Form's choices: marked circle, sign-reversing return, real values, metric, measure, quadratic action (choices)” | FIXED | **Value:** “CC-P01, CC-P02 (UNTRACED)” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 523 |  |
| C-e | “the colour turn and its reading J (choice)” | NOT FIXED | **Would fix it:** “The selector for colour. Rests: G1 and G2 on colour.” **On file now:** “PROSE ONLY (DA T-33)” | 524 |  |
| C-f | “τ_C's identification (function)” | NOT FIXED | **Would fix it:** “Not on file.” **On file now:** “supplied clock” | 525 |  |
| C-g | “the zero cross integrals of distinct harmonics (needed zeros)” | FIXED | **Value:** “DERIVED (IIG lines 91, 118)” **Uncertainty:** none stated in the row (the row's kind: needed zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 526 |  |
| C-h | “the common scale of a_C and v_C” | FREE BY RESULT | **Free by:** “"Changing radius and speed by the same factor preserves it" (IIG line 694)” | 527 |  |
| C-i | “Free evolution between collapses (function)” | FIXED | **Value:** “each coefficient changes by a phase only (`Quarks.Up.Colour.Lemma.persistence`; colour selections UNTRACED). Its Layer 2 entry: GEO-X-20. Moved here in the fix round after the second check, word for word, from the Collapse file's row C-6 (`OBJECT_COLLAPSE_v0.1.before_CO-8b_2026-12-02.md`), which points here” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 528 |  |

#### The Geometry · K_F (“Layer 3. Constants of flavour”) · FIXED 3, NOT FIXED 5, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| F-a | “L_F, internal length (number)” | NOT FIXED | **Would fix it:** “A registered endpoint length with a counted degree (IIG line 693). Not on file.” **On file now:** “conditional lower bound: π·c_ns/(5087/960) ≤ L_F, with c_ns = C in length per ns, on SPEED-C (HINT) and the four evaluated windows (MX-P05, IMPORT) (`flavour_window_size`, Dispersion.lean line 119)” **On the site:** Flavor\Summary.html:195 (L_F, “Not yet fixed”). | 540 | F1.2 |
| F-b | “v_F (number)” | NOT FIXED | **Would fix it:** “A timed harmonic; a frequency fixes only v_F/L_F (IIG line 693). Not on file.” **On the site:** Flavor\Summary.html:196 (v_F, “Not yet fixed”). | 541 |  |
| F-c | “𝓘_F, energy·time² (number)” | NOT FIXED | **Would fix it:** “Calibrated quadratures and energy (IIG line 695). Not on file.” **On the site:** Flavor\Summary.html:197 (ℐ_F, “Not yet fixed”). | 542 |  |
| F-d | “the drive w_d and its strength ε_F, time⁻² (functions; preparation data)” | NOT FIXED | **Would fix it:** “"An unknown support or source profile is a function, not one adjustable constant" (IIG line 699). A source wave in a second particle would supply its own profile (IIG line 213).” **On file now:** “supplied in the worked preparation” | 543 |  |
| F-e | “the Form's choices: interval, fixed ends, normalized measure, real values, quadratic action (choices)” | FIXED | **Value:** “F P1 to P3 (UNTRACED)” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 544 |  |
| F-f | “the zero cross integrals of the sine modes (needed zeros)” | FIXED | **Value:** “`flavour_modes_orthonormal`” **Uncertainty:** none stated in the row (the row's kind: needed zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 545 |  |
| F-g | “τ_F's identification (function)” | NOT FIXED | **Would fix it:** “Not on file.” **On file now:** “supplied clock” | 546 |  |
| F-h | “Free evolution between collapses (function)” | FIXED | **Value:** “the flavour energy is constant on a fixed-end solution (`flavour_energy_const`; F.WAVE UNTRACED). Its Layer 2 entry: GEO-X-20. Moved here in the fix round after the second check, word for word, from the Collapse file's row F-6 (`OBJECT_COLLAPSE_v0.1.before_CO-8b_2026-12-02.md`), which points here” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 547 |  |

#### The Geometry · K_I (“Layer 3. Constants of inertia”) · FIXED 3, NOT FIXED 4, FREE BY RESULT 1, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| I-a | “a_I, radius (number)” | NOT FIXED | **Would fix it:** “A registered circumference, a = 𝒞/(2π) (IIG line 694). Not on file.” **On the site:** Inertia\Summary.html:203 (a_I, “Not yet fixed”). | 559 |  |
| I-b | “v_I, speed (number)” | NOT FIXED | **Would fix it:** “A timed mode with a registered radius (IIG line 694). Not on file.” **On the site:** Inertia\Summary.html:204 (v_I, “Not yet fixed”). | 560 |  |
| I-c | “κ_I, energy·time² (number)” | NOT FIXED | **Would fix it:** “Calibrated quadratures and energy (IIG line 695). Not on file.” **On file now:** “K = 2E/(A²ω²) for a normalized real standing mode” **On the site:** Inertia\Summary.html:205 (κ_I, “Not yet fixed”). | 561 |  |
| I-d | “the spring K_s, ℓ_s (preparation data)” | NOT FIXED | **Would fix it:** “"A spring of known relaxed length gives K_s = \|F\|/\|ζ\| off equilibrium" (IIG line 699).” | 562 |  |
| I-e | “the Form's choices and the centre coupling IP3 (choices)” | FIXED | **Value:** “IP1, IP2, IP4; IP3 (UNTRACED)” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 563 |  |
| I-f | “the zero cross integrals of distinct harmonics (needed zeros)” | FIXED | **Value:** “DERIVED (IIG line 91)” **Uncertainty:** none stated in the row (the row's kind: needed zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 564 |  |
| I-g | “the common scale of a_I and v_I” | FREE BY RESULT | **Free by:** “IIG line 694” | 565 |  |
| I-h | “the centre's inertial coefficient (derived number)” | FIXED | **Value:** “E₀/c² at rest” **Uncertainty:** not stated in the row (derived) **Unit:** not stated in the row **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “(IIG line 326; `rest_derivative`); not a new constant” | 566 | F3.2 |

#### The Geometry · K_G (“Layer 3. Constants of gravitational coupling”) · FIXED 2, NOT FIXED 5, FREE BY RESULT 1, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| G-a | “a_G, radius (number)” | NOT FIXED | **Would fix it:** “a_G = 𝒞_G√F_G/(2π) from a registered circumference (IIG line 694). Not on file.” **On the site:** Gravitational-Coupling\Summary.html:200 (a_G, “Not yet fixed”). | 578 |  |
| G-b | “v_G, speed (number)” | NOT FIXED | **Would fix it:** “A timed mode; "a second tidal projection for G" (IIG line 694). Not on file.” **On the site:** Gravitational-Coupling\Summary.html:201 (v_G, “Not yet fixed”). | 579 |  |
| G-c | “κ_G, energy·time² (number)” | NOT FIXED | **Would fix it:** “Calibrated quadratures and energy (IIG line 695). Not on file.” **On the site:** Gravitational-Coupling\Summary.html:202 (κ_G, “Not yet fixed”). | 580 |  |
| G-d | “λ_G, time² (number)” | NOT FIXED | **Would fix it:** “λ_G = [(ω_∥/ω_⊥)² − 1]/χ after subtracting the measured spatial moment (IIG line 697); a differential release of two bodies with different s_G in a measured varying tide (cG_tide, PILOT-P P7); a rotated held receiver, 1 + λ_Gχ/2 (DO-6). ALPHA-g 2023: CITED, not on disk. On disk at abstract level: MICROSCOPE 2022, η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵, with η(Pt, Pt) = (0.0 ± 1.1) × 10⁻¹⁵ (OBS OC-25), and "no document works out what they bound on λ_G". Rests: the release difference −C²λ_G(s₁ − s₂)∇T_ee. General relativity's premise λ_G = 0 (GR1) is not taken.” **On file now:** “registry 3.5; `Unfixed.Constants.lamG`” **On the site:** Gravitational-Coupling\Summary.html:203 (λ_G, “Not yet fixed”). | 581 | F5.1 |
| G-e | “the tide 𝒯, time⁻² (function; preparation data)” | NOT FIXED | **Would fix it:** “"Relative accelerations on independent baselines determine the symmetric tensor" (IIG line 697).” **On file now:** “supplied; GP1's N(x) = cosh(kx), χ = C²k² is an IMPORT diagnostic” | 582 |  |
| G-f | “the Form's choices: receiver circle, F_G's form, GP2's registration, quadratic action (choices)” | FIXED | **Value:** “GP2, GP3 (UNTRACED)” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 583 |  |
| G-g | “the zero cross integrals of distinct harmonics (needed zeros)” | FIXED | **Value:** “DERIVED” **Uncertainty:** none stated in the row (the row's kind: needed zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 584 |  |
| G-h | “the common scale of a_G and v_G” | FREE BY RESULT | **Free by:** “IIG line 694” | 585 |  |

#### The Geometry · K_E (“Layer 3. Constants of charge coupling”) · FIXED 2, NOT FIXED 6, FREE BY RESULT 1, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| E-a | “R_E, radius (number)” | NOT FIXED | **Would fix it:** “A registered circumference (IIG line 694). Not on file.” **On the site:** Charge-Coupling\Summary.html:198 (R_E, “Not yet fixed”). | 597 |  |
| E-b | “c_E, speed (number)” | NOT FIXED | **Would fix it:** “A timed mode with a registered radius. Not on file.” **On the site:** Charge-Coupling\Summary.html:199 (c_E, “Not yet fixed”). | 598 |  |
| E-c | “κ_E, energy·time² (number)” | NOT FIXED | **Would fix it:** “Calibrated quadratures and energy (IIG line 695). Not on file.” **On the site:** Charge-Coupling\Summary.html:200 (κ_E, “Not yet fixed”). | 599 |  |
| E-d | “g, energy/charge² (number)” | NOT FIXED | **Would fix it:** “g = −F_z(0)/(q_Qq_sλC_rsη) for nonzero known inputs (IIG line 698). Not on file.” **On the site:** Charge-Coupling\Summary.html:202 (g, “Not yet fixed”). | 600 | F5.4 |
| E-e | “η, inverse amplitude (number)” | NOT FIXED | **Would fix it:** “"A full display cycle gives η = 2π/Δz" (IIG line 698). Not on file.” **On the site:** Charge-Coupling\Summary.html:201 (η, “Not yet fixed”). | 601 |  |
| E-f | “marks a, b and the controller λ (preparation data)” | NOT FIXED | **Would fix it:** “Fiducials and the controller's reading (IIG line 699).” **On file now:** “supplied” | 602 |  |
| E-g | “the Form's choices: receiver circle, EQP1 to EQP5 (choices)” | FIXED | **Value:** “UNTRACED” **Uncertainty:** none stated in the row (the row's kind: choices) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by selection” | 603 |  |
| E-h | “the zero pairing of unequal harmonics (needed zeros)” | FIXED | **Value:** “"Unequal harmonics give zero" (IIG line 243)” **Uncertainty:** none stated in the row (the row's kind: needed zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 604 |  |
| E-i | “the common scale of R_E and c_E” | FREE BY RESULT | **Free by:** “IIG line 694” | 605 |  |

#### The Geometry · no single space (K-X) (“Layer 3. Constants of no single space”) · FIXED 4, NOT FIXED 8, FREE BY RESULT 0, POINTER 2

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| X-a | “the list of seven spaces (choice)” | FIXED | **Value:** “A2; registry 1.1 to 1.7” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 617 |  |
| X-b | “one space per attribute (choice)” | FIXED | **Value:** “the author's assumption (A2 footnote, msg_966)” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 618 |  |
| X-c | “the basis of the seven (choice)” | NOT FIXED | **Would fix it:** “Rests: results that use registry 2.2 or "the collapse acts separately on each internal space" (A2 footnote).” **On file now:** “out of scope now by the author's word: "after we finish, we can investigate a change of basis set" (msg_966)” | 619 |  |
| X-d | “the comparison between waves, RL-147's dot product B (function)” | NOT FIXED | **Would fix it:** “"the missing full-wave registrations on one identified preparation" (ORTH verdict 1). Rests: every overlap of two particles' waves (F1, C2).” **On file now:** “"undefined comparison" without registration (ORTH, M)” | 620 |  |
| X-e | “the comparison between spaces, dot product C (function)” | NOT FIXED | **Would fix it:** “As X-d.” **On file now:** “as X-d; a block metric "would fix an answer by definition" (ORTH verdict 1)” | 621 |  |
| X-f | “the zero cross variation on the free domain (a needed zero)” | FIXED | **Value:** “Δ_sΔ_tH = 0 at fixed controls (GEO-E07; ORTH verdict 3; `zero_mixed_derivative`)” **Uncertainty:** none stated in the row (the row's kind: a needed zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 622 |  |
| X-g | “the realized joint restriction ρ_a of a named whole (function)” | NOT FIXED | **Would fix it:** “"Derive the restrictions, shared trajectory, clock changes and independently owned energy terms for the same prepared whole. Compare selective loading and recoil at more than one velocity with an independently read internal change" (IIG Appendix D). Rests: the quark, binding, decay.” | 623 |  |
| X-h | “one unit s for every space, or one per space (choice)” | FIXED | **Value:** “One unit: s = s* = s_Q = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; the choice of one unit by the standing-wave axiom **Fixed by, in the row's words:** “by the standing-wave axiom ("s is the unit fixed by Planck's action", AXIOM_STANDING_WAVES_v0.5 line 18” **Test:** “Millikan's s_Q is a test of the unit, with its numbers at Q-e.” **On the site:** Spin-from-Internal-Geometry\Summary.html:221 (s_S, “Not yet fixed”). | 624 | F2.2, F5.1, F5.3 |
| X-i | “s* = ħ (number)” | POINTER | **Held by:** “held by AN-1 (a pointer; not counted here)” **The row keeps:** “s* = ħ: h and ħ at every digit, the two routes of MIN-1 MILLIKAN (the published-charge route; drops 1–57 with the sodium slope) with their distances below ħ and their values times 2π, and Millikan 1916's printed h values (sodium, lithium) with their distances below h, are held by anchor AN-1 (`ANCHORS_v0.2.md`), moved there whole in the correction round; this row's text before it, with every digit, is in `OBJECT_GEOMETRY_v0.1.before_CO-7_2026-12-02.md`. Kept here: CAL, s* = ħ: OBSERVED, used as the anchor (msg_874); the routes come through the reductions L5, L6 (IMPORT) (`minimum-scale\README.md`, "Measured action"); the lithium value is not one of the two routes. Before the merge round: "Which route fixes and which tests is the author's call"; by the one unit (X-h) the unit is ħ through AN-1 and both routes test it (Q-e)” | 625 |  |
| X-j | “G (number)” | NOT FIXED | **Would fix it:** “The torsion reduction G = κ_tor Δθ/ΔS with the Earth's size and surface acceleration, through L7 and L8 (IMPORT). Flag (rule 8): one universal G inside it is GR1. Rests: every L = 2G𝓜/C².” **On file now:** “no value of G is written in OBS or ANCHORS; Cavendish 1798's readings are on disk, with the printed mean density of the Earth 5.48 and Poynting 1894's correction 5.448 ± 0.033 (water = 1; OBS AN-4)” **On the site:** Gravitational-Coupling\Summary.html:204 (G, “Fixed”). | 626 | F2.3, F4.9 |
| X-k | “the size, "what small is" (AN-3; number)” | NOT FIXED | **Would fix it:** “As M3-e.” **On file now:** “NOT YET REGISTERED” | 627 |  |
| X-l | “SPEED-C, v_a = C for an internal speed (relation)” | NOT FIXED | **Would fix it:** “"an internal speed registered on the same rulers and clock as C" (SPEED-3 A-MEASURE; DO-12). Rests on it if adopted: every internal size from its frequency (`indexed_inverses`).” **On file now:** “a HINT (msg_860), a named hypothesis (`SpeedC`)” | 628 |  |
| X-m | “whether a Form's metric or constants vary with x beyond F_G (RL-147 item 7, "the same everywhere?")” | NOT FIXED | **Would fix it:** “Not yet understood what fixes it; msg_58's question ("can be expressed in geometry and show up as curvature") is open.” **On file now:** “only F_G depends on x on file (GEO-G-1); CURV-M31 is a hypothesis” | 629 |  |
| X-n | “the trip domain: which waves make their own trips (choice)” | POINTER | **Held by:** “held by TRIP-DOMAIN (a pointer; not counted here)” **The row keeps:** “D-SPACE or D-JOINT (AXIOM_STANDING_WAVES; EP-12); NOT FIXED. Its home since the correction round: TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md`, "What this axiom does not settle"” | 630 |  |

### 3.2 Granularity (`OBJECT_GRANULARITY_v0.1.md`)

#### Granularity · M³ (“Layer 3. Constants of M3”) · FIXED 0, NOT FIXED 8, FREE BY RESULT 1, POINTER 2

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-M3.1 | “c, the unit of every speed (number)” | POINTER | **Held by:** “a pointer; not counted here; held by AN-2, `ANCHORS_v0.2.md`” **The row keeps:** “C, the unit of every speed, the author's anchor (msg_872); its number at every digit (SI's defining value, IMPORT I2) is AN-2's” | 264 |  |
| K-M3.2 | “ħc (number)” | POINTER | **Held by:** “a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md` (with C, AN-2)” **The row keeps:** “ħc = hc/(2π) and ħc/√2 = hc/(2π√2), the coefficients of (26) and (29); MS (47) gives twelve digits of each. Their values at every digit, with the twelve-digit figures, are AN-1's” | 265 |  |
| K-M3.3 | “A3, the old/new pairing and its phase law (function)” | NOT FIXED | **Would fix it:** “"identify the one-space old/new pairing and phase law including any driver ... Compare its two configurations with the same clock and rulers and identify the recipients" (II-gran App. D, last row). Not on file. Home of the pairing of an old and a new configuration: X-20, the Collapse file (WHW section 7, Q5; msg_1101).” | 266 | F5.1 |
| K-M3.4 | “A5, CB-INSIDE: ω_j² − c²‖k_j‖² ≥ 0 on external rulers (relation; for c > 0 the same as ‖k_j‖ ≤ ω_j/c)” | NOT FIXED | **Would fix it:** “"derive the relevant spatial phase relation or a bound on k̄" (MS §6.4 item 3); for light, equality in the optical comparison (PH-P08, IMPORT). MS A5 is CB-INSIDE, restated in Lean at the same strength (CO-1; `readInside_iff`). Not yet understood: what fixes each mode's external wavenumber k_j against its frequency ω_j for a general registered packet ("the arbitrary external gradient K at fixed internal history"), and what fixes MIN-1's c against C beyond RP premise 2. General relativity's universal form, GR2′, is not used; the burden is on it. From the Collapse file's M-8 (CO-8b; its text as it stood before the round, from its `before_CO-8b` copy; M-8 points here): the relation read on external rulers; three statements of the same condition (CO-2): every mode read inside or on the boundary; a real clock factor for every mode (IP3 clock, IMPORT; its speed taken equal to c, RP premise 2, IMPORT); a real rest frequency w_j, ω_j² = c²\|k_j\|² + w_j². Derived only for the gapped channel and the optical comparison; elsewhere "stopped at [the arbitrary external gradient K at fixed internal history]"; the data of the Collapse file's M-7, the external spatial phase of a pattern (NOT FIXED there).” | 267 | F5.4 |
| K-M3.5 | “η and η_max (A4, A7) (numbers)” | NOT FIXED | **Would fix it:** “η_max = 0 "for literal orthogonality" in the same pairing (MS A7); otherwise "the separation margin throughout the class" (II-gran App. D); "No physical value of an energy cap or separation margin is fixed by counting packets." (II-gran §4). From the Collapse file's X-17, "η_max (number)" (CO-8b; its text as it stood before the round, from its `before_CO-8b` copy; X-17 points here): η_max = 0 "by derivation" only for literal disjoint canonical support, which C2 excludes; "Supply transport of the same complete wave and its measured occupied density to a common comparison space, then calculate b⁺, A, and sup_accepted\|A\| on the declared class. Test near-aligned preparations as well as phase-orthogonal ones." (II-C Appendix D)” | 268 |  |
| K-M3.6 | “E_D^cap, per observer class (number)” | NOT FIXED | **Would fix it:** “a positive-energy density ε₊ and the accessible volume: E_D^cap ≤ ε_max V_max (MS (35)); "No numerical observable-universe energy budget has been supplied or inferred here." (MS §6.1). Not on file. From the Collapse file's X-18, "E_cap (number)" (CO-8b; its text as it stood before the round, from its `before_CO-8b` copy; X-18 points here): "Identify the positive phase energy in A's units throughout I and bound every coupled positive store, incoming contribution and negative remainder on that class. Test the bound against independently measured input work, spectra and recipient energies." (II-C Appendix D); "No measured physical laboratory or regional A6 is supplied"” | 269 |  |
| K-M3.7 | “Λ, the class-wide gradient bound, quad g a ≤ Λ²d² (number)” | NOT FIXED | **Would fix it:** “not yet understood what fixes it ("their physical source is not yet understood", `minimum-scale\README.md` premise table)” | 270 |  |
| K-M3.8 | “one step common to every observer and epoch (discrete choice)” | NOT FIXED | **Would fix it:** “"Not derived" (MS §6.3); B30, B31 OPEN. Nothing on file names the data that would fix it.” | 271 |  |
| K-M3.9 | “the travelling spin band, L_x and N (numbers)” | NOT FIXED | **Would fix it:** “"N defines the example domain" (II-gran §4); FX k_n = 2πn/L_x” | 272 |  |
| K-M3.10 | “s_γ, the whole optical action (number)” | NOT FIXED | **Would fix it:** “s_γ = \|q_e\|(dV_stop/dν)/(2π) under the stopping-energy conversion (II-gran §4): Millikan 1916 stopping voltages against line frequency (OBSERVED raw readings, through L5, IMPORT; AN-7), with "an independent charge and absorber response"” | 273 |  |
| K-M3.11 | “a packet's amplitude scale d in A4 (number)” | FREE BY RESULT | **Free by:** “(P.rescale d).pairing = P.pairing for every d > 0, with Q and E scaled by d² (`Pair` `rescaled_comparison` 290)” | 274 |  |

#### Granularity · M¹ (“Layer 3. Constants of time (1)”) · FIXED 2, NOT FIXED 4, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-1.1 | “h* = 2πs* (number)” | POINTER | **Held by:** “a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`” **The row keeps:** “h* = 2πs*, the period of 𝖦 at Q = s* (G21); its number, h with its uncertainty and unit at every digit, is AN-1's. "Only on this identification does h* = 2πs* equal the SI h" (II-gran, CAL)” | 286 |  |
| K-1.2 | “E = n s* ω on every clock, complete spin packet (function)” | FIXED | **Value:** “H_t/ω_t = Q, H_tT_t = 2πQ for dτ = f dt, f > 0” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED (DERIVED, G36–G37)” **Source; what rests on it (the row's last column):** “II-gran "Cycle and clock"” | 287 |  |
| K-1.3 | “the same on the other six spaces (function)” | NOT FIXED | **Would fix it:** “"Planck's E = ħω carried to every internal mode. Not derived (gap 4)." (SECONDARY Part 6). Would follow from each space's closing (K-C.1, K-F.1, K-I.1, K-G.1, K-E.1, K-Q.7).” | 288 |  |
| K-1.4 | “the registered clock ratio f (number per comparison)” | NOT FIXED | **Would fix it:** “"Simultaneous measurements of a mode's energy and frequency on two registered clocks test the equal conversion factor." (II-gran App. C); "A registered time ratio suffices"” | 289 |  |
| K-1.5 | “η and E in the pure-time bound (numbers)” | NOT FIXED | **Would fix it:** “as K-M3.5, K-M3.6” | 290 | F5.1 |
| K-1.6 | “a floor on free periods (number)” | FIXED | **Value:** “FIXED: none” **Uncertainty:** not applicable: the row fixes that there is no floor **Unit:** none **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “"At fixed complete action, T_ℓ → 0 through odd ℓ → ∞." (G35)” **Source; what rests on it (the row's last column):** “G1 line 118 ("the periods have no floor")” | 291 |  |
| K-1.7 | “the tick's size (number)” | NOT FIXED | **Would fix it:** “RL-622: natural scale π/ω_max, "its scale needs omega_max, from the vacuum's energy, A7"; B53 OPEN. Home of the tick: TM-5, the Collapse file (WHW row 17, RL-617).” | 292 | F5.1 |

#### Granularity · K_Q (“Layer 3. Constants of electric charge”) · FIXED 9, NOT FIXED 2, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-Q.1 | “the cycle: the signed value-plane turn (X_n, P_n) ↦ (e^{ψR}X_n, e^{ψR}P_n) (choice)” | FIXED | **Value:** “II-gran (7). The selector's verdict, `SELECTORS_v0.1.md` line 21: "TURN-Q, the turn that reads the charge: unique among the two closed turns on file, on the domain D-SPACE, by the observed whole steps on the standing-wave axiom ... RECORDED (Unit, CU-E2)"; on D-JOINT: "not worked" (line 428). Which domain is physical: TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md`, not yet understood (K-Q.5, a pointer there; K-X.1, NOT FIXED).” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED on the domain D-SPACE (TURN-Q; selected, see the selector SEL-01 in `SELECTORS_v0.1.md`)” **Source; what rests on it (the row's last column):** “CU-P11” | 304 |  |
| K-Q.2 | “the trip action ∮Θ = 2πJ_q (function)” | FIXED | **Value:** “`El` `signed_turn_integral` 339; `Trips` `electric_turn_action` 311” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “main line 40” | 305 |  |
| K-Q.3 | “the test J_q/s_q ∈ ℤ (function)” | FIXED | **Value:** “II-gran (8); `whole_turn_charge`” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED (AXIOM)” **Source; what rests on it (the row's last column):** “main lines 41 to 45” | 306 |  |
| K-Q.4 | “the sector set m ∈ ℤ (discrete)” | FIXED | **Value:** “the sector set m ∈ ℤ” **Uncertainty:** exact (whole numbers) **Unit:** none **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “"Every nonzero integer is realized at every n by the circle of sense sgn(m) and radius r² = \|m\|s_q/(μ_qω_n)." (II-gran (8))” **Source; what rests on it (the row's last column):** “main line 39” | 307 |  |
| K-Q.5 | “the domain: which electric waves make their own trips (choice)” | POINTER | **Held by:** “a pointer; not counted here; held by TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md`” **The row keeps:** “the electric case of the trip domain, D-SPACE or D-JOINT; the home's state is the state: "Which domain is physical is not yet understood" (EP-12). The row's data as it stood before CO-8b (II-gran App. D's derivation and tests; EP-12's deciding observation; OC-6, Lee et al. 2002) are saved whole, for the controller to place in the home, in `...\PHYSICS_SPRINT_ONE_v0.1\wp50_close_out_2026-12-02\co8b_grn_text_for_TRIP-DOMAIN.md`” | 308 |  |
| K-Q.6 | “s_q: the one s, or its own (choice and number)” | FIXED | **Value:** “FIXED: s_q = s = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “(one unit, by the axiom; AXIOM; AN-1; GRN-5)” **Test:** “ħ fixes, by the axiom; Millikan's two routes test it.” **Source; what rests on it (the row's last column):** “main line 59; DA T-06” **On the site:** Electric-Charge\Summary.html:193 (s_Q, “Fixed”). | 309 | F2.1, F5.3 |
| K-Q.7 | “a positive-action floor on the electric space (MS A1) (relation)” | NOT FIXED | **Would fix it:** “"(9) shows why MS A1 does not follow" (II-gran); the data of II-gran App. D's electric row, its second sentence: "Identify a primitive whole by a signed charge reading and an independent circulation or energy/frequency reading." (quoted in K-Q.5 before CO-8b)” | 310 |  |
| K-Q.8 | “ω₁ = πv_q/L_q in E_q ≥ ω₁\|m\|s_q (number)” | NOT FIXED | **Would fix it:** “"L_Q not yet fixed", "v_Q not yet fixed" (main lines 62, 63); "A frequency alone fixes only v_Q/L_Q"; "Count the nodes and time one harmonic: v_Q = L_Qω_n/(nπ)" (FORM §1 item 4). Not on file.” | 311 |  |
| K-Q.9 | “the cross terms between modes (zero)” | FIXED | **Value:** “the sine modes are orthogonal (main line 30)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED: zero” **Source; what rests on it (the row's last column):** “(6)” | 312 |  |
| K-Q.10 | “a lone third's multipliers (numbers)” | FIXED | **Value:** “e^{2πi/3} = −1/2 + i√3/2, e^{4πi/3} = −1/2 − i√3/2 (`El` 405); √3/2 = 0.8660254037844386467637232” **Uncertainty:** “exact surd, 40-digit evaluation, 25 significant digits shown” **Unit:** none (numbers) **Anchor:** none: no observation; exact mathematics **Fixed by, in the row's words:** “(`El` 405)” **Source; what rests on it (the row's last column):** “main line 54; CONFINE-1” | 313 |  |
| K-Q.11 | “the action budget (function)” | FIXED | **Value:** “(J_q − I_q)/2 ≤ j′ ≤ (J_q + I_q)/2” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “main lines 48 to 50” | 314 |  |
| K-Q.12 | “the reduced two-forms (function)” | FIXED | **Value:** “signed j(dψ − a), period 2πj; common-phase I da, period 2πI” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran, "Electric charge"” | 315 |  |

#### Granularity · K_S (“Layer 3. Constants of spin”) · FIXED 10, NOT FIXED 3, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-S.1 | “the tensor's components (function)” | FIXED | **Value:** “(𝖦_Q)_{θφ} = (Q/2) sin θ = −(𝖦_Q)_{φθ}; (𝖦_Q)_{θθ} = (𝖦_Q)_{φφ} = 0; on ℂP^{D−1}, 2Q Im[(∂_Au)†∂_Bu]” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran (2), (3)” | 327 |  |
| K-S.2 | “the period (function)” | FIXED | **Value:** “2πQ for every Q > 0” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “G17; `sphere_period`” | 328 |  |
| K-S.3 | “the comparison (C-LIFT) (law)” | FIXED | **Value:** “AXIOM: "C-LIFT is this axiom in that document's words." The implication "complete preparation ⇒ physical curvature 𝖦_Q/s* on every admitted projective line" stays unresolved (II-gran App. D)” **Uncertainty:** none stated in the row (the row's kind: law) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by the AXIOM” **Source; what rests on it (the row's last column):** “G18–G21” | 329 |  |
| K-S.4 | “C-DOMAIN: projective lines of every admitted finite family (choice)” | FIXED | **Value:** “the alternative is named and measurable: the degree-three orbit alone admits s*/3; "Compare a projective-line loop with a degree-three orbit and vary the independently measured action." (II-gran App. D)” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED as G1's choice (GRN-P07, UNTRACED)” **Source; what rests on it (the row's last column):** “G20's domain” | 330 |  |
| K-S.5 | “S-POS, n ≥ 1 (choice)” | FIXED | **Value:** “the positive-frequency branch” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED (UNTRACED)” **Source; what rests on it (the row's last column):** “G21, G22” | 331 |  |
| K-S.6 | “s* (number)” | POINTER | **Held by:** “a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`” **The row keeps:** “s* = ħ = h/(2π): its value at every digit, its uncertainty and its unit are AN-1's (`ANCHORS_v0.2.md`), moved there in the correction round (CO-7). Anchor AN-1, OBSERVED, used as the anchor (msg_874); the identification CAL (G1 GRN-P08). The spin test of it: "the calibrated angular impulse of a tagged elementary projection ... or paired E₀, ω₀ for that same isolated store. Test 2\|S_n\| = E₀/ω₀" (II-gran App. D), not on file” | 332 |  |
| K-S.7 | “the bracket convention (convention)” | FIXED | **Value:** “ι_{X_H}𝖦_Q = dH, {F, H} = X_HF” **Uncertainty:** none stated in the row (the row's kind: convention) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED (OPL-0030, UNTRACED)” **Source; what rests on it (the row's last column):** “G15–G16” | 333 |  |
| K-S.8 | “Ω (number)” | NOT FIXED | **Would fix it:** “paired E₀ and ω₀ = √3Ω "for that same isolated store"; "Resolve the next mode to test ω₃/ω₀ = √5" (II-gran App. D). Not on file.” **On the site:** Spin-from-Internal-Geometry\Summary.html:220 (Ω_S, “Not yet fixed”). | 334 | F5.1 |
| K-S.9 | “I_s (number)” | NOT FIXED | **Would fix it:** “"I_s = s*/(ω₀\|A\|²) in fixed amplitude units. Changing the raw amplitude unit rescales I_s." (II-gran §4); needs an amplitude standard” **On the site:** Spin-from-Internal-Geometry\Summary.html:222 (I_S, “CONVENTION”). | 335 | F2.6 |
| K-S.10 | “E_min = √3 Ω s* as a number” | NOT FIXED | **Would fix it:** “waits on K-S.8” | 336 |  |
| K-S.11 | “the surds of the spectrum (numbers)” | FIXED | **Value:** “√3 = 1.732050807568877293527446; ω₃/ω₀ = √5 = 2.236067977499789696409174; √15 − √3 = 2.140932538638539591651819” **Uncertainty:** “the exact surds on file, 40-digit evaluations, 25 significant digits shown” **Unit:** none (numbers) **Anchor:** none: no observation; exact mathematics **Fixed by, in the row's words:** “G22–G24, G29–G33” **Source; what rests on it (the row's last column):** “G22–G24, G29–G33” | 337 |  |
| K-S.12 | “the vanishing mixed integrals (zeros)” | FIXED | **Value:** “φ₊, φ₋: "Their mixed integral vanishes by phase integration"; the higher mode by "Orthogonality by degree"” **Uncertainty:** none stated in the row (the row's kind: zeros) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED: zero” **Source; what rests on it (the row's last column):** “(1)” | 338 |  |
| K-S.13 | “the y = 1/4 test (numbers)” | FIXED | **Value:** “E/(QΩ) = (3√3 + √15)/4 exactly = 2.2672839422285121914” **Also:** “S_z/Q = 3/4” **Uncertainty:** “40-digit evaluation, 20 significant digits shown; G1's results data 2.267283942228512; II-gran gives 2.2672839422” **Unit:** none (ratios) **Anchor:** none: no observation; exact mathematics **Fixed by, in the row's words:** “the higher-mode test” **Source; what rests on it (the row's last column):** “the higher-mode test” | 339 |  |
| K-S.14 | “M1, g = exp(−iασ_i/2) as a physical rotation (identification)” | FIXED | **Value:** “𝐒 = Q𝐧/2” **Uncertainty:** none stated in the row (the row's kind: identification) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED (OPL-0177, UNTRACED)” **Source; what rests on it (the row's last column):** “the mechanical spin” | 340 |  |

#### Granularity · K_C (“Layer 3. Constants of colour”) · FIXED 5, NOT FIXED 3, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-C.1 | “the comparison cycle (choice)” | NOT FIXED | **Would fix it:** “"Derive the physical comparison on explicitly prepared complete colour waves and identify its cycle. On waves with equal directional energies, vary the harmonic distribution or relative phase, then read the comparison against a registered mark." (II-gran App. D). Not on file.” | 352 |  |
| K-C.2 | “the three cycle actions (functions)” | FIXED | **Value:** “common coefficient phase 2πI_C; full free time 4π/ν_C, action/2π = 2E_C/ν_C; signed turn through 4π, 4πJ_C” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 353 |  |
| K-C.3 | “the admission G_C (law)” | NOT FIXED | **Would fix it:** “as K-C.1” | 354 |  |
| K-C.4 | “the unit on colour (choice)” | FIXED | **Value:** “FIXED: s = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “(one unit, by the axiom, K-X.2)” **Source; what rests on it (the row's last column):** “K-X.2” | 355 | F5.3 |
| K-C.5 | “the readings and the cone (functions)” | FIXED | **Value:** “(10); e_C ≥ ν_C\|j_C\|; E_± = (e_C ± ν_Cj_C)/2; example ν_C = 2, e_C = 1, j_C = 1/4: E_± = 3/4, 1/4; j_C = 3/4 would need E₋ = −1/4, excluded” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 356 |  |
| K-C.6 | “the band set m ∈ ℤ + 1/2 (discrete)” | FIXED | **Value:** “the band set m ∈ ℤ + 1/2” **Uncertainty:** exact (half-whole numbers) **Unit:** none **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “the sign seam, e^{2πik} = −1” **Source; what rests on it (the row's last column):** “II-gran” | 357 |  |
| K-C.7 | “ν_C = v_C/a_C (number)” | NOT FIXED | **Would fix it:** “"the signed circle gives v_C/a_C = ω_h/h" (II-gran §4): a registered colour frequency. Not on file.” **On the site:** Color\Summary.html:203 (ν_C, “Not yet fixed”). | 358 |  |
| K-C.8 | “the infimum of positive action (number)” | FIXED | **Value:** “FIXED: 0” **Uncertainty:** exact **Unit:** none stated (an action) **Anchor:** none: no observation; by rescaling **Fixed by, in the row's words:** “rescaling” **Source; what rests on it (the row's last column):** “II-gran” | 359 |  |

#### Granularity · K_F (“Layer 3. Constants of flavour”) · FIXED 5, NOT FIXED 3, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-F.1 | “the comparison cycle (choice)” | NOT FIXED | **Would fix it:** “"Construct a complete-wave preparation and its action comparison. Compare equal-energy different modes, then the same mode at half the action. A separately tagged mode response and its clock are needed." (II-gran App. D). Not on file.” | 369 |  |
| K-F.2 | “the cycle actions (functions)” | FIXED | **Value:** “common coefficient turn Σ I_n; complete free time Σ nI_n = E_F/ω₁” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 370 |  |
| K-F.3 | “the admission G_F (law)” | NOT FIXED | **Would fix it:** “as K-F.1” | 371 |  |
| K-F.4 | “the unit on flavour (choice)” | FIXED | **Value:** “FIXED: s = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “(one unit, by the axiom, K-X.2)” **Source; what rests on it (the row's last column):** “K-X.2” | 372 | F5.3 |
| K-F.5 | “the readings (11) (functions)” | FIXED | **Value:** “b_n = √(𝓘_Fω_n/2)(x_n + i r_n/ω_n)” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 373 |  |
| K-F.6 | “the pure-mode index count (function)” | FIXED | **Value:** “⌊E_b/(ω₁J)⌋ at fixed action J and energy ceiling E_b” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 374 |  |
| K-F.7 | “v_F/L_F (number)” | NOT FIXED | **Would fix it:** “"An interval line gives v/L = ω_n/(nπ)" (II-gran §4): a registered flavour frequency. Not on file.” **On the site:** Flavor\Summary.html:196 (v_F, “Not yet fixed”). | 375 |  |
| K-F.8 | “the infimum of positive action (number)” | FIXED | **Value:** “FIXED: 0” **Uncertainty:** exact **Unit:** none stated (an action) **Anchor:** none: no observation; by rescaling **Fixed by, in the row's words:** “rescaling” **Source; what rests on it (the row's last column):** “II-gran” | 376 |  |

#### Granularity · K_I (“Layer 3. Constants of inertia”) · FIXED 4, NOT FIXED 3, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-I.1 | “the comparison cycle: common phase or common time (choice)” | NOT FIXED | **Would fix it:** “"Derive which operation a reference can compare on an independently complete inertia wave. Measure that comparison on the two-mode example alongside its centre energy and frequencies." (II-gran App. D). Not on file.” | 388 |  |
| K-I.2 | “the two cycle actions (numbers on the example)” | FIXED | **Value:** “(I₁, I₂) = (s/2, s/4): common phase 3s/4, full time I₁ + 2I₂ = s” **Uncertainty:** exact (on the example) **Unit:** the unit s **Anchor:** none: no observation; a worked example **Fixed by, in the row's words:** “the two cycle actions (numbers on the example)” **Source; what rests on it (the row's last column):** “II-gran” | 389 |  |
| K-I.3 | “the admission G_I (law)” | NOT FIXED | **Would fix it:** “as K-I.1” | 390 |  |
| K-I.4 | “the unit on inertia (choice)” | FIXED | **Value:** “FIXED: s = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “(one unit, by the axiom, K-X.2)” **Source; what rests on it (the row's last column):** “K-X.2” | 391 | F5.3 |
| K-I.5 | “the readings and E_I ≥ ν_I I_I (functions)” | FIXED | **Value:** “I_I = Σ\|b_j\|², E_I = Σ n_jν_I\|b_j\|²” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 392 |  |
| K-I.6 | “ν_I = v_I/a_I (number)” | NOT FIXED | **Would fix it:** “"An integer circle gives v/a = ω_n/n" (II-gran §4). Not on file.” | 393 |  |
| K-I.7 | “the infimum of positive action (number)” | FIXED | **Value:** “FIXED: 0” **Uncertainty:** exact **Unit:** none stated (an action) **Anchor:** none: no observation; by rescaling **Fixed by, in the row's words:** “rescaling” **Source; what rests on it (the row's last column):** “II-gran” | 394 |  |

#### Granularity · K_G (“Layer 3. Constants of gravitational coupling”) · FIXED 3, NOT FIXED 4, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-G.1 | “the receiver closing (law)” | NOT FIXED | **Would fix it:** “"Derive the complete receiver's action-phase comparison at fixed tide. Vary the amplitude at fixed tide and the tide at fixed prepared action, with frequencies and energies in the same clock units." (II-gran App. D). Not on file.” | 406 |  |
| K-G.2 | “the admission G_G (law)” | NOT FIXED | **Would fix it:** “as K-G.1” | 407 |  |
| K-G.3 | “the unit on this space (choice)” | FIXED | **Value:** “FIXED: s = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “(one unit, by the axiom, K-X.2)” **Source; what rests on it (the row's last column):** “K-X.2” | 408 | F5.3 |
| K-G.4 | “the readings (12) (functions)” | FIXED | **Value:** “example units κ_G = v_G/a_G = A = 1, F_G = 9/4, n = 1: I_G = 3/4, E_G = 9/8” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 409 |  |
| K-G.5 | “λ_G (number)” | NOT FIXED | **Would fix it:** “"ω_n²(H)/ω_n²(0) = 1 + λ_G H. Subtract one and divide by nonzero H. ... A second registered orientation tests the derived slope." (II-gran §4); AN-9: ALPHA-g 2023 named, not on disk; cG_tide (PILOT-P P7). General relativity's premise λ_G = 0 (GR1) carries the burden.” **On the site:** Gravitational-Coupling\Summary.html:203 (λ_G, “Not yet fixed”). | 410 | F5.1 |
| K-G.6 | “v_G/a_G (number)” | NOT FIXED | **Would fix it:** “"At one unknown tide only (v_G/a_G)√F_G is identified." (II-gran §4)” | 411 |  |
| K-G.7 | “the infimum of positive action (number)” | FIXED | **Value:** “FIXED: 0” **Uncertainty:** exact **Unit:** none stated (an action) **Anchor:** none: no observation; by rescaling **Fixed by, in the row's words:** “rescaling” **Source; what rests on it (the row's last column):** “II-gran” | 412 |  |

#### Granularity · K_E (“Layer 3. Constants of charge coupling”) · FIXED 3, NOT FIXED 3, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-E.1 | “the receiver closing (law)” | NOT FIXED | **Would fix it:** “"Identify an independently complete receiver and its closed reference operation. Compare a fundamental with its equal-energy overtone, first with the drive off and then with measured source work." (II-gran App. D). Not on file.” | 424 |  |
| K-E.2 | “the admission G_E (law)” | NOT FIXED | **Would fix it:** “as K-E.1” | 425 |  |
| K-E.3 | “the unit on this space (choice)” | FIXED | **Value:** “FIXED: s = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “(one unit, by the axiom, K-X.2)” **Source; what rests on it (the row's last column):** “K-X.2” | 426 | F5.3 |
| K-E.4 | “the readings (functions)” | FIXED | **Value:** “at κ_E = c_E/R_E = 1: (n, A) = (1, 1) gives H_E = 1/2, I_E = 1/2; (2, 1/2) gives H_E = 1/2, I_E = 1/4” **Uncertainty:** none stated in the row (the row's kind: functions) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Source; what rests on it (the row's last column):** “II-gran” | 427 |  |
| K-E.5 | “c_E/R_E (number)” | NOT FIXED | **Would fix it:** “an integer circle's v/a = ω_n/n (II-gran §4). Not on file.” | 428 |  |
| K-E.6 | “the infimum of positive action (number)” | FIXED | **Value:** “FIXED: 0” **Uncertainty:** exact **Unit:** none stated (an action) **Anchor:** none: no observation; by rescaling **Fixed by, in the row's words:** “rescaling” **Source; what rests on it (the row's last column):** “II-gran” | 429 |  |

#### Granularity · no single space (K-X) (“Layer 3. Constants of no single space”) · FIXED 5, NOT FIXED 6, FREE BY RESULT 1, POINTER 3

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| K-X.1 | “TRIP-DOMAIN: D-SPACE or D-JOINT, and which cycles count (including S-BAND, GRN-U) (choice)” | NOT FIXED | **Would fix it:** “EP-12's deciding observation (`SECONDARY_AXIOMS_v0.5.md`, EP-12, item 4; quoted in K-Q.5 before CO-8b); for per-component rounding, II-gran App. C row 1: "Recombine the two components while controlling their relative phase ... Independent rounding would change the recombination." msg_865 (HINT): "The science can tell us". Home: TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md`, "What this axiom does not settle" (WHW section 7, Q4; msg_1101); which domain is physical stays not yet understood.” | 441 |  |
| K-X.2 | “one unit s for every space, or one per space (choice)” | FIXED | **Value:** “FIXED: one unit, s = s* = ħ” **Uncertainty:** its number is AN-1's (h exact by the SI definition) **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; one unit by the standing-wave axiom **Fixed by, in the row's words:** “by the axiom (AXIOM; AN-1; GRN-5)” **Test:** “A direct comparison of the spin step with the electric step is not on file.” **Source; what rests on it (the row's last column):** “K-Q.6, K-C.4, K-F.4, K-I.4, K-G.3, K-E.3” **On the site:** Spin-from-Internal-Geometry\Summary.html:221 (s_S, “Not yet fixed”). | 442 | F2.2, F5.1, F5.3 |
| K-X.3 | “the phase a trip adds, A/s (law)” | FIXED | **Value:** “its derivation from the Geometry is "Proof to write" (AXIOM)” **Uncertainty:** none stated in the row (the row's kind: law) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by the AXIOM” **Source; what rests on it (the row's last column):** “GRN.exists” | 443 |  |
| K-X.4 | “no loss per trip, ‖u‖ = 1 (law)” | FIXED | **Value:** “"COLLAPSE-DEF D3 derives TRIP-PHASE's no-loss" (principles draft, G1)” **Uncertainty:** none stated in the row (the row's kind: law) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by the AXIOM” **Source; what rests on it (the row's last column):** “`no_wave_of_lossy`” | 444 |  |
| K-X.5 | “TRIP-SIGN σ = 1 (choice)” | FIXED | **Value:** “"No result of this module uses it with σ ≠ 1" (`Trips` header)” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED by use” | 445 |  |
| K-X.6 | “the sense of trips, n ∈ ℕ (choice)” | FIXED | **Value:** “`signed_trip_limit` (`Act` 83): "The opposite orientations have the same integer selection"” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED in Lean (HIDDEN CHOICE, DA T-56)” **Source; what rests on it (the row's last column):** “`TripRoutes`” | 446 |  |
| K-X.7 | “J = Q, a packet's cycle reads its action (identification)” | NOT FIXED | **Would fix it:** “not yet understood what fixes it; nothing on file names the data” | 447 |  |
| K-X.8 | “registry 2.2 in math” | POINTER | **Held by:** “a pointer; not counted here; held by the registry, entry 2.2 (`THINGS_THAT_JUST_ARE.md`, version 0.7)” **The row keeps:** “Its first clause, "as finely as granularity allows": DEFINED as NEAREST (registry 2.2, v0.7: "**Its mathematics, NEAREST**"; the note to A5, `PRINCIPLES_DRAFT_v0.5.md`; K-X.9), label AXIOM in the author's words, "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102, adopted msg_1107). Its second clause, "no finer than an internal space": no mathematics on file (G2, `PRINCIPLES_DRAFT_v0.5.md`); nothing on file names the data. Home of registry 2.2: the registry, entry 2.2 (WHW row 2, msg_920; GRN-8).” | 448 |  |
| K-X.9 | “A5 in math” | POINTER | **Held by:** “a pointer; not counted here; held by NEAREST, the note to A5 in `PRINCIPLES_DRAFT_v0.5.md`” **The row keeps:** “DEFINED as NEAREST: of all the next configurations Granularity allows, the collapse takes one at the least d = ‖x‖ + c\|t\| (Lean `MinimumScale.MS.LeastStep.Nearest`, `least_step`; GRN-20, new results, item 5; STOP 1, msg_1107); label AXIOM in the author's words, "An AXIOM that cannot be proven true or false. It is something that just is" (msg_1102, adopted msg_1107). (Before CO-8b: NOT FIXED, to define, "nothing on file names the data".)” | 449 |  |
| K-X.10 | “the components of forms B and C (functions)” | NOT FIXED | **Would fix it:** “the Geometry's connection, metric and tilts in math (Geometry PROSE ONLY, DA T-28)” | 450 |  |
| K-X.11 | “s* = ħ (number)” | POINTER | **Held by:** “a pointer; not counted here; held by AN-1, `ANCHORS_v0.2.md`” **The row keeps:** “as K-S.6” | 451 |  |
| K-X.12 | “the scale of the unit in the trip predicate (number)” | FREE BY RESULT | **Free by:** “`trip_scale` (`Act` 101): TripPhase (d·s) (2π(d·J)) R ⟺ TripPhase s (2πJ) R for every d > 0, "Trip data by themselves supply no SI calibration"; `wholeTurn_iff` holds for every s ≠ 0” | 452 |  |
| K-X.13 | “a finite admitted census, or a top frequency ω_max (number)” | NOT FIXED | **Would fix it:** “B15 OPEN; GC-INT's test G.T06, "Vacuum census": "Finite full constrained oscillator census or valid complete packing certificate. An additional admitted mode defeats an exhaustive list; nondetection does not prove finiteness." This row with GRN-U is the home of the top frequency, the statement that makes a physical wave a finite sum of modes (WHW section 7, Q2; msg_1101); the Geometry and Collapse files point here.” | 453 | F5.1 |
| K-X.14 | “whether "granularity" also names the wave's change (choice)” | NOT FIXED | **Would fix it:** “the author's (forms B and C against form A). Home of carrying motion to the next moment: COL-17, the Collapse file, pointing to registry 2.3 (WHW row 18, msg_871).” | 454 |  |
| K-X.15 | “the tie from `passes` and `Decay.Granularity.values` to 𝒜_a (function)” | NOT FIXED | **Would fix it:** “DA T-09: "to define how (c) and (d) come from (a)"” | 455 |  |

### 3.3 The Collapse (`OBJECT_COLLAPSE_v0.1.md`)

#### The Collapse · M³ (“Layer 3. Constants of M3”) · FIXED 3, NOT FIXED 4, FREE BY RESULT 0, POINTER 5

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| M-1 | “The external block is in the event (choice)” | FIXED | **Value:** “every internal space "and also m3,1" (msg_992); the history's external block (DefinedOptions D1)” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 304 |  |
| M-2 | “The centre is a place in M3,1 (convention)” | FIXED | **Value:** “centre(p, w, x) = Σ_i p_i w_i x_i / Σ_i p_i w_i (GEM\Odds\CurvedOdds.lean:297); msg_65” **Uncertainty:** none stated in the row (the row's kind: convention) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 305 |  |
| M-3 | “The local factor for gravity, one body (function)” | POINTER | **Held by:** “held by GEO-X-19, row M3-f, `OBJECT_GEOMETRY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “w = 1/f on the held rulers; held by the Geometry: GEO-X-19, `OBJECT_GEOMETRY_v0.1.md`, its row M3-f (the odds' factors p_i and w_i; who holds what, row 6; msg_55); this row's text moved there in the correction round (CO-7); the home's state: FIXED” | 306 |  |
| M-4 | “The local factor for several bodies and for the other forces (function)” | POINTER | **Held by:** “held by GEO-X-19, row M3-g, `OBJECT_GEOMETRY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “held by the Geometry: GEO-X-19, `OBJECT_GEOMETRY_v0.1.md`, its row M3-g (who holds what, row 6; msg_55); this row's text (R7's checked headline, the observations that decide, AN-6, msg_962) moved there in the correction round (CO-7); the home's state: NOT FIXED” | 307 |  |
| M-5 | “What an option is: a label or a place, a cell of RC-1 (choice)” | POINTER | **Held by:** “held by GRN-OPT, `OBJECT_GRANULARITY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “held by Granularity: GRN-OPT, `OBJECT_GRANULARITY_v0.1.md` (what an option is, the options and the filter `passes`; who holds what, row 1; msg_919); this row's text moved there as what the definition must settle (CO-7); the home's state: DEFINED TWICE (part of ALARM 1); until CO-8b this row read NOT FIXED” | 308 |  |
| M-6 | “The step from the offset to an acceleration (function)” | NOT FIXED | **Would fix it:** “P-TICK2, P-SPREAD-TICK, P-LOCAL-READ (UNTRACED) give −g at first order (ODDS-5); no data on file names what fixes them: not yet understood. MOMENTUM-1 (`one_condition`, CFO\Momentum.lean): at an overlap event Granularity's filter keeps the centre of energy, and the moment about every origin, exactly when the overlap's mean place is the centre of energy, x_ov = X₀ (central result 11, `PRINCIPLES_DRAFT_v0.5.md`: "Its hypotheses, with their labels: each body's odds sum to one (a definition); the joint odds before the event are p_A(i)p_B(j) (PRODUCT-ODDS, UNTRACED); every option with the bodies at different places passes (APART-PASSES, UNTRACED); no option with both bodies at one place passes (DERIVED in the module on ONE-MODE and PHASE-UNIFORM, both UNTRACED, through the whole-turn test of the standing-wave axiom); the odds after the filter are P₀g/ΣP₀g (DERIVED on file, `filtered_odds`, on REGION-ACTION and the three chance premises, all UNTRACED); 0 < ρ < 1; E_A > 0 and E_B > 0 (OBSERVED); no conservation premise and no law of mechanics is used."; "one event with two bodies and one overlap is treated"; what gives the condition is not yet understood); its toy has no motion, so it does not give this step” | 309 |  |
| M-7 | “The external spatial phase of a pattern (function)” | NOT FIXED | **Would fix it:** “"Obtain a spatial wave or measured translation phase in the external ruler, or a finite bound on Σ w_j\|k_j\|. Measure independent spatial and temporal phase changes for the same preparation." (II-C Appendix D)” | 310 |  |
| M-8 | “A5, CB-INSIDE: ω_j² − c²\|k_j\|² ≥ 0 on external rulers (relation; for c > 0 the same as \|k_j\| ≤ ω_j/c)” | POINTER | **Held by:** “held by K-M3.4, `OBJECT_GRANULARITY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “the minimum step's spatial premise, MS A5, restated as CB-INSIDE (UNTRACED): held by Granularity, K-M3.4 (who holds what, row 13; task CO-8b, the table of cross-file moves, row 4), which takes what it lacks of this row ("on external rulers"; "Derived only for the gapped channel and the optical comparison; elsewhere "stopped at [the arbitrary external gradient K at fixed internal history]""; the data of M-7) from this file's `before_CO-8b` copy; the three statements of the same condition, with their domains, stand at GRN-20 and in `PRINCIPLES_DRAFT_v0.5.md`, G2; general relativity's universal form, GR2′, is not used, and the burden is on it (K-M3.4); the home's state: NOT FIXED (UNTRACED)” | 311 |  |
| M-9 | “The reach of one cycle, r < CΔt (relation)” | FIXED | **Value:** “The reach of one cycle, r < CΔt” **Uncertainty:** not a number (a relation) **Unit:** none **Anchor:** none: no observation; on an IMPORT (the IP3 clock) **Fixed by, in the row's words:** “on the IP3 clock q² = 1 − V²/C² (IMPORT)” **Test:** “its test: "the internal clock rate of an identified moving piece compared with √(1 − V²/C²), with V read by time of flight" (COLLAPSE-DEF Appendix C)” | 312 |  |
| M-10 | “The zero pairing ⟨φ_μ, φ_λ⟩ = 0 of the photon's distinguished outcomes (a needed zero)” | NOT FIXED | **Would fix it:** “disjoint supports are excluded by C2 (AUDIT_B B-6); data named: "resolve both terminal actions in a single trial and compare the outgoing phase against a prepared reference"; "recombine the two components while controlling their relative phase, then resolve the terminal transfer in a separately prepared analyser" (COLLAPSE-1 Part 3)” | 313 |  |
| M-11 | “c in d₊ = r + c\|Δt\| (number)” | POINTER | **Held by:** “held by AN-2, `ANCHORS_v0.2.md` (a pointer; not counted here)” **The row keeps:** “C, the unit of every speed (msg_872), is held by anchor AN-2, `ANCHORS_v0.2.md` (who holds what, row 16), which carries its value at every digit with its source and label and its use in the minimum step, (MS 25) to (MS 34); the home's state is its label there (the author's anchor, the unit). Not yet understood, as GRN-20 and K-M3.4 say it: what fixes MIN-1's c against C beyond RP premise 2” | 314 |  |
| M-12 | “What the collapse at T sets at frame t + 1 (function)” | NOT FIXED | **Would fix it:** “not yet understood what fixes it. msg_46's example (centres (0,0,−.56,−1), (0,0,0.5,0), (0,0,0.52,1) after the collapse; next centre (0,0,0.52); "I deliberately didn't move all +.5") and msg_76 ("We can fix the finer points of the collapse based on observed data from particle decay") point to decay data; none is named as fixing it” | 315 |  |

#### The Collapse · M¹ (“Layer 3. Constants of time (1)”) · FIXED 6, NOT FIXED 5, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| TM-1 | “One event time T for every block and frame (convention)” | FIXED | **Value:** “`Event.after T o`; I03-TIME: "Fix observer A, a clock T"” **Uncertainty:** none stated in the row (the row's kind: convention) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 327 |  |
| TM-2 | “Every frame of the history (choice)” | FIXED | **Value:** “registry 2.3; msg_871” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 328 |  |
| TM-3 | “Whose time T is across separated bodies (convention)” | NOT FIXED | **Would fix it:** “the home of the at-once moment, with COL-10 (who holds what, Q1; msg_1101); the hint msg_611 (A's time carried inward; a conditional yes); data: "clocked onsets at separated sites" (central result 5; not made) and "the swapped-site onset comparison above, carried out by observers in relative motion" (lag sum 2d/C against zero; COLLAPSE-DEF Appendix C); not on file” | 329 |  |
| TM-4 | “One T* for a whole correlated configuration (choice)” | NOT FIXED | **Would fix it:** “"Intermediate recipient readings and phase-sensitive comparisons distinguish the alternatives" (II-C Appendix D); "compare the onsets of the local physical changes (top recoil or probe torque, oscillator energy, pointer) at separated participants on registered clocks, with instrument latencies removed" (II-C Appendix C); not on file” | 330 |  |
| TM-5 | “The collapse tick τ (number)” | NOT FIXED | **Would fix it:** “the home of the tick (who holds what, row 17; RL-617: "Yes, it's part of my Collapse"); "Register the cycle against the observer's clock and identify r/Δt for the same piece in SPEED-2" (COLLAPSE-DEF Appendix D, F4); its scale reference "stops at registry entry 3.3 (just is) and awaits registration" (D7)” | 331 | F5.1 |
| TM-6 | “The pure-time bound's form (function)” | POINTER | **Held by:** “held by GRN-25, `OBJECT_GRANULARITY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “\|Δt\| ≥ (1 − η)Q/E (MS 32): held by Granularity, GRN-25, the pure-time step (who holds what, row 13; task CO-8b, the table of cross-file moves, row 3), which takes what it lacks of this row (that A2 and A3's time part enter through the packet and its pairing at x = 0) from this file's `before_CO-8b` copy; the home's state: DEFINED” | 332 |  |
| TM-7 | “The conversion of an apparatus clock to T (function)” | FIXED | **Value:** “dτ = f_lab dT; ω_T = fω_u, E_T = fE_u, ω_TΔT = ω_uΔu, E/ω invariant (II-C §4), on RP premises 3 and 5 (IMPORT into II-C). The conversion E ↦ f·E is stated in A3 as defined (`A3_AND_P0_v0.5.md`, item 2: "An energy E that the frame at a place reads counts f·E in the units of the far frame A, where f is the clock rate there"), and is DERIVED in the Geometry file (GEO-E01, GEO.clockConvert); "IMPORT into II-C" is the appendix's history” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 333 |  |
| TM-8 | “The zero residual of (T) at each reading of a closed account (zero)” | FIXED | **Value:** “Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 (A3 item 4)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 334 |  |
| TM-9 | “The forces at one moment add to zero (zero)” | FIXED | **Value:** “`forces_at_one_moment_add_to_zero`” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 335 |  |
| TM-10 | “λ_μ = r_μ p_μ for the stopped positive muon (number)” | FIXED | **Value:** “mean 2.1969803(22) μs” **Also:** “λ_μ = 455170.22(46) s⁻¹ with δλ = δτ/τ²” **Uncertainty:** (22) on the last two digits of the mean, μs; (46) on the last two digits of λ_μ, s⁻¹ (as the row writes them) **Unit:** μs for the mean; s⁻¹ for λ_μ **Anchor:** MuLan, an evaluated value (IMPORT); no entry of ANCHORS_v0.2.md or OBSERVATIONS_v0.1.md holds it **Fixed by, in the row's words:** “(MuLan, an evaluated value, IMPORT)” **The anchor's source, as the files name it:** “(II-C, C-decay); DY's numerical anchor” (OBJECT_COLLAPSE_v0.1.md:336) | 336 | F5.2 |
| TM-11 | “r_μ and p_μ separately (numbers)” | NOT FIXED | **Would fix it:** “"obtain separately calibrated opportunity and daughter counts against parent time. MuLan's primary positron time histograms, exposure and corrections are needed for an independent survival reduction" (II-C Appendix D); not on file ("No primary detector histogram, exposure and correction data are frozen here")” | 337 |  |
| TM-12 | “The survival law's form: constant rate, opportunities Δ apart, or a prepared phase (function)” | NOT FIXED | **Would fix it:** “"A survival curve resolved at the opportunity spacing, with tagged survival after each opportunity, decides between them for a named parent" (II-C Appendix C); not on file” | 338 |  |

#### The Collapse · K_Q (“Layer 3. Constants of electric charge”) · FIXED 3, NOT FIXED 2, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| Q-1 | “The reading the collapse keeps (function)” | FIXED | **Value:** “J_Q = Σ_n ε(X_n, P_n), constant along a connected surviving family (`turn_constant`; TRIP-PHASE and CU-P11's whole-turn clause are stated on the standing-wave axiom, V05 item 14, confirmed by msg_1047: COL-31, COL-32)” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 350 |  |
| Q-2 | “The spectator identity (zero)” | FIXED | **Value:** “A_q = 1; zero energy and impulse increments (II-C, C-seven)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 351 |  |
| Q-3 | “The charge-initiated event: support, transfer, recipients (function)” | NOT FIXED | **Would fix it:** “"On the specific fibre, obtain the complete-packet return test, initiating interaction, recipient changes and full outgoing Cauchy data. Register before/after quadratures and compensating energy or impulse on the same event." (II-C Appendix D); not on file” | 352 |  |
| Q-4 | “The time floor's form (function)” | FIXED | **Value:** “\|Δu_q\| ≥ (1 − η)\|m\| s_q/E_q on the nonzero sector; none on the neutral line (II-M Interface 5)” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 353 |  |
| Q-5 | “The signed readout of real daughters (function)” | NOT FIXED | **Would fix it:** “"the comparison that identifies the signed electric endpoint sums with the conserved circulation" (D6, F3); data named: a charge-changing search, Borexino 2015 (e⁻ → ν + γ): "A signal with its calibrated response and backgrounds would test the charge-changing endpoint interpretation" (COLLAPSE-DEF D8); its readings are not on file” | 354 |  |
| Q-6 | “Free evolution between collapses (function)” | POINTER | **Held by:** “held by Q-l and GEO-X-20, `OBJECT_GEOMETRY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “E_Q and J_Q kept (`free_evolution_conserves`, on the electric Form only): held by the Geometry, its Layer 3 row Q-l and its entry GEO-X-20 (free evolution between collapses, every space; task CO-8b, the table of cross-file moves, row 1), with the electric export GEO.Q.conserve, which carries the label line (P1 to P4); the home's state is the state (Q-l: FIXED)” | 355 |  |

#### The Collapse · K_S (“Layer 3. Constants of spin”) · FIXED 5, NOT FIXED 3, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| S-1 | “The trigger threshold (number)” | FIXED | **Value:** “𝒜_c = s*” **Uncertainty:** its number is AN-1's **Unit:** J s (AN-1) **Anchor:** AN-1 for the number; the threshold by C-TRIG (UNTRACED) **Fixed by, in the row's words:** “s* = ħ = h/(2π), the one unit, held by anchor AN-1, `ANCHORS_v0.2.md` (who holds what, row 3), which carries h (the SI defining value, exact, IMPORT), ħ at every digit with II-M's 17-digit value, and CAL's label (OBSERVED, used as the anchor, msg_874)” | 367 |  |
| S-2 | “The phase measure that selects the branch (function)” | FIXED | **Value:** “the conditional measure of χ is uniform (C-PHASE: "geometry alone does not determine that preparation")” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED, in CE” | 368 |  |
| S-3 | “The spin odds (function)” | FIXED | **Value:** “p_σ = ½ + σ n·S/Q (V1, C-VOL, C-PHASE UNTRACED)” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 369 |  |
| S-4 | “The reset form (function)” | NOT FIXED | **Would fix it:** “one of COL-16's five forms (ALARM 2); "not solvable until de have fully defined N5" (msg_992); data named for C-END: "resolve both terminal actions in a single trial and compare the outgoing phase against a prepared reference" (COLLAPSE-1 Part 3)” | 370 |  |
| S-5 | “The worked event's results (numbers)” | FIXED | **Value:** “results τ* = 4/(19Γ), (p₊, p₋) = (3/4, 1/4), W = 19ΓQ/4, n* = (√3(1 − cos α*)/4, sin α*/2, (3 + cos α*)/4), α* = √3Γτ* = 4√3/19” **Also:** “C1 (40) displays (0.0284699828, 0.1783075562, 0.9835628477), its results data give (0.02846998283709777, 0.17830755624104105, 0.9835628477451775), and a 30-digit evaluation gives (0.028469982837097795836, 0.17830755624104105342, 0.98356284774517756213) (20 significant digits shown)” **Uncertainty:** exact for the stated preparation; the decimals are displays and evaluations, with their digits as the row states **Unit:** the preparation's own units (Γ, Q) **Anchor:** none: no observation; derived for the stated preparation **Fixed by, in the row's words:** “preparation ω₀ = 10Γ, ε = 9/20, ω̄ = 11Γ/2, 𝒥 = Q/(2Γ), B = ΓQ, E_R = ΓQ/4, b(0) = √Q(√3/2, 1/2)ᵀ” | 371 | F5.4 |
| S-6 | “The kept spin reading (function)” | FIXED | **Value:** “the fixed-lattice theorem on a registered complete GT cycle (D6), on spin A1 to A5” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 372 |  |
| S-7 | “A physical minimum-step witness on spin (existence)” | NOT FIXED | **Would fix it:** “"Exhibit one registered transition with the physical closing, support, actual displacement, resources and balances on the same branch. Fix the physical action from an independent action-sensitive reading, then test the predicted displacement on a different preparation." (II-C Appendix D)” | 373 |  |
| S-8 | “The higher-mode conversion χ₃ → φ₊ (function)” | NOT FIXED | **Would fix it:** “ΔE = QΩ(√15 − √3) and ΔS_z = Q are "retained handoff requirements, not a completed filter" (CE §1.2); no data named: not yet understood” | 374 |  |

#### The Collapse · K_C (“Layer 3. Constants of colour”) · FIXED 3, NOT FIXED 2, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| C-1 | “The reading the collapse keeps (choice)” | NOT FIXED | **Would fix it:** “candidates: the signed single circuit (values (n + 1/2)s, n a whole number), 2J_C, I_C, 2E_C/ν, and a fifth on TRIP-SIGN; "The physical comparison that selects among them is not yet understood" (D6); no data named” | 386 |  |
| C-2 | “The spectator identity (zero)” | FIXED | **Value:** “A_C = 1; the free jump is the identity (II-C, C-seven)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 387 |  |
| C-3 | “The receiver bound (relation)” | FIXED | **Value:** “\|J_R⁻ − ΔJ_A\| ≤ E_R⁺/ν_C, from E_± = (E_R⁺ ± ν_C J_R⁺)/2” **Uncertainty:** none stated in the row (the row's kind: relation) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 388 |  |
| C-4 | “The intrinsic colour event: odds, admission, support (function)” | NOT FIXED | **Would fix it:** “the data of Q-3, on the colour fibre (II-C Appendix D); "None of these endpoint balances gives intrinsic odds"” | 389 |  |
| C-5 | “The time floor's form (function)” | FIXED | **Value:** “\|Δu_C\| + \|δ\|/ν_C ≥ B_C (II-M Interface 5)” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 390 |  |
| C-6 | “Free evolution between collapses (function)” | POINTER | **Held by:** “held by C-i and GEO-X-20, `OBJECT_GEOMETRY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “each colour coefficient changes by a phase only: held by the Geometry, its Layer 3 row C-i and its entry GEO-X-20 (free evolution between collapses, every space; task CO-8b, the table of cross-file moves, row 1), which take this row's Lean, label and state from this file's `before_CO-8b` copy; the home's state is the state (C-i: FIXED)” | 391 |  |

#### The Collapse · K_F (“Layer 3. Constants of flavour”) · FIXED 2, NOT FIXED 3, FREE BY RESULT 0, POINTER 1

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| F-1 | “The reading the collapse keeps (function)” | NOT FIXED | **Would fix it:** “"Derive the flavour space's readings of parent and daughters from the Geometry and compare them with the catalogue's tags, a constraint, on one such branch" (TOTALS-KEPT Appendix D); on file as a constraint: 1,304 listed decay modes with differing catalogue tags (census, IMPORT)” | 403 |  |
| F-2 | “The spectator identity (zero)” | FIXED | **Value:** “A_F = 1; the free map keeps each E_n” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 404 |  |
| F-3 | “The driven pure-to-pure transfer (numbers)” | FIXED | **Value:** “A_F = 0; ∫\|φ₁φ₂\| dμ = 8/(3π)” **Uncertainty:** exact **Unit:** none **Anchor:** none: no observation; derived **Fixed by, in the row's words:** “(II-C, C-seven)” | 405 |  |
| F-4 | “The intrinsic flavour event: admission, daughter map, recipients (function)” | NOT FIXED | **Would fix it:** “the data of Q-3, on the flavour fibre (II-C Appendix D)” | 406 |  |
| F-5 | “The spectral cutoff ω_max of an admitted flavour class (number)” | NOT FIXED | **Would fix it:** “it would set the floor (1 − η_max)/ω_max; "An internal mode cutoff or a physical closing on one row cannot fix the other six" (II-M Interface 5); not yet understood what fixes it” | 407 | F5.1 |
| F-6 | “Free evolution between collapses (function)” | POINTER | **Held by:** “held by F-h and GEO-X-20, `OBJECT_GEOMETRY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “the flavour energy is constant on a fixed-end solution: held by the Geometry, its Layer 3 row F-h and its entry GEO-X-20 (free evolution between collapses, every space; task CO-8b, the table of cross-file moves, row 1), which take this row's Lean, label and state from this file's `before_CO-8b` copy; the home's state is the state (F-h: FIXED)” | 408 |  |

#### The Collapse · K_I (“Layer 3. Constants of inertia”) · FIXED 2, NOT FIXED 3, FREE BY RESULT 1, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| I-1 | “The reading the collapse keeps (choice)” | NOT FIXED | **Would fix it:** “Q, E*/ν or the signed harmonic action; TRIP-1's packet gives Q/s = 3/4 and E*/(νs) = 1, so they differ; "Which turn supplies the physical inventory is not yet understood" (D6); no data named” | 420 |  |
| I-2 | “The spectator identity; one centre (zero)” | FIXED | **Value:** “A_I = 1; "The free one-centre flow keeps one centre" (II-C, C-seven)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 421 |  |
| I-3 | “The band angle β of an equal-action rotation (number)” | FREE BY RESULT | **Free by:** “(1, 0) ↦ (cos β, sin β) gives A_I = cos β, the same energy and zero directional reading for every β (II-C, C-seven, inertia row)” | 422 |  |
| I-4 | “One clock for every part (function)” | FIXED | **Value:** “`one_clock`, `every_store_on_clock`” **Uncertainty:** not a number (a function) **Unit:** none **Anchor:** none: no observation; on its premises (UNTRACED) **Fixed by, in the row's words:** “on CoLocation, CurvM31, EXT-CLOCK (UNTRACED; EXT-CLOCK has general relativity's clock form, AUDIT_B B-5)” **Test:** “its test named: "OWN-1's small-effect test"” | 423 |  |
| I-5 | “The intrinsic inertia event, one-to-one or one-to-many (function)” | NOT FIXED | **Would fix it:** “"Produce one supported 𝒞^{(a)}_{T,ℓ} from a one-centre preparation with complete outgoing waves, positions, centre momenta and any changed binding. Compare their subsequent resolved trajectories and tags." (II-C Appendix D)” | 424 |  |
| I-6 | “The spectral cutoff of an admitted inertia class (number)” | NOT FIXED | **Would fix it:** “as F-5; not yet understood what fixes it” | 425 | F5.1 |

#### The Collapse · K_G (“Layer 3. Constants of gravitational coupling”) · FIXED 2, NOT FIXED 2, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| G-1 | “The reading the collapse keeps (choice)” | NOT FIXED | **Would fix it:** “Q_G, E_G/Ω₁ or the signed translation reading; "The physical cycle, unit and complete-packet domain are not yet understood" (D6); no data named” | 437 |  |
| G-2 | “The spectator identity; zero jump impulse (zero)” | FIXED | **Value:** “A_G = 1; the driven stroke has zero jump impulse at each sample (II-C, C-seven)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 438 |  |
| G-3 | “The instantaneous continuation (function)” | FIXED | **Value:** “"Its only instantaneous continuation has overlap one" (II-M Interface 5)” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 439 |  |
| G-4 | “The intrinsic event: admission, support, map, recipients (function)” | NOT FIXED | **Would fix it:** “"A moving GC-initiated successor stops at admission, support registration, actual map and recipient transfers"; the data of Q-3 on this fibre” | 440 |  |

#### The Collapse · K_E (“Layer 3. Constants of charge coupling”) · FIXED 3, NOT FIXED 2, FREE BY RESULT 0, POINTER 0

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| E-1 | “The reading the collapse keeps (choice)” | NOT FIXED | **Would fix it:** “"The comparison, unit and domain for complete receiver waves are not yet understood" (D6); no data named” | 452 |  |
| E-2 | “The spectator identity (zero)” | FIXED | **Value:** “A_E = 1 on both CE signs (II-C, C-seven)” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 453 |  |
| E-3 | “The driven endpoint (function and numbers)” | FIXED | **Value:** “the higher pure endpoint at shares 3/4, 1/4 on ω, 2ω needs 3ωQ_E/4 from an actual source; trial overlaps √3/2 and 1/2” **Uncertainty:** exact **Unit:** the preparation's own units **Anchor:** none: no observation; derived on EQP1 to EQP6 (UNTRACED) **Fixed by, in the row's words:** “(EQP1 to EQP6 UNTRACED)” | 454 |  |
| E-4 | “The vacuum endpoint (zero)” | FIXED | **Value:** “"A pulse from vacuum has no normalized incoming overlap"” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 455 |  |
| E-5 | “The receiver-initiated event (function)” | NOT FIXED | **Would fix it:** “"stops at its opportunity, support, whole-wave closing and reset" (II-M Interface 5); the data of Q-3 on this fibre” | 456 |  |

#### The Collapse · no single space (K-X) (“Layer 3. Constants of no single space”) · FIXED 8, NOT FIXED 12, FREE BY RESULT 1, POINTER 4

| Row | Symbol and name, as the file gives them | State | Fixed: value, uncertainty, unit, anchor · Not fixed: the data that would fix it, in the file's words | Line | Flags |
|---|---|---|---|---|---|
| X-1 | “It occurs; Σ odds = 1 (zero and normalization)” | FIXED | **Value:** “It occurs; Σ odds = 1” **Uncertainty:** exact **Unit:** none **Anchor:** none: no observation; registry 2.1 and the author's word **Fixed by, in the row's words:** “registry 2.1; msg_933” | 468 |  |
| X-2 | “One label for every block and frame (convention)” | FIXED | **Value:** “`shiftHistory … T o …`; `Event.after T o`” **Uncertainty:** none stated in the row (the row's kind: convention) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 469 |  |
| X-3 | “Separate maps (choice)” | FIXED | **Value:** “msg_714; `SeparateMap`; built into `Event` (HIDDEN CHOICE, COL-5); results that use it depend on which basis the spaces have (A2's footnote, COL-5)” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 470 |  |
| X-4 | “Per space or per dimension (choice)” | FREE BY RESULT | **Free by:** “both reach exactly the candidates: `some_map_iff_candidate`, `some_block_map_iff_candidate` (CFO\Decay.lean:199, :207)” | 471 |  |
| X-5 | “Where it acts: every internal space and M3,1 (choice)” | FIXED | **Value:** “msg_992 (msg_66 kept beside it)” **Uncertainty:** none stated in the row (the row's kind: choice) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 472 |  |
| X-6 | “Its domain: the particles within the causal boundary, past, present and future (choice)” | NOT FIXED | **Would fix it:** “"I think the cosmology work will be required in order for us to get the complete definition" (msg_992); no data named: not yet understood” | 473 |  |
| X-7 | “The odds function (function)” | FIXED | **Value:** “EP-11: "No deciding observation is named in the module"; the definition must settle DEFINITIONS_AUDIT's four points; since ODDS-JOIN, what remains is a derivation of REGION-ACTION from the Geometry (not yet understood). This row, with COL-7, is the home of the odds (who holds what, row 5); REGION-ACTION's home is `SECONDARY_AXIOMS_v0.5.md`, a named premise beside P-AA-SAMPLE (who holds what, Q3 (c), msg_1101)” **Uncertainty:** none stated in the row (the row's kind: function) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED in form, on its premises: one odds since 2 December (V05 item 8, last note; msg_1075), by ODDS-JOIN `c3_odds_eq_f1_odds_iff` with every option passing, the physical volume of option i vol_i = V · p_i · w_i (`PhysVolOfOption`) and REGION-ACTION (UNTRACED); COL-7. Earlier: NOT FIXED (ALARM 1)” | 474 |  |
| X-8 | “The domain of the filter, D-SPACE or D-JOINT (TRIP-DOMAIN) (choice)” | POINTER | **Held by:** “held by TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md` (a pointer; not counted here)” **The row keeps:** “which waves make their own trips: held by the standing-wave axiom's file, TRIP-DOMAIN, "What this axiom does not settle" (who holds what, Q4 (a)); this row's text as it stood, with its data named, is handed to the controller for the home (`RULES\PHYSICS_SPRINT_ONE_v0.1\wp50_close_out_2026-12-02\co8b_col_text_for_TRIP-DOMAIN.md`); the home's state: which domain is physical is not yet understood” | 475 |  |
| X-9 | “Rejected labels have zero odds (zero)” | FIXED | **Value:** “`zero_odds_of_merge`” **Uncertainty:** none stated in the row (the row's kind: zero) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 476 |  |
| X-10 | “The conserved totals (list)” | FIXED | **Value:** “A3: the complete energy count, momentum at every moment, charge, the signed baryon count (`A3_AND_P0_v0.5.md`)” **Uncertainty:** none stated in the row (the row's kind: list) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file | 477 |  |
| X-11 | “How each conserved total is read on a space, COUNT-FORM (function)” | NOT FIXED | **Would fix it:** “"For each internal space, derive from the Geometry the comparison basis, each mode's reading and its orientation, and show that the collapse's form is diagonal there" (TOTALS-KEPT Appendix D); the observed conservations constrain it” | 478 |  |
| X-12 | “The scope of a face: one space or the whole closed system (choice)” | NOT FIXED | **Would fix it:** “the per-space reading contradicts "the observation that a parent at rest decays into daughters that move apart" (AUDIT_B B-4, with the inventory's AN14, the free neutron's channel, OBSERVED)” | 479 |  |
| X-13 | “The face condition on the faces the Geometry gives (relation)” | FIXED | **Value:** “`face_condition_of_conservation`; its test: "Derive the faces and weights of one collapse, for example one decay, from the Geometry and granularity" (COLLAPSE-AXIOM CA-1)” **Uncertainty:** none stated in the row (the row's kind: relation) **Unit:** none stated in the row **Anchor:** none named in the row: no observation fixes it on file **Fixed by, in the row's words:** “FIXED, by A3” | 480 |  |
| X-14 | “The outcome's form (function)” | NOT FIXED | **Would fix it:** “"mark anything related to N5 as not solvable until de have fully defined N5" (msg_992); no data named” | 481 |  |
| X-15 | “Content (definition)” | NOT FIXED | **Would fix it:** “DEFINITIONS_AUDIT T-47: whether it is the conserved totals only or also the entries the collapse places” | 482 |  |
| X-16 | “The tensor form, not necessarily linear (function)” | NOT FIXED | **Would fix it:** “GC-T notation only, on hold; not yet understood” | 483 |  |
| X-17 | “η_max (number)” | POINTER | **Held by:** “held by K-M3.5, `OBJECT_GRANULARITY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “the minimum step's separation margin (MS A7): held by Granularity, K-M3.5, η and η_max (who holds what, row 13; task CO-8b, the table of cross-file moves, row 4), which takes this row's text (when η_max = 0; the data named, II-C Appendix D) from this file's `before_CO-8b` copy; the home's state: NOT FIXED” | 484 |  |
| X-18 | “E_cap (number)” | POINTER | **Held by:** “held by K-M3.6, `OBJECT_GRANULARITY_v0.1.md` (a pointer; not counted here)” **The row keeps:** “the observer's energy cap in (MS 26) and (MS 32): held by Granularity, K-M3.6, E_D^cap per observer class (who holds what, row 13; task CO-8b, the table of cross-file moves, row 4), which takes this row's text (the data named, II-C Appendix D; "No measured physical laboratory or regional A6 is supplied") from this file's `before_CO-8b` copy; the home's state: NOT FIXED (UNTRACED)” | 485 |  |
| X-19 | “s* = ħ (number)” | POINTER | **Held by:** “held by AN-1, `ANCHORS_v0.2.md` (a pointer; not counted here)” **The row keeps:** “s_Q = s_* = s = ħ, one unit, by the standing-wave axiom ("s is the unit fixed by Planck's action", `AXIOM_STANDING_WAVES_v0.5.md`, the axiom's math; msg_1090; msg_1089): held by anchor AN-1 (who holds what, row 3; msg_874), which carries CAL, h's SI value, ħ, ħc and ħc/√2 at every digit, Millikan's two routes for s_Q with their values and percentages (by the one unit, a test of the unit, not a second definition), and that a direct comparison of the spin step with the electric step is not on file; the home's state is its label there (OBSERVED, used as the anchor; the unit: AXIOM; DEFINED: one unit)” | 486 |  |
| X-20 | “The physical pairing of the old and new wave (function)” | NOT FIXED | **Would fix it:** “the home of the pairing of an old and a new configuration (who holds what, Q5 (b), msg_1101; the Granularity file's K-M3.3 and the Geometry file's D-25 point here): A_a(−, +) = Σ_j conj(b⁻_aj) b⁺_aj / √(Q⁻_a Q⁺_a) on space a's modes, "With the physical axes and modes registered on both sides" (II-C (1)); `MS.Packet.pairing` (MSL\Pairing.lean:54); the physical identification of old with new is not on file; the data of X-17 (II-M Interface 1: "stopped at [the missing physical pairing and transport of that complete pattern]")” | 487 | F5.1 |
| X-21 | “One parent to separating daughters, the one-to-two map (function)” | NOT FIXED | **Would fix it:** “the data of I-5 (II-C Appendix D)” | 488 |  |
| X-22 | “FIBRE-DATA and WHOLES-ARE-PARTS (relation)” | NOT FIXED | **Would fix it:** “data named: "a resolved count of whole units per part for a two-unit preparation through a distinguishing photon" (COLLAPSE-1 Part 3), the data X-8 named until CO-8b; not on file” | 489 |  |
| X-23 | “C2's dependence: a collapse changes the odds of every wave it overlaps (relation)” | NOT FIXED | **Would fix it:** “a proof to write (principles C2), not data” | 490 |  |
| X-24 | “The optical event (function)” | NOT FIXED | **Would fix it:** “"Obtain the external optical mode coupling, source and receiver transitions, joint response classes, positive energy roots and clock of first eligible overlap. Coincident port readings, recoil and energy-resolved source/receiver readings test the same branch." (II-C Appendix D)” | 491 |  |
| X-25 | “The position sampling of a decay, LT-P16 to LT-P18 (function)” | NOT FIXED | **Would fix it:** “"Obtain the free reference evolution, the conserved physical volume and the sampling of the position outcome from the Geometry and Collapse of the parent's own spaces. Measure the proper volumes of matched regions of a spreading wave independently; their ratio tests conserved volume" (II-C Appendix D)” | 492 |  |

## 4. The same constants on the other pages

### 4.1 Section 4 of the seven “at a Glance” pages (site, 28 to 30 November)

| Page | Line | Constant | What it is, in the page's words | State on the page | How it is fixed, in the page's words | The rows that hold it (this file's match) | Flag |
|---|---|---|---|---|---|---|---|
| Electric-Charge\Summary.html | 192 | κ_Q | “charge per unit of turning” | “Fixed” | “By Millikan's 1916 photoelectric measurement: the stopping voltage against the light's frequency.” | GEO:Q-d, AN-7 | agrees with the rows |
| Electric-Charge\Summary.html | 193 | s_Q | “the whole unit of turning” | “Fixed” | “By Millikan's oil-drop charge step together with κ_Q: s_Q = Δ / κ_Q. It comes out at h/2π.” | GEO:Q-e, GRN:K-Q.6, AN-1 | F2.1 |
| Electric-Charge\Summary.html | 194 | L_Q | “the line's length” | “Not yet fixed” | “Would be fixed by resolving the distance between the two ends.” | GEO:Q-a | agrees with the rows |
| Electric-Charge\Summary.html | 195 | v_Q | “the wave speed on the line” | “Not yet fixed” | “Count the nodes and time one harmonic: v_Q = L_Q ω_n / (nπ). A frequency alone fixes only v_Q / L_Q.” | GEO:Q-b | agrees with the rows |
| Electric-Charge\Summary.html | 196 | α_Q | “the energy scale: how much energy a wave of a given size carries” | “Not yet fixed” | “Measure the energy delivered to a circular reference wave: α_Q = 2E_Q / (L_Q ω_n^2 A^2).” | GEO:Q-c | agrees with the rows |
| Spin-from-Internal-Geometry\Summary.html | 220 | Ω_S | “the rate of the wave: every frequency is ω_ℓ = Ω_S √(ℓ(ℓ+2))” | “Not yet fixed” | “In the documents' words: "Time indexed degrees three and one, Ω_S = Δω/(√15 − √3)". Timing one independently indexed free wave against the packet clock also gives Ω_S = ω_ℓ/√(ℓ(ℓ+2)). No spin frequency is on file.” | GEO:S-a, GRN:K-S.8 | agrees with the rows |
| Spin-from-Internal-Geometry\Summary.html | 221 | s_S | “the action step: a complete packet carries Q = n s_S, so the lowest wave's channels carry ±n s_S/2” | “Not yet fixed” | “In the documents' words: "Measure the mechanical angular impulse of a complete axial flip on a one-action doublet, s_S = \|ΔL_n\|". Separate calorimetry and free timing of the same elementary spin wave would also give s_S = E_sp/ω_1. The received value s_S = ħ is IMPORT, its physical identification UNTRACED; it is not an observation, and no theorem uses it.” | GEO:S-c, GEO:X-h, GRN:K-X.2, AN-1 | F2.2 |
| Spin-from-Internal-Geometry\Summary.html | 222 | I_S | “the storage coefficient: how much action a wave of a given size carries, Q = I_S ω_ℓ \|A\|^2” | “CONVENTION” | “It trades against the unit of the wave's value: (A, I_S) ↦ (λA, I_S/λ^2) changes no action, energy or spin reading. Declaring that unit fixes it, so it is a convention and not a physical stop, and it is not a constant of the Lean register.” | GEO:S-b, GRN:K-S.9 | F2.6 |
| Color\Summary.html | 202 | a_C | “the loop's radius; its circumference is 2πa” | “Not yet fixed” | “Measure the circumference 𝒞 once around the loop, with the sign reversal at the mark registered: a = 𝒞 / 2π. Frequencies alone leave this size free.” | GEO:C-a | agrees with the rows |
| Color\Summary.html | 203 | ν_C | “the frequency scale: how fast every wave runs around the loop, in angle per unit time” | “Not yet fixed” | “Time one identified harmonic h = \|m\| running one way: ν = ω_h / h. The clock's rate must be registered on its own. The internal speed v = aν then needs a as well.” | GRN:K-C.7, GEO:C-b | agrees with the rows |
| Color\Summary.html | 204 | M_C | “the storage coefficient: how much energy a wave of a given size carries” | “Not yet fixed” | “Measure the energy E_ref of a pure one-way wave of known amplitude A_0: M = E_ref / (ω_h^2 A_0^2), together with the ν measurement. Without a registered amplitude only M A_0^2 is reached.” | GEO:C-c | agrees with the rows |
| Flavor\Summary.html | 195 | L_F | “the line's length” | “Not yet fixed” | “Would be fixed by registering both ends of the line with an internal ruler and a unit standard: the reading is L_F.” | GEO:F-a | agrees with the rows |
| Flavor\Summary.html | 196 | v_F | “the wave speed on the line” | “Not yet fixed” | “Count the still points of an identified pattern and time it on the flavour clock: v_F = L_F ω_n / (nπ). A frequency alone fixes only v_F / L_F. On file, the four meson windows give only the bound v_F / L_F ≤ 508.7 / (96π) ≈ 1.687 ns^−1, which fixes no value.” | GEO:F-b, GRN:K-F.7 | agrees with the rows |
| Flavor\Summary.html | 197 | ℐ_F | “the storage coefficient: how much energy a wave of a given size carries” | “Not yet fixed” | “Calibrate the size of the wave, read both of its readings on a pure pattern, and measure the energy delivered to it: ℐ_F = 2E_n / (ω_n^2 A_n^2), with A_n^2 = q_n^2 + (r_n/ω_n)^2.” | GEO:F-c | agrees with the rows |
| Inertia\Summary.html | 203 | a_I | “the circle's radius; its circumference is 2πa_I” | “Not yet fixed” | “Measure the circle's circumference, a_I = 𝒞_I / (2π), or one wavelength at a counted degree, a_I = nλ_I / (2π).” | GEO:I-a | agrees with the rows |
| Inertia\Summary.html | 204 | v_I | “the wave speed around the circle” | “Not yet fixed” | “Time the identified mode: v_I = a_I ω_n / n. A frequency alone fixes only v_I / a_I.” | GEO:I-b | agrees with the rows |
| Inertia\Summary.html | 205 | κ_I | “the storage coefficient: how much energy a wave of a given height stores” | “Not yet fixed” | “Measure the wave's owned energy and its height: κ_I = 2E_I / (A^2 ω_n^2). The unit of the wave's value must be set first, since rescaling the value and κ_I together changes nothing.” | GEO:I-c | agrees with the rows |
| Inertia\Summary.html | 206 | C | “the clock-comparison speed: it sets how much slower the centre's clock runs at a given speed” | “Not yet fixed” | “An external baseline, speed and clock ratio give C = V / √(1 − (dτ/dt)^2). A reading at rest gives no value. Identifying C with the measured speed of light rests on RP premise 2 IMPORT.” | AN-2, GEO:1-d | F2.4 |
| Gravitational-Coupling\Summary.html | 200 | a_G | “the circle's radius with no tide” | “Not yet fixed” | “Resolve a registered internal circumference: a_G = 𝒞_G / 2π.” | GEO:G-a | agrees with the rows |
| Gravitational-Coupling\Summary.html | 201 | v_G | “the wave speed on the circle” | “Not yet fixed” | “At zero tide, count the nodes and time the mode on the receiver's clock: v_G = a_G ω_n / n. A frequency alone fixes only v_G / a_G.” | GEO:G-b | agrees with the rows |
| Gravitational-Coupling\Summary.html | 202 | κ_G | “the storage coefficient: how much energy a wave of a given size stores” | “Not yet fixed” | “Measure the work delivered and the wave's amplitude at a frozen extremum: κ_G = 2E_G / (ω_n^2 A^2).” | GEO:G-c | agrees with the rows |
| Gravitational-Coupling\Summary.html | 203 | λ_G | “the susceptibility: how strongly the tide along the marked direction changes the circle” | “Not yet fixed” | “A gradiometer reads the tide χ; after the body's external spatial moments are subtracted, λ_G = [(ω_∥ / ω_⊥)^2 − 1] / χ. Separate test: (ω_45° / ω_⊥)^2 = 1 + λ_Gχ / 2.” | GEO:G-d, GRN:K-G.5, AN-9 | agrees with the rows |
| Gravitational-Coupling\Summary.html | 204 | G | “the far-source normalization, outside the circle itself: it is needed to compute a far tide from a source” | “Fixed” | “By Cavendish's 1798 torsion balance, on file in the closing document: G = K_tor(θ_2 − θ_1) / (S_2 − S_1).” | GEO:X-j, AN-4 | F2.3 |
| Charge-Coupling\Summary.html | 198 | R_E | “the circle's radius; its circumference is 2πR_E” | “Not yet fixed” | “Measure the circle's circumference on an independent internal ruler: R_E = 𝒞_E / (2π).” | GEO:E-a | agrees with the rows |
| Charge-Coupling\Summary.html | 199 | c_E | “the wave speed around the circle” | “Not yet fixed” | “With R_E, time one counted harmonic: c_E = R_E ω_n / n. A frequency alone fixes only c_E / R_E.” | GEO:E-b | agrees with the rows |
| Charge-Coupling\Summary.html | 200 | κ_E | “the energy scale: how much energy a wave of a given size carries” | “Not yet fixed” | “On a timed harmonic, measure the stored energy at a calibrated amplitude: κ_E = 2H_E / (A^2 ω_n^2).” | GEO:E-c | agrees with the rows |
| Charge-Coupling\Summary.html | 201 | η | “the dial's angle per unit of z” | “Not yet fixed” | “Scan the amount z until both readings of the dial first come back to their start: η = 2π / Δz.” | GEO:E-e | agrees with the rows |
| Charge-Coupling\Summary.html | 202 | g | “the interaction energy per charge squared” | “Not yet fixed” | “With η known, measure the signed force on the wave at z = 0, with the charges, overlap and strength known: g = −F_z(0) / (q q_s λ C η).” | GEO:E-d | agrees with the rows |

### 4.2 Section A of the seven Patterns pages: what each says of its anchors

- “Anchor for the product on the identified step count. Millikan 1913’s individual transits, mobility and plate calibrations, uncertainties and selection are absent.” (Electric-Charge\Patterns.html:109)
- “Anchor for the action conversion on its premises. Millikan 1916’s paired voltages and frequencies, contact-potential correction, calibrations and covariance are absent.” (Electric-Charge\Patterns.html:109)
- “Anchors. The eligible primary anchor set for \((I,\Omega,s_*)\) is empty. The agreed spin calibration is \(s_*=\hbar\), OPL-0381 UNTRACED as a physical identification, OPL-0405 IMPORT as received, OPL-0382 IMPORT for the SI definition.” (Spin-from-Internal-Geometry\Patterns.html:114)
- “Anchors used. The set is empty for \(a,\nu,M\), and empty for every frozen particle’s colour preparation.” (Color\Patterns.html:128)
- “Eligible numerical anchors for a constant of the flavour space in this document: none.” (Flavor\Patterns.html:108)
- “The 2026 summaries give numerical evaluations of meson rate combinations.” (Flavor\Patterns.html:108)
- “No entry supplies an eligible numerical anchor for an independent inertia-space constant.” (Inertia\Patterns.html:93)
- “Anchors. The set of eligible, numerically supplied receiver anchors is empty.” (Gravitational-Coupling\Patterns.html:113)
- “There is one independently specified source anchor.” (Gravitational-Coupling\Patterns.html:113)
- “The frozen package gives no Cavendish deflection series, full source geometry and stiffness calibration on which to evaluate the inverse.” (Gravitational-Coupling\Patterns.html:116)
- “Anchors. The eligible set for the five receiver constants is empty.” (Charge-Coupling\Patterns.html:113)
- “A dimensionless electric-strength comparison near \(1/137\), evaluated, IMPORT under CU-P13.” (Charge-Coupling\Patterns.html:113)

The electric page names two anchors, a drop's charge step for the product κs* and the stopping-potential slope for the action conversion (s* = eS_V/(2π), κ = 2π/S_V), and says their raw readings are absent from its package; the gravitational-coupling page names one source anchor, G, with no series to evaluate it on; the other five pages name no eligible numerical anchor for a constant of their space.

### 4.3 The Fundamental Units page

- **The three it gives as fixed:** “The seven waves carry 27 constants. The historical readings fix three: two constants of the electric space, \(\kappa_Q\) and \(s_Q\), and \(G\), the gravitational constant, read by the torsion reading.” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)
- **Planck's constant:** “fix \(h=6.62607015\times10^{-34}\) joule-seconds; the anchor is \(\hbar=h/2\pi\)” (The-Fundamental-Units-of-Distance-and-Velocity.html:60); “which, combined by two routes, give values 0.86% and 0.82% below today's” (The-Fundamental-Units-of-Distance-and-Velocity.html:60)
- **C:** “The value of \(C\) is a reading like the other two. Taking it to be the speed of light timed with lamps and mirrors is an imported premise, not yet derived here.” (The-Fundamental-Units-of-Distance-and-Velocity.html:60) “Even \(C\) is on the list: the observations on file do not force its value.” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)
- **The vibration:** “Which vibration serves, with its factor, is a premise not yet traced to the three objects until such a reading is made. None is on file yet.” (The-Fundamental-Units-of-Distance-and-Velocity.html:60); “L_0=\text{size},\qquad T_0=\frac{\text{size}}{C},\qquad E_0=\frac{\hbar\,C}{\text{size}} .” (The-Fundamental-Units-of-Distance-and-Velocity.html:61); “A comparison that decides nothing: the international system of units also rests on an action, \(h\), a speed, \(c\), and one vibration, of the caesium-133 atom. Here the vibration is the particle's own.” (The-Fundamental-Units-of-Distance-and-Velocity.html:60)
- **The 24 constants it proves not forced, and the readings that would fix them** (the page's table, row for row):

| Space | Constants | Readings that would fix them, in order | At |
|---|---|---|---|
| Electric | \(L_Q,\ v_Q,\ \alpha_Q\) | “the separation of the two ends; that separation and an indexed timing; both, with the energy delivered to that wave on a calibrated circular reference” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |
| Colour | \(a_C,\ \nu_C,\ M_C\) | “the circumference at the seam; a directed indexed timing; that timing and the directed wave's energy at known amplitude” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |
| Flavour | \(L_F,\ v_F,\ I_F\) | “the separation of the two ends; that separation and an indexed timing; the timing and the turning-point energy at measured amplitude” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |
| Spin | \(\Omega_S,\ s_S\) | “the beat between degrees three and one; the angular impulse of a complete flip of a one-action doublet” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |
| Inertia | \(a_I,\ v_I,\ \kappa_I,\ C\) | “the circumference or an indexed wavelength; the size and an indexed timing; the timing, owned energy and amplitude; an outside speed with a moving-clock ratio” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |
| Gravitational coupling | \(a_G,\ v_G,\ \kappa_G,\ \lambda_G\) | “the circumference; the size and an indexed timing at zero tide; the timing, known work and normalized amplitude; a frequency ratio that depends on orientation, at an independently measured tide” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |
| Charge coupling | \(R_E,\ c_E,\ \kappa_E,\ g,\ \eta\) | “the circumference; the size and an indexed timing; the timing, wave energy and calibrated amplitude; a full cycle and the signed force at a registered source; a full display cycle” | The-Fundamental-Units-of-Distance-and-Velocity.html:64 |

Against the tables: every one of the 24 is NOT FIXED or a pointer in the Layer 3 rows, except s_S, which the library holds FIXED as the one unit (flag F2.2), and C of the inertia space, which no table holds (flags F2.4, F3.2). The tables hold more open items than the 24, among them the spin storage coefficient I and length per radian, ε, the inertia spring, the tide 𝒯, the flavour drive and the charge-coupling marks.

### 4.4 The minimum-step page

- **h:** “h=6.62607015\times10^{-34}\ {\rm J\,s}” (Minimum-Collapse-Step.html:79)
- **ħ (a rounded display):** “\approx1.0545718176461564\times10^{-34}\ {\rm J\,s}.” (Minimum-Collapse-Step.html:83)
- **the page's own words on the display:** “The value of \(h\) is exact in the present SI. The displayed decimal for \(\hbar\) is rounded.” (Minimum-Collapse-Step.html:85)
- **c:** “c=299792458\ {\rm m\,s^{-1}}.” (Minimum-Collapse-Step.html:86)
- **source:** “Source: NIST, SI defining constants, checked 28 November 2026.” (Minimum-Collapse-Step.html:88)
- **CAL:** “identifying the packet-action scale \(s_*\) with \(\hbar\) is the retained CAL premise” (Minimum-Collapse-Step.html:88)
- **ħc (a display):** “\hbar c\approx3.16152677350\times10^{-26}\ {\rm J\,m},” (Minimum-Collapse-Step.html:282)
- **ħc/√2 (a display):** “\approx2.23553702044\times10^{-26}\ {\rm J\,m}.” (Minimum-Collapse-Step.html:285)
- **no number for the cap:** “No numerical observable-universe energy budget has been supplied or inferred here.” (Minimum-Collapse-Step.html:281)

Every digit here agrees with AN-1 and AN-2 (section 5); the page says its ħ is a rounded display, and AN-1 holds the full value.

### 4.5 Document 6's reference file, section 4 (3 December)

| Line | Symbol | Value, as printed | Standard uncertainty, as printed | Unit | Anchor | Source and address |
|---|---|---|---|---|---|---|
| 170 | C | "299 792 458 m s-1" | "(exact)" | m s⁻¹ | DEFINITION: the metre (17th CGPM, 1983, Resolution 1; in its present form 26th CGPM, 2018, Resolution 1) | NIST, CODATA "speed of light in vacuum", "Source: 2022 CODATA", https://physics.nist.gov/cgi-bin/cuu/Value?c ; BIPM, https://www.bipm.org/en/si-base-units/metre |
| 171 | C, as a defining constant | "the speed of light in vacuum c is 299 792 458 m/s," | exact (a defining constant) | m s⁻¹ | DEFINITION | BIPM, 26th CGPM (2018), Resolution 1, "On the revision of the International System of Units (SI)", "effective from 20 May 2019", https://www.bipm.org/en/committees/cg/cgpm/26-2018/resolution-1 |
| 172 | Δν_Cs (unit of time) | "the unperturbed ground state hyperfine transition frequency of the caesium 133 atom ΔνCs is 9 192 631 770 Hz," | exact (a defining constant) | Hz | DEFINITION: the second | the same resolution; BIPM, https://www.bipm.org/en/si-base-units/second |
| 173 | h, the Planck constant (unit of amount) | "the Planck constant h is 6.626 070 15 × 10–34 J s," | exact (a defining constant) | J s | DEFINITION: the kilogram | the same resolution; BIPM, https://www.bipm.org/en/si-base-units/kilogram |
| 174 | G | "6.674 30 x 10-11 m3 kg-1 s-2" | "0.000 15 x 10-11 m3 kg-1 s-2" | m³ kg⁻¹ s⁻² | OBSERVED: laboratory readings (section 3.2), joined by CODATA's adjustment | NIST, CODATA "Newtonian constant of gravitation", "Source: 2022 CODATA", https://physics.nist.gov/cgi-bin/cuu/Value?bg |
| 175 | G, its relative standard uncertainty and concise form | "2.2 x 10-5"; "6.674 30(15) x 10-11 m3 kg-1 s-2" | (as left) |  |  | the same page |
| 176 | C before 1983 | "c = 299 792 458 metres per second." (recommended in 1975) | "± 4 x 10–9" (relative; "three standard deviations in the data considered") | m s⁻¹ | OBSERVED: wavelengths and frequencies of laser light, C = λν | BIPM, 15th CGPM (1975), Resolution 2, https://www.bipm.org/en/committees/cg/cgpm/15-1975/resolution-2 ; 17th CGPM (1983), Resolution 1, https://www.bipm.org/en/committees/cg/cgpm/17-1983/resolution-1 |
| 177 | C, the measured value of 1972 | not read | not read |  |  | Physical Review Letters 29, 1346 (1972), DOI 10.1103/PhysRevLett.29.1346 (the publisher refused the request; the NIST copies have no text layer) |
| 178 | G𝓜 of an arrangement | none carried (section 3.3) |  | m³ s⁻² | OBSERVED: the arrangement's orbits |  |

- **The author's decision on G:** “The decision (the author, 3 December 2026, msg_1225: "yes"): G is carried exactly as CODATA 2022 prints it, with its printed standard uncertainty. No digit is cut and none is padded.” (doc6\reference\CONSTANTS.md:184)
- **What is not yet understood about G:** “This step is not yet understood. Until it is, N1 holds for G only as "G is the laboratory's reading".” (doc6\reference\CONSTANTS.md:136)
- **The second:** “the unperturbed ground-state hyperfine transition frequency of the caesium-133 atom, to be 9 192 631 770” (doc6\reference\CONSTANTS.md:95)

### 4.6 The published axioms page, section 5 “Numbers fixed by observation”

| Line | Id | In words (not load bearing) | In mathematics (load bearing) |
|---|---|---|---|
| 96 | AN-2 | “C, the unit of every speed. Fixed by the measured speed of light.” | “C = 299 792 458 m/s, exact (the SI's defining value). κ = 1/C², the constant of the frame-independence axiom.” |
| 97 | AN-4 | “G. Fixed by torsion-balance readings (Cavendish 1798).” | “G = κ_tor Δθ/ΔS.” |
| 98 | AN-5 | “The amount of energy of the N bodies, written as L. Fixed by Newton's law at infinite distance (A4): orbits, in the limit of infinite distance, give G𝓜, with 𝓜 the total amount of energy of the N bodies.” | “From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED); L = 2G𝓜/C², a length in the formulas, not a place: there is no difference between inside and outside L.” |

## 5. The digit check (item 11 of the physics working notes: full precision)

Every digit string in the column **Shown on file** is the file's; the column **Evaluated here** is this file's evaluation of the same exact expression from the file's own inputs, in decimal arithmetic at 80 digits (π by series; 40 significant digits shown). A string agrees when it equals the exact value correctly rounded, or cut, at its own last digit. This adds no value to the library: it checks the files' arithmetic.

| At | What | Shown on file | Digits shown | Evaluated here | Verdict | Note |
|---|---|---|---|---|---|---|
| ANCHORS_v0.2.md:85 | ħ = h/(2π), in units of 10⁻³⁴ J s | “1.0545718176461563912624280033” | 29 | 1.054571817646156391262428003302280744723 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | ħ as II-gran gives it | “1.05457181764616” | 15 | 1.054571817646156391262428003302280744723 | AGREES (correctly rounded) |  |
| Minimum-Collapse-Step.html:83 | ħ as the minimum-step page displays it (II-M) | “1.0545718176461564” | 17 | 1.054571817646156391262428003302280744723 | AGREES (correctly rounded) | the page says the display is rounded |
| ANCHORS_v0.2.md:85 | ħc = hC/(2π), in units of 10⁻²⁶ J m | “3.16152677349668998788973014158” | 30 | 3.161526773496689987889730141580228614665 | AGREES (rounded and cut give the same digits) |  |
| Minimum-Collapse-Step.html:282 | ħc as the minimum-step page displays it | “3.16152677350” | 12 | 3.161526773496689987889730141580228614665 | AGREES (correctly rounded) |  |
| ANCHORS_v0.2.md:85 | ħc/√2, in units of 10⁻²⁶ J m | “2.23553702044233556441443258561” | 30 | 2.235537020442335564414432585607571104082 | AGREES (correctly rounded) |  |
| Minimum-Collapse-Step.html:285 | ħc/√2 as the minimum-step page displays it | “2.23553702044” | 12 | 2.235537020442335564414432585607571104082 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | 100 × (1 − 1.04549264/ħ), ħ in 10⁻²⁷ erg s (percent) | “0.86093497799148987475” | 20 | 0.8609349779914898747500108442582869942325 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | 100 × (1 − 1.04587872/ħ) (percent) | “0.82432485874311616493” | 20 | 0.8243248587431161649272841000382140910342 | AGREES (correctly rounded) |  |
| ANCHORS_v0.2.md:85 | ħ − 1.04549264, in 10⁻²⁷ erg s | “0.0090791776461563912624” | 20 | 0.009079177646156391262428003302280744722826 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | ħ − 1.04587872, in 10⁻²⁷ erg s | “0.0086930976461563912624” | 20 | 0.008693097646156391262428003302280744722826 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | (ħ − 1.04587872)/0.00568 | “1.5304749377035900110” | 20 | 1.530474937703590010990845651809990268103 | AGREES (correctly rounded) |  |
| ANCHORS_v0.2.md:85 | 2π × 1.04549264 | “6.5690239944123968199” | 20 | 6.569023994412396819868917144326838656574 | AGREES (correctly rounded) |  |
| ANCHORS_v0.2.md:85 | 2π × 1.04587872 | “6.5714498065957927146” | 20 | 6.571449806595792714615928459041671757521 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | 100 × (1 − 6.569/6.62607015) (percent) | “0.86129709930704551928” | 20 | 0.8612970993070455192811383079003472367403 | AGREES (rounded and cut give the same digits) |  |
| ANCHORS_v0.2.md:85 | 100 × (1 − 6.584/6.62607015) (percent) | “0.63491857236072274303” | 20 | 0.6349185723607227430274036564493661450294 | AGREES (correctly rounded) |  |
| OBJECT_GRANULARITY_v0.1.md:313 | √3/2 | “0.8660254037844386467637232” | 25 | 0.8660254037844386467637231707529361834714 | AGREES (correctly rounded) |  |
| OBJECT_GRANULARITY_v0.1.md:337 | √3 | “1.732050807568877293527446” | 25 | 1.732050807568877293527446341505872366943 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_GRANULARITY_v0.1.md:337 | √5 | “2.236067977499789696409174” | 25 | 2.236067977499789696409173668731276235441 | AGREES (correctly rounded) |  |
| OBJECT_GRANULARITY_v0.1.md:337 | √15 − √3 | “2.140932538638539591651819” | 25 | 2.140932538638539591651819058276527243890 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_GRANULARITY_v0.1.md:339 | (3√3 + √15)/4 | “2.2672839422285121914” | 20 | 2.267283942228512191440401106075004177915 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_GRANULARITY_v0.1.md:339 | (3√3 + √15)/4, G1's results data | “2.267283942228512” | 16 | 2.267283942228512191440401106075004177915 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_GRANULARITY_v0.1.md:339 | (3√3 + √15)/4, as II-gran gives it | “2.2672839422” | 11 | 2.267283942228512191440401106075004177915 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[1], 30-digit evaluation (20 shown) | “0.028469982837097795836” | 20 | 0.02846998283709779583603170103421253272988 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[1], C1's results data | “0.02846998283709777” | 16 | 0.02846998283709779583603170103421253272988 | AGREES TO DOUBLE PRECISION ONLY: correctly rounded it is 0.02846998283709780; relative difference 9.07e-16, the size of a binary floating-point rounding |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[1], C1 (40) display | “0.0284699828” | 9 | 0.02846998283709779583603170103421253272988 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[2], 30-digit evaluation (20 shown) | “0.17830755624104105342” | 20 | 0.1783075562410410534172359586006665072759 | AGREES (correctly rounded) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[2], C1's results data | “0.17830755624104105” | 17 | 0.1783075562410410534172359586006665072759 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[2], C1 (40) display | “0.1783075562” | 10 | 0.1783075562410410534172359586006665072759 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[3], 30-digit evaluation (20 shown) | “0.98356284774517756213” | 20 | 0.9835628477451775621337130033948262843506 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[3], C1's results data | “0.9835628477451775” | 16 | 0.9835628477451775621337130033948262843506 | AGREES ONLY AS CUT (not rounded) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | n*[3], C1 (40) display | “0.9835628477” | 10 | 0.9835628477451775621337130033948262843506 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | S*/Q[1] = C/Q − n*/2, displayed | “0.4187777105” | 10 | 0.4187777104736704254638457348593618253708 | AGREES (correctly rounded) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | S*/Q[2] = C/Q − n*/2, displayed | “−0.0891537781” | 9 | -0.08915377812052052670861797930033325363795 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | S*/Q[3] = C/Q − n*/2, displayed | “0.2582185761” | 10 | 0.2582185761274112189331434983025868578247 | AGREES (rounded and cut give the same digits) |  |
| OBJECT_COLLAPSE_v0.1.md:371 | −√3/4, displayed | “−0.4330127019” | 10 | -0.4330127018922193233818615853764680917357 | AGREES (correctly rounded) |  |
| OBJECT_COLLAPSE_v0.1.md:336 | λ_μ = 1/τ in s⁻¹, τ = 2.1969803 μs | “455170.22” | 8 | 455170.2170474628288656024817336778122225 | AGREES (correctly rounded) |  |
| OBJECT_COLLAPSE_v0.1.md:336 | δλ = δτ/τ² in s⁻¹, δτ = 0.0000022 μs | “0.46” | 2 | 0.4557958382714757267073926242370453603474 | AGREES (correctly rounded) |  |
| Flavor\Summary.html:196 | 508.7/(96π) = 5087/(960π), ns⁻¹ (a display on the page) | “1.687” | 4 | 1.686710823975982443867316050574959499311 | AGREES (correctly rounded) | a display; 508.7/96 = 5087/960 exactly, so the page and the Geometry's row F-a give the same bound |
| OBJECT_GEOMETRY_v0.1.md:463 | g/C² with g = 9.796 m/s², per metre, in units of 10⁻¹⁶ | “1.09” | 3 | 1.089951994910124616157738529565110587779 | AGREES (correctly rounded) | a display at three digits |
| OBSERVATIONS_v0.1.md:34 | 100 × (6.584/6.569 − 1) (percent) | “0.23” | 2 | 0.2283452580301415740599786877759171867864 | AGREES (correctly rounded) | a display |
| OBSERVATIONS_v0.1.md:70 | Pound and Rebka per metre, 5.13 × 10⁻¹⁵/45.11 m, in units of 10⁻¹⁶ | “1.14” | 3 | 1.137220128574595433385058745289292839725 | AGREES (correctly rounded) |  |
| OBSERVATIONS_v0.1.md:71 | Chou per metre, 4.1 × 10⁻¹⁷/0.33 m, in units of 10⁻¹⁶ | “1.24” | 3 | 1.242424242424242424242424242424242424242 | AGREES (rounded and cut give the same digits) |  |
| OBSERVATIONS_v0.1.md:74 | the three readings' distances from g/C², in standard errors, from the file's own numbers | “0.2, 0.3 and 0.5” | 1 | 0.418091, 0.314474, 0.478052 (six decimals shown) | DOES NOT AGREE: none of the three evaluates to 0.2 (Pound and Rebka 0.42, Chou 0.31, Bothwell 0.48, at two digits); "within 0.3 and 0.5" hold for Chou and Bothwell | per metre: Pound and Rebka 5.13/0.51 × 10⁻¹⁵ over 45.11 m; Chou 4.1/1.6 × 10⁻¹⁷ over 0.33 m; Bothwell 9.8/2.3 × 10⁻²⁰ per mm; g/C² from g = 9.796 m/s² and C = 299 792 458 m/s, unrounded |
| Inertia\Patterns.html:95 | D_π with D_ν = 0, MeV | “139.57020989” | 11 | 139.5702098869454613862745225069604204228 | AGREES (correctly rounded) |  |
| Inertia\Patterns.html:95 | D_π with D_ν = 2 MeV | “139.63726654” | 11 | 139.6372665364781120184200223978346687749 | AGREES (correctly rounded) |  |
| Inertia\Patterns.html:96 | the shift, MeV | “0.06705665” | 7 | 0.06705664953265063214549989087424835205012 | AGREES (correctly rounded) |  |
| doc6\reference\CONSTANTS.md:175 | G's relative standard uncertainty, 0.000 15/6.674 30 | “2.2 x 10-5” | 2 | 0.00002247426696432584690529343901233088114109 | AGREES (rounded and cut give the same digits) | a display |

**What the check finds.** Every value the anchors file holds at full precision (ħ, ħC, ħC/√2, the route percentages, the differences, the ratio, the routes times 2π, the printed h values' distances) agrees at every digit shown, and so do the shorter strings of the sources it names (II-gran, II-M, the minimum-step page). The surds of Granularity's rows agree at every digit. The Collapse's worked event agrees at every digit of its 30-digit evaluation and of its displays; of its results data, which are double-precision outputs and not exact values, one string differs from the exact value in its last two digits by the size of a binary rounding and one is cut rather than rounded. The muon's rate and its uncertainty agree. The flavour bound and g/C² are correctly rounded displays of the values evaluated in the table. One computed statement does not come out of the file's own numbers: `OBSERVATIONS_v0.1.md` line 74 says the three clock readings lie “within 0.2, 0.3 and 0.5 of their standard errors” of g/C²; from its own numbers they lie 0.42 (Pound and Rebka), 0.31 (Chou) and 0.48 (Bothwell) of their standard errors from it (two digits shown; the table shows six decimals). The conclusion drawn there (line 76), that these readings do not decide between the two accounts, does not change.

## 6. What fixes no number

The constraints, which help choose the Geometry and fix no number, and the observations that decide, which are not anchors, stand in `ANCHORS_v0.2.md` lines 99 to 123 and in `OBSERVATIONS_v0.1.md` Parts 2 to 4 (lines 137 to 286). This file does not copy them. Also on file and not copied: the far normalization f → 1, which the anchors file calls “a choice of unit” and not an anchor (`ANCHORS_v0.2.md`:97); the spin page's magnetic entries, which it keeps “as signed response constraints” (`Spin-from-Internal-Geometry\Patterns.html`:114); and the inertia page's three close cases of energy against inertia (`Inertia\Patterns.html`:93 to 96), whose computed values section 5 checks.

## 7. Premises, laws, established physics, watering down

- **Premises of this file.** None of its own. It copies rows and quotes; its only calculations are the evaluations of section 5, which are arithmetic on the files' digits (DERIVED).
- **Laws and imports the fixed values rest on, as the files label them, all IMPORT:** L5 (the photoelectric relation) and L8 (the volt conversion; QS-14) under κ_Q; L6 (Stokes's drag with the slip correction) under Millikan's test of the unit; L7 and L8 (the torsion reduction, the shell step) under G; L15 (the conventional α); I2 (SI defining values; evaluated values); I3 (s_S = ħ as received); the Bethe–Bloch and GEANT corrections under c/a; MuLan's evaluated mean under λ_μ; the IP3 clock and RP premise 2 under the reach of one cycle and the inertia page's C; CODATA's adjustment under Document 6's G. Unreviewed laws and imports: these; none added here.
- **Established physics, in the files' words.** The premise the files name at the anchors is general relativity's GR1, one universal G that sets the response of every energy, equal fall, λ_G = 0: at AN-4 (“inside its reduction, one universal G sets the response of every energy. That is GR1”), at AN-5 (“L1's one universal G is GR1”) and at AN-9 (“General relativity's premise is λ_G = 0 (GR1), and the burden is on it”). The observations that would decide, as named there: “a differential release of two bodies with different s_G in an independently measured varying tide” and “a rotated held receiver” (AN-9); SURF (AN-5); TWO (AN-4). The clocks at two heights decide nothing between the two accounts, in the observations file's words: “At first order both our account and general relativity's give gΔh/C², so these readings do not decide between the two accounts, or between n = 0 and n = 1.” (`OBSERVATIONS_v0.1.md`:76). Agreement is not a result.
- **Watering down: none.** Every NOT FIXED, “not on file” and “not yet understood” here is the file's own state, quoted. Where two files differ, both are given (section 8) and neither is chosen.

## 8. Flags

### 8.1 A value on file with no source named

**F1.1. The Higgs combination on the inertia page.** The section read names no data set or reference for the value it gives. The page says it is not a constant of the space; it is listed because it is a value on file.

- “The Higgs peak fixes one combination of the Higgs wave itself, n_H ν_I √κ_I \|A_H\| = 15.8196(70) GeV^1/2 evaluated, IMPORT, on the two-store branch UNTRACED. That is not a constant of the space” (Inertia\Summary.html:209)

**F1.2. The four meson windows behind the flavour bound.** The number 508.7 (5087/960 = 508.7/96) is named only as coming from “the four evaluated windows” or “The 2026 summaries”: no listing or reference that holds 508.7 is named in the sections read.

- “conditional lower bound: π·c_ns/(5087/960) ≤ L_F, with c_ns = C in length per ns, on SPEED-C (HINT) and the four evaluated windows (MX-P05, IMPORT)” (OBJECT_GEOMETRY_v0.1.md:540)
- “On file, the four meson windows give only the bound v_F / L_F ≤ 508.7 / (96π) ≈ 1.687 ns^−1, which fixes no value.” (Flavor\Summary.html:196)
- “The 2026 summaries give numerical evaluations of meson rate combinations.” (Flavor\Patterns.html:108)

**F1.3. The electric-strength comparison near 1/137.** No data set and no digits are given: the page gives the comparison only as near one over 137, which is not a value at any stated precision.

- “Hall voltage plateaus at measured current A dimensionless electric-strength comparison near \(1/137\), evaluated, IMPORT under CU-P13.” (Charge-Coupling\Patterns.html:113)

### 8.2 A value, state or anchor that two files give differently

**F2.1. s_Q: fixed by the standing-wave axiom (library) or by Millikan's readings (site).** The value is the same (ħ = h/2π); the anchor differs. The library files are of 2 December and follow the author's word of that day (msg_1090, “merge”, to “one unit, by the axiom”, as AN-1 quotes it); the site pages are of 28 to 30 November.

- “**One unit, s = ħ, by the standing-wave axiom:**” (ANCHORS_v0.2.md:85)
- “"ħ fixes, by the axiom; Millikan's two routes test it"” (ANCHORS_v0.2.md:85)
- “s_Q = s_* = s = ħ by the standing-wave axiom (GEO-X-6; X-h)” (OBJECT_GEOMETRY_v0.1.md:481)
- “FIXED: s_q = s = ħ (one unit, by the axiom; AXIOM; AN-1; GRN-5)” (OBJECT_GRANULARITY_v0.1.md:309)
- “By Millikan's oil-drop charge step together with κ_Q: s_Q = Δ / κ_Q. It comes out at h/2π.” (Electric-Charge\Summary.html:193)
- “The historical readings fix three: two constants of the electric space, \(\kappa_Q\) and \(s_Q\), and \(G\)” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)

**F2.2. s_S: fixed by the standing-wave axiom (library) or not yet fixed (site).** The spin page lists s_S as “Not yet fixed” and the Fundamental Units page lists it among the 24 constants not forced; the library holds it FIXED as the one unit (AN-1).

- “s_* = ħ: its value, at every digit and with its label, is held by anchor AN-1” (OBJECT_GEOMETRY_v0.1.md:502)
- “FIXED: one unit, s = s* = ħ, by the axiom (AXIOM; AN-1; GRN-5)” (OBJECT_GRANULARITY_v0.1.md:442)
- “The received value s_S = ħ is IMPORT, its physical identification UNTRACED; it is not an observation, and no theorem uses it.” (Spin-from-Internal-Geometry\Summary.html:221)
- “The eligible primary anchor set for \((I,\Omega,s_*)\) is empty.” (Spin-from-Internal-Geometry\Patterns.html:114)
- “the beat between degrees three and one; the angular impulse of a complete flip of a one-action doublet” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)

**F2.3. G: no value and NOT FIXED on file (library), FIXED by Cavendish (site, axioms page), CODATA 2022's value (Document 6).** A value of G is on file in Document 6's reference file and nowhere else read (CODATA 2022, with its printed uncertainty and the author's decision). The anchors file names a different observation (Cavendish 1798) and writes no value; the Geometry's table says NOT FIXED on file; the site and the axioms page say fixed by Cavendish, with no value. Two anchors for one constant: Cavendish 1798 and CODATA 2022's adjustment of 16 laboratory values.

- “no value of G is written in OBS or ANCHORS” (OBJECT_GEOMETRY_v0.1.md:626)
- “Cavendish 1798 torsion readings: a calibrated torsion contrast, G = κ_tor Δθ/ΔS, through the reductions L7 and L8 (IMPORT)” (ANCHORS_v0.2.md:88)
- “Fixed by torsion-balance readings (Cavendish 1798).” (AXIOMS_GR_v0.4.html:97)
- “By Cavendish's 1798 torsion balance, on file in the closing document: G = K_tor(θ_2 − θ_1) / (S_2 − S_1).” (Gravitational-Coupling\Summary.html:204)
- “The frozen package gives no Cavendish deflection series, full source geometry and stiffness calibration on which to evaluate the inverse.” (Gravitational-Coupling\Patterns.html:116)
- “"6.674 30 x 10-11 m3 kg-1 s-2" \| "0.000 15 x 10-11 m3 kg-1 s-2" \| m³ kg⁻¹ s⁻² \| OBSERVED: laboratory readings (section 3.2), joined by CODATA's adjustment” (doc6\reference\CONSTANTS.md:174)
- “The decision (the author, 3 December 2026, msg_1225: "yes"): G is carried exactly as CODATA 2022 prints it” (doc6\reference\CONSTANTS.md:184)
- “This step is not yet understood. Until it is, N1 holds for G only as "G is the laboratory's reading".” (doc6\reference\CONSTANTS.md:136)

**F2.4. C: the same value everywhere; its label and, for the inertia space, its state differ.** The label of C's number is IMPORT and “named from memory, sources not read in” in the anchors file (2 December), DEFINITION with the BIPM pages read in Document 6's reference file (3 December). The inertia page and the Fundamental Units page list a C of the inertia space as not yet fixed; the anchors file holds C fixed (the author's anchor).

- “In m/s, 299 792 458, SI's defining value (I2, IMPORT)” (ANCHORS_v0.2.md:86)
- “The number: OBSERVED, named from memory, sources not read in (gap D-5;” (ANCHORS_v0.2.md:86)
- “\| C \| "299 792 458 m s-1" \| "(exact)" \| m s⁻¹ \| DEFINITION: the metre” (doc6\reference\CONSTANTS.md:170)
- “C = 299 792 458 m/s, exact (the SI's defining value).” (AXIOMS_GR_v0.4.html:96)
- “c=299792458\ {\rm m\,s^{-1}}.” (Minimum-Collapse-Step.html:86)
- “C the clock-comparison speed: it sets how much slower the centre's clock runs at a given speed Not yet fixed” (Inertia\Summary.html:206)
- “Identifying C with the measured speed of light rests on RP premise 2 IMPORT.” (Inertia\Summary.html:206)
- “Even \(C\) is on the list: the observations on file do not force its value.” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)

**F2.5. κ_Q: fixed (AN-7, the Geometry's Q-d) and listed among the constants not yet fixed (AN-11).** Inside one file (ANCHORS_v0.2.md) AN-7 and AN-11 disagree on κ_Q. The Fundamental Units page places κ_Q among the three fixed, outside the 24.

- “The 1916 reading fixes κ_Q, through L5.” (ANCHORS_v0.2.md:91)
- “FIXED, through IMPORT reductions” (OBJECT_GEOMETRY_v0.1.md:480)
- “the 24 of the Pilot and the rest of the 27 (κ_Q, λ_G and the Forms' constants among them)” (ANCHORS_v0.2.md:95)
- “the 24 of the Pilot and the rest of the 27, κ_Q and λ_G among them.” (OBSERVATIONS_v0.1.md:121)

**F2.6. I (the spin storage coefficient): NOT FIXED (library) or a convention (site).** 

- “\| S-b \| I, energy·time² (number) \| NOT FIXED \|” (OBJECT_GEOMETRY_v0.1.md:501)
- “\| K-S.9 \| I_s (number) \| NOT FIXED \|” (OBJECT_GRANULARITY_v0.1.md:335)
- “Declaring that unit fixes it, so it is a convention and not a physical stop, and it is not a constant of the Lean register.” (Spin-from-Internal-Geometry\Summary.html:222)

**F2.7. Which Millikan route fixes: settled (AN-1, 2 December) or still the author's call (OBSERVATIONS, 1 December).** OBSERVATIONS_v0.1.md predates ANCHORS_v0.2.md and was not updated; the later file leads.

- “v0.1's open choice, "Fixing on one and testing on the other is open as a named pair, and which fixes is the author's call", is settled by his words (msg_1089, msg_1090)” (ANCHORS_v0.2.md:67)
- “Which route fixes and which tests is the author's call” (OBSERVATIONS_v0.1.md:34)
- “ANCHORS calls the pair open; which one fixes is still the author's call.” (OBSERVATIONS_v0.1.md:294)

**F2.8. AN-5 in two forms: each body at a finite distance (anchors file) and N bodies at infinite distance (axioms page).** The specification already notes that the published axioms page is ahead of the v0.6 files on AN-5's general form; the anchors file v0.2 still carries the older form.

- “**Each body's L = 2G𝓜/C²** \| Newton's law far from the body (L1): orbits far away.” (ANCHORS_v0.2.md:89)
- “Fixed by Newton's law at infinite distance (A4): orbits, in the limit of infinite distance, give G𝓜, with 𝓜 the total amount of energy of the N bodies.” (AXIOMS_GR_v0.4.html:98)
- “So, until 6.5 is derived, an orbit of finite size fixes G𝓜 only through that pending relation.” (doc6\reference\CONSTANTS.md:156)

**F2.9. The readings behind AN-1, AN-4 and AN-7: absent (site pages of 28 to 30 November) or on disk (OBSERVATIONS, 1 December).** Not a value: what is on file for the anchoring readings. The pages describe their own frozen packages.

- “Millikan 1913’s individual transits, mobility and plate calibrations, uncertainties and selection are absent.” (Electric-Charge\Patterns.html:109)
- “Millikan 1916’s paired voltages and frequencies, contact-potential correction, calibrations and covariance are absent.” (Electric-Charge\Patterns.html:109)
- “The frozen package gives no Cavendish deflection series, full source geometry and stiffness calibration on which to evaluate the inverse.” (Gravitational-Coupling\Patterns.html:116)
- “Table XX holds all 58 drops.” (OBSERVATIONS_v0.1.md:89)
- “Raw readings: sodium Table I (six line groups, volts and electrometer deflections in mm).” (OBSERVATIONS_v0.1.md:31)
- “Twenty-nine results; the printed mean density of the Earth is 5.48 times that of water (p. 521).” (OBSERVATIONS_v0.1.md:55)

**F2.10. The units of length and time: NOT FIXED, waiting on one registered internal vibration (library), or the SI second and metre (Document 6).** 

- “AN-3, "one registered vibration": NOT YET REGISTERED (OBS AN-3); with AN-1 and AN-2 it fixes every unit (`three_fundamental`). The SI metre through C (its value is held by AN-2, `ANCHORS_v0.2.md`) is a defining value (IMPORT)” (OBJECT_GEOMETRY_v0.1.md:439)
- “\| 1-f \| time unit (convention or number) \| NOT FIXED \|” (OBJECT_GEOMETRY_v0.1.md:459)
- “"the unperturbed ground state hyperfine transition frequency of the caesium 133 atom ΔνCs is 9 192 631 770 Hz,"” (doc6\reference\CONSTANTS.md:172)
- “Here the vibration is the particle's own.” (The-Fundamental-Units-of-Distance-and-Velocity.html:60)

### 8.3 A constant that a document uses and no table lists

**F3.1. Δν_Cs, the caesium frequency that fixes the second in Document 6.** No Layer 3 row and no anchor (AN-1 to AN-11) holds it; the Geometry's row 1-f holds the time unit NOT FIXED.

- “\| Δν_Cs (unit of time) \|” (doc6\reference\CONSTANTS.md:172)
- “C = N_C m s⁻¹,       so   1 m = (N_C)⁻¹ · C · 1 s = (N_Cs / N_C) · C / Δν_Cs.” (doc6\reference\CONSTANTS.md:100)

**F3.2. C as a constant of the inertia space.** The Geometry's inertia table (rows I-a to I-h) has no row for C; C is held by AN-2 (the Geometry's pointer row 1-d).

- “An external baseline, speed and clock ratio give C = V / √(1 − (dτ/dt)^2). A reading at rest gives no value.” (Inertia\Summary.html:206)
- “Inertia \(a_I,\ v_I,\ \kappa_I,\ C\)” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)
- “E₀/c² at rest (IIG line 326; `rest_derivative`); not a new constant” (OBJECT_GEOMETRY_v0.1.md:566)

**F3.3. Ω_F, the four gaps and the eight mode numbers of the flavour space.** No Layer 3 row of the flavour space holds them.

- “Beside the three constants, the common spacing Ω_F on the four beats, the four gaps and the eight mode numbers are proved not yet fixed as well.” (Flavor\Summary.html:200)

**F3.4. α, the electric strength (AN-6).** No Layer 3 row holds α as a constant; the Geometry's row M3-g names AN-6 only as data for the odds' factor of the electric force.

- “α in K = αħC/d, with F = αħC n_A n_B/d²” (ANCHORS_v0.2.md:90)
- “For the other forces (GEO-X-19): electric, AN-6, to register” (OBJECT_GEOMETRY_v0.1.md:441)

**F3.5. The range of the between-particle overlap (candidate anchor CA-1).** No Layer 3 row holds the range.

- “"the range is fixed at UNI-44" (UNI-38)” (OBSERVATIONS_v0.1.md:132)

### 8.4 A constant with fewer than about ten significant digits whose uncertainty no file states

**F4.1. Millikan 1916's slopes, through which κ_Q is fixed.** Item 11 of the physics working notes: an anchor that cannot give about ten significant digits needs an explicit decision on its uncertainty. None is on file. No value of κ_Q itself is on file.

- “The source gives four digits and prints no uncertainty for the slopes ("perhaps as much as 1 per cent" for lithium).” (OBJECT_GEOMETRY_v0.1.md:480)
- “An explicit decision on this uncertainty (RL-148, RL-151) is not on file.” (OBJECT_GEOMETRY_v0.1.md:480)

**F4.2. The volt conversion with 3 × 10¹⁰ inside κ_Q's reduction.** One significant digit, no uncertainty, carried into the reduction that fixes κ_Q. Item 11 of the physics working notes: a rounded number carried into a calculation is an error to report. Whether it is C is QS-14.

- “a volt conversion with 3 × 10¹⁰ (L8; QS-14)” (OBJECT_GEOMETRY_v0.1.md:480)
- “the volt conversion with 3 × 10¹⁰ (L8; whether that is C is QS-14)” (OBSERVATIONS_v0.1.md:33)
- “Not yet understood: whether the 3 × 10¹⁰ cm/s inside the volt conversion is C (QS-14).” (ANCHORS_v0.2.md:86)

**F4.3. Millikan 1913's values read from the graph, in the test of the unit.** No uncertainty stated for either.

- “e^(2/3) = 61.13 × 10⁻⁸ and b = 0.0006254 from the graph (four digits)” (OBJECT_GEOMETRY_v0.1.md:481)

**F4.4. The published-charge route for s_Q.** A test value of nine significant digits, not the anchor.

- “no uncertainty for the published-charge route is given in the source quoted” (ANCHORS_v0.2.md:85)

**F4.5. Millikan 1916's printed h values.** No uncertainty printed for sodium; for lithium only Millikan's “perhaps as much as 1 per cent”. Test values, not the anchor.

- “Millikan 1916's printed h values, 6.569 × 10⁻²⁷ erg s (sodium) and 6.584 × 10⁻²⁷ erg s (lithium), four digits, are printed values, not the routes” (ANCHORS_v0.2.md:85)
- “inside the "perhaps as much as 1 per cent" Millikan gives for lithium” (OBSERVATIONS_v0.1.md:34)

**F4.6. g = 9.796 m/s² and g/C² = 1.09 × 10⁻¹⁶ per metre in the test of the one-body clock.** g has no stated uncertainty; g/C² is a computed value shown at three digits. Section 5 evaluates g/C² from the file's own inputs without rounding, and finds that one of the three distances the file states does not come out of the file's own numbers (Pound and Rebka's).

- “against g/C² = 1.09 × 10⁻¹⁶ per metre with g = 9.796 m/s² (the sources give two to four digits)” (OBJECT_GEOMETRY_v0.1.md:463)
- “Then g/C² = 1.09 × 10⁻¹⁶ per metre, and the three readings lie within 0.2, 0.3 and 0.5 of their standard errors of it.” (OBSERVATIONS_v0.1.md:74)

**F4.7. The flavour bound on v_F/L_F from the four meson windows.** No uncertainty is stated for 508.7. The exact form is 5087/(960π) ns⁻¹; section 5 evaluates it.

- “v_F / L_F ≤ 508.7 / (96π) ≈ 1.687 ns^−1” (Flavor\Summary.html:196)

**F4.8. The electric-strength comparison (as F1.3).** 

- “near \(1/137\)” (Charge-Coupling\Patterns.html:113)

**F4.9. Cavendish's printed mean density 5.48, the reading behind AN-4.** No uncertainty is printed for 5.48; Poynting's corrected value carries one. A reading, not a constant of the objects.

- “the printed mean density of the Earth 5.48 and Poynting 1894's correction 5.448 ± 0.033 (water = 1; OBS AN-4)” (OBJECT_GEOMETRY_v0.1.md:626)

**F4.10. SURF's predicted redshifts, shown at three digits.** Computed predictions, not constants; their values beyond the digits shown are not in the files read.

- “"at L/R = 0.3445 the surface redshift is 20.8% for n = 0 and 23.5% for n = 1" (the source gives these digits)” (OBJECT_GEOMETRY_v0.1.md:462)

### 8.5 Also found

**F5.1. Items held, and added into the totals, in two files.** Also: Granularity holds six ratios of the Geometry's NOT FIXED constants as rows of its own (K-Q.8 ω₁ = πv_q/L_q, K-C.7 ν_C, K-F.7 v_F/L_F, K-I.6 ν_I, K-G.6 v_G/a_G, K-E.5 c_E/R_E). Adding the three files' NOT FIXED totals takes each of these twice. Known state (THEORY_COMMON section 2): “the same item is held by two files at 24 places”; these are the ones met in the Layer 3 tables.

- “\| S-a \| Ω, angular distance/time (number) \| NOT FIXED \|” (OBJECT_GEOMETRY_v0.1.md:500)
- “\| K-S.8 \| Ω (number) \| NOT FIXED \|” (OBJECT_GRANULARITY_v0.1.md:334)
- “\| G-d \| λ_G, time² (number) \| NOT FIXED \|” (OBJECT_GEOMETRY_v0.1.md:581)
- “\| K-G.5 \| λ_G (number) \| NOT FIXED \|” (OBJECT_GRANULARITY_v0.1.md:410)
- “λ_G (F_G = 1 + λ_G eᵀ𝒯e) is the Geometry's constant, counted in its file” (OBJECT_COLLAPSE_v0.1.md:433)
- “\| K-1.7 \| the tick's size (number) \| NOT FIXED \|” (OBJECT_GRANULARITY_v0.1.md:292)
- “Home of the tick: TM-5, the Collapse file” (OBJECT_GRANULARITY_v0.1.md:292)
- “\| TM-5 \| The collapse tick τ (number) \| NOT FIXED \|” (OBJECT_COLLAPSE_v0.1.md:331)
- “\| K-M3.3 \| A3, the old/new pairing and its phase law (function) \| NOT FIXED (UNTRACED) \|” (OBJECT_GRANULARITY_v0.1.md:266)
- “\| X-20 \| The physical pairing of the old and new wave (function) \| NOT FIXED \|” (OBJECT_COLLAPSE_v0.1.md:487)
- “Shared with Granularity.” (OBJECT_GEOMETRY_v0.1.md:624)
- “\| K-X.2 \| one unit s for every space, or one per space (choice) \| FIXED” (OBJECT_GRANULARITY_v0.1.md:442)
- “the Geometry and Collapse files point here” (OBJECT_GRANULARITY_v0.1.md:453)
- “\| F-5 \| The spectral cutoff ω_max of an admitted flavour class (number) \| NOT FIXED \|” (OBJECT_COLLAPSE_v0.1.md:407)
- “\| I-6 \| The spectral cutoff of an admitted inertia class (number) \| NOT FIXED \|” (OBJECT_COLLAPSE_v0.1.md:425)
- “One item is counted in two rows: AN-3 (M3-e and X-k).” (OBJECT_GEOMETRY_v0.1.md:636)
- “\| K-1.5 \| η and E in the pure-time bound (numbers) \| NOT FIXED \| as K-M3.5, K-M3.6 \|” (OBJECT_GRANULARITY_v0.1.md:290)

**F5.2. Fixed values whose anchor the anchors file does not hold.** 

- “mean 2.1969803(22) μs (MuLan, an evaluated value, IMPORT)” (OBJECT_COLLAPSE_v0.1.md:336)
- “NIST, CODATA "Newtonian constant of gravitation", "Source: 2022 CODATA"” (doc6\reference\CONSTANTS.md:174)
- “DEFINITION: the second” (doc6\reference\CONSTANTS.md:172)

**F5.3. The one unit stands FIXED in eight rows of two files; its number is AN-1's.** Each row fixes the unit of its own space; the totals of FIXED rows include all eight.

- “DEFINED (one unit; AXIOM; AN-1), counted FIXED” (OBJECT_GEOMETRY_v0.1.md:624)
- “FIXED: s_q = s = ħ” (OBJECT_GRANULARITY_v0.1.md:309)
- “FIXED: s = ħ (one unit, by the axiom, K-X.2)” (OBJECT_GRANULARITY_v0.1.md:355)
- “FIXED: s = ħ (one unit, by the axiom, K-X.2)” (OBJECT_GRANULARITY_v0.1.md:372)
- “FIXED: s = ħ (one unit, by the axiom, K-X.2)” (OBJECT_GRANULARITY_v0.1.md:391)
- “FIXED: s = ħ (one unit, by the axiom, K-X.2)” (OBJECT_GRANULARITY_v0.1.md:408)
- “FIXED: s = ħ (one unit, by the axiom, K-X.2)” (OBJECT_GRANULARITY_v0.1.md:426)
- “FIXED: one unit, s = s* = ħ, by the axiom” (OBJECT_GRANULARITY_v0.1.md:442)

**F5.4. Symbols with more than one meaning across these files.** C: the unit of every speed (AN-2); the inertia page's clock-comparison speed; the C in g's formula on the charge-coupling page, where the Geometry's row E-d writes C_rs; a vector in the Collapse's row S-5. L8, a label of an imported law: the volt conversion inside κ_Q's reduction (the Geometry's row Q-d; the observations file's line 33) and the shell step inside G's reduction (AN-4; the observations file's line 74). η: the charge-coupling dial (E-e) and the separation margin (K-M3.5). c: C, and MIN-1's c. g: the charge-coupling energy per charge squared (E-d), the local acceleration (1-j) and the sign of a 2π turn (S-i).

- “g = −F_z(0) / (q q_s λ C η)” (Charge-Coupling\Summary.html:202)
- “g = −F_z(0)/(q_Qq_sλC_rsη)” (OBJECT_GEOMETRY_v0.1.md:600)
- “S*/Q = C/Q − n*/2 with C = Q(√3/4, 0, 3/4)” (OBJECT_COLLAPSE_v0.1.md:371)
- “(This \(\eta\) is a charge-coupling constant, not the overlap limit of the minimum step.)” (The-Fundamental-Units-of-Distance-and-Velocity.html:64)
- “what fixes MIN-1's c against C beyond RP premise 2” (OBJECT_GRANULARITY_v0.1.md:267)
- “the volt conversion with 3 × 10¹⁰ (L8; whether that is C is QS-14)” (OBSERVATIONS_v0.1.md:33)
- “The reduction also holds the shell step (L8).” (ANCHORS_v0.2.md:88)
- “L1 with the shell step L8, IMPORT” (OBSERVATIONS_v0.1.md:74)

## 9. For the author

1. **G.** Two files give G two different anchors. The anchors file of 2 December (AN-4) names Cavendish's torsion readings of 1798 as the observation that fixes G and writes no value, and the Geometry's table says G is NOT FIXED on file; Document 6's reference file of 3 December carries CODATA 2022's value, “6.674 30(15) x 10-11 m3 kg-1 s-2”, which you approved for Document 6 on 3 December. Which observation should the anchors file name as the one that fixes G: Cavendish's 1798 readings, CODATA 2022's adjusted value of 16 laboratory readings, or one of them to fix G and the other to test it?
2. **The units of length and time.** The anchors file keeps the unit of length open until one internal vibration is registered (AN-3, “NOT YET REGISTERED”; your question 10 is still open there), and the Geometry's table keeps the unit of time open with it. Document 6's reference file uses the SI second, fixed by the caesium-133 frequency 9 192 631 770 Hz, and the SI metre, fixed through C. Should the anchors file list the SI second and metre as imported definitions of units beside AN-3 until an internal vibration is registered, or keep both units open, as AN-3 and the Geometry's rows say now?
3. **The uncertainty of κ_Q.** κ_Q is fixed through Millikan's 1916 stopping-potential slopes, printed at four digits with no uncertainty (only “perhaps as much as 1 per cent” for lithium), and no decision on their uncertainty is on file, which item 11 of the physics working notes asks for. Should κ_Q's anchor carry Millikan's “perhaps as much as 1 per cent” as its uncertainty, or carry the slopes with no uncertainty, marked as undecided, until a reading with a stated uncertainty is on file?

## 10. For the controlling session

- F2.5: AN-11 lists κ_Q among the constants not yet fixed while AN-7 and the Geometry's row Q-d hold it FIXED; the next version of the anchors file would settle which line stands.
- F2.7 and the digit check of `OBSERVATIONS_v0.1.md` line 74: the observations file predates the anchors file of 2 December and was not updated; its line 74 states distances that its own numbers do not give.
- F2.1, F2.2, F2.4, F2.6: the site's constant tables (28 to 30 November) are behind the library on s_Q, s_S, C of the inertia space and I; they are the pages to rebuild from the library, not sources for it.
- F2.3: the axioms page and the site say G is fixed by Cavendish's readings; the only value on file is Document 6's CODATA value (question 1).
- F5.1: items held, and added into the totals, in two object files (Ω, I, λ_G, the tick, the old/new pairing, the one unit, the per-class cutoffs) and the six ratios Granularity holds as its own rows: for the fix round of the object files. A total of constants for the index should not add the three files' totals without removing these.
- This candidate rests on `ANCHORS_v0.2.md`, whose header links the v0.5 core, and on `OBSERVATIONS_v0.1.md`, whose header links v0.4; the v0.6 axiom files were not read for this task, so whether they change an anchor is not checked here.

