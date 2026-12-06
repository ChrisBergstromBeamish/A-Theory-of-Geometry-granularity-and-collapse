STATE (Sat 5 Dec 2026, 07:56 PST): PART B DONE, with msg_1403 answered in section 1a. Task 1 answered first (section 1: PARTLY). Every step tested (section 3); added test (a) to (c) (section 4); the grain (section 5); verdict (section 6): CLOSES IN FORM for items 1 and 5 only, on two premises not on file, and THE VALUE NEEDS E_cap and s_P(T); items 2 to 4 do not follow as stated. Toy 2 run, in its box (section 7). Checks run (section 9). **Changed Sun 6 Dec 2026, 03:09 PST (by `date`)** by SERIES-ALIGN-12 (`reviews\SERIES-ALIGN-12.md`): C12-4 (CHECK-DERIVE-T's correction on msg_611 placed beside each statement here that cites msg_611 as naming the time, in full at the first place and in short at the others; nothing else changed). The state before this pass is `PART_B_CLOSURE.md.before_align12` beside this file. Nothing derived; no build.

# COSMO-CLOSURE, part B: the candidate closure, tested as hard against it as for it

Written by the deriver of part A (a Claude agent), 5 December 2026, on `TR\specs\COSMO-CLOSURE_PART_B.md` and the coordinator's message (msg_1397, msg_1399, msg_1400, and part A's findings on msg_864). Part A (`PART_A_RECOVERY.md`) is unchanged. No git command was run in part B. The candidate is the project manager's (UNTRACED) and is never assumed below. Every step is labelled: HINT (the author's words), IMPORT, UNTRACED, DERIVED (on file, with its place), OBSERVED, DEFINITION, mathematics (done here, with its script). Scripts: `scripts\partB_checks.py` (the algebra; output `partB_checks_output.txt`) and `scripts\toy2_roots.py` (the toy; output `toy2_roots_output.txt`), each run with `python -I -B -X utf8`.

The candidate, in one line: D9 of Document 6 puts P's causal boundary where E_cap·s = ε. W-0051 and msg_317 give ε = ħ/T_H. The candidate reads T_H as the depth of D9's own edge, which gives **E_cap·s(T)·T = ħ, that is, s(T)·T = T_min, with T_min := ħ/E_cap.**

---

## 1. Task 1: is the 17 October solution this candidate? **PARTLY.**

**What the two share.**
- **The same two ends.** Most differentiation at the present; one class at the edge. Part A: ORH CLUE 1, ORH §00 "the recoverable past can approach one record-equivalence class", and W-0042.
- **The same "energy times a time is ħ" at the edge.** W-0051's ħ/T_H came from the 17 October dimensional reading. ChatGPT, round 13r2: "With only E, ℏ and c, dimensional analysis supplies a length proportional to ℏc/E". The session's question 3 followed, and the author's acceptance.
- **The same meaning of T_H as the depth of the edge.** In ORH, T_H is the edge's depth by definition (§11: "Define the maximum lookback T_H = D/c"). The same T_H is the ball's radius at the present over c: r_R(T_H) = cT_H.
- **The same uncertainty bridge.** ORH §15, E_rec ~ αħc/ℓ_rec, is the candidate's item 4.
- **The same reason the size is finite.** The author (W-0047): "energy transitions are finite, which puts an upper size limit on the ball."

**Where they differ.** These are part A's recovered facts, set beside the candidate.

1. **The mechanism of the edge.** ORH's edge comes from a postulated norm, D² = r_R² + (cL)² (§10, "a hypothesis"). The energy NEEDED to resolve rises without bound toward the edge, E_rec ~ αħc/(ηr_R) with r_R → 0 (§21). In the candidate, the energy RECEIVED falls toward the edge (E_cap·s), against a fixed floor. ORH has no share s at all: its redshift law is "OPEN" (§43, §44).
2. **Where the finite largest energy acts.** In ORH, a finite largest energy fixes the first cell next to the edge: §36, r_min = c√(2T_H u_g − u_g²), E_max ~ (α/η)ħc/r_min. It does not fix T_H, which "is put in by hand" (the session, 16 October; ORH §24: "set illustratively to 13.797 Gyr"). In the candidate, E_cap fixes the root next to the present (T_min), and T_H is computed.
3. **The equation itself.** ChatGPT's form of 17 October (Reading A) is L_max(E) = √(T_H² − b(E)²), with b = αħ/(ηE) (part A, O12, re-run). At the deepest depth a quantum of energy E resolves, this reads **E·√(T_H² − L²) = (α/η)ħ**: E times the ball's radius over c equals α/η times ħ. The candidate reads **E_cap·s(T)·T = ħ**: s(T)·T stands where r_R/c stood, and 1 stands where α/η stood. ORH §24's own numbers put η near 4.538 × 10⁻³¹ (with α = 1). That rests on a benchmark table, an IMPORT, so it decides nothing here. But it is on file that ORH's one attempt to set a localization length equal to the region's size (η = 1) was off by a factor of 2.2 × 10³⁰ there.
4. **Which quantity grows toward the edge.** In ORH the needed energy grows (∝ 1/r_R) and the localization length ℓ_rec = ηr_R shrinks. In the candidate the least resolvable time grows (item 3, T_min/s(T)) and the received energy falls. Both say that fewer distinctions survive toward the edge, but through different quantities.
5. **Neither has the future side** (part A, section 5, item 8). ORH's temperature law, T_obs ∝ g_*e^(−1/4)u^(−1/2), has no counterpart in the candidate.

