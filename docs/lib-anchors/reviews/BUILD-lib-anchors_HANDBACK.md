# BUILD-lib-anchors · hand-back

**State:** DONE (first pass, wave 8, Part XI), Sunday 6 December 2026, started 14:45 PST, written 15:18 to 15:25 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the page carries G, G𝓜 at infinite distance, equal fall and each observer's own causal boundary in its deciding observations); PROOF_GATE read. The page `docs\lib-anchors\lib-anchors.html` is built from `parts\` and `tools\values.py` by `tools\build.py`, in the article template's order (claim box C1 to C11; header; the block on established physics, E1 to E4; Sections 1 to 7; Appendices A to C; four pictures). The data companion `lib-anchors_data.json` (every digit, machine readable: the anchors table, every evaluation, the defined values with C's number, the 282 rows of the objects' constants tables, the register of 27, the cited Lean) is built from the same table. It derives nothing new and proves nothing new (N = S = W = T = 0). `OPEN_PROOFS.json` (21 rows) and `OBJECT_PROPERTIES.json` (18 rows) written. All checks clean; rendered in light and dark (14 blocks each) and looked at. No sub-agent; no file outside `docs\lib-anchors\` changed (in it: `parts\`, `tools\`, `renders\`, `reviews\`, the page, the companion, the two JSON files); no Lean written, no `lake build`, no push. NEXT: the wave-8 pass; the independent review of the page (T8); then the batch (c1 first).

Paths below are under `TR\docs\lib-anchors\` unless they start with a drive letter or name another document.

## The title, and why it is that strong

- H1: the index entry's name, **The anchors** (the index text quoted under it; the author has given no title).
- Working title, the SPEC's F.1 unchanged: *The Anchors: Planck's Action (One Unit s = ħ for Every Space), C and One Registered Vibration Fix Every Unit, Each Needed and None Following From the Other Two; G as CODATA 2022 Prints It; κ_Q Exact From the SI's e and h; Every Fixed Number With Its Full Value, Uncertainty, Unit, Source and the Observation That Tests It; the Vibration Not Yet Registered.*
- Why that strong: each clause is a carrier's: `three_fundamental` with `fundamental_of_rescaling` (every class closed under a change of units); the standing-wave axiom with the SI's h; the author's yes on G (3 December 2026); κ_Q on AN-7's relation e = κ_Q s* (IMPORT) and the SI's definitions (E18, applied by the project manager's K1); every evaluation recomputed. Its conditions are in the state line and the claim box ("every unit" is the class of `three_fundamental`; "κ_Q exact" rests on e = κ_Q s*; "every fixed number" is every number an observation or a definition fixes in the library).

## Each claim with its carriers

| Claim | Carriers |
|---|---|
| C1 three anchors fix every unit; every derivation ends at an anchor; the distinguishing input is an observation (on SCOPE) | `three_fundamental`, `fundamental_of_rescaling`, `unique_units`, `unit_derivation_ends_at_anchor`, `distinguishing_input_is_observation` (FUND-1, public v1.2.0; held by units-distance-velocity 3.1 to 3.3) |
| C2 AN-1: s = ħ for every internal space; h exact; ħ = h/(2π) at 40 digits | the standing-wave axiom (AXIOM; "merge", msg_1090); registry 3.1 (msg_874); the SI's h (Document 6's reference section 4); evaluation in `tools\values.py` |
| C3 AN-1's test: `millikan_inverse`; the published-charge route 16298900/18931629 % below ħ, 1.736822699993180113210120711996180863398 of Millikan's maximum; the sodium-slope route (D2) 0.8384699489572549851690060449709549546892 % ± 0.5383803762590923997901899539032738063294 %, 1.557393222210882065674347774149228421696 of its uncertainty | `millikan_inverse` (MIN-1, public); candidate 2 [C5]; DATA-1 and E19; SERIES-ALIGN-5's D2 (`d2_slope_route_output.txt`); every digit recomputed (AGREE) |
| C4 AN-2: C exact by the SI's metre; value in the companion only | Document 6's reference section 3.1 and 4; candidate 2 [C8]; the author's msg_872 and msg_1224 |
| C5 AN-3 not yet registered; Δν_Cs and the metre beside it | registry 3.3; candidate 2 [C2]; A7 (already asked; msg_1385) |
| C6 AN-4: G as CODATA 2022 prints it; AN-5 at infinite distance | Document 6's reference sections 3.2, 3.3, 4; msg_1225; candidate 2 [C1], [C12] |
| C7 AN-7: κ_Q = 2πe/h exactly; the slope its test (0.3714969439853995233638965259202849003436 of the maximum; with D2's slope 0.4000798957895331743811807522434235915841) | SPEC T.4.2; erratum E18; THEORY_COMMON 2a; `q_si_values` (e on file, IMPORT) |
| C8 the register: 5 fixed, 22 not; R-1 to R-6 on the table on file; c1 to come | `fits_shift`, `nonempty`, `Split.P5.constants`, `exact_set_kept`, `rank_no_rows`, `torsion_fixes_G` (public v1.2.0); SPEC T.5; `physical_scale_count` |
| C9 the other numbers (AN-8, AN-10, MU fixed; AN-5, AN-6, AN-9, TAU, W, Z, CA-1, CA-2 not) | candidate 2 (AN-8, [C9], [C11]); SPEC T.2 (MU on TISHCHENKO 13, queue U3; TAU, W, Z queues TA1, W3, Z1); central insight 36 |
| C10 levels 2 to 4 | `OBSERVATIONS_v0.1.md` Parts 2 to 4 with candidate 2's corrections; DO-1 and IO-1 to IO-3 rebuilt from `own_length_surface_of_every_observer` (public, REV-9, REV-10), Document 10's T1.5 and A3.2 |
| C11 full precision | `tools\values.py` (42 evaluations, 8 exact fractions, all AGREE); the census rows read at `census-ed5\census.csv` (CEN-0007, 0013, 0033, 0477, 0479) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9: said here in so many words)

- **Nothing weakened.** Every carrier's statement is on the page at its strength.
- **Added beyond the SPEC (stronger, from files on disk):** κ_Q's route (i) and its test with D2's slope (0.19964…% below h/e; `d2_slope_route_output.txt`), beside the printed 4.128 the SPEC carries; the exact images of τ ∓ δτ for λ_μ, beside the carriers' derivative form δλ = δτ/τ² (the carriers' propagation by the derivative is named as their choice, not removed); the census's database digits for the Higgs, tau, pion, proton and neutron in the list of cuts.
- **Form:** the SPEC's F.6 says "reference form (B12's default), not the seven sections"; the brief says the template's order. The page keeps the seven sections and builds the page and the companion from one table, so either answer to B12 moves sections, not content. Said on the page's state line.
- **DO-1 and IO-1 to IO-3 rebuilt in this first pass (SPEC a6)**, for review: DO-1 as an emission from a place inside one observer's own surface and outside another's, registered by the second (tests GR5, the merge); IO-1's reason carried only at Document 10's T1.5 (round class, no amount outside) with the general class owed (Document 10's O1); IO-2's reason a property of the Collapse (HINT, listed); IO-3 on A3.2 (AXIOM). The observations file's reasons from the second paper are not carried (HINT). IO-4 retired as the SPEC says.
- **c/a** is carried from candidate 2's 80-digit evaluation, not recomputed (the CSV reduction was not rerun here); said on the page (7.8).
- **The quotations of the files' published lines** (the electric, spin, inertia and gravitational-coupling summaries, the Units page) are named by line and paraphrased, not quoted, except AXIOMS_GR v0.4 line 97 (checked).

## Where the earlier pages said more or less than today's carriers (BUILD_COMMON_v2 item 4; for the next public version; nothing published changes)

No page for the anchors was published. Listed (7.7): AXIOMS_GR v0.4 line 97 and the gravitational-coupling summary line 204 (G by Cavendish: now CODATA 2022); the Units page line 64 (three fixed by historical readings: now five by anchors, the readings as tests); the electric summary line 193 (s_Q by the oil-drop step: now s = ħ by the axiom, Millikan its test); the spin summary line 221 (s_S not yet fixed: now FIXED by AN-1); the inertia summary line 206 (C not yet fixed: now FIXED by AN-2). Each is weaker than today's carriers; none is stronger. Also for the next public version: `spin_owner_differences`'s neutron digits (public read-back; pattern-spin's finding).

## Owed items, with holders

1. c1, the register regenerated (here; after the hold). 2. a4, the library's table of `Constants.json` (here; feeds c1). 3. a5, the objects' constants register generated from the edition frozen at build time (here; software; today's tally is generated from candidate 2). 4. a8, the read-backs' docstrings (the patterns root's one Lean writer). 5. a9 and a11: AN-11's list and registry 3.5's wording brought to the 22; errata E1 to E19 into the next versions of the anchors, observations and object files (the fix round; never in place). 6. The independent review of the register's statements and `millikan_inverse` (the batch). 7. The sources (OPEN_PROOFS row 20; the SPEC's "For Codex" 1). 8. A7 (the author). 9. Document 6's 6.5 and its reference section 3.2 point 3 (gr-field-equations, Document 6). 10. Document 10's O1 (gr-doc10-causal-boundary). 11. r apart from p (collapse-decay). 12. Equal survival of partners (R789). 13. The quark-up copy of the register removed (quark-up L4).

## Every premise the page uses, labelled, and whether Granularity or the Collapse could carry it

| Premise | Label (DERIVABLE / JUST IS / OBSERVATION / IMPORT) | Granularity or the Collapse? |
|---|---|---|
| one unit s = ħ for every space | JUST IS (registry 3.1) with AXIOM (standing-wave) | Granularity's own (ledger G03) |
| Planck's action as the anchor | OBSERVATION (OBSERVED, used as the anchor) | anchors Granularity's unit |
| C the unit of every speed | JUST IS (registry 3.2) | no |
| one registered vibration | JUST IS candidate (registry 3.3), not registered | Granularity: whether it is also the least size (UNIT-OR-FLOOR) |
| the SI's defining h, e, C, Δν_Cs | IMPORT (DEFINITION) | no |
| CODATA's adjustment of G | IMPORT | no |
| r²·g → G𝓜 as r → ∞ (A4) | OBSERVATION | no |
| e = κ_Q s* | IMPORT; DERIVABLE candidate | Granularity: the least step on K_Q read as the unit of charge (not on file) |
| L1 (limit form), L5, L6, L7, L8, L10, L15; I1 to I3 | IMPORT | no (laws of instruments) |
| Pavan's corrections; λ = 2d sin θ; MuLan's evaluation | IMPORT | no |
| the three-point reduction of c/a; the register's rows | IMPORT (UNTRACED as physics) | the register's rows are the Geometry's Forms (not traced) |
| the CPT pairing | IMPORT | the Collapse: equal survival of partners (R789, candidate) |
| lifetimes fix r·p only | DERIVABLE (DERIVED: `rate_anchor`, checked draft) | the Collapse (C60) |
| SCOPE (FUND-1) | as units-distance-velocity 3.2 labels it | no |
| A3.2: a reading belongs to its observer | JUST IS (AXIOM) | no |
| a registration registers one place | JUST IS candidate (HINT in the files) | the Collapse (ledger C29's neighbourhood; listed, not derived) |
| each observer's own causal boundary | DERIVABLE (DERIVED, `own_length_surface_of_every_observer`) | no (the Geometry, f · dr) |
| every evaluation | DERIVABLE (arithmetic) | no |

## Lean audit (BUILD_COMMON_v2, addition 1; by reading, no build)

The statements this document holds:

| Statement | Verdict |
|---|---|
| `Patterns.Finite.Ranks.rank_no_rows` | ON CHAIN (C8, R-5; GENERAL, pure mathematics) |
| `Pilot.P.Constants.fits_shift` | ON CHAIN (C8, R-1; instance of `dot_add_of_qdot_zero`) |
| `Pilot.P.Constants.nonempty` | ON CHAIN (C8, R-2) |
| `Pilot.Split.P5.constants` | ON CHAIN (C8, R-3) |
| `Pilot.P.ManualFlavour.exact_set_kept` | ON CHAIN (3.8, R-4) |
| `MinimumScale.Units.millikan_inverse` | ON CHAIN (C3; GENERAL) |
| `Pilot.P.Constants.dual_ok` | STEP (inside `nonempty`) |
| `Pilot.Fixes.Constants.κQ`, `.sQ`, `.G` | STEP (inside `Split.P5.constants`) |
| `Pilot.ForAll.P7.torsion_fixes_G` | DUPLICATE of `Pilot.Fixes.Constants.G` (which it calls; its hypotheses on f are unused); after [C1] no claim needs it (history) |
| `InternalWaveSpeed.historical_electric_numerator` | DUPLICATE of `Pilot.Fixes.Constants.sQ` (the numerator follows from θ.sQ = φ.sQ) |
| `Pilot.Proof.P5.exact_flavour_set` | DUPLICATE of `exact_set_kept` (a one-line wrapper) |
| `MinimumScale.Units.millikan_training`, `millikan_action` | SPECIFIC (read-backs; general form `millikan_inverse`) |
| `Patterns.Finite.Historical.training_sQ` | SPECIFIC (bracket on the printed 4.128; general form `millikan_inverse` with the exact rationals) |
| `Patterns.Finite.Numerics.q_si_values` | SPECIFIC (16-digit evaluation; the page carries the exact 2πe/h) |
| `Patterns.Finite.Ranks.physical_scale_count` | SPECIFIC (a read-back of the register's definition) |
| `Patterns.Finite.Ranks.oil_alone_family` | UNUSED (GENERAL; no claim here needs it) |

Numbers: 19 verdicts: ON CHAIN 6, STEP 4, DUPLICATE 3, SPECIFIC 5, UNUSED 1. Not cited and SPECIFIC as history (SPEC T.8): `Ranks.historical` and its companions; `Historical.*` read-backs; quark-up's second copy of the register (DUPLICATE, its task L4). Called and audited by their holders: FUND-1's five, `Pilot.Lin`'s four, `fixed_amount_conserved_iff_fdr_zero`, `own_length_surface_of_every_observer`.

## Candidate insights

1. **Most of Millikan's distance below ħ is on the charge side (candidate; arithmetic on printed values and the SI's exact e, h and C; not on the page).** The sodium-slope route factors exactly as s_Q/ħ = (Δ/e)·(S/(h/e))·(299.792458/300), with e in statC exact from the SI. Of the route's 0.8384699489572549851690060449709549546892 % below ħ (D2 slope), the three factors lie 0.571321853511900990034552 % (the charge Δ against e: L6, the drag law and the viscosity), 0.19964058696861775805408 % (the slope against h/e: L5) and 0.0691806666… % = (300 − 299.792458)/300 exactly (L8's 300 against C's number: QS-14) below one; their product gives the route's value at every digit computed (25 shown). So DO-16 (a charge reading without the drag law) bears on most of it, and QS-14's answer moves the route by 0.0691806666… % exactly. Rows it would bear on: OPEN_PROOFS row 8 (which premise carries the distance); QS-14.
2. **Printed or held digits: one reading for the series (candidate; already on file as particle-electron's candidate 3 and particle-muon-neutrino's candidate 3; central insights v0.5 under S1).** Applied on this page: both carried, the database's digits enter a calculation or constraint (the `higgs` row in c1). The second question (which of two evaluations enters a constraint) stays open. Rows: R762, R827, R708, R462; OPEN_PROOFS row 21.
3. **e = κ_Q s* is the one IMPORT under κ_Q's exact value, and it may be Granularity's** (candidate): with Granularity's whole units on K_Q (Q = n s*), the least electric step read as the unit of charge would make κ_Q DERIVED plus DEFINITION instead of IMPORT plus DEFINITION; the same relation sits under unit-electric-charge's item 1 and quark-up's PORT 6. Rows: OPEN_PROOFS row 9.
4. **Equal survival of partners** under every pooled lifetime (TAU, the muon's average, W, Z): cited, not new (particle-muon's candidate 4; R789).

## Checks

- `tools\values.py` (`reviews\CHECKS_values.txt`): 42 evaluations at 120 digits against their carriers' 40 (or 29) digits and 8 exact fractions: DIFFERS 0.
- `tools\check.py` (`reviews\CHECKS_check.txt`): PROBLEMS 0 (133 public Lean links to 26 declarations, each line a declaration of that name in the clones at v1.2.0 and gr-site-v2.26.0; 14 index-repository links; 0 placeholders; 125 unique ids; E1 to E4 in form; hypotheses tables in 3.2, 3.3, 3.6, 3.7, 3.8; 0 message numbers; 0 words of the brief in our own sentences; the 69 values used all on the page as computed; 17 anchor rows on page, table and companion). Reported, not failed: "agrees" (12, all of "a point agrees with all observed data" or AGREE of the checks).
- `tools\check_quotes.py` (`reviews\CHECKS_quotes.txt`): 17 quotations of the author, all in his archives; 28 other quotations, each in its file (or the page's own working title; one a symbol); 10 objections in p.obj apart. NOT FOUND 0.
- `project\tools\check_words.py`: 0 in our own sentences (1 in the author's quoted words). `check_numbers.py`: APPROX 0, CHOICE 35, VALUE 193; every CHOICE read: "two points" inside ∀ statements; "three objects"/"three object files" (the theory's name); "two bodies", "one place", "both observers", "one observer's own surface", "both of its places", "six points" (the forms of observations and reductions); "every pair of observers", "one surface", "one finite value" (the carriers' forms); "one metric", "one proper clock" (general relativity's premises, comparison side); "one full value per constant" (the library's holding of numbers). None is a proof's chosen case. VALUE: printed values, exact values and evaluations, and Appendix C's Lean text. `check_local_links.py`: 82 local, 133 web, 0 problems.
- Rendered with headless Edge, light and dark, 14 blocks each (`renders\`), and looked at: the four pictures, the top, the anchors table, 3.3, 3.8, 3.9, Sections 4, 5, 7, Appendix B. Fixed after looking: Figure 1's dashed edges crossed its centre text; Figure 3's cell labels overlapped the subscripts; the anchors table overflowed its column. Each re-rendered and looked at again.

## For the controlling session

1. **Printed or held digits** (7.4) applied as rule 11 reads (the database's digits enter), as the SPEC applied THEORY_COMMON 2a to κ_Q: the author may overrule it; the second question (which evaluation enters a constraint) is not decided.
2. **c/a** was carried, not recomputed; the CSV reduction could be rerun in the batch.
3. **DO-1 and IO-1 to IO-3** are rebuilt here for the first time (a6): give them to the page's reviewer with Documents 10 and 11 beside them.
4. **The Pilot's table on file** still fixes by three historical rows; every exported state here is the library's five, which c1 must make true in Lean.

## For Codex

The sources of OPEN_PROOFS row 20 (none touches general relativity except TOR, Bertozzi, Ives and Stilwell, Alväger, which are Claude's by the division): the SI's e at the BIPM's page; MuLan's printed uncertainty and its kind; Dewey and Kessler 2000; Millikan 1913's Table IV and 1916's Table I; Parthey 2011, Beyer 2017, Lee 2002, S016CMR; 0.3048 m per foot at a NIST page; F1.1 to F1.3's data sets. Software: a5 (the objects' constants register generated from the frozen edition) and the generator run for c1 after the hold.

## For the author

This is the page that keeps every number the theory reads from the world: Planck's constant (the one unit of every internal space), C (exact, not printed, as you asked), G as CODATA 2022 prints it, κ_Q exactly from the SI's e and h, the muon's decay constant, and the rest, each with every digit, its uncertainty, where it was read and the second observation that tests it. The third anchor, what small is, still waits on your A7 (not asked again). Of the 27 constants of the seven spaces, five are fixed and 22 wait on named readings. One finding worth your eye: Millikan's results lie under 1 per cent below ħ, and by exact arithmetic most of that gap is on his charge side (the oil drops), not his slope.

## Tokens

As best I can tell: about 260 000 tokens read into context (the brief and BUILD_COMMON_v2, THEORY_COMMON, the step briefs' T7 and additions, PROOF_GATE, GR_PROMPT, the template, BUILD-DOC11, the SPEC whole, candidate 2's sections 0 to 2 and 8.4, the observations file's Parts 2 to 4, Document 6's reference sections 3 and 4, the register, ledgers and central insights v0.5 by search and in part, the wave-7 hand-backs by search, the sibling's tools, the Lean at the cited lines, the renders looked at) and about 110 000 written (twelve parts and four pictures, five programs, the page's companion by program, the two JSON files, this report). No sub-agent.
