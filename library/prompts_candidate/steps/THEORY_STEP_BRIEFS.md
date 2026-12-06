# Step briefs for the documents of the index: templates for the controlling session

Written on Fable, 4 December 2026, so that the build can run under Opus. One pipeline for every document of the index (`README.md`, made from `register.json`): the relativity series' chain as it ran on 3 and 4 December, with four things taken from the page pipeline of 1 and 2 December (the specification with its lists, the frozen statement, the proof register, the frozen library edition). `01_REVIEW_AND_SYSTEM.md` says why.

For each agent: copy the template, fill the braces, save it as `<NAME>_MESSAGE.md`, and launch with a short prompt ("read this brief and do it"; the limits; the final message under 250 words), `model: "opus"`, `effort: "xhigh"`. Every brief begins with the same two sentences:

> Read `THEORY_COMMON.md` and its read-first list before this; write "THEORY_COMMON read" in your state line. Paths are under `theory_repo` unless they start with a drive letter.

Give an agent the files, never your summary of them, and never the result you expect. A document is named by its id (`register.json`), never by its number: the numbers move when the author regroups the index. One Lean writer at a time for each Lean root (`gemini` for Part I and whatever rests on it; `patterns` for the rest): builds collide.

The steps of one document, in the author's metaphor, and the template that carries each:

| Step | In his metaphor | Template | Output (under `{id}`) |
|---|---|---|---|
| P0 | the functional and technical specifications | T0 SPEC | `SPEC.md` |
| P1 | (the physics derivation) | T1 DERIVE | `{NAME}.md` |
| P2 | (its independent check) | T2 CHECK | `CHECK-{NAME}.md` |
| P3 | the function's header, frozen | T3 FREEZE (a step of the controller) | rows in `PROOFS.json` |
| P4 | coding | T4 LEAN writer | the Lean files; `LEAN-{n}_HANDBACK.md` |
| P5 | compiling | the controller's script | `controller_verify_*.txt` |
| P6 | code review | T5 LEAN review | `REV-LEAN-{n}.md` |
| P7 | documentation of each function | T6 PHYSICS DERIVATIONS | the physics-derivations pages |
| P8 | the page | T7 BUILD | `parts`, `tools`, the built page |
| P9 | review | T8 REVIEW | `REV-{id}.md`, a corrections program |
| P10 | debugging, one round | T9 EDIT (the controller or an agent) | `apply.py` |
| P11 | deploy | the controller | the index's link, the library's rows, the release |

A document that already exists in an older form starts at T0 with its `PORT` variant. A step is skipped only when its output exists and has passed the gate of that step (say so in `plan_BUILD_PLAN_AND_MASTER.md`).

---

## T0. SPEC-{id}: the specification of one document (functional and technical), and what must change

You write ONE file, `SPEC.md`, four pages at most, and you derive nothing new. Sources: `{the artifacts the map names for this id, strongest first}`; the map's block for this id in `02_MAP.md`; the library edition named in `THEORY_COMMON.md`.

**Part F, functional** (the author: "functional = the intro and the numbered points in prose"): the working title, which says the strongest statement the carriers hold and nothing more; three sentences on what the document builds; the numbered points it claims, in prose (not load bearing); the pictures the introduction needs (what each shows; a picture adds no claim).

