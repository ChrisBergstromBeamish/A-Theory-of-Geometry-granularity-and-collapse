# SERIES-ALIGN-7: the seventh consistency pass (the queue `specs\SERIES_ALIGN_7_QUEUE.md`)

State: DONE. Files written Sun 6 December 2026, 00:28 PST (by `date`). This report is composed from the agent's rows (`SERIES-ALIGN-7_work\rows.json`) by `compose_report.py`, as the brief asks; the prose is the agent's. COMMON of `specs\SERIES_WAVE_1_MESSAGES.md` read, and THEORY_COMMON. GR_PROMPT.md's use: FW2, FW5 (the offset and the acceleration), CR1 to CR3 and CU2 (the registration edge, the causal boundary, lengths on the rulers) touch the clock rate and the causal boundary; nothing here derives. The model of form: `reviews\SERIES-ALIGN-6.md`.

- Applied: FW1 to FW6; AX1 (the errata list), AX2 and AX3 (marked in `lib-axioms`); FE1 to FE3 (FE4 marked "listed"); DA1 to DA3; CR1 to CR3; CU2, CU3; G4-1 (OG1 to OG7, GN1 to GN3, SC1 to SC6). Listed: CU1, the Lean task, the plan programs, the data task, the next release (section 4).
- 24 SPECs and one library candidate file changed by 120 replacements (116 in SPECs, 4 in `library\SOURCE_FILE_ERRATA.md`), each file backed up first (`SPEC.before_align7.md`; `SOURCE_FILE_ERRATA.before_align7.md`). One script applied them all (`apply_align7.py`, with `edits_specs.py`). Before writing, it checked that every old text occurs exactly once in its file, and that no new text brings a number of 12 or more digits that is in neither its file nor DATA-2. Every changed SPEC's state line gained one sentence naming its items.
- Not touched: `lib-lean`, `lib-physics-proofs`, `lib-prompts`, `hk-setup`, `hk-testing` (other agents are writing them; no queue item names them, and none mentions the stub, the inverse-square statements, the errata or PRINCIPLES_DRAFT: searched); every `derive\` folder; the live axioms folder; all Lean. No build, no Lean run.
- Checks: `check_words.py` on all 25 changed files gives the same findings before and after (only line numbers moved: `SERIES-ALIGN-7_work\cw\`). `check_data.py` passes (`check_data_output.txt`): 158 numbers in the DA rows' new text, each found in DATA-2 character for character; 23 quotations, each found in DATA-2.md; the two ppb ratios recomputed in exact fractions; AX1's quotation found at PRINCIPLES_DRAFT_v0.6.md:81 and the candidate's :76. Every row's new text was found in its file after writing.

## 0. FW4: a placement beside the author's words (no alarm; for the project manager)

The queue holds "what holds a nucleus" in `force-strong-overlap`. The author's words put the nucleus with the weak force: (30 November 2026, msg_914) "(a) particle - strong nuclear force, and (b) nucleus - weak nuclear force"; (1 December 2026, msg_965) "The overlap between particles causes the weak nuclear force. Isn't the weak nuclear force a force that keeps the nucleus together?".

| Premise of the placement | Label |
|---|---|
| The unified plan put the nucleus on both sides (UNI-42, UNI-43 strong; UNI-45 weak), never run | plan text (HINT for where to look) |
| msg_922: the weak mechanism waits until gravity and the strong force are finished | HINT (his word, standing: FW4) |
| Which force holds a nucleus | not derived on file; his question A1 |

No derivation stands on either side, so no result reads against his words and there is no ALARM. The held section says, in so many words, that it is a placement of the statement and not a reading of which force holds a nucleus. It quotes msg_914 and msg_965 and leaves A1 unchanged. It lists what is on file, each at its holder, and what is set aside under msg_922. **For the project manager:** when the msg_922 question goes to the author, tell him also that this statement is now written in the strong-force document, since his words place the nucleus with the weak force.

## 1. Rule 9, plainly

- **G4-1 (SC1) corrects a FALSE statement**, and says so at the place, in `space-charge-coupling` 3.7. As printed, "(z, J_Q) ↦ (−z, −J_Q) reverses F_z" was claimed for every member. It is false: Ω = z²/2 is a member, and F_z(−1, −1) = −1 against −F_z(1, 1) = +1 (CHECK-DRAFT-GENERAL-BATCH-4 3b, K6). It now reads as the check's exact iff. The reversal holds at (J_Q, z, λ) exactly when J_Q = 0 or ∂_zΩ(−z, λ) = ∂_zΩ(z, λ) (`uniform_turning_receiver_readings` (vi′)). It holds at every point exactly on the members with Ω(·, λ) − Ω(0, λ) odd in z (K5b), and EQP4's Ω_E and the second member are among them. A false statement carries no result, so nothing is weakened; the class where it holds is now exact.
- **G4-1, the rest:**
  - Most of it is strengthening. c1 now takes every index type, and (ii) holds for every q (OG5). c3 needs only closability, which is weaker than closedness, so it covers c2's class and more. GN1: c1 (i) holds at every point of every C² chart and is freezable now. SC2: e1 holds for every ω, with the rate clauses for μ_m, κ_E ≠ 0, every ω_{Q,m} and every differentiable λ. SC5: e1 reaches `receiver_power`'s strength (K7, K7b).
  - OG2 makes the frozen text exact. The frozen c4 (ii) and c6 (iii) said "a member of c2's class", and that depended on the GAPs, because c2's class has a complete family. So the fields and G-d at degree one stay frozen now, and the membership ((ii′), (iii′)) waits with the GAP. This is said at each place.
  - OG3 narrows what waits. Half of each GAP is pure mathematics now (For Codex), and only the energy domain is T1's.
  - Two short additions of mine beside the check's text, named here. At OG1, "(𝔟 the symmetric bilinear form of 𝔮)", since c2 names only 𝔮. At OG2, "c1 holds for every index type and G-d at degree one is in (ii), so neither waits", to show that nothing of the old clause is dropped.
- **DA1 to DA3 replace and add values as DATA-2 read them at their sources.** Each old text is kept, quoted, beside the new one.
  - Muon: BALDINI 16A, not BALDINI 16. BERTL 85's ± 0.3 is labelled the listing's increased systematic. The listing's "127 ppm" (L-MU p. 4) is its own typo for ppb: 1.48/11659207.05 = 29600000000/233184141 × 10⁻⁹. BARDIN 84's negative-muon row is confirmed used, so the hedge "as the extracted text aligns it" gives way to the confirmation.
  - Tau: ANASTASSOV 97 (1778.2 ± 0.8 ± 1.2 MeV) and BACINO 78B (1783 +3 −4 MeV, its recalibration IMPORT) are named, so 10 of the 13 readings on the node are used. BRANDELIK 78 is added to 3.3 and to a2. π⁻π⁺π⁻ν_τ (9.31 ± 0.05) % includes K⁰ decays; without K⁰ it is (9.02 ± 0.05) %. S044CTN is one measurement, 0.08 ± 0.13 ± 0.04 (BARATE 97D), not an OUR AVERAGE of ± 0.14.
  - Neutrinos: the scale factors 1.3 (inverted Δm²₃₂), 1.4 (sin²θ₁₃) and 1.2 (δ) are carried. The day-night asymmetry is now as printed, (2.86 ± 0.85 ± 0.32) × 10⁻², with the database's 0.029 ± 0.009 named as a rounding. The ratio 1.991 ± 0.001 behind S007NE is labelled IMPORT (`particle-z` 3.6, `particle-electron-neutrino`).
  - Every digit was checked by script.
- **CR2 keeps `cosmo-registered-edge` as a document** (working id). It holds R3.R, c1 if its a2 finds c1 is not a substitution, and the block on established physics at the cosmological merge. That block is where the observers' values are merged into one causal boundary, the step in focus now.
- **CU2 places the length at the source in `units-distance-velocity`** (3.8, held, not yet derived; a9 is its derivation task). Until it is derived, each row's distance stays labelled IMPORT. This is said at 3.8, at `cosmo-unregistered-amounts` w4 and H2, and at `cosmology-list` IX-4 (iv).
- **FW4** reads `unify-weak` d9 the same way as `force-weak-overlap` d1: msg_922's set-aside stands. Part I's a5 weak step, a6's solution, W-2, W-4 and U-2's factor input wait. Nothing among them is derived on file (`force-weak-overlap` PORT: "no statement of Part I is derived on file"), so nothing is weakened. Whether to lift the set-aside is the author's question.
- **FW2 is a strengthening:** F-2 now holds for every factor w ≥ 0 with Σp w > 0, and (iv) has the smaller hull over {p w > 0}.
- **Weakened: nothing. Cut: nothing.** Every list item, card and finding stands. Each replaced text is either kept, quoted, in its new text, or extended by a holder's mark, and the backups hold every old file.

## 2. The changes, by item

Each row's old and new text are the exact strings replaced. The line is the new text's first line in the changed file. A line break inside a text is shown as "(new line)", and a table pipe inside a cell as \|. The full old file is the backup beside each file (`SPEC.before_align7.md`; `library\SOURCE_FILE_ERRATA.before_align7.md`). Every changed SPEC's state line also gained one sentence naming its items; those sentences are not repeated here. A row whose item names several items stands under the first.

### Item FW1

`force-weak-overlap` holds what `unify-weak` Part I specified; `unify-weak` marks Part I a pointer (its line between the documents, the Part I heading, G8), its text kept and cited; `force-weak-overlap`'s line and H-1 say placed.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-weak-overlap` 13 | "From this file on, Part I's statements are held here (H-1)." | "From this file on, Part I's statements are held here (H-1; **placed** by SERIES-ALIGN-7, queue FW1, the project manager's decision: `unify-weak` Part I is a pointer here, its text kept as written and marked)." |
| 2 | `force-weak-overlap` 145 | "The plan's row for this id ("not started", next step "T0 SPEC after E1") picks this file up at the plan programs' next run." | "The plan's row for this id ("not started", next step "T0 SPEC after E1") picks this file up at the plan programs' next run. **Placed** (SERIES-ALIGN-7, queue FW1): this file holds them; `unify-weak` marks its Part I as a pointer here and keeps its text; its Part II cites 2.1 to 2.6 here." |
| 3 | `unify-weak` 17 | "Nothing in Part I depends on Part II." | "**Part I is held by `force-weak-overlap`** (SERIES-ALIGN-7, queue FW1, the project manager's decision): its statements stand in that SPEC, whose PORT maps every Part I item (nothing dropped); Part I below is a pointer there, kept as written and cited; where the two differ, that SPEC's text leads (its d1 holds the weak mechanism under msg_922: queue FW4). Nothing in Part I depends on Part II." |
| 4 | `unify-weak` 21 | "# PART I · force-weak-overlap" | "# PART I · force-weak-overlap (held by `docs\force-weak-overlap\SPEC.md`: SERIES-ALIGN-7, queue FW1; written here as it stood, cited)" |
| 5 | `unify-weak` 235 | "**Gate report (G8):** new proofs N = 3 (W-2, W-4, U-2; none can be frozen now) plus 3 call chains (W-1, W-3, U-1); specific S = 0; worked examples W = 0; toy calculations T = 0." | "**Gate report (G8):** new proofs N = 3 (W-2, W-4, U-2; none can be frozen now) plus 3 call chains (W-1, W-3, U-1); specific S = 0; worked examples W = 0; toy calculations T = 0. Since SERIES-ALIGN-7 (queue FW1), W-1 to W-4 stand in the G8 of their holder, `force-weak-overlap` (W-1, W-3 substitutions there; W-2, W-4 kept as written in its d1, under msg_922: queue FW4); this document's own are U-2 (a new proof, not freezable) and U-1 (a call chain)." |

