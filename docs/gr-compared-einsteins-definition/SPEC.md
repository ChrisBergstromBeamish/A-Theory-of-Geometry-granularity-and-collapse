# SPEC · `gr-compared-einsteins-definition` · Einstein's field equations beside ours, with his definition of conservation on both sides

**State:** DONE, Sunday 6 December 2026, written 00:33 to 00:39 PST (by `date`; reading from 00:13); `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read; GR_PROMPT.md read. Template T0, short form for a row whose carriers are PUBLISHED: it derives nothing, restates no result, and names what remains, with its holder. Lists: (a) 3; (b) 0; (c) 6; (d) 1. No new question for the author. Only this file written; no published page touched; no build, no `lake`.

**Sources:** as `docs\gr-definition\SPEC.md` (same reading, same date), and for this row: Documents 7 and 8 as published (claim boxes, the blocks on established physics, B.2), Document 12's claim (iii), Document 1's E2; `plan\DOCUMENTS.json` (this id); `GR\reviews\LEAN-OPEN.md` (N-1); `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Part 9.1 items 2 and 6, Part 9.2, Part 9.6 item 4; `GR\TITLES_FINAL_FOR_AUTHOR.html` (Documents 7, 8); the public `Proofs/Instances/FieldEquationsCompared.lean` (its docstring); the author's msg_1286, msg_1287, msg_1323 to msg_1326 at their files.

---

## Part F · functional (not load bearing)

**F.1 The carriers, as published** (site `RELEASE.md`; concept DOI 10.5281/zenodo.24426897).

| Carrier | Published | DOI |
|---|---|---|
| Document 7, Einstein's Field Equations Beside Ours, with One Definition of Conservation on Both Sides: With Ours, His Time–Time Equation with the Complete Amount as Its Source Is Ours; With His, Not Even His Equation for Empty Space Has a Solution | v2.24.0, 5 December 2026 | 10.5281/zenodo.24867153 |
| Document 8, Schwarzschild's Solution Beside Ours, with One Definition of Conservation on Both Sides: With Ours, None of His Equations Changes and His Solution Is Ours; With Einstein's One Fixed Number, His Equations Have No Solution for Any Rulers | v2.24.0 | 10.5281/zenodo.24867153 |
| The main page, claims 6 and 7 | v2.24.0; text in force v2.26.0 | 10.5281/zenodo.24886807 (HANDOFF, the release entry) |
| In part: Document 1 (his test gives no field equation: E2), Document 12 claim (iii) (the observation that decides), each its own row | v2.20.0; v2.24.0 | 10.5281/zenodo.24798237; 10.5281/zenodo.24867153 |

The two pages serve this row and `gr-compared-our-definition`; the index puts them under this row and names them for both.

**F.2 The row's title against what is published.** The index text: "Einstein's field equations beside ours, with Einstein's definition of conservation and his test on both sides: not even his equation for empty space has a solution around a nonzero amount of energy, and his test alone gives no field equation at all."
- *Narrower than the carrier:* Document 7 carries the stronger component: "not even his time–time equation for empty space holds around a nonzero amount, for every arrangement of arbitrary shape and every rulers" (its (3); Lean `fixed_number_excludes_empty_time_time`, and asked only on closed surfaces S₁ and S₂ of equal clock rate around the same content, `fixed_number_on_clock_surfaces_excludes_empty_time_time`, with the divergence theorem on the shell a named hypothesis). For the round class Document 8 gives it with R₀₀ = C²f²L²/(4s⁴) ≠ 0 and the clock step kept, for every rulers Y > 0.
- *Wider in one reading:* no class is named; the carriers give it in every still arrangement (Document 7's class; Document 8's round still class). It is that class's own hypothesis, not a condition added to the result.
- *Exact:* "with Einstein's definition ... on both sides" means: his one fixed number in every observer's law in the place of 𝓜/f (with the clock step kept), and his test as the statement of conservation. "His test alone gives no field equation at all": Document 7, (3), with Document 1 (`gr_test_passes_every_metric`; `conservation_and_bianchi_do_not_give_einstein`, `fails_every_kappa_lambda`).
- *The author's outline* (msg_1326, item 3) says "The equivalence of the General relativity Field equations when both use Einstein's definition and test". The mathematics gives the reverse for his definition; this reads against his words and is on file as told (FOR_CHRIS Part 9.1, item 6), with his yes of the same morning to Document 7's title (msg_1325). Not asked again.

