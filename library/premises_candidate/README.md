# The premises in formal form (candidate)

Version 0.1, 18 December 2026. Working files, in progress. Written by Claude.

## What this folder is

Each model premise (axiom) of the theory, written in four parts:

1. **The premise in the author's words**, with the message it comes from.
2. **The mathematics under each sentence.** One document per premise. Each sentence stands word for word, and its mathematics stands directly below it. Every item of mathematics carries one label: DEFINITION, MATHEMATICS (proved in the document), OBSERVED, MODEL PREMISE, NOT FIXED or NOT STATED ON FILE. Where the mathematics and the sentence say different things, a line marked DIFFERENCE says so. The definitions are also written in Lean, and Lean accepts them.
3. **The observed lines.** Exactly what was observed, the source, a quotation from the source, and how the source was read (full text, or abstract only).
4. **What is model.** The parts that no observation carries, named one by one, with the author's note: "not scientifically proven even if we have a clear lean proof chain".

The author's words that set this form (18 December 2026):

- msg_2149: "We should do this with all model premises (axioms). Let's stop hand waving and get the most complete definition we can."
- msg_2150: "I feel like we need to formalize all our model premises and axioms with the same, extremely mathematically rigorous definition that we're doing for the "a particle takes all possible paths" axiom. without the mathematical rigor, the agents will drift, and/or have gaps because they can't fully derive the items in the lean proof chain."
- msg_2152: "prose can never be load bearing. We need the formal math beneath each sentence in prose. Then, as Codex to check the math to make sure it agrees with your prose. Finally, ask Codex to tell us if the math agrees/disagrees with textbook physics. I think some of it will disagree, and we need to update out textbook physics accordingly."

The list of premises is `PREMISES_v0.1_candidate.md` in this folder. The engine's register of roots reads it.

## The working order for one premise

1. Write the document with the mathematics under each sentence.
2. Write the definitions in Lean; Lean must accept them (no `sorry`, no added axiom).
3. Codex checks the mathematics against the sentences (`codex_check_vX/MESSAGE_check_math.md`, `REPLY_check_math.md`).
4. Codex says where the mathematics agrees with textbook physics, where it holds only in a special case, where the textbook is silent and where the two part (`MESSAGE_textbook.md`, `REPLY_textbook.md`).
5. Claude checks Codex's findings one by one (`SECOND_CHECK_...md`, `CHECK_OF_CODEX_FINDINGS_...md`).
6. Corrections are applied by program from a file of pairs (`PAIRS_vA_to_vB.json`: old text, new text; each old text must be found exactly once). The earlier version stays beside the new one.
7. The formal file `premise.json` is written (schema `premise/1`): the four parts, with the hash of the mathematics document and the Lean result.
8. The engine's check C25 reads the formal file and refuses a premise whose words are not the author's, whose mathematics is missing or changed, whose Lean is not accepted, that has no observed line, or whose model parts are not named. Warning W11 marks an observed line whose source was read by its abstract only.
9. Places where the mathematics parts from textbook physics go to a list of candidates. Nothing goes into the textbook mapping documents before the author's word.

## State, 18 December 2026

