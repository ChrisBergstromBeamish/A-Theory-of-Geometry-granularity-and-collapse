# DERIVE-PATHS-ODDS · `wf-born-rule`: all possible paths, Granularity's removal, and when every surviving option's odds are multiplied by one number, in the general case

**State:** DONE, Sunday 6 December 2026, 16:10 PST (by `date`); text written from 16:10 PST. THEORY_COMMON read; GR_PROMPT.md read. The author's four points of msg_1452 are each answered at the strength the mathematics carries (sections 3 to 6); what follows for list questions 13 and 1 and entry 2.1 is section 7; what each now waits on is section 8. Every load-bearing step is general (every finite set of options, every set of routes and every family of numbers they carry, every set removed, every metric and every rulers); its algebra is checked in exact arithmetic by `scripts\paths_odds_checks.py` (output beside it: 19 checks, FAILED: none). Eight Lean cards are proposed as statements only (section 12): 4 WRITE, 4 ONE-LINE, with the results on file each calls marked ALREADY. No Lean was written or compiled; no page, SPEC, register, library file, FROZEN file or Lean file was changed. Next: the independent check (T2), then the minimum-chain audit of the four WRITE cards.

**Brief:** DERIVE-PATHS-ODDS (template T1 of `specs\THEORY_STEP_BRIEFS.md`, its three standing additions included), on the author's msg_1452. **Read** (about 4 000 lines; large files by headings and the parts named): the brief; `THEORY_STEP_BRIEFS.md` whole; `PHYSICS_RULES.md`; `PREMISE_RULE.md` whole; `PROOF_GATE.md` whole; `THEORY_COMMON.md` whole; `GR_PROMPT.md` section 4; `WORDS.md`; `check_words.py`; the archive of msg_1452, msg_1453, msg_1382, msg_75, msg_546, msg_933; `COLLAPSE_LIST_FOR_THE_AUTHOR.md` (head, questions 1, 13, 20, part 2); the registry `THINGS_THAT_JUST_ARE.md` entries 2.1 and 2.2; AP1's checked result (`AP1_RESULT_FOR_CHRIS_v0.1.md` whole) and its check (`AP1_CHECK.md` sections 1 to 3.3); `ODDS_GENERAL.md` sections 0 to 4 and 6 to 13; `DERIVE-OPT.md` sections 0 to 4.1 and the lines on FILTER-ODDS; `MOMENTUM_GENERAL.md` by its premise and card lines; the collapse-from-observation `README.md` Parts 1 to 5 and `WHOLE_TURN.md` by its premise lines; the Lean `DefinedOptions.lean` lines 1 to 229, `OddsJoin.lean` lines 1 to 270, `TripsMath.lean` lines 255 to 325; the register rows R026, R028, R029, R031, R036, R044, R227, R324; `LEDGER_COLLAPSE.md` rows C11, C12; `CENTRAL_INSIGHTS_v0.7.md` by its odds lines.

**What this file is.** A working derivation (not a page). The author's words are HINTS: they say where to look, and none carries a step. Nothing below is approximated. No number enters a load-bearing step except labels, numbers the mathematics produces, and numbers inside a transitive argument that needs them (PROOF_GATE G3), each marked where it stands. The author's own numbers (one half, twice) are his setup, stated in his words and then read as one substitution into the general result (5.3).

---

## 0. The question, in the author's words

**List question 13** (`library\COLLAPSE_LIST_FOR_THE_AUTHOR.md`), CHANCE-LOCAL: "the odds of an option read only what is at that option" (register R028: "the chance of an outcome is one function h of its part's share alone, for every wave, cut and filter"). With entry 2.1 it gives ChanceMerge (list question 1) in one line.

**His answer, word for word** (6 December 2026, msg_1452, archived as `chris_words\msg_1452_2026-12-06_q13_odds_all_paths_granularity_removes_half_double_odds.txt`; HINT):

> The author (6 December 2026, msg_1452), to "Entry 2.1 ("the odds add to one"), applied to every way of cutting a wave into parts.": "Yeah, I don't think we need to answer it. My but feeling here is that we should wait."

> The author (6 December 2026, msg_1452), to the question: "Here's the best way to think about it. Normally, the odds add up to one. Not, let's assume granularity removes 1/2 the options. In order to make the options add up to one again, we need to scale the odds and double the probability of all existing options."

> The author (6 December 2026, msg_1452): "My gut feeling here is that this naturally follows from "An particle takes all possible paths". If 1/2 the paths are removed, then there's a 2x chance we'll see the particle in the remaining paths."

> The author (6 December 2026, msg_1452): "There is a slight wrinkle. We should look into how a particle takes all possible paths.  My gut feeling here is that it doesn't take all possible paths equally. So, we need to do two things."

> The author (6 December 2026, msg_1452): "1. See if the particles takes all possible paths equally, and then 2. See what the results would look like if granularity removes paths. 3. Then we'll know if we can just double all the odds. My intuition here is that we can. 4. Also, remember that curved space --> the particle spends more time in the curved space because there is more space there."

**His earlier words that set where to look** (HINT):

- The author (13 November 2026, msg_75): "It's not going to be derived. Instead, it will be anchored on observations and it can be used to help contruct Geometry, Granularity and Collapse." (all possible paths is an anchor on observations, not derived).
- The author (13 November 2026, msg_55): "Collapse is more like a dice roll, do be honest. Geometry weights the dice, and granularity removes some values from the dice (it's a weighted (from geometry( dice with 100 sides, but it's missing 2,6,7 and several other sides because granularity took them). Collapse rolls the dice."
- The author (30 November 2026, msg_935): "Let's define what the collapse is. A particle takes all possible paths. I think when we work out what actually happens, and how granularity elliminated options, then we'll show that it follows that nothing can possibly be lost."
- The author (30 November 2026, msg_933), on the odds adding to one: "They sum up because we know the collapse if going to happen. The odd some something happenning is 1 by definition."
- The author (6 December 2026, msg_1447), on CHANCE-LOCAL, as the list quotes him: "It's a property of collapse, and we haven't audited collapse yet".

**His setup, unchanged.** The odds add to one. Granularity removes some options. The odds of the options that are left are scaled so that they add to one again. The question is whether every option that is left has its odds multiplied by one and the same number (in his case, two), whether that follows from the particle taking all possible paths, whether the particle takes its paths equally, and how curved space (more space, so more time spent there) enters.

**Set aside by his word** (msg_1452): entry 2.1 applied to every way of cutting a wave into parts. It is not a premise anywhere below. Entry 2.1 is used only as it stands: the collapse occurs, so the odds of the options of one event (after Granularity's filter) add to one. (The registry's entry 2.1 is worded "the collapse itself ... the collapse obeys conservation ... how the collapse works is out of scope"; the list reads its first clause, that the collapse occurs, as "the odds add to one", with the author's msg_933. That reading is the one used here.)

**Settled, cited, never asked again** (THEORY_COMMON 2a): the odds of the Collapse follow the curvature; the higher the curvature, the more likely the collapse (`odds_eq_share_of_physical_volume`, `curved_odds_strictMono`, and their general forms in `ODDS_GENERAL.md`, C1-G and C2-G). **Out of scope** (registry 2.1, msg_955): which option the Collapse draws, and how. Nothing below says either; it says only what is needed of the odds.

---

## 1. The results in brief

| His point | What the mathematics shows, in the general case | Strength | Section |
|---|---|---|---|
| 1. Does a particle take all paths equally? | The anchor fixes the form (every opened route adds a number with a size and a phase; the numbers are added; the odds come from pairs of routes only). It does not fix the size each route's number has: that is the measure, which AP1 lists as not carried. The Geometry on file supplies amounts a size could be tied to (physical volume, own time along a path) and ties only the phase to own time (PAP1-8); nothing on file ties the size. So "equally" has three readings (per route, per unit of physical volume, per unit of own time), none derived. The odds of an option read its routes only through their sum, so route sizes cannot be read from the odds of the options alone ((5.3) of AP1, on M20) [Fix C3]; on ROUTE-INDEP with one conversion from amounts to arrivals in every setting they can, by single-route openings, or on ROUTE-INDEP and ODDS-SHARE by paired openings to different places [Fix C4]. | Not yet understood; decided by an observation (single-route openings on ROUTE-INDEP with one conversion, or paired openings to different places on ROUTE-INDEP and ODDS-SHARE [Fix C4]) or by a derivation of the measure, neither on file | 3 |
| 2. The odds after Granularity removes paths | Result A (mathematics): after any removal, "every kept option multiplied by one number" holds exactly when the kept options keep the ratios of their odds; adding to one alone does not give it, for every set of options and every kept set with more than one option. Result B (on the anchor's sum and the odds as shares of the amounts at the options): removing whole options keeps every kept amount, so the odds of the kept options are the earlier odds divided by the kept share, for every set of routes, every size and phase; removing some routes of an option that stays changes that option's amount by the removed routes and by every cross term with them, and then there is no common number for a whole general class (B2), which holds an option that goes from zero odds to positive odds; the observed dark fringe (provisional) is of the kind in which an option's odds rise when a route into it is removed; zero becoming positive is that kind's extreme member on the anchor's sum with the square (no measured value on file) [Fix C15]. Result C (Granularity as the self-interference of trips, on file as TRIP-1): its removal is a removal of whole options that keeps every passing option's number up to one common factor, on EXIST-READING with AVG-AMOUNT, in the limit of many trips, whatever the pace of each option's trips [Fix C5], and in the limit of many trips on the plain sums when every passing option makes the same number of trips. | A, B: mathematics (B read as odds on the labelled premises); C: derived on TRIP-PHASE, ROUTE-TURN and EXIST-READING (UNTRACED) | 4 |
| 3. Can we just double all the odds? | Yes, exactly when what is at every kept option is unchanged up to one common factor; in particular always when Granularity removes whole options, which is what Granularity's verdict removes on file (GRAN-OUTCOME: an outcome, never a bare label or a set of places). This holds whatever the sizes of the paths, so the wrinkle of point 1 does not touch it. The number is 1/(1 − ρ), ρ the odds the removed options carried: in his setup, 2 exactly when the removed options carried half the odds; "half the options by number" gives 2 for every choice of the half exactly when all options are equally likely (A3). No: when what is removed is some of the routes into an option that stays and its amount changes while another option with positive odds loses no route (B2), with or without cross terms. [Fix C1] | Derived on named premises (ODDS-SHARE per event, AMOUNT-LOCAL, GRAN-OUTCOME, entry 2.1 per event); its failure for partial removals is a general counterexample class | 5 |
| 4. Curved space: more space, more time spent | The physical volume sets the size of the common number (removing options where the physical volume is larger frees more odds), never whether it is common, for every metric. "More space, more own time" is derived along a crossing at one local speed (own time = physical length / local speed). A time spent depends on whose clock reads it: on one observer's clock each option's time carries one more factor 1/f than on its own clock, and the two readings give the same odds exactly when every occupied option has one clock rate (D-1); the observer drops out of either. Equal own time per unit of physical volume gives the odds as the share of physical volume (C2-G), so higher curvature, higher odds (C1-G). The phases of routes through regions of different clock rate differ by the own times along them (PAP1-8), which moves which partial removals keep the common number. On the plain trip sums with every option's trips taken in one A-time, the slower clock makes fewer trips and its odds drop by f², which reads against the settled entry: with the amounts before the trips p_o w_o and w = 1/f (SA-4's form), the plain-sum odds are the shares of p_o f_o: at every pair of options with equal p and different clock rates the settled order is reversed, not only lowered (check 6.4: 209 pairs) [Fix C7]; listed as an alarm, on UNTRACED premises (ODDS-SHARE with the amount |B_o|² and the amounts before the trips as the shares of physical volume among them) [Fix C7], deciding nothing; on EXIST-READING the trip numbers do not enter. | Derived (D1, D3 step, D-1, D-2); the time-share reading and EQUAL-DWELL UNTRACED; the trip-number reading an alarm | 6 |
| 5. CHANCE-LOCAL, ChanceMerge, entry 2.1 | His doubling is exactly CHANCE-LOCAL's "filter" clause (Result A). That clause, read as the doubling, now follows for Granularity's filter from CHANCE-LOCAL's per-event clause with h = id (C5: on entry 2.1 on every cut, set aside by msg_1452, or on FAMILY-RICH with entry 2.1 per event; that is, on question 1's premises) and GRAN-OUTCOME, and, read on the routes, with AMOUNT-LOCAL (B1) [Fix C12], so question 13 is narrowed to the per-event clause: at every event, the odds are one function of each option's share of the summed amounts. The paths add that what is at an option is the sum of its routes, never its routes one by one (the observed dark fringe excludes the reading by routes). The doubling does not reach a coarser cut, so ChanceMerge still waits: on entry 2.1 on every cut (which he set aside), or on C5's mathematics read with entry 2.1 per event and FAMILY-RICH (UNTRACED). Entry 2.1 is used per event only, and alone it does not give the doubling (A2). | Filter clause: derived on named premises; per-event clause: not yet understood; ChanceMerge: not yet understood without the set-aside premise | 7, 8 |

