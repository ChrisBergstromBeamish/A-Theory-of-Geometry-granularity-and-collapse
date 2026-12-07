**State line.** TRIAGE-QUARKS, Monday 7 December 2026, 04:35 to 05:00 PST (by `date`). DONE. THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS and COMMON_RULES' words, the article template); GR_PROMPT.md read; PHYSICS_RULES.md read (items 7 to 14). Nothing derived; no other file changed. Verdict: the 262 owed or not-yet-understood items of Parts VI to VIII (261 distinct register rows that wait on these 28 pages, holding the pages' 692 OPEN_PROOFS entries, and one question that stands only in a SPEC) sort as **(A) the author's: 0 new**; **(B) derivable now: 18, in five tasks B1 to B5**; **(C) waiting on another item: 159**; **(D) a proof to write: 79**; outside the four classes (not owed as physics): 6. Five questions on these pages that were open in `plan/04_QUESTIONS_FOR_CHRIS.md` (A2, A4, A5, A7, A11) are answered on file by the author's own words and leave his list (section 2). Section 9, added on the project manager's word (msg_1496, msg_1497), ranks the fundamental gaps: five of them are a lack of understanding of the physics, not a missing step (section 9.3). NEXT: the project manager launches B1 to B5; the (D) rows go to the freeze round; the gaps of section 9 go to the author with the answer to msg_1494.

# TRIAGE-QUARKS: the owed items of the quark, Standard Model and beyond-the-Standard-Model pages, sorted

Why (the author, msg_1494, 7 December 2026, archived in `GR-Dec 3/chris_words/`): "We're discussed collapse quite a bit. Is that because it underpins everying else, because there weren't any open questions for the restof the physics, or both. I'm just asking because I'm suprised there weren't more questions about the quark reconstructions and quantum theories of the four forces." And msg_1496: "our main goal right now is to ensure we're not sweeping under the rug a fundamental lack of understanding about a key peice of the physics".

Paths: TR is `TR/`; written with forward slashes. Labels as in `PREMISE_RULE.md`: DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED. The author's words below are HINTs; none is load bearing.

## 0. How the items were sorted

- **What an item is.** Every OPEN_PROOFS entry of the 28 pages of Parts VI, VII and VIII (692 entries) is held by one row of `plan/OPEN_PROOFS_REGISTER.json` (checked by script: every entry maps through `member_sources`; none is missing). Those rows, 261 of them, are the distinct statements, and each is sorted once. The pages' not-yet-understood items and list (b) questions are among them, except one question that stands only in a SPEC (particle-gluon's A2), sorted as a 262nd item. The SPECs' list (a) items that are words, labels or page form (PORT) are page text, not physics, and are not sorted (the author's standing order, msg_1389: no edit rounds before the first pass).
- **Sources read.** The register's rows with every `after_` column (after_answers3 included); the three object lists `library/LEDGER_GEOMETRY.json`, `library/LEDGER_GRANULARITY.json`, `library/LEDGER_COLLAPSE.json` (each row's status and register rows); every in-scope `SPEC.md` (the sections "The four lists" and "For the author", whole) and `OPEN_PROOFS.json` and `OBJECT_PROPERTIES.json` (by script); `plan/04_QUESTIONS_FOR_CHRIS.md`; `library/COLLAPSE_LIST_FOR_THE_AUTHOR.md` (head, questions 9 to 20); today's derivations: `docs/object-collapse/derive/DERIVE-ATTACH.md` (results, sections 10 and 11) with `docs/object-collapse/reviews/CHECK-ATTACH.md` (state line and premise audit), `docs/quark-down/derive/DERIVE-ROUTE-B-COUNTER.md` (state and result), `docs/collapse-decay/derive/DERIVE-OUTGOING-WHOLES.md` (state and headings), and `docs/geometry-where-when-what/derive/DERIVE-APART.md` (title and headings). The author's archives, both folders, searched with `git grep -i --no-index`; the catalog with `tools/catalog_search.py`. About 1.3 MB read in all, the large files by script and by section.
- **The classes.** (A) only what the author meant by his own words where the physics cannot tell the readings apart, or a scope or priority choice, and only after the archive search finds no answer. (B) every input on file. (C) waits on a named item: a property of one of the three objects, a question already on the Collapse list, an observation, a Mathlib gap, or another task. (D) already derived or proved in scratch: a card, a freeze, a placement, a review, a move, a re-pointing or a docstring is owed; split as D-write (Lean to write), D-place (proved; placement, review, move, kernel replay or re-pointing owed) and D-house (labels and docstrings only). Outside the four: the minimum-chain audit's NOT NEEDED, a library text edit, or nothing missing.
- **Today's derivations applied** (the register's last pass, ANSWERS-PASS-3 at 03:28 PST, predates DERIVE-ATTACH): see section 8.

## 1. Numbers per class and per page

**Per class** (distinct items; a row that waits on several pages is one item):

| Class | Items | Of which |
|---|---|---|
| (A) the author's | 0 | none new; five questions retired by his own words (section 2) |
| (B) derivable now | 18 | five tasks: B1 5, B2 4, B3 3, B4 3, B5 3 |
| (C) waiting on another item | 159 | SRC 29; FWD 17; OBS 14; OVL 10; A3M 6; ADM 5; APART 5; C27 4; MATHLIB 4; SEL 4; PROD 4; EPOCHS 3; XG 3; Y28 3; BP 3; G50 3; Q15 3; C30 3; G38 2; C35 2; PARTI 2; OCC 2; H1 2; G18 2; G46 2; Y66 2; G19 2; WEAK 2; LIBANCH 2; Y01 1; Y53 1; C18 1; C31 1; Y45 1; C41 1; G24 1; G45 1; WE 1; Y65 1; PUBLISH 1; AFTER-B2 1; Q12 1; C19 1 |
| (D) a proof to write | 79 | D-write 41, D-place 35, D-house 3 |
| outside the four classes | 6 | R430, R700, R712, R722, R774, R782 |
| **total** | **262** | 261 register rows and the gluon's A2 |

**Per page.** Two numbers in each cell: the page's own OPEN_PROOFS entries in that class, then (after the slash) the distinct register rows that wait on the page in that class. The gluon's A2 is added to particle-gluon's (C).

| Part | Page | (A) | (B) | (C) | (D) | outside | entries / rows |
|---|---|---|---|---|---|---|---|
| VI | build-particle-overview | 0/0 | 0/0 | 12/12 | 5/5 | 1/1 | 18 / 18 |
| VI | quark-up | 0/0 | 3/3 | 13/13 | 16/16 | 2/2 | 34 / 34 |
| VI | quark-down | 0/0 | 1/1 | 15/15 | 7/7 | 0/0 | 23 / 23 |
| VI | quark-strange | 0/0 | 0/0 | 12/12 | 4/4 | 0/0 | 16 / 16 |
| VI | quark-charm | 0/0 | 2/2 | 10/10 | 6/6 | 0/0 | 18 / 18 |
| VI | quark-bottom | 0/0 | 2/2 | 10/10 | 3/3 | 0/0 | 15 / 15 |
| VI | quark-top | 0/0 | 2/2 | 15/15 | 5/5 | 0/0 | 22 / 22 |
| VII | pattern-overview | 0/0 | 3/3 | 14/14 | 3/3 | 0/0 | 20 / 20 |
| VII | pattern-charge | 0/0 | 0/0 | 7/7 | 9/9 | 0/0 | 16 / 16 |
| VII | pattern-spin | 0/0 | 3/3 | 16/16 | 4/4 | 0/0 | 23 / 23 |
| VII | pattern-colour | 0/0 | 1/1 | 7/7 | 6/6 | 0/0 | 14 / 14 |
| VII | pattern-flavour | 0/0 | 1/1 | 8/8 | 11/11 | 0/0 | 20 / 20 |
| VII | pattern-inertia | 0/0 | 2/2 | 14/14 | 8/8 | 1/1 | 25 / 25 |
| VII | pattern-gravitational-coupling | 0/0 | 0/0 | 11/10 | 2/2 | 2/2 | 15 / 14 |
| VII | pattern-charge-coupling | 0/0 | 0/0 | 9/9 | 8/8 | 0/0 | 17 / 17 |
| VII | particle-electron | 0/0 | 0/0 | 25/21 | 6/6 | 0/0 | 31 / 27 |
| VII | particle-photon | 0/0 | 0/0 | 26/25 | 7/7 | 0/0 | 33 / 32 |
| VII | particle-muon | 0/0 | 1/1 | 23/20 | 7/6 | 0/0 | 31 / 27 |
| VII | particle-tau | 0/0 | 1/1 | 28/26 | 7/7 | 0/0 | 36 / 34 |
| VII | particle-electron-neutrino | 0/0 | 3/3 | 23/23 | 6/6 | 0/0 | 32 / 32 |
| VII | particle-muon-neutrino | 0/0 | 3/3 | 23/21 | 5/5 | 0/0 | 31 / 29 |
| VII | particle-tau-neutrino | 0/0 | 2/2 | 22/22 | 3/3 | 0/0 | 27 / 27 |
| VII | particle-gluon | 0/0 | 0/0 | 26/26 | 5/5 | 0/0 | 31 / 31 |
| VII | particle-w | 0/0 | 1/1 | 29/26 | 10/9 | 0/0 | 40 / 36 |
| VII | particle-z | 0/0 | 1/1 | 18/17 | 2/2 | 0/0 | 21 / 20 |
| VII | particle-higgs | 0/0 | 3/3 | 28/25 | 9/9 | 0/0 | 40 / 37 |
| VIII | bsm-pattern | 0/0 | 3/3 | 16/16 | 7/6 | 0/0 | 26 / 25 |
| VIII | bsm-new-particles | 0/0 | 0/0 | 10/11 | 8/8 | 0/0 | 18 / 19 |
| | **all 28 pages** | 0 | 38 | 470 | 179 | 6 | 693 entries |

What the numbers say, for msg_1494: of the 28 pages' 693 entries, 470 wait on another item, and the largest groups of those wait on pieces of the three objects that are not yet understood (section 9), on observations, or on questions already on the Collapse list. The answer to the author's question is "both", with a third reason: the quark and particle items are mostly derivations, proofs and observations, and the few that touch his decisions were routed to the Collapse list (questions 12, 14, 15 and 19 bear here) or are answered by his own words (section 2).

## 2. (A) The author's: none new

No item of these pages is, today, a question of what the author meant where the physics cannot tell the readings apart, or a scope or priority choice that his words on file leave open. Each question the pages had listed for him was searched in both archives and in the catalog, and each has an answer on file. On every one of them his answer is of one kind: the author (30 November 2026, msg_937, asked to choose between two readings of his own hunch): "We don't get to make this decision. It's what the math and observations tell us." And the author (6 December 2026, msg_1446): "Yes, and we don't get to answer questions like this. We assume possibilities exist unless we can prove they can't." Earlier: msg_418 ("We don't get to make an decisions. The math decides."), msg_612 ("we don't get to choose"), msg_704 ("These are decisions we don't get to make.").

**The questions retired, each with its answer on file** (the project manager may confirm each with the author before marking `plan/04_QUESTIONS_FOR_CHRIS.md`; this triage changes no file but its own):

