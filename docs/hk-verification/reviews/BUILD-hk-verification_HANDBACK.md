# BUILD-hk-verification · hand-back (build wave 8, Part X)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:45 PST, page final 15:11 PST, this file 15:15 PST (by `date`). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole; THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (rule 13: the page names Einstein's test of conservation as a premise, E1, and states no physics of its own); the article template, T7 and both standing additions read; the SPEC whole. The page `docs\hk-verification\hk-verification.html` is built from `parts\` by `tools\build.py` in the template's order (claim box; header; the block on established physics, E1 and E2; Sections 1 to 7; Appendices A to C; three pictures, none animated). It states no physics and proves nothing (G8: N = S = W = T = 0). Every number of Section 5.2 and Appendix C is read by `tools\data.py` from the files at build time; none is typed; a second build on unchanged files gives the same bytes (sha256 `28bfbd69…df1d5`). The four Lean integrity checks of 2.8 are stated with the author's word of 6 December (our own Lean only; after the documents being written are finished and uploaded) and none was run. No proof of any kind written (msg_1449). No sentence says the internal spaces are orthogonal or that they are not. `OPEN_PROOFS.json` (6 rows) and `OBJECT_PROPERTIES.json` (0 rows) written. No sub-agent; no file outside `docs\hk-verification\` changed (SPEC untouched); no `lake`, no push; git used read-only only (`git describe`, `git log`, `git show`, `git grep` on the local clones of lean-proofs, physics-proofs, the site and the index repository, to read tags, lines and archive words). NEXT: the wave pass; the program of 2.11 (card P-1, software); the independent review after the first pass.

Paths are under `TR\docs\hk-verification\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **Verification** (register.json, Part 0; its data in Part X).
- Subtitle: *How a Result Is Verified: Its Derivation Checked Once Independently, Its Statement Frozen Before Its Proof Is Written, Its Lean Built on Lean's Three Standard Axioms With No `sorry`, Replayed in Lean's Kernel and Reviewed Once Independently, Its Generality Audited; Where Each Document Goes Against Established Physics, and the Observation That Could Decide; How Far Each Step Has Come, Read From the Files.* Clause by clause: the chain by T2, T3, T5 and `lib-requirements` R9, R10, R22, R23, R24, `lib-lean` T.3; "where each document goes against" by R20 and each page's block (read by program, C.4); "how far each step has come, read from the files" by `tools\data.py` (totals of PROOFS.json, FROZEN.json, the open-proofs register, the pages, the workflows, the audit numbers).
- Two clauses of the SPEC's F.1 are written narrower, each because its carrier is narrower today (not physics; told here as rule 9 asks): (1) "How Each Result Is Verified **Before It Is Called Proved** (…)" became "How a Result Is Verified: …": `lib-functions` T.3's conditions for PROVED are build, kernel replay, the three axioms, no `sorry` and a review; they do not include the derivation check, the freeze or the gate, and Part I's results were proved before the freeze step existed, so "before it is called proved" would put conditions on the word that its holder does not. (2) "**Each Result's Place** in the Chain Read From the Files" became "How Far **Each Step** Has Come, Read From the Files": the table result by result needs the program a1 (card P-1), not written; the page carries the same files as totals.

## Each claim with its carriers

| Claim | Statement (short) | Carriers |
|---|---|---|
| Claim box | the chain; each step leaves a file; the blocks pointed to, none stated; how far each step has come, from the files | as the title |
| 2.1 | PROVED and PROVED, REVIEW PENDING only on `lib-functions`' conditions (named, not restated); publication after `lib-lean` T.3; the approved status line | `lib-functions` T.3; `lib-lean` T.3; msg_1135 |
| 2.2 | one independent check of the derivation, its points, its three verdicts, the objections attached, one round, weakening to the author | T2 (series T1); standing addition of 00:13; R15, R23 |
| 2.3 | the freeze; the fingerprint is the whole statement to the proof's `:=` (never a `let`/`have`/`letI`/`haveI` `:=`); the verify program's checks; the finding fixed on 6 December; two limits on file | T3; `tools\freeze_hash.py`, `verify_codex_lean.py` (docstrings, quoted); FREEZE-PREP-2 §8 items 1 to 3; CHECK-FREEZE-ROUND2; FREEZE-MERGE-2 §0, §1; `tools\freeze_hash_tests.py` re-run at this build (22 of 22, `CHECKS_freeze_hash_tests.txt`) |
| 2.4 | build, leanchecker, `#print axioms` (three only), forbidden words, byte-identical publication; workflows build and name no replay or axioms | R22; TEST_PLAN L1 to L3, L5; msg_1029 (1 Dec); msg_949 (the yes to leanchecker); the two workflow files (C.5); the lean-proofs README |
| 2.5 | one independent review of the Lean, its points | T5; R12, R13, R15; TEST_PLAN L4; `hk-testing` 2.6 |
| 2.6 | the gate G1 to G10; every Lean proof proves it is general; page audits; minimum-chain audit; the hold | R9, R10, R4; PROOFS.json `gate`/`gate_basis`; BUILD_COMMON_v2; the standing addition of 06:56 (msg_1441); msg_1449 |
| 2.7 | one physics proof per Lean proof of the smallest set, not load bearing, same path | R24; `lib-physics-proofs`; msg_1159 |
| 2.8 | the four checks, what each adds, none run, our own Lean only, after the documents are finished and uploaded; what is on file covers part of (1) only in a returned file's own text | msg_1437 (quoted); `lib-requirements` Q1 as answered (C19-4); `verify_codex_lean.py` (flags `implemented_by`, `unsafe`) |
| 2.9 | each document's block, five parts; this page lists every entry by program | R20; physics item 8; msg_1128; C.4 (74 first-pass pages, 349 entries; 11 relativity documents, 40 entries, at the last build) |
| 2.10 | how to test: cited | `hk-testing` 2.6, 2.8; the published AI reviews page |
| 2.11 | the table's specification; owed; Appendix C until then | SPEC 2.11, T.3, a1, a2 |
| 5.2 | what has run, by which check, and what has not, step by step | `tools\data.py` over PROOFS.json, FROZEN.json, OPEN_PROOFS_REGISTER.json, the pages, the workflows, `WAVE-PASS-6_work\audit_numbers.json`; PROGRESS.md (public, linked); TEST_PLAN D8, D9; B12 |
| E1 | Einstein's test passes for every metric of the class, so it verifies nothing about conservation; results are verified against A3.1 to A3.4 | `gr_test_passes_every_metric` (REV-7), `gr_test_passes_and_amount_not_conserved` (REV-8, every arrangement that does not change in time), `fixed_amount_conserved_iff_fdr_zero` (REV-11B); GR_PROMPT §1, §2, §4 |
| E2 | agreement is never a result | physics item 8; R20; msg_1128 |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at its carrier's present strength:

1. **The title**: the two narrowings above, each because the carrier is narrower (status words' conditions; a1 not written).
2. **a4 and K1 (the freeze finding)**: the SPEC (03:46) calls it "under review"; the page states it fixed, from the later carrier (FREEZE-MERGE-2, 03:50 to 04:04: `freeze_hash.py` hashes the whole statement; `sha256` kept as the v1 cut, `sha256_full` added), with the tool's tests re-run at this build (22 of 22). Six rows carry two different fingerprints today (the five MomCore rows, verified, and `c4_hypotheses_met_every_kappa`, placed; its placement recomputed both equal, LEAN-WRITER-2). Stronger, from a later carrier. K2 (the `def`-only comparison) and FREEZE-PREP-2's item 3 (section variables) stand, and the page says so.
3. **K3's numbers**: the SPEC's note (05:03) gives 75 rows; the files now hold 202 (44 placed, every `placed` entry naming a leanchecker run; 28 verified, none naming one; 2 proved; 128 frozen). Read by program; the reading itself is the SPEC's.
4. **E1 carries a third theorem**: the SPEC's block names two; the page adds `gr_test_passes_and_amount_not_conserved` (GR_PROMPT §2, proved, reviewed REV-8) with its condition (every arrangement that does not change in time), so that "verifies nothing about conservation" is shown on a class, not only argued from "passes for every metric". Stronger.
5. **E2's premise** is written as the practice of established physics (checking a new result by recovering the established theory where it is tested), labelled IMPORT, comparison side; the SPEC writes "agreement with general relativity verifies a result". Same premise, stated as its holders hold it (no straw figure).
6. **Objection 2's answer**: the SPEC's text says the four checks "are listed as not adopted"; after C19-4 the page says they run after the documents are finished and uploaded, and nothing only they would check is claimed.
7. **Form**: B12's default (a reference form) and the brief (the template's order) are both met: the template's order is kept, Section 3 holds each point's carrier and test (no mathematics: the page states none), Section 4 says no Lean is held and carries the one program card (P-1).
8. **Where the data stand**: Part X's exact pages are "to be decided" (register.json); the page puts the data in Appendix C, "the data for Part X", until they are decided.
9. **Words**: "sha256 stored" (K4) is written "sha256 on file" (the word list's "stored"); "reviewer", "agent", "Codex", "session", "release" do not appear in the page's own sentences (the model check's list); message numbers are not on the page.
10. **Counts that move**: the pages of wave 8 are being built beside this one; the build read 74 first-pass pages at 15:11 PST. A later build reads whatever is on disk then; nothing is typed.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 6 rows)

HKV01 to HKV04: the four integrity checks of 2.8 (state "to come", after the documents being written are finished and every document is uploaded; kind CHECK; our own Lean only; claim served: none, the page claims nothing only they would check); holder: this page states them, the controlling session runs them (HKV03 by each root's Lean writer). HKV05: the leanchecker replay of every FROZEN.json statement whose current file has none on file (28 verified and 2 proved today; the 128 frozen once proved), at placement after the hold; holder: the verify script (P5). HKV06: card P-1, `make_verification.py` with its tests (a1, a2); software; it also needs `lib-functions`' P-1 and `hk-gaps`' a1, neither written. No register row was found for any of the six (search of the register's statements for opaque, implemented_by, a second kernel, the verification table, "replay to read"); the register's own check rows (R355, R377, R392, R400 to R402, R432, R452, R465, R506, R508, R522, R791) are shown on the page (C.3), not copied into this file: the page waits on none of them.

## Every premise the page uses, labelled (the author's question of 6 December on the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| The files are what their state lines and entries say | not physics: EXPLANATION (a reading of files) | No: no object is involved |
| The chain's steps as their holders state them | not physics: EXPLANATION | No |
| The author's words (outline, status line, 100% approval, physics proofs, minimum chain, hold, the checks' timing, physics before editing) | HINT | No |
| A3.1 to A3.4, the definition every result is verified against | JUST IS candidates as the axioms page holds them (AXIOM) | The Collapse obeys them (registry 2.1); A3.4's "every change acts at once" bears on the Collapse; not used here beyond naming it |
| Einstein's test as a check of conservation (E1) | IMPORT (comparison side; under test, nothing rests on it) | No |
| Agreement as verification (E2) | IMPORT (comparison side; under test) | No |

