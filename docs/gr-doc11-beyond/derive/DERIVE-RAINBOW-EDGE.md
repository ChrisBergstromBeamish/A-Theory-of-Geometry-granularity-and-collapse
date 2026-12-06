# DERIVE-RAINBOW-EDGE · item a4 of `gr-doc11-beyond`: the own surface of the frame an outgoing quantum is with, along its whole path, for every chain of frames

**State:** CHECKED, corrections applied. The independent check CHECK-DERIVE-RAINBOW-EDGE (`TR\docs\gr-doc11-beyond\reviews\CHECK-DERIVE-RAINBOW-EDGE.md`, rows finished 04:30:51 PST) gave 56 corrections in 12 groups (its section 6; as data, `CHECK-DERIVE-RAINBOW-EDGE_work\corrections.json`). FIX-DERIVE-RAINBOW-EDGE applied all 56 in the checker's words on Sunday 6 December 2026, from 04:31 PST (by `date`), each with a note "*[FIX Cn: ...]*" at its place (for the release texts of section 9, in a list after each text), and made the amendments the fix brief asks for, each noted "*[FIX An: ...]*". The state before the fix is `DERIVE-RAINBOW-EDGE.md.before_fix` beside this file; the hand-back is `TR\reviews\FIX-DERIVE-RAINBOW-EDGE_HANDBACK.md`. Every statement made "with his premise" rests on Document 6's reading L11, the reading this derivation takes; his words (msg_631, msg_1121) do not carry it (section 6). Before the check the state was: UNCHECKED (no independent check yet; the next step is its check, template T2, with the list of section 13 attached). The derivation is done: Sunday 6 December 2026, from 03:32 PST (by `date`; the finishing time is in section 14). THEORY_COMMON read; GR_PROMPT.md read (the derivation uses A3.2, A3.3, the clock rate, the bridge and each observer's own surface). Template T1 of `TR\specs\THEORY_STEP_BRIEFS.md`, model `GR\specs\DERIVE-RALL_MESSAGE.md`. The scratch Lean compiles (exit 0; every statement on the three standard axioms only); the algebra script prints all True. Nothing published is changed; no `lake build`; no git command; no file of another agent touched. Files written: this one; `derive\scripts_rainbow\` (nine files); `LEAN\patterns_codex2\derive_rainbow_edge\` (the scratch Lean and its compile log).

---

## 0. The answer, in a few sentences

Every observer's own surface is one level of one function of place. Write Q = 2G·𝓜_inside/(C²R) for the surface of equal clock rate through a place (A's own length of the amount inside over the area radius). A place lies on or inside the own surface of an observer O exactly when O's clock rate in A's units, φ_O, is at most Q there. It lies on that surface exactly when φ_O = Q. So the surface depends on the frame only through φ_O. Along an outgoing quantum's path, take at each moment the frame it is with, an observer at its place, on a platform or in any motion below C (the continuously updated frame, a chain of 3.8). Then the whole question is the comparison of two functions along the path: Q at the quantum's place, and φ of the frame it is with.

- **Does it pass the own surface of each frame it is with?**
  - It is on that surface exactly where the two functions are equal.
  - On every path to infinite distance (Q → 0, f → 1), it ends outside the own surface of the frame it is with, along every chain whose energy factor relative to the platforms stays below a bound. Observers on platforms are one such chain.
  - So, if it was inside, it passes that surface at a finite value of the integral of f · dr.
  - In an arrangement every part of which is still, it also passes the own surface of every observer on a platform it was ever inside, each held fixed.
