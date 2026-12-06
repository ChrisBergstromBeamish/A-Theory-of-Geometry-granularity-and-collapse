# BUILD-space-gravitational-coupling · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 11:27 PST, written 12:03 PST (by `date`; the 2026 Laptop). GR_PROMPT.md read; THEORY_COMMON read; PROOF_GATE read; BUILD_WAVE_1_MESSAGE.md whole with BUILD_COMMON_v2.md. The page `docs\space-gravitational-coupling\space-gravitational-coupling.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C7; header; the block on established physics, E1 to E5 and "not touched"; Sections 1 to 7; Appendices A to D). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (16 rows) and `OBJECT_PROPERTIES.json` (21 rows) written. All of the page's own checks clean; the project checks read hit by hit (below); rendered in light and dark and looked at. No sub-agents. NEXT: the independent review (T8); then a1 (c1, c2 (vi), (vii)), a2 (c3), a3 (c4), each after the minimum-chain audit.

Paths are under `TR\docs\space-gravitational-coupling\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's entry, **The Gravitational-Coupling Space (K_G)**.
- Working title (subtitle), the SPEC's word for word: *On Its Selected Form, Every Degree n ≥ 1 Is a Standing Wave at Every Energy, and the Tide Along the Marked Direction Multiplies Every Squared Frequency by 1 + λ_G eᵀ𝒯e; the Work Balance of a Receiver on a Platform Holds for Every λ_G, So the Conservation Laws as Used Neither Fix λ_G Nor Set It to Zero; Equal Fall Is Carried by the Clocks of M3,1, Not by This Space; No Observation on File Reads the Tidal Response, and None of a_G, v_G, κ_G, λ_G Is Fixed.* Why: "every degree at every energy" is `periodic_spectrum` with the scaling of K-G.7; "multiplies every squared frequency" is the forward equation on GP2 to GP4 (UNTRACED, said in the title's "Selected Form"); "for every λ_G" is `receiver_energy_power`, which holds for every F_G; "carried by the clocks of M3,1" is Document 6, 3.5 (ii), (iv); "no observation" is `pattern-gravitational-coupling` 3.7 (P_tid = ∅); "none fixed" is the K_G constants of the joint register. The state line says what the title does not: the fall of a whole carrying a receiver where the tide changes along its path (c4).

## Each claim with its carriers (the claim box)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | The Form; u_ττ = ν²F(τ)u_θθ for every continuous F; at a frozen F, ℓ = n², n ≥ 1, φ = φ(0)cos nθ + (φ′(0)/n)sin nθ; Ω_n = nν_G√F_G | `receiver_variation`, `receiver_euler`, `periodic_spectrum` (PROVED, public at particle-reconstruction-lean-proofs v1.2.0, no independent review: a6); sums and energy: `object-geometry` c6 (proved in scratch, not frozen, R119) |
| C2 | dE_G/dτ = (κν²/2)F′D for every differentiable F_G, so for every λ_G | `receiver_energy_power` with `waveEnergy_hasDerivAt` (PROVED, review pending) |
| C3 | 𝒬 = (κν²λD/2)eeᵀ; zero for every tide exactly when λ_GD = 0 | `tidal_differential` (PROVED, review pending) with algebra (H = eeᵀ) |
| C4 | Ω²/Ω′² = F/F′ for every two tides and directions; = 1 ⟺ λ(h_e − h_e′) = 0; one-axis instance 1 + λχ, 1 + λχ/2 | c1 TO COME (a substitution into C1's Ω_n); instance `gc_orientation_ratios` (PROVED, review pending, held here); zero branch `unit_tidal_ratio_iff` (patterns root, not public) |
| C5 | scaling by d multiplies E, Q, D by d²; inf positive action 0; on the axiom with s = ħ, Q_G ∈ ħℤ or E_G ∈ ħΩ₁ℤ; which cycle not yet understood | K-G.3, K-G.7 (library); the axiom; `R_closing`, `local_on_complete` (object-geometry row G-i); scaling's Lean c2 (v) |
| C6 | each constant has a partner; four rows fix them, each needed; frequencies fix only v/a and λχ; G not this space's | `Pilot.Unfixed/Fixes/Needed.Constants` (K_G members), instances of `fits_shift`, `coord_fixed_of_combination`, `row_needed`; `gc_frequency_families` (all PROVED, review pending); G as CODATA 2022 prints it |
| C7 | −a for every carrier whose rest amount is the same along its path; a whole carrying a receiver in a changing tide is outside that class; c4 owed | `force_on_every_carrier` (REV-13), `free_path` (REV-10), `free_amount_constant_from_conservation` (Document 6 3.3 (iv)); `receiver_energy_power`; c4 TO COME |

Points 2.1 to 2.15 map to 3.1 to 3.12 (each with a hypotheses table: Hypothesis, Label, With it, Without it) and to Section 7 (2.13 → 7.2 with Figure B; 2.14 → 7.3; 2.15 → 7.5). Figure C stands in 3.10.

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing is said weaker than its carrier. The differences from the SPEC, each from a file newer than it:
1. **2.14 / 7.3, the pairing.** The SPEC (5 December) says a tilt "needs the pairing between spaces, not yet defined (GEO-X-17)". Since 6 December the pairing is defined once as a type (DERIVE-OVERLAP OV-0, checked by CHECK-DERIVE-OVERLAP and fixed), with K_G's case as its instance F1-G ("allowed, not fixed"), and the author's answers of msg_1446 ((1) pairings may exist; (3) "We haven't determined the answer"). The page states the type as defined and the instance as not determined. Stronger than the SPEC, not weaker.
2. **L12, the approved "+".** The SPEC lists it "left as written"; the author's yes of msg_1446 (1) widens it (DERIVE-OVERLAP A-1). The page says the "+" stands as approved, that pairings are now allowed, and that the library's line 25 still carries the older words.
3. **3.11, the clock statement's holder.** The SPEC cites `space-spin` S3 `clock_reading_modal_general`; `space-spin`'s SPEC (align 15) now makes S3 the K_S instance of `object-geometry` c1 (ii) `modal_totals_kept` (proved in scratch, R221). The page cites the general holder.
4. **`gc_tide_reading_zero`.** The SPEC classes it GENERAL (algebra). Its physical reading is the instantaneous reading of one mode; the page carries "zero for every tide exactly when λ_GD = 0" from `tidal_differential` with algebra, and cites `gc_tide_reading_zero` among the one-mode statements. Nothing is lost: the general zero set has a general carrier. For the project manager.
5. **Section 1.** The summary is carried word for word with its three pictures; the standing exception (no "orthogonal") is applied in place in four marked places (the THEORY_COMMON §3 exception; msg_1446 (3) agrees for the published pages); every other out-of-date sentence is left as written and flagged L2 to L14, listed in 7.8 (the SPEC's PORT: "word for word ... LISTED"). B8 (bring the six introductions up to today's files) is still the author's; under its default each flagged sentence would be changed.
6. **Figure A** is not drawn (For Codex under the division; the SPEC's "For Codex" names it); 3.5 holds a marked "to come" box. The animated picture of Section 1 shows the same turning.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 16 rows)

c1 (a1, this document; may be ONE-LINE at the minimum-chain audit); c2 (i) to (v) (`object-geometry` c6, R119); c2 (vi), c2 (vii) (a1, this document); c3 (a2, DERIVE-TIDE, Claude); c4 (a3, DERIVE-RELEASE, Claude); OC-25's bound on λ_G after c4; c5 (after `build-particle-overview` c2, R102); DT-5 (`object-geometry` a3, R097); `modal_totals_kept` (R221, `object-geometry`); a5, whether the loop of Figure B changes a clock rate (after c3); U_G and d1 (R001, OV-5 not yet applied); K-G.1 and K-G.2, the cycle and the admission (R045; an observation); COL G-1, which reading a collapse keeps; which pairing (R107; an observation); a6, the reviews of the general K_G Lean. Housekeeping beside them (no row): a7 docstring re-points, a8 labels to the library's next edition, a9 physics derivations.

## Every premise the page uses, labelled for the author's question of 6 December

| Premise | Page label | Kind | Can Granularity or the Collapse carry it? |
|---|---|---|---|
| A2: K_G among the seven spaces | AXIOM | JUST IS (registry 1.0 to 1.7: the gravitational coupling; central insights S4) | no; it is a fundamental attribute |
| A3.1 | AXIOM | JUST IS candidate (the Collapse obeys it, registry 2.1) | the Collapse obeys it; neither carries it on file |
| A3.2 | AXIOM | JUST IS candidate (defines a reading) | no route on file |
| A3.4 | AXIOM | DERIVABLE (momentum from the Collapse and Granularity; "at once" from energy, Document 5) | yes: both (the momentum document) |
| The standing-wave axiom, s = ħ | AXIOM; ħ OBSERVED anchor | JUST IS (registry 3.1 for ħ) | it is Granularity's own axiom |
| GP2, GP3, GP4 | UNTRACED, selected | DERIVABLE (selector, c5) or OBSERVATION decides (R102) | Granularity could carry GP4 (which waves are admissible); no route on file |
| Stationary action gives the motion | IMPORT | IMPORT | no route on file |
| 𝒯 supplied | DEFINITION until c3 | DERIVABLE (c3) | no |
| GP1's geodesic-deviation tide | IMPORT | IMPORT, to be replaced by c3 | no |
| G-2 is the tidal response | DEFINITION | (a definition) | — |
| τ_G is the platform's clock (DT-5) | UNTRACED | DERIVABLE (R097) | no (A3.2) |
| ONE-RATE | a premise | OBSERVATION decides (E4), or DERIVABLE (`units-distance-velocity` a2) | no |
| The receiver carried on the whole's clock | UNTRACED | DERIVABLE candidate (c4) | the Collapse, candidate: registry 2.3 ("carries motion to the next frame") moves a whole's waves together |
| dE = F dx | to derive | DERIVABLE (A3.1 with A3.4) | through momentum (the Collapse and Granularity) |
| The force as −∇U_G | IMPORT | IMPORT; the Collapse's offset (F-4) is the route that would replace it | the Collapse (the offset of its odds) |
| Special relativity at a place | IMPORT, reduced | DERIVABLE candidate (R113, SR-1) | no route on file |
| L10 | UNTRACED | DERIVABLE candidate (Document 5) | no |
| R | HINT | JUST IS candidate (the author: "They just are. Time symmetry") | no |
| H-P | HINT | DERIVABLE candidate | through the matter's waves (b3 of `force-gravity-overlap`); nothing on file |
| G (CODATA 2022), DO-6, OC-25 | OBSERVED | OBSERVATION | — |
| COL G-1 | NOT FIXED | JUST IS candidate (a property of the Collapse) | the Collapse |
| K-G.1, K-G.2 | NOT FIXED | OBSERVATION decides (in part DERIVABLE: the turn J_G) | Granularity |
| Which pairing (OV-0's instance) | not determined | OBSERVATION decides | the Geometry |
| I-gc's other Forms, GB2, the author's words | HINT | — | — |

Unreviewed laws and imports the page rests on: GP2 to GP4 (UNTRACED), the variation as physics (IMPORT), GP1's tide (IMPORT, candidate only), and through Document 6 special relativity at a place (IMPORT, reduced), L10 (UNTRACED), R (HINT), H-P (HINT); ONE-RATE for 3.6; the carriage, the work relation and −∇U_G only behind the HINT GB2.

## Audit of the page's own Lean (BUILD_COMMON_v2, addition 1; by reading, at particle-reconstruction-lean-proofs v1.2.0)

| Lean held by this document | Verdict |
|---|---|
| `receiverAction` (def), `receiver_euler` | ON CHAIN (C1) |
| `receiver_variation` | STEP: `receiver_euler` reaches the equation without it (both call the library's variation); no claim needs the variation formula itself |
| `receiverEnergy` (def), `receiver_energy_power` | ON CHAIN (C2) |
| `waveEnergy_hasDerivAt` | STEP (inside `receiver_energy_power`; general over loop and interval, shared with K_I) |
| `axisQuadratic`, `receiverEnergyAt` (defs), `tidal_differential` | ON CHAIN (C3; c1 uses `axisQuadratic`) |
| `gc_tide_reading_zero` | SPECIFIC (one mode's instantaneous reading); general form c2 (vii) with `tidal_differential`'s zero set |
| `cycle_mean`, `tide_zero_cases` | SPECIFIC (one mode); general form c2 (vii) |
| `tide_reading` | DUPLICATE: `cycle_mean`'s first conjunct is its instance (cs for cos²); one of the two suffices, both SPECIFIC |
| `tide_cycle_mean` | DUPLICATE of `cycle_mean`'s third and fourth conjuncts (the derivative of nν√(1 + λh) and J∂_hω = λE/(2F)) |
| `gc_orientation_ratios` | SPECIFIC (one-axis tide, three angles): an INSTANCE of c1; on chain for the oblique test only until c1 stands |
| `gc_cos_squares` | SPECIFIC (three named angles; serves the toy and the 45° identification; not needed once c1 takes cos²α as a variable) |
| `gc_ratio_30_60` | SPECIFIC (toy, d2) |
| `gc_frequency_families` | ON CHAIN (C6) |
| `carried_residual` | UNUSED by the page's claims (algebra of the HINT GB2; c4 decides) |
| `gDesign`, `g_design_rank` | SPECIFIC (λχ = 1) |
| `g_design_rank_general` | DUPLICATE (`gc_frequency_families` with 3.5's inverse carries G.RANK); also SPECIFIC (rational Λ > 0 only) |
| `stroke_energy_identity`, `IVP.gc_stroke_exists`, `gc_stroke_unique`, `stroke_energy`, `tidal_stroke_goal`, `stroke_series_goal` | SPECIFIC (toys, d2; the general statement is `receiver_energy_power`) |
| `Targets.external_moment_bound_goal` and its pilot closure | SPECIFIC (an expansion that is not exact; leaves, d3) |
| `Pilot.Unfixed.Constants.{aG, vG, κG, lamG}`, `Pilot.Fixes.Constants.{…}_by_candidates`, `Pilot.Needed.Constants.{cG_len, cG_mode, cG_energy, cG_tide}` | ON CHAIN (C6); each an instance of a general register lemma |
| `k_*`, `wc_*`, `n_cG_*` with their `_orth`, `_ok`, `_ne` | STEP (inside the above; could be private) |
| `Pilot.Leaf.P7.O_oblique`, `O_moments_tide` (defs) | ON CHAIN as the definitions of the deciding observations (3.5, 3.12) |

Numbers: ON CHAIN 22 declarations; STEP 2 declarations and one family of helpers; DUPLICATE 3; SPECIFIC 16; UNUSED 1.

## Candidate insights (BUILD_COMMON_v2, addition 2)

1. **One energy law for a carrier whose own amount changes in time.** c4's step 1 (`free_amount_constant_from_conservation` widened to a carrier whose rest amount changes on its own clock) and R090 WORK-MOVING (the moving form of the work step, `force-carrying-excitation`) are the same missing step in two places. Candidate. Would settle: c4 row (step 1).
2. **The tide of the observer on a platform from Document 6 alone.** Probes let go at rest at neighbouring places each have −a (Document 6, 3.5 (iv)); their relative acceleration on the platform's rulers is the derivative of −a along ξ, which is one of the three candidates (C²D²ln f); the observer in free motion differs by the a⊗a/C² term. If so, c3 is a substitution for platforms and needs only the free observer's conversion. Candidate (no derivation made here). Would settle: c3 row (in part).
3. **COL G-1 and K-G.1 may be one choice.** Which reading a collapse keeps on K_G and which cycle the axiom compares on K_G name the same pair (Q_G or E_G/Ω₁). Candidate: the property of the Collapse that fixes the one would fix the other. Would settle: COL G-1 row, K-G.1/K-G.2 row.
4. **U_G and d1.** DERIVE-OVERLAP OV-5 (3) places the part of a receiver's energy that a cross block sets at the receiver's own places; U_G is such a part (F1-G). Candidate: OV-5 applied to F1-G answers where U_G sits. Would settle: the R001 row (2.13 (v)).
5. **A Form that depends on the place is a pairing with M3.** K_G's F_G(x) through B_α is an instance of OV-0's comparison (D3); LF-7 asks for exactly this on K_E ("a Form of K_E that depends on the place through the other charges as K_G's depends on the place through the tide"). Candidate: the pairing type is the general holder of both. Bears on R107, `force-electrostatic-overlap` E-3 (FEO35); none of this page's rows.
6. **DT-5 is one statement for every space** (R097, `object-geometry` a3): DERIVED once there, K_G's a4 is an instance. Status: DERIVABLE, holder named. Would settle: the DT-5 row.
7. **The clock statement's holder** is `object-geometry` c1 (ii) `modal_totals_kept` (R221), not `space-spin` S3: on file, proved in scratch. Would settle: nothing new; corrects the SPEC's citation.
8. **The Kaluza-Klein structure as a test for a5** (NOTES-OVERLAP F6b (vi), IMPORT, a structure to test): K_G's size 2πa_G/√F_G(x) is the analogue of the dilaton φ²(x), which in that structure enters the curvature of M3,1; whether the loop of Figure B changes a clock rate could be tested against it. Candidate, IMPORT. Bears on: the a5 row.

## Object properties (`OBJECT_PROPERTIES.json`, 21 rows)

Collapse 8 (keeps the amount: JUST IS candidate; which K_G reading it keeps: NOT YET UNDERSTOOD; spectator identity and the only continuation: FIXED in the library; at all times: JUST IS candidate; the offset as the force: HINT, F-4 not understood; momentum: DERIVED where it stands; the intrinsic K_G event: set aside). Granularity 5 (s = ħ: JUST IS; the cycle and the admission: NOT YET UNDERSTOOD; no least positive action: DERIVED; the energy domain: NOT YET UNDERSTOOD). Geometry 8 (the Form, the registration, the place-dependent metric, the tide from f and h, the constants, the pairing, the curvature of M3,1 alone, the receiver's clock).

## Rebuilds (BUILD_COMMON_v2, addition 4): the earlier pages against today's carriers

In 7.9 of the page. The summary said more than today's carriers on G (Cavendish; today CODATA 2022), on the comparisons and the alarm (today `pattern-gravitational-coupling`'s), on the worked ratio 7/5 (a toy), and on the tide's form (GP1's import; today owed, c3); it said less on the fall (today from A3, no clock premise), on the unit (today s = ħ) and on the external reading (today exact). The construction page's GP1, GP5, GP6 leave as toys, its moment expansion leaves (d3), and its retired words are replaced. Read: the summary whole; the construction page (2.8 MB) only through the SPEC's PORT list, not opened, to keep the cost down; I-gc not opened (HINT until rebuilt).

## The checks (outputs in `reviews\`)

- `tools\check.py`: PROBLEMS 0 (`CHECKS_check.txt`): 242 public Lean links to 48 declarations, every one at a release tag and opening a line that declares its name (read with `git show`); 22 index-repository links; 0 placeholders; 185 ids, unique, every required id present; E1 to E5 with five parts, part 1 IMPORT, part 3 linked; a hypotheses table in each of 3.1 to 3.12; 0 message numbers; "orthogonal" 0; the brief's words: 0 in our own sentences (left out: the approved summary, listed); the approved summary: 177 stretches found word for word in the published page, and the 4 replacements are exactly the standing exception's.
- `tools\check_quotes.py`: 24 quotations of the author, all found in his archives; 6 quotations of files, all found (`CHECKS_quotes.txt`).
- `project\tools\check_words.py`: 3 hits, all in the author's approved summary ("counted", "count", "counts"; left as written, L14).
- `project\tools\check_numbers.py`: APPROX 0; CHOICE 10, every one in the author's approved summary ("a single dimension", "one value", "two clock premises", "one place", "four still points", "one universal metric"; left as written); VALUE 20, each read: the version label "v0.6" (4); the approved summary's "n = 1, 2, 3, …", "n = 2", "n = 0", the panel labels "n = 1/2/3" and "3.944" (8); equations set to zero, "z_n = 0", "E_n = 0" (4), conditions, not values; I-gc's other Form at r = 0, 1/4, 3/4 and r = 1/2 (3), a HINT describing a candidate Form at the orientations where it agrees or differs; "the derivative at t = 0" of E(T + tH) (1), the definition of a directional derivative. None picks a case in a general statement of ours.
- `project\tools\check_local_links.py`: 141 local links, 260 web links, 0 problems. `check_L.py`: 0 mentions of L as a place; the 5 matches are `→L[ℝ]` in Lean statements and the label "QVET_2 L-1" (`CHECKS_L.md`).
- Rendered in light and dark with headless Edge (36 screenshots in `renders\`), looked at: the top and claim box, E1 to E5, Section 1 with its three pictures drawing (the gallery and the animation draw inside the "s1" block; standalone they do not, since the carried script needs all three), Sections 2 to 7, Figures B and C, Appendices A and C. Fixed after looking: Section 5's status column (the pill ran into the next column), and the SVG text colour rule that would have overridden Figure B's colours.

**Slips to report.** Twice I edited parts with a Python program: once through a shell heredoc (the replacement of "field" in three places; no backslash in the text, the result checked), once from a scratch file (`numfix.py` in the session scratchpad: 33 rewordings of number words, each old text found exactly once). The brief says the file-writing tools; nothing was mangled.

## For the author

This page sets out the gravitational-coupling space as it stands today: a circle of its own whose waves' frequencies change with the tide along one marked direction, by a constant λ_G that nothing yet fixes. The balance of energy holds for every value of λ_G, so the conservation laws neither require it nor rule it out, and equal fall comes from the clocks of space and time, not from this space. Your hint that gravity's overlap "might be in that internal space" is now an allowed instance of the pairing between spaces defined this morning, not fixed, and decided by a receiver turned in a measured tide or by two bodies let go side by side in a varying tide. Your summary is carried word for word; only the "orthogonal" sentence is changed, as you agreed, and every other dated sentence is flagged, not reworded.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

- **Figure A**, for 3.5 (replacing the "to come" box): the squared-frequency ratio Ω²(α)/Ω²(90°) against cos²α on [0, 1]; the lines 1 + Λcos²α for several values of Λ = λ_Gχ, labelled only "Λ > 0", "Λ < 0" (no value claimed), and the flat line Λ = 0 ("λ_G = 0"); marks at cos²α = 1/2 (45°, the oblique test) and 1 (along the axis); inline SVG, light and dark, in the page's classes.
- After the derivations (a1): the Lean drafts of c1 and of c2 (vi), (vii) from their cards (pure mathematics; no general relativity; against no textbook physics).
- After c1 and c2: the docstring re-points of a7 (`gc_orientation_ratios` and the one-mode statements as "Instance of"; `g_design_rank_general` marked superseded).

## Tokens

Roughly: about 260 000 tokens of context at the end of the run (the briefs and rules, the SPEC, NOTES-OVERLAP and DERIVE-OVERLAP in their named parts, the summary whole, CENTRAL_INSIGHTS and the register by search, Document 6's named items, the cited Lean statements at their tags, the model page's parts and tools), and about 95 000 tokens written (twelve parts, two figures, four programs, the two JSON files, this hand-back). No sub-agents.
