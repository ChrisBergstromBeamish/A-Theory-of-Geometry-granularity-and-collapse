# BUILD-lib-prompts: hand-back

**State:** DONE, Sunday 6 December 2026, 14:45 to 15:10 PST (by `date`). The first-pass page `docs\lib-prompts\lib-prompts.html` is built from `parts\` by `tools\build.py`; `OPEN_PROOFS.json` (no rows: the page waits on no proof) and `OBJECT_PROPERTIES.json` (no rows: the page needs no property of an object) are written. Checks: `check.py` PROBLEMS 0; `check_quotes.py` NOT FOUND 0 (34 quotations of the author, 14 of files, and the program output it quotes); `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0; `check_local_links.py` 0 problems; rendered in light and dark and looked at. Brief: `TR\specs\BUILD_WAVE_1_MESSAGE.md` whole with `TR\specs\BUILD_COMMON_v2.md`; THEORY_COMMON read. Nothing derived, no proof written, no Lean (the author's hold on proofs until every wave is built). No sub-agents. Nothing written outside `TR\docs\lib-prompts\` (a dry-run script lived in the session's scratch folder; it wrote nothing). Next: the wave pass; then P-R1 (a1) before any copy is published.

## The title, and why it is that strong

*The Prompts: The Instructions Given to the AI Assistants That Wrote, Checked and Reviewed the Documents*, with the subtitle *Cleaned of private detail, each with the physics instructions it was sent with*: the SPEC's working title (F.1), split into a title and a subtitle. It says what the document builds and no more. "Cleaned of private detail" is carried by `clean_prompts.py` as it stands (3.3); "each with the physics instructions it was sent with" is carried by `codex_dispatch.py` and the start-of-agent hand-over for what was sent (3.2), and its check on every published copy is owed (check (iii), P-R1). The state box says, at the top of the page, that the cleaned copies are not on the page yet and why. The title is the author's to change.

## Each claim with its carriers