### Item FW2

F-2 frozen with the factor ≥ 0 and the hull over {p w > 0}: `force-gravity-overlap` 3.2 and card F-2; `force-weak-overlap` 3.2, H-2 and G8 (no joining lemma); `force-electrostatic-overlap` E-1's quotation of F-2's inputs; `unify-weak` a2 marked applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-weak-overlap` 56 | "only if F-2 is frozen with w > 0 alone does W-1 stay, as one joining lemma." | "only if F-2 is frozen with w > 0 alone does W-1 stay, as one joining lemma. F-2 is frozen with a factor ≥ 0 (SERIES-ALIGN-7, queue FW2), so W-1 is F-2 by substitution and no joining lemma is needed." |
| 2 | `force-weak-overlap` 146 | "so one card serves gravity, the filter and the three other overlap documents." | "so one card serves gravity, the filter and the three other overlap documents. **Applied** (SERIES-ALIGN-7, queue FW2): `force-gravity-overlap` 3.2 and its card F-2 state it so." |
| 3 | `force-weak-overlap` 137 | "new proofs N = 0 (W-1, W-3 by substitution; one joining lemma only if F-2 keeps w > 0)" | "new proofs N = 0 (W-1, W-3 by substitution; one joining lemma only if F-2 keeps w > 0, and F-2 is frozen with w ≥ 0, queue FW2, so none)" |
| 4 | `unify-weak` 73 | "so that one card serves gravity, the filter and this force (fewest proofs, G7)." | "so that one card serves gravity, the filter and this force (fewest proofs, G7). **Applied** (SERIES-ALIGN-7, queue FW2: F-2 is frozen so at `force-gravity-overlap`)." |
| 5 | `force-gravity-overlap` 34 | "(ii) to (iv): card F-2. (I): `no_overlap_no_force`" | "(ii) to (iv): card F-2, frozen for every factor w ≥ 0 with Σp w > 0, (iv) over the hull of {x_i : p_i w_i > 0}, which is {x_i : p_i > 0} at w > 0 (SERIES-ALIGN-7, queue FW2, as `force-weak-overlap` 3.2 and `unify-weak` a2 state it: one card for gravity's w > 0, Granularity's filter and the combined factor v = w·g of the other overlap documents). (I): `no_overlap_no_force`" |
| 6 | `force-gravity-overlap` 45 | "*Inputs:* ι finite; p ≥ 0, Σp > 0; w > 0; x : ι → E. *Output:* 3.2 (i) to (iv)." | "*Inputs:* ι finite; p ≥ 0, Σp > 0; w ≥ 0 with Σp w > 0 (SERIES-ALIGN-7, queue FW2: frozen with the factor ≥ 0; before, "w > 0", now an instance); x : ι → E. *Output:* 3.2 (i) to (iv), (iv) with the hull over {x_i : p_i w_i > 0}." |
| 7 | `force-electrostatic-overlap` 73 | "*Inputs:* F-2's (ι finite; p ≥ 0 with Σp > 0; w > 0; x : ι → E), with w := w_a, E-3's factor, as a parameter." | "*Inputs:* F-2's (ι finite; p ≥ 0 with Σp > 0; w ≥ 0 with Σp w > 0, as F-2 is frozen: SERIES-ALIGN-7, queue FW2, before "w > 0"; x : ι → E), with w := w_a, E-3's factor, as a parameter." |

### Item FW3

`collapse-fusion`'s Requires cites `geometry-where-when-what` 3.5 and `momentum` M-1, M-2 directly; `force-weak-overlap` H-3 applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-weak-overlap` 147 | "fusion cites them; this file exports nothing further while d1 stands." | "fusion cites them; this file exports nothing further while d1 stands. **Applied** (SERIES-ALIGN-7, queue FW3)." |
| 2 | `collapse-fusion` 15 | "`force-weak-overlap` (it exports "the overlap of internal dimensions in a collision" to this id);" | "`geometry-where-when-what` 3.5 (the overlap's data, "the overlap of internal dimensions in a collision", held there by SERIES-ALIGN-3 G1) with `momentum` M-1, M-2 (the filter, above), cited directly (SERIES-ALIGN-7, queue FW3; before, `force-weak-overlap` "(it exports "the overlap of internal dimensions in a collision" to this id)", which exports nothing further while its d1 stands: its H-3);" |

### Item FW4

