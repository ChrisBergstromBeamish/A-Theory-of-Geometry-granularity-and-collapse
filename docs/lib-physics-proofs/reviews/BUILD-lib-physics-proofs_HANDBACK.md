# BUILD-lib-physics-proofs · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, 14:45 to 15:12 PST (by `date`). The page `TR\docs\lib-physics-proofs\lib-physics-proofs.html` is built from `parts\` by `tools\build.py`, its numbers read by `tools\read_index.py` from both public repositories at the tag `gr-site-v2.26.0` (and `particle-reconstruction-lean-proofs` at `v1.2.0`). Written also: `OPEN_PROOFS.json` (12 rows), `OBJECT_PROPERTIES.json` (0 rows), `reviews\BUILD-lib-physics-proofs_INDEX_READING.json`. Checks: `check.py` PROBLEMS 0; `check_quotes.py` NOT FOUND 0 (10 quotations of the author, 21 of files); `check_words.py` 0 in our own sentences on the page; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0; `check_local_links.py` 0 problems. Rendered in light and dark with headless Edge and looked at. THEORY_COMMON read; GR_PROMPT.md read (section 5, the Lean proofs; the page states no result of general relativity). Nothing derived, no proof of any kind written (the author's hold, msg_1449); no Lean, no `lake`, no push; no file outside `docs\lib-physics-proofs\` changed; no sub-agent. Next: the wave pass merges `OPEN_PROOFS.json`; the project manager publishes.

## The title, and why it is that strong

