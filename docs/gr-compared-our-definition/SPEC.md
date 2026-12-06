# SPEC · `gr-compared-our-definition` · Einstein's field equations beside ours, with the conservation laws' definition of conservation on both sides

**State:** DONE, Sunday 6 December 2026, written 00:35 to 00:39 PST (by `date`; reading from 00:13); `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read; GR_PROMPT.md read. Template T0, short form for a row whose carriers are PUBLISHED: it derives nothing, restates no result, and names what remains, with its holder. Lists: (a) 0 of its own (the next-release items of Documents 7 and 8 have one holder, `gr-compared-einsteins-definition` a1 and a2, cited here); (b) 0; (c) 4; (d) 1. No new question for the author. Only this file written; no published page touched; no build, no `lake`.

**Sources:** as `docs\gr-compared-einsteins-definition\SPEC.md` (same reading, same date), and for this row: Document 7's (2), (4), (5), its E2 and E3, 7.3 items 1 and 2; Document 8's (1) and (3), its E1 to E3, B.2; Document 3, 3.5 (iv); Document 10, 3.2 (the merge); `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Part 9.1 item 2; the author's msg_1286, msg_1287, msg_1326 at their files.

---

## Part F · functional (not load bearing)

**F.1 The carriers, as published:** Document 7 and Document 8 (both v2.24.0, 5 December 2026, DOI 10.5281/zenodo.24867153; concept DOI 10.5281/zenodo.24426897), with the main page's claims 6 and 7 (text in force v2.26.0, DOI 10.5281/zenodo.24886807 from the HANDOFF entry of that release). In part: Document 3, 3.5 (iv) (v2.23.0, 10.5281/zenodo.24834986; lines v2.24.0), every still solution of his equation for empty space gives each observer on a platform 𝓜/f around the whole source; Document 10, 3.2 (v2.24.0), the merge of the observers' surfaces. The index puts the two pages under `gr-compared-einsteins-definition` and names them here.

**F.2 The row's title against what is published.** The index text: "Einstein's field equations beside ours, with the conservation laws' definition of conservation and its test on both sides: Einstein's time–time equation, with the complete amount of energy as its source, is ours, and Schwarzschild's solution is ours."
- *Wider in two readings:* (i) no class is named; the time–time equation "is ours, exactly, in every still arrangement" (Document 7, (2): axiom A3.3 for every bounded region V holds exactly when (1/4πG)∫_V (R₀₀/f) dV_h = 𝓜_inside(V) for every V, with R₀₀ the left side of his time–time equation; `conserved_iff_ricci_totals`); (ii) "Schwarzschild's solution is ours" is carried outside the content of a round body every part of which is still (Document 8, (1): "outside the body his solution is ours"); his printed solution has no inside, and the textbook's continuation of his (14) past the zero of his clock rate comes from no definition of conservation (Document 8, (3); on our side Document 6's NU-8).
- *Narrower than the carriers:* the time–place equations also agree in the class (Document 7, (2), (5)); none of Schwarzschild's printed equations a) to d), c″), (10) to (18) changes (Document 8, (1)).
- *Silent where the framing asks for a direct statement:* "Where no reduction exists (his six space–space equations come from neither definition), state that result directly." (`PHYSICS_FRAMING.md`; Document 7, (4)).
- *The author's hypothesis* (the author (4 December 2026): "It shows that the two approaches yield the same results as long as both documents use the same definition of conservation."): carried with this definition on both sides for the time–time and time–place equations and the round exterior, not for the space–space equations (Document 7, (5); Document 8, (3)); told (FOR_CHRIS Part 9.1, item 2).

**Working title** (to the author with the reframed titles): **Einstein's field equations beside ours, with the conservation laws' definition of conservation on both sides:** in every still arrangement his time–time equation with the complete amount of energy as its source is ours and his time–place equations agree with ours; outside the content of a round body every part of which is still, none of Schwarzschild's equations changes and his solution is ours; his six space–space equations come from neither definition.
*Old beside new; told (PHYSICS_RULES item 9):* narrower than the two readings of (i) and (ii), each the reading its carrier holds; adds the time–place agreement and the space–space difference, each with its carrier. No result is weaker.

**F.3 What the row builds.** It puts the conservation laws' definition (A3.3: each observer's law holds the amount that observer reads) into Einstein's and Schwarzschild's derivations and states, component by component, what agrees and what does not, with the class of each. What changes in Schwarzschild's solution is what α is taken to say: the observer on a platform at R holds 𝓜/f(R), has its own length α/f(R), and its own surface R = α/f(R_P); R = α is A's own surface (Document 8, (1)). Agreement is reported as a bridge, never as a result: "Where the two agree, that confirms neither." (Documents 7, 8).

**F.4 Pictures:** the pages'; none new.

---

## Part T · technical (load bearing)

