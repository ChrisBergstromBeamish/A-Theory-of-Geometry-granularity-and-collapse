# CHECK-PATHS-ODDS · `wf-born-rule`: the independent check of DERIVE-PATHS-ODDS

**State:** DONE, Sunday 6 December 2026, 16:29 PST (by `date`); text written from 16:29 PST. THEORY_COMMON read; GR_PROMPT.md read (section 4, through `ODDS_GENERAL.md` 4.3). I did not write the derivation. Premises audited first (section 3), then every claim recomputed by my own script, `scripts\check_paths_odds.py` (output `scripts\check_paths_odds_output.txt`: 32 checks, FAILED: none; exact arithmetic everywhere except C-1b, a 60-digit numerical check of a bound proved on file). Verdicts: 22 AGREE, 12 AGREE AFTER CORRECTION, 0 DOES NOT AGREE (section 1); 17 corrections (section 4). No result of the mathematics is weakened; two sentences are narrowed to their carriers, each said in so many words (C12, C15). No file but this report and my script was changed; no Lean; no sub-agent. Next: the deriver's one round of corrections, then the minimum-chain audit of the four WRITE cards.

**Brief:** CHECK-PATHS-ODDS (template T2 of `specs\THEORY_STEP_BRIEFS.md`, its three standing additions included, which points to template T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points). **Read:** `PHYSICS_RULES.md`; `THEORY_STEP_BRIEFS.md` whole; the T1 template of the series briefs; `THEORY_COMMON.md` whole; the derivation whole (443 lines) and its script output; the archive of msg_1452 whole, and the quoted lines of msg_75, msg_55, msg_933, msg_935, msg_1447, msg_1331; `AP1_CHECK.md` sections 1 to 3.3 and its laws 1, 17, 18; `AP1_RESULT_FOR_CHRIS_v0.1.md` lines 7 to 11; AP1's return for its test T1; `COLLAPSE_LIST_FOR_THE_AUTHOR.md` head and questions 1 and 13; the register rows R026, R028, R029, R031, R036, R044, R227, R324 (`plan\OPEN_PROOFS_REGISTER.json`); `ODDS_GENERAL.md` sections 3.1 to 3.4 and 4.3; `WHOLE_TURN.md` by its premise lines; `DERIVE-OPT.md` 2.2; the Lean `DefinedOptions.lean` lines 128 to 141 (`filteredBin`) and `TripsMath.lean` lines 228 to 313. About 3 500 lines in all.

**The author's question, in his words** (msg_1452, 6 December 2026; HINT): "1. See if the particles takes all possible paths equally, and then 2. See what the results would look like if granularity removes paths. 3. Then we'll know if we can just double all the odds. My intuition here is that we can. 4. Also, remember that curved space --> the particle spends more time in the curved space because there is more space there." The derivation states his setup unchanged (its section 0); every quotation of his in it is word for word (section 5 below).

---

## 1. Verdicts

