# CHECK-DERIVE-OPT · the independent check of `object-granularity` a5 (`derive\DERIVE-OPT.md`)

**State:** DONE. Sunday 6 December 2026, work 02:34 to 03:00 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the derivation uses A3.1, A3.2 and `moving_observer_reads`; no causal boundary and no value of a clock rate enters it, and none enters this check). Template: T2 of `specs\THEORY_STEP_BRIEFS.md`, with T1 of `...\GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points, in its order); the standing additions of `THEORY_STEP_BRIEFS.md` (00:13 PST) and `specs\SERIES_WAVE_1_MESSAGES.md` (01:15 and 01:52 PST) kept: every search was inside a named project folder. **Verdicts on 20 statements:** AGREE 5, AGREE AFTER CORRECTION 13, DOES NOT AGREE 2 (S4, F1's odds "exactly when"; S7, NF "DERIVED"). **Corrections:** 22 (section 8). **Lean:** the copy of `DeriveOpt.lean` (SHA-256 `24aeef8f…ad1a`, identical to the scratch) compiles with `lake -d LEAN\patterns env lean` from `LEAN\patterns_codex2\check_derive_opt\`: exit 0, 21 statements, each on `propext`, `Classical.choice`, `Quot.sound` only; the same copy with the checker's 9 statements appended (`CheckDeriveOpt.lean`, SHA-256 `65d40c20…9b77`) compiles, exit 0, no error, no `sorry`, the 9 on the same three axioms (deprecation warnings only). **Scripts:** `CHECK-DERIVE-OPT_work\` (section 13). No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no file changed but this report and the work folder; the axioms source v0.6 and the registry were read, never edited. **Next:** the corrections (a fix round of DERIVE-OPT), then T3, the freeze of D-1 to D-10 and OPT-1 to OPT-3; the cross-document item C7 (with DERIVE-GRAIN-PREMISE) to the controller.

**Read** (about 2 600 lines, large files by headings and named parts): the brief; PHYSICS_RULES 7 to 14; PROOF_GATE whole; GR_PROMPT whole; THEORY_COMMON whole; T2, T1 of the series file, the hint loop, both standing additions; DERIVE-OPT whole and its `scripts_opt\` (the Lean, both scripts and their outputs); `object-granularity` SPEC to line 141 (3.4, 3.5, 3.7, the lists, E1, E2); `ConservationAxiom.lean` whole; `CollapseAxiom.lean` by declaration; `DefinedOptions.lean` lines 25 to 60, 120 to 225; `OddsJoin.lean` (`PhysVolOfOption`, `RegionAction`, `filtered_odds`); `Decay.lean` (`Complete`, `Family`, `Event`, `Candidate`); `MinimumScale\Pairing.lean` (`Packet`) and `LeastStep.lean` by search; `LEAST-STEP-2\RESULT.md` section 6; `CurvedOdds.lean` lines 90 to 125; `FREEZE-GEO-DEFS.md` sections 1.1, 3.1, 4.1 to 4.4, 7 and `FreezeGeoDefs.lean` lines 172 to 216, 596 to 715, 900 to 999; DERIVE-C2 lines 15 to 49, 95 to 146 by search; DERIVE-FUSION-A1 lines 46 to 76; DERIVE-TICK and DERIVE-GRAIN-PREMISE by search (SUCC-OPT, S-BAND, 4.9); `MOMENTUM_GENERAL.md` by search (FILTER-ODDS, FILTER-ODDS-G, PHASE-DENSITY); `PRINCIPLES_DRAFT_v0.6.md` lines 20 to 79, 140 to 151; the registry `THINGS_THAT_JUST_ARE.md` lines 30 to 69; `AXIOM_STANDING_WAVES_v0.5.md` lines 59 to 64; `AXIOMS_AND_PREMISES_v0.3.md` by search (4.3, registry 3.4); `OBJECT_COLLAPSE_v0.3_candidate.md` M-5, X-2; `OBJECT_GRANULARITY_v0.3_candidate.md` GRN-OPT; the author's msg_865, msg_917, msg_919 whole, and every quotation of DERIVE-OPT against both archives (script).

---

## 0. The verdicts in brief

| No. | Statement (DERIVE-OPT's place) | Verdict |
|---|---|---|
| S1 | What an option is: a label with its outcome and the wave's part (D-2, D-3; 0 item 1; 2.1 to 2.4) | AGREE |
| S2 | `passes` from 𝒜 (D-1, D-5, D-6); K-X.15 closed in form (0 item 2; 2.3) | AGREE AFTER CORRECTION (C1) |
| S3 | The two definitions on file: a cell is the set of options whose place lies in it; one set exactly when each region holds at most one option; where they differ, a region's odds are the sum of its options' filtered odds (0 item 3; 2.5; 3) | AGREE AFTER CORRECTION (C2) |
| S4 | "F1's odds of the region taken with no filter ... differ from this exactly when some region holds an occupied option with q > 0 that the filter removes" (3) | **DOES NOT AGREE** (K1; C3) |
| S5 | What decides: the option has to be (a) (3) | AGREE AFTER CORRECTION (C4) |
| S6 | Momentum's FILTER-ODDS-G DERIVED "for every finite refinement" (0 item 3; 3 (iii); 8; 11; 18 item 12) | AGREE AFTER CORRECTION (C5) |
| S7 | NF, registry 2.2's second clause in mathematics, "DERIVED from the standing-wave axiom with c2 and c5", holding "for every choice" of TRIP-DOMAIN (0 item 4; 4.1) | **DOES NOT AGREE** (K2; C6, C7) |
| S8 | NF is not empty: a filter on the parts of a space is a different filter (4.1) | AGREE (strengthened to states: K2) |
| S9 | D-SPACE against D-JOINT: order and the exact class (0 item 5; 4.2) | AGREE |
| S10 | One verdict for every observer (0 item 6; 5) | AGREE |
| S11 | The filter is not the step; defining options and `passes` does not make NEAREST a theorem (0 item 7; 6) | AGREE AFTER CORRECTION (C9) |
| S12 | `wf-born-rule` C6: the part's action at a region is ∫_B\|ψ\|²; REGION-ACTION with c = 1/V; the bins (0 item 8; 7) | AGREE AFTER CORRECTION (C10, C22) |
| S13 | Each place on file uses the definition as written, with four exact mismatches (0 item 9; 8) | AGREE AFTER CORRECTION (C11) |
| S14 | DA T-09: how (c) and (d) come from (a), the tensor (2.7) | AGREE AFTER CORRECTION (C12) |
| S15 | The empty outcome passes vacuously and is removed by A3.1 (2.3; 9) | AGREE AFTER CORRECTION (C13) |
| S16 | The five premises of established physics, P1 to P5 (12) | AGREE AFTER CORRECTION (C14 to C18) |
| S17 | The gate: N = 3, S = W = T = 0, ten definitions (0 item 10; 13; 14) | AGREE AFTER CORRECTION (C19) |
| S18 | What is not yet understood, items 1 to 8 (15) | AGREE AFTER CORRECTION (C6's item 9) |
| S19 | The author's words, every quotation exact (1; 4.1; 6; 17; 20) | AGREE (C20 labels one quoted line as the assistant's) |
| S20 | The question for the author (20) | AGREE AFTER CORRECTION (C21: it hands him a premise to confirm; allowed form given) |

---

## 1. The premise table audited (before any recomputation)

Every row of DERIVE-OPT section 10, its label against its source, then what came in silently.

| Row | Label given | Audit |
|---|---|---|
| the standing-wave axiom | AXIOM (msg_1047) | holds: `PRINCIPLES_DRAFT_v0.6.md` line 27, wording found in msg_1047 |
| registry 2.1, 2.2, 2.3 | the registry's (‘just is’) | holds; 2.2 quoted exactly in section 2, S7 |
| EVENT-FORM | DEFINITION (X-2 FIXED) | holds: `OBJECT_COLLAPSE_v0.3_candidate.md` line 469, "One label for every block and frame (convention) \| FIXED" |
| c2, c5, c3 (frozen) | DEFINITION | holds; the six copied declarations are code line for code line those of `FreezeGeoDefs.lean` (own script `frozen_compare.py`: ALL SAME) |
| D-1 to D-10 | DEFINITION (new) | holds as definitions; D-1's sentence "on an internal block `some a` this is 𝒜_a" holds only on data that tie `values` and `cycles` to the Form (C1) |
| TRIP-DOMAIN | NOT FIXED (an argument) | holds for D-5 and D-6 (the domain test is an argument); **not** for NF, whose step (4) fixes the part of TRIP-DOMAIN that says which waves of one space make trips (S7) |
| PRODUCT-RETURN | UNTRACED | holds |
| ADD-READ | DERIVED for Σ c_j\|b_j\|² on disjoint mode sets | holds; proved here for the packet action, `partAction_sum` |
| AN-1 | OBSERVED, used as the anchor | holds |
| the three chance premises; SOUND | UNTRACED | hold |
| FIBRE-ASSEMBLY, PIECE-ROUTES, REPEATED-FACTOR | UNTRACED | hold |
| Conservation, ROLLS-OCCUR-AT, `COUNT-FORM` | AXIOM (A3); UNTRACED as formal readings | hold; `COUNT-FORM` carries the empty-outcome step and should be named at that step (C13) |
| A3.2, the clock rate's definition, `moving_observer_reads` | AXIOM; DEFINITION; proved, review pending | hold |
| A3 (MS), A4 (MS), SUCC-OPT | UNTRACED | hold |
| NEAREST | AXIOM (the author's label, msg_1102) | holds |
| WAVE-ON-PLACES; CANON-PROFILE | DEFINITION (slot), NOT FIXED; UNTRACED | hold |
| the volume half | UNTRACED | holds, and it is REGION-ACTION restated on the regions (S12) |
| P-WAVE-KEPT, `PhysVolOfOption` | UNTRACED; DEFINITION form | hold |
| FIN-PART | UNTRACED (a registration) | can be met for every wave and every n ≥ 1 (`fin_part_satisfiable`): a choice of bins, DEFINITION (C22) |
| the author's words | HINT | hold; none carries a step |

**What came in silently (T1 point 1).**
- **TRIP-WHOLE** (S7): that on each internal space only the whole state's turn (or the joint return of all spaces) is a tested cycle. Used at NF's step (4), "whatever it selects, it selects among (2)'s readings, so NF holds for every choice of it". Not in the premise table. Its source is the registry's clause itself (‘just is’) with msg_917 as HINT; its formal reading is assistant-written, so UNTRACED, as ROLLS-OCCUR's is.
- **One place per option** (S3): `regionOf (place : O → P)` takes one place per option; an option with N wholes has N places (D-8). Needs the configuration (C2).
- **The profile held fixed across measures** (S12): the part's action ∫_B\|ψ\|² dν is read "on the measure and rulers of the observer who reads it" (2.5), and section 5 says an action is the same number for every observer; with ψ fixed, two measures give two numbers (check K4). The derivation does not say how the profile changes with the measure (C10).
- **REFINE** (S6): momentum's P₀ and g are the sums and the passShare of a finite refinement that meets FILTER-ODDS. Needed for FILTER-ODDS-G; momentum's share is made by a continuum of phases (C5).

**The conservation laws.** A3.1 enters only for the empty outcome (with `COUNT-FORM`); A3.2 for the observers (5) and the actions of parts (7); A3.3 and A3.4 are not used. No one number for the amount of energy is carried from one observer to another; no zero divergence is used; no description of a region from general relativity; no straightest path; no delay ("one label for every block and frame"); no place singled out; L is not used. An older document as a source: DERIVE-C2-FDR (under check) is "read, not relied on", but P2's deciding observation is its (i): marked in C15. The first paper is not used.

**Law list (DERIVE-OPT section 11).** "Granularity removes options; the collapse rolls among what is left": carried by D-2 to D-7 with `positive_odds_iff` on the chance premises, holds. "no finer than an internal space": its row says "NF, DERIVED from the AXIOM, c2 and c5"; it is not derived (S7; C6). FILTER-ODDS: holds. FILTER-ODDS-G: its row says "DERIVED here ... for every finite refinement"; its pass-share half only, with REFINE (C5). The others hold.

---

## 2. The statements, one by one

**S1. What an option is. AGREE.** D-2 is `Options W Fr O V := (outcome : O → Family W Fr, part : O → V)`, general in O, V, the blocks, the frames and the number of wholes (`Family.count` any natural number). The argument of 2.2 (a label carries no state; a region of places carries no internal state; Granularity's test reads a state on a block, so what it can remove is an outcome) rests only on the types on file: `Decay.Event` (`support`, `count`, `component`), `Whole`'s quantifiers, F1's cell. Its "cannot" (T1 point 7) was listed against its premises: they are the types, and no description from general relativity enters. The narrowing against the SPEC's "as places of M^{3,1} with their blocks" is listed by the deriver (section 20) and is carried by the type of the test.

**S2. `passes` from 𝒜. AGREE AFTER CORRECTION (C1).** `passes_iff_admitted` is `Iff.rfl` and says what its words say. The tie K-X.15 asks for ("from `passes` and `Decay.Granularity.values` to 𝒜_a") has two steps; D-6 makes the first (`passes` from `values` and `cycles`). The second is not made: `GranularityOver` (frozen c3, `FreezeGeoDefs.lean` line 921) takes no `Geometry`; no structure field ties `values (some a)` to the admitted profiles of `G.form a x` or `cycles (some a)` to its `turn`. So D-1 is the compact line's 𝒜_a = {w ∈ 𝒲_a ∩ T_a : e^{2πiJ_a(w)/s} = 1} only on data with `values (some a) = 𝒲_a ∩ T_a` and `cycles (some a) w = {J_a(w)}`; the second equality is TRIP-WHOLE (S7).

**S3. The inclusion and where the two definitions differ. AGREE AFTER CORRECTION (C2).** Recomputed (`check_opt.py` (K1a), 5000 exact members; `region_filtered_odds` compiled): the filtered odds of a region are its pass share times its total over the same summed over the regions, for every finite set of options, every q ≥ 0, every filter and every map to regions. The two option sets are one set exactly when the map of options to regions is injective (nonempty regions in one-to-one correspondence with options; empty regions carry odds 0 either way); on a region holding two or more options (b) can carry only g_B ∈ [0, 1]. Correct as mathematics. What needs correcting: (i) the map O → regions takes one place per option, and an option whose outcome has N wholes has N places at each frame (D-8, 2.5). The general form is the configuration: the place of an option is the N-tuple of its wholes' places at the event's moment, and (b)'s cell is a region of configurations (a region of places for one whole); `region_filtered_odds` takes any map of the options to regions and holds unchanged, so no new proof is needed. (ii) "the two odds are the same number at every option" holds with (b)'s cell taken with its pass share (D-9); F1's odds on file (`CurvedOdds.odds`) carry no filter.

**S4. "Differ exactly when some region holds an occupied option with q > 0 that the filter removes." DOES NOT AGREE.** The direction "if no option with q > 0 is removed, they agree" holds (every g_B = 1 where Q_B > 0). The other direction fails. Computation: every finite set of options whose regions all have one pass share g ∈ (0, 1) and a positive total q: the filter removes an option with q > 0, and every region's filtered odds g Q_B / (g T) equal F1's Q_B / T (`removed_yet_agree`, Lean, GENERAL; exhaustive search over 22 620 members with up to four options, two regions and q ∈ {0, 1, 2}: 3 968 members where an option with q > 0 is removed and every region's odds agree; the first is two options of q = 1 in one region, one passing: both odds are 1). The exact class is: the two agree at every region exactly when T = Σ_o q_o = 0, or S = Σ_o [passes o] q_o > 0 and every region has a_B T = Q_B S, that is the pass share of the whole wherever Q_B > 0 (`region_odds_agree_iff`, Lean, both directions, GENERAL; matches agreement on all 22 620 members). The deriver's check (a3) tested only one structure (a region with one passing and one removed option beside a region of pass share 1), which never meets equal pass shares (`check_opt.py` (K1c)).

**S5. The option has to be (a). AGREE AFTER CORRECTION (C4).** The reason holds: only an option that holds a state on every block can carry a verdict, and (b) holds none. But (a), `Routes.options` (`DefinedOptions.lean` line 48), is a set of endpoint configurations `↥stock → State X`, states at one moment for each incoming piece, not the family of histories `Whole` tests at every frame. The outcome D-6 tests comes from (a) only with the landing's histories and the assembly (`Occupants.family (loc o) (v o)`, FIBRE-ASSEMBLY, UNTRACED; `occupants_passes_iff`). So the option is D-2's; (a) with that assembly is one instance, the event's output another, as 2.4 says.

**S6. FILTER-ODDS-G "DERIVED for every finite refinement". AGREE AFTER CORRECTION (C5).** Found: `docs\momentum\derive\MOMENTUM_GENERAL.md` line 19 ("FILTER-ODDS-G (the same form for a pass share strictly between 0 and 1 and on history options; CHECK-MOM C1)"), line 55 and line 273 ("the same form is an extension not on file (FILTER-ODDS-G, UNTRACED; for a share made by 3.1's phases it would follow from `filtered_odds` on options refined by their phases, which is not written)"). **Label before:** UNTRACED. FILTER-ODDS-G has two halves: (1) P₁ = P₀g/ΣP₀g for a pass share strictly between 0 and 1; (2) the same form on history options (3.5). Recomputed: for every finite set of fine options meeting FILTER-ODDS, grouped by any map, the coarse odds after are P₀g/ΣP₀g with P₀ the sums of the fine odds before and g the coarse option's passShare (the passing sum of q over its total q): `region_filtered_odds` divided through by T; 2771 exact members (`check_opt.py` (K1d)). With g the share of fine options passing, each entering equally, the form fails on 1080 of the 2771. "Every finite refinement" is exactly the class `region_filtered_odds` proves (every finite O, every finite ι, every map, every q ≥ 0, every filter), with REFINE's two identifications. It does not yet reach momentum's own share: 3.1 makes g by the relative phases with PHASE-DENSITY, a refinement by a continuum (DERIVE-OPT's own item 7, "odds over a continuum of options", not yet understood). Half (2) needs FILTER-ODDS on history options and is not touched. **Label after:** half (1) DERIVED for every finite refinement, on FILTER-ODDS's premises (REGION-ACTION and the three chance premises, UNTRACED) and REFINE; its continuum form, which momentum's 3.1 uses, and half (2) stay UNTRACED.

**S7. NF "DERIVED from the standing-wave axiom with c2 and c5", for every choice of TRIP-DOMAIN. DOES NOT AGREE.**

*The clause, quoted exactly.* The registry (`THINGS_THAT_JUST_ARE.md`, entry 2.2): "It acts as finely as granularity allows: no finer than an internal space." The axioms source v0.6 (`PRINCIPLES_DRAFT_v0.6.md`, read, not edited) carries it in three places: A5, "**The collapse occurs,** as finely as granularity allows, at all times. How it works is out of scope." (line 25); A2's note, "Results that use "the collapse acts separately on each internal space" and "no finer than an internal space" (registry 2.2) depend on which basis the spaces are." (line 38); and G2's list "Not yet derived", ""no standing wave finer than an internal space" (msg_917) has no math on file (D-SPACE or D-JOINT, axioms and premises 4.3)." (line 151). The author (msg_917, 30 November 2026): "This makes sense because granularity wouldn't permit a change in anything finer then an internal space. It's impossible to have a standing wave that fine. Granularity doesn't permit it. So, I think we've shows that it "doesn't", not that it "can't ever". The rule is probably that collapse operates as finely as granularity allows." (HINT.)

*The derivation's step that does not hold.* Steps (1) to (3) hold: c5's blocks are `Option A`, the state of each whole space; c2 has at most one turn reading, `turn : Option ((K → V) → (K → V) → ℝ)`; the axiom tests trips round a closed turn of the Geometry. Step (4), "So every cycle Granularity tests on space a reads its whole state", with "whatever it selects, it selects among (2)'s readings, so NF holds for every choice of it", takes c2's reading *functional* for its value *on the whole state*. The functional takes every profile pair (K → V) × (K → V); the part of a state on a band of its modes, or on some of its dimensions, is again such a pair. Which waves make trips is TRIP-DOMAIN, "not yet understood" (EP-12), and the axiom file says so of its own domain ("Which waves make their own trips ... Which domain is physical is not yet understood", `AXIOM_STANDING_WAVES_v0.5.md` line 59). A TRIP-DOMAIN under which each part's waves make their own trips meets the axiom, c2 and c5 and reads its verdict on parts of one space. `GranularityOver.cycles : (i : I) → W i → Set ℝ` holds a set of cycles per block state, so the type admits it.

*The computation* (Lean, `packet_action_parts_differ`, GENERAL; with ADD-READ `partAction_sum`): for every finite mode set, every map of its modes to parts with two modes in different parts, and every unit s > 0, there is a state b with Σ_j\|b_j\|² = s, a whole turn, while the part holding the first mode reads s/2, not a whole turn. The whole-state test passes b; the per-part test, with the same turn reading (the packet action Q, GRN Layer 1 line 3), fails it. `check_opt.py` (K2) repeats it in exact arithmetic for three units.

*Where else on file this choice is open.* DERIVE-GRAIN-PREMISE 4.9 (line 153): "S-BAND says that each occupied band's own cycle is a trip of the standing-wave axiom. **Not yet understood: whether a band of a wave that occupies more than one band makes its own trips (TRIP-DOMAIN, the axiom's own domain; EP-12).**" DERIVE-OPT 4.1 takes "disjoint sets of its modes" among a space's parts. Then NF, if derived, would answer that question "no" and exclude S-BAND by derivation; the two files cannot both stand as written (C7). The author's own word on the per-mode question (msg_865, to "The domain: is the test applied to the whole wave, or to each mode separately?"): "The science can tell us, but we need a standing wave in all internal dimensions, ..." (HINT).

*What holds.* NF holds exactly on the choices of TRIP-DOMAIN that test whole spaces (D-SPACE) or all spaces together (D-JOINT), and on no choice that tests a part of one space. Call that restriction TRIP-WHOLE. With TRIP-WHOLE, NF follows from c2, c5 and D-5. TRIP-WHOLE is the registry's second clause read on Granularity's test: the registry's (‘just is’), msg_917 its HINT, its formal reading UNTRACED (assistant-written, as ROLLS-OCCUR's is). So NF is the mathematics of the clause, as the deriver says; its label is the registry's, not DERIVED.

*One more wording.* "Every verdict of the filter is a function of whole blocks" is true of every Granularity data of the type (a verdict on a block state is a function of it); the content is "every cycle it tests is a reading of the whole state of one space". Corrected in C6.

**S8. NF is not empty. AGREE.** `part_whole_imp_space_whole` (every unit s ≠ 0, every finite set of parts) and `space_whole_not_part_whole` (every space with two distinct parts, every s > 0) say what their words say; `check_opt.py` and the deriver's (b), (b2) agree. They are readings, not states; `packet_action_parts_differ` gives a state of the space with those readings for the packet action on every finite mode set, so the per-part filter removes options NF passes at the level of states too. The ½ is a member the mathematics produces (two parts, half a unit each): it passes the number test.

**S9. D-SPACE against D-JOINT. AGREE.** `passes_perSpace_imp_joint` holds on PRODUCT-RETURN at every frame of every whole (`Finset.prod_eq_one`); the class where they differ is `domain_tests_general`'s joint-only class; both directions are on file (D-SPACE ⟹ D-JOINT; the converse fails exactly on Σ_a J_a ∈ sℤ with some J_a ∉ sℤ). The deriver's (c), (c2) at 60 digits agree with the exact statement. The test stays an argument, and EP-12's deciding observation is quoted as `attr-standing-waves` 3.7 writes it.

**S10. One verdict for every observer. AGREE.** `passes_reindex` (every family of wholes, every family of bijections of the frames) says what its words say, both directions. The verdict is a property of the outcome; the actions argument with A3.2 and `moving_observer_reads` (review pending) is consistent with those definitions. No clock rate enters, so f complex is allowed.

**S11. The filter is not the step; NEAREST. AGREE AFTER CORRECTION (C9).** `reading_translate` and `admission_keeps_pass` say what their words say (every packet, mode measure, family c, step, s, η; three distance coordinates as `MinimumScale.MS.Space` gives them, unused by the proof). Three corrections. (i) The statement covers the whole-turn test on readings diagonal in the modes (`cs`); D-6's `values`, readings' admission and domain test on the translate are not in it, so section 0's "the admission removes no passing successor" is wider than its carrier. (ii) "Neither a theorem nor its negation" needs both models of LEAST-STEP-2 section 6: every step 3π/(2Ω) (NEAREST fails) and every step π/(2Ω) (NEAREST holds), on MS (41)'s packet with Q = ħ = 1·s; `admission_keeps_pass` keeps both. Section 6 cites only the first. (iii) The two models are one mode pattern each: SPECIFIC by the SPEC's own gate (3.5: "NEAREST's independence (one model each way, ...): SPECIFIC"). The general part of the finding is OPT-2 itself: for every packet admitted on diagonal readings the definitions leave `Pass P η` unchanged, so NEAREST's status relative to MIN-1's hypotheses is the same with or without them. `admission_keeps_pass` is also stated on the packet's readings, not on D-6; the step from D-6 to it is SUCC-OPT with the registration of the packet as the outcome's block (both UNTRACED), named, not written. The finding holds: defining options and `passes` gives NEAREST neither as a theorem nor as its negation.

**S12. C6. AGREE AFTER CORRECTION (C10, C22).** `action_of_restriction` holds (Parseval, then ‖toLp f‖² = ∫‖f‖², then `integral_indicator`): recomputed in exact arithmetic in orthonormal bases that are not the point basis (400 members, Cayley rotations, `check_opt.py` (K3)). Three corrections. (i) `regionAction_of_option_regions`' hypothesis `hvol` is equivalent to its conclusion: for every V > 0, REGION-ACTION (1/V) ⟺ the volume half (`regionActionOf_iff_volume_half`, `option_regions_iff_volume_half`, Lean). So C6's physics statement adds nothing beyond its core, and all of REGION-ACTION's physics stays in the volume half (UNTRACED), as CHECK-ODDS P2 found for `regionAction_of_oneReading`. The core is new and general. "C6's volume half" leaves exactly: that the physical volume of each option-region is V times the wave's action read there (E9 on the local rulers, LT-P17a, LT-P17b); the measure ν (c5 defines none, C7); CANON-PROFILE; and how the profile changes with the observer's measure (K4: one profile on ν and on 2ν gives 13 and 26). (ii) The "exact mismatch with C3's type" has no effect on any odds on file. C3's `odds` reads a bin only through `action` (`odds`, `survivingAction`; `positive_odds_iff` through `action_pos_iff`), and for every n ≥ 1 a bin with one coefficient, √(∫_{B_i}\|ψ\|² dν), carries the part's action (`bin_of_action`, `fin_part_satisfiable`, Lean). `regionAction_bins`' hypothesis asks only that the actions agree. (iii) FIN-PART is therefore a choice of bins, not an untraced premise (C22).

**S13. The uses on file. AGREE AFTER CORRECTION (C11).** Each `Uses` statement is a call of the statement on file with D-6 filled in, and compiles. The four mismatches named hold. Four more are exact and are not named:
- **DERIVE-C2 line 48:** "p̃_o is B's share at o when o passes, zero otherwise. ‘B occupies o’ means p̃_o > 0." There "occupies" is D-7 (`OnDice`: passes and part not zero), not D-4 (`Occupied`: part not zero). Its "occupied passing options" are D-7's options.
- **`Decay.Candidate` and `CollisionCandidate`:** the structure field `occupied : 0 < y.count` says the outcome has at least one whole. It is a condition of the candidate, missing from DERIVE-OPT's row ("`incoming`, `separated` and `step`"), and its name differs from D-4's.
- **`ConservationAxiom`:** an "outcome" c : Fin n → ℂ is the face vector of a roll, not D-2's outcome. The conserved readings q : Fin n → ℝ are free per face; their tie to an outcome's wholes is `COUNT-FORM`.
- **The frozen c3:** `GranularityOver` takes no `Geometry` (S2).

The rest of the table holds: C3, `CollapseAxiom`, `DefinedTrips` (`valid` becomes an equivalence through `passes_ofDecay_iff`), COLLAPSE-DEF2 (`occupants_passes_iff` on `RepeatsOn`), fusion's COMPLETE label line, `unify-weak`, A4's `Pass P η` (another predicate on another type), the tick's and the grain's "pure-time passing successor" (`Pass P η` through SUCC-OPT; their label "UNTRACED (M-5, X-20 NOT FIXED)", DERIVE-TICK line 225, changes only in M-5), and the Geometry's frozen definitions.

**S14. DA T-09. AGREE AFTER CORRECTION (C12).** "(d) comes from (c) exactly" holds (`passes_ofDecay_iff`). "On the spin space DERIVED (with c1)" drops a premise and overstates c1. The tested cycle there being the whole packet's Q (`cycles (some S) w = {Q(w)}`) is C-DOMAIN (UNTRACED), a TRIP-DOMAIN choice. c1 is derived in G1 (OPL-0029) and frozen for Codex, with no Lean yet (SPEC 3.3 (i)).

**S15. The empty outcome. AGREE AFTER CORRECTION (C13).** Recomputed from `face_condition_of_conservation`: on Conservation and ROLLS-OCCUR-AT at b, FaceCondition gives q_o = Σ_j q_j\|b_j\|² at every passing option o with b_o ≠ 0. The empty option passes vacuously, so with q_o = 0 and b's amount nonzero, b_o = 0. This needs q_o to be the total of o's wholes (`COUNT-FORM`, UNTRACED), named in section 9 but not at the step. On file, `Decay.Candidate`'s `occupied : 0 < y.count` already excludes the empty outcome from the decay and fusion candidates. Nothing asks Granularity to fail it; that holds.

**S16. P1 to P5.** Section 3 below.

**S17. The gate. AGREE AFTER CORRECTION (C19).** OPT-1, OPT-2 and OPT-3's core pass G1 to G7. Searched: no `reading_translate` or region form of the odds on file (`LeastStep.lean`, `Pairing.lean`, `OddsJoin.lean` `region_odds`, `region_odds_flat`, `filtered_odds`). OPT-3's physics statement is an equivalence (S12). N = 3 stands. If C3 adopts the exact class of S4, N = 4 (`region_odds_agree_iff`; `removed_yet_agree` is its member class). NF has no Lean statement; after C6 it needs none (it is TRIP-WHOLE with D-5). Number test: no number of bodies, options, places, wholes or frames is fixed. `Fin 7` appears only in `ofDecay`. The ½ is produced by the mathematics. Three distance coordinates are the allowed case. No approximation. GENERAL: every new statement and every Lean statement of the checker. SPECIFIC: only LEAST-STEP-2's two models, which S11 relies on and which are on file.

**S18. Not yet understood. AGREE AFTER CORRECTION.** Items 1 to 8 are exact. Add TRIP-WHOLE and its consistency with DERIVE-GRAIN-PREMISE 4.9 (C6's item 9). Add the profile's change with the measure, to item 5 (C10).

**S19. The author's words. AGREE.** `quote_check.py`: 25 quotations of the author found word for word in the archives (msg_55, 112, 919, 917, 935, 865, 871, 885, 908, 992 twice, 1103, 1095, 937, 1198, 1047, 1102). The 10 not found are not his words: the registry's text, file docstrings, `attr-standing-waves` 3.7, the principles' note, a law's name, an objection, a catalog query. One label is needed. In 4.1, "msg_919's setting ("separate outcomes to individual dimensions inside one internal space")" quotes the assistant's line that he answered, not his words (msg_919: "Quoting my line ("Codex's counter-example, where total charge goes from 2 to 4, works by giving separate outcomes to individual dimensions inside one internal space.") and answering: I think codex forgot that collapse can only choose between options that granularity provides"). It is labelled in C20. No result is said to read against his words except section 17's listing, whose premises are listed. After C6 that listing reads with TRIP-WHOLE.

**S20. The question for the author. AGREE AFTER CORRECTION (C21).** Section 11 below.

---

## 3. Item 8 of PHYSICS_RULES: the five premises

| | Stated as established physics states it? | "Stops holding" carried by the mathematics? | Deciding observation named? |
|---|---|---|---|
| P1 | Nearly. The textbook restricts states (single-valued wavefunctions, selection by symmetry), but only through the state space and through amplitudes that vanish. "No other filter acts" should say: on an outcome the state occupies (C14) | Yes, in form: `rejected_odds_zero` with D-6 gives zero to an occupied outcome that fails. That the class is nonempty in nature is not shown (G_a on five spaces) | A generic one, honestly "None is on file"; kept |
| P2 | No. General relativity has one metric; the volume a region has is read off it on each observer's slice, so "with one measure" is not its premise. The premise is one configuration space whose volumes every observer reads off one metric (C15) | Partly. General relativity's rulers also differ between places, so "the readings of their rulers differ" is not where it stops. Where it stops: each observer's reading of an amount converts by the clock rate (A3.2) and the bridge joins readings, while one metric converts none (`PRINCIPLES_DRAFT_v0.6.md`, the note to A3, "against 2") | DERIVE-C2-FDR's (i), a document under check: named, not relied on (C15) |
| P3 | No. The textbook's admissible values (charge in whole units, spin j(j + 1)ħ²) are invariants, stated in no frame. No premise of that form is held (straw figure) | Nothing stops; the deriver writes "none for the admission" | none; withdraw P3 (C16). Section 5 stands as a result |
| P4 | Not as written. "One clock rate per event" is `FREEZE-GEO-DEFS` section 7 item 5's phrase. General relativity gives a clock in motion at the event f/γ, so its premise is one metric at each event with every clock read off it (C17) | No. The filter reads no clock: it neither rests on the premise nor shows where it stops | "as c5 names it", but c5 names none ("No observation that decides it is named on file.", `FREEZE-GEO-DEFS` 7 item 5): corrected in C17 |
| P5 | Yes (P-HIST with GR2′; LS2 section 7) | Not by this derivation; the deriver says so ("Touched only through SUCC-OPT and A4") | Not named: the SPEC's E2 observation, quoted in C18 |

The burden is placed on the premise in each item. No agreement with general relativity is offered as a result. No law is offered to close a gap. P1's bridge (`region_odds_flat`) is a bridge, not a result.

---

## 4. Both directions, the pull, the proof gate (T1 points 7 and 8)

**Both directions of every tested hypothesis.**

| Statement | Both directions computed? |
|---|---|
| `passes_iff_admitted` | yes (an equivalence) |
| `passes_reindex` | yes (an equivalence) |
| `admission_keeps_pass` | yes (set equality) |
| `action_of_restriction` | yes (equality) |
| D-SPACE ⟹ D-JOINT | yes; the converse's failure class on file |
| part whole ⟹ space whole | yes; the converse fails (`space_whole_not_part_whole`) |
| "one set ⟺ at most one option per region" | yes |
| "differ ⟺ a removed option with q > 0" | only one direction holds (S4) |
| NF "for every choice of TRIP-DOMAIN" | one direction was assumed (S7) |
| `regionAction_of_option_regions` | proved one way; the converse holds too (S12) |
| FILTER-ODDS-G from a finite refinement | the identification of g matters (K1d) |
| NEAREST's independence | needs both models (S11) |

**The pull, both ways.** Toward "cannot": the derivation's "cannot" sentences (2.2: a label, a region) rest on the types on file, with no description from general relativity. Toward a sentence of the author's: NF, the mathematics of his registry clause, enters at step (4) by hand: TRIP-WHOLE. That is S7. The opposite pull was checked in this check too. S7 is not a reason to doubt the clause: TRIP-WHOLE is his registry entry, ‘just is’, and stands as that. The correction changes its label, not its standing. No result was steered toward the textbook: S4's and S12's corrections are mathematics, and P1 to P5 keep the burden on the premise.

**The proof gate (G1 to G10).** N wholes: every `Family`, any number of wholes. Every space: `Option A`, A any finite set. Every observer: section 5. No place singled out: no L, no region named. The one specific use is one place per option (S3), corrected to the configuration with no new proof. Each Lean statement of the deriver and of the checker is GENERAL, except LEAST-STEP-2's models (SPECIFIC, on file, S11).

---

## 5. The Lean, statement by statement

Compiled copy: `LEAN\patterns_codex2\check_derive_opt\DeriveOpt.lean` (identical to the scratch, `compile_copy.log`); with the checker's statements: `CheckDeriveOpt.lean` (`compile_check.log`). `#print axioms` on each: `propext`, `Classical.choice`, `Quot.sound`.

