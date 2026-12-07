**State line.** Written by DERIVE-B1B (template T1, task B-1b of `reviews\TRIAGE-OBJECTS.md`), Monday 7 December 2026: read from 05:08 PST, checks and scratch Lean 05:20 to 05:34, text from 05:36 PST, word and quotation checks done 05:41 PST (by `date`; `check_words.py`: 0 in our own sentences on this file and both cards; every quotation of the author found in one of the two archives by `check_quotations.py`, its other hits being stretches between two quotations). THEORY_COMMON read, with its read-first list (PREMISE_RULE, PROOF_GATE, the Iron Man protocol, WORDS.md and the Words of COMMON_RULES whole; PHYSICS_RULES items 7 to 14 as handed at the start; the article template not read: this file is a derivation, not a page); GR_PROMPT.md read (section 4: every use of conservation below names A3.1 to A3.4). DONE: the five items of B-1b, each in the general case (any number of parts, spaces, bodies; no place singled out). Two new general results (PT, the action of one part's turn inside any sum of parts; DT-2, the exact readings each domain admits on one space), and a reduction of TRIP-DOMAIN, TRIP-APART and A1-J to one statement about which turns of the parts are routes; A3.1-J reduced to one number B_U. 23 exact checks pass, 0 fail (`scripts\b1b_domain_checks.py`, output `scripts\b1b_domain_checks_output.txt`). PT proved in scratch Lean (`LEAN\patterns_codex2\derive_b1b\PartTurn.lean`, `lake env lean`, exit 0, three standard axioms). Two cards (`TR\proof_cards\B1B_part_turn_action.md`, `B1B_domain_reading_projection.md`). **Answer to the task's question: no observation on file decides any of the readings; section 10 names the observations that would, with their sizes.** No other file changed; no sub-agent, no Codex, no `lake build`. NEXT: the independent check (T2) with the list of unfounded objections of section 16; then the minimum-chain audit of the two WRITE cards.

**Read** (about 3 000 lines; large files by headings and the parts named): the brief; THEORY_COMMON whole; PREMISE_RULE, PROOF_GATE, GR_PROMPT whole; THEORY_STEP_BRIEFS (T1 and the standing additions); DERIVE-RALL_MESSAGE; PRE_PROOF_GATE; TRIAGE-OBJECTS sections 1, 3 (B-1a to B-7), 4, 9 whole; `AXIOM_STANDING_WAVES_v0.5.md` whole; SECONDARY_AXIOMS_v0.6 EP-12; the registry v0.11 sections 1 to 3 (not edited); DERIVE-OUTGOING-WHOLES sections 0 to 6, 8, 9; DERIVE-TICK-LENGTH sections 2 to 5 and its law list; DERIVE-KEPT-READINGS 1.1 to 1.4; the register rows R013, R045, R046, R052, R053, R064, R077, R264, R436, R488, R501, R661, R667, R741, R748 (by script); the property rows G09, G11, G16 to G18, C09, C59, Y57; `DomainReadings.lean`, `ForceStrongOverlap.lean` (R264), `TripsFibreData.lean` lines 270 to 360, `SpeedFix.lean` lines 180 to 270, Part I's `Source.lean` header; the census report `particle-patterns\README.md` lines 86, 203 to 219, 601, 672 to 702, 983, 1001; `OBSERVATIONS_v0.1.md` OC-5, OC-6, OC-10, OC-11, OC-31, CA-1; the author's archive (section 0). TR = `TR\`; GR its parent; AX = `LEAN\patterns\reports\unified\axioms_premises\`.

# DERIVE-B1B · The domain of the standing-wave axiom: which turns are routes decides every domain; a part whose own turn is a route is tested on its own action whatever the other parts hold; what each domain admits; and why no observation on file decides

---

## 0. The author's words, the setup, the question

### 0.1 His words on the axiom and its domain (word for word from his archive, `...\wp10_gr\chris_words_2026-11-12\`; each a HINT)

- The author (30 November 2026, msg_855): "If it's not a proper stanging wave, then you have constructive and destructive interference. The wave function can't exist."
- The author (30 November 2026, msg_865), to "The domain: is the test applied to the whole wave, or to each mode separately?": "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future. There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."
- The author (30 November 2026, msg_901), to "are the quarks thirds of one whole wave that carries the particle's spin, or does each quark carry its own spin wave? The math supports the first.": "Let's go with what the math supports"
- The author (30 November 2026, msg_902): "this probably explains why some particles can't exist on their own (they carry part of a standing wave if they do)."
- The author (30 November 2026, msg_917): "granularity wouldn't permit a change in anything finer then an internal space. It's impossible to have a standing wave that fine. Granularity doesn't permit it."
- The author (2 December 2026, msg_1042), to "What isn't derived: why one trip adds exactly that phase.": "If it didn't, the wave would interfere with itself. This is essentially one of our most fundanental premises AXIOM (which we can prove with geometry)."
- The author (2 December 2026, msg_1043): "This might be asking us to prove something which isn't provable. We could say "why is green green?"" (The whole units are not asked about here.)
- The author (2 December 2026, msg_1047), to the axiom's wording: "yes"
- The author (6 December 2026, msg_1446), to the question whether the Geometry may hold a pairing between spaces (a widening of the approved compact line): "1. Yes, and we don't get to answer questions like this. We assume possibilities exist unless we can prove they can't."
- The author's msg_1445 (6 December 2026), on a link between internal spaces, is a HINT for the pairing between spaces (B12.5) and is not used here; nothing below says how any two internal spaces stand to each other: the angle between two spaces is not yet defined.
- The author (5 December 2026, msg_1381): "every particle has an overlap with every other particle within the causal boundary (this includes in the past and future). That's what makes them all connected - they literally are connected in m3,1."
- The author (7 December 2026, msg_1491): "I'm nervous answering this question because the interference is just a natural consequence of the math."
- The author (7 December 2026, msg_1496): "I guess our main goal right now is to ensure we're not sweeping under the rug a fundamental lack of understanding about a key peice of the physics."

Searched (both archives, `git grep -i`): "standing wave", "stanging", "whole wave", "one wave", "larger standing wave", "domain", "overlap", "whole unit", "superposit", "configuration space", "tensor product", "waves add"; found the messages above and msg_1374, msg_1377, msg_1378, msg_1444/1445, msg_1489 (on the overlap and the comparison), none later than msg_1496 on the domain. His later words do not change msg_865 on the domain; msg_1446 (later) says possibilities stand unless shown impossible.

### 0.2 The axiom, in the confirmed wording (AX `AXIOM_STANDING_WAVES_v0.5.md`; msg_1047)

"Only standing waves exist. A wave that makes trips round a closed turn of its Geometry exists only if its trips add in step. Otherwise it interferes with itself and cancels." Math: one trip multiplies the wave by e^{iA/s}, A the trip's action (A = 2πJ for a turn with reading J), s fixed by Planck's action; the wave exists ⟺ e^{2πiJ/s} = 1 ⟺ J ∈ sℤ. The axiom's own file: the turn returns the wave's data for every real J (`electric_turn_returns`); the selection comes from the phase being the action over s (`tripPhase_not_implied`). So the test reads an **action** (quadratic in the amplitude), not a winding.

### 0.3 The task (B-1b, TRIAGE-OBJECTS, word for word)

Items: B1b.1 TRIP-DOMAIN, D-SPACE or D-JOINT (G09, C09, R053); B1b.2 A1-J; B1b.3 A3.1-J; B1b.4 PRODUCT-ISO (Y57, R667); B1b.5 TRIP-APART (the remainder of R661). Question: "what does each reading (D-SPACE or D-JOINT; A1-J or not; A3.1-J or an energy of the overlap beside the members' own) predict for the observations on file (the fractional-charge searches, the listed hadrons and their channels), and does any observation on file decide? If none does, name the observation that would, with the size it must reach." It bears on the first-ranked fundamental gap: what one standing wave, and one registered configuration, are when parts or bodies overlap.

---

## 1. The results in brief

| Item | What the mathematics shows, in the general case | State |
|---|---|---|
| B1b.1 TRIP-DOMAIN | **DT-1:** every domain is the axiom applied to a group Λ of turn vectors (the routes); D-SPACE, D-JOINT, TRIP-APART and A1-J's turn part are the same statement at three levels of parts (spaces of a whole, wholes of an outcome, members of an overlap set); the admitted readings are sΛ* (K1 (ii), by substitution). **DT-2 (new):** on one space a, the readings admitted are exactly (s/d_a)ℤ, d_a the least number of turns of a alone that is a route, or every real number if no number of them is. **DT-3:** wherever the joint turn of the whole is a route, a change confined to one space keeps the whole admitted exactly when it is a whole number of units: D-SPACE and D-JOINT differ only on changes that move two or more spaces together. **PT (new; scratch Lean):** in any wave in which the parts' amplitudes add (or stand side by side), the trip that turns one part alone has the part's own action; every cross term adds nothing over the full turn. **DT-4:** on ALL-TURNS, a part is tested alone exactly when its own turn is a route, and its own turn fails to be a route exactly when the configurations the Geometry allows fix its phase relative to another part. So D-SPACE holds where no such phase is fixed; D-JOINT needs a fixed relative phase between spaces, which the approved "+" neither states nor excludes. | DERIVED (DT-1 to DT-3, PT: mathematics; DT-4 on ALL-TURNS); which phases are fixed: NOT YET UNDERSTOOD (NU-B1, NU-B2) |
| B1b.2 A1-J | On ALL-TURNS with each member's phase free (PLACE read as allowed), each member is tested on its own action (PT), on SIDE and on SUP alike; A1-J then follows on SIDE, and on SUP holds at every placement exactly when no two members pair on a common mode (TL-2 (b)); in PROD a member's phase is not a turn of its own (it is the joint phase), so only the joint test exists (TL-2 (c)). Every observation on file reads members that are wholes, which every reading admits; A1-J's only consequence not shared by its rivals is the tick (no observation on file, TL-6). | NARROWED; no observation on file decides |
| B1b.3 A3.1-J | **DT-5:** by A3.1 with Part I's `complete_amount` and the Forms' split (P16), an overlap set's complete amount in A's units is Σ_l φ_l E_l + B_U, B_U the entries owned by groupings of two or more members. A3.1 adds B_U once in every reading; A3.1-J is exactly B_U = 0. On SUP, B_U is the energy cross sum; it averages to zero over one member's unit number, and vanishes at every placement exactly when no two members pair on a common mode of positive frequency. Every observation on file reads complete amounts; none reads B_U. | DERIVED (the reduction); B_U NOT YET UNDERSTOOD (NU-B5); no observation on file decides |
| B1b.4 PRODUCT-ISO | It has two parts: one wave on a joint carrier, and one speed in every direction (`one_speed_product_iff`). The one-speed part is local and leaves the domain where DT-4 puts it; msg_865's "standing wave in all internal dimensions" holds with separate speeds (`WholeWaveEquation` takes any v_s), so it does not imply PRODUCT-ISO. The "+" states neither part. | NARROWED (decoupled from TRIP-DOMAIN); nothing on file decides |
| B1b.5 TRIP-APART | On ALL-TURNS, an outgoing whole is tested alone exactly when its own turn is a route: TRIP-APART holds exactly where separation leaves no fixed relative phase between outgoing wholes (SEP). **S-1:** on the census's picture of a whole as coherent shares c_i a (Σc_i = 1), a share's own turn would have action c_i²Q (PT); for every share with c_i²n not whole (every share of a one-unit whole), it is not a route inside an observed whole: the shares' relative phases are fixed. A share whose phase is free is tested alone and fails (msg_902's "they carry part of a standing wave"). | TRIP-APART reduced to SEP (NOT YET UNDERSTOOD, NU-B3); S-1 DERIVED on PT, ALL-TURNS and SHARES |
| The observations | Every observed whole has whole readings, and every domain admits every whole-reading whole (Λ ⊆ ℤ^A gives sℤ^A ⊆ sΛ*): no observation of such a whole can tell the domains apart. The null fractional searches are predicted (zero signal) by every domain in which the electric turn alone is a route; the others predict a rate nobody has computed, and a null result excludes only a predicted mean above ln(1/(1 − CL)). | **No observation on file decides.** The deciding observations and their sizes: section 10.3 |

Proofs under the gate (G8): N = 2 (PT, DT-2), S = 0, W = 0, T = 0. Thought experiments: none.

---

## 2. Premise table

| # | Premise | Label | Where it acts |
|---|---|---|---|
| P1 | The standing-wave axiom: TRIP-PHASE (one trip multiplies by e^{iA/s}), ROUTE-TURN (every trip number open), EXIST-READING (exists ⟺ the trips add in step) | AXIOM (msg_1047; `TripsWholeTurn.lean`) | everywhere |
| P2 | ALL-TURNS: the axiom holds on every closed turn of the configurations the wave's Geometry allows that the wave makes trips round, and every such closed path is a route | UNTRACED as a formalization (DERIVE-KEPT-READINGS P6′); its words "a closed turn of its Geometry" are the axiom's; msg_865 beside it (HINT) | DT-4, PT's reading, S-1 |
| P3 | The action of a closed path made of turns is the sum of the actions of the turns it makes (KEPT-READINGS (1.1)); for a joint traversal of several spaces, PRODUCT-RETURN (`hProduct` of `domain_tests_general`) | (1.1) DERIVED for turns on a torus; PRODUCT-RETURN UNTRACED as physics | DT-1, DT-2 |
| P4 | K1 (i), (ii): the axiom on a set Γ of turns admits exactly s⟨Γ⟩* | DERIVED (mathematics; DERIVE-KEPT-READINGS, checked) | DT-1 |
| P5 | The action of a closed path b(φ) of complex amplitudes is ∫₀^{2π} Im(conj b · b′) dφ; on a mode, \|b\|² is its action (A2's normalization, E = Σ ω\|b\|²) | DEFINITION, with A2 (DERIVED on each named free family; UNTRACED for an interacting pattern, TL P8) | PT |
| P6 | 𝒞, the configurations of a set of parts that the Geometry allows; whether 𝒞 fixes the phase of one part relative to another | NOT YET UNDERSTOOD (the approved "+" "claims no product, no shared metric, no coupling": it states none and excludes none; msg_1446, HINT) | DT-4 |
| P7 | The Geometry's compact line M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E | approved (THEORY_COMMON 2) | DT-4, section 8 |
| P8 | Each space's Form is linear (GEO-X-5): every combination of a space's modes is a solution | UNTRACED (selected) | DT-4 (i) within one space |
| P9 | PLACE: each member moved anywhere on M3,1 and multiplied by any unit number; PLACE-ALLOWED: PLACE read as configurations the Geometry allows | PLACE: DEFINITION (DERIVE-TICK-LENGTH section 2); PLACE-ALLOWED: UNTRACED, new | section 6 |
| P10 | SIDE, SUP, PROD (the members side by side, added, or multiplied on the configuration space) | UNTRACED readings; PROD's QM-CONF IMPORT (TL P11 to P13) | sections 6, 7 |
| P11 | A1 for each member, Q_l = n_lħ | AXIOM (through `calibrated_packet`, TL P7) | sections 6, 9 |
| P12 | A1-J; A3.1-J | UNTRACED (TL P14, P15) | sections 6, 7 |
| P13 | A3.1 (every form of energy added in once, every potential energy included); Part I's `complete_amount` (any entries, any division, each entry once) | AXIOM; PROVED, reviewed (General/Source.lean) | DT-5 |
| P14 | A3.2 (an energy read at a place comes to f·E in A's units); `moving_observer_reads` (f/γ) | AXIOM; PROVED, review pending | DT-5 (φ_l) |
| P15 | A3 item 5: J_Q and the signed baryon number kept in every collapse | AXIOM (A3_AND_P0_v0.6) | section 10 |
| P16 | Every energy reading of the Forms splits in one way into each part's own amount and terms between parts | DERIVED on the Forms (DERIVE-OUTGOING-WHOLES P15; Forms UNTRACED) | DT-5 |
| P17 | SHARES: a whole as coherent shares c_i a of one wave a, Σ_i c_i = 1, real c_i | the census's definition (`particle-patterns\README.md` line 680); HINT msg_901, msg_902; UNTRACED as physics | S-1 |
| P18 | Registry 2.2 (the collapse chooses only among Granularity's options), 2.5 (each space's part reads its own block) | JUST IS | DT-3, section 10 |
| P19 | C2: every two bodies of one causal universe overlap | the author's word (msg_1381, msg_1460); JUST IS candidate (row C26) | section 6 |
| P20 | SEP: whether separation of outgoing wholes leaves a relative phase fixed | NOT YET UNDERSTOOD (new name for TRIP-APART's content) | section 9 |
| P21 | OC-6 (Lee et al. 2002): 1.7 × 10⁷ drops, none with residual charge between 0.15 e and 0.85 e; Gaussian peaks of spread 0.021 e, as printed | OBSERVED (through the drag relation, L6 kind); its abundance limit IMPORT | section 10 |
| P22 | The listing's hadrons and decay channels (census report S2, S3) | OBSERVED where the census marks it; quark roles and inferred daughter charges IMPORT (OPL-0240) | section 10 |
| P23 | The Gaussian shape of OC-6's peaks beyond the measured range; a null search read through a Poisson model | IMPORT (models), used only for the sizes of 10.3 | 10.3 |
| P24 | OneSpeedProduct (PRODUCT-ISO's symbol); `one_speed_product_iff`, `whole_equation_forces` | UNTRACED (premise); PROVED (mathematics) (`SpeedFix.lean`) | section 8 |
| P25 | Mathematics: duality of subgroups of ℤⁿ, Smith normal form; integrals of cos and sin over a full turn | mathematics (PREMISE_RULE item 12) | DT-2, PT |

**Uses of conservation.** A3.1: DT-5 (the complete amount with every grouping's entry once, through `complete_amount`). A3.2: DT-5 (each member's amount in A's units, φ_l E_l, with φ_l = f_l on a platform and f_l/γ_l in motion; the moving form is `moving_observer_reads`, A3.3's form for an observer in motion, used only there). A3.4: not used. A3 item 5: section 10.1 (separated fractional wholes would come in sets whose electric readings add to the parent's).

## 3. Law list (every law met, as a red flag)

| Law or law-like statement | Label | What rests on it here | Verdict |
|---|---|---|---|
| TRIP-DOMAIN as D-SPACE, or as D-JOINT | UNTRACED either way | nothing: DT-4 locates it | not a law here: reduced to P6; NOT YET UNDERSTOOD |
| ALL-TURNS | UNTRACED (formalization) | DT-4's identification, PT's reading, S-1 | on the author's list already (KEPT-READINGS); named in every sentence that rests on it |
| PRODUCT-RETURN | UNTRACED | DT-1's joint turns across spaces | listed; DT-1 also holds for every Λ as mathematics |
| A1-J | UNTRACED | TL-2 (b), (c), (e) (cited) | narrowed (section 6); to the author's list as a reading |
| A3.1-J | UNTRACED | TL-2 (c), (e) (cited) | criterion 1 for its form: DT-5 derives it as B_U = 0 from A3.1; B_U itself NOT YET UNDERSTOOD |
| TRIP-APART | UNTRACED | DERIVE-OUTGOING-WHOLES DP (e) (cited) | reduced to SEP (section 9) |
| PRODUCT-ISO | UNTRACED | `whole_equation_forces`'s reading | decoupled from the domain (section 8); stays on the list |
| PLACE-ALLOWED | UNTRACED, new | section 6's per-member test | to the author's list as a reading; nothing offered to impose it |
| SHARES | UNTRACED as physics; HINT msg_901 | S-1 | named in S-1's statement |
| a lone fractional share cannot exist (confinement as dynamics; EP-12's heading) | IMPORT (EP-12) | nothing | comparison only (section 12) |
| QM-CONF (bodies compose only by product on configuration space) | IMPORT | nothing | comparison only (section 12) |
| Gaussian tails; Poisson model of a null search | IMPORT | the sizes of 10.3 only | not load bearing on any result |

No law is offered to be imposed (physics item 10). Unreviewed laws and imports the results rest on: ALL-TURNS (DT-4, S-1), PRODUCT-RETURN (DT-1 across spaces), PLACE-ALLOWED (section 6), SHARES (S-1), the Forms (P8, P16). PT, DT-1 to DT-3 and DT-5's reduction rest on none.

---

## 4. The objects and the class

- **Parts.** A finite set A of parts, of any number, at any of three levels: (L1) the internal spaces of one whole; (L2) the outgoing wholes of one outcome; (L3) the members of one overlap set. Each part a has a turn (a closed path that returns its data) with reading J_a (an action). A turn vector ω ∈ ℤ^A turns each part a by ω_a whole turns; e_a turns a alone; 1_W turns every part of W ⊆ A once.
- **Routes.** Λ ⊆ ℤ^A, the subgroup of turn vectors that are routes (closed turns the wave makes trips round). **The admitted set** D_Λ := {J ∈ ℝ^A : ω·J ∈ sℤ for every ω ∈ Λ} = s·Λ*.
- **The configurations** 𝒞 (P6) and, for a part p, its **own turn** at a configuration: the path that rotates p's phase (or p's values on its turn) alone, the other parts held.
- **The class of every statement:** every finite A at every level, every Λ, every 𝒞, every s > 0, every overlap set of N members of any form, every arrangement and clock rate, every observer (readings carried to A, the observer at infinite distance, by A3.2; a conversion of units). No place singled out: there is no difference between inside and outside L, and L enters no statement. No approximation.
- Nothing below says how any internal space stands to another or to M3,1.

---

## 5. Step 1: TRIP-DOMAIN (B1b.1)

### 5.1 DT-1: one statement at three levels · DERIVED (K1 (ii) by substitution)

For every A and every Λ ⊆ ℤ^A, the axiom applied on every route admits exactly D_Λ = sΛ* (K1 (ii), DERIVE-KEPT-READINGS 1.2, with its D the number of parts and Γ a generating set of Λ; the joint turn's action is the sum, P3). Its instances:

- **D-SPACE** (L1): e_a ∈ Λ for every space a ⟺ Λ = ℤ^A ⟹ D_Λ = sℤ^A (`domain_tests_general`, first conjunct).
- **D-JOINT** (L1): Λ = ℤ·1_A ⟹ D_Λ = {J : Σ_a J_a ∈ sℤ} (`domain_tests_general`, second conjunct).
- **TRIP-APART** (L2): 1_W ∈ Λ for every outgoing whole W (each passes alone); its rival, only 1_A ∈ Λ (the outcome passes jointly).
- **A1-J's turn part** (L3): 1_U ∈ Λ for the overlap set U.

Order (mathematics, sums in Λ): {e_a : a ∈ W} ⊆ Λ ⟹ 1_W ∈ Λ; 1_{W_j} ∈ Λ for a partition {W_j} of U ⟹ 1_U ∈ Λ. So D-SPACE for every whole ⟹ TRIP-APART's test ⟹ A1-J's turn part; no converse holds (K1 (ii): a group of smaller rank admits a real family). (`domain_tests_general` is placed in `Patterns/Stage1/ForceStrongOverlap.lean` as row R264, frozen; the register's state still reads "to come".)

### 5.2 DT-2: what each domain admits on one part · DERIVED (mathematics; new; card B1B-DT2)

**Statement.** For every A, Λ ⊆ ℤ^A, s > 0 and part a: let d_a be the least d ≥ 1 with d·e_a ∈ Λ. Then {J_a : J ∈ D_Λ} = (s/d_a)ℤ. If no positive multiple of e_a lies in Λ, then {J_a : J ∈ D_Λ} = ℝ.

*Proof.* (⊆) Apply the test to ω = d_a e_a: d_a J_a ∈ sℤ. (No multiple) Then e_a is not in the rational span of Λ (clearing denominators would give a multiple in Λ), so not in its real span; there is a real v whose pairing with every ω ∈ Λ is zero and v_a ≠ 0; t·v ∈ D_Λ for every real t, and its a-entry t·v_a takes every real value. (⊇) Λ ⊆ ℤ^A gives ℤ^A ⊆ Λ*, so the a-entries of Λ* form a subgroup of ℝ containing ℤ and inside (1/d_a)ℤ: it is (1/k)ℤ with k dividing d_a. If k < d_a, every x ∈ Λ* has k·x_a ∈ ℤ, so k e_a ∈ (Λ*)*. For a subgroup of ℤ^A, (Λ*)* = Λ: Λ* is the dual of Λ inside the real span W of Λ plus the vectors with zero pairing with W, so (Λ*)* lies in W and is the dual of that dual lattice, which is Λ. So k e_a ∈ Λ with k < d_a, against the least d_a. ∎

Checks: line D of the script, 1 199 random subgroups of ℤⁿ (n = 2 to 5), every coordinate: d_a by Smith normal form agrees with membership solved over ℤ; an explicit dual vector with J_a = s/d_a passes every test; every dual basis vector has d_a·J_a whole; in the real case an explicit v with zero pairing and v_a ≠ 0. D-inst: D-SPACE gives sℤ and D-JOINT gives ℝ on every space, 2 to 7 spaces. D-thirds: the routes {ω : ω_Q ≡ ω_C (mod 3)} with the joint turn give d_Q = 3, readings (s/3)ℤ, the pair (1/3, −1/3, 0, …) admitted, and the electric turn alone not a route.

**What it says.** A separated whole can carry a non-whole electric reading exactly when the electric turn alone is not a route (e_Q ∉ Λ); its electric readings are then (s/d_Q)ℤ (thirds exactly when d_Q = 3) or every real number. K1 (ii) said only that some reading is not whole; DT-2 names which and gives the exact set. R748 (`fractionalSignal`, proved in scratch on D-SPACE) is its instance d_Q = 1.

### 5.3 DT-3: a change confined to one space · DERIVED (mathematics)

For J ∈ D_Λ, the change J ↦ J + δe_a keeps admission exactly when δ ∈ (s/g_a)ℤ, g_a the greatest common divisor of {ω_a : ω ∈ Λ} (each test changes by ω_a δ; every δ passes when every ω_a is zero). Wherever the joint turn of the whole is a route (msg_865's "a standing wave in all internal dimensions"), g_a = 1: **a change confined to one space is admitted on every such domain exactly when it is a whole number of units** (script line DT-3, 400 random Λ). So with registry 2.2 (the collapse chooses only among Granularity's options) an outcome that changes one space's reading alone changes it by whole units on D-SPACE, on D-JOINT and on every domain between; the domains part only on outcomes that move two or more spaces' readings together by amounts that are not whole. Registry 2.5 (each space's part reads its own block) does not tell them apart by itself (DERIVE-OUTGOING-WHOLES T4: 2.5 does not give independent choices).

### 5.4 PT: the turn of one part inside a sum of parts · DERIVED (mathematics; new; card B1B-PT; scratch Lean)

**Statement.** For every finite family of modes, every amplitude B_K of the rest and every amplitude c_K of a part on each mode K (no condition on either: the part may share every mode with the rest, with any pairing): the closed path that turns the part's phase alone, b_K(φ) = B_K + c_K e^{iφ}, has action

  Σ_K ∫₀^{2π} Im(conj b_K · b_K′) dφ = 2π Σ_K |c_K|² = 2π Q_part,

the part's own action; the cross terms Re(conj B_K c_K e^{iφ}) integrate to zero over the full turn. The joint turn of rest and part together has action 2π Σ_K |B_K + c_K|², cross terms kept. The same holds on a values' plane (the electric turn's setting): with X = R(φ)X₁ + X₂, P = R(φ)P₁ + P₂, ∫₀^{2π} P·X′ dφ = 2π det(X₁, P₁), the part's own circulation.

*Proof.* Pointwise, Im(conj(B + c e^{iφ})·i c e^{iφ}) = |c|² + Re(conj B·c) cos φ − Im(conj B·c) sin φ; the integrals of cos and sin over [0, 2π] are zero; sum over modes. On the plane, R(φ)ᵀR′(φ) is the fixed quarter turn and ∫₀^{2π} R(φ) dφ = 0. ∎ Lean (scratch, `PartTurn.lean`): `part_turn_action`, `part_turn_action_modes`, `joint_turn_action`, exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`. Script lines P1 to P4 (P3: three members on three common modes with any placement phases).

**What it says.** Wherever a part's own turn is a route, the axiom tests that part on its own action, exactly as if it were alone, whatever the other parts hold on the same modes and whatever their pairing. The files' ORTH-TRIPS (`orthTrips_iff_fibreDataOrth`, `survivesOwnTrips_iff`) tested each part alone only for parts with zero pairing; PT removes that condition. In PROD (product of the members' waves) a member's phase is not a turn of its own: multiplying one factor by e^{iφ} multiplies the product by e^{iφ}, so every member's turn is the same path, the product's own phase turn, and PT does not apply.

### 5.5 DT-4: which turns are routes · DERIVED on ALL-TURNS (P2)

On ALL-TURNS, a part p's own turn is a route exactly when the path that rotates p alone stays in 𝒞; with PT, **p is then tested on its own action, whatever the others hold**. So:

- (i) **No relative phase fixed.** If 𝒞 is kept by rotating each part alone, every e_a ∈ Λ and every part's readings are whole (K1 (i)): D-SPACE at L1, TRIP-APART at L2, A1 for each member at L3.
- (ii) **A relative phase fixed.** If 𝒞 is kept by rotating p and q together but not p alone, p's own turn is not a route, the joint turn of p and q is, and only their joint reading is tested (DT-2: p's readings then lie in (s/d_p)ℤ or ℝ). This is the case msg_865 allows: "a pattern in a single dimension or space ... can exist if and only iff it's part of a larger standing wave".

What the files give about 𝒞:
- **Within one space:** the Forms on file are linear (P8), so every combination of a space's modes is a solution and no mode's phase is fixed relative to another's by the Form (UNTRACED Forms).
- **Between the spaces of one whole:** the approved "+" states no fixed relative phase and excludes none (P6; msg_1446). So L1 is not decided by the approved Geometry: D-SPACE holds on ALL-TURNS exactly where the Geometry fixes no relative phase between spaces; D-JOINT needs one. This is the same open place as the pairing between spaces (B12.5; msg_1086, "We need to "know how to make the decision"").
- **Between bodies:** PLACE (each member multiplied by any unit number) leaves every relative phase free; read as allowed (PLACE-ALLOWED), every member is tested alone (section 6). Whether an overlap of two bodies fixes their relative phase is the overlap as a quantity (B1c.3).
- **Between the shares of one whole:** section 9.2 (S-1): on the SHARES picture, the observed wholes require it.

**State of B1b.1.** DERIVED: every domain is D_Λ (DT-1); what each admits (DT-2); single-space changes agree on every domain (DT-3); a part is tested alone exactly when its own turn is a route, whatever the overlap of amplitudes (PT, DT-4). Not yet understood: which relative phases the Geometry's allowed configurations fix (NU-B1, NU-B2), and ALL-TURNS's reach (NU-B4). TRIP-DOMAIN is thereby moved from Granularity to the Geometry's allowed configurations; it is not closed.

---

## 6. Step 2: A1-J (B1b.2)

- **On ALL-TURNS with PLACE-ALLOWED:** each member's unit-number turn is a route; by PT its action is 2πQ_l whatever the others hold (script P3), so the axiom gives A1 for each member, Q_l ∈ ħℤ (s = ħ, registry 3.1), on SIDE and on SUP alike. The joint unit-number turn has action 2πQ_U with the cross terms kept (PT's joint form). A1-J at every configuration of PLACE's orbit then holds on SIDE (Q_U = Σ_l Q_l, TL-2 (e)) and on SUP exactly when no two members' coefficients pair on a common mode (TL-2 (b), card TL1). In PROD there is no per-member turn (5.4), and A1-J with A3.1-J holds at every spectrum exactly for members of one action number (TL-2 (c), card TL2).
- **So A1-J is not a separate premise on SIDE:** it follows from A1 per member. On SUP it is the statement "no two members of one overlap set pair on a common mode". With C2 (every two bodies of one causal universe overlap), that statement covers every two bodies of the causal universe.
- **What it predicts for the observations on file.** Every observation on file reads bodies that are themselves wholes with whole readings, which every reading admits (10.1). A1-J's only consequence that its rivals do not share is the tick's form (TL-3), and no tick is observed (DERIVE-TICK-LENGTH TL-6). Bodies that share a mode (lasers, condensates: Granularity row G18, named, not read at source on file) would bear on SUP with A1-J, but only once it is known whether the quanta of one mode are several members or one whole of several units (G18: "the joint wave's existence UNTRACED").

