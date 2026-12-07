# DERIVE-OUTGOING-WHOLES · `collapse-decay`: how a collapse's outcome falls into outgoing wholes, why no outcome separates the dimensions of one internal space, and the odds that a whole's parts go on their trips together, in the general case

**State line.** Written by DERIVE-OUTGOING-WHOLES (template T1), Sunday 6 December 2026, from 18:14 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (section 4: every use of conservation below names its item, A3.1, A3.2, A3.4 or A3 item 5). DONE: Steps 1 to 5, each general (every whole, every number of internal spaces and of pieces, every arrangement of other bodies, every separation predicate "apart"); 46 exact checks pass, FAILED: none (`scripts\outgoing_wholes_checks.py`, output `scripts\outgoing_wholes_checks_output.txt`; fractions, whole numbers and sympy's symbolic algebra; nothing rounded). Two Lean cards proposed as statements only (`TR\proof_cards\R661_outgoing_wholes_partition.md`, `TR\proof_cards\R661_warped_piece_constant.md`); no Lean written or compiled; no page, SPEC, register, Collapse row file, FROZEN file, registry or Lean file changed. NEXT: the independent check (T2, CHECK-OUTGOING-WHOLES) with the list of unfounded objections of section 12; then the minimum-chain audit of the two WRITE cards.

**Read** (about 3 400 lines; large files by headings and the parts named): the brief; `THEORY_STEP_BRIEFS.md` whole with its three standing additions; `PHYSICS_RULES.md`; `PREMISE_RULE.md` whole; `PROOF_GATE.md` whole; `THEORY_COMMON.md` whole; `GR_PROMPT.md` section 4; msg_1470 whole; the registry v0.8 (entries 2.1 to 2.5) [Fix 13: the registry is now v0.9 (18:08 PST), with entry 2.6 (A8, a next step exists) and entry 2.7 (A3's comparison, X-20)]; `COLLAPSE_LIST_FOR_THE_AUTHOR.md` (head, questions 1 to 20); `collapse-decay\SPEC.md` whole; its Lean draft `codex_draft\CollapseDecay.lean` (lines 1 to 260, 340 to 450, 540 to 814); the library `Decay.lean` (lines 1 to 230) and `TotalsKept.lean` (its premise list and `daughterTotal`); `CENTRAL_INSIGHTS_v0.8.md` insights 5, 6, 9, 10 and 74 to 83, and 58; `DERIVE-PATHS-ODDS.md` sections 0 to 9; `DERIVE-KEPT-READINGS.md` sections 0 to 1.3; `SOURCE-ROLLS-OCCUR.md` by its head, S2, S3, the 1950 and the electron-stability entries and its summary; the register rows R661, R053, R829, R442; Collapse row C54 (`LEDGER_COLLAPSE.md`, version 7); `unit-electric-charge\SPEC.md` 2.6, 3.5, 3.8; the census report `LEAN\patterns\particle-patterns\README.md` lines 196 to 235 and 296 to 466; `PRE_PROOF_GATE.md` and the card COP06; msg_685 and msg_1471 (found by the archive searches of section 14, with the catalog searches there). No source outside these files was read.

TR = `TR\`. AX = `LEAN\patterns\reports\unified\axioms_premises\`.

---

## 0. The author's words, his question, his setup

### 0.1 His answer (msg_1470, 6 December 2026, word for word; archived at `GR-Dec 3\chris_words\msg_1470_2026-12-06_q6_outgoing_wholes_stable_groupings_travel_together.txt`; HINT)

The author (6 December 2026, msg_1470), quoting the question "When a collapse leaves several pieces, does each piece belong to exactly one outgoing whole, with that whole's readings (charge and the rest) being the sum over its own parts?": "This is pretty fundamental to decay"

The author (6 December 2026, msg_1470): "If each internal space collapses to a different part on m3,1 and the parts are far enough away, then you can have decay."

The author (6 December 2026, msg_1470): "Granularity will tell us that collapse can't act on individual dimensions because it can't produce results that are not stable, and if it acts on individual dimensions in an internal space and separates them on m3,1, you won't have a stable solution."

The author (6 December 2026, msg_1470), quoting "will the whole particle go on the trip together.": "My intuition, and I think the physics logically says "Anything that's stable". But, we can do the odds, and it's very unlikely that the particle will split apart. I'm not sure if I've explained it properly, but the odds calculation will say that the particle stays together when it goes on all possible paths.  When we do the odds on collapse, it's highly unlikely that the particle will split apart, so particles will go on the trips together."

The author (6 December 2026, msg_1470): "I'm really just writing what the math says, which is the correct decision I think."

### 0.2 His earlier words used as hints here (each from the files named; HINT)

- The author (12 November 2026, as `collapse-decay\SPEC.md` 3.4 quotes him): "You'll calculate stability from granularity and collapse. It's just the chance that it will collapse to another admissable (stable) state."
- The author (1 December 2026, as the SPEC's 2.1 quotes him): "This is just a natural result of the collapse acting on each dimension independently (but because there are no valid solutions where it acts on independent internal dimensions, it looks like it acts on internal spaces) based on what granularity allows."
- msg_917, as registry 2.2 quotes him: "granularity wouldn't permit a change in anything finer then an internal space. It's impossible to have a standing wave that fine. Granularity doesn't permit it." And msg_919: "collapse can only choose between options that granularity provides".
- The author (27 November 2026, msg_685, archived in `wp10_gr\chris_words_2026-11-12\`): "This is almost certainly collapse happening on each internal space. At some point, the internal spaces will collapse far enough away to that they will become two particles."
- The author (30 November 2026, msg_865, as DERIVE-KEPT-READINGS P6′ quotes him): "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future." And: "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."
- msg_1460, as insight 83 quotes him: "yes, at least in the causal universe. There might be some points where it crosses zero, but that's just natural with a wave. So, yes, it's non zero everywhere in the causal universe."

### 0.3 His setup, unchanged

A collapse leaves pieces. Each internal space's part lands at a place on M3,1. If the parts land far enough apart, the outcome is a decay: two or more outgoing wholes. A collapse that separates the dimensions of one internal space on M3,1 leaves no stable solution, and Granularity is what says so. Whatever paths a particle takes, the odds at a collapse keep it together: zero chance of splitting for anything that is stable, and a very small chance otherwise. The questions: does each piece belong to exactly one outgoing whole; is a whole's reading the sum over its parts; which waves leaving an event make their own trips.

**Two senses of "stable" in his words, kept apart below.** S-ADM: "admissable (stable) state" (12 November), a configuration Granularity admits. S-LIFE: the whole survives every collapse (`collapse-decay` 3.4: S_n = 1 for every n). Every result says which.

**Out of scope** (registry 2.1, msg_955): how the Collapse selects an outcome, and how it assembles daughters. Nothing below says either; it says only what the outcomes must be and what their odds are.

---

## 1. The results in brief

| Step | What the mathematics shows, in the general case | State |
|---|---|---|
| 1 | The outgoing wholes of any outcome are the classes of the relation "linked by a chain of pieces that are not apart" (O1). Each piece lies in exactly one class; pieces of different classes are apart; every grouping whose groups are pairwise apart is a union of these classes, so the classes are the finest such grouping; the outcome is a decay exactly when some nonempty proper set of its pieces is apart from all the rest, his "far enough away". In his picture, one place per space, decay holds exactly when the spaces split into two nonempty sets with every place of one apart from every place of the other. Every additive total of the wholes adds to the outcome's, and with A3 per event to the parent's; the complete amount of energy is the sum of the wholes' own amounts plus the terms between wholes [Fix 2: with own amounts e_p and a term b_S on every set S of two or more parts (pairs only on the quadratic Forms, P15), the complete amount is Σ_wholes E_whole + Σ_{sets 𝒲 of two or more wholes} B_𝒲, each term owned exactly once, by one whole or by one set of wholes; the uniqueness of the split is P15's] (O2). | DERIVED (mathematics on the definition of outgoing wholes, every "apart"); the totals on A3 per event (ROLLS-OCCUR OBSERVED for energy and momentum) |
| 2 | (i) A piece that is a wave on a proper subset of one space's dimensions is a wave on no space of the Geometry's list, so it is never among Granularity's options (N1). (ii) A piece that is a wave on the space but varies along only some of its dimensions: on every warped Form of the class N2, a standing wave that does not vary along the base is constant; GEO-S-1 (the spin space's Form) is a member in both of its charts, and [Fix 3] every split of the three coordinates of its Hopf chart, of its hyperspherical chart, or of its Euler chart (and of their images under the isometries of S³) leaves a side without the base coordinate, whose piece is constant. In other charts of K_S this fails (CHECK-OUTGOING-WHOLES K3.12 to K3.14): which coordinates are K_S's three dimensions is part of its Form (DIM-CHART, UNTRACED, selected with GEO-S-1). The six other spaces have one dimension each. So on the Geometry as approved, no admitted outcome puts content of one space's dimensions at two places. [Fix 3] DP (a) also stands on registry 2.2's first clause read on outcomes (JUST IS), which needs no chart. (iii) On the product class (N3) dimension pieces do pass: the exclusion rests on the Forms, not on the standing-wave axiom alone. (iv) The whole-turn readings alone never exclude a dimension split on D-SPACE; on D-JOINT a split passes exactly when each group's own sum is whole. With Step 1, DAUGHTER-PARTITION is derived: every piece of every admitted outcome is a wave on whole spaces, in exactly one outgoing whole, whose additive totals are the sums over its pieces; on TRIP-APART each outgoing whole passes Granularity alone. | N1 DERIVED (the Geometry's list, Granularity as its admissible standing waves); N2, N3 DERIVED (mathematics) with GEO-S-1 an instance (Form UNTRACED, selected; DIM-CHART UNTRACED, selected with GEO-S-1 [Fix 3]); DAUGHTER-PARTITION DERIVED on named premises; TRIP-APART UNTRACED |
| 3 | At every collapse, if no separating option passes Granularity and carries the parent's totals, the odds of splitting are zero and of staying one whole are one (T1): "anything that's stable" (S-LIFE) goes together, exactly, on registry 2.2, entry 2.1 per event and A3 per event, with no premise on the size of any path. Conversely, on C2 (his word) with options that are regions, every admitted separating option (among those at registry 2.2's least step, 7.1) has positive odds (T2): together with odds one at every collapse exactly when stable. On the odds as shares, the split odds are the share of the joint amount on admitted separating placements, always below one (T3). Between collapses the odds define no "separate paths": routes enter only through the summed amount at each option. Independent placements of the pieces would make staying together small, and registry 2.5 does not give them (T4). | T1 DERIVED; T2 DERIVED on C2, OPT-PLACE and the chance premises; T3 DERIVED on ODDS-SHARE; its size: not yet understood (the motion between collapses, and the number of collapses per unit of own time) |
| 4 | Every per-event observation on file agrees: in single Compton events two outgoing wholes are registered at separate places, together in time and in the directions that energy and momentum kept in that one event fix; the listing's 5 306 decay modes give 2 195 charge balances admitted and 9 alarms: seven rest on identifying a generic parent with its one mapped row, [Fix 10] one (S040.104) on a print its cited experiment does not carry (AAIJ 2024P names p K⁻ γ; the certified endpoint gives Q 0 → 0 and B 1 → 1, README line 467), one (S041.609) on a print not yet traced; the two baryon alarms (S041.722, S040.104) rest on prints their cited experiments do not carry (lines 465, 467). The listing tests the charge sum only where every charge is read directly, and there are none such: its balances are consequences of A3 item 5, not tests (insight 58). Channels with two or more daughters listed with nonzero J require each space's content to be divisible among several wholes, the general form of his picture. | OBSERVED constraints; consistent; the charge sum per event is tested only by the electron's channel bound |
| 5 | R661: DAUGHTER-PARTITION and the sum over parts derived; what remains is "apart" (X-21) and TRIP-APART. R053: narrowed; its part at the level of wholes is TRIP-APART; within a whole, D-SPACE against D-JOINT stands (EP-12). R829: the criterion is derived (one whole, an opening, a continuum, each by Granularity's test and A3.1 on the line's placements); each line's verdict waits on its admission test and its channel packages. C54 and question 6: no longer a "just is" candidate for the partition or the sums; the Collapse is needed for nothing more than registry 2.1 to 2.3. R442: its "division" is supplied at Step 1's strength. | narrowed as stated |

Proofs under the gate (G8): proposed cards N = 2 WRITE (general), 3 ONE-LINE, 2 NOT NEEDED; S = 0; W = 0; T = 0. The symbolic checks on GEO-S-1 are an instance of N2 (the Form on file), not a worked example: they carry no number.

---

## 2. Premise table

| Id | Premise | Label | Where used |
|---|---|---|---|
| P1 | A3: A3.1 (every form of energy added once, every potential energy included; the complete amount the same at every moment); A3.2 (a reading belongs to the observer who makes it; f · E in A's units); A3.4 (momentum at every moment, every change at once); A3 item 5 (J_Q and the signed baryon number kept in every collapse) | AXIOM (`GR_PROMPT.md` section 4; `AX\A3_AND_P0_v0.6.md`; msg_963, msg_966) | O2, T1 |
| P2 | ROLLS-OCCUR at the parent's own wave: A3 read roll by roll at the wave that collapses | OBSERVED for energy and momentum per event (`docs\object-collapse\sources\SOURCE-ROLLS-OCCUR.md`; [Fix 12] OBSERVED; checked independently (`CHECK-SOURCE-ROLLS-OCCUR.md`, 17:56 PST; corrections C1 to C13 applied 18:04 PST)); charge per event: one channel's bound; signed baryon number per event: not tested by those sources (A3 item 5 alone) | O2, T1 |
| P3 | Registry 2.1: the collapse occurs; the odds of one event's options add to one (entry 2.1 per event, the list's reading, with msg_933 HINT); how it works is out of scope. [Fix 13] P3 to P6 read the registry v0.9 (18:08 PST): entry 2.6 (A8, a next step exists) and entry 2.7 (A3's comparison, X-20) | JUST IS | T1 to T3 |
| P4 | Registry 2.2 with msg_919: no finer than an internal space; the collapse chooses only among options Granularity provides (on file also `positive_odds_iff`: positive odds only on passing options); its mathematics NEAREST, the least passing step | JUST IS | N1, T1; NEAREST in 7.1 |
| P5 | Registry 2.3: at all times; [Fix 8] one common label at every history time (C05: registry 2.3 with the DEFINITION COL-11) | JUST IS | 3.5, T4 |
| P6 | Registry 2.5 (SEPARATE): each space's part of a collapse reads only that space's own block | JUST IS (msg_1454) | T4 (what it does not give) |
| P7 | The standing-wave axiom: the wave exists ⟺ e^{2πiJ/s} = 1 ⟺ J ∈ sℤ | AXIOM (msg_1047) | 2.4, 2.5 |
| P8 | Granularity is the set of standing waves the Geometry admits | DERIVED and AXIOM at insight 5's parts (values Q = n s* DERIVED; the axiom); "Granularity comes from geometry ... It's the admissable standing waves" (RL-593, HINT) | N1, N2, DP |
| P9 | The Geometry's list: M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E ("+" claims no product, no shared metric, no coupling); dimensions K_Q 1, K_S 3, K_C 1, K_F 1, K_I 1, K_G 1, K_E 1 | the Geometry object as approved (THEORY_COMMON 2; the table approved, msg_1067, msg_1070, as DERIVE-KEPT-READINGS 0.5 cites them) | N1, N2's instance |
| P10 | Each space's Form: the linear law ∂²_τφ = d_a²Δφ (GEO-X-5); K_S's carrier GEO-S-1, S³ with g = dη² + cos²η dα² + sin²η dβ² | UNTRACED (selected; each space page's P1 to P3) | N2's instance |
| P11 | "apart": the Geometry's separation predicate between two placed pieces, symmetric; two groups are apart when every piece of one is apart from every piece of the other (the library's `Boundary.apart` between daughters, read piece by piece) | X-21 NOT FIXED; every result holds for every symmetric "apart" | O1, T4 |
| P12 | OUTCOME-PLACED: an outcome of a collapse is a finite family of pieces, each a wave with a place (a region) on M3,1 | DEFINITION (DERIVE-OPT D-2, "a label with its outcome"; his msg_1470, HINT) | everywhere |
| P13 | OUTGOING-WHOLES-DEF: the outgoing wholes of an outcome are the classes of the equivalence closure of "not apart" | DEFINITION; his "far enough away" (HINT); O1 (iii) shows it is the finest grouping the library's `Candidate` (daughters pairwise apart) allows | O1, O2, DP |
| P14 | Additive reading: its value on a wave of several parts is the sum of its values on the parts | DEFINITION (DERIVE-KEPT-READINGS 0.5) | O2 |
| P15 | Every energy reading of the Forms splits in exactly one way into each part's own amount and terms between parts | DERIVED on the Forms (insight 81, S2; DERIVE-NONNEG-STORES; the Forms UNTRACED) | O2 (energy) |
| P16 | TRIP-APART: the waves of one outgoing whole make their trips together; waves of different outgoing wholes make theirs separately | UNTRACED (a reading, at the level of wholes, of R053's question "which waves make their own trips"; his "Anything that's stable", HINT); [Fix 13] entry 2.7 is where it should be weighed | DP, T1's Adm |
| P17 | TRIP-DOMAIN within one whole: D-SPACE or D-JOINT | NOT YET UNDERSTOOD (R053; EP-12) | 2.4, 2.5 |
| P18 | ALL-TURNS: the axiom on every closed turn the wave makes trips round | UNTRACED as a formalization (DERIVE-KEPT-READINGS P6′) | 2.4 (D-SPACE side) |
| P19 | `domain_tests_general`: D-SPACE implies D-JOINT; D-JOINT and not D-SPACE exactly when the sum is whole and some part is not | DERIVED as mathematics (attr-standing-waves C3, proved in scratch) | 2.4, 2.5 |
| P20 | C2: every wave is nonzero everywhere in the causal universe, crossing zero only at points | the author's word (msg_1460, msg_1461); a registry entry only if he makes one; [Fix 6] in T2 read at a joint placement of several pieces (C2-JOINT, UNTRACED: C2's words concern a wave on M3,1; insight 83 calls the step to OCCUPY a candidate) | T2, T3 |
| P21 | OPT-PLACE: an option is a region with interior | UNTRACED (R880, owed) | T2, T3 |
| P22 | The chance premises of `positive_odds_iff` (ChanceMerge, ChanceNonneg, ChanceCertain) | UNTRACED (questions 1, 13; insight 75) | T2 |
| P23 | ODDS-SHARE: at every event the odds of an option are its share of the summed amount (h = id) | UNTRACED (CHANCE-LOCAL's per-event clause; msg_1447: "It's a property of collapse, and we haven't audited collapse yet"); [Fix 7] beside it ODDS-1 (`odds_eq_share_of_physical_volume`; THEORY_COMMON 2a, settled; its chance premises UNTRACED) | T3, T4 |
| P24 | FACTOR-PLACE: the joint amount at a placement is the product of each piece's own amount at its place | UNTRACED, new; examined, never adopted | T4 only |
| P25 | D-1, `survival_product`: S_n = Π_{k<n}(1 − p_k) | DERIVED (draft, proved; its definition of the conditional share) | 3.6 |
| P26 | One share at every collapse with a Poisson number of collapses (rate r) | UNTRACED (an instance; `poisson_epochs`, `rate_anchor`) | 3.6 only |
| P27 | The observations: SOURCE-ROLLS-OCCUR's per-event rows; the census report's decay tables (the listing IMPORT; daughter charges inferred on OPL-0240, IMPORT); the fractional-charge searches | OBSERVED (constraints), with the IMPORT parts named | Step 4 |
| P28 | [Fix 3] DIM-CHART: which coordinates are K_S's three dimensions (part of its Form) | UNTRACED, selected with GEO-S-1 | N2's instance, "no dimension split", DP (a) via N2 (CHECK-OUTGOING-WHOLES K3.12 to K3.14) |
| P29 | [Fix 6] C2-JOINT: C2 read at a joint placement of several pieces (the parent's amount at a joint placement of several pieces at places apart is nonzero on every region with interior) | UNTRACED: C2's words concern a wave on M3,1; insight 83 calls the step to OCCUPY a candidate | T2 |
| P30 | [Fix 6] the draft's `support` and `live` (`CollapseDecay.lean`) | UNTRACED (registration; positive normalization) | T1's and T2's Lean carriers |
| P31 | [Fix 9] M20 | IMPORT | 7.5's "the odds read routes only through their summed number" |
| P32 | [Fix 9] AMOUNT-LOCAL (`DERIVE-PATHS-ODDS` 3.4, 7.1 items 3 and 4) | UNTRACED, an IMPORT part | 7.5's "the odds read routes only through their summed number" |
| P33 | [Fix 9] law 18's second half (the dark fringe's conversion) | UNTRACED, an IMPORT part | 7.5's "the odds read routes only through their summed number" |

## 3. Law list (every law met, as a red flag, with its verdict)

| Law or law-like statement | Where from | Verdict here |
|---|---|---|
| DAUGHTER-PARTITION (each outgoing mode belongs to exactly one daughter) | `TotalsKept.lean`, UNTRACED at collapse-decay | criterion 1: DERIVED (O1, DP) on P11 to P13; for the admission of each whole, on TRIP-APART as well |
| COLLAPSE-FORM, DECAY-AS-PHASE, OUTCOMES-AS-GROUPINGS | `TotalsKept.lean`, UNTRACED | NOT USED: the sums over wholes come from A3 per event and additivity (O2), as `decay_totals_of_conservation` already takes them |
| DAUGHTER-READ (a daughter's measured total is its part of a modal total) | `TotalsKept.lean`, UNTRACED | for additive totals: the definition P14; for energy: replaced by O2's split with terms between wholes |
| TRIP-APART | this derivation's reading of R053 at the level of wholes | UNTRACED; load bearing for "each outgoing whole passes Granularity alone"; for the author's list, with what would decide it (5.2) |
| "The collapse can't act on individual dimensions" | his msg_1470, HINT | for outcomes, DERIVED on the approved Geometry (N1, N2); X-4 stands: a map per dimension and a map per space reach the same outcomes (`some_map_iff_candidate`, `some_block_map_iff_candidate`), so what Granularity restricts is the outcomes, not the grain of the map |
| FACTOR-PLACE | new | not a premise of any result; shown not to follow from registry 2.5 |
| OPL-0240 (charge balances across a complete event) | the census, IMPORT | not used; A3 item 5 (AXIOM) stands in its place; the census cells read through daughters are consequences of it, not tests (insight 58) |
| A Poisson number of collapses; one share at every collapse | SPEC 3.3's instances | UNTRACED; 3.6's lower bound on the rate holds on that instance only |
| The exponential law of decay (LT-P14) | textbook, IMPORT | comparison only (section 10) |
| Asymptotic free states with additive labels | textbook, IMPORT | comparison only (section 10) |

Unreviewed laws and imports a result rests on: TRIP-APART (UNTRACED) under DP's admission clause and T1's admitted set; the Forms (UNTRACED, selected) under N2's instance and O2's energy split; OPT-PLACE and the chance premises (UNTRACED) under T2; ODDS-SHARE (UNTRACED) under T3; P26 (UNTRACED) under 3.6's bound. Registry 2.1 to 2.3 and A3 are the theory's axioms, not laws to review.

---

## 4. The objects and the class

- **Class.** Every parent whole (any standing waves on M3,1 and on any finite set A of internal spaces, space a with a finite set of dimensions D_a, d_a = |D_a| ≥ 1); any number of other bodies around it; any history; any collapse; any observer, with every reading carried to one named observer by A3.2. No number of bodies, no chosen particle, no approximation, no place singled out; no L enters (there is no difference between inside and outside L).
- **An outcome o** (P12): a finite family P_o of pieces; piece p carries a wave c(p) on a nonempty set of spaces A(p) ⊆ A and a place X(p) ⊆ M3,1, a region. Collapses with any incoming content are covered (a decay, a scattering, a fusion): only the outcome enters.
- **"apart"** (P11): a symmetric relation on placed pieces, supplied by the Geometry (X-21). Every statement holds for every such relation.
- **The outgoing wholes** (P13): the classes of ≈, the equivalence closure of N(p, q) := "p and q are not apart". k_o is their number. **Separating** (decay) means k_o ≥ 2.
- **His picture, R1:** one piece per space: P_o = A, A(a) = {a}, the place x_a. **The general reading, R2:** each space's content divided among pieces, each placed. R1 is the case of R2 with one piece per space.

---

## 5. Step 1: decay as each space's part landing at its own place

### 5.1 Theorem O1 (the outgoing wholes) · DERIVED (mathematics; every finite P_o, every symmetric "apart")

(i) The classes of ≈ partition P_o: each piece lies in exactly one outgoing whole.
(ii) Two pieces in different classes are apart.
(iii) If a partition B of P_o has every two of its blocks apart (every piece of one apart from every piece of the other), each class of ≈ lies inside one block of B. The classes are themselves such a partition (by (ii)), so they are the finest one.
(iv) k_o ≥ 2 ⟺ there is a nonempty proper Q ⊂ P_o with every piece of Q apart from every piece outside Q.
[Fix 1] (iii′) A partition has its blocks pairwise apart exactly when it is a coarsening of the classes (Bell(k_o) of them). (iv′) The sets Q apart from the rest are exactly the nonempty proper unions of classes (2^{k_o} − 2 of them). (CHECK-OUTGOING-WHOLES K1.3+, K1.4+.)

*Proof.* (i) ≈ is an equivalence relation on a finite set. (ii) If p, q are not apart, N(p, q) holds, so p ≈ q. (iii) "In the same block of B" is an equivalence relation; it contains N, because two pieces in different blocks are apart; so it contains ≈, the least equivalence relation containing N. (iv) (⇒) Take Q one class: by (ii) every pair across it is apart, and its complement is not empty since k_o ≥ 2. (⇐) No N-step crosses Q (pairs across Q are apart), so membership in Q is the same along every chain of N-steps, so Q is a union of classes, and so is its nonempty complement: k_o ≥ 2. ∎ Checks A1 to A4: exhaustive over every symmetric relation on up to five pieces (1 024 relations at five) and every partition (52 at five); random members up to twelve pieces.

**His sentence at full strength (R1).** With one piece per space, the outcome is a decay exactly when the spaces split into two nonempty sets with every place of one apart from every place of the other (O1 (iv) with P_o = A). So "If each internal space collapses to a different part on m3,1 and the parts are far enough away, then you can have decay" holds as stated, and its converse holds too: there is no decay without such a split. Two refinements follow from O1, each at the strength of the mathematics: places that differ but are not apart give one whole; and pieces chained by "not apart" (a near b, b near c) are one whole even where a and c are apart.

**What R1 cannot hold, and R2 can.** In R1 every space's content lies in exactly one outgoing whole, so at most one outgoing whole carries a wave on any given space, and an outcome has at most |A| outgoing wholes. Section 8.3 names the observed channels that need R2: each space's content divisible among several wholes. R2 keeps his picture as its case of one piece per space; nothing in his sentence is set aside.

### 5.2 Theorem O2 (the readings of the wholes) · DERIVED (mathematics; with A3 per event)

(i) For every additive reading R (P14), Σ over the outgoing wholes of R(whole) = R(o), with R(whole) := Σ_{p in the whole} R(p) (a finite sum regrouped by the partition of O1 (i); `Finset.sum_fiberwise`).
(ii) On every outcome of positive odds, for every conserved additive total (the three components of momentum, A3.4, [Fix 2] whose additivity over wholes is A3.4's Σ_i p_i; J_Q and the signed baryon number, A3 item 5; each read in one named observer's units, A3.2 carrying a reading made at another place), R(o) = R(parent) (`face_condition_of_conservation`, `collapse_keeps_of_conservation`, on A3 with ROLLS-OCCUR at the parent's own wave, P2). So the outgoing wholes' totals add to the parent's.
(iii) The amount of energy (A3.1, on the whole closed arrangement, in one named observer's units): [Fix 2] with own amounts e_p and a term b_S on every set S of two or more parts (pairs only on the quadratic Forms, P15), the complete amount is Σ_wholes E_whole + Σ_{sets 𝒲 of two or more wholes} B_𝒲, each term owned exactly once, by one whole or by one set of wholes; the uniqueness of the split is P15's. (E_whole: each whole's own amount, its pieces' own amounts and every term inside it; B_𝒲: the terms that touch exactly those wholes; CHECK-OUTGOING-WHOLES K2.3.)

*Proof.* (i), (iii): regroup finite sums by the partition; every pair of pieces is inside one class or across two. (ii) is `decay_totals_of_conservation` (D-6) with `owner` the class map of O1, which the theorem takes as any map. ∎ Checks B1 to B3 (500 members each, exact fractions).

**What O2 says about the energy at full strength.** The outgoing wholes' own amounts add to the parent's complete amount less the terms between the outgoing wholes (and between them and every other body of the arrangement, which are wholes of the same closed account). A sum of own amounts equal to the parent's holds exactly when the terms between wholes add to zero. This is the division R442 waits on (insight 81: "the ownership of each term is unique once the division into parts is given"); O1 gives the division.

**Where Step 1 stops.** What "apart" is in mathematics (X-21, the Geometry's) is not yet understood; O1 and O2 hold for every "apart", so no result here waits on it, while every numerical verdict on a named outcome does.

---

## 6. Step 2: no outcome separates the dimensions of one internal space

The question at full strength: does a collapse that separates the dimensions of ONE internal space on M3,1 leave any admitted outcome? "Separating the dimensions" has two readings, and each is answered.

### 6.1 Theorem N1 (a wave on part of a space's dimensions is no option) · DERIVED (on P4, P8, P9)

Let K_a be a space with d_a ≥ 2 and D′ a nonempty proper subset of D_a. A piece that is a wave on the coordinates of D′ alone is a function on a set that is not a space of the Geometry's list: the list holds K_a, whose standing waves are functions on all of K_a, and the compact line lists no part of a space as a space of its own. Granularity's options are the Geometry's admissible standing waves (P8), so no such piece is among them, and by registry 2.2 (msg_919) every outcome holding one has odds zero. On a space with one dimension no such D′ exists. ∎

### 6.2 Theorem N2 (warped Forms: a standing wave that does not vary along the base is constant) · DERIVED (mathematics; general in every base, every number of fibres)

Let K have coordinates (x, y_1, …, y_m), x on a base X, each y_j on a compact fibre F_j without boundary (or with held ends), with metric g = g_X(x) + Σ_j w_j(x) g_j(y_j), every w_j > 0, and the linear law ∂²_τφ = d²Δ_gφ (GEO-X-5), whose standing waves are the solutions of Δ_g f = λ f. If the functions 1, 1/w_1, …, 1/w_m are linearly independent on X, every standing wave that does not vary along x is constant.

*Proof.* For f = f(y), the base part of Δ_g acts on x-derivatives of f, all zero, and the volume density's y_j-dependence is that of √det g_j alone, so Δ_g f = Σ_j (1/w_j(x)) Δ_{F_j} f. Then Δ_g f = λ f for every x and y reads Σ_j (1/w_j(x)) Δ_{F_j} f(y) − λ f(y) · 1 = 0 for every x; by the independence, Δ_{F_j} f = 0 for every j and λ f = 0. A function harmonic on a compact fibre without boundary is constant along it (with held ends, it is zero); so f is constant along every fibre, hence constant. ∎

**The instance on file: GEO-S-1, the spin space's Form, in both of its charts** (an instance of N2; the Form is P10, UNTRACED, selected).
- The Hopf chart, g = dη² + cos²η dα² + sin²η dβ²: base η, circle fibres α, β, w = (cos²η, sin²η). Check C1a: for every F(α, β), Δ_g F = sec²η F_αα + csc²η F_ββ (symbolic). Check C1b: 1, sec²η, csc²η are independent (their Wronskian at η = π/6 is 1024√3/9, exact). Check C1d: e^{i(mα + nβ)} is a standing wave exactly when m = n = 0. Check C1e: each of the six ordered splits of {η, α, β} into two nonempty sides leaves a side without η.
- The hyperspherical chart, g = dχ² + sin²χ (dθ² + sin²θ dφ²): base χ, fibre the two-sphere with w = sin²χ. Check C2a: for every G(θ, φ), Δ_g G = csc²χ Δ_{S²}G (symbolic). Check C2b: 1, csc²χ are independent (Wronskian −4 at χ = π/4). Every split of {χ, θ, φ} leaves a side without χ.
- **[Fix 3] So on GEO-S-1, in every split of the three coordinates of its Hopf chart, of its hyperspherical chart, or of its Euler chart (and of their images under the isometries of S³), the piece on the side without the base coordinate is constant**: it carries the reading zero on every closed turn of K_S. No dimension split puts nonconstant spin-space content at two places. In other charts of K_S this fails (CHECK-OUTGOING-WHOLES K3.12 to K3.14): which coordinates are K_S's three dimensions is part of its Form (DIM-CHART, UNTRACED, selected with GEO-S-1). DP (a) also stands on registry 2.2's first clause read on outcomes (JUST IS), which needs no chart.

**N1 and N2 together, on the Geometry as approved (P9, P10):** six spaces have one dimension and admit no dimension split; the seventh, K_S, admits none with content on both sides [Fix 3: when K_S's three dimensions are the coordinates of the Hopf, hyperspherical or Euler chart (or their images under the isometries of S³); it fails for some other choice of three coordinates (CHECK-OUTGOING-WHOLES K3.12 to K3.14); which coordinates are K_S's three dimensions is part of its Form (DIM-CHART, UNTRACED, selected with GEO-S-1)]. So no admitted outcome separates the dimensions of any one internal space with content at two places: his "if it acts on individual dimensions in an internal space and separates them on m3,1, you won't have a stable solution", in the S-ADM sense, DERIVED on P4, P8, P9 and the Form P10 [Fix 3: with DIM-CHART; DP (a) also stands on registry 2.2's first clause read on outcomes (JUST IS), which needs no chart]. Which readings of K_S a collapse keeps (and so whether the side holding η can carry all of a parent's K_S content) is question 3's (DERIVE-KEPT-READINGS), not needed here. His msg_865 allows a pattern in a single dimension "if and only iff it's part of a larger standing wave": N1 and N2 concern a piece placed apart as part of a different outgoing whole; a pattern inside one whole, passing only with the rest of that whole, is D-JOINT's case within a whole (6.4) and is not excluded here.

### 6.3 Theorem N3 (the product class: where dimension pieces pass) · DERIVED (mathematics; a general counterexample class, PROOF_GATE 5a)

If K = K′ × K″ with the product metric g′ + g″ and the split follows the factors, then φ′ ⊗ 1 and 1 ⊗ φ″ are standing waves of K whenever φ′, φ″ are standing waves of K′, K″ (Δ_g(φ′ ⊗ 1) = (Δ_{g′}φ′) ⊗ 1). On every member of this class a dimension split with content on both sides is admitted (check C3: on the flat two-torus, e^{ikx} is a standing wave for every k). No space of the approved list is a member. So the exclusion of 6.2 rests on the Forms the Geometry holds, which is Granularity's admission (P8), and not on the standing-wave axiom alone.

### 6.4 The whole-turn readings alone · DERIVED (mathematics, P19)

- On D-SPACE with ALL-TURNS (P18), every basic reading of an admitted wave is already whole (K1 of DERIVE-KEPT-READINGS), so every split of the readings by dimension leaves every piece's readings whole: the readings never exclude a dimension split (check D1, 1 368 splits).
- On D-JOINT, with each separated group tested on its own joint turn, a split passes exactly when each group's own sum is whole (check D2: of 11 691 splits of parents whole on the joint turn with readings in thirds, 8 256 fail, and every one that fails has a part that is not whole; `domain_tests_general` holds on every member).

So the readings exclude a split only where a group's own sum is not whole; 6.2's exclusion holds on both trip domains, because it comes from the Forms. His words "Granularity will tell us" are met through Granularity's admission (P8), which includes the Forms' standing waves; they are not met by the whole-turn readings alone.

### 6.5 Shares of one space's content (not by dimension)

The same test decides any division of one space's content among separated wholes: on D-SPACE each piece's own readings must be whole; on D-JOINT with TRIP-APART each outgoing whole's joint sum must be whole. On file, its instance on the charge space: a lone +1/3 has turn multiplier −1/2 + i√3/2 ≠ 1 (check D3a; the census report's "A share standing alone", `proton_modal_thirds_fail`, `dSpace_single_iff`), and [Fix 4] on D-JOINT with TRIP-APART a separated whole with a charge turn of 1/3 passes exactly when its other spaces' turns add to −1/3 modulo whole numbers (the census: "A second inverse phase realizes cancellation algebraically"); if every other space of that whole turns by wholes and halves (HALF-ONLY, not on file), it fails, since 1/3 + k/2 is never whole (check D3b). Charge balance alone cannot exclude a separated fractional product; the exclusion is the whole turn's (`unit-electric-charge` 2.6, as on file).

### 6.6 Theorem DP (DAUGHTER-PARTITION, derived) · DERIVED on P4, P8 to P15; its admission clause on P16

On every outcome of positive odds: (a) every piece is a wave on whole spaces (N1; N2 on the approved Forms [Fix 3: with DIM-CHART; DP (a) also stands on registry 2.2's first clause read on outcomes (JUST IS), which needs no chart]); (b) it lies in exactly one outgoing whole (O1 (i)); (c) different outgoing wholes are apart (O1 (ii)); (d) each outgoing whole's additive totals are the sums over its own pieces and add to the parent's, and the complete amount of energy is the wholes' own amounts plus the terms between wholes (O2). On TRIP-APART (P16) in addition: (e) each outgoing whole passes Granularity's test alone (on its own trip domain, D-SPACE or D-JOINT), so every outgoing whole of an outcome with positive odds is an admitted whole (S-ADM). ∎

Without TRIP-APART, (a) to (d) stand; (e) holds on D-SPACE for every whole whose pieces are each whole on every space, and is not yet understood for a group whose pieces pass only jointly across places that are apart (5.2).

---

## 7. Step 3: the trip together, from the odds

### 7.1 The setting

At a collapse of a whole (any whole, among any other bodies), the options are outcomes (section 4). T := the separating options (k_o ≥ 2); W := the options of one whole (k_o = 1). Adm := the options that Granularity passes (on P16: every outgoing whole admitted) and that carry the parent's conserved totals. The collapse moves content and never removes it (registry 2.1), so every outcome holds at least one piece: k_o ≥ 1, and T and W hold every option. p := the odds of T at this collapse, the split share of `collapse-decay` 3.2.

**Registry 2.2's least step.** NEAREST takes, of the configurations Granularity allows, one at the least distance d = ‖x‖ + c|t|. Where it narrows the options to those at the least passing step, every statement below reads Adm within them. T1 is unchanged by any narrowing of the options (an option removed has odds zero already). T2 and T3 then need an admitted separating option at the least step; whether separating outcomes lie at the least step of the whole configuration's move is not yet understood ([Fix 13] A8 is registry 2.6 and X-20 registry 2.7, both JUST IS; A4 is weighed in DERIVE-EPSILON-FLOOR; Collapse list question 10). [Fix 7] T3's p < 1 needs an admitted one-whole option among the options NEAREST leaves: the parent's own placement as one whole (or another admitted one-whole option carrying its totals) must lie at that step, which is not yet understood (as for T2's separating options).

### 7.2 Theorem T1 (stable: zero odds of splitting, odds one of staying one whole) · DERIVED (on P1, P2, P3, P4)

If no option of T lies in Adm, then p = 0 and the odds of W are 1, at this collapse; if so at every collapse, S_n = 1 for every n (D-1): the whole's pieces stay one whole at every collapse, with odds one.

*Proof.* An option outside Granularity's set has odds zero (registry 2.2, msg_919); an option that does not carry the parent's totals has odds zero (A3 per event with ROLLS-OCCUR at the parent's wave, the face condition). So every option of T has odds zero, and the odds add to one (entry 2.1 per event) over W. Then D-1. ∎ On file this is `no_outcome_without_totals` with A = T (`stable_of_no_separating_option`, `stable_parent`; collapse-decay's draft), its `incompatible` read with "not passed" added. Check E1 (2 000 members, every odds vanishing off Adm).

[Fix 5] The zero split odds and S_n = 1 use registry 2.2 and A3 per event only; P3 enters only 'odds one of staying one whole'. The Lean on file carries T1 on the chance premises, `live` and `support` (UNTRACED) as well.

**This is "Anything that's stable" (S-LIFE), and it follows exactly.** It uses no size of any path, no form of the odds, and no premise on the motion between collapses: it holds for every way the particle takes its paths. Where his words say "very unlikely" and "highly unlikely", the mathematics gives more for a stable whole: the odds of splitting are zero, not small.

### 7.3 Theorem T2 (the converse) · [Fix 6] DERIVED on C2 read at a joint placement of several pieces (C2-JOINT, UNTRACED: C2's words concern a wave on M3,1; insight 83 calls the step to OCCUPY a candidate), P21, P22, and the draft's `support` and `live` (UNTRACED)

If some option of T lies in Adm, then p > 0. *Proof.* On C2 (his word) the wave is nonzero on that option, a region with interior (OPT-PLACE), except at points; `positive_odds_iff` (on the chance premises) gives it positive odds. ∎ Check E3. **So a whole stays one whole with odds one at every collapse exactly when it is stable** (no admitted separating option that carries its totals): `collapse-decay`'s D-2 (ii) with OCCUPY carried by C2 on regions.

### 7.4 Theorem T3 (the size) · DERIVED on P23 (and P20, P21 for the bound below one)

On the odds as shares of the summed amounts, p = ρ_T/(ρ_T + ρ_W), ρ_T the amount on the admitted separating options and ρ_W on the admitted one-whole options. The parent's own placement as one whole is admitted (the parent is an admitted whole), and on C2 its region carries a positive amount; so ρ_W > 0 and

  p < 1, and p ≤ ρ_T/ρ_W,

[Fix 7] at every collapse at which the parent's own placement as one whole (or another admitted one-whole option carrying its totals) lies among the options; where NEAREST narrows them to the least passing step, it must lie at that step, which is not yet understood (as for T2's separating options).

No whole splits with certainty at any one collapse, and p is small exactly when the amount on admitted separating placements is small beside the amount on one-whole placements. The curvature at the whole's place changes the size of p and never whether it is zero (`split_share_curved`, D-3; every other body's curvature enters through the physical volume). Check E2.

### 7.5 Between collapses: what "taking separate paths" can mean

Odds belong to the options of an event; between events there are routes, not outcomes. The odds of an option read its routes only through their summed number (DERIVE-PATHS-ODDS 3.4 and 7.1 item 3; AP1's M20; the dark fringe excludes the reading route by route). [Fix 9] This statement rests on M20 (IMPORT) or the dark fringe read with law 18's second half (UNTRACED, an IMPORT part) and on AMOUNT-LOCAL (`DERIVE-PATHS-ODDS` 3.4, 7.1 items 3 and 4); the result ("one whole at every collapse, whatever routes are taken") needs only T1 and registry 2.3. So routes on which the pieces part and meet again add to the amount at one-whole options, and routes that end with the pieces apart add to the amount at separating options, which Granularity removes for a stable whole. "The odds that the parts take separate paths between collapses" is therefore no quantity of the odds; the only odds are those at each collapse, T1 to T3, and they hold whatever paths are taken. With registry 2.3 (the collapse at all times) [Fix 9] every collapse is an event (registry 2.3; a step is the move between two successive collapses, registry 2.2), so a stable whole's pieces are one whole at every collapse. His "the odds calculation will say that the particle stays together when it goes on all possible paths" is DERIVED in this form.

### 7.6 Theorem T4 (what independent placements would give) · DERIVED (mathematics) on FACTOR-PLACE, examined only

Let not apart imply a distance at most r (a property X-21 would have to supply). If the joint amount at a placement were the product of the pieces' own amounts π_p (FACTOR-PLACE), the one-whole share before Granularity's filter is at most Π_{p ≠ p₀} max_x π_p(B(x, (n − 1)r)), n the number of pieces. *Proof.* One class means every piece is joined to p₀ by a chain of at most n − 1 steps of length at most r (the number n − 1 enters only inside this chain argument, PROOF_GATE G3), so every piece lies within (n − 1)r of p₀'s place; sum over p₀'s place and bound each other factor by its largest share in such a ball. ∎ Check E4 (640 members, every placement on lines of cells).

So under independent placements spread over many places, staying one whole would be rare before the filter. For a stable whole the filter restores odds one regardless (T1). For an unstable whole, p would be close to one wherever admitted separating placements hold most of the rest: his "very unlikely" would fail. **Registry 2.5 does not give FACTOR-PLACE**: it says each space's part reads only its own internal block, [Fix 8] and the joint odds of the placements are not fixed by each space's own odds: equal per-space odds allow joint odds of landing together from 0 to 1 (CHECK-OUTGOING-WHOLES K5.4). So the joint amount decides, and "very unlikely" for an unstable whole is a property of the joint amount at the collapse, that is, of the motion between collapses (A4, not on file).

[Fix 8] The author (1 December 2026, msg_968, its second sentence; HINT): "Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart so that the particle is separated." It can be read as odds per space for where each space lands (the kind FACTOR-PLACE examines) or as the joint outcome's odds; the derivation adopts neither, so no result reads against it.

### 7.7 What the observed lifetimes fix

On D-1 with one share p at every collapse and a Poisson number of collapses at rate r per unit of own time (P26, UNTRACED), the observed mean lifetime τ fixes r p = 1/τ only (insight 36; `rate_anchor`). With T3 (p < 1), r > 1/τ for every listed τ, on that instance; on equally spaced collapses Δ apart, p = 1 − e^{−Δ/τ} < 1 for every Δ, and no bound on the spacing follows. So "very unlikely at each collapse" means r τ much larger than one on the Poisson instance. The number of collapses per unit of own time on each space is not yet understood (TM-5, TM-12).

### 7.8 What follows for his words

- "the physics logically says "Anything that's stable"": DERIVED (T1) for S-LIFE, on registry 2.2, entry 2.1 per event and A3 per event; with T2, exactly then.
- "it's very unlikely that the particle will split apart": for a stable whole, stronger: zero (T1). For an admitted whole with an admitted separating option, p > 0 (T2) and p < 1 (T3); how small is not yet understood: it is the joint amount's share on admitted separating placements, read by observation only together with the collapse rate (7.7).
- "Anything that's stable" read as S-ADM (every admitted whole goes together) does not follow: an admitted whole with an admitted separating option that carries its totals splits with positive odds (T2). The muon is admitted and decays.

---

## 8. Step 4: the observations as constraints

The author (6 December 2026, msg_1467): "These observations are anchors, and constraints on the physics and math."

### 8.1 The per-event anchors (SOURCE-ROLLS-OCCUR, OBSERVED)

In single Compton events the recoil electron and the scattered quantum are registered as two wholes at separate places: a recoil track and the start of a secondary track (1925; of 38 plates with both, 18 within 20° of the direction energy and momentum kept in that one event fix), and two counters (1950; each of 89 measured events within ±1.5 × 10⁻⁸ s). These are observed members of O1 with two outgoing wholes, and of O2 (ii) for energy and momentum per event across the wholes. They test nothing about charge per event; charge per event is observed for one channel's bound: e → γν, mean lifetime above 6.6 × 10²⁸ yr at 90 % C.L., an outcome whose wholes' charges would not add to the parent's, [Fix 12] no signal found (90 % C.L. upper limit of 379 signal events). The signed baryon number per event is not tested by these sources.

### 8.2 The listing's decay channels (the census report, S3; `particle-patterns\README.md` lines 308 to 335, 437, 445 to 463)

Of 5 306 listing modes: charge, 2 195 ADMITTED, 9 ALARM, 3 102 NO-READING; signed baryon number, 2 813, 2, 2 491 (checks F1 to F4, exact). The report itself, as printed (line 437): "These listings do not test charge balance independently. 2,192 of the 2,195 charge admissions and 9 of the 9 charge alarms use a charge inferred from daughters on OPL-0240 itself. 0 modes have an OBSERVED charge on every participant." Of the 9 charge alarms, seven rest on identifying a generic parent with its single mapped row (line 461: "All seven PDG-SINGLETON alarms therefore rest on that identification (UNTRACED), not on the printed operands"); for S041.609 "whether the listing misprints the pions is not yet traced" (line 463); [Fix 10] S040.104 (printed p̄ K⁻ γ from a neutral parent) rests on a print its cited experiment does not carry (AAIJ 2024P names p K⁻ γ; the certified endpoint gives Q 0 → 0 and B 1 → 1, README line 467); S041.609 on a print not yet traced; the two baryon alarms (S041.722, S040.104) rest on prints their cited experiments do not carry (lines 465, 467). So no traced listing reads against O2 (ii); and, as insight 58 says, the cells read through daughters are consequences of A3 item 5, not tests of it.

### 8.3 What the listing adds as a constraint on the reading of his picture

The listing holds channels with two or more daughters each listed with nonzero J (for example every listed channel of three leptons: [Fix 11] the listing gives the twelve lepton rows J = 1/2 (IMPORT; the census's S2 rows)). Each such daughter carries a wave on the spin space, so the spin space's content is divided among several outgoing wholes. R1 (one place per space) cannot hold these channels (5.1); R2 holds them, and his picture is its case of one piece per space. This is a widening of his sentence, which states a sufficient condition, not a result against it.

### 8.4 The fractional-charge searches

No separated fractional product is found in the searches on file (S027, S015 and the others the charge pages list), as D-SPACE, or D-JOINT with TRIP-APART [Fix 4: together with HALF-ONLY], require (6.5). A null search excludes only with a positive lower bound on the detectable rates (insight 70), so they are constraints, not tests, of TRIP-APART. [Fix 4] The null searches constrain D-SPACE, and D-JOINT with TRIP-APART together with HALF-ONLY.

**Verdict of Step 4.** Every observation on file agrees with Steps 1 to 3. The per-event split into separately registered wholes with energy and momentum kept across them is observed; the charge sum per event is tested by one channel's bound only; the listing constrains the reading R2.

---

## 9. Step 5: what follows for the register rows, the Collapse row and question 6

- **R661 OUTGOING-WHOLES** ("each outgoing mode of a collapse belongs to one outgoing whole, and the outgoing whole's reading is the sum over its modes ... which waves leaving an event are separated wholes"). DAUGHTER-PARTITION: DERIVED (O1, DP (a) to (d)) on the definition of outgoing wholes and "apart". The sum over parts: DERIVED for every additive total (O2 (i), (ii)); for the amount of energy, the sum holds with the terms between wholes (O2 (iii)). COLLAPSE-FORM is not needed. What remains: "apart" in mathematics (X-21, the Geometry's) and TRIP-APART (each outgoing whole passes Granularity alone). The row's kind moves from "JUST IS candidate or DERIVABLE" to DERIVED on named premises, with TRIP-APART left.
- **R053 TRIP-DOMAIN.** NARROWED. Its question at the level of wholes ("which waves leaving an event make their own trips") is TRIP-APART; his "Anything that's stable" points to it (HINT), and [Fix 14] DP (e) shows that on it each outgoing whole of an outcome with positive odds, which makes its own trip, is an admitted whole. [Fix 13] Entry 2.7 is where TRIP-APART should be weighed (whether "itself" is each outgoing whole or the whole configuration); 2.7 does not settle it. Within one whole, D-SPACE against D-JOINT stands (EP-12); Step 2's exclusion of dimension splits does not depend on it (6.2, 6.4). What would decide TRIP-APART: a separated product whose pieces pass only jointly across places that are apart (a separated fractional pair, q and −q with q not whole, is the member on file); the null fractional searches constrain it (8.4) [Fix 4: they constrain D-SPACE, and D-JOINT with TRIP-APART only together with HALF-ONLY].
- **R829 EXOTIC-LINE.** NARROWED. The criterion is derived: a listed line is one whole exactly when a one-whole placement carrying its totals is admitted (Granularity's test of its joint set, X-g, R436); it is the opening of a channel [Fix 15] where a separating option becomes admitted and its outgoing wholes' own amounts plus the terms between them can equal the parent's complete amount (A3.1 with O2 (iii); `energy_closed` is the case with no terms between wholes); it is a continuum above a threshold where no one-whole placement carrying its totals is admitted and admitted separating placements are. Each line's verdict waits on that admission test (the Forms) and on its channel packages (OBSERVATION, as the row says).
- **R442 OWNERSHIP.** Its "division into parts" is O1's classes, at Step 1's strength; with insight 81 each energy term then has one owner (O2 (iii)). It now waits on X-21 for a named arrangement.
- **Collapse row C54 and question 6.** The partition and the sums are no longer a "just is" candidate: they follow from the definition of outgoing wholes, A3 per event and Granularity's admission, and the Collapse is needed for nothing beyond registry 2.1 to 2.3 (it occurs, it chooses among Granularity's options, at all times with one label). The trip part: T1 derives "anything that's stable goes together" exactly; T2 its converse on C2; T3 the size's form. **Question 6 now waits on:** (1) TRIP-APART, whether the waves of different outgoing wholes make their own trips (not yet understood; an observation of a separated product passing only jointly would decide it); (2) X-21, what "apart" is (the Geometry's); (3) for the size of the split odds of an unstable whole, the motion between collapses (A4) and the number of collapses per unit of own time (TM-5, TM-12); (4) [Fix 13] for T2 and T3, whether separating and one-whole outcomes lie at registry 2.2's least step (A4; question 10's comparison). Nothing here is offered as a law to close any of the four.

---

## 10. Exactly where this goes against established physics (bridge, then extension; `PHYSICS_RULES.md` items 8 and 14)

- **The premise.** In the textbooks the outgoing particles of a decay are given as asymptotic free states, each carrying additive labels; the grouping into particles is a property of the state space, not derived, and the amount of energy is shared among free daughters with the terms between them set to zero by taking them infinitely apart (IMPORT).
- **Bridge.** Where the terms between outgoing wholes add to zero, O2 (iii) gives the textbook balance: the daughters' own amounts add to the parent's; O2 (ii) gives the additive labels' balance for momentum, J_Q and the signed baryon number.
- **Extension.** The grouping is derived: the outgoing wholes are the classes of "not apart" of the collapse's placement (O1), each admitted by Granularity (DP), with no dimension split on the approved Forms (N1, N2); the complete amount carries the terms between wholes at every separation (O2 (iii)); a whole with no admitted separating option has zero odds of splitting, whatever its paths (T1); a decay needs no force (principles result 10). The burden is on the premise that the grouping into particles is given from outside the Geometry.
- **Observations that could decide.** A separated product whose pieces pass only jointly (TRIP-APART against D-JOINT across separated wholes; 9, R053); the age-resolved ratio of decays in successive equal bins of parent age (`collapse-decay` E1), which tells whether the split share per collapse is the same at every collapse.
- **General relativity.** No result here touches the step by which general relativity merges the frames' values into one causal boundary. Every reading is carried to one named observer by A3.2; no frame is singled out.

---

## 11. Lean cards (statements only) and the minimum-chain audit (msg_1441)

| Card | Statement | Verdict | Claim it carries |
|---|---|---|---|
| OW-1 `outgoing_wholes_partition` | for a finite type of pieces and a symmetric `apart`, with r := `EqvGen` (not apart): r is an equivalence; ¬ r p q → apart p q; every owner map whose different values are apart is constant on r-classes; (∃ p q, ¬ r p q) ↔ ∃ Q, Q nonempty, complement nonempty, every pair across Q apart | **WRITE** (card file `TR\proof_cards\R661_outgoing_wholes_partition.md`); LIKELY | DAUGHTER-PARTITION, the `owner` of D-6 (R661) |
| OW-2 the sums over wholes | `decay_totals_of_conservation` with `owner` := the class map of OW-1 | ONE-LINE | O2 (ii) |
| OW-3 the energy split by wholes | Σ_{p<q} b = Σ within + Σ across, by `Finset.sum_filter_add_sum_filter_not` on owner equality | ONE-LINE | O2 (iii), R442 |
| OW-4 `warped_piece_constant` | on a warped Form with circle fibres: if Σ_j (w_j x)⁻¹ ∂²_j f y = λ f y for every x, y and 1, 1/w_j are linearly independent, then every ∂²_j f = 0 and λ f = 0, and a periodic f with every ∂²_j f = 0 is constant; the Laplacian's reduced form carried openly as a hypothesis (a Mathlib gap) | **WRITE** (card file `TR\proof_cards\R661_warped_piece_constant.md`); POSSIBLE | N2 and its GEO-S-1 instance: no split of K_S's dimensions with content on both sides |
| OW-5 stable, together | `no_outcome_without_totals` with A := separating, its `incompatible` with "not passed" added; then `stable_parent` | ONE-LINE (draft, collapse-decay) | T1 [Fix 5: the Lean on file carries T1 on the chance premises, `live` and `support` (UNTRACED) as well] |
| OW-6 p < 1 | p = ρ_T/(ρ_T + ρ_W) < 1 when ρ_W > 0 | NOT NEEDED (no page claim rests on it; it is one line of arithmetic where used) | T3 |
| OW-7 independent placements | T4's bound | NOT NEEDED (examines a premise no result adopts) | T4 |

Gate (G8): N = 2 WRITE, general; S = 0; W = 0; T = 0.

---

## 12. The list of unfounded objections, each with the place that answers it (for the checker)

1. "The partition is assumed, not derived." O1 derives it from the definition of outgoing wholes for every "apart"; O1 (iii) shows it is the finest grouping the library's `Candidate` allows; only "apart" itself (X-21) is not fixed, and no result here depends on its form.
2. "A whole's reading is not the sum of its parts' because of binding." O2 (iii): for the amount of energy the sum holds with the terms between parts, each owned once; for momentum, J_Q and the signed baryon number the readings are additive (P14) and O2 (i), (ii) hold.
3. "Separating dimensions is excluded by the whole-turn test." 6.4 shows it is not, on D-SPACE; the exclusion is the Forms' (N2), with N3 marking where it would fail; this is Granularity's admission (P8), as his words say.
4. "N2 is a statement about one chart." [Fix 3] Founded in this form: "the exclusion depends on which coordinates are the dimensions" (CHECK-OUTGOING-WHOLES K3.12 to K3.14). DIM-CHART names it, three charts satisfy it (6.2), and registry 2.2's first clause carries DP (a) without a chart. N2 itself is general in every base and every number of fibres.
5. "Small odds of splitting are assumed." T1 gives zero for a stable whole with no premise on any size; T3 leaves the size of an unstable whole's odds not yet understood (7.7), and says what fixes it.
6. "SEPARATE makes the spaces land independently." T4's last paragraph: registry 2.5 concerns each space's internal block; the placement is one option of one event (registry 2.3, COL-11).
7. "The listing confirms the daughter sums." 8.2: it does not test them independently; its cells through daughters are consequences of A3 item 5 (insight 58); the per-event anchors and the electron's channel bound are the tests.
8. "The Collapse's workings are derived here." Section 0.3: only what the outcomes must be and their odds; how it selects is out of scope (registry 2.1, msg_955).

---

## 13. For Codex (THEORY_COMMON section 8)

OW-1 is pure mathematics about finite sets (an equivalence closure, its classes and cuts): it passes the division's first test and goes to Codex to draft, after the minimum-chain audit, with this file's section 5.1 and the card as its sources. OW-4's algebraic core (linear independence forcing each coefficient to vanish; a periodic function with zero second derivatives is constant) is mathematics too; its reading as the spin space's Form is Claude's.

---

## 14. For the author (plain words)

The mathematics carries all three of your points, and sharpens two of them. First, decay: if the pieces of a collapse land so that some of them are far enough from all the rest, the outcome is two or more particles, and that is the only way to get a decay. Each piece then belongs to exactly one outgoing particle, and its charge, momentum and baryon number add up particle by particle to the parent's; the energy adds up too once the energy between the outgoing particles is included. Second, the dimensions: a piece that holds only some dimensions of one internal space is not a standing wave the Geometry has, and on the spin space's shape every attempt to split its three dimensions leaves one side with nothing on it; the other six spaces have one dimension each. So Granularity does say no, as you put it. It says so through the shape of each space, not through the whole-turn readings alone. [Fix 3] On the spin space, "the collapse can't act on individual dimensions" comes out of the shape of the space when its three dimensions are the coordinates the spin space's shape is written in (three such coordinate choices were checked). With some other choice of three coordinates, a split would leave a standing wave on both sides. So which three directions are the spin space's dimensions is part of its shape. The registry's entry 2.2 ("no finer than an internal space") says the same thing directly, with no choice of coordinates needed. Third, the trip: for anything stable, the odds of splitting are not just small, they are exactly zero at every collapse, whatever paths the particle takes, and that needs nothing beyond the collapse obeying conservation and choosing among Granularity's options. For an unstable particle the odds of splitting at each collapse are always below one, and how small they are depends on how many collapses happen per second, which is not yet known. What is still open is whether two outgoing particles that are far apart each make their own trips (it seems natural, and it is what "anything that's stable" points to, but nothing on file proves it), and what "far enough apart" is in numbers.

**For the author, each item can be read alone.**
1. Nothing in this derivation reads against your words of msg_1470. Two widenings are listed: your picture "each internal space collapses to a different part" is the case of one piece per space; the listed decays with several daughters carrying spin need each space's content to be shareable among several daughters (8.3); and your "very unlikely" is, for anything stable, zero (7.2).
2. TRIP-APART (the waves of different outgoing particles make their trips separately) is the one new premise a result here rests on (DP (e)). It is not derived and is not offered as a law; an observed separated product whose pieces pass only together would decide it. Searched: `own trips|separated whole|far enough|anything that.s stable|split apart|go on the trip` in `GR-Dec 3\chris_words\`, and `own trips|separated whole|far enough|make.{0,10}trips|split apart|travel together` in `wp10_gr\chris_words_2026-11-12\`: msg_1470, msg_1471, msg_685, msg_696, msg_697 (decay as the spaces landing far enough apart), msg_1047; no word of yours on whether separated wholes make their own trips. Catalog: searched "waves of separated outgoing wholes make their trips separately", "a whole spread over two places apart passes the whole-turn test only jointly", "which waves leaving an event make their own trips as separate particles"; nearest: MSG:865 (quoted in 0.2; it allows a single-dimension pattern only inside a larger standing wave), AX:STANDING_WAVES:TRIP-DOMAIN, DER:momentum/MOMENTUM_GENERAL:WHOLE-TURN, MSG:71; none states TRIP-APART.
3. Your msg_1471 asked whether you still need to answer question 6. For the partition, the sums and the trip together, no: they are derived above from files already on file. What is left (TRIP-APART; what "apart" is in numbers; how many collapses happen per unit of own time; whether separating outcomes lie at the least step) is not yet understood and is a task for the mathematics or an observation, not a word you need to give.

**Checks.** `scripts\outgoing_wholes_checks.py`: 46 checks, FAILED: none (output beside it). **Tokens:** about 290 000 used of the 450 000 budget (an estimate: about 3 400 lines read, three script runs, two cards).

---

## Corrections applied

Applied by FIX-OUTGOING-WHOLES, Sunday 6 December 2026, from 18:44 PST (by `date`), from `docs\collapse-decay\reviews\CHECK-OUTGOING-WHOLES.md` section 5, in the checker's words, each marked "[Fix n]" where the check places it. Copies before the fixes: `DERIVE-OUTGOING-WHOLES.before_fix.md`, `TR\proof_cards\R661_outgoing_wholes_partition.before_fix.md`, `TR\proof_cards\R661_warped_piece_constant.before_fix.md`. The script `scripts\outgoing_wholes_checks.py` was run again (18:44 PST; output to a scratch file, byte for byte the same as `scripts\outgoing_wholes_checks_output.txt`): 46 checks, FAILED: none. No correction changes a computed line; the new computations the corrections cite (K1.3+, K1.4+, K2.3, K3.12 to K3.14, K4.6, K5.3, K5.4) are the check's, in `reviews\scripts\check_outgoing_wholes.py` (75 checks, FAILED: none).

1. Fix 1 (5.1, card OW-1): O1 (iii′) and (iv′) added. A strengthening.
2. Fix 2 (5.2 (ii), (iii); Step 1's row): O2 (iii) stated with a term on every set of two or more parts, each term owned by one whole or one set of wholes; the uniqueness of the split is P15's; momentum's additivity cited as A3.4's Σ_i p_i. A strengthening (the general case; the old pair form is its case on the quadratic Forms).
3. Fix 3 (6.2's last bullet, "N1 and N2 together", DP (a), Step 2's row, objection 4, section 14; P28 DIM-CHART added). **Rule 9, in so many words: this narrows N2's instance from "every split of the spin space's three coordinates" to the coordinates of the Hopf, hyperspherical and Euler charts (and their images under the isometries of S³), because the check computes a chart u of K_S (K3.12 to K3.14) in which a split carries a nonconstant standing wave on each side; DP (a) keeps its full strength through registry 2.2's first clause read on outcomes (JUST IS), which needs no chart.**
4. Fix 4 (6.5, 8.4, R053's deciding observation). **Rule 9, in so many words: this narrows the D-JOINT half of 6.5 from an exclusion of a lone third to an exclusion on HALF-ONLY (every other space of the whole turns by wholes and halves, not on file), because a separated whole with a charge turn of 1/3 passes D-JOINT exactly when its other spaces' turns add to −1/3 modulo whole numbers (K4.6); the D-SPACE half is unchanged; 8.4's null searches constrain D-JOINT with TRIP-APART only together with HALF-ONLY.**
5. Fix 5 (7.2; section 11's row OW-5): the zero split odds and S_n = 1 use registry 2.2 and A3 per event only; the Lean on file carries T1 on the chance premises, `live` and `support` as well. A strengthening of the word statement, and the Lean carrier's premises named.
6. Fix 6 (7.3's heading, P20; P29 C2-JOINT and P30 `support`, `live` added). **Rule 9, in so many words: the statement of T2 is unchanged; its label is narrowed to name one more UNTRACED premise, C2 read at a joint placement of several pieces (C2-JOINT), because C2's words concern a wave on M3,1 and insight 83 calls the step to OCCUPY a candidate; the draft's `support` and `live` (UNTRACED) are named too.**
7. Fix 7 (7.4; 7.1; P23 with ODDS-1). **Rule 9, in so many words: this adds a hypothesis to T3's p < 1 and to "No whole splits with certainty at any one collapse": it holds at every collapse at which the parent's own placement as one whole (or another admitted one-whole option carrying its totals) lies among the options, and, where NEAREST narrows them to the least passing step, at that step, which is not yet understood; the mathematics requires it, because a collapse at which only separating options lie at the least step has p = 1 (K5.3).**
8. Fix 8 (7.6's last paragraph; P5): registry 2.5 does not give FACTOR-PLACE because equal per-space odds allow joint odds of landing together from 0 to 1 (K5.4), not because of "one label for every space"; P5 reads one common label at every history time (C05); msg_968's second sentence quoted beside 7.6 as a HINT. Attribution; the conclusion is unchanged.
9. Fix 9 (7.5; P31 M20, P32 AMOUNT-LOCAL, P33 law 18's second half added): the side statement on routes names its premises; the result needs only T1 and registry 2.3; "every moment" reads "every collapse". Unnamed premises named; precision.
10. Fix 10 (8.2; Step 4's row): S040.104 traced to a print its cited experiment does not carry; the two baryon alarms traced likewise. A strengthening.
11. Fix 11 (8.3): the twelve lepton rows J = 1/2 are the listing's (IMPORT; the census's S2 rows), not line 215. A citation.
12. Fix 12 (P2, 8.1): ROLLS-OCCUR is checked independently; "unobserved" reads "no signal found (90 % C.L. upper limit of 379 signal events)". A strengthening of the label.
13. Fix 13 (the Read line, P3 to P6, 7.1, P16, R053, question 6 item (4)): the registry is v0.9; A8 is entry 2.6 and X-20 entry 2.7, both JUST IS; A4 is weighed in DERIVE-EPSILON-FLOOR; item (4) covers separating and one-whole outcomes; entry 2.7 is where TRIP-APART should be weighed. A strengthening.
14. Fix 14 (section 9, R053): the result is DP (e)'s, in one direction. Attribution.
15. Fix 15 (section 9, R829): the opening criterion reads with O2 (iii); `energy_closed` is its case with no terms between wholes. Consistency.

Not placed by the check, left as written: the Step 3 row's "always below one (T3)" and section 14's "always below one" (read with Fix 7); 7.8's "p < 1 (T3)"; the Step 3 row's "T2 DERIVED on C2" (read with Fix 6); section 3's list of unreviewed premises (P28 to P33 are not in it); section 11's row OW-4 and card OW-4's anchor (read with Fix 3 and DIM-CHART); 7.4's "on C2 its region carries a positive amount" (read with Fix 6). The old O2 (iii)'s "own amounts e_p ≥ 0" is not restated in Fix 2's words; the split does not use the sign.
