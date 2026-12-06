# BUILD-particle-photon · hand-back (build wave 7, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:06 PST, written 14:33 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E1 to E3: light's path, the source as one number, one causal boundary for every observer; gravity and light are kept to the clocks and the rulers, and nothing on the page is a force on light). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\particle-photon\particle-photon.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C11; header; the block on established physics, E1 to E6; Sections 1 to 7, Section 7 in ten parts; Appendices A to C; five pictures, two animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the photon is written as an instance of `build_particle` (the instance whose seven cells are all empty). No proof of any kind was written (the author's hold, msg_1449). `OPEN_PROOFS.json` (33 rows, 21 with a register id) and `OBJECT_PROPERTIES.json` (35 rows) written by `tools\make_json.py`. Every check run and every hit read (below); rendered in light and dark with headless Edge (26 shots) and looked at. No sub-agent; no file outside `docs\particle-photon\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-photon\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The photon**, kept.
- Working title, the SPEC's Part F word for word: *The Photon as One Observed Whole: When No Entry Among Its Stores Is Negative, Every Store That Moves With Light Is Empty on All Seven Internal Spaces, So Its Readings Lie on M3,1: Momentum of Size H/C and No Rest Energy, Two Directions Across the Ray That Return After One Turn, Its Energy and Frequency in A's Units the Same at Every Place Along a Ray of an Arrangement That Does Not Change in Time, a Causal Boundary of Each Observer That Its Energy Does Not Enter, and Its Own Antiparticle.* Each clause has its carrier: the empty stores, C1 (`rest_invariant_superadditive`, checked draft) with `photon_empty` (public) and G-c's zero kernel, on NONNEG-BIND (UNTRACED, named in the title); |P| = H/C, `photon_momentum`; the plane, card c2 (pure mathematics, to freeze); the ray, Document 6, 3.5 (iii) (`light_signal_time`, `ray_frequency_from_crests`, public, REV-13), which needs no hint for the energy and frequency; the boundary, Document 10 (`own_length_surface_of_every_observer`, `merge_of_own_surfaces`, `own_surfaces_one_iff_fdr_zero`, `registration_edge_of_every_observer`, public); the antiparticle, `attr-antiparticle` C1 at the empty tuple. "Reconstructed" would claim more (the construction has named gaps; light's Form, whole unit and Collapse are not on file); the path (needs R, HINT) and E = hν (n2) stay out of the title. Nothing stronger is carried.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the photon = W := every light preparation substituted into `build_particle`; its export on M³ + M¹ | `build_particle` (checked draft, GAPs; R441); the M³ + M¹ export on the card, not in the draft (R702); card c1 to come |
| C1 | census cells as constraints; an upper limit admitted with no test; a charge limit admitted ⟺ some whole m with \|m\| < u; CEN-0001's cells | `Certifies`, `admitted_every_value`, `alarm_iff`, `energyUpper_admitted`, `neutral_window` (patterns root, not public); 8 certificates of edition 3 (the build checks the same 8 at the same lines in editions 1 and 2); the J routing: `pattern-spin` a3 (to apply) |
| C2 | every store moving with light has zero rest energy; zero energy = empty wave where every ω > 0 | C1 `rest_invariant_superadditive` (checked draft, AGREE); `photon_empty` (public, no review on file); G-c (`object-geometry` c3, drafted, checked) with `inertia_zero_iff`, `zero_of_energy_zero` (public), `photonZeroWave` (patterns root); C2 as one statement TO COME at `attr-amount-of-energy` (step (4) a GAP); `signed_binding` shows the need for NONNEG-BIND; `wave_exists_iff_int` at J = 0 |
| C3 | \|P\| = H/C; held light adds U/C² | `photon_momentum`; `energy_function`, `work_identity` (public, review pending); instances `light_box_momentum`, `light_box_inertia` |
| C4 | Π_n rank 2, circular values return after 2π; spin space holds no light; exactly two is a constraint | card c2 (to freeze); `space-spin` 3.4; `photon_excludes_internal_spin` (instance of C2); `existing_readings_carry_iff` (checked draft) |
| C5 | f·H, f·ν the same along a ray; ν_Q/ν_P = Γ; A's time; with R a null straightest path | Document 6, 3.5 (iii); `light_signal_time`, `ray_frequency_from_crests` (REV-13), `light_path`, `free_path` (REV-10); instance `roundStar_light_path` |
| C6 | own surface at a finite value of ∫f·dr; one surface ⟺ ∫f·dr = 0; edge W/C² ≤ ln(E₀/ε); E₀ only in the edge | `own_length_surface_of_every_observer`, `registration_edge_of_every_observer` (REV-10); `merge_of_own_surfaces`, `own_surfaces_one_iff_fdr_zero` (REV-14); beside them JOIN-1 `join_of_own_surface_and_registration_edge` (frozen, proved in scratch) |
| C7 | E = ωQ; E = nsω for a spin packet on every clock; H/ν the same along a ray; one ratio at a place ⟺ λ = 1; h exact | G-c; `object-granularity` 3.6; `planck_fixes_scale` (SR-L26), `scale_closed_by_unmarked` (SR-L25, on S-I); AN-1. Stops at n2 |
| C8 | the reversal's image of light is light; light-only outputs need empty incoming amplitude | `reverse`, `charge_odd`, `stores_even` (reviewed, not public), by substitution; `light_label_every_frame`; `ratio_and_no_preference_give_odd` |
| C9 | totals kept across collapses (on HOLD); emission and capture energies by substitution; one arm conditional | card c5 = X-2 at `force-carrying-excitation` (to come; R108); `collapse_keeps_of_conservation`; III-59; (55), (56) conditional (X-24 NOT FIXED) |
| C10 | T = a(I − nnᵀ) + d[n]ₓ, even under exchange | card c3 (to freeze), its step 1 `rotation_invariant_arrays`; EX-P05, EX-P06 |
| C11 | a light total has no daughter with positive rest energy; stability as D-2's instance | C1 (iii); `bsm-new-particles` 3.7 (iv); `stable_iff_no_separating_option` (checked draft) |
| E1 to E6 | null geodesics as a postulate; one number for the source; one causal boundary for every observer (the part in focus); light's energy in the electromagnetic stress-energy; J = 1 as a spin of the particle; E = hν from quantised modes | as C5; Document 6 3.6 (a); as C6; C2 with G-c; c2 with `space-spin` 3.4; C7 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at the carrier's present strength:

1. **Numbering.** The SPEC's 2.1 is split into the page's 2.1 (the census row) and 2.2 (the empty stores); the SPEC's 2.k is the page's 2.(k+1) for k = 2 to 10; its 2.11 (what is not yet understood) is 7.3. So 2.k, 3.k, 4.k, 5.k are one point.
2. **Part I's Lean is public now.** The SPEC writes `light_signal_time`, `ray_frequency_from_crests`, `merge_of_own_surfaces` and `roundStar_light_path` as "built, not yet public"; the local clone of `lean-proofs` at tag gr-site-v2.26.0 holds all four (checked with `git show` at the tag), the first two reviewed (REV-13), the merge reviewed (REV-14, as `unify-gravity`'s build records it), and `own_surfaces_one_iff_fdr_zero` (M6) is public beside it. Stronger. The published Documents 6 and 10 still read "not yet public" (for the next release).
3. **NU-1 (n7) narrowed.** JOIN-1, `join_of_own_surface_and_registration_edge` (gr-doc10, frozen 06:38 PST, proved in scratch), states where two threshold surfaces of one observer meet, for every set of observers; the page cites it and says that the physics that would make the own surface and the edge one statement waits on ε (R675) and the caps (R056). More than the SPEC; n7 stays not yet understood.
4. **"Which surface causal boundary names" (the SPEC's NU-9).** Document 10's local copy numbers it otherwise (its NU-9 is the arrangement that changes in time); the page cites L11 and Document 10, 3.5 (iii) for it. Same content.
5. **The antiparticle's labels.** The SPEC's `attr-antiparticle` E1, E7, E8 are that page's groups of existing Lean; the page cites its claims C1, C7, C8 and the statements by name.
6. **C0's export on M³ + M¹.** Stated as on `build_particle`'s card and not yet in its checked draft (R702); the SPEC's H-1 says "applied" to the card, which is the same.
7. **The J cell.** The SPEC says the spin cell is "routed by `pattern-spin` a3 ... NO-READING on K_S"; the page says the certificates of editions 1 to 3 certify it admitted and the routing is to apply at edition 5 (it is `pattern-spin`'s list (a) item). Same content, stated at today's data.
8. **The ph1 check** (CHECK_ph1.md, RECHECK_ph1.md) was not found under the folders searched (patterns reports, `wf`, design-engine at depth 4); its M5 sentence and its verdict on polarisation are quoted from the SPEC, and the page says so ("as the specification quotes it").
9. **Einstein's line in E2:** the exact words "für eine erste Näherung" are 1915a (p. 835); the page quotes the 1916 § 21 heading, "Newtons Theorie als erste Näherung" (pp. 816 to 818), which `doc3\EXHIBIT.md` holds.
10. **The earlier page's §9 sentence** (with the word the list forbids for a moving pattern) is not quoted; the page says the earlier page said the same in its section 9.
11. **Worked examples:** none shown (the 589 nm values, the bending series, III-57's ratios, c1's substitution wait for the author's yes by name). Document 9's `roundStar_light_path` is cited as an instance, its numbers not printed.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 33 rows)

This page: PPH01 c1 `photon_instance` (after `build_particle`; a worked example: the author's yes by name); PPH02 c2 `transverse_plane` (R702) and PPH03 c3 `direction_free_pair_even` (R560), pure mathematics to freeze after the hold, with PPH04 their physics derivations; PPH28 the J routing at edition 5; PPH29 the observations at full precision (a4). Held elsewhere: C1's freeze (R627) and C2 with its step (4) (R628), `attr-amount-of-energy`; NONNEG-BIND (R505); A3-M (central insight 14); `build_particle` (R441) and X-g (R436); light's Form, n1 (R681) with the author's A4 (R037); light's whole unit, n2 (R050; R636); light's Collapse, n3 (`object-collapse`); the overlap with charge, n4 (R107); EX-P05 (R431), EX-P06 (R556); changing arrangements, n6 (Part I); the surface and the edge, n7 (R168) with ε (R675); a collinear option, n8; X-2 (R108) and Q-6 (R679); D-2 (R224) and OCCUPY (R099); L10; R; S-I (R577); light's encounters (R635); the move of `photonZeroWave` and the "Instance of" docstrings.

## Every premise the page uses, labelled (the author's request of 6 December: none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2 and the Geometry's compact line | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 ("no finer than an internal space") makes the basis physics |
| The standing-wave axiom; C-LIFT | JUST IS candidate (AXIOM) | Granularity: it is Granularity's test |
| TRIP-PHASE | DERIVABLE (UNTRACED, R426) | Granularity with the Geometry's turn |
| A3.1 to A3.4; A3 item 5 | JUST IS candidates (AXIOM) | The Collapse obeys them (registry 2.1); item 5 carried by `collapse_keeps_of_conservation` |
| SA-5 per store (A3-M) | DERIVABLE (UNTRACED; insight 14) | The Collapse and Granularity: momentum comes from them (C16, C17) |
| SA-6 with O-LIGHT | DEFINITION with OBSERVATION | No route on file (Y58, a JUST IS candidate for the reading) |
| Light's H = C‖P‖ | OBSERVATION (through IMPORT conversions) | No |
| NONNEG-BIND | JUST IS candidate / DERIVABLE (UNTRACED, R505) | The Collapse: what a collapse leaves in each store (C30, C31); Granularity: whether a store of zero or negative own energy is admitted (G39) |
| Each Form's positive frequencies | DERIVABLE (UNTRACED; G-c says true on the seven Forms, the spin space's winding 0 apart) | Granularity (S-POS, G19) |
| The census row, its labels; correction 11 | OBSERVATION; classifications IMPORT; decided on file | No |
| The spin Form A1 to A3, S-POS | DERIVABLE (UNTRACED) | Granularity (G19) |
| PH-P07, PH-P08 (the transverse restriction) | IMPORT (comparison only; a constraint) | Granularity could exclude a third value if a pattern whose turn about its own ray reads zero carries no whole action (candidate 2 below) |
| L10 | DERIVABLE (UNTRACED) | No route on file |
| R (a free path reversed is a free path) | HINT; DERIVABLE candidate | The Collapse: every change at once, no drive between collapses (C04, C06) are the nearest |
| ā·R² = G𝓜/f (from H-P) | DERIVED from HINT and OBSERVATION | No |
| ε (D8) | JUST IS candidate (R675) | Granularity and the Collapse together (G44, C58), anchored by Planck's constant |
| The own surface read as the causal boundary | HINT (L11) | No |
| N9, N19, PH-P09 (light's Form and whole unit) | DERIVABLE (UNTRACED) | Granularity for the whole unit (G38) |
| S-I | JUST IS candidate (R577) | No |
| AN-1, AN-2 | OBSERVATION (SI definitions, anchors) | Granularity holds s = ħ (registry 3.1); C is registry 3.2 |
| AS-P03 to AS-P09 | DERIVABLE (UNTRACED) | The Geometry of each space |
| P2 of TPP-1 | IMPORT | No |
| HOLD | HYPOTHESIS (R108; C38) | The Collapse and Granularity: whether they carry "at once" without it (central insight 3) |
| ROLLS-OCCUR | JUST IS candidate (registry 2.1) | The Collapse (C03) |
| Light's Collapse of the form (55), (56) | JUST IS candidate / OBSERVATION decides (X-24) | The Collapse (C35) |
| EX-P05, EX-P06 | DERIVABLE (UNTRACED) | Granularity (G18); the Collapse (C52) |
| OCCUPY | DERIVABLE (UNTRACED, R099) | The Collapse and Granularity (C10, C32) |
| The premises of E1 to E6 | IMPORT (comparison only) | — |

Unreviewed laws and imports the results rest on: A3-M and NONNEG-BIND (3.2, 3.3); L10, R and SA-6 (3.5); PH-P07 (the number of values across the ray, 3.4). Law list on the page (7.5).

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the photon | Verdict |
|---|---|
| `r0001_*` of edition 3 (8) | ON CHAIN (C1's instance: constraints; general form on file) |
| the same 8 in editions 1 and 2 (16) | DUPLICATE (same statements, same lines) |
| `r0001_spin` | ON CHAIN until the routing; re-decided at edition 5 |
| `photon_empty` | ON CHAIN (C2's last step; general in content, a particle's name) |
| `photon_excludes_internal_spin` | DUPLICATE once C2 exists |
| `photonZeroWave` | ON CHAIN; to move to `space-charge` without "photon" |
| `photon_momentum` (LI-1) | ON CHAIN (general) |
| `light_box_momentum`, `light_box_inertia` (LI-2, LI-3) | SPECIFIC (instances; general form C1 with SR-L12, SR-L14) |
| `rotation_invariant_arrays` | STEP (inside card c3) |
| `ratio_and_no_preference_give_odd` | ON CHAIN (held by `attr-antiparticle` C8) |

Numbers: 32 statements; ON CHAIN 12, STEP 1, DUPLICATE 17, SPECIFIC 2, UNUSED 0. Statements held elsewhere and called are audited by their holders. Nothing removed.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **C2's step (4) may need only a weaker conclusion.** C2's Form hypothesis is G-c's positive lower bound on the frequencies, which `object-geometry` states true on the seven Forms, the spin space's constant mode of winding 0 apart; that mode has zero frequency and zero action (attr-exclusion 3.6; `space-spin` S2 (iv): Φ constant, Q = S = 0). For light the page needs "every cell carries no reading", which the winding-0 mode meets even when occupied; "empty" there is G39's open question (R637 ZERO-STORE). If C2's conclusion is stated as "no energy and no reading on every space; empty where every frequency is positive", its step (4) closes on what is on file. Status: candidate (by reading). Rows: PPH06 (R628), R637.
2. **A route to "exactly two values" through Granularity.** The third value would lie along the ray, where every turn about the ray leaves it unchanged (R_n(α)n = n), so its reading along the ray is zero. G41 (a direction-free free wave carries no action, on the free spin fibre, DERIVED in scratch) is the nearest statement on file, for invariance under every rotation, not turns about one axis. If Granularity admits no moving pattern of positive action whose turn about its own ray reads zero, the transverse restriction (PH-P07, IMPORT) becomes derived. Status: candidate. Rows: PPH11 (R681).
3. **Light's whole unit needs asking once.** Along a ray f·H and f·ν are the same at every place (Document 6, 3.5 (iii)), so Q = H/ω is the same at every place; at one place it is the same for every observer when λ = 1 (SR-L25, SR-L26), and action is the same on every clock (central insight 30). So if one emitted amount of light is a whole number of s at one place for one observer, it is so along its whole ray for every observer: n2 is one question, not one per place and observer. Status: DERIVED by substitution (the carriers named). Rows: PPH12 (R050), R636.
4. **Part I's Lean status lags in the published pages and in the SPECs.** At tag gr-site-v2.26.0 the clone holds `light_signal_time`, `ray_frequency_from_crests`, `merge_of_own_surfaces`, `own_surfaces_one_iff_fdr_zero`, `roundStar_light_path` and `registration_edge_of_every_observer`; Documents 6 and 10 and this SPEC still say "not yet public". One status table for Part I's Lean at the tag would settle every such line. Status: DERIVED by reading (git at the tag). Rows: none open (the next-release list).
5. **Particle names on general statements.** `photon_empty` (every H, C, p, e), `photonZeroWave` (the electric line for every α, v, L) and `photon_excludes_internal_spin` are general in content under the photon's name; on placement after the hold they would take general names, the photon becoming an instance by docstring. The same pattern as central insight 28 for the quark pages. Status: candidate. Rows: PPH31, PPH32.
6. **Already on file, cited, not new:** central insights 2 (each observer's own boundary: 3.6), 5 (one unit, s = ħ), 6 (the Collapse out of scope: 3.9), 10 (X-g), 12 (the floor; G-c's zero kernel is its zero end), 14 (A3-M under C2), 22 (EX-P05), 23 (Granularity fixes E/ω: 3.7), 29 (ε: the registration edge), 30 (action the same on every clock), 37 (`build_particle` closes when 9, 10, 13 close).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 35 rows: Collapse 11 (workings out of scope, JUST IS; keeps every total, DERIVED; ROLLS-OCCUR, JUST IS candidate; light label in every frame, DERIVED; light's absorber classes and one arm, NOT YET UNDERSTOOD; HOLD, a HYPOTHESIS; stability by totals, DERIVED in scratch; OCCUPY, NOT YET UNDERSTOOD; one sector per kind, NOT YET UNDERSTOOD; the floor ε, JUST IS candidate; A3-M, NOT YET UNDERSTOOD); Granularity 9; Geometry 15; each with its ledger row (the field is named `ledger` as in the model's JSON, for the merge). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

The earlier page is "Photon polarization, spin and zero rest energy" (the Attributes series, v2.6.0; `general-relativity\Attributes\The-Photon\The-Photon.md`, read in part: its abstract, scope, observation table, §18, §19). No approved prose of the author for it (the SPEC's search: none); its author's quotations are HINTs and two are used. More on the earlier page than today's carriers: every co-moving store empty as one statement (today C1 with `photon_empty`, C2 to come); its boxed E = hν, |P| = hν/c, S = σħ (today the chain of 3.7, stopping at n2); "Fizeau anchors c" (today C is AN-2's, exact). Less on the earlier page: the shift and the ray (its PH-E6, one body's exterior with a dropped remainder: gates G3, G4; today Document 6, 3.5 (iii) for every arrangement that does not change in time); the causal boundary (today Document 10); held light (today every speed). Retired: the FC05 channel, the second paper as a carrier, "The Photon and the End of the Rainbow" (not a source). Words: C for c; observers on a platform; the causal boundary of a named observer; no force on light; the angle between spaces not yet defined. Nothing published changes here.

## The checks (outputs in `reviews\BUILD-particle-photon_work\`)

- `tools\build.py` (`CHECKS_build.txt`): 49 declarations resolved at their lines in four roots; the 8 certificates of edition 3 identical, line for line, in editions 1 and 2; drift between each public clone and its local build root (gemini for `lean-proofs`, patterns for the other): none.
- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 140 public Lean links, each at a declaration line at its tag (two repositories); 73 index-repository links, all present; 137 ids unique, every required id present; E1 to E6 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.11; 0 message numbers; the brief's words 0 in our own sentences (reported apart: "event horizon" twice and "mass" once inside the author's quoted words; "count" once in Appendix C's Lean text; seven "agree" inside review verdicts and one plain sentence; "hν/c" twice inside the earlier page's quoted box).
- `tools\check_quotes.py`: 14 quotations of the author, all found in his archives; 13 quotations of files (the approved IN2 cell, the census row's labels, Documents 6 and 10, the Pilot target, the SPEC's ph1 lines, Einstein's § 21 heading), all found (`CHECKS_quotes.txt`).
- `project\tools\check_words.py` on the page and the two JSON files: page 0 in our own sentences (1 in a Lean name: `count`); `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json` 36, all the field name `ledger` and its one description (the model's schema, kept for the merge).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 58, VALUE 9; every hit read. CHOICE: "two observers", "one surface", "one place" inside ∀ statements (every pair, every place); "one metric", "one observer's number", "one body" on the comparison side or describing the earlier page's specific case (the gate's allowed reason: it names the general case); "two values", "two circular values" (rank 2 of the plane, the mathematics' own, on the allowed three distance coordinates); "nine internal dimensions" (the approved line); "one whole amount in one arm" (the statement's own form, conditional); "three places", "one arrangement" (drawing labels); "one round star" (Document 9's instance named as such); "two observers" in Beth's source description. VALUE: h exact (AN-1); k = 1 (the occupied winding, a drawing label); Π_n n = 0, rank 2, T(n)n = 0 (mathematics); e = 0 (a Lean conclusion). None picks a case for a general statement.
- `project\tools\check_L.py`: REGION 5, all beside the no-difference text; FORMULA 15 and OTHER 21: the census's limit flag "[L]", the electric line's length in `photonZeroWave`, Document 9's `roundStar_light_path` (an instance; its note and Section 6 say there is no difference between inside and outside L), and Lean's `→L[ℝ]`.
- `project\tools\check_local_links.py`: 144 local links, 152 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 13 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 1 to 5, Section 5 (dark). Fixed after looking: Picture 5's formula overlapped the dip curve (moved above it). Pictures 2 and 3 are animated (SMIL); headless renders show their first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

(1) c2 `transverse_plane` and c3 `direction_free_pair_even` (pure mathematics, frozen first; after the hold), with their physics derivations (a9). (2) a1: the census row CEN-0001 at edition 5's labels by script (data). (3) a4: the observations of 7.6 (Fresnel and Arago, Beth, Millikan, Compton, Grangier–Roger–Aspect, Hong–Ou–Mandel, Pound–Rebka, the 1919 plates, Fermi's GRB 090510, the light–hadron rows) read at their sources with every printed digit and uncertainty (sources). (4) The pictures, if the controller wants them redrawn (a10). None touches general relativity or goes against textbook physics; 3.5, 3.6 and E1 to E3 stay Claude's.

## For the author

This page builds the photon the way the other particles are built, and it turns out to be the simplest case: light is the one observed whole with no wave on any of the seven internal spaces, as your hint of 27 November expected, because every store moving with it has zero rest energy (one named premise: no store holds a negative entry). So everything that makes light light is on space and time: its momentum, energy over C; its two polarisations, the two directions across its ray; its energy and frequency along a ray, fixed in the far observer's units, so gravity acts only through the clocks and rulers; and each observer's causal boundary, which the light's energy does not enter, as you said on 22 November. What stays open: why light uses exactly two directions, what makes each amount of light whole (the root of E = hν), and light's Collapse. Nothing new to ask you; A4 stands as already asked.

## Tokens

As best I can tell: about 330 000 tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs' T7 and standing additions, PROOF_GATE, GR_PROMPT, the template, BUILD-DOC11, the SPEC whole, the electron's hand-back and its parts and tools, the three other hand-backs' candidate insights, central insights v0.4 in part, the register, FROZEN.json and the ledgers by search and script, the attr-amount-of-energy, object-geometry, object-granularity, attr-antiparticle, attr-exclusion and attr-handedness pages at the places cited, Documents 6 and 10 at their ids, the census row by script, the Lean at its lines, the earlier Photon page in part, the renders looked at), and about 120 000 written (twelve parts and five pictures, five adapted programs and one new one, the two JSON files, this report). No sub-agent.

## Files

- The page: `particle-photon.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_*.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `pagetext.py` (the electron's, unchanged), `make_json.py`.
- `reviews\BUILD-particle-photon_work\`: `CHECKS_build.txt`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `CHECKS_render.txt`, `renders\`.