Proofs reported under the gate (G8): proposed cards N = 8 general statements (4 WRITE, 4 ONE-LINE), S = 0, W = 0, T = 1 (the toy calculation of 4.5, listed to the author). One substitution of the author's own numbers (his setup, 5.3), on which no result rests.

---

## 2. The objects and the class

- **Options.** A finite set Ω (every finite set). An option is one label of the Collapse's event with its outcome (`DERIVE-OPT.md` D-2: "a label with its outcome"). Granularity's verdict reads a state on a block, so what it can remove is an outcome, never a bare label and never a set of places (`DERIVE-OPT.md` 2.2, from the types of the objects on file): GRAN-OUTCOME.
- **Routes.** A set Γ of routes (AP1's opened routes; the anchor carries opened routes only, AP1 RAP1-1) with an end map e : Γ → Ω, "Many different routes may have the same ends." (`Routes.options`, `DefinedOptions.lean` line 47). The routes of option o: Γ_o = e⁻¹(o). Every statement below holds for every finite Γ; for a family with a measure μ on the routes, the same statements hold for every μ for which each sum below exists (each step uses only sums over the fibres Γ_o, which are integrals over Γ_o for a measure).
- **The numbers the routes add** (the anchor, AP1 (5.1)): a : Γ → ℂ, a_γ = b_γ e^{iφ_γ}, b_γ ≥ 0 the size and φ_γ the phase.
- **What is at an option.** For a set U ⊆ Γ of open routes, the amount at option o, q_o(U ∩ Γ_o) ≥ 0, a function of the option's own open routes only (AMOUNT-LOCAL, section 9). The anchor's sum followed by the square (PAP1-1 with PAP1-13, IMPORT; AP1: "an IMPORT candidate for a separate observational anchor"): q_o(S) = |Σ_{γ∈S} a_γ|², the squared size of the summed number A_U(o) = Σ_{γ∈U∩Γ_o} a_γ (pairs of routes only: q_o(S) = Σ_{γ,γ′∈S} a_γ ā_γ′). PAIRS-ONLY carries the general pair form below; this is its rank-one member. [Fix C2] The general form with pairs only: q_o(S) = Σ_{γ,γ′∈S} K_o(γ, γ′), K_o Hermitian with nonnegative values on every S. The form with no cross terms: q_o(S) = Σ_{γ∈S} m_γ, m ≥ 0 (DERIVE-OPT's pass shares, section 3 there). On the Collapse's side, the amount at o is the action of the part there, Σ_j |b_j|² (GRN-2; `action`, `Basic.lean`), and a bin with one coefficient A(o) carries the action |A(o)|² (`bin_of_action`, DERIVE-OPT section 0 item 8): with PART-SUM (the part at o is the summed number of its routes) the two agree.
- **The odds of one event** (ODDS-SHARE, section 9): P(o) = q_o/Z, Z = Σ_{o′} q_{o′} > 0. On file this is the Collapse's odds as COL-7 (a) defines them, odds(o) = h(share of o), with h = id from C5 of `ODDS_GENERAL.md` (on CHANCE-LOCAL's form and SUM-ONE); in AP1 it is the square candidate PAP1-13 (IMPORT). Result A below does not use it.
- **A removal.** A set R ⊆ Γ of removed routes. After it, q^R_o = q_o((Γ \ R) ∩ Γ_o), Z_R = Σ_o q^R_o > 0, and P_R(o) = q^R_o/Z_R. **A removal of whole options** is R = ∪_{o∉K} Γ_o for a kept set K ⊆ Ω: every route of every removed option, and no route of a kept one.
- **The physical volume** (`ODDS_GENERAL.md` 2.1): vol_i = √det γ_i · v0_i = own_i · w_i · v0_i (VOL-SPLIT, every metric γ and every rulers h), w_i = √det h_i the local factor; on SA-4's form w = 1/f. **The clock rate** f at a place: dτ = f dt (DEFINITION, Geometry ten lines 0.8), f read relative to one named observer A.
- **"Every kept option's odds multiplied by one number"** (the author's "double the probability of all existing options", in general): there are a kept set K with S_K := Σ_{o∈K} P(o) > 0 and P_R(o) = P(o)/S_K for o ∈ K, P_R(o) = 0 for o ∉ K. Written RESCALE(K). Its number is 1/S_K = 1/(1 − ρ), ρ = Σ_{o∉K} P(o) the odds the removed options carried.

---

## 3. Step 1: does a particle take all possible paths equally?

### 3.1 What the anchor fixes, and what it leaves free

The anchor, at its checked labels (AP1, `AP1_RESULT_FOR_CHRIS_v0.1.md` and `AP1_CHECK.md` 2 and 3.3): "every route that an experiment opens adds to the outcome; two routes differ by a phase; and the odds come from pairs of routes only, with no term from three routes at once." Written out, A_η = Σ_j a_{ηj}, a_{ηj} = b_{ηj} e^{iφ_{ηj}}, b_{ηj} ≥ 0 (AP1 (5.1); PAP1-1, IMPORT with OQ1 to OQ4 OBSERVED at the level of the quotations, provisional). What it leaves free, in AP1's words: "paths beyond the routes that an experiment opens, an action, a way of [measuring] the paths, an infinite sum, and any path inside an internal dimension" [Fix C17]; L1's additions "a real action functional; identification of phase with action divided by ℏ; a path measure; and a prescription making the integral exist" are compared, never used.

So the anchor fixes the **form** (sizes and phases, added per option, pairs only) and leaves free the **size each route carries**, b_γ: that is the measure. "Equally", in the anchor's own terms, would be b_γ the same number for every route, and nothing in the anchor says so or says otherwise.

### 3.2 What the Geometry on file fixes

The Geometry gives amounts attached to places and to paths: the physical volume of a region (√det γ · v0, every metric), the clock rate f at a place, the own time along a path, τ[γ] = ∫_γ f dt (the clock rate's definition; f from the integral of f · dr along the path, `clock_eq_exp_neg_fdr_integral_path`), and the rulers h. AP1 found one constraint the paths give the Geometry: "a clock [read] along each path" (PAP1-8, UNTRACED), σ[γ] = ∫_γ η, with the phase between two routes Δφ₁₂ = ω_n(σ[γ₁] − σ[γ₂]) (AP1 (6.3)); WHOLE_TURN's TRIP-PHASE ties one trip's phase to its action, e^{iA/s} (UNTRACED). Both tie the **phase** of a route to a clock along it. Nothing on file ties the **size** b_γ to any amount of the Geometry (searched: section 19).

### 3.3 The readings of "equally"

| Reading | b_γ² proportional to | What it gives in curved space | Label |
|---|---|---|---|
| E-ROUTE | one number for every opened route | blind to curvature | UNTRACED (the textbook's equal size per unit of its path measure is IMPORT, law L1, and needs the measure that is not carried) |
| E-VOL | the physical volume the route stands for | more where w = √det h is larger (more curvature on SA-4's form, w = 1/f) | UNTRACED; on routes that end at distinct options it is P-AA-SAMPLE's form (`ODDS_GENERAL.md` C2-G) |
| E-OWN | the own time along the route | more where the route spends more own time (6.2) | UNTRACED |

**Theorem S1 (the readings differ exactly where their amounts are not in one ratio).** For every finite set of routes ending at distinct options, and every two families of positive amounts m, m′ on them, the odds b² ∝ m and b² ∝ m′ agree at every option exactly when m′_γ/m_γ is one number on every route with m_γ > 0. *Proof:* `div_sum_eq_div_sum_iff` (M3 of `ODDS_GENERAL.md` 9.1; on file as `share_eq_share_iff`, `OddsJoin.lean`): two families of shares agree exactly when one family is a positive multiple of the other. ∎ So E-VOL and E-ROUTE agree exactly where the physical volume per route is one number (flat space, or a region where w does not change), and E-VOL and E-OWN agree exactly where the own time per unit of physical volume is one number (EQUAL-DWELL, 6.2).

### 3.4 What an observation can decide

- **The odds of the options read the routes only through their sums.** For two routes to the same option, a_j ↦ a_j + c, a_k ↦ a_k − c leaves every summed number unchanged (AP1 (5.3), RAP1-1: "outcome observations cannot distinguish these decompositions without additional independently tested structure"). So, on M20 (every outcome depends on the contributions only through their sum; IMPORT, of the kind of law L2; AP1's law 17), no observation of the options' odds, with all routes open, fixes the sizes route by route. [Fix C3]
- **On ROUTE-INDEP with one conversion they are fixed by single-route openings; on ROUTE-INDEP and ODDS-SHARE, by paired openings to different places.** [Fix C4] If each route adds the same number whichever other routes are open (ROUTE-INDEP, law 18's first half, UNTRACED with an IMPORT part), then the amount at an option with only route γ open is |a_γ|² = b_γ². On ROUTE-INDEP with law 18's second half (one conversion from amounts to arrivals in every setting; UNTRACED with an IMPORT part; AP1: "the same conversion turns sums into chances"), the relative frequencies of arrival with each route open alone, at matched exposure, give b_γ²/b_γ′² (AP1's test T1 asks for "exposure information, detector response"). Without that conversion, with ODDS-SHARE per event, one route open gives its option the odds 1 whatever its size (check R-1). For two routes that end at different options, opening the two together and no other gives b_γ²/b_γ′² on ROUTE-INDEP and ODDS-SHARE alone (R-1). [Fix C4] The rows on file (A08 electrons, A10 neutrons, A11 atoms) were read at the abstract level; no measured value is on file.

**Result of step 1.** Whether a particle takes all possible paths equally is **not yet understood**: the anchor and the three objects on file leave the size each path carries free. What would decide it is the observation of single-route openings at matched exposure, on ROUTE-INDEP with one conversion from amounts to arrivals in every setting, or of paired openings to different places, on ROUTE-INDEP and ODDS-SHARE [Fix C4]; or a derivation of the measure from the three objects, which is not on file. His gut feeling (it does not take them equally) is neither carried nor ruled out by anything on file. What is shown: the answer does not change whether the odds of the kept options are multiplied by one number when Granularity removes whole options (5.1, B1 holds for every size); it changes only how large that number is when the removed options are named by their number (A3).

---

## 4. Step 2: the odds after Granularity removes paths

### 4.1 Result A: one common number exactly when the ratios are kept (mathematics)

**Theorem A.** For every finite Ω, every P ≥ 0 with Σ P = 1, every K ⊆ Ω with S_K > 0, and every Q ≥ 0 with Q = 0 off K and Σ_{o∈K} Q(o) = 1:

  Q(o) = P(o)/S_K for every o ∈ K  ⟺  Q(x)·P(y) = Q(y)·P(x) for every x, y ∈ K.

*Proof.* (⟹) Substitute. (⟸) S_K > 0 gives y₀ ∈ K with P(y₀) > 0. For every x ∈ K, Q(x) = c·P(x) with c = Q(y₀)/P(y₀) (this includes Q(x) = 0 where P(x) = 0). Add over K: 1 = c·S_K, so c = 1/S_K. ∎

**Corollary A1 (the number).** The common number is 1/S_K = 1/(1 − ρ), ρ = Σ_{o∉K} P(o).

**Corollary A2 (adding to one does not give it).** For every finite Ω, every P and every K with S_K > 0 that holds more than one option, there is a Q ≥ 0, zero off K, adding to one on K, with Q ≠ P/S_K. *Proof.* If P/S_K is not one at a single option, take Q one at any x ∈ K and zero elsewhere; if P/S_K is one at a single option x, take Q one at some y ∈ K, y ≠ x. ∎ This is a general counterexample (PROOF_GATE 5a): the whole class of (Ω, P, K) with more than one kept option. So entry 2.1 (the odds after the removal add to one) does not by itself say how the freed odds go; one common number needs the ratios of the kept options kept.

**Corollary A3 (removal by number, and "equally").** For every finite Ω with n ≥ 2 options and every m with 1 ≤ m ≤ n − 1: every set of m options carries the same total of P exactly when every option has the same odds (then the total is m/n and the common number n/(n − m)). *Proof.* (⟸) Substitute. (⟹) For x ≠ y, take any set T of m − 1 options outside {x, y} (there is one: m − 1 ≤ n − 2); T ∪ {x} and T ∪ {y} have the same total, so P(x) = P(y). ∎ (The numbers m − 1 and n − 2 sit inside this transitive argument only, which needs them: PROOF_GATE G3.)

Checks: A-1 (400 sampled members, exact), A-2, A-3 (exhaustive for n = 2 to 6, values 0 to 3: 25 473 pairs) in `scripts\paths_odds_checks_output.txt`.

### 4.2 Result B: removing routes, with the odds as shares of the amounts at the options

On ODDS-SHARE (P = q/Z per event) and AMOUNT-LOCAL (q_o reads only option o's own open routes):

**Theorem B (the condition at full strength).** For every Ω, Γ, e, every family of amounts (q_o) and every removal R with Z, Z_R > 0, and every K ⊆ Ω with S_K > 0:

  RESCALE(K) ⟺ there is λ > 0 with q^R_o = λ·q_o for every o ∈ K and q^R_o = 0 for every o ∉ K,

and then λ = Z_R/(Z·S_K). *Proof.* Theorem A with Q = P_R: the ratios P_R(x)/P_R(y) = q^R_x/q^R_y are P(x)/P(y) = q_x/q_y on K exactly when q^R = λ q on K for one λ > 0 (`div_sum_eq_div_sum_iff`), and P_R = 0 off K exactly when q^R = 0 off K. ∎

**B1 (whole options: always).** If R = ∪_{o∉K} Γ_o, then q^R_o = q_o for every o ∈ K (the open routes of a kept option are all of its routes, so AMOUNT-LOCAL gives the same amount) and q^R_o = q_o(∅) = 0 off K (an option with no open route has amount zero: EMPTY-ZERO, which every form of section 2 gives). So λ = 1 and RESCALE(K) holds with the number 1/S_K: for every set of routes, every size and every phase of the numbers they carry, every form of the amounts (with or without cross terms), every measure on the routes, every kept set. Check B-1 (600 sampled arrangements, Gaussian rationals, exact).

**B2 (some routes of an option that stays: a general counterexample class).** Let o₁ ≠ o₂ be options such that o₂ loses no route and q_{o₂} > 0, and o₁ keeps q^R_{o₁} > 0 with q^R_{o₁} ≠ q_{o₁}. Then RESCALE(K) fails for every K. *Proof.* Suppose RESCALE(K). P_R(o₂) = q_{o₂}/Z_R > 0, so o₂ ∈ K and q_{o₂}/Z_R = q_{o₂}/(Z S_K): λ = Z_R/(Z S_K) = 1. P_R(o₁) > 0, so o₁ ∈ K and q^R_{o₁} = λ q_{o₁} = q_{o₁}, against the hypothesis. ∎ The class: every number of options, every set of routes, every form of the amounts, every removal with these two options in it; it is a whole class, not one case (PROOF_GATE 5a). Check B-2 (300 sampled members, every K tried, exact).

**B3 (what the cross terms do).** On the anchor's sum followed by the square (PAP1-1 with PAP1-13, IMPORT) [Fix C2], q_o(S) = Σ_{γ,γ′∈S} a_γ ā_γ′, and the amount a removal takes from option o is every diagonal term b_γ² of a removed route and every cross term a_γ ā_γ′ with at least one removed route (check B-0b, symbolic); with r(o) = Σ_{γ∈R∩Γ_o} a_γ, q^R_o = |A(o) − r(o)|² = q_o − 2 Re(r(o) Ā(o)) + |r(o)|² (check B-0). Two consequences, each for every arrangement:

- **Without cross terms the kept share of an option lies between 0 and 1** (q_o(S) = Σ_{γ∈S} m_γ: q^R_o/q_o ∈ [0, 1]; check B-3a). This is DERIVE-OPT's pass share g_B ∈ [0, 1], and there the condition of Theorem B is on file: RESCALE holds exactly when every kept region has one pass share (`region_odds_agree_iff`, `removed_yet_agree`, DERIVE-OPT section 3).
- **With cross terms it can exceed 1, and an option can go from zero to positive odds.** If A(o₁) = 0 while some routes of o₁ carry nonzero numbers (their sum cancels), then removing a set of its routes whose sum r(o₁) ≠ 0 gives q^R_{o₁} = |r(o₁)|² > 0 = q_{o₁}. No common number turns zero into a positive odds. This zero-to-positive member is a subclass of B2; the observed dark fringe (provisional) is of the kind in which an option's odds rise when a route into it is removed; zero becoming positive is that kind's extreme member on the anchor's sum with the square (no measured value on file). [Fix C15] Its observed kind: a place where fewer particles arrive with every route open than with one route open alone (`DarkFringe`, OBSERVED, provisional, `Anchor.lean`; AP1's OQ1 and OQ4, rows A08, A10, A11 read at the abstract level; no measured value on file). Check B-3b.

The rise holds for every positive pair form with a negative cross term (a rank-2 form gives the kept share 5/2, check B-3c). Among positive pair forms, an exact zero with a nonzero route needs rank one, the square (K₁₁ + K₂₂ + 2 Re K₁₂ ≥ (√K₁₁ − √K₂₂)², check B-3d); so the zero-to-positive member rests on the square, PAP1-13. [Fix C2]

**B4 (no cross terms within an option: always).** If every option has at most one route, every removal is a removal of whole options, and B1 applies. So the common number can fail only where two or more routes end at one option; there it fails with or without cross terms (B2's class holds every form of the amounts; with cross terms the change has either sign, B3). [Fix C1]

### 4.3 The same, from the shares of physical volume on file

On the odds' form on file, odds_i = p_i w_i / Σ_j p_j w_j (`odds_eq_share_of_physical_volume`; C2-G on P-AA-SAMPLE, or on REGION-ACTION with C5's premises), Granularity's filter enters as the restricted share, odds_i = [passes i] p_i w_i / Σ_j [passes j] p_j w_j (`filtered_odds`, on REGION-ACTION and the three chance premises, all UNTRACED). This is B1 with q_i = p_i w_i: the filter keeps the wave's part at every passing option (`filteredBin`: "This operation filters labels, not the selected wave."), so RESCALE(K) holds with K the passing options and the number Σ_j p_j w_j / Σ_{j∈K} p_j w_j. The same holds on the whole metric (C2-G): the number is the total physical volume over the kept physical volume (check D-3).

### 4.4 Result C: Granularity as the self-interference of trips

On file (`WHOLE_TURN.md`, TRIP-1, Lean `TripsMath.lean`, `TripsWholeTurn.lean`): a wave's routes include its trips round its internal turn (ROUTE-TURN, UNTRACED); one trip multiplies its number by e^{2πix}, x = J/s, the same every trip and with no loss (TRIP-PHASE, UNTRACED); the sum over the first N trips is T(x, N) = Σ_{n<N} e^{2πinx}. Proved there (mathematics): T(x, N) = N when x is a whole number (`tripAvg_of_int`; check C-1a), and |T(x, N)| ≤ 1/|sin(πx)| for every N otherwise (`norm_tripSum_le`; check C-1b, a numerical check at 60 digits); the averages T(x, N)/N tend to 1 or 0 in the two cases (`tendsto_tripAvg`). The wave the trips leave exists exactly when x is whole, on EXIST-READING (the average has a nonzero limit; UNTRACED; its form is AP1's PAP1-10) (`wave_exists_iff_wholeTurn`).

Let each option o of a finite Ω carry a number b_o ∈ ℂ, a turn x_o and a number of trips N_o ≥ 1 before the event; its number after the trips is B_o = b_o T(x_o, N_o). Π = {o : x_o whole} (the options that pass the whole-turn test, `wholeTurn_iff`). The trips of one option all end at that option, so no cross term joins two options. With odds as shares of |B_o|² (ODDS-SHARE):

- **C1 (the passing options).** B_o = N_o b_o for o ∈ Π; |B_o| ≤ |b_o|/|sin(πx_o)| otherwise.
- **C2 (one number of trips for every passing option).** If N_o = N for every o ∈ Π, then for every N the ratios of the passing options' odds are |b_o|²/|b_o′|², the ratios before the trips (check C-2); and as N grows without bound, P^N(o) → P(o)/S_Π for o ∈ Π and P^N(o) → 0 otherwise, whenever S_Π > 0. *Proof.* Z^N = N² S_Π Z + M_N with 0 ≤ M_N ≤ M = Σ_{o∉Π} |b_o|²/sin²(πx_o) (finite: Ω is finite); divide (checks C-2b, C-2c). ∎ So Granularity's removal by self-interference is B1's removal of whole options with λ = 1, in the limit.
- **C3 (on EXIST-READING with AVG-AMOUNT, in the limit of many trips, whatever the pace of each option's trips).** With each option's number read as its average, and the amount that enters the odds read as the squared limit of that average (AVG-AMOUNT: UNTRACED, new; EXIST-READING says when the wave exists, not what amount enters the odds) [Fix C5], B_o/N_o → b_o [o ∈ Π] as every N_o grows without bound, each at its own pace (`tendsto_tripAvg`), so the odds tend to P(o)[o ∈ Π]/S_Π: RESCALE(Π) whatever the trip numbers.
- **C4 (plain sums, each option its own number of trips).** For o, o′ ∈ Π: P^N(o)/P^N(o′) = (N_o/N_o′)² · P(o)/P(o′) (check C-4). The kept odds are the earlier odds reweighted by the squared numbers of trips: RESCALE holds exactly when the occupied passing options make one number of trips.

**Result of step 2.** The odds of the kept options after any removal are their shares of the kept amounts (on ODDS-SHARE); they are the earlier odds multiplied by one number exactly when every kept amount is multiplied by one number (Theorem B, at full strength). Whole options removed: always (B1, every size and phase, every measure). Some routes of an option that stays: in general not (B2), and with cross terms an option can rise from zero. Granularity's removal on file is of the first kind (GRAN-OUTCOME; and C2, C3 for its self-interference construction).

### 4.5 TOY CALCULATION (not load bearing)

This is a toy calculation to help explain the general counterexample above (B2, its dark-fringe subclass). It is not load bearing and is not required for the proof. It is not computed at full precision by any rounding: every value is an exact fraction (msg_1450's note does not apply; nothing is rounded).

Two options. Option o₁ is reached by two routes carrying 1 and −1; option o₂ by one route carrying 1. Before: amounts q_{o₁} = |1 − 1|² = 0, q_{o₂} = 1; odds (0, 1). Remove the route carrying −1. After: amounts (1, 1); odds (1/2, 1/2). A common number would have left o₁ at 0. (Script: the block TOY.)

---

## 5. Step 3: when "double all the odds" holds

### 5.1 The condition, at full strength

On ODDS-SHARE: the odds of every kept option are its earlier odds times one number (RESCALE(K)) **exactly when** the amount at every kept option is its earlier amount times one positive number and every removed option's amount is zero (Theorem B). Without ODDS-SHARE, in the odds themselves: exactly when the removal keeps the ratios of the kept options' odds (Theorem A); entry 2.1 alone (adding to one) does not give it (A2).

**It holds** for every removal of whole options (B1): every set of routes and every size and phase they carry, every form of the amounts, every measure on the routes, every number of options, every kept set. It needs ODDS-SHARE for the event before and after the removal and AMOUNT-LOCAL (the routes of a kept option, and so its amount, are not changed by the removal of other options: ROUTE-INDEP with M20). Granularity's verdict removes outcomes (GRAN-OUTCOME), so its filter is of this kind; this is `filtered_odds` on file (4.3), now with the paths under it.

**It fails** for the whole class B2: some route of an option that stays is removed, another option keeps all its routes, and the first option's amount changes. With cross terms the change has either sign, and an option with zero odds can get positive odds (B3).

**It does not depend on step 1.** B1 holds for every size b_γ, so whether the particle takes its paths equally does not decide whether the odds of the kept options are multiplied by one number. It decides only the size of the number when the removed options are named by their number (5.3).

### 5.2 Where the premise sits

His sentence "In order to make the options add up to one again, we need to scale the odds and double the probability of all existing options" holds in its first half on entry 2.1 per event (the kept odds add to one). Its second half, one number for every kept option, is not given by adding to one (A2); it is given by the ratios being kept (A), which on the paths is AMOUNT-LOCAL with ODDS-SHARE for a removal of whole options (B1). So the doubling rests on AMOUNT-LOCAL and ODDS-SHARE, each named in section 9; it is not given by entry 2.1, and it is not given by "a particle takes all possible paths" alone (the anchor's sum gives B2's counterexamples as readily as B1's cases).

### 5.3 His setup, as one substitution (no result rests on it)

His setup: Granularity removes half the options, and the odds of every option that is left double. In A1, the number is 1/(1 − ρ); it is 2 exactly when ρ = 1/2, that is, when the removed options carried half the odds. "Half the options by number" carries half the odds for every choice of the half exactly when every option has the same odds (A3, with m = n/2 for an even n). So "double" is right for his removal whenever the removed options held half the odds; when the options do not have equal odds, removing half of them by number multiplies every kept option by one number still (B1), and that number is 1/(1 − ρ), not 2. His "If 1/2 the paths are removed, then there's a 2x chance we'll see the particle in the remaining paths" holds in this form when the paths are the options in which the particle is seen (each path its own option: B4); when several paths end at one option and some of them are removed, B2 applies.

---

## 6. Step 4: curved space (more space there, so more time spent there)

### 6.1 The physical volume sets the size of the number, never whether it is one number

**D1.** On the odds as shares of physical volume on the whole metric (C2-G: P_i = √det γ_i v0_i / Σ_j √det γ_j v0_j, for every metric), and for every removal of whole options with kept set K:

  P_K(i) = P(i)/S_K,  1/S_K = Σ_j vol_j / Σ_{j∈K} vol_j,

(check D-3). By VOL-SPLIT, vol_j = own_j · w_j · v0_j for every metric and every rulers: the curvature the wave's own volume gives and the curvature of every other body enter the number together. Removing options that hold more physical volume frees more odds, so the kept options rise more; the ratios of the kept options' odds are the same whatever the curvature at the removed options. On P-WAVE-KEPT the number is Σ_j p_j w_j / Σ_{j∈K} p_j w_j (4.3); on MEASURE-KEPT it is Σ_j p_j / Σ_{j∈K} p_j; under both it is one number (`ODDS_GENERAL.md` 2.5: which of the two holds is decided by the motion beside other bodies, the author's question A4). Doubling in curved space: exactly when the removed options hold half of the total physical volume (on P-WAVE-KEPT, half of Σ_j p_j w_j), which, where w differs between options, is neither half of the options by number nor half of the chart volume.

### 6.2 "More space, so more own time": what the files give

**D2 (a crossing).** Along a route crossing a region, the own time spent is dτ = f dt (DEFINITION) and the physical length is the length on the local rulers h (DEFINITION). If the route crosses at one local speed v (physical length per own time, read by the observer on a platform at each place), the own time spent in the region is its physical length divided by v. *Proof:* dτ = dℓ/v, integrated along the crossing. ∎ So, at one local speed, more physical length means more own time: the author's point 4, derived along a crossing, on ONE-SPEED (for light: SA-6, each observer at its own place reads light at C, list question 20, the axiom page's entry; for a wave in general, its motion between collapses, A4, not on file).

**D3 (whose clock).** A time spent read on one observer A's clock is dt = dτ/f (the clock rate's definition, f relative to A). So if the odds are shares of the time spent (TIME-SAMPLE, a reading of point 4, UNTRACED), the share read on each option's own clock is p_i m_i/Σ p_j m_j and the share read on A's clock is p_i (m_i/f_i)/Σ p_j (m_j/f_j), with m_i the own time per unit of the wave's share at option i (for an option that is a cell of one clock rate). **They agree at every option exactly when f is one number on every occupied option** (Theorem S1 with m′ = m/f; check D-1). On A's clock the slower clock gains one more factor 1/f. A's choice drops out of either reading: multiplying every f by one number leaves every option's odds unchanged (`volumeOdds_const_mul`, CHECK-ODDS P3; check D-2), and the ratio of two clock rates is set by the integral of f · dr between the two places (`bridge_between_two_places`). The sum of own times read at different places, each on its own clock, adds readings of different observers with no conversion; that is part of TIME-SAMPLE's content, as the sum of physical volumes read at different places is part of P-AA-SAMPLE's (`ODDS_GENERAL.md` 2.2). The Collapse's odds on file read shares of action, and an action read at any place is the same number for every observer on a platform (`ODDS_GENERAL.md` 4.3): the action share needs no choice of clock; a time share does.

**D4 (equal own time per unit of physical volume).** On EQUAL-DWELL (the own time spent at an option is one number times its physical volume; UNTRACED, new), the own-clock time share is the share of physical volume, C2-G; then C1-G orders the odds by physical volume on the whole metric for every metric: higher curvature, higher odds, the settled entry. So point 4, read as EQUAL-DWELL on the own clock, is the share of physical volume already on file; read on A's clock it carries one more factor 1/f (D3).

### 6.3 Curvature in the phases: which partial removals keep the number

On PAP1-8 (a clock along each route; UNTRACED), the phase of route γ is ω times its own time, so two routes to one option through regions of different clock rate differ in phase by ω(τ[γ₁] − τ[γ₂]), each τ the integral of f dt along its route (U3.9 (ii) of `unify-gravity` is this phase difference, a target there, stopped at A4). The condition of Theorem B on a partial removal, |A(o) − r(o)|² = λ|A(o)|², reads these phases: curvature moves which partial removals keep one common number. It cannot make every partial removal keep it: B2 holds for every metric, since it uses only the sums at the options.

### 6.4 Curvature in the trips

C4 with the trips taken in one A-time interval T for every option (the Collapse acts at one event time, registry 2.3): an option whose wave makes ν_o trips per unit of its own time makes N_o = ν_o f_o T of them in A's interval (the own time that passes at option o during A's interval T is f_o T, by the clock rate's definition dτ = f dt; nothing else is used) [Fix C6], up to the whole part. Then the kept odds carry (ν_o f_o)²: at one own trip rate, the option at the slower clock makes fewer trips and its odds drop by the square of its clock rate. With the amounts before the trips p_o w_o and w = 1/f (SA-4's form), the plain-sum odds are the shares of p_o f_o: at every pair of options with equal p and different clock rates the settled order is reversed, not only lowered (check 6.4: 209 pairs). On every rulers, with equal p and w₁ > w₂, the plain-sum order differs from the settled one exactly when w₁f₁² < w₂f₂² (check 6.4g). [Fix C7] On EXIST-READING (C3) the trip numbers do not enter at all, and the curvature enters only through the amounts before the trips (the physical volume, 6.1). Taken in each option's own time, the trip numbers are equal and drop out (C2). The first reading reads against the settled entry (higher curvature, likelier collapse) and against point 4: section 15, ALARM 1; it rests on the plain sums (not EXIST-READING) and on one A-time for every option's trips, both UNTRACED, and on ODDS-SHARE with the amount |B_o|² (UNTRACED); and, for "reads against the settled entry", on the amounts before the trips as the shares of physical volume (C2-G with P-WAVE-KEPT, UNTRACED) [Fix C7], so it decides nothing.

**Result of step 4.** Carried through steps 1 to 3: the physical volume, the wave's own and every other body's together, sets the size of the common number for every removal of whole options (D1), never whether it is common; "more space, more own time" holds along a crossing at one local speed (D2); a time share depends on the clock, and the two clocks give the same odds exactly where the occupied options share one clock rate (D3); on EQUAL-DWELL the own-time share is the share of physical volume and higher curvature gives higher odds (D4); curvature moves the phases and so which partial removals keep the number (6.3).

---

## 7. Step 5: what follows for CHANCE-LOCAL, ChanceMerge and entry 2.1

### 7.1 CHANCE-LOCAL (list question 13)

CHANCE-LOCAL (R028) has two clauses: **(per event)** at every event, the odds of an option are one function h of its part's share alone; **(filter)** after every filter, likewise, with the share of the surviving amount.

1. **His doubling is the filter clause, exactly** (Theorem A): with entry 2.1 per event, "every kept option multiplied by one number" for every filter is equivalent to "after every filter the kept options keep their ratios", which is equivalent to "after every filter the odds are the shares of one fixed amount per option" (take the amount to be the odds before). **DERIVED** (mathematics). The equivalence with "the shares of one fixed amount per option" is mathematics (Theorem A). Its identity with R028's filter clause ("one function h of its part's share", after the filter) holds with h = id and a filter that keeps the part at every kept option, as `filteredBin` does ("This operation filters labels, not the selected wave."). [Fix C10]
2. **The filter clause follows from the per-event clause** for Granularity's filter: applied to the event before and to the event after the removal of whole options (GRAN-OUTCOME), with AMOUNT-LOCAL (the kept options' amounts are not changed by the removal), the per-event clause with h = id gives B1, and so RESCALE for every filter. **DERIVED on named premises**: ODDS-SHARE (CHANCE-LOCAL's per-event clause with h = id, C5's premises), AMOUNT-LOCAL (ROUTE-INDEP, UNTRACED with an IMPORT part; M20, IMPORT of the kind of law L2), GRAN-OUTCOME (DEFINITION, DERIVE-OPT 2.2), entry 2.1 per event (registry; the list's reading). For a removal of some routes of an option that stays, the doubling does not hold in general (B2), while the odds as shares of the surviving amounts, which B2's proof itself uses, do (check E-4). So the filter clause and the doubling are one statement exactly for filters of whole options, which is what Granularity's filter is on file. [Fix C11]
3. **What is at an option is the sum of its routes, not its routes one by one.** If the amount at an option read its routes one by one without cross terms (q_o = Σ_{γ∈Γ_o} m_γ, m ≥ 0), opening more routes could never lower the amount at an option. The observed dark fringe, read with one conversion from amounts to arrivals in both settings (law 18's second half, UNTRACED with an IMPORT part; `Anchor.lean` reads it so, with its premises `WholeInOnePathPattern` and `MixturePattern`, UNTRACED), is a place where it is lower (`DarkFringe`, OBSERVED, provisional). So, on the anchor and that reading, the "share" CHANCE-LOCAL reads is the share of the summed part, as COL-7 (a) defines it (the action of the part), and a reading by routes one by one is excluded (at the observation's provisional label).
4. **What is left of question 13**: the per-event clause, that at every event the odds are one function of each option's share of the summed amounts (and with C5, h = id), together with AMOUNT-LOCAL. Neither is derived from the three objects here or on file. AMOUNT-LOCAL has a deciding observation, named and not on file: the ratio of the relative frequencies of two options x and y of one prepared wave, with and without the closing of routes that reach neither x nor y; and for Granularity itself, the same ratio with and without the removal of other options by a change of what Granularity admits (for example a boundary that admits fewer standing waves). The question to the author stands narrowed (section 8); the author's msg_1447 ("It's a property of collapse, and we haven't audited collapse yet") governs it.

### 7.2 ChanceMerge (list question 1)

ChanceMerge (h(p + q) = h(p) + h(q)) is about a coarser cut: the merged part read by the same h. The doubling is about filters of one cut and does not reach a coarser cut (7.1 item 1 relates the odds of one event before and after a filter only). On file, C5 (`ODDS_GENERAL.md` 3.3) gives ChanceMerge and ChanceCertain as theorems of SUM-ONE (h of the shares adds to one for every family of shares) with ChanceNonneg; SUM-ONE as entry 2.1 on every cut of a wave is what the author set aside ("we should wait"). The same mathematics runs with entry 2.1 per event and FAMILY-RICH in place of entry 2.1 on every cut: if every finite family of nonnegative shares adding to one is the family of the options of some event (FAMILY-RICH; UNTRACED, new), then entry 2.1 per event, with CHANCE-LOCAL's per-event clause (one h), gives Σ_l h(s_l) = 1 for every family, and C5's steps 1 to 5 give h = id, ChanceMerge and ChanceCertain (`chance_eq_share_of_sumOne`, card C5, its Lean statement unchanged: it quantifies over every wave b, and reads as either premise). Without FAMILY-RICH and without entry 2.1 on every cut, entry 2.1 per event and the doubling constrain h only at the finitely many shares each event has. One step needs no richness: ChanceCertain, h(1) = 1, follows from entry 2.1 with CHANCE-LOCAL's form on any event whose filter keeps exactly one option, occupied (or on any event that keeps one occupied option, when h(0) = 0); it needs one such event. [Fix C13] **State: not yet understood** without the set-aside premise or FAMILY-RICH; what the mathematics gives with each is stated.

### 7.3 Entry 2.1

Used once, as it stands: the collapse occurs, so the odds of the options of one event, after Granularity's filter, add to one (with the additivity of the chances of exclusive outcomes, DEFINITION, and their exclusivity, `one_unit_outcome_is_placement` on its UNTRACED leaves). It fixes the total after a removal and so the size of the common number (A1), and gives ChanceCertain on a single kept option (7.2). Alone it does not give the doubling (A2). It is not applied to every cut of a wave anywhere here.

---

## 8. What the list questions now wait on

- **Question 13 (CHANCE-LOCAL).** Its filter clause, read as R028 states it (h of the surviving part's share), is the per-event clause at the event after the filter. Read as the doubling, it follows for Granularity's filter from the per-event clause with h = id (C5: on entry 2.1 on every cut, set aside by msg_1452, or on FAMILY-RICH with entry 2.1 per event; that is, on question 1's premises) and GRAN-OUTCOME, the kept parts being unchanged by `filteredBin`'s definition (4.3); read on the routes, it needs AMOUNT-LOCAL as well (B1). Without h = id, the per-event clause with the odds adding to one at the event before and at the event after does not give the doubling (a general class: every event with two distinct kept shares whose values after the removal are not among the shares before; check E-1). So question 13 now waits on (i) the per-event clause; the doubling waits on (i), on h = id with question 1, and, read on the routes, on AMOUNT-LOCAL, whose deciding observation is named in 7.1 item 4. R028's word "cut": the per-event clause holds h for every cut that is some event's set of options; FAMILY-RICH makes that every cut. [Fix C12] (The per-event clause, (i): "at every event, the odds of an option are one function of its share of the summed amounts"; his question, just is or derive, stands narrowed to this clause; msg_1447 places it with the Collapse's audit.)
- **Question 1 (ChanceMerge).** Waits on what it waited on before, now said exactly: entry 2.1 on every cut (set aside by msg_1452), or FAMILY-RICH with entry 2.1 per event, either with the per-event clause of question 13 and with the exclusivity of outcomes (`one_unit_outcome_is_placement` on its UNTRACED leaves), part of SUM-ONE (`ODDS_GENERAL.md` 3.2) [Fix C14]. The doubling does not shorten it (7.2).

---

## 9. Premise table

| Premise | Statement | Label | Where used |
|---|---|---|---|
| ANCHOR-SUM (PAP1-1) | every opened route adds a number with a size and a phase; the numbers ending at one option are added | IMPORT (the minimal reading of A00 and law L1), with OQ1 to OQ4 OBSERVED at the level of the quotations, provisional (AP1; "import, observed") | 2, 3, 4.2, 4.4, 6.3 |
| PAIRS-ONLY | the odds come from pairs of routes only | OBSERVED within bounds (AP1 OQ2; rows A02, A03 full text, A14 abstract) | 2 (the general pair form), 3.1 |
| The square [Fix C2] | q_o(S) = \|Σ a\|² | IMPORT (PAP1-13; AP1 law 17) | 2, B3, the toy, C (the odds of \|B_o\|²), 6.3 |
| ODDS-SHARE | at every event, P(o) = q_o/Σ q (h = id) | UNTRACED: CHANCE-LOCAL's per-event clause with C5 (SUM-ONE; entry 2.1 on every cut, set aside, or FAMILY-RICH); IMPORT alternative PAP1-13 (AP1's square candidate) | 4.2, 4.3, 4.4, 5, 6.1, 7.1 |
| PART-SUM | the Collapse's part at option o is the sum of the numbers of its routes; its action is \|A(o)\|² (`bin_of_action`) | UNTRACED (of the kind of FIBRE-ASSEMBLY, COLLAPSE-DEF2, `DefinedOccupants.lean`) | 2 (the join of the anchor's amount with the Collapse's) |
| AMOUNT-LOCAL | the amount at an option reads only that option's own open routes, and a route adds the same number whichever other routes are open or removed | UNTRACED: ROUTE-INDEP (law 18's first half; UNTRACED with an IMPORT part, AP1 M31) with M20 ("every outcome depends on the contributions only through their sum"; IMPORT, of the kind of law L2, AP1 M20) | 4.2 (B1), 5, 7.1 |
| ROUTE-INDEP | as in AMOUNT-LOCAL, the route half | as above | 3.4, 4.2 |
| EMPTY-ZERO | an option with no open route has amount zero | mathematics for every form of section 2 (the summed number of no route is zero); a condition on a general amount | 4.2 (B1) |
| GRAN-OUTCOME | what Granularity removes is an outcome (a whole option) | DEFINITION (the types of the objects on file; `DERIVE-OPT.md` 2.2, after its check and fix round) | 5.1, 7.1 |
| Entry 2.1 per event | the collapse occurs; the odds of one event's options add to one | REGISTRY 2.1 (as the list reads it) with HINT msg_933; additivity of exclusive chances DEFINITION; exclusivity on UNTRACED leaves | 4.1 (A1), 7.2, 7.3 |
| FAMILY-RICH | every finite family of shares is the family of the options of some event | UNTRACED, new | 7.2 only (stated with and without) |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING; AVG-AMOUNT [Fix C5] | `WHOLE_TURN.md`: one trip multiplies by e^{iA/s}, the same every trip, no loss; trips are routes; the wave exists when the trip average has a nonzero limit; AVG-AMOUNT: the amount that enters the odds is the squared limit of the average over trips (EXIST-READING says when the wave exists, not what amount enters the odds) | UNTRACED (each; EXIST-READING is the form of PAP1-10, with the author's msg_855 as its HINT); AVG-AMOUNT UNTRACED, new | 4.4, 6.4 |
| EQUAL-TRIPS | every passing option makes one number of trips | UNTRACED, new | C2 |
| PAP1-8 | a clock along each route: phase = ω times the own time along it | UNTRACED | 3.2, 6.3 |
| Clock rate | dτ = f dt | DEFINITION (Geometry ten lines 0.8) | 6.2 |
| Physical volume, physical length | √det γ · v0; the length on the local rulers | DEFINITION | 3.3, 6.1, 6.2 |
| VOL-SPLIT | √det γ = √det(h⁻¹γ) · √det h | mathematics (`vol_split`) | 6.1 |
| P-AA-SAMPLE, P-WAVE-KEPT, MEASURE-KEPT, OWN-ON-RULERS, REGION-ACTION, three chance premises | as `ODDS_GENERAL.md` section 6 | UNTRACED (MEASURE-KEPT IMPORT) | 4.3, 6.1 |
| A3.2 | a reading at a place comes to f times it in A's units (energy; a frequency likewise, `ODDS_GENERAL.md` 4.3) | AXIOM A3.2 (GR_PROMPT section 4) | used in D3 only, through `ODDS_GENERAL.md` 4.3 [Fix C6] |
| ONE-SPEED | a crossing at one local speed | for light SA-6 (the axiom page's entry; list question 20 asks whether it just is); for a wave in general, its motion (A4), not on file | D2 |
| TIME-SAMPLE | the odds are shares of the time spent, on a named clock | UNTRACED (a reading of the author's point 4, HINT msg_1452) | D3, D4 |
| EQUAL-DWELL | own time spent per unit of physical volume is one number at every option | UNTRACED, new | D4 |
| E-ROUTE, E-VOL, E-OWN | the three readings of "equally" | UNTRACED (none adopted) | 3.3 |
| DarkFringe | with every route open, a place where fewer particles arrive than with one route open alone | OBSERVED, provisional (`Anchor.lean`; AP1 OQ1, OQ4) | 4.2 B3, 7.1 item 3 (an observed instance; B2 is mathematics) |

**Conservation, which part of A3:** A3.2 only, used in D3 only, through `ODDS_GENERAL.md` 4.3 [Fix C6] (the action read at any place is one number for every observer on a platform). A3.1, A3.3, A3.4 are not used. Entry 2.1 per event is not A3. Einstein's definition of conservation (GR_PROMPT section 1) is used nowhere.

## 10. Law list

| Law | Label | What rests on it | Criterion |
|---|---|---|---|
| "Double the probability of all existing options" (the author's) | HINT; restated as RESCALE | the filter clause of CHANCE-LOCAL | criterion 1 for removals of whole options, on ODDS-SHARE, AMOUNT-LOCAL, GRAN-OUTCOME and entry 2.1 per event (B1); not a law for partial removals (B2) |
| ODDS-SHARE (CHANCE-LOCAL's per-event clause, h = id) | UNTRACED | B, C, D1, 7.1 | neither: to the author's review, as list question 13 (narrowed) |
| AMOUNT-LOCAL (ROUTE-INDEP with M20) | UNTRACED / IMPORT | B1, 7.1 | neither: its deciding observation named (7.1 item 4) |
| FILTER-ODDS (`filtered_odds`) | DERIVED on file on UNTRACED premises | 4.3 | B1 places the paths under it; no new label |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING | UNTRACED | C | neither (`WHOLE_TURN.md`; on file) |
| EQUAL-TRIPS | UNTRACED, new | C2 | neither; C3 does without it on EXIST-READING |
| TIME-SAMPLE, EQUAL-DWELL | UNTRACED | D3, D4 | criterion 2 for TIME-SAMPLE as an explanation of point 4 (no result of sections 4, 5 or 7 rests on it); EQUAL-DWELL: neither |
| FAMILY-RICH | UNTRACED, new | 7.2 (with it, and without it) | neither: stated, not adopted |
| PAP1-8 | UNTRACED | 6.3 only | neither (on file) |
| ONE-SPEED | SA-6 for light (list question 20); A4 otherwise | D2 | neither for a wave in general |
| The textbook's path integral, law L1 (equal size per unit of a path measure; phase S/ℏ) | IMPORT | nothing (compared in 3.1 and 11) | criterion 2: nothing rests on it |
| PAP1-13 (the square candidate) | IMPORT | nothing beyond ODDS-SHARE's alternative | criterion 2 here |

Unreviewed laws and imports the results rest on: Theorem A, its corollaries, Theorem B's equivalence, B2, S1, C1, C4 and D-1: none (mathematics). Read as the odds of the Collapse: ODDS-SHARE (UNTRACED); B1's application to the paths: AMOUNT-LOCAL (UNTRACED, with M20 IMPORT); C2, C3: TRIP-PHASE, ROUTE-TURN, EXIST-READING, EQUAL-TRIPS (UNTRACED); D4: EQUAL-DWELL, TIME-SAMPLE (UNTRACED); 6.4: the plain-sum reading and one A-time (UNTRACED).

---

## 11. Exactly where this goes against established physics

1. **Premise (the textbook's path integral, law L1, IMPORT): every path carries the same size, e^{iS/ℏ} per unit of a path measure.** What the mathematics shows: "the same size" has content only relative to a measure, which no observation on file carries (AP1: the measure and a prescription making the integral exist are what L1 adds); the odds of the options read the routes only through their sums ((5.3)), so equal sizes cannot be read from them; and the common number after a removal of whole options holds for every measure (B1), so nothing in Granularity's filter needs the textbook's measure. The burden is on the premise, which names no observation that fixes its measure. Decides: single-route openings at matched exposure (AP1's T1); not on file.
2. **Premise (textbook probability, IMPORT): the odds after a removal are the odds before, conditioned on what is left (divided by its probability), and a filter on routes is a projection of the wave before the square.** What the mathematics shows: conditioning is RESCALE, and it holds exactly when every kept amount is multiplied by one number (Theorem B); it holds for a removal of whole options (B1) and fails for the whole class B2, where routes into an option that stays are removed. The conditional reading of a removal (the odds after are the odds before divided by the kept total) stops holding wherever the removal changes the amount at an option that keeps positive odds while another option with positive odds loses no route (B2): there the odds after are the odds before conditioned on no kept set, and on the anchor's sum with the square an option with zero odds can get positive odds. The premise's second part, a filter on routes as a projection of the wave before the square, gives B1 and B2 both with the square; nothing here shows where that part stops holding. [Fix C16] Granularity removes whole options (GRAN-OUTCOME), so its filter is of the first kind on the premises named. Agreement of B1 with the textbook's conditioning is not a result. Decides: the ratio of the relative frequencies of two kept options of one prepared wave, with and without a removal of other options (7.1 item 4); not on file.
3. **General relativity's premise (comparison side, IMPORT): one time along a worldline, its proper time, and the geometry of space fixed from a source apart from any wave's odds** (the second half as `ODDS_GENERAL.md` 8 item 3). What the mathematics shows: a time spent read on one observer's clock differs from the own-clock time by 1/f at every place, and the two give different odds exactly where the occupied options differ in clock rate (D3); the physical volume that sets the size of the common number carries the wave's own volume and every other body's curvature in one determinant (VOL-SPLIT, D1). The odds on file read action, one number for every observer on a platform, so they need no choice of clock. Decides: where the outcomes of one prepared wave fall across a difference of clock rates (`ODDS_GENERAL.md` 8 item 2, EP-11 item 4); none made.

No step was chosen because it is standard, and agreement with established physics is a result nowhere above.

---

## 12. Lean cards (statements only; not compiled; for the minimum-chain audit)

Each statement is in the form the Lean writer would freeze; syntax is to be fixed by the writer without changing content. Verdicts (the standing addition of 06:56 PST): WRITE (a stated claim needs it and nothing on file carries it), ONE-LINE (an existing theorem gives it by substitution), ALREADY.

**PO-1 `rescale_iff_ratio_kept`** (Theorem A). ONE-LINE: `div_sum_eq_div_sum_iff` (M3; on file as `share_eq_share_iff`, `OddsJoin.lean`) on the subtype K, then cross-multiplication.
```lean
theorem rescale_iff_ratio_kept {ι : Type*} [Fintype ι] (P Q : ι → ℝ) (K : Finset ι)
    (hP : ∀ i, 0 ≤ P i) (hS : 0 < ∑ i ∈ K, P i) (hQ1 : ∑ i ∈ K, Q i = 1) :
    (∀ i ∈ K, Q i = P i / ∑ j ∈ K, P j) ↔ ∀ x ∈ K, ∀ y ∈ K, Q x * P y = Q y * P x
```

**PO-2 `sum_one_leaves_kept_odds_free`** (A2, a general counterexample). WRITE (pure mathematics; for Codex).
```lean
theorem sum_one_leaves_kept_odds_free {ι : Type*} [Fintype ι] [DecidableEq ι] (P : ι → ℝ)
    (K : Finset ι) (hS : 0 < ∑ i ∈ K, P i) (hK : 1 < K.card) :
    ∃ Q : ι → ℝ, (∀ i, 0 ≤ Q i) ∧ (∀ i ∉ K, Q i = 0) ∧ ∑ i ∈ K, Q i = 1 ∧
      ∃ i ∈ K, Q i ≠ P i / ∑ j ∈ K, P j
```

**PO-3 `subset_sums_const_iff`** (A3). WRITE (pure mathematics; for Codex).
```lean
theorem subset_sums_const_iff {ι : Type*} [Fintype ι] [DecidableEq ι] (P : ι → ℝ) (m : ℕ)
    (hm : 1 ≤ m) (hmn : m < Fintype.card ι) :
    (∀ s t : Finset ι, s.card = m → t.card = m → ∑ i ∈ s, P i = ∑ i ∈ t, P i) ↔
      ∀ x y, P x = P y
```

**PO-4 `removal_rescale_iff`** (Theorem B). ONE-LINE: PO-1 with P = q/Z, Q = q^R/Z_R.

**PO-5 `whole_option_removal_rescale`** (B1). ONE-LINE: for R the union of the removed fibres, `Finset.filter` of each kept fibre is unchanged, so q^R = q on K and 0 off K; then PO-4 with λ = 1 (the same algebra as `filtered_odds`).

**PO-6 `partial_removal_no_rescale`** (B2, a general counterexample class, PROOF_GATE 5a). WRITE.
```lean
/-- `amt o S` : the amount at option `o` when the routes `S` are open (AMOUNT-LOCAL is the form:
it reads only `S.filter (e · = o)`). -/
theorem partial_removal_no_rescale {Ω Γ : Type*} [Fintype Ω] [DecidableEq Ω] [DecidableEq Γ]
    (e : Γ → Ω) (amt : Ω → Finset Γ → ℝ) (hamt : ∀ o S, 0 ≤ amt o S)
    (U V : Finset Γ) (hVU : V ⊆ U) (o₁ o₂ : Ω) (hne : o₁ ≠ o₂)
    (hkeep : V.filter (fun γ => e γ = o₂) = U.filter (fun γ => e γ = o₂))
    (h₂ : 0 < amt o₂ (U.filter (fun γ => e γ = o₂)))
    (h₁ : 0 < amt o₁ (V.filter (fun γ => e γ = o₁)))
    (hch : amt o₁ (V.filter (fun γ => e γ = o₁)) ≠ amt o₁ (U.filter (fun γ => e γ = o₁))) :
    let q  := fun o => amt o (U.filter (fun γ => e γ = o))
    let qR := fun o => amt o (V.filter (fun γ => e γ = o))
    ¬ ∃ K : Finset Ω, 0 < ∑ o ∈ K, q o / ∑ j, q j ∧
        ∀ o, qR o / ∑ j, qR j =
          if o ∈ K then (q o / ∑ j, q j) / ∑ k ∈ K, q k / ∑ j, q j else 0
```
Member of the class: any `amt o S = ‖∑ γ ∈ S, a γ‖ ^ 2` with two routes of option o₁ carrying a and −a, a ≠ 0, one of them removed, and one route of o₂ carrying a nonzero number.

**PO-7 `trip_odds_limit`** (C2, with C1 from file). WRITE (the limit of the shares; its inputs `tripAvg_of_int`, `norm_tripSum_le`, `tendsto_tripAvg` are ALREADY).
```lean
theorem trip_odds_limit {Ω : Type*} [Fintype Ω] (b : Ω → ℂ) (x : Ω → ℝ)
    [DecidablePred (fun o => ∃ m : ℤ, x o = m)]
    (hpass : 0 < ∑ o ∈ Finset.univ.filter (fun o => ∃ m : ℤ, x o = m), ‖b o‖ ^ 2) (o : Ω) :
    Tendsto (fun N : ℕ => ‖b o * tripSum (x o) N‖ ^ 2 / ∑ j, ‖b j * tripSum (x j) N‖ ^ 2) atTop
      (𝓝 (if ∃ m : ℤ, x o = m then
            ‖b o‖ ^ 2 / ∑ j ∈ Finset.univ.filter (fun j => ∃ m : ℤ, x j = m), ‖b j‖ ^ 2 else 0))
```
C3 (the averaged form, every option its own number of trips) and C4 (the ratio (N_o/N_o′)² on the plain sums) are ONE-LINE from `tendsto_tripAvg` and `tripAvg_of_int`; they are steps of PO-7's physics derivation, not cards of their own.

**PO-8 `clock_shares_agree_iff`** (D3; Theorem S1). ONE-LINE: `div_sum_eq_div_sum_iff` with A = p m/f and B = p m: equal shares exactly when 1/f is one number wherever p m > 0 (the pattern of `own_share_agrees_iff`, `OddsJoin.lean`).

**ALREADY** (called, not proposed): `volumeOdds_const_mul` (A's choice drops out; CHECK-ODDS P3, register WFB16); `filtered_odds` with `volumeOdds_eq_vol_share` (D1's number on the share of physical volume); `region_odds_agree_iff`, `removed_yet_agree` (Theorem B without cross terms; DERIVE-OPT, OPT-1); `norm_tripSum_le`, `tripAvg_of_int`, `tendsto_tripAvg`, `wave_exists_iff_wholeTurn` (C1, C3); `vol_split` (D1); `chance_eq_share_of_sumOne` (7.2, unchanged); `anchor_member_not_onePart` (the dark fringe's consequence on file).

## 13. The gate, G1 to G10

| Card | G1 claim | G2 not already proved | G3 general | G4 no special place | G5 | G6 not weaker | G7 needed | G9 physics proof |
|---|---|---|---|---|---|---|---|---|
| PO-2 | 4.1 A2: entry 2.1 alone does not give the doubling | searched (section 19): none | every Ω, P, K with more than one kept option | none | a general counterexample | — | without it, 5.2's sentence is unproved | one (4.1) |
| PO-3 | 4.1 A3, 5.3: by number gives one total for every choice exactly when all are equal | searched: none | every finite Ω, every m between 1 and n − 1 | none | — | — | without it, 5.3's "exactly when" is unproved | one (4.1) |
| PO-6 | 4.2 B2, 5.1 "it fails" | searched: `region_odds_agree_iff` covers amounts without cross terms in [0, 1] only | every Ω, Γ, e, form of the amounts, removal with the two options | none | a general counterexample class (PROOF_GATE 5a) | covers the dark-fringe subclass, which `region_odds_agree_iff` cannot hold | without it, 5.1's "it fails" is unproved | one (4.2) |
| PO-7 | 4.4 C2: Granularity's self-interference is a removal of whole options with λ = 1 in the limit | its inputs on file; the limit of the shares is not | every finite Ω, every b, x | none | — | — | without it, 4.4's C2 is unproved | one (4.4) |
| PO-1, PO-4, PO-5, PO-8 | 4.1, 4.2, 6.2 | ONE-LINE from `div_sum_eq_div_sum_iff` | general | none | — | — | as steps | inside the cards above |

G8: N = 8 statements proposed (4 WRITE, 4 ONE-LINE), S = 0, W = 0, T = 1 (4.5), and one substitution of the author's own numbers (5.3), on which no result rests. G10: the check that follows (T2) carries G1 to G9 and asks GENERAL or SPECIFIC for each result cited.

---

## 14. Objections that do not stand, each with the place that answers it

1. *"Adding to one forces the doubling."* It fixes the total only; the class of A2 holds kept odds that add to one and are not the earlier odds times one number (4.1, PO-2).
2. *"The doubling needs the particle to take all paths equally."* B1 holds for every size of every route's number (4.2); equality changes only the size of the number when options are removed by their number (A3, 5.3).
3. *"Removing paths always doubles the odds of what is left."* B2 is a general class where it fails, and with cross terms an option goes from zero to positive odds (4.2, B3; the toy of 4.5 is one member).
4. *"Granularity removes routes, not options, so B2 governs it."* On file Granularity's verdict reads a state on a block and removes an outcome (GRAN-OUTCOME, DERIVE-OPT 2.2); its self-interference construction removes whole options with one common factor (C2, C3).
5. *"Curvature makes the common number fail."* Curvature sets the size of the number through the removed physical volume, never whether it is common, for every metric (D1); it moves only which partial removals keep it (6.3).
6. *"More time spent in curved space settles which clock the odds read."* A time share depends on the clock; own-clock and one-clock shares agree exactly where the occupied options share one clock rate (D3); the odds on file read action, the same number for every observer on a platform.
7. *"The trip reading shows that curvature lowers the odds."* Only on the plain sums with one A-time for every option's trips, both UNTRACED; on EXIST-READING the trip numbers drop out (6.4; ALARM 1).
8. *"This derives CHANCE-LOCAL."* It derives its filter clause from its per-event clause on AMOUNT-LOCAL and GRAN-OUTCOME; the per-event clause is not derived (7.1 item 4).

## 15. Alarm (a listing; it decides nothing)

**ALARM 1.** 6.4: on the plain sums over trips with every option's trips taken in one A-time, the odds of an option at a slower clock drop by the square of its clock rate, which reads against the settled entry (THEORY_COMMON 2a; the author, 4 December 2026: "The higher the curvature, the more likely the collapse.") and against his point 4 (the author, 6 December 2026, msg_1452: "4. Also, remember that curved space --> the particle spends more time in the curved space because there is more space there."). Its premises: the plain-sum reading (UNTRACED; `WHOLE_TURN.md` names EXIST-READING, the average, as the load-bearing form, and on it the trip numbers drop out: C3), one A-time for every option's trips (UNTRACED), one own trip rate (UNTRACED), with TRIP-PHASE and ROUTE-TURN (UNTRACED); ODDS-SHARE with the amount |B_o|² (UNTRACED); and, for "reads against the settled entry", the amounts before the trips as the shares of physical volume (C2-G with P-WAVE-KEPT, UNTRACED). [Fix C7] With the amounts before the trips p_o w_o and w = 1/f (SA-4's form), the plain-sum odds are the shares of p_o f_o: at every pair of options with equal p and different clock rates the settled order is reversed, not only lowered (check 6.4: 209 pairs). On every rulers, with equal p and w₁ > w₂, the plain-sum order differs from the settled one exactly when w₁f₁² < w₂f₂² (check 6.4g). [Fix C7] Every premise is UNTRACED, so the conflict is his hint against those premises; it decides nothing. On EXIST-READING and on the share of physical volume, the settled entry holds (D1, D4).

No other result reads against his words. His doubling holds for Granularity's removal on the premises named (5.1); his "it doesn't take all possible paths equally" is not decided by anything on file (3.4); his point 4 is the share of physical volume on EQUAL-DWELL (D4).

## 16. Weaker or stronger (PHYSICS_RULES item 9)

- **Stronger than his sentence:** the common number holds for every set removed (not only half), every size and phase of the routes and every measure, whenever whole options are removed (B1); its value is 1/(1 − ρ) (A1).
- **Narrower than his sentence, said in so many words:** "If 1/2 the paths are removed, then there's a 2x chance we'll see the particle in the remaining paths" holds when the paths are the options in which the particle is seen; when several paths end at one option and some of them are removed, it fails in general (B2). Why: the anchor adds the routes' numbers before anything is squared, so the removed routes take their cross terms with them (B3). And "double" is the number exactly when the removed options carried half the odds (A1); by number, exactly when the options are equally likely (A3). No premise of general relativity is assumed by either narrowing; each is mathematics on the anchor's sum.
- **Not derived and said so:** the size each path carries (3.4); the per-event clause of CHANCE-LOCAL and AMOUNT-LOCAL (7.1 item 4); ChanceMerge without entry 2.1 on every cut or FAMILY-RICH (7.2). Each is where the files stop; none is called "open" where a document derives it.

## 17. For the author

You asked four things, and here is what the mathematics says about each, in plain words.

**1. Does a particle take all paths equally?** The observations we anchored on say that every route an experiment opens adds a number with a size and a turn, and that the numbers are added before anything is squared. They do not say how big each route's number is, and nothing in the Geometry, Granularity or the Collapse on file says it either. The Geometry ties the turn of each path to the time on a clock carried along it; it ties the size to nothing yet. So "equally" is not settled. What would settle it is to open the routes one at a time and see how often the particle arrives through each, on the premises that a route adds the same number whatever else is open and that one conversion turns amounts into arrivals in every setting; or, for two routes that end at different places, by opening the two together. [Fix C4] Your feeling that it does not take them equally is neither confirmed nor ruled out.

**2. What happens when Granularity removes options.** The odds of what is left are each option's share of what is left. **3. Can we just double all the odds?** Yes, in exactly this case: when what sits at each surviving option is untouched by the removal. That is always so when Granularity removes whole options, and that is what Granularity removes in our definitions. It holds whatever the sizes of the paths, so the wrinkle in point 1 does not touch it. The doubling is a special case of something stronger: if Granularity removes options carrying a share ρ of the odds, every surviving option's odds are multiplied by the same number, 1/(1 − ρ). That number is 2 exactly when the removed options carried half the odds; if you remove half the options by number, it is 2 every time only if all options were equally likely. Where doubling fails is when what is removed is some of the paths into an option that survives. Paths add before the square, so removing one takes its cross terms with it, and an option's odds can go up, even from never to sometimes on the anchor's sum: the dark band that brightens when one slit is closed is of the first kind. [Fix C15] Adding to one alone does not give the doubling; it fixes the total, not how the freed odds are shared.

**4. Curved space.** More space at an option means a bigger share. Removing options where there is more space frees more odds, so the survivors go up by more, but they still all go up by the same number. "More space, so more time" holds along a crossing at one local speed: the time on the clocks at rest at the places it crosses (dτ = f dt) is the length of the crossing on the local rulers divided by that speed. [Fix C8] A time spent depends on whose clock reads it, though: on one named observer A's clock each place's own time is multiplied by 1/f, and the two readings give the same odds exactly where the occupied options share one clock rate. [Fix C9] The odds we have on file read action, which every observer reads as the same number, so they do not need that choice. If the particle spends its own time in proportion to the space, the odds are the share of physical volume we already derived, and higher curvature gives higher odds.

**What it means for your questions.** Your doubling is exactly the "filter" half of question 13. That half now follows from the other half, once the function is the share itself, which comes from question 1's premises; the other half: at every event, the odds are one function of each option's share. That other half is what question 13 now asks; the doubling, read on the routes, also waits on whether a route adds the same number whatever else is removed. [Fix C12] Question 1 (ChanceMerge) is not shortened by the doubling: it still waits on entry 2.1 on every cut, which you said to wait on, or on the premise that every family of shares is the family of some event.

## 18. For Codex

Two statements pass the test of `CODEX_CLAUDE_DIVISION.md` section 1 (pure mathematics, no physical word, against no textbook physics): PO-2 `sum_one_leaves_kept_odds_free` and PO-3 `subset_sums_const_iff` (statements in section 12; sources: this file 4.1). Each goes to a file of mathematics, never a physics file; the physics proofs that call them stay Claude's. They are proposed only; the minimum-chain audit decides whether they are written.

## 19. Searches (THEORY_COMMON 2a)

- The author's archives (`GR-Dec 3\chris_words\` and `wp10_gr\chris_words_2026-11-12\`), `git grep -n -i --no-index -E` with the patterns `more time|spends|more space|all possible paths|all paths|equally` and `more space|spend|all possible paths|takes all|equally likely|weights the dice` (the last is the author's phrase of msg_55). Found: msg_1452, msg_1453, msg_1382, msg_75, msg_55, msg_71, msg_72, msg_546 (a pasted text, "physically more space packed into that region", not his own words), msg_846, msg_87, msg_935. None says how much each path carries or fixes a clock for a time spent.
- The catalog (`tools\catalog_search.py --line`): "the share each path carries in the sum over all paths, measure on paths" (nearest: MSG:611, MSG:1406, DERIVE-LOCAL-FACTOR MEASURE-KEPT: none fixes a path measure); "the part at an outcome is the sum of the complex numbers of the routes ending there" (nearest: MSG:933, DERIVE-OPT COLLAPSE-DEF2, Flavour `phase_witness_constant`: FIBRE-ASSEMBLY is the nearest kind, cited at PART-SUM); "removing paths changes the cross terms interference closing one slit dark fringe odds" (nearest: the README section of `Anchor.lean`, cited at B3); "granularity removes options and the remaining odds are rescaled to add to one" (nearest: MSG:919, MSG:55, MSG:991: hints, no derivation); "particle spends more time where there is more physical volume, own time along path" (nearest: THEORY_COMMON 2a's settled entry, `unify-gravity` U3.3, MSG:524: none derives a time share).
- The Lean root `LEAN\patterns` by name (`git grep`): `filtered_odds`, `odds_eq_share`, `filteredBin`, `survivingAction`, `ChanceMerge`, `tripAvg_of_int`, `norm_tripSum_le`, `tendsto_tripAvg_zero`, `tripAvg_limit_ne_zero_iff`, `wave_exists_iff_wholeTurn`, `unbounded_iff_wholeTurn`, `anchor_member_not_onePart`, `action_sum_of_orthogonal`, `chance_eq_share`. `region_filtered_odds`, `region_odds_agree_iff`, `bin_of_action` and `volumeOdds_const_mul` are in scratch files (DERIVE-OPT's `DeriveOpt.lean`; CHECK-ODDS's `CheckOddsProbes.lean`), not in the library: cited as such.

Catalog lines, as printed:
- Catalog: searched "the share each path carries in the sum over all paths, measure on paths"; nearest: MSG:611; MSG:1406; DER:force-electrostatic-overlap/DERIVE-LOCAL-FACTOR:MEASURE-KEPT.
- Catalog: searched "the part at an outcome is the sum of the complex numbers of the routes ending there"; nearest: MSG:933; DER:object-granularity/DERIVE-OPT:COLLAPSE-DEF2; ROOT-L:Patterns/Analysis/Flavour.lean:Patterns.Analysis.Flavour.phase_witness_constant.
- Catalog: searched "removing paths changes the cross terms interference closing one slit dark fringe odds"; nearest: REP:L:quarks/codex_out/COLLAPSE-DEF/collapse-from-observation/README#hd7b21ed6 (and its COLLAPSE-DEF2, COLLAPSE-DEF3 copies).
- Catalog: searched "granularity removes options and the remaining odds are rescaled to add to one"; nearest: MSG:919; MSG:55; MSG:991.
- Catalog: searched "particle spends more time where there is more physical volume, own time along path"; nearest: SETTLED:the-odds-of-the-collapse-follow; SPEC:unify-gravity:U3.3; MSG:524.

No question is written for the author here: list questions 13 and 1 are already with him, and section 8 says what each now waits on.

## 20. Scripts and files

- `scripts\paths_odds_checks.py` (`python -I -B -X utf8`), output `scripts\paths_odds_checks_output.txt`: 19 checks (A-1 to A-3; B-0, B-0b, B-1, B-2, B-3a, B-3b; C-1a, C-1b, C-2, C-2b, C-2c, C-4; D-1, D-2, D-3; the toy), FAILED: none. Exact arithmetic (fractions, Gaussian rationals, sympy) everywhere except C-1b, a numerical check at 60 digits of a bound proved on file (`norm_tripSum_le`). The sample sizes and the small sets of values in the checks are labels of the checks, not steps of any proof.
- No Lean file written; no file outside `docs\wf-born-rule\derive\` changed.

## 21. Corrections applied

From the independent check `docs\wf-born-rule\reviews\CHECK-PATHS-ODDS.md` (its section 4, C1 to C17), applied Sunday 6 December 2026 from 16:33 PST (by `date`). Each is in the checker's words and marked "[Fix Cn]" where it stands; nothing else was changed. The text before the corrections is `DERIVE-PATHS-ODDS.before_fix.md`, beside this file. The checks the corrections name (B-2n, B-3c, B-3d, B-3p, R-1, E-1, E-4, 6.4, 6.4g) are the checker's, in `docs\wf-born-rule\reviews\scripts\check_paths_odds.py` (32 checks, FAILED: none).

- **C1.** B4's last sentence and section 1 row 3: the common number fails at an option with two or more routes, with or without cross terms (B2 holds every form). Widens the stated class to its proved extent.
- **C2.** Section 2 names the square (PAP1-13, IMPORT) as the rank-one member of the pair form; B3's first line names the sum followed by the square (the check names that place without its words, so the label of its section 2 sentence was used); after B3's second bullet, the rise for every positive pair form and the zero-to-positive member on the square; a new row, "The square", in section 9.
- **C3.** M20 named under the "cannot" of 3.4 and in section 1 row 1.
- **C4.** 3.4's second bullet (with its heading), section 1 row 1, the result of step 1, section 17 item 1: single-route openings decide the sizes on ROUTE-INDEP with law 18's second half (one conversion); without it one open route gives its option the odds 1 (R-1); paired openings to different places decide on ROUTE-INDEP and ODDS-SHARE alone. Where the check gives no words (the heading, row 1, the result of step 1), its own words of its section 8 were used.
- **C5.** AVG-AMOUNT (UNTRACED, new) named under 4.4's C3 (its heading too), in section 1 row 2 and in section 9's row.
- **C6.** 6.4's trip number in A's interval rests on the clock rate's definition only; A3.2 is used in D3 only (section 9's row and its conservation line). One premise fewer.
- **C7.** ALARM 1's two further premises (ODDS-SHARE with |B_o|²; the amounts before the trips as shares of physical volume) in 6.4's last sentence and in ALARM 1; the reversal on SA-4's form and its exact condition on every rulers after "its odds drop by the square of its clock rate", in 6.4 and ALARM 1, and the reversal in section 1 row 4. Stronger than before; still on UNTRACED premises only, so it decides nothing.
- **C8.** Section 17 item 4: the time on the clocks at rest at the places crossed (dτ = f dt), not the particle's own clock.
- **C9.** Section 17 item 4: one named observer A; the same odds exactly where the occupied options share one clock rate.
- **C10.** 7.1 item 1: the identity of the doubling with R028's filter clause holds with h = id and a filter that keeps the part (`filteredBin`).
- **C11.** 7.1 item 2's last sentence: for partial removals the odds as shares of the surviving amounts hold (E-4) and the doubling does not; the two are one statement exactly for filters of whole options.
- **C12 (narrowed; said in so many words, PHYSICS_RULES item 9).** Section 8's line on question 13, section 1 row 5, section 17. What was narrowed: the sentence "the filter clause follows from the per-event clause with AMOUNT-LOCAL and GRAN-OUTCOME". It now reads: the doubling follows for Granularity's filter from the per-event clause with h = id (C5's premises, that is, question 1's) and GRAN-OUTCOME, and, read on the routes, with AMOUNT-LOCAL. Why: without h = id, the per-event clause with the odds adding to one before and after does not give the doubling, for a general class (check E-1, 300 members); the derivation's own 7.1 item 2 already carries h = id. No result of the mathematics is weakened, and no premise of general relativity is assumed by the narrowing. It also strengthens: on the Collapse's side AMOUNT-LOCAL is not needed (`filteredBin`'s kept parts), so question 13 now waits on the per-event clause only. In section 8 the derivation's own statement of (i) and msg_1447's place are kept after the check's text.
- **C13.** 7.2: ChanceCertain needs one event whose filter keeps exactly one option, occupied (or one occupied option, with h(0) = 0).
- **C14.** Section 8, question 1: the exclusivity of outcomes, part of SUM-ONE, named.
- **C15 (narrowed; said in so many words, PHYSICS_RULES item 9).** Section 1 row 2, B3's second bullet, section 17 item 3. What was narrowed: the sentences that called the observed dark fringe a case of zero odds becoming positive. They now read at the observation's own strength: the dark fringe (`DarkFringe`, OBSERVED, provisional) is a place where fewer arrive with every route open than with one route open alone, so it is of the kind in which an option's odds rise when a route into it is removed; zero becoming positive is that kind's extreme member on the anchor's sum with the square, with no measured value on file. Why: the observation states a rise, not a zero. No result of the mathematics is weakened (B2 and its zero-to-positive member stand as mathematics), and no premise of general relativity is assumed.
- **C16.** Section 11 item 2: the conditional reading stops holding on B2's class, not wherever a removed route shares an option with a kept route (check B-T: 411 cases of one common λ ≠ 1); the premise's second part, a filter on routes as a projection before the square, is named apart.
- **C17.** 3.1: AP1's item is "a way of [measuring] the paths" (the measure), not the sum.

Places the check does not name, so left in their earlier words for the next round: 4.5 ("B2, its dark-fringe subclass") and section 13's PO-6 row (C15); 7.1 item 4 and section 14 item 8, AMOUNT-LOCAL with question 13 (C12); section 11 item 1's "single-route openings" (C4); "on EXIST-READING" in 6.4, section 10 and section 14 item 7 (C5); section 9's clock-rate row, "6.2" (C6).

**The derivation's own script, re-run** (C1, C2 and C7 bring in computed lines, from the checker's script): `python -I -B -X utf8 scripts\paths_odds_checks.py`, 16:38 PST: 19 checks, FAILED: none; the output is identical, byte for byte, to `scripts\paths_odds_checks_output.txt` (it was written to a scratch file, so the file on disk is unchanged). The word check (`project\tools\check_words.py`): 0 hits in our own sentences, before and after.