**Working title** (to the author with the reframed titles; for the pages `TITLES_FINAL_FOR_AUTHOR.html` proposes "... With His One Fixed Number, It Has No Empty-Space Solution Around Any Nonzero Amount" and "... No Rulers Give a Solution Around Any Nonzero Amount", the frame's place his choice): **Einstein's field equations beside ours, with his definition of conservation on both sides:** with his one fixed number in every observer's law, not even his time–time equation for empty space has a solution around any nonzero amount of energy, in every still arrangement and for any rulers; and his test alone gives no field equation at all.
*Old beside new; told (PHYSICS_RULES item 9):* stronger in the component (time–time alone), with its carrier; the class is named, so the reading "every arrangement, changing ones included" is no longer offered; that reading had no carrier. No result is weaker.

**F.3 What the row builds.** It puts Einstein's definition of conservation into both derivations and states what comes out, directly: with his number in every law, his equation for empty space has no solution around a nonzero amount; with his test as the statement, no field equation follows. The difference is in the definition of conservation, not in the equations' mathematics (Documents 7, 8: "Where his equation fails, what fails is his definition of conservation."; "The conflict is in the definition of conservation, not in Schwarzschild's equations."). Points: (1) Document 7 (3); (2) Document 8 (2); (3) the author's hypotheses of msg_1287 tested in this direction: not carried (Document 7 (5); Document 8 (3)).

**F.4 Pictures:** the pages'; none new.

---

## Part T · technical (load bearing)

**T.1 The points, each with its carrier.**
- **(1) Every still arrangement** (f > 0, h with three continuous derivatives, nothing changing in time, no term joining the time and a place): with 𝓜 in every observer's law in the place of 𝓜/f, on every connected region free of content where his equation and the fixed-number law hold, the clock rate is constant and no closed surface encloses an amount (`fixed_number_excludes_empty_time_time`); asked only of the observers on closed surfaces S₁ and S₂ of equal clock rate around the same content, the same (`fixed_number_on_clock_surfaces_excludes_empty_time_time`, F7.5S; the divergence theorem on the shell a named hypothesis). Reviewed: REV-14, REV-15, corrections applied.
- **(2) Round, every part still, outside the content:** s²·Y·f′ = (L/2)·f for every rulers Y > 0; "the totals through every sphere read 𝓜·f(s), and the amount is not conserved at any finite area radius"; R₀₀ = C²f²L²/(4s⁴) ≠ 0, so his c) holds only where 𝓜 = 0 (`Instances/Schwarzschild.lean`, an instance of G-FN). "His test alone fixes no clock rate."
- **(3) His test alone:** every metric of its class passes it (`gr_test_passes_every_metric`); with the Bianchi identity it gives his equations for no κ and no Λ (`conservation_and_bianchi_do_not_give_einstein`, `fails_every_kappa_lambda`); our derivation with it as the statement gives no field equation (Document 7, (3)).