| Point | Claim (exact form on the page) | Carriers |
|---|---|---|
| 3.1 | The published set is the ten standing files, the six step templates and each debate's messages (with its debate); table of 17 files with place, what it is, last change, and how the copy of 4 December stands | SPEC T.1 (B12's default, "the standing instructions and templates only", quoted and checked at `TR\plan\04_QUESTIONS...md`); dates read at the files on 6 December; the last column by an in-memory run of `clean_prompts.py`'s own functions on today's sources, diffed line by line against the copies (nothing written) |
| 3.2 | The common block: (i) the standing copy of `PHYSICS_RULES.md` holds items 7 to 14 whole; (ii) each published template and debate message carries the block it was sent with; (iii) the program fails one that does not (owed). The Codex message's order; the Claude agent's start and read-first list; items 7 to 14 each with its heading and the author's words; the standing notes; the author's texts (Iron Man protocol, G.1, G.2, the final review, the division) | `TR\tools\codex_dispatch.py` (read whole); `STANDING\PHYSICS_RULES.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `PHYSICS_CODEX_WRITING_GUARDRAILS.md`, `PHYSICS_FINAL_REVIEW_PROMPT.md`, `CODEX_CLAUDE_DIVISION.md`, `PHYSICS_FRAMING.md`, `GR_PROMPT.md`; `TR\specs\THEORY_COMMON.md` section 1; every quotation checked against the archives |
| 3.3 | The cleaning: its replacements and nothing else; its stops; the floor (`codex_dispatch.BAD`); where the two programs differ | `TR\tools\clean_prompts.py` (docstring, scrub, checks; `--check` run: "check: 14 files, clean."); `codex_dispatch.py`; SPEC T.2 |
| 3.4 | A debate is its rounds in order (message as sent, reply unedited, what changed), published together; Document 1's round 1 written, not run | the public AI reviews page ("Not yet run.", checked against the GR copy, the same bytes as the public clone); `GR\AI-reviews\document-1\` and its readme; SPEC T.1, d1 |
| claim box | `c(s) = clean(s)`, the replacements, checks (i) to (iv), with (i) and (ii) carried today and (iii), (iv) owed | as 3.2 and 3.3 |

## Where the page says less than its carrier

None. One place where the page publishes less than the SPEC's F.2 describes: the cleaned copies themselves are not on the page. That is the SPEC's own condition (KR1: "Nothing from the candidate is published until a1 rebuilds it"), not a weakening; the page says so in its state box, its claim box and Section 5.

## The owed items, each with its holder (SPEC list (a); in `OPEN_PROOFS.json` under `owed_not_proofs`, not as proofs)

- a1 P-R1 (card 4.2) and the rebuilt set: Codex writes the program (software); Claude checks every output. Before it runs: the 17 capitalised words and the 8 fallback removals below are read.
- a2 the reading notes again on the rebuilt set: Claude.
- a3 the index in the reference form (3.1's table is its first form): Claude the opening, Codex the table.
- a4 the block at the head of each published template: the rebuild, checked by Claude.
- a5 the slips in the sources (THEORY_STEP_BRIEFS's `plan_BUILD_PLAN_AND_MASTER.md`; PROOF_GATE's point order): each source's owner. Confirmed still present today.
- a6 rebuild on every later change of a source: the project manager, at each publication.
- Lists (b): 0 new (B12, B16 with the author, cited); (c): 0; (d): d1 (debates wait until a document is ready), d2 (the first paper).

## Findings for the project manager (beyond the SPEC's KR1 to KR4)

- **KR5. The copy of `PHYSICS_RULES.md` also carries item 8 in its earlier wording** (heading and two bullets, and "disagree" where the source now says "differ"); the source carries the wording the author approved on 4 December ("yes, that's much better."). 13 lines differ in all.
- **KR6. A rebuild today would stop** on 17 capitalised words not yet read and listed: Avoid, Compute, Confirmed, Coxex (the author's spelling), Drafted, Explanations, Freezing, Intermediate, Laptop (working detail: "the 2026 Laptop"), Nov, Ready, Spine, Ultra, Verifying, two misspellings of scientists' names inside the author's quoted words, and one scientist's name that is neither in the program's list of scientists nor in its named terms (a decision for P-R1: a named term, or a listed word). And 8 sentences where a message number was taken out by the fallback (1 in THEORY_STEP_BRIEFS, 7 in SERIES_COMMON) are to be read. Otherwise the run on today's 17 sources is clean: no private hit by either program's pattern, every quoted passage and date intact, and the rebuilt `PHYSICS_RULES.md` holds items 7 to 14 and "We extend established physics" (T.5's first test line).
- **KR7. `THEORY_STEP_BRIEFS.md` changed again on 6 December, 06:56** (the minimum-chain standing addition), after the SPEC was written; its copy is 40 lines behind, `THEORY_COMMON.md`'s 9.
- **KR8. The round-1 message.** The copy set holds `PROMPT_ROUND_1.md` (the request alone, without the Lean statements of its section 6 and without section 7) and its index calls it "the published review prompt", while the round is not run and the request is not published. T.3 says a prompt is published in the form it was sent: that is `ROUND_1_MESSAGE.md` (sections 1 to 7; section 7 is the Iron Man protocol, "sent with every prompt of this project"). That message does not carry items 8 to 11 of the physics instructions, which name every AI reviewer (item 8: the same job in its brief; item 9: the list of unfounded objections; items 10 and 11). It is unsent and its folder's readme says it is rebuilt before it is sent; before round 1, either the block goes in or the reason a debate reviewer stands outside "every AI reviewer" is written down. Not a question for the author now.
- **KR9. The library folder is not published.** `project\tools\stage_index_docs.py` stages `TR\docs\**`, `freeze_cores` and four plan files; `TR\library\prompts_candidate\` is not among them. When a1 runs, the rebuilt set has to go where the stage tool reaches (for example under `docs\lib-prompts\`), or the stage tool gains the folder after its own scan; otherwise the page has nothing to link.
- **KR10. Form (B12's open part).** The page takes the brief's seven-section order, with the reference form's index as the table of 3.1, so either reading can be seen. If the author picks the reference form, the page reduces to that table and an opening (a3).
- **KR11. Words.** The sibling pages' `check.py` fails "Codex, agent, reviewer, session" in our own sentences; on this page they are the subject (the AI assistants and their prompts), so this page's `check.py` reports them (59) and does not fail them. Product names kept: Codex, Claude (B16's default; the reading notes' 3.2).

## The short audit of the page's own Lean

None: the page cites no Lean statement and holds none (SPEC: N = 0, S = 0, W = 0, T = 0). ON CHAIN 0, STEP 0, DUPLICATE 0, SPECIFIC 0, UNUSED 0.

## Every premise the page uses (BUILD_WAVE_1, the open-proofs list)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| The standing files and templates say what 3.1 and 3.2 say, at the dates given | OBSERVATION (read at the file, checked by program; not a measurement) | No: a statement about text; no object of the theory enters |
| `clean_prompts.py` does what 3.3 says | OBSERVATION (code read, `--check` run, functions run in memory) | No |
| `codex_dispatch.py` puts the block together in 3.2's order and stops on BAD | OBSERVATION (read whole) | No |
| A Claude agent receives items 7 to 14 at its start | OBSERVATION (received at the start of this build) | No |
| Which prompts are published, in which form | IMPORT (the plan's default of B12, with the author; not physics) | No |
| Product names kept | IMPORT (B16's default and the reading notes, with the author; not physics) | No |
| The author's quoted words | HINT on the page's labels (each checked word for word) | No |

Law list: none. Unreviewed laws and imports of physics: none. The page states no physics, so nothing here bears on general relativity's premises; item 8's block on the page says so and names the instructions the page publishes.

## Candidate insights

0. The page holds no physics; no step is missing in more than one place; no premise comes from an object; no result on file closes an owed item (the owed items are software and reading). Central insights v0.5 read by heading: none is used by this page.

## Object properties

0 rows (`OBJECT_PROPERTIES.json`): the page needs nothing of the Collapse, Granularity or the Geometry.

## Rebuilds (BUILD_COMMON_v2, addition 4)

No earlier page was published (the index line: "To be written"). The earlier form is the unpublished copy set of 4 December; where it says more or less than today's files: KR1 and KR5 (`PHYSICS_RULES.md`), KR7 (two templates behind), the five files not among its sources (SPEC T.4), and KR8 (the round-1 request named "published" and copied without sections 6 and 7). Nothing published changes here.

## The checks (outputs in this folder)

- `CHECKS_check.txt`: PROBLEMS 0 (no placeholder; 46 ids unique, 81 in-page links, required ids present; 3 local links; 3 web links to 2 public pages whose files are in the local clone; 0 message numbers; 0 private-detail hits by the publication scan's patterns and by `codex_dispatch.BAD` with link addresses left out; 0 persons' names of the 105 checked; 0 listed words in our own sentences).
- `CHECKS_quotes.txt`: 34 quotations of the author, all found in his archives; 14 quotations of files, all on the page and in their files; `clean_prompts.py --check` run, its line on the page.
- `CHECKS_words.txt` (project): 0 in our own sentences; 5 inside the author's quoted words.
- `CHECKS_numbers.txt` (project): APPROX 0, CHOICE 0, VALUE 0. Three hits of the first run ("five kinds of place" twice; "k = 1, 2, …") were reworded. The 361 numerals were read by a scratch listing: section numbers, dates, item numbers, file sizes in lines and file numbers in folders; none picks a case.
- `CHECKS_links.txt` (project): 84 local links, 3 web links, 0 problems.
- `CHECKS_render.txt`: 15 blocks in light and dark with headless Edge (`renders\`). Looked at: the top, both figures, 3.1, 3.2, Section 4, Section 5, Section 7, in one theme or both; fixed after looking: the contents' double numbering, the struck-out placeholders of P2 (not coloured in either theme), the file table's column widths, the gaps' double numbering.
- Private-detail scan of every file this build wrote in the folder (the publication tool's patterns): 0 hits; `SPEC.md` (not written here) holds local paths and message numbers, which the stage tool scrubs.

## For the author

This page is the library's list of the instructions every AI assistant was given, with the physics instructions (items 7 to 14), the Iron Man protocol and G.1 and G.2 quoted in your words and dated. It does not yet carry the cleaned copies themselves: the copies made on 4 December lack item 14, carry item 8 in its earlier wording, and miss five files, so they are rebuilt first (a1, software). No new question: B12 and B16 are with you, and the page applies their defaults.

## Reading and cost

Read: the brief and its additions; THEORY_STEP_BRIEFS (T7 and the standing additions), THEORY_COMMON, SERIES_WAVE_1 (the standing additions), the article template, BUILD-DOC11; the SPEC whole; FULL_SEQUENCE_PLAN; the copy set's INDEX and READING_NOTES; `clean_prompts.py` (docstring, sources, checks, main) and `codex_dispatch.py` whole; the standing files by heading and the passages quoted; the AI reviews page and the round-1 folder; B12 and B16; the sibling page's tools; the insights v0.5 by heading. Tokens: about 160,000 (my estimate, including the screenshots; no counter is visible to me).
