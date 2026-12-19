# Ledger: what the files on disk say the Geometry is, as mathematics

18 December 2026. A reader's ledger, written for the lead before A1 and A2 are restated as formal premises. Read only. Nothing here is derived, judged or reworded. Every quotation is copied exactly, spelling mistakes included; where a quotation is shortened, "..." marks the cut. Each one gives its file and line.

**Conventions.**
- Message archive folders. **B** = `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` (2,068 entries). **A** = `GR\chris_words\` (967 entries). Every message file in A also stands in B under the same name. The two copies of msg_1444_1445, msg_1446, msg_2149 and msg_2150 were compared with `diff` and are identical; the other copies were not compared. Files are cited by their name in B.
- Site pages are cited in the repository `SITES\yang-mass-gap` (HEAD 0e90ef7, 18 December 2026 07:49). Line numbers are those of the HTML file. The HTML was stripped to text: tags removed, entities decoded, `<sub>x</sub>` written `_x`, table cells joined with " | ".
- Labels. [HIS MESSAGE]: his own words in a message. [HIS PASTE]: text the archive marks as pasted by him; who composed it is said each time. [HIS ARTICLE]: the site page marked "Written by Chris"; where he marks a passage of it as an AI's words, that is said. [ASSISTANT-WRITTEN]: written by an assistant; approvals by the author are named with their message number where the file names them. [SITE PAGE, no byline]: a site page that names no writer.
- Where a message file shows the session's question quoted by him, the question is shown as "(quoting the session: ...)" and is not counted as his words.

---

## 1. A1 and A2 as they stand

**File:** `TR\library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`. Its line 3: "**Status: CANDIDATE (4 December 2026).** This file is a candidate for version 0.7 of the axioms' source. ... it is not the source of truth until the author says so". [ASSISTANT-WRITTEN; line 25 heads the table "## Axioms (agreed, msg_966; A3 defined, msg_976; the standing-wave axiom, msg_1047)".]

Line 29:
> | A1 | **Where and when: M3,1.** Space and time.[^a1] | registry 1.0 |

Line 30:
> | A2 | **What: the internal spaces.** Each attribute is encoded in its own internal space: electric charge, colour, flavour, spin, inertia, gravitational coupling and charge coupling.[^a2] [^a2math] | registry 1.1 to 1.7 |

Footnote [^a1], lines 37 to 41:
> [^a1]: **A1: its math, and the size of a frame.**
>     - **Math** (`OBJECT_GEOMETRY_v0.1.md`, Layer 1, line 0.1; GEO-M3-1, GEO-T-1): events x = (t, **x**) ∈ ℝ × ℝ³ = M^{3,1}.
>     - **Math: to define.** The Geometry file (GEO-0): "no file writes 0.1 to 0.10 as one object; **PROSE ONLY** ... To define: the one object, and what "3,1" carries (GEO-T-3)."
>     - **The size of a frame** (item 10; msg_1005; the frame-independence axiom, local, msg_1002, alert 2). A frame of reference is a set of places with zero work between any two of them, `∫ s in x..y, F s = 0`; where a force acts, it is one place. A frame is connected, with zero work along every path inside it (the author's yes to item 5 of the one list at the stop, msg_1107; the exact form of `MATH_PASS_v0.1.md`, line 302: "a frame is path-connected, with zero work along every path in it"). Lean (gemini, built, leanchecker exit 0): `Proofs/Frames/FrameSize.lean`, FR-1 `zero_work_zero_force`, FR-2 `zero_force_same_clock` (inside one frame the clock rate is the same at every place, so the change of frame is the same there), FR-3 `force_somewhere_no_extent`, FR-4 `point_is_frame`. FR-3 proves, along one line, that where the force is not zero at a place no open interval around that place is one frame; it leaves two separated places with zero work between them (possible where F changes sign between them). With the frame connected, FR-3's argument gives one place where a force acts ("then FR-3's argument gives one place", the same line of `MATH_PASS_v0.1.md`), and this closes that case. The connected form is not yet a Lean statement of its own. The frame-independence axiom then holds within each frame (form L). Its form in three dimensions is the Geometry file's line 0.8 (GEO-X-12).
>     - **The frame of the calculation** (item 10's last sentence, as the author's later word leads: msg_1009, "we cannot rename it."). It keeps its name. `SECONDARY_AXIOMS_v0.4.md`, Part 3, "the grid": ""The frame of the calculation" keeps its name and means the frame A whose units every reading is converted into, never a grid." What exists there is "the readings of the frame at each event (clock rate, circumference, measured place), converted into A's units". A flat grid carried over the places (`gridDist`) is, in the same file's words, "a mathematical construct with no physical counterpart" (the author, msg_1009: "I think you're trying to describe a mathematical construct which does not exist"), and "Results stated "in the grid" rest on it and are to be restated in readings: SB-4's sum (`several_bodies_F`), the held rulers CF-12, and the odds' "share per grid cell" (P-WAVE-KEPT)."

Footnote [^a2], lines 43 to 47:
> [^a2]: **One internal space per attribute.**
>     - **The assumption.** It is possible that each attribute does not have its own internal space. We assumed it does because the mathematics is much easier this way, and one internal space per attribute seems the cleanest.
>     - **What comes later.** After the work is finished, we can investigate a change of basis. The author expects that it probably does not matter, because the underlying universe would be the same; these are different ways of writing it down (msg_966).
>     - **What the mathematics says** (the session's note). Results that use only totals and sizes stay the same under a change of basis. Results that use "the collapse acts separately on each internal space" and "no finer than an internal space" (registry 2.2) depend on which basis the spaces are. For those, the choice of basis is part of the physics.
>     - **A comparison** (IMPORT, standard physics only): the quark flavours that decays act on are a mixed basis of the flavours with definite rest energy.

Footnote [^a2math], lines 49 to 54:
> [^a2math]: **A2: its math** (`OBJECT_GEOMETRY_v0.1.md`, Layer 1; item 5).
>     - **The compact line**, approved by the author (msg_1067: "Yes, that's good."): **Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E**. The file: "**What "+" says, and all it says:** the Geometry has both terms, each as its own space. It claims no product of spaces, no shared metric and no coupling."
>     - 0.2: attributes a ∈ {Q, S, C, F, I, G, E}, one internal space each.
>     - 0.3: fibres K_{a,x} = π_a⁻¹(x); Dπ_a(v) = 0 for every internal tangent v.
>     - 0.4: a space at x is (K_{a,x}, g_a, dμ_a, V_a, 𝓑_a); φ_{a,x} : K_{a,x} → V_a; s_a = (φ_a, ∂_{τ_a}φ_a); reading R_a(s_a).
>     - Each attribute's definition by its characteristics, and each space's selector, are level 3 (see "Where the rest is defined", below).

**The registry the two rows cite.** `RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md`, version 0.11 (line 3: "Created on the author's word (msg_892). Only the author adds, moves or removes an entry."). [ASSISTANT-WRITTEN; entry 1.0 on the author's "yes", msg_893.] Lines 30 to 43:
> ## 1. The fundamental attributes
>
> The author: "We can't explain why the universe has "charge". The universe would exist without it."
>
> | No. | Entry | Where it lives |
> |---|---|---|
> | 1.0 | Space and time (M3,1) | the four dimensions of space and time (msg_893: "yes") |
> | 1.1 | Electric charge | its internal space (site: Internal-Spaces/Electric-Charge) |
> | 1.2 | Colour | its internal space (Internal-Spaces/Color) |
> | 1.3 | Flavour | its internal space (Internal-Spaces/Flavor) |
> | 1.4 | Spin | its internal space (Internal-Spaces/Spin-from-Internal-Geometry) |
> | 1.5 | Inertia | its internal space (Internal-Spaces/Inertia) |
> | 1.6 | Gravitational coupling | its internal space (Internal-Spaces/Gravitational-Coupling) |
> | 1.7 | Charge coupling | its internal space (Internal-Spaces/Charge-Coupling) |

Line 72 (Changes): "v0.2 (30 November 2026): entry 1.0, space and time (M3,1), added on the author's "Q1. yes." (msg_893)."

---

## 2. The author's own words

### 2a. In the message archive (76 entries, in order of date)

**E1.** msg_20, 12 Nov 2026, `msg_20_speed_of_light_fixes_rigidity.txt`. [HIS MESSAGE]
> I think the speed of light could be used to fix the rigidity of m3,1. Does that make sense to you?

**E2.** msg_23, 12 Nov 2026, `msg_23_root_q1_internal_spaces.txt`. [HIS MESSAGE] (quoting the session: "Question 1: is it one attribute for each internal space? I found no words of yours that say which attribute lives in which space. Document 01 says it, and an assistant wrote Document 01.")
> It's likely that most attributes have their own internal space. But, it's possible that some attributes are combined to form one internal space, or are a result of tilting between other internal spaces.
>
> That seems to be the cleanest way to do it.

**E3.** msg_24, no date in the file, `msg_24_root_a3_an_attribute_may_split.txt`. [HIS MESSAGE] The file has no header and does not mark which paragraph is quoted; it holds these two paragraphs (in msg_25 and msg_26 the same draft's items A4 and A5 are marked as pasted session text):
> A3. Attributes, and nothing behind them. A particle is described by its attributes. There is no single stuff behind the attributes; the internal dimensions describe "what is".
> We're as confident as we can be about this, but there's a chance that a later observation will show us that one attributes is not fundamental, and can be broken into different attributes.

**E4.** msg_25, no date in the file, `msg_25_root_a4_no_longer_the_case.txt`. [HIS MESSAGE] after a block marked `<pasted_content>` (the session's item A4, "Some internal spaces are occupied by only some particles. The full Geometry includes those spaces, and calculations must use all of it."):
> My strong gut feeling is that this is no longer the case. We wrote this before we realized that there are around 37 attributes.

Inside the pasted block, the session quotes his earlier words: "Your words (RL-723, 9 Nov): "There are some internal spaces that only some particles inhabit."", "Your words (K-165, 16 Oct): "We've also made problems by not using the full internal geometry (including spaces that not all particles occupy) in our calculations."", and "You said (RL-728, 9 Nov): "leave the full number of optional dimensions unknown for now.""

**E5.** msg_26, no date in the file, `msg_26_root_a5_when_is_time.txt`. [HIS MESSAGE] after the pasted item A5 (which quotes his RL-580, 7 Nov: "The geometry doesn't say that time and space are different - we shouldn't create separate rules for them or treat them differently."):
> When is time, it's the 1 in m3,1
>
> Also, time might be a little different then space, but only when the math says it's different.

**E6.** msg_29, no date in the file, `msg_29_root_q5_a4_plain_wrong.txt`. [HIS MESSAGE] (quoting the session: "Question 5 (A4): is "a particle has an attribute only where there is a stable standing wave" the idea that replaces "some internal spaces are occupied by only some particles"?")
> No. This was plain wrong. We shouldn't try to replace it with something else. "some internal spaces are occupied by only some particles."

**E7.** msg_31, no date in the file, `msg_31_root_q7_item_by_item.txt`, line 13. [HIS MESSAGE] (quoting the session: "C5. One thing. Everything is one object. When the work starts to describe many separate actions or carriers, it should be looking for one thing.")
> I think this not quite correct. Everything is probably connected via overlap in m3,1, but the internal spaces are separate. So, we can think of things as "one but also separate". That said, this prose is not load bearing. I'm just describing what the geometry is telling us.

**E8.** msg_32, no date in the file, `msg_32_c5_d3_e2_this_is_good.txt`. [HIS MESSAGE] Line 1: "this is good." Line 2, in the session's voice, is the restatement he answered: "C5: "Everything is probably connected through overlap in M3,1, and the internal spaces are separate. So things can be thought of as one, and also as separate." The rule I had drawn from "one object" is gone."

**E9.** msg_44, 13 Nov 2026, `msg_44_2026-11-13_forces_attributes_and_particle_reconstruction.txt`. [HIS MESSAGE]
> 3. Mass. How this was thought to be fundamental, but it's not. Explain how we thought mass was "what is", but the internal dimansions have a better description of what is. Mass can be seen as attributes. Momenum is one of the attrubtes, you can descript the rest I hope. If not, ask me.
> 4. Show how 2 and 3 give us the 37 attributes.  I think it's 37, but I'm not sure. Make sure we explain how some attributes have their own internal space, and others do not.

**E10.** msg_88, 14 Nov 2026, `msg_88_2026-11-14_explanations_not_correct_overlap_in_the_internal_spaces_gravity_is_overlap_in_m31.txt`. [HIS MESSAGE]
> The explainations in your bullets aren't really correct. their waves overlap in the internal spaces Gravity is overlap in m3,1.

**E11.** msg_104, 15 Nov 2026, `msg_104_2026-11-15_the_charge_is_not_necessarily_a_standing_wave_pattern_maybe_a_tilt.txt`. [HIS MESSAGE] (the file name, the archive's, places it on charge)
> I mean it's not necessarily a standing wave pattern. Maybe it's a tilt?

**E12.** msg_106, 16 Nov 2026, `msg_106_2026-11-16_the_old_26d_attributes_that_needed_dimensions_only_some_particles_occupied.txt`. [HIS MESSAGE]
> Let's lookat this a different way. Let's go back to the previous internal attributes we used for the 26D geometry. Let's look at the attributes that necessitated the dimensions that only some particles occupied. Can you list the attributes (I think color is one). We'll figure out how to solve this issue specifically so that we don't need an arbitrary number of internal dimensions (one set for each group, or something similar).

**E13.** msg_107, 16 Nov 2026, `msg_107_2026-11-16_focus_on_colour_all_particles_and_their_colour_attributes_sketch_ideas_ask_codex.txt`. [HIS MESSAGE] (the file also holds an unmarked paragraph in the session's voice, "Colour is one, as you thought. ...")
> Let's look at all particles and their color attributes. We need to think about how we can create internal space(s) to hold all the color attirbutes. Can you sketch out your ideas and you can ask Codex what it thinks.

**E14.** msg_114, 16 Nov 2026, `msg_114_2026-11-16_charge_cancels_without_projection_onto_m31_separation_projects_potential_energy_has_a_mass_equivalent.txt`. [HIS MESSAGE]
> Here's how it could work for charge... When combined, destructive interference occurse to cancel out the stading waves in an interal space WITHOUT a projections onto the space that gives gravity and (m3,1).
>
> When you separate it, the particles start having a  projection into an internal space that is effected by gravity (m3,1). This is a way that potential energy could have a mass equivalent of it's energy. Does this make logical sense?

**E15.** msg_116, 16 Nov 2026, `msg_116_2026-11-16_charge_two_ideas_potential_energy_mass_equivalent_vs_distance_and_heavier_with_speed_all_time_overlap.txt`. [HIS MESSAGE]
> So, we need to csontruct a geometry where when charged particles get closer, more over their charge standing wave shows up in the overlap that calculates gravity (it might not be 100% m3,1.

**E16.** msg_141, 17 Nov 2026, `msg_141_2026-11-17_happy_with_einstein_for_now_second_part_from_m31_relativity_doc_without_26d.txt`. [HIS MESSAGE]
> I'm pretty sure the 2nd part comes from our geometry. The m3,1 part for the geometry curves space. I'm happy with Einstien for now, but let's try using geometry as long as we don't have to ask the reader to accept our 26D geometry. I'd like to be able to give people the relativity doc without the 26D geometry doc.

**E17.** msg_142, 17 Nov 2026, `msg_142_2026-11-17_sure_lets_do_it_as_long_as_m31_is_accepted_physics.txt`. [HIS MESSAGE] (quoting the session: "Next is the task you set: derive the law from the M3,1 part only, so the relativity document can go out without the 26D one")
> Sure. Let's do it as long as m3,1 is accepted physics.

**E18.** msg_165, 18 Nov 2026, `msg_165_2026-11-18_the_pasted_discussion_with_another_ai_why_it_will_not_acknowledge_the_object_leaving.txt`, line 71. [HIS PASTE: a pasted conversation between him and another AI; the archive's header reads this passage as his.]
> I've noticed that AI won't review the relativity, but it will do it once I mention internal dimensions and a when, where, what geometry. The "what" is described by internal dimensions which are essentially standing waves. We have one internal space per attributes. A sample attribute is spin.

**E19.** msg_484, 23 Nov 2026, `msg_484_2026-11-23_wave_function_in_m31_causes_the_curvature_worked_example.txt`. [HIS MESSAGE]
> Can you read the geametry from the physics section we're working on? You'll notice how the wave function is in m3,1. This is common knowledge. You can note that it's hypothesized that the "what" is in the standing waves. For the purpose of this paper, the internal dimensions don't matter. We just need to hypothesize that this model is correct.

**E20.** msg_490, 23 Nov 2026, `msg_490_2026-11-23_reconcile_with_conservation_derivation_curvature_of_the_wave_function.txt`. [HIS MESSAGE]
> Also, the curvature really is just the literal cuvature of the wave function in m3,1.
> ...
> We can show that we can calculate the curvature of space, and do GR calculations, by just integrating the curvature of m3,1 between to points.

**E21.** msg_660, 26 Nov 2026, `msg_660_2026-11-26_prompt_sequence_for_quark_reconstruction_internal_space_per_attribute_decouple.txt`. [HIS MESSAGE]
> 1. A list of attributes that we need an internal space for. I think it's going to be electric charge, color charge, flavor, spin, inertia, gravitational coupling, charge coupling. Let me know if you see something missing.
> 2. Construction of a simple quark using standing waves and internal spaces.
> 3. Show how the tilt between the two spaces provides gravitational and charge coupling.
> ...
> 7. radioactive particle decay - show how internal space collapse can create different internal spaces collapsing at different locations in m3,1.
>
> I think that the strong nuclear force in (4) will be overlap between standing waves that form a proton/neutron/electron/particle (all internal spaces subatomic particles form one complex standing wave). The weak nuclear force will be the same thing, but it's the overlap in the internal spaces between particles. (basically all particles form on complex standing wave)

Same file, block "[pasted by Chris: his feedback to Codex]" [HIS PASTE: his own feedback text]:
> I disagree with your premise of combining internal spaces. We tried that and it didn't work. This is an idea inherited from existing attempts from well know physics. We're falling victim to the idea of copying attempts that didn't work. The strategy is actually the reverse. We want do decouple the challenges as much as possible and solve each decoupled problem.
>
> Can you also update it so that we construct the internal space for each attribute in (1) above.

Same file, line 22 [HIS PASTE: the archive's note reads this passage as "text from an AI that Chris pasted"]:
> Treating gravitational coupling and charge coupling as the equivalent of a dot product between internal spaces (or between an internal state vector and a field/coupling vector) captures a real structural pattern in physics, while also highlighting an important asymmetry between gravity and gauge charges.

**E22.** msg_662, 26 Nov 2026, `msg_662_2026-11-26_internal_spaces_section_on_github_intro_three_audiences_technical_editor_no_versions.txt`. [HIS PASTE: "[pasted by Chris]", an introduction for the spin page; its composer is not named]
> this construction starts with a concrete three-dimensional internal configuration space ($SU(2) \simeq S^3$) and a phase-winding rule ($k=1$) that naturally yields a two-mode lowest wave sector with a sign flip under a $2\pi$ rotation.

**E23.** msg_664, 26 Nov 2026, `msg_664_2026-11-26_bridge_section_geometry_granularity_collapse_spin_charge_copies_eight_opening_sections_geometry_proposal.txt`. [HIS MESSAGE]
> Can you propose sections for geometry? I think it should be
> 1. where, when, what geometry
> 2. Explaining what an internal space is
> 3. Explaining how we're using maximum deboupling and having one internal space per attribute.

**E24.** msg_683, 27 Nov 2026, `msg_683_2026-11-27_resolve_three_possibilities_constraints_consequences_new_spaces_before_more_particles.txt`. [HIS MESSAGE] (on the exclusion principle and handedness, in the session's paragraphs pasted after his text)
> There are three possibilities.
> 1. These are constraints we can impose on our existing internal spaces
> 2. These are natural consequences of the internal spaces we already have, or
> 3. We need new internal spaces
>
> It could also be a combination of the three.

**E25.** msg_686, 27 Nov 2026, `msg_686_2026-11-27_section_document_each_attribute_needs_a_space_or_not_standalone_proofs_own_folder.txt`. [HIS MESSAGE]
> It feels to me that we need a section document that addresses each attribute in your list directly. It either proves it needs an internal space, or explains why not.

**E26.** msg_693, 27 Nov 2026, `msg_693_2026-11-27_lifetimes_solved_by_collapse_and_granularity_in_each_space.txt`. [HIS MESSAGE]
> lifestimes is solved by collapse and granularity operating in each internal space separately. We don't need an internal spae for it

**E27.** msg_699, 27 Nov 2026, `msg_699_2026-11-27_a_photon_is_pure_energy_break_mass_into_its_attributes.txt`. [HIS MESSAGE]
> a photon is pure energy. So, it is probably a particle with no standing waves in any space that has one of the attributes that "mass" has. We might need to break down "mass" into it's attributes and see if they need internal spaces. It might just be the coupling.

**E28.** msg_713, 28 Nov 2026, `msg_713_2026-11-28_prompt_sequences_four_parts_attributes_spaces_updates_particles_early_universe.txt`. [HIS PASTE: the archive: "His own words: "While we wait," followed by a pasted text (his request)"]
> Part I - attributes and internal space.
> Attributes - define the list and publish the docs to Codex.
> Finish internal spaces (one internal space per attribute)
> Finish internal spaces for (gravitational coupling, electrostic coupling).
> Finish any other internal spaces that exist
> Determine if the internal spaces are orthoganal.

**E29.** msg_843, 29 Nov 2026, `msg_843_2026-11-29_summary_wording_tiny_orthogonal_and_diagrams.txt`. [HIS MESSAGE] (quoting the summary's line "Electric charge lives in a tiny extra dimension of its own: a short straight segment, fixed at both ends", then "-->" and his wording)
> Electric charge lives in a tiny extra dimension of its own. It's a single dimension of fixed length. It's orthoganal to space and time, and all other internal dimensions.
> All standing waves are one dimensional, and a fixed length.
>
> What we really need is a picture of the space, this might just be a straigth line. ... It might be cool to show it as a line coming off 2-D space.

(On 2 December he answered that "orthogonal" leaves this intro: E51, E52.)

**E30.** msg_851, 29 Nov 2026, `msg_851_2026-11-29_yes_restatement_codex_to_35_summary_and_animation_per_quark.txt`. [HIS MESSAGE]
> It would be create to see a picture and animation of the quark and the standing eaves in each internal space. They can be overlapped and use a different color for each internal space so we can see all of them. Ideally, we could also see m3,1 as well with different colors for the m3 and m1.  M3,1 won't have any movement, but we could also animate the whole quark moving in m31 so we can see that as well.

**E31.** msg_865, 30 Nov 2026, `msg_865_2026-11-30_domain_whole_standing_wave_all_internal_dimensions.txt`. [HIS MESSAGE] (quoting the session: "The domain: is the test applied to the whole wave, or to each mode separately?")
> The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future. There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea.

**E32.** msg_871, 30 Nov 2026, `msg_871_2026-11-30_yes_fetch_pi_p_data_collapse_every_space_all_times.txt`. [HIS MESSAGE]
> 2. The collapse happens on either (a) every space, or (b) every dimension. So, if we have 26 dimensions, there would be 26 different collapses.

**E33.** msg_878, 30 Nov 2026, `msg_878_2026-11-30_electric_wave_not_independent_GR_only_M31_what_fixes_C.txt`. [HIS MESSAGE]
> Two notes... I don't think an electric wave can travel independently. Also, if it's travelling in an internal dimension/space, it's possibly and probably fine. We can also look at what would fix the wave speed at C and not 2C. I don't think GR specifically requires C for internal dimensions, just m3,1.

**E34.** msg_885, 30 Nov 2026, `msg_885_2026-11-30_granularity_and_collapse_on_every_dimension_ownership_stop.txt`. [HIS MESSAGE]
> Remember that granularity supplies values for every dimension, and collapse operates on every dimension, not just m3,1.

**E35.** msg_886, 30 Nov 2026, `msg_886_2026-11-30_every_part_same_clock_same_location_m31.txt`. [HIS MESSAGE]
> Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1

**E36.** msg_887, 30 Nov 2026, `msg_887_2026-11-30_gr_curvature_m31_only_internal_largely_unaffected.txt`. [HIS MESSAGE]
> GR just effects curvature on m3,1. I don't think the internal spaces are effected the same way. Most of GR talks about overlaps in m3,1. I think the internal dimensions are largely uneffected by GR.

**E37.** msg_888, 30 Nov 2026, `msg_888_2026-11-30_curvature_function_of_m31_not_internal.txt`. [HIS MESSAGE] (quoting the session: "two points above the same M3,1 point can tick at different rates ... It may also need the M3,1 clock to be the same across the internal spaces.")
> I don't thibk so, because curvature is a function of m3,1 not m3,m1,<internal spaces>

**E38.** msg_893, 30 Nov 2026, `msg_893_2026-11-30_m31_in_registry_yes_explain_q2.txt`. [HIS MESSAGE] (the archive: "Answering my two questions on the registry (Q1: do space and time (M3,1) belong in item 1? ...")
> Q1. yes.

**E39.** msg_968, 1 Dec 2026, `msg_968_2026-12-01_decays_collapse_per_space_separates_the_particle.txt`. [HIS MESSAGE] (quoting the session: "Where do decays fit?")
> This is just a natural result of the collapse acting on each dimension independently (but because there are no valid solutions where it acts on independent internal dimensions, it looks like it acts on internal spaces) based on what granularity allows. Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart so that the particle is separated.

**E40.** msg_988, 1 Dec 2026, `msg_988_2026-12-01_N1_never_light_cones_use_the_causal_boundary.txt`. [HIS MESSAGE] (the archive: "answering the session's question "N1. Does A1's M3,1 include its light-cone metric at each place?"")
> Our theory never discusses a light cone. We can never discuss light cones in our physics. We can update with the axioms about the causal boundary. If light cones are used, we can explain why these are not relevant, and replace the phrasing so it discusses the requirement in terms of the causal boundary.

**E41.** msg_1007, 1 Dec 2026, `msg_1007_2026-12-01_core_frames_4D_internal_flux_field_red_flag_words.txt`. [HIS MESSAGE] (answering "2 the frame definition in three dimensions; 3 "over any surface"")
> 2. It should be in all 4 dimensions + internal dimensions if applicable. Check the math though.
> 3. Any surfaces in the geometry above.

**E42.** msg_1053, 2 Dec 2026, `msg_1053_2026-12-02_geometry_compact_notation_first_then_expand_each_space.txt`. [HIS MESSAGE]
> When we build geometry, I'd like it to have a compacy notation initially, and then we can expand each space (expand m3, expand 1, expand the internal space for charge, expand the internal space for spin, etc).

**E43.** msg_1054, 2 Dec 2026, `msg_1054_2026-12-02_constants_per_space_fixed_or_not_and_what_data_would_fix_them_three_layers_of_abstraction.txt`. [HIS MESSAGE]
> Each section should also have a list of all constants in the space, and what is required for it to be unique. We'll show what constants are fixed, and which aren't. For the ones that aren't fixed, we'll show what data would be needed to fix them.
>
> I think we need three layers, of abstraction for geometry.
> 1.The overview in compact notation
> 2. Each space
> 3. Constants (this could be an appendix - one appendix per space showing what is needed for it to be fully numerically defined and unique.

**E44.** msg_1064, 2 Dec 2026, `msg_1064_2026-12-02_compact_line_should_read_like_an_equation_no_semicolon_or_comma.txt`. [HIS MESSAGE] (quoting the session: "The Geometry's compact line: yes or fix to Geometry = ( M^{3,1} ; K_Q, K_S, K_C, K_F, K_I, K_G, K_E ).")
> I' dlike it to read more like equation. I don't the to use ";" or "," characters.

**E45.** msg_1067, 2 Dec 2026, `msg_1067_2026-12-02_compact_line_yes_show_each_term_expanded.txt`. [HIS MESSAGE] (quoting the session: "Still waiting on you: yes or fix to the compact line, Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E.")
> Yes, that's good. Can you show what each term will look like when it's expanded?

The archive's note under it (the session's, not his): "the line he approved is "Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E", with "+" defined once as the session had put it to him (the Geometry has both terms, each as its own space; no product of spaces, no shared metric and no coupling; how two terms sit together is written in the expansion "How the spaces sit together")."

**E46.** msg_1068, 2 Dec 2026, `msg_1068_2026-12-02_expanded_terms_good_mention_the_number_of_dimensions_for_each_term.txt`. [HIS MESSAGE]
> The expended terms are really good. Can we explicitly mention the number of dimensions for each term even though it's redundant?

**E47.** msg_1069, msg_1070, msg_1071, 2 Dec 2026, `msg_1069_to_1071_2026-12-02_a_section_on_what_the_terms_mean_the_dimensions_table_and_its_count.txt`. [HIS MESSAGE]
> [msg_1069]
> I'd also like to have a section after the expanded notation where we describe what all the terms mean. For isntance, what is SU(2), S³, Φ(z), etc. Explain every term that a really smart PHD in biology would not understand.
>
> [msg_1070; the first line is the table's header row as he copied it from the session's reply]
> Term	Its space	Dimensions of the space	Values at each point
> That's a really good table. Let's put the dimension info there, and include your exact columns.
>
> [msg_1071; the first and last lines are the table's last row as he copied it and as he suggests it]
> Count		13 (4 outside, 9 inside)	9 real
> isn't it
> Count		13 (4 outside, 9 inside)	9 real and 1 complex

(The bracketed lines are the archive's.) The archive's note (the session's): "the row is "7 real and 1 complex", which is the same as 9 real when the one complex value (the spin wave's) is counted as two real numbers."

**E48.** msg_1072, 2 Dec 2026, `msg_1072_2026-12-02_concern_we_lost_13_dimensions_audit_the_internal_spaces_and_reconcile_with_october.txt`. [HIS MESSAGE] (quoting the session: "Your earlier "26 (or more) dimensions". ... The 26-dimension Geometry is on hold, so this table counts only what the compact line names.")
> I'm a little concern that we lost 13 dimensions. Can we audit the internal spaces docs and make sure the info in those spaces is correct? We should understand why we chose the spaces we did on Oct 26 and reconcile this with the geometry we're using now. I'd consider this high priority.

**E49.** msg_1085, 2 Dec 2026, `msg_1085_2026-12-02_how_to_merge_four_options_26D_and_13D_enough_context_to_update_the_geometry_object.txt`. [HIS MESSAGE]
> OK, let's discuss context and how to merge.
> We imported the 26D geometry in this project, and began working. We ended up with the 13D geometry. So, one of two things happenned
> (a) we found a more elegent solution, or
> (b)  we forgot/deleted/drifted and our solution is worse
> (c) We need to merge: We developed some interesting ideas such as the internal dimensions for charge and gravitational coupling, and we need to add those internal spaces to the original 26D geometry, or
> (c) We need to merge: We developed some interesting ideas such as the internal dimensions for charge and gravitational coupling, and we need to merge these ideas into the 26D geometry but ew don't need to add any internal spaces, these might be handled with tilt between the internal spaces (they're not orthoganal).
> My gut feeling here is that it's a mixture or all all 4 options above.

**E50.** msg_1086, 2 Dec 2026, `msg_1086_2026-12-02_26D_is_an_earlier_version_hints_only_make_the_three_objects_consistent_with_the_axioms.txt`. [HIS MESSAGE]
> Here is what my gut says.
> 1. I previously wanted one internal space per attribute. It seems like the AI didn't do what I asked. 2. My gut feeling is that the new version is better and doesn't forget anything.
> 3. We need to "know how to make the decision". We don't need to make the decision.
>
> So, here's what we'll do.
> 1. We'll treat the 26D version as an earlier version which might provide hints.
> 2. We'll make sure that the collapse granularity and geometry from yesterday are all internally consistent and match our axioms document.
> 3. We'll treat the 26D as a previous version that might be a source of forgotten info or hints on what we can do.

**E51.** msg_1105, 2 Dec 2026, `msg_1105_to_1106_2026-12-02_article_intro_yes_orthogonal_function_cards_in_section_4_any_more_questions.txt`. [HIS MESSAGE] Answer 2, "This one is correct..", with the session's sentence he quoted under it: "The Geometry file says an angle between two spaces is not yet defined, and on 2 December you wrote that the internal spaces might not be orthogonal." The archive's note (the session's) gives the question: "(2) "Does "orthogonal" stay? The intro says the space is "orthogonal to space and time, and all other internal dimensions"."

**E52.** msg_1107, 2 Dec 2026, `msg_1107_to_1108_2026-12-02_adopt_all_16_items_and_do_all_these_as_well.txt`. [HIS MESSAGE]
> I'm happy to adopt all 16 items above.

The archive's note (the session's) lists item 13 of those 16 as ""orthogonal" out of the article's intro".

**E53.** msg_1223, 3 Dec 2026, `msg_1223_2026-12-03_curvature_is_the_mathematical_definition_of_curvature_on_m31_find_the_discussion.txt`. [HIS MESSAGE]
> you can find the curvature from our previous conversations. It's just the mathematical definition of curvature on m3,1. Ask if you have questions. You'll be able to find this discussion somewhere.

**E54.** msg_1326, 4 Dec 2026, `msg_1326_2026-12-04_theory_repo_index_outline.txt`, lines 38 to 49. [HIS MESSAGE]
> PART III: INTERNAL SPACES - HOW THE "WHAT" IN A WHERE WHAT GEOMETRY CAN
> The internal spaces
> ...
> A list of the internal spaces used to describe the fundamental attributes of quarks
> 11. The internal space used for charge
> 12. The internal space used for spin
> ...
> the rest of the internal spaces. I think there are 9.

**E55.** msg_1381, 5 Dec 2026, `msg_1381_2026-12-05_overlap_nonzero_wave_spreads_past_future_uncertainty_universe.txt`. [HIS MESSAGE]
> The first thing to note is that every particle has an overlap with every other particle within the causal boundary (this includes in the past and future). That's what makes them all connected - they literally are connected in m3,1.

**E56.** msg_1445, 6 Dec 2026, `msg_1444_1445_2026-12-06_blockers_one_by_one_overlap_gravity_charge_coupling_tilt.txt`. [HIS MESSAGE]
> For gravity, the overlap of two particles on is m3,1. It's a little more complex because we have one internal space that discusses gravity. So, it _might_ be in that internal space.
>
> For the electrostatic force, it's the same thing (m3,1), but it might be on the internal space for charge. The internal spaces are something like gravitational coupling and charge coupling.
>
> I think we started with the overlap of just m3,1 (and just for gravity) but extended it to the electrostatic force, and at that point, we realized we needed the internal spaces which show the strength of the coupling. It's also possible that it's a combination of both.
>
> Finally, the electrostatic coupling has a potential energy, and our conservation laws say the potential energy has curvature. There's a strong possibility that this is done by making the internal spaces not orthoganal, and the higher dimensional dot product is what links the electrostatic force to curvature.

**E57.** msg_1446, 6 Dec 2026, `msg_1446_2026-12-06_which_geometry_possibilities_exist_unless_proven_not_d1_yes_orthogonal_pages.txt`. [HIS MESSAGE] The archive's header gives the session's three decisions: "1. may the Geometry hold a pairing between spaces (widen the approved "+", which "claims no product of spaces, no shared metric and no coupling"); 2. is the potential energy's rest-energy question (d1) back in scope, for the part the overlap needs; 3. change the seven published internal-space Summary pages that say "orthogonal to space and time" at the next release."
> A deeper question is that we need to establish the correct geometry. Which one are you using? We have a 26D one, and a newer one.
> 1. Yes, and we don't get to answer questions like this. We assume possibilities exist unless we can prove they can't.
> 2. yes
> 3. Agreed. We haven't determined the answer.

**E58.** msg_1483, 6 Dec 2026, `msg_1483_2026-12-06_entry_2_7_literal_minimum_distance_in_x_y_z_and_t.txt`. [HIS MESSAGE] (quoting the session's question on registry entry 2.7)
> I mean this quite literally. Granularity enforces a minium distance in m3. M1 is no difference.
>
> Basically, everything exists. We observe things at a specific point on m3,1. But even though we're at a specific point on m3, that doesn't mean all parts of m3 don't exist right now. Also, we know that the wave function is defined on m3. What we forget, is that time is no different. The wave function can't interfere with itself at different locations on m3. It also can't interfere with itself on other locations on m1. But, we really need to take the distance as the square of all 4 dimensions.
>
> Basically, if the object is moving fast, then the minimum time distance probably changes. The point is that it's a minimum distance in x,x,y and t, not x,y,z.

**E59.** msg_1503, 7 Dec 2026, `msg_1503_2026-12-07_what_is_matter_document_no_mass_or_matter_when_load_bearing.txt`. [HIS MESSAGE]
> We might need to create a document Titled "What is matter?" This is a concept we've discussed when I said "Mass doesn't Exist". I explained how it's a set of attributes, which were just lumped togeher. "What" is not better defined - it's the "what" internal space. This explains the crux of what we mean by matter.
>
> Other things such as momentum and mass are attributes of "what" and these are described by the internal spaces.

**E60.** msg_1506, 7 Dec 2026, `msg_1506_2026-12-07_rest_energy_already_encoded_curvature_per_internal_space_linear_coupling.txt`, lines 7, 11, 15. [HIS MESSAGE]
> There is one important peice I think we're missing. Mass is the amount of curvature of m3,1. I think this is fundamental. We need to see how charge, spin etc curve m3,1.
> ...
> So, if we know the energy in the internal space of charge, we can figure out how much curvature it needs to provide in m3,1. We can do this for each internal space.
> ...
> There's a lot of math to do with this one. I feel like it's a linear transformation of coupling from the internal spaces to m3,1 and we haven't really done this yet.

**E61.** msg_1512, 7 Dec 2026, `msg_1512_2026-12-07_abc_reading_of_msg865_confirmed.txt`. [HIS MESSAGE] The archive's header gives the session's reading he answered: "(a) the main case: each internal space's part of a particle is a standing wave on its own; (b) a rare exception he allowed: one space's part may be out of step if other spaces carry the difference inside the one larger wave; (c) for many spaces, a wave on that space alone is not a valid particle."
> Yeah, a b and c seem right to me. B seems to arrive from complex math, and I trust your calculations because I think it was a consequence of my logic.

**E62.** msg_1520, 7 Dec 2026, `msg_1520_2026-12-07_no_history_word_use_m1_time_in_parentheses.txt`. [HIS MESSAGE]
> History seems like "a distance in m3,1" that is only along m1" but carries an implicit assumption that there's more difference in m3 and m1 then there is. I think it's best if we talk about m1 when we refer to time. We can put "time" in parenthesis so the reader remembers what m1 is, but I'd like to use the more technical definition of time because it prevents us from unintentionally thinking about time in a slightly incorrect way.

**E63.** msg_1868, 10 Dec 2026, `msg_1868_2026-12-10_codex_biased_transport_picture_stop_agents_review_top_level_proof.txt`. [HIS MESSAGE, with HIS PASTE: an exchange between him and another assistant]
> Here's one thing I noticed. Codex biased the solution towards traditional quantum mechanics and asked us to prove something that doesn't exist in our geometry.

Inside the pasted snippet, the other assistant: "Your picture is a natural starting point for a gauge connection: an internal “what” space attached to each spacetime point." and "in the Yang–Mills construction, we travel around a loop in spacetime, while transporting an internal state between the “what” spaces attached along that loop." His line inside the snippet (the archive marks it as his):
> I think one problem is that this, fundamentally isn't how it works in our geometry.

**E64.** msg_1870, 10 Dec 2026, `msg_1870_2026-12-10_adding_to_m31_orthogonal_colour_irrelevant_energy_in_internal_space.txt`. [HIS MESSAGE]
> OK, here's the main issue. If we're adding it to space (m3,1) this is orthoganal to any internal space. So asking about color seems irrelevant. What energy isn't on m3,1, its in the internal space.

**E65.** msg_1871, 10 Dec 2026, `msg_1871_2026-12-10_energy_on_m31_and_colour_space_separate.txt`. [HIS MESSAGE]
> I'm not sure if you understand my point, but energy on m3,1 doesn't exist in the color internal space and visa versa. They're separate.

**E66.** msg_1872, 10 Dec 2026, `msg_1872_2026-12-10_use_separate_internal_spaces_fixed_at_a_point_99pct_orthogonal_to_m31.txt`. [HIS MESSAGE] (the archive: "Answer to my question whether 'orthogonal' (msg_1870) replaces his 6 December word ('Agreed. We haven't determined the answer.')")
> Let's use separate. That said, the internal spaces are fixed on a point on m3,1. So, I'm 99% sure each internal space is orthogal to m3,1 even if they're not orthogonal to each other.

**E67.** msg_1886, 11 Dec 2026, `msg_1886_2026-12-11_photon_standing_wave_on_m31_and_how_internal_spaces_show_up_on_m31.txt`. [HIS MESSAGE]
> 1. If a photon is a standing wave on m,3,1, that might explain why it travels at the speed of light.
> 2. Did we figure out how internal spaces have mass? I know mass isn't a thing, but I'm wondering how the properties in the internal spaces show up on m3,1.It needs to be exactly proportional to their energy.

**E68.** msg_1912, 11 Dec 2026, `msg_1912_2026-12-11_yes_improvements_first_and_the_photon_what_projection_discussion.txt`. [HIS MESSAGE]
> We discussed how the energy in the "what" has a projection onto m3,1. So the intrernal dimensions might not be orthogonal to m3,1 even though they're orthogonal with each other.

**E69.** msg_1913, 11 Dec 2026, `msg_1913_2026-12-11_realization_nine_articles_for_the_dark_matter_section_all_paths_photon_dark_matter.txt` (the full version). [HIS MESSAGE]
> Article #1
> We need to remember that particles take all possible paths.
>
> Imagine the spin internal space has 1D
> Imagine the charge internal space has 2D
> Imagine the momentum internal space has 1.5D
>
> If this is the case,valid spin wavelents would be 1,2,3,4,5. The spin could inhabit the spin and momenum space
> Both charge and momentum could only inhabit their space. The wavelengths couldn't interact with other internal spaces, but they would interact with their own space.
>
> Article 3.
> One internal space requires three seconant frequencies to be stable. This might be quarks, but I'm not sure. In either case, I think you get the idea.
>
> Article 4. Now, remember that all particles take all possible paths, and that could include m3,1. So, the spin particle could take a direction of .5, 1, 1.5,2,2.5,3 etc in m31. This is because it goes out and back
>
> But there is a low probability that it will do that. But, you can use this logic to build the wave function for the m3,1 component of the internal space. This also maps the internal spaces to m3,1 and also to gravity.
> ...
> Article 7. Dark matter are all frequencies that cannot enter any internal space. The cannot interact with any internal space (we can't see them as particles) but they inhabit m3,1 which means that they inreract with particles via gravity.
>
> Article 8. I thinl the larger the internal space, the greater the change that it says in the internal space and doesn't show up in m31. This would make it heavier.

**E70.** msg_1935, 12 Dec 2026, `msg_1935_2026-12-12_section_2_internal_spaces_documents_and_section_3_geometry_of_i.txt`. [HIS MESSAGE]
> Section #2 Will be "Section #2: Internal Spaces"
> ...
> 1	The Geometry Inside a Particle
> 2	The First Internal Space — Charge and Light "HOME\Downloads\Charge-and-Light.html"
> 3	The Second Internal Space — Spin and the Weak Interaction "HOME\Downloads\Spin-and-the-Weak-Interaction.html"
> 4	The Third Internal Space — Colour and the Strong Interaction

**E71.** msg_2087, 17 Dec 2026, `msg_2087_2026-12-17_lean_proof_chain_appendices_a_b_c_logical_chain_lc1_lc2_zip.txt`. [HIS PASTE: "[pasted]", "Here is some info we can add to this page"; its composer is not named]
> Geometric Constraint (Step 2): Compact internal spaces and loop lengths restrict which cycles and wavelengths can close cleanly.
> ...
> Result (Step 5): Only standing waves in the internal "what" space avoid self-cancellation and survive as what we observe.

**E72.** msg_2088, 17 Dec 2026, `msg_2088_2026-12-17_same_for_where_when_what_d02_lean_chain_zip_two_agents.txt`. [HIS PASTE: "Here's my proposed lean chain, but let's use the .zip file as the authority"]
> LC-2.2 (Event-Attached Compact Fibres): Instead of adding walkable spatial dimensions, attach compact internal spaces ("what" fibres) to spacetime events so internal configurations and their rates of change live alongside "where and when."
> ...
> LC-2.4 (Orthogonal Decoupling & Necessity Filter): Separating distinct internal attributes (such as charge, spin, and colour) into independent/orthogonal spaces—while keeping whole-system effects (like inertia or gravity) out unless an extra space is strictly needed to distinguish states—preserves clean channels and makes couplings explicit.

and, in the same paste's table, for LC-2.2: "Ferris wheel / doughnut / 8D loop attached to an event; tracking state + rate of change".

**E73.** msg_2135, 18 Dec 2026, `msg_2135_2026-12-18_no_field_equations_map_textbook_physics_to_ours_two_docs.md`, line 8. [HIS MESSAGE]
> "Curvature"  is the mathematical definition of curvature, and we take the derivitive on m3,1 (often m3, which is x,y,z and we can usually just use r.

**E74.** msg_2149, 18 Dec 2026, `msg_2149_2026-12-18_feynman_two_postulates_paste_one_additional_premise_all_paths_in_x_y_z_t_then_16_d_do_this_for_all_model_premises.md`, lines 138 to 142. [HIS MESSAGE] (lines 5 to 136 are [HIS PASTE] of a web search's text, whose composer is not him; not quoted here)
> We will have to make one additional premise. Our premise is that it also takes all possible paths in x,y,z,t and not just x,y,z. The link is the wave schrodinger function which is in x,y,z,t. We might not be able to prove the 4 dimensional formula, but I really think we can do it stongly enough for my liking. We can show that if a particle does a really long trip, it would arrive back in the future. When we extend back in the past, it's all possible paths that would generate the particle that we're observing at t=now. So, I think it's really important to extend the idea to 4 d, and then to all 16 D because the internal spaces are part of the all possible paths.
>
> So... we need to start with the formula in 3 D, extend it to 4 and then to 16.

**E75.** msg_2150, 18 Dec 2026, `msg_2150_2026-12-18_not_a_it_needs_to_be_a_standing_wave_the_particle_can_turn_back_collapse_at_one_place_in_x_y_z_t_formalize_all_premises_rigorously.md`, line 8. [HIS MESSAGE]
> So, i think the shrodinger wave function is what proves it can turn back, and then we extend it to 4D. At every collapse, the wave function is at on place in x,y,z,t. When we extend it to 16 D, the collapse resolves the wave function to one place in 16D.

**E76.** msg_2151, 18 Dec 2026, `msg_2151_2026-12-18_yes_the_five_lines_are_right.md`. [HIS MESSAGE] "yes", to the session's five-line restatement, which the archive's header gives as ending: "a collapse is one point of x, y, z, t, and in 16 D one point of all 16".

### 2b. His article on the site (12 passages)

**Page:** `docs\where-when-what-geometry\where-when-what-geometry.html`, title "Where, when and what" (Section 1 · Our Geometry · 1.1). Line 292: "Written by Chris". Line 134, his: "You can skip over any section with italics in this article (I certainly do)." Line 237, his: "Full disclosure: The content below was largely written by Gemini. ... I indented the text, and this is my general rule. It lets you (the reader) know what I wrote myself, and where I had a little help from AI."

**H1.** Line 109 (the lead under the title). [HIS ARTICLE]
> Putting the "what" (internal properties like electric charge, spin, colour, and flavour) into a geometric structure tied to where and when is one of the longest-running research programs in theoretical physics.

**H2.** Line 120. [HIS ARTICLE]
> It really seemed like we were just missing info. A "hidden dimension" seemed like the best place to look.

**H3.** Lines 121 to 125. [HIS ARTICLE, a passage he marks as an AI's words: "The next step is where AI helped.Here’s what it said “..."]
> To put that missing information into a geometry tied to a specific point in time, you do it in four concrete steps:
> Keep the event fixed, expand the state at that event: Start with a spacetime event x=(t,x)—where and when. Instead of cramming new information into a bigger street you walk along, attach an internal state space (a fibre) at that event to hold the missing variables (like phase, winding, spin, or internal mode structure).
> Track both the value and how fast it's changing: ... So the state at that moment has to include both the configuration and its rate of change.

**H4.** Lines 130 and 131, his definition of the "what". [HIS ARTICLE]
> The first question was actually easier to answer than I expected. With the confession that I didn’t really understand it very well at the beginning, the “What” is what mathematicians call a “compact” geometry. Before I give the math, imagine we exist in two dimensions (a flat earth). Now, imagine you walk to a ferris wheel. Once you’re at the ferris wheel, if you get on it, you can go in a complete circle, but only in a circle. You can go as far as you want in the ferris wheel, but when you get off, you’re in the same place as you started.
>
> That’s what standing internal spaces are like. They’re like ferris wheels attached to our standard space time geometry. The only difference is that they come in one dimension, (the ferris wheel), two dimensions (a doughnut), and eight dimensions (don’t try to visualize this one). The number of dimensions could be thought of as the degrees of freedom. In two dimensions it looks like a doughnut. You can still ride the ferris wheel (the first dimension), but the ferris wheel becomes a tube, and you can go around the tube as well. So, the number of internal dimensions is the number of ways that you can move in a circle.

**H5.** Line 132. [HIS ARTICLE]
> Once note (so the theoretical physicists don’t yell at me) Two circles side-by-side don't automatically behave the same way as a coupled or non-abelian space (like SU(2) or SU(3), or an eight-component internal structure). Framing the Ferris wheel and doughnut as intuition for independent periodic cycles / degrees of freedom— but I must note that higher-dimensional or coupled internal spaces can have richer rules— So, let’s keep the metaphor alive, even though the actual math is slightly more complex.

**H6.** Lines 144 to 146. [HIS ARTICLE]
> ... I ended up with a list of just three things - the fundamental attributes of quarks - Charge, Spin
> and Color.
> Here’s where things get a little, but not too complicated. If we put all three attributes onto our eight dimensional donut, things don’t go well. There’s a problem related to “coupling”.

**H7.** Lines 181, 182, 190, 195. [HIS ARTICLE]
> It’s time to Decouple
> Giving each attribute its own orthogonal (independent) internal space makes model building much easier for four practical reasons:
> ...
> Independent knobs: With orthogonal spaces, altering a state in one internal space does not automatically force a change in another. You can ask clean "what if" questions, such as keeping a charge mode fixed while changing a spin state.
> ...
> Tailored geometry: Different attributes have different mathematical structures—a circle or phase angle for a simple signed label, a doublet or rotation space for spin, or a multi-component space for colour.

**H8.** Lines 203, 205, 206. [HIS ARTICLE; 205 and 206 are in the italic, indented block he introduces at 203]
> I’ve added a section which I think is interesting, but it’s kind of wonky. So, it’s in italics and indented. I won’t feel bad if you just skip over it. Here’s the caveat about the dangers with assuming orthogonal spaces and why I felt justified throwing caution to the wind.
> Orthogonal spaces simplify construction and bookkeeping, not the final physics. If two attributes genuinely interact or share constraints in nature, you still have to add coupling rules or whole-system conditions later—and check that you have not added extra spaces for effects that already come from the combined system.
> We got a little lucky here (but not really). In physics, conservation laws and symmetry invariance are tightly linked: if two internal directions are not orthogonal (or if the dynamics/metric mixes them), changing or evolving one degree of freedom can leak or rotate into another, breaking a clean conserved quantity unless a specific symmetry forbids it.

**H9.** Lines 214 to 219. [HIS ARTICLE]
> At the fairgrounds, all three rides board and unboard at the exact same spot—representing one point in space and time ("where and when")—but each ride has its own separate lane on the grounds instead of sharing tracks.
> How the Three Rides Work Side by Side
> Ride 1 — The 1D Ferris Wheel: One loop, one direction around. Stepping onto this ride lets you measure a simple cyclic property—like charge winding—without moving the car on the other two rides.
> Ride 2 — The 2D Donut: Two independent loops—around the main ring and around the tube itself. Riding around the tube does not automatically spin the Ferris wheel next door.
> Ride 3 — The 8D Loop: Eight independent circular directions (no mental 3D picture needed; just eight separate closed loops). Riding one of these loops does not automatically turn the Ferris wheel or the donut.

**H10.** Lines 223 to 226. [HIS ARTICLE]
> Same Event, Separate Books: Because all three rides start and end at the same boarding gate, they all belong to the same spacetime event—yet their internal loops stay distinct. If a rider steps off the Ferris wheel with a given reading, that reading stays put unless something explicitly links the rides.
> Conserved Quantities Stay Put: Because the rides sit on separate tracks rather than skewed or tangled ones, a conserved quantity on one ride—like charge, spin, or colour—does not leak onto another ride just because the coordinates were tilted against each other.
> Coupling Means Building a Bridge Between Rides: If two properties actually interact or mix in nature, you don't get that by accident from shared tracks—you have to build an explicit connection or shared ticket/coupling rule between the rides.
> Empty Rides = "No What": If a wave passes through with nobody riding any of the three internal attractions, the external spacetime path can still exist and curve space and time while carrying zero internal matter state. This “no what” is very important when we discuss

**H11.** Lines 229 and 231. [HIS ARTICLE; line 231 is the passage he calls "a disclaimer from my AI attorney"]
> A fairground with three separate rides is a great picture of independent internal degrees of freedom and conserved channels, as long as readers remember that real physics still has to specify how a composite particle (like a quark) ties its readings together and when explicit couplings or shared whole-system rules link them.

**H12.** Lines 242, 281, 282. [HIS ARTICLE, a passage he says "was largely written by Gemini" (line 237), indented]
> Spacetime coordinates (x,y,z,ct) tell you where an event happens and when it happens, not what is carrying the event. Two waves can occupy the same place and time yet differ in internal structure. Giving the "what" its own fibres (𝒦_a above each event) creates a clear mathematical home where internal wave patterns live without pretending those internal spaces are little rooms sitting next to a particle in physical space.
> ...
> Inertia can come from the energy and momentum response of the whole rather than a separate "inertia space."
> Gravity works through the external spacetime profile and source law rather than needing an internal gravity fibre.

### 2c. His words quoted by the object file from sources outside the two folders (not checked against any archive here)

From `OBJECT_GEOMETRY_v0.3_candidate.md` (lines 644 to 676 and 387), as the file quotes them:
- Line 387: "16 October 2026, W-0028 (`...\PHYSICS_RESTATEMENT_REVIEW_v0.1\CHRIS_WORDS_v0.3.md` line 150): "It was also important to consider items such as if the internal dimensions should be orthoganal.""
- Line 647: "21 Oct, W-0265: "3. yes, I think we have a 4th internal space. We might even find that we need more.""
- Line 648: "23 Oct, RL-147 ... "I want to perform this exercise because I have a gut feeling we haven't included enough parameters to fully numerically define our geometry." Then: "1-7 above need to be fully defined.""
- Line 651: "25 Oct, W-0490: "We have standing waves in 26 (or more) dimensions.""
- Line 655: "10 Nov, RL-794: "Internal spaces too" (his pick, of an option the session wrote, for "space" in "curvature is curvature of space"; ...)."

---

## 3. The object file's mathematics

**File:** `TR\library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md` (1,235 lines). Line 3: "The Geometry: library file, v0.3 candidate (4 December 2026 ...), level 3". Line 5: "A Claude compilation: read-only on every source, no lake run, no Codex, no web. ... **No definition here is mine:** each comes from the math of a source or from the author's word; where the files have no math the entry says **to define** and what the definition must settle." Line 7: "The prose is narrative; the math is load bearing (msg_993)."

Label for everything in this section: [ASSISTANT-WRITTEN, approved by the author where the file says so, with the message number]. Where the file names an approval, it is given below; where it does not, none is given.

### 3.1 The approved line (lines 21 to 23)
> **Approved by the author, 2 December 2026 (msg_1067: "Yes, that's good."):**
>
>   **Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E**

### 3.2 What "+" says (line 25)
> - **What "+" says, and all it says:** the Geometry has both terms, each as its own space. It claims no product of spaces, no shared metric and no coupling. It is not a sum of vector spaces and not a product. How two terms sit together is written in one place, "Layer 2. How the spaces sit together" (for example: an event is a place and a time, x = (t, **x**) ∈ ℝ × ℝ³; each internal space sits over every event, K_{a,x} = π_a⁻¹(x)).

Line 26: "M³ and M¹ split M^{3,1} after his msg_1053 ("expand m3, expand 1")." Line 27: "Symbols on file: M^{3,1} (A1); Q, C, F, S, I, G, E (IIG lines 31 to 37); K_{a,x} = π_a⁻¹(x) (IIG line 27; GEO-P01, UNTRACED)." (The "+" wording was put to him by the session; see E45.)

### 3.3 The dimensions table (lines 28 to 43; asked for in msg_1068, the table and its columns approved in msg_1070, its count row answered against msg_1071)
>   | Term | Its space | Dimensions of the space | Values at each point |
>   |---|---|---:|---|
>   | M³ | ℝ³ | 3 | |
>   | M¹ | ℝ | 1 | |
>   | K_Q | the interval [0, L_Q] | 1 | 2 real |
>   | K_S | SU(2) ≃ S³ | 3 | 1 complex |
>   | K_C | a marked circle | 1 | 1 real |
>   | K_F | the interval [0, L_F] | 1 | 1 real |
>   | K_I | a circle | 1 | 1 real |
>   | K_G | a receiver circle | 1 | 1 real |
>   | K_E | a receiver circle | 1 | 1 real |
>   | Count | | 13 (4 outside, 9 inside) | 7 real and 1 complex |
>
>   "Dimensions of the space" is how many numbers name a point of the term's own space; "Values at each point" is what the wave is there. One complex number is two real numbers, so the values count can also be read as 9 real; it is not "9 real and 1 complex", which would count the spin wave's value twice (msg_1071). Because "+" claims no product of spaces, 13 is a count of the terms' dimensions, not the dimension of one space.

### 3.4 The ten lines, first six (lines 48 to 53), and GEO-0 (line 59)
> 0.1 Events: x = (t, **x**) ∈ ℝ × ℝ³ = M^{3,1}. [GEO-M3-1, GEO-T-1]
> 0.2 Attributes: a ∈ {Q, S, C, F, I, G, E}, one internal space each. [GEO-X-1, GEO-X-2]
> 0.3 Fibres: K_{a,x} = π_a⁻¹(x); Dπ_a(v) = 0 for every internal tangent v. [GEO-X-3]
> 0.4 A space at x: (K_{a,x}, g_a, dμ_a, V_a, 𝓑_a); φ_{a,x} : K_{a,x} → V_a; s_a = (φ_a, ∂_{τ_a}φ_a); reading R_a(s_a). [GEO-X-4]
> 0.5 Form_a: δS_a = 0, S_a = (K_a/2)∫dτ_a dμ_a (|∂_{τ_a}φ|² − d_a²|∇φ|²) ⇒ ∂²_{τ_a}φ = d_a²Δφ on 𝓑_a; ω² = v_a²λ_a(i)/r_a². [GEO-X-5, GEO-X-16; each space's block]
> 0.6 Separate laws: ℱ_a contains no s_b (b ≠ a), ∂_{x_t}R_s = 0 for t ≠ s, on the free domain; a comparison needs (D, C_a, C_b, ⟨·,·⟩_y, dν): 𝒪_ab = ∫_D ⟨C_a[s_a](y), C_b[s_b](y)⟩_y dν(y). [GEO-X-9, GEO-X-10]
>
> **GEO-0, the Geometry as one object:** no file writes 0.1 to 0.10 as one object; **PROSE ONLY** (agrees with DA T-28). To define: the one object, and what "3,1" carries (GEO-T-3).

### 3.5 The nine terms (each: space; dimensions; values; Form; constants; lines)

**M³** (Layer 2. M3, lines 94 to 121). Space: "the three directions of space of M^{3,1}" (line 96). Line 98: "**Dimensions.** Space: 3 (ℝ³; exact, row M3-a). (Added on the author's word, msg_1068: stated even where it repeats the carrier.)" Values: none (no wave of its own). Form: none. GEO-M3-1, line 102: "**GEO-M3-1. Places.** The **x** of an event x = (t, **x**) ∈ ℝ × ℝ³. ... · **DEFINED** as a count of three real coordinates. Its topology, smooth structure and orientation are not stated on file (RL-147 items 4 to 6)." Constants, line 121:
> **Constants of the Geometry in M3** (rows in Layer 3. Constants of M3): dimension 3, FIXED (M3-a) · topology, NOT FIXED (M3-b) · smooth structure, NOT FIXED (M3-c) · orientation, NOT FIXED (M3-d) · length unit, NOT FIXED (M3-e) · one-body ruler B(r), with the odds' local factor w = 1/f for one body, FIXED given L (M3-f; GEO-X-19) · rulers between bodies, with the odds' local factor for several bodies and for the other forces, NOT FIXED (M3-g; GEO-X-19) · placement ι of internal points, NOT FIXED (M3-h).

Layer 3 rows, lines 436 to 438: "| M3-b | topology (choice) | NOT FIXED | on file only as the stand-ins ℝ³ (CB-0, draft) and `Fin 3 → ℝ` | It is not yet understood what fixes it: nothing on file names an observation. ..."; "| M3-c | smooth structure (choice) | NOT FIXED | SA-2 gives regularity only "where a step names it"; Lean's derivatives use ℝ's standard structure, not stated as physics | ..."; "| M3-d | orientation (choice) | NOT FIXED | no statement on file | ...".

**M¹** (Layer 2. Time (1), lines 123 to 154). Line 127: "**Dimensions.** Space: 1 (t ∈ ℝ; exact, row 1-a)." Line 129: "**GEO-T-1. Time.** The t of x = (t, **x**), t ∈ ℝ, "with no order on t used anywhere below"; "Events are taken at every time: past, present and future (msg_992)." ... **DEFINED** (draft)." Form: none. GEO-T-3, line 133, ends: "**DEFINED** at one event. In A1, "M3,1" is on file as a count of dimensions (CB-0's ℝ × ℝ³; `Fin 4 → ℝ`, no metric). That A1 carries a signature beyond one event is stated nowhere (gap, row 1-b of Layer 3)." Constants, line 154:
> **Constants of the Geometry in time** (rows in Layer 3. Constants of time (1)): dimension 1, FIXED (1-a) · signature beyond one event, NOT FIXED (1-b) · κ = 1/C² at one event, FIXED (1-c) · C, held by AN-2 since the correction round (1-d, a pointer) · order of t, not used by CB-0 (1-e, NOT FIXED) · time unit, NOT FIXED (1-f) · far normalization f → 1, FIXED (convention) (1-g) · scale λ = 1, FIXED (1-h) · power n = 1, FIXED (1-i) · one-body clock f(r), FIXED given L (1-j) · L of a named body, NOT FIXED on file (1-k) · the at-once moment, held by the Collapse since the correction round (COL-10 with TM-3; 1-l, a pointer).

Row 1-b, line 455 (after the errata of 5 December): "| 1-b | signature of A1's "3,1" beyond one event (choice) | NOT FIXED beyond the class of arrangements that do not change in time; carried on that class (errata, 5 December 2026): central result 14 (`still_metric_curvature`, `clock_curv`; REV-9: GENERAL for arrangements that do not change in time) gives ĝ = −C²f²dT² + h with h positive definite, so one time direction and three distance directions wherever f > 0, with the rulers of central result 13 | stated nowhere before central results 13 and 14 (PRINCIPLES_DRAFT_v0.6), and there only on that class; on file A1's "3,1" is a count (CB-0; `Fin 4 → ℝ`) | Beyond that class (arrangements that change in time; metrics with a term joining the time and a place: REV-9 §3.4) not yet understood what fixes it. Not to be settled from general relativity's one metric (RC-10). Nothing on file rests on a global signature (SA-4). |"

**K_Q, electric charge** (lines 158 to 194). Line 160: "Its Form is `Q0` = electric P1 to P4 and P6: UNTRACED, **selected, see the selector** (SEL-01 ...: "The Form as a whole: sufficient, not unique.")". Line 162: "**Dimensions.** Space: 1 (the interval [0, L_Q]; row Q-f). Values at each point: 2 real (u ∈ ℝ²)." Line 164: "The oriented interval [0, L_Q], dℓ² = dξ², dμ = dξ." Line 166: "An oriented real two-vector u ∈ ℝ², Euclidean". Form, line 168: "S_Q = (α_Q/2)∫dτ_Q dξ (|u̇|² − v_Q²|u_ξ|²) ⇒ ü = v_Q²u_ξξ"; line 170: "u(0) = u(L_Q) = 0 ⇒ k_n = nπ/L_Q". Constants, line 194:
> **Constants of the Geometry in electric charge** (rows in Layer 3. Constants of electric charge): L_Q, NOT FIXED (Q-a) · v_Q, NOT FIXED (Q-b) · α_Q, NOT FIXED (Q-c) · κ_Q, FIXED through IMPORT reductions (Q-d) · s_Q, held by AN-1 since the fix round after the second check (Q-e, a pointer; Millikan 1913's values, which AN-1 does not hold, stay at Q-e) · the Form's choices (dimension, interval, ends, oriented plane, quadratic action, turn), FIXED by selection (Q-f) · τ_Q's identification, NOT FIXED (Q-g) · the zero endpoint current, FIXED (Q-h) · the zero cross integrals of the sine modes, FIXED (Q-i) · the common scale b, FREE BY RESULT (Q-j) · the unit of charge e = q_p, FIXED by convention (Q-k) · free evolution between collapses, FIXED (Q-l; its entry GEO-X-20, since the fix round after the second check).

**K_S, spin** (lines 196 to 223). Line 198: "Its Form is `S0` = spin A1 to A3 (OPL-0373, 0378, 0379) with M1: UNTRACED, selected; no selector yet." Line 200: "**Dimensions.** Space: 3 (SU(2) ≃ S³). Values at each point: 1 complex (Φ; one complex number is two real numbers)." Line 202: "SU(2) ≃ S³, unit round: z = (cos η e^{iα}, sin η e^{iβ})ᵀ, 0 ≤ η ≤ π/2; g = dη² + cos²η dα² + sin²η dβ²; dμ_S = (sin η cos η/(2π²)) dη dα dβ, ∫dμ_S = 1." Line 204: "A complex scalar Φ; A2: Φ(e^{iξ}z) = e^{−iξ}Φ(z), right-circle character k = 1". Form, line 206: "S_S = (I/2)∫dτ dμ_S (|Φ_τ|² − Ω²|∇_KΦ|²) ⇒ Φ_ττ = Ω²Δ_KΦ." Constants, line 223:
> **Constants of the Geometry in spin** (rows in Layer 3. Constants of spin): Ω, NOT FIXED (S-a) · I, NOT FIXED (S-b) · s_*, held by AN-1 since the correction round (S-c, a pointer) · length per radian, NOT FIXED (S-d) · ε, NOT FIXED (S-e) · the readout's c/a, FIXED by AN-10 (S-f) · the Form's choices (S³, round metric, Haar measure, k = 1, M1), FIXED by selection (S-g) · the zero cross integral of the two lowest profiles, FIXED (S-h) · the sign of a 2π turn, FIXED (S-i).

(Line 636, the totals, records row S-b as FREE BY RESULT since the errata of 5 December; line 223 still reads "I, NOT FIXED (S-b)".)

**K_C, colour** (lines 225 to 250). Line 227: "Its Form is `C0` = CC-P01, CC-P02 (UNTRACED, selected); `Cread` = CC-P04; no selector yet." Line 229: "**Dimensions.** Space: 1 (the marked circle). Values at each point: 1 real (w)." Line 231: "A marked circle, 0 ≤ θ < 2π, dℓ² = a_C²dθ², dμ = dθ/(2π); angular charts differ by 2πl, l ∈ ℤ, and the value chart changes by (−1)^l." Line 233: "A real section w with w(θ + 2π) = −w(θ): e^{2πim} = −1 ⇒ m ∈ ℤ + 1/2." Form, line 235: "S_C = (M_C/2)∫dτ_C dμ (ẇ² − ν_C²w_θ²), ν_C = v_C/a_C". Constants, line 250:
> **Constants of the Geometry in colour** (rows in Layer 3. Constants of colour): a_C, NOT FIXED (C-a) · v_C, NOT FIXED (C-b) · M_C, NOT FIXED (C-c) · the Form's choices (circle, twist, metric, measure), FIXED by selection (C-d) · the colour turn, NOT FIXED (C-e) · τ_C's identification, NOT FIXED (C-f) · the zero cross integrals of distinct harmonics, FIXED (C-g) · the common scale of a_C and v_C, FREE BY RESULT (C-h) · free evolution between collapses, FIXED (C-i; its entry GEO-X-20, since the fix round after the second check).

**K_F, flavour** (lines 252 to 278). Line 254: "Its Form is `F0` = I-fl P1 to P3 (UNTRACED, selected; no selector yet)." Line 256: "**Dimensions.** Space: 1 (the interval [0, L_F]). Values at each point: 1 real (w)." Line 258: "The oriented interval [0, L_F], dℓ² = dξ_F², dμ = dξ_F/L_F; both ends fixed at zero." Form, line 262: "S_F = (𝓘_F/2)∫dτ_F (dξ_F/L_F)(ẇ² − v_F²w²_{ξ_F}) ⇒ ẅ = v_F²w_{ξ_Fξ_F}". Constants, line 278:
> **Constants of the Geometry in flavour** (rows in Layer 3. Constants of flavour): L_F, NOT FIXED (F-a; a conditional lower bound under SPEED-C) · v_F, NOT FIXED (F-b) · 𝓘_F, NOT FIXED (F-c) · ε_F and w_d, preparation data, NOT FIXED (F-d) · the Form's choices, FIXED by selection (F-e) · the zero cross integrals of the modes, FIXED (F-f) · τ_F's identification, NOT FIXED (F-g) · free evolution between collapses, FIXED (F-h; its entry GEO-X-20, since the fix round after the second check).

**K_I, inertia** (lines 280 to 304). Line 282: "Its Form is `I0` = IP1, IP2, IP4 (UNTRACED, selected; no selector yet); IP3 is the centre coupling." Line 284: "**Dimensions.** Space: 1 (the circle). Values at each point: 1 real (u)." Line 286: "An oriented circle, dℓ² = a_I²dθ², dμ = dθ/(2π); periodic, mean-zero Cauchy data; values real." Form, line 288: "(κ_I/2)∫dτ dμ (u̇² − (v_I/a_I)²u_θ²) ⇒ ü = (v_I/a_I)²u_θθ; ω_n = nv_I/a_I". Constants, line 304:
> **Constants of the Geometry in inertia** (rows in Layer 3. Constants of inertia): a_I, NOT FIXED (I-a) · v_I, NOT FIXED (I-b) · κ_I, NOT FIXED (I-c) · K_s, ℓ_s, preparation data (I-d) · the Form's choices and IP3, FIXED by selection (I-e) · the zero cross integrals of distinct harmonics, FIXED (I-f) · the common scale of a_I and v_I, FREE BY RESULT (I-g) · the centre coefficient E₀/c², FIXED as a derived entry (I-h).

**K_G, gravitational coupling** (lines 306 to 329). Line 308: "Its Form is `G0` = GP2, GP3 (UNTRACED, selected; no selector yet)." Line 310: "**Dimensions.** Space: 1 (the receiver circle). Values at each point: 1 real (u; IIG line 36, "Real scalar")." Line 312: "An oriented receiver circle: dℓ_G = (a_G/√F_G)dθ, dμ = dθ/(2π); GP2 maps the tangent a_G⁻¹∂_θ to a unit direction **e**; h_e = **e**ᵀ𝒯**e**, F_G = 1 + λ_Gh_e > 0, 𝒞_G = 2πa_G/√F_G; 𝒯 is the supplied symmetric tide ... This is the one internal metric on file that depends on the place in M^{3,1}." Form, line 314: "(κ_G/2)∫dτ dμ (u̇² − (v_G√F_G/a_G)²u_θ²); at frozen F_G, ω²_{G,n} = (nv_G/a_G)²F_G". Constants, line 329:
> **Constants of the Geometry in gravitational coupling** (rows in Layer 3. Constants of gravitational coupling): a_G, NOT FIXED (G-a) · v_G, NOT FIXED (G-b) · κ_G, NOT FIXED (G-c) · λ_G, NOT FIXED (G-d) · 𝒯, supplied preparation data (G-e) · the Form's choices, FIXED by selection (G-f) · the zero cross integrals of distinct harmonics, FIXED (G-g) · the common scale of a_G and v_G, FREE BY RESULT (G-h).

**K_E, charge coupling** (lines 331 to 349). Line 333: "Its Form is `E0` = EQP1 to EQP5 (UNTRACED, selected; no selector yet)." Line 335: "**Dimensions.** Space: 1 (the receiver circle). Values at each point: 1 real (u)." Line 337: "An oriented receiver circle, dℓ² = R_E²dθ², dμ = dθ/(2π); periodic, mean-zero data; values real." Form, line 339: "(κ_E/2)∫dτ dμ (u̇² − (c_E/R_E)²u_θ²); ω_n = nc_E/R_E." Constants, line 349:
> **Constants of the Geometry in charge coupling** (rows in Layer 3. Constants of charge coupling): R_E, NOT FIXED (E-a) · c_E, NOT FIXED (E-b) · κ_E, NOT FIXED (E-c) · g, NOT FIXED (E-d) · η, NOT FIXED (E-e) · marks a, b and λ, preparation data, NOT FIXED (E-f) · the Form's choices, FIXED by selection (E-g) · the zero pairing of unequal harmonics, FIXED (E-h) · the common scale of R_E and c_E, FREE BY RESULT (E-i).

### 3.6 How the spaces sit together (lines 351 to 427), the entries asked for and those beside them

Line 353: "*Object: the Geometry. What belongs to no single space: the fibres, the Form in general, the axiom, the frame across all dimensions, the separation and the connections; since the correction round of 2 December, the odds' factors (GEO-X-19); since the fix round after the second check, free evolution between collapses on every space (GEO-X-20).*"

Line 355, **GEO-X-1**: "**GEO-X-1. The attributes.** a ∈ {Q, S, C, F, I, G, E} (electric charge, spin, colour, flavour, inertia, gravitational coupling, charge coupling). · PR A2; registry 1.1 to 1.7; msg_660. · registry ("just is"); HINT. · `InternalWaveSpeed.Mode` (Dispersion.lean line 23). · **DEFINED** as a list; each attribute's characteristics are DEF-1's (msg_1043)."

Line 357, **GEO-X-2**: "**GEO-X-2. One internal space per attribute.** A Cartesian list of separate admissible data, "a way to run separate calculations" (ORTH I-OD). · PR A2 footnote; msg_660; msg_966. · the author's assumption ("We assumed it does because the mathematics is much easier this way"). · none. · **DEFINED.** The footnote's note stands: results that use registry 2.2 or "the collapse acts separately on each internal space" depend on the basis."

Line 359, **GEO-X-3**: "**GEO-X-3. The fibre over an event.** "At x, the fibre K_{a,x} = π_a⁻¹(x) supplies the internal arguments of attribute a." "On the fibre K_{a,x} the map π_a is constant, so Dπ_a(v) = 0 for every internal tangent v. Consequently the metric induced there by projecting to the base is zero." · IIG lines 27, 379. · GEO-P01, GEO-E06, OPL-0373: UNTRACED (IIG line 660); the zero differential MATHEMATICS. · stand-in `Ownership.Blocks` (`internalMetric : M31 → U → MetricBlock D`, `internalCurvature`). · **DEFINED.**"

Line 361, **GEO-X-4**: "**GEO-X-4. What specifies an internal space (GEO-E06).** "To specify an internal wave at x, give its domain K_{a,x}, its geometric comparison rule g_a, integration measure dμ_a, field-value space V_a, and return, boundary or regularity conditions 𝓑_a"; y_a ∈ K_{a,x}, φ_{a,x}(y_a) ∈ V_a, s_a = (φ_a, ∂_{τ_a}φ_a), R_a(s_a). ... · "DEFINITION from the two constructions" (the page's label); assistant-written, so UNTRACED as physics. · none (one carrier per space). · **DEFINED** (a schema). DA T-32 and T-36 say PROSE ONLY; DA did not read the Geometry page."

Line 365, **GEO-X-6**: "**GEO-X-6. A wave that exists: the standing-wave axiom.** One trip multiplies the wave by e^{iA/s}, no loss; A = 2πJ for a turn with reading J; exists ⟺ e^{2πiJ/s} = 1 ⟺ J = n·s. · AXIOM_STANDING_WAVES_v0.5. · **AXIOM** (msg_1047); s fixed by AN-1. One unit for every space, by the axiom: row X-h ... · The axiom **DEFINED**; the word "standing wave" **DEFINED TWICE** (agrees with DA T-12): (a) the axiom's; (b) "a time-independent nodal profile can support time-dependent phase or circulation" (GEO-page §10), every mode of the fixed-end line at any turning (FORM main line 38). Its domain, TRIP-DOMAIN, is not defined (DA T-04; msg_865); its home since the correction round: TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md`, "What this axiom does not settle"." (Line 4, the note of 7 December: sense (b) "is assistant-written, UNTRACED, and yields to the approved axiom".)