**T.2 What remains** (from the pages' own lists; each with its holder).
1. **N-1** (LEAN-OPEN §2; Document 3, 3.5 (vi) 5; the rest of Document 1's "the comparison, to come"): which clocks and rulers his equations for empty space leave, for N bodies in any arrangement, against those the conservation laws give: "everything the totals leave". A derivation first. Holder: this row.
2. **Document 7, 7.3 item 5; Document 8, 7.3 item 6:** which rulers our derivation gives under the fixed number ("the bridge's rulers derived with the fixed number in every observer's law"). No result needs it (F7.5 holds for every rulers; Document 8: "nothing needed for the results").
3. **F7.5S's named hypothesis:** the divergence theorem on a region bounded by curved surfaces (the library has it on boxes).
4. **The instances:** W7's Lean instance (of F7.2) is not written: the calculus of the round rulers near a place and their first derivatives (`round_radial_identity`, named only in the docstring of the public `Proofs/Instances/FieldEquationsCompared.lean`), with which `einstein_along_direction` gives W7; no Lean instance of F7.5S.
5. **Document 7's statements of the round class** (3.1 (iv), 3.4 (iii) to (v), 3.5 (iii), (v)), flagged where they stand; the general statements over them are not yet written (FOR_CHRIS Part 9.6, item 4).
6. **Cited, held elsewhere:** the rulers of an arrangement that is not round, change in time and steady motion, existence of a positive clock rate (Document 7, 7.3 items 3, 4, 6): `gr-field-equations` (CU1, CO3, NU-7); his t^λ_σ on a solution through a change: `gr-definition` (Document 3, 3.5 (vi) 2).

**T.3 The Lean against the gate.** `Proofs/General/FieldEquationsCompared.lean` GENERAL by its brief ("General statements only in Proofs/General"), reviewed REV-14 and REV-15; Curvature, DoesNotImply, FieldEquations, Members GENERAL; `Proofs/Instances/FieldEquationsCompared.lean` and `Proofs/Instances/Schwarzschild.lean` in instance form ("every theorem in it applies a general theorem to the case's data"), reviewed REV-15 (two forms at every place: REV-16). All public at `gr-site-v2.24.0` and after, with physics proofs (`physics-proofs`, `Proofs/General/FieldEquationsCompared.md`, `Proofs/Instances/*.md`). Links into older files: Document 7 into `ConservationDoesNotImplyEinstein.lean` 16 (the curvature's definitions; LO-17 stopped, D-H2). Worked examples (Document 7's round exterior; Document 8's W = 1) went in on msg_1284 and are listed for his yes by name (FOR_CHRIS Part 9.2, item 1). G8 for this row: N = 0, S = 0, W = 0, T = 0.

---

## The four lists

**(a) Solvable now** (next release; every result at full strength):
- a1 **"Lean proof built, not yet public"** (Document 7: 65 places, Document 8: 61, by `RELEASE-PREP-V2240_HANDBACK.md` D2) and Document 7's B.2 row "the push of Proofs/General/FieldEquationsCompared.lean to the public repository": that file and its physics proof are public. Document 8's B.2 says REV-16's corrections to the two forms are not yet applied; the staged Lean of v2.24.0 carried 22 of REV-16's 24 (`RELEASE-PREP-V2240_HANDBACK.md` D4; the items held for the author are in FOR_CHRIS Part 9.3 and Part 10, item 4): read each state again, from the reviews (D4).
- a2 **The reframed titles** of Documents 7 and 8 (`TITLES_FINAL_FOR_AUTHOR.html`; where the frame stands is his choice) and this row's index text, together.
- a3 **Freeze c2's statement** (W7 is derived and independently checked; no general statement is missing for it).

**(b) Not solvable without a hint:** 0.

**(c) The Lean to write, in order:**
- c1 **The divergence theorem** for a bounded region with a continuously differentiable boundary: pure mathematics; frozen as such; it discharges F7.5S's named hypothesis and serves `gr-definition` c1 (GO-3).
- c2 **W7's instance** in `Proofs/Instances/FieldEquationsCompared.lean`. *Inputs:* the round rulers near a place (the case's data, a worked example). *Output:* W7. *Pseudo code:* the Christoffel symbols of the round rulers and their first derivatives (calculus); call `einstein_along_direction`; no gap. *Test:* possible; the file imports general files only and its docstring begins "Instance of". *Freeze:* now.
- c3 **F7.5S's instance:** after c1.
- c4 **General statements over Document 7's round-class statements.** Not freezable: derivations first.
- c5 **N-1.** Not freezable: a derivation first.
- c6 **The rulers under the fixed number.** Not freezable; no result waits on it.

**(d) Set aside by the author's word:**
- d1 The comparison is made only after our derivation is finished: the author (3 December 2026): "We can ONLY compare after we finish." (msg_1190). Kept: this row cites Document 6 and adds nothing to it.

---

## What exists and what must change (PORT)

- **Carried unchanged:** Documents 7 and 8 as published; the exhibits of Einstein's and Schwarzschild's printed lines (Document 2, Appendix D; Document 3, Appendix D; Document 7, Appendix D), the comparison side, IMPORT.
- **History:** the second paper's sections "Einstein's Derivation of General Relativity" and "The Full Schwarzschild Derivation" (HINT until derived here; never a source of a result).
- **Working files:** `GR\doc11\derive\FIELD_EQUATIONS_COMPARED.md` (Document 7) and `GR\doc12\derive\SCHWARZSCHILD_COMPARED.md` (Document 8), with their checks.
- **Rebuilt at the next release:** list (a).

## Exactly where this goes against established physics

*Bridge (`PHYSICS_FRAMING.md`).* His one fixed number is the amount in every observer's law exactly when the integral of f · dr between every two of them is zero (Document 3; `fixed_amount_conserved_iff_fdr_zero`); there it equals 𝓜/f. *The result, stated directly under its own hypotheses:* with that number in every observer's law, not even his time–time equation for empty space has a solution around any nonzero amount, in every still arrangement and for any rulers; with his test alone, no field equation. Agreement elsewhere is not a result: "Where the two agree, that confirms neither." (Documents 7, 8.)

| Premise of general relativity (IMPORT) | Where it stops holding, as published | What could decide |
|---|---|---|
| The amount of the source is one number for every observer, his α (Document 7, E1; Document 8, E1) | in every observer's law it leaves no still empty-space solution around a nonzero amount; it is the amount only where the integral of f · dr between the observers is zero | Document 7, E1, 5: on a platform outside a round amount every part of which is still, the holding acceleration g, the area radius r from its own area, f from the redshift to infinite distance, 𝓜 from orbits: ours f·g·r² = G𝓜, the fixed number g·r² = G𝓜, "The share to resolve is 1 − f. This tests his object (2), not his solutions, whose observers hold 𝓜/f. No such reading is on file." On file, Document 12 (iii): with the clock step and the free paths, Mercury's orbit and the Cassini light time together exclude the one fixed number held in every observer's law, for the rulers it covers ("at least one of the two misses it by 3591 standard uncertainties or more") |
| Conservation and the Bianchi identity give his equations (Document 1, E2) | for no κ and no Λ; what gives them is the premise that a tensor of the metric alone equals κT | the mathematics decides |
| A change acts on separated bodies only after the time light takes (Document 7, E4) | on H1 (only the bodies and light hold energy), the amount of energy is not the same at every moment after a change the earlier state does not fix, wherever it alters what the arrangement gives another body by more than one common acceleration (Theorem B; Documents 3 and 5) | Document 7, E4, 5: clocks on platforms at different distances from an amount moved at a known moment, whether each clock's rate changes at the move or after the light time. No such reading on file |

**Premises:** his printed lines (IMPORT, comparison side); A3 (AXIOM); the clock step (DERIVED); the divergence theorem on a shell (named hypothesis in F7.5S's Lean). **Law list:** none new. **Unreviewed laws and imports added:** none.

## Secondary documents

The exhibits (Appendices D of Documents 2, 3, 7); the two derivations with their checks; Document 12 (its own row); the second paper (history).

## For Codex

None: general relativity (the brief: Claude only). For the controlling session to weigh: c1 is pure mathematics, the kind the division gave Codex on 4 December (FOR_CHRIS Part 9.5); Codex is out until 10 December.

## For the controlling session

1. N-1 has one holder: this row. `gr-definition` and `gr-compared-our-definition` cite it.
2. `plan\DOCUMENTS.json` (this id) still says "built, not published", "physics_derivations: none" and "next_step: ... no T0 needed": the pages are published (v2.24.0) and their physics proofs are public. For the plan programs' source.

## For the author

**No new question.** Already with you, cited: the titles of Documents 7 and 8 (the frame's place; `TITLES_FINAL_FOR_AUTHOR.html`); your outline's "equivalence" against the result (told, FOR_CHRIS Part 9.1 item 6); your hypotheses of msg_1287 (carried with our definition, not with yours; Part 9.1 item 2); the worked examples by name (Part 9.2 item 1). Searched: `equivalence|same definition|same results` in `GR-Dec 3\chris_words\` (msg_1286, msg_1287, msg_1323, msg_1324, msg_1325, msg_1326). Catalog: searched "which clocks and rulers Einstein's equations for empty space leave for N bodies of arbitrary shape"; nearest: `fixed_number_on_clock_surfaces_excludes_empty_time_time` (FieldEquationsCompared.lean:1071, proved), MSG:357: no closure of N-1.

**Weaker or narrower than a source:** none; the working title is stronger in its component and names the class (F.2).
