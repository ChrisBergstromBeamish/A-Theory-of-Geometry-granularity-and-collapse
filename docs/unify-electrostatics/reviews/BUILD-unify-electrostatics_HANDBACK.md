# BUILD-unify-electrostatics · hand-back (wave 5, Part V)

**State: DONE (first pass), Sunday 6 December 2026, 12:45 to 13:09 PST (by `date`; the 2026 Laptop).** The page `TR\docs\unify-electrostatics\unify-electrostatics.html` (111 851 bytes; sha256 02878127ecc8e1f2…) is built from `parts\p00_head.html` to `p12_tail.html` by `tools\build.py`, in the article template's order: claim box (seven items); Requires · already proved · proves here · exports · gate report; the block on established physics E1 to E5; Sections 1 to 7 (Section 7 in ten parts); Appendices A (12 objections) and B. Four figures, one animated (Figure 2, with a still fallback). `OPEN_PROOFS.json` (20 rows) and `OBJECT_PROPERTIES.json` (19 rows) written by `tools\make_open_proofs.py`. `check.py` PROBLEMS 0. Rendered in light and dark (headless Edge, 14 blocks each, 28 shots) and looked at. Nothing derived new; **no proof of any kind written** (the author's hold of 6 December 2026); no SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS edited; no `lake`; nothing written in `patterns`, `patterns_codex` or `gemini`; no push; no sub-agents. Read: BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 whole; PROOF_GATE whole; GR_PROMPT.md read (the page uses A3.1 to A3.4, at once, the clock rate of a moving observer, and touches general relativity's premises (F), Einstein–Maxwell's placement and the retarded action); THEORY_COMMON whole; T7 and the standing additions; the article template; BUILD-DOC11; the SPEC whole (its second part is this document); DERIVE-OVERLAP sections 0, 1, 9 to 12 and its fix's hand-back section 4; SOURCE-DO11 whole; CENTRAL_INSIGHTS_v0.2 (the list, entry 4, the wave-3 additions by search); the hand-backs of `force-electrostatic-overlap`, `space-charge`, `space-charge-coupling`, `attr-magnetism`, `unit-electric-charge`, `force-carrying-excitation`; the first part's claim box; `attr-magnetism`'s claim box and E4; DERIVE-ONSET's results table and its section 8; the Collapse's property list; the register by search; FROZEN.json (no row of this document); the Lean statements cited, at their lines. NEXT (not mine): the wave pass (merge the two JSON files and the candidate insights); the review of this page (T8); the batch after every wave is built.

## 1. The title, and why it is that strong

*Toward the Complete Quantum Theory of Electrostatics: On the Standing-Wave Axiom Every Charge Is a Whole Number of Steps κ_Qħ, the Same at Every Clock Rate; the Static Force Between N Charges Is the Offset of the Collapse's Odds, Observed to Go as the First Power of Each Charge, With One Measured Strength; Where the Local Factor Is Set by the Arrangement at the Moment, a Change at Any Charge Acts at Every Other Charge From the Moment of the Change Wherever the Rate It Gives There Is Not Zero; Bound Levels, Moving Charges and Light Each Stop at a Named Input*

The index entry stays the author's ("The complete quantum theory of electrostatics") and is shown above the title.
- "Toward": the SPEC and `DOCUMENTS.json` (must change): no page claims a complete theory.
- "On the Standing-Wave Axiom … Whole Number of Steps κ_Qħ": `wave_exists_iff_wholeTurn`, `whole_turn_charge` (public), the axiom named in the title. "the Same at Every Clock Rate": `clockChange_modal` (placed, reviewed), every f > 0 of the space's clock (CU-E1 UNTRACED; said in 3.1 (iv)).
- "the Static Force … Is the Offset of the Collapse's Odds": the author's standing definition (msg_925), with F-2 and the first part's frozen cards.
- "Observed to Go as the First Power of Each Charge": DO-11, OBSERVED at primary sources (SOURCE-DO11; DERIVE-OVERLAP OV-6, checked and fixed). **Stronger than the SPEC's working title**, which predates DO-11's reading.
- "With One Measured Strength": the identity `electric_strength` and α read at NIST (CODATA 2022). That one value serves every pair (CC3) is NOT claimed: the page says it is owed.
- "Where the Local Factor Is Set by the Arrangement at the Moment, a Change at Any Charge Acts … From the Moment of the Change Wherever the Rate It Gives There Is Not Zero": DERIVE-ONSET results 1 and 4 (a) (checked and fixed; cards proved in scratch), on Theorem A's hypotheses or A3.4; the conditions (the factor set by the arrangement at the moment; the rate not zero) are in the title. **Stronger than the SPEC's working title**: the SPEC (Q-7) had only a target; DERIVE-ONSET, checked and fixed after the SPEC, carries the general statement.
- "Bound Levels, Moving Charges and Light Each Stop at a Named Input": 3.4 to 3.6, each stop named with its holder.
- Nothing stronger: E-3, A4, X-2 and the law of change of a pairing that reads the charge are owed.

