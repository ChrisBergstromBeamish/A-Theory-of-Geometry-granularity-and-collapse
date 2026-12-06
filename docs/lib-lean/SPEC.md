# SPEC · `lib-lean` · The Lean proofs

**State:** DONE, Sunday 6 December 2026, written 00:09 to 00:17 PST (by `date`; reading from Saturday 5 December, 23:57 PST); `check_words.py`: 0 hits; `check_numbers.py`: APPROX 0, CHOICE 2 (the one-centre and one-body cases the readme still states, named in the block on established physics as retired), VALUE 1 (the reading size below), each read. THEORY_COMMON read. Template T0 with its PORT part; a library entry in the reference form (B12's default), beside `lib-functions` (one row per result) and `lib-requirements` (what a proof must meet): this one says where each Lean file lives, in which repository, under which tag. It proves nothing and holds one Lean statement as its index home (`Roster.classified_residual`, T.4). N = 0, S = 0, W = 0, T = 0. Lists: (a) 9; (b) 0 new (B10, the open question 7 of 3 December, B4: with the author, cited); (c) 0; (d) 3. Seven findings for the controlling session (KL1 to KL7). No other file changed; nothing built; no `lake`. **Against the brief:** I ran read-only `git log`, `git tag` and `git status` once in the three clones (`lean-proofs`, `physics-proofs`, `particle-reconstruction-lean-proofs`), against COMMON's "No git command"; nothing changed; every later reading of refs and tags was a file read.

**Sources** (about 0.6 MB; large files by headings and the lines named): the wave file's COMMON and its sections 21:12, 21:21, 21:24, 21:38; THEORY_COMMON; T0; `plan\DOCUMENTS.json` (this id), `02_MAP.md` (lines 7, 121, 250, 374), `LISTS.md` (this id), `BUILD_ORDER.md` (row 88, line 902), `02a` questions 6, 8, 34, `04` B4, B10, B12, QVET_1, QVET_2; `docs\lib-functions\SPEC.md` whole (the model); `docs\lib-requirements\SPEC.md` (its T.2, R1 to R25); `plan\PROOFS.json` (rows of the duplicate groups); the Lean dumps `catalog\lean_deps_gemini.jsonl`, `lean_deps_patterns.jsonl` (4 December 19:57, 20:00; computed here by program); the clones of `lean-proofs`, `particle-reconstruction-lean-proofs`, `general-relativity-lean-proofs` (READMEs, CITATION files, tag files, every `.lean` path, compared with the two roots byte for byte with line ends ignored); `ROOT-L\wf\LEAN_MAP.md` (line 30), `ROOT-L\forces\README.md` (lines 111, 150); `GR-Dec 3\project\stubs.json`; `tools\catalog_doc_map.json`; `reviews\QUARK-SERIES-ALIGN.md` item 4, `SERIES-ALIGN-2.md` items 6 and 10, `PATTERN-SERIES-ALIGN.md`; the quark, particle and attribute SPECs at the lines that name the duplicated theorems; `GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md` Q7; the author's msg_829, msg_831, msg_920, msg_1159, msg_1167, msg_1168, msg_1170, msg_1185, msg_1198, msg_1199, msg_1250, msg_1251, msg_1428 at their files.

---

## Part F · functional (not load bearing)

**F.1 Working title:** *The Lean Proofs: Where Each File Lives, Which Release Holds It, and What It Must Meet Before It Is Published.*

**F.2 What the document builds.** One index of every Lean file the documents' holders cite: its root, its public repository and path, the release tag that holds it, and whether it is public yet. One account of how a Lean file reaches publication, citing `lib-requirements` for what it must meet. The list of statements proved twice, each with one holder proposed, for each root's one Lean writer.

**F.3 Header.** *Requires:* `lib-requirements` (R9, R10, R15, R22 to R25); `lib-functions` (the holder of each result, its T.4; the gate column, its T.5); `lib-physics-proofs` (the page beside each file); `plan\PROOFS.json`; the two Lean roots; the public clones. *Already proved (called):* none. *Proves here:* none. *Exports:* the Lean index (file → repository, path, tag, public or not); the duplicate groups with their proposed holders (T.5); the home of `Roster.classified_residual`.

**F.4 The points** (prose; T.k carries 2.k).
- 2.1 Each general Lean result is held by one specification; this page says where its Lean lives. The relativity Lean lives in `lean-proofs`, folder `general-relativity` (the author's layout, msg_1159). The Lean of the internal spaces, the Collapse, the forces and the particles lives in `particle-reconstruction-lean-proofs` (msg_831: "I think it should be particle-reconstruction-lean-proofs/internal-spaces/<space>"; msg_920 for the forces).
- 2.2 What is public and what is not yet, file by file, read from the clones and the roots, never by hand.
- 2.3 A Lean file is published only after it meets the requirements (`lib-requirements`), has its physics proof beside it, carries no private detail, and has a readme in its folder.
- 2.4 A statement proved in two modules is one result: one declaration stays, the others call it, references moved first.
- 2.5 What is not general leaves the documents now and the repository in a later release (msg_1199); when, is the author's open question 7.

**F.5 Pictures** (no claim; light and dark). P1 the two roots on the left, the two repositories on the right, each folder joined to its root, the local-only modules shaded. P2 the steps from a frozen statement to a release tag (T.3), each step's file named. P3 one duplicate group: two declarations, one kept, the other a call.

**F.6 Form.** The reference form (B12's default): one table made by a program (P-L1), its data beside it.

## Part T · technical (load bearing for the build)

**T.1 The roots and where they are public** (read 6 December from the clones; `main` equals the last fetched `origin/main` in each).

| Root | Public repository, folder | Releases (tag, DOI) | State |
|---|---|---|---|
| ROOT-G | `lean-proofs`, `general-relativity/` | v1.0.0 (3 December, 10.5281/zenodo.24789759; concept 10.5281/zenodo.24789758); site tags `gr-site-v2.22.0` to `gr-site-v2.26.0` | all 104 files of `Proofs/` and `Gemini/` public at `main` (a58d2f8); each equal to the root's copy (6 differ in line ends only) |
| ROOT-G, first release | `general-relativity-lean-proofs` | v1.0.0 (29 November, 10.5281/zenodo.24670938) | the dated first release, untouched since 30 November; its fate is in Q7 |
| ROOT-L | `particle-reconstruction-lean-proofs` | v1.0.0 (10.5281/zenodo.24670942), v1.1.0 (10.5281/zenodo.24671728), v1.2.0 (30 November, commit 0de9212; no DOI in its README or CITATION: KL4) | 149 files public: `Patterns`, `Pilot`, `CollapseFromObservation`, `Quarks` (QS-02A to QS-07), `InternalWaveSpeed`, `MinimumScale`, `DeltaSpin` |

**T.2 Not yet public** (ROOT-L only). 235 Lean module files: `Quarks` 116 (the down, strange, charm, bottom and top 22 each; 6 of the up's), `ParticlePatterns` 74 (the census editions, `CompositionEd3` 26, `SpinCompositionEd3`, `Handedness`, `AntiParityDecide`, `Confinement`, `Reconciliation`, …), `CollapseFromObservation` 18 (`CollapseAxiom`, `ConservationAxiom`, `Decay`, `Momentum`, `OddsJoin`, `Ownership` among them), `Pilot` 17 (`Pilot.Pages` 5, `Pilot.MA.Axioms`, `Pilot.P.HistTest`, ten `Read…` files), `Forces` 5, `Patterns` 3, `MinimumScale` 2. And 10 public files whose root copy has changed since v1.2.0 (`Patterns/Finite/Numerics.lean`, changed again by LEAN-WRITER-1 on 5 December; `quarks/Quarks.lean`; four `Trips*` files and `CollapseFromObservation.lean`; three of `MinimumScale`). The 549 Lean files under `reports\` and `tools\` of ROOT-L are working files, not modules, and are not published (msg_1167). Codex drafts (`docs\*\codex_draft\`) and the checkers' copies (`patterns_codex2`) are never published: a draft enters a root only through that root's one Lean writer (T4) after its check (T2).

**T.3 How a Lean file reaches publication.** Each step is a requirement of `lib-requirements` or a step of `specs\THEORY_STEP_BRIEFS.md`; nothing is added here.
1. Its statement frozen with its sha256 in `plan\PROOFS.json` (T3); general statements before any instance; an instance file imports only general files and Mathlib, every docstring begins "Instance of" (T4; R4).
2. Built by the root's one Lean writer; only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`; replayed in the kernel checker (R22; step P5).
3. One independent review (T5) and one round of corrections (R23); the proof gate G1 to G10 (R9). A file that fails the gate is never published as a result: it goes to the replacement list (R10; msg_1198).
4. Its physics proof at the same path in `physics-proofs` (R24; `lib-physics-proofs`).
5. No private detail in a Lean file or its physics page: no local path, no address, the author's name only in the repository's author line (README, CITATION), his words as "The author (date): …" (`GR-Dec 3\project\WORDS.md`, "On a page, never"; the patterns of `tools\codex_dispatch.py`'s `BAD` as the floor). Read here on 6 December over the three clones: no local path in any file; the first name in two published docstrings, `quarks/Quarks/Up/Inertia.lean` line 9 and `Spin.lean` line 13 ("Chris, 16 November 2026, msg_112", v1.2.0: a7), and in the working reports (KL3). The working reports are not published (msg_1167, "now, and in the future").
6. A readme in its folder pointing to the requirements (R25; msg_1185), linking each Lean file to its physics proof (msg_1159).
7. Published in one release of its repository, the same tag on `physics-proofs`, the GitHub account checked before the push; standing permission: msg_829 ("yes"), msg_831, msg_920, and for the theory build msg_1428 ("do it completely autonomously"). Its row in `lib-functions` then links that tag.

**T.4 `Roster.classified_residual`** (index home here: `lib-functions` K3; SERIES-ALIGN-2 item 10 calls it "the library's", "the one holder of the residual's check"). `Patterns.Finite.Roster.classified_residual`, `Patterns/Finite/Roster.lean` line 221 (public at v1.2.0, line 222 of the published copy): `(Patterns.Finite.Roster.roster.all fun e => 2 * e.q == e.r.sum) = true`, its docstring "on all 41 names `2Q = t + B + S + C_h + B'`". Axioms: the three standard ones; no `sorry`. Gate: NOT YET THROUGH THE PROOF GATE (PROOFS.json); by the number test it is a read-back of a listing on 41 named rows, a constraint check, never a general result. Called by `quark-up` (`roster_residual` cites it), `geometry-baryon-constraints` 3.2, and eight other SPECs (PROOFS.json ids). Physics proof: none (SURVEY_D 1c: ROOT-L has none). The general statement it is a check of: `geometry-baryon-constraints`' (KL2).

**T.5 Statements proved in two or more modules.** Computed again here on the dumps of 4 December: theorems whose elaborated `type` text is byte-equal in two or more modules: **61 groups, 371 declarations: 11 in ROOT-G, 50 in ROOT-L, none across the roots.** `lib-functions` K7 printed 58 (10 and 48) from the same dumps; the three are not traced (KL1). The proposed holder is read in this order: a GENERAL, reviewed member over the others, and a NOT GENERAL member leaves (msg_1198); a holder an alignment pass or a SPEC already names; the stub's document for a ROOT-G file; else the caller earliest in `plan\BUILD_ORDER.md` (the reading `lib-functions` T.4 uses). Which declaration stays is each root's Lean writer's, references moved first (KL1).

| # | Declarations (module) | Stays | Holder | Why |
|---|---|---|---|---|
| G1 | `GUT.Numbers.W6_6_8_n` (Gemini.A.Numbers) = `GUT.Relay.W6_6_8` (Gemini.A.Relay) | `Numbers`' | none placed | the earlier manuscript's proof blocks; no index document ties it; B10 part two (KL2) |
| G2, G3 | `Proofs.KnownFalse.conservation_and_bianchi_do_not_imply_einstein_lambda`, `…_lorentzian` = `Proofs.General.DoesNotImply.not_conservationAndBianchiImplyEinsteinLambda`, `…Lorentzian` | `General.DoesNotImply`'s (GENERAL, reviewed) | `gr-definition` (stub "Document 1") | the KnownFalse copies are NOT GENERAL: out of the documents now, out of the repository in Q7's release |
| G4 | `Proofs.FieldEquations.premise7_factor` (BeyondL) = `Proofs.KnownFalse.HiddenStaticConstant.premise7_two_complex_solutions` (Schwarzschild) | the Schwarzschild file's, only as a TEXTBOOK CASE that names its general case (PROOF_GATE G3); else both leave | `gr-definition` | the clock rate of one centre, 1 − L/r, on both sides of L: fails the number test |
| G5 | `Proofs.FieldEquations.parting_q1q2` (SeveralBodies) = `Proofs.KnownFalse.HiddenStaticConstant.deficits_add_vs_rates_multiply` (Damage) | SeveralBodies' until the statement over N factors replaces it | `gr-field-equations` | two factors: fails the number test; Damage's is NOT GENERAL; the general form is that holder's obligation (msg_1198 (b)) |
| G6 | `Proofs.General.Motion.free_amount_rate_still` = `Proofs.General.Scale.free_amount_constant` | Scale's (reviewed; stub "Document 6, result 6.3") | `gr-field-equations` | Motion calls it |
| G7 | `Proofs.KnownFalse.HiddenStaticConstant.L_pos` (Basic) = `Proofs.Instances.BeyondExamples.setting_L_pos` = `Proofs.Instances.OwnSurfaces.round_L_pos` | Basic's (the structure's own lemma), moving with the shared definitions out of the KnownFalse namespace (Q7's plan) | `gr-definition` until that move | instance files call it (T4) |
| G8 to G11 | `contDiff_sumsq`, `hasDerivAt_inv_cube`, `pdS_comp`, `pdS_coord`, each in `Proofs.Instances.FieldEquationsCompared` and `Proofs.Instances.Schwarzschild` | one copy in a general file both import | `gr-compared-einsteins-definition` (order 8, before 9) | two instance files hold the same lemmas |
| L1 | `CollapseFromObservation.sphere_period` (Admission) = `Patterns.Analysis.Spin.chart_curvature_integral` | Admission's (E2, GENERAL in `object-granularity`) | `object-granularity` (order 22) | the spin chart calls it |
| L2 | `ParticlePatterns.AntiParityDecide.pair_projected_clock` = `ParticlePatterns.Handedness.projected_event_clock` | Handedness' | `attr-handedness` | both instances of `Ownership.one_clock` (`attr-handedness` gate table) |
| L3 to L27 | 25 groups of decay-mode assessments in `ParticlePatterns.CompositionEd3.Modes03` to `Modes17` (290 declarations, 2 to 68 a group; families S031 to S051, M049 to M259, B012 to B182) | one theorem per distinct statement, written by the generator; the modes cite it | each parent particle's document for the instance; `collapse-decay` D-6 for the general statement they check | constraint checks of D-6, as `particle-w` and `particle-tau` read them (KL2) |
| L28 | `Patterns.Analysis.Colour.exp_mul_I_eq_one_iff` = `Patterns.Analysis.Spin.exp_mul_I_eq_one_iff` | Colour's | `space-colour` (order 19) | mathematics, earliest caller |
| L29 | `Patterns.Analysis.Flavour.hasDerivAt_mul_left` = `Patterns.Analysis.Spectra.hasDerivAt_mul_left` | Spectra's (shared by six spaces) | `space-colour` | earliest caller |
| L30 | `Patterns.Finite.Flavour.four_window_set` = `Quarks.Up.Flavour.Lemma.exact_timing_set` | the library's | `pattern-flavour` (its working title states it) | `quark-up` c1: "search `Patterns` … (call if found)" |
| L31 | `Patterns.Finite.Historical.historical_holdouts` = `Quarks.Up.Constants.Lemma.holdouts_disjoint` | the library's | `lib-anchors` (order 25) | the calibration and reserved observations are the anchors' |
| L32 | `Pilot.MA.Aux2.inv_fact_third_anti` (MA.Proofs) = `Pilot.MA.Aux.inv_fact_third_anti` (MA.Splits) | the one the other module imports | `space-colour` | earliest caller |
| L33 | `Pilot.MF.Check.bottom_totals_are_charges` = `Pilot.ForAll.bottom_totals_every_share` | `Pilot.ForAll`'s | `quark-bottom` (its gate names it) | QUARK-SERIES-ALIGN item 5 states its imported −1/3 |
| L34 | `Pilot.Closed.T_EVENT_momentum` = `Quarks.Up.Wholes.Lemma.ce_owner_receipt_general` | the Pilot's | `pattern-overview` | `quark-up` c1: call if found |
| L35 | `Pilot.R.ME.bump_smooth'` = `Pilot.R.Rect.bump_smooth` | Rect's | `space-charge` (order 33) | earliest caller |
| L36, L37 | `reflected_band`, `reflected_index` in the bottom, charm, down, strange and top `Colour` = the up's `band_reflect`, `reflectBand_reflectBand` | the up's, in the general colour file of `quark-up` c1 | `quark-up` | QUARK-SERIES-ALIGN 4.1 to 4.12: copies become calls |
| L38 to L48 | `interval_modes`, `constant_mode`, `coupled_energy_per_reading`, `occupied_neutral`, `susceptibility`, `prepared_energy`, `redistribution`, `prepared`, `granular_controls`, `laboratory_ports`, `supported_history`: charm = strange | the strange's (`quark-strange` c1: "the charm copies are kept once"); a class-G one in the general file of `quark-up` c1 | `quark-strange` | `quark-strange` 3.x and its finding on charm's `Anti` and `ChargeCoupling` |
| L49 | `Quarks.Charm.Electric.Lemma.modal_bound` = `Quarks.Down.Electric.Lemma.modal_bound` | the down's | `quark-down` | `quark-strange` 3.3 calls the down's |
| L50 | `Quarks.Down.Electric.Lemma.circle` = `Quarks.Top.Electric.Lemma.circle` | neither: both become calls of the up's `circle_readings` | `quark-up` | `quark-top`'s gate: `circle` re-proves `circle_readings` |

**T.6 Card P-L1 `tools\make_lean_index.py`** (software; judges no physics). *In:* the two roots' module lists; the clones' files and tag files; PROOFS.json; `lib-functions`' holder reading; the physics-proofs clone. *Out:* `docs\lib-lean\data\LEAN_INDEX.json`, one row per Lean file: root, module, public repository and path or "not yet public", the first release tag that holds it, equal or not to the root's copy (line ends ignored), its holder documents, its physics page or "owed"; and `FOR_THE_CONTROLLER.md` (not public; changed since its release; no holder; duplicate groups; folders without a readme). *Pseudo:* read each input with its sha256; join by path; tags by the repository's own tag list; write; print the lists. *Test:* the numbers of T.1 and T.2 come out (104, 149, 235, 10); `Roster.lean` at v1.2.0; G6's two names one group; a second run on unchanged inputs is byte-equal.

## The four lists

**(a) Solvable now (9).**
- a1 P-L1 (T.6) (Codex: software; Claude checks the output against T.1 and T.2).
- a2 The readme of `lean-proofs/general-relativity`, "What the proofs show" (lines 87 to 103): the specific cases msg_1198 orders scrubbed still stand there ("For one body the clock is F = 1 − L/r", "for two bodies the clock is 1 − q₁ − q₂", "across L the law gives a finite proper time …", "R₀₀ = 0 holds only for n = 1"); each replaced by the general statement with its link, in the next release (Claude: general relativity).
- a3 `LEAN_MAP.md` line 30 names the first repository: ROOT-G is `lean-proofs`; add `Proofs/General/` and `Proofs/Instances/`. The Forces readme's reference to `Proofs.Odds.CurvedOdds` (line 111, "`general-relativity-lean-proofs`"; line 150, "not yet published", with a local path) points to `lean-proofs`, the path removed before Forces is published.
- a4 Publication of the 235 local modules and the 10 changed files of T.2, each after T.3, by ROOT-L's one Lean writer, in one release of `particle-reconstruction-lean-proofs` (msg_831, msg_920).
- a5 That repository's readmes: 54 of its 71 folders have none, and it has no `REQUIREMENTS.md` (R25; msg_1185 was applied to `lean-proofs` and `physics-proofs` only).
- a6 The holders of T.5 to each root's Lean writer, references moved first.
- a7 T.4's row in `lib-functions`; and the two docstrings of T.3 step 5 (`Quarks.Up.Inertia`, `Quarks.Up.Spin`) written as "The author (16 November 2026)", in the same release as a4 (a docstring only; no statement changes).
- a8 One DataCite query for v1.2.0's DOI (msg_862 allows searching by the repository's address); then its README and CITATION (KL4).
- a9 The gate audit of ROOT-L and of `Gemini/` (read only here; owed at each holder, T5): the join's "Lean missing" line.

**(b) Not solvable without a hint (0 new).** With the author, cited, not asked again: **B10** = 02a 34 (where the Lean of Parts II to VIII lives, one Lean project or two; default "hints only; no move until you answer"): T.1 to T.5 stand on every answer; an answer moves files and links, never a row. **Q7** = 02a 8 (in which release the Lean that is not general leaves `lean-proofs`, and whether the same holds for `general-relativity-lean-proofs`; msg_1251 asked it restated, and it is open): G2 to G5 and G7 wait on it for the removal only. **B4** = 02a 6 (where the new documents live): msg_1428 says where the documents are built; it does not say where the Lean lives (KL5).

**(c) Lean to write (0).** None. The removals of T.5 and of Q7 are moves by each root's Lean writer, not new proofs; the general forms G4 and G5 need are obligations of their holders (`gr-definition`, `gr-field-equations`).

**(d) Set aside by his word (3).**
- d1 The author (3 December 2026): "Every lean proof must prove that it is general. If it is NOT general, then we need to (a) find all the references to it, (b) find the general proof, (c) replace (a) with (b) and then (c) scrub this lean proof and all references to it from our documents." Such a file is never indexed as a result here.
- d2 The author (3 December 2026), on that Lean: "3. they leave the documents now. Replace them with a stub to the lean proof that will come when we write document 6." (and the repository "in a later release"): nothing leaves a public repository before Q7.
- d3 The working reports: the author (3 December 2026), on "The physics proofs take their place for readers": "This is exactly how we want to do it now, and in the future." No report is published beside new Lean.

## What exists and what must change (PORT)

- **Exists:** the three public repositories (T.1); `LEAN_MAP.md` (2 December, "An assistant's map (IMPORT until traced)"); the readmes of `lean-proofs` (26 folders, every one with a readme); the index line, which names `lean-proofs` only.
- **Carried unchanged:** the repositories' own texts on the requirements and on the physics proofs ("A physics proof is NOT load bearing").
- **Rebuilt:** the list of files, by program (P-L1); the list of libraries of both roots in one table.
- **Retired:** the specific cases in the `lean-proofs` readme (a2); the name of the first repository as ROOT-G's home (a3).
- **The Lean against the gate:** one statement held here (T.4); ROOT-G's gate per `lib-functions` T.5; ROOT-L's never checked (SURVEY_D finding 2).

## Exactly where this goes against established physics

This document states no physics (it proves nothing). It meets established physics only through the files it indexes, each with its holder's block. *Bridge:* where a file restates general relativity's own objects in its own terms (its metric, its curvature, its field equations), the index shows that file as its holder labels it, a comparison side, never as a premise of ours. *Extension:* the general results that go past those premises are indexed the same way, with nothing added or softened. One thing it keeps visible: a public readme that still states the one-centre and two-body cases (a2) puts general relativity's own setting, one round body, in front of the general results; the next release replaces each with its general statement, so the burden stays on the premise those cases assume (one centre, exact symmetry), as the holders name it. *The observation that could decide:* the holder's, never this document's. **Premises:** the files, each read with its path. **Law list:** none. **Unreviewed laws and imports this document rests on:** none.

## Secondary documents

S1 `data\LEAN_INDEX.json` (P-L1). S2 `LEAN_MAP.md`, brought up to date (a3). S3 the readmes of each repository folder (a2, a5).

## For Codex

P-L1 (T.6); the readme generator for the 54 folders (a5) from the requirements' published text; the DataCite query (a8): software, sample rows only, no physics stated or judged. Not Codex's: a2 (general relativity), T.5's holders, every check of the output.

## For the controlling session

- **KL1** T.5 finds 61 groups (11 and 50) where `lib-functions` K7 printed 58 (10 and 48), on the same dumps by the same reading as stated; `lib-functions`' test t5 should take T.5's list. Which declaration stays is each root's Lean writer's.
- **KL2** Holders to place: G1 (no index document); L3 to L27 (one holder per parent particle, the general statement `collapse-decay` D-6's); T.4's general statement at `geometry-baryon-constraints` (confirm).
- **KL3** Both public Lean repositories publish `reports/` folders written before msg_1167 (`lean-proofs/general-relativity/reports/`, and 18 files in `particle-reconstruction-lean-proofs/reports/`). Whether they leave is of the same kind as Q7: join it when Q7 is next restated in full; nothing removed.
- **KL4** The Zenodo page the author pasted on 3 December (msg_1168) lists 10.5281/zenodo.24695588 for `particle-reconstruction-lean-proofs`; neither its README nor its CITATION (version 1.2.0) carries a DOI for 1.2.0.
- **KL5** msg_1428 ("Our plan is to build all the docs here, https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse") bears on B4 (the documents' home); B10 (the Lean's home) is untouched by it. For the next restatement of `04`.
- **KL6** The index line for this id names `lean-proofs` only; DOCUMENTS' must-change "Add particle-reconstruction-lean-proofs to Part XI's list" is the register's (the controller's).
- **KL7** DOCUMENTS.json's wait "the end of the v2.24.0 run's Lean work" for this id: v2.24.0 and Document 11's later modules (PastZero to PastZero5, BeyondExamples) are public (T.1); the wait reads as met.

## For the author

**No new question.** B10, Q7 and B4 are with you, each in full in `plan\04_QUESTIONS_FOR_CHRIS.md` and `GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md`; every row here stands on every answer. Searched: `lean-proofs|particle-reconstruction|lean proof.{0,30}(repo|publish|upload|github)` in `GR-Dec 3\chris_words\` (274 files): msg_1123, msg_1159, msg_1161, msg_1165, msg_1166, msg_1168, msg_1170, msg_1177/1178, msg_1180 to 1182, msg_1183, msg_1185, msg_1187/1188, msg_1199, msg_1293; `B10|B4|one library|lean library|housekeeping|reference form`: none answers B10 or Q7; msg_1250/1251 (Q7 to be restated, open); msg_1427/1428 (B3 and the documents' home). In the older archive: msg_829, msg_831, msg_920 (where the Lean of the internal spaces and the forces is published). QVET_2 WB-3 and PC-5: B10 "ALREADY ASKED". Catalog: searched "where the Lean of Parts II to VIII is published, one repository or two"; nearest: Q04:B10, MSG:1170, Q04:B4. Searched "when the Lean that is not general leaves the public lean-proofs repository"; nearest: MSG:1199, MSG:1250, MSG:1161.

**Weaker or narrower than a source:** none.
