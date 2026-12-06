# BUILD-quark-bottom · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 12:45 PST, written 13:16 PST (by `date`). THEORY_COMMON read; PROOF_GATE read (the logic and G1 to G10); GR_PROMPT.md read (sections 1 to 4; the page touches general relativity through E5, E6, E8 and E9 only). The page `docs\quark-bottom\quark-bottom.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box; header; the block on established physics, E1 to E9; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (15 rows) and `OBJECT_PROPERTIES.json` (14 rows) written by `tools\write_lists.py`. All checks run and read; rendered in light and dark (32 screenshots in `renders\`) and looked at. No sub-agents. NEXT: the independent review (T8); the wave pass (merge of the two JSON files; the candidate insights below).

Paths are under `TR\docs\quark-bottom\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The bottom quark**, kept.
- Working title (subtitle), the SPEC's word for word: *The Bottom Quark as the Negative Fifth Mode of One Whole Standing Wave on the Seven Internal Spaces, a Share the Whole Charges Leave Free, and the Antibottom.* Why that strong: B-V1 (`Quarks.Bottom.Export.Lemma.bottom`, proved; III-33-b: "Conditionally constructed on electric P1–P6 and the specified preparation") constructs the bottom as the negative fifth mode, J₅ = −ρs_e, for every 0 < ρ < 1; the whole charges are the same at every ρ (B-ROSTER, two holders); B-V2 carries the antibottom. "Particle", "charge −1/3" or "derived value" would claim more: −1/3 is the quark model's assignment (IMPORT), no anchor fixes ρ, and the identification stops at the assembly equation (2) of III-09 (state box of the page).

## Each claim with its carriers (claim box C1 to C5)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 (B-V1) | for every n ≥ 1, J, φ, τ the circular component reads J and n\|J\| (model units); the share is its instance at n = 5, J = −ρ: J = −ρ, E = 5ρ for every 0 < ρ < 1 | `Up.Electric.Lemma.circle_readings` (PROVED, PUBLIC v1.2.0); `Bottom.Export.Lemma.signed_circulation`, `energy`, `bottom` (PROVED, NOT PUBLIC; QS-16 frozen target B-V1 closed by name; kernel replay 0 rejected); electric P1 to P6 UNTRACED |
| C2 (B-ROSTER) | for every real ρ and r: Σ encode = Σr/2; encode(−r) = −encode(r); ρ ≠ 0 ⟹ decode∘encode = id; on the 41 wholes Σjₙ = Q for every 0 < ρ < 1; any two shares give the same totals and different fifth shares; every fitting share has another | `sum_encode`, `reverse_spectrum`, `inverse`, `Wholes.Closed.roster` (NOT PUBLIC); second holder `Pilot.ForAll.bottom_totals_every_share`, `Pilot.Closed.bottom_share_family_goal_closed`, `Pilot.Unfixed.BottomShare.rho` (PUBLIC); AS-P11 UNTRACED; classifications IMPORT |
| C3 | for every 0 < ρ < 1, ±ρ ∉ ℤ; WholeTurn s Q ⟺ Q ∈ sℤ; so on the axiom (AXIOM), e = κ_Q s_* (m = 1) and D-SPACE a lone fifth-mode share fails at every ρ; D-JOINT not yet understood | `Wholes.Lemma.separated` (NOT PUBLIC); `wholeTurn_iff`, `wave_exists_iff_wholeTurn` (PUBLIC); the up's `fractional_product_excluded_closed` (PUBLIC) |
| C4 | μ·det(g v, g(−ωx))/(ωg²) = J(x, v); with the quarter-period reading and the work rate on the band, ρ = \|J₅\|/s_e (DERIVED); a reading x of J₅/s_e would give ρ = x; but a tagged internal-mode reading is not an anchor (correction 11) and no eligible anchor is on file | `work_inverse`, `quarter_velocity`, `work_axis` (NOT PUBLIC); the up's `probe_inverse_closed` (PUBLIC, same content); `Pilot.ForAll.bottom_share_fixed_by_J5`, `Pilot.Fixes.BottomShare.rho_by_J5` (PUBLIC); QS-16 gaps (ρ) |
| C5 (B-V2) | for every θ, D_θ on both columns returns on a second application, reverses every circulation, keeps every energy; the reflected share reads +ρ; on the share's Cauchy data κ = −1 (S4), −1 (x ↦ ix), i (joint clock); which reading is physical not yet understood | the down's `both_columns`, `signed_pair`, `reading_S4` (every θ; NOT PUBLIC); `Bottom.Export.Lemma.antibottom`, `share_S4`, `share_real`, `share_joint`; `Bottom.Anti.Closed.real_clock`, `joint_clock`, `hermitian_clock` (calls of the down's) |

Points 2.1 to 2.10 map to 3.1 to 3.10; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. The differences from the SPEC, each at the carrier's exact strength:

1. **A5.** The SPEC (aligned 5 December 21:19) lists A5 as asked here; the up's SPEC, aligned later (SERIES-ALIGN-2, 22:04), holds A5 at `pattern-spin` and cites it. The page follows the later alignment: A5 is cited with what the bottom's files add, not asked again.
2. **e = κ_Q s_*.** The SPEC and the bottom's Lean docstring label it UNTRACED; the up's PORT 6 labels the same identification IMPORT (CU-P02, CU-P13). Both are cited, none chosen (3.4, 3.9, 7.6).
3. **The 41 whole charges.** The SPEC labels them OBSERVED; the Pilot's public docstring (U0) reads them "AS-P11 at its label, UNTRACED / IMPORT at source". Both cited, none chosen (3.3, 7.6). Reported for the library.
4. **AS-E02's "exactly the D_θ".** The SPEC states it as a fact; its carrier is the published Particle-and-Antiparticle page (written before 3 December, a source until rebuilt here). The page states it at that strength; what is proved in Lean is the every-θ reversal, not the "exactly".
5. **The Pilot's U2 statements** (`rho_by_J5`, `bottom_share_fixed_by_J5`, `Needed.BottomShare.J5_neutral_B`; public) are not named in the SPEC. They are cited at full strength as mathematics, with correction 11's status for the reading they name (stronger fidelity, not a weakening).
6. **Pictures P2 and P3.** The SPEC names the up's P2 and its animation (`pages\up\quark.svg`, `motion.html`); the up's page is not built and its draft is not relied on, so both are drawn here from the bottom's own readings (Picture 3 animates the neutral B's first and fifth modes on one clock).
7. **The determinant ρ²/8** is printed as III-09's arithmetic (the triangular map's diagonal); the Lean holds the inverse, not the number. Said so on the page.

## The owed items, each with its holder (15 rows of OPEN_PROOFS.json)

c1 GENERAL-MOVE, c2 RELABEL, c3 KERNEL, c6 WIDEN-CODING (this document); c8 THE INSTANCE (R441, waits on `build-particle-overview` c1); c7 `Quarks.All.Table` (R461, held by `quark-up` c8); the anchor of ρ (this document, a9; OBSERVATION decides); R-PROBE (named by `quark-up`; Collapse ledger C29); X-g and the assembly equation (2) (R436, `particle-standing-waves`); TRIP-DOMAIN (R053, `attr-standing-waves` C3; EP-12); which m (R454; `quark-up` c9, `space-charge`); the physical reversal reading (R460, `attr-antiparticle` 3.4); AS-P11 and SHARES (R456, `quark-attributes`, `pattern-spin`); whether the up's other 3.5 statements cover the fifth-mode share (c1's check); F_z through the offset and A3-M (the forces documents; R022). The up's c4 and c5 are held by the up (no cards of their own here).

## Every premise the page uses, labelled for the author's question of 6 December

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| A2, seven spaces | AXIOM (assumption) | JUST IS (registry 1.1 to 1.7) | the Collapse: registry 2.2 ("no finer than an internal space") is where the basis becomes physics |
| The standing-wave axiom (CU-P11's whole-turn clause; TRIP-PHASE) | AXIOM | JUST IS as it stands; DERIVABLE candidate (the author: provable "with geometry") | Granularity is this test (central insight 5) |
| A3.1, A3.2, A3.4; A3 item 5 | AXIOM | JUST IS candidates; item 5's form DERIVED (`collapse_keeps_of_conservation`) | the Collapse obeys item 5 (registry 2.1) |
| Electric P1 to P6 | UNTRACED | DERIVABLE candidate (SEL-01: sufficient, not unique) | no route on file; the Geometry's electric Form |
| AS-P11; the physical reading of (1) and of 𝒞 | UNTRACED | JUST IS candidate or DERIVABLE | the Collapse (what a tagging registers, C29) could carry it |
| The roster's classifications | IMPORT | IMPORT | no |
| The 41 whole charges | OBSERVED / UNTRACED-IMPORT (two holders) | OBSERVATION | no |
| e = κ_Q s_* (m = 1) | UNTRACED / IMPORT (two holders) | DERIVABLE (the electric Form's least return) | Granularity (the least return) with the Geometry |
| D-SPACE | not chosen | JUST IS candidate, or OBSERVATION decides | Granularity (TRIP-DOMAIN) and the Collapse (registry 2.2) |
| The registered preparation (support, phase, radii) | UNTRACED as a particle property | OBSERVATION (an apparatus choice) | the Collapse (the history set, X-g) for the identification |
| Each wave keeps the whole's clock | DERIVED (definition) | DERIVABLE (done) | no |
| CC-P01 to P05; flavour P1 to P6; spin A1 to A3, M1 | UNTRACED | DERIVABLE candidates | Granularity (the flavour closing; the doublet's whole turns) |
| C-LIFT | AXIOM | JUST IS | Granularity |
| IP1 to IP3, GP2 to GP6 | UNTRACED; IP3 IMPORT | DERIVABLE / IMPORT | momentum from the Collapse and Granularity (A3-M, not yet traced) |
| Special relativity at a place | IMPORT, reduced | IMPORT | no |
| EQP1 to EQP6; EC-canonical | UNTRACED; IMPORT | DERIVABLE / IMPORT | the force as the offset of the Collapse's odds (central insight 4) |
| MX-P11, MX-P12 | UNTRACED | DERIVABLE candidate | the Collapse (the outcome at a filter): candidate |
| SIGNED-ATTRIBUTES, QUADRATIC-READOUT | UNTRACED | DERIVABLE candidate; OBSERVATION picks the reading | no route on file |
| −1/3, j = 1/2, B = +1/3, B′ = −1 for the bottom; TYPE-EXTENSION | IMPORT | IMPORT (comparison only) | no |

Correction 11 and 12 are the author's decisions on method (1 December 2026), not premises of physics. Unreviewed laws and imports the results rest on: AS-P11 and electric P1 to P6 (UNTRACED) under every electric reading; the classifications (IMPORT) under B-ROSTER as a check; e = κ_Q s_* under C3. Law list on the page (7.7): the fixed fractional charge, Gell-Mann–Nishijima as the roster identity (a check only), confinement, CPT pairing, mixing, the force as a gradient, IP3, OPL-0003/0004 (replaced by A3), OPL-0102/0104/0105, the decay lines' shares.

## The audit of the page's own Lean (by reading; no build)

The bottom's 48 theorems (the 24 frozen targets' closures and 24 more):

| Verdict | Number | Statements |
|---|---|---|
| ON CHAIN | 7 | `sum_encode`, `inverse`, `reverse_spectrum` (C2); `separated` (C3); `share_S4`, `share_real`, `share_joint` (C5, every Cauchy datum) |
| STEP | 4 | `reflected_index`, `reflected_band` (inside `reflection`); `roster_identity`, `independent_labels` (inside `roster`) |
| DUPLICATE | 23 | `roster` (the Pilot's `bottom_totals_every_share` holds it at every real ρ); `work_inverse`, `quarter_velocity`, `work_axis` (the up's `probe_inverse_closed`); `persistence`, `reflection`, `pure_mode`, `standing_wave`, `tidal`, `signs`, `turn` (the up's); `edition_one`, `identified`, `freedom`, `necessary_row` (the up's constants; one holder `lib-anchors` c1); `inverse_return`, `real_clock`, `joint_clock`, `hermitian_clock`, `reading_real_clock`, `reading_joint_clock`, `reading_hermitian` (the down's); `decode_roster` (= `inverse` on the roster) |
| SPECIFIC | 13 | `both_columns`, `column_twice`, `signed_pair`, `reading_S4`, `extra_projection` (θ = 0; general form on file: the down's every-θ statements); `signed_circulation`, `energy` (n = 5 of `circle_readings`); `bottom`, `antibottom` (verdicts; general form owed: `build_particle`, c8); `family` (general form owed: c6); `signed_tags`, `tagged_energies`, `neutral_modes` (named wholes) |
| UNUSED | 1 | `filter_difference` (no claim of this page needs it; its use on MX-P11, MX-P12 belongs with the mixing comparison or `collapse-decay`) |

Held elsewhere and cited: the Pilot's family (`bottom_totals_every_share`, `bottom_share_family_goal_closed`, `Unfixed.BottomShare.rho`: ON CHAIN as the second holder; `bottom_fifth_depends_on_share`, `Needed.BottomShare.J5_neutral_B`: SPECIFIC at 1/3 and 1/2; `rho_by_J5`, `bottom_share_fixed_by_J5`: ON CHAIN for C4's mathematics, their reading not an anchor). Two holders of the family stand (the bottom's `encode` and the Pilot's `BottomFamily`); c6 keeps one. Note for the library: `InternalWaveSpeed.OnFile` sets `bottomShare := 1/2` in a "Mathematical witness, not a particle assignment" (public): a witness, not a fix of ρ.

## Candidate insights

1. **ρ and m meet in one product** (candidate; a substitution into `wholeTurn_iff`): with m least returns in the proton's charge, a lone fifth-mode share closes on its own space exactly when mρ is whole. One derivation of m from the electric Form would decide at once the up's thirds (R453, R454) and which members of the bottom's family could close alone. Rows: R454 WHICH-M, the ρ anchor row, R453.
2. **Central insight 12 narrows the ρ search** (DERIVED with carrier, insight 12 on K_Q, applied by substitution): every whole electric energy is a floor at its readings, so E_Q(B⁰) ≥ 6ρ s_eω₁ and no energy reading of a whole alone gives ρ, only an upper bound on it. Settles part of the ρ anchor row: the search must be for a reading through a forward map, not calorimetry.
3. **One Collapse property behind four rows** (candidate): what a tagging registers of a share (R-PROBE, ledger C29) sits under the ρ anchor, correction 11, SHARES (R456) and the up's D2/D3. One answer would settle them together; it is a property of the Collapse not yet audited (the author's msg_1447 plan).
4. **The antibottom reading is a forward-map question** (candidate; central insight 13): which reversal reading is physical needs a forward map from a conjugate's wave to what an instrument registers, the same missing FORWARD group as colour. Row: R460.
5. Already on file, cited, not new: central insights 5 (whole turns), 9 (the domain), 10 (one whole), 11 (the clock belongs to the body), 12 (the floor), 13 (only an observation through a forward map selects).

## Object properties (OBJECT_PROPERTIES.json, 14 rows)

Geometry 6 (the electric Form and its modes, DERIVED on UNTRACED P1 to P6; ρ as a constant, value NOT YET UNDERSTOOD, form DERIVED; the coding of labels onto modes, NOT YET UNDERSTOOD as physics; the least return m, NOT YET UNDERSTOOD; the reversing involutions D_θ, DERIVED; each wave keeps the whole's clock, DERIVED). Granularity 3 (whole turns and the lone share's failure, DERIVED on the axiom; TRIP-DOMAIN, JUST IS candidate or observation; the energy floor, DERIVED on K_Q). Collapse 5 (keeps Q and signed B, DERIVED form; what a tagging registers, NOT YET UNDERSTOOD; acts on each space separately, JUST IS candidate; the history set of a whole, NOT YET UNDERSTOOD; the outcome of the bottom's decays, NOT YET UNDERSTOOD, workings out of scope).

## Rebuilds

No earlier page of this id exists (no draft page; no approved prose for it: searched "bottom quark|antibottom|fifth mode|B meson|bottom share" in both archives, nothing). The approved prose copied word for word is the electric Patterns page's row "The pattern" (as `quark-attributes` copies it). Where the source III-bottom says more or less than today's carriers (listed on the page, 7.8): its abstract and III-26 call a fifth-mode work reading on a tagged whole the distinguishing measurement (more than today: correction 11); the Pilot's public docstring calls it "the observation that would fix it" (listed); the whole-turn clause UNTRACED there, AXIOM today (less); OPL-0003/0004 IMPORT there, A3 today; III-10's route to the fall, Document 6 today; the words of 3 December changed as listed.

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 148 public Lean links on 28 lines, each opening its declaration in the local clone at v1.2.0 (its HEAD); 18 index-repository links, 11 files, all present; 180 ids, unique; every required id; E1 to E9 with five parts, part 1 IMPORT; six worked-example blocks; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; the brief's words: 0 in our own sentences (reported: 4 "agree", in the sense of equal readings or a quoted source; 4 "constituent", all on the comparison side).
- `tools\check_quotes.py`: 10 quotations of the author, all found in his archives; 24 quotations of files and approved prose, all found (`CHECKS_quotes.txt`).
- `build.py`: 95 declarations resolved (48 bottom theorems, all cited); the public statements and their patterns-root copies are identical (no drift).
- `project\tools\check_words.py`: 0 hits.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 6, VALUE 33; every hit read. CHOICE: E9's "one metric", "one fixed amount" (×2) state general relativity's premise as it holds it (GR_PROMPT section 1); "two value-plane directions/axes" (×2) is the Form's two-component value plane, a number the mathematics carries; "eight calls of case files" is a tally of a list. VALUE: n = 5 (14) is the instance's substitution (the fifth mode), each marked as an instance; m = 1 (6) is Q-READ, the hypothesis at its label, with general m stated as not yet understood; n = 1 to 4 (12) are the mode labels of Picture 1; n = 0 (1) is "J̇ₙ = Ėₙ = 0", an equation.
- `project\tools\check_local_links.py`: 155 local links, 152 web links, 0 problems.
- Rendered with headless Edge, light and dark, 16 blocks each, looked at (the top, E1 to E9, the five pictures, 3.3, 3.4, 3.9, 3.10, Sections 4 and 5, 7.2, 7.4, Appendix C). Fixed after looking: a class name shared by Picture 1's bars and the bold SVG text drew the headings outlined; renamed. Picture 3 is animated (SMIL); the screenshot shows one frame.

## For the author

This page reads the bottom quark as the negative fifth mode of the electric wave of a whole such as a Λb⁰ or an anti-B. What is shown, at every value of the share ρ between 0 and 1: the share's readings, that every whole charge on file comes out the same (so the observed charges cannot choose ρ: a third, the quark model's −1/3, and a half both fit), that a lone share fails its own whole-turn test (on one least return and the electric space alone), the form that would fix ρ, and the antibottom as the share's reversal. What is not yet understood: an observation on whole systems that depends on ρ (a reading of the internal mode itself is not an anchor, by your yes of 1 December), how a probe would register an internal mode, and which of the six reversal readings is the physical antibottom. Seven worked examples are marked and wait for your yes by name; your two open questions (A7, A5) are restated in 7.10.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

After the freeze: card c6 WIDEN-CODING (pure linear algebra: the column-sum map over ℝ for every N, rank–nullity, the determinant; its test is substitution into `sum_encode`, `inverse`, `family`, `roster` and `five_column_sums_freedoms`). Its statement uses no physics premise; its reading (AS-P11) stays with the page.

## Tokens

Roughly 280 000 tokens of context at the end of the run (the brief and its additions, the SPEC, the up's SPEC, the model build's tools, parts and hand-back, the bottom's 22 Lean files whole (978 lines), the cited public Pilot and Up statements, III-bottom's III-09, III-21, III-26, III-28 to 33, Appendices C, D and §3 to §7, the QS-16 gaps, receipt entries and target check, the register rows and central insights 9 to 14, the ledgers' rows, PROOF_GATE and GR_PROMPT sections, the screenshots looked at), and about 75 000 written (twelve parts, five pictures, four programs adapted and two new, the two JSON files, this file). No sub-agents.