1. **A5, the spin sixths** (quark-up to quark-top list (b), pattern-spin's list (b); rows R711, R451, R457). The same two options were put to him on 30 November in their earlier form ("are the quarks thirds of one whole wave that carries the particle's spin, or does each quark carry its own spin wave?"); the author (msg_901): "Let's go with what the math supports". After his "1/6 spin" (msg_927) he wrote (msg_928): "For the remaining part, ask yourself what do we know to be true for sure, what do we know to be false? Whatever is left, must be true (but look for the most elegant solution - the most elegant solution is almost always right)." So both readings are carried and derived (msg_1446), and the census's parity of wholes is the constraint that tests them: task **B1**. It returns to him only if B1 leaves both readings standing with the same consequences; then it is truly his (what he meant by "1/6 spin"), and B1 writes it in full.  Searched: "sixth|1/6|groups of three|thee together|what the math supports|spin units|whole-number spin" in both archives: msg_901, msg_927, msg_928. Catalog: searched "spin sixths each quark own turn phase or share of one spin wave"; nearest: MSG:928, MSG:901, MSG:927.
2. **A7, what small is** (nine pages' list (b); rows R668, R698, R461). The author (msg_864, 30 November 2026): "Any measurement is reall relative. There's nothing fundamental about what small is. So, we need an anchor to say "what small is, which is what everything is based off of." Whatever the vibrations is our "minimum size"." The author (msg_1385, 5 December 2026): "Honestly, I'm not sure. ... I'm not sure if we have a fundametal unit or floor for distance." The author (msg_1483, 6 December 2026): "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference. ... The point is that it's a minimum distance in x,x,y and t, not x,y,z." So what small is is Granularity's least distance in space and time, a property to derive (entry 2.7 read literally; DERIVE-EPSILON-FLOOR and DERIVE-WINDOW-T carry the floor and the window, not the least distance) with its value an anchor, not a choice of his; every length stays a ratio meanwhile, the default every SPEC already follows. Class (C), key G45.  Searched: "what small is|minimum size|fundamental anchor|fundamental unit|floor for distance|minimum distance|minium distance": msg_864, msg_872, msg_1089, msg_1384, msg_1385, msg_1483. Catalog: searched "what small is registered vibration minimum distance granularity"; nearest: MSG:864, MSG:1384, MSG:1385.
3. **A2, a distance in M3,1 between the quarks inside one particle** (particle-gluon list (b)). His words on file (HINTs): the author (msg_886, 30 November 2026): "Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1"; the author (msg_962, 1 December 2026): "Quarks would be standing waves, and the particles would be because of overlaps between the quarks." and "the strong nuclear force acts on a particle. So, logic follows that it has act on the overlap in a particle." The two are read together, not chosen between (msg_937, msg_1446): the gluon page already carries both readings; the reading with a distance waits on X-21 (what 'apart' is) and on how an internal wave depends on place in M3,1 (Geometry row Y22). Class (C), key APART.  Searched: "gluon|between the quarks|inside (a|one) particle|same location in m3|exchang|carrier|apart": msg_683, msg_886, msg_887, msg_962, msg_1470. Catalog: searched "is there a distance in M3,1 between the quarks inside one particle"; nearest: MSG:962, MSG:887, MSG:886.
4. **A4, the wave's motion in M3,1 between collapses: derived or anchored** (particle-photon list (b); rows R037, R681). The author (msg_75, 13 November 2026), of particles taking all possible paths: "It's not going to be derived. Instead, it will be anchored on observations and it can be used to help contruct Geometry, Granularity and Collapse." and "all derivations need to be anchored to an anchanor"; the author (msg_846): "I think we can anchor it on observations, such as that particles take all possible paths."; the author (msg_1467, 6 December 2026): "I really feel like we just need to see, and accept what the observations are. These observations are anchors, and constraints on the physics and math." A wave's free motion between collapses is what the all-paths picture carries, so it is anchored on observations, and derived where the mathematics reaches (DERIVE-SHIFT-OVERLAP's step phase where the clocks agree across the step). What is owed is naming the anchoring observations and reading them at source. Class (C), key C27. This is the project manager's reading of three messages that do not name free spreading in so many words; if the author reads them otherwise, A4 returns to him as it stands in `04_QUESTIONS_FOR_CHRIS.md`.  Searched: "dispersion|wave law|between collapses|freely spread|all possible paths|anchored on observ|anchors, and constraints": msg_75, msg_846, msg_935, msg_1382, msg_1452, msg_1467. Catalog: searched "the wave's motion in M3,1 between collapses derived or anchored on observations"; nearest: MSG:75, MSG:87, MSG:846.
5. **A11, each particle an instance of one general construction** (build-particle-overview list (b); rows R441, R709, R461). The author (4 December 2026, THEORY_COMMON section 4): "The case specific lean proof can ONLY use a generic lean proof and show that this is a valid example of the proof. All physics must be CLEARLY shown to be a specific worked examples of a general phyics derivation." That is reading (a): one general construction, `build_particle`, each particle its instance. Class (C), key XG (build_particle waits on X-g, the Forms and the admission). Catalog: searched "each particle an instance of one general construction build_particle"; nearest: `BuildParticleOverview.build_particle` (draft, with sorry), MSG:950.

Also closed, no class (nothing owed as physics): **B3** (the hold on particles), marked ANSWERED in `04_QUESTIONS_FOR_CHRIS.md` (msg_1427, msg_1428); **P1** of pattern-charge (its two toy yields), answered by the author (msg_1450): "It doesn't need to be recomputed at full precision. Only load bearing calculations need full precision. For this calculation, we can choose (b), but just make a note that it is not computed at full precision." (pattern-charge's SPEC still lists P1 as open: a page fix for the controlling session.)

**Already with the author on the Collapse list, bearing here, not repeated:** question 12 (event numbers from the squared comparison: R803, and R608 through it); question 14 (carriage: R519, R520); question 15 (spectator identity: R487, R831, R872); question 19 (no drive between collapses: R487, with R037 beside it). **Set aside by his word, not asked again:** the weak mechanism (R693, R694; msg_1438: "sure. it can be set aside"); the Collapse's workings (registry 2.1); the worked examples of every page's list (d), out until the theory is complete (his words of 3 December 2026), then his yes by name for each (R703).

## 3. (B) Derivable now: five tasks

Each task is a derivation (template T1) with its independent check (T2), in the general case (`PROOF_GATE.md` G1 to G10), with the premise table and law list `PREMISE_RULE.md` asks for. None is general relativity's merge step; B2 touches Part I's clock and is Claude's; B3 is pure mathematics (Codex's under the division, after 10 December; a Claude agent before).

### B1. ASSOCIATIONS ACROSS SPACES: the spin sixths, the parity of wholes and the cross block

- **Pages:** pattern-spin, quark-up, quark-down, pattern-overview, bsm-pattern.
- **Items (5):** R711 A5-SPIN-SIXTHS (the question A5: answered on file as a method (msg_901, msg_928, msg_937, msg_1446); the two readings are derived, not chosen); R451 THIRD-ROOT (the arithmetic of reading (a): e^{i pi N/3} in {1,-1} iff 3 | N); R457 R-BN (R-BN: what ties the number of shares to the parity of J (288 and 282 on the census)); R744 CROSS-ASSOC (whether a nonzero cross block carries any listed association across spaces); R740 CROSS-TERM (whether a cross block of the pairing (OV-0) at a fixed total is the term joining two spaces' readings).
- **Inputs on file:** The author's words, each a HINT: msg_927 ("every particle made of three parts has a half-number spin / this implies 1/6 spin"; "The spin 1/6 parts can only exist in groups of three."), msg_928 ("ask yourself what do we know to be true for sure, what do we know to be false? Whatever is left, must be true (but look for the most elegant solution"), msg_901 ("Let's go with what the math supports"), msg_937 and msg_1446 (the method). On file: `whole_wave_no_separate_up_spin`, `share_carries_iff`, `coherent_thirds` (Quarks/Up/Spin), GRN-46 (prose for reading (a)), `parity_joint_strict` (R440, PROVED, REVIEW PENDING), the pairing's definition OV-0 with cross blocks (DERIVE-OVERLAP, checked and fixed), the census editions 3 to 5 (288 two-share wholes with whole J, 282 three-share wholes with half-odd J), pattern-spin n1 and n5, Granularity G16, A3.1.
- **The question it must answer:** For each of three structures, (a) each share's own turn-phase with the phases multiplying, (b) shares of one spin wave of the whole, (c) a nonzero cross block of the pairing between two internal spaces at a fixed total amount of energy (A3.1), which of the listed associations (two-share wholes with whole J and three-share wholes with half-odd J; every fractional charge with j = 1/2; |Q| = 2 with half-integer j) does it derive, which does it only allow, and is it excluded by the mathematics or by the census used as a constraint? General case: N shares, every whole, every pair of spaces. If (a) and (b) both survive with the same consequences, that alone is a question for the author (what he meant by '1/6 spin'), written then with the derivation's result.

### B2. THE CLOCK OF AN INTERNAL WAVE (Part I's clock carried into the internal spaces)

- **Pages:** pattern-colour, pattern-flavour, the three neutrino pages, quark-up, quark-charm, particle-muon, particle-tau, particle-w, particle-z, particle-higgs.
- **Items (4):** R097 WHOLE-CLOCK (a3 DERIVE-CLOCK: every internal wave of a whole keeps f at its place (f/gamma in motion)); R468 MOVING-READ (the readings of an internal wave for an observer in any motion, by substitution after R097); R705 QUARK-CLOCK-INPUTS (the up's clock inputs (IP3's k, N, h, R-C-CLOCK) as instances of Part I's clock, or the exact difference); R690 D-5-SURVIVAL (D-5: S(integral of f/gamma) at each share's place, a candidate composition).
- **Inputs on file:** A3.2; `moving_observer_reads` (General/Motion.lean), `bridge_between_two_places` (General/Scale.lean), `clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean); C3 (frozen: the clock is the whole's, not the Form's or the event's; Geometry Y15 DERIVED; DERIVE-INERTIA-A1); Document 6 3.5; collapse-decay D-1 (`survival_product`, PROVED, REVIEW PENDING); IP3's inputs in quark-up; MX-P05, MX-P06 as named hypotheses; the author's msg_886 (HINT: "Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1"). CS-P11 (special relativity at a place, R113) stays an IMPORT inside moving_observer_reads and is named, not used as settled.
- **The question it must answer:** Does A3.2 with moving_observer_reads give, for every whole, every internal space and every observer, that each internal wave keeps time at the clock rate f of its place (f/gamma for a whole in motion) (DT-5, row a3)? If so, give by substitution (i) the readings of an internal wave (energy, turning, charge, phase) for an observer in any motion (K_Q 3.12, K_F c5), (ii) the up's clock inputs (IP3's k, the supplied N and h, R-C-CLOCK) as instances or the exact difference, (iii) D-5, the survival S(integral of f/gamma) with each share taken at its place, as a composition. Say exactly where it stops if it does.

### B3. QUARK GENERAL STATEMENTS TO DERIVE BEFORE THEIR CARDS (pure mathematics)

- **Pages:** quark-bottom, quark-top.
- **Items (3):** R732 WIDEN-CODING (WIDEN-CODING: the rewritten general statement, column-sum map and rank-nullity); R735 SIGN-INVERSION-ALL (SIGN-INVERSION-ALL: inversion exactly when det K != 0 for every finite set of rates and bins); R734 BOTTOM-COVER-CHECK (whether each of the up's 3.5 statements covers the fifth-mode share).
- **Inputs on file:** The re-gate's rewrites (reviews/PRE-PROOF-GATE-W2, rows R732 and R735: REWRITE); quark-bottom SPEC c-cards; III-27's yield formula; the up's 3.5 statements (quark-up SPEC); rank-nullity over R (Mathlib). The physical reading (which modes carry which labels, AS-P11) stays UNTRACED and is not used.
- **The question it must answer:** State and derive, in the general case, (i) WIDEN-CODING for every N classified columns and every real coding matrix whose column sums are 1/2 (the codings form an affine family; its dimension), (ii) SIGN-INVERSION-ALL: for every finite sets of rates and bins and every response K (any background, exposure L != 0) the readings determine the rates exactly when det K != 0, and two different rate sets give the same readings otherwise; (iii) statement by statement, whether each of the up's 3.5 statements covers the fifth-mode share, naming the general statement each case is an instance of.

### B4. STATEMENTS OWED BY T1 ON THE STORES OF A WHOLE (inertia and spin)

- **Pages:** pattern-inertia, particle-higgs, pattern-spin.
- **Items (3):** R501 INERTIA-ADMITTED (inertia c1: part (iv)'s statement owed by T1 (a3); parts (i) to (iii) are ready cards); R771 INERTIA-C2 (inertia c2 waits on c1's statement (R501) and its own T1 for N's form, naming the clock nu_I is read on); R755 SPIN-C2 (spin c2: T1 checks whether it is allocation_freedom applied to each whole (then no new proof)).
- **Inputs on file:** space-inertia 3.8 (c1 per space); the standing-wave axiom with s = hbar; `circle_closings`; the census inertia readings (edition 5); `sum_fixes_no_part` (R777) and `allocation_freedom`; `whole_difference_split`; pattern-inertia cards c1, c2; after_body_clock (nu_I is read on the whole's clock, C3; on a clock of rate f every energy reads fE and every action is unchanged, `modal_totals_kept` (ii)); after_floor and after_action_edge.
- **The question it must answer:** (i) State part (iv) of inertia_admitted_image (c1) on D-SPACE, both readings of K-I.1 (the common phase and the time return); (ii) give c2's set N of frequency scales nu_I at which every census reading meets the admitted image, in exact form on the time return, naming the clock on which nu_I is read; (iii) decide whether pattern-spin c2 is allocation_freedom (sum_fixes_no_part) applied to each whole, in which case it is a call and no new proof.

### B5. PREMISE IDENTIFICATIONS BY SUBSTITUTION (after DERIVE-OUTGOING-WHOLES and DERIVE-ATTACH)

- **Pages:** quark-up, pattern-overview, bsm-pattern.
- **Items (3):** R713 OPL-0102 (OPL-0102 (Delta B = 0 on every admitted outcome) against B0 with SIGNED-B named); R741 HISTORY-ALLOWED (every coordinate of a whole's history in its space's allowed set: by substitution of GEO-X-11 on the Form-waves reading; the admitted-set reading stays with ADM); R830 OPL-0107 (OPL-0107 (each forward share +1/3, reversed -1/3): is it BN-E15 read through net_counts, one premise not two).
- **Inputs on file:** B0, the balance of every reading A3 keeps on every outcome of positive odds (DERIVE-OUTGOING-WHOLES O2 (i), (ii), checked; DERIVE-ATTACH B0 and AT-1, checked); `decay_totals_of_conservation`; A3 item 5 (AXIOM); ROLLS-OCCUR (OBSERVED for energy and momentum per event, msg_1457); SIGNED-B (IMPORT); GEO-X-11 (the restriction, a DEFINITION); BN-E15 (IMPORT) and `net_counts`, `net_count_integrality` (quark-attributes).
- **The question it must answer:** (i) Is OPL-0102 (Delta B = 0 on every admitted outcome) B0's instance for the signed baryon number, with SIGNED-B the one named hypothesis left? (ii) On the reading where a space's allowed set is the Form's waves, does GEO-X-11 give 'every coordinate of a whole's history lies in its space's allowed set' by substitution (the admitted-set reading stays with TRIP-DOMAIN, R053)? (iii) Is OPL-0107 (each forward share carries +1/3 of baryon number, each reversed share -1/3) BN-E15 read through net_counts, one premise and not two? Each answer names what stays UNTRACED or IMPORT.

## 4. (C) Waiting on another item

Grouped by what each waits on, most items first. Each group's item is named with its home (Geometry, Granularity or Collapse row; register row; question; observation).

**SRC** (29 items, 23 pages). Waits on: an observation to read at its source with every printed digit, or a census or listing program to run (named per row)

- R746 CENSUS-ED45 [pat-overview, pat-spin, pat-flavour, bsm-pattern, bsm-new-particles]: census edition 5 tallies by program (files on disk).
- R762 PAGE-ARITHMETIC [pat-colour, pat-inertia, pat-grav-coupling, pat-charge-coupling, tau]: each page's printed arithmetic recomputed at full precision against its sources.
- R800 VIA-DAUGHTERS-LABELS [nu_mu, tau, w]: a census note (queue NU1).
- R810 CENSUS-J-PREMISES [w, z, gluon]: the census's J premise for the W, Z and gluon (next edition).
- R466 STEP-RELATION [q-up, pat-charge]: Millikan's drops read with the derivation (insight 72): the step relation Delta = kappa_Q s_Q.
- R747 ASSOC-REREAD [pat-overview, bsm-pattern]: associations re-read on the 1,196 census rows (files on disk).
- R759 PHOTON-ROUTE [pat-spin, photon]: the census routing of the photon's (and gluon's) spin cell (a generator change).
- R804 JOINT-ENDPOINT [nu_mu, nu_tau]: a reading of D_pi with no nu_mu assumption (ANDERHUB 1982, LENZ 1998); the closure rests on INV-STORE (A3M).
- R635 LIGHT-ENCOUNTERS [photon]: light's encounters with matter, each value read at its source.
- R659 GBC-POPULATION [bsm-pattern]: the roster's 41 names traced to census rows (a data trace on disk).
- R727 DELTA-SOURCES [q-down]: the Delta- extracts DN-G14 names (an operational hold on the UNI-09 packet).
- R731 CHARM-SAMPLES [q-charm]: LHCb PRL 111, 251801; BESIII PRL 116, 052001; the PDG 2024 charmed rows' primary sources.
- R768 FLAVOUR-RATE-SOURCES [pat-flavour]: the four meson rate entries read at the listing's printed values.
- R780 OBS-REST-ENERGY [pat-inertia]: a row of the library's observations file for the census rest-energy column.
- R781 FALL-COMPARISONS [pat-grav-coupling]: the distinct fall comparisons from gravity_tests.md with a stated criterion.
- R783 README-RECONCILE [pat-grav-coupling]: the census README's rows reconciled with counts_inertia.
- R785 BLOCK-2-10 [pat-grav-coupling]: the 2021 transition scans (data not on disk).
- R798 TAU-SINGLE-SIGN [tau]: a single-sign own-clock tau mean life at its source.
- R818 PHOTON-SOURCES [photon]: the photon page's observations at their sources.
- R819 MUON-SOURCES [muon]: the sources that read the muon's J (Garwin, Lederman and Weinrich 1957; Hughes et al. 1960).
- R820 TAU-SOURCES [tau]: every tau line read again on the listing's PDF (on disk).
- R821 NUE-SOURCES [nu_e]: every nu_e listed value at its source.
- R822 NUMU-SOURCES [nu_mu]: CEN-0017, CEN-0018 by script; S066, S067, S008 on their PDF pages.
- R823 NUTAU-SOURCES [nu_tau]: S066, S067 values row by row; DAVIDSON 1991, BABU 1994.
- R824 GLUON-SOURCES [gluon]: TASSO's sentence; DELPHI, OPAL, CELLO, PLUTO spin analyses.
- R825 W-SOURCES [w]: the W listing read on the PDF itself.
- R826 Z-SOURCES [z]: the Z listing read on its pages.
- R827 HIGGS-SOURCES [higgs]: CEN-0007 and the Higgs summary table at every printed digit.
- R834 BSM-SEARCH-SOURCES [bsm-new-particles]: the search register read at source; each line a constraint until R738 and R739.

**FWD** (17 items, 25 pages). Waits on: the forward map: what an instrument registers of an internal wave (Geometry Y61 with Collapse C29; register R710 R-PROBE, R102)

- R710 R-PROBE [q-up, q-down, q-bottom, q-charm, q-top, pat-charge, electron, muon, tau, nu_e, nu_mu, nu_tau, w, z, higgs, bsm-pattern]: R-PROBE itself: how an outside probe registers an internal mode of a tagged whole (C29, Y61).
- R460 ANTI-REVERSAL [build-overview, q-up, q-down, q-strange, q-charm, q-bottom, q-top, pat-charge, pat-inertia, electron, muon, tau, gluon, w, z]: which reversal reading is the physical antiquark: readings with turn reading iJ fail admission (derived); the rest is read through a forward map from a conjugate's wave (Geometry Y40).
- R102 FORM-SELECT [build-overview, q-up, pat-overview, pat-spin, pat-inertia, electron, muon, tau, nu_e, nu_tau, gluon, w, z, higgs]: each NO-READING space's selection waits on its forward map (insight 13).
- R486 FORWARD-COLOUR [pat-overview, pat-colour, gluon]: the colour space's forward map (production and detection from the colour wave).
- R579 OPPOSITE-BIN [nu_e, nu_mu, nu_tau]: C10 waits on R499 (D, one line) and on P15(c), the electron's spin response used for a neutrino (R801).
- R580 NU-NUBAR [nu_e, nu_mu, nu_tau]: what tells a neutrino from an antineutrino; the author (30 November 2026): the mathematics and the observations decide.
- R801 NEUTRAL-SPIN-RESPONSE [nu_e, nu_mu, nu_tau]: P15(c): a neutral tag's spin response, through spin's forward map.
- R456 SHARES [q-bottom, q-top]: SHARES: whether a tagged part is a coherent share waits on R-PROBE (C29) with the definition of a share; no function of the whole reads the coefficients (G17).
- R530 CC2 [pat-overview, pat-charge-coupling]: the comparison between a laboratory instrument and the receiver wave.
- R758 SPIN-READOUT [pat-spin, w]: the readout premises: what an elastic yield registers of a spin wave.
- R769 TAG-PREP [pat-flavour, nu_e]: TAG-PREP: which preparation each tag makes.
- R443 ANCHOR-CONSTANTS [pat-overview]: only a rest energy could fix a constant, through K_I's forward equation.
- R529 CC3 [pat-charge-coupling]: a relation from g to the measured electric strength is a forward equation from K_E.
- R728 CONSTANT-READINGS [q-strange]: the physical tagged map for each constant's reading (R-PROBE).
- R742 FORWARD-FLAVOUR [pat-overview]: R-flavour: an instrument reading a flavour index.
- R743 FORWARD-GRAVITY [pat-overview]: R-gravity: an instrument reading K_G's coordinate.
- R756 DELTA-PP [pat-spin]: the Delta++ magnitude: R2 is the forward map on K_S.

**OBS** (14 items, 11 pages). Waits on: an observation that is not on file (no instrument reading of this kind exists in the files)

- R623 HALVES-THIRDS [bsm-pattern, bsm-new-particles]: a mode-resolved charge reading on an independently tagged proton (halves against thirds); AS-P11 UNTRACED.
- R761 COLOUR-READING [pat-colour, gluon]: a signed colour reading of a tagged whole; no instrument known.
- R491 COLOUR-EXCHANGE-DEF [gluon]: a definition of 'an independent colour exchange' tied to an observation of the kind CB2 (Y62).
- R513 INERTIA-CONSTANTS [pat-inertia]: the three named observations of K_I (circumference, a timed mode, an energy at a known height); none on file.
- R531 DO-10 [pat-charge-coupling]: an amplitude scan and centre response on one preparation; none on file.
- R655 TOPNESS [q-top]: no classified whole on file has T != 0.
- R760 OCCUPIED-ZERO [pat-colour]: a wave-energy or resolved-profile reading on a tagged neutral whole.
- R778 INERTIA-QUARTET [pat-inertia]: a measured quartet (e, W, C, I) on one prepared store.
- R779 NEUTRINO-REST [pat-inertia]: an absolute neutrino rest energy (only effective bounds on file).
- R784 GC-CONSTANTS [pat-grav-coupling]: the values of a_G, v_G, kappa_G, lambda_G; no observation reads K_G.
- R792 ELECTRON-K-SECOND [electron]: a second electron reading of the spin coefficient (through spin's forward map).
- R806 NUTAU-SECOND-DISTANCE [nu_tau]: a reading of the nu_tau-prepared wholes at a second distance.
- R809 GLUON-REST [gluon]: positive rest energy DERIVED for a gluon that is one whole with a colour wave; its value needs a rest-energy reading of a tagged colour carrier.
- R814 Z-INVISIBLE [z]: which neutral wholes make the Z's invisible share: no tag is read.

**OVL** (10 items, 17 pages). Waits on: the overlap as a quantity: the local factor from an internal state (Collapse C43), the pairing's law of change and Forms that depend on place (Geometry Y22), whether a collapse on an overlap emits a whole (Collapse C64), where each entry sits (Geometry Y48, d1, back in scope for the overlap's part: msg_1446 (2))

- R107 PAIRING [pat-spin, electron, photon, muon, tau, z, higgs]: the pairing is a definition on file (OV-0); its law of change and which pairing the Geometry has are not (msg_1446: possibilities exist unless proved not).
- R726 OFFSET-RECEIVER [q-down, q-strange, q-bottom, q-top]: DN-7's readout rederived through the offset of the centre of the density needs K_E's local factor (C43); EC-canonical IMPORT until then.
- R528 NEUTRAL-RESPONSE [pat-charge-coupling, nu_e, nu_mu]: a neutral whole's response needs Omega to differ between its parts (Y22, Y64).
- R802 MATTER-DRIVE [nu_e, nu_mu]: what matter along the path does to a tag: a drive's profile on K_F (Y22).
- R001 D1-REST [higgs]: particle-higgs n2 (the division among stores) waits on the overlap's placement of entries.
- R002 E3 [pat-charge-coupling]: the local factor from K_E's state (C43).
- R008 NO-WHOLE-FORCE [gluon]: the gluon's g1: whether a collapse on an overlap emits a whole (C64), with that force's local factor.
- R786 OP-G1 [pat-grav-coupling]: OP-G1: the connection of G to the overlaps.
- R808 C-LOOP [gluon]: the C-loop premise's trace to the Geometry and the Collapse.
- R833 NEUTRAL-LIGHT-OVERLAP [bsm-new-particles]: a whole of electric step 0 coupling to light: the overlap's data for an internal wave with light.

**A3M** (6 items, 12 pages). Waits on: A3-M: the momentum of a moving energy, for each store (Collapse C17; register R022); DERIVE-ENERGY-C3 section 5: A3's balances do not give it

- R022 MOMENTUM-DEF [build-overview, q-up, pat-inertia, photon, w, higgs]: the trace of Pi = sum E_a v_a / C^2 to the Collapse and Granularity.
- R702 EXPORT-M31 [build-overview, photon, higgs, nu_e, nu_tau, gluon]: the export's momentum reading waits on A3-M; Y45 and Y67 beside it.
- R113 SR-AT-PLACE [muon, nu_e, nu_mu, nu_tau, higgs]: SR-L19's hFE step is A3-M; LOCAL (UNTRACED) and BRIDGE (HINT) remain.
- R500 CARRIED-STORE [pat-flavour, nu_e, nu_mu, nu_tau]: H = gamma E_* for a carried store follows with A3-M per store; otherwise single-store readings decide.
- R504 INV-STORE [gluon, nu_mu]: INV-STORE is A3-M for each store.
- R805 ENCOUNTER-CLOSURE [nu_mu]: III-53's missing square: candidate ONE-LINE after INV-STORE.

**ADM** (5 items, 26 pages). Waits on: Granularity's admission on the five spaces C, F, I, G, E: which closed cycle the axiom compares (READ-TURN, G10), which waves make their own trips (TRIP-DOMAIN, G09), the admission itself (G11), which whole waves are admitted (G34) (register R045, R053)

- R053 TRIP-DOMAIN [q-up, q-down, q-strange, q-charm, q-bottom, q-top, pat-overview, pat-charge, pat-spin, pat-colour, pat-inertia, gluon, higgs, bsm-pattern, bsm-new-particles]: TRIP-DOMAIN (D-SPACE or D-JOINT); at the level of wholes TRIP-APART; an observation can decide (EP-12).
- R045 ADMISSION-5 [build-overview, pat-colour, pat-flavour, pat-inertia, pat-grav-coupling, pat-charge-coupling, electron, muon, tau, nu_e, nu_tau, gluon, w]: the admission on C, F, I, G, E (READ-TURN and TRIP-DOMAIN).
- R765 FLAVOUR-C3 [pat-flavour, electron, muon, tau, nu_e, nu_mu, nu_tau]: FLAVOUR-C3 needs the inertia store's admitted values (inertia c1, c2) and the admission on each space.
- R055 TURN-5 [pat-colour, gluon]: READ-TURN on five spaces; the basis of turns is each space's selector's.
- R829 EXOTIC-LINE [bsm-pattern]: the criterion is DERIVED (one whole exactly when a one-whole placement carrying its totals is admitted); applying it needs G34 and the absent channel packages (SRC).

**APART** (5 items, 10 pages). Waits on: X-21, what makes pieces 'apart' (separate wholes), with TRIP-APART: NOT FIXED; DERIVE-APART (checked and fixed) narrows it to within own histories and finds no further condition on file

- R442 OWNERSHIP [pat-overview, electron, w, higgs]: the division into parts is O1's classes; it waits on X-21 for a named arrangement.
- R661 OUTGOING-WHOLES [tau, nu_tau, w]: DAUGHTER-PARTITION and the sums DERIVED (O1, O2, DP); the incoming side DERIVED by DERIVE-ATTACH AT-1; left: X-21 and TRIP-APART.
- R512 OWNERSHIP-NAMED [pat-inertia, bsm-pattern]: the ownership map of a named whole: an instance of R442.
- Q-A2 A2 (gluon SPEC question) [gluon]: particle-gluon's question A2 (a distance in M3,1 between the shares of one whole): answered on file as a method (msg_937, msg_1446); both readings are carried; the distance reading waits on X-21 and on how an internal wave depends on place (Y22).
- R557 DAUGHTERS [q-strange]: the daughters' Geometry (Y51, X-21) and a transition that commutes with every turn (C19).

**C27** (4 items, 4 pages). Waits on: what carries a wave between collapses (Collapse C27): A4 is answered on file as an anchor on observations (msg_75, msg_846, msg_1467) but the anchoring observations are not yet named; the Collapse list's open questions 14 (carriage) and 19 (no drive) sit beside it

- R520 MICROSCOPE [q-up, q-down, pat-grav-coupling]: MICROSCOPE's eta values bound lambda_G once c4 (R519's derivation) says what a whole carrying a receiver does.
- R037 A4-MOTION [photon]: A4 answered on file as an anchor (msg_75, msg_846, msg_1467); the anchoring observations to be named and read at source.
- R519 RELEASE-STORE [pat-grav-coupling]: carriage of a K_G receiver (the Collapse list's question 14), and widening free_amount_constant_from_conservation to a carrier whose rest amount changes.
- R681 LIGHT-FORM [photon]: light's law of motion between collapses (A4's anchor; photon sources R818) and the trace of N9, N19.

**MATHLIB** (4 items, 3 pages). Waits on: a Mathlib gap: harmonic decomposition on the three-sphere (GAP 2 multiplicity, GAP 3 completeness, GAP 4 irreducibility), after R475

- R275 MEMBER-SPHERE [pat-overview, pat-spin]: GAP 2 and GAP 3 on S3, after R475.
- R470 SPIN-MULTIPLET [pat-spin]: GAP 4 (irreducibility, each projection once about every axis) with GAP 2.
- R754 SPIN-PAIR-BLOCK [pat-spin]: waits on R475, R275 and T1.
- R807 SPIN-GAP5 [gluon]: waits on R275 and the identification S_a = Saxis.

**SEL** (4 items, 8 pages). Waits on: each internal space's Form as its selector outputs it (Geometry Y07, Y08; register R102); today only K_Q is selected (sufficient, not unique), K_C in part

- R790 REVERSAL-PER-SPACE [electron, muon, tau, w]: AS-P03 to AS-P09 from the Geometry of each space.
- R505 NONNEG-BIND [photon, gluon, higgs]: NONNEG-BIND derived on FORMS (DERIVE-NONNEG-STORES); left: GEO-X-17's cross term, eta below S3's bounds, each Form's selection.
- R811 WZ-REST [w, z]: D_W, D_Z from their stores: the Forms (SEL), IN1, CC3, the allocation (C30); every step a GAP.
- R817 REFLECTION-SPACES [higgs]: the action of an outside reflection on each Form.

**PROD** (4 items, 9 pages). Waits on: production: which wholes leave a collapse, and with what odds, given the input whole (Collapse C62; register R738); the odds' form is settled (ODDS-1), the input's joint set is X-g

- R738 PRODUCTION-MAP [pat-overview, q-top, pat-charge, w, z, higgs, bsm-pattern, bsm-new-particles]: PRODUCTION-MAP itself: ODDS-1 over the outcomes whose input is the whole, on the whole's joint set (X-g).
- R799 DECAY-SHARES [tau, z, higgs]: each channel's share: the settled odds over the parent's separating options on its joint set.
- R739 DETECT-BOUND [pat-overview, bsm-new-particles]: a positive lower bound on detectable rates waits on the production map and each search's response (IMPORT).
- R832 CANDIDATE-OPTIONS [bsm-new-particles]: a candidate's separating options are the production map's outcomes with it as the input.

**EPOCHS** (3 items, 5 pages). Waits on: the opportunity rate on each internal space and the decay rates (Collapse C60, C32): a lifetime fixes only the product r p (rate_anchor); a second observation of a different product, or a derivation from the least step, decides

- R083 EPOCHS [muon, tau, w, higgs]: the length of one collapse step on each space.
- R789 SIGN-SURVIVAL [electron, muon, tau, w]: whether the survival of the two signs is equal (the decay maps).
- R813 W-FERMI [w]: the W's rest energy against the strength of slow decays: a lifetime fixes r p only.

**XG** (3 items, 21 pages). Waits on: X-g: one whole's history set on all seven spaces and its restriction to each (Collapse C25; Geometry Y26; register R436), and build_particle's joint GAP (R441)

- R436 X-G [build-overview, q-up, q-strange, q-bottom, q-top, pat-overview, pat-charge-coupling, electron, photon, muon, tau, nu_e, nu_mu, nu_tau, gluon, w, z, higgs, bsm-pattern, bsm-new-particles]: X-g itself: the history set of a whole (C25); candidate: registry 2.3 read formally (R025).
- R441 BUILD-PARTICLE [build-overview, q-charm, electron, photon, muon, tau, nu_e, nu_mu, nu_tau, gluon, w, z, higgs, bsm-pattern, bsm-new-particles]: build_particle's GAPs: X-g (joint), select_form on six spaces (SEL), admission on five (ADM).
- R788 ELECTRON-OPTIONS [electron, nu_tau]: the electron read as one whole on every space, with each space's Form and admission.

**Y28** (3 items, 4 pages). Waits on: the electric space's least return m and the share values from its Form, with the joint closing across the seven spaces (Geometry Y28; register R453, R454)

- R453 THIRDS-SIZE [q-up, q-down, q-top]: the sizes of the thirds from the joint closing, with m from the Geometry (AUDIT_C row 1: nothing on file derives them).
- R454 WHICH-M [q-down, q-bottom, q-top]: whether 3 divides m; the null searches agree with 3 not dividing m and do not decide.
- R733 RHO-ANCHOR [q-bottom]: rho closes alone exactly when m rho is whole (R454 decides); a J5 reading waits on R-PROBE.

**BP** (3 items, 18 pages). Waits on: build_particle (build-particle-overview c1, register R441), itself waiting on XG, SEL and ADM

- R709 QUARK-EXPORTS [q-up, q-down, q-strange, q-bottom, q-top, electron, photon, muon, tau, nu_e, nu_mu, nu_tau, gluon, w, z, higgs]: each flavour's Export as its substitution into build_particle.
- R461 QUARK-TABLE [build-overview, q-up, q-down, q-strange, q-charm, q-bottom, q-top]: Quarks.All.Table waits on c1 to c5 of all six flavours and on build_particle; lengths as ratios until G45.
- R699 STEP5-CALLS [build-overview]: calls at step 5 of c1; the chance premises and REGION-ACTION UNTRACED; the two Lean roots share no definitions for the general odds.

**G50** (3 items, 5 pages). Waits on: which winding a whole's spin wave occupies, and where a whole's J lies (Granularity G50; Geometry Y67)

- R812 BOSON-J-SECTOR [w, z, gluon]: which spin sector carries a boson's J = 1, or J across the motion on M3,1.
- R477 SPIN-WINDING [pat-spin, gluon]: which winding a whole occupies (k = B mod 2).
- R560 INTEGER-SPIN-PACKETS [pat-spin, photon]: constructions with positive action and which even winding each occupies.

**Q15** (3 items, 5 pages). Waits on: the Collapse list's open question 15, spectator identity (Collapse C21), already with the author; with C41 and C68 where flavour or lepton totals are meant

- R487 KEPT-READING [q-strange, q-charm, pat-charge-coupling]: each space's kept reading: K-WHOLE rests on SEPARATE (registry 2.5) and spectator identity (question 15); 'no drive between collapses' is question 19; the K_F part is C41 (via R608, and DERIVE-ATTACH AT-2 with D6).
- R831 OPL-0105 [bsm-pattern]: OPL-0105 DERIVED on named premises (F3, 'if'); left: the spectator identity (question 15) and P21.
- R872 LEPTON-KEPT [bsm-new-particles]: L1 DERIVED; L2 rests on SEPARATE (registry 2.5) and the spectator identity (question 15); C68.

**C30** (3 items, 7 pages). Waits on: how a whole's rest energy is allocated among its stores, and which modes it holds through a decay (Collapse C30); a reading of one store of a tagged whole apart from the others would decide

- R724 ALLOCATION [q-down, pat-spin, electron, muon, tau, nu_e]: DN-G10: the share's own rest amount inside the whole; a reading of a tagged whole's electric store apart.
- R757 STORES-ADDED-ONCE [pat-spin, tau]: G2/IP3: separate stores on one centre clock, each added in once (UNTRACED).
- R775 QUARK-NO-READING-KI [pat-inertia]: the twelve quark rows on K_I as NO-READING rest on ownership_map with the allocation.

**G38** (2 items, 1 pages). Waits on: what makes each amount of light whole; light's own pattern (Granularity G38)

- R050 LIGHT-WHOLE [photon]: what makes light's amount whole (A1 on its own cycle, K-X.7).
- R794 COLLINEAR-LIGHT [photon]: Granularity's admission and the Collapse's form for collinear light outcomes.

**C35** (2 items, 3 pages). Waits on: the form of the Collapse's outcome (N5, Collapse C35), set aside by the author's word until N5 is defined

- R072 N5 [muon, tau]: the form of the outcome; set aside until N5 is defined.
- R793 LIGHT-COLLAPSE [photon]: light's Collapse: absorber classes (X-24 NOT FIXED), M-10's zero pairing.

**PARTI** (2 items, 2 pages). Waits on: a Part I derivation (Document 6: the work step along a free path through an arrangement that changes, GAP-6; the walls of a held box, L10)

- R795 L10-R [photon, higgs]: L10: the walls of a held box.
- R090 WORK-MOVING [photon]: hwork of free_amount_rate (Document 6, 3.3 (iv): 'proof to come').

**OCC** (2 items, 7 pages). Waits on: OCCUPY: what an option is as a place of M3,1 (Granularity G57, OPT-PLACE, a definition owed), with C2 now the author's word (msg_1460) and C2-JOINT UNTRACED

- R099 OCCUPY [electron, photon, nu_e, nu_mu, nu_tau]: OCCUPY waits on OPT-PLACE (a definition owed).
- R692 ROLLS-OCCUR [w, higgs]: ROLLS-OCCUR anchored (msg_1457); left: the formal reading and the bins' 'occupied'.

**H1** (2 items, 3 pages). Waits on: the hold H1 (only the bodies and light hold energy; Collapse C38, Granularity G26; HOLD-P)

- R108 INVENTORY [photon, gluon, w]: DERIVE-INVENTORY on HOLD H1.
- R679 Q-6-LIGHT [photon]: an instance of X-2 (R108, on HOLD H1).

**G18** (2 items, 4 pages). Waits on: the admission of joint waves of copies, and why a kind's other exchange sector is empty (Granularity G18; Collapse C52 derived in part)

- R431 JOINT-COPIES [electron, photon, muon, tau]: the joint wave of two copies and its admission.
- R556 ONE-SECTOR [electron, photon, tau]: why the other exchange sector is empty for a kind; observed bounds w < 1/2 per kind read (constraints only).

**G46** (2 items, 4 pages). Waits on: Granularity's admissible fillings: which compositions of shares K_Q admits as wholes (Granularity G46)

- R455 SHARE-PREMISES [q-up, q-down, pat-charge, bsm-pattern]: H-ADD, DELTA-EXHAUST, ROLE-EXTENSION are one question of Granularity: which fillings K_Q admits.
- R828 FIVE-PART-CHARGE [bsm-pattern]: at five or more parts composition allows |Q| = 3; whether such a filling is admitted (G46), beside an observation.

**Y66** (2 items, 3 pages). Waits on: what marks a flavour sector on K_F, the heavy types' selection (Geometry Y66)

- R462 TYPE-EXTENSION [q-strange, q-charm, q-top]: TYPE-EXTENSION (IMPORT): the heavy types' values; which charmed and bottom wholes anchor them is an observation to name (SRC).
- R737 FLAVOUR-SECTOR [q-top]: what selects the top's flavour sector ('None of this calculation singles out a top flavour.', III-09).

**G19** (2 items, 4 pages). Waits on: S-POS: every modal action nonnegative (Granularity G19, OPL-0179 UNTRACED)

- R628 AOE-C2 [photon, gluon, higgs]: step (4)'s eigenvalue half is ONE-LINE (NN-5); the modal action's sign (S-POS) stays.
- R476 S-POS [pat-spin]: a source in the three objects for S-POS.

**WEAK** (2 items, 4 pages). Waits on: the weak mechanism, set aside by the author (msg_922; msg_1438: "sure. it can be set aside")

- R693 ODD-SHARE [nu_e, nu_mu, w, z]: ODD-SHARE, set aside with the weak mechanism.
- R694 WEAK-WHOLES [w, z]: whether a weak overlap gives any whole (C64), set aside.

**LIBANCH** (2 items, 9 pages). Waits on: lib-anchors c1, the regenerated register of the anchors (with G45 for AN-3)

- R698 INVENTORY-ANCHORS [build-overview, electron, nu_tau, gluon, higgs]: the edition's rows for AN-1's holder and AN-2; AN-3 waits on G45.
- R706 QUARK-CONSTANTS [q-up, q-down, q-charm, q-top]: the up's constants from the one register.

**Y01** (1 items, 7 pages). Waits on: the multiplier of one trip of a wave round its turn (Geometry Y01, DT-2: no object file defines it; the author, msg_1042: 'which we can prove with geometry')

- R426 TRIP-PHASE [pat-charge, electron, muon, tau, nu_e, nu_tau, w]: TRIP-PHASE: the Geometry's definition of a trip's multiplier.

**Y53** (1 items, 2 pages). Waits on: which reading carries each hadron number (Geometry Y53), behind it what a share is (R456)

- R459 GMN [build-overview, bsm-pattern]: whether Gell-Mann-Nishijima is a regularity of the joint preparation or a law (IMPORT; on the law list).

**C18** (1 items, 3 pages). Waits on: the spin part of angular momentum at a collapse (Collapse C18, DT-17)

- R478 SPIN-AM-COLLAPSE [pat-spin, z, higgs]: the spin part of angular momentum at a collapse (DT-17).

**C31** (1 items, 2 pages). Waits on: a store's clock and carriage (Collapse C31, part (gamma)); single-store readings or the Collapse decide

- R502 GAMMA-STORE [pat-inertia, higgs]: part (gamma): a store's action in its own time.

**Y45** (1 items, 1 pages). Waits on: S-I, the rulers' length form at an event (Geometry Y45, GEO-T-3 'To define'); the Collapse list's open question 18 beside it

- R577 S-I [photon]: what '3,1' carries (GEO-T-3, 'To define'); DERIVE-FOUR-DISTANCE and DERIVE-FORM-KEPT narrow it.

**C41** (1 items, 4 pages). Waits on: which signed readings of the flavour space a collapse changes, and which reading the neutral tag is (Collapse C41; P20 of DERIVE-KEPT-READINGS)

- R608 NEUTRAL-TURN [q-down, q-strange, pat-flavour, bsm-pattern]: A3 item 5 allows the turn exactly at Q = 0 and B = 0 (derived); left: which reading the tag is (P20).

**G24** (1 items, 1 pages). Waits on: whether whole units carry one clock factor and one own rate (Granularity G24; Geometry X-m NOT FIXED; EXT-CLOCK UNTRACED)

- R664 ONE-RATE [pat-grav-coupling]: ONE-RATE: A3 with the standing-wave axiom neither gives nor excludes it.

**G45** (1 items, 9 pages). Waits on: what small is: Granularity's least distance in space and time (registry 3.3, Granularity row G45; entry 2.7 read literally, msg_1483: "Granularity enforces a minium distance in m3"); lengths stay ratios meanwhile

- R668 THIRD-ANCHOR [q-down, q-strange, q-charm, electron, muon, tau, nu_e, nu_mu, nu_tau]: the question A7: answered on file as Granularity's least distance (msg_864, msg_1483), its value an anchor.

**WE** (1 items, 1 pages). Waits on: worked examples: out until the theory is complete, then the author's yes by name for each (his words of 3 December 2026: "My expectation is we will ONLY include specific toy calculations of worked examples once the thoery is completed.")

- R703 BPO-EXAMPLES [build-overview]: edition_one_constants and up_card, worked examples.

**Y65** (1 items, 1 pages). Waits on: how many indices of the flavour space are occupied in nature (Geometry Y65)

- R770 FLAVOUR-OCCUPIED [pat-flavour]: how many flavour indices are occupied.

**PUBLISH** (1 items, 1 pages). Waits on: publication after the documents are finished and uploaded (msg_1437: "let's wait until the documents we're writing are finished and all docs are uploaded here")

- R776 PARTICLEPATTERNS-PUBLISH [pat-inertia]: the census Lean's publication.

**AFTER-B2** (1 items, 2 pages). Waits on: the output of task B2 (D-5, the survival read on each share's clock), then the ring samples read at source

- R796 SHARE-IN-FLIGHT [muon, tau]: the share in flight: the stopped mu+ mean against the ring samples at equal own-clock age through D-5.

**Q12** (1 items, 2 pages). Waits on: the Collapse list's open question 12, event numbers from the squared comparison (Collapse C40), already with the author

- R803 MX-SQUARED [nu_e, nu_mu]: MX-P03, MX-P04: event numbers as squared comparisons.

**C19** (1 items, 1 pages). Waits on: a transition that intertwines the turns (Collapse C19)

- R816 INTERTWINE [higgs]: what the Collapse does on the spin space at a split.

Of the 29 SRC items, these sources are already on disk and can be read now by a data agent (a Claude data agent until 10 December, Codex after, under division 4a): R659, R746, R747, R759, R762 (its page inputs), R781, R783, R800, R810, R820 (the tau listing PDF in `census-ed2/raw/`), R822 and R823 (the S066 extraction; the S067 PDF is not on file). The rest need a source read at its publisher.

## 5. (D) A proof to write

**D-write: derived or proved in scratch; card, freeze or Lean to write (41).**

- R030 EMIT [gluon, w]: a call chain of proved statements; its chance premises are named (DERIVE-PATHS-ODDS 7.2); it applies once C64 holds.
- R264 C3-DOMAIN [bsm-pattern]: proved in scratch at attr-standing-waves C3; freeze and Lean at its holder.
- R432 PHYS-DERIV [pat-overview, pat-charge, pat-spin, pat-colour, pat-flavour, pat-inertia, pat-charge-coupling, electron, photon, muon, tau, gluon, w, higgs, bsm-pattern]: one physics derivation beside each proof of a minimum set (G9).
- R446 WHOLE-CHARGE-RANGE [bsm-pattern, bsm-new-particles]: proved in scratch and checked (GeneralBatch1 line 405); freeze, placement at quark-attributes c8, one review; its physical reading rests on H-ADD (UNTRACED).
- R447 DELTA-INVERSE [q-up, q-down]: card c2 (family_inverse_goal) with 0 < N; pseudo code on file; gate W1 GO.
- R474 TURN-SIGNS [higgs]: pure mathematics, gate W1 GO; its physical hypothesis INTERTWINE (C19) is named, not assumed.
- R475 LAPLACE-BELTRAMI [pat-spin]: size L; it is the first step of the Mathlib gap (a Laplace-Beltrami operator on S3).
- R481 COLOUR-CONE [pat-colour]: proved in scratch; freeze.
- R482 COLOUR-LINES [pat-colour]: proved in scratch; freeze.
- R483 COLOUR-ROWS [pat-colour]: proved in scratch; freeze.
- R484 TRIP-READINGS [pat-colour]: proved in scratch (CHECK-COLOUR-C6); freeze with c6 (iii).
- R494 TAG-SHARE [pat-flavour, nu_e, nu_mu, nu_tau]: card f1 with Omega != 0; gate W1 GO.
- R495 TIMING-INVARIANT [q-strange, q-charm, pat-flavour]: card f2; gate W1 GO.
- R498 CARRIED-CONVERSE [nu_e, nu_mu]: ONE-LINE: substitution of g into momentum_hamiltonian.
- R499 TIMELIKE [nu_e, nu_mu, nu_tau]: ONE-LINE by the limit V -> C; gate W2 GO.
- R524 REGISTERED-SECTOR [pat-charge-coupling]: derivation on file, checked and fixed; card re-gated GO.
- R675 EPS-FLOOR [photon]: card registration_floor_of_window WRITE (S); window and floor one statement (DERIVE-WINDOW-T).
- R691 RATE-ANCHOR [muon, tau, w]: proved in scratch; batch freeze (the Poisson instance of D-1; its Poisson number UNTRACED for a named parent).
- R695 DECEMBER [build-overview, nu_mu, nu_tau, gluon, w, higgs]: the binding of the construction's fixed inputs as Lean data (a sorry at line 363 of the draft); statement to freeze.
- R697 QCFIGE-TRACE [build-overview]: ONE-LINE by the minimum-chain audit (completeness of the modal expansion).
- R707 CAPACITY [q-up]: proved in scratch (AGREE); freeze and the instance as a call.
- R708 CHARGED-PRODUCTS-BOUND [q-up]: proved in scratch (AGREE); freeze; the instance at full precision (938.27208943(29) MeV).
- R714 NO-PART-READING [q-up]: proved in scratch (AGREE); freeze.
- R715 COHERENT [q-up]: proved in scratch (AGREE); freeze; coherent_thirds its instance.
- R716 SPACE-TEST [q-up]: proved in scratch; an instance of R264 (domain_tests_general): a call.
- R717 SAME-MODE [q-up]: proved in scratch; candidate instance of S-3 (QuadraticMap.map_sum).
- R723 ROUTE-B-COUNTER [q-down]: DERIVE-ROUTE-B-COUNTER checked and fixed; card re-gated GO; proved in scratch (FixR723.lean).
- R725 ATTACH [q-down]: DERIVE-ATTACH (checked, CHECK-ATTACH: 14 corrections to apply): ATTACH and PERSISTENCE DERIVED in the attachment and content forms (AT-1, AT-2, AT-5); card AT-1 WRITE; the word 'physically' not yet understood and on no result's chain.
- R729 FLOOR-EVERY-SET [q-charm]: ONE-LINE: the 'only if' half of R463 by substitution.
- R730 CONTINUUM-EVERY-Q [q-charm]: ONE-LINE: R463's realizable side with two or more modes.
- R736 T-ENDS-NAMED [q-top]: T-ENDS restated with RP premise 2 and the momentum balance as named hypotheses (IMPORT, A3-M named).
- R745 UNROUTED [pat-colour, pat-overview, pat-flavour, pat-grav-coupling, pat-charge-coupling, electron, muon, tau, w]: proved in scratch (CHECK-DRAFT-PATTERN-MATH: AGREE); freeze and placement.
- R748 FRACTIONAL-SIGNAL [pat-charge, bsm-new-particles]: its general form to write (S); gate W2 GO.
- R752 RATIO-UNDER-STEP [pat-charge]: ONE-LINE; compile and check the scratch statement.
- R766 FLAVOUR-INDEX-3353 [pat-flavour]: ONE-LINE (m = n + d with n >= 1 to model).
- R773 SE-SUM [pat-inertia]: pure mathematics; gate W2 GO.
- R777 SUM-FIXES-NO-PART [pat-inertia, bsm-pattern, bsm-new-particles]: proved in scratch (AGREE); freeze and placement.
- R791 ELECTRON-FREEZE [electron, muon, w]: proved in scratch; freeze, kernel replay, review.
- R797 ENERGY-CLOSED [tau, w]: proved in scratch (AGREE AFTER CORRECTION); freeze.
- R815 STORE-PAIRING-BOUND [higgs]: pure mathematics; gate W2 GO.
- R900 E1-READINGS [pat-charge-coupling]: its countable form proved in scratch (FREEZE-PREP-7); CHECK-FREEZE-7 and the merge to come.

**D-place: proved; placement, review, move, kernel replay or re-pointing owed (35).**

- R132 DECAY-TOTALS [q-up, pat-charge, muon, tau, w, z, higgs]: PROVED, REVIEW PENDING; ONE-LINE substitution (no card of its own); audit and freeze at collapse-decay.
- R168 FRZ:join_of_own_surface_and_registration_edge [photon]: PROVED, reviewed; placement.
- R214 HISTORY-TOTAL [nu_mu]: PROVED, reviewed; freeze and placement at its holder.
- R224 NO-OUTCOME [bsm-new-particles]: PROVED, REVIEW PENDING; placement and review.
- R255 SURVIVAL [muon, tau, w, z, higgs]: PROVED, REVIEW PENDING; placement and review (a reading in time waits on EPOCHS).
- R332 ABSENCE [electron]: proved in scratch; freeze on TotalsKept.weightedTotal, then placement.
- R402 REVIEWS-VEL [pat-charge, pat-flavour, pat-grav-coupling, pat-spin, tau]: one independent review each of three proved statements.
- R440 PARITY-JOINT [pat-overview]: PROVED, REVIEW PENDING.
- R449 NET-TRIALITY [q-down]: proved; re-point the callers.
- R452 KERNEL-REPLAY-Q [build-overview, q-up, q-down, q-strange, q-charm, q-bottom, q-top]: kernel replay of proved modules after c1 to c5.
- R463 MODAL-REALIZABLE [q-up, q-top, bsm-new-particles]: PROVED, REVIEW PENDING.
- R506 C3-PLACED [pat-inertia]: placed, not public: publication and one review.
- R509 INERTIA-MOVE [pat-inertia]: a move by the Lean writer, no proof change.
- R514 STORES-EVEN-REVIEW [pat-inertia]: publication and review; its question is R460's.
- R523 E1 [pat-charge-coupling]: statement (i) to (iv) frozen (round 6); the Lean writer's placement and a review.
- R525 STATIONARY-BRANCH [pat-charge-coupling]: PROVED, REVIEW PENDING.
- R527 CHARGE-COUPLING-REVIEW [pat-charge-coupling]: a review under G1 to G10 with kernel replay.
- R599 MIX-C1 [pat-flavour, nu_e]: PROVED, REVIEW PENDING.
- R606 MIX-C7 [nu_e]: PROVED, REVIEW PENDING.
- R627 AOE-C1 [photon, gluon, higgs, bsm-new-particles]: PROVED, REVIEW PENDING.
- R629 AOE-C3 [higgs]: PROVED, REVIEW PENDING; minimum-chain audit and freeze.
- R696 SEL-Q [build-overview]: derived in SELECTORS_v0.1; Lean to place.
- R701 GENERAL-MOVE [q-up, build-overview, q-down, q-strange, q-charm, q-bottom, q-top, electron, gluon, photon, higgs]: a move of 61 statements into general files, no new statement.
- R718 FREE-COLOUR [q-up]: DUPLICATE: cite the holder.
- R719 ANCHOR-COORDS [q-up]: DUPLICATE: cite the holder (lib-anchors c1 decides the move).
- R720 PLACEMENT-FLOOR [q-up]: DUPLICATE: a call of mode_floor_le_energy.
- R721 UP-REVERSALS [q-up]: DUPLICATE: cite AntiParityDecide's statements.
- R749 CHARGE-IMAGE [pat-charge]: DUPLICATE, candidate ONE-LINE: substitution into placed statements.
- R750 EMPTY-SUM [pat-charge]: DUPLICATE, candidate ONE-LINE.
- R751 ZERO-UNDER-STEP [pat-charge]: DUPLICATE, candidate ONE-LINE.
- R763 FLAVOUR-C1 [pat-flavour]: proved (ALREADY); PLACE 2.
- R764 FLAVOUR-C2 [pat-flavour]: proved (ALREADY); PLACE 2.
- R767 NEUTRINO-WINDOWS [pat-flavour, nu_e]: public; re-audit of Pilot.Closed.F_PREP_neutrino.
- R772 NUISANCE-RANK [pat-inertia]: proved (ALREADY); PLACE 1.
- R787 D2-STABLE-IFF [electron, photon, bsm-pattern, bsm-new-particles]: PROVED, REVIEW PENDING (first direction); the converse on OCCUPY.

**D-house: labels and docstrings only (3).**

- R450 ROSTER-DOCSTRINGS [bsm-pattern]: docstrings only (constraint checks on listed assignments).
- R704 QUARK-RELABEL [q-up, q-down, q-strange, q-charm, q-bottom, q-top]: labels only (CU-P11's whole-turn clause and C-LIFT as AXIOM).
- R753 CERT-DOCSTRINGS [pat-charge, pat-spin, pat-flavour, pat-inertia, pat-charge-coupling, photon, bsm-new-particles]: docstrings in the generators ('Instance of').

Note on R725 and R723: both rest on today's checked derivations. R725's card AT-1 is WRITE once the controlling session applies CHECK-ATTACH's 14 corrections and 2 narrowings (its state line: "seven statements AGREE AFTER CORRECTION; nothing DOES NOT AGREE"). R723's card was re-gated GO by CHECK-HOLD-P.

## 6. Outside the four classes (not owed as physics)

- R430 GF-RESTATE [pat-grav-coupling]: a restatement of the definitions file's G-1 rows (a library edit, not a proof); carried by force_on_every_carrier, free_path, clockStep_from_conservation.
- R700 BPO-CORRECTIONS [build-overview]: the minimum-chain audit: NOT NEEDED.
- R712 PULSE-APPROX [q-up]: the minimum-chain audit: NOT NEEDED (a SPECIFIC open leaf).
- R722 UP-DUPLICATES [q-up]: the audit cites the holders; nothing missing.
- R774 OWNER-CITATIONS [pat-inertia]: a citation pass on the claims page; no new proof.
- R782 ERFC-ENCLOSURE [pat-grav-coupling]: the minimum-chain audit: NOT NEEDED.

## 7. Every item, one line (register order)

| Row | Key | Class | Pages | Waits on, or task |
|---|---|---|---|---|
| R001 | D1-REST | (C) | 1 | OVL |
| R002 | E3 | (C) | 1 | OVL |
| R008 | NO-WHOLE-FORCE | (C) | 1 | OVL |
| R022 | MOMENTUM-DEF | (C) | 6 | A3M |
| R030 | EMIT | (D) | 2 | D-write |
| R037 | A4-MOTION | (C) | 1 | C27 |
| R045 | ADMISSION-5 | (C) | 13 | ADM |
| R050 | LIGHT-WHOLE | (C) | 1 | G38 |
| R053 | TRIP-DOMAIN | (C) | 15 | ADM |
| R055 | TURN-5 | (C) | 2 | ADM |
| R072 | N5 | (C) | 2 | C35 |
| R083 | EPOCHS | (C) | 4 | EPOCHS |
| R090 | WORK-MOVING | (C) | 1 | PARTI |
| R097 | WHOLE-CLOCK | (B) | 4 | B2 |
| R099 | OCCUPY | (C) | 5 | OCC |
| R102 | FORM-SELECT | (C) | 14 | FWD |
| R107 | PAIRING | (C) | 7 | OVL |
| R108 | INVENTORY | (C) | 3 | H1 |
| R113 | SR-AT-PLACE | (C) | 5 | A3M |
| R132 | DECAY-TOTALS | (D) | 7 | D-place |
| R168 | FRZ:join_of_own_surface_and_registration_edge | (D) | 1 | D-place |
| R214 | HISTORY-TOTAL | (D) | 1 | D-place |
| R224 | NO-OUTCOME | (D) | 1 | D-place |
| R255 | SURVIVAL | (D) | 5 | D-place |
| R264 | C3-DOMAIN | (D) | 1 | D-write |
| R275 | MEMBER-SPHERE | (C) | 2 | MATHLIB |
| R332 | ABSENCE | (D) | 1 | D-place |
| R402 | REVIEWS-VEL | (D) | 5 | D-place |
| R426 | TRIP-PHASE | (C) | 7 | Y01 |
| R430 | GF-RESTATE | outside | 1 | text |
| R431 | JOINT-COPIES | (C) | 4 | G18 |
| R432 | PHYS-DERIV | (D) | 15 | D-write |
| R436 | X-G | (C) | 20 | XG |
| R440 | PARITY-JOINT | (D) | 1 | D-place |
| R441 | BUILD-PARTICLE | (C) | 15 | XG |
| R442 | OWNERSHIP | (C) | 4 | APART |
| R443 | ANCHOR-CONSTANTS | (C) | 1 | FWD |
| R446 | WHOLE-CHARGE-RANGE | (D) | 2 | D-write |
| R447 | DELTA-INVERSE | (D) | 2 | D-write |
| R449 | NET-TRIALITY | (D) | 1 | D-place |
| R450 | ROSTER-DOCSTRINGS | (D) | 1 | D-house |
| R451 | THIRD-ROOT | (B) | 1 | B1 |
| R452 | KERNEL-REPLAY-Q | (D) | 7 | D-place |
| R453 | THIRDS-SIZE | (C) | 3 | Y28 |
| R454 | WHICH-M | (C) | 3 | Y28 |
| R455 | SHARE-PREMISES | (C) | 4 | G46 |
| R456 | SHARES | (C) | 2 | FWD |
| R457 | R-BN | (B) | 3 | B1 |
| R459 | GMN | (C) | 2 | Y53 |
| R460 | ANTI-REVERSAL | (C) | 15 | FWD |
| R461 | QUARK-TABLE | (C) | 7 | BP |
| R462 | TYPE-EXTENSION | (C) | 3 | Y66 |
| R463 | MODAL-REALIZABLE | (D) | 3 | D-place |
| R466 | STEP-RELATION | (C) | 2 | SRC |
| R468 | MOVING-READ | (B) | 3 | B2 |
| R470 | SPIN-MULTIPLET | (C) | 1 | MATHLIB |
| R474 | TURN-SIGNS | (D) | 1 | D-write |
| R475 | LAPLACE-BELTRAMI | (D) | 1 | D-write |
| R476 | S-POS | (C) | 1 | G19 |
| R477 | SPIN-WINDING | (C) | 2 | G50 |
| R478 | SPIN-AM-COLLAPSE | (C) | 3 | C18 |
| R481 | COLOUR-CONE | (D) | 1 | D-write |
| R482 | COLOUR-LINES | (D) | 1 | D-write |
| R483 | COLOUR-ROWS | (D) | 1 | D-write |
| R484 | TRIP-READINGS | (D) | 1 | D-write |
| R486 | FORWARD-COLOUR | (C) | 3 | FWD |
| R487 | KEPT-READING | (C) | 3 | Q15 |
| R491 | COLOUR-EXCHANGE-DEF | (C) | 1 | OBS |
| R494 | TAG-SHARE | (D) | 4 | D-write |
| R495 | TIMING-INVARIANT | (D) | 3 | D-write |
| R498 | CARRIED-CONVERSE | (D) | 2 | D-write |
| R499 | TIMELIKE | (D) | 3 | D-write |
| R500 | CARRIED-STORE | (C) | 4 | A3M |
| R501 | INERTIA-ADMITTED | (B) | 2 | B4 |
| R502 | GAMMA-STORE | (C) | 2 | C31 |
| R504 | INV-STORE | (C) | 2 | A3M |
| R505 | NONNEG-BIND | (C) | 3 | SEL |
| R506 | C3-PLACED | (D) | 1 | D-place |
| R509 | INERTIA-MOVE | (D) | 1 | D-place |
| R512 | OWNERSHIP-NAMED | (C) | 2 | APART |
| R513 | INERTIA-CONSTANTS | (C) | 1 | OBS |
| R514 | STORES-EVEN-REVIEW | (D) | 1 | D-place |
| R519 | RELEASE-STORE | (C) | 1 | C27 |
| R520 | MICROSCOPE | (C) | 3 | C27 |
| R523 | E1 | (D) | 1 | D-place |
| R524 | REGISTERED-SECTOR | (D) | 1 | D-write |
| R525 | STATIONARY-BRANCH | (D) | 1 | D-place |
| R527 | CHARGE-COUPLING-REVIEW | (D) | 1 | D-place |
| R528 | NEUTRAL-RESPONSE | (C) | 3 | OVL |
| R529 | CC3 | (C) | 1 | FWD |
| R530 | CC2 | (C) | 2 | FWD |
| R531 | DO-10 | (C) | 1 | OBS |
| R556 | ONE-SECTOR | (C) | 3 | G18 |
| R557 | DAUGHTERS | (C) | 1 | APART |
| R560 | INTEGER-SPIN-PACKETS | (C) | 2 | G50 |
| R577 | S-I | (C) | 1 | Y45 |
| R579 | OPPOSITE-BIN | (C) | 3 | FWD |
| R580 | NU-NUBAR | (C) | 3 | FWD |
| R599 | MIX-C1 | (D) | 2 | D-place |
| R606 | MIX-C7 | (D) | 1 | D-place |
| R608 | NEUTRAL-TURN | (C) | 4 | C41 |
| R623 | HALVES-THIRDS | (C) | 2 | OBS |
| R627 | AOE-C1 | (D) | 4 | D-place |
| R628 | AOE-C2 | (C) | 3 | G19 |
| R629 | AOE-C3 | (D) | 1 | D-place |
| R635 | LIGHT-ENCOUNTERS | (C) | 1 | SRC |
| R655 | TOPNESS | (C) | 1 | OBS |
| R659 | GBC-POPULATION | (C) | 1 | SRC |
| R661 | OUTGOING-WHOLES | (C) | 3 | APART |
| R664 | ONE-RATE | (C) | 1 | G24 |
| R668 | THIRD-ANCHOR | (C) | 9 | G45 |
| R675 | EPS-FLOOR | (D) | 1 | D-write |
| R679 | Q-6-LIGHT | (C) | 1 | H1 |
| R681 | LIGHT-FORM | (C) | 1 | C27 |
| R690 | D-5-SURVIVAL | (B) | 8 | B2 |
| R691 | RATE-ANCHOR | (D) | 3 | D-write |
| R692 | ROLLS-OCCUR | (C) | 2 | OCC |
| R693 | ODD-SHARE | (C) | 4 | WEAK |
| R694 | WEAK-WHOLES | (C) | 2 | WEAK |
| R695 | DECEMBER | (D) | 6 | D-write |
| R696 | SEL-Q | (D) | 1 | D-place |
| R697 | QCFIGE-TRACE | (D) | 1 | D-write |
| R698 | INVENTORY-ANCHORS | (C) | 5 | LIBANCH |
| R699 | STEP5-CALLS | (C) | 1 | BP |
| R700 | BPO-CORRECTIONS | outside | 1 | not needed |
| R701 | GENERAL-MOVE | (D) | 11 | D-place |
| R702 | EXPORT-M31 | (C) | 6 | A3M |
| R703 | BPO-EXAMPLES | (C) | 1 | WE |
| R704 | QUARK-RELABEL | (D) | 6 | D-house |
| R705 | QUARK-CLOCK-INPUTS | (B) | 2 | B2 |
| R706 | QUARK-CONSTANTS | (C) | 4 | LIBANCH |
| R707 | CAPACITY | (D) | 1 | D-write |
| R708 | CHARGED-PRODUCTS-BOUND | (D) | 1 | D-write |
| R709 | QUARK-EXPORTS | (C) | 16 | BP |
| R710 | R-PROBE | (C) | 16 | FWD |
| R711 | A5-SPIN-SIXTHS | (B) | 2 | B1 |
| R712 | PULSE-APPROX | outside | 1 | not needed |
| R713 | OPL-0102 | (B) | 1 | B5 |
| R714 | NO-PART-READING | (D) | 1 | D-write |
| R715 | COHERENT | (D) | 1 | D-write |
| R716 | SPACE-TEST | (D) | 1 | D-write |
| R717 | SAME-MODE | (D) | 1 | D-write |
| R718 | FREE-COLOUR | (D) | 1 | D-place |
| R719 | ANCHOR-COORDS | (D) | 1 | D-place |
| R720 | PLACEMENT-FLOOR | (D) | 1 | D-place |
| R721 | UP-REVERSALS | (D) | 1 | D-place |
| R722 | UP-DUPLICATES | outside | 1 | nothing owed |
| R723 | ROUTE-B-COUNTER | (D) | 1 | D-write |
| R724 | ALLOCATION | (C) | 6 | C30 |
| R725 | ATTACH | (D) | 1 | D-write |
| R726 | OFFSET-RECEIVER | (C) | 4 | OVL |
| R727 | DELTA-SOURCES | (C) | 1 | SRC |
| R728 | CONSTANT-READINGS | (C) | 1 | FWD |
| R729 | FLOOR-EVERY-SET | (D) | 1 | D-write |
| R730 | CONTINUUM-EVERY-Q | (D) | 1 | D-write |
| R731 | CHARM-SAMPLES | (C) | 1 | SRC |
| R732 | WIDEN-CODING | (B) | 1 | B3 |
| R733 | RHO-ANCHOR | (C) | 1 | Y28 |
| R734 | BOTTOM-COVER-CHECK | (B) | 2 | B3 |
| R735 | SIGN-INVERSION-ALL | (B) | 1 | B3 |
| R736 | T-ENDS-NAMED | (D) | 1 | D-write |
| R737 | FLAVOUR-SECTOR | (C) | 1 | Y66 |
| R738 | PRODUCTION-MAP | (C) | 8 | PROD |
| R739 | DETECT-BOUND | (C) | 2 | PROD |
| R740 | CROSS-TERM | (B) | 1 | B1 |
| R741 | HISTORY-ALLOWED | (B) | 1 | B5 |
| R742 | FORWARD-FLAVOUR | (C) | 1 | FWD |
| R743 | FORWARD-GRAVITY | (C) | 1 | FWD |
| R744 | CROSS-ASSOC | (B) | 2 | B1 |
| R745 | UNROUTED | (D) | 9 | D-write |
| R746 | CENSUS-ED45 | (C) | 5 | SRC |
| R747 | ASSOC-REREAD | (C) | 2 | SRC |
| R748 | FRACTIONAL-SIGNAL | (D) | 2 | D-write |
| R749 | CHARGE-IMAGE | (D) | 1 | D-place |
| R750 | EMPTY-SUM | (D) | 1 | D-place |
| R751 | ZERO-UNDER-STEP | (D) | 1 | D-place |
| R752 | RATIO-UNDER-STEP | (D) | 1 | D-write |
| R753 | CERT-DOCSTRINGS | (D) | 7 | D-house |
| R754 | SPIN-PAIR-BLOCK | (C) | 1 | MATHLIB |
| R755 | SPIN-C2 | (B) | 1 | B4 |
| R756 | DELTA-PP | (C) | 1 | FWD |
| R757 | STORES-ADDED-ONCE | (C) | 2 | C30 |
| R758 | SPIN-READOUT | (C) | 2 | FWD |
| R759 | PHOTON-ROUTE | (C) | 2 | SRC |
| R760 | OCCUPIED-ZERO | (C) | 1 | OBS |
| R761 | COLOUR-READING | (C) | 2 | OBS |
| R762 | PAGE-ARITHMETIC | (C) | 5 | SRC |
| R763 | FLAVOUR-C1 | (D) | 1 | D-place |
| R764 | FLAVOUR-C2 | (D) | 1 | D-place |
| R765 | FLAVOUR-C3 | (C) | 7 | ADM |
| R766 | FLAVOUR-INDEX-3353 | (D) | 1 | D-write |
| R767 | NEUTRINO-WINDOWS | (D) | 2 | D-place |
| R768 | FLAVOUR-RATE-SOURCES | (C) | 1 | SRC |
| R769 | TAG-PREP | (C) | 2 | FWD |
| R770 | FLAVOUR-OCCUPIED | (C) | 1 | Y65 |
| R771 | INERTIA-C2 | (B) | 2 | B4 |
| R772 | NUISANCE-RANK | (D) | 1 | D-place |
| R773 | SE-SUM | (D) | 1 | D-write |
| R774 | OWNER-CITATIONS | outside | 1 | text |
| R775 | QUARK-NO-READING-KI | (C) | 1 | C30 |
| R776 | PARTICLEPATTERNS-PUBLISH | (C) | 1 | PUBLISH |
| R777 | SUM-FIXES-NO-PART | (D) | 3 | D-write |
| R778 | INERTIA-QUARTET | (C) | 1 | OBS |
| R779 | NEUTRINO-REST | (C) | 1 | OBS |
| R780 | OBS-REST-ENERGY | (C) | 1 | SRC |
| R781 | FALL-COMPARISONS | (C) | 1 | SRC |
| R782 | ERFC-ENCLOSURE | outside | 1 | not needed |
| R783 | README-RECONCILE | (C) | 1 | SRC |
| R784 | GC-CONSTANTS | (C) | 1 | OBS |
| R785 | BLOCK-2-10 | (C) | 1 | SRC |
| R786 | OP-G1 | (C) | 1 | OVL |
| R787 | D2-STABLE-IFF | (D) | 4 | D-place |
| R788 | ELECTRON-OPTIONS | (C) | 2 | XG |
| R789 | SIGN-SURVIVAL | (C) | 4 | EPOCHS |
| R790 | REVERSAL-PER-SPACE | (C) | 4 | SEL |
| R791 | ELECTRON-FREEZE | (D) | 3 | D-write |
| R792 | ELECTRON-K-SECOND | (C) | 1 | OBS |
| R793 | LIGHT-COLLAPSE | (C) | 1 | C35 |
| R794 | COLLINEAR-LIGHT | (C) | 1 | G38 |
| R795 | L10-R | (C) | 2 | PARTI |
| R796 | SHARE-IN-FLIGHT | (C) | 2 | AFTER-B2 |
| R797 | ENERGY-CLOSED | (D) | 2 | D-write |
| R798 | TAU-SINGLE-SIGN | (C) | 1 | SRC |
| R799 | DECAY-SHARES | (C) | 3 | PROD |
| R800 | VIA-DAUGHTERS-LABELS | (C) | 3 | SRC |
| R801 | NEUTRAL-SPIN-RESPONSE | (C) | 3 | FWD |
| R802 | MATTER-DRIVE | (C) | 2 | OVL |
| R803 | MX-SQUARED | (C) | 2 | Q12 |
| R804 | JOINT-ENDPOINT | (C) | 2 | SRC |
| R805 | ENCOUNTER-CLOSURE | (C) | 1 | A3M |
| R806 | NUTAU-SECOND-DISTANCE | (C) | 1 | OBS |
| R807 | SPIN-GAP5 | (C) | 1 | MATHLIB |
| R808 | C-LOOP | (C) | 1 | OVL |
| R809 | GLUON-REST | (C) | 1 | OBS |
| R810 | CENSUS-J-PREMISES | (C) | 3 | SRC |
| R811 | WZ-REST | (C) | 2 | SEL |
| R812 | BOSON-J-SECTOR | (C) | 3 | G50 |
| R813 | W-FERMI | (C) | 1 | EPOCHS |
| R814 | Z-INVISIBLE | (C) | 1 | OBS |
| R815 | STORE-PAIRING-BOUND | (D) | 1 | D-write |
| R816 | INTERTWINE | (C) | 1 | C19 |
| R817 | REFLECTION-SPACES | (C) | 1 | SEL |
| R818 | PHOTON-SOURCES | (C) | 1 | SRC |
| R819 | MUON-SOURCES | (C) | 1 | SRC |
| R820 | TAU-SOURCES | (C) | 1 | SRC |
| R821 | NUE-SOURCES | (C) | 1 | SRC |
| R822 | NUMU-SOURCES | (C) | 1 | SRC |
| R823 | NUTAU-SOURCES | (C) | 1 | SRC |
| R824 | GLUON-SOURCES | (C) | 1 | SRC |
| R825 | W-SOURCES | (C) | 1 | SRC |
| R826 | Z-SOURCES | (C) | 1 | SRC |
| R827 | HIGGS-SOURCES | (C) | 1 | SRC |
| R828 | FIVE-PART-CHARGE | (C) | 1 | G46 |
| R829 | EXOTIC-LINE | (C) | 1 | ADM |
| R830 | OPL-0107 | (B) | 1 | B5 |
| R831 | OPL-0105 | (C) | 1 | Q15 |
| R832 | CANDIDATE-OPTIONS | (C) | 1 | PROD |
| R833 | NEUTRAL-LIGHT-OVERLAP | (C) | 1 | OVL |
| R834 | BSM-SEARCH-SOURCES | (C) | 1 | SRC |
| R872 | LEPTON-KEPT | (C) | 1 | Q15 |
| R900 | E1-READINGS | (D) | 1 | D-write |
| Q-A2 | A2 (gluon SPEC question) | (C) | 1 | APART |

## 8. Today's derivations, applied to these rows

- **DERIVE-ATTACH** (`docs/object-collapse/derive/`, checked by CHECK-ATTACH: the mathematics of AT-1 to AT-6 agrees, seven statements after correction, none against; corrections not yet applied). ATTACH and PERSISTENCE are DERIVED in the attachment and content forms from A3 per event (AXIOM) with registry 2.1 and 2.2 (AT-1, AT-2, AT-5); the word "physically" is not yet understood and no result rests on it. Effect here: quark-down 3.8 (QDN-P15) now stands on A3 per event with AT-2, so ATTACH, NORM-CHARGE and EXCL or NOLOSS are no longer UNTRACED premises there; quark-strange C9 is DERIVED for charge and baryon number, and for S on the Lambda channels it is NARROWED to R608 (S's total is not kept there: D6 with AT-2); R725 moves to (D); R661's incoming side is DERIVED and it waits on X-21 and TRIP-APART only; R487's K_F part goes with R608. The register does not carry this yet (its last pass predates the derivation): a task for the next register pass.
- **DERIVE-ROUTE-B-COUNTER** (`docs/quark-down/derive/`, checked and fixed): on H-ADD one reading at one position fixes both shares, for every N; the four Delta readings allow exactly the rational q_d strictly between -1 and 0; the proton's reading fixes the shares, not their number N. Effect here: R723 is (D) (card GO, proved in scratch); Geometry row Y28 and Granularity row G46 are narrowed, not closed: why the shares are thirds, and which fillings are wholes, still rest on H-ADD, NUCLEON-ADD and DN_exhaust (UNTRACED).
- **DERIVE-OUTGOING-WHOLES** (`docs/collapse-decay/derive/`, checked and fixed): DAUGHTER-PARTITION and the outgoing wholes' sums DERIVED (O1, O2, DP); no outcome separates the dimensions of one internal space (N1 to N3); a stable whole goes on its trips as one whole with odds one (T1). Effect here: R132 and R713's step are substitutions; R442's division into parts is O1's classes; R829's criterion is DERIVED; what stays is X-21 ('apart') and TRIP-APART (DERIVE-APART narrows 'apart' to within own histories and finds no further condition on file).

## 9. Fundamental gaps

Added on the project manager's word: the author, msg_1496: "our main goal right now is to ensure we're not sweeping under the rug a fundamental lack of understanding about a key peice of the physics"; msg_1497: do this for every section. Every NOT YET UNDERSTOOD item, and every UNTRACED premise that is load bearing, in the 28 pages and their derivations, gathered into the item of the three objects it belongs to.

**How 'how many rest on it' is measured** (by script from the files): the register rows named (in scope), the pages' OPEN_PROOFS entries those rows hold, the pages that wait, and the claims of the pages' `OBJECT_PROPERTIES.json` that name those rows in their `serves` field. Ranked by entries, then pages.

### 9.1 The ranking

| Rank | Gap | Register rows | Page entries | Pages | Claims served | Kind | Object |
|---|---|---|---|---|---|---|---|
| 1 | FORWARD | 27 | 95 | 27 | 110 | not understood (fundamental) | Geometry (Y61), Collapse (C29) |
| 2 | THE WHOLE (X-g) | 13 | 83 | 23 | 36 | not understood (fundamental) | Collapse (C25), Geometry (Y26) |
| 3 | THE ADMISSION ON FIVE SPACES | 6 | 53 | 28 | 79 | not understood (fundamental) | Granularity (G09, G10, G11, G34) |
| 4 | WHAT A QUARK IS | 19 | 36 | 11 | 41 | not understood (fundamental) | all three (Y28, Y53, Y60; G46, G17, G16; C29) |
| 5 | A3-M | 9 | 32 | 16 | 27 | not understood | Collapse (C17) |
| 6 | THE FORMS | 7 | 30 | 16 | 51 | not understood; waits on FORWARD | Geometry (Y07, Y08) |
| 7 | APART | 7 | 29 | 20 | 64 | not understood | Geometry (X-21), Granularity |
| 8 | THE OVERLAP | 13 | 29 | 18 | 19 | not understood | Geometry (Y22, Y48), Collapse (C43, C64) |
| 9 | THE STORES OF A WHOLE | 11 | 27 | 16 | 26 | not understood | Collapse (C30, C31) |
| 10 | WHAT SMALL IS | 4 | 25 | 15 | 5 | an anchor to register | Granularity (G45) |
| 11 | SPIN: PARITY, WINDING, WHERE J LIES | 10 | 24 | 14 | 8 | parity: missing step (B1); winding: not understood | Granularity (G16, G50), Geometry (Y67) |
| 12 | FLAVOUR | 9 | 22 | 14 | 27 | not understood (fundamental) | Geometry (Y66, Y65), Collapse (C41) |
| 13 | DECAY RATES | 6 | 19 | 6 | 12 | not understood | Collapse (C60, C32) |
| 14 | THE CLOCK OF AN INTERNAL WAVE | 4 | 17 | 12 | 18 | missing step (B2) | Geometry (Y16) |
| 15 | OCCUPY | 4 | 12 | 9 | 21 | missing step (a definition) | Granularity (G57) |
| 16 | EXCLUSION'S ORIGIN | 2 | 8 | 4 | 7 | not understood | Granularity (G18) |
| 17 | THE MULTIPLIER OF ONE TRIP | 1 | 7 | 7 | 9 | missing step (a definition) | Geometry (Y01) |
| 18 | WHAT CARRIES A WAVE BETWEEN COLLAPSES | 4 | 7 | 4 | 6 | an anchor to name | Collapse (C27) |
| 19 | THE COLLAPSE'S KEPT READINGS | 4 | 6 | 7 | 16 | Collapse-list questions | Collapse (C21, C40, C68) |
| 20 | THE WEAK MECHANISM | 2 | 6 | 4 | 7 | not understood; set aside by the author | Collapse (C55, C22, C64) |
| 21 | LIGHT'S WHOLE AMOUNTS AND S-POS | 4 | 6 | 4 | 5 | not understood | Granularity (G38, G19) |
| 22 | SPIN AT A COLLAPSE | 3 | 5 | 3 | 1 | not understood | Collapse (C18, C19) |
| 23 | A MATHLIB GAP | 4 | 5 | 3 | 2 | not physics | none |
| 24 | H1 | 2 | 4 | 3 | 2 | on hold | Collapse (C38), Granularity (G26) |
| 25 | THE FORM OF THE OUTCOME (N5) | 2 | 3 | 3 | 5 | set aside by the author | Collapse (C35) |

A row can rest on more than one gap, so the columns do not add up across gaps.

### 9.2 Each gap

**1. FORWARD.** Nothing on file says what an instrument registers of a wave on an internal space, except on the electric space K_Q.

- **How much rests on it:** 27 register rows (R102, R710, R456, R460, R486, R529, R530, R443, R728, R742, R743, R756, R758, R769, R801, R579, R580, R623, R724, R733, R760, R761, R784, R792, R513, R491, R812), holding 95 page entries on 27 pages; 110 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood.
- **What stops without it:** Selecting a Form on six spaces by observation; reading a quark's share in a tagged whole (R-PROBE); deciding which reversal is the physical antiparticle; fixing any constant of K_C, K_F, K_I, K_G, K_E; the census routes no observation to the colour, flavour and both coupling spaces (every cell NO-READING); on K_I a reading is the listing's reduction of a registration to a rest energy (IMPORT), and on K_S the J values are read with no forward map from the spin wave (27 of 109 through a comparison model).
- **A gap in one of the three objects:** Yes: the Geometry (row Y61, a forward map from an internal wave to a registration) and the Collapse (row C29, what a registration reads of an internal wave). Insight 13: "the one missing piece on every NO-READING space".

**2. THE WHOLE (X-g).** There is no mathematical construction of one particle as one standing wave on all seven internal spaces at once: its set of histories and its restriction to each space are not defined.

- **How much rests on it:** 13 register rows (R436, R441, R788, R738, R739, R799, R832, R709, R461, R703, R699, R741, R695), holding 83 page entries on 23 pages; 36 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood (the candidate on file, registry 2.3 read formally, R025, is not checked).
- **What stops without it:** build_particle, so no particle page is yet an instance of one general construction; every production map and decay share; the stability test of a candidate new particle; each page's export.
- **A gap in one of the three objects:** Yes: the Collapse (row C25, the history set of a whole), with the Geometry's restriction to each space (row Y26, DERIVED).

**3. THE ADMISSION ON FIVE SPACES.** Granularity's admission is not in mathematics on five of the seven internal spaces: which closed cycle the standing-wave axiom compares there (READ-TURN), and whether waves make their trips space by space or jointly (TRIP-DOMAIN), are not settled.

- **How much rests on it:** 6 register rows (R045, R053, R055, R441, R765, R829), holding 53 page entries on 28 pages; 79 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood; an observation can decide TRIP-DOMAIN (EP-12: a fractional charge whose opposite phase another space carries; the author, 30 November 2026: "The science can tell us").
- **What stops without it:** Which waves exist as particles on K_C, K_F, K_I, K_G, K_E; whether a lone third can exist alone (D-SPACE excludes it; D-JOINT allows it when the seven phases sum to whole); which listed lines are one whole.
- **A gap in one of the three objects:** Yes: Granularity (rows G09 TRIP-DOMAIN, G10 READ-TURN, G11, G34).

**4. WHAT A QUARK IS.** What a quark is, as a part of one whole wave, is not defined, and why its charge is a third is not derived.

- **How much rests on it:** 19 register rows (R456, R455, R453, R454, R733, R828, R446, R447, R723, R727, R459, R830, R623, R732, R711, R451, R457, R462, R737), holding 36 page entries on 11 pages; 41 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood. SHARES (a tagged part as a coherent share of one whole wave) is not derived and no function of the whole reads the shares' coefficients (`positive_subdivisions`); the values +2/3 and -1/3 are fixed on observations by two routes (SA-8: the nucleons and the Delta quartet, each the other's test), which physics item 10 allows for a constant, but through composition premises that are UNTRACED (H-ADD, NUCLEON-ADD, DN_exhaust) and IMPORT contents (uud, udd); the size of the thirds from the Geometry (the least return m and the joint closing) is not derived (AUDIT_C row 1). Today's ROUTE-B-COUNTER narrows it and does not close it.
- **What stops without it:** The quark pages' central statement beyond the anchored values: that a quark is a share of a whole, which compositions of shares are wholes, which modes carry which classified labels (AS-P11, UNTRACED), and what tells the heavy types from the light ones (TYPE-EXTENSION, IMPORT).
- **A gap in one of the three objects:** Yes, in all three: the Geometry (rows Y28 the least return and share values, Y53, Y60), Granularity (rows G46 the admissible fillings, G17 the coefficients, G16 the parity), the Collapse (row C29).

**5. A3-M.** The momentum of a moving energy, store by store, is not derived: A3's balances do not give it (DERIVE-ENERGY-C3 section 5, insight 14).

- **How much rests on it:** 9 register rows (R022, R113, R500, R504, R702, R726, R736, R804, R805), holding 32 page entries on 16 pages; 27 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood. Momentum in general is DERIVED from the Collapse and Granularity (row C16); its form for each store is not.
- **What stops without it:** Special relativity at one place from A3 (R113; CS-P11 stays an IMPORT inside `moving_observer_reads`); each store's invariant (INV-STORE); every endpoint constraint on a neutrino's rest energy; the export's momentum reading.
- **A gap in one of the three objects:** Yes: the Collapse (row C17).

**6. THE FORMS.** Only the electric space has a selected Form, and it is selected as sufficient, not unique; the spin, flavour, inertia and both coupling spaces have none, and the colour space has one in part.

- **How much rests on it:** 7 register rows (R102, R505, R790, R811, R817, R681, R055), holding 30 page entries on 16 pages; 51 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood, and it waits on FORWARD: a selector needs an observation read through a forward map. The electric Form's own premises (P1 to P6) are UNTRACED and why this Form is not derived (Geometry row Y07: "JUST IS candidate"); QUAD (every Form's action quadratic, the wave law) is not traced (row Y08).
- **What stops without it:** Every reading on those spaces is a reading of a candidate Form; the W's and the Z's rest energies (every step a GAP); the reversal on each space (AS-P03 to AS-P09, UNTRACED); the rest of NONNEG-BIND.
- **A gap in one of the three objects:** Yes: the Geometry (rows Y07, Y08).

**7. APART.** What makes two pieces separate wholes (X-21, with TRIP-APART) is not fixed.

- **How much rests on it:** 7 register rows (R661, R442, R512, R557, R796, Q-A2, R053), holding 29 page entries on 20 pages; 64 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood: DERIVE-APART (checked and fixed) puts the comparison within own histories and finds no further condition on file; the least separation of two daughters is Granularity's and is not computed.
- **What stops without it:** The ownership of energies among wholes, the daughters' Geometry, a decay's outgoing wholes for a named arrangement, the gluon's reading with a distance.
- **A gap in one of the three objects:** Yes: the Geometry (X-21) and Granularity (the least separation of passing options).

**8. THE OVERLAP.** The overlap as a quantity is not on file: what local factor an internal state sets in M3,1, how the pairing between spaces changes, and whether a collapse on an overlap emits a whole.

- **How much rests on it:** 13 register rows (R001, R002, R008, R107, R528, R726, R786, R802, R808, R833, Q-A2, R030, R694), holding 29 page entries on 18 pages; 19 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood. The pairing is DERIVED as a definition (OV-0); which pairing the Geometry has is not determined (msg_1446: possibilities exist unless proved not).
- **What stops without it:** The strong force inside a hadron and the gluon (C64); a neutral whole's electric response; G's link to the overlaps; where each entry sits (d1, back in scope for the overlap's part).
- **A gap in one of the three objects:** Yes: the Geometry (rows Y22, Y48) and the Collapse (rows C43, C64).

**9. THE STORES OF A WHOLE.** No particle's rest energy is computed from its stores: how a whole's rest energy divides among its stores on the seven spaces is left free by every reading of the whole, and which stores a whole owns waits on X-21.

- **How much rests on it:** 11 register rows (R442, R512, R724, R757, R775, R811, R502, R500, R755, R001, R809), holding 27 page entries on 16 pages; 26 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood; its mathematical half is DERIVED (`sum_fixes_no_part`: a sum fixes no part), and one reading of a single store of a tagged whole would decide the rest.
- **What stops without it:** Every rest energy of a quark (DN-G10), of the W and the Z, the Higgs's division among stores, the twelve quark rows on K_I.
- **A gap in one of the three objects:** Yes: the Collapse (rows C30, C31), with the Geometry's ownership map (row Y49, DERIVED).

**10. WHAT SMALL IS.** The least length is not registered, so every internal length is a ratio.

- **How much rests on it:** 4 register rows (R668, R698, R461, R706), holding 25 page entries on 15 pages; 5 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** An anchor not yet registered: the concept is on file (msg_864, msg_1483: Granularity's least distance in space and time); its value is an anchor.
- **What stops without it:** Every absolute length of the quarks and leptons, and the six quarks' joint table.
- **A gap in one of the three objects:** Granularity (row G45).

**11. SPIN: PARITY, WINDING, WHERE J LIES.** Why two-share wholes have whole-number spin and three-share wholes half-number spin, which winding a spin wave occupies, and where a boson's spin lies, are not derived.

- **How much rests on it:** 10 register rows (R457, R711, R451, R744, R740, R477, R560, R812, R702, R759), holding 24 page entries on 14 pages; 8 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** The parity part is a missing step to derive now (task B1); the winding and where J lies are a piece of the physics not yet understood.
- **What stops without it:** The census's 288 and 282 wholes as consequences rather than constraints; the W's, Z's and gluon's J; the photon's spin cell.
- **A gap in one of the three objects:** Yes: Granularity (rows G16, G50) and the Geometry (row Y67).

**12. FLAVOUR.** Nothing on file selects a flavour sector, so the strange, charm, bottom and top are told from the down and the up only by a flavour index that nothing selects.

- **How much rests on it:** 9 register rows (R737, R462, R608, R770, R487, R831, R872, R802, R765), holding 22 page entries on 14 pages; 27 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood. III-09: "None of this calculation singles out a top flavour." What turns a neutral meson into its partner (its rate is zero as built), how many flavour indices are occupied, and which reading the neutral tag is, are not understood.
- **What stops without it:** Telling the six quarks apart beyond electric charge (the up, charm and top carry +2/3 and the down, strange and bottom -1/3, the heavy ones by TYPE-EXTENSION, IMPORT); K0 and B0 mixing; the number of families; which signed totals a collapse keeps in weak channels.
- **A gap in one of the three objects:** Yes: the Geometry (rows Y66 what marks a flavour sector, Y65 how many are occupied) and the Collapse (row C41, which signed readings of K_F a collapse changes).

**13. DECAY RATES.** What sets a particle's lifetime is not understood: a lifetime fixes only the product of the opportunity rate on a space and the share per collapse.

- **How much rests on it:** 6 register rows (R083, R789, R813, R796, R798, R255), holding 19 page entries on 6 pages; 12 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood; a second observation of a different product, or a derivation from the least step (registry 2.2), decides (`rate_anchor`: (r s)(p/s) = r p for every s > 0).
- **What stops without it:** Any reading in time of a decay; whether a particle and its partner survive equally; the W's link to slow decays; every pooled lifetime as an anchor.
- **A gap in one of the three objects:** Yes: the Collapse (rows C60, C32).

**14. THE CLOCK OF AN INTERNAL WAVE.** That every internal wave of a whole keeps the clock rate of its place (f/gamma in motion) is not yet written for every space.

- **How much rests on it:** 4 register rows (R097, R468, R705, R690), holding 17 page entries on 12 pages; 18 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A missing step to derive now (task B2).
- **What stops without it:** The flavour and colour pages' clock, the neutrino readings in flight, D-5.
- **A gap in one of the three objects:** The Geometry (row Y16).

**15. OCCUPY.** What an option is as a place of M3,1 is not defined, so OCCUPY (the converse of stability) is not in mathematics.

- **How much rests on it:** 4 register rows (R099, R692, R787, R224), holding 12 page entries on 9 pages; 21 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A missing step: a definition owed (OPT-PLACE), with C2 now the author's word (msg_1460).
- **What stops without it:** The converse halves of stability on the electron, photon and neutrino pages.
- **A gap in one of the three objects:** Granularity (row G57).

**16. EXCLUSION'S ORIGIN.** Why a kind's other exchange sector is empty (the electron's exclusion; the photon's bunching) is not derived; observed bounds only.

- **How much rests on it:** 2 register rows (R431, R556), holding 8 page entries on 4 pages; 7 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood: a label-blind collapse keeps an empty sector empty (DERIVED), so only the origin is missing.
- **What stops without it:** The joint wave of two copies (lasers, superfluid helium) and exclusion on the electron, photon, muon and tau pages.
- **A gap in one of the three objects:** Yes: Granularity (row G18).

**17. THE MULTIPLIER OF ONE TRIP.** No object file defines the multiplier of one trip of a wave round its turn.

- **How much rests on it:** 1 register rows (R426), holding 7 page entries on 7 pages; 9 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A missing step: a definition of the Geometry to write (the author, msg_1042: "which we can prove with geometry"); not a lack of understanding.
- **What stops without it:** TRIP-PHASE on the electron, muon, tau, two neutrino and W pages and pattern-charge: their results stand on TRIP-PHASE as a premise until then.
- **A gap in one of the three objects:** The Geometry (row Y01).

**18. WHAT CARRIES A WAVE BETWEEN COLLAPSES.** What carries a wave in M3,1 from one collapse to the next is not on file.

- **How much rests on it:** 4 register rows (R037, R519, R520, R681), holding 7 page entries on 4 pages; 6 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** Anchored, by the author's word (msg_75, msg_846, msg_1467): an anchor not yet named, not a derivation owed.
- **What stops without it:** Light's law of motion; ONE-SPEED for a wave in general; the carriage of a K_G receiver.
- **A gap in one of the three objects:** The Collapse (row C27), with questions 14 and 19 of the Collapse list.

**19. THE COLLAPSE'S KEPT READINGS.** Which reading of each internal space a collapse keeps on a spectator space, and whether event numbers follow the squared comparison, are open on the Collapse list.

- **How much rests on it:** 4 register rows (R487, R831, R872, R803), holding 6 page entries on 7 pages; 16 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** Not a missing understanding of these pages: questions 15 and 12 of the Collapse list, already with the author (just is, or derive).
- **What stops without it:** Flavour kept in strong and electromagnetic channels; lepton number and flavour in a collapse; the neutrino pages' event numbers.
- **A gap in one of the three objects:** Yes: the Collapse (rows C21, C40, C68).

**20. THE WEAK MECHANISM.** What a decay's collapse reads of a moving doublet (the mirror asymmetry of beta decay), and whether a weak overlap gives any whole, are not understood.

- **How much rests on it:** 2 register rows (R693, R694), holding 6 page entries on 4 pages; 7 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood, set aside by the author (msg_922; msg_1438: "sure. it can be set aside"). It is listed here so that it is not out of sight.
- **What stops without it:** The W and the Z as wholes of a weak overlap; the handedness of the neutrinos' decays; ODD-SHARE on five pages.
- **A gap in one of the three objects:** Yes: the Collapse (rows C55, C22, C64).

**21. LIGHT'S WHOLE AMOUNTS AND S-POS.** What makes each amount of light whole, and why every modal action is nonnegative, are not derived.

- **How much rests on it:** 4 register rows (R050, R794, R476, R628), holding 6 page entries on 4 pages; 5 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood (light's own pattern); S-POS rests on OPL-0179 (UNTRACED).
- **What stops without it:** The photon's whole amounts and collinear outcomes; C2 (co-moving stores empty) on the photon, gluon and Higgs pages.
- **A gap in one of the three objects:** Granularity (rows G38, G19).

**22. SPIN AT A COLLAPSE.** Whether the spin part of angular momentum is kept at a collapse, and whether a transition intertwines the turns, are not derived.

- **How much rests on it:** 3 register rows (R478, R816, R474), holding 5 page entries on 3 pages; 1 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** A piece of the physics not yet understood.
- **What stops without it:** The conservation of J that the W, Z and Higgs pages cite; the turn-sign arguments.
- **A gap in one of the three objects:** Yes: the Collapse (rows C18, C19).

**23. A MATHLIB GAP.** Harmonic analysis on the three-sphere (multiplicity, completeness, irreducibility) is not in Mathlib.

- **How much rests on it:** 4 register rows (R275, R470, R754, R807), holding 5 page entries on 3 pages; 2 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** Not physics: a missing piece of the mathematics library (R475 writes its first step).
- **What stops without it:** The spin multiplets and the pair blocks of every degree.
- **A gap in one of the three objects:** No: not an object gap.

**24. H1.** Whether only the bodies and light hold energy (H1) is a hypothesis on HOLD.

- **How much rests on it:** 2 register rows (R108, R679), holding 4 page entries on 3 pages; 2 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** On HOLD (HOLD-P); the author (msg_1442): "I think we're missing granularity and collapse".
- **What stops without it:** The inventory of energy and momentum across emission, flight and taking up (light, gluon, W).
- **A gap in one of the three objects:** The Collapse and Granularity (rows C38, G26).

**25. THE FORM OF THE OUTCOME (N5).** The form of a collapse's outcome is not defined.

- **How much rests on it:** 2 register rows (R072, R793), holding 3 page entries on 3 pages; 5 claims of the pages' object properties name these rows.
- **Not understood, or a missing step:** Set aside by the author's word until N5 is defined; the Collapse's workings stay out of scope (registry 2.1).
- **What stops without it:** The muon's and tau's 'one share at every collapse'; light's collapse.
- **A gap in one of the three objects:** The Collapse (row C35).

### 9.3 Which of these is a fundamental lack of understanding

Said plainly. Five are a fundamental lack of understanding of a key piece of the physics of Parts VI to VIII, not a missing step:

1. **How an internal space is read by any instrument (FORWARD).** On four of the seven internal spaces (colour, flavour, gravitational coupling, charge coupling) the census routes no observation to the space and no forward map from the space's wave to an instrument reading is on file; on inertia a reading is the listing's reduction to a rest energy (IMPORT); on spin the J values are read with no forward map from the spin wave. The Geometry and the Collapse do not yet say what a registration reads of an internal wave. Until they do, the internal spaces other than charge are not tied to any measurement, and nothing measured can select their Forms (THE FORMS waits on it).
2. **What a particle is (THE WHOLE, X-g).** The construction every particle page is to be an instance of has no mathematical object at its centre: one whole wave on all seven spaces, with its histories, is not defined. `build_particle` is a draft with GAPs.
3. **What a quark is, and why a third (WHAT A QUARK IS).** The theory does not yet define a quark as a part of a whole wave, and it does not derive the thirds: the charges are fixed on observations through UNTRACED composition premises taken from the quark model (H-ADD, NUCLEON-ADD, DN_exhaust). Fixing a constant on observations is allowed (physics item 10); the composition structure under it is not traced.
4. **What tells the generations apart (FLAVOUR).** Nothing on file selects a flavour sector; the six quarks are told apart beyond charge only by an index nothing selects, and the number of families is not understood.
5. **Granularity's admission on five spaces (THE ADMISSION).** The standing-wave axiom cannot yet be applied on colour, flavour, inertia and the two coupling spaces: which cycle it compares and whether trips are made space by space or jointly are not settled. So which waves exist as particles there is not known, and neither is whether a lone third can exist.

Four more are a lack of understanding of a piece of the physics that these pages need but do not hold: the stores of a whole (no rest energy of any particle is computed from the Geometry), A3-M (the momentum of each store), the overlap (the strong force inside a hadron, and the gluon), and decay rates (what sets a lifetime). The weak mechanism is a fifth of this kind, set aside by the author's word, and exclusion's origin a sixth. The rest of the list are missing steps (the clock of an internal wave, the parity of wholes, the multiplier of one trip, OCCUPY), anchors not yet named (what small is; what carries a wave between collapses), Collapse-list questions already with the author, or a Mathlib gap.

None of this is weakened by today's derivations: ATTACH, ROUTE-B-COUNTER and OUTGOING-WHOLES each close a step (section 8) and none touches these five.

### 9.4 The UNTRACED premises that are load bearing, and where each belongs

By script, the in-scope register rows and SPECs that name each (a row or SPEC that names a premise may rest on it or list it):

| Premise (label) | What it says | Rows naming it | SPECs naming it | Belongs to gap |
|---|---|---|---|---|
| H-ADD (UNTRACED) | two additive share types one unit of charge apart | R446, R447, R455, R723, R828 | 5 | WHAT A QUARK IS |
| NUCLEON-ADD, DN_exhaust = DELTA-EXHAUST (UNTRACED) | the nucleons as three shares; the Delta positions are every composition | R447, R455, R723, R727 | 2 | WHAT A QUARK IS |
| AS-P11 (UNTRACED) | the label modes are the hadron numbers | R460, R514, R623, R659, R729, R732 | 14 | WHAT A QUARK IS; FORWARD |
| the electric Form's P1 to P6 (UNTRACED) | K_Q is an interval held at both ends with sine modes, read by the registered decoder | R102 | 10 | THE FORMS |
| IP3 (UNTRACED in part) | separate stores of a whole on one centre clock, each added in once | R022, R705, R755, R757, R797 | 12 | THE STORES; THE CLOCK |
| EQP4 (UNTRACED); EC-canonical (IMPORT) | the charge-coupling receiver's interaction family; a force as an interaction's gradient | R523, R524, R525, R726, R900 | 5 | THE OVERLAP; THE FORMS |
| MX-P05, MX-P06 (UNTRACED) | the flavour clock half and H = gamma E_* for a carried energy | R097, R468, R499, R500 | 6 | THE CLOCK; A3-M |
| READ-TURN, TRIP-DOMAIN, ALL-TURNS, TRIP-SIGN (UNTRACED) | which cycle the axiom compares; which waves make their own trips | R045, R053, R055, R441, R484, R487, R661, R741, R760 | 4 | THE ADMISSION |
| TRIP-APART (UNTRACED) | each outgoing whole passes alone | R053, R661 | 0 | APART |
| C2-JOINT (UNTRACED) | C2 read at a joint placement of several pieces | R099 | 0 | OCCUPY |
| the three chance premises, REGION-ACTION (UNTRACED) | the odds as each option's share of physical volume, joined with the Collapse's odds | R030, R699, R787 | 0 | THE WHOLE (step 5 of build_particle) |
| P15(c) (UNTRACED) | the electron's spin response used for a neutrino | R579, R801 | 1 | FORWARD |
| OPL-0179 (UNTRACED) | every mode of a spin packet turns one way | R476 | 1 | LIGHT'S WHOLE AMOUNTS AND S-POS |
| SHARES (UNTRACED) | a tagged part is a coherent share of one whole wave | R456, R457, R799 | 1 | WHAT A QUARK IS |
| TYPE-EXTENSION (IMPORT) | the heavy types' charges equal the light ones' | R462 | 4 | FLAVOUR |
| CS-P11 (IMPORT) | special relativity at a place, inside moving_observer_reads | R113 | 2 | A3-M |
| SIGNED-B (IMPORT) | the reading of baryon number for a whole | R449, R713 | 0 | WHAT A QUARK IS (B5 names it) |

## 10. For the author (plain words, to go with the answer to msg_1494)

- **Your question, answered from the files.** Both, and a third reason. The Collapse came up so much because most quark and particle items wait on pieces of the three objects, several of them the Collapse's, and because the Collapse list was the one channel built for your "just is" decisions. Of the 28 quark, Standard Model and beyond pages' 693 owed entries, none is a question of your meaning today: the questions that bear on quarks are already on your Collapse list (12, 14, 15 and 19), and the five older ones (the distance between quarks, the wave between collapses, the spin sixths, what small is, one general construction) are answered by your own words: "We don't get to make this decision. It's what the math and observations tell us."
- **What is not understood, said plainly (section 9.3).** Five pieces of the physics of these pages are not yet understood: how any instrument reads an internal space other than charge; what one particle is as one wave on all seven spaces; what a quark is and why its charge is a third (the thirds are fixed by observation, through quark-model premises not yet traced); what tells the three generations apart; and Granularity's admission on five of the seven spaces. They are gaps in the three objects themselves, not missing steps, and they are listed so that none is out of sight.
- **Nothing in this list is offered to be adopted.** Each gap is stated as not yet understood, with the observation or derivation that would close it.

## 11. For the project manager

1. Launch B1 to B5 (section 3): 18 items. B1, B2, B4 and B5 are Claude's; B3 is pure mathematics (Codex's after 10 December).
2. The 79 (D) rows go to the freeze round (D-write 41) and the Lean writer's placement and review batch (D-place 35, D-house 3). R725 waits on CHECK-ATTACH's corrections being applied first.
3. Register pass owed: DERIVE-ATTACH's effects (section 8) on R725, R661, R487 and quark-strange's C9; R771 joins B4.
4. `plan/04_QUESTIONS_FOR_CHRIS.md`: A2, A4, A5, A7 and A11 can be marked answered on file, each with the quotations of section 2 (A4 and A5 with the two conditions stated there); pattern-charge's SPEC still lists P1, answered by msg_1450. Not changed here.
5. The 12 on-disk SRC items (section 4) can be launched now as data tasks; the other SRC items need a source read at its publisher.
6. The five fundamental gaps (section 9.3) are where a derivation would move most: FORWARD and THE WHOLE together hold the largest part of the (C) items, and THE FORMS waits on FORWARD. Whether each can be derived, or needs an observation first, is the first question to put to a derivation brief for each.

## For Codex

B3 (R732, R735, R734) passes the division's test (pure mathematics, nothing against textbook physics); out until 10 December, so a Claude agent drafts it now. The 12 on-disk SRC items are data tasks under division 4a.

