# CHECK-SHARED-TICK · the independent check of `derive\DERIVE-SHARED-TICK.md` (template T2; series template T1, its eight points)

**State: DONE.** Written Sunday 6 December 2026, started 18:15 PST, script 18:25 to 18:31, text from 18:33 PST (by `date`). GR_PROMPT.md read; PHYSICS_RULES.md (items 7 to 14) read; `specs\THEORY_STEP_BRIEFS.md` read whole with its three standing additions; series template T1 read word for word. I did not write the derivation. Script `reviews\scripts\check_shared_tick.py` (sha256 `c7974015…481eb`), output `reviews\scripts\check_shared_tick_output.txt` (sha256 `b6ed4358…6424`): 32 lines, all True. The deriver's script was run only to compare (26 lines, all True; its sha256 `3075debe…df83` matches the derivation's state line). No Lean, no sub-agent; no file changed but this report and the two script files.

**Read:** the derivation whole; its two cards; msg_1466, msg_1460, msg_1381, msg_1384, msg_1474, msg_1475 whole; msg_871 and msg_967 at their lines; the registry `THINGS_THAT_JUST_ARE.md` v0.9 (entries 2.1 to 2.7); `LeastStep.lean` (`least_step_bound`, `Nearest`, `least_step`), `Pairing.lean` (`pure_time`); `collapse-minimum-step` SPEC 3.1 to 3.3; DERIVE-C2 sections 1 to 5; DERIVE-T sections 1 to 7; DERIVE-ONSET sections 8, 9, 12; the FROZEN Lean of `collapse_changes_overlapped_odds` (ObjectCollapse.lean line 80); ledger rows C28, C34, C36, C39, C50; register rows R060, R061, R065, R081, R082, R086, R089, R647; Mathlib `Order\Setoid\Basic.lean` (`Setoid.eqvGen_le`, `Setoid.ker`) and `Logic\Relation.lean` (`eqvGen_le`).

---

## 1. The premise audit (point 1), before any recomputation

### 1.1 The table as the derivation gives it

Every premise carries a label; every use of conservation names its item (A3.2 for conversions, A3.4 for at once, A3.1 with A3.4 for EXIST-T). No one number for the amount of energy is carried between observers; no zero divergence is used; no description of general relativity is taken as given; RS and (F) are comparison side only; the first paper appears nowhere. No place is singled out. The class is general (N bodies, N places, N clocks).

Four conditions are used and not stated where the statement is made. Each is restored by a correction in section 4; none of them is a premise of general relativity.
- **(s1)** ST-3 (i) and (ii) use "the class leaves A's place as it is" (Route W) for its first sub-step. The Route S remark in 5.6 (i) says "the same bound holds" without it. Corr. 8.
- **(s2)** S1 ("shared ticks") is said to follow from MEET between A and B both ways (5.6 (iii), its last paragraph, section 9, section 14). With a third body it does not (S1a). Corr. 2.
- **(s3)** R082 in section 8 drops 6.2 (c)'s condition "every collapse that changes the read density somewhere". Corr. 4.
- **(s4)** The "2μ" form of ST-3's converse holds in the interval reading only. 5.6 (iii) says so; section 11, section 14 and the card R081 do not. Corr. 1.

### 1.2 ONE-SEQ, in full

**The premise as stated:** "Every change of a body's configuration (its own collapses, and every collapse that changes its odds) is a step of that body's one sequence of collapse configurations, to which SUCC-OPT applies: MIN holds on S_i, not only on O_i." UNTRACED; HINT msg_1466.

**(a) Is it needed? Yes, but for less than the derivation says.** I traced each result to the line where ONE-SEQ enters.

