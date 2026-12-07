STATE (AXIOMS-B2, Sunday 6 December 2026, written 00:04 to 00:07 PST, by `date`): DONE. Of B2's changes 1 to 4, ONE is decided by the author's msg_1236 5 (b): change 4 (EP-2). Changes 1, 2 and 3 are NOT decided: their Lean is proved and independently checked, but the Lean states less than each change says. Change 5 is written out below for the author, with ALERT C1 beside it. One file changed: `library\edition1_candidate\SECONDARY_AXIOMS_v0.7_candidate.md` (two marks for change 4), backed up first as `SECONDARY_AXIOMS_v0.7_candidate.before_b2.md`. Version 0.6 untouched. No `lake build`; nothing written in a Lean root; no commit, no push.

# AXIOMS-B2: which of B2's changes the author's own words already decide

Short names: GR = `GR\`; T = `GR\theory_repo\`; ED = `T\library\edition1_candidate\`; GEM = `LEAN\gemini\`; LP = the published clone `SITES\lean-proofs\general-relativity\` (head a58d2f8); MY = `LEAN\patterns_codex2\axioms_b2\`.

Read: `T\docs\lib-axioms\SPEC.md` (list for the controlling session, items 1 to 3; list (b), b1 = B2); msg_1236 and msg_1234 word for word (the two archives' copies of msg_1236 are byte-identical); `T\plan\04_QUESTIONS_FOR_CHRIS.md` (B2; Part C, C1); `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` (Parts 10, 11; the B2 lines); ED `FOR_THE_AUTHOR.md`, `CHANGES.md` (1.1 to 1.6, 2.4), the candidate files at every changed place; `T\docs\momentum\SPEC.md` (alarm C1's rows); the five Lean files below, whole at their statements; the reviews REV-7, REV-10, REV-12 (state and 4.2), REV-PAGES (HELD-1 to HELD-5, A6); Document 6's list "The Lean statements used" (section 4, the page of 4 December, 22:12).

## 0. Verdict

| Change | Lean proved, standard axioms | Independent check on file | Lean against the change | Decided by msg_1236 5 (b)? |
|---|---|---|---|---|
| 1 · G3 | yes (6 statements) | REV-7; REV-10 | LESS: one statement of the change has no Lean ("Which clock rate a given distribution gives at every place: Lean proof to come"); and "from A3.1 and A3.2" is carried by the cited theorem only through its definition's label | **NO** |
| 2 · SA-6 | yes (2 statements) | REV-10 | LESS: no Lean states light's speeds in A's units (C f/√(h(u, u)), C f/Γ, C f, C f²); they are algebra on SA-6 with dℓ² = h(dx, dx), which is SA-4's general form, itself still waiting for the author | **NO** |
| 3 · EP-1 | yes (1 statement) | REV-10 | LESS: the same speeds, and "It is C in A's units exactly where f² = h(u, u)", stated by no Lean | **NO** |
| 4 · EP-2 | yes (3 statements) | REV-7 (with its scratch (6)); REV-PAGES HELD-5; REV-12 read the path form | EXACT (one note on its source: section 4.6) | **YES** (marked in the candidate) |
| 5 · A3 in one file | (not covered by his words) | — | — | not his words: section 6, with ALERT C1 |

## 1. The authority, word for word

The author's message (msg_1236, 3 December 2026, about 15:04 PST; `GR\chris_words\msg_1236_2026-12-03_answers_to_the_eight_questions_run_autonomously_list_for_when_i_return_ask_me_about_7.txt`), his words in full:

> 1,2 yes
> 3. Yes, but create a list when can discuss when I return
> 4,5,6,8: yes
> Please ask me about 7.

His words are "4,5,6,8: yes". The text of question 5 is on file only in the session's note under his message (the session's note, not his words): "(b) apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again". So "without asking again" and "when Document 6's Lean proves their general forms" are the session's words, to which he said "yes". The session's question as asked at about 15:02 PST is not on file; the round spec of 15:05 (`GR\specs\PARALLEL_ROUND_1505.md`, line 40) has the same reading ("applied when Document 6's Lean proves their general forms: NOT now"). The earlier condition (msg_1234, about 14:24 PST) is the session's option that he pasted with "hold 1, 2, 5": "the one-body results stay on the page until Document 6 has their general proofs."

The test used here, from the brief: a change is decided only if its Lean is proved (no `sorry`, standard axioms), has an independent check on file, and states exactly what the change says.

## 2. The Lean: proved, standard axioms only

- Every declaration below is in GEM and in LP, and the five files are byte-identical between the two (sha256: AnyClock `b3ac8d51e679b9f5…`, General/Clock `9e41e05226ea48cf…`, General/Scale `1dbcbfb422748e00…`, General/FieldEquations `33fb00b339389276…`, General/Source `842603264e4cf82e…`). Each built `.olean` in GEM is newer than its source.
- `MY\PrintAxioms_B2.lean` (imports the five modules; `lake -d LEAN\gemini env lean`), exit 0, output `MY\PrintAxioms_B2.out.txt`: each of `clockStep_from_conservation`, `clock_eq_exp_neg_fdr_integral_path`, `joined_rods_from_bridge`, `light_path`, `conserved_iff_clock_curvature_totals`, `law_from_point_amount`, `bridge_between_two_places_at_rest`, `clock_compare_one_iff_fdr_integral`, `clock_lt_one_of_g_pos`, and `clockStep_from_closed_total`, depends on `[propext, Classical.choice, Quot.sound]` only.
- The copies `MY\copy_AnyClock.lean`, `copy_General_Clock.lean`, `copy_General_Scale.lean`, `copy_General_FieldEquations.lean`, `copy_General_Source.lean` (sha256 equal to the sources), each compiled from source with the same command: exit 0 each (`MY\copies_compile_summary.txt`); no error, no `sorry` warning (only deprecation warnings); every `#print axioms` line of the five files (4, 13, 30, 38, 6 lines) is `[propext, Classical.choice, Quot.sound]`. The files' text holds `sorry`, `admit` and `axiom` only in their "Certified module" sentences.
- Line numbers today (GEM = LP): Clock.lean 330 (`clockStep_from_conservation`), 232 (`clockStep_from_closed_total`); AnyClock.lean 89, 103, 138; Scale.lean 584 (`_at_rest`), 716 (`joined_rods_from_bridge`); FieldEquations.lean 654, 1111; Source.lean 387.

