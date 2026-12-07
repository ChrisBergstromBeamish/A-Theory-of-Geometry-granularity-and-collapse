# SERIES-ALIGN-5: the fifth consistency pass (the queue `specs\SERIES_ALIGN_5_QUEUE.md`)

State: DONE, files written 5 December 2026, 23:47 PST (the agent's own time). This report was composed by the project manager from the agent's rows (`SERIES-ALIGN-5_work\rows.json`) with its program `compose_report.py`, because the agent's write of this file was refused by the harness; the head and tail texts are the agent's final message, kept in its words.

- 23 decided items applied: GL1, GL2, GL4, TA1, TA2, HG1 to HG5, NE1 to NE5, D1 to D3, W1, W3, W4, W6, A4-1 to A4-3; the rest listed (section "Not done").
- 25 SPECs changed by 95 replacements, each backed up first as `SPEC.before_align5.md`; 5 library candidate files changed by 12 replacements (the E19 marks and D2), each backed up first as `*.before_align5.md`.
- Not touched: the six SPECs other agents were writing, the live axioms folder, all Lean. No build, no Lean run.

## 1. Rule 9, plainly

- **NE1** widens `pattern-flavour` c3 from every m ≠ 0 to every m: a strengthening.
- **A4-3** corrects a FALSE statement: `bsm-pattern` 2.6 was false at one part; the fix uses CHECK-DRAFT-GENERAL-BATCH-1 S8's exact words, and the place says so.
- **W4:** `particle-w` 3.3 and its law list read the census's "conservation of J ... law" as a citation of `momentum`'s derivation (momentum, linear and angular, DERIVED from the Collapse and Granularity: msg_1095 and msg_1096, checked in the archive; MOMENTUM-1's `one_condition`). The census's exclusion of spins 0 and 2 stays UNTRACED and listed.
- **D1, D3:** DATA-1's full-precision values copied digit for digit; a script checked every long number against the saved outputs. `lib-anchors` T.4.1's ratio is now 1.530900903871207845446124282280989936453.
- **D2:** the anchor route on the slope from Millikan's table, computed at 120 digits: s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s (`d2_slope_route_output.txt`).
- **The Higgs alarm:** no edit; `particle-higgs` already keeps the condition.
- **Weakened:** nothing.

## 2. The changes, item by item (exact old and new text, file and line)

## 2. The changes, by item

Each row's old and new text are the exact strings replaced. One script applied them all (`reviews\SERIES-ALIGN-5_work\apply_align5.py`, with `edits_specs.py`). Before writing any file, it checked that every old string occurs exactly once in its file, and that every number of 12 or more digits in a new text is already in the old file or in a saved output (DATA-1's and this pass's `d2_slope_route_output.txt`). It then backed each file up and wrote it. The line is the new text's first line in the changed file. A line break inside a new text is shown as "(new line)", and a table pipe inside a cell as \|. The full old file is the backup beside each file (`SPEC.before_align5.md`). Every changed SPEC's state line also gained one sentence naming its items; those sentences are not repeated in the tables. A row whose item names two items ("GL2, NE4") stands under the first.

### Item GL1

NYC-8, the number of independent colour exchanges: held by `unify-strong` B-6 (a stub), a statement over the waves of K_C on `space-colour` c6's Form; its observation side (CB2, G021K, the jets) by `pattern-colour`, at its deciding observation. `particle-gluon` g3 and c3 cite both, and its H-1 is marked placed.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `unify-strong` 92 | "the TASSO S_ij test of II-sF (S-products) as the observation. Stub B-6." | "the TASSO S_ij test of II-sF (S-products) as the observation. Stub B-6, **the holder of NYC-8**, the number of independent colour exchanges, a statement over the waves of K_C on `space-colour` c6's Form (SERIES-ALIGN-5, queue GL1); its observation side (CB2, G021K, the jets) is `pattern-colour`'s; `particle-gluon` g3 cites both." |
| 2 | `pattern-colour` 133 | "eight independently identified exchanges (CB2; none on file)." | "eight independently identified exchanges (CB2; none on file): the observation side of NYC-8, held here, the statement over K_C's waves being `unify-strong` B-6, on `space-colour` c6's Form (SERIES-ALIGN-5, queue GL1; `particle-gluon` g3 cites both)." |
| 3 | `particle-gluon` 63 | "would constrain exchange rank"; its holder: H-1." | "would constrain exchange rank"; its holders: `unify-strong` B-6 (the statement, on `space-colour` c6's Form) and `pattern-colour` (the observation side), queue GL1, cited." |
| 4 | `particle-gluon` 74 | "- c3 B-6, the colour exchanges: **held by `unify-strong`** (a stub, not freezable; H-1 proposes it as the holder of g3); cited for 3.5, g3." | "- c3 B-6, the colour exchanges: **held by `unify-strong`** (a stub, not freezable; the holder of g3, NYC-8: SERIES-ALIGN-5, queue GL1, as H-1 proposed; its observation side `pattern-colour`'s); cited for 3.5, g3." |
| 5 | `particle-gluon` 117 | "v15's "M²_H,C = 0" is a hint in another Geometry (d3)." | "v15's "M²_H,C = 0" is a hint in another Geometry (d3). **Placed** (SERIES-ALIGN-5, queue GL1): as proposed." |

### Item GL2

`pattern-gravitational-coupling` 2.6 no longer lists the gluon among the census rows with a positive rest energy: CEN-0002 has no rest-energy node. The gluon stands on a line of its own in H-2's words: Document 6, 3.5 (ii) for a free gluon with E₀ > 0 (on NONNEG-BIND), (iii) for one with E₀ = 0. The prediction for a gluon with E₀ > 0 stays, so nothing is weakened. 3.6's row names the two new lines. The rows marked "GL2, NE4" also carry NE4's line for the neutrino tags.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-gluon` 37 | "Document 6, 3.5 (ii) would hold for a free one with E₀ > 0, (iii) for one with E₀ = 0 (H-2) \|" | "Document 6, 3.5 (ii) would hold for a free one with E₀ > 0, (iii) for one with E₀ = 0 (H-2; so written in `pattern-gravitational-coupling` 2.6: queue GL2) \|" |
| 2 | `particle-gluon` 118 | "Document 6, 3.5 (ii) holds for a free gluon with E₀ > 0 (3.4: any gluon that carries a colour wave, on NONNEG-BIND), (iii) for one with E₀ = 0." | "Document 6, 3.5 (ii) holds for a free gluon with E₀ > 0 (3.4: any gluon that carries a colour wave, on NONNEG-BIND), (iii) for one with E₀ = 0. **Applied** (SERIES-ALIGN-5, queue GL2): the gluon left the list of rows with a positive rest energy and stands on a line of its own in 2.6." |
| 3 | `pattern-gravitational-coupling` 21 (GL2, NE4) | "(the proton by itself, the muon, the tau, the positron directly, every hyperon, the pions, the antineutron, W, Z, the Higgs boson, the gluon, each quark share through its whole); light reaches the clocks and rulers only (Document 6 3.5 (iii))." | "(the proton by itself, the muon, the tau, the positron directly, every hyperon, the pions, the antineutron, W, Z, the Higgs boson, each quark share through its whole); light reaches the clocks and rulers only (Document 6 3.5 (iii)). **The gluon, on a line of its own** (SERIES-ALIGN-5, queue GL2; `particle-gluon` 3.4, H-2): CEN-0002 has no rest-energy node (NOT-GIVEN) and the listing's zero is a theoretical value (IMPORT); the published page: "For the gluon, the agreed construction stops before an independently propagating packet and its centre clock."; Document 6, 3.5 (ii) holds for a free gluon with E₀ > 0 (any gluon that carries a colour wave, on NONNEG-BIND, UNTRACED), (iii) for one with E₀ = 0. **The six neutrino tags, on a line of their own** (queue NE4; `particle-electron-neutrino` 3.4 (ii), 3.10): no rest-energy cell; on `space-flavour` 3.11 (iii)'s premises (MX-P05: its clock half M-4, its energy half CS-P11, IMPORT, reduced; MX-P06, UNTRACED) a reading that changes in flight (OBSERVED for the tags) needs E_* > 0, so each tag is a carrier with E_* > 0 whose prediction −a awaits its observation; no neutrino fall or path observation is on file." |
| 4 | `pattern-gravitational-coupling` 42 (GL2, NE4) | "ask whether it looks like three smaller patterns inside", HINT) \| 3.3; the rest energies as `pattern-inertia` reads them \|" | "ask whether it looks like three smaller patterns inside", HINT); a row with no rest-energy cell: the gluon and the six neutrino tags, each on a line of its own in 2.6 with its premises (queue GL2, NE4) \| 3.3; the rest energies as `pattern-inertia` reads them \|" |

### Item GL4

`particle-gluon` g1 cites `force-carrying-excitation` n4 as its general form, and n4 names its colour instance.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-gluon` 63 | "**g1** whether the colour overlaps emit any whole at all (FCE 3.1 on the colour space; FCE n4 is the general form, H-4), and if they do" | "**g1** whether the colour overlaps emit any whole at all (FCE 3.1 on the colour space; the colour instance of `force-carrying-excitation` n4, the general form, held there and cited: queue GL4), and if they do" |
| 2 | `particle-gluon` 120 | "this document holds the colour instance and cites it." | "this document holds the colour instance and cites it. **Applied** (SERIES-ALIGN-5, queue GL4): g1 cites n4." |
| 3 | `force-carrying-excitation` 44 | "(13 November 2026, with his "Agreed.") is neither carried nor excluded. **n5**" | "(13 November 2026, with his "Agreed.") is neither carried nor excluded. Its colour instance is `particle-gluon` g1, which cites this (SERIES-ALIGN-5, queue GL4). **n5**" |

### Item TA1 (with W3)

`lib-anchors` T.2 gains two rows beside MU (TM-10). TAU: λ_τ, NOT FIXED, because every listed tau rest energy and mean life pools both signs (the CPT pairing, IMPORT, never the anchor) and no single-sign mean is on file. W (queue W3): λ_W, NOT FIXED, because no survival reading is on file, the width bears on survival only through LT-P15 (IMPORT), and one node holds both signs. The Z's row, which `particle-w` WZ-2 calls "the same", is not named by W3; it waits for `particle-z` (section 5). `particle-tau` 3.8 and H1 point to the row.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 52 (TA1, W3) | "\| FIXED; an entry the anchors file lacks [C11] \|" | "\| FIXED; an entry the anchors file lacks [C11] \| (new line) \| TAU \| λ_τ = r_τ p_τ, the tau's Collapse constant (beside TM-10; `particle-tau` 3.8) \| none \| not fixed: every listed tau rest energy and mean life pools both signs (the census cell S035T and the listing's OUR AVERAGE, 19 readings on one node for both signs), so each rests on the CPT pairing (IMPORT) and stands as a reading, never the anchor (U3's reading, as at MU); each mean life is read in flight through a moving-clock conversion (IMPORT; `collapse-decay` D-5 is the theory's own statement); no single-sign mean is on file \| none named; the reading that would fix it: a single-sign own-clock mean read at its source (`particle-tau` a2) \| NOT FIXED (SERIES-ALIGN-5, queue TA1; `particle-tau` H1) \| (new line) \| W \| λ_W = r_W p_W, the W's Collapse constant (as TM-10's λ_μ; `particle-w` WZ-2) \| none \| not fixed: no survival reading is on file; the width is a constant of the line model (a Breit–Wigner distribution with energy-dependent width, IMPORT) and bears on survival only through LT-P15 (IMPORT); one node for both signs (the CPT pairing, IMPORT) \| none named \| NOT FIXED (SERIES-ALIGN-5, queue W3; `particle-w` H-3; the Z's row, "the same" by WZ-2, waits for `particle-z`) \|" |
| 2 | `particle-tau` 43 | "(TM-10 is the stopped μ⁺'s; no row holds λ_τ: H1)" | "(TM-10 is the stopped μ⁺'s; λ_τ's row is `lib-anchors` TAU, NOT FIXED: queue TA1)" |
| 3 | `particle-tau` 122 | "nearest: OBJ:COLLAPSE:TM-10, ANCHOR:C11, CONST:COL:TM-10. H2." | "nearest: OBJ:COLLAPSE:TM-10, ANCHOR:C11, CONST:COL:TM-10. **Placed** (SERIES-ALIGN-5, queue TA1): `lib-anchors` row TAU, NOT FIXED. H2." |

### Item TA2

`particle-muon` 3.1 names `PairsEd3.pair_0011_0011` (ALARM on the self flag) and its holder `pattern-charge` 3.7, as `particle-tau` 3.1 does for `pair_0013_0013`.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-tau` 122 | "`particle-muon` 3.1 names the flag but not the theorem or its holder: one line there, as here. H3." | "`particle-muon` 3.1 names the flag but not the theorem or its holder: one line there, as here. **Applied** (SERIES-ALIGN-5, queue TA2). H3." |
| 2 | `particle-muon` 34 | "The census's own flag on CEN-0011, "cc_type S (self-conjugate state) on a charged row", is a database oddity: nothing rests on it \|" | "The census's own flag on CEN-0011, "cc_type S (self-conjugate state) on a charged row": `PairsEd3.pair_0011_0011` is ALARM on it (a self-flagged row needs q = −q), held by `pattern-charge` 3.7 ("alarms on the IMPORT self flag, resolved by the explicit rows"; SERIES-ALIGN-5, queue TA2, as `particle-tau` 3.1 has it for `pair_0013_0013`); a database oddity: nothing rests on it \|" |

### Item HG1

`higgs_preparation_combination` (n ν √κ |A| = √(2D) for every K_I mode) is held at `space-inertia` 3.4, its second clause. Its name loses "higgs" in Lean task L6; no new name is chosen here (the Lean writer's, as P2 left `photonZeroWave`'s). `pattern-inertia`, `pattern-overview` and `particle-higgs` cite it there.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-inertia` 42 | "`inertia_positive_range`, `Algebra.inertia_positive_amplitude`; `doubling`, `inertia_doubling` (m = 2n): leave (msg_1198) \|" | "`inertia_positive_range`, `Algebra.inertia_positive_amplitude`; `Algebra.higgs_preparation_combination` (for every K_I mode, n ν √κ \|A\| = √(2D): this row's second clause, GENERAL in content, every κ, ν, A, n, D > 0, no particle in it; **held here**, to lose "higgs" in its name, the Lean rename L6: SERIES-ALIGN-5, queue HG1; `particle-higgs` cites it); `doubling`, `inertia_doubling` (m = 2n): leave (msg_1198) \|" |
| 2 | `space-inertia` 72 (HG1, HG3, HG4) | "`nAH` rows, `higgs_preparation_combination`, `I_OWNER_higgs_occupancy` → `particle-higgs`;" | "`nAH` rows → `lib-anchors` c1 (queue HG4); `higgs_preparation_combination` → held here, 3.4 (queue HG1); `I_OWNER_higgs_occupancy` → `particle-higgs`, which holds it as SPECIFIC (two stores: queue HG3);" |
| 3 | `pattern-inertia` 66 | "`particle-higgs` (general: `higgs_preparation_combination`) \|" | "`particle-higgs`; the general `higgs_preparation_combination` → `space-inertia` 3.4, its holder, to lose "higgs" in its name (queue HG1) \|" |
| 4 | `pattern-overview` 64 (HG1, HG4) | "`Unfixed.InertiaHiggs.nAH`, `higgs_preparation_combination` → `particle-higgs`;" | "`Unfixed.InertiaHiggs.nAH` → `lib-anchors` c1 (queue HG4); `higgs_preparation_combination` → `space-inertia` 3.4, to lose "higgs" in its name (queue HG1);" |
| 5 | `particle-higgs` 40 | "(`higgs_preparation_combination`: GENERAL in content, H-1)" | "(`higgs_preparation_combination`: GENERAL in content, held by `space-inertia` 3.4: queue HG1)" |
| 6 | `particle-higgs` 58 | "\| GENERAL in content (every κ, ν, A, n, D > 0; no particle in it): `space-inertia` 3.4's second clause (H-1) \| 3.5 \|" | "\| GENERAL in content (every κ, ν, A, n, D > 0; no particle in it): `space-inertia` 3.4's second clause, **held there** (SERIES-ALIGN-5, queue HG1; renamed without "higgs" by the Lean task L6), cited \| 3.5 \|" |
| 7 | `particle-higgs` 72 | "a5 rename and move `higgs_preparation_combination` into `space-inertia` 3.4's general module, its docstring without the Higgs (H-1; the Lean writer)." | "a5 rename and move `higgs_preparation_combination` into `space-inertia` 3.4's general module, its docstring without the Higgs (H-1, placed by queue HG1; the Lean task L6, the Lean writer)." |
| 8 | `particle-higgs` 124 | "held by `space-inertia` 3.4, renamed without "higgs" (as the photon's `photonZeroWave`); this document cites it." | "held by `space-inertia` 3.4, renamed without "higgs" (as the photon's `photonZeroWave`); this document cites it. **Placed** (SERIES-ALIGN-5, queue HG1): as proposed; the Lean rename is L6." |

### Item HG2

`bounded_scalar` and `Pilot.Closed.S_CHART_scalar` (verdict GENERAL) are held by `space-spin`, in its gate table's general row; its a4 no longer owes `_scalar`'s verdict. `invariant_is_constant` and `bounded_scalar_velocity`, which H-2 also proposed, stand in its chain already. `particle-higgs` and `pattern-inertia` cite.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-inertia` 67 (HG2, HG3) | "`Pilot.Closed.I_OWNER_higgs_occupancy`, `Spin.bounded_scalar` → `particle-higgs`;" | "`Pilot.Closed.I_OWNER_higgs_occupancy` → `particle-higgs` (SPECIFIC, two stores: queue HG3); `Spin.bounded_scalar` → `space-spin` S2 (iv), its holder (queue HG2);" |
| 2 | `particle-higgs` 38 | "(every group, every chart, every bounded wave of the scalar branch: its gate verdict, owed by `space-spin` a4, read here: GENERAL)" | "(every group, every chart, every bounded wave of the scalar branch: its gate verdict, read here: GENERAL; held with `bounded_scalar` by `space-spin`: queue HG2)" |
| 3 | `particle-higgs` 57 | "\| GENERAL; held by `space-spin` S2 (iv) (H-2) \| 3.3 \|" | "\| GENERAL; held by `space-spin` S2 (iv) and its gate table (SERIES-ALIGN-5, queue HG2), cited \| 3.3 \|" |
| 4 | `particle-higgs` 125 | "`S_CHART_scalar`'s verdict, GENERAL (read here), goes to `space-spin` a4." | "`S_CHART_scalar`'s verdict, GENERAL (read here), goes to `space-spin` a4. **Placed** (SERIES-ALIGN-5, queue HG2): `space-spin` holds `bounded_scalar` and `S_CHART_scalar` (GENERAL); `invariant_is_constant` and `bounded_scalar_velocity` stand in its chain already; this document cites them." |
| 5 | `space-spin` 65 | "`chart_curvature_integral`, `bounded_scalar_velocity`, the Pilot splits" | "`chart_curvature_integral`, `bounded_scalar_velocity`, `bounded_scalar` and `Pilot.Closed.S_CHART_scalar` (every group, every chart, every bounded wave of the scalar branch; **held here**: SERIES-ALIGN-5, queue HG2, verdict GENERAL as `particle-higgs` reads it; `particle-higgs` and `pattern-inertia` cite them), the Pilot splits" |
| 6 | `space-spin` 77 | "the gate verdict of `Pilot.Closed.S_CHART_forms`, `_curv`, `_orbit`, `_scalar` (not read here);" | "the gate verdict of `Pilot.Closed.S_CHART_forms`, `_curv`, `_orbit` (not read here; `_scalar`'s is GENERAL, read by `particle-higgs`, and it is held here: queue HG2);" |

### Item HG3

`I_OWNER_higgs_occupancy` is SPECIFIC (it assumes exactly two stores) at its holder, `particle-higgs`, which already said so (its gate row, 3.6, R3, a2). H-3 is marked placed, and the two routings to it (`space-inertia`, `pattern-inertia`) carry the verdict (rows under HG1 and HG2).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-higgs` 126 | "the Lean leaves the public repository at the next release, as the gate says." | "the Lean leaves the public repository at the next release, as the gate says. **Placed** (SERIES-ALIGN-5, queue HG3): held here and marked SPECIFIC (it assumes exactly two stores) in the gate table and a2; `space-inertia` and `pattern-inertia` route it here with that verdict." |

### Item HG4

The `nAH` rows go to `lib-anchors` c1's inputs, in H-4's words: the `higgs` row at the database's digits as a constraint; nAH a preparation variable, or out of the constants' unknowns. `space-inertia` and `pattern-overview` route them there (rows under HG1).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 123 | "*Inputs:* a4's table (27 constants; five fixed rows with their library labels; 22 candidate rows; the test rows)." | "*Inputs:* a4's table (27 constants; five fixed rows with their library labels; 22 candidate rows; the test rows); and the `nAH` rows of `Pilot.P.InertiaHiggs` (instances of R-1 to R-4; SERIES-ALIGN-5, queue HG4; `particle-higgs` H-4): the `higgs` row enters at the database's digits as a constraint, and nAH, the Higgs's own mode and amplitude, a variable of a preparation and not a constant of a Form, is marked a preparation variable (or leaves the constants' unknowns); `space-inertia` keeps the aI, vI, κI rows." |
| 2 | `space-inertia` 137 | "`nAH` waits for `particle-higgs`' SPEC (none on file; listed)." | "`nAH` waits for `particle-higgs`' SPEC (none on file; listed); placed since: `lib-anchors` c1 (SERIES-ALIGN-5, queue HG4)." |
| 3 | `particle-higgs` 60 | "`fits_shift`, `nonempty`, `dual_ok` are `lib-anchors`' (H-4) \| 3.12 \|" | "`fits_shift`, `nonempty`, `dual_ok` are `lib-anchors`'; the `nAH` rows go to `lib-anchors` c1 (SERIES-ALIGN-5, queue HG4) \| 3.12 \|" |
| 4 | `particle-higgs` 127 | "(or leaves the constants' unknowns); `space-inertia` keeps the aI, vI, κI rows." | "(or leaves the constants' unknowns); `space-inertia` keeps the aI, vI, κI rows. **Placed** (SERIES-ALIGN-5, queue HG4): in `lib-anchors` c1's inputs, as proposed." |

### Item HG5

`turn_signs_agree` moved whole from `particle-higgs` c3 to `space-spin` as card S7 (its G8 is now N = 4 and its list (c) has 7; 3.6's row names it). `particle-higgs` cites it: its G8 is now N = 1 here, and c3 is a citation with its statement kept. `collapse-decay` cites it beside D-6.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-higgs` 32 | "Proves here: c2, c3 (pure mathematics)." | "Proves here: c2 (pure mathematics; c3 is held by `space-spin` S7: queue HG5)." |
| 2 | `particle-higgs` 32 | "**G8:** N = 2 (c2, c3);" | "**G8:** N = 1 here (c2; c3 is counted at its holder, `space-spin` S7: queue HG5);" |
| 3 | `particle-higgs` 79 | "- c3 `turn_signs_agree` (GENERAL; pure mathematics; holder to place, H-6). In:" | "- c3 `turn_signs_agree` (GENERAL; pure mathematics; **held by `space-spin`**, its card S7, the turn sign being the spin space's (its 3.6): SERIES-ALIGN-5, queue HG5; `collapse-decay` cites it beside D-6; cited here with its statement as written). In:" |
| 4 | `particle-higgs` 81 | "**Total: 3.** (new line)  (new line) **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how the Higgs's" | "**Total: 3** (c3 written at its holder, `space-spin` S7: queue HG5). (new line)  (new line) **(d) Set aside by the author's word.** d1 The Collapse's workings. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture." So how the Higgs's" |
| 5 | `particle-higgs` 129 | "Proposed holder `collapse-decay` (beside D-6, the totals kept) or `space-spin` (3.6's turn signs); held here until placed." | "Proposed holder `collapse-decay` (beside D-6, the totals kept) or `space-spin` (3.6's turn signs); held here until placed. **Placed** (SERIES-ALIGN-5, queue HG5): `space-spin` holds it (card S7; the turn sign is the spin space's); `collapse-decay` cites it." |
| 6 | `space-spin` 54 | "Freeze: no; after that card's derivation. The theory's content, not textbook: Codex may draft it as SEL-01 was, Claude checks." | "Freeze: no; after that card's derivation. The theory's content, not textbook: Codex may draft it as SEL-01 was, Claude checks. (new line) - **S7 `turn_signs_agree`** (3.6; GENERAL; pure mathematics; **held here**, moved whole from `particle-higgs` c3 by SERIES-ALIGN-5, queue HG5: it names no particle, a statement over every transition between multiplets, and the turn sign is the spin space's; `particle-higgs` and `collapse-decay` cite it). In: a group G, a central z ∈ G; representations D_in on V_in, D_orb on V_orb, D_k on V_k for k in a finite index; D_in(z) = ε_in·id, D_orb(z) = id, D_k(z) = ε_k·id, each ε ∈ {±1}; T : V_in → V_orb ⊗ ⨂_k V_k linear with T ∘ D_in(g) = (D_orb ⊗ ⨂_k D_k)(g) ∘ T for every g. Out: T ≠ 0 → ε_in = Π_k ε_k. Pseudo: apply the intertwining at g = z; the scalars give ε_in T = (Π_k ε_k) T; if the signs differ, 2T = 0. Test: one doublet into four doublets gives T = 0 (the page's case, a member); a scalar into two photon planes (light's plane returns: `particle-photon` c2) allows T. G2: catalog searched "a linear map that intertwines two turns whose full-turn signs differ is zero" (`--kind lean_theorem`); nearest: `signed_turn_integral`, `electric_whole_turn`, `electric_turn_action`: none states it. Freeze: yes." |
| 7 | `space-spin` 57 | "**G8:** N = 3 (S1, S2, S5; S3 is the K_S instance of `object-geometry` c1, counted there: queue S1)" | "**G8:** N = 4 (S1, S2, S5, S7; S7 moved here from `particle-higgs`: queue HG5; S3 is the K_S instance of `object-geometry` c1, counted there: queue S1)" |
| 8 | `space-spin` 57 | "S3 for 3.8, S5 for 3.9 and S6." | "S3 for 3.8, S5 for 3.9 and S6, S7 for the turn signs at a transition (`particle-higgs` 3.4; `collapse-decay` D-6 cites it)." |
| 9 | `space-spin` 79 | "- **(c) Lean to write, in order (6):**" | "- **(c) Lean to write, in order (7):**" |
| 10 | `space-spin` 79 | "S4 (freeze now; written only on C6's route)." | "S4 (freeze now; written only on C6's route), S7 (freeze now; pure mathematics, Codex; moved here: queue HG5)." |
| 11 | `space-spin` 42 | "the turn on every degree: S1 (v) (S.ROUND.weights) \|" | "the turn on every degree: S1 (v) (S.ROUND.weights); the turn signs at a transition between multiplets: S7 `turn_signs_agree` (held here: queue HG5) \|" |
| 12 | `collapse-decay` 54 | "which sits beside it (SERIES-ALIGN-2 item 12)." | "which sits beside it (SERIES-ALIGN-2 item 12). *Cited beside it:* `turn_signs_agree` (a nonzero map between multiplets that intertwines them forces the full-turn signs to agree, ε_in = Π_k ε_k), **held by `space-spin`**, its card S7 (SERIES-ALIGN-5, queue HG5: the turn sign is the spin space's)." |

### Item NE1

`pattern-flavour` c3 `charged_family` is WIDENED from every m ≠ 0 to every m, a strengthening (section 1). The name stays; the electron, muon and tau stay instances; the neutral tags fall inside. `particle-electron-neutrino` 3.12 and c4, and `space-flavour` n7, say so. The muon and tau neutrino SPECs already cite the widened card (their own writers).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-flavour` 51 | "`particle-electron`, `particle-muon` and `particle-tau` cite it). For every electric reading m ≠ 0 and spin j," | "`particle-electron`, `particle-muon`, `particle-tau` and the three neutrino documents cite it). For every electric reading m (m = 0 included: SERIES-ALIGN-5, queue NE1 widens the class from m ≠ 0, a strengthening; the three neutral tags fall inside it, and the electron, muon and tau stay instances; the name stays) and spin j," |
| 2 | `pattern-flavour` 78 | "what separates the charged wholes of one charge and spin (e, μ, τ) is card c3, held here." | "what separates the wholes of one charge and spin (e, μ, τ; and, at m = 0, the neutral tags: queue NE1) is card c3, held here." |
| 3 | `pattern-flavour` 109 | "c3 (the charged family, held for the series)" | "c3 (the charged family, every m: queue NE1; held for the series)" |
| 4 | `space-flavour` 99 | "what separates the electron, muon and tau on the Forms is `particle-electron` c3, placed in `pattern-flavour` (cited, not restated)." | "what separates the electron, muon and tau on the Forms is `particle-electron` c3, placed in `pattern-flavour` (cited, not restated), its class widened to every m, the neutral tags included (queue NE1)." |
| 5 | `particle-electron-neutrino` 45 | "\| `pattern-flavour` c3 `charged_family` (its class is every electric reading m ≠ 0, so the neutral tags lie outside it: H1), 3.9, n2, n6 \|" | "\| `pattern-flavour` c3 `charged_family` (its class widened to every electric reading m, m = 0 included, so the neutral tags lie inside it: SERIES-ALIGN-5, queue NE1, a strengthening), 3.9, n2, n6 \|" |
| 6 | `particle-electron-neutrino` 80 | "cited for 3.12, never restated; its class m ≠ 0 excludes the neutral tags (H1)." | "cited for 3.12, never restated; its class, widened to every m (queue NE1), takes in the neutral tags." |
| 7 | `particle-electron-neutrino` 83 (NE1 to NE3) | "**Total: 5** (three here: one instance, one general statement for its holder, one call chain; two cited at their holders)." | "**Total: 5** (one here, the instance; four cited at their holders: c2, c3 and c4 by queue NE1 to NE3, c5 at `collapse-decay`)." |
| 8 | `particle-electron-neutrino` 122 (NE1 to NE5) | "proposed: "the neutrino tags (3.4, on their complete geometries, not yet on file; S066TMR as a constraint through its model)"." | "proposed: "the neutrino tags (3.4, on their complete geometries, not yet on file; S066TMR as a constraint through its model)". **Placed** (SERIES-ALIGN-5): H1 (queue NE1, `pattern-flavour` c3 widened), H2 (NE2, `space-flavour` c5), H3 (NE3, `attr-handedness` C10), H4 (NE4, `pattern-gravitational-coupling` 2.6), H6 (NE5, `collapse-decay` a4)." |

### Item NE2

c2 `flavour_phase_read_by_observer` moved whole to `space-flavour` as card c5, beside c4. 3.11's row names it, and G8 and list (c) count it. `particle-electron-neutrino` c2 cites it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-flavour` 50 | "ROOT-G `moving_observer_reads` (PROVED, REVIEW PENDING) \| none \|" | "ROOT-G `moving_observer_reads` (PROVED, REVIEW PENDING); card c5 `flavour_phase_read_by_observer`, the phase of a carried blend read by every observer along a path (held here: queue NE2) \| none \|" |
| 2 | `space-flavour` 58 | "Code: change of variables (math). Test: g = 1 returns S_F. Freeze: yes." | "Code: change of variables (math). Test: g = 1 returns S_F. Freeze: yes. (new line) - **c5 `flavour_phase_read_by_observer`** (3.11; general over every carried flavour blend; **held here**, moved whole from `particle-electron-neutrino` c2 by SERIES-ALIGN-5, queue NE2; the neutrino documents cite it). In: every path with f > 0 and \|u\| < C; `moving_observer_reads`; the carried branch of 3.11 (iii) with MX-P05 and MX-P06 as named hypotheses. Out: ΔΦ_d(t) = dω₁ τ(t), τ(t) = ∫₀ᵗ f/γ dt′; at f = 1 and constant u, `flight_phase`. Pseudo: (1) call `moving_observer_reads`; (2) the own time as the integral (DEFINITION, as `collapse-decay` D-5's step 2); (3) call `flight_phase`. Test: f = 1, constant u. Touches general relativity (the clock along a path): Claude. If DERIVE-NU-CLOCK (`particle-electron-neutrino` a5) finds it a substitution, no new proof (G2). To state." |
| 3 | `space-flavour` 62 | "**G8:** N = 5 (c2, c4, f1, f2, f3;" | "**G8:** N = 5 (c2, c4, f1, f2, f3; c5, moved here by queue NE2, makes 6 unless DERIVE-NU-CLOCK finds it a substitution, G2;" |
| 4 | `space-flavour` 84 | "- **(c) Lean to write, in order (7):** c2, c4, f2, f3, f1, c1" | "- **(c) Lean to write, in order (8):** c2, c4, f2, f3, f1, c1" |
| 5 | `space-flavour` 84 | "c3 (to state; waits on `build-particle-overview` c2)." | "c3 (to state; waits on `build-particle-overview` c2), c5 (to state; Claude, Part I's clock; moved here: queue NE2)." |
| 6 | `particle-electron-neutrino` 78 | "- c2 `flavour_phase_read_by_observer` (general; proposed holder `space-flavour` 3.11 beside its c4: H2). In:" | "- c2 `flavour_phase_read_by_observer` (general; **held by `space-flavour`**, its card c5 beside c4, 3.11: SERIES-ALIGN-5, queue NE2; cited here with its statement as written). In:" |
| 7 | `particle-electron-neutrino` 30 (NE2, NE3) | "Proves here: nothing new (c2 is proposed for `space-flavour`, H2; c3 is a call chain)." | "Proves here: nothing new (c2 is held by `space-flavour` c5, queue NE2; c3, a call chain, by `attr-handedness` C10, queue NE3)." |

### Item NE3

c3 `opposite_bin_of_changing_tag` (a call chain) moved whole to `attr-handedness` as card C10, beside 3.8. 3.8's row names it, G8 counts two call chains, and list (c) has 11. `particle-electron-neutrino` c3 cites it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-electron-neutrino` 79 | "- c3 `opposite_bin_of_changing_tag` (a call chain, no new proof; proposed holder `attr-handedness` beside 3.8: H3). In:" | "- c3 `opposite_bin_of_changing_tag` (a call chain, no new proof; **held by `attr-handedness`**, its card C10 beside 3.8: SERIES-ALIGN-5, queue NE3; cited here with its statement as written). In:" |
| 2 | `attr-handedness` 45 | "a packet with no rest energy has no L(p), outside 3.4's class. \| Goldhaber's sample" | "a packet with no rest energy has no L(p), outside 3.4's class. The call chain for every whole whose reading changes in flight (E_* > 0, so on the s = −1 branch the opposite-helicity share is > 0): card C10, held here (queue NE3). \| Goldhaber's sample" |
| 3 | `attr-handedness` 61 | "Code: the projection theorem, T·J = [J(J+1) + 2 − J_f(J_f+1)]/2. Test: J = 5, J_f = 4 gives the page's 1/5. Freeze: yes." | "Code: the projection theorem, T·J = [J(J+1) + 2 − J_f(J_f+1)]/2. Test: J = 5, J_f = 4 gives the page's 1/5. Freeze: yes. (new line) - **C10 `opposite_bin_of_changing_tag`** (3.8; a call chain, no new proof; general over every whole whose reading changes in flight; **held here**, moved whole from `particle-electron-neutrino` c3 by SERIES-ALIGN-5, queue NE3; the neutrino documents cite it). In: a whole whose reading changes in flight (OBSERVED for the tags); `space-flavour` 3.11 (iii) with MX-P05, MX-P06; P15(c) UNTRACED. Out: its opposite-helicity share on the s = −1 branch is > 0 at every finite H. Pseudo: 3.11 (iii) → E_* > 0; C5 (iv); `mirror_contrast`. Test: E_* = 0 is outside 3.4's class (no moving packet, 3.8). Claude (its first link is Part I's clock). After `space-flavour` c5 (the neutrino documents' c2)." |
| 4 | `attr-handedness` 64 | "and one call chain (C7);" | "and two call chains (C7; C10, moved here: queue NE3);" |
| 5 | `attr-handedness` 72 | "- **(c) Lean to write, in order (10):** C5a, C1, C2, C3, C5, C6, C8, C9 (freeze now: yes); C4 (no: after a2; gemini root); C7 (no: after D-3 and a3; a call chain)." | "- **(c) Lean to write, in order (11):** C5a, C1, C2, C3, C5, C6, C8, C9 (freeze now: yes); C4 (no: after a2; gemini root); C7 (no: after D-3 and a3; a call chain); C10 (no: after `space-flavour` c5; a call chain, moved here: queue NE3)." |

### Item NE4

`pattern-gravitational-coupling` 2.6 lists the six neutrino tags on a line of their own, with the premises named (the row is under GL2). `particle-electron-neutrino` 3.10 now reads that line.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-electron-neutrino` 43 | "The six tags have no rest-energy cell and so are not on `pattern-gravitational-coupling` 2.6's list; on 3.4 (ii) a tag is a carrier with E_* > 0 and falls at −C²∇ln f (H4);" | "The six tags have no rest-energy cell; `pattern-gravitational-coupling` 2.6 lists them on a line of their own with these premises (SERIES-ALIGN-5, queue NE4): on 3.4 (ii) a tag is a carrier with E_* > 0 and falls at −C²∇ln f;" |

### Item NE5

`collapse-decay` a4 gains the neutrino line in H6's words.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-decay` 59 | "the muon stopped and stored (3.3, 3.6); Λ → pπ⁻ (3.7). a5 For Codex" | "the muon stopped and stored (3.3, 3.6); Λ → pπ⁻ (3.7); the neutrino tags (3.4, on their complete geometries, not yet on file; S066TMR as a constraint through its model: SERIES-ALIGN-5, queue NE5, `particle-electron-neutrino` H6). a5 For Codex" |

### Item D1, D2, D3

`lib-anchors` T.4.1, the holder, carries the sodium-slope route at full precision twice. The first is the anchor route on the slope from Millikan's raw observations (D2). The second is his printed 4.128 as his own reading, with DATA-1's values (D1). The ratio is now taken on the full uncertainty (D3): 1.530900903871207845446124282280989936453, not 1.530474415716408048210435174944792011058 on the display 0.00568. `units-distance-velocity`'s PORT replaces the anchors file's E19 figure with both values at full precision and cites the holder. `lib-anchors` For the controlling session 2 is marked applied. Every number of 12 or more digits in these rows was checked by script against the saved outputs.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 66 | "- Sodium-slope route, drops 1 to 57 (`Historical.training_sQ`: s = 0.688 · Δ/π, Δ = √(u(A)³)/100, A the least-squares intercept on Table XX, u(Y) = Y · 1824/1825): 1.045878722964887193548592731508594326100 × 10⁻²⁷ erg s (evaluated here from the Lean's rationals, 100 digits, 40 shown; the Lean brackets it in (1.045878715, 1.045878725)); 0.8243245775970487338507102018266414001414 % below ħ; ħ − route = 0.008693094681269197713835271793686418622812 × 10⁻²⁷ erg s, which is 1.530474415716408048210435174944792011058 of its stated propagated uncertainty 0.00568 × 10⁻²⁷ erg s ("under the stated apparatus assumptions")." | "- Sodium-slope route, drops 1 to 57 (s_Q = ΔS/(300 · 2π), Δ = √(u(A)³)/100, A the least-squares intercept on Table XX, u(Y) = Y · 1824/1825; the uncertainty joins u_A, Millikan's 0.2 per cent on e and his 0.5 per cent on the slope in quadrature, the route's stated choice; DATA-1, `reviews\DATA-1.md`; 120-digit evaluations, 40 significant digits shown). **The slope** (SERIES-ALIGN-5, queue D2, the project manager's decision; rule 11): the anchor route takes S from his table's raw observations at full precision, the exact mean of the two he averaged, 400/97 (Fig. 6's box) and 1859/450 (Table II's nine slopes): S = 360323/87300 × 10⁻¹⁵ V s = 4.127411225658648339060710194730813287514 × 10⁻¹⁵ V s. Then s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s ± 0.005677607719765726558677143516056842481571 × 10⁻²⁷ erg s; 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % below ħ; ħ − route = 0.008842267781135323614421988459463848285856 × 10⁻²⁷ erg s, which is 1.557393222210882065674347774149228421696 of the route's uncertainty; 2π s_Q = 6.570512542995423091168329563402483977577 × 10⁻²⁷ erg s ± 0.03567346140476140816341643916388358555396 × 10⁻²⁷ erg s (`reviews\SERIES-ALIGN-5_work\d2_slope_route.py`). **Millikan's printed 4.128** ("the mean of 4.124 and 4.131", p. 375: his rounding of rounded numbers) is listed as his own reading; with it (queues D1, D3; erratum E19): s_Q = 1.045878722964887193548592731508594326100 × 10⁻²⁷ erg s ± 0.005678417629310207367132657055788486927536 × 10⁻²⁷ erg s (`Historical.training_sQ`, s = 0.688 · Δ/π, brackets it in (1.045878715, 1.045878725)); 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % below ħ; ħ − s_Q = 0.008693094681269197713835271793686418622812 × 10⁻²⁷ erg s, which is 1.530900903871207845446124282280989936453 of its full propagated uncertainty (queue D3: before, 1.530474415716408048210435174944792011058, which divided by the three-digit display 0.00568); 2π s_Q = 6.571449825224728366565365145753760159438 × 10⁻²⁷ erg s ± 0.03567855021651143449084932467208878926368 × 10⁻²⁷ erg s. The two differ by −257/1801872 = −0.01426294431568946073860962376905795750198 % in s_Q, 0.02627018821161396029251312654930553567527 of the route's relative uncertainty (the project manager: "far inside the route's uncertainty"). Not decided by D2, and listed: the viscosity's rounding (1824 for Table I's exact mean 1824.02; E19's note 2)." |
| 2 | `lib-anchors` 66 | "differ from the route's own from the seventh significant digit: E14's finding on the second route too." | "differ from the route's own from the seventh significant digit: E14's finding on the second route too. Written: `library\SOURCE_FILE_ERRATA.md` E19 (DATA-1), with its D2 decision (SERIES-ALIGN-5); the live file changes only on the author's yes." |
| 3 | `lib-anchors` 158 | "2. **E19:** `units-distance-velocity`'s PORT carries the file's "0.82432485874311616493 %"; T.4.1 gives the route's own figure. Queue K2: the recomputation at full precision from the sources is a data task for Codex; `units-distance-velocity` now flags its copy as E19 and replaces it when the value is on file; E19's number is reserved in `library\SOURCE_FILE_ERRATA.md`; the live file's erratum goes to the author." | "2. **E19:** `units-distance-velocity`'s PORT carries the file's "0.82432485874311616493 %"; T.4.1 gives the route's own figure. Queue K2: the recomputation at full precision from the sources is a data task for Codex; `units-distance-velocity` now flags its copy as E19 and replaces it when the value is on file; E19's number is reserved in `library\SOURCE_FILE_ERRATA.md`; the live file's erratum goes to the author. **Applied** (SERIES-ALIGN-5, queues D1 to D3): DATA-1 did the recomputation (`reviews\DATA-1.md`; E19 written in `library\SOURCE_FILE_ERRATA.md` and marked [E19] in candidate 2); T.4.1 and `units-distance-velocity`'s PORT carry the values at full precision, the anchor route on the slope from Millikan's raw observations (D2) and his printed 4.128 as his own reading; the live file's erratum stays the author's." |
| 4 | `units-distance-velocity` 66 | "and the sodium-slope route 0.82432485874311616493 % (20 digits shown; its stated uncertainty 0.00568 × 10⁻²⁷ erg s) (`lib-anchors` [C5]; recomputed here at 60 digits); **this second figure is the anchors file's, finding E19** (rule 11: built on the nine-digit display 1.04587872, it differs from the route's own from the seventh significant digit; `lib-anchors` T.4.1 gives the route's own figure from the Lean's rationals, 0.8243245775970487338507102018266414001414 %, 40 shown); the value at full precision from the sources is queued for Codex (queue K2) and replaces this copy when it is on file;" | "(`lib-anchors` [C5]; recomputed here at 60 digits) and the sodium-slope route, whose figure on the anchors file, "0.82432485874311616493 %", is erratum E19 (built on the nine-digit display 1.04587872; rule 11) and is replaced here by the values at full precision (DATA-1; SERIES-ALIGN-5, queues D1, D2; 40 significant digits shown; the holder `lib-anchors` T.4.1): on the anchor route, with the slope from Millikan's raw observations, 360323/87300 × 10⁻¹⁵ V s, 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % below ħ; with his printed 4.128, his own reading, 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 %;" |

### Item W1

NYC-6 is held by `particle-w` (WZ-3, stub c2). `pattern-inertia`'s deciding observations, `space-inertia` d7 and `unify-weak` (under W6) cite it; `particle-z` (being written) is to cite it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-inertia` 83 | "d7 the 26-dimension Geometry (its NYC-6, the W and Z rest energies):" | "d7 the 26-dimension Geometry (its NYC-6, the W and Z rest energies, whose statement is held by `particle-w` WZ-3: queue W1):" |
| 2 | `pattern-inertia` 126 | "the W and Z rest energies from the Granularity of their own stores (NYC-6; `particle-w`, `particle-z`);" | "the W and Z rest energies from the Granularity of their own stores (NYC-6, held by `particle-w` WZ-3 and c2 `wz_rest_energies`: queue W1; `particle-z` cites it);" |
| 3 | `particle-w` 73 | "- c2 `wz_rest_energies` (HELD HERE for the W and the Z: H-1; a stub, not freezable)." | "- c2 `wz_rest_energies` (HELD HERE for the W and the Z, NYC-6: SERIES-ALIGN-5, queue W1; `particle-z` and the others cite it; a stub, not freezable)." |
| 4 | `particle-w` 113 | "this document holds it as WZ-3 and stub c2; `particle-z` and the others cite." | "this document holds it as WZ-3 and stub c2; `particle-z` and the others cite. **Placed** (SERIES-ALIGN-5, queue W1): as proposed; `pattern-inertia`, `space-inertia` and `unify-weak` cite it here; `particle-z` (being written) cites it." |

### Item W3

The row itself is under TA1 above. `particle-w` H-3 is marked placed.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-w` 115 | "as SERIES-ALIGN-5 TA1 for the tau; the Z's row the same (WZ-2)." | "as SERIES-ALIGN-5 TA1 for the tau; the Z's row the same (WZ-2). **Placed** (SERIES-ALIGN-5, queue W3): `lib-anchors` row W, NOT FIXED; the Z's row is left for `particle-z`." |

### Item W4

The census's "conservation of J ... law", quoted in `particle-w` 3.3 and its law list, is relabelled as a citation of the derivation on file (section 1). The census's own label and its UNTRACED exclusion of spins 0 and 2 are census items (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-w` 35 | "(rotation of angular-momentum states, conservation of J; M. Jacob ... law)" (a law: red flag, H-4);" | "(rotation of angular-momentum states, conservation of J; M. Jacob ... law)" (a law: red flag, H-4; relabelled here, SERIES-ALIGN-5, queue W4: the conservation of J is never a law of this theory but a citation of the derivation on file, momentum, linear and angular, DERIVED from the Collapse and Granularity, held by `momentum` (the author, 2 December 2026, msg_1095: "we can derive momentum from what we already have", and msg_1096: "Both using the same logic."; MOMENTUM-1's `one_condition`: the centre of energy kept ⟺ the moment about every origin zero); the census's own label is for its next edition);" |
| 2 | `particle-w` 121 | "the census's "conservation of J" (a law in an observation's model: H-4);" | "the census's "conservation of J" (a law in an observation's model: H-4; relabelled at 3.3 as a citation of `momentum`'s derivation, momentum, linear and angular, DERIVED from the Collapse and Granularity: queue W4; the exclusion of spins 0 and 2, UNTRACED, listed);" |
| 3 | `particle-w` 116 | "Proposed: the census's next edition labels both so (a census task)." | "Proposed: the census's next edition labels both so (a census task). **Applied** (SERIES-ALIGN-5, queue W4): relabelled at 3.3 and in the law list; the census's own label and the UNTRACED exclusion of 0 and 2 are listed for its next edition." |

### Item W6

`unify-weak` V3.7 and its gap list point the W's gap to `particle-w`; the Z's part stays `particle-z`'s, citing `particle-w`.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-w` 118 | "V3.7 cites this document and `particle-z`." | "V3.7 cites this document and `particle-z`. **Applied** (SERIES-ALIGN-5, queue W6): `unify-weak` V3.7 and its gap list point here." |
| 2 | `unify-weak` 143 | "Built in `particle-w`, `particle-z`. No statement of its own here." | "Built in `particle-w`, which holds the W's gap (WZ-1 to WZ-9: SERIES-ALIGN-5, queue W6), and `particle-z`. No statement of its own here." |
| 3 | `unify-weak` 176 | "- **W AND Z** (V3.7). `particle-w`, `particle-z`'s." | "- **W AND Z** (V3.7). The W's: held by `particle-w` (WZ-1 to WZ-9, with the two's shared statements, NYC-6 among them: queue W6, W1); the Z's: `particle-z`'s, citing `particle-w`." |

### Item A4-1

a3, the least length per least time step on each internal space, has one holder: `object-granularity` 3.8 (with its card c5), Granularity's grain. `units-distance-velocity` a3 and R4 cite it. `granularity-the-grain` keeps the premise task a4 only (G1).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `units-distance-velocity` 56 | "3.7 (iii) item 2, **held here** (queue U1: `granularity-the-grain` is an index id with no entry in the plan, `plan\DOCUMENTS.json` and `plan\BUILD_ORDER.md`, so this document holds the least length per least time step on each internal space, and the grain document cites it when it is specified; `collapse-velocity` cites it); it may stop, and says where." | "3.7 (iii) item 2, **held by `object-granularity`** 3.8 with its card c5, Granularity's grain (SERIES-ALIGN-5, queue A4-1: one holder for the least length per least time step on each internal space; held here before, by queue U1; `granularity-the-grain` holds the premise task a4 only, queue G1); cited here, and U-2 calls its least steps; it may stop, and says where." |
| 2 | `units-distance-velocity` 92 | "is a derivation task (a3), held here (queue U1)." | "is a derivation task (a3), held by `object-granularity` 3.8 (queue A4-1)." |
| 3 | `object-granularity` 76 | "**3.8 (G) The grain on each internal space** (queue U1, taken up here;" | "**3.8 (G) The grain on each internal space** (**held here**, Granularity's grain: SERIES-ALIGN-5, queue A4-1, one holder; `units-distance-velocity` a3 and R4 cite it; queue U1, taken up here;" |
| 4 | `object-granularity` 156 | "its plan entry is added by the plan programs (PLAN-TOOLS-FIX's successor run)." | "its plan entry is added by the plan programs (PLAN-TOOLS-FIX's successor run). **Placed** (SERIES-ALIGN-5, queue A4-1): a3 has one holder, this document (3.8, c5); `units-distance-velocity` a3 and R4 cite it." |

### Item A4-2

P-TICK2 (FIX_LOG_2 T-1) is held by `object-collapse`, with RL-617's statement; only the tick's size is `object-granularity` 3.5 (v)'s (O3 meant the size). `object-collapse` 3.10 (ii) and For the controller 3, `object-granularity` 3.5 (v) and `objects-framework` D7 now say so. One reading: the queue glosses P-TICK2 as "a collapse happens only at a tick". On file that sentence is RL-617's, and P-TICK2 is "the offset per tick as an acceleration times the tick squared" (UNTRACED). Both are `object-collapse`'s, so the holder is the same either way, and the labels on file are kept.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-granularity` 69 | "the offset per tick as an acceleration times the tick squared (P-TICK2, UNTRACED; FIX_LOG_2 T-1) stays `object-collapse`'s." | "the offset per tick as an acceleration times the tick squared (P-TICK2, UNTRACED; FIX_LOG_2 T-1) stays `object-collapse`'s (its holder: SERIES-ALIGN-5, queue A4-2; queue O3 placed only the size here)." |
| 2 | `object-collapse` 66 | "T-1 and T-2 of FIX_LOG_2 (`objects-framework` D7): their results land in `object-granularity` (queue O3);" | "T-1 of FIX_LOG_2 (P-TICK2) is **held here** with RL-617's statement, and its result lands here; T-2 (the tick's scale against the pure-time step, its size) lands in `object-granularity` 3.5 (v) (`objects-framework` D7; SERIES-ALIGN-5, queue A4-2: queue O3 meant the size);" |
| 3 | `object-collapse` 116 | "3. **DERIVE-T and the tick** are tasks of `objects-framework` (D4; D7); their results land in `object-granularity` (SERIES-ALIGN-4, queue O3)." | "3. **DERIVE-T and the tick** are tasks of `objects-framework` (D4; D7); the results on the tick's size land in `object-granularity` (SERIES-ALIGN-4, queue O3), and P-TICK2 (FIX_LOG_2 T-1) is held here (SERIES-ALIGN-5, queue A4-2: O3 meant the size)." |
| 4 | `objects-framework` 108 | "D7 FIX_LOG_2's T-1 (P-TICK2) and T-2 (the tick's scale against the pure-time step)." | "D7 FIX_LOG_2's T-1 (P-TICK2) and T-2 (the tick's scale against the pure-time step); T-1's result lands in `object-collapse`, its holder, T-2's in `object-granularity` 3.5 (v), the tick's size (SERIES-ALIGN-5, queue A4-2)." |

### Item A4-3

`bsm-pattern` 2.6 is corrected with S8's exact text; that the old statement was FALSE is said at the place (section 1). c1's G7 line says the same.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-pattern` 21 | "- 2.6 A total fixes no part: for every number of parts, another set of parts has the same total and a different value at any chosen part (c1)." | "- 2.6 A total fixes no part: for every number of parts of at least two, another set of parts has the same total and a different value at any chosen part (c1); with one part the total is the part (`sole_part`). (Corrected by SERIES-ALIGN-5, queue A4-3, in the words of CHECK-DRAFT-GENERAL-BATCH-1 S8: as printed before, "for every number of parts", the point was FALSE at one part; card c1 always had the two-member hypothesis. A false statement carries no result, so the correction weakens nothing.)" |
| 2 | `bsm-pattern` 51 | "Needed (G7) for 2.6 at every number of parts." | "Needed (G7) for 2.6 at every number of parts of at least two; with one part, `sole_part` (S8; queue A4-3)." |

## 3. The library candidates (erratum E19, queue D1, and its decision D2)

Each file was backed up first, beside it, as `<name>.before_align5.md`. The edits mark the wrong figures where they stand. Most of these places are records of earlier changes (change logs and old-and-new tables), so the old figure is kept and a mark **[E19: …]** follows it with the values at full precision, in the form DATA-1 used in candidate 2's section 5. D2 is added where E19 is held: the erratum's entry, as a decision under its note 1 and a line after the corrected passage, and candidate 2, as a [D2] row, a bullet at AN-1 and section 7's ratio. Not changed, with the reason, in section 7.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `library\SOURCE_FILE_ERRATA.md` 389 | D2 | "0.8384699489572549851690060449709549546892 % below ħ (a relative change of −0.000142629443157)." | "0.8384699489572549851690060449709549546892 % below ħ (a relative change of −0.000142629443157). (new line)    **Decided** (SERIES-ALIGN-5, queue D2, the project manager's decision of 5 December 2026; rule 11): the anchor route uses this slope, from Millikan's table's raw observations at full precision, S = 360323/87300 × 10⁻¹⁵ V s = 4.127411225658648339060710194730813287514 × 10⁻¹⁵ V s; his printed 4.128 is listed as his own reading. With it, s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s ± 0.005677607719765726558677143516056842481571 × 10⁻²⁷ erg s; 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % below ħ; ħ − s_Q = 0.008842267781135323614421988459463848285856 × 10⁻²⁷ erg s, which is 1.557393222210882065674347774149228421696 times its propagated uncertainty; 2π s_Q = 6.570512542995423091168329563402483977577 × 10⁻²⁷ erg s ± 0.03567346140476140816341643916388358555396 × 10⁻²⁷ erg s (120 digits, 40 significant digits shown; `reviews\SERIES-ALIGN-5_work\d2_slope_route.py`, which first reproduces this entry's values with 4.128 at every digit shown). The change in s_Q, −257/1801872 = −0.01426294431568946073860962376905795750198 %, is 0.02627018821161396029251312654930553567527 of the route's relative uncertainty. Note 2 (the viscosity) is not decided by D2 and stays listed." |
| 2 | `library\SOURCE_FILE_ERRATA.md` 371 | D2 | " (new line)  (new line) **The line's other figures**, checked by the same script" | " (new line)  (new line) **With D2** (SERIES-ALIGN-5): in the passage above, the sodium-slope route of the anchor takes S = 360323/87300 × 10⁻¹⁵ V s and the values of note 1's decision; "S = 4.128 × 10⁻¹⁵ V s" and the figures marked [E19] stay beside them as Millikan's own reading, so labelled. The live file changes only on the author's yes. (new line)  (new line) **The line's other figures**, checked by the same script" |
| 3 | `library\ANCHORS_candidate2.md` 27 | D2 | "\| AN-1; section 5's rows for ANCHORS_v0.2.md:85; section 7 \| E19 \|" | "\| AN-1; section 5's rows for ANCHORS_v0.2.md:85; section 7 \| E19 \| (new line) \| **[D2]** \| the anchor route's slope from Millikan's raw observations at full precision, 360323/87300 × 10⁻¹⁵ V s; his printed 4.128 his own reading (SERIES-ALIGN-5, queue D2, the project manager's decision; `lib-anchors` T.4.1) \| AN-1; section 7 \| E19 \|" |
| 4 | `library\ANCHORS_candidate2.md` 94 | D2 | "and the viscosity 1824 is a rounding of Table I's exact mean 1824.02." | "and the viscosity 1824 is a rounding of Table I's exact mean 1824.02. (new line) - **[D2] The anchor route's slope** (SERIES-ALIGN-5, queue D2, the project manager's decision of 5 December 2026; rule 11). The route takes S from Millikan's table's raw observations at full precision, the exact mean of the two he averaged, 400/97 (Fig. 6's box) and 1859/450 (Table II's nine slopes): S = 360323/87300 × 10⁻¹⁵ V s = 4.127411225658648339060710194730813287514 × 10⁻¹⁵ V s. His printed 4.128 is listed as his own reading (the bullet above). With it: **s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s ± 0.005677607719765726558677143516056842481571 × 10⁻²⁷ erg s**; **0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 %** below ħ; ħ − s_Q = **0.008842267781135323614421988459463848285856 × 10⁻²⁷ erg s**, which is **1.557393222210882065674347774149228421696** times its propagated uncertainty; 2π s_Q = **6.570512542995423091168329563402483977577 × 10⁻²⁷ erg s** ± 0.03567346140476140816341643916388358555396 × 10⁻²⁷ erg s (`reviews\SERIES-ALIGN-5_work\d2_slope_route.py`; 120 digits, 40 significant digits shown). The change in s_Q, −257/1801872 = −0.01426294431568946073860962376905795750198 %, is 0.02627018821161396029251312654930553567527 of the route's relative uncertainty. The viscosity's rounding is not decided by D2 and stays listed." |
| 5 | `library\ANCHORS_candidate2.md` 863 | D2 | "1.530900903871207845446124282280989936453 times its propagated uncertainty below ħ (**[E19]**; on file, 1.5304749377035900110, built on the display)." | "1.530900903871207845446124282280989936453 times its propagated uncertainty below ħ (**[E19]**; on file, 1.5304749377035900110, built on the display); on the anchor route's slope from Millikan's raw observations, 1.557393222210882065674347774149228421696 times (**[D2]**)." |
| 6 | `library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` 687 | D1 | "0.82432485874311616493% (were 0.86% and 0.82%)" | "0.82432485874311616493% [E19: built on the display 1.04587872; at full precision 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % with Millikan's printed slope 4.128, his own reading, and 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % on the anchor route's slope from his raw observations (SERIES-ALIGN-5, queue D2): `SOURCE_FILE_ERRATA.md` E19] (were 0.86% and 0.82%)" |
| 7 | `library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` 802 | D1 | "0.82432485874311616493%; the DEFINITIONS_AUDIT line 286 quotation" | "0.82432485874311616493% [E19: built on the display 1.04587872; at full precision 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % with Millikan's printed slope 4.128, his own reading, and 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % on the anchor route's slope from his raw observations (SERIES-ALIGN-5, queue D2): `SOURCE_FILE_ERRATA.md` E19]; the DEFINITIONS_AUDIT line 286 quotation" |
| 8 | `library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md` 979 | D1 | "0.82432485874311616493%; the printed sodium and lithium h" | "0.82432485874311616493% [E19: built on the display 1.04587872; at full precision 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % with Millikan's printed slope 4.128, his own reading, and 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % on the anchor route's slope from his raw observations (SERIES-ALIGN-5, queue D2): `SOURCE_FILE_ERRATA.md` E19]; the printed sodium and lithium h" |
| 9 | `library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md` 1115 | D1 | "0.82432485874311616493% below (X-i)."" | "0.82432485874311616493% below (X-i)." [E19: built on the display 1.04587872; at full precision 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % with Millikan's printed slope 4.128, his own reading, and 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % on the anchor route's slope from his raw observations (SERIES-ALIGN-5, queue D2): `SOURCE_FILE_ERRATA.md` E19]" |
| 10 | `library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md` 889 | D1 | "0.82432485874311616493 % (were 0.860934977992 % and 0.824324858743 %, computed with ħ cut to 15 digits)" | "0.82432485874311616493 % (were 0.860934977992 % and 0.824324858743 %, computed with ħ cut to 15 digits) [E19: the two sodium figures, of 20 and of 12 digits, are both built on the display 1.04587872, and cutting ħ is not what made the shorter one wrong; at full precision 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % with Millikan's printed slope 4.128, his own reading, and 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 % on the anchor route's slope from his raw observations (SERIES-ALIGN-5, queue D2): `SOURCE_FILE_ERRATA.md` E19]" |
| 11 | `library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md` 901 | D1, D3 | "1.5304749377035900110 (50-digit evaluation, 20 significant digits shown)" | "1.5304749377035900110 (50-digit evaluation, 20 significant digits shown) [E19: built on the display 1.04587872 and divided by the display 0.00568; at full precision 1.530900903871207845446124282280989936453 with Millikan's printed slope (SERIES-ALIGN-5, queue D3) and 1.557393222210882065674347774149228421696 on the anchor route's slope (queue D2): `SOURCE_FILE_ERRATA.md` E19]" |
| 12 | `library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md` 1005 | D1, D3 | "the two differences and the ratio 1.5304749377035900110 \|" | "the two differences and the ratio 1.5304749377035900110 [E19: built on the display 1.04587872 and divided by the display 0.00568; at full precision 1.530900903871207845446124282280989936453 with Millikan's printed slope (SERIES-ALIGN-5, queue D3) and 1.557393222210882065674347774149228421696 on the anchor route's slope (queue D2): `SOURCE_FILE_ERRATA.md` E19] \|" |

## 4. Length

No page measure is on file, so the measure is words. Every addition is one of four things: a citation of a holder; a card moved whole to its holder (kept at the citing document with its statement, so the statement now stands in two places, one marked as the holder's); a correction the queue requires, in its source's words; or full-precision values (rule 11), which are long by their nature (`lib-anchors` T.4.1 carries every digit of two routes). No list item, card or finding was cut. The 25 state-line sentences are counted in the totals.

| File | Words before | Words after | Change |
|---|---|---|---|
| `attr-handedness` | 5,658 | 5,834 | +176 |
| `bsm-pattern` | 5,752 | 5,837 | +85 |
| `collapse-decay` | 5,865 | 5,945 | +80 |
| `force-carrying-excitation` | 5,927 | 5,956 | +29 |
| `lib-anchors` | 7,180 | 7,775 | +595 |
| `object-collapse` | 6,788 | 6,849 | +61 |
| `object-granularity` | 9,413 | 9,476 | +63 |
| `objects-framework` | 6,057 | 6,092 | +35 |
| `particle-electron-neutrino` | 7,117 | 7,211 | +94 |
| `particle-gluon` | 7,241 | 7,336 | +95 |
| `particle-higgs` | 7,531 | 7,740 | +209 |
| `particle-muon` | 5,774 | 5,827 | +53 |
| `particle-tau` | 6,737 | 6,772 | +35 |
| `particle-w` | 7,767 | 7,984 | +217 |
| `pattern-colour` | 5,686 | 5,729 | +43 |
| `pattern-flavour` | 6,597 | 6,663 | +66 |
| `pattern-gravitational-coupling` | 5,650 | 5,848 | +198 |
| `pattern-inertia` | 5,879 | 5,936 | +57 |
| `pattern-overview` | 5,971 | 6,003 | +32 |
| `space-flavour` | 6,133 | 6,327 | +194 |
| `space-inertia` | 6,908 | 7,012 | +104 |
| `space-spin` | 6,454 | 6,751 | +297 |
| `unify-strong` | 6,387 | 6,441 | +54 |
| `unify-weak` | 8,877 | 8,928 | +51 |
| `units-distance-velocity` | 6,812 | 6,835 | +23 |
| **all 25** | 166,161 | 169,107 | +2946 |


## Not done, and why (listed)

- Lean tasks L6 (rename `higgs_preparation_combination`), L7 (done since by LEAN-WRITER-1) and D2's Lean: Lean writers' work, not a spec edit.
- Census items GL3, TA3, W2 and W4's census label: census corrections, listed for the census's next edition.
- The data tasks (muon a1, a2; S067; S007): a data agent (DATA-2 running).
- Next-release items: W5 (older W values on the published page, III-36, NYC-6), L3 (the published axioms page's line for `collapse_keeps_of_conservation`, now 90, checked), the Higgs page's sentence.
- O4 (COL-22 against B15's default): for the author, with B15.
- The Z's Collapse-constant row: waits on `particle-z` (now queue item Z1 of SERIES-ALIGN-6).
