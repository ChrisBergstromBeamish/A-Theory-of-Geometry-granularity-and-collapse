# CHECK-DERIVE-RAINBOW-EDGE · the independent check of DERIVE-RAINBOW-EDGE (item a4 of `gr-doc11-beyond`)

**State:** DONE, Sunday 6 December 2026: started 04:03 PST; rows finished at the time in section 9 (both by `date`). GR_PROMPT.md read; PHYSICS_RULES items 7 to 14 and PROOF_GATE.md read whole; THEORY_COMMON sections 2 to 6 read. Template T2 of `TR\specs\THEORY_STEP_BRIEFS.md`, with T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), and the standing additions (the list of unfounded objections; where an agent may search; no sub-agents: none was spawned). I did not write the derivation. **How this file was made:** the harness refused the checker's direct write of this report, so, as the brief says, its text is in `CHECK-DERIVE-RAINBOW-EDGE_work\rows.json` (made by `make_rows.py`) and `corrections.json` (made by `corrections.py`), and `compose_report.py` composes it. **Next:** the controlling session applies the corrections of section 6 to the derivation before card RE-1 is frozen; nothing published changes now. **Files written:** the work folder beside this report (three scripts and their outputs; the corrections as data with the check that each old text is found once; the rows and the compose script; a copy of my Lean addendum and both compile logs); `LEAN\patterns_codex2\check_rainbow_edge\` (my copy of the deriver's Lean, my addendum `RainbowEdgeCheck.lean`, the logs). No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no git command; no file of another agent changed.

