# SPEC · `gr-field-equations` · Their field equations, derived from the conservation laws through the integral of f · dr

**State:** DONE, Sunday 6 December 2026, written 00:31 to 00:39 PST (by `date`; reading from 00:13); `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read; GR_PROMPT.md read. Template T0, short form for a row whose carrier is PUBLISHED: it derives nothing, restates no result, and names what remains, with its holder. Lists: (a) 5; (b) 0; (c) 5; (d) 2. No new question for the author. Only this file written; no published page touched; no build, no `lake`.

**Sources:** as `docs\gr-definition\SPEC.md` (same reading, same date), and for this row: Document 6 as published (claim box, 6.1 to 6.6, the block E1 to E8, section 5, 7.4 NU-1 to NU-11 and "Every moment", the stubs table), the functions page (F6.1 to F6.21), `Dimensions_Sketch.html`; `plan\DOCUMENTS.json` (this id); SERIES_ALIGN_6 CO3, SERIES_ALIGN_7 CU1 with `docs\cosmology-list\SPEC.md` (For the controller 3, 4) and `docs\cosmo-unregistered-amounts\SPEC.md` (H1); `docs\unify-gravity\SPEC.md` (UG-1, UG-2, H1); `reviews\AXIOMS-B2.md`; the public `Proofs/General/Clock.lean` (lines 232, 622); the physics-proofs clone (which pages name which theorems); the author's msg_1190, msg_1227, msg_1228, msg_1229, msg_1244, msg_1326 at their files.

---

## Part F · functional (not load bearing)

**F.1 The carriers, as published** (site `RELEASE.md`; concept DOI 10.5281/zenodo.24426897).

| Carrier | First published | Text in force | DOI |
|---|---|---|---|
| Document 6, The Conservation Laws Give the Field Equations | v2.22.0 (no DOI minted: its notice to Zenodo failed) | second edition v2.23.0 (10.5281/zenodo.24834986; result 6.3 (viii), NU-1); lines changed v2.24.0 | 10.5281/zenodo.24867153 |
| The functions page, F6.1 to F6.21 | v2.20.0 | v2.26.0 | 10.5281/zenodo.24886807 (HANDOFF, the release entry; the local clone's `RELEASE.md` predates its DOI commit) |
| The main page, claim 3 | v2.20.0 | v2.26.0 | as above |
| `Dimensions_Sketch.html` ("not load bearing and is not a Lean proof") | v2.20.0 | v2.20.0 | 10.5281/zenodo.24798237 |
| In part, each its own row: Document 9 (worked examples of these results for a round star that does not turn), Document 10 (each observer's causal boundary, past 3.6), Document 5 (what holds at a moment) | v2.24.0 | v2.24.0 | 10.5281/zenodo.24867153 |

**F.2 The row's title against what is published.** The index text: "The field equations, derived from conservation (f · dr)." (the author's outline, msg_1326: "2. Derivation of the Field equations by conservation (f dot dr)"). Against the carrier:
- *Wider in one reading:* "the field equations" can be read as Einstein's field equations following from conservation. That is known-false entry U-1 (`conservation_and_bianchi_do_not_give_einstein`, Document 1). Document 6 derives the conservation laws' own field equations.
- *Wider in another:* with no class named, it can be read for every arrangement. The field equations of 6.5 are carried for every still arrangement (ĝ = −C²f²dT² + h; `conserved_iff_clock_curvature_totals`); at every moment of an arrangement that changes in time they are "proof to come" (Document 6, 7.4, "Every moment"; Document 1, B.2).

**Working title** (to the author with the reframed titles; `TITLES_FINAL_FOR_AUTHOR.html` already proposes "The Conservation Laws Give Their Field Equations" for the page): **Their field equations, derived from the conservation laws through the integral of f · dr:** for an arbitrary distribution of energy, every observer's clock rate, one factor Γ = exp(−W/C²) between any places P and Q for the clock rates, the amounts read and the rulers along the carrier's motion, the curvature on M3,1 they make, the condition on it that is equivalent to conservation region by region, the paths with the author's hint R, and each observer's own causal boundary. *Subtitle:* the condition on the curvature, and the paths, for every still arrangement; at every moment of an arrangement that changes, the law, the metric and the paths are to come; there is no difference between inside and outside L.
*Old beside new; told in so many words (PHYSICS_RULES item 9):* the new title is **narrower than two readings** of the old one, U-1 and "every arrangement"; each narrower reading is the one the carrier holds, and no carried result is weaker. Every added conclusion is Document 6's claim box, with its Lean (6.1 to 6.6).

**F.3 What the row builds.** From A3 alone, through the integral of f · dr, for an arbitrary distribution of energy: the clock, the bridge between any places, the curvature on M3,1, the field equations as conservation region by region, the paths, and each observer's own causal boundary. It never compares with Einstein's equations: the author (3 December 2026): "Don't even compare. If you do that, you might drift." (msg_1190); the comparison is `gr-compared-*` (Documents 7 and 8). Its points are Document 6's six steps, 6.1 to 6.6.

**F.4 Pictures:** Document 6's; none new.

---

## Part T · technical (load bearing)

**T.1 The points, each with its carrier** (Document 6's claim box; PROVED and reviewed, REV-6 to REV-10, unless said).
- **6.1** C²∇ₓf = f·w from A3.1 and A3.2: `clockStep_from_conservation` (the step from A3.1 itself: `clockStep_from_closed_total`, hypothesis `hrest`, P6, "at the moment" STUB-AT-ONCE).
- **6.2** K(V)/f_p = G·𝓜_inside(V)/f_p for every region V and observer p, one G: `law_from_point_amount` (on H-P, HINT, and the observation at infinite distance, OBSERVED).
- **6.3** Γ(P, Q) = f_P/f_Q = exp(−W/C²) for the clocks, the amounts and every reading; for the rulers, Γ along the carrier's motion: `bridge_between_two_places`, `carrier_at_place`; joined on a named family's flat grid: `joined_rods_from_bridge`.
- **6.4** R₀ᵢ₀ⱼ = C²f∇ᵢ∇ⱼf for ĝ = −C²f²dT² + h: `still_metric_curvature`, `clock_curv_from_factor`.
- **6.5** Conservation ⟺ (C/4πG)∫_V (Σₙ Cₙ)√(−det ĝ) d³x = 𝓜_inside(V) for every region V: `conserved_iff_clock_curvature_totals`; with R (HINT) and L10, the straightest paths: `free_path`; light: `light_path`.
- **6.6** R(x) ≤ Λ_P(x) ⟺ f_P·R(x) ≤ 2G·𝓜_inside(x)/C², and for a positive amount ⟺ W(x → P)/C² ≤ ln(2ā(x)R(x)/C²): `own_length_surface_of_every_observer`; `registration_edge_of_every_observer`.
- The superposition 1 − f = Σ_j u_j on the arrangement's own rulers (3.1 (vii), D0-K): `superposition_and_point_amount` (`Proofs/General/Clock.lean`:622, public, reviewed; the kernel representation `hrep` a named hypothesis).

**T.2 What remains** (from Document 6's own lists and the files; each with its holder, which is this row unless said).
1. **CU1 (SERIES_ALIGN_7): Document 6's NU-1 by the author's method.** A derivation task, not a question (THEORY_COMMON 2a): the integral of f · dr taken step by step, the arrangement modelled as point amounts whose setup changes at each step (the author, 3 December 2026: "Our idea is that we can always model the arrangement as a clusted of point masses while we do the integral. ..." msg_1244, HINT; "We already showed this, it's just f dot dr." msg_1228), applied to the lengths the platforms' rulers read between places of an arrangement that is not round, in the general case, saying exactly how far the mathematics carries it. What is derived already and stays at full strength: the bridge for every rulers h in every direction of relative motion at every place (6.3; `bridge_between_two_places`), the joined form wherever a named family carries one flat grid (3.3 (viii)), round arrangements fully fixed. What the page lists as waiting on it: areas, own distances, the clock rate from given totals (3.2 (iii)), the values of the curvature, paths, signal times, orbits, each observer's own surface for an arrangement that is not round (NU-6). The ALARM on file, NU-1's published wording against msg_1228 and msg_1229 (SURVEY_F, Part II, 1), is reported and not decided; this task is what answers it.
2. **CU1: NU-4 and NU-5.** A distribution in steady motion (a body that turns, steady currents): its description of the clocks and rulers, with a term joining the time and a place; and the part of the force odd in the velocity for entries that move steadily. Derivations first. Discs that turn lie outside R's class until then (CU1). `gr-benchmark` and `cosmo-unregistered-amounts` (w1, w2) wait on them.
3. **CO3 (SERIES_ALIGN_6): the law each observer writes at every moment of an arrangement that changes** (GAP-6), with Document 6's "Every moment" items (the work step when f changes in time; the form of ∂_T f; the metric and the paths at every moment) and **STUB-AT-ONCE-5** (Document 6's Stub 5: how a causal boundary changes as the observer and the energy move). Document 5 carries the start: on Theorem A's hypotheses, f at a moment is set by the arrangement then (Corollary A3). Holder: this row (Document 6's next edition), or Document 5 for the stub (CO3's "Document 6 or 5"); `gr-definition` T.2.1, `cosmology-list` c5 and IX-3 cite it.
4. **CO3: the law restated with no observer at infinite distance.** Document 6's class needs one (6.2 rests on the observation at infinite distance); `cosmology-list` c3 restates IX-1 without it; the law needs the same restatement in Part I.
5. **The clock from the distribution.** Uniqueness for given rulers is derived (3.1 (vii)); its Lean is to come, `General/Clock.lean` (LO-14), and needs the Green's function of a uniformly elliptic operator in divergence form, not in the Lean library; existence of a positive clock rate for every distribution is NU-7. The same item is AXIOMS-B2's change 1 ("no Lean" for G3's clock of a given distribution) and `gr-definition` T.2.2.
6. **LO-15:** the mathematics outside Mathlib that D0-S and D0-K carry as named hypotheses (with Sard's theorem and the co-area formula for 3.1 (vi)).
7. **Document 6's NU-2, NU-3, NU-8 to NU-11, as published:** the centre (the author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days."); where a potential energy's rest-energy equivalent sits (the author (3 December 2026): "For now, we don't know how the universe encodes the rest energy."); places where no observer can be on a platform; the laboratory's reading of G (flat distances across the apparatus UNTRACED; forces as the slope of an amount IMPORT); the values of the potential-energy entries of N bodies; how the definition of the conservation laws includes R (the author (3 December 2026): "My gut feeling is that our definition of conservation laws it too narrow and needs to include this case.").
8. **AXIOMS-B2, changes 2 and 3:** no Lean states light's speeds in A's units for every rulers h (C f/√(h(u, u))); they wait on SA-4's general form (B2, with the author). The paths are carried (`light_path`). Holder: `lib-axioms`; cited.
9. **Physics proofs owed** (LEAN-OPEN §4.4): for REV-10's additions, among them `clockStep_from_closed_total`, which no page of the physics-proofs repository names today; and for `clock_one_iff_fdr_integral_to_infinity_zero`, named there only in `Proofs/General/Merge.md`.

**T.3 The Lean against the gate.** GENERAL: `Proofs/General/` Scale, Motion, Clock, Curvature, CausalBoundary, FieldEquations, Source; ConservationGeneral, SameClock, CurvatureAlongPaths (REV-6 to REV-10; the statements added after their files' reviews read by REV-10, section 5 of the page). Links into older files, read today on the public copy: `ConservationDoesNotImplyEinstein.lean` 18, `SR/FromConservation.lean` 7, `FieldEquations/Moving.lean` 7, `FieldEquations/CurvatureForm.lean` 4 (mixed verdicts by declaration in `LEAN_GENERALITY_VERDICTS.md`; LO-16 in part, LO-17 stopped; the removal waits on D-H2). G8 for this row: N = 0, S = 0, W = 0, T = 0.

---

## The four lists

**(a) Solvable now** (for the next release of these pages; every result kept at full strength):
- a1 **Document 10's citation of OVERLAP-EDGE and EDGE-CLOCK**, the causal boundary by both routes the author asked for (the integral of f · dr, and the overlaps): `docs\overlap-edge\derive\OVERLAP_EDGE.md` with `reviews\CHECK-OVERLAP-EDGE.md`, and `docs\cosmo-closure\derive\EDGE_CLOCK.md` with `reviews\CHECK-EDGE-CLOCK.md`. Held in `unify-gravity` (UG-1, UG-2; SERIES_ALIGN_6 UG1); Document 10 carries this row's causal boundary (6.6) further and cites them at its next release.
- a2 **"Lean proof built, not yet public"** in 51 places of Document 6 now describes public files (`RELEASE-PREP-V2240_HANDBACK.md` D2); the review cells as the reviews give them (D4; `lib-functions` K1).
- a3 **The physics proofs of T.2.9**: their derivations are on file (`GR\doc6\derive\CLOCKSTEP_DERIVATION.md`, REV-10; Document 6, 3.1); a Claude physics-proof writer.
- a4 **The reframed title** (`TITLES_FINAL_FOR_AUTHOR.html`) and this row's index text (F.2), for his review.
- a5 **T.2.4's restatement** of the law with no observer at infinite distance: written as a derivation (T1) from 6.2 and the bridge, which converts every reading between observers by their clock rates alone.

**(b) Not solvable without a hint:** 0. NU-1 is a derivation task by the author's method (THEORY_COMMON 2a); the others are derivations, Lean or library mathematics; the axioms' items wait on B2, already with the author.

**(c) The Lean to write, in order:**
- c1 **LO-14 `clock_unique_for_given_rulers`** (3.1 (vii)), in `General/Clock.lean`. *Inputs:* rulers h (given; three continuous derivatives), f > 0 with the clock step and law (P), f → 1 at infinite distance; the Green's function of the uniformly elliptic divergence-form operator, a named hypothesis until the library has it (as LO-10 and LO-11 carry theirs). *Output:* every clock rate with these properties is the same function of the place (uniqueness). *Pseudo code:* include `Clock`, `FieldEquations`; the steps of 3.1 (vii) as Document 6 derives them (its derivation in `GR\doc6\derive\`), each a call or the named hypothesis; gap: the named hypothesis only. *Test:* possible; the round still case of Document 9 is an instance, and the statement must hold with no hypothesis beyond its inputs. *Freeze:* now (derived).
- c2 **LO-15**, pure mathematics: the Green's function's existence and properties, Sard's theorem, the co-area formula, each frozen as a statement of mathematics first; then the named hypotheses of D0-S, D0-K and c1 are discharged.
- c3 **NU-7, existence** of a positive clock rate for every distribution. Not freezable: a derivation first.
- c4 **CO3, the law at every moment** (T.2.3) and **STUB-AT-ONCE-5**. Not freezable: a derivation first (T1), from Document 5's Theorem A and Corollary A3 on their hypotheses.
- c5 **CU1, NU-1 by the author's method; NU-4; NU-5.** Not freezable: derivations first; "the exact data will be provided with the output of lean proof" of each, once named.

**(d) Set aside by the author's word:**
- d1 No comparison inside this row: the author (3 December 2026): "Don't even compare. If you do that, you might drift." and "We can ONLY compare after we finish." (msg_1190). Every next edition keeps it; the comparison stays in Documents 7 and 8.
- d2 The centre (NU-2) waits on his manuscript: the author (3 December 2026): "You can make a note that we have a manuscript in the works to explain this. We'll release the manuscript in the next 10 days." (msg_1227).

---

## What exists and what must change (PORT)

- **Carried unchanged:** Document 6 (second edition, lines of v2.24.0), the functions page's F6 rows, the dimensions sketch.
- **Older pages:** Curved Space from f · dr, Who Pays for the Falling Stone? and How Compact Notation Hides the Static Reference Frame STAY (`GR\reviews\MOVED-AUDIT.md`: "much of what is missing is comparison, which may not enter Document 6"); his decision on the 86 claims that read differently (FOR_CHRIS Part 9.6 item 6). The second paper, sections 4 to 10: history.
- **Working files behind the page:** `GR\doc6\derive\` (BOUNDARY, BRIDGE_PROOF, CLOCKSTEP, LAW, PATHS, RULERS_*) with `GR\reviews\CHECK-*`: the source for owed physics proofs.
- **Rebuilt at the next edition:** T.2.1 to T.2.4 (CU1, CO3) as derivations, then their Lean; list (a).

## Exactly where this goes against established physics

*Bridge:* by the author's order the bridge to Einstein's equations is not drawn here (d1); it stands in Document 7 (with the conservation laws' definition on both sides, his time–time equation with the complete amount as its source is ours, in every still arrangement). *Extension:* Document 6's results hold for an arbitrary distribution of energy, at every place, with no place singled out. Document 6's block, as published (each premise IMPORT, the burden on it):

| Premise of general relativity | What could decide (Document 6, part 5 of each entry) |
|---|---|
| E1 the amount of the source is one number for every observer | "The redshift of light from any place of an arrangement, 1/f − 1, against the clock rate that 6.1 gives from its distribution: an observation not yet made" |
| E2 the source needs the place of every energy | the totals of the clock's curvature over regions, from the holding accelerations around each, against the amounts inside fixed by orbits at infinite distance, for an arrangement whose binding is a large share of its amount |
| E3 only a metric from field equations relates observers at different places | the ratio of the clock rates of observers on platforms against the work per unit rest amount of carrying a body between them, on their own instruments, along any path |
| E4 one causal boundary for every observer on a platform (the step that merges the observers' surfaces: Document 10, 3.2) | an observer's own reading of the amount inside a surface of equal clock rate against its area radius and the integral of f · dr between them; the largest redshift factor at which any quantum from a place is registered |
| E5 "A change of the energy travels at the speed of light" (general relativity's premise, in the page's words); E8 a clock rate against infinite distance needs an arrangement that does not change | "Whether the rate of a clock on a platform changes at the same moment as the arrangement that sets it" |
| E6 free motion needs a law of its own | the holding force on a container whose contents move or hold light, (μ_w + H/C²)·a; the turning of carriers of every speed; for R, a part of the force odd in the velocity |
| E7 the field equations set a tensor of the geometry equal to the source | "No observation is named here: the premise is a step of a derivation, and Document 1's E2 shows by mathematics that the step needs it." |

**Premises this row rests on:** A3 (AXIOM); H-P and R (HINT); the observation at infinite distance (OBSERVED); L10 and special relativity at a place (as the page labels them); the named hypotheses of D0-S and D0-K (mathematics outside the library). **Law list:** none new. **Unreviewed laws and imports added:** none.

## Secondary documents

The dimensions sketch; the functions page's F6 rows; the three older pages (stay); `GR\doc6\derive\` with its checks; Document 9 (worked examples), Document 10 (the causal boundary), Document 5 (at a moment), each its own row; the second paper (history).

## For Codex

None: general relativity (the brief: Claude only). For the controlling session to weigh: c2 is pure mathematics, the kind the division gave Codex on 4 December (28 lemmas, FOR_CHRIS Part 9.5); Codex is out until 10 December (Part 11.6).

## For the controlling session

1. Holders: CU1's NU-1, NU-4, NU-5 and CO3's law at every moment and its restatement are this row's (Document 6's next edition); STUB-AT-ONCE-5 this row or Document 5. `gr-definition`, `gr-benchmark`, `cosmology-list` and `cosmo-unregistered-amounts` cite them.
2. `plan\DOCUMENTS.json` (this id): "next_step: none in this pipeline" and its "not_yet_understood" list predate CU1 and CO3, which now give this row derivation tasks. For the plan programs' source.

## For the author

**No new question.** Already with you, cited: the reframed titles; B2 (SA-4's general form; the axioms' changes 1 to 3); D-H2 (your question 7); the older pages (MOVED-AUDIT). NU-1 is not asked: your words decide the method (msg_1228, msg_1229, msg_1244), and the task is the mathematics'. Searched: `f dot dr|point masses|clusted|rulers` in `GR-Dec 3\chris_words\` (msg_1228, msg_1229, msg_1244); `don't even compare` (msg_1190); `manuscript in the works` (msg_1227). Catalog: searched "which lengths the rulers of observers on platforms read between places for an arrangement that is not round"; nearest: SETTLED:the-rulers-it-s-just-f (THEORY_COMMON 2a), MSG:1244, MSG:1228: the settled method, applied. Searched "a body that turns, steady currents, a term joining the time and a place"; nearest: DER:doc11/FIELD_EQUATIONS_COMPARED NU-4, DER:doc6/PATHS_DERIVATION: no closure.

**Weaker or narrower than a source:** the working title is narrower than two readings of the old one (F.2), each the reading the carrier holds; told above. No result is weaker.