**State.** NARROWED: on ALL-TURNS with PLACE-ALLOWED, A1 per member is DERIVED (PT) on SIDE and SUP; A1-J adds nothing on SIDE and "no common mode" on SUP. No observation on file decides.

## 7. Step 3: A3.1-J, or an energy of the overlap beside the members' own (B1b.3)

### 7.1 DT-5 · DERIVED (A3.1 with `complete_amount`, P16)

Take as entries of `complete_amount` each member's own amount read by A, φ_l E_l (A3.2), and every term the Forms' split (P16) assigns to a grouping of two or more members. Each entry is added in once (A3.1). Then

  𝓜_U C² = Σ_l φ_l E_l + B_U,  B_U := the sum of the entries owned by groupings of two or more members,

and **A3.1-J (J_U's energy is the members' amounts added in once) holds exactly when B_U = 0.** A3.1 does not choose between "A3.1-J" and "an energy of the overlap beside the members' own": it adds B_U once in both, and the two are the cases B_U = 0 and B_U ≠ 0. (DERIVE-TICK-LENGTH's P15 notes that the rival "is not on file"; DERIVE-OUTGOING-WHOLES O2 (iii), with P16, puts the terms between parts on file. Reported, not changed.)

### 7.2 On each composition

- **SUP:** B_U is the energy cross sum Σ_{l≠m} Σ_K ω_K conj(c^l_K) c^m_K (placement phases). Its mean over one member's unit number is zero (script E1); it is zero at every placement exactly when every cross pairing on a mode of positive frequency is zero (TL-2 (b)'s second route; script E2 for members on different modes).
- **SIDE:** each member is its own component, so J_U's energy is Σ_l φ_l E_l by definition; B_U, if not zero, is then not an energy of J_U: SIDE with A3.1 needs every term between members to sit inside the members' own amounts as A reads them (through φ_l).
- **PROD:** TL-2 (c) with B_U: n× = (Σ_l n_l w_l + B_U/ħ)/Σ_l w_l, w_l = φ_l ω̄_l (the same algebra with the entry added); A3.1-J is B_U = 0.