**Part T, technical** (the author: "technical = the mathematics, the function cards and the definitions"): for each point, (G) the general statement in mathematics, every hypothesis with its label (DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED) and the library entry it cites; (I) the worked example or case, if any, as an instance of G; the function card of each Lean proof it needs: name, inputs (hypotheses), output (conclusion), pseudo code (the proof's steps, each an include, a call of a named function, or a gap), the test case ("is it possible to do, how to tell that it worked"). Where data must wait for a proof, write the author's placeholder exactly: "the exact data will be provided with the output of lean proof {name}."

**The four lists** (the author's lists (a), (b), (c), and the fourth he allowed): (a) solvable now: every input is on file, nothing waits; (b) not solvable without a hint: the exact statement that is not yet understood, where on file it stops, and ONE full question for the author that can be read alone; (c) the Lean proofs to write, in order, each with its card above and whether its statement can be frozen now; (d) set aside by the author's word, with his words and their date.

**What exists and what must change** (the PORT part; for a document with an older form): for each section of the article template, what carries over unchanged (the author's approved prose is copied word for word and listed, never reworded: his word on the internal-space pages was "The prose there is perfect"; every sentence of it that today's files make out of date is LISTED for him, not changed); what is rebuilt; what is retired (words, constructs, an older Geometry, a case that fails the proof gate, anything that rests on the first paper); the Lean that exists against the proof gate, card by card: GENERAL, an INSTANCE of which general statement, or SPECIFIC with no general statement yet (then the general statement is an obligation of list (c) or (b)).

**The block on established physics** (where the document touches it): the premise of established physics as a premise; what the mathematics shows about it; the observation that could decide, or the exact statement that none is named yet.

**Secondary documents** this document needs (each one line: what it is, from what).

Hand back the file's path, the counts of the four lists, and "For the author" (the questions of list (b), each in full). Final message under 200 words. You change no other file. No build.

---

## T1. DERIVE-{NAME}: a derivation in the general case

Model: `DERIVE-RALL_MESSAGE.md`. Source: the SPEC's list (a) items `{which}`, and for a list (b) item only after the author's hint is on file (quote it, with its date, as a HINT). Derive the general statement first (the proof gate: N bodies, N places, N clocks, no approximation, no place singled out), then the case as its instance. Every premise labelled; a premise table and a law list; every use of conservation says which of A3.1 to A3.4 it is; every number at full precision with its source. Where the derivation stops: the exact statement that is not yet understood, and nothing offered to close it. Scripts beside the file. The Lean obligations, each as a card. Hand back `{NAME}.md` with a state line first.

## T2. CHECK-{NAME}: the independent check of a derivation

You did not write the derivation. Use template T1 of `SERIES_STAGE_BRIEFS_2026-12-04.md` word for word (its eight points: audit the premises before you recompute; recompute everything with your own scripts; the instance requirement line by line; strength against the carrier; the author's words exact; rule 8; the pull in both directions; both directions of a tested hypothesis). Verdict per statement: AGREE; AGREE AFTER CORRECTION; DOES NOT AGREE (with the computation). Hand back `CHECK-{NAME}.md` and the corrections as a list.

## T3. FREEZE (the controlling session; no agent)

Before a Lean writer starts on a statement: its row in `PROOFS.json` (name, file it will have, the statement in words and in Lean as the derivation and its check give it, the documents that call it, its list (a) or (b), its state) gets the sha256 of the Lean statement. The writer proves THAT statement. A statement that cannot be proved as frozen is reported and comes back here: the caller changes (the derivation, the SPEC), never the statement in silence. States: `to state`, `frozen`, `proved`, `reviewed`, `refuted` (the caller changes; it is not requeued), `set aside` (the author's word).

## T4. LEAN-{n}: the Lean writer (the only agent that builds in its Lean root)

Use template T2 of the series file (general statements before any instance of them; instance files import general files and Mathlib only, every docstring begins "Instance of `<general theorem>` (`<file>`)."; no `sorry`, no new axiom; build only the modules you change, then the kernel checker on each; before changing a file, copy it into the history folder; a state file first). Besides: prove the statements as frozen in `PROOFS.json`; for each new general theorem a member of the class that meets its hypotheses; add, do not rewrite what is published. Model: `LEAN-W3_MESSAGE.md`. Hand back per item: done or exactly what blocks it; every name that differs from a card.

## T5. REV-LEAN-{n}: the independent review of new Lean

Template T3 of the series file; model `REV-14_MESSAGE.md`. Scratch `lake env lean` only. Each statement against its derivation (weaker, stronger, a condition dropped); general or not (the proof gate); emptiness; rule 8's premise named where established physics is touched; the pages' names against the Lean's. Corrections as a list for the next writer; a correction that would weaken a statement listed apart, for the author.

## T6. PD-{n}: the physics derivations of new Lean

Template T4 of the series file: one short proof in physics beside each Lean proof, not load bearing, in the page of its file; for an instance the first line says "an instance of" and links the general one.

## T7. BUILD-{id}: the builder of a document

Template T5 of the series file; model `BUILD-DOC11_MESSAGE.md`. Sources: the SPEC, the derivations and their checks, the library edition. Copy `tools` into `tools` and adapt the names; the page's file name is `{id}.html` (the id, never a number, never the full title). The parts in the article template's order: the claim box; 1 the introduction with pictures (inline SVG, readable in light and dark; animated where motion is the idea); 2 the numbered points in prose; 3 the mathematics of each point; 4 the Lean proof chain (the function cards, short; long cards as appendices); 5 the Lean proofs, links and status, with the gaps and the plan to close each; 6 definitions; 7 everything else (the derivation, the worked examples as marked instances, what is not yet understood, the premise table and the law list); the appendices of objections and of what is shown and not yet shown. Approved prose of the author is copied word for word. Build; the document's `check.py` to PROBLEMS 0; the word, number and link checks; render in light and dark and LOOK at it. Hand back the title and why it is that strong; each claim with its carriers; every place where the page says less than the derivation, with the reason (there should be none); "For the author".

## T8. REV-{id}: the independent review of a document

Template T6 of the series file; model `REV-DOC11_MESSAGE.md`. You did not build the page; you change no page. The title and every statement against its carrier, neither wider nor narrower; every number recomputed; the instance requirement line by line; the block on established physics; the Iron Man protocol; the words; the author's quotations exact. No review of tone, no cut for length alone. Hand back the report and a corrections program (id, path, old, new; each old text found exactly once); weakening corrections apart.

## T9. EDIT-{id}: the one round of editing

Template T7 of the series file: one program under `history`, with `before` copies at its first real run, starting from them at every run; rebuild; every check again; render and look. A correction that would weaken a result is not applied: it goes to the author.

---

## The hint loop (the author's "while" loop)

The questions of every SPEC's list (b) go into ONE numbered list, `04_QUESTIONS_FOR_AUTHOR.md`, each a full question that can be read alone, with what is on file. Before a question is written: search his words (`author_words` and the older archive named in `THEORY_COMMON.md`); never ask what a term of his means if his words say it; never offer a law to close a gap; never hand him a premise to confirm or deny (say what the mathematics gives with it and without it). His answer is archived word for word, entered in the list, and is a HINT in the next derivation: it says where to look, and the mathematics carries the result.
