# Brief: conservation (axiom A3) with the mathematics under each sentence

18 December 2026. From the lead (Claude) to one writer (Claude). You write two files: a ledger of what is on file, then the first version of the mathematics under each sentence.

## Why

The author is putting every model premise (axiom) of his theory into one form of four parts: (1) the premise in his words; (2) the mathematics under each sentence, with Lean definitions; (3) the observed lines, each with its source; (4) what is model and not observed. His words (18 December 2026):

- msg_2150: "I feel like we need to formalize all our model premises and axioms with the same, extremely mathematically rigorous definition that we're doing for the "a particle takes all possible paths" axiom. without the mathematical rigor, the agents will drift, and/or have gaps because they can't fully derive the items in the lean proof chain."
- msg_2152: "prose can never be load bearing. We need the formal math beneath each sentence in prose."
- msg_2157: "let's follow the order above. We need to create a strong foundation for the rest of the physics".

Three premises are done this way: all possible paths (P2), the standing-wave axiom, and the Geometry (P1). The Collapse (A5) is being written now by another writer. Conservation (A3) is next. You do part (2) only, in its first version, and you collect what parts (3) and (4) will need.

## The premise

Axiom A3. Its text has one holder: `theory_repo\library\edition1_candidate\A3_AND_P0_v0.7_candidate.md`, the row A3 and the note under it, "What "conserved" means here (msg_976)", items 1 to 5. The register has six rows for it (`engine_no_textbook\data\roots.json`, rows A3, A3.1, A3.2, A3.3, A3.4, A3.5). The row:

> "**The conservation laws,** defined in the note under this table: the complete count, read by each frame and converted to one frame's units, the same at every place and every moment; momentum at every moment; charge and the signed baryon count."

The author's own words that the axiom rests on (read each message file whole; they are in the archive named below):

- msg_976 (1 December 2026): "In or AXIOM, we'll define conservation laws properly so that it's clear that GR's version of conservation laws is incomplete and violates them."
- msg_1150 (3 December 2026): ""conserved" means: the amount of energy doen't change (we can't create or destroy energy)".
- msg_956 (1 December 2026), on the statement that the collapse obeys conservation: "This statement is unprovable, and needs to be made an axiom".
- msg_2139 (18 December 2026), on textbook physics that is allowed: "we can start with  through work along paths (f dot dr) and all conservation laws."

## What you read first (in this order)

