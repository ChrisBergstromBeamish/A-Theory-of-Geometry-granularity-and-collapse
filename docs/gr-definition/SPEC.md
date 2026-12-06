# SPEC · `gr-definition` · The definition of conservation Einstein used, where it holds, and the definition that extends it

**State:** DONE, Sunday 6 December 2026, written 00:28 to 00:39 PST (by `date`; reading from 00:13); `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0. THEORY_COMMON read; GR_PROMPT.md read (the definition used: A3.1 to A3.4; Einstein's: his test and his one fixed number; where each holds). Template T0, short form for a row whose carriers are PUBLISHED: it derives nothing, restates no result, and names what remains, with its holder. Lists: (a) 9; (b) 0; (c) 4; (d) 2. No new question for the author. Only this file written; no published page touched; no build, no `lake`.

**Sources** (the published pages read by headings, claim boxes, the blocks on established physics and the lists of what is not yet shown; about 900 kB of text): the wave file's COMMON and its sections 21:12, 21:21, 21:24, 21:38; THEORY_COMMON and its read-first list; T0; `plan\DOCUMENTS.json` (this id); `register.json`; the public copies of the main page, Documents 1, 2, 3 with its three counterexample pages, Document 5 (its stubs), the axioms page (`AXIOMS_GR_v0.4.html`) and `AI-reviews\index.html` (site clone, `RELEASE.md` v2.26.0); `reviews\AXIOMS-B2.md`; `specs\SERIES_ALIGN_6_QUEUE.md` (CO3), `_7_QUEUE.md` (AX2, CU1); `GR\reviews\LEAN-OPEN.md` (N-1 to N-4); `GR\reviews\RELEASE-PREP-V2240_HANDBACK.md` (D2, D4); `GR\TITLES_FINAL_FOR_AUTHOR.html`; `GR\FOR_CHRIS_WHEN_HE_RETURNS.md` Parts 9 to 11; `docs\hk-testing\SPEC.md` (K2), `docs\lib-axioms\SPEC.md`; the author's msg_1161, msg_1190, msg_1236, msg_1267, msg_1271, msg_1326, msg_1360 at their files; the catalog (`--entry gr-definition`, and the searches under "For the author").

---

## Part F · functional (not load bearing)

**F.1 The carriers, as published** (versions and DOIs from the site's `RELEASE.md`; the concept DOI of every version is 10.5281/zenodo.24426897).

| Carrier | First published | Text in force | DOI of that release |
|---|---|---|---|
| The main page (two addresses: `Relativity/Textbook-Solution-Does-Not-Conserve-Energy/` and `GR-conservation-law-definition/`, the same text with relative links), its claims 1, 2 and 4 and the section "Why and Where This Definition Does Not Apply" | v2.20.0 (10.5281/zenodo.24798237) | v2.26.0, 6 December 2026 | 10.5281/zenodo.24886807 (HANDOFF, the release entry of 06:01 UTC; the local clone's `RELEASE.md` predates the DOI commit) |
| Document 1, General Relativity's Definition of Conservation Is Incomplete (address kept: `..._Is_Incorrect.html`, on purpose) | v2.20.0 | v2.24.0 (lines changed); title v2.23.0 | 10.5281/zenodo.24867153 |
| Document 2, Einstein's Equations Hold the Amount of Energy as the Constant 𝓜 Where Conservation Requires the Variable 𝓜/f(r) | v2.21.0 (10.5281/zenodo.24798830) | v2.24.0 | 10.5281/zenodo.24867153 |
| Document 3, The Two Circumstances in Which Einstein's Definition of Conservation Holds, with Counterexamples 1 to 3 | v2.23.0 (10.5281/zenodo.24834986) | v2.24.0 | 10.5281/zenodo.24867153 |
| The axioms page, `AXIOMS_GR_v0.4.html`, section 1 (A3.1 to A3.4: "what we use instead") | v2.22.0 (no DOI minted: its notice to Zenodo failed) | v2.24.0 | 10.5281/zenodo.24867153 |
| In part: Document 5 (A3.4, its own row `gr-doc5-at-once`) | v2.24.0 | v2.24.0 | 10.5281/zenodo.24867153 |

The Lean: `lean-proofs`, folder `general-relativity/Proofs` (tags `gr-site-v2.23.0` to `gr-site-v2.26.0`); the physics proofs in `physics-proofs` under the same paths.

**F.2 The row's title against what is published.** The index text (`register.json`): "The definition of conservation used by Einstein, why it fails, and what we use instead." It is the author's outline, word for word in substance (msg_1326, 4 December 2026: "1. The definition of conservation used by Einstein, and why it fails. What we need to use instead."). Against the carriers:
- *Wider in one reading:* "why it fails" can be read as his definition failing wherever it is used. Document 3 derives where it holds: one fixed number is the amount in every observer's law exactly when the integral of f · dr between every two of them, the work that changes their motion included, is zero (`fixed_amount_conserved_iff_fdr_zero`, PROVED, REV-11B), and circumstance (ii) with Theorems S, B, B2 on their hypotheses.
- *Narrower in another:* the title does not say that his test cannot fail at all (`gr_test_passes_every_metric`: every metric of its class passes), which is Document 1's headline, nor that the carriers give the exact domain.
- *Framing:* "fails" is a word `PHYSICS_FRAMING.md` asks us to avoid in our own sentences (the author, 4 December 2026, msg_1360); no result changes with the wording.

**Working title** (the strongest statement the carriers hold; to the author with the reframed titles, under his word "You can just reframe then yourself. Just don't weaken the claims ... I'll review all final titles once they're all changed."): **The definition of conservation Einstein used, the two circumstances in which it holds, and the conservation laws' definition that extends it:** his test passes for every metric of its class, so it cannot tell whether the amount of energy is conserved; his one fixed number is the amount in every observer's law exactly when the integral of f · dr between every two of them is zero, and where it is not, that number does not conserve energy and each observer's own reading, 𝓜/f, does. *Subtitle (the classes):* the integral with the work that changes their motion included, in a frame of the calculation with no term joining the time and a place (Document 3, NU-1, for frames with such a term); circumstance (ii) on the hypotheses of Theorems S, B and B2 (Document 3, 3.3).
*Old beside new.* Every conclusion of the old title is kept and stated directly (the fixed number does not conserve energy where the integral is not zero: `conservedOn_fixed_iff`, `static_conserved_only_without_gravity`); every added conclusion has its carrier (Document 1; Document 3; `conservedOn_iff_law_holds_amountRead`). Nothing is narrowed.

**F.3 What the row builds.** It states the definition of conservation Einstein's derivation uses (his test and his one fixed number, from his printed lines), shows that the test passes for every metric and that the one number is the amount only in two circumstances, and states the definition every computation here uses, axiom A3, of which his number is the special case where the integral of f · dr between the observers, every one against every other, is zero. Its points, as published: (1) the test cannot tell (Document 1); (2) his derivation writes one constant, and only 𝓜/f conserves (Document 2); (3) the two circumstances, both directions, with three counterexamples (Document 3); (4) A3.1 to A3.4 (the axioms page; A3.4 carried by Document 5).

**F.4 Pictures:** those of the published pages; none new.

---

## Part T · technical (load bearing)

**T.1 The points, each with its carrier** (every Lean name PROVED and reviewed unless said; labels as the pages give them).
- **(1)** For every metric of the class (components with three continuous derivatives on an open set U, symmetric, det g ≠ 0): ∇_μ(G^μν/κ) = 0 on U (`gr_test_passes_every_metric`); the two divergence statements do not give his equations for any κ and any Λ (`conservation_and_bianchi_do_not_give_einstein`, `fails_every_kappa_lambda`). Einstein's side: IMPORT, his printed lines (Document 2, Appendix D; Document 3, Appendix D).
- **(2)** f·𝓜 = 𝓜 on any set D exactly when f = 1 at every moment and place of D (`conservedOn_fixed_iff`); with the clock step and D open, no force acts there (`static_conserved_only_without_gravity`); f·m = 𝓜 on D exactly when every law holds m = 𝓜/f (`conservedOn_iff_law_holds_amountRead`).
- **(3)** One fixed number is the amount in every observer's law exactly when I(O, O′) = W/C² − ln(γ′/γ) = 0 between every two (`fixed_amount_conserved_iff_fdr_zero`, `conservedAmong_fixed_iff`); circumstance (ii): Theorem S (logic only), Theorem B (`delayed_law_breaks_energy`, on H1 and the condition "by more than one common acceleration"), Theorem B2 (with V0 named) (`General/AtOnce.lean`, REV-11); the counterexamples (`constant_runs_a_machine_that_creates_energy`, `fixed_number_balance_kept_iff_nothing_exchanged`); 3.5 (iv): every still solution of his equation for empty space gives each observer on a platform 𝓜/f around the whole source (derived and checked; in Lean for boxes, `still_solution_amount_over_clock`).
- **(4)** A3.1 to A3.4 (AXIOM); the clock step from A3.1 and A3.2 (`clockStep_from_conservation`; the step from A3.1 itself in `clockStep_from_closed_total`, with its hypothesis `hrest`, P6, "at the moment" STUB-AT-ONCE: AXIOMS-B2, 3.1).

**T.2 What remains, from the published lists and the files** (each with where it stands and its holder; nothing here is a verdict on a published result).
1. **The amount for every clock rate and every rulers of an arrangement that changes in time, with the law each observer writes** (Document 1, B.2; Document 2, gaps 1 and 2): SERIES_ALIGN_6 **CO3**'s first task. Holder: `gr-field-equations` (Document 6's next edition) or Document 5; cited here.
2. **The clock from the distribution of energy, and its uniqueness** (Document 1, B.2: "Lean proof to come: General/Clock.lean"; the axioms page's G3; AXIOMS-B2 change 1: "no Lean"). Holder: `gr-field-equations` (Document 6, 3.1 (vii), NU-7; LO-14).
3. **N-2** (Document 1, gap 1): whether ∇_μT^μν = 0 gives f·m = 𝓜 at every moment and place for a source given by a model of matter. A derivation first (LEAN-OPEN §2).
4. **N-3** (Document 1, gap 4): for the metric general relativity uses for N bodies, that its source inside every closed surface holds no term U_ab/C². An exact statement of that metric first (no exact N-body solution on file); comparison side.
5. **N-4**: Document 3's return (F3.4) as one Lean statement composed of F1.1, F3.1, Theorems S and B, F3.2, F3.3, with every hypothesis. Each piece is in Lean; the joined statement first.
6. **Document 3's NU-1 to NU-13 and 3.5 (vi), gaps 1 to 5**, as published (among them: his t^λ_σ on a solution through a change the earlier state does not fix; the exact work delivered at the detectors; observers in motion in a solution; what the condition region by region leaves, R_ij and the rulers, set against a solution, now in part Documents 7 and 8, the rest N-1, held in `gr-compared-einsteins-definition`).
7. **The counterexamples' section 5:** the cycle through an arrangement that changes in time (Counterexample 1); A3-M with a fixed number, UNTRACED, on which only M1 rests (Counterexample 2, Document 3 NU-6); the pure placement law (Counterexample 3, Document 3 NU-8).
8. **Document 2, gap 3** (a source task): a published English translation of the papers of 18 and 25 November 1915, read as printed, and (70a)'s coefficient in a second copy of the original page 819.
9. **AXIOMS-B2, for the axioms page this row cites:** change 4 (EP-2) decided; changes 1 to 3 not (G3: the clock of a given distribution has no Lean; SA-6 and EP-1: no Lean states light's speeds in A's units, C f/√(h(u, u)), and the published EP-1 line states them; SA-4's general form waits on B2); change 5 (A3 in one file, ALERT C1) with the author. Holder: `lib-axioms`; cited here.

**T.3 The Lean against the gate.** GENERAL: `Proofs/General/` (DoesNotImply, Circumstances, CircumstancesCounterexamples, AtOnce, Clock, Source) and ConservationGeneral, BianchiGeneral, SameClock, AnyClock (GEN-SWEEP; REV-7 to REV-11B). TEXTBOOK CASE, marked and pointing to the general case: `schwarzschild_violates_static_constant`, `schwarzschild_holding_acceleration_carries_function` (Document 2, 4.3). Links into older files, read today on the public copies (their declarations carry mixed verdicts in `GR\project\LEAN_GENERALITY_VERDICTS.md`: GENERAL CANDIDATE, NOT GENERAL, TEXTBOOK CASE, READ): Document 1, `ConservationDoesNotImplyEinstein.lean` 79, `HiddenStaticConstant/Basic.lean` 37, `GRConservationValues.lean` 26, `HiddenStaticConstant/CountFromConservation.lean` 20; Document 2, `AgreementIsNotConfirmation.lean` 42, `HiddenStaticConstant/Basic.lean` 37; Document 3, `SR/FromConservation.lean` 10, `Frames/FrameSizeND.lean` 9. LO-16 done in part, LO-17 stopped (the pages link `riemann`, `ricci`, `Setting`, `grSource` at their present files: `GR\reviews\LEAN-W3_HANDBACK.md` §4); their removal waits on D-H2. G8 for this row: N = 0, S = 0, W = 0, T = 0 (it adds no proof).

---

## The four lists

**(a) Solvable now** (every input on file; for the next release of these pages, each kept at full strength):
- a1 **Stale pointer, the comparison.** Document 1 says "the comparison, to come", "for the comparison" or "a separate piece to come" in 17 places, Document 2 in 6, the main page in 1. Documents 7 and 8 are published: each place names what now carries it for every still arrangement (Document 3, 3.5 (iv); Document 7, (2) to (4); Document 8, (1)) and what still waits (N-1, item T.2.6).
- a2 **Stale pointer, Document 5.** "proof to come with "Conservation Requires That Changes Are Instantaneous"" stands in Document 3 (5 places), Counterexample 1, Counterexample 2 and the main page (1 each). Document 5 is published: each place names it, what it carries there (Theorem A on its hypotheses; f at a moment set by the arrangement then, Corollary A3) and what still waits (the cycle through an arrangement that changes in time; the exchanges across places of different clock rate in relative motion, which need Document 6's paths at a moment).
- a3 **The clock step's Lean.** Beside `clockStep_from_conservation` for "which A3.1 and A3.2 give" (occurrences of the name in the page source: Document 1, 21; Document 2, 20; Document 3, 10; the main page, 11; the axioms page, 2; of `clockStep_from_closed_total`: Document 6, 2, the others none), cite `clockStep_from_closed_total` with its hypothesis `hrest` (P6; "at the moment" STUB-AT-ONCE), as Document 6 already does (AXIOMS-B2, 3.1 and finding 1). The sentence stays as derived.
- a4 **"Lean proof built, not yet public"** now describes public files (`RELEASE-PREP-V2240_HANDBACK.md` D2, its option (A)); Document 3's "its file is public with the next release" likewise; the review cells read from the reviews (D4; `lib-functions` K1).
- a5 **The verdict sentence** of `AI-reviews/index.html` (line 45: "This document disagrees with established physics here: . Established physics is wrong because , and this document is correct."), the author's own form of 3 December, written for the reviewer as a bridge then an extension, every conclusion kept. Holder: `hk-testing` (K2); to the author with the reframed titles.
- a6 **The axioms page's line 90:** `AXIOMS_GR_v0.1.html` line 1003, the "Line today" cell of `collapse_keeps_of_conservation`, 75 → 90 (queue L3; SERIES_ALIGN_7 AX2). Holder: `lib-axioms`.
- a7 **The reframed titles** of the main page and Documents 1, 2, 3 (`TITLES_FINAL_FOR_AUTHOR.html`), and this row's index text (F.2), together, for his review.
- a8 **The axioms page's AN-4 line** (G "Fixed by torsion-balance readings (Cavendish 1798)") against the settled value, CODATA 2022 as printed, "6.674 30(15) x 10-11 m3 kg-1 s-2" (THEORY_COMMON 2a). Holder: `lib-anchors`.
- a9 **GO-3's card frozen** (c1 below): its derivation is checked.

**(b) Not solvable without a hint:** 0. Every item of T.2 is a derivation, a source task or a Lean statement, or is already with the author (cited under "For the author").

**(c) The Lean to write, in order** (each a card; holders as said):
- c1 **GO-3 `still_amount_over_every_closed_surface`** (Document 3, 3.5 (iv), for every closed surface around the source; Lean today for boxes). *Inputs:* a still arrangement (f > 0, h with three continuous derivatives, no term joining the time and a place), a solution of his equation for empty space outside a source of bounded extent read with its own clock (IMPORT, comparison side), a closed surface around the source with the divergence theorem on the region it bounds (named hypothesis until the library has it; the same need as F7.5S, `gr-compared-einsteins-definition` c1). *Output:* every observer on a platform on the surface holds 𝓜/f. *Pseudo code:* include `StillSolutions`; call the box form; the divergence theorem in place of the box sum; gap: none beyond the named hypothesis. *Test:* the box form is an instance; Schwarzschild's exterior (`Instances/Schwarzschild.lean`) an instance. *Freeze:* now (derived and checked: `doc3\derive\CE_I.md` 3.6, `reviews\CHECK-CE-I.md`). Document 8 (7.3, 3) cites it.
- c2 **N-4 `einsteins_definition_holds_only_in_two_circumstances`** as one statement. Not freezable: the joined statement with every hypothesis is written first (T1).
- c3 **N-2.** Not freezable: a derivation first.
- c4 **N-3.** Not freezable: the exact statement of the comparison side's N-body metric first.
(The clock from the distribution, and the law at every moment, are `gr-field-equations`' cards.)

**(d) Set aside by the author's word:**
- d1 The AI review rounds with Codex of Document 1 (round 1 has no reply on file): the author (3 December 2026): "We'll do all the physics before we ask for the Codex reviews. ... I'd rather get all the GR physics up first." (msg_1161).
- d2 No comparison inside the derivation of our field equations: the author (3 December 2026): "Don't even compare. If you do that, you might drift." (msg_1190); "We can ONLY compare after we finish." The comparisons stand in Documents 7 and 8.

---

## What exists and what must change (PORT)

- **Carried unchanged:** every published page as it stands; the claim sentences built on the author's template (msg_1267: "use this as a template when we explain this in the parts of the docs"; msg_1271: "As such, Einstein's field equations, derived with that definition, are only valid for scenarios that are consistent with the two requirements above. If used elsewhere, the results rely on an incorrect definition of conservation."), on the main page and Documents 1, 2, 3: his words, changed only on his word; the extend-not-contradict framing applies to our own sentences around them (a5, a7).
- **Moved pages (done):** Conservation Does Not Imply Einstein's Equations → Document 1; One Constant Where a Function Belongs → Document 2.
- **Older pages:** "The Pull That Does Not Wait" and the seven others STAY (`GR\reviews\MOVED-AUDIT.md`; 86 claims read differently; his decision, FOR_CHRIS Part 9.6 item 6). The second paper: history (HINT or IMPORT until derived here). `AXIOMS_GR_v0.1.html` and `AXIOMS_GR_v0.2.html`: history.
- **Retired:** nothing new; the first paper is never a source.
- **Rebuilt at the next release:** the items of list (a).

## Exactly where this goes against established physics

*Bridge first (`PHYSICS_FRAMING.md`).* Einstein's definition holds within its domain, exactly: where the integral of f · dr between the observers, every one against every other (the work that changes their motion included), is zero, his one number is the amount in every observer's law and equals 𝓜/f there (`fixed_amount_conserved_iff_fdr_zero`); and where nothing changes during the time light takes between the parts (Document 3, 3.3). *Extension:* A3.3 holds, at every moment and place, the amount each observer reads (`conservedOn_iff_law_holds_amountRead`). The burden is on the premises below.

| Premise of general relativity (IMPORT) | Where it stops holding, as published | What could decide |
|---|---|---|
| ∇_μT^μν = 0 is the conservation of energy (Document 1, E1, E3) | as a test of conservation, everywhere: it holds for every metric of the class, with energy missing, constant or extra | the mathematics decides (Document 1, E1 to E3) |
| Conservation and the Bianchi identity give his equations (Document 1, E2) | for every κ and Λ they do not; what gives them is the premise that a tensor of the metric alone equals κT | the mathematics decides |
| The amount is one number, fixed at infinite distance, the same for every observer (Document 1, E6; Document 2, E1; Document 3, E1) | for any observers between whom the integral of f · dr is not zero; with the clock step, on no open set where a force acts | Document 3, E1, 5: a clock carried at a steady speed against a clock on a platform, by signals over many returns (ratio f(q)γ(u)/f(p), 1 exactly when I = 0); the work read lowering and raising a probe and light's energy read at each end ("fails by σε(W/C² − 1 + e^(−W/C²)) at one scale"). On file: Document 12 (iii), Mercury and Cassini together exclude the one fixed number held in every observer's law, for the rulers it covers |
| A change has a front at the speed of light (Document 3, E2) | with H1, after every change the earlier state does not fix, where it alters what the arrangement gives another body by more than one common acceleration (Theorem B) | "Whether a body's motion responds to a change of a distant body ... before light could cross between them, at the level of what acts on it." No such reading on file |
| The clocks and rulers hold energy and momentum of their own, t^λ_σ (Document 3, E3) | the denial of H1; whether his t^λ_σ takes up exactly Theorem B's amount on a solution is not computed (3.5 (vi) 2) | "A calibrated absorber's gain or recoil as a change of a distant body is registered." No such reading on file |

Agreement inside the domain is not a result. **Premises this row rests on:** A3 (AXIOM); his printed lines (IMPORT, comparison side); H1 and V0 where named (HYPOTHESIS); A3-M (UNTRACED; M1 only). **Law list:** none new. **Unreviewed laws and imports:** those the pages name; none added.

## Secondary documents

The three counterexample pages; the two moved pages; the AI-reviews page; `AXIOMS_GR_v0.1.html` and `AXIOMS_GR_v0.2.html` (history); the eight older pages (stay); the second paper (history); the physics proofs and the Lean READMEs.

## For Codex

None: general relativity (the brief: Claude only).

## For the controlling session

1. The stale pointers a1 and a2 are this specification's finding (no list on file names them after Documents 5, 7 and 8 were published): 24 places for the comparison, 8 for Document 5.
2. `plan\DOCUMENTS.json` (this id) predates v2.24.0: its "not yet understood" Counterexample 1 line now has Document 5 published; its questions A1 and D-H4 are answered by the register's rows `gr-doc5-at-once` to `gr-doc12-real-systems` (msg_1354); D-H2 stays. For the plan programs' source.
3. One holder each: the clock from the distribution, and the law at every moment (CO3), in `gr-field-equations`; N-1 in `gr-compared-einsteins-definition`; GO-3 here (c1), cited by `gr-compared-our-definition`.

## For the author

**No new question.** Already with you, cited and not asked again: the reframed titles (`TITLES_FINAL_FOR_AUTHOR.html`, with this row's index text); your question 7 of 3 December (D-H2: when the Lean that is not general leaves the public repository; "Please ask me about 7.", msg_1236); B2 (the axioms edition, SA-4's general form, change 5 with ALERT C1); the older pages (MOVED-AUDIT). Searched: `why it fails|what we use instead|index outline` in `GR-Dec 3\chris_words\` (msg_1326, the row's source); `physics is up|codex reviews` (msg_1161); `don't even compare` (msg_1190); `incorrect definition of conservation` (msg_1267, msg_1271). Catalog: searched "the clock rate a given distribution of energy gives at every place, existence and uniqueness"; nearest: DER:doc11/FIELD_EQUATIONS_COMPARED (3.1 (vii) and NU-7 quoted), DER:doc6/RULERS_BY_POINT_AMOUNTS, `superposition_and_point_amount` (Clock.lean:622, reviewed): uniqueness for given rulers derived, existence not; no closure. Searched "the law each observer writes at every moment of an arrangement that changes in time"; nearest: MSG:1209, MSG:611: no closure.

**Weaker or narrower than a source:** none. The working title states the old title's conclusion directly and adds carried ones.