## 2. Each claim with its carriers

| Claim item (page) | Carriers | State |
|---|---|---|
| 1 (3.1) whole steps; least nonzero charge; kept between collapses; q′ = q at every f > 0 | `wave_exists_iff_wholeTurn`, `whole_turn_charge` (public v1.2.0); `turning_const_of_whole`, `mirror_modal`, `clockChange_modal` (patterns root, placed, reviewed; lines verified by check.py (b)); A3 item 5 with `collapse_keeps_of_conservation`; pattern-charge census (draft, checked) | PROVED; Q-1 (call chain) to come |
| 2 (3.2) offset, bound, sign table, shell, cancellation | `offset_eq` (public); F-2 (frozen, `force-gravity-overlap`); RA-1, LF-2, LF-4 (frozen, proved in scratch, `force-electrostatic-overlap`); E-5 to come | as cited |
| 3 (3.2) first power in each charge | SOURCE-DO11 (Feldker et al. 2013; Millikan 1911); DERIVE-OVERLAP OV-6 (checked and fixed); premises r⁻² (IMPORT) and M-3 (UNTRACED) on the page | OBSERVED |
| 4 (3.3) k = αħC/e²; α⁻¹ = 137.035 999 177(21) | `electric_strength`, `alpha_inverse` (patterns root forces; lines verified); NIST CODATA 2022 page, read 6 December 2026 | PROVED, not gate-checked; OBSERVED |
| 5 (3.7) onset at T₀; at T₀ + D_ij under (F) | DERIVE-ONSET results 1, 4 (and 5 for the decider), checked and fixed; `at_once_from_energy` (public, reviewed) | proved in scratch; held for freeze round 4 |
| 6 (3.4 to 3.6) owed | stops: A4 (R037), E-3 (R002), F-4 (R019), law of change (R104, R107), X-2 (R108), registry 2.1, gap 33, N9/N19, D8 | owed |
| 7 (3.8) OBSERVED through a QED model | the author's "Agreed." of 30 November 2026 (msg_913) to that label; msg_1021 | a label |
| E1 to E5 | as the blocks name; E4 from DERIVE-OVERLAP §12 and OV-5; E5 from `attr-magnetism` C2, C3 | each premise IMPORT, comparison side |

Also cited at their strength on file: `attr-magnetism` C3 (dP/dt = q(E + V × B) at every speed, on P7, UNTRACED; proved in scratch) as what is on file for moving charges, marked "a calibrated response on P7, not yet the offset"; `moving_observer_reads` (public, review pending); `photon_momentum`, `light_path` (public).

**Where the page says less than its carrier:** none found. **Where the page says less than the SPEC, with the reason (rule 9, in so many words):** one place. The SPEC's Q2.3 calls CC3 (one strength for every pair) "OBSERVED through reductions (von Klitzing, Dorda and Pepper 1980)". The page carries CC3 as owed and says the named reductions are not read at their source here. Reason: `space-charge-coupling` and the register (R529) hold CC3 as owed ("a relation from g to the measured electric strength"), no source of the reduction is on file, and rule 11 and THEORY_COMMON 5 forbid a value or an observation not read at its source. If the reduction is read (For Codex, item 2), the line becomes OBSERVED through a model. The general relativity premise this weaker wording assumes: none (the line is about our own constant).

**Where the page says more than the SPEC, each at its carrier:** the title (above); 3.7 (the SPEC's Q-7 target is now a cited general result); 3.2's DO-11 and the five surviving routes (after the SPEC); 3.5's `attr-magnetism` carriers; E4 from DERIVE-OVERLAP §12 (the SPEC cited `space-charge`'s block only).

**Other departures from the SPEC:** (1) the SPEC's Q2.6 third bullet (at once against light at C) is its own point, 2.7/3.7, and the SPEC's Q2.7 (the bridge to QED) is 2.8/3.8; the cards keep their names. (2) The SPEC's E4 to E7 are the page's E2 to E5 (E7, F = ma, joined to the Lorentz law in E5), with E1 (Coulomb at every separation) added for DO-11's bridge. (3) The SPEC's α⁻¹ was read at its source (NIST) before printing; it agrees with the SPEC's digits.

