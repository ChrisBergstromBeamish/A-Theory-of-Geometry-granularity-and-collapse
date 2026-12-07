**State, Sat 5 Dec 2026, 23:07 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read, as the COMMON block of `specs\SERIES_WAVE_1_MESSAGES.md` asks (with PROOF_GATE's ten tests, for item B1). Every item of `specs\SERIES_ALIGN_3_QUEUE.md` applied or listed, with the coordinator's two additions of 5 December (the citations to `object-geometry`; the Geometry candidate's rows). 38 SPECs changed in place, each backed up first to `docs\{id}\SPEC.before_align3.md`; three library files changed, each backed up first to `{name}.before_align3.md`: `library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`, `library\ANCHORS_candidate2.md`, `library\SOURCE_FILE_ERRATA.md`. Never touched: `object-geometry`, `object-collapse`, `object-granularity` (read only), every live file of the axioms folder, the plan files, every Lean file. No build, no Lean run, no git. Read: the queue, COMMON, THEORY_COMMON, PROOF_GATE, both model reports, `docs\object-geometry\SPEC.md` (3.4 to 3.8, the cards, For the controller), CHECK-DRAFT-ATTR-EXCLUSION (sections 3, 9, 10), the changed SPECs at every place changed, the Lean of `spin_axis_witness_goal`, `amplitude_symmetry`, `carried_flavour_clock`, `electric_thirds`, `separated_electric`, `DSpace` and the axioms log, `register.json`'s two electrostatic rows, the plan's rows named below; about 900 KB. Next: the project manager (sections 5 and 7).

# SERIES-ALIGN-3: the third consistency pass over the finished specifications

Every change is listed with its exact old and new text. The rows of section 2 were produced by a script from each backup against the changed file: one row per changed line, the old and the new text being the shortest span that holds every change in that line, widened by six words on each side (a whole new or replaced line is shown whole). The full old file is the backup beside each file. Every changed SPEC's state line also gained one sentence, "**Changed Sat 5 Dec 2026, 23:01 PST (by `date`)** by SERIES-ALIGN-3 (`reviews\SERIES-ALIGN-3.md`): …", naming its items (38 sentences, not repeated in the tables).

As the brief says: S1 supersedes F1 and C2; R1 extends S1, and, being later than Q2, R1 also supersedes Q2's first half (the circle results are held by `object-geometry` c6, `space-inertia` keeping its instance). The coordinator's message of 5 December applies S1 and R1 in detail: `object-geometry` c1 `modal_totals_kept`, c3 `modal_energy_sum`, c4 `fixed_end_interval_general`, c6 `circle_modes_general` and row G-i hold the shared statements, and each space keeps its own instance and cites the card.

No list item, card or finding was cut. Four cards became citations of their holders, each kept in its list with its statement: `bsm-pattern` c2 (now `quark-attributes` c8), `bsm-new-particles` c1 (now `space-charge` c6), `pattern-inertia` c1 (`space-inertia` c1), `space-charge` c5 (`Pilot.P.Lemmas`). Seven cards became instances of an `object-geometry` card, each kept with its instance: `space-charge` c1, `space-colour` c5, `space-flavour` c1, `space-spin` S3, `space-inertia` c2, `space-gravitational-coupling` c2 (i) to (v), `objects-framework` FE-1; and `pattern-charge-coupling` c1 is the instance of `space-charge-coupling` e1 (iv). One question left a list (b) because the author's own words decide it (A9 in `attr-magnetism` and `attr-handedness`).

## 1. Rule 9, stated plainly, and item B1's tests

### Item S2: a result that is PROVED was called BLOCKED

**What was weakened before this pass, where, and why it is corrected.** `Patterns.Analysis.Targets.spin_axis_witness_goal` (`LEAN\patterns\Patterns\Analysis\Targets.lean`, line 125: for every p, q, the Hopf-chart gradient integral of the normalised highest-weight channel equals (p + q)(p + q + 2)·p!q!/(p + q + 1)!) is closed by `Pilot.Closed.spin_axis_witness_goal_closed` (`Pilot\MA\Closures.lean`, line 90, no `sorry`); `reports\pilot\MA\logs\Axioms.log` line 3 reads "'Pilot.Closed.spin_axis_witness_goal_closed' depends on axioms: [propext, Classical.choice, Quot.sound]" (read here, not rerun). Three places called it BLOCKED; each is corrected to PROVED with that citation:
1. `pattern-spin` 3.4 (the Lean column) and its title note (rows in section 2, item S2).
2. `pattern-overview`'s title note (section 2, item S2).
3. DEF S-1 SP1a in the live `DEFINITIONS_ATTRIBUTES_v0.1.md`, which has no candidate file: erratum **E20** in `library\SOURCE_FILE_ERRATA.md` (section 3). Read at its line: SP1a (line 230) does not write the word BLOCKED of the witness; it lists the label lattice as PROVED and the round spectrum as BLOCKED, and its §3 (line 244) omits the closed witness from "Functions that exist", so the witness is read as not proved. E20 adds it at both places.
What stays BLOCKED, and is still said so: the round Laplacian (the spectrum, multiplicity and completeness, `round_character_*_goal`; `space-spin` S1), and whether the closure closes S.EXTRA.274 (`space-spin` a4).

### Item X1: correcting a false statement to its true form is not a weakening

`attr-exclusion` 3.2 (iii) and its description of E1 said the M3,1 pairing of two intensities is the same for both orderings "for every kernel and every two measures". That statement is FALSE: CHECK-DRAFT-ATTR-EXCLUSION K1 proves a counterexample in Lean (μ = Σ_n δ at (n + 1)e, ν = δ at 0 plus δ at e/2, K = 1 at the distance 1/2 and at every whole distance: one ordering gives 1, the other 0, and the same at every displacement d). A false statement carries no result, so removing its false case takes nothing away. The carrier, `Forces.Projection.pair_exchange`, always had the hypothesis `hi` (the pair function integrable on the product); the SPEC now says what the Lean proves, and the conclusion 3.2 draws (wherever the M3,1 pairing is defined it cannot tell the two exchange signs apart) stands at full strength. This reason is written at the place (3.2 (iii) and E1).

### Item N2: bsm-pattern's c2 threshold, recomputed from c2's own formula

c2 (`whole_charge_range`, now `quark-attributes` c8): for u − d = 1 and p forward, q reversed parts, the set of whole charges is {p·d − q·u + m : m ∈ ℕ, m ≤ p + q}. At the thirds, u = 2/3, d = −1/3, it runs from −(p + 2q)/3 to (2p + q)/3 in steps of 1. Its members are integers exactly when 3 ∣ p + 2q, that is 3 ∣ p − q, which is whole signed baryon number B = (p − q)/3 (then every member is an integer). So |Q| = 3 at a whole B needs 3 ∣ p − q and 2p + q ≥ 9 (Q = +3) or p + 2q ≥ 9 (Q = −3). Computed exactly (Python `fractions`, every (p, q) with p + q ≤ 7):

| p + q | (p, q) with whole B | B | range of Q | largest \|Q\| |
|---|---|---|---|---|
| 0 | (0, 0) | 0 | [0, 0] | 0 |
| 2 | (1, 1) | 0 | [−1, 1] | 1 |
| 3 | (3, 0); (0, 3) | 1; −1 | [−1, 2]; [−2, 1] | 2 |
| 4 | (2, 2) | 0 | [−2, 2] | 2 |
| 5 | (4, 1); (1, 4) | 1; −1 | [−2, 3]; [−3, 2] | 3 |
| 6 | (6, 0); (3, 3); (0, 6) | 2; 0; −2 | [−2, 4]; [−3, 3]; [−4, 2] | 4; 3; 4 |

(At p + q = 1 and 4 the other pairs have B not whole, and the program found no whole charge at any non-whole B, as the divisibility says.) So the first |Q| = 3 at a whole signed baryon number is at p + q = 5, (p, q) = (4, 1) and (1, 4), as `bsm-new-particles` R5 found; at p + q = 4 the only whole case, (2, 2), reaches ±2 and no further. `bsm-pattern`'s "c2 at p + q ≥ 4" (meeting point and n4) is corrected to p + q ≥ 5, with this computation stated at the meeting point. A correction of a wrong number, not a weakening: the statement c2 itself is unchanged.

### Item B1: the proof gate's ten tests on the two Lean declarations

Read at `LEAN\patterns\particle-patterns\ParticlePatterns\Confinement.lean` (lines 59 to 68 and 94 to 103) and the targets `UnifiedTargets\Confinement.lean` (lines 39 to 50); `DSpace` at `collapse\collapse-from-observation\CollapseFromObservation\DomainReadings.lean` line 20 (`def DSpace (u : Fin 7 → ℂ) : Prop := ∀ a, u a = 1`).

| Test | `electric_thirds`: (∀ n : ℤ, WholeTurn 1 (n/3) ⟺ 3 ∣ n) ∧ (∀ u d : ℤ, WholeTurn 1 ((2u − d)/3) ⟺ 3 ∣ u + d) | `separated_electric`: ∀ u d, ∀ x : Fin 7 → ℝ, x 0 = (2u − d)/3 → (trip waves exist ⟺ 3 ∣ u + d) ∧ (DSpace (turnFactor ∘ x) ⟺ 3 ∣ u + d ∧ ∀ i : Fin 6, turnFactor (x i.succ) = 1) |
|---|---|---|
| G1 claim | `unify-strong` 3.B2 (B.1, B.2); `bsm-pattern` 3.4 (ii); the thirds of `attr-standing-waves` 3.7 | `unify-strong` 3.A4 (i) (A.4); `bsm-pattern` 3.4; `geometry-where-when-what` 3.4 ("Inside"); `quark-up` 3.4 |
| G2 not already proved | the library gives it by substitution: `wholeTurn_iff` (GENERAL, every s ≠ 0, every Q) at s = 1, Q = n/3 and Q = (2u − d)/3, then `Composition.net_count_integrality` (GENERAL, every u, d ∈ ℤ); its proof is exactly that call chain | no one library result gives it: `DSpace` is defined on Fin 7 only; its general statement over every finite set of spaces is written nowhere yet (`attr-standing-waves` C3, `unify-strong` S-2: to write); its proof calls `electric_thirds`, `turnFactor_div_eq_one_iff`, `wave_exists_iff_wholeTurn` (GENERAL) |
| G3 general | general in n, u, d; it fixes s = 1 (the reading in units of the least return: a conversion to one observer's units, which passes; `unit_ratio_turns` covers every m) and the share 1/3 (the thirds, fixed by observation, SA-8: "the measured values of a chosen object", which does not pass) | general in u, d, x; it fixes Fin 7 (the seven spaces of A2, where the class is every finite set of spaces), the thirds and s = 1 |
| G4 no special place | passes | passes |
| G5 not one objection | passes (answers none) | passes |
| G6 not weaker | passes: the verdict changes no statement | passes |
| G7 needed | as the instance at the thirds (`unify-strong` B.2, `bsm-pattern` 3.4 (ii)) | for A.4 and `geometry-where-when-what` 3.4 until C3 stands, then as its instance |
| G8 reported | an INSTANCE: in no N and no S | SPECIFIC, its general statement an obligation; an INSTANCE once C3 stands |
| G9 physics proof | none of its own | none of its own (C3's) |
| G10 reviewed | CONFINE-1's review on file | CONFINE-1's review on file |
| **Verdict** | **INSTANCE** (of `wholeTurn_iff` with `net_count_integrality`) | **SPECIFIC by the number test, an INSTANCE of `attr-standing-waves` C3's first equivalence once C3 stands** (`unify-strong` S-2 at s = 1) |

The same words are written in `unify-strong` (which called both GENERAL), `attr-standing-waves` (which called both SPECIFIC), `bsm-pattern` (R1 and its gate) and `geometry-where-when-what` 3.4 (which called `separated_electric` GENERAL). Both results stand at their full statements (every u, d, x); only the class is named: not a weakening.

## 2. The changes, by item

### Item G1

The overlap's data on an internal space: one holder, `geometry-where-when-what` 3.5 (its a3, card c2); `unify-weak` a3, `objects-framework` (vi) and `attr-standing-waves` C7 cite it.
Rows here that also carry: G3.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-standing-waves` 58 | "C_a, C_b and ν: a reading is" | "C_a, C_b and ν (the overlap's data on an internal space, held by `geometry-where-when-what` 3.5, its card c2 and derivation a3: queue G1; cited): a reading is" |
| 2 | `geometry-where-when-what` 130 | "as its definition." | "as its definition. **Applied** (SERIES-ALIGN-3, queue G1 to G3): (i) held here at 3.5; `unify-weak` a3, `objects-framework` (vi) and `attr-standing-waves` C7 cite it; (ii) held here (a2); `collapse-decay` and `collapse-fusion` cite it; (iii) `unify-strong` 3.A3 cites 3.4." |
| 3 | `objects-framework` 75 | "GEO; Part II." | "GEO; Part II. The data on an internal space are held by `geometry-where-when-what` 3.5 (its a3 and card c2, Part II's face of GEO D-13: queue G1; cited)." |
| 4 | `unify-strong` 63 | "is still to define"). That the overlap" | "is still to define"); its definition is `geometry-where-when-what` 3.4 ("The overlap, both cases": the cross terms B(z_k, z_l) of S-3, inside one particle and between particles, two instances of one statement; DEFINITION to write there, card c3, a1; queue G3), with the overlap's data on an internal space held at its 3.5 (queue G1). That the overlap" |
| 5 | `unify-weak` 74 | "each internal space from msg_1378, msg_88" | "each internal space (the data on an internal space are held by `geometry-where-when-what` 3.5, its derivation a3 and card c2, Part II's face of GEO D-13: queue G1; cited, run once there) from msg_1378, msg_88" |

### Item G2

The separation comparison (`Decay.Boundary.apart`, X-21): one holder, `geometry-where-when-what` a2; `collapse-decay` and `collapse-fusion` cite it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-decay` 33 | "supplied (X-21 NOT FIXED): every statement holds" | "supplied (X-21 NOT FIXED; its one holder, the separation comparison, is `geometry-where-when-what` a2: queue G2; cited): every statement holds" |
| 2 | `collapse-fusion` 30 | "supplied (X-21 NOT FIXED: every statement holds" | "supplied (X-21 NOT FIXED; its one holder, the separation comparison, is `geometry-where-when-what` a2: queue G2; cited: every statement holds" |

### Item G3

`unify-strong` 3.A3's "not yet a definition" cites `geometry-where-when-what` 3.4 ("The overlap, both cases", where the cross terms are defined as the overlap).

No row of its own: see the item that carries it.

### Item G4

Decided by `object-geometry` 3.5 ("separate laws" for GEO line 0.6; "apart" only for `Decay.Boundary.apart`). Here: `geometry-where-when-what`'s note and the Geometry candidate's line 0.6 (section 3).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `geometry-where-when-what` 133 | "of "apart"** (PORT): `object-geometry` to rename one." | "of "apart"** (PORT): decided by `object-geometry` 3.5 (queue G4): GEO line 0.6 and the terms page's row read "separate laws"; "apart" stays only for `Decay.Boundary.apart`, the separation comparison held here (a2); the library's wording changes at its next edition (the Geometry candidate carries it: SERIES-ALIGN-3)." |

### Item U1

`granularity-the-grain` is an index id (`register.json`) with no entry in the plan (`plan\DOCUMENTS.json` has no such document; `plan\BUILD_ORDER.md` has no row), so by the queue's rule a3 is held in `units-distance-velocity`; `collapse-velocity` cites it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-velocity` 63 | "(the Units page; `collapse-minimum-step`, `units-distance-velocity`); (5) the spatial" | "(the Units page; held by `units-distance-velocity` a3: queue U1; `collapse-minimum-step`, which has no SPEC yet, is to cite it); (5) the spatial" |
| 2 | `units-distance-velocity` 56 | "(iii) item 2, after the controller places its holder (here, `granularity-the-grain` or `collapse-minimum-step`); it may stop," | "(iii) item 2, **held here** (queue U1: `granularity-the-grain` is an index id with no entry in the plan, `plan\DOCUMENTS.json` and `plan\BUILD_ORDER.md`, so this document holds the least length per least time step on each internal space, and the grain document cites it when it is specified; `collapse-velocity` cites it); it may stop," |
| 3 | `units-distance-velocity` 92 | "derivation task (a3), whose holder the controller places. Searched: `fastest possible\|between" | "derivation task (a3), held here (queue U1). Searched: `fastest possible\|between" |

### Item U2

P4 (the speed dial) held in `collapse-velocity`; `units-distance-velocity` already cited it ("`collapse-velocity`'s P4, cited, one picture for both documents"), so only the holder's line changed.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-velocity` 26 | "without bound toward 1. P5: A's time" | "without bound toward 1 (held here, one picture for both documents; `units-distance-velocity` cites it: queue U2). P5: A's time" |

### Item B1

One verdict for `electric_thirds` and `separated_electric`, from the proof gate's tests (section 2, the table), written in `unify-strong`, `attr-standing-waves`, `bsm-pattern` and `geometry-where-when-what` (which also called `separated_electric` GENERAL).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-standing-waves` 99 | "go to `space-charge`, `quark-*` \| built; CONFINE-1" | "go to `space-charge`, `quark-*`. **One verdict for `electric_thirds` and `separated_electric`** (the proof gate's G1 to G10 run on the two declarations, SERIES-ALIGN-3 item B1; the same words in `unify-strong`, which had called them GENERAL): `electric_thirds` is an INSTANCE, of the GENERAL `wholeTurn_iff` at s = 1, Q = n/3 and Q = (2u − d)/3, with the GENERAL `net_count_integrality` (its proof, `Confinement.lean` lines 59 to 68, is that call chain: G2); general in n, u, d, it fixes the observed share 1/3 (SA-8; G3's number test). `separated_electric` is SPECIFIC by the number test (Fin 7, the thirds, s = 1), its general statement an obligation: D-SPACE over every finite set of spaces (C3 here, its first equivalence, every s > 0; `unify-strong` S-2 at s = 1); an INSTANCE of it once that stands. Both results stand at their full statements (every u, d, x); only the class is named. \| built; CONFINE-1" |
| 2 | `bsm-pattern` 66 | "\| Two verdicts on file \| `electric_thirds`, `separated_electric` \| GENERAL at `unify-strong`; SPECIFIC (the thirds; s = 1) at `attr-standing-waves`, instances once C3 stands \| R1; cited both, chosen neither \|" | "\| One verdict (queue B1; the proof gate's tests run in SERIES-ALIGN-3 item B1) \| `electric_thirds`, `separated_electric` \| `electric_thirds`: INSTANCE (of the GENERAL `wholeTurn_iff` at s = 1, Q = n/3 and Q = (2u − d)/3, with the GENERAL `net_count_integrality`: its proof is that call chain); `separated_electric`: SPECIFIC by the number test (Fin 7, the thirds, s = 1), its general statement `attr-standing-waves` C3's first equivalence (D-SPACE over every finite set of spaces; `unify-strong` S-2 at s = 1) an obligation, an INSTANCE of it once C3 stands; the same words in `unify-strong` and `attr-standing-waves` \| 3.4; R1 \|" |
| 3 | `bsm-pattern` 67 | "to write \| c1, c2 \| GENERAL \|" | "to write \| c1 (c2 at its holder, `quark-attributes` c8) \| GENERAL \|" |
| 4 | `bsm-pattern` 145 | "- **R1. Two specifications give `electric_thirds` and `separated_electric` different verdicts.** `unify-strong` calls both GENERAL; `attr-standing-waves` calls them SPECIFIC by the number test (the thirds; s = 1), instances once its C3 stands. This document cites both and rests 3.4 on C3 and `triality`, with `electric_thirds` as the instance at the thirds; nothing here depends on which verdict stands." | "- **R1. `electric_thirds` and `separated_electric` now have one verdict** (queue B1, applied by SERIES-ALIGN-3 after the proof gate's tests G1 to G10 on both declarations; the same words in `unify-strong` and `attr-standing-waves`, which had called them GENERAL and SPECIFIC). `electric_thirds`: INSTANCE, of the GENERAL `wholeTurn_iff` (every s ≠ 0, every Q) at s = 1 with Q = n/3 and Q = (2u − d)/3, and of the GENERAL `net_count_integrality` (its proof, `Confinement.lean` lines 59 to 68, is that call chain: G2); general in the counts, it fixes the share 1/3, the observed thirds (SA-8; G3's number test). `separated_electric`: SPECIFIC by the number test (Fin 7, the seven spaces; the thirds; s = 1), its general statement `attr-standing-waves` C3's first equivalence (D-SPACE over every finite set of spaces, every s > 0; `unify-strong` S-2 at s = 1) an obligation; an INSTANCE of C3 once C3 stands. Both results stand at their full statements; only the class is named. This document rests 3.4 on C3 and `triality`, with `electric_thirds` as the instance at the thirds." |
| 5 | `geometry-where-when-what` 57 | "its own test (`separated_electric`, GENERAL)." | "its own test (`separated_electric`: SPECIFIC by the number test, Fin 7, the thirds, s = 1, and an INSTANCE of D-SPACE over every finite set of spaces, `attr-standing-waves` C3's first equivalence, once that stands; the one verdict of SERIES-ALIGN-3 item B1, as `unify-strong` and `attr-standing-waves` state it; the result itself, for every u, d, x, is unchanged)." |
| 6 | `unify-strong` 126 | "against the gate.** GENERAL: `electric_thirds`, `separated_electric`, `neutral_partner`, `separated_support`, `seven_returns`" | "against the gate.** **One verdict for `electric_thirds` and `separated_electric`** (the proof gate's G1 to G10 run on the two declarations, SERIES-ALIGN-3 item B1; the same words in `attr-standing-waves`, which had called them SPECIFIC where this document called them GENERAL): `electric_thirds` is an INSTANCE, of the GENERAL `wholeTurn_iff` at s = 1, Q = n/3 and Q = (2u − d)/3, with the GENERAL `net_count_integrality` (its proof, `Confinement.lean` lines 59 to 68, is that call chain: G2); general in n, u, d, it fixes the observed share 1/3 (SA-8; G3's number test). `separated_electric` is SPECIFIC by the number test (Fin 7, the thirds, s = 1), its general statement an obligation: D-SPACE over every finite set of spaces (`attr-standing-waves` C3, its first equivalence, every s > 0; S-2 here at s = 1); an INSTANCE of it once that stands. Both results stand at their full statements (every u, d, x); only the class is named. GENERAL: `neutral_partner`, `separated_support`, `seven_returns`" |

### Item B2

`Roster.classified_residual` (the library) holds; `geometry-baryon-constraints` 3.2 and `quark-up` 3.8 already cited it (SERIES-ALIGN-2 item 10); `quark-attributes` c5 and 3.8 and `bsm-pattern` R2 now do.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-pattern` 146 | "**R2. One constraint, three holders.** `classified_residual` (the hadron identity on 41 names) is held at `geometry-baryon-constraints` 3.2, at `quark-attributes` c5 and in `quark-up` 3.8 (with `roster_residual`). This document cites the holder the series fixes." | "**R2. One constraint, one holder** (queue B2, applied): `classified_residual` (the hadron identity on 41 names) is held by the library's `Roster.classified_residual`; `geometry-baryon-constraints` 3.2, `quark-attributes` c5 and `quark-up` 3.8 (with `roster_residual`) cite it, as this document does." |
| 2 | `quark-attributes` 41 | "\| `Confinement.flavour_candidate`; Roster `classified_residual`, `roster_distinct` \| 41" | "\| `Confinement.flavour_candidate`; Roster `classified_residual` (the library's, its one holder; cited: queue B2), `roster_distinct` \| 41" |
| 3 | `quark-attributes` 89 | "CONSTRAINT LABELS. In: `classified_residual`, `roster_distinct` (AS-P11, UNTRACED" | "CONSTRAINT LABELS. In: `classified_residual` (the library's `Roster.classified_residual`, the one holder of the residual's check: cited here, its docstring labelled; queue B2), `roster_distinct` (AS-P11, UNTRACED" |

### Item B3

c2 `whole_charge_range` moved whole from `bsm-pattern` (card c2) to `quark-attributes` (new card c8, every input, output, step, test and freeze as written); `bsm-pattern` keeps c2 listed as a citation (list (c) count kept), `bsm-new-particles` cites the holder.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-new-particles` 13 | "listed particle has (`bsm-pattern` c2), and the supports" | "listed particle has (c2, `quark-attributes` c8, its holder: queue B3), and the supports" |
| 2 | `bsm-new-particles` 19 | "reach it is `bsm-pattern`'s c2. A measured charge" | "reach it is c2, `quark-attributes`' card c8 (its holder: queue B3). A measured charge" |
| 3 | `bsm-new-particles` 42 | "that reach it: `bsm-pattern` c2; the parts are" | "that reach it: c2 (`quark-attributes` c8, its holder: queue B3); the parts are" |
| 4 | `bsm-new-particles` 42 | "IMPORT) \| `sectorsLeft_proof`; `whole_charge_range`, `sum_fixes_no_part` (to write," | "IMPORT) \| `sectorsLeft_proof`; `whole_charge_range` (to write, `quark-attributes` c8: queue B3), `sum_fixes_no_part` (to write," |
| 5 | `bsm-new-particles` 75 | "c1 `sum_fixes_no_part`, c2 `whole_charge_range`, 3.7's classes; received: P_σ on Π with its bases. The split is the project manager's confirmed one. On its line "c2 at p + q ≥ 4": R5." | "c1 `sum_fixes_no_part`, c2 `whole_charge_range` (held by `quark-attributes`, its c8: queue B3), 3.7's classes; received: P_σ on Π with its bases. The split is the project manager's confirmed one. On its former line "c2 at p + q ≥ 4": R5 (now p + q ≥ 5 in both)." |
| 6 | `bsm-pattern` 35 | "below. *Proves here:* c1, c2. *Exports:* the verdict" | "below. *Proves here:* c1 (c2 `whole_charge_range` is held by `quark-attributes`, its card c8, earlier in the build order: queue B3; cited here). *Exports:* the verdict" |
| 7 | `bsm-pattern` 35 | "`quark-attributes`, `space-charge`); c2 (to `quark-attributes`, `bsm-new-particles`)." | "`quark-attributes`, `space-charge`); c2 is exported by its holder (to this document and `bsm-new-particles`)." |
| 8 | `bsm-pattern` 42 | "+ d; (iii) **c2**: the charges of" | "+ d; (iii) **c2** (`quark-attributes` c8, its holder; cited): the charges of" |
| 9 | `bsm-pattern` 42 | "every collection); `net_count_integrality`; `electric_thirds`, `separated_electric` (R1); `charge_at_position` (any N forward parts) \| `signed_images` (three forward, three reversed, one and one: INSTANCE of c2, `quark-attributes`' I); the 1,181 populated" | "every collection); `net_count_integrality`; `electric_thirds` (INSTANCE of `wholeTurn_iff` with `net_count_integrality`), `separated_electric` (SPECIFIC: Fin 7, the thirds, s = 1; INSTANCE of `attr-standing-waves` C3's first equivalence once C3 stands; `unify-strong` S-2 states it at s = 1): the one verdict, R1; `charge_at_position` (any N forward parts) \| `signed_images` (three forward, three reversed, one and one: INSTANCE of c2, `quark-attributes`' I, and of its card c8 there); the 1,181 populated" |
| 10 | `bsm-pattern` 53 | "**Card c2.** *Name:* `Patterns.Finite.Totals.whole_charge_range` (same file). *Inputs:* u d" | "**Card c2: held by `quark-attributes`** (its card c8, moved there whole, every input, output, step, test and freeze as written here: queue B3, SERIES-ALIGN-3; composition is that document's, and it is earlier in the build order); cited here for 2.4 and n4, and by `bsm-new-particles`. Its statement, for the reader: *Name:* `Patterns.Finite.Totals.whole_charge_range` (same file as c1). *Inputs:* u d" |
| 11 | `bsm-pattern` 53 | "number of parts; holder to place (R3)." | "number of parts; its holder placed (R3, applied: `quark-attributes` c8)." |
| 12 | `bsm-pattern` 55 | "**G8:** N = 2 (c1, c2), S = 0," | "**G8:** N = 1 (c1; c2 is counted at its holder, `quark-attributes` c8), S = 0," |
| 13 | `bsm-pattern` 80 | "composition (its 3.4, 3.5) and `signed_images`; c2 generalizes the latter (R3). **`quark-up`** holds `triality`" | "composition (its 3.4, 3.5), `signed_images` and c2, its card c8, which generalizes `signed_images` (R3, applied: queue B3). **`quark-up`** holds `triality`" |
| 14 | `bsm-pattern` 86 | "for c1 and c2. a5 each of" | "for c1 and c2 (c2's with its holder, `quark-attributes` c8). a5 each of" |
| 15 | `bsm-pattern` 96 | "frozen now, Codex." | "frozen now, Codex. c2 is held by `quark-attributes` (its card c8: queue B3), listed here as a citation and written there." |
| 16 | `bsm-pattern` 137 | "c1, c2 (cards above); a1 and a5" | "c1 (card above); c2 from its holder, `quark-attributes` c8; a1 and a5" |
| 17 | `bsm-pattern` 147 | "- **R3. c2 has no holder yet.** "No general statement for a whole of any number of parts" (`pattern-charge` n3); composition is `quark-attributes`'. c2 is written here because 2.4 needs it at every number of parts; it moves if the series places it there." | "- **R3. c2's holder is placed** (queue B3, applied): `quark-attributes` holds it as its card c8 (composition is that document's, and it is earlier in the build order); this document cites it for 2.4 and n4. Before: "No general statement for a whole of any number of parts" (`pattern-charge` n3)." |
| 18 | `quark-attributes` 30 | "two general statements; nothing else (A11" | "two general statements; c8 `whole_charge_range`, held here for the series (queue B3); nothing else (A11" |
| 19 | `quark-attributes` 30 | "4 and 5; the display of the table. G8: N = 2 (c4), and 1 more" | "4 and 5; c8 to `bsm-pattern` and `bsm-new-particles`; the display of the table. G8: N = 3 (c4's two; c8, moved here from `bsm-pattern`, where it was counted), and 1 more" |
| 20 | `quark-attributes` 69 | "`three_share_contents` (of `charge_at_position`); `signed_images`; `delta_shares` (of `shares_every_sector`" | "`three_share_contents` (of `charge_at_position`); `signed_images` (of c8); `delta_shares` (of `shares_every_sector`" |
| 21 | `quark-attributes` 92 | "Cited, not cards here: the down's c2; the up's c8 (the join) and c9 (the thirds from the joint closing); `attr-standing-waves` C3, C5; `attr-antiparticle` C3. **Total: 7.**" | "- c8 `whole_charge_range` (general; **held here for the series**, moved whole from `bsm-pattern` card c2 by SERIES-ALIGN-3, queue B3: composition is this document's, and it comes earlier in the build order; `bsm-pattern` 2.4, n4 and `bsm-new-particles` cite it). *Name:* `Patterns.Finite.Totals.whole_charge_range` (the file of `bsm-pattern` c1). *Inputs:* u d : ℚ with u − d = 1 (H-ADD's step, a hypothesis); p q : ℕ (forward and reversed parts). *Output:* the set {Σ_{i<p} x_i − Σ_{j<q} y_j : x, y with values in {u, d}} equals {p·d − q·u + m : m ∈ ℕ, m ≤ p + q}. *Pseudo code:* (1) the forward total takes exactly p·u − k, k ≤ p (`Patterns.Finite.Algebra.delta_share_identity`, the step of `charge_at_position`, which is not called while its file imports a case file: c1 here); (2) the reversed total, the same with the sign reversed; (3) the sum of two integer intervals of step one is the interval from the sum of the least to the sum of the greatest (a Finset lemma or induction); a gap if Mathlib has none. *Test case:* possible; it worked when u = 2/3, d = −1/3 at (p, q) = (3, 0), (0, 3), (1, 1) give `signed_images`' three sets. *Freeze now:* yes. *Writer:* Codex (pure mathematics). Needed (G7) for `bsm-pattern` 2.4 at every number of parts. `signed_images` (class I above) is its instance. ⏎ Cited, not cards here: the down's c2; the up's c8 (the join) and c9 (the thirds from the joint closing); `attr-standing-waves` C3, C5; `attr-antiparticle` C3. **Total: 8.**" |

### Item F2

The electric circulation theorems (`zero_reversal_rate`, `two_mode_*`) are held by `attr-mixing` with c1, c4; `pattern-flavour` routes them there (`space-flavour` already cited them there).
Rows here that also carry: F3, S1, R1.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-mixing` 91 | "conjunct duplicates `oscillator_invariants` (G2) \| built \|" | "conjunct duplicates `oscillator_invariants` (G2); held here with c1 (queue F2: the electric circulation theorems are over K_Q's waves; `space-flavour` H2 and `pattern-flavour` route them here) \| built \|" |
| 2 | `attr-mixing` 92 | "f1; f2; c4 \| built; to" | "f1; f2; c4 (the last two held here with c4: queue F2) \| built; to" |
| 3 | `pattern-flavour` 44 | "alarm 1 \| `space-flavour`'s, cited: `zero_reversal_rate`, `two_mode_circulation_conserved`, `phase_witness_constant`, `reflection_reverses_witness` \| none \|" | "alarm 1 \| cited: `zero_reversal_rate`, `two_mode_circulation_conserved` (`attr-mixing`'s c1, c4: queue F2); `phase_witness_constant`, `reflection_reverses_witness` (`space-flavour`'s, f2) \| none \|" |
| 4 | `pattern-flavour` 69 | "`carried_flavour_clock`, `momentum_hamiltonian`, `flight_*`, `zero_reversal_rate`, `two_mode_*`, `flavour_period_iff`, `shortest_return`), Spectra" | "`carried_flavour_clock`, `momentum_hamiltonian`, `flight_*`, `flavour_period_iff`, `shortest_return`), Spectra" |
| 5 | `pattern-flavour` 69 | "and 1 + d, `two_mode_exchange` the entries 5/2, 3/2: that document's gate); Pilot `Unfixed`/`Fixes`/`Needed.Constants` for" | "and 1 + d: that document's gate); `zero_reversal_rate`, `two_mode_*` (electric modal circulation, over K_Q's waves) → `attr-mixing` c1, c4 (`two_mode_exchange` the entries 5/2, 3/2: c4's instance; queue F2); Pilot `Unfixed`/`Fixes`/`Needed.Constants` for" |
| 6 | `space-flavour` 135 | "general internal space). H2 `zero_reversal_rate`, `two_mode_exchange`," | "general internal space). **Applied** (SERIES-ALIGN-3, queue S1, which supersedes F1): the holder is `object-geometry` c4; c1 here and `space-charge`'s 3.2, 3.6 are its instances; its circle form is `object-geometry` c6 (queue R1). H2 applied (queue F2): `attr-mixing` c1, c4 hold them; `pattern-flavour` routes them there. H3 applied (queue F3): held here at 3.11 (iii) with c4; `attr-mixing` 3.2 cites it. H2 `zero_reversal_rate`, `two_mode_exchange`," |

### Item F3

The carried clock is held by `space-flavour` 3.11 (iii) with c4; `attr-mixing` 3.2 cites it. Found while aligning: the holder's statement lacked the condition E_F ≠ 0 that `attr-mixing` 3.2 had and that the Lean carries (`carried_flavour_clock`, hypothesis `hocc`); without it the ⟹ direction is false (at E_F = 0 every g gives H_F = γE_F). The condition is restored at the holder: a correction to the carrier's own statement, not a weakening.
Rows here that also carry: S1.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-mixing` 37 | "\| 3.2 \| For every clock ratio g(V) > 0 differentiable on \|V\| < C: p_F = −g′E_F, H_F = (g − Vg′)E_F; with E_F ≠ 0 and p_F(0) = 0, H_F = γE_F at every \|V\| < C ⟺ g = √(1 − V²/C²); on that branch ΔΦ_d = dω_F ℓE_*/(VH) = dω_F ℓE_*/(C²p) exactly, and the own time of a flight at C is zero, so a reading that changes in flight needs E_* > 0 (substitution, G2). Constraint:" | "\| 3.2 \| The carried flavour clock: for every clock ratio g(V) > 0 differentiable on \|V\| < C, the momentum and energy of the carried flavour wave, the branch g = √(1 − V²/C²) (with E_F ≠ 0 and p_F(0) = 0), and the flight phase ΔΦ_d on it: **held by `space-flavour`** (3.11 (iii), which now carries the condition E_F ≠ 0 stated here, and its card c4 for the action on the moving clock; queue F3), cited here, not restated (substitution, G2). Constraint:" |
| 2 | `space-flavour` 50 | "E_n read as fE_n; (ii) τ_F at one place: to write (a3); (iii) carried, ∀g > 0 differentiable on \|V\| < C: p_F = −g′E_F, H_F = (g − Vg′)E_F; H_F = γE_F" | "E_n read as fE_n (the K_F instance of `object-geometry` c1 (ii), `modal_totals_kept`, which holds `clock_change_canonical` for every space: queue S1; cited); (ii) τ_F at one place: to write (a3); (iii) carried (held here for the series: queue F3; `attr-mixing` 3.2 cites it), ∀g > 0 differentiable on \|V\| < C: p_F = −g′E_F, H_F = (g − Vg′)E_F; with E_F ≠ 0 on \|V\| < C (the hypothesis `hocc` of `carried_flavour_clock`; without it the ⟹ direction fails, since at E_F = 0 every g gives H_F = γE_F; stated so in `attr-mixing` 3.2: a condition of the carrier restored, not a weakening), H_F = γE_F" |

### Item F4

`space-charge` c5 becomes a citation of `Pilot.P.Lemmas.coord_fixed_of_combination` and `row_needed` (GENERAL on file); kept listed.
Rows here that also carry: N1, S1.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-charge` 60 | "- **c5 `fixed_of_rowspan`, `needed_of_dual`** (2.11). In: rows r_a, weights with Σw_a r_a = e_i (or a dual vector). Out: agreement on those rows fixes θ_i (or the observation cannot be dropped). Test: A.116 as an instance. Passes G7 only under THEORY_COMMON §4's instance requirement (A.116–A.123 now do this step inline). Freeze: yes." | "- **c5 `fixed_of_rowspan`, `needed_of_dual`** (2.11): **a citation, not a card of its own** (queue F4; `space-flavour` H4): the statements are `Pilot.P.Lemmas.coord_fixed_of_combination` and `Pilot.P.Lemmas.row_needed`, GENERAL on file (G2); this document calls them. Their content, for the reader: rows r_a, weights with Σw_a r_a = e_i (or a dual vector); agreement on those rows fixes θ_i (or the observation cannot be dropped). Test: A.116 as an instance. Needed (G7) under THEORY_COMMON §4's instance requirement (A.116–A.123 now do this step inline). Freeze: nothing to freeze (on file). ⏎ - **c6 `modal_spectrum_realizable`** (on this document's modal coordinates; it serves `bsm-new-particles` 2.5 and 3.5; **held here for the series**, moved whole from `bsm-new-particles` card c1 by SERIES-ALIGN-3, queue N1: it is the electric space's spectrum of signed modal readings, and this document comes earlier; `bsm-new-particles` 3.5 and `quark-up` 3.3 cite it). *Name:* `Patterns.Finite.Modal.modal_spectrum_realizable` (new file, ROOT-L; imports `Patterns.Analysis.Electric`, `Patterns.Finite.Algebra` and Mathlib only). *Inputs:* ι with `[DecidableEq ι]`; S : Finset ι, S.Nonempty; μ : ℝ, 0 < μ; ω : ι → ℝ, ∀ n, 0 < ω n; J : ι → ℝ; E : ℝ. *Output:* (i) (∃ X V : ι → ℝ × ℝ, (∀ n ∈ S, `modeJ` μ (X n) (V n) = J n) ∧ Σ_{n∈S} `modeEnergy` μ (ω n) (X n) (V n) = E) ↔ Σ_{n∈S} ω n · \|J n\| ≤ E; (ii) with `[Fintype ι] [Nonempty ι]`: ∀ F : Finset (ι → ℤ), ∃ r ∉ F, Even (Σ_i r i). *Pseudo code:* (i →) `mode_bound` at each n, then `Finset.sum_le_sum`; (i ←) fix n₀ ∈ S, δ := E − Σ ω\|J\| ≥ 0; at n ≠ n₀ take \|J n\| as the action, at n₀ take \|J n₀\| + δ/ω n₀; each by `single_mode_realizable`, carried to `modeJ`, `modeEnergy` through X = (A, 0), V = (0, ωB) (an identity: μ·det = μωAB, energy μω²(A² + B²)/2); add by `Finset.sum_erase_add`; (ii) r := 2k at one index and 0 elsewhere, k above every value in F. *Test case:* possible; it worked when E = Σ ω\|J\| gives circular modes (`mode_bound_eq_iff`), and ω n = nω₁, J n = J_* r n give III-search's floor E_* Σ n\|r_n\| with `partner_floors`' 11 and 3 by substitution. *Freeze now:* yes. *Writer:* Codex (pure mathematics on modal coordinates; not general relativity; nothing against textbook physics). Needed (G7) for 2.5's "at every energy" at every signature; G2: the catalog finds the two halves per mode and the "≥" summed, no joint statement (`single_mode_realizable` is used by no declaration)." |
| 2 | `space-charge` 71 | "the row step (c5) \| 4.11 \|" | "the row step (c5, a citation of `coord_fixed_of_combination`, `row_needed`: queue F4) \| 4.11 \|" |
| 3 | `space-charge` 77 | "G8: N = 5 cards, 7 theorems (c1 to c5; c5 conditional), S = 0," | "G8: N = 4 cards, 5 theorems (c2, c3, c4; c6 held here for the series, queue N1); c1 is the K_Q instance of `object-geometry` c1 (counted there, queue S1); c5 a citation of `Pilot.P.Lemmas` (queue F4); S = 0," |
| 4 | `space-charge` 85 | "write, in order (5):** c4, c3, c1, c2, c5; all freezable now;" | "write, in order (6):** c4, c3, c1 (calls of `object-geometry` c1: queue S1), c2, c5 (a citation of `Pilot.P.Lemmas`: queue F4), c6 (moved here from `bsm-new-particles`: queue N1); all freezable now;" |

### Item F5

`quark-charm`'s reading Re(z₁²z̄₂) renamed W_F (DEF FL3's signed blend witness) at all 13 places; "K_F" is the flavour space's name in the approved compact line. The note at its definition quotes the old name once.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `quark-charm` 9 | "data; C = 2K_F would read the" | "data; C = 2W_F would read the" |
| 2 | `quark-charm` 18 | "mode have opposite K_F = Re(z₁²z̄₂); K_F does not change" | "mode have opposite W_F = Re(z₁²z̄₂); W_F does not change" |
| 3 | `quark-charm` 24 | "(modes 1, 2; K_F = ±1/2) at" | "(modes 1, 2; W_F = ±1/2) at" |
| 4 | `quark-charm` 24 | "of (charge, energy, K_F)." | "of (charge, energy, W_F)." |
| 5 | `quark-charm` 48 | "+ i r_n/ω_{F,n}, K_F = Re(z₁²z̄₂) is constant in" | "+ i r_n/ω_{F,n}, W_F = Re(z₁²z̄₂) (the signed blend witness of DEF FL3, `phase_witness_constant`; renamed from "K_F", which is the flavour space's own name in the approved compact line: queue F5, `space-flavour` H6) is constant in" |
| 6 | `quark-charm` 48 | "the sign of K_F on P₊, at" | "the sign of W_F on P₊, at" |
| 7 | `quark-charm` 50 | "S4: (−2/3, +E), K_F = −1/2, receiver" | "S4: (−2/3, +E), W_F = −1/2, receiver" |
| 8 | `quark-charm` 50 | "(2) to (4) K_F goes to −iK_F (bilinear decoder) or" | "(2) to (4) W_F goes to −iW_F (bilinear decoder) or" |
| 9 | `quark-charm` 66 | "the flavour reading K_F, an instance of" | "the flavour reading W_F, an instance of" |
| 10 | `quark-charm` 66 | "file (C = 2K_F) reads the normalization" | "file (C = 2W_F) reads the normalization" |
| 11 | `quark-charm` 106 | "flavour space adds K_F, unchanged in free" | "flavour space adds W_F, unchanged in free" |

### Item F6

`pattern-flavour`'s line to `space-flavour` now says the SPEC is on file.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-flavour` 122 | "line to `space-flavour` (no SPEC on file; proposed here, to align when it is written)" | "line to `space-flavour` (its SPEC is on file, `docs\space-flavour\SPEC.md`, and keeps this line: queue F6, `space-flavour` H9)" |

### Item A1

The exact edit SERIES-ALIGN-2 §4 item 1 gave, applied in `pattern-overview`'s Moving out.
Rows here that also carry: R1, R2.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-overview` 64 | "3.5 (ii) and (iv)), `gc_orientation_ratios` → `pattern-gravitational-coupling`; PROOF-1 to PROOF-3" | "3.5 (ii) and (iv)) → `pattern-gravitational-coupling`; `gc_orientation_ratios` → `space-gravitational-coupling` (its forward equation, held once there, 3.5, an instance of its c1; `pattern-gravitational-coupling` 3.9 and `attr-standing-waves` cite it); PROOF-1 to PROOF-3" |
| 2 | `space-gravitational-coupling` 143 | "H1 c2 serves" | "**Applied by SERIES-ALIGN-3** (`reviews\SERIES-ALIGN-3.md`): H1 the one holder is `object-geometry` c6 (queue R1), c2 (i) to (v) here its K_G instance, (vi), (vii) held here; H2 `pattern-overview`'s Moving out now routes `gc_orientation_ratios` here (queue A1); H4 `R_closing`'s holder is `object-geometry` row G-i (queue R1, the project manager's decision over this SPEC's proposal of `attr-standing-waves`); H6 the three places carry errata or are listed (queue R2: GEO-X-14 (b) in the Geometry candidate; DEF G-2's GB1 as E21 in `library\SOURCE_FILE_ERRATA.md`; I-gc OPL-0129 is a published page, listed for the author). The findings as written: H1 c2 serves" |

### Item A2

`quark-down`'s `net_turn` cites `quark-attributes`' `net_count_integrality`, the one holder (its c2).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `quark-down` 34 | "is `integral_turn` with `Composition.net_count_integrality`) \| `signed_turns` (up" | "is `integral_turn` with `Composition.net_count_integrality`, which `quark-attributes` holds once for the series, its c2: `net_turn` cites it there, queue A2, SERIES-ALIGN-2 §4 item 2) \| `signed_turns` (up" |

### Item A3

`pattern-charge-coupling` 3.3 takes the pattern check's S6 correction (C1 is not "an instance of `pattern-overview` 3.2"), as `pattern-flavour` and `pattern-gravitational-coupling` 3.1 carry it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-charge-coupling` 40 | "at σ = receiver, an instance of `pattern-overview` 3.2 (cited, not restated); so ¬Certifies r" | "at σ = receiver (cited, not restated), which rests on `pattern-overview` 3.2's `Certifies` and `Alarm` (C1 is not a substitution instance of 3.2's theorems: CHECK-DRAFT-PATTERN-MATH S6, as `pattern-flavour` and `pattern-gravitational-coupling` 3.1 carry it; queue A3); so ¬Certifies r" |

### Item A4

A9 out of `attr-magnetism`'s list (b) and "For the author" (as SERIES-ALIGN-2 3.2, 3.3 did in `attr-standing-waves`; the old Searched and Catalog lines stay, marked as made when A9 was a question), and out of `attr-handedness`' "Already with you".

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-handedness` 138 | "is written, `unify-weak` b1); A9 (the seven spaces, and how to make the decision)." | "is written, `unify-weak` b1). A9 (the seven spaces, and how to make the decision) is decided on file by your own words and is not asked (wave file `specs\SERIES_WAVE_1_MESSAGES.md`, "Added 21:12" and "Added 21:24"; queue A4): this document presents the spaces as axiom A2 has them, and the pairing that Idea C would need is set aside as its d2 says." |
| 2 | `attr-magnetism` 74 | "with the author: B11 and A9, in full under "For the author". B3 is answered" | "with the author: B11, in full under "For the author". A9 is decided on file by the author's own words and is not asked (wave file `specs\SERIES_WAVE_1_MESSAGES.md`, "Added 21:12" and "Added 21:24"; queue A4; under "For the author"). B3 is answered" |
| 3 | `attr-magnetism` 139 | "**A9 (already asked; joined question 18), in full.** You wrote (2" | "**A9, decided on file by your own words, not asked** (wave file `specs\SERIES_WAVE_1_MESSAGES.md`, "Added 21:12" and "Added 21:24"; queue A4, as `attr-standing-waves` did it). You wrote (2" |
| 4 | `attr-magnetism` 139 | "are not truly fundamental". Should each internal-space document, and the attribute documents, present the spaces as axiom A2 has them (one space per attribute) and carry a short section on how the decision would be made (whether the seven are fundamental; whether two spaces sit at a tilt)? Here that section is 2.9 and 3.9." | "are not truly fundamental" (HINT). So this document presents the spaces as axiom A2 has them (one space per attribute) and carries how the decision would be made (whether the seven are fundamental; whether two spaces sit at a tilt): 2.9 and 3.9. The search and catalog lines below were made when A9 was a question; they stay as written." |

### Item A5

Keeping electric charge: A3 item 5, AXIOM, as baryon number (msg_966), its observations its tests, in `collapse-decay` 3.7 and `collapse-fusion` 3.4 and E2 (the charge SPECs already say AXIOM).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `collapse-decay` 45 | "label it; electric charge and the other observed" | "label it; electric charge, A3 item 5, AXIOM, as baryon number (msg_966; as `pattern-charge` L3, `space-charge` 3.3 and `unit-electric-charge` 3.6 label it), its observations its tests: queue A5; the other observed" |
| 2 | `collapse-fusion` 38 | "label it; electric charge and the other observed" | "label it; electric charge, A3 item 5, AXIOM, as baryon number (msg_966; as `pattern-charge` L3, `space-charge` 3.3 and `unit-electric-charge` 3.6 label it), its observations its tests: queue A5; the other observed" |
| 3 | `collapse-fusion` 75 | "A3's, baryon number among them by A3 item 5 (AXIOM, msg_966; its observations are its tests), with the other" | "A3's, baryon number and electric charge among them by A3 item 5 (AXIOM, msg_966; their observations are their tests: queue A5), with the other" |

### Item A6

`factors_on_fibres`: `attr-standing-waves` (row 27) holds; `pattern-colour` (row 65) cites, as do `pattern-overview` 3.5, `geometry-baryon-constraints` 3.5, `quark-attributes` 3.3 and `space-colour`.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-standing-waves` 42 | "call of `factors_on_fibres`, `pattern-colour` 3.7); C7 waits \|" | "call of `factors_on_fibres`, held here for the series: queue A6); C7 waits \|" |
| 2 | `attr-standing-waves` 56 | "proves (GENERAL, ROOT-L; held by `pattern-colour` 3.7; `geometry-baryon-constraints` 3.5 and its For the controller 3). Code: a call" | "proves (GENERAL, ROOT-L; **held here for the series**, queue A6: of the documents that state it, this one comes first in the build order, row 27, before `geometry-baryon-constraints`, row 49, and `pattern-colour`, row 65; `pattern-colour` 3.7, `pattern-overview` 3.5, `geometry-baryon-constraints` 3.5 and its For the controller 3, and `bsm-pattern` 3.5, 3.6 cite it here). Code: a call" |
| 3 | `geometry-baryon-constraints` 42 | "`factors_on_fibres` (GENERAL, proved; `pattern-colour` 3.7 holds it); `attr-standing-waves` C5 is the same statement and is now a call of it (For the controller" | "`factors_on_fibres` (GENERAL, proved; `attr-standing-waves` 3.8 holds it, its C5 a call of it: queue A6, the earlier document in the build order holds; `pattern-colour` 3.7 cites it) (For the controller" |
| 4 | `pattern-colour` 44 | "C-1 \| `factors_on_fibres` \| n, π⁰," | "C-1 \| `factors_on_fibres` (`attr-standing-waves` 3.8, C5, its one holder: queue A6; cited) \| n, π⁰," |
| 5 | `pattern-colour` 60 | "\| `Reading.Admitted`; `Algebra.factors_on_fibres` (held here for the series; `pattern-overview` 3.5 and `geometry-baryon-constraints` 3.5 cite it, `attr-standing-waves` C5 calls it: SERIES-ALIGN-2 item 11) \| GENERAL \|" | "\| `Reading.Admitted`; `Algebra.factors_on_fibres` (cited, not held: its one holder is `attr-standing-waves` 3.8, C5, earlier in the build order, row 27 against this document's row 65: queue A6, SERIES-ALIGN-3; 3.7 here, `pattern-overview` 3.5, `geometry-baryon-constraints` 3.5 and `bsm-pattern` cite it there) \| GENERAL \|" |
| 6 | `pattern-overview` 41 | "`Receivers.zero_mixed_derivative` (GENERAL); `Algebra.factors_on_fibres` (`pattern-colour` 3.7, cite) \| charge" | "`Receivers.zero_mixed_derivative` (GENERAL); `Algebra.factors_on_fibres` (`attr-standing-waves` 3.8, C5, its one holder by the build order: queue A6; cite) \| charge" |
| 7 | `quark-attributes` 36 | "call of `factors_on_fibres`, `pattern-colour` 3.7) \| none on" | "call of `factors_on_fibres`, held there: queue A6) \| none on" |
| 8 | `space-colour` 77 | "the common-neutral assignment, `factors_on_fibres`, the comparison-side arithmetic (`pattern-colour`); `local_on_complete`, `ClosingP1.verdict` (`attr-standing-waves`);" | "the common-neutral assignment, the comparison-side arithmetic (`pattern-colour`); `factors_on_fibres` (`attr-standing-waves` 3.8, its one holder: queue A6); `local_on_complete`, `ClosingP1.verdict` (`attr-standing-waves`);" |

### Item C1

The colour Form's derivation: one holder, `space-colour` c6, Claude's; `unify-strong` B-2 (corrected from Codex to Claude) and `build-particle-overview` c2, c3 cite it.
Rows here that also carry: C3, S1.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `build-particle-overview` 54 | "derivation first, to state; c3 the complete-packet comparison on colour, flavour, inertia and the two couplings: a derivation first, to state; where it stops," | "derivation first, to state (on colour, the derivation is held by `space-colour` c6 `select_form_colour`, Claude's: queue C1; cited); c3 the complete-packet comparison on colour, flavour, inertia and the two couplings: a derivation first, to state (on colour, on the Form of `space-colour` c6: queue C1); where it stops," |
| 2 | `space-colour` 62 | "**G8:** N = 4 freezable now (c1, c3, c4, c5), 1 conditional (c2), 1 after its derivation (c6); S = 0;" | "**G8:** N = 3 freezable now (c1, c3, c4; c5 is the colour instance of `object-geometry` c1, counted there: queue S1), 1 conditional (c2), 1 after its derivation (c6, the series' one holder of the colour Form's derivation: queue C1); S = 0;" |
| 3 | `space-colour` 146 | "H1 The colour" | "**Applied by SERIES-ALIGN-3** (`reviews\SERIES-ALIGN-3.md`): H1 held here, c6, Claude's (queue C1); `build-particle-overview` c2, c3 and `unify-strong` B-2 cite it, and `unify-strong`'s assignment to Codex is corrected to Claude; H2 c5's general statement is `object-geometry` c1 (queue S1; C2 superseded); c2 and c4's row lemma stay here; H3 `rank_no_rows` cited at `lib-anchors` (queue C3); H5 is Lean task L2 (listed). The findings as written: H1 The colour" |
| 4 | `unify-strong` 40 | "here:* B-2 (a derivation); B-3 to B-6" | "here:* B-2 (a derivation, held by `space-colour` c6 and cited here: queue C1); B-3 to B-6" |
| 5 | `unify-strong` 94 | "response" come out. **Codex** drafts, with 4a's stop lines: the SU(3) invariants" | "response" come out. **Held by `space-colour` c6 `select_form_colour`** (queue C1): one holder of the colour Form's derivation, cited here, by `build-particle-overview` c2 and c3, and kept listed as this document's card. **Claude's, not Codex's** (corrected, queue C1: its output stands where the textbook has SU(3) colour, so it compares with established physics and replaces part of it; CODEX_CLAUDE_DIVISION's test); Codex computes the candidate checks it calls; 4a's stop lines stay: the SU(3) invariants" |
| 6 | `unify-strong` 112 | "a7 (B) B-2 DERIVE-COLOUR-FORM. a8 (B) The" | "a7 (B) B-2 DERIVE-COLOUR-FORM (Claude; held by `space-colour` c6, cited: queue C1). a8 (B) The" |
| 7 | `unify-strong` 142 | "from (a) a3, a5 to a8 and (c) 1, 2: S-2 and S-3 are pure mathematics; B-2 is a derivation outside general relativity. Stays with Claude:" | "from (a) a3, a5, a6, a8 and (c) 1, 2: S-2 and S-3 are pure mathematics. B-2 (a7) is Claude's, held by `space-colour` c6 (queue C1: it replaces the textbook's colour group), with Codex computing the candidate checks it calls. Stays with Claude:" |

### Item C3

`rank_no_rows`: `lib-anchors` holds (R-5); `space-colour`'s "two holders" becomes a citation of the one holder.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `space-colour` 75 | "c4; `rank_no_rows` GENERAL, two holders (cited, not held) \|" | "c4; `rank_no_rows` GENERAL, its one holder `lib-anchors` (R-5; SERIES-ALIGN-2 item 6 (iv); queue C3, K4; cited, not held) \|" |

### Item N1

c1 `modal_spectrum_realizable` moved whole from `bsm-new-particles` (card c1) to `space-charge` (new card c6); `bsm-new-particles` keeps c1 listed as a citation; `quark-up` 3.3 cites the holder.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-new-particles` 35 | "below. *Proves here:* c1. *Exports:* the candidate classes with their deciding observations (to `particle-*`, `cosmology-list`); c1 (to `space-charge`, `quark-*`); the empty" | "below. *Proves here:* none of its own (c1 is held by `space-charge`, its card c6: queue N1; cited). *Exports:* the candidate classes with their deciding observations (to `particle-*`, `cosmology-list`); c1 from its holder, `space-charge` c6 (to `quark-*`); the empty" |
| 2 | `bsm-new-particles` 50 | "**Card c1.** *Name:* `Patterns.Finite.Modal.modal_spectrum_realizable` (new file, ROOT-L; imports `Patterns.Analysis.Electric`, `Patterns.Finite.Algebra` and Mathlib only). *Inputs:* ι with `[DecidableEq ι]`; S : Finset ι, S.Nonempty; μ : ℝ, 0 < μ; ω : ι → ℝ, ∀ n, 0 < ω n; J : ι → ℝ; E : ℝ. *Output:* (i) (∃ X V : ι → ℝ × ℝ, (∀ n ∈ S, `modeJ` μ (X n) (V n) = J n) ∧ Σ_{n∈S} `modeEnergy` μ (ω n) (X n) (V n) = E) ↔ Σ_{n∈S} ω n · \|J n\| ≤ E; (ii) with `[Fintype ι] [Nonempty ι]`: ∀ F : Finset (ι → ℤ), ∃ r ∉ F, Even (Σ_i r i). *Pseudo code:* (i →) `mode_bound` at each n, then `Finset.sum_le_sum`; (i ←) fix n₀ ∈ S, δ := E − Σ ω\|J\| ≥ 0; at n ≠ n₀ take \|J n\| as the action, at n₀ take \|J n₀\| + δ/ω n₀; each by `single_mode_realizable`, carried to `modeJ`, `modeEnergy` through X = (A, 0), V = (0, ωB) (an identity: μ·det = μωAB, energy μω²(A² + B²)/2); add by `Finset.sum_erase_add`; (ii) r := 2k at one index and 0 elsewhere, k above every value in F. *Test case:* possible; it worked when E = Σ ω\|J\| gives circular modes (`mode_bound_eq_iff`), and ω n = nω₁, J n = J_* r n give III-search's floor E_* Σ n\|r_n\| with `partner_floors`' 11 and 3 by substitution. *Freeze now:* yes. *Writer:* Codex (pure mathematics on modal coordinates; not general relativity; nothing against textbook physics). Needed (G7) for 2.5's "at every energy" at every signature; G2: the catalog finds the two halves per mode and the "≥" summed, no joint statement (`single_mode_realizable` is used by no declaration)." | "**Card c1: held by `space-charge`** (its card c6 `modal_spectrum_realizable`, moved there whole, every input, output, step, test and freeze as written here: queue N1, SERIES-ALIGN-3; it is the electric space's spectrum of signed modal readings); cited here for 2.5 and 3.5. Its statement, for the reader: (i) on a finite nonempty set of electric modes, signed readings J_n and an energy E are realized together exactly when Σ_n ω_n\|J_n\| ≤ E; (ii) no finite set of integer signatures exhausts those with an even sum. *Writer:* Codex, at its holder." |
| 3 | `bsm-new-particles` 52 | "**G8:** N = 1 (c1), S = 0," | "**G8:** N = 0 (c1 is counted at its holder, `space-charge` c6: queue N1), S = 0," |
| 4 | `bsm-new-particles` 91 | "c1, frozen now, Codex." | "c1, frozen now, Codex; held by `space-charge` as its card c6 (queue N1), listed here as a citation and written there." |
| 5 | `bsm-new-particles` 145 | "- **R4. c1 has no holder yet.** The electric floor is held at `quark-up` 3.3 and the Form at `space-charge`; c1 is written here because 2.5 needs it at every signature and every energy; it moves if the series places it there." | "- **R4. c1's holder is placed** (queue N1, applied): `space-charge` holds it as its card c6 (the electric space's spectrum of signed modal readings; that document is earlier), and `quark-up` 3.3 and this document cite it. Before: "c1 has no holder yet"; the electric floor stays at `quark-up` 3.3." |
| 6 | `quark-up` 33 | "−1/3 \| `least_energy_whole_closed`; `QuarkReading.reading_charges_consistent`, `Composition.real_delta_inverse` \|" | "−1/3 \| `least_energy_whole_closed`; `space-charge` c6 `modal_spectrum_realizable` (its holder: the realizable side of the floor at every signature and energy; queue N1; cited); `QuarkReading.reading_charges_consistent`, `Composition.real_delta_inverse` \|" |

### Item N2

`bsm-pattern`'s threshold recomputed from c2's own formula (section 2, the computation): p + q ≥ 5, not ≥ 4, at its meeting point and n4; `bsm-new-particles` R5 records the alignment.
Rows here that also carry: B3.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `bsm-new-particles` 146 | "- **R5. A line to align with `bsm-pattern`.** Its meeting point reads "c2 at p + q ≥ 4 gives the composition side of their electric sectors \|m\| ≥ 3". By c2's own formula, p·u − q·d" | "- **R5. Aligned with `bsm-pattern`** (queue N2, applied by SERIES-ALIGN-3, the computation shown there): its meeting point and n4 now read p + q ≥ 5. By c2's own formula (`quark-attributes` c8, its holder: queue B3), p·u − q·d" |
| 2 | `bsm-new-particles` 146 | "signed baryon number; to be read off c2 once it stands, then stated alike in both documents." | "signed baryon number; the earlier line read "c2 at p + q ≥ 4"." |
| 3 | `bsm-pattern` 79 | "+ q ≥ 4 gives the composition side of their electric sectors \|m\| ≥ 3. The lower bound" | "+ q ≥ 5 gives the composition side of their electric sectors \|m\| ≥ 3 (recomputed from c2's own formula, queue N2; `bsm-new-particles` R5): the set is {p·d − q·u + m : 0 ≤ m ≤ p + q}, from −(p + 2q)/3 to (2p + q)/3 at u = 2/3, d = −1/3; a whole charge occurs exactly when 3 ∣ p − q (whole signed baryon number); \|Q\| = 3 needs 2p + q ≥ 9 or p + 2q ≥ 9 with 3 ∣ p − q, first at (p, q) = (4, 1) (Q from −2 to 3) and (1, 4) (Q from −3 to 2), p + q = 5; at p + q = 4 the only whole case, (2, 2), reaches ±2 and no further. (The earlier "p + q ≥ 4" was one too low.) The lower bound" |
| 4 | `bsm-pattern` 91 | "read off c2 at p + q ≥ 4 once c2 stands. Catalog: searched "listed" | "read off c2 (`quark-attributes` c8) once it stands. By c2's own formula (recomputed, queue N2; the computation at the meeting point above), every whole of at most four parts carries \|Q\| ≤ 2, and \|Q\| = 3 at a whole signed baryon number first needs p + q = 5, at (p, q) = (4, 1) or (1, 4); so the question is read at p + q ≥ 5. Catalog: searched "listed" |

### Item K1

κ_Q = 2πe/h exact; Millikan 1916 its test; AN-7 "fixes" → "tests" as erratum E18 (section 3). `lib-anchors` records it as applied.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 155 | "becomes "tests" (E18). If 2a is" | "becomes "tests" (E18). Applied by SERIES-ALIGN-3 (queue K1, the project manager's decision, told to the author, who may overrule it): E18 is written in `library\SOURCE_FILE_ERRATA.md` and marked [E18] at AN-7 in candidate 2; the live anchors file changes only on the author's yes. If 2a is" |

### Item K2

E19 is a data task for Codex (recompute from the sources); the copy in `units-distance-velocity` is flagged as E19, with `lib-anchors` T.4.1's figure beside it, and is replaced when the recomputed value is on file (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 156 | "route's own figure." | "route's own figure. Queue K2: the recomputation at full precision from the sources is a data task for Codex; `units-distance-velocity` now flags its copy as E19 and replaces it when the value is on file; E19's number is reserved in `library\SOURCE_FILE_ERRATA.md`; the live file's erratum goes to the author." |
| 2 | `units-distance-velocity` 66 | "at 60 digits); "Taking it to" | "at 60 digits); **this second figure is the anchors file's, finding E19** (rule 11: built on the nine-digit display 1.04587872, it differs from the route's own from the seventh significant digit; `lib-anchors` T.4.1 gives the route's own figure from the Lean's rationals, 0.8243245775970487338507102018266414001414 %, 40 shown); the value at full precision from the sources is queued for Codex (queue K2) and replaces this copy when it is on file; "Taking it to" |

### Item K3

`quark-up` c5 calls `lib-anchors` c1 (the register); its 3.9 names its own copy the second one; Lean task L4 removes it (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 157 | "asked for both)." | "asked for both). Applied (queue K3): `quark-up` c5 and 3.9 say so; the removal of the second copy is Lean task L4." |
| 2 | `quark-up` 39 | "\| `Constants.Closed.baseline`, `ForAll.full_rank` \| "the exact" | "\| `Constants.Closed.baseline`, `ForAll.full_rank` (a second copy of the register; its one holder is `lib-anchors` c1, which c5 calls: queue K3) \| "the exact" |
| 3 | `quark-up` 73 | "K-Q.6 holds it; rerun `baseline`, `full_rank` on the new edition. To state." | "K-Q.6 holds it; **calls `lib-anchors` c1** (the register regenerated, the one holder of the joint register: queue K3) rather than rerunning this file's own copy (`Targets.Constants`, `Constants.Closed.baseline`, `ForAll.full_rank`), whose removal is Lean task L4 (queue K3). To state." |

### Item K4

Held in `lib-anchors`, the others cite: `units-distance-velocity` a8, `objects-framework` H8 (AN-3), `space-colour` (`rank_no_rows`), `quark-up` c5 (the register).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 160 | "S4 point here." | "S4 point here. Applied (queue K4, C3): `space-colour` cites `rank_no_rows` here; `objects-framework` H8 points AN-3 here; `units-distance-velocity` a8 and `quark-up` c5 point here." |
| 2 | `objects-framework` 103 | "L439; X-k, L627)." | "L439; X-k, L627). AN-3 is held by `lib-anchors` (its For the controlling session 6: queue K4); both GEO rows point there." |
| 3 | `units-distance-velocity` 56 | "a8 To `lib-anchors` (the controller places it): the register of" | "a8 To `lib-anchors` (placed: `lib-anchors` holds them, its For the controlling session 6, queue K4): the register of" |

### Item S1

`object-geometry` holds the general form of every once-for-every-space card, as the coordinator's message of 5 December details it: c1 `modal_totals_kept` (`space-charge` c1, `space-colour` c5, `space-spin` S3, `space-inertia` 3.11, `space-flavour` 3.11 (i), `space-charge-coupling` 3.12, `objects-framework` FE-1), c3 `modal_energy_sum` (`space-spin` S2 (i)), c4 `fixed_end_interval_general` (`space-flavour` c1), 3.6 and c5 (`objects-framework` 3.4 (i), (ii), D1, D2). Each space keeps its instance and cites the card; each card stays listed; G8 counts move to the holder.
Rows here that also carry: I1, I2, Q1, Q3, R1.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `objects-framework` 70 | "object** (GEO-0, PROSE ONLY): no file writes" | "object** (GEO-0, PROSE ONLY; held by `object-geometry`, its card c5 `Geometry` and 2.1: cited, the statement below kept as this document wrote it: the coordinator's message of 5 December): no file writes" |
| 2 | `objects-framework` 71 | "two spaces** (GEO-X-17, MISSING): for a ≠" | "two spaces** (GEO-X-17, MISSING; held by `object-geometry` 3.6: cited, the statement below kept as this document wrote it): for a ≠" |
| 3 | `objects-framework` 92 | "**FE-1 · `phase_evolution_keeps_summable_totals`** (home `object-geometry`; ROOT-L). *Inputs:* a" | "**FE-1 · `phase_evolution_keeps_summable_totals`** (held by `object-geometry`, its card c1 (i) `modal_totals_kept`, which the name cites: queue S1, R1 and the coordinator's message of 5 December; this document's instance is GEO-X-20 on every space, θ_j = −ω_j(u − u*); cited here, not a card of this document; ROOT-L). *Inputs:* a" |
| 4 | `objects-framework` 108 | "open fields (3.4 (i)). D2 how the pairing would be decided (3.4 (ii)). D3 G_a on" | "open fields (3.4 (i); held by `object-geometry` c5: cited). D2 how the pairing would be decided (3.4 (ii); the pairing between two spaces is held by `object-geometry` 3.6, which states the type, its scope and how it is decided; cited: the coordinator's message of 5 December). D3 G_a on" |
| 5 | `objects-framework` 113 | "Waited on: FE-1 (`object-geometry`, frozen now); `wf-born-rule` C1, C2," | "Waited on: FE-1 (`object-geometry` c1 (i), frozen now: queue S1); `wf-born-rule` C1, C2," |
| 6 | `objects-framework` 139 | "statement (pure mathematics; home `object-geometry`)." | "statement (pure mathematics; held by `object-geometry`, its card c1 (i): queue S1)." |
| 7 | `space-charge` 56 | "- **c1 `clockChange_modal`** (2.12). In: 0 < f; 0 < μ, v, L; modal x; CU-E1. Out: 3.12. Code: A.131 on each mode; summability of f·E_n; tsum. Test: f = 1 gives x; one mode gives A.131. Freeze: yes." | "- **c1 `clockChange_modal`** (2.12): **the K_Q instance of `object-geometry` c1 (ii), `modal_totals_kept`**, which holds `clock_change_canonical` for every internal space (queue S1; the coordinator's message of 5 December; cited, not restated, and not counted here). The instance: 0 < f; 0 < μ, v, L; modal x; CU-E1; out: 3.12. Code: a call of `object-geometry` c1 (ii) with q = ω, c = f (and q = J_Q, q = 1, c = 1 for the readings), through A.131 on each mode. Test: f = 1 gives x; one mode gives A.131. Freeze: yes, with that card." |
| 8 | `space-charge` 94 | "· proves here (c1–c5) · exports (GEO.Q.spectrum," | "· proves here (c2–c4, c6; c1 the instance of `object-geometry` c1, c5 a citation: queue S1, F4, N1) · exports (GEO.Q.spectrum," |
| 9 | `space-charge-coupling` 52 | "K_E instance of `clock_change_canonical` (the queue's C2 holder); τ_E is the" | "K_E instance of `clock_change_canonical`, `object-geometry` c1 (ii) (queue S1, which supersedes C2); τ_E is the" |
| 10 | `space-charge-coupling` 142 | "H1 The up" | "**Applied by SERIES-ALIGN-3** (`reviews\SERIES-ALIGN-3.md`): H2 `pattern-charge-coupling` c1 is the instance of e1 (iv), and E.EXTRA.427 is e1 (vii), held here (queue Q1); H3 the circle is `object-geometry` c6's (queue R1, which supersedes Q2's first half), `space-inertia`'s the K_I instance; H4 the clock change is `object-geometry` c1 (ii) (queue S1, Q2); H5 the separation statements and F1's electric factor are `force-electrostatic-overlap`'s, the index row that holds them ("How the electrostatic force flows naturally from the overlap"; its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`), and every SPEC here cites that id (queue Q3); H1, H7 are Lean tasks L2, L1 (listed). The findings as written: H1 The up" |
| 11 | `space-colour` 59 | "- **c5 `clock_change_canonical`** (2.11; GENERAL over every internal space). In: a finite or summable family of modes with canonical amplitudes b_k, rates ω_k ≥ 0, reading coefficients m_k; f > 0. Out: Σ fω_k\|b_k\|² = f Σ ω_k\|b_k\|²; Σ m_k\|b_k\|² and Σ\|b_k\|² unchanged. Code: `Finset.mul_sum` / `tsum_mul_left`. Test: colour: the up's `clock_registration` summed over a band set (b_m = √(Mω_m)a_m); electric: `space-charge` c1. Freeze: yes; its physical reading waits on DT-5. Codex. Home: the controller's to place (it serves every `space-*`; DT-7)." | "- **c5 `clock_change_canonical`** (2.11): **the general statement is held by `object-geometry`**, its card c1 (ii) `modal_totals_kept` (the name `clock_change_canonical` cites that part: q = ω, c = f gives E′ = fE; q = m or q = 1, c = 1 every reading and the action unchanged; for every finite or summable family of modes of every internal space; queue S1, which supersedes C2, and the coordinator's message of 5 December; H2 applied); cited, not restated, not counted here. **This document's instance:** colour's modes, b_m = √(Mω_m)a_m, f > 0: Σ fω_m\|b_m\|² = f Σ ω_m\|b_m\|², Σ m\|b_m\|² and Σ\|b_m\|² unchanged. Test: the up's `clock_registration` summed over a band set, a call of c1 (ii) there. Freeze: with that card; its physical reading waits on DT-5." |
| 12 | `space-flavour` 55 | "`fixed_end_interval_general`** (3.2, 3.3, 3.6). In: V a finite-dimensional real inner-product space; 0 < L, v, α; the action (α/2)∫∫(\|u̇\|² − v²\|u_ξ\|²) dξ/L, u(0) = u(L) = 0. Out: (i) the spectrum (call `dirichlet_spectrum_interval_goal_closed` per component); (ii) every finite superposition of φ_n ⊗ e solves, holds its ends and has E = Σ_nE_n; (iii)" | "`fixed_end_interval_general`** (3.2, 3.3, 3.6): **the general statement is held by `object-geometry`** (its card c4 `fixed_end_interval_general`, G-f: values in any finite-dimensional real inner-product space V, every 0 < L, v, α; with its c3 `modal_energy_sum` for the energy sum, its c1 `modal_totals_kept` for the constancy and `modal_minimum` for the floor; queue S1, which supersedes F1, applied as the coordinator's message of 5 December details it); cited, not restated. **This document's instance (V = ℝ, K_F):** (i) the spectrum (nπ/L_F)², by `dirichlet_spectrum_interval_goal_closed`; (ii) every finite superposition of φ_n solves, holds its ends and has E_F = Σ_nE_n; (iii)" |
| 13 | `space-flavour` 55 | "needs: F.PORT.expand); (iv) every finite-energy datum is the energy-norm limit of its truncations (I-fl G1's odd extension and Fejér kernels), so (ii), (iii) hold on the energy domain; (v) ω₁Σ_nI_n ≤ E with equality only on mode one. Code: (i) call; (ii), (iii) the up file's `free_equation`, `wave_ends`, `wave_energy_modal`, `F_WAVE_modalE`, generalized to V; (iv) GAP for T1 (`full_energy_transform_goal`); (v) `least_energy`. Test: V = ℝ gives K_F's statements (re-point "Instance of"); V = ℝ² gives space-charge's A.5, A.6, A.10, A.12, A.43 (its floor in \|J_Q\| adds \|J_n\| ≤ I_n). Freeze: (i)–(iii), (v) yes; (iv) after T1. Holder: one, placed by the controller (H1)." | "needs: F.PORT.expand); (iv) the energy domain with c4 (iii) there (GAP for T1, `full_energy_transform_goal`); (v) ω₁Σ_nI_n ≤ E with equality only on mode one (`least_energy`, G-d's instance). Code: the up file's `free_equation`, `wave_ends`, `wave_energy_modal`, `F_WAVE_modalE` re-pointed "Instance of" c4 there (queue L2). V = ℝ² is `space-charge`'s instance (A.5, A.6, A.10, A.12, A.43; its floor in \|J_Q\| adds \|J_n\| ≤ I_n). Freeze: with c4 there. Holder: placed (H1, applied)." |
| 14 | `space-flavour` 61 | "**G8:** N = 6 (c1, c2, c4, f1, f2, f3; f1 to f3 counted here, not in `attr-mixing`; c1 shared with K_Q), S = 0," | "**G8:** N = 5 (c2, c4, f1, f2, f3; f1 to f3 counted here, not in `attr-mixing`; c1's general statement is `object-geometry` c4, counted there, and c1 here is its K_F instance: queue S1), S = 0," |
| 15 | `space-flavour` 83 | "after T1; c1 (iv) after its derivation), c3 (to" | "after T1; c1 is the K_F instance of `object-geometry` c4, written as calls of it: queue S1; its (iv) after c4 (iii)'s derivation), c3 (to" |
| 16 | `space-inertia` 49 | "unchanged; E_I → fE_I \| A3.2; τ_I's identification, DT-5 (a1) \| GEO-I-3 \| `Quarks.Up.Flavour.Lemma.clock_registration` (GENERAL per mode, in a case file); the sum: one general holder (H2) \| none \|" | "unchanged; E_I → fE_I: the K_I instance of `object-geometry` c1 (ii), `modal_totals_kept`, which holds `clock_change_canonical` for every space (queue S1; H2 applied) \| A3.2; τ_I's identification, DT-5 (a1) \| GEO-I-3 \| `Quarks.Up.Flavour.Lemma.clock_registration` (GENERAL per mode, in a case file; an instance of c1 (ii) there, to a general file: queue L2); the sum: `object-geometry` c1 (ii), cited \| none \|" |
| 17 | `space-inertia` 137 | "H1 c1 moved" | "**Applied by SERIES-ALIGN-3** (`reviews\SERIES-ALIGN-3.md`): H1 `pattern-inertia`'s card list and G8 changed, it cites c1 here (queue I1); H2 the one holder is `object-geometry`: c1 (ii) for the clock change summed over modes, c3 for the modal energy sum, c6 for the circle modes (queue S1, R1; Q2's first half superseded by R1); `space-gravitational-coupling` and `space-charge-coupling` cite c6 there; H3 C's rows and both registers are `lib-anchors`' (queue I2, K4), `nAH` waits for `particle-higgs`' SPEC (none on file; listed). The findings as written: H1 c1 moved" |
| 18 | `space-spin` 50 | "beyond the highest one); (ii) Q and" | "beyond the highest one): the K_S instance of `object-geometry` c3 `modal_energy_sum` (G-c, the modal energy sum for every Form of the general class; queue S1; cited, called once K_S's modes are shown a member of that class), this document adding K_S's spectrum and relations (4); (ii) Q and" |
| 19 | `space-spin` 51 | "**S3 `clock_reading_modal_general`** (3.8): `space-charge` c1 `clockChange_modal`, stated once over every modal Form. In: an index set; ω_j > 0; actions A_j ≥ 0 with summable ω_jA_j; readings that are functions of the A_j; f > 0. Out: under dτ = f dt, ω′_j = fω_j, E′ = Σω′_jA_j = fE, A′_j = A_j, every such reading unchanged; with `spin_whole`, E′ = n s ω′ for one frequency. Code: reparametrization (math); `HasSum.mul_left`. Test: f = 1; one mode gives G36, G37 and `space-charge`'s A.131. Freeze: yes. One holder (H1); K_Q's c1 and this point are calls. The clock's identification" | "**S3 `clock_reading_modal_general`** (3.8): **the K_S instance of `object-geometry` c1 (ii), `modal_totals_kept`**, which holds `clock_change_canonical` once for every internal space (queue S1, decided by the project manager, and the coordinator's message of 5 December; `space-charge` c1 is the K_Q instance beside it; H1 applied); cited, not restated, not counted here. The instance: under dτ_S = f dt, ω′_j = fω_j, E′ = fE, A′_j = A_j, every reading that is a function of the A_j unchanged; with `spin_whole`, E′ = n s ω′ for one frequency (this document's own step). Code: a call of c1 (ii) there with q = ω, c = f. Test: f = 1; one mode gives G36, G37 and `space-charge`'s A.131. Freeze: yes, with that card. The clock's identification" |
| 20 | `space-spin` 56 | "**G8:** N = 4 (S1, S2, S5; S3 taken once, by its holder, with `space-charge` c1) and S4 only" | "**G8:** N = 3 (S1, S2, S5; S3 is the K_S instance of `object-geometry` c1, counted there: queue S1) and S4 only" |
| 21 | `space-spin` 78 | "order (6):** S3 (freeze now), S1 ((ii) to" | "order (6):** S3 (calls of `object-geometry` c1 (ii): queue S1; freeze with it), S1 ((ii) to" |
| 22 | `space-spin` 131 | "H1 S3 is" | "**Applied by SERIES-ALIGN-3** (the queue's items S1 to S6 and H9, H10; `reviews\SERIES-ALIGN-3.md`): H1 the one holder is `object-geometry` c1 (S1), K_Q's c1 and S3 here its instances; H2 corrected to PROVED in `pattern-spin` 3.4 and title note, `pattern-overview`'s title note, and DEF S-1 by erratum E20 in `library\SOURCE_FILE_ERRATA.md` (S2); H3 the Geometry candidate's row S-b FREE BY RESULT and `lib-anchors`' Layer 3 tally (S3); H4 AN-10 the one holder, S-f a pointer (S4); H6 `lib-anchors` decides (S5); H8 `momentum` says DT-17 (S6); H10 `pattern-spin`'s line updated; H9 is a line of `plan\BUILD_ORDER.md`, not a SPEC (listed in the report). The findings as written: H1 S3 is" |

### Item S2

See section 2 (rule 9): PROVED, with its citation, at each place.


| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-overview` 11 | "it waits on `space-spin`, BLOCKED; `pattern-spin` title note), so the title" | "it waits on `space-spin`'s spectrum, BLOCKED: the round Laplacian; its witness integral `spin_axis_witness_goal` is PROVED, `Pilot.Closed.spin_axis_witness_goal_closed`, no `sorry`, the three standard axioms; `pattern-spin` title note and 3.4; `space-spin` H2), so the title" |
| 2 | `pattern-spin` 11 | "waits on `space-spin`'s spectrum and witness, which the page derives and Lean has BLOCKED (3.4), so the title does not say it." | "waits on `space-spin`'s spectrum, which the page derives and Lean has BLOCKED (the round Laplacian, `round_character_*_goal`; 3.4), so the title does not say it; the witness integral is PROVED (`Pilot.Closed.spin_axis_witness_goal_closed`, 3.4)." |
| 3 | `pattern-spin` 41 | "definitions); (4), the spectrum, multiplicity: BLOCKED (`spin_axis_witness_goal`, `round_character_*_goal`) \| none \|" | "definitions); (4), the witness integral: PROVED (`spin_axis_witness_goal`, closed by `Pilot.Closed.spin_axis_witness_goal_closed`, `Pilot\MA\Closures.lean` line 90: no `sorry`; `propext`, `Classical.choice`, `Quot.sound` only, `reports\pilot\MA\logs\Axioms.log` line 3; `space-spin` H2); the spectrum, multiplicity: BLOCKED (`round_character_*_goal`: the round Laplacian, `space-spin` S1) \| none \|" |

### Item S3

I_S is free by result (`amplitude_symmetry`): `space-spin` 3.9 cites it; `lib-anchors`' Layer 3 tally moves one row; the Geometry candidate's row S-b (section 3).
Rows here that also carry: S5.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 86 | "9, POINTER 27; 15 FIXED rows" | "9, POINTER 27; after the Geometry candidate's errata of 5 December 2026 (row S-b, I_S, FREE BY RESULT by `amplitude_symmetry`: queue S3, `space-spin` H3; row X-j a pointer to AN-4) the same rows read FIXED 118, NOT FIXED 126, FREE BY RESULT 10, POINTER 28 (one row from NOT FIXED to FREE BY RESULT, one from FIXED to POINTER; the program regenerates the tally, For Codex 3; the Granularity file's K-S.9, the same item as S-b, waits on the holder round, `objects-framework` H3); 15 FIXED rows" |
| 2 | `space-spin` 45 | "test of the unit; (A, I_S) ↦ (dA, I_S/d²) leaves Q and E unchanged, so I_S is free by result; a radius a" | "test of the unit (the register's sS row: `lib-anchors` decides it, FIXED by AN-1 in the regenerated register, its T.5 and card c1; `Pilot.Unfixed.Constants.sS` is true only of the register as built: queue S5, H6); (A, I_S) ↦ (dA, I_S/d²) leaves Q and E unchanged, so I_S is free by result (`amplitude_symmetry`, GENERAL; `object-geometry` 3.7 applies it to row S-b, and the Geometry candidate carries it as an erratum: queue S3, H3); a radius a" |

### Item S4

S-f: one holder, AN-10 (`lib-anchors`), the Geometry's S-f a pointer: `pattern-spin` 3.8, `space-spin` 3.9, `lib-anchors` AN-10. The candidate's own row S-f is listed (section 7).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 50 | "the second decimal [C9] \| FIXED \|" | "the second decimal [C9]; the one holder of these values: the Geometry's S-f and `pattern-spin` 3.8 point here (queue S4, `space-spin` H4) \| FIXED \|" |
| 2 | `pattern-spin` 45 | "GEANT: IMPORT) \| AN-10; GEO S-f \| `degree_one_no_square` \|" | "GEANT: IMPORT) \| AN-10 (the one holder; GEO S-f a pointer to it: `space-spin` H4) \| `degree_one_no_square` \|" |
| 3 | `space-spin` 45 | "3.8 and AN-10 \|" | "3.8 and AN-10 (AN-10, `lib-anchors`, its one holder; GEO S-f a pointer to it: queue S4, H4) \|" |

### Item S5

The register's sS row is decided by `lib-anchors` (FIXED by AN-1 in the regenerated register, its c1); `space-spin` cites it.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `lib-anchors` 76 | "s = ħ (AN-1); C (AN-2); G" | "s = ħ (AN-1; the register's sS row is FIXED by AN-1 in the regenerated register, c1, and `Pilot.Unfixed.Constants.sS` stays true only of the register as built: this document decides it, queue S5, `space-spin` H6); C (AN-2); G" |

### Item S6

`momentum`'s spin-part line becomes DT-17 (QVET_2 MO-2), a task, not a question.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `momentum` 37 | "collapse event is with the author already (ALERT C-B), not asked again." | "collapse event is DT-17 (QVET_2 MO-2): a task for the mathematics, to derive from the Collapse and Granularity by the logic of the linear part (msg_1095, msg_1096), not a question (queue S6; `space-spin` H8); ALERT C-B stays as its history." |
| 2 | `momentum` 96 | "a collapse event: with the author already (ALERT C-B, G-A). (3) force-gravity-overlap's b2" | "a collapse event: DT-17 (QVET_2 MO-2), a task for the mathematics, not a question (queue S6); ALERT C-B and G-A stay listed as its history. (3) force-gravity-overlap's b2" |

### Item H10

`pattern-spin`'s line to `space-spin` now says the SPEC is on file.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-spin` 118 | "line to `space-spin` (no SPEC on file; proposed here, to align when it is written)" | "line to `space-spin` (its SPEC is on file, `docs\space-spin\SPEC.md`, and keeps this line: its "The line to the neighbours"; `space-spin` H10)" |

### Item X1

See section 2 (rule 9).


| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-exclusion` 37 | "and every two measures (E1; replaces the page's" | "and every two s-finite measures whose pair function z ↦ K(‖d + z₁ − z₂‖) is integrable on the product (E1, whose hypothesis this is; without integrability the two orderings can differ: CHECK-DRAFT-ATTR-EXCLUSION K1, a Lean counterexample at every displacement d; a correction of a false statement to its true form, not a weakening: the false form is no result, and the conclusion drawn from (iii), that wherever the pairing is defined it cannot tell the two exchange signs apart, stands at full strength; for two finite measures and a bounded measurable kernel the hypothesis holds; replaces the page's" |
| 2 | `attr-exclusion` 51 | "measures, every kernel K, every d: pairAverage A B K d = pairAverage B A K (−d)): GENERAL. **E2** `CollapseFromObservation.transition`, `transition_circuit`," | "measures, every kernel K and every d for which z ↦ K‖d + z.1 − z.2‖ is integrable on B × A, its hypothesis `hi`: pairAverage A B K d = pairAverage B A K (−d)): GENERAL. Without `hi` the statement is false (CHECK-DRAFT-ATTR-EXCLUSION K1); the description restored to the carrier is a correction, not a weakening (3.2 (iii)). **E2** `CollapseFromObservation.transition`, `transition_circuit`," |

### Item X2

3.6 for even k has no carrier on file; what would carry every k is `space-spin` S1 (ii), (iii) at ℓ = |k| (stated for every k ∈ ℤ, BLOCKED on the round Laplacian).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-exclusion` 41 | "k(k+2), j = k/2 (GRN-40; no new proof, G2); even k: positive sign under 3.4. \| light, integer-spin wholes: waits on their constructions \| GRN-40 (call) \|" | "k(k+2), j = k/2; even k: positive sign under 3.4. Carriers: for odd k, GRN-40 (ℓ = 1, 3, 5, …; a call, G2); **for even k, no carrier on file** (GRN-40 holds odd ℓ only; `InternalWaveSpeed.Mode.factor` is a definition; the published Spin page's Appendix A2 is HINT/IMPORT until derived: CHECK-DRAFT-ATTR-EXCLUSION S2). What would carry every k, even k included: `space-spin` S1 (ii), (iii) at ℓ = \|k\| (`round_character_spectrum_goal`, `round_character_multiplicity_goal`, stated for every k ∈ ℤ; to write, BLOCKED today on the round Laplacian, which Mathlib lacks), called here once it stands. \| light, integer-spin wholes: waits on their constructions \| GRN-40 (call, odd k); `space-spin` S1 (every k, to write) \|" |

### Item X3

3.7's channel restated in the general case: every D ≥ 1 and every lattice Λ (the check offered D coordinates on the cube; the lattice form contains it and every box shape). The derivative was checked symbolically (sympy: −dω/dL − C²‖2πκ‖²/(L³ω) = 0). EX-P14's dispersion stays UNTRACED.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-exclusion` 42 | "UNTRACED: FC05 to FC10): for ε₁ ≤" | "UNTRACED: FC05 to FC10), in the general case (queue X3: the published channel has one distance coordinate and fails the number test; CHECK-DRAFT-ATTR-EXCLUSION S3): for ε₁ ≤" |
| 2 | `attr-exclusion` 42 | "once is Σ_{α≤N} ε_α; with ω_n(L) = √(ω₀² + C²(2πn/L)²) and 2j+1 modes per n: E_−(L) = s Σ_{F_N} ω_n(L), −dE_−/dL = s Σ_{F_N} C²(2πn)²/(L³ω_n(L)) > 0 once F_N holds an n ≠ 0; E_+(L) = N s ω₀ for every L. \| L = 0..3 at j = ½: 2, 6, 10, 14 (WORKED EXAMPLE held); TOY: ten patterns, E_− at L" | "once is Σ_{α≤N} ε_α (every nondecreasing spectrum); for every number D ≥ 1 of distance coordinates and every periodic channel ℝ^D/(LΛ), Λ any lattice of rank D (every shape, at the common scale L), the modes are indexed by κ in the dual lattice Λ*, with ω_κ(L) = √(ω₀² + C²‖2πκ‖²/L²) and 2j+1 modes per κ: E_−(L) = s Σ_{F_N} ω_κ(L), −dE_−/dL = s Σ_{F_N} C²‖2πκ‖²/(L³ω_κ(L)) > 0 once F_N holds a κ ≠ 0; E_+(L) = N s ω₀ for every L. The published channel (D = 1, Λ = ℤ, κ = n) and the cube of side L in three coordinates (D = 3, Λ = ℤ³) are instances. \| L = 0..3 at j = ½: 2, 6, 10, 14 (WORKED EXAMPLE held); TOY: ten patterns in the published channel (D = 1), E_− at L" |
| 3 | `attr-exclusion` 61 | "of EX-P14 (UNTRACED) with ω₀, C, s > 0, 2j+1 modes per n. Out: the least total; E_−, its derivative and its sign; E_+. Code: exchange argument (math); calculus (math). Test: ten patterns. Freeze:" | "of EX-P14 (UNTRACED) in the general case of 3.7: D ≥ 1 distance coordinates, a lattice Λ of rank D, the channel ℝ^D/(LΛ), ω₀, C, s > 0, 2j+1 modes per κ ∈ Λ*. Out: the least total; E_−, its derivative and its sign; E_+. Code: exchange argument (math; the draft's `sorted` lemma covers every spectrum); calculus (math). Test: the published channel (D = 1, Λ = ℤ), ten patterns. Freeze:" |
| 4 | `attr-exclusion` 64 | "to C11, each general), S = 0," | "to C11, each general; C10 general since 3.7's channel is stated for every D and every lattice, queue X3), S = 0," |

### Item X4

C9's SU(2) fact labelled MATHEMATICS (a theorem: SU(2) equals its own commutator subgroup), a step to prove, never UNTRACED.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `attr-exclusion` 60 | "Code: `Finset.card_powersetCard`; det: GAP (SU(2) has no nontrivial hom to U(1): Mathlib name to find, else the weights sum to zero). Test: 2, 6," | "Code: `Finset.card_powersetCard`; det: MATHEMATICS, a theorem, true (SU(2) equals its own commutator subgroup, so every homomorphism to the abelian group U(1) is trivial; equivalently the weights of every finite-dimensional representation sum to zero); Mathlib holds no name for it that the check found, so it is a step to prove (Codex: pure mathematics), never UNTRACED (CHECK-DRAFT-ATTR-EXCLUSION S5, D3; queue X4). Test: 2, 6," |

### Item I1

`pattern-inertia` c1 now lives in `space-inertia` (its c1): the card stays listed as a citation, G8 3 → 2, list (c) count kept.
Rows here that also carry: R1.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-inertia` 48 | "- **c1 `inertia_admitted_image`** (home `space-inertia`, the circle's image; written here because c2 needs it, G7; to move when `space-inertia` is specified; the inertia instance" | "- **c1 `inertia_admitted_image`** (**held by `space-inertia`**, its card c1, where it now lives: queue I1, `space-inertia` H1; cited here, and c2 calls it there; the text below is the card as moved, which that card keeps unchanged; the inertia instance" |
| 2 | `pattern-inertia` 52 | "**G8:** N = 3 (c1, c2, c3), S = 0," | "**G8:** N = 2 (c2, c3; c1 is held and counted by `space-inertia`, its card c1: queue I1), S = 0," |
| 3 | `pattern-inertia` 77 | "to write (3):** c1, c2 (neither frozen before its" | "to write (3):** c1 (held by `space-inertia`, its c1: queue I1; listed here as a citation), c2 (not frozen before its" |
| 4 | `space-inertia` 57 | "G8: N = 2 (c1, c2; c1 now held here, not in `pattern-inertia`), and c3 only" | "G8: N = 1 (c1, now held here, not in `pattern-inertia`: queue I1; c2 is the K_I instance of `object-geometry` c6, counted there: queue R1), and c3 only" |

### Item I2

C's rows and both registers are `lib-anchors`' (already routed so in `pattern-inertia` and `space-inertia` H3, now marked applied); the nAH rows wait for `particle-higgs`' SPEC, which does not exist (section 7).

No row of its own: see the item that carries it.

### Item Q1

`pattern-charge-coupling` c1 is the instance of `space-charge-coupling` e1 (iv); E.EXTRA.427 is e1 (vii), held in `space-charge-coupling`.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-charge-coupling` 47 | "J_Q: E.EXTRA.427 BLOCKED (`space-charge`'s) \| 12 quark" | "J_Q: E.EXTRA.427 BLOCKED (`space-charge-coupling`'s e1 (vii), its one holder: K_E's interaction on K_Q's modal sum; queue Q1) \| 12 quark" |
| 2 | `pattern-charge-coupling` 50 | "- **c1 `neutral_setting_response_zero`.** In: κ, ω," | "- **c1 `neutral_setting_response_zero`** (the instance at Ω = Ω_E of `space-charge-coupling` e1 (iv), which holds the general form, earlier in the build order, row 37 against 69; kept here as its instance with the α_n test, written as a call of e1 once e1 stands: queue Q1, `space-charge-coupling` H2). In: κ, ω," |
| 3 | `pattern-charge-coupling` 53 | "**G8:** N = 1 (c1; c2 is `pattern-colour`'s" | "**G8:** N = 0 general here (c1 is the instance of `space-charge-coupling` e1 (iv), counted there: queue Q1; c2 is `pattern-colour`'s" |
| 4 | `pattern-charge-coupling` 76 | "card above, frozen now. c2 stays listed" | "card above, frozen now (a call of `space-charge-coupling` e1 (iv) once e1 stands: queue Q1). c2 stays listed" |

### Item Q2

Q2's first half (the circle stays with `space-inertia`) is superseded by R1 (the circle modes held by `object-geometry` c6, each space keeping its instance); its second half (the clock change with `object-geometry`) is S1.

No row of its own: see the item that carries it.

### Item Q3

The index rows read (`register.json`): `force-electrostatic-overlap`, "How the electrostatic force flows naturally from the overlap."; `unify-electrostatics`, "The complete quantum theory of electrostatics." The separation statements (`separation_reciprocal`, `Leaf.separation_comparison`, `radial_comparison`), F1's electric factor and Ω₀ are the first row's (its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`, card E-3, O3.5); every citing SPEC now names that id. Q-4 to Q-7 stay `unify-electrostatics`'. The ids are not merged; the overlap of the two rows is listed in section 5.

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `force-carrying-excitation` 39 | "quantity: FIELDS T-30, `unify-electrostatics` E-3, `force-gravity-overlap` F-6 and" | "quantity: FIELDS T-30, `force-electrostatic-overlap` E-3 (the index row that holds the electric local factor; its SPEC is the first part of the file of `unify-electrostatics`: queue Q3), `force-gravity-overlap` F-6 and" |
| 2 | `pattern-charge-coupling` 23 | "F1's electric factor (`unify-electrostatics`)." | "F1's electric factor (`force-electrostatic-overlap`, whose index row holds it, "How the electrostatic force flows naturally from the overlap"; its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`, card E-3: queue Q3)." |
| 3 | `pattern-charge-coupling` 66 | "`Unfixed.SeparationP8.force` (Ω₀) → `unify-electrostatics`; SF₆ sum (E.EXTRA.247-256)," | "`Unfixed.SeparationP8.force` (Ω₀) → `force-electrostatic-overlap` (its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`; E-3, O3.5: queue Q3); SF₆ sum (E.EXTRA.247-256)," |
| 4 | `pattern-charge-coupling` 75 | "the overlap's offset (`unify-electrostatics`; the author, 1" | "the overlap's offset (`force-electrostatic-overlap`, E-3: queue Q3; the author, 1" |
| 5 | `pattern-charge-coupling` 106 | "radial comparison → `unify-electrostatics`; the sampler and" | "radial comparison → `force-electrostatic-overlap` (queue Q3); the sampler and" |
| 6 | `pattern-charge-coupling` 118 | "sums and ratios), `unify-electrostatics`' (Ω₀ and F1's electric factor), `particle-photon`'s, or the" | "sums and ratios), `force-electrostatic-overlap`'s (Ω₀ and F1's electric factor; its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`: queue Q3), `particle-photon`'s, or the" |
| 7 | `pattern-charge-coupling` 140 | "centre force is `unify-electrostatics`' (F1's electric factor). Your hint "Show" | "centre force is `force-electrostatic-overlap`'s (F1's electric factor; queue Q3). Your hint "Show" |
| 8 | `space-charge-coupling` 24 | "electric factor is `unify-electrostatics`'." | "electric factor is `force-electrostatic-overlap`'s (E-3; its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`: queue Q3)." |
| 9 | `space-charge-coupling` 105 | "electric factor is `unify-electrostatics` E-3. The author (27" | "electric factor is `force-electrostatic-overlap` E-3 (queue Q3). The author (27" |
| 10 | `space-charge-coupling` 125 | "`space-inertia` the circle; `unify-electrostatics` F1's electric factor and Ω₀; `attr-standing-waves` the closing" | "`space-inertia` the circle; `force-electrostatic-overlap` F1's electric factor and Ω₀ (its SPEC is the first part of `docs\unify-electrostatics\SPEC.md`: queue Q3); `attr-standing-waves` the closing" |