Line 371, **GEO-X-9**: "**GEO-X-9. Separate.** ... On all seven: "Free dynamical separation is constructed on the seven local equations at fixed external histories"; "A physical seven-wave orthogonality test is stopped at the missing full-wave registrations on one identified preparation. Its verdict there is undefined comparison." ... · **DEFINED** on the free domain; "orthogonal" has no metric to be defined in (DA T-32)."

Line 373, **GEO-X-10**:
> **GEO-X-10. A connection (GEO-E08).** "A tilt needs a stated comparison T_ab(s_a, s_b) and a response calculated from it"; an overlap has the type 𝒪_ab = ∫_D⟨C_a[s_a](y), C_b[s_b](y)⟩_y dν(y); "No choice for these quantities or law turning the integral into a force follows from writing the expression." Instances: EQP4 (GEO-E-3); U_G (GEO-G-3). · GEO-page §11; IIG lines 174 to 178. · DEFINITION. · **DEFINED** (a type).

Line 377, **GEO-X-12**:
> **GEO-X-12. The frame (FD), in every dimension.** U ⊆ E is one frame when U = {x}, or U is open and ∫₀ᵗ⟨F(x + σe), e⟩dσ = 0 for every x ∈ U, every direction e and every small t; E holds the four dimensions "with the internal dimensions added where a force component along them is defined". · SEC §1.1 (msg_1005, msg_1007). · core (msg_1007); a definition. · FR-5 `zero_work_zero_force_nd`, FR-6 `force_somewhere_no_open_frame`, FR-7 `surface_patch_not_open`; FR-1 to FR-4. · **DEFINED TWICE** (agrees with DA T-03: FD against the one-line form of `V05_CHANGES_PENDING.md` item 10, which now stands in `PRINCIPLES_DRAFT_v0.6.md`'s note to A1, "The size of a frame", with "connected" added: ...; and C1's "frame" as a moment).