So the candidate takes the 17 October solution's ends, its ħ relation (W-0051) and its meaning of T_H. It puts in their place D9's received-energy edge with a share s(T), where ORH had a postulated norm, a hand-set T_H and a free scale map η.

### 1a. The author's msg_1403: why cL, and which four-dimensional measure

The author (msg_1403): "I'm a little nervous about cL. The four dimensional distance uses time. Can you explicitly state why cL = time?"

**1. cL is not a time. L is a time, and cL is a length.**
- In D² = r_R² + (cL)², the source's L is "lookback time in the record reconstruction" (ORH §10). cL is the speed of light times that time, so it is a length. It stands beside r_R, "the spatial radius that remains distinguishable", so that both terms are lengths.
- Why time enters as cL, and with a plus sign, the source does not derive. It is its hypothesis: "At present it is a hypothesis selected because it captures the distance clue". It also says what the norm is not: "This is deliberately not declared to be the parent spacetime metric and it is not the Lorentzian Minkowski interval." (Part A, section 5, item 2.)

**Whose clock L is read on: the source does not say.** ORH §11 calls u = T_H − L "the time measured forward from the first-record boundary". The 13 August dossier, §34, says "The parameter u is introduced only as an order/history label." No clock is named in either. Our candidates, and what each gives:
- **A's time along the light's path, T_AB = ∫dℓ/(C·f)** (the light time along the path, read with A's units; Document 6's D7 gives the same light time on P's clock as finite and at most f_P·ℓ/(C·f_min)).
  - cL = ∫dℓ/f: the rods' length of the path, weighted by 1/f along it. It equals the path's length on the rods only where f = 1 along the whole path.
  - L then depends on the path and on f along it, so it carries the arrangement of energy. This is the same dependence that s(T) carries in the candidate (3.5, 3.6).
  - Where f falls toward zero along the path, L grows without bound for a path of finite rods' length. The ball's edge, cL = D, then becomes a condition on ∫dℓ/f, not on the integral of f·dr.
- **The free observers' shared time** (msg_611: "the time that the frames with no force share, which is A's time carried inward"; msg_1397, item 1: "Yes"). *[SERIES-ALIGN-12 (queue C12-4), the correction of CHECK-DERIVE-T (5.3, 5.6; section 10, items 1 and 2): msg_611 gives that one time must be named. The author (25 November 2026, msg_611), answering the session's three questions, the third being "at once in whose time (the time that the frames with no force share, which is A's time carried inward)" (the session's words): "I think the two points above agree with both (a) my premise as stated above, and (b) conservation of mass energy. (3) follows naturally from (1) and (2). If that is correct, then the answer to all three of them is yes." The mathematics shows that (1) and (2) need one named time, and do not say which (DERIVE-T, DT-3 and DT-5): so his condition holds for "one moment exists" and not for "it is the time the frames with no force share". His later word names that time and stands as the hint (HINT T-NAME): the author (5 December 2026, msg_1397), answering whether a free observer reads the amount against the free observers' shared time (the session's question): "1. Yes, because it seems like this is what I previously said." and "2. Do you see a path to it workig in the general form with the rulers allowed to change and items 1 and 3 settled?" The phrase "the free observers' shared time" names more than one time: the observers that fall freely from rest at infinite distance and those that rise freely and come to rest there both keep the clock of infinite distance, and their moments tilt opposite ways wherever the integral of f · dr from infinite distance is not zero. Which family, if any, carries the moment is what the onset observations decide (DERIVE-T, DT-10 (f)).]*
  - L is one number for every free observer, so the ball D² = r_R² + (cL)² is one ball for them.
  - An observer on a platform reads a duration in its own time f_P times A's (A3.2; durations in D1). Its own lookback is f_P·L, so the ball is not the same in its own units. This is the same split as P-T in section 3.1.
- **(For completeness) the light's own clock.** On file (SR-L8 `moving_clock`, in its limit at C, as answered on msg_1371), light's own elapsed time is zero along every path. On it, L = 0 at every depth, cL = 0 and D = r_R: the time term vanishes.

**2. The sign: the three four-dimensional measures on file, side by side.**

| Measure | Its form | What it measures | Label |
|---|---|---|---|
| The interval | space squared minus C² times time squared | zero along light. Every quantum P registers from x reaches P along light, so for every place a quantum is registered from, the interval between sending and receiving is zero, at every depth. It sets no depth and no edge. | IMPORT (its form); light at C on each observer's own instruments, SA-5, IMPORT |
| The Minimum Collapse Step | d₊ = r + C·\|Δt\| ≥ (1 − η_max)ħC/E_D^cap; also d₂ = √(r² + C²Δt²) ≥ (1 − η_max)ħC/(√2·E_D^cap) | the step between a particle's previous and next configuration. The source: "These are declared positive distances in the observer's comparison geometry. They are not silently identified with an indefinite spacetime interval." | DERIVED on A1 to A7 (A3 to A7 UNTRACED) |
| The source's ball | D = √(r_R² + C²L²) | the distinguishable radius at lookback L, from the present | UNTRACED (the source: "hypothesis") |

