# BUILD-quark-top · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 13:27 PST, written 13:57 PST (by `date`). THEORY_COMMON read (sections 2a to 8); PROOF_GATE read (the logic and G1 to G10); GR_PROMPT.md read (sections 1 to 4; the page touches general relativity through E7 to E11 only). The page `docs\quark-top\quark-top.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C6; header; the block on established physics, E1 to E11; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (22 rows) and `OBJECT_PROPERTIES.json` (18 rows) written by `tools\write_lists.py`. All checks run and read; rendered in light and dark (32 screenshots in `renders\`) and looked at. No sub-agents; no proof of any kind written (msg_1449). NEXT: the independent review (T8); the wave pass (merge of the two JSON files; the candidate insights below).

Paths are under `TR\docs\quark-top\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The top quark**, kept.
- Working title (subtitle), the SPEC's word for word: *The Top Quark as a +2/3 Share Inside a Whole Standing Wave on the Seven Internal Spaces, and the Anti-Top.* Why that strong: T-V1 (`Quarks.Top.Export.Lemma.top`, proved) reads +2/3 on the share mode; `Top.Electric.Lemma.embedded` places ±2/3 in a two-band whole of every integer charge m; `bare` shows ±2/3 is no whole value; T-V2 (`antitop`) reads −2/3 under S4. The up's title can name a Fourier component of an admitted, observed whole; the top's cannot: no classified whole holds a top (T-ZERO), so its wholes are the complete CDF and DØ production events and the integral electric embeddings, and the identification stops at the parent identifications. "Particle", "rest energy" or "measured charge" would claim more: the 2/3 is a preparation datum no route on file derives for the top (state box of the page).

## Each claim with its carriers (claim box C1 to C6)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 (T-V1) | for every n ≥ 1, J, φ, τ the circular component reads J and n\|J\| (model units); the share is its instance at n = 1, J = 2/3: J = 2/3, E = 2/3; the sine transform returns each band for every finite set of positive modes | `Up.Electric.Lemma.circle_readings`, `sine_coeff` (PROVED, PUBLIC v1.2.0); `Top.Export.Lemma.top`, `Top.Wholes.Lemma.projected` (PROVED, NOT PUBLIC; QS-17 T-V1 closed by name; kernel replay 0 rejected); the 2/3 entered as `signedFirst` (TYPE-EXTENSION, IMPORT); electric P1 to P6 UNTRACED |
| C2 | for each sign, every integer m, all phases: the two-band whole (±2/3, m ∓ 2/3) reads m and \|±2/3\| + 2\|m ∓ 2/3\| | `Top.Electric.Lemma.embedded` (NOT PUBLIC); each band an instance of `circle_readings`; the statement over every finite set of modes owed at `space-charge` c6 (R463) |
| C3 | for each sign no integer is ±2/3; WholeTurn s Q ⟺ Q ∈ sℤ; so on the axiom (AXIOM), e = κ_Q s_* (m = 1; UNTRACED / IMPORT, two holders) and D-SPACE a lone share fails (e^{±4πi/3} ≠ 1); D-JOINT not yet understood; the isolated-third yield zero at every exposure on CU-P11's domain (III-31) | `bare` (NOT PUBLIC); `wholeTurn_iff`, `wave_exists_iff_wholeTurn`, the up's `separated_return_closed`, `fractional_product_excluded_closed` (PUBLIC) |
| C4 (T-ZERO) | on each of the 41 wholes D_h = 0 and T = 0 (BN-E01, IMPORT; a definition in Lean), so D_h + aT = D_h for every a: the coefficient of topness unread | `Top.Wholes.Closed.zero_column`, `real_coefficient` (NOT PUBLIC); the library's `Patterns.Finite.Roster.classified_residual` (PUBLIC) for the residual |
| C5 | for every a, b > 0, p, z: ab ≤ √(a²+p²)√(b²+z²) − pz, equality ⟺ z = pb/a; each sign's lepton-energy endpoints (H_W H*_ℓ ∓ p_W p*_ℓ)/D_W and the interval filled, on RP premise 2 and the chain (IMPORT, inside the definitions, card c6); in one bin the signs return ⟺ 1 − r₊ − r₋ ≠ 0; unresolved at zero determinant; the unsigned total kept; equal responses drop the pairing shares | `recoil_minimum`, `two_recoils`, `signed_intervals`, `interval_filled`, `signed_inverse`, `unresolved_signs`, `unsigned_total`, `pairing_inclusive` (all NOT PUBLIC; T-ENDS closed by name) |
| C6 (T-V2) | for every θ the reversal (D_θ, colour reflected or left, receiver negated) returns on a second application, reverses every circulation, keeps every energy; the share reads −2/3; κ = −1 (S4), −1 (x ↦ ix), i (joint clock) on every Cauchy datum; the marked profiles overlap cos δ, the continued cross-overlap i cos δ, every δ; which reading is physical not yet understood | the down's `column_twice`, `both_columns`, `signed_pair`, `reading_S4` (every θ; NOT PUBLIC); `Top.Export.Lemma.antitop`, `share_S4`, `share_real`, `share_joint`; `Top.Colour.Lemma.marks`, `continued_overlap`; `Top.Anti.Closed.real_clock`, `joint_clock`, `hermitian_clock` (calls of the down's) |

Points 2.1 to 2.10 map to 3.1 to 3.10; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. The differences from the SPEC, each at the carrier's exact strength:

1. **A5.** The SPEC (aligned 5 December 21:19) lists A5 as asked here; the up's SPEC, aligned later (SERIES-ALIGN-2, 22:04), holds A5 at `pattern-spin`. The page follows the later alignment (as `quark-bottom` did): A5 is cited with what the top's files add, not asked again.
2. **The θ = 0 statements** (T-REV, T-PAIR, T-READ and `column_twice`, `extra_projection`): the SPEC's gate counts them GENERAL; the page cites the down's every-θ statements as the general carriers and shows the top's as their θ = 0 instances (a stronger carrier cited; the bottom page did the same).
3. **The sign-row lemmas** (`signed_inverse`, `unresolved_signs`, `unsigned_total`) and `two_recoils`: the SPEC's gate counts them GENERAL; by the SPEC's own card c5 (ii) the general form (every response matrix) is owed, so the Lean audit below calls them SPECIFIC. Section 5 keeps the SPEC's class. `two_recoils` is not named in the SPEC; the page cites it for III-27's statement that two invisible objects leave the split of the recoil free.
4. **Added observations** (list (a) a8 asks for every printed digit): the database's full values beside each printed listing value; the CDF 2013 and DØ 2014 primary readings with their packet labels; and one node the SPEC does not name, Q007CPT (the difference of the top's and the antitop's rest energies, "-0.15+-0.20" GeV, 8 measurements), carried as IMPORT, comparison only, because no label is assigned to it on file (E6, 7.5). For the library: this node is the kind of observation the SPEC's CPT row names as deciding; its label is the author's or the census's to assign.
5. **Approved prose.** PORT 1 says nothing approved exists for this document (searched); the page copies the electric Patterns page's row "The pattern" word for word, marked, as `quark-attributes` and `quark-bottom` do (it names the twelve quark rows as assignments).
6. **The block on established physics** has eleven entries where the SPEC's table has seven rows: the up's rows that the SPEC cites ("as up") are written out (confinement, additive spin), and the receipt's GR-CONSERVATION-DEF entry is E11.
7. **e = κ_Q s_\*.** III-33 and the Lean say UNTRACED (the verdicts "conditional on CU-P11 and" it); the up's PORT 6 labels the identification IMPORT. Both cited, none chosen.

## The owed items, each with its holder (22 rows of OPEN_PROOFS.json)

c1 GENERAL-MOVE, c2 RELABEL, c3 KERNEL (the replay of `Quarks.Up.Constants`, `Quarks.Up.Electric`, `Quarks.Down.Anti` first), c5 (ii) WIDEN the sign inversion, c6 T-ENDS RESTATED (this document); c4 ANCHORS (held by the up's c5 and `lib-anchors` c1); c5 (i) T-ZERO over the census's column (R655); c7 THE INSTANCE (R441, waits on `build-particle-overview` c1); c8 `Quarks.All.Table` (R461, the up's c8); the top's +2/3 and the charge-separated samples (R462; an observation decides); c9 THIRDS (R453, the up's c9); which m (R454); the selection of the top's flavour sector (no row; beside R487); X-g, the restrictions and ownership map, and the conversion of 127/24 (R436, `particle-standing-waves`); R-PROBE (Collapse entry C29); TRIP-DOMAIN (R053, `attr-standing-waves` C3; EP-12); the production measure and the parent's history, survival and branch fractions (`collapse-decay`; beside R255, R557); which reversal reading and which colour operation (R460; decoders R615); SHARES and AS-P11 (R456); the general form of `embedded` (R463, `space-charge` c6); the up's other 3.5 statements (c1's check); F_z through the offset and A3-M (R022).

## Every premise the page uses, labelled for the author's question of 6 December

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| A2, seven spaces | AXIOM (assumption) | JUST IS (registry 1.1 to 1.7) | the Collapse: registry 2.2 ("no finer than an internal space") is where the basis becomes physics |
| The standing-wave axiom (CU-P11's whole-turn clause; TRIP-PHASE) | AXIOM | JUST IS as it stands; DERIVABLE candidate (the author: provable "with geometry") | Granularity is this test (central insight 5) |
| A3.1, A3.2, A3.4; A3 item 5 | AXIOM | JUST IS candidates; item 5's form DERIVED (`collapse_keeps_of_conservation`) | the Collapse obeys item 5 (registry 2.1); A3.4's at-once with the Collapse's common-time update |
| Electric P1 to P6 | UNTRACED | DERIVABLE candidate (SEL-01: sufficient, not unique) | no route on file; the Geometry's electric Form |
| q_t = q_u (TYPE-EXTENSION) | IMPORT | IMPORT; OBSERVATION could fix (charge-separated samples) | Granularity (the joint closing, c9) with a flavour selection could carry the derivation; no route on file |
| The flavour index chosen in the preparation | UNTRACED (a preparation choice) | DERIVABLE candidate, or OBSERVATION | Granularity (admission on K_F) and the Collapse (which flavour reading a collapse keeps, R487) |
| AS-P11; the physical reading of 𝒞 | UNTRACED | JUST IS candidate or DERIVABLE | the Collapse (what a tagging registers, C29) |
| The roster's classifications; BN-E01's zero topness | IMPORT | IMPORT | no |
| e = κ_Q s_* (m = 1) | UNTRACED / IMPORT (two holders) | DERIVABLE (the electric Form's least return) | Granularity (the least return) with the Geometry |
| D-SPACE | not chosen | JUST IS candidate, or OBSERVATION decides | Granularity (TRIP-DOMAIN) and the Collapse (registry 2.2) |
| The registered preparation (one support at X = 0, phase, radii) | UNTRACED as a particle property | OBSERVATION (an apparatus choice) | the Collapse (the history set, X-g) for the identification |
| Each wave keeps the whole's clock | DERIVED (definition) | DERIVABLE (done) | no |
| CC-P01 to P04; flavour P1 to P6; spin A1 to A3, M1 | UNTRACED | DERIVABLE candidates | Granularity (the flavour closing; the doublet's whole turns) |
| C-LIFT | AXIOM | JUST IS | Granularity |
| IP1 to IP3, GP2 to GP6 | UNTRACED; IP3 IMPORT | DERIVABLE / IMPORT | momentum from the Collapse and Granularity (A3-M, not yet traced) |
| Special relativity at a place (the fall) | IMPORT, reduced | IMPORT | no |
| EQP1 to EQP6; EC-canonical | UNTRACED; IMPORT | DERIVABLE / IMPORT | the force as the offset of the Collapse's odds (central insight 4) |
| RP premise 2 and the closed balance (T-ENDS) | IMPORT (OP-G2) | IMPORT | the momentum part by A3-M (the Collapse and Granularity); the energy–momentum relation: no route on file |
| The chain t → bW → bℓν, its rest energies | IMPORT | IMPORT (comparison only) | the Collapse's daughters (R557) would replace it; not on file |
| One invisible object carries the transverse imbalance | a hypothesis of III-27's reduction | OBSERVATION (an analysis choice) | no |
| ChanceMerge, ChanceNonneg, ChanceCertain | UNTRACED | DERIVABLE (R029) | the Collapse (its odds) |
| SIGNED-ATTRIBUTES, QUADRATIC-READOUT | UNTRACED | DERIVABLE candidate; OBSERVATION picks the reading | no route on file (the Geometry's decoders, R615) |
| WM-ownership; the distinct-store condition (127/24) | UNTRACED | DERIVABLE candidate | Granularity and the Collapse on every dimension (the author's hint, msg_885) |
| The listing values | OBSERVED-as-evaluated (rest energy); IMPORT (width, the CPT difference); the charge two holders | OBSERVATION | no |
| +2/3, j = 1/2, B = +1/3, T = +1; the top decays before it forms a hadron | IMPORT | IMPORT (comparison only) | no |

Correction 11 and 12 are the author's decisions on method (1 December 2026), not premises of physics. Unreviewed laws and imports the results rest on: electric P1 to P6 (UNTRACED) under every electric reading; TYPE-EXTENSION (IMPORT) under the value 2/3; the classifications and zero topness (IMPORT) under T-ZERO as a check; e = κ_Q s_* under C3; RP premise 2 and the chain (IMPORT) under T-ENDS. Law list on the page (7.8).

## The audit of the page's own Lean (by reading; no build)

The top's 49 theorems (the 24 frozen claims' closures and 25 more):

| Verdict | Number | Statements |
|---|---|---|
| ON CHAIN | 10 | `marks`, `continued_overlap` (C6, every δ); `share_S4`, `share_real`, `share_joint` (C6, every Cauchy datum); `zero_column` (C4); `recoil_minimum`, `signed_intervals`, `interval_filled`, `pairing_inclusive` (C5) |
| STEP | 3 | `affine_image` (inside `interval_filled`); `reflected_index`, `reflected_band` (inside `reflection`) |
| DUPLICATE | 20 | `persistence`, `circle`, `reflection`, `pure_mode`, `standing_wave`, `tidal`, `signs`, `turn` (the up's); `edition_one`, `identified`, `freedom`, `necessary_row` (the up's constants; one holder `lib-anchors` c1); `real_clock`, `joint_clock`, `hermitian_clock`, `inverse_return`, `reading_real_clock`, `reading_joint_clock`, `reading_hermitian` (the down's); `real_coefficient` (= `zero_column`'s third part over ℝ) |
| SPECIFIC | 16 | `column_twice`, `both_columns`, `signed_pair`, `reading_S4`, `extra_projection` (θ = 0; general on file: the down's every-θ statements); `signed_inverse`, `unresolved_signs`, `unsigned_total` (one bin, sign only; general owed: c5 (ii)); `two_recoils` (two invisible objects; general: every N, trivial); `embedded` (bands {1, 2} at 2/3; general owed: R463); `bare` (±2/3; general: `wholeTurn_iff`; the up's `separated_return_closed` holds the same pair); `projected` (S = {1, 2} of the up's `sine_coeff`); `fixture_energy` (III-09's numbers); `marked` (δ = π/3 of `marks`); `top`, `antitop` (verdicts; general owed: `build_particle`, c7) |
| UNUSED | 0 | — |

Held elsewhere and cited: the up's `circle_readings`, `sine_coeff`, `separated_return_closed`, `fractional_product_excluded_closed`, `modal_persistence_closed` (PUBLIC, ON CHAIN); the library's `classified_residual` (PUBLIC; the residual's one holder; `zero_column`'s first part repeats it on the top's `Row` definitions); `CollapseFromObservation.chance_eq_share` (PUBLIC; cited for the form of the odds, not used for a number).

## Candidate insights

1. **`embedded` is one substitution into R463** (candidate): `space-charge` c6 `modal_spectrum_realizable` at the floor energy on S = {1, 2} with J₁ = ±2/3, J₂ = m ∓ 2/3 gives `embedded` for every m and sign; the same statement would carry every flavour's embeddings of a share in a whole (the up's spectra, the bottom's tagged wholes). Rows: R463 row, c1.
2. **The heavy types' values wait on one selection of the flavour sector** (candidate): the top's 2/3 (q_t = q_u) and the charm's (q_c = q_u) both rest on TYPE-EXTENSION (R462), and in both only the flavour index tells the preparation from the up's, which the flavour equations do not select. One derivation of what marks a flavour sector on K_F (with c9's joint closing) would settle the heavy types' values together. Rows: R462, R453, the flavour-sector row; ties to `quark-charm` candidate 2 and `quark-strange` candidate 4.
3. **The top's three stops are one forward-map question** (candidate; central insight 13): the share's charge (charge-separated samples), the parent's identity (the production measure dσ_ℓ, the Collapse's odds on a collider event) and the anti-top's reading (the decoder) each need a map from a whole's wave to what an instrument registers (the FORWARD group). Rows: R462, the production-measure row, R460.
4. **T-ZERO and R655 are one statement** (DERIVED by reading): `geometry-baryon-constraints`' R655 TOPNESS (the coefficient t unread while no classified whole has T ≠ 0) and the top's T-ZERO are the same; card c5 (i) is R655's Lean form. Row: c5 (i).
5. **RP premise 2 sits under every flavour's decay kinematics** (candidate): it is inside `restFrameEnergy` here, under III-20's two-body recoil, and under III-10's old route to the fall (now replaced by Document 6). A3-M (R022), traced to the Collapse and Granularity, would turn c6's hypothesis's momentum part from IMPORT to DERIVED for all of them. Rows: c6, R022.
6. **A rule-11 finding for the library** (DERIVED by reading the packet): the census and the manifest carry the top's charge as the printed "0.64+-0.08", while the database holds the uncertainty as 0.08246211251235322; the page carries both. The stored value should be the full one. Row: R462 (the charge's holders).
7. Already on file, cited, not new: central insights 5 (whole turns), 9 (the domain), 10 (one whole; X-g), 11 (the clock belongs to the body), 12 (the floor), 13 (only an observation through a forward map selects), 21 (the decoders on continued coordinates).

## Object properties (OBJECT_PROPERTIES.json, 18 rows)

Geometry 9 (the electric Form and its bands, DERIVED on UNTRACED P1 to P6; the value 2/3, NOT YET UNDERSTOOD from the Geometry, IMPORT today; m, NOT YET UNDERSTOOD; the flavour Form's selection of a top index, NOT YET UNDERSTOOD; the marked colour profiles, DERIVED; the reversing involutions and the two colour operations, DERIVED, the physical one NOT YET UNDERSTOOD; the decoders on continued coordinates, NOT YET UNDERSTOOD; the whole's clock, DERIVED; the restrictions and ownership map, NOT YET UNDERSTOOD). Granularity 3 (whole turns and the lone share's failure, DERIVED on the axiom; TRIP-DOMAIN, JUST IS candidate or observation; the energy floor, DERIVED on K_Q). Collapse 6 (keeps Q and signed B, DERIVED form; what a tagging registers, NOT YET UNDERSTOOD; acts on each space separately, JUST IS candidate; changes at once, AXIOM and DERIVED on H1; the odds of a production event and of a parent's daughters, NOT YET UNDERSTOOD as values, form DERIVED on UNTRACED premises; the parent's survival and branch fractions, NOT YET UNDERSTOOD, workings out of scope).

## Rebuilds

No earlier page of this id exists ("no page folder", GH_B; no approved prose: searched "top quark|antitop|anti-top|topness|truth quark|heaviest quark", only msg_883, which holds no page prose). The approved prose copied word for word is the electric Patterns page's row "The pattern". Where the source III-top says more or less than today's carriers (listed on the page, 7.9): the whole-turn clause UNTRACED there, AXIOM today (less); OPL-0003/0004 IMPORT there, A3 today; III-10's route to the fall, Document 6 today; Appendix C's CE phase selection (the Collapse's workings) set aside (more); III-33's pair results now worked examples awaiting the author's yes; the words of 3 December changed as listed (the retired word for a boundary, "at rest", the word for a sequence of events, "travelling particle", the Lean's word for the pairing factors, c → C).

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 115 public Lean links on 22 lines, each opening its declaration in the local clone at v1.2.0 (its HEAD); 18 index-repository links, 11 files, all present; 194 ids, unique; every required id; E1 to E11 with five parts, part 1 IMPORT; seven worked-example blocks; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; the brief's words: 0 in our own sentences (reported: 2 "agree", in the sense of equal readings; 3 "constituent", all on the comparison side).
- `tools\check_quotes.py`: 13 quotations of the author, all found in his archives; 39 quotations of files, listings and approved prose, all found (`CHECKS_quotes.txt`).
- `build.py`: 103 declarations resolved (49 top theorems, all cited); the public statements and their patterns-root copies are identical (no drift).
- `project\tools\check_words.py`: 0 hits.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 22, VALUE 53; every hit read. CHOICE: "one place" (×6) and "one metric", "one fixed amount" (×2) state general relativity's premise as it holds it and RP premise 2's domain (GR_PROMPT section 1; the receipt); "one invisible object" (×4) and "two invisible objects" (×5) are III-27's reduction hypothesis and the dilepton case, each named as a hypothesis of the comparison-side reduction (the general N is noted in the audit); "exactly one value" and "one equality case" are the unique minimizer the mathematics produces; "two charge papers" is a tally of sources. VALUE: n = 1 and J = 2/3 are the instance's substitution (marked); m = 1 is Q-READ at its label, with general m stated as not yet understood; m = 0, ±1 are III-30's wholes in Picture 1 and W2 (marked); k = 1, 2 and n = 2 are band labels; the listing and primary values are observations carried at every digit of their source.
- `project\tools\check_local_links.py`: 171 local links, 119 web links, 0 problems.
- Rendered with headless Edge, light and dark, 16 blocks each, looked at (the top, E1 to E11, the five pictures, 3.3, 3.4, 3.8, 3.10, Sections 4 and 5, 7.2, 7.5, Appendix C). Fixed after looking: Picture 1's negative bar label ran into the panel's totals (layout moved); Picture 2's note ran off the right edge; Picture 3's jet label sat under a box and the remnants label on a jet. No picture is animated (none shows motion as the idea).

## For the author

This page reads the top quark as a share of one whole standing wave: on the electric space it is the first band turning with +2/3 of the action unit, and its reversal, −2/3, is the anti-top. What is shown: the share's readings; that it sits inside a whole of every integer charge; that alone it fails its own whole-turn test for both signs (on the electric space alone and one least return); that the 41 classified wholes cannot read topness at any precision; and, for the collider events where a top is sought, what one lepton sign, the jets and the missing recoil determine and leave free, each sign on its own. What is not yet understood: where the 2/3 comes from for the top (today it is the up's value carried over by an imported assignment; charge-separated collider samples read without the decay chain could fix it), what selects the top's flavour, the top's survival, and which reversal reading is the physical anti-top. Eight worked examples wait for your yes by name; your open question A7 is restated in 7.11 (A5 is held by `pattern-spin`).

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

After the freeze: card c5 (ii) (pure linear algebra: the response equation for every finite matrix with nonzero determinant, and the kernel at zero determinant; its test is substitution into `signed_inverse`, `unresolved_signs`, `unsigned_total`). Its statement uses no physics premise. Card c6 touches general relativity (E10) and stays with Claude.

## Tokens

Roughly 250 000 tokens of context at the end of the run (the brief and its additions, the SPEC, the up's SPEC, the bottom's tools, parts and hand-back as the model, the five sister hand-backs' candidate insights, the top's 22 Lean files whole (1102 lines), the cited public and patterns-root statements, III-top's setup, III-09, III-14, III-20, III-21, III-27 to III-33 and Appendices C and D, the QS-17 gaps, receipt entries and targets, the UNI-13 packet's top rows, the register rows and central insights 9 to 13 and 21, the ledgers' rows, PROOF_GATE and GR_PROMPT sections, the screenshots looked at), and about 90 000 written (twelve parts, five pictures by a new program, five programs adapted and two new, the two JSON files, this file). No sub-agents.
