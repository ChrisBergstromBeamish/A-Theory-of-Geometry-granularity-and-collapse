<!-- STATE (4 December 2026, 11:40 PST): draft written, whole; next: one independent review, one round of editing, the word and link checks. THEORY_COMMON read. The hand-back for the controlling session is at the end, below the line "END OF THE DOCUMENT"; it is not part of the document. -->

# How This Project Is Set Up

*Part 0 of the index: housekeeping, and how to read these documents. A reference page: nothing in it is load bearing.*

The author (4 December 2026): "1. How this project is setup - explain the software development metaphor, and how it's used."

## The idea

This project writes physics the way a software project writes code. A good program states its main logic up front, in a few lines, and keeps the details one level down, behind names: functions that anyone can open to see exactly what they do. The theory departs from established physics in places, so a reader has to be able to see the whole argument at once and then check every part of it.

The author (1 December 2026): "Let's think of a computer engineer handles data abstraction. We write functions and call functions."

The theory is built from three objects: the Geometry, Granularity and the Collapse. This document says nothing about their physics; it explains how every document of the theory is built, and how to read one. The documents are written, checked and reviewed with AI assistants working from written instructions; the next document, "How to test", says why that is hard and how it was done.

## The metaphor, part by part

**The functions are Lean proofs.** Lean is a computer program that checks mathematical proofs. When a proof passes Lean's check, its statement follows from the inputs it names, and from nothing else but the three standard axioms that Lean itself provides. The author (1 December 2026): "Input parameters are what lean uses as AXIOMS," and "Output parameters is what is proven."

**The main program calls the functions.** The index is the main program of the whole theory: it calls the documents in the order to read them. Each document has a main of its own, its claim and the numbered steps of its argument, and each step calls Lean proofs by name. The author (1 December 2026): "Software often has multiple layers."

**The comments carry nothing.** A computer ignores a program's comments, so the program cannot depend on them. Here the prose plays that part. The author (1 December 2026): "Each line of pseudo code will be a premise. We can use comments to describe the logic, but the comments cannot be load bearing."

**The include files are the axioms and the library.** The author (1 December 2026): "In our analogy, the AXIOM and premise files can be #include files used by the computer program." A document cites each axiom and each library entry by name and never restates it, so every document calls the same thing.

**Compiling is the check.** The author (1 December 2026): "The code needs to compile, and the lean code is the proof that it compiled." A step whose Lean proof is still to be written has not been compiled yet, and it says so, with its gap and the plan to close it.

**A website taken over.** The author (2 December 2026): "We're taking over a project that's 1/5th done. The developers left." The documents are the pages; the last part of the index is the library they call. Earlier material shows where to look and what the author meant, but its results are hints or imports until they are derived again in the present form. Two steps come before any page. The author (2 December 2026): "We need to go thru the documentation and ensure that it's internally consistent." And: "We need to create a source of truth". The source of truth is the library.

Three more parts are kept. **The requirements** are the author's words, archived word for word, and every quotation is checked against the archive; his words are hints, which say where to look, while the mathematics carries the result. **The style guide** lists the words the project never writes, with what it writes instead (such as "causal boundary"). **The issue tracker** is the lists of gaps, below.

## How to read any document

**The title** states the strongest result the mathematics carries, and nothing more. **The claim box** gives the claim twice: first in words, marked "not load bearing", then exactly, in mathematics, marked "load bearing", with its exact scope.

**"Load bearing"** means that the claim rests on the statement: if the statement were false, the claim would fall. Only mathematics, and observations as they were made, are load bearing here. Words explain and carry nothing; where they seem to differ from the mathematics, the mathematics leads.

**Requires · already proved · proves here · exports.** Below the claim box, like the top of a source file: what the document includes, the earlier proofs it calls, its new results and their status, and what documents after it may call. The author (1 December 2026): "Define the list of functions (this goes up top)."

