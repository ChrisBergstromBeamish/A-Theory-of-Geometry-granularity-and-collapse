STATE (Monday 7 December 2026, started 04:57 PST, written 05:12 to 05:16 PST, by `date`; `check_words.py`: 0 in our own sentences): DONE. THEORY_COMMON read (and its read-first list: PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS.md, the Words of COMMON_RULES, the article template); GR_PROMPT.md read (A3.2 is the conversion used to judge every item); PHYSICS_RULES items 7 to 14 read. 46 items classified: (i) CONVERTED 20, (ii) INVARIANT 10, (iii) NOT CONVERTED 4, (iv) UNCLEAR 12. Nothing derived; no file changed but this one and the scripts in `reviews\FRAME-AUDIT_work\`. No sub-agent, no Codex, no Lean. Next: the controlling session's reading; the holders named in section 3 take the corrections.

# FRAME-AUDIT: quantities and observations used across frames without being converted into the reader's frame

The author (7 December 2026, msg_1499): "Basically, everything needs to be frame of reference dependent and converted into the frame of reference that the observer exists in. Let's also look for other observations that aren't being converted. I can't think of any other observations, but we just found two that we weren't converting before which means we should check to see if there are others that we're missing. As a note, remember how eintein forgot to adjust M. So, it's an easy mistake to make." (HINT)

The author (6 December 2026, msg_1485): "All values must be in units of the frame of reference that they're measured in. Reletivity taught us this, and we can't stop applying the logic when we're no longer talking about relativity." (HINT)

The author (6 December 2026, msg_1473): "What I mean is that relativity also effects ε the same way it effects clock, mass and scale." (HINT)

## 0. The finding in brief

1. **One kind of unconverted observation remains, and it is the largest: a laboratory reading of a transition used as that transition's own value at another place.** The derivation on file, `docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md` (checked), shows that A3 with the standing-wave axiom does not give ONE-RATE, "that the same registered vibration reads the same size and period on every observer's own instruments" (line 13; general counterexample, line 28), which is general relativity's GR3, "every clock at one place runs at one rate, whatever it is made of" (line 13). Without ONE-RATE, a reading of make v carried from the laboratory to a place O takes the extra factor **d_O = exp(−∫_A^O (w_v − w_inst)·dr/C²)** (line 30, item 6). Three groups of files carry the laboratory value to another place with neither the factor nor the premise named: the cosmology SPECs (identified lines at distant sources; one of them labels the step a DEFINITION), the SURF test in the anchors (the only observation named to fix the power n alone), and the surface redshifts of the Sun and Sirius B in `gr-doc12-real-systems`. This is the M-kind slip at the level of makes: a value read in one frame's units placed in another's without its conversion. Items N1 to N3.
2. **One derived quantity is held in four different frames by four files: E_cap.** A's units (the Granularity and Collapse rows), each observer O's own class (the Granularity SPEC), the sender's own energy at sending (EDGE-CLOCK) and "the same number in every observer's own units" (a published docstring). The least step's floor, the tick, the registration edge and the loop κ ≤ ln(n_max·ω_max·T_H) all rest on it. Item U1.
3. **The two found before are converted where they are derived, with residues.** ε: converted (the conversion law, DERIVE-EPSILON-FLOOR 7.4); its sameness in every observer's own units is ONE-RATE for the make of the smallest transition (U5, on file in `gr-doc11-beyond` SPEC:50). The least step and tick (registry 2.2, the frame that moves with the particle): converted in the registry, DERIVE-FOUR-DISTANCE and DERIVE-TICK-LENGTH; three SPECs and one row of `LEDGER_GRANULARITY.md` still write the floor with each observer O's own cap and on O's own clock (N4).
4. **Einstein's M**, the model case: converted, DERIVE-CLOCK-EXIST 4.4 (reading B), and its Lean form frozen (`clock_class_needs_continuous_density`: C²Δ_h f = 4πGρ·f, the density read at each place times its clock rate).
5. **G** is the laboratory's reading; whether it is the G of the general statements in A's units is not yet understood, and the files say so (U4). **The size (registry 3.3)** and **the Forms' constants (registry 3.5)** do not say on whose instruments they are read; their sameness at every place is ONE-RATE (U2, U3).

## 1. Scope, method, how much was read

- **Scope, as the brief names it:** every current derivation `TR\docs\*\derive\*.md` (69 files; the `.before_fix` copies left out), every current `SPEC.md`, every page `docs\<id>\<id>.html` (text only, for the scan), the two current sources files `docs\attr-exclusion\sources\SOURCE-EXCHANGE-SIGN.md` and `docs\object-collapse\sources\SOURCE-ROLLS-OCCUR.md`, `library\ANCHORS_candidate2.md`, the three current object tables `library\LEDGER_{GEOMETRY,GRANULARITY,COLLAPSE}.md`, the registry `THINGS_THAT_JUST_ARE.md` (read only), and the 442 frozen statements of `plan\FROZEN.json` (as text). Beyond the scope, only at lines that a file in scope cites: `GR\doc6\reference\CONSTANTS.md` section 3.2 (cited by the anchors for G) and the author's messages msg_1473, msg_1485, msg_1486, msg_1495 to msg_1499 in `GR\chris_words\`.
- **The scripts** (`reviews\FRAME-AUDIT_work\`): `scan.py` reads the 247 files of the scope and keeps every line that names an observed value (a named experiment, a table, a unit of energy) or a quantity that carries energy, time or length beside words that place it with an observer ("every observer", "one number", "in A's units", ...); it marks whether a conversion word (A3.2, f ·, γ, own clock, own units, platform) stands on the line. Output: `scan_hits.json` (3 718 lines; 2 786 with no conversion word on the line), `scan_summary.tsv`; `group.py` groups them by term. `anchors_rows.py` lists the anchors' section 3 rows (`anchors_rows.txt`, 176 rows). `frozen_scan.py` lists the frozen statements that bind a named real constant (`frozen_consts.tsv`: 102 of 442). The scan finds candidates; every item below was read at its line.
- **Read whole:** THEORY_COMMON and its read-first list; GR_PROMPT; PHYSICS_RULES; the registry; ANCHORS_candidate2 lines 1 to 210 and the 176 section-3 rows by script. **Read at the lines cited:** everything else. The pages were scanned, not read; no page claim produced an item that its SPEC or derivation does not already carry.

## 2. The two found before, and the model case: where they stand

| Item | Where it is converted | What still stands unconverted |
|---|---|---|
| Einstein's M (the amount placed in A's units without A3.2) | `docs\gr-field-equations\derive\DERIVE-CLOCK-EXIST.md`:82 to 88 (reading B: the density each observer reads at its place, converted by A3.2 there); :141 to 145 (the comparison side: E1, E3); frozen `clock_class_needs_continuous_density` | nothing found |
| ε, the registration floor (msg_1473) | `docs\object-granularity\derive\DERIVE-EPSILON-FLOOR.md`:207 to 209 (7.4, the conversion law: every reader converts O's floor as it converts O's clocks and rest amounts); :77 names ONE-RATE as premise P12; `docs\object-granularity\derive\DERIVE-FOUR-DISTANCE.md`:312; `docs\cosmo-closure\derive\EDGE_CLOCK.md`:51 to 52 (ε_P in P's own units) | the statement that ε is one number in every observer's own units (D8) is a definition only for the make that fixes the own unit of energy, ONE-RATE otherwise (`docs\gr-doc11-beyond\SPEC.md`:50, "not checked"); `docs\object-granularity\SPEC.md`:89 carries D8 without it: item U5 |
| The least step and the tick (registry 2.2's frame, msg_1485) | the registry, entry 2.2 (line 50: "x and t are measured in the frame that moves with the particle, in that frame's own units"); DERIVE-FOUR-DISTANCE:304; `docs\objects-framework\derive\DERIVE-TICK-LENGTH.md`:197 (each member's cap converted by its clock rate φ_l) and :371 (the member-by-member reading, msg_1498) | the floor's energy is still each observer O's own cap, on O's own clock, in three SPECs and one row of `LEDGER_GRANULARITY.md`: item N4 |

## 3. NOT CONVERTED (iii) and UNCLEAR (iv), ranked by what rests on them

Every row: where (file:line, paths under TR unless they begin GR or with a drive letter), what is read in which frame, what it should be converted with, what changes downstream, the premise of general relativity or of the standard picture the unconverted use assumes, and the observation that could decide.

### Rank 1 · N1 (iii) · Laboratory energies of identified lines used as the lines' own energies at distant sources (the cosmology)

- **Where:** `docs\cosmo-registered-edge\SPEC.md`:87 (P16, "detectors of one make give the same own reading at every place", labelled DEFINITION (SA-4, D3)) and :154 ("each line's own energy the laboratory reading of the same transition: SA-4, D3"); `docs\cosmo-earliest-registered\SPEC.md`:84 (CO-17: an H₂O line at 75.8948 GHz against a rest frequency of 556.9359877 GHz, z = 6.3383; ER3.2, "the start for that line's own energy lies deeper than its source along that path (D8, by substitution)") and :178; `docs\cosmo-shift\SPEC.md`:92 (CO-17: T(z) = (2.725 ± 0.002)(1 + z)^(1−β) K from CO and H₂O excitation at the absorbers). ONE-RATE, GR3 or the factor d appears in none of `cosmo-shift`, `cosmo-earliest-registered`, `cosmo-registered-edge`, `cosmology-list`, `cosmo-unregistered-amounts` SPECs or the three `cosmo-closure` derivations (searched: `ONE-RATE`, `GR3`, "whatever it is made of", "every clock at one place").
- **What is read where:** the rest frequency is a laboratory reading on the Earth, in the laboratory's own units (fixed by the caesium make, `library\ANCHORS_candidate2.md`:116 to 121); it is placed as the line's own frequency at a source at the other end of a path with a large integral of f · dr.
- **Should be converted with:** DERIVE-UNITS-A2's factor for the energy and period channels of a pure mode with whole action, d_O = exp(−∫_A^O (w_v − w_inst)·dr/C²) (`docs\units-distance-velocity\derive\DERIVE-UNITS-A2.md`:30, item 6), the line's make v against the make that fixes the own units; or ONE-RATE written as a hypothesis with its label (PREMISE, UNTRACED; not given by A3: :28, item 4), as DERIVE-EPSILON-FLOOR does at its P12 (:77). The label DEFINITION at P16 holds only for the make that fixes the own units: `docs\gr-doc11-beyond\SPEC.md`:49 (F2, from CHECK-PUBLISHED-F1-F2: "P5 is a definition only for the make that fixes B's own units; for every other make it is ONE-RATE").
- **What changes downstream:** every redshift factor read from an identified line becomes the share times a ratio of d factors; ER3.2's depth of the deepest line's start; the T(z) test of CO-17; and the deciding observation named for the registration edge, "the largest redshift factor at which identified lines of different own energy are registered by one receiver" (cosmo-registered-edge SPEC:154; the same kind of reading is the deciding observation of DERIVE-CLOCK-EXIST §6, :145). Under D8 each line's edge is E₀/ε "in proportion to the line's own energy": the line's own energy at the source is the quantity that carries d.
- **Premise assumed:** GR3, laboratory values valid at every place (the local-position part of the equivalence principle). The burden is on GR3: DERIVE-UNITS-A2 shows A3 neither gives nor excludes it (:28; `step7_neither_gives_nor_excludes`, cited at gr-doc11-beyond SPEC:49).
- **Observation that could decide:** lines of two or more makes from one absorber or one source, their shift factors compared: one factor for all makes under ONE-RATE, factors that differ by d otherwise. None is on file (cosmo-registered-edge SPEC:119 names the comparison of detectors of one make; this one is of lines of different makes).

### Rank 2 · U1 (iv) · E_cap: four files, four frames

- **Where:** `library\ANCHORS_candidate2.md`:373 (K-M3.6, "E_D^cap, per observer class", data: "Identify the positive phase energy in A's units throughout I") and :642 (X-18, the Collapse's pointer); `docs\object-granularity\SPEC.md`:68 to 69 (3.5: "each observer's class with its own cap"; "every observer O with its own class (its energy cap E_cap,O ...), on O's own clock"); `docs\cosmo-closure\derive\EDGE_CLOCK.md`:50 to 51 (E_cap multiplies the share s = σ·c_P/φ_P, with σ "the quantum's entry in A's units at arrival per unit of its own energy at sending", so E_cap is the sender's own energy); `docs\gr-doc11-beyond\SPEC.md`:50 (the docstring of `registration_edge_of_every_observer`: ε and E_cap "the same number in every observer's own units (DEFINITION, SA-4 …)", ONE-RATE otherwise); frozen `clock_map` (`unify-gravity`) binds one real `Ecap` for every observer index i.
- **Should be converted with:** one statement of whose units E_cap is in, and A3.2 with the bridge (f, γ, Γ) wherever another frame reads it. With registry 2.2 in the particle's own frame, the cap that bounds a step is the packet's own energy bound; the cap in the edge D9 is the sender's own; the K-M3.6 data reads it in A's units. These are three different numbers for one packet wherever its clock rate in A's units is not 1.
- **What changes downstream:** the least step's floor (1 − η_max)sC/E_cap and the tick (1 − η_max)ħ/E_cap; the edge D9, E_cap·s ≤ ε; COLLAPSE-DOMAIN's loop κ ≤ ln(n_max·ω_max·T_H) (`docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md`:15, :149); JOIN-1's "E_cap/ε = E_cap·T/(κħ), a pure number the same for every reader" (DERIVE-EPSILON-FLOOR:15), which holds as written only when E_cap and ε are read in one frame by each reader.
- **Premise assumed:** one global value (Document 6's E3 on the comparison side: "a quantity is one number for every observer", quoted at DERIVE-CLOCK-EXIST:142).
- **Observation that could decide:** for the floor side, IX-1's E3, the smallest own energy registered by detectors of one make at different clock rates (cosmo-unregistered-amounts SPEC:165); for the cap itself, none is named on file.

### Rank 3 · U2 (iv) · The size: registry 3.3 and AN-3

- **Where:** the registry, entry 3.3 (line 63: "One registered vibration: the size, "what small is""); `library\ANCHORS_candidate2.md`:111 to 121 (AN-3, NOT YET REGISTERED) and :223 (M3-e: "Every length in metres rests on it").
- **What is not stated:** on whose instruments, at which place and in which motion the vibration is registered. DERIVE-UNITS-A2:13 reads it on each observer's own instruments; that it reads the same size and period for every observer is ONE-RATE (:13), not given by A3 (:28). The author's msg_1473 names "scale" among what relativity affects.
- **Should be converted with:** the entry and AN-3 to name the frame of the registration (own instruments, at the registering observer's place), and every use at another place to carry A3.2, the bridge's rulers and DERIVE-UNITS-A2's d (:30).
- **Downstream:** every length in metres (M3-e), the time unit (1-f), the internal sizes of every Form, and `three_fundamental` (registry line 67: 3.1 to 3.3 fix every unit) as read by any observer but the registering one.
- **Premise assumed:** GR3 (one size for a given vibration at every place). **Could decide:** clocks or vibrations of different makes compared at one place while that place's clock rate changes (`docs\pattern-gravitational-coupling\SPEC.md`:69, n5: "clocks of different kinds compared at one place"; none on file).

### Rank 4 · U3 (iv) · The Forms' constants not yet fixed (registry 3.5; AN-11)

- **Where:** the registry, entry 3.5 (line 65: "each is fixed by a named observation once it is read"); `library\ANCHORS_candidate2.md`:188 to 194 (the 24 of the Pilot: LQ, vQ, aC, νC, ..., lamG, ...).
- **What is not stated:** at which place and by which observer the named observation is to be read. "The Forms' constants the same in every observer's own units" is ONE-RATE (DERIVE-UNITS-A2:13), and it stops by mathematics on the K_G Form for a receiver with λ_G·D ≠ 0 between places of different projected tide (:31, item 7; with ν_G "the same number in the own units at the places compared (X-m, NOT FIXED)").
- **Downstream:** every particle's internal sizes and speeds read at a place other than the laboratory; the gravitational coupling's constants (aG, vG, κG, lamG).
- **Premise assumed:** GR3; for K_G also GR1 (λ_G = 0, AN-9, `library\ANCHORS_candidate2.md`:175). **Could decide:** as U2; for K_G, AN-9's differential release in a varying tide (:174).

### Rank 5 · U4 (iv) · G: the laboratory's reading, not A's

- **Where:** `library\ANCHORS_candidate2.md`:123 to 135 (AN-4, CODATA 2022, "the laboratory readings joined by CODATA's least-squares adjustment") and :356 (X-j: "Rests: every L = 2G𝓜/C²"); the cited `GR\doc6\reference\CONSTANTS.md`:136 ("The laboratory is an observer on a platform, not A. Its amounts are amounts as it reads them, m_lab; in A's units they are f_lab · m_lab ... This step is not yet understood. Until it is, N1 holds for G only as "G is the laboratory's reading".") and :198 (P7); `docs\gr-doc10-causal-boundary\SPEC.md`:191 ("how a laboratory reads G from its apparatus is not yet derived (NU-6)").
- **What is unclear:** whether G_lab, read on the laboratory's rulers, clocks and kilograms at its place, is the G of each observer's law (`law_from_point_amount`, GR_PROMPT §4) in A's units. The files say so themselves; this audit adds no new reading.
- **Downstream:** not L itself (orbits at infinite distance fix the product G𝓜 in A's units, CONSTANTS.md:134, so L = 2G𝓜/C² is converted: item C11); every clock rate or L computed from an amount given in kilograms (law (P) with ρ_read in kilograms per cubic metre; the K_G Form). For the Earth's arrangement alone the laboratory's clock factor is 1 − L_G, L_G = 6.969290134 × 10⁻¹⁰ (defining; `docs\attr-magnetism\derive\DERIVE-GYRO-TURN.md`:84, V12), against CODATA's relative standard uncertainty 2.2 × 10⁻⁵: no printed digit of G moves today; the identification is still a premise.
- **Premise assumed:** GR1, one universal G (AN-4's own flag, :133), with the laboratory's number used as A's (E1). **Could decide:** the step NU-6, derived; then G read by laboratories of one make at places of different clock rate, compared.

### Rank 6 · N2 (iii) · SURF: a surface line against its laboratory frequency

- **Where:** `library\ANCHORS_candidate2.md`:240 (row 1-i, n = 1: "The observation that would fix n alone: SURF, "at L/R = 0.3445 the surface redshift is 20.8% for n = 0 and 23.5% for n = 1""); :142 (AN-5's test: "SURF: a surface spectral line of a compact body with L/R measured without general relativity").
- **What is read where:** a surface redshift is the received frequency against the laboratory frequency of the same transition; it places the laboratory's own frequency at a surface of L/R = 0.3445.
- **Should be converted with:** d for the line's make between the laboratory and the surface (DERIVE-UNITS-A2:30), or ONE-RATE named as a hypothesis of the test.
- **Downstream:** row 1-i's only observation named to fix n alone fixes n only together with d; AN-5's test of L/R likewise.
- **Premise assumed:** GR3. **Could decide:** lines of two makes from the same surface, their redshifts compared.

### Rank 7 · N4 (iii) · The least step's cap after msg_1485 (residue of a found item)

- **Where:** `docs\object-granularity\SPEC.md`:63 ((1 − η_max)sc/cap) and :68 to 69 ("each observer's class with its own cap"; the tick "on O's own clock" with E_cap,O); `docs\object-granularity\derive\DERIVE-FOUR-DISTANCE.md`:181 (d₊ ≥ ħC/(κ_c·E_cap,O)); `library\LEDGER_GRANULARITY.md`:49 ("scoped to one observer's accessible class" in the same row as "registry 2.2's frame is the particle's own (msg_1485)"); `docs\collapse-minimum-step\SPEC.md`:35 ("on each observer's own instruments").
- **What is read where:** registry 2.2 (v0.10) puts the step in the frame that moves with the particle; these lines still bound it with an observer O's cap and read it on O's clock. For an O that moves against the particle or sits at another clock rate, an O-frame energy bounds a particle-frame step.
- **Should be converted with:** the packet's own energy bound in the floor; every other observer's reading of the step by A3.2, `moving_observer_reads` and the bridge (as DERIVE-TICK-LENGTH:197 does for the joint configuration).
- **Downstream:** the stated floors of the least step and the tick in three SPECs; the cards that carry them. **Premise assumed:** one global value, here one observer's cap for every packet. **Could decide:** DERIVE-TICK-LENGTH's QM-T observation (its [Fix C12]).

### Rank 8 · N3 (iii) · The Sun's and Sirius B's surface redshifts in Document 12

- **Where:** `docs\gr-doc12-real-systems\SPEC.md`:65 (V8: "638 ± 6 m s−1" from 97 weak Fe lines; "predicted 633.10 m/s; laboratory wavelengths move it +20 to +35 m/s"), :70 (V15: Sirius B, "80.65 ± 0.77 km s-1"), :199 ("the measured redshifts of the Sun (V8) and of Sirius B (V15) show such observers through the bridge").
- **What is read where:** the laboratory wavelengths of Fe and of hydrogen placed as the lines' own at the photosphere and at the white dwarf's surface.
- **Should be converted with:** d for each line's make (DERIVE-UNITS-A2:30), or ONE-RATE named beside V8 and V15.
- **Downstream:** the 638 against 633.10 m/s comparison; the use of V8 and V15 at :199 as showing clock rates below 1 (a shift can carry d as well as the clock factor). Nothing of Document 12's decided result (V11, V12) rests on V8 or V15. **Premise assumed:** GR3. **Could decide:** lines of different makes from one photosphere compared.

### Rank 9 · U5 (iv) · ε, one number in every observer's own units (residue of a found item)

- **Where:** `docs\object-granularity\SPEC.md`:89 ("ε ... one number in every observer's own units (OBSERVED, used as the anchor: Planck's constant)"); `docs\gr-doc11-beyond\SPEC.md`:50 (a definition only if the make of Granularity's smallest transition fixes the own unit of energy, "ONE-RATE otherwise; not checked").
- **Should be converted with:** ONE-RATE named beside D8 wherever D8 is a statement on values (DERIVE-EPSILON-FLOOR:77 and 7.4 already do; the SPEC does not).
- **Downstream:** `clock_map` (D8) and every edge built on one own floor. **Premise assumed:** GR3. **Could decide:** IX-1's E3.

### Rank 10 · U6 (iv) · The top frequency ω_max

- **Where:** `library\ANCHORS_candidate2.md`:505 (K-X.13, "a finite admitted census, or a top frequency ω_max", NOT FIXED); `docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md`:15 and :149 (E_cap ≤ n_max·ħω_max; κ ≤ ln(n_max·ω_max·T_H)).
- **What is unclear:** on whose clock ω_max is read. DERIVE-TICK reads π/ω_max on the packet's own clock; COLLAPSE-DOMAIN multiplies it by T_H, which EDGE_CLOCK:15 puts on each observer's own clock. The product is a pure number only if the two are read on one clock, or each is one own number at every place (ONE-RATE).
- **Downstream:** the value of κ, the size of the observable region. **Premise assumed:** one global value. **Could decide:** none named.

### Rank 11 · U7 (iv) · TM-10, the muon's rate, fixed with no place

- **Where:** `library\ANCHORS_candidate2.md`:541 (TM-10, λ_μ = 10¹³/21969803 s⁻¹, FIXED; "DY's numerical anchor"); `library\LEDGER_COLLAPSE.md`:88 ("the one single-sign own-clock anchor on file"); `docs\collapse-decay\SPEC.md`:80 (E2: "the own-clock survival can itself differ with the curvature at the parent's place; 3.6 does not assume it is the same everywhere").
- **What is unclear:** the frame is stated (the muon's own clock, stopped in the laboratory); the place is not. The anchor is a reading at the laboratory's place and curvature, and collapse-decay E2 says the own-clock rate can differ with the curvature.
- **Should be labelled:** "at the laboratory's place", and carried to another place only with E2's dependence. No file found that carries it to another place.
- **Premise assumed:** the equivalence principle's "the clock factor is the whole effect of height" (E2's own words). **Could decide:** E2's: matched parents on platforms at two heights, survival compared at equal own-clock age.

### Rank 12 · U8 (iv) · T_H's number

- **Where:** `docs\cosmo-closure\derive\PART_A_RECOVERY.md`:151 ("With T_H = 13.797 Gyr (Julian year), ħ/T_H = 1.5117401096 × 10⁻³³ eV"), :114; `docs\cosmo-closure\derive\PART_B_CLOSURE.md`:23 ("set illustratively to 13.797 Gyr").
- **What is unclear:** 13.797 Gyr is an age computed inside a model with one cosmic time shared by its comoving observers (IMPORT); no clock is named. EDGE_CLOCK:15 and :66 give T_H on each observer's own clock (on D8, msg_139, msg_317) and leave the choice of reading to M1 to M3 (:139 to :141). No current derivation rests on the number; DERIVE-TH-AND-SMALL:215 reads T_H off the edge.
- **Premise assumed:** one cosmic time for every comoving observer. **Could decide:** none needed now.

### Rank 13 · U9 (iv) · Solar-system values on the TDB scale

- **Where:** `docs\gr-doc12-real-systems\SPEC.md`:62 (V4: G𝓜_S "1.327 124 400 418 x 10^20 m3 s−2 [TDB]", uncertainty 1.0 × 10⁸); `docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`:186; `docs\gr-doc9-round-star\SPEC.md`:77 to 80, :194 (P19), :261 (NR-6: the repository's GM_SUN and X-PSI's value, time scale "printed nowhere").
- **What is unclear:** TDB is a time scale built to tick with the Earth's clocks, not A's time for the Sun's arrangement. DERIVE-GYRO-TURN takes TCG as A's time for the Earth's arrangement (H-TCG, :131); no file takes the matching step for the Sun's. The dimensionless quantities DERIVE-RB-SLOPE uses (u = G𝓜/(C²a), arcseconds per orbit) do not change when every input is on one such scale, because the scale changes times and lengths by one factor; that reason is not written, and every input's scale is not checked.
- **Downstream:** none of DERIVE-RB-SLOPE's results (its margins are factors of order 10⁹; :150); at full precision (physics item 11), V4's 7.5 × 10⁻¹³ relative uncertainty is far below the scale's own factor. **Premise assumed:** the ephemeris's time scale (IMPORT) read as A's. **Could decide:** arithmetic only: the conversion to A's time for the Sun's arrangement, as H-TCG does for the Earth's.

### Rank 14 · U10 (iv) · Pound and Rebka, Chou, Bothwell: the test relation

- **Where:** `library\ANCHORS_candidate2.md`:241 (row 1-j: "Tested at first order by clocks at two heights ... against g/C² = 1.09 × 10⁻¹⁶ per metre with g = 9.796 m/s²").
- **What is unclear:** g is the laboratory's survey reading, the metre the laboratory's; the clock step C²∇f = f·w (GR_PROMPT §4) is not stated in whose units w and ∇ are read for this comparison; and "first order" is an approximation, which the proof gate never passes (G3). The observations themselves are converted: item C16.
- **Downstream:** the row's three distances in standard errors. At the Earth the difference between the readings is of order L_G of a 10⁻¹⁶ effect, below every precision. **Premise assumed:** the local relation of the textbook, d ln f per local length = g/C², at first order. **Could decide:** no observation at the Earth; the relation written exactly in local units (a derivation).

### Rank 15 · U11 (iv) · α's data · Rank 16 · U12 (iv) · c/a's energy label

- U11: `library\ANCHORS_candidate2.md`:150 (AN-6; the data it names: a calibrated force between registered charges at a registered separation): the frame of the force and the separation is not stated; a same-frame ratio would be invariant, and the row does not say it is one. NOT FIXED; nothing rests on it.
- U12: `library\ANCHORS_candidate2.md`:180 (AN-10: "at 193.15 MeV"): the ratio c/a is invariant (item V5); the energy that labels it is the laboratory's beam energy, frame not stated. Low.

## 4. CONVERTED (i)

| No. | Quantity | Where converted |
|---|---|---|
| C1 | The amount in law (P) (Einstein's M) | DERIVE-CLOCK-EXIST:82 to 88 (reading B); frozen `clock_class_needs_continuous_density` |
| C2 | ε, the registration floor | DERIVE-EPSILON-FLOOR:207 to 209 (7.4); DERIVE-FOUR-DISTANCE:312; EDGE_CLOCK:51 to 52 |
| C3 | The least step (registry 2.2) | registry line 50 (v0.10); DERIVE-FOUR-DISTANCE:304 |
| C4 | The tick across motion; on the joint configuration | DERIVE-TICK-LENGTH:371 (member by member); :197 (φ_l·E_cap,l) |
| C5 | T_H | EDGE_CLOCK:15, :52 (P's own reading φ_P·TA_P), :66 |
| C6 | The window T_O | `docs\object-granularity\derive\DERIVE-WINDOW-T.md`:17, :165 (on O's own clock; W3, T_O = φ_O·τ_O) |
| C7 | The edge's depth; the share | EDGE_CLOCK:68 (T_PB = φ_P·τ_A, each light duration converted into P's units by A3.2); :50 (s = σ·c_P/φ_P) |
| C8 | An apparatus clock read on T | `library\ANCHORS_candidate2.md`:538 (TM-7: dτ = f_lab dT; ω_T = fω_u, E_T = fE_u) |
| C9 | A mode's energy and frequency | ANCHORS:385 (K-1.2: H_t/ω_t = Q, H_t·T_t = 2πQ for dτ = f dt) |
| C10 | C | DERIVE-UNITS-A2:25 (item 1: the unit at each observer's own place; C·f/√h(u, u) in A's units along u) |
| C11 | L = 2G𝓜/C² | ANCHORS:137 to 145 (𝓜 fixed by orbits in the limit of infinite distance, A's units) |
| C12 | Gravity Probe B's rates | `docs\attr-magnetism\derive\DERIVE-GYRO-TURN.md`:110, :131 to 132, :144 (A's time, the gyroscope's own clock and TT, by A3.2) |
| C13 | A neutrino blend's phase along a path | `docs\particle-electron-neutrino\SPEC.md`:40 (own time ∫f/γ dt; "the integral, not one γ") |
| C14 | A decaying parent's survival | `docs\collapse-decay\SPEC.md`:23 (2.6: every observer through the parent's own time, the integral of f/γ) |
| C15 | Storage-ring muons against stopped ones | `docs\particle-muon\SPEC.md`:42 (γ by `moving_observer_reads`; the product a worked example) |
| C16 | Clock comparisons at two heights, one make each (Pound and Rebka, Chou, Bothwell) | they are readings of the conversion itself; ONE-RATE OBSERVED for those makes at their precision (DERIVE-EPSILON-FLOOR:77); the need for different makes named (`docs\pattern-gravitational-coupling\SPEC.md`:69, n5) |
| C17 | The amount each observer reads | GR_PROMPT A3.3 (𝓜/f; 𝓜·γ/f); `library\LEDGER_GEOMETRY.md`:45 (one number serves observers exactly where the integral of f · dr between them is zero) |
| C18 | The minimum read at a place | frozen `own_surface_along_quantum_path` (Min/φ) |
| C19 | One edge and one own floor for observers at different clock rates | frozen `clock_map` (X): they exclude each other; EDGE_CLOCK:19 |
| C20 | The law of inertia at a place | `docs\space-inertia\derive\DERIVE-INERTIA-A1.md`:139 (at every place of clock rate f > 0, the platform there as the laboratory) |

## 5. INVARIANT (ii), each with the reason the mathematics carries

| No. | Quantity | The reason, and where it is shown |
|---|---|---|
| V1 | ħ, s* (registry 3.1; AN-1), and every action | A3.2 converts energies by f and durations by 1/f, so every action is the same number in every observer's units; conversely, given RATE, one nonzero action kept fixes the energy factor (DERIVE-UNITS-A2:25, item 1; frozen `energy_factor_from_action`); E/ω invariant (ANCHORS:538); Q = H/ω the same on every clock and along a ray (`library\LEDGER_GRANULARITY.md`:66). For motion: msg_139 (HINT) and DERIVE-UNITS-A2's setup (every observer "in any motion", :13) |
| V2 | Electric charge | whole numbers of the unit e (AN-8, ANCHORS:165 to 169) |
| V3 | κ_Q = 2πe/h | exact by the SI's e and h, a ratio of a whole-number unit to an action (AN-7 [E18], ANCHORS:157) |
| V4 | Millikan's slope h/e = dV/dν, as κ_Q's test | an energy per unit charge over a frequency, both read on one apparatus at one place; energy and frequency convert by one f (TM-7) |
| V5 | c/a of the spin readout | a ratio of one apparatus's coefficients: "A common normalization cancels exactly in the ratio" (ANCHORS:185) |
| V6 | κ = 1/C²; κ(η); the floors h/(4T), h/(4E_cap) as actions | 1/C² exact (ANCHORS:234); κ(η) "a pure number of the Collapse" (DERIVE-EPSILON-FLOOR:11); "the floor is an action, kappa hbar on every clock" (`library\LEDGER_COLLAPSE.md`:86) |
| V7 | The odds | the share of physical volume, a ratio (ODDS-1, `odds_eq_share_of_physical_volume`; THEORY_COMMON 2a) |
| V8 | Laboratory tables (rest amounts, lifetimes, widths, the neutron's values) compared with reconstructions at the laboratory's place | like with like at one place: "every comparison of like quantities ... unchanged" (DERIVE-UNITS-A2:30, item 6). At any other place: ONE-RATE (items N1 to N3) |
| V9 | q_P, the quadratic part of the overlap | "the same number for every observer (on SHARE-M: F13)" (DERIVE-FOUR-DISTANCE:12): invariant on its named premise |
| V10 | The momentum rate of a charged probe | frozen `calibrated_momentum_rate`: every quantity read by one observer at the probe's place |

## 6. The frozen Lean statements, read as text

102 of the 442 statements bind a named real constant (`frozen_consts.tsv`). Most are mathematics with no frame. Read in full: `clock_map` (one real `Ecap` for every observer index: item U1; one `hbar`: V1), `clock_class_needs_continuous_density` (C1), `own_surface_along_quantum_path` (C18), `energy_factor_from_action` (V1), `calibrated_momentum_rate` (V10), `critical_motion` (speeds only), `countBound` (m·ε ≤ E: mathematics; where it is read as physics, ε and E must be read in one frame, and its row names no frame). No frozen hypothesis was found that fixes an energy, a time or a length as one number shared across observers without a clock rate or a share beside it, except `clock_map`'s `Ecap` (U1).

## 7. Premises and laws of this audit

| Premise | Label | Where |
|---|---|---|
| A3.2: a reading belongs to the observer who makes it; an energy E read at a place comes to f·E in A's units | DEFINITION (axiom) | GR_PROMPT §4 |
| `moving_observer_reads`: f/γ and γ for an observer in motion | DERIVED (Lean, review pending) | GR_PROMPT §2 |
| ONE-RATE does not follow from A3 with the standing-wave axiom; the factor d_O without it | DERIVED, independently checked | DERIVE-UNITS-A2:28, :30 (CHECK-DERIVE-UNITS-A2) |
| ONE-RATE (GR3 on the comparison side) | PREMISE, UNTRACED in general; OBSERVED for one make at the Earth's heights | DERIVE-EPSILON-FLOOR:77 |
| D8, msg_139, msg_317, msg_1473, msg_1485, msg_1499 | HINT | the files cited |

**Law list.** Laws met: ONE-RATE (on the author's list through DERIVE-UNITS-A2, its R1); SA-4 and D3 read as a DEFINITION for every make (cosmo-registered-edge P16: the label is finding N1). Laws added by this audit: none. Nothing here is derived; every classification rests on the lines cited. **Unreviewed laws and imports the findings rest on:** none beyond the premise table.

## 8. For the author

Nothing new to ask. The deciding premise of N1 to N3, U2, U3 and U5 is ONE-RATE, already on your list through DERIVE-UNITS-A2 (its R1). What this audit adds is where the laboratory's values are still carried to other places without it: the cosmology's identified lines, the SURF test, and the surface redshifts of the Sun and Sirius B.

## 9. For the controlling session

Holders of the corrections, by item: N1, the three cosmology SPECs (and P16's label); N2, `lib-anchors` (rows 1-i and AN-5); N3, `gr-doc12-real-systems`; N4, `object-granularity`, `collapse-minimum-step` and `LEDGER_GRANULARITY.md`; U1, the Granularity and Collapse objects (K-M3.6, X-18) with `object-granularity` and `cosmo-closure`; U2 and U3, the registry (only the author edits it) and `lib-anchors`; U4, Document 6's NU-6; U5, `object-granularity` SPEC:89; U6, `object-granularity` (K-X.13) and `collapse-domain`; U7, `lib-anchors` (TM-10) with `collapse-decay`; U8 to U12, their files. Files: this report; `reviews\FRAME-AUDIT_work\scan.py`, `group.py`, `anchors_rows.py`, `frozen_scan.py` and their outputs.
