# BUILD-lib-lean · hand-back (build wave 8, Part XI)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:45 PST, written 15:13 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (sections 1 to 5: the page touches general relativity only in its block E1, the public readme that still states one-centre and two-centre results). BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 read whole. The page `docs\lib-lean\lib-lean.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C7; header; the block on established physics, E1; Sections 1 to 7, Section 7 in nine parts; Appendices A to C; three pictures). It derives nothing and proves nothing; it is a library entry in the reference form. Every number on it is computed by the build from two reading programs (`tools\count_lean.py`, `tools\count_duplicates.py`) and from the files named; none is typed by hand. `OPEN_PROOFS.json` (22 rows, 10 with a register id) and `OBJECT_PROPERTIES.json` (1 row) written. Every check run and every hit read (below); rendered in light and dark with headless Edge (24 shots) and looked at. No sub-agent; no file outside `docs\lib-lean\` changed (SPEC untouched); no `lake` of any kind, no build of Lean, no git command (refs and tags read as files), no push; no integrity check run (msg_1437); no proof written (msg_1449). NEXT: the wave pass (the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\lib-lean\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The Lean proofs** (the index line: "The Lean proofs. The machine-checked proofs the documents cite").
- Working title, the SPEC's F.1 word for word: *The Lean Proofs: Where Each File Lives, Which Release Holds It, and What It Must Meet Before It Is Published.* Each clause is carried: "where each file lives" and "which release holds it" by the roots' build files and the public copies, read by `count_lean.py` (C1, C2); "what it must meet" by `lib-requirements` R9, R10, R15, R22 to R25, cited, nothing added (C3). Stronger would be a claim about what the files prove, which belongs to each holder; weaker would drop the requirements the page states.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | two roots and their libraries; ROOT-G 106 module files, ROOT-L 388; public homes, tags, DOIs; the branch read is the latest tag in `lean-proofs`, `particle-reconstruction-lean-proofs`, `physics-proofs` | the two `lakefile.toml`; the copies' `.git` ref and tag files (read as files: `lean-proofs` main a58d2f8 = gr-site-v2.26.0's object; particle main 0de9212 = v1.2.0; `physics-proofs` main d2a2ff8 = gr-site-v2.26.0's object); READMEs and CITATION files; the author's msg_1159, msg_831, msg_920 (HINT) |
| C2 | state(f) ∈ {PUBLIC-EQUAL, PUBLIC-CHANGED, NOT PUBLIC}; ROOT-G 106/106 equal; ROOT-L 120 / 10 / 258; none public-only | `count_lean.py` → `reviews\BUILD-lib-lean_work\lean_counts.json` (one row per file, with sha256) |
| C3 | Published(f) ⟹ frozen ∧ R22 ∧ R23 ∧ (R9 ∨ the author's yes) ∧ R24 ∧ clean ∧ R25 ∧ one release | `lib-requirements` SPEC (R9, R10, R15, R22 to R25); THEORY_STEP_BRIEFS T3 to T6; the author's msg_1135, msg_1167, msg_1185 |
| C4 | 61 duplicate groups, 371 declarations (11 / 23 in ROOT-G; 50 / 348 in ROOT-L); holders proposed | the catalog's dumps (4 December), regrouped by `count_duplicates.py` (the SPEC's reading; same numbers; G6, L1, L28, L29 each one group); the SPEC's T.5 table, rendered by the build |
| C5 | not general ⟹ found, replaced, out of the documents now, out of the repository later | PROOF_GATE (G3, point 9); R10; msg_1198, msg_1199 |
| C6 | `classified_residual`: `roster.all (fun e => 2 * e.q == e.r.sum) = true`; SPECIFIC; general statement at `geometry-baryon-constraints` 3.2 | public file `Patterns/Finite/Roster.lean` line 222 at v1.2.0 (the root's copy equal); PROOFS.json (gate SPECIFIC; review none; physics derivation none); `bsm-pattern` SPEC line 70; `geometry-baryon-constraints` hand-back audit; central insight 28 item 12 |
| C7 | waves 3 to 6: 1871 verdicts (727 / 233 / 276 / 549 / 86); wave 7: 644 (329 / 4 / 259 / 22 / 30), census certificates inside; FROZEN.json 202 rows (frozen 128, verified 28, proved 2, placed 44, all in ROOT-L, none public); the hold | WAVE-PASS-3 to -6 (section 4 bold totals; the build checks that the four waves add to WAVE-PASS-6's line); the ten wave 7 hand-backs' "Numbers:" lines (the build checks each adds to its total); `plan\FROZEN.json`; MIN-CHAIN-DOC5 §2 (29 pending: WRITE 11, ONE-LINE 15, NOT NEEDED 3; 65 existing, 60 on a chain); msg_1449, msg_1441 |
| E1 | the `lean-proofs/general-relativity` readme still states one-centre and two-centre results; retired at the next release, each replaced by its general statement | the readme's lines (quoted, checked); `same_clock_iff_fdr_integral_zero` (SameClock.lean L72, reviewed), `bridge_between_two_places` (Scale.lean L432, reviewed), public at gr-site-v2.26.0; the N-factor statement owed by `gr-field-equations` (G5) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at today's carrier:

1. **T.2's 235 → 258 not public.** 23 module files were placed in the patterns root after the SPEC (00:17): LEAN-WRITER-2's eight `Patterns/Round2/*` modules (04:19, 40 frozen statements), LEAN-WRITER-3's seven `Patterns/Spaces/Spin*` modules (04:57, space-spin's 292 declarations), LEAN-WRITER-4's eight `Patterns/Round2/Witnesses/*` modules (05:21, 39 examples). Every other number of T.2 is reproduced exactly (Quarks 116, ParticlePatterns 74, CollapseFromObservation 18, Pilot 17, Forces 5, MinimumScale 2, Patterns 3 + 23), and the ten changed files are the SPEC's ten, name for name. The build stops if the new files are not exactly the difference.
2. **T.1's "104 files of `Proofs/` and `Gemini/`" → 106 module files:** the two library files `Gemini.lean` and `Proofs.lean` are modules too. Same reading.
3. **T.1's "149 files public" (ROOT-L):** 149 is every `.lean` file of the public copy; 130 of them are module files of the root's libraries (120 equal, 10 changed); the other 19 lie outside those libraries' module paths. The page prints all three numbers.
4. **T.4's line:** the SPEC wrote "line 221 (… line 222 of the published copy)"; the root's copy and the published copy are now equal, and the declaration is at line 222 in both (221 is its docstring). The page links line 222.
5. **Five points became seven:** 2.6 (T.4's home) and 2.7 (where the Lean stands, from the inputs the brief names: the audits of waves 3 to 7, FROZEN.json, MIN-CHAIN-DOC5, PROOF_BATCH_NOTES). The SPEC's 2.1 to 2.5 are the page's 2.1 to 2.5.
6. **A new column:** physics pages at the same path, read by program: 48 of ROOT-G's 106 module files; ROOT-L none. The page says R24 asks one only for proofs of the minimum set, so a missing page is owed only where the minimum-chain audit keeps the proof (no claim that 58 are owed).
7. **The T.5 table** is rendered from the SPEC by the build, with "(KL1)", "(KL2)" dropped and `msg_1198` replaced by "the author, 3 December 2026" (no message number on a page); holder ids are linked to their folders. No cell otherwise changed.
8. **"general-relativity-lean-proofs":** its branch (03304e4) is ahead of its v1.0.0 tag (bf37cad), so the page does not say "the branch read is the latest tag" for it; it says the dated first release "is kept as it is" (the SPEC: untouched since 30 November).
9. **The check's word list:** in `tools\check.py` the word "release" is reported, not failed (the page is about software releases; the list's "released" is energy released in a field); "stored" stays failed.
10. **Not built here:** P-L1 (card c1) is software for Codex (THEORY_COMMON 8); the page's numbers come from `count_lean.py`, a check program that reproduces the SPEC's counts and nothing more (no tags per file, no holders).

## The owed items, each with its holder (`OPEN_PROOFS.json`, 22 rows)

LL1 P-L1 (software); LL2 a2, the readme's one- and two-centre statements replaced (lib-lean with `gr-definition`, `gr-field-equations`); LL3 a3, `LEAN_MAP.md` line 30 and the forces readme lines 111 and 150 (line 150: "not yet published" with a local path, though `CurvedOdds.lean` is public in `lean-proofs`); LL4 a4, publication of 258 + 10 (R776); LL5 a5, readmes for 54 of 71 folders and a requirements file; LL6 a6, the 61 groups' moves; LL7 G4's general form (`gr-definition`); LL8 G5's N-factor statement (`gr-field-equations`); LL9 the general decidable statement over listed modes (R132; `collapse-decay` D-6 with each parent's page); LL10 `classified_residual`'s general statement, 3.2 (R659; `geometry-baryon-constraints`); LL11 docstrings (R450; the two docstrings with the author's first name and "msg_112", Inertia.lean line 9, Spin.lean line 13); LL12 a8, the v1.2.0 DOI (Zenodo lists 10.5281/zenodo.24695588, msg_1168); LL13 a9, the gate audit of ROOT-L and `Gemini/` (R377); LL14 b1, kernel replay (R452); LL15 b2, reviews of the 6 December placements and of public files never reviewed (R663, R508, R509, R514, R522, R527); LL16 b3, the minimum-chain audit; LL17 b4, the four integrity checks (msg_1437); LL18 b5, new Lean dumps (lib-functions K6); LL19 Q7 with CURV-DEFS-MOVE (R354), with the author; LL20 B10, with the author; LL21 GENERAL-MOVE (R701), groups L36 to L50; LL22 CERT-DOCSTRINGS (R753) with insight 43.

## Every premise the page uses, labelled (the author's request of 6 December: none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A root's modules are its build file's libraries | DEFINITION (not physics) | No: a fact about files |
| The local copies are the public repositories at the tags named | OBSERVATION (the copies' ref files) | No |
| Equality with line ends ignored; public where the path is | DEFINITION | No |
| Equal elaborated statements are one result | DEFINITION (PROOF_GATE G2) | No |
| The catalog's dumps of 4 December | OBSERVATION (the files; they predate 23 modules) | No |
| R9, R10, R15, R22 to R25 | DEFINITION, each with the author's words as source (HINT) | No: requirements on proofs, not physics |
| Where each kind of Lean is published; reports not published | HINT (msg_831, msg_920, msg_1159, msg_1167) | No |
| The pages' audit verdicts | UNTRACED (each page's reading, by eye) | No |
| FROZEN.json's states | OBSERVATION (the file) | No |
| AS-P11, the roster's listed assignments (inside `classified_residual` only) | IMPORT / UNTRACED at source | The Geometry (which modes carry the labels: ledger Y60); Granularity could constrain which assignments are admitted wholes (the standing-wave axiom's parity, `geometry-baryon-constraints` candidate 3); the Collapse: no route on file |
| The hold on proofs; the integrity checks after upload | the author's word (list (d) kind) | No |

Unreviewed laws and imports the page's results rest on: none. Law list: none. AS-P11 stands inside the one held check, which carries no claim. No formula of general relativity is a premise; nothing from the first paper.

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held here | Verdict |
|---|---|
| `Patterns.Finite.Roster.classified_residual` (public, v1.2.0, `Roster.lean` L222) | SPECIFIC: a kernel-decided check on 41 named rows (the number test), conditional on AS-P11; no claim is proved from it; general form: `geometry-baryon-constraints` 3.2's statement on the classified domain (owed there as a derivation, its a1). It is the one holder of three copies on the quark pages (`roster_residual`, `classified`, `residual`: insight 28 item 12), audited DUPLICATE/INSTANCE by their own pages. |

Numbers: 1 statement; ON CHAIN 0, STEP 0, DUPLICATE 0, SPECIFIC 1, UNUSED 0. The other five declarations the page names (`same_clock_iff_fdr_integral_zero`, `bridge_between_two_places`, `free_amount_constant`, `free_amount_rate_still`, and the T.5 names) are held elsewhere and audited by their holders. Nothing removed.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **The index moves with every placement, and the pages' "not yet public" lines lag.** 23 modules were placed after this SPEC was written; `particle-photon`'s candidate 4 found the same lag for Part I at gr-site-v2.26.0 (six statements public that pages and SPECs call "not yet public"). One status table per file at each tag, rerun after every Lean writer's task (P-L1), would settle every such line on every page. Status: DERIVED by reading (`count_lean.py`; the photon's reading at the tag) + candidate (the practice). Rows: LL1; the next-release list.
2. **Two classes of instances close 25 duplicate groups without a merge.** Groups L3 to L27 (290 decay-mode declarations) are checks of D-6 on listed modes; with `particle-tau`'s candidate 1 (one decidable statement over every listed mode) they become instances, as the census certificates do under insight 43 (29,375 instances). Then 25 of the 61 groups need no holder choice at all, only "Instance of" docstrings. Status: candidate (pure mathematics over listed data). Rows: LL9, LL22; R132, R753.
3. **Placement is not publication.** All 44 placed frozen statements are in ROOT-L and none is public; after placement, steps 3 to 7 of 3.3 remain (review, gate, physics proof, readme, release). The batch's "place" step could carry its own review and one release (a4 with b1, b2), so nothing placed waits a second time. Status: DERIVED by reading (FROZEN.json; `count_lean.py`) + candidate (the order). Rows: LL4, LL14, LL15.
4. **The minimum chain also decides the physics proofs.** 48 of ROOT-G's 106 module files have a physics page; R24 asks one only for proofs of the minimum set, so the minimum-chain audit's WRITE / ON CHAIN rows are exactly the list of physics pages owed, for both roots. Status: candidate (a reading of R24 with msg_1441). Rows: LL16; `lib-physics-proofs`.
5. **Q7's removal, CURV-DEFS-MOVE and groups G2, G3, G7 are one move.** The curvature definitions leave the file named after statements known to be false (FOR_CHRIS Q7's plan; R354), and G7's holder is "moving with the shared definitions out of the KnownFalse namespace" (T.5); G2, G3 are the KnownFalse copies of `General.DoesNotImply`'s theorems. One move by ROOT-G's Lean writer settles all four once the author sets the release. Status: DERIVED by reading. Rows: LL19, LL6.
6. **Already on file, cited, not new:** central insight 28 (item 12 is this page's statement), insight 43, supporting entry S1 (with the wave additions' audit totals).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 1 row: Geometry, "which modes carry the classified labels (AS-P11)": NOT YET UNDERSTOOD as physics; the listing's arithmetic DERIVED by `classified_residual` (a check, no claim); register R659; object row Y60 (the field is named `object_row`, not the model's `ledger`, so the file passes the word check). The page's own claims need no property of the Collapse, Granularity or the Geometry; the file says so. Nothing derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

