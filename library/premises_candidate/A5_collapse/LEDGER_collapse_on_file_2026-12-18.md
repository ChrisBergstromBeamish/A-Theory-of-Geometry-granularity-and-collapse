# Ledger: what the files on disk say about the Collapse

18 December 2026. A reader's ledger, written for the lead before axiom A5 is restated as a formal premise (brief `BRIEF_collapse_premise.md` in this folder). Read only. Nothing here is derived, judged or reworded. Every quotation is copied exactly, spelling mistakes included; where a quotation is shortened, "..." marks the cut. Each gives its file and line, or its message number.

**Conventions.**
- Paths start at `GR\` unless a drive is given. Short names:
  - **PR** = `theory_repo\library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md` (its line 3: a candidate, "not the source of truth until the author says so").
  - **RJ** = `engine_no_textbook\data\roots.json`.
  - **REG** = `RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md`, version 0.11 (the Global Registry of Things That Just Are; line 3: "Only the author adds, moves or removes an entry.").
  - **OC** = `theory_repo\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md` (the Collapse object file, written on the seven internal spaces of 2 December).
  - **REF** = `theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md`, Part C (its entries COL-001 to COL-029).
  - **MAP** = `engine_no_textbook\trial1\fixing\FIXING_MAP_v0.1.md`, part C.
  - **P2** = `engine_no_textbook\trial1\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.7.md`.
  - **GEO** = `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md`.
  - **DL** = `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\Decay.lean`.
  - **MEM-1** to **MEM-5** = the five notes in `HOME\.claude\projects\C--Users-user\memory\`: `collapse-obeys-conservation-out-of-scope.md`, `collapse-affects-everything.md`, `chris-collapse-model.md`, `b24-between-collapses.md`, `minimum-collapse-step.md`.
  - **B** = the message archive `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` (2,081 entries today). **A** = `chris_words\` (980 entries). Every file of A whose name speaks of the collapse also stands in B under the same name (a comparison of the names; the contents were not compared). Files are cited by their name in B.
  - **Site**: repository `SITES\yang-mass-gap`, HEAD 0e90ef7 (18 December 2026, 07:49 −08:00), folder `docs\three-objects\`: **9.4** = `04-object-collapse.html`, **9.5** = `05-collapse-odds-paths.html`, **9.6** = `06-collapse-decay.html`, **9.7** = `07-collapse-fusion.html`, **9.8** = `08-collapse-velocity.html`, **9.9** = `09-collapse-minimum-step.html`, **9.14** = `14-relativity-collapse.html`, **9.16** = `16-exists-and-observed.html`. Line numbers are those of the HTML file. The HTML was stripped to text: tags removed, entities decoded, `<sub>x</sub>` written `_x`, table cells joined with " | ". The pages name no writer; their footers say "Original work and comparisons" and "Part IV".
- Labels: [HIS MESSAGE]: the author's own words in a message of B. [HIS MESSAGE, as X quotes it]: his words as another file quotes them; the message file itself was not opened. [OBJECT FILE]: OC. [SITE PAGE]: a page of the site. [REGISTER]: PR, RJ or REG. [AN ASSISTANT'S DOCUMENT]: any other file written by an assistant (REF, MAP, P2, GEO, the MEM notes, the Lean file DL).
- Kind: **mathematics** (a formula or a statement with a proof or a Lean name), **prose**, or **both**.
- Where a source's own sentence holds one of the six words or phrases that the brief bars from quotation, the sentence is not quoted; its place is given, with the note "holds a word this work does not use". These places are listed in section 10.

---

## 1. That the collapse occurs (what the collapse is)

**E1.** PR line 33. [REGISTER]. Prose.
> | A5 | **The collapse occurs,** as finely as granularity allows, at all times. How it works is out of scope.[^a5] | registry 2.1 to 2.3 |

**E2.** RJ line 20198 (row "id": "A5", "kind": "axiom", "line": 33, "sha256": "81cc76dd861e88c187f87696a93bd8d81940f0897ab91954464061cbf183f97b"). [REGISTER]. Prose. Its "text" is E1's line word for word.

**E3.** PR lines 64 to 66, footnote [^a5]. [REGISTER]. Both.
> [^a5]: **A5: its math** (`OBJECT_COLLAPSE_v0.1.md`, Layer 1, lines 2 and 5; item 5).
>     - **The event:** (supported : ℝ → H → O → Prop, component_i : ℝ → O → (Frame → W_i) → (Frame → W_i)); one T and one label o for every block and frame.
>     - **It occurs and draws one label:** Σ_o odds(o) = 1; Choice = {o // odds(o) > 0}; odds(o) > 0 ⟺ passes(o) ∧ b_o ≠ 0 (`surviving_odds_sum_one`, `exists_positive_choice`, `positive_odds_iff`; the chance premises UNTRACED, registry 2.1).

**E4.** REG line 49, entry 2.1. [REGISTER]. Prose.
> | 2.1 | The collapse itself. It moves content and never removes it: the collapse obeys conservation. How the collapse works is out of scope. Since msg_963, "the collapse keeps everything" is a theorem from the axiom of conservation (...; `ConservationAxiom.collapse_keeps_of_conservation`); this entry keeps that the collapse occurs, and that how it works is out of scope. | msg_892, item 2. msg_955, ...

**E5.** msg_892, 30 November 2026, as REG lines 7 to 16 quote it. [HIS MESSAGE, as REG quotes it]. Prose.
> There are some fundamental things that "just are". We can name these. I short list might be:
> 1. The fundamental attributes
> 2. The collapse
> 3. The values that are fixed.

**E6.** msg_933, 30 November 2026, `msg_933_2026-11-30_odds_sum_from_collapse_persistence_from_granularity.txt`, answering the session's line "the odds of the outcomes summing to one.". [HIS MESSAGE]. Prose.
> They sum up because we know the collapse if going to happen. The odd some something happenning is 1 by definition. This follows from the fact that the universe won't cease to exist, or it could just be the premise that collapse happens, which is already a premise and we don't lose anything from includin it here.

**E7.** OC line 25 (the object in ten lines, line 5). [OBJECT FILE]. Both.
> 5. **Occurs, draws one label.** Σ_o odds(o) = 1; Choice = {o // odds(o) > 0}; odds(o) > 0 ⟺ passes(o) ∧ b_o ≠ 0.

**E8.** OC line 235, COL-1. [OBJECT FILE]. Both.
> **COL-1. It occurs; the odds sum to one.** Σ_{o passing} odds(o) = 1 and ∃ o, passes(o) ∧ 0 < odds(o). Source: registry 2.1; A5; COLLAPSE-DEF D4. Label: occurrence REGISTRY 2.1 (just is; msg_892, msg_933); ChanceMerge, ChanceCertain UNTRACED. Lean: `surviving_odds_sum_one` (CFO\DefinedOptions.lean:221), `exists_positive_choice` (:230), `normalization_of_merge` (:178). State: **DEFINED.**

**E9.** OC line 468, row X-1. [OBJECT FILE]. Both.
> | X-1 | It occurs; Σ odds = 1 (zero and normalization) | FIXED | registry 2.1; msg_933 ("The odd some something happenning is 1 by definition") | COL-1 |

**E10.** OC line 40, "Responsible for", first item. [OBJECT FILE]. Prose.
> **Responsible for:** R1 that the event occurs (COL-1); R2 the draw, o ∈ Choice (COL-8; msg_55 "Collapse rolls the dice"); R3 what is there after, X⁺ (COL-4; values out of scope, form not yet fixed); ...

**E11.** REF lines 1644 to 1659, COL-018. [AN ASSISTANT'S DOCUMENT]. Both. "State: SET BY A PREMISE"; "Premise: X-1: registry entry 2.1 (just is) and msg_933, "The odd some something happenning is 1 by definition" (OC l.468)."

**E12.** 9.4 line 324. [SITE PAGE]. Prose.
> Geometry weights the options, Granularity rules out inadmissible ones and Collapse makes one outcome actual. Occurrence is a premise. It need not wait for an observer.

**E13.** 9.4 line 325. [SITE PAGE]. Prose.
> Here C1 names the particular spin apparatus. The earlier Part IV also used C1 for the general assertion that an allowed result occurs. The apparatus is one proposed realization of that assertion.

**E14.** 9.4 line 339, its last two sentences. [SITE PAGE]. Prose.
> If all retained readings together identified a unique admissible state, nothing could change. A genuine choice needs at least two distinct supported outcomes.

**E15.** P2 lines 126 to 129, S8, M8, M8a. [AN ASSISTANT'S DOCUMENT]; S8 is the lead's sentence to the author (P2 line 5). Both.
> ### S8. "A collapse is one point of x, y, z, t. In 16 D it is one point of all 16."
> **M8 (DEFINITION).** A collapse is an element o ∈ Ω. The wave from o after n steps is ψ_n^o(b) = G_n^τ(b, o).
> **M8a (MATHEMATICS).** ψ_0^o(b) = 1 if b = o and 0 otherwise. Proof: M3a with n = 0. ∎ So at step 0 the wave is at the one point o. In Level 2, o is one event (x, y, z, t). In Level 3, o is one event with one internal point. ... The number of coordinates is |ι|; no number such as 16 is used by the mathematics.

**E16.** msg_2150, 18 December 2026, `msg_2150_2026-12-18_not_a_it_needs_to_be_a_standing_wave_..._formalize_all_premises_rigorously.md`, line 342. [HIS MESSAGE]. Prose.
> So, i think the shrodinger wave function is what proves it can turn back, and then we extend it to 4D. At every collapse, the wave function is at on place in x,y,z,t. When we extend it to 16 D, the collapse resolves the wave function to one place in 16D. I think the fact that it happens over all values of t also offers a clue. This might imply something about the wave function, how the particle behaves, and also how we encode other info (maybe phase) and definately momentum.

**E17.** REF line 1453, COL-001, Note. [AN ASSISTANT'S DOCUMENT]. Prose.
> P2's point o and OC's label o are two objects that share a letter; no file read here joins them.

**E18.** msg_935, 30 November 2026, `msg_935_2026-11-30_define_collapse_all_paths_granularity_eliminates.txt`. [HIS MESSAGE]. Prose.
> Let's define what the collapse is. A particle takes all possible paths. I think when we work out what actually happens, and how granularity elliminated options, then we'll show that it follows that nothing can possibly be lost.
His next sentence holds a word this work does not use.

**E19.** msg_1375, 4 December 2026, `msg_1375_2026-12-04_sharpen_what_is_collapseable.txt`. [HIS MESSAGE]. Prose.
> It feels to me like the need to sharpen our definition of what is collapseable via collapse. This will give us the answer.

**E20.** msg_122, 16 November 2026, `msg_122_2026-11-16_actions_flow_from_collapse_not_granularity_...` (the rest of its name holds a word this work does not use), its first answer. [HIS MESSAGE]. Prose.
> Correct me if I'm wrong, but I think all actions flow from collapse, not granularity.
His second answer in the same file holds a word this work does not use.

**E21.** RL-146 (23 Oct) and W-0784 (5 Nov), as OC lines 505 and 511 quote them. [HIS MESSAGE, as OC quotes it]. Prose.
> "yeah, they act on geometry. I agree with your concern that we're assuming linearity. That's the analogous way of expressing this idea without forcing linearity? We can't assume it."
> "the granularity and collapse are tensors, but they are not necessarily linear."

**E22.** msg_15, 12 Nov, as OC line 514 quotes it. [HIS MESSAGE, as OC quotes it]. Prose. "Granularity and Collapse are largely derived from Geometry."

**E23.** msg_1363, 4 December 2026. [HIS MESSAGE]. Prose.
> I'm sure you already know this, but I think granularity and collapse are fundamental to a quantum theory of gravity because they show how the universe if fundamentally quanticized.

**E24.** msg_1729, 9 December 2026, about one summary page. [HIS MESSAGE]. Prose.
> OK, this is clever but we can't use the word collapse, because this is not establish physics yet, and I don't want to use more terms that we'd have to expain and convince a reader to be true. Could we replace collapse with particle decay?

**E25.** msg_841, 29 November 2026, `msg_841_2026-11-29_P05_guess_no_collapse_from_observation_lean_proof.txt`. [HIS MESSAGE]. Prose.
> That said, it's possible that an observation (a photon) creates limitations to what the collapse can be. Basically, you get overlap in internal dimensions, and granularity gives many fewer admissible outcomes via collapse. Let's test this hypothesis in lean. If so, it's a big proof. We've separated collapse (which happens all the time) and why observing something forces the collapse of the  probability density function.

**E26.** RL-583 (7 Nov) and RL-166, RL-183 (24, 25 Oct), as OC lines 506, 507 and 512 quote them. [HIS MESSAGE, as OC quotes it]. Prose.
> RL-583: "the collapse happens at obervation and I think observation is really just collapse."
> RL-166: "A record is an observation. It's collapsing the probability density function. The collapse is governed by Planks constant. So, collapse does it, but it follows rules set by granularity, and it's recorded in the geometry."
> RL-183: "A record isn't anything. It's just an observation that collapses the wave function."

**E27.** PR lines 196 and 197, C5. [REGISTER]. Both.
> **C5. Observation is a collapse made definite by an overlap.** A photon's overlap makes each part a separate, complete wave, and only whole units can land (msg_841, msg_846).
> - Lean: `CollapseFromObservation/Bridge.lean`, Part 3. It stops at FIBRE-DATA (TRIP-DOMAIN). "Only whole units can land" is shown for one unit only: for two or more units FIBRE-DATA allows fractional parts (`two_units_fibreData_allows_fractional_parts`; item 7).

**E28.** OC line 273, COL-21. [OBJECT FILE]. Both.
> **COL-21. Observation: a collapse made definite by an overlap** (C5; RL-583). For one unit, on JOINT, TAGS, TAG-KEPT, PARTS, Q-KEPT and FIBRE-DATA, the whole unit lands in one part; ... State: **DEFINED** for one unit on its leaves; FIBRE-DATA **MISSING**.

**E29.** OC line 592 (differences inside the files). [OBJECT FILE]. Prose.
> **With DEFINITIONS_AUDIT:** it calls "the collapse" PROSE ONLY (T-31); here the event is DEFINED as a type (COL-2, COL-4, COL-5, COL-11), and only its domain (COL-3) is prose only.

---

## 2. Where and when: one place, one time T; every frame; past, present and future

**E30.** REG line 51, entry 2.3. [REGISTER]. Prose.
> | 2.3 | It happens at all times, and carries motion to the next frame | msg_871: "it happens in all times as well. This is how motion is carried to the next frame (t+1)." |

**E31.** msg_871, 30 November 2026, `msg_871_2026-11-30_yes_fetch_pi_p_data_collapse_every_space_all_times.txt`, answering "how does a decay choose the direction its pieces leave". [HIS MESSAGE]. Prose.
> 2. The collapse happens on either (a) every space, or (b) every dimension. So, if we have 26 dimensions, there would be 26 different collapses.
>
> Finally, remember that it happens in all times as well. This is how motion is carried to the next frame (t+1). When we collapse at t, we also collapse at t+1, t-1, etc. This allows collapse to know where to use as a center of mass for t+1. Otherwise, there's no way to encode motion in the geometry.  So, collapse is a massive event.
>
> I think we might need to include this other premsise (how collapse encoded velicity vectors) via collasing at all points in time. This also shapens the idea that the wave function cannot interfere with the past and future versions of itself.

**E32.** msg_21, 12 November 2026, `msg_21_motion_encoded_by_collapse.txt`. [HIS MESSAGE]. Prose.
> Do you remember how we said that collapse happens at all time, and motion is encoded by collapse happenning at t+1, t+2, etc as tell as t-1, t-2, etc?

**E33.** msg_40, 12 November 2026, `msg_40_collapse_in_past_and_future_encodes_motion.txt`. [HIS MESSAGE]. Prose.
> also, remember that the collapse happens inthe past and future and this is how motion is encoded

**E34.** msg_46, 13 November 2026, `msg_46_2026-11-13_yes_exactly_and_the_collapse_example.txt`. [HIS MESSAGE]. Both (numbers).
> If the current position is at the origin (x,y,z) and the wave collapses at 3,3,3 then the next draw is centered around 3,3,3.
> One thing to keep in mind, when you do the collapse at t=0 for t=t+1, you really need to pay attention to the standing wave at t+1.
> ...
> (0,0,-1,-1)
> (0,0,0,0)
> (0,0,1,1)
> ...
> This would be a Particle with linear motion.
> The center of mass at t=0 is (0,0,0,0)
> Let's assume the collapse was like this.
> (0,0,-.56,-1)
> (0,0,0.5,0)
> (0,0,0.52,1)
>
> This means that the center of mass for the collapse at t=1 is
> (0,0,0.52)
> Also, not that the collapse at t=0 effected all collapses in the past and future. I deliberately didn't move all +.5. The collapse happens at once and if it moved t=0 by 0.5 it would probably move everything in the past and future  by something close to 0.5.

**E35.** MEM-3, line 33. [AN ASSISTANT'S DOCUMENT]. Prose.
> ... the centre for the collapse at t=1 as (0,0,0.52). I read the last two as 1.52 and asked Chris; until Chris answers both readings are open.

**E36.** RL-224, 28 October 2026, as OC line 509 quotes it. [HIS MESSAGE, as OC quotes it]. Prose.
> "You're overthinking it. The wave function has values for all times (the past and future) CORRECT?" / "there is a center of mass at t=t+1. When we do the collapse, we expect the actual position at x,y,z,t+1  to be slightly different then the center of the collapse." / "that means the entire wave function (past and future) will be adjusted lightly." / "When we collapse the wave function, the center will shift slightly. Then, when we build the wave function, the wave function has also moved slightly".

**E37.** RL-219 (27 Oct), RL-580 and RL-581 (7 Nov), as OC lines 508 and 512 quote them. [HIS MESSAGE, as OC quotes it]. Prose.
> RL-219: "we might need to include the pprobbability density function of _all_ times in the collapse."
> RL-580: "A message isn't being sent during the collapse."
> RL-581: "What if the collapse happens for all times? If this is true, we collapse a center of mass for t+1. After the collapse, the error builds around that center of mass."

**E38.** RL-586, 7 November 2026, as OC line 512 and MEM-2 line 18 quote it, its second sentence. [HIS MESSAGE, as OC quotes it]. Prose.
> Collapse happens everywhere isntantaneously.
Its first sentence holds a word this work does not use.

**E39.** RL-617, 8 November 2026, as OC line 513 quotes it, to "a collapse happens only at a tick". [HIS MESSAGE, as OC quotes it]. Prose. "Yes, it's part of my Collapse".

**E40.** msg_434 (22 Nov) and msg_609 (25 Nov), as OC lines 521 and 522 quote them. [HIS MESSAGE, as OC quotes it]. Prose.
> msg_434: "I think they all change instantanously. The reason it looks that way is because we're observing them thru light."
> msg_609: "the rulers are updated instantaniously (not transferred via information carried by light and at the speed of light)"

**E41.** msg_611, 25 Nov, as OC line 522 quotes it, to three points including "at once in whose time (the time that the frames with no force share, which is A's time carried inward)". [HIS MESSAGE, as OC quotes it]. Prose. "If that is correct, then the answer to all three of them is yes."

**E42.** msg_714, 28 November 2026, `msg_714_2026-11-28_record_is_collapse_everywhere_at_once_separately_in_each_internal_dimension.txt`. [HIS MESSAGE]. Prose.
> A record isn't anything. It's just an observation that collapses the wave function"
> Yes, and remember that our premise that it collapses everywhere at once and separately in each internal dimension
(The first line is his quotation of his own definition.)

**E43.** msg_720, 28 November 2026. [HIS MESSAGE]. Prose. After his quotation of the session's line ("your collapse premise (everywhere at once, separately in each internal dimension) is missing from many units;"):
> You can ask Codex to derive this. It did the derivation before

**E44.** msg_721, 28 November 2026, `msg_721_2026-11-28_the_collapse_premise_is_required_by_conservation_of_mass_energy.txt`. [HIS MESSAGE]. Prose. The one sentence holds a word this work does not use. Its subject, as the file name gives it: the collapse premise (everywhere at once, separately in each internal dimension) is required by conservation of mass-energy.

**E45.** msg_1519, 7 December 2026, `msg_1519_2026-12-07_explain_more_collapse_changes_past_axioms_must_be_math.txt`. [HIS MESSAGE]. Prose.
> Can you explain more? The reason is that collapse changes things in the past, future and present. So, if we want back in time (10 seconds in the past), the past (10 seconds ago) would be different then when we were what we observed about the past 10 seconds ago). So, I'm not convinced your words are correct. Also, the Axioms need to be math. Prose cannot be load bearing.

**E46.** msg_841, 29 November 2026 (as E25). [HIS MESSAGE]. Prose.
> I don't know, but my guess it "no". We've shown in granularity and collapse that all frames of reference share a global clock.

**E47.** PR lines 170 to 174, C1. [REGISTER]. Both.
> **C1. The collapse collapses every wave function, past and future, at once.** This is how motion is carried to the next frame (msg_46, msg_871; registry 2.3).
> - **Math** (item 5): one T and one label o for every block and frame (`OBJECT_COLLAPSE_v0.1.md`, Layer 1, line 2; `shiftHistory`). "This is how motion is carried to the next frame": **math: to define.** It must settle what the collapse at T sets at frame t + 1 (the Collapse file, COL-17, PROSE ONLY, and M-12, NOT FIXED).
> - Lean:
>   - `collapse/collapse-from-observation/CollapseFromObservation/DefinedOptions.lean` (COLLAPSE-DEF D1, a definition, not a theorem: one common label selects the outcome at all history times; item 7);
Line 174, the second Lean item, holds a word this work does not use (in its Lean names).

**E48.** OC lines 21 and 22 (ten lines 1 and 2). [OBJECT FILE]. Both.
> 1. **Carrier.** z ∈ Π_{i ∈ {M3,1, q, C, F, S, I, G, E}} (Frame → W_i): one history per block, every frame, past and future.
> 2. **Event.** (supported : ℝ → H → O → Prop, component_i : ℝ → O → (Frame → W_i) → (Frame → W_i)); one T and one label o for every block and frame.

**E49.** OC line 27 (ten lines 7). [OBJECT FILE]. Both.
> 7. **At once.** Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0 on a closed account: a jump d is met by −d at the same T, wherever the other participant is.

**E50.** OC line 121, COL-9, its first two sentences and its state. [OBJECT FILE]. Both. Its sentence quoting C1-2D, C-TIME holds a word this work does not use.
> **COL-9. At once, on a closed account.** (T): Y_A(X^h, T_h) − Y_A(X^{h−1}, T_{h−1}) = 0, Y_A = (E_A, P_A). "If the second change occurs later, the intermediate residual is d. Thus compensation by −d is required at the **same** T, wherever the two participants are." ... Lean: `forces_at_one_moment_add_to_zero` (GEM\HiddenStaticConstant\Damage.lean:187), `delayed_force_changes_momentum` (:238), ...; one T for every component (`Event.after`). State: **DEFINED** on one named observer's clock T.
(The cut in the Lean list is a third theorem whose folder name holds a word this work does not use.)

**E51.** OC line 121, COL-9, ALERT C-A, the sentence of C1-2D §1.3 it quotes. [OBJECT FILE]. Prose.
> C1-2D §1.3, "Conservation is enforced by a checked complete balance, not used to assert that it uniquely requires instantaneous global collapse."; against A3 item 4 (v0.5), "Momentum, at every moment. Changes are at once. The forces at one moment add to zero.", ... No equation contradicts another; EP-9 holds the question open as N8.

**E52.** OC line 123, COL-10. [OBJECT FILE]. Prose.
> **COL-10. The moment shared by separated bodies.** No equation names whose time T is across bodies between which a force acts (FR-6: such a frame is one place). ... State: **MISSING** ... What T reads across separated bodies stays to define; the observation named on file is clocked onsets at separated sites (central result 5).

**E53.** OC line 125, COL-11. [OBJECT FILE]. Both.
> **COL-11. At all times.** component_i acts on the whole history Frame → W_i at one event time T: "One common label selects the outcome at all history times" (C1's Lean line). Source: registry 2.3; msg_871, msg_967. Label: REGISTRY 2.3 (just is); ALL-TIMES UNTRACED as a formalization. Lean: `Event` (CFO\Ownership.lean:348), `shiftHistory` (CFO\DefinedOptions.lean:85). State: **DEFINED.**

**E54.** OC line 95, COL-17, its last sentences. [OBJECT FILE]. Prose.
> The centre for t + 1 is set by the collapse at t (msg_46, msg_871, RL-581). ... In Lean D_i(T, o, f) may depend on the frame f; "No supplied C06 rule chooses its displacement or phase" (PAP1-21, COLLAPSE-1 Part 1). Label: HINT; PAP1-21 UNTRACED. ... State: **PROSE ONLY.** Which D is drawn is the draw, out of scope; what the collapse at T sets at frame t + 1 is to define.

**E55.** OC line 129, COL-20. [OBJECT FILE]. Both.
> **COL-20. The collapse tick.** P-TICK2: "the offset per collapse tick is an acceleration times the tick squared", acc = offset/τ²; τ is a free symbol. CE §1.2: "A universal minimum duration or global tick. Not claimed." C1-2D §06: "Thus the finite duration follows from an interaction rate and C-TRIG, not from a universal minimum time." ... State: **MISSING** (agrees with T-21).

**E56.** OC line 139, the constants of time. [OBJECT FILE]. Prose.
> one T, FIXED (TM-1); every frame, FIXED (TM-2); T across separated bodies, NOT FIXED (TM-3); one T* for a correlated configuration, NOT FIXED (TM-4); the tick τ, NOT FIXED (TM-5); ...

**E57.** OC line 135, misuses on file in time. [OBJECT FILE]. Prose.
> **Misuses on file here:** a change that "arrives", "travels", "spreads" or comes "late" (msg_434: "I think they all change instantanously. The reason it looks that way is because we're observing them thru light."; msg_609); a common minimum tick for every observer and epoch (not derived: MS §6.3, V05 item 3; CE §1.2).

**E58.** REF COL-009 (line 1536 onward), COL-010 (1548), COL-012 (1574), COL-013 (1585), COL-014 (1595). [AN ASSISTANT'S DOCUMENT]. Prose. States: COL-009 "SET BY A PREMISE"; COL-010 "SET BY A PREMISE"; COL-012 "NOT FIXED"; COL-013 "NOT FIXED"; COL-014 "NOT FIXED".

**E59.** REF COL-008 (line 1525). [AN ASSISTANT'S DOCUMENT]. Prose. "What: the function giving what the collapse at the event time T sets at the next frame t + 1 (the centre for t + 1)"; "State: NOT FIXED"; "No file names an observation that would fix it."

**E60.** MAP line 1159, COL-010. [AN ASSISTANT'S DOCUMENT]. Prose.
> NO EQUATION ON FILE ties "every frame" to a reading. The one tie that registry 2.3's own sentence names is motion carried to the next frame, which is COL-008.

**E61.** 9.4 line 301, its last sentences. [SITE PAGE]. Prose.
> This model makes a much larger claim. The same collapse acts on the entire observable universe inside the causal boundary at every time, from −∞ to +∞, past and future. How can one test a claim that large with one pointer?

**E62.** 9.4 lines 304 to 308. [SITE PAGE]. Both.
> Choose a frame P. Write B_P(t) for the region inside its causal boundary at t. ...
> 𝒟_P = {(t, x) | −∞ < t < +∞, x ∈ B_P(t)}
> λ ∈ Λ_a(H⁻),   H⁺_λ = 𝒞_a,T★,λ(H⁻)   on all of 𝒟_P
> ... One label λ specifies the full outcome, which may carry more information than the sign seen on the pointer. There is no fresh draw at each t.
> The domain is a premise. ... A rule for matching earlier observations, for example equality of specified durable readings R(H⁺) = R(H⁻), would impose a further constraint. Which readings to match and how to compare the histories across frames remain open.

**E63.** 9.4 line 337, its first two sentences after the first. [SITE PAGE]. Prose.
> A partial region needs its exchanges across the boundary. “At once” means that a change d and the compensating −d balance at the same reading on the specified clock. Conservation alone cannot establish which distant events share that reading.

**E64.** 9.5 line 303; 9.6 line 305; 9.7 line 307; 9.8 line 305; 9.9 line 304 (first sentence); 9.16 lines 302, 347, 354, 380. [SITE PAGE]. Prose. Each says the same, in these words:
> 9.5: "In this model Collapse applies to the entire observable universe within its causal boundary at all times from −∞ to +∞."
> 9.6: "Scope of Collapse. Each collapse applies to the entire observable universe within the causal boundary for all time, from −∞ to +∞. A single outcome specifies a whole history."
> 9.7: "Scope of the model. Every collapse acts on the entire observable universe inside the causal boundary at all times from −∞ to +∞, past and future."
> 9.8: "In this model each Collapse covers the entire observable universe inside the causal boundary, at every time from −∞ to +∞."
> 9.9: "In this model each collapse covers the entire observable universe within the causal boundary, at every time from −∞ to +∞." (The third sentence of 9.9 line 304 holds a word this work does not use.)
> 9.16 line 302: "In our model, Collapse applies to the entire observable universe within the causal boundary at every time from −∞ to +∞, past and future."

**E65.** 9.8 lines 306 and 307. [SITE PAGE]. Both.
> 𝒟_P = { (x,t) ∣ t ∈ ℝ, x ∈ B_P(t) }.
> T★ locates the event in the chosen ordering. The variable t runs through the entire history, including times earlier than T★. The same λ specifies the external wave, internal profiles, apparatus and their correlations at every t. ... The domain alone supplies neither a way to signal into the past nor a rule synchronizing distant clocks.

**E66.** 9.14 lines 304 to 307. [SITE PAGE]. Both.
> In this model every collapse acts on the entire observable universe within the causal boundary, at all times from −∞ to +∞. Choose an observer P. ...
> The shared tick proposal adds two claims. First, each collapse picks one site on each participating worldline, ... Call the interval between consecutive selections a tick.

**E67.** 9.14 lines 309, 312, 313 and 316. [SITE PAGE]. Both. Line 309's third sentence holds a word this work does not use.
> What “at once” adds. One label can join two marks made hours apart.
> ΔT′ = γ_u(ΔT − uΔx/C²) = −γ_uuL/C², γ_u = 1/√(1 − u²/C²).
> Thus the relativity of simultaneity leaves the proposed pairing undetermined. Calling the sites one collapse does not turn them into one spacetime point.
The page takes the coordinate change between moving frames from textbook physics (line 312: "Use clocks synchronized by light of speed C in their common rest frame."); it is marked here as such.

**E68.** 9.16 line 307, its last sentence. [SITE PAGE]. Prose. "The model assigns no such transmission to Collapse."

**E69.** msg_992, 1 December 2026, `msg_992_2026-12-01_N5_collapse_already_defined_causal_boundary_past_present_future_cosmology.txt`. [HIS MESSAGE]. Prose.
> Please explain more, but this seems wrong. We've already defined collapse. Don't use my restatement here. It was loosely defined as acting on every internal space and also m3,1 on particle in the causual boundary (past, present and future).
> As an aside, make sure we update the definition of the causal boundary so it includes past, present and future). As a further aside, I think the cosmology work will be required in order for us to get the complete definition. If needed, we can work on these gaps, and mark anything related to N5 as not solvable until de have fully defined N5.

**E70.** OC line 239, COL-3. [OBJECT FILE]. Prose.
> **COL-3. Its domain: "on particle in the causual boundary (past, present and future)"** (msg_992). No equation restricts the event's domain; the causal boundary is κ_P(Q) = 0 (CB-1), which the author asks to "include past, present and future". ... "the complete definition waits on the cosmology work". ... State: **PROSE ONLY.**

**E71.** OC line 473, X-6. [OBJECT FILE]. Prose.
> | X-6 | Its domain: the particles within the causal boundary, past, present and future (choice) | NOT FIXED | "I think the cosmology work will be required in order for us to get the complete definition" (msg_992); no data named: not yet understood | COL-3; C1; C2 |

**E72.** OC line 4 (note of 7 December). [OBJECT FILE]. Both. Its first sentence holds a word this work does not use and is not quoted. The same note's later words, quoted: "each observer's own surface (`own_length_surface_of_every_observer`)"; "msg_992, cited for CB-1, is about past, present and future (the Collapse acting on every internal space and on M3,1 for each particle in the causal boundary, and that the boundary's definition include past, present and future); it gives no formula for κ."

**E73.** MAP lines 1235 to 1244, COL-020. [AN ASSISTANT'S DOCUMENT]. Prose. "The two files disagree on whether the domain is a premise (9.4) or not yet defined (OC)." "No equation on file gives B_P(t) at past and future t." REF line 1678: "State: FILES DISAGREE".

**E74.** msg_1485, 6 December 2026, as REG line 50 quotes it, to "Is that distance measured in the frame that moves with the particle, or in each observer's own frame?". [HIS MESSAGE, as REG quotes it]. Prose.
> This needs to be consistent with GR. So, it needs to be in the frame that moves with the particle. All values must be in units of the frame of reference that they're measured in. Reletivity taught us this, and we can't stop applying the logic when we're no longer talking about relativity.

**E75.** 9.9 lines 305 and 306. [SITE PAGE]. Both.
> Suppose the two configurations of this packet differ only by a translation s = (x, t). Here t is a displacement along the time coordinate within the histories. It need not measure how long a collapse takes. On the observer’s own clock and rulers use the combined length
> d(s) = ‖x‖ + C|t|.

---

## 3. What it acts on: every internal space and M3,1; "affects everything"

**E76.** msg_76, 13 November 2026, 14:42, `msg_76_..._collapse_acts_on_the_internal_dimensions_too_per_attribute_run_a_decay_test.txt`. [HIS MESSAGE]. Prose.
> Collapse has to happen on the internal dimensions as well as just m3,1. Here's why...  otherwise, there is no decay (because the center of mass everything in the particle moves together. We need to have collape act on every single fundamental attribute overy m3,1.
>
> So, granularity will do the first pass, and figure out all the possible standing waves.
>
> Then, the collapse happens. It will probably happen for (a) each internal space. Or, it can happen for (b) each attribute of the quark. My gut feeling is that it's the latter. This is largely because we won't get any admissible solutions for (1) that don't also hold for (2). So, we can just do it using (2).
>
> What we'll find is that there are very few admissible options for the internal dimensions moving in different directions and forming  new particle.
> ...
> Here's this is a more complicated explanation of collapse. We're going to have to run a test and see if we get particle decay. We can fix the finer points of the collapse based on observed data from particle decay.

**E77.** msg_66, 13 November 2026, 08:35, `msg_66_2026-11-13_collapse_acts_on_m31_only_not_the_internal_dimensions.txt` (earlier than E76). [HIS MESSAGE]. Prose.
> I don't think the collapse effects the internal dimensions, just m3,1. I guess it operates on m3 for all values of 1 instantaneously. Or maybe on m3,1. I'm not sure if it's m3,1 or M3 and it's probably moot. We'll see what the math says and both possiblities are probably the same process. My gut feeling is m3,1.

**E78.** msg_65, 13 Nov 08:32, as OC line 517 quotes it. [HIS MESSAGE, as OC quotes it]. Prose. "The center is in m3,1"

**E79.** msg_121, 16 November 2026. [HIS MESSAGE]. Prose. After his quotation of a skeleton line ("The collapse acts on M3,1 only, and not on the internal dimensions."):
> We need to update this. We said that the collapse happens on internal dimensions. This is what explains decay.

**E80.** msg_885, 30 November 2026. [HIS MESSAGE]. Prose.
> Remember that granularity supplies values for every dimension, and collapse operates on every dimension, not just m3,1.

**E81.** msg_908, 30 November 2026. [HIS MESSAGE]. Prose.
> I want to make sure decay is using collapse over all dimensions, and only allowing the options allowed by granularity

**E82.** msg_968, 1 December 2026, `msg_968_2026-12-01_decays_collapse_per_space_separates_the_particle.txt`, answering "Where do decays fit?". [HIS MESSAGE]. Prose.
> This is just a natural result of the collapse acting on each dimension independently (but because there are no valid solutions where it acts on independent internal dimensions, it looks like it acts on internal spaces) based on what granularity allows. Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart so that the particle is separated.

**E83.** msg_685 and msg_693, 27 November 2026. [HIS MESSAGE]. Prose.
> msg_685: "This is almost certainly collapse happening on each internal space. At some point, the internal spaces will collapse far enough away to that they will become two particles."
> msg_693: "lifestimes is solved by collapse and granularity operating in each internal space separately. We don't need an internal spae for it"

**E84.** REG line 53, entry 2.5, with msg_1454 (6 December 2026) as REG quotes it. [REGISTER; HIS MESSAGE, as REG quotes it]. Prose.
> | 2.5 | It acts on each internal space separately: each internal space's part of a collapse reads only that space's own block (SEPARATE; ...). The session's note: which split of the spaces "its own block" is read in, if the Geometry holds a pairing between spaces (msg_1446), is not yet understood (A2's footnote); the entry itself is the author's. | msg_1454 (6 December 2026), to "is "the Collapse acts on each internal space separately" something that just is, or should we derive it? ...": "It just is. We can say "It was to. Otherwise, life could not exist"." Earlier (13 November 2026, msg_77): "And also on each specific part of the internal dimension, correct? There was amguidity (two options) for what we mean by part." ...

**E85.** OC line 40, R4. [OBJECT FILE]. Both.
> R4 acting on every dimension, not just M3,1 (msg_885, 30 Nov): z has one external and seven internal blocks; a per-dimension change is out = replace z i (replace (z i) d w), with out i d = w and every other dimension and block unchanged (`dimension_replace_only`); per dimension and per space reach exactly the candidates (`some_map_iff_candidate`, `some_block_map_iff_candidate`). **Earlier and different, 13 Nov 2026, 08:35 (msg_66):** ... **Later, 14:42 (msg_76):** ... The later leads; msg_66 is kept beside it.

**E86.** OC line 243, COL-5. [OBJECT FILE]. Both.
> **COL-5. Separately in each internal space (or dimension).** `SeparateMap C := ∃ c, ∀ x a, C x a = c a (x a)`; `shift_uses_own_space`: z_i = z′_i ⇒ shift(z)_i = shift(z′)_i; per dimension and per space reach the same candidates. ... State: **DEFINED**; **HIDDEN CHOICE** in `Ownership.Event` and `Decay.Event`: the structure entry `component : (i : S) → ℝ → O → (Frame → W i) → Frame → W i` lets block i's output read only block i's history, every correlation carried by the common label o (`separate_maps_obstruction`, CFO\Ownership.lean:500). No theorem statement that uses `Event` names this; it is msg_714's premise, built into the type. **A2's footnote** (...): "Results that use only totals and sizes stay the same under a change of basis. Results that use "the collapse acts separately on each internal space" and "no finer than an internal space" (registry 2.2) depend on which basis the spaces are. For those, the choice of basis is part of the physics." ...

**E87.** OC lines 470 to 472, X-3, X-4, X-5. [OBJECT FILE]. Both.
> | X-3 | Separate maps (choice) | FIXED | msg_714; `SeparateMap`; built into `Event` (HIDDEN CHOICE, COL-5); ... | COL-5 |
> | X-4 | Per space or per dimension (choice) | FREE BY RESULT | both reach exactly the candidates: `some_map_iff_candidate`, `some_block_map_iff_candidate` (CFO\Decay.lean:199, :207) | msg_871, msg_968 |
> | X-5 | Where it acts: every internal space and M3,1 (choice) | FIXED | msg_992 (msg_66 kept beside it) | R4 |

**E88.** DL lines 81 to 87 and 199 to 202. [AN ASSISTANT'S DOCUMENT]. Mathematics.
> structure Event (W : I → Type) (O F : Type) where
>   support : ℝ → History W F → O → Prop
>   count : O → ℕ
>   component : (i : I) → ℝ → (o : O) → (F → W i) → Fin (count o) → F → W i
> theorem some_map_iff_candidate (g : Granularity W) (test) (b : Boundary W F) (T z y) :
>     (∃ ev : Event W Unit F, CanProduce ev g test b T z y) ↔ Candidate g test b z y := by
>   refine ⟨fun ⟨_, h⟩ => h.1, fun h => ?_⟩
>   exact ⟨emit (fun _ => y) (fun _ _ _ => True), h, (), trivial, rfl⟩

**E89.** REF line 1441, item 17. [AN ASSISTANT'S DOCUMENT]. Prose.
> 17. The seven internal spaces: OC is written on the seven internal spaces of 2 December (l.21). The author's decision of 18 December, msg_2159 ...: "The site's 16: x, y, z, ct and 12 internal directions (1 charge, 3 spin, 8 colour), with flavour, inertia and the two couplings carried without coordinates of their own." It supersedes those seven spaces. The Collapse's per-space rows ... have not been rewritten on the 16.

**E90.** 9.4 lines 312 and 315. [SITE PAGE]. Prose.
> The earlier construction assigned a history to each of seven internal spaces and to M3,1. The particle reconstruction uses a linked space for each matter slot, with three spin, eight colour and one electric coordinate.
> Each constituent keeps its own argument of X. ... On X there is no general rule assigning a sharp winding to every coordinate.

**E91.** 9.4 line 321. [SITE PAGE]. Both.
> A separate rule, C_i(H) = c_i(H_i, λ), can describe a component once the joint label is available, provided it reproduces the selected correlations. The old equality of reachable candidates under regrouping dimensions into spaces gave no independence of the draws. Independent signs for a pair supported only on ++ and −− with shares ¾ and ¼ invent mixed signs with probability ⅜.

**E92.** msg_967, 1 December 2026, `msg_967_2026-12-01_geometry_collapse_principles_central_results.txt`. [HIS MESSAGE]. Prose.
> I'd like to mention that collapse collapses every wave function (past and future)
> Collapse forces everthing in the observable universe to be dependent.

**E93.** 17 October 2026, as OC line 504 and MEM-2 line 12 quote it. [HIS MESSAGE, as OC quotes it]. Prose.
> "all objects have a non zero wave function in all M3,1 locations in the the observable universe. When you observe an object, yo collapse the wave function. So this observation LITERLY effects every single particle in the observable universe in the present, paste and future".

**E94.** MEM-2 lines 13 to 16. [AN ASSISTANT'S DOCUMENT quoting his words]. Prose. 19 Oct: "The wave function is degined for m3,1 in the entire observable universe."; 21 Oct: "the overlap is in the m3,1 region … So, collapsing the wave function of particle 1 effects te center of mass of particle 2."; 5 Nov (RL-490): "it's not overlap of internal spaces, it's overlap in m3,1,"; 17 Oct (W-0074, MEM-2 line 22): "There's probably no overlap (or not much) in the internal spaces."

**E95.** PR lines 177 to 179, C2. [REGISTER]. Both.
> **C2. The collapse makes everything in the observable universe dependent.** Every object's wave is nonzero everywhere in the observable universe, so one collapse affects every particle, past, present and future, through overlap in M3,1 (settled).
> - **Math** (`OBJECT_COLLAPSE_v0.1.md`, COL-13; label HINT, state PROSE ONLY): ∀X, ∀x in the observable universe, ψ_X(x) ≠ 0. On file: the joint wave Ψ(i, r) = Σ_λ b_λ(i) φ_λ(r) and its cross term Q_λ Q_μ ⟨φ_μ, φ_λ⟩ (...). **Math: to define:** that a collapse of one wave changes the odds of every wave it overlaps.
> - Lean: proof to write. ...

**E96.** OC line 93, COL-13, and line 490, X-23. [OBJECT FILE]. Both. COL-13: "State: **PROSE ONLY.**" X-23: "| X-23 | C2's dependence: a collapse changes the odds of every wave it overlaps (relation) | NOT FIXED | a proof to write (principles C2), not data | C2; F1's overlap |".

**E97.** msg_1461, 6 December 2026. [HIS MESSAGE]. Prose.
> It's  pretty easy thing to calculate if you do a sample calculaton on m3,1 for a particles wave function. You can just do the calculation. You don't even need to derive anything.
>
> You can also show how collapsing on particle effeects the position and odds of another particle. I think it a good worked example to include in one of our documents.

**E98.** 9.4 lines 390 to 392 (the ratio test). [SITE PAGE]. Both.
> Keep the mask and coordinate shares of B fixed. Divide its normalised odds after the update by those before it, on occupied passing options.
> P⁺_i/P⁻_i = (v⁺_i/v⁻_i)(Z⁻/Z⁺)
> All odds stay fixed exactly when all volume ratios are equal there. One occupied option always qualifies.

**E99.** 9.5 line 332, its last three sentences. [SITE PAGE]. Prose.
> One packet alone has no zeros. This example has no open region of zero amplitude in spacetime. Universal wave overlap would require a further argument.

---

## 4. As finely as granularity allows: the minimum step, the tick

**E100.** REG line 50, entry 2.2. [REGISTER]. Both.
> | 2.2 | It acts as finely as granularity allows: no finer than an internal space. **Its mathematics, NEAREST (since v0.7; axiom A5 states the phrase "as finely as granularity allows"):** of all the next configurations Granularity allows, the collapse takes one at the least distance d = ‖x‖ + c\|t\| (the step in space plus c times the step in time). A step is the move of the whole wave configuration between two successive collapses. **Its frame (v0.10, the author's msg_1485):** x and t are measured in the frame that moves with the particle, in that frame's own units. In Lean (...`LeastStep.lean`), `MinimumScale.MS.LeastStep.Nearest c η cfg Pk`: for every k and every s ∈ Pass (Pk k) η, d c (cfg (k + 1) − cfg k) ≤ d c s, where d c (x, t) = ‖x‖ + c\|t\| and Pass P η = {(x, t) : ‖P.pairing x t‖ ≤ η}, the passing successors of the packet P (A4, UNTRACED). On NEAREST and on the passing successors as the collapse's options (SUCC-OPT, UNTRACED), `least_step`: ... d c (cfg (k + 1) − cfg k) = sInf (d c '' Pass (Pk k) η); that least length is attained whenever a passing successor exists (`least_step_exists`, on A8, UNTRACED). What the Lean shows beside it: the author's two statements (msg_1103) give `least_step_bound`, ...; they do not give a least step (`route_not_least`, on II-collapse's packet MS (41)); NEAREST is independent of them, relative to what is on file. Label: the author's (msg_1102, adopted by msg_1107): "An AXIOM that cannot be proven true or false. It is something that just is". How the collapse selects among least steps is out of scope (entry 2.1, msg_955). | msg_917: ...

**E101.** msg_917, 30 November 2026, `msg_917_2026-11-30_collapse_as_finely_as_granularity_allows.txt`. [HIS MESSAGE]. Prose.
> This makes sense because granularity wouldn't permit a change in anything finer then an internal space. It's impossible to have a standing wave that fine. Granularity doesn't permit it. So, I think we've shows that it "doesn't", not that it "can't ever". The rule is probably that collapse operates as finely as granularity allows.

**E102.** msg_919, 30 November 2026. [HIS MESSAGE]. Prose.
> I think codex forgot that collapse can only choose between options that granularity provides

**E103.** msg_1102 and msg_1107, 2 December 2026, as REG line 50 quotes them. [HIS MESSAGE, as REG quotes it]. Prose.
> msg_1102, to "A5: does "as finely as granularity allows" mean each collapse step is the least step?": "That's be intuition, but I don't know if we can prove it. If we can't prove it, we will just have to label it as "An AXIOM that cannot be proven true or false. It is something that just is". Either way, it's one of our fundamental axioms."
> msg_1107: "I'm happy to adopt all 16 items above."

**E104.** msg_1103, as PR line 69 quotes it. [HIS MESSAGE, as PR quotes it]. Prose. "granularity provies all the possibilities, and granularity provides the minimum step"

**E105.** PR lines 67 to 71, the footnote's NEAREST. [REGISTER]. Both.
> - **"As finely as granularity allows": its math, NEAREST** (the author's yes to item 1 of the one list at the stop, msg_1107). Of all the next configurations Granularity allows, the collapse takes one at the least distance d = ‖x‖ + c|t|, ... ("time is a distance", msg_996). For every collapse k of a pattern, its step s_k = (x_k, t_k) is a passing successor of the packet P_k before it, s_k ∈ S_η(P_k) = {(x, t) : ‖A_k(x, t)‖ ≤ η}, with A_k the packet's pairing with its translate by (x, t) (MS A3 and A4, UNTRACED), and d(s_k) ≤ d(s) for every s ∈ S_η(P_k). ...
>   - **What a step is** (item 2 of the same list, msg_1107): the move of the whole wave configuration between two successive collapses, not the place where an observation makes the outcome definite.
>   - **Not yet understood:** whether NEAREST follows once what an option is (GRN-OPT, the Granularity file), the tie of `passes` to Granularity's 𝒜_a (K-X.15), the pairing of an old and a new configuration (X-20, the Collapse file) and the tick (TM-5, the Collapse file) are defined (...). Which least step the collapse takes is out of scope (msg_955).

**E106.** OC line 256, COL-12. [OBJECT FILE]. Both.
> **COL-12. As finely as Granularity allows.** odds(o) = 0 if ¬passes(o) (`zero_odds_of_merge`); an incomplete daughter gives its label zero odds (`incomplete_daughter_zero`). "No finer than an internal space" (registry 2.2) has no equation here ... State: **DEFINED** (the filter; registry 2.2's first clause, "as finely as granularity allows", is DEFINED as NEAREST, label AXIOM ...); registry 2.2's second clause, "no finer than an internal space", **PROSE ONLY** here (no mathematics on file).

**E107.** OC line 42, "Not responsible for", its first items. [OBJECT FILE]. Prose.
> **Not responsible for:** which options exist, what an option is and the filter `passes` (Granularity: GRN-OPT, ...); ... the minimum step (Granularity: GRN-20) and the top frequency (Granularity: GRN-U with K-X.13); registry 2.2 (the registry, `THINGS_THAT_JUST_ARE.md`); ...

**E108.** REF lines 1010 and 1021 (headings, Part B). [AN ASSISTANT'S DOCUMENT]. Prose. "GRN-012: registry 2.2's second clause, "no finer than an internal space", in mathematics" (MAP line 738: "(NOT STATED ON FILE)"); "GRN-013: what an option is; the filter `passes`" (MAP line 747: "(NOT FIXED)"); MAP line 765: "GRN-015: η and η_max, the thresholds of the minimum step (FILES DISAGREE)"; MAP line 869: "GRN-027: NEAREST, the least step itself (FILES DISAGREE)".

**E109.** 9.9 lines 307, 313, 356 and 357. [SITE PAGE]. Both.
> We can ask for a lower bound on every passing comparison, the shortest comparison the packet allows, or the step a whole history actually takes. Each question needs more information than the preceding one.
> θ_j = k_j·x − ω_jt, A(s) = Σ w_j eiθⱼ, |A(s)| ≤ η < 1, η ≥ 0.
> The pairing is continuous by dominated convergence and A(0) = 1. Even without a frequency bound, one fixed packet excludes a neighborhood of zero. If any step passes, intersect the closed passing set with the closed ball out to that step. Compactness in four coordinates gives a positive attained minimum. ...
> Applying this bound to successive collapses requires the further premise that each successor passes for its previous packet. The axiom NEAREST selects a least passing step. ... One must show that a minimizer extends to an allowed history or explicitly restrict the minimization to steps that do.

**E110.** 9.9 line 336. [SITE PAGE]. Both.
> If the occupied frequencies span a band of width Δω > 0, rotate away its midpoint. Until the phase arc spans π, every real part is at least cos(Δω|t|/2). Hence |t| ≥ 2 arccos(η)/Δω. ... A single frequency never passes by waiting. ...

**E111.** 9.14 line 332, its first sentence. [SITE PAGE]. Prose.
> At zero threshold the NEAREST proposal selects the first positive zero for pure time steps if that zero exists and extends to a permitted history.

**E112.** 9.4 line 406, its first sentence. [SITE PAGE]. Prose. "Choosing the nearest passing step cannot create one where none exists."

**E113.** msg_715, 28 November 2026, as MEM-5 line 11 quotes it, with MEM-5's summary of the document. [HIS MESSAGE, as MEM-5 quotes it; AN ASSISTANT'S DOCUMENT]. Prose.
> "I put the minimum step size proof in the downloads folder. Please check it and upload it to Github in the correct place. we can also use it in the work we're doing now"
MEM-5 line 13: "Result: for a complete packet (action Q = n hbar, n >= 1) compared mode by mode with its previous configuration (overlap A = sum p_j exp(i theta_j)), an accepted candidate with |A| <= eta has r + c|dt| >= (1 - eta_max) hbar c / E_cap, E_cap a finite bound on the positive energy that governs the phases; pure fourth-coordinate step included (its eq. 32)."

**E114.** msg_868, 30 November 2026, a paste he sent. [HIS MESSAGE (a paste; who composed it is not said)]. Both.
> ts title is "Minimum Collapse Separation in \(M^{3,1}\)".
> It compares the same particle's previous wave configuration with its proposed next configuration, using a profile across space and time. Requiring nonoverlap yields:
> \[
> \boxed{\Delta X^A K_{AB}\Delta X^B\ge 2}
> \]
> This excludes a neighborhood around the previous configuration, including purely temporal displacement. The document labels this a conditional geometric proof, with the nonoverlap rule and profile requirements stated explicitly.

**E115.** msg_934 (30 Nov), as OC line 526 quotes it. [HIS MESSAGE, as OC quotes it]. Prose. "planks constant and physics says that the peices can't move too far away."

**E116.** msg_1241, 3 December 2026, after his quotation "the smallest transition". [HIS MESSAGE]. Prose.
> This is held by granularity and collapse. You can reference these object and say that we will be releasing a manuscript abou them in the near future

**E117.** REF lines 1595 to 1604, COL-014. [AN ASSISTANT'S DOCUMENT]. Prose. "State: NOT FIXED"; Note: "TO_FIX section 3, D-10, sets the two scale references side by side (OC TM-5: registry entry 3.3; OR K-1.7: π/ω_max). Neither file gives a value, ..."

---

## 5. What it keeps: conservation (energy, momentum, charge, the signed baryon number), at once

**E118.** msg_955, 1 December 2026, `msg_955_2026-12-01_collapse_obeys_conservation_how_it_works_out_of_scope.txt`, line 17 and the end of line 18. [HIS MESSAGE]. Prose. The second sentence of line 17 and the first part of line 18 hold a word this work does not use. Quoted:
> yes. ... Isn't that a simple proof?
> ... --> Collapse obeys conservation.

**E119.** msg_956, 1 December 2026, `msg_956_2026-12-01_collapse_obeying_conservation_is_unprovable_axiom.txt`. [HIS MESSAGE]. Prose. Line 26 and the last sentence of line 28:
> To clarify, my belief that we'd derive them is because we'd show that there is no mechanism for energy to be gained  or lost.
> This statement is unprovable, and needs to be made an axiom
The sentence before it ("It's impossible to prove ...") and the first sentence of line 28 hold a word this work does not use.

**E120.** msg_963, 1 December 2026. [HIS MESSAGE]. Prose. Both sentences hold a word this work does not use. As the file name gives its subject: with conservation as an axiom, the premise that the collapse keeps everything is proved from it.

**E121.** msg_932 (30 Nov), as OC line 526 quotes it. [HIS MESSAGE, as OC quotes it]. Prose. "all the energy needs to be part of a valid particle."

**E122.** msg_1095, 2 December 2026. [HIS MESSAGE]. Prose.
> Basically, there will be virtually zero valid collapse options where the particles overlap. So, we can derive momentum from what we already have.
The next sentence holds a word this work does not use.

**E123.** PR lines 189 to 194, C4. [REGISTER]. Both.
> **C4. The collapse moves content and never removes it.** It follows from the conservation axiom (msg_955, msg_963).
> - Lean: `CollapseFromObservation/ConservationAxiom.lean`, `collapse_keeps_of_conservation`, from A3 and A5.
> - Level 2:
>   - it cannot be proved without the axiom for a wave spread over several options (`CollapseAxiom.lean`, `dice_does_not_imply_keeps`); from a definite state it holds with no axiom (`dice_keeps_on_whole`);
>   - the wave spans only options with the same conserved totals (`ConservationAxiom.lean`, `faces_agree_of_conservation`);
>   - in a decay, the daughters' totals add up to the parent's (`TotalsKept.lean`, `decay_totals_kept`).

**E124.** OC line 26 (ten lines 6). [OBJECT FILE]. Both.
> 6. **Keeps every conserved total** (A3 on each outcome): wtotal q c = wtotal q b, wtotal q b = Σ_j q_j|b_j|²; ⟺ ∀ j, passes(j) ∧ b_j ≠ 0 ⇒ q_j = wtotal q b.

**E125.** OC line 258, COL-14. [OBJECT FILE]. Both.
> **COL-14. It keeps every conserved total** (C4). `Conservation Occurs Conserved := ∀ q, Conserved q → ∀ b c, Occurs b c → wtotal q c = wtotal q b`; ROLLS-OCCUR at the input b, the wave that collapses: `RollsOccurAt passes Occurs b := ∀ c, Roll passes b c → Occurs b c`; Theorem 1, at every input b with `RollsOccurAt passes Occurs b`, for every conserved q: ∀ j, passes j → b j ≠ 0 → q j = wtotal q b; Theorem 2: every roll from that input keeps every conserved total; on a whole input no axiom is needed; without the axiom the dice premises do not give it. ... (input 2·e_j, outcome e_j: q_j = 4 q_j; `rollsOccur_degenerate`) ... State: **DEFINED**, on `Roll`, retired (RC-6): "to be restated on the author's model once the collapse is fully defined".

**E126.** OC line 477, X-10. [OBJECT FILE]. Prose.
> | X-10 | The conserved totals (list) | held by A3, `A3_AND_P0_v0.6.md`, A3's row (a pointer; ...) | A3: the complete energy count, momentum at every moment, charge, the signed baryon count (...) | COL-14 |

**E127.** OC lines 478 to 480, X-11, X-12, X-13. [OBJECT FILE]. Both.
> | X-11 | How each conserved total is read on a space, COUNT-FORM (function) | NOT FIXED | "For each internal space, derive from the Geometry the comparison basis, each mode's reading and its orientation, and show that the collapse's form is diagonal there" (TOTALS-KEPT Appendix D); the observed conservations constrain it | C4's level-2 lines |
> | X-12 | The scope of a face: one space or the whole closed system (choice) | NOT FIXED | the per-space reading contradicts "the observation that a parent at rest decays into daughters that move apart" (...) | ... |
> | X-13 | The face condition on the faces the Geometry gives (relation) | FIXED, by A3 | `face_condition_of_conservation`; ... | C4 |

**E128.** REF lines 1706 to 1719, COL-023. [AN ASSISTANT'S DOCUMENT]. Prose. "State: SET BY A PREMISE"; "State before: NOT FIXED"; "Value: the totals are kept for the whole closed system, every kind added in once."; "Premise: the author's wording of 9 December 2026 (msg_1692, msg_1693): "the total amount of energy of a closed system, every kind added in once, does not change; energy cannot be created or destroyed.""; "Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. ... It does not name the internal spaces: this is the lead's reading of it, for him to correct."

**E129.** MAP lines 1267 to 1274, COL-023 (written before E128's acceptance is cited there). [AN ASSISTANT'S DOCUMENT]. Prose. Heading "(NOT FIXED)"; "6. Verdict: THE AUTHOR'S."

**E130.** 9.4 lines 335 and 336. [SITE PAGE]. Both. The third sentence of line 335 holds a word this work does not use.
> Impose conservation on every supported history separately. In one observer’s units, count energy, linear and angular momentum, charge and signed baryon number as required by the model. ... On corresponding complete accounts the requirement is
> Y(H⁺_λ, t) = Y(H⁻, t)   for every supported λ and every t.

**E131.** 9.4 lines 338 and 339. [SITE PAGE]. Both.
> In the old whole-face test, let a normalised input b have total Σ q_j|b_j|². If every occupied passing face can be the entire outcome at this input, its q_j must equal that total. This tests a special outcome model. ... Two equally weighted faces reading 0 and 2 average to 1 yet neither keeps 1. Applying this to all normalised inputs with an available face forces all readings to agree. Allowing arbitrary rescaling forces them all to zero. ...
> Keeping a signed total leaves room for opposite contributions to disappear together. ... This accounting construction leaves the identity of pieces through collapse open.

**E132.** 9.6 lines 343 and 345. [SITE PAGE]. Both.
> Apply the model’s conservation premises to the actual incoming wave, in one observer’s units, including every participant. Sum each additive reading over the pieces in each group, then over groups. That counts electric charge, signed baryon number and momentum exactly once. Energy also includes interactions between groups.
> E_in = Σ_i E_i + Σ_J, |J| ≥ 2 B_J

**E133.** OC line 165, COL-33, its passage on angular momentum. [OBJECT FILE]. Both.
> on each branch Q′ = Q, Δ(S + L) = 0 (angular momentum, ALERT C-B ...). **The spin part stays a difference for the author, not settled here:** central result 11, "the spin part of angular momentum is not covered"; C1-2D, "conserving the complete local energy and full vector angular momentum at each event"; Δ(S + L) = 0 with CE's S adds a kept quantity beyond A3's list, ...

**E134.** MEM-1 line 15. [AN ASSISTANT'S DOCUMENT]. Prose.
> Still usable and provable: every conserved total is the same before and after in every outcome; the collapse acts as finely as granularity allows (2.2), at all times (2.3), choosing only among granularity's options.

---

## 6. The odds

**E135.** msg_55, 13 November 2026, `msg_55_2026-11-13_collapse_is_a_dice_roll.txt`. [HIS MESSAGE]. Prose.
> I don't know. I suppose you could say that collapse pushes against geometry and granularity provides filters that stop the collapse from ending up at certain points.
>
> Collapse is more like a dice roll, do be honest. Geometry weights the dice, and granularity removes some values from the dice (it's a weighted (from geometry( dice with 100 sides, but it's missing 2,6,7 and several other sides because granularity took them). Collapse rolls the dice.

**E136.** msg_962, 1 December 2026. [HIS MESSAGE]. Prose.
> In general, I think that for all forces, it's the same mechanism... Here's the top level premise: It's just the probabilities from collapse.
> ...
> For the strong and the weak, it's the same thing... Collapse needs the overlap which causes the collapse to have a higher propability.
>
> The realization is that if collapse happens on space that has uneven cuvature, there is a higher  probability it favours the higher curvature. Overlaps cause higher curvature. So, we NEED an overlap.

**E137.** msg_1331, 4 December 2026. [HIS MESSAGE]. Prose.
> The agents will see this immediately when it starts the work. The higher the curvature, the more likely the collapse. We've already discussed this. ...

**E138.** msg_991, msg_994 (1 Dec) and msg_1075 (2 Dec), as OC lines 527 and 252 quote them. [HIS MESSAGE, as OC quotes it]. Prose.
> msg_991: "We already calculated the odds ... It's a result of the forces, and how curvature causes this."
> msg_994: "The odds are in the forces document on github. It's where we show that the probability is greater in curved space then flat space."
> msg_1075: "I am confident that they are correct. Also, there is a lean proof that shows it."

**E139.** msg_69 to msg_72 (13 Nov), as MEM-3 line 52 quotes them. [HIS MESSAGE, as MEM-3 quotes it]. Prose.
> "What I mean is that the probability is the square of the wave function. I'm pretty sure, but you can check. Trust the math/physics, not my words"

**E140.** msg_1447, msg_1453 and msg_1484, 6 December 2026. [HIS MESSAGE]. Prose.
> msg_1447 (on CHANCE-LOCAL): "Here's the way to solve this. It's a property of collapse, and we haven't audited collapse yet."
> msg_1453: "1. I think we need to write an article about the collapse (the odds, and how they're calculated from a particle taking all paths)."
> msg_1484: "yes" (to the index line: "**The odds of the Collapse**, from a particle taking all possible paths: when Granularity removes whole options, the odds of every option left rise by one common factor.")

**E141.** OC line 24 (ten lines 4) and lines 247 to 252, COL-7. [OBJECT FILE]. Both.
> 4. **Odds (one odds, in form, on its premises, since 2 December; earlier two definitions, ALARM 1).** (a) odds(o) = h(‖B_o‖²/Σ_{o′}‖B_{o′}‖²), h(p) = p on ChanceMerge, ChanceNonneg, ChanceCertain; (b) odds(i) = p_i w_i / Σ_j p_j w_j, w = √det h = 1/f on the held rulers. Joined (ODDS-JOIN, `c3_odds_eq_f1_odds_iff`): with every option passing, and the physical volume of option i vol_i = V · p_i · w_i (`PhysVolOfOption`), (a) = (b) at every option exactly when REGION-ACTION holds (UNTRACED). ...
> COL-7 (a): "h(p) = p on ChanceMerge (h(p + q) = h p + h q for p, q ≥ 0, p + q ≤ 1), ChanceNonneg, ChanceCertain (h 1 = 1). UNTRACED. Lean: `odds` (CFO\DefinedOptions.lean:143), `odds_eq_share` (:208), `chance_eq_share` (CFO\Chances.lean:164)."; (c) CE's phase interval; (d) "A decay opportunity: p_a(H, v) = Σ_j w_j ∫_{T_{a,j}(H,v)} |φ_j|² dV_{0,j} (II-C (2); LT-P16 IMPORT, LT-P17 and LT-P18 UNTRACED)."; State: "**DEFINED: one odds, in form, on its premises** ... REGION-ACTION stays UNTRACED; its derivation from the Geometry is not yet understood. ... Holding the odds is not holding how the collapse works: which option is drawn stays out of scope (registry 2.1, msg_955)."

**E142.** OC line 254, COL-8. [OBJECT FILE]. Both.
> **COL-8. The draw.** `Choice passes b h := {o : Fin k // 0 < odds passes b h o}`; `positive_odds_iff`; `rejected_odds_zero`; one o for every block and frame (...). ... Label: SUPPORT UNTRACED; which member is drawn is "supplied by Collapse (registry 2.1)" (Lean docstring). ... State: **DEFINED**; the draw itself **OUT OF SCOPE, by his word**.

**E143.** OC line 474, X-7, and line 583, ALARM 1. [OBJECT FILE]. Both. X-7: "FIXED in form, on its premises: one odds since 2 December ... Earlier: NOT FIXED (ALARM 1)". ALARM 1: "Two options with equal shares and different factors get equal odds under (a), different under (b) (`curved_odds_gt_flat`)."

**E144.** PR lines 182 to 186, C3. [REGISTER]. Both.
> **C3. Granularity removes options; the collapse rolls among what is left** (msg_55, msg_919).
> ... COLLAPSE-DEF's `Choice` and `positive_odds_iff`: the collapse draws only options the wave occupies and granularity passes; ... **One odds** (item 8, 2c, the hold lifted 2 December, msg_1075 ...): C3 states one odds: the share of physical volume, the wave own share at the option times the local factor, among the options granularity passes: `c3_odds_eq_f1_odds_iff`, `filtered_odds` (...). Its premises at their labels: the three chance premises (UNTRACED) and REGION-ACTION (UNTRACED; ...).

**E145.** REF lines 1682 to 1693, COL-021. [AN ASSISTANT'S DOCUMENT]. Both. "State: GIVEN BY THE MATHEMATICS"; "Settled for now: accepted by the author on 18 December 2026 (msg_2170): the two forms of the odds on the site's pages 9.3 and 9.4 are read as one formula ... The lead has not checked that reading."

**E146.** MAP lines 1246 to 1256, COL-021. [AN ASSISTANT'S DOCUMENT]. Prose. "6. Verdict: NOT YET UNDERSTOOD. What in the Geometry makes a wave's action at an option proportional to that option's physical volume (REGION-ACTION) is not yet understood (OC l.252)."

**E147.** 9.4 lines 326 to 332. [SITE PAGE]. Both.
> w_λ = Σ_j∈Iλ |c_j|²,   Ψ_λ = Σ_j∈Iλ c_jΞ_j / √w_λ   (w_λ > 0).
> ... Subtract the two probability sums to get F(u + v) = F(u) + F(v). Since F(1) = 1, equal subdivisions fix rational shares. Nonnegativity gives monotonicity and hence F(u) = u. The preparation and response assumptions carry the argument.
> P_i = m_ip_iv_i / Z,   Z = Σ m_jp_jv_j > 0.
> Exactly the occupied passing options have positive odds. ... Increasing v_i raises its odds strictly if another passing competitor is occupied. Thus the curvature claim needs a rule connecting curvature to v. Include each cell’s physical volume once. Agreement with calibrated channel actions requires proportionality by one common factor. Equal coordinate shares at volumes 1 and 2 give ⅓ and ⅔, while equal channel actions give halves. Zero surviving weight leaves this rule undefined.

**E148.** 9.5 lines 325 to 328 and 340. [SITE PAGE]. Both. (The fourth sentence of 9.5 line 339 holds a word this work does not use.)
> Q_i = P_i/s on K   Q_i = 0 elsewhere.
> Only occupied, admitted outcomes have positive probability. Zero surviving weight gives no distribution. ...
> The precise test for this rule is Q_iP_j = Q_jP_i for all retained pairs, with Q normalized and zero outside K. Sum over j in K to get sQ_i = P_i. Substitution proves the converse. ...
> dV = √det(h) d³x   P_i = p_iw_i/S for i in K   S = ∑_K p_jw_j.

**E149.** 9.6 line 355. [SITE PAGE]. Both. "p = Σ_i ∈ T a_iv_i / Σ_i ∈ K a_iv_i."

---

## 7. What is there afterwards

**E150.** msg_72, 13 November 2026, `msg_72_2026-11-13_collapse_freezes_the_position_dedicated_codex_agent_on_all_paths.txt`. [HIS MESSAGE]. Prose.
> The collapse is essentially freezing the position, and the wave function collapses because we now know where it is. This is also why the wave function extends into the past and future I think.

**E151.** RL-224 (28 Oct): his "yes" to the session's restatement, as MEM-3 lines 10 and 25 give it. [AN ASSISTANT'S DOCUMENT quoting a restatement he answered]. Prose.
> "Now I understand: you don't narrow the wave. The collapse moves its centre slightly to the drawn position, and because the wave is built from its centre, rebuilding it around the new centre moves the whole film, past and future, by that same small amount, with its shape and velocity unchanged. Is that your model?"
MEM-3 line 25: "The rigid move ... is MY restatement, which Chris answered with "yes". Chris's typed words say: "adjusted lightly", "the center will shift slightly", "when we build the wave function, the wave function has also moved slightly"." MEM-3 line 37: "**My rigid-move wording of 28 Oct is withdrawn.**"

**E152.** RL-226 (28 Oct), as OC line 510 quotes it. [HIS MESSAGE, as OC quotes it]. Prose. "I like my explanation better then your reframing with the question above. It feels like you're trying to water the idea down, or move it inline with other thoeries."

**E153.** msg_46, line 3 (to whether the wave built again may be a different standing wave). [HIS MESSAGE]. Prose. "Yes, this is exactly what happens."

**E154.** msg_921, 30 November 2026. [HIS MESSAGE]. Prose.
> The collapse has to pick a stable solution. In a decay, there are probably no other particles around, so the demaining particles need to form a stable particle.

**E155.** msg_36 (12 Nov) and msg_112 (16 Nov), as OC lines 514 and 520 quote them. [HIS MESSAGE, as OC quotes it]. Prose.
> msg_36: "It's just the chance that it will collapse to another admissable (stable) state."
> msg_112: "The stability comes from the small amount of admissable possibilities that are passed from granularity to collapse."

**E156.** msg_1455, 6 December 2026, after his quotation of the session's line. [HIS MESSAGE]. Prose.
> I don't think one reading is enough. If there are three degrees of freedom, I think we need three reading (I think). We also collape the past and the future so we can encode velocity.

**E157.** REG line 54, entry 2.6, with msg_1474 and msg_1476. [REGISTER; HIS MESSAGE]. Prose.
> | 2.6 | Wherever it acts, a next step exists: at least one passing next configuration of the packet (A8; ...). | msg_1474 (6 December 2026): "Agreed, but I don't know if we can derive them, this is more just like logic. For example, life can't exist if there isn't a next step. So, if collapse is allowed to choose that, then life can't exist." msg_1476, ...: "yes". ...
(msg_1474 in B, `msg_1474_2026-12-06_collapse_compares_logic_life_needs_a_next_step.txt`, has the same words.)

**E158.** REG line 55, entry 2.7, with msg_1475, msg_1483, msg_1489, msg_1491 as REG quotes them. [REGISTER; HIS MESSAGE, as REG quotes it]. Prose.
> | 2.7 | It compares a wave with itself one step before and one step after: a configuration the Collapse registers does not interfere with its own past and its own future (A3's comparison, X-20; ...). The session's note (v0.10): the author reads it literally (msg_1483): no interference at any relative phase, at other places in time as in space. On that reading DERIVE-EPSILON-FLOOR (section 5, Fix C2) gives A4 with eta_max = 0. | msg_1475 ...: "Yes, and also with itself on step in the future." ... msg_1483 ...: "I mean this quite literally. Granularity enforces a minium distance in m3. ... The wave function can't interfere with itself at different locations on m3. It also can't interfere with itself on other locations on m1. But, we really need to take the distance as the square of all 4 dimensions. ..." msg_1489 ...: "I suppose both are true. It is (a), but (b) is also true." ... msg_1491 ...: "I'm nervous answering this question because the interference is just a natural consequence of the math." ...

**E159.** OC lines 15 to 17 (the compact form) and line 241, COL-4. [OBJECT FILE]. Both.
> ℓ ∈ Λ_a(H⁻),  X⁺ = 𝒞^{(a)}_{T*,ℓ}(H⁻),  (u⁺_{b,d}, π⁺_{b,d}) = π_{b,d} X⁺ on all of K_{b,x_d}
> **COL-4. What is there after: the event map.** ... (S): X⁺ ∈ {Z : Y_A(Z, T*) = Y_A(X⁻, T*)}, "one level set", which "supplies neither Λ_a nor the wave returned by π_{b,d}𝒞". ... State: **DEFINED** as a type; its values **OUT OF SCOPE, by his word** (msg_955).

**E160.** OC lines 262 to 269, COL-16. [OBJECT FILE]. Both.
> **COL-16. The outcome's form.** Five forms on file:
> - (a) `Roll passes b c := SharesSumOne c ∧ WholeShares c ∧ OnDice passes b c`; a mixed input loses every occupied face but one (`mixed_every_whole_outcome_changes`). Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out").
> - (b) `phaseMap θ b = (j ↦ b_j e^{iθ_j})`: it empties no occupied mode (`no_mode_emptied`). COLLAPSE-FORM, UNTRACED.
> - (c) `centreShift D ϑ W (y) = e^{iϑ(y)} W(y − D)` (PAP1-21, F7; RL-224 HINT): keeps the total, leaves every share vector reachable. UNTRACED.
> - (d) CE's reset b′ = P_σ b/√p_σ; ...
> - (e) A placement of N whole units among k parts: C(N + k − 1, k − 1) of them, shares n_i/N (AUDIT_B B-3, gap GB-13).
> ... State: **DEFINED TWICE** (five forms), **ALARM 2**. By his word "not solvable until de have fully defined N5" (msg_992); the mechanism inside is out of scope (msg_955).

**E161.** OC lines 481, 487 and 488, X-14, X-20, X-21. [OBJECT FILE]. Prose. X-14: "The outcome's form (function) | NOT FIXED (ALARM 2)". X-20: "The physical pairing of the old and new wave (function) | NOT FIXED | ... A_a(−, +) = Σ_j conj(b⁻_aj) b⁺_aj / √(Q⁻_a Q⁺_a) on space a's modes, ... the physical identification of old with new is not on file". X-21: "One parent to separating daughters, the one-to-two map (function) | NOT FIXED | the data of I-5 (II-C Appendix D)".

**E162.** OC line 589 (differences inside the files). [OBJECT FILE]. Prose.
> **The wave after:** RL-224's "yes" to "you don't narrow the wave" against msg_72's "the wave function collapses because we now know where it is". Part of ALARM 2.

**E163.** OC line 275, COL-22. [OBJECT FILE]. Both.
> **COL-22. Decay: the collapse separating a particle's internal spaces** (result 10; msg_685, msg_968). `Decay.Event` with count(o) daughters; N = inf{k : ℓ_k ∈ T_k}, S(u) = Pr(U* > u); S_n = q^n, E N = 1/p; on a constant opportunity rate r and split share p, S(u) = e^{−rpu} (II-C (3)); for opportunities Δ apart S(u) = q^{⌊u/Δ⌋}, ... Stopped positive muon: mean 2.1969803(22) μs (MuLan, evaluated, IMPORT), inverse 455170.22(46) s⁻¹, the one combination λ_μ = r_μ p_μ. ... Label: first passage mathematics; (3) conditional on DY T3 (UNTRACED); the stability theorem "to write". ... State: **DEFINED** (interface, time statistics); stability **MISSING**.

**E164.** REF lines 1606 to 1620, COL-015. [AN ASSISTANT'S DOCUMENT]. Both. "Value: λ_μ = 10000000000000/21969803 s⁻¹ (AC2, candidate2 C11, "fraction"), exact as the inverse of 2.1969803 μs; its evaluation 455170.2170474628288656024817336778122225 s⁻¹ ..."; "State: FIXED ON FILE, NOT RE-CHECKED".

**E165.** 9.4 lines 404 and 405. [SITE PAGE]. Both.
> A centre shift ψ′(y) = eiθ(y)ψ(y − D) translates an integrable density and moves its finite centre by D. Mode phases b′_j = eiθjb_j preserve modal shares yet can change interference. ...
> If the old comparison demands zero integrated interference at every relative phase, the pairing with the compared copy must vanish. For an orthogonal family on which a translation acts by phases this requires Σ p_jeiθj = 0. A share above ½ makes cancellation impossible by the triangle inequality. Two equal shares require opposite phases. ...

**E166.** 9.6 lines 303, 394 and 396. [SITE PAGE]. Both.
> In this model a decay is the first collapse that leaves the parent as two or more complete, separated particles. We call them daughters.
> S₀ = 1, S_k = S_k−1(1 − p_k), S_n = ∏_k=1n (1 − p_k).
> ... Stability against decay means every reachable split chance vanishes. A long measured lifetime or a null search in one channel cannot establish exact stability.

**E167.** 9.6 line 432, its sixth sentence. [SITE PAGE]. Prose. "Collapse supplies the split without a separate decay force or a new internal space for lifetime."

**E168.** 9.7 line 311, its first sentence; 9.8 line 347, its first sentence. [SITE PAGE]. Prose.
> 9.7: "In the original description of a collision the waves overlap, Collapse selects a possibility that Granularity admits, and the particles move on."
> 9.8: "A physical collapse also needs a possible successor for each supported result."

---

## 8. What is out of scope

**E169.** PR line 33 (E1, its last sentence) and PR line 72. [REGISTER]. Prose. "How it works is out of scope."; "    - How the collapse works is out of scope (registry 2.1; msg_955)."

**E170.** msg_955, line 20. [HIS MESSAGE]. Prose.
> We might want to put a note saying "How collapse works is out of scope of this document". Personally, I think this (explaining collapse) is where mysticism enters into the picture. At the very least, it's not something we can or should attempt to solve as we build these papers.

**E171.** OC line 7 and line 17. [OBJECT FILE]. Prose.
> **How the collapse works is out of scope of this document** (registry 2.1; msg_955).
> Λ_a and 𝒞's values: how the collapse works, out of scope (msg_955).

**E172.** OC line 279, COL-25, without its two quotations of CE and the selector handoff, which hold a word this work does not use. [OBJECT FILE]. Prose.
> **COL-25. How the collapse works.** Which label is drawn; how the daughters are assembled; how a pair's content passes into light; "why a piece arrives with its sign"; the values of 𝒞^{(a)}_{T,ℓ}. Source: registry 2.1 (v0.4); msg_955; TOTALS-KEPT, "Stops at registry entry 2.1". Label: REGISTRY 2.1 (just is). Lean: goals `generalMove_goal`, `sinkShift_goal`, `localAssembly_goal` (CFO\DefinedTargets.lean) state these and "are not gaps to close". State: **OUT OF SCOPE, by his word** (msg_955: "it's not something we can or should attempt to solve as we build these papers"). ... Both construct, for one apparatus, which label is drawn and the values after; whether that lies inside this entry is the author's to say.

**E173.** OC line 571. [OBJECT FILE]. Prose.
> **Out of scope, by his word** (msg_955; registry 2.1, msg_892): which label is drawn; the values of 𝒞^{(a)}_{T,ℓ}; how daughters are assembled; how a pair's content passes into light; "why a piece arrives with its sign"; registry 2.4 ("Probably"), the change of one part's energy alone (msg_892: "This is probably just one of the misteries of the universe."). These are not gaps.

**E174.** REG line 52, entry 2.4. [REGISTER]. Prose.
> | 2.4 | **Probably (the author's word):** the collapse that changes one part's energy alone | msg_892: "This is probably just one of the misteries of the universe." OWN-1 derived everything around it: ... It stopped at that collapse itself. Marked "probably" until the author confirms it. |

**E175.** REF lines 1783 to 1794, COL-029. [AN ASSISTANT'S DOCUMENT]. Prose.
> - Settled for now: accepted by the author on 18 December 2026 (msg_2170), on the lead's suggestion. The analyser builds, for one apparatus, which label is drawn. That is inside how the collapse works, which the author put out of scope (msg_955). So this entry is not among the numbers to fix.

**E176.** msg_46, its last paragraph. [HIS MESSAGE]. Prose. "You can do the exact calculations, but I think you can understand my logic. It's actually a very complex operation that happens during the collapse. Also it's incredible to think that this is hapenning."

**E177.** msg_992 (E69), its last sentence. [HIS MESSAGE]. Prose. "If needed, we can work on these gaps, and mark anything related to N5 as not solvable until de have fully defined N5." OC line 32: "The outcome's form has five definitions on file (ALARM 2); the author: "mark anything related to N5 as not solvable until de have fully defined N5" (msg_992)."

**E178.** MEM-1 line 14. [AN ASSISTANT'S DOCUMENT]. Prose.
> Where a derivation reaches how the collapse works (assembly of daughters, annihilation's passage into light, which outcome, the sign on arrival): write "stops at registry entry 2.1 (just is); how the collapse works is out of scope" and go on. It is not a gap to close and not a question for Chris.

**E179.** msg_895 and msg_898, 30 November 2026 (OC line 526: "ON HOLD, lowest priority, msg_899"). [HIS MESSAGE]. Prose.
> msg_895: "All life. Maybe you didn't realize this, but life chooses to do things by manipulating the collapse. In biology, the collapse doesn't happen exactly like the probabilities suggest. Somehow life manages to subtly change the collapse, but always within the planks constant."
> msg_898: "I suppose it's "Belief alters reality via collapse", and not "thoughts create reality"."

---

## 9. Places where two entries say different things

Each pair side by side; nothing is decided here.

1. **Where it acts.** E77 (msg_66, 13 Nov 08:35): "I don't think the collapse effects the internal dimensions, just m3,1." | E76 (msg_76, 14:42 the same day): "Collapse has to happen on the internal dimensions as well as just m3,1."; also E79, E80, E69. OC line 586: "No result on file rests on msg_66."
2. **When.** E39 (RL-617, 8 Nov): "Yes, it's part of my Collapse" to "a collapse happens only at a tick" | E30, E31 (registry 2.3; msg_871, 30 Nov): "it happens in all times as well". OC line 588: "No result uses two of these on one object."
3. **The wave after.** E151 (RL-224, 28 Oct, his "yes" to "you don't narrow the wave ... by that same small amount, with its shape and velocity unchanged") | E34 (msg_46: "I deliberately didn't move all +.5"), E150 (msg_72: "the wave function collapses because we now know where it is"), E16 (msg_2150: "At every collapse, the wave function is at on place in x,y,z,t."). OC line 589 sets out the first pair.
4. **Per space or per dimension.** E31 (msg_871: "(a) every space, or (b) every dimension") | E76 (msg_76: "(a) each internal space. Or ... (b) each attribute of the quark") | E101 and E100 (msg_917; registry 2.2: "no finer than an internal space") | E82 (msg_968: "acting on each dimension independently (but ... it looks like it acts on internal spaces)"). OC X-4 (E87): FREE BY RESULT.
5. **The domain.** E70, E71 (OC: COL-3 PROSE ONLY; X-6 NOT FIXED) | E62 (9.4 line 308: "The domain is a premise."). E73: MAP and REF call it FILES DISAGREE.
6. **At once and conservation.** E51: C1-2D §1.3, "Conservation is enforced by a checked complete balance, not used to assert that it uniquely requires instantaneous global collapse." | A3 item 4 as E51 quotes it ("Changes are at once.") and E44 (msg_721, not quoted for its word). OC: "No equation contradicts another".
7. **At once across separated places.** E38, E40, E42 (RL-586: "Collapse happens everywhere isntantaneously."; msg_434; msg_714: "everywhere at once") | E67 (9.14 line 316: "Thus the relativity of simultaneity leaves the proposed pairing undetermined."), whose line 313 is a coordinate change taken from textbook physics.
8. **NEAREST's label.** E100, E103 (registry 2.2; msg_1102: "An AXIOM that cannot be proven true or false") | E111 (9.14 line 332: "the NEAREST proposal").
9. **NEAREST's frame.** E100, E74 (registry 2.2 v0.10; msg_1485: "it needs to be in the frame that moves with the particle") | E75 (9.9 line 305: "On the observer’s own clock and rulers use the combined length").
10. **The scope of a face.** E128 (REF COL-023: SET BY A PREMISE, "accepted by the author on 18 December 2026 (msg_2170)") | E127 (OC X-12: NOT FIXED) and E129 (MAP COL-023: "(NOT FIXED)", "Verdict: THE AUTHOR'S").
11. **The outcome's form.** E160: (a) `Roll` "loses every occupied face but one" on a mixed input | (b) `phaseMap` "empties no occupied mode". OC line 584: ALARM 2.
12. **The odds.** E141, E143: (a) the wave's action share | (b) the share times the local factor; "Two options with equal shares and different factors get equal odds under (a), different under (b)". Joined only on REGION-ACTION (UNTRACED). E147 (9.4 line 332): "Equal coordinate shares at volumes 1 and 2 give ⅓ and ⅔, while equal channel actions give halves."
13. **Daughters.** E161 (OC X-21: the one-to-two map, NOT FIXED, with data named) | E172, E173 (OC COL-25 and line 571: "how daughters are assembled" is out of scope by his word).
14. **The spin analyser.** E172 (OC line 279: "whether that lies inside this entry is the author's to say") and OC S-1, S-2 "FIXED, in CE" (REF line 1793) | E175 (REF COL-029: "That is inside how the collapse works ... So this entry is not among the numbers to fix.", msg_2170).
15. **The tick's scale.** E117 (REF COL-014: OC TM-5's reference, registry entry 3.3) | the Granularity file's K-1.7, π/ω_max (as REF COL-014 quotes it).
16. **What is kept.** E133 (CE's Δ(S + L) = 0, the spin part included) | E126 (A3's list, without angular momentum); OC: "adds a kept quantity beyond A3's list, ... and does not contradict what A3 states".
17. **Whether conservation is derived.** E18 (msg_935, 30 Nov: "then we'll show that it follows that nothing can possibly be lost") | E118, E119 (msg_955 and msg_956, 1 Dec: "Collapse obeys conservation."; "This statement is unprovable, and needs to be made an axiom").
18. **What "the collapse" is on file.** E29: DEFINITIONS_AUDIT T-31, "PROSE ONLY" | OC: "DEFINED as a type".
19. **The point and the label.** E15 (P2 M8: a collapse is a point o ∈ Ω) | E7, E8 (OC: o is a label among the options) — E17: "two objects that share a letter".
20. **The internal spaces.** E48, E85 (OC: one external and seven internal blocks) | E89 (msg_2159, as REF quotes it: x, y, z, ct and 12 internal directions; "It supersedes those seven spaces").

## 10. Places not quoted because of a word

Each holds one of the six words or phrases the brief bars from quotation:
- msg_955, line 17, its second sentence, and line 18 before the arrow (B).
- msg_956, line 28, its first sentence, and the quoted sentence before "This statement is unprovable" (B).
- msg_963, both sentences (B). msg_721, its one sentence (B). msg_1095, the sentence after "So, we can derive momentum from what we already have." (B). msg_122, its second answer (B). msg_935, its last sentence (B).
- RL-586, its first sentence (OC line 512; MEM-2 line 18).
- OC line 4, the note's first sentence; OC line 46 (CE's own limit); OC line 121, the C1-2D C-TIME sentence and the third Lean name of its list; OC line 279, the quotations of CE and the selector handoff; OC line 652 (the paragraph after the premise table).
- PR line 174 (its Lean names).
- 9.4 line 314, its last sentence; 9.4 line 335, its third sentence; 9.4 line 392, its fourth sentence; 9.4 line 393 and lines 397 to 400 (the clock relation and the proposed clock equation).
- 9.5 line 318, its third sentence; 9.5 line 339, its fourth sentence; 9.5 lines 345 and 347; 9.5 line 362, its last sentence.
- 9.8 line 320, its third sentence. 9.9 line 304, its third sentence; 9.9 line 382, its fourth sentence.
- 9.14 line 309, its third and fifth sentences; 9.14 line 319, its fifth sentence.
- 9.16 line 380, its fifth sentence.

## 11. What was not read

- OC lines 298 to 461 (the per-space constant tables of Layer 3; their rows are known here only from the summary lines in the Layer 2 blocks) and lines 665 to 975 (the change logs).
- REF outside Part C; MAP parts A and B, and in part C the blocks other than COL-010, COL-018 and COL-020 to COL-023 (read: lines 1076 to 1105, 1154 to 1165, 1223 to 1275, 1341 to 1390).
- P2 v0.7 except lines 1 to 60 and 82 to 133; the standing-wave file v0.5 except lines 1 to 40 (a search found no sentence on the collapse in it, only the Lean folder name at its line 66).
- Site: 9.4, 9.5, 9.6 and 9.14 were read whole; 9.7, 9.8 and 9.9 only in the lines a search for collapse words found and in 9.8 lines 305 to 310 and 9.9 lines 304 to 317 and 352 to 359; 9.16 only in the lines a search for collapse words found. Pages 9.0 to 9.3, 9.10 to 9.13 and 9.15 were not opened.
- Archive A: only its file names (compared with B). Archive B: the 70 files whose names speak of the collapse were read whole; no other file of B was opened. The message files msg_1102, msg_1107, msg_1454, msg_1475, msg_1483, msg_1485, msg_1489, msg_1491, msg_2159 and msg_2170 were not opened: they are quoted here as REG, OC, REF or GEO quote them.
- `DECISIONS.md` (the RL entries): not opened; the RL quotations are OC's and the MEM notes'.
- Lean: only DL lines 48 to 54, 77 to 87, 119 to 153 and 199 to 213, through a search. No other Lean file was opened.
- Not opened: the published *Collapse as a complete physical event* (CE), the author's edition of 2 December (C1-2D), the appendix II-collapse (II-C), `SECONDARY_AXIOMS`, the Granularity and Geometry object files, `DEFINITIONS_AUDIT_v0.1.md`, `A3_AND_P0`, `FIX_LOG_2.md`, the reading files of `fixing\readings\` (only search hits in `READING_gerlach_stern_1922.md` and `READING_mulan_2013.md`).

*Written by Claude (writer of the Collapse ledger, 18 December 2026). Quotations are the files'; every number is copied as printed.*
