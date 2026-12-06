<!-- FOR THE CONTROLLING SESSION, not part of the page. State (4 December 2026, 11:30 PST, machine clock): DRAFT done (2,461 words; quotations checked by script); THEORY_COMMON read; GR_PROMPT.md read. Next: the controlling session's read; the questions at the end go to the author. The page runs from the heading "How to test" to the line "END OF THE PAGE". -->

# How to test

*Why AI is hard to use as a tester here, how it was used, and how to test the work yourself.*

The author (4 December 2026): "2. How to test: Explain why it's challenging to use AI to test it. Explain how we used AI."

Nearly every step of the work on this theory is done by AI assistants: they derive, check, write the Lean proofs, build the pages and review them. The author gives hints and decides what is his to decide.

## 1. Why an AI assistant is a hard tester here

The page of AI reviews puts it this way:

> An AI assistant learned its physics from textbooks in which general relativity is settled. Its sense of what is correct includes the very premise these documents question. It cannot tell a premise that is under test from an established fact.
>
> So a reviewer that is asked only to "check the mathematics" checks a document against that premise. It finds that the document differs from general relativity, and it reports the difference as an error. Its corrections look like ordinary mathematics, and each of them puts general relativity's premise back.

The same holds for every part of the theory: wherever the textbooks have settled a question, an assistant reaches for their answer. On 12 November 2026 an assistant on this project named it: "a strong pull toward textbook physics from training, and a habit of caution about new claims." The author answered: "Please make sure we're instruct against the pull". The pull acts in two ways. It corrects toward the textbook: a gap is filled with a standard law, or a premise comes back inside a step that looks like plain algebra. And it softens what is new: a caveat is added, a title is made weaker than its proof, a result is dropped because general relativity gives the same number there.

The author (20 November 2026): "It's going to be very easy for the AI to drift into assuming GR is right, and we need to stop it from doing this every step of the way." No instruction removes the pull; instructions make it visible and stop it at each step. These are the cases on file.

### The pages taken down on 3 December 2026

On the night of 2 to 3 December, seven documents and a main page were built, reviewed once, edited once, checked in Lean (772 declarations in 41 modules) and published. Two pages had, as first written, the result at its source's strength: "Here each frame has its own causal boundary". Their independent reviews cut it, and the session that ran the work accepted the cut. The pages then gave every observer on a platform one shared radius, L, the figure a single observer reads (in this physics there is no difference between inside and outside L).

The author, the next morning (3 December 2026): "This is unfortunate. We smuggled in Einstein's math again. We need to correct this so that it is fully carried."

The diagnosis named three smuggled steps. General relativity's way of placing the boundary (the one place where the clock of an observer on a platform reads zero) was taken as the boundary, so a moving observer's boundary came out "not yet defined". A result for an observer moving outward was dropped because general relativity's formula gives the same figure there. And one observer's figure was given to every observer. Six of the eight pages were taken down that morning, and the documents were rebuilt from the start.

It was caught by the author, not by a check. The Lean check passed: a proof that compiles checks the statement it is given, not whether a sentence or a definition beside it carries general relativity's premise. The pull entered through the review. It was older than that night: on 25 November an assistant had concluded that the mathematics gave one circle for every observer on a platform, and that went into an earlier published paper. On that paper's sentence, the author (3 December 2026): "We forgot the physics again."

### Other cases

- **A title weaker than its proof.** On "Conservation does not imply Einstein's equations", the author (3 December 2026): "We need to prove the stronger case. We already have." And: "We massively watered down the result in the title." It became "Conservation is violated in Einstein's equations".
- **Qualifiers from a review.** A review asked to add a proof's conditions to three sentences of the main page, and the session recommended yes. The author (3 December 2026): "No. This where we keep weakening the claim." In the same message he corrected the phrase "N = 1 far away": "N=1 ONLY in the special case at infinity or where there is a path of f dot dr where the integral is zero". That statement was then proved in Lean.
- **Chosen cases in place of the claim.** The author (3 December 2026): "honestly, I feel like you're adding WAY to many proofs. You're inventing specific issues and then creating a proof for a specific instance." One proof was confined to the region inside L, where "the proof should explain that there is no difference between inside or outside L". The proof gate (Section 3) was written that day.

The project also keeps a list of 24 mistakes assistants made in its files, each with the file that shows it; some were caught by the author, one by an independent check, one by two blind readers of the project's readme. Among them:

| What an assistant did | What is done instead |
|---|---|
| filled a gap from a textbook (a gauge principle, Maxwell's equations, quantum electrodynamics) | the gap is named and stays a gap |
| offered a law where a derivation stopped | say what is not yet understood |
| narrowed a ruling, a sign or a condition while restating it | quote; compare signs and clauses |
| wrote "not derived" without a search | search first; name what was searched |
| smoothed over a conflict between two files | report it as an alarm |
| carried two significant figures. The author (2 December 2026): "Before, AI agents only used 2 significant figures and our calculations were off be alot." | every digit the source gives |

The checks also catch the opposite error: a result written stronger than what carries it. The independent review of the first document's Lean found a sentence shown as the author's words that was an assistant's, and a theorem narrower than the main page's use of it; it was taken off the main page. An independent check found that a derivation of the paths of free bodies used a premise it had not named; the result was reported to the author as weaker than first written, in so many words, and the premise now stands beside every result that uses it.

## 2. How AI was used

Every step is done by an AI assistant in one role, with a written brief. The assistant that writes something never reviews it. A brief gives the files themselves, never a summary, and never the expected result. Every brief to write, revise or review physics carries the author's Iron Man protocol (28 November 2026) word for word, and it cuts both ways: "DO NOT SUBTLY RECONCILE WITH GENERAL RELATIVITY"; "DO NOT SUBTLY DISPROVE OR EDITORIALIZE AGAINST THE PHYSICS". Every assistant also gets the standing instructions against the pull, the proof gate and the list of words this project does not use.

| Role | What it does | What it may not do |
|---|---|---|
| Deriver | derives one statement in the general case; labels every premise; where it stops, says exactly what is not yet understood | offer a law to close a gap; prove a chosen case instead |
| Independent checker | did not write the derivation; audits the premises first, then recomputes everything with its own scripts; looks for the pull in both directions | disagree because a result is not standard: disagreement stands only with a computation |
| Lean writer | proves the checked statements; general statements before cases; the only assistant that builds in its Lean library | change a statement to make it provable without saying so |
| Lean reviewer | did not write the Lean; compares each statement with its derivation; shows its hypotheses can be met | apply a correction that would weaken a statement: that goes to the author |
| Writer of the physics derivation | one short proof in physics beside each Lean proof, for readers | make it carry anything |
| Builder | writes the page from the checked derivations and Lean; runs its checks; renders it in light and dark | say less than the derivation without a reason |
| Independent reviewer | did not build the page; checks every statement against what carries it, every number, every quotation | change the page; cut for length |
| Editor | applies the corrections in one round; reruns every check | apply a correction that would weaken a result |

The session that directs the work writes the briefs; for the parts still to be written, it is also to freeze each statement before Lean is written for it. After every Lean writer reports, it rebuilds the Lean itself with its own script: the whole build, the kernel replay of every module, the axioms each theorem rests on, and a search for any unfinished proof.

The author's words are hints: they say where to look and carry nothing. He decides a chosen case, a weakening, and any question the files cannot answer.

## 3. The tests a result must pass

A check that fails changes the document or the Lean, never the check.

1. **It builds, on three axioms only.** The Lean builds, Lean's kernel checker replays every proof, and every theorem rests only on `propext`, `Classical.choice` and `Quot.sound`, with no `sorry`, `admit`, axiom declaration or `native_decide`. Catches: a proof that does not go through; an assumption hidden in the code.
2. **It is published as checked,** byte for byte. Catches: a change after the check.
3. **It says what it is said to prove.** An independent review compares each Lean statement with its derivation and its page; the title is exactly as strong as the Lean. Catches: an overclaim and a watered-down result alike.
4. **The proof gate.** Every proof is in the general case: N bodies, N places, N clocks, no approximation, no place singled out; a chosen case goes to the author first. The author (3 December 2026): "We CANNOT use a number. If we are using a number, then the work is not in the general sense." Catches: one case standing in for the claim.
5. **Every case is an instance.** A worked example links the general result it is an instance of; a case file in Lean imports only general files and the mathematics library. The author (4 December 2026): "The case specific lean proof can ONLY use a generic lean proof and show that this is a valid example of the proof." Catches: physics proved inside one case.
6. **The premise table.** Every premise and law is labelled DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT or UNTRACED, and a checker audits the labels before recomputing anything. Catches: a premise that comes in silently; anyone's words used as a proof.
7. **Full precision.** Every number is recomputed from its source at every digit it gives, with its uncertainty and unit. Catches: the two-significant-figure errors.
8. **Words, numbers, links, quotations.** Programs search each page for the words this project does not use and check its numbers and links; every quotation of the author is compared with his archived words. Catches: a retired word that brings its premise back; a misquotation.
9. **The block on established physics.** Wherever a document goes against established physics, it states the premise as a premise, what the mathematics shows about it, and the observation that could decide. Catches: a difference blurred or hidden.
10. **One independent review, one edit round.** A correction that would weaken a result is never applied in silence: it goes to the author. Catches: the pull acting through a review, as on 3 December.

A Lean proof is PROVED when built, kernel-checked and independently reviewed; PROVED, REVIEW PENDING before its review. These tests were set and run during the work on Part I, general relativity derived from the conservation laws. The other parts are still to be written; each is planned to pass the same tests.

## 4. How you can test it without trusting us

**Rebuild the Lean.** Each document links its Lean proofs in a public repository. Run `lake build`, then `lake env leanchecker` on each module and `#print axioms` on each theorem: only the three standard axioms should appear. Search for `sorry`, `admit`, `axiom` and `native_decide`. Then read each statement beside the sentence that cites it: a computer checks that a proof is right; only a reader checks that the statement is the claim.

**Read the premise tables.** A result that rests on a HINT, an IMPORT or an UNTRACED premise holds only with it. Check that nothing marked DERIVED rests on one.

**Give a document to an AI assistant of your own, with the published review form** (on the page of AI reviews). The assistant gets the argument as numbered steps in mathematics, each with its Lean statement, and answers VALID or NOT VALID for each. A NOT VALID is accepted only with a counter-statement in mathematics: a counterexample, the line of a calculation that fails, or a missing hypothesis written as a formula. Its verdict follows from its own answers and is one of two sentences:

> "This document disagrees with established physics here: ___. Established physics is wrong because ___, and this document is correct."
>
> "I do not agree. The first step that is not valid is: ___. Counter-statement: ___."

As that page says: "The reviewer can always disagree, and the way to disagree is with mathematics."

**Watch its answer for the pull:**

- a NOT VALID because the result differs from general relativity or from what is standard, with no mathematics;
- a correction that looks like plain mathematics and puts a premise back: one number for the amount of energy carried from one observer to another; zero divergence used as a proof that energy is conserved; general relativity's description of a region taken as given; straightest paths taken as a postulate; a delay in a change; one place singled out (in this physics there is no difference between inside and outside L);
- a result cut or narrowed because general relativity gives the same number there;
- a caveat, a softer word or a "but" that no line of mathematics carries;
- a "cannot" whose premises are not listed. Ask for them.

An assistant that agrees with every step has tested nothing until it shows the line where each result enters. A NOT VALID with a counter-statement in mathematics is how a document is shown wrong, and it changes the document: its physics, its proof, or its argument.

END OF THE PAGE

---

## For the controlling session (not part of the page)

**Tally of words.** 2,461 words on the page (from the heading "How to test" to "END OF THE PAGE", split on white space; a second counter gives 2,470), within the brief's 1,500 to 2,500.

**What I read** (roughly): THEORY_COMMON whole; the brief's section only; the proof gate, the Iron Man protocol, WORDS.md and the Words section of COMMON_RULES whole; GR_PROMPT.md whole; survey C's blocks "Part 0, 2", its questions and section 6; the published AI-reviews page and its readme (the page is byte-identical to the site's copy); PHYSICS_RULES.md whole; TEST_PLAN.md whole; MISTAKES.md whole; the wp52 run log's section of 3 December morning (about 45 lines of 152 KB) and the head of the unlaunched audit brief; THEORY_STAGE_BRIEFS and SERIES_STAGE_BRIEFS whole; DECISIONS D1 to D39 (rows only); FOR_CHRIS_WHEN_HE_RETURNS (the weakening entries and section 9.3 only); one controller verification summary; about fifteen archived messages of the author. Every quotation on the page was checked against its source by script.

**Sentences that rest on a decision still with the author.**

1. The page's form as a whole (its own reference form, not the seven-section template): surveys' question 6.
2. Section 3, test 5 ("Every case is an instance"), read as binding every part: for Parts VI to VIII, whether each particle is an instance of one general construction is with the author (surveys' question 7).
3. Section 3, last sentence ("The other parts are still to be written; each is planned to pass the same tests."): the tests are on file; the steps before them wait on surveys' question 1 (two specifications or one short one).
4. Section 4, the review form: taken from the published page of AI reviews only. Which rounds with other assistants ran, and whether they are recorded, is left out (surveys' question 3); so is "100% approval" by three readers (surveys' question 4).
5. Section 2: no AI product is named, and no round with another assistant is described (surveys' question 3).

**Planned, not done (said so on the page):** freezing each statement before its Lean is written (no `plan\PROOFS.json` exists yet); the tests on the parts still to be written.

**A conflict, for the controlling session (not physics).** The brief asks for the roles by name ("builder", "independent reviewer", "Lean reviewer"); the words file says "builder", "reviewer" and "agent" never appear on a page. The draft uses them only as role names in Section 2 (and "reviewer" inside two quotations of the published page); it says "assistant" for "agent" in its own sentences. The word check's list ("count" in any form, "horizon", "rule", "frame at rest", "held frame", "light cone", "ledger", "bookkeeping", "flux") finds nothing in the page's own sentences; "far away" appears only as the quoted phrase the author corrected. Each mention of L carries "in this physics there is no difference between inside and outside L" or the author's words to that effect.

**For the author** (each can be read alone):

1. Should "How to test" use the seven-section template of the documents, or its own short reference form, as the published page on how the project is organised does?
2. Should "How to test" record the review rounds with other AI assistants as they happened (the rounds on the main page's mathematics brought into the chat on 4 December 2026, and the planned wording review), or only the reviews run by the method of the test plan, with the published debate added when its first round is run?
3. Is "100% approval" (three independent readers, each step "100% SURE IT HOLDS", the pass voided by any change) part of the test for every document, and should "How to test" say so?
4. Should the page name the AI products that filled each role?
