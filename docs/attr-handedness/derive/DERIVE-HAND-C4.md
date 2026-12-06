STATE (Sun 6 Dec 2026, 01:28 PST by `date`; fix from 01:20): FIXED after CHECK-DERIVE-HAND-C4. All 19 corrections applied in the checker's words (record: section 12). P6 now FOLLOWS in the earned direction only ("every A ∈ SL(2,ℂ) is a change of observer"); the converse stays UNTRACED, carried by A-1e and L-1e, which are labelled "UNTRACED readings of the anchor's words, which carry the converse". "Exactly the maps that keep t² − κ|x|²" stated on LINEAR maps and κ > 0, with the two counterexamples and the guard for every κ ≥ 0. Rule 8 at Steps 0 and 6 rewritten as the check gives. The DOES NOT AGREE sentence corrected (an antilinear map also exchanges the two actions). Section 8: three statements PROVED by the check, C4-2 NOT PROVED (GAP named). Backup: `DERIVE-HAND-C4.md.before_fix`. NEXT: the controller's freeze (T3). Nothing else changed: no spec, no Lean root, no review; no `lake build`; no commit. First version's state line follows. STATE (Sun 6 Dec 2026, 00:38 PST by `date`, written from 00:07): DONE, first version, not yet checked. `check_words.py`: 14 hits, every one the word "rule" in a reference to a working rule (rule 7, rule 8, rule 11, the premise rule); none is a statement of the theory. THEORY_COMMON read; GR_PROMPT.md read. Checks: `scripts_c4\c4_checks.py`, 71 checks, all True (exact with sympy; 50 digits with mpmath), output `scripts_c4\c4_checks_output.txt`. The statements proposed for the freeze (section 8) elaborate against gemini's modules: `scripts_c4\DeriveHandC4Statement.lean`, compiled as a scratch copy with `lake -d LEAN\gemini env lean` (four warnings, each "declaration uses `sorry`"; the four definitions are complete). NEXT: the independent check (T2, CHECK-HAND-C4); then the controller's freeze of section 8 (T3). No Lean root, page, SPEC or other document was changed; no `lake build`; no commit.

# DERIVE-HAND-C4: two changes of frame along different lines make one change along one line followed by a turn, at every event and on every clock rate