Line 381, **GEO-X-14** (curvature and the internal spaces), its state: "**DEFINED TWICE**: "curvature includes the internal spaces" (RL-794; not carried as settled after msg_58) against "curvature is a function of m3,1" (msg_888, msg_887). The later leads. ... **Carried on the class of arrangements that do not change in time** (errata, 5 December 2026): there curvature is the curvature of M3,1, from the clock rate and the rulers by its definition alone (central result 14, `still_metric_curvature`, `clock_curv`; msg_1223) ...; beyond that class ... the entry is not yet carried and stays DEFINED TWICE as written".

Line 387, **GEO-X-17**:
> **GEO-X-17. The pairing between two spaces (an angle, a tilt).** The working "+" claims no shared metric (Layer 1, "What "+" says"), so an angle between two spaces is not defined in this file. **To define:** the pairing between two internal spaces. It must settle: whether two spaces are orthogonal or tilted; on what the angle is read; how it is registered (the comparison between spaces, dot product C, row X-e; GEO-X-10: "A tilt needs a stated comparison T_ab(s_a, s_b) and a response calculated from it"). The author's words that bear on it, each a HINT: 16 October 2026, W-0028 (`...\PHYSICS_RESTATEMENT_REVIEW_v0.1\CHRIS_WORDS_v0.3.md` line 150): "It was also important to consider items such as if the internal dimensions should be orthoganal."; 2 December 2026, msg_1085: "these might be handled with tilt between the internal spaces (they're not orthoganal)". On file beside them: "A persistent tilt between two spaces as the charge is untested (CU-E6), not excluded." (`SELECTORS_v0.1.md` line 22). · none in math. · HINT (W-0028; msg_1085). · none. · **MISSING** (to define). Rests: X-e; GEO-X-9's "orthogonal", which has no metric to be defined in (DA T-32).

