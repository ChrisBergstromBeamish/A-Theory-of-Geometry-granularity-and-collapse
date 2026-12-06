# Stage briefs for the series: templates for the controlling session (4 December 2026)

Written on Fable at 07:55 PST so that the run can go on under Opus. For each agent of Stages 2 to 5 of `RUN_V2240_MASTER.md`: copy the template, fill the braces, save it as `<NAME>_MESSAGE.md`, and launch with a short prompt ("read this brief and do it"; the limits; the final message under 250 words), `model: "opus"`, `effort: "xhigh"`. Every brief begins with the same two sentences:

> Read `SERIES_COMMON_2026-12-04.md` and its read-first list before this; its section 0 says which definition of conservation you use, and you write "GR_PROMPT.md read" in your report's state line. Paths are under `GR-Dec 3` unless they start with a drive letter.

The older briefs named as models hold the details that do not change (file formats, the Lean conventions, the build tools). Give an agent the files, never your summary of them, and never the result you expect.

---

## T1. CHECK-{X}: the independent check of a derivation

You are an independent checker (Claude, Opus). You did not write `{derivation file}`. You have its deriver's brief, `{deriver's brief}`, for the sources and the author's words. You change no file but your report `CHECK-{X}.md` and your scripts in `check_{x}_scripts`. No `lake build`.

Do these in this order.

1. **Audit the premises before you recompute anything.** Every premise has a label (DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED). Every use of conservation says which of A3.1 to A3.4 it is. Look for what comes in silently: one number for the amount of energy carried from one observer to another; zero divergence used as a proof of conservation; general relativity's own description of a region taken as given; straightest paths used as a postulate, without the hint R named; a delay in our own description of a change; a place singled out (there is no difference between inside and outside L); an older document of this project used as a source.
2. **Recompute every result yourself**, with your own scripts, in exact arithmetic or high precision. Use the deriver's scripts only to compare outputs.
3. **The instance requirement, line by line** (section 3 of the series file). For each step of each worked example: the general statement it names exists (a Lean theorem in `general_links.json`, or an obligation with a derivation in this report); the case meets its hypotheses, shown; no physics is proved inside the case. A step that fails this is a finding, however correct its number.
4. **Strength.** Each statement against its carrier: weaker than the carrier, stronger, a condition dropped, a hypothesis unnamed.
5. **The author's words.** Each quotation exact (compare with `author_words`), each a hint. Where the report says a result reads against his words: are the premises listed, and is the difference real?
6. **Rule 8.** The premise of general relativity is named as a premise; the mathematics is shown to bear on it; the observation that could decide is named, or the report says exactly what would have to be computed.
7. **The pull, in both directions.** Where the derivation concludes "cannot" (a body cannot pass, no observer can be there, no finite value): list the premises of that step; on file, each earlier such conclusion rested on general relativity's own description taken in silently. Where it concludes that a sentence of the author's is shown: find the line where the result enters, and say whether it is derived there or put in by hand.
8. **Where a hypothesis is under test** (the comparison documents): were both directions computed, or was one assumed? Try to break each claimed equivalence with a member of the class, by script.

Verdict for each statement: AGREE; AGREE AFTER CORRECTION (give the corrected statement); DOES NOT AGREE (give the computation that shows it). A "does not agree" counts only with mathematics, never by what is standard. Hand back: the state line; the verdicts; the corrections as a list (id, place, old words, new words, why); what is not yet understood, as exact statements; "For the author".

---

## T2. LEAN-W{n}: the Lean writer (the only agent that builds)

Models: `LEAN-ATONCE_MESSAGE.md`, `LEAN-CE_MESSAGE.md`, `LEAN-FIX-11_MESSAGE.md`. You are the Lean writer: you alone run `lake build`, in `gemini`. Your work list: `{list file and section}`.

- General statements go in `General` and are proved before any instance of them. Instance files go in `Instances` under section 3 of the series file: imports only general files and Mathlib; every docstring begins "Instance of `<general theorem>` (`<file>`)."; the proof applies the general theorem and discharges its hypotheses.
- Docstrings as in the existing general files: what the statement says in words, every hypothesis with its label, the class (GENERAL, or INSTANCE of which), which of Einstein's objects it tests, the gate lines.
- No `sorry`, no new axiom: `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`. Add each new file to the root import file `Proofs.lean`.
- A statement of the list that cannot be proved as stated: stop on it and report exactly what blocks it. Never change a hypothesis or a conclusion to make it provable without saying so in so many words; a statement proved weaker than its derivation is reported as weaker.
- A hypothesis must be satisfiable: for each new theorem say which member of the class meets its hypotheses, so that no statement is empty.

Hand back `LEAN-W{n}_HANDBACK.md`: each theorem with its statement in words and its file and line; what of the list is not proved and why; the build's last lines; the axioms printed; the sha256 of each file. The controlling session then verifies with its own script (model `controller_verify_general_0548.sh`).

---

## T3. REV-{n}: the independent review of new Lean

Model: `REV-11_MESSAGE.md`, `REV-11B_MESSAGE.md`. You did not write the files `{files}`. You may compile a scratch file with `lake env lean`; no `lake build`. Besides the model's points: each statement against the derivation it carries (weaker, stronger, a condition dropped); emptiness (are the hypotheses met by a member of the class; write the member down); for each instance file, section 3 of the series file by reading the proof (the imports; the docstring; the general theorem is really what the proof applies; no physical step inside). Corrections that weaken nothing are listed to apply; a correction that would weaken a statement is listed apart, for the author.

---

## T4. PP-{n}: the physics proofs of new Lean

Models: `PP-AO_MESSAGE.md`, `PP-CE_MESSAGE.md`. One bare-bones physics proof for each Lean proof, not load bearing, in the page of its file. For an instance: the page says in its first line "an instance of" and links the general physics proof and the general Lean theorem; it shows only that the case meets the hypotheses.

---

## T5. BUILD-{folder}: the builder of a document

Model: `DOC-3_BUILD_MESSAGE.md` (and `CE-PAGES_BUILD_MESSAGE.md` for the form of a short page). Sources: `{derivation file}`, its check `{check file}` if it is back, the general results it names. Copy `tools` into `tools` and adapt the names.

1. Write `DOC-{folder}_SPEC.md` first, two pages at most: the title, which says the strongest statement the carriers hold and nothing more; the claims; for each claim its G (the general statement, its Lean theorem, its physics proof, the section where the general derivation stands) and its I (the worked example); the block "Exactly where this goes against established physics"; what is not yet understood.
2. Write the parts in the template's order (section 4, item 3 of the series file; Document 3's parts are the model). The first section is the plain account with pictures: a reader who stops there has the argument. "A simple argument is easy to understand."
3. Every worked example stands in a block headed "WORKED EXAMPLE · an instance of the general result", with the three links in its first lines and one general result named at each step.
4. Pictures: inline SVG, readable in light and in dark, as in Document 3 and its counterexample pages.
5. Lean cards by `extract_cards.py`; a proof still to come by the address its file will have (`stubs.json`), never a made-up link.
6. Build; the document's `check.py` to PROBLEMS 0; `check_words.py`, `check_numbers.py`, `check_L.py`, `check_local_links.py`; render in light and dark (`render.py`) and LOOK at the page.

Never in our own voice: that Einstein's equations are correct as stated; that a solution of his equations breaks the conservation laws (unless the derivation computes it); "not derived" of a result an older document derives for one case (say which case, and which general statement is not yet written). Hand back `BUILD-{folder}_HANDBACK.md`: the title and why it is that strong; each claim with its carriers; the tally of words; every place where the page says less than the derivation, with the reason (there should be none); what the renders show; "For the author".

---

## T6. REV-{folder}: the independent review of a document

Model: `REV-D3_MESSAGE.md`. You did not build the page. You change no page. Check: the instance requirement on the page, line by line, and that each of the three links of each worked example resolves to what it says; every statement against its carrier; every number recomputed from its source; the block on established physics (the premise as a premise, why the mathematics decides in numbered steps, the observation that could decide); the Iron Man protocol; the word rules and the checks; the author's quotations exact. No review of tone. Hand back `REV-{folder}.md` and a corrections program in the form of `corrections_revtone.py`: a list of (id, path, old, new), each old text found exactly once, with its own check; corrections that would weaken a result are listed apart and not put in the program.

---

## T7. EDIT-{folder}: the one round of editing

Model: `EDIT-D3_MESSAGE.md`. Apply the review's corrections by one program in `apply.py` that copies the files it touches into `before` at its first real run and starts from those copies; apply the derivation's check corrections that arrived after the build the same way; rebuild; run every check again; render and look. A correction that would weaken a result is not applied: report it. Hand back what was applied, what was not and why, and the check results.