### 7.3 What it predicts for the observations on file

Every observation on file reads complete amounts: the listed rest energies of wholes and channels; the deuteron capture gamma (CA-1, on disk), whose energy is a difference of complete amounts; OC-31 (CITED, not read on disk), whose two energy accounts agree. None reads a member's own amount inside an overlap set apart from the set's complete amount, so none reads B_U. **No observation on file decides A3.1-J.**

**State.** DERIVED: A3.1-J ⟺ B_U = 0. NOT YET UNDERSTOOD: B_U for an overlap set (NU-B5), which is the energy side of the overlap as a quantity (B1c.3).

## 8. Step 4: PRODUCT-ISO (B1b.4)

- **Its two parts.** `WholeWaveEquation C v lap ψ` (`SpeedFix.lean`) is one wave ψ on a product chart of M3,1 and the spaces, with each space's own speed v_s, together with OneSpeedProduct (one principal part with a single coefficient in registered product units). `one_speed_product_iff`: OneSpeedProduct ⟺ every v_s = C; `whole_equation_forces` uses only that conjunct; the equation conjunct alone forces nothing (`pde_conjunct_idle`).
- **One wave does not need one speed.** msg_865's "a standing wave in all internal dimensions" is one wave on all dimensions; the equation conjunct with any positive v_s is such a wave, and `separate_forms_any_speed` (units-distance-velocity 3.7) shows every positive assignment meets every Form. So msg_865 does not give PRODUCT-ISO; the one-speed part is its own content.
- **PRODUCT-ISO and the domain are independent.** The one-speed part constrains second derivatives on the carrier (a local condition); the domain is which turns of the parts are routes (DT-4), a condition on the allowed configurations. A fixed relative phase between spaces' values is neither required nor excluded by OneSpeedProduct, and OneSpeedProduct holds or fails on a carrier whatever its routes. PRODUCT-ISO's product chart with no relative phase fixed gives D-SPACE on ALL-TURNS (DT-4 (i)), as every carrier with no fixed phase does.
- **What in the Geometry would make it.** A joint carrier for the whole, with a principal part whose coefficients in registered product units are one number in every direction, ordinary and internal. The approved "+" claims "no product, no shared metric, no coupling": it states neither part; by msg_1446 neither is excluded.
- **Observations on file:** none tests an internal speed (units-distance-velocity E4). Deciding observation: section 10.3, O-5.