Line 420, "Not defined here" of the block: "The Geometry as one object (GEO-0); the Form in general and its selection; ...; a whole's restrictions ρ_a; the joint domain of the seven; the trip domain (held by TRIP-DOMAIN, `AXIOM_STANDING_WAVES_v0.5.md`); the turn on five spaces; the pairing between two spaces (GEO-X-17); which reading of x ↦ ix is physical (GEO-X-18)."

Line 419, among "Misuses on file": "Combining the internal spaces: "I disagree with your premise of combining internal spaces. We tried that and it didn't work." (msg_660); ... "Giving a formal direct sum a block metric would fix an answer by definition" (ORTH verdict 1)."

Constants across the spaces, line 423:
> **Constants of the Geometry across the spaces** (rows in Layer 3. Constants of no single space): the seven-space list, FIXED (X-a) · one space per attribute, FIXED by assumption (X-b) · the basis of the seven, NOT FIXED (X-c) · the comparison between waves (RL-147's dot product B), NOT FIXED (X-d) · the comparison between spaces (dot product C), NOT FIXED (X-e) · the zero cross variation on the free domain, FIXED (X-f) · the realized joint restriction, NOT FIXED (X-g) · one unit s for every space, held by AN-1 with the standing-wave axiom since CHECK-OBJ (X-h, a pointer) · s = ħ, held by AN-1 since the correction round (X-i, a pointer) · G, NOT FIXED as a number on file (X-j) · AN-3, the length unit, NOT FIXED (X-k) · SPEED-C, NOT FIXED (X-l) · internal curvature beyond F_G, NOT FIXED (X-m) · the trip domain, held by TRIP-DOMAIN (`AXIOM_STANDING_WAVES_v0.5.md`) since the correction round (X-n, a pointer).

Line 427 (how the constants appendices are built): "RL-147's checklist gives the items: for M³,¹ "1 dimension, 2 signature, 3 curvature, 4 topology, 5 smooth structure, 6 orientations, 7 c, 8 length unit"; for each internal space "1 dimension, 2 global shape, 3 size, 4 shape beyond size, 5 edge conditions, 6 orientation and spin structure, 7 the same everywhere?, 8 units"; and "the three dot products: A, within a space; B, between waves; C, between spaces". ... Item 7 of the internal list ("the same everywhere?") is not stated for any internal space on file: no file says whether a Form's constants vary with the event x; it is counted once, in K-X (X-m), not seven times."

Rows X-e and X-m, lines 621 and 629: "| X-e | the comparison between spaces, dot product C (function) | NOT FIXED | as X-d; a block metric "would fix an answer by definition" (ORTH verdict 1) | As X-d. |"; "| X-m | whether a Form's metric or constants vary with x beyond F_G (RL-147 item 7, "the same everywhere?") | NOT FIXED | only F_G depends on x on file (GEO-G-1); CURV-M31 is a hypothesis | Not yet understood what fixes it; msg_58's question ("can be expressed in geometry and show up as curvature") is open. |"

### 3.7 The 26-dimension version, as the object file counts it (lines 799 to 805)
> | Kind | v15 | This Geometry |
> |---|---:|---:|
> | Base coordinates | 4 | 4 |
> | Value coordinates, real | 22 | 9 (7 real and 1 complex) |
> | Internal spaces a wave lives on | none | 7 (9 dimensions) |
>
> 26 is 4 + 22 values; 13 is 4 + 9 dimensions of spaces. They are two kinds of count.

Line 792: "v15 is an earlier version: a source of hints and of possibly forgotten information. No entry of this file is rewritten into its structures." Line 793: "Everything of v15 is IMPORT (rule 7), whatever its own label."

---

## 4. The published site's mathematics

Repository `SITES\yang-mass-gap`, HEAD 0e90ef7. Of the five pages read, only `where-when-what-geometry.html` carries a byline ("Written by Chris", line 292). The git author of the last three commits touching these pages is "Chris Bergstrom"; the pages themselves name no writer.

### 4.1 `docs\three-objects\01-objects-framework.html` (Section 9.1, "The three objects"). [SITE PAGE, no byline; line 392: "Part IV · 28 · Published draft Source files at d60a87e"; line 393: "Section 9 · Research edition · December 2026"]

Lines 324 to 328:
> The earlier catalogue listed three spatial directions, time and seven internal roles. Its plus signs specified neither a product nor a common metric. At every event, Section 4 puts a matter profile on the linked space
>
> X = (SU(2)_spin × SU(3)_colour × U(1)_electric) / H.
>
> Two linked returns generate H. One combines spin with colour, the other colour with an electric turn. This gives 3 + 8 + 1 = 12 internal directions. Flavour uses independent copies and their mixing. Inertia concerns the response of the whole. Gravitational and electric coupling require response laws. The model adds no coordinates for these four roles.

Line 338: "On the combined colour and electric circuit the partners have consecutive integer turns m and m + 1."

### 4.2 `docs\three-objects\02-object-geometry.html` (Section 9.2, "Geometry of the complete wave"). [SITE PAGE, no byline; line 445: "Part IV · 29 · Published draft Source files at d60a87e"]

Line 300 (subtitle): "Fit a quark and a lepton on the same linked space. What became of the seven earlier spaces?" Line 303: "The earlier construction gave every attribute a space of its own. The particle reconstruction puts three of those attributes in one wave problem."

Lines 309 and 311 ("What the original nine terms counted"):
> 𝒢 = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E
>
> Read the plus signs as a list. The first two entries give the place and time of an event. Each remaining entry describes a possible carrier, the set of points on which a wave is defined.

Lines 314 to 322 (table):
> Attribute | Earlier carrier and wave | Role in the reconstruction
> Charge K_Q | Interval [0, L_Q], two real components held at zero at both ends. Their oriented rotation carried the sign. | An electric circle carries the signed integer weight n. The colour return constrains n.
> Spin K_S | SU(2) ≃ S³, one complex value with a prescribed phase along a circle in S³. The round spectrum used odd degrees ℓ and eigenvalues ℓ(ℓ + 2). | SU(2) still describes physical rotations. The right spin row now enters a joint return. A spinor changes sign at 2π and returns at 4π.
> Colour K_C | One real value on a marked circle, reversing sign on a lap. The allowed harmonics were half integers. | SU(3) has eight directions. Its centre links colour to both other factors. A single marked circle cannot supply all eight derivatives.
> Flavour K_F | A real wave on [0, L_F] with fixed ends, like the charge interval with one component. | Independent copies at the same charge can mix. Their mass eigenvectors and the weak transition between bases distinguish flavours.
> Inertia K_I | A periodic real wave of zero mean on an oriented circle, with frequencies n v_I/a_I for positive n. | For a closed massive whole use m = E_rest/C², including binding once. A separate oscillator would need an independently measurable contribution.
> Gravity K_G | A periodic, real, zero-mean wave on a receiver circle. A supplied tide 𝒯 changes its squared frequencies by the positive factor F_G = 1 + λ_G eᵀ𝒯e along a chosen unit direction e. | A tidal response is a possible extra measurement. Free fall and the external source still require their own laws.
> Electric response K_E | Another real, zero-mean receiver circle with periodic modes of frequency n c_E/R_E. | The electric current acts on charged states. Testing an additional response requires independent calibration of the charge and coupling. A neutral body can still polarize.

Line 326:
> Adding the old carrier dimensions gives four external and nine internal. The seven waves took seven real values and one complex value in total. The earlier count of 26 combined four external coordinates with 22 real values. Neither count defines a common metric. In particular, the old list supplied no rule for identifying points in different spaces.

Lines 338 to 343:
> Use a spin matrix S, a colour matrix U and an electric angle θ at each event. Begin with the product G and identify g with gh for each h in the finite group H. With ζ = exp(2πi/3), the two generating returns are
>
> G/H = (SU(2)_spin × SU(3)_colour × U(1)_charge)/H
>
> h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1) h₂ = (I₂, ζI₃, ζ), H = ⟨h₁, h₂⟩.
>
> The returns commute and each has order three. Spin records the power of h₁ and the electric angle records the power of h₂, giving nine distinct endpoints on the covering group for one point of G/H. This finite identification leaves 3 + 8 + 1 = 12 internal directions. Only four independent generators commute simultaneously. Counting commuting angles alone would miss most derivatives.