**Established physics.** A document that touches it has a block headed "Exactly where this goes against established physics": the premise of established physics, stated as a premise; what the mathematics shows about it; and the observation that could decide. Being standard proves nothing, and being new disproves nothing.

**The seven sections,** set by the author on 2 December 2026, are the same in every document of the theory:

1. The introduction, with pictures. The author (2 December 2026): "It's really important to use pictures".
2. The numbered points, in prose (2.1, 2.2 and so on). Not load bearing.
3. The mathematics of each point (3.1, 3.2 and so on). Load bearing.
4. The Lean proof chain: a card for each proof, with its inputs, its output and its pseudo code. A long card goes to an appendix.
5. The Lean proofs: a link to each, its status, and for each gap the plan to close it.
6. Definitions of every object used above.
7. Everything else: the derivation itself, the worked examples, the table of premises, the list of laws, and what is not yet understood. The author (2 December 2026): "Move everything else here. We'll use this to build the math, and anything else we need to build."

Points 2.3, 3.3, 4.3 and 5.3 are one point, seen four ways. Appendices follow Section 7.

**General first.** The author (3 December 2026): "Every single proof needs to be in the general case."

A particular case stands in a block headed "WORKED EXAMPLE · an instance of the general result", whose first lines link the general Lean proof, its physics derivation and the section of the general derivation.