### Item R1

Statements shared by two or more spaces are held by `object-geometry`: the circle modes (c6 `circle_modes_general`; `space-inertia` c2, `space-gravitational-coupling` c2 (i) to (v), `space-charge-coupling`'s circle statements are instances) and `Pilot.Leaf.P1.R_closing` (row G-i; `space-gravitational-coupling` and `pattern-gravitational-coupling` route it there). `space-gravitational-coupling` c2 (vi), (vii) stay there (one space only, as `object-geometry` 3.4 says).

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `pattern-gravitational-coupling` 61 | "`stroke_series_goal`, `tidal_stroke_goal`, `full_energy_transform_goal`), `Leaf.P1.R_closing`, `Leaf.P7.*` → `space-gravitational-coupling`; `Pilot.ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` →" | "`stroke_series_goal`, `tidal_stroke_goal`, `full_energy_transform_goal`), `Leaf.P7.*` → `space-gravitational-coupling`; `Leaf.P1.R_closing` (one definition for every space) → `object-geometry`, row G-i (queue R1); `Pilot.ForAll.P1.local_on_complete`, `Unfixed.ClosingP1.verdict` →" |
| 2 | `space-charge-coupling` 42 | ":= c_E/R_E (INSTANCE); `space-inertia` c2, 3.4, 3.5 (cited); the energy as" | ":= c_E/R_E (INSTANCE); `object-geometry` c6 `circle_modes_general` (the circle modes, its one holder: queue R1; `space-inertia` c2, 3.4, 3.5 are its K_I instances), cited; the energy as" |
| 3 | `space-charge-coupling` 51 | "→ instances of `space-inertia` 3.4, 3.5 (H3) \| none \|" | "→ instances of `object-geometry` c6 (queue R1; H3) \| none \|" |
| 4 | `space-charge-coupling` 63 | "the circle statements (`space-inertia` c2, 3.4, 3.5) and the clock change (`clock_change_canonical`) are cited, not proved again. G3: no number" | "the circle statements (`object-geometry` c6; `space-inertia` c2, 3.4, 3.5 its K_I instances) and the clock change (`object-geometry` c1 (ii), `clock_change_canonical`) are cited, not proved again (queue R1, S1). G3: no number" |
| 5 | `space-gravitational-coupling` 46 | "definition for every space, H4) \| none \|" | "definition for every space: held by `object-geometry`, row G-i, with `local_on_complete` there; queue R1; cited) \| none \|" |
| 6 | `space-gravitational-coupling` 56 | "`receiver_circle_modes_general`** (3.2, 3.3, 3.7). In: V a finite-dimensional real inner-product space of values; κ, ν > 0; F: ℝ → ℝ continuous and positive (a constant F is the frozen tide); smooth periodic data of zero mean. Out: (i) the spectrum (call `periodic_spectrum` per component); (ii) at constant F every finite superposition of √2 cos nθ ⊗ v and √2 sin nθ ⊗ v solves, and E = Σ_jΩ_j\|b_j\|², Q = Σ_j\|b_j\|², with the F-dependent part of E entered once; (iii) at constant F each E_j is constant, b_j(τ) = b_je^(−iΩ_jτ), and (1/2π)∮Σp dz over 2π/Ω₁ is E/Ω₁; (iv) every finite-energy datum is the energy-norm limit of its truncations, so (ii), (iii) hold on the energy domain; (v) Ω₁Q ≤" | "`receiver_circle_modes_general`** (3.2, 3.3, 3.7): **(i) to (v): the general statement is held by `object-geometry`**, its card c6 `circle_modes_general` (G-f′: the circle modes with values in any finite-dimensional V, rate ν√F at a constant F, any phase θ₀; spectrum, orthonormality and zeros, membership of the general Form's class so that its c3, c1 and `modal_minimum` apply, the scaling by d, completeness after T1; queue R1, which extends S1, and the coordinator's message of 5 December; H1 applied); cited, not restated, not counted here. **This document's instance (V = ℝ at constant F = F_G, K_G):** (i) the spectrum (`periodic_spectrum` per component); (ii) every finite superposition of √2 cos nθ, √2 sin nθ solves, E = Σ_jΩ_j\|b_j\|², Q = Σ_j\|b_j\|², with the F-dependent part of E entered once; (iii) each E_j constant, b_j(τ) = b_je^(−iΩ_jτ), and (1/2π)∮Σp dz over 2π/Ω₁ is E/Ω₁; (iv) the energy domain with c6 (v) there (GAP for T1); (v) Ω₁Q ≤" |
| 7 | `space-gravitational-coupling` 56 | "positive action is 0; (vi) for continuous" | "positive action is 0. **Held here, one space only** (`object-geometry` 3.4: "Stay with their space"): (vi) for continuous" |
| 8 | `space-gravitational-coupling` 56 | "`tide_cycle_mean`). Code: (i) call; (ii), (iii), (v) the I-gc N computations, generalized to V; (iv) GAP for T1 (the circle's form of `full_energy_transform_goal`); (vi) separation (math); (vii) orthogonality of the derivatives of distinct harmonics (math). Test: V = ℝ, F = 1 gives the K_I and K_E circle statements; V = ℝ at constant F gives K_G's; one mode gives `cycle_mean`, `tide_reading`. Freeze: (i) to (iii), (v) to (vii) yes; (iv) after T1. Holder: H1." | "`tide_cycle_mean`). Code: (i) to (v) calls of c6 there; (vi) separation (math); (vii) orthogonality of the derivatives of distinct harmonics (math). Test: V = ℝ at constant F gives K_G's statements; one mode gives `cycle_mean`, `tide_reading`. Freeze: (i) to (v) with c6 there; (vi), (vii) yes." |
| 9 | `space-gravitational-coupling` 61 | "N = 4 (c1 to c4), S = 0," | "N = 4 (c1, c3, c4; c2's (vi), (vii); c2 (i) to (v) are the K_G instance of `object-geometry` c6, counted there: queue R1), S = 0," |
| 10 | `space-gravitational-coupling` 89 | "(5):** c1, c2 (freezable now, c2 (iv) after T1), c3, c4 (after" | "(5):** c1, c2 ((i) to (v) calls of `object-geometry` c6: queue R1; (vi), (vii) freezable now), c3, c4 (after" |
| 11 | `space-inertia` 53 | "**c2 `circle_profiles_any_phase`** (3.2, 3.5; over GEO.circle.spectrum's class, so K_G at frozen F_G and K_E cite it). In: n, m ≥ 1; θ₀ ∈ ℝ. Out: (1/2π)∫₀^{2π}φ_nφ_m dθ =" | "**c2 `circle_profiles_any_phase`** (3.2, 3.5): **the general statement is held by `object-geometry`**, its card c6 `circle_modes_general` (G-f′: the circle modes with values in any finite-dimensional V, at any phase θ₀, at a constant F; their spectrum, orthonormality and zeros, the membership of the general Form's class, the scaling by d; queue R1, which extends S1 and supersedes Q2's first half, and the coordinator's message of 5 December; H2 applied); cited, not restated, not counted here. **This document's instance (V = ℝ, F = 1, K_I):** for n, m ≥ 1 and θ₀ ∈ ℝ, (1/2π)∫₀^{2π}φ_nφ_m dθ =" |
| 12 | `space-inertia` 53 | "…, 2n − 1. Code: the periodic shift of the interval integral (`Function.Periodic.intervalIntegral_add_eq`) and `profiles_orthogonal`; the zeros of cos. Test: θ₀ = 0 returns `profiles_orthogonal`. Freeze now. Pure mathematics: Codex. Replaces `profiles_orthogonal`; closes" | "…, 2n − 1 (c6 (ii) there); 3.4 and 3.5 here are its instances too. Test: θ₀ = 0 returns `profiles_orthogonal`. Freeze: with c6 there. Replaces `profiles_orthogonal`; closes" |
| 13 | `space-inertia` 82 | "1 conditional):** c2 (freeze now; Codex); c1 (after T1);" | "1 conditional):** c2 (calls of `object-geometry` c6: queue R1; freeze with it); c1 (after T1);" |

### Item R2

The tide's three places: GEO-X-14 (b) in the Geometry candidate (section 3), DEF G-2's GB1 premise as E21 in `library\SOURCE_FILE_ERRATA.md`, I-gc OPL-0129 a published page (listed, section 7); `space-gravitational-coupling` H6 marked applied.

No row of its own: see the item that carries it.


## 3. The library candidates (errata the queue names; never the live files)

**The Geometry candidate** (`library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`; backup `OBJECT_GEOMETRY_v0.3_candidate.before_align3.md`). Corrected in place, no line added or removed above its changes sections, so its line numbers stand; every change is listed with its exact old and new text in the candidate's own new section "Errata, 5 December 2026 (SERIES-ALIGN-3)" at its end (13 rows: the header note; line 0.6 "Apart" → "Separate laws" (G4); row S-b FREE BY RESULT by `amplitude_symmetry` (S3); row X-j "held by AN-4", G as CODATA 2022 prints it, 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻² (the coordinator); rows 1-b and M3-g "NOT FIXED beyond the class of arrangements that do not change in time; carried on that class" by central results 14 and 13 (iii) (the coordinator: the class written into each row, never closed outside it); GEO-X-14 carried on that class and (b)'s tide as one of three (R2); the counts of spin, of no single space, of all appendices, and item 5 of "What this object does not define"). **Counts, recounted by program from the State column of every Layer 3 row** (the program first reproduced the stated counts, 90 · 34 · 51 · 5 with 7 pointer rows): 89 items · 34 FIXED · 49 NOT FIXED · 6 FREE BY RESULT, 8 pointer rows (1-d, 1-l, Q-e, S-c, X-h, X-i, X-j, X-n); spin 8 · 4 · 3 · 1; no single space 10 · 3 · 7 · 0. Rows 1-b and M3-g stay counted NOT FIXED: carried on the still class only. These agree with `object-geometry` 3.7's figures, reached here independently from the rows.