GR = `GR\`; TR = GR`theory_repo\`. The derivation: `TR\docs\gr-doc11-beyond\derive\DERIVE-RAINBOW-EDGE.md` (79 538 bytes, read whole), its `scripts_rainbow\`, and its Lean `LEAN\patterns_codex2\derive_rainbow_edge\RainbowEdge.lean` (sha256 86dfe1bd…a224, the same as the copy in `scripts_rainbow\`).

---

## 0. The verdict in brief

- **The mathematics stands.** G1 to G7 hold as stated, as conditions, in the general case: every clock rate, every amount, every chain of N frames, every path, still or changing in time at each moment, no number of bodies, no chosen form of a body, no place singled out. My copy of the scratch Lean compiles (exit 0, about 7 s); `#print axioms` is not empty and gives `[propext, Classical.choice, Quot.sound]` for each of the seven theorems. My own scripts recompute every statement in exact arithmetic (k1: ten checks, k2: eight) and agree.
- **The surface condition φ ≤ Q is exactly its carriers' condition.** Conjunct (iii) of `own_length_surface_of_every_observer`, with the place's clock rate cancelled (Λ_x/R = Q/f_x, exactly); and F10.3, `own_surface_at_own_place`, with law (T): f_O/f_x ≤ 2ā·R/C² is f_O ≤ Q. φ = f/γ, with γ ≥ 1 and 0 < φ ≤ f, is `moving_observer_reads`.
- **The premise reading is a reading.** msg_1121 does not carry "msg_631's A, calculated, is the frame's own surface". It answers A's second clause with "This is also wrong." and asks for a calculation. It names no surface, and it does not say that A stands. Two calculations of that clause are on file, and they give two sets: Z, the same for every frame (every reading converted), and the frame's own surface (its own one-number account). Everything the derivation says "with his premise" rests on the reading L11 (Document 6's reading, a HINT), and the derivation has to say so in so many words.
- **Strength against the carriers, in both directions:**
  - wider than the carrier: the receding chains are said to exist "on every path along which a positive amount lies inside". The card asks continuity, and with only a positive amount at each place they need not exist. My Lean K1 gives the exact condition, with no continuity: the amount inside and the clock rate stay above a positive number on the stretch;
  - wider: "keeps changing exactly where I ≠ 0" needs, in one arrangement, "wherever one of the two surfaces has a place" (my Lean K3), and the still class or one moment. "The merged surface does not change during the journey" holds in a still arrangement only;
  - a case with no member on file: I-6 and 6.1 (iii) state what holds at places of A's own surface where 0 < f < 1. In the round class there is no such place (Q ≤ 1 − f²; cs-1), and for an arbitrary distribution it is NU-3;
  - narrower than the carrier: "an energy factor with no bound" (the Lean gives: it tends to infinity); "None is made" in section 8 (since C14-1, form (b) held with the clock step and the free paths is decided on file); "'no place on its way' holds only in the limit of light" (it holds along the whole never-reached class, each frame below C).
- **Physics item 8.** The merge is stated exactly as (M2), α_i = β_i, with no straw figure. "No observation on file separates one surface for all from each frame's own" is right (Document 10's SPEC, physics item 8, 6 (c)). The observation that decides form (b), held with the clock step and the free paths, is on file and must be cited with what it does not decide.
- **The [Z] block of al-7 is verbatim:** every sentence is found, 4255 characters, after the two listed lead-ins are put back.
- **No new alarm.** The session's sub-clauses of 25 November are the session's words, but his "A." answered the option that held them. The first sub-clause's difference from the mathematics is no alarm because his later words (msg_1119, msg_1120) say what the mathematics gives.
- **The numbers.** Verdicts on 30 statements: AGREE 15, AGREE AFTER CORRECTION 15, DOES NOT AGREE 0. Corrections: 56, in 12 groups (section 6); each old text is found exactly once in the derivation (`corrections_check_output.txt`).

---

## 1. What was read, run and compiled

**Read.** The brief's read-first files; the derivation whole; the deriver's `check_algebra.py` and `check_report.py` (to compare outputs only); `own_length_surface_of_every_observer`, `own_length_surface_equality` and `what_an_observer_receives` in `LEAN\gemini\Proofs\General\CausalBoundary.lean` (statements and docstrings); `merge_of_own_surfaces`, `cond_platform_iff`, `own_surfaces_one_iff_fdr_zero` and `own_surface_at_own_place` in `Merge.lean` (whole from line 80); `moving_observer_reads` in `Motion.lean`; `TR\docs\gr-doc10-causal-boundary\SPEC.md` at F10.1 to F10.3, (M1) to (M5), N4, O1, physics item 8 and U1 to U15; `TR\reviews\SERIES-ALIGN-14.md` at C14-1; Document 10's visible text (`GR\doc8\page_visible.txt`) at E1 to E3; Document 11's visible text (`GR\doc10\page_visible.txt`) at E2, 3.7 (iii), cs-1, NU-2, NU-3, NU-13, its line on (β) in the round class, and al-7 whole; `DECISIONS.md` row RL-1438; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` at 9.1. The author's messages, each read whole in the archives: msg_132, msg_155, msg_179, msg_623, msg_625, msg_629, msg_631, msg_969, msg_1117, msg_1119, msg_1120, msg_1121, msg_1162, msg_1240, msg_1243, msg_1405, msg_1407. About 450 KB in all, large files at the lines named. Paper 1 is not used. Searches stayed inside the named project folders.

**Run** (in `CHECK-DERIVE-RAINBOW-EDGE_work\`, each as `python -I -B -X utf8`):
- `k1_threshold_and_frames.py`: the threshold, F10.3, carrier (iii), φ = f/γ, G3, G2 (d) and (e), I-6, the platform crossing, physics item 8 (1). Exact rationals; mpmath at 60 digits where a logarithm enters. Ten checks, all PASS (10 000 to 40 000 draws each).
- `k2_chains_and_paths.py`: chains of N frames along paths to infinite distance with fluctuations and jumps of Q; passing, never reached in both directions, the passages, the receding and the strictly falling chain without continuity, the own surfaces and inside sets in one arrangement, and the round class's Q ≤ 1 − f² (N shells). Exact rationals. Eight checks, all PASS.
- `k3_words_quotes_z_block.py`: every quotation of four words or more, against the two archives, the two pages and DECISIONS.md; the attributions; which of his later words the derivation cites; the [Z] block, sentence by sentence; the published sentences the new text drops.
- `corrections.py`: each correction's old text against the derivation: 53 replacements, each found exactly once; 3 additions.

**Compiled** from `LEAN\patterns_codex2\` with `lake env lean` (no `lake build`):
- `check_rainbow_edge\RainbowEdge.lean`, my copy of the deriver's file (same sha256): exit 0, no warning, no `sorry`; `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for `own_surface_threshold`, `own_surface_change`, `passage_on_path`, `never_reached_limit`, `receding_chain_exists`, `A_surface_inside_frames`, `own_surface_along_quantum_path`.
- `check_rainbow_edge\RainbowEdgeCheck.lean`, my addendum (Mathlib only; sha256 06f3b7f9…9e1d): exit 0, deprecation warnings only, no `sorry`; the same three axioms for each of its five theorems:
  - K1 `receding_chain_iff_lower_bound`: on [a, b], a chain with φ never rising, 0 < φ ≤ f and φ < Q exists exactly when min(f, Q) has a positive lower bound there; then a strictly falling one exists. No continuity.
  - K2 `never_on_iff_strictly_inside`: with D = Q − φ continuous and D ≥ 0 at the start, "on the surface at no moment" is "strictly inside at every moment"; K2′ `never_on_ne_strictly_inside_without_continuity`: without continuity the two differ.
  - K3 `own_surfaces_same_iff`: in one arrangement, {Q = φ} = {Q = φ′} exactly when φ = φ′ or neither set has a place.
  - K4 `inside_sets_same_iff`: in one arrangement, for φ′ < φ, the inside sets are the same exactly when no place has Q in [φ′, φ).
  - Each is over every real function and every set of places: GENERAL (gate G3). They are checks, not proposed new proofs, except K1, offered in place of RE-1's (E) (correction C20; N stays 1).

---

## 2. His words, quoted in full

Each read whole in `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` (the later ones also in `GR\chris_words\`). Each is a HINT. The archive's notes are the session's, and are marked so.

**msg_629.** The archive's note: "the first and the fourth lines are his quotations of my message, the lines after each are his answers". The whole text:

> One thing I must not hide. The same derivation also gives the clock rate of a frame held at rest, and that rate goes to zero at that same radius, so a frame cannot be held there.
> That's fine. There's a diference between 0 and a singularity.
>
> Is the radius where the escape velocity is c the event horizon you mean, with the math continuous there?
> Yeah, this is the radius of the causal boundary which is also the event horizon. However, an photon leaving will pass thru that location. The reason is one of our premises. During the journey, the causal boundard keep changing. It's like the end of a rainbow. It keeps moving and you never reach it.

**msg_631.** The archive's note: "his answer to my question A or B (A: the boundary is read by a frame, it is where that frame would need the speed of light to escape; B: a place that moves further out as the photon climbs)". His whole message:

> A. Also, this premise is a direct consequence of conservation laws. We've already proved this.

The option as it was asked, in the session's words (`DECISIONS.md`, RL-1438): "A (the boundary is read by a frame: it is where that frame would need the speed of light to escape; that radius for a frame at rest or falling in; for the frame travelling out with the photon no place on its way) or B (a place that moves further out as the photon climbs; not in the formulas)".

**msg_969.** The archive's note: "on central result 1 of the draft v0.2". The whole text, his replacement of the draft's sentence after the arrow:

> The causal boundary can be crossed. The photon passes it, using energy gained on the journey out.
> -->
> The causal boundary is a function of a frame of reference. If a particle's frame of reference changes, so does the causal boundary.
>
> Can you audit the other central results so that we've stated them correctly and they don't contradict our physics?

**msg_1121.** The archive's note: "The first line is his quotation, through the session's reply to msg_1117, of the published gravity paper's premise 8; the rest is his own." The whole text:

> A frame's event horizon is where that frame would need the speed of light to escape.
> This is also wrong. We can't just say something like this. We need to actually calculate it with our conservation law based field equations.
>
> Here's what I think we should do.  Stop everything, and we'll see how far we got.
>
> Step #1: Prove that Einstein used the wrong conservation law. Did we do this?

The context the archive gives for "also" (msg_1120, minutes before, his own lines after his quotation of a reviewers' note): "This is wrong. It also includes frames at rest. We've already done this more times then I can count. We forgot the physics again."

**His later words on what the causal boundary is** (each whole, his own lines):
- msg_625 (25 November), to the session's question "whether a frame's event horizon is the place where its own weighing puts the escape velocity at c" (the session's words, in the archive's header): "yes (as long as this is what conservation laws and the math say)"
- msg_1119 (3 December), to "If you mean more, that two frames at rest at different depths also have different event horizons, tell me": "They do. THere was a paper we previously wrote that mentioned this. The general rule is that if a net force is required to move from one frame of reference to another, then they have different event horizons." (the message goes on to the words used, observers on a platform, and "Also write a proof that shows how far away the causal boundary is. We'll derive it with f dot dr.")
- msg_1240 (3 December): "There's a chance it's not defined at the casual boundary. That's fine. The definition of the causual boundary is where the math breaks down. So, this result is expected" (after the name of a Lean theorem, `registration_edge_of_every_observer`)
- msg_1243 (3 December), to "Which surface is "where the math breaks down": "The causal boudary of the frame of reference we're doing the calculations in." The archive's note: "He did not write the words "yes" to the surface the session described".
- msg_1407 (5 December), to (A) and (B), (B) being "the boundary comes out the same whichever route is taken (curvature plus f dot dr, or overlaps), and it is set by the same condition in each observer's own units; not that every observer gets the same distance (that would be the merge). Right?": "yes to both questions above"

What these carry for the check: msg_1121 answers the escape sentence with "This is also wrong." and asks for a calculation; msg_625 is a conditional yes to the session's description; msg_1243 and msg_1407 (B) put the boundary with the frame of the calculation, set by one condition in each observer's own units. None names the own surface. The derivation does not cite msg_1240, msg_1243 or msg_1407 (k3, Q3).

---

## 3. The premise table audit

Every premise has a label, and every use of conservation says which of A3.1 to A3.4 it is (RE-P1: A3.2 and A3.3 everywhere; A3.1 for "𝓜 is one finite amount"; A3.4 for "at once"). Nothing comes in silently of these kinds: one number carried from one observer to another (each amount enters as 𝓜_inside/φ_O, A3.3); zero divergence; general relativity's description of a region; straightest paths (the path is given, NU-8); a delay in our own description (every change is at once); a place singled out (Z only as f = 0, L in no statement); an older document as a source (RL-1438's derivation is labelled UNTRACED). Paper 1 is not used. The audit, row by row:

| Row | Label given | Audit | Verdict |
|---|---|---|---|
| RE-P1 A3.2, A3.3 | DEFINITION | as the axioms page and the Lean docstrings label them | AGREE |
| RE-P2 A's units, `lengthOf`, Q | DEFINITION | Q is a name for a formula; no law enters it | AGREE |
| RE-P3 each observer's own surface | DERIVED (PROVED, REV-10, REV-12) | conjunct (iii) covers 𝓜_inside > 0 and (v) 𝓜_inside ≥ 0; the scratch's (T) and (N) hold for every real amount by direct algebra | AGREE; card note C20 |
| RE-P4 φ = f/γ, m_O = γ·m_x | DERIVED on L2 (IMPORT, reduced) | right; the same premise carries "no observer has the motion of light" (\|u\| < C), used in G5, G7 and al-7 and not listed there | AGREE AFTER CORRECTION (C9, C13, C56) |
| RE-P5 P12 | UNTRACED | right; every statement on frames in motion carries it | AGREE |
| RE-P6 the clock rate from the integral of f · dr | DERIVED (A3.1, A3.2) | right | AGREE |
| RE-P7 law (T) | DERIVED on H-P (HINT) and the observation at infinite distance | right for ā·R² = G·𝓜_inside/f; the row also calls 2ā_O·R/C² = 1 "the calculated form of the escape clause", a step law (T) does not give | AGREE AFTER CORRECTION: new row RE-P15 (C9) |
| RE-P8 the path given; continuity | HYPOTHESIS | right | AGREE |
| RE-P9 the frame as a chain of observers at the quantum's places | the SPEC's reading, every chain covered | right: covering every chain makes no choice | AGREE |
| RE-P10 toward infinite distance, Q → 0 and f → 1 | DEFINITION with A3.1 | f → 1 is A's units (DEFINITION); Q → 0 needs the area radius without bound along the path and the amount inside bounded (no negative amount): a HYPOTHESIS of the path, which is how the Lean takes it | AGREE AFTER CORRECTION (C9) |
| RE-P11 the own surface read as the frame's causal boundary | HINT, "his premise A, calculated" | HINT is right; "calculated" and "his reading" are not: L11 is Document 6's reading, msg_1121 names no surface, msg_1243's archive note says he did not say yes to the surface by name | AGREE AFTER CORRECTION (C6, C9) |
| RE-P12 the moment | HINT hypothesis; DERIVED on Theorem A's hypotheses | right; it also limits 6.1 (i), 6.2 and section 8 (2) to the still class or one moment, which those places do not say | AGREE AFTER CORRECTION (C21, C26) |
| RE-P13 HC, HV, L2 past Z | HYPOTHESIS; IMPORT reduced | used only where Z stays as it is | AGREE |
| RE-P14 Einstein's printed lines; one boundary for all | IMPORT, comparison side | right; the merge is Document 10's E1 (its E2 is the zero of the clock rate) | AGREE AFTER CORRECTION (C52) |
| missing: RE-P15, 2ā_O·R/C² = 1 read as the place where O would need C to escape | none | the escape in O's own one-number account: UNTRACED for an arbitrary distribution (Document 10's O1); in the round class with no amount outside, Document 11's T1.5 (SPECIFIC) with P22 (UNTRACED). The escape speed with every reading converted reaches C only at Z (`what_an_observer_receives` (v), L2) | added by C9 |

**The law list.** No law is added and none is offered: AGREE. The laws met, L1, L5, L2, P12, L11: AGREE. RE-P15 joins the list (C9). **Unreviewed laws and imports by result, after the corrections:** G1 to G7 for observers on platforms: none beyond A3.2, A3.3 and the definitions (law (T) for the form 2ā·R/C² = 1); frames in motion: L2 and P12; every sentence "with his premise": L11; the reading of A's second clause as the own surface: RE-P15.

---

## 4. The verdicts

Test numbers are the brief's (1 to 9). Each verdict gives the carrier and my computation.

**V1. G1, the threshold (test 1).** AGREE. lengthOf(𝓜_inside/φ) = Q·R/φ, so R ≤ lengthOf ⟺ φ ≤ Q, with the equality and strict cases alike, for every real amount (k1 T1, 40 000 exact draws). The carriers: conjunct (iii) of `own_length_surface_of_every_observer`, ln f_P − ln f_x ≤ ln(Λ_x/R), is f_P ≤ Q because Λ_x/R = Q/f_x exactly (T3); F10.3 with law (T), f_O/f_x ≤ 2ā·R/C², is f_O ≤ Q (T2). φ = f/γ against `moving_observer_reads`: γ ≥ 1, 0 < f/γ ≤ f, and f/γ = f exactly when u = 0 (T4). For a frame in motion the area radius is taken with no factor: P12, named.

**V2. G1, its forms (tests 1, 3).** AGREE AFTER CORRECTION (C7, C56, C3). The forms at the own place (1/γ ≤ 2ā·R/C²) and on the own surface (2ā_O·R/C² = 1) are right (`own_surface_at_own_place`, `own_length_surface_equality`). But "his words 'where its own weighing puts the escape velocity at c'" are the session's question (msg_625's header; k3 Q2), and calling 2ā_O·R/C² = 1 the escape condition is RE-P15. The last form (escape at C as a speed gives Z for every observer) is right, on `what_an_observer_receives` (iii), (v), with L2 for the speed, which it should name.

**V3. G2 (a) to (e), as conditions for every amount and area radius.** AGREE. Lean Step 2; k1 T6 (φ′ = φ·exp(I) with I = W/C² − ln(γ′/γ); stays, grows, shrinks exactly when I = 0, < 0, > 0) and T7 (a place on two own surfaces needs φ = φ′ where the amount is not zero).

**V4. G2 read with msg_969, and "changes exactly where I ≠ 0" (test 2).** AGREE AFTER CORRECTION (C21, C22). In one arrangement two own surfaces with no place are one and the same empty set whatever I is (K3; k2 C5: 9056 of 20 000 draws had I ≠ 0 and the same empty surface). So "changes exactly where I ≠ 0" holds as a condition for every amount and radius, and in one arrangement wherever one of the two surfaces has a place. This is the qualification Document 10's title review made (its SPEC, F.2 (ii)). In an arrangement that changes in time the surface also moves with the arrangement (RE-P12).

**V5. G3, one moment.** AGREE. The three cases and "on it" exactly as stated (k1 T5, 40 000 exact draws, the cases Q = f and γ = f/Q forced in).

**V6. G4 (a) to (d), the passage.** AGREE. (a) is the intermediate value theorem (Lean Step 3). (b) is right without continuity (K2′ shows the jump with no moment on the surface). (c) is an identity (d ln(Q/φ) = d ln Q − dI along a chain). (d): the passages are the sign changes of D, any number of them (k2 C3, C3′: one chain with 8).

**V7. G5 (a) (test 2).** AGREE AFTER CORRECTION (C11, with C10, C12, C13; RE-P10 by C9). The Lean gives `Tendsto γ l atTop`: the energy factor tends to infinity. "Has no bound" is weaker than the carrier. Q → 0 along the path is a hypothesis of the path (RE-P10).

**V8. G5 (b) to (d).** AGREE. Lean Step 4; k2 C1 (1500 paths, 1492 reaching the tail bound inside the sample; bounded chains, observers on platforms included, end outside).

**V9. G6 and its remark, as stated (with continuity and positivity on [a, b]).** AGREE. Lean Step 5; the remark (a strictly falling chain) is right and is now in Lean (K1). Where the prose drops the continuity, see V12.

**V10. G7, recedes, stays, moves inward ⟺ I < 0, = 0, > 0.** AGREE as conditions; in one arrangement the set of places inside never shrinks where I < 0 and grows strictly exactly where some place has Q in [φ′, φ) (K4); the wording at al-7 takes C24. Along observers on platforms in a still arrangement: recedes where f falls, moves against the quantum where f rises: right.

**V11. G7, the exact class of "never reached" (test 2).** AGREE, both directions. With continuity of D on the stretch and D ≥ 0 at its start, "on the surface at no moment" is "strictly inside at every moment" (K2, both directions in Lean); without continuity the two differ (K2′), so φ < Q at every moment is the exact class of "never on it and never past it". The energy factor: every member has γ_k > f_k/Q_k (k2 C2), so toward infinite distance it tends to infinity (G5 (a)); the converse fails, and the derivation does not claim it: a chain whose energy factor tends to infinity can meet the surface (k2 C2′, every sampled path).

**V12. G7, the rainbow class not empty; CE-3 (test 2).** AGREE AFTER CORRECTION (C14 to C19, C20). The card's (E) asks f and Q continuous and positive on [a, b]; the prose says "on every path with a positive amount inside". A positive amount at each place is not enough: if the infimum of Q on a stretch is zero, no chain with φ never rising and φ < Q exists there (K1, first direction: φ(b) would be a positive lower bound). The exact condition, with no continuity (K1): the amount inside and the clock rate stay above a positive number on the stretch, and then a strictly falling chain exists (k2 C4: 3000 paths with jumps of Q, both chains found). This widens RE-1 (E) and makes the class exact; the prose then says "exactly on the stretches along which ...".

**V13. G7, "passes"; CE-1, CE-2, CE-4.** AGREE. Every chain of bounded energy factor passes on every path from inside to infinite distance (G5 (c)); along observers on platforms where Q = f, which with law (T) is 2ā·R/C² = 1 (k1 T9, exact); CE-1, CE-2 and CE-4 are general (every arrangement, N bodies of arbitrary shape), with no toy calculation.

**V14. I-1 to I-5.** AGREE; I-2's wording takes C44 (the own surface is the set {Q = f(x)²/e}, not "at its place"). I-1 is Document 10's 3.6 (iii); I-3 its 3.6 (ii); I-4 the limit of G6's class; I-5 holds wherever Q stays above a positive number near Z.

**V15. I-6, A's own surface (tests 2, 7).** AGREE AFTER CORRECTION (C33, C34, C37, C38, C40, C41). The statement is right at every place of A's own surface with 0 < f < 1 (Lean Step 6; k1 T8). On file there is no such place in the round class: there 1 − f² = ∫u/r² dr ≥ u(R)/R = Q (Document 11's line on cs-1), so Q = 1 forces f ≤ 0: A's own surface is Z where no amount lies outside it and lies past Z otherwise (k2 C6: 24 000 places with N shells, N from 1 to 50; equality exactly with no amount outside; no place with f > 0 and Q ≥ 1). For an arbitrary distribution, whether A's own surface reaches places with f > 0 is NU-3. Every sentence that uses I-6 says so.

**V16. Section 6, the premise reading (test 3).** AGREE AFTER CORRECTION (C1 to C6, C8, C9). Both messages are in section 2, whole. msg_631's "A." takes the session's option, whose second clause is "it is where that frame would need the speed of light to escape". msg_1121 quotes that sentence and answers "This is also wrong. We can't just say something like this. We need to actually calculate it with our conservation law based field equations." It names no surface, it does not say what the calculation gives, and it does not say that A stands. Two calculations of the clause are on file and give two sets: with every reading converted, the escape speed reaches C only where the integral of f · dr has no bound, Z, the same for every frame (`what_an_observer_receives` (v); Document 10's E2); in the frame's own one-number account, at its own surface (RE-P15; the round class only, T1.5). The derivation names the second "the calculated reading" because it "carries both clauses": that is choosing the reading for him. **In so many words: every statement the derivation makes "with his premise" (6.1 (i) to (iii), section 0's fourth block, the al-7 paragraph "With his premise", N12 to N14, "For the author" (1) to (3)) rests on the reading L11, Document 6's reading of his words; msg_1121 does not carry it.** G1 to G7 and section 8 hold without it. "That is what 'We've already proved this' finds on file" gives his words of 25 November a meaning they cannot have had then (the Lean named was proved on 3 December): C5.

**V17. 6.1 (i), "keeps changing".** AGREE AFTER CORRECTION (C22, C23). As V4; and the line "one number for all of those frames ... ((M5))" cites (M5), which is A's number at clock rate 1; frames sharing another clock rate share 𝓜/φ by A3.3 and `fixed_amount_conserved_iff_fdr_zero`.

**V18. 6.1 (ii), "never reach it".** AGREE AFTER CORRECTION (C17, C45). With the reading: "you never reach it" holds exactly along the chains with φ < Q throughout (V11); "keeps moving" adds I ≠ 0 (V4); the class is not empty exactly where K1's condition holds (V12).

**V19. 6.1 (iii), "will pass thru that location" (tests 3, 7).** AGREE AFTER CORRECTION (C34, C35, C36). The session's message names his question's radius twice: "the radius where the escape velocity is c" (RL-1438 gives v² = 2GM/r, A's amount in A's law: A's own surface) and, in the line before, the radius where the clock rate "goes to zero at that same radius" (Z). The derivation keeps the first and drops the second. In the round class they are one set where no amount lies outside, and A's own surface lies past Z otherwise; so the case "at every place of it where f < 1" has no member there (V15). "The mathematics gives his 'The reason is one of our premises.' in this exact form" gives his sentence a meaning: C36.

**V20. 6.1 (iv), the session's sub-clauses, and the alarm (test 6).** AGREE AFTER CORRECTION (C42, C43, C44). The sub-clauses are the session's words (RL-1438), and the derivation labels their premises (F = 1 − L/r and H3: older than v0.6, UNTRACED): right. But his "A." answered the option with the sub-clauses in it. The first sub-clause ("that radius" for observers on a platform and falling in) differs from the mathematics at every platform with f_P ≠ 1, not only outside a limit of light; it is no alarm because his later words say what the mathematics gives (msg_1119: "They do."; msg_1120: "This is wrong. It also includes frames at rest."). The second ("no place on its way") holds exactly along G7's never-reached class, each frame below C at every moment, whose energy factor tends to infinity toward infinite distance; the derivation's 6.1 (ii) says so, its 6.1 (iv) narrows it to "only in the limit". "The session's 25 November clauses fail only outside the light limit" is therefore exact for the second only.

**V21. 6.2, without the premise; and the merged surface in time (test 4).** AGREE AFTER CORRECTION (C26 to C32). What holds exactly:
- one surface for every frame, for every amount and area radius, holds exactly where I = 0 between every two ((M2), (M3), (M6)): right;
- elsewhere, one surface for all at a finite value of the integral of f · dr is the merge, (M2) with one common ratio α_i/β_i (with A's number, α_i = β_i): right, and exact;
- but the file names two other ways to one surface for all, neither a condition at a finite value: a test by a limiting value, Z (Document 11, E2, item 4), and a surface fixed by the arrangement alone (`what_an_observer_receives`, its docstring). So "one surface for all is the merge" is one alternative of three, the one that is general relativity's premise. None of the three moves with the frame;
- the negation of the reading L11 with the frame dependence kept is a further alternative the derivation does not name: the registration edge moves with the frame (conjunct (E₀)) and is never called a causal boundary (Document 10's U8); where the frame's (β) stops is O1 for an arbitrary distribution;
- "It does not change during the journey" holds in a still arrangement. The derivation's class includes arrangements that change in time, and there {Q(T, ·) = 1} moves with the arrangement, the same for every frame. So "keeps changing" holds for no surface that is the same for every frame, read as a change with the frame;
- Z unchanged: right (section 7).

**V22. Section 7, Z and the registration edge kept apart (test 8).** AGREE. Two surfaces, never one word: the own surface and the registration edge are kept apart (Document 10's O2 named); Z is no frame's own surface; the forbidden phrase for a value is not written; every change is at once. Nothing in sections 4 to 6 uses HC, HV or anything past Z.

**V23. Section 8, the premise and where it stops holding, (1) and (3) (test 5).** AGREE. The merge is general relativity's premise exactly as Document 10 states it: α_i = β_i for every observer (M2), form (b) α_i = β_i = 1 in (7a) with (68a), (69), (70a) of 1916, and the reading of R = α of (14) as every observer's boundary, named in words. No straw figure: agreement with the solution's readings is called agreement, and the departure is (M2) (Document 10's SPEC, physics item 8, 1, and its U11). (1) is k1 T10 and Lean (A); (3) is `conservedOn_fixed_iff`. (2) takes C30 (V21). The burden is on the premise: right. The citation of the merge as Document 10's "E2" takes C52 (its E1).

**V24. Section 8, what observation decides (test 5).** AGREE AFTER CORRECTION (C51). "Between one surface for every observer and each frame's own: none is on file, and none is named": right, Document 10's SPEC, 6 (c). But "None is made" for form (b) is narrower than the file. Since SERIES-ALIGN-14's C14-1 (03:49 PST), 6 (a) carries: "Decided, for form (b) held together with the clock step and the free paths. Document 12 (v2.24.0, 3.5 (v), with (iv′)) excludes it by Mercury's orbit and the Cassini light time", with every condition of its carrier, and "What it does not decide: which surface is an observer's causal boundary, its own surface or one surface for all ((c) below ...); ... form (b) without the clock step and the free paths, which the direct test above, ā·R² read on platforms at places of different clock rate, decides alone, and which stays as it is". The derivation must say both.

**V25. Section 9, the [Z] block and changes 1, 3, 5, 6 (test 7).** AGREE. After the two lead-ins of changes 5 and 6 are put back, the [Z] block is found whole in Document 11's visible text, and every one of its sentences is in the published al-7 line (k3 Q4: 4255 characters, 0 sentences missing). Changes 1 (the premises line), 3 (his words added), 5 and 6 (the lead-ins "At Z, ...") keep every statement.

**V26. Section 9, the al-7 text outside [Z], and changes 2 and 4 (test 7).** AGREE AFTER CORRECTION (C13, C18, C24, C31, C37, C46, C47, C48, C49, C50). Checked sentence by sentence against the carriers: the threshold, the passage along bounded chains and the platform crossing are at strength. Wider than the carriers: "So the premise he named is ..." (a reading, C47); "follows from A3.2 and A3.3 with law (T)" (conjuncts (iii) to (vi) need no law (T)); the chains "exist on every path along which a positive amount lies inside" (C18); "changes ... wherever ... not zero" (C24); "it does not change during the journey" and "the same for every frame and keeps moving" (C31); "at every place of it with f < 1" (C37). Narrower: "has no bound" (C13). Change 2 drops a description of the question's radius that the archive carries (C50). Change 4 drops the published sentence "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii))." and rewords the next one; both published sentences are about an observer's own motion and stand, since G7 is about a quantum and a chain (C49; k3 Q5).

**V27. N12 to N15.** N12, N13, N14: AGREE AFTER CORRECTION (C39 with C49, C38, C25). N12's "which is Z only where no amount lies outside it (cs-1)" leaves out "and lies past Z otherwise", which is what empties the case f > 0. N15 (`own_surface_along_quantum_path`, to come): AGREE.

**V28. Card RE-1 and the scratch Lean.** AGREE. It compiles in my copy, exit 0, on the three standard axioms; every statement is over every real value, every filter (`ι : Type`, universe 0, enough for every path), every function: GENERAL. Its members (`example`) show (P), (E), (L) are not empty and carry nothing. Notes for the freeze (C20): (E) in K1's exact form; (T) and (N) "called" from carriers that cover 𝓜_inside > 0 and ≥ 0 only, so the frozen statement over every real amount keeps the scratch's algebra.

**V29. Section 11, the gate.** AGREE. G1 to G10 as given; N = 1, S = 0, W = 0, T = 0; no number fixes a case (the factor 1/2 of the construction and the witness radius live inside proofs of existence); L in no statement.

**V30. Sections 12 to 14 (what is shown; the objections; for the author).** AGREE AFTER CORRECTION (C19, C40, C53, C41, C54, C55, C32). Section 12 states the reading and O1 as not yet shown: right. The answers to R3, R6 and R11 and the lines "For the author" (1), (3), (4) need the corrections above.

**Test 9, both directions, and the trained habits in both directions.**
- Both directions computed: passes (bounded ⟹ ends outside; never reached ⟹ energy factor tends to infinity; the converse fails, k2 C2′); never reached ⟺ strictly inside (K2 and K2′); the receding chain ⟺ the lower bound (K1); same own surface ⟺ φ = φ′ or both empty (K3).
- Conclusions of the "cannot" kind: "a set read by no frame, which cannot carry the first clause" rests on `what_an_observer_receives` (v) with L2 and on the free-path hypothesis of its (iv): name them (C56); "no observer has the motion of light" rests on L2 (C13).
- The habit toward the textbook: none found; agreement is never used as a reason, and the burden is on (M2).
- The habit toward the author's words: the reading that keeps both clauses of his premise is chosen as "the calculated reading" (V16), and his "reason" is given "an exact form" (V19); both are corrected.
- The habit toward caution: "None is made" (V24) and "only in the limit" (V20) say less than the file: corrected.

---

## 5. The objections, each with the place that answers it

**(a) The objections this check raises, each with the place that answers it** (the derivation's place, or the correction that makes the derivation answer it):

| # | Objection | Answered by |
|---|---|---|
| K-O1 | "msg_1121 makes A, calculated, the frame's own surface." | Section 2 of this report (his whole message); V16; C1 to C6 |
| K-O2 | "The receding chains exist on every path with a positive amount inside." | K1 (the exact condition, both directions); V12; C14 to C20 |
| K-O3 | "The own surface changes exactly where I ≠ 0, in every arrangement." | K3; V4; C21, C22, C24, C25 |
| K-O4 | "The merged surface does not change during the journey, in every arrangement of the class." | RE-P12; V21; C26 to C32 |
| K-O5 | "A's own surface lies at places with 0 < f < 1." | Document 11's line on cs-1; k2 C6; NU-3; V15; C33 to C41 |
| K-O6 | "No observation is made that bears on the merge." | Document 10's SPEC, 6 (a) after C14-1; V24; C51 |
| K-O7 | "'Where its own weighing puts the escape velocity at c' are his words." | msg_625's archive header (k3 Q2); C7 |
| K-O8 | "His question's radius is A's own surface, and only that." | msg_629's first quoted line and RL-1438; V19; C35, C37, C39, C50 |
| K-O9 | "The sub-clauses are not his, so their difference from the mathematics needs no word of his." | RL-1438 (his "A." to the option as asked); msg_1119, msg_1120; V20; C42 |
| K-O10 | "Without the premise, one surface for all is the merge, and nothing else." | Document 11's E2, item 4; `what_an_observer_receives` docstring; conjunct (E₀); V21; C28 |
| K-O11 | "The never-reached chains have an energy factor with no bound, and no more is shown." | `never_reached_limit` (b), Tendsto atTop; V7; C10 to C13 |
| K-O12 | "'No place on its way' holds only in the limit of light." | G6, G7 and 6.1 (ii) of the derivation; V20; C43 |

**(b) The derivation's list R1 to R17, audited** (the standing addition of 6 December, 00:13 PST). R1, R2, R4, R5, R7, R8, R9, R10, R12, R13, R14, R15, R16 and R17 are unfounded and their answers stand. R3's answer stands at places with 0 < f < 1 and needs the round-class line (C40); R6's answer needs K1's condition (C19); R11's answer left out "This is also wrong." and credited msg_1121 with the own surface (C53).

**(c) Unfounded objections to the derivation, for the next reviewer, each with the place that answers it:**

| # | Objection | The place that answers it |
|---|---|---|
| U-a | "The threshold φ ≤ Q lays one number over every observer." | G1: Q is A's ratio, one function of place; each observer's amount enters as 𝓜_inside/φ_O (A3.3); the observers differ by φ (k1 T1 to T3) |
| U-b | "A chain that changes its energy factor by a jump is not physical, so G4 (b) is empty." | G4 (b): the status changes at one moment; every change is at once (A3.4); the members are observers below C at every moment (`moving_observer_reads`) |
| U-c | "K1 weakens G6." | K1 drops the continuity and gives both directions and the strictly falling chain: it shows more than Step 5 (gate G6) |
| U-d | "Since A's own surface is at Z or past Z in the round class, 6.1 (iii) shows nothing." | I-5 holds there (near Z every frame holds the quantum strictly inside wherever Q stays above a positive number); I-6 holds wherever NU-3 puts a place of A's own surface at f > 0; nothing is lost |
| U-e | "Mercury and Cassini settle which surface is the causal boundary." | Document 10's SPEC, 6 (a) after C14-1: "What it does not decide: which surface is an observer's causal boundary" |
| U-f | "The readings along platforms agree with general relativity's solution, so the own surface is general relativity's." | Section 8: agreement is no result; the departure is (M2); Document 10's U11 |
| U-g | "Escape at C, computed with every reading converted, is at Z; so the causal boundary is Z." | THEORY_COMMON 5 (the standing words: the causal boundary is each observer's own, never placed where a clock rate reaches zero); conjunct (Z): Z is the same set for every observer; Document 10's E2; section 6 after C3 and C4 |
| U-h | "Without P12 nothing is shown." | G1 to G7 for observers on platforms need neither L2 nor P12 (I-1, I-3, G5 (b) with Γ = 1); section 12, item 1 |
| U-i | "The registration edge also moves with the frame, so the own surface is not needed for 'keeps changing'." | Section 7 and C28: the edge is never called a causal boundary (Document 10's U8); with the reading L11 the own surface is the one meant; the two are kept apart (O2) |

---

## 6. The corrections

Each correction gives its place, the old words (found exactly once in the derivation, `corrections_check_output.txt`) or the words to add, the new words, and why. The same list as data: `CHECK-DERIVE-RAINBOW-EDGE_work\corrections.json`. **Groups:** (A) the premise reading and his words: C1 to C9, C47, C48, C53 to C55; (B) the energy factor tends to infinity: C10 to C13; (C) where the receding chains exist, and the card: C14 to C20; (D) "keeps changing" in one arrangement and in time: C21 to C25; (E) the merged surface in time and the alternatives: C26 to C32; (F) A's own surface and his question's radius: C33 to C41; (G) the session's sub-clauses: C42 to C44; (H) the rainbow sentence's two parts: C45, C46; (I) the published sentences of changes 4 and 2: C49, C50; (J) the observation on file: C51; (K) citations: C23, C52; (L) the labels of steps of the "cannot" kind: C56.

**Narrowed by these corrections, each said with its mathematics (physics item 9):** (i) "keeps changing exactly where I ≠ 0" becomes exact for every amount and radius and, in one arrangement, wherever one of the two surfaces has a place (K3), in a still arrangement or at one moment (RE-P12); (ii) "the merged surface does not change during the journey" becomes "does not change with the frame; in a still arrangement, not at all"; (iii) "the receding chains exist on every path with a positive amount inside" becomes "exactly where the amount inside and the clock rate stay above a positive number" (K1: an exact class, and wider than the card's continuity); (iv) the case "A's own surface at 0 < f < 1" keeps its statement and is said to have no member in the round class. **Strengthened:** the energy factor tends to infinity (C10 to C13); the receding chain without continuity and strictly falling, in Lean (C20); the observation on file for form (b) (C51); "no place on its way" for the whole never-reached class (C43); the published sentences of change 4 kept (C49).

---

C1. **Section 6, the premise as used.**
   - Old: - So the premise, used exactly as he named it: **at each moment, the causal boundary of a quantum is read by the frame it is with: it is that frame's own surface.**
   - New: - So the premise is read here, with Document 6's reading L11 (HINT, on his msg_625, msg_1243 and msg_1407 (B)), as: **at each moment, the causal boundary of a quantum is read by the frame it is with, and it is that frame's own surface.** His msg_1121 names no surface: it answers the escape sentence with "This is also wrong." and asks for the calculation. Every statement of 6.1 made "with the premise" rests on this reading; G1 to G7 hold without it.
   - Why: msg_1121 does not carry the reading (test 3). The archive gives his whole message: it answers the sentence of A's second clause with "This is also wrong." and asks for a calculation; it names no surface and does not say that A stands. The result rests on the reading, and the derivation must say so in so many words.
C2. **Section 6, the second clause.**
   - Old: - Its second clause is the one his msg_1121 says must be calculated, never just said: "We need to actually calculate it with our conservation law based field equations."
   - New: - Its second clause is the sentence his msg_1121 answers, in full: "This is also wrong. We can't just say something like this. We need to actually calculate it with our conservation law based field equations."
   - Why: The first sentence of his answer was left out where the derivation uses the message; his words are quoted whole where they carry a step.
C3. **Section 6, the calculated clause.**
   - Old: - Calculated with law (T), the surface a frame reads is that frame's own surface. On it the frame's own law, written with the amount it reads, gives 2G·m_O/(C²R) = 1 and 2ā_O·R/C² = 1 (G1, its forms). That is the place where "its own weighing puts the escape velocity at c" (msg_625).
   - New: - Two calculations of the escape clause are on file, and they give two sets. (1) With every reading converted (the frame's account (α)): the escape speed is below C wherever the integral of f · dr is finite, and reaches C only where it has no bound, at Z, the same set for every frame (`what_an_observer_receives` (iii), (v); special relativity at a place, L2). (2) In the frame's own one-number account (β), the amount it reads laid over every place: escape at C where 2G·m_O/(C²R) = 1, that is 2ā_O·R/C² = 1 with law (T) in its units (`own_length_surface_equality`): its own surface. Taking 2ā_O·R/C² = 1 as the escape condition is RE-P15 (UNTRACED for an arbitrary distribution, Document 10's O1; in the round class with no amount outside, Document 11's T1.5, SPECIFIC, with P22). "Where its own weighing puts the escape velocity at c" is the session's question of 25 November; his answer to it was "yes (as long as this is what conservation laws and the math say)" (msg_625).
   - Why: The derivation calls one of two calculations on file "the calculated reading". Both are calculations; the step from 2ā_O·R/C² = 1 to escape at C is unlabelled; the quoted phrase is the session's, not his (k3 Q2).
C4. **Section 6, choosing between the two.**
   - Old: - Read as a speed reaching C, the second clause gives Z for every frame alike (G1, last form): a set read by no frame, which cannot carry the first clause. The calculated reading carries both clauses.
   - New: - Calculation (1) gives Z for every frame alike (G1, last form): one set for every frame, which does not carry the first clause. Calculation (2) carries both clauses. Taking (2) is the reading L11, not a result of msg_1121: his words do not say which calculation they ask for.
   - Why: Choosing the reading that keeps both clauses of his premise is choosing a reading for him (test 3).
C5. **Section 6, what is on file.**
   - Old:   - That is what "We've already proved this" finds on file.
   - New:   - What he referred to on 25 November with "We've already proved this." is not read here: the Lean statements named above were proved on 3 December, after his message.
   - Why: Gives his words a meaning they cannot have had on 25 November.
C6. **Section 6, the word.**
   - Old: - Calling that surface the causal boundary is his reading (HINT, L11). It is a word, not a statement of mathematics, and no equation below depends on it.
   - New: - Calling that surface the causal boundary is Document 6's reading (L11), a HINT on his words; he has not named the surface (msg_1243's archive note: he did not write "yes" to the surface described). It is a word, not a statement of mathematics, and no equation below depends on it.
   - Why: L11 is "Document 6's reading" on Document 11's page; the archive of msg_1243 says he did not say yes to the surface by name.
C7. **Section 4, G1, its forms (second bullet).**
   - Old: That is the form his words "where its own weighing puts the escape velocity at c" (msg_625) take when they are calculated with law (T), as his msg_1121 asks (script A2).
   - New: Read as the escape condition of O's own one-number account (RE-P15, UNTRACED in general), that is the form of the session's question of 25 November "where its own weighing puts the escape velocity at c", to which his answer was "yes (as long as this is what conservation laws and the math say)" (msg_625) (script A2).
   - Why: The quoted words are the session's question (msg_625's archive header), not his.
C8. **Section 1, his further words.**
   - Add: Add after the msg_1162 line: msg_1240: The author (3 December 2026): "There's a chance it's not defined at the casual boundary. That's fine. The definition of the causual boundary is where the math breaks down. So, this result is expected"; msg_1243: The author (3 December 2026), to "Which surface is "where the math breaks down": "The causal boudary of the frame of reference we're doing the calculations in."; msg_1407: The author (5 December 2026), to (B) "the boundary comes out the same whichever route is taken ... set by the same condition in each observer's own units; not that every observer gets the same distance": "yes to both questions above". With them: where the frame's own one-number calculation (β) breaks down is its own surface in the round class with no amount outside (Document 11, T1.5, SPECIFIC); for an arbitrary distribution it is Document 10's O1.
   - Why: His later words (3 and 5 December) give his own definition of the causal boundary; later words lead (THEORY_COMMON 5). They carry the reading L11 in the round class only.
C9. **Section 3, premise table.**
   - Add: Add RE-P15: "2ā_O·R/C² = 1 (equivalently 2G·m_O/(C²R) = 1) is where O would need C to escape": UNTRACED for an arbitrary distribution (O1); in the round class with no amount outside, Document 11's T1.5 (SPECIFIC) with P22 (UNTRACED); what rests on it: the reading of A's second clause as the own surface (section 6) and the al-7 sentence on it. Amend RE-P10's label to: f → 1 DEFINITION (A's units); Q → 0 a HYPOTHESIS of the path (the area radius without bound along it, the amount inside bounded by A3.1 with no negative amount), as the Lean takes it. Amend RE-P11's first cell to "Document 6's reading L11 of his premise A (msg_1121 names no surface)" and add msg_1240, msg_1243, msg_1407 (B) to its sources. Add to RE-P4: "and that no observer has the motion of light (|u| < C)". Law list: add RE-P15.
   - Why: The table must carry every premise a result rests on (physics item 7).
C10. **Section 0, the exact class (energy factor).**
   - Old: On a path to infinite distance, every such chain has an energy factor relative to the platforms with no bound.
   - New: On a path to infinite distance, the energy factor of every such chain relative to the platforms tends to infinity.
   - Why: The carrier is stronger: `never_reached_limit` (b) gives Tendsto γ l atTop, not only no bound.
C11. **G5 (a).**
   - Old: then φ → 0 and γ has no bound: the frames it is with approach the motion of light;
   - New: then φ → 0 and γ tends to infinity: the frames it is with approach the motion of light;
   - Why: As C10.
C12. **G7, the rainbow class.**
   - Old: On a path to infinite distance every chain in it has γ with no bound (G5 (a)), and no chain of bounded energy factor is in it (G5 (b)).
   - New: On a path to infinite distance γ tends to infinity along every chain in it (G5 (a)), and no chain of bounded energy factor is in it (G5 (b)). The converse does not hold: a chain whose energy factor tends to infinity can meet the surface (check k2, C2′).
   - Why: As C10; both directions stated.
C13. **Section 9, al-7 (energy factor).**
   - Old: on a path to infinite distance their energy factor relative to the platforms has no bound, and their limit is the motion of light, which no observer has.
   - New: on a path to infinite distance their energy factor relative to the platforms tends to infinity, and their limit is the motion of light, which no observer has (special relativity at a place, L2).
   - Why: As C10; the last clause rests on L2.
C14. **Section 0, where the receding chains exist.**
   - Old:   - Such chains exist on every path along which a positive amount lies inside, with a surface that only recedes (G6).
   - New:   - Such chains exist, with a surface that only recedes, exactly on the stretches of path along which the amount inside and the clock rate stay above a positive number (G6 as widened by K1; wherever both are continuous and positive, in particular).
   - Why: RE-1 (E) asks continuity, and the prose drops it; with a positive amount inside at every place but an infimum of zero on a stretch, no receding chain exists there (K1, its first direction). K1 gives the exact condition, no continuity, and the strictly falling chain in Lean.
C15. **G7, the rainbow class (where it is not empty).**
   - Old:   - It is not empty on any path with a positive amount inside (G6).
   - New:   - It is not empty exactly on the stretches along which the amount inside and the clock rate stay above a positive number (G6; K1).
   - Why: As C14.
C16. **G7, CE-3.**
   - Old: does not hold along every chain of G6, on every path with a positive amount inside.
   - New: does not hold along every chain of G6, on every stretch along which the amount inside and the clock rate stay above a positive number (K1).
   - Why: As C14.
C17. **6.1 (ii), second bullet.**
   - Old:   - That class is not empty on any path along which a positive amount lies inside, with a surface that never moves inward and can be made to recede at every moment (G6 and its remark).
   - New:   - That class is not empty exactly on the stretches along which the amount inside and the clock rate stay above a positive number, with a surface that never moves inward, and recedes at every moment along a strictly falling member (G6; K1 proves both, with no continuity).
   - Why: As C14; K1 also puts the remark in Lean.
C18. **Section 9, al-7 (where the chains exist).**
   - Old: such chains exist on every path along which a positive amount lies inside, with a surface that only recedes;
   - New: such chains exist, with a surface that only recedes, exactly on the stretches of the path along which the amount inside and the clock rate stay above a positive number;
   - Why: As C14.
C19. **Section 13, R6.**
   - Old: G6, CE-3: the receding chains exist on every path with a positive amount inside;
   - New: G6, CE-3 (with K1): the receding chains exist exactly on the stretches along which the amount inside and the clock rate stay above a positive number;
   - Why: As C14.
C20. **Section 10, card RE-1.**
   - Add: (E): replace the continuity hypotheses by the exact statement of K1 (`receding_chain_iff_lower_bound`, compiled in the checker's scratch): a chain with φ never rising, 0 < φ ≤ f, φ < Q exists on [a, b] exactly when min(f, Q) has a positive lower bound there, and then a strictly falling one exists. (T) and (N): the carriers called cover 𝓜_inside > 0 (conjunct (iii)) and 𝓜_inside ≥ 0 (conjunct (v)) only; the frozen statement, over every real amount, keeps the scratch's direct algebra for the rest. N stays 1.
   - Why: Strength: the card can carry the exact class, and its pseudo code must not claim a call that covers less than the statement.
C21. **Section 0, 'keeps changing'.**
   - Old:   - "During the journey, the causal boundard keep changing." holds exactly where I ≠ 0 between successive frames. The surface then changes at once and wholly, with no place in common with the previous one.
   - New:   - "During the journey, the causal boundard keep changing." holds exactly where I ≠ 0 between successive frames, as a condition for every amount inside and area radius, between frames compared at one moment or in an arrangement every part of which is still. In one arrangement it holds wherever one of the two surfaces has a place (K3). The surface then changes at once and wholly, with no place in common with the previous one. In an arrangement that changes in time the surface also moves with the arrangement (RE-P12).
   - Why: Two own surfaces with no place are the same empty set whatever I is (K3; k2 C5: 9056 of 20000 draws). Document 10's title review made the same qualification (its SPEC, F.2 (ii)). In time, Q itself changes.
C22. **6.1 (i), first bullet.**
   - Old:   - It changes exactly where I ≠ 0 between the successive frames the quantum is with, and then wholly: the new surface has no place in common with the old where the amount inside is not zero (G2 (d), (e)). The change is at once.
   - New:   - It changes exactly where I ≠ 0 between the successive frames the quantum is with (as a condition for every amount and area radius; in one arrangement, wherever one of the two surfaces has a place, K3), and then wholly: the new surface has no place in common with the old where the amount inside is not zero (G2 (d), (e)). The change is at once. In an arrangement that changes in time the surface also moves with the arrangement (RE-P12).
   - Why: As C21.
C23. **6.1 (i), third bullet (the carrier).**
   - Old: There one number for all of those frames is what the conservation laws allow, since their clock rates agree ((M5)).
   - New: There one number for all of those frames is what the conservation laws allow, since their clock rates agree (`fixed_amount_conserved_iff_fdr_zero`; (M5) is its case with A's number, clock rate 1).
   - Why: (M5) is about A's fixed number; frames with a common clock rate other than 1 share the number 𝓜/φ by A3.3 and `fixed_amount_conserved_iff_fdr_zero`.
C24. **Section 9, al-7, 'keeps changing' and 'grows'.**
   - Old: with his premise it changes at once wherever the integral of f · dr between successive frames, the work of their motion included, is not zero, and then wholly, with no place in common with the surface before; along observers on platforms that is every stretch on which the clock rate changes; the set inside it grows exactly where the frame's clock rate falls.
   - New: with his premise it changes at once wherever the integral of f · dr between successive frames, the work of their motion included, is not zero (in an arrangement every part of which is still, and wherever the surface has a place), and then wholly, with no place in common with the surface before; along observers on platforms that is every stretch on which the clock rate changes; the condition for the inside grows exactly where the frame's clock rate falls, and the set of places inside never shrinks there.
   - Why: As C21; K4: in one arrangement the set grows strictly only where some place has Q between the two clock rates.
C25. **Section 9, N14.**
   - Old: "with his premise, the own surface of the frame the quantum is with changes exactly where the integral of f · dr between successive frames is not zero (7.4, al-7); for a zero that moves, not derived"
   - New: "with his premise read as Document 6's L11, the own surface of the frame the quantum is with changes exactly where the integral of f · dr between successive frames, the work of their motion included, is not zero, in an arrangement every part of which is still and wherever it has a place (7.4, al-7); for a zero that moves, not derived"
   - Why: As C1 and C21.
C26. **Section 0, the merged surface.**
   - Old:   - The merged surface does not change during the journey.
   - New:   - The merged surface does not change with the frame; in an arrangement every part of which is still it does not change at all, and in one that changes in time it moves with the arrangement, the same for every frame.
   - Why: The class of the derivation includes arrangements that change in time; there {Q(T, ·) = 1} moves with T.
C27. **6.2, A's number.**
   - Old: It does not change during the journey. A quantum on a path from Q ≥ 1
   - New: It does not change with the frame (in a still arrangement, not at all; in one that changes in time, with the arrangement, the same for every frame). A quantum on a path from Q ≥ 1
   - Why: As C26.
C28. **6.2, one surface for all.**
   - Old: - **Otherwise one surface for all is the merge** (Document 10, 3.2): one frame's number laid over every place (α_i = β_i).
   - New: - **Otherwise one surface for all at a finite value of the integral of f · dr is the merge** (Document 10, 3.2): one frame's number laid over every place (α_i/β_i the same for every frame; with A's number, α_i = β_i). The file names two other ways to one surface for all, neither a condition at a finite value of the integral: a test by a limiting value (Z; Document 11, E2, item 4) and a surface fixed by the arrangement alone (`what_an_observer_receives`, its docstring). None of the three moves with the frame. Without the reading L11 but with the frame dependence kept, the file holds surfaces that move with the frame and are not the own surface: the registration edge (conjunct (E₀); never called a causal boundary, Document 10's U8) and, for an arbitrary distribution, where the frame's (β) stops (O1).
   - Why: Test 4: one surface for all is one alternative of several; the merge is exact for the conditions at a finite value of the integral, and (M2)'s general form is the common ratio.
C29. **6.2, moving surfaces.**
   - Old: No surface on file at a finite value of the integral of f · dr is the same for every frame and moves:
   - New: No surface on file at a finite value of the integral of f · dr is the same for every frame and moves with the frame:
   - Why: As C26.
C30. **Section 8 (2).**
   - Old: - (2) During the journey the merged surface does not change, while the surface read by the frame it is with changes at once wherever I ≠ 0 between successive frames (G2).
   - New: - (2) During the journey the merged surface does not change with the frame (in a still arrangement, not at all), while the surface read by the frame it is with changes at once wherever I ≠ 0 between successive frames (G2).
   - Why: As C26.
C31. **Section 9, al-7 (without his premise).**
   - Old: with A's number it is A's own surface for every frame, it does not change during the journey, and a quantum on a path to infinite distance passes it wherever it lies at places with f > 0; with the zero kind it is Z. No surface on file at a finite value of the integral of f · dr is the same for every frame and keeps moving: "keeps changing" holds with his premise, and for none of these surfaces without it.
   - New: with A's number it is A's own surface for every frame, it does not change with the frame (in a still arrangement, not at all), and a quantum on a path to infinite distance passes it wherever it lies at places with f > 0; with the zero kind it is Z. No surface on file at a finite value of the integral of f · dr is the same for every frame and moves with the frame: "keeps changing", read as a change with the frame, holds with his premise, and for none of these surfaces without it; the edge of what an observer registers also moves with the frame and is never called a causal boundary.
   - Why: As C26 and C28.
C32. **Section 14, For the author (4).**
   - Old: - (4) Without the premise nothing keeps changing.
   - New: - (4) Without the premise, no surface that is the same for every frame changes with the frame; in an arrangement every part of which is still, none changes at all.
   - Why: As C26.
C33. **I-6, second bullet.**
   - Old:   - At every place of it where 0 < f < 1, every frame there has φ = f/γ ≤ f < 1,
   - New:   - At every place of it where 0 < f < 1 (in the round class there is none: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3), every frame there has φ = f/γ ≤ f < 1,
   - Why: The statement is proved for every such place; on file there is no such place in the round class (Document 11's line on cs-1: 1 − f² = ∫u/r² ≥ u(R)/R; check k2 C6, 24000 places, none with f > 0 and Q ≥ 1), and NU-3 elsewhere. A result whose case has no member on file says so.
C34. **6.1 (iii), second bullet.**
   - Old:   - At every place of it where f < 1, the quantum is strictly inside the own surface of every frame it can be with there (I-6).
   - New:   - At every place of it where 0 < f < 1 (in the round class there is none: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3), the quantum is strictly inside the own surface of every frame it can be with there (I-6).
   - Why: As C33; at f = 0 there is no frame.
C35. **6.1 (iii), first bullet (his question's radius).**
   - Old:   - His question's radius is where the escape velocity read with A's amount is C: A's own surface, Q = 1.
   - New:   - The session's message names his question's radius twice: "the radius where the escape velocity is c" (RL-1438: v² = 2GM/r, A's amount in A's law: A's own surface, Q = 1) and, in the line before, the radius where the clock rate of an observer on a platform "goes to zero at that same radius" (in the session's words; Z). In the round class with no amount outside they are one set (cs-1); otherwise two, and both are kept.
   - Why: Choosing one of the two descriptions the archive carries gives the session's question a meaning; the published al-7 used the other one.
C36. **6.1 (iii), last bullet.**
   - Old:   - So, with the premise, the mathematics gives his "The reason is one of our premises." in this exact form: at that location the boundary of the frame the photon is with lies elsewhere.
   - New:   - So, with the premise read as L11: at every place of that radius with 0 < f < 1 (none in the round class) the own surface of the frame the photon is with lies elsewhere, and near Z every frame holds the photon strictly inside its own surface (I-5). Whether this is the reason his words name is not read here.
   - Why: "In this exact form" gives his sentence a meaning; and its case has no member on file in the round class.
C37. **Section 9, al-7 (A's own surface).**
   - Old: his question's radius, where the escape velocity read with A's amount is C, is A's own surface, Q = 1; at every place of it with f < 1 the quantum is strictly inside the own surface of every frame it can be with there,
   - New: his question's radius, where the escape velocity read with A's amount in A's law is C, is A's own surface, Q = 1, and the radius where the clock rate of an observer on a platform reaches zero is Z, one set in the round class with no amount outside (cs-1); at every place of A's own surface with 0 < f < 1 (in the round class there is none: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3) the quantum is strictly inside the own surface of every frame it can be with there,
   - Why: As C33 and C35.
C38. **Section 9, N13.**
   - Old:   - Proposed, inserted before it: With the premise he named, at every place of that radius where f < 1 the quantum is strictly inside the own surface of every frame it is with, so that place is not its frame's boundary (7.4, al-7); at Z itself:
   - New:   - Proposed, inserted before it: With the premise he named, read as Document 6's L11, at every place of that radius where 0 < f < 1 the quantum is strictly inside the own surface of every frame it is with, so that place is not its frame's boundary (7.4, al-7); in the round class there is no such place (cs-1); at Z itself:
   - Why: As C1 and C33.
C39. **Section 9, N12.**
   - Old: His words of that day answer a question on the radius where the escape velocity read with A's amount is C, which is Z only where no amount lies outside it (cs-1).
   - New: His words of that day answer the session's question on "the radius where the escape velocity is c", which the session's line before it put where the clock rate of an observer on a platform goes to zero: A's own surface with the escape read with A's amount in A's law, and Z; in the round class A's own surface is Z where no amount lies outside it and lies past Z otherwise (cs-1); for an arbitrary distribution, NU-3.
   - Why: As C35 and C33: "Z only where no amount lies outside it" leaves out "past Z otherwise", which is what empties the case f > 0.
C40. **Section 13, R3.**
   - Old: I-6, scratch (A): at every place of A's own surface with f < 1 it is strictly inside the own surface of every frame there; on it only where I(A, O) = 0
   - New: I-6, scratch (A): at every place of A's own surface with 0 < f < 1 it is strictly inside the own surface of every frame there; on it only where I(A, O) = 0; in the round class A's own surface has no place with f > 0 (cs-1), and there I-5 answers it
   - Why: As C33.
C41. **Section 14, For the author (3).**
   - Old: - (3) At every place of A's own surface below A's clock rate, the photon is inside the own surface of every frame it can be with.
   - New: - (3) At every place of A's own surface where the clock rate is above zero and below A's, the photon is inside the own surface of every frame it can be with. In the round class A's own surface has no such place: it is Z, or lies past Z (cs-1).
   - Why: As C33.
C42. **6.1 (iv), last bullet.**
   - Old:   - Neither sub-clause is his, so neither is an alarm. They are listed so that no later agent takes them as his.
   - New:   - Neither sub-clause is in his words, but his "A." answered the option as asked, sub-clauses included (RL-1438). The first sub-clause's difference from today's mathematics is no alarm because his later words say what the mathematics gives: msg_1119 ("They do.", to observers on platforms at different depths having different boundaries) and msg_1120 ("This is wrong. It also includes frames at rest."). The second holds exactly along the never-reached class (each frame below C at every moment), not only in its limit. They are listed so that no later agent takes them as his.
   - Why: His "A." was an answer to the option text that held the sub-clauses; the reason for no alarm is his later words, which the derivation has on file.
C43. **6.1 (iv), second bullet.**
   - Old: "No place on its way" holds only in the limit of the motion of light, the limit of G6's class.
   - New: "No place on its way" holds exactly along the never-reached chains of G7, each frame below C at every moment, whose energy factor tends to infinity toward infinite distance (the motion of light is their limit); for one observer in free motion it does not hold (I-2).
   - Why: 6.1 (ii) reads the sub-clause as the class; 6.1 (iv) narrowed it to the limit.
C44. **6.1 (iv), first bullet.**
   - Old: Each member of a family falling in has its own surface, {Q = f²/e} at its place (I-2).
   - New: Each member of a family falling in has its own surface, the set {Q = f(x)²/e}, with f(x) the clock rate at its place x (I-2).
   - Why: The own surface is a level set over every place, not a place.
C45. **6.1 (ii), first bullet.**
   - Old:   - It holds exactly for the rainbow class of G7: frames whose clock rate stays below Q at the quantum's place.
   - New:   - "you never reach it" holds exactly for the chains whose clock rate stays below Q at the quantum's place; the whole sentence, with "keeps moving" read as in (i), along those of them whose clock rate keeps changing (G7's rainbow class: never rising, not constant).
   - Why: "Exactly for the class φ < Q" is the class of "never reach"; "keeps moving" adds I ≠ 0.
C46. **Section 9, al-7 (the rainbow sentence).**
   - Old: "It keeps moving and you never reach it.": with his premise it holds exactly along the chains whose clock rate stays below Q at the quantum's place;
   - New: "It keeps moving and you never reach it.": with his premise, "you never reach it" holds exactly along the chains whose clock rate stays below Q at the quantum's place, and the whole sentence along those of them whose clock rate keeps changing;
   - Why: As C45.
C47. **Section 9, al-7, first paragraph (the premise).**
   - Old: So the premise he named is that the causal boundary of a quantum, at each moment, is the own surface of the frame it is with. That each frame's surface is its own, set by its clock rate alone and with no place in common with another's unless the integral of f · dr between them, the work that changes their motion included, is zero, follows from A3.2 and A3.3 with law (T) ( `own_length_surface_of_every_observer`, `merge_of_own_surfaces` ); reading that surface as the causal boundary is his (HINT, L11).
   - New: Read with Document 6's reading L11 (HINT), the premise he named takes the causal boundary of a quantum, at each moment, as the own surface of the frame it is with; his words of 3 December ask for the calculation and name no surface, and every sentence below that begins "with his premise" rests on this reading. That each frame's surface is its own, set by its clock rate alone and with no place in common with another's unless the integral of f · dr between them, the work that changes their motion included, is zero (for an observer in motion with P12), follows from A3.2, A3.3 and the definition of the length (law (T) only for the forms with the holding acceleration) ( `own_length_surface_of_every_observer`, `merge_of_own_surfaces` ); reading that surface as the causal boundary is Document 6's reading (L11), a HINT on his words.
   - Why: As C1, C3 and C6; conjuncts (iii) to (vi) need no law (T).
C48. **Section 9, al-7, first paragraph (the calculated clause).**
   - Old: Calculated with law (T), the surface a frame reads is its own surface (3.1 (iv)), on which its own law, written with the amount it reads, gives 2G·m/(C²R) = 1; read as a speed that reaches C, the same words give every observer the same set, Z, which no frame reads as its own (3.1 (iii)).
   - New: Calculated in the frame's own one-number account, the place where it would need C to escape is its own surface (3.1 (iv)), on which its own law, written with the amount it reads, gives 2G·m/(C²R) = 1 (that reading of the escape is UNTRACED for an arbitrary distribution; in the round class, T1.5); calculated with every reading converted, as a speed that reaches C, the same words give every observer the same set, Z, which no frame reads as its own (3.1 (iii)).
   - Why: As C3.
C49. **Section 9, change 4 (and N12's first sentence).**
   - Old:   - **New:** "Of the surfaces an observer itself can reach in its own motion below C, only the edge of what it registers is never reached (3.7 (iii));".
   - New:   - **New:** "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii)). Of the surfaces the mathematics gives, only the edge of what an observer registers is never reached by that observer, in any motion below C (3.7 (iii));" (the published sentences, with "by that observer" added). N12's first proposed sentence likewise: "Of the surfaces examined, that picture matches, for an observer's own motion, only that edge."
   - Why: The published sentences are about an observer's own motion and stand; G7 is about a quantum and a chain, a different subject; dropping the first sentence loses a published statement (never weaker), and the new wording ("of the surfaces it can reach, only one is never reached") does not read.
C50. **Section 9, change 2.**
   - Old:   - **Why:** the archive gives that question as the one he answered, and that radius is A's own surface. It is Z only in the round class with no amount outside it (cs-1); the text says so where it applies.
   - New:   - **Why:** the archive gives that question as the one he answered; the session's line before it put the same radius where the clock rate goes to zero. Today the question's words name A's own surface (escape read with A's amount in A's law) and the line before it names Z: one set in the round class with no amount outside (cs-1), A's own surface past Z otherwise. **New, corrected:** answering the question "Is the radius where the escape velocity is c the event horizon you mean, with the math continuous there?", asked after the session's line that the clock rate of an observer on a platform goes to zero at that same radius.
   - Why: Keep both descriptions the archive carries (C35).
C51. **Section 8, what observation decides.**
   - Old: That tests Einstein's (7a) number, not his solution (14), whose observers on platforms hold 𝓜/f. None is made.
   - New: That tests Einstein's (7a) number, not his solution (14), whose observers on platforms hold 𝓜/f. Since SERIES-ALIGN-14 (C14-1, 03:49 PST), that SPEC's 6 (a) carries the decision on file: form (b) held together with the clock step and the free paths is excluded by Mercury's orbit and the Cassini light time (Document 12, 3.5 (v) with (iv′); G12.1 to G12.3, REV-16), with every condition of its carrier (the round still setting, P21, SPECIFIC and flagged; the rulers' class; Mercury and Cassini a worked example with the author for his yes). It does not decide which surface is an observer's causal boundary (6 (c)), nor form (b) without the clock step and the free paths: the direct test above is not made.
   - Why: "None is made" is narrower than the file (physics item 9): the decision of form (b) with the clock step and the free paths is on file.
C52. **Section 3, RE-P14, and section 8's first line.**
   - Old: | RE-P14 | Einstein's printed lines; one causal boundary for every observer | IMPORT, comparison side | Document 10, 3.3, E2 | section 8 only |
   - New: | RE-P14 | Einstein's printed lines; one causal boundary for every observer | IMPORT, comparison side | Document 10, 3.3, E1 (the merge) and E2 (the reading of R = α); Document 11, E2 | section 8 only |
   - Why: Document 10's merge is its E1; its E2 is the zero of the clock rate.
C53. **Section 13, R11.**
   - Old: | R11 | "His word of 3 December withdrew option A." | Section 6: msg_1121 asks that the escape clause be calculated; calculated with law (T) it is the frame's own surface (G1, `own_length_surface_equality`); the frame dependence is what msg_1119 ("They do."), msg_969 and msg_623 restate |
   - New: | R11 | "His word of 3 December withdrew option A." | Section 6: msg_1121 answers A's second clause with "This is also wrong." and asks for the calculation; it does not say whether A's first clause stands, and it names no surface. The frame dependence stands on msg_1119 ("They do."), msg_1120, msg_969 and msg_623; the own surface as that boundary is Document 6's reading L11 (HINT), not msg_1121 |
   - Why: The answer left out his first sentence and credited msg_1121 with the own surface.
C54. **Section 14, For the author (1).**
   - Old: - (1) With the premise he named, his rainbow sentence holds exactly along the chains of frames whose clock rate stays below Q at the photon's place.
   - New: - (1) With the premise he named, read as Document 6's L11 (the boundary of a frame is its own surface), "you never reach it" holds exactly along the chains of frames whose clock rate stays below Q at the photon's place.
   - Why: As C1 and C45.
C55. **Section 14, For the controlling session (2).**
   - Old: With this derivation, after its check, they also match, with his premise, the own surface of the frame the quantum is with along the class of G7.
   - New: With this derivation, after its check, they also match, with his premise read as L11, the own surface of the frame the quantum is with along the class of G7.
   - Why: As C1.
C56. **Section 4, G1, last form.**
   - Old: So that reading is read by no frame.
   - New: So that reading is read by no frame as its own (the speed with special relativity at a place, L2, IMPORT reduced).
   - Why: A conclusion of the 'cannot' kind names its premises (physics item 7).

---

## 7. What is not yet understood (exact statements)

1. Which calculation his msg_1121 asks for, for A's second clause: with every reading converted it gives Z, the same set for every frame; in the frame's own one-number account it gives the frame's own surface. His words do not say which; the derivation's "with his premise" takes the second (L11).
2. Whether 2ā_O·R/C² = 1, O's own surface, is where O's own one-number account needs C to escape, and where it breaks down, for an arbitrary distribution: Document 10's O1 (in the round class with no amount outside, T1.5, SPECIFIC).
3. Whether A's own surface reaches places with f > 0 for an arbitrary distribution: Document 11's NU-3 (in the round class it does not: Z or past Z).
4. For frames in motion, the area radius with no factor: P12 (Document 10's O3).
5. In an arrangement that changes in time, the comparison of a frame's clock rate at two moments through the integral of f · dr: RE-P12 (the moment shared by separated bodies, DERIVE-T, pending).

None of these is closed by a law, and none is offered one.

---

## 8. For the author, and for the controlling session

**For the author.** No question. What the mathematics gives, with the premise read as Document 6's L11 and without it, is in section 4 (V16 to V21); nothing is handed to him to confirm. Listed, nothing to answer:
- With his premise read so (each frame's causal boundary is its own surface), "you never reach it" holds exactly along the chains of frames whose clock rate stays below A's ratio at the photon's place; along observers on platforms the photon reaches and passes that surface where 2ā·R/C² = 1.
- His msg_1121 names no surface; the reading is the project's (L11), and the derivation will say so.
- In the round class, the radius of his question is Z where no amount lies outside it and lies past Z otherwise, so the photon passing "that location" is the passage of Z, which Document 11's 3.9 (xii) to (xiv) compute, unchanged.

**For the controlling session.**
1. Run `python -I -B -X utf8 compose_report.py` in the work folder to write this report to its path (the harness refused the checker's own write).
2. Apply C1 to C56 to the derivation (or hand them back to its author), then freeze card RE-1 with (E) in K1's form (C20); K1's Lean is in `LEAN\patterns_codex2\check_rainbow_edge\RainbowEdgeCheck.lean` for the Lean writer to take into the Part I root.
3. The next-release texts al-7 and N12 to N15 go in only after the corrections (C13, C18, C24, C25, C31, C37 to C39, C46 to C50).
4. FOR_CHRIS 9.1, items 1 and 3: the derivation's line "they also match, with his premise, the own surface ..." takes "read as L11" (C55).
5. Watering down: none in this check. Every narrowing is listed with its mathematics; no result is called "not shown" where the derivation shows it.

---

## 9. Files, and the time

- `TR\docs\gr-doc11-beyond\reviews\CHECK-DERIVE-RAINBOW-EDGE.md`: this report, composed by `CHECK-DERIVE-RAINBOW-EDGE_work\compose_report.py` from `rows.json` and `corrections.json`.
- `TR\docs\gr-doc11-beyond\reviews\CHECK-DERIVE-RAINBOW-EDGE_work\`: `k1_threshold_and_frames.py`, `k1_output.txt`; `k2_chains_and_paths.py`, `k2_output.txt`; `k3_words_quotes_z_block.py`, `k3_output.txt`; `corrections.py`, `corrections.json`, `corrections_section.md`, `corrections_check_output.txt`; `make_rows.py`, `rows.json`, `compose_report.py`, `words_check_output.txt`; `RainbowEdgeCheck.lean.txt`; `compile_RainbowEdge_copy.log`, `compile_RainbowEdgeCheck.log`.
- `LEAN\patterns_codex2\check_rainbow_edge\`: `RainbowEdge.lean` (the deriver's file, copied), `RainbowEdgeCheck.lean` (mine), `compile_check.log`, `compile_check2.log`.
- Rows finished: Sun Dec  6 04:30:51 PST 2026 (by `date`).