**State.** NARROWED (separated from TRIP-DOMAIN and from msg_865's one wave); NOT YET UNDERSTOOD (NU-B6).

## 9. Step 5: TRIP-APART (B1b.5), and the shares

### 9.1 TRIP-APART

DERIVE-OUTGOING-WHOLES DP (a) to (d) hold without it; DP (e) (each outgoing whole passes Granularity alone) rests on it. By DT-4 at L2 with PT: on ALL-TURNS, an outgoing whole is tested alone exactly when its own turn is a route, whatever the other wholes hold on the same modes (their overlap of amplitudes does not enter, PT). So **TRIP-APART holds on ALL-TURNS exactly where separation leaves no relative phase between outgoing wholes fixed (SEP).** SEP is what remains of R661 and of R053 at the level of wholes. Entry 2.7 ("a configuration the Collapse registers does not interfere with its own past and its own future") does not settle it: it compares a configuration with itself, and which configuration is "itself" is SEP's question.

### 9.2 S-1: the shares of an observed whole · DERIVED on PT, ALL-TURNS, A1 and SHARES (P17)

On SHARES, a whole of action Q = nħ is Σ_i c_i a, Σ_i c_i = 1, real c_i ∈ (0, 1). Turning share i's phase alone is the path a(1 − c_i + c_i e^{iφ}); by PT (B = (1 − c_i)a, c = c_i a) its action is 2π c_i² Q. If it were a route, the axiom would require c_i² n ∈ ℤ.

- **Inside an observed whole:** for every share with c_i² n not whole, its own turn is not a route, on ALL-TURNS: **the configurations of the whole fix the shares' relative phases.** Every share of a whole of one unit is such (0 < c_i² < 1); a third-share (c = 1/3) passes alone only when n is a multiple of 9 (script S1, S2). "Coherent" in SHARES is exactly a fixed relative phase; this is msg_865's case "part of a larger standing wave", at the level of shares, on the same spaces.
- **A share whose phase is free** (SEP releasing it) is tested alone (PT) and does not exist for c_i² n not whole: msg_902's "they carry part of a standing wave". This holds on every domain of the spaces (it uses the share's action, not its electric turn), and uses no force.
- **Beside it on file:** CONFINE-1 and EP-12 exclude a lone share through its electric turn on D-SPACE (`separated_electric`, `proton_modal_thirds_fail`), with the H-ADD thirds 2/3 and −1/3 (listing roles, IMPORT). On SHARES a share's own readings are c_i² times the whole's (census lines 215, 601, 700: three thirds carry one third of the whole's reading, the cross terms two thirds). The two pictures of a share give different readings of a lone share; S-1 uses SHARES only. Reported, not resolved here (it is C19's question).

