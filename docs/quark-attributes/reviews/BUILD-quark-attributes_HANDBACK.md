# BUILD-quark-attributes · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 11:27 PST, written 11:54 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (sections 1 to 4; the page touches general relativity only through the up's rows, E6). The page `docs\quark-attributes\quark-attributes.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box; header; the block on established physics, E1 to E6; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (21 rows) and `OBJECT_PROPERTIES.json` (17 rows) written. All checks run and read (below); rendered in light and dark (28 screenshots in `renders\`) and looked at. No sub-agents. NEXT: the independent review (T8); the wave pass (merge of the two JSON files; the candidate insights below).

Paths are under `TR\docs\quark-attributes\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The fundamental attributes of quarks**, kept.
- Working title (subtitle), the SPEC's word for word: *Seven Readings of a Share of One Observed Whole, Each on Its Own Internal Space, with the Thirds Fixed on Whole Charges by Two Routes.* Why that strong: A2 and the approved table carry the seven spaces; SA-8's two routes (`two_and_one` and `charge_at_position`, with the Δ inverse on file at the quartet) carry "fixed on whole charges by two routes"; "share of one observed whole" is SHARES's reading (UNTRACED) and H-ADD's identified modes, said as a reading, not a derivation. "Derived charges", "spin one half per quark" or "the seven fundamental attributes" would claim more (state box of the page).

## Each claim with its carriers (claim box C1 to C5)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | Geometry = M³ + M¹ + seven K's (A2, an assumption by its footnote; "+" no product, metric, coupling; angle not defined); a measured reading factors through the existing readings ⟺ constant on their fibres (every X, Y, nonempty Z) | A2 and footnotes (`PRINCIPLES_DRAFT_v0.6.md`); `factors_on_fibres` (PROVED, PUBLIC, `Patterns/Finite/Algebra.lean` L462, v1.2.0); `attr-standing-waves` 3.8 / C5 (a call, held there) |
| C2 | Route A: p = 2u + d, n = u + 2d ⟹ u = (2p − n)/3, d = (2n − p)/3 (all real); route B: (N − k)u + kd = Nu − k on H-ADD (every N, k ≤ N); the Δ inverse on file only at the quartet (SPECIFIC); the thirds are instances (W1) | `two_and_one` (PROVED, NOT PUBLIC, `quarks/Quarks/Down/Wholes.lean` L36); `charge_at_position` (NOT PUBLIC, Composition L57) via `delta_share_identity` (PUBLIC); `real_delta_inverse` etc. (SPECIFIC); SA-8; QMC-1 F1 |
| C3 | 3 ∣ 2u − d ⟺ 3 ∣ u + d; u = Q + B, d = 2B − Q; every m: wholes close; lone share ⟺ 3 ∣ m; closing in threes ⟺ 3 ∤ m | `net_count_integrality`, `net_counts` (Composition); `wholes_close_every_m`, `lone_share_iff` (QuarkReading); `unit_ratio_turns`, `electric_thirds` (Confinement); `wholeTurn_iff` (PUBLIC) — all PROVED; patterns-root ones NOT PUBLIC |
| C4 | Shares rebuild the whole; nonzero share carries exactly the whole's sectors; whole of degree 2j from n shares ⟺ j ≥ 0, 2j ∈ ℤ; parts of degree d sum to no other degree; census: SHARES admits all, TAG-SUM leaves observed rows outside; parity derived by neither | S5 theorems in `SpinComposition.lean` (PROVED, NOT PUBLIC); QS-06 `whole_wave_no_separate_up_spin`, `coherent_thirds`, `positive_subdivisions` (PUBLIC); census numbers re-read from `reports/S5/spincomp_ed3.json` by `tools\tally_s5.py` (0 differences) |
| C5 | Flavour candidate closes ⟺ r²Σ n·modeAction ∈ sℤ (positivity conditions kept); the residual holds on every classified roster name as a check | `flavour_candidate` (Confinement, NOT PUBLIC; its statement `flavourCandidate`); `classified_residual`, `roster_distinct` (PUBLIC) |

Points 2.1 to 2.11 map to 3.1 to 3.11; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. The differences from the SPEC, each at the carrier's exact strength:

1. **Route B's general form.** The SPEC's 3.4 writes route B as "the down's c2, for every complete family". The down's c2 is not written; on file the inverse is fixed to the quartet's charges. The page states it as SPECIFIC on file, with the general form owed (c3 waits on it). This is the state of the carrier, not a weakening.
2. **at95 K4, at full strength.** The SPEC quotes K4's "the row that comes closest to needing a new space (finding H2)". K4 also says, of the signed whole numbers, "For one group of rows the question is still open"; the page carries both sentences (stronger fidelity to the carrier).
3. **E6, "every change at once".** Part 3 cites A3 item 4 (AXIOM) and Document 5. Part 4 states Document 5's Theorem B with its hypothesis (only the bodies and light hold energy, potential energy a function of the places at that moment) and the condition its Lean statement carries, as GR_PROMPT.md section 2 requires ("That is a HYPOTHESIS, never to be written as settled"). The SPEC's row said only "every change at once (A3.4)". Same strength as the carrier; the premise of general relativity touched is the delay of a change (finite speed); the burden stays on it.
4. **Q-READ.** Stated as one case of every m (both cases stated, neither chosen), as `unit_ratio_turns` and SA-8 (F2) carry it.

## The owed items, each with its holder (21 rows of OPEN_PROOFS.json; no row of `plan\OPEN_PROOFS_REGISTER.md` names this document; R077 is related to the SHARES row)

c4 (i) and (ii), c8, c1, c2, c5, c7 (this document); c3 (waits on `quark-down` c2); c6 (only on A5's reading (a); A5 held by `pattern-spin`); `existing_readings_carry_iff` (`attr-standing-waves` C5); the sizes of the thirds (`quark-up` c9); which m (`space-charge`); D-SPACE or D-JOINT (`attr-standing-waves` C3); H-ADD, DELTA-EXHAUST, ROLE-EXTENSION from the objects (this document / `quark-down`); SHARES and the coefficients (`pattern-spin`); R-BN parity (this document; A5 at `pattern-spin`); the colour Form (`pattern-colour`, `space-colour`); the Gell-Mann–Nishijima relation (law list); the physical reversal reading (`attr-antiparticle`); `Quarks.All.Table` (`quark-up` c8); TYPE-EXTENSION and the charm and bottom anchors (`quark-charm`, `quark-bottom`).

## Every premise the page uses, labelled for the author's question of 6 December

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| A2, one internal space per attribute | AXIOM (assumption) | JUST IS (registry 1.1 to 1.7) for the attributes; the one-space-per-attribute basis is a choice the footnote names | the Collapse: registry 2.2 ("no finer than an internal space") is where the basis becomes physics; nothing on file carries it |
| The standing-wave axiom (whole turns) | AXIOM | JUST IS candidate (the author: provable "with geometry") | Granularity is this test (central insight 5) |
| A3 item 5, charge and signed baryon number kept | AXIOM | DERIVABLE form on file (`collapse_keeps_of_conservation` from the conservation axiom) | the Collapse obeys it (registry 2.1) |
| A3.1, A3.2, A3.4 (the fall, at once) | AXIOM | JUST IS candidates / Document 5's derivation of "at once" on H1 | A3.4's momentum: the Collapse and Granularity (DERIVE-MOM) |
| AN-8, the nucleons' charges | OBSERVED | OBSERVATION | no |
| Contents uud, udd | IMPORT | IMPORT; route B makes them DERIVABLE on ROLE-EXTENSION | no route on file |
| H-ADD | UNTRACED | DERIVABLE candidate (tested by neutron decay through A3 item 5) | Granularity (which electric modes a whole admits): candidate |
| DELTA-EXHAUST | UNTRACED | DERIVABLE candidate | Granularity (the admissible fillings): candidate |
| DELTA-Q | IMPORT | OBSERVATION (two holders of the labels; +1 OBSERVED via daughters) | no |
| ROLE-EXTENSION | UNTRACED | DERIVABLE candidate | no route on file |
| TYPE-EXTENSION | IMPORT | IMPORT; OBSERVATION could fix each heavy value | no |
| Reversed share, reading 1 | UNTRACED | OBSERVATION decides among the six readings | no route on file |
| OPL-0107 (B per share) | UNTRACED | DERIVABLE candidate | the Collapse keeps signed B (A3 item 5); the per-share third: no route |
| SIGNED-B | IMPORT | IMPORT | no |
| Q-READ (m) | UNTRACED | DERIVABLE candidate (electric Form's least return) | Granularity (least return) with the Geometry's electric Form |
| D-SPACE / D-JOINT | not chosen | OBSERVATION decides, or DERIVABLE from what the Collapse acts on | the Collapse (registry 2.2) |
| SHARES | UNTRACED (HINT) | DERIVABLE candidate; else JUST IS candidate | the Collapse (what a tagging registers) |
| TAG-SUM, PART-J, PDG-CONTENT | IMPORT | IMPORT (comparison) | no |
| Spin Form A1 to A3, M1; C-LIFT | UNTRACED; C-LIFT AXIOM | DERIVABLE candidate | Granularity (the doublet's whole turns) |
| CC-P01 to P05 | UNTRACED | DERIVABLE candidate | no |
| Flavour P1 to P6, FLAVOUR-TIME | UNTRACED | DERIVABLE candidate | Granularity (the flavour closing) |
| AS-P11 | UNTRACED / IMPORT | IMPORT | no |
| EQP1 to EQP6, EL-P5 | UNTRACED | DERIVABLE candidates | no |
| Special relativity at a place (through the fall) | IMPORT, reduced | IMPORT | no |

Unreviewed laws and imports the page rests on: contents uud, udd; DELTA-Q; TYPE-EXTENSION; SIGNED-B (IMPORT); H-ADD, DELTA-EXHAUST, ROLE-EXTENSION, OPL-0107, SHARES (UNTRACED); Q-READ only as one case. Law list: Gell-Mann–Nishijima (IMPORT), SHARES, TAG-SUM, confinement, colour singlets.

## The audit of the page's own Lean (by reading; no build)

Held here (the SPEC's gate table, plus `delta_share_identity` of the library that c7 replays):

| Statement | Verdict |
|---|---|
| `charge_at_position`, `pion_relations`, `net_count_integrality`, `net_counts`, `wholes_close_every_m`, `lone_share_iff`, `shares_reproduce`, `share_carries_iff`, `share_pure_of_whole`, `shares_every_sector`, `shares_image_iff`, `tagsum_no_other_degree`, `shares_row_admitted`, `flavour_candidate` | ON CHAIN (14) |
| `delta_share_identity` (inside `charge_at_position`), `shares_lower`, `compareShares_admitted` (inside `shares_row_admitted`), `common_label` (inside `tagsum_no_other_degree`) | STEP (4) |
| `equal_shares` (= `shares_reproduce` at cᵢ = 1/n); `coherent_readings`, `no_part_projection`, `tagged_whole_wave` (the up's `coherent_thirds`, `no_separate_up_spin`, `whole_wave_no_separate_up_spin`); `joint_compensation`, `compensated_example` (`joint_support`; `attr-standing-waves` C3); `nucleon_inverse` (Algebra, ℚ) and `real_nucleon_inverse` (Composition, ℝ), two copies of one instance of `two_and_one` (a third: `Quarks.Down.Wholes.Lemma.nucleon_inverse`) | DUPLICATE (8) |
| `delta_exhaustion`, `real_delta_inverse`, `delta_and_tests`, `share_from_delta` (general form: `quark-down` c2); `difference_alone_counterexample` (c4 (ii)); `antiproton_closure` (c4 (i)); `three_share_contents` (`charge_at_position` at N = 3); `signed_images` (c8); `delta_shares` (`shares_every_sector`); `bottomFamily` (`bottom_share_family_goal`); `difference_alone_value` (toy); `classified_residual`, `roster_distinct`, `neutron_decay_totals` (constraint checks) | SPECIFIC (14) |
| `reading_charges_consistent` (a bundle; the page cites its conjuncts, never the bundle) | UNUSED (1) |

Numbers: 41 statements; ON CHAIN 14, STEP 4, DUPLICATE 8, SPECIFIC 14, UNUSED 1.

## Candidate insights

1. **One missing definition behind three premises** (candidate): what a "share" is as a statement about a whole's wave on each space. It sits under SHARES (spin), H-ADD's identified modes (electric), ROLE-EXTENSION, and the colour row Q ("a share interpreted inside a whole"), and behind R-PROBE. Rows it would settle: SHARES, the H-ADD/DELTA-EXHAUST/ROLE-EXTENSION row, R-PROBE (OBJECT_PROPERTIES "what a tagging registers").
2. **The thirds and the lone share are one question about m** (DERIVED with carrier, `unit_ratio_turns`; the derivation of m is the candidate): m from the electric Form's least return would settle at once the sizes row, the "which m" row, and whether a lone share fails on its own space.
3. **R-BN looks like BN-E03's congruence written in the content** (HINT: the S5 README says so; the author: "The spin 1/6 parts can only exist in groups of three."): if spin parity follows baryon number (SP4) and the Collapse keeps signed B (A3 item 5), two-share wholes (B = 0) and three-share wholes (B = 1) take the observed parities. Candidate; would settle the R-BN row and decide whether c6 is needed. A property of Granularity (the spin space's admissible wholes) with the Collapse's conservation.
4. **D-SPACE versus D-JOINT is the basis question of A2's footnote** (candidate): both turn on whether the Collapse acts on each internal space separately (registry 2.2). One answer would settle the domain row here, EP-12, and which results change under a change of basis.
5. **Already on file, cited, not new:** central insight 5 (Granularity's whole turns: `wholeTurn_iff` carries every closing of 3.5) and S4 (the attributes just are, registry 1.0 to 1.7) and S6 (a particle is a standing wave).

## Object properties (OBJECT_PROPERTIES.json, 17 rows)

Geometry 6 (seven spaces, JUST IS candidate; the pairing between spaces, NOT YET UNDERSTOOD; the least return m, NOT YET UNDERSTOOD; the share values, fixed not derived; the spin lattice, DERIVED; the colour Form, NOT YET UNDERSTOOD). Granularity 4 (whole turns, DERIVED on the axiom; a share closes only with its whole, DERIVED on SA-8 and D-SPACE; the parity R-BN, NOT YET UNDERSTOOD; the coefficients, NOT YET UNDERSTOOD). Collapse 7 (acts separately on each space, JUST IS candidate; which domain, NOT YET UNDERSTOOD; keeps Q and signed B, DERIVED; modes through a decay, NOT YET UNDERSTOOD (workings out of scope); what a tagging registers, NOT YET UNDERSTOOD; leaving a share alone, JUST IS candidate at 2.1; rest-energy allocation, NOT YET UNDERSTOOD).

## Rebuilds

No earlier page of this id (the index says "To be written"). Its feeds: the electric Patterns page (row "The pattern"), the colour Patterns page (row Q), the Color page §13 (the sentence after CC-E05), and the approved table; each copied word for word (the MathJax `\(\pm1/3,\pm2/3\)` written as it renders, ±1/3,±2/3). Where they say more or less than today's carriers (for the next-release list; nothing published changes): the electric page calls the twelve quark rows "assignments", which says less than SA-8 today (values fixed on whole charges by two routes, contents still IMPORT). The approved table's own words in Q6 ("two bodies") and SP4 ("baryon count") are kept and listed for the author (the word list of 3 December would write them otherwise).

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 94 public Lean links (24 lines), each opening its declaration or namespace in the local clone of `particle-reconstruction-lean-proofs` at v1.2.0 (its HEAD); 23 index-repository links, 14 files, all present; 151 ids, unique; every required id present; E1 to E6 with five parts, part 1 IMPORT; seven worked-example blocks and one toy box in form; a hypotheses table in each of 3.1 to 3.11; 0 message numbers; the brief's words: 0 in our own sentences (reported: 6 "agree" in the sense of equal readings or of a check's verdict; 6 "constituent", all on the comparison side).
- `tools\check_quotes.py`: 16 quotations of the author, all found in his archives; 18 quotations of files and approved prose, all found (`CHECKS_quotes.txt`).
- `tools\tally_s5.py`: the 12 census numbers of 3.6 re-read from `spincomp_ed3.json`: 0 differences.
- `build.py`: the public statements and their copies in the patterns root are identical (no drift).
- `project\tools\check_words.py`: 1 hit, "baryon count" in the approved table's SP4 (approved prose, kept and listed).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 2, VALUE 51; every hit read. CHOICE: both in the approved table (Q6 "two bodies", FL1 "one charge"). VALUE: 6 are H-ADD's condition u − d = 1 (an equation with an expression side; the tool reads "d = 1"); 6 are inside the marked worked examples W1, W2, W6 (the anchors and the thirds); 39 are inside Appendix C's Lean statements (H-ADD hypotheses and the class S, I and T statements, flagged as such by the gate table). The toy box holds 9 more, set apart.
- `project\tools\check_local_links.py`: 118 local links, 98 web links, 0 problems.
- Rendered with headless Edge, light and dark, 14 blocks each, looked at: the claim box, E1 to E6, the five pictures, 3.2, 3.4, 3.6, Sections 4, 5, 7.2, Appendix C. Fixed after looking: Section 5's status pills overflowed into the next column (widths and wrapping), Lean names in worked-example headings were set in capitals. Picture 4's tick labels sit close to the d-axis grid points (legible; left).

## For the author

This page lists the seven attributes a quark is read on, one internal space each, exactly as your approved table has them, and gathers what the series holds once for all six quarks. The charges 2/3 and −1/3 are fixed on whole particles by two routes that test each other, not derived; a combination of shares has a whole charge exactly when its baryon number is whole, for every number of shares; and a share of one whole spin wave turns with the whole. Where it stops, the page says so: the sizes of the thirds, why two-share wholes have whole spin and three-share wholes half spin (your spin-sixths question, already with `pattern-spin`), colour, and which antiquark reading is physical. Seven worked examples and one toy calculation are marked and wait for your yes by name.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

After the freeze: c8 `whole_charge_range` (pure mathematics: finite sums, integer intervals), c4 (i) and (ii) (linear algebra), c6 (only on A5's reading (a)); and a9's data item (the Δ(1232) charge set at its sources, each member's charge with its label and printed source line). None touches general relativity or goes against textbook physics. The S5 tallies are already regenerated by `tools\tally_s5.py`.

## Tokens

Roughly 250 000 tokens of context at the end of the run (the brief and its additions, the SPEC, the rules and gate, the model build's tools and hand-back, six Lean files read in part, the axioms' A2 and SA-8, QMC-1 Parts A and C, AUDIT_C's two rows, the S5 README section, the census JSON's tallies, the cited rows of five other SPECs, the renders looked at), and about 70 000 written (twelve parts, five pictures, five programs, the two JSON files, this file). No sub-agents.
