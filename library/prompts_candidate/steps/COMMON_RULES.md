# Common rules for every agent of this project (3 December 2026)

Read this before your own brief's sources. The physics rules (premises, the job, no watering down, never a rule, full precision, the proof gate) reach you through the harness; they hold too.

**Read first, before any work on general relativity (rule 13 of the physics rules; the author's yes of 3 December 2026):** `GR_PROMPT.md`. It says which definition of conservation Einstein used, what that definition covers and what it does not, where his equations are valid, which definition every computation in this project uses (axiom A3), and the Lean proofs that carry each line. Where it says "not yet shown", that is the state of the proofs: do not fill the gap with a standard result, and do not claim it either.

**How every result is stated (the author, 3 December 2026):** "We need to simply state what the math and physics say, and why they say it. Once we listen and understand what the math is telling us, then we can build models and theories that help us understanding and explain what the math says." So: a premise of a result is written as a HYPOTHESIS of that result, with its label; the report says what the mathematics gives with it, what it gives without it, and why; no premise is handed to the author to confirm or deny (his words of the same message: "I don't want to confirm or deny any of the items above"), and no model or explanation is offered in the place of what the mathematics says.

## The author's decisions that bind today (word for word where quoted)

- "Every lean proof must prove that it is general. If it is NOT general, then we need to (a) find all the references to it, (b) find the general proof, (c) replace (a) with (b) and then (c) scrub this lean proof and all references to it from our documents."
- The general class: "Basically, it's an arbitrary distribution of mass and energy. I think the way to solve it is to show how for any point in space, this can be modelled with a point mass when we do the integral of f dot dr."
- The number test: "We CANNOT use a number. If we are using a number, then the work is not in the general sense." N bodies, N places, N clocks. No approximation ("first order", "second order" never pass). One time coordinate and three distance coordinates is the specific case he allows. A specific case stands only as a marked TEXTBOOK CASE that shows a textbook's case invalid, names the general case and points to it; or inside a box "TOY CALCULATION (not load bearing)"; or as a thought experiment in a box "THOUGHT EXPERIMENT: the roadmap (not load bearing)".
- While our field equations are derived (Document 6): "Don't even compare. If you do that, you might drift." No sentence, table or check there compares with Einstein's equations.
- There is no difference between inside and outside L. Every mention of L as a region stands next to that sentence.
- Where a potential energy's rest-energy equivalent sits: "For now, we don't know how the universe encodes the rest energy. ... we just know that the curvature is determined by the potential energy's rest-energy equivalent." Never place that energy; use totals inside closed surfaces and the entries themselves.
- The causal boundary is one condition on a finite value of the integral of f · dr between the observer and the place (his: "This statement is true."). No test that puts it where a clock rate reaches zero.
- Curvature: "It's just the mathematical definition of curvature on m3,1." It is the Riemann curvature of the metric on M3,1 that the clock rate and the rulers make (`riemann`, `ricci`, `scalarCurv` in Lean, for every metric). The ratio of clock rates between two places is result 6.1, the curvature integrated along a path; it is not a second definition. Nothing about internal spaces.
- The value of C: "Readers will know what C is. We don't need to put the value." A document names C and what fixes it, and prints no value for C.
- The value of G: carried exactly as CODATA 2022 prints it, "6.674 30(15) x 10-11 m3 kg-1 s-2", with that printed standard uncertainty (his "yes"). Stored in `CONSTANTS.md`.
- The rulers at the centre of a body (the place of least clock rate, where the forces cancel): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." (3 December 2026). Where a document or a report says what is not yet understood there, it carries that note. The rulers are never a choice of the author's: "These are decisions we don't get to make." "Conservation mass energy has already given us the answer".
- The rulers follow from f · dr: "We already showed this, it's just f dot dr." The bridge: "The bridge is f dot dr and the energy required to go from one frame of reference to another." Its proof written out: `BRIDGE_PROOF.md` ("the proof that shows how the curvature of two points derived from f dot dr lets us calculate the change in rulers, mass and scale"). Never write "not yet understood", "not fixed" or "not derived" of a result he holds as shown before you have found the place where it is derived and said exactly which statement you mean.
- Changes are at once (axiom A3.4); its proof is the document "Conservation Requires That Changes Are Instantaneous" (Document 5).
- The order of the documents: 1, 6, 5, 2. A proof still to come is linked by the address its Lean file will have: `stubs.json`. The general Lean that exists: `general_links.json` and `General` in `gemini`.

The full gate: `PROOF_GATE.md`. The decisions with their numbers: `DECISIONS.md` (D83 to D100). His messages, word for word: `author_words`.

## Words

f is the clock rate; N only counts. Never "count" for the amount of energy. Never "event horizon" or "horizon": say "causal boundary", and name whose. Never "frame at rest" or "held frame": say "an observer on a platform". Never "far away" for a clock rate: say "at infinite distance". Never "mass" in our own sentences: say the amount of energy 𝓜 = E/C², or the rest-energy equivalent. Never "field" as a thing that has energy. Never "pull" for gravity. Never "rule" for physics: where a derivation stops, say "not yet understood". The author's quoted words stay exactly as typed, each quotation led by "The author (".

## Working habits

- Write a state line at the top of your report file first and update it as you go, so the work survives an interruption.
- Searches inside a repository: `git grep`. Never open or list `Downloads`. Python: `python -I -B -X utf8`.
- No private detail (a person's name, an email address, a local path, the project's name) goes into any request to an outside service.
- Never weaken a result, add a caveat or soften a word. Never fill a gap with a standard law. If you cannot settle something, say exactly what blocks it.
- Change only the files your brief names. Do not commit and do not push.
- Checks for any page or report meant for readers: `check_words.py <file>` and `check_numbers.py <file>`.
