STATE (Sat 5 Dec 2026, 12:44 PST, by `date`): COMPLETE. DERIVATION DONE, Lean compiled (exit 0, no `sorry`, every theorem on `propext`, `Classical.choice`, `Quot.sound` only). msg_1406 folded in (section 8). Report written; checks run (section 12). No independent check yet. Lean: `LEAN\patterns_codex2\edge_clock\EdgeClock.lean` (sha256 cf28417f4256dc1eba39026dbfbfbb66a5c35ddcf832b4c21b942f881f1d6dda), copied beside this file with its output `EdgeClock_output.txt`. **Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `EDGE_CLOCK.md.before_align12` beside this file. Nothing derived; no build. **Changed Sun 6 Dec 2026, 03:49 PST (by `date`)** by SERIES-ALIGN-14 (`reviews\SERIES-ALIGN-14.md`): C14-9 (the citation "Document 10, 3.3 (vi)" corrected to Document 6's 3.3 (vi), as SERIES-ALIGN-13 corrected it in the cosmology SPECs: at P10 of the premise table and at the same citation in section 2's "A free family", a note beside each; nothing else changed). The state before this pass is `EDGE_CLOCK.md.before_align14` beside this file. Nothing derived; no build.

PROJECT MANAGER'S NOTE (5 Dec 2026, about 15:54 PST, date read 15:54): checked by `TR\docs\cosmo-closure\reviews\CHECK-EDGE-CLOCK.md`, whose corrections are owed (edit round held, msg_1389). **The reading of msg_182 in section 5 is settled by the author's msg_1408**: "I think this is an unnecesary question to answer. I think the math has already answered it." He asks that the general answer be applied. The general answer on file: the f dot dr requirement (msg_1248) and the definition of the net force's work in `Circumstances.lean` (P = dE read by the observers on platforms). Two observers are different frames of reference exactly when the integral of f · dr between them, the work that changes the motion included (I), is not zero. Applied here: members of one free family at places of different clock rate are different frames (I = 2W, with γf = e, shown for still arrangements, P10), and their edges differ with one own floor among the members (D8, HINT; CHECK-EDGE-CLOCK answer 3 (a)); members at places of equal clock rate share one. (Premises added 19:44 PST after the G6 answer key found the sentence without them.) This is section 5's own result ("The edge does not depend on that reading: it follows I"); the question R1/R2 sent to the author was not needed.

# EDGE-CLOCK: on whose clock is the depth of the observable edge read? What the mathematics gives

Deriver: a Claude agent, on `TR\specs\EDGE-CLOCK_MESSAGE.md` and the coordinator's addition on msg_1406. Read first, in full: `GR\specs\COMMON_RULES.md`, `RL\PROOF_GATE.md`, `RL\PREMISE_RULE.md`, `RL\GR_PROMPT.md`. Then: `GR\doc6\derive\BOUNDARY_DERIVATION.md` (whole, with the author's answers of 16:21 to 16:29); `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md`; `TR\docs\cosmo-closure\reviews\CHECK-COSMO-CLOSURE.md`; `TR\docs\past-zero\codex_draft\CODEX_REPLY_02.md` (results A to E, the family's line element, `native_clock`); `TR\docs\past-zero\reviews\CHECK-PAST-ZERO-2.md` (whole); `GR\doc10\derive\BEYOND_GENERAL.md` (sections 0 to 4, 8); Lean `Proofs\General\Circumstances.lean` (`obsClock`, `fdrBetween`, `fdrRequired`, `fixed_amount_conserved_iff_fdr_zero`), `Proofs\General\Merge.lean` (header, (M1) to (M3)). Nothing here is set beside Einstein's equations. Paper 1 is not used. No Downloads folder was opened or listed. No git command was run.

The project manager's reading (msg_1404 answers it) is UNTRACED and was tested as hard against as for. Where the mathematics differs, it is said plainly.

---

## 0. The answer, question by question

1. **Which clock reads T_H.** D9's edge condition, E_cap·s ≤ ε, holds no time and no clock: it is a condition on energies (`beyond_iff`). The clock enters only through ε = ħ/T_H (msg_317, W-0051: HINT). With D8 (ε one number in every observer's own units) and ħ one number in every frame (msg_139, HINT), the mathematics fixes it: T_H is one number on **every observer's own clock** (`clock_map` (D8), (K) with ρ = 1). That T_H is also **the depth of each observer's own edge** (P-ID) is a further premise, UNTRACED, which the mathematics does not give. The depth on P's own clock along the light's path is **T_PB = φ_P·τ_A**: P's clock rate in A's units times the light time in A's units (PROVED, `depth_on_own_clock` (D)), for every path, every rods and every clock rate along the path, taken at any moment at each place (msg_1406). In the candidate's product E_cap·s·T_PB, **P's clock rate cancels** (PROVED, (P)).
2. **Observers joined by a zero integral of f · dr.** The same edge (Document 6 (I1), given D8; `clock_map` (I)). The depth on their own clocks is the same **exactly when the light times from that edge to each of their places agree** (PROVED, `own_depth_reading` (O4)); the zero integral between the observers does not fix it, the arrangement does.
3. **Members of one free family.** They share the family's time T: each member's own clock reads T. They do **not** share an edge, except members at places of equal clock rate. Between members i and j: the energy required is zero (J = 0), but their own clock rates in A's units are f/γ = f²/e, and the integral of f · dr between them, the work that changes the motion included, is **I = 2W**, twice the integral between their places (PROVED, `free_family_edges`). With one floor ε among the members (which is what reading T_H on T gives them), two members have one edge exactly when the clock rates at their places agree (PROVED, (Tm)). **This corrects the project manager's reading:** sharing a clock (one rate on T) gives the members one own floor, and with one own floor the edge follows each member's clock rate in A's units, which differs.
4. **One ε for every observer.** With T_H read as each observer's own depth, one ε for every observer holds exactly when **φ_i·τ_i is one number**: P's clock rate times the light time from P's edge (PROVED, (O4)). For observers joined by a net force it is not an identity: it holds exactly when τ_j/τ_i = φ_i/φ_j. For every sequence of observers whose clock rates stay at or above a positive value and whose light times from their edges have no bound, no one T_H serves them and their floors tend to zero (PROVED, (O5)). In the class of Document 6 (A's units, f → 1 at infinite distance) this is every arrangement with an edge, for observers receding toward infinite distance (premises in section 6). All three branches are reported there; none is chosen.
5. **The merge.** For observers i and j with different clock rates in A's units, **one edge and one own floor exclude each other, whichever clock reads T_H** (PROVED, `clock_map` (X)). So every reading that gives every observer one edge does so by giving up D8. Readings that give the merge (section 7): T_H one number on A's clock, or on any clock that runs at one rate against A's clock at every observer; **T_H on the family's time T, for the observers on platforms** (dT = e·dt_A at every fixed place: the platforms merge, not the members); T_H as each observer's own depth, for observers with equal light times (at the same place: a platform observer and an observer moving across it, joined by a net force); in the limit of (O5), the edge of the zero kind. The observation that decides: the smallest own energy each observer registers, compared between observers at different clock rates.