msg_922's set-aside stands; `unify-weak` d9, its project-manager line, U-2 and list (c) read so; `force-weak-overlap` H-4, MP-2, its table row and 3.5 say so. "What holds a nucleus" is held in a new section of `force-strong-overlap` (a placement, the author's words quoted, A1 unchanged: section 0), with E3, the meeting point and "For the author" (4) marked; `unify-strong` B.7 and `unify-weak` U-2 cite it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-weak-overlap` 29 | "\| What holds a nucleus \| the stability statement" | "\| What holds a nucleus (the statement held by `force-strong-overlap`: SERIES-ALIGN-7, queue FW4) \| the stability statement" |
| 2 | `force-weak-overlap` 71 | "No card: the hold of a nucleus is `unify-weak`'s U-2 on its inputs; (a) to (d) are its target's terms." | "No card: the hold of a nucleus is `unify-weak`'s U-2 on its inputs; (a) to (d) are its target's terms. The statement "what holds a nucleus" is held by `force-strong-overlap` (SERIES-ALIGN-7, queue FW4), cited." |
| 3 | `force-weak-overlap` 129 | "One holder for "what holds a nucleus" is A1's to settle (H-4 lists it); neither document derives it now." | "One holder for "what holds a nucleus" is A1's to settle (H-4 lists it); neither document derives it now. **Placed** (SERIES-ALIGN-7, queue FW4): held by `force-strong-overlap`, cited here and by `unify-weak` U-2; A1 stays with the author." |
| 4 | `force-weak-overlap` 148 | "A1 settles it, so `force-strong-overlap` and this file should name the same holder until then." | "A1 settles it, so `force-strong-overlap` and this file should name the same holder until then. **Decided** (SERIES-ALIGN-7, queue FW4): msg_922's set-aside stands, his specific word (msg_1427 and msg_1428's general words do not name it), so d1 stands as written and `unify-weak` d9 is read the same way; whether to lift it is the author's question (told by the project manager). "What holds a nucleus": held by `force-strong-overlap`; this file and `unify-weak` U-2 cite it." |
| 5 | `unify-weak` 170 | "The later word leads for the SPEC; the order of the derivations is the board's." | "The later word leads for the SPEC; the order of the derivations is the board's. **Read so** (SERIES-ALIGN-7, queue FW4, the project manager's decision): msg_922's set-aside of the weak mechanism stands, his specific word; msg_1427 and msg_1428's general words ("we can work on all the docs in the series"; "do it completely autonomously") do not name it. So the later word leads for writing the SPEC only; Part I's a5 (its weak step), a6 (its solution), W-2 and W-4, and U-2's factor input wait under msg_922, as `force-weak-overlap` d1 lists them; whether to lift the set-aside is the author's question (told by the project manager)." |
| 6 | `unify-weak` 244 | "differ in order; the later word leads for the SPEC." | "differ in order; the later word leads for the SPEC. Read so by the project manager (SERIES-ALIGN-7, queue FW4): msg_922's set-aside of the mechanism stands (d9)." |
| 7 | `unify-weak` 149 | "*Test:* with 𝒪 = 0 between two nucleons, the separated options are not removed by the filter (no hold from the overlap)." | "*Test:* with 𝒪 = 0 between two nucleons, the separated options are not removed by the filter (no hold from the overlap). The statement "what holds a nucleus" (UNI-42, UNI-43 in the plan's strong part; UNI-45 in its weak part) is held by `force-strong-overlap` (SERIES-ALIGN-7, queue FW4), cited; this card states the hold's condition on its inputs, its factor input waiting under msg_922 (d9)." |
| 8 | `unify-weak` 165 | "2 U-2 (not yet: W-2, the separated labels of a nucleus)." | "2 U-2 (not yet: W-2, the separated labels of a nucleus; W-2's weak step waits under msg_922, d9 as queue FW4 reads it)." |
| 9 | `force-strong-overlap` 81 | " (new line)  (new line) ## What is carried, and what needs the overlap" | " (new line)  (new line) ### What holds a nucleus, held here (SERIES-ALIGN-7, queue FW4) (new line)  (new line) The project manager's decision: the statement "what holds a nucleus", which the unified plan put on both sides (in its strong part UNI-42 STR-NUCLEONS, "Derive the residual interaction between two complete nucleons from their internal overlaps.", and UNI-43 STR-NUCLEI; in its weak part UNI-45 WEAK-OVERLAP, "Construct the weak overlap of complete particles in a prepared nucleus."; approved "go", msg_923, never run), is held in this document; `force-weak-overlap` (its table row, 3.5 and MP-2), `unify-weak` U-2 and `unify-strong` B.7 cite it here. It is a placement of the statement, not a reading of which force holds a nucleus: the author's words name the hold "weak" (30 November 2026, msg_914: "(a) particle - strong nuclear force, and (b) nucleus - weak nuclear force"; 1 December 2026, msg_965: "The overlap between particles causes the weak nuclear force. Isn't the weak nuclear force a force that keeps the nucleus together?"), and which phenomenon "the weak nuclear force" names is his question A1 (`unify-weak` b1), unchanged. On file, each at its holder and cited: the stability statement (`collapse-decay` 3.4, D-1); the offset's direction for every factor (F-2 (iii), `force-gravity-overlap`; with v = w·g, `force-weak-overlap` 3.2); Granularity's filter on overlapped options (`momentum` M-1, M-2); the constraints the observations of nuclei put on any mechanism, in the offset's terms (`force-weak-overlap` 3.5 (a) to (d)); 2.4 here (`unify-strong` A.5: separately prepared colour wholes have zero free separation work), which bears on whether colour adds to the hold between nucleons; the nucleus as one complex standing wave (`unify-weak` V3.2, DT-4); the hold's condition on its inputs (`unify-weak` U-2, not freezable). Not yet understood, and set aside by the author's word of 30 November 2026 (msg_922; `force-weak-overlap` d1): how the overlap between nucleons sets the factor, which route leads at which separation, the fall-off and the reach. No card and no derivation here: the statement waits where the mechanism waits. (new line)  (new line) ## What is carried, and what needs the overlap" |
| 10 | `force-strong-overlap` 125 | "question A1 is the weak SPEC's. Not this document's." | "question A1 is the weak SPEC's. Not this document's. Since SERIES-ALIGN-7 (queue FW4) the statement "what holds a nucleus" is held here as a placement (section "What holds a nucleus, held here"); this block is written with it, the name staying his question A1." |
| 11 | `force-strong-overlap` 163 | "(4) Which force holds a nucleus is your question A1, the weak SPEC's." | "(4) Which force holds a nucleus is your question A1, the weak SPEC's. The statement is held in this document as a placement since SERIES-ALIGN-7 (queue FW4); your words (msg_914 (b), msg_965) stand beside it, and A1 is unchanged." |
| 12 | `force-strong-overlap` 131 | "3.5 has no counterpart between particles, where the supports differ." | "3.5 has no counterpart between particles, where the supports differ. What holds a nucleus: held here (section "What holds a nucleus, held here": SERIES-ALIGN-7, queue FW4), cited there." |
| 13 | `unify-strong` 49 | "This document states only A.5." | "This document states only A.5. The statement is held by `force-strong-overlap` (SERIES-ALIGN-7, queue FW4), cited." |

### Item FW5

STUB:force-from-odds is held by `force-gravity-overlap` (a card line beside F-4: F-2 with F-4); `force-weak-overlap` (MP-1, H-5, list (c)), `force-strong-overlap` (two places), `unify-strong` (two places), `force-electrostatic-overlap`, `unify-electrostatics` and `lib-functions` K3 cite it there.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-weak-overlap` 128 | "one statement for all, F-2 with F-4 (H-5)." | "one statement for all, F-2 with F-4 (H-5; held by `force-gravity-overlap` since SERIES-ALIGN-7, queue FW5)." |
| 2 | `force-weak-overlap` 149 | "proposed `force-gravity-overlap` (F-2 with F-4), the others citing." | "proposed `force-gravity-overlap` (F-2 with F-4), the others citing. **Placed** (SERIES-ALIGN-7, queue FW5)." |
| 3 | `force-weak-overlap` 90 | "5 STUB:force-from-odds (H-5)." | "5 STUB:force-from-odds (held by `force-gravity-overlap`: queue FW5)." |
| 4 | `force-gravity-overlap` 49 | "- **F-6 `overlap_gives_clock_rate`**" | "- **STUB:force-from-odds** (`Proofs/General/ForceFromOdds.lean`, ROOT-G, "to state": "The exact offset of the collapse's centre for a wave of any spread, and the acceleration it gives."): **held here** (SERIES-ALIGN-7, queue FW5, the project manager's decision): its offset is F-2 and its acceleration F-4; `force-electrostatic-overlap`, `force-weak-overlap`, `force-strong-overlap`, `unify-strong` and `lib-functions` cite it here. (new line) - **F-6 `overlap_gives_clock_rate`**" |
| 5 | `force-electrostatic-overlap` 100 | "the stub `ForceFromOdds`, which is F-2 with F-4 at `force-gravity-overlap`;" | "the stub `ForceFromOdds`, which is F-2 with F-4 at `force-gravity-overlap` (held there: SERIES-ALIGN-7, queue FW5);" |
| 6 | `force-strong-overlap` 81 | "STUB:force-from-odds (ROOT-G; cited, not imported: the two roots cannot share definitions, B10)." | "STUB:force-from-odds (ROOT-G; held by `force-gravity-overlap`, SERIES-ALIGN-7, queue FW5; cited, not imported: the two roots cannot share definitions, B10)." |
| 7 | `force-strong-overlap` 118 | "this id calls its offset part (F-2) and, only in the distance branch, its acceleration part (F-4)." | "this id calls its offset part (F-2) and, only in the distance branch, its acceleration part (F-4). Held by `force-gravity-overlap` (SERIES-ALIGN-7, queue FW5)." |
| 8 | `unify-strong` 78 | "STUB:force-from-odds (ROOT-G; cited, not imported: the two roots cannot share definitions, B10)." | "STUB:force-from-odds (ROOT-G; held by `force-gravity-overlap`, SERIES-ALIGN-7, queue FW5; cited, not imported: the two roots cannot share definitions, B10)." |
| 9 | `unify-strong` 21 | ""to state", whose ids are the four force-overlap documents)" | ""to state", whose ids are the four force-overlap documents; held there since SERIES-ALIGN-7, queue FW5)" |
| 10 | `lib-functions` 143 | "`General/ForceFromOdds.lean` (its stub: "the documents on forces");" | "`General/ForceFromOdds.lean` (its stub: "the documents on forces"; held by `force-gravity-overlap`, F-2 with F-4: SERIES-ALIGN-7, queue FW5);" |
| 11 | `unify-electrostatics` 242 | "the `ForceFromOdds` stub (stubs.json → `Proofs/General/ForceFromOdds.lean`, not present);" | "the `ForceFromOdds` stub (stubs.json → `Proofs/General/ForceFromOdds.lean`, not present; held by `force-gravity-overlap`, F-2 with F-4: SERIES-ALIGN-7, queue FW5);" |

### Item FW6

