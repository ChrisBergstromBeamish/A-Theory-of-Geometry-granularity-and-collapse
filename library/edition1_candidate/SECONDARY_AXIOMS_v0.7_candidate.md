Core: [PRINCIPLES_DRAFT_v0.7_candidate.md](PRINCIPLES_DRAFT_v0.7_candidate.md) (with [A3_AND_P0_v0.7_candidate.md](A3_AND_P0_v0.7_candidate.md), the one holder of A3's text, and [V05_CHANGES_PENDING.md](V05_CHANGES_PENDING.md)) · Anchors: [ANCHORS_v0.2.md](ANCHORS_v0.2.md) (v0.1 kept) · This file's earlier versions, each kept as it was: [v0.6](SECONDARY_AXIOMS_v0.6.md), [v0.5](SECONDARY_AXIOMS_v0.5.md), [v0.4](SECONDARY_AXIOMS_v0.4.md), [v0.3](SECONDARY_AXIOMS_v0.3.md), [v0.2](SECONDARY_AXIOMS_v0.2.md), [v0.1](SECONDARY_AXIOMS_v0.1.md) · Alerts: [SEC1_ALERT.md](SEC1_ALERT.md)
Third level, retired constructs (low-level library functions, kept out of every explanation): [RETIRED_CONSTRUCTS_v0.1.md](RETIRED_CONSTRUCTS_v0.1.md) · Draft-line replacements: [N9_REPLACEMENTS.md](N9_REPLACEMENTS.md)

# Secondary axioms, v0.7, candidate (4 December 2026)

**Status: CANDIDATE (4 December 2026).** A candidate for version 0.7 of the axioms' source, in its own folder beside version 0.6; not the source of truth until the author says so (the edition's `FOR_THE_AUTHOR.md`). On his yes it becomes `SECONDARY_AXIOMS_v0.7.md`. The links to the other files of the folder of the axioms (`V05_CHANGES_PENDING.md`, `ANCHORS_v0.2.md`, the earlier versions, `SEC1_ALERT.md`) are written for that folder.

**What changed from v0.6** (the candidate edition of 4 December 2026; each change, its old text and its new text, is in the edition's `CHANGES.md`). On the author's word: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to the session's question 5, whose part (b) the session recorded beside his message as: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words); and the condition in his own message, which quotes the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". Each new text is the general form as the published axioms page, version 0.4, carries it, with the page's links to the Lean.
- **SA-6.** Its heading says "read at the observer's own place" for "read at one place", as the page's heading does since the change to its general form. Its line "Consequence, not a premise." takes the page's general form in place of light's speeds near one body: in A's units, h(v, v) = C²f², the speed C f/√(h(u, u)) along the grid direction u, on the rulers of R13 C f/Γ along the motion and C f across it, and the paths of light. Lean: `light_path` (General/FieldEquations.lean; Document 6, 6.5) and `bridge_between_two_places_at_rest` (General/Scale.lean; Document 6, 6.3). No Lean statement states the speeds themselves: they are algebra on SA-6, a definition, with the rulers (the review of the pages of 3 December, HELD-3).
- **EP-1.** In its item 2, the three lines that went from the rulers of one body to light's speed near one body (C(1 − L/r), and zero at r = L) are replaced by the page's general form: the speed in A's units along the grid direction u, where it is C in A's units, and the paths. Lean: `light_path`. Its Lean line is kept as v0.6 wrote it.
- **EP-2.** In its item 2, the line "OB-6 gives dτ_r/dt = f(r) = √(1 − L/r) < 1" is replaced by the page's general form: f(x) = exp(−I) along a path out to infinite distance, below 1 exactly where I > 0, and below 1 along a path where the acceleration that holds an observer on a platform, taken along the path, is positive. Lean: `clock_eq_exp_neg_fdr_integral_path` and `clock_compare_one_iff_fdr_integral` (AnyClock.lean; Document 6 calls both in 6.1 (iv)), and `clock_lt_one_of_g_pos` (AnyClock.lean; a general statement, not among the Lean statements Document 6 lists; the edition's `CHANGES.md` says why the entry is applied with it). Its first two lines ("a place r near a body") and its Lean line are kept as v0.6 wrote them. **Decided by the author's msg_1236 5 (b); Lean: `clock_eq_exp_neg_fdr_integral_path`, `clock_compare_one_iff_fdr_integral`, `clock_lt_one_of_g_pos`; check: REV-7, REV-PAGES HELD-5** (marked by AXIOMS-B2, 6 December 2026; the mark is also under the changed line).
- **The header line** names the candidate core files and adds v0.6 to the earlier versions.