| Premise | Folder | Mathematics | Lean | Formal file | Codex | Still to do |
|---|---|---|---|---|---|---|
| **P2.** "A particle takes all possible paths." | `P2_all_possible_paths/` | version 0.9 | accepted (`lean/AllPossiblePaths.lean`) | `premise.json`; passes C25 with one warning (one of six observed lines read by abstract only) | versions 0.1, 0.3, 0.4, 0.5, 0.6, 0.7 and 0.8 checked; in 0.8 all 35 proved items are true, none is false and none has a step missing (`codex_check_v0.8/REPLY_check_math.md`). Version 0.9 is version 0.8 with one clause that Codex found false as worded corrected (the line under S18: the average over the trips tends to the stable part, the sum does not) and one line added under S11 (`PAIRS_v0.8_to_v0.9.json`); no item labelled MATHEMATICS changed, so 0.9 was not sent to Codex again. Version 0.8 (16 corrections, `PAIRS_v0.7_to_v0.8.json`; the check of Codex's findings on 0.7 is `CHECK_OF_CODEX_FINDINGS_v0.7.md`: 102 findings, 19 corrected, 68 left for later and listed there): items M3f and M10e and the lines that repeated them now say that Wen 2026 states, in one sentence on its Figure 3, that the camera's five-step distribution agrees with the sum over all paths, and prints no number for it (`../fixing/readings/READING_wen_2026_supplement.md`); the new item M11d (from Codex's reply on 0.7, with its proof; checked by `check_scripts_v0.7/check_m11d.py`) says which turn factors for t give the same whole wave in the form of M11c: every pair at N = 0 and 1, none at N = 2 and at every N ≥ 6, the pairs τ′ = −2 − τ at N = 3, one pair at N = 4 and one at N = 5. Codex's check of 0.8 confirms M11d for every N and adds that at every N ≥ 6 the complex values at the three steps j = N − 2, N − 4 and N − 6 of t are enough to fix the turn factor when V is given (not yet an item of the document) | the Lean file follows versions 0.1 to 0.4 of the mathematics (the later corrections change no definition); the textbook boundaries wait on the author |
| **The standing-wave axiom.** "Only standing waves exist." | `standing_wave_axiom/` | version 0.5 (0.4 corrected item N5b: by the register, Millikan's two measurements test the unit of action and do not fix it; 0.5 splits that item into the premise s = ħ, the SI's defining value of h, and the observed test) | accepted (`lean/TripsWholeTurn.lean`, a copy of the collapse library's file) | `premise.json`; no faults | versions 0.1, 0.2 and 0.4 checked; in 0.4 all 8 proved items are true, none false, none with a step missing; the textbook reply has no second check yet | name the axiom in a chain's list of formal premises |
| **P1. The Geometry** (axioms A1 and A2). | `P1_geometry/` | version 0.6 | accepted (`lean/GeometryPremise.lean`: the events, G = SU(2) × SU(3) × U(1), ζ, h₁, h₂, H, G/H; proved there, among others: H has exactly nine elements and is ℤ/3 × ℤ/3; every element of H other than the identity differs from it in at least two of the three factors and none in exactly one; H is not a product of subgroups of the factors. Stated only, as propositions: what needs compactness, covering maps or a smooth structure, which the mathematics library does not have for these groups) | `premise.json`; passes C25 with no faults. Its five observed lines: two on whole electric charges (Lee and others 2002); two on spin: a ray of silver atoms (Gerlach and Stern 1922) and a ray of hydrogen atoms (Phipps and Taylor 1927) each leave two deflected deposits in an inhomogeneous magnet, and neither paper gives a value of a spin; one on moving clocks: the laser frequencies at which lithium ions at 0.338 of the speed of light respond (Botermann and others 2014). No observation of colour has yet been read at its source. That spin has 3 internal directions, and how the observation on moving ions bears on the four coordinates, stand among the file's model parts | versions 0.1 to 0.6 checked. False statements found: 8, 4, 0, 1, 3, 0. In version 0.6 all 42 proved items are true and none has a step missing | read at their sources observations of spin, of colour and of space and time; ten "incomplete" findings on DIFFERENCE lines are left for a later round |
| **A5. The Collapse.** "The collapse occurs, as finely as granularity allows, at all times. How it works is out of scope." | `A5_collapse/` | version 0.2 (26 sentences: A5 in four clauses, then 22 of the author's own sentences on the Collapse; 89 items: 33 with proofs, 12 definitions, 9 model premises, 13 that a file says are not fixed, 18 that no file states, 4 out of scope by the author's word); with the ledger of what is on file (179 entries; 20 places where two files differ) | being written (`BRIEF_collapse_lean.md`: first the objects and the items under A5's four clauses) | not yet (candidates for the observed lines are listed at the end of the document) | version 0.1 checked (`codex_check_v0.1/`): of the 33 proved items 24 true, 4 false (each left out one case or one condition), 5 with a step not printed; a Claude helper checked each finding (`CHECK_OF_CODEX_FINDINGS_v0.1.md`: 101 findings, 89 confirmed, 9 in part, 3 wrong) and version 0.2 corrects them (`PAIRS_v0.1_to_v0.2.json`, 50 corrections; where an item rested on one example it now states the class it holds for, and the example is kept as a toy calculation). The check of 0.2 was started on 18 December 2026 (`codex_check_v0.2/`) | Codex's check of 0.2; Lean; the formal file; the register row; the questions for the author listed below |
| **A3. Conservation.** | `A3_conservation/` | being written (the brief is in the folder) | not yet | not yet | not yet | everything |

Next, in this order: the Collapse (A5), conservation (A3), then the other axiom rows of the register.

## What is not yet fixed or not yet understood in the mathematics

- **P2:** the factor a path takes at each turn (the turn factors τ) is not fixed. The step back in t: the author's test for "stable" selects waves only if the step back does not undo the step forward; this rests on the author's answer of msg_2154 and on one choice of the writer's, marked in the document.
- **Standing-wave axiom:** which joint trips are closed paths (item N9a). This decides between "each turn closes alone" and "all turns close together".
- **The Geometry:** which invariant metric the internal space G/H carries (a family of 56 numbers; the site fixes one of them, α = 12/73, in Article 4.1); the three lengths R_S, R_C, R_E; what the wave's values are; how many copies flavour uses and their mixing table; no mathematics is on file for inertia ("the response of the whole"). Eleven items are marked NOT STATED ON FILE.
- **The Collapse (version 0.1, not yet checked):** how the collapse works, and which outcome is drawn, are out of scope by the author's word (msg_955) and are not in this list. Not fixed, by the files' own words: what an option is; the two thresholds of the minimum step; what the collapse at T sets at the next frame, and the tick; the step from the Geometry to the second form of the odds (REGION-ACTION); whose time T is across separated bodies; the domain; the outcome's form; the one-to-two map of a decay. Not stated on any file for the Geometry of 16: the options and their vectors on the product of the events and G/H; what "each internal space" and "every dimension" name when the internal space is the one space G/H (the document proves that a move in the spin factor alone, by multiplication on the right, is defined on G/H only for diagonal matrices); a centre, a distance and a local factor in G/H; the readings of the four conserved totals on the modes; how the frames of the Collapse's file relate to the time t of the events. Four of the items that the files call not fixed concern the values after a collapse; whether each lies inside "how it works" is the author's word.

## What each kind of file is

| File | What it is |
|---|---|
| `..._MATH_UNDER_EACH_SENTENCE_vX.md` | the mathematics under each sentence; the highest version is the current one |
| `PAIRS_vA_to_vB.json` | the corrections that turned version A into version B |
| `premise.json` | the formal file of the premise |
| `lean/*.lean`, `lean/*.LEAN_RESULT.json` | the Lean definitions, and what Lean answered |
| `READING_*.md` | what a source says, read at the source (full text), with quotations |
| `codex_check_vX/` | the messages sent to Codex for version X, and its replies, as they came |
| `SECOND_CHECK_*.md`, `CHECK_OF_CODEX_FINDINGS_*.md` | Claude's check of each of Codex's findings |
| `LEDGER_geometry_on_file_2026-12-18.md` | every statement about the Geometry found on file, with its source, before the Geometry document was written |
| `CANDIDATES_from_premise2_textbook_check_2026-12-18.md` | where the mathematics of P2 parts from textbook physics; candidates only |

## Notes for a reader of the copies on GitHub

- Left out: the fetched texts of the papers (they are other people's), the compiled Lean, and the usage files of the Codex runs.
- Local paths are replaced by short labels (`TR`, `GR`, `LEAN`, `HOME`). The hash in a formal file is the hash of the working file; where a document names a local path, the hash of the copy differs.
- Codex's replies are kept as they came. They use the three refused words of this work's word list in Codex's own account of textbook physics and of standard mathematics. Nothing of ours is written with those words. Where a document of ours quotes a source that holds one, the quotation is marked with its source.
