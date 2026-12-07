**State: DONE, not yet independently checked.** Monday 7 December 2026, read from 05:08 PST, scratch Lean 05:22 to 05:28 PST, script 05:27 to 05:28 PST, card 05:29 PST, text 05:30 to 05:34 PST, checks 05:32 to 05:34 PST (by `date`). Checks: `GR\project\tools\check_words.py`: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and the card; `check_numbers.py` read line by line (APPROX 1: the sentence "No approximation"; CHOICE 9: "the three objects", "one named observer" (A3.2's conversion, which the number test passes), C2's "every two bodies", MOMENTUM-1's words, one sentence of section 18; VALUE 5: version labels; no number stands in a hypothesis); `check_quotations.py` against both archives: every quotation of the author found in one of the two (its other lines are splits at inner quotation marks, catalog lines, row C63's title and the observation library's words, each labelled as theirs). THEORY_COMMON read (with its read-first list: PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS.md and the Words of COMMON_RULES whole; the article template); `PHYSICS_RULES.md` items 7 to 14 read; GR_PROMPT.md read (every reading names its observer and converts by A3.2; general relativity's and quantum mechanics' premises appear only on the comparison side, labelled IMPORT). Template T1 of `specs\THEORY_STEP_BRIEFS.md` (model `GR\specs\DERIVE-RALL_MESSAGE.md`) with its standing additions (unfounded objections, section 16; the minimum-chain audit before any card, section 15; physics item 11's scope: no load-bearing number is computed; every check is exact or exhaustive over a finite class). **Answer in one line:** at every event at which some member's change of a reading the conservation laws keep (momentum, charge, baryon number) differs from outcome to outcome, the outcome is one joint outcome of the members that exchange, never a tuple of independent own outcomes (B1-1, DERIVED, general, compiled in scratch); so, on the reading that what the Collapse registers is what it leaves (REG-LEFT, UNTRACED), the registered configuration there is the joint configuration of that block, with its own one sequence and the joint floor (OE-2 on the block, DERIVED), and a registration of q by O is membership of both in such a block; what stays UNTRACED of OE-2 is only that members outside the block, and events with no such exchange, belong to the registered configuration (OE-2U). Script `scripts\b1a_overlap_registered_checks.py` (sha256 `f5833836…6787`): "ALL True 20" (output `scripts\b1a_overlap_registered_checks_output.txt`, sha256 `c3b28153…bb1`). Scratch Lean `LEAN\patterns_codex2\derive_b1a\B1aOverlapRegistered.lean` (sha256 `371cf5a8…2639`): three statements, `lake env lean` exit 0, each on `propext`, `Classical.choice`, `Quot.sound` or none; no `lake build`. One card: `TR\proof_cards\B1A_jumps_fixed_of_product_balance.md`. No other file changed; the registry, the register, the lists and every Lean root untouched. No sub-agent, no Codex. **Next:** the independent check (T2), then the minimum-chain audit and the pre-proof gate on card B1A-1.

**Brief:** the coordinator's message DERIVE-B1A (7 December 2026): task B-1a of `reviews\TRIAGE-OBJECTS.md` (lines 89 to 92, read whole, with its "Fundamental gaps" section 9). **Read** (about 3 400 lines; large files by headings and named parts): `PHYSICS_RULES.md`, `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` whole; `WORDS.md`, `COMMON_RULES.md` whole; the article template; `specs\THEORY_COMMON.md`, `specs\THEORY_STEP_BRIEFS.md` whole; the model brief; `reviews\TRIAGE-OBJECTS.md` whole; `derive\DERIVE-SHARED-TICK-2.md` whole (checked and fixed); `derive\DERIVE-TICK-LENGTH.md` sections 0 to 13; `object-granularity\derive\DERIVE-WINDOW-T.md` sections 2, 3, 6, 11, 12; `DERIVE-FOUR-DISTANCE.md` by its headings and NU-3; `object-collapse\derive\DERIVE-STEP-EVERY-WAVE.md` sections 0 to 3a; `DERIVE-SHIFT-OVERLAP.md` sections 0 to 2; `DERIVE-S-PREMISES.md` sections 0 to 3; `DERIVE-ATTACH.md` sections 0 and 1; `DERIVE-SHARED-TICK.md` by search (ISO, SYM, CONN); the registry `THINGS_THAT_JUST_ARE.md` v0.11 whole (never edited); rows C08, C26, C28, C34, C36, C50, C63 of `library\LEDGER_COLLAPSE.md`; register rows R010, R065, R081, R082, R086, R089, R649, R671, R672, R675, R835, R841, R885, R886, R901 (by script); `OBJECT_COLLAPSE_v0.3_candidate.md` COL-9, COL-10, M-6; `OBSERVATIONS_v0.1.md` parts 2c to 2e; the observation library's README (`LEAN\patterns\collapse\collapse-from-observation\README.md`, first part) and the declaration lists of `Joint.lean`, `DomainObservation.lean`, `Momentum.lean` with the MOMENTUM-1 report's section 0; `proof_cards\R081_placement_keeps_pairing.md` (the card's form). **The author's words** read at their archive files (section 1). **Catalog** (THEORY_COMMON 2a), searched, each read at its place: `Catalog: searched "what the collapse registers when bodies overlap joint configuration or each member's own wave"; nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:1110, MSG:1381`; `Catalog: searched "an observer registers a quantum when its own pairing is zero at the shared event"; nearest: MSG:127, MSG:132, MSG:1405`; `Catalog: searched "registration of a particle by another is a collapse of their overlap observation collapses the wave function"; nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:697, MSG:1381`; `Catalog: searched "joint wave of observer and observed particle tested as one wave by the collapse"; nearest: MSG:856, MSG:1381, MSG:846`; `Catalog: searched "whose configuration a registration registers own gap or one tick of the overlap set"; nearest: MSG:1407, MSG:137, MSG:28`; `Catalog: searched "nearest least step read on the joint configuration or on each member's own wave"; nearest: MSG:1102, MSG:868, MSG:1107`; `Catalog: searched "joint configuration registered by the collapse" (Lean kinds); nearest: CollapseFromObservation.Defined.Routes.options, CollapseFromObservation.ChanceCertain, CollapseFromObservation.Domain.DJoint`; `Catalog: searched "one event observation collapse overlap registers" (the author's kinds); nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:1381, MSG:493`; `Catalog: searched "a sum of functions each of one coordinate is zero on a product set so each function is constant" (Lean kinds); nearest: PastZero.expSource_flat_has_constant_segment, MathForCodex1.periodic_ridge_integrals_stationary, MathForCodex1.curve_identities_of_integral_fderiv_eq_zero`; `Catalog: searched "outcomes independent across members so the balance of a kept reading leaves each member's change fixed"; nearest: MSG:1248, SPEC:cosmo-registered-edge:E3, DER:doc3/CIRC_I_GENERAL`; `Catalog: searched "momentum exchanged between two bodies at one collapse event joint outcome correlated"; nearest: OBJ:COLLAPSE:COL-9, OBJ:COLLAPSE:M-6, MSG:1095`. None states B1-1; COL-9 states its first half (section 4.1) and M-6 records MOMENTUM-1's product-and-filter model (section 4.4). Archive searches (both archives, `git grep -i`): "observation is a collapse", "an observation is", "observ… collaps…": msg_714, msg_841, msg_959 (and the management note of msg_694, not his words). Not opened: the first paper, any Downloads folder.

---

# DERIVE-B1A-OVERLAP-REGISTERED · What the Collapse registers when bodies overlap: at every event whose exchange of a kept reading differs from outcome to outcome, one joint outcome of the members that exchange; the registered configuration there the joint configuration of that block, with its own sequence and floor; a registration of q by O as membership in such a block; what stays of OE-2

TR = `TR\`; GR = its parent. REG = the registry v0.11. MR1 to MR4 are the readings R1 to R4 of the author's msg_1489 (CHECK-STEP-EVERY-WAVE 4.8, carried in DERIVE-STEP-EVERY-WAVE 3a), renamed here only to keep them apart from DERIVE-WINDOW-T's registration readings R1 and R2. K-lines are this file's script.

---

## 0. The answers, item by item

**The question of B-1a** (TRIAGE-OBJECTS, word for word): "from the three objects and A3.4, is the configuration the Collapse registers at an event the joint configuration of the overlap set, each member's own wave, or both; what then is a registration of q by O; and under each reading, which observation on file reads differently?"

1. **B1-1 (DERIVED; mathematics on the balance B0 and A3.4; every event, any number of members, every reading the conservation laws keep that adds over the wholes).** If an event's outcomes were tuples of the members' own outcomes with the product of their own odds, every member's change of every such reading would be the same on all its outcomes of positive odds. So wherever one member's change of momentum, charge or baryon number differs between two of its outcomes of positive odds, the event's outcome is **one joint outcome** of that member and at least one other member whose change differs too. Lean (scratch, compiled): `jumps_fixed_of_product_balance` (any finite set of members, any outcome sets, any additive commutative group). Observed members of the class: coincidences below the product of the single rates at a beam splitter (OC-21), correlated annihilation radiation and pair tracks (OC-32), the angle-dependent transfer of light to matter (OC-33): all CITED, no number used.
2. **B1a.1, OE-2 (narrowed).** On REG-LEFT (what the Collapse registers at an event is what it leaves there: the session's reading of entry 2.7's words, UNTRACED, with C63 and msg_714 as HINTS), the configuration registered at every such event is **the joint configuration J_M of the block M of members whose changes are joined** (B1-2), not each member's own wave alone. Its successive collapses are the events that change a member of M (entry 2.2's words, with COLL-OF: a configuration collapses where the Collapse changes it), so entry 2.7 compares J_M with itself at the latest earlier such event, and the joint floor of DERIVE-SHARED-TICK-2 SE-3 holds between them (B1-5): **OE-2 with M in place of U is DERIVED at every exchanging event**. What stays UNTRACED of OE-2 (call it OE-2U): that members outside the block, and events with no varying exchange, are in the registered configuration. Neither the three objects nor A3.4 decide OE-2U (B1-4): A3.4 changes at once what acts on every member, not every member's configuration (msg_1478).
3. **B1a.2, CONN (R082).** Unchanged where it is on file (each overlap-connected component, on OC-1 and C2; "for every arrangement": no). New: for the registered configuration, the Collapse's reach at an event is the block M, not every part; for the odds, every member of one causal universe at once (on file). Section 9.
4. **B1a.3, ISO and SYM (R086).** ISO's converse half is DERIVED: each class's changes of every kept reading add to zero on every outcome of positive odds. ISO itself is not derived: a general counterexample class (two blocks, each balanced and varying, with product odds between them, at one moment) meets A3, B0 and B1-1 and fails ISO; ISO stays a HYPOTHESIS, and what it adds is said (section 9). SYM: SE-4's tick-by-tick form holds for the members of J_M with the same proof (one-time form, UNTRACED, unchanged).
5. **B1a.4, what "O registers q" means.** On the author's description of an observation (O's change differs according to which part of q's wave the outcome leaves; HINTS), a registration is an exchanging event whose block holds O and q (B1-3, DERIVED from B1-1 and that definition): **R-J**. Its window is O's reading of J_M's step (between one tick of U and more, on OE-2: WT-2 holds; WT-3's single tick where U's previous event met M). Neither WINDOW-T's R1 (q's own zero at U's tick) nor R2 (every member at every event) is this relation (section 7.3). On the readings of msg_1489 in which (b) is a test (MR2, MR4), with the outcome leaving q in a part of its earlier wave (PART-LEFT, UNTRACED), q's own wave always overlaps its own past at a registration of positive odds, so entry 2.7 cannot hold on q's own wave there; on the joint J× it holds exactly when O's configuration after has pairing zero with O's before (RG, K4). REG-PURE, REG-IN, REG-4D become conditions on J_M's step, and the registration floor bounds the block's energy, not q's: in J× no floor on q's own energy at all (K5d).
6. **B1a.5, NEAREST (NU-2g).** Registry 2.2's words read NEAREST on the configuration whose next configurations the Collapse draws: J_M at an exchanging event, the member's own wave where the block is one member. NU-2g's clash (K14's class) needs NEAREST on own waves across events where the own wave is not what the Collapse draws on; nothing derived here asks for it. The distance d of a step with one displacement per member, and the frame of J_M's step, stay not yet understood.
7. **Which observations read differently** (section 10): each member's own wave alone, with independent outcomes, reads differently from OC-21, OC-32 and OC-33 (by B1-1); J_M and J_U read alike on every observation on file; they differ on the timing of a detector's registrations against changes of bodies that exchange nothing with it (named, none made); BOTH, on MR2 or MR4 with PART-LEFT, reads differently from every single localized arrival (OC-20).
8. **Physics item 8** (section 11): quantum mechanics' composition on configuration space (QM-CONF) is not used: B1-1 derives the joint outcome from conservation; its projection postulate read as local (QM-P) holds for members outside the block on J_M and stops on J_U in J+ (on file); the relativity of simultaneity (RS) stops at every block whose sites are separated: the balance at one moment of the events' own time is A3.4's, and a family that orders the sites reads the total momentum changing between them (K7, comparison side).
9. **The fundamental gap** (TRIAGE-OBJECTS section 9, rank 2): OE-2 splits into a DERIVED part (the block at every exchanging event) and a smaller UNTRACED part (OE-2U); the new hinge is REG-LEFT, a reading of one word of entry 2.7. Row C28 is not decided: the joint odds an exchanging event needs come either from a joint configuration's own tuple shares (J×) or from Granularity's filter acting on tuples of the members' own options (on file in MOMENTUM-1 and DERIVE-OPT); B1-1 says the filter must then remove a tuple whose entries each pass, which is the author's msg_841 hint in mathematics (section 13).

---

## 1. The author's words (HINTS; read at their archive files, quoted exactly; later words lead)

In `GR\chris_words\`:
- The author (6 December 2026, msg_1466): "Yeah, this is important actually. We already showed that there is a minimum time. Now, imagine that two objects collapse at different intervals, but both at the minimum time from the last collapse. If the clock isn't sync'd, there would be a interval less then the minimum time. So, two particles need to have a sync'd collapse. Then, we can use the transitive argument to show that all clocks in the causual boundary share the same clock tick. It's pretty incredible actually."
- The author (6 December 2026, msg_1478), after the session's paragraph on whether A's collapse is a step of B: "It's not a step of B becaue B didn't do it, A did it."
- The author (6 December 2026, msg_1479): "What if it's one event? That feels to me."
- The author (6 December 2026, msg_1480), quoting the session's sentence on the distance: "It wouldn't matter how far apart they are. Like forces, this happens instantaneously."
- The author (6 December 2026, msg_1460): "yes, at least in the causal universe. There might be some points where it crosses zero, but that's just natural with a wave. So, yes, it's non zero everywhere in the causal universe.  This is what makes it so that there are no two truly independent events in the causal universe."
- The author (5 December 2026, msg_1381): "The first thing to note is that every particle has an overlap with every other particle within the causal boundary (this includes in the past and future). That's what makes them all connected - they literally are connected in m3,1." And: "Now, when a particle collapses, or is observed, it's center of mass changes. When it changes, that effects the overlap of every other particle in the observerable universe. The effect is incredibly tiny, but it is non-zero. The fact that it's non-zero is important."
- The author (6 December 2026, msg_1483): "I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference." And: "The wave function can't interfere with itself at different locations on m3. It also can't interfere with itself on other locations on m1. But, we really need to take the distance as the square of all 4 dimensions."
- The author (6 December 2026, msg_1489), to whether "itself one step before" is (a) the same wave shifted or (b) the configuration as it was before the collapse: "I suppose both are true. It is (a), but (b) is also true."
- The author (4 December 2026, msg_1378), on the overlap as a quantity: "the overlap of the particle observing, and the particle being observed in m3,1."
- The author (4 December 2026, msg_1374): "my gut feeling here is the overlap. What you can observe depends on the strength of the overlap. It feels like it's related to the product."

In the older archive (`PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`), the words behind row C63 of `LEDGER_COLLAPSE.md` (its title, the row's words: "Each census reading is an observation, and an observation is a collapse"; HINT):
- The author (28 November 2026, msg_714), quoting his own definition first: "A record isn't anything. It's just an observation that collapses the wave function"" And: "Yes, and remember that our premise that it collapses everywhere at once and separately in each internal dimension"
- The author (29 November 2026, msg_841): "That said, it's possible that an observation (a photon) creates limitations to what the collapse can be. Basically, you get overlap in internal dimensions, and granularity gives many fewer admissible outcomes via collapse." And: "We've separated collapse (which happens all the time) and why observing something forces the collapse of the  probability density function."
- The author (30 November 2026, msg_856): "Check my logic, but we can only observe things by bouncing particles off them, and look at how the particle changed."
- The observation library's four steps, "as restated and confirmed (msg_846)" (its README): step 2, "An observation is a photon whose wave overlaps the observed wave in the internal dimensions, and whose own outcome differs according to which part of the observed wave it met." (The session's restatement, confirmed by him: HINT.)

**His setup, kept** (PREMISE_RULE item 10): a collapse of overlapping bodies is one event (msg_1479), at once whatever the distance (msg_1480); B takes no step of its own when A's collapse changes B's odds (msg_1478); every wave is nonzero everywhere in the causal universe (msg_1460, C2); an observation is a collapse (msg_714), in which the observing particle's change depends on the part of the observed wave it met (msg_841, msg_856, msg_846). The question is which configuration entry 2.7 tests at such an event.

---

## 2. Notation and the class

- **Members.** Any finite set of bodies (N members, any N; on C2 every body of one causal universe is in one overlap set). Member l: its configuration ψ_l (its wave on M3,1, its internal content held in each mode's coefficient), packet P_l, action Q_l, energy E_l, clock rate φ_l in A's units (f on a platform, f/γ in motion). Nothing here says how any internal space stands to another or to M3,1.
- **An event κ** (OE-1, on file: one moment, a site on every member at once, the same events for every observer). Its outcomes Ω(κ) with odds adding to one; Ω⁺(κ) those of positive odds. Its **collapsing set** S(κ): the members whose configuration the event changes on some outcome of positive odds (DERIVE-SHARED-TICK section 2's S).
- **Kept additive readings:** every reading the conservation laws keep that is a sum of readings each belonging to one whole: the three components of momentum (A3.4), the charge J_Q and the signed baryon number (A3 item 5 of the axioms file), each read in one named observer's units (A3.2): the readings of DERIVE-ATTACH's B0. Energy is not among them as a sum of own readings: A3.1's complete amount holds the terms between wholes (DERIVE-OUTGOING-WHOLES O2 (iii)), each a function of two members' outcomes.
- **The change of member l** of a reading R at κ on outcome ω: Δ_l R(ω), the value just after κ's moment minus the value just before (zero for a member the event does not change). For an event whose outgoing wholes are not its incoming wholes (a decay, a fusion), the outgoing wholes' readings, which add to the incoming reading on every outcome (B0).
- **OWN-SEP (the own-wave reading of what the Collapse draws on):** the outcome is a tuple (o_l) of own outcomes, each o_l among member l's own outcomes of positive odds Ω_l⁺ (fixed by l's own configuration and the arrangement at the moment), with odds the product of the own odds, and each member's change a function of its own outcome, Δ_l R = g_l(o_l). Then Ω⁺(κ) = Π_l Ω_l⁺ (a product of positive numbers is positive).
- **Joint outcome on a set M:** the law of (o_l)_{l∈M} is not the product of its marginals. A **block** of κ: a set of a partition of S(κ) across which the law of the outcome is a product and inside which it is not (the finest such partition).
- **J_M** (DERIVE-SHARED-TICK-2 section 2): the joint configuration of a set M of members, in the compositions J+ (side by side; pairing Σ_l (Q_l/Q_M) p_l), J× (product; pairing Π_l p_l for product coefficients), J∪ (one mode space, coefficients added). Row C28 (which holds) is not yet understood; each is stated where it matters. **E_M**: the events whose collapsing set meets M, in the order of their moments.
- **REG-LEFT:** the configuration the Collapse registers at κ is the configuration it leaves there, its outcome (a reading of entry 2.7's "a configuration the Collapse registers"; UNTRACED as a reading; with row C63 and msg_714, "It's just an observation that collapses the wave function": an observation is a collapse, and what it registers is what the collapse leaves).
- **The class of every statement:** every event, every finite set of members of any form, every arrangement (N bodies of arbitrary form, entering through the clock rates and the rulers the integral of f · dr gives), every outcome set and every odds, every kept additive reading in any additive commutative group (vectors of momentum included), every observer (N observers, N places, N clocks), every composition (each stated). No place is singled out: there is no difference between inside and outside L, and L enters no statement. No approximation: every statement is an identity, an exact inequality or a theorem of finite sets.

---

## 3. Premise table and law list

| # | Premise | Label | Where it acts |
|---|---|---|---|
| P1 | A3.4: momentum is conserved at every moment, and every change acts at once | AXIOM (A3_AND_P0 v0.6; GR_PROMPT section 4) | B1-1 (the changes at one moment add to zero), OE-1 |
| P2 | A3 item 5: the charge and the signed baryon number are kept | AXIOM | B1-1 |
| P3 | A3.2: each reading in one named observer's units | AXIOM | B1-1 (every member's reading in one observer's units), the windows |
| P4 | B0: on every outcome of positive odds, the outgoing wholes' readings add to the incoming reading, for every reading A3 keeps | DERIVED (DERIVE-ATTACH B0; DERIVE-OUTGOING-WHOLES O2 (i), (ii), checked; `collapse_keeps_of_conservation`, on A3 with ROLLS-OCCUR, OBSERVED for energy and momentum per event); its same-moment form is COL-9 ("compensation by −d is required at the **same** T, wherever the two participants are", on file) | B1-1 |
| P5 | OE-1 | A3.4 (AXIOM), DO-1, DO-4 (b) (DERIVED), CLASS (DEFINITION), EXIST-T (AXIOM as read): DERIVE-SHARED-TICK-2's row | B1-1 (the event is one moment), B1-5 |
| P6 | Registry 2.1 (the collapse obeys conservation; it moves content and never removes it; how it works is out of scope), 2.2 (NEAREST; "A step is the move of the whole wave configuration between two successive collapses"; the frame that moves with the particle), 2.3, 2.5, 2.6, 2.7 (v0.11, with msg_1483, msg_1489, msg_1491 and the integrated reading) | REGISTRY (just is) | B1-2, B1-5, B1-8 |
| P7 | REG-LEFT (section 2) | UNTRACED (a reading of 2.7's word "registers"); HINT toward it: msg_714, row C63 | B1-2 and everything after it |
| P8 | COLL-OF: a configuration collapses at an event exactly when the Collapse changes it there (so J_M's successive collapses are the events of E_M) | DEFINITION (the session's reading of 2.2's "two successive collapses"; section 6 shows the rival reading contradicts 2.2's own words) | B1-5 |
| P9 | OBS-DEF: O registers q at κ when O's change at κ differs according to which part of q's wave the outcome leaves | DEFINITION, read from HINTS (msg_841, msg_856, msg_846's confirmed step 2, msg_1378); UNTRACED as physics | B1-3 |
| P10 | PART-LEFT: an outcome leaves a member in the part of its earlier wave at the option it takes (normalized), the parts having pairing zero with each other | UNTRACED (a reading of DERIVE-OPT D-2's "the wave's part there", and of the observation library's step 4) | RG only |
| P11 | ODDS-1: the odds are the share of physical volume, p_i w_i / Σ_j p_j w_j | settled (THEORY_COMMON 2a; `odds_eq_share_of_physical_volume`); its chance premises UNTRACED | RG (positive odds give a positive share) |
| P12 | FILTER-ODDS: odds before a filter the product of own odds, after it the odds times the pass share, renormalized | on file: MOMENTUM-1's hypotheses PRODUCT-ODDS (UNTRACED) and FILTER-ODDS (DERIVED on REGION-ACTION and the chance premises, UNTRACED); DERIVE-OPT's "Granularity removes options; the collapse rolls among what is left" (msg_55, msg_919, HINT) | section 4.4, section 13 |
| P13 | OC-1 (MEET): a collapse of A changes B's odds | DERIVED on the odds' premises (UNTRACED) | B1-4, section 9 |
| P14 | C2: every two bodies of one causal universe overlap | the author's word (msg_1460, msg_1381); JUST IS candidate (row C26) | the extent of U |
| P15 | SE-3, SE-4 (the joint floor; the durations tick by tick on the one-time form) | DERIVED on their premises (DERIVE-SHARED-TICK-2, checked and fixed), with OE-2's comparison: here used with M for U | B1-5, section 9 |
| P16 | CE-KEPT: the centre of energy does not change at an event (MOMENTUM-1's reading of momentum; "its toy has no motion") | UNTRACED as a reading | section 4.3 only |
| P17 | The observations OC-20, OC-21, OC-32, OC-33 (`OBSERVATIONS_v0.1.md` part 2) | OBSERVED, CITED (no primary reading on disk); OC-33 through an IMPORT (E = hν and p = E/c for one ray) | members of B1-1's class; section 10 |
| P18 | Mathematics: finite sums, `Function.update`, the inner product's linearity | mathematics (PREMISE_RULE item 12) | B1-1, RG |
| P19 | RS, (F), QM-CONF, QM-P, SR-P | IMPORT, comparison side only | section 11 |

**Uses of conservation.** A3.1: only through B0's energy part, which B1-1 does not use (the terms between wholes are functions of two members' outcomes). A3.2: every reading of a change in one named observer's units, and every window on the observer's own clock. A3.3: not used. A3.4: the changes at one moment add to zero (momentum), and OE-1 (every change acts at once). A3 item 5 of the axioms file (charge, baryon number): B1-1.

**Law list.**

| Law met | Label | What rests on it | Verdict |
|---|---|---|---|
| B0 | DERIVED on A3 with ROLLS-OCCUR | B1-1 | criterion 1 (on file) |
| REG-LEFT | UNTRACED | B1-2 to B1-8 | to the author's law list as a reading of one word of entry 2.7; nothing offered to impose it (physics item 10) |
| COLL-OF | DEFINITION | B1-5 | the rival reading is shown against 2.2's words (section 6) |
| OBS-DEF | DEFINITION from HINTS | B1-3 | listed |
| PART-LEFT | UNTRACED | RG | listed |
| OE-2U | UNTRACED | SE-5 (c), SE-7, WT-3's single tick of U, TL-3's ν_U, Part IX's registration edge | on the author's list already (DERIVE-SHARED-TICK-2 section 15); now narrower |
| FILTER-ODDS, PRODUCT-ODDS | as on file | section 4.4 | not new |
| CE-KEPT | UNTRACED | section 4.3 only | listed |
| RS, (F), QM-CONF, QM-P | IMPORT, comparison side | nothing | examined in section 11 |

No law is offered to be imposed (physics item 10). Where the derivation stops, section 14 says what is not yet understood.

---

## 4. Step 1: what conservation at one moment leaves to an event's outcome (B1-1)

### 4.1 The changes at one moment add to zero (on file)

A3.4: the total momentum is the same at every moment; A3 item 5: the charge and the baryon number are kept. The total is the sum of the wholes' readings (B0's form). At κ's moment the total just after equals the total just before, so Σ_l Δ_l R(ω) = 0 on every outcome ω that occurs; ROLLS-OCCUR makes that every outcome of positive odds (B0). This is COL-9's same-moment compensation, on file. On OE-1 the event is one moment at every member, so the sum runs over every member at once, at every separation.

### 4.2 Theorem B1-1 (mathematics on B0; card B1A-1)

**Statement.** For every event κ, every finite collapsing set, every kept additive reading R valued in any additive commutative group:
- **(a)** On OWN-SEP, every member's change g_l is the same on all of its own outcomes of positive odds.
- **(b)** If the law of the outcome is a product across a partition of S(κ) into blocks, each block's total change is the same on all its outcomes of positive odds; every member whose change varies shares its block with at least one other member whose change varies.
- **(c)** Contrapositive: wherever some member's change of a kept additive reading differs between two of its outcomes of positive odds, the event's outcome is **joint** on a block holding that member and at least one other member whose change varies: its odds are not the product of odds fixed by each member's own configuration.
- **(d)** The class of (c) is not empty (K2: on a support that is not a product set, balanced changes can vary), and a support that is not a product set does not by itself allow a varying change (K2b): the statement is one direction only.

*Proof.* (a) By B0, Σ_l g_l(o_l) = 0 for every tuple in Ω⁺(κ) = Π_l Ω_l⁺. Fix one tuple o⁰. For a, b ∈ Ω_l⁺, the tuples o⁰ with its l-th entry replaced by a, and by b, are both in the product set, so g_l(a) + Σ_{m≠l} g_m(o⁰_m) = 0 = g_l(b) + Σ_{m≠l} g_m(o⁰_m), and g_l(a) = g_l(b). (b) The same with the blocks as members (a block's total is a function of its own entries); inside a block the total is the same on every outcome, so if one member's change varies, the sum of the others' varies, and one of them varies. (c) is (a) and (b) read backwards. (d) K2, K2b. ∎ The balance to a constant (the outgoing wholes' readings adding to the incoming reading) is an instance: subtract the constant from one member's change. Lean: `jumps_fixed_of_product_balance` (scratch, compiled; any finite type of members, any outcome types, any additive commutative group); `joint_support_allows_varying_jumps` for (d). Exhaustive corroboration: K1, K1v (not load bearing).

### 4.3 Its members on file, and the centre of energy

- **Observed members** (OBSERVED, CITED; no number of them is used: each is a member of the class (c) is about, not a worked example):
  - OC-21: "Triggered single-photon detections on the two sides of a beam splitter are strongly anticorrelated." With independent own outcomes the odds of both detections are the product of the single odds, positive when both are (K3a); a law with both singles positive and no coincidence is not a product (K3b). Here the joint law is read directly.
  - OC-32: pair production's "oppositely curving tracks" and Wu and Shaknov's "correlated annihilation radiation in counters": the outgoing wholes' momenta vary from event to event and add to the incoming reading on each (B0).
  - OC-33: Compton 1923, "scattered spectral peaks against angle": the energy and momentum a quantum leaves with vary with the angle it leaves at, and the matter it met takes the rest on each outcome (through the IMPORT the file names).
- **On CE-KEPT** (UNTRACED): the energy moment Σ_l E_l x_l is a kept additive reading (vectors), so every event whose outcome moves some member's centre by an amount that varies with the outcome (msg_1381: "when a particle collapses, or is observed, it's center of mass changes"; OC-20's single arrivals at different places) is joint with another member whose centre moves by a varying amount. This corollary rests on CE-KEPT and nothing below uses it.

### 4.4 Where the joint odds come from: two routes on file, neither chosen

- **The joint configuration's own tuple shares.** In J× the modes are tuples (j_1, …, j_N) with one coefficient each; their shares are a law on tuples, a product exactly where the coefficients are (DERIVE-SHARED-TICK-2 K3). An entangled joint wave (DERIVE-C2's JOINT; `Joint.lean`'s `joint`) gives non-product tuple odds of its own.
- **Granularity's filter on tuples of own options** (FILTER-ODDS, MOMENTUM-1): product odds before, times a pass share g on tuples, renormalized. Its support is {o ∈ Π_l Ω_l⁺ : g(o) > 0}. By B1-1, a varying exchange needs this set not to be a product set: **the filter must remove some tuple whose entries each pass in some other tuple**: Granularity reads the members together at every varying exchange. MOMENTUM-1's filter (removing the tuples with both bodies at one place) is such a filter. In words, this is the author's "an observation (a photon) creates limitations to what the collapse can be … granularity gives many fewer admissible outcomes via collapse" (msg_841): the agreement is noted and is not a result.
- J+'s packet shares are shares of single members' modes ((Q_l/Q_M)·p^l_j for member l's mode j); they hold no law on tuples. So in J+ the joint odds of an exchanging event are not the shares of the joint packet: they come from the filter or from something else. Which route the Collapse's odds take is row C28 with B-2 (options); B1-1 decides neither.

**State of step 1.** DERIVED: B1-1 for every event and every kept additive reading (mathematics on B0); its observed members; the two routes for the joint odds, each with what B1-1 requires of it.

---

## 5. Step 2: what is registered at an exchanging event, and what is not decided

### 5.1 B1-2 (DERIVED on B1-1 and REG-LEFT)

At every event at which some member's change of a kept additive reading varies with the outcome, the configuration the Collapse leaves is one outcome of the joint configuration J_M of a block M (at least two members, B1-1 (c)). On REG-LEFT this is the configuration it registers. Each member's own wave after the event is a part of the registered configuration, not what the outcome is drawn on. So, at every such event:
- **joint:** forced, for the block (DERIVED on B0, B1-1 and REG-LEFT);
- **each member's own wave alone:** excluded (B1-1 (a));
- **both** (entry 2.7 also on each own part): not excluded by A3; section 7.2 decides it on the readings of msg_1489 where (b) is a test.

At events at which no member's change of a kept additive reading varies (each change the same on every outcome, or none: the collapse that happens at all times between exchanges, entry 2.3; a phase map that moves no density), A3 does not decide: OWN-SEP meets B0 there (every own change zero on every outcome, product odds), and so does a joint outcome. msg_1478's case is of this kind at B: A's collapse changes B's odds and not B's configuration, so B is in no block of that event, and B takes no step of its own (kept).

### 5.2 B1-4: the block J_M or the whole overlap set J_U (OE-2U), not decided

- **What A3.4 gives.** Every change acts at once: DO-1 puts at κ's moment the onset of every quantity the arrangement sets, at every member (on file), and OC-1 changes every overlapped member's odds at once. These change what acts on a member outside the block, not its configuration (msg_1478). So A3.4 does not put a member outside the block into the registered configuration, and does not keep it out.
- **What the mathematics gives** (members outside the block turn freely between collapses; EVOL, DERIVED on free families):
  - J×: |p_{J_U}| = |p_{J_M}| · Π_{l∉M} |p_l| ≤ |p_{J_M}|, so every passing step of J_M is a passing step of J_U; at the literal reading, every zero of J_M is a zero of J_U (K5a). J_U also passes at the zeros of members outside the block.
  - J+: neither inclusion. For every W, w > 0 and every split of the action: a block with its zero at π/W and a member outside it of one frequency give J_U a pairing of modulus Q_F/(Q_M + Q_F) > 0 there (K5b); a block of one member with frequencies 0 and 2w (pairing 1 at π/w) and a member outside it of frequency w, equal action, give J_U the zero that J_M has not (K5c).
- **The observation that could decide:** the timing of a detector's registrations against changes of bodies that exchange nothing with it at those events (DERIVE-WINDOW-T 9 (2), named; none on file). On J_M those bodies enter no step of the detector's registered configuration; on J_U in J+ every one of them enters the tick (TL-3).

**State of step 2.** DERIVED: B1-2 on REG-LEFT. Not decided by the three objects and A3.4: OE-2U (B1-4), stated in both directions with what each composition gives.

---

## 6. Step 3: the step of the registered joint configuration, and the synchronised collapse (B1-5)

**Statement (DERIVED on B1-2, COLL-OF, registry 2.2 and 2.7, and SE-3 with M for U).** Let κ be an exchanging event with block M.
- **(a) Its successive collapses.** By COLL-OF, J_M collapses at exactly the events of E_M (each changes some member of M, hence J_M; an event that meets no member of M leaves J_M to its members' free turning). The rival reading, "the events at which M is the whole collapsing set", makes the move of J_M between two such events hold a change the Collapse made to a member of M in between; then the two are not "two successive collapses" of J_M in 2.2's words. So J_M's sequence is E_M: **OE-2's one-sequence structure, with M for U, DERIVED at κ** (it was a premise for U).
- **(b) Its comparison.** J_M is registered at κ (B1-2), so registry 2.7 compares it with itself one step before, at κ⁻_M, the latest earlier event of E_M, and one step after, at κ⁺_M, the next event of E_M ("one step before" is the compared configuration's own previous collapse, msg_1478 with msg_1489, as DERIVE-WINDOW-T NU-W1 reads it).
- **(c) The floor.** SE-3 (a) to (d) applied to J_M (cited, with every condition it carries: pure-time steps; in J+ a displaced share below (1 − η)/2; on CB-INSIDE the four-dimensional form; the literal reading η = 0 where it is used): the step from κ⁻_M to κ, and from κ to κ⁺_M, is at least J_M's joint floor at its displacements, **at every separation** (SE-3 (d): no term holds the distance between members). So no event that changes a member of M lies within that floor of κ, on either side.
- **(d) msg_1466, for every exchanging block.** Two members that exchange at κ cannot each have collapsed "at different intervals" within the joint floor of κ: their collapses before and after κ are at least that floor away. This is his "sync'd collapse", DERIVED for every block of an exchanging event **without OE-2** (on REG-LEFT and the conditions of (c)). His "all clocks in the causual boundary share the same clock tick" for members outside every block is SE-5 (c) on OE-2U, on file and unchanged.

What it changes on file (listed for the controller; no file edited): SE-3, SE-5 (a), (b), SE-6 with M for U; TL-1 and TL-3 with ν_M (the block's frequency law) for the step of J_M; WT-2 and WT-3 with J_M's step; each now rests on REG-LEFT (UNTRACED) at every exchanging event instead of on OE-2 (UNTRACED). Their forms for U keep OE-2U.

**State of step 3.** DERIVED on the premises named.

---

## 7. Step 4: what a registration of q by O is (B1a.4)

### 7.1 B1-3: R-J (DERIVED on B1-1 and OBS-DEF)

On OBS-DEF, O's change at κ differs according to which part of q's wave the outcome leaves; O's change is a change of a kept additive reading (msg_856: "look at how the particle changed"; momentum at least, the change by which a particle is seen to bounce). So O's change varies with the outcome, and by B1-1 (b) O shares its block with another member whose change varies; the part of q's wave is q's outcome, so q is in O's block. **R-J: O registers q at κ exactly when O and q are in one block of an exchanging event κ, with O's change depending on q's part.** On REG-LEFT the registered configuration is J_M with O, q ∈ M.

- **The window.** WT-1's definition with registry 2.7 on the registered configuration: the window of the registration is O's reading of J_M's step from κ⁻_M to κ. On OE-2 (U) every event of E_M is an event of U, so the window is a whole number n ≥ 1 of U's ticks on O's clock (WT-2 holds); it is WT-3's single tick exactly where U's previous event met M. So **NU-W1 is answered, on REG-LEFT and OBS-DEF: neither q's own gap nor U's tick in general, but one step of the block's joint configuration.**
- **The floor** (literal reading, pure-time steps of J_M). In J+: (Σ_{l∈M} φ_l E_l)·T ≥ (π/2)ħ·Σ_{l∈M} n_l (TL-3 (b) with M for U; `zero_energy_floor`): a floor on the block's energy, not on q's. In J×: T = min_{l∈M} μ_l/φ_l (DERIVE-FOUR-DISTANCE 11.2 with M for U), and for every λ > 0 a q with frequencies 0 and λW is registered at the zero π/W of an O of frequencies 0 and W (K5d): **no floor on q's own energy at all.**
- **REG-PURE, REG-IN, REG-4D** (DERIVE-FOUR-DISTANCE NU-3) become conditions on J_M's step as O reads it, and the table of its 10.2 reads the block's energy in place of q's. Which of them holds is NU-3, unchanged.

### 7.2 RG: entry 2.7 on q's own wave at a registration (DERIVED on PART-LEFT and ODDS-1; Lean `inner_sum_pairwise_zero_part`)

Let q's configuration before κ be ψ = Σ_k c_k e_k (parts with pairing zero with each other, normalized), O's be o, and O and q be joined in no earlier joint outcome (J_{O,q} before κ the product). On PART-LEFT the outcome k leaves q in e_k and O in o_k.
- **q's own overlap with its own past is conj(c_k)**, of modulus √(the part's share) (K4a, K4b; general N by the Lean). On ODDS-1 a positive odds needs p_k w_k > 0, so the share is positive and the overlap is not zero: **entry 2.7 read with (b) cannot hold on q's own wave at any registration of positive odds.**
- **J×:** the joint overlap is conj(c_k)·⟨o, o_k⟩: zero exactly when O's configuration after has pairing zero with O's before (K4c).
- **J+:** the joint overlap is (Q_q conj(c_k) + Q_O⟨o, o_k⟩)/(Q_q + Q_O): zero exactly when ⟨o, o_k⟩ = −(Q_q/Q_O)conj(c_k) on every outcome (K4d): an exact cancellation between the members' terms.
- **So:** on MR2 and MR4 (the readings of msg_1489 in which (b) is a test), "both" and "own" fail at every registration that leaves a part; "joint" holds in J× exactly when the registering member's change takes it to a configuration with pairing zero with its own before, and in J+ only on the exact cancellation. On MR1 and MR3, (b) is not a test of what is left, and RG says nothing. On MR1 the Collapse leaves the shifted copy, which is no part: a registration that leaves a part is outside MR1.

### 7.3 R1 and R2 of DERIVE-WINDOW-T against R-J

- **R2** (every member of J_U registered at every event): on R-J a member outside every block of κ takes part in no joint outcome with O, so O's change does not depend on it, and O does not register it. R2 and R-J agree exactly at events whose block is all of U. R2 gives no floor (WT-6); R-J gives the block's.
- **R1** (q registered at event k exactly when q's own pairing passes at q's own reading of U's step): it reads a registration through q's own wave alone and treats a step made by another member as q's (DERIVE-WINDOW-T's alarm against msg_1478). R-J reads it through the block's joint outcome and the block's own step. They are different relations: R1 can hold where O's change does not depend on q, and on MR2 or MR4 with PART-LEFT q's own test fails at every registration (7.2).

**State of step 4.** DERIVED: R-J on B1-1 and OBS-DEF; the window and the floor on REG-LEFT; RG on PART-LEFT and ODDS-1.

---

## 8. Step 5: NEAREST (B1a.5, NU-2g)

**Statement (DERIVED on B1-1 and registry 2.2's words).** Entry 2.2: "of all the next configurations Granularity allows, the collapse takes one at the least distance d", with "A step is the move of the whole wave configuration between two successive collapses". At an exchanging event the next configurations the Collapse draws among are joint outcomes of the block (B1-1), so 2.2's words read NEAREST on J_M there; where the block is one member l, J_M is ψ_l and NEAREST on J_M is NEAREST on l's own wave. **One statement covers both: NEAREST on the configuration whose next configurations the Collapse draws, at each event.**

- NU-2g's clash (K14's J× class has no member with NEAREST on J_U and on each own wave between own collapses, N from 2 to 2 000 at η = 1/2) needs NEAREST on a member's own wave across events at which its own wave is not what the Collapse draws on. Nothing derived here asks for it, so the clash is not met on B1-1's reading.
- Not yet understood (unchanged): d for a step with one displacement per member (DERIVE-SHARED-TICK-2 Fix C15: defined on file only in the one-time form with one x); the frame of J_M's step when its members move relative to each other (NU-TL5, NU-W6); whether NEAREST also holds on J_U at events whose block is smaller (OE-2U).

---

## 9. Step 6: CONN, ISO, SYM (B1a.2, B1a.3)

- **CONN (R082).** On file: DERIVED on each overlap-connected component, on MEET (OC-1) and C2, for every class whose collapse changes the read density somewhere, at every body outside that class's exception set; "for every arrangement": no (`offsets_free_between_unreached_groups`). Added here: "the Collapse's pairing reaches every part from every event" holds **for the odds** within one causal universe (OC-1, C2, A3.4), and **for the registered configuration** exactly at events whose block is every part (B1-2). Whether a wave nonzero inside one causal boundary is nonzero beyond it stays NU-2d.
- **ISO (R086).** (i) **Its converse half, DERIVED:** every class's changes of every kept additive reading add to zero on every outcome of positive odds (4.1; OE-1 makes the class one moment). (ii) **ISO itself, not derived: a general counterexample class.** Every class holding two blocks, each with changes that add to zero on every outcome and vary, with product odds between the blocks, meets A3.4, B0 and B1-1 (B1-1 holds block by block) and fails ISO: the changes of one block add to zero and are no union of classes (K6 is a member; the class is every two blocks, every changes, every odds). (iii) **What ISO adds** (HYPOTHESIS, unchanged): with CLASS and CONN a moment holds one class (DERIVE-SHARED-TICK 6.5), so on ISO two independently balanced blocks never share a moment within one overlap-connected component.
- **SYM (R086).** SE-4's tick-by-tick form holds for the members of J_M with SE-4's own proof (one-time form, members without a common period): the durations of the block's members are tick by tick in the ratio of their clock rates. Its tick-by-tick part rests on the one-time form (UNTRACED), unchanged.

---

## 10. Under each reading, the observations on file that read differently

| Reading of what the Collapse registers at an event | Observations on file that read differently | Why |
|---|---|---|
| Each member's own wave alone, with independent own outcomes (OWN-SEP) | OC-21 (direct coincidences), OC-32 (tracks and coincidences direct), OC-33 (through IMPORT) | B1-1: with product outcomes no change of a kept reading varies with the outcome; in each, it varies, and OC-21 shows the non-product law directly (K3) |
| The joint configuration of the exchanging block (J_M; OE-2 on the block) | none on file | it carries every observed exchange (B1-1 (d)) |
| The joint configuration of the whole overlap set (J_U; OE-2 as written) | none on file | it differs from J_M on the timing of registrations against bodies that exchange nothing with the detector (in J+), and on which steps pass (K5); the deciding observation is named (DERIVE-WINDOW-T 9 (2)), none made |
| Both (2.7 on J_M and on each own part) | on MR2 or MR4 with PART-LEFT: every single localized arrival (OC-20, CITED) | RG: q's own overlap with its past is never zero at a registration of positive odds; on MR1 and MR3, none |

| Reading of "O registers q" | Observations on file that read differently |
|---|---|
| R-J (derived) | none on file |
| R1 (WINDOW-T) | none on file decides; R1 sets a floor on q's own energy, h/(4t_k) (WT-6), and no observation of the tick or of a floor is on file (TL-6) |
| R2 (WINDOW-T) | none on file; R2 registers members whose change does not depend on O's (against OBS-DEF, a HINT, which decides nothing) |

---

## 11. Exactly where this goes against established physics (physics item 8; the bridge first)

The bridge: every reading is converted by A3.2 (and `moving_observer_reads` in motion); agreement with established physics is never a result. The premises, as each theory holds them (IMPORT, comparison side, never premises here):

- **QM-CONF (quantum mechanics' composition of N bodies on configuration space, the product for independent bodies).** Not used. B1-1 derives the joint outcome of every varying exchange from B0 alone; QM-CONF gives joint outcomes through entangled states, and that agreement decides nothing. Where QM-CONF stops is on file: TL-2 (c), on A1-J and A3.1-J, for overlap sets holding two different action numbers. B1-1 adds that the joint odds can also come from Granularity's filter on tuples (4.4), which needs no configuration-space wave; which route holds is C28.
- **QM-P (the projection postulate read as local: a measurement changes the measured system and the apparatus at its moment, and its timing is untouched by systems not coupled to them).** On J_M it **holds** for every member outside the block: such a member is not in the registered configuration, and its configuration is untouched. On J_U in J+ it **stops holding** (DERIVE-WINDOW-T section 10, on file). So B-1a locates QM-P's departure exactly in OE-2U, not in the derived part. Observation that could decide: section 10, row J_U.
- **RS (the relativity of simultaneity: every family's assignment of moments to separated events equally valid, none singled out).** By 4.1 the changes of a block add to zero at one moment of the events' own time, at every separation (A3.4 with OE-1). A family that puts two sites of one block at different moments (for every relative speed 0 < v < C and separation r > 0 there is one: K7, comparison side, SR-P IMPORT reduced) reads the total momentum as not the same between the two moments. So, with A3.4 as written, **RS stops holding at every block whose sites are separated** (OC-21's two detectors, OC-32's two counters are such blocks): one moment is singled out, the event's own. The textbook keeps RS by a local balance in which momentum is held between the sites for the light time; an amount of energy held between the sites by something that is not a member is not ours (WORDS), and Document 5's Theorem B (GR_PROMPT section 2) shows that a law in which a change acts only after the light time does not keep the amount of energy, on its hypotheses. The burden is on RS. Observation that could decide: clocked onsets of the registrations of one block at separated sites, taken to the events' own time (DO-4, DO-5; DERIVE-SHARED-TICK-2 9.4); none made.
- **(F) (a change acts only where its light reaches).** Under (F) no block with separated sites is one event; the onset at once is DO-1's (on file), and B1-1 needs only that each outcome's changes add to zero at one moment.
- General relativity's equations are not used anywhere; ∇_μT^μν = 0 is never used as a proof that anything is conserved (GR_PROMPT section 3).

---

## 12. Alarm check (physics item 7: premises listed first)

- **msg_1478 ("It's not a step of B becaue B didn't do it, A did it.") against B1-2.** Not an alarm. Premises of B1-2: B0 (DERIVED), B1-1 (mathematics), REG-LEFT (UNTRACED). At an event where A's collapse changes B's odds and not B's configuration, B is in no block (5.1): B takes no step of its own. Where B is in a block, B's own kept readings change with the outcome: B takes part in the event's outcome.
- **msg_1466 ("all clocks in the causual boundary share the same clock tick") against B1-5.** Not an alarm: B1-5 derives his "sync'd collapse" for every exchanging block without OE-2; it does not say that clocks outside every block do not share the tick. That statement rests on OE-2U, as on file (SE-5 (c)). Nothing is written weaker than on file.
- **msg_1489 ("It is (a), but (b) is also true.") against RG.** Not an alarm against his words. Premises of RG: PART-LEFT (UNTRACED), ODDS-1 (settled), MR2 or MR4 (readings), no earlier joint outcome of O and q (a class condition). RG excludes (b) as a test of each own part at a registration that leaves a part; it leaves (b) holding on the registered joint configuration in J× where O's change has pairing zero with O's before. "(b) is also true" is kept, read on the configuration entry 2.7 tests.
- **msg_1460 ("there are no two truly independent events in the causal universe") with B1-1 (b) and 9 (ii).** Not an alarm. On C2 and OC-1 every event's odds depend at once on every earlier outcome (on file). Two blocks of one event with product odds between them are parts of one event, not two events; with ISO they never share a moment.
- **msg_1374 ("It feels like it's related to the product.") and msg_841 ("granularity gives many fewer admissible outcomes").** Not alarms: J×'s tuple shares and Granularity's filter on tuples are the two routes 4.4 names for the joint odds.

No result here is set against a word of the author's.

---

## 13. What this does to the fundamental gap (TRIAGE-OBJECTS section 9)

**Rank 2, OE-2 and row C28.**
- **OE-2 splits.** (i) **DERIVED** at every event whose change of a kept additive reading varies with the outcome: the registered configuration is the joint configuration of the block (B1-2), its successive collapses are the events that change a member of the block (B1-5 (a)), entry 2.7 compares it there, and the joint floor holds at every separation (B1-5 (c)); this rests on B0 (DERIVED on A3 with ROLLS-OCCUR), the observed members of B1-1's class, COLL-OF (a definition from 2.2's words) and **REG-LEFT (UNTRACED: a reading of one word of entry 2.7)**. (ii) **UNTRACED, smaller than before: OE-2U**, that members outside the block, and events with no varying exchange, belong to the registered configuration. On (ii) rest SE-5 (c), SE-7's one sequence on the whole overlap-connected set, WT-3's single tick of U for every registration, TL-3's ν_U over every body of the causal universe, and Part IX's registration edge (R835, R841, R672, R675 as far as they use OE-2 on U).
- **R1 and R2 (NU-W4, NU-TL8).** Replaced, on OBS-DEF, by R-J (7.1), a derived relation; NU-W1 answered on REG-LEFT (7.1).
- **C28.** Not decided. B1-1 says where the joint odds of an exchanging event must come from (4.4): J×'s own tuple shares, or Granularity's filter removing a tuple whose entries each pass. J+'s packet shares hold no law on tuples. With TL-2 (c) and (e): on A1-J and A3.1-J, a block holding two different action numbers is J+ (J× only where its n× is whole), so its joint odds come from the filter route and not from its own shares; without A1-J or A3.1-J, both routes stay open. Which holds is not yet understood.

**Rank 1, TRIP-DOMAIN with A1-J and A3.1-J (B-1b).** Not decided here. On B1-2 the joint configuration that entry 2.7 tests at an exchanging event is the block's, so A1-J and A3.1-J are to be asked of J_M; TL-2 (b), (c) hold with M for U.

**Said plainly.** The lack of understanding at rank 2 is now smaller and named exactly: whether bodies that exchange nothing at an event are part of what it registers (OE-2U), with the word "registers" read as "leaves" (REG-LEFT). What is registered when bodies do exchange is no longer a premise: conservation at one moment forces it.

---

## 14. What is not yet understood (exact statements; nothing offered to close them)

1. **NU-B1. OE-2U:** whether members outside an event's blocks, and events with no varying exchange, belong to the configuration the Collapse registers (J_M or J_U). Where it stops: B1-4. The observation that could decide: DERIVE-WINDOW-T 9 (2); none on file.
2. **NU-B2. REG-LEFT:** whether "a configuration the Collapse registers" (entry 2.7) is the configuration the Collapse leaves at an event. B1-2 and everything after it rest on it; without it B1-1 still says what the Collapse's outcome is at an exchanging event (one joint outcome), and says nothing about what entry 2.7 tests.
3. **NU-B3. Where the joint odds of an exchanging event come from:** J×'s own tuple shares or Granularity's filter on tuples (4.4); row C28 with B-2 (options).
4. **NU-B4. Whether entry 2.7 also tests each own part** on MR1 and MR3 (on MR2 and MR4 RG excludes it at registrations that leave a part, on PART-LEFT).
5. **NU-B5. Events with fixed exchanges:** at an event whose every change is the same on every outcome, A3 allows OWN-SEP; whether such events occur is not on file.
6. **Unchanged from the files:** d for a step with one displacement per member, and the frame of J_M's step (NU-TL5, NU-W6); ISO (a HYPOTHESIS); SYM's tick-by-tick part (the one-time form); CONN beyond one causal universe (NU-2d); the composition (C28, NU-TL3, NU-TL4); A1-J and A3.1-J (NU-TL2); what carries a wave between collapses (gap rank 3; EVOL is used here only on free families).

---

## 15. Lean: the minimum-chain audit (msg_1441) and one card

| Statement | Verdict | Why |
|---|---|---|
| B1-1 (product outcomes fix every change) | **WRITE, small** (card B1A-1, `jumps_fixed_of_product_balance`; compiled in scratch) | a claim needs it (B1-2, the narrowing of OE-2); the catalog's Lean search found nothing that gives it; MOMENTUM-1 works on product odds with a filter and states no such lemma |
| B1-1 (d) (the class is not empty) | NOT NEEDED | a witness of finite sets (`joint_support_allows_varying_jumps`, scratch); no claim rests on it alone |
| B1-2, B1-3, B1-5 | ONE-LINE | B1-1 by substitution with REG-LEFT, OBS-DEF and COLL-OF (definitions); SE-3's card JT-2 with M for U |
| RG | ONE-LINE | `sum_inner` with `Finset.sum_eq_single` (`inner_sum_pairwise_zero_part`, scratch); the J× and J+ forms are the definitions of the two pairings |
| B1-4 (K5) | NOT NEEDED | witnesses of a class in exact arithmetic; no claim needs a Lean statement |
| ISO (ii) | NOT NEEDED | a general counterexample of finite sums (K6); no page states ISO's failure |
| Section 11 | NOT NEEDED | comparison side |

**Gate lines (PROOF_GATE G1 to G10, this deriver's reading).** G1: B1A-1 carries B1-1 (HOLD for placement until a SPEC or page line states B1-2). G2: searched (catalog, three wordings, Lean kinds once; nearest named in the header); nothing on file gives it. G3: GENERAL: any finite set of members, any outcome sets, any additive commutative group; no number in a hypothesis ("at least two members" in B1-1 (c) is a number the mathematics produces). G4: no place; L enters nothing. G5: not an objection. G6: nothing replaced; DERIVE-SHARED-TICK-2's results on OE-2 stand as they were. G7: without it B1-1 is unproved in Lean. G8: new proofs N = 1 general, S = 0, worked examples W = 0, toy calculations T = 0, no thought experiment; the script's K-lines are exhaustive checks over finite classes and witnesses of classes stated with them. G9: one physics derivation beside the card (section 4.2). G10: the reviewer's brief carries G1 to G9.

---

## 16. Unfounded objections, each with the place that answers it

1. *"Conservation holds on average, so independent own outcomes are enough."* B0 holds on every outcome of positive odds (ROLLS-OCCUR, OBSERVED per event), and A3.4 at every moment (4.1); B1-1 uses that form.
2. *"The own collapses can be correlated through the odds: A collapses first and changes B's odds at once."* Then at A's first event A is alone in the collapsing set, and B0 with one member makes A's change zero on every outcome there (4.1): a change of A that varies with the outcome is unbalanced at that moment, against A3.4.
3. *"A joint outcome needs quantum mechanics' configuration space."* B1-1 needs only that the odds are not a product; Granularity's filter on tuples of own options gives that with any composition (4.4).
4. *"B1-1 makes every event joint over the whole universe."* Only the block of members whose changes vary with the outcome (B1-1 (b)); OE-2U, the rest, is not decided (5.2).
5. *"Registering q means q's own wave passes 2.7."* On MR2 and MR4 with PART-LEFT, q's own wave never passes at a registration of positive odds (7.2); on R-J the test is the block's.
6. *"A detector registers no quantum below ħ over its window."* On R-J the floor is on the block's energy (7.1); in J× there is none on q's own (K5d). WT-6's floor is R1's.
7. *"One event at separated sites violates the relativity of simultaneity, so the balance at one moment is impossible."* RS is a premise of the comparison side; the balance at one moment is A3.4's; section 11 names the step where RS stops and the observation that decides.
8. *"msg_1478 forbids B from taking part in A's event."* It forbids a step of B where B's configuration does not change; B is in A's block only where B's own changes vary with the outcome (5.1, section 12).
9. *"The derived sync replaces OE-2."* It covers the block at every exchanging event; one tick for every member of U stays SE-5 (c) on OE-2U (6 (d)).

---

## 17. Strength of each statement (physics item 9)

Nothing here is written weaker than its carrier. B1-1 is stated for every event and every kept additive reading in any group, in one direction, with its converse shown to fail (K2b), as the mathematics carries it. Where a statement is conditional (REG-LEFT, OBS-DEF, PART-LEFT, CE-KEPT, a composition), the condition is named as a premise and not as a doubt. Narrowed against the brief's question, said in so many words: the question asks for the registered configuration "of the overlap set"; what is derived is the block's (B1-2), and the overlap set's (OE-2U) is not decided (B1-4). The premise of general relativity a stronger wording would need: none; the narrowing is a statement about our own classes. Stronger than on file: OE-2's one-sequence structure and comparison are now DERIVED at every exchanging event; msg_1466's synchronised collapse holds for every exchanging block without OE-2; NU-W1 is answered on REG-LEFT; NU-2g's clash is not met on B1-1's reading.

---

## 18. For the author (plain words; told, not asked; not load bearing)

When particles overlap and one of them collapses, the question was what the Collapse "looks at": each particle's own wave, or all of them together. The conservation laws answer half of it. Whenever a collapse moves momentum (or charge) from one particle to another, and how much moves depends on which outcome happens, the outcome cannot be a separate roll for each particle: separate rolls would let the totals change. So those particles collapse as one event with one outcome. That is your "What if it's one event?" for every pair that exchanges something, derived from conservation, at every distance, and with it your synchronised collapse for those particles: no other collapse of either can come within the joint minimum time of that event.

What is still a premise is smaller than before: whether particles that exchange nothing at an event are part of what it registers. On that rests "all clocks in the causal boundary share the same clock tick" for every particle, as before.

An observation fits the same picture: the observing particle changes according to which part of the observed wave it met, so the two are one event, and what is registered is the two of them together. A registration then has no floor on the observed particle's own energy; the floor is on the pair's. And Granularity's part, in your words "granularity gives many fewer admissible outcomes via collapse", is exactly what the mathematics needs: at an exchange, Granularity must remove combinations of outcomes that would each be allowed alone.

Where the relativity of simultaneity stops: the totals balance at one moment of the event's own time, at every distance.

---

## 19. For Codex, and files

- **For Codex** (THEORY_COMMON section 8): card B1A-1 is pure mathematics (a finite sum over a product set); its scratch proof compiles. Placement waits on the check and the pre-proof gate.
- **This file:** `TR\docs\objects-framework\derive\DERIVE-B1A-OVERLAP-REGISTERED.md`.
- **Script:** `TR\docs\objects-framework\derive\scripts\b1a_overlap_registered_checks.py` (sympy and exhaustive integer enumeration; every line exact): K1, K1v (B1-1 over finite classes, integer and vector changes), K2, K2b (the class not empty; the converse fails), K3 (product odds and coincidences), K4 (RG: own overlap conj(c_k); J× and J+ joint overlaps), K5 (J_M against J_U in J× and J+; no floor on q's own energy in J×), K6 (ISO's counterexample class), K7 (comparison side: a family's offset of two sites at one moment). Output `scripts\b1a_overlap_registered_checks_output.txt`: 20 lines, "ALL True 20".
- **Scratch Lean:** `LEAN\patterns_codex2\derive_b1a\B1aOverlapRegistered.lean` with `compile.log`: `jumps_fixed_of_product_balance` and `inner_sum_pairwise_zero_part` on `propext`, `Classical.choice`, `Quot.sound`; `joint_support_allows_varying_jumps` on no axiom. Compiled with `lake env lean` from `LEAN\patterns`; no `lake build`.
- **Card:** `TR\proof_cards\B1A_jumps_fixed_of_product_balance.md`.
- No toy calculation and no worked example is carried (T = 0, W = 0).