**T.1 The points, each with its carrier.**
- **(1)** Every still arrangement: A3.3 on every bounded region ⟺ (1/4πG)∫_V (R₀₀/f) dV_h = 𝓜_inside(V) for every V (`conserved_iff_ricci_totals`, PROVED); his printed source in that place, ½κC²f²(ε + tr_h S), is that term exactly when (λ_E/C²)∫_V f(ε + tr_h S) dV_h = 𝓜_inside(V) on every region, which his printed lines do not state (Document 7, (2)); the time–place equations agree in the class.
- **(2)** His six space–space equations come from neither definition: for every still metric there are sources that pass his test, meet his time–time and time–place equations and fail exactly the six, along every own direction (Document 7, (4); `still_source_fails_only_space_space`); inside every round body every part of which is still, his equation along the force and ours differ by exactly κr²T^r_r.
- **(3)** Round, every part still, outside the content, f → 1 at infinite distance: with A3.3 none of his equations changes; his c) is Δ_h f = 0, the conservation laws' condition for a region that holds no energy; his c″) with d) is law (T) on every ball, with α = 2G𝓜/C² = L, read in the observers' units as g·R² = G𝓜/f(R); his a) and b), with d) and his condition at infinity, give the bridge's rulers, Y = f (Document 8, (1); `Instances/Schwarzschild.lean`, instance form, REV-15, the two forms at every place REV-16).
- **(4)** For every still solution of his equation for empty space around a source of bounded extent, read with its own clock: each observer on a platform holds 𝓜/f around the whole source (Document 3, 3.5 (iv); derived and checked for every closed surface; in Lean for boxes).

**T.2 What remains** (from the pages' own lists; each with its holder).
1. **Document 7, 7.3 item 1:** his placed stresses against our potential energies, on a solution of his for a given arrangement: it decides whether his printed source is the complete amount there. The identity of 3.3 (ii) states the condition exactly; it needs the values of the potential-energy entries of N bodies (Document 6, NU-10) and a solution of his for the arrangement. Holder: this row.
2. **Document 7, 7.3 item 2:** the amount inside each ball inside a round body: the share of a grouping's potential energy that the curvature reads inside a ball. Holder: this row (with Document 6's NU-3, held in `gr-field-equations`).
3. **Document 8, 7.3 item 1:** the inside against a printed inside solution: none is in the exhibits; an exhibit of a printed inside solution (a source task, comparison side, IMPORT) and NU-10's values. Holder: this row.
4. **Document 8, B.2, "The imports of the general files":** the instance theorems name `Setting`, which the general files take from `Proofs/HiddenStaticConstant/`; `DoesNotImply.lean` imports `GRConservation.lean`; "the author's decision, or a general file that holds Setting". LO-17 stopped on exactly this (the pages link `Setting` at its present file); with D-H2 (his question 7).
5. **Cited, held elsewhere:** GO-3, Document 3's 3.5 (iv) for every closed surface (`gr-definition` c1; Document 8, 7.3, 3); places where no observer can be on a platform (Document 6, NU-8; Document 8, 7.3 item 2): `gr-field-equations`; change in time and steady motion, where the agreement of (1) is not yet stated (Document 7, 7.3 item 4): `gr-field-equations` (CO3, CU1's NU-4); the rulers of an arrangement that is not round: `gr-field-equations` (CU1); the round-class statements of Document 7 and N-1: `gr-compared-einsteins-definition` (c4, c5); on whose clock the NICER repository's value of the Sun's G𝓜/C² was read (Document 8, 7.3 item 4; no result rests on it): `gr-benchmark`.

**T.3 The Lean against the gate:** as `gr-compared-einsteins-definition` T.3 (the same files: `Proofs/General/FieldEquationsCompared.lean`, StillSolutions, the two instance files; all public with physics proofs). G8 for this row: N = 0, S = 0, W = 0, T = 0. Worked example: Document 8's W = 1, listed for his yes by name (FOR_CHRIS Part 9.2, item 1).

---

## The four lists

**(a) Solvable now:** 0 of its own. For Documents 7 and 8, the next-release items (the words "Lean proof built, not yet public", the review states, the reframed titles) are held once, in `gr-compared-einsteins-definition` a1 and a2.

**(b) Not solvable without a hint:** 0.