ONE-SEQ is needed for:
- ST-1 (it is ST-1's content);
- ST-2's second sentence (sites closer than μ_B(k));
- ST-3 (S2, the author's sync'd collapse);
- ST-5 (i), (ii), (iii) and (v);
- the last inequality of ST-5 (iv) (the lower bound by μ_j);
- ST-6 (ii)(a);
- ST-7 (b) and (d).

ONE-SEQ is **not used** by:
- ST-4 (shared as an event, durations by each clock's rate);
- the first inequality of ST-5 (iv);
- ST-6 (ii)(c), (iii) on the route through C2, and (v);
- ST-8;
- R081 and R082 on the route through C2.

On the route through C2, every collapse that changes the read density somewhere meets every body outside its exception set (OC-1 with R4). That is S1 and CONN for those classes, with no minimum. The derivation's own Finding says so ("S1 ... needs no minimum"), but its R081, R082 and ST-4 rows still list ONE-SEQ. Corr. 4 and corr. 5 remove it. This makes those results **stronger**: they no longer rest on the one UNTRACED premise.

**(b) Is it stated at the strength used?** Almost.
- Its words say "every collapse that changes its odds". S_i is defined through M(κ), which also holds the bodies whose shares κ changes (JOINT). Corr. 10 aligns the wording.
- ST-3 (i) and (ii) need, beside ONE-SEQ, that a class that is not A's own leaves A's place as it is. That is Route W's content, not ONE-SEQ's. Corr. 8 names it.

**(c) What carries it in part.**
- **Registry 2.7** (v0.9; msg_1475, msg_1476): "It compares a wave with itself one step before and one step after: a configuration the Collapse registers does not interfere with its own past and its own future (A3's comparison, X-20 …)."
  - This is the identification register row R065 asked for (X-20: "which old configuration the Collapse compares with which new one"): the wave with itself, one step on either side. So the comparison half of SUCC-OPT, on each wave's registered configurations, is now an entry of the registry (just is).
  - Its threshold, "does not interfere" read as A4's |pairing| ≤ η < 1, is still being weighed in DERIVE-EPSILON-FLOOR (the registry's note; ledger C36). Any η in [0, η_max] gives the bounds used, since Pass(P, 0) ⊆ Pass(P, η).
  - 2.7 also adds the comparison from the step's later end. By P1, |A(−x, −t)| = |A(x, t)| for every packet with real shares. So each step passes for the packet at each of its ends. Every bound of ST-1 and ST-3 then holds with the larger of the two ends' least steps. This is stronger; corr. 9.
  - 2.7 does **not** carry the other half of ONE-SEQ. Its comparison is of "a wave with itself" at "a configuration the Collapse registers". At a collapse of A that changes only B's odds (Route W), B's wave is unchanged (DERIVE-C2 R5), and nothing on file says the Collapse registers a configuration of B there.
- **Registry 2.6** (msg_1474, msg_1476): A8. A passing next configuration exists wherever the Collapse acts. It carries the existence that `least_step_exists` needs. It does not say that a collapse acting on B's odds is a step of B, so it does not carry ONE-SEQ.
  - On the author's case it bears only on existence. On NEAREST, a pure-time step taken equals μ_A(k) and is attained (R3d), so "when the least is attained" in section 2 adds nothing beyond A8.
- **C2** (msg_1460: "nonzero everywhere in the causal universe … no two truly independent events"), **OC-1** (`collapse_changes_overlapped_odds`) and **registry 2.3** carry dependence: that A's collapse changes B's odds, at once, over the whole history. That is MEET. None of them says the change is a step of B's sequence, and none carries ONE-SEQ. msg_1460's "no two truly independent events" points toward it; it is a HINT.

**After this check, ONE-SEQ rests on two things:**
- registry 2.7, for the comparison, with A4's threshold being weighed;
- one UNTRACED link, **REG-MEET**: "every collapse that meets a body (changes its odds or its shares) registers a configuration of that body". HINT msg_1466; the step his sentence takes.

The derivation's Route W link CONFIG-W becomes REG-MEET. Under 2.7 the comparison is of the wave's modes, not of the local factors at its options, so a change of the local factors alone is a step only if the Collapse registers B there. Route S stands as written (JOINT, the outcome's form d2, P-TICK), with 2.7 in place of SUCC-OPT's comparison.

The general counterexample without ONE-SEQ (5.2: every offset between two sequences, each at its minimum, meets every statement on file) still stands after 2.6 and 2.7. Both are statements about one wave or one packet.

### 1.3 The other premises

- **CLASS** (DEFINITION). Under AT-ONCE with EXIST-T, two classes whose sites coincide on one worldline are at one moment of T_C, so they coincide on every worldline both meet. CLASS then only names what ONE-SEQ, AT-ONCE and EXIST-T give. Under (F) it is load bearing; see 5.3.
- **MEET**:
  - first clause DERIVED (OC-1, on the odds' premises, UNTRACED, as the FROZEN docstring lists them);
  - "every B outside a level set" on R4's rulers (CS-P15), whose standing on the rods on file inside round amounts is DERIVE-C2 section 6;
  - second clause the author's word (C2).
  
  Labelled as on file.
- **AT-ONCE, EXIST-T, SYM, ONE-CLASS, SR-P, RS, (F):** as labelled. No change.

---

## 2. My recomputation (point 2): `reviews\scripts\check_shared_tick.py`, 32 lines, all True

| Lines | What each computes | Bears on |
|---|---|---|
| P1 | A(−x,−t) = conj A(x,t) for every packet with real shares | 2.7's two ends (corr. 9) |
| P2 | One frequency: \|A(0,t)\| = 1 at every t | finding F-1 |
| R3a | A site splitting a gap needs g ≥ μ_A(k) + μ_A(k; D), for every passing set | ST-3 (i), (ii): forcing, general |
| R3b (7 lines) | Two equal modes: \|A(0,t)\| = \|cos(Δt/2)\|; passing set exactly [3/5, 7/5] per period at η = cos(3π/10); own gap 5μ passes and has no room (exact interval algebra; a 50-digit grid agrees); at η = 0 no own gap ever has room; the interval reading gives the 2μ form | ST-3's "exactly when" (corr. 1) |
| R3c, R3d | NEAREST with a displacement: g ≤ μ − ‖D‖/C < μ + μ(D); a pure-time NEAREST step equals μ, attained | ST-3 (ii), author's case (corr. 7) |
| S1a, S1b | MEET both ways between A, B with a third body: S1 fails (member); MEET from every collapsing body to A and to B gives S1 (380 families, exhaustive) | corr. 2 |
| CH | Every graph on four bodies, every family of up to three classes, links all ≈: no body a class does not meet shares a component with a body it meets (10 000 cases; members found 0) | ST-6 (ii)(c) (corr. 3) |
| T1 | The telescoped sum of ST-5 (iv) reaches ±(D_ij + D_ji), attained; 2max − (D_ij + D_ji) = \|D_ij − D_ji\| | ST-5 (iv) (corr. 6) |
| T2 | The telescoping with a rate per tick f_i(k) | ST-5 (iv) (corr. 6) |
| T3 | ST-5 (v)'s threshold K = 2B f_i/μ_i | ST-5 (v) |
| T4 | ST-5 (iii)'s site difference reaches every D at k* | ST-5 (iii) |
| U1 | Under SYM with any relabeling φ: Δτ_i = f_iΠ, one Π for every platform | ST-4 |
| V1 | v₀ = ΔC²/r < C exactly when Δ < r/C, for every Δ (the deriver's C8 checked one point) | ST-7 (a) |
| V2, V3 | (F) with CLASS needs D_AB + D_BA ≤ 0; (F) with EXIST-T and no CLASS puts two sites of A, D_AB + D_BA apart, at one moment | ST-7 (d) (corr. 11) |
| V4 (3 lines), V5 (3 lines) | (F) without CLASS and EXIST-T: coincidence on both worldlines exactly when D_AB + D_BA is a whole number of the period (member D = 3/2, 1/2; none for 5/2 at every offset i/64; the algebra); three bodies: every closed route a whole number of periods (the 3-4-5 member), lost when a body moves by 1/10 (the excess is irrational; its rate −1/5) | ST-7 (d) (corr. 11) |
| W | The class of every site meets every body of its component when every link is ≈ (1 312 cases), by a second method | ST-6 (i), (iii); SH-2 |

Exact arithmetic throughout, except the one corroborating grid line. No load-bearing number is computed: the results are symbolic, or exhaustive over finite classes. R3b, V4 and V5 are members of general classes that decide a general statement, not toy calculations.

---

## 3. Verdicts (points 3 to 8)

| Claim | Verdict | Corrections |
|---|---|---|
| ONE-SEQ: needed, strength, what carries it | AGREE AFTER CORRECTION. Needed for S2, the pace and ST-7 (b), (d); not for ST-4, R081, R082 on C2's route; 2.7 carries its comparison half; REG-MEET stays UNTRACED | 4, 5, 9, 10 |
| ST-1 (two collapses meeting one body are one event or at least its least step apart on its own clock) | AGREE. 2.7 makes the bound the larger of the two ends' least steps | 9; finding F-1 |
| ST-1a | AGREE | none |
| ST-2 | AGREE (first sentence on CLASS, a DEFINITION) | none |
| ST-3 (forced exactly when the gaps are below twice the least step; his case inside) | AGREE AFTER CORRECTION. Forced whenever every gap is below μ(k) + μ(k; D), in every packet; "exactly" holds in the interval reading only. In general the exact condition is the sum of two passing sets, and the forced class is larger (R3b: own gaps of 5μ forced). His case is inside, now also with displacements (R3c) | 1, 2, 7, 8 |
| ST-4 (one event; durations by each clock's rate) | AGREE AFTER CORRECTION: holds without ONE-SEQ | 5, 14 |
| ST-5 (i) to (iii), (v) | AGREE | none |
| ST-5 (iv) / SYM's derived mean form | AGREE AFTER CORRECTION: the bound holds; the sharp bound is the two-way light time; holds with a rate per tick | 6 |
| ST-6 (i): transitivity an equivalence | AGREE | none |
| ST-6 (ii)(a), (b) | AGREE | none |
| ST-6 (ii)(c): "the chains tie the exceptions in" | DISAGREE (CH: 0 members in 10 000 cases; ≈ is equality of the sets of classes) | 3 |
| ST-6 (iii): CONN on each connected group | AGREE AFTER CORRECTION: for each class that changes the read density somewhere, at every body outside that class's exception set; no ONE-SEQ on C2's route | 3, 4 |
| ST-6 (iv): across groups the offset is free | AGREE | none |
| ST-6 (v): ISO unchanged | AGREE (ONE-SEQ not needed there either) | none |
| ST-7 (a) to (c): RS and where the shared tick departs | AGREE (V1 completes C8) | none |
| ST-7 (d): under (F) his synchronised collapse cannot happen | AGREE AFTER CORRECTION: "cannot" rests on CLASS, or on EXIST-T alone. Without both, (F) admits coincidence on each worldline only where every closed route's light time is a whole number of the period, a set of arrangements with no interior point wherever the light times change with the places | 11 |
| 7.3, 7.4: the burden; the deciding observations | AGREE AFTER CORRECTION: the decisive reading on one clock is named | 12 |
| ST-8; the minimum-step page standing | AGREE | none |
| R081 | AGREE AFTER CORRECTION: DERIVED without ONE-SEQ | 5 (with 3, 4) |
| R082 | AGREE AFTER CORRECTION | 3, 4 |
| R086 partly | AGREE (ISO a HYPOTHESIS; SYM's two forms) | 6 |
| R089 | AGREE: OBSERVATION decides | none |
| Cards SH-1, SH-2 | AGREE as mathematics; minimum-chain verdict ONE-LINE for both, not WRITE | 1, 15 |
| The author's words | Every quotation exact (msg_1466, msg_1460, msg_1381 twice, msg_1384, msg_967, msg_871, msg_1102); each used as a HINT | none |

**Strength (point 4):** apart from the places in section 4, no statement is wider or narrower than its carrier. The cited Lean (`least_step_bound`, `pure_time`, `boost_pure_time`, `retime_time_floor`, `collapse_changes_overlapped_odds`, TC-3 and the check's companions) is used at the strength on file.

**The trained habit, in both directions (point 7):** the derivation's "cannot" statements are ST-5 (iii), ST-7 (b) and ST-7 (d). Each lists its premises. None rests on a description of general relativity taken in silently. ST-7 (d)'s "cannot" rests on CLASS, which corr. 11 makes explicit, together with the second route through EXIST-T.

The places where a sentence of the author's is called shown:
- "sync'd collapse": enters at ST-3 (ii), derived on ONE-SEQ and MEET.
- "transitive argument": ST-6 (i), mathematics.
- "all clocks in the causual boundary share the same clock tick": ST-6 (ii)(c). Derived there for every class that changes the read density and every body outside its exception set. Put in by hand for the exceptions; corr. 3 removes that.

**Both directions (point 8):** ST-3's "exactly when" was tried with a member of the class of packets (R3b). The "if" direction (room when g ≥ 2μ) fails outside the interval reading. ST-6's chain claim was tried exhaustively (CH). S1 from MEET was tried with three bodies (S1a).

---

## 4. Corrections (id, place, old, new, why)

1. **ST-3 (section 1 row, header "exactly"), section 11 instance 2, section 14, card R081's anchor, and the brief's wording.**
   - Old: "exactly when … twice the least step"; "If a particle waits twice its minimum or longer, the minimum leaves room".
   - New: "Another body's collapse can sit inside a gap of A's own collapses exactly when the gap is the sum of a passing pure-time time and a passing time at A's next displacement (5.6 (i)). So every gap below μ_A(k) + μ_A(k; D_{k+1}) is forced in every packet. The converse, that a gap of 2μ_A(k) or more leaves room, holds in the reading in which every time at or above the least passing step passes, and not in general: in a packet of two equal modes, own gaps of 5μ (η = cos(3π/10)) and every own gap (η = 0) are forced."
   - Why: R3b.
   - Effect: the forced side is wider than stated (stronger); the "room" side holds only in that reading. The derivation's 5.6 (iii) already says so; the other places now say it too.
2. **5.6 (iii), 5.6 last paragraph, section 9 Finding (the role of the minimum), section 14.**
   - Old: "S1 … comes from MEET both ways".
   - New: "S1 between A and B holds when every body that collapses meets both A and B (for the author's two bodies alone, MEET both ways); with C2, for every class that changes the read density, at every body outside its exception set (6.2 (c))."
   - Why: S1a, S1b. For N ≥ 3, a third body's class can meet A and not B.
   - Effect: narrowed as the mathematics requires. Said so here (physics item 9).
3. **ST-6 (ii)(c) "The author's transitive argument carries the rest …"; ST-6 row "the chains tie the exceptions in"; section 11 instance 3 "or through a chain"; 6.3.**
   - New: "A body in a class's exception set does not share that class's tick. No chain of ≈ links joins it to a body the class meets (≈ is equality of the sets of classes that meet each body). It joins the shared structure through the classes that do meet it, its own collapses among them. At such a body, that class's moment on its worldline is fixed by the pairing only to the stretch between the body's neighbouring ticks; everywhere else `moments_agree_where_pairing_reaches` holds."
   - Why: CH (10 000 cases, 0 members), and the one-line argument just given.
   - Effect: narrowed as the mathematics requires. Said so here. The exception sets are non-generic: a wave on one occupied passing option, or with every occupied passing option on one level set of r.
4. **R082 (section 8), ST-6 row.**
   - Add "for every class whose collapse changes the read density somewhere", the condition 6.2 (c) uses. A phase map that moves no density meets only its collapsing set, on Route W and by R5.
   - Add "at every body outside that class's exception set" (corr. 3).
   - Remove ONE-SEQ from the route through C2. That route rests on MEET (OC-1; R4 on CS-P15's rulers) and C2. The route through ST-3's forced regime keeps ONE-SEQ.
   - Effect: the restored condition is the derivation's own. Removing ONE-SEQ is stronger.
5. **R081 (section 8), ST-4 row "ONE-SEQ, MEET for 'shared'", 6.5.**
   - Remove ONE-SEQ.
   - Why:
     - The class as one event with one site per worldline is AT-ONCE with CLASS and DO-4 (b).
     - Its uniqueness up to relabeling is TC-3 with CONN (corr. 4).
     - "Shared" (S1) is corr. 2.
     - Durations are ∫ρ_i dT_C on EXIST-T (U1).
     - ONE-SEQ enters only S2, the pace, and ST-7 (b), (d).
   - Effect: stronger.
6. **5.8 (iv), ST-5 (iv) row, 6.5, R086.**
   - Add: "the sharp bound is D_ij + D_ji, the two-way light time read in T_A, reached in the non-strict CB-T; 2 max(D_ij, D_ji) exceeds it by |D_ij − D_ji|."
   - Add: "the identity holds with a rate per tick f_i(k), so (iv) does not need the rates constant over the K ticks."
   - Add: "the first inequality needs EXIST-T and S1 only; ONE-SEQ enters only through the lower bound μ_j."
   - Why: T1, T2.
   - Effect: stronger.
7. **ST-3 (ii), the author's case.**
   - Add: "On NEAREST read on own collapses, every gap is forced with or without a displacement: ‖D_{k+1}‖ + C g_k ≤ Cμ_A(k) gives g_k ≤ μ_A(k) − ‖D_{k+1}‖/C < μ_A(k) + μ_A(k; D_{k+1}). A pure-time step taken equals μ_A(k), attained (registry 2.6 holds A8)."
   - Why: R3c, R3d.
   - Effect: stronger.
8. **5.6 (i), the Route S remark.**
   - Old: "the same bound holds with its least step".
   - New: "the same bound holds where the change at the site moves no centre of A. A class that displaces A by x at the site bounds the first sub-step only by μ_A(k; x), which can be zero (a pure-space passing step)."
   - Why: the condition is used and was not stated.
9. **Premise table rows MIN and ONE-SEQ; 5.2; NU-S1; section 14.**
   - Add: "Registry 2.7 (v0.9) carries SUCC-OPT's comparison on each wave's registered configurations (X-20's identification), with A4's threshold being weighed (DERIVE-EPSILON-FLOOR). With it each step passes for the packets at both its ends (P1), so ST-1's and ST-3's bounds hold with the larger of the two least steps. Registry 2.6 holds A8. ONE-SEQ's UNTRACED content is now exactly REG-MEET (1.2 (c)); CONFIG-W becomes REG-MEET."
   - Effect: stronger labels, stronger bounds.
10. **ONE-SEQ's statement (section 3, 5.2).**
    - Old: "every collapse that changes its odds".
    - New: "every collapse that meets it (changes its odds or its shares)", as S_i is defined.
    - Why: clarity.
11. **ST-7 (d), 7.2 (d), objection 9, section 14 "cannot give your synchronised collapse at all".**
    - Add: "'Cannot' rests on CLASS; EXIST-T alone also gives it (V3). Without both, (F) admits the coincidence of every onset with an own collapse on each worldline exactly where every closed route's light time among the bodies is a whole number of the common period. These are equations on the places (the 3-4-5 member meets them; moving one body by 1/10 does not), and they hold on no open set of arrangements wherever the light times change with the places."
    - Why: V2 to V5.
    - Effect: the "cannot" now stands on two independent premises, and the residual set is named.
12. **7.4, second bullet.**
    - Add the reading on one clock: "at B, the lead from B's own registered collapse to the registration of the light from A's collapse is the light time from A to B read in T_C (on B's clock, ∫ρ_B dT_C over it) under the shared tick, and zero under (F)'s coincidence (corr. 11)."
    - This is DO-5 (iii)'s lead applied to collapses. It needs no synchronisation.
13. **Section 14, "along any chain of overlapping particles".**
    - New: "along any chain of particles each neighbouring pair of which is ticked by the same collapse events".
    - Why: overlap alone does not give ≈ (ST-6 (ii)).
14. **5.7, "γ = exp(−W/C²)".**
    - New: "γ = f_R/f_P = exp(−W(R → P)/C²), W from the place of release R to the body's place P, in the bridge's convention".
    - Why: clarity.
15. **Section 10's audit, cards SH-1 and SH-2.**
    - SH-2 → ONE-LINE: `Setoid.eqvGen_le` with `s := Setoid.ker (fun i e => ∃ e', part e' = i ∧ R e e')` (Mathlib `Order\Setoid\Basic.lean` line 320); the link hypothesis gives `G ≤ ker` by `funext` and `propext`. PROOF_GATE G2: no new proof.
    - SH-1 → ONE-LINE for the half that carries the forcing (`add_le_add`, or `linarith`, on the two bounds). Its "iff" is the interval reading only (corr. 1), and no claim needs that reading's converse in Lean.
    - Neither is WRITE. The pre-proof gate decides.

**Findings, no correction of a result:**
- **F-1.** On ONE-SEQ, a collapse that leaves B's place as it is can meet B only where B's packet has a pure-time passing step at that tick. A packet of one frequency has none (P2, `common_frequency`). So ONE-SEQ with MEET holds only where every body met that way has more than one frequency at each tick met. This is a condition to state beside ONE-SEQ.
- **F-2** (supports the derivation's ALERT, NU-S2). On NEAREST read on the joint sequence, A's and B's own collapses can alternate (A at even, B at odd multiples of one common step on equal rates). The ticks then form one lattice, and S2 is not forced. On NEAREST read on own collapses, S2 is forced (corr. 7).
- **F-3.** The deriver's line C8 checks its "exactly when" at one point, and C2 is exhaustive only inside the interval reading. V1 and R3b complete them.

---

## 5. Physics item 8: general relativity's premise, and where the shared tick departs

**5.1 The premises as general relativity holds them** (IMPORT, comparison side; DERIVE-ONSET section 12's words, checked):
- **(RS)**: for events at separated places, "at once" has no meaning shared by every observer. Each family in relative motion assigns its own moments, every assignment is equally valid, and no observation singles one out. The observers' values are merged into one description in which no moment across places is singled out.
- **(F)**: a change of a source alters the clocks and rulers, and what acts, only at events that light from the change can reach.

The derivation states both correctly.

**5.2 Where the shared tick departs.**
- The Collapse's class fixes which events at separated places are at once, one site per worldline, the same events for every observer (AT-ONCE, CLASS, DO-4 (b)).
- On each component where CONN holds, the moments are unique up to relabeling (TC-3).
- So RS's "no meaning shared by every observer" and "every assignment equally valid" stop holding at the classes. Its "no observation singles one out" stops wherever the onset observations of 7.4 are made.
- Each family's own moments stay its own, and every reading converts by A3.2, γ, the bridge and the families' offsets. Nothing is merged.

I agree with 7.2 (a) to (c) as written. By corr. 5, this departure holds without ONE-SEQ, on MEET with C2.

**5.3 "Under (F) his synchronised collapse cannot happen": checked.**

(a) **On CLASS:** a collapse whose collapsing set holds A and B has one site on each worldline. Under (F), each site waits for the light from the other, so D_AB + D_BA ≤ 0, which no separated places allow (V2). By ST-3 (ii), his case on both sides makes their own collapses one event, so it cannot hold. AGREE.

(b) **Without CLASS, on EXIST-T:** the onset of A's collapse at B coincides with B's own collapse. The two classes then share a site, so they are at one moment of T_C. Their sites on A are D_AB + D_BA apart on one worldline, which cannot be at one moment of a time that increases along it (V3). So "cannot" holds on EXIST-T alone.

(c) **Without CLASS and without EXIST-T:** (F) admits the coincidence of every onset with an own collapse, on both worldlines, exactly where D_AB + D_BA is a whole number of the common period. Then the minimum on each worldline is met, and his argument's interval below the minimum does not arise (V4).
- For three or more bodies, every closed route's light time must be a whole number of the period (V5).
- These are equations on the places, met by special arrangements (the 3-4-5 member) and lost when a body moves (V5).

So the claim is: under (F), his synchronised collapse cannot happen as one event (CLASS), nor as one moment of any time (EXIST-T). As a coincidence on each clock, it can happen only on a set of arrangements with no interior point, wherever the light times change with the places. Corr. 11.

**5.4 The burden** is on RS's "every assignment equally valid; no observation singles one out" and on (F)'s premise that the onset waits for the light. Every registration through light is general relativity's reading too. That is agreement, never a result.

**5.5 The observations that decide** (none made, none on file; the derivation's search of `OBSERVATIONS_v0.1.md` and the catalog stands):
- DO-5 (iii)'s one-site lead and the triangle test, free of every synchronisation (TC-4).
- Corr. 12's lead at B between B's own registered collapse and the light from A's collapse: the light time in T_C (shared tick), or zero ((F)'s coincidence). This needs one clock and no synchronisation.
- The timing of correlated outcomes at separated sites, read at their sources for raw timings only.

---

## 6. The minimum-chain audit of the cards (the standing addition of 06:56 PST)

| Card | Verdict | Reason |
|---|---|---|
| SH-1 `extra_site_needs_room` | ONE-LINE (forcing half); its converse is the interval reading only | `add_le_add`/`linarith` on μ ≤ s − a_k and μ ≤ a_{k+1} − s gives every forcing claim (ST-3 (ii), question 8, R082's route (a)); the general exact condition is the sum of two passing sets (corr. 1), which is a definition |
| SH-2 `pairing_meets_whole_component` | ONE-LINE | `Setoid.eqvGen_le` on `Setoid.ker` (Mathlib, line 320); G2 |

---

## 7. Unfounded objections, each with the place that answers it (the standing addition of 00:13 PST)

The derivation's nine (section 13) each answer at the place named. Objection 9's answer takes corr. 11's two routes. Added from this check:

10. *"The shared tick rests on the UNTRACED ONE-SEQ, so R081 and R082 are not derived."* On the route through C2 they use no ONE-SEQ (1.2 (a); corr. 4, 5). ONE-SEQ carries S2 and the pace only.
11. *"Under (F) each body can wait for the other's light, so the synchronisation works under (F) too."* Not as one event (CLASS), nor at one moment of any time (EXIST-T). As a coincidence on each clock, only where every closed route's light time is a whole number of the period, a set with no interior point (5.3; V4, V5).
12. *"A gap of twice the least step always leaves room, so the minimum rarely forces anything."* The forced class is every gap below μ(k) + μ(k; D) in every packet, and larger outside the interval reading (R3b). Under NEAREST on own collapses, every gap is forced, displacement or not (R3c).
13. *"Two collapses at one reading of one clock are still two events."* Under AT-ONCE with EXIST-T, sites that coincide on one worldline coincide on every worldline both meet (1.3). CLASS names what the mathematics gives.

---

## 8. What is not yet understood (exact statements)

- **REG-MEET:** whether every collapse that meets a body (changes its odds or its shares) registers a configuration of that body. This is ONE-SEQ's whole UNTRACED content after registry 2.7 (1.2 (c)).
- Whether "does not interfere" in registry 2.7 is A4's threshold η < 1 (DERIVE-EPSILON-FLOOR, ledger C36).
- Which reading of NEAREST holds, on own collapses or on the joint sequence (NU-S2; F-2 gives what each reading gives).
- Whether every body met by others' collapses has, at each tick met, a packet with more than one frequency (F-1, on ONE-SEQ).
- NU-S3 to NU-S6 as the derivation states them.

---

## 9. For the author (plain words; told, not asked)

Your argument holds, and the check makes two parts of it stronger.

First, the shared tick as an event does not need the minimum at all. Every collapse that moves a density changes the odds of every other particle in the causal universe, apart from rare exceptions. So the same collapse events tick every clock, and the moment of a collapse is the Collapse's own, the same event for every observer. That much rests only on your word that every wave is nonzero in the causal universe and on the proved result about odds.

Second, the minimum time is what makes two particles' own collapses one event: your "sync'd collapse". When each particle collapses at its least step after its last, the two collapses are one event, whether or not the collapse moves the particle. In many packets this holds even when a particle waits much longer than twice its least step.

What the minimum needs is one step not yet on file: that a collapse which changes a particle's odds is one of that particle's own steps. Your new registry entry 2.7 now carries the other half, that the Collapse compares each wave with itself one step before and one step after.

Two places are narrower than the derivation said:
- A particle whose odds a given collapse leaves untouched does not share that tick. No chain of particles changes that.
- With three or more particles, "every collapse of either one changes both" is not enough on its own; every particle's collapses must change both.

Under general relativity's light-speed front your synchronised collapse cannot be one event, nor one moment of any time. It can only line up clock by clock in special arrangements where every round trip of light is a whole number of ticks, and moving a particle slightly breaks that. One clock at one particle decides: does its own collapse come before the light from the other particle's collapse, by the light time, or with it?

---

## 10. No watering down (physics item 9)

Narrowed, as the mathematics requires, and said here:
- **(i)** S1 between two bodies needs every collapsing body to meet both. For N ≥ 3, MEET between the two is not enough (corr. 2; S1a).
- **(ii)** A body in a class's exception set does not share that tick, and no chain ties it in (corr. 3; CH). CONN therefore holds class by class outside the exception sets (corr. 4).
- **(iii)** The 2μ converse of ST-3 holds in the interval reading only (corr. 1; R3b). The forced side is wider, so the author's result is not weakened.

The premise of general relativity that a weaker wording would assume: none. Each narrowing is a statement about our own classes.

Everything else is stronger or a clarity change: corr. 4 (no ONE-SEQ on C2's route), 5, 6, 7, 9, 11, 12.

## Files

- This report: `TR\docs\objects-framework\reviews\CHECK-SHARED-TICK.md`.
- Script: `TR\docs\objects-framework\reviews\scripts\check_shared_tick.py`.
- Output: `TR\docs\objects-framework\reviews\scripts\check_shared_tick_output.txt`.

Tokens used: about 215 000.