**`wf-curvature`'s blocker on GEO-X-14** (`plan\BUILD_ORDER.md`): **not cleared.** `wf-curvature`'s SPEC needs more than the class of arrangements that do not change in time: its Card WT ("The curvature where f and h change in time, or with a term joining the time and a place"; "cannot be frozen now"), and the plan's wait "arrangements that change in time: a derivation (LEAN-OPEN row T)". On the still class GEO-X-14 is carried (result 14) and blocks nothing of `wf-curvature`'s. Written in the candidate's errata section; the plan file is not changed (not a SPEC or a candidate).

**Candidate 2 of the anchors** (`library\ANCHORS_candidate2.md`; backup beside it): E18 marked at AN-7 and in its table of marks:

| # | File, line | Old | New |
|---|---|---|---|
| 1 | `library/ANCHORS_candidate2.md` 26 | "(no line)" | "\| **[E18]** \| κ_Q exact by the SI's e and h on AN-7's relation; Millikan 1916 its test (SERIES-ALIGN-3, queue K1; `lib-anchors` T.4.2) \| AN-7 \| E18 \|" |
| 2 | `library/ANCHORS_candidate2.md` 149 | "itself on file)" | "itself on file) · **[E18]**: FIXED exactly, κ_Q = 2πe/h, the 1916 reading its test" |
| 3 | `library/ANCHORS_candidate2.md` 153 | "through L5.” (ANCHORS_v0.2.md:91)" | "through L5.” (ANCHORS_v0.2.md:91) **[E18]** (5 December 2026, SERIES-ALIGN-3, the project manager's decision K1, told to the author, who may overrule it; `lib-anchors` T.4.2): for the next version, "fixes" → "tests". κ_Q = 2πe/h = 1.519267447878626201250234970894513035663 × 10¹⁵ C J⁻¹ s⁻¹ exactly (40 shown), e and h exact by the definition of the SI (DEFINITION, IMPORT), on AN-7's own relation e = κ_Q s*; the sodium slope 4.128 × 10⁻¹⁵ V s lies 0.1854040867345782628033299647453928630683 % below h/e (40 shown), within Millikan's printed 0.5 per cent. Without that relation neither route fixes κ_Q (T.4.2)." |

