# SPEC · `gr-benchmark` · Benchmarking: a sample calculation for NICER

**State:** DONE, Sunday 6 December 2026, written 00:36 to 00:39 PST (by `date`; reading from 00:13); `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read; GR_PROMPT.md read. Template T0, short form for a row whose carriers are PUBLISHED; its form is a link line, by the author's word (d1). It derives nothing, restates no result, and names what remains, with its holder. Lists: (a) 6; (b) 0; (c) 0; (d) 1. No new question for the author. Only this file written; no published page touched; no build, no `lake`.

**Sources:** as `docs\gr-definition\SPEC.md` (same reading, same date), and for this row: the published page How We Made the NICER Calculation Faster (whole, as text); the main page's project card; Document 9 (claim, the block on established physics, 7.3, B.2); Document 12's claim; `validation/high-redshift-observations.md`; `plan\DOCUMENTS.json` (this id); the public `Proofs/General/Clock.lean` (line 622) and `Proofs/General/PathConstant.lean`, the physics-proofs clone; the author's msg_1258 and msg_1326 at their files. The repository's own files were not opened (the page quotes them at commit 3f5dc29).

---

## Part F · functional (not load bearing)

**F.1 The carriers, as published** (site `RELEASE.md`; concept DOI 10.5281/zenodo.24426897).

| Carrier | Published | DOI |
|---|---|---|
| How We Made the NICER Calculation Faster | v2.23.0, 4 December 2026; unchanged since | 10.5281/zenodo.24834986 |
| The repository `fast-nicer-pulse-profile-modeling`, at commit 3f5dc29 (27 November 2026): code, not Lean; "This project is not endorsed by NASA." | — | — |
| The main page's project card | v2.23.0; text in force v2.26.0 | 10.5281/zenodo.24886807 (HANDOFF, the release entry) |
| In part, each its own row: Document 9, The Conservation Laws Give the Clock Rate, the Rulers and the Light Paths of a Round Star That Does Not Turn ("The physics of the NICER calculation"); Document 12 (the NICER stars PSR J0030+0451 and PSR J0740+6620 among its nine systems) | v2.24.0 | 10.5281/zenodo.24867153 |
| Data: `validation/high-redshift-observations.md` (from Section 19 of the second paper, version 1.0.0, word for word, as its first line says) | among the files frozen in v2.26.0 | 10.5281/zenodo.24886807 |

**F.2 The row's title against what is published.** The index text: "Benchmarking. The field equations of item 2, used in a sample calculation for NICER: how we made the NICER calculation faster, and the repository. This project is not endorsed by NASA." (the author's outline, msg_1326: "5. Benchmarking: The field equations in (2) were used in a sample Nicely NASA calculation (just link to the GitHub page).").
- *Carried:* "Every formula of gravity that the calculation uses for a round star that does not turn, read by the observer at infinite distance, is a worked example of a general result derived from the conservation laws, and the constant of a light path, which the calculation's repository took as a premise, is one of them." (Document 9; its new general result GO-1, `Proofs/General/PathConstant.lean`).
- *Wider in two readings:* (i) that the whole calculation is item 2's: the example's star turns ("turning 314 times a second", the page) and is flattened ("the star's flattened shape, the example's own formula"); a star that turns or is flattened is outside Document 9 (its 7.3 item 7: Document 6's NU-1, NU-4, NU-5); (ii) that the speed comes from the field equations: the page says "the speed comes from the change of variable, and from one table serving every star" and "The result is a method of calculation."; the author, 4 December 2026 (msg_1258, HINT): "most of the improvements were not directly a result of the easier to solve field equations."

**Working title** (to the author with the reframed titles): **Benchmarking. A sample calculation for NICER:** every formula of gravity it uses for a round star that does not turn is a worked example of the field equations of item 2 (Document 9); compiled, its method of calculation is "116 to 131 times faster than X-PSI at X-PSI's shipped settings, on one processor core of the same laptop" (the page); the speed comes from the method, not from the field equations. This project is not endorsed by NASA.
*Old beside new; told (PHYSICS_RULES item 9):* narrower than the two readings (i) and (ii), each the reading the carriers hold; adds Document 9's statement and the page's measured speed, each quoted from its carrier. No result is weaker.

**F.3 What the row builds.** A link line: the page and the repository, showing a method of calculation that reduces the compute of the NICER pulse-profile likelihood, with each optimization, why it gives the right answer, and the commands to check it. "Agreement with X-PSI is not a result about physics." (the page). Its physics is Document 9's.

**F.4 Pictures:** none (the page's own).

---

## Part T · technical (load bearing)

**T.1 What the carriers state** (quoted; nothing restated).
- The measurement (the page, rows of the repository's CLAIMS.md, 23 November 2026): "Speed: compiled, ours is 116 to 131 times faster than X-PSI at X-PSI's shipped settings, on one processor core of the same laptop, on mains power. At our coarser setting it is 163 to 184 times faster. In Python it is 17 times faster." "Accuracy: at its shipped settings X-PSI's likelihood is up to 0.455 from the converged value. Ours is up to 0.011 from it, about 41 times closer." The estimate "about 190 to 220 times faster" is labelled there "only an estimate, not a measurement". Carried at every digit the page prints; nothing recomputed here.
- The physics (Document 9): with the turns about the centre, b = s·sin α/f is the same at every point of every ray (GO-1, PROVED, REV-14 and REV-15; public with its physics proof `PathConstant.md`); outside the content f² = 1 − L/s, the rulers ds/f along the force and s·dψ across it, and the two path integrals, are the repository's P1, P2 and its integrals; the observer at a finite distance D read as A "is one the proof gate never passes; the general results give that observer's readings exactly", and no result rests on it.
- The superposition the page names (1 − f = Σ_j u_j on the arrangement's own rulers): "The NICER calculation does not use it, and no speed-up from it is claimed or measured." Its Lean: `superposition_and_point_amount` (`Proofs/General/Clock.lean`:622, public, reviewed; the kernel representation `hrep` a named hypothesis).

**T.2 What remains** (each with its holder).
1. **The star that turns and is flattened:** Document 6's NU-1 (by the author's method), NU-4 and NU-5. Derivations; holder `gr-field-equations` (CU1). Until then the calculation's flattened, turning star enters through the example's own formulas, and the page says so.
2. **The repository's observer at D read as A** (Document 9, P-D: "the repository's statement of its observer (the author's)") and **on whose clock the Sun's G𝓜 was read** (Document 9, 7.3 item 8; Document 8, 7.3 item 4: "the source of each value, with the clock it was read on"). The physics is decided by the general results (Document 9 gives the readings at D exactly); what remains is the repository's own statement and the source of its value.
3. **Document 9's own open items** (its row, `gr-doc9-round-star`): the seventh instance theorem's review (`roundStar_own_lengths_along_path`), the rulers inside in Lean, the further instances.
4. **The uniqueness and existence of the clock rate** the superposition paragraph leaves out: `gr-field-equations` c1 and c3.

**T.3 The Lean against the gate.** No Lean of its own (the repository is code). The page links `General/Clock.lean` once. Document 9's: `PathConstant.lean` GENERAL (REV-14, REV-15); `Instances/RoundStar.lean` in instance form (six theorems reviewed by REV-15, the seventh under review). G8 for this row: N = 0, S = 0, W = 0, T = 0.

---

## The four lists

**(a) Solvable now** (for the page's next release; every result at full strength):
- a1 **The light-path sentence.** The page: "the step from those paths to this constant, for a round star that does not spin, is not yet written out". Document 9 writes it (GO-1, public with its physics proof): the page cites it. This is the item the v2.24.0 run named for "the NICER page's sentence on the light paths, once Document 7 carries it" (Document 9's working folder is `doc7`).
- a2 **The clock rate, the rulers and light's speed** are cited on the page as "labelled DERIVED in the author's second paper (... draft v0.46)". The second paper is HINT until derived here (THEORY_COMMON 2a); Document 9 derives them for a round still star as worked examples of Document 6: the page cites Document 9.
- a3 **The superposition paragraph:** "Lean statement to come: Lean proof to come: General/Clock.lean" now has its Lean, `superposition_and_point_amount`, with `hrep` named; the uniqueness and existence stay to come (T.2.4).
- a4 **The source of the repository's value of the Sun's G𝓜, with the clock it was read on:** read in the repository at commit 3f5dc29 and at the source it cites (a source task, Claude).
- a5 **The validation file's framing** (line 7: "by Section 4 the conservation derivation gives the same figure", the second paper v1.0.0's words): agreement is never a result (PHYSICS_RULES item 8); its framing goes with Document 12 (`plan\DOCUMENTS.json`, this id), to be placed with that row.
- a6 **This row's index text** (F.2), with the reframed titles, for his review.

**(b) Not solvable without a hint:** 0. T.2.2 is decided as physics by Document 9; the repository's wording is listed for the controlling session.

**(c) The Lean to write:** 0 of its own (T.2.1 and T.2.4 are `gr-field-equations`' cards; T.2.3 is `gr-doc9-round-star`'s).

**(d) Set aside by the author's word:**
- d1 The template form for this row: a link line. The author (4 December 2026): "Benchmarking: The field equations in (2) were used in a sample Nicely NASA calculation (just link to the GitHub page)." (msg_1326).

---

## What exists and what must change (PORT)

The page and the repository carried unchanged; the main page's card; the second paper's Part II (NICER data and results): history, never a source of a result; the validation file (data, its framing with Document 12). Rebuilt at the page's next release: list (a).

## Exactly where this goes against established physics

*Bridge (the page):* "For a round star that does not spin, the repository's starting points give the light paths X-PSI uses." *Extension:* the general results give the readings of the observer at a finite distance exactly (Document 9), and the paths and the constant b follow from the conservation laws (GO-1) rather than from a postulate. Agreement with X-PSI decides nothing.

| Premise of general relativity (IMPORT) | Where it stops holding, as published | What could decide |
|---|---|---|
| The paths, and the constant of a path b, as a postulate (Document 9, E2; the repository's P4, "labelled IMPORT there") | the paths are a theorem from the conservation laws with special relativity at a place, L10 and the hint R (Document 6, 3.5 (ii)); b is a worked example of GO-1 | Document 9: "For the light of the NICER calculation, the paths outside a round still star are the same functions in both descriptions, so the pulse profile cannot decide"; Document 6, E6, part 5, for the paths in general |
| One constant, fixed at infinite distance, as the amount for every observer (Document 9, E1) | not the amount in the law of an observer whose clock rate is not 1 (Documents 2, 3) | on file, Document 12 (iii): with the clock step and the free paths, Mercury's orbit and the Cassini light time together exclude the one fixed number held in every observer's law, for the rulers it covers |
| A turning star's clocks and rulers outside it are those of a still star, with the spot's motion added (the practice the example's formulas follow; not a printed line of Einstein's) | not derived on our side (Document 6, NU-4): nothing is stated about where it stops | none named |

**Premises:** the page's and the repository's (each labelled there); Document 9's (HINT R; special relativity at a place; L10; f → 1 at infinite distance). **Law list:** none new. **Unreviewed laws and imports added:** none.

## Secondary documents

The repository (README, CLAIMS.md, DERIVATION.md at 3f5dc29); the validation file; Documents 9 and 12 (their own rows); the second paper, Part II (history).

## For Codex

None (the brief: Claude only).

## For the controlling session

1. Document 9's P-D and its 7.3 item 8 name the author for the repository's statement of its observer and the source of its G𝓜; neither is on his lists (`04_QUESTIONS_FOR_CHRIS.md`, FOR_CHRIS, QVET: searched `observer at D|on whose clock|Sun's G`: none). As physics both are decided by the general results; whether they go on his list as repository wording is yours.
2. a5's holder: Document 12's row (`gr-doc12-real-systems`), where `plan\DOCUMENTS.json` already places the framing.

## For the author

**No new question.** Already with you: the reframed titles. Searched: `nicer|nicely|x-psi|benchmark` in `GR-Dec 3\chris_words\` (msg_1258, msg_1261, msg_1263, msg_1264, msg_1269, msg_1270, msg_1326); `telescope|detector|infinite distance` (msg_1203, msg_1261: nothing on the repository's observer). Catalog: searched "the NICER calculation's formulas are worked examples of the field equations; observer at a finite distance read as the observer at infinite distance"; nearest: DER:doc7/ROUND_STAR:P-D (`GR\doc7\derive\ROUND_STAR.md`:249), MSG:1246: P-D as Document 9 states it; no closure. Searched "on whose clock the Sun's G M was read in the NICER repository"; nearest: DER:doc7/ROUND_STAR (line 299), MSG:673: no closure.

**Weaker or narrower than a source:** the working title is narrower than two readings of the old one (F.2), each the reading the carriers hold; told above. No result is weaker.
