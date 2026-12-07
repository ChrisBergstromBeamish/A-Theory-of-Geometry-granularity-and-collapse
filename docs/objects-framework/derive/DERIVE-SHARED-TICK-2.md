# DERIVE-SHARED-TICK-2 · `objects-framework` (homes `object-collapse` COL-10; the Collapse list's question 8; register rows R081 COL10, R082 CONN, R086 ISO-SYM, R089 TM3): one event of a joint configuration, its least step at every separation, and the shared tick, in the general case

**State: UNCHECKED. DONE for the independent check (template T2).** Written Sunday 6 December 2026, started 18:44 PST, script 18:50 to 18:58 PST, cards 18:59 PST, text 19:00 to 19:05 PST (by `date`). `check_words.py`: 0 in our own sentences (this file and both cards). `check_quotations.py` against `GR-Dec 3\chris_words\`: every quotation of the author found (msg_1478, msg_1479, msg_1480, msg_1466, msg_1460, msg_1381); the tool's other lines are quotations of files, catalog searches and the session's words, and splits at inner quotation marks, none of them the author's. THEORY_COMMON read; GR_PROMPT.md read (every duration is read on each member's own clock and converted by A3.2, the bridge and `moving_observer_reads`; general relativity's relativity of simultaneity and front are stated only as premises of the comparison side). Template T1 of `specs\THEORY_STEP_BRIEFS.md` with its three standing additions (the unfounded objections, section 13; the minimum-chain audit before any card, section 11; physics item 11's scope: no load-bearing number is computed here; every check is symbolic, exact, or exhaustive over a finite class; one corroboration line at 50 digits is marked and is not load bearing). Results SE-1 to SE-8, each for the whole class named with it (N members of any form, any arrangement, N clocks at any rates and in any motion, every observer). Script `scripts\shared_tick_2_checks.py` (sha256 `5343d179…25cc`) prints 31 lines, all True (`scripts\shared_tick_2_checks_output.txt`, sha256 `54b6ea3d…e498`). No Lean written; two cards proposed (JT-1, JT-2), saved in `TR\proof_cards\`. The first derivation, its check, every page, SPEC, register, list, registry and Lean file: unchanged. No sub-agent. Next: the independent check (T2), then the pre-proof gate on JT-1 and JT-2.

**Brief:** the project manager's message DERIVE-SHARED-TICK-2 (6 December 2026), template T1. **Read** (about 2 600 lines; large files by headings and the named parts): `PHYSICS_RULES.md`, `GR_PROMPT.md`, `specs\THEORY_STEP_BRIEFS.md` whole, `specs\THEORY_COMMON.md` whole, `specs\PRE_PROOF_GATE.md` whole; `derive\DERIVE-SHARED-TICK.md` whole as it stands at 18:45 PST (its fix round has applied the check's corrections, marked [Fix n]); `reviews\CHECK-SHARED-TICK.md` whole; the registry `THINGS_THAT_JUST_ARE.md` v0.9 whole; `Pairing.lean` lines 1 to 110 and 186 to 310 (`Packet`, `pairing`, `canonical_pairing`, `chord_bound`, `phase_estimate`, `spatial_phase`, `admission_gap`, `packet_step`, `common_frequency`, `pure_time`, `rescaled_comparison`); `LeastStep.lean` lines 1 to 70 and its theorem list; `gr-doc5-at-once\derive\DERIVE-ONSET.md` (results table, section 12); `object-collapse\derive\DERIVE-C2.md` (JOINT's rows); the author's msg_1466, msg_1477, msg_1478, msg_1479, msg_1480, msg_1460 whole; the Collapse candidate's COL-10 and TM-3 lines; `proof_cards\R081_extra_site_needs_room.md` (the card's form). Catalog (THEORY_COMMON 2a), three searches: `Catalog: searched "one assembled wave of several bodies tested by the collapse joint configuration step"; nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:1012, MSG:1095`; `Catalog: searched "collapse is one event at every site at once across separated bodies"; nearest: OBJ:COLLAPSE:TM-3, OBJ:COLLAPSE:COL-10, DER:objects-framework/DERIVE-T:h7b3700cd`; `Catalog: searched "pairing of a joint wave of two bodies product or sum of modal families"; nearest: DER:force-electrostatic-overlap/DERIVE-LOCAL-FACTOR:LF-6, MSG:903, OBJ:GRANULARITY:GRN-U`. None of them holds the joint step or its floor. Not opened: the first paper, any Downloads folder.

---

## 0. The question, the author's words, what is on file

**Where it stands.** The first derivation (DERIVE-SHARED-TICK) and its check found that the author's route (msg_1466) needs ONE-SEQ, whose UNTRACED content after registry 2.7 is REG-MEET ("every collapse that meets a body (changes its odds or its shares) registers a configuration of that body"). The author then wrote msg_1478. The session answered that on his logic the shared tick does not follow from the minimum time, and that the joint configuration does not rescue it "because the least step is a distance in space and time combined (distance plus C times time), and two separated bodies are already farther apart in space than that floor" (the first derivation's 5.4, ST-1a).

**The author's words** (each a HINT: it says where to look; the mathematics carries the result; archived word for word in `GR-Dec 3\chris_words\`):

- The author (6 December 2026, msg_1478, after the session's paragraph on what is on file): "It's not a step of B becaue B didn't do it, A did it."
- The author (6 December 2026, msg_1479): "What if it's one event? That feels to me."
- The author (6 December 2026, msg_1480, quoting the session's sentence on the distance): "It wouldn't matter how far apart they are. Like forces, this happens instantaneously."
- The author (6 December 2026, msg_1466): "Yeah, this is important actually. We already showed that there is a minimum time. Now, imagine that two objects collapse at different intervals, but both at the minimum time from the last collapse. If the clock isn't sync'd, there would be a interval less then the minimum time. So, two particles need to have a sync'd collapse. Then, we can use the transitive argument to show that all clocks in the causual boundary share the same clock tick. It's pretty incredible actually."
- The author (6 December 2026, msg_1460): "yes, at least in the causal universe. There might be some points where it crosses zero, but that's just natural with a wave. So, yes, it's non zero everywhere in the causal universe.  This is what makes it so that there are no two truly independent events in the causal universe."
- The author (5 December 2026, msg_1381): "The first thing to note is that every particle has an overlap with every other particle within the causal boundary (this includes in the past and future). That's what makes them all connected - they literally are connected in m3,1."

**His setup, kept** (PREMISE_RULE item 10): a collapse of A and a collapse of B are ONE event (msg_1479); B does not take a step of its own when A collapses (msg_1478); how far apart A and B are does not matter (msg_1480); the effect is at once, as for forces (msg_1480); two objects that each collapse at the minimum time from the last collapse, at different intervals, would leave an interval below the minimum, so their collapse is synchronised (msg_1466); the transitive argument carries it to every clock in the causal boundary (msg_1466). Section 5 writes "one event" as a premise for N members; sections 6 to 9 derive what it carries.

**On file and built on** (cited, not restated as new): the definitions and theorems of `Pairing.lean` and `LeastStep.lean` (section 6.1); registry 2.2 (NEAREST; "A step is the move of the whole wave configuration between two successive collapses"), 2.6 (A8), 2.7 ("It compares a wave with itself one step before and one step after"); A3.2, A3.4, the bridge, `moving_observer_reads` (GR_PROMPT §4); DERIVE-ONSET DO-1 ("s_j = T₀, for every site j, whatever its distance from i and whatever the clock rates between them") and DO-4 (b); the first derivation's objects (its section 2: events, bodies, classes, sites, S1, S2, T_C, ρ_i, T_A, D_ab), CLASS, EXIST-T, C2, MEET, ST-3's structure, ST-7 (a) and C10; the check's corrections 2, 3 and 11 and its findings F-1, F-2; DERIVE-T's `offsets_free_between_unreached_groups`; DERIVE-C2's JOINT (`Joint.lean`, UNTRACED); row C28 of `LEDGER_COLLAPSE.md` ("whether each whole is tested on its own or one assembled wave is tested", NOT YET UNDERSTOOD).

---

## 1. The results

| | General statement (class) | Carrier | Rests on |
|---|---|---|---|
| SE-1 | **One event, as a premise.** ONE-EVENT = OE-1 (the collapse is one event: one moment, its sites at every member of the overlap set at once, the same events for every observer) and OE-2 (the events whose collapsing sets meet an overlap set U are the successive configurations of ONE sequence of U's joint configuration J_U, to which registry 2.7's comparison and 2.2's least step apply with J_U's packet). OE-1 is on file. OE-2 is new: it differs from ONE-SEQ and REG-MEET in what the event is a step of (J_U, not B), in which packet's floor applies (J_U's, not B's), and it keeps msg_1478 (B takes no step of its own; B takes part in J_U's event). It needs no REG-MEET and no MEET. A member exists that meets OE-2 where ONE-SEQ with MEET cannot hold (a member with one frequency: K12). | definitions; K12 (exact) | OE-1: A3.4, DO-1, DO-4 (b), CLASS, EXIST-T; OE-2: UNTRACED, HINT msg_1479, msg_1480 |
| SE-2 | **The step is the move of the configuration, never the distance between its parts.** In registry 2.2 and in `Pass` (the A3 translate, `canonical_pairing`), the step (x, t) is the translation that carries the old configuration onto the new. Where a part of the configuration sits enters only the phase of each of its coefficients; no share, no energy, no pairing and no passing set reads it (K1, every placement, every x and t). So the first derivation's ST-1a reads the distance between the two sites as the step's x, which no step of the definitions is; its arithmetic stands for that reading, and the reading describes no step of the definitions. | `canonical_pairing`, `Pass`'s definition; K1; card JT-1 | mathematics on the definitions |
| SE-3 | **The joint floor, at every separation.** For every finite overlap set U, in the two compositions J+ (the members' modal families side by side) and J× (the product, JOINT's form), on OE-1 and OE-2: every passing step of J_U obeys 1 − η ≤ Σ_{l∉M} c_l ω̄_l\|Δτ_l\| + Σ_{l∈M} c_l δ_l (M the members the later event displaces; c_l = Q_l/Q_U in J+, 1 in J×; ω̄_l = E_l/Q_l; Δτ_l member l's own clock reading of the step; δ_l = 2, or on CB-INSIDE min{2, ω̄_l(‖x_l‖/C + \|Δτ_l\|)}). With no member displaced: Σ_l c_l ω̄_l\|Δτ_l\| ≥ 1 − η > 0. In J+, wherever the displaced members hold a share W_M < (1 − η)/2 of the joint action, a time floor survives: Σ_{l∉M} c_l ω̄_l\|Δτ_l\| ≥ 1 − η − 2W_M > 0. No term holds the distance between members. In J∪ (one mode space, coefficients added) the separation enters only through the members' overlap on common modes, and \|t\| ≥ (1 − η)/Ω_U at every separation. | `phase_estimate`, `spatial_phase`, `admission_gap`, `pure_time` (on file), the triangle inequality; K2 to K6, K13; card JT-2 | OE-1, OE-2; the composition (row C28: not yet understood, so each form is stated); A4, A7 (UNTRACED) as the threshold; CB-INSIDE (UNTRACED) for displaced members only |
| SE-4 | **One time part: the durations tick by tick.** On OE-2 in the Lean's form (one time part per step of J_U, in the units of one observer O on a platform, each member's frequencies read by O through A3.2), on still platforms: Δτ_l(k) = (f_l/f_O)·t_k at every step k, for every member whose occupied frequencies have no common period; Δτ_l(k) = (f_l/f_O)t_k + n_l P_l (n_l whole) for a member of common period P_l. So the shared durations are tick by tick in the ratio of the clock rates: the condition of SYM's shared-tick form (the first derivation's C6), derived, with no SYM hypothesis. In motion f_l/γ_l in place of f_l. | phase equality; A3.2; K7 | OE-1, OE-2 (one-time form); A3.2, M-4 (DERIVED) |
| SE-5 | **Offsets are forbidden; one tick for every member.** On OE-1, OE-2 and 2.7 on J_U: (a) every two successive events of U are at least SE-3's floor apart, so every offset between a collapse of one member and the next collapse of any member below that floor is forbidden, at every separation; (b) two collapses at one moment pass only where Σ_{l∈M} c_l δ_l ≥ 1 − η (in J+ only where 2W_M ≥ 1 − η); below that they are one configuration of J_U: one event, whose collapsing set holds both (the author's "sync'd collapse"); (c) every member of U reads the one sequence of events on its own clock: S1 for every member, N ≥ 3 with no MEET condition, a member in a class's exception set included. | SE-3; K13; the definitions | OE-1, OE-2; registry 2.7 on J_U |
| SE-6 | **The author's case, and what is not forced.** On NEAREST read on J_U, two collapses each at the least joint step after the last event of U are at one moment, one event under SE-5 (b): his "same clock tick". S2 (A's and B's own collapses the same events) is not forced: A and B on alternate events, every step at the floor, is a member (K9; the check's F-2). With each own gap at the member's own least step μ_l: S2 forced wherever μ_A < μ_U(0) + μ_U(X); in J+ for members of one spectrum and one clock rate always (μ_U = μ_l); in J× μ_U ≤ min μ_l, and for N identical two-mode members at η = 1/2 forced for N ≤ 4 and not for N ≥ 5 (K14, exact). The shared tick's lower bound: J+ (1 − η)/(the mean of the members' converted mean frequencies, each with its share of the action), the same for every N of equal members; J× (1 − η)/Σ_l (f_l/f_O)ω̄_l, one Nth of one member's for N equal members (K10); in J× the floor itself is at most min μ_l and, for N identical members of the K14 packet, arccos(2^(−1/N)), which goes to zero as N grows. | SE-3, SE-5; K9, K10, K14 | as SE-5; NEAREST (registry 2.2) |
| SE-7 | **Transitivity and the causal boundary.** On OE-2 for the overlap-connected set, one sequence on the whole set: the author's transitive argument is built in. Read pairwise (OE-2 on each overlapping pair only), the one sequence does not pass along a chain (K8: A–B, B–C overlap, A–C not; both pair floors met; A and C one tenth of the floor apart). With C2 (every two bodies of one causal universe overlap directly), every pair is a pair of the reading and the member is excluded (K8): within one causal universe every two collapses are at one moment or at least the smaller pair floor apart. The set that ticks together is a property of the waves, not of an observer; across groups that no overlap chain joins, the offsets stay free. | K8 (exact); `offsets_free_between_unreached_groups` | OE-1, OE-2; C2 (the author's word) |
| SE-8 | **General relativity's premise.** One event at once departs from the relativity of simultaneity (RS) at exactly one step: RS merges every family's moments into one description with no moment across places singled out, and OE-1 singles out the events' own moments; OE-2 needs one time part per step of a configuration spread over separated places, which RS gives only family by family. Under RS the separation enters, and only there: a family's reading of the offset between A's collapse and B's ranges over a stretch of length f_A(D_AB + D_BA) on A's clock, which grows with the separation and exceeds the floor once the separation passes C·μ/2 (K11). Under the front (F) no collapse of two separated bodies is one event (the first derivation's ST-7 (d) with the check's corr. 11). The burden is on RS and (F); clocked onsets at separated sites decide (DO-4, DO-5), and so does the timing of collapses of overlapping bodies, taken to T_C on one clock. | the first derivation's ST-7 (a), C10; DO-4; K11 | RS, (F): IMPORT, comparison side |

Proofs reported under the gate (G8): N = 2 new general statements proposed as cards after the minimum-chain audit (JT-1 `placement_keeps_pairing`, JT-2 `joint_pure_time_floor`; section 11), S = 0, W = 0, T = 0, no thought experiment. The members K8, K9, K12, K14 are members of general classes that decide general statements (a counterexample or a witness), not worked examples.

---

## 2. The objects (DEFINITION; additions to the first derivation's section 2)

- **Overlap set.** A finite set U of bodies (members l ∈ U, N = \|U\| any number) whose waves overlap in M3,1, or are joined by a chain of overlaps (overlap-connected). C2 (msg_1460, msg_1381) puts every two bodies of one causal universe in one overlap set directly.
- **The joint configuration J_U.** The configuration of every member's wave together. Each member l has its own packet P_l (`Packet` of `Pairing.lean`: coefficients b_j, wavenumbers k_j, frequencies ω_j ≥ 0, in member l's own units), its action Q_l, its energy E_l, its mean frequency ω̄_l := E_l/Q_l. Q_U := Σ_l Q_l.
- **The events of U.** E_U := the collapse events whose collapsing set meets U (S(κ) ∩ U ≠ ∅), in the order of their moments.
- **A step of J_U.** Between two successive events of U: for each member l, its displacement x_l (the move of its configuration's centre made at the later event, on its own rulers; zero unless that event shifts its centre) and its reading Δτ_l (member l's own clock between its sites of the two events). M := {l : x_l ≠ 0}; W_M := Σ_{l∈M} Q_l/Q_U.
- **The joint comparison p_U** (registry 2.7's comparison of J_U with itself one step before), in three compositions, one for each reading of row C28:
  - **J+** (each whole kept, side by side): the packet whose modal family is the members' families side by side (a `Packet` on the sum of the members' mode measures). Its pairing is the mean of the members' pairings, each with its share of the joint action: p_U = Σ_l (Q_l/Q_U) p_l(x_l, Δτ_l) (K2).
  - **J×** (one assembled wave, product): the joint wave of DERIVE-C2's JOINT (`Joint.lean`, UNTRACED): modes (j_1, …, j_N), coefficient the product, wavenumber and frequency the sums. Its pairing is the product p_U = Π_l p_l(x_l, Δτ_l) (K3); for an entangled joint wave the joint mean frequency is the sum of the members' marginal mean frequencies (K3).
  - **J∪** (one mode space, coefficients added): b_j = Σ_l c^l_j e^{−i⟨k_j, a_l⟩}, a_l where member l sits.
  - c_l := Q_l/Q_U in J+, 1 in J×.
- **The joint floor.** μ_U(X) := inf{t ≥ 0 : the step with displacements X and time part t passes}; μ_U(0) the pure-time joint floor.

---

## 3. Premise table

| Id | Premise | Label | Used in |
|---|---|---|---|
| OE-1 | The collapse is one event: one moment; its onset at every site of every member of U at that moment, at once; the same events for every observer | A3.4 (the author's axiom: every change acts at once); DO-1 (DERIVED on Document 5's hypotheses: the onset of every quantity the arrangement sets at the moment is at T₀ "whatever its distance"); DO-4 (b) (DERIVED); CLASS (DEFINITION), extended to every member of U; EXIST-T (AXIOM as read, DERIVE-T). His "Like forces, this happens instantaneously" (msg_1480) points here: HINT, carried by A3.4 and DO-1 | SE-1, SE-3 (the readings Δτ_l are one number each), SE-5, SE-8 |
| OE-2 | The events of U are the successive configurations of ONE sequence of J_U; registry 2.7's comparison and 2.2's NEAREST and SUCC-OPT apply to it with J_U's packet; J_U's configuration at an event holds every member's configuration at the event's moment. Read on the overlap-connected set (the pairwise reading is weaker: SE-7). One-time form: each step has one time part in one observer's units (the Lean's `cfg : ℕ → Space × ℝ`) | UNTRACED; HINT msg_1479, msg_1480; the joint reading of registry 2.2's "the whole wave configuration" and of 2.7's "a wave" (row C28's assembled reading) | SE-1, SE-3 to SE-7 |
| COMP | Which composition J_U's comparison takes: J+, J× or J∪ | NOT YET UNDERSTOOD (row C28: OPT-JOINT, FIBRE-ASSEMBLY); J×'s form is JOINT (UNTRACED, DERIVE-C2); every result is stated for each form | SE-3, SE-5, SE-6 |
| PAIR | `Packet`, `pairing`, `canonical_pairing` (the A3 translate), `phase_estimate`, `spatial_phase`, `admission_gap`, `packet_step`, `pure_time`, `common_frequency` | DERIVED (mathematics, `Pairing.lean`, on file) | SE-2, SE-3 |
| A4, A7 | Passing: \|p\| ≤ η, with η ≤ η_max < 1 | UNTRACED (A4 weighed in DERIVE-EPSILON-FLOOR; registry 2.7's note) | SE-3 to SE-6 |
| CB-INSIDE | Every mode of a member read inside or on the observer's causal boundary, \|k\| ≤ ω/C | UNTRACED (`ReadInside`) | SE-3's δ_l for displaced members only; never in a pure-time step |
| 2.6 on J_U | A passing next step of J_U exists wherever the Collapse acts | registry 2.6 (just is) read on J_U through OE-2; in J× it follows from 2.6 on any one member (Pass_l ⊆ Pass_U) | SE-6 (the least is attained) |
| NEAREST | The collapse takes the least passing step | AXIOM, registry 2.2 | SE-6 |
| C2 | Every two bodies of one causal universe overlap | the author's word (msg_1460, msg_1381); JUST IS candidate (row C26) | SE-7 |
| MEET | A collapse of A changes B's odds (OC-1) | DERIVED on the odds' premises (UNTRACED) | not used by SE-1 to SE-8; cited in section 5.2 |
| A3.2, BR, M-4 | Readings convert by f; the bridge; an observer in motion reads at f/γ | DERIVED (GR_PROMPT §4) | SE-3's platform form, SE-4 |
| SR-P | Special relativity at a place (each family's own moments) | IMPORT, reduced (DERIVE-T's row) | SE-8 (the stretch) only |
| RS, (F) | The relativity of simultaneity; the front at the speed of light | IMPORT, comparison side (DERIVE-ONSET section 12, in its words); never a premise of ours | SE-8 |

General relativity: no statement or formula of it is a premise. The first paper appears nowhere. ONE-SEQ and REG-MEET are not used by any result here.

## 4. Law list

| Law | Label | What rests on it | Criterion |
|---|---|---|---|
| OE-2 | UNTRACED | SE-1, SE-3 to SE-7 | to the author: told (section 15), with what the mathematics gives with it and without it |
| COMP | NOT YET UNDERSTOOD | the size of the tick (SE-6 (c)), whether S2 is forced (SE-6), J+'s surviving floor (SE-3) | each form stated; nothing chosen |
| OE-1 | A3.4 (axiom), DO-1, DO-4 (b) (DERIVED), CLASS (DEFINITION), EXIST-T (AXIOM as read) | SE-1, SE-3, SE-5, SE-8 | 1 |
| A4, A7, CB-INSIDE | UNTRACED | the threshold; CB-INSIDE only for displaced members | as on file |
| NEAREST | AXIOM (registry 2.2) | SE-6 (a), the author's case | the author's |
| C2 | the author's word | SE-7 | the author's (question 7, msg_1460) |
| A3.2, BR, M-4 | DERIVED | SE-3's platform form, SE-4 | 1 |
| SR-P | IMPORT, reduced | SE-8's stretch | listed |
| RS, (F) | IMPORT, comparison side | the premises under test in SE-8 | never premises of ours |

Unreviewed laws and imports the results rest on: OE-2 (UNTRACED), COMP (not yet understood; each form stated), A4, A7 (UNTRACED), CB-INSIDE (UNTRACED, displaced members only), EXIST-T (AXIOM as read), SR-P (IMPORT reduced; SE-8 only). SE-2 is mathematics on the definitions and rests on none of them.

---

## 5. Step 1: one event

### 5.1 The premise

**ONE-EVENT = OE-1 and OE-2** (section 3).

- **OE-1 is on file.** A3.4 says every change acts at once. DO-1 derives that the onset of every quantity the arrangement sets at the moment is at T₀, the change's moment, at every site, "whatever its distance from i and whatever the clock rates between them" (DERIVE-ONSET 6 (a)). DO-4 (b) adds that every observer at j reads the onset at its reading of the one event at T₀. His msg_1480, "Like forces, this happens instantaneously", is this: a collapse moves a member's density centre, what acts on every other member is the offset of the density centres, and DO-1 puts its onset at the collapse's moment at every separation. The class of the first derivation (one site per body met) is extended to every member of U by EXIST-T: a time whose moments are the classes has the event's moment on every member's worldline.
- **OE-2 is new.** It says what the event is a step OF: the joint configuration J_U, whose sequence of events is E_U. Registry 2.2 already speaks of "the move of the whole wave configuration between two successive collapses" and does not say which waves "the whole" holds (the first derivation's 5.1); OE-2 reads it as J_U. Registry 2.7 compares "a wave with itself one step before and one step after"; OE-2 reads "a wave" as J_U as well as each member's own.

### 5.2 How it differs from ONE-SEQ and REG-MEET, and how it sits with msg_1478

| | ONE-SEQ with REG-MEET (first derivation, check 1.2 (c)) | ONE-EVENT (OE-1 with OE-2) |
|---|---|---|
| A's collapse is a step of | B's own sequence S_B | J_U's sequence E_U; not of B's own sequence |
| What must change at the event for it to be registered | B's configuration (REG-MEET: "registers a configuration of that body"), although on Route W B's wave is unchanged (DERIVE-C2 R5) | J_U's configuration; it changes because A's part changes (A ∈ S(κ)); nothing at B need change |
| Whose packet's floor applies | B's own, μ_B | J_U's, μ_U (SE-3) |
| On whose clock | B's | every member's own, Δτ_l, one step for all (OE-1) |
| Needs MEET (A's collapse changes B's odds) | yes | no: membership in U |
| Needs every met body to have more than one frequency (the check's F-1) | yes | no: a member with one frequency takes part in a passing pure-time step of J_U (K12: A with modes 0 and 2, B with mode 1, equal action, J+, t = π: p_U = 0 exactly, while B alone has \|p_B\| = 1 at every t) |
| msg_1478, "It's not a step of B becaue B didn't do it, A did it." | stands against it | kept: B takes no step of its own; B takes part in one event of the configuration A and B make together, and A did it |

Neither premise gives the other. ONE-SEQ speaks of B's sequence and says nothing of J_U's; OE-2 speaks of J_U's and leaves B's own sequence as its own collapses (2.7 read on B's own wave stays as it is). The K12 member meets OE-2 and fails ONE-SEQ with MEET at B (B's own packet has no pure-time passing step: `common_frequency`).

### 5.3 OE-2 against the registry (secondary axioms: consistency)

- 2.1 (how the collapse works is out of scope): OE-2 says which configuration a step compares; it says nothing of how the Collapse selects members or outcomes.
- 2.2, 2.7: OE-2 is one reading of their words ("the whole wave configuration", "a wave").
- 2.3 (all times): untouched.
- 2.4 (the collapse that changes one part's energy alone): OE-2 does not say the event changes more than one member; it says the step belongs to J_U.
- 2.5 (each internal space separately): J_U joins bodies within one space's block (M3,1, where the overlap is, msg_1381); it joins no two spaces.
- 2.6 (a next step exists): read on J_U; in J× it follows from 2.6 on any member, since \|p_U\| ≤ \|p_l\| gives Pass_l ⊆ Pass_U.
- A member meeting OE-2 with every entry: J+ of N identical members with the K14 packet (modes 0 and 2, equal shares) at η = 1/2, all collapsing together at every event, each step π/3. The joint pairing equals each member's (K14), so every joint step and every own step is the least passing step (\|cos(π/3)\| = 1/2): 2.2, 2.6 and 2.7 hold on J_U and on every member's own wave. No entry is against OE-2. No alert.

**State of step 1:** ONE-EVENT stated and labelled; OE-1 on file (A3.4, DO-1, DO-4 (b), CLASS, EXIST-T); OE-2 UNTRACED (HINT msg_1479, msg_1480); it keeps msg_1478 and needs neither REG-MEET nor MEET.

---

## 6. Step 2: the least step of a joint configuration, re-read

### 6.1 What x is, on the definitions

- Registry 2.2: "A step is the move of the whole wave configuration between two successive collapses."
- `LeastStep.lean`, `Pass`'s docstring: "the steps `(x, t)` whose translate (A3, `canonical_pairing`) A4 distinguishes from the old configuration".
- `canonical_pairing` (`Pairing.lean`): the next configuration's coefficients are `next j = P.b j * phasor (P.phase x t j)`: the old configuration translated by x in space and t in time, mode by mode.
- `pairing x t = ∫ share j • phasor (phase x t j)`, with `share j = ‖b j‖²/Q`.

So x is the displacement of the configuration as a whole: what the step moves it by. It is not the distance between the places where the configuration's parts sit. Those places are in the configuration: a part placed at a has coefficients c_j e^{−i⟨k_j, a⟩}. That phase has size one, so it changes no share, no Q, no E, no pairing and no passing set, for every placement, every x and every t (**SE-2**; K1, symbolic, three modes in three dimensions; card JT-1).

**The first derivation's ST-1a, re-read.** ST-1a takes "the interval between A's collapse at a and B's collapse at b as one step of a joint configuration" with ‖x‖ the distance between the sites. Its arithmetic stands: d = ‖x‖ + C\|t\| ≥ ‖x‖. Its x is not the x of 2.2 or of `Pass`. A step of J_U from A's collapse to B's moves J_U by the members' displacements x_l (zero for a collapse that moves no centre), whatever the distance between A and B. So ST-1a describes no step of the definitions, and the sentence the author quoted in msg_1480 ("Two separated bodies are already farther apart in space than that floor, so it never forces their timing to line up") rests on that reading. On the definitions, his "It wouldn't matter how far apart they are" holds.

### 6.2 The floor between two successive events of J_U (SE-3)

Take two successive events of U, at moments T < T′ (one each, OE-1), and the step of J_U between them (OE-2): member l is displaced by x_l and its own clock reads Δτ_l. Each Δτ_l is one number because each event has one site on member l's worldline (OE-1). The step passes when \|p_U\| ≤ η < 1 (A4, A7).

1. `admission_gap`'s inequality: 1 − η ≤ \|1 − p_U\|.
2. J+: 1 − p_U = Σ_l c_l(1 − p_l), with c_l = Q_l/Q_U and Σ c_l = 1 (K4). J×: \|1 − Π_l p_l\| ≤ Σ_l \|1 − p_l\|, from 1 − ab = (1 − a) + a(1 − b) and \|p_l\| ≤ 1 (K4). So in both, 1 − η ≤ Σ_l c_l \|1 − p_l\|.
3. A member not displaced: `phase_estimate` with x = 0 and the phase bound of `pure_time` (\|ω_j Δτ_l\| ≤ ω_j\|Δτ_l\|) gives \|1 − p_l(0, Δτ_l)\| ≤ ω̄_l\|Δτ_l\|.
4. A displaced member: \|1 − p_l\| ≤ 2; on CB-INSIDE, `spatial_phase` with `phase_estimate` gives \|1 − p_l\| ≤ ω̄_l(‖x_l‖/C + \|Δτ_l\|). Call the smaller bound δ_l.

So, for every finite U, every arrangement, every clock rate and motion:

- **(a)** 1 − η ≤ Σ_{l∉M} c_l ω̄_l\|Δτ_l\| + Σ_{l∈M} c_l δ_l.
- **(b) Pure time** (no member displaced): Σ_l c_l ω̄_l\|Δτ_l\| ≥ 1 − η > 0. In the one-time form on still platforms (6.3), read by an observer O on a platform: \|t\| ≥ (1 − η)/Σ_l c_l (f_l/f_O) ω̄_l, and member l's clock reads f_l/f_O times that.
- **(c) J+ with few members displaced:** \|1 − p_U\| ≤ 2W_M + Σ_{l∉M} c_l ω̄_l\|Δτ_l\|, so wherever 2W_M < 1 − η a time floor survives at every displacement: Σ_{l∉M} c_l ω̄_l\|Δτ_l\| ≥ 1 − η − 2W_M > 0. In J× no such statement holds: one member's pure-space passing step makes the joint step pass at zero time (\|p_U\| ≤ \|p_l\|).
- **(d) The separation.** No term of (a) to (c) holds the distance between members. Each term is one member's own: its share of the joint action, its mean frequency, its own displacement, its own clock's reading. So the floor is the same at every separation (in J+ and J× the passing set itself is, by SE-2). In J∪ the share of a mode common to two members holds the cross term 2c^A c^B cos(k(a_A − a_B)) (K6): the separation enters through the members' overlap on common modes, which is the overlap msg_1381 speaks of, and never as a length of the step; `pure_time` on the one packet gives \|t\| ≥ (1 − η)Q_U/E_U, and, where the members' occupied frequencies have a largest value Ω_U (a top frequency: NOT FIXED on file, DERIVE-C2), E_U/Q_U ≤ Ω_U, so \|t\| ≥ (1 − η)/Ω_U at every separation.

K5 corroborates (a) to (c) on 3 000 members at 50 digits (CORROBORATION, not load bearing; passing members: 1 301 in J+, 1 144 in J×, 1 410 with a displaced member). Card JT-2 carries (a) to (c) as mathematics.

**Where "at once" is load bearing.** The floor is a bound on the readings Δτ_l. With OE-1 each is the reading between two definite sites. Without it the site of an event on a member's worldline is a stretch whose length grows with the separation (SE-8), and the floor has no definite interval to act on. So the separation does not enter the floor; it enters only where "at once" is given up.

### 6.3 One time part per step: the durations tick by tick (SE-4)

The Lean's sequence `cfg : ℕ → Space × ℝ` gives each configuration one time coordinate. On OE-2 in that form, the step of J_U has one time part t, in the units of one observer O on a platform. O reads member l's frequencies as (f_l/f_O)ω_j (A3.2). The configuration at the later event holds member l's wave at its own site of that event (OE-2), whose phases have advanced by ω_j Δτ_l. The two are one configuration, so ω_j(Δτ_l − (f_l/f_O)t) is a whole number of turns for every occupied frequency ω_j of member l.

- A member with two occupied frequencies of irrational ratio, or a spread of frequencies, has no common period (K7), so Δτ_l = (f_l/f_O)t.
- A member of common period P_l: Δτ_l = (f_l/f_O)t + n_l P_l, n_l whole.

So on still platforms the shared durations Δτ_l(k) are, step by step, (f_l/f_O)t_k: in the ratio of the clock rates at every tick (K7). That is the first derivation's C6 condition for SYM's shared-tick form, derived here on OE-2 with no SYM hypothesis. In motion, f_l/γ_l in place of f_l (`moving_observer_reads`). Without the one-time form (each member's own reading free), SE-3 stands and the tick-by-tick part is not given.

One consequence for the first derivation's ALERT (ST-5 (iii), ONE-CLASS): on OE-2's one-time form, NEAREST read on J_U gives each member a shared step of (f_l/f_O) times one number. That is the first derivation's second reading of the HINT msg_1384 (F one number in one observer's units, converted to each clock by its rate). It is not ONE-CLASS. NEAREST read on J_U carries no condition between members.

**State of step 2:** DERIVED. The step's x is the move of the configuration. The separation enters no floor (SE-2, SE-3), on OE-1 and OE-2 and for each composition. The durations are tick by tick in the ratio of the clock rates on the one-time form (SE-4).

---

## 7. Step 3: synchronisation (SE-5, SE-6)

### 7.1 Offsets are forbidden at every separation

On OE-1, OE-2 and registry 2.7 on J_U, every step of J_U passes. Take a collapse of member A at T and the next event of U, a collapse of member B at T′ = T + δ.

- **(a)** If the event at T′ displaces no member, SE-3 (b) gives Σ_l c_l ω̄_l Δτ_l ≥ 1 − η: δ is at least the pure-time joint floor μ_U(0) > 0; in T_C, with Δτ_l = ρ̄_l δ (ρ̄_l member l's mean rate over the step), δ ≥ (1 − η)/Σ_l c_l ω̄_l ρ̄_l. In J+ the same holds, with 1 − η − 2W_M, wherever the displaced members hold a share below (1 − η)/2. So **every offset 0 < δ < μ_U(·) between collapses of overlapping members is forbidden, whatever their separation.**
- **(b) One moment, one event.** At δ = 0 every Δτ_l = 0. The step passes only if Σ_{l∈M} c_l δ_l ≥ 1 − η. In J+ that needs 2W_M ≥ 1 − η (K13: 1 − p_U = W_M(1 − p_d) at zero time). In J× on CB-INSIDE it needs Σ_{l∈M} ω̄_l‖x_l‖/C ≥ 1 − η. Below that, the two collapses are not two successive configurations of J_U: they are one configuration, one event, whose collapsing set holds A and B (CLASS). **That is the author's "sync'd collapse"**, at every separation.
- **(c) One tick for every member.** The events of U form one sequence of moments, each successive pair at least the floor apart at its displacements. Every member reads that one sequence on its own clock, at its own site of each event (OE-1, OE-2): S1 for every member of U.
  - **N ≥ 3.** The check's S1a member (a third body's collapse meets A and not B) is not in this class: under OE-2 that collapse is an event of U whether or not it changes A's or B's odds. The check's correction 2 ("S1 between A and B holds when every body that collapses meets both A and B") is the statement without OE-2; on OE-2, membership in U replaces it.
  - **Bodies a collapse leaves unchanged.** A member in a class's exception set (its odds unchanged by that collapse) still has the event's moment on its worldline. Its configuration at that moment is part of J_U's configuration at the event (OE-2), and its reading Δτ_l enters the floor. The check's correction 3 ("A body in a class's exception set does not share that class's tick") is the statement without OE-2; on OE-2 that body shares the tick.

### 7.2 The author's case, and what the floor does not force

- **(a) NEAREST read on J_U.** Each event is at the least joint step after the last event of U. Two collapses each "at the minimum time from the last collapse", the last of U, are at one moment, and by 7.1 (b) one event. Every collapse of every member lies on the one sequence: his "all clocks … share the same clock tick". For a joint packet the same at every tick (an arrangement still apart from the changes), the sequence is equally spaced in T_C.
- **(b) S2 is not forced by the joint floor.** A at even and B at odd events, every step at the floor, meets OE-1, OE-2, 2.7 and NEAREST on J_U (K9; the check's F-2). The members' own collapses are then distinct events on one tick. So the floor forces one tick (S1, one sequence of moments), and it forces one event (S2) only where 7.2 (c) holds. Which member's wave changes at each event is how the Collapse selects: out of scope (registry 2.1, msg_955).
- **(c) Own gaps at the own least step.** Add the reading of 2.7 on each member's own wave, with each own gap at the member's own least step μ_A (NEAREST read on own collapses). Another member's collapse strictly inside A's own gap g splits it into two passing joint steps, so g ≥ μ_U(0) + μ_U(X) (at least 2μ_U(0) when the later event displaces nothing: the first derivation's ST-3 (i) with μ_U in place of μ_A; card SH-1 with μ := μ_U, by substitution). S2 is forced wherever μ_A < μ_U(0) + μ_U(X).
  - J+, members of one spectrum and one clock rate: p_U = p_l, μ_U = μ_l, forced (K14).
  - J×: \|p_U\| ≤ \|p_l\| gives μ_U ≤ min_l μ_l. For N identical members with modes 0 and 2 at η = 1/2 (own least step π/3), the gap π/3 has room exactly when (√3/2)^N ≤ 1/2, that is (3/4)^N ≤ 1/4: forced for N ≤ 4, room for N ≥ 5 (K14, exact). In a causal universe of many members, S2 is not forced in J×.
- **(d) The size of the shared tick** (on still platforms, one-time form):
  - J+: μ_U(0) ≥ (1 − η)/Σ_l (Q_l/Q_U)(f_l/f_O)ω̄_l. This is the mean of the members' converted mean frequencies, each taken with its share of the joint action; for N equal members it does not depend on N (K10).
  - J×: μ_U(0) ≥ (1 − η)/Σ_l (f_l/f_O)ω̄_l, one Nth of one member's bound for N equal members (K10). The floor itself is at most min_l μ_l (Pass_l ⊆ Pass_U); for N identical members of the K14 packet at η = 1/2 it is arccos(2^(−1/N)), which goes to zero as N grows.
  - Which form holds is row C28 (not yet understood). Neither depends on any separation.

**State of step 3:** DERIVED on OE-1, OE-2 and 2.7 on J_U. Offsets below the joint floor are forbidden at every separation. At one moment below the zero-time threshold two collapses are one event. Every member of U shares one tick: N ≥ 3 and exception members included, stronger than the first derivation after its check. S2 is forced only where 7.2 (c) holds (a counterexample otherwise: K9). The tick's size depends on the composition (C28).

---

## 8. Step 4: transitivity, the causal boundary, the register rows

- **(i) Built in.** On OE-2 read on the overlap-connected set, E_U is one sequence on the whole set, and every member shares it (7.1 (c)). The author's "transitive argument" needs no chain: the first derivation's ≈ (equality of the sets of classes that meet each body) holds between every two members of U, because every event of U has a site on every member.
- **(ii) Read pairwise, it does not pass along a chain.** Take OE-2 on each overlapping pair only (U = {A, B}, U = {B, C}) with A and C not overlapping. B collapses at 0 and 10, A at 5, C at 51/10 (floors 1): both pair floors are met, and A and C are 1/10 apart (K8, exact). So "one tick" is not transitive pair by pair. With C2 (every two bodies of one causal universe overlap directly, msg_1381), {A, C} is itself a pair of the reading, and the member is excluded (K8). Within one causal universe, every two collapses are at one moment or at least the smaller of their pair floors apart. On C2 the transitive step is carried by the direct overlap.
- **(iii) The causal boundary.** Which bodies tick together is fixed by the overlap of the waves, not by any observer. Each observer's causal boundary is its own (`own_length_surface_of_every_observer`; its reading as the causal boundary is the author's HINT). C2 as scoped (msg_1460: "at least in the causal universe") puts every body of one causal universe in one overlap set. Two observers' causal universes that hold a common body are in one overlap set through it. Whether a wave nonzero inside one causal boundary is nonzero beyond it is not yet understood (the first derivation's NU-S3, unchanged). Where no overlap chain joins two groups, the offset between their sequences stays free (`offsets_free_between_unreached_groups`).
- **R081 COL10.** The first derivation's state (DERIVED on MEET and EXIST-T, its [Fix 5]) stands. On OE-2 it extends to every member of U: the moment of a collapse across overlapping bodies is the moment of the event of J_U, one site on every member's worldline, the same for every observer; "at once" names the Collapse's event, not any observer's clock.
- **R082 CONN.** On OE-2: CONN holds on each overlap-connected set for every class, a phase map that moves no density and a member in a class's exception set included (7.1 (c)). Without OE-2, the first derivation's form after the check's corrections 3 and 4 stands. "For every arrangement": no; across groups with no chain, CONN fails and the offsets are free.
- **R086 ISO-SYM.** ISO: unchanged, a HYPOTHESIS (OE-2 concerns times, not which jumps balance). SYM: on OE-2's one-time form, the shared-tick form holds tick by tick on still platforms for every member without a common period (SE-4). The first derivation's tick-by-tick NU-S4 is DERIVED there; a member with a common period keeps n_l P_l.
- **R089 TM3.** Unchanged: OBSERVATION decides. OE-2 fixes which events form each moment and the durations between them; it fixes no offset of T_C's moments against a family's (DT-1: a rate fixes no offset).
- **The Collapse list's question 8** ("Whose clocks show that moment is not yet understood"). On OE-1 and OE-2: every clock of U shows the moment at its own site, at its own reading. Between two moments each clock reads (f_l/f_O)t on still platforms, (f_l/γ_l)/f_O·t in motion. The offsets against a family's moments stay R089. Row C34 would read: DERIVED on OE-1 and OE-2 (UNTRACED) for the one tick of every member and for CONN on each overlap-connected set; the size of the tick on COMP (not yet understood); ISO a HYPOTHESIS; SYM tick by tick on the one-time form; TM-3 OBSERVATION. Placing it is the controller's (nothing is changed here).

**State of step 4:** DERIVED, with the pairwise counterexample (K8) and the direct route through C2. NU-S3 unchanged.

---

## 9. Step 5: general relativity's premise (physics item 8)

### 9.1 The premises, as general relativity holds them (IMPORT, comparison side; DERIVE-ONSET section 12's words)

- **(RS)** "for events at separated places "at once" has no meaning shared by every observer; each family of observers in relative motion assigns its own moments; every assignment is equally valid; no observation singles one out; the observers' values are merged into one description in which no moment across places is singled out."
- **(F)** "a change of a source alters the clocks and rulers, and what acts, only at events that the light from the change can reach."

### 9.2 Where one event at once across separated sites departs, exactly

- **(a) The merge.** RS merges every family's moments into one description with no moment across places singled out. OE-1 singles out the events' own moments: one moment per event, one site per member, the same events for every observer. That is the step at which RS stops holding, its "no meaning shared by every observer" and "every assignment is equally valid".
- **(b) The time part of a step of a spread-out configuration.** OE-2's step needs each member's reading Δτ_l between two definite sites (one time part in the one-time form). Under RS, a family's moments put B's collapse at once with an event of A's worldline anywhere in the stretch of A's worldline that no light joins to B's collapse. On A's still platform clock that stretch is f_A(D_AB + D_BA) long (the first derivation's ST-7 (a), C10), 2f_A r/C for a two-way light time 2r/C. It grows with the separation and exceeds the floor read on A's clock exactly when r > Cμ/2 (K11). So under RS some family puts A's and B's collapses at once and some at an offset below the floor, and the floor gives no verdict shared by every family. **The separation enters there, and only there:** through RS's family-dependent slice, never through the floor (SE-3 (d)). His "It wouldn't matter how far apart they are" holds exactly on OE-1.
- **(c) The front.** Under (F) the onset at B waits for the light from A, so no collapse of two separated bodies is one event (the first derivation's ST-7 (d): each site no earlier than the light from the other needs D_AB + D_BA ≤ 0). The check's correction 11 adds that 'cannot' also holds on EXIST-T alone, and that without CLASS and EXIST-T a coincidence on each clock is possible only on a set of arrangements with no interior point. OE-1 is DO-1's at-once onset. DO-1 is derived on Document 5's hypotheses, where every delayed law breaks the amount of energy (Theorem B, on its hypothesis that only the bodies and light hold energy). That is his "Like forces".
- **What stays.** Each family's own moments stay its own (DT-2). Every reading converts by A3.2, γ, the bridge and the families' offsets. Every registration through light is general relativity's reading too: agreement, never a result.

### 9.3 The burden

The burden is on RS's premise that every family's assignment of moments is equally valid and that no observation singles one out, and on (F)'s premise that the onset waits for the light. OE-2 is the document's premise and is labelled UNTRACED; RS and (F) are the premises under test, and the result does not rest on them.

### 9.4 The observations that decide (none made; none on file, by the first derivation's search, 7.4)

- **Clocked onsets at separated sites** (DO-4, DO-5; DT-10): the one-site lead Λ_ij > 0 against Λ_ij = 0; the triangle test m_ij + m_jk = m_ik at three or more sites, free of every synchronisation (TC-4).
- **The shared tick's own observable.** On one clock at B, the lead from B's own registered collapse to the registration of the light from A's collapse of the same event is the light time from A to B read in T_C (the check's correction 12). Taken to T_C this way, the registered collapses of overlapping bodies at separated sites are at one moment or at least the joint floor apart, at every separation (SE-5). Under RS no such sequence of moments is singled out; under (F) no such pair is one event.

**State of step 5:** DERIVED for where the departure sits (9.2), on the comparison side as stated; the burden named; the deciding observations named, none made.

---

## 10. What this changes in the first derivation and its check (listed for the controller; not edited here)

1. **ST-1a (5.4) and section 9's "Finding (the combined floor)".** The reading of x as the distance between the sites is not the step of registry 2.2 and of `Pass` (SE-2). ST-1a's arithmetic stands for its reading, and the reading describes no step of the definitions. Suggested wording: "ST-1a reads x as the distance between the sites; on the definitions x is the move of the configuration, and the distance enters no step (DERIVE-SHARED-TICK-2 SE-2, SE-3)." The session's sentence that msg_1480 quotes rests on that reading, and the author should be told so (section 15).
2. **5.2's "general counterexample without ONE-SEQ"** stands as written: it concerns statements about one sequence. On OE-2 the joint sequence is a further sequence, and the minimum applies to it (SE-5).
3. **The check's corrections 2 and 3** stand without OE-2; on OE-2 they are replaced by membership in U (7.1 (c)). Stronger, not weaker.
4. **The ALERT (section 9) and NU-S2:** on OE-2's one-time form, NEAREST read on J_U carries no condition between members (6.3).
5. **NU-S4** (SYM tick by tick): derived on OE-2's one-time form for every member without a common period (SE-4).

---

## 11. Lean: the minimum-chain audit and the cards (statements only; no proof written)

| Statement | Verdict | Reason |
|---|---|---|
| SE-2 (placement keeps every share and pairing) | **WRITE** (JT-1, small) | a claim needs it (step 2's answer, the equality of the passing sets at every separation); `rescaled_comparison` scales by one real number, not by a phase per mode; `Geometric.lean`'s `translate` acts on L² profiles |
| SE-3 (the joint floor) | **WRITE** (JT-2) | a claim needs it (SE-3, SE-5 (a)); `pure_time` and `packet_step` take one packet; nothing on file takes N members with their own readings |
| SE-4 (one time part) | ONE-LINE | phase equality and the irrationality of a ratio (K7); no card |
| SE-5 (b) (one moment, one event) | ONE-LINE | JT-2 (i) at Δτ = 0 (K13) |
| SE-6 (c) (S2 forced) | ALREADY | card SH-1 (`extra_site_needs_room`) with μ := μ_U, by substitution |
| SE-7 (ii) (pairwise chain) | NOT NEEDED | a member of a finite class in exact arithmetic (K8); no claim needs a Lean statement |
| SE-8 | NOT NEEDED | comparison side |

**JT-1 `placement_keeps_pairing`** (`TR\proof_cards\R081_placement_keeps_pairing.md`). For every packet P and every placement a, the placed packet (coefficients b_j·phasor(−⟨k_j, a⟩)) has the same Q, E, shares and pairing at every x, t; so the same passing set at every η.

**JT-2 `joint_pure_time_floor`** (`TR\proof_cards\R081_joint_pure_time_floor.md`). For every finite set of members with packets P_l, own readings τ_l, a set M of displaced members with values ‖z_l‖ ≤ 1, and c ≥ 0 adding to 1: (i) J+: ‖Σ c_l z_l‖ ≤ η → 1 − η ≤ 2Σ_{l∈M} c_l + Σ_{l∉M} c_l (E_l/Q_l)\|τ_l\|; (ii) J× with no member displaced: ‖Π p_l(0, τ_l)‖ ≤ η → 1 − η ≤ Σ_l (E_l/Q_l)\|τ_l\|; (iii) J+ with no member displaced, an instance of (i). One named gap: `pairing_norm_le_one` (three lines).

Both: GENERAL (every finite set of members, every packet, every placement); pure mathematics, for Codex by the division (section 16); each waits on the independent check and the pre-proof gate.

---

## 12. What is shown, and what is not yet understood

**Shown (on the premises named with each):** SE-1 to SE-8 as stated in section 1. In particular:
- the step's x is the move of the configuration, and where its parts sit enters no passing set (SE-2, mathematics);
- the joint floor has no term in the separation (SE-3);
- on OE-1 and OE-2, offsets below the joint floor are forbidden at every separation, two collapses at one moment below the zero-time threshold are one event, and every member of an overlap set shares one tick, N ≥ 3 and exception members included (SE-5);
- the durations are tick by tick in the ratio of the clock rates on the one-time form (SE-4);
- S2 is forced exactly where 7.2 (c) holds (SE-6);
- the pairwise reading is not transitive and C2's direct overlap carries the step (SE-7);
- RS's merge is the step where one event at once departs, and the separation enters only through it (SE-8).

**Not yet understood:**
- NU-2a: whether OE-2 holds: whether the configuration the Collapse registers at an event is the joint configuration of the overlap set (registry 2.2's "whole", 2.7's "a wave"; row C28's assembled reading). Where it stops: section 5.1.
- NU-2b: which composition the joint comparison takes (J+, J×, J∪; row C28: OPT-JOINT, FIBRE-ASSEMBLY). The size of the shared tick (7.2 (d)), whether S2 is forced in many-member sets (7.2 (c)), and J+'s surviving floor with displacements (SE-3 (c)) wait on it.
- NU-2c: whether "does not interfere" in registry 2.7 is A4's threshold η < 1 (DERIVE-EPSILON-FLOOR).
- NU-2d: whether a wave nonzero inside one causal boundary is nonzero beyond it (NU-S3, unchanged).
- NU-2e: the offsets of T_C's moments against any family's (R089: OBSERVATION).
- NU-2f: for a member with a common period, the whole number n_l of SE-4.

---

## 13. Unfounded objections, each with the place that answers it (the standing addition)

1. *"The least step is a distance in space and time combined, and two separated bodies are farther apart than the floor, so nothing forces their timing."* The step's x is the move of the configuration, not the distance between its parts (6.1, SE-2, K1); the floor has no term in the separation (SE-3 (d)).
2. *"One event at two separated places violates the relativity of simultaneity, so it is ruled out."* RS is a premise of the comparison side; 9.2 names the step where one event departs from it; the burden is on RS (9.3); the onsets decide (9.4).
3. *"A's collapse cannot be a step of B (msg_1478), so the minimum cannot relate them."* Under OE-2 it is a step of J_U, not of B (5.2); the minimum applies to J_U's sequence (SE-5).
4. *"The joint floor must depend on where the members are."* It reads only shares, mean frequencies and each member's own readings (SE-3 (d)); placement changes no share (K1). In J∪ the separation enters only through the overlap, and the bound (1 − η)/Ω_U holds at every separation.
5. *"A shared tick means one duration everywhere."* Each clock reads the shared step at its own rate, (f_l/f_O)t on platforms (SE-4).
6. *"The transitive argument fails because overlap is not transitive."* On OE-2 read on the overlap-connected set no chain is needed (8 (i)); read pairwise it fails (K8), and C2's direct overlap carries it within one causal universe (8 (ii)).
7. *"A body whose odds a collapse leaves unchanged cannot share that tick."* That is the statement without OE-2 (the check's corr. 3); on OE-2 its configuration at the event's moment is part of J_U's (7.1 (c)).
8. *"Synchronised means A and B collapse at the same events."* The floor forces one tick (S1), and one event (S2) only where 7.2 (c) holds; the alternation member shows the rest (K9). This is said, not hidden.
9. *"Under the front of general relativity the onset waits for the light."* (F) is a premise of the comparison side; under it no collapse of two separated bodies is one event (9.2 (c)); DO-1 puts the onset at the change's moment on Document 5's hypotheses; the one-site lead and the triangle test decide (9.4).
10. *"In the product form the tick shrinks with the number of bodies, which is absurd."* It is mathematics on J× (K10); calling a result absurd because it is new decides nothing (PREMISE_RULE item 6). Which form holds is NU-2b.

---

## 14. No watering down (physics item 9)

Narrowed, as the mathematics requires, and said here:
- **(i)** The author's "two particles need to have a sync'd collapse", read as one event (S2), is not forced by the joint floor alone. The alternation member K9 meets every premise. What is forced is one tick (S1) and, at one moment, one event (SE-5 (b)). S2 is forced where 7.2 (c) holds.
- **(ii)** In J× a displacement of one member can make a joint step pass at zero time (SE-3 (c)), so the forbidden offsets of SE-5 (a) are stated for steps whose later event displaces no member (every composition) or a share below (1 − η)/2 (J+).

The premise of general relativity that a weaker wording would assume: none; both narrowings are statements about our own classes. Stronger than the first derivation and its check: the separation enters no floor (SE-2, SE-3); ONE-SEQ and REG-MEET are not needed; S1 holds for N ≥ 3 and for exception members on OE-2; SYM tick by tick on the one-time form.

---

## 15. For the author (plain words; told, not asked)

Your "one event" works, and it does what ONE-SEQ could not. Written as a premise it says: a collapse is one event of the joint configuration of all the overlapping particles, and B takes part in it without taking a step of its own, just as you said in msg_1478. The "at once" part is already on file: every change acts at once, and the onset is at the change's moment at every distance (A3.4, DO-1), as with forces. The new part, that the minimum step applies to the joint configuration, is not on file yet, so it is labelled UNTRACED. With it, the results below hold. Without it, the first derivation's results stand, and the minimum alone gives no synchronisation.

You were right that the distance does not matter. The sentence you quoted in msg_1480 read the step as the distance between the two particles, and the definitions do not carry that reading. The minimum step measures how far the whole configuration moves between two collapses, not how far apart its parts sit. Where a particle sits changes no share and no comparison, at any distance (shown from the definitions).

So two collapses of overlapping particles can never be closer in time than the joint minimum, however far apart the particles are. At one moment they are one event. Every particle of an overlapping group, including three or more, and including one whose odds a given collapse leaves unchanged, ticks on the same sequence of events. Each clock reads each tick at its own rate, tick by tick in the ratio of the clock rates. Your transitive step comes for free inside one causal universe, because there every pair overlaps directly.

Two things to know. First, the shared tick does not force A and B to collapse at the same events: they can take alternate ticks. Second, how long the shared tick is depends on how the joint configuration is put together, a question already on the Collapse list (row C28). Side by side, for particles alike, it is one particle's tick. In the product form, it shrinks as the number of particles grows. The distance never enters.

This is exactly where the relativity of simultaneity stops holding: one event has one moment, the same for every observer. Under that premise, distance enters only through each family's choice of moments. Clocked onsets at three separated sites would decide.

---

## 16. For Codex, and files

- **For Codex:** JT-1 and JT-2 are pure mathematics (CODEX_CLAUDE_DIVISION section 1): a statement about one packet and a unit phase per mode, and a statement about finite sums and products of pairings with each member's own reading. Both cards are in `TR\proof_cards\` with their pseudo code; both wait on the independent check and the pre-proof gate.
- **This file:** `TR\docs\objects-framework\derive\DERIVE-SHARED-TICK-2.md`.
- **Script:** `TR\docs\objects-framework\derive\scripts\shared_tick_2_checks.py` (sympy 1.14.0 and Fractions, exact; K5 in mpmath at 50 digits, CORROBORATION), output `scripts\shared_tick_2_checks_output.txt`: 31 lines, all True.
  - K1: SE-2 (placement).
  - K2, K3: J+ and J× pairings; the entangled joint mean.
  - K4: the defect identities of SE-3.
  - K5: corroboration of SE-3 (a) to (c).
  - K6: J∪'s cross term.
  - K7: SE-4.
  - K8: SE-7 (ii).
  - K9: SE-6 (b), the room and the alternation.
  - K10: SE-6 (d).
  - K11: SE-8 (b).
  - K12: SE-1's member.
  - K13: SE-5 (b).
  - K14: SE-6 (c), exact in N.
- **Cards:** `TR\proof_cards\R081_placement_keeps_pairing.md`, `TR\proof_cards\R081_joint_pure_time_floor.md`.
- No toy calculation and no worked example is carried (T = 0, W = 0).