Line 351:
> Checking the generators suffices for their products. A trip involving spin and charge alone can end at h₁h₂⁻¹. A trip involving all three factors can end at h₁h₂. Repeating either trip adds no coordinate. A return in space says nothing yet about a common period in time.

Lines 373 and 375 (leptons):
> Y = SU(3) ∖ (G/H) ≃ (SU(2)/⟨diag(ζ, ζ⁻¹)⟩) × (U(1)/⟨ζ⟩).
>
> These four internal directions differ from the four coordinates of spacetime.

Line 398: "For a scalar product metric with equal reference radii R and generators normalized by 2 tr(T_aT_b) = δ_ab, keep the full derivative before taking its norm."

Lines 409 and 412 to 415:
> Project the free scalar field Φ(x,y,z,ct,ξ) onto an internal harmonic at each spacetime event. Its coefficient is a field on M^3,1.
> ...
> Set c = C, s = ct and X = (x,y,z,ct). Let x = (x,y,z). ... For a reference length R, write A = R²Δ_ξ for the dimensionless form of the nonnegative internal Laplacian. Take a complete real orthonormal family u_j(ξ) on G/H with measure dμ. Use Au_j = λ_ju_j in the fixed free scalar equation of §8.16. ...
> [∂_s² − ∂_x² − ∂_y² − ∂_z² + (v/(cR))² A] Φ(X,ξ) = 0
> φ_j(X) = ∫ u_j(ξ) Φ(X,ξ) dμ(ξ)
> [∂_s² − ∇² + (ω_j/c)²] φ_j(X) = 0,   ω_j² = v²λ_j/R².