- **Does that surface recede?**
  - It recedes (the condition for the inside grows, for every amount and area radius) exactly where the clock rate of the frame it is with falls; in one arrangement the set of places inside never shrinks there, and grows strictly exactly where some place has Q between the two clock rates (K4). *[FIX A4, narrowed. Claimed: the set inside grows exactly where the clock rate falls. Stands: the condition grows exactly there, for every amount and radius; in one arrangement the set never shrinks there and grows strictly exactly where some place has Q in [φ′, φ). Why: K4 (`inside_sets_same_iff`); the check's V10, applied at al-7 by C24.]*
  - That is, exactly where I < 0 between successive frames, with I = W/C² − ln(γ′/γ) the integral of f · dr between them, the work that changes their motion included.
  - Along observers on platforms, on every stretch where the clock rate rises, it moves against the quantum. There it is met where 2ā·R/C² = 1.
- **The exact class of chains along which the quantum is never on the own surface of the frame it is with** is the chains with φ < Q at every moment (mathematics, G7); read with Document 6's L11 (the boundary is the frame's own surface; his words do not carry it), it is the exact class of "you never reach it"; "keeps moving" adds that φ keeps changing (G7's rainbow class: φ never rising, not constant, φ < Q throughout). *(Fix-A1 13)* *[FIX A33, narrowed. Claimed: the class φ < Q is the exact class of the whole sentence. Stands: it is the exact class of "you never reach it"; the whole sentence needs φ to keep changing too. Why: the check's V18 and C45, applied in 6.1 (ii).]*
  - Such chains exist, with a surface that only recedes, exactly on the stretches of path along which the amount inside and the clock rate stay above a positive number (G6 as widened by K1; wherever both are continuous and positive, in particular). *[FIX C14, narrowed and made exact. Claimed: such chains exist on every path along which a positive amount lies inside. Stands: they exist exactly where the amount inside and the clock rate stay above a positive number, with no continuity. Why: with a positive amount at every place but a greatest lower bound of zero on a stretch, no receding chain exists there (K1, `receding_chain_iff_lower_bound`, its first direction; k2 C4, 3000 paths with jumps of Q).]*
  - On a path to infinite distance, the energy factor of every such chain relative to the platforms tends to infinity. *[FIX C10, strengthened: `never_reached_limit` (b) gives Tendsto γ l atTop, not only no bound (the check's V7).]* Its limit is the motion of light, which no observer has.
- **With the premise his msg_631 names, read as Document 6's L11** (the boundary is read by a frame, and it is that frame's own surface: the reading this derivation takes, not his; his msg_1121 answers the escape sentence with "This is also wrong." and asks for the calculation, naming no surface; so every statement of this block that reads his words, or calls a surface a boundary, rests on the reading L11; the statements about own surfaces it uses, G2 (d), (e), K3 and I-6, are mathematics and hold without it), the mathematics gives: *(Fix-A1 12)* *[FIX A2: this line said the own surface is the escape clause "calculated with law (T), as his msg_1121 asks"; msg_1121 does not carry that reading (the check's V16, K-O1).]*
  - "During the journey, the causal boundard keep changing." holds exactly where I ≠ 0 between successive frames, as a condition for every amount inside and area radius, between frames compared at one moment or in an arrangement every part of which is still. In one arrangement it holds wherever one of the two surfaces has a place (K3). The surface then changes at once and wholly, with no place in common with the previous one. In an arrangement that changes in time the surface also moves with the arrangement (RE-P12). *[FIX C21, narrowed. Claimed: it holds exactly where I ≠ 0. Stands: so as a condition for every amount and radius; in one arrangement, wherever one of the two surfaces has a place; at one moment or in a still arrangement. Why: two own surfaces with no place are the same empty set whatever I is (K3, `own_surfaces_same_iff`; k2 C5: 9056 of 20000 draws); Document 10's title review made the same qualification (its SPEC, F.2 (ii)); in time, Q itself changes.]*
  - "you never reach it" holds exactly for the class above; the whole sentence "It keeps moving and you never reach it.", with "keeps moving" read as in the line before, along those of its chains whose clock rate keeps changing (6.1 (ii)). *[FIX A32: as C45 (the check's V18).]*
  - "an photon leaving will pass thru that location": at every place of A's own surface where the clock rate is above 0 and below 1, the quantum is strictly inside the own surface of every frame it can be with there (in the round class there is no such place: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3). So that place is no boundary of any frame it is with. *[FIX A3: the statement stands at every such place; its case has no member in the round class (Document 11's line on cs-1: 1 − f² = ∫u/r² dr ≥ u(R)/R = Q; k2 C6: 24000 places with N shells, none with f > 0 and Q ≥ 1), and NU-3 elsewhere; as C33.]*
- **Without that premise** (one boundary for every frame):
  - The frames' surfaces are one exactly where I = 0.
  - Elsewhere one surface for all at a finite value of the integral of f · dr is one frame's number laid over every place: general relativity's merge (Document 10, (M2)). The file names two other ways to one surface for all, neither at a finite value of the integral (a test by a limiting value, Z; a surface fixed by the arrangement alone), and none of the three moves with the frame (6.2). *[FIX A35, narrowed as C28. Claimed: elsewhere one surface for all is the merge. Stands: at a finite value of the integral it is, exactly; it is one alternative of three on file. Why: the check's V21 and K-O10.]* It keeps the amount in a frame's law only where that frame's clock rate is the one where the number was fixed.
  - The merged surface does not change with the frame; in an arrangement every part of which is still it does not change at all, and in one that changes in time it moves with the arrangement, the same for every frame. *[FIX C26, narrowed. Claimed: the merged surface does not change during the journey. Stands: it does not change with the frame; not at all only in a still arrangement. Why: the class includes arrangements that change in time, and there {Q(T, ·) = 1} moves with T (RE-P12; the check's V21).]*
  - Nothing at Z changes: Z is no frame's own surface (3.1 (iii)), and 3.9 (viii), (xii) to (xiv) stand as they are.

---

## 1. The author's words (HINT), quoted in full, and his setup

The three messages of the brief, each read whole in `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`. Each is a HINT: it says where to look. Each line below names the author and the date first, so that the session's lines he quoted stay inside the quotation as the archive has them.

- msg_629 (the first and fourth lines of the archive file are his quotations of the session's message; the lines after each are his answers): The author (25 November 2026), quoting the session's line "One thing I must not hide. The same derivation also gives the clock rate of a frame held at rest, and that rate goes to zero at that same radius, so a frame cannot be held there.", answered: "That's fine. There's a diference between 0 and a singularity." Then, quoting the session's line "Is the radius where the escape velocity is c the event horizon you mean, with the math continuous there?", answered: "Yeah, this is the radius of the causal boundary which is also the event horizon. However, an photon leaving will pass thru that location. The reason is one of our premises. During the journey, the causal boundard keep changing. It's like the end of a rainbow. It keeps moving and you never reach it."
- msg_631 (the archive's note: "his answer to my question A or B (A: the boundary is read by a frame, it is where that frame would need the speed of light to escape; B: a place that moves further out as the photon climbs)"): The author (25 November 2026), his whole message: "A. Also, this premise is a direct consequence of conservation laws. We've already proved this." *[FIX A5: marked as his whole message, as the archive gives it.]*
- msg_969 (the archive's note: on central result 1 of the draft v0.2, "The causal boundary can be crossed. The photon passes it, using energy gained on the journey out.", which he replaced): The author (1 December 2026): "The causal boundary is a function of a frame of reference. If a particle's frame of reference changes, so does the causal boundary."

**The question msg_631 answered, as the session's row gives it.** These are the session's words, not his (UNTRACED as physics). In `RULES\DECISIONS.md`, row RL-1438 (25 November), the question as asked: A, "the boundary is read by a frame: it is where that frame would need the speed of light to escape", followed by the session's cases: "that radius" for an observer on a platform (in the session's older word for it) and for one falling in, and "for the frame travelling out with the photon no place on its way"; or B, "a place that moves further out as the photon climbs; not in the formulas". The same row gives the session's reading that his reason for the passage is his premise of 19 November (msg_179, points 2 and 3). The session's cases were derived that day, by its own derivation. Their premises are listed in the row: F = 1 − L/r, and the conservation of an older quantity named H3. Both are older than the v0.6 axioms, so they are IMPORT and UNTRACED here (THEORY_COMMON 2, "Not sources"). Section 6.1 (iv) says what today's mathematics gives for them.

**Further words of his on file that bear on the same premise** (found by the searches of section 14; each a HINT, quoted exactly):
- msg_179: The author (19 November 2026): "2. The causal boundary is dependend of the frame of reference. 3. The frame of reference changes during motion. 4. When the frae of reference changes, it's possible that items will exist, or no longer exist in the frame of reference of the observer. This isn't because things passe thru the causal boundary of a frame of reference. It's because a particle moved, and now has a new frame of reference."
- msg_155: The author (18 November 2026): "But, the edge of the observable universe changes when the frame of reference changes. This is how things can enter or leave the observable universe."
- msg_623: The author (25 November 2026): "(b) as the observers move out, the event horizon will change. The event horizon will always be work interval needed (f dot dr). The event horizon is anything above a specific value which corresponse to an escape velocity of C. But, as the photon moves outward (or inward) the event horizon will change."
- msg_625: The author (25 November 2026), to the session's question whether a frame's boundary is the place where its own weighing puts the escape velocity at c: "yes (as long as this is what conservation laws and the math say)"
- msg_1121 (the archive's note: "The first line is his quotation, through the session's reply to msg_1117, of the published gravity paper's premise 8; the rest is his own."): The author (3 December 2026), quoting the line "A frame's event horizon is where that frame would need the speed of light to escape.", his whole message: "This is also wrong. We can't just say something like this. We need to actually calculate it with our conservation law based field equations. Here's what I think we should do.  Stop everything, and we'll see how far we got. Step #1: Prove that Einstein used the wrong conservation law. Did we do this?" It names no surface. *[FIX A5: quoted whole from both archives (the same file); before, only its first three sentences were quoted.]*
- msg_1119: The author (3 December 2026), to whether observers on platforms at different depths have different boundaries: "They do."
- msg_1162: The author (3 December 2026): "N=1 ONLY in the special case at infinity or where there is a path of f dot dr where the integral is zero"
- msg_1240: The author (3 December 2026): "There's a chance it's not defined at the casual boundary. That's fine. The definition of the causual boundary is where the math breaks down. So, this result is expected" (after the name of a Lean theorem, `registration_edge_of_every_observer`).
- msg_1243: The author (3 December 2026), to "Which surface is "where the math breaks down": "The causal boudary of the frame of reference we're doing the calculations in." The archive's note: "He did not write the words "yes" to the surface the session described".
- msg_1407: The author (5 December 2026), to (B) "the boundary comes out the same whichever route is taken ... set by the same condition in each observer's own units; not that every observer gets the same distance": "yes to both questions above".
- With them: where the frame's own one-number calculation (β) breaks down is its own surface in the round class with no amount outside (Document 11, T1.5, SPECIFIC); for an arbitrary distribution it is Document 10's O1. *[FIX C8: his later words (3 and 5 December) give his own definition of the causal boundary, and later words lead (THEORY_COMMON 5); they carry the reading L11 in the round class only. Each quoted exactly from the archive; msg_1240 and msg_1407 whole, msg_1243 its answer to the first of the session's two questions.]*

**His setup, in his words, before any calculation** (physics item 7: never changed):
- "an photon leaving": a quantum moving out.
- "During the journey": along its path.
- "the causal boundard keep changing": the boundary changes as it goes.
- "you never reach it": the quantum does not reach it.
- "The reason is one of our premises", named as "A": the boundary is read by a frame.
- "If a particle's frame of reference changes, so does the causal boundary."
- No observer moves with light (`moving_observer_reads` asks |u| < C), and the photon's own frame is a construct of paper 1, which is not used (SPEC, d2). So "the frame" of a quantum is read as the brief and the SPEC read it: at each moment, an observer at the quantum's place, the continuously updated frame (3.8; his words of 17 November: "But, it does happen based on the continously updated frame of reference from observer B.").
- Which observer his words name is not decided here: every chain of such observers is covered.

---

## 2. Notation, the class, and the sign

- f(T, x): the clock rate of the observer on the platform at x at the moment T, in A's units. A is the observer at infinite distance, where f → 1 (DEFINITION).
- **An observer at x** (a frame) is the observer on the platform there (γ = 1), or an observer moving at a speed below C relative to it, with energy factor γ ≥ 1. Its clock rate in A's units is φ_O = f(T, x)/γ, with 0 < φ_O ≤ f(T, x) where f(T, x) > 0. It reads every amount at rest with the platform at γ times the platform's reading. Both are from `moving_observer_reads` (`Proofs/General/Motion.lean`; special relativity at a place, IMPORT reduced, L2).
- **The amount O reads inside** the surface of equal clock rate through a place y is m_O = 𝓜_inside(T, y)/φ_O (A3.2, A3.3: DEFINITION). Its length is lengthOf(m_O) = 2G·m_O/C² (`lengthOf`, DEFINITION).
- **O's own surface** is the set of places y where R(T, y) = lengthOf(m_O); on or inside means R ≤ lengthOf(m_O) (`own_length_surface_of_every_observer`). For O in motion, the area radius of a surface most of which lies at other places is taken with no factor. That is P12 (UNTRACED; Document 10, 3.1 (iv), NU-4). Every statement below about an observer in motion carries P12, and the statements about observers on platforms do not.
- **A's ratio:** Q(T, y) = 2G·𝓜_inside(T, y)/(C²·R(T, y)), a name for a formula (DEFINITION). It is A's own length of the amount inside over the area radius. With law (T) on that surface, ā·R² = G·𝓜_inside/f, it is Q = (2ā·R/C²)·f.
- **The quantum's path:** places x(s) at moments T(s), for s in [a, b] or along any filter. Whether a ray joins given places is not on file (Document 6, 3.6 (a); NU-8). Every statement holds for every path given.
- **A chain** (the continuously updated frame): at each s, an observer O_s at x(s) with energy factor γ_s ≥ 1 relative to the platform there, and φ(s) = f(T(s), x(s))/γ_s. Every chain is covered, platforms (γ_s = 1) and every motion below C included.
- **Between two frames O at x and O′ at x′:** I(O, O′) = ln(φ_{O′}/φ_O). At one moment, or in an arrangement every part of which is still, I = W/C² − ln(γ′/γ). Here W is the integral of f · dr from x to x′, so f(x′) = f(x)·exp(W/C²) (`clock_eq_exp_neg_fdr_integral_path`, `length_between_observers`; the sign of `length_between_observers`). This is the I of `fixed_amount_conserved_iff_fdr_zero`.
- **The class:** an arbitrary distribution of energy (N bodies of arbitrary shape an instance), still or changing in time, with every statement made at each moment as the arrangement is then. It covers every observer, every chain, every path and every place where the quantities are defined. One time coordinate and three distance coordinates is the case the author allows. The Lean statements are about real numbers and real functions of the label s along the path, so they hold for every space of places. No statement fixes a number of bodies, a roundness or other chosen form of a body, a clock, a power or a region. Z is named by f = 0 only, and there is no difference between inside and outside L: L enters no hypothesis and no conclusion.

---

## 3. Premise table and law list

| Id | Premise | Label | Where from | What rests on it |
|---|---|---|---|---|
| RE-P1 | A3.2, A3.3: a reading belongs to its observer, converted by the clock rate; each observer's law holds the amount it reads, m = 𝓜/φ | DEFINITION | axioms page; GR_PROMPT section 4 | everything (each use is A3.2 or A3.3; A3.1 only for "the complete amount 𝓜 is one finite amount", RE-P10; A3.4 only for "at once", section 6) |
| RE-P2 | A's units (f → 1 at infinite distance); `lengthOf`; Q | DEFINITION | Document 6; `CausalBoundary.lean` | G1 to G7 |
| RE-P3 | Each observer's own surface; its equality case | DERIVED (PROVED: `own_length_surface_of_every_observer`, REV-10; `own_length_surface_equality`, REV-12) | Document 6, 3.6 (b); Document 10, 3.1 | G1, G2 (called; restated in the scratch Lean only as steps) |
| RE-P4 | φ = f/γ and m_O = γ·m_x for an observer in motion, and that no observer has the motion of light (\|u\| < C) | DERIVED on special relativity at a place (IMPORT reduced, L2) | `moving_observer_reads` | every statement about frames in motion; "no observer has the motion of light" in G5, G7 and al-7 *[FIX C9: the same premise carries \|u\| < C, used in G5, G7 and al-7 and not listed before.]* |
| RE-P5 | P12: an observer in motion takes the area radius of a surface with no factor | UNTRACED | Document 10, NU-4, O3 | every statement about frames in motion, and so G3's second case, G5 (a), G6, G7's never-reached class with frames in motion |
| RE-P6 | The clock rate from the integral of f · dr, at one moment | DERIVED (A3.1, A3.2) | `clockStep_from_conservation`, `clock_eq_exp_neg_fdr_integral_path` | the form I = W/C² − ln(γ′/γ) |
| RE-P7 | Law (T) on the surface of equal clock rate: ā·R² = G·𝓜_inside/f | DERIVED on H-P (HINT) and the observation at infinite distance (OBSERVED); L1, L5 | Document 6, 3.2 (iii) | only the forms with ā (2ā·R/C² = 1 for the platform chain; 2ā_O·R/C² = 1 on O's surface, read as the escape condition of O's own one-number account only with RE-P15) *[FIX C9: law (T) does not give the step to "the calculated form of the escape clause"; that step is RE-P15.]* |
| RE-P8 | The quantum's path, given; Q and φ continuous along it where a moment on the surface is asserted | HYPOTHESIS (mathematics of the given path and arrangement) | G4 | G4 (a), and G6 as first stated (K1 needs no continuity); without it, G4 (b) *[FIX A7: K1, `receding_chain_iff_lower_bound`.]* |
| RE-P9 | The continuously updated frame read as a chain of observers at the quantum's places | the SPEC's reading of a4 (3.8), with his HINT of 17 November; every chain covered, so no choice is made | `docs\gr-doc11-beyond\SPEC.md`, a4 | the setup of G3 to G7 |
| RE-P10 | Toward infinite distance: Q → 0 (the area radius has no bound while the amount inside stays bounded: A3.1's complete amount 𝓜 is one finite amount) and f → 1 | f → 1 DEFINITION (A's units); Q → 0 a HYPOTHESIS of the path (the area radius without bound along it, the amount inside bounded by A3.1 with no negative amount), as the Lean takes it | GR_PROMPT A3.1 | G5, and every "to infinite distance" *[FIX C9: the label was "DEFINITION (A's units) with A3.1"; Q → 0 is a hypothesis of the path.]* |
| RE-P11 | Document 6's reading L11 of his premise A (msg_1121 names no surface): the own surface read as the causal boundary of the frame; the reading this derivation takes, not his | HINT (msg_631, msg_625, msg_969, msg_623, msg_1119, msg_1240, msg_1243, msg_1407 (B); Document 11's L11) | section 1 | the WORD "boundary" in section 6.1, and every statement made "with his premise" (section 0's fourth block, 6.1, al-7, N12 to N14, section 14); every equation holds without it *[FIX C9: the first cell was "his premise A, calculated"; msg_1121 names no surface, and msg_1243's archive note says he did not say yes to the surface by name.]* |
| RE-P12 | The moment, and f at a moment set by the arrangement then | HINT hypothesis (Theorem T) and DERIVED on Theorem A's hypotheses (Corollary A3) | Document 5; Document 6, 3.6 (d) | the reading "at each moment" for an arrangement that changes in time; comparing φ at two moments through W needs one moment or a still arrangement |
| RE-P13 | HC, HV, special relativity past Z | HYPOTHESIS (none derived); IMPORT reduced (L2) | Document 11, 3.6 (ii), 3.9 | nothing here; cited only where section 7 says Z stays as it is |
| RE-P14 | Einstein's printed lines; one causal boundary for every observer | IMPORT, comparison side | Document 10, 3.3, E1 (the merge) and E2 (the reading of R = α); Document 11, E2 | section 8 only *[FIX C52: Document 10's merge is its E1; its E2 is the zero of the clock rate.]* |
| RE-P15 | 2ā_O·R/C² = 1 (equivalently 2G·m_O/(C²R) = 1) is where O would need C to escape | UNTRACED for an arbitrary distribution (O1); in the round class with no amount outside, Document 11's T1.5 (SPECIFIC) with P22 (UNTRACED) | Document 10, O1; Document 11, T1.5 | the reading of A's second clause as the own surface (section 6) and the al-7 sentence on it *[FIX C9: added; the table must carry every premise a result rests on (physics item 7).]* |

**The law list.**
- No law is added; none is offered.
- The laws met, each for review as Documents 6, 10 and 11 list them: L1 and L5 (law (T), on H-P, HINT); L2 (special relativity at a place, IMPORT, reduced); P12 (UNTRACED); L11 (the own surface read as the causal boundary: Document 6's reading, a HINT on his words, which this derivation takes; not his); RE-P15 (2ā_O·R/C² = 1 read as where O would need C to escape: UNTRACED for an arbitrary distribution). *[FIX C9: RE-P15 joins the law list.]*
- **Unreviewed laws and imports by result:**
  - G1, G2, G4, G5 (d) and G7's statements for observers on platforms: none beyond A3.2, A3.3 and the definitions. The form 2ā·R/C² = 1 uses L1.
  - Every statement about frames in motion: L2 and P12.
  - The word "boundary" in section 6.1, and every statement made "with his premise": L11 (Document 6's reading, which this derivation takes; his words do not carry it). The reading of A's second clause as the own surface: RE-P15. *[FIX C9 and A14: as the check's section 3, last line.]*
  - Section 7 cites L2 and HC, HV only to say that nothing at Z changes.

---

## 4. The general statements

Each statement is for the whole class of section 2. Each carrier is named. The scratch Lean is `LEAN\patterns_codex2\derive_rainbow_edge\RainbowEdge.lean` (sha256 e1ce946e13f3a54222739c3ae27c48e4d831b6ec0c76d7ca818e4e4c99efaf9f after the fix; before it 86dfe1bdcbbb06f82941eb4e181ff7a59834446b837dbf8eb4d51e0efee2a224, kept as `RainbowEdge.lean.before_fix`; compile logs beside it and in `scripts_rainbow\`, the fix's in `LEAN\patterns_codex2\fix_rainbow_edge\compile.log`); its headline is `own_surface_along_quantum_path`, conjuncts (T), (N), (I), (S), (P), (L), (E), (A).

**The check's statements cited below** (CHECK-DERIVE-RAINBOW-EDGE): K1 `receding_chain_iff_lower_bound`, K2 `never_on_iff_strictly_inside`, K2′ `never_on_ne_strictly_inside_without_continuity`, K3 `own_surfaces_same_iff`, K4 `inside_sets_same_iff`, in `LEAN\patterns_codex2\check_rainbow_edge\RainbowEdgeCheck.lean` (namespace `RainbowEdgeCheck`), carried word for word into the scratch Lean above (namespace `RainbowEdge`; K1 is its Step 5′ and conjunct (E) of the headline). k1, k2 and k3 are the check's scripts in `TR\docs\gr-doc11-beyond\reviews\CHECK-DERIVE-RAINBOW-EDGE_work\` (k1: ten checks, k2: eight, exact rationals; k3: the quotations and the [Z] block). *[FIX A8: the fix brief asks that the checker's Lean be carried in, cited by name and file.]*

### G1. Every observer's own surface is a threshold on its own clock rate

**Statement.** Take every moment T, every observer O with φ_O > 0, every place y with R(T, y) > 0, and every amount 𝓜_inside(T, y) (any real number).
- y lies on or inside O's own surface ⟺ φ_O ≤ Q(T, y).
- y lies on it ⟺ φ_O = Q(T, y).
- y lies strictly inside ⟺ φ_O < Q(T, y).
So O's own surface is the level set {Q = φ_O} of one function of place, the same function for every observer. Observers differ only in the level.

**Why.** lengthOf(𝓜_inside/φ_O) = Q·R/φ_O, an identity (script A1). So R ≤ lengthOf(𝓜_inside/φ_O) ⟺ φ_O ≤ Q, since R > 0 and φ_O > 0.

**Carriers.**
- This is conjunct (iii) of `own_length_surface_of_every_observer`, R ≤ Λ_P ⟺ ln f_P − ln f_x ≤ ln(Λ_x/R), with the clock rate of the place cancelled. Λ_x/R = Q/f_x, so the condition is ln f_P ≤ ln Q. Given there by substitution (gate G2).
- Its equality case is the first conjunct of `own_length_surface_equality`. The scratch Lean restates it as Step 1, conjunct (T).
- Labels: A3.2 and A3.3 (DEFINITION), `lengthOf` and Q (DEFINITION). Law (T) is not used. For O in motion, RE-P4 and RE-P5.

**Its forms.**
- At O's own place, with law (T) there: φ_O ≤ Q ⟺ 1/γ ≤ 2ā·R/C². For O on the platform, γ = 1 (`own_surface_at_own_place`; Document 10, 3.1 (iii), (iv); script A3, A3b).
- On O's own surface: 2G·m_O/(C²R) = 1, and with law (T) in O's own units, 2ā_O·R/C² = 1 (`own_length_surface_equality`). Read as the escape condition of O's own one-number account (RE-P15, UNTRACED in general), that is the form of the session's question of 25 November "where its own weighing puts the escape velocity at c", to which his answer was "yes (as long as this is what conservation laws and the math say)" (msg_625) (script A2). *[FIX C7: the quoted words are the session's question (msg_625's archive header; k3 Q2), not his.]*
- Read as a speed that reaches C, "would need the speed of light to escape" is a test by a limiting value. Every such test gives every observer the same set, Z, where the integral of f · dr has no bound (`what_an_observer_receives` (iii), (v); Document 10, 3.4). So that reading is read by no frame as its own (the speed with special relativity at a place, L2, IMPORT reduced). *[FIX C56: a conclusion of the "cannot" kind names its premises (physics item 7).]*

### G2. How the own surface changes when the frame changes

**Statement.** For every two frames with clock rates φ, φ′ > 0:
- (a) the frame of the lower clock rate holds on or inside its own surface every place the other holds (for every amount and radius);
- (b) the two conditions agree for every amount inside and every area radius ⟺ φ = φ′;
- (c) if φ′ < φ, then for every positive amount there is a surface inside the second frame's own surface and outside the first's: the set inside grows strictly;
- (d) where the amount inside is not zero, a place on both own surfaces needs φ = φ′. Otherwise the two surfaces have no place in common;
- (e) φ′ = φ·exp(I), with I = W/C² − ln(γ′/γ) at one moment. So the own surface is the same ⟺ I = 0. The set inside it grows (the surface recedes) ⟺ I < 0. It shrinks (the surface moves inward) ⟺ I > 0.

**Carriers.**
- (a) is conjunct (v) of `own_length_surface_of_every_observer`.
- (b) is `cond_platform_iff` and (M2), (M3) of `merge_of_own_surfaces` (`Merge.lean`).
- (d) is conjunct (iv).
- (e) is the algebra of `fixed_amount_conserved_iff_fdr_zero` with RE-P6 (script A4).
- Scratch Lean: Step 2, conjuncts (N), (S), (I).

**Read with msg_969.**
- The own surface is a function of the frame, through φ alone.
- It changes exactly when the change of frame has I ≠ 0, as a condition for every amount and area radius; in one arrangement, wherever one of the two surfaces has a place (K3), between frames compared at one moment or in an arrangement every part of which is still (RE-P12). *[FIX A9, narrowed as C21. Claimed: it changes exactly when I ≠ 0. Stands: as a condition for every amount and radius; in one arrangement, wherever one of the two surfaces has a place. Why: K3 (two own surfaces with no place are one and the same empty set whatever I is).]* When it changes, the old and the new surface have no place in common where the amount inside is not zero.
- The change is at once: at each moment each frame's surface is set by the arrangement and the frame then (A3.4; Document 6, 3.6 (d)).

### G3. At one moment: which frames at the quantum's place hold it inside their own surface

**Statement.** At (T, x), with f = f(T, x) > 0 and Q = Q(T, x):
- if Q ≥ f, every frame at x holds the quantum on or inside its own surface. It is on it only for the observer on the platform, and only when Q = f;
- if 0 < Q < f, exactly the frames with γ ≥ f/Q hold it on or inside (with P12); those slower do not;
- if Q ≤ 0, no frame holds it.

**Why.** G1 with φ = f/γ, γ ≥ 1.

**Read.** Whether the quantum is inside the boundary of "its" frame at a moment is a property of the place alone only for the observer on the platform there: 2ā·R/C² ≥ 1 by law (T), Document 10, 3.6 (iii). For every other frame it depends on the frame, through γ.

### G4. Along the path: the passage, and its two sources

**Statement.** Take every chain O_s along every path, and put D(s) = Q(T(s), x(s)) − φ(s). The quantum is on or inside the own surface of the frame it is with at s ⟺ D(s) ≥ 0.
- (a) If D(s₁) ≥ 0 > D(s₂), and Q along the path and φ are continuous on [s₁, s₂], then at some s* between them D(s*) = 0. At that moment the quantum is on the own surface of the frame it is with (scratch Lean Step 3, conjunct (P); `intermediate_value_Icc'`).
- (b) Without continuity, the status still changes at one moment, s* = sup{s ≤ s₂ : D(s) ≥ 0}, possibly by a jump, with no moment on the surface (mathematics). Continuity can fail in two ways:
  - Q along the path jumps where the surface of equal clock rate through the quantum's place splits or joins, at a saddle of f, which N bodies of arbitrary shape have.
  - φ jumps where the chain changes frame with a jump of γ.
- (c) Where the two are differentiable, d ln(Q/φ)/ds = d ln Q(T(s), x(s))/ds − dI/ds (script A7). The first term is the quantum's own motion across the surfaces of equal Q of that moment, with their change in time in an arrangement that changes. The second is the change of frame: the rate of the integral of f · dr between successive frames, the work of their motion included. Along a chain of observers on platforms in a still arrangement it is g(x′)/(C²f), the clock step.
  - A frame held fixed has only the first term.
  - A passage of the boundary of the frame it is with can come from either term.
  - Where it comes from the second alone, the quantum crosses no surface that stays fixed. The status changes because the frame changed.
  - His msg_179, point 4, is the hint that points here: "This isn't because things passe thru the causal boundary of a frame of reference. It's because a particle moved, and now has a new frame of reference." Whether this case is what his words mean is not read here. *[FIX A10: the line said "This is his msg_179, point 4, in the mathematics", which gives his words a meaning (the fix brief: give his words no new meaning); the mathematics of (c) is unchanged.]*
- (d) The passages are the sign changes of D. Nothing fixes their number.

### G5. Toward infinite distance

**Statement.** Along every path (or filter) with Q along it → 0 and f → 1 (RE-P10):
- (a) if the quantum stays strictly inside the own surface of the frame it is with, then φ → 0 and γ tends to infinity: the frames it is with approach the motion of light; *[FIX C11, strengthened: `never_reached_limit` (b), Tendsto γ l atTop; it said "has no bound".]*
- (b) if φ stays above a positive number (in particular if γ stays below a bound Γ), the quantum ends outside the own surface of the frame it is with. Observers on platforms are the case Γ = 1;
- (c) so, with G4 (a), along every chain of bounded energy factor that has the quantum inside at some moment, it passes the own surface of the frame it is with. It does so at a finite value of the integral of f · dr, with every reading finite and not zero, since f > 0 along its path (Document 10, 3.6 (ii), its still class);
- (d) for every frame held fixed whose clock rate stays above a positive number at the later moments, the quantum ends outside that frame's own surface. Every observer on a platform in a still arrangement is such a frame, since its φ is constant. So the quantum passes the own surface of every such frame it was ever inside.

**Carriers.** Scratch Lean Step 4, conjunct (L): the squeeze, the inverse to infinity, and the eventual bound.

### G6. The receding chain exists exactly where the amount inside and the clock rate stay above a positive number

**Statement.** Take every path along which f and Q at the quantum's place are continuous and positive. There is a chain whose φ never rises, with 0 < φ ≤ f and φ < Q at every moment.
- These are frames in motion below C, with γ = f/φ ≥ 1.
- Along them the quantum is strictly inside the own surface of the frame it is with at every moment.
- The set inside that surface only grows (G2 (a)).

**Construction.** φ(s) = inf over t ≤ s of min(f(t), k·Q(t)), for any k with 0 < k < 1. The Lean takes one such k, inside the proof only.

**Remark (mathematics; now in the Lean as K1's second part).** Multiplying that φ by any positive function that falls strictly and stays at most 1 keeps every property and makes φ fall strictly, so the surface recedes at every moment. The rainbow class of G7 is therefore not empty on any such path.

**Widened and made exact by the check (K1, carried in).** On every stretch [a, b] of path, with no continuity: a chain with φ never rising, 0 < φ ≤ f and φ < Q exists exactly when min(f, Q) has a positive lower bound there, and then a strictly falling one exists (`receding_chain_iff_lower_bound`, Step 5′ of the scratch Lean; conjunct (E) of card RE-1). The first direction: φ(b) is such a lower bound. So with a positive amount inside at every place but a greatest lower bound of zero on a stretch, no receding chain exists there. The statement above, with continuity and positivity, is its instance: a continuous positive function on [a, b] has a positive lower bound. *[FIX A11, narrowed and made exact. Claimed (the heading): the receding chain exists on every path with an amount inside. Stands: it exists exactly where the amount inside and the clock rate stay above a positive number, with no continuity, and then a strictly falling one exists. Why: K1, both directions (the check's V12; k2 C4: 3000 paths with jumps of Q, both chains found). The heading is changed with it.]*

**Carrier.** Scratch Lean Step 5 (with continuity), and Step 5′ (K1), conjunct (E) in K1's form. The script checks the construction on exact sequences, A8, not load bearing. With P12 for the frames in motion.

### G7. The exact classes, and the general counterexamples

From G1 to G6, for every arrangement, path and chain:
- **Recedes** from s to s′ (the set inside the surface of the frame it is with grows) ⟺ φ(s′) < φ(s) ⟺ I(O_s, O_s′) < 0. These are conditions for every amount and area radius; in one arrangement the set of places inside never shrinks where I < 0, and grows strictly exactly where some place has Q in [φ′, φ) (K4). *[FIX A12, narrowed as C24. Claimed: the set inside grows exactly where I < 0. Stands: the condition does; in one arrangement the set never shrinks there and grows strictly exactly where some place has Q between the two clock rates. Why: K4, `inside_sets_same_iff` (the check's V10).]*
  - **Stays** ⟺ I = 0.
  - **Moves inward**, against an outgoing quantum, ⟺ I > 0.
  - Along observers on platforms in a still arrangement: it recedes exactly on the stretches where the integral of f · dr along the path is negative (f falls), and moves against the quantum where it is positive (f rises).
- **Never reached** from s₀ on (given inside at s₀, with continuity) ⟺ φ(s) < Q at every s ≥ s₀. That is: on it at no moment ⟺ strictly inside at every moment (K2, `never_on_iff_strictly_inside`, both directions, with D = Q − φ continuous on the stretch and D ≥ 0 at its start). Without continuity the two differ (K2′, a member, not load bearing; G4 (b) carries the general statement), so φ < Q at every moment is the exact class of never on it and never past it. *[FIX A13: the check's V11, K2 and K2′, cited by name.]*
- **The rainbow class**, "keeps moving and never reached": φ never rises and is not constant, and φ < Q throughout.
  - It is not empty exactly on the stretches along which the amount inside and the clock rate stay above a positive number (G6; K1). *[FIX C15, narrowed and made exact. Claimed: not empty on any path with a positive amount inside. Stands: not empty exactly where the amount inside and the clock rate stay above a positive number. Why: K1, its first direction (as C14).]*
  - On a path to infinite distance γ tends to infinity along every chain in it (G5 (a)), and no chain of bounded energy factor is in it (G5 (b)). The converse does not hold: a chain whose energy factor tends to infinity can meet the surface (check k2, C2′). *[FIX C12, strengthened, both directions stated: `never_reached_limit` (b); k2 C2′.]*
- **Passes:** every chain of bounded energy factor, on every path from a place inside to infinite distance.
  - Along observers on platforms it passes where Q = f, that is, where 2ā·R/C² = 1 (law (T)).
  - Every frame held fixed with clock rate bounded below, likewise (G5 (d)).
- **General counterexamples.** Each holds for a whole class (every arrangement, N bodies of arbitrary shape included; no toy calculation is needed):
  - CE-1, "the surface of the frame it is with recedes as the quantum climbs": does not hold along observers on platforms on every stretch of a path where the integral of f · dr is positive.
  - CE-2, "the quantum never reaches it": does not hold along every chain of bounded energy factor, on every path from inside to infinite distance.
  - CE-3, "the quantum always reaches it": does not hold along every chain of G6, on every stretch along which the amount inside and the clock rate stay above a positive number (K1). *[FIX C16, narrowed and made exact, as C14 (K1).]*
  - CE-4, "it is passed once": the passages are the sign changes of D (G4 (d)).

---

## 5. The instances

Each instance is got by substitution into the general statement it names. None needs a proof of its own, and none is a worked example: no number, no chosen arrangement.

- **I-1, observers on platforms as the chain** (γ_s = 1, φ = f): instance of G1, G2 (e) with γ = 1, G4 and G5 (b) with Γ = 1.
  - Document 10, 3.6 (iii) is this instance: the surface "moves against the quantum" as it climbs, and is met "exactly where its path meets the set 2ā·R/C² = 1".
  - It needs neither L2 nor P12.
- **I-2, the members of one family in free motion** at the quantum's places, in an arrangement every part of which is still: e = γ·f the same along the family's free paths (bridge, part (iii)), so φ = f²/e.
  - On or inside ⟺ f²·R ≤ e·2G·𝓜_inside/C² (Document 10, 3.6 (iv); Document 11, 3.7 (ii)).
  - On a path to infinite distance, φ → 1/e > 0, so the quantum ends outside (G5 (b)).
  - Near Z, φ → 0, so it is inside wherever Q stays above a positive number.
  - Members at places of different clock rate are different frames (Document 11, al-12). With L2 and P12.
- **I-3, each observer on a platform held fixed** in a still arrangement: φ constant.
  - Instance of G4 with φ constant, and of G5 (d).
  - Document 10, 3.6 (ii) is this instance: "Nothing moves. ... the quantum passes them with every reading finite and not zero".
- **I-4, the receding chains of G6.** Document 10, 3.6 (v) says "For light the mathematics gives the limit"; that limit is the limit of this class as γ grows without bound. No member moves with light.
- **I-5, near Z.** Wherever Q stays above a positive number near Z, every frame near Z holds the quantum strictly inside its own surface, since φ ≤ f → 0 (G1).
  - At Z every observer's clock rate in A's units is f/γ = 0. The threshold of G1 is stated for φ > 0 only, so Z lies outside its class. Z is the own surface of no frame (3.1 (iii)).
  - In the round class with no amount outside, A's own surface is Z (Document 11, cs-1, SPECIFIC, flagged there). Read with that case, "that location" of his question is Z, and I-5 applies to it.
- **I-6, the place of A's own surface.**
  - A's own surface is {Q = 1}, with f_A = 1.
  - At every place of it where 0 < f < 1 (in the round class there is none: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3), every frame there has φ = f/γ ≤ f < 1, so the place lies strictly inside that frame's own surface, and the two own surfaces have no place in common. *[FIX C33: the statement is proved for every such place; on file there is no such place in the round class (Document 11's line on cs-1: 1 − f² = ∫u/r² ≥ u(R)/R; check k2 C6, 24000 places, none with f > 0 and Q ≥ 1), and NU-3 elsewhere. A result whose case has no member on file says so.]*
  - It is on the frame's own surface exactly when φ = 1, which is I(A, O) = 0.
  - Scratch Lean Step 6, conjunct (A); script A9, A9b.

---

## 6. With the premise msg_631 names, and without it

The hint loop is kept: nothing below is handed to him to confirm. It says what the mathematics gives in each case.

**The premise, in his words and as he named it.**
- He answered "A." to the session's option "the boundary is read by a frame: it is where that frame would need the speed of light to escape", and added: "Also, this premise is a direct consequence of conservation laws. We've already proved this."
- Its first clause, read by a frame, is what his msg_179 (points 2, 3), msg_623 (b) and msg_969 say in other words.
- Its second clause is the sentence his msg_1121 answers, in full: "This is also wrong. We can't just say something like this. We need to actually calculate it with our conservation law based field equations." *[FIX C2: the first sentence of his answer was left out where the derivation uses the message; his words are quoted whole where they carry a step (his whole message: section 1).]*
- Two calculations of the escape clause are on file, and they give two sets. (1) With every reading converted (the frame's account (α)): the escape speed is below C wherever the integral of f · dr is finite, and reaches C only where it has no bound, at Z, the same set for every frame (`what_an_observer_receives` (iii), (v); special relativity at a place, L2). (2) In the frame's own one-number account (β), the amount it reads laid over every place: escape at C where 2G·m_O/(C²R) = 1, that is 2ā_O·R/C² = 1 with law (T) in its units (`own_length_surface_equality`): its own surface. Taking 2ā_O·R/C² = 1 as the escape condition is RE-P15 (UNTRACED for an arbitrary distribution, Document 10's O1; in the round class with no amount outside, Document 11's T1.5, SPECIFIC, with P22). "Where its own weighing puts the escape velocity at c" is the session's question of 25 November; his answer to it was "yes (as long as this is what conservation laws and the math say)" (msg_625). *[FIX C3: the derivation called one of two calculations on file "the calculated reading"; both are calculations; the step from 2ā_O·R/C² = 1 to escape at C was unlabelled; the quoted phrase is the session's, not his (k3 Q2).]*
- So the premise is read here, with Document 6's reading L11 (HINT, on his msg_625, msg_1243 and msg_1407 (B)), as: **at each moment, the causal boundary of a quantum is read by the frame it is with, and it is that frame's own surface.** His msg_1121 names no surface: it answers the escape sentence with "This is also wrong." and asks for the calculation. Every statement of 6.1 made "with the premise" rests on this reading; G1 to G7 hold without it. *[FIX C1: msg_1121 does not carry the reading (the check's test 3, V16). The archive gives his whole message: it answers the sentence of A's second clause with "This is also wrong." and asks for a calculation; it names no surface and does not say that A stands. The result rests on the reading, and the derivation says so in so many words. L11 is the reading this derivation takes, not his.]*
- Calculation (1) gives Z for every frame alike (G1, last form): one set for every frame, which does not carry the first clause. Calculation (2) carries both clauses. Taking (2) is the reading L11, not a result of msg_1121: his words do not say which calculation they ask for. *[FIX C4: choosing the reading that keeps both clauses of his premise was choosing a reading for him (test 3).]*

**What is a consequence of the conservation laws, and what is not.**
- That each frame's surface is its own is a consequence: it is set by its clock rate alone, it lies at a finite value of the integral of f · dr, and it has no place in common with another frame's unless I = 0.
  - Carriers: A3.2 and A3.3, which are axiom A3, the conservation laws as this project states them, with law (T) for its forms.
  - PROVED: `own_length_surface_of_every_observer` (iv), (v), REV-10; `merge_of_own_surfaces` (M2), (M3), REV-14.
  - What he referred to on 25 November with "We've already proved this." is not read here: the Lean statements named above were proved on 3 December, after his message. *[FIX C5: the line gave his words a meaning they cannot have had on 25 November.]*
- Calling that surface the causal boundary is Document 6's reading (L11), a HINT on his words; he has not named the surface (msg_1243's archive note: he did not write "yes" to the surface described). It is a word, not a statement of mathematics, and no equation below depends on it. *[FIX C6: L11 is "Document 6's reading" on Document 11's page; the archive of msg_1243 says he did not say yes to the surface by name.]*

### 6.1 With the premise

Every statement of 6.1 that reads his words or the session's, or calls a surface a boundary, rests on the reading L11, Document 6's reading of his words, which this derivation takes; his words (msg_631, msg_1121) do not carry it (section 6, above). The statements of 6.1 about own surfaces, chains and energy factors (G2 (d), (e) with K3; G5 (a), (c); G6 with K1; G7; I-2, I-5, I-6; `fixed_amount_conserved_iff_fdr_zero`) are mathematics and hold without it, as G1 to G7 do. *(Fix-A1 14)* *[FIX A14: the fix brief: say so in so many words at every such place.]*

- **(i) "During the journey, the causal boundard keep changing."**
  - It changes exactly where I ≠ 0 between the successive frames the quantum is with (as a condition for every amount and area radius; in one arrangement, wherever one of the two surfaces has a place, K3), and then wholly: the new surface has no place in common with the old where the amount inside is not zero (G2 (d), (e)). The change is at once. In an arrangement that changes in time the surface also moves with the arrangement (RE-P12). *[FIX C22, narrowed as C21. Claimed: it changes exactly where I ≠ 0. Stands: as a condition for every amount and radius; in one arrangement, wherever one of the two surfaces has a place. Why: K3; k2 C5.]*
  - Along observers on platforms it changes on every stretch where the clock rate changes, which is every stretch where the clock step gives g·x′ ≠ 0.
  - It stays the same only along a chain with I = 0 throughout, φ constant. There one number for all of those frames is what the conservation laws allow, since their clock rates agree (`fixed_amount_conserved_iff_fdr_zero`; (M5) is its case with A's number, clock rate 1). *[FIX C23: (M5) is about A's fixed number; frames with a common clock rate other than 1 share the number 𝓜/φ by A3.3 and `fixed_amount_conserved_iff_fdr_zero`.]*
  - Read with L11, the causal boundary (the frame's own surface) changes with the frame exactly where the change of frame has I ≠ 0 (that the own surface changes exactly there is G2 with K3, mathematics, with no reading) (in one arrangement, wherever one of the two surfaces has a place, K3), and a change of frame with I = 0 leaves it as it is. Whether that is what his msg_969, "If a particle's frame of reference changes, so does the causal boundary", means by "changes" is not read here. *(Fix-A1 15)* *[FIX A15: the line said his msg_969 "holds in exactly this form ... with "changes" meaning I ≠ 0", which gives his word a meaning (the fix brief: give his words no new meaning); the mathematics is unchanged.]*
- **(ii) "It keeps moving and you never reach it."**
  - "you never reach it" holds exactly for the chains whose clock rate stays below Q at the quantum's place; the whole sentence, with "keeps moving" read as in (i), along those of them whose clock rate keeps changing (G7's rainbow class: never rising, not constant). *[FIX C45, narrowed. Claimed: the whole sentence holds exactly for the class φ < Q. Stands: "you never reach it" holds exactly there; "keeps moving" adds I ≠ 0. Why: the check's V18.]*
  - That class is not empty exactly on the stretches along which the amount inside and the clock rate stay above a positive number, with a surface that never moves inward, and recedes at every moment along a strictly falling member (G6; K1 proves both, with no continuity). *[FIX C17, narrowed and made exact, as C14; K1 also puts the remark in Lean.]*
  - On a path to infinite distance, its frames approach the motion of light: the energy factor tends to infinity (G5 (a), `never_reached_limit` (b)). The session's sub-clause "for the frame travelling out with the photon no place on its way" holds exactly along these chains, each frame below C at every moment; the motion of light is their limit, since no observer moves with light (6.1 (iv)). *[FIX A16: as C43 and C10; the line read the sub-clause "as the limit of a class", narrower than the class.]*
  - It does not hold along any chain of bounded energy factor, observers on platforms included. Along those, the quantum reaches the own surface of the frame it is with and passes it on every path from a place inside to infinite distance (G5 (c)).
  - Along observers on platforms that surface moves against the quantum where the clock rate rises, and is met where 2ā·R/C² = 1.
  - All statements about frames in motion carry P12 (UNTRACED). Without P12, only the chain of observers on platforms is stated, and along it the quantum reaches the surface.
- **(iii) "However, an photon leaving will pass thru that location. The reason is one of our premises."**
  - The session's message names his question's radius twice: "the radius where the escape velocity is c" (RL-1438: v² = 2GM/r, A's amount in A's law: A's own surface, Q = 1) and, in the line before, the radius where the clock rate of an observer on a platform "goes to zero at that same radius" (in the session's words; Z). In the round class with no amount outside they are one set (cs-1); otherwise two, and both are kept. *[FIX C35: choosing one of the two descriptions the archive carries gave the session's question a meaning; the published al-7 used the other one.]*
  - At every place of it where 0 < f < 1 (in the round class there is none: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3), the quantum is strictly inside the own surface of every frame it can be with there (I-6). *[FIX C34: as C33; at f = 0 there is no frame.]* So that place is not the boundary of any frame it is with, and passing it is not passing a boundary of the quantum's frame.
  - The two coincide exactly for a frame with I(A, O) = 0. At any place where f < 1 no frame has I(A, O) = 0, since φ ≤ f < 1. That is his msg_1162 in this setting: the frames' value is A's only at infinity or where the integral of f · dr is zero.
  - Where A's own surface is Z (round class, no amount outside, cs-1), no frame there has a positive clock rate, and near Z the quantum is deep inside the own surface of every frame it is with (I-5).
  - Whether the quantum passes Z outward is not decided by the premise. It is 3.9 (xii) to (xiv), unchanged (section 7).
  - So, with no reading: at every place of that radius with 0 < f < 1 (none in the round class) the own surface of the frame the photon is with lies elsewhere, and near Z every frame holds the photon strictly inside its own surface (I-5); with the premise read as L11, none of those places is a causal boundary of the photon's frame. Whether this is the reason his words name is not read here. *(Fix-A1 19)* *[FIX C36: "in this exact form" gave his sentence a meaning; and its case has no member on file in the round class.]*
- **(iv) The session's sub-clauses of 25 November** (not his words; their premises F = 1 − L/r and H3 are IMPORT and UNTRACED).
  - The session's case for an observer on a platform and for one falling in ("that radius" for both): today's mathematics puts the own surface of each observer on a platform at {Q = f_P}, which is A's radius only for f_P = 1. Each member of a family falling in has its own surface, the set {Q = f(x)²/e}, with f(x) the clock rate at its place x (I-2). *[FIX C44: the own surface is a level set over every place, not a place.]* This is Document 10's 3.1 and its U1.
  - "for the frame travelling out with the photon no place on its way": an observer moving out slower than light, on a free path from a place inside its own surface to infinite distance, meets its own surface on its way, where f²R = e·2G·𝓜_inside/C² (I-2; G4 with G5 (b)). "No place on its way" holds exactly along the never-reached chains of G7, each frame below C at every moment, whose energy factor tends to infinity toward infinite distance (the motion of light is their limit); for one observer in free motion it does not hold (I-2). *[FIX C43, strengthened: 6.1 (ii) reads the sub-clause as the class; this line had narrowed it to the limit (the check's V20, K-O12).]*
  - Neither sub-clause is in his words, but his "A." answered the option as asked, sub-clauses included (RL-1438). The first sub-clause's difference from today's mathematics is no alarm because his later words say what the mathematics gives: msg_1119 ("They do.", to observers on platforms at different depths having different boundaries) and msg_1120 ("This is wrong. It also includes frames at rest."). The second holds exactly along the never-reached class (each frame below C at every moment), not only in its limit. They are listed so that no later agent takes them as his. *[FIX C42: his "A." was an answer to the option text that held the sub-clauses; the reason for no alarm is his later words, which the derivation has on file.]*

### 6.2 Without the premise (one boundary for every frame)

- **One surface for every frame** the quantum is with, for every amount and radius, holds exactly when φ is the same for all of them, that is, I = 0 between every two ((M2), (M3), (M6) of Document 10; G2 (b)).
- **Otherwise one surface for all at a finite value of the integral of f · dr is the merge** (Document 10, 3.2): one frame's number laid over every place (α_i/β_i the same for every frame; with A's number, α_i = β_i). The file names two other ways to one surface for all, neither a condition at a finite value of the integral: a test by a limiting value (Z; Document 11, E2, item 4) and a surface fixed by the arrangement alone (`what_an_observer_receives`, its docstring). None of the three moves with the frame. Without the reading L11 but with the frame dependence kept, the file holds surfaces that move with the frame and are not the own surface: the registration edge (conjunct (E₀); never called a causal boundary, Document 10's U8) and, for an arbitrary distribution, where the frame's (β) stops (O1). *[FIX C28, narrowed. Claimed: otherwise one surface for all is the merge. Stands: one surface for all at a finite value of the integral is the merge, exactly, with (M2)'s common ratio; it is one alternative of three on file. Why: the check's test 4 and V21; Document 11, E2, item 4; `what_an_observer_receives`.]* With the conservation laws' factors that keeps the amount in a frame's law only where that frame's clock rate is the one where the number was fixed ((M5); `conservedOn_fixed_iff`, `fixed_amount_conserved_iff_fdr_zero`).
- **Its forms, each with what the mathematics gives about the quantum:**
  - **A's number.** A's own surface, {Q = 1}, for every frame. It does not change with the frame (in a still arrangement, not at all; in one that changes in time, with the arrangement, the same for every frame). A quantum on a path from Q ≥ 1 to infinite distance passes it wherever it lies at places with f > 0 (in the round class it has no such place: it is Z, or lies past Z, cs-1; for an arbitrary distribution, NU-3), with every reading finite (Document 10, 3.6 (ii)). *[FIX C27, narrowed as C26. Claimed: it does not change during the journey. Stands: not with the frame; not at all only in a still arrangement. Why: in time {Q(T, ·) = 1} moves with T. FIX A17: the round-class line, as C33.]* Neither "keeps changing" nor "never reach it" holds for it.
  - **The zero kind, Z.** The same set for every observer (conjunct (Z) of `registration_edge_of_every_observer`), where the integral of f · dr has no bound. Never a causal boundary on the page (3.1 (iii)). Its passage is section 7, unchanged.
  - **Option B**, "a place that moves further out as the photon climbs", not read by a frame. No surface on file at a finite value of the integral of f · dr is the same for every frame and moves with the frame: *[FIX C29, narrowed as C26: a surface the same for every frame can move with the arrangement in time.]*
    - the own surfaces move only with the frame (G2);
    - the registration edge moves with the frame too (conjunct (E₀));
    - Z does not move where the zero does not move;
    - a zero of the share that moves (3.9 (xiv)) is not shown to be any observer's causal boundary (NU-15).
- So "keeps changing", read as a change with the frame, holds with his premise read as L11, wherever I ≠ 0 (in one arrangement, wherever one of the two surfaces has a place, K3), and for none of these surfaces without it; the registration edge also moves with the frame and is never called a causal boundary (Document 10's U8). *[FIX A18, narrowed as C31 and C21. Claimed: "keeps changing" holds with his premise wherever I ≠ 0, and for none of these surfaces without it. Stands: read as a change with the frame, with the reading L11, wherever one of the two surfaces has a place. Why: K3; in time a surface the same for every frame moves with the arrangement (RE-P12).]*

---

## 7. Z, and the registration edge: kept apart, and unchanged

- **Z is not the own surface of any frame** (3.1 (iii)).
  - Z is where f → 0: one set for every observer on a platform, where the integral of f · dr has no bound.
  - Each frame's own surface is {Q = φ_O} with φ_O > 0, at a finite value.
  - What 3.9 (viii), (xii) to (xiv) carry at Z stays as it is, word for word in the al-7 text of section 9. That covers the direction of the family at a zero that does not move, the outward passage with the family moving outward, and the moving zero not shown to be a causal boundary.
  - Nothing in sections 4 to 6 uses HC, HV or anything past Z.
- **The two surfaces.**
  - Each observer's own surface is the surface of this derivation. In the round class with no amount outside it, it is also where the clock rate of that observer's own one-number calculation (β) is zero (Document 11, 3.1 (v), SPECIFIC). For an arbitrary distribution, where (β) stops is Document 10's O1.
  - The registration edge is the second surface. It lies deeper than its observer and a fixed integral of f · dr behind the quantum, and it is never met (Document 10, 3.6 (iii); conjunct (own)).
  - No result here is carried to the registration edge, and none of the edge's results is carried here. The join of the two is Document 10's O2.

---

## 8. Item 8 of the physics instructions: the premise of general relativity this touches, where it stops holding, and what decides

**The premise, stated as general relativity's** (IMPORT, comparison side; Document 10, E1 (the merge) and 3.2): *[FIX C52: this line cited Document 10's E2; its merge is E1.]*
- One fixed causal boundary for every observer, built by carrying one observer's number to everyone.
- In this mathematics it is exactly α_i = β_i for every observer (M2). With A's number (α_i = β_i = 1: the one fixed number Einstein writes "für eine erste Näherung", (7a) of 18 November 1915 with (68a), (69), (70a) of 1916), every observer gets the surface R = 2G·𝓜_inside/C², that is {Q = 1}, the same for every frame: in an arrangement every part of which is still it is the same at every moment of the journey, and in one that changes in time it moves with the arrangement. *[FIX A19, narrowed as C26. Claimed: the same at every moment of the journey. Stands: the same for every frame; the same at every moment in a still arrangement. Why: in time {Q(T, ·) = 1} moves with T.]*
- Its second printed form is the reading of the surface where 1 − α/R is zero as every observer's boundary. No printed line of the exhibits states it; it is named in words, as Document 10 names it.

**The bridge: where it holds exactly.**
- The surface read by the frame the quantum is with is the merged one exactly when φ_O = 1, that is, I(A, O) = 0.
- Two frames read one surface exactly when I between them is zero (G2 (b), (e)).
- There general relativity's one boundary is the frame's own. That is the first of the two circumstances in which Einstein's definition of conservation holds (Document 3).

**Where it stops holding, by this mathematics:**
- (1) At every place where f < 1, no frame of any motion below C has φ = 1 (φ = f/γ ≤ f; scratch Lean (A)). So the merged surface and the surface read by the frame the quantum is with have no place in common where the amount inside is not zero. The merged surface is read by none of the frames the quantum can be with there.
- (2) During the journey the merged surface does not change with the frame (in a still arrangement, not at all), while the surface read by the frame it is with changes at once wherever I ≠ 0 between successive frames (G2). On an outgoing path along observers on platforms that is every stretch where the clock rate changes. In one arrangement, the surface read by the frame changes wherever one of the two surfaces has a place (K3). *[FIX C30, narrowed as C26. Claimed: the merged surface does not change during the journey. Stands: not with the frame; not at all in a still arrangement. Why: in time {Q(T, ·) = 1} moves with T. FIX A20: K3, as C21.]*
- (3) The merged surface rests on one fixed number in each frame's law. Wherever I(A, O) ≠ 0 the conservation laws (A3.3) exclude that number in O's law ((M5); `conservedOn_fixed_iff`). The burden is on the premise.

**Agreement, not a departure.**
- The readings along the path are agreement wherever general relativity's own solution gives the same readings (comparison side): the share of the quantum's energy at each observer, the passage of the own surface of each observer on a platform at places where f > 0 with every reading finite, and the holding acceleration and area radius each observer on a platform reads.
- None of them is the departure. The departure is the step that names one surface for every observer (M2). Agreement is no result, and no straw figure is set up.

**What observation decides.**
- Between one surface for every observer and each frame's own: none is on file, and none is named. No observation of what an observer receives separates the two (`gr-doc10-causal-boundary` SPEC, physics item 8, point 6 (c); Document 10, 3.5 (iii)).
- What would have to be computed is a quantity of the frame's own calculation that has no value on its own surface. In the round class that is the share of (β) (Document 11, T1.5, SPECIFIC). For an arbitrary distribution it is Document 10's O1 (its a1).
- For the one fixed number on which the merge with A's number rests (form (b)): the holding acceleration and the area radius on platforms at places of different clock rate. Law (T) gives ā·R² = G·𝓜_inside/f, the one fixed number ā·R² = G·𝓜_inside (the same SPEC, point 6 (a)). That tests Einstein's (7a) number, not his solution (14), whose observers on platforms hold 𝓜/f. Since SERIES-ALIGN-14 (C14-1, 03:49 PST), that SPEC's 6 (a) carries the decision on file: form (b) held together with the clock step and the free paths is excluded by Mercury's orbit and the Cassini light time (Document 12, 3.5 (v) with (iv′); G12.1 to G12.3, REV-16), with every condition of its carrier (the round still setting, P21, SPECIFIC and flagged; the rulers' class; Mercury and Cassini a worked example with the author for his yes). It does not decide which surface is an observer's causal boundary (6 (c)), nor form (b) without the clock step and the free paths: the direct test above is not made. *[FIX C51, strengthened: "None is made" was narrower than the file (physics item 9); the decision of form (b) with the clock step and the free paths is on file (`TR\reviews\SERIES-ALIGN-14.md`, C14-1, its sections 9 and 3: the rulers of 3.5 (iv′) with R-b's class of slopes, R-a, the source's other rows kept, the instance's four NUMERICAL hypotheses certified outside Lean).]*
- Every change named here is at once (A3.4).

---

## 9. The text for 7.4, al-7, in a form the next release can carry (nothing published changes now)

The item as it would stand. Its sentences at Z are the published sentences, word for word, between the markers [Z] and [/Z]. Two lead-ins change, each listed after the text.

> **Never reaching it, and a photon leaving through that place.** Premises: A3.2, A3.3 (DEFINITION); law (T) (H-P HINT, OBSERVED at infinite distance; L1, L5) for the forms of the own surface with the holding acceleration; for an observer in motion, special relativity at a place (IMPORT, reduced, L2) and the area radius taken with no factor (P12, UNTRACED); for 3.6 (ii), HC and HV (HYPOTHESIS, none derived). The author (25 November 2026), answering the question "Is the radius where the escape velocity is c the event horizon you mean, with the math continuous there?", asked after the session's line that the clock rate of an observer on a platform goes to zero at that same radius: "Yeah, this is the radius of the causal boundary which is also the event horizon. However, an photon leaving will pass thru that location. The reason is one of our premises. During the journey, the causal boundard keep changing. It's like the end of a rainbow. It keeps moving and you never reach it." Asked the same evening whether the boundary is read by a frame, where that frame would need the speed of light to escape, or is a place that moves further out as the photon climbs: The author (25 November 2026): "A. Also, this premise is a direct consequence of conservation laws. We've already proved this." The author (1 December 2026): "The causal boundary is a function of a frame of reference. If a particle's frame of reference changes, so does the causal boundary." And, on the sentence that a frame's boundary is where it would need the speed of light to escape: The author (3 December 2026): "This is also wrong. We can't just say something like this. We need to actually calculate it with our conservation law based field equations." Calculated in the frame's own one-number account, the place where it would need C to escape is its own surface (3.1 (iv)), on which its own law, written with the amount it reads, gives 2G·m/(C²R) = 1 (that reading of the escape is UNTRACED for an arbitrary distribution; in the round class, T1.5); calculated with every reading converted, as a speed that reaches C, the same words give every observer the same set, Z, which no frame reads as its own (3.1 (iii)). Read with Document 6's reading L11 (HINT), the premise he named takes the causal boundary of a quantum, at each moment, as the own surface of the frame it is with; his words of 3 December ask for the calculation and name no surface, and every sentence below that begins "with his premise" rests on this reading. That each frame's surface is its own, set by its clock rate alone and with no place in common with another's unless the integral of f · dr between them, the work that changes their motion included, is zero (for an observer in motion with P12), follows from A3.2, A3.3 and the definition of the length (law (T) only for the forms with the holding acceleration) ( `own_length_surface_of_every_observer`, `merge_of_own_surfaces` ); reading that surface as the causal boundary is Document 6's reading (L11), a HINT on his words.
>
> Along a quantum's path, the frame it is with at each moment being an observer at its place, on a platform or in any motion below C (a chain of 3.8), with no reading of any surface as a boundary: the quantum is on or inside that frame's own surface exactly when the frame's clock rate in A's units, φ = f/γ, is at most Q = 2G·𝓜_inside/(C²R) at the quantum's place, and on it exactly when the two are equal; the surface depends on the frame through φ alone ( `own_surface_along_quantum_path`, Lean proof to come). With his premise read as Document 6's L11 (the reading this derivation takes; his words do not carry it), that surface is the quantum's causal boundary at each moment. "During the journey, the causal boundard keep changing.": with his premise (L11) it changes at once wherever the integral of f · dr between successive frames, the work of their motion included, is not zero (in an arrangement every part of which is still, and wherever the surface has a place), and then wholly, with no place in common with the surface before; along observers on platforms that is every stretch on which the clock rate changes; the condition for the inside grows exactly where the frame's clock rate falls, and the set of places inside never shrinks there. "It keeps moving and you never reach it.": with his premise (L11), "you never reach it" holds exactly along the chains whose clock rate stays below Q at the quantum's place, and the whole sentence along those of them whose clock rate keeps changing. With no reading, such chains exist, with a surface that only recedes, exactly on the stretches of the path along which the amount inside and the clock rate stay above a positive number; on a path to infinite distance their energy factor relative to the platforms tends to infinity, and their limit is the motion of light, which no observer has (special relativity at a place, L2). Along every chain whose energy factor stays below a bound, observers on platforms included, the quantum ends outside the own surface of the frame it is with, and, if it was inside, passes it at a finite value of the integral of f · dr with every reading finite; along observers on platforms that surface moves against the quantum where the clock rate rises and is met where 2ā·R/C² = 1 (Document 10, 3.6 (iii)). "However, an photon leaving will pass thru that location. The reason is one of our premises.": his question's radius, where the escape velocity read with A's amount in A's law is C, is A's own surface, Q = 1, and the radius where the clock rate of an observer on a platform reaches zero is Z, one set in the round class with no amount outside (cs-1); at every place of A's own surface with 0 < f < 1 (in the round class there is none: there Q ≤ 1 − f², so A's own surface is Z where no amount lies outside it and lies past Z otherwise, cs-1; for an arbitrary distribution, NU-3) the quantum is strictly inside the own surface of every frame it can be with there, since φ ≤ f < 1, so that place is the boundary of no frame the quantum is with, and passing it is not passing a boundary of the quantum's frame; the two are one only for a frame whose integral of f · dr from A, the work of its motion included, is zero. Where A's own surface is Z (round class, no amount outside it, cs-1 ), no frame there has a clock rate above zero, Z is no frame's own surface ( 3.1 (iii) ), and near Z the quantum lies deep inside the own surface of every frame it is with. Without his premise, one surface for every frame: the frames' surfaces are one exactly where the integral of f · dr between them is zero; elsewhere one surface for all is one frame's number laid over every place, the step of E2, which keeps the amount in each frame's law only where the clock rates agree; with A's number it is A's own surface for every frame, it does not change with the frame (in a still arrangement, not at all), and a quantum on a path to infinite distance passes it wherever it lies at places with f > 0 (in the round class it has no such place: it is Z, or lies past Z, cs-1; for an arbitrary distribution, NU-3); with the zero kind it is Z. No surface on file at a finite value of the integral of f · dr is the same for every frame and moves with the frame: "keeps changing", read as a change with the frame, holds with his premise (L11), and for none of these surfaces without it; the edge of what an observer registers also moves with the frame and is never called a causal boundary. His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii)). Of the surfaces the mathematics gives, only the edge of what an observer registers is never reached by that observer, in any motion below C (3.7 (iii)); the own surface of 3.6 (b) can be reached, by an observer carried on platforms inward and by a body in free motion (3.7 (v)); and Z is passed inward in C's account (3.3 (iii), on HC and HP).
>
> At Z, as before. [Z] That a photon leaving passes Z outward reads against 3.6 (ii) with the family moving inward past Z: on HC, HV and special relativity at a place, nothing sent from past Z reaches Z, whatever acts on it; without HC nothing past Z is said. The reversed continuation, the family moving outward past Z, meets the same law with the same rulers and source and gives A the same values at every place; along it every path past Z moves toward Z, and nothing passes Z inward, B included (3.6 (ii); 3.9 (viii)). So, on these premises, where B passes Z inward nothing from past Z reaches Z, and where a path from past Z moves toward Z nothing has passed inward: the reversal does not give both in one continuation (at a regular zero that does not move, a path crosses only in the direction of the family's motion there: 3.9 (xiii)). Round five computes the passage, sentence by sentence of his, on these premises, listed first: HC; R_V = 0 on Z; HV's direction at the place where the path meets Z; HP and the speed bound past Z; the own time read as the interval of the family's description (special relativity at a place, IMPORT, L2); a description that does not depend on T where that is stated; and, for a zero that moves, the moving grid and the law on each moment with no equation joining the moments (each UNTRACED past Z). "However, an photon leaving will pass thru that location.": with the family moving outward at Z, in the radial reading the light path moving outward relative to the family passes Z at a finite value of the family's time with own duration zero, and so does every radial path whose speed is positive through Z, the family's member included; in every number of distance coordinates the family's member passes every zero that does not move where the family moves outward (3.9 (xii)). With the family moving inward at the place where the path would meet a zero that does not move, no path with the speed bound reaches that place from past Z (3.9 (xiii)): there his sentence does not hold, on premises none of which is derived, so it decides nothing against his words. In the member with a moving zero of 3.9 (xiv) (one construction), the light path moving outward relative to the family passes from F < 0 to F > 0 at the event, while the family there moves inward. So "will pass" holds with the outward direction at a zero that does not move, or with a moving zero, and not with the inward direction at a zero that does not move; no reading of the platforms' rulers, clock rates or source fixes which, since they are the same for both directions. At Z, the premise on which the passage of Z turns is the family's direction at the place where the path meets a zero that does not move, or the zero's motion relative to the path; which of A3.1 to A3.4, or of the three objects, fixes that direction or that motion is not computed. At Z, the law on each moment admits a zero of the share that moves, and one that does not, for one and the same history of the source, and the zero moves even when the source does not change; that this zero is any observer's causal boundary is not derived, and neither is what moves it ( NU-15 ). "It keeps moving and you never reach it.": in the member with a moving zero, the zero reaches the family's member, not the member the zero, and the light path, once past it, does not reach it again near that event (shown near the event only) ; in Worked Example II's continuation reversed, the light path moving inward relative to the family, and a path whose clock runs throughout, approach Z only as the family's time has no bound, at a finite own time: in that continuation's labels they never reach it (3.9 (xii)) . What A registers after a passage outward is not computed ( NU-15 ). Which way the family moves past Z is fixed by the direction of its motion on the side of the platforms, not by the rulers, clock rates or source there. The reading against his sentence rests on HC (UNTRACED past Z), HV (HYPOTHESIS) and special relativity at a place (IMPORT, L2), and decides nothing against his words. The burden is on HC and on HV's direction ( E3 ). His other sentence of that day, on a zero and a singularity, is derived (3.2 (v)). [/Z]

**Fix notes on the al-7 text above** (FIX-DERIVE-RAINBOW-EDGE; not part of the release text; the [Z] block is unchanged, word for word):
- *[FIX C48 (first paragraph, the calculated clause): two calculations of the escape clause are on file; the own-surface one is the frame's own one-number account, and reading it as the escape is UNTRACED for an arbitrary distribution (RE-P15); as C3.]*
- *[FIX C47 (first paragraph, the premise): "So the premise he named is ..." was a reading, now said to be Document 6's L11; his words of 3 December name no surface; conjuncts (iii) to (vi) need no law (T); as C1, C3, C6.]*
- *[FIX C50, second part (first paragraph, the question he answered): both descriptions of his question's radius that the archive carries are kept; the published al-7 used the other one.]*
- *[FIX A21 (second paragraph): "with his premise" is followed at each place by the reading it rests on, L11; the fix brief: say so in so many words at every such place.]*
- *[FIX C24, narrowed. Claimed: it changes wherever the integral between successive frames is not zero, and the set inside grows exactly where the clock rate falls. Stands: so in a still arrangement and wherever the surface has a place; the condition for the inside grows there, and the set of places never shrinks there. Why: K3 and K4; in time Q itself changes (RE-P12).]*
- *[FIX C46, narrowed: "you never reach it" holds exactly along φ < Q; "keeps moving" adds that the clock rate keeps changing (as C45).]*
- *[FIX C18, narrowed and made exact. Claimed: such chains exist on every path along which a positive amount lies inside. Stands: exactly where the amount inside and the clock rate stay above a positive number. Why: K1 (as C14).]*
- *[FIX C13, strengthened: the energy factor tends to infinity (`never_reached_limit` (b)); the last clause rests on L2.]*
- *[FIX C37: both descriptions of his question's radius; the case "0 < f < 1" has no member in the round class (cs-1; k2 C6), and NU-3 elsewhere; as C33 and C35.]*
- *[FIX C31, narrowed. Claimed: A's own surface "does not change during the journey", and no surface the same for every frame "keeps moving". Stands: it does not change with the frame (not at all in a still arrangement); none moves with the frame; the registration edge also moves with the frame and is never called a causal boundary. Why: in time {Q(T, ·) = 1} moves with T; C26, C28. With A21's L11 and the round-class line of A17.]*
- *[FIX C49, second part (the end of the second paragraph): the published sentences "His later words (3 December 2026) put the causal boundary ..." and "Of the surfaces the mathematics gives, only the edge ..." are kept, with "by that observer" added: they are about an observer's own motion and stand; G7 is about a quantum and a chain.]*
- *(Fix-A1 16: second paragraph, first sentence; the reading L11 now stands on the sentence that reads the own surface as the causal boundary, not on G1 and G3.)*
- *(Fix-A1 17: second paragraph, the sentence on "It keeps moving and you never reach it."; the reading ends at its clause; K1's chains and G5 (a)'s energy factor hold with no reading.)*

**Changes against the published al-7, each listed** (old, new, why):
- 1. **Old:** "Premises: Document 6, 3.6 (b), (c), (d), (I4); for 3.6 (ii), HC and HV (HYPOTHESIS, none derived) and special relativity at a place (L2)."
  - **New:** the premises line above.
  - **Why:** the new statements use A3.2, A3.3, law (T), L2 and P12. HC and HV are still named for 3.6 (ii). Nothing is dropped.
- 2. **Old:** "The author (25 November 2026), on the radius where the clock rate of an observer on a platform reaches zero, Z on this page (the question he was answering):".
  - **New:** "answering the question" followed by the session's question of that day, quoted word for word as in section 1 (msg_629).
  - **Why:** the archive gives that question as the one he answered; the session's line before it put the same radius where the clock rate goes to zero. Today the question's words name A's own surface (escape read with A's amount in A's law) and the line before it names Z: one set in the round class with no amount outside (cs-1), A's own surface past Z otherwise. **New, corrected:** answering the question "Is the radius where the escape velocity is c the event horizon you mean, with the math continuous there?", asked after the session's line that the clock rate of an observer on a platform goes to zero at that same radius. *[FIX C50: keep both descriptions the archive carries (C35); applied in the al-7 text above too.]*
- 3. **Added:** msg_631, msg_969 and msg_1121, quoted, and the premise msg_631 names, read with Document 6's reading L11 (a4; SPEC T.2.4 and N8); his words do not carry the reading. Also the paragraph "With his premise ... without it". *[FIX A22: the line said "the premise they name, calculated"; that is the reading L11.]*
- 4. **Old:** "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii)). Of the surfaces the mathematics gives, only the edge of what an observer registers is never reached, in any motion below C (3.7 (iii));".
  - **New:** "His later words (3 December 2026) put the causal boundary at a finite value of the integral of f · dr, where Z is not (3.1 (iii)). Of the surfaces the mathematics gives, only the edge of what an observer registers is never reached by that observer, in any motion below C (3.7 (iii));" (the published sentences, with "by that observer" added). N12's first proposed sentence likewise: "Of the surfaces examined, that picture matches, for an observer's own motion, only that edge." *[FIX C49: the published sentences are about an observer's own motion and stand; G7 is about a quantum and a chain, a different subject; dropping the first sentence lost a published statement (never weaker); applied in the al-7 text above and in N12.]*
  - **Why:** the published sentence was about observers reaching surfaces; for a quantum and the frame it is with, the own surface of that frame is never reached along the chains of G7, so "only the edge" holds for an observer's own motion and is narrowed to it. The point of "His later words ... finite value" is kept in the new text ("at a finite value of the integral of f · dr"; "Z is no frame's own surface"). *[FIX A34: this why is superseded by C49: both published sentences are kept, with "by that observer" added, since they are about an observer's own motion and stand.]*
- 5. **Old lead-in:** ""The reason is one of our premises.": the premise on which the passage turns".
  - **New:** "At Z, the premise on which the passage of Z turns".
  - **Why:** the premise he named is A. That sentence is about the passage of Z, and its content is unchanged.
- 6. **Old lead-in:** ""During the journey, the causal boundard keep changing.": the law on each moment admits".
  - **New:** "At Z, the law on each moment admits".
  - **Why:** the same. His sentence is now answered with his premise above, and the moving zero's sentence stays, unchanged.
- Nothing at Z is weakened, and no sentence of the [Z] block is changed beyond the two lead-ins.

**Other published lines this derivation makes narrower than the file** (for the next-release list N1 to N11 of the SPEC; held by msg_1389 until the first pass):
- **N12 (K), 3.7 (iii), its last sentence.**
  - Published: "Of the surfaces examined, that picture matches only that edge; his words of that day say it of the radius where the clock rate of an observer on a platform reaches zero, which is not a causal boundary on this page".
  - Proposed, in its place: Of the surfaces examined, that picture matches, for an observer's own motion, only that edge. For a quantum, with the premise he named read as Document 6's L11 (the boundary read by the frame it is with is that frame's own surface; a reading his words do not carry), it matches the own surface of the frame it is with exactly along the chains whose clock rate stays below Q at the quantum's place (7.4, al-7). His words of that day answer the session's question on "the radius where the escape velocity is c", which the session's line before it put where the clock rate of an observer on a platform goes to zero: A's own surface with the escape read with A's amount in A's law, and Z; in the round class A's own surface is Z where no amount lies outside it and lies past Z otherwise (cs-1); for an arbitrary distribution, NU-3.
    - *[FIX C49, third part: N12's first sentence as C49 gives it. FIX A23: "with the premise he named" is followed by the reading it rests on, L11. FIX C39: "Z only where no amount lies outside it" left out "past Z otherwise", which is what empties the case f > 0; both descriptions of the question's radius kept (as C35 and C33).]*
- **N13 (K), the sentence of 2.9 that quotes his "However, an photon leaving will pass thru that location."**
  - The published sentence after his quotation begins: "In the mathematics that holds with the outward direction, or with a zero that moves, and not with the inward direction at a zero that does not move;".
  - Proposed, inserted before it: At every place of that radius where 0 < f < 1 the quantum is strictly inside the own surface of every frame it is with; so, with the premise he named read as Document 6's L11, that place is not its frame's boundary (7.4, al-7); in the round class there is no such place (cs-1); at Z itself:
    - *[FIX C38: as C1 (the reading L11) and C33 (no member in the round class).]* *(Fix-A1 20)*
- **N14 (M), Appendix B.2's NU-15 row** ("the author's words on a photon leaving and on a causal boundary that keeps changing (7.4, al-7)" with "neither a registration nor a causal boundary is derived"). It gains: "with his premise read as Document 6's L11, the causal boundary of the quantum (the own surface of the frame it is with) changes exactly where the integral of f · dr between successive frames, the work of their motion included, is not zero, in an arrangement every part of which is still and wherever it has a place (7.4, al-7); for a zero that moves, not derived".
  - *[FIX C25, narrowed as C1 and C21. Claimed: the own surface changes exactly where the integral between successive frames is not zero. Stands: with the reading L11, so in a still arrangement and wherever it has a place. Why: K3; RE-P12.]* *(Fix-A1 21)*
- **N15 (M), Section 5's Lean list:** `own_surface_along_quantum_path`, card RE-1 below, as "to come".

---

## 10. The cards

**Compiled.** `lake env lean derive_rainbow_edge/RainbowEdge.lean`, run from `LEAN\patterns_codex2\` (that project's own Mathlib; no `lake build`; one Lean run at a time; nothing written in `patterns`, `patterns_codex` or `gemini`).
- Exit 0, no warning, no `sorry`, no new axiom.
- The output (`derive\scripts_rainbow\RainbowEdge_compile_output.txt`) gives for each of `own_surface_threshold`, `own_surface_change`, `passage_on_path`, `never_reached_limit`, `receding_chain_exists`, `A_surface_inside_frames` and `own_surface_along_quantum_path`: `[propext, Classical.choice, Quot.sound]`.
- The file imports Mathlib only. It restates `lengthOf` word for word from `CausalBoundary.lean` (line 138), with `S.G`, `S.c` written as reals `G`, `C`. A copy is in `scripts_rainbow\RainbowEdge.lean.txt`.
- Not reviewed, not replayed in the kernel checker: that is the writer's and the reviewer's step.
- Three members of the class (`example` blocks) show that the hypotheses of (P), (E) and (L) can be met. They name no arrangement and carry nothing.
- **After the check (FIX-DERIVE-RAINBOW-EDGE).** The file now carries K1 (`receding_chain_iff_lower_bound`, Step 5′) and, cited and not part of card RE-1, K2 `never_on_iff_strictly_inside`, K2′ `never_on_ne_strictly_inside_without_continuity`, K3 `own_surfaces_same_iff`, K4 `inside_sets_same_iff`, each word for word from `LEAN\patterns_codex2\check_rainbow_edge\RainbowEdgeCheck.lean`; conjunct (E) of the headline is in K1's form (C20); the docstrings of Steps 4 (b) and 5 and of the headline say what their statements give. A copy, `LEAN\patterns_codex2\fix_rainbow_edge\RainbowEdge.lean`, was compiled with `lake env lean fix_rainbow_edge/RainbowEdge.lean` from `patterns_codex2` (no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`): exit 0, about 6 s, no `sorry`, no new axiom; two deprecation warnings (`if_pos`, `if_neg`, in K2′ as carried); `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of the twelve theorems (`own_surface_threshold`, `own_surface_change`, `passage_on_path`, `never_reached_limit`, `receding_chain_exists`, `receding_chain_iff_lower_bound`, `A_surface_inside_frames`, `own_surface_along_quantum_path`, `never_on_iff_strictly_inside`, `never_on_ne_strictly_inside_without_continuity`, `own_surfaces_same_iff`, `inside_sets_same_iff`). The same file (sha256 e1ce946e13f3a54222739c3ae27c48e4d831b6ec0c76d7ca818e4e4c99efaf9f) is now `derive_rainbow_edge\RainbowEdge.lean` and `scripts_rainbow\RainbowEdge.lean.txt`, each with its state before as `.before_fix` beside it; the log is `fix_rainbow_edge\compile.log`, copied to `scripts_rainbow\RainbowEdge_compile_output_fix.txt`. The bullets above describe the compile before the fix. *[FIX A30: the fix brief, step 5.]*

**Card RE-1 · `own_surface_along_quantum_path`** (name proposed for the freeze; file: a new `Proofs/General/OwnSurfacePath.lean` in the Part I root, importing `CausalBoundary`, `Merge`, `Motion`, `Circumstances`; the one Lean writer of that root).
- **Inputs:** G > 0, C > 0 (`Setting`); for (T), (N), (S): every φ, φ′ > 0, every amount (real), every R > 0; for (I): f, γ, γ′ > 0, W with f′ = f·exp W; for (P): every Qx, φ continuous on [a, b], a ≤ b; for (L): every type ι, filter l, functions Qx, φ, fx, γ with Qx → 0; for (E): every fx, Qx and every a ≤ b, with no continuity (K1); for (A): 0 < f < 1, γ ≥ 1, R > 0 with R = lengthOf(Min/1).
- **Output:**
  - (T) the threshold: on/inside, on, strictly inside ⟺ φ ≤, =, < Q.
  - (N) the nesting.
  - (I) the frame's surface is the same, grows, shrinks ⟺ I = 0, < 0, > 0.
  - (S) the strict growth.
  - (P) the passage on a path.
  - (L) strictly inside toward infinite distance ⟹ φ → 0 and γ → ∞; φ bounded below, or γ bounded, ⟹ eventually outside.
  - (E) a chain with φ never rising, 0 < φ ≤ f and φ < Q exists on [a, b] exactly when min(f, Q) has a positive lower bound there, and then a strictly falling one exists (K1, `receding_chain_iff_lower_bound`).
  - (A) at A's own surface where f < 1: φ < 1, strictly inside every frame's own surface, not on it.
- **Pseudo code:**
  - (T): call `own_length_surface_of_every_observer` (iii) with f_x cancelled and `own_length_surface_equality`; a step, no new proof. The carriers called cover 𝓜_inside > 0 (conjunct (iii)) and, for (N), 𝓜_inside ≥ 0 (conjunct (v)) only; the frozen statement, over every real amount, keeps the scratch's direct algebra for the rest.
  - (N): call conjunct (v).
  - (I): call `fixed_amount_conserved_iff_fdr_zero`'s I with `clock_eq_exp_neg_fdr_integral_path`; `Real.exp_eq_one_iff`, `Real.exp_lt_one_iff`.
  - (S): `merge_of_own_surfaces` (M2) with the witness R = lengthOf(Min/φ′).
  - (P): `intermediate_value_Icc'` on Qx − φ.
  - (L): `tendsto_of_tendsto_of_tendsto_of_le_of_le'`; `tendsto_inv_nhdsGT_zero`; `Filter.Tendsto.pos_mul_atTop`; `gt_mem_nhds`.
  - (E): call `receding_chain_iff_lower_bound` (K1): the first direction with φ(b) as the lower bound; the strictly falling chain c/2·exp(a − s), its factor inside a proof of existence. (Step 5, the instance with continuity, used `IsCompact.exists_isMinOn`, `IsLeast.csInf_eq`, `csInf_le_csInf`.)
  - (A): (T) with φ = f/γ ≤ f (`moving_observer_reads`).
  - No gap.
- **Test:** it builds and prints the three axioms. Doing it is possible: the scratch file does it, Mathlib-only. It worked if each conjunct holds for every value of its inputs, with a member meeting the hypotheses of (P), (E), (L).
- **Labels of its hypotheses:** A3.2 and A3.3 (DEFINITION) through `lengthOf` and the amount read. φ = f/γ through RE-P4 (L2) where a frame moves. The area radius with no factor (P12, UNTRACED) is not a hypothesis of the Lean: it enters only in reading R as the moving frame's.
- **Gate verdict:** GENERAL.
- **Freeze:** now; its statement is the scratch statement. Its physics proof is section 4 of this file (G9).
- **New in it:** (P), (L), (E), (A). Called and not re-proved: (T), (N), (I), (S).
- **The check's note for the freeze (C20), in its words:** (E): replace the continuity hypotheses by the exact statement of K1 (`receding_chain_iff_lower_bound`, compiled in the checker's scratch): a chain with φ never rising, 0 < φ ≤ f, φ < Q exists on [a, b] exactly when min(f, Q) has a positive lower bound there, and then a strictly falling one exists. (T) and (N): the carriers called cover 𝓜_inside > 0 (conjunct (iii)) and 𝓜_inside ≥ 0 (conjunct (v)) only; the frozen statement, over every real amount, keeps the scratch's direct algebra for the rest. N stays 1. *[FIX C20, applied above (Inputs, Output (E), Pseudo code (T) and (E)) and in the scratch Lean (conjunct (E) in K1's form, compiled: section 10, "After the check"). Strength: the card carries the exact class, and its pseudo code no longer claims a call that covers less than the statement.]*

No other card. The instances of section 5 are substitutions; none is proposed as a Lean statement (G7).

---

## 11. The gate, G1 to G10 (for card RE-1)

- **G1, claim:** SPEC a4 (list (a)) and 7.4, al-7's next text (N8, N12 to N15).
- **G2, not already proved:** searched `CausalBoundary.lean`, `Merge.lean`, `Motion.lean`, `Circumstances.lean`, `Beyond.lean` (by name), `FUNCTIONS_v0.1.html` (by name) and the catalog (section 14).
  - What already holds is called: conjuncts (iii) to (vi) of `own_length_surface_of_every_observer` hold (T), (N) and the no-shared-place statement; (M2), (M3) and `cond_platform_iff` hold (S) and the agreement; `own_surface_at_own_place` holds the forms at the own place; conjunct (X) of `registration_edge_of_every_observer` and `what_an_observer_receives` hold the crossing and the limiting tests for W and the registration edge only.
  - Nothing states the passage for every chain, the limit toward infinite distance (never reached ⟹ γ tends to infinity; bounded ⟹ outside) *[FIX A29: as C10.]*, the existence of the receding chain, or the place of A's own surface against every frame. Document 10, 3.6 (ii) to (v) and `OWN_BOUNDARY.md` G5 state the platform, free-family and fixed cases in prose; they are instances (section 5).
- **G3, general:** every φ, amount, radius, chain, path, filter, moment; no number of bodies, no chosen form of a body, no chosen clock, no power. The numbers in the proofs (a witness radius, a factor inside a construction) are inside proofs of existence and carry no claim.
- **G4, no special place:** none; Z appears only as f = 0 and in citations; L appears in no statement.
- **G5, not one objection:** it is the general class behind the author's picture; each objection of section 13 is an instance.
- **G6, not weaker:** it holds Document 10, 3.6 (ii) to (v) as instances and adds the exact classes; (E) in K1's form shows more than Step 5 (no continuity, both directions, the strictly falling chain). *[FIX A29: K1 (the check's U-c).]*
- **G7, needed:** without it a4's answer and al-7's next text rest on prose.
- **G8, the numbers of proofs:** N = 1 (RE-1), S = 0, W = 0, T = 0, thought experiments 0; three Lean members of the class, not load bearing, listed here.
- **G9, physics proof:** section 4 of this file.
- **G10, reviewed:** its check gets G1 to G9 and the objections of section 13.

---

## 12. What is shown, and what is not yet shown

**Shown, in the general case** (scratch Lean, compiled; checked by CHECK-DERIVE-RAINBOW-EDGE, its corrections applied; no review): *[FIX A25: the state after the check.]*
- G1 to G7 as stated.
- For observers on platforms, with no premise beyond A3.2, A3.3 and the definitions (law (T) only for the form 2ā·R/C² = 1).
- For frames in motion, with L2 and P12.

**Not yet shown** (each exactly, with where it stops):
1. **Every statement about frames in motion without P12** (Document 10, O3: how an observer in motion brings the area radius of a surface, most of it at other places, into its account). The chain of observers on platforms needs none of it.
2. **Whether a ray joins given places** (Document 6, 3.6 (a); NU-8). Every statement holds for every path given.
3. **For an arrangement that changes in time:** comparing φ at two moments through W needs one moment or a still arrangement (RE-P12; the moment shared by separated bodies is DERIVE-T, pending). The threshold, the passage and the limits hold for φ as given at each moment.
4. **Where each frame's own one-number calculation (β) stops** for an arbitrary distribution: Document 10's O1. In the round class with no amount outside it, it stops on the own surface (Document 11, 3.1 (v), SPECIFIC).
5. **Which surface the words "causal boundary" name** is a reading (L11, HINT; NU-9). The mathematics says which surface each frame reads and how it moves; with his premise read as L11 (Document 6's reading, which this derivation takes; his words do not carry it: msg_1121 names no surface), section 6.1. *[FIX A24: the fix brief: the reading at every such place.]*
6. **What A registers of a passage outward through Z, and everything past Z:** NU-15 and 3.9, unchanged.
7. **The registration edge and the own surface as one statement:** Document 10's O2, untouched here.

Nothing is "not yet understood" about the rulers here: every statement holds for every value of the area radius R. For an arrangement that is not round, R is read on the rulers by the author's method, the integral of f · dr taken step by step (`gr-field-equations` CU1), and nothing here depends on which value it takes.

**What is not yet understood, as the check gives it** (CHECK-DERIVE-RAINBOW-EDGE, section 7, exact statements, in its words): *[FIX A25: the fix brief, step 4.]*
1. Which calculation his msg_1121 asks for, for A's second clause: with every reading converted it gives Z, the same set for every frame; in the frame's own one-number account it gives the frame's own surface. His words do not say which; the derivation's "with his premise" takes the second (L11).
2. Whether 2ā_O·R/C² = 1, O's own surface, is where O's own one-number account needs C to escape, and where it breaks down, for an arbitrary distribution: Document 10's O1 (in the round class with no amount outside, T1.5, SPECIFIC).
3. Whether A's own surface reaches places with f > 0 for an arbitrary distribution: Document 11's NU-3 (in the round class it does not: Z or past Z).
4. For frames in motion, the area radius with no factor: P12 (Document 10's O3).
5. In an arrangement that changes in time, the comparison of a frame's clock rate at two moments through the integral of f · dr: RE-P12 (the moment shared by separated bodies, DERIVE-T, pending).

None of these is closed by a law, and none is offered one.

---

## 13. The unfounded objections, each with the place that answers it

For the reviewer of this derivation (the standing addition of 6 December, 00:13 PST).

| # | Objection | The place that answers it |
|---|---|---|
| R1 | "The photon's frame moves with it, so its boundary recedes without bound and is never reached: settled." | Section 2 (no observer moves with light, `moving_observer_reads` asks \|u\| < C; paper 1's construct is not used); G5 (a), G7: the never-reached class is the chains with φ < Q, whose energy factor tends to infinity on a path to infinite distance (`never_reached_limit` (b)); I-4 *[FIX A26: as C10.]* |
| R2 | "There is one causal boundary for everyone, so 'keeps changing' has no content." | G2 (b), (d), (e); section 8: one surface for every frame is the merge (M2), kept by the conservation laws only where I = 0 ((M5)) |
| R3 | "Where the photon passes A's boundary, it passes the boundary of its own frame." | I-6, scratch (A): at every place of A's own surface with 0 < f < 1 it is strictly inside the own surface of every frame there; on it only where I(A, O) = 0; in the round class A's own surface has no place with f > 0 (cs-1), and there I-5 answers it *[FIX C40: as C33.]* |
| R4 | "Along observers on platforms the boundary recedes ahead of the outgoing quantum." | G2 (a), (e) with I > 0 where f rises: it moves against the quantum (I-1; Document 10, 3.6 (iii)); it recedes only where f falls (G7) |
| R5 | "The quantum never passes the own surface of observers on platforms." | G5 (b) to (d), G4: on every path from inside to infinite distance it passes, with every reading finite (Document 10, 3.6 (ii)) |
| R6 | "The quantum always passes the own surface of the frame it is with, so the picture fails." | G6, CE-3 (with K1): the receding chains exist exactly on the stretches along which the amount inside and the clock rate stay above a positive number; with his premise read as L11 the picture holds for that class (6.1 (ii)) *[FIX C19, narrowed and made exact, as C14 (K1). FIX A26: the reading L11 named.]* |
| R7 | "A surface that depends on the frame is a choice of coordinates." | G1: the frame enters only through φ, its clock rate in A's units, and A's units cancel in the threshold (`own_length_surface_of_every_observer` (vi)); the SPEC of `gr-doc10-causal-boundary`, U14 |
| R8 | "This derivation settles whether the photon passes Z outward." | Section 7: nothing here uses HC, HV or anything past Z; Z is no frame's own surface (3.1 (iii)); the passage of Z is 3.9 (xii) to (xiv), unchanged |
| R9 | "The rainbow is the registration edge, so these are one surface." | Section 7: the two surfaces are kept apart; the edge lies behind the quantum and is never met (conjunct (own)); their join is Document 10's O2; the SPEC of `gr-doc10-causal-boundary`, U8 |
| R10 | "Agreement of these readings with general relativity's solution shows nothing new." | Section 8: agreement is no result; the departure is the step (M2) that names one surface for all; the SPEC of `gr-doc10-causal-boundary`, U11 |
| R11 | "His word of 3 December withdrew option A." | Section 6: msg_1121 answers A's second clause with "This is also wrong." and asks for the calculation; it does not say whether A's first clause stands, and it names no surface. The frame dependence stands on msg_1119 ("They do."), msg_1120, msg_969 and msg_623; the own surface as that boundary is Document 6's reading L11 (HINT), not msg_1121 *[FIX C53: the answer left out his first sentence and credited msg_1121 with the own surface.]* |
| R12 | "A frame needs C to escape only at Z, so its boundary is Z." | G1, last form: escape at C as a speed is a test by a limiting value, the same set for every observer (`what_an_observer_receives` (iii), (v); Document 10, 3.4), read by no frame |
| R13 | "Observers in free fall feel no push, so they share the boundary of the observer they fall from." | G2 (e): I includes the work that changes their motion; I-2; Document 11, al-12; the SPEC of `gr-doc10-causal-boundary`, U15 |
| R14 | "With N bodies the surface through the quantum's place can jump, so the passage is not defined." | G4 (b): the status still changes at one moment; only a moment on the surface needs continuity; G1 holds at every place |
| R15 | "Frames moving near C are not physical, so the never-reached class is empty." | G6: every member moves below C (γ finite at every moment), the class of `moving_observer_reads`; P12 named; the statements on observers on platforms stand without it |
| R16 | "The derivation proves his picture." | Section 6: with his premise read as L11 it gives the exact class where the picture holds and where it does not; reading the own surface as the boundary is Document 6's reading (L11), which this derivation takes; his words do not carry it *[FIX A26: the answer said the reading is his.]* |
| R17 | "The session's case 'for the frame travelling out with the photon no place on its way' is his, so its failure is an alarm." | Section 1 and 6.1 (iv): those are the session's words of 25 November, derived on premises older than the v0.6 axioms; his "A." answered the option with them in it (RL-1438); today's mathematics gives the second exactly along the never-reached chains of G7 (with the option's boundary read as the own surface: L11 with RE-P15), each frame below C, and the first's difference is no alarm because his later words say what the mathematics gives (msg_1119, msg_1120; 6.1 (iv)) *(Fix-A1 18)* *[FIX A26: as C42 and C43; the answer said "the limit of G6's class".]* |

### 13a. The check's objections (CHECK-DERIVE-RAINBOW-EDGE, section 5), in its words

*[FIX A27: the fix brief, step 4. The places named are the check's; the corrections named are now applied here.]*

**(a) The objections the check raised, each with the place that answers it:**

| # | Objection | Answered by |
|---|---|---|
| K-O1 | "msg_1121 makes A, calculated, the frame's own surface." | Section 2 of the check (his whole message; here, section 1); V16; C1 to C6 |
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

**(b) The list R1 to R17, audited by the check:** R1, R2, R4, R5, R7, R8, R9, R10, R12, R13, R14, R15, R16 and R17 are unfounded and their answers stand. R3's answer stands at places with 0 < f < 1 and needs the round-class line (C40); R6's answer needs K1's condition (C19); R11's answer left out "This is also wrong." and credited msg_1121 with the own surface (C53).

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

## 14. For the author, for the controlling session, the searches, and the files

**For the author.** No new question. The alarm on msg_629 is with him already (FOR_CHRIS 9.1, item 1), and "one of our premises" is answered on file (msg_631, msg_969; THEORY_COMMON 2a), so nothing is asked again. Listed, nothing to answer:
- (1) With the premise he named, read as Document 6's L11 (the boundary of a frame is its own surface), "you never reach it" holds exactly along the chains of frames whose clock rate stays below Q at the photon's place. Toward infinite distance, those are frames approaching the motion of light. *[FIX C54: as C1 and C45.]*
- (2) Along observers on platforms the photon reaches and passes the own surface of the frame it is with, where 2ā·R/C² = 1.
- (3) At every place of A's own surface where the clock rate is above zero and below A's, the photon is inside the own surface of every frame it can be with. In the round class A's own surface has no such place: it is Z, or lies past Z (cs-1). *[FIX C41: as C33.]*
- (4) Without the premise, no surface that is the same for every frame changes with the frame; in an arrangement every part of which is still, none changes at all. *[FIX C32, narrowed as C26. Claimed: without the premise nothing keeps changing. Stands: no surface the same for every frame changes with the frame; in a still arrangement none changes at all. Why: in time a surface the same for every frame moves with the arrangement.]*

Every statement here made "with the premise he named" rests on Document 6's reading L11 (each frame's causal boundary is its own surface), the reading this derivation takes: his msg_631 answered "A." to the session's option, and his msg_1121 answers the escape sentence with "This is also wrong." and asks for the calculation; neither names a surface. (2) and (3) are mathematics and hold without the reading. *[FIX A28: the fix brief: say so in so many words.]*

The published 3.7 (iii), 2.9 and al-7 say less than this (N12 to N14), for the next release.

**For the controlling session.**
- (1) The next-release items N8 and N12 to N15 above, beside the SPEC's N1 to N11; held by msg_1389.
- (2) FOR_CHRIS 9.1, items 1 and 3, say "your rainbow picture matches the edge of what an observer registers". With this derivation, after its check, they also match, with his premise read as L11, the own surface of the frame the quantum is with along the class of G7. *[FIX C55: as C1.]* That is narrower than the file only after the check passes.
- (3) Card RE-1 for `plan\PROOFS.json` after the check.
- (4) For Codex: none (general relativity; SPEC, "For Codex").
- (5) Document 10's 3.6 (ii) to (v) are instances of RE-1 (section 5); the holder of RE-1 is this row; `gr-doc10-causal-boundary` cites it.

**Searched** (before writing that anything is not on file):
- `git grep -i` in the older archive: `rainbow|one of our premises|never reach` (msg_629, msg_727, msg_759, msg_1116); `frame of reference changes|function of a frame|read by a frame|changes during motion` (msg_155, msg_179, msg_224, msg_228, msg_299b, msg_457, msg_464, msg_631, msg_653, msg_671, msg_969); `speed of light to escape|escape velocity` (msg_263, msg_266, msg_314, msg_333, msg_357, msg_623, msg_625, msg_626, msg_1117, msg_1121).
- In `GR\chris_words\`: the same words (msg_1117, msg_1121).
- `DECISIONS.md`: `further out as the photon climbs` (RL-1438, the question msg_631 answered).
- Catalog:
  - "the own surface of the observer a quantum is with recedes as the quantum climbs and is never reached": nearest DER:doc8/OWN_BOUNDARY (lines 252, 184, 188), MSG:1405, MSG:1240, MSG:179, MSG:629. These are the prose instances of section 5, and its alarm 1 is FOR_CHRIS 9.1.
  - "the photon is inside the boundary of the frame it is with as long as that frame's clock rate is below the ratio of the amount inside to the area radius": nearest MSG:629, MSG:268, MSG:228. No statement on file.
  - "a chain of observers whose speed relative to the platforms tends to the speed of light keeps the quantum inside its own surface": nearest DER:doc8/OWN_BOUNDARY (lines 186, 23), ROOT-G `what_an_observer_receives`. A single observer only; no chain.
  - "the causal boundary changes when the frame of reference changes, exactly when the integral of f dot dr between the frames is not zero": nearest MSG:1119, MSG:1406, MSG:416. These are the hints; the statement is G2 (e) with (M2).
  - `--lean-uses lengthOf`: 25 declarations; those that bear are called in card RE-1.

**Read** (about 600 KB, large files at the lines used):
- PHYSICS_RULES, PROOF_GATE, GR_PROMPT, PREMISE_RULE (whole); THEORY_COMMON, THEORY_STEP_BRIEFS, SERIES_WAVE_1_MESSAGES' standing additions, DERIVE-RALL_MESSAGE (whole).
- `docs\gr-doc11-beyond\SPEC.md` (whole); `docs\gr-doc10-causal-boundary\SPEC.md` (whole).
- Document 11's visible text: 3.1, 3.6 to 3.8, 3.9's head, NU-7, NU-9, NU-15, 7.4 (whole).
- Document 10's visible text: 3.6, and its lines on escape.
- `CausalBoundary.lean` (the statements and docstrings of `own_length_surface_of_every_observer`, `own_length_surface_equality`, `registration_edge_of_every_observer`, `what_an_observer_receives`).
- `Motion.lean` (`moving_observer_reads`, `carrier_at_place`, `carrier_any_start`); `Merge.lean` (its theorem list).
- `GR\doc8\derive\OWN_BOUNDARY.md`, G5 to the end; FOR_CHRIS 9.1; `DECISIONS.md` RL-1438.
- The author's msg_155, msg_179, msg_623, msg_625, msg_627, msg_628, msg_629, msg_631, msg_969, msg_1116, msg_1117, msg_1119, msg_1120 and msg_1121, each whole.
- Paper 1 is not used.

**Files and checks.**
- `derive\scripts_rainbow\check_algebra.py` and `check_algebra_output.txt`: 12 lines, all True (exact sympy and exact rationals; not load bearing).
- `derive\scripts_rainbow\RainbowEdge.lean.txt` and `RainbowEdge_compile_output.txt`: the scratch Lean and its output.
- `derive\scripts_rainbow\check_report.py` and `check_report_output.txt`:
  - the words the brief lists as never to be written, in this file's own sentences: 0;
  - every quotation on a line led by the author's name, against the two archives with white space made single: 21 found, 0 not found, and 1 quotation of the published page (the old text of change 2), found there;
  - the [Z] block of section 9 against Document 11's visible text, after the two listed lead-ins: verbatim (4255 characters).
- The project's checks, run from `GR\project\tools\`, with outputs in `scripts_rainbow\`:
  - `check_words.py`: 0 in our own sentences, 0 in Lean names, 18 in the author's quoted words (each kept as typed).
  - `check_numbers.py`: APPROX 0, CHOICE 27, VALUE 7 (4 in the text, 3 in this paragraph naming them). Each was read. The CHOICE hits are "one surface" and "one frame's number" naming general relativity's premise under test; "one function of place" (Q, a mathematical statement); "every two frames" and "the two surfaces" (the own surface and the registration edge) as quantifiers; "each observer on a platform held fixed" (I-3, every such observer); "the three objects"; "a single observer" describing the nearest file the catalog found. The VALUE hits are version labels (v0.1 in a path, the draft v0.2, the v0.6 axioms). None is a chosen case that carries a result.
  - `check_L.py`: REGION 2, both beside the sentence that there is no difference between inside and outside L; the 10 FORMULA hits are the labels (L) of the Lean conjuncts and the session's F = 1 − L/r, quoted as its premise.

**Finished** 04:03 PST, Sunday 6 December 2026 (by `date`). About 30 minutes of work, about 650 KB read.

**Fixed** after the check by FIX-DERIVE-RAINBOW-EDGE, Sunday 6 December 2026, 04:31 to 04:55 PST (by `date`): C1 to C56 applied, amendments A1 to A35 (A6 and A31 unused as labels; the notes list after al-7 carries the release-text notes), the check's Lean carried in and compiled as a copy (section 10). The verification, `TR\reviews\FIX-DERIVE-RAINBOW-EDGE_work\verify_fix.py` with its output `verify_output.txt` beside it: every new text of the check found once at its place, no replaced text left, no word of the brief's list in this file's own sentences, every quotation of his words exact against the archives, the [Z] block unchanged, the Lean on the three standard axioms. *[FIX A1: the state and this line.]*