`unify-weak`'s "Missing on this laptop" and S8 are corrected with D06's path (`...\PHYSICS_SPRINT_ONE_v0.1\wp8_docs\text\D06.txt`, 242 lines, checked on disk); `force-weak-overlap` H-6 applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-weak-overlap` 150 | "is out of date: `wp8_docs\text\D06.txt` exists." | "is out of date: `wp8_docs\text\D06.txt` exists. **Applied** (SERIES-ALIGN-7, queue FW6): `unify-weak` names the path." |
| 2 | `unify-weak` 5 | "Not read; not looked for elsewhere." | "Not read; not looked for elsewhere. **Corrected** (SERIES-ALIGN-7, queue FW6; `force-weak-overlap` H-6): it is on this laptop, `RULES\PHYSICS_SPRINT_ONE_v0.1\wp8_docs\text\D06.txt` ("D06 · Weak standing-wave coupling · Document 06", 242 lines; HINT), read by `force-weak-overlap` (its PORT, and d1 (vii))." |
| 3 | `unify-weak` 233 | "S8 the author's Document 06 of 10 November (an operator-valued overlap; HINT; missing on this laptop)." | "S8 the author's Document 06 of 10 November (an operator-valued overlap; HINT; on this laptop at `PHYSICS_SPRINT_ONE_v0.1\wp8_docs\text\D06.txt`: SERIES-ALIGN-7, queue FW6, which corrects "missing on this laptop")." |

### Item AX1

E14's and E19's places gain PRINCIPLES_DRAFT_v0.6.md:81 and the v0.7 candidate's :76 in the errata table and under "Printed now" (the quotation checked by script at both lines); the live draft only on the author's yes, the candidate at its next version; `lib-axioms` For the controlling session 4 marked applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-axioms` 162 | "4. **Errata:** E14's places add PR6:81 and the candidate's :76 (E19's DATA-1 list already names both for its figure)." | "4. **Errata:** E14's places add PR6:81 and the candidate's :76 (E19's DATA-1 list already names both for its figure). **Applied** (SERIES-ALIGN-7, queue AX1): `library\SOURCE_FILE_ERRATA.md` lists both places at E14 and E19, in its table and under "Printed now"; the live draft changes only on the author's yes." |
| 2 | `library/SOURCE_FILE_ERRATA.md` 22 | "\| E14 \| found while applying C5; not in the check \| ANCHORS_v0.2.md:85 \|" | "\| E14 \| found while applying C5; not in the check \| ANCHORS_v0.2.md:85; PRINCIPLES_DRAFT_v0.6.md:81; edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md:76 (added by SERIES-ALIGN-7, queue AX1) \|" |
| 3 | `library/SOURCE_FILE_ERRATA.md` 26 | "\| E19 \| `lib-anchors` T.4.1; written by DATA-1 (5 December 2026) \| ANCHORS_v0.2.md:85 \|" | "\| E19 \| `lib-anchors` T.4.1; written by DATA-1 (5 December 2026) \| ANCHORS_v0.2.md:85; PRINCIPLES_DRAFT_v0.6.md:81; edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md:76 (added by SERIES-ALIGN-7, queue AX1) \|" |
| 4 | `library/SOURCE_FILE_ERRATA.md` 261 | "- “Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85) (new line)  (new line) **Correct:** From the exact route:" | "- “Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85) (new line) - “lie 0.86093497799148987475% and 0.82432485874311616493% below the exact ħ” (PRINCIPLES_DRAFT_v0.6.md:81; the same line in `edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`:76; added by SERIES-ALIGN-7, queue AX1) (new line)  (new line) **Correct:** At PRINCIPLES_DRAFT_v0.6.md:81 and the candidate's line 76, the first figure as below and the second as E19 gives it (with D2); the live draft changes only on the author's yes, the candidate at its next version. From the exact route:" |
| 5 | `library/SOURCE_FILE_ERRATA.md` 354 | "- “Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85) (new line)  (new line) **What is wrong.**" | "- “Times 2π the routes are 6.5690239944123968199 and 6.5714498065957927146 × 10⁻²⁷ erg s” (ANCHORS_v0.2.md:85) (new line) - “lie 0.86093497799148987475% and 0.82432485874311616493% below the exact ħ” (PRINCIPLES_DRAFT_v0.6.md:81; the same line in `edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`:76; added by SERIES-ALIGN-7, queue AX1; the second figure is this entry's, corrected as below with D2; the live draft changes only on the author's yes) (new line)  (new line) **What is wrong.**" |

### Item AX2

`lib-axioms` For the controlling session 1: line 1003's "Line today" confirmed to read 90 at that page's next release (the page itself is not edited: next release).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-axioms` 159 | "AXIOMS_GR v0.1's line 1003: 90 (queue L3)." | "AXIOMS_GR v0.1's line 1003: 90 (queue L3). **Confirmed** (SERIES-ALIGN-7, queue AX2): its "Line today" reads 90 at that page's next release." |

### Item AX3

`lib-axioms` For the controlling session 2: the decision recorded (a separate task, AXIOMS-B2; change 5 with alert C1 to the author).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-axioms` 160 | "Change 5 and the five waiting items stay his. Yours to read and decide; nothing applied here." | "Change 5 and the five waiting items stay his. Yours to read and decide; nothing applied here. **Decided** (SERIES-ALIGN-7, queue AX3): a separate task, AXIOMS-B2, checks changes 1 to 4 against msg_1236 5 (b); change 5, with alert C1 beside it, goes to the author." |

### Item FE1