## 3. Owed items, each with its holder

Q-1 to Q-7 (this document; all held by the author's word until every wave is built); E-3, E-4's structure and selection, E-5, E-6 (`force-electrostatic-overlap`); F-2's Lean and F-4 (`force-gravity-overlap`); the law of change of a pairing that reads the charge, Ω₀, a place-dependent K_E Form (`geometry-where-when-what`, the Geometry; R104, R107); CC3 (`space-charge-coupling`, R529); X-2 (`force-carrying-excitation`, R108); A4 (the author, R037; with R044); DERIVE-ONSET's freeze (round 4; `gr-doc5-at-once`); the review of `moving_observer_reads` (R402) and R113; P7's trace (`attr-magnetism`, R582, R595); N9, N19, gap 33 (the axioms' secondary file); b5 (`space-charge`); DO-4 ONSET (an observation, not yet made); the sources of a4 (R288). All 20 rows are in `OPEN_PROOFS.json`.

## 4. Checks

- `tools\check.py`: **PROBLEMS 0** (`BUILD-unify-electrostatics_work\CHECKS_check.txt`): 11 public links, each landing on its declaration (lean-proofs gr-site-v2.26.0: `offset_eq`, `at_once_from_energy`, `delayed_law_breaks_energy`, `moving_observer_reads`, `photon_momentum`, `light_path`; particle-reconstruction-lean-proofs v1.2.0: `wave_exists_iff_wholeTurn`, `whole_turn_charge`); 5 Lean-root citations at their lines (`turning_const_of_whole` Common.lean:57, `mirror_modal` Charge.lean:69, `clockChange_modal` Charge.lean:167, `electric_strength` Projection.lean:772, `alpha_inverse` ElectricDistance.lean:420); no placeholder; ids unique, every in-page and local link resolves; E1 to E5 with their five parts; no FROZEN row of this document; no message number; no listed word in our own sentences (NOTE only: `wf-born-rule` in code; "agrees" inside the author's quoted words); every p3-k has its carrier; four figures with title and description, the animated one with a still; 10 quotations of the author found word for word in his archives.
- `project\tools\check_words.py`: 0 in our own sentences; 2 in Lean names (`wf-born-rule`).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 9, VALUE 29, each read. VALUE: the observed values of DO-11 as SOURCE-DO11 and DERIVE-OVERLAP print them (four significant digits, the exponents at 20 digits from `rows.json`), α⁻¹ with its uncertainties (NIST), "d = 0" (the point source continued to coincidence, a statement about every d), "±0.7 %". CHOICE: "three objects" (the theory's objects, a label); "Two charges held still" (Coulomb's premise as printed, IMPORT on the comparison side, kept as the premise states it); "every pair of charges" (a receiver and a source among N, quantified over every pair: CC3's statement); "eight points" (the page's own points, a label); "the two marks" (the two readings the comparison produces). Eleven earlier CHOICE hits ("one charge … every other charge", "one value", "two charges in relative motion") were rephrased to "any charge", "the same value", "charges in relative motion".
- `project\tools\check_local_links.py`: 76 local links, 13 web links, 0 problems.
- `project\tools\check_L.py`: REGION 1, OTHER 3 (subscripts), both L mentions beside "there is no difference between inside and outside L".
- Renders: headless Edge, 900 px, light and dark, 14 blocks each (`renders\`). Looked at: the top (title, claim box), E1 to E5 (dark), Figures 1 to 4 in both themes, Section 5's table (dark). Fixed after looking: Figure 1's arrows to 3.4 and 3.5 crossed the 3.7 and 3.6 boxes (rerouted through the gaps), "κ_Qħ", "D_ij", "T_C" printed with underscores (now subscripts); Figure 2's two labels lay on the curve (moved); Figure 4's level lines ran past the well (shortened). Both themes read cleanly. Figure 2 is animated SVG; a shot catches its first frame; with reduced motion four faded positions show.

**A process slip, reported:** `tools\check.py` was produced by a Python program fed through a shell heredoc that held backslash text (string replacements on the sibling's check.py), against the standing practice of writing such text with the file tools. Every replacement asserted its old text exactly once; the produced file was run and gives the results above (all 16 Lean citations verified, PROBLEMS 0). Every other file was written with the file tools.

## 5. The audit of this document's own Lean (by reading; nothing built or edited)

| Statement | Verdict | Note |
|---|---|---|
| `electric_strength` | ON CHAIN | 3.3, claim item 4 (card Q-2 re-gates it) |
| `alpha_inverse` | STEP | used only inside `electric_strength`'s proof; its forward direction is `electric_strength`'s first conjunct; could be private |
| `coefficient_units` | UNUSED | listed in the SPEC's header; no claim of this page needs it (D05's normalization comparison) |
| Q-1 `charge_least_step_every_clock` | not written; ONE-LINE candidate | `whole_turn_charge` with `clockChange_modal` and whole-number arithmetic |
| Q-2 (re-gate) | not a new proof | the gate audit of the forces Lean |
| Q-3, Q-4, Q-5 | not written; WRITE once unblocked | A4, E-3, the law of change |
| Q-6 | not written; ONE-LINE once X-2 is frozen | an instance; by G2 it needs no proof of its own |
| Q-7 `onset_timing_target` | not written; ONE-LINE candidate | DERIVE-ONSET result 4 (a) states it for every quantity set by the state at the moment |

Numbers: held Lean 3 (ON CHAIN 1, STEP 1, UNUSED 1, DUPLICATE 0, SPECIFIC 0); cards 7 (WRITE 3, ONE-LINE candidates 3, re-gate 1). `strength_inverse` (fixing k from one force reading on the 1/r² branch) is in the first part's gate list, not held here; used as a force reading it would be SPECIFIC (one distance law).

## 6. Candidate insights

1. **The onset at once is a property of every offset whose factor the arrangement sets at the moment.** DERIVE-ONSET result 1 holds for every quantity set by the state at the moment; the offset of F-2 is such a quantity wherever its local factor is. So the electric onset (Q-7), gravity's (route (a), w = 1/f by Corollary A3) and every other force's are one instance each, with no card of their own. Status: DERIVED (DERIVE-ONSET, checked and fixed) + candidate (the reading for offsets). Rows it would settle: Q-7 here; `attr-magnetism`'s DO-4 note (E4); `force-carrying-excitation`'s E1 bridge.
2. **Three of this page's seven cards are instances, not proofs** (Q-1 of `whole_turn_charge` with `clockChange_modal`; Q-6 of X-2; Q-7 of DERIVE-ONSET 4 (a)). Status: candidate (for the minimum-chain audit of msg_1441). Rows: Q-1, Q-6, Q-7.
3. **One datum stands behind E-3, Q-4 and Q-5, and one question behind Q-3 and Q-6**: the law of change of a pairing that reads the charge (R104, R107), and A4 (R037). Status: DERIVED as the stops (DERIVE-OVERLAP §11 items 1, 5; the same as `space-charge-coupling` candidate 2, already in insights v0.2); not new. Rows: E-3, Q-3 to Q-6.
4. **The onset result rests on H1**, the hypothesis that only the bodies and light hold energy (Theorem A). If the Collapse and Granularity carry "at once" without H1 (central insight 3's open candidate), 3.7 and E2 lose that hypothesis. Status: candidate (existing insight 3). Rows: Q-7.
5. **`electric_strength` carries the product (en)(em) inside an identity of units**; with DO-11 now observed, nothing physical rests on the identity, so Q-2 is a re-gate only and can never be WRITE. Status: DERIVED (by reading the statement) + OBSERVED. Rows: Q-2.

## 7. Every premise the page uses, labelled DERIVABLE / JUST IS / OBSERVATION / IMPORT, and whether Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| The standing-wave axiom (whole steps) | DERIVABLE (registry 3.4) | Granularity carries it |
| s = ħ (AN-1); κ_Q (the electron's charge) | OBSERVATION | Granularity's unit, anchored |
| q = κ_Q J_Q | DERIVABLE (a definition on K_Q) | Granularity carries the steps |
| TRIP-DOMAIN | JUST IS candidate or OBSERVATION (insight 9) | Granularity's domain |
| A3 item 5; ROLLS-OCCUR | JUST IS (registry 2.1); ROLLS-OCCUR a JUST IS candidate | the Collapse |
| CU-E1 | DERIVABLE candidate | neither on file (insight 11, the clock belongs to the body) |
| The Form of K_Q; CIRC | DERIVABLE candidate (the Geometry; the space JUST IS, entry 1.1) | Granularity's floor could select CIRC |
| The odds' form (P-AA-SAMPLE, P-WAVE-KEPT) | DERIVABLE (THEORY_COMMON 2a) | the Collapse; Granularity's filter |
| Force = offset | DERIVABLE (a definition on the author's standing word) | the Collapse |
| E-4 (i), (iii); DO-11; α | OBSERVATION | constraints and anchors |
| M-3 (DO-11's receiver side) | OBSERVATION decides (UNTRACED) | Granularity: whole steps per caught ion would carry it; not checked |
| r⁻² in Feldker's reading | IMPORT | — |
| A3.4 / Theorem A (H1, H2, H4, H5, V0) | DERIVABLE in its at-once part on H1; the hypotheses JUST IS candidates or decided by the Collapse | the Collapse (insight 3; property C38) |
| D7 | DERIVABLE candidate (a definition today) | the Collapse decides it (C37) |
| T_C; ISO, CONN | JUST IS candidates | the Collapse (C34) |
| P7 | DERIVABLE candidate (the Geometry: the form of F6b) | neither |
| Special relativity at a place in `moving_observer_reads` | IMPORT (reduced; R113) | neither on file |
| HOLD (H1, HOLD-P) | JUST IS candidate | the Collapse with Granularity (only wholes hold an amount) |
| N9, N19; gap 33 | DERIVABLE candidate or OBSERVATION | Granularity (which spaces light makes trips on) |
| Principle C5 | DERIVABLE candidate | the Collapse |
| Hamilton's equations for internal waves | IMPORT | A4's answer could move it to the Collapse and Granularity |
| Registry 2.1 | JUST IS | the Collapse's own entry |
| Coulomb, Maxwell, Lorentz, QED, Schrödinger/Dirac, Einstein–Maxwell's placement, F = ma | IMPORT (comparison side; nothing rests on them) | — |

## 8. The earlier pages (BUILD_COMMON_v2 item 4)

This document is new (Section 1 new; no approved prose of the author's for it). The earlier material: the published Magnetism page (said "what is not yet built is the force of a charge on a centre at all": the same as today's carrier; printed a truncated electron moment: less precision than rule 11 allows, not carried); the charge-coupling page's EQP4 (UNTRACED; no force on a centre: the same today); the UNI plan's Part C (not run; its −dU/dd routes and "Conservation of energy, momentum and charge is the premise" said more than today's carriers: retired, and momentum is derived); F-1 v0.1 (taken down). The Magnetism page's approved prose is listed by `attr-magnetism` (its rebuild); nothing published changes here.

## 9. For Codex (separate items, after the author's hold)

1. Q-1 (a call chain) and Q-2 (the re-gate of `electric_strength` with the gate audit of the forces Lean).
2. Sources only: at their primary sources, every digit with its uncertainty: the electron's (and a second species') measured magnetic moment; the measured shifts of hydrogen's levels; α at each energy; the reductions behind CC3 (von Klitzing, Dorda and Pepper 1980) and DO-18 (a calibrated force between registered charge numbers at a registered separation); the next DO-11 source SOURCE-DO11 names (Kwapien, Eichmann and Sandner 2007).

## 10. For the author

This page gathers what the theory holds today about electric charges, each piece at the strength of its proof, and calls itself "Toward" a complete theory. Charge comes in whole steps that every clock reads the same; the force is the lean of the Collapse's odds, and measurements read at their sources show it goes as the first power of each charge (so their product); α sets the strength. A result checked this morning in Document 5's work now carries your "at once": wherever the lean is set by the arrangement at each moment, a change at any charge acts at every other charge from that moment, while light moves at C; the onset timing would decide against the delayed reading. Bound levels wait on your question A4, and moving charges and the exact lean wait on how the Geometry's pairing between spaces changes from place to place. One line is weaker than the specification: "one strength for every pair" is carried as owed, because its reduction was never read at a source. Nothing is asked; your two questions B11 and A4 are repeated in 7.9 only because they block this page.

## 11. Tokens

About 400 KB of files read (the SPEC whole; DERIVE-OVERLAP's results, OV-5, OV-6 and sections 10 to 12; SOURCE-DO11 whole; six sibling hand-backs; the briefs, PROOF_GATE, GR_PROMPT, THEORY_COMMON; the insights' list and entry 4; the Collapse's property list; register rows by script; the cited Lean statements at their lines); roughly 175 000 tokens in context at the end and about 50 000 written, over about 80 tool calls, so a few million input tokens processed in all with caching; one web read (the NIST α page). Two render passes looked at.
