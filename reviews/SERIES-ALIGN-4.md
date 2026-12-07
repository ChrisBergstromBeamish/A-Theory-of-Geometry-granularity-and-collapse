**State, Sat 5 Dec 2026, 23:29 PST (by `TZ=PST8PDT date`; the SPECs were changed at 23:26): DONE.** THEORY_COMMON read, as the COMMON block of `specs\SERIES_WAVE_1_MESSAGES.md` asks (its read-first list by the parts this pass needs: PREMISE_RULE and the physics rules as handed over, PROOF_GATE through the checks' gate tables, the words of COMMON_RULES). Every item of `specs\SERIES_ALIGN_4_QUEUE.md` applied or listed. 37 SPECs changed in place by 134 replacements, each SPEC backed up first to `docs\{id}\SPEC.before_align4.md`. No library candidate changed (section 3). Never touched: `particle-gluon`, `particle-tau`, `particle-higgs`, `particle-electron-neutrino` (other writers; what touches them is listed in section 5), every live file of the axioms folder, the plan files, every Lean file. No build, no Lean run, no git. Read: the queue, COMMON, THEORY_COMMON, the model `reviews\SERIES-ALIGN-3.md`; the four checks named by the queue (their corrections sections and the parts they cite); `particle-muon` and `particle-photon` (their findings H1 to H4, H-1 to H-6, and the rows cited); the changed SPECs at every place changed; `plan\04_QUESTIONS_FOR_CHRIS.md` B15; the Collapse candidate v0.3 (line 44, COL-22); FIX-DRAFTS-3's hand-back (the placement of `no_outcome_without_totals`); the RPP 2026 muon listing's text on file (the lifetime and g−2 blocks); the Lean statement of `ordinary_action_counterexample`; msg_995 in the archive; about 700 KB. Next: the project manager (sections 5 and 7).

# SERIES-ALIGN-4: the fourth consistency pass over the finished specifications

Every change is listed with its exact old and new text (section 2). Each row's old and new text are the exact strings replaced, applied by one script that first checked that every old string occurs exactly once in its file, then backed each file up, then wrote it; the line is the new text's first line in the changed file. A line break inside a new text is shown as "(new line)". The full old file is the backup beside each file. Every changed SPEC's state line also gained one sentence naming its items (not repeated in the tables).

No list item, card or finding was cut. Four cards became citations of their holders, each kept in its list with its statement: `attr-antiparticle` C2 (now `object-collapse` OC-2), `build-particle-overview` c3 (now `object-granularity` c6), `unify-strong` S-2 (now `attr-standing-waves` C3 at s = 1), and the written form of the Collapse's domain in `collapse-velocity` 3.1 (now `object-collapse` 3.7). One general declaration got its holder named (`no_outcome_without_totals`, `collapse-decay`). Five library statements are marked instances of the general cards the drafts proved.

## 1. Rule 9, said plainly

**M1, B1 and C1 correct statements that are FALSE as written.** Each check proved the false case, over a whole class, and the draft proves the corrected statement. A false statement carries no result, so correcting it takes nothing away; it is not a weakening, and this is written at each place:
1. `attr-magnetism` 3.3 (with card M1 and point 2.3). The impulse clause, "a uniform curl-free drive gives ΔP = −J_Q[a(t₂) − a(t₁)]", is FALSE: with a = 0 (uniform and curl-free), Ω = e·X, e ≠ 0, J ≠ 0 and t₁ ≠ t₂, a momentum with the Euler–Lagrange rate changes by −(t₂ − t₁)Je ≠ 0 (CHECK-DRAFT-ATTR-MAGNETISM K2). The true clause needs ∇Ω = 0 as well (`uniform_drive_impulse`). The loop clause, "ΔΦ = −∮a·dX between two paths with the same ends", is FALSE when the two temporal integrals differ (K1 over the class; K1w a member, the integrals differing by 1/6). The true statement keeps the temporal integrals (`path_angle_loop`) and gives −∮a·dX where they are equal and a does not change with t.
2. `unit-electric-charge` C-U1 (c), "J/𝓘 takes every value of [−1, 1]", is FALSE at 𝓘 = 0: there every state has J = 0 and the quotient is not defined (CHECK-DRAFT-GENERAL-BATCH-1 K1; `normalized`, `zero_action`). The true clause holds at 𝓘 > 0.
3. `attr-amount-of-energy` C1's test, "members pointing one way give 0", is FALSE: two members with P = 1, H = 2 (C = 1) pointing one way give an invariant whose square is 4² − 2² = 12 (recomputed here). The true test: 0 exactly when every member has H_k = C‖P_k‖ (`aligned_test`); identical momenta with a common H > C‖P‖ give a positive invariant (`aligned_counterclass`, a general counterexample class) (S10).
4. `space-colour` 3.6 is FALSE at the tip of the cone: at (e, j) = (0, 0) only the zero wave lies (k = 0), not a wave with every k ≥ 2 (CHECK-DRAFT-GENERAL-BATCH-2 K6). The true row holds for every (e, j) in the cone with e > 0, with "and no other k" added (`line_count_iff`, the converse the draft proves).

**P1 STRENGTHENS `build-particle-overview` c1.** `build_particle`'s export now carries, beside the seven internal Forms' readings, the whole's readings on M³ + M¹ ((H, P) by SA-5; the plane across the ray; the path, Document 6). On the seven Forms alone the photon's instance (seven empty cells) was the vacuum's. Decided on file by the approved compact line, A2, SA-5 and Document 6: applied, not asked. No particle SPEC's citation of `build_particle` changes.

**U3 chooses which muon lifetime is the anchor.** TM-10's anchor is TISHCHENKO 13, 2.1969803 ± 0.0000021 ± 0.0000007 μs, the listing's two printed uncertainties carried separately, from positive muons only. The other value, the census cell (the listing's OUR AVERAGE, 2.1969811 ± 0.0000022 μs), is kept as a second reading with its label: it pools both signs (BARDIN 84's μ⁻ among them), so it rests on the CPT pairing (IMPORT). It is never the anchor. One reading of the queue's words: "(positive muons only; no import)" is read as "no CPT pairing is imported". The anchor's own label stays as on file: an evaluated mean, IMPORT, with the registrations OBSERVED (`collapse-decay` a5, `lib-anchors` MU). Calling the evaluated mean OBSERVED would raise a label that no source on file raises. If the project manager meant the mean itself to carry no IMPORT label, that is one word to change at three places.

**O4 (stability, COL-22 against B15's default) is LISTED for the author, not decided.** They differ on which file holds "stable": B15's default says the standing-wave axiom's file, beside "admissible", and the v0.3 candidate says the Collapse file, COL-22. They agree that the mathematics comes from the Collapse's odds over the options Granularity passes (`collapse-decay` D-2). B15 is his question.

**Weakened: nothing.** Each moved card keeps its full statement at its holder, and each citing document keeps the statement's words or its class. The M2 change does not weaken: it restores conditions that the result always had (A3-M, S-H, S-I UNTRACED; the anchor of msg_609, HINT), which a6 and the Listed item (5) had dropped. A result on UNTRACED premises is conditional on them, and 3.3 already said so. F1's S1 and S3 are the same kind. FU-3's condition goes back into the sentence of 2.1. Right coverage gets the premise it needs (`hout`, UNTRACED), since `occupied` does not give it. R1 gets its condition (`Complete` on the joint history, UNTRACED). None of these was carried by a premise that had been named.

## 2. The changes, by item

### Item O1

OC-2 `kept_totals_allow_absence`: held in `object-collapse` (build-order row 18, the earlier document; the rule of A6); `attr-antiparticle` C2 and `particle-electron` c4 cite it, each keeping the statement. Its Lean, drafted in GeneralBatch1's section ANTI and checked (declaration 12, AGREE AFTER CORRECTION, D6), stays where it is; only the holder document changes. `attr-antiparticle`'s gate count names C2 as counted at its holder (N = 2 here), as SERIES-ALIGN-3 did for moved cards.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-collapse` 15 | "*Proves here:* OC-1 (after DERIVE-C2); OC-2 (if the controller places it here)." | "*Proves here:* OC-1 (after DERIVE-C2); OC-2 (held here: queue O1)." |
| 2 | `object-collapse` 72 | "**OC-2 · `kept_totals_allow_absence`** (the statement of `attr-antiparticle`'s C2, word for word; held here if the controller confirms)." | "**OC-2 · `kept_totals_allow_absence`** (the statement of `attr-antiparticle`'s C2, word for word; **held here**: SERIES-ALIGN-4, queue O1, the earlier document in the build order, row 18, holds a statement shared with `attr-antiparticle` (row 42) and `particle-electron` (row 70), the rule of A6; both cite it. Its Lean is drafted, in GeneralBatch1's section ANTI, and checked: CHECK-DRAFT-GENERAL-BATCH-1 declaration 12, AGREE AFTER CORRECTION (D6), every n, q, b; that Lean stays where it is, only the holder document changes)." |
| 3 | `object-collapse` 74 | "**Gate report (G8):** N = 2 (OC-1; OC-2 if placed here)," | "**Gate report (G8):** N = 2 (OC-1; OC-2, held here: queue O1)," |
| 4 | `object-collapse` 82 | "**(c) Lean to write, in order (2).** OC-2 (freeze now; after the controller's placement);" | "**(c) Lean to write, in order (2).** OC-2 (freeze now; placed here, queue O1; drafted in GeneralBatch1 and checked, its correction D6 for the Lean writer);" |
| 5 | `object-collapse` 110 | "1. OC-2's Lean (pure mathematics; frozen statement), once placed." | "1. OC-2's Lean (pure mathematics; frozen statement; placed here, queue O1): drafted in GeneralBatch1 and checked; its correction D6 (stated on `TotalsKept.weightedTotal`, the local abbreviation dropped) for the next edition." |
| 6 | `object-collapse` 114 | "`particle-electron` row 70); the others cite. Not chosen here." | "`particle-electron` row 70); the others cite. **Placed** by the project manager (SERIES-ALIGN-4, queue O1): held here; `attr-antiparticle` C2 and `particle-electron` c4 cite it." |
| 7 | `attr-antiparticle` 60 | "- **C2 `kept_totals_allow_absence`** (3.7 (i)). In:" | "- **C2 `kept_totals_allow_absence`** (3.7 (i)): **held by `object-collapse`**, its card OC-2 (SERIES-ALIGN-4, queue O1: the earlier document in the build order, row 18, holds; the Lean drafted for this card in GeneralBatch1's section ANTI stays where it is); cited here with its statement as written. In:" |
| 8 | `attr-antiparticle` 63 | "G8: new proofs N = 3, all freezable now;" | "G8: new proofs N = 2 here, all freezable now (C1, C3; C2 is counted at its holder, `object-collapse` OC-2: queue O1);" |
| 9 | `attr-antiparticle` 72 | "- **(c) Lean to write, in order (3):** C1, C2, C3 (freeze now: yes)." | "- **(c) Lean to write, in order (3):** C1, C2 (written at its holder, `object-collapse` OC-2: queue O1), C3 (freeze now: yes)." |
| 10 | `particle-electron` 79 | "Holder: `object-collapse` (no SPEC yet); the electron cites it." | "Holder: `object-collapse`, its card OC-2 `kept_totals_allow_absence` (queue O1), of which c4 is the instance with b the indicator of S (OC-2's test); the electron cites it." |

### Item O2

The Collapse's domain: `object-collapse` 3.7 holds the item (COL-3) and now its written form; `collapse-velocity` 3.1 cites it and keeps what is its own (COL-11's history, `accepted_successor`, registry 2.3, the edge's value d2, the COLLAPSE-DOMAIN alarm and its listing); `geometry-where-when-what` cites the holder. Nothing of the written form was lost: both quotations of the author (1 and 3 December 2026), "between P and x" and the registration edge D8, D9 (OWN_BOUNDARY item 5) moved with it to 3.7, and the export to `gr-doc10-causal-boundary` is now the holder's.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-collapse` 15 | "3.8 to the force documents (F1's overlap rests on C2: principles v0.6, C2, Level 2); 3.7 to Part IX." | "3.8 to the force documents (F1's overlap rests on C2: principles v0.6, C2, Level 2); 3.7 to Part IX, and the domain's written form (3.7) to `gr-doc10-causal-boundary` (queue O2)." |
| 2 | `object-collapse` 47 | "Written: `collapse-velocity` 3.1, 𝒟_P = {(t, x) : x inside the causal boundary of P at P's moment t}, every t, P the frame of the calculation (the author, 3 December 2026: "The causal boudary of the frame of reference we're doing the calculations in."), "inside" as `gr-doc10-causal-boundary` states it (one condition on a finite value of the integral of f · dr, `own_length_surface_of_every_observer`). This document holds the item (COL-3; `collapse-velocity`: "COL-3 holds the domain"); the written form is cited from there until the controller places one holder." | "Written here, as the author asks (1 December 2026: "make sure we update the definition of the causal boundary so it includes past, present and future"): 𝒟_P = {(t, x) : x inside the causal boundary of P at P's moment t}, every t, P the frame of the calculation (the author, 3 December 2026: "The causal boudary of the frame of reference we're doing the calculations in."), "inside" as `gr-doc10-causal-boundary` states it (one condition on a finite value of the integral of f · dr between P and x, `own_length_surface_of_every_observer`; the registration edge D8, D9 beside it, OWN_BOUNDARY item 5). This document holds the item and its written form (COL-3; SERIES-ALIGN-4, queue O2: one holder); `collapse-velocity` 3.1 and `geometry-where-when-what` cite it, and it is exported from here to `gr-doc10-causal-boundary`." |
| 3 | `object-collapse` 78 | "3.7 with `collapse-velocity`'s written form;" | "3.7 with the domain's written form, held here (queue O2);" |
| 4 | `object-collapse` 115 | "2. **The domain's written form** stands in `collapse-velocity` 3.1 and is exported from there to `gr-doc10-causal-boundary`; COL-3 holds the item. One holder." | "2. **The domain's written form**: **placed** (SERIES-ALIGN-4, queue O2): held here at 3.7 with the item (COL-3) and exported from here to `gr-doc10-causal-boundary`; `collapse-velocity` 3.1 cites it and keeps its own (COL-11's history, `accepted_successor`, registry 2.3)." |
| 5 | `collapse-velocity` 32 | "The domain, written as the author asks (1 December 2026: "make sure we update the definition of the causal boundary so it includes past, present and future"): 𝒟_P = {(t, x) : x inside the causal boundary of P at P's moment t}, every t, P the frame of the calculation (the author, 3 December 2026: "The causal boudary of the frame of reference we're doing the calculations in."), "inside" as `gr-doc10-causal-boundary` states it (one condition on a finite value of the integral of f · dr between P and x, `own_length_surface_of_every_observer`; the registration edge D8, D9 beside it, OWN_BOUNDARY item 5). COL-3 holds the domain." | "The domain 𝒟_P (every t, inside the causal boundary of P, the frame of the calculation: past, present and future) is **held with its written form by `object-collapse` 3.7** (COL-3; SERIES-ALIGN-4, queue O2: one holder); cited here." |
| 6 | `collapse-velocity` 15 | "the domain over past, present and future (3.1) to `gr-doc10-causal-boundary` (msg_992's change, SURVEY_THREE B.3);" | "the domain over past, present and future: exported by its holder, `object-collapse` 3.7 (queue O2), to `gr-doc10-causal-boundary` (msg_992's change, SURVEY_THREE B.3);" |
| 7 | `geometry-where-when-what` 48 | "The history and its domain: `collapse-velocity` 3.1 (COL-11; 𝒟_P over past, present and future inside the causal boundary of the frame of the calculation, `own_length_surface_of_every_observer`)." | "The history: `collapse-velocity` 3.1 (COL-11); its domain: `object-collapse` 3.7, its holder (𝒟_P over past, present and future inside the causal boundary of the frame of the calculation, `own_length_surface_of_every_observer`; queue O2)." |

### Item O3

The least tick: held in `object-granularity` 3.5 (v) (written there already by its writer, with "Told, not asked: where the tick is held" for the author). `object-collapse` 3.10 (ii), its header and For the controller 3 cite it; that a collapse happens only at a tick (RL-617) stays the Collapse's statement and cites the size; DERIVE-T and the tick (`objects-framework` D4, D7) land their results in `object-granularity`, as the queue says. For one holder, `units-distance-velocity` R2 (which had placed the tick in `granularity-the-grain`) and `objects-framework`'s holder table cite it too. QVET_1 FX-1 is a plan file: listed (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-collapse` 15 | "`object-granularity` (GRN-OPT, `passes`; GRN-20, GRN-25; NEAREST, the note to A5);" | "`object-granularity` (GRN-OPT, `passes`; GRN-20, GRN-25; NEAREST, the note to A5; the least tick, its 3.5 (v): queue O3);" |
| 2 | `object-collapse` 66 | "(ii) The tick (COL-20, TM-5; P-TICK and P-TICK2 one item, held here: QVET_1 FX-1): T-1 and T-2 of FIX_LOG_2 (`objects-framework` D7); the author's later hint (5 December 2026): "My intuition here is that the fundamental frequency will be a constant, we can call it F. It will define the minimum clock tick."; `units-distance-velocity` R2 reads F as a unit of frequency, C/L₀, and as the least tick a HINT "neither derived nor excluded", placed in `granularity-the-grain` (holder: For the controller)." | "(ii) The tick (COL-20, TM-5; P-TICK and P-TICK2): its size, the least time between successive collapse configurations on each observer's own clock, is **held by `object-granularity` 3.5 (v)** (SERIES-ALIGN-4, queue O3: the project manager's decision of 5 December 2026, told to the author; cited here, and QVET_1 FX-1 is to cite it); that a collapse happens only at a tick (RL-617: "Yes, it's part of my Collapse") stays this document's statement and cites that size. T-1 and T-2 of FIX_LOG_2 (`objects-framework` D7): their results land in `object-granularity` (queue O3); the author's later hint (5 December 2026): "My intuition here is that the fundamental frequency will be a constant, we can call it F. It will define the minimum clock tick."; `units-distance-velocity` R2 reads F as a unit of frequency, C/L₀, and as the least tick a HINT "neither derived nor excluded", whose holder is `object-granularity` 3.5 (v)." |
| 3 | `object-collapse` 116 | "3. **DERIVE-T and the tick** are tasks of `objects-framework` (D4; D7) whose results land here (COL-10; TM-5). One runner each. `units-distance-velocity` R2 places "F as the least tick" in `granularity-the-grain`, while QVET_1 FX-1 and WHO_HOLDS_WHAT row 17 hold the tick here: one holder." | "3. **DERIVE-T and the tick** are tasks of `objects-framework` (D4; D7); their results land in `object-granularity` (SERIES-ALIGN-4, queue O3). One runner each. **Placed**: the least tick is held by `object-granularity` 3.5 (v); this document cites it at COL-20 and TM-5 (3.10 (ii)), as `units-distance-velocity` R2 now does; QVET_1 FX-1 and WHO_HOLDS_WHAT row 17, which held the tick here, are a plan file and a live library file, changed by their owners." |
| 4 | `objects-framework` 40 | "the tick (TM-5, COL-20);" | "the tick (TM-5, COL-20: a collapse happens only at a tick; the tick's size is GRN's, `object-granularity` 3.5 (v), queue O3);" |
| 5 | `units-distance-velocity` 90 | "F as the least tick is your HINT (msg_864, msg_1384), neither derived nor excluded on file, and it is `granularity-the-grain`'s." | "F as the least tick is your HINT (msg_864, msg_1384), neither derived nor excluded on file; the least tick is held by `object-granularity` 3.5 (v) (SERIES-ALIGN-4, queue O3; placed in `granularity-the-grain` here before)." |

### Item O4

Stability, COL-22 against B15's default: read both (`plan/04_QUESTIONS_FOR_CHRIS.md` B15; the Collapse candidate v0.3, its line 44 and COL-22). **They differ on the holder** (B15's default: the standing-wave axiom's file, beside "admissible"; the candidate: the Collapse file, COL-22); they agree that the mathematics is drawn from the Collapse's odds over the options Granularity passes (`collapse-decay` D-2). Listed for the author with B15, in `object-collapse` (3.9's row, For the controller 4, "Already with you") and in section 5 below. Nothing is decided: B15 is his question.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-collapse` 56 | "\| decay; stability (COL-22's missing part) \| `collapse-decay` D-1, D-2 (exports stability to COL-22), D-6; the home of "stable" is B15 \|" | "\| decay; stability (COL-22's missing part) \| `collapse-decay` D-1, D-2 (exports stability to COL-22), D-6; the home of "stable" is B15 (B15's default and the candidate's COL-22 differ on the holder: For the controller 4) \|" |
| 2 | `object-collapse` 117 | "4. **Stability:** COL-22 in the candidates against B15's default (as `objects-framework`, For the controller 2)." | "4. **Stability:** COL-22 in the candidates against B15's default (as `objects-framework`, For the controller 2). **Read** (SERIES-ALIGN-4, queue O4): they **differ** on the holder. B15's default puts "stable" in the standing-wave axiom's file beside "admissible", its mathematics written from the Collapse's odds over the options Granularity allows, the other files pointing to it; the v0.3 candidate holds stability in the Collapse file (its line 44: "stability is held here (COL-22; msg_36, msg_112, msg_921; result 10)"). On what the mathematics is drawn from they agree (the odds over the passing options; `collapse-decay` D-2). Listed for the author with B15, his question; not decided here." |
| 3 | `object-collapse` 133 | "B15 (the home of "stable");" | "B15 (the home of "stable"; B15's default and the candidate's COL-22 differ on the holder: For the controller 4);" |

### Item O5

`internal_change_preserves_clock` (a clock statement): held in `object-geometry` 3.2 (vii), with its class as `geometry-where-when-what` gives it (GENERAL in any index of stores and any internal blocks, on EXT-CLOCK, UNTRACED); `object-collapse` cites it (its Lean list, header and For the controller 5).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-collapse` 15 | "D-13, the overlap as a quantity);" | "D-13, the overlap as a quantity; `internal_change_preserves_clock`: queue O5);" |
| 2 | `object-collapse` 92 | "`internal_change_preserves_clock` (a reading of `pathRate`'s definition; it carries no claim here; its home is the clocks')." | "`internal_change_preserves_clock` (a reading of `pathRate`'s definition; it carries no claim here; held by `object-geometry`, the clocks' holder, its 3.2 (vii): queue O5; cited)." |
| 3 | `object-collapse` 118 | "it is a clock statement (the clocks of M3,1 are the Geometry's, WHO_HOLDS_WHAT §2)." | "it is a clock statement (the clocks of M3,1 are the Geometry's, WHO_HOLDS_WHAT §2). **Placed** (SERIES-ALIGN-4, queue O5): held by `object-geometry` (3.2 (vii)); this document cites it; the PROOFS.json row is the plan programs'." |
| 4 | `object-geometry` 46 | "`internal_change_preserves_clock` stays a result on its own hypothesis." | "`internal_change_preserves_clock` stays a result on its own hypothesis, and is **held here** (SERIES-ALIGN-4, queue O5: a clock statement, the clocks of M3,1 being the Geometry's, WHO_HOLDS_WHAT §2; GENERAL in its class, any index of stores and any internal blocks, on EXT-CLOCK, UNTRACED, as `geometry-where-when-what` gives it); `object-collapse` and `geometry-where-when-what` cite it." |

### Item G1

`granularity-the-grain` (index item, msg_1400, no plan entry) holds the premise task a4 (the universe is fundamentally granular: its premise in mathematics and its proof, msg_1048); `object-granularity` cites it at a4, 3.7 and For the controller 1, with a4's statement kept in its list. Its plan entry is the plan programs' (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-granularity` 74 | "*Task* a4: write the premise in mathematics" | "*Task* a4 (held by `granularity-the-grain`: queue G1; cited): write the premise in mathematics" |
| 2 | `object-granularity` 105 | "Claude (against the textbook continuum; touches general relativity's). Then CHECK (T2)." | "Claude (against the textbook continuum; touches general relativity's). Then CHECK (T2). **Held by `granularity-the-grain`** (SERIES-ALIGN-4, queue G1: the index item of msg_1400 holds the premise task, its statement in mathematics and its proof, msg_1048; its plan entry is added by the plan programs); this document cites it." |
| 3 | `object-granularity` 156 | "When it is specified it cites a3, a4 and the tick here, or a4 moves there by citation; one holder either way." | "When it is specified it cites a3, a4 and the tick here, or a4 moves there by citation; one holder either way. **Placed** (SERIES-ALIGN-4, queue G1): `granularity-the-grain` holds a4; this document cites it; its plan entry is added by the plan programs (PLAN-TOOLS-FIX's successor run)." |

### Item G2

`collapse-minimum-step` takes `object-granularity`'s a6 and the general counterexamples that replace `ms26_needs_inside`, `route_not_least` with `ms41_facts`, and NEAREST's independence models (3.5's gate already names it): marked placed at a6 and For the controller 2. `collapse-minimum-step` has no SPEC yet; it takes them when it is specified.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-granularity` 107 | "Holder: `collapse-minimum-step` (For the controller 2)." | "Holder: `collapse-minimum-step` (placed: queue G2; it takes a6 and the general counterexamples of 3.5 when it is specified); cited here." |
| 2 | `object-granularity` 157 | "listed here so they are not lost." | "listed here so they are not lost. **Placed** (queue G2): `collapse-minimum-step` takes them." |

### Item G3

The general admission G_a moves to `object-granularity` as card c6 (the S1 rule), its statement word for word as `build-particle-overview` c3 had it; c3 there cites it, with the pseudo code's step (3); the four space documents that cited "the K_x instance of `build-particle-overview` c3" (`space-colour` n1, `space-flavour` n1, `space-gravitational-coupling` n2, `space-charge-coupling` n2) cite the holder. `object-granularity`'s list (c) counts c6 as "1 after its derivation". No card was cut.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-granularity` 50 | "the derivation of each comparison is `build-particle-overview` c3 with the five space documents' instances (For the controller 3)." | "the derivation of each comparison is card c6 here, the general admission (moved from `build-particle-overview` c3: SERIES-ALIGN-4, queue G3), with the five space documents' instances." |
| 2 | `object-granularity` 96 | "*Freeze:* after a3; it feeds `units-distance-velocity` U-2." | "*Freeze:* after a3; it feeds `units-distance-velocity` U-2. (new line) - **c6 · the general admission G_a** (moved whole from `build-particle-overview` c3 by SERIES-ALIGN-4, queue G3, the S1 rule: a general statement shared across documents is held by the library object; that card cites it, and the space documents cite their instances here). *Statement:* the complete-packet comparison on colour, flavour, inertia and the two couplings, which decides G_a on each (3.2 (I); GRN-50 to 70, MISSING): a derivation first, to state (on colour, on the Form of `space-colour` c6: queue C1); where it stops, the exact statement that is not yet understood. *Instances:* the five space documents (colour, flavour, inertia and the two couplings). *Freeze:* after its derivation." |
| 3 | `object-granularity` 117 | "**(c) Lean to write, in order: 2 + 3 conditional.** c1, c2 (frozen now; one writer of ROOT-L, after its current writer); c3 after a4's check; c4 after a4, only if a4 states a statement of S-BAND's kind; c5 after a3, only if a3 derives the least steps. Waited on, not written here: `space-spin` S4 (conditional); `wf-born-rule` C6; `attr-standing-waves` C2, C6; `build-particle-overview` c3;" | "**(c) Lean to write, in order: 2 + 3 conditional + 1 after its derivation.** c1, c2 (frozen now; one writer of ROOT-L, after its current writer); c3 after a4's check; c4 after a4, only if a4 states a statement of S-BAND's kind; c5 after a3, only if a3 derives the least steps; c6 after its derivation (moved here from `build-particle-overview` c3: queue G3). Waited on, not written here: `space-spin` S4 (conditional); `wf-born-rule` C6; `attr-standing-waves` C2, C6;" |
| 4 | `object-granularity` 158 | "Nothing is moved here; decide in a series pass." | "**Moved here** (SERIES-ALIGN-4, queue G3): card c6; `build-particle-overview` c3 cites it, and the space documents cite their instances here." |
| 5 | `build-particle-overview` 46 | "where the comparison cycle is not yet understood (III-up D4, D5, D15);" | "where the comparison cycle is not yet understood (III-up D4, D5, D15; G_a on those five: `object-granularity` c6, queue G3);" |
| 6 | `build-particle-overview` 54 | "c3 the complete-packet comparison on colour, flavour, inertia and the two couplings: a derivation first, to state (on colour, on the Form of `space-colour` c6: queue C1); where it stops, the exact statement that is not yet understood." | "c3 the complete-packet comparison on colour, flavour, inertia and the two couplings, the general admission G_a: **held by `object-granularity`**, its card c6 (SERIES-ALIGN-4, queue G3: a general statement shared across documents is held by the library object); cited here, as stated there: a derivation first, to state (on colour, on the Form of `space-colour` c6: queue C1); where it stops, the exact statement that is not yet understood." |
| 7 | `space-colour` 87 | "`ColourTurn_goal`; `build-particle-overview` c3): c6." | "`ColourTurn_goal`; the general admission, `object-granularity` c6, moved from `build-particle-overview` c3: queue G3): c6." |
| 8 | `space-charge-coupling` 105 | "the K_E instance of `build-particle-overview` c3;" | "the K_E instance of the general admission, `object-granularity` c6 (moved from `build-particle-overview` c3: queue G3);" |
| 9 | `space-gravitational-coupling` 104 | "the K_G instance of `build-particle-overview` c3;" | "the K_G instance of the general admission, `object-granularity` c6 (moved from `build-particle-overview` c3: queue G3);" |
| 10 | `space-flavour` 98 | "the K_F instance of `build-particle-overview` c3;" | "the K_F instance of the general admission, `object-granularity` c6 (moved from `build-particle-overview` c3: queue G3);" |

### Item G4

`ordinary_action_counterexample` (`Patterns.Finite.Algebra`, line 226: s ≠ 0; 2s/3 + s/3 = s, 2s/3 − s/3 = s/3, and s/3 ∉ sℤ, read here) is one case: its general class goes to `space-charge` as an obligation (a new row of its gate table: every pair of circular actions whose ordinary sum lies in sℤ while their signed difference does not; the pair on file is its member). Nothing derived: the class is named, its statement is to write.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-granularity` 159 | "its general class goes to the holder of the electric cards (`space-charge`)." | "its general class goes to the holder of the electric cards (`space-charge`). **Placed** (queue G4): `space-charge` holds it (its gate table)." |
| 2 | `object-granularity` 171 | "`ordinary_action_counterexample` (one pair of actions; its class, For the controller 4)" | "`ordinary_action_counterexample` (one pair of actions; its class held by `space-charge`, queue G4)" |
| 3 | `space-charge` 75 | "\| Specific, no general statement on file \| 131 (one mode) \| SPECIFIC \| replaced by c1 \|" | "\| Specific, no general statement on file \| 131 (one mode) \| SPECIFIC \| replaced by c1 \| (new line) \| Specific, its general class held here (SERIES-ALIGN-4, queue G4; `object-granularity` For the controller 4) \| `Patterns.Finite.Algebra.ordinary_action_counterexample` (one pair of circular actions, 2s/3 and s/3: their sum s lies in sℤ, their difference s/3 does not) \| SPECIFIC by the number test \| its general class, to state here (gate point 5a): every pair of circular actions whose ordinary sum lies in sℤ while their signed difference does not; the pair on file is its member \|" |

### Item G5

K-X.14 is settled by the author's word msg_995 (1 December 2026, read in the archive: "This is the correct one, but make sure it's what the math tells us.", to "the constraint on what's possible"; already quoted at `object-granularity` 3.3 (v)). Written at 3.3 (v) and For the controller 5; the candidate row changes at the next library round, as the queue says (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-granularity` 58 | "K-X.14 is the library's to point (For the controller 5)." | "K-X.14 is settled by the author's word msg_995, quoted above (queue G5); the library points it at its next round (For the controller 5)." |
| 2 | `object-granularity` 160 | "(msg_1408: "I think the math has already answered it"). Not asked." | "(msg_1408: "I think the math has already answered it"). Not asked. **Settled** (SERIES-ALIGN-4, queue G5) by the author's word msg_995 (3.3 (v)); the candidate row changes at the next library round (listed, not applied here)." |

### Item F1

`collapse-fusion`, the check's SPEC findings: S1 (2.1's "Fewer particles out than in is always a fusion" keeps FU-3's condition, in the check's words; right coverage needs its own premise, `hout` of `phase_sources`, UNTRACED, in 3.1 and FU-3's physics statement, since `occupied` is `0 < y.count`), S3 (R1 needs the joint history to pass `Complete` as one history, UNTRACED), S4 (the gate's W: the draft's instance declarations, 5 after FIX-DRAFTS-3's D7, each for the author's yes by name). **S2 needed no change**: 3.4 and E2 already label electric charge A3 item 5, AXIOM, as baryon number (SERIES-ALIGN-3 A5), as the queue's line says.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-fusion` 18 | "Fewer particles out than in is always a fusion." | "When the content of every incoming particle is held by some outgoing particle (in the phaseMap form: each incoming particle has an occupied mode, with `mode_persistence`), fewer particles out than in is a fusion (SERIES-ALIGN-4, queue F1, CHECK-DRAFT-COLLAPSE-FUSION S1: FU-3's condition kept in the sentence, THEORY_COMMON 5)." |
| 2 | `collapse-fusion` 32 | "`Candidate` and `one_or_several` apply as they stand (no card);" | "`Candidate` and `one_or_several` apply as they stand (no card) once the joint history passes `Complete` as one history (UNTRACED; R2 does not ask it: queue F1, S3);" |
| 3 | `collapse-fusion` 32 | "if σ_o relates every outgoing particle (`occupied`, each outgoing particle nonzero), `count` o > m ⇒ o ∈ Sep." | "if σ_o relates every outgoing particle, `count` o > m ⇒ o ∈ Sep; right coverage needs its own premise, each outgoing particle holds an occupied mode (`hout` of `phase_sources`, UNTRACED): `Decay.Candidate.occupied` is `0 < y.count` and does not make each outgoing particle hold content (queue F1, S1; the gloss "(`occupied`, each outgoing particle nonzero)" is replaced)." |
| 4 | `collapse-fusion` 49 | "right totality from `occupied`." | "right totality from each outgoing particle holding an occupied mode (`hout` of `phase_sources`, UNTRACED; not from `occupied`, which is `0 < y.count`: queue F1, S1)." |
| 5 | `collapse-fusion` 84 | "**Gate report (G8):** new proofs N = 2 or 3 (FU-2, FU-3; FU-1 on R2), plus D-2 for any set A shared with `collapse-decay` (one proof for both); S = 0; W = 0; T = 0." | "**Gate report (G8):** new proofs N = 2 or 3 (FU-2, FU-3; FU-1 on R2), plus D-2 for any set A, held and counted by `collapse-decay` (queue F3; one proof for both); S = 0; W = the instance declarations the draft writes for the instances "(I)" of 3.1, 3.2 and 3.4 and for a4's cases, each for the author's yes by name (queue F1, S4; 5 in the draft after FIX-DRAFTS-3, its D7); T = 0." |

### Item F3

D-2's general declaration `no_outcome_without_totals` (any set A): held in `collapse-decay` (FIX-DRAFTS-3 placed its Lean in the decay draft, K1's statement and proof); decay's D-2 is its instance A = the separating options; `collapse-fusion` cites it (its card line, 3.4 (ii), a2, list (c), gate).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-fusion` 38 | "This is decay's D-2 with its set T replaced by any set A: **one card, frozen once** (decay's D-2 is the instance A = Sep, m = 1)." | "This is decay's D-2 with its set T replaced by any set A: **one card, held by `collapse-decay`** (`no_outcome_without_totals`; queue F3) (decay's D-2 is the instance A = Sep, m = 1)." |
| 2 | `collapse-fusion` 50 | "- **Shared: D-2 for any set A** (`no_outcome_without_totals`): decay's D-2 card with T := A; placed once by the controller, called by both documents." | "- **Shared: D-2 for any set A** (`no_outcome_without_totals`): **held by `collapse-decay`** (SERIES-ALIGN-4, queue F3; FIX-DRAFTS-3 placed its Lean in the decay draft: for every decidable set A of options, blocked ⇒ χ_A = 0, and with OCCUPY, χ_A = 0 ⟺ blocked); called here with A = Fus (`fusion_totals_test`, its instance)." |
| 3 | `collapse-fusion` 54 | "a2 For the controller, no question: freeze FU-2 (it replaces `split_chance_*` as instances) and D-2 for any set A once, so that `collapse-decay` and this document call one statement each (G2, G7)." | "a2 For the controller, no question: freeze FU-2 (it replaces `split_chance_*` as instances); D-2 for any set A is placed once, in `collapse-decay` (queue F3), and this document calls it (G2, G7)." |
| 4 | `collapse-fusion` 58 | "D-2 for any set A (shared with `collapse-decay`, frozen once)." | "D-2 for any set A (held by `collapse-decay`, queue F3; called here)." |
| 5 | `collapse-decay` 51 | "- **D-2 `stable_iff_no_separating_option`.** *Inputs:*" | "- **D-2 `stable_iff_no_separating_option`**, the instance A = the separating options of **D-2 for any set A, `no_outcome_without_totals`, held here** (SERIES-ALIGN-4, queue F3: FIX-DRAFTS-3 placed its Lean in this document's draft; for every decidable set A of options, blocked ⇒ χ_A = 0, and with OCCUPY, χ_A = 0 ⟺ blocked; `collapse-fusion` calls it with A = Fus). *Inputs:*" |
| 6 | `collapse-decay` 63 | "D-6, D-2 (i), D-3, D-8 (after a1's first step);" | "D-6, D-2 for any set A (`no_outcome_without_totals`, held here: queue F3) with D-2 (i) its instance, D-3, D-8 (after a1's first step);" |
| 7 | `collapse-decay` 89 | "**Gate report (G8):** new proofs N = 5 or 6 (D-1, D-2, D-3, D-6, D-8;" | "**Gate report (G8):** new proofs N = 5 or 6 (D-1, D-2 in its form for any set A, shared with `collapse-fusion`: queue F3, D-3, D-6, D-8;" |

### Item M1

`attr-magnetism` 3.3: **two clauses FALSE as written** (CHECK-DRAFT-ATTR-MAGNETISM K2: a uniform curl-free drive with Ω = e·X, e ≠ 0, changes the momentum by −(t₂ − t₁)Je ≠ 0; K1 and K1w: two paths with the same ends whose temporal integrals differ by 1/6). S1 and S2 applied with the check's exact text in 3.3, card M1 and 2.3; the reason is written at the place.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-magnetism` 38 | "a uniform curl-free drive gives ΔP = −J_Q[**a**(t₂) − **a**(t₁)]; ΔΦ = −∮**a**·d**X** between two paths with the same ends." | "a spatially uniform drive (Ω and **a** functions of t alone along the path, so ∇Ω = 0 and ∇ × **a** = 0) gives ΔP = −J_Q[**a**(t₂) − **a**(t₁)] (`uniform_drive_impulse`); between two paths over one clock interval with the same ends, ΔΦ = ∫[Ω(t, **X**₁) − Ω(t, **X**₂)] dt − (∫**a**·d**X**₁ − ∫**a**·d**X**₂) (`path_angle_loop`); where the two temporal integrals are equal and **a** does not change with t, ΔΦ = −∮**a**·d**X**, and by Stokes on any C² surface with that boundary, ΔΦ = −∫∫(∇ × **a**)·d**S** (`m1_spatial_stokes`, GAP). (SERIES-ALIGN-4, queue M1: the two clauses as written before, "a uniform curl-free drive" and the loop integral without the temporal integrals, were FALSE: CHECK-DRAFT-ATTR-MAGNETISM K2 and K1 prove the false cases over whole classes; corrected to the true statements the draft proves, not weakened.)" |
| 2 | `attr-magnetism` 58 | "the gauge clause; the impulse clause; the loop clause by Stokes on a surface with that boundary (GAP if Mathlib lacks it)." | "the gauge clause; the impulse clause (a spatially uniform drive: ∇Ω = 0 and ∇ × **a** = 0); the loop clause (the general difference with its two temporal integrals; −∮**a**·d**X** where they are equal and **a** does not change with t), by Stokes on a surface with that boundary (GAP if Mathlib lacks it) (queue M1)." |
| 3 | `attr-magnetism` 18 | "two paths with the same ends differ in the charge wave's angle by the loop integral of a." | "two paths with the same ends differ in the charge wave's angle by the loop integral of a, where their temporal integrals are equal (queue M1: without that condition the sentence was false, K1)." |

### Item M2

MG-P3's DERIVED label keeps its conditions: S-H, S-I and A3-M UNTRACED (gaps D-1, D-2), the anchor of msg_609 (HINT), and S-I for every direction: the check's S3 text at a6 and at "Listed" item (5). 3.3 already carried them.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-magnetism` 73 | "a6: MG-P3 relabelled from IMPORT to DERIVED on SR-1's premises (one line of motion) and `moving_observer_reads` (any velocity)." | "a6: MG-P3: DERIVED in SR-1 along one line of motion, on its premises: A3-M (UNTRACED, gap D-2), S-H and S-I (UNTRACED, gap D-1), the anchor of msg_609 (HINT). `moving_observer_reads` (proved, review pending) gives the split of the interval for any velocity as algebra; its reading as the change of frame in every direction rests on S-I (UNTRACED, gap D-1) (queue M2: the DERIVED label keeps its conditions)." |
| 2 | `attr-magnetism` 143 | "(5) MG-P3 is now carried by Part I's derivation (a6)." | "(5) MG-P3 is DERIVED in SR-1 along one line of motion on its premises, A3-M (UNTRACED, gap D-2), S-H and S-I (UNTRACED, gap D-1) and the anchor of msg_609 (HINT); in every direction it rests on S-I (a6; queue M2)." |

### Item B1

**Two lines FALSE as printed**, corrected to the true statements the draft proves (CHECK-DRAFT-GENERAL-BATCH-1): `unit-electric-charge` C-U1 (c) at 𝓘 = 0 (S2; K1, `normalized`, `zero_action`); `attr-amount-of-energy` C1's test "members pointing one way give 0" (S10; `aligned_test`, `aligned_counterclass`; recomputed: P = 1, H = 2, C = 1, two members: 4² − 2² = 12). The reason is written at each place.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `unit-electric-charge` 56 | "(c) J/𝓘 takes every value of [−1, 1], and m/n on both closings." | "(c) at 𝓘 > 0, J/𝓘 takes every value of [−1, 1], and m/n on both closings; at 𝓘 = 0 every state has J = 0 and the quotient is not defined (SERIES-ALIGN-4, queue B1: (c) as printed before was FALSE at 𝓘 = 0, CHECK-DRAFT-GENERAL-BATCH-1 K1, `normalized`, `zero_action`; a false statement corrected to the true one the draft proves, not weakened)." |
| 2 | `attr-amount-of-energy` 52 | "members pointing one way give 0. G2:" | "members pointing one way give 0 exactly when every member has H_k = C‖P_k‖; a nonempty family of identical momenta with a common H > C‖P‖ gives a positive invariant (`aligned_test`, `aligned_counterclass`) (SERIES-ALIGN-4, queue B1: the test as printed before, "members pointing one way give 0", was FALSE, CHECK-DRAFT-GENERAL-BATCH-1 S10, recomputed: P = 1, H = 2, C = 1, two members, invariant² = 12; a false statement corrected, not weakened). G2:" |

### Item B3

`bsm-pattern` a5 already read "until traced, UNTRACED"; it now also names the values' label (the listing's classifications, IMPORT) and that the draft's "IMPORT" for the rows follows the SPEC (the check's D8).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-pattern` 86 | "(`gen_roster.py` read an assistant's table: until traced, UNTRACED) (Codex)." | "(`gen_roster.py` read an assistant's table: until traced, UNTRACED; their values are the listing's classifications, IMPORT; queue B3: the draft's "IMPORT" for the rows follows this label at its next edition, CHECK-DRAFT-GENERAL-BATCH-1 D8) (Codex)." |

### Item B4

The five library statements shown to follow from the general cards, each marked an instance in its holder SPEC: `signed_total_allows_pair_absence` (of OC-2 / C2; KB3: `object-collapse`, `attr-antiparticle`, `particle-electron`), `Roster.total_fixes_no_component` (of `bsm-pattern` c1; K6a), `Quarks.Up.Inertia.Lemma.allocation_freedom` (of c1, the whole statement with its centre clause; K6b: `pattern-inertia`, which lists it, and `bsm-pattern`), `Composition.signed_images` (of c2, `quark-attributes` c8; K6c), `pde_conjunct_idle` (of `units-distance-velocity` U-3; K8b, S9). The circulation clauses of `continued_real_clock` and `one_coordinate` (K5, partial) are not among the five: section 5.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `object-collapse` 72 | "*Test:* n = 2, q = (1, −1), b = (1, 1) gives `signed_total_allows_pair_absence`; `particle-electron`'s c4" | "*Test:* n = 2, q = (1, −1), b = (1, 1) gives `signed_total_allows_pair_absence` (shown an INSTANCE: CHECK-DRAFT-GENERAL-BATCH-1 KB3; queue B4); `particle-electron`'s c4" |
| 2 | `object-collapse` 92 | "`signed_total_allows_pair_absence`, `emptying_changes_signed_total` (two modes) → OC-2 and `weightedTotal`'s definition" | "`signed_total_allows_pair_absence` (shown an INSTANCE of OC-2: CHECK-DRAFT-GENERAL-BATCH-1 KB3, queue B4), `emptying_changes_signed_total` (two modes) → OC-2 and `weightedTotal`'s definition" |
| 3 | `attr-antiparticle` 60 | "gives `signed_total_allows_pair_absence`, which it replaces (proof gate 9)." | "gives `signed_total_allows_pair_absence`, which it replaces (proof gate 9; shown an instance: CHECK-DRAFT-GENERAL-BATCH-1 KB3, queue B4)." |
| 4 | `particle-electron` 43 | "(`signed_total_allows_pair_absence`, SPECIFIC: c4)" | "(`signed_total_allows_pair_absence`, SPECIFIC: an instance of `object-collapse` OC-2, shown, CHECK-DRAFT-GENERAL-BATCH-1 KB3; c4)" |
| 5 | `particle-electron` 59 | "\| `TotalsKept.signed_total_allows_pair_absence` \| SPECIFIC (two modes, readings ±1); general form c4 \| 3.10 \|" | "\| `TotalsKept.signed_total_allows_pair_absence` \| SPECIFIC (two modes, readings ±1): an INSTANCE of `object-collapse` OC-2 `kept_totals_allow_absence` (shown: CHECK-DRAFT-GENERAL-BATCH-1 KB3; queue B4); c4 its set form \| 3.10 \|" |
| 6 | `bsm-pattern` 68 | "\| Instances \| `total_fixes_no_component` (of c1); `signed_images` (of c2);" | "\| Instances \| `total_fixes_no_component` (of c1; shown by the draft: CHECK-DRAFT-GENERAL-BATCH-1 K6a, queue B4); `signed_images` (of c2; shown, K6c);" |
| 7 | `bsm-pattern` 44 | "`allocation_freedom`'s first part (`quark-up`, inertia stores, reals: INSTANCE);" | "`allocation_freedom` (`quark-up`, inertia stores, reals: INSTANCE; the whole statement, centre clause included, follows from c1: K6b, queue B4);" |
| 8 | `pattern-inertia` 61 | "`wave_mean_zero`, `allocation_freedom`, `redistributions_rank`," | "`wave_mean_zero`, `allocation_freedom` (an INSTANCE of `bsm-pattern` c1 `sum_fixes_no_part`, the whole statement, centre clause included: CHECK-DRAFT-GENERAL-BATCH-1 K6b, queue B4), `redistributions_rank`," |
| 9 | `quark-attributes` 69 | "`signed_images` (of c8);" | "`signed_images` (of c8; shown by the draft, CHECK-DRAFT-GENERAL-BATCH-1 K6c: queue B4);" |
| 10 | `units-distance-velocity` 68 | "SPECIFIC, its general statement owed: `pde_conjunct_idle` (U-3)." | "INSTANCE of U-3, once U-3 is in the library: `pde_conjunct_idle` (the draft's `electric_double_test` states it word for word, CHECK-DRAFT-GENERAL-BATCH-1 K8b; queue B4)." |

### Item U1

`lib-anchors` MU's test cell ("none named") gets the storage-ring curves (Bailey et al. 1977) read through `collapse-decay` D-5; `particle-muon` 3.8 and H1 point to it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-muon` 41 | "the stored value λ_μ = 10¹³/21969803 s⁻¹ exactly, FIXED, test "none named" (`lib-anchors` MU, C11)." | "the stored value λ_μ = 10¹³/21969803 s⁻¹ exactly, FIXED (`lib-anchors` MU, C11), its test the stored-ring curves read through D-5 (queue U1)." |
| 2 | `particle-muon` 116 | "place that line in MU's test cell, or say why not (`lib-anchors` with `collapse-decay`)." | "place that line in MU's test cell, or say why not (`lib-anchors` with `collapse-decay`). **Applied** (SERIES-ALIGN-4, queue U1)." |

### Item U2

`attr-magnetism` 3.4's (I) cell and a4: the muon's g−2 as the listing on file prints it, (11659207.15 ± 1.45) × 10⁻¹⁰ (AGUILLARD 25, PRL 135 101802, combined with BENNETT 06, PR D73 072003, itself 11659208.0 ± 5.4 ± 3.3), read through a QED model labelled as such; never the 2021 run alone. Every digit read again here at the listing's text on file (`rpp2026-list-muon.pdf.txt`, lines 191, 204, 230 to 235, 1089, 1147).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-magnetism` 39 | "the ring (Muon g−2 2021) reads k_μ through a QED model" | "the ring reads k_μ through a QED model, labelled as such ("OBSERVED through a QED model"; the reduction (g−2)/2 = R/(λ−R), IMPORT): the listing on file prints (g−2)/2 = (11659207.15 ± 1.45) × 10⁻¹⁰ (AGUILLARD 25, PRL 135 101802, combined with BENNETT 06, PR D73 072003, whose own value is 11659208.0 ± 5.4 ± 3.3 in the same units), never the 2021 run alone (queue U2; `particle-muon` 3.6, H2)" |
| 2 | `attr-magnetism` 73 | "(`LEAN\patterns\evidence\UNI-21\mom\moments_pdg_nodes.csv`). a5:" | "(`LEAN\patterns\evidence\UNI-21\mom\moments_pdg_nodes.csv`). MG-D04, the muon: as the listing on file now prints it, AGUILLARD 25 combined with BENNETT 06, (11659207.15 ± 1.45) × 10⁻¹⁰, read through the QED model labelled as such; never the 2021 run alone (queue U2). a5:" |
| 3 | `particle-muon` 116 | "the same kind of supersession as TISHCHENKO 13 for TM-10." | "the same kind of supersession as TISHCHENKO 13 for TM-10. **Applied** (queue U2): `attr-magnetism` 3.4 and a4." |

### Item U3

The muon lifetime: TM-10's ANCHOR is TISHCHENKO 13, 2.1969803 ± 0.0000021 ± 0.0000007 μs (μ⁺ only), read again at the listing on file (lines 88, 89, 106, 108, 1117). The census average, 2.1969811 ± 0.0000022 μs (OUR AVERAGE, both signs, BARDIN 84's μ⁻ among them), is kept as a second reading with its IMPORT label (the CPT pairing), never the anchor: `lib-anchors` MU, `collapse-decay` a5, `particle-muon` 3.8 and H4. The stored λ_μ = 10¹³/21969803 s⁻¹ is unchanged (the same central value); δλ is now given for each printed uncertainty, exact by `fractions` and shown at 40 digits by mpmath (80-digit working precision): 0.4350778456227722845843293231353614803316 s⁻¹ (for 0.0000021 μs), 0.1450259485409240948614431077117871601105 s⁻¹ (for 0.0000007 μs), and the earlier 0.4557958382714757267073926242370453603474 s⁻¹ kept for the paper's combined 2.2 ps.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-decay` 59 | "1.6 × 10¹² μ⁺ events, IMPORT; the PDG RPP 2026 listing on file marks" | "1.6 × 10¹² μ⁺ events, IMPORT; positive muons only, so no CPT pairing enters: the anchor, queue U3; the listing's OUR AVERAGE, 2.1969811 ± 0.0000022 μs, pools both signs and so rests on the CPT pairing, IMPORT: a second reading, never the anchor; the PDG RPP 2026 listing on file marks" |
| 2 | `lib-anchors` 52 | "\| MU \| λ_μ (the Collapse's TM-10) \| τ = 2.1969803(22) μs as MuLan prints it ("2196980.3(2.2) ps"); λ_μ = 10¹³/21969803 s⁻¹ exactly = 455170.2170474628288656024817336778122225 s⁻¹; δλ = δτ/τ² = 0.4557958382714757267073926242370453603474 s⁻¹ (40 shown) \| MuLan's evaluated mean, IMPORT; the readings OBSERVED; arXiv 1211.0960, Phys. Rev. D 87, 052003 \| none named \| FIXED; an entry the anchors file lacks [C11] \|" | "\| MU \| λ_μ (the Collapse's TM-10) \| τ = 2.1969803 ± 0.0000021 ± 0.0000007 μs, TISHCHENKO 13 with the two uncertainties the PDG RPP 2026 listing on file prints, positive muons only (1.6 × 10¹² μ⁺ events): the anchor (queue U3); MuLan's paper prints the two combined ("2196980.3(2.2) ps", as this row had it); λ_μ = 10¹³/21969803 s⁻¹ exactly = 455170.2170474628288656024817336778122225 s⁻¹; δλ = δτ/τ² = 0.4350778456227722845843293231353614803316 s⁻¹ and 0.1450259485409240948614431077117871601105 s⁻¹ for the two printed uncertainties, and 0.4557958382714757267073926242370453603474 s⁻¹ for the combined 2.2 ps (40 shown each) \| MuLan's evaluated mean (TISHCHENKO 13), IMPORT; positive muons only, so no CPT pairing enters; the readings OBSERVED; arXiv 1211.0960, Phys. Rev. D 87, 052003. Second reading, never the anchor (queue U3): the listing's OUR AVERAGE, 2.1969811 ± 0.0000022 μs, pools both signs (BARDIN 84's μ⁻ among them) and so rests on the CPT pairing (IMPORT) \| the storage-ring curves (Bailey et al. 1977, stored μ⁺ and μ⁻; IMPORT, not yet read at the source, `particle-muon` a2) read through `collapse-decay` D-5, S_A(t) = S(∫₀ᵗ f/γ dt′): they test the stopped anchor together with `collapse-decay` E2's premise of sameness (queue U1; `particle-muon` H1) \| FIXED; an entry the anchors file lacks [C11] \|" |
| 3 | `particle-muon` 41 | "which carries the CPT pairing (IMPORT): a constraint, not TM-10's anchor (H4)." | "which carries the CPT pairing (IMPORT): a constraint and a second reading with that label, never TM-10's anchor (queue U3; H4)." |
| 4 | `particle-muon` 116 | "this document chooses neither: TM-10 is `collapse-decay`'s, the stored value `lib-anchors`'." | "**decided** by the project manager (SERIES-ALIGN-4, queue U3): TM-10's anchor is TISHCHENKO 13 (μ⁺ only, so no CPT pairing enters); the census average is a second reading, IMPORT (the CPT pairing), never the anchor; applied in `lib-anchors` MU, `collapse-decay` a5 and 3.8 here." |

### Item P1

**A strengthening** of `build-particle-overview` c1: `build_particle`'s export also carries the whole's readings on M³ + M¹ ((H, P) by SA-5; the plane across the ray, `particle-photon` c2; the path, Document 6), so the photon's instance (seven empty cells) is no longer the vacuum's. Decided on file (the approved compact line, A2, SA-5, Document 6): applied, not asked. The pseudo code gains step (6a); list (c) names it. Every particle SPEC's citation of `build_particle` stays valid (none renumbered).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `build-particle-overview` 46 | "output: for each space a, the share readings of W's transform, the admission verdict, each constant's state (fixed, or free with its partner), the reversal readings." | "output: for each space a, the share readings of W's transform, the admission verdict, each constant's state (fixed, or free with its partner), the reversal readings; **and the whole's readings on M³ + M¹** for every whole: (H, P) by SA-5, the plane across the ray (`particle-photon` c2), the path (Document 6). (SERIES-ALIGN-4, queue P1, a strengthening: on the seven Forms alone the photon's instance, seven empty cells, is the vacuum's; the approved compact line, Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E, with A2, SA-5 and Document 6, decides on file that the external terms belong to the construction: applied, not asked; `particle-photon` H-1. Every particle document's citation of `build_particle` stands.)" |
| 2 | `build-particle-overview` 46 | "(6) call the reversal readings; (7) export." | "(6) call the reversal readings; (6a) read the whole on M³ + M¹ (SA-5's (H, P); the path, Document 6; the electron's motion readings reach Part I's Lean through quark-up c4, `moving_observer_reads`); (7) export." |
| 3 | `build-particle-overview` 54 | "c1 `build_particle` as a general statement (reading 1 only; waits on A11; its parts are quark-up's c1);" | "c1 `build_particle` as a general statement (reading 1 only; waits on A11; its parts are quark-up's c1; its export carries the whole's readings on M³ + M¹ beside the seven Forms': queue P1);" |
| 4 | `particle-photon` 120 | "the electron's motion readings already reach Part I's Lean through quark-up c4 (`moving_observer_reads`), outside the card." | "the electron's motion readings already reach Part I's Lean through quark-up c4 (`moving_observer_reads`), outside the card. **Applied** (SERIES-ALIGN-4, queue P1): `build-particle-overview`'s card `build_particle`." |

### Item P2

The photon's empty stores: the zero kernel is held at `object-geometry` G-c (each space keeping its instance: `photonZeroWave` to `space-charge`, `zero_of_energy_zero` and `inertia_zero_iff` at `space-inertia`); the emptiness of light's stores at `attr-amount-of-energy` C2. The seven routings cite these two: `pattern-charge`, `pattern-charge-coupling`, `pattern-gravitational-coupling`, `pattern-inertia` (two routings), `pattern-overview`, `space-inertia`, and `particle-photon` itself (its rows and H-2).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-inertia` 67 | "`inertia_means_persist`, `zero_of_energy_zero`, `momentum_density`; Spectra" | "`inertia_means_persist`, `zero_of_energy_zero` (K_I's instance of the zero kernel, `object-geometry` G-c: queue P2), `momentum_density`; Spectra" |
| 2 | `pattern-inertia` 67 | "I.OWNER.photon → `particle-photon`;" | "I.OWNER.photon → `attr-amount-of-energy` C2, the emptiness of light's stores (`particle-photon` cites it: queue P2);" |
| 3 | `particle-photon` 56 | "the photon is not in its statement); E6 \| 3.2; H-2 \|" | "the photon is not in its statement); E6 \| 3.2; held at `object-geometry` G-c, each space keeping its instance (`photonZeroWave` → `space-charge`, its name to lose "photon"; `zero_of_energy_zero`, `inertia_zero_iff` → `space-inertia`): queue P2, cited here \|" |
| 4 | `particle-photon` 57 | "RP premise 2 (routed here)" | "RP premise 2 (routed here; the empty stores among them are held at `attr-amount-of-energy` C2 with G-c's zero kernels and cited here: queue P2)" |
| 5 | `particle-photon` 121 | "this document cites both and holds no copy." | "this document cites both and holds no copy. **Applied** (queue P2): the seven routings now cite G-c and C2." |
| 6 | `pattern-charge` 62 | "E1 `photonZeroWave` → `particle-photon`;" | "E1 `photonZeroWave` → `space-charge`, K_Q's instance of the zero kernel held at `object-geometry` G-c (its name to lose "photon", a Lean task; the emptiness of light's stores is `attr-amount-of-energy` C2; `particle-photon` cites both: queue P2);" |
| 7 | `pattern-charge-coupling` 66 | "the isolated photon's empty store (E.EXTRA.408) → `particle-photon`;" | "the isolated photon's empty store (E.EXTRA.408) → `attr-amount-of-energy` C2 with K_E's instance of the zero kernel, `object-geometry` G-c (`particle-photon` cites both: queue P2);" |
| 8 | `pattern-gravitational-coupling` 61 | "`Variation.zero_of_energy_zero` as the photon's empty store → `particle-photon`;" | "`Variation.zero_of_energy_zero` → `space-inertia`, K_I's instance of the zero kernel held at `object-geometry` G-c; the photon's empty store is `attr-amount-of-energy` C2 (`particle-photon` cites both: queue P2);" |
| 9 | `pattern-overview` 64 | "the photon's empty stores → `particle-photon`;" | "the photon's empty stores → `attr-amount-of-energy` C2, the zero kernel at `object-geometry` G-c with each space's instance (`particle-photon` cites both: queue P2);" |
| 10 | `space-inertia` 72 | "I.OWNER.photon → `attr-amount-of-energy` C2;" | "I.OWNER.photon → `attr-amount-of-energy` C2 (the emptiness of light's stores; the zero kernel at `object-geometry` G-c, `zero_of_energy_zero` and `inertia_zero_iff` its K_I instances here; `particle-photon` cites both: queue P2);" |

### Item P3

`force-carrying-excitation` X-3's energy line for light cites Document 6, 3.5 (iii) (`light_signal_time`, `ray_frequency_from_crests`, PROVED); for a whole that is not light the step stays as it was (a GAP if not on file).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-photon` 122 | "X-3's G2 search cites it." | "X-3's G2 search cites it. **Applied** (queue P3)." |
| 2 | `force-carrying-excitation` 49 | "3 the energy line with ∂_T f = 0 (a GAP if not on file);" | "3 the energy line with ∂_T f = 0: for light it is on file, Document 6, 3.5 (iii) (`light_signal_time`, `ray_frequency_from_crests`, PROVED: f·H the same at every place along a ray), cited (queue P3; `particle-photon` H-3); otherwise a GAP if not on file;" |

### Item P4

`attr-amount-of-energy` C2 step (4): the candidate on file, `space-spin` 3.4 and S2 (iv), is cited as the candidate; the step stays a GAP until drafted.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-amount-of-energy` 53 | "ℓ = 0 is the constant profile): HUNT, then write." | "ℓ = 0 is the constant profile): HUNT, then write; a candidate on file, cited as the candidate (queue P4; `particle-photon` H-4): `space-spin` 3.4 and S2 (iv) (k ≠ 0: E = 0 ⟺ Φ = 0; k = 0: Φ constant, Q = S = 0); the step stays a GAP until it is drafted, and C2's T1 checks it." |
| 2 | `particle-photon` 123 | "To be checked by C2's T1." | "To be checked by C2's T1. **Applied** (queue P4): C2 cites it as the candidate." |

### Item P5

Light's Granularity: `object-granularity`; light's Collapse: `object-collapse`; `particle-photon` n2 and n3 cite them.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `particle-photon` 124 | "This document cites them for n2, n3." | "This document cites them for n2, n3. **Applied** (queue P5)." |
| 2 | `particle-photon` 65 | "the origin of E = hν stops here. n3 light's Collapse: its absorber classes (COL X-24; M-10's zero pairing, `objects-framework` H13)." | "the origin of E = hν stops here; light's Granularity is held by `object-granularity` (its 3.6 is for spin; M³ and M¹ carry the least step, 3.5), cited (queue P5). n3 light's Collapse, held by `object-collapse` and cited (queue P5): its absorber classes (COL X-24; M-10's zero pairing, `object-collapse` 3.10 (iii), `objects-framework` H13)." |

### Item C1

`space-colour` 3.6 is **FALSE at the tip of the cone** ((e, j) = (0, 0): only the zero wave, k = 0; CHECK-DRAFT-GENERAL-BATCH-2 K6); corrected with the check's S1 text, the reason written at the place.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-colour` 46 | "so ∀(e, j) in the cone, ∀k ≥ k₀ (1 if e = ν\|j\| > 0, else 2), a wave with exactly k occupied lines;" | "so ∀(e, j) in the cone with e > 0, ∀k ≥ k₀ (1 if e = ν\|j\|, else 2), a wave with exactly k occupied lines, and no other k; at (0, 0) only the zero wave (k = 0) (`line_count_iff`) (SERIES-ALIGN-4, queue C1: the row as printed before was FALSE at the tip of the cone, (e, j) = (0, 0), where only the zero wave lies, CHECK-DRAFT-GENERAL-BATCH-2 K6; a false statement corrected to the true one the draft proves, not weakened);" |

### Item C2

`force-carrying-excitation` 3.1 names ANCHOR-EXT (OBSERVED, provisional; `TripRoutes`) beside the standing-wave axiom's TRIP-PHASE, ROUTE-TURN and EXIST-READING, as `wave_exists_iff_wholeTurn` takes them (the check's F1).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-carrying-excitation` 36 | "\| standing-wave axiom AXIOM (msg_1047; GRN-20: C-LIFT is the axiom); s = ħ (AN-1);" | "\| standing-wave axiom AXIOM (msg_1047; its TRIP-PHASE, ROUTE-TURN and EXIST-READING; GRN-20: C-LIFT is the axiom); ANCHOR-EXT (OBSERVED, provisional; `TripRoutes`), as `wave_exists_iff_wholeTurn` takes them (queue C2; CHECK-DRAFT-GENERAL-BATCH-2 F1); s = ħ (AN-1);" |

### Item C3

`bsm-new-particles` c1 is held by `space-charge` c6: SERIES-ALIGN-3 N1 had applied it (the card, G8, R4, list (c)); two residues still said "to write" without the holder (3.5's Lean cell and the gate table's row): now citations.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-new-particles` 43 | "the joint statement: **c1 to write**" | "the joint statement: **c1, held by `space-charge` c6** (to write there; queue N1; cited here: queue C3)" |
| 2 | `bsm-new-particles` 63 | "\| General, to write \| c1 \| GENERAL \| (c) \|" | "\| General, to write at its holder \| c1 (`space-charge` c6: queues N1, C3; cited) \| GENERAL \| (c), as a citation \|" |

### Item C4

`space-colour` c5 is an INSTANCE of `object-geometry` c1 (ii): SERIES-ALIGN-3 S1 had written it so; c5 now also names the drafted K_C instance `clock_registration_finite` and the check's verdict (1c).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-colour` 59 | "Test: the up's `clock_registration` summed over a band set, a call of c1 (ii) there." | "Test: the up's `clock_registration` summed over a band set, a call of c1 (ii) there; drafted as `clock_registration_finite`, the K_C instance (CHECK-DRAFT-GENERAL-BATCH-2 1c: the drafted `clock_change_canonical` is an INSTANCE of `object-geometry` c1 (ii) at b′ = b, c = f; queue C4)." |

### Item L-a

`local_on_complete` (with `ClosingP1.verdict`): one holder, `object-geometry` row G-i (rule R1; G-i already states it and its For the controller 1 records the decision). `attr-standing-waves` cites it, and so does every place that routed it to `attr-standing-waves` (`pattern-overview` S4 and its Lean list, `pattern-colour`, `pattern-flavour`, `pattern-inertia`, `pattern-gravitational-coupling`, `pattern-charge-coupling`, `space-colour`, `space-charge-coupling` twice, and `space-gravitational-coupling` H4's note).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-inertia` 67 | "`Pilot.ForAll.P1.local_on_complete`, `Pilot.Unfixed.ClosingP1.verdict` → `attr-standing-waves` (their one holder for every space, `pattern-overview` S4)" | "`Pilot.ForAll.P1.local_on_complete`, `Pilot.Unfixed.ClosingP1.verdict` → `object-geometry` row G-i (their one holder for every space: queue L-a, rule R1; `attr-standing-waves` cites it)" |
| 2 | `pattern-charge-coupling` 61 | "`ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `attr-standing-waves`, their one holder for every space (`pattern-overview` S4)" | "`ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `object-geometry` row G-i, their one holder for every space (queue L-a, rule R1; `attr-standing-waves` and `pattern-overview` S4 cite it)" |
| 3 | `pattern-gravitational-coupling` 61 | "`Pilot.ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `attr-standing-waves` (their one holder for every space, `pattern-overview` S4)" | "`Pilot.ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `object-geometry` row G-i with `R_closing` (their one holder for every space: queue L-a, rule R1)" |
| 4 | `pattern-overview` 64 | "`ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `attr-standing-waves` (one statement over every space);" | "`ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `object-geometry` row G-i (one statement over every space; queue L-a, rule R1);" |
| 5 | `pattern-overview` 124 | "S4. `local_on_complete`, `ClosingP1.verdict`: one holder, `attr-standing-waves` (four SPECs route them to their `space-*`, one here)." | "S4. `local_on_complete`, `ClosingP1.verdict`: one holder, `object-geometry` row G-i (SERIES-ALIGN-4, queue L-a, rule R1; before, `attr-standing-waves`, which now cites it; four SPECs route them to their `space-*`, one here)." |
| 6 | `space-colour` 77 | "`local_on_complete`, `ClosingP1.verdict` (`attr-standing-waves`);" | "`local_on_complete`, `ClosingP1.verdict` (`object-geometry` row G-i: queue L-a);" |
| 7 | `attr-standing-waves` 101 | "\| held here for every space, the pattern series' one holder (`pattern-overview` S4); built in the Pilot, review state not read here \|" | "\| held by `object-geometry` row G-i for every space (SERIES-ALIGN-4, queue L-a, rule R1: `R_closing` and `local_on_complete` have one holder there, `ClosingP1.verdict` beside them); cited here; built in the Pilot, review state not read here \|" |
| 8 | `pattern-colour` 59 | "(N7's `ForAll.P1.local_on_complete` and `Unfixed.ClosingP1.verdict` go to `attr-standing-waves`, their one holder for every space: `pattern-overview` S4)" | "(N7's `ForAll.P1.local_on_complete` and `Unfixed.ClosingP1.verdict` go to `object-geometry` row G-i, their one holder for every space: queue L-a, rule R1)" |
| 9 | `pattern-flavour` 69 | "`ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `attr-standing-waves` (their one holder for every space);" | "`ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` → `object-geometry` row G-i (their one holder for every space: queue L-a, rule R1);" |
| 10 | `space-charge-coupling` 51 | "`Pilot.ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` (`attr-standing-waves`', cited);" | "`Pilot.ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` (`object-geometry` row G-i's, cited: queue L-a);" |
| 11 | `space-charge-coupling` 78 | "`local_on_complete`, `ClosingP1.verdict` → `attr-standing-waves`;" | "`local_on_complete`, `ClosingP1.verdict` → `object-geometry` row G-i (queue L-a);" |
| 12 | `space-gravitational-coupling` 143 | "(with `local_on_complete`, `ClosingP1.verdict`, `pattern-overview` S4). H5" | "(with `local_on_complete`, `ClosingP1.verdict`, `pattern-overview` S4); decided otherwise: `object-geometry` row G-i holds all three (queues R1 and L-a). H5" |

### Item L-b

`unify-strong` S-2 and `attr-standing-waves` C3 are one statement on two cards: `attr-standing-waves` (build-order row 27) holds; `unify-strong` S-2 is a citation of C3 at s = 1, its statement kept, its pair family (a at i, −a at j) C3's "joint only" by substitution; `unify-strong`'s gate count is N = 2 now (S-2 counted at its holder); `space-colour` names C3 for `electric_colour_joint_only`.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-colour` 49 | "`electric_colour_joint_only` (INSTANCE of `unify-strong` S-2)" | "`electric_colour_joint_only` (INSTANCE of `attr-standing-waves` C3 at s = 1, which `unify-strong` S-2 cites: queue L-b)" |
| 2 | `attr-standing-waves` 54 | "Test: I = Fin 7, s = 1 gives `sevenReturns`'s clauses and E5. Freeze: yes." | "Test: I = Fin 7, s = 1 gives `sevenReturns`'s clauses and E5. Freeze: yes. **Holds `unify-strong` S-2** (`share_domains_every_space`, C3 at s = 1; SERIES-ALIGN-4, queue L-b: one statement on two cards, and this document is the earlier in the build order, row 27; `unify-strong` cites it)." |
| 3 | `unify-strong` 75 | "- **S-2 `share_domains_every_space`** (ROOT-L, beside `DomainReadings`)." | "- **S-2 `share_domains_every_space`: held by `attr-standing-waves`**, its card C3 `domain_tests_general` (every finite set of spaces, every s > 0; SERIES-ALIGN-4, queue L-b: one statement on two cards, and that document is the earlier in the build order, row 27); cited here, S-2 being C3 at s = 1, its statement as written (ROOT-L, beside `DomainReadings`)." |
| 4 | `unify-strong` 75 | "*Gate:* G1 A.4 (ii); G2 searched (on file only at Fin 7 and a = n/3); G3 GENERAL. Pure mathematics: **Codex.** Freeze now." | "*Gate:* G1 A.4 (ii); G2 searched (on file only at Fin 7 and a = n/3); G3 GENERAL. Pure mathematics, written once, as C3 at its holder; the pair family (a at i, −a at j) is C3's "joint only" by substitution (Σ = 0, a ∉ ℤ)." |
| 5 | `unify-strong` 21 | "*Proves here:* S-1, S-2, S-3." | "*Proves here:* S-1, S-3 (S-2 is `attr-standing-waves` C3, cited: queue L-b)." |
| 6 | `unify-strong` 112 | "a2 (A) DERIVE-CONF (T1) for S-1 and S-2, then CHECK (T2)" | "a2 (A) DERIVE-CONF (T1) for S-1 (S-2 at its holder, `attr-standing-waves` C3: queue L-b), then CHECK (T2)" |
| 7 | `unify-strong` 116 | "1 S-2 (Codex; freeze now)." | "1 S-2 (at its holder, `attr-standing-waves` C3: queue L-b; cited)." |
| 8 | `unify-strong` 142 | "A Codex deriver starts from (a) a3, a5, a6, a8 and (c) 1, 2: S-2 and S-3 are pure mathematics." | "A Codex deriver starts from (a) a3, a5, a6, a8 and (c) 2: S-3 is pure mathematics (S-2, (c) 1, is at its holder: queue L-b)." |
| 9 | `unify-strong` 148 | "**Gate report (G8):** new proofs N = 3 now (S-1, S-2, S-3; S-3 may be a call chain)" | "**Gate report (G8):** new proofs N = 2 now (S-1, S-3; S-3 may be a call chain; S-2 is counted at its holder, `attr-standing-waves` C3: queue L-b)" |

### The state lines

Each changed SPEC's state line gained one sentence at its end, "**Changed Sat 5 Dec 2026, 23:26 PST (by `date`)** by SERIES-ALIGN-4 (`reviews\SERIES-ALIGN-4.md`): <its items>. Nothing derived; no build." (37 sentences; each names that file's items).


## 3. The library candidates

**None changed.** The brief allows the candidate files "for the errata the queue names", and this queue names none for this pass. G5 places K-X.14's row at "the next library round (candidate row)", and O3 names no candidate row. The rows they bear on are listed for the next candidate round (section 7, item 8). The backups `*.before_align3.md` beside the candidates are SERIES-ALIGN-3's and are untouched.

## 4. Length

No page measure is on file, so the measure is words. Every addition is one of three things: a citation of a holder; a correction an item requires, given in the check's own words; or a holder's note. One file got shorter: `collapse-velocity`, whose written form of the domain moved to its holder. The three cards moved to their holders (`attr-antiparticle` C2, `build-particle-overview` c3, `unify-strong` S-2) keep their statements where they stood, now marked as citations, so each grew by its citation line; cutting them to a bare pointer would be the next pass's choice, not this one's ("no card cut"). The 37 state-line sentences add 980 words of the total 3,815.

| File | Words before | Words after | Change |
|---|---|---|---|
| `attr-amount-of-energy` | 5,826 | 5,971 | +145 |
| `attr-antiparticle` | 5,254 | 5,345 | +91 |
| `attr-magnetism` | 5,634 | 6,010 | +376 |
| `attr-standing-waves` | 5,508 | 5,580 | +72 |
| `bsm-new-particles` | 6,551 | 6,601 | +50 |
| `bsm-pattern` | 5,682 | 5,752 | +70 |
| `build-particle-overview` | 1,977 | 2,189 | +212 |
| `collapse-decay` | 5,722 | 5,865 | +143 |
| `collapse-fusion` | 5,071 | 5,297 | +226 |
| `collapse-velocity` | 5,436 | 5,397 | -39 |
| `force-carrying-excitation` | 5,850 | 5,927 | +77 |
| `geometry-where-when-what` | 6,274 | 6,302 | +28 |
| `lib-anchors` | 7,006 | 7,180 | +174 |
| `object-collapse` | 6,290 | 6,788 | +498 |
| `object-geometry` | 7,309 | 7,372 | +63 |
| `object-granularity` | 9,096 | 9,413 | +317 |
| `objects-framework` | 6,018 | 6,057 | +39 |
| `particle-electron` | 4,726 | 4,785 | +59 |
| `particle-muon` | 5,692 | 5,774 | +82 |
| `particle-photon` | 6,925 | 7,072 | +147 |
| `pattern-charge` | 4,398 | 4,452 | +54 |
| `pattern-charge-coupling` | 5,906 | 5,949 | +43 |
| `pattern-colour` | 5,665 | 5,686 | +21 |
| `pattern-flavour` | 6,574 | 6,597 | +23 |
| `pattern-gravitational-coupling` | 5,609 | 5,650 | +41 |
| `pattern-inertia` | 5,806 | 5,879 | +73 |
| `pattern-overview` | 5,914 | 5,971 | +57 |
| `quark-attributes` | 5,091 | 5,120 | +29 |
| `space-charge` | 4,305 | 4,406 | +101 |
| `space-charge-coupling` | 8,272 | 8,307 | +35 |
| `space-colour` | 6,282 | 6,424 | +142 |
| `space-flavour` | 6,107 | 6,133 | +26 |
| `space-gravitational-coupling` | 8,154 | 8,193 | +39 |
| `space-inertia` | 6,868 | 6,908 | +40 |
| `unify-strong` | 6,259 | 6,387 | +128 |
| `unit-electric-charge` | 5,696 | 5,773 | +77 |
| `units-distance-velocity` | 6,756 | 6,812 | +56 |
| **all 37** | 221,509 | 225,324 | +3,815 |

## 5. For the project manager: found, not changed (outside the items, or in files this pass may not change)

1. **For the author, with B15 (O4):** "stable" is placed in two files. B15's default puts it in the standing-wave axiom's file, beside "admissible". The v0.3 Collapse candidate puts it in the Collapse file at COL-22, its line 44: "stability is held here (COL-22; msg_36, msg_112, msg_921; result 10)". B15 has said since 4 December 13:30 that "one of them gives way on your answer". This pass changed only where that is recorded (`object-collapse`).
2. **a3 has two holders.** `units-distance-velocity` holds a3, the least length per least time step on each internal space ("held here", SERIES-ALIGN-3 U1, 23:01). `object-granularity` 3.8 and its For the controller 1 also say it holds a3, by the project manager's decision of 5 December as its writer records it (22:45), and that `units-distance-velocity` cites it. This is not a queue item, so neither was changed, and one holder is to be chosen.
3. **P-TICK2's home (O3).** The queue says D7's results (FIX_LOG_2 T-1, P-TICK2, and T-2) land in `object-granularity`. That was applied in `object-collapse` For the controller 3. But `object-granularity` 3.5 (v) says that P-TICK2, the offset per tick, "stays `object-collapse`'s". One home is to be chosen for T-1.
4. **CHECK-DRAFT-GENERAL-BATCH-1, findings outside the queue:**
   - S8 says `bsm-pattern` 2.6, "for every number of parts, another set of parts has the same total and a different value at any chosen part", is **false at one part** (`sole_part`; the card itself has the two-member hypothesis). A correction of the same kind as B1, but not queued.
   - S1: C-U1's main clause is `single_mode_realizable`; add it to E3.
   - S3: `electric_cycles_differ` and `three_senses`, what the relabel can claim.
   - S4: two labels of q = κJ, `attr-antiparticle` 3.4 "EL-P5, UNTRACED" against `unit-electric-charge`'s "DEFINITION (QD1)".
   - S5: the circulation clauses of `continued_real_clock` and `one_coordinate` are instances of C1 (K5a, K5b), and `partial_rotation` is `diagonal_test` on a subtype. These are partial, so they are not among B4's five.
   - S10, the optional part: C1 (iii) may read "↔".
5. **CHECK-DRAFT-ATTR-MAGNETISM, findings outside the queue:**
   - S4: the G8 line (W = 1, T = 1 now).
   - S5: 3.5's bound strengthened to pq joint states.
   - S6: 3.6's W̄_{2k}, a strengthening.
6. **CHECK-DRAFT-GENERAL-BATCH-2, findings outside the queue:**
   - S2: `space-colour` c1 (iii), "a two-line smooth twisted free solution". Both lines are occupied exactly when ν|j| < e, and on the boundary only one line can be. That reads as false on the boundary as printed; not queued.
   - S3: c3's test.
   - S5: name the IMPORT wherever a free solution is read as physics.
   - G1: `geometry-baryon-constraints` C1 and `phaseMap` as the centre-shift form.
   - F2 to F4: `force-carrying-excitation` X-1's trip reading; n5's vacuous pass.
   - D10.
7. **`attr-amount-of-energy` picture P4** reads "adding inputs: pointing one way the total stays like light". It is not load bearing, but it sits beside the corrected test (B1). It is right for light-like inputs only; to read at the next pass.
8. **`build-particle-overview` still asks B3 and A11** ("nothing is built before the author answers B3"; "waits on A11"). `object-collapse` lists A9, A11 and B3 as "Decided, out of every list", and `particle-photon` calls A11 "decided on file". Not a queue item.
9. **Lean and plan follow-ups of this pass:**
   - `photonZeroWave` is to lose "photon" in its name (P2).
   - The PROOFS.json rows of `internal_change_preserves_clock` (tied to `object-collapse`; now held by `object-geometry`) and of OC-2's placement.
   - OC-2's Lean correction D6.
10. **The Collapse candidate's COL-22** still prints "mean 2.1969803(22) μs (MuLan, evaluated, IMPORT), inverse 455170.22(46) s⁻¹". The inverse is a rounded display (rule 11), and the anchor now reads TISHCHENKO 13 with both printed uncertainties (U3). This is for the next candidate round, since the queue names no candidate erratum.
11. **For the four other writers (not edited here):**
    - `particle-gluon` line 30 cites "`build_particle` (build-particle-overview c1, with `particle-photon` H-1)". H-1 is now applied in c1 (P1), so the qualifier can go. Its line 39 cites both `attr-standing-waves` C3 and `unify-strong` S-2, and S-2 is now a citation of C3 (L-b).
    - `particle-higgs` already applies P1. Its line 124 compares its renamed store to the photon's `photonZeroWave`, which now goes to `space-charge` as G-c's K_Q instance (P2).
    - `particle-tau` already applies U3 as decided.
    - `particle-electron-neutrino`: no place found that these items touch.
12. **QVET_1 FX-1 and WHO_HOLDS_WHAT row 17** still hold the tick in the Collapse. One is a plan file and the other a live library file, and both are outside this pass's files (O3).

## 6. Premises and laws the changed text rests on; rule 9

Nothing new is derived. What this pass computed or read:
- δλ_μ for each of TISHCHENKO 13's two printed uncertainties: exact rationals by `fractions`, shown at 40 digits by mpmath at 80 digits of working precision. The central value and the earlier combined δλ were reproduced first.
- The recomputation of B1's counterexample, by exact integer arithmetic.
- The listing's digits, read at its text on file.
- The Lean statement of `ordinary_action_counterexample`.

Every label is the one on file:
- TISHCHENKO 13: an evaluated mean, IMPORT; the registrations OBSERVED. The CPT pairing behind the census average: IMPORT.
- QED-reduced values: "OBSERVED through a QED model". The ring's reduction (g−2)/2 = R/(λ−R): IMPORT.
- SR-1's premises: A3-M, S-H, S-I UNTRACED; msg_609 HINT.
- `hout`, `Complete` on the joint history, and OCCUPY: UNTRACED.
- ANCHOR-EXT: OBSERVED, provisional.
- The standing-wave axiom: AXIOM, msg_1047.
- SA-5, A2, the compact line: as approved.
- EXT-CLOCK: UNTRACED.

**Unreviewed laws and imports that the changed lines rest on: none new.** They are the same as before: the CPT pairing (now named at the second reading), the ring's reduction and the QED model (U2), and SR-1's premises (M2). No premise of general relativity enters a changed line, and the first paper appears nowhere.

**Rule 9:**
- M1, B1 and C1 correct false statements (section 1); none is a weakening.
- P1 is a strengthening.
- M2, F1's S1 and S3, and the restored condition in `collapse-fusion` 2.1 put back conditions the results always had.
- Every moved card keeps its full statement at its holder.
- U3 keeps the non-anchor value with its label.
- O4 decides nothing.

## 7. Not done, and why

1. **Lean task L5** (listed only): the collapse Lean's README is stale on ROLLS-OCCUR (`object-collapse` a7; CHECK-LIB-ROLLS-OCCUR-AT gives the text). It is for one Lean writer of the patterns root, and this pass changes no Lean.
2. **Claude tasks** (recorded by the queue, not SPEC edits): the proof-gate audit of the 39 collapse Lean modules (`object-collapse` a2); DERIVE-C2, "a collapse of one wave changes the odds of every wave it overlaps", then OC-1 `collapse_changes_overlapped_odds` after it (`object-collapse` a3).
3. **F2** (a Claude derivation task, queued): the choice of R1 or R2 for how the event acts on incoming histories, `collapse-fusion` a1's first step. This pass wrote only S3's condition on R1 (item F1); it did not choose.
4. **Draft corrections** (FIX-DRAFTS-4, queued): D1, which names the pair-energy gradient (IMPORT) and the laboratory's single-clock domain in the force reading's docstrings; and the M4 gap comment's first step, the differentiability of the representation along its axis turns.
5. **Data tasks** (a Claude data agent; Codex is out until 10 December): muon a1, every muon line read again on the listing's PDF, since the extracted text shifts its columns; and muon a2, Bailey 1977, Rossi and Hall 1941, Garwin 1957, Hughes 1960, and AGUILLARD 25's reduction. U1's test cell names Bailey 1977 as "IMPORT, not yet read at the source" until a2 reads it.
6. **P6** (the plan programs' next run): the plan row saying LI-1 to LI-3 and TwoPhotonParity have no gate verdicts. They now have them in `particle-photon`'s gate table.
7. **G1's plan entry** for `granularity-the-grain`: the plan programs (PLAN-TOOLS-FIX's successor run).
8. **For the next library round** (listed only; the queue names no candidate erratum this pass):
   - K-X.14's candidate row (G5).
   - The tick's rows: GRN-28 and K-1.7 as the home of its size, TM-5 and COL-20 pointing there (`object-granularity` a7 (v); O3), with WHO_HOLDS_WHAT row 17 on the author's yes.
   - COL-22's muon line (section 5, item 10).
9. **QVET_1 FX-1** (a plan file) is to cite the tick at `object-granularity` 3.5 (v) (O3): not a file this pass may change.
10. **The four SPECs being written by other agents**: not edited; what touches them is in section 5, item 11.
11. **Already applied before this pass, so no row here:** B2, `bsm-pattern`'s "p + q ≥ 5" (SERIES-ALIGN-3 N2; confirmed at its lines 79 and 91); F1's S2, electric charge as A3 item 5, AXIOM (SERIES-ALIGN-3 A5; confirmed at `collapse-fusion` 3.4 and E2). C3 and C4 were applied by SERIES-ALIGN-3 (N1, S1) except for the residues changed here.
12. **Unchanged, as the queue says:** `wf-curvature`'s blocker (its Card WT needs arrangements that change in time) and Q3 (the two electrostatic rows hold different statements; nothing merged).
13. **Outside the queue, listed, not applied:** the check findings in section 5, items 4 to 6, and the two-holder and home questions in items 2 and 3.