Line 428:
> Write the same event as (T, x) in ℝ × ℝ³ when using a common reference clock T. An internal tangent projects to zero displacement there. Each observer measures time and distance with a clock rate f and rulers h. ... The projection fixes no angle between spaces.

Line 434: "For smooth positive definite h the static metric −C²f² dT² + h has one time direction and R_00 = C²f Δ_hf. Its purely spatial curvature is that of h."

### 4.3 `docs\yang-mills-bridge\dimensions.html` (8.9, "What information does the wave carry?"). [SITE PAGE, no byline; line 238 ends "Research draft · 13 December 2026"]

Line 206: "Rotate a spin-½ wave about the three laboratory axes. Each rotation acts on the same two complex amplitudes. Change the colour frame and eight independent generators act on three complex amplitudes."

Line 207: "Following Article 1.1 and Article 2.6, equations (9)–(11), we count real coordinates of the internal space above each event. The finite identifications in Article 4.1 preserve this count." (The site's navigation lists "1.1 Where, when and what", `where-when-what-geometry.html` line 99.)

Lines 209 to 214 (table, caption "Coordinates and amplitudes for the selected quark harmonics"):
> Factor | Real directions | Complex amplitudes
> Charge U(1) | 1 phase angle | 1 per winding
> Spin SU(2) | 3 rotations | 2 per fixed right index
> Colour SU(3) | 2 diagonal and 6 mixing | 3 in a triplet

Line 217:
> We count 1 + 3 + 8 = 12 internal directions. The event is X = (x, y, z, ct), with the last coordinate measured in length units. Here 13D means the twelve internal coordinates and one time coordinate at a fixed spatial point. Restoring all three spatial coordinates gives 16 arguments for the wave, with spacetime itself still four-dimensional.

Line 220: "Write the wave as Φ(X, ξ), where ξ = (θ, S, U) labels charge, spin and colour. The spatial triple x = (x, y, z) alone picks out a place. ... At fixed x the 13 arguments left are a time and a point in the internal geometry."

Lines 228 to 230:
> Take the orthogonal product metric of Article 4.3, section 2. Normalize spin and colour generators by 2 tr(T_iT_j) = δ_ij. Let R_E, R_S and R_C be lengths per generator radian. For an allowed scalar harmonic of electric winding n = 3q_el/e, spin j and colour labels (a,b), the positive internal Laplacian has eigenvalue
> κ² = n²/R_E² + j(j + 1)/R_S² + C(a,b)/R_C²
> C(a,b) = (a² + ab + b² + 3a + 3b)/3.

### 4.4 `docs\yang-mills-bridge\index.html` (8.0, "Can a standing wave explain the mass gap?"). [SITE PAGE, no byline; footer "Research draft · 13 Dece…" (line 337)]

Line 260: "Write each event as X = (x, y, z, ct). We multiply the clock reading by the speed of light so we can mark all four axes in metres."

Line 265:
> Our geometry supplies one charge direction, three spin directions and eight colour directions. A spin doublet uses two complex amplitudes. At one fixed place, twelve internal coordinates plus time give the thirteen arguments we sometimes call “13D”. Restoring the three ordinary spatial coordinates gives sixteen. The wavefunction tells us the values at those arguments throughout the past and future.

Line 268: "Counting coordinates cannot decide that question." Line 275: "Take the electrically neutral waves of our free wave law on the fixed symmetric internal geometry."

### 4.5 `docs\where-when-what-geometry\where-when-what-geometry.html`, its mathematics after the byline

The byline "Written by Chris" stands at line 292. After it come "Appendix 0: The Logical Chain" (line 294), Appendix A, B ("To be written.", line 351) and C (the Lean). The section "The Math" before the byline is wrapped in the HTML comment `<!--added-->` (line 288). The page does not say who wrote the appendices. [SITE PAGE; the appendices' writer is not named on the page]

Line 298: "D02.LC-2.2 (Event-Attached Compact Fibres): Instead of adding walkable spatial dimensions, attach compact internal spaces ("what" fibres) to spacetime events so internal configurations and their rates of change live alongside "where and when."" (the same wording as his paste E72).

Lean, file D02_LC2_2_EventFibres.lean as shown on the page, lines 440 to 450 and 472 to 473:
> /-! D02.LC-2.2 · Event-attached compact fibres.
> The model uses a product bundle. The base projection records spacetime.
> A vertical update changes the internal coordinate at a fixed event.
> Compactness of the fibres follows from the supplied internal topology. -/
> ...
> abbrev Event := ℝ × (Fin 3 → ℝ)
>
> def fibre (K : Type*) (e : Event) : Set (Event × K) := {p | p.1 = e}
> ...
> /-- n circle coordinates at the same event, including n = 1, 2 and 8. -/
> theorem compact_torus (n : ℕ) {L : ℝ} (hL : 0 < L) (e : Event) :

Lean, D02_LC2_4_Channels.lean, lines 624 to 637:
> abbrev Channels := EuclideanSpace ℝ (Fin 3)
>
> def charge (a : ℝ) : Channels := EuclideanSpace.single 0 a
> def spin (a : ℝ) : Channels := EuclideanSpace.single 1 a
> def colour (a : ℝ) : Channels := EuclideanSpace.single 2 a
>
> theorem orthogonal (q s c : ℝ) :
> inner ℝ (charge q) (spin s) = 0 ∧
> inner ℝ (charge q) (colour c) = 0 ∧
> inner ℝ (spin s) (colour c) = 0 := by
> ...
> theorem decomposition (x : Channels) :
> x = charge (x 0) + spin (x 1) + colour (x 2) := by

Lean, D02_LC2_5_WhatStructured.lean, lines 703 to 705 and 713 to 714:
> Each of three named channels carries one candidate internal mode. Their
> circumferences can differ. The fibre is the product of their compact loops.
> The orthogonal coordinates are a representation of three scalar strengths.
> ...
> abbrev Modes := Fin 3 → Mode
> abbrev Internal (m : Modes) := (j : Fin 3) → AddCircle (m j).length

### 4.6 Found by `git grep` only (pages not read)

- `docs\particle-reconstruction\Particle-Reconstruction.html` line 268: "The generators commute and give nine distinct translations acting freely on the right. The quotient G/H is smooth, connected and compact, of dimension 3 + 8 + 1 = 12. Left translations survive because they commute with the identifications."
- `docs\three-objects\Internal-Spaces-Map.html` line 263: "The proton and Δ⁺ contain the same three quarks. Each quark uses the same twelve internal coordinates in both particles."
- Other files that `git grep` lists for "12 internal|twelve internal|16 arguments|sixteen|no coordinates for these|3 + 8 + 1|1 + 3 + 8" (not read): cosmology\Big-Bang-and-Visibility.html; dark-matter-abundance; dark-matter-sits-still; particle-reconstruction\Bosons-and-the-Higgs.html, Lepton-Frequencies-and-Lengths.html, Standard-Model-Reconstruction.html; reconstructing-a-quark; spin-and-the-weak-interaction; the-geometry-inside-a-particle; three-objects\Standing-Waves.html, index.html, sources.html; what-a-photon-is; what-is-a-photon; yang-mills-bridge\earlier-guide.html, length-to-mass.html and its references copies; references\quark-articles-review.

### 4.7 What the site says of flavour, inertia, gravitational coupling and charge coupling (collected)

- 01-objects-framework.html line 328: "Flavour uses independent copies and their mixing. Inertia concerns the response of the whole. Gravitational and electric coupling require response laws. The model adds no coordinates for these four roles."
- 02-object-geometry.html lines 319 to 322, the column "Role in the reconstruction" (quoted in 4.2).
- where-when-what-geometry.html lines 281 and 282, in the passage he says "was largely written by Gemini" (H12).

---

## 5. The conflict, stated exactly

Object file = `OBJECT_GEOMETRY_v0.3_candidate.md`. Site = the four pages of 4.1 to 4.4 (no byline).

| Attribute | Object file: space; dimension (line) | Site: space or factor; dimension (file, line) |
|---|---|---|
| Electric charge | K_Q, "the interval [0, L_Q]"; 1; values "2 real" (34, 162) | "Charge U(1) \| 1 phase angle" (dimensions 212); "one charge direction" (index 265); factor U(1)_electric of "X = (SU(2)_spin × SU(3)_colour × U(1)_electric) / H" (01 326); "An electric circle carries the signed integer weight n." (02 316) |
| Spin | K_S, "SU(2) ≃ S³"; 3; values "1 complex" (35, 200) | "Spin SU(2) \| 3 rotations" (dimensions 213); "three spin directions" (index 265); factor SU(2)_spin (01 326) |
| Colour | K_C, "a marked circle"; 1; values "1 real" (36, 229) | "Colour SU(3) \| 2 diagonal and 6 mixing" (dimensions 214); "eight colour directions" (index 265); "SU(3) has eight directions. ... A single marked circle cannot supply all eight derivatives." (02 318) |
| Flavour | K_F, "the interval [0, L_F]"; 1; values "1 real" (37, 256) | no space; "Flavour uses independent copies and their mixing." ... "The model adds no coordinates for these four roles." (01 328) |
| Inertia | K_I, "a circle"; 1; values "1 real" (38, 284) | no space; "Inertia concerns the response of the whole." (01 328) |
| Gravitational coupling | K_G, "a receiver circle"; 1; values "1 real" (39, 310) | no space; "Gravitational and electric coupling require response laws." (01 328) |
| Charge coupling | K_E, "a receiver circle"; 1; values "1 real" (40, 335) | no space; the same sentence (01 328) |
| Outside | M³ = ℝ³, 3; M¹ = ℝ, 1 (32, 33) | "The event is X = (x, y, z, ct)" ... "spacetime itself still four-dimensional" (dimensions 217) |
| Inside, total | "13 (4 outside, 9 inside)" (41) | "We count 1 + 3 + 8 = 12 internal directions." (dimensions 217); "This gives 3 + 8 + 1 = 12 internal directions." (01 328) |
| Arguments of the wave | "13 is a count of the terms' dimensions, not the dimension of one space" (43) | "Restoring all three spatial coordinates gives 16 arguments for the wave" (dimensions 217); "Restoring the three ordinary spatial coordinates gives sixteen." (index 265) |
| What "13" names | 4 outside + 9 inside (41) | "Here 13D means the twelve internal coordinates and one time coordinate at a fixed spatial point." (dimensions 217) |
| How the terms are joined | "It claims no product of spaces, no shared metric and no coupling." (25) | "(SU(2)_spin × SU(3)_colour × U(1)_charge)/H", H = ⟨h₁, h₂⟩ (02 340 to 341); "Take the orthogonal product metric of Article 4.3, section 2." (dimensions 228) |

The site's own account of the object file's count, 02-object-geometry.html line 326: "Adding the old carrier dimensions gives four external and nine internal."

**Counts inside the site itself** (for the lead's information; no judgement):

| Source on the site | Internal directions stated |
|---|---|
| where-when-what-geometry.html, prose ("Written by Chris"), lines 131, 217 to 219 | "one dimension, (the ferris wheel), two dimensions (a doughnut), and eight dimensions"; Ride 1 "1D", Ride 2 "2D", Ride 3 "8D" (Ride 1 named "like charge winding"; Rides 2 and 3 not named to an attribute) |
| where-when-what-geometry.html, Lean appendix after the byline, lines 703 to 714 | three channels (charge, spin, colour); `Internal m := (j : Fin 3) → AddCircle (m j).length`, "The fibre is the product of their compact loops." |
| the four technical pages (4.1 to 4.4) | 1 + 3 + 8 = 12 |

**Counts in his messages** (from section 2): "around 37 attributes" (E4), "37 attributes" (E9); seven attributes needing an internal space (E21); "I think there are 9" internal spaces (E54); "13D geometry" and "26D geometry" (E49); "we lost 13 dimensions" (E48); "16 D" (E74, E75, E76); three internal spaces as Section 2's articles (E70); "if we have 26 dimensions" (E32).

---

## 6. What no file states

Places looked in for every item: the object file (whole Layer 1, every Layer 2 block, Layer 3 rows M3, time and no single space, "The author's words", "Differences", "What this object does not define", the 26D comparison); PRINCIPLES_DRAFT_v0.7_candidate.md lines 1 to 60; the registry; the five site pages (and `git grep` over the repository for the terms named); the two message folders by `grep` for "m3,1", "internal space", "internal dimension", "dimensions for each term", "orthog", "separate", "tilt", "dot product", "fibre|fiber|attached|compact", "topolog|signature", counts of D and dimensions.

1. **The topology, the smooth structure and the orientation of M3.** NOT FOUND as a statement. The object file says so itself: GEO-M3-1 (line 102) "Its topology, smooth structure and orientation are not stated on file"; rows M3-b, M3-c, M3-d (lines 436 to 438) NOT FIXED, the topology "on file only as the stand-ins ℝ³ (CB-0, draft) and `Fin 3 → ℝ`", the smooth structure "Lean's derivatives use ℝ's standard structure, not stated as physics", the orientation "no statement on file". The site writes the event as "(T, x) in ℝ × ℝ³" (02 line 428) and its Lean appendix as `Event := ℝ × (Fin 3 → ℝ)` (where-when-what line 448), with no statement of topology, smooth structure or orientation. No message of his found on any of the three.

2. **The signature of M3,1 beyond one event.** NOT FOUND beyond the class of arrangements that do not change in time. On that class: object file row 1-b (line 455), central result 14 "gives ĝ = −C²f²dT² + h with h positive definite, so one time direction and three distance directions wherever f > 0"; the site, 02 line 434, "For smooth positive definite h the static metric −C²f² dT² + h has one time direction". Beyond it, row 1-b: "not yet understood what fixes it"; GEO-T-3 (line 133): "That A1 carries a signature beyond one event is stated nowhere". His E40 (msg_988), to "Does A1's M3,1 include its light-cone metric at each place?", answers in terms of the causal boundary, with no signature.

3. **How an internal space is attached at each event.** FOUND IN PART. The object file: K_{a,x} = π_a⁻¹(x) and Dπ_a(v) = 0 (lines 50, 359), labelled UNTRACED as physics (GEO-P01); the space on which π_a is defined, and whether the attachment is a product, are not written in the parts read ("+" "claims no product of spaces", line 25). The site: a product in the Lean appendix of the "Written by Chris" page, "The model uses a product bundle." and `def fibre (K : Type*) (e : Event) : Set (Event × K) := {p | p.1 = e}` (lines 441, 450); on 01 line 324, "At every event, Section 4 puts a matter profile on the linked space"; on 02 line 428, "An internal tangent projects to zero displacement there." His words: "the internal spaces are fixed on a point on m3,1" (E66); "ferris wheels attached to our standard space time geometry" (H4). NOT FOUND: a statement of the attachment for flavour, inertia and the two couplings on the site; a statement in the object file of what π_a maps from.

4. **Whether the internal spaces are the same at every event.** NOT FOUND as a stated premise. Object file line 427: "Item 7 of the internal list ("the same everywhere?") is not stated for any internal space on file: no file says whether a Form's constants vary with the event x"; row X-m (line 629) NOT FIXED, "only F_G depends on x on file (GEO-G-1)"; GEO-G-1 (line 312): "This is the one internal metric on file that depends on the place in M^{3,1}." The site writes its free equation with one A, v and R for every X (02 lines 412 to 413) and speaks of "the fixed symmetric internal geometry" (index line 275); neither page states it as a premise about every event.

5. **Any metric or distance between points of two different spaces.** NOT FOUND in the object file: "+" claims "no shared metric" (line 25); X-e, "the comparison between spaces, dot product C", NOT FIXED (line 621); GEO-X-17 MISSING (line 387); GEO-X-9 "'orthogonal' has no metric to be defined in" (line 371). FOUND IN PART on the site, for spin, colour and charge only: "Take the orthogonal product metric of Article 4.3, section 2." (dimensions line 228, the cited Article 4.3 not read) and "For a scalar product metric with equal reference radii R" (02 line 398). Between an internal space and M3,1, the site: "The projection fixes no angle between spaces." (02 line 428). The site's Lean `Channels := EuclideanSpace ℝ (Fin 3)` gives an inner product on three channel strengths, not on points of the spaces (lines 624 to 633, 705: "The orthogonal coordinates are a representation of three scalar strengths."). For flavour, inertia and the two couplings: none anywhere. His words name a "higher dimensional dot product" (E56) and "tilt" (E2, E11, E21, E49) with no formula.

6. **The dimension of the flavour, inertia, gravitational-coupling and charge-coupling spaces on the site.** NOT FOUND, because the site names no such spaces: "The model adds no coordinates for these four roles." (01 line 328). The site gives these four only as "Earlier carrier" entries (02 lines 319 to 322) and the "old carrier dimensions" of line 326.

7. **Which closed paths go round more than one internal space at once.** NOT FOUND in the object file: "the joint domain of the seven" is under "Not defined here" (line 420); the turn is "PROSE ONLY for C, F, I, G, E" (GEO-X-15, line 383); the trip domain is held by TRIP-DOMAIN in `AXIOM_STANDING_WAVES_v0.5.md` (not read). FOUND IN PART on the site, for spin, colour and charge: "Two linked returns generate H. One combines spin with colour, the other colour with an electric turn." (01 line 328); "A trip involving spin and charge alone can end at h₁h₂⁻¹. A trip involving all three factors can end at h₁h₂." (02 line 351); "On the combined colour and electric circuit" (01 line 338). For flavour, inertia and the two couplings: none anywhere. His words on a wave carried across spaces: E31 (msg_865) and E61 (msg_1512), in prose.

---

## 7. What I did not read

- **Object file:** lines 471 to 610 (the Layer 3 tables for the seven internal spaces; their one-line summaries at the ends of the Layer 2 blocks were read), lines 820 to 1235 (the rest of the 26D section, the premise table, the change logs, the errata section). The sources its lines 1 and 9 name (IIG, ORTH, GEO-page, SECONDARY_AXIOMS, ANCHORS, AXIOM_STANDING_WAVES_v0.5.md, SELECTORS, DIMENSIONS_AUDIT) were not opened.
- **PRINCIPLES_DRAFT_v0.7_candidate.md:** lines 61 to 407 (beyond the axioms table and its footnotes), except lines seen in one `grep` for "A1|A2".
- **Site:** read whole: the five pages named in the brief (the Lean appendix of where-when-what-geometry.html only in the parts quoted: lines 294 to 312, 437 to 500, 611 to 730). Not read: the pages listed in 4.6, among them `the-geometry-inside-a-particle.html` (the page his article links to as "the section on the internal spaces", line 234; only grepped), and the articles the technical pages cite (Article 1.1's equations as cited, Article 2.6, 4.1, 4.3, §8.16).
- **Messages:** read whole: msg_20, 23, 24, 25, 26, 29, 32, 44, 88, 104, 106, 107, 108, 114, 116, 126, 141, 142, 484, 490, 662 (first 1,600 bytes), 664 (first 1,600 bytes), 683, 686, 693, 699, 713, 843, 851, 865, 871, 878, 885 to 888, 893, 919, 968, 988, 990, 1007, 1053, 1054, 1064, 1067, 1068, 1069 to 1071, 1072, 1085, 1086, 1105 to 1106, 1107 to 1108, 1109 (first part), 1223, 1444 to 1445, 1446, 1483, 1503, 1512, 1870, 1871, 1872, 1886, 1912, 1918, 1935, 2054, 2087, 2088, 2149, 2150, 2151 to 2154, 2156 to 2158 (msg_2155 not opened); in part: msg_28, 31, 165, 357, 660, 700, 1326, 1381, 1506, 1520, 1700, 1791, 1868, 1913, 2135. All other messages were seen only as the single lines that `grep` returned. The searches for "26" and "13" alone matched dates in nearly every file and were replaced by searches for "26D", "13D", "16 D", "N dimension" and similar. No message named msg_1070, msg_1071 or msg_1445 stands alone: they are inside `msg_1069_to_1071_...` and `msg_1444_1445_...`.
- **Not opened at all:** any file in a Downloads folder (messages E70, E72, E73 name some), any file with "password" in its name, the October sources the object file quotes (W-0028, W-0265, W-0490, RL-147, RL-794; section 2c).