The source's D and the Minimum Collapse Step's d₂ have the same form: both add space and time with the same sign. They measure different things: a particle's step against the observer's lookback budget. Nothing on file makes them one.

**Which of them the candidate needs: none.**
- The candidate is s(T)·T = T_min. It uses the step only through T_min = ħ/E_cap, which is the Minimum Collapse Step's pure-time floor, (32), at r = 0. So neither d₊ nor d₂ enters.
- The interval enters nowhere.
- The source's norm enters nowhere: the candidate has no spatial radius at all.

**3. Does the candidate need a four-dimensional norm at all? No.**
- It needs a time, not a norm: the depth T. It also needs the clock on which T is read, which is P-T (section 3.1).
- It needs the share s(T) at that depth, which ties each depth to places. That tie is the light time along the path (D7). Read on P's or A's clock, it carries f along the path, and so the arrangement: the loop of 3.6. Read on the free observers' shared time, it is one number for every free observer, with the consequence for observers on platforms stated in 3.1.
- So msg_1403's worry falls on the source of 17 October, which does need a norm (D² = r_R² + (cL)², a hypothesis). It does not fall on the candidate, which does not need one. Both need the same answer to "whose clock".

---

## 2. The author's words this part rests on (each HINT, quoted)

- The author (W-0051, 17 October): "I'm happy to accept that the observable universe (radius cT_H) corresponds to the smallest possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest."
- The author (msg_317, 20 November): "ε is anchored at ħ/T_H. It connects planks constant to the big bang."
- The author (msg_318, 20 November): "The interesting part should happen around here (ε = ħ/T_H): at s = 10²⁹)". And: "let's assign the maximum possible temperature as the meximum possible temperature we've ever recorded via a telescope. This will be a practical ceiling for the observable universe.  Otherwise, the distance woulc be infiite."
- The author (msg_320): "The time creates a redshift and that gets added to the redshift from the distance. Don't overthink it too much."
- The author (msg_139, 17 November): "Planck's constant stays the same in every frame". And: "So, the photon will see growing granularity until it's impossible to make a single observation."
- The author (msg_1247, 3 December): "I think we can just define Mmax (maximum mass) and show that the formulas work as long as Mmax is not infinite."
- The author (msg_1243): "They just are. Time symmetry I suppose."
- The author (msg_1384, 5 December): "My intuition here is that the fundamental frequency will be a constant, we can call it F. It will define the minimum clock tick."
- The author (msg_1397, item 1): "Yes, because it seems like this is what I previously said." This answers: a free observer reads the amount against the free observers' shared time, the "at once" time of msg_611. *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in 1a, beside "The free observers' shared time").]*
- The author (msg_1399): "Remember that the universe is granular. The math will break if we try to do this over a consinious universe."
- The author (msg_1400): "I think that "The grain" should be a standalone document in our main list of documents."

---

## 3. Task 2: every step tested

### 3.1 Is reading T_H as the depth of D9's own edge a new premise, or W-0051's own?

**For it.** The words "radius cT_H" (W-0051) make T_H the depth of the observable universe, and in W-0051's source T_H is the edge's depth by definition (ORH §11). The author (msg_317) ties T_H to the big bang: "It connects planks constant to the big bang". And msg_318 places "the interesting part" at "ε = ħ/T_H ... s = 10²⁹". So "T_H is the time depth of the edge of the observable universe" is in his words (HINT), and in ORH (UNTRACED).

**What is new.** The new step is that the edge of W-0051 is the edge of D9: P's causal boundary, where E_cap·s = ε. ORH's edge is a different construction (section 1, item 1). In msg_318 the author treats T_H as a given number and finds the edge from the redshift; he does not set the edge's depth equal to T_H. **Label: P-ID, UNTRACED (the project manager's identification), supported by HINTs (W-0051, msg_317, msg_318), and not stated in any of them as an equation.**

**The test that bites: in which time is T_H read?**
- D9 rests on D8 and D3: ε is "the same number in every observer's own units" (DEFINITION and HINT). D10 already says that ε = ħ/T_H keeps this "exactly when T_H is the own reading of a time of a given make, which is not on file."
- (i) **T_H read in each observer's own time, as that observer's edge depth.** Then ε(P) = ħ/T_H(P) is one own number for every observer only if every observer's edge lies at the same own depth. By the candidate's own equation, T_H(P) solves s_P(T)·T = T_min. So it is the same for every P only if s_P(T) is the same function for every observer. That is not on file, and in our theory it depends on each observer's surroundings (3.5). Otherwise ε becomes a property of each observer's surroundings, not Granularity's constant. That would go against D8, D3 and msg_139.
- (ii) **T_H read on the free observers' shared time** (the time of msg_611, which msg_1397 makes the reading time of a free observer) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in 1a, beside "The free observers' shared time").]*. Then T_H is one number. But in an observer's own units ε = ħ/(f_P·T_H). D9's boundary, f(T,x) = (ε/E_cap)·f_P in A's units, becomes **f(T,x) = ħ/(E_cap·T_H), the same clock surface for every observer** (mathematics, in one line). For free observers who share that time, this agrees with sharing it. For observers on platforms between whom a net force is needed, it goes against (I2), "no place lies on both" (DERIVED in Document 6 given D8's constant own ε). It also goes against msg_1119. The author (msg_1119): "if a net force is required to move from one frame of reference to another, then they have different event horizons."
- **Label: P-T, the choice of time, NOT ON FILE.** With (i), the form closes for each observer, and ε is universal only on a premise not on file. With (ii), the edge is universal and meets (I2) for observers on platforms.