All paths start at `GR\` unless a drive is given.

1. The pattern to follow, whole: `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md` (the form of the document: its key of labels, section 0, sentences S with items N under them, DIFFERENCE lines, the section "What no file states"), and the first 130 lines of `engine_no_textbook\trial1\premise_collapse\LEDGER_collapse_on_file_2026-12-18.md` (the form of a ledger, and its conventions).
2. `theory_repo\library\edition1_candidate\A3_AND_P0_v0.7_candidate.md`, whole (36 lines, some very long). Its lower half is the comparison with general relativity and the premise P0: read it, and see "What must not happen" below for how it is treated.
3. `RULES\GR_PROMPT.md`, whole. It says which definition of conservation every computation here uses, and gives the state of each proof.
4. The author's standing words, in these notes (read each whole; they quote him): in `HOME\.claude\projects\C--Users-user\memory\`: `collapse-obeys-conservation-out-of-scope.md`, `conservation-accounting-first.md`, `momentum-from-collapse-and-granularity.md`, `changes-at-once.md`, `terminology-amount-of-energy-not-count.md`, `laws-are-red-flags.md`, `anchors-are-not-derived.md`, `gravity-chain-built-together-two-premises.md`.
5. The principles candidate `theory_repo\library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`: every line that names A3, A3.1 to A3.5 or conservation (search it; read each hit with the lines round it). Read only. Never change this file.
6. The Collapse's side of conservation: `engine_no_textbook\trial1\premise_collapse\LEDGER_collapse_on_file_2026-12-18.md`, its section 5 ("What it keeps") and section 9; and, if it exists when you reach item 5 of A3, `engine_no_textbook\trial1\premise_collapse\COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.1.md` (its items on what the collapse keeps). Do not wait for that file.
7. The reference file `theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md`: the entry COL-022 ("how each conserved total is read on a space") and every other entry a search for "conserv" finds.
8. The Lean on file, read only, through a search for the names A3's note gives (never run `lake`, never compile): in `LEAN\gemini` the names `complete_amount`, `entries_count_once`, `potential_energy_counted_once`, `toA`, `ConservedOn`, `LawOfGravityOn`, `conservedOn_iff_law_holds_amountRead`, `momentum_conserved`; in `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\` the files `ConservationAxiom.lean` (`collapse_keeps_of_conservation`) and `Momentum.lean` (`one_condition`). For each: the file, the line, the statement as Lean has it, and its hypotheses. Use `git grep` inside each repository; never search from `HOME` itself.
9. The author's own messages on conservation: the archive `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`. List the folder once. Open msg_956, msg_963, msg_966, msg_976, msg_1150, msg_1504, msg_1692_1693, msg_2139, and every message whose file name speaks of conservation (about sixty). Quote him word for word, with the message number and date.
10. The observations on file: `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md` (search it for energy, momentum, charge, baryon; read the rows found) and `engine_no_textbook\trial1\fixing\readings\READ_AT_SOURCE.json` (which sources were read at their source).

Read only, apart from the two files you write. No web. No Lean run. Never search or list from `HOME` itself or from a folder that holds Downloads.

## File 1: the ledger

`engine_no_textbook\trial1\premise_conservation\LEDGER_conservation_on_file_2026-12-18.md`

Every statement about conservation found on file, each as one numbered entry (E1, E2, ...): where it stands (file and line, or message number and date), who wrote it ([HIS MESSAGE], [REGISTER], [OBJECT FILE], [LEAN], [AN ASSISTANT'S DOCUMENT]), the statement quoted word for word, and whether it is mathematics, prose, or both. Group the entries by what they speak of:

1. what "conserved" means (his plain statement; the exact statement);
2. the complete amount: which energies are entries, each once (item 1);
3. each frame's reading and its conversion to one frame's units (item 2);
4. the same total at every place and every moment (item 3);
5. momentum at every moment; changes are at once (item 4);
6. charge and the signed baryon number, kept in every collapse (item 5);
7. conservation as an axiom: what he says can and cannot be proved, and what is derived from it;
8. what the whole is that the totals belong to (one arrangement, one closed system, the observable universe: quote what the files say);
9. the comparison side: general relativity's version and P0 (places and one line each; see below).

End with a list of places where two entries say different things, each pair side by side, a list of the places not quoted because of a word, and a list of what you did not read.

For each of A3's items 1 to 5, the ledger must also say, clause by clause, which clauses have the author's own words behind them (give the message) and which stand only in an assistant's document. A document is not a source: what an assistant wrote is not the author's until it is traced to his words.

## File 2: the mathematics under each sentence, version 0.1

`engine_no_textbook\trial1\premise_conservation\CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.1.md`

- **The sentences.** Take A3's row and the five items of its note word for word and split them into their sentences and clauses (S1, S2, ...). Where a sentence of an item holds a file name that holds a word this work does not use, cut that parenthesis with "..." and give its place. Then add, as further sentences, each of the author's own sentences on conservation that A3 rests on or that says more than A3, word for word with its message number. Do not write sentences of your own for him.
- **Under each sentence, the mathematics**, as items named N1a, N1b, ... each with one label:
  - DEFINITION: names an object and claims nothing. A consequence, however short, is its own item labelled MATHEMATICS.
  - MATHEMATICS: a statement with its proof, true in every case of its setting (every number of bodies, zero and one included; every finite set of entries, the empty set included; every clock rate the setting allows). If a proof is on file in Lean, give the file, the theorem's name and its hypotheses, and still print the proof.
  - OBSERVED: what an instrument registered, with the source and how it was read. Only what a reading file or an earlier file says was read at its source; otherwise say "named only".
  - MODEL PREMISE: taken as given by the theory. Conservation is an axiom by the author's word (msg_956: "unprovable, and needs to be made an axiom"). Each of A3's five items that states a conservation is a MODEL PREMISE; never give it a derivation.
  - NOT FIXED: a file says it is not fixed; quote it.
  - NOT STATED ON FILE: no file states it. Say exactly what is missing.
  - NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS: for a place where the file itself says so (A3's item 4: "What gives the condition is not yet understood."). Quote it. Add nothing.
  - COMPARISON SIDE (IMPORT): general relativity's version, as A3's note labels it. One item that gives its place. No mathematics of yours, no check, no discussion.
- **Section 0, the setting:** every object the items use, defined once: the arrangement and its N bodies; an entry and the set of entries; a frame; "the observer on a platform at the place x"; "the observer A at infinite distance"; the moment T; the clock rate f(T, x); the amount m(T, x) that an observer's own calculation holds; the amount 𝓜; momentum p_i and force F_i; a reading of charge and of the baryon number; a collapse (as the Collapse's ledger and document have it). For each object say where a file defines it, quote the definition, and say whether it is mathematics or prose there. Where no file defines it in mathematics, say NOT STATED ON FILE. Use the Geometry of the author's decision of 18 December (msg_2159): events (x, y, z, ct) and the internal space G/H of 12 directions, as `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md` defines them.
- **What each item uses.** For every item, one line "Uses:" that names the objects of section 0 it needs. This matters for two of them:
  - **the clock rate f.** Items 2 and 3 of A3 are written with f(T, x). Say, for each item, exactly where f enters and what the item says where f is not defined or is zero. The author is building the proof chain for gravity from two premises only and said of it (msg_2140, 18 December 2026): "we don't need clock rates and general relativity for gravity." Do not resolve this and do not propose anything: state exactly which sentences of A3 need f and which do not, so that the lead can bring it to him.
  - **the word "law".** The author, 18 December 2026 (msg_2163): ""laws" is another word that is a red flag and a trip wire. Law, or "laws" means "we don't understand something. So, we said it's a law. Essentially, it's a signal that there is a gap in our knowledge."" A3's own name and its items use the word ("The conservation laws"; "the law of gravity of each observer on a platform"; "A4"). Quote each such sentence as it stands, and at each place say what the word stands for there in mathematics on file, or that no file states it. List every such place at the end. Never use the word in a sentence of your own.
- **DIFFERENCE lines.** After the items of each sentence, a line "DIFFERENCE" that says exactly how the mathematics and the sentence differ: what the sentence says that no item carries, and what the items carry that the sentence does not say. No more than the mathematics carries, and no less.
- **A last section, "What no file states"**, numbered, and a list of the items labelled NOT FIXED.
- **For the lead, at the end:** candidates for the observed lines (what has been registered that bears on each of energy, momentum, charge and the baryon number being kept, each with where it is on file and whether a reading at its source exists), candidates for the model parts, the list of places with the word "law", and the list of sentences of A3 that need the clock rate.

## What must not happen

- **A3 in full, and never Einstein's definition.** Every statement about conservation here is A3's, with all five items. Einstein's definition of conservation (the test that a source has zero covariant divergence) is never used as ours, never used to check an item, and never offered as a restatement. `GR_PROMPT.md` says why.
- **No work on general relativity.** The author (msg_2069) stopped work on relativity outside what he names. He named A3. So: A3's items 1 to 5 are your work. The note's paragraphs "General relativity's version" and "Where general relativity's version falls short", and the premise P0 under it, are read, entered in the ledger's group 9 by place with one line each, and given one COMPARISON SIDE item. Nothing more. Do not check them, do not extend them, and do not weaken them.
- **Conservation is not derived.** It is an axiom (msg_956). Never write a derivation whose conclusion is one of A3's items, and never label one "to derive" or "not yet shown". What is derived FROM A3 on file (for example `collapse_keeps_of_conservation`) is MATHEMATICS with its place and its hypotheses.
- **Nothing is added to item 4 on momentum.** The author's aim (msg_1095) is momentum as a consequence of the Collapse and Granularity. Item 4 is quoted as it stands, with its own sentence "What gives the condition is not yet understood." Do not close that place.
- **How the collapse works is out of scope** (msg_955). Never derive which outcome is drawn or what happens inside.
- **Changes are at once.** Never write that something "arrives", is "late", "propagates" or "travels" in your own sentences.
- **Never offer a rule of physics**, a convention or a choice to close a gap. Where nothing fixes a thing, say what is not stated or not fixed.
- **Nothing from textbook physics** is brought in beyond what the files hold. Where a file takes something from textbook physics, quote it and mark it. Being standard proves nothing, and being new disproves nothing.
- **Do not weaken and do not strengthen.** What a file proves is MATHEMATICS with its place. What his words say stays word for word. Where your wording would be weaker than what a file proves, find the proof and use it.
- **Full precision.** Every number as its source prints it; exact values stay exact.
- **Words.** In your own sentences never write: "field", "operator", "flux" (in any sense, mathematical ones included; say a function on a set, a linear map, an integral over a surface); "gravitational coupling", "charge coupling"; "law" or "laws"; "process" (say "the collapse" or name the thing); "event horizon", "light cone" (say "the causal boundary"); "pull" for gravity; "weight", "matter", "history", "store", "merge", "count" (say "number" or "amount"), "stage", "shape" (say Geometry), "bookkeeping", "record" for an observation. Where a source's own sentence holds one of "field", "operator", "flux", "gravitational coupling" or "charge coupling", do not quote the sentence: give its place and say that it holds a word this work does not use; list those places at the end. A sentence that holds "law", "laws" or "count" is quoted as it stands (A3 itself holds them), and the place is listed. Lean file names and theorem names that hold one of the first three words are given by place only (the repository, the folder, and "a file whose name holds a word this work does not use"), with the theorem's own name if that name is free of them.
- Write the files with your file-writing tool, never through a shell heredoc. `python -I -B -X utf8` for any Python. Do not run anything in the Lean folders.

## Hand-back (short)

The number of ledger entries by group; the number of sentences and of items by label; for each of A3's items 1 to 5, which clauses have the author's own words behind them and which do not; the sentences of A3 that need the clock rate; the places with the word "law"; the places where two files say different things about conservation (one line each); what is NOT STATED ON FILE; the candidates for observed lines; the places not quoted because of a word; what you did not read.