`force-electrostatic-overlap` holds E-1, E-3 to E-6, the separation statements and Ω₀ (its "What changes" and H-1: placed); `unify-electrostatics`' first part is marked a pointer (its line, its heading, its lists' heading, a G8 line counting only Q-1 to Q-7 as its own), Q-1 to Q-7 staying there.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-electrostatic-overlap` 17 | "Its content is held here now, with the changes P-1 to P-9 (PORT)." | "Its content is held here now, with the changes P-1 to P-9 (PORT). **Placed** (SERIES-ALIGN-7, queue FE1, the project manager's decision, build row 28 before row 60): this document holds the electric force read as the offset of the Collapse's odds (E-1, E-3 to E-6, the separation statements and Ω₀ placed by Q3); that first part is a pointer here, its text kept as written and marked; Q-1 to Q-7 stay in `unify-electrostatics`." |
| 2 | `force-electrostatic-overlap` 157 | "Until then the same statements stand in two files, and that first part still carries msg_66 (P-1)." | "Until then the same statements stand in two files, and that first part still carries msg_66 (P-1). **Placed** (SERIES-ALIGN-7, queue FE1): as proposed; where the two differ (P-1 to P-9), this file leads." |
| 3 | `unify-electrostatics` 14 | "The first part exports exactly one result to the second: the static offset, O2.4 to O2.7." | "The first part exports exactly one result to the second: the static offset, O2.4 to O2.7. **The first part is held by `force-electrostatic-overlap`** (SERIES-ALIGN-7, queue FE1, the project manager's decision, build row 28 before row 60): its own SPEC holds E-1, E-3 to E-6, the separation statements and Ω₀ (Q3), with the changes P-1 to P-9 (where they differ, that SPEC leads); the first part below stays as written, cited; Q-1 to Q-7 stay here." |
| 4 | `unify-electrostatics` 18 | "## First part · `force-electrostatic-overlap`" | "## First part · `force-electrostatic-overlap` (held by `docs\force-electrostatic-overlap\SPEC.md`: SERIES-ALIGN-7, queue FE1; written here as it stood, cited)" |
| 5 | `unify-electrostatics` 197 | "### The four lists (first part)" | "### The four lists (first part; held by `force-electrostatic-overlap` with it: queue FE1)" |
| 6 | `unify-electrostatics` 493 | "- S = 0; worked examples W = 0; toy calculations T = 0." | "- S = 0; worked examples W = 0; toy calculations T = 0. (new line) - Since SERIES-ALIGN-7 (queue FE1): E-1, E-3, E-4's structure, E-4's selection, E-5 and E-6 stand in the G8 of their holder, `force-electrostatic-overlap`; this document's own, Q-1 to Q-7: new proofs N = 4 (Q-3, Q-4, Q-5, Q-7), plus 1 call chain (Q-1), 1 re-gate (Q-2) and 1 instance (Q-6)." |
| 7 | `pattern-charge-coupling` 66 (FE1, FE2) | "(its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`; E-3, O3.5: queue Q3)" | "(its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`; E-3, O3.5: queue Q3; since SERIES-ALIGN-7, its own `docs\force-electrostatic-overlap\SPEC.md`, queue FE1, with `radial_comparison` held by `geometry-where-when-what`, queue FE2)" |

### Item FE2

`inverse_square_iff` and `radial_comparison`, one statement in two forms, held by `geometry-where-when-what` (a paragraph before 3.5, its statements copied from `force-electrostatic-overlap` 3.6 (i), 3.8 (iii)); `force-electrostatic-overlap` 3.8 (iii) and H-2, `space-charge-coupling` H5 and `pattern-charge-coupling`'s row cite it. The Lean's move is Lean task L2 (listed).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-electrostatic-overlap` 70 | "(mathematics; GENERAL; the pointwise form of `inverse_square_iff`)." | "(mathematics; GENERAL; the pointwise form of `inverse_square_iff`; the one statement in two forms is held by `geometry-where-when-what`: SERIES-ALIGN-7, queue FE2)." |
| 2 | `force-electrostatic-overlap` 158 | "`radial_comparison` and `inverse_square_iff` hold one statement in two forms: one holder to choose." | "`radial_comparison` and `inverse_square_iff` hold one statement in two forms: one holder to choose. **Placed** (SERIES-ALIGN-7, queue FE2): one holder, `geometry-where-when-what`, which holds the separation comparison; the Lean's move out of the up quark's case file is Lean task L2 (listed)." |
| 3 | `geometry-where-when-what` 62 | "**3.5 (G) The overlap's data on an internal space, and its split**" | "**One statement on a separation, held here beside the separation comparison** (SERIES-ALIGN-7, queue FE2, the project manager's decision). `inverse_square_iff` (DIST-1): for Q ≠ 0, −QK′ = Qk/r² on an open connected set of positive separations exactly when K = k/r + b there; and `Patterns.Analysis.Receivers.radial_comparison`: for q_A q_B ≠ 0, −q_A q_B K′(R) = k q_A q_B/R² exactly when K′(R) = −k/R², its pointwise form. They state one thing in two forms (mathematics; GENERAL), and this document is its one holder: `force-electrostatic-overlap` 3.6 (i) and 3.8 (iii), `space-charge-coupling` H5 and `pattern-charge-coupling`'s moving-out row cite it here. Its reading as a force stands on the pair-energy route (U = q_A q_B K(d): premise K, UNTRACED; F = −dU/dd, EP-15, IMPORT under F1), as `force-electrostatic-overlap` 3.6 labels it; held here is the mathematics only. The Lean of the separation statements leaves the up quark's case file for one general file: Lean task L2 (listed). (new line)  (new line) **3.5 (G) The overlap's data on an internal space, and its split**" |
| 4 | `space-charge-coupling` 142 (FE2, FE1) | "and E-3's card is in `unify-electrostatics`' SPEC: one name to place." | "and E-3's card is in `unify-electrostatics`' SPEC: one name to place. **Placed since** (SERIES-ALIGN-7, queues FE1, FE2): `separation_reciprocal` and `Leaf.separation_comparison` are held by `force-electrostatic-overlap` 3.8 (Q3), whose own SPEC now holds E-3 (FE1); `radial_comparison`, with `inverse_square_iff`, by `geometry-where-when-what` (FE2)." |

### Item FE3

"The separation comparison" names `Decay.Boundary.apart` only; Ω₀ is "the charge coupling's separation dependence Ω₀": recorded at `geometry-where-when-what` For the controller 4 (as G4 for "apart"), applied in `space-charge-coupling` 3.9 and n5's line; `force-electrostatic-overlap` H-3 applied. The Lean names stay.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-electrostatic-overlap` 159 | "and "the charge coupling's separation dependence Ω₀" here; the Lean names stay." | "and "the charge coupling's separation dependence Ω₀" here; the Lean names stay. **Applied** (SERIES-ALIGN-7, queue FE3): `geometry-where-when-what` For the controller 4 records it; `space-charge-coupling` 3.9 and n5's line use the new name." |
| 2 | `geometry-where-when-what` 135 (FE3, FE2) | "the library's wording changes at its next edition (the Geometry candidate carries it: SERIES-ALIGN-3)." | "the library's wording changes at its next edition (the Geometry candidate carries it: SERIES-ALIGN-3). **And "separation comparison"** (SERIES-ALIGN-7, queue FE3, decided here as G4 decided "apart"): the words stay only for `Decay.Boundary.apart`, held here (a2); Ω₀(d; q_s) of `force-electrostatic-overlap` 3.8 and `space-charge-coupling` 3.9 is "the charge coupling's separation dependence Ω₀"; the Lean names (`Leaf.separation_comparison`) stay. **And `inverse_square_iff` with `radial_comparison`** (queue FE2): held here, before 3.5." |
| 3 | `space-charge-coupling` 49 | "On a supplied separation comparison U = J_QΩ₀(d; q_s):" | "On a supplied charge coupling's separation dependence Ω₀ (the name since SERIES-ALIGN-7, queue FE3; before, "separation comparison", which now names `Decay.Boundary.apart` only), U = J_QΩ₀(d; q_s):" |
| 4 | `space-charge-coupling` 149 | "n5: the separation comparison Ω₀, parts" | "n5: the charge coupling's separation dependence Ω₀ (queue FE3's name; before, "the separation comparison Ω₀"), parts" |

### Item FE4

Listed: the plan programs (PLAN-TOOLS-2); `force-electrostatic-overlap` H-4 marked so.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-electrostatic-overlap` 160 | "This SPEC names the draft by its title and writes no short id near an object file's name except the rows it means (D-13; M-6 and TM-5 in 3.7)." | "This SPEC names the draft by its title and writes no short id near an object file's name except the rows it means (D-13; M-6 and TM-5 in 3.7). Listed (SERIES-ALIGN-7, queue FE4): the plan programs (PLAN-TOOLS-2)." |

### Item DA1

`particle-muon` 3.6, 3.8 and a1, at DATA-2 M7, M15, M23, M24.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-muon` 41 | "as the extracted text aligns it, the average takes in BARDIN 84's negative-muon 2.197025 ± 0.000155 μs beside the positive ones," | "the average takes in BARDIN 84's negative-muon 2.197025 ± 0.000155 μs beside the positive ones (confirmed: the "−" sign and the use in OUR AVERAGE belong to this row, read row-whole on the listing's PDF, p. 2, and in the database's flags A, F: DATA-2 M7, SERIES-ALIGN-7, queue DA1; before, "as the extracted text aligns it")," |
| 2 | `particle-muon` 41 | "(BALDINI 16, μ⁺, E_e > 45 MeV, E_γ > 40 MeV, a subset of the first)" | "(BALDINI 16A, EPJ C76 108, μ⁺, E_e > 45 MeV, E_γ > 40 MeV, a subset of the first; the document ID as the listing prints it beside the value, L-MU p. 5, DATA-2 M23, queue DA1: before, "BALDINI 16", which is EPJ C76 434, the e⁻γ limit, though the listing's note writes "BALDINI 16")" |
| 3 | `particle-muon` 41 | "(3.4 ± 0.2 ± 0.3) × 10⁻⁵ (BERTL 85, p_T > 17 MeV/c)" | "(3.4 ± 0.2 ± 0.3) × 10⁻⁵ (BERTL 85, p_T > 17 MeV/c; the ± 0.3 systematic is the listing's, not BERTL 85's own: its note 1, "Systematic error was increased by us.", L-MU pp. 5–6, DATA-2 M24, queue DA1)" |
| 4 | `particle-muon` 39 | "11659207.10 ± 1.62 (Runs 4 to 6 alone, the listing's note 2)" | "11659207.10 ± 1.62 (Runs 4 to 6 alone, the listing's note 2, L-MU p. 4, which also prints "AGUILLARD 25 quote the combined value from all RUNS 1–6 (at 127 ppm precision)": "ppm" is the listing's own typo for ppb, since 1.48/11659207.05 = 29600000000/233184141 × 10⁻⁹ = 126.938306666404… × 10⁻⁹ (127 ppb) and 1.62/11659207.10 = 16200000000/116592071 × 10⁻⁹ = 138.945983728173… × 10⁻⁹ (139 ppb, as the note prints), 15 digits shown, and the database titles the paper "…to 127 ppb"; the values are unaffected: DATA-2 M15, SERIES-ALIGN-7, queue DA1)" |
| 5 | `particle-muon` 70 | "note 2's "127 ppm" beside 1.48 on 11659207.05 in units of 10⁻¹⁰)." | "note 2's "127 ppm" beside 1.48 on 11659207.05 in units of 10⁻¹⁰). Read by DATA-2 (5 December 2026): M7, M15, M23, M24 applied at 3.6 and 3.8 (queue DA1)." |

### Item DA2

`particle-tau` 3.3, 3.4, 3.8 and a2, at DATA-2 T1, T3, T13, T16.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-tau` 38 | "The listing's header: "FELDMAN 78 ruled out J = 3/2. KIRKBY 79 also ruled out J=integer, J = 3/2." (sources not reached: a2)." | "The listing's header (L-TAU p. 1): "BRANDELIK 78 ruled out pointlike spin-0 or spin-1 particle. FELDMAN 78 ruled out J = 3/2. KIRKBY 79 also ruled out J=integer, J = 3/2." (sources not reached: a2; BRANDELIK 78's sentence added by SERIES-ALIGN-7, queue DA2, DATA-2 T1)." |
| 2 | `particle-tau` 38 | "S044CTT 1.01 ± 0.12 and S044CTN 0.08 ± 0.14, OUR AVERAGE (the Spin pattern page, IMPORT reductions)" | "S044CTT 1.01 ± 0.12, OUR AVERAGE (ABREU 97G, BARATE 97D), and S044CTN 0.08 ± 0.13 ± 0.04, one measurement (BARATE 97D; the listing prints no OUR AVERAGE line for it, and the database's 0.08 ± 0.14, 0.08 ± 0.1360147050873544, is the two parts joined in quadrature: L-Z p. 47, DATA-2 T16, SERIES-ALIGN-7, queue DA2; before, "S044CTN 0.08 ± 0.14, OUR AVERAGE") (the Spin pattern page, IMPORT reductions)" |
| 3 | `particle-tau` 39 | "whose notes print "Result assumes mν = 0" (IMPORT: the daughter neutrino's rest energy set to zero)." | "whose notes print "Result assumes mν = 0" (IMPORT: the daughter neutrino's rest energy set to zero). Two more used readings, named here (SERIES-ALIGN-7, queue DA2; DATA-2 T3, L-TAU p. 1): ANASTASSOV 97 1778.2 ± 0.8 ± 1.2 MeV (CLEO, "Ecm = 10.6 GeV"; no note states its kind), and BACINO 78B 1783 +3 −4 MeV (DELCO, "Ecm = 3.1–7.4 GeV"; its note 7: a reading from the e± X∓ threshold, its published value raised by 1 MeV on ZHOLENTZ 80's ψ(2S) reading to remove the SPEAR energy calibration's uncertainty, that recalibration IMPORT): a fourth threshold reading. So 10 of the 13 readings on the node are used; the pairing of every named row is confirmed row-whole and in the database (DATA-2 T3)." |
| 4 | `particle-tau` 43 | "π⁻π⁺π⁻ν_τ (9.31 ± 0.05) %;" | "π⁻π⁺π⁻ν_τ (9.31 ± 0.05) %, which includes K⁰ decays: the listing prints it as "Γ67/Γ = (0.34598Γ36+Γ70+0.0153Γ178)/Γ", taking in 0.34598 × Γ(π⁻K̄⁰ν_τ) (the K⁰_S → π⁺π⁻ share) and 0.0153 × Γ(π⁻ων_τ); without K⁰, Γ68 "(ex.K0)" is (9.02 ± 0.05) %, database 0.09015833202 ± 0.0005119491116 (L-TAU p. 42, DATA-2 T13, SERIES-ALIGN-7, queue DA2);" |
| 5 | `particle-tau` 75 | "FELDMAN 78 and KIRKBY 79 (J = 3/2);" | "BRANDELIK 78 (pointlike spin 0 or spin 1: queue DA2), FELDMAN 78 and KIRKBY 79 (J = 3/2);" |

### Item DA3

`particle-electron-neutrino` (the S067 line and "For the series") and `particle-z` 3.6, at DATA-2 N2, N7, N8, N9, N10.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-electron-neutrino` 39 | "−4.077315199205133 × 10⁻⁵). The model's other table entries" | "−4.077315199205133 × 10⁻⁵; "Error includes scale factor of 1.3.", L-NUMIX p. 36, database 1.259586: DATA-2 N7, SERIES-ALIGN-7, queue DA3). The model's other table entries" |
| 2 | `particle-electron-neutrino` 39 | "sin²θ₁₃ 0.0217 ± 0.0007 (AC; "derived from the reactor ν̄_e disappearance");" | "sin²θ₁₃ 0.0217 ± 0.0007 (AC; "derived from the reactor ν̄_e disappearance"; printed (2.17 ± 0.07) × 10⁻² with "Error includes scale factor of 1.4.", L-NUMIX p. 45, database 1.430974: DATA-2 N8, queue DA3);" |
| 3 | `particle-electron-neutrino` 39 | "looking at ν_e appearance", the listing's spelling);" | "looking at ν_e appearance", the listing's spelling; "Error includes scale factor of 1.2.", L-NUMIX p. 52, database 1.192008: DATA-2 N9, queue DA3);" |
| 4 | `particle-electron-neutrino` 39 | "the B8 day-night asymmetry 0.029 ± 0.009 (AC);" | "the B8 day-night asymmetry (2.86 ± 0.85 ± 0.32) × 10⁻², as the listing prints it (statistical, then systematic; ABE 24B, "SK combined; Based on φES", the one used row; L-NUMIX p. 16: DATA-2 N10, SERIES-ALIGN-7, queue DA3), where the database displays 0.029 ± 0.009 (AC), a rounding;" |
| 5 | `particle-electron-neutrino` 49 | "both IMPORT through the width per species, read no index)" | "both IMPORT through the width per species, read no index; behind S007NE the model ratio "(Γν/Γℓ)SM = 1.991±0.001", IMPORT: L-NNT p. 1, DATA-2 N2, queue DA3)" |
| 6 | `particle-z` 37 | "Both divide by one model species width or cross section (IMPORT);" | "Both divide by one model species width or cross section (IMPORT; for S007NE the review prints the ratio used, "(Γν/Γℓ)SM = 1.991±0.001, is used instead of (Γν)SM", with Nν = (Γinv/Γℓ)(Γℓ/Γν)SM, its digits IMPORT: L-NNT p. 1, DATA-2 N2, SERIES-ALIGN-7, queue DA3);" |