| Statement | Against its words | Empty? |
|---|---|---|
| `Frozen.decay_complete_iff` | the frozen c3's own, copied (ALL SAME) | no |
| `passes_iff_admitted` | yes (`Iff.rfl`) | no: `passes` holds and fails (`passes_not_empty`) |
| `passes_perSpace_imp_joint` | yes | no: PRODUCT-RETURN can be met (a joint return defined as the product) |
| `part_whole_imp_space_whole` | yes | no |
| `space_whole_not_part_whole` | yes; readings, not states (S8) | no |
| `region_filtered_odds` | yes | no |
| `passes_reindex` | yes | no |
| `Step.reading_translate` | yes | no |
| `Step.admission_keeps_pass` | yes; the whole-turn test on `cs` only (S11) | no: `cs = ∅`, or a packet with Q = n·s |
| `C6.tsum_sq_norm_repr`, `C6.norm_sq_toLp_eq` | yes | no |
| `C6.action_of_restriction` | yes | no |
| `C6.regionAction_of_option_regions` | yes; hypothesis ⟺ conclusion (S12) | no, and not informative beyond its core |
| `C6.regionAction_of_actionAtPlace_regions` | yes (the SPEC's form, an instance) | no |
| `C6.regionAction_bins` | stronger than its words (asks only the actions) | no: `fin_part_satisfiable` |
| `Uses.positive_odds_iff_onDice`, `face_condition_with_passes`, `passes_ofDecay_iff`, `failed_space_trip_zero_with_passes`, `occupants_passes_iff`, `candidate_passes` | each a call of the statement on file, D-6 filled in | as on file |

The checker's (all GENERAL): `region_odds_agree_iff`, `removed_yet_agree` (S4); `partAction_sum`, `packet_action_parts_differ` (S7, S8); `regionActionOf_iff_volume_half`, `option_regions_iff_volume_half` (S12); `bin_of_action`, `fin_part_satisfiable` (S12); `passes_not_empty` (emptiness).

---

## 6. Unfounded objections, each with the place that answers it

The document's own list (section 16), each checked:
1. "An option is a label; Granularity cannot test a label." Unfounded: 2.2, the test reads the outcome.
2. "Options are the eigenstates of an observable." Unfounded: 12, P1 (as corrected in C14).
3. "The filter must be fixed in one frame." Unfounded: 5, `passes_reindex`.
4. "Defining the option and `passes` proves NEAREST." Unfounded: 6, `admission_keeps_pass` with both models (C9).
5. "Two definitions on file means one must be chosen by preference." Unfounded: 3, one is a set of the other's options; the type of the test decides (C4's wording).
6. "'No finer than an internal space' is empty, or is a law imposed from outside." The first half is unfounded: 4.1, `space_whole_not_part_whole`, and at the level of states `packet_action_parts_differ`. The second half is answered by C6. NF is the registry's clause, the author's entry (‘just is’), read on Granularity's test (TRIP-WHOLE). It is not a law an assistant imposes, and not a derivation from the axiom, c2 and c5.
7. "The empty outcome passes, so the definition admits the collapse to nothing." Unfounded: 2.3 and 9, A3.1 with the face condition on `COUNT-FORM`; on file also `Candidate.occupied` (C13).
8. "C6 needs a wave over the places that no file holds." Unfounded: 7, c5's profile (C4).
9. "This is shown for one particle, one space or two daughters." Unfounded: 1, the class; 14, the number test.
10. "A passing successor and a passing option are the same thing." Unfounded: 6, two predicates on two types.
11. "D-SPACE has been chosen." Unfounded: 4.2, the test is an argument.
12. "F1's odds over cells conflict with C3's filtered odds." Unfounded: 3, `region_filtered_odds`.
13. "The verdict depends on the clock rate." Unfounded: 5.
14. "The outcome's form is decided here, against N5's set-aside." Unfounded: 2, any family.