### 3.2 Equality or inequality; the factors n, η, ½ and 2π

- **D9 is an equality only on its boundary.** "x lies on or beyond P's causal boundary exactly when E_cap·e^(−W) ≤ ε". Registration is an inequality (D8: at least ε). So E_cap·s(T_H)·T_H = ħ is the boundary surface, an equality (DERIVED from D9 with P-ID).
- **T_min = ħ/E_cap is a floor that no step attains, not a least step.** GRN-20 and GRN-25 hold the floor as an inequality: (1 − η)Q/E ≤ |t| (MS (32), `pure_time`), with "State: DEFINED (conditional)". PRINCIPLES v0.7: "The bound is strict: no passing step meets the floor." Every step is "strictly longer than (1 − η_max)sc/cap (`least_step_bound`)". The least step, where it exists (NEAREST, registry 2.2), has size "κ·Qc/E, with κ > 1 − η a number fixed by the packet's mode pattern", and "κ = π for II-collapse's MS (41)". So the candidate's T_min is the floor written at η = 0 and n = 1. It is not Granularity's least step, which on the one example on file is π times larger.
- **n (Q = nħ).** MCS's route uses Q ≥ ħ and E ≤ E_D^cap, so its floor is ħ/E_D^cap. Here E_D^cap caps a packet's whole positive energy (A6, "for every transition"). D9's E_cap is "the largest own energy of a quantum" (P11). These are two different caps. For a packet of n quanta at the top frequency, E = nħω_max, and ħ/E_D^cap can be as small as 1/n of 1/ω_max (partB_checks, (c')). The candidate writes them as one E_cap.
- **η.** The floor is (1 − η_max)ħ/E_cap; the candidate takes η_max = 0, literal non-overlap.
- **½.** The uncertainty route (item 4) gives E·s·T ≥ ħ/2, not ħ (3.8).
- **2π.** With a cyclic frequency F, E = hF = 2πħF (section 4, (c)).
- **What this means.** The "order of ħ" constant in s·T = T_min is 1 on the D9 and W-0051 route, ½ on the uncertainty route, and (1 − η_max) times π on the example least step. **The routes do not give one number.** The equation's constant depends on which route the edge is taken from.

### 3.3 The number of roots, and when there are exactly two

Write g(T) = s(T)·T; then g(0) = 0 and g′(0) = s(0) = 1 (partB_checks).

- **With D8's constant ε, the edge has one root.** D9's condition E_cap·s(T) = ε has, for a share that falls with depth, exactly one root: T_H.
- **Where the near root comes from.** A second root, near T_min, appears only when the equation is read as a registration condition at EVERY depth, with the floor ħ/T in place of the constant ε. That is a different registration statement from D8. On file it is only the author's hints of the product with ħ (msg_1374, msg_1381; HINT), not a derived statement. Read as a self-consistent value of T_H instead, the near root gives ε = E_cap and κ = 0: an edge at zero depth.
- **When there are exactly two roots, given that reading.** g must rise to a largest value above T_min and then fall back below T_min, once each. That needs s(T) to fall faster than T_min/T at large depth. Sufficient: g rises then falls once, with g's largest value above T_min, and g below T_min at the end of the domain (where s → 0). Then T₁ = T_min/s(T₁), which is greater than T_min, and T₂ satisfies 1 + z(T₂) = T₂/T_min.
  - W growing in proportion to depth, s = e^(−T/τ): two roots exactly when T_min < τ/e.
  - 1 + z growing in proportion to depth, s = 1/(1 + T/τ): g rises to τ and never falls back, so **one root only**.
  - 1 + z growing with the square of depth: two roots exactly when T_min < τ/2.
  - All three in partB_checks; values in toy 2 (section 7).
- **In an arrangement with W = 0 along the paths** (s = 1, from D1 with no energy differences and no motion): g(T) = T, one root, at T = T_min. The equation then puts the edge at the least step itself. The far root needs s to fall, from energy and motion along the path, or from msg_320's time redshift.
- **The future.** No s is on file for depth into the future: nothing is received from there. Item 2's "With time symmetry (msg_1243) the same holds into the future" needs s(−T) = s(T) as a premise (UNTRACED). msg_1243 speaks of free motion being the same forwards and backwards, not of a share for the future.

### 3.4 Is MCS's least step the T_min that Granularity holds, and is a finite E_cap still needed?

- **The same symbol, not a least step.** GRN-20 (the spatial part, "(1 − η_max)sc/cap ≤ ‖x‖ + c|t|") and GRN-25 (the pure-time part) hold MCS (26) and (32) as floors, "DEFINED (conditional)". Their premises A3 to A7 and CB-INSIDE are UNTRACED. So ħ/E_cap is Granularity's floor at η = 0 and n = 1, and it is strict. It is not its least step (3.2).
- **Yes, a finite E_cap is still needed, as a value.** msg_1247 makes it a DEFINED symbol (𝓜_max, with E_cap = 𝓜_max·C²) and has the formulas hold for every finite 𝓜_max. So D12's finiteness is met by definition. But no value is on file: Document 6, STOP 2; K-X.13 "NOT FIXED". Part A found the step "the minimum distance bounds the wavelength of every quantum" in none of the msg_864 derivations. The published step takes E_cap as premise A6 and bounds only the mean frequency, "It is not a maximum frequency for each component."
- **The candidate trades one unknown for another.** It replaces the unknown T_H with the unknown T_min = ħ/E_cap. The same constant stands under two names.