### Item CR1

`cosmology-list` c1, c2 become citations of `unify-gravity` UG-1, UG-2 (their port text kept, marked not to be run; list (c)'s count says 4 to write); `cosmo-registered-edge` H1 applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `cosmology-list` 114 | "**(c) Lean to write, in order (6), each by the one Lean writer of ROOT-G.**" | "**(c) Lean to write, in order (6 listed; c1 and c2 are citations of `unify-gravity` UG-1, UG-2 since SERIES-ALIGN-7, queue CR1, so 4 to write here), each by the one Lean writer of ROOT-G.**" |
| 2 | `cosmology-list` 115 | "- c1 Port OE-1 to OE-5 (`OverlapEdge.lean`) to `Proofs/General/RegisteredEdge.lean`, statements as checked." | "- c1 **A citation** (SERIES-ALIGN-7, queue CR1, as SERIES-ALIGN-6 UG1 placed them): OE-1 to OE-5 are held by `unify-gravity` UG-1, cited, never ported twice; as written before, not to be run: Port OE-1 to OE-5 (`OverlapEdge.lean`) to `Proofs/General/RegisteredEdge.lean`, statements as checked." |
| 3 | `cosmology-list` 116 | "- c2 Port `clock_map`, `free_family_edges`, `own_depth_reading`" | "- c2 **A citation** (queue CR1): EdgeClock's statements are held by `unify-gravity` UG-2, cited; as written before, not to be run: Port `clock_map`, `free_family_edges`, `own_depth_reading`" |
| 4 | `cosmo-registered-edge` 170 | "Proposed: the cosmology list's c1, c2 become citations of UG-1, UG-2, in the plan programs' source as CO1." | "Proposed: the cosmology list's c1, c2 become citations of UG-1, UG-2, in the plan programs' source as CO1. **Applied** (SERIES-ALIGN-7, queue CR1): `cosmology-list` c1, c2 are citations of UG-1, UG-2; the plan programs' source is listed (CO1)." |

### Item CR2

`cosmo-registered-edge` H2 and `cosmology-list` For the controller 2: it stands as a document (working id).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `cosmology-list` 154 | "Documents 10 and 11 stay in Part I (msg_1354), called, not repeated." | "Documents 10 and 11 stay in Part I (msg_1354), called, not repeated. `cosmo-registered-edge` stands as a document (working id; SERIES-ALIGN-7, queue CR2): it holds R3.R, its c1 if its a2 finds c1 is not a substitution, and the block on established physics at the cosmological merge; revisited only if its own content turns out to be a substitution." |
| 2 | `cosmo-registered-edge` 171 | "whether it stands as a document or as a section is the controller's to place before the build." | "whether it stands as a document or as a section is the controller's to place before the build. **Decided** (SERIES-ALIGN-7, queue CR2, the project manager's decision): it stands as a document (working id); it holds the composed return R3.R, c1 if a2 finds it is not a substitution, and the block on established physics at the cosmological merge (the step in focus now: merging the observers' values into one causal boundary); the derivations it rests on are cited; revisited only if its own content turns out to be a substitution." |

### Item CR3

`object-collapse` 3.7 and d3 cite `cosmo-registered-edge` for the complete definition of the domain's edge (msg_992); its H5 placed.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `cosmo-registered-edge` 174 | "`cosmo-shift`, `cosmo-earliest-registered` and `cosmo-unregistered-amounts` call R3.R." | "`cosmo-shift`, `cosmo-earliest-registered` and `cosmo-unregistered-amounts` call R3.R. **Placed** (SERIES-ALIGN-7, queue CR3): `object-collapse` 3.7 and its d3 cite this document for the complete definition of the domain's edge." |
| 2 | `object-collapse` 47 | "The complete definition of the edge: d3." | "The complete definition of the edge: d3; the cosmology work the author tied it to (msg_992) is `cosmo-registered-edge` (the registration edge with its return R3.R), cited here for it (SERIES-ALIGN-7, queue CR3)." |
| 3 | `object-collapse` 84 | ""I think the cosmology work will be required in order for us to get the complete definition."" | ""I think the cosmology work will be required in order for us to get the complete definition." (Cited for it: `cosmo-registered-edge`, SERIES-ALIGN-7, queue CR3.)" |

### Item CU1

Listed: Part I tasks (holders for Document 6's NU-1, NU-4, NU-5; disc galaxies turn, outside R's class).

(No row of its own: listed, section 4.)

### Item CU2

`units-distance-velocity` 3.8 (held, not yet derived) and a9 (its derivation task; list (a) now 9); `cosmo-unregistered-amounts` w4 and H2 and `cosmology-list` IX-4 (iv) cite it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `cosmology-list` 84 | "set beside the registered amounts with (ii) and (iii)." | "set beside the registered amounts with (ii) and (iii). Every radius of these rows holds a distance read from the angle and the brightness received: held by `units-distance-velocity` 3.8 (SERIES-ALIGN-7, queue CU2), cited; until derived, each row's distance stays labelled IMPORT." |
| 2 | `units-distance-velocity` 46 | " (new line)  (new line) **Function cards.** "Q1" is the first question of the Codex–Claude division." | " (new line)  (new line) **3.8 (G), held here; not yet derived** (SERIES-ALIGN-7, queue CU2, the project manager's decision: how a distance is read). The length at the source, read from the angle and the brightness an observer receives: for an arrangement every part of which is still, the spreading of a bundle of rays on the rulers (Document 6, 3.6 (a), last sentence, as `cosmo-unregistered-amounts` w4 names it); for a length read from a shift, `cosmology-list` c5 `shift_with_distance` (not freezable), cited. Every radius of the cosmology rows (CO-20 to CO-24, and CO-05 to CO-07) holds such a distance, imported with the rows' models; until this statement is derived, each row's distance stays labelled IMPORT. The cosmology documents (`cosmo-unregistered-amounts` w4 and H2, `cosmology-list` IX-4 (iv)) cite it here. Its derivation: a9. (new line)  (new line) **Function cards.** "Q1" is the first question of the Codex–Claude division." |
| 3 | `units-distance-velocity` 58 | "**(a) Solvable now (8).**" | "**(a) Solvable now (9; a9 added by SERIES-ALIGN-7, queue CU2).**" |
| 4 | `units-distance-velocity` 58 | "AN-3's two tallies (objects-framework H8)." | "AN-3's two tallies (objects-framework H8). a9 DERIVE-SOURCE-LENGTH (T1, Claude, general relativity; SERIES-ALIGN-7, queue CU2): 3.8 in the general case, beginning now for an arrangement every part of which is still, from Document 6, 3.6 (a) and the bridge's rulers; for an arrangement whose parts move apart it waits on `cosmology-list` c5 and on the law at every moment of an arrangement that changes (Part I; SERIES-ALIGN-6, CO3); it may stop, and says where." |
| 5 | `cosmo-unregistered-amounts` 127 | "each of which holds an imported distance, and for CO-05 to CO-07. Holder: H2." | "each of which holds an imported distance, and for CO-05 to CO-07. Holder: H2; **held by `units-distance-velocity`** 3.8 (SERIES-ALIGN-7, queue CU2, the project manager's decision), cited; until derived, each row's distance stays labelled IMPORT." |
| 6 | `cosmo-unregistered-amounts` 184 | "and `cosmo-shift` with c5 for arrangements whose parts move apart." | "and `cosmo-shift` with c5 for arrangements whose parts move apart. **Decided** (SERIES-ALIGN-7, queue CU2): held by `units-distance-velocity` (how a distance is read; its 3.8 and a9), this document citing it; until derived, each row's distance stays labelled IMPORT." |

### Item CU3

`cosmology-list`'s IX-4 "Can it start?" cell made exact; `cosmo-unregistered-amounts` H3 applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `cosmology-list` 31 | "\| Document 6 (law (T)); IX-1; `bsm-new-particles` 3.9 \| after IX-1, IX-2 \|" | "\| Document 6 (law (T)); IX-1; `bsm-new-particles` 3.9 \| its general statements (its a1) now, on Document 6 and IX-1's R3.R; its computation after a4 and, in its general form, after its w1 to w4 (`cosmo-unregistered-amounts` H3; SERIES-ALIGN-7, queue CU3; before, "after IX-1, IX-2") \|" |
| 2 | `cosmo-unregistered-amounts` 185 | "the cosmology list's IV-08 entry gains PORT item 1 here." | "the cosmology list's IV-08 entry gains PORT item 1 here. **Applied** (SERIES-ALIGN-7, queue CU3): the cosmology list's IX-4 line reads so." |

### Item G4-1

The check's corrections with its exact text: OG1 to OG7 in `object-geometry` (c2's fields, c3's gate, c4 (ii) and (iii) and its freeze, c6 (iii) and (v) and its freeze, G-c, c1's inputs and test, For the controller 5); GN1 to GN3 in `object-granularity` (c1 (i), its pseudo code and freeze; c2 met word for word); SC1 to SC6 in `space-charge-coupling` (3.7, e1's In, Out, Test, Freeze, G8's G6).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-charge-coupling` 47 | "and (z, J_Q) ↦ (−z, −J_Q) reverses F_z \| EQP1 to EQP5 UNTRACED" | "and (z, J_Q) ↦ (−z, −J_Q) reverses F_z at (J_Q, z, λ) exactly when J_Q = 0 or ∂_zΩ(−z, λ) = ∂_zΩ(z, λ) (`uniform_turning_receiver_readings` (vi′)); at every point exactly on the members with Ω(·, λ) − Ω(0, λ) odd in z (K5b), EQP4's Ω_E and the second member among them; the up file's `signs` is EQP4's instance. **A FALSE statement corrected** (SERIES-ALIGN-7, queue G4-1, SC1, said at the place: no watering down): as printed before, "and (z, J_Q) ↦ (−z, −J_Q) reverses F_z", for every member, was false: Ω = z²/2 is a member, and F_z(−1, −1) = −1 against −F_z(1, 1) = +1 (CHECK-DRAFT-GENERAL-BATCH-4 3b, K6, `joint_reversal_toy`); it now reads as the check's exact iff, the strongest pointwise statement, with its family form K5b \| EQP1 to EQP5 UNTRACED" |
| 2 | `space-charge-coupling` 57 | "one receiver amount (z, p) with κ_E, ω > 0 and H_E" | "one receiver amount (z, p) with κ_E > 0 and every ω (SC2; before, "with κ_E, ω > 0") and H_E" |
| 3 | `space-charge-coupling` 57 | "J_Q = Σ_m det(X_m, P_m). Out, along every solution of Hamilton's equations:" | "J_Q = Σ_m det(X_m, P_m). The rate clauses hold for μ_m, κ_E ≠ 0, every ω_{Q,m} and every differentiable λ (K7); ω_{Q,m} > 0 serves the turning clause and a continuous λ̇ the work integral (SERIES-ALIGN-7, queue G4-1, SC2 of CHECK-DRAFT-GENERAL-BATCH-4, its exact text). Out, along every solution of Hamilton's equations defined at every time (the interval form: For Codex; SC3):" |
| 4 | `space-charge-coupling` 57 | "and the up file's `force_split`, `neutral`, `no_centre_force`, `signs`; Ω = ½gκ_Qq_sλC sin(2ηz)" | "and the up file's `force_split`, `neutral`, `no_centre_force`, `signs`' force and interaction clauses (Ω_E odd in z); `signs`' source clauses (K ↦ −K) are statements on EQP4's coefficient (SC4; before, "… `no_centre_force`, `signs`"); Ω = ½gκ_Qq_sλC sin(2ηz)" |
| 5 | `space-charge-coupling` 57 | "sin(2ηz) passes (i) to (vii) and gives F_z(π/(3η))/F_z(0) = −1/2 against +1/2. Freeze: after T1. Codex." | "sin(2ηz) passes (i) to (vii) and gives F_z(π/(3η))/F_z(0) = −1/2 against +1/2. Freeze: after T1; the draft stands ahead of the freeze, and T1 checks it against the frozen text (SC6). Codex." |
| 6 | `space-charge-coupling` 63 | "G6: e1 shows all that `receiver_power`, `neutral_controller_zero`, `no_centre_force`, `force_split` and `signs` show, for every member." | "G6: e1 shows all that `receiver_power`, `neutral_controller_zero`, `no_centre_force`, `force_split` and `signs` show, for every member, with its rate clauses stated at `receiver_power`'s strength (K7, K7b; SERIES-ALIGN-7, queue G4-1, SC5)." |
| 7 | `object-geometry` 102 | "a complete orthonormal family of modes e_j with 𝔮(e_j) = λ_j ≥ 0; constants K > 0, d > 0, r > 0, ω_j = d√λ_j/r;" | "a complete orthonormal family of modes e_j in 𝓑, each an eigenmode of the form: 𝔟(e_j, ψ) = λ_j⟨e_j, ψ⟩ for every ψ ∈ 𝓑, λ_j ≥ 0 (𝔟 the symmetric bilinear form of 𝔮); constants K > 0, d > 0, r > 0, ω_j = d√λ_j/r; the energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) on 𝓑 × L²(K, μ; V) (SERIES-ALIGN-7, queue G4-1, OG1 of CHECK-DRAFT-GENERAL-BATCH-4, its exact text: before, "a complete orthonormal family of modes e_j with 𝔮(e_j) = λ_j ≥ 0", which does not give G-c, by the check's K1 and its Neumann-with-sine example; c3 reads the energy; "closed" stays, and c3 uses only its lower semicontinuity on 𝓑);" |
| 8 | `object-geometry` 103 | "*Gate:* G3 GENERAL; G7 carries 2.6's energy sum for every space. **Codex** after c2. Freeze after c2." | "*Gate:* G3 GENERAL; G7 carries 2.6's energy sum for every space; of the form it uses only lower semicontinuity on 𝓑, which is closability, weaker than closedness, so the statement covers c2's class and more: stronger (SERIES-ALIGN-7, queue G4-1; CHECK-DRAFT-GENERAL-BATCH-4 1c, D3). **Codex** after c2 (drafted ahead of c2's freeze: For the controller 5). Freeze after c2." |
| 9 | `object-geometry` 104 | "(ii) a member of c2's class, so c3, c1 and `modal_minimum` (w = ω₁) apply;" | "(ii) the fields: orthonormal modes, the form's pairing of the modes (nπ)²δ_nm⟨a, b⟩, ω_n, the separated wave; G-d at degree one (`degree_one_least_energy`); freeze now. (ii′) a member of c2's class, so c3 applies: with (iii), after T1 (SERIES-ALIGN-7, queue G4-1, OG2, the check's exact text; c1 holds for every index type and G-d at degree one is in (ii), so neither waits. As frozen before, "(ii) a member of c2's class, so c3, c1 and `modal_minimum` (w = ω₁) apply" depended on the GAP (iii): c2's class has a complete orthonormal family, which is (iii));" |
| 10 | `object-geometry` 104 | "**Codex.** Freeze (i), (ii) now; (iii) after T1." | "**Codex.** Freeze (i), (ii) now; (ii′) and (iii) after T1 (OG2)." |
| 11 | `object-geometry` 104 | "(iii) every finite-energy datum is the energy-norm limit of its truncations (the odd extension and Fejér kernels): GAP for T1 (`full_energy_transform_goal`)." | "(iii) every finite-energy datum is the energy-norm limit of its truncations (the odd extension and Fejér kernels): GAP for T1 (`full_energy_transform_goal`). The GAP splits (SERIES-ALIGN-7, queue G4-1, OG3): (a) the modes ⊗ a basis of V are a Hilbert basis of L²(K, μ; V): pure mathematics now (Mathlib's Fourier Hilbert basis on the circle; the odd extension on the interval), For Codex; (b) the energy domain, and the form's closedness and eigenmode relation on it: T1. With (a), (b) and c3's proof, 𝔮(φ − P_Fφ) → 0 for every finite-energy datum, which is (iii)." |
| 12 | `object-geometry` 105 | "(iii) a member of c2's class, so c3, c1 and `modal_minimum` (w = degree one) apply;" | "(iii) the fields: orthonormal modes, the form's pairing of the modes n²δ_nm⟨v, w⟩, ω_n, the separated wave; G-d at degree one (`degree_one_least_energy`); freeze now. (iii′) a member of c2's class, so c3 applies: with (v), after T1 (SERIES-ALIGN-7, queue G4-1, OG2, the check's exact text; c1 and G-d at degree one do not wait. As frozen before, "(iii) a member of c2's class, so c3, c1 and `modal_minimum` (w = degree one) apply" depended on the GAP (v), for the reason given at c4 (ii));" |
| 13 | `object-geometry` 105 | "(v) completeness on the energy domain: GAP for T1 (the circle's form of `full_energy_transform_goal`)." | "(v) completeness on the energy domain: GAP for T1 (the circle's form of `full_energy_transform_goal`). The GAP splits as at c4 (iii) (OG3): (a) the modes ⊗ a basis of V are a Hilbert basis of L²(K, μ; V): pure mathematics now (Mathlib's Fourier Hilbert basis on the circle), For Codex; (b) the energy domain, and the form's closedness and eigenmode relation on it: T1. With (a), (b) and c3's proof, 𝔮(φ − P_Fφ) → 0 for every finite-energy datum, which is (v)." |
| 14 | `object-geometry` 105 | "Freeze (i) to (iv) now; (v) after T1." | "Freeze (i) to (iv) now, (iii′) excepted; (iii′) and (v) after T1 (OG2)." |
| 15 | `object-geometry` 69 | "Q = Σ\|b_j\|², E = Σω_j\|b_j\|²." | "Q = Σ\|b_j\|², finite for every finite-energy datum exactly when the ω_j have a positive lower bound (true on the seven Forms, ω_j ≥ ω₁ > 0; SERIES-ALIGN-7, queue G4-1, OG4), E = Σω_j\|b_j\|²." |
| 16 | `object-geometry` 101 | "*Inputs:* a countable index J;" | "*Inputs:* every index type J (SERIES-ALIGN-7, queue G4-1, OG5: before, "a countable index J"; the drafted card is stronger);" |
| 17 | `object-geometry` 101 | "q : J → ℝ with j ↦ q_j\|b_j\|² summable; c ∈ ℝ." | "q : J → ℝ, (i) under summability of j ↦ q_j\|b_j\|²; (ii) for every q (the sum in ℝ needs no summability) (OG5: before, "q : J → ℝ with j ↦ q_j\|b_j\|² summable"); c ∈ ℝ." |
| 18 | `object-geometry` 101 | "*Test:* J = Fin n gives `weightedTotal_phaseMap`;" | "*Test:* J = Fin n gives `weightedTotal_phaseMap` (its map is, in the library's reading, the collapse's coefficient-phase form (COLLAPSE-FORM, UNTRACED as a general law); c1 holds for every phase, so the test covers that reading; no ROLLS-OCCUR premise is used: SERIES-ALIGN-7, queue G4-1, OG6);" |
| 19 | `object-geometry` 175 | "the alignment pass may make it c2's." | "the alignment pass may make it c2's. (new line) 5. **c3 ahead of c2** (SERIES-ALIGN-7, queue G4-1, OG7): c3 is drafted ahead of c2's freeze; once c2 is frozen with OG1, c3 becomes a call on the structure's fields (the draft's hypotheses are those fields)." |
| 20 | `object-granularity` 93 | "(i) on each chart of ℂP^{D−1}, −dΘ restricted to the leaf descends to 𝖦_Q, (𝖦_Q)_{AB} = 2Q Im[(∂_A u)†∂_B u];" | "(i) at every point of every chart of ℂP^{D−1} (any coordinates, C² at the point, lifted to unit vectors) and for every C² phase, −dΘ on the leaf has the components 2Q Im[(∂_A u)†∂_B u]: it does not depend on the phase, so it descends to 𝖦_Q (K3), (𝖦_Q)_{AB} = 2Q Im[(∂_A u)†∂_B u] (SERIES-ALIGN-7, queue G4-1, GN1 of CHECK-DRAFT-GENERAL-BATCH-4, its exact text: before, "(i) on each chart of ℂP^{D−1}, −dΘ restricted to the leaf descends to 𝖦_Q"; no chart needs choosing);" |
| 21 | `object-granularity` 93 | "2 dΘ in a chart (GAP: Mathlib's forms on ℂP^{D−1}; T1 chooses the chart form, pulling back to (θ, φ) on each line); 3 every projective line carried to the coordinate line by a unitary that keeps 𝖦_Q (a step to prove, or a GAP named);" | "2 dΘ at every point of every C² chart (K2, K3; no chart form to choose); 3 the integral over each line is taken in the chart through an orthonormal pair of it (`every_line_has_a_chart`), one-to-one off the poles (K4) and covering the line; no unitary is needed (SERIES-ALIGN-7, queue G4-1, GN2: before, step 2's "GAP: Mathlib's forms on ℂP^{D−1}; T1 chooses the chart form, pulling back to (θ, φ) on each line" and step 3's "every projective line carried to the coordinate line by a unitary that keeps 𝖦_Q (a step to prove, or a GAP named)");" |
| 22 | `object-granularity` 93 | "*Freeze:* (ii) now; (i) once T1 fixes the chart form. For Codex." | "*Freeze:* (i) and (ii) now; T1's chart is an instance (GN1; before, "(ii) now; (i) once T1 fixes the chart form"). For Codex." |
| 23 | `object-granularity` 94 | "*Test:* `trip_least`'s return routes at J = s and J′ = 2s give exactly s." | "*Test:* `trip_least`'s return routes at J = s and J′ = 2s give exactly s. Checked (CHECK-DRAFT-GENERAL-BATCH-4, GN3): the draft meets the card word for word; no correction (SERIES-ALIGN-7, queue G4-1)." |


## 3. Length

No page measure is on file, so the measure is words (whitespace-separated, the state-line sentence included). Every addition is a citation of a holder, a holder's mark ("held here", "placed", "applied", "listed"), a statement the queue moves to its holder (FW4's section, FE2's paragraph, CU2's 3.8), a correction in its source's words with the old text quoted (G4-1, DA1 to DA3), or an errata place (AX1). No list item, card or finding was cut.

| File | Words before | Words after | Change |
|---|---|---|---|
| `collapse-fusion` | 5,297 | 5,355 | +58 |
| `cosmo-registered-edge` | 10,774 | 10,904 | +130 |
| `cosmo-unregistered-amounts` | 8,578 | 8,655 | +77 |
| `cosmology-list` | 6,556 | 6,753 | +197 |
| `force-electrostatic-overlap` | 6,848 | 7,035 | +187 |
| `force-gravity-overlap` | 4,926 | 5,092 | +166 |
| `force-strong-overlap` | 7,774 | 8,203 | +429 |
| `force-weak-overlap` | 7,028 | 7,276 | +248 |
| `geometry-where-when-what` | 6,375 | 6,596 | +221 |
| `lib-axioms` | 7,263 | 7,352 | +89 |
| `lib-functions` | 5,476 | 5,502 | +26 |
| `library/SOURCE_FILE_ERRATA.md` | 6,764 | 6,874 | +110 |
| `object-collapse` | 6,969 | 7,018 | +49 |
| `object-geometry` | 7,625 | 8,206 | +581 |
| `object-granularity` | 9,703 | 9,860 | +157 |
| `particle-electron-neutrino` | 7,295 | 7,421 | +126 |
| `particle-muon` | 5,827 | 6,039 | +212 |
| `particle-tau` | 6,968 | 7,220 | +252 |
| `particle-z` | 5,405 | 5,453 | +48 |
| `pattern-charge-coupling` | 5,949 | 5,981 | +32 |
| `space-charge-coupling` | 8,307 | 8,611 | +304 |
| `unify-electrostatics` | 7,977 | 8,131 | +154 |
| `unify-strong` | 6,825 | 6,865 | +40 |
| `unify-weak` | 9,009 | 9,356 | +347 |
| `units-distance-velocity` | 7,106 | 7,323 | +217 |
| **all 25** | 178,624 | 183,081 | +4457 |

## 4. Not done, and why (listed)

- **FE2, Lean task L2:** the separation statements' Lean leaves the up quark's case file for one general file.
- **FE4, the plan programs (PLAN-TOOLS-2):** the false blocker on `unify-electrostatics` (the catalog program reads the short name of a taken-down draft).
- **CR1, the plan programs' source** (CO1): c1, c2 as citations.
- **AX2, for the next release:** `AXIOMS_GR_v0.1.html` line 1003's "Line today" reads 90. **AX3:** AXIOMS-B2 (a separate task); change 5 with alert C1 to the author. **AX1:** the live `PRINCIPLES_DRAFT_v0.6.md` only on his yes; the v0.7 candidate's line 76 at its next version (only the errata list was changed).
- **CU1, Part I tasks:** holders for Document 6's NU-1 (the author's method), NU-4 and NU-5; disc galaxies turn, so they fall outside R's class.
- **The data task (DATA-2 section 4):** muon a2's five sources are not on file; the publishers refuse automated reads (APS 403; Nature sign-in). Try the arXiv version of AGUILLARD 25 by its own listing reference; the 1941 to 1977 papers need library access. Listed for the author, not urgent.
- **DATA-2's differences that the queue does not name, listed, not applied:** T14 (`particle-tau` 3.2 and H3: S035.210 rests on ALAM 96's 5 events, (2.8 ± 1.4 ± 0.4) × 10⁻⁵); N1 (`particle-z` 3.6: S007NE is printed as JANOT 20's single used row, with no average line); N12 (`particle-electron-neutrino`: S067CP2's asymmetric +0.26 −0.24 × 10⁻³ eV² and note 1's sign convention); item 11's database digits for sin²θ₁₃ and δ; item 14 (`particle-z` H-4 and `particle-electron-neutrino` a1: S007 and S067 are on file as a PDF and in the database); T13's bearing on `particle-tau` 3.10's strange-transfer tally; and DATA-2's remark that `particle-tau` a1's sentence on the shifted text layer holds for `-layout` and `-raw` only (3.4 now says the pairing is confirmed).
- **The queue's parentheticals:** FE's H-5 (`force-electrostatic-overlap` will read BLOCKED through `wf-born-rule` and `force-gravity-overlap`: as it should); CR's H3 (CO4, applied by SERIES-ALIGN-6) and H4 (CO3's Part I tasks); CU's H4 (CO4) and H5 (the working id, registered only at publication).
- **FW4, the author's:** whether to lift msg_922's set-aside (told by the project manager); and section 0's note.

## 5. For the writers of the five files not touched

- `lib-lean`: FE2's Lean task L2 (the separation statements' general file) and FW5's holder for `Proofs/General/ForceFromOdds.lean` (`force-gravity-overlap`, F-2 with F-4), when it places Lean by holder.
- `lib-physics-proofs`, `lib-prompts`, `hk-setup`, `hk-testing`: nothing from this queue.