Added by this check (objections that were tested and found unfounded):

15. "C3's finite bins cannot carry the part of a wave with infinitely many coefficients, so the odds of C6 cannot enter C3." Unfounded: C3's odds read bins only through their actions; `bin_of_action`, `fin_part_satisfiable` (S12).
16. "A translate can change the packet's admission." Unfounded for every reading diagonal in the modes: `reading_translate`.
17. "`region_filtered_odds` is a choice of normalization." Unfounded: it is an identity for every finite set, q ≥ 0, filter and map (3; K1a).
18. "The frozen definitions were changed in the copy." Unfounded: `frozen_compare.py`, ALL SAME.

---

## 7. Not yet understood (exact statements; nothing offered to close any)

1. **TRIP-WHOLE:** whether on each internal space only the whole state's turn (or the joint return of all spaces) is a tested cycle. NF holds exactly on it. For parts that are bands of modes it is DERIVE-GRAIN-PREMISE 4.9's open question, "whether a band of a wave that occupies more than one band makes its own trips". The registry's clause, ‘just is’, is its source; its formal reading is UNTRACED.
2. The tie of `GranularityOver` to the Geometry: `values (some a)` to 𝒲_a ∩ T_a and `cycles (some a)` to J_a. The second is item 1.
3. How c5's profile changes with an observer's measure, so that the part's action ∫_B\|ψ\|² dν is the same number for every observer.
4. FILTER-ODDS-G for a refinement by a continuum (momentum 3.1's phases with PHASE-DENSITY), and on history options.
5. DERIVE-OPT's own items 1 to 8 (section 15) stand as written.

---

## 8. The corrections

Each: id, place, old words, new words, why. The places are DERIVE-OPT's unless named.

**C1** (S2). 2.3, first bullet.
- Old: "on an internal block `some a` this is 𝒜_a, on the external block `none` it is Granularity's admission on M³ + M¹ (GRN's compact line, a ∈ {M3, 1, Q, S, C, F, I, G, E});"
- New: "on an internal block `some a` this is the compact line's 𝒜_a on Granularity data whose values there are 𝒲_a ∩ T_a and whose cycles are {J_a(w)} (`GranularityOver` takes no `Geometry`, so that tie is not written; its cycles part is TRIP-WHOLE, 4.1); on the external block `none` it is Granularity's admission on M³ + M¹ (GRN's compact line, a ∈ {M3, 1, Q, S, C, F, I, G, E});"
- And in 2.3's paragraph after `passes_iff_admitted`, after "`passes` is defined from `values` and `cycles` through 𝒜_i.", add: "The step from `values` and `cycles` to each space's 𝒲_a, T_a and J_a waits on TRIP-DOMAIN."
- Why: the frozen c3 has no structure field joining it to c5's Forms.

**C2** (S3). 2.5.
- Old: "A region B of places gives the set of options regionOf(place, B) = {o | place o ∈ B} (D-9): never a new option."
- New: "The place of an option is its configuration: the places of its N wholes at the event's moment, each by D-8 (one place for an option of one whole; none for the empty outcome). A region B of configurations (for one whole, a region of places) gives the set of options regionOf(place, B) = {o | place o ∈ B} (D-9): never a new option."
- In section 3, old: "then the two odds are the same number at every option (`opt_checks.py` (a2))."
- New: "then the two odds, (b)'s cell taken with its pass share (D-9), are the same number at every option; `region_filtered_odds` takes any map of the options to regions, so it holds for configurations of any number of wholes."
- Why: `regionOf` takes one place per option, and D-8 gives N.

**C3** (S4). Section 3, second bullet.
- Old: "F1's odds of the region taken with no filter, Q_B/Σ_C Q_C, differ from this exactly when some region holds an occupied option with q > 0 that the filter removes (`opt_checks.py` (a3), 2000 exact trials)."
- New: "F1's odds of the region taken with no filter, Q_B/Σ_C Q_C, equal this at every region exactly when Σ_o q_o = 0, or Σ_o [passes o] q_o > 0 and every region with Q_B > 0 has the pass share of the whole, g_B = Σ_o [passes o] q_o / Σ_o q_o (`region_odds_agree_iff`, GENERAL, CHECK-DERIVE-OPT scratch). They agree whenever the filter removes no option with q > 0. They also agree on every set of options whose regions all have one pass share g strictly between 0 and 1, where the filter does remove options with q > 0 (`removed_yet_agree`, GENERAL). So a removed occupied option is needed for them to differ, and is not enough."
- Same change in objection 12's answer if it cites the old sentence.
- Why: K1; 3 968 members of the exhaustive search.

**C4** (S5). Section 3, "What decides".
- Old: "Which of the two can carry a verdict of Granularity: only (a), whose options hold a state on every block. So the option is (a)'s, and (b) is a set of options with a pass share."
- New: "Which of the two can carry a verdict of Granularity: only (a), whose options hold a state on every block. (a)'s endpoint configurations hold states at one moment; the outcome D-6 tests, a family of histories, is (a)'s with the landing's histories and FIBRE-ASSEMBLY (UNTRACED; `occupants_passes_iff`). So the option is D-2's, of which (a) with that assembly is one instance and the event's output another, and (b) is a set of options with a pass share."
- Why: `Routes.options` has type `Set (↥stock → State X)`.

**C5** (S6). Section 3, consequence (iii).
- Old: from "(iii) **Momentum's FILTER-ODDS-G is DERIVED** for every finite refinement:" to "that form is not written in Lean here."
- New: "(iii) **Momentum's FILTER-ODDS-G, its pass-share half, is DERIVED for every finite refinement.** On every finite set of fine options that meet FILTER-ODDS (`filtered_odds`, on REGION-ACTION and the chance premises, UNTRACED), grouped by any map into coarse options, the coarse odds after are P₁ = P₀g/ΣP₀g, with P₀ the coarse odds before (the sums of the fine ones) and g the coarse option's passShare, the passing sum of q over its total q (REFINE; `region_filtered_odds`). With g the share of fine options passing, each entering equally, the form fails in general (CHECK-DERIVE-OPT check (K1d)). It does not yet reach momentum's own shares: 3.1 makes g by the relative phases with PHASE-DENSITY, a refinement by a continuum, whose form is not written (section 15, item 7). FILTER-ODDS-G's other half, the same form on history options (3.5), needs FILTER-ODDS on history options and is not touched here. Label before: UNTRACED (`MOMENTUM_GENERAL.md` lines 19, 55, 273). After: its pass-share half DERIVED for every finite refinement on FILTER-ODDS's premises and REFINE; its continuum form and its history half UNTRACED."
- The same in: section 0 item 3's last sentence; section 8's momentum row ("FILTER-ODDS-G becomes DERIVED for every finite refinement (section 3)" → "FILTER-ODDS-G's pass-share half becomes DERIVED for every finite refinement (section 3); momentum's phase-made share (a continuum) and the history half stay UNTRACED"); section 11's FILTER-ODDS-G row; section 18 item 12 ("FILTER-ODDS-G, UNTRACED → DERIVED for every finite refinement by OPT-1" → "FILTER-ODDS-G, UNTRACED → its pass-share half DERIVED for every finite refinement by OPT-1, with REFINE; the continuum form and the history half stay UNTRACED").
- Why: S6.

**C6** (S7, S8, S18). NF's label and wording.

*Section 0 item 4.*
- Old: "Every verdict of Granularity's filter is a function of whole blocks:"
- New: "Every verdict of Granularity's filter reads only whole blocks:"
- Old: "DERIVED from the standing-wave axiom with c2 and c5."
- New: "On TRIP-WHOLE (on each internal space the only cycle tested is the turn of the whole state, or the joint return of all spaces): the registry's clause read on Granularity's test, ‘just is’, its formal reading UNTRACED. It is not derived from the standing-wave axiom with c2 and c5. c2's one turn reading applies to a part of a state too, and a TRIP-DOMAIN that lets each part's waves make their own trips meets the axiom, c2 and c5 and reads verdicts on parts of one space (`packet_action_parts_differ`)."

*4.1, the statement.*
- Old: "**Statement NF (DERIVED on the AXIOM, c2 and c5; TRIP-DOMAIN left open).**"
- New: "**Statement NF (on TRIP-WHOLE, the formal reading of registry 2.2's second clause on Granularity's test: the registry's, ‘just is’, HINT msg_917; the formal reading UNTRACED, as ROLLS-OCCUR's is; not derived from the AXIOM, c2 and c5 while TRIP-DOMAIN is open).** TRIP-WHOLE: on each internal space a, every cycle Granularity tests is the turn reading J_a of the whole state s_a = (φ_a, ∂_τφ_a), or, under D-JOINT, the joint return of all spaces."
- In the statement, old: "every verdict of the filter is a function of whole blocks." New: "every verdict of the filter reads only whole blocks."

*4.1, the derivation.*
- Old: "Which of the space's waves and cycles make trips is TRIP-DOMAIN (not yet understood, EP-12); whatever it selects, it selects among (2)'s readings, so NF holds for every choice of it."
- New: "Which of the space's waves and cycles make trips is TRIP-DOMAIN (not yet understood, EP-12). Step (4) uses TRIP-WHOLE. c2's one turn reading applies to every profile, including the part of a state on a band of its modes or on some of its dimensions. So a TRIP-DOMAIN under which each part's waves make their own trips meets the AXIOM, c2 and c5 and reads its verdicts on parts of one space: for every finite mode set, every map of its modes to two or more parts and every unit s > 0, there is a state whose whole packet action is a whole turn while one part's is not (`packet_action_parts_differ`, with ADD-READ `partAction_sum`; CHECK-DERIVE-OPT scratch). NF holds exactly on the choices of TRIP-DOMAIN that test whole spaces (D-SPACE) or all spaces together (D-JOINT)."

*4.1, non-emptiness.*
- After "(`space_whole_not_part_whole`: J_{k₁} = J_{k₂} = s/2)", add: "; at the level of states, for the packet action on every finite mode set, `packet_action_parts_differ`".

*4.1, the label.*
- Old: "**Label.** NF is the mathematics of the registry's second clause, DERIVED from the AXIOM, c2 and c5 on TRIP-DOMAIN left open; the clause itself is the registry's (‘just is’). Writing NF into entry 2.2 is the author's to say (section 20); it is not applied."
- New: "**Label.** NF is the registry's second clause in mathematics, on TRIP-WHOLE (the registry's, ‘just is’; its formal reading UNTRACED). With TRIP-WHOLE, NF follows from c2, c5 and D-5. Without it, NF is not derived: which waves make trips is TRIP-DOMAIN (EP-12). For parts that are bands of modes, TRIP-WHOLE is DERIVE-GRAIN-PREMISE 4.9's open question ("whether a band of a wave that occupies more than one band makes its own trips"), and under it S-BAND is excluded. Nothing is written into entry 2.2 (section 20)."

*4.1, "What NF says about the Collapse".*
- Old: "With the AXIOM and NF,"
- New: "With the AXIOM and NF (on TRIP-WHOLE),"

*Section 10, premise table.* Add the row: "| TRIP-WHOLE | on each internal space the only cycle tested is the turn reading of the whole state, or (D-JOINT) the joint return of all spaces | the registry's (entry 2.2, ‘just is’; HINT msg_917); formal reading UNTRACED | 0 item 4; 4.1 (NF) |".

*Section 11, the law list.*
- Old: "| "no finer than an internal space" | registry 2.2 | its mathematics NF, DERIVED from the AXIOM, c2 and c5 (4.1) |"
- New: "| "no finer than an internal space" | registry 2.2 | its mathematics NF, on TRIP-WHOLE (the registry's; formal reading UNTRACED); not derived from the AXIOM, c2 and c5 while TRIP-DOMAIN is open (4.1) |"

*Section 15, "Shown".*
- Old: "registry 2.2's second clause in mathematics (NF) and that it is not empty"
- New: "registry 2.2's second clause in mathematics (NF, on TRIP-WHOLE) and that it is not empty"
- Add item: "9. **TRIP-WHOLE.** Whether on each internal space only the whole state (or all spaces together) makes trips, so that NF holds. For bands of modes this is DERIVE-GRAIN-PREMISE 4.9's open question; the two files state it the same way (C7)."

*Section 16, objection 6's answer.*
- Old: "Section 4.1: NF is derived from the AXIOM, c2 and c5; a per-part filter is a different filter (`space_whole_not_part_whole`); the clause stays the registry's."
- New: "Section 4.1: NF is not empty: a per-part filter is a different filter (`space_whole_not_part_whole`; for states, `packet_action_parts_differ`). It is not a law imposed from outside: it is the registry's clause, the author's entry (‘just is’), read on Granularity's test (TRIP-WHOLE). It is not derived from the AXIOM, c2 and c5."

*Section 17.*
- Old: "Premises of NF: the AXIOM, c2, c5 (DEFINITION), TRIP-DOMAIN open."
- New: "Premises of NF: TRIP-WHOLE (the registry's clause read on Granularity's test; formal reading UNTRACED), c2, c5 (DEFINITION)."

*Why:* S7, `packet_action_parts_differ`; the derivation's step (4); DERIVE-GRAIN-PREMISE line 153.

**C7** (S7; for the controller, a second file).
- Place: DERIVE-GRAIN-PREMISE 4.9 (line 153) and DERIVE-OPT 4.1.
- Old: (DERIVE-GRAIN-PREMISE) "**Not yet understood: whether a band of a wave that occupies more than one band makes its own trips (TRIP-DOMAIN, the axiom's own domain; EP-12).**"
- New: append "If registry 2.2's second clause covers bands of modes (TRIP-WHOLE, DERIVE-OPT 4.1), the clause answers no and excludes S-BAND; whether it covers them is not yet understood (the author's msg_865, to the per-mode question: "The science can tell us")."
- Why: as written, the two files cannot both hold. Neither statement is changed in strength; both now name the same open item.

**C8** (S8). Covered by C6's non-emptiness addition.

**C9** (S11). NEAREST.

*Section 0 item 7.*
- Old: "so the admission removes no passing successor of an admitted packet (`admission_keeps_pass`, GENERAL)."
- New: "so the whole-turn test on every set of readings diagonal in the modes removes no passing successor of a packet admitted on them (`admission_keeps_pass`, GENERAL; D-6's values, readings' admission and domain test on the translate are not in the statement)."
- Old: "LEAST-STEP-2's model where NEAREST fails meets both definitions."
- New: "LEAST-STEP-2's two models, where NEAREST fails and where it holds, both meet the definitions."

*Section 6.*
- Old: "LEAST-STEP-2's model in which NEAREST fails (MS (41)'s packet, Q = ħ, every step 3π/(2Ω), `route_not_least`) has an admitted packet on its action reading (Q = 1·s), and by `admission_keeps_pass` the admission removes none of its passing steps; so the model meets both definitions, and NEAREST stays independent of them, relative to what is on file."
- New: "For every packet admitted on readings diagonal in its modes, `admission_keeps_pass` leaves `Pass P η` unchanged (GENERAL). So adding the definitions changes neither the passing steps nor NEAREST's status relative to MIN-1's hypotheses. LEAST-STEP-2 (section 6) has two models of those hypotheses on MS (41)'s packet (Q = ħ = 1·s, admitted on its action reading): every step 3π/(2Ω), where NEAREST fails, and every step π/(2Ω), where it holds. By `admission_keeps_pass` both meet the definitions. So the definitions give NEAREST neither as a theorem nor as its negation, relative to what is on file. The two models are one mode pattern each (SPECIFIC by the SPEC's gate, 3.5; their general counterexample is `collapse-minimum-step`'s to state); the general part of this finding is OPT-2. `admission_keeps_pass` is stated on the packet's readings; the step from D-6 to it is SUCC-OPT with the registration of the packet as the outcome's block (UNTRACED), named, not written."

*Why:* S11.

**C10** (S12). C6.

*Section 0 item 8.*
- Old: "with the volume half (vol_i = V ∫_{B_i}|ψ|² dν, V > 0), REGION-ACTION holds with c = 1/V (`regionAction_of_option_regions`, GENERAL)"
- New: "REGION-ACTION with c = 1/V holds exactly when the volume half holds (vol_i = V ∫_{B_i}|ψ|² dν, V > 0) (`regionAction_of_option_regions` one way; `option_regions_iff_volume_half` both, CHECK-DERIVE-OPT scratch, GENERAL): the volume half is REGION-ACTION restated on the regions, so all of REGION-ACTION's physics stays in it (UNTRACED)"
- Old: "C3's bins `Fin n → ℂ` hold the part only where it has finitely many coefficients: that is the exact mismatch with C3's type."
- New: "C3's bins `Fin n → ℂ` hold the part's coefficients only where it has finitely many. C3's odds read each bin only through its action, and for every n ≥ 1 a bin with one coefficient, √(∫_{B_i}|ψ|² dν), carries the part's action (`bin_of_action`, `fin_part_satisfiable`). So the mismatch is in the coefficients only, which no statement on file reads."

*Section 7.*
- In the paragraph "The exact mismatch with C3's bins.", after its third sentence, add the same two sentences.
- At the end of "**Card C6, general form**", add: "The hypothesis `hvol` is equivalent to the conclusion (`option_regions_iff_volume_half`); the new content is the core. The part's action ∫_{B_i}|ψ|² dν is the same number for every observer only when each observer's profile is written for its own measure (|ψ_ν|² dν the same for each); with ψ held fixed and ν changed it is not (ν and 2ν give two actions, CHECK-DERIVE-OPT (K4)). The definitions do not say how c5's profile changes with the measure (section 15, item 5)."

*Section 15 item 5.* Add: "how c5's profile changes with an observer's measure".

*Why:* S12.

**C11** (S13). Section 8's table.

*The DERIVE-C2 row,* mismatch column.
- Old: "an option with two or more wholes has a place for each; the local factor w of such an option is not on file (section 15, item 3)"
- New: "an option with two or more wholes has a place for each; the local factor w of such an option is not on file (section 15, item 3); and its line 48 defines ‘B occupies o’ as p̃_o > 0 (its share when o passes): that is D-7 (`OnDice`), not D-4 (`Occupied`), and its ‘occupied passing options’ are D-7's options"
- Section 18 item 8 adds: "DERIVE-C2 line 48: ‘B occupies o’ means B's part at o is not zero (D-4); p̃_o > 0 means o is on the dice (D-7)".

*The `Decay.Candidate` row.*
- Old: "`incoming`, `separated` and `step` are not Granularity's admission and stay their own conditions | none"
- New: "`incoming`, `occupied` (`0 < y.count`: the outcome has at least one whole), `separated` and `step` are not Granularity's admission and stay their own conditions | the name only: `Candidate.occupied` says the outcome is not empty; D-4's `Occupied` says the wave's part is not zero"

*The `ConservationAxiom.lean` line 74 row,* mismatch column.
- Old: "none"
- New: "the word only: there an ‘outcome’ c : Fin n → ℂ is the face vector of a roll, not D-2's outcome; the conserved readings q : Fin n → ℝ are free per face, tied to the outcome's wholes by `COUNT-FORM` (UNTRACED), which 2.3's use for the empty outcome needs"

*The `FREEZE-GEO-DEFS` row,* mismatch column. Append: "; and `GranularityOver` takes no `Geometry`: no structure field ties `values (some a)` to the Form's admitted profiles or `cycles (some a)` to its `turn`, so D-1 is the compact line's 𝒜_a only on data that make that tie (2.3)".

*Section 0 item 9.* "except four exact mismatches named there" → "except the exact mismatches named there (four of the type, three of a word or a name, and the frozen c3's missing tie to the Geometry)".

*Why:* S13.

**C12** (S14). 2.7.
- Old: "on the spin space DERIVED (with c1);"
- New: "on the spin space DERIVED on the choice that the tested cycle there is the whole packet's Q (C-DOMAIN, UNTRACED; TRIP-DOMAIN), with c1 (derived in G1, OPL-0029; its Lean to write);"
- Why: S14.

**C13** (S15). 2.3, "The empty outcome".
- Old: "an empty outcome carries the amount of energy 0, so where b's amount is not 0, the wave does not occupy it (section 9)."
- New: "an empty outcome carries the amount of energy 0 when a face's reading is the total of its outcome's wholes (`COUNT-FORM`, UNTRACED), so where b's amount is not 0, the wave does not occupy it (section 9). On file the decay and fusion candidates already exclude it, by their structure field `occupied : 0 < y.count` (`Decay.Candidate`, `CollisionCandidate`): a condition of the candidate, not of Granularity."
- Why: S15.

**C14** (S16, P1). Section 12.
- Old: "**P1. The outcomes of a measurement are the eigenvalues of an operator, each reached with the squared amplitude, and no other filter acts**"
- New: "**P1. The outcomes of a measurement are the eigenvalues of an operator, and every eigenvalue on which the state has a nonzero amplitude is reached with the squared amplitude; restrictions enter only through the state space and through amplitudes that vanish, and no filter acts on an outcome the state occupies**"
- Why: the textbook does restrict, through the state space; the premise D-6 touches is the last clause.

**C15** (S16, P2). Section 12.
- Old: "**P2. The options are points of one space shared by every observer, with one measure** (general relativity's single manifold with one metric, carried into the textbook's configuration space; IMPORT)."
- New: "**P2. The options are points of one configuration space whose volumes every observer reads off one metric** (general relativity's single manifold with one metric, carried into the textbook's \|ψ\|² d³x on a slice of it; IMPORT)."
- Old: "The premise stops holding wherever the integral of f · dr between the places of the options is not zero: there the readings of their rulers differ (Document 6's bridge)."
- New: "The premise stops holding wherever the integral of f · dr between the places of the options is not zero. There each observer's reading of an amount converts by the clock rate (A3.2) and the bridge Γ = exp(−W/C²) joins the readings, where one metric converts no reading (Document 6's bridge; `PRINCIPLES_DRAFT_v0.6.md`, the note to A3, "against 2"); this derivation adds D-8, the place read on each observer's own measure."
- After "None is on file." add: "(DERIVE-C2-FDR is under check: its (i) is named, not relied on)."
- Why: general relativity's rulers also differ between places; the measure on a slice is read off its one metric.

**C16** (S16, P3). Section 12.
- Old: the whole bullet "**P3. A selection of outcomes is stated in one frame** ... and that is the step's, not the admission's (section 6)."
- New: "**P3 (withdrawn by CHECK-DERIVE-OPT).** The textbook's admissible values (charge in whole units, spin's j(j + 1)ħ²) are invariants, stated in no frame, so no premise of that form is held; the verdict being the same for every observer is section 5's result."
- Why: a straw figure.

**C17** (S16, P4). Section 12.
- Old: "**P4. One clock rate per event** (general relativity; c5's C3 names it). *What the mathematics shows:* each whole is tested on its own frames, and any relabelling of each whole's frames leaves the verdict (`passes_reindex`); the definition holds no rate per event. *Observation:* as c5 names it."
- New: "**P4. One metric at each event, every clock's rate there read off it** (general relativity; `FREEZE-GEO-DEFS` section 7, item 5, writes it as ‘one clock rate per event’; general relativity itself gives a clock in motion at the event the rate f/γ, so the premise is the one metric). *What the mathematics shows:* each whole is tested on its own frames, and any relabelling of each whole's frames leaves the verdict (`passes_reindex`); the filter reads no clock rate, so it neither rests on the premise nor shows where it stops. *Observation:* none is named on file (`FREEZE-GEO-DEFS` section 7, item 5: "No observation that decides it is named on file.")."
- Why: S16; c5 names no observation.

**C18** (S16, P5). Section 12. After "the definition adds no floor and removes none." add: "*Observation that could decide* (the SPEC's E2): "successive collapse configurations of one registered particle, their displacement measured on one observer's registered rulers, compared with the floor for its class"; none is on file."
- Why: no observation was named.

**C19** (S17). Section 13, OPT-3.
- After "*In words:* section 7." add: "REGION-ACTION (1/V) holds exactly when the volume half holds (`option_regions_iff_volume_half`); the new content is the core."
- Section 14, G8: after "N = 3, S = 0, W = 0, T = 0." add: "If section 3 adopts the exact class of C3, N = 4 (`region_odds_agree_iff`, with `removed_yet_agree` its member class); both are in CHECK-DERIVE-OPT's scratch, GENERAL, three standard axioms."
- Why: S12, S17.

**C20** (S19). 4.1, "What NF says about the Collapse".
- Old: "msg_919's setting ("separate outcomes to individual dimensions inside one internal space") is excluded in this form"
- New: "msg_919's setting (the assistant's line he answered: "Codex's counter-example, where total charge goes from 2 to 4, works by giving separate outcomes to individual dimensions inside one internal space.") is excluded in this form, on TRIP-WHOLE"
- Why: the quoted words are not his.

**C21** (S20). Section 20. Replace "**One item for your yes; not a question about the physics.**" and its paragraph by the text of section 9 below (told, not asked). Keep the "Searched:" and "Catalog:" lines.

**C22** (S12). Section 10, premise table.
- Old: "| FIN-PART | each C3 bin holds the part's coefficients | UNTRACED (a registration) | C6's bin instance |"
- New: "| FIN-PART | each C3 bin has the part's action | DEFINITION (a choice of bins; met for every wave and every n ≥ 1, `fin_part_satisfiable`) | C6's bin instance |"

---

## 9. The question for the author, in its allowed form

**What it is as written:** a request for his yes to write NF into entry 2.2 "as its second clause's mathematics, the way NEAREST was written into its first". NF is not derived (S7). His yes would be what makes TRIP-WHOLE a premise. For bands of modes, that yes would answer DERIVE-GRAIN-PREMISE's open question. So it hands him a premise to confirm, which the hint loop forbids ("never hand him a premise to confirm or deny (say what the mathematics gives with it and without it)"). His words already on file answer what a question could ask: msg_917 (no standing wave finer than an internal space); msg_865 (the per-mode test: "The science can tell us"). A question whose answer is on file is a finding. **Allowed form: none as a question.** The item becomes "told, not asked", word for word:

> **Told, not asked (nothing waits on an answer).** Your entry 2.2 reads "It acts as finely as granularity allows: no finer than an internal space." Its second clause can be written on Granularity's test as: on each internal space the only cycle tested is the turn of the whole state of that space, or, under the joint reading, the joint return of all spaces. With it, every verdict reads whole spaces, and a test of a part of one space alone is excluded; a Granularity that tested each part alone would remove more options. Without it, the standing-wave axiom and the Geometry's frozen definitions also allow a choice under which each part's waves make their own trips, and then verdicts are read on parts of one space. Which waves make trips is TRIP-DOMAIN, not yet understood. To "is the test applied to the whole wave, or to each mode separately?" your words of 30 November (msg_865) were "The science can tell us". The mathematics does not derive the clause from the axiom and the frozen definitions; it stays your registry entry as you wrote it, and nothing is written into it.

Searched (for this check): both archives for `finer`, `every dimension`, `each mode`, `whole wave` (msg_865, msg_871, msg_885, msg_917, msg_919 read whole). Catalog: the deriver's lines kept; no new catalog query was needed, since the answer sits in msg_865 and msg_917.

---

## 10. Narrowed, and strengthened (item 9 of PHYSICS_RULES: told in so many words)

**Narrowed.**
1. NF's label: DERIVED → the registry's (‘just is’) on TRIP-WHOLE. The derivation's own step (4) is the place; the reason is the computation `packet_action_parts_differ` and TRIP-DOMAIN being open (EP-12; DERIVE-GRAIN-PREMISE 4.9). The weaker label assumes no premise of general relativity. The clause itself keeps its full standing as the author's entry.
2. FILTER-ODDS-G: "DERIVED" → its pass-share half DERIVED for every finite refinement with REFINE; momentum's phase-made share and the history half stay UNTRACED (S6, K1d).
3. Section 0's "the admission removes no passing successor" → the whole-turn test on diagonal readings, as `admission_keeps_pass` carries it (S11).
4. P3 withdrawn (a straw figure); P4's "stops holding" withdrawn (the filter reads no clock).

No premise of general relativity is assumed by any narrowing.

**Strengthened.**
1. The exact class where F1's odds and the filtered odds agree (`region_odds_agree_iff`).
2. OPT-3 as an equivalence.
3. C3's bins carry every part's action (the mismatch has no effect on the odds).
4. NF's non-emptiness at the level of states.
5. NEAREST's finding with both models and its general part named.

---

## 11. For the controller

1. **C7** (DERIVE-GRAIN-PREMISE 4.9 and DERIVE-OPT 4.1) touches a second file: one fix round should carry both.
2. DERIVE-C2 line 48's "occupies" (C11) and the `Candidate.occupied` name are in files outside this derivation: list them with section 18's items 8 and 14.
3. If C3's exact class is adopted, `region_odds_agree_iff` (with `removed_yet_agree`) joins OPT-1 at T3 (pure mathematics; For Codex); its text is in `CheckDeriveOpt.lean`.

## 12. Not changed

DERIVE-OPT, its scripts, the SPEC, the object files, the registry, the axioms files, every Lean root: unchanged. The registry and `PRINCIPLES_DRAFT_v0.6.md` were read only.

## 13. Files

- This report: `docs\object-granularity\reviews\CHECK-DERIVE-OPT.md`.
- `docs\object-granularity\reviews\CHECK-DERIVE-OPT_work\`:
  - `check_opt.py` (SHA-256 `b032d82b…0dc6`) with `check_opt_output.txt`;
  - `quote_check.py` with `quote_check_output.txt`;
  - `frozen_compare.py` with `frozen_compare_output.txt`;
  - copies of `CheckDeriveOpt.lean`, `CheckAdditions.lean.part`, `compile_copy.log`, `compile_check.log`.
  - Run each script as `python -I -B -X utf8 <name>`.
- Scratch: `LEAN\patterns_codex2\check_derive_opt\`: `DeriveOpt.lean` (the copy), `CheckDeriveOpt.lean` (the copy with the checker's 9 statements), `CheckAdditions.lean.part`, the two logs.