**Where the project manager's reading stands.** Bullet 1 ("the edge's depth is read on each observer's own clock"): the own clock is what D8 with msg_139 and msg_317 gives for T_H; that T_H is the edge's depth is P-ID, not given, and with D8 it fails for observers receding toward infinite distance (4). Bullet 2 ("members of one free family share a clock, and so share an edge"): **not what the mathematics gives** (3). Bullet 3 ("observers on platforms each get their own edge"): holds with D8 ((I2) of Document 6), and also holds under the own-depth reading for platforms at different places; it **fails** if T_H is read on the family's time, which merges the platforms (5).

---

## 1. The author's words (read in CW, quoted exactly; HINT)

The author (5 December 2026, msg_1404): "yes, but make sure this is what the math is telling us."

The author (3 December 2026, msg_1119): "The general rule is that if a net force is required to move from one frame of reference to another, then they have different event horizons."

The author (19 November 2026, msg_182): "Two frames of reference are different if you need to apply a net force (accelerate or overcome gravity) to get from one to the other."

The author (25 November 2026, msg_611), answering the session's three questions, the third being at once in whose time ("the time that the frames with no force share, which is A's time carried inward"): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*

The author (5 December 2026, msg_1397): "1. Yes, because it seems like this is what I previously said."

The author (17 October 2026, W-0051): "I'm happy to accept that the observable universe (radius cT_H) corresponds to the smallest possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest."

The author (3 December 2026, msg_1243), asked which surface is where the mathematics breaks down: "The causal boudary of the frame of reference we're doing the calculations in."

The author (5 December 2026, msg_1406): "Remember to take the distance over curved space, and not flat space. Also, remember to update the curvature as we travel back in time." And: "I think the last point iss key. It's why the causal boundary is dependent on the curvature in the frame of reference of the viewer. This will be the ruler that measures the distance. So, different observers will have a different ruler and that will change the distance to the causual boundary." And: "I think we need to deal with the edge in the same way we did for general relativity. Intermediate frames of reference." And: "We were ok with a result that was undefined at the causual boundary." And: "Our goal is for the causal boundary to be invariant, and there are two ways to get there."

In our own sentences: "the edge" is D9's edge of what an observer registers (Document 6, Part D); "causal boundary" is named with its observer; observers are on a platform or in any motion.

---

## 2. Notation and the class