### 3.5 What s(T) is in our theory

1. **The f·dr integral, Document 6, D1 and 6.6** (DERIVED for an arrangement at a moment).
   - It reads s_T(P,x) = f(T,x)/f_P = exp(−W_T(P,x)), with motion adding ln γ (D7: "The f · dr per unit of the current energy that a push supplies for that motion is ln γ").
   - It is a function of the place x, the moment and the motions, not of depth. For a quantum in free motion it holds "in an arrangement every part of which is still" (D2). For an arrangement that changes it waits on STUB-AT-ONCE-5.
   - To turn it into s(T), each depth T must be tied to places: the light time on P's clock along the path. Document 6's D7 gives that time as finite and bounded by f_P·ℓ/(C·f_min); it needs the path's own length on the rods and f along it.
   - f itself is fixed by the arrangement, with I the integral of f·dr "out to infinite distance". So s(T) needs the arrangement and the motions along every path to depth T, and, through f, beyond the edge too. The author (W-0047): "We have no idea what is outside of the ball."
2. **msg_318 and msg_320's time redshift** (HINT).
   - The author: "We have a redshift associated with time"; "The time creates a redshift and that gets added to the redshift from the distance"; and (msg_327) "(b) resdhift from time ... are pretty simple".
   - No formula of it stands in a usable source. The session's work on it sat in wp26, which THEORY_COMMON 2a bars as a source ("built for the first paper and cannot be a source").
   - As a hint it says that s(T) carries a factor from depth alone. Its form is not on file.
