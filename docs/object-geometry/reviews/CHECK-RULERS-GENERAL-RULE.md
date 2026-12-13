**State: DONE (Mon Dec  7 16:33 PST 2026, by `date`; read from 15:57 PST).** The independent check (Iron Man protocol, one review round) of `docs\object-geometry\derive\DERIVE-RULERS-GENERAL-RULE.md` (DONE, UNCHECKED, 352 lines) and its script `derive\scripts\rgr1_general.py`. Written by Claude alone: no sub-agent, no Codex. Read first, whole: `PHYSICS_RULES.md` (instructions 7 to 14), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` with its additions A to E of 7 December, `WATERING_EXAMPLES.md`, `PHYSICS_KNOWN_FALSE.md`, `GR-Dec 3\project\WORDS.md`; the brief `plan\CHECK-RULERS-GENERAL-RULE_BRIEF.md`; then the four files of its section 1 whole (the derivation, its brief, `DERIVE-RULERS-FDR.md`, `reviews\CHECK-RULERS-FDR.md`) and the script with its output; then the sources the checked steps rest on: the author's messages msg_543, msg_593, msg_594, msg_627, msg_641, msg_657, msg_658, msg_704, msg_712, msg_725, msg_1192 (`wp10_gr\chris_words_2026-11-12`) and msg_1213, msg_1219, msg_1228/1229, msg_1243, msg_1244, msg_1245, msg_1408, msg_1542, msg_1559, msg_1560, msg_1564 (`GR-Dec 3\chris_words`); `doc6\derive\BRIDGE_PROOF.md` whole; `RULERS_FROM_CYCLES.md` whole; `RULERS_BY_POINT_AMOUNTS.md` sections 0 to 7B at the statements cited; `RULERS_DERIVATION.md` step 8; R4 (`DERIVE_R4.md`, sections 1 to 4 and 13); Document 6 3.3 (i) to (x) (`p05_s3.html`) and NU-1, NU-2 (`p09_s7.html`); the axioms page (SA-4, SA-5); the differences list (Part I); in Lean, read and not built: `General\FieldEquations.lean` (`betaRulers` :1178, `beta_family_unseen` :1369 with its docstring :1330 to :1368), `General\Scale.lean` (`joinedRods` :660, `joined_rods_from_bridge` :716 with its docstring, `joined_rods_scale_free` :991). Paper 1 is not used. Nothing is set beside Einstein's equations (msg_1190).

# `CHECK-RULERS-GENERAL-RULE` · the independent check of the general result on file and in whose units each step's point amount is matched

"The derivation" is `DERIVE-RULERS-GENERAL-RULE`; its sections are written §n. Scripts of this check, in `CHECK-RULERS-GENERAL-RULE_work\` (each output beside it; sympy, exact; no number picks a case; no numeric value is computed, so no digit is rounded): `crgr1_recompute.py` (the derivation's identities recomputed with code written afresh, and the new identities of this check: 36 of 37 lines True, the one False line being the derivation's Lean form LC-1 as written, expected to fail), `crgr2_check7.py` (check 7: what the force reading, the clock and the closed surfaces see of the rulers at a place, for every rulers h and every df in a general grid: 22 of 22 True), `crgr3_corrections_check.py` (each "Old:" text of section 10 found exactly once at its turn; the derivation with every correction applied, in a scratch copy, run through `check_words.py` and `check_hedges.py`). The scripts carry nothing; every statement below carries its own argument.

---

## 1. Verdicts

| Result | Verdict | In one line |
|---|---|---|
| RGR-1 (the general result on file) | **AGREE AFTER THE LISTED CORRECTIONS** (K-1, K-4, K-6, K-12, K-13, K-31) | Parts 1 to 4 are on file as stated (BRIDGE A, B, C7, E1 to E5; `moving_observer_reads`), part 5 is labelled rightly (HINT, msg_543; its consequence mathematics). Two places say more than the sources: "Result C is an instance" (its lengths need C2 or RULERS_FROM_CYCLES Step 5's HINT, not part 2), and the extension of part 2 to lengths read between two observers in free motion (their mutual readings take their relative energy factor, not the ratio of their energy factors). |
| RGR-2 ("the units drop out") | **AGREE AFTER THE LISTED CORRECTIONS, NARROWING AND STRENGTHENING** (K-2, K-3, K-7, K-23, K-27) | The identities hold (recomputed). They carry the clock, the amounts and the relation of the platform's rods to every passing observer: the bridge, for every rods h. They fix no length between places, so "option (a) and option (b) give the same reading at every place" and "the same rulers at every place" are stronger than the mathematics. For the lengths the question has a stronger answer than the derivation gives: on the grid reading P7, one frame of the calculation for every step (option (a)) fails R4 on the round class for every frame (crgr1 (B9) to (B12); for A, RGR-5), so the step's reference is set at each place by the arrangement (option (b)). |
| RGR-3 (FDR-5 (i) against msg_543) | **DISAGREE** with its diagnosis (i) and (ii); its (iii) and its last paragraph stand (K-4, K-8 to K-12, K-27) | FDR-5 (i) did not leave a ruler unconverted: the rulers are the platform's own and take no factor (RULERS_DERIVATION step 8; BRIDGE B6); its "units N" name the family laid as the grid, and its Γ = N/f is Γ(R, x) with both clocks converted (crgr1 (B3) to (B5)). Its citation of B6 is applied to "areas and own distances", platform readings: inside B6's class. msg_543 bears on FDR-5 (i) through the choice of family, not through a ruler left unconverted. |
| RGR-4 (the leftover function; N = f/f_𝒞) | **AGREE AFTER THE LISTED CORRECTIONS** (K-5, K-14, K-15, K-30, K-34) | (i) holds on P7 only; without P7 the distance s of the step's point amount changes no reading. (ii) needs the split restricted: the whole content with no rest meets its hypothesis at every place outside all content and gives N = 1 (item 1), which in every empty gap inside a round shell of positive amount differs from R4's N = f/Y by b/a (crgr1 (C7) to (C9)). With 𝒞 the smallest such part, the round instance holds as written. |
| RGR-5 (the cycle excludes P12 and R2b inside round shells) | **AGREE** | Recomputed by a second route (C1 with C2 and the clock step, crgr1 (C1)) and by the derivation's (law (T) with C4, (C2)); the excess L_tot − N L_c = R b((1 + a²)/a − b) > 0 for 0 < b < a, with its only other zero at b = (1 + a²)/a > a (crgr1 (C4) to (C6)). R4's C1 step 1 read in R4 and quoted exactly. Its class is R4's requirement's own, as it says. |
| §6 (what is not yet understood) | **AGREE AFTER THE LISTED CORRECTIONS** (K-16, K-21, K-22, K-24 to K-26) | A freedom does remain in the mathematics on file, but not the one §6 states and not on the source it cites. Stated without P7 (UNTRACED): given the clock rate and the force reading at every place, the rulers are fixed along the force and in their area element across it, and free in how the own lengths across the force divide between directions (the family h_A, crgr2 (K2), (K3); two functions of place). `beta_family_unseen` does not reach the author's method: the force reading at each place, which his f · dr uses, removes the β-family (its own conjunct (iv)). On P7, the stop rests on continuity, the class written by assistants (UNTRACED): without it D0-S's point amount (C5) gives rods at every place of every arrangement, R4 on every round one and law (T). |
| §5 (the requirement audit) | **AGREE AFTER THE LISTED CORRECTIONS** (K-17 to K-20, K-35) | "A value and continuity ... are what msg_1243 (HINT) says" is an assistants' reading: msg_1243 names the surface where the mathematics breaks down; "only there" is read into it. |
| §8 (the premise of general relativity) | **AGREE AFTER CORRECTION** (K-28) | Fails the takeaway test by one clause (section 9). |
| §10 (Lean card LC-1) | **AGREE AFTER CORRECTION** (K-29) | Its Form line is false as written: `joinedRods (eK / N)` is 1 + ((e_K/N)² − 1) n nᵀ, not J = 1 + (e_K/N − 1) n nᵀ; the left side is then 1 + (e_K⁴/(N²f²) − 1) n nᵀ and depends on N (crgr1 (L1), (L2)); with `joinedRods (Real.sqrt (eK / N))` it holds (crgr1 (L3), (L4)). |
| §11 (for the author) | **AGREE AFTER CORRECTION** (K-31 to K-33) | Follows the corrections above; "The general answer you meant" speaks for his memory (as CHECK-RULERS-FDR's K-24 found for "the calculation the author remembers"). |

**Check 7 in one paragraph.** P7, "which observers' readings are laid as the one grid", is an assistants' framing: a labelling of the places is mathematics (and the approved definition of an observer writes its rulers on the grid of the frame of the calculation, dℓ_d = B_d(p) dx_d, WORDS.md), but which observers' readings the grid steps are is not in the author's method, and without P7 the distance s of the step's point amount changes no reading at all. `beta_family_unseen` assumes the clock rate fixed on the labels and compares only the clock, W, Γ and the readings through boxes; it states that the force reading becomes 1/β times, so the force read at each step removes it: it carries that the clock data and the closed surfaces leave the rulers free, not that his method does. A freedom does remain on premises with no IMPORT and no UNTRACED one: the family h_A keeps the clock, W, Γ, the force reading, the lines of force, the readings through every closed surface, the amounts and the own area element across the force, and changes only how the own lengths across the force divide between directions. So f · dr fixes the own lengths along the force and the areas across it for every arrangement; what is not yet understood is what of the step's point amount's geometry across the force (round, the same in every direction) is the arrangement's at the step. No law is offered to close it.

---

## 2. The premise table and the law list, audited first

1. **P15 is stated more widely than its Lean statement.** §7's P15 reads "`beta_family_unseen`: f · dr, the amounts and the closed surfaces do not see β". The Lean statement's conjunct (iv) says the force reading C²|df|_h/f becomes 1/β times its value (General/FieldEquations.lean:1341 to :1344; crgr2 (K1d)). The force reading at a place is the f of the author's f · dr. So "f · dr ... do not see β" is false of the integrand; what does not see β is the clock rate, W, Γ (functions of f alone), the readings through closed surfaces and the amounts read. Corrected (K-25).
2. **A citation carries more than its source.** §3.6 cites `beta_family_unseen` for "the response of every clock to every element of h". The Lean docstring says, in so many words, that this "is not in this statement" (:1349 to :1352; Document 6, 3.3 (ix), carries the same exclusion). It rests on RULERS_FROM_CYCLES Step 3 (`c2` (b)), a derivation. Corrected (K-21).
3. **The requirement "a value and continuity" is labelled as carried by the author's words.** It is the class, written by assistants (UNTRACED); msg_1243 does not say it (section 8). Corrected (K-17 to K-20, K-35).
4. **"R4 ... Result C ... instances of RGR-1"** (§0 item 1; §2.2 last row). Result C's clocks and amounts are a change of units (RGR-1 part 2); its lengths ("the lengths there as they were") rest on R4's C2, premise 1 read by the observer inside (HINT), with the clock step, or on RULERS_FROM_CYCLES Step 5's reference carried with the region (HINT). Part 2 says lengths take no factor between observers of one arrangement; Result C compares the rods of two arrangements (before and after the shell). Labelled in §7 (P8, P9), not in §0 and §2.2. Corrected (K-1, K-6).
5. **The law list** is otherwise complete: H-P (HINT), premise 4 (HINT), premise 1 read inside (HINT), special relativity at a place (IMPORT, reduced by SR-L18, SR-L19), the reference carried with the region (HINT), P7 and P12 (UNTRACED). No law of general relativity, no expansion in G, no fixed amount carried between observers, nothing of paper 1, and no entry of `PHYSICS_KNOWN_FALSE.md` is used or set out to be proved: confirmed by reading the whole file. The new results of this check rest on the clock step (DERIVED), law (T) (DERIVED from H-P, HINT, and D12, OBSERVED; used only to say that h_A meets it whenever h does), R4's premises where R4 is called, and mathematics: no IMPORT, no UNTRACED premise.

---

## 3. Check 1: every identity and every script check recomputed

`crgr1_recompute.py` was written without running or copying `rgr1_general.py`, with other forms where a choice exists (the sphere of directions by a rational form, not by angles; Result C by C1 and C2 with the clock step as well as by law (T) with C4; R2b's excess solved for its zeros; the chain by induction on the number of links).

| rgr1 | Result | crgr1 |
|---|---|---|
| (a1) to (a4) | hold: s = C²(N² − f²)/(2Nfg), its own clock, N·Y = f, N·M_s = f·m_s | (A1) to (A4) |
| (b1) to (b4) | hold: against O_s the step lends N/f; the two passing observers read one platform step in the ratio N/e_K; dℓ/ds_K = e_K/f with no N | (A5) to (A7) |
| (c1) to (c3) | hold for every unit direction | (A8) to (A10) |
| (d1), (d2) | hold as algebra; their reading "the unconverted ruler factor" does not (section 6) | (B1), (B2) |
| (d3), (d4) | hold as algebra; the reading of (d4), "one clock converted, the other not", is wrong: Γ = N/f is Γ(R, x) with R's clock divided by N to 1, and Γ(A, x) stays 1/f in R's units | (B3) to (B5) |
| (e1), (e2) | definitions restated (the integrand N/f, and N/f times 1/N); they carry nothing beyond (b) and (d) | not needed |
| (f1) to (f3) | hold; (f1) restates that R4's line holds no clock rate in A's units | not needed |
| (g1) to (g4c) | hold, by two routes | (C1) to (C6) |
| (h1), (h2) | hold; the chain by induction for every number of links | (C11) |
| LC-1's Form (section 10 of the derivation) | **false as written**: the left side depends on N; true with `joinedRods (Real.sqrt (eK / N))` | (L1) to (L4) |

New identities of this check (used in sections 5 to 8): the mutual energy factor of two observers passing one place along one line, γ₁γ₂(1 − v₁v₂/C²), equals the ratio of their energy factors exactly when v₁(v₁ − v₂) = 0 (B6), while their readings of a platform step are in that ratio always (B7); on every round arrangement P7 with the platforms' own areas across forces the family e = f/Y (B8); one frame's family laid at every place (e ≡ e_K) gives, outside one point amount that represents N point amounts, R4's line equal to 1/e_K², so it holds exactly when e_K = 1 (B9 to B12); two splits of RGR-4 (ii) at one place give different N (C7 to C9).

---

## 4. Check 2: RGR-1, the general result, against its sources

**Part 1** (Γ = e/e′ = exp(−W/C² + ln γ − ln γ′)): BRIDGE E1 to E3, Document 6 3.3 (vi), `moving_observer_reads`. On file as stated. DERIVED.

**Part 2.** On file for: energies, amounts and frequencies divided by Γ, durations multiplied (BRIDGE B4, B5; for observers in free motion E2 is a DEFINITION of "O's units", the A-value divided by e_O); a length between observers on platforms takes no factor (B6, DEFINITION); the platform's step along a passing observer's motion read ℓ/γ = ℓf/e, the same across (C7; IMPORT, special relativity at a place, reduced); two passing observers' readings of one platform step in the ratio e₂/e₁ (C7 twice; crgr1 (B7)). **Stronger than its source where it is extended** (RGR-3 (ii), §0 item 3): "between two such observers at one place a length along their motion takes the ratio of their energy factors". Their readings of each other's rods take their relative energy factor, γ₁γ₂(1 − v₁·v₂/C²) (RULERS_BY_POINT_AMOUNTS T2, r3_2 (g): "two motions along a line compose to γ₁γ₂(1 + v₁v₂/C²)", the sign by the direction convention), which is e₂/e₁ exactly when one of them is at rest on the platform or both move alike (crgr1 (B6)). Corrected (K-4, K-12, K-13).

**Part 3** (the chain): BRIDGE E5, `bridge_between_two_places` (iv); mathematics. On file.

**Part 4**: A3.3 and `moving_observer_reads`; e·m_O = 𝓜 is stated for observers on platforms only, rightly (for an observer in motion (f/γ)·m_O = 𝓜).

**Part 5**: "a calculation is done in one frame K, with every reading converted": HINT, msg_543, labelled so; that an own reading then comes out the same for every K is mathematics on parts 1 to 3 (the factors form a chain closed under inverse, crgr1 (C11)); the one fixed number: `fixed_amount_conserved_iff_fdr_zero` (reviewed); the temporary frame: BRIDGE F2, `temporary_observer_form`, msg_1219. On file as stated. Part 5 is the strongest tool on file for the question (section 5): an own reading that comes out depending on K is not a converted reading.

**What it is called.** "The general answer you meant" (§11) and "The general result answers the question as it was put, as the author says (msg_1564)" speak for which result he meant; msg_1564 says a general result is on file and asks to find it. Which one he meant is his to say (K-31; the same correction CHECK-RULERS-FDR made as its K-24).

**"Instances" (§0 item 1; §2.2).** See section 2, item 4 (K-1, K-6).

Verdict: AGREE AFTER THE LISTED CORRECTIONS. GENERAL (G3): every two observers, every place with f > 0, every arrangement of the still class.

---

## 5. Checks 3 and 5: RGR-2, and whether it contradicts RGR-4

**Counterexamples first.**

- *Round arrangements against R4.* RGR-2's statement (the factor against K's passing observer is e_K/f, for every N) holds on every round arrangement: it is C7. But the derivation's "option (a) ... and option (b) ... give the same reading at every place" (§0 item 2) and "the same rods against every observer at every place" read as lengths (§3.2, §11) fail on the whole round class with content. On P7, option (a) with K = A (e ≡ 1, item 1) gives rods that are not R4's inside round content and in every empty gap inside a round shell of positive amount (FDR-4 S2, on file; at the centre the ratio of a small circle's circumference to its own radius is 2πf(0) against R4's 2π), while option (b) with R4's reference of each sphere (N = f/Y) gives R4 exactly (FDR-5 (ii)). Two different sets of own lengths: the platforms' own readings, which take no factor between observers' units (B6). And on every round arrangement P7 with the platforms' own areas across forces the family: the grid radius is the area radius, so the family's energy factor is e = f/(dr/dℓ) = f/Y (crgr1 (B8)); two families with different energy factors cannot both lay the rulers of one round arrangement. General class: every round arrangement with content of positive amount (the class of R4's requirement, G3).
- *Option (a) for every frame of the calculation.* With K's passing family laid at every place (e ≡ e_K), law (T)'s vector is ∇(f²)/(2e_K) (crgr1 (B9)); outside one point amount that represents N point amounts (PROOF_GATE G3), f² = 1 − e_K L/x with x the area radius and the amount read through every sphere A's (B10, B12), and R4's line Y² + 2xgY/C² equals 1/e_K² (B11): it holds exactly when e_K = 1. So option (a) fails R4 on the round class for every K: for K other than A already outside round content (wherever its family exists, f ≤ e_K), for K = A inside it (S2; RGR-5). Read as "whichever K", option (a) makes the platforms' own lengths a function of K, against RGR-1 part 5 and msg_543's "They have to agree".
- *A place where the forces cancel.* RGR-2 holds there: every finite s gives the empty point amount, N = f(x₀), Γ_s = 1 (T1.4), and the factor against K's passing observer is e_K/f along that observer's own motion (C10). Nothing fails.
- *Two point amounts, off their line.* RGR-2's identities hold at every place where g > 0 (pointwise algebra, (A5) to (A10)). The lengths on P7 depend on the family, as in FDR-5 (i) and in the round case: (B1), (B2) at every place off the line. No numerical case is needed (PROOF_GATE 5a).

**Verdict on RGR-2.** The identities hold for every arrangement, place, s and K. What they carry: the units of the matching drop out of the clock, the amounts and the relation of the platform's rods to every passing observer, that is, of the bridge at the place, which holds for every rods h (BRIDGE C7). They carry no length between places: the derivation's own "What it also shows" says so ("adds to the bridge nothing about the lengths between places"). Narrowed (K-2, K-3, K-7, K-23), and strengthened: for the lengths, the question as asked has an answer the derivation did not give. On P7 the step's reference is not free: option (a) is excluded for every frame, and the reference is set at each place by the arrangement (option (b)), as R4 sets it at each sphere. That is msg_543 read at each place, as the session read it on 27 November (beside other bodies, the ruler, scale and clock are those of the observer on a platform around the body: "These are your words of 24 November: update to the frame in which the calculation is done.").
The author (24 November 2026, msg_543): "not updating the rules/scale/clock so it matches the frame of reference we're doing the calculation in"
The author (27 November 2026, msg_704), quoting that reading first: "These are decisions we don't get to make." and "Conservation mass energy has already given us the answer"

**Check 5: do RGR-2 and RGR-4 contradict each other?** As written, yes. RGR-2 (§0 item 2, §3.2, §6 "It is not the units of the matching (RGR-2: they drop out)") says N drops out of every reading, ruler included, with option (a) and option (b) giving the same reading at every place. RGR-4 says one function of place is left, e(x), and that "e(x) is FDR-5's N(x); equivalently the distance s of the step's point amount (Y_s = f/e)". With T1.3 on file (Y_s = f/N), RGR-4's leftover function is N(x) itself. Which statement fails: RGR-2's scope. Pointwise, Jᵀh_N J = 1 + (e_K²/f² − 1) n nᵀ (rgr1 (c1); crgr1 (A9)) writes the components of the platform's rods in the basis of K's passing observer at the place; it is the bridge, true for every h, and it carries no length. Lengths enter only through P7, the statement that one family's readings form one flat grid; there N reappears as the family's energy factor, and the round class shows that different families give different lengths (crgr1 (B8)). RGR-4 stands, on P7.

The leftover function, exactly: on P7, the energy factor e(x) of the family whose readings along the force at x, with the platforms' readings across it, are laid as the grid; when that family is the step's own passing observer O_s, e(x) = N(x) = f/Y_s(x). It is N, read as a family and not as a unit: FDR-5's "units" were a family from the start. Without P7, s(x) and N(x) change no reading at all (the step's point amount has the arrangement's f and g at x for every s, T1.3; its relation dℓ = ds/Y_s is between its own label s and own length), and the leftover object is not a function of N: it is the rulers across the force at a given area element (section 7).

---

## 6. Checks 4 and 6: RGR-3; RGR-4's formula and RGR-5

### Check 4: RGR-3, FDR-5 (i) against msg_543

**Is the diagnosis right, "FDR-5 (i) updated the clock and the scale and not the ruler"? No.**

1. *The rulers are not converted between observers' units at all.* RULERS_DERIVATION step 8, on file: "the rulers h are the platform's own rods and are not converted", and "Reading A's relation is not [one statement for every observer]: written relative to P's free observers (e = f(p)) it is δ + (f(p)²/F − 1)n⊗n, which differs from the relation relative to A". B6: "A length has no factor in this change of units". FDR-5 (i)'s h_N is the platforms' rods written on the grid laid by the family O_s of energy factor N; for each N it is a different statement about h, as step 8 says. It is not one statement left half converted.
2. *RGR-3 (i)'s "FDR-5 (i) lays the readings of O_s in one δ for every N"* reads FDR-5 (i) as one grid for every N at once. FDR-5 (i) lays, for each N, that N's family as the grid, and concludes that the lengths differ between choices. The families for two values of N read one platform step in the ratio of their energy factors (rgr1 (b2)): two grids, two geometries (crgr1 (B8) for the round class).
3. *The reference form.* FDR-5 (i): "Read in the units of a reference whose clock value in A's units is N (clock rates f/N, amounts 𝓜/N ...)". In R's units R's clock is N/N = 1 and the place's is f/N: both divided by N. Γ(R, x) = N/f in A's units and in R's units alike, and Γ(A, x) = 1/f in both (crgr1 (B3) to (B5)). N/f is a different Γ because R is a different observer from A. Nothing was left unconverted. rgr1 (d4) is true algebra with a wrong reading.
4. *RGR-3 (ii), "Its citation is applied outside its class".* FDR-5 (i) applies "A length takes no factor between observers' units" to "areas and own distances", "each platform's own readings": inside B6's class (observers on platforms). It uses B6 rightly, to say that the difference between choices of N is a difference of the platforms' own geometry, which no change of units removes. RGR-3 (ii)'s replacement statement (a length between two observers in free motion takes the ratio of their energy factors) is right only for their readings of a platform step (crgr1 (B6), (B7); section 4).
5. *RGR-3 (iii) stands*: read as a change of reference, the lengths differ because "the readings of these observers form one flat grid" is a different statement for different families. And the last paragraph ("sets a change of family under the name of a change of units") stands: that is FDR-5 (i)'s wording, not its mathematics.

**Where msg_543 does bear.** The author (24 November 2026, msg_543): "They have to agree. Conservation mass energy requires it. If they don't, we might be making the same mistake as schwarzchild, not updating the rules/scale/clock so it matches the frame of reference we're doing the calculation in." Through RGR-1 part 5 ("every observer's own reading comes out the same number whichever K is used"), msg_543 excludes every choice of the grid's family that is set by the frame of the calculation for every step: it gives the platforms' own lengths as a function of the frame (section 5), and for every frame it fails R4 on the round class (crgr1 (B9) to (B11); for A, RGR-5 and S2). Item 1 (A's family laid at every place) is the plain case of "not updating the rules ... so it matches the frame of reference we're doing the calculation in": one frame's rulers carried to every place. The family is set at each place by the arrangement, as R4 sets it at each sphere. This is a stronger use of msg_543 than the derivation's, and it is mathematics (crgr1 (B8) to (B12)) on R4 (P8) and RGR-1 part 5.

**Is "a length takes no factor between observers' units" correctly scoped?** It is correct between observers on platforms (B6, DEFINITION: A3.2 converts energies, f is a clock rate). Between a platform and an observer passing it, the platform's step along the motion is read ℓ/γ: that is the relative motion (BRIDGE: "The change of the rulers comes from the relative motion, Part C"), not a change of units. Between two observers in free motion: their readings of a platform step are in the ratio of their energy factors; their readings of each other's rods take their relative energy factor. FDR-5 (i) scoped it rightly; RGR-3 (ii) scoped it wrongly.

Verdict on RGR-3: DISAGREE with (i) and (ii), and with "the step msg_543 names" as the diagnosis; (iii) and the last paragraph stand. Corrections K-8 to K-12 give the statement the mathematics carries. FDR-5 (i)'s "For N ≠ 1 the lengths differ" stands: the derivation's §7 withdrawal of it "as a change of units" is withdrawn (K-27).

### Check 6: RGR-4's formula N(x) = f(x)/f_𝒞(x), and RGR-5

**RGR-4 (i)** (on P7, the rods h = δ + (e²/f² − 1) n⊗n and law (T) as div((f/e)∇f) = 4πκρ̃): recomputed, (B9). It holds on P7; without P7, s(x) is no property of the arrangement (section 5). Labelled conditional on P7 (K-14).

**RGR-4 (ii): a counterexample to the formula as stated.** Its hypothesis: "Let the content be divided into a part 𝒞 and a rest ℛ, and let U be a connected open region around x, outside the content of 𝒞, on which adding ℛ to 𝒞 changes no value of f · dr". Take a round shell of positive amount around a round core and x in the empty gap between them. Split A (R4's): 𝒞 the content inside the sphere through x, ℛ the shell; then N = f/f_𝒞 = N_sh = (a − b)/a with R4's C1 step 1 (crgr1 (C7)). Split C: 𝒞 the whole content, ℛ nothing; U = the gap is outside all content and adding nothing changes no value of f · dr, so the hypothesis holds; then f_𝒞 = f and N = 1, item 1 (C8). The two differ by b/a, nonzero for every shell of positive amount (C9); and item 1 in such a gap is not R4 (S2; RGR-5 (g3)). So the formula needs the split chosen: 𝒞 the smallest such part (ℛ the largest such rest). With that choice the round instance holds as written: no inner round shell is a change of units at a place outside it, since it changes the force there. Whether the smallest such part is one part for every arrangement is not yet understood. Also: at a place inside content no open region around it lies outside 𝒞's content, so the hypothesis fails there; the round instance reaches those places only as R4 reaches them, in the limit of thin shells (R4 D item 4), which the derivation names (K-15). Verdict: AGREE AFTER THE LISTED CORRECTIONS. G3: GENERAL with the restriction; the round class an instance.

**RGR-5.** Recomputed: Y₁ = Y₀ from C1 (f₁ = N f₀) and C2 (g₁ = g₀) with the clock step g = C²Y d ln f/ds (crgr1 (C1)), and by the derivation's route through law (T) on the balls with C4 (C2); item 1 gives Y₁/Y₀ = N (C3); R2b's excess L_tot − N L_c = R b((1 + a²)/a − b) with R4's C1 step 1 as written in R4 ("√(1 − 2GM_tot/c²R) = √(1 − 2GM_in/c²R) − Gm/c²R"), positive for 0 < b < a, its other zero b = (1 + a²)/a lying above a by 1/a (C4 to C6). Counterexample searched: a shell with b ≥ a has no clock just outside it in the class (√(1 − L_tot/R) = a − b ≤ 0), so the statement's range 0 < b < a is the whole class. AGREE. Its worked number −0.0306 is cited as R4's, marked not load bearing: right.

---

## 7. Check 7: the "not yet understood" of §6, against the author's words

His method, in his words (HINT). The author (3 December 2026, msg_1244), answering "Which observers carry the rulers when the arrangement is not round?": "Our idea is that we can always model the arrangement as a clusted of point masses while we do the integral. We'd need to change the setup of the point masses for each step of the integral, but this is the general idea. We already know how to do the integral of f dot dr. So, we can borrow that math here." The author (7 December 2026, msg_1560): "It follows directly from f dot dr. We already did this. Basically, you can always model a mass distribution as a point mass. So, you do that, and then take f dot dr for the delta r. Then, you model a mass distribution as a point mass for the new position and do the delta r. Keep doing that, and make delta r go to zero." His setup, restated (the restatement is mine): at each step, a point amount; f · dr over the step; a point amount again at the new place; the step to zero. Nothing in it is changed below.

Note on the question msg_1244 answered (the archive's note, read whole): "Which family of observers in free motion carries the grid?" was the question; his answer names the point amounts of each step, not a family. So "which observers' readings are laid as the one grid" is the question he was asked on 3 December and answered with his method: it is an assistants' question, not a step of his method.

### (a) Is P7 a requirement of his method?

1. **A labelling of the places is mathematics, and it is on file.** A length between places is ∫√(h(γ̇, γ̇)) dt along a path given by labels; the content's places are given by labels. The approved definition of an observer writes its rulers on the grid of the frame of the calculation K: "its rulers dℓ_d = B_d(p) dx_d (GEO-M3-2)" (WORDS.md, definitions approved by the author, msg_1542). So a grid of labels is not an assistants' framing.
2. **What P7 adds is an assistants' reading.** P7 says the grid steps are particular observers' readings: "a grid step along the force is a step of the area radius of the step's point amount, and across it a step on its sphere" (FDR §4), laid flat. That is not in msg_1244 or msg_1560 (UNTRACED, as CHECK-RULERS-FDR labelled it). It is strong: on a flat grid it leaves of the rulers one function of place (s, or e) where law (T) and the clock relations leave three (RULERS_BY_POINT_AMOUNTS item 3: "Of the functions of place that conditions 1 to 4 left free (three of them ...), what is left is s").
3. **Does the own length of every path follow from the rods at each place, each place's rods from its step's point amount?** Rods at one place carry no length between places: at a single place every positive form is the own unit of own lengths, and every two forms are carried into each other by a change of basis. The lengths between places are carried by how the rods of neighbouring places join (h's derivatives). The step's point amount at x, whatever s, has the arrangement's clock rate and force reading at x (T1.3). From those two the own distance along the force between neighbouring surfaces of equal clock rate follows: dℓ = C² d ln f/g (the clock step; this is f · dr per unit force, literally his integrand). Across the force, its sphere of area 4πs² says something about the arrangement only through a statement of what of it is the arrangement's at the step (P7 is one such statement). So along the force: yes, from f · dr alone. Across the force: section (c).

### (b) What does `beta_family_unseen` assume, and what does it show?

Its hypotheses: a clock rate f fixed as a function of the labelled places; any rulers h; any β > 0, a function of the place; h_β = β²h_∥ + βh_⊥. Its conclusions: the readings vector √(det h)h⁻¹df is the same, so the readings through every box and the amount read in every box are the same; and, conjunct (iv), "the holding acceleration an accelerometer reads, C²|df|/f on the rulers, is 1/β times its value under h; and ... every area on a surface of equal clock rate is β times". Its docstring: the response of a clock to an element is not in it. So it shows that the clock (and with it W and Γ) and the readings through closed surfaces leave the rulers free. It does not reach the author's method: his f · dr uses the force at each step, and the force reading at a place where the force is not zero removes every β ≠ 1 there (crgr2 (K1d)). The derivation's §3.6 uses the force reading itself (dℓ = C² d ln f/g) and then cites a family that changes it: the two sentences cannot both be data of one calculation.

### (c) Does a freedom remain? Yes; stated exactly, premises first

**Premises, with labels.** The clock step C²∇f = f·w, so the force reading g = C²|df|_h/f (DERIVED, `clockStep_from_conservation`); law (T), ∂ᵢ(√(det h)hⁱʲ∂ⱼf) = 4πκρ̃ (DERIVED from H-P, HINT, and D12, OBSERVED; used only to say that a family meets it whenever h does); the bridge (DERIVED; holds for every h, BRIDGE C7); mathematics (linear algebra; the divergence theorem). No IMPORT, no UNTRACED premise, no law of general relativity.

**The result (crgr2, a general counterexample over the whole class).** For every arrangement, every clock rate f, every rulers h, and every positive map A across the force, self-adjoint for h and of determinant 1 at each place (1 near every place where the force vanishes and at infinite distance), the rulers h_A = h_∥ + h_⊥A, at every place:
- keep det h and h⁻¹df (K2b, K2c): so the readings vector, the readings through every closed surface and the amounts read are the same; the lines of force are the same lines (K2d);
- keep the force reading g (K2e), the clock rate, W and Γ (f is unchanged), and the relation of the platform's rods to every passing observer (C7, every h);
- keep the own area element across the force (K2f): the reading through every piece of a surface of equal clock rate is (f g/C²) times its own area (K3a), the same for h_A (K3b);
- change the own length of a step across the force unless A = 1 (K2g, K2h): how the own lengths across the force divide between directions.

So two functions of place are free once the clock rate and the force reading are given at every place; with the force reading not given (both f and g to be found from the content), the β-family adds a third, the three of RULERS_DERIVATION step 5.

**What it is, in the author's terms.** f · dr, the force and the own step at every place, integrated, fixes for every arrangement: the clock, W, Γ, the amounts each observer reads, the change of the rulers between every two observers, the own distance along the force between every two surfaces of equal clock rate, and (with law (T) along every bundle of lines of force) the own area every such bundle cuts from every surface of equal clock rate. What it leaves: how those areas divide into own lengths across the force, direction by direction. In the terms of his method: what of the step's point amount's geometry across the force (its sphere, the same in every direction) is the arrangement's at the step.

**The alarm (PREMISE_RULE point 8).** The result reads against msg_1560 ("It follows directly from f dot dr") and msg_1228 ("We already showed this, it's just f dot dr") as far as these are read as saying that the force and the own step alone fix the rulers across the force at a given area. Its premises are listed above: none is an IMPORT, an UNTRACED reading or an unreviewed law beyond H-P (HINT, on the law list), and H-P only serves to say that h_A meets law (T) whenever h does. It does not say his idea fails: his method carries everything in the list above for every arrangement, and every length of every round arrangement. His words are not given a new meaning: at each step he models the arrangement as one point amount (his words are quoted at the head of this section); what of that point amount is the arrangement's across the force is the one thing the mathematics on file leaves.

**On P7, what remains is narrower than §6 says.** With P7, the free object is one function, s(x) (or e(x)). D0-S's point amount (C5: the content inside the surface of equal clock rate through the place, at its area radius), whose clock form is msg_1560 step for step (CHECK-RULERS-FDR), meets (M), (O), (T), (R), (U), (V) for every arrangement and fails only (K), continuity, "the class" (RULERS_BY_POINT_AMOUNTS T7.2, T7.3). Continuity is a requirement written by assistants (section 8). Under the derivation brief's own section 5 ("A requirement that is an assistant's reading ... is not a stop of the author's method: say so, and say what the method gives without it"), §6 had to say: on P7, without continuity, the method with D0-S's point amount gives rods at every place of every arrangement, R4 on every round one and law (T); its rods jump across the surface of equal clock rate through every mountain-pass place, where the curvature on M3,1 then has no value. Whether the rulers may do so is the author's to say: msg_1243 names the surface where the mathematics breaks down, and "only there" is an assistants' reading.

**Never a law offered.** Nothing here is offered to be imposed. The corrections K-16, K-21, K-22, K-24 rewrite §3.6 and §6 to this statement.

**The six statements that a general answer was on file, against this.** msg_658 (the far amount in every frame: the general solution, the bridge) and msg_1408 (a net force: the general answer) are answered by results on file. msg_1245 (the curvature as one function of the amount inside): the general case, law (T), on file. msg_1564 (the units): the general result answers it, as units (RGR-2) and, stronger, as the family of the grid (section 5: one frame for every step excluded, the reference set at each place). msg_1228 and msg_1559/1560 (the rulers for every arrangement): f · dr carries the change of the rulers between every two observers (the bridge), the own lengths along the force and the areas across it for every arrangement; the one statement left is above, and no general result on file gives it (searched: BRIDGE_PROOF, RULERS_FROM_CYCLES, RULERS_BY_POINT_AMOUNTS, RULERS_DERIVATION, Document 6 3.3, the Lean `General` and `FieldEquations` folders by name for `joined`, `beta`, `rulers`, `rods`). That stop is stated in the mathematics, not in an assistant's wording; its P7 form was an assistant's wording.

---

## 8. Checks 8 and 9: the requirement audit, and instruction 9 both ways

### Check 8: the requirement audit (§5)

| Requirement | §5's label | This check |
|---|---|---|
| R4 on every round arrangement | DERIVED on R4's premises; line approved (msg_712) | right |
| Law (T) | DERIVED from H-P (HINT) and D12 | right |
| Rods with a value at every place with f > 0 | "UNTRACED as written; its content where f > 0 rests on msg_1243 (HINT)"; "No: his words carry it" | **wrong**. The author (3 December 2026, msg_1243), to "Which surface is 'where the math breaks down'": "The causal boudary of the frame of reference we're doing the calculations in." His words name the surface; that the rods have a value at every other place reads "only" into them. The archive's own note on msg_1243 marks its reading "not confirmed by him". Label: UNTRACED (the class), an assistants' reading of msg_1243. It costs nothing: every reading with a finite distance meets it (RULERS_BY_POINT_AMOUNTS 5.5); only item 1 fails it. |
| Continuity of the rods | "UNTRACED as written; its content rests on msg_1243 and msg_1223 (HINT)"; "No" | **wrong**. The author (3 December 2026, msg_1223): "It's just the mathematical definition of curvature on m3,1." That defines the curvature; that it has a value at every place with f > 0 is the class again, with msg_1243 read with "only". Label: UNTRACED (the class). Without it, on P7, C5 meets every other requirement (section 7). |
| P12 | UNTRACED; yes | right |
| P7 | UNTRACED; yes | right; add what remains without it (h_A) |

The derivation's §5 conclusion ("none of the requirements this stop rests on is an assistant's reading only") fails for two of its four requirements. Corrected (K-17 to K-20, K-35).

### Check 9: instruction 9, both ways (the forms of WATERING_EXAMPLES)

**Written stronger than the mathematics shows.**
1. §0 item 2, §3.2 "What it answers", §6 "What it is not", §11: the units "drop out" of the rulers, option (a) and option (b) "give the same reading at every place". The mathematics carries this for the bridge at the place only (section 5). (K-2, K-3, K-7, K-31, K-32.)
2. §0 item 3, RGR-3 (i), (ii): the diagnosis "ruler not updated", "citation outside its class", "one clock converted, the other not" (section 6). (K-8 to K-12.)
3. RGR-1 part 2 as extended: lengths between two passing observers in the ratio of their energy factors (section 4). (K-4, K-12, K-13.)
4. §3.6, §0 item 5, §6: "the lengths across the force are not seen by f · dr (`beta_family_unseen`)": the force reading sees β; and the Lean statement is cited for the response of every clock to every element, which it excludes in so many words. (K-16, K-21, K-25, K-26.)
5. §5: "a value and continuity ... are what msg_1243 (HINT) says". (K-17 to K-20.)
6. RGR-4 (ii) with an unrestricted split (section 6). (K-15.)
7. §0 item 1, §2.2: Result C an instance of RGR-1 alone. (K-1, K-6.)
8. LC-1's Form line, false as written. (K-29.)
9. §11: "The general answer you meant". (K-31.)

**Written weaker than the mathematics shows, or a result left out.**
1. §3.6's fourth bullet gives "the product of the area of every closed surface and the holding acceleration across it". Given the force reading at every place, law (T) fixes the own area every bundle of lines of force cuts from every surface of equal clock rate (crgr2 (K3a): the reading through a piece is (f g/C²) times its own area; along a bundle law (T) changes it only by the content between two sections). What the weaker wording assumes without saying so: that the closed surfaces are the only places where law (T) speaks, the textbook habit of reading the source only through closed totals. Restored (K-21).
2. §6 states the stop in P7's terms and leaves out that, on P7, C5 meets every requirement but the class's continuity (section 7). Left out, it lets a reader take continuity for the author's requirement. Restored (K-16, K-24).
3. RGR-2 leaves out the stronger answer to the question as asked: one frame of the calculation for every step is excluded for every frame, and the step's reference is set at each place by the arrangement (section 5). Restored (K-2, K-3, K-7).
4. §7's "No watering down" withdraws FDR-5 (i)'s "For N ≠ 1 the lengths differ" "as a change of units". It is a statement about the family of the grid, and it stands (section 6). The withdrawal is withdrawn (K-27).

---

## 9. Check 10 and addition A: words, quotations, the gate; the takeaway test

**Words.** `check_words.py` on the derivation: 0 in our own sentences, 2 in Lean names, 20 inside the author's quoted words (each on a line led by "The author ("). Read by hand for the words of WORDS.md the checker does not list: "shape" stands twice in our own sentences (§3.4, the class line of RGR-4: "no shape named in the hypothesis"; §9, the row RGR-4: "no shape in the hypothesis"), a word WORDS.md replaces; the meaning is "no form of the content named", and K-30 and K-34 write that. No other word of WORDS.md's lists stands in our own sentences (the Lean name `carrier_at_place` is a name). `check_hedges.py`: 0 hits.

**Quotations.** `check_quotations.py` against both archives: of 52 stretches, every quotation of the author is in one of the two archives, word for word (read one by one: msg_543, msg_627, msg_657, msg_658, msg_704, msg_712, msg_725 in `wp10_gr\chris_words_2026-11-12`; msg_1195, msg_1219, msg_1228, msg_1243, msg_1245, msg_1248, msg_1408, msg_1542, msg_1559, msg_1560, msg_1564 in `GR-Dec 3\chris_words`). The stretches the tool lists as not found are spans between two quotations, table cells, FDR-5 (i)'s text, P7's text and B6's text. One sentence after a quotation adds to it: §5's "— the mathematics breaks down only at the causal boundary" (K-17).

**The gate.** G1 to G8 as the derivation's §9 states them, with: RGR-2's G6 ("stronger than FDR-5 (i)") holds for the units and not for the lengths; RGR-4's G3 needs the smallest part (K-30); LC-1 (G2) is not on file as a composition, right, but its Form line is false (K-29). No step singles out a place or a region: `check_L.py` finds 3 mentions of L, each next to the no-difference sentence; RGR-5's round class is the class of R4's requirement, stated so. G8 for this check: new general results N = 1 (the family h_A, crgr2; a physics statement with its proof in section 7; Lean card LC-A below, optional by G7), specific S = 0, worked examples W = 0, toy calculations T = 0. The identities (B9) to (B12) use one point amount that represents N point amounts (G3 allows it).

**Lean card LC-A `rulers_across_at_fixed_area_unseen`** (optional; written only if Document 6 states §3.6's new line). Formula: for every C, every f, every rulers h and every field A of maps across the force, self-adjoint for h, positive, det A = 1, with h_A = h_∥ + h_⊥A (h_∥ = df⊗df/(df·h⁻¹df)): det h_A = det h, h_A⁻¹df = h⁻¹df, the readings vector, the box readings and the amounts read are those of h, the force reading is that of h, the area element on every surface of equal clock rate is that of h, and h_A ≠ h unless A = 1. Form: as `beta_family_unseen`, with `betaRulers` replaced by the definition of h_A. Class: every clock rate, every rulers, every A; three distance coordinates the allowed case. G2: `beta_family_unseen` states a different family, which changes the force reading; searched `General\FieldEquations.lean` and `General\Scale.lean` by name for a family with the force reading kept: none.

**Addition A: the takeaway test.** Each sentence of the derivation that touches general relativity or textbook physics, with "a reader of this sentence concludes ___ about the textbooks' statement", against the differences list (Part I, approved).

| Place | A reader concludes | Against the list | Result |
|---|---|---|---|
| Header: "Nothing is set beside Einstein's equations while deriving (msg_1190)" | nothing about the textbooks' statement | nothing to weaken | passes |
| P3, P4, §2.4: "special relativity at a place (IMPORT, reduced)" | one textbook relation enters at a place, labelled | labelled, not defended | passes |
| §7 law list: "No law of general relativity, no expansion in G, no fixed amount carried between observers, nothing of paper 1" | the textbook objects are not premises here | as the list asks | passes |
| §8: "The premise: that observers at different places are related only through one metric of the whole arrangement ... The burden is on that premise." with "for every round arrangement the frame of the calculation ... gives every length" and §6's "not yet understood" for arrangements that are not round | that for an arrangement that is not round the textbook premise (one metric from field equations) still offers a source of the lengths | the list, Part I: "Every textbook result built on his definition holds only inside those circumstances. Such results include: his field equations applied to arbitrary arrangements; Schwarzschild's equations with one fixed number, which have no solution for any rulers unless the amount is zero"; Document 7, (3) (WATERING_EXAMPLES item 1) | **fails** by one clause, as FDR §15 did before CHECK-RULERS-FDR's K-19: K-28 adds it, naming only what fails; no comparison is computed (msg_1190) |
| §8: "a calculation that keeps one frame's ruler while converting the clock and the scale changes the lengths it gives (RGR-3), the step msg_543 names" | that the textbook error is a ruler left unconverted | the mathematics of section 6: the error msg_543 names is one frame's family carried to every place | **fails** (the wrong source named, not a weaker one): K-28 |
| §11: "none of this rests on general relativity, on paper 1 or on an unreduced import" | the textbook objects carry nothing here | as the list asks | passes |

---

## 10. Corrections

Each "Old:" text occurs exactly once in `DERIVE-RULERS-GENERAL-RULE.md` at its turn (checked by `crgr3_corrections_check.py`); applied in the order given.

**K-1** (§0 item 1: Result C).

Old:
```text
R4's update of units for round shells (Result C) and FDR-5 (ii) are instances of it.
```
New:
```text
R4's update of units for round shells (Result C: its clocks and amounts by part 2; its lengths with R4's C2, premise 1 read by the observer inside, HINT, and the clock step, or with RULERS_FROM_CYCLES Step 5's reference carried with the region, HINT) and FDR-5 (ii) are instances of it.
```

**K-2** (§0 item 2, its head).

Old:
```text
2. **Applied to the question as it was asked, it answers it at full strength: the units drop out** (RGR-2, section 3.2).
```
New:
```text
2. **Applied to the question as it was asked, it answers it in two parts: as units, the units drop out of every reading the step's point amount gives at the place; for the lengths between places, the step's reference is set at each place by the arrangement, not by one frame of the calculation for every step** (RGR-2, section 3.2; `CHECK-RULERS-GENERAL-RULE`, section 5).
```

**K-3** (§0 item 2, its last sentence).

Old:
```text
So option (a) of the question (one frame of the calculation for every step) and option (b) (a different observer for each step) give the same reading at every place, once clock, ruler and scale are converted together.
```
New:
```text
This is the bridge at the place, and it holds for every rods h (BRIDGE C7): converted in full, the step's point amount fixes no length between places. For the lengths, FDR-5's N is not a unit: on the grid reading P7 (UNTRACED) it is the family of observers whose readings along the force are laid as the grid, and the lengths depend on it (RULERS_DERIVATION step 8; on every round arrangement P7 with the platforms' own areas across forces the family e = f/Y, `CHECK-RULERS-GENERAL-RULE` crgr1 (B8)). Option (a) of the question (one frame of the calculation K for every step, e = e_K at every place) fails R4 on the round class for every K: for K other than A already outside one point amount, where R4's line reads 1/e_K² instead of 1 (crgr1 (B9) to (B12)); for K = A inside round content and in every empty gap inside a round shell of positive amount (FDR-4 S2; RGR-5). Read as "whichever K", it makes the platforms' own lengths, readings that take no factor between observers' units (BRIDGE B6), depend on K, against RGR-1 part 5 and msg_543's "They have to agree". So the step's reference is set at each place by the arrangement, option (b), as R4 sets it at each sphere (N = f/Y, FDR-5 (ii)); which reference that is at a place of an arrangement that is not round is section 6.
```

**K-4** (§0 item 3).

Old:
```text
3. **FDR-5 (i)'s "for N ≠ 1 the lengths differ" is the step msg_543 names** (RGR-3, section 3.3). Read as a change of units, it divided the place's clock by N (clock updated) and the amounts by N (scale updated), and kept the grid, the readings of the step's own observer in free motion, as one δ for every N (ruler not updated); equivalently it kept the clock of the reference at 1 in the new units. The difference h_N − h_1 = ((N² − 1)/f²) n⊗n is exactly that unconverted ruler factor N, squared, along the force (rgr1 (d1), (d2)); with the ruler converted it is zero (rgr1 (c1)). Its citation "a length takes no factor between observers' units" (Document 6, 3.3 (i); BRIDGE B6) holds between observers on platforms; the grid step is the reading of an observer in free motion, and between two such observers at one place a length along their motion takes the ratio of their energy factors (BRIDGE C7 with E2; `moving_observer_reads`).
```
New:
```text
3. **FDR-5 (i)'s "for N ≠ 1 the lengths differ" is a change of the family whose readings are laid as the grid (P7), not a change of units** (RGR-3, section 3.3). Its "units N" name the observer O_s of energy factor N whose readings along the force are the grid at each place; for each N it lays that family's readings as the grid (h_N), and different families give different lengths (rgr1 (d1), (d2)). RULERS_DERIVATION step 8 says the same: the rulers h are the platform's own rods and are not converted, and the relation of a reading is a statement about one family. Its citation "a length takes no factor between observers' units" (Document 6, 3.3 (i); BRIDGE B6) is applied to areas and own distances, each a platform's own reading: inside B6's class. Its Γ = N/f is Γ(R, x) in R's units, both clocks converted (`CHECK-RULERS-GENERAL-RULE` crgr1 (B3) to (B5)). Where msg_543 bears is the choice of family: one frame's family laid at every place (one N for every step; item 1 is N = 1) gives the platforms' own lengths as a function of that frame, against "They have to agree" read through RGR-1 part 5, and fails R4 on the round class for every frame (item 2).
```

**K-5** (§0 item 4: the formula).

Old:
```text
The general result fixes it, with a formula, wherever the arrangement splits around the place into a part 𝒞 and a rest that changes no value of f · dr there (RULERS_FROM_CYCLES Steps 2 and 5): **N(x) = e(x) = f(x)/f_𝒞(x)**,
```
New:
```text
On P7, the general result fixes it, with a formula, wherever the arrangement splits around the place into a part 𝒞 and a rest that changes no value of f · dr there (RULERS_FROM_CYCLES Steps 2 and 5), with 𝒞 the smallest such part (the whole content with no rest also meets the condition and gives N = 1, item 1, in every empty gap inside a round shell, against R4: `CHECK-RULERS-GENERAL-RULE` crgr1 (C7) to (C9)): **N(x) = e(x) = f(x)/f_𝒞(x)**,
```

**K-6** (§2.2, the last row).

Old:
```text
| R4 (C1, C2, D) and FDR-5 (ii) | instances of 2 and 5: an element that changes no f · dr on a region is a change of units there |
```
New:
```text
| R4 (C1, C2, D) and FDR-5 (ii) | instances of 2 and 5 for clocks and amounts: an element that changes no f · dr on a region is a change of units there; that the lengths there stay as they were is R4's C2 (premise 1 read by the observer inside, HINT) with the clock step, or RULERS_FROM_CYCLES Step 5's reference carried with the region (HINT), not part 2 alone |
```

**K-7** (§3.2, "What it answers").

Old:
```text
**What it answers.** In whose units each step's point amount is matched changes no reading of any observer, once its clock, its ruler and its scale are carried together into the frame of the calculation. Option (a) of the question (one frame of the calculation for every step) and option (b) (a different observer for each step) give the same clock, the same amounts and the same rods against every observer at every place: this is RGR-1 part 5 at each step. The general result answers the question as it was put, as the author says (msg_1564).
```
New:
```text
**What it answers.** In whose units each step's point amount is matched changes no reading that the step's point amount gives at the place, once its clock, its ruler and its scale are carried together into the frame of the calculation: the clock, the amounts and the relation of the platform's rods to every observer passing it (the bridge, which holds for every rods h). It fixes no length between places. For the lengths, FDR-5's N is the family whose readings are laid as the grid (P7), and there the choice is not free: option (a) of the question (one frame of the calculation K for every step, e = e_K at every place) fails R4 on the round class for every K (`CHECK-RULERS-GENERAL-RULE` crgr1 (B9) to (B12); for K = A, FDR-4 S2 and RGR-5), and, read as "whichever K", makes the platforms' own lengths depend on K, against RGR-1 part 5. So the step's reference is set at each place by the arrangement, option (b), as R4 sets it at each sphere. The general result answers the question as it was put (msg_1564): as units, they drop out; as the family of the grid, one frame for every step is excluded and the reference is the place's own (section 3.4).
```

**K-8** (§3.3 (i), its head).

Old:
```text
**(i) Read as a change of units, it is the step msg_543 names: the clock and the scale converted, the ruler not.**
```
New:
```text
**(i) Read as a change of units, it is not one: the rulers are the platform's own and take no factor (RULERS_DERIVATION step 8; BRIDGE B6), and what changes with N is the family whose readings are laid as the grid.**
```

**K-9** (§3.3 (i), the ruler and the exact difference).

Old:
```text
FDR-5 (i) lays the readings of O_s in one δ for every N. Converted by RGR-1 part 2 they are not one δ: ds_1 = N ds_N along the force (rgr1 (b2) with e_K = 1).
- Exactly: with the grid kept, h_N − h_1 = ((N² − 1)/f²) n⊗n (rgr1 (d1)), and along n, h_N/h_1 = N² = (e_N/e_1)² (rgr1 (d2)): the unconverted ruler factor, squared. With the ruler converted, the difference is zero (rgr1 (c1), (c2)).
```
New:
```text
For each N, FDR-5 (i) lays that family's readings as the grid. The families for two values of N read one platform step in the ratio of their energy factors, ds_1 = N ds_N along the force (rgr1 (b2) with e_K = 1), so the two grids are two different statements about h, not one statement in two units.
- Exactly: h_N − h_1 = ((N² − 1)/f²) n⊗n (rgr1 (d1)), and along n, h_N/h_1 = N² = (e_N/e_1)² (rgr1 (d2)): the square of the ratio of the two families' energy factors. Writing h_N's components in the readings of A's passing observer at the place (rgr1 (c1), (c2)) changes the basis at that place and leaves h_N the rods it was; it does not turn h_N into h_1 (on every round arrangement P7 with the platforms' own areas across admits one family only: `CHECK-RULERS-GENERAL-RULE` crgr1 (B8)).
```

**K-10** (§3.3 (i), the reference form).

Old:
```text
FDR-5 (i) divides the place's clock by N and keeps the reference's clock at 1, which gives Γ = N/f, N times A's (rgr1 (d4)): one clock converted, the other not.
```
New:
```text
FDR-5 (i)'s Γ = N/f is Γ(R, x) between its reference R of clock value N and the place, both clocks divided by N (R's to 1, the place's to f/N), and Γ(A, x) stays 1/f in R's units (`CHECK-RULERS-GENERAL-RULE` crgr1 (B3) to (B5)): no clock is left unconverted. N/f is a different Γ because R is a different observer from A.
```

**K-11** (§3.3 (i), its conclusion).

Old:
```text
So, as a change of units, FDR-5 (i)'s difference between choices of N is a case of updating the clock and the scale and not the ruler, the step msg_543 names; shown by mathematics (rgr1 (c), (d), (e)).
```
New:
```text
So FDR-5 (i)'s difference between choices of N is a difference between families laid as the grid, not a ruler left unconverted. msg_543 bears on it through the choice of family: a calculation that lays one frame's family as the grid at every place (one N for every step) gives the platforms' own lengths as a function of that frame, against "They have to agree" read through RGR-1 part 5, and fails R4 on the round class for every frame (`CHECK-RULERS-GENERAL-RULE` crgr1 (B9) to (B12); for A, RGR-5); the family is set at each place by the arrangement, as R4 sets it at each sphere.
```

**K-12** (§3.3 (ii)).

Old:
```text
**(ii) Its citation is applied outside its class.** Document 6, 3.3 (i) and BRIDGE B6 ("A length has no factor in this change of units") are between observers on platforms, for which the change of units is A3.2, a conversion of energies by a clock rate. The grid step of the matching is a reading of O_s, an observer in free motion passing the place. Between two observers in free motion at one place along one line a length along the line takes the ratio of their energy factors (BRIDGE C7 with E2; `moving_observer_reads`). The premise "a length takes no factor" does not hold for the readings FDR-5 (i) applies it to.
```
New:
```text
**(ii) Its citation is applied inside its class.** Document 6, 3.3 (i) and BRIDGE B6 ("A length has no factor in this change of units") are between observers on platforms, for which the change of units is A3.2, a conversion of energies by a clock rate. FDR-5 (i) applies it to areas and own distances, each a platform's own reading: inside that class. It shows that the difference between choices of N is a difference of the platforms' own geometry, which no change of units removes. Two observers in free motion passing one place along one line read one step of the platform in the ratio of their energy factors (BRIDGE C7 with E2; `moving_observer_reads`); their readings of each other's rods take their relative energy factor γ₁γ₂(1 − v₁·v₂/C²), which is that ratio only when one of them is at rest on the platform or both move alike (RULERS_BY_POINT_AMOUNTS r3_2 (g); `CHECK-RULERS-GENERAL-RULE` crgr1 (B6), (B7)).
```

**K-13** (RGR-1 part 2, the two passing observers).

Old:
```text
So two observers passing one place along one line, with energy factors e₁ and e₂, read one step of the platform there along that line in the ratio e₂/e₁.
```
New:
```text
So two observers passing one place along one line, with energy factors e₁ and e₂, read one step of the platform there along that line in the ratio e₂/e₁; their readings of each other's rods take their relative energy factor, γ₁γ₂(1 − v₁·v₂/C²), which is e₂/e₁ only when one of them is at rest on the platform or both move alike (RULERS_BY_POINT_AMOUNTS r3_2 (g); `CHECK-RULERS-GENERAL-RULE` crgr1 (B6)).
```

**K-14** (§3.4 (i): on P7).

Old:
```text
It is not a choice of units.
```
New:
```text
It is not a choice of units. This holds on P7 only: without P7, s(x) changes no reading (the step's point amount has the arrangement's f and g at x for every s, T1.3; its dℓ = ds/Y_s relates its own label s to own length), and what the step of f · dr leaves free is the rulers across the force at a given area element (3.6).
```

**K-15** (§3.4 (ii): the split).

Old:
```text
δ ln f is one number c on U (RULERS_FROM_CYCLES Step 2: equivalently every clock in U multiplied by one factor). Then:
```
New:
```text
δ ln f is one number c on U (RULERS_FROM_CYCLES Step 2: equivalently every clock in U multiplied by one factor). Take 𝒞 the smallest such part (ℛ the largest such rest): the whole content with no rest meets the condition at every place outside all content and gives 𝒞's frame = A's, N = 1 (item 1), which in every empty gap inside a round shell of positive amount differs from R4's N = f/Y by b/a, b/a the shell's G m/(C²R) over √(1 − L_core/R) (`CHECK-RULERS-GENERAL-RULE` crgr1 (C7) to (C9)); whether the smallest such part is one part for every arrangement is not yet understood. At a place inside content no open region around it lies outside 𝒞's content; there the statement is reached as R4 reaches it, in the limit of thin shells (R4 D item 4). Then:
```

**K-16** (§0 item 5).

Old:
```text
5. **What is not yet understood, exactly** (section 6): at a place around which no such split exists, which observers' readings are laid as the one grid there; in the terms of the physics, how the rods around a place change when the content elsewhere changes the integral of f · dr around it unequally from place to place (NU-1 as on file). The requirement audit (section 5) finds that none of the requirements this stop rests on is an assistant's reading only: R4 is derived on its labelled premises with the line the author approved (msg_712), law (T) rests on H-P (HINT), and a value and continuity of the rods at every place with a positive clock rate are what msg_1243 (HINT) says, that the mathematics breaks down only at the causal boundary of the frame of the calculation. Without the grid reading P7 the method gives the bridge at every place and the own distances along the force from the accelerometer readings; the lengths across the force are not seen by f · dr (`beta_family_unseen`, Lean, a general counterexample on file). Everything else is shown, at full strength: the units of the matching, the clock, the amounts, the change of the rulers between every two observers, and every length of every round arrangement.
```
New:
```text
5. **What is not yet understood, exactly** (section 6). Without the grid reading P7 (UNTRACED), the method gives at every place of every arrangement the clock, W, Γ, the amounts read, the relation of the platform's rods to every observer passing it (the bridge, for every rods h), the own distance along the force between neighbouring surfaces of equal clock rate from the force reading there (dℓ = C² d ln f/g), and, through law (T), the own area that every bundle of lines of force cuts from every surface of equal clock rate. It leaves free the rulers across the force at a given area element: the family h_A (A a positive map across the force, self-adjoint for h, of determinant 1 at each place) keeps every one of those readings and changes the own lengths across the force direction by direction (`CHECK-RULERS-GENERAL-RULE` crgr2 (K2), (K3); mathematics on the clock step, DERIVED, and law (T), H-P, HINT). What is not yet understood is what of the step's point amount's geometry across the force is the arrangement's at the step; its distance s(x) is that question only on P7. On P7 the question is one function of place, which observers' readings are laid as the grid (equivalently s(x)); there D0-S's point amount (C5: the content inside the surface of equal clock rate through the place, at its area radius) gives rods at every place of every arrangement, R4 on every round arrangement and law (T), and fails only continuity across the surface of equal clock rate through every mountain-pass place, a requirement of the class written by assistants (UNTRACED; section 5). The requirement audit (section 5) finds R4 carried by a derivation with the line the author approved (msg_712) and law (T) by H-P (HINT); a value and continuity of the rods at every place are the class, an assistants' reading of msg_1243, not his words. `beta_family_unseen` (Lean) carries that the clock data and the readings through closed surfaces leave the rods free; the force reading at each place, which the author's f · dr uses, removes that family (its conjunct (iv)); h_A is what remains. Everything else is shown, at full strength: the units of the matching, the clock, the amounts, the change of the rulers between every two observers, the own lengths along the force and the areas across it, and every length of every round arrangement.
```

**K-17** (§5, the row "Rods with a value", its middle cell: the reading added to msg_1243).

Old:
```text
— the mathematics breaks down only at the causal boundary of the frame of the calculation, and a place where the forces cancel with f > 0 is not one;
```
New:
```text
— which names the surface where the mathematics breaks down; "only there" is an assistants' reading of it; a place where the forces cancel with f > 0 is not on that surface;
```

**K-18** (§5, the row "Rods with a value", its last cells).

Old:
```text
| UNTRACED as written; its content where f > 0 rests on msg_1243 (HINT): the causal boundary is a condition on a finite value of the integral of f · dr between the observer and the place (`own_length_surface_of_every_observer`), not on the force at the place, so a place is not on it because the forces cancel there | No: his words carry it |
```
New:
```text
| UNTRACED (the class, written by assistants). msg_1243 says which surface is where the mathematics breaks down; that the rods have a value at every other place reads "only" into it. What his words do carry: the causal boundary is a condition on a finite value of the integral of f · dr between the observer and the place (`own_length_surface_of_every_observer`), not on the force at the place, so a place where the forces cancel is not on it | Yes: an assistants' reading of msg_1243. Every reading on file with a finite distance meets it (RULERS_BY_POINT_AMOUNTS 5.5); only item 1 fails it |
```

**K-19** (§5, the row "Continuity of the rods", its last cells).

Old:
```text
| UNTRACED as written; its content rests on msg_1243 and msg_1223 (HINT) | No |
```
New:
```text
| UNTRACED (the class). msg_1223 defines the curvature; that it has a value at every place with f > 0 is the class again, with msg_1243 read with "only" | Yes: an assistants' reading. Without it, on P7, D0-S's point amount (C5) gives rods at every place of every arrangement, R4 on every round arrangement and law (T); its rods jump across the surface of equal clock rate through every mountain-pass place, where the curvature on M3,1 then has no value (RULERS_BY_POINT_AMOUNTS T7.3) |
```

**K-20** (§5, the row P7, and "What the audit finds").

Old:
```text
| Yes. Without it the method gives section 3.6; with it the free function is the family e(x) of 3.4, not units |
```
New:
```text
| Yes. Without it the method gives section 3.6, and what it leaves is the rulers across the force at a given area element (h_A); with it the free function is the family e(x) of 3.4, not units |
```

Old:
```text
**What the audit finds.** The two premises that are assistants' readings only, P12 and P7, are not stops of the author's method: P12 is removed by RGR-2 (units drop out) and fails R4 and the cycle as a family; P7 is not a premise of his words, and without it the method gives section 3.6. The four requirements the open item rests on, R4, law (T), a value and continuity, are each carried by a derivation or by his own words (msg_712, H-P, msg_1243, msg_1223). So the item of section 6 is not an assistant's wording of a stop; it is where the mathematics on file reaches.
```
New:
```text
**What the audit finds.** Four of the six rows are assistants' readings only: P12, P7, a value at every place and continuity. P12 is not a stop of the author's method: as units it drops out (RGR-2), and as a family (A's observers everywhere) it fails R4 and the cycle inside round content (RGR-5). P7 is not a premise of his words; without it the method gives section 3.6, and what it leaves is the rulers across the force at a given area element (h_A), a freedom shown on no assistant's reading (`CHECK-RULERS-GENERAL-RULE` crgr2: the clock step, DERIVED; law (T), H-P, HINT). With P7, a value and continuity are the class, not his words: without continuity, D0-S's point amount (C5) gives rods at every place of every arrangement, R4 on every round one and law (T). So the item of section 6, stated without P7, is where the mathematics on file reaches; stated with P7, it rests on continuity, an assistants' reading, and is narrower than this file first wrote.
```

**K-21** (§3.6, the fourth bullet and the last paragraph).

Old:
```text
- the product of the area of every closed surface and the holding acceleration across it, through law (T) (H-P).
```
New:
```text
- through law (T) (H-P), the own area that every bundle of lines of force cuts from every surface of equal clock rate: the reading through a piece of such a surface is (f g/C²) times its own area (`CHECK-RULERS-GENERAL-RULE` crgr2 (K3a)), and along a bundle of lines of force law (T) changes that reading only by the content between two sections; so, given f and the force reading g at every place, with A's rods at infinite distance, every such area is fixed; for a closed surface, the product of f, the mean force reading over it and its area.
```

Old:
```text
What f · dr does not see without a joining statement: for every arrangement, every rods h and every β > 0, the rods h_β = β²h_∥ + βh_⊥ give every clock rate, every Γ, every work, every amount read through every closed surface and the response of every clock to every element of h, while every area across the force is β times and every accelerometer reading 1/β times (`beta_family_unseen`, General/FieldEquations.lean:1369, Lean, a general counterexample on file; Document 6, 3.3 (ix)). The bridge removes β wherever it joins the rods (`joined_rods_scale_free`, its second part): that joining is exactly the grid statement of 3.4 (i). So the lengths across the force of an arrangement that is not round are fixed by f · dr together with one statement of which observers' readings form one grid; f · dr alone, with the amounts and the closed surfaces, does not fix them.
```
New:
```text
What the clock data and the closed surfaces do not see: for every arrangement, every rods h and every β > 0 (a function of the place), the rods h_β = β²h_∥ + βh_⊥ give every clock rate, every Γ, every work and every amount read through every closed surface, while every area across the force is β times and every accelerometer reading 1/β times (`beta_family_unseen`, General/FieldEquations.lean:1369, Lean, a general counterexample on file; Document 6, 3.3 (ix); that the response of every clock to every element is kept is RULERS_FROM_CYCLES Step 3, a derivation: the Lean statement leaves it out, in so many words). The force reading at each place, which the author's f · dr uses at every step, removes that family: g_β = g/β (the Lean's conjunct (iv); `CHECK-RULERS-GENERAL-RULE` crgr2 (K1d)). What f · dr does not see, the force reading included: for every arrangement, every rods h and every positive map A across the force, self-adjoint for h, of determinant 1 at each place (1 near every place where the force vanishes and at infinite distance), the rods h_A = h_∥ + h_⊥A give the same clock rate, W, Γ, force reading, lines of force, readings through every closed surface, amounts read and own area element across the force at every place, and differ in the own lengths across the force direction by direction (crgr2 (K2), (K3); a general counterexample, mathematics on the clock step, DERIVED, with law (T), H-P, HINT). So for an arrangement that is not round, f · dr (the force and the own step at every place, integrated) fixes the own lengths along the force and the areas across it; the rulers across the force at a given area element are fixed only with one statement more, of what of the step's point amount's geometry across the force is the arrangement's at the step. P7 is one such statement (it lays the step's point amount's sphere flat across the force); the bridge removes β wherever it joins the rods that way (`joined_rods_scale_free`, its second part).
```

**K-22** (§6, the premises of the stop).

Old:
```text
`beta_family_unseen` (Lean, mathematics on every h); P7 (UNTRACED) for the grid form.
```
New:
```text
`beta_family_unseen` (Lean, mathematics on every h; for the clock data and the closed surfaces); the family h_A (`CHECK-RULERS-GENERAL-RULE` crgr2, mathematics on every h; for the force readings and the areas as well); P7 (UNTRACED) for the grid form; a value and continuity at every place (the class, UNTRACED) for the grid form's stop.
```

**K-23** (§4, the test table, the row R4).

Old:
```text
| holds for every N, so for R4's N = f/Y; nothing about R4 depends on the units |
```
New:
```text
| holds for every N (the bridge, every h); R4's lengths depend on the family laid as the grid: one frame for every step fails R4 on the round class (`CHECK-RULERS-GENERAL-RULE` crgr1 (B9) to (B12); for A, S2) |
```

**K-24** (§6, "Not yet understood, exactly").

Old:
```text
**Not yet understood, exactly (one statement).** At a place x of an arrangement around which no division of the content into a part 𝒞 and a rest that changes no value of f · dr around x exists: which observers' readings, along the force at x with the platforms' across it, are laid as the one grid there; equivalently the energy factor e(x) of that family, the distance s(x) of the step's point amount, or which content the step's point amount represents.
```
New:
```text
**Not yet understood, exactly (one statement).** For an arrangement that is not round: the rulers across the force at a given area element; equivalently, what of the step's point amount's geometry across the force (its sphere, the same in every direction across) is the arrangement's at the step. What is fixed beside it, for every arrangement: the clock, W, Γ, the amounts read, the relation of the platform's rods to every passing observer, the own distance along the force (dℓ = C² d ln f/g) and the own area that every bundle of lines of force cuts from every surface of equal clock rate (3.6). The exact freedom: the family h_A = h_∥ + h_⊥A, A a positive map across the force, self-adjoint for h, of determinant 1 at each place, keeps all of these and changes the own lengths across the force direction by direction (`CHECK-RULERS-GENERAL-RULE` crgr2 (K2), (K3)): two functions of place; if the force reading at each place is not taken as given, the β-family of 3.6 adds one more. In the grid reading P7 (UNTRACED) it is one function of place: which observers' readings, along the force at x with the platforms' across it, are laid as the one grid there, at a place x around which no division of the content into a smallest part 𝒞 and a rest that changes no value of f · dr around x exists; equivalently the energy factor e(x) of that family, the distance s(x) of the step's point amount, or which content the step's point amount represents. There D0-S's point amount (C5) gives it at every place of every arrangement, with R4 on every round one and law (T), and its rods jump across the surface of equal clock rate through every mountain-pass place: whether the rulers may do so is the requirement of continuity, the class (UNTRACED), not the author's words.
```

**K-25** (§7, the premise table, P15, and a row added).

Old:
```text
| P15 | `beta_family_unseen`: f · dr, the amounts and the closed surfaces do not see β | mathematics, Lean, kernel-checked | 3.6, section 6 |
```
New:
```text
| P15 | `beta_family_unseen`: the clock rate, W, Γ, the amounts and the readings through closed surfaces do not see β; the force reading does (1/β) | mathematics, Lean, kernel-checked | 3.6, section 6 |
| P17 | The family h_A: the clock rate, W, Γ, the force reading, the lines of force, the readings through closed surfaces, the amounts and the area element across the force do not see A | mathematics (`CHECK-RULERS-GENERAL-RULE` crgr2 (K2), (K3)); no Lean statement yet | 3.6, section 6 |
```

**K-26** (§6, the alarm check).

Old:
```text
It reads against msg_1560 and msg_1228 as far as they are read as saying that f · dr alone, with no statement of which observers' readings form one grid, gives the lengths across the force for every arrangement: the premise of that reading of the result is `beta_family_unseen` (Lean, mathematics on every h, A3 and law (T) through closed surfaces), and the premises of the stop are listed above, none an unreduced import.
```
New:
```text
It reads against msg_1560 and msg_1228 as far as they are read as saying that f · dr alone gives the rulers across the force at a given area element for every arrangement. The premises of that result: the clock step (DERIVED: the force reading g = C²|df|_h/f), law (T) through closed surfaces (DERIVED from H-P, HINT, and D12, OBSERVED; used only to say that h_A meets it whenever h does) and mathematics (`CHECK-RULERS-GENERAL-RULE` crgr2 (K2), (K3)); no IMPORT and no UNTRACED premise. `beta_family_unseen` does not carry it: the force reading at each place, which f · dr uses, removes the β-family (its conjunct (iv)). The premises of the stop in its grid form are listed above, none an unreduced import.
```

**K-27** (§7, "No watering down": RGR-2 and FDR-5 (i)).

Old:
```text
the units of the matching drop out, which is stronger than FDR-5's statement that they leave a function free.
```
New:
```text
the units of the matching drop out of every reading the step's point amount gives at the place (the bridge); for the lengths, FDR-5's statement that a function of place is left stands, read as the family of the grid (3.4), and the choice of one frame for every step is excluded (RGR-3; `CHECK-RULERS-GENERAL-RULE`, section 5).
```

Old:
```text
One statement on file is made narrower here, and it is said here: FDR-5 (i)'s "For N ≠ 1 the lengths differ" holds only with the ruler unconverted or as a change of family (RGR-3); as a change of units it is withdrawn by the mathematics of rgr1 (c), (d).
```
New:
```text
FDR-5 (i)'s "For N ≠ 1 the lengths differ" stands: it is a statement about the family laid as the grid (RGR-3), and no change of units removes it.
```

**K-28** (§8, the takeaway).

Old:
```text
a calculation that keeps one frame's ruler while converting the clock and the scale changes the lengths it gives (RGR-3), the step msg_543 names; and for every round arrangement the frame of the calculation, chosen by that conversion, gives every length (3.4 (ii)).
```
New:
```text
a calculation that lays one frame's family of observers as the grid at every place gives lengths that depend on that frame and fails R4 (RGR-3), the step msg_543 names; for every round arrangement the reference set at each place by the arrangement gives every length (3.4 (ii)); and for an arrangement that is not round the textbooks' field equations do not supply the lengths either: applied to arbitrary arrangements they hold only where the integral of f · dr between all objects is zero (the differences list, Part I), and with his one fixed number in every observer's law not even his time–time equation for empty space holds around a nonzero amount, for every arrangement and every rulers (Document 7, (3)).
```

**K-29** (§10, LC-1's Form).

Old:
```text
joinedRods (eK / N) n (joinedRods (N / f) n (joinedRods (eK / N) n ξ)) = joinedRods (eK / f) n ξ`, where the outer two factors are J written with `joinedRods` along n and the middle is h_N;
```
New:
```text
joinedRods (Real.sqrt (eK / N)) n (joinedRods (N / f) n (joinedRods (Real.sqrt (eK / N)) n ξ)) = joinedRods (eK / f) n ξ`, where the outer two factors are J = 1 + (e_K/N − 1) n nᵀ, which is `joinedRods` with the factor √(e_K/N) (`joinedRods Γ` is 1 + (Γ² − 1) n nᵀ; with the factor e_K/N the left side is 1 + (e_K⁴/(N²f²) − 1) n nᵀ and depends on N: the independent check's crgr1 (L1) to (L4)), and the middle is h_N;
```

**K-30** (§9, the gate, RGR-4's G3).

Old:
```text
| GENERAL in (i); (ii) every arrangement on which the split exists, no shape in the hypothesis; the round class as an instance |
```
New:
```text
| GENERAL in (i), on P7; (ii) every arrangement on which the split exists, with 𝒞 the smallest such part (the whole content with no rest gives item 1: `CHECK-RULERS-GENERAL-RULE` crgr1 (C7) to (C9)), no form of the content named in the hypothesis; the round class as an instance |
```

**K-31** (§11, the first sentence).

Old:
```text
The general answer you meant is on file, and it is one statement:
```
New:
```text
A general result on file answers it (which result you meant is yours to say), and it is one statement:
```

**K-32** (§11, the application).

Old:
```text
Applied to the point amount of each step, it answers the question: the frame in whose units the step's point amount is matched makes no difference. The step's point amount is a calculation done in the frame at its own infinite distance; carried into the frame of the calculation, clock, ruler and scale together, it gives the same clock, the same amounts and the same rulers at every place whichever frame it was matched in: that frame drops out like a middle runner in the relay. The difference our earlier derivation found between frames was exactly Schwarzschild's step in your words: the clock and the scale were updated to the new frame and the ruler was not. What the question was hiding is not a question of units: it is which frame of the calculation the rulers at each place belong to.
```
New:
```text
Applied to the point amount of each step, it answers the question in two parts. As units, the frame in whose units the step's point amount is matched makes no difference to anything the step gives at its place: carried into the frame of the calculation, clock, ruler and scale together, it gives the same clock, the same amounts and the same change of the rulers against every observer passing the place, whichever frame it was matched in; that frame drops out like a middle runner in the relay. That fixes no length between places. For the lengths, what our earlier derivation called the units is which observers' rulers are laid at each place, and there the choice is not free: one frame of the calculation for every step gives lengths that depend on that frame and misses R4's rulers of a round body, which is the mistake your words of 24 November name, not updating the rulers to the frame of the calculation at each place. So the reference of each step is set at each place by the arrangement, as R4 sets it at each sphere.
```

**K-33** (§11, what is not yet understood).

Old:
```text
What is not yet understood is the case where the rest of the arrangement changes f · dr around a place unequally from place to place: how the rulers there change.
```
New:
```text
For an arrangement that is not round, f · dr (the force and the own step at every place) gives the own lengths along the force and, with law (T), the areas of the surfaces of equal clock rate; what is not yet understood is how the rulers across the force divide those areas between directions, that is, what of the round point amount of each step is the arrangement's across the force. With the grid reading the earlier derivations used, the point amount made of the content inside the surface of equal clock rate through each place, at that surface's area radius, gives rulers at every place of every arrangement and R4 for every round one, but they jump across the surfaces of equal clock rate through the places between two least clock rates; whether rulers may jump there is not in your words (we had read "only" into your answer that the mathematics breaks down at the causal boundary of the frame of the calculation).
```

**K-34** (§3.4, RGR-4's class line: a word WORDS.md replaces).

Old:
```text
(no shape named in the hypothesis)
```
New:
```text
(no form of the content named in the hypothesis)
```

**K-35** (§6, the premises of the stop: the label of a value and continuity).

Old:
```text
a value and continuity on msg_1243 and msg_1223, HINT)
```
New:
```text
a value and continuity: the class, UNTRACED, an assistants' reading of msg_1243 and msg_1223)
```

---

## 11. Strengthenings and narrowings, named; doubts for the author; tokens; files

**Narrowings (instruction 9: each said here in so many words).**
1. RGR-2: "the units drop out" of the rulers, "the same reading at every place", narrowed to the bridge at the place (every h); it fixes no length between places. Why: the identities are pointwise; lengths enter only through P7, where N is the family (section 5).
2. RGR-1 part 2: lengths between two passing observers in the ratio of their energy factors, narrowed to their readings of a platform step (section 4).
3. RGR-4 (ii): the split restricted to the smallest part (section 6).
4. §3.6, §0 item 5, §6: `beta_family_unseen` cited for "f · dr does not see the lengths across the force", narrowed to what it carries (the clock data and the closed surfaces); the response of every clock to every element moved to RULERS_FROM_CYCLES Step 3.
5. §0 item 1, §2.2: Result C as an instance of RGR-1, narrowed to its clocks and amounts; its lengths keep their HINT premises.
6. §5: "his words carry" a value and continuity, narrowed to the class (UNTRACED).

**Strengthenings.**
1. The question as asked: on P7, one frame of the calculation for every step is excluded for every frame (it fails R4 on the round class, and as "whichever K" it makes own readings depend on K); the step's reference is set at each place by the arrangement (sections 5, 6). msg_543 bears through the choice of family.
2. What f · dr fixes for every arrangement, given the force reading at every place: the own lengths along the force and the own area every bundle of lines of force cuts from every surface of equal clock rate, not only the product of area and force over closed surfaces (crgr2 (K3)).
3. The stop is exact and smaller: the rulers across the force at a given area element (h_A, two functions of place), on premises with no IMPORT and no UNTRACED one; on P7, the stop rests only on the class's continuity, and D0-S's point amount gives rods everywhere without it.
4. FDR-5 (i)'s "For N ≠ 1 the lengths differ" restored (it was withdrawn as a change of units).

**Labels changed.** §5's rows "a value" and "continuity": from "his words carry it" to UNTRACED (the class). P15 narrowed; P17 added (mathematics). No result is weakened by a label.

**Doubts for the author, one at a time, each answerable by number.**
1. msg_1243: "Which surface is 'where the math breaks down'" — "The causal boudary of the frame of reference we're doing the calculations in." Does your answer mean that the mathematics breaks down only there, so that the rulers have a value and are continuous at every other place with a positive clock rate? If yes, continuity is carried by your words and the grid form's stop stands; if no, the point amount made of the content inside each surface of equal clock rate, at its area radius, gives the rulers of every arrangement, with jumps across the surfaces through the places between two least clock rates.
2. The author (7 December 2026, msg_1560): "Basically, you can always model a mass distribution as a point mass." The point amount of each step is round: the same in every direction across the force. Is its roundness across the force meant to be the arrangement's at the step? This is the one statement the mathematics on file leaves (section 7). (Asked as what his words mean, not as a law to adopt.)

**Tokens.** Not known exactly. Estimated about 0.32 million: about 0.26 million read (the four files and the script about 60 thousand; the instructions, WORDS and the author's messages about 35 thousand; BRIDGE_PROOF, RULERS_FROM_CYCLES, RULERS_BY_POINT_AMOUNTS at the parts named, RULERS_DERIVATION step 8, R4 about 60 thousand; Document 6 3.3 and NU-1, the differences list Part I, the Lean files at the lines named about 35 thousand; tool output the rest) and about 60 thousand written (this file, three scripts, reasoning).

**Files.** In `TR\docs\object-geometry\reviews\`:
- `CHECK-RULERS-GENERAL-RULE.md` (this file).
- `CHECK-RULERS-GENERAL-RULE_work\crgr1_recompute.py` and `crgr1_recompute_output.txt`: (A) RGR-2; (L) LC-1's Lean form; (B) RGR-3 and option (a); (C) RGR-4, RGR-5, the chain. 36 of 37 lines True; (L1) False as expected.
- `CHECK-RULERS-GENERAL-RULE_work\crgr2_check7.py` and `crgr2_check7_output.txt`: (G) the general rulers and df in a general grid; (K1) the β-family and the force reading; (K2) the family h_A; (K3) the readings through a piece of a surface of equal clock rate against its own area. 22 of 22 True.
- `CHECK-RULERS-GENERAL-RULE_work\crgr3_corrections_check.py` and `crgr3_corrections_check_output.txt`: every "Old:" text found exactly once at its turn; the derivation with every correction applied (scratch copy outside the repository) through `check_words.py` and `check_hedges.py`.
- `CHECK-RULERS-GENERAL-RULE_work\crgr_checkL_derivation.md`: `check_L.py`'s report on the derivation.

No other file was changed.
