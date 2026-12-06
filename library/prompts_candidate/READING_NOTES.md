# Reading notes on the cleaned prompts (what a program cannot judge)

State (4 December 2026, 12:05): done. `clean_prompts.py` built the twelve copies and INDEX.md, and every check passed; I then read all twelve copies in full, and a word-level comparison of each copy with its source showed only the intended replacements. Next: the author decides whether these go public, and in what form (question B12). Nothing is published.

Each item below names the file (in this folder) and the place. Nothing listed here has been changed by hand.

## 1. Sentences that only make sense with the removed detail

1. **Two different files now carry one name.** `standing/GR_PROMPT.md`, section 1, last line: "Document 2's exhibit (`EXHIBIT.md`) and `EXHIBIT.md`" (Document 2's and Document 3's exhibits). `steps/THEORY_STEP_BRIEFS.md`, T7, and `steps/SERIES_STAGE_BRIEFS_2026-12-04.md`, T5: "Copy `tools` into `tools`" (the model document's tools folder into the new document's). The program prints these as NOTE lines on every run.
2. **"Paths are under ... unless they start with a drive letter."** The opening of `steps/THEORY_COMMON.md`, and the quoted first sentences of `steps/THEORY_STEP_BRIEFS.md` and `steps/SERIES_STAGE_BRIEFS_2026-12-04.md`. No path in the copies starts with a drive letter any more, and the templates no longer say in which folder an output goes: the step table of THEORY_STEP_BRIEFS ("Output (under `{id}`)"; `{NAME}.md`, `CHECK-{NAME}.md` without their folders), and `General`, `Instances` in SERIES_STAGE_BRIEFS T2.
3. `standing/GR_PROMPT.md`, opening paragraph: "The files it names by a short path (`doc2`, `doc3`) are in the working folder `GR-Dec 3` on the Desktop (`GR-Dec 3`)." The short paths are gone from the rest of the file, and the sentence now names one local folder twice.
4. `steps/THEORY_COMMON.md`, section 2: "in `axioms_premises` (AX) unless a path is given". No path is given now, so every file of that list reads as if it were in that folder. Section 2a, the paragraph before "Not sources": "the report folders `proofs` and `reports`" (two folders of two Lean projects). Section 3: "(the model: `parts` and `tools`; the newest: `doc11`)".
5. **File names that carried the author's name now say "author":** `04_QUESTIONS_FOR_AUTHOR.md`, `author_words`, `author_words_2026-11-12` (THEORY_STEP_BRIEFS, the hint loop; THEORY_COMMON, sections 2a and 5; SERIES_STAGE_BRIEFS T1 point 5; COMMON_RULES, the end of the decisions). No file on disk has these names.
6. `standing/GR_PROMPT.md`, section 5: the two links into the author's account became "the public repository `lean-proofs`" and "`physics-proofs`". A reader cannot follow them, and "Repository: the public repository" reads double.
7. `standing/PHYSICS_RULES.md`, the standing note on statements known to be false: "And, "1. yes." to this pointer." The question he answered is not quoted; the message number was the only pointer to it.
8. References a reader of the library cannot resolve: the Iron Man protocol's "21 underlying assumptions (Section 5)" and "Appendix D"; the final review prompt's "(A9) or interior eq. (37)"; in `standing/PHYSICS_KNOWN_FALSE.md`, "the paper's Section 5", "Section 7", "lines 405-412", "line 1252", "draft v5.1", "Curved Space V3, 13.5", "Gemini-physics-GUT V6 line 178". The file does not say which paper "the paper" is.
9. `review/PROMPT_ROUND_1.md` ends "They follow this section.", but the source file holds no Lean statements after it (the published page adds them).

## 2. Working detail that may not belong in public

1. **Which assistants ran the work, and their settings:** "Written on Fable ... under Opus" (THEORY_STEP_BRIEFS, THEORY_COMMON, SERIES_STAGE_BRIEFS), `model: "opus"`, `effort: "xhigh"`, "(Claude, Opus)", "the harness" (PHYSICS_RULES, COMMON_RULES), "The runner puts it at the top of every Codex run" (PREMISE_RULE), "Codex's global instruction file".
2. **Times of day with the time zone** (PST): PROOF_GATE (six), GR_PROMPT (the update stamps), SERIES_STAGE_BRIEFS (the opening). The dates stay by the brief; the times are not needed for any rule.
3. **Local working names:** the folders `GR-Dec 3`, `theory_repo`, the Lean roots `gemini` and `patterns`, "on the Desktop", and "Never open or list `Downloads`" (THEORY_COMMON section 6; COMMON_RULES, working habits).
4. **Internal ids and stamps:** ledger rows RL-840, RL-842, RL-843 (PREMISE_RULE); decisions D83 to D100 (COMMON_RULES); work packages wp24 to wp37 (THEORY_COMMON); claim W6-5-1 and blocker E-16 of "the Gemini package" (PHYSICS_KNOWN_FALSE: another assistant's package named as where U-1 was first found); the controller's script `controller_verify_general_0548.sh`; the module's sha256 in PHYSICS_KNOWN_FALSE (a hash of a local file, not an agent id: the program lets a 64-character hash through and fails on any shorter mixed hexadecimal run).
5. **Internal history:** PREMISE_RULE, "Why it exists" (an assistant's law in a document, results built on it); THEORY_COMMON 2a, "on a question an agent wrote without finding the earlier work", and section 2's KNOWN STATE (the three object files failed their last consistency read, 24 places).
6. **The author's paste, word for word:** the Iron Man protocol's point 4 ends with a fragment of another sentence ("l use the iron man protocal to make the"). The rule keeps his words as typed; whether the public copy keeps the fragment is his.

## 3. What the program decided by a stated rule, for the author to confirm

1. **The names of scientists inside named terms are kept:** Bianchi identity (GR_PROMPT, PHYSICS_KNOWN_FALSE), Riemann curvature (COMMON_RULES), Levi-Civita connection, Komar integral, Killing energy (PROMPT_ROUND_1), Newton's law (PHYSICS_KNOWN_FALSE), "Cavendish, 1798" (THEORY_COMMON, the value of G). The brief allows only Einstein and Schwarzschild; the program fails on any of these names outside its listed terms, and on any capitalised word never used in lower case that has not been read and listed. Lean names that hold a name, such as `BornExponent.lean`, are kept as identifiers.
2. **Names of assistant products are kept** (Claude, Codex, Fable, Opus, ChatGPT, Gemini): they are not persons.
3. **Paths of the public Lean repository, written with forward slashes, are kept** (`General/AtOnce.lean`, `FieldEquations/SameClock.lean`, `general-relativity/Proofs`): they are the public repository's, not local.
4. **Inside a quoted passage the name became "[the author]".** It occurs once in substance: `"[the author] said so"` (PHYSICS_RULES rule 7; PREMISE_RULE point 2), a phrase in quotes, not his words.

## 4. Small slips already in the sources (not changed here)

THEORY_STEP_BRIEFS names `plan_BUILD_PLAN_AND_MASTER.md` where THEORY_COMMON names `03_BUILD_PLAN_AND_MASTER.md`; PHYSICS_RULES opens "Rules 7 to 11" and carries rules 7 to 13; PROOF_GATE's logic lists point 9 before point 8.