**State.** TRIP-APART reduced to SEP (NOT YET UNDERSTOOD, NU-B3). S-1 DERIVED on the premises named.

---

## 10. Step 6: the observations on file

### 10.1 What every reading predicts

**General fact (mathematics):** for every Λ ⊆ ℤ^A, ℤ^A ⊆ Λ*, so sℤ^A ⊆ D_Λ: **every domain admits every whole whose readings are all whole.** An observation of such a whole cannot tell any two domains apart.

| Reading | The fractional-charge searches (OC-6; the listing's S027) | The listed hadrons (charges; spins OC-10) | Their channels (census S3; DERIVE-OUTGOING-WHOLES 8.2, 8.3) |
|---|---|---|---|
| e_Q a route (D-SPACE, or any Λ ∋ e_Q) | zero separated wholes with q ∉ eℤ (DT-2 with d_Q = 1; R748 on D-SPACE) | every listed whole admitted (whole charges; 2j = ℓ whole on K_S's own turns) | every listed channel admitted; no fractional outgoing whole |
| e_Q not a route, d_Q finite (e.g. the thirds routes) | separated wholes with q ∈ (e/d_Q)ℤ admitted, each with the opposite phase on the spaces that share its routes; rate not computed | the same admission | fractional pairs admitted as outgoing wholes, with A3 item 5 (their electric readings add to the parent's); rate not computed |
| e_Q not a route, no multiple (D-JOINT) | every real q admitted with the opposite phase elsewhere; which q occur needs the other spaces' Form readings (`joint_support` with a supplied set H, census line 1001; NU-B7); rate not computed | the same admission | the same, with a continuum of admitted readings |
| TRIP-APART against joint-only wholes (L2) | joint-only: a separated pair (q, −q) passing only jointly admitted; rate not computed | — | as the row above at the level of wholes |
| A1-J or not (L3) | no difference (members are wholes) | no difference | no difference |
| A3.1-J or B_U ≠ 0 | no difference | no difference (complete amounts only) | no difference (complete amounts only) |

### 10.2 Does any observation on file decide? No.

- Every whole on file has whole readings, admitted on every domain (10.1).
- The searches are null. A null result excludes a reading only if that reading predicts a mean number of detected separated wholes N_pred with N_pred > ln(1/(1 − CL)) for zero observed (Poisson model, IMPORT): ln 10 = 2.302585092994045684017991454684364207601 at CL 0.9, ln 20 = 2.995732273553990993435223576142540775677 at CL 0.95 (mpmath, 60 digits; 40 shown). No reading on file predicts any N_pred: it needs the production of separated wholes (C23), the admission on five spaces (C13) and the odds over internal readings (B-2). This agrees with DERIVE-OUTGOING-WHOLES 8.4 and EP-12 (a finite null result does not decide between the domains), now for every Λ.
- PRODUCT-ISO, A1-J, A3.1-J: nothing on file reads an internal speed, an overlap set's joint action apart from its members', or B_U.

### 10.3 The observations that would decide, with the size each must reach

- **O-1 (against every reading in which the electric turn alone is a route; DT-2).** One separated whole with an electric reading q ∉ eℤ, resolved from the whole-number peaks. Size: its residual must lie where the whole-number peaks give an expected number of false entries well below one. On OC-6's printed numbers (Gaussian peaks of spread 0.021 e, 1.7 × 10⁷ drops), the window 0.15 e to 0.85 e starts 50/7 = 7.142857142857142857… spreads from each peak, and the two tails give an expected 1.55398048124574815553720675754 × 10⁻⁵ whole-charge drops in the window (mpmath, 60 digits; 30 shown; the Gaussian form beyond the measured range is IMPORT): one drop found there would be resolved. Its denominator gives d_Q (or none: D-JOINT's continuum); its other readings name the spaces whose relative phase is fixed with K_Q (EP-12's deciding observation, now located: it reads P6).
- **O-2 (against a reading with e_Q not a route).** A null search in which that reading predicts N_pred > ln(1/(1 − CL)). The prediction is the missing part (NU-B8).
- **O-3 (DT-4 at the level of parts of one preparation).** The number of whole units in each part of a two-unit preparation, resolved through a distinguishing photon (the Collapse file's X-8, from COLLAPSE-1 Part 3; not on file). With the parts' phases free, PT tests each part alone and excludes parts 1/2 and 3/2 (`two_units_counterexample_not_orth`'s outcome); with their relative phase fixed, it is admitted. Size: a resolution better than half a unit per part.
- **O-4 (A3.1-J; SUP with A1-J).** An overlap set in which a member's own amount, read by a reading tied to its own packet alone (its own frequency law, through its own clock, TL-4), is compared with the set's complete amount read at once: B_U = 𝓜_U C² − Σ_l φ_l E_l, with |B_U| above the combined standard uncertainty of the readings. Or two bodies of one overlap set on one mode with nonzero pairing, once they are known to be two members (G18).
- **O-5 (PRODUCT-ISO).** `tagged_pair_iff`'s tagged size-and-frequency pair on one mode of a whole, read on the rulers and clock of C: a speed v_s with |v_s − C| above its uncertainty excludes PRODUCT-ISO (`one_speed_product_iff`). Proposed on file, not made.

---

## 11. What this does to the fundamental gap (TRIAGE-OBJECTS section 9, rank 1, with rank 2)

The first-ranked gap was "what one standing wave, and one registered configuration, are when parts or bodies overlap", carried by TRIP-DOMAIN, A1-J, A3.1-J and OE-2 as four UNTRACED premises. After this derivation:

1. **TRIP-DOMAIN, TRIP-APART and A1-J's turn part are one statement** (DT-1): which turns of the parts are routes. At every level, the answer is the same kind of fact: whether the configurations the Geometry allows fix one part's phase relative to another's (DT-4).
2. **Overlap of amplitudes is not what decides it** (PT): a part whose own turn is a route is tested on its own action whatever the others hold on the same modes, with any pairing. So, on ALL-TURNS, "one standing wave" of several parts is exactly a set of parts whose relative phases the allowed configurations fix; parts whose phases are free must each pass the axiom on their own. This is now a statement in mathematics, with the open part named.
3. **A3.1-J is the number B_U** (DT-5), the energy side of the same overlap.
4. **On the census's picture of shares, the observed wholes already require fixed relative phases between shares** (S-1).
5. **What is still not understood, exactly:** which relative phases the Geometry's allowed configurations fix, between the spaces of one whole (the same place as the pairing between spaces, B12.5) and between overlapping bodies (the overlap as a quantity, B1c.3); whether separation releases a fixed phase (SEP); B_U; and whether ALL-TURNS is the axiom's reach. These are fewer and narrower than the four premises they replace, and they all sit in the Geometry and the overlap. OE-2 (B-1a) and the composition (B-1c) are touched only through PT: the choice between SIDE and SUP does not change which parts are tested alone; PROD fixes the members' phases by construction.

Nothing here is swept: every result above that rests on ALL-TURNS, PLACE-ALLOWED, SHARES or the Forms says so.

## 12. Exactly where this goes against established physics (physics items 8 and 14: the bridge, then the extension)

- **QM-1: bodies compose by product on a configuration space (QM-CONF, IMPORT).** *Bridge:* where the members' relative phases are fixed and only the joint turn is a route, the test is the joint one, as in the product. *Extension:* PT shows that in the compositions in which amplitudes add or stand side by side, each member with a free phase is tested on its own action; in the product a member has no turn of its own (5.4). *Where the premise stops:* on the Geometry's one M3,1 (one M³ and one M¹ in the approved line; msg_1483 and msg_1381, HINTS) the configuration carrier is not the Geometry's, and the product at one place is not J× (DERIVE-TICK-LENGTH 5.4). *Deciding:* O-3, O-4.
- **QM-2: every free state carries a whole electric charge, by the choice of the symmetry group (IMPORT, comparison side, from memory: a compact one-parameter group with whole charges, and a global form of the group that ties electric thirds to the colour reading through a finite group acting on several spaces at once).** *Bridge:* DT-2's routes with d_Q = 1 give whole free charges; routes that join the electric turn to another space's give exactly the tied fractions. *Extension:* here the routes are not chosen to match the readings: they are whatever the Geometry's allowed configurations make them (DT-4), and DT-2 gives the readings they admit. *Where the premise stops:* it is a choice made to match the observed readings, not derived. *Deciding:* O-1.
- **QM-3: confinement as a dynamical premise (EP-12, IMPORT).** *Extension:* S-1 gives a lone coherent share of a whole (c_i² n not whole) no existence alone by its own action, on every domain of the spaces, with no force and no colour group. *Deciding:* O-1, O-3.
- **QM-4: a bound set's energy as its members' energies plus a pair potential (IMPORT; a gradient of a pair energy is IMPORT, THEORY_COMMON 5).** *Extension:* DT-5 writes the complete amount from A3.1 and `complete_amount`, with the terms between members as entries B_U owned by groupings; nothing is a pair potential. *Deciding:* O-4.
- **General relativity.** No result here uses the one fixed amount for every observer: every amount is read by A3.2 in A's units (φ_l E_l). The step by which general relativity merges the frames' values into one causal boundary is not touched. Agreement with either theory is a result nowhere above.

The burden is on each premise, not on the derivation.

## 13. Alarm check (physics item 7: premises first)

Against msg_865: DT-4 keeps "a pattern ... part of a larger standing wave" as case (ii); every domain considered tests the joint turn ("a standing wave in all internal dimensions"). Against msg_902: S-1 agrees. Against msg_917: no part finer than a space is used (shares are fractions of the whole on all its spaces). Against msg_1446: no possibility is excluded; DT-4 says what each gives. Against msg_1491: the test reads the action of the whole trip (integrated), not place by place. **No result conflicts with a hint; no alarm.** One difference between two files is reported (9.2: two pictures of a share), and one between two derivations (7.1: the terms between parts are on file).

## 14. What is not yet understood (exact statements; nothing offered to close them)

Each with where it stops and what rests on it (the Iron Man protocol's gap form, without its fourth item, which physics item 10 replaces).

- **NU-B1.** Whether the configurations the Geometry allows for the spaces of one whole fix the phase (or the values' turn) of one space relative to another. The approved "+" states none and excludes none. *Stops at:* P6; the pairing between spaces (B12.5). *Rests on it:* D-SPACE or D-JOINT within a whole (G09, C09, R053), the admission on five spaces (G11, C13), every free electric reading DT-2 allows.
- **NU-B2.** Whether the overlap of two bodies fixes their relative phase, so that PLACE's free unit numbers are not all allowed. *Stops at:* B1c.3; P9's PLACE-ALLOWED. *Rests on it:* A1 per member through PT (section 6), A1-J's form on SUP, DERIVE-TICK-LENGTH's class PLACE.
- **NU-B3 (SEP).** Whether separation of outgoing wholes releases a relative phase that was fixed inside the parent. *Stops at:* TRIP-APART (R661, R053 at the level of wholes). *Rests on it:* DERIVE-OUTGOING-WHOLES DP (e); whether a separated pair passing only jointly can exist.
- **NU-B4.** Whether every closed path of the allowed configurations is a route (ALL-TURNS as the reach of "a closed turn of its Geometry"). *Stops at:* P2. *Rests on it:* DT-4, S-1, section 6's per-member test, DERIVE-KEPT-READINGS K1's one reading per degree of freedom.
- **NU-B5.** B_U for an overlap set: whether the entries owned by groupings of members add to zero. *Stops at:* DT-5; the energy side of B1c.3. *Rests on it:* A3.1-J, so TL-2 (c), (e) and the tick's composition.
- **NU-B6.** Whether the Geometry holds a joint carrier for a whole and a principal part with one coefficient in every direction (PRODUCT-ISO's two parts). *Stops at:* the "+" (P7). *Rests on it:* `whole_equation_forces`'s reading (every internal speed C; units-distance-velocity C7).
- **NU-B7.** The readings each space's Form gives to the turn that enters a joint turn (which turn reads each attribute: the selectors). *Stops at:* B-12 and each space's selector. *Rests on it:* which electric readings D-JOINT admits on the Forms (`joint_support` with a supplied set H).
- **NU-B8.** The mean number of separated wholes outside sℤ^A that any reading predicts in a named search. *Stops at:* C23, C13, B-2. *Rests on it:* O-2, and with it every use of the null searches against a reading.

## 15. Lean: cards, the minimum-chain audit (msg_1441) and the gate

| Statement | Verdict | Card or carrier |
|---|---|---|
| PT (`part_turn_action`, `_modes`) | WRITE (pure mathematics; proved in scratch) | `TR\proof_cards\B1B_part_turn_action.md` |
| DT-2 (`domain_reading_projection`) | WRITE (pure mathematics; POSSIBLE, two GAPs) | `TR\proof_cards\B1B_domain_reading_projection.md` |
| DT-1 | ONE-LINE (K1 (ii) by substitution; `domain_tests_general` its two extremes) | — |
| DT-3 | ONE-LINE (the test on the joint turn, twice) | — |
| DT-4 | NOT NEEDED as Lean (the identification of routes under ALL-TURNS; PT carries its mathematics) | — |
| DT-5 | ONE-LINE (`complete_amount` by substitution) | — |
| S-1 | ONE-LINE (PT with B = (1 − c)a, then `survivesOwnTrips_iff`) | — |

Gate lines: G1 each card names its claim (PT: DT-4 and S-1; DT-2: section 10's table); G2 searched (catalog, three wordings each; section 17): nothing on file states either; G3 GENERAL (every finite family, every subgroup, every s; no number; the instances (D-SPACE, D-JOINT, thirds, n = 1) are substitutions); G4 no place, no L; G5 not one objection; G6 PT widens ORTH-TRIPS's per-part test, DT-2 contains `domain_tests_general`'s first two conjuncts; G7 each is needed by the claim named; G8 N = 2, S = 0, W = 0, T = 0; G9 the physics proof of each is its section here (5.2, 5.4), not load bearing; G10 the checker's brief carries G1 to G9.

## 16. Unfounded objections, each with the place that answers it

1. *"D-SPACE is standard, so the domain is settled."* Being standard proves nothing; DT-4: D-SPACE holds on ALL-TURNS exactly where no relative phase between spaces is fixed, and the approved "+" states none and excludes none (5.5).
2. *"The null searches exclude D-JOINT."* A null excludes only a predicted N_pred > ln(1/(1 − CL)); no reading predicts one (10.2).
3. *"Overlapping parts cannot be tested one by one because of their cross terms."* PT: the cross terms add nothing over a full turn of one part (5.4).
4. *"A1-J follows from A1 for each member."* Only on SIDE, or on SUP with no common mode; in PROD only for one action number (section 6; TL-2).
5. *"A3.1-J is A3.1."* A3.1 adds every grouping's entry once; A3.1-J is that those entries add to zero (7.1).
6. *"msg_865's one standing wave gives PRODUCT-ISO."* One wave on all dimensions holds with separate speeds (section 8).
7. *"S-1 imports confinement."* It uses PT, A1, the axiom and SHARES only; no force, no colour group (9.2).
8. *"DT-2 is K1 (ii)."* K1 (ii) says some reading is not whole; DT-2 says which and the exact set (5.2).
9. *"The derivation chose a domain."* It chooses none: it says what each case of the allowed configurations gives (msg_1446) (5.5, section 11).
10. *"The tail number decides something."* It is the size O-1 must reach; nothing is decided by it (10.3).
11. *"PT needs the parts to have zero pairing."* No: the scratch Lean has no hypothesis on B or c (5.4).

## 17. For the author (told, not asked)

- The question "which waves make their own trips" now has a mathematical form: a part is tested on its own whenever its own turn is a route, however much its amplitude overlaps the others (PT, proved in scratch Lean); its own turn stops being a route only where the Geometry fixes its phase relative to another part. So the domain question is the same question as the pairing between spaces (your msg_1086, msg_1446) and, for bodies, the overlap as a quantity.
- On the census's picture of a particle as coherent shares (your msg_901, msg_902), the observed particles require the shares' phases to be fixed, and a share with a free phase cannot exist alone by its own action: "they carry part of a standing wave".
- No observation on file decides the domain; one free fractional charge would (section 10.3, O-1, with its size).
- Two pictures of a share on file give different readings of a lone share (9.2); and one derivation calls the energy between members "not on file" where another derived it (7.1). Both are reported for the next check, not changed.

Searched: "standing wave", "whole wave", "one wave", "domain", "overlap", "superposit", "configuration space", in both archives; found the messages of section 0, nothing that answers NU-B1 to NU-B8. Catalog: searched "which waves make their own trips whole-turn test domain each space or joint wave"; nearest: MSG:865, DER:momentum/MOMENTUM_GENERAL:WHOLE-TURN, AX:STANDING_WAVES:TRIP-DOMAIN. Catalog: searched "joint configuration of overlapping bodies action whole number of units"; nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:1110, MSG:1381. Catalog: searched "energy of the overlap beside the members own amounts added in once"; nearest: MSG:925, MSG:1406, MSG:1397. Catalog: searched "one wave for the whole particle one speed product of spaces"; nearest: SPEC:units-distance-velocity:3.7, MSG:865, `whole_equation_forces`. Catalog: searched "outgoing wholes make their trips separately pass Granularity alone"; nearest: MSG:917, MSG:865, DER:object-granularity/DERIVE-OPT:COLLAPSE-DEF2. Catalog: searched "the turn of one part's phase alone has the action of that part's own reading the cross terms average to zero over the full turn"; nearest: `fibreDataOrth_iff_wholesAreParts`, `orthTrips_iff_fibreDataOrth`, `OrthTrips` (each for parts with zero pairing). Catalog: searched "coherent shares relative phase fixed share alone action c squared times the whole"; nearest: SETTLED:the-odds-of-the-collapse-follow, `whole_wave_no_separate_up_spin`, DER:force-electrostatic-overlap/DERIVE-LOCAL-FACTOR:LF-5. `plan\QVET_1.md`, `QVET_2.md`, `catalog\verdicts.jsonl`: nothing closes TRIP-DOMAIN, TRIP-APART, A1-J or PRODUCT-ISO.

## 18. For Codex (CODEX_CLAUDE_DIVISION: pure mathematics, frozen first)

- Card B1B-DT2 (`domain_reading_projection`): Lean in ROOT-L, after the freeze; its two GAPs are named on the card.
- Card B1B-PT: the scratch proof is on disk; placement after the freeze (or Codex may add the values' plane form, script line P4).

## 19. Scripts and files

- `docs\object-granularity\derive\scripts\b1b_domain_checks.py`; output `b1b_domain_checks_output.txt` beside it: 23 PASS, 0 FAIL. Exact arithmetic (sympy, Smith normal form, fractions) except line T (mpmath, 60 digits, not rounded inside; digits shown as stated).
- `LEAN\patterns_codex2\derive_b1b\PartTurn.lean` and `PartTurn_compile.log` (`lake env lean` from `LEAN\patterns`; exit 0; no `sorry`; three standard axioms).
- Cards: `TR\proof_cards\B1B_part_turn_action.md`, `TR\proof_cards\B1B_domain_reading_projection.md`.
- No other file changed.