**(c) The Lean to write, in order:**
- c1 **The stresses against the potential energies** (T.2.1). Not freezable: a derivation first, on a named solution of his and NU-10's values.
- c2 **The amount inside each ball inside a round body** (T.2.2). Not freezable: a derivation first.
- c3 **The inside against a printed inside solution** (T.2.3). Not freezable: the exhibit first (source), then the derivation.
- c4 **A general file that holds `Setting`** (T.2.4): a move, no new statement and no published name changed (LEAN-W3 item 4's condition). Waits on LO-17's block and on D-H2.

**(d) Set aside by the author's word:**
- d1 The comparison only after our derivation is finished (msg_1190: "We can ONLY compare after we finish."): kept; this row adds nothing to Document 6.

---

## What exists and what must change (PORT)

Documents 7 and 8 carried unchanged; the exhibits (Document 2, Appendix D; Document 7, Appendix D; Document 8's printed lines), comparison side, IMPORT; the second paper's "The Full Schwarzschild Derivation" and its reconciliation: history, never a source of a result. Working files: `GR\doc11\derive\FIELD_EQUATIONS_COMPARED.md`, `GR\doc12\derive\SCHWARZSCHILD_COMPARED.md`, with their checks.

## Exactly where this goes against established physics

*Bridge (`PHYSICS_FRAMING.md`).* With the conservation laws' definition on both sides: his time–time equation with the complete amount as its source is ours, in every still arrangement (Document 7, (2)); his time–place equations agree in the class; outside a round still amount his solution is ours, with every observer holding 𝓜/f (Document 8, (1); Document 3, 3.5 (iv)). *Extension:* ours holds for every still arrangement with each observer's own reading, and what α says changes: each observer's own length α/f(R) and own surface. *No reduction:* his six space–space equations come from neither definition; inside a round still body his equation along the force and ours differ by exactly κr²T^r_r. "Where the two agree, that confirms neither."

| Premise of general relativity (IMPORT) | Where it stops holding, as published | What could decide |
|---|---|---|
| The source puts every energy at a place, its stresses added, ε + tr_h S (Document 7, E2) | ours is a condition on totals of the complete amount per region; his printed source is that term exactly when (λ_E/C²)∫_V f(ε + tr_h S) dV_h = 𝓜_inside(V) on every region, which his lines do not state | for the total, the time–time curvature added over regions around a body whose binding is a large share of its amount, against the amount fixed by orbits; "For the placement itself, no observation is named yet" (the computation: T.2.1) |
| The field equations set a tensor of the geometry equal to the source (Document 7, E3; Einstein, 1916, p. 808: "Es muß zugegeben werden, daß diese Einführung des Energietensors der Materie durch das Relativitätspostulat allein nicht gerechtfertigt wird") | his six space–space equations come from neither definition | Document 7, E3, 5: inside a round body under pressure, every part still, between neighbouring surfaces of equal clock rate, their own distance along the force, their area radii r and the holding acceleration g: ours Y² + 2rgY/C² = 1, his 1 + κr²T^r_r; "The share to resolve is 8πG·r²T^r_r/C⁴. No such reading is on file." |
| One causal boundary for every observer on a platform, R = α (Document 8, E2) | each observer has its own surface, R = α/f(R_P); the surfaces are one exactly where the integral of f · dr between the observers is zero (Document 10, 3.2) | Document 6, E4, part 5: an observer's own reading of the amount inside a sphere against its area radius and the integral of f · dr between them. No such reading on file |
| One description laid over places beyond the zero of his clock rate (Document 8, E3) | comes from no definition of conservation; on our side, NU-8 | "No observation is named" |
| α is the amount of the source for every observer (Document 8, E1; held in `gr-compared-einsteins-definition`) | under A3.3 the observer at R holds 𝓜/f(R) | g·R²/(G𝓜) = 1/f(R) against 1; "The share to resolve is 1 − f(R)" |

**Premises:** A3 (AXIOM); his and Schwarzschild's printed lines (IMPORT, comparison side); the readings of his constant named on the pages (P11); f → 1 at infinite distance (DEFINITION). **Law list:** none new. **Unreviewed laws and imports added:** none.

## Secondary documents

The exhibits; the two derivations with their checks; Document 10 (its own row); the second paper (history).

## For Codex

None: general relativity (the brief: Claude only).

## For the controlling session

1. One holder each: the next-release items of Documents 7 and 8 in `gr-compared-einsteins-definition`; N-1 there; GO-3 in `gr-definition`; this row holds T.2.1 to T.2.4.
2. `plan\DOCUMENTS.json` (this id): published since v2.24.0; physics proofs public. For the plan programs' source.

## For the author

**No new question.** Already with you, cited: the titles (`TITLES_FINAL_FOR_AUTHOR.html`); your hypotheses of msg_1287, tested both ways (Part 9.1 item 2); your question 7 (D-H2), which also decides where `Setting` lives. Searched: `same definition|same results|space.space|schwarzschild` in `GR-Dec 3\chris_words\` (msg_1286, msg_1287, msg_1323, msg_1324, msg_1325). Catalog: searched "his placed stresses against our potential energies on a solution of his"; nearest: DER:doc11/FIELD_EQUATIONS_COMPARED (lines 345 and 185, Document 7's own derivation stating the open condition), MSG:1208 (his list of common specific cases): no closure.

**Weaker or narrower than a source:** the working title is narrower than two readings of the old one (F.2), each the reading the carrier holds; told above. No result is weaker.