- φ_P: P's own clock rate in A's units at the moment it receives: f(x_P) on a platform; f(x_P)/γ_P in any motion (M-4, `moving_observer_reads`; `obsClock`).
- The share of a quantum at P: **s = σ·c_P/φ_P** (6.6, (I4) (ii)). c_P = 1 − u_P·n_P/C, P's direction factor (1 on a platform and across P's motion). σ: the quantum's entry in A's units at arrival per unit of its own energy at sending. In an arrangement every part of which is still, σ = f(x_O)/D_O (D2), and σ = f(x) for a sender on a platform; while the arrangement changes, σ carries the exchange of BRIDGE D7 (STUB-AT-ONCE-5).
- D9: on or beyond P's edge ⟺ E_cap·s ≤ ε_P, with ε_P the floor in P's own units.
- **TA_P: the value of T_H in A's units for P.** P's own reading of T_H is φ_P·TA_P (A3.2 for durations), and ε_P = ħ/(φ_P·TA_P). Every reading of the clock is a choice of the map P ↦ TA_P.
- ρ_P: the rate of P's own clock on a clock K. T_H read as one number TK on K: TA_P = ρ_P·TK/φ_P.
- τ_P: the light time in A's units from P's edge to P's place, τ = ∫dℓ/(C·F) along the light's path, with dℓ the rods' length element and F the clock rate where the light passes.
- I(i, j) = ln φ_j − ln φ_i: the integral of f · dr between observers, the work that changes the motion included (`fdrBetween`). J(i, j) = ln(γ_j f_j) − ln(γ_i f_i): that of the energy required (`fdrRequired`). W = ln f_j − ln f_i: between the places.
- A free family: members with own time T, line element −C²dT² + σ(dx − V dT, dx − V dT); each member's own clock reads T (`native_clock`, claim D, checked AGREE); one energy factor γ·f = e for every member (BRIDGE C2; Document 6, 3.3 (vi)) *[SERIES-ALIGN-14 (queue C14-9; as SERIES-ALIGN-13 corrected the same citation in the cosmology SPECs, queue C13-6, from SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, 3.3 (vi)". The energy factors e = γ·f of any observers are Document 6's 3.3 (vi) (F6.18); that e = γ·f is the same at every point of every free path, for an arrangement every part of which is still, is Document 6's 3.3 (iv) (F6.8).]*; at a fixed place dT = e·dt_A (CHECK-PAST-ZERO-2, point 3; BEYOND T4.1).

**The class.** An arbitrary distribution of energy; every index set of observers (any number, at any places, on platforms or in any motion); every positive clock rate, light time, T_H, ħ, E_cap; every sender factor and direction factor; every path, every rods and every clock rate along it, at any moments. No body, centre, number of bodies, chosen clock, power or region enters any hypothesis. There is no difference between inside and outside L.

---

## 3. Question 1: the depth, in each observer's own clock

**The edge holds no clock.** `beyond_iff`: E_cap·(σc/φ) ≤ ħ/(φ·TA) ⟺ E_cap·σ·c·TA ≤ ħ. The observer enters only through TA, the value of T_H in A's units (`clock_map` (E)). D9 itself, with ε a number, contains no time. [mathematics]

**What fixes the clock.** `clock_map` (D8): one own floor for observers i and j ⟺ φ_i·TA_i = φ_j·TA_j; (K): for T_H read as one number on a clock K, one own floor ⟺ ρ_i = ρ_j. So D8 ("ε is the same number in every observer's own units", HINT through D8, with D3 DEFINITION), with ħ one number in every frame (msg_139, HINT) and ε = ħ/T_H (msg_317, W-0051, HINT), gives: **T_H is one number on every observer's own clock**, a duration of a given make (D10's wording). This is mathematics on those three premises. It does not say that this duration is the depth of anything. The premise that would fix the clock otherwise: any reading with ρ_i ≠ ρ_j, which drops D8.

**The depth on P's own clock (the brief's T_PB).** `depth_on_own_clock` (D): ∫(φ/F)(dℓ/C) = φ·∫dℓ/(C·F). The light's durations, each read by the observer on a platform where the light passes and converted into P's units (A3.2, D1), add to **T_PB = φ_P·τ_A**. Here F is the clock rate at the place the light passes, at the moment it passes: the statement holds for every assignment of moments (msg_1406; section 8). [mathematics, on A3.2 at each moment (DEFINITION; the moment: STUB-AT-ONCE-1), and the brief's definition of the depth: durations converted with P's clock rate at arrival]

**The candidate's product.** (P): s·T_PB = (σc/φ)·(φτ_A) = σ·c·τ_A. **P's clock rate cancels.** So under P-ID with the own-clock depth, P's edge is {σ·c·τ_A ≤ ħ/E_cap}: it depends on P through its place (the light paths to it) and its direction factor, not through the integral of f · dr between P and other observers (`own_depth_reading` (O1), (O2)).

**Depth against distance (msg_1406, "the distance over curved space").** (L): C·T_PB − ℓ = ∫(φ/F − 1)·dℓ, with ℓ the rods' length of the path. Where the path lies at or below P's clock rate (0 < F ≤ φ) the rods' length is at most C times the depth. So W-0051's "radius cT_H", read once as a distance on the rods and once as a depth on P's clock, gives two numbers that agree only where ∫(φ/F − 1)dℓ = 0, that is, only along a path whose clock rate is P's wherever the rods have length. Along a light path from P's edge (which, with D8, lies at W = κ below P) they differ. [PROVED]