Unreviewed laws and imports the page rests on: none. Law list: none.

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading)

The page holds no Lean (SPEC T.5; PROOFS.json ties none to this id: `file_level_ties_not_made_the_spec_holds_no_lean` names `hk-verification` at SPEC line 72). Verdicts: 0 (ON CHAIN 0, STEP 0, DUPLICATE 0, SPECIFIC 0, UNUSED 0). The three theorems cited in E1 are held by Part I and audited there.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **One missing step under many rows: the replay and the review of Lean already proved.** The register's 13 check rows (C.3), FROZEN.json's 28 verified and 2 proved rows (no leanchecker run named), and group W's 214 rows (proved in scratch; prover, placement, one review remain) all wait on the same steps: placement, `lake env leanchecker`, one review. One batch run of the verify script over every placed module after the hold, with one review queue, would settle every "replay to read" at once. Status: candidate (a method); the step's absence is DERIVED by reading the files. Rows: HKV05; R452, R791, group W.
2. **The public workflows build and name no replay and no printing of the axioms** (C.5). Adding `lake env leanchecker` and an axioms check per theorem to the two workflows would run TEST_PLAN L2 and L3 on every change to our own Lean (Lean's own kernel; not the second checker of 2.8 (2)). Under the author's timing of 6 December. Status: candidate. Rows: HKV05; HKV02 in part.
3. **27 rows carry different gate verdicts from different SPECs' gate tables** (C.1; e.g. `family_description_det`: SPECIFIC at `bsm-pattern` and `pattern-overview`, GENERAL at `cosmo-registered-edge` and `gr-doc11-beyond`). One verdict per declaration, by one reader in the minimum-chain audit, would settle them; until then the table shows each. Status: the disagreement DERIVED by reading PROOFS.json; its settling a candidate. Rows: none in the register (the minimum-chain audit).
4. **The SPEC's a4 and K1 are closed on file** (FREEZE-MERGE-2; the tests re-run here: 22 of 22). The SPEC still says "under review": a line for the next alignment pass. Status: DERIVED with carrier. Rows: none.
5. **Already on file, cited, not new:** central insight S1 (every proof in the general case; the page audits' totals, waves 3 to 6: 1871 verdicts, 727 on a chain, read from `audit_numbers.json` into C.6).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`: 0 rows. The page states no physics and needs no property of the Collapse, the Granularity or the Geometry; the file says why.

## Rebuilds (BUILD_COMMON_v2 item 4)

No earlier page of this id; no approved prose. The older forms (SPEC PORT): the test plan of 3 December (L1 to L5 cited by number; D1 to D9 kept for the relativity documents; today's carriers say more: per-row leanchecker in `placed` entries, the whole-statement fingerprint, the gate); section 6 of the published requirements page ("Until it reports, no new proof, physics proof or worked example is written": today the gate verdicts stand row by row, the pages audit their own Lean, the minimum-chain audit runs before any proof, and the author's hold until every wave is built governs; the published page stays until its next version); the organisation page's "How to check a claim yourself" (carried by `hk-setup` 2.8; cited); the lean-proofs README's "GitHub rebuilds a project from a clean machine on every change to it." (true as far as it goes: the workflows build; replay and axioms run apart). Nothing published changes here.

## The checks (outputs in `reviews\BUILD-hk-verification_work\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 9 public Lean links (3 lines, each declaring its name at `gr-site-v2.26.0`); 455 index-repository links to 83 files, all present; 64 ids unique, every required id present; E1, E2 with their five parts, part 1 IMPORT (E2's part 3 names no Lean, said so: the page's own mathematics is none); no worked example, no toy box; 0 message numbers; 0 local paths; the brief's and the model's words: 0 in our own sentences (left out and reported: code; the author's quoted words; the objectors' words; q.src; the files' words copied into Appendix C, `span.cp` and `ul.blocks`). Reported only: AGREE as a verdict word (14).
- `tools\check_quotes.py`: the author's quotations 12, all found in his archives; sources' quotations 16, all found (`freeze_hash.py`, `verify_codex_lean.py`, the three lean-proofs READMEs, the published requirements page, PROOFS.json, the open-proofs register) (`CHECKS_quotes.txt`).
- `project\tools\check_words.py` on the page and both JSON files: 0 in our own sentences (2 in Lean names, 1 inside the author's quoted words).
- `project\tools\check_numbers.py`: APPROX 0, VALUE 0, CHOICE 26, every hit read: 3 are ours, "between every two of the observers" / "every two observers O, O′" (the theorem's quantifier over all pairs, general; once inside a quotation of the README); 23 are the headings of other pages' blocks copied by program into C.4 (their comparison-side premises, e.g. "one metric"), not ours.
- `project\tools\check_local_links.py`: 471 local links, 68 web links, 0 problems.
- `project\tools\check_L.py`: no mention of L.
- `tools\build.py` run twice on unchanged files: the same sha256. `tools\freeze_hash_tests.py` (read only): 22 of 22 pass.
- Render: `tools\render.py`, headless Edge, 11 blocks in light and dark (22 shots, `renders\`). Looked at: the top (light), the block (dark), Pictures 1 (light), 2 (dark), 3 (dark), 3.3 (dark), Section 5 (light and dark), C.4 (light). Fixed after looking: Picture 1's box 8 text ran past its box (shortened); Section 5.1's Lean column was squeezed by the model's table widths (own widths given). Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here)

Card P-1, `make_verification.py`, with its tests (the SPEC's a1, a2): software, no physics; its inputs and test are on the card (Section 4). It waits in part on `lib-functions`' own program and `hk-gaps`' register. Claude then checks the block cells against the pages and every status word against `lib-functions`.

## For the author

This page says, without any physics of its own, how a result of the theory is checked: its derivation read by someone who did not write it, its statement fingerprinted before it is proved, its Lean built, replayed in Lean's kernel with only the three standard axioms and reviewed once, its generality tested, its physics proof beside it. It also lists, in each document's own words, every place a document goes against established physics, and it reads from the files how far each check has come. Two things stand out: the fingerprint that once missed part of five statements was fixed this morning, and its tests pass; and the replays and reviews still owed across many documents are one batch of the same steps, which your hold puts after the last group of pages. The four Lean integrity checks are written as you said: our own Lean only, after the documents are finished and uploaded; none has run. No new question for you.

## Tokens

As best I can tell: about 260 000 tokens read into context (the two briefs, THEORY_COMMON, GR_PROMPT, PROOF_GATE, the template, T7 and the additions whole; the SPEC whole; parts of `lib-requirements`, `lib-functions`, `lib-lean`, `hk-testing`, `hk-setup`, `hk-gaps` SPECs; the freeze hand-backs and tools' docstrings; the model page's hand-back, tools and head; central insights' supporting entries; the register and plan files by script; eight renders looked at) and about 75 000 written (fourteen parts, six programs, two JSON files, this report). No sub-agent.

## Files

- The page: `hk-verification.html` (from `parts\p00_head.html` to `p11_tail.html`, `fig_chain.html`, `fig_row.html`, `fig_differ.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `data.py` (new: the data of Appendix C), `check.py`, `check_quotes.py`, `render.py` (adapted from `particle-z`'s), `pagetext.py` (unchanged).
- `reviews\BUILD-hk-verification_work\`: `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_build.txt`, `DATA_summary.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_local_links.txt`, `CHECKS_L.md`, `CHECKS_freeze_hash_tests.txt`, `CHECKS_render.txt`, `renders\`.