**Held, unchanged:** SA-4 (it waits for the author's word: `FOR_THE_AUTHOR.md`). AN-5 is held in `ANCHORS_v0.2.md`, not in this file. In the text carried from the page, R12, R13 and R14 are the page's names for central results 12, 13 and 14 of the principles draft, and law (F) is the law that G3's paragraph "Light" names there.

**What changed from v0.5** (3 December 2026; `SECONDARY_AXIOMS_v0.5.md` is kept as it was). On the author's word: The author (msg_1236, 3 December 2026): "4,5,6,8: yes". Item 5 is the session's question recorded in the note under msg_1236 (`GR-Dec 3\chris_words\`); its parts (a) and (c) apply here. (a): the entries 10 to 17 of `GR-Dec 3\project\AXIOMS_V05_SOURCE_PATCH.md` (FD, (L), SA-5, EP-4, the words of EP-5, EP-6, EP-7, EP-9), each "text now" found exactly once and replaced by its new text. (c): in EP-10, item 2 and the first line of item 3, its mathematics at an order, are replaced by the exact statement (LAW_DERIVATION, D0-K). The header links name the v0.6 core files. Held, unchanged: SA-4, SA-6, EP-1 and EP-2 (part (b): applied when Document 6's Lean proves their general forms). Nothing else changed. The same round wrote `PRINCIPLES_DRAFT_v0.6.md` and `A3_AND_P0_v0.6.md`; the manifest is `README.md`; the program that applied the changes, with this text, is `GR-Dec 3\project\axioms_v0.6_apply\`.

**What changed from v0.4** (the correction round CO-7, 2 December 2026; v0.4 is kept as it was, `SECONDARY_AXIOMS_v0.4.md`). The author's words, word for word, from the archive (`...\wp10_gr\chris_words_2026-11-12\`):
- msg_1107, to items 1 to 16 of the one list at the stop (`STOP_LIST_FOR_THE_AUTHOR_v1.0.md`): "I'm happy to adopt all 16 items above." Item 7 is this file's line on the spectral condition.
- msg_1108, to items 17 to 32 of that list ("applied unless you say no"): "Let's do all these as well." Item 28 is this file's ALPHA-g line and its line on the trip phase; item 30 is the holders.
- msg_1101, to the question "Who holds the premise that joins the collapse's odds to the forces' odds (REGION-ACTION). Recommended: the secondary axioms' list, until it is derived.": "yes to all four recommendations and your interpretation as everything that happens."
- msg_1047, to the standing-wave axiom's wording (the trip phase is a part of it): "yes".

Every change is a row. Kinds: HOME, MOVED, POINTER, PREMISE RESTATED, LABEL, WORD, LAYOUT, NEW RESULT, CROSS-REFERENCE.

| No. | Where | Kind | Old text, in short | New text, in short | Source |
|---|---|---|---|---|---|
| 1 | Title and this section | LAYOUT | "# Secondary axioms, v0.4 (1 December 2026)" | "# Secondary axioms, v0.5 (2 December 2026)", and this section "What changed from v0.4", with the author's words for each change | task CO-7, section 5, SMALL item 1 |
| 2 | Header line 1, the list of versions | CROSS-REFERENCE | "Core: `PRINCIPLES_DRAFT_v0.4.md` ... Anchors: `ANCHORS_v0.1.md`" | "Core: `PRINCIPLES_DRAFT_v0.5.md` ... Anchors: `ANCHORS_v0.2.md` (v0.1 kept)", and the links to this file's versions v0.4 to v0.1, each kept as it was | task CO-7, section 5, SMALL item 1 ("the header's list of versions"); section 2 (AN-1 and AN-2 in `ANCHORS_v0.2.md`) |
| 3 | Part 6, the line on the spectral condition (v0.4 line 958) | PREMISE RESTATED | "**The spectral condition c∣k∣ ≤ ω (GR2; the retired term of msg_988).** Not used. MIN-1's bound is to be restated through the causal boundary (light-cone plan, family A). The burden is on it." | CO-3's text B-1, word for word: "**General relativity's local clause: every mode and every body in every local frame satisfies ω² ≥ c²\|k\|², and none is beyond (GR2′; ...)** Not used: no step rests on it." MIN-1's bound restated through the causal boundary (CO-1); it rests on MIN-1's own premise CB-INSIDE (`Packet.ReadInside`), UNTRACED for a physical packet, exactly the earlier \|k_j\| ≤ ω_j/c for c > 0 (`readInside_iff`); the burden on the universal form; deciding: an indexed mode timed and its wavelength measured on independently registered rulers; HOR | STOP item 7 (msg_1107); CO-3, B-1 |
| 4 | Part 3, red-flag word "light cone", its conventional meaning (v0.4 line 574) | CROSS-REFERENCE | "Its spectral form is c∣k∣ ≤ ω (GR2)." | "Its spectral form is c∣k∣ ≤ ω (GR2′)." Nothing else in the entry changed | CO-3, B-1, "Also seen in the same file": "If B-1 is accepted, the correction round may write "GR2′" there; nothing else is proposed." (B-1 accepted: STOP item 7, msg_1107) |
| 5 | Part 6, GR1 (equal fall), its "Deciding" line (v0.4 line 956) | WORD | "Deciding: ALPHA-g 2023 (on file, about 20%); ..." | CO-6's text (f.3), word for word: "Deciding: ALPHA-g 2023 (named, not on disk; the fall of antihydrogen, to about 20%); a differential release in a measured varying tide (cG_tide); a rotated held receiver, 1 + λ_Gχ/2." Changed: where the observation is (`ANCHORS_v0.1.md`, AN-9: "Named, not on disk"). Not changed: that it is named as deciding, or that the burden is on GR1 (λ_G = 0) | STOP item 28 (msg_1108); CO-6, (f.3) |
| 6 | Part 6, the line on the trip phase (v0.4 line 966) | LABEL; POINTER | "**... (TRIP-PHASE).** Not derived: TRIP-PHASE is not implied by the other premises (`tripPhase_not_implied`). G1, G2, CONFINE-1, result 8 and MIN-1 rest on it (gap 4)." | CO-6's text (f.4), word for word: the line leaves Part 6's list and stands there as a pointer: "**... (TRIP-PHASE).** Now a part of the standing-wave axiom (AXIOM, msg_1047; `AXIOM_STANDING_WAVES_v0.5.md`). It is not implied by the other premises (`tripPhase_not_implied`), which is why it is an axiom. G1, G2, CONFINE-1, result 8 and MIN-1 rest on it." The label goes from "Not derived" to AXIOM; "(gap 4)" is not in the new text | STOP item 28 (msg_1108: "the line on the trip phase moves from "not derived" to "part of the standing-wave axiom""); CO-6, (f.4); msg_1047 |
| 7 | Part 5, EP-11, item 3 ("Scope"), after the line on P-AA-SAMPLE | HOME | (none: v0.4 has no entry for REGION-ACTION) | "**REGION-ACTION, a named premise beside P-AA-SAMPLE (UNTRACED). This file is its home**": its statement and math as `OddsJoin.lean` gives them (`RegionAction`: 0 < c and action(b_i) = c · vol_i, vol_i = V · p_i · w_i); the label UNTRACED; what is not yet understood, quoted from the Lean ("its derivation from the Geometry is not yet understood"); what rests on it (the odds' join, `c3_odds_eq_f1_odds_iff`; `filtered_odds`, `filtered_centre`, `region_odds`, `region_odds_flat`; MOMENTUM-1's FILTER-ODDS); on it P-AA-SAMPLE is a theorem (`sampling_of_region_action`); held as a named premise, not as a secondary axiom. WRITTEN HERE from `OddsJoin.lean` (lines 6 to 64, 88 to 91, 146 to 177), `WHO_HOLDS_WHAT_v0.1.md` (rows 8, Q3, section 7) and `MOMENTUM-1\RESULT.md` (FILTER-ODDS) | STOP item 30 (msg_1108); msg_1101; WHW section 7, Q3 (answer (c)); task CO-7, section 2 |

**(a) Weaker than before (rule 9, in so many words).**
- **Row 3, "Not used"** (STOP item 7; the stop list's Part 3, item 3). What is weakened: the claim that our work does not use the condition c|k| ≤ ω at all. Where: Part 6, the line now headed GR2′. Why: the minimum step's bound in space rests on an equivalent premise of its own, CB-INSIDE (UNTRACED), and the Lean shows that the bound in space fails without it (`ms26_needs_inside`); the bound in time does not need it (`pure_time`). "Not used" is kept for general relativity's universal form only. The requirement on general relativity is not softened: the burden stays on the universal form, and the deciding observation is named.
- **Row 5, ALPHA-g 2023** (STOP item 28). What is weakened: v0.4 said the deciding observation was "on file"; it is named, not on disk (`ANCHORS_v0.1.md`, AN-9; the Geometry file's row G-d). It stays named as deciding, and the burden stays on GR1 (λ_G = 0).

**(b) Stronger than before.**
- **Row 6, TRIP-PHASE** (STOP item 28; msg_1047): from "Not derived" to a part of the standing-wave axiom (AXIOM). v0.4's "(gap 4)" is not in CO-6's text.
- **Row 7, REGION-ACTION:** a named premise with its home here; on it (UNTRACED) and the three chance premises (UNTRACED), P-AA-SAMPLE is a theorem (`sampling_of_region_action`). The line on P-AA-SAMPLE above it is unchanged; it is still "not yet linked to an axiom", since REGION-ACTION is UNTRACED.

**(c) Not applied, with the reason:** none of this file's items.

**Seen, not changed (not this round's items):** Part 6 opens with "None of these is shown contradicted. None carries a step here.", while the TRIP-PHASE line, now a pointer in that list by CO-6's text (f.4), ends "G1, G2, CONFINE-1, result 8 and MIN-1 rest on it." CO-6's text was applied word for word; the opening sentence was not in the list. Lines in the body that cite `ANCHORS_v0.1.md` for AN-2's number and for the constraints list are unchanged; what they cite is unchanged in `ANCHORS_v0.2.md` (v0.2 names AN-2 the home of C and adds the Collapse file's M-11 source note; its number, observation and label are as in v0.1).

**What changed from v0.3** (msg_1020; v0.3 is kept as it was). The author, word for word, on SA-9: "The issue is that this doesn't agree with our forces overlap explantion of force when r=0 or is close to zero. It needs to go in the section of established physics which is not consistent with our physics."
- **SA-9 is withdrawn** and becomes **EP-15** in Part 5 ("A force is minus the gradient of the pair energy, F = −dU/dd"). The math check is in EP-15. In short:
  - the derivation that v0.3 gave has no domain of its own, so wherever the pair's entry U(d) is defined, it sets F = −U′(d);
  - with the established entries U ∝ 1/d, the force grows without bound as d → 0;
  - our overlap forces stay bounded there and are defined at d = 0 (`inverse_square_from_inverse_distance`, `bounded_overlap_excludes_inverse`, `round_overlap_slope`, `bodyForce_bound`, `joint_separation`);
  - v0.3's limit "beyond the waves' spread" was added by hand, not produced by the derivation.
- **What is weakened (rule 9), in so many words.**
  - **(1)** The pair's force between two bodies, G m₁m₂/d², is no longer carried by an identity of ours. The one-body value stays derived: f·g = G𝓜/r² in A's units (OB-6, `function_keeps_count`). ODDS-5 also gives −g at first order, on its three candidate premises.
  - **(2)** The electric inverse square is now carried by observation only, at laboratory separations.
  - **(3)** The eleven DIST-1 and PROJ-1 results that use −dU/dd are not carried until they are rederived through the offset (correction 4).
  - The draft lines are in `N9_REPLACEMENTS.md`, line 4, updated.
- **Not yet understood:** whether the offset that the overlap makes defines a pair entry U(d) whose slope equals the offset's force at every d, including d = 0. If it does, an identity of our own would carry the values that SA-9 carried.

**What changed from v0.2** (msg_1016; v0.2 is kept as it was). The author, word for word: "1. check the borrowed physics for consistency with our physics. (a) If it is consistent, then the borrowed physics can be refrased so it references the secondary axiom. We DO NOT weaken the claim. (b) if it is NOT consistent, then the borrowed physics needs to go in the list of physics that is not consistent with our physics. In this case, we DO weaken the claim."

The check was applied to four draft lines of `PRINCIPLES_DRAFT_v0.4.md` (premise audit, AUDIT_C I-1 to I-5; `MATH_PASS_v0.1.md`):
- **G1, "charge comes in thirds that close only in threes".** (a), new **SA-8**.
- **G1, "a lone share cannot exist".** (b), new **EP-12**.
- **G4, "a fermion pair has parity −1".** (b), new **EP-13**.
- **F1's force lines and central result 7.**
  - The values of F = −dU/dd, beyond the waves' spread: (a), new **SA-9**.
  - Its extension to every separation d > 0 (point sources): (b), new **EP-14**. This entry replaces Part 6's line "point counts carried to r = 0".
  - Its meaning, "a force from a stored pair energy": no math contradiction is shown. It is a red-flag explanation (Part 3, "energy released or stored"), dropped from every explanation, with no value claim weakened.

Part 6's lines on the pair-energy gradient, QED's parity and the quark model are updated to point to these entries. The replacement draft lines are in `N9_REPLACEMENTS.md`. No alert: every contradiction found here is one already surfaced (AUDIT_C I-1 to I-5; GAPS Part 1, items 1, 2, 8 and 9). Each is between a draft line's borrowed piece and our derived results. None touches A1 to A7 or P0, and no new contradiction was found.

**What changed from v0.1** (the author's answers, msg_1007; v0.1 is kept as it was):
- **FD and (L) are core** (answer 1). Part 1 now goes to the principles draft's axioms. Its text and math are kept.
- **FD holds in every dimension** (answer 2): the four of M3,1, with the internal dimensions where a force component along them is defined. The Lean is FR-5 to FR-7 (`Proofs/Frames/FrameSizeND.lean`). A frame is one event, or an open region of the full Geometry in which no work is done in any direction. The surface loophole of v0.1 is closed (FR-7).
- **"Any surfaces in the geometry above"** (answer 3) means the work along paths in every direction, never a flux.
- **SA-5 stays** as special relativity at one place, now a theorem (answer 6).
- **"The frame of the calculation" keeps its name** (msg_1009). It is the frame A whose units every reading is converted into. v0.1's wording "chart" and "chart label" is withdrawn: values at a place are that place's frame's readings, converted into A's units. "The grid" goes on the red-flag list.
- **Mass is a red-flag word** (msg_1008). Its definition as a collection, in math, is in Part 3, with LI-1 and LI-3 (`Proofs/SR/LightInertia.lean`).
- **Three levels** (msg_1010). Level 1 is the core (the principles draft). Level 2 is this file and `ANCHORS_v0.1.md`. Level 3 is the new `RETIRED_CONSTRUCTS_v0.1.md`, linked above.
- **New Part 3, "Red-flag words"** (answer 3(b)), right after the secondary axioms. The later parts are renumbered: Part 4 is "Tested, and placed elsewhere"; Part 5 is "Established physics that does not hold up in this work"; Part 6 is the premises not used.
- **`Proofs/Frames/GlobalForms.lean`** (GL-1 to GL-6) is now read and cited by theorem name in EP-1 and EP-2.

Task SEC-1. A Claude audit, read-only, with no lake run, no Codex and no web. Every Lean name cited was read in its file.

## The author's words (HINT, word for word)

- msg_1002: "This feels like an AXIOM that the laws of physics are not dependent on any specific frame of reference. My gut here is that we need to add this AXIOM, but put it properly (not my restatement). Also, we might want to add a list of "AXIOMS that are not central to our physics, but are required to avoid unnecessary proofs". I think the AXIOM for SR should have gone in there instead of doing the proof."
- msg_1003: "We need to be careful of secondary axioms. We could easily smuggle in conventional physics. So, every secondary axiom must be shown NOT to be contradictory to all the existing axioms."
- msg_1004, on the speed of light: "thx for flagging. It's local".
- msg_1005, on the size of a frame: "The easiest way to do this is to say that it exists at on point in space. The integral of f dot dr over any surface within the frame of reference must be zero".
- msg_1006: "we need a section in the secondary AXIOMS with establish physics (AXIOMS) that doesn't hold up ... It's also very important to explain how our physics differs from conventional understandings."

## How to read this

- **The prose is narrative only. The math is load-bearing** (msg_993). Every item gives its math, and its Lean where the Lean exists.
- **Labels** (premise rule): DERIVED, FOLLOWS (proved from the axioms, anchors, registry and named observations), OBSERVED, HINT, IMPORT, UNTRACED, MATHEMATICS.
- **The admission test.** A candidate is admissible as a secondary axiom only if:
  - (a) it contradicts no core axiom, no premise of the principles draft and no derived result;
  - (b) it is not a premise of general relativity under attack, unless the entry says so in so many words and puts the burden on that premise;
  - (c) it is not one of the smuggled items of the premise audit (`premise_audit_2026-12-01/GAPS_FOR_CHRIS_2026-12-01.md`, Part 1).
- **The consistency check** (msg_1003). Each admitted item has a table. It is checked against:
  - the axioms A1 to A6, with A3 read as defined (`A3_AND_P0_v0.5.md`, items 1 to 5), and the draft A7 (`premise_audit_2026-12-01/NO_LIGHT_CONES_PLAN.md`, section 4, CB-0 to CB-6);
  - P0, and the principles G1 to G4, C1 to C5 and F1;
  - four derived results: the f · dr clocks (OB-6 `oneBody_clock`, `Proofs/FieldEquations/OneBody.lean`), the speed ceiling (CB-6 `boundary_one_statement`, `Proofs/CausalBoundary/SpeedCeiling.lean`), the odds (`odds_greater_in_curved_space`, `Proofs/Odds/CurvedOdds.lean`) and the spine (`Proofs/Spine.lean`);
  - the frame definition FD of Part 1.
  
  Where several items share one check, they share a row, and the row says why.
- **Alerts.** Two contradictions came up during this pass. Each was raised at once and answered by the author (`SEC1_ALERT.md`):
  - light read at C by any frame at any place (answered "local", msg_1004);
  - the frame-independence axiom read at every place (answered with the frame definition, msg_1005).
  
  No further contradiction was found.

## Part 1. Core: the frame and frame independence (to the principles draft's axioms)

The author, msg_1007, answer 1: "core". FD and (L) go to the axioms of the principles draft, beside A1 and A3. They are kept here, with their consistency tables, so that the secondary axioms below can cite them.

### 1.1 FD. The frame of reference: its size (msg_1005; in every dimension, msg_1007)

**The author's words (HINT).** msg_1007: "It should be in all 4 dimensions + internal dimensions if applicable. Check the math though." And: "Any surfaces in the geometry above."

**Words (narrative).**
- A frame of reference is an event, or an open region of the Geometry in which no work is done along any path, in any direction.
- Where a force acts on the frame's probes, the frame is that event alone.
- Inside a frame, N clocks of the same make, at N places of it, run at the same rate.

**Math (load-bearing).**
- **The space.** E is the Geometry as a real inner-product space: the four dimensions of M3,1, with the internal dimensions added where a force component along them is defined. The inner product stands only for the pairing F · dr = Σ_μ F_μ dx^μ. The two conclusions below, F = 0 and "not open", hold for every choice of inner product on a finite-dimensional space, because every norm there gives the same open sets and the zero vector is zero in every basis. So no metric is brought in, and no light cone is used (msg_988). The straight paths x + s e are short (s near 0) and only test the force at each place. No flat grid is carried across places (Part 3, "the grid").
- **The force.** F(x) ∈ E is the force on a probe of the frame at x, per unit count. In space, it is the force that holds the probe there (for gravity, the holding acceleration g). In time, it is the change of the clock with time. In an internal direction, it is the component along that direction.
- **The definition.** A set U ⊆ E is a frame when U = {x₀}, an event, or when U is open in E and, for every x in U and every direction e, the work ∫₀ᵗ ⟨F(x + s e), e⟩ ds = 0 along every short straight path (every t near 0). "Any surfaces in the geometry above" (answer 3) is read as this work along paths in every direction. It is never a flux (Part 3, "flux").

**Lean** (`LEAN\gemini\Proofs\Frames\FrameSizeND.lean`, any real inner-product space; and `FrameSize.lean` along one line; both built, leanchecker exit 0):
- FR-5 `zero_work_zero_force_nd`: on an open set, a continuous force with zero work along every short straight path through each place is zero at every place, in every direction.
- FR-6 `force_somewhere_no_open_frame`: where F(x₀) ≠ 0, no open set around x₀ is a frame.
- FR-7 `surface_patch_not_open`: in two or more dimensions, a set lying in one surface of equal clock rate, through a place where the clock rate's derivative is not zero, is not open, so it is not one frame. With premise 3's clock step, ∇ ln f = g/c², so "the derivative is not zero" means "a force acts there".
- FR-1 to FR-4 (`FrameSize.lean`): the same statements along one line. FR-2 `zero_force_same_clock`: with the clock step and g = 0 on an interval, f is the same at every place of it. FR-4 `point_is_frame`: one place is always a frame.

**The math checks out** (answer 2's "Check the math though").
- FR-5 needs F continuous on the open set (SA-2) and nothing else.
- FR-7 closes v0.1's loophole. Along a surface of equal clock rate the work is zero, but such a patch is not open, and the definition asks for zero work in every direction. Read in all dimensions, a frame where a force acts is exactly one event (FR-6 with FR-4).

**What it gives.**
- "The frame at an event" is exact.
- Near a body, every frame is one event, because g ≠ 0 there. The frame held at r is a frame at each event of its place, one event after another.
- Where no force acts, a frame is an open region of space and time. Sameness at every place (SR-1's S-H, SR-L1's `hshift` on (t, x)) holds inside it and only there (FR-2; GL-5 `same_clock_iff_no_force`). That is the answer to alert 2.

**Consistency check of FD**

| Checked against | How | Outcome |
|---|---|---|
| A1 (M3,1); CB-0 | FD is a predicate on sets of places of M3,1. It uses no metric. | consistent |
| A2 (the internal spaces); A6; G1, G2, G4 | None of these contains a frame, a force on a frame's probe or a clock rate. FD contains nothing else. No statement of theirs can be negated by FD. | consistent |
| A3 items 1 to 3 (the count; each frame's reading converted, f·E; one total) | "The frame at an event" has one clock rate f: by FR-2 for an open frame, and trivially for one event. So `toA` (E ↦ f·E) has one value per frame. | consistent |
| A3 item 4 (the forces at one moment add to zero) | Two bodies between which a force acts on the probes are not in one frame (FR-6). So "one moment" for them is not one frame's reading at both bodies. Which frame's time it is, is the open item D-7 of SR-1. | consistent; D-7 stays open |
| A3 item 5; A5; C1 to C5 | No frame content. C1's "the next frame (t+1)" (msg_871) means the next moment. That is a different use of the word, a matter of naming, not math. | consistent |
| A4 | Its law L2 becomes (L) with SA-5 (below). | consistent |
| Draft A7 (CB-1 to CB-5) | CB-1 compares a reading frame P with the frame at an event Q: both are frames at their own events (FR-4). CB-3a's held frames are single events, since g ≠ 0 for r > L (FR-6). CB-3c's held clock N and ruler h are one frame's readings at its event. CB-4 ("sets of events at every t"): P is the frame at one event, and "at every t" means the frames at P's place at each time, compared one by one. | consistent |
| P0 | FD does not touch general relativity's conservation statement. | consistent |
| F1 | Where an overlap makes a force on the frame's probes, the frame is one event (FR-6). With C2 (every wave nonzero everywhere), open frames are an idealisation. No principle requires an open frame. | consistent |
| G3; the f · dr clocks (OB-6) | Each held frame at r is a frame (FR-4), and one event (FR-6, g(r) ≠ 0). Clocks at two places differ by ln(f₁/f₂) = ∫ g/c² dℓ, premise 3's clock step. FR-2 is the same step with g = 0. | consistent |
| The speed ceiling (CB-6) | Stated "for a frame held at the place" (its scope note): a frame of one event. | consistent |
| The odds (`odds_greater_in_curved_space`) | Each option's factor 1/f is the ruler of the frame at that option's place. No open frame's reading is used. | consistent |
| The spine (`OneBodyPremises`, P1 to P9) | One frame per r. P8 `FarNormalized`: f → 1 far away, where g → 0. | consistent |
| **The far frame A** | A is the frame at the far place: one event wherever g ≠ 0 (FR-6), and open only in the limit r → ∞ (FR-2 with g → 0). Its units are its clock and ruler there. "A's reading at r" is the reading of the frame at r converted into A's units (A3 item 2): the falling frame carries A's units to r (premise 4), and r is read from circumferences, since the sideways rulers are A's. Alert 1's "A reads light at r" is, in these words, light's speed in A's units: C f² along r (GL-1 `far_reads_local_light`). | consistent |
| **Falling frames** | A falling frame needs no force at its own place (premise 4). The force on its other probes, the tidal difference, is not zero on any open set around it when a body is near. So by FR-5 it is one event. Premise 4 (it keeps A's clock, rulers and count) is a statement at its own event. | consistent |
| **Central result 1** (the causal boundary belongs to a frame, and changes when the frame changes) | Where work is done on a particle between two events, the frames at those events are different frames (FR-6). Its boundary is read by the frame it is in (CB-1). This is result 1's "keeps changing". | consistent |
| **"The frame of the calculation"** (several bodies; G3's level-2 line; `several_bodies_F`) | It is the frame A whose units every reading is converted into, and it keeps its name (msg_1009). Where bodies act, every frame is one event (FR-6), so no frame's rulers reach across the bodies. A flat grid carried over the places (`gridDist`) is a mathematical construct with no physical counterpart (msg_1009; Part 3, "the grid"). Results stated in the grid are to be restated in readings: SB-4's sum (`several_bodies_F`), the held rulers CF-12, and the odds' "share per grid cell" (P-WAVE-KEPT). R7's `published_sum_cannot_give_both` shows what the carried-over grid gives (Part 5, EP-10). | consistent with FD; the results stated in the grid are to be restated |
| SR-1 (SR-L1 to SR-L26) | SR-L1's `hshift` holds on an open frame, in (t, x) (FR-2, GL-5: one clock rate). At a frame of one event, the change between two frames' readings at that event is linear as a derivative (SA-2), and SR-L2 to SR-L7 apply to its coefficients. | consistent |
| The surface reading (v0.1's loophole) | Closed by FR-7: a patch of one surface of equal clock rate through a place where a force acts is not open, so it is not one frame. | closed |
| Time and the internal dimensions | In time, F's component is the change of the clock with time: zero for still clocks, so a held frame is one event because of its space component (FR-6). In an internal direction, FR-5 and FR-6 apply where a force component along it is defined (FR-5's space E). Where none is defined, FD says nothing there. | consistent |

### 1.2 (L). The frame-independence axiom, put properly

**Words (narrative).**
- At every event, take any frame and any other frame in uniform relative motion there, each reading with its own clocks and rulers at that place.
- The change between their readings is the same function of their relative velocity and of the relative directions of their axes, at every event and in every direction.
- The laws read in each frame have the same form, with the same constants.
- No frame is marked.
- Inside one frame (FD), moving the origin from place to place changes nothing.

**Math (load-bearing), with the Lean hypothesis that carries each clause** (`LEAN\gemini\Proofs\SR\FromConservation.lean`):

| Clause | Math | Lean hypothesis |
|---|---|---|
| L-1 (the anchor's A-1) | At each event, each relative velocity v with κv² < 1 has a frame, whose readings there are those of clocks and rulers of one make at rest in it; at v = 0 the two frames are one: A(0) = E(0) = 1, D(0) = 0 | `hA0`, `hE0` of SR-L2 (second) `rho_not_identity` |
| L-2 (the anchor's A-3: the relation depends only on relative motion, origins and axes) | the change of readings at the event, along the line of motion, is M(v) = [[A, −vA], [D, E]], the same function at every event; read back, it is a change of the same kind: ρ(ρ(v)) = v with ρ(v) = −vA/E | `hinv` of SR-L2 `reciprocity_of_involution` |
| L-3 (the anchor's A-2: the composed frame is valid) | two changes in a row are one change: M(v₂)M(v₁) has equal diagonal entries, so v₂A(v₂)D(v₁) = v₁A(v₁)D(v₂) | `hdiag` of SR-L4 `group_constant` |
| L-4 (isotropy, S-I) | reversing the axes: A(−v) = A(v), E(−v) = E(v), D(−v) = −D(v), so ρ(−v) = −ρ(v) | `hodd` of SR-L2; `heven` of SR-L25 (third) |
| L-5 (continuity, REG) | A, D, E continuous in v; the relative velocities fill an interval around 0 | `hcont`, `hmaps` of SR-L2; `hA`, `hE` of `rho_not_identity`; `h0` of SR-L4 |
| L-6 (sameness within a frame, S-H) | inside one frame Φ (FD), for all events X, X₀ of Φ: φ(X) − φ(X₀) = φ(X − X₀) | `hshift` of SR-L1 `linear_of_same_everywhere`; it holds on Φ by FR-2 |
| L-7 (no frame is marked: the scale) | λ(v)·λ(−v) = 1 and λ(−v) = λ(v), with λ > 0 | `hinv`, `heven`, `hpos` of SR-L25 (third) `scale_closed_by_unmarked` |
| L-8 (the laws the same in each frame) | at a meeting at one place, A3-E and A3-P hold in each frame with the same body functions: the same H_a in S and S′ | the use of one `H` in `hE`, `hP` of SR-L10 `merge_FE` |

Reciprocity is not a premise: it is SR-L2's result (ρ(v) = −v), from L-2, L-4 and L-5.

**What follows in Lean:**
- **From L-1 to L-5 alone.** SR-L1 to SR-L7:
  - linearity (SR-L1, inside a frame; at a point the change of readings is linear as a derivative);
  - ρ(v) = −v (SR-L2), and D = (1 − A²)/(vA) (SR-L3);
  - D = −κvA with κ a constant, the same for every v (SR-L4);
  - A² (1 − κv²) = 1, so A = 1/√(1 − κv²) (SR-L5);
  - κ < 0 excluded (SR-L6), and composition stays inside with γ(u ⊕ v) = γ(u)γ(v)(1 + κuv) (SR-L7).
  
  Then the moving clock (SR-L8) and ruler (SR-L9).
- **With L-8, A3-E, A3-P and the count's inertia clause A3-M** (P = χHV; a reading of A3, gap D-2), and O-MERGE (OBSERVED):
  - the equation (FE) for the energy function (SR-L10);
  - with O-MOTION (OBSERVED), κ ≠ 0 (SR-L11), so κ > 0;
  - H = γE₀ (SR-L12).
- **With registry 3.2's C** (`hκc`: κ = 1/C²): SR-L19 `ob4_hypotheses_from_conservation` gives OB-4's two hypotheses, γ²(1 − v²/C²) = 1 and B = γ, through the hypothesis `hB` (P4, BRIDGE, and (L) at the event r).
- **Non-empty hypotheses.** They are met all together (`headline_hypotheses_jointly_met`).

**What it does not give:**
- The scale λ of the moving frame's clocks and rulers is fixed only by L-7, "no frame is marked", together with L-4. Conservation held in every frame leaves λ open (SR-L25, first and second). The alternative closure is one Planck's action in both frames (SR-L26). That brings in L4 and O-LIGHT.
- That a finite K exists needs A3-M and O-MOTION (SR-L11). That K = C needs registry 3.2. Its number in m/s needs an observation (`ANCHORS_v0.1.md`, AN-2).
- That light moves at K needs O-LIGHT (SA-6).
- For separated bodies, "the forces at one moment add to zero" in every frame is not a clause of (L). Its time is not one frame's reading at both bodies (FD), and which frame's time it is, is gap D-7.
- At an event where the clock rate changes from place to place, (L) is what SR-1 called LOCAL. With (L) adopted, LOCAL is no longer a separate UNTRACED premise. The placing of the held frame still rests on BRIDGE (HINT) and premise 4 (FOLLOWS, PROSE ONLY).

**General relativity's premise, in so many words (rule 8).** General relativity assumes, as its local clause (A2 of the paper's list), that "in a small freely falling laboratory special relativity holds", with the laboratory placed by the equivalence principle.
- (L) gives that clause's content for frames at one event: free bodies, meetings at one place, clocks and rulers.
- It gives nothing that joins the readings of frames at different places into one metric for every observer (A1), or into one event horizon for every frame (GR5). The burden on those premises is untouched.

**Consistency check of (L)**

| Checked against | How | Outcome |
|---|---|---|
| A1; CB-0 | (L) relates two frames' readings at one event. It uses no metric. | consistent |
| A2; A5; C2 to C5; G1, G2; F1 | No statement here contains a change of frame or a relative velocity. (L) contains nothing else. | consistent |
| A3 items 1 and 3 (the count; one total) | L-8 holds A3-E and A3-P at a meeting in each frame. SR-L16 `balance_kept_in_every_frame`: a balance kept in one frame is kept in every frame, with H = γE₀. SR-L13 `lorentz_energy_meets_balances`: the balances are met. | consistent |
| A3 item 2 (f·E to A's units) | `toA` joins frames held at different places. (L) joins frames at one place. In OB-4 the two meet at one event: γf = 1 with B = γ, met together (`headline_hypotheses_jointly_met`). | consistent |
| A3 item 4 | Not a clause of (L) (see above). On file, `AT_ONCE_v0.4.md` Theorem B (assistant-written, not read in this pass) says, on its own conditions, that two frames in relative motion cannot both keep the summed momenta of two passing bodies at every moment. (L) does not claim that law in every frame, and under FD no frame spans two bodies between which a force acts on its probes. | consistent as scoped; D-7 open |
| A3 item 5 | No frame content. | consistent |
| A4 | L2 (a), (b) and the shared speed of (c) become theorems (SA-5). | consistent |
| A6 | K = C is registry 3.2 (`hκc`). | consistent |
| Draft A7 | CB-3b's κ = 1 − V²/C² is 1/A² by SR-L5 (`coeff_sq`, `coeff_eq_gam`). CB-3c is (L) at a place where the held frame has clock N and ruler h. CB-3d: the boundary changes with the frame's motion, and (L) is the relation that makes readings depend on relative motion. | consistent |
| P0 | (L) does not touch general relativity's conservation statement. | consistent |
| G3; OB-6 | SR-L19 gives OB-6's inputs `hγv` and `hSR`, met together with OB-6's setting (`headline_hypotheses_jointly_met`: r₀ = L, f = √(1 − L/r), v = c√(L/r)). | consistent |
| G4; central result 2 | Real coefficients exist exactly for κv² < 1 (SR-L5: 0 < 1 − κv²). Worked out formally beyond, A is ±i times a real number (DERIVE_SR1 8.4), and that is result 2's ±i, which lives only in the working-out across. | consistent |
| C1 (the collapse at all times at once) | C1 covers every time, past and future, and picks no slice of simultaneity. (L) makes no claim about separated simultaneity. | consistent |
| The speed ceiling (CB-6) | CB-3 `read_speed` uses special relativity at one place, which is (L)'s result. | consistent |
| The odds | No velocity or change of frame in them. | consistent |
| The spine | P3 `srClock` and P4 `srRuler` are SR-L19's conclusions. | consistent |
| FD | L-6 holds on an open frame by FR-2. At a frame of one event it is empty, and L-1 to L-5 do the work. | consistent |
| The far frame A; falling frames; central result 1; the frame of the calculation | (L) joins frames at one event. A at its place and a falling frame at r are not at one event. The falling frame and the held frame at r are, and that pair is OB-4's (statement 4). Result 1: the escape speed depends on the frame's motion, which is what (L) allows. The frame of the calculation is A. Converting readings into its units is A3 item 2's conversion, which (L) does not touch. | consistent |

**Decided: (L) and FD go in the core** (msg_1007, answer 1: "core"). The reasons given in v0.1 stand:
1. **It cannot be proved from the core.** In one frame, every positive energy function keeps the laws, so no second frame follows (SR-L23). Held in every frame, the laws leave the scale λ open (SR-L25). And registry 1.0's words do not state S-H or S-I (gap D-1). A secondary axiom is one "required to avoid unnecessary proofs". Here no proof from the core exists.
2. **Central results rest on it.** B = 1/f (OB-4, step 3 of the corrected derivation), so G3's clocks and rulers; the speed ceiling (CB-3); and the 48 results named under L2.
3. **Its scope needed fixing.** It nearly entered in a form that contradicts G3 (alert 2). FD fixes the scope and names the frame that A3 item 2, G3, A7 and central results 1 to 3 speak of. Both belong beside A1 and A3.

The reading put to the author in v0.1, that the frame-independence axiom goes into the core and "the AXIOM for SR" (special relativity at one place, L2) goes into the secondary list (SA-5), is now his: answers 1 and 6 of msg_1007.

## Part 2. The secondary axioms

Each entry gives:
- its statement, in prose and then math;
- where it is used;
- its label today, and whether it can be derived;
- why it is safe;
- its consistency table.

### SA-1. The mathematics

- **Statement.** We use the mathematics of Lean 4 and Mathlib: the real and complex numbers, calculus, integrals and finite sums.
- **Math.** Every certified module rests on the axioms `propext`, `Classical.choice` and `Quot.sound` only, with no axiom declaration, no `sorry` and no `native_decide`. Every physical premise enters a theorem as a named hypothesis, never as a Lean axiom. The Spine says so for conservation: it is "a `def … : Prop` …, used as a hypothesis or proved to hold; it is never an axiom of Lean".
- **Used:** every Lean name in this document.
- **Label:** MATHEMATICS (premise rule, point 12: "Mathematics is free; physics hidden inside it is not").
- **Derivable:** no; it is the foundation.
- **Safe because:** it carries no physical statement. Each physical hypothesis of a theorem is named and labelled where it is used.
- **Not checked here:** the consistency of Lean's own foundations.

| Checked against | How | Outcome |
|---|---|---|
| A3 (as `ConservationA3`, `CountCloses`); P0 (GRC-1 to GRC-4); G3 (OB-6, EC-1 to EC-4); C1, C4 (`DefinedOptions`, `ConservationAxiom`); F1 (`CollapseOffset`); G1 (`TripsWholeTurn`); G4 (`AntiParityDecide`); draft A7's on-file lemmas; CB-6; the odds; the spine; FD (FR-1 to FR-4); SR-L1 to SR-L26 | Each is a theorem or definition built on SA-1 alone, with its physics in named hypotheses (each module's header; the axiom prints at each module's end). SA-1 adds no hypothesis to any of them, so it cannot negate one. | consistent |
| A1, A2, A5, C2 (prose only today; their math is a gap, GAPS "general note") | No math statement yet, so there is nothing for SA-1 to contradict. When their math is written, it will be written in SA-1. | consistent; the gap stays |
| A6 (`three_fundamental`) | Built on SA-1. | consistent |

### SA-2. Regularity, where a step names it

- **Statement.** Where a step needs it, a quantity is continuous or differentiable on the open domain the step names, and nowhere else.
- **Math:**
  - the change of frame is continuous in v (`hcont`, `hmaps` of SR-L2; `hA`, `hE` of SR-L2, second);
  - the relation within a frame is continuous (`hcont` of SR-L1);
  - the force on a frame's probes is continuous on the interval considered (`hF : ContinuousOn F (Ioo a b)` of FR-1 and FR-3);
  - the clock rate and its logarithm are differentiable outside a body (`hlog : HasDerivAt (fun x => Real.log (f x)) …` for r > L, OB-6; `hstep` of FR-2; `hf : HasDerivAt f f' c` of ODDS-5);
  - the relative velocities fill an interval around 0: OBSERVED, everyday (DERIVE_SR1, REG).
- **Not included (each is a separate item):**
  - a body's history as a continuous curve (C41, C44: a premise of general relativity named in the inventory's notes, which MIN-1's positive least displacement parts from);
  - any continuation to r = 0 (Part 6, point counts);
  - any continuation across L (Part 5, EP-8);
  - any continuity through a collapse.
- **Used:** SR-L1, SR-L2, FR-1 to FR-3, OB-6, ODDS-5, `gam_hasDerivAt` (SR-L14).
- **Label:** MATHEMATICS as a hypothesis, with one everyday observation (REG).
- **Derivable:** no.
- **Safe because:** it is stated domain by domain, and its domains exclude the three places where our results part from general relativity (r = 0, L, the collapse).

| Checked against | How | Outcome |
|---|---|---|
| OB-6; FR-1 to FR-3; SR-L1, SR-L2; ODDS-5 | SA-2 is exactly their regularity hypotheses, on their own domains. | consistent |
| G2's level-2 line (MIN-1: r + c∣dt∣ ≥ (1 − η_max)ħc/E_cap between successive collapse configurations) | SA-2 does not make a body's history continuous. MIN-1's bound is on successive configurations of one particle, a different object from f(r) or A(v). | consistent |
| A5; C1; registry 2.3 (the collapse at all times, at once) | SA-2 excludes continuity through a collapse. | consistent |
| Draft A7 CB-1 and CB-2; central result 2; `schwarzschild_continuation_keeps_no_count` | SA-2 claims no real continuation across κ = 0. Beyond, z² = κ < 0 has the two solutions ±i√(−κ) (CB-2), and that is not a continuation of the real reading. | consistent |
| Point counts at r = 0 (`bodyForce_bound`) | SA-2 claims nothing at r = 0. | consistent |
| G1 (the whole turn) | Phase on a circle is continuous; the whole-turn test is a condition on its period. No conflict. | consistent |
| A1 to A4, A6, P0, G3, G4, C2 to C5, F1, CB-6, the spine, FD, (L) | Where one of these uses calculus, its regularity hypothesis is an instance of SA-2 (OB-6, FR, SR-L). Otherwise SA-2 adds nothing to it. | consistent |

### SA-3. Finitely many bodies in each account

- **Statement.** Every account (a count, a balance, a sum of clock deficits) has finitely many entries.
- **Math:**
  - index types are `[Fintype ι]`: SR-L16 `balance_kept_in_every_frame`, SR-L22 `centre_of_count`, GRC-4 `closed_surface_test_passes_without_count`, `pointSum_line_facts`;
  - the count is Σ over a finite set of entries, each counted once (`entries_count_once`, `potential_energy_counted_once`);
  - `several_bodies_F`: F = 1 − Σ_a L_a/r_a over finitely many a.
- **Used:** as listed.
- **Label:** MATHEMATICS (a modelling choice of each account).
- **Derivable:** no.
- **Safe because:** every theorem holds for every finite number of entries, and none uses an infinite one.
- **Not yet understood:** whether the observable universe of a frame holds finitely many bodies (CB-6, the cosmology work).

| Checked against | How | Outcome |
|---|---|---|
| A3 item 1 (every energy counted, each once) | A finite sum counts each entry once. | consistent |
| C2 (every wave nonzero everywhere) | C2 says nothing about how many bodies there are. SA-3 says nothing about where a wave is nonzero. | consistent |
| Draft A7 CB-6 | SA-3 is about accounts, not about the observable universe. | consistent |
| P0, G3, F1, the spine, (L), FD, the rest | Their Lean sums are over `Fintype` indices, or they have no sum. | consistent |

### SA-4. Readings belong to the frame that makes them

- **Statement.** A frame's readings are what its own clocks and rulers of one make give at its own places. A value at another place is either the reading of the frame there, converted into this frame's units (A3 item 2), or an inference across (central result 2). It is not a reading of this frame.
- **Math:**
  - at the frame at place p: dτ = f(p)·dt and dℓ_d = B_d(p)·dx_d, against A's units carried there (premise 4);
  - energies E read there count f(p)·E in A's units (`toA`);
  - in SR-1, a frame's coordinates are its own clocks' and rulers' readings (A-1).
- **Not included:**
  - "clocks and rulers read components of one metric shared by every observer" (general relativity's A1 and A3 of the paper's list);
  - "every clock at one place runs at one rate, whatever it is made of" (GR3);
  - one static clock for every observer (known-false entry U-2).
- **Used:** A3 item 2, G3, OB-6, CB-1, SR-1's A-1, central result 2.
- **Label:** the meaning of a reading. It holds the clauses of A3 item 2 and of A-1 that say whose reading it is.
- **Derivable:** it is a definition.
- **Safe because:** it adds no law. It says whose reading a number is.

| Checked against | How | Outcome |
|---|---|---|
| A3 item 2 | SA-4 is that item's clause "each frame reads energies in its own units". | consistent |
| G3; OB-6 | f(p) and B(p) are the readings of the frame at p, by place. | consistent |
| Draft A7 CB-1; central result 2 | κ_P(Q) compares two frames' own clocks. The frame beyond "reads its own real number with its own instruments". | consistent |
| FD; (L) | Readings at the frame's own places; (L) joins readings at one event. | consistent |
| GR3; OWN-1 | SA-4 does not say one rate for every store. OWN-1 shows co-location alone does not give it (`warped_countermodel`). The audit notes that one factor f for every energy at a place is inside A3's conversion itself (GAPS Part 1, item 5). That is A3's, not SA-4's. | consistent; the audit's item stays with A3 |
| U-2 (`hidden_static_constant_does_not_keep_count`) | SA-4 excludes one static clock for every observer. | consistent |
| A1, A2, A4 to A6, P0, G1, G2, G4, C1 to C5, F1, CB-6, the odds, the spine | Where they use readings, they use each frame's own (the odds: each option's own ruler; the spine: f per r). Otherwise there is no reading content. | consistent |

### SA-5. Special relativity at each place (now a theorem)

- **Statement.** At every event, any frame and any other frame in uniform relative motion there read each other's clocks and rulers, and a body's energy and momentum, by the formulas below.
- **Math:**
  - q = dτ′/dτ = √(1 − v²/C²) (SR-L8 `moving_clock`);
  - the ruler along the motion, ℓ = ℓ₀/A (SR-L9 `moving_ruler`), with A = 1/√(1 − v²/C²) (SR-L5);
  - sideways rulers unchanged (DERIVE_SR1 2.9; not a Lean target);
  - H = γE₀ (SR-L12 `energy_function`);
  - P = γE₀V/C², with H² − C²P² = E₀² (SR-L14 `work_identity`, SR-L15 `rest_energy_relation`);
  - C is the one speed the composition leaves unchanged (SR-L17 `invariant_speed`, `invariant_speed_only`);
  - OB-4's γ²(1 − v²/C²) = 1 and B = γ (SR-L19).
- **Derived:** yes, from (L), A3 with A3-M, O-MERGE, O-MOTION and registry 3.2 (Part 1.2).
- **Why list it:** msg_1002, "the AXIOM for SR should have gone in there instead of doing the proof". Listed here, later work cites it without re-proving it.
- **Label today:** FOLLOWS (SR-1). In the premises document L2 is IMPORT. SR-1 moves (a), (b) and the shared speed of (c) to FOLLOWS.
- **Not included:**
  - L2 (a)'s second clause, q = √(f² − V²/c²) in a frame of clock rate f (it needs (L) at that event, with premise 3);
  - L2 (c)'s clause on light (SA-6) and its dispersion ω = c∣k∣ (PHOTON-FORM, gap 33).
- **Safe because:** it is a theorem on (L) and A3. As a secondary axiom it adds nothing they do not give.
- **General relativity's premise, in so many words (rule 8).** General relativity takes this as its local clause A2, with A3's locally measured c. Here it is derived. GR's further steps, one metric for every observer (A1) and one event horizon for every frame (GR5), are not given by it, because it joins frames at one event only. The burden on them is untouched.

| Checked against | How | Outcome |
|---|---|---|
| A3 items 1 to 3 | SR-L16: balances kept in one frame are kept in every frame. | consistent |
| A3 item 4 | SA-5 gives t′ = γ(t − vx/C²) between two frames that both have extent, which happens only where no force acts on their probes (FD). It makes no claim about two bodies between which a force acts. | consistent; D-7 open |
| A6 | κ = 1/C² (`hκc`). | consistent |
| Draft A7 CB-3b and CB-3c | κ = 1 − V²/C² = 1/A² (SR-L5). | consistent |
| G3; OB-6; the spine (P3, P4) | Their `hγv` and `hSR` are SR-L19's conclusions, met together (`headline_hypotheses_jointly_met`). | consistent |
| CB-6 | CB-3 `read_speed` takes SA-5's γ²(1 − v²/c²) = 1. | consistent |
| G4; central result 2 | Real only for v² < C² (SR-L5); ±i only in the working-out across. | consistent |
| C1; central result 5 (forces at once) | C1 picks no slice of simultaneity. Result 5's "same moment" is not one frame's reading at both bodies (FD; D-7). | consistent |
| FD; (L); SA-4 | SA-5 is (L)'s result at one event. | consistent |
| A1, A2, A5, C2 to C5, G1, G2, F1, the odds, P0 | No relative velocity in them. | consistent |

### SA-6. Light moves at C, read at the observer's own place (msg_1004, "It's local")

- **Statement.** Each frame, at its own place, on its own clock and ruler, reads light at C.
- **Math.** For light passing the place p of a frame, dℓ/dτ = C, with dτ and dℓ that frame's own readings at p (SA-4). By SR-L17 every frame at that event then reads it at C, because C is the one speed the composition leaves unchanged.
- **Not included:**
  - form (b), light read at C by any frame at any place: see Part 5, EP-1, and alert 1;
  - the dispersion ω = C∣k∣ (gap 33).
- **Consequence, not a premise.** In A's units, with dτ = f dt and dℓ² = h(dx, dx): h(v, v) = C²f², so along the grid direction u light moves at C f/√(h(u, u)); on the rulers of R13 for the observer let go at rest at P, C f/Γ along its motion and C f across it; for P at infinite distance, Γ = 1/f: C f² along that motion and C f across it. For every clock rate and every rulers that are functions of the place alone, a path with h(v, v) = C²f² meets law (F) exactly when it is a null straightest path of −C²f²dT² + h ([`light_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/FieldEquations.lean#L1111); the factor Γ of the rulers: [`bridge_between_two_places_at_rest`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/Scale.lean#L582)).
- **Used:** G3's "gravity acts on light only through clocks and rulers"; SR-L26's alternative closure of λ; the redshift readings.
- **Label:**
  - the shared speed at one place FOLLOWS (SR-L17, registry 3.2);
  - that light moves at it is O-LIGHT: OBSERVED, named from memory, sources not read in (gap D-5);
  - the author's ruling on the form: msg_1004 (HINT).
- **Derivable:** the speed, yes; that light moves at it, no (an observation).
- **Safe because:** it is the local statement G3 already makes, and every derived clock and ruler carries it. Form (b) is the one that contradicts.

| Checked against | How | Outcome |
|---|---|---|
| G3; OB-6 | The held frame at r: dℓ = dr/f and dτ = f·dt. The light it reads at C has speed C f² in A's units, a consequence (GL-1). No derived result gives a different local speed. | consistent |
| CB-5 `speed_at_boundary`; CB-1 | Where F = 0 no held frame has a real positive clock (CB-1), so SA-6 has no held reader there. Elsewhere the held frame reads bodies below C (CB-4) and light at C. | consistent |
| Draft A7 CB-3b ("light is the boundary case") | No frame moves with light: A is real only for v² < C² (SR-L5). SA-6 is read by frames, not by light. | consistent |
| Central result 1 | The escape speed is a property of the frame's motion and count. SA-6 is untouched by it. | consistent |
| (L); SA-5; FD; SA-4 | Read at the frame's own place, and the same at every frame at one event (SR-L17). | consistent |
| SR-L26; L4 | With λ = 1 from L-7, one Planck's action in both frames follows. No conflict. | consistent |
| U-2; P0 | SA-6 holds no static constant and no conservation statement. | consistent |
| A1 to A6, C1 to C5, G1, G2, G4, F1, the odds, the spine | No statement about light's speed in them. A6's C is the unit; SA-6 says light moves at it. | consistent |

### SA-7. Choices of unit

- **Statement.** The unit of momentum, and the frame whose units the count is written in, are choices. They change no result.
- **Math:**
  - U-MOM: χ = κ, so dH = V dP (SR-L14 `work_identity`, dH = (κ/χ)V dP). χ drops out of the balances: `merge_FE` and `galilean_excluded` hold for every χ ≠ 0.
  - The far normalization: f → 1 far away (`FarNormalized`, the spine's P8, labelled DEFINITION).
  - A's units for the count. Writing it in the units of the frame B at r_B instead multiplies every entry by 1/f_B. So Σ_i f_i E_i = 𝓜 if and only if Σ_i (f_i/f_B) E_i = 𝓜/f_B, for f_B > 0. The count closes in A's units exactly when it closes in B's: choosing A marks no frame. This is a one-line derivation shown here; it is not in Lean.
- **Used:** SR-L14, SR-L19; OB-6 (`hfar`); A3 item 2.
- **Label:** choices of unit.
- **Derivable:** they are conventions; the last line above shows the choice of A is harmless.
- **Safe because:** each is shown to change no balance.

| Checked against | How | Outcome |
|---|---|---|
| A3 items 2 and 3 | Shown above: the count closes in A's units exactly when it closes in any frame's. | consistent |
| (L), L-7 (no frame is marked) | A unit is not a marking: no balance depends on it (above; `merge_FE` for χ). | consistent |
| A6 (`three_fundamental`) | The unit of momentum is the unit of energy over the unit of speed. Every unit still comes from ħ, C and the registered size. | consistent |
| OB-6; the spine (P8) | `hfar` is SA-7's far normalization. | consistent |
| A1, A2, A4, A5, A7, P0, G1 to G4, C1 to C5, F1, CB-6, the odds, FD, SA-1 to SA-6 | None depends on the unit of momentum or on which frame's units the count is written in, beyond what is checked above. | consistent |

### SA-8. The share charges 2/3 and −1/3, by two routes that agree: fixed on the nucleons (route A) or on the Δ(1232) quartet (route B) (msg_1016 (a); msg_1028; G1's "thirds" line)

- **The author (msg_1028), agreeing:** "SA-8 cites both routes rather than picking a main one. They agree, and between them the nucleons and the Δ test each other." Answer: "Agreed".
- **Route B** (QMC-1, F1; Lean `Composition.real_delta_inverse`, `delta_and_tests`, `charge_at_position`; QMC-L `QuarkReading.lean`).
  - Start from the four Δ(1232) charges {+2, +1, 0, −1}. With two share types one charge unit apart (H-ADD), and the four states being every way to fill N shares (DELTA-EXHAUST), N + 1 = 4 gives N = 3.
  - Then 3q_u = +2 gives q_u = 2/3 and q_d = −1/3.
  - A three-share whole with k d-shares has charge 2 − k. So +1 ⟺ uud and 0 ⟺ udd, and the nucleons' charges are tests.
  - Labels: H-ADD, DELTA-EXHAUST and ROLE-EXTENSION are UNTRACED (N39 to N41). DELTA-Q, the four states as one family, is IMPORT.
- **Route A** is below. It takes the contents uud and udd as IMPORT, fixes the values on the nucleons, and tests them on the Δ quartet and the census.
- Neither route derives "three" from A1 to A6.
- **Statement (route A).** A proton and a neutron are each made of shares of two types, u and d, as uud and udd. Fixed on the proton's charge +1 and the neutron's charge 0, the two types carry 2/3 and −1/3 of the proton's charge.
- **Math.**
  - Contents: proton = (u, u, d), neutron = (u, d, d).
  - Anchors: 2q_u + q_d = 1 (AN-8: e = q_p) and q_u + 2q_d = 0 (the neutron's neutrality bound, AN-8).
  - So q_u = 2/3 and q_d = −1/3, exactly. With them, a combination of u shares of type u and d of type d has charge (2u − d)/3, whole exactly when 3 ∣ u + d (`net_count_integrality`, `electric_thirds`, `particle-patterns/ParticlePatterns/Confinement.lean`; the closing CU-P11).
- **Source label.**
  - The contents uud and udd: IMPORT (catalogue identifications I1; BN-E15). This is the borrowed piece, the quark model's assignment.
  - The anchors: OBSERVED (AN-8).
  - The solution: DERIVED here in two lines.
  - The closing: Lean, on CU-P11 (UNTRACED). **It holds exactly when 3 ∤ m**, where m is the number of least returns in one proton charge (`unit_ratio_turns`; Q-READ, m = 1, UNTRACED). When 3 ∣ m, a lone share closes. Our math does not yet decide m. (Label F2 of QMC-1; this weakens nothing.)
  - **Checked (QMC-1, msg_1024; `QUARK_MODEL_CHECK.md`): NO ALERT.**
    - No step of the quark model's reading contradicts our physics.
    - A second route to the values (route B): take H-ADD (two share types one unit apart, UNTRACED) and the four Δ(1232) charges {2, 1, 0, −1}. Together they give three shares per whole and the values 2/3 and −1/3 (`real_delta_inverse`, `delta_and_tests`).
    - On route B, uud and udd are the only three-share wholes with charges +1 and 0, so the nucleons become tests (correction 12).
    - Not decided by our math: colour (SU(3) singlets, N_c = 3), the charge squares of deep-inelastic scattering, and the magnetic-moment ratio. Each is read through the model.
  - Rule 10 allows this form: "a Geometry choice fixed on anchors" (AUDIT_C I-5; gap 17).
- **Derivable:** the sizes 2/3 and −1/3 are not derived from G1. `unit_ratio_turns` shows the closing needs only that 3 does not divide m, the number of least returns in one proton charge, not m = 1. Derived candidate: the joint closing (gap 17 (ii)).
- **Used:** G1's charge line; central result 8's numbers (±1/3, ±2/3); the 57 quark results on Electric P5.
- **Admission test.**
  - (a): the table below.
  - (b): not a premise of general relativity.
  - (c): it is the premise audit's smuggled item 8, now named with its labels and anchors. What made it smuggled was that it was hidden inside G1. Named here, it is no longer hidden. This is the author's procedure (msg_1016 (a)), and the reading is the session's.
- **Safe because:** given the contents, two observations fix it exactly, and a third tests it (the census roster, below).

| Checked against | How | Outcome |
|---|---|---|
| A2 (electric charge in its internal space) | SA-8 gives the values the two share types carry on that space. | consistent |
| A3 item 5 (charge kept in every collapse); C4 (`decay_totals_kept`) | Whole hadrons: uud → 1, udd → 0. Neutron decay, udd → uud + e⁻ + ν̄: the change d → u is +1 = 2/3 − (−1/3), balanced by e⁻. Totals are kept. | consistent |
| A6; AN-8 (e = q_p) | The proton fixes 2q_u + q_d = 1. | consistent |
| G1 (`wave_exists_iff_wholeTurn`); `electric_thirds` | With q = (2u − d)/3, closing ⟺ 3 ∣ u + d. | consistent |
| G2 (granularity's whole values; electric charge as whole signed sectors) | Completed wholes have whole charge; a share's third closes only in threes. | consistent |
| G4 (the opposite charge from the one change) | The antishares carry −2/3 and +1/3, and whole antihadrons are whole. | consistent |
| Central result 8 (a lone ±1/3 or ±2/3 share fails its own test) | It uses SA-8's values. | consistent |
| SPIN-UNITS arithmetic (e^{iπN/3} = ±1 ⟺ 3 ∣ N) | The same divisibility. | consistent |
| The census roster (41 whole charges, 0 alarms; AN-8 constraints); Δ⁺⁺ = uuu → +2; Ω⁻ = sss with q_s = q_d → −1 (q_s = q_d is TYPE-EXTENSION, IMPORT; label F3 of QMC-1) | The test: every listed whole is whole. QMC-1's recount: 584 decoded contents, 1107 whole (Q, B) and 1183 electric returns, all admitted with 0 alarms. | consistent; the second observation that tests SA-8 |
| A1, A4, A5, A7, P0, G3, C1 to C3, C5, F1, OB-6, CB-6, the odds, the spine, FD, (L), SA-1 to SA-7 | No electric share values in them. | consistent |

**The draft line, at full strength** (`N9_REPLACEMENTS.md`, line 2): "charge comes in thirds that close only in threes: with the share charges 2/3 and −1/3 (SA-8), a combination's charge is whole exactly when 3 divides u + d (CONFINE-1, `electric_thirds`)."

### SA-9. WITHDRAWN (msg_1020): now EP-15 in Part 5

The author (msg_1020): "this doesn't agree with our forces overlap explantion of force when r=0 or is close to zero. It needs to go in the section of established physics which is not consistent with our physics." The math check and the weakened lines are in EP-15. v0.3's text of SA-9 is kept below, struck from the secondary axioms, so that the derivation and its consistency table stay on file for EP-15.

#### (Withdrawn text, v0.3) SA-9. The value of a pair's force: F = −dU/dd, beyond the waves' spread

- **Statement.** Where two bodies are farther apart than their waves' spread, the force on each has the value minus the change of the pair's potential-energy entry with the separation. The entry moves into the bodies' energies of motion, and the count is the same. This states the force's value. Its explanation is F1's: the offset that the overlap makes (msg_925).
- **Math (a derivation shown here; not in Lean; a proof to write).** Two bodies on a line, separation d = x₂ − x₁, in A's units.
  1. A3 items 1 and 3: H₁ + H₂ + U(d) is the same at every moment, with U the pair's one entry (`entries_count_once`, `potential_energy_counted_once`).
  2. A3 item 4: P₁ + P₂ is the same at every moment. With the measured force F_i := dP_i/dt, this gives F₂ = −F₁.
  3. SR-L14 with U-MOM: dH_i = V_i dP_i (`work_identity`).
  4. So 0 = d(H₁ + H₂ + U)/dt = V₁F₁ + V₂F₂ + U′(d)(V₂ − V₁) = (V₁ − V₂)(F₁ − U′(d)).
  5. For V₁ ≠ V₂: F₁ = U′(d) = −∂U/∂x₁, and F₂ = −U′(d) = −∂U/∂x₂.
  
  The direction along the line comes from S-I.
- **The pair's entry for gravity, at first order.** U(d) = −G m₁m₂/d (R7-5, `two_body_count_headline`'s `hfar`, from statement 5 (HINT), A3 and Newton's law far away). So F = G m₁m₂/d², attracting.
  - For one body this is exact in A's units: f·g = G𝓜/r² (`function_keeps_count`).
  - The offset of the odds gives −g at first order in the spread, on P-TICK2, P-SPREAD-TICK and P-LOCAL-READ (ODDS-5 `acceleration_candidate_held_eq_hold`, `Proofs/Odds/CurvedOdds.lean`). Converted into A's units, that is the same value.
- **The electric pair.** The form U = k q_A q_B/d is OBSERVED at laboratory separations (Coulomb; named, not read in). The interior null is observed at laboratory radii (Williams–Faller–Hill 1971). Our count does not give the electric entry:
  - the local factor of the electric overlap is not yet understood (`MATH_PASS_v0.1.md`, X-2);
  - its dependence on the two charges is open (AUDIT_C I-6: our algebra at fixed shapes gives √∣q_A q_B∣, while the observed form is the product; already surfaced, GAPS Part 1, item 10).
- **Source label.** FOLLOWS (from A3 items 1, 3 and 4, SR-L14 and U-MOM, with F := dP/dt as the measured force). The gravitational entry is at first order (R7). The electric entry is OBSERVED.
- **The step from F1's offset to dP/dt** is still gap 3. For gravity, ODDS-5's candidate covers it on its three candidate premises.
- **Domain.**
  - Separations larger than the waves' spread (d ≫ a), where the pair's entry is known.
  - Never carried to every d > 0 (EP-14).
  - Never read as energy "released" or "stored" (Part 3).
- **Used:** F1's level-2 lines b and c; central result 7's physical clauses; DIST-1's and PROJ-1's force values. Those chains are to be rederived through the offset (correction 4); SA-9 is their value.
- **Admission test.** (a): the table below. (b): not GR1 to GR7. (c): the smuggled item 2 was the gradient as the derivation, the mechanism of a force. SA-9 admits only the value, derived from A3.

| Checked against | How | Outcome |
|---|---|---|
| A3 items 1, 3 and 4 | SA-9 is derived from them (steps 1, 2 and 4 above). | consistent |
| A3 item 2 (A's units); G3; OB-6 | One body: f·g = G𝓜/r² = −d/dr(−G𝓜/r) per unit of the probe's count (`function_keeps_count`). | consistent |
| SR-1 (SR-L12, SR-L14); (L); SA-5 | It uses dH = V dP. | consistent |
| F1; `CollapseOffset`; ODDS-5 | F1 gives the mechanism, the offset. ODDS-5 gives −g at first order, the same value in A's units. Values only meet, with no second mechanism. | consistent |
| C1; central result 5 (forces at once) | F₂ = −F₁ at one moment is A3 item 4. Its time is not one frame's reading at both bodies (FD; D-7), inherited. | consistent; D-7 open |
| EP-10; `potential_energy_counted_once`; the trap (RC-11) | U is one entry, counted once. The twice-counted pair is not used. | consistent |
| EP-9; RC-13 (`pairForce`) | SA-9 derives F₂ = −F₁ from momentum. It does not assume pair forces. | consistent |
| Part 3 ("energy released or stored"; msg_925) | Stated as entries that move with the count the same. No store. | consistent |
| EP-14 (point sources) | SA-9 is limited to d ≫ a. | consistent |
| A1, A2, A5 to A7, P0, G1, G2, G4, C2 to C5, CB-6, the odds' headline, the spine, FD, SA-1 to SA-8 | No pair force in them, or (spine, FD) no clause SA-9 changes. | consistent |

**The draft lines** (`N9_REPLACEMENTS.md`, line 4) no longer cite SA-9 (msg_1020). The table above was v0.3's. Its row "EP-14 (point sources): SA-9 is limited to d ≫ a" is where the check failed: the limit was stated, not derived (EP-15, item 2).

## Part 3. Red-flag words

The author, msg_1007: "FLUX is a red flag word. It has no meaning in our geometry. ... So is "field". For us, both terms map to something else. They can never be used to explain something. We can add this to our list of red flag words." And msg_1008: "Mass is another "red flag word". ... we never use the word "mass" in an explanation of something."

**The rule for every word below.** The word may appear only:
- inside a quotation;
- as the literal name of a source, a file or a Lean definition;
- when this list is stating the conventional meaning.

It never explains anything. Each entry gives:
- the conventional meaning;
- what the word maps to in our Geometry, in math, or that it maps to nothing;
- why it explains nothing here;
- the words to use instead.

Where a Part 5 entry belongs with the word, it is named.

### flux

- **Conventional meaning.** The surface integral of a quantity's normal component through a closed surface, Φ = ∮_S g·dA. Gauss's law for gravity says it is the same, 4πG times the enclosed source, through every closed surface around the source.
- **In our Geometry (the math checked, as the author asked).** Take one body, outside L, and take the sphere of circumference 2πr.
  - The frame held at each place of the sphere reads the acceleration g = G(𝓜/f)/r²: OB-6 gives the count it reads, m(r) = 𝓜/f(r), and the law of gravity it writes is g = G m/r² (`oneBody_clock`, `LawOfGravity`).
  - Its sideways rulers are A's, so the sphere's area, summed from those frames' rulers, is 4πr².
  - The surface integral is therefore ∮ g dA = 4πG𝓜/f(r). It changes with r: it is 4πG times the count the frames on the sphere read.
  - Converted into A's units, the force on a held probe is f·g = G𝓜/r² (`function_keeps_count`). Then ∮ f g dA = 4πG𝓜 at every r.
  
  So where the surface integral is the same through every sphere, the reason is that the count closes (A3 item 3, `CountCloses`). Nothing else is behind it. (This derivation is shown here from OB-6's conclusions; it is not in Lean as one theorem.)
- **Why it explains nothing here.**
  1. As a test it passes a clock that no count gives: GRC-4 `closed_surface_test_passes_without_count` (the dipole clock), because a closed surface sees only the total inside it (EP-5).
  2. No frame reads it. Around a body every frame is one event (FR-6), and no surface of equal clock rate is one frame (FR-7). So the integral adds the readings of many frames; it is not any frame's reading (SA-4).
  3. The inverse square needs no flux. It comes from premise 1 with no flux (`inverse_square_from_premise1`) and from an overlap that falls off as 1/d (`inverse_square_from_inverse_distance`).
- **Instead.**
  - "The count each frame reads, 𝓜/f, and the same count in A's units."
  - "The gravitational force the frame at that place reads."
  - "The work along a path, F · dr" (FD).
  
  Surfaces themselves are fine: the author's premise 1 speaks of "two Gaussian surfaces", and answer 3 says "Any surfaces in the geometry above".
- **Part 5:** EP-5, EP-4.

### field

- **Conventional meaning.** A thing spread through space that holds energy and momentum, carries changes at the speed of light, and acts on bodies: the electromagnetic field, the gravitational field, and the "field energy" of general relativity's account (GR6).
- **In our Geometry.** It maps to nothing as a thing. Each use maps to something named:
  - for gravity, the clock rate f and the ruler B of the frame at each event (G3; OB-6);
  - for a force, the overlap of waves (F1; `no_overlap_no_force`);
  - for a property of a particle, its attribute in its internal space (registry 1.1 to 1.7).
  
  A value or a tensor at each place is mathematics: "a function of place", "a tensor at each place". msg_989's "Granularity is a tensor. It might be a tensor field." is in that mathematical sense.
- **Why it explains nothing here.** A field as a thing would hold energy or momentum. Here:
  - the bodies hold all the momentum, and clocks and rulers hold none (A3 item 4; the gravity paper);
  - energy is never released or stored (msg_925);
  - a change carried at the speed of light changes the total momentum at a moment (`delayed_force_changes_momentum`, EP-9);
  - the author, 7 November: "a "field" isn't a thing just like mass isn't a thing. Both are a collection of attributes. So, it can't have energy or a mass equivent."
  
  "Einstein's field equations" stays as a proper name in comparisons only.
- **Instead:** name the attribute; "the clock rate and the ruler at each place"; "the overlap".
- **Part 5:** EP-9, EP-4.

### mass

- **Conventional meaning.** One number per body. It is at once its resistance to a push, the source of gravity, its response to gravity, and its rest energy over c².
- **In our Geometry: a collection** (msg_1008: "It's a collection of other things (like inertia)"). Each part has its own math:
  - **Rest energy.** E₀ = Σ_s E_s, the sum of the stores' energies on the internal spaces (the published page "What "mass" is made of", Attributes, 27 November).
  - **Resistance to a push (inertia, registry 1.5).** E₀/C² for a body at rest, and H/C² = γE₀/C² in motion, with P = HV/C² (SR-L12, SR-L14; DERIVE_SR1 4.4). Held energy adds to it: light of energy U held in a box adds U/C² to the box's resistance to a push (LI-3 `light_box_inertia`, `Proofs/SR/LightInertia.lean`). Free light has no store of its own and carries momentum ∣P∣ = H/C (LI-1 `photon_momentum`). So "energy has inertia" is said without the word: held energy adds E/C² to the resistance to a push.
  - **The count that is the source of gravity.** 𝓜, the complete count (A3 item 1), read by each frame as 𝓜/f (OB-6).
  - **The gravitational coupling** (registry 1.6), with the receiver's own response λ_G (AN-9).
- **Why it explains nothing here.** Giving these one number is exactly what our results part from:
  - equal fall, which makes the coupling the same as the inertia (GR1, λ_G = 0; Part 6);
  - one count fixed far away for every frame (EP-7; known-false entry U-2);
  - inertia blind to energy (EP-3).
- **Instead:** rest energy E₀; inertia (the resistance to a push); the count 𝓜 (as the frame reads it, 𝓜/f); the gravitational coupling. Literal names stay as names: "point masses" in a quoted source, `S.M` in Lean.
- **Part 5:** EP-3, EP-7.

### the grid (msg_1009)

- **Conventional meaning.** A flat grid of coordinates laid over all the places, with one flat distance between any two of them, in which positions and distances are read.
- **In our Geometry: nothing physical.** `gridDist` on `E3` (`Proofs/FieldEquations/CurvatureForm.lean`, `SeveralBodies.lean`) is a mathematical construct with no physical counterpart. The author: "I think you're trying to describe a mathematical construct which does not exist." Readings are what exists: clock rates, circumferences, measured places, each the reading of the frame at that event, converted into the units of the frame of the calculation (A).
- **Why it explains nothing here.**
  - The sum on a flat grid with one body's rulers carried over cannot give both the readings beside the bodies and the count far away (`published_sum_cannot_give_both`, EP-10).
  - Where a force acts every frame is one event (FR-6), so no frame's rulers span a grid.
  - Results stated "in the grid" rest on it and are to be restated in readings: SB-4's sum (`several_bodies_F`), the held rulers CF-12, and the odds' "share per grid cell" (P-WAVE-KEPT). The flat-volume Born form is the same construct (EP-11).
  - "The frame of the calculation" keeps its name and means the frame A whose units every reading is converted into, never a grid.
- **Instead:** "the readings of the frame at each event (clock rate, circumference, measured place), converted into A's units".
- **Part 5:** EP-10, EP-11. Level 3: `RETIRED_CONSTRUCTS_v0.1.md`, RC-1 to RC-3.

### light cone (msg_988)

- **Conventional meaning.** The events that light from one event can reach, ∣Δx∣ = c∣Δt∣, one structure at each event for every observer, from one metric. Its spectral form is c∣k∣ ≤ ω (GR2′).
- **In our Geometry: nothing** (msg_988: "Our theory never discusses a light cone"). Its two jobs are done otherwise:
  - a limit on speed, by the speed ceiling at one place (CB-4 `speed_below_iff`; CB-6 `boundary_one_statement`);
  - which events a frame can be reached from, by the frame's causal boundary, κ_P(Q) = 0 (draft A7, CB-1).
- **Why it explains nothing here.** The cone is the same for every observer. Our boundary belongs to the frame and changes when the frame changes (central result 1; EP-8). Light read at C everywhere fails wherever a force acts (EP-1).
- **Instead:** "the frame's causal boundary"; "below C, at one place".
- **Part 5:** EP-1, EP-8.

### timelike, spacelike

- **Conventional meaning.** The sign of the one interval c²Δt² − ∣Δx∣² between two events, the same for every observer.
- **In our Geometry:**
  - at one place, a body's speed below C, ∣V∣ < C (CB-4);
  - inside a frame's causal boundary, κ_P(Q) > 0 (CB-1).
  
  The light-cone plan's family B finds 404 uses of "timelike" for ∣V∣ < C.
- **Why it explains nothing here.** It assumes one interval for every observer (the paper's A1) and the light cone.
- **Instead:** "∣V∣ < C at one place"; "inside, on, or beyond the frame's causal boundary".
- **Part 5:** EP-1, EP-8.

### process (msg_990)

- **Conventional meaning.** Something that happens and changes a system.
- **In our Geometry:** the collapse (A5; registry 2.1 to 2.3). msg_990: "Process is collapse. I don't ever want to use the word "process" because it is not define."
- **Why it explains nothing here.** It is undefined. Its use produced a finding that was false and has been withdrawn (the gaps list, N3).
- **Instead:** "collapse".

### pull (for gravity)

- **Conventional meaning.** Gravity attracts bodies across a distance.
- **In our Geometry:**
  - gravity acts through each frame's clock and rulers (G3);
  - the gravitational acceleration that holds a frame is g = c² d ln f/dℓ (premise 3's clock step);
  - the gravitational force on a body;
  - gravity is because of overlaps in M3,1 (msg_727).
- **Why it explains nothing here.** It blurs the force, the acceleration, and a "pull through a closed surface", which is a flux (msg_729: "it's not obvious what we mean by "pull"").
- **Instead:** "gravity"; "the gravitational force"; "the gravitational acceleration".
- **Part 5:** EP-5.

### energy "released" or "stored" (msg_925)

- **Conventional meaning.** Binding energy released in a reaction; energy stored in a field, a spring or curvature.
- **In our Geometry: a move of entries within the count, with the total the same.**
  - In a decay, the daughters' totals add up to the parent's (`decay_totals_kept`).
  - The collapse moves content and never removes it (C4; `collapse_keeps_of_conservation`).
  - The potential energy of a pair is one entry of the count, counted once (`entries_count_once`, `potential_energy_counted_once`).
  - A force is the offset of the collapse's centre (F1; correction 4).
- **Why it explains nothing here.** msg_925: energy is never released or stored. A store in clocks and rulers is against "clocks and rulers hold none" (A3 item 4).
- **Instead:** "the entry moves from … to …; the count is the same"; "the collapse moves content". Held energy, as in LI-3, is energy whose entry is in the body.
- **Part 5:** EP-9, EP-4.

### fit (say fix)

- **Conventional meaning.** To adjust constants until a model matches data.
- **In our Geometry:** an observation fixes a constant, and a second observation tests it (correction 12; `ANCHORS_v0.1.md`).
- **Why it explains nothing here.** "The fit is not a knob that can be turned. We can NEVER tune a know." (RL-131). A gap stays a gap (premise rule, point 11).
- **Instead:** "fix", "fixed by", with the anchor named.

### record (say observation)

- **Conventional meaning.** A lasting trace whose forming triggers collapse; a stored entry.
- **In our Geometry:**
  - for what was observed, an observation (label OBSERVED);
  - for the event, a collapse ("observation is really just collapse", RL-583);
  - for software, an entry.
- **Why it explains nothing here.** "A record isn't anything. It's just an observation that collapses the wave function." (K-142). The lasting-trace meaning is old physics that kept coming back (30 October).
- **Instead:** "observation", "collapse", "entry".

### weight (name the attribute)

- **Conventional meaning.** The gravitational force on a body, or a statistical weight in odds.
- **In our Geometry:**
  - the gravitational force on a body;
  - in the odds, the share or the local factor w (`odds`: p_i w_i / Σ_j p_j w_j);
  - for a wave's size, its overall scale.
- **Why it explains nothing here.** It merges inertia, gravitational coupling and the count, as "mass" does (GR1).
- **Instead:** "odds", "share", "local factor", "overall scale", or the attribute by name. The Lean name `favours_higher_weight` (F1) is a name, not an explanation.

### bookkeeping

- **Conventional meaning.** An account of quantities kept by convention.
- **In our Geometry:** the count, A3 (`CountCloses`). It is an axiom, not a convention (P0).
- **Why it explains nothing here.** "Don't use the word bookkeeping anywhere. ... We're not doing accounting here." (9 November).
- **Instead:** "the count"; "the conservation laws (A3)".

### stage (say the Geometry)

- **Conventional meaning.** A fixed background on which physics happens.
- **In our Geometry:** the Geometry, M3,1 (A1) with the internal spaces (A2), one of the three objects.
- **Why it explains nothing here.** It is an old term the project replaced (RL-561), and a passive background is not a load-bearing object.
- **Instead:** "the Geometry".

### mapping (bare)

- **Conventional meaning.** A correspondence between two sets.
- **In our Geometry, one of two things** (msg_83):
  - the coupling check: which parts of a system are coupled, and which can be solved on their own;
  - the step from constraints to the constants of the Geometry.
- **Why it explains nothing here.** Bare, it is undefined: "I never know what it means." (msg_83).
- **Instead:** "the coupling check", or "the step from constraints to constants". A mathematical function named with its domain and values is fine.

## Part 4. Tested, and placed elsewhere

- **LOCAL** (SR-1: S-H and S-I hold in the small where f changes from place to place). It is contained in (L) at that event. With (L) in the core, `hB` of SR-L19 rests on (L), BRIDGE (HINT) and premise 4 (FOLLOWS, PROSE ONLY).
- **Planck's relation for light** (L4, E = hν). It passes (a) to (c). It is not secondary, because it carries the gravity paper's statement 1 (the clock from the unit of energy) and registry 3.1's anchor. It stays in A4 with AN-1.
  - Its clause "one constant in every frame" follows for frames in uniform relative motion from L-7 with SR-L26 and O-LIGHT.
  - For frames held at different f, the observation that carries it is not named (inventory, L4).
  - Carried to internal modes it is not used: Part 6.
- **Newton's law far away** (L1). It is an anchor: AN-4 and AN-5. Its one universal G is GR1 (Part 6).
- **A3-M**, the count's inertia clause, P = χHV. It is a reading of A3 for the author (gap D-2). SR-L10, SR-L11 and SR-L19 need it, and so does EP-3.
- **S-H and S-I** (SR-1's readings of registry 1.0, gap D-1). They are inside (L): L-6 within a frame, and L-4. With (L) adopted, D-1 is closed in that form.
- **O-MERGE, O-MOTION, O-GLANCE, O-LIGHT.** These are observations. O-LIGHT is in SA-6 and AN-2. The others are constraints (`ANCHORS_v0.1.md`, constraints list).

## Part 5. Established physics that does not hold up in this work

This part is for careful readers. Every entry here has a contradiction that is shown: in Lean, or in a checked derivation. Each entry says four things:
1. the usual statement and where it is used;
2. the exact contradiction, in math, with the Lean that carries it;
3. its exact scope, where the usual statement still holds and where it fails, with nothing claimed beyond what our math shows;
4. how our physics differs, and the observation that would decide, where one is named.

Being standard proves nothing, and being new disproves nothing. Where an entry rests on a premise not yet confirmed, it says so.

### EP-1. "The speed of light is the same for every observer, everywhere."

1. **The usual statement.** Light moves at c in every frame. In textbook special relativity it is a postulate for frames in uniform motion, and it is often quoted as holding for any observer at any place.
2. **The contradiction.**
   - Each frame reads light at C at its own place (SA-6): B_d·dx/(f·dt) = C.
   - So its speed in A's units is dx/dt = C·f/B_d. The global form needs this to equal C, that is B_d = f, in every direction at every place.
   - In A's units it moves at C f/√(h(u, u)) along the grid direction u: C f² along the motion of the observer let go at rest at infinite distance and C f across it, on the rulers of R13. It is C in A's units exactly where f² = h(u, u). Its paths, for every clock rate and every rulers that are functions of the place alone: the null straightest paths of −C²f²dT² + h ([`light_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/FieldEquations.lean#L1111)).
   - Lean: `Proofs/FieldEquations/OneBody.lean`; `Proofs/Frames/GlobalForms.lean` (built, leanchecker exit 0: GL-1 `far_reads_local_light`, GL-2 `global_light_iff`, GL-3 `global_light_fails_near_body`, GL-6 `global_forms_iff_no_force`: the global forms hold exactly where no force acts). Full math: `SEC1_ALERT.md`, alert 1.
3. **Scope.** The global form holds exactly where the clock rate is the same at every place, where no force acts (FR-2). It fails only when carried to places where the clock rate differs. Textbook special relativity in its own setting is not contradicted. General relativity's own local clause also holds only the local form (comparison, IMPORT).
4. **How ours differs.** Light moves at C locally, on each frame's own clock and ruler (msg_1004). Gravity acts on light only through clocks and rulers (G3). An observation that reads the speed in A's units: radar echoes passing the Sun take longer than the flat distance gives (Shapiro 1964; named from memory, not read in).

### EP-2. "A frame's origin can be moved anywhere: space and time are the same at every place."

1. **The usual statement.** Space and time are homogeneous. Moving a frame's origin to any place gives an equivalent frame with the same clocks. This homogeneity is the base of the textbook derivation of the change of frame (after Ignatowski).
2. **The contradiction.**
   - Move the far frame A's origin to a place r near a body.
   - At v = 0 the relation is the identity (A(0) = E(0) = 1, D(0) = 0). So a clock of one make at rest there runs at A's rate: dτ_r/dt = 1.
   - A clock at the place x runs at dτ/dt = f(x) = exp(−I), with I the integral of f · dr along a path from x out to infinite distance, with the clock step on it, f > 0 and the integrand continuous on it and f → 1 at infinite distance: below 1 exactly where I > 0 ([`clock_eq_exp_neg_fdr_integral_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L138), [`clock_compare_one_iff_fdr_integral`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L89)), and below 1 at every place of a path out to infinite distance along which the acceleration that holds an observer on a platform, taken along the path, is positive ([`clock_lt_one_of_g_pos`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L103)).
     *Decided by the author's msg_1236 5 (b); Lean: `clock_eq_exp_neg_fdr_integral_path` and `clock_compare_one_iff_fdr_integral` (AnyClock.lean; both in Document 6's list, 6.1), `clock_lt_one_of_g_pos` (AnyClock.lean; Document 1's general Lean, not in Document 6's list); check: REV-7 (section 2.2, GENERAL; the path form is its scratch (6)) and REV-PAGES HELD-5 (this sentence against the public Lean). Marked by AXIOMS-B2, 6 December 2026: B2's change 4; this file becomes the source only when it is released.*
   - Also FR-6 `force_somewhere_no_open_frame`: where a force acts, no open set of the Geometry around that place is one frame. FR-7 `surface_patch_not_open`: not even a patch of one surface of equal clock rate.
   - Lean: `Proofs/Frames/FrameSizeND.lean` (FR-5 to FR-7); `Proofs/Frames/FrameSize.lean` (FR-1 to FR-3); OB-6; `Proofs/Frames/GlobalForms.lean` (GL-4 `global_frame_fails_near_body`, GL-5 `same_clock_iff_no_force`). Full math: `SEC1_ALERT.md`, alert 2.
3. **Scope.** The global form holds inside one frame, where no force acts on an interval (FR-2 `zero_force_same_clock`). It fails only when one frame is carried across places where a force acts. SR-L1 to SR-L26 stand as proved, on their hypotheses.
4. **How ours differs.** A frame is one event, or an open region with no work in any direction (FD). Near a body it is one event. Frame independence holds at each event and within each frame ((L)). The deciding observation: clocks at two heights run at different rates (Pound and Rebka 1960, read in: `LEAN\patterns\evidence\_fetched\PR`, net shift −(5.13 ± 0.51) × 10⁻¹⁵, ten standard errors from zero, with Chou 2010 and Bothwell 2022 beside it).

### EP-3. "Velocities add, and a body's inertia does not depend on its energy" (the Galilean change of frame)

1. **The usual statement.** x′ = x − vt, t′ = t. A body's inertia is the same at every speed, and heat adds nothing to it. This is Newtonian mechanics.
2. **The contradiction.**
   - Read A3's energy and momentum laws, with the count's inertia clause P = χHV, in every Galilean frame (`hE`, `hP` of SR-L11).
   - Then a body's energy is the same at every speed (`galilean_no_energy_of_motion`), so it has no energy of motion.
   - With O-MOTION (the energy of motion is not zero; OBSERVED), `galilean_excluded` proves False.
   - Lean: `Proofs/SR/FromConservation.lean`, SR-L11.
3. **Scope.**
   - The contradiction needs A3-M, the count's inertia clause, which is a reading of A3 not yet confirmed (gap D-2).
   - Without A3-M, Newton's mechanics keeps energy and momentum in every Galilean frame exactly (DERIVE_SR1 3.5, checked by script).
   - The Galilean change is the limit v²/C² → 0 of ours, since γ → 1 (SR-L12).
4. **How ours differs.** κ = 1/C² > 0, and H = γE₀ (SR-L12). Heat adds inertia E/C² (DERIVE_SR1 4.4). An observation that decides: a body's speed against the energy it delivers, near C (Bertozzi 1964; named from memory, not read in).

### EP-4. "Energy and momentum are conserved because the source has zero covariant divergence."

1. **The usual statement.** ∇_μT^μν = 0 follows from Einstein's equations and the contracted Bianchi identity, and it is general relativity's statement of conservation.
2. **The contradiction.**
   - `gr_test_passes_every_metric`: for every open set U of the four coordinates, every metric g whose components have three continuous derivatives on U, symmetric with det g ≠ 0 at every point of U, and every κ ≠ 0, the divergence of the source read from the curvature, T = G/κ, is zero on U, and the test passes there for it and for every source read from g by G = κT. So every such metric passes the test.
   - `gr_test_passes_and_amount_not_conserved` with `conservedOn_fixed_iff`: for every arrangement that does not change in time (G > 0, C > 0, 𝓜 > 0; κ ≠ 0; a clock rate f > 0 and a ruler h, symmetric and positive definite, both with three continuous derivatives on an open set V of places), the metric −C²f² dt² + h passes it, while, with one fixed number 𝓜 in every observer's law, A3's amount is conserved on a set D of moments and places exactly when f = 1 at every moment and place of D. `moving_gr_test_passes_and_amount`: the same for arrangements that change in time, without a term joining the time and a place.
   - These are P0's mathematics.
   - Lean: `Proofs/BianchiGeneral.lean`, `Proofs/General/DoesNotImply.lean`.
3. **Scope.** The result is shown for every metric of the class of `gr_test_passes_every_metric`, and the joined statement for every arrangement that does not change in time and for every arrangement that changes in time without a term joining the time and a place. It shows that the divergence law cannot tell a kept count from a broken one in that class. It does not show Einstein's equations false outside one body: our clocks satisfy them there (`oneBody_ricci_zero`; EC-4 `einstein_corrected`).
4. **How ours differs.** Conservation is A3 as defined: the complete count, each frame's reading converted, one total at every place. The definitional point is decided by the math. Between the two accounts across L, the deciding observation is HOR (not yet made).

### EP-5. "Conservation holds when the counted force through every closed surface equals the count inside."

1. **The usual statement.** This is Gauss's law for gravity, and Komar's integral in general relativity. In empty space it reads R₀₀ = 0: the Laplacian of the clock on the rulers is zero.
2. **The contradiction.** GRC-4 `closed_surface_test_passes_without_count` (`Proofs/GRConservation.lean`):
   - a clock with a point dipole at one body passes the test on the held rulers (`dipole_held_lapBeltrami`);
   - it has the same total at infinite distance (`dipoleClock_far_total`);
   - yet no frame's law, with the counts that frame reads, gives it (`dipole_fails_count_on_ray`);
   - the f · dr clock meets the same hypotheses (`fdr_passes_count_on_ray`).
3. **Scope.** As a statement about totals the test is not shown false. It is shown not to be enough: it passes forces that no count makes.
4. **How ours differs.** Each frame's law holds the counts that frame reads (A3 item 3). The author: "What is a flux? Our framework doesn't require it." (HINT). The math decides.

### EP-6. "Einstein's field equations follow from the conservation laws alone." (Known-false entry U-1)

1. **The usual statement.** A source with zero divergence, together with the Bianchi identity, gives G_μν = κT_μν.
2. **The contradiction.** Einstein's equations use an incomplete definition of conservation and do not agree with the complete conservation laws as properly stated (central result 4). Incomplete: their test, G_μν = κT_μν with ∇_μT^μν = 0, passes for every metric of the class (three continuous derivatives on an open set U, symmetric, det g ≠ 0 at every point of U) and every κ ≠ 0, so it puts no condition on the metric (`gr_test_passes_every_metric`). Do not agree: with general relativity's one fixed number 𝓜 in every observer's law (EP-7's usual statement), the test passes while A3 holds on a set of moments and places exactly where f = 1 (`gr_test_passes_and_amount_not_conserved` with `conservedOn_fixed_iff`; `moving_gr_test_passes_and_amount`). A source with zero divergence, with the Bianchi identity, does not give them: for every metric of the class, every κ ≠ 0, every Λ and every symmetric S whose components are differentiable and whose covariant divergence is zero on U, the source G/κ + S meets them at a point exactly when κS = Λg⁻¹ there (`every_divergence_free_source`; its instance S = c·g⁻¹ with κc ≠ Λ fails them at every point, `conservation_and_bianchi_do_not_give_einstein`); and c·g⁻¹ fails them for every κ and every Λ at once, κ = 0 included, at every point where G is not a multiple of g (`fails_every_kappa_lambda`), a class with members at every point (`members_fail_every_kappa_lambda`). Lean: `Proofs/BianchiGeneral.lean`, `Proofs/General/DoesNotImply.lean`, `Proofs/General/Members.lean`.
3. **Scope.** It is false as an implication. Einstein's equations themselves are not shown false outside one body: they hold there as a property of our result.
4. **How ours differs.** The corrected derivation (principles v0.4, section 5; EC-1 to EC-4). The math decides.

### EP-7. "The source's count is one number, fixed far away, the same for every frame." (Known-false entry U-2)

1. **The usual statement.** Einstein's derivation and Schwarzschild's solution write the source's count once, fixed by Newton's law far away, with one clock for every observer. These are the gravity paper's Section 5 (A1, A15, A17, A18) and Section 7, part 9.
2. **The contradiction.**
   - `hidden_static_constant_does_not_keep_count`.
   - `not_updated_count_fails`: a number fixed at the moment and place p and read at the moment and place q is off by exactly 𝓜(1 − f(q)/f(p)), which is zero exactly when f(p) = f(q); for places p and q at the same moment, joined by a path of observers on platforms, f(q)/f(p) = e^(−I), with I = ln(f(p)/f(q)) the integral of f · dr from q to p.
   - EC-2 `static_constant_fails_both`: the constant fails the count and Einstein's own R₀₀ = 0.
   - The worked fall: 0.5585 against 0.70711 (`frozen_reading_breaks_count`).
   - The spine, step 4 `step4_error_load_bearing`.
   - Lean: `Proofs/HiddenStaticConstant/`, `Proofs/EinsteinCorrected.lean`, `Proofs/Spine.lean`.
3. **Scope.** The constant fails at every change of frame with a nonzero f · dr. Outside one body at rest, Schwarzschild's solution already carries the function (`schwarzschild_holding_acceleration_carries_function`), so the exterior clocks, rulers and curvature agree. That agreement is the function's, not a confirmation of the constant.
4. **How ours differs.** The count each frame reads, 𝓜/f (`function_keeps_count`, `update_power_forces_one`). The deciding observation is SURF: a surface line of a compact body with 2G𝓜/(c²R) measured without general relativity. At L/R = 0.3445 it is 20.8% for the constant (n = 0) against 23.5% for the function (n = 1) (`redshift_fixes_power`). It has not been made.

### EP-8. "One event horizon at r = L for every frame" (GR5, the step under attack)

1. **The usual statement.** Schwarzschild's static form is carried inside r = L by a change of coordinates. Inside, r is the direction of time, and there is one event horizon for every observer.
2. **The contradiction.**
   - `schwarzschild_continuation_keeps_no_count` (T4.8, `Proofs/HiddenStaticConstant/Schwarzschild.lean`): for any ruler, the continued metric keeps no count inside L, while its own conservation holds there (`continued_source_zero`, `Proofs/GRConservation.lean`).
   - The one law keeps the count on both sides (`one_law_keeps_count`). Inside L the two squared speeds differ by exactly 2c²(L/r − 1) (`continued_minus_one_law`, `Damage.lean`).
   - The boundary belongs to a frame. For a frame travelling out with count e, the escape speed is c(1 − e²)/(1 + e²), and every r with L/(1 + e²) < r < L is reached (`BeyondL.lean`, `one_law_allows_inside`, `crossing_interval`).
   - For a frame held at a place, real and single readings are the same statement as "every body read moves below C" (CB-6 `boundary_one_statement`).
3. **Scope.**
   - Inside L only. Outside L the two agree.
   - The statement for a moving frame is not proved in `SpeedCeiling.lean` (its scope note).
   - Central result 1's "c for a frame falling in" is noted by the audit (GAPS Part 6) as not matching the paper, which gives c(1 − e²)/(1 + e²) for either direction.
4. **How ours differs.** Each frame has its own causal boundary, read by that frame (draft A7). The deciding observation is HOR: a photon from inside a named frame's threshold, received outside it. It has not been made.

### EP-9. "A change between separated bodies is carried at the speed of light."

1. **The usual statement.** The force on body 2 at time t is set by body 1's state at t − d/c (GR4; retarded forces).
2. **The contradiction.** `delayed_force_changes_momentum` (`Proofs/HiddenStaticConstant/Damage.lean`): a force that waits for light changes the total momentum at a moment. At every moment T, the forces taken at T add to zero for N bodies, Σ_i F_i(T) = 0 (`forces_at_one_moment_add_to_zero`; FIELD-1 `Moving.lean`); with the force on body i from the energy at body j taken at T − d_ij/C, the total momentum changes. This is against A3 item 4.
3. **Scope.**
   - The contradiction is with A3 item 4 as defined: the bodies hold all the momentum, and the forces at one moment add to zero. Its Lean builds in Newton's third law (`pairForce`). Whether "at once" stays inside A3 or is moved out and derived is question N8 (GAPS Part 2).
   - An account that gives momentum to something between the bodies is a different count.
   - "One moment" is not one frame's reading at both bodies (FD). Which frame's time it is, is not yet understood (D-7).
4. **How ours differs.** Forces act at once (central result 5; C1). The deciding observation: clocked onsets of local changes at separated sites, with latencies removed. It has not been made.

### EP-10. "Potentials add: each body's clock deficit adds on one set of rulers."

1. **The usual statement.** Φ = Σ_a −G𝓜_a/r_a, and a clock's squared rate is 1 + 2Φ/c², with one body's rulers carried over to the whole arrangement. This is flat Newtonian superposition read on clocks.
2. **The contradiction** (v0.6: the exact statement, on the author's yes to item 5 (c), msg_1236, in place of v0.5's mathematics at an order, which `SECONDARY_AXIOMS_v0.5.md` keeps). For an arbitrary distribution of energy whose totals inside regions have a read density ρ̃ (the density that the observers' curvature reads; it is never placed by assumption, msg_1214), at a moment (STUB-AT-ONCE), with h the rulers of the observers on platforms (every symmetric positive definite h for which the operator below is uniformly elliptic) and u = 1 − f, the integral of f · dr from the place out to infinite distance in A's units:
   - the law each observer writes (law (T)), in the labels of the places, is ∂ᵢ(Kᵢⱼ∂ⱼu) = −4π(G/C²)ρ̃ with K = √(det h) h⁻¹, and u → 0 at infinite distance; for the arrangement's own rulers, held as they are, it is linear in u;
   - so, for every division of the places into pieces Vⱼ and at every place x, exactly: 1 − f(x) = Σⱼ uⱼ(x), with uⱼ(x) = 4π(G/C²)∫_Vⱼ 𝒢_h(x, y) ρ̃(y) d³y, each term linear in its own piece's totals, and 𝒢_h the kernel (the Green's function) of the arrangement's own rulers, which is symmetric, 𝒢_h(x, y) = 𝒢_h(y, x);
   - what adds is 1 − f, each piece with its own term, on the arrangement's own rulers. What does not add is the rulers: each piece alone would have rulers of its own and a kernel of its own. The usual statement adds each body's deficit on rulers carried over, and that is not the term uⱼ.
   - Carried by `GR-Dec 3\doc6\derive\LAW_DERIVATION.md`, section 3, D0-K, on law (T) of its Step 6 (DERIVED from the author's hint that the curvature inside a region is determined by the complete amount inside it, HINT, msg_534, msg_641, msg_1214; Newton's law at infinite distance, D12, OBSERVED; A3.3 and SA-4, DEFINITION; the clock step, DERIVED, central result 12; mathematics: the Green's function and the maximum principle of a uniformly elliptic operator in divergence form, Littman, Stampacchia and Weinberger 1963, Grüter and Widman 1982; the check `law4_superposition.py`). Lean: to come (stub "field-equations", `Proofs/General/FieldEquations.lean`).
3. **Scope.**
   - Exact (v0.6): for every division of the distribution, at every place of the class (where an observer can be on a platform), for every rulers of the class.
   - What fails is the sum on carried-over rulers (CS-P15, UNTRACED). The sum F = 1 − q₁ − q₂ stated in the grid (`several_bodies_F`, on `gridDist`) has not yet been restated in readings (Part 3, "the grid").
   - Not shown: that general relativity's own two-body accounts fail. Weyl's static solution reads the potential energy twice, and in its own account the second share is its strut. For two bodies that nothing holds, general relativity's own count holds the potential energy once (both comparison, as `TwoBodyCount.lean` states them).
   - **Our own draft uses this sum.** G3's level-2 two-body line and step 9 of the corrected derivation rest on CS-P15. This is already surfaced (GAPS Part 1, item 4).
4. **How ours differs.** The count of the pair holds the potential energy once (R7-5). The deciding observation is TWO, a two-source torsion series or two-clock data with both positions. It has not been made.

### EP-11. "The chance of finding a particle in a region is ∫|ψ|² over its flat volume", carried into a region where clocks differ

1. **The usual statement.** This is the Born rule, per unit of flat volume (a cell of a flat grid; Part 3, "the grid"). In flat space it is Appendix A's `AA_2_11`.
2. **The contradiction.** `odds_greater_in_curved_space` (`Proofs/Odds/CurvedOdds.lean`):
   - on P-AA-SAMPLE, the odds are the share of physical volume, p_i w_i / Σ_j p_j w_j;
   - on the held rulers the factor is √det h = 1/f;
   - where the factor exceeds 1 at one option and is 1 elsewhere, that option's odds are strictly greater than its flat odds.
   
   So the flat-volume chance and ours differ wherever f ≠ 1.
3. **Scope.**
   - It rests on P-AA-SAMPLE (uniform sampling of physical volume), the gravity paper's own statement (its section on probability from curvature: "equal amounts of actual physical volume have equal probabilities of containing the collapse outcome"), not yet linked to an axiom. The author named this section as the odds' source (msg_994), and `CurvedOdds.lean` is its Lean.
   - **REGION-ACTION, a named premise beside P-AA-SAMPLE (UNTRACED). This file is its home** (msg_1101; `WHO_HOLDS_WHAT_v0.1.md`, section 7, Q3); the three object files point here.
     - **Statement** (`RegionAction`, `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\OddsJoin.lean`; its docstring): "REGION-ACTION: the action of the wave's part at option `i` is `c` times the option's physical volume, with one positive `c` for every option."
     - **Math (load bearing):** `RegionAction c b vol := 0 < c ∧ ∀ i, action (b i) = c * vol i`, with `action x = ∑ i, |x i|²` (the collapse library's action, `Basic.lean`, GT eq. (1)) and the physical volume vol_i = V · p_i · w_i (`PhysVolOfOption`: p_i the wave's own share at option i, w_i the local factor, 1/f on the held rulers).
     - **Label: UNTRACED.** The Lean, in its own words: "`RegionAction` (REGION-ACTION): a new named hypothesis, UNTRACED until it is derived." And: "Why the action of the wave's part at a place is its physical volume, up to one common positive factor, is not derived here; its derivation from the Geometry is not yet understood. Where the options of (a) are places of (b) is a reading of the options, not a theorem of this module."
     - **What rests on it: the odds' join.** `c3_odds_eq_f1_odds_iff`: with every option passing, on the chance premises `ChanceMerge`, `ChanceNonneg`, `ChanceCertain` (UNTRACED), the collapse library's odds and the forces' odds p_i w_i / Σ_j p_j w_j agree at every option exactly when REGION-ACTION holds for some c ("one odds exactly on REGION-ACTION", the module's title). Also on it: `filtered_odds` and `filtered_centre` (Granularity's filter enters as the wave's share restricted to the passing options), `region_odds` and `region_odds_flat`; through `filtered_odds`, MOMENTUM-1's odds after the filter (`collapse-from-observation\reports\MOMENTUM-1\RESULT.md`, FILTER-ODDS).
     - **On it, P-AA-SAMPLE is a theorem:** `sampling_of_region_action` (with every option passing, on the three chance premises and REGION-ACTION, the odds are each option's share of the physical volume, vol_i / Σ_j vol_j). The Lean: "P-AA-SAMPLE is then a consequence of (a)'s chance theorem, not a separate premise."
     - It is held here as a named premise, not as a secondary axiom of Part 2: the admission test and the consistency check ("How to read this") have not been run on it.
   - In flat space (w = 1) the two are the same (`AA_2_11`).
   - Quantum mechanics written with the proper volume in a curved region is not contradicted here (comparison, from memory).
4. **How ours differs.** The slower clock has the greater odds, and around one body the offset of the odds points toward the body (the ODDS headline; F1, C3). No deciding observation is named in the module.

### EP-12. "A lone fractional share cannot exist" (confinement; msg_1016 (b); G1's "lone share" line)

1. **The usual statement.** Quarks are confined: no particle with a fractional electric charge exists free. In the textbook this is a dynamical premise of colour confinement (inventory L16).
2. **The contradiction.**
   - Ours, on the domain D-JOINT: `Confinement.joint_support` (CONFINE-1) shows that the counter-rotating pair x = (n/3, −n/3, 0, …) passes the joint whole-turn test for every fractional third. With G1, `wave_exists_iff_wholeTurn`, that wave exists.
   - "Cannot exist" contradicts this on D-JOINT.
   - On D-SPACE, `separated_electric`: a separated ±1/3 share fails its own electric return, and passes only if 3 ∣ u + d with the other six returns equal to 1. That agrees with the usual statement.
3. **Scope.**
   - It holds on D-SPACE and fails on D-JOINT. Which domain is physical is not yet understood: msg_865 allows both, and registry 3.4 does not choose (inventory 4.3).
   - The observation agrees with the usual statement on both domains: Lee et al. 2002 found no drop with residual charge between 0.15 e and 0.85 e among 1.7 × 10⁷ drops (OBSERVED through the drag relation, L6; OC-6, on disk). D-JOINT allows such a share but does not require one to be prepared, so a finite null count does not decide between the domains.
   - Not shown: that a free fractional charge exists.
4. **How ours differs.** It is central result 8's wording: a lone share fails its own whole-turn test; it could exist only if the other six internal spaces supplied the opposite phase. The deciding observation: a found fractional charge whose opposite phase is carried by another internal space would select D-JOINT.

**The weakened draft line** (`N9_REPLACEMENTS.md`, line 1):
- **What is weakened:** "cannot exist" becomes "fails its own whole-turn test (D-SPACE); could exist only jointly (D-JOINT)".
- **Why (rule 9):** `joint_support` passes the joint test, and the domain is open.

### EP-13. "Every fermion–antifermion pair has intrinsic parity product −1" (msg_1016 (b); G4's parity line)

1. **The usual statement.** A fermion and its antiparticle have opposite intrinsic parities, ηη′ = −1. A pair in orbital state L has parity (−1)^(L+1). This is from QED and CPT, and it is read from positronium.
2. **The contradiction.** ANTI-P2 (`particle-patterns/ParticlePatterns/AntiParityDecide.lean`, `readings`):
   - with the quarter-turn mirror on the wave (`.wave`), the pair product is +1 for every harmonic;
   - with it on the mirror (`.mirror`), the product is (−1)^degree, and `odd_ground_verdict` gives the ground reading −1 exactly on `.mirror`;
   - `phase_on_wave`: a scalar on the antiparticle's wave alone keeps an ordinary mirror's eigenvalue, so the product is +1;
   - S4's real spin mirrors, 1 and det O, give +1 (README line 753);
   - on M-TURN (`mirrorSquare l M`, HINT msg_903, UNTRACED) with S4's reversal, ηη′ = (−1)^ℓ (`AntiParity.lean`, `s4_reversal_on_mturn`).
   
   So the usual ηη′ = −1 for every fermion pair contradicts the `.wave` reading and the real spin mirrors.
3. **Scope.**
   - It holds on `.mirror` and on M-TURN with S4. It fails on `.wave`. Which placement is physical is not yet understood (correction 9; msg_937: "We don't get to make this decision. It's what the math and observations tell us.").
   - Not shown: that QED's value is wrong.
   - **Checked (PQC-1, msg_1021; `POSITRONIUM_QED_CHECK.md`):**
     - No step of the QED reading contradicts our physics.
     - Two steps are now carried without a QED model: the polarimeter's sign, and the two-photon polarization character.
     - Three steps are not decided by our math:
       - the annihilating state's L = 0 and J = 0, since our math gives no pair entry;
       - parity carried through the annihilation (ζ), since A3 holds no parity, and how the pair passes into light is out of scope (registry 2.1);
       - the product form ηη′(−1)^L.
     - Positronium reads only ζ·ηη′ = −1. The line stays as weakened; the author decides what next.
   - **The observation.** Wu and Shaknov 1950 (OC-32, CITED; the counts are OUTSIDE, not on disk): positronium's two annihilation photons have correlated, perpendicular polarizations.
     - That reads as parity −1 for the ground state only through a QED model: the assignment of the orbital state L = 0 and the two-photon amplitude (L10, IMPORT).
     - Through that reduction it selects `.mirror` (`odd_ground_verdict`) and M-TURN with S4, and it excludes `.wave`.
     - Without the reduction, our math cannot yet compute the photons' polarization from either reading. How a pair's content passes into light stops at registry 2.1 (inventory 4.11).
4. **How ours differs.** The pair's parity depends on where the i sits. The deciding observation: a relative-parity reading of one fermion–antifermion system whose reduction does not pass through a QED model (README line 557).

**The weakened draft line** (`N9_REPLACEMENTS.md`, line 3):
- **What is weakened:** "a fermion pair has parity −1" becomes "−1 on the mirror placement and on M-TURN with S4; +1 on the wave placement".
- **Why (rule 9):** the −1 is derived only on those readings, and the choice among them is open.
- **For the author:** accepting the positronium reading through L10 as a constraint (rule 10, the first kind) would select `.mirror` and restore the −1 at full strength.

### EP-14. "The pair energy is k/d, and the force k/d², at every separation d > 0" (point sources; msg_1016 (b); F1's force lines and central result 7)

1. **The usual statement.** Newton's and Coulomb's point sources: U = −k/d and F = k/d² for every d > 0, down to coincidence. The shell theorem is carried below the radii where it was measured.
2. **The contradiction.**
   - The draft's cited Lean concludes for all r > 0:
     - `Projection.lean` `rearranged_force` (force Qk/r² for all r > 0, through `ExteriorRearrangement` for every shell radius);
     - `ElectricDistance.lean` `interior_null_forces_inverse` (an interior null on round shells of every radius R > 0 gives K = c + k/s for every s > 0).
   - Ours, against it:
     - `CollapseOffset`'s offset is s a²/(d² − a² + s d) (`inverse_square_from_inverse_distance`). As a weighted mean of a wave's places it never exceeds the half-width a.
     - `Projection.bounded_overlap_excludes_inverse`: for a finite-norm wave translated isometrically, the overlap cannot equal k/r + b (k ≠ 0) on the whole interval r > 0.
     - `Projection.round_overlap_slope`: inside an extended round source the outward force tends to zero at the centre for a bounded density.
     - `bodyForce_bound` (PROOF-3): at a body's centre, m(r)/r² ≤ K r/3.
     - `Projection.joint_separation`: a charge and its reflection at coincidence give zero projection, a defined state, where −k q²/d diverges.
3. **Scope.**
   - It holds for separations well beyond the waves' spread: gravity far from bodies; the interior null at laboratory radii (OBSERVED, Williams–Faller–Hill 1971). There the observed values hold. For one body, gravity's value is derived (OB-6, `function_keeps_count`). The gradient form F = −dU/dd is EP-15.
   - It fails at separations comparable to the spread, and at coincidence.
   - General relativity's point source continued to r = 0 is the same premise (rule 8; AUDIT_C I-2). The burden is on it.
4. **How ours differs.** A whole is a wave with a spread (A2 and the Forms), so its forces stay bounded. The deciding observation: readings at separations comparable to a whole's size, such as the proton's charge radius from scattering or from the Lamb shift (both OBSERVED through QED models).

**The weakened draft lines** (`N9_REPLACEMENTS.md`, line 4):
- **What is weakened:** the inverse square, which the cited Lean states at every d > 0, becomes "beyond the waves' spread".
- **Why (rule 9):** `bounded_overlap_excludes_inverse`, the bounded offset, and `bodyForce_bound`.

### EP-15. "A force is minus the gradient of the pair energy: F = −dU/dd" (msg_1020; the withdrawn SA-9; F1's force lines and central result 7)

1. **The usual statement, and where it is used.**
   - The force on each of two bodies is minus the change of the pair's potential energy with their separation: F = −dU/dd. The pair energies are U = −G m₁m₂/d for gravity and U = k q_A q_B/d for the electric pair.
   - In our documents it was the value of every pair force:
     - F1's level-2 lines b and c;
     - central result 7's physical clauses;
     - the eleven DIST-1 and PROJ-1 results.
   - v0.3 derived it (the withdrawn SA-9, Part 2):
     - A3 items 1 and 3 hold H₁ + H₂ + U(d) fixed, with U the pair's one entry;
     - A3 item 4 gives F₂ = −F₁ for F_i := dP_i/dt;
     - SR-L14 gives dH_i = V_i dP_i;
     - so 0 = (V₁ − V₂)(F₁ − U′(d)), and F₁ = U′(d) for V₁ ≠ V₂.
2. **The contradiction.**
   - **The derivation has no domain of its own.** Each step holds wherever the entry U(d) is defined. So it sets F = −U′(d) at every such d. v0.3 stated a limit, d ≫ a, but no step produces it.
   - **With the established entries, the force is unbounded near coincidence.** U ∝ 1/d gives |F| ∝ 1/d², which grows without bound as d → 0, and nothing is defined at d = 0.
   - **Our forces are bounded near and at coincidence** (F1; msg_984: "Our forces do shows that the the force at r=0 is defined"):
     - the overlap's offset is s a²/(d² − a² + s d) and never exceeds the half-width a (`CollapseOffset`, `inverse_square_from_inverse_distance`);
     - for a finite-norm wave the overlap cannot equal k/r + b (k ≠ 0) on all r > 0 (`Projection.bounded_overlap_excludes_inverse`);
     - inside an extended round source the outward force tends to zero at the centre (`Projection.round_overlap_slope`);
     - m(r)/r² ≤ K r/3 at a body's centre (`bodyForce_bound`);
     - a charge and its reflection at coincidence give zero projection, a defined state (`Projection.joint_separation`).
   - **So F = −dU/dd with the established entries contradicts our forces for d near zero and at d = 0.** This is the same Lean that carries EP-14. EP-14 is the entry's form k/d at every d; EP-15 is the gradient identity that turns that form into a force.
   - **The usual statement's reading is retired as an explanation.** It reads a force as an energy entry that "moves into the bodies' energies of motion", that is, a pair energy stored and released. msg_925 retires that reading (Part 3, "energy released or stored"). That part is a red-flag reading; the math contradiction is the one above.
3. **Scope.**
   - **Where the usual values hold:** separations well beyond the waves' spread.
     - Gravity far from a body: for one body the value is derived without this entry, f·g = G𝓜/r² in A's units (OB-6, `function_keeps_count`). ODDS-5 gives −g at first order in the spread, on P-TICK2, P-SPREAD-TICK and P-LOCAL-READ (`acceleration_candidate_held_eq_hold`).
     - The electric pair at laboratory separations, by observation (Coulomb, named and not read in; the interior null, Williams–Faller–Hill 1971).
   - **Where it fails:** near and at coincidence, as in EP-14.
   - **Point sources:** general relativity's point source continued to r = 0 rests on the same premise (rule 8; AUDIT_C I-2). The burden is on it.
4. **How ours differs.**
   - A force is the offset of the density centre that the overlap makes (F1; msg_925), and it is bounded everywhere.
   - The step from the offset to dP/dt is gap 3.
   - **Not yet understood:** whether the offset defines a pair entry U(d) whose slope equals the offset's force at every d, including d = 0. If it does, an identity of our own would carry these values.
   - The deciding observations are EP-14's: readings at separations comparable to a whole's size.

**The weakened draft lines** (`N9_REPLACEMENTS.md`, line 4, updated for msg_1020). Rule 9, in so many words:
- **F1, line b:** "the value −dU/dd of the pair's entry (SA-9)" is removed. The one-body value stays derived (OB-6).
  - **What is weakened:** the pair's force between two bodies, G m₁m₂/d², is no longer carried by an identity of ours.
- **F1, line c:** "with the value −dU/dd of the pair's entry (SA-9)" is removed.
  - **What is weakened:** the electric inverse square is carried by observation only, at laboratory separations.
- **Central result 7:** the value clauses now cite OB-6 for gravity and the observations for the electric pair. SA-9 is no longer cited.
- **DIST-1 and PROJ-1:** their eleven results that use −dU/dd are not carried until they are rederived through the offset.
- **Why:** the contradiction in item 2.

## Part 6. Established premises our work does not use or has not derived

None of these is shown contradicted. None carries a step here. Where a premise is general relativity's, the burden is on it (rule 8).

- **Equal fall, with one universal G and λ_G = 0 (GR1).**
  - Not derived. No conservation argument supplies λ_G = 0. Our units derive a release difference −C²λ_G(s₁ − s₂)∇T_ee.
  - It sits inside Cavendish's reduction of G (AN-4). The burden is on it.
  - Deciding: ALPHA-g 2023 (named, not on disk; the fall of antihydrogen, to about 20%); a differential release in a measured varying tide (cG_tide); a rotated held receiver, 1 + λ_Gχ/2.
- **One proper clock for every store (GR3).** Not derived. OWN-1 shows co-location alone does not give it (`warped_countermodel`). The burden is on it. Deciding: OWN-1's small-effect test.
- **General relativity's local clause: every mode and every body in every local frame satisfies ω² ≥ c²|k|², and none is beyond (GR2′; A2 with A3's locally measured c; formerly listed here as GR2).** Not used: no step rests on it. MIN-1's bound is restated through the causal boundary (CO-1, 2 December 2026). It rests on MIN-1's own premise CB-INSIDE: every mode of its registered packet is read inside or on the observer's causal boundary, ω_j² − c²‖k_j‖² ≥ 0 (`Packet.ReadInside`), UNTRACED for a physical packet. For c > 0 this is exactly the earlier |k_j| ≤ ω_j/c (`readInside_iff`; `minimum-scale/reports/CB-INSIDE/equivalence_check.lean`). This physics holds that a frame's causal boundary belongs to the frame, and reads what is beyond it in two imaginary values (premise 7; `beyond_two_values`). The burden is on the universal form. Deciding: an indexed mode timed and its wavelength measured on independently registered rulers; HOR.
- **The surface-integral law of premise 1 at every strength (P7; "flux" is a red-flag word, Part 3).** Not used: "What is a flux? Our framework doesn't require it." Premise 1 at every strength is open (inventory 4.9). EP-5 covers the closed-surface test.
- **General relativity's non-linear equations between bodies (A9).** Not shown to break a conservation law (principles v0.4, section 4, item 4, in so many words). The burden is on A9. Deciding: TWO.
- **One metric for every observer (the paper's A1), outside L.** It agrees outside one body and is not contradicted there. Inside L, see EP-8.
- **F = ma as the step from a force to an acceleration.** Not derived: F1 leaves open the step from the collapse's offset to an acceleration (gap 3). The one-body identity dH = V dP is derived (SR-L14), and it is not that step.
- **A force as the gradient of a pair energy, F = −dU/dd, as the explanation of a force.** Not used (correction 4, msg_925; Part 3, "energy released or stored"). Moved to Part 5 as EP-15 (msg_1020), where its contradiction is shown. Its point-source form at every d > 0 is EP-14. The eleven DIST-1 and PROJ-1 results that use it are to be rederived through the offset.
- **Newton's law of gravitation as an axiom.** Not used as an axiom. Far away it is an anchor (AN-4, AN-5); its one universal G is GR1.
- **Planck's E = ħω carried to every internal mode.** Not derived (gap 4). For light it is A4 with AN-1.
- **The path-integral phase e^(iS/ħ), and the Bohr–Sommerfeld condition (TRIP-PHASE).** Now a part of the standing-wave axiom (AXIOM, msg_1047; `AXIOM_STANDING_WAVES_v0.5.md`). It is not implied by the other premises (`tripPhase_not_implied`), which is why it is an axiom. It is therefore no longer one of this Part's premises, none of which carries a step: G1, G2, CONFINE-1, result 8 and MIN-1 rest on it, and the axiom's file lists them under "What rests on it". The line stays here as a pointer only (the controller's addition, 2 December 2026, so that the line agrees with this Part's opening sentence).
- **The Born rule as a postulate.** Not used: the square in a share is the action's own normalization (inventory, L16). EP-11 is the flat-volume form.
- **The textbook projection collapse** (one option survives and every other is emptied). Not used as physics, since the author's model rules it out (N5). The "Roll" of `CollapseAxiom.lean` and `ConservationAxiom.lean` has that form and is to be restated. That is not solvable until the collapse is fully defined.
- **The memoryless decay law.** Not derived.
- **Point counts carried to r = 0.** Moved to Part 5, EP-14, where its contradiction is shown.
- **The Standard Model's division of forces** (a weak force causes decay; a residual nuclear force). Not used. Decays are the collapse separating a particle's internal spaces (msg_968), and nuclei are held by overlap (msg_965). These are hints, with proofs to write.
- **QED's parity −1 for a fermion pair.** Moved to Part 5, EP-13, where it is checked by reading.
- **The quark model's fixed fractional charges.** Now SA-8, fixed on the proton's and the neutron's charges with the contents as IMPORT.
- **Confinement as a dynamical premise.** Moved to Part 5, EP-12.
- **A decaying parent's attempts counted on its proper time (C77); a phase set by proper time (C93); gravity carried by a spin-2 quantum; charge in the gravitational source through Einstein–Maxwell.** These are comparisons only, and none carries a step (inventory 1b). The burden is on each.
