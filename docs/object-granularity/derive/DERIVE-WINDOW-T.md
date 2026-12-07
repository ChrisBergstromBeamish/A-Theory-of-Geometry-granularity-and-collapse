**State (Sunday 6 December 2026, started 20:17 PST, script 20:31 PST, card 20:34 PST, text 20:34 to 20:39 PST, checks 20:36 to 20:38 PST, by `date`).** DONE: the derivation (template T1) of what fixes the window T_O of the registration floor ε_O = κħ/T_O. THEORY_COMMON read; GR_PROMPT.md read (every duration and energy names its observer; readings between observers convert by A3.2, the clock step and `moving_observer_reads`; general relativity's and quantum mechanics' premises appear only on the comparison side, labelled IMPORT). Read: `PHYSICS_RULES.md` items 7 to 14 (handed), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `specs\THEORY_STEP_BRIEFS.md` (T1 and its three standing additions), `specs\PRE_PROOF_GATE.md`, the model brief `GR\specs\DERIVE-RALL_MESSAGE.md`. Checks: `scripts\window_t_checks.py` (sha256 begins `d7a1347ed1876f22`), 18 checks, 18 PASS (exact with sympy and exact rationals; two lines marked CORROBORATION carry nothing), output `scripts\window_t_checks_output.txt` (sha256 begins `9f64102f99355732`). One Lean card (statement only): `TR\proof_cards\R675_window_on_shared_ticks.md`. No Lean written, no `lake`; no page, SPEC, register, registry, object file or Lean file changed; no other file changed. Two ALARMS, each conditional on readings (msg_317 and D8, each against OE-2 read with registry 2.7 on the joint configuration), in section 11 with their premises first; neither decides anything against the author's words (both rest on OE-2, UNTRACED). Not independently checked (next: CHECK-WINDOW-T, template T2). No sub-agent, no Codex.

# DERIVE-WINDOW-T · What fixes the window T_O: on one sequence of collapse events every window is a stretch of whole shared ticks on the observer's own clock, exactly one tick where the comparison is with the overlap set one step before; a window of the observer's make holds only within one tick; the two readings exclude each other across clock rates; what anchors the value; where general relativity's and quantum mechanics' premises stop holding