**Labels.** Every premise and every law carries one: DERIVED (from the axioms and observations, every step shown); OBSERVED (a raw observation); EXPLANATION (nothing rests on it); HINT (the author's words: where to look, never a result); IMPORT (taken from elsewhere, most often established physics, and not derived here); UNTRACED (origin not yet traced). Every result carries a table of its premises and a list of its laws.

**Status words.** PROVED: built, replayed through Lean's kernel (the small core of Lean that checks every proof), and independently reviewed. PROVED, REVIEW PENDING: the same, its review still to come. LEAN PROOF TO COME: a general statement not yet written in Lean, linked to the file where it will stand; LEAN INSTANCE TO COME, the same for an instance. DEFINITION: defines a term; nothing to prove. Where a derivation stops, the document says exactly which statement is not yet understood, and offers no law to close the gap.

**Numbers** carry every digit their source gives, with uncertainty and unit, and are rounded only for display.

## The three supports behind every document

> The author (4 December 2026): "If needed, we can create a list of secondary docs. We'll have
>  - secondary docs
>  - lean proofs
>  - physics derivations"

Every document links all three.

- **Secondary documents:** worked cases, older pages that have been moved, and background. The document does not rest on them.
- **Lean proofs:** the functions. They are public, and each link goes to the file and the line of the proof.
- **Physics derivations** (the library calls them the physics proofs): one short proof in physics beside each Lean proof, for a reader who does not read Lean. They explain and carry nothing; the one for an instance links the general one first.

These are not a document's own derivation (step 2 below), where its mathematics is first worked out, and which stays in its Section 7.

## The steps a document goes through

Every document passes through these steps, in this order. The middle column is the metaphor's name for each step; the right-hand column, its meaning here.

| Step | In the metaphor | What it means here |
|---|---|---|
| 1 | The functional and technical specifications | One file, before anything is derived. Functional: the title, what the document builds, the numbered points in prose, the pictures. Technical: each point's general statement in mathematics, every premise labelled, and a card for each Lean proof it needs. It also holds the issue tracker's lists. |
| 2 | (not named) The derivation | The mathematics worked out, the general case first, every number at full precision. Where it stops, it names the statement not yet understood. |
| 3 | (not named) The independent check | Someone who did not write the derivation audits its premises, then recomputes every result. |
| 4 | The function's header, frozen | The statement is written in Lean and fixed, with a fingerprint of its text, before anyone proves it. If it cannot be proved, the document that calls it changes; the statement never changes in silence. |
| 5 | Coding | The author (2 December 2026): "Writing the lean code". General statements first; a case only as an instance of one. |
| 6 | Compiling | The author (2 December 2026): "Verifying the lean code with out tool." The kernel replays the proof, and the axioms it rests on are printed: Lean's three standard ones, nothing else. |
| 7 | Code review | One independent review: each Lean statement against its derivation, neither weaker nor stronger, and general. |
| 8 | Documentation of each function | The physics derivations, one beside each Lean proof. |
| 9 | The page | The document in its seven sections; the author's approved prose copied word for word. |
| 10 | Unit tests | The page's checks: words, numbers, links, quotations against the archive, pictures looked at in light and dark. |
| 11 | Review | One independent review of the whole document: every statement against what carries it, every number recomputed. |
| 12 | Debugging, one round | The corrections, applied once by a program that keeps the page as it was. A correction that would weaken a result is not applied: it goes to the author. Every check runs again. |
| 13 | Deploy | Linked from the index, its functions added to the library, released. |

A document with an older form also starts at step 1; its specification says what carries over, what is rebuilt and what is retired. Whoever writes a piece of work never reviews it.

## Gaps and hints: the issue tracker

> The author (1 December 2026): "We'll have a list of
> (a) solvable,
> (b) not solvable
> (c) lean proofs."

Each specification keeps these lists, and a fourth for what the author has set aside. List (a): what can be done now, every input on file. List (b): what cannot be done without a hint: the statement not yet understood, where it stops, and one full question for the author. List (c): the Lean proofs to write, in order.

The questions go into one numbered list for the author, once his archived words have been searched, so that he is never asked what his own terms mean. His answers are kept word for word and enter the next derivation as hints. He wrote this cycle as a loop. The author (1 December 2026): "while (a or B not equal to zero)".

The lists are the data of the documents on gaps and on verification in Part 0, and of Part X.

## The library

The last part of the index, Part XI, is the library that every document calls.

The author (4 December 2026): "Let's also have a section at the end called "Library Functions and Reference". We'll use the web development metaphor, and put the relevant docs here. I'm thinking about the AXIOMS file. We can also include prompts." And: "We'll also have a list of "Anchors" which we can include as on file in the "Library Functions and Reference" section"

- **The axioms**, each with its mathematics: published for the documents on general relativity; for the whole theory, to be written.
- **The functions**: each quantity the documents compute, defined once, with its general proof: published for general relativity.
- **The anchors**: the observations that fix each constant of the three objects, with full value, uncertainty, unit and source: to be written.
- **The requirements of the proofs**: what a proof must meet before a document cites it.
- **The Lean proofs** and **the physics proofs**: two public repositories.
- **The prompts**: the instructions given to the AI assistants that wrote, checked and reviewed the documents: to be written.

A changed entry is written as a new version beside the old one, never edited in place, so a document always cites the text it was checked against.

## How the index numbers its documents

The index is made by a program from a register of every document. Each document has an identifier, a short fixed name such as `space-charge` for the electric charge space, which never changes. The number beside a document is only its place in the reading order.

When the author regroups the index, adding a document, moving one or splitting a part, the documents after the change take new numbers, so a reader may find a document's number changed. Its identifier has not, and the page of a new document is named by it, so links keep working. Cite a document by its title or identifier, never by its number.

The documents of Part I carry the numbers of the series on general relativity in which they were first published (for instance "Document 6"). Those are not their numbers in the index.

## How to check a claim yourself

1. Read the claim in the claim box, in mathematics.
2. Find the same formula in Section 3.
3. Follow the link beside it to the Lean statement, and compare the two: the Lean statement should say exactly what the formula says, no less and no more.
4. Look up any term you do not know in Section 6, or in the library.

An AI assistant can do steps 2 to 4 for you: give it the document and the Lean file, and ask whether the Lean statement says exactly what the formula says.

<!-- END OF THE DOCUMENT -->

---

# Hand-back for the controlling session (not part of the document)

**State:** draft written, whole (4 December 2026, 11:40 PST). THEORY_COMMON read. Next: one independent review, one round of editing, the word, number and link checks. No other file was changed.

**Read:** THEORY_COMMON whole; the HK-SETUP brief; `WORDS.md` and the section "Words" of `COMMON_RULES.md`; the article template (found under `PHYSICS_SPRINT_ONE_v0.1\`, not at the path THEORY_COMMON gives); SURVEY_C sections 2.0, 2.0a, the block "Part 0, 1", and, to see what is still with the author, its block on Part XI and its section 5; the published page "How This Project Is Organised"; Part 1 of the two workflow files (msg_1029, msg_1109); THEORY_STAGE_BRIEFS; the index; section 4 of `plan\01_REVIEW_AND_SYSTEM.md`; the archive files of msg_1326, msg_1327 and msg_1329, and an archive search for the quotation of 3 December (msg_1180 to 1182). Every quotation in the draft was checked against its source file; the dates are the archive's. About 1,100 lines read in all.

**Words.** The brief says "stages"; `WORDS.md` lists "stage" under "Never" (the standing list), so the draft says "steps" throughout. `check_words.py` on this whole file: 0 in our own sentences. A further search of the document part for the other listed words (`process, mass, shape, weight, record, mapping, fit, tune, field, pull, far away, arrives, travels, late, count, rule, horizon, light cone, frame at rest, flux, orthogonal`) and for `agent, reviewer, builder`, product names, message numbers, version numbers and local paths: no hit. No person is named. Every quotation of the author (19 in all) was found word for word in its source file; dates are the archive's.

**Tally of words** (the document only, from its title to the line "END OF THE DOCUMENT", the table included, Markdown marks left out): 2,414 words. One table (13 rows).

## Sentences that rest on a decision still with the author

The question numbers are those of SURVEY_C, section 5.

1. Step 1 of the table ("One file, before anything is derived. Functional: ... Technical: ..."): what is done today (template T0: one file, a functional and a technical part). Whether a document gets two full specifications or the short one is question 1.
2. "Every document passes through these steps, in this order." and the table as a whole: the one pipeline as it runs today (the relativity series' chain, with the specification and its lists, the frozen statement and the proof register taken from the page pipeline). Question 1 asks about the one pipeline and the specification step together.
3. "The seven sections, set by the author on 2 December 2026, are the same in every document of the theory": true of the documents that carry a claim. Whether Part 0 (this document included) and the library pages take the seven sections is question 6; the draft keeps the published page's reference form, as the brief asks.
4. "Two steps come before any page." and "The source of truth is the library.": whether the final pass's one list and a frozen, numbered edition of the library come before the documents of Parts II to IX is question 2. The draft says nothing of an edition.
5. "General first." with the paragraph after it (the worked-example block), and step 5's "a case only as an instance of one": the author's words of 4 December (msg_1284) bind the relativity series; THEORY_COMMON takes them for every document. Whether each particle of Parts VI to VIII is an instance of one general construction is question 7.
6. Step 13's "released", and "the page of a new document is named by it, so links keep working": where the documents of Parts II to XI live, and their releases, are question 8. The naming by identifier is the build template's today (T7).
7. "The prompts: the instructions given to the AI assistants that wrote, checked and reviewed the documents: to be written.", and in "The idea", "with AI assistants working from written instructions": both rest on the index's own entry for the prompts. Which prompts are published, and in what form, is question 5.
8. "Physics derivations (the library calls them the physics proofs): one short proof in physics beside each Lean proof", step 8 of the table, and "These are not a document's own derivation (step 2 below) ...": THEORY_COMMON's reading of the author's "physics derivations" (4 December). No words of his on file that this draft found define the term.

## For the author

1. The draft tells a reader that the "physics derivations" you listed on 4 December as one of the three supports of every document are the short proofs in physics beside each Lean proof (the library calls them the physics proofs), and that they are not the derivation in a document's Section 7, where its mathematics is first worked out. Is that what you meant by "physics derivations", or did you mean the Section 7 derivation, or both?
