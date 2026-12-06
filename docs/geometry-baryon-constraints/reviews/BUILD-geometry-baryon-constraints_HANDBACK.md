# BUILD-geometry-baryon-constraints · hand-back

**State:** DONE (first pass, a rebuild in the new form), Sunday 6 December 2026, started 12:07 PST, written 12:37 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (sections 1 to 4: the page touches general relativity only in E4, every change at once, and stays off the boundary-merging step). The page `docs\geometry-baryon-constraints\geometry-baryon-constraints.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box; header; the block on established physics, E1 to E4; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (20 rows) and `OBJECT_PROPERTIES.json` (20 rows) written. All checks run and read (below); rendered in light and dark (26 screenshots in `renders\`) and looked at. No sub-agents. No proof written (the author's hold, msg_1449). NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\geometry-baryon-constraints\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **How the Geometry obeys the constraints from baryon numbers**, kept.
- Working title (subtitle), the SPEC's F.1 word for word: *Every Observed Constraint Is a Test on the Readings the Separate Spaces Export; a Reading Whose Total Is a Sum of Mode Shares Is the Same at the End of Every History as at Its Start; Separate Spaces Meet the Hadron Identity Without Being Merged; and Which Reading Carries Baryon Number Is Not Yet Understood: the Charge Modes and the Colour Loop Have Room for It, and Each of the Two Whole Numbers on File Fails One Observed Test.* Its conditions (finite histories and modes; A3 item 5 at each collapse with the phase map between; no outcome form; ATTR-READ UNTRACED) stand in the state box as part of the claim. Why that strong: "the same at the end of every history" is card C1 (`history_total_kept`, proved in scratch, checked); "meet without being merged" is card C2 (`separate_readings_match`, proved in scratch, checked) with the identity checked on 41 names (`classified_residual`, public); "room" is `modal_room_general` (attr-antiparticle C3, proved in scratch); "each of the two whole numbers fails one observed test" is 3.6 (iii), (iv). "Baryon number is conserved by the Geometry" or "derived" would claim more: n1 is open and the axiom acts today on the classified B.

## Each claim with its carriers (claim box (a) to (f))

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| (a) | The constraint set 𝒦 = C-1 to C-5, each OBSERVED (classifications IMPORT), each a test on exported readings | OC-1, OC-3, OC-4, OC-6, OC-10 (constraint checks, no proof); C-5 at `pattern-charge` 3.8 |
| (b) | D_h = 0 on the 41 classified names; a = 0, b = s = c = d = 1 fixed by named rows; t not fixed; the event form by subtraction | `classified_residual` (PROVED, PUBLIC, `Roster.lean` L222, v1.2.0; the one holder, routed here); `roster_residual`, `multiplet` (quark-up, PROVED, NOT PUBLIC); event form: no card (G2) |
| (c) | Every kept total is the same at the end of every finite history (phase steps and occurring collapses) as at its start; kept on every history ⟺ kept on each kind of step | C1 `history_total_kept`, `history_total_kept_iff` (PROVED IN SCRATCH, `docs\general-batch-2\codex_draft\GeneralBatch2.lean` L921, L888; CHECK-DRAFT-GENERAL-BATCH-2 AGREE AFTER CORRECTION); `weightedTotal_phaseMap` (NOT PUBLIC); A3 item 5 (AXIOM); ATTR-READ UNTRACED (n1) |
| (d) | D(x + d) = D(x) + 2d; D = 0 ⟺ x = i + (β + h)/2; on a match with integers, x ∈ ℤ ⟺ m + β + h even; the family clause; with the standing-wave axiom, 2I₃ + B + H_f even on every matched admitted whole | C2 `separate_readings_match` (PROVED IN SCRATCH, `GeneralBatch1.lean` L745; AGREE); `reach_residual`, `roster_parity` (instances); integrality `pattern-charge` 3.2 |
| (e) | A reading carries B ⟺ constant on its fibres; four candidates fail on observed pairs; room decides nothing; whole numbers: Mathlib (i), admission (ii), winding (iii), packet (iv) | `factors_on_fibres`, `common_neutral_no_function`, `wave_exists_iff_wholeTurn`, `spin_character_parity`, `spin_degree_lattice`, `roster_spin_parity` (PROVED, PUBLIC); `net_count_integrality` (NOT PUBLIC; quark-attributes' one holder); `modal_room_general` (IN SCRATCH, attr-antiparticle's); Mathlib `IsPreconnected.constant`, `Convex.isPreconnected` |
| (f) | Every allowed outcome's outgoing wholes carry the incoming total of every kept reading; the free proton has no decay endpoint | `decay_totals_of_conservation` (D-6, IN SCRATCH, collapse-decay's; R132), `decay_totals_kept` (NOT PUBLIC); collapse-fusion 3.4; `proton_endpoint` (NOT PUBLIC, quark-up's; general in n); `no_outcome_without_totals` (D-2, IN SCRATCH; R224) |

Points 2.1 to 2.11 map to 3.1 to 3.11 in step; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. The differences from the SPEC:

1. **Numbering.** The template wants 2.k and 3.k in step; the SPEC's prose points (2.1 to 2.11) and its table (3.1 to 3.8) are not. The page keeps the SPEC's 3.1 to 3.8 (other SPECs cite them) and moves the prose to match; the SPEC's 2.3 (two hypercharges) becomes 2.9/3.9, its decision section 2.10/3.10, its n1 to n6 2.11/3.11. Table on the page, 7.8.
2. **The decision applied (3.10).** The SPEC writes "the built readings do not carry B". The carriers hold it reading by reading (each built reading fails on its own observed pair; the flavour list on n, p̄; room passes any labels), and the page says "no built reading carries B". Read together, B_rec = 2(Q − I₃) − H_f returns B on hadrons, its terms classifications until n2 (the SPEC's own common specific case): the page states both. Same strength as the carriers.
3. **3.6 (i), the electric free set.** The SPEC says "on file (BNC-A05)". BNC-A05 is on the earlier page of 27 November; by THEORY_COMMON 2 every public page before 3 December is HINT or IMPORT until derived here, so the page labels it a HINT until a1 rebuilds it. The mathematics (i) itself is Mathlib's, unchanged.
4. **E1, what would decide.** The SPEC lists p → e⁺π⁰, p → ν̄K⁺, n → n̄. Those test ΔB = −1 and −2; the Standard Model's own transitions have ΔB = ΔL = 3ν. The page says both: the searches read none, and an observation of the premise's own transitions is not on file. Fidelity, not weakening.
5. **The packet number's event clause (3.6 (iv), 7.7)** is narrowed on the author's word of 1 December (d1), as the SPEC's R4 says: the only narrowing, said on the page.

## The owed items, each with its holder (OPEN_PROOFS.json, 20 rows)

C1 and its converse (R214; this document; freeze and placement held); C2 (this document; no register row yet); n1 (this document, then whichever document names the reading); n2 (`space-flavour`, `pattern-flavour`); n3 (`pattern-spin` n1); n4 (an observation); n5 (`force-weak-overlap`, set aside); n6 (`space-spin`, `pattern-spin`); 3.6 (i) convexity of each Form (a1); a1 DERIVE-BNC; a9 physics derivations of C1, C2; a3 numbers at sources; a4 population; waited on: D-6 (R132) and D-2 (R224), collapse-decay; C3 `modal_room_general`, attr-antiparticle; TRIP-DOMAIN, D-SPACE or D-JOINT (R053); free evolution as a phase map on each Form; DAUGHTER-PARTITION and COLLAPSE-FORM (collapse-decay).

## Every premise the page uses, labelled (the author's question of 6 December)

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| A3 item 5 (charge and signed B kept in every collapse) | AXIOM, OC-3 its observation | JUST IS candidate (registry 2.1) | the Collapse obeys it: it moves content and never removes it |
| A3.1 (the complete amount, one observer's units) | AXIOM | JUST IS candidate | the Collapse obeys it |
| A3.4 (every change at once) | AXIOM | DERIVABLE on Document 5's hypothesis | the Collapse acts at all times (registry 2.3) |
| The standing-wave axiom | AXIOM | JUST IS candidate (the author: provable "with geometry", HINT) | Granularity is this test |
| A2, one space per attribute | AXIOM (assumption by its footnote) | JUST IS (registry 1.1 to 1.7); basis a choice | the Collapse's "no finer than an internal space" (registry 2.2) makes the basis physics |
| C-LIFT | AXIOM | JUST IS candidate | Granularity (whole turns) |
| Free evolution as a phase map (GEO-X-20) | UNTRACED | DERIVABLE (each Form's free equation) | no: the Geometry |
| The centre-shift reading of the same map | UNTRACED as a general law | DERIVABLE candidate | the Collapse acting at all times: candidate |
| ATTR-READ (B a total of mode shares) | UNTRACED | DERIVABLE candidate (n1); OBSERVATION decides via separating pairs | Granularity (which modes a whole admits) or the Collapse (what a tagging registers): candidates |
| ROLLS-OCCUR at the collapsing wave | UNTRACED as formalization | JUST IS (registry 2.1, first clause) | the Collapse |
| DAUGHTER-PARTITION, COLLAPSE-FORM | UNTRACED | JUST IS candidate or DERIVABLE | the Collapse (workings out of scope) or Granularity's admitted wholes |
| OC-1, OC-3, OC-4, OC-6, OC-10 | OBSERVED | OBSERVATION | no |
| Classifications B, I, I₃, S, C, B′, T | IMPORT | IMPORT until n1, n2 | Granularity (the flavour closing): candidate for n2 |
| The roster's rows (AS-P11) | UNTRACED until traced (a4) | IMPORT | no |
| The three search limits | IMPORT | IMPORT (experimental inferences) | no |
| Nuclear spins (NUBASE2020) | IMPORT | OBSERVATION through an evaluation | no |
| The electric Form (SEL-01) | SELECTED | DERIVABLE candidate | no: the Geometry |
| q = κJ; QD2 | DEFINITION; DECISION | DEFINITION; DECISION | no |
| Δ = κ_Q ħ | UNTRACED | DERIVABLE candidate | Granularity (the least return) with the electric Form |
| D-SPACE or D-JOINT | not yet understood (EP-12) | DERIVABLE from what the Collapse acts on, or OBSERVATION | the Collapse (registry 2.2) |
| Equation (1) κJ_* = e/2; the labels' identification | UNTRACED | DERIVABLE candidate | no route on file |
| The spin Form, M1 | UNTRACED | DERIVABLE candidate | Granularity (the doublet's whole turns) |
| Each Form's free set convex | electric HINT; others to check | DERIVABLE | no: the Geometry |
| The positive branch of the packet | the constructions keep only it (n6) | DERIVABLE candidate | Granularity (admission of the negative branch) |
| The thirds dictionary BN-E15 | IMPORT (comparison) | IMPORT | no |
| The energy ordering of the wholes | IMPORT (measured) | OBSERVATION | Granularity (which wholes are admitted at which rest energy): the author's stability HINT points here |
| P01, adding over disjoint wholes | DEFINITION | DEFINITION | no |
| The pairing between two spaces (GEO-X-17) | not yet defined | DERIVABLE candidate | no: the Geometry |
| One clock for every part of a whole | HINT (30 November); GEO-C-5 missing | DERIVABLE candidate (one place in M3,1) | no: the Geometry; K5 with A3.4 gives one T |
| The strong and weak dictionaries; the Standard Model's premises | IMPORT (comparison only) | IMPORT | no |

Unreviewed laws and imports the page rests on: the classifications and the roster rows; the limits and nuclear spins; ATTR-READ, ROLLS-OCCUR, DAUGHTER-PARTITION, free evolution as a phase map, Δ = κ_Q ħ, equation (1), M1 (UNTRACED). Law list on the page (7.6): the hadron identity (IMPORT; a check only), baryon-number keeping (AXIOM), the Standard Model's symmetry and transitions, constituent quarks, the two dictionaries, search inference (IMPORT), ionization identification (UNTRACED, unused), the pair-energy gradient (retired), the earlier Collapse laws (set aside), the phase map (UNTRACED), the spin parity and flavour regularities (OBSERVED; n3, n5). Nothing rests on the first paper. No entry of PHYSICS_KNOWN_FALSE is stated.

## The audit of the page's own Lean (by reading; no build)

Held here (cards C1, C2 and their family in the scratch drafts) and routed here (`classified_residual`):

| Statement | Verdict |
|---|---|
| `history_total_kept` | ON CHAIN (claim (c), 3.3) |
| `history_total_kept_iff` | ON CHAIN (3.3's converse; `history_total_kept` is proved through it) |
| `separate_readings_match` | ON CHAIN (claim (d), 3.4) |
| `Step` (def), `residual` (def) | STEP |
| `history_one_roll` | DUPLICATE: conjunct 1 is the axiom on one occurring roll, conjunct 2 is `face_condition_of_conservation`; kept only as the card's N = 1 test |
| `reach_residual` | DUPLICATE: one line from conjunct (1) of `separate_readings_match` (d := (target − D)/2) |
| `roster_parity` | SPECIFIC: the 41 named rows (a constraint check); its general form is `separate_readings_match` (3), on file |
| `classified_residual` (the library's; its constraint routed here) | SPECIFIC: a kernel check on 41 names; no claim is proved from it |
| `history_mixed_control` | UNUSED by any claim: the card's negative control, one line from `mixed_every_whole_outcome_changes` with the axiom |

Numbers: 10 statements; ON CHAIN 3, STEP 2, DUPLICATE 2, SPECIFIC 2, UNUSED 1. The called statements (held elsewhere) keep their holders' verdicts (Section 5's class column).

## Candidate insights

1. **C1 is the history form of every "kept in every collapse"** (DERIVED with carrier, `history_total_kept`, proved in scratch): any document that keeps a total at each collapse (charge, energy, momentum, signed B) gets it on every finite history with no new proof. Would settle: R214's citers (object-collapse 3.4 (i)); any "kept over time" row for charge (pattern-charge L3, space-charge 3.3) and the history clause of collapse-decay and collapse-fusion.
2. **The missing "share" definition is behind ATTR-READ too** (candidate; the same gap as quark-attributes' insight 1): what a whole's reading is as a statement about its wave on each space sits under ATTR-READ (n1), the flavour readings (n2) and quark-attributes' SHARES. One definition would settle the n1, n2 rows here and SHARES there.
3. **Granularity tests the flavour construction** (DERIVED with carrier, C2 with `pattern-charge` 3.2): on the standing-wave axiom every matched admitted whole has 2I₃ + B + H_f even; any flavour Form must pass it. Bears on the n2 row and on quark-attributes' C5 (the flavour candidate's closing).
4. **D-SPACE or D-JOINT again** (candidate): 3.4's integrality per space and 3.7's binding test both turn on it; one answer settles R053 (TRIP-DOMAIN), EP-12 and quark-attributes' insight 4.
5. **Stability is the meeting of Granularity's admitted set and the Collapse's kept totals** (HINT, the author, 16 November 2026: "The stability comes from the small amount of admissable possibilities that are passed from granularity to collapse."): `proton_endpoint` with D-2 already carry the Collapse half for every n; the ordering (which wholes are admitted at which rest energy) is the Granularity half, today an IMPORT. Would settle the 3.8 ordering row and bear on R253 and B15.
6. **Already on file, cited, not new:** central insight 6 (the Collapse keeps every conserved total; how it works is out of scope), 5 (Granularity's whole turns: 3.6 (ii)), 3 (changes act at once: E4), S4 (the attributes just are: baryon number is none of them).

## Object properties (OBJECT_PROPERTIES.json, 20 rows)

Collapse 8 (keeps every kept total, DERIVED from the axiom; on every history, DERIVED in scratch; ROLLS-OCCUR, JUST IS candidate; which total is B, NOT YET UNDERSTOOD; groups its outcome into wholes, NOT YET UNDERSTOOD (only that it does is needed); acts at one moment separately on each space, JUST IS candidate; flavour-keeping versus changing, NOT YET UNDERSTOOD; zero odds without the totals, DERIVED in scratch). Granularity 5 (whole numbers from admission, DERIVED; whole charges, DERIVED on the axiom; the winding's parity, NOT YET UNDERSTOOD; the negative branch, NOT YET UNDERSTOOD; the admitted rest energies, NOT YET UNDERSTOOD). Geometry 7 (seven spaces with B none of them, JUST IS candidate; free evolution as a phase map, UNTRACED; a signed B reading, NOT YET UNDERSTOOD; the flavour readings, NOT YET UNDERSTOOD; convex free sets, HINT for electric; the pairing, NOT YET UNDERSTOOD; one clock, HINT).

## Rebuilds (BUILD_COMMON_v2 item 4)

Earlier page: `SITES\general-relativity\Bridge\Baryon-Number-Constraints\index.html` (v2.1.0, 27 November), visible text read whole. Approved prose: none (the SPEC's search; it went out under the standing go of msg_667). Copied word for word: only the author's quotations (msg_666, msg_660, msg_112), each a HINT, checked against his archives. Where it said more or less than today's carriers (the page's 7.7; for the next-release list; nothing published changes): said less on baryon keeping ("ROOT PREMISE" then, AXIOM A3 item 5 now, with C1 on every history); said less in its 1.3 (the lattice, one unit ħ and one T are now carried; the common clock is a HINT, GEO-C-5 missing); said less on the charge image (now whole steps on admitted wholes, and the evenness test); said less on matching (now C2 with parity); said more on the packet number's event clause (on C-END, set aside, d1); said more in labelling the interval, spin and Granularity premises as IMPORTs from other constructions (now SELECTED, UNTRACED or AXIOM at their own labels); retired its pair-energy force and its seven steps as a DEFINITION; moved its thirds, spin and cancellation material to their holders.

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 58 public Lean links (7 lines), each opening its declaration in the local clone of `particle-reconstruction-lean-proofs` at v1.2.0; 87 index-repository links to 16 files, all present; 107 ids, unique; every required id present; E1 to E4 with five parts, part 1 IMPORT; a hypotheses table in each of 3.1 to 3.11; 0 message numbers; the brief's words: 0 in our own sentences (reported only: 10 "match" in the sense of C2's matching or a check's verdict, 6 "constituent" on the comparison side, 1 hedge inside the author's quotation).
- `tools\check_quotes.py`: 15 quotations of the author, all found in his archives; 5 quotations of files, all found (`CHECKS_quotes.txt`).
- `build.py`: the public statements and their copies in the patterns root are identical (no drift). Four definitions are in Appendix C without a link in the text (Step, Conservation, residual, proton_endpoint_goal): by intent.
- `project\tools\check_words.py`: 0 hits.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 2, VALUE 7; every hit read. CHOICE: "twice the charge" (×2), the factor 2 the identity itself carries (a number the mathematics produces). VALUE: "b = s = c = d = 1" (×2), the coefficients the named observed rows fix (a constraint check); "k = 2, 3, 4" (×3) in Picture 5's description, the three nuclei's constraint values; "d = 3" (×2) inside Appendix C's Lean statement of `net_count_integrality` (the tool reads "2*u - d = 3*m").
- `project\tools\check_local_links.py`: 137 local links, 60 web links, 0 problems.
- Rendered with headless Edge, light and dark, 13 blocks each, looked at: top and claim box, E1 to E4, the five pictures, 3.3, 3.6, Sections 4 and 5, 7.5, Appendix C. Fixed after looking: Picture 2's axis label ran into a stretch label and its legend crowded (moved); Picture 5's helium labels overlapped (moved, width widened). Picture 1 sits left in its frame (legible; left).
- Numbers recomputed here with exact fractions (not a3): the two dictionaries' columns and the mixed −5/6, 7/6; the event balances of Λ⁰ → pπ⁻ and D⁰ → K⁻π⁺ (D = 0 on both); Picture 1's 41 coordinates read from the roster, all on the diagonal.

## For the author

This page is the rebuilt "How the Geometry obeys the constraints from baryon numbers". It writes down exactly what is observed about baryon numbers and uses each observation as a test on the Geometry (your first kind of observation, a constraint). What the mathematics already gives: any total the Collapse keeps at each collapse stays the same over a whole history, and the hadron relation between charge, isospin, baryon and flavour numbers can be met by separate spaces without merging them, which also gives a new parity test any flavour construction must pass. What is not yet understood: which reading of the Geometry carries baryon number; the electric modes and the colour loop have room for it, but room proves nothing, and each candidate on file fails on an observed pair. Your hold on proofs is kept: the two new statements are drafted and checked in scratch, not frozen.

**Question B9, already with you, restated in full; not new.** The Bridge pages published on 27 and 28 November, among them "How the Geometry Obeys the Constraints from Baryon Numbers", were written before the axioms of 1 December and the standing-wave axiom of 2 December. Now that the new document on baryon-number constraints exists as a working page, does the published page become a short page that says it has moved and links to the new document, as you set for the older relativity pages, or does it stay as published history beside it? Until you answer, nothing is moved, and the new page uses the earlier one only as a hint and a source to trace. Searched: the SPEC's searches (both archives for `bridge page|moved page|older page|old pages|baryon`; report folders `bridge`, `moved`); Catalog: the SPEC's line (nearest Q04:B9, `plan\04_QUESTIONS_FOR_CHRIS.md`:81).

## Tokens

Roughly 230 000 tokens of context at the end of the run (the brief and its additions, THEORY_COMMON, the step briefs' T7 and standing additions, PROOF_GATE, GR_PROMPT sections 1 to 4, the template, the model build's hand-back and tools, the SPEC whole, the earlier page's visible text, nine of the author's messages, the A3, A2 and attribute rows, the CENTRAL_INSIGHTS list with insights 5 and 6, the register rows, the Lean statements cited (in parts of eight files), the drafts' C1 and C2 sections and their checks, rows of nine other SPECs, the renders looked at), and about 80 000 written (twelve parts, five pictures, five programs adapted or written, the two JSON files, this file). No sub-agents.
