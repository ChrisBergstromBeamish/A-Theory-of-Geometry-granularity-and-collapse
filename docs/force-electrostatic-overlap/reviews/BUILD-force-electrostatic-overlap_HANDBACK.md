# BUILD-force-electrostatic-overlap · hand-back

**State: DONE (first pass), Sunday 6 December 2026, 06:46 to 07:22 PST (by `date`).** The page `docs\force-electrostatic-overlap\force-electrostatic-overlap.html` is built from 12 parts and Appendix C (generated from `plan\FROZEN.json`); `OPEN_PROOFS.json` written (43 rows). THEORY_COMMON read; GR_PROMPT.md read (the page uses A3.1, A3.2, A3.4, the clock rate, the bridge, law (T), Theorem B, and touches general relativity's premises GR3, GR4, free fall and Einstein–Maxwell). PHYSICS_RULES 7 to 14 (handed at start), PROOF_GATE whole, the article template, T7 and the standing additions, BUILD-DOC11_MESSAGE. No sub-agents. Nothing written outside `docs\force-electrostatic-overlap\`; no SPEC, derivation, FROZEN file, Lean root, HANDOFF or FOR_CHRIS changed; no `lake build`; no push. Checks: `check.py` PROBLEMS 0; `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 2 (both read: the two printed constants); `check_local_links.py` 0 problems; `check_L.py` REGION 2, both referenced; the author's 18 quotations found word for word in his archives. Renders: light and dark, looked at (section 6). NEXT: the independent review of the page (T8), then the one edit round; the Lean of the six frozen cards with the patterns root's and F-2's root's Lean writers.

## 1. The title, and why it is that strong

*The Electric Force Between N Charges as the Offset of the Collapse's Odds: Like Charges Repelling and Opposite Charges Attracting Holds Exactly When the Part of the Offset Odd in Both Signs Exceeds Four Signed Sums of the Other Parts; for a Factor That Is a Function of Place, No Offset for Any Share in a Region Exactly When the Factor Is the Same Throughout It; Circular Electric Waves of Opposite Sense Add With No Cross Term at Any Phase; Every Offset Bounded at Every Separation*

The index entry stays the author's ("How the electrostatic force flows naturally from the overlap.") and is shown above the title. The SPEC's working title (F.1) was written before the two derivations; the page's title says the strongest statement the carriers now hold, and nothing more:
- "the Offset of the Collapse's Odds": the force is the offset (the author's definition, 30 November 2026; F-2 (i), `offset_eq`).
- "Holds Exactly When ... Exceeds Four Signed Sums": RA-1 (ii), `e4i_iff_parity`, frozen, GENERAL for every function of the signs (for a receiver and a source with every other sign held). The title does not say that like charges repel because of the overlap: what gives the sign table is not yet understood.
- "for a Factor That Is a Function of Place ... Same Throughout It": LF-2, `offset_zero_on_region_iff_factor_const`, frozen, GENERAL for every region; the condition "a function of place" (correction 2 of CHECK-DERIVE-LOCAL-FACTOR) is in the title. The F.1 wording "the null inside a charged shell fixes the inverse square" is not used: after LF-2 the null fixes a flat factor inside, and the inverse square is of the acceleration, through F-4 (CHECK-DERIVE-ROUTE-A objection 17).
- "Circular Electric Waves of Opposite Sense Add With No Cross Term at Any Phase": LF-4 (iv), `circular_mirror_no_interference`, frozen, GENERAL, on the Form of K_Q and CIRC (UNTRACED, named on the page).
- "Every Offset Bounded at Every Separation": F-2 (iv) (card frozen in `force-gravity-overlap`; E-5 to come).
- Nothing stronger: card E-3, the local factor itself, is owed; the subtitle and claim item 7 say so.

## 2. Each claim with its carriers

| Claim (claim box) | Page | Carriers | State |
|---|---|---|---|
| 1. The offset Cov_p(x, w)/E_p[w]; flat factor gives no offset; centre in the hull; bounded at every separation | 3.2, 3.6 (i) | F-2 (`force-gravity-overlap`; (i) `offset_eq` public, `filtered_mean` patterns root); E-5 | F-2 card frozen, Lean to state; E-5 to come |
| 2. No interaction of the family U = J_QΩ moves a centre; one route | 3.3 | `space-charge-coupling` e1 (v), (vi); `receiver_centre_fixed_controls` | e1 to freeze in its holder; mathematics proved (patterns root) |
| 3. The sign table, exactly | 3.5 | RA-1 (`parity_decomposition`, `e4i_iff_parity`, `e4i_parity_necessary`, `e4i_parity_sufficient`, `equal_sizes_iff_parity`); DERIVE-ROUTE-A §5 as fixed (C1, C2); E-4 (i) OBSERVED | frozen; proved in scratch; one check |
| 4. The shell null as a flat factor; on route (a), the integral of f · dr zero inside | 3.5 | LF-2; `same_clock_iff_fdr_integral_zero`; DERIVE-LOCAL-FACTOR §5 as fixed (correction 2) | frozen; proved in scratch; one check |
| 5. The cancellation: no cross term at any phase for circular opposite charges | 3.4 (b) | LF-4 (`like_pair`, `mirror_pair`, `circular_iff_no_mirror_cross`, `circular_floor`, `circular_mirror_no_interference`); DERIVE-LOCAL-FACTOR §7 as fixed (correction 8, widened) | frozen; proved in scratch; one check |
| 6. The tilted mean; an inverse-square gradient never gives an inverse-square offset per collapse | 3.6 (iii) | RA-4 `tilted_mean_mono` (nondecreasing, Lean); strict, derivative, bound, not linear (prose, script P6, check X7a to X7d); reading as fixed (C7, C8) | frozen (nondecreasing); strict form not yet in Lean |
| 7. E-3 owed; route (a) an instance of F-2 with C2; no derived or selected entry has a doubly odd part with a sign the charges fix | 3.4 | LF-0, LF-3; RA-2 `route_a_reversal_iff`, `source_as_receiver_iff`, `mixed_part_sign`; RA-3 (`stationary_odd`, `stationary_interaction_even`, `source_reversal_same_equation`); DERIVE-ROUTE-A §7 as fixed (C3 on PAIR-ONLY, C6) | E-3 owed; RA-2, RA-3 frozen; proved in scratch |
| Routes (b) to (e), the filter, LF-C1 widened, A4 readings, the stop | 3.4 | LF-5 to LF-9; LF-C1 (`lfc1_signs_one_size_iff`); DERIVE-LOCAL-FACTOR §§8 to 16 and DERIVE-ROUTE-A §§9, 11 as fixed | derived, checked; no card of their own |
| The block on established physics, E1 to E6 | top | DERIVE-LOCAL-FACTOR §19 (fixes 12 to 15), DERIVE-ROUTE-A §12 (C11, C12), SPEC E1 to E4 | each premise IMPORT, as its holder states it |
| The alarm (7.9) | 7.9 | DERIVE-LOCAL-FACTOR §23 as fixed (fix 9) | reported |

Every result is stated at its fixed strength: each narrowing of the two fix rounds is carried (LF: corrections 1, 2, 6, 7, 9, 10, 18, 20; RA: C1, C2, C3 (PAIR-ONLY, the one DOES NOT AGREE), C4, C8, C10), and each widening (LF: 8, 17; RA: C6a, C3d's change form, X7f's reverse direction, C9, C11, C12). PAIR-ONLY is a named premise, UNTRACED, in the premise table and at every place RA-2 (iii) is applied.

**Where the page says less than its carrier:** none that I know of. Four places I first wrote shorter and then restored to the carrier's full statement before hand-back: F-2 (iii)'s strict clause; LF-3 (ii)'s "whether each make's local factor is its own 1/f_k is not on file"; LF-10 item 7 (route (a)'s coefficient on every surface of equal clock rate); and the NEUTRAL-BESIDE reading's SELF-EXCL and no-ONE-RATE bullets (E5). Left out as tests, not results: the scripts' and Lean's members (the −5/49 and +5/49 of P2c, P2d; X4's two numbers; the `example`s), which show that classes are not empty; the page says so (7.2). Read differently from the SPEC, at the checks' strength: E-4 (iii) is written as the inverse square of the acceleration (CHECK-DERIVE-ROUTE-A objection 17); the SPEC's "the inverse square beyond the spread" says the same observation.

## 3. Owed items, each with its holder

E-3 (this document; its stops below); E-4's structure and E-5 (freeze now; Lean writer of the patterns root); E-1 (after F-2, in F-2's root); E-4's selection (after E-3); E-6 (after the gate audit a6 of the forces Lean); F-2 and F-4 and C2 (`force-gravity-overlap`); e1 (`space-charge-coupling`), C-U2 (`unit-electric-charge`); M-1, M-2's review (`momentum`); OPT-JOINT (`object-granularity`); STAT or FIXED-KE (`space-charge-coupling`); a place dependence of K_E, KE-FACTOR, a place-dependent internal measure, the overlap as a quantity (`geometry-where-when-what`); the angle between spaces (the Geometry, GEO-X-17); OVERLAP-ENERGY (this document, a derivation); d1 (set aside by the author's word); A4 (`wf-born-rule`, with the author); DO-11 and the sources of a7 (observations); the Lean move L2 of the separation statements; the strict form of RA-4. All 43 rows are in `OPEN_PROOFS.json` with their fields.

## 4. Checks

- `tools\check.py`: PROBLEMS 0 (`reviews\BUILD-force-electrostatic-overlap_work\CHECKS_check.txt`): 14 public links at tag `gr-site-v2.26.0` each land on its declaration; 64 working-copy links each land on its declaration; no placeholder; ids unique, every in-page and local link resolves; E1 to E6 with their five parts; Appendix C equal to FROZEN.json for all 16 statements; no message number; no listed word in our own sentences (NOTE only: `wf-born-rule` in code; "mass" inside the author's quoted words); every p3-k has its carrier; every figure has a title and a description, and the animated ones a still fallback; 18 quotations of the author found word for word in his two archives.
- `project\tools\check_words.py`: 0 in our own sentences; 7 in Lean names (`wf-born-rule`).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 0, VALUE 2. Both VALUE hits read: h = 6.626 070 15 × 10⁻³⁴ J s (exact, a defining constant) and G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻² (CODATA 2022, as THEORY_COMMON 2a carries it); neither picks a case, and neither enters a calculation. 1 323 numerals reported apart; the number words read one by one: "two signs", "four settings" (produced by the mathematics: a function of the signs of a receiver and a source, every other held), "the angle between two spaces" (an angle is between two), "two readings", "pair" for a receiver and a source of N wholes (E-4 is a statement about every receiver and every source, the restriction of the expansion over {±1}^N), "one mode" inside FROZEN.json's text (copied).
- `project\tools\check_local_links.py`: 155 local links, 16 web links, 0 problems.
- `project\tools\check_L.py`: REGION 2, both beside "there is no difference between inside and outside L"; FORMULA 35 and OTHER 105 are subscripts and labels (L as a letter in names), read.
- `project\tools\check_quotations.py` against both archives: it reads the raw HTML and pairs the quotation marks of the HTML attributes, so its 35 hits are attribute text, not quotations; check.py (l) reads the visible text and finds all 18.

## 5. The tools

Copied from `GR-Dec 3\doc3\tools\` and adapted: `pagetext.py` (unchanged), `render.py`, `check.py` (rewritten for this page), `build.py` (rewritten: joins the parts and generates Appendix C from FROZEN.json). New: `make_open_proofs.py`. Not copied (Document 3's own): `extract_cards.py`, `verify_cards.py`, `make_exhibit.py`, `check_quotes.py`. See `tools\readme.txt`.

## 6. The renders (looked at)

Headless Edge, 900 px wide, light and dark, 15 blocks each (`reviews\BUILD-force-electrostatic-overlap_work\renders\`, 30 images; Figure 5 and Appendix C shot again after the last fixes). Looked at: the top (title, claim box), the block on established physics, Figures 1 to 5, 3.4, Section 5 and Appendix C, in both themes where it mattered. Both themes are readable; the colour variables switch cleanly (accent, plus and minus, the owed colour on dashed boxes). Fixed after looking: in Figure 1, "opposite: together, O > 0" ran past its cell and the receiver's label crossed the dashed outline; in Figure 2, two notes lay on the curve; in Figure 4, a subscript touched the line below; in Figure 5, the axes hid the sum arrow, two labels ran out of the panel, and a label called the sum arrow "dark" though it is light in the dark theme; in Appendix C, consecutive definitions ran together in one box (build.py now ends a definition at the next top-level line). Figures 2 and 5 are animated SVG; a screenshot catches one frame; with reduced motion the still frame shows. Subscripts in SVG text use baseline-shift and sit slightly low in Edge; readable.

## 7. Every premise the page uses, labelled DERIVABLE / JUST IS / OBSERVATION / IMPORT, and whether Granularity or the Collapse could carry it

(The author, 6 December: no premise leaves out the Granularity and the Collapse. The labels on the page are the six of physics rule 7; these four are the open-proofs list's.)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A3.1 (every energy added once; the complete amount the same at every moment) | JUST IS candidate: an axiom (A3), not an entry of the registry; the nearest entry is 2.1 (the Collapse obeys conservation) | The Collapse carries the converse (the Collapse keeps everything, a theorem from A3: `collapse_keeps_of_conservation`); neither carries A3.1 itself |
| A3.2 (a reading belongs to its observer; f·E in A's units) | JUST IS candidate: an axiom (A3) | Neither, on file |
| A3.4 (momentum conserved at every moment; every change at once) | DERIVABLE in its "at once" part (Document 5, Theorem A on its H1 to H4); the rest an axiom | The Collapse: registry 2.3 ("it happens at all times, and carries motion to the next frame"); momentum itself is derived from the Collapse and Granularity (`momentum`) |
| The standing-wave axiom (whole units; J_Q ∈ ħℤ) | DERIVABLE: registry 3.4 ("Granularity is derived": Q = n s*), with the unit anchored by entry 3.1 (ħ, OBSERVED) | Granularity carries it |
| Registry 2.1 (the Collapse obeys conservation; its workings out of scope) | JUST IS (entry 2.1) | It is the Collapse's own entry |
| K_Q and K_E exist (the electric and charge-coupling spaces) | JUST IS (entries 1.1 and 1.7) | Granularity supplies their whole values (entry 3.4) |
| q = κ_Q J_Q, unit κ_Q ħ | DERIVABLE (a definition on K_Q) with OBSERVATION for the unit (entry 3.1) | Granularity carries the whole steps |
| The odds' form P = p̃w/Σp̃w (P-AA-SAMPLE, chance premises) | DERIVABLE (THEORY_COMMON 2a, settled: the odds follow the curvature; `wf-born-rule`'s tasks) | The Collapse carries the odds; Granularity carries the filter p̃ |
| P-WAVE-KEPT | DERIVABLE (A4, with the author; `wf-born-rule`) | The Collapse: what a collapse keeps of a wave's share |
| MEASURE-KEPT | IMPORT (quantum mechanics on a curved space; a line of the second paper) | The Collapse would decide it against P-WAVE-KEPT (A4) |
| Card C2; law (T); the bridge; the clock step | DERIVABLE (derived: Document 6, from A3.1 and A3.2) | Neither needed |
| CARRIER-VOL (with no grid, the unit of grid volume is the carrier's own volume) | DERIVABLE candidate | The Collapse: which volume its odds read |
| OC-1 | DERIVABLE (mathematics on the odds' form; placed) | The Collapse (its odds) |
| ONE-RATE (GR3) | OBSERVATION decides (an ion clock beside a neutral clock; bodies of different make at a place); not derivable from A3 alone (DERIVE-UNITS-A2: a general counterexample) | Granularity could carry it if a make's rest amount, read in its own units, is fixed by its whole units; not on file |
| Each make's clock step | DERIVABLE (derived: DERIVE-UNITS-A2 item 3) | Neither needed |
| The Form of K_Q (P1 to P4, P6), selected | DERIVABLE candidate (the Geometry's Form), the space itself JUST IS (1.1) | Granularity constrains it (standing waves in whole units) |
| REFL (the reverse of a charge is the mirror) | DERIVABLE candidate (the Geometry of K_Q) | Granularity: the mirror keeps |J_Q| and so passes the same whole-turn test; the Collapse: no role on file |
| CIRC (circular modal states) | DERIVABLE candidate | Granularity with the floor ω|J| = E of `space-charge` 3.6 (the least energy for a whole J), and the Collapse's least step (registry 2.2) could select the floor state; not on file |
| FACTOR, SEPARATE | DERIVABLE candidate (`object-collapse` 3.5 names SEPARATE as a hidden choice) | The Collapse: it acts on every dimension (registry 2.2; `object-collapse` 3.5); whether it acts on each space separately is its question |
| PAIR-ACTION (the internal pairing is the action, energy over ω) | DERIVABLE candidate | Granularity: the action is what its whole units count in ħ |
| ONE-MODE | DERIVABLE candidate (the Geometry of a mode) | Granularity's whole-turn test reads a mode |
| PHASE-UNIFORM | DERIVABLE candidate | The Collapse: the odds over relative phases at a collapse |
| OPT-JOINT; FIBRE-ASSEMBLY | DERIVABLE (two readings on file in DERIVE-OPT; which holds is `object-granularity`'s task) | Granularity (its admission at an option) with the Collapse (registry 2.2: the Collapse chooses only among the options Granularity provides) |
| COL-13 (every wave nonzero at every place) | JUST IS candidate (settled hint, 17 October 2026) | The Collapse: it moves content and never removes it (registry 2.1) |
| OPT-PLACE (each option has a place) | DERIVABLE (GRN-OPT, to define) | Granularity defines the options |
| EQP1 to EQP5 (K_E's Form, the family), selected | DERIVABLE candidate; the space JUST IS (1.7); its constants fixed by observations (registry 3.5) | Granularity supplies whole values on K_E |
| STAT, FIXED-KE | DERIVABLE (`space-charge-coupling`: not fixed) | The Collapse's least step (registry 2.2) could settle a space at its stationary point; not on file |
| JOINT-PLACE | inside d1: set aside by the author's word | — |
| INT-VOL (the odds on an internal space read its physical size) | DERIVABLE candidate (the settled odds entry read on an internal space) | The Collapse, acting on every dimension |
| PAIR-ONLY | neither: a condition of the class (UNTRACED as a statement about any arrangement) | No role |
| READ-ONE, SELF-EXCL | DERIVABLE (for gravity answered on file: SELF-EXCL, QVET_2 FG-b1) | The Collapse: which entries its odds read for a receiver |
| P-TICK2 (acceleration = offset/τ²) | DERIVABLE (`object-collapse`, DT-16) | The Collapse (registry 2.3) and Granularity (the tick's size) |
| E-4 (i) like repel, opposite attract; E-4 (iii) the shell null; E-4 (v) α; DO-11; NEUTRAL-BESIDE | OBSERVATION | — |
| The textbook's reduction of the shell null; Coulomb's law; EP-15; superposition; the retarded form; Einstein–Maxwell's placement; F = ma as a law | IMPORT (comparison side; nothing rests on them) | — |
| MONO | DERIVABLE (mathematics for given rulers; readings only) | Neither needed |
| The author's words | HINT | — |

## 8. For the author

This page says, for the electric force, exactly what the mathematics on file carries, and where it stops. Three things are now exact: that like charges repel and opposite charges attract is a precise condition on the part of the lean that flips with either charge; the empty inside of a charged shell means a flat local factor there; and a charge and its opposite, as circling waves on the electric space, do not interfere at all, so their charges cancel and their energy adds (your words of 30 November, now a proof on the premises named). What is not yet understood is the local factor the overlapping waves set: on your route through M3,1 it stops where you set it aside (where a potential energy's rest-energy equivalent sits), and the other routes stop at named inputs. One alarm is reported on the page (7.9): the cancellation reads against one reading of your words of 16 November (an opposite pair cancelling its standing waves), which your next message qualified ("wait, it might be the reverse."). Nothing is asked.

## 9. Tokens

About 330 KB of files read (the SPEC and both derivations whole; the checks at their verdicts; THEORY_COMMON, PROOF_GATE, GR_PROMPT, the template, the build model, the FROZEN rows, the tools); roughly 180 000 tokens in context at the end and about 80 000 written, over about 90 tool calls, so several million input tokens processed in all with caching. Six renders' looks and four rebuilds included.