| # | Claim (the derivation's section) | Verdict | My check | Corrections |
|---|---|---|---|---|
| 1 | Theorem A: one common number on K exactly when the kept ratios are kept (4.1) | AGREE | A-1, both directions, 600 members (347 with the left side true, P zero inside K included) | none |
| 2 | A1: the number is 1/S_K = 1/(1 − ρ) (4.1) | AGREE | A-1 | none |
| 3 | A2: adding to one does not give the common number, whenever K holds two or more options; a general counterexample (4.1, PO-2) | AGREE | A-2, the proof's own Q, 502 members, P of either sign as PO-2 states, 220 with P/S_K one at a single option | none |
| 4 | A3: every m-subset carries one total exactly when all odds are equal; the total is then m/n (4.1, 5.3) | AGREE | A-3, exhaustive for n = 2 to 6, values 0 to 3 (25 488 pairs; the deriver's 25 473 leaves out the zero vector, 15 pairs) | none |
| 5 | Theorem B: RESCALE(K) exactly when q^R = λq on K and 0 off K; λ = Z_R/(Z·S_K) (4.2) | AGREE | B-T, 840 arrangements in three forms (the square, a positive pair form of rank 2 or 3, no cross terms), every K tried; 1 065 true cases, 411 with λ ≠ 1 | none |
| 6 | B1: removing whole options always gives the common number, every size, phase, form, measure (4.2) | AGREE, on its labelled premises (ODDS-SHARE, AMOUNT-LOCAL, EMPTY-ZERO) | B-1, all three forms | none |
| 7 | B2: the general class where the common number fails (4.2, PO-6) | AGREE | B-2, 529 members, every K tried, 150 of them with no cross terms; B-2n; B-3p | C1 (where the derivation narrows B2 elsewhere) |
| 8 | B3: the cross terms; the kept share in [0, 1] without them; above 1 and zero to positive with them (4.2) | AGREE AFTER CORRECTION | B-0, B-0b, B-3a, B-3b, B-3c, B-3d | C2, C15 |
| 9 | B4: at most one route per option, so whole options only; failure needs two routes at one option (4.2) | AGREE AFTER CORRECTION | B-4 | C1 |
| 10 | Step 1: "equally" not yet understood; three readings; S1; route sizes cannot be read from the options' odds; single-route openings decide (3.1 to 3.4) | AGREE AFTER CORRECTION | S-1, R-1 | C3, C4, C17 |
| 11 | 4.3: `filtered_odds` is B1 with q_i = p_i w_i | AGREE | D-1v; `filteredBin` read at its source | none |
| 12 | C1, C2: the trips; one number of trips on the passing options keeps their ratios at every N, and the limit is RESCALE(Π) (4.4, PO-7) | AGREE | C-1a (exact), C-1b, C-2, C-2b (exact error bound P(o)M/(S²ZN²)) | none |
| 13 | C3: averages, each option its own trip number (4.4) | AGREE AFTER CORRECTION | C-3 (exact, paces 1 to 9, k up to 1 000) | C5 |
| 14 | C4: plain sums, own trip numbers, ratio (N_o/N_o′)² (4.4) | AGREE | C-4 | none |
| 15 | 5.1 to 5.3: the doubling holds for whole options, fails for B2, does not depend on step 1; his setup as one substitution | AGREE | B-1, B-2, A-3 | C1 (in section 1's row 3 only) |
| 16 | D1: the physical volume sets the size of the number, never whether it is common (6.1) | AGREE | D-1v (the volumes at removed options changed: kept odds unchanged) | none |
| 17 | D2: more physical length, more own time, at one local speed (6.2) | AGREE AFTER CORRECTION (its wording in section 17) | by the definition dτ = f dt | C8 |
| 18 | D3: own-clock and one-clock time shares agree exactly when the occupied options share one clock rate; A's choice drops out (6.2) | AGREE | D-3c, 600 members, unoccupied options with other clock rates included | C9 (wording in 17) |
| 19 | D4: on EQUAL-DWELL the own-time share is the share of physical volume (6.2) | AGREE | S-1 with C2-G | none |
| 20 | 6.3: curvature moves which partial removals keep the number, never all | AGREE | B-2 holds for every arrangement of phases | none |
| 21 | 6.4 and ALARM 1: plain trip sums in one A-time lower the slower clock's odds by f² | AGREE AFTER CORRECTION | 6.4, 6.4g | C6, C7 |
| 22 | 7.1 item 1: his doubling is the filter clause, exactly | AGREE AFTER CORRECTION | E-1, E-2 | C10 |
| 23 | 7.1 item 2: the filter clause follows from the per-event clause for Granularity's filter | AGREE AFTER CORRECTION | E-1, E-4 | C11 |
| 24 | 7.1 item 3: what is at an option is the summed part; reading by routes one by one excluded by the dark fringe (on law 18's second half) | AGREE | B-3a, B-3c | none |
| 25 | 7.1 item 4 and section 8: what question 13 now waits on | AGREE AFTER CORRECTION | E-1 | C12 |
| 26 | 7.2 and section 8: what question 1 (ChanceMerge) waits on; FAMILY-RICH route; ChanceCertain without richness | AGREE AFTER CORRECTION | E-3; `ODDS_GENERAL.md` 3.2 to 3.3 read | C13, C14 |
| 27 | 7.3: entry 2.1 used per event only; alone it does not give the doubling | AGREE | A-2 | none |
| 28 | Section 11, item 1 (the textbook path integral's equal size per unit of a measure) | AGREE | — | none |
| 29 | Section 11, item 2 (conditioning on a removal) | AGREE AFTER CORRECTION | B-T (411 cases of a common λ ≠ 1) | C16 |
| 30 | Section 11, item 3 (one proper time; the geometry fixed apart from the odds) | AGREE | D-3c | none |
| 31 | Section 17, For the author | AGREE AFTER CORRECTION | as above | C4, C8, C9, C12, C15 |
| 32 | The Lean cards PO-1 to PO-8 as statements (12) | AGREE (statements match their carriers; PO-6 is provable as stated: from `hkeep`, qR o₂ = q o₂, so o₂ ∈ K, λ = 1, then o₁ ∈ K forces qR o₁ = q o₁; PO-1's `hP` and PO-6's `hVU` are not used, which harms nothing) | A-1 to A-3, B-2, C-2b | none |
| 33 | The author's quotations (0) | AGREE: each exact against `chris_words\` and the older archive | grep, word for word | none (C17 is AP1's words, not his) |
| 34 | The toy (4.5), not load bearing: odds (0, 1) to (1/2, 1/2) | AGREE | TOY | none |

The deriver's 19 checks were compared by output only: each has a passing counterpart here. One difference of class: the deriver's D-1 sampled only members with every option occupied; mine includes unoccupied options with other clock rates, and "occupied" is the exact condition.

---

## 2. AP1: the derivation uses no more of all possible paths than AP1 carries, with one label to correct

AP1's carried parts (`AP1_CHECK.md` 3.3; `AP1_RESULT_FOR_CHRIS_v0.1.md` line 9, quoted exactly by the derivation): every route an experiment opens adds to the outcome; two routes differ by a phase; the odds come from pairs of routes only (OBSERVED within bounds). The parts no row carries: "all" beyond the opened routes; the size of each contribution; one number per microscopic path; an action; a measure; an infinite sum; any path inside an internal dimension.

- **Opened routes only:** yes (section 2 of the derivation, RAP1-1).
- **Sizes and the measure:** not used; B1 holds for every size and every measure, and step 1 says the size is not carried. Yes.
- **Infinite sums:** only as limits on named premises (EXIST-READING, the form of PAP1-10, UNTRACED). Yes.
- **Internal routes:** the trips (ROUTE-TURN) are labelled UNTRACED, and `WHOLE_TURN.md` says they are not AP1's PAP1-2. Yes.
- **Phase tied to a clock:** PAP1-8, UNTRACED. Yes.
- **The square: one label to correct (C2).** Section 2 calls q_o(S) = |Σ a_γ|² "The anchor's instance", and B3 works "On the anchor's sum". The sum followed by the square is PAP1-1 with PAP1-13; AP1 calls the square "an IMPORT candidate for a separate observational anchor". What PAIRS-ONLY carries is the general pair form, of which the square is the rank-one member. Nothing that rests on it is lost: Theorem B, B1 and B2 hold for every form; the rise of an option's amount when a route is removed holds for a positive pair form of rank 2 (check B-3c, kept share 5/2); only the exact zero-to-positive member needs rank one among positive pair forms (B-3d: K₁₁ + K₂₂ + 2 Re K₁₂ ≥ (√K₁₁ − √K₂₂)², zero only when K₁₁ = K₂₂ and K₁₂ = −K₁₁).

---

## 3. Premise audit (before any recomputation)

Each premise of the derivation's section 9, its label there, my label, and what rests on it. Then the premises the derivation uses without naming at the place of use.

| Premise | Derivation's label | My label | Agree | Note |
|---|---|---|---|---|
| ANCHOR-SUM (PAP1-1) | IMPORT, OQ1 to OQ4 OBSERVED, provisional | same | yes | AP1 law 1 |
| PAIRS-ONLY | OBSERVED within bounds | same | yes | AP1 3.3 |
| The square, \|Σa\|² | not named (called "the anchor's instance") | IMPORT (PAP1-13; AP1 law 17) | no | C2 |
| ODDS-SHARE (h = id per event) | UNTRACED (CHANCE-LOCAL's per-event clause with C5) | same | yes | carries h = id, which section 8 drops: C12 |
| PART-SUM | UNTRACED | same | yes | joins the routes to the Collapse's part |
| AMOUNT-LOCAL (ROUTE-INDEP with M20) | UNTRACED with IMPORT parts | same | yes | on the Collapse's side `filteredBin` keeps the part at every passing label by its definition, so AMOUNT-LOCAL is needed for the routes only: C12 |
| EMPTY-ZERO | mathematics for every form of section 2 | same | yes | |
| GRAN-OUTCOME | DEFINITION (types; `DERIVE-OPT.md` 2.2) | same | yes | read at its source: "This step uses only the types of the objects on file (DEFINITION)" |
| Entry 2.1 per event | REGISTRY 2.1 as the list reads it, HINT msg_933 | same | yes | |
| FAMILY-RICH | UNTRACED, new | same | yes | stated with and without |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING | UNTRACED | same | yes | `WHOLE_TURN.md` premise table |
| EQUAL-TRIPS | UNTRACED, new | same | yes | passing options only, as C2 needs |
| PAP1-8 | UNTRACED | same | yes | |
| Clock rate dτ = f dt | DEFINITION | same | yes | it alone gives N_o = ν_o f_o T in 6.4: C6 |
| Physical volume, length; VOL-SPLIT | DEFINITION; mathematics | same | yes | |
| P-AA-SAMPLE, P-WAVE-KEPT, MEASURE-KEPT, OWN-ON-RULERS, REGION-ACTION, three chance premises | UNTRACED (MEASURE-KEPT IMPORT) | same | yes | |
| A3.2 | AXIOM, used in 6.4 and (through `ODDS_GENERAL.md` 4.3) in D3 | AXIOM, used in D3 only | in part | 6.4 needs only the definition of the clock rate: C6 |
| ONE-SPEED | SA-6 for light; A4 otherwise | same | yes | |
| TIME-SAMPLE, EQUAL-DWELL | UNTRACED | same | yes | |
| E-ROUTE, E-VOL, E-OWN | UNTRACED, none adopted | same | yes | |
| DarkFringe | OBSERVED, provisional | same | yes | its statement is "fewer arrive with every route open", not zero: C15 |

**Used without being named at the place of use** (each a finding; each is corrected by naming it, and nothing rests on it in silence elsewhere):

1. **M20** ("every outcome depends on the contributions only through their sum"; IMPORT, of the kind of law L2; part of AP1's law 17) under the "cannot" of 3.4 and section 1 row 1. AP1_CHECK: "The inference after (5.3) needs that every outcome depends on the contributions only through their sum". C3.
2. **Law 18's second half** (one conversion from amounts to arrivals in every setting; UNTRACED with an IMPORT part; AP1: "the same conversion turns sums into chances") under the single-route openings of 3.4. With ODDS-SHARE per event alone, one route open gives its option the odds 1 whatever its size (check R-1). C4.
3. **The square** (PAP1-13, IMPORT) at section 2 and B3. C2.
4. **AVG-AMOUNT** (the amount that enters the odds is the squared limit of the average over trips; UNTRACED, new) under C3. EXIST-READING says when the wave exists ("the wave exists when its average over trips has a nonzero limit"), not what amount enters the odds. C5.
5. **In ALARM 1**: ODDS-SHARE with the amount |B_o|², and, for "reads against the settled entry", the amounts before the trips as shares of physical volume (C2-G with P-WAVE-KEPT). C7.
6. **h = id** (C5's premises: entry 2.1 on every cut, set aside, or FAMILY-RICH) in section 8's sentence on question 13, in section 1 row 5 and in section 17. The derivation's own 7.1 item 2 names it; section 8 drops it. C12.
7. **One event keeping exactly one option** (or h(0) = 0) under 7.2's ChanceCertain. C13.
8. **The exclusivity of outcomes** (`one_unit_outcome_is_placement` on its UNTRACED leaves, part of SUM-ONE, `ODDS_GENERAL.md` 3.2) in section 8's line on question 1 (7.3 names it). C14.

**Conservation:** A3.2 only, and only in D3 through `ODDS_GENERAL.md` 4.3 (an action read at any place is one number for every observer on a platform). A3.1, A3.3, A3.4 are not used. Einstein's definition is used nowhere. Agreed, with C6.

**Imports, silent premises of the series list (T1 point 1):** one number for the amount of energy carried between observers: not used. Zero divergence as conservation: not used. General relativity's own description of a region: not used. Straightest paths: not used. A delay in our own description: none. A place singled out: none (every statement is for every finite set of options and routes, every metric, every rulers). An older document of the project used as a source: the documents cited (`ODDS_GENERAL.md`, `DERIVE-OPT.md`, `WHOLE_TURN.md`, AP1) are cited with the labels their checks gave, never as the reason a step holds. Paper 1: not used.

**General or specific (G10):** every result cited is a general statement (`odds_eq_share_of_physical_volume`, `curved_odds_strictMono`, `filtered_odds`, `vol_split`, `chance_eq_share_of_sumOne`, the trip lemmas for every x and N, `bridge_between_two_places`); the SPECIFIC headline `odds_greater_in_curved_space` is not cited. `region_odds_agree_iff`, `volumeOdds_const_mul`, `bin_of_action` are scratch theorems, and the derivation says so (its section 19).

---

## 4. Corrections

Each: place; the derivation's words; the words to put in their place; why; whether it weakens anything.

**C1.** Section 4.2, B4, last sentence; section 1, row 3, last sentence.
- Old (B4): "So the common number can fail only where two or more routes end at one option and add with phase."
- New: "So the common number can fail only where two or more routes end at one option; there it fails with or without cross terms (B2's class holds every form of the amounts; with cross terms the change has either sign, B3)."
- Old (row 3): "No: when what is removed is some of the routes into an option that stays, wherever routes to one option add with phase (B2)."
- New: "No: when what is removed is some of the routes into an option that stays and its amount changes while another option with positive odds loses no route (B2), with or without cross terms."
- Why: B2 is proved for every form of the amounts; checks B-2 (150 members without cross terms), B-2n (o₁ with two routes of 1, one removed; o₂ one route of 1: odds (2/3, 1/3) become (1/2, 1/2), no K), B-3p (without cross terms, some K gives RESCALE exactly when every kept occupied option has one pass share). Widens the stated class to its proved extent; weakens nothing.

**C2.** Section 2, the sentence "The anchor's instance: q_o(S) = |Σ_{γ∈S} a_γ|²"; section 4.2, B3, first line; section 9.
- New (section 2): "The anchor's sum followed by the square (PAP1-1 with PAP1-13, IMPORT; AP1: "an IMPORT candidate for a separate observational anchor"): q_o(S) = |Σ_{γ∈S} a_γ|². PAIRS-ONLY carries the general pair form below; this is its rank-one member."
- New (B3, after the second bullet): "The rise holds for every positive pair form with a negative cross term (a rank-2 form gives the kept share 5/2, check B-3c). Among positive pair forms, an exact zero with a nonzero route needs rank one, the square (K₁₁ + K₂₂ + 2 Re K₁₂ ≥ (√K₁₁ − √K₂₂)², check B-3d); so the zero-to-positive member rests on the square, PAP1-13."
- New row in section 9: "The square | q_o(S) = \|Σ a\|² | IMPORT (PAP1-13; AP1 law 17) | 2, B3, the toy, C (the odds of \|B_o\|²), 6.3".
- Why: section 2 of this report. Weakens nothing: B, B1, B2 are mathematics for every form, and the rise of an option's amount needs no square.

**C3.** Section 3.4, first bullet, last sentence; section 1, row 1.
- Old: "So no observation of the options' odds, with all routes open, fixes the sizes route by route."
- New: "So, on M20 (every outcome depends on the contributions only through their sum; IMPORT, of the kind of law L2; AP1's law 17), no observation of the options' odds, with all routes open, fixes the sizes route by route."
- Row 1: "((5.3) of AP1)" becomes "((5.3) of AP1, on M20)".
- Why: a "cannot" lists its premises (T1 point 7); AP1_CHECK names M20 as the premise of the inference after (5.3).

**C4.** Section 3.4, second bullet; section 1, row 1 ("on ROUTE-INDEP they can, by opening routes one at a time"); the result of step 1; section 17, item 1.
- New (3.4): "On ROUTE-INDEP with law 18's second half (one conversion from amounts to arrivals in every setting; UNTRACED with an IMPORT part; AP1: "the same conversion turns sums into chances"), the relative frequencies of arrival with each route open alone, at matched exposure, give b_γ²/b_γ′² (AP1's test T1 asks for "exposure information, detector response"). Without that conversion, with ODDS-SHARE per event, one route open gives its option the odds 1 whatever its size (check R-1). For two routes that end at different options, opening the two together and no other gives b_γ²/b_γ′² on ROUTE-INDEP and ODDS-SHARE alone (R-1)."
- Section 17, item 1, "on the premise that a route adds the same number whatever else is open" becomes "on the premises that a route adds the same number whatever else is open and that one conversion turns amounts into arrivals in every setting; or, for two routes that end at different places, by opening the two together".
- Why: the odds of one event are shares; a single open route carries no size in them. Adds a deciding observation; weakens nothing.

**C5.** Section 4.4, C3; section 1, row 2 ("on EXIST-READING for every number of trips"); section 9 (the row of TRIP-PHASE, ROUTE-TURN, EXIST-READING).
- New (C3): "With each option's number read as its average, and the amount that enters the odds read as the squared limit of that average (AVG-AMOUNT: UNTRACED, new; EXIST-READING says when the wave exists, not what amount enters the odds), ..."
- New (row 2): "on EXIST-READING with AVG-AMOUNT, in the limit of many trips, whatever the pace of each option's trips".
- Why: `WHOLE_TURN.md` states EXIST-READING as "the wave exists when its average over trips has a nonzero limit". At finite trip numbers the failing options' averages are not zero (check C-3: the error falls with k and is not zero at k = 1). C3 is a limit statement and stays one; weakens nothing.

**C6.** Section 6.4, "(a frequency read at a place comes to f times it in A's units, A3.2 with the clock rate's definition, `ODDS_GENERAL.md` 4.3)"; section 9, the row A3.2 and the line "Conservation, which part of A3".
- New: "(the own time that passes at option o during A's interval T is f_o T, by the clock rate's definition dτ = f dt; nothing else is used)". Section 9: A3.2 "used in D3 only, through `ODDS_GENERAL.md` 4.3".
- Why: N_o = ν_o τ_o = ν_o f_o T uses the definition only. One premise fewer.

**C7.** Section 6.4, last two sentences; section 15, ALARM 1; section 1, row 4.
- Add to ALARM 1's premises: "ODDS-SHARE with the amount |B_o|² (UNTRACED); and, for "reads against the settled entry", the amounts before the trips as the shares of physical volume (C2-G with P-WAVE-KEPT, UNTRACED)".
- Add after "its odds drop by the square of its clock rate": "With the amounts before the trips p_o w_o and w = 1/f (SA-4's form), the plain-sum odds are the shares of p_o f_o: at every pair of options with equal p and different clock rates the settled order is reversed, not only lowered (check 6.4: 209 pairs). On every rulers, with equal p and w₁ > w₂, the plain-sum order differs from the settled one exactly when w₁f₁² < w₂f₂² (check 6.4g)."
- Why: the alarm as exact as the mathematics. It is stronger than the derivation's sentence and still decides nothing: every premise under it is UNTRACED, and on EXIST-READING with AVG-AMOUNT, or with the trips taken in each option's own time, the settled odds come back (check 6.4).

**C8.** Section 17, item 4: "the time on the particle's own clock is the length of the crossing on the local rulers divided by that speed".
- New: "the time on the clocks at rest at the places it crosses (dτ = f dt) is the length of the crossing on the local rulers divided by that speed".
- Why: D2 integrates dτ = f dt, the rate of a clock at a place relative to A; the particle's own clock is not what D2 reads.

**C9.** Section 17, item 4: "on one distant observer's clock each place's time is longer by 1/f, and the two readings give the same odds only where the clocks agree".
- New: "on one named observer A's clock each place's own time is multiplied by 1/f, and the two readings give the same odds exactly where the occupied options share one clock rate".
- Why: the word list of `THEORY_COMMON.md` section 5 (no word of distance for where a clock rate is read; name the observer); and D3's exact condition (check D-3c).

**C10.** Section 7.1, item 1, after "(take the amount to be the odds before). **DERIVED** (mathematics)."
- Add: "The equivalence with "the shares of one fixed amount per option" is mathematics (Theorem A). Its identity with R028's filter clause ("one function h of its part's share", after the filter) holds with h = id and a filter that keeps the part at every kept option, as `filteredBin` does ("This operation filters labels, not the selected wave.")."
- Why: with a general h the filter clause and the doubling are different statements (check E-1); h(x) = x² keeps every kept ratio and does not add to one (check E-2).

**C11.** Section 7.1, item 2, last sentence.
- Old: "For a filter that removes some routes of an option that stays, the filter clause does not hold in general (B2): CHANCE-LOCAL's "filter" can only mean a filter of whole options, which is what Granularity's filter is on file."
- New: "For a removal of some routes of an option that stays, the doubling does not hold in general (B2), while the odds as shares of the surviving amounts, which B2's proof itself uses, do (check E-4). So the filter clause and the doubling are one statement exactly for filters of whole options, which is what Granularity's filter is on file."
- Why: B2's proof starts from P_R(o) = q^R_o/Z_R.

**C12.** Section 8, the line on question 13; section 1, row 5 ("That clause now follows from CHANCE-LOCAL's per-event clause with AMOUNT-LOCAL and GRAN-OUTCOME (B1)"); section 17, "That half now follows from the other half".
- New (section 8): "**Question 13 (CHANCE-LOCAL).** Its filter clause, read as R028 states it (h of the surviving part's share), is the per-event clause at the event after the filter. Read as the doubling, it follows for Granularity's filter from the per-event clause with h = id (C5: on entry 2.1 on every cut, set aside by msg_1452, or on FAMILY-RICH with entry 2.1 per event; that is, on question 1's premises) and GRAN-OUTCOME, the kept parts being unchanged by `filteredBin`'s definition (4.3); read on the routes, it needs AMOUNT-LOCAL as well (B1). Without h = id, the per-event clause with the odds adding to one at the event before and at the event after does not give the doubling (a general class: every event with two distinct kept shares whose values after the removal are not among the shares before; check E-1). So question 13 now waits on (i) the per-event clause; the doubling waits on (i), on h = id with question 1, and, read on the routes, on AMOUNT-LOCAL, whose deciding observation is named in 7.1 item 4. R028's word "cut": the per-event clause holds h for every cut that is some event's set of options; FAMILY-RICH makes that every cut."
- Section 1, row 5, and section 17: the same, in their words ("That half now follows from the other half, once the function is the share itself, which comes from question 1's premises").
- Why: check E-1 (300 members). **Said in so many words (PHYSICS_RULES item 9):** this narrows the sentence of section 8 (and of section 1 row 5 and section 17), which said the filter clause follows from the per-event clause "with AMOUNT-LOCAL and GRAN-OUTCOME". The mathematics requires the narrowing (E-1), and the derivation's own 7.1 item 2 already carries h = id ("ODDS-SHARE (CHANCE-LOCAL's per-event clause with h = id, C5's premises)"); no premise of general relativity is assumed by it. It also strengthens: on the Collapse's side AMOUNT-LOCAL is not needed.

**C13.** Section 7.2: "One step needs no richness: ChanceCertain, h(1) = 1, follows from entry 2.1 with CHANCE-LOCAL's form on any event whose filter keeps a single occupied option (the kept share is 1)."
- New: "... on any event whose filter keeps exactly one option, occupied (or on any event that keeps one occupied option, when h(0) = 0); it needs one such event."
- Why: an event that keeps one occupied option and one empty one gives h(1) = 1 − h(0) (check E-3).

**C14.** Section 8, the line on question 1: after "either with the per-event clause of question 13" add "and with the exclusivity of outcomes (`one_unit_outcome_is_placement` on its UNTRACED leaves), part of SUM-ONE (`ODDS_GENERAL.md` 3.2)".
- Why: question 1's chain is C5's SUM-ONE; 7.3 names exclusivity, section 8 drops it.

**C15.** Section 1, row 2 ("(the observed dark fringe is of this kind)"); section 4.2, B3 ("This is the dark-fringe subclass of B2. Its observed kind: ..."); section 17, item 3 ("an option can even go from never to sometimes: the dark band that lights up when one slit is closed is of this kind").
- New (row 2 and B3): "the observed dark fringe (provisional) is of the kind in which an option's odds rise when a route into it is removed; zero becoming positive is that kind's extreme member on the anchor's sum with the square (no measured value on file)".
- New (17): "an option's odds can go up, even from never to sometimes on the anchor's sum: the dark band that brightens when one slit is closed is of the first kind".
- Why: `DarkFringe` states "a place where fewer particles arrive with every route open than with one route open alone", not zero. **Said in so many words (PHYSICS_RULES item 9):** this narrows a sentence about what is observed to the observation's own statement. No result of the mathematics is weakened: B2 and its zero-to-positive member stand as mathematics; no premise of general relativity is assumed.

**C16.** Section 11, item 2, "What the mathematics shows".
- Old: "The textbook's conditional reading of a removal stops holding wherever a removed route shares an option with a kept route: there the odds after are not the odds before conditioned on anything, and an option with zero odds can get positive odds."
- New: "The conditional reading of a removal (the odds after are the odds before divided by the kept total) stops holding wherever the removal changes the amount at an option that keeps positive odds while another option with positive odds loses no route (B2): there the odds after are the odds before conditioned on no kept set, and on the anchor's sum with the square an option with zero odds can get positive odds. The premise's second part, a filter on routes as a projection of the wave before the square, gives B1 and B2 both with the square; nothing here shows where that part stops holding."
- Why: "wherever a removed route shares an option with a kept route" is wider than B2: a removal inside options can scale every kept amount by one λ ≠ 1 (check B-T: 411 such cases) or leave an amount unchanged. And the premise named bundles two parts that the mathematics separates (PHYSICS_RULES item 8: name the premise exactly).

**C17.** Section 3.1, AP1's words "a way of [adding up] the paths".
- New: "a way of [measuring] the paths".
- Why: AP1's item is the measure (one number per path; "a path measure"); "adding up" names the sum, which AP1 carries in part (pairs only). The bracket stands for AP1's word, which the word list does not allow.

**Weakening:** none of the seventeen weakens a result of the mathematics. C12 and C15 narrow sentences to their carriers, each said above in so many words with the reason. C1, C6, C7 and part of C12 make statements stronger or premises fewer.

---

## 5. The author's words

Every quotation of msg_1452 in section 0 is word for word (line breaks closed up in the last), including "My but feeling", "Not, let's assume", "An particle" and the double space after "possible paths." The earlier words (msg_75, msg_55, msg_933, msg_935, msg_1447, and the settled entry's "The higher the curvature, the more likely the collapse." of msg_1331) are word for word in their archives. Each is used as a HINT and carries no step.

Where a result reads against his words: ALARM 1 only, with its premises listed and all UNTRACED (C7 adds two and sharpens it). His "it doesn't take all possible paths equally" is neither carried nor excluded (agreed). His doubling holds for Granularity's removal on the premises named (agreed, with C12's h = id). His point 4 is the share of physical volume on EQUAL-DWELL (agreed). No sentence of his is bent to a result, and no result to his words.

---

## 6. PHYSICS_RULES item 8, and the drift toward the textbook in both directions

- **Section 11 names three premises of established physics as premises**, shows what the mathematics does to each, and names the deciding observation (single-route openings; the ratio of two kept options' frequencies with and without a removal; outcomes across a difference of clock rate). Agreed, with C16 for item 2. Agreement with the textbook's conditioning on whole options is stated as no result (agreed).
- **"Cannot" statements:** one, in 3.4; its premise M20 was unnamed there (C3). No other "cannot" rests on general relativity's own description.
- **A sentence of the author's shown:** the doubling enters at B1, derived there on labelled premises, not put in by hand; "more space, more time" enters at D2 by the definition of the clock rate along a crossing at one local speed. Agreed.
- **Both directions of every equivalence** were computed (A-1, A-3, B-T, B-3p, S-1, D-3c), and each claimed class was tried by members (A-2, B-2 with every K, E-1).

## 7. Objections that do not stand (the standing addition of 6 December, 00:13 PST)

The derivation's own list (its section 14), each with the place that answers it; each answer checked:

1. "Adding to one forces the doubling." Answered by A2 (4.1, PO-2); A-2 here.
2. "The doubling needs the particle to take all paths equally." Answered by B1 (4.2) and A3 (5.3); B-1, A-3 here.
3. "Removing paths always doubles the odds of what is left." Answered by B2 and B3 (4.2); B-2, B-3b here; with C1, the class holds the forms without cross terms too.
4. "Granularity removes routes, not options, so B2 governs it." Answered by GRAN-OUTCOME (`DERIVE-OPT.md` 2.2, read at its source) and C2, C3 (4.4).
5. "Curvature makes the common number fail." Answered by D1 (6.1) and 6.3; D-1v here.
6. "More time spent in curved space settles which clock the odds read." Answered by D3 (6.2); D-3c here.
7. "The trip reading shows that curvature lowers the odds." Answered by 6.4 and ALARM 1: only on UNTRACED premises; with C7 the reading reverses the settled order on SA-4's form, and still decides nothing.
8. "This derives CHANCE-LOCAL." Answered by 7.1 item 4; with C12.

Added by this check, each with the place that answers it:

9. "The doubling follows from the per-event clause alone." It needs h = id as well: check E-1, C12.
10. "Single-route openings read the route sizes from the odds." Not on ODDS-SHARE alone: check R-1, C4.
11. "EXIST-READING fixes the amount of a passing option." It fixes existence; the amount is AVG-AMOUNT: C5.
12. "The dark fringe is an observed zero." It is an observed rise: C15.

---

## 8. What is shown, and what is not yet shown

**Shown (mathematics, every finite set of options and routes, every form of the amounts, every metric and rulers; recomputed here):** Theorem A with A1, A2, A3; Theorem B; B2 for every form, with or without cross terms; B3's identity and its two consequences (C2's labels); B4; S1; the trip results C1, C2, C4, and C3 as a limit (C5's premise named); D1 and D3; the arithmetic of ALARM 1 on its premises (C7).

**Derived on named premises (UNTRACED or IMPORT, each labelled):** the doubling for Granularity's filter, with the number 1/(1 − ρ): on the per-event clause with h = id (C5's premises), GRAN-OUTCOME, `filteredBin`'s kept parts, entry 2.1 per event, and on the routes AMOUNT-LOCAL (B1, 4.3, C12). "More own time" along a crossing at one local speed (D2, ONE-SPEED). The share of physical volume from equal own time per unit of physical volume (D4, EQUAL-DWELL, TIME-SAMPLE).

**Not yet understood (exact statements):**
- The size each route's number carries (the measure): nothing on file fixes it; the deciding observation is single-route openings on ROUTE-INDEP with one conversion, or paired openings to different places on ROUTE-INDEP and ODDS-SHARE (C4); none on file.
- The per-event clause of CHANCE-LOCAL: at every event, the odds of an option are one function of its share of the summed amounts (question 13; msg_1447 places it with the Collapse's audit).
- h = id without entry 2.1 on every cut (set aside) or FAMILY-RICH (question 1); the doubling waits on it too (C12).
- AMOUNT-LOCAL for the routes; its deciding observation is named (7.1 item 4), none on file.
- Whether the odds of trips across clock rates read the plain sums or the averages (ALARM 1, sharpened by C7).
- ONE-SPEED for a wave in general (A4); TIME-SAMPLE and EQUAL-DWELL.

## 9. For the author

No new question: questions 13 and 1 are with him, and nothing found here is answered on file. Three things for the report to him: (1) his doubling also waits on the odds being the shares themselves (h = id), which comes from question 1's premises (C12); (2) the trip reading of ALARM 1, if it held, would reverse "the higher the curvature, the more likely the collapse" at every pair of places on SA-4's form, not only lower it; it rests on UNTRACED premises and decides nothing (C7); (3) opening routes one at a time decides "equally" only with one conversion from amounts to arrivals; opening two routes to different places together decides it without one (C4).

## 10. Files

- This report: `docs\wf-born-rule\reviews\CHECK-PATHS-ODDS.md`.
- `docs\wf-born-rule\reviews\scripts\check_paths_odds.py` (sha256 begins d0b824ca82f8493e) and `check_paths_odds_output.txt` (f13ab349963888ee): 32 checks, FAILED: none. One slip of my own script was found and fixed before the last run (a trip number made from rationals was not whole; the multiple of T now uses the product of the denominators); no claim moved.
- No other file changed. Tokens used: about 195 000 of the 350 000 budget.