**Through intermediate observers (Document 10, T6.1).** (R): over every chain of links, Σ(φ/f_k)·Δτ_k = φ·ΣΔτ_k/f_k, with Δτ_k the link's own crossing time on its own clock at its own moment; and the link ratios telescope, ∏f_k/f_{k+1} = f_0/f_n, for every assignment of moments (the transitive argument, made explicit by induction; the index only labels the chain). So the depth carried link by link is the same φ·τ_A, and the cancellation of (P) holds for it. [PROVED]

**A light time at least the rods' length over C·M.** (B): where 0 < F ≤ M along the path, τ_A ≥ ℓ/(C·M). [PROVED; used in section 6]

---

## 4. Question 2: observers joined by a zero integral of f · dr

- **The edge.** Document 6, (I1): observers joined by a path of zero ∫f·dr have the same boundary (DERIVED there, given D8). Here it is `clock_map` (I) for observers on platforms or in any motion: with one own floor, one edge ⟺ φ_i = φ_j (for observers in motion, φ = f/γ: the integral of f · dr between them with the work that changes the motion included, `fdrBetween`, is zero).
- **The depth.** On their own clocks the depths are φ·τ_i and φ·τ_j. They are equal **exactly when τ_i = τ_j**: the light times in A's units from the common edge to their places (`own_depth_reading` (O4), second conjunct). The zero integral between the observers does not fix this; the arrangement (the rods and the clock rates between the edge and each place) does.
- **So: the same edge; the same depth only where the light times agree.** Under P-ID with the own clock, τ_i = τ_j is a requirement on the arrangement, not a result; where it fails, P-ID gives them different floors and then (by `clock_map` (I)) different edges, so Document 6's (I1), which rests on D8, is not kept.

---

## 5. Question 3: members of one free family

`free_family_edges`, for every index set of members with γ_i·f_i = e:

- **(J) the energy required between two members is zero:** ln(γ_j f_j) − ln(γ_i f_i) = 0.
- **(φ) a member's own clock rate in A's units is f/γ = f²/e** (Document 10, T2.3 reads the amount as e·𝓜/f², the same statement).
- **(I) the integral of f · dr between two members, the work that changes the motion included, is 2W:** ln(f_j/γ_j) − ln(f_i/γ_i) = 2(ln f_j − ln f_i).
- **(M) the motion's term is minus the places' term:** ln γ_j − ln γ_i = −(ln f_j − ln f_i). This is 6.6's "ln γ across the motion": the change of motion and the change of place each carry W in size; they cancel in J and add in I.
- **(I0) I = 0 ⟺ f_i = f_j ⟺ γ_i = γ_j.** By `fixed_amount_conserved_iff_fdr_zero` (vii), I = 0 and J = 0 together exactly when the clock rates and the speeds agree; this is its instance for one family.
- **(v) the members' motion relative to the platforms:** γ²(1 − β²) = 1 gives β² = 1 − f²/e². Each member's speed is fixed by the clock rate at its place.
- **(sh) their relative motion, as the quanta between them carry it.** The share from member i (leaving with direction factor c_s) to member j (arriving with c_r) is (f_i/f_j)²·(c_r/c_s). The round trip i → j → i is (c_r·c_r′)/(c_s·c_s′): the clock rates cancel and only the direction factors remain. For observers on platforms (every c = 1) it is one; between members it differs from one wherever their motions along the line of the quanta do not cancel.
- **(Tm) T_H read as one number TK on the family's time** (ρ = 1 on every member, since each member's own clock reads T): every member holds the floor ħ/TK (D8 among the members), and **two members have one edge exactly when the clock rates at their places agree.**
- **(Tp) T_H read on the family's time by observers on platforms** (ρ = f/e, since dT = e·dt_A at a fixed place, and φ = f): **all observers on platforms have one edge**, and they hold one own floor exactly when their clock rates agree.

**Are two members at different places joined without a net force, in the sense of msg_182?** The mathematics gives three statements, and they do not depend on how the hint is read. (a) No net energy is needed: J = 0. (b) Going from member i's place and motion to member j's needs a change of motion (ln γ_j − ln γ_i ≠ 0, "accelerate") and a change of place across ∫f·dr = W ≠ 0 ("overcome gravity") wherever the clock rates at their places differ; their energies cancel. (c) In 6.6's accounting of the edge, the integral between them is I = 2W ≠ 0. Where member j's place and velocity lie on member i's own free path (one flow line of a still arrangement), a body riding with i reaches them later with no push: the fall itself makes the change of motion. Whether msg_182's "need to apply a net force" includes that change is a reading of a hint. The edge does not depend on that reading: it follows I.

**Do they share an edge?** No, except members at places of equal clock rate (I = 0). This holds whichever clock reads T_H: with one own floor among members (T_H on T, or on own clocks), (Tm) separates them by I = 2W; with one edge among members, `clock_map` (X) makes their floors differ. Premises: D9 and the share's form (6.6 (I4) (ii), the boost an IMPORT reduced), M-4, γf = e (still arrangements), `native_clock`.