Card C4 `change_of_frame_every_direction` of `docs\attr-handedness\SPEC.md` (3.4's P6; Claude; general relativity, since it touches the local clause A2; gemini root). Template T1 of `specs\THEORY_STEP_BRIEFS.md`. Written by DERIVE-HAND-C4 (Claude, Opus), 6 December 2026.

**Read, with the version.** `GR_PROMPT.md` (v0.1, states to 4 December 07:45); T1 and the COMMON block of `specs\SERIES_WAVE_1_MESSAGES.md`; `specs\THEORY_COMMON.md`; `PROOF_GATE.md` and `PREMISE_RULE.md`, whole; the SPEC, whole (state 5 December, 23:47). SR-1: the report `LEAN\gemini\reports\proofs\SR1_FromConservation.md`, whole, and `DERIVE_SR1.md` Parts 0 to 2 (`...\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\sr_from_conservation\`). `SECONDARY_AXIOMS_v0.6.md` (the source of truth, `LEAN\patterns\reports\unified\axioms_premises\`): Part 1 (FD and (L)), SA-2, SA-4, SA-5; `PRINCIPLES_DRAFT_v0.6.md`, the note to A1; `OBJECT_GEOMETRY_v0.1.md`, lines 48 to 59. The v0.7 candidate of the secondary axioms was read for comparison only; nothing here rests on it. Lean (read, not changed): `Proofs\General\Motion.lean` lines 1 to 706 (`moving_observer_reads`); `Proofs\General\Scale.lean` (`fallerF`, `fallerH`, `faller_split_place`, `fdrIntegral`, `bridgeFactor`); `Proofs\General\CircumstancesCounterexamples.lean` lines 1215 to 1456 (`boostNum`, `boostVel`, `variable_every_direction`); `Proofs\Frames\GlobalForms.lean` (GL-5, GL-6); and the draft of C3, `docs\general-batch-3\codex_draft\GeneralBatch3.lean` lines 286 to 300 and 485 to 751. The author's messages msg_609, msg_1002 and msg_1007 in the archive, whole. About 0.4 MB in all. Nothing of the first paper is used. No mathematics of general relativity is a premise of any step; general and special relativity appear only as the comparison side, in the rule-8 lines.

---

## 0. The result in brief

1. **Two changes along different lines.** At every event, for every κ ≥ 0 and every number n of distance coordinates: the change along the line of u₂ after the change along the line of u₁ is exactly the change along the line of one velocity w followed by a turn of the axes, B(u₂)B(u₁) = R(Q)B(w). The velocity is w = u₁ ⊕ u₂ = [u₁ + u₂/γ₁ + (κγ₁/(1 + γ₁))(u₁·u₂)u₁]/(1 + κu₁·u₂), with γ(w) = γ₁γ₂(1 + κu₁·u₂) and κ|w|² < 1. The turn Q acts only in the plane of u₁ and u₂, from u₁ toward u₂, by the angle θ with tan(θ/2) = τ₁τ₂ sin α/(1 + τ₁τ₂ cos α), where τᵢ = √κ γᵢ|uᵢ|/(1 + γᵢ) and α is the angle between u₁ and u₂. The turn is the identity exactly when κ = 0, or one change is zero, or the two lines agree. The premises are SR-1's change along one line, S-I (turning and reversing axes gives a frame), A-2 (the frame reached by two changes is a frame), and mathematics (Steps 1 and 2).
2. **Which maps the changes are.** Every composite of changes along lines and turns keeps t² − κ|x|² and the direction of time. For κ > 0, every linear map that keeps both is such a composite, R(Q)B(w), with Q and w unique (Step 3). With A-1 written in every direction (two frames of one state of motion at one event differ only in the directions of their axes, and every frame moves at a velocity with κ|w|² < 1), every change of frame at the event has this form. So (L)'s words, "the same function of their relative velocity and of the relative directions of their axes", get their mathematics: w and Q (Step 4). The group of changes in every direction, which textbook physics calls the Lorentz group, is no longer an IMPORT here. That every composite of changes along lines and turns is a change of frame FOLLOWS on SR1-LINE, S-I with E-R, A-2 and, for κ > 0, A3-M (Steps 1 to 3). That no change of frame lies outside them FOLLOWS on A-1e and L-1e, which, given those premises, are together equivalent to it (CHECK-DERIVE-HAND-C4, `rest_vel_iff_inside`): it is conditional on them by name. A-1e and L-1e are UNTRACED readings of the anchor's words, which carry the converse; so the converse stays UNTRACED with them. No step uses the textbook Lorentz group or any statement about light.
   *Narrowed (rule 9).* Claimed: the whole group of changes in every direction FOLLOWS on the premises of section 2. Now stands: the direction "every composite of changes along lines and turns is a change of frame" FOLLOWS; the converse "every change of frame is such a composite" is UNTRACED, because given SR1-LINE, S-I and A-2 it is A-1e and L-1e restated, and those are this derivation's writing. Why: the check proved the equivalence both ways (`rest_vel_iff_inside`), so the writing, not a step, carries the converse. Nothing proved is lost: (4.1) and Step 3's converse stand as mathematics on their hypotheses. Exactly the maps that keep t² − κ|x|² and the direction of time: this holds for LINEAR maps (SA-2's hypothesis) and for κ > 0 only (Step 3, with the counterexamples without either condition).
3. **The two-by-two form.** With κ = 1/C² and three distance coordinates, the changes with determinant one are exactly X ↦ AXA† on X = Ct·1 + x·σ, with A ∈ SL(2,ℂ). (Every X ↦ AXA† is a change of frame on Steps 1 to 3 and A-2, with K+ and REG-3.2, earned ((5.1)). That every change of frame with determinant one is such a map is (5.2), which rests on Step 4: on A-1e and L-1e, UNTRACED.) Each change is given by exactly ±A, and the changes compose as the matrices multiply. The commutation relations that C3 takes as named hypotheses, [J_i, K_j] = iε_ijk K_k and [K_i, K_j] = −iε_ijk J_k, are the infinitesimal form of item 1: two small changes along different lines leave a small turn, [k_i, k_j] = −κ ε_ijk r_k, which is zero exactly when κ = 0 (Step 5).
4. **On every clock rate f.** No step of items 1 to 3 uses the clock rate f of the event. So the composition, the form kept and the turn are the same at every event, read with each observer's own clocks and rulers, whatever f is there. Converted into A's units by any invertible conversion D at the event, the changes are DΛD⁻¹ and compose exactly as before. Taken together, for a D that converts times and distances separately, they take special relativity's form with one constant κ′ in every direction exactly when D converts the rulers alike in every direction; a D that mixes time and distance leaves no such form even with rulers alike in every direction (CHECK-DERIVE-HAND-C4, X10; correction 13 carried here). Then κ′ = κ/(f²λ²), with λ the ruler conversion, so they take it with A's own C exactly when fλ = 1. Where the conversion carries A's rulers, that is exactly where f = 1, where the integral of f · dr along a path from the event to infinite distance is zero. Through any chain of observers at the event, the clock rate f/γ(w) and the amount of energy in A's units are the same; the turn changes momenta and spins, never amounts of energy (Step 6).
5. **What it gives the handedness reading (3.4).** P6 is no longer IMPORT, in two parts: "every A ∈ SL(2,ℂ) acts as a change of observer" FOLLOWS (earned); "every change of observer with determinant one is such an A" stays UNTRACED with A-1e and L-1e, which carry it ((7a)). det P = 1 FOLLOWS. C3's brackets FOLLOW for every action of the doublet that composes (the doublet's own premise M1 stays UNTRACED). W(A, p) is the turn between the axes that the two observers set for the observer moving with the packet. W = 1 exactly when the change is along the line of p, so C3's test is an instance. For every observer O, h_O = −ŝ·d̂_O, where ŝ = u†σu is the spin direction and d̂_O is the direction of O's motion, both read by the observer moving with the packet in one set of its axes. So all observers whom the packet's own observer reads moving in one direction read the same h, those it reads moving in the opposite direction read −h, and observers it reads moving along other lines read values in between. Every mirror carries one boost action to the other (a mirror −Q up to the turn Q), and no complex-linear invertible map of one doublet does that. The antilinear map u ↦ σ_y u* does: σ_y A* σ_y = (A†)⁻¹ for every A ∈ SL(2,ℂ), and it keeps every turn. So a preference for one action is an asymmetry under the mirror and under that antilinear exchange alike. A preference for one s is therefore a mirror asymmetry, and the change of frame gives none (Step 7).
   *Corrected (DOES NOT AGREE in CHECK-DERIVE-HAND-C4, section 3.6).* Claimed: "no invertible map of one doublet does that". That was false as worded: the antilinear map above exchanges the two boost actions and keeps every turn. Now stands: no complex-linear invertible map does it ((7f), check D5). No preference results either way: the change of frame prefers neither action.
6. **Where it stops** (section 7). The mathematics of A-1 and L-1 in every direction is this derivation's writing of (L)'s words (A-1's own wording is SR-1's). Step 4 is the only step that uses it, and every statement about every change of frame at the event rests on Step 4: (i), (ii) and (v) ⇒ of section 8, (5.2), (7a)'s second part and (7e)'s "every observer". Given SR1-LINE, S-I and A-2, A-1e and L-1e together are equivalent to "every change of frame is R(Q)B(w)". The rulers' length form (E-R) sits inside S-I as read (gap D-1), and A1's "what "3,1" carries" is still to be defined. The observer on the platform enters through BRIDGE (HINT). κ > 0, and so the turn itself, rests on A3-M (gap D-2). Nothing here joins readings at different events (general relativity's A1; SR-1's D-7): that is untouched.

---

## 1. The author's words (HINT, word for word) and his setup

- The author (25 November 2026, msg_609), answering the line "So the proof rests on conservation plus two anchors you approved: every uniformly moving frame is valid, and special relativity at a point.": "Sure, but include the proof in an appendic that Special relativity obeys conservation laws. I'm pretty sure it does, and we can just ask Codex to do the proof. The reason is that EVERYTHING in the paper needs to be directly derived from conservation laws. It's the only way we can make sure we don't smuggle in an error."
- The author (1 December 2026, msg_1002): "This feels like an AXIOM that the laws of physics are not dependent on any specific frame of reference. My gut here is that we need to add this AXIOM, but put it properly (not my restatement)."
- The author (1 December 2026, msg_1005, as `SECONDARY_AXIOMS_v0.6.md` quotes it), on the size of a frame: "The easiest way to do this is to say that it exists at on point in space. The integral of f dot dr over any surface within the frame of reference must be zero".
- The author (1 December 2026, msg_1007), to the question whether FD and (L) are core or secondary: "1. core".
- The author (3 December 2026, msg_1198, answer 5, as PROOF_GATE quotes it): "we can have only one time coordinate and three distance coordinates. Let's mark that as a specifc, allowable specific case." And (msg_1196, answers 4 and 6): "allowed, but sketch out the proof showing it could be a general/arbitrary number of dimensions." and "Yes, but only as long as we explicitly make the transitive argument explicit and obvious."

**The setup, in the words on file, before any calculation** (PREMISE_RULE, item 10). (L), which the author put in the core (msg_1007), says, as `SECONDARY_AXIOMS_v0.6.md` 1.2 words it: "At every event, take any frame and any other frame in uniform relative motion there, each reading with its own clocks and rulers at that place." And: "The change between their readings is the same function of their relative velocity and of the relative directions of their axes, at every event and in every direction." The card asks three things: what two changes along different lines compose to; whether that holds on every clock rate f or only where f = 1; and what it gives 3.4. This derivation keeps the setup: frames at one event, each reading with its own clocks and rulers. (L)'s mathematics on file (its clauses L-1 to L-8) is written along one line of motion only. Its words "in every direction" and "the relative directions of their axes" have no mathematics on file. Step 4 writes them, and says so.

---

## 2. Premises, labels and the law list

Labels: DERIVED, OBSERVED, EXPLANATION, HINT, IMPORT, UNTRACED (PREMISE_RULE); FOLLOWS is SR-1's and the secondary axioms' label for a result proved from the axioms, the anchors, the registry and named observations. Results here are FOLLOWS. DERIVED in the strict sense (from the three objects and raw observations alone) is not claimed, because the chains end at (L), at axiom A3 and at registry 3.2.

| ID | The premise, as used here | Steps | Label and source |
|---|---|---|---|
| SR1-LINE | For a unit direction e and every v with κv² < 1: between a frame and the frame moving at v along e's line, with the sideways axes set as SR-1's 2.9 sets them, t′ = γ(t − κv x_e), x_e′ = γ(x_e − vt), and every reading across e is unchanged (SR-1's (2.9), (2.10)). The inverse is the change at −v (2.5, 2.6) | 1 | FOLLOWS in SR-1 on A-1, A-2, A-3, S-I and REG (Lean SR-L1 to SR-L5; the sideways readings of 2.9 are prose, "not a Lean target", SA-5; the joins between targets are prose, D-L1). At one event the change is linear as a derivative (SA-2), in place of S-H, as the FD table of `SECONDARY_AXIOMS_v0.6.md` says in its row on SR-1 |
| K0 | κ ≥ 0 | 2, 3 | FOLLOWS: SR-L6 `no_negative_kappa` (A-2, A-3, REG) |
| K+ | κ > 0 | 2 (a turn that is not the identity), 3 (the converse), 5, 7 | FOLLOWS: SR-L11 `galilean_excluded`, on A3-E (A3.1 at a meeting), A3-P (A3.4 at a meeting), A3-M (a reading of A3, gap D-2), O-MERGE and O-MOTION (OBSERVED) |
| REG-3.2 | κ = 1/C² | 5, 6, 7 | registry 3.2, the author's anchor |
| S-I (L-4) | Turning or reversing the axes of a frame at an event gives a frame | 1, 3, 4 | (L), clause L-4 (core, msg_1007). In SR-1, S-I is "registry 1.0 as read, unconfirmed" (gap D-1). L-4's mathematics on file is one reversal along the line of motion; turning the axes by every Q ∈ O(n) (`hturn`) is S-I read in every direction (SR-1: registry 1.0 as read, D-1), with E-R. |
| E-R | The turns and reversals of S-I are exactly the linear maps of the distance readings that keep the length the frame's rulers read, \|x\|² = x·x for an inner product (in n coordinates; three is the allowed specific case) | 1 to 7 | Inside S-I as SR-1 uses it (2.9's quarter turn and half turn presuppose it). A1's mathematics: "To define: the one object, and what "3,1" carries (GEO-T-3)" (`OBJECT_GEOMETRY_v0.1.md`, GEO-0). Part I's Lean takes the places as a real inner-product space (the class of `moving_observer_reads`). UNTRACED as physics |
| A-2 (L-3) | The frame reached by two changes is a frame | 1, 3 | (L), clause L-3 (core) |
| COMP | The change from O to O″ is the change from O′ to O″ after the change from O to O′ | 1 to 7 | MATHEMATICS: maps of the readings of one step compose |
| A-1e (`hrest`) | Two frames at the event of one state of motion (Λ(1, 0) = (a, 0)) differ only in the directions of their axes: Λ = R(Q) | 4 only | **UNTRACED: a reading of the anchor's words, which carries the converse** (with L-1e, given SR1-LINE, S-I and A-2, it is equivalent to "every change of frame is R(Q)B(w)": CHECK-DERIVE-HAND-C4, `rest_vel_iff_inside`). A-1's words in SR-1: "each state of uniform motion has a frame, unique up to its origin and the directions of its axes, made with clocks and rulers of one make at rest in it". The wording is SR-1's (UNTRACED as wording, not only as a split): the author's words in msg_609 are the line "every uniformly moving frame is valid", which he answered "Sure, but include the proof…"; "the relative directions of their axes" is in (L), core by msg_1007. A-1e carries, for two frames of one state of motion, three contents beyond a turn of the axes: their clocks tick alike, they share one synchronization, their rulers read alike (with E-R). Each is load bearing (CHECK-DERIVE-HAND-C4, X7). L-1's mathematics is written along one line; its writing in every direction here is UNTRACED as a writing |
| L-1e (`hvel`) | Every frame at the event moves relative to O at a velocity w with κ\|w\|² < 1, with its clock running forward | 4 only | **UNTRACED: a reading of the anchor's words, which carries the converse** (with A-1e, as in the row above). L-1 ("each relative velocity v with κv² < 1 has a frame") with SR-L5 (`coeff_eq_gam`: 0 < 1 − κv²); written in every direction here, UNTRACED as a writing. Its direction: L-1 on file says each velocity below the ceiling HAS a frame; L-1e says each frame HAS such a velocity, with its clock forward. A map whose inverse sends the time axis outside the forward set (for example the exchange of t and one distance reading) is excluded by `hvel` alone (CHECK-DERIVE-HAND-C4, X7) |
| SA-2 | At one event the change between two frames' readings is linear, as a derivative | 0 | SA-2 (MATHEMATICS as a hypothesis, with one everyday observation). Load bearing for "exactly the maps that keep t² − κ\|x\|²": without linearity that statement is false (Step 3, (3.3a); CHECK-DERIVE-HAND-C4, section 3.1) |
| FD | Where a force acts on a frame's probes, the frame is one event | 0, 6 | core (msg_1007); FR-5, FR-6 (`zero_work_zero_force_nd`, `force_somewhere_no_open_frame`, every real inner-product space) |
| A3.2 | An energy E read at a place comes to f·E in A's units, f the clock rate there | 6 | AXIOM A3, item 2 |
| M-4 | An observer at the event with velocity u relative to the observer on the platform there has clock rate f/γ(u) in A's units | 6 | `moving_observer_reads` (General/Motion.lean): PROVED, REVIEW PENDING, with its own labels |
| BRIDGE | The observer on the platform, on which a force acts, reads at its event as the frame of (L) that has its velocity there | 6 | HINT (the gravity paper's statement 4, as SR-1 labels it) |
| EN | A body at velocity w, read by O: H = E₀γ(w) and P = κHw (unit χ = κ) | 6, 7 | FOLLOWS in SR-1 along one line (SR-L12 `energy_function`, A3.1 and A3.4 at meetings; A3-M, gap D-2); the direction of P along w from S-I |
| M1 | The packet's doublet u, its turn action J_i = σ_i/2, and that its action composes with the changes | 7 | UNTRACED (SPEC 3.1, 3.4: P4, M1) |

**Every use of conservation**, by item. A3.1 (the amount of energy kept at a meeting) and A3.4 (momentum kept at a meeting at one place) enter only through K+ and EN, both by SR-1, with the reading A3-M. A3.2 and A3.3 enter only in Step 6, through A3.2 and M-4. Steps 1 to 5 use no conservation law beyond K+.

**The law list** (rule 7).

| Law | Label | What rests on it here | Passes? |
|---|---|---|---|
| "Every uniformly moving frame is valid", as (L) | an axiom of the core by the author's word (msg_1007); the anchor (msg_609) | every step | Axiom. SR-L23 and SR-L25 show that conservation alone does not carry it |
| The change of frame in every direction (textbook name: the Lorentz group; not used by any step) | In two parts. "Every composite of changes along lines and turns is a change of frame": FOLLOWS (Steps 1 to 3, A-2). "Every change of frame is such a composite": UNTRACED, carried by A-1e and L-1e (Step 4), to which it is equivalent given the rest | 3.4's P6; Part I's reading of `boostVel` (the first part only) | First part: criterion 1 on the premises of the table. Second part: not yet; goes to the author's law list with A-1e and L-1e |
| "Frames of one state of motion at an event share clock rate, synchronization and rulers" (inside A-1e) | UNTRACED (this derivation's writing; CHECK-DERIVE-HAND-C4, section 1) | Step 4, and through it every statement about every change of frame | Goes to the author's law list |
| "Every frame at an event moves below the ceiling, its clock forward" (inside L-1e) | UNTRACED (this derivation's writing; CHECK-DERIVE-HAND-C4, section 1) | Step 4, as above | Goes to the author's law list |
| The composition of velocities in every direction (`boostVel` read by observers moving at V; `addVel`) | FOLLOWS (Steps 2, 6) | CE-L3 (d) and `variable_every_direction` read it as "SA-5 for every direction, IMPORT reduced"; 3.5's β | Criterion 1, as above |
| The turn of two changes along different lines (textbook name: the Thomas–Wigner turn) | FOLLOWS (Step 2) | 3.4's W | Criterion 1, as above |
| H² − C²\|p\|² = E₀² for every direction of p | FOLLOWS (Step 7, from EN and Step 3) | C3's `hP6det` | Criterion 1 on EN; A3-M |
| A clock's rate at an event depends only on its velocity there, not on the force that holds it (textbook name: the clock hypothesis) | HINT (inside BRIDGE) | Step 6, for the observer on the platform only | Goes to the author's law list |
| The light postulate | not used anywhere | nothing | — |
| S-I with E-R | (L)'s L-4; registry 1.0 as read (gap D-1) | every step | As SR-1 left it |
| A3-M | a reading of A3 (gap D-2) | K+: that the turn is not the identity | As SR-1 left it |

**Unreviewed laws and imports the results rest on:** A3-M (κ > 0); S-I with E-R; A-1e and L-1e (UNTRACED readings of the anchor's words, which carry the converse "every change of frame is R(Q)B(w)"; Step 4 only, and every statement about every change of frame through it); SA-2's linearity (for "exactly the maps that keep t² − κ|x|²"); BRIDGE (Step 6, the observer on the platform only); M1 (Step 7 only). No IMPORT.

---

## 3. Notation and the class

- **Numbering.** A number in parentheses, such as (3.4), is an equation or item of this file. A number without parentheses, such as 3.4, is a point of the SPEC.
- **The event and its frames.** e is any event. A frame at e is an observer there with clocks and rulers of one make (A-1). The readings of a frame at e are the time and the n distance readings X = (t, x) ∈ ℝ × ℝⁿ of a step of a history through e. (The same change acts on a body's energy and momentum read at e: Step 7.) Each frame's readings are its own (SA-4).
- **The change** Λ(O → O′) takes O's readings of a step to O′'s readings of the same step. It is linear (Step 0).
- **The constant and the factor.** κ is SR-1's one constant of the change of frame. For a velocity u with κ|u|² < 1, γ(u) = 1/√(1 − κ|u|²) (SR-1's `gam κ |u|`; Part I's `energyFactor`).
- **The change along the line of u** (O → O_u, the frame moving at u that SR-1 and Step 1 set):

  B(u): t′ = γ(t − κ u·x), x′ = x + (κγ²/(1 + γ))(u·x) u − γ t u.

  For u ≠ 0, κγ²/(1 + γ) = (γ − 1)/|u|², so x′ = x + (γ − 1)(û·x)û − γtu. The coefficient κγ²/(1 + γ) is `boostNum`'s, and it is defined at u = 0 as well, where B(0) = 1.
- **A turn of the axes**, with or without a reversal: R(Q): t′ = t, x′ = Qx, for Q ∈ O(n) (E-R). The mirror is P = R(−1).
- **The class.** Every event; every f there; every κ ≥ 0 (κ > 0 where it is said); every n ≥ 1 distance coordinates (three is the allowed specific case, needed only for the two-by-two form of Step 5); every number N of observers at the event and every chain of N changes; every velocity below the ceiling κ|u|² < 1. No body, centre, number of bodies, chosen clock, power or region named by L is in a hypothesis, and no place is singled out: there is no difference between inside and outside L.

---

## 4. The derivation

### Step 0. The readings at one event, and why only there

By FD, where a force acts on a frame's probes the frame is that event alone (FR-6, `force_somewhere_no_open_frame`, in every real inner-product space). So the general statement is the one at each event, and at an event the change between two frames' readings is linear as a derivative (SA-2). Where no force acts on an open region, L-6 (S-H) holds there, and SR-1's 2.2 gives the same linear change over the region. Every step below is a statement about these linear changes at one event. It holds at every event.

**Rule 8.** *Premise touched:* special relativity's global inertial frames (one linear change of coordinates over all of space and time), and general relativity's local clause A2 in its region form ("in a small freely falling laboratory special relativity holds"). *Where it stops holding, by mathematics:* one linear change across a region holds exactly where the clocks of one make at rest at its places keep one rate. That is where the integral of f · dr between every two of its places is zero (`same_clock_iff_fdr_integral_zero`). Along a path, it is exactly where the force has no component along the path (GL-5 `same_clock_iff_no_force`), and on an open set of places, exactly where no force acts at all (FR-5, FR-6). Where a force acts, general relativity uses A2 to first order in the laboratory's size. That is an approximation, and the proof gate admits none. The burden is on A2's region form. Here the content is exact at each event. *Observation that could decide:* clocks of one make at rest at separated places of one laboratory on which a force acts, compared directly. Any difference in rate shows that the laboratory is not one frame. Clock comparisons at different heights are of this kind (named from memory; none read here; no number used). Such a comparison shows whether a laboratory is one frame; it does not decide between this derivation and general relativity, whose A2 is stated for a small freely falling laboratory and used to first order, and which (comparison side, not read) also gives different rates at different heights of a held laboratory. What would decide: this theory's computed rates of clocks of one make at rest at separated places of a freely falling laboratory, against general relativity's at every order. Not computed. For a freely falling laboratory, the same comparison across it (named; none on file).
*Narrowed (rule 9).* Claimed: clock comparisons at different heights are an observation that could decide. Now stands: they show whether a laboratory is one frame, and do not decide between this derivation and general relativity; what would decide is named above and is not computed. Why: both descriptions give different rates at different heights of a held laboratory (CHECK-DERIVE-HAND-C4, section 7). The mathematics of this step is unchanged and exact (FD, FR-5, FR-6, GL-5).

### Step 1. The change along every line

For every Q ∈ O(n) and every u:

  R(Q) B(u) R(Q)⁻¹ = B(Qu).  (1.1)

*Proof.* Put x = Q⁻¹y in B(u). Then t′ = γ(t − κu·Q⁻¹y) = γ(t − κ(Qu)·y), because Q keeps the inner product (E-R). And Qx′ = y + (κγ²/(1 + γ))((Qu)·y)Qu − γt Qu. γ depends on |u| = |Qu| only. Script check E1, with n = 3, 4 and reversals included.

For a unit e and any u ≠ 0 with direction û there is a Q ∈ O(n) with Qe = û: Q = 1 if û = e, and otherwise the reflection y ↦ y − 2((e − û)·y)/|e − û|²·(e − û). (Its factor (e − û)·e/|e − û|² × 2 = 2(1 − e·û)/(2 − 2e·û) = 1, so e ↦ e − (e − û) = û.) No dimension is needed for this. So

  B(u) = R(Q) B(|u|e) R(Q)⁻¹.  (1.2)

*Physics of (1.2), step by step.* From O, reverse and turn the axes by Q⁻¹: that is a frame (S-I). Change along e's line at the speed |u|: that is SR-1's frame (SR1-LINE). Turn the axes back by Q: that is a frame (S-I). The frame reached is a frame (A-2), and the change from O to it is the product (COMP), which is B(u). O reads its origin moving at u. So **the change along every line is a change of frame**, with the sideways axes set as SR-1 sets them on e's line. Also B(u)⁻¹ = B(−u), from SR-1's inverse on e's line turned by (1.2): each frame reads the other at the opposite velocity, in every direction.

**Rule 8.** *Premise touched:* special relativity's principle that space is the same in every direction, and its light postulate, which together give the textbook its group whole. Here only S-I and SR-1's line are used, and no statement about light. *Where it stops:* the light postulate is not used, so it has nothing to stop. S-I is a premise here too (gap D-1). *Observation that bears on S-I:* tests that the clocks and rulers at one place read the same in every direction (the Michelson–Morley and Hughes–Drever kinds; named from memory, none read).

### Step 2. Two changes along different lines: one change along one line, then a turn

**Theorem 2.** For every κ ≥ 0, every n and every u₁, u₂ with κ|uᵢ|² < 1, exactly:

  B(u₂) B(u₁) = R(Q) B(w),  (2.1)

  w = u₁ ⊕ u₂ = [u₁ + u₂/γ₁ + (κγ₁/(1 + γ₁))(u₁·u₂) u₁] / (1 + κ u₁·u₂),  (2.2)

  γ(w) = γ₁ γ₂ (1 + κ u₁·u₂),  κ|w|² < 1,  (2.3)

with Q ∈ SO(n). Q is the identity on every direction orthogonal to u₁ and u₂. Where u₁ and u₂ span a plane, Q turns that plane from u₁ toward u₂ by the angle θ with

  tan(θ/2) = τ₁τ₂ sin α / (1 + τ₁τ₂ cos α),  τᵢ = tanh(ηᵢ/2) = √κ γᵢ|uᵢ| / (1 + γᵢ),  (2.4)

where α ∈ [0, π] is the angle between u₁ and u₂, taken as triples of components (u₁ read by O, u₂ read by O₁ = O_{u₁}). Here u₂ is the velocity of O₂ as O₁ reads it, and w is the velocity of O₂ as O reads it. The readings of O₂ are those of O_w turned by Q: x₂ = Q x_w, t₂ = t_w.

*Proof, step by step.*

(a) *The composed velocity.* O₂'s origin has, per tick of its own clock, the readings (1, 0) in O₂. In O it has Λ⁻¹(1, 0) with Λ = B(u₂)B(u₁), and Λ⁻¹ = B(−u₁)B(−u₂) by Step 1. Now B(−u₂)(1, 0) = (γ₂, γ₂u₂), and

  B(−u₁)(γ₂, γ₂u₂) = (γ₁γ₂(1 + κu₁·u₂), γ₂[u₂ + (κγ₁²/(1 + γ₁))(u₁·u₂)u₁ + γ₁u₁]).

Its time part is (2.3). The ratio of its distance part to its time part is (2.2), since γ₁²/(γ₁(1 + γ₁)) = γ₁/(1 + γ₁). By Cauchy–Schwarz, κ|u₁·u₂| ≤ √κ|u₁|·√κ|u₂| < 1, so 1 + κu₁·u₂ > 0 and γ(w) > 0. The form is kept (Step 3, (3.1)), so 1 − κ|w|² = 1/γ(w)² > 0. (Checks A2 exact; E4 for every κ in n = 3, 4, 6.)

(b) *What is left is a turn.* B(w)⁻¹(1, 0) = B(−w)(1, 0) = γ(w)(1, w) = Λ⁻¹(1, 0), by (a). So ΛB(w)⁻¹ maps (1, 0) to (1, 0). It keeps the form F(t, x) = t² − κ|x|² (Step 3), so for κ > 0 it maps the readings orthogonal to (1, 0) in F, which are {(0, x)}, to themselves, and keeps κ|x|² there. So ΛB(w)⁻¹ = R(Q) with Q ∈ O(n). det B = 1 for every change along a line (check A1), so det Q = det Λ = 1. For κ = 0 the change is t′ = t, x′ = x − tu, and B(u₂)B(u₁) = B(u₁ + u₂) directly (check A6): Q = 1.

(c) *The turn acts only in the plane of u₁ and u₂.* For z orthogonal to u₁ and u₂, and so to w, which lies in their span, B(u)(0, z) = (0, z) for u = u₁, u₂, w. So Q z = z (check B, n = 3, 4, 5, 7).

(d) *The angle.* By (c) the turn acts in the plane of u₁ and u₂, and x ↦ √κ x carries every κ > 0 to κ = 1, so the angle is one computation in two distance coordinates, for every n. The two-by-two form of Step 5 gives it in two lines (5.4). It was checked exactly, as an identity in rational functions of τ₁, τ₂ and tan(α/2), with sympy (check A3, which also fixes the sense: from u₁ toward u₂). It was checked at 50 digits for random velocities (check C5).

(e) *When the turn is the identity.* For |τᵢ| < 1, 1 + τ₁τ₂ cos α ≥ 1 − τ₁τ₂ > 0. So θ is defined, and θ = 0 exactly when τ₁τ₂ sin α = 0: when κ = 0, or u₁ = 0, or u₂ = 0, or sin α = 0, that is, when u₁ and u₂ are on one line (check A4).

(f) *The other order.* B(u₁)B(u₂) has the composed velocity u₂ ⊕ u₁ = Q(u₁ ⊕ u₂): the same speed and the same γ, and directions that differ by the turn (checks B, all n).

**The general case, N changes (the transitive argument, made explicit as msg_1196 asks).** A composition joins two maps at a time, so the number two in Theorem 2 is the one the transitive argument needs, and only that. Let Λ_N ⋯ Λ_1 be any chain of N changes, each a change along a line or a turn. Suppose Λ_k ⋯ Λ_1 = R(Q_k)B(w_k). Then Λ_{k+1}R(Q_k)B(w_k) is again R(Q′)B(w′): use (1.1) to move the turn to the left, so that B(u)R(Q_k) = R(Q_k)B(Q_k⁻¹u), and then Theorem 2. By induction on N, every chain is one change along one line followed by one turn. A chain whose last frame moves with the first (w = 0) is a pure turn R(Q): the turn of a closed chain of changes.

**Rule 8.** *Premise touched:* the textbook's turn (the Thomas–Wigner turn; comparison only). Its premise there is the textbook group itself. *What the mathematics shows:* the turn exists exactly when κ > 0 and the lines differ. κ > 0 rests on A3-M through SR-L11; with the Galilean change (κ = 0), which A3-M excludes, there is no turn at all. So the turn is a consequence of A3-M (a body's momentum is its complete amount of energy times its velocity, times one constant), and not of any statement about light. *Observation that could decide κ > 0 directly through the turn, with no statement about light:* the precession of a carried spin produced by composed changes along different lines (Thomas precession). It enters the measured fine structure of atomic levels and the spin precession of particles held in storage rings (named from memory; no source read; no number used). Agreement with the textbook formula decides nothing.

### Step 3. For κ > 0, the composites of changes along lines and turns are exactly the LINEAR maps that keep t² − κ|x|² and the direction of time

Let 𝒢 = {R(Q)B(w) : Q ∈ O(n), κ|w|² < 1}.

(3.1) *Every element keeps F(t, x) = t² − κ|x|² and the direction of time.* For B(u): F(B(u)X) = F(X), from γ²(1 − κ|u|²) = 1 (SR-1's `gam_sq`). The check is A1, exact, with κ symbolic and every unit direction. R(Q) keeps F by E-R. The time part of R(Q)B(w)(1, 0) is γ(w) > 0.

(3.2) *𝒢 is closed under composition and inverse.* For composition: (1.1) and Theorem 2. For inverse: B(w)⁻¹ = B(−w), R(Q)⁻¹ = R(Q⁻¹), and (1.1).

(3.3) *The converse, for κ > 0.* Let Λ be linear, keep F, and have a positive time part of Λ(1, 0). Λ is invertible: it keeps a nondegenerate form, and n is finite. Λ keeps the forward set {F > 0, t > 0}, because that set is connected and contains (1, 0), whose image is in it; so Λ⁻¹ keeps it too. So Λ⁻¹(1, 0) = (a, aw) with a > 0, and F gives a²(1 − κ|w|²) = 1, so κ|w|² < 1 and a = γ(w). Then ΛB(w)⁻¹(1, 0) = Λ(γ(w)(1, w)) = (1, 0), and as in Step 2 (b), ΛB(w)⁻¹ = R(Q). So Λ ∈ 𝒢. The pair (Q, w) is unique: w is fixed by Λ⁻¹(1, 0), and then Q is fixed. (Check B2: products of random changes and turns, n = 3 and 5, each keeps F and decomposes so.)

So **for κ > 0, 𝒢 is exactly the set of linear maps that keep t² − κ|x|² and the direction of time** (textbook name: the orthochronous Lorentz group; comparison only; no step uses it). Its elements with det = 1 are those with Q ∈ SO(n). Linearity is SA-2's derivative at the event, a hypothesis (Step 0); it also gives continuity and keeps the zero step.

(3.3a) *The class, and why both conditions are needed* (CHECK-DERIVE-HAND-C4, section 3.1, X6). The statement holds on the class of LINEAR maps and for κ > 0, and nothing more:
- *Without linearity it is false.* Let φ be a continuous map from the readings to velocities with κ|φ(X)|² < 1. The map X ↦ B(φ(X))X keeps F at every X (each B does) and keeps the direction of time of (1, 0) (the time part of B(φ(1, 0))(1, 0) is γ > 0), and it is not additive, so it is not in 𝒢.
- *At κ = 0 it is false.* (t, x) ↦ (t, Mx) with M not orthogonal keeps t² (which is F at κ = 0) and the direction of time, and is not R(Q)B(w).
- *The guard for every κ ≥ 0.* The theorem of section 8 is stated for every κ ≥ 0, so its hypotheses must be met jointly at every κ of that class, κ = 0 included. The check proved that the set {R(Q)B(w) : Q ∈ O(n), κ|w|² < 1} meets all five hypotheses at once for every κ ≥ 0 (`c4_hypotheses_met_every_kappa`, CHECK-DERIVE-HAND-C4's `C4Proofs.lean`). At κ = 0 the set of form keepers does not meet `hrest` ((t, x) ↦ (t, 2x) fixes (1, 0) and is not a turn).

*Narrowed (rule 9).* Claimed (this step's heading as first written, and the brief's shorter wording): "the changes are exactly the maps that keep t² − κ|x|² and the direction of time". Now stands: for κ > 0, the composites of changes along lines and turns are exactly the LINEAR maps that keep both; that every change of frame is such a composite rests on Step 4 (A-1e, L-1e, UNTRACED). Why: the two counterexamples above. Nothing proved is lost: (3.3) was always stated for linear Λ and κ > 0, and (3.1), (3.2) hold for every κ ≥ 0.

(3.4) *The mirror.* P = R(−1) commutes with every turn, and P B(u) P = B(−u) (check A8, exact). So the mirror reverses every change along a line and keeps every turn.

(3.5) *The infinitesimal form of Step 2.* Write k_i for the derivative at zero of the change along coordinate line i (active sense, in the velocity), and r_i for that of the right-hand turn about coordinate line i. Then, exactly, for every κ (check A7):

  [r_i, r_j] = ε_ijk r_k,  [r_i, k_j] = ε_ijk k_k,  [k_i, k_j] = −κ ε_ijk r_k.  (3.6)

Two small changes along different lines differ, in the two orders, by a small turn. For κ = 0 they commute; for κ > 0 they do not. With J_i = i r_i and K_i = i k_i/√κ (κ > 0):

  [J_i, J_j] = iε_ijk J_k,  [J_i, K_j] = iε_ijk K_k,  [K_i, K_j] = −iε_ijk J_k,  (3.7)

which are C3's two bracket systems.

**Rule 8.** *Premise touched:* general relativity's A1 and A3 (one metric for every observer, read by ideal clocks and rulers, which has special relativity's form at each place). *What is shown:* at each event, in each observer's own readings, F is kept by every change. That is a consequence, and it is not a metric shared across events: nothing here joins the readings of different events. So A1 is not touched (as SR-1 section 5 and (L) say for one line). *Observation:* none decides this step against the textbook at one event. The difference lies in what is assumed (here (L) and A3-M; there the group, with the light postulate), not in a reading.

### Step 4. Every change of frame at the event is one change along one line followed by a turn

Let Λ = Λ(O → O′) be the change from O to any frame O′ at e. By L-1e, O′ moves relative to O at a velocity w with κ|w|² < 1 and its clock runs forward: Λ(a, aw) = (1, 0) for some a > 0. ΛB(w)⁻¹ is in 𝒞: B(w)⁻¹ = B(−w) is a change of frame (Step 1), and the composite is one (A-2). Since B(w)⁻¹(1, 0) = γ(w)(1, w), ΛB(w)⁻¹(1, 0) = (γ(w)/a)Λ(a, aw) = (γ(w)/a)(1, 0). So ΛB(w)⁻¹ is the change between O_w and O′, two frames of one state of motion at e. By A-1e it is R(Q), which fixes (1, 0), so a = γ(w) and

  Λ = R(Q) B(w).  (4.1)

So the set 𝒞 of changes of frame at e equals 𝒢: it contains 𝒢 by Steps 1 and 3 and A-2, and it lies inside 𝒢 by (4.1). **The two inclusions do not stand alike.** 𝒢 ⊆ 𝒞 is earned (SR1-LINE, S-I with E-R, A-2; no A-1e, no L-1e). 𝒞 ⊆ 𝒢 is UNTRACED: given SR1-LINE, S-I and A-2, the pair A-1e and L-1e is EQUIVALENT to it (CHECK-DERIVE-HAND-C4, `rest_vel_iff_inside`, proved both ways), so this step restates the writing and does not derive the converse. A-1e and L-1e are UNTRACED readings of the anchor's words, which carry the converse; the converse stays UNTRACED with them. No step uses the textbook Lorentz group. **This is (L)'s "the same function of their relative velocity and of the relative directions of their axes" written in mathematics:** the relative velocity is w, and the relative direction of the axes is Q, measured against the frame O_w that the change along w's line sets.

*With and without A-1e and L-1e* (the premise rule: say what the mathematics gives with a premise and without it). Without them, Steps 1 to 3, 5, 6 and 7 hold unchanged for every change that is a composite of changes along lines and turns, which is every change that 3.4 and Part I use. What is not shown without them is that no frame at e is reached otherwise.

**Rule 8.** *Premise touched:* general relativity's "every local frame" of A2, and special relativity's "every inertial frame". *Here:* the anchor's words (A-1, whose wording is SR-1's; (L)'s "the relative directions of their axes", core), written as mathematics in every direction; UNTRACED as a writing. Checked: given the rest, the writing is equivalent to (4.1), so it carries the converse rather than deriving it. *Observation:* none is needed. It is the meaning of "a frame of one state of motion, unique up to the directions of its axes".

### Step 5. The two-by-two form: the changes act as SL(2,ℂ) on X

Take n = 3 (the allowed specific case) and κ = 1/C² (REG-3.2). Let X = Ct·1 + x·σ, a Hermitian matrix with det X = C²t² − |x|² = C²F(t, x). For A ∈ SL(2,ℂ), let Λ_A: X ↦ AXA†.

(5.1) *Every Λ_A is a change of frame with det 1.* It is real-linear, keeps Hermitian matrices and keeps det, so it keeps F. The time part of Λ_A(1, 0) is tr(AA†)/2 > 0. So Λ_A ∈ 𝒢 (Step 3), and det Λ_A = 1 (SL(2,ℂ) is connected, and A = 1 gives 1; directly, det Λ_A = |det A|⁴). Since 𝒢 ⊆ 𝒞 by Steps 1 and 3 and A-2, Λ_A is a change of frame; neither A-1e nor L-1e is used.

(5.2) *Every change with det 1 is a Λ_A* (UNTRACED: it rests on (4.1), so on A-1e and L-1e, which carry it). By (4.1), Λ = R(Q)B(w) with Q ∈ SO(3). Then
- the change along w's line is Λ_{A_w} with A_w = exp(−ηŵ·σ/2) = √((γ + 1)/2)·1 − √((γ − 1)/2) ŵ·σ, where tanh η = |w|/C (check C1);
- the turn by θ about the unit m̂ (right-hand) is Λ_U with U = cos(θ/2) − i sin(θ/2) m̂·σ ∈ SU(2), and every Q ∈ SO(3) is such a turn (check C4: the U of the product acts on x·σ as the Q of Step 2).

So Λ = Λ_{U A_w}.

(5.3) *Unique up to sign, and composing as the matrices.* If AXA† = X for every Hermitian X, then X = 1 gives AA† = 1, so AX = XA for every Hermitian X: A commutes with σ_x, σ_y and σ_z, so A = λ1 (check D5), and det A = 1 gives A = ±1. So each change is given by exactly ±A. Λ_{A₂A₁} = Λ_{A₂}Λ_{A₁} by associativity. **The changes of frame with det 1 compose as SL(2,ℂ) on X**, which is the card's output.

(5.4) *The turn of Theorem 2 in this form.* With cᵢ = cosh(ηᵢ/2), sᵢ = sinh(ηᵢ/2) and Nᵢ = ûᵢ·σ, A_{uᵢ} = cᵢ − sᵢNᵢ, and N₂N₁ = cos α + i(û₂ × û₁)·σ. So

  A_{u₂}A_{u₁} = (c₁c₂ + s₁s₂ cos α) − c₂s₁N₁ − c₁s₂N₂ + i s₁s₂ (û₂ × û₁)·σ.

Write it as U·(p₀ − p·σ), with U = cos(θ/2) − i sin(θ/2)m̂·σ and p₀ > 0. Comparing the scalar part and the imaginary part along σ gives p₀ cos(θ/2) = c₁c₂ + s₁s₂ cos α and p₀ sin(θ/2) m̂ = s₁s₂ (û₁ × û₂). Divided by c₁c₂, that is (2.4), with the axis along u₁ × u₂ (checks C3, C5).

(5.5) *The brackets.* The generators of (3.7), read on X, are those of Λ_A. Any smooth action on one doublet that composes with the changes (M1) has, by differentiation at the identity, generators that obey (3.7). So C3's hypotheses (i) are (3.7), and they FOLLOW, given M1.

**Rule 8.** *Premise touched:* the page's P6 ("the change of observer A ∈ SL(2,ℂ) acting by X ↦ AXA†"), which was IMPORT, and the textbook's spinor law of change. *Here:* "every A ∈ SL(2,ℂ) acts as a change of observer" FOLLOWS on Steps 1 to 3 and A-2, with mathematics ((5.1)); "every change of observer with det 1 is a Λ_A" ((5.2)) is UNTRACED, carried by A-1e and L-1e through Step 4. Neither uses the textbook group or a statement about light. *Observation:* none needed beyond those of Steps 2 and 6.

### Step 6. On every clock rate f, and in A's units

(6a) *In each observer's own readings, at every event, the same.* Steps 1 to 5 use (L) at the event, SR-1's line, S-I, A-2, A-1e, L-1e, κ, and mathematics. No clock rate f, no conversion into A's units and no place enters any of them. (L) holds "at every event", with each frame "reading with its own clocks and rulers at that place". So Theorem 2, (2.1) to (2.4), (3.1) to (3.7), (4.1) and Step 5 hold at every event, whatever f is there, and on every clock rate f/γ that an observer at the event has in A's units (M-4). This answers the card's question: **the composition reads the same on every clock rate f, not only where f = 1**, in the readings that the observers at the event make.

(6b) *The clock rates through a chain of observers.* At e, let O_P be the observer on the platform (clock rate f in A's units). An observer O₂ reached from O_P by the change along u₁ and then the change along u₂ (u₂ read by O₁) moves relative to O_P at w = u₁ ⊕ u₂. Its clock rate in A's units is f/γ(w) = f/(γ₁γ₂(1 + κu₁·u₂)) (M-4 with (2.3)). The observer reached in the other order moves at Q(u₁ ⊕ u₂) and has the same clock rate. For N observers at e, each one's clock rate is f/γ(w_O) with w_O its velocity relative to O_P, whatever chain of changes reaches it. For N events, each has its own f, and nothing here joins them. The observer on the platform needs a force wherever g ≠ 0. That it reads at e as the frame of (L) that shares its velocity is BRIDGE (HINT).

(6c) *Converted into A's units.* Let D be the conversion at e of the platform's readings into A's units, converting times and distances separately: time t_A = aτ with a = 1/f (A3.2's clock rate), and the rulers by whatever map the arrangement gives at e. Then a change Λ reads in A's units as DΛD⁻¹, and (DΛ₂D⁻¹)(DΛ₁D⁻¹) = D(Λ₂Λ₁)D⁻¹: the composition, the turn of Theorem 2 as a group element, and the decomposition (4.1) are kept by every invertible D. Further:
- if D's space part is λ times an isometry O (rulers converted alike in every direction), then DB_κ(u)D⁻¹ = B_κ′(u′) with κ′ = κa²/λ² = κ/(f²λ²) and u′ = (λ/a)Ou (check E2). So the speed √(1/κ) = C reads C′ = Cfλ in A's units;
- taken together, the changes in A's units keep the form F∘D⁻¹ and, up to a factor, no other quadratic form. (Mathematics: the connected group of Step 3 keeps, up to a factor, only F, and conjugating by D carries that over.) So, for such a D, they keep a common form t² − k|x|² exactly when D's space part is a multiple of an isometry; a D that mixes time and distance leaves no such form even with rulers alike in every direction (CHECK-DERIVE-HAND-C4, X10). A single change along a particular line can keep such a form even then, for example a change along a line that D does not stretch. Check E3 gives a change that keeps none.

So **the changes, taken together, take special relativity's form with A's own C in A's units exactly when fλ = 1 in every direction at the event.** Where the conversion carries A's rulers (λ = 1), that is exactly where f = 1, which is where the integral of f · dr along a path from the event to infinite distance is zero (`clock_compare_one_iff_fdr_integral`, AnyClock.lean). Where Part I gives the rods, they differ along a family's motion and across it whenever the bridge's factor is not 1 (`joined_rods_from_bridge`: h = 1 + (Γ² − 1) n n). There, no single κ′ serves in A's units. Which family carries one set of rulers at a place, for an arbitrary distribution, is not yet understood (Motion.lean, header); (6c) holds for every D, so nothing here waits on it.

(6d) *Amounts of energy and momenta through a chain.* A's value of an energy that an observer O at e reads is f times the platform's reading, which is f times the time part of Λ(O → O_P) applied to O's reading (A3.2, EN). For a chain O → O′ → O_P, Λ(O′ → O_P)Λ(O → O′) = Λ(O → O_P) (COMP, with the turn included). So A's value is one number whichever observer at e made the reading. A turn R(Q) keeps the time part. So the turn changes no amount of energy in A's units (A3.1 to A3.3). It changes the directions of momenta (A3.4) and of spins. That is why the balances of `variable_every_direction` hold whichever way the changes are composed: one change of frame acts on every body at once, so the turn acts on every momentum of a balance alike.

**Rule 8.** *Premises touched:* general relativity's A2 ("in a small freely falling laboratory special relativity holds") with the equivalence principle that places it, and A1 (one metric whose local form is special relativity's). *What the mathematics shows:* (i) at each event, the content of A2 in every direction holds exactly, for every observer at the event, the observer on the platform included through BRIDGE. No "small" and no free fall is needed for it (Steps 1 to 5; FD). (ii) Written in A's units with A's C, the changes taken together keep special relativity's form exactly where fλ = 1 in every direction, and with A's rulers, exactly where the integral of f · dr to infinite distance is zero (6c). (ii) is a statement in A's units. A2 is a statement in the laboratory's own clocks and rulers, where (i) holds exactly, so (ii) does not mark a place where A2 stops holding: it says where the far observer may write special relativity's form with its own C. Along a stretch of places that holds one place with clock rate 1 (GL-6's hypothesis `hf₀`), this is GL-6 `global_forms_iff_no_force` (the global forms hold exactly where no force acts). (iii) Nothing here joins events. General relativity's step from the frames at each event to one metric for every observer (A1), and on to one boundary for every frame, is untouched by C4: the burden on A1 stays where SR-1 and the secondary axioms left it. *The clock hypothesis* (that a clock's rate at an event depends only on its velocity, not on the force that holds it) enters only through BRIDGE, for the observer on the platform. It is HINT here, on the law list. *Observations that could decide:* (a) for (ii), the speed of light as the frame of the calculation reads it at a place with f ≠ 1, C f² along a path (GL-1; EP-1 on file; the delay of light that passes a body is of this kind; named, comparison). On the comparison side (textbook, not read) the far observer of the textbook solution also reads light along the radius at C f², so (a) does not decide between them. Nothing on file decides between this derivation and general relativity for (ii). (b) For the clock hypothesis, clocks of one make with the same velocity at one event but held by different forces, compared (lifetimes of particles held on circular paths at large accelerations; named from memory, none read). (c) For (i) at f ≠ 1, the turn of Step 2 read where f ≠ 1. Both theories say it is the same, so no reading decides between them there; agreement is not a result.
*Narrowed (rule 9).* Claimed: (ii) shows where A2 stops holding in A's units, for any invertible conversion D, and (a) could decide. Now stands: (ii) is exact mathematics, with A's own C, for a D that converts times and distances separately; it says where the far observer may write special relativity's form with its own C, and it does not mark where A2 stops, because A2 is about the laboratory's own clocks and rulers, where (i) holds exactly. (a) does not decide, and nothing on file decides for (ii). Why: CHECK-DERIVE-HAND-C4, section 7 and X10. Nothing proved is lost: (i), (6a), (6b), (6d) and the conjugation identity κ′ = κ/(f²λ²) stand unchanged.

### Step 7. What it gives the handedness reading (3.4)

The packet has rest energy E_rest > 0, and an observer O reads its momentum p ≠ 0 and energy H. In C3's notation, P(p) = (H·1 + C p·σ)/E_rest, L(p) = P^{1/2} = exp(ηN/2) with N = p̂·σ, and W(A, p) = L(Ap)⁻¹ A L(p).

(7a) **P6: FOLLOWS in the earned direction; the converse stays UNTRACED.** "Every change of observer A ∈ SL(2,ℂ) acting by X ↦ AXA†" is Step 5. P6 leaves the IMPORT label in two parts. "Every A ∈ SL(2,ℂ) acts as a change of observer" FOLLOWS on SR1-LINE, S-I with E-R, A-2, K+ (A3-M) and REG-3.2 ((5.1)). "Every change of observer with determinant one is such an A" ((5.2)) FOLLOWS on these and on A-1e and L-1e, UNTRACED as writings, which given the rest are equivalent to it; it is conditional on them by name. On the page and in the SPEC's law list, "local special relativity in every direction (IMPORT until C4; AS-L)" becomes FOLLOWS in these two parts, with the unreviewed items of section 2. Neither part uses the textbook group or a statement about light. Since A-1e and L-1e are UNTRACED readings of the anchor's words and carry the second part, its label is UNTRACED: given SR1-LINE, S-I and A-2 it is their restatement (`rest_vel_iff_inside`).
*Narrowed (rule 9).* Claimed: "P6 FOLLOWS" (both directions, Step 5). Now stands: FOLLOWS for "every A ∈ SL(2,ℂ) is a change of observer"; UNTRACED for "every change of observer is an A". Why: the check proved that, given `hSR1`, `hturn` and `hcomp`, `hrest` ∧ `hvel` is equivalent to "every member of 𝒞 is turnOf Q ∘ alongLine w", so the writing does the work for the converse (CHECK-DERIVE-HAND-C4, section 3.3). Nothing proved is lost: every statement of Step 5 stands as mathematics on its hypotheses, and the uses that 3.4 and Part I make of the changes (composites of changes along lines and turns) rest on the earned direction.

(7b) **det P = 1 FOLLOWS.** By EN, a body's (H, C²P) are E₀ times the readings of its history per tick of its own clock, E₀γ(1, w). So they change by the same Λ as the readings, and F gives H² − C²|P|² = E₀² for every observer and every direction (Step 3); EN alone gives it in each frame, since H = E₀γ(w) and P = κHw give H² − C²|P|² = H²(1 − κ|w|²) = E₀². That is C3's `hP6det`, det P = (H² − C²|p|²)/E_rest² = 1.

(7c) **C3's brackets FOLLOW**, given M1: (3.7) with (5.5).

(7d) **W is the turn of the axes of the observer that moves with the packet.** L(p) is the change from the readings of the observer O_p that moves with the packet (its axes set from O by Step 1) to O's readings. So W(A, p) is the change from O_p to O_p′ (O_p′'s axes set from O′). Both move with the packet, so by Step 4 W is a turn: W ∈ SU(2). (C3's `W_special` proves this as mathematics; here it has its reading.) Write A = U A_w (Step 5). Then W(A, p) = U·W(A_w, p) (C3's `W_comp`, with W(U, ·) = U for a turn), and by Theorem 2 (e), W(A_w, p) = 1 exactly when w and p are on one line, or w = 0. C3's test "collinear A gives W = 1" is this, as an instance. Both doublet actions, s = ±1, give the same W (check D7).

(7e) **The handedness reading depends on the observer through one direction only.** Let ŝ = u†σu be the spin direction that O_p reads, and let d̂_O be the direction in which O_p reads O moving, both in O_p's axes as set from O. Then, for every observer O′ reached by any change A ∈ SL(2,ℂ) (that every observer at the event is so reached is (5.2), UNTRACED with A-1e and L-1e):

  h_{O′} = (Wu)† N(Ap) (Wu) = −ŝ·d̂_{O′},  (7.1)

where d̂_{O′} is the direction in which O_p reads O′ moving, in the same axes. For O itself, d̂_O = −p̂ and h_O = ŝ·p̂ (checks D3, D4: 40 random packets, spins and changes, at 50 digits). So h is a reading of the pair (the packet, the observer's direction as the packet's own observer reads it):
- every observer whom O_p reads moving along one direction reads the same h;
- an observer who overtakes, which O_p reads in the opposite direction, reads −h (the SPEC's 3.4 statement, an instance);
- a turn of the observer's axes leaves h unchanged;
- observers whom O_p reads moving along other lines read every value between −|ŝ| and |ŝ|, continuously.

(7f) **The mirror exchanges the two boost actions.** By this file's (3.4), every mirror (det R = −1) keeps the generators of turns and reverses the generators of changes along lines. So it carries the action K_i = s(i/2)σ_i to −s. On X it carries Λ_A to Λ_{(A†)⁻¹} (check D6). So **a doublet with one boost action is carried by every mirror into the other action** (a mirror −Q up to the turn Q). No complex-linear invertible M on one doublet keeps every σ_i and reverses every K_i, because M would commute with every σ_i and so be a multiple of 1 (check D5). An antilinear map does: u ↦ σ_y u* gives σ_y A* σ_y = (A†)⁻¹ for every A ∈ SL(2,ℂ), so it carries the s = +1 action to the s = −1 action, and σ_y U* σ_y = U for every U ∈ SU(2), so it keeps every turn (CHECK-DERIVE-HAND-C4, section 3.6, M4; the identity is exact). So the mirror is not the only exchange of the two actions. The change of frame (Steps 1 to 5) gives no preference between s = +1 and s = −1, so a preference for one is an observed asymmetry, under the mirror and under this antilinear exchange alike, and C4 neither gives nor excludes one. This agrees with the SPEC's 3.5 ("the seven spaces do not force a preference") and leaves ODD-SHARE (3.6) as it is.

(7g) **β = tanh η = v/C in 3.5 and 3.8** FOLLOWS: along the line of p, the changes compose with no turn and the rapidities add (SR-L7 `gam_compose`; Theorem 2 on one line).

**Rule 8.** *Premise touched:* the textbook's statement that the helicity of a packet with rest energy differs between observers (agreement, comparison only), and the premise of the textbook's weak coupling, that the hand enters as a coupling to one chirality, put in (the SPEC's X3). *What the mathematics shows:* which of the two actions a packet carries is mirror-odd and is not fixed by the change of frame (7f). So the burden of a preference is on that coupling premise, as the SPEC's X3 says. *Observations that could decide:* for (7e), one packet's helicity read by observers moving along different lines relative to it (none on file); for (7f), the SPEC's MATCHED-OVERLAP comparison (not yet made).

---

## 5. The instances (each a substitution into a general result; no number)

- **SR-1's one line (the card's test).** For u₁ = v₁e and u₂ = v₂e, Theorem 2 gives w = ((v₁ + v₂)/(1 + κv₁v₂))e, γ(w) = γ(v₁)γ(v₂)(1 + κv₁v₂) and Q = 1. These are SR-L7's composition, `compose_inside` and `gam_compose` (check A5, exact). The Lean instance `addVel_line` of section 8 states it. `addVel_line` is also a step of (iv) over every line (its "one line ⇒ Q = 1"). The Lean writer keeps that step in the general file and states `addVel_line` in the instance file, with its docstring beginning "Instance of `change_of_frame_every_direction`", or the controller labels it a step under the gate's point 7.
- **C3's collinear test.** W(exp(rN/2), p) = 1 (`collinear_test`) is (7d) with w on p's line.
- **Part I's velocity in every direction.** `boostVel κ V w` is the velocity that B(V)(1, w) reads: B(V)(1, w) = (γ_V(1 − κV·w), `boostNum κ V w`), and their ratio is `boostVel κ V w`. So the reading "SA-5 for every direction, IMPORT CS-P11 reduced on a line by SR-1" of `boostVel` in CE-L3 (d) and in `variable_every_direction` is, by Step 1, FOLLOWS in every direction.

---

## 6. Where the premises of general and special relativity stop holding (rule 8, all steps)

| Step | Premise touched | Where it stops holding, and by what | The observation that could decide |
|---|---|---|---|
| 0 | Special relativity's global inertial frames; general relativity's A2 in its region form | One linear change over a region holds exactly where the integral of f · dr between all its places is zero, that is, where no force acts (`same_clock_iff_fdr_integral_zero`; GL-5; FR-5, FR-6). Elsewhere A2 is used to first order in the size, an approximation | Clocks of one make at rest at separated places of one laboratory on which a force acts, compared (named, none read): they show whether a laboratory is one frame, and do not decide between this derivation and general relativity. What would decide: this theory's computed rates of clocks of one make at rest at separated places of a freely falling laboratory, against general relativity's at every order. Not computed |
| 1 | The textbook's isotropy and light postulate, which give the group whole | The light postulate is not used. S-I is used (gap D-1) | Isotropy of clocks and rulers at one place (named, none read) |
| 2 | The textbook's Thomas–Wigner turn (comparison) | The turn exists exactly when κ > 0, that is, on A3-M (SR-L11); with κ = 0 there is none | Precession of a carried spin under composed changes (atomic fine structure; spin precession in storage rings: named, none read) |
| 3 | General relativity's A1 and A3 (one metric read by ideal clocks and rulers) | F is kept at each event in each observer's readings; nothing joins events, so A1 is untouched | None at one event |
| 4 | "Every local frame" (A2) and "every inertial frame" | The anchor's words, written here (A-1e, L-1e: UNTRACED readings, which carry the converse 𝒞 ⊆ 𝒢; given the rest, equivalent to it) | None needed |
| 5 | P6 and the textbook's spinor law (IMPORT) | "Every A ∈ SL(2,ℂ) is a change of observer": FOLLOWS. "Every change of observer with det 1 is an A": UNTRACED, carried by A-1e and L-1e. Neither uses the textbook group | — |
| 6 | A2 with the equivalence principle; A1; the clock hypothesis | Exact at each event for every observer (the one on the platform through BRIDGE). In A's units, for a D that converts times and distances separately, the changes taken together have special relativity's form with A's C exactly where fλ = 1 in every direction, and with A's rulers, where the integral of f · dr to infinite distance is zero (GL-6 on a stretch that holds one place with clock rate 1, its hypothesis `hf₀`). That is a statement in A's units: A2 is a statement in the laboratory's own clocks and rulers, where it holds exactly, so this does not mark a place where A2 stops holding; it says where the far observer may write special relativity's form with its own C. A1 is untouched | Light's speed as the frame of the calculation reads it where f ≠ 1 (GL-1; EP-1): on the comparison side (textbook, not read) the far observer of the textbook solution also reads light along the radius at C f², so it does not decide between them; nothing on file decides for the statement in A's units. Clocks with one velocity held by different forces (named, none read) |
| 7 | The textbook's helicity of a packet with rest energy (agreement); the one-chirality coupling (X3) | The choice s is mirror-odd and not fixed by the change of frame; the burden of a preference is on the coupling premise | One packet's helicity read from different lines (none on file); MATCHED-OVERLAP (not yet made) |

Agreement with the textbook at any step is not a result, and is never the reason a step stands. Each step stands on the premises of section 2 and on mathematics.

---

## 7. What is not yet understood, exactly; and what the mathematics gives with each premise and without it

1. **A-1 and L-1 in every direction (A-1e, L-1e).** (L)'s mathematics on file is along one line of motion. Its words "in every direction" and "the relative directions of their axes", and A-1's words "unique up to ... the directions of its axes", are written as mathematics in Step 4 by this derivation (UNTRACED as a writing). *With them:* every change of frame at an event is R(Q)B(w) (4.1). *Without them:* every composite of changes along lines and turns still obeys Steps 2, 3, 5, 6 and 7; only "no frame at the event is reached otherwise" is not shown. Nothing is offered to close this. The check (CHECK-DERIVE-HAND-C4, section 3.3) found: given `hSR1`, `hturn` and `hcomp`, `hrest` ∧ `hvel` is EQUIVALENT to "every change of frame is turnOf Q ∘ alongLine w" (`rest_vel_iff_inside`, proved). So A-1e and L-1e are UNTRACED readings of the anchor's words, which carry the converse, and the converse stays UNTRACED with them. Without them, a set of changes meeting `hSR1`, `hturn` and `hcomp` can contain maps that keep no form (the set of all invertible linear maps, X7). Not yet understood: whether A-1e and L-1e say what (L)'s core words say.
2. **E-R, the length form of the rulers at an event.** It is inside S-I as SR-1 uses it, and A1's "what "3,1" carries" is still to be defined (GEO-0). Every step uses it. *Without it:* "turn" has no meaning, and the decomposition (4.1) cannot be stated.
3. **The sideways readings of SR-1's 2.9 in Lean.** They are prose in SR-1 ("not a Lean target"), and SR-1's joins between its targets are prose (D-L1). C4's Lean takes SR1-LINE as a labelled hypothesis (`hSR1`). It becomes a theorem once 2.9 and the joins are Lean.
4. **κ > 0, and so the turn itself, rests on A3-M** (gap D-2), as in SR-1. With κ = 0 every composition is B(u₁ + u₂) and there is no turn.
5. **The observer on the platform** enters Step 6 through BRIDGE (HINT). That a clock's rate at an event depends only on its velocity there is on the law list.
6. **Not touched:** changes between frames at different events, and anything that joins them into one object (general relativity's A1; SR-1's D-7). Which of the two doublet actions a packet carries (ODD-SHARE, 3.6). The turn accumulated along a history on which a force acts (it would need BRIDGE at every event of the history).
7. Section 8's statement of C4 does not carry (2.3), Q ∈ SO(n), the plane or the angle (2.4) (correction 10). After this fix: the statement as proved by the check does not carry them; section 8 adds the first three inside (iv) for the freeze (the text elaborates; not yet proved in Lean) and freezes the angle with its sense as a stated obligation.
8. C4-2 `change_of_frame_SL2C` is true (checked exactly and at 80 digits) but not proved in Lean: the cover of SO(3) by SU(2), the determinant of X ↦ AXA† on the readings, and `LinearMap.det` of the changes are not in Mathlib or either root.
9. Linearity at the event is SA-2's hypothesis; without it the converse (3.3) is false.

Catalog (THEORY_COMMON 2a), run before these items were written:
- Catalog: searched "two changes of frame along different lines compose to one change along a line and a turn of the axes"; nearest: SPEC:attr-handedness:C4 (spec_statement, TR\docs\attr-handedness\SPEC.md:56); SPEC:change_of_frame_every_direction (lean_to_state, TR\plan\PROOFS.json); AX:SECONDARY:L-2 (axiom_item, TR\library\edition1_candidate\SECONDARY_AXIOMS_v0.7_candidate.md:188).
- Catalog: searched "the turn produced by two changes of observer along different directions; Thomas precession; Wigner rotation of the spin"; nearest: MSG:662; MSG:524; MSG:913 (none on the composition).
- Catalog: searched "every change of frame at an event keeps the form C squared t squared minus x squared and is a turn after a change along one line" (`--kind lean_theorem --kind lean_definition`); nearest: `continued_minus_one_law` (BeyondL.lean:234), its copy in Damage.lean:38, `one_law_keeps_count` (Schwarzschild.lean:260) (none on the composition).
- Catalog: searched "local special relativity in every direction derived; the Lorentz group from the anchors" (`--kind author_message --kind settled_point --kind vetted_question`); nearest: MSG:609; MSG:165; MSG:1004.
- Searched: the author's two archives (`git grep -n -i --no-index`) for "wigner|thomas|every direction|all directions|direction of (the|its) axes|rotat(e|ion) (of|the) (frame|axes)|isotrop": no message on composing changes of frame (msg_1256 "The outcomes of a Collapse span every direction of velocity." is about the Collapse). Mathlib (gemini's package) holds no Lorentz group and no cover of it by SL(2,ℂ) (searched "LorentzGroup|lorentzGroup|Minkowski": only Minkowski's inequalities). The gemini root holds `boostNum`, `boostVel` and `boostVel_gam` as definitions and lemmas read as SA-5, and no composition of changes along different lines.

---

## 8. The statement C4 should freeze to, and the Lean obligations

**In words.** At every event, for every finite number of distance coordinates and every κ ≥ 0: take the changes between the frames there that SR-1's change along one line, S-I and A-2 give, with A-1 and L-1 in every direction (A-1e and L-1e: UNTRACED readings of the anchor's words, which carry the converse; (i), (ii) and (v) ⇒ rest on them, and given the rest they are equivalent to (i)'s existence part). Then (i) every change is one change along the line of its relative velocity followed by a turn of the axes, both unique; (ii) every change keeps t² − κ|x|² and the direction of time; (iii) the change along every line is a change of frame; (iv) two changes along any two lines are the change along the line of the composed velocity (2.2), which stays below the ceiling, with γ(w) = γ₁γ₂(1 + κu₁·u₂) (2.3), followed by a turn Q ∈ SO(n) that is the identity on every direction orthogonal to u₁ and u₂, and for κ > 0 the turn is the identity exactly when the two lines agree (correction 10; the angle (2.4) with its sense is frozen as a stated obligation, below); (v) for κ > 0, the changes are exactly the LINEAR maps that keep t² − κ|x|² and the direction of time (linearity is SA-2's hypothesis; without it, or at κ = 0, the statement is false, (3.3a)). With three distance coordinates and κ = 1/C²: the changes with determinant one act on X = Ct·1 + x·σ as X ↦ AXA† for A ∈ SL(2,ℂ), each by exactly ±A (UNTRACED with A-1e and L-1e); every A ∈ SL(2,ℂ) acts so as such a change (earned); and the actions compose as the matrices multiply. SR-1's change along one line is the instance (the card's test).

**In Lean** (gemini root; a new general file, for example `Proofs\SR\EveryDirection.lean`, importing `Proofs.SR.FromConservation`). The text below elaborates as it stands (`scripts_c4\DeriveHandC4Statement.lean`, sha256 `5B58673F3BDF2DDEB08289153471634E882EA5E110219BACC429DC6CB0B172E3`, proofs `sorry`). The definitions are complete; the theorem bodies are the writer's.

**State after CHECK-DERIVE-HAND-C4.** The check copied the four definitions and the statements word for word (compared by script: identical) into `docs\attr-handedness\reviews\check_derive_hand_c4_scripts\C4Proofs.lean` (sha256 b017631d…1998) and compiled it with `lake -d LEAN\gemini env lean`: no error, no `sorry`; every `#print axioms` shows `propext`, `Classical.choice`, `Quot.sound` only.
- `change_of_frame_every_direction`: **PROVED** as worded, all five conjuncts, every κ ≥ 0, every finite-dimensional E.
- `addVel_line`: **PROVED** as worded (κ ≥ 0, every unit e).
- `c4_hypotheses_jointly_met`: **PROVED** as worded (κ > 0).
- `change_of_frame_SL2C`: **NOT PROVED.** Only its third conjunct (composition) is proved, as `actsAs_comp`. The rest is a GAP (card C4-2 below names exactly what is missing).
- Proved by the check as its additions: `rest_vel_iff_inside` (with `rest_vel_of_inside`), and `c4_hypotheses_met_every_kappa` (the guard for every κ ≥ 0; correction 11).

```lean
noncomputable def formK (κ : ℝ) (X : ℝ × E) : ℝ := X.1 ^ 2 - κ * ‖X.2‖ ^ 2

noncomputable def alongLine (κ : ℝ) (u : E) : ℝ × E →ₗ[ℝ] ℝ × E where
  toFun X := (gam κ ‖u‖ * (X.1 - κ * inner ℝ u X.2),
    X.2 + (κ * gam κ ‖u‖ ^ 2 / (1 + gam κ ‖u‖) * inner ℝ u X.2) • u - (gam κ ‖u‖ * X.1) • u)
  -- map_add', map_smul': proved in the scratch file

noncomputable def turnOf (Q : E ≃ₗᵢ[ℝ] E) : ℝ × E →ₗ[ℝ] ℝ × E :=
  LinearMap.prodMap LinearMap.id Q.toLinearIsometry.toLinearMap

noncomputable def addVel (κ : ℝ) (u₁ u₂ : E) : E :=
  (1 + κ * inner ℝ u₁ u₂)⁻¹ • (u₁ + (gam κ ‖u₁‖)⁻¹ • u₂ +
    (κ * gam κ ‖u₁‖ / (1 + gam κ ‖u₁‖) * inner ℝ u₁ u₂) • u₁)

-- PROVED as worded (CHECK-DERIVE-HAND-C4, C4Proofs.lean; axioms propext, Classical.choice, Quot.sound)
-- hrest (A-1e), hvel (L-1e): UNTRACED readings of the anchor's words, which carry the converse
theorem change_of_frame_every_direction [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ)
    (𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E)) (e : E) (he : ‖e‖ = 1)
    (hSR1 : ∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞)
    (hturn : ∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞)
    (hcomp : ∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞)
    (hrest : ∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q)
    (hvel : ∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0)) :
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E,
        c = turnOf Q ∘ₗ alongLine κ w ∧
        ∀ (w' : E) (Q' : E ≃ₗᵢ[ℝ] E), κ * ‖w'‖ ^ 2 < 1 → c = turnOf Q' ∘ₗ alongLine κ w' →
          w' = w ∧ Q' = Q) ∧
    (∀ c ∈ 𝒞, (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1) ∧
    (∀ u : E, κ * ‖u‖ ^ 2 < 1 → alongLine κ u ∈ 𝒞) ∧
    (∀ u₁ u₂ : E, κ * ‖u₁‖ ^ 2 < 1 → κ * ‖u₂‖ ^ 2 < 1 →
      κ * ‖addVel κ u₁ u₂‖ ^ 2 < 1 ∧
      ∃ Q : E ≃ₗᵢ[ℝ] E,
        alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂) ∧
        (0 < κ → (Q = LinearIsometryEquiv.refl ℝ E ↔ ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂))) ∧
    (0 < κ → ∀ c : ℝ × E →ₗ[ℝ] ℝ × E,
      c ∈ 𝒞 ↔ ((∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1))

-- three distance coordinates (the allowed specific case), κ = 1/C²
noncomputable def toHerm (C : ℝ) (X : ℝ × EuclideanSpace ℝ (Fin 3)) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![((C * X.1 + X.2 2 : ℝ) : ℂ), (X.2 0 : ℂ) - (X.2 1 : ℂ) * Complex.I;
     (X.2 0 : ℂ) + (X.2 1 : ℂ) * Complex.I, ((C * X.1 - X.2 2 : ℝ) : ℂ)]

def ActsAs (C : ℝ) (A : Matrix (Fin 2) (Fin 2) ℂ)
    (c : ℝ × EuclideanSpace ℝ (Fin 3) →ₗ[ℝ] ℝ × EuclideanSpace ℝ (Fin 3)) : Prop :=
  ∀ X, toHerm C (c X) = A * toHerm C X * Aᴴ

-- NOT PROVED: only the third conjunct is proved (CHECK-DERIVE-HAND-C4, `actsAs_comp`);
-- the first two are a GAP (card C4-2 names what is missing)
theorem change_of_frame_SL2C (C : ℝ) (hC : 0 < C) (𝒞 : ...) (e : ...) (he : ‖e‖ = 1)
    -- hSR1, hturn, hcomp, hrest, hvel as above, with κ = 1 / C ^ 2
    :
    (∀ c ∈ 𝒞, LinearMap.det c = 1 → ∃ A : Matrix.SpecialLinearGroup (Fin 2) ℂ,
        ActsAs C A c ∧
        ∀ A' : Matrix.SpecialLinearGroup (Fin 2) ℂ, ActsAs C A' c → A' = A ∨ A' = -A) ∧
    (∀ A : Matrix.SpecialLinearGroup (Fin 2) ℂ, ∃ c ∈ 𝒞, LinearMap.det c = 1 ∧ ActsAs C A c) ∧
    (∀ (A₁ A₂ : Matrix (Fin 2) (Fin 2) ℂ) (c₁ c₂ : ...),
      ActsAs C A₁ c₁ → ActsAs C A₂ c₂ → ActsAs C (A₂ * A₁) (c₂ ∘ₗ c₁))

-- PROVED as worded (CHECK-DERIVE-HAND-C4, C4Proofs.lean)
theorem addVel_line (κ : ℝ) (hκ : 0 ≤ κ) (e : E) (he : ‖e‖ = 1) (v₁ v₂ : ℝ)
    (h₁ : κ * v₁ ^ 2 < 1) (h₂ : κ * v₂ ^ 2 < 1) :
    addVel κ (v₁ • e) (v₂ • e) = ((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e ∧
      alongLine κ (v₂ • e) ∘ₗ alongLine κ (v₁ • e) =
        alongLine κ (((v₁ + v₂) / (1 + κ * v₁ * v₂)) • e)

-- PROVED as worded (CHECK-DERIVE-HAND-C4, C4Proofs.lean); κ > 0 only
theorem c4_hypotheses_jointly_met [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 < κ) (e : E)
    (he : ‖e‖ = 1) :
    let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E) :=
      {c | (∀ X, formK κ (c X) = formK κ X) ∧ 0 < (c (1, 0)).1}
    (∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞) ∧
    (∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞) ∧
    (∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) ∧
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0))

-- PROVED by the check (its addition; correction 11's guard): every κ ≥ 0, κ = 0 included
theorem c4_hypotheses_met_every_kappa [FiniteDimensional ℝ E] (κ : ℝ) (hκ : 0 ≤ κ) (e : E)
    (he : ‖e‖ = 1) :
    let 𝒞 : Set (ℝ × E →ₗ[ℝ] ℝ × E) :=
      {c | ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q ∘ₗ alongLine κ w}
    (∀ v : ℝ, κ * v ^ 2 < 1 → alongLine κ (v • e) ∈ 𝒞) ∧
    (∀ Q : E ≃ₗᵢ[ℝ] E, turnOf Q ∈ 𝒞) ∧
    (∀ c₁ ∈ 𝒞, ∀ c₂ ∈ 𝒞, c₂ ∘ₗ c₁ ∈ 𝒞) ∧
    (∀ c ∈ 𝒞, (∃ a : ℝ, c (1, 0) = (a, 0)) → ∃ Q : E ≃ₗᵢ[ℝ] E, c = turnOf Q) ∧
    (∀ c ∈ 𝒞, ∃ w : E, κ * ‖w‖ ^ 2 < 1 ∧ ∃ a : ℝ, 0 < a ∧ c (a, a • w) = (1, 0))
```

The full text of `change_of_frame_SL2C` is in the scratch file, where it elaborates. The two guards above are as the check proved them (`C4Proofs.lean`, lines 690 to 698 and 822 to 830).

**(iv) as it should freeze (correction 10).** The proved statement is weaker than Theorem 2: its (iv) omits (2.3), Q ∈ SO(n), "Q is the identity off the plane of u₁ and u₂", and the angle (2.4) with its sense. Add, inside the existential over Q, the check's three conjuncts; the rest of `change_of_frame_every_direction` stays word for word as proved:

```lean
    (∀ u₁ u₂ : E, κ * ‖u₁‖ ^ 2 < 1 → κ * ‖u₂‖ ^ 2 < 1 →
      κ * ‖addVel κ u₁ u₂‖ ^ 2 < 1 ∧
      ∃ Q : E ≃ₗᵢ[ℝ] E,
        alongLine κ u₂ ∘ₗ alongLine κ u₁ = turnOf Q ∘ₗ alongLine κ (addVel κ u₁ u₂) ∧
        gam κ ‖addVel κ u₁ u₂‖ = gam κ ‖u₁‖ * gam κ ‖u₂‖ * (1 + κ * inner ℝ u₁ u₂) ∧
        (∀ z, inner ℝ u₁ z = 0 → inner ℝ u₂ z = 0 → Q z = z) ∧
        LinearMap.det Q.toLinearMap = 1 ∧
        (0 < κ → (Q = LinearIsometryEquiv.refl ℝ E ↔ ∃ r : ℝ, u₂ = r • u₁ ∨ u₁ = r • u₂)))
```

This text elaborates against gemini's modules (this fix's scratch file, `lake env lean` run in `LEAN\gemini`: one warning, "declaration uses `sorry`"); it is NOT proved. The check notes that the first three cost little: `polar_at` already returns γ(w) = s with s = γ₁γ₂(1 + κu₁·u₂). *The angle, frozen as a stated obligation* (the SPEC's 3.4 cites the page's Wigner angle (d4)): where u₁ and u₂ are linearly independent and κ > 0, with α ∈ (0, π) the angle between them and τᵢ = √κ γᵢ|uᵢ|/(1 + γᵢ), the Q of (iv) satisfies (Q û₁)·û₁ = cos θ and (Q û₁)·û₂ = cos θ cos α + sin θ sin α, where θ ∈ [0, π) is fixed by tan(θ/2) = τ₁τ₂ sin α/(1 + τ₁τ₂ cos α) (2.4); the second equation is the sense, from u₁ toward u₂. Checked exactly in n = 2 to 7 (CHECK-DERIVE-HAND-C4, X3) and in this derivation (A3, C5); no Lean text yet. Nothing proved is lost: the proved statement is a consequence of the strengthened one.

**Card C4 `change_of_frame_every_direction`** (Claude by the SPEC, since it touches A2; the gemini root).
- *In:* E a finite-dimensional real inner-product space (every n; E-R); κ ≥ 0 (K0), with κ > 0 for (iv)'s iff and for (v) (K+); 𝒞; `hSR1` (SR1-LINE: FOLLOWS in SR-1; 2.9 and the joins prose); `hturn` (S-I, L-4, with E-R); `hcomp` (A-2, L-3, with COMP); `hrest` (A-1e) and `hvel` (L-1e), both UNTRACED readings of the anchor's words, which carry the converse (given `hSR1`, `hturn`, `hcomp`, together equivalent to (i)'s existence part: `rest_vel_iff_inside`). (iii), (iv) and (v) ⇐ use neither; (i), (ii) and (v) ⇒ rest on them.
- *Out:* (i) to (v), as above, with (iv) as it should freeze (correction 10).
- *Pseudo code:*
  - (1) Lemma: turnOf Q ∘ alongLine u ∘ turnOf Q⁻¹ = alongLine (Q u) (mathematics, (1.1)), and the reflection that takes e to û. With `hSR1`, `hturn` and `hcomp` this gives (iii).
  - (2) Lemma: alongLine and turnOf keep formK (mathematics; SR-1's `gam_sq`).
  - (3) Lemma: alongLine u₂ ∘ alongLine u₁ = turnOf Q ∘ alongLine (addVel u₁ u₂), with Q the spatial block, an isometry; and κ‖addVel‖² < 1 from (2.3) and Cauchy–Schwarz (mathematics; SR-1's `compose_inside` is its one-line case).
  - (4) Lemma (polar form): every form keeper c with a positive time part of c(1, 0) is turnOf Q ∘ alongLine w, with w read from c⁻¹(1, 0) (mathematics, finite dimension).
  - (5) (i): from `hvel` and `hrest`, c ∘ (alongLine w)⁻¹ fixes (1, 0), so it is a turn; uniqueness from (4).
  - (6) (ii) from (i) and (2).
  - (7) The iff of (iv): Q = 1 exactly when the half-angle's sine part, s₁s₂ sin α, is zero, that is, when u₁ and u₂ are dependent (κ > 0; mathematics).
  - (8) (v) from (4), (iii), `hturn` and `hcomp`.
  - Each of (1) to (4) and (7) is a step inside the theorem (gate point 7), not a statement of its own.
- *Test:* `addVel_line` (one line: SR-L7's composition and `compose_inside`, no turn), and C3's `collinear_test` as the instance of (iv) in the two-by-two form. `addVel_line` is also a step of (iv) over every line (its "one line ⇒ Q = 1"). The Lean writer keeps that step in the general file and states `addVel_line` in the instance file, with its docstring beginning "Instance of `change_of_frame_every_direction`", or the controller labels it a step under the gate's point 7.
- *Guard (a step, as SR-1's `headline_hypotheses_jointly_met`):* `c4_hypotheses_met_every_kappa`. For every κ ≥ 0, the set {turnOf Q ∘ alongLine κ w : κ|w|² < 1} meets all five hypotheses at once, so the theorem is not true by empty hypotheses at any κ of its class (proved in CHECK-DERIVE-HAND-C4's `C4Proofs.lean`). At κ = 0 the set of form keepers does not meet `hrest`. (`c4_hypotheses_jointly_met`, the guard first proposed here, is proved as worded for κ > 0; it is narrower than the theorem's class, and the controller may keep it beside the new guard. Nothing proved is lost.)
- *Freeze:* the check (T2) has run. It agrees that `hrest` and `hvel` are UNTRACED as writings and finds more: given the other three hypotheses they are equivalent to the converse, so they are labelled "UNTRACED readings of the anchor's words, which carry the converse". The statement can be frozen with that label, with (iv) as in correction 10 and the angle as a stated obligation.

**Card C4-2 `change_of_frame_SL2C`** (the allowed specific case of three distance coordinates; needed because 3.4 quantifies over A ∈ SL(2,ℂ)).
- *In:* as C4, with E = ℝ³ and κ = 1/C².
- *Out:* as above.
- *Pseudo code:*
  - (1) toHerm is a real-linear bijection, and det(toHerm C X) = C²t² − |x|² (mathematics).
  - (2) For A ∈ SL(2,ℂ), X ↦ AXA† keeps det and Hermitian matrices, and has time part tr(AA†)/2 > 0, so it lies in 𝒞 by C4 (v) ⇐ (earned: no `hrest`, no `hvel`). Its determinant is 1 by continuity from A = 1, or by a direct computation (|det A|⁴).
  - (3) For c ∈ 𝒞 with det 1: c = turnOf Q ∘ alongLine w by C4 (i) (this rests on `hrest` and `hvel`, UNTRACED); take A = U_Q·A_w, with A_w = √((γ + 1)/2) − √((γ − 1)/2) ŵ·σ, and U_Q ∈ SU(2) with U(x·σ)U† = (Qx)·σ. One construction for the writer: 1 + Σⱼ(Qeⱼ·σ)σⱼ = 2 conj(tr U)·U, which gives U where tr U ≠ 0, with the half turns taken separately.
  - (4) Uniqueness up to sign: AXA† = X for every Hermitian X forces A = ±1 (X = 1 gives AA† = 1 first; then Schur on the σ's).
  - (5) Composition by associativity.
- *Test:* A = exp(−ηN/2) gives alongLine along N's axis (check C1); A = −1 gives the identity.
- *State (CHECK-DERIVE-HAND-C4):* **NOT PROVED.** The third conjunct (the actions compose as the matrices multiply) is proved, as `actsAs_comp`. The first two conjuncts are a **GAP**. Exactly what is missing, in neither Mathlib (gemini's package) nor either Lean root:
  - (a) the determinants of the changes: `LinearMap.det` of `alongLine` equal to 1, and of `turnOf Q` equal to det Q;
  - (b) the cover of the turns: for every Q ∈ SO(3), a U ∈ SU(2) with U(x·σ)U† = (Qx)·σ (the check's catalog searches found only RELATED items: `GeneralBatch3.HandBoost.W_special`, W is special unitary, and `Drafts.AttrMagnetism.axisTurnMatrix_mem`, a turn about a coordinate axis lies in SU(2); neither is the cover);
  - (c) the determinant of X ↦ AXA† on the readings, |det A|⁴ (exact in the check's X11), or instead the connectedness of SL(2,ℂ) with the continuity of the determinant;
  - (d) the kernel ±1: one line of Schur once AA† = 1 (correction 12).
  The statement is true: every step is checked exactly (X11) and at 80 digits (M1). Its first conjunct also rests on C4 (i), and so on `hrest` and `hvel` (UNTRACED); its second rests on (v) ⇐ only (earned).

**G8 for C4:** N = 2 new general statements (C4 in every number of distance coordinates; C4-2 in the allowed case of three), one instance (`addVel_line`, the card's test; also a step of (iv), correction 17), and one guard as a step (`c4_hypotheses_met_every_kappa`, correction 11; `c4_hypotheses_jointly_met`, κ > 0, at the controller's choice). S = 0, W = 0, T = 0. Proved now: C4 (as worded, before correction 10's additions), the instance and both guards; C4-2 only in its third conjunct. The SPEC's G8 line (N = 9, "C4 waits") becomes N = 10 if both are frozen. If one statement is preferred, C4-2's conjuncts can be stated for E = ℝ³ inside C4 at the cost of C4's generality in n; this derivation does not recommend that.

**Candidates for C3 (for the controller; not required by any point of the SPEC as it is worded; pure mathematics).** (H) Formula (7.1): for every A ∈ SL(2,ℂ), every p with det P(p) = 1 and p ≠ 0 ≠ Ap, and every unit u, (Wu)†N(Ap)(Wu) = −ŝ·d̂, where ŝ = u†σu and d̂ is the direction of the space part of L(p)⁻¹A⁻¹(A⁻¹)†L(p)⁻¹. (M) No M ∈ GL(2,ℂ) satisfies Mσ_iM⁻¹ = σ_i for every i together with M K_i M⁻¹ = −K_i for K_i = s(i/2)σ_i (complex-linear M only: the antilinear u ↦ σ_y u* does exchange the actions, (7f)). Each would strengthen the SPEC's 2.4 (the observer dependence of h at full strength) and 2.5 (no preference forced, as mirror-oddness). Under G7 each is written only if a point of the SPEC claims it: the controller's decision.

---

## 9. Checks run, and precision

`scripts_c4\c4_checks.py` (run as `python -I -B -X utf8 c4_checks.py`), output `scripts_c4\c4_checks_output.txt`: **71 checks, all True.**
- **Exact (sympy).** A1: B(u) keeps t² − κ|x|², with κ symbolic and every unit direction, and det B = 1. A2: (2.2) and (2.3) in the plane, rational in τ₁, τ₂ and tan(α/2). A3: Q is orthogonal, det Q = 1, the axis u₁ × u₂ is fixed, and (2.4) holds exactly, with the sense "from u₁ toward u₂". A4: no turn on one line. A5: SR-L7 on one line. A6: κ = 0 gives B(u₁ + u₂). A7: (3.6) for every κ, and (3.7). A8: P B(u) P = B(−u). D5: Schur.
- **50 digits (mpmath).** The B checks: (2.1) to (2.3) and Q ∈ SO(n), the identity off the plane, and the other order, for n = 2, 3, 4, 5, 7 and κ ∈ {1, 2.5, 0.37, 9}, with 40 draws each. B2: the converse, n = 3, 5. C1 to C5: the two-by-two form. D1 to D4, D6, D7: the handedness reading. E1 to E4: covariance, conversion and `addVel`.

The tolerance is 10⁻⁴⁰ on 50-digit arithmetic. The random draws only test identities that are proved in the text; no number enters any statement.

**Precision (rule 11).** No measured value enters this derivation. The numbers that appear are produced by the mathematics: the ½ of the half-angle, the ± of the two-by-two form and the two signs s = ±1. C stays exact by definition, and it is not used as a number. Nothing is rounded.

**Lean.** `scripts_c4\DeriveHandC4Statement.lean` elaborates against gemini's modules (`lake -d LEAN\gemini env lean`, run only when no other Lean program was running). The output is four warnings, "declaration uses `sorry`", one for each theorem body. `alongLine`'s linearity is proved there. No build, and nothing written in any Lean root. The check's proofs (CHECK-DERIVE-HAND-C4, `C4Proofs.lean`) and the state of each statement are in section 8. The fix elaborated correction 10's strengthened (iv) as a scratch file outside every root (one warning, "declaration uses `sorry`"); nothing was proved or built by the fix.

---

## 10. The proof gate, G1 to G10

- **G1, claim.** 3.4's P6 (the SPEC's law-list item "local special relativity in every direction"); the SPEC's 2.4; and Part I's reading of `boostVel` (CE-L3 (d), `variable_every_direction`).
- **G2, not already proved.** Searched: the catalog (four searches, section 7), the gemini root (`boostVel` and its lemmas are definitions read as SA-5; no composition of changes along different lines), and Mathlib (no Lorentz group, no SL(2,ℂ) cover). SR-1 proves one line, and C3 takes the change of frame as named hypotheses.
- **G3, general.** Every event and every f; every κ ≥ 0; every n; N observers and chains of N changes (the two-change step is the transitive one, section 4, Step 2). Three coordinates appear only in C4-2, the allowed specific case. No approximation anywhere: every statement is exact.
- **G4, no special place.** No hypothesis or conclusion is confined to a region. There is no difference between inside and outside L. The statement is at every event.
- **G5, not one objection.** It answers none.
- **G6, not weaker.** It replaces an IMPORT (P6) and the reading "IMPORT reduced" of `boostVel` with FOLLOWS in the earned direction ("every composite of changes along lines and turns, and every A ∈ SL(2,ℂ), is a change of frame"); the converse goes from IMPORT to UNTRACED, carried by A-1e and L-1e. Nothing that SR-1 or C3 shows is weakened.
- **G7, needed.** C4: without it, 3.4's change of observer in every direction stays IMPORT. C4-2: without it, 3.4's "every change of observer A ∈ SL(2,ℂ)" stays IMPORT. The instance is the card's test. Candidates (H) and (M) are not written unless a point claims them.
- **G8, reported.** N = 2, S = 0, W = 0, T = 0, plus one instance and one guard (a step).
- **G9, physics proof.** One physics derivation each for C4 and C4-2 (T6), after the Lean.
- **G10, reviewed.** The check (T2) carries G1 to G9 and gives GENERAL or SPECIFIC for each result cited here. Its burden: the labels of `hrest` and `hvel` (section 7, item 1); E-R; whether Step 6's (6c) says exactly what Part I's conversion gives; and rule 8 in both directions.

---

## 11. For Codex, and for the author

**For Codex** (CODEX_CLAUDE_DIVISION section 1: pure mathematics, frozen first; not general relativity). Once C4 and C4-2 are frozen, the steps (1) to (4) and (7) of C4's pseudo code, and (1) to (5) of C4-2's, are mathematics with no physics in them: the turn covariance (1.1), the composition identity (2.1) to (2.3), the polar form, the SL(2,ℂ) cover and its kernel ±1. Sources: this file, sections 4 and 8, and the scratch statement file. The theorem statements, with their physics hypotheses and labels, stay as frozen. Candidates (H) and (M), if the controller adds them to C3, are pure mathematics too.

**For the author: nothing to ask.** The items below are listed, not asked (THEORY_COMMON 5: never hand him a premise to confirm or deny):
- (1) On the law list, new from this derivation: the clock hypothesis, inside BRIDGE (HINT), used only for the observer on the platform in Step 6.
- (2) A-1 and L-1 in every direction are written as mathematics here from A-1's words (SR-1's wording; the line the author answered "Sure, but include the proof…" in msg_609 is "every uniformly moving frame is valid") and (L)'s words. Local special relativity in every direction now follows in one direction: every change of observer of the two-by-two form, and every composite of changes along lines and turns, is a change of frame. The other direction, that no change of frame lies outside them, rests on that writing; given the other premises, the writing is equivalent to it (CHECK-DERIVE-HAND-C4). Neither direction uses the textbook group or light. What the mathematics gives with the writing and without it is in section 7, item 1.
- (3) The turn of two changes along different lines exists exactly because κ > 0, and κ > 0 rests on A3-M (gap D-2), as it did in SR-1.
- (4) The mirror is not the only map that exchanges the two boost actions of one doublet: an antilinear map (complex conjugation followed by σ_y) also does, keeping every turn. The change of frame prefers neither action.

---

## 12. Fix record (FIX-DERIVE-HAND-C4, after CHECK-DERIVE-HAND-C4)

The check's 19 corrections are applied in its words, with the brief's labels. Backup of the first version: `DERIVE-HAND-C4.md.before_fix`, beside this file.

| Correction | Place in this file |
|---|---|
| 1 | Section 0, item 2 (with a rule-9 note) |
| 2 | (5.1) |
| 3 | (7a) (with a rule-9 note); the converse labelled UNTRACED |
| 4 | Section 0, item 6 |
| 5 | Section 2, row A-1e |
| 6 | Section 0, item 5 and (7f) (DOES NOT AGREE corrected; note at item 5); candidate (M) |
| 7 | Section 0, item 5; (7e), (7.1); candidate (H) |
| 8 | Section 0, item 5 |
| 9 | Section 2, row S-I |
| 10 | Section 8: the words, and (iv) as it should freeze, with the angle as a stated obligation |
| 11 | Section 8: card C4's guard; Step 3, (3.3a) |
| 12 | (5.3); card C4-2, pseudo code (4) |
| 13 | (6c); carried to section 0, item 4 and section 6's row 6 |
| 14 | Step 0, rule 8 (with a rule-9 note); section 6's row 0 |
| 15 | Step 6, rule 8 (with a rule-9 note); section 6's row 6 |
| 16 | Section 7, items 7 to 9 |
| 17 | Section 5; card C4's Test |
| 18 | (7b) |
| 19 | Step 2 (d) |

**Added at the brief's word, from the check's findings:** the labels of `hrest` and `hvel` as "UNTRACED readings of the anchor's words, which carry the converse" (section 2, Step 4, section 7 item 1, section 8); the linear class with its two counterexamples and the guard for every κ ≥ 0 ((3.3a), Step 3's heading); "no step uses the textbook Lorentz group" at section 0 item 2, Step 3, Step 4, Step 5 and (7a); "nothing on file decides" for Step 6's (ii); the state of each Lean statement (section 8); the GAP of C4-2, named exactly (card C4-2); two laws inside A-1e and L-1e on the law list (the check's section 1).

**Narrowed (rule 9), each said at its place:** P6 (section 0 item 2; (7a)); the linear class (Step 3); rule 8 (Step 0; Step 6); the conversion D that keeps times and distances apart (section 0 item 4 and (6c); said in Step 6's rule-9 note); the DOES NOT AGREE sentence (section 0 item 5). Nothing proved is lost: every equation, every check and every Lean proof of the first version stands.