## 3. Changes 1 to 3: not decided, and why

### 3.1 Change 1 · G3

**The change, word for word** (ED `FOR_THE_AUTHOR.md`, item 1): "**G3** ("Gravity is conservation acting on clocks and rulers"): its mathematics takes the general form that the published axioms page already carries. The clocks: the clock step from A3.1 and A3.2, and f(x) = exp(−I) along every path out to infinite distance. The rulers: the factor Γ along the motion of a family of observers in free motion and none across it. Light: a path of light meets law (F) exactly when it is a null straightest path. The clock rate from the distribution: conservation through every box holds exactly when the time–time curvature totals over 4πG equal the amount totals, with the law each observer writes. Each statement has its Lean, and each Lean is among the statements Document 6 uses. This replaces the values for one body (f² = 1 − L/r, B = 1/f; light's speeds near one body)." Its full new text: `CHANGES.md` P-4; in the candidate, `PRINCIPLES_DRAFT_v0.7_candidate.md` lines 149 to 154.

**Lean, check, and comparison, statement by statement:**

| The change's statement | Lean (file:line) | Check | Against the change |
|---|---|---|---|
| The clock step ∇ₓf = g/C², g = f · w, "from A3.1 and A3.2" | `clockStep_from_conservation` (Clock:330) | REV-10 2.1, AGREE AFTER R10-01 to R10-04 | LESS. Its hypothesis is `BalanceOn`, which is the clock step multiplied by μC² by definition; REV-10 (section 1, item 1): "the step from A3.1 to it is in the derivation, not in Lean". The step is in Lean in `clockStep_from_closed_total` (Clock:232, added by R10-01), with the hypothesis `hrest` (P6: every other entry has derivative zero in the probe's place; "at the moment", STUB-AT-ONCE), which the change does not cite and whose hypothesis it does not name |
| f(x) = exp(−I) along every path out to infinite distance | `clock_eq_exp_neg_fdr_integral_path` (AnyClock:138) | REV-7 2.2 and scratch (6) | EXACT |
| The rulers h = 1 + (Γ² − 1) n n for every family let go at rest where the clock rate is f_P, with a time shared with the platforms | `joined_rods_from_bridge` (Scale:716) | REV-10, AGREE AFTER R10-13 to R10-15, R10-17, R10-26 (a), R10-29 | EXACT as mathematics (the Lean holds for every family with the bridge's speed; reading its inner product as the free observers' rods is premise 4, HINT, and special relativity at the place, IMPORT reduced: labels the Lean states and the sentence does not) |
| Light: a path with h(v, v) = C²f² meets law (F) exactly when it is a null straightest path, for clock rates and rulers of the place alone | `light_path` (FieldEquations:1111) | REV-10 8.2, AGREE AFTER R10-21 | EXACT (at each moment of the path; law (F)'s labels, including R as a HINT, msg_1243, are in the change) |
| Conservation through every box exactly when the time–time curvature totals over 4πG equal the amount totals; the law each observer writes, one G | `conserved_iff_clock_curvature_totals` (FieldEquations:654); `law_from_point_amount` (Source:387) | REV-10 8.1, AGREE AFTER R10-19, R10-20; REV-10, AGREE AFTER R10-18 | EXACT (the hint H-P and the observation at infinite distance are named in the change) |
| "Which clock rate a given distribution gives at every place: Lean proof to come: General/Clock.lean" | **none** | — | **No Lean.** This is the general form of what the replaced one-body line (f² = 1 − L/r) gave: the clock of a given arrangement. FOR_THE_AUTHOR says it in so many words: "no general Lean gives the clock rate of a given distribution yet". The change's own sentence "Each statement has its Lean" does not hold for this line |

**Why not decided.** The condition under his "yes" is that Document 6's Lean proves the general forms. For the part of G3 that the one-body clock was, the clock rate of a given distribution, no Lean exists yet, so the condition is not met for change 1 as a whole, and the Lean states less than the change says. Change 1 stays with the author under B2.

### 3.2 Change 2 · SA-6

**The change, word for word** (FOR_THE_AUTHOR, item 2): "**SA-6** (light moves at C): its heading reads "at the observer's own place" for "at one place", and light's speed in the units of the observer at infinite distance becomes the general form: C f/√(h(u, u)) along a direction u; on the rulers of the bridge, C f² along the motion of the observer let go at rest at infinite distance and C f across it; and its paths, the null straightest paths. This replaces the speeds near one body." New text: `CHANGES.md` S-3 and S-4; candidate `SECONDARY_AXIOMS_v0.7_candidate.md` lines 388 and 395.

**Lean:** `light_path` (FieldEquations:1111; the paths) and `bridge_between_two_places_at_rest` (Scale:584; the factor Γ of the rulers along the relative motion, none across it). Proved (section 2). Check: REV-10 (8.2; and "`bridge_between_two_places_at_rest` (SC:576). True; every conjunct").

**Against the change: LESS.** No Lean statement states the speeds C f/√(h(u, u)), C f/Γ, C f or C f²: they are algebra on SA-6 (a definition) with the rulers. The edition says so itself (`CHANGES.md` 1.1, row SA-6: "no Lean statement states them"), and the independent review of the pages held this entry on that ground (REV-PAGES HELD-3: "Condition: NOT MET. No public Lean states the speed of light in A's units for every arrangement"). A search of GEM for any theorem on light's speed finds only `far_reads_local_light` (GlobalForms:56), which is written for rulers stretched by 1/f along the force and none across it, not for every h. Further: the change writes the rulers as dℓ² = h(dx, dx), which is SA-4's general form, and SA-4's general form is the first of the five items still waiting for the author (FOR_THE_AUTHOR, "Entries that still wait for you", item 1). The heading's new words ("at the observer's own place") carry no claim of their own. Not decided.

### 3.3 Change 3 · EP-1

**The change, word for word** (FOR_THE_AUTHOR, item 3): "**EP-1** ("The speed of light is the same for every observer, everywhere"): the same general form replaces three lines of values near one body, among them a speed of zero at r = L." New text: `CHANGES.md` S-5; candidate line 745: "In A's units it moves at C f/√(h(u, u)) along the grid direction u: C f² along the motion of the observer let go at rest at infinite distance and C f across it, on the rulers of R13. It is C in A's units exactly where f² = h(u, u). Its paths, for every clock rate and every rulers that are functions of the place alone: the null straightest paths of −C²f²dT² + h ([`light_path`]…)."

**Lean:** `light_path` only. Proved; check REV-10 8.2. **Against the change: LESS**, as for change 2: the speeds and "It is C in A's units exactly where f² = h(u, u)" are stated by no Lean (REV-PAGES HELD-4: "Condition: NOT MET (as HELD-3)"). Not decided.

## 4. Change 4 · EP-2: decided

### 4.1 The change, word for word

FOR_THE_AUTHOR, item 4: "**EP-2** ("A frame's origin can be moved anywhere"): the clock f(x) = exp(−I), below 1 exactly where I is above zero, replaces √(1 − L/r) < 1 near one body."

Its new text (`CHANGES.md` S-6; candidate `SECONDARY_AXIOMS_v0.7_candidate.md` line 756, unchanged by this task): "A clock at the place x runs at dτ/dt = f(x) = exp(−I), with I the integral of f · dr along a path from x out to infinite distance, with the clock step on it, f > 0 and the integrand continuous on it and f → 1 at infinite distance: below 1 exactly where I > 0 ([`clock_eq_exp_neg_fdr_integral_path`]…, [`clock_compare_one_iff_fdr_integral`]…), and below 1 at every place of a path out to infinite distance along which the acceleration that holds an observer on a platform, taken along the path, is positive ([`clock_lt_one_of_g_pos`]…)."

### 4.2 The Lean

- `Proofs.AnyClock.clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean:138): for every real normed space of places, every clock rate f, every g and every path γ with velocity γ′ on [a, ∞): with the clock step ∇f = g/c² at the places of the path, f > 0 there, the integrand g(γ s)(γ′ s)/(c² f(γ s)) continuous on [a, ∞), f → 1 at infinite distance (`Tendsto f (cocompact E) (𝓝 1)`) and the path going out to infinite distance (`Tendsto γ atTop (cocompact E)`): the integral of f · dr has a limit I, and a real number is that limit exactly when f(γ a) = exp(−I).
- `Proofs.AnyClock.clock_compare_one_iff_fdr_integral` (AnyClock.lean:89): with the same hypotheses read along the path's parameter and I that limit: f(a) < 1 ⟺ I > 0, f(a) = 1 ⟺ I = 0, f(a) > 1 ⟺ I < 0.
- `Proofs.AnyClock.clock_lt_one_of_g_pos` (AnyClock.lean:103): with the clock step along the path, c ≠ 0, g > 0 on [a, ∞) and f → 1 as the parameter goes to infinity: f(r) < 1 at every r ≥ a (no sign of f and no continuity asked).

### 4.3 Proved

Section 2: standard axioms only, from the built library and from a copy compiled from source; no `sorry`.

### 4.4 The independent check on file

- **REV-7** (`GR\reviews\REV-7.md`, 3 December 2026, section 2.2): O3 with `clock_compare_one_iff_fdr_integral` and `clock_lt_one_of_g_pos`: "Verdict: GENERAL"; module verdict AGREE AFTER THE LISTED CORRECTIONS (R7-01 to R7-08: none changes either statement; its plain words of the two statements match today's file). The path form is REV-7's scratch (6), `clock_eq_exp_neg_fdr_integral_path` (`GR\reviews\REV-7_scratch_Rev7Check.lean`:167), compiled by the reviewer; the library's statement is that statement with the three distance coordinates replaced by every real normed space, the same hypotheses and the same conclusion (a statement for a wider class, by the same proof). REV-12 (section 2.1, on `tendsto_fdr_integral_atTop`) read the library's path form in the public copy: "Its general form along any path of any arrangement in any real normed space is AnyClock's `clock_eq_exp_neg_fdr_integral_path` … (REV-7)".
- **REV-PAGES** (`GR\reviews\REV-PAGES.md`, HELD-5): this sentence, word for word the page's, against the public Lean at 8e89190: "Condition: MET by the public Lean now: `clock_eq_exp_neg_fdr_integral_path`, `clock_compare_one_iff_fdr_integral`, `clock_lt_one_of_g_pos` (AnyClock.lean, PROVED, REV-7), with the clock step DERIVED (`clockStep_from_conservation`)." AnyClock.lean has not changed since (file of 3 December, 14:57; sha256 above).

### 4.5 Against the change: EXACT

- "dτ/dt = f(x)": the clock rate as SA-4 defines it (DEFINITION).
- "f(x) = exp(−I), with I the integral of f · dr along a path from x out to infinite distance, with the clock step on it, f > 0 and the integrand continuous on it and f → 1 at infinite distance": `clock_eq_exp_neg_fdr_integral_path`, hypothesis for hypothesis (the clock step on the path; f > 0 on it; the integrand continuous; f → 1 at infinite distance; the path out to infinite distance), conclusion for conclusion.
- "below 1 exactly where I > 0": `clock_compare_one_iff_fdr_integral`, first conjunct, for the clock read along the path's parameter. The step from a clock on space to the clock along the path is the derivative of a composite function, the step inside `clock_eq_exp_neg_fdr_integral_path`'s own proof; REV-7 reads the parameter as any path of any arrangement for that reason (each path an instance, by the derivative of a composite function).
- "below 1 at every place of a path out to infinite distance along which the acceleration that holds an observer on a platform, taken along the path, is positive": `clock_lt_one_of_g_pos`, with g the holding acceleration along the path and the sentence's clock step and limit at infinite distance; the Lean asks less (no sign of f, no continuity), so it states at least the sentence.
- Nothing in the change goes past these three statements, and nothing in them is left out of the change.

### 4.6 One note on the source of the third Lean (the controlling session's to weigh)

The condition under his "yes", as the session wrote it, says "Document 6's Lean". `clock_eq_exp_neg_fdr_integral_path` and `clock_compare_one_iff_fdr_integral` are in Document 6's list (6.1). `clock_lt_one_of_g_pos` is not in Document 6 (0 occurrences in the page of 4 December, 22:12): it is Document 1's general Lean. REV-PAGES raised the same point for the author (A6), and the candidate's own header says it. Its clause is the second clause applied at each place of such a path wherever the first clause's hypotheses hold (f > 0 and a continuous integrand: a positive integrand makes I > 0, so f < 1 by `clock_compare_one_iff_fdr_integral`); that step is not stated in Lean. By the brief's test (proved, checked, exact) change 4 is decided, and it is marked so. If the session reads "Document 6's Lean" strictly, the mark under the changed line is the one place to reverse (section 7).

### 4.7 Premises, laws, and the premise of general relativity it touches

| Premise of change 4's Lean | Label |
|---|---|
| The clock step on the path, ∇f = g/C² | DERIVED from A3.1 and A3.2 (`clockStep_from_conservation`; `clockStep_from_closed_total` for A3.1 as the constancy of the complete amount, with P6 and "at the moment" STUB-AT-ONCE named) |
| f → 1 at infinite distance | DEFINITION (the units of the observer A at infinite distance) |
| f > 0 on the path; the integrand continuous | mathematics |
| The path goes out to infinite distance | mathematics (the class of the statement) |

Law list: none. Unreviewed laws and imports it rests on: none. The premise of general relativity it touches is EP-2's own: space and time are the same at every place, so a frame's origin can be moved anywhere. It stops holding exactly where the integral of f · dr out to infinite distance is not zero (f ≠ 1); the burden is on that premise. Nothing in this entry was made weaker: the change replaces a value for one body by the statement for every place and every path.

## 5. What the changes not decided say, and that nothing is weakened (no watering down)

Changes 1, 2 and 3 stay as the candidate writes them; no word of theirs was changed, and no result of theirs is called "not derived". What this report says of them is only that the author's yes of msg_1236 does not yet cover them, for the reasons in section 3, so they stay under B2's question. The candidate's own statement of what the general forms say less than v0.6 (FOR_THE_AUTHOR: "these four entries no longer state the clock of one body in their mathematics, and no general Lean gives the clock rate of a given distribution yet") stands for change 4 too: EP-2 no longer states √(1 − L/r) < 1 for one body; the general form gives f(x) = exp(−I), below 1 exactly where I > 0.

Premises the not-decided changes rest on, named: law (F) with R (HINT, msg_1243) and special relativity at a place (IMPORT, reduced) in change 1's light paragraph and changes 2 and 3's paths; premise 4 (HINT) in the reading of the rulers; H-P (HINT) and the observation at infinite distance (OBSERVED) in the law each observer writes; SA-4's general form (waiting) in changes 2 and 3's speeds.

## 6. Change 5, for the author, with ALERT C1 beside it

> **Change 5 of the candidate edition of the axioms: A3 in one file. It needs your yes or no.**
>
> **What it is.** The conservation laws (A3) are written out twice in version 0.6: in the principles draft and in the file A3_AND_P0. The two copies differ in one place: only the principles draft has the sentences on momentum at a Collapse (MOMENTUM-1), among them "Linear and angular by one condition (msg_1096: "I forgot that there are two types of momentum. Both using the same logic.")". Change 5 makes A3_AND_P0 the one place that holds A3, with those sentences copied word for word; the principles draft then points to it. Your words of 3 December (msg_1236) do not cover this change: their part (b) named G3, AN-5, SA-6, EP-1 and EP-2 only.
>
> **ALERT C1, beside it (found 4 December, 13:25 PST; told to you, not asked).** The momentum sentence that change 5 would carry, "Linear and angular by one condition", and your approved central result 11, "At an overlap the odds skew away from each other, and one condition keeps both the centre of energy and the moment about every point", hold for two bodies with options at one moment, not for N bodies. Your later words lead: "Also, we shouldn't have one body, or two bodies. It should always by N bodies." (3 December). What the mathematics gives (`docs\momentum\derive\MOMENTUM_GENERAL.md`, checked in `docs\momentum\reviews\CHECK-MOM.md`; every claim recomputed in exact arithmetic):
> - The centre of energy: for N bodies and any joint odds it moves by exactly −k(X_R − X₀), so one condition, X_R = X₀, keeps it.
> - The moment about every point is zero exactly when X_R = X₀ AND S = 0, with S = Σ_a E_a (centre_a − X₀) ∧ (m_a − X₀).
> - For two bodies with options at one moment, S = 0 follows for every joint odds: your sentence holds there, and for N bodies whose removed means are all at one place.
> - For every N of 3 or more it does not follow: there are joint odds that keep the centre of energy while the moment is not zero about any point (the three-body example gives (0, 0, 2/9)).
> - On whole-history options (the options that carry motion), it fails for two bodies as well.
> - One condition that keeps both for every N at one moment: every body's removed mean at the centre of energy. It is enough, but not "exactly when".
> - Premises: no IMPORT and no unreviewed law; UNTRACED: FILTER-ODDS's premises, ONE-MODE, PHASE-DENSITY, APART-PASSES. The Lean the sentence cites, `one_condition`, is written for two bodies. What is not yet understood: whether the odds the Collapse and Granularity give contain, for three or more bodies, a member that keeps the centre of energy with S not zero.
> Your sentence is not changed anywhere.
>
> **The question:** May A3 have its one holder, A3_AND_P0, with the momentum sentences copied word for word as they stand, and alert C1 noted beside them? Default until you answer: nothing changes; version 0.6 stays the source, with A3 in two files.

## 7. What this task changed, and what is now out of date

- **Backup:** `ED\SECONDARY_AXIOMS_v0.7_candidate.before_b2.md` (sha256 `1615fb3f52fb5c77fc6ecc4bd3ce00065f121ed85a78e8506255d00cb211e0ae`, the value in `ED\MANIFEST.json`, so the candidate had not changed since 4 December).
- **The marks** in `ED\SECONDARY_AXIOMS_v0.7_candidate.md` (now sha256 `d3cbbc6c3267af4a36db0652144bef3f1d4dda374b3949f52d8996194d116fb9`, 1024 lines):
  - line 757, a new line under the changed line 756 (which is byte for byte as before): "*Decided by the author's msg_1236 5 (b); Lean: `clock_eq_exp_neg_fdr_integral_path` and `clock_compare_one_iff_fdr_integral` (AnyClock.lean; both in Document 6's list, 6.1), `clock_lt_one_of_g_pos` (AnyClock.lean; Document 1's general Lean, not in Document 6's list); check: REV-7 (section 2.2, GENERAL; the path form is its scratch (6)) and REV-PAGES HELD-5 (this sentence against the public Lean). Marked by AXIOMS-B2, 6 December 2026: B2's change 4; this file becomes the source only when it is released.*"
  - line 11, the header's EP-2 bullet, one sentence added at its end: "**Decided by the author's msg_1236 5 (b); Lean: `clock_eq_exp_neg_fdr_integral_path`, `clock_compare_one_iff_fdr_integral`, `clock_lt_one_of_g_pos`; check: REV-7, REV-PAGES HELD-5** (marked by AXIOMS-B2, 6 December 2026; the mark is also under the changed line)."
- **Not edited, and now out of date by those marks** (for the edition's next run, not changed here): `ED\MANIFEST.json` (the sha256 and bytes of the secondary file); `ED\CHANGES.md` 1.5 (its line check gives the candidate 1024 lines; the mark adds one) and S-2 (the header note's new text). `FOR_THE_AUTHOR.md`, the principles and A3 candidate files, version 0.6, the page and every Lean root: untouched.
- **MY** holds the copies, `PrintAxioms_B2.lean`, and the outputs (`PrintAxioms_B2.out.txt`, `copy_*.out.txt`, `copies_compile_summary.txt`).

## 8. Findings for the controlling session

1. **Changes 1 to 3 stay with the author under B2**, each with the reason in section 3. If the session wants change 1 decided by his words, two things are missing: the Lean of the clock rate of a given distribution (the stub in General/Clock.lean), and the citation of `clockStep_from_closed_total` beside `clockStep_from_conservation` for "from A3.1 and A3.2". For changes 2 and 3: a Lean statement of light's speed in A's units for every h, and the author's word on SA-4's general form (B2's waiting item 1).
2. **Line anchors in the candidate's links are out of date** for four names (the gemini root and the public clone agree on the new lines): `clockStep_from_conservation` #L323 → 330, `joined_rods_from_bridge` #L714 → 716, `bridge_between_two_places_at_rest` #L582 → 584, `law_from_point_amount` #L386 → 387. Change 4's anchors (AnyClock #L138, #L89, #L103) are right. Not changed here.
3. **Two alerts carry the name C1.** `lib-axioms` SPEC T.3.2 and T.5 call the ROLLS-OCCUR degeneracy "alert C1" (from CHECK-DRAFT-COLLAPSE-DECAY's C1); 04 Part C calls the momentum alarm "C1". This report's ALERT C1 is the momentum one (04 Part C), as the brief names it.
4. **The brief's short form of ALERT C1** ("holds only for two bodies") is stated in section 6 at its exact scope: two bodies with options at one moment (and N bodies whose removed means are all at one place); on whole-history options it fails for two bodies as well.
5. The SPEC's item 2 for the controlling session ("his word already decides [changes 1 to 4] on that condition") is narrower in fact: one of the four meets the condition today.