**The correction to the project manager's reading, plainly.** "Members of one free family share a clock, and so share an edge" mixes two rates. Sharing a clock is ρ: one rate on T. The edge follows φ: the clock rate in A's units, f²/e for a member. One ρ gives one own floor; with one own floor, one edge needs one φ. Members at places of different clock rate have one ρ and different φ. Document 10's T6.2 (Γ = e_{k−1}/e_k between observers in free motion, so Γ = 1 between members) is the ratio of energy factors, J. It is not the share of a quantum between them, which (sh) gives as (f_i/f_j)²·(c_r/c_s).

---

## 6. Question 4: one ε for every observer

**The condition.** With T_H read as each observer's own depth of its own edge (P-ID, own clock), TA_i = τ_i, and one ε for every observer ⟺ **φ_i·τ_i is one number** (`own_depth_reading` (O4); `clock_map` (D8)). Equivalently, τ_j/τ_i = φ_i/φ_j for every two.

**For observers joined by a net force** (φ_i ≠ φ_j) it is not an identity. It holds exactly when the light time from the deeper observer's edge exceeds the other's by the ratio of their clock rates. Where it fails, P-ID gives them different floors.

**A general class where it fails** ((O5), with (B)). For every sequence of observers whose clock rates stay at or above some m > 0 and whose light times from their edges have no bound, for every T_H some observer's own depth exceeds it, and the floors ħ/(φ·τ) tend to zero. The premises that put every arrangement of Document 6's class with an edge into it, for observers on platforms receding toward infinite distance, each labelled:
- f → 1 at infinite distance (DEFINITION of A's units), so φ_P ≥ m eventually;
- with D8, P's edge is the set f ≤ (ε/E_cap)·f_P (Document 6, D9, DERIVED given D8), which lies in the set f ≤ (ε/E_cap)·sup f_P, bounded where f → 1 at infinite distance and (ε/E_cap)·sup f_P < 1 (mathematics);
- the rods' length of every path from that bounded set to P has no bound as P goes to infinite distance (the class of rods: rods bounded below; HYPOTHESIS, not derived here);
- F ≤ M along the paths (HYPOTHESIS); then (B) gives τ_P ≥ ℓ/(C·M), without bound.
With them, D8 and P-ID with the own clock cannot both hold for every observer of such an arrangement.

**The three branches, each with its premises; none is chosen.**
- **(a) ε is not ħ/T_H for every observer.** Keeps D8 and P-ID; drops msg_317's anchor (HINT) as one statement for every observer. Then D9 keeps (I1) and (I2) of Document 6 and the edge's depth carries no constraint.
- **(b) T_H is not each observer's own depth.** Keeps D8 and ε = ħ/T_H; drops P-ID (UNTRACED). Then T_H is one own duration of a given make (D10), and every observer's edge lies at W = κ below it, one-for-one.
- **(c) The condition must hold and so constrains the arrangement.** Keeps D8, ε = ħ/T_H and P-ID. Then φ_i·τ_i is one number for every observer, a requirement on the clock rates and the rods along every light path from every observer's edge. In Document 6's class (f → 1 at infinite distance) with an edge, it fails for observers receding toward infinite distance on the premises above; it could hold only for a set of observers whose own depths stay bounded, or outside that class.
- **And without D8** (P-ID alone): each observer's edge is the self-consistent set E_cap·σ·c·τ_A ≤ ħ (O2), with floors ħ/(φ·τ) that differ between observers; for observers receding toward infinite distance the floors tend to zero, κ = ln(E_cap/ε) grows without bound, and the edge goes to the zero kind (Document 6, D6, D12).

---

## 7. Question 5: the merge

**What every merge costs.** `clock_map` (X): for observers i and j with different clock rates in A's units, one edge and one own floor exclude each other. (S): one edge ⟺ one TA. So a reading gives every observer one edge exactly when it makes T_H one number in A's units, and then every observer whose clock rate differs holds a different own floor. **Every merge reading carries the premise that ε is not one number in every observer's own units (it drops D8).** That is the step of general relativity in focus (item 8 of the physics instructions): one boundary for every observer. The burden is on that premise.

The readings, each with the premise that carries it:

| Reading | Who gets one edge | Premise that carries the merge | Label |
|---|---|---|---|
| M1. T_H one number on A's clock, or on any clock K that runs at one rate against A's clock at every observer (ρ_i/φ_i one number; `clock_map` (K)) | every observer | the value of T_H in A's units is one number for every observer | UNTRACED |
| M2. T_H one number on the free family's time T, read by observers on platforms ((Tp): dT = e·dt_A at every fixed place) | every observer on a platform; not the members | P-T(ii), the shared time as the reading time, taken for observers on platforms (msg_611, msg_1397 answer for free observers: HINT; for observers on platforms: UNTRACED) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]* | UNTRACED for platforms |
| M3. T_H as each observer's own depth (P-ID, own clock), (O3) | all observers with equal light times τ; in particular an observer on a platform and an observer moving across it at its place, for arrivals across the motion (a net force is needed between them: ln γ) | P-ID | UNTRACED |
| M4. The limit of P-ID for observers receding toward infinite distance ((O5) with D6, D12) | their edges go to the zero kind, one set for all of them | P-ID with the premises of section 6 | UNTRACED |
| M5. For the own-length surface R6.6b (not D9's edge): the observer's unit laid over the whole stretch | every observer | `Merge.lean` (M1), (M2), on file | on file |

**The observation that could decide.** The smallest own energy an observer registers (its floor ε in its own units), or the largest redshift factor E_cap/ε at which it registers anything, compared between observers at different clock rates, or between an observer on a platform and an observer moving across it at the same place. With D8: one number for all of them, and their edges lie the same integral κ below each. Under any merge reading: in proportion to their clock rates in A's units (f_P/f_Q between platforms; γ between the platform and the observer moving across it).

---

## 8. The author's msg_1406: the depth along the light's path, moment by moment, on the viewer's ruler

**1. The depth with the arrangement updated moment by moment.** `depth_on_own_clock` holds F, the clock rate where the light passes, at the moment it passes; ℓ′, the rods' length rate, at that moment; and the relay at any moments for each link. So T_PB = φ_P·τ_A^(moment by moment), with τ_A = ∫dℓ_{T(s)}/(C·F(T(s), x(s))) along the light's path on the shared time's slices. The cancellation (P) and every theorem of sections 3 to 7 hold for every value of σ and τ, so for the moment-by-moment values too. **The answers to questions 2 to 5 do not change.** What changes is the value of σ and of τ_A.

**What the moment-by-moment version needs that the one-moment version (6.6's W_T) does not, each a GAP with its exact statement:**
- **GAP-1, the clock rate in time.** The clock rate of the observer on a platform at every place of the path, at the moment of the shared time at which the light passes it, for an arrangement that changes: f(T, x) set by the arrangement at T (STUB-AT-ONCE-2), and with it ∂_T ln f along the path. The clock step is derived for still arrangements (`clockStep_from_conservation`); for an arrangement that changes, BRIDGE D7 is STUB-AT-ONCE. Across moments, the ratio f(T_emit, x)/f(T_recv, x_P) is not the integral of f · dr along a path at one moment (result 6.1 is at one moment).
- **GAP-2, the rods in time.** The rods' length element along the path at the moment the light passes each place, for an arrangement that changes. At one moment of an arbitrary still arrangement the named open statement is NU-1 (the area radius on the rods of an arrangement that is not round; BRIDGE_PROOF section 9 item 1); BRIDGE gives the change of the rods along a relative motion from f · dr (msg_1228), and nothing on file gives the rods of an arrangement that changes.
- **GAP-3, the light's path in time.** The path of light through an arrangement that changes. PATHS gives the law of the paths for still arrangements; for the family's own members claim D gives straightest paths with σ and V changing in T, and for light it stays a hypothesis (HP; CHECK-PAST-ZERO-2, claim D).
- **GAP-4, the share in time.** σ for a quantum that crosses an arrangement that changes: its entry in A's units changes along its path by its exchange with the entries that change (BRIDGE D7; STUB-AT-ONCE-5). The form s = σ·c/φ at the receiver stands (A3.2 at arrival with the boost at the receiver); its value does not.
- **GAP-5, the slices.** The shared time's slices T(s) along the light's path for an arrangement that changes. In the class with one time function t_s = T + w(x) the clock condition is ∂_T F = 0 (CHECK-PAST-ZERO-2, s2); a family with one energy factor e at every member needs a time translation that leaves the description unchanged (CHECK-PAST-ZERO-2, audit T3.2). Where the arrangement changes, γf = e need not hold for every member at one moment, so the formula φ = f²/e of section 5 needs the still class; the separation of section 5 does not: members' clock rates φ = f/γ (M-4) still differ wherever their places' clock rates and speeds differ, and one ρ (claim D, σ and V changing in T included) still gives one own floor.
- **The depth's own convention.** T_PB converts every duration with P's clock rate at arrival (the brief's definition). P's own time elapsed between the moment of sending and the moment of arrival, ∫φ_P dt_A, differs from it where P's clock rate changes while the light travels. Which of the two is "the depth" is not fixed by anything on file.

**2. The viewer's ruler.** D9's condition holds no length: no ruler changes where the edge is (`beyond_iff`). The ruler changes the number for the distance to it. On file: a length read at another place enters an observer's units with no factor across its motion (D1, BRIDGE B6), and with the bridge's factor along a relative motion; laying the observer's own unit over the whole stretch puts 1/f_P on every length, and for the own-length surface R6.6b that is exactly the step that gives the merge (`Merge.lean` (M1), (M2); R6.6b's last case). P's own length Λ_P = 2G·𝓜_inside/(C²f_P) = Λ_x·e^(−W) (CB-L1) is P's length for the amount inside, set against the area radius in R6.6b; it is not a unit for D9's edge. The depth on P's clock and the distance on the rods differ by ∫(φ/F − 1)dℓ ((L), section 3). So "different observers will have a different ruler and that will change the distance to the causual boundary": for D9's edge, the distance number changes with the ruler, and the edge does not; for R6.6b, the ruler decides between separation (the rods' area radius, no factor) and the merge (the viewer's unit laid over it).

**3. Intermediate observers.** Used: (R) of section 3 (Document 10, T6.1, with moments per link). Every chain gives the same depth φ_P·τ_A.

**4. The caution on "the curvature was 0 at the edge".** Not used. D9's edge lies where f = (ε/E_cap)·f_P > 0: a place where an observer can be on a platform, with a positive clock rate. Nothing here derives a zero curvature there. Where a clock rate reaches zero is the zero kind (Document 6, D6), which is not D9's edge while E_cap is finite. msg_1406's "invariant": D9's condition is one condition for every observer, place and moment (W ≥ κ with one κ, Document 6, D4); the surfaces are not one, and by `clock_map` (X) they are one only where the floors are not.

---

## 9. Premise table and law list

| # | Premise | Label | Where it acts |
|---|---|---|---|
| P1 | D9: on or beyond the edge ⟺ E_cap·s ≤ ε | DERIVED in Document 6 given D8 | every theorem |
| P2 | D8: registration at the floor ε; ε one number in every observer's own units | HINT (msg_151, msg_139, msg_175 item 8) with D3 (DEFINITION); held by Granularity and the Collapse (msg_1241) | Q1, the branches of Q4, the merge |
| P3 | ε = ħ/T_H | HINT (msg_317, W-0051) | `epsOwn` |
| P4 | ħ one number in every frame | HINT (msg_139) | Q1 |
| P5 | P-ID: T_H is the depth of the observer's own edge | UNTRACED (the project manager's) | `own_depth_reading`, Q4, M3, M4 |
| P6 | the share's form σ·c/φ: A3.2 at arrival with the boost at the receiver | DERIVED in 6.6 (I4) (ii), the boost an IMPORT reduced (SR-L18, SR-L19) | every theorem |
| P7 | φ = f/γ for an observer in motion | M-4, `moving_observer_reads` (special relativity at a place, IMPORT reduced) | Q3, Q5 |
| P8 | A3.2 for durations, at each moment | DEFINITION; the moment STUB-AT-ONCE-1 | `epsOwn`, (D), (R) |
| P9 | the depth on P's clock converts each duration with P's clock rate at arrival (T_PB) | DEFINITION (the brief's) | (D), Q1 |
| P10 | γf = e for every member of one free family | DERIVED for still arrangements (BRIDGE C2; Document 6, 3.3 (vi)) *[SERIES-ALIGN-14 (queue C14-9; as SERIES-ALIGN-13 corrected the same citation in the cosmology SPECs, queue C13-6, from SPEC gr-doc10-causal-boundary, "For the controlling session", item 3: the folder `GR\doc10` is Document 11): this was "Document 10, 3.3 (vi)". The energy factors e = γ·f of any observers are Document 6's 3.3 (vi) (F6.18); that e = γ·f is the same at every point of every free path, for an arrangement every part of which is still, is Document 6's 3.3 (iv) (F6.8).]* | Q3 |
| P11 | each member's own clock reads T (ρ = 1) | DERIVED (`native_clock`, claim D; CHECK-PAST-ZERO-2 AGREE) | (Tm) |
| P12 | dT = e·dt_A at a fixed place | DERIVED (BEYOND T4.1; CHECK-PAST-ZERO-2 point 3) | (Tp) |
| P13 | T_H read on the shared time | HINT for free observers (msg_611, msg_1397) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note beside msg_611's quotation in section 1).]*; UNTRACED for observers on platforms | (Tm), (Tp), M2 |
| P14 | f → 1 at infinite distance | DEFINITION of A's units | section 6 |
| P15 | rods bounded below; F ≤ M along the paths | HYPOTHESIS (named; not derived) | section 6 |
| P16 | the relay: link ratios multiply | DERIVED (Document 10, T6.1) | (R) |
| P17 | integrals, logarithms, limits | mathematics | throughout |

**Law list.** (1) D8, the registration statement: HINT, on the author's law list already; every result about one own floor rests on it, and the merge readings drop it. (2) Special relativity at a place (the boost; γ): IMPORT, reduced, in P6 and P7. (3) P-ID: UNTRACED, a law about which time the floor's anchor is; nothing is adopted here; it goes to the author's law list as the project manager's premise, with sections 6 and 7 as what it gives. (4) The shared time for observers on platforms (P13): UNTRACED. No law is offered to be imposed; where the mathematics stops, section 8 names what is not yet understood.

**Unreviewed laws and imports each result rests on.** `clock_map`, `beyond_iff`, `sameEdge_iff`, `epsOwn_eq_iff`: none (mathematics on the definitions; its reading as edges rests on D8 and D9). `depth_on_own_clock`: P8, P9. `free_family_edges`: P6, P7 (IMPORT reduced), P10, P11, P12. `own_depth_reading`: P5 (UNTRACED). Section 6's class: P14, P15.

---

## 10. Results that read against words of the author's, each with its premises first

1. **"Members of one free family share a clock, and so share an edge"** (the project manager's reading, to which msg_1404 said "yes, but make sure this is what the math is telling us."). Premises of the result against it: P1, P6, P7 (IMPORT reduced), P10, P11. The reading is UNTRACED and the author's own word made it conditional on the mathematics; this is the mathematics. Not an alarm against his words.
2. **The own-depth reading against msg_1119.** Under P5, an observer on a platform and an observer moving across it at its place have one edge for arrivals across the motion (M3), though a net force is needed between them. The author (msg_1119): "if a net force is required to move from one frame of reference to another, then they have different event horizons." Premises: P5 (UNTRACED), P6, P7. The result decides against P5, not against msg_1119.
3. **The shared time for observers on platforms against msg_1119 and (I2).** Under P13 for platforms, every observer on a platform has one edge (M2). Premises: P13 (UNTRACED for platforms), P12, P3. CHECK-COSMO-CLOSURE B2 (d) found the same; it decides against that reading, not against msg_1119.
4. **"Our goal is for the causal boundary to be invariant" (msg_1406).** D9's condition is the same for every observer; a common surface for every observer would be a merge, which by `clock_map` (X) drops D8 (P2). Premises: P1, P2, P3. Reported, not decided: his sentence does not say which of the two he means.

No result here reads against msg_182, msg_611, msg_1397, msg_1243, W-0051 (read as an anchor of ε), or msg_1406's request to measure over the rods and to update the arrangement back along the path (section 8 does both, with the GAPs named).

---

## 11. The Lean, and the gate

File: `LEAN\patterns_codex2\edge_clock\EdgeClock.lean`, Mathlib only; `lake env lean edge_clock/EdgeClock.lean`: exit 0, no warning, no `sorry`. `#print axioms` (output file `EdgeClock_output.txt`): every theorem on `propext`, `Classical.choice`, `Quot.sound` only.

| Theorem | Carries | Members of its class (`example`) |
|---|---|---|
| `beyond_iff`, `sameEdge_iff`, `epsOwn_eq_iff` | steps | used inside the four below |
| `clock_map` (E), (S), (D8), (X), (I), (K) | Q1, Q4, Q5 | a pair of observers with different clock rates and equal TA (satisfiability witness): one edge, different floors |
| `depth_on_own_clock` (D), (P), (R), (L), (B) | Q1, msg_1406 | a path with clock rate and rods' rate one |
| `free_family_edges` (J), (φ), (I), (M), (I0), (v), (sh), round trip, (Tm), (Tp) | Q3, M2 | two members with e = 1 at places of different clock rate: I = 2W ≠ 0 |
| `own_depth_reading` (O1) to (O5) | Q1, Q2, Q4, M3, M4 | observers with clock rate one and light times n + 1: no one T_H |

The examples are satisfiability witnesses with chosen numbers; they carry no physics.

**Gate.** G1: each theorem names its question above. G2: searched `Proofs\General\CausalBoundary.lean` (CB-L3 holds one ε; nothing with ε = ħ/T_H or a clock map), `Merge.lean` (the own-length surface R6.6b, not D9), `Circumstances.lean` ((vii) gives I = 0 ∧ J = 0 ⟺ same clock rate and speed; (I0) is its instance, restated because the brief asks for Mathlib only), `Motion.lean`, Document 10 (T6.1, T6.2 called, not proved again; (R) restates T6.1's telescoping with moments per link). G3: GENERAL (section 2's class; no number in any hypothesis; the factor 2 in I = 2W and the exponent 2 in f²/e are produced by the mathematics). G4: no hypothesis or conclusion names L or any region; there is no difference between inside and outside L. G5: answers no objection. G6: shows more than PART_B 3.1 and CHECK-COSMO-CLOSURE B2 (the exclusion for every reading, the family, the own-depth reading, the limit). G7: without them Q1 to Q5 are unproved. G8: new general proofs N = 4 (`clock_map`, `depth_on_own_clock`, `free_family_edges`, `own_depth_reading`; three steps inside them), specific S = 0, worked examples W = 0, toy calculations T = 0, thought experiments 0. G9: this report is their physics proof (not load bearing). G10: a reviewer's brief should carry G1 to G9 and ask GENERAL or SPECIFIC of each conjunct.

---

## 12. Checks run

- Lean as above (12:41 PST).
- `check_words.py` on this file (run from `GR\project\tools\`, 12:45 PST, after three rewordings): 0 in our own sentences, 0 in Lean names, 5 in the author's quoted words (each inside his quotation marks in msg_1119, msg_611 and msg_1406, kept as he typed them).
- `check_numbers.py` on this file: APPROX 0, CHOICE 2, VALUE 2, each read: two are in the Lean table of section 11 and two in this line, which names them; all four describe the `example`s (a pair of observers; e = 1 for two members), which are satisfiability witnesses and carry no result. Twelve earlier CHOICE hits ("two observers", "one clock rate", "one place") were statements over every pair; they were reworded ("observers i and j", "equal clock rate", "the same place") with no change of content. The numerals the tool set apart were read: labels (sections, messages, dates, theorem conjuncts), and numbers the mathematics produces (the 2 of I = 2W, the exponent 2 of f²/e, the 1 of a direction factor on a platform).
- No independent check has been run on this report or the Lean.