**`library\SOURCE_FILE_ERRATA.md`** (backup beside it): four rows added to its table after E16, and four entries appended after E17, each with "Printed now" (quoted at its line), "Correct" and "Evidence": **E18** (K1: ANCHORS_v0.2.md:91 "The 1916 reading fixes κ_Q, through L5." → "tests"; κ_Q = 2πe/h = 1.519267447878626201250234970894513035663 × 10¹⁵ C J⁻¹ s⁻¹, mpmath at 80 digits, 40 shown, exact by the SI's e and h on AN-7's relation; the sodium slope 0.1854040867345782628033299647453928630683 % below h/e, 0.3714969439853995233638965259202849003436 of Millikan's printed 0.5 per cent; without that relation κ_Q is NOT FIXED); **E19** (the number `lib-anchors` T.4.1 gave, reserved: the recomputation is Codex's, queue K2); **E20** (S2: DEF S-1 SP1a and §3, lines 230 and 244); **E21** (R2: DEF G-2's GB1 premise, line 317, "the static clock and tide identification T_ij = c²∂_i∂_j f/f": one of three statements of the tide, `space-gravitational-coupling` c3 replaces all three once it stands, until then cited and none chosen; C²D²ln f = C²D²f/f − a⊗a/C²). The full text is in the file.

## 4. Length

No page measure is on file (as the earlier passes found); the measure is words. Every addition is a citation, a holder's note, a correction or an item's required statement; the four cards moved out of `bsm-pattern`, `bsm-new-particles`, `pattern-inertia` and `space-charge` are cited at their holders, and the seven instances of `object-geometry`'s cards no longer restate the general card (they keep only their instance). The total grew by about 5,800 words, of which about 1,500 are the 38 state-line sentences.

| File | Words before | Words after | Change |
|---|---|---|---|
| `attr-exclusion` | 5,368 | 5,831 | +463 |
| `attr-handedness` | 5,588 | 5,658 | +70 |
| `attr-magnetism` | 5,560 | 5,634 | +74 |
| `attr-mixing` | 5,699 | 5,765 | +66 |
| `attr-standing-waves` | 5,266 | 5,508 | +242 |
| `bsm-new-particles` | 6,630 | 6,551 | -79 |
| `bsm-pattern` | 5,092 | 5,682 | +590 |
| `build-particle-overview` | 1,931 | 1,977 | +46 |
| `collapse-decay` | 5,657 | 5,722 | +65 |
| `collapse-fusion` | 5,010 | 5,071 | +61 |
| `collapse-velocity` | 5,382 | 5,436 | +54 |
| `force-carrying-excitation` | 5,807 | 5,850 | +43 |
| `geometry-baryon-constraints` | 6,207 | 6,235 | +28 |
| `geometry-where-when-what` | 6,119 | 6,274 | +155 |
| `lib-anchors` | 6,705 | 7,006 | +301 |
| `momentum` | 4,080 | 4,147 | +67 |
| `objects-framework` | 5,812 | 6,018 | +206 |
| `pattern-charge-coupling` | 5,706 | 5,906 | +200 |
| `pattern-colour` | 5,618 | 5,665 | +47 |
| `pattern-flavour` | 6,524 | 6,574 | +50 |
| `pattern-gravitational-coupling` | 5,577 | 5,609 | +32 |
| `pattern-inertia` | 5,742 | 5,806 | +64 |
| `pattern-overview` | 5,836 | 5,914 | +78 |
| `pattern-spin` | 5,204 | 5,285 | +81 |
| `quark-attributes` | 4,784 | 5,091 | +307 |
| `quark-charm` | 4,138 | 4,187 | +49 |
| `quark-down` | 3,910 | 3,950 | +40 |
| `quark-up` | 4,153 | 4,241 | +88 |
| `space-charge` | 3,779 | 4,305 | +526 |
| `space-charge-coupling` | 8,080 | 8,272 | +192 |
| `space-colour` | 6,100 | 6,282 | +182 |
| `space-flavour` | 5,896 | 6,107 | +211 |
| `space-gravitational-coupling` | 7,972 | 8,154 | +182 |
| `space-inertia` | 6,644 | 6,868 | +224 |
| `space-spin` | 6,175 | 6,454 | +279 |
| `unify-strong` | 5,931 | 6,259 | +328 |
| `unify-weak` | 8,827 | 8,877 | +50 |
| `units-distance-velocity` | 6,618 | 6,756 | +138 |

## 5. For the project manager: found, not changed (outside the items or outside the files)

1. **`local_on_complete` has two holders on file.** `object-geometry` row G-i states it with `R_closing`; `attr-standing-waves` holds it by PATTERN-SERIES-ALIGN S4 (and `pattern-overview` S4, `pattern-colour`, `pattern-flavour`, `pattern-inertia`, `pattern-gravitational-coupling`, `pattern-charge-coupling`, `space-colour`, `space-charge-coupling` route it there). R1 names only `R_closing`, so only `R_closing` was moved; one holder is to choose for `local_on_complete` (and `ClosingP1.verdict`, its instance).
2. **One general statement, two cards:** `unify-strong` S-2 `share_domains_every_space` (every finite index, at s = 1) and `attr-standing-waves` C3 `domain_tests_general` (every finite set, every s > 0). By the build order `attr-standing-waves` (row 27) comes before `unify-strong` (row 53). B1's verdict cites both.
3. **`object-geometry`'s note 4** (`space-flavour` c4 `carried_action_substitution` may become its c2's): "may", not decided; not moved.
4. **Q3, the two index rows, listed for the author** (never merged): `force-electrostatic-overlap`, "How the electrostatic force flows naturally from the overlap."; `unify-electrostatics`, "The complete quantum theory of electrostatics." They do not hold the same statement: the force from the overlap (F1's electric factor, E-3, the separation statements) is the first row's, the complete theory (bound levels, emission and capture, Q-4 to Q-7) the second's. What they share: one SPEC file holds both (`docs\unify-electrostatics\SPEC.md`, "taking in force-electrostatic-overlap", first and second part), and the second is "built on" the first (its title, and `plan\BUILD_ORDER.md` rows 22 and 52).
5. **"No SPEC on file" lines still standing** (the same record fix as F6 and H10, not queued): `pattern-inertia` (its line to `space-inertia`), `pattern-gravitational-coupling` (to `space-gravitational-coupling`; that SPEC's H3), `pattern-charge-coupling` (to `space-charge-coupling`; that SPEC's H9), `attr-mixing`, lines 36 and 55 (`space-flavour` "no SPEC yet"; that SPEC now counts f1 to f3).
6. **The five other quark SPECs** cite "the up's question 2" for A5, which points on to `pattern-spin` (SERIES-ALIGN-2 §4 item 2, second sentence; not in this queue).
7. **Two backups differ from the files listed at the start of this pass** (another writer changed them between 22:32 and my first change): `space-gravitational-coupling` (49,518 bytes listed, 49,367 backed up) and `geometry-where-when-what` (38,523 listed, 38,380 backed up). The backup is the text this pass started from.
8. **A new SPEC appeared during the pass**, `particle-photon` (and `particle-muon`); not read beyond one search, not changed.
9. **THE ALARM, stated for the author's report** (the queue's words; not a question): in the charge-coupling family U = J_QΩ the response is zero at zero charge and there is no centre derivative (`space-charge-coupling` e1 (iv), (v)); so CC4 and CC1b, two of the four approved characteristics of the charge-coupling space, are carried by no member of the family alone; what could carry them (the neutron's polarizability; the bending of tracks) is NOT YET UNDERSTOOD (`space-charge-coupling` n4, n5).

## 6. Premises and laws the changed text rests on; rule 9

Nothing new is derived except what an item required, each step shown: the threshold of N2 (exact arithmetic on c2's formula), the general channel of X3 (the derivative checked symbolically; EX-P14's dispersion stays UNTRACED), the Layer 3 recount (by program from the rows), κ_Q's digits (mpmath, 80 digits; the same as `lib-anchors` T.4.2). Every label is the one on file: A3 item 5 (AXIOM) for charge as for baryon number (msg_966); the standing-wave axiom; EX-P14 (UNTRACED); SA-8's thirds (charges OBSERVED, contents IMPORT); the SI's e and h (DEFINITION, IMPORT); AN-7's relation e = κ_Q s* (IMPORT, as T.4.2 names it); central results 13 and 14 (GENERAL on the class of arrangements that do not change in time, REV-9). **Unreviewed laws and imports the changed lines rest on: none new**; each rests on the same ones as before (EX-P14 for 3.7's channel; the SI definitions and AN-7's relation for κ_Q).

**Rule 9.** Nothing of the theory is weakened. S2 corrects a weaker statement (BLOCKED) to the stronger one the Lean shows (PROVED). X1 removes a false case and keeps the true statement and its conclusion at full strength; F3's restored condition E_F ≠ 0 is the same kind (the ⟹ direction is false without it, and the Lean carries it). N2 corrects a wrong threshold. B1 names a class and changes no statement. S3 (I_S) and X-j are stronger than the rows they replace (a result and a settled value decide them). 1-b, M3-g and GEO-X-14 are carried on the still class, which is what results 13 and 14 carry, and are stated open beyond it, never closed outside it. Every moved card keeps its full statement at its holder. A9 leaves a list (b) because the author's own words decide it.

## 7. Not done, and why

1. **Lean tasks, listed only** (the queue: "not spec edits; for one Lean writer of the patterns root, later"): **L1** `Pilot.P.HistTest`'s second copies of the flavour constant theorems, and (Q3's line) of K_E's partner theorems (`k_RE`, `k_cE`, `k_κE`, `RE`, `cE`, `κE` and others; `space-charge-coupling` H7) and K_G's (`space-gravitational-coupling` H5): remove, cite the originals. **L2** the general statements in the up quark's case files (flavour; `Composition`, `QuarkReading`, `SpinComposition`, `Confinement`'s candidate import them), with its gains: the general colour lemmas to `space-colour`'s file (`quark-up` c1; `space-colour` H5); `mode_floor_le_energy` (general, in the up quark's file); the up file's re-proofs of spin results become calls (`space-spin` H7); `Quarks.Up.ChargeCoupling`'s general K_E Lean to `space-charge-coupling`'s file (its H1). **L3** the published AXIOMS_GR page's line for `collapse_keeps_of_conservation` (75 → 82) at that page's next release. **L4** (queue K3) remove `quark-up`'s second copy of the register (`Targets.Constants`, `Constants.Closed.baseline`, `ForAll.full_rank`).
2. **For the next release, listed only** (the queue's RULE 11 item): the thresholds of `bsm-new-particles` R3 are printed rounded: The Seven Spaces (`general-relativity\Internal-Spaces\The-Seven-Spaces\Manuscript.md`, and `Internal-Spaces\Inertia\Patterns.md`, both found by "8186.85") show W ≥ 8186.85 MeV and 4036.4654 ≤ d_X; the Lean `Patterns.Finite.Numerics.partner_thresholds` (`Patterns\Finite\Numerics.lean`, docstring lines 456 and 457, theorem line 459) proves bands around rounded values. Exact: 8186.85208943 MeV and 4036.4654219 MeV (R3, with their uncertainties there).
3. **K2, the recomputation**: a data task for Codex (sources at source); `units-distance-velocity`'s copy is flagged as E19 now and is replaced when the value is on file; the live anchors file's erratum goes to the author. E19's number is reserved, its entry empty.
4. **G4 at the source**: the live Geometry file's line 0.6 and the live terms page's row "apart" (`GEOMETRY_TERMS_EXPANDED_v0.1.md`) change only on the author's yes; the candidate carries line 0.6. `object-geometry` states the decision itself (not touched).
5. **S4 at the candidate**: the Geometry candidate's own row S-f (now a pointer to AN-10, which holds the values) is not among the library errata the brief allows (S2, S3, R2, K1); listed for the next candidate round, as are the Granularity candidate's K-S.9 (I_S, the same item as S-b; `objects-framework` H3) and line 1-g's "far away" (`object-geometry` 3.7).
6. **R2's third place**: I-gc OPL-0129 (𝒯_ij = C²R_(0̂i0̂j)) is on the published internal gravitational-coupling page, not in a library file: listed for the author; the other two places carry errata (section 3).
7. **I2's nAH rows**: `particle-higgs` has no SPEC on file, so they wait (routed so in `space-inertia` and `pattern-inertia`).
8. **H9** (`space-spin`) and its kin (`space-flavour` H7, `space-inertia` H8, `space-charge-coupling` H8, `space-colour` H4): `plan\BUILD_ORDER.md` reads X-h as NOT FIXED where GEO v0.1 line 624 has it DEFINED (one unit, AN-1). A plan file, not a SPEC: listed for the controller.
9. **`wf-curvature`'s blocker** in `plan\BUILD_ORDER.md`: not cleared (section 3: its Card WT needs arrangements that change in time).
10. **Superseded, not applied as written**: F1 and C2 (by S1: the holder is `object-geometry`, not `space-charge` or `objects-framework`); Q2's first half (by R1). The three object SPECs and every live file of the axioms folder were not touched, as the brief says.
11. **Items 5 and 6 of section 5** (the "no SPEC on file" lines; the five quark SPECs' A5 pointer) and **the two holders of section 5, items 1 and 2**: outside the queue, listed for the project manager.