3. **Raw observations.**
   - The redshift z of a source's lines is raw.
   - The share for durations is tied to z by the stretching of supernova light curves. White et al. for the DES Collaboration, "The Dark Energy Survey Supernova Program: Slow supernovae show cosmological time dilation out to z ∼ 1" (arXiv:2406.05050, v2 of 20 August 2024), read at its arXiv page: "the light curves of 1504 type Ia supernovae", "spanning a redshift range 0.1≲z≲1.2", "parameterising the observed duration as Δt_obs=Δt_em(1+z)^b", "find b=1.003±0.005 (stat) ±0.010 (sys)". This is OBSERVED, with the reduction of light curves to widths as an IMPORT inside it. With D1 (a duration enters P's units times 1/s), it gives s = (1+z)^(−b) for durations, b as printed.
   - **No raw observation gives depth.** Every depth or distance to such a source passes through a premise on how a received power or an angle falls with distance (IMPORT). So **s as a function of depth T cannot be anchored on raw observations alone.** Observations give s against z, not against T.

### 3.6 Does the loop truly close, or reappear inside s(T)?

**It reappears inside s(T).**
- The candidate computes T_H from T_min and s(T).
- From our theory, s(T) needs W along the paths to every depth up to the edge. W needs the arrangement and the motions there and, through f, the arrangement everywhere, including what lies past the edge that s is used to find (3.5, item 1).
- From observation, s comes against z, not against depth (3.5, item 3).
- The collapse-domain loop (the domain waits on the cosmology, the cosmology on the domain) becomes: **the edge waits on s(T), and s(T) waits on what fills the observable universe out to its edge.**
- The one route that would break it is a form of s(T) set by depth alone: msg_320's "redshift from time". That form is not on file.

### 3.7 Item 3: "Granularity is smallest at the present, and grows in the past and future"

- **For it.** The reading T_min/s(T) is the author's own picture. The author (msg_139): "So, the photon will see growing granularity until it's impossible to make a single observation." And by D1 a duration from depth T enters P's units times 1/s, so a least duration T_min at depth T is received as T_min/s(T) (DERIVED from D1, for a duration of a given make). It equals T_min at the present and T_H at the edge exactly when s(T_H)·T_H = T_min, which is item 1.
- **Against it.** It rests on P-ID, P-T and a known s. Its future half needs s(−T) (3.3). And T_min is the strict floor, not a step (3.2).

### 3.8 Item 4: the uncertainty route

- **The steps.** σ_x·σ_p ≥ ħ/2 is the author's anchor (HINT) with an IMPORT form. Light's momentum is P = E/C: LI-1, `photon_momentum`, "With no rest energy, the momentum of light is its energy over C" (Lean, proved).
- **What it needs, and what it gives.** To reach σ_x ≥ ħC/(2E·s), the route needs σ_p ≤ E·s/C: the spread of momentum at most the received momentum (UNTRACED, not on file). Setting σ_x = C·T takes msg_1381's "the unvertainy in the position is the size of the observable universe" (HINT). The result is **E·s·T ≥ ħ/2** (partB_checks): the same form as item 1, with the factor ½ and as an inequality.
- **Part A's toy, as a remark that carries nothing.** There the spread is least only at the narrowest moment and grows with |τ| (a continuum import). The uncertainty floor is the spread at one moment, not at every depth.

### 3.9 Item 5: consistency with D9

κ = ln(E_cap/ε) = ln((ħ/T_min)/(ħ/T_H)) = **ln(T_H/T_min)** (partB_checks; mathematics on D9, P-ID and T_min := ħ/E_cap). Item 1's 1 + z_edge = T_H/T_min is the same statement with s = 1/(1 + z). It holds exactly, given P-ID.

---

## 4. The added test (a) to (c): F, AN-3 and T_min, with part A's findings

**(a) Are the top frequency and AN-3 one quantity? Not on file. They are different kinds of quantity.**
- AN-3 is "one registered vibration (the size)", "NOT YET REGISTERED" (ANCHORS_candidate2). Part A found that msg_864's "minimum size" is a UNIT. In MIN-1: "Taking the vibration's size as the reference makes L₀=size, T₀=size/C, E₀=ħC/size. This fixes a unit system." Any registered vibration would serve: "Sizes of other internal spaces still require their dimensionless ratios to that reference."
- The top frequency, K-X.13 ("a finite admitted census, or a top frequency ω_max", "NOT FIXED"), is a BOUND: a largest frequency, whose inverse is a least time.
- They are one quantity only if the registered vibration of AN-3 is the top-frequency vibration. That is a new identification (UNTRACED), with no statement on file. With it, the top frequency is fixed by registering that vibration, an observation, not by a derivation.

**(b) Is F = C/λ₀ fixed by AN-2 and AN-3? Yes, as unit algebra, on one more premise. Then it is not a fourth constant.**
- If F is defined as the registered vibration's frequency, and that vibration travels at C, then F = C/λ₀ follows from AN-2 and AN-3 (mathematics; FUND-1 `three_fundamental`: the three fix every unit).
- The speed premise is the author's HINT (msg_860): "My intuition is that the wave is vibrating at a speed of C, but this is just a guess". MIN-1 notes that it needs "the physical clock/ruler comparison identified in SPEED-1".
- F defines "the minimum clock tick" (msg_1384) only if (a) holds as well. Otherwise F is a unit of time, not a least time.

**(c) The exact relation, with 2π, between 1/F, T_min and E_cap.** Take E_cap to be one quantum (A1 with n = 1, Q = ħ) in one mode at the top angular frequency ω_max = 2πF (A2: E = ω·Q). Then, from MCS (10) and (32) (partB_checks):
- E_cap = ħω_max = 2πħF = **hF**;
- T_min = (1 − η_max)/ω_max = (1 − η_max)/(2πF) = **(1 − η_max)ħ/E_cap**;
- **1/F = 2π·T_min/(1 − η_max) = h/E_cap** (at η_max = 0: 1/F = 2π·T_min).

Two corrections to the plan "the closure's value needs only AN-3 and s(T)".
- (c′) **A top frequency gives MCS's time floor without any energy cap.** Every ω_j ≤ ω_max gives Q/E = 1/ω̄ ≥ 1/ω_max, so |Δt| ≥ (1 − η)/ω_max for every packet, whatever its n (partB_checks, (c′); mathematics on MCS (10) and (32)). The energy cap of A6 is then not needed for the time floor. D9's E_cap is ħω_max for one quantum, and MCS's E_D^cap, the cap of a packet, differs from it by up to the factor n (3.2).
- **With (a), (b) and (c), the closure's value needs AN-3 and s(T), and also the four premises that make them one:**
  1. AN-3 is the top-frequency vibration (UNTRACED);
  2. that vibration travels at C (HINT, msg_860; SPEED-1 not done);
  3. E_cap is one quantum at that frequency (A1 with n = 1: conditional, CAL IMPORT);
  4. P-ID and P-T (section 3.1).
- On those, **T_min = (1 − η_max)λ₀/(2πC)** and **E_cap = hC/λ₀** (mathematics).
- AN-3 itself is NOT YET REGISTERED.

---

## 5. msg_1400: is the candidate's T_min the grain?

**As written, it is the grain's FLOOR, not the grain.**
- The register's entry reads: "**The grain.** The universe is granular, and the mathematics breaks if it is done over a continuous universe: every quantity is resolved only to the grain, the least separation in space and time. *To be written.*"
- On file, "the least separation" has three holders:
  - the floor (1 − η_max)ħ/E_cap of MCS (26) and (32) (GRN-20, GRN-25), strict and never attained;
  - the least passing step (NEAREST, registry 2.2), attained when a successor exists, of size κ·Q/E with κ set by the mode pattern;
  - the grain of positions, which the author tied to the duration floor: RL-640, "Yes, the grain is the crossing", with τ_min = ℓ_min/C from the duration-floor proof (part A, 6.3).
- The candidate's T_min = ħ/E_cap is the first of these.

**What "The grain" document would have to hold for the candidate to use T_min as the grain:**
1. Which of the three it means by "the least separation": the strict floor, or the attained least step. The candidate's equation needs a definite number, so it needs the floor ħ/E_cap, or κ times it with κ fixed.
2. The floor in space and time together (MCS (26), d₊; part A's separation proof, a′Ka ≥ 2(1 − η)), with its premises A3 to A7, CB-INSIDE and P4 to P6 at their labels (UNTRACED).
3. Its anchor: E_cap (DEFINED by msg_1247, no value), or ω_max (K-X.13, NOT FIXED), or AN-3 with the identifications of section 4, with its factor 2π stated: T_min = (1 − η_max)/(2πF).
4. That it is the same own number for every observer (D10, part of STOP 2). Without this the grain, and the edge built on it, move with the observer.
5. The tie of length to time, ℓ_min = C·T_min (the duration-floor proof's τ_min = ℓ_min/C, read backwards), and whether it holds for changes of internal values only. The duration-floor review leaves that case open.
6. The author's msg_1399, as the document's own premise: no step taken over a continuum. Part A's toy names each place where a continuum is assumed (K1 to K6). A grain document would state which of them the grain replaces, at the least the continuous depth T and the unbounded momentum spread.

---

## 6. Task 3: the verdict

### **CLOSES IN FORM (items 1 and 5 only), THE VALUE NEEDS: E_cap and s_P(T)**

The parts that do not follow are listed with their exact step after the conditions.

**The form.** For an observer P, D9 (DERIVED, given D8, HINT) with ε = ħ/T_H (msg_317 and W-0051, HINT) and the identification P-ID gives one equation for T_H: **s_P(T_H)·T_H = T_min, T_min := ħ/E_cap**. It follows that 1 + z_edge = T_H/T_min and κ = ln(T_H/T_min) (mathematics, partB_checks). It holds on two premises that are not on file:
- **P-ID** (UNTRACED, HINT-supported): the T_H of ε = ħ/T_H is the depth of D9's own edge.
- **P-T** (NOT ON FILE): the time in which that depth is read.
  - In each observer's own time, ε stays "the same number in every observer's own units" (D8, D3, msg_139) only if every observer's edge lies at the same own depth, which needs s_P(T) to be the same function for every observer.
  - In the free observers' shared time (msg_1397, msg_611) *[SERIES-ALIGN-12 (queue C12-4), from CHECK-DERIVE-T: msg_611 gives that one time must be named; msg_1397 is the hint that names the free observers' shared time; that phrase names more than one time (the observers that fall freely from rest at infinite distance, and those that rise freely and come to rest there); the onset observations decide which, if any (the note in 1a, beside "The free observers' shared time").]*, the edge becomes the same clock surface f = ħ/(E_cap·T_H) for every observer. That agrees with the shared time of free observers, and goes against (I2) and msg_1119 for observers on platforms between whom a net force is needed.

**The value needs:**
1. **E_cap**, equivalently T_min = ħ/E_cap or the top frequency ω_max = E_cap/ħ. It is finite by definition (msg_1247), but no value is on file: K-X.13 is NOT FIXED. AN-3 gives it only with the four premises of section 4, and AN-3 is NOT YET REGISTERED.
2. **s_P(T)**, the share against depth in P's time. It is not on file. In our theory it is e^(−W) along the light paths to depth T. That needs the arrangement and the motions along them and, through f, everywhere: **the loop reappears here (3.6).** Raw observations tie s to z for durations, with b = 1.003 ± 0.005 (stat) ± 0.010 (sys) as DES prints it, but give no depth.

**What does not follow, with the exact step.**
- **Item 2 (two roots, the present and the edge).** With D8's constant ε, the edge equation has one root. The near root, just above T_min, exists only if the floor at depth T is ħ/T, a registration statement other than D8, on file as hints only (msg_1374, msg_1381). Even with it, two roots need s(T)·T to fall back below T_min: s must fall faster than T_min/T. A share with 1 + z in proportion to depth gives one root. "The same into the future" needs s(−T) = s(T), which is not on file.
- **Item 2 and item 1's words "Granularity's least step".** ħ/E_cap is the strict floor (GRN-20, GRN-25, `least_step_bound`). No step attains it. The least step on file is κ·Q/E with κ set by the mode pattern (π in the example).
- **Item 3.** It holds in form given s, P-ID and P-T (D1 carries durations by 1/s). Its future half needs s(−T).
- **Item 4.** It gives E·s·T ≥ ħ/2: the factor ½ and an inequality. It rests on σ_p ≤ E·s/C (UNTRACED) and σ_x = C·T (HINT).
- **The added test.** (a) does not hold on file: AN-3 is a UNIT and the top frequency is a bound. (b) holds as unit algebra on msg_860's speed. (c) holds exactly as stated in section 4: 1/F = 2πT_min/(1 − η_max) = h/E_cap.

**What the candidate does show, and should not be watered down.**
- Given P-ID, D9's κ and W-0051's ε are one statement: κ = ln(T_H/T_min) and 1 + z_edge = T_H/T_min. This joins Document 6's edge to the author's 17 October relation without a free factor.
- The same constant, E_cap (or T_min, or ω_max), sets both the least step and the edge's κ.
- With a top frequency, MCS's floor in time follows without the energy cap A6 (section 4, (c′)).

---

## 7. Task 4: the second toy

> ### TOY CALCULATION (not load bearing)
>
> This is a toy calculation to show the roots of the candidate's equation s(T)·T = T_min for plainly ASSUMED forms of s(T). It is not load bearing and is not required for any result. The equation is the project manager's candidate (UNTRACED), and s(T) is not on file as a function of depth. Each form below is a choice of the toy, not a claim about our universe.
>
> **Continuum premises (msg_1399).** T is a continuous real variable and s is smooth. A granular depth would come only in steps, and the near root sits at the size of one step. **Future side.** The toy ASSUMES s(−T) = s(T), so each root T has its mirror −T.
>
> **Plain numbers, chosen.** Depths are in units of τ (τ = 1); T_min/τ = 10⁻³ and 0.3. The roots are exact: by the two real branches of the Lambert W function for (i), and in closed form for (ii) and (iii). Values are shown to 15 significant digits (mpmath, 50 digits).
>
> | Assumed s(T) | T_min/τ | Roots T/τ | 1 + z at the far root |
> |---|---|---|---|
> | (i) e^(−T/τ) | 10⁻³ | 0.00100100150267189 and 9.11800647040274 | 9118.00647040274 |
> | (i) e^(−T/τ) | 0.3 | 0.489402227180215 and 1.78133702342163 | 5.93779007807209 |
> | (ii) 1/(1 + T/τ) | 10⁻³ | 0.001001001001001 only | (no far root) |
> | (ii) 1/(1 + T/τ) | 0.3 | 0.428571428571429 only | (no far root) |
> | (iii) 1/(1 + (T/τ)²) | 10⁻³ | 0.001000001000002 and 999.998999999 | 999998.999999 |
> | (iii) 1/(1 + (T/τ)²) | 0.3 | 0.333333333333333 and 3.0 | 10.0 |
>
> **What the toy shows, under its assumptions.**
> - The near root sits just above T_min whenever s barely falls over a depth T_min.
> - The far root, and whether there is one at all, is set entirely by the assumed form of s. With T_min/τ = 10⁻³ the far root is 9.118τ for (i) and 999.999τ for (iii), and (ii) has none.
> - In every case 1 + z at the far root equals T₂/T_min.
>
> The value of the edge lives in s(T) (section 3.6). Listed to the author (G8).

---

## 8. Premise table and law list

| Premise | Label | Where it acts |
|---|---|---|
| D9: P's edge where E_cap·e^(−W) = ε | DERIVED in Document 6, given D8 (HINT) and the definition of E_cap | the form |
| D8 with D3: ε the same number in every observer's own units | HINT (registration) and DEFINITION (own units) | the test of P-T |
| ε = ħ/T_H | HINT (msg_317; W-0051) | the form |
| P-ID: T_H is the depth of D9's own edge | UNTRACED (the project manager's), HINT-supported | the form |
| P-T: the time in which the depth is read | NOT ON FILE; msg_1397 (HINT) for free observers | the form, (I2) |
| T_min := ħ/E_cap, as MCS's floor at η = 0, n = 1 | DERIVED on A1 to A7 (A3 to A7 UNTRACED), strict | items 1, 2, 5 |
| E_cap finite | DEFINITION (msg_1247); value NOT FIXED (K-X.13; STOP 2) | the value |
| s_P(T) | NOT ON FILE as a function of depth; e^(−W) (Document 6, D1, DERIVED for an arrangement at a moment); time redshift (msg_320, HINT, no form) | the value |
| s = (1+z)^(−b) for durations | OBSERVED (DES, b = 1.003 ± 0.005 (stat) ± 0.010 (sys)), with D1 | 3.5 |
| registration floor ħ/T at every depth (two roots) | HINT (msg_1374, msg_1381); not D8 | item 2 |
| s(−T) = s(T) | UNTRACED | the future side |
| σ_xσ_p ≥ ħ/2; P = E/C (LI-1); σ_p ≤ E·s/C; σ_x = C·T | HINT with IMPORT form; DERIVED (Lean); UNTRACED; HINT | item 4 |
| AN-3 is the top-frequency vibration; it moves at C; E_cap is one quantum at that frequency | UNTRACED; HINT (msg_860); conditional (A1, CAL IMPORT) | section 4 |

**Law list.** Every law met; none is adopted here, and each goes to the author's law list where not already there.
- The registration statement D8: HINT, on the list.
- The candidate's edge equation: UNTRACED.
- The depth-wise floor ħ/T: HINT, not derived.
- MCS A3 to A7 and CB-INSIDE: UNTRACED, on the list.
- The uncertainty relation in its IMPORT form.
- σ_p ≤ E·s/C: UNTRACED.
- The free-motion share D2: DERIVED for still arrangements; STUB-AT-ONCE-5 otherwise.
- The light-curve reduction inside the DES value: IMPORT.

**Unreviewed laws and imports the verdict rests on:** D8 (HINT, on the list), P-ID (UNTRACED), MCS A3 to A7 (UNTRACED), and the IMPORT inside the DES reduction (for 3.5 only).

**G8.** New proofs: N = 0, S = 0. Worked examples: W = 0. Toy calculations: T = 1 (section 7), listed to the author. The algebra in `partB_checks.py` is a check of named steps, not a new proof.

## 9. Checks run

- `scripts\partB_checks.py`: every algebraic step of items 1, 4, 5 and of (c) and (c′), and the root conditions for three forms of s; output in `partB_checks_output.txt`.
- `scripts\toy2_roots.py`: output in `toy2_roots_output.txt`; the residuals of the roots are 0 to 50 digits.
- `check_words.py`: 0 in our own sentences. `check_numbers.py`: APPROX 0, CHOICE 0 after rewording; VALUE 12, read one by one: the DES numbers as DES prints them, ORH's printed η, the arXiv number, the version label, and the named case of the floor (η = 0, n = 1, r = 0) that the candidate takes and that section 3.2 tests. None carries a result here.

## 10. For the author

- **Listed (G8):** one toy calculation, section 7, not load bearing.
- **No question.** P-T, own time or shared time, is stated with what the mathematics gives in each case (section 3.1). Nothing is handed to him to confirm.
