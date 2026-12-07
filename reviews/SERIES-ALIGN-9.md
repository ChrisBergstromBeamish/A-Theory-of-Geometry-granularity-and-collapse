# SERIES-ALIGN-9: the ninth consistency pass (the queue `specs\SERIES_ALIGN_9_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026, 01:01 PST (by `date`). This report is composed from the agent's rows (`SERIES-ALIGN-9_work\rows.json`) by `compose_report.py`, as the brief asks; the prose is the agent's. COMMON of `specs\SERIES_WAVE_1_MESSAGES.md` read, and THEORY_COMMON; the physics instructions were handed at the start, and the files of THEORY_COMMON's read-first list were not reopened for this pass. GR_PROMPT.md: not reread; nothing here derives, and CE1's correction rests only on statements already on file (F6.21 (I1), (I2), `clock_map`, `own_depth_reading` (O4)), each read at its file. The model of form: `reviews\SERIES-ALIGN-8.md`.

- Applied: CS1, CS2, CS3; CE1 (item 9 of the physics instructions; the queue says the author is told), CE2, CE3, CE4. Listed, not a spec edit: CS4 (the next release of a page).
- 5 SPECs changed by 35 replacements, each file backed up first as `SPEC.before_align9.md`: `cosmology-list` 15, `cosmo-shift` 9, `cosmo-earliest-registered` 9, `object-collapse` 1, `cosmo-unregistered-amounts` 1. One script applied them all (`apply_align9.py`, reading `edits.txt`). Before writing, it checked that every old text occurs exactly once in its file, and that every old text quoted inside a new text ("before, …") is in the file as it was. The script ran twice: at 01:00, then at 01:01 from the backups with one row corrected (c6's old card text, now in quotation marks so that its overclaim stands only as a quotation); the files had not been touched by anyone else between the two runs (each written 01:00:00). Every changed SPEC's state line gained one sentence naming its items.
- Not touched: every `derive\` folder; the live axioms files; all Lean; `specs\SERIES_ALIGN_6_QUEUE.md` (CS1's correction of its CO2 is listed for the project manager, section 4: the brief lets this pass change SPEC files only); `register.json`. No build, no Lean run.
- Checks: `check_words.py` on all 5 changed files gives the same findings before and after (`SERIES-ALIGN-9_work\cw\`); the new texts alone give 0. `check_align9.py` passes (`check_align9_output.txt`):
  - every row's new text is in its file once and every replaced text is gone, except where a new text quotes it;
  - the 7 "before" quotations and c6's quoted old card text are in the backups character for character; CO2's words "else a section of Document 1" are in the queue file; the author's "in the past and future" is in his msg_1381;
  - `cosmology-list` no longer says "one depth" outside a quotation;
  - CE1's carriers say what the new text says: EDGE_CLOCK section 4 (equal depths exactly when τ_i = τ_j, (O4)); CHECK-EDGE-CLOCK (answer 2, "Lean (O4) second conjunct"; P20, one light time per observer, a HYPOTHESIS); CHECK-COSMO-CLOSURE ("This is ALARM 4");
  - the 22 labels the new texts cite at other SPECs exist there, and every doc id they cite is a folder of `docs\`;
  - `cosmology-list`'s list (c): cards c1 to c6, of them c1, c2, c4, c5, c6 citations, so one to write there (c3).

## 0. CE1: an overclaim corrected to what is shown (item 9 of the physics instructions)

- *Claimed* (`cosmology-list`, IX-3 (G)): "Two observers have one depth exactly where ∫f · dr between them is zero (IX-1 (iii))". The same clause stood in its card c6: "one depth for two observers exactly where their clock rates agree (from c3)". Its title for IX-3 ends "the Same for Observers Exactly Where the Integral of f · dr Between Them Is Zero", which reads the same way.
- *Shown on file:* under D8, two observers have one START (one edge, read along the past light paths) exactly where the integral of f · dr between them, the work that changes their motion included, is zero (F6.21 (I1), (I2); `clock_map`; IX-1 (iii); `cosmo-earliest-registered` ER3.4). Their depths on their own clocks are equal, in addition, exactly when the light times from that start to each of their places agree (`own_depth_reading` (O4), second conjunct, PROVED; EDGE-CLOCK section 4; with one light time per observer, a HYPOTHESIS, CHECK-EDGE-CLOCK P20). The zero integral does not fix the light times.
- *Why it is corrected:* the sentence said more than its carriers give. `cosmo-earliest-registered` found it (its F.1, H1, R1) and the project manager decided it.
- *At the place:* IX-3 (G) now states the start and the depth separately, with the reason and the old sentence quoted. The IX-3 line of the list's table keeps the title word for word and carries the condition beside it, as `cosmo-earliest-registered` F.1 does. The c6 citation quotes the old card and names the same overclaim.
- *Not a weakening:* correcting an overclaim to what is shown weakens nothing on file. Every result on file stands at its own strength, and the start stays each observer's own. The corrected wording assumes no premise of general relativity; it says which statement the carriers prove. What would widen it to "one depth": a derivation that the light times from a shared start agree wherever the integral between the observers is zero. None is on file, and EDGE-CLOCK section 4 says the arrangement, not the integral, sets them.

| Premise of the correction | Label |
|---|---|
| D8, one own floor in every observer's units | HINT (the author's words of 17 and 18 November 2026), held by `object-granularity` 3.9 |
| F6.21 (I1), (I2); `clock_map` | PROVED (Document 6); checked (EdgeClock, held by `unify-gravity` UG-2) |
| `own_depth_reading` (O4) | checked, AGREE AFTER CORRECTION; one light time per observer a HYPOTHESIS (P20) |
| SA-5, light at C on each observer's own instruments | IMPORT, reduced (in the depth's reading, as CHECK-EDGE-CLOCK adds) |

## 1. Nothing weakened, nothing cut, plainly

- **Weakened: nothing. Cut: nothing.**
  - CE1 corrects an overclaim to what is shown, said at the place, with the old sentence quoted.
  - CS1 records the project manager's decision that `cosmo-shift` stands as a working document; nothing of it moves or goes. Each old sentence that read "a section" is quoted beside the new.
  - CS2, CE2: the cosmology list's c4, c5 and c6 become citations of their holders. Each keeps its old card text as written before, as SERIES-ALIGN-7 did for c1 and c2. c4 at its holder is the stronger card: conjuncts (iii) and (iv) make it hold for lines of finite width.
  - CS3, CE3: two derivation tasks gain a holder. Nothing is derived.
  - CE4: two citations placed at the targets the export list names.
- **CS1's reading of "Document 1":** CO2's "else a section of Document 1" means the list's first document, `cosmo-registered-edge`, not the published Document 1 of Part I. No SPEC read it the other way. `cosmo-shift` H1 read it as the list's first document, and the cosmology list's own words ("a section of IX-1", "a section of (1)") meant the same. So the correction is written where the reading is made: in `cosmology-list`, at its IX-2 line and its controller item 2, and at `cosmo-shift` H1. The queue file itself is listed (section 4).
- One addition of mine beyond the queue's words, named here: `cosmo-unregistered-amounts` UR-1 cites ER3.1 (iii) with "each deeper than T*_cap". That holds wherever s_γ is continuous along the path, because T*_cap is the least depth with E_cap·s_γ ≤ ε, where E_cap·s_γ = ε. It claims no converse.

## 2. The changes, by item

Each row's old and new text are the exact strings replaced. The line is the new text's first line in the changed file. A line break inside a text is shown as "(new line)", and a table pipe inside a cell as \|. A row that serves two items stands under the first it names. The full old file is the backup beside each file (`SPEC.before_align9.md`). Every changed SPEC's state line also gained one sentence naming its items; those sentences are not repeated here.

### Item CS1

`cosmology-list`: the IX-2 line of its table, its controller item 2 and its default to the author now say that `cosmo-shift` stands as a working document holding c2, c4 and E1 to E3, revisited only if c5 never comes and its content proves a section; CO2's "Document 1" is the list's first document. `cosmo-shift`: its state line, SH2.7 and H1 record the decision.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmology-list` 29 | CS1 | "Without c5, IX-2 is a section of IX-1 (D1), not a document \|" | "Without c5, IX-2 stands as a working document holding c2, c4 and E1 to E3 (`cosmo-shift` H1), revisited only if c5 never comes and its content proves a section (SERIES-ALIGN-9, queue CS1, the project manager's decision; before, "Without c5, IX-2 is a section of IX-1 (D1), not a document"; IX-1 is the list's first document, `cosmo-registered-edge`, and the "Document 1" of SERIES-ALIGN-6 queue CO2, "else a section of Document 1", means it, not the published Document 1 of Part I) \|" |
| 2 | `cosmology-list` 154 | CS1 | "revisited only if its own content turns out to be a substitution." | "revisited only if its own content turns out to be a substitution. `cosmo-shift` stands as a working document (SERIES-ALIGN-9, queue CS1, the project manager's decision): it holds c2, c4 and E1 to E3 (its H1), revisited only if c5 never comes and its content proves a section. In CO2, "else a section of Document 1" means the list's first document, `cosmo-registered-edge`, not the published Document 1 of Part I (queue CS1)." |
| 3 | `cosmology-list` 161 | CS1 | "(2)'s growth with distance waits on c5, and without c5, (2) is a section of (1); say no, or a fix, to any.*" | "(2)'s growth with distance waits on c5, and without c5, (2) stands as a working document holding the frequency read from the crests, the statement that no filter moves a line and its block on established physics, revisited only if c5 never comes and its content proves a section of (1) (SERIES-ALIGN-9, queue CS1; before, "without c5, (2) is a section of (1)"); say no, or a fix, to any.*" |
| 4 | `cosmo-shift` 3 | CS1 | "the cosmology list's D1 makes the document a section of the list's first document, `cosmo-registered-edge`, until c5 is derived." | "the cosmology list's D1 makes the document a section of the list's first document, `cosmo-registered-edge`, until c5 is derived. **Decided** (SERIES-ALIGN-9, queue CS1, the project manager's decision): it stands as a working document holding c2, c4 and E1 to E3, revisited only if c5 never comes and its content proves a section (H1)." |
| 5 | `cosmo-shift` 46 | CS1 | "Without c5, SH2.1 to SH2.6 stand, each at its class; the document is then a section of `cosmo-registered-edge` (the cosmology list's D1; H1)." | "Without c5, SH2.1 to SH2.6 stand, each at its class, and the document stands as a working document holding c2, c4 and E1 to E3, revisited only if c5 never comes and its content proves a section (SERIES-ALIGN-9, queue CS1, the project manager's decision; H1; before, "the document is then a section of `cosmo-registered-edge` (the cosmology list's D1; H1)")." |
| 6 | `cosmo-shift` 206 | CS1 | "whether that stands as a document or as a section is the controller's to place (as CR2 placed IX-1)." | "whether that stands as a document or as a section is the controller's to place (as CR2 placed IX-1). **Decided** (SERIES-ALIGN-9, queue CS1, the project manager's decision): the "Document 1" of CO2 is `cosmo-registered-edge`, as read here, and `cosmology-list` now says so; this document STANDS as a working document holding c2, c4 and E1 to E3, revisited only if c5 never comes and its content proves a section." |

### Item CS2

`cosmology-list` c4 and c5 become citations of `cosmo-shift`'s cards (c4 widened there to lines of finite width, a strengthening), with IX-2 (ii), (iii), a2, the header of list (c) and For Codex citing them; `cosmo-shift` (c), For Codex and H2 mark them held there. The row that changes the header of list (c) carries CS2 and CE2.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmology-list` 80 | CS2 | "(ii) New, pure mathematics (c4):" | "(ii) New, pure mathematics (c4; held by `cosmo-shift`, its card c4 and SH3.4, cited: SERIES-ALIGN-9, queue CS2; made exact there for lines of finite width, where a filter moves a line's centre at most across its width, a strengthening):" |
| 2 | `cosmology-list` 80 | CS2 | "(iii) To derive (c5):" | "(iii) To derive (c5; held by `cosmo-shift`, its card c5 and SH3.7, cited: queue CS2):" |
| 3 | `cosmology-list` 104 | CS2 | "- a2 **IX-2 (ii)**, the filter, frozen as c4." | "- a2 **IX-2 (ii)**, the filter, frozen as c4 (held by `cosmo-shift`, its card c4 and its a3, since SERIES-ALIGN-9, queue CS2: cited here, frozen there once)." |
| 4 | `cosmology-list` 114 | CS2, CE2 | "(6 listed; c1 and c2 are citations of `unify-gravity` UG-1, UG-2 since SERIES-ALIGN-7, queue CR1, so 4 to write here)" | "(6 listed; c1 and c2 are citations of `unify-gravity` UG-1, UG-2 since SERIES-ALIGN-7, queue CR1; c4 and c5 are citations of `cosmo-shift` since SERIES-ALIGN-9, queue CS2, and c6 of `cosmo-earliest-registered` since SERIES-ALIGN-9, queue CE2; so 1 to write here, c3; before, "so 4 to write here")" |
| 5 | `cosmology-list` 118 | CS2 | "- c4 `filter_moves_no_line`: for every t ≥ 0 and S," | "- c4 **A citation** (SERIES-ALIGN-9, queue CS2): held by `cosmo-shift` (its card c4, SH3.4), cited, where it is widened to lines of finite width (its conjuncts (iii) and (iv): under a filter the mean frequency over any interval stays inside that interval, so a line's centre moves at most across its width; a shift moves the mean of every line by the factor s), a strengthening; frozen there; as written before, not to be run: `filter_moves_no_line`: for every t ≥ 0 and S," |
| 6 | `cosmology-list` 119 | CS2 | "- c5 `shift_with_distance`: W along the light's path" | "- c5 **A citation** (queue CS2): held by `cosmo-shift` (its card c5, SH3.7, with what it needs listed there), cited; as written before: `shift_with_distance`: W along the light's path" |
| 7 | `cosmology-list` 148 | CS2 | "S : ℝ → ℝ; s > 0. Library: none." | "S : ℝ → ℝ; s > 0. Library: none. Held by `cosmo-shift` (its c4, with S ≥ 0, an interval [a, b] and the conjuncts (iii) and (iv) for lines of finite width), cited; the card there is the one frozen (SERIES-ALIGN-9, queue CS2)." |
| 8 | `cosmo-shift` 155 | CS2 | "The cosmology list's c4 and c5 are these cards; held here." | "The cosmology list's c4 and c5 are these cards; held here, and the list cites them (SERIES-ALIGN-9, queue CS2)." |
| 9 | `cosmo-shift` 200 | CS2 | "held in the cosmology list's For Codex, its card here with conjuncts (iii) and (iv) added)" | "held here, its card with conjuncts (iii) and (iv) added, and cited by the cosmology list's For Codex: SERIES-ALIGN-9, queue CS2; before, "held in the cosmology list's For Codex, its card here with conjuncts (iii) and (iv) added")" |
| 10 | `cosmo-shift` 207 | CS2 | "The list's c4 and c5 become citations." | "The list's c4 and c5 become citations. **Applied** (SERIES-ALIGN-9, queue CS2): `cosmology-list` c4 and c5 are citations of these cards, and its IX-2 (ii) and (iii), its a2 and its For Codex cite them; c4's widening is a strengthening." |

### Item CS3

`cosmo-shift` holds w4, how a spectrum's form changes along its path: SH2.8, w4 and H5.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmo-shift` 47 | CS3 | "What one factor at every frequency does to the temperature of a thermal spectrum along its path is not on file." | "What one factor at every frequency does to the temperature of a thermal spectrum along its path is not on file; it is held here (w4; SERIES-ALIGN-9, queue CS3)." |
| 2 | `cosmo-shift` 152 | CS3 | "A derivation task; it waits on w1 and on a statement of light's whole unit (`particle-photon` n2)." | "A derivation task; it waits on w1 and on a statement of light's whole unit (`particle-photon` n2). Held here (SERIES-ALIGN-9, queue CS3, the project manager's decision; H5)." |
| 3 | `cosmo-shift` 210 | CS3 | "proposed `particle-photon` (its n2, light's whole unit) or Document 6's next edition at 3.5 (iii)." | "proposed `particle-photon` (its n2, light's whole unit) or Document 6's next edition at 3.5 (iii). **Placed** (SERIES-ALIGN-9, queue CS3, the project manager's decision): held here, w4." |

### Item CE1

`cosmology-list` IX-3 (G) and the IX-3 line of its table; `cosmo-earliest-registered` PORT item 5 and H1 mark it applied. The c6 row (under CE2) quotes the old card and names the same overclaim.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmology-list` 30 | CE1 | "Is Zero* \| IX-1; IX-2's c5 \| no: c5, b1 \|" | "Is Zero* (the same start, as a set of sending places and moments; the depths on the observers' own clocks agree, in addition, exactly when the light times from it to each of them agree: `cosmo-earliest-registered` F.1; SERIES-ALIGN-9, queue CE1, an overclaim corrected to what is on file, told to the author) \| IX-1; IX-2's c5 \| no: c5, b1 \|" |
| 2 | `cosmology-list` 82 | CE1 | "Two observers have one depth exactly where ∫f · dr between them is zero (IX-1 (iii)); every reading" | "Under D8, two observers have one start exactly where ∫f · dr between them, the work that changes their motion included, is zero (IX-1 (iii); while the arrangement changes, their clock rates at the moment of registration: `cosmo-earliest-registered` ER3.4); their depths on their own clocks agree, in addition, exactly when the light times from that start to each of their places agree (`own_depth_reading` (O4), second conjunct, with one light time per observer, a HYPOTHESIS: CHECK-EDGE-CLOCK, P20; EDGE-CLOCK section 4), and the zero integral does not fix that (SERIES-ALIGN-9, queue CE1, item 9 of the physics instructions, told to the author: before, "Two observers have one depth exactly where ∫f · dr between them is zero (IX-1 (iii))", which said more than its carriers give; correcting an overclaim to what is shown is not a weakening: nothing on file is weakened, and the start stays each observer's own; `cosmo-earliest-registered` F.1, H1, R1); every reading" |
| 3 | `cosmo-earliest-registered` 167 | CE1 | "5. The cosmology list's IX-3 sentence on "one depth" is stated at its carrier's strength (F.1; H1)." | "5. The cosmology list's IX-3 sentence on "one depth" is stated at its carrier's strength (F.1; H1); the list now reads so at IX-3, beside IX-3's title and in its c6 citation (SERIES-ALIGN-9, queue CE1)." |
| 4 | `cosmo-earliest-registered` 195 | CE1 | "Item 9 of the physics instructions: this corrects an overclaim; nothing on file is weakened, and the title, kept word for word, carries the condition under it (F.1)." | "Item 9 of the physics instructions: this corrects an overclaim; nothing on file is weakened, and the title, kept word for word, carries the condition under it (F.1). **Applied** (SERIES-ALIGN-9, queue CE1, told to the author): the cosmology list's IX-3 sentence now reads at the carriers' strength, with the reason at the place; IX-3's line in its table carries the condition beside the title, and its c6 citation names the same overclaim in the card's old text." |

### Item CE2

`cosmology-list` c6 becomes a citation of `cosmo-earliest-registered`'s card c6 (freezable there after its a2); `cosmo-earliest-registered` (c) and H3 mark it. The c6 row carries CE2 and CE1.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmology-list` 120 | CE2, CE1 | "- c6 `earliest_registered_depth`: for every s_γ(T) given as a function of depth, T* exists and is unique where s_γ is continuous and strictly falling through ε/E₀; one depth for two observers exactly where their clock rates agree (from c3). **Form freezable after c3**; its value waits on c5, b1, b2." | "- c6 **A citation** (SERIES-ALIGN-9, queue CE2): held by `cosmo-earliest-registered` (its card c6, ER3.1, ER3.2), cited, written there only if its a2 finds it is not a substitution, and freezable after that a2 (it does not need c3); as written before, not to be run, quoted with its overclaim: "`earliest_registered_depth`: for every s_γ(T) given as a function of depth, T* exists and is unique where s_γ is continuous and strictly falling through ε/E₀; one depth for two observers exactly where their clock rates agree (from c3). **Form freezable after c3**; its value waits on c5, b1, b2." Its "one depth for two observers exactly where their clock rates agree" said more than its carriers give (queue CE1, as at IX-3): on file, one start there, and equal depths on the observers' own clocks only where, in addition, the light times from it agree (`own_depth_reading` (O4)); the holder states that form in its F.1 and a1, and its card c6 holds no statement between observers." |
| 2 | `cosmo-earliest-registered` 145 | CE2 | "(the cosmology list had "after c3"; its c3 became `cosmo-registered-edge`'s c1, and c6 does not need it)" | "(the cosmology list had "after c3"; its c3 became `cosmo-registered-edge`'s c1, and c6 does not need it; the list's c6 is a citation of this card since SERIES-ALIGN-9, queue CE2)" |
| 3 | `cosmo-earliest-registered` 197 | CE2 | "its "freezable after c3" becomes "after a2"." | "its "freezable after c3" becomes "after a2". **Applied** (SERIES-ALIGN-9, queue CE2): the list's c6 is a citation of this card." |

### Item CE3

`cosmo-earliest-registered` holds the future half (CHECK-COSMO-CLOSURE alarm 4) as w4, its mirror: ER2.8, w4, H4, R4. `cosmology-list` cites it at IX-3 (G) and in its table of hints (msg_1381's "in the past and future").

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmology-list` 43 | CE3 | "\| IX-3; the candidate s(T)·T = T_min is UNTRACED (PART_B: closes in form for items 1 and 5 only, on premises not on file) \|" | "\| IX-3; the candidate s(T)·T = T_min is UNTRACED (PART_B: closes in form for items 1 and 5 only, on premises not on file); the future half of "in the past and future" (CHECK-COSMO-CLOSURE, alarm 4) is held by `cosmo-earliest-registered` (its w4, the mirror of its start), cited (SERIES-ALIGN-9, queue CE3) \|" |
| 2 | `cosmology-list` 82 | CE3 | "IV-02 (that different first collapses can leave the same observations now) is IMPORT until rebuilt here; it stays out if it needs the Collapse's workings." | "IV-02 (that different first collapses can leave the same observations now) is IMPORT until rebuilt here; it stays out if it needs the Collapse's workings. The future half, whether anything ahead on P's clock is registered, is held by `cosmo-earliest-registered` (its w4, the mirror of its start), cited (SERIES-ALIGN-9, queue CE3): part B's reading that nothing is received from there rests on light at C on each observer's own instruments (SA-5, IMPORT) and on the reading that a registered quantum was sent at an earlier moment (UNTRACED) (CHECK-COSMO-CLOSURE, alarm 4)." |
| 3 | `cosmo-earliest-registered` 49 | CE3 | "The future half (registration of what lies ahead on P's clock) is not on file:" | "The future half (registration of what lies ahead on P's clock), held here as w4, the mirror of the start (SERIES-ALIGN-9, queue CE3), is not on file:" |
| 4 | `cosmo-earliest-registered` 142 | CE3 | "A derivation task with Document 5's at-once law; holder H4." | "A derivation task with Document 5's at-once law; held here, this document's mirror (SERIES-ALIGN-9, queue CE3, the project manager's decision; before, "holder H4"), and cited by the cosmology list." |
| 5 | `cosmo-earliest-registered` 198 | CE3 | "proposed: Document 5's next edition (the at-once law, with SA-6) or `cosmo-registered-edge` a1." | "proposed: Document 5's next edition (the at-once law, with SA-6) or `cosmo-registered-edge` a1. **Placed** (SERIES-ALIGN-9, queue CE3, the project manager's decision): held here as w4, this document's mirror; the cosmology list cites it (its IX-3 and its table of hints)." |
| 6 | `cosmo-earliest-registered` 209 | CE3 | "waits on a derivation with the at-once law;" | "waits on a derivation with the at-once law, held in this document (w4; SERIES-ALIGN-9, queue CE3);" |

### Item CE4

The exports `cosmo-earliest-registered` H5 names: `object-collapse` 3.7 cites the start as the past boundary of what P registers, beside IX-1's export (CR3), without choosing which surface is the domain's edge; `cosmo-unregistered-amounts` UR-1 cites ER3.1 (iii) and ER3.R at depth. H5 is marked placed; the register line is listed.

| # | File, line | Item | Old | New |
|---|---|---|---|---|
| 1 | `cosmo-earliest-registered` 199 | CE4 | "Register the id (CO2), built under it; the index line unchanged until his yes." | "Register the id (CO2), built under it; the index line unchanged until his yes. **Placed** (SERIES-ALIGN-9, queue CE4): `object-collapse` 3.7 cites the start, as the past boundary of what P registers, beside IX-1's export; `cosmo-unregistered-amounts` UR-1 cites ER3.R at depth. The register line is listed for the project manager, not placed here (it is not a specification's)." |
| 2 | `object-collapse` 47 | CE4 | "is `cosmo-registered-edge` (the registration edge with its return R3.R), cited here for it (SERIES-ALIGN-7, queue CR3)." | "is `cosmo-registered-edge` (the registration edge with its return R3.R), cited here for it (SERIES-ALIGN-7, queue CR3); the past boundary of what P registers, the start along P's past light paths read on its own clock, is `cosmo-earliest-registered` (its return ER3.R), cited here beside that export, without choosing which surface is the domain's edge (SERIES-ALIGN-9, queue CE4)." |
| 3 | `cosmo-unregistered-amounts` 52 | CE4 | "through quanta sent by observers on platforms P registers nothing from there (Document 6, 3.6, "Crossing")." | "through quanta sent by observers on platforms P registers nothing from there (Document 6, 3.6, "Crossing"). Read along a past light path of P, UR-1's sending places and moments are those with E_cap·s_γ < ε, each deeper than T*_cap, the start for every quantum, where s_γ is continuous along the path (`cosmo-earliest-registered` ER3.1 (iii); its depth on P's own clock, ER3.3); this class may call that document's return ER3.R there (SERIES-ALIGN-9, queue CE4)." |


## 3. Length

No page measure is on file, so the measure is words (whitespace-separated, the state-line sentence included). Every addition is one of four kinds: a citation of a holder, a holder's mark ("decided", "applied", "placed", "held here"), an old text quoted beside its correction, or CE1's statement at its carriers' strength with its reason. No list item, card or finding was cut. `cosmology-list` grows most, because its three cards keep their old text beside the citation.

| File | Words before | Words after | Change |
|---|---|---|---|
| `cosmo-earliest-registered` | 9,856 | 10,078 | +222 |
| `cosmo-shift` | 11,343 | 11,572 | +229 |
| `cosmo-unregistered-amounts` | 8,655 | 8,729 | +74 |
| `cosmology-list` | 6,753 | 7,557 | +804 |
| `object-collapse` | 7,018 | 7,075 | +57 |
| **all 5** | 43,625 | 45,011 | +1386 |

## 4. Not done, and why (listed)

- **CS4 (the next release, listed):** once c2 (`frequency_from_crests_any_times`) is in the library, the published `ray_frequency_from_crests` (Document 6, ROOT-G `General/FieldEquations.lean`) is its instance; at the next release of its page its docstring gains "Instance of" and the published statement stays (`cosmo-shift` H4). No SPEC edit.
- **CS1, outside the files this pass may change:** `specs\SERIES_ALIGN_6_QUEUE.md` CO2 still reads "the growth with distance waits on c5, else a section of Document 1". Proposed text: "the growth with distance waits on c5; without c5 it stands as a working document holding c2, c4 and E1 to E3 (SERIES-ALIGN-9 CS1), and "Document 1" here was the list's first document, `cosmo-registered-edge`, not the published Document 1".
- **CE4, outside H5's list or outside the SPECs:**
  - "Register the id (CO2)": `register.json` is not a SPEC (working id; built under it; the index line unchanged until his yes).
  - The other exports of `cosmo-earliest-registered`'s F.3 header, which H5 does not list: the block on established physics to `hk-gaps` and `hk-verification` (neither has a folder under `docs\`), and the deciding observations to `lib-anchors` as constraints.
- **Seen on the way, not on the queue (not changed):**
  - The cosmology list's c3 (`registered_edge_in_bridge_ratios`) is `cosmo-registered-edge`'s card c1 (its R3.8; `cosmo-earliest-registered` (c) says so), and the list does not yet mark it a citation. So its list (c) still has one card "to write here".
  - `cosmo-shift` H3 and w3 say CU2 "is not yet applied" in `units-distance-velocity`. SERIES-ALIGN-7 applied it there at 00:28 (3.8, held, and a9). The `cosmo-shift` writer, writing from 00:31, read it before.
  - `cosmo-shift` H6 and `cosmo-earliest-registered` H2 (whether this id stands as a document or as a section until c5, the same question CS1 decided for `cosmo-shift`) are not on the queue.

## 5. For the project manager

- The queue's CO2 text (above), yours to correct.
- CE1 is told to the author, as the queue says. In plain words: the list said two observers have one depth to the start exactly where the integral of f · dr between them is zero. On file they have one start there, and the same depth on their own clocks only if the light also takes the same time from it to each of them. `cosmo-earliest-registered` R1 says the same to him.
- `cosmo-earliest-registered` H2 is open: it is the same question for this id that CS1 decided for `cosmo-shift`.