The earlier form of this entry is the index's link to `lean-proofs` and its readmes. No approved prose of the author's for this entry (the SPEC's PORT: carried unchanged are the readmes' texts on the requirements and on the physics proofs, "A physics proof is NOT load bearing."). Where the earlier form says more or less than today's carriers (for the next release; nothing published changes here): (i) the index line names `lean-proofs` only, not `particle-reconstruction-lean-proofs` (130 public module files); (ii) the `general-relativity` readme's "What the proofs show" states one-centre and two-centre results, a sentence across L and "R₀₀ = 0 holds only for n = 1" (less general than today's carriers; a2); (iii) it gives a worked fall with decimal values (0.5585, 0.70711), a worked example without the author's yes by name; (iv) the particle repository's readme and citation file carry no DOI for v1.2.0 (a8), and 54 of its 71 folders have no readme (a5); (v) the forces readme in the patterns root calls `CurvedOdds.lean` "not yet published" with a local path (a3).

## The checks (outputs in `reviews\BUILD-lib-lean_work\`)

- `tools\build.py`: built; every number from the programs and files (`numbers.json`); sums verified (waves 3 to 6 against WAVE-PASS-6's line; each wave 7 page against its total; MIN-CHAIN-DOC5's 11 + 15 + 3 = 29; the 23 new modules against the named folders; no placed statement outside ROOT-L; every folder of `lean-proofs` and `physics-proofs` has a readme); 5 declarations resolved at their public lines (L222, L72, L432, L332, L490), no drift between public copy and root; 22 T.5 rows rendered; no message number on the page.
- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 24 public Lean links on 5 lines, each a declaration of the linked name; 57 index-repository links to 34 files, all present; 62 ids unique, all required present; E1 with its five parts, part 1 IMPORT, part 3 naming carriers; a hypotheses table in each of 3.1 to 3.7; 0 message numbers; the brief's words: 0 in our own sentences. Reported only: "release" 50 (the subject of the page); "agree" 3 (the same-clock theorem's "agree exactly when"; the copies' refs "agree"; "to confirm"); one hedge, "may be published".
- `tools\check_quotes.py`: 11 quotations of the author, all found in his archives; 7 quotations of files (the `general-relativity` readme 3, the `lean-proofs` readme 1, `Roster.lean` 3), all found; every q.qs on the page listed (`CHECKS_quotes.txt`).
- `project\tools\check_words.py`: page 0, `OPEN_PROOFS.json` 0, `OBJECT_PROPERTIES.json` 0.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 15, VALUE 6; every hit read. CHOICE: "one centre", "two centres", "one round body", "one body", "two bodies", "one round still arrangement" (E1, 7.4 G4's row, 7.8 and 3.5: each names the specific setting or the specific statements that are retired or that make a statement not general, never a case the page uses; the SPEC's own check reported the same kind), "twice the charge" (the factor 2 of 2Q, produced by the statement). VALUE: "n = 1" inside the quoted readme line; the neutron's 939.5654219 / 939.56542194 ± 0.00000048 MeV and 292.43457806 / 292.4345781 MeV (7.5: the full-precision report of a rounded value in a public read-back, PROOF_BATCH_NOTES).
- `project\tools\check_L.py`: REGION 6, all within reach of "no difference between inside and outside L"; FORMULA 29 (Lean statements in Appendix C and 1 − L/r); OTHER 3.
- `project\tools\check_local_links.py`: 79 local links, 24 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 12 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 1 to 3 (both themes), 7.1 (dark), 7.4 (light), Section 5 (dark). Fixed after looking: Picture 2's label "passes all ten…" lay under the connecting curve (moved); Picture 1's physics-proofs label sat as if it belonged to the particle repository (reworded "lean-proofs' files, a physics page each (arrow at right)"), and a stray connector between the two repository boxes removed. Readable in both themes.
- A slip, fixed: my first adaptation of `check.py` and `render.py` went through a shell heredoc running Python string replacements; two replacements with backslashes did not apply. Redone with the file tools; every check re-run after.

## For Codex (THEORY_COMMON 8; not done here)

(1) P-L1, card c1 (`tools\make_lean_index.py`): software, reading only; its test is that `count_lean.py`'s numbers come out (106; 120 / 10 / 258), `Roster.lean` at v1.2.0, G6 in one group, a second run byte-equal. (2) The readme generator for the 54 folders and a `REQUIREMENTS.md` for `particle-reconstruction-lean-proofs` (a5), from the requirements' published text. (3) The DataCite query for v1.2.0's DOI by the repository's address (a8). (4) A fresh pair of Lean dumps (b5; DumpDeps on copies, no `lake build` of a whole root). Not Codex's: a2 (general relativity), the holders of 7.4, every check of the outputs.

## For the author

This page is the card catalogue of the Lean: where every Lean file lives, which release holds it, and what it must meet before it is published. The relativity Lean is public whole. Of the particle-side Lean, 130 files are public in the last release (10 of them changed since) and 258 are not yet public, 23 of them placed this morning. Sixty-one statements are proved in two or more files; the page proposes which copy stays in each, and the Lean writer decides. One check has its home here (twice the charge equals the sum of five listed numbers on 41 rows); it is a check of a listing, not a result. Nothing new to ask you: your questions B10 (one Lean library or two) and Q7 (when the Lean that is not general leaves the public repository) stand as already asked, and every row of the page stands on every answer. Nothing was proved or checked, as you asked; the four integrity checks wait until the documents are finished and uploaded.

## Tokens

As best I can tell: about 250 000 tokens read into context (the brief and its additions; THEORY_COMMON; the step briefs and standing additions; PROOF_GATE; GR_PROMPT §§1 to 5; the template; BUILD-DOC11; the SPEC whole; WORDS.md; the wave passes' audit sections; MIN-CHAIN-DOC5 §§1 to 2 and its table; PROOF_BATCH_NOTES; FULL_SEQUENCE_PLAN; FROZEN.json, PROOFS.json and the register by script; the central insights' list, entries 28, 43, S1; the wave 7 hand-backs' Numbers lines and Lean-related candidates; the particle-w hand-back, parts and tools as the model; the author's messages named; the readmes and refs of the copies; the renders looked at), and about 65 000 written (twelve parts and three pictures, five programs, the two JSON files, this report). No sub-agent.

## Files

- The page: `lib-lean.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_roots.html`, `fig_steps.html`, `fig_dup.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `count_lean.py`, `count_duplicates.py`, `check.py`, `check_quotes.py`, `render.py`, `pagetext.py` (particle-w's, unchanged).
- `reviews\BUILD-lib-lean_work\`: `lean_counts.json`, `dup_groups.json`, `numbers.json`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `renders\`.
