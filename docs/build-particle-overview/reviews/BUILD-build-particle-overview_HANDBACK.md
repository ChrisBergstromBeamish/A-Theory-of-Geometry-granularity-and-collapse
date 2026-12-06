# BUILD-build-particle-overview: hand-back

**State, Sunday 6 December 2026, 13:12 PST (by `date`; work from 12:45 PST): DONE, first pass.** THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity only through the whole's readings on M³ + M¹ and the clock it keeps, cited from `particle-standing-waves` E3). The page `docs\build-particle-overview\build-particle-overview.html` is built from `parts\` by `tools\build.py`; `tools\check.py` PROBLEMS 0; the word, number, L and link checks read hit by hit (below); rendered in light and dark with headless Edge (20 screenshots) and looked at. `OPEN_PROOFS.json` (18 rows, 9 with a register id) and `OBJECT_PROPERTIES.json` (25 rows: Collapse 11, Granularity 6, Geometry 8) written. Nothing derived; no Lean written, built or compiled (the author's hold on proofs, msg_1449); no file outside `docs\build-particle-overview\` changed (the SPEC and the draft untouched); no sub-agent. Next: the project manager (the wave's pass; publication).

## The title, and why it is that strong

*How a Particle Is Built: One General Construction, of Which Every Particle Is an Instance, with Its Steps as the Quark Sequence Ran Them; Each Step Is Carried Where Its Carrier Is on File, and Four Parts Are Not Yet Understood: Which Form Each Internal Space Has (Sufficient, Not Unique, on Two; None Selected on Five), the Admission on Five Spaces, One Common Preparation of the Observed Whole Read on Every Space, and the Rows That Fix Every Anchor; the Join of the Six Quarks Has Not Run*

The SPEC's working title ("How a Particle Is Built: the Steps as the Quark Sequence Ran Them") was written while A11 was open; it claimed the steps only. A11 is now decided on file (SERIES_WAVE_1_MESSAGES "Added 21:12": the proof gate; msg_1408 "I think the math has already answered it"), so the title carries reading 1: one general construction, every particle an instance. It does not call the construction proved: `build_particle` is a checked draft with three GAPs, and the title names the four parts that are not yet understood and the join that never ran. "Sufficient, not unique, on two" is stronger than the SPEC's "no Form is selected for the other six" (SELECTORS §4): `select_form_colour` (frozen, placed, GENERAL) is a later carrier. The index title stays the author's and is shown under the title.

## Each claim with its carriers

| Page | Claim | Carrier | State |
|---|---|---|---|
| 3.1 | the input is an observed whole and every row on file; Agrees(d, θ) | `Quarks.Core.Evidence.Agrees` (public, line 243) | DEFINITION |
| 3.2 | one type per space; a reading on a takes a's state and port only; no clock in a Form | `decoupled_read` (draft 127); `object-geometry` c2 (frozen) | PROVED IN SCRATCH; DEFINITION |
| 3.3 | every finite tree's leaves prove its root; 93 premises (71/20/2), 101 targets | `discharge` (draft 114); claims.json (recounted on this build) | PROVED IN SCRATCH |
| 3.4 | K_Q sufficient, not unique; targets alone select no Form; K_C sufficient, not unique; five none selected; per-space readings on working Forms | SEL-Q (DERIVED, Lean to write); `formTargets_of_spectrum` (placed, reviewed); `select_form_colour` (frozen, placed); SEL-Q.generic; `signed_cosine_readout` and the up's library results (public) | as stated |
| 3.5 | wave exists ⟺ WholeTurn ⟺ J ∈ sℤ; TURN-Q on D-SPACE; spin's family; G_a on five not yet understood | `wave_exists_iff_wholeTurn`, `wave_exists_iff_int` (public, 219, 227); SELECTORS item 7; `object-granularity` c6 | PROVED; to come |
| 3.6 | shares sum to the observed charge; one time; the Collapse's totals and odds (C6); roster residual SPECIFIC | `whole_checks` (draft 189, after C5); C6's calls; `roster_residual` (local 82) | PROVED IN SCRATCH; owed calls |
| 3.7 | fixed or strongly free with a smallest fixing set; historical identification over every compatible edition; anchors; three_fundamental; s_Q holders in separate editions | `constants_procedure` (208), `historical_constants` (234); `three_fundamental` (public 535); `electric_action` (local 428); the check's s5 | PROVED IN SCRATCH; PROVED |
| 3.8 | six readings of the reversal; which is physical not yet understood | `attr-antiparticle` C4; `reversal_readings` (draft 268) | PROVED IN SCRATCH (readings 1 to 5) |
| 3.9 | every particle an instance (A11 decided); `build_particle` and its export with the readings on M³ + M¹ (queue P1); its three GAPs | the proof gate; the draft (438; GAPs 363, 446, 458); `particle-standing-waves` 3.1 (v), 3.3; `particle-photon` H-1 | TO COME |
| 3.10 | every particle file imports general files only; today the five flavours import case files (listed, charm also `Quarks.Strange.Wholes`) | the import lines of the patterns root (checked by `check.py`); `quark-up` c1 | read from files |
| 3.11 | the join never ran; `Quarks/All` absent | SURVEY_E 1b's quotation; the patterns root (checked) | NOT RUN |
| E1 | constituents with fixed properties (IMPORT); the whole read first; R-PROBE | `quark-up` 2.3; correction 11 (msg_950) | comparison |
| E2 | GR's proper time (IMPORT), cited | `particle-standing-waves` E3; `moving_observer_reads` (public, reviewed) | comparison |

## Where the page says less, or other, than a carrier (none weakens a result)

1. **The SPEC's decider** (its block on established physics: "the modal spectrum of an independently tagged whole (III-up D2)") is replaced by session correction 11 (the author's "yes to all 6 questions above.", msg_950): no independent identification of internal modal readings is asked; R-PROBE is named not yet understood. Other, from the later carrier, as `quark-up`'s SPEC already carries it.
2. **B3 and A11** stay out of "For the author": both decided on file (msg_1427, msg_1428; the proof gate with msg_1408).
3. **The clock.** QS-01 §6 gave each space its own clock; the page carries the whole's clock (frozen c2). The draft's `Form` has a `Clock` slot: said on the page (Section 6) and listed as owed at the freeze.
4. **Step 9's imports.** The SPEC named the up's case files only; the files today also import `Quarks.Down.Anti`, `Quarks.Down.Wholes`, and (charm) `Quarks.Strange.Wholes`. Wider, read from the files.
5. **Colour's selector.** Stronger than the SPEC (above).
6. **`constants_procedure`.** The page says, with the check, that its dichotomy is logic once A ≠ ∅ and its content is the smallest fixing set. At the carrier's strength.
7. **`edition_details`' statement** is not copied into Appendix C (it contains the string "independent Claude review", which never stands on a page); its content is stated in words in its place.
8. **"PROVED IN SCRATCH"** for the draft's 15 sorry-free theorems: compiled (exit 0, standard axioms, the project manager's compile of 4 December), one independent check; not frozen, no kernel replay, corrections C1 to C17 not applied (the draft's sha256 is unchanged since the check). The same status `attr-antiparticle` gives `reversal_readings`.

## The owed items, with holders (also `OPEN_PROOFS.json`, 18 rows)

1. c1 `build_particle` (this document; R441), after the hold: the correction round C1 to C17, the freeze of `december`, the minimum-chain audit, the Lean writer. 2. `december` (this document; statement to freeze). 3. c2 on five spaces (this document; R102). 4. K_Q's `select_form_electric`, `electric_form_not_unique` (R102; mathematics). 5. W.TRACE.QCFIGE.Q (mathematics). 6. c3, G_a (`object-granularity` c6; R045). 7. The `joint` GAP = X-g (`particle-standing-waves`; R436). 8. The anchors' rows (`lib-anchors` c1 via `quark-up` c5; AN-3 the author's A7). 9. The Collapse's calls at step 5 (C6; this document). 10. The correction round of the draft. 11. The move to general files (`quark-up` c1). 12. The kernel replay (`quark-up` c3). 13. The join (`quark-up` c8; R461). 14. Which reversal reading is physical (`attr-antiparticle`; R460). 15. A3-M (R022). 16. The readings on M³ + M¹ (`particle-photon` c2, `quark-up` c4). 17. The roster relation (R459, law list). 18. The two worked examples (the author's yes by name).

## Every premise the page uses, labelled (the author's request of 6 December: no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute; "+" no product | JUST IS (registry 1.0 to 1.7) | No; the Collapse acts no finer than a space (2.2) |
| The standing-wave axiom (ROUTE-TURN, TRIP-PHASE, EXIST-READING) | JUST IS candidate (AXIOM by the author's word; "which we can prove with geometry" makes it DERIVABLE in hope) | Granularity: it is Granularity's test |
| s = ħ | OBSERVATION (registry 3.1, the anchor) | Granularity's unit |
| C; what small is | JUST IS (registry 3.2; 3.3, not registered) | No |
| G at CODATA 2022 | OBSERVATION | No |
| The edition's rows | OBSERVATION; classifications IMPORT | No |
| A3.4 through I03_TIME | JUST IS candidate (the axiom); I03_TIME UNTRACED | The Collapse: every change acts at once (ledger C06) |
| The Form choices | OBSERVATION decides (constraint-based; UNTRACED today) | Granularity's whole-turn condition is one constraint |
| TRIP-DOMAIN; READ-TURN; TRIP-SIGN | JUST IS candidate or OBSERVATION (EP-12); DERIVABLE (UNTRACED); UNTRACED | Granularity; the Collapse if it acts on each space separately |
| q = κJ (EL-P5); AS-P03 to AS-P09 | IMPORT-like UNTRACED (assistants' texts) | No |
| G4 | HINT | The Geometry (one distance imaginary) |
| The historical reductions; the primitive step | IMPORT; DERIVABLE candidate (UNTRACED) | The primitive step: Granularity's whole unit |
| The Collapse keeps every total | DERIVABLE (derived from A3; registry 2.1) | The Collapse |
| It draws among Granularity's options; the odds | JUST IS (2.2); DERIVABLE on UNTRACED chance premises | Both |
| ROLLS-OCCUR at the input | JUST IS candidate | The Collapse |
| SA-5's P = HV/C² (A3-M) | DERIVABLE (NOT YET UNDERSTOOD) | The Collapse and Granularity |
| SA-8's thirds; BN-P05 | a Geometry choice fixed on anchors (OBSERVATION); OBSERVATION | BN-P05: the Collapse keeps signed baryon number |
| The clock belongs to the whole | DERIVABLE (a frozen definition) | Not needed |
| Every particle an instance (A11) | DERIVABLE (decided by the proof gate) | Not needed |
| The author's words | HINT | — |
| Fixed constituents; GR's one metric | IMPORT (comparison only) | — |

## The audit of this page's own Lean (BUILD_COMMON_v2, item 1; by reading)

The checked draft's 19 declarations, 20 verdicts (`whole_checks` split by C5): **ON CHAIN 7** (`whole_checks` general part, `constants_procedure`, `historical_constants`, `reversal_readings`, `select_form`, `build_particle`, `electric_packet`), **STEP 1** (`discharge`), **DUPLICATE 7** (`decoupled_read` = core `congrArg₂`; `per_space_readout`, `admission`, `candidate_comparisons`, `up_electric` re-exports; `packet_comparison` = `object-granularity` c6; `up_exports` a citation of `up_verdict`, `anti_up_verdict`), **SPECIFIC 3** (`whole_checks`' roster conjunct, 41 wholes; `edition_one_constants`, general form `historical_constants`; `up_card`, general form `build_particle`), **UNUSED 2** (`receipt_coverage`, `edition_details`: transcription checks). Cards held: c1 and c2 (ON CHAIN, to come); c3 cited at its holder. The table is on the page (7.8). Nothing removed: all to the minimum-chain audit after the hold.

## Candidate insights (BUILD_COMMON_v2, item 2)

1. **`build_particle` closes exactly when three central insights close their own steps, plus the anchors' rows.** Its `joint` GAP is insight 10's X-g, its c2 is insight 13's selection, its c3 is insight 9's READ-TURN and TRIP-DOMAIN. Status: DERIVED by reading (the check's GAP table; the register's columns). Rows: R441, R436, R102, R045, BPO08.
2. **The retired "independent identification" demand survives in older texts** (QS-01 Appendices C and D, this SPEC's block on established physics, III-up D2, the draft's GAP comments for `joint` and `up_card`). One sweep would align them with correction 11 (the author's yes, msg_950). Status: DERIVED (correction 11). Rows: BPO07 (wording), the `up_card` GAP.
3. **One compatibility hypothesis under every constants statement.** `historical_constants` needs an agreeing point; an `Export` exists only where some point agrees; the two holders of s_Q already make an incompatible edition. One general statement "for every compatible edition", held once (`lib-anchors` c1), would serve the construction and every particle's constants. Status: candidate. Rows: BPO01, BPO08.
4. **The plan's per-space clock is still typed into the drafts.** The draft's `Form` has a `Clock` slot against the frozen c2 (insight 11); other drafts built from QS-01 §6 likely carry the same slot. Status: candidate. Rows: BPO10, R097.
5. **One move, three rows.** `quark-up` c1 (GENERAL-MOVE), `space-colour`'s R490 and `space-inertia`'s R509 are parts of one move of general statements out of the up's case files. Status: candidate. Rows: BPO11, R490, R509.
6. **What "back into the wholes" needs of the Collapse, for every particle** (for the Collapse's audit, msg_1447): totals kept, odds summing to one with a positive option, odds as shares of physical volume, signed baryon number kept, ROLLS-OCCUR at the input. Status: candidate (JUST IS candidates and DERIVED parts, each labelled in OBJECT_PROPERTIES.json). Rows: BPO09; ledger C02, C03, C10, C11.

## Object properties (BUILD_COMMON_v2, item 3)

`OBJECT_PROPERTIES.json`: 25 rows, Collapse 11, Granularity 6, Geometry 8, each with its ledger row. What the page needs of the Collapse: it keeps every total (DERIVED); its workings out of scope (JUST IS); it draws among Granularity's options (JUST IS); its odds (DERIVED on UNTRACED premises); ROLLS-OCCUR (candidate); one time for every participant (A3.4; I03_TIME UNTRACED); signed baryon number kept (OBSERVED); the history set of a whole (NOT YET UNDERSTOOD); what a probe registers (NOT YET UNDERSTOOD); action on each space separately (candidate); the momentum of a moving energy (NOT YET UNDERSTOOD). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2, item 4)

No earlier page of this id exists, and no prose of the author's is approved for it (SPEC: "No older form of this document exists"). Where earlier sources said more or less than today's carriers: listed on the page (7.9) and above (items 1, 3, 5).

## The checks

- `tools\check.py`: **PROBLEMS 0** (`reviews\BUILD-build-particle-overview_work\CHECKS_check.txt`): 12 links to public Lean at release tags, each declaration at its line and named in its row; 101 ids unique, 46 in-page links resolve, every required id present; no placeholder; no message number; the brief's words and the never-on-a-page words (also inside code) in our own sentences: 0; no worked-example box; 6 quotations of the author found word for word in his archives; 37 local Lean names at their lines, both GAP lines of the draft, the five flavours' case-file imports as 3.10 lists them, no `Quarks/All`; no approved prose marked; 10 quotations of files found in their files.
- `check_words.py`: 0 in our own sentences, 0 in Lean names, 0 in quoted words.
- `check_numbers.py`: APPROX 0; VALUE 3 (h exact by the SI; G as CODATA 2022 prints it, twice: anchors carried at full precision); CHOICE 21, each read: "one agreeing point" (the existential of the definition), "two points" (the pair a fixing set compares, every pair), "three objects" (the theory's name), "one metric", "two frames" (the premise of general relativity named), "two values" (the electric Form's value plane), "one clock" (the whole's clock), "one case", "one chosen case" (the definitions of instance and worked example), "nine internal dimensions" (the approved line), "five places", "five flavours" (labels and counts of files). None picks a case for a general statement.
- `check_L.py`: REGION 1 and OTHER 1, the same sentence, beside "there is no difference between inside and outside L"; FORMULA 0.
- `check_local_links.py`: 73 local links, 12 web links; the three problems before the JSON files and this hand-back existed are gone after they were written (rerun at the end: `CHECKS_local_links.txt`).
- Render: `tools\render.py`, headless Edge, 20 screenshots (top, the block on established physics, Pictures 1 to 3, 3.4, 3.9, Section 5, 7.8, Appendix C; light and dark). Looked at: the top (light), Picture 1 (light, then dark after moving the dashed arrow's label off its line), Picture 2 (dark, then light after moving each drawing clear of its label), Appendix C (dark: found and fixed a statement cut at a `let … :=` and the string above in `edition_details`). Readable in both themes.

## For the author

This page is the recipe every particle page follows: start from what has been seen of a whole particle, take each internal space on its own, keep only waves that pass Granularity's test, check everything back against every observed particle, and fix or free every constant. Your words that every proof is general settle that each particle is an instance of this one recipe. The recipe ran for all six quarks except its last step, the joint table, which never ran. Four parts are still open: which wave space each internal space has (two have one that works but is not the only one; five have none chosen), the whole-turn test on five spaces, reading one prepared particle on all seven spaces at once, and the rows that fix the anchors (including your A7, what small is). Nothing new to ask you.

## Tokens

As best I can tell: about 0.35 million tokens read into context (the brief and its additions, THEORY_COMMON, the step briefs, PROOF_GATE, GR_PROMPT, the template, the SPEC whole, the draft whole and its check whole, the central insights in part, QS-01 §§1 to 4, 6, 7, the register and ledgers by search, the model page's parts and tools, the Lean at its lines) and about 80 thousand written (the page's parts, three tools, two JSON files, this report). No sub-agent.

## Files

- The page: `docs\build-particle-overview\build-particle-overview.html` (built from `parts\p00_head.html` to `p12_tail.html`; `p01_style.html` and `p02a_style.html` are Document 3's, unchanged).
- `docs\build-particle-overview\OPEN_PROOFS.json`; `docs\build-particle-overview\OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `render.py`, `pagetext.py` (Document 3's), `readme.txt`.
- `reviews\BUILD-build-particle-overview_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`.