TR = `TR\`; GR = its parent folder. Read for this task, beyond the read-first list (about 1 900 lines; large files by headings and named parts): `docs\object-granularity\derive\DERIVE-EPSILON-FLOOR.md` whole (as fixed) and its check `reviews\CHECK-EPSILON-FLOOR.md` (verdicts and sections 2.5, 2.6, 10, by search); `derive\DERIVE-FOUR-DISTANCE.md` sections 0 to 16 and its fix log (fixed 20:10 to 20:25 PST, so the derivation and `reviews\CHECK-FOUR-DISTANCE.md` agree on the REG-IN row, h/(8T)); `docs\objects-framework\derive\DERIVE-SHARED-TICK-2.md` sections 0 to 4, 7.2, 8, 9, 11, 12 (checked and fixed); `derive\DERIVE-TICK.md` sections 1, 9, 10; `docs\cosmo-closure\derive\EDGE_CLOCK.md` sections 0, 7 and its headings; `docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md` lines 140 to 210; the registry `THINGS_THAT_JUST_ARE.md` v0.10 whole; the card `proof_cards\R675_registration_floor_of_window.md`; `ANCHORS_v0.2.md` and `OBSERVATIONS_v0.1.md` by search; the author's words of section 1 at their archive files. Catalog (THEORY_COMMON 2a), seven searches: `Catalog: searched "what fixes the window of registration duration of one registration on the observer's clock"; nearest: SPEC:cosmo-registered-edge:R2.6, MSG:1407, SPEC:cosmo-earliest-registered:h223bc0f8`; `Catalog: searched "registration floor epsilon equals hbar over the window T observable universe Hubble time"; nearest: MSG:317, MSG:318, MSG:1374`; `Catalog: searched "shared clock tick length of one step of the joint configuration overlap set"; nearest: MSG:28, MSG:1407, MSG:888`; `Catalog: searched "longest duration of one registration detector coherence time least registered energy"; nearest: MSG:175, DER:collapse-domain/COLLAPSE_DOMAIN_DERIVATION:C-c, C-b`; `Catalog: searched "partial sums of a sequence bounded between two positive numbers reach every target within one term; countable set of scale factors"; nearest: Proofs.General.Clock.superposition_and_point_amount, DER:force-electrostatic-overlap/DERIVE-LOCAL-FACTOR:LF-2, MSG:470`; `Catalog: searched "window of registration a whole number of shared ticks on the observer's clock" (Lean kinds); nearest: own_length_surface_of_every_observer, own_length_surface_equality, conservedOn_fixed_iff`; `Catalog: searched "registration floor one number in A's units for every observer merge of registration edges shared tick" (the author's kinds); nearest: MSG:139, MSG:1241, MSG:1407`. Each read at its place; none fixes the window; msg_1374 and msg_1407 are quoted in section 1. `plan\QVET_1.md`, `plan\QVET_2.md`: no entry on the window. Not opened: the first paper, any Downloads folder.

---

## 0. The answers, step by step

1. **The window and the floor are one statement (WT-0; cited).** ε_O·T_O = κħ, with κ = π/2 for registration through a pure-time step at O's place at the literal reading of registry 2.7 (ε_O = h/(4T_O), attained: DERIVE-EPSILON-FLOOR 4.3, Fix C2; DERIVE-FOUR-DISTANCE 10.1), and κ = π/4 where the steps that register are those inside or on O's causal boundary, on a window in time alone (ε_O = h/(8T_O), attained: DERIVE-FOUR-DISTANCE 10.2, F20b). So T_O is fixed exactly when ε_O is, and an observation of either fixes the other through κħ.
2. **What a window is (WT-1; DEFINITION from registry 2.7).** A registered configuration is compared with itself "one step before" (registry 2.7). So the window of one registration is the stretch, on O's own clock, between two collapse events: the one that registers and the one whose configuration it is compared with. T_O is the longest such stretch. "What fixes T_O" is exactly: which earlier event is "one step before", and how far before the registering event it can lie.
3. **Is T_O the shared tick, or tied to it? (WT-2, WT-3; DERIVED on OE-1, OE-2, SE-4.)** On OE-1 and OE-2 (DERIVE-SHARED-TICK-2), every collapse that meets an overlap set U is an event of U's one sequence, so both ends of every window are events of U, and **every window is a stretch of whole shared ticks, read on O's own clock: T = Σ_k φ_O(k)·t_k**, t_k the ticks in A's units, φ_O = f/γ O's clock rate in A's units. With registry 2.7 read on the joint configuration, as OE-2 states it (J_U compared with itself one step before), the stretch is exactly one tick: **T_O is U's tick read on O's own clock, T_O = sup_k φ_O(k)·t_k.** This is derived from OE-2's own words, not assumed. It is the only reading on file in which the three objects fix the window. In every other reading on file (registry 2.7 read on each member's own wave, with NEAREST there; or no OE-2), each registered step lasts its own least step, which nothing on file bounds from above, and what fixes T_O is not yet understood.
4. **How it reads across observers (WT-4).** Two kinds of window, and the mathematics separates them exactly:
   - **(a) a window fixed by events of the one sequence** (one tick; any stretch of ticks the same for every member; the time since one shared event): at every event k, **no member registers there an energy below κħ/t_k in A's units: one floor, the same number for every member** whatever its clock rate or motion; in each observer's own units that floor is κħ/t_k times γ/f, **the factor by which that observer's law holds the amount of energy** (A3.3 with `moving_observer_reads`: 𝓜γ/f); and the necessary condition of registration of a quantum of own energy E0 from a still sender, E0·σ·c_P ≥ κħ/t_k, holds the sender's clock rate σ and the receiver's direction factor c_P, not the receiver's clock rate: one registration edge, at each energy, for every receiver on a platform in U.
   - **(b) a window fixed by O's own configuration** (a duration T*_O of O's make, one number in O's own units): one own floor for observers of one make where ONE-RATE holds for it (D8, DERIVE-EPSILON-FLOOR 7.4), and each observer its own edge.
   - **(c)** For observers of different clock rates, (a) and (b) exclude each other (EA-4, `clock_map` (X) with κħ).
   - **(d) WT-5 (card):** on OE-1 and OE-2, (b) holds only within one tick, T*_O ≤ T_O < T*_O + φ_O·t_max, so κħ/(T*_O + φ_O t_max) < ε_O ≤ κħ/T*_O; it holds exactly only at clock rates that can be listed one by one (a countable set), so for observers of one make at clock rates that fill an interval, exact (b) fails at every clock rate of the interval outside that set.
   - **msg_1473** ("relativity also effects ε the same way it effects clock, mass and scale") holds in both, in two senses of his word "mass": in (a), with "mass" read as the amount of energy each observer's law holds (A3.3, f·m = 𝓜), and the window read as one shared duration on each clock; in (b), with "mass" read as a rest amount of one make, and the window as the period of a clock of one make (DERIVE-EPSILON-FLOOR 7.4 gave this sense only). The conversion law holds in both. The mathematics does not choose.
5. **The tick's size, and what it gives the floor at an event (WT-6).** The tick's length is row C28 (the composition, not yet understood) and the members' spectra. On R1 (a member is registered at an event exactly when its own pairing is zero at its own reading of that event's step) and the literal reading: every member registered at event k has φ_l·E_l ≥ (π/2)·(Q_l/ħ)·ħ/t_k ≥ (π/2)ħ/t_k in A's units. In the product composition J×, pure time, with NEAREST on J_U, **t_k is the earliest next zero among all members of U**, so only the members whose own zero falls at t_k are registered at event k, and the floor there is (π/2)ħ·max_l(φ_l/μ_l) (μ_l member l's own least zero): for members of one unit of action at their own floors, the largest energy in A's units among them. In the side-by-side composition J+, (π/2)ħ/t_k ≤ ħ·Σ_lφ_lE_l/Q_U. On R2 (every member of a registered joint configuration is registered) no member has a floor of its own: for every e > 0 a member of energy below e is registered.
6. **What anchors the value (WT-7).** Nothing on file fixes T_O's value. In (a): the tick in A's units, which needs C28 and the spectrum of every member of the overlap set (on C2, the causal universe); msg_317's ε = ħ/T_H is reading (a) with a window of many ticks since one shared event, not one tick, and T_H is on file only through the observable region (the loop of COLLAPSE-DOMAIN section 9). In (b): an observation of a detector's least registered energy (none on file; searched); Pound and Rebka 1960 (read at source by DERIVE-EPSILON-FLOOR) decide p = 1 for a registration energy of a make, not the window. The window measured in least steps at the cap equals the registration band's depth, T_O·E_cap,O/(κħ) = E_cap,O/ε_O, a pure number for every reader (JOIN-1). The deciding observations: the least own energy registered by detectors of one make at different clock rates ((a): in proportion to γ/f; (b): one own number); and for (a), a change of a detector's least registered energy with the content of its overlap set, with no light between them.
7. **Where general relativity's and quantum mechanics' premises stop holding (physics item 8; section 10).** GR-C (no least registrable energy) stops wherever the window is finite and R1 holds; GR-L (one own value of a local quantity of a make at every place) stops for the registration floor in (a); GR-M's "for light of every frequency" stops in (a) and (b), and its "the same for every observer" holds for the registration edge in (a) only (the causal boundary stays each observer's own in both); RS stops at OE-1 (DERIVE-SHARED-TICK-2 SE-8). Quantum mechanics: QM-T (the theory fixes no duration of a measurement; the apparatus sets it) stops in (a); QM-P (a measurement's timing is untouched by systems not coupled to it) stops in (a) with J× and R1.
8. **What is not yet understood** (section 12): whether OE-2 holds, and in it whether registry 2.7's "one step before" is the overlap set's previous event or each member's own; the composition (C28) and so the tick's length; what "O registers q" means on OE-2 (R1, R2); the window's value in every reading; for a joint configuration, which frame registry 2.2's "frame that moves with the particle" is.

---

## 1. The author's words (HINTS; read at their archive files, quoted exactly; later words lead)

The brief's four, newest first:

- The author (6 December 2026, msg_1485, on registry 2.2's frame): "This needs to be consistent with GR. So, it needs to be in the frame that moves with the particle. All values must be in units of the frame of reference that they're measured in. Reletivity taught us this, and we can't stop applying the logic when we're no longer talking about relativity."
- The author (6 December 2026, msg_1483): "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference." And: "But, we really need to take the distance as the square of all 4 dimensions." And: "Basically, if the object is moving fast, then the minimum time distance probably changes. The point is that it's a minimum distance in x,x,y and t, not x,y,z."
- The author (6 December 2026, msg_1473): "Yeah, and I think you'll find that it's dependent on the frame of reference. I feel like that's important." And: "What I mean is that relativity also effects ε the same way it effects clock, mass and scale."
- The author (6 December 2026, msg_1455): "I think the planks constant is useful here. This is what allows life to make choices (I think the ability to collapse things) is actually the most important ability of what makes life." And: "Our guiding principle here is that this part of the universe was designed very elegantly so that life can exist and have free will to make choices. We want to stay grounded in physics and math, but this is what the math seems to be telling us." (A guiding principle, never a premise: nothing below rests on it.)

His other words on the window, registration and the tick (searched in both archives: "window", "registr", "T_H", "ħ/T", "epsilon", "ε", "tick", "observable universe", "big bang", "lifetime", "how long", "duration", "smallest transition"):

- The author (6 December 2026, msg_1486, to the session's note that on the literal reading a wave whose overlap with itself never reaches zero takes no step): "Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it." (Nothing below rests on that corollary; section 11.)
- The author (6 December 2026, msg_1480): "It wouldn't matter how far apart they are. Like forces, this happens instantaneously." The author (msg_1479): "What if it's one event? That feels to me."
- The author (6 December 2026, msg_1466): "We already showed that there is a minimum time. Now, imagine that two objects collapse at different intervals, but both at the minimum time from the last collapse. If the clock isn't sync'd, there would be a interval less then the minimum time. So, two particles need to have a sync'd collapse. Then, we can use the transitive argument to show that all clocks in the causual boundary share the same clock tick."
- The author (5 December 2026, msg_1407), "yes to both questions above", the second of which was: "the boundary comes out the same whichever route is taken (curvature plus f dot dr, or overlaps), and it is set by the same condition in each observer's own units; not that every observer gets the same distance (that would be the merge)". (The question's words are the session's; his word is "yes".)
- The author (5 December 2026, msg_1384): "We're still missing time. When you mention frequency, it occurs to me that we don't have a fundamental unit of time that we can express Granularity's top frequency as. My intuition here is that the fundamental frequency will be a constant, we can call it F. It will define the minimum clock tick."
- The author (5 December 2026, msg_1381): "So, there's a good chance that the limit of the causual boundary is where the size of mass is so small that the unvertainy in the position is the size of the observable universe. Basically, it's impossible to measure anything. This might be where planks constant comes in. Granularity is smallest at the persent, and grows in the past and future."
- The author (4 December 2026, msg_1377): "I want to make this a little more clear. The smallest transition. You anchored it as ε = ħ/T_H" (his quotation of the session) "Objects further apart have less overlap. I think the overlap is part of planks constant, I'm just not sure how or where."
- The author (4 December 2026, msg_1374): "my gut feeling here is the overlap. What you can observe depends on the strength of the overlap. It feels like it's related to the product."
- The author (4 December 2026, msg_1368): "One of the key insights is that collapse happens over the entire causual boundary, and the causal boundary extends forwards and backwards."
- The author (20 November 2026, msg_317): "ε is anchored at ħ/T_H. It connects planks constant to the big bang."
- The author (20 November 2026, msg_316): "At that point, nothing from A's world is above the smallest transition and it can't observe anything." And: "Hopefully, you'll find that the time it takes to not be able to observe anything is somewhat simlar to the time of the big bang, but it's fine if you don't."
- The author (18 November 2026, msg_151): "no the big bang isn't the start of the universe, it's the start of the observable universe." And: "Then, it's a simple planks constant to show that we stop being able to observe particles as they become too red shifted, and a change of rulers."
- The author (17 November 2026, msg_139): "Planck's constant stays the same in every frame" and "the photon will see growing granularity until it's impossible to make a single observation."
- W-0051 (17 October 2026, as EDGE-CLOCK section 1 quotes it): "I'm happy to accept that the observable universe (radius cT_H) corresponds to the smallest possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest."
- msg_325 (20 November 2026): to a passage of the session's report that he pasted ("What does differ between observers in one frame is their own smallest transition ... That is Granularity, not the scale."), his word: "Let's add this." (The passage is the session's: UNTRACED; his "Let's add this." is the HINT.)

Physics item 7: each says where to look. msg_1485, msg_1483 and msg_1473 are the latest and lead. The mathematics below carries every result; section 11 sets each result beside these words, premises first.

---

## 2. Notation and the class

- **Packets** as DERIVE-EPSILON-FLOOR section 2 and DERIVE-FOUR-DISTANCE section 2 define them (coefficients over any mode measure; Q, E, shares; the pairing A(X); its zero set). A1: Q = nħ, n ≥ 1. μ_P: a packet's least positive pure-time zero on its own clock, where it has one.
- **Clock rates** in A's units: φ_O = f(x_O) on a platform, f/γ in any motion (`moving_observer_reads`). A is the observer at infinite distance.
- **A registration** of a quantum q by an observer O (DEFINITION, the one DERIVE-EPSILON-FLOOR's P5 and P6 use): a collapse event R whose collapsing set holds a site of O and a site of q, at which q's configuration is a configuration the Collapse registers. By registry 2.7 that configuration is compared with itself "one step before": at an earlier collapse event R⁻, the one that step names. **The window of the registration** is the duration from R⁻ to R on O's own clock (msg_1485: every value in the units of the frame it is measured in). **T_O** := the supremum of the windows of O's registrations (REG-WINDOW: "every registration by O is completed within a duration T_O on O's own clock").
- **The overlap set and its sequence** (DERIVE-SHARED-TICK-2, sections 2 and 3, cited): U a set of N bodies whose waves overlap (on C2, every two bodies of one causal universe overlap directly); its events E_U, the collapse events whose collapsing set meets U, in the order of their moments; OE-1 (one event, one moment, a site on every member at once, the same events for every observer) and OE-2 (the events of U are the successive configurations of ONE sequence of the joint configuration J_U, to which registry 2.7's comparison and 2.2's NEAREST apply with J_U's packet; one-time form: one time part per step). **The ticks** t_k > 0: the time parts of the successive steps of J_U, in A's units (the one-time form with O := A). SE-4: member l reads the k-th tick on its own clock as Δτ_l(k) = φ_l(k)·t_k, on still platforms, with f/γ in motion, for every member whose occupied frequencies have no common period (for a member of common period, up to whole periods: NU-2f of DERIVE-SHARED-TICK-2). SE-3, SE-5 (a): successive events at least the joint floor apart, so t_k ≥ t_min > 0.
- **Compositions** (row C28; DERIVE-SHARED-TICK-2 section 2): J+ (side by side; pairing Σ_l (Q_l/Q_U)p_l), J× (product; pairing Π_l p_l for product coefficients), J∪. Each is stated where it matters; none is chosen.
- **What "O registers q" means on OE-2** (DEFINITIONS; UNTRACED as physics; none adopted): **R1**: q is registered at event k exactly when q's own pairing passes at q's own reading of the step of event k (registry 2.7 read on q as "a configuration the Collapse registers"); **R2**: every member of J_U is registered at every event of U (registry 2.7 read on J_U alone).
- **The two kinds of window** (each a reading; WT-4): **(a)** T fixed by events of one sequence, the same stretch of events for every member; **(b)** T fixed by O's own configuration: a duration T*_O of O's make in O's own units.
- **The class of every statement:** every observer (any index set, each on a platform or in any motion below C at its place, each with its own clock and window: N observers, N places, N clocks); every packet over every mode measure; every overlap set of N members of any form and any arrangement, every composition (each stated), every sequence of ticks; every arrangement of energy (N bodies of arbitrary form, entering only through the clock rates f and the share); every positive ħ, κ, T*. No place is singled out: there is no difference between inside and outside L, and L enters no statement. No approximation is made in any load-bearing step: every bound below is an exact inequality.

---

## 3. Premise table and law list

| # | Premise | Label | Where it acts |
|---|---|---|---|
| P1 | The standing-wave axiom; s = ħ (AN-1); A1: Q = nħ, n ≥ 1 | AXIOM (msg_1047); A1 DERIVED through `calibrated_packet`, K-X.7 UNTRACED, CAL OBSERVED (registry 3.1) | every floor |
| P2 | A2: E = ∫ω_j\|b_j\|²dμ, every ω_j ≥ 0 | DERIVED on each named free family; UNTRACED for an interacting pattern | every floor |
| P3 | Registry 2.7: the comparison with itself one step before and one step after | REGISTRY 2.7 (v0.10; msg_1475, msg_1476, msg_1483): an anchor | WT-1 onward |
| P4 | The literal reading of 2.7: a registered step is a zero of the pairing (η_max = 0) | the reading: HINT (msg_1483); the equivalence with A = 0: DERIVED (DERIVE-EPSILON-FLOOR Fix C2) | κ = π/2, π/4 |
| P5 | REG-PURE (a pure-time step at O's place, on O's clock) and REG-IN (any step inside or on O's causal boundary) | DEFINITIONS of "registers"; UNTRACED as physics (DERIVE-FOUR-DISTANCE NU-3) | WT-0's κ |
| P6 | REG-WINDOW: T_O < ∞ | UNTRACED; its value is what this derivation is about | every floor |
| P7 | A3.2 with the clock step | AXIOM (A3.2); DERIVED (`clockStep_from_conservation`) | every reading between observers |
| P8 | An observer in motion: clock rate f/γ, every amount γ times | PROVED, review pending (`moving_observer_reads`) | WT-4 in motion |
| P9 | The share s = σ·c_P/φ_P; σ = f(x_S) for a still sender; c_P the receiver's direction factor | DERIVED (Document 6, 6.6 (I4) (ii)); the boost an IMPORT reduced | WT-4 (a)'s edge |
| P10 | OE-1 | A3.4 (AXIOM), DO-1, DO-4 (b) (DERIVED), CLASS (DEFINITION), EXIST-T (AXIOM as read): DERIVE-SHARED-TICK-2's row | WT-2 onward |
| P11 | OE-2 (with its one-time form; 2.7 and NEAREST read on J_U) | UNTRACED; HINT msg_1479, msg_1480 | WT-2, WT-3, WT-5, WT-6 |
| P12 | SE-4: Δτ_l(k) = φ_l(k)·t_k | DERIVED on OE-2's one-time form (DERIVE-SHARED-TICK-2), for members with no common period | WT-2 onward |
| P13 | SE-3, SE-5 (a): t_k ≥ t_min > 0 | DERIVED on OE-1, OE-2 | WT-5 |
| P14 | COMP (J+, J×, J∪) | NOT YET UNDERSTOOD (row C28) | WT-6 |
| P15 | NEAREST (registry 2.2; frame v0.10: msg_1485) | AXIOM, the author's label (msg_1102, msg_1107) | WT-3', WT-6 |
| P16 | Registry 2.6 (a next step exists wherever the Collapse acts), read on J_U | REGISTRY 2.6 | WT-6 (a tick exists) |
| P17 | R1, R2 (what "O registers q" means on OE-2) | DEFINITIONS; UNTRACED as physics; none adopted | WT-6, section 10 |
| P18 | 2.7 read on each member's own wave, with NEAREST there (DERIVE-SHARED-TICK-2 7.2 (c)) | a reading; UNTRACED | WT-3' |
| P19 | ONE-RATE: a quantity of one make reads one own value at every place | UNTRACED in general; OBSERVED for the resonance of iron 57 (Pound and Rebka, through P14 of DERIVE-EPSILON-FLOOR) and the clock makes of Chou 2010 and Bothwell 2022 (DERIVE-EPSILON-FLOOR's row P12, C8) | WT-4 (b) |
| P20 | D8: ε one number in every observer's own units | HINT (DERIVE-EPSILON-FLOOR's row P11) | WT-4 (b); tested, never used to derive |
| P21 | A3.3: each observer's law holds the amount as it reads it, 𝓜/f (𝓜γ/f in motion) | AXIOM (A3.3); `moving_observer_reads` | WT-4's reading of msg_1473 only |
| P22 | C2: every two bodies of one causal universe overlap | the author's word (msg_1460, msg_1381) | the extent of U |
| P23 | GR-C, GR-L, GR-M, RS, (F); QM-T, QM-P | IMPORT, comparison side only, never a premise | section 10 |
| P24 | Mathematics: sums, suprema, the Archimedean property, countable sets; Mathlib | mathematics | WT-5 |

**Uses of conservation.** A3.2 (with the clock step, which rests on A3.1 and A3.2) for every reading of a tick, a window or a floor between observers (P7, P12). A3.4 ("every change acts at once") through OE-1 (P10): one moment for each event, with a site on every member. A3.3 enters only in WT-4's comparison of the floor's factor with the amount each observer's law holds; no result is derived from it. A3.1 enters only through the clock step.

**Law list.**

| Law met | Label | What rests on it | Verdict |
|---|---|---|---|
| Registry 2.7 | REGISTRY (an anchor) | WT-1 onward | the author's entry |
| OE-2 | UNTRACED | WT-2, WT-3, WT-5, WT-6, reading (a) as derived | on the author's list already (DERIVE-SHARED-TICK-2 section 15); named in every sentence that rests on it |
| REG-PURE, REG-IN, REG-WINDOW | definitions; UNTRACED as physics | κ; the window's existence | listed; none adopted |
| R1, R2 | definitions; UNTRACED as physics | WT-6; GR-C's place in section 10 | new here; to the author's law list as definitions; none adopted |
| 2.7 on own waves with NEAREST there | a reading; UNTRACED | WT-3' | listed (DERIVE-SHARED-TICK-2 NU-2g) |
| COMP | NOT YET UNDERSTOOD | the tick's length | as on file (C28) |
| ONE-RATE, D8 | UNTRACED in general (OBSERVED for named makes); HINT | reading (b) | as on file |
| NEAREST | AXIOM (registry 2.2) | WT-6's J× tick | the author's |
| GR-C, GR-L, GR-M, RS, (F), QM-T, QM-P | IMPORT, comparison side | nothing | examined in section 10 |

No law is offered to be imposed (physics item 10). Where the derivation stops, section 12 says what is not yet understood.

---

## 4. Step 1: the window and the floor are one statement (WT-0)

**Statement (cited; every observer, every packet).** On REG-PURE and REG-WINDOW at the literal reading, O registers no energy below ε_O = (π/2)ħ/T_O = h/(4T_O), and that value is attained by `duo`(ħ, 0, π/T_O) (DERIVE-EPSILON-FLOOR EF-2, EF-3 and Fix C2; DERIVE-FOUR-DISTANCE 10.1). On REG-IN with a window in time alone, ε_O = (π/4)ħ/T_O = h/(8T_O), attained by the light-path pair (DERIVE-FOUR-DISTANCE 10.2, third row, F20b; agreed by CHECK-FOUR-DISTANCE V8, V11). In both, **ε_O·T_O = κħ** with κ a pure number the registration reading fixes (script W0a, W0b).

**What it gives here.** T_O = κħ/ε_O (script W0c): the window is fixed exactly when the floor is, and the question "what fixes T_O" is the question "what fixes ε_O" read in time. With the cap E_cap,O, the window measured in least steps at the cap, T_O/(κħ/E_cap,O), equals the depth E_cap,O/ε_O of O's registration band (script W9; JOIN-1, DERIVE-EPSILON-FLOOR 4.5 and E9): a pure number, the same for every reader. Nothing in WT-0 says what T_O is.

---

## 5. Step 2: what a window is (WT-1)

**Statement (DEFINITION, from registry 2.7 and REG-WINDOW).** For every observer O and every registration R of a quantum q by O: the window of R is the duration on O's own clock between R⁻ and R, R⁻ the earlier collapse event whose configuration registry 2.7 compares R's with ("one step before"). T_O is the supremum of these durations.

*Why this is the window.* REG-PURE's "|t| ≤ T_O" bounds the time part t of the registered step, and a step is "the move of the whole wave configuration between two successive collapses" (registry 2.2). So the step's time part is the duration between two collapse events, R⁻ and R, read on O's clock (at O's place, where q's step is read by O). The floor of every registration then satisfies E_q ≥ κ·Q_q/(window) ≥ κħ/T_O (WT-0), with equality where a registration at the floor uses the longest window.

**What follows.** T_O is fixed by two things and by nothing else: **which event R⁻ is** (in whose sequence of collapses "one step before" is taken), and **how long before R it can lie**. Sections 6 and 7 take each reading on file.

---

## 6. Step 3: the window on one sequence of events (WT-2, WT-3, WT-3′, WT-5)

### 6.1 WT-2. On OE-1 and OE-2 every window is a stretch of whole shared ticks

**Statement (DERIVED on OE-1, OE-2, SE-4; every overlap set of N members).** Let O and q be members of one overlap set U (on C2, every body of O's causal universe is). Then R and R⁻ are events of U: each is a collapse whose collapsing set meets U (DERIVE-SHARED-TICK-2's definition of E_U). On OE-2 the events of U are one sequence, so R⁻ is the a-th event and R the (a + n)-th for some a and n ≥ 1, and the window of R on O's own clock is

  **T = Σ_{k=a}^{a+n−1} φ_O(k)·t_k** (SE-4, summed; on still platforms with constant φ_O: T = φ_O·Σ t_k).

*Proof.* Each step between successive events of U has one time part t_k in A's units (the one-time form), which O reads as φ_O(k)·t_k (SE-4). The window is the sum of the steps between R⁻ and R. ∎ (Script W1c: for a stretch of n ticks with constant clock rates, T/φ is one number for every member.)

So, on OE-1 and OE-2, **T_O is tied to the tick: every window is a whole number of shared ticks on O's own clock.** This holds whichever sequence "one step before" names, since every collapse that meets U is an event of U.

### 6.2 WT-3. With registry 2.7 read on the joint configuration, the window IS one tick

**Statement (DERIVED on OE-2 as DERIVE-SHARED-TICK-2 states it).** OE-2 reads registry 2.7 on J_U: "registry 2.7's comparison and 2.2's NEAREST and SUCC-OPT apply to it with J_U's packet". J_U one step before is J_U at the previous event of U. So for every registration R (the k-th event of U), R⁻ is the (k − 1)-th event, n = 1, and

  **the window of R is one tick on O's own clock, φ_O(k)·t_k; T_O = sup_k φ_O(k)·t_k** (on still platforms with constant φ_O: T_O = φ_O·t_max, t_max := sup_k t_k).

So **T_O is the overlap set's tick, read on O's own clock.** This was not assumed: it is OE-2's own comparison, read through WT-1. It is also the one reading on file in which the objects fix the window completely: what remains is the tick's length (section 8).

### 6.3 WT-3′. In the other readings on file, nothing bounds the window

- **Registry 2.7 read on each member's own wave, with NEAREST there** (DERIVE-SHARED-TICK-2 7.2 (c); P18). R⁻ is q's own previous registered configuration, and by NEAREST (registry 2.2, in the frame that moves with q: v0.10, msg_1485) q's own step is its own least passing step μ_q. Each registration of q then lasts μ_q in q's frame, whatever μ_q is, and nothing on file bounds μ_q from above: by EF-1 (DERIVE-EPSILON-FLOOR 4.1, GC-4 (i) on file) a packet of the same action and shares with every frequency scaled by λ < 1 has least step μ_q/λ. So in this reading **no window is given and no floor follows** unless a bound T_O is added (REG-WINDOW), and no statement on file names it. On OE-2 the own step is besides a whole number of ticks (WT-2); with NEAREST on J_U and on own waves together, K14's J× class has no member (DERIVE-SHARED-TICK-2 NU-2g).
- **Without OE-2** (each body its own sequence): R⁻ is a collapse of q's own sequence; the same as the first bullet, with no shared ticks.
- So the window is fixed by the objects in exactly one reading on file (WT-3); in the others, **what fixes T_O is not yet understood** (section 12, NU-W1).

### 6.4 WT-5. A window of the observer's make holds only within one tick (card)

**Statement (DERIVED, mathematics, on OE-1, OE-2, SE-3 to SE-5; card `window_on_shared_ticks`).** For every sequence of ticks with 0 < t_min ≤ t_k ≤ t_max, every clock rate φ > 0, every starting event a and every duration T* > 0:

- **(i) within one tick:** some stretch of whole ticks from event a has T* ≤ φ·Σ_{k=a}^{a+n−1} t_k < T* + φ·t_max;
- **(ii) exactly only at clock rates that can be listed one by one:** the set {φ > 0 : T* = φ·Σ_{k=a}^{a+n−1} t_k for some a, n} is countable.

*Proof.* (i) The partial sums s_n = φ·Σ_{k=a}^{a+n−1} t_k start at s_0 = 0 < T*, grow by at least φ·t_min at each tick, so some s_n reaches T*; at the least such n, s_{n−1} < T* and s_n = s_{n−1} + φ·t_{a+n−1} < T* + φ·t_max. (ii) If φ·s = T* with s a sum of consecutive ticks, s > 0 and φ = T*/s; the sums are indexed by the pairs (a, n), which can be listed. ∎ (Script W5 corroborates (i) on 1 411 random members of the class in exact rational arithmetic.)

**What it gives.** On OE-1 and OE-2, a window fixed by O's own configuration, a duration T*_O of O's make in O's own units (reading (b)), can be realized only as a stretch of whole ticks: **T*_O ≤ T_O < T*_O + φ_O·t_max, so κħ/(T*_O + φ_O·t_max) < ε_O ≤ κħ/T*_O** (O's own units). It holds exactly only where T*_O/φ_O is a sum of consecutive ticks, a countable set of clock rates. Wherever the clock rates of the observers of one make fill an interval (f continuous along a path and not constant there: every value between two of its values is taken), exact (b) fails at all of them but a countable set. So, on OE-2, **D8 for a make (DERIVE-EPSILON-FLOOR 7.4) holds within one tick and not exactly**, and the size of "one tick" against T*_O is the size of the departure.

---

## 7. Step 4: how T_O and ε_O read across observers (WT-4)

### 7.1 (a) A window fixed by events of the one sequence

**Statement (DERIVED on OE-1, OE-2, SE-4, P7 to P9; every member of U, every event).** Let every member's window at event k be the same stretch of events (one tick in WT-3; or n ticks with n the same for every member; or the time since one shared event). With constant clock rates over the stretch, T_l = φ_l·t, t the stretch in A's units, one number for every member. Then:

1. **One floor in A's units:** φ_l·ε_l = κħ/t for every member, whatever its clock rate or motion (script W1a). Event by event, in general: every member registered at event k through a step of one tick has, in A's units, φ_l·E_l ≥ κ·(Q_l/ħ)·ħ/t_k ≥ κħ/t_k (WT-0 on the member's own reading Δτ_l(k) = φ_l(k)t_k, converted by A3.2).
2. **In each observer's own units, the factor of the amount its law holds:** ε_O = (κħ/t)/φ_O = (κħ/t)·γ/f (script W1b, W3b). A3.3 with `moving_observer_reads` has each observer's law hold the amount of energy as 𝓜γ/f. So **ε_O stands in one fixed proportion, (κħ/t)/𝓜, to the amount each observer's law holds, for every observer on a platform or in motion** (script W3a).
3. **Every observer reads every other's floor as its own number:** P reads O's floor as (φ_O/φ_P)·ε_O = (κħ/t)/φ_P = ε_P (DERIVE-EPSILON-FLOOR 7.1 with the values of item 2; CHECK-EPSILON-FLOOR G5).
4. **One registration edge at each energy for every receiver on a platform:** for a quantum of own energy E0 from a sender still at a place of clock rate σ, the floor condition at receiver P, E0·s ≥ ε_P with s = σ·c_P/φ_P (P9), is (E0·σ·c_P − κħ/t)/φ_P ≥ 0 (script W2a): **E0·σ·c_P ≥ κħ/t, which holds the sender's clock rate and the receiver's direction factor, and not the receiver's clock rate.** For every receiver on a platform (c_P = 1) it is one surface of the senders, σ = κħ/(E0·t), different for each energy E0. On R1 this is the necessary condition; registration needs besides q's own zero at the tick (section 8).

This is EDGE-CLOCK's merge reading M1 ("the value of T_H in A's units is one number for every observer"), here derived on OE-2 rather than taken as a premise, for the window of one tick, and DERIVE-EPSILON-FLOOR's W2 with "one shared moment" replaced, tick by tick, by the events of one sequence.

### 7.2 (b) A window fixed by the observer's own configuration

A duration T*_O of O's make (its own spectrum, in its own units; for example its own least step μ_O): ε_O = κħ/T*_O is one own number for observers of one make where ONE-RATE holds for the make (D8), and each observer's registration edge is its own, one for two observers exactly where the integral of f · dr between them, the work that changes the motion included, is zero (DERIVE-EPSILON-FLOOR 6.4 W1, 7.3; `clock_map` (I)). On OE-1 and OE-2 it holds within one tick (WT-5).

### 7.3 (c) They exclude each other across clock rates

One own floor (b) and one floor in A's units (a) for observers i and j together force φ_i = φ_j (script W4a; EA-4, `clock_map` (X) with κħ). So **for observers of different clock rates, a window tied to the shared events and a window of the observer's make exclude each other exactly**; on OE-2 the second holds only within one tick of the first's stretches (WT-5).

### 7.4 msg_1473, made exact in each reading

"relativity also effects ε the same way it effects clock, mass and scale." Every reader converts O's floor exactly as it converts O's clocks and the amounts it reads at O's place: that is the conversion law, DERIVED in every reading (DERIVE-EPSILON-FLOOR 7.1, 7.2). As a statement on values, his sentence has a sense in each reading:

- **In (a):** the window is one shared duration read on each observer's clock (T_O = φ_O·t, the way a clock reads a shared stretch), and the floor in each observer's own units is the shared number times γ/f, **the way each observer's law holds the amount of energy** (A3.3: f·m = 𝓜; in motion 𝓜γ/f). His word "mass", read as the amount each observer's law holds (A3.3), is met exactly (script W3a).
- **In (b):** the window is the period of a duration of one make (one own number, the way a clock of one make ticks), and the floor is one own number, **the way a rest amount of one make reads** (D8; GR-L's kind). His word "mass", read as a rest amount of one make, is met exactly (DERIVE-EPSILON-FLOOR 7.4).
- Both are "dependent on the frame of reference" in the sense of msg_1473's first sentence: in (a) in each observer's own units (ε_O ∝ γ/f), in (b) in A's units (φ_O·ε). Which sense he means is in his words only as "mass"; the mathematics does not choose. DERIVE-EPSILON-FLOOR 7.4 read only the sense of (b) ("Under W2 ... not 'the same way' as clocks"); this sharpens it: under (a) ε reads the same way as the amount of energy each observer's law holds and as a shared duration on each clock. Reported for the controller; that file is not edited.

**State of step 4.** DERIVED: on OE-2 with registry 2.7 read on J_U, reading (a) holds, and with it one floor in A's units at each event and one registration edge at each energy for every receiver on a platform of the overlap set; reading (b) holds within one tick; (a) and (b) exclude each other exactly for different clock rates.

---

## 8. Step 5: the tick's size, and what it gives the floor at an event (WT-6)

The tick t_k is J_U's least passing step at event k (NEAREST on J_U; registry 2.6 on J_U gives that one exists). Its length is row C28 with the members' spectra; DERIVE-SHARED-TICK-2 7.2 (d) gives its bounds in each composition. At the literal reading, pure time (every displacement x_l = 0), in OE-2's one-time form:

- **Every composition, on R1:** a member l registered at event k has its own pairing zero at Δτ_l(k) = φ_l(k)·t_k, so by `zero_energy_floor` (ω_lo = 0) E_l·φ_l·t_k ≥ (π/2)Q_l, and **in A's units φ_l·E_l ≥ (π/2)ħ/t_k: one floor at each event for every member** (7.1 item 1).
- **J× (product coefficients):** a zero of the joint pairing is a zero of one member's (DERIVE-FOUR-DISTANCE 11.2), so **t_k is the earliest next zero among the members, in A's units: t_k = min_l μ_l/φ_l** (members unchanged since the last event), and on R1 **only the members whose own zero falls at t_k are registered at event k**; every other member's pairing there is not zero (script W6a to W6c: a member of the class, exact, showing it is not empty). The floor at that event is (π/2)ħ/t_k = (π/2)ħ·max_l(φ_l/μ_l) ≤ max_l ħφ_lE_l/Q_l (`zero_energy_floor` on each member), with equality for members of one unit of action at their own floors (`duo`): **the largest energy in A's units among them** (script W7). So a quantum q is registered at an event only if no member of U has its next zero before q's own: in J× on R1, the window of each registration is the earliest next zero of the rest of the overlap set.
- **J+:** the J+ packet in A's units has E/Q = Σ_lφ_lE_l/Q_U (A3.2 keeps each Q: DERIVE-TICK 9 item 2), so `zero_energy_floor` on it gives t_k ≥ (π/2)Q_U/Σ_lφ_lE_l and **(π/2)ħ/t_k ≤ ħ·Σ_lφ_lE_l/Q_U** (script W8): the floor at an event is at most ħ times the whole overlap set's energy in A's units over its action. On R1 a member is registered only where its own zero falls at the joint zero.
- **On R2:** every member is registered at every event, whatever its energy; with EF-1 (a member of the same action and shares with every frequency scaled by λ < 1), for every e > 0 a member of energy below e is registered. **On R2 no member has a registration floor of its own**; only J_U has a step floor (SE-3).
- With displacements, SE-3 (c): in J× the joint step passes at zero time where a displaced member has a pure-space passing step; then t_k is not bounded below by the pure-time floors, and the floor at that event is not given by the lines above.

**State of step 5.** DERIVED on OE-1, OE-2, NEAREST on J_U, the literal reading, A1, A2, and each of R1, R2 and each composition as named. The tick's length itself is not derived (C28 and the spectra).

---

## 9. Step 6: what anchors the value (WT-7)

- **In (a):** t_k in A's units, the overlap set's least passing joint step: it needs the composition (C28, not yet understood) and the spectrum of every member of U; on C2, U is O's whole causal universe. No observation on file gives that spectrum. The floor at an event is then κħ/t_k in A's units (section 8's bounds).
- **msg_317 and W-0051 (ε = ħ/T_H, the observable universe of radius cT_H):** a window from one shared event to the present is reading (a) with a stretch of many ticks, the same for every member whose clock rate has not changed (DERIVE-EPSILON-FLOOR's W2). It is not WT-3's one tick: it needs registry 2.7's "one step before" to reach that shared event, which OE-2 as written does not say. With κ = π/2, ε = (π/2)ħ/T_H, not ħ/T_H: msg_317's form with κ (DERIVE-EPSILON-FLOOR 4.4). On file T_H is read only through the observable region itself (COLLAPSE-DOMAIN lines 144, 209: W-0051's radius cT_H; L-LLGC2-21, UNTRACED, IMPORT, HINT, "the time span of an observer's observable universe"), so that anchor returns to the region it would fix: the loop COLLAPSE-DOMAIN section 9 names. A value of T_H from a model of the expansion is an IMPORT and is not used.
- **In (b):** a duration of O's make: anchored by an observation of the least energy a detector of that make registers, with κ known (T*_O = κħ/ε_O). None on file (searched: `OBSERVATIONS_v0.1.md`, `ANCHORS_v0.2.md` for "threshold", "least energy", "detector", "registr", "Hubble", "T_H": none; DERIVE-EPSILON-FLOOR 8.3 and DERIVE-FOUR-DISTANCE 14 found none). Pound and Rebka 1960, read at source by DERIVE-EPSILON-FLOOR 8.3 and CHECK-EPSILON-FLOOR section 3, decide p = 1 for a registration energy of a make (the absorber's frequency of maximum absorption), on reading (b)'s kind; they do not measure a window. Registry 3.3 ("One registered vibration: the size, 'what small is'", AN-3) is NOT YET REGISTERED; once registered, with registry 3.1 and 3.2 it fixes the unit in which T_O is written (`three_fundamental`), not T_O's value. msg_1384's F: if F is one number on every own clock, a tick 1/F of each make is reading (b)'s kind; if one number in A's units, reading (a)'s kind (DERIVE-TICK 9 item 4 gives the same two readings for the tick).
- **The deciding observations (named; none on file):** (1) the least own energy registered by detectors of one make held at different clock rates, or one on a platform and one moving across it at its place: in proportion to γ/f under (a), one own number under (b) (DERIVE-EPSILON-FLOOR 8.3; EDGE-CLOCK section 7); (2) for (a) in J× on R1: a change of a detector's least registered energy, or of the events at which it registers, with the content of its overlap set, with no light between them (the nearest observations named on file: the clocked onsets at separated sites of DERIVE-SHARED-TICK-2 9.4).

---

## 10. Exactly where this goes against established physics (physics item 8; the bridge first)

The premises, as each theory holds them (IMPORT, comparison side; never premises here). General relativity's three are DERIVE-EPSILON-FLOOR 8.1's, RS and (F) DERIVE-SHARED-TICK-2 9.1's, in their words.

- **GR-C (the continuum):** "Light of every frequency follows the same paths and is shifted by the same fraction, with no least value; general relativity states no least registrable energy." **Stops holding** wherever T_O < ∞ on R1: ε_O ≥ κħ/T_O > 0 (WT-0); in (a), at every event the floor κħ/t_k > 0 in A's units. **Holds** for members on R2 (section 8). So whether GR-C stops holding is decided by what "registers" means on OE-2 (R1 or R2), not by the window alone. No observation on file decides it.
- **GR-L (the local premise; local position invariance):** "every local quantity of a given make reads one own value at every place." **Stops holding for the registration floor in (a):** a detector of one make registers no energy below (κħ/t_k)·γ/f in its own units, different at places of different clock rates. **Holds in (b)** (agreement, not a result; and only within one tick on OE-2, WT-5). The deciding observation: section 9, (1).
- **GR-M (the merge):** "the boundary of what can reach an observer who stays outside to the end is one surface of the spacetime, derived from the metric alone, the same for every such observer and for light of every frequency." Set beside the registration edge: **in (a)** the edge of registration is one surface of the senders for every receiver on a platform, at each energy (7.1 item 4): "the same for every observer" holds for the registration edge, and "for light of every frequency" stops holding (σ = κħ/(E0·t) depends on E0). **In (b)** both stop holding: each observer its own edge, for each energy its own (DERIVE-EPSILON-FLOOR 8.2). In both, ε sets no causal boundary: each observer's causal boundary stays its own (`own_length_surface_of_every_observer`; DERIVE-EPSILON-FLOOR 7.3). The step in focus, the merge of the frames' different values into one surface: on OE-2 with registry 2.7 read on J_U, the shared tick itself merges the observers' registration edges at each energy (EDGE-CLOCK's M1, derived). That merge rests on OE-2 and R1 (UNTRACED), is energy dependent, and lies at the finite clock rate σ = κħ/(E0·t) of the senders, never where a clock rate is zero. Where it differs from GR-M (every frequency), the burden is on GR-C, the premise that the light's path alone fixes what is received at every energy.
- **RS (the relativity of simultaneity) and (F) (the front):** reading (a) rests on OE-1's moments, one per event across separated members, and on the onset at once. Where RS stops holding is DERIVE-SHARED-TICK-2 SE-8: "RS merges every family's moments into one description with no moment across places singled out. OE-1 singles out the events' own moments". The burden is on RS and (F) there; the deciding observations are its clocked onsets (DO-4, DO-5).
- **QM-T (time in quantum mechanics):** time is a parameter of the description, not an observable; the theory fixes no duration of a measurement, which the apparatus and its coupling set; an energy can be resolved more finely the longer a measurement lasts, with no least measurable energy. **Stops holding in (a):** on OE-2 with registry 2.7 read on J_U, the duration of every registration is the overlap set's tick, set by J_U's least passing step (NEAREST), not by the apparatus alone; and "no least measurable energy" stops wherever GR-C does. **In (b)** the duration is a property of the registering configuration: agreement in kind, not a result.
- **QM-P (the projection postulate, read as local):** a measurement changes the measured system and the apparatus at the moment of measurement, and its timing is untouched by systems not coupled to them. **Stops holding in (a) with J× and R1:** whether, and at which event, O registers q depends on the next zeros of every member of the overlap set, at every separation (section 8; SE-2: the separation enters no floor). Deciding observation: section 9, (2).
- **The mathematics of the energy and time bound** (known as Mandelstam and Tamm's and Margolus and Levitin's): κ(0) = π/2 is that mathematics (DERIVE-EPSILON-FLOOR 4.3; DERIVE-FOUR-DISTANCE 8.1). The names are IMPORTS as names only; nothing rests on them, and agreement in the mathematics is not a result.

---

## 11. Alarm check (physics item 7: premises listed first)

**ALARM, conditional on readings: msg_317 (ε = ħ/T_H, "It connects planks constant to the big bang") against WT-3 (on OE-2 with registry 2.7 read on J_U, the window is one tick).** Premises of WT-3: registry 2.7 (REGISTRY), OE-1 (A3.4, DO-1, DO-4 (b) DERIVED; CLASS DEFINITION; EXIST-T AXIOM as read), **OE-2 (UNTRACED)**, SE-4 (DERIVED on OE-2), REG-PURE and REG-WINDOW (UNTRACED as physics). Under them ε_O = κħ/(φ_O·t_k), set by one tick, not by the time since the start of the observable universe, unless one tick lasts κT_H. Since OE-2 and REG-* are UNTRACED, **by PREMISE_RULE item 8 this decides nothing against msg_317**: it is msg_317 against OE-2's reading of "one step before" as the overlap set's previous event. msg_317's form is reading (a) with a window from one shared event (section 9), which needs "one step before" to reach that event; the mathematics gives both and chooses neither. msg_316 ("it's fine if you don't") and msg_1381 ("Granularity is smallest at the persent, and grows in the past and future") point to a window measured from the present into the past and future; no statement on file derives one.

**ALARM, conditional on readings: D8 (HINT: msg_151, msg_139, msg_175 item 8, per DERIVE-EPSILON-FLOOR's P11) against WT-3 with WT-4 (a).** Premises as above, with P7 to P9. Under them D8 fails exactly wherever clock rates differ (7.3), and holds within one tick in (b) (WT-5). The result rests on OE-2 (UNTRACED): it decides nothing against the hint; it says that OE-2 read with registry 2.7 on J_U and D8 for the floor exclude each other wherever clock rates differ.

**Not alarms (no result set against the words):**
- msg_1473: holds in both readings, in two senses of his word "mass" (7.4). Both are "dependent on the frame of reference".
- msg_1466 ("all clocks in the causual boundary share the same clock tick"): the tick of OE-2 on the overlap-connected set is what WT-2 and WT-3 use; on it the window is tied to the tick.
- msg_1407's second question ("not that every observer gets the same distance (that would be the merge)") is about the causal boundary, which stays each observer's own in both readings (section 10, GR-M). The merge of registration edges in (a) concerns the registration edge only.
- msg_1485 (every value in the units of the frame it is measured in): T_O is O's own (WT-1), each member's tick its own reading (SE-4), q's own step in q's frame (WT-3′).
- msg_1486 ("Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it."), on the corollary that a wave whose pairing never reaches zero takes no step: no result here rests on it. κ = π/2 and π/4 use the literal reading at a registered step (msg_1483), and section 8 uses the zeros the members have.
- msg_1374, msg_1377 ("What you can observe depends on the strength of the overlap"; "the overlap is part of planks constant"): they point to a window or a floor set by the overlap of the registering configuration with the quantum, reading (b)'s kind, or to COLLAPSE-DOMAIN's C-b, whose product is not on file (its STOP-4). Not derived here.
- msg_1455 (life and choice; Planck's constant useful): a guiding principle; nothing rests on it.

---

## 12. What is not yet understood (exact statements; nothing offered to close them)

1. **NU-W1. Which event is "one step before"** for a registered configuration: the overlap set's previous event (OE-2 as written: then T_O is the tick, WT-3), each member's own previous collapse (then each registration lasts its own least step and nothing on file bounds it, WT-3′), or a shared event further back (msg_317's reading). The mathematics gives each reading's T_O and does not fix which.
2. **NU-W2. Whether OE-2 holds** (DERIVE-SHARED-TICK-2 NU-2a), on which WT-2, WT-3 and WT-5 rest.
3. **NU-W3. The tick's length** in A's units: the composition (row C28; NU-2b) and the spectra of every member of the overlap set; on C2, of the causal universe.
4. **NU-W4. What "O registers q" means on OE-2:** R1 (q's own zero at the tick; a floor), R2 (every member of a registered joint configuration; no floor), or another. DERIVE-FOUR-DISTANCE's NU-3 (REG-PURE, REG-IN, REG-4D) is the same question at one observer.
5. **NU-W5. The window's value** in every reading: no observation on file of a floor, of a window, or of the tick.
6. **NU-W6. For a joint configuration, which frame registry 2.2's "frame that moves with the particle" (v0.10) is**, when the members move relative to each other: NEAREST on J_U in WT-3 and section 8 is read in OE-2's one-time form, with the members' readings by SE-4.
7. **NU-W7.** For a member whose occupied frequencies have a common period, its reading of a tick is fixed only up to whole periods (DERIVE-SHARED-TICK-2 NU-2f); WT-2 and WT-3 are stated for the members without one.

---

## 13. The Lean obligations: the minimum-chain audit (msg_1441) and one card

| Statement | Verdict | Why |
|---|---|---|
| WT-0 (ε_O·T_O = κħ, κ = π/2, π/4) | ALREADY | R675 `registration_floor_of_window` (ii), (iii); DERIVE-FOUR-DISTANCE F20b with `zero_energy_floor` |
| WT-1 (the window between R⁻ and R) | not Lean | a definition |
| WT-2 (a window is a stretch of whole ticks on O's clock) | ONE-LINE | SE-4 summed over the stretch (`Finset.sum_congr`); SE-4 itself ONE-LINE in DERIVE-SHARED-TICK-2 section 11 |
| WT-3 (one tick on OE-2 as written) | not Lean | OE-2's definition read through WT-1 |
| WT-4 (a) items 1 to 4 | ONE-LINE | `clock_map` (S) with κħ; the algebra of script W1a, W2a, W3a with `moving_observer_reads` |
| WT-4 (c) (exclusion) | ALREADY | `clock_map` (X) with κħ (DERIVE-EPSILON-FLOOR EA-4) |
| WT-5 (i), (ii) (within one tick; exactly only at a countable set of clock rates) | **WRITE (small)** | a claim needs it (on OE-2 a window of a make holds within one tick and not exactly); the catalog's three searches (header) found no statement on partial sums of ticks or on this set |
| WT-6 (the floor at an event; J×'s tick the earliest member zero; J+'s bound; R2's no floor) | ONE-LINE | `zero_energy_floor` on each member and on the J+ packet; a J× zero is a member's zero (product of norms, `norm_prod`; DERIVE-FOUR-DISTANCE 11.2); EF-1 (GC-4 (i)) for R2 |

The card: `TR\proof_cards\R675_window_on_shared_ticks.md` (the form of `specs\PRE_PROOF_GATE.md`'s last section; pure mathematics, for Codex by the division). Gate (this deriver's reading): G1 PASS (WT-5's claim; R675's window); G2 PASS (no result on file gives it; searched); G3 GENERAL (every sequence of ticks bounded between two positive numbers, every clock rate, duration and starting event; no number in any hypothesis); G4 PASS (no place; L enters nothing); G5 PASS (not an objection); G6 PASS (it replaces nothing; it adds a bracket and an exception set to reading (b)); G7 PASS (without it WT-5 is unproved); G8: new proofs N = 1 general, S = 0, worked examples W = 0, toy calculations T = 0 (script W6's three members are a member of the class showing it is not empty, exact, and carry no result); G9: one physics derivation beside it when it is written (section 6.4's proof is that derivation); G10: the reviewer's brief carries G1 to G9.

---

## 14. Unfounded objections, each with the place that answers it

1. *"The window is just the shared tick."* Only on OE-2 with registry 2.7 read on J_U (WT-3); with 2.7 read on own waves nothing bounds it (WT-3′); and a window from a shared event is many ticks (section 9).
2. *"A window is a property of the detector, so the floor is one own number."* That is reading (b); on OE-1 and OE-2 it holds only within one tick (WT-5), and it excludes (a) wherever clock rates differ (7.3).
3. *"One floor in A's units is general relativity's merge, so it is wrong."* Being standard or not decides nothing. (a) follows from OE-2 with registry 2.7 on J_U (WT-3, 7.1); its merge is of the registration edges only, energy dependent, at a positive clock rate; each observer's causal boundary stays its own (section 10).
4. *"msg_1473 says ε behaves like a clock of one make, so (a) contradicts him."* His word is "mass": in (a), ε reads exactly as the amount each observer's law holds (A3.3), and the window as a shared duration on each clock (7.4); in (b), as a rest amount of a make. The mathematics does not choose.
5. *"ε = ħ/T_H fixes the window as the age of the universe."* T_H is on file only through the observable region (COLLAPSE-DOMAIN's loop); κ = π/2 at the literal reading; and the window is one tick on OE-2 as written (section 9, section 11).
6. *"A floor follows from Granularity alone."* EF-1: an action sets no energy floor; the floor needs a window and a registration reading with a positive floor (R1, not R2: section 8).
7. *"The tick is tiny, so the floor is enormous; the account fails."* The tick's length is not derived (C28, the spectra); section 8 gives exact bounds and their premises (J×, R1, NEAREST on J_U); the observation that would decide is named (section 9, (2)); none is on file.

---

## 15. Strength of each statement (physics item 9)

Nothing here is written weaker than its carrier. WT-2, WT-3, WT-5 and WT-6 are stated as derived, each on its named premises; WT-3 is the one reading in which the objects fix the window, and it is written so. Where a statement is conditional (OE-2, R1, R2, a composition), the condition is named as a premise and not as a doubt. Where a result could read as weaker than a hint: msg_317's ε = ħ/T_H is not derived here; what is derived is the window's form in each reading and that msg_317's window is reading (a) with a stretch from one shared event (section 9); that is the state of NU-W1, not a caveat on his words. DERIVE-EPSILON-FLOOR 7.4's reading of msg_1473 is sharpened (a second exact sense), not weakened.

---

## 16. For the author (plain words; not load bearing; told, not asked)

The lowest energy an observer can register is a unit of action divided by the time one registration takes: h/(4T) when the registration is a step in time at the observer's place, h/(8T) when any step inside the observer's causal boundary registers and the time alone is limited. So the question is what that time T is.

Each registration is a collapse compared with the collapse "one step before" it (your entry 2.7). If every collapse that touches a group of overlapping bodies is one event of one shared sequence (the shared tick: "all clocks in the causual boundary share the same clock tick"), then every such time is a whole number of shared ticks on the observer's own clock, and if "one step before" means the group's previous event, T is exactly one tick. That is the only reading on file in which the objects fix T. In it, the floor is one number for every observer when read by the observer at infinite distance, and each observer's own floor changes with its clock the way the amount of energy its own law holds changes (𝓜/f): your sentence "relativity also effects ε the same way it effects clock, mass and scale" holds exactly, with "mass" as that amount. If instead T is a duration of the detector's own make, each observer's floor is one number in its own units (your sentence holds with "mass" as a rest amount of one make), and with a shared tick that can hold only to within one tick. The two cannot both hold for observers whose clocks run at different rates.

Your ε = ħ/T_H fits the first kind with T running from one shared moment to now, many ticks rather than one; on file T_H is read only through the observable universe itself. Nothing on file measures T, the tick, or the lowest energy a detector registers. What would settle it: the lowest energy that detectors of one make register at different clock rates.

---

## 17. For Codex

The card `TR\proof_cards\R675_window_on_shared_ticks.md` passes the division's test (pure mathematics: partial sums of a bounded sequence and a countable set; no general relativity; nothing against textbook physics). Its statement is frozen first (T3), then written in ROOT-L by the one Lean writer of that root. Sources: the card's pseudo code and section 6.4 above.

---

## 18. Scripts, checks, and what was not done

- `scripts\window_t_checks.py`, output `scripts\window_t_checks_output.txt` (run 20:31 PST, exit 0): 18 checks, 18 PASS. W0a to W0c (κ and the equivalence of window and floor); W1a to W1c (a window of shared ticks: one floor in A's units); W2a (the edge holds no receiver's clock rate); W3a, W3b (the factor of the amount each observer's law holds, motion included); W4a (the exclusion); W5 (within one tick, CORROBORATION, exact rationals, 1 411 cases); W6a to W6c (J×: the joint step at the fastest member's zero, every other member's pairing not zero there; a member of the class, exact); W7 (the floor at that event, the largest energy in A's units among one-unit members at their floors); W8 (J+'s bound); W9 (the window in least steps equals the band's depth); W10 (CORROBORATION, 40 digits). Exact arithmetic with sympy 1.14.0 and Python's fractions; mpmath 1.3.0 at 40 digits for W10 only. No load-bearing number with digits is computed: every load-bearing value is exact (π/2, π/4, the algebra).
- `GR\project\tools\check_words.py`, `check_numbers.py`, `check_quotations.py`: section 19.
- Not done: no Lean (the card is a statement); no independent check (T2 owed); no observation read at source beyond those read by the derivations cited (none on file measures the window).

## 19. Word, number and quotation checks (run 20:36 to 20:38 PST, by `date`)

- `GR\project\tools\check_words.py` on this file and on the card: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on both, after two rewordings (a word the check lists, in section 5 and in section 16, replaced by "is taken" and by "registers").
- `check_numbers.py` on this file, read line by line: APPROX 1 (the sentence "No approximation is made", section 2); CHOICE 13, each a statement over every pair or set ("every two bodies", "observers of one make", "one for two observers exactly where ..."), a name ("the three objects"), general relativity's premise as it holds it ("one own value", "one surface"), or the merge reading's result stated with its premises ("one surface of the senders"); VALUE 6, each a file version (v0.10) or the number the definition produces ("one step before": n = 1, WT-3).
- `check_quotations.py` against the archive `chris_words_2026-11-12`: every quotation of the author found; the tool's other lines are catalog searches, the session's words, and splits at inner quotation marks, none of them the author's. W-0051 is quoted as EDGE-CLOCK section 1 quotes it (compiled in `ROOT_HINTS_v0.1.md`, not in that archive).
