# SPEC · `lib-prompts` · The prompts

**State:** DONE, Sunday 6 December 2026, written 00:15 to 00:17 PST (by `date`; reading from Saturday 5 December, 23:57 PST); `check_words.py`: 1 hit, inside a catalog search string printed as it was run (For the author, third search); `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read. Template T0 with its PORT part (the older form: the cleaned candidate of 4 December, `library\prompts_candidate\`); a library entry in the reference form (B12's default). It proves nothing (N = 0, S = 0, W = 0, T = 0) and holds no Lean. Lists: (a) 6; (b) 0 new (B12 and B16 with the author, cited); (c) 0; (d) 2. Four findings for the controlling session (KR1 to KR4), the first that the candidate does not carry item 14 of `PHYSICS_RULES.md`. No other file changed; nothing built; `clean_prompts.py --check` run once (writes nothing): "14 files, clean".

**Sources:** the wave file's COMMON and its sections 21:12, 21:21, 21:24, 21:38; THEORY_COMMON; T0; `plan\DOCUMENTS.json` (this id: its six feeds), `02_MAP.md` (lines 123, 254, 376), `LISTS.md` (this id), `BUILD_ORDER.md` (row 90, line 904), `02a` question 33, `04` B12 and B16, QVET_1 (HT-1 to HT-4, decision 3); `tools\clean_prompts.py` (its docstring, SOURCES, checks) and `tools\codex_dispatch.py` whole; `library\prompts_candidate\INDEX.md`, `READING_NOTES.md`, the candidate's `PHYSICS_RULES.md`; the standing files in `RULES\` (their dates; `PHYSICS_RULES.md` and `PHYSICS_CODEX_WRITING_GUARDRAILS.md` read); the author's msg_250, msg_767, msg_1125, msg_1128, msg_1143, msg_1152, msg_1161, msg_1327 at their files.

---

## Part F · functional (not load bearing)

**F.1 Working title:** *The Prompts: The Instructions Given to the AI Assistants That Wrote, Checked and Reviewed the Documents, Cleaned of Private Detail, Each With the Physics Instructions It Was Sent With.*

**F.2 What the document builds.** The published set of prompts: the standing instructions and the step templates, each cleaned by program of every name, address and local path, the author's quoted words and their dates kept word for word. Each prompt carries items 7 to 14 of `PHYSICS_RULES.md` as the author gave them, because that is how every prompt was sent. The list of what is not published, and why.

**F.3 Header.** *Requires:* the standing files and the templates (T.1); `tools\clean_prompts.py`; `tools\codex_dispatch.py` (its common block and its private patterns). *Already proved (called):* none. *Proves here:* none. *Exports:* the cleaned set and its index; the published debates' prompts, linked where they stand.

**F.4 The points** (prose; T.k carries 2.k).
- 2.1 The author (4 December 2026): "We can also include prompts." A reader sees exactly what each AI assistant was told.
- 2.2 Every prompt carries the physics instructions. The author (19 November 2026), on whether the instructions reach the agents: "I think we have to make sure that the default is that they also get the info." The author (3 December 2026): "Let's use the iron man protocal in all prompts." The author (28 November 2026), on G.1 and G.2: "Add these lines to every prompt we give to Codex when it writes content."
- 2.3 Cleaned, never edited: names, addresses, local paths, account links and message numbers go; everything else, the author's words above all, stays as sent.
- 2.4 The prompts of each published debate with an AI reviewer stand with its replies. The author (3 December 2026): "I think we could include a list of the prompts used to review it with Codex, and Codex's reply. It should be very easy for a human to see the debate we had with Codex and how we won."

**F.5 Pictures** (no claim; light and dark). P1 one prompt as sent: the task on top, the common block below it (items 7 to 14 and the files they point to, the Iron Man protocol, G.1 and G.2 for a Codex writer). P2 the cleaning: a source on the left, the cleaned copy on the right, each replacement marked, the checks that stop it.

**F.6 Form.** The reference form (B12's default): an index of the cleaned files, one line each on what it is; the files themselves.

## Part T · technical (load bearing for the build)

**T.1 What is published** (B12's default, "the standing instructions and templates only"; each cleaned, T.2).

| Group | Files | Note |
|---|---|---|
| Standing | `PHYSICS_RULES.md` (items 7 to 14 and its standing notes), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_FRAMING.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `PHYSICS_CODEX_WRITING_GUARDRAILS.md`, `PHYSICS_FINAL_REVIEW_PROMPT.md`, `PHYSICS_KNOWN_FALSE.md`, `CODEX_CLAUDE_DIVISION.md` | DOCUMENTS lists eight; `PHYSICS_FRAMING.md` is the file item 14 points to, and section 1 of the division goes into every Codex message (`codex_dispatch.py`), so both are part of what was sent |
| Step templates | `THEORY_STEP_BRIEFS.md`, `THEORY_COMMON.md`, `SERIES_STAGE_BRIEFS_2026-12-04.md`, `COMMON_RULES.md`, `SERIES_COMMON_2026-12-04.md`, `TONE_2026-12-04.md` | the briefs of every step are made from these |
| Published debates | the review prompts and the replies of each debate with an AI reviewer (`AI-reviews\`, round 1 of Document 1 written) | published with their debate (2.4); a round is run only when a document is ready (d1) |

**Not published** (B12's open part; its default): the individual briefs (169 files in `GR-Dec 3\specs\`, 38 in `specs\`, 30 assembled Codex messages in `codex\`, 14 in `WF\dispatch\`), the run builders (`PS1\wp48_docs_as_code\build_*.py`), the plans and audit sequences (UNI-01, QS-01, `SEQ_AUDIT_*`). They carry agent ids, paths and working detail; each is one instance of a template above. The audit prompt already public in section 20 of the second paper stays where it is; the library may link it as published, never as a source (THEORY_COMMON, "Not sources").

**T.2 The cleaning.** By program, `tools\clean_prompts.py` (modelled on the wp48 builders that "scrub the author's name, addresses and local paths and assert it"): the author's name becomes "the author" ("[the author]" inside a quotation); message numbers are dropped; every local path becomes the file's name; a link into the author's account becomes the repository's name; an address is removed. It writes nothing and stops if any output still holds a person's name (other than names inside the listed named terms), an address, a drive-letter path, a user folder name, a message number or an agent id, or if any quoted passage or written date did not come through word for word. Its private patterns include every class of `tools\codex_dispatch.py`'s `BAD` (the name, the account, the user folder, another project's name, a drive path, an address); `BAD` is run over every output as the floor, so a published prompt is at least as clean as a message sent to Codex. Where the two programs differ: `codex_dispatch.py` keeps message numbers, `clean_prompts.py` drops them; the published set drops them.

**T.3 Items 7 to 14 in every prompt, as the author gave them.** A prompt is published in the form it was sent: its task, then the common block word for word, cleaned. For a Codex message that block is `codex_dispatch.py`'s: the Iron Man protocol, G.1 and G.2, `PHYSICS_RULES.md`, `PREMISE_RULE.md`, `PROOF_GATE.md`, `PHYSICS_FRAMING.md`, section 1 of the division. For a Claude agent it is the hand-over every helper gets at its start (items 7 to 14 and the standing notes) and the read-first list of `THEORY_COMMON.md`. So: (i) the standing copy of `PHYSICS_RULES.md` holds items 7 to 14 whole, with its standing notes; (ii) every published step template and every published debate prompt carries the block it was sent with, in full; (iii) the cleaning program fails a prompt that does not. Items 7 to 11 already say who must get them: item 7, every brief; item 8, every AI reviewer, in its brief; item 9, every Codex brief and Codex's global instruction file; items 10 and 11, every Codex brief and every AI reviewer.

**T.4 The candidate of 4 December** (`library\prompts_candidate\`, 12 copies, `INDEX.md`, `READING_NOTES.md`; built 12:06). Its checks pass (6 December). It is behind its sources: its `PHYSICS_RULES.md` names the range 7 to 11 in its opening line and holds items 7 to 13, while the source has carried item 14 since 4 December, 18:41 (KR1); `PHYSICS_FRAMING.md` (18:42), `PHYSICS_CODEX_WRITING_GUARDRAILS.md`, `CODEX_CLAUDE_DIVISION.md`, `SERIES_COMMON_2026-12-04.md` and `TONE_2026-12-04.md` are not among its sources; `THEORY_COMMON.md` and `THEORY_STEP_BRIEFS.md` changed on 5 December, 05:08 and 05:09. Its reading notes list what a program cannot judge (sentences that read wrongly once a path is gone, nine; working detail that may not belong in public, six; four choices for the author to confirm; source slips): they go with B12 (KR3).

**T.5 Card P-R1: `tools\clean_prompts.py`, widened** (software; judges no physics). *In:* T.1's files. *Out:* the cleaned set and `INDEX.md` in `library\prompts_candidate\`. *Change:* add the five sources of T.4 to SOURCES; add check (iii) of T.3 (each output holds items 7 to 14, or the block it was sent with); run `codex_dispatch.py`'s `BAD` over every output. *Test:* the rebuilt `PHYSICS_RULES.md` holds item 14 and the words "We extend established physics"; every check passes; a planted name, path, address or message number in a scratch copy of a source stops the run with nothing written; a second run is byte-equal.

## The four lists

**(a) Solvable now (6).**
- a1 P-R1 (T.5) and the rebuilt set (Codex: software; Claude checks every output against its source).
- a2 The reading notes again on the rebuilt set (Claude).
- a3 The index page in the reference form: each file, what it is, from which source and date; the published debates linked (Claude writes the opening; Codex the table).
- a4 The block of T.3 (ii) at the head of each published step template, cleaned, word for word.
- a5 The slips the notes list in the sources (`THEORY_STEP_BRIEFS.md` names `plan_BUILD_PLAN_AND_MASTER.md` where `THEORY_COMMON.md` names `03_BUILD_PLAN_AND_MASTER.md`; `PROOF_GATE.md` lists point 9 before point 8), listed for each source's owner; a copy never differs from its source except by the cleaning.
- a6 Each later change of a standing file or template rebuilds the set before the next release (the program's run reads the sources' dates).

**(b) Not solvable without a hint (0 new).** With the author, cited, not asked again: **B12** = 02a 33 = C5 (which prompts are published and in what form; "Defaults: a reference form; … the standing instructions and templates only"): T.1 applies the default; the individual briefs wait on its answer. **B16** (whether "How to test" names the AI products in each role; default: Codex named where the published debate is shown, no product for the other roles): the prompts themselves keep the products' names as sent (they are not persons; the notes' item 3.2).

**(c) Lean to write (0).** None.

**(d) Set aside by his word (2).**
- d1 Review rounds before a document is ready: the author (3 December 2026): "We'll do all the physics before we ask for the Codex reviews. We'll only do the codex reviews where we're ready to have people review it." A debate's prompts are published with that debate, once run.
- d2 The first paper: the author (25 November 2026): "Ignore paper number 1. Please make a note somewhere so we stop referring to it. Paper #1 has errors." Its prompts and its audit prompts are not published here; the standing note stays in `PHYSICS_RULES.md` as sent.

## What exists and what must change (PORT)

- **Exists:** the candidate (T.4) and its program; the published debate of Document 1 (`AI-reviews\`); the index line ("The instructions given to the AI assistants that wrote, checked and reviewed the documents. *To be written.*").
- **Carried unchanged:** every prompt's text except the cleaning (T.2); the author's words and dates, checked by the program.
- **Rebuilt:** the set, from today's sources (KR1).
- **Retired:** none.
- **The Lean against the gate:** not applicable.

## Exactly where this goes against established physics

This document states no physics. What it publishes includes item 14 ("We extend established physics": the bridge first, then the extension, `PHYSICS_FRAMING.md`) and the instructions that keep the burden on general relativity's premises: item 8 ("find exactly where the premises of general relativity stop holding"), item 9 (no watering down), G.1 and G.2 ("DO NOT SUBTLY RECONCILE WITH GENERAL RELATIVITY"; "DO NOT SUBTLY DISPROVE OR EDITORIALIZE AGAINST THE PHYSICS"). The cleaning touches no word of them: the program checks every quoted passage through word for word, and the copies differ from their sources only by the replacements of T.2. *The observation that could decide:* none here; each document names its own. **Premises:** the files. **Law list:** none. **Unreviewed laws and imports this document rests on:** none.

## Secondary documents

S1 `library\prompts_candidate\INDEX.md` (made by the program). S2 `READING_NOTES.md` (what a program cannot judge), rewritten on the rebuilt set.

## For Codex

P-R1 (T.5) and the table of a3: software, no physics stated or judged; test on scratch copies only. Not Codex's: the reading notes, the opening of the page, every check of the output.

## For the controlling session

- **KR1** The candidate's `PHYSICS_RULES.md` holds items 7 to 13 (its opening line names 7 to 11); the source holds 7 to 14 since 4 December, 18:41. Nothing from the candidate is published until a1 rebuilds it.
- **KR2** `clean_prompts.py` and `codex_dispatch.py` clean the same private classes in two ways (message numbers kept by one; account links worded differently). T.2 takes `clean_prompts.py`'s for publication with `BAD` as the floor; one shared module for both would keep them from drifting apart.
- **KR3** The reading notes' sections 2 and 3 (working detail; four choices "for the author to confirm") belong with B12 when it is next restated; nothing is asked here.
- **KR4** DOCUMENTS.json's "131 per-agent briefs" reads today 169 files in `GR-Dec 3\specs\`, 38 in `specs\`, 30 in `codex\`, 14 in `WF\dispatch\`.

## For the author

**No new question.** B12 and B16 are with you, each in full in `plan\04_QUESTIONS_FOR_CHRIS.md`; T.1 applies B12's default and changes nothing published. Searched: `prompt` in `GR-Dec 3\chris_words\` (274 files): msg_1125 (the Iron Man protocol in all prompts), msg_1143 (the debate's prompts and Codex's replies), msg_1148/1149, msg_1152 (his quotation of the main page's note: "every prompt we sent, every reply it gave, and what we changed after each"), msg_1254/1255 (the GR prompt), msg_1327 ("We can also include prompts."), msg_1346, msg_1360, msg_1390, msg_1410 to 1412; `B12|housekeeping|reference form|publish (the )?prompts|individual briefs`: none answers which prompts are published. In the older archive, `publish.{0,40}prompt|include.{0,20}prompts|prompts.{0,30}(public|github|readers)`: msg_04, msg_642, msg_763; and msg_250 (the instructions reach every agent). QVET_1 HT-1 to HT-3: "ALREADY ASKED" (B12). Catalog: searched "publish the prompts given to the AI assistants, cleaned of the author's name and local paths"; nearest: MSG:1143, MSG:762, DRAFT:hk-setup. Searched "which prompts are published: standing instructions, step templates or individual briefs"; nearest: Q04:B12, MSG:762, MSG:1109. Searched "every prompt carries the physics rules and the iron man protocol"; nearest: MSG:767, MSG:818, MSG:793.

**Weaker or narrower than a source:** none.