Index title (the author's): **The physics proofs.** Working title: *The Physics Proofs: Beside Each Lean Proof of the Smallest Set, at the Lean File's Own Path, the Same Derivation Written in Physics, Bare Bones and Not Load Bearing.*

- "of the Smallest Set" is new against the SPEC's F.1 (*Beside Each Lean Proof, …*). Reason: the carrier is R24 of `lib-requirements` with the proof gate's point 7 and G9 ("A physics proof is written only for a proof in the minimum set"), the author's later words of 3 December leading over his earlier "Each lean proof" (msg_1159). The SPEC's wording would read as a statement that every Lean file has a page; 56 of 104 have none. This is the one place the page is narrower than a source (see below); it is at its carrier's strength.
- "at the Lean File's Own Path": read file by file (48 of 48 pages sit at the path of an existing Lean file).
- "the Same Derivation", "Not Load Bearing": the repositories' own words (CITATION.cff, README), and the author's (msg_1159).

## Claims, each with its carriers

| Claim | Carriers |
|---|---|
| C1 the path: page = `physics-proofs/P/p.md` for `lean-proofs/P/p.lean`; one section per named result, linked to its line at the tag; a lemma is a step | msg_1159 (HINT); README of `physics-proofs` ("A Lean file and its physics proofs have the same path. Only the repository and the ending differ"); R24; PROOF_GATE point 7 |
| C2 the state: GENERAL, INSTANCE, MOVED in the folder's README table; a file with no page is owed unless G9 takes it out | the folder README at the tag; R24/G9; read by `read_index.py` |
| C3 the strength: never weaker or stronger than the Lean; every hypothesis a line of "given"; the Lean leads | R15, R16 (`lib-requirements`), as the SPEC's T.2 cites them; the README's sentence (2.4); msg_1159 |
| C4 today: 104 Lean files (+2 root import files), 48 pages (28 GENERAL, 7 INSTANCE, 13 MOVED), 56 without a page (30 `Gemini/`, 26 `Proofs/`), 95 "Lean proof to come" links in 16 pages to 6 files that exist; ROOT-L 149 public files at v1.2.0, no page | `read_index.py` at `gr-site-v2.26.0` (lean-proofs a58d2f8, physics-proofs d2a2ff8) and v1.2.0 (0de9212); reproduces the SPEC's T.1 exactly; a second run is byte-equal (sha256 e19581e4…) |
| 2.1 to 2.5 (prose) | msg_1159, msg_1167, msg_1198 (each quoted word for word, checked against the archive); the README (2.4, a file quotation) |
| 3.1 to 3.5 (each point's statement) | as above; 3.2 also msg_1438 (the index repository public in progress) |

## Every place where the page says less than a source (rule 9)

1. **The working title** adds "of the Smallest Set" to the SPEC's F.1. Reason above (R24, G9, the author's later words). Not weaker than any carrier: the carriers say exactly this.
2. **2.1**: after the author's "Each lean proof should have a corresponding derivation", the page says "each Lean proof" is read, since the proof gate of the same day, as each Lean proof of the smallest set. His words stand quoted in full; the reading is his later words (PROOF_GATE point 7, msg_1184/1198 via G9), not a change of his sentence.
3. **3.2 / 7.1 item 6** say "not published *beside the Lean*" where the SPEC's T.3 item 6 says "Not published: the working reports and derivation files … (`docs\*\derive\`, `reviews\`)". Reason: since msg_1438 the index repository, working copies included, is public in progress; msg_1167's decision concerns the Lean repositories. Finding KP8.

No result is weakened: the page states no physics.

## Owed items, each with its holder (none written now: the hold)

- a1 the 95 "Lean proof to come" links read link by link against their 6 files (holder: this entry, Claude: general relativity).
- a2 pages for the 26 `Proofs/` files without one, gate verdict first (this entry; OPEN rows LPP08, LPP09).
- a3 the 30 `Gemini/` files, after `lib-lean` a9 and B10 (LPP10).
- a4 named results with no section: the six of LISTS.md (LPP01 to LPP06) plus `clock_one_iff_fdr_integral_to_infinity_zero` (LPP07), found by this build; the six are a lower bound (KP4).
- a5 ROOT-L pages after each holder's T5 (LPP11; register PHYS-DERIV).
- a6 one T6 per document of the theory build (LPP12; register PHYS-DERIV).
- a7 card P-P1 (software; For Codex below).
- a8 the README sentence widened and a readme per new folder (this entry, at that release).

## Lean audit (BUILD_COMMON_v2, addition 1)

This entry holds no Lean (SPEC: "holds no Lean"): **0 statements audited** (ON CHAIN 0, STEP 0, DUPLICATE 0, SPECIFIC 0, UNUSED 0). For the batch's minimum-chain audit, a reading (not a verdict; their holders are other documents) of the six statements of a4 that the page cites:

| Statement | Reading |
|---|---|
| `covDiv_zero` | called by `kappa_zero_refutes_class` and `_lorentzian` (GENERAL, `General/DoesNotImply.lean` 864, 879) and by moved results; cited by Document 1; stands as step 2 of the section `kappa_zero_refutes_class`: STEP by R24, a section of its own only by P-P1's docstring reading (KP4) |
| `lower_zero` | the same; step 4 of that section: STEP by R24 |
| `einstein_zero_of_ricci_zero` | one use, inside `gr_conservation_passes_for_every_power` (a MOVED page's result); no document cites it: STEP of a moved result, candidate NOT NEEDED as a section |
| `grSource_zero_of_ricci_zero` | the same (line 445) |
| `one_scale_loophole` | no caller, no page step, no citation found (published site, index docs): UNUSED by reading |
| `static_constant_missing_share` | the same; and its gate is read two ways: `LEAN_GENERALITY_VERDICTS.md` first verdict NOT GENERAL, its moved page's row "General (algebra at any place where f ≠ 0)" (PROOFS.json's gate). Both cited, neither chosen (KP9) |

## Candidate insights

1. **The owed physics proofs of every document are one owed item at the Lean file's path, and they shrink to the smallest set after the batch.** By T.3 item 1 a page waits on its Lean's T5 and corrections, and by G9/R24 only the smallest set gets one; with insight 28 (the quark pages' duplicate and specific statements are instances of about seventeen general ones) and S1, the pages owed under PHYS-DERIV fall with the minimum-chain audit, and none can start before the batch. Status: DERIVED by reading (T.3; R24; G9; insight 28). Rows: LPP11, LPP12; register PHYS-DERIV, PHYS-PAGES, GC-REVIEW, GRAIN-*, PLACED-*, and the "one physics derivation" clause of every group-W row.
2. **One reading of "named result" settles three lists at once**: P-P1's owed list, PROOFS.json's `physics_derivation` marks (2,113 ROOT-G and 2,259 ROOT-L "absent", helpers and goals among them), and LISTS.md's owed lines. Read by R24 (a lemma is a step), `covDiv_zero` and `lower_zero` are already carried as steps; by the docstring reading they are owed. Status: candidate (KP4). Rows: LPP01, LPP02, LPP07.
3. **A page's own row on a MOVED page is not a section.** The six of a4 lost their sections when their pages moved (GR `reviews\PP-MOVE_HANDBACK.md` item 3: "Their physics proofs left with the page. Restore them on a staying page if wanted."); four of them have no caller outside moved results, so the minimum-chain audit may close them as NOT NEEDED rather than restore them. Status: candidate (by reading). Rows: LPP03 to LPP06.

No premise of this page comes from one object: it states no physics. The last wave's candidate insights: my message named no hand-back, so none was read.

## Every premise the page uses (BUILD_WAVE_1, the open-proofs list)

None is a premise of physics; each is a decision of the author's on the form of the library. In the requested vocabulary none is DERIVABLE, JUST IS, OBSERVATION or IMPORT in the physical sense; on the page they are labelled HINT (his words), EXPLANATION (the README's text) or UNTRACED.

| # | Premise | Page label | Requested label | Could Granularity or the Collapse carry it? |
|---|---|---|---|---|
| P1 | One physics proof per Lean proof of the smallest set; a lemma is a step | HINT | none applies: a decision of form (msg_1159; PROOF_GATE 7, G9) | No: neither object bears on how a library is laid out; nothing of either is needed |
| P2 | Not load bearing; the Lean leads | HINT + EXPLANATION | as P1 | No, as P1 |
| P3 | The same path | HINT | as P1 | No |
| P4 | The physics proofs take the place of the working reports | HINT | as P1 | No |
| P5 | The six parts | EXPLANATION | as P1 | No |
| P6 | A non-general Lean file's page moves | HINT | as P1 | No |
| P7 | A page is written after T5 and its corrections | UNTRACED | IMPORT (of the step briefs' order; not traced to the author's words here) | No |
| P8 | No proof until all waves are built | HINT | a decision of timing (msg_1449) | No |

## Checks

- `tools\check.py`: PROBLEMS 0 (7 Lean line links, each line declares its theorem at the tag; 111 Lean file links and 67 page links, each file exists at the tag; 18 index-repository links; ids unique; every required id; the index tables equal the reading; W = T = 0; no message number; no private path; words: 0 failed; "release" reported 15 times, the repository's releases, adapted in the check from the earlier "stored, released" entry, which is about energy).
- `tools\check_quotes.py`: NOT FOUND 0.
- `check_words.py`: page 0; `OPEN_PROOFS.json` 1 hit, the document id `wf-born-rule` (an id, kept); `OBJECT_PROPERTIES.json` 0.
- `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0; QUOTED 32; NUMERALS 662 reported (the index table's figures, line numbers, dates, tags, R/G/KP labels), read by group, not one by one.
- `check_local_links.py`: 28 local links, 0 problems.
- Renders (`reviews\BUILD-lib-physics-proofs_work\renders\`): top, the block on established physics, the three pictures, Sections 2 to 7, the appendices, each in light and dark; looked at P1 (both), P2 (light; its banner shortened after the first look, where its text touched the box), P3 (dark), the top (light), 5.1 and 5.2 (dark; the page table then re-laid out to stop the paths wrapping), 5.3 (light; the table of the six re-laid out), Section 7 (dark).

## Findings for the project manager

KP1 to KP5 as the SPEC (today's numbers: 95 links in 16 pages, 12 MOVED and 4 others; 48 pages 28/7/13); KP6 the folder README's "163 general physics proofs" is not reproduced (187 Lean-named sections on the 28 GENERAL pages, 16 opening "This result covered a specific case"; PROOFS.json's 226 present = 187 + 39); KP7 two README sentences say more than today ("One physics proof for each Lean proof", physics-proofs; "Each Lean proof has a physics proof", lean-proofs) and one less ("GENERAL or MOVED", three states in the table), for the next release; KP8 T.3 item 6 against msg_1438; KP9 `static_constant_missing_share`'s gate read two ways.

## For Codex

P-P1, `tools\make_physics_index.py` (SPEC T.5; the page's Section 4): software, judges no physics. Sources: `plan\PROOFS.json`, `lib-lean`'s `LEAN_INDEX.json`, the `physics-proofs` clone. Its test: the page's Section 5 numbers (and `read_index.py`'s output as a cross-check). It needs KP4's one reading of "named result" first.

## For the author

This entry is the index of the physics proofs: the short, not-load-bearing proof in physics beside each Lean proof. Today the relativity folder has 48 pages for 104 Lean files; 56 files, and all of the internal-space and particle Lean, have none yet, and 95 links on the older pages still say "Lean proof to come". Nothing was written: your hold on proofs applies. One thing needs your eye later, not now: where the physics proofs of the internal-space Lean will live (your open question B10; the reading is a folder `particle-reconstruction` in `physics-proofs`).

## Tokens

About 230,000 tokens in all as best I can tell (input context grew to roughly 190,000; about 45,000 written), of which the reading of the sources was about 110,000.
