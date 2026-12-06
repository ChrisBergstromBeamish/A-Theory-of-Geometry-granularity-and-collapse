STATE (LIB-EDITION, 4 December 2026): DONE. THEORY_COMMON read; GR_PROMPT.md read. The candidate edition 1 is written in this folder; nothing in the folder of the axioms, on the site or in any Lean folder was changed; no web, no build, no commit. Next: the author's one question (`FOR_THE_AUTHOR.md`).

STATE added (SERIES-ALIGN-19, Sunday 6 December 2026, 06:54 PST by `date`): **change 5 DECIDED** by the author's msg_1435 (section 1.3, with P-2, P-3 and A-1 to A-3); one addition to `A3_AND_P0_v0.7_candidate.md`, a note beside item 4's sentence "Linear and angular by one condition" and a sentence of its header (A-4 below). Out of date by A-4 and not changed here: section 1.5's line check for that file, and its sha256 and bytes in `MANIFEST.json` (as AXIOMS-B2 left them for the secondary file). The state before this pass: `CHANGES.before_align19.md` beside this file.

# CHANGES: candidate edition 1 of the source of truth

This file lists (1) every change of the candidate files against version 0.6, with its old text, its new text, its authority in the author's words and its Lean; (2) every difference found between the published axioms page, version 0.4 (`GR-Dec 3\AXIOMS_GR_v0.4.html`, file of 4 December 2026, 08:19), and the source that this edition did NOT apply; (3) every place where the object, definition and selector files cite version 0.4 or 0.5 of a text that version 0.6 changed; (4) what was seen inside the edition and left as it is.

Short names: AX is the folder of the axioms, `LEAN\patterns\reports\unified\axioms_premises\`; "the page" is the published axioms page, version 0.4; "v0.6" is the source as it stands (`PRINCIPLES_DRAFT_v0.6.md`, `A3_AND_P0_v0.6.md`, `SECONDARY_AXIOMS_v0.6.md`); "the patch" is `GR-Dec 3\project\AXIOMS_V05_SOURCE_PATCH.md`, whose entries 1 to 17 made v0.6. No physics is added anywhere in this edition: every new text is either the page's, carried, or the v0.6 text of the other holder, carried, or a header or pointer that says where a text is.

## 1. The changes

### 1.1 The authority, and the Lean, entry by entry

The author's message that answered the session's eight questions, word for word (msg_1236, 3 December 2026, about 15:04 PST; `GR-Dec 3\chris_words\msg_1236_2026-12-03_answers_to_the_eight_questions_run_autonomously_list_for_when_i_return_ask_me_about_7.txt`):

> 1,2 yes
> 3. Yes, but create a list when can discuss when I return
> 4,5,6,8: yes
> Please ask me about 7.

His item 5 is the session's question 5; its text is on file only as the session's note under his message: "5. The axioms: (a) apply today's agreed changes to the version 0.5 source files; (b) apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again; (c) EP-10 takes the exact statement (1 - f adds exactly over every division of the distribution, on the arrangement's own rulers) in place of its first-order mathematics; (d) three entries are added as derived results (the clock step, the bridge, curvature as the mathematical definition on M3,1): yes to all four." (the session's note, not his words; `GR-Dec 3\chris_words\msg_1236_...txt`).

The condition on Document 6's Lean, in his own message of the same afternoon, whose first paragraph is his paste of the session's option (msg_1234, 3 December 2026, about 14:24 PST; `GR-Dec 3\chris_words\msg_1234_2026-12-03_hold_1_2_5_apply_3_7_8_use_my_definition_of_4_as_long_as_the_math_backs_it_up.txt`), word for word:

> "hold 1, 2, 5": I apply 3, 7 and 8 now, and the one-body results stay on the page until Document 6 has their general proofs. The page then still fails the number test in those three places.

Items 1, 2 and 5 of that list are G3, AN-5, and SA-6 with EP-1 and EP-2 (the session's note under his message).

SA-4 is not changed: the brief of this edition says it waits for his word, and the page's note says its general form comes "in the next version of the axioms' source", which `GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md`, item 11, places "on his word for the source".

How each held entry stands against the two tests (the author's condition; the general Lean in `GR-Dec 3\project\general_links.json`, file of 4 December 2026, 05:49). Every Lean name the page's new text carries was checked against that file: the name is there and the page's link is the URL it gives (the program stops otherwise). "Document 6" means the list "The Lean statements used" in Section 4 of `Document_6_The_Conservation_Laws_Give_the_Field_Equations.html`.

| Entry | Its general Lean (general_links.json: file, line) | In Document 6's list? | Applied? |
|---|---|---|---|
| G3 | `clockStep_from_conservation` (General/Clock.lean, 323); `clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean, 138); `joined_rods_from_bridge` (General/Scale.lean, 714); `light_path` (General/FieldEquations.lean, 1111); `conserved_iff_clock_curvature_totals` (General/FieldEquations.lean, 654); `law_from_point_amount` (General/Source.lean, 386) | yes, each (6.1, 6.1, 6.3, 6.5, 6.5, 6.2) | yes (P-4). One statement of the general form is a stub on the page and stays one here: which clock rate a given distribution gives at every place, "Lean proof to come: General/Clock.lean". |
| AN-5 | none: its general form is an observation (r²·g → G𝓜 as r → ∞, OBSERVED) and a definition (L = 2G𝓜/C²). `law_from_point_amount` takes the observation at infinite distance as a hypothesis; the radial `NewtonFarAway` is not in general_links.json | no Lean proves an observation | no: AN-5's entry is held by `ANCHORS_v0.2.md`, which is not one of the three files of this edition. Its general form is given in section 2.3, for the anchors file; the question is in `FOR_THE_AUTHOR.md`. |
| SA-6 | `light_path` (General/FieldEquations.lean, 1111); `bridge_between_two_places_at_rest` (General/Scale.lean, 582) | yes (6.5, 6.3) | yes (S-3, S-4). The speeds C f/√(h(u, u)), C f/Γ and C f are algebra on SA-6 (a definition) with the rulers; no Lean statement states them (`GR-Dec 3\reviews\REV-PAGES.md`, HELD-3). |
| EP-1 | `light_path` | yes (6.5) | yes (S-5); the speeds as for SA-6. |
| EP-2 | `clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean, 138); `clock_compare_one_iff_fdr_integral` (AnyClock.lean, 89); `clock_lt_one_of_g_pos` (AnyClock.lean, 103) | the first two yes (6.1; Document 6 calls them in 6.1 (iv), "N clocks at the same rate (F1.5 of Document 1, called)"); the third no | yes (S-6). Why with the third: its clause ("below 1 at every place of a path out to infinite distance along which the acceleration that holds an observer on a platform, taken along the path, is positive") is the second clause ("below 1 exactly where I > 0") at each place of such a path, since there the integral I from that place out to infinite distance has a positive integrand; and it has its own general Lean. The review of the pages (REV-PAGES, A6) raised that these are Document 1's general Lean; the pointers round of 3 December listed the three under Document 6's result 6.1 and applied them to the page. |

### 1.2 How the page's text was carried

The new text of G3, SA-6, EP-1 and EP-2 is the page's mathematics cell, turned into Markdown by fixed substitutions and nothing else (`program\build_edition1.py`, function `md`): a link to a Lean statement becomes [`name`](its URL); `<code>` becomes back quotes; a subscript becomes the Unicode subscript where every character has one (ₓ), otherwise "_" (f_P); a superscript becomes "^" (M^{3,1}); HTML entities become their characters (&gt; becomes >); white space is collapsed. G3's four paragraphs and its status line become five sub-items under its line "Math". For SA-6 the text carried starts at "In A's units, with dτ = f dt" (its first sentence, "dℓ/dτ = C, with dτ and dℓ the observer's own readings at his place.", is in the held text too, and the source's line "Math." already says it in the source's words). For EP-1 it starts at "In A's units it moves at" (its first sentence is the source's first line of item 2). For EP-2 it ends before "Where a force acts, a frame is one event (FD).", which the held text had too and which the source's next line carries (FR-6, FR-7). In the carried text, R12, R13 and R14 are the page's names for central results 12, 13 and 14 of the principles draft, and law (F) is the law that G3's paragraph "Light" names; the candidate headers say so.

### 1.3 A3's one holder, and why

**DECIDED (the author's msg_1435, 6 December 2026; marked by SERIES-ALIGN-19).** His message quotes the question (waiting question 3 of `GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md`, 12.0), then answers, word for word: The author (msg_1435, 6 December 2026): "This is for a collision of two particles. In nature, two particles often collide, which means this is OK." This decides change 5 of `FOR_THE_AUTHOR.md`: this section, with P-2, P-3 and A-1 to A-3. Beside the sentence "Linear and angular by one condition", its class in his words and the N-body form the mathematics gives, cited and not added as a premise: A-4. The candidate becomes the source only when it is released.

Version 0.6 holds A3's text, its row and its note "What "conserved" means here (msg_976)", in two files: `PRINCIPLES_DRAFT_v0.6.md` (line 23 and lines 48 to 61) and `A3_AND_P0_v0.6.md` (line 3 and lines 5 to 18). The header of `A3_AND_P0_v0.6.md` says "The same text stands in `PRINCIPLES_DRAFT_v0.6.md`". It does not, in two places: the row of `A3_AND_P0_v0.6.md` has no footnote mark, and its item 4 lacks the five sentences on MOMENTUM-1 that the principles draft has (from "MOMENTUM-1 (`one_condition`, ..." to "Central result 11 states it with its hypotheses."; the patch, entry 4, says of them "the MOMENTUM-1 text after them stays word for word", in the principles draft only). Every other byte of the two texts is the same.

**The holder is `A3_AND_P0_v0.7_candidate.md`, and it carries the fuller text, the principles draft's, byte for byte** (the program checks the equality). The principles draft's row A3 and note [^a3] become pointers. Why this file and not the draft:
1. The manifest of the folder of the axioms (`README.md`, edition 3) gives `A3_AND_P0_v0.6.md` the responsibility "what "conserved" means; P0", and the principles draft "axioms, principles, central results; general relativity and its corrected derivation".
2. The secondary axioms already read A3 as defined in that file: "the axioms A1 to A6, with A3 read as defined (`A3_AND_P0_v0.5.md`, items 1 to 5)" (`SECONDARY_AXIOMS_v0.6.md`, line 94).
3. The docs-as-code build binds that file as an include (`LEAN\patterns\wf\bindings.json`, `includes.A3_AND_P0_v0.5`, pinned by hash): a document that includes A3 includes a small file, not the 95 KB draft.
4. The page's section 1, A3.1 to A3.5, is the note's five items: one small holder can feed the relativity page and a page for the whole theory alike.

What this moves (section 3 lists every place): the object files cite "the note to A3 and central result 11" in `PRINCIPLES_DRAFT_v0.5.md` for momentum, linear and angular, and `A3_AND_P0_v0.5.md` item 2 for the conversion E ↦ f·E. With one holder, both kinds of citation go to the same file; the MOMENTUM-1 sentences they cite now stand there. P0 is also held in both files (identical but for one blank line); this edition does not move it (section 4).

### 1.4 The changes, one by one

### P-1. Title, and the note "What changed from v0.6"

File: PRINCIPLES_DRAFT_v0.7_candidate.md (from PRINCIPLES_DRAFT_v0.6.md); v0.6 line 1.

Old text:

~~~~text
# Axioms, central principles and central results: draft v0.6 (3 December 2026)


~~~~

New text:

~~~~text
# Axioms, central principles and central results: draft v0.7, candidate (4 December 2026)

**Status: CANDIDATE (4 December 2026).** This file is a candidate for version 0.7 of the axioms' source. It stands in its own folder, beside version 0.6, and it is not the source of truth until the author says so (the question is in the edition's `FOR_THE_AUTHOR.md`). `PRINCIPLES_DRAFT_v0.6.md` is unchanged. On the author's yes, this file becomes `PRINCIPLES_DRAFT_v0.7.md`: this paragraph goes, and "_v0.7_candidate" becomes "_v0.7" in the names of the edition's files.

**What changed from v0.6** (the candidate edition of 4 December 2026; each change, its old text and its new text, is in the edition's `CHANGES.md`). Two changes; nothing else in this file changed.
- **G3's mathematics takes its general form,** as the published axioms page, version 0.4, carries it in its entry G3: the clocks, the rulers, light, and the clock rate from the distribution, each statement with its Lean, then the page's status line. It replaces the two items that gave G3's values for a single centre (outside one body, f² = 1 − L/r, B = 1/f; light near one body). The author's word: The author (msg_1236, 3 December 2026): "4,5,6,8: yes". His item 5 is the session's question 5, whose part (b) the session recorded beside his message as: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words). The condition in his own message of the same afternoon, which quotes the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". The Lean of each statement, all in the public `lean-proofs` (folder `general-relativity`) and each among the Lean statements Document 6 uses: `clockStep_from_conservation` (General/Clock.lean; Document 6, 6.1), `clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean; 6.1), `joined_rods_from_bridge` (General/Scale.lean; 6.3), `light_path` and `conserved_iff_clock_curvature_totals` (General/FieldEquations.lean; 6.5), `law_from_point_amount` (General/Source.lean; 6.2). Which clock rate a given distribution gives at every place is a Lean proof to come (General/Clock.lean), as the page says. G3's line "Lean, in the repository ..." and its Level 2 items are kept as v0.6 wrote them: they still name the one-body and two-body forms and their Lean.
- **A3 has one holder.** Its text (the row A3 and the note "What "conserved" means here (msg_976)": items 1 to 5, general relativity's version, and where it falls short item by item) is held by `A3_AND_P0_v0.7_candidate.md` alone. The row A3 and the note [^a3] of this file point there. Version 0.6 held the text here and in `A3_AND_P0_v0.6.md`; the two differed in item 4, where this file alone had the sentences on MOMENTUM-1, and the holder now carries them word for word. P0 is still held in both files, as in v0.6.

In the text carried from the page, R12, R13 and R14 are the page's names for central results 12, 13 and 14 of this file, and law (F) is the law that G3's paragraph "Light" names. Made out of date by the change to G3 and left as v0.6 wrote it: the paragraph "Checked against the principles (v0.6, results 12, 13 and 14)" still speaks of "G3's mathematics, held until Document 6".


~~~~

Authority: The edition itself: a new version is a new file beside the old (the manifest's convention); the header says what changed and points to this file.

### P-2. The row A3 becomes a pointer to its one holder

File: PRINCIPLES_DRAFT_v0.7_candidate.md (from PRINCIPLES_DRAFT_v0.6.md); v0.6 line 23.

Old text:

~~~~text
| A3 | **The conservation laws,** defined in the note under this table: the complete count, read by each frame and converted to one frame's units, the same at every place and every moment; momentum at every moment; charge and the signed baryon count.[^a3] | gravity paper, Sections 2 and 4; the census |
~~~~

New text:

~~~~text
| A3 | **The conservation laws.** Held in one file, `A3_AND_P0_v0.7_candidate.md`: its row A3 and the note under it (items 1 to 5; general relativity's version; where it falls short, item by item). This file does not restate them.[^a3] | gravity paper, Sections 2 and 4; the census |
~~~~

Authority: The brief of this edition (LIB-EDITION): "A3's text, held in two files, is given ONE holder and the other points to it". No new text of A3: the holder carries the fuller of the two v0.6 texts byte for byte. Why this holder: section 1.3 above.

### P-3. The note [^a3] becomes a pointer to its one holder

File: PRINCIPLES_DRAFT_v0.7_candidate.md (from PRINCIPLES_DRAFT_v0.6.md); v0.6 lines 48 to 61.

Old text:

~~~~text
[^a3]: **What "conserved" means here (msg_976).**
    1. **The complete count.** Every energy is counted: the rest energy, the energy of motion, and every potential energy, the binding of a bound arrangement included. Each is counted once, as one entry (`general-relativity-lean-proofs`: `entries_count_once`, `potential_energy_counted_once`). Mathematics: 𝓜 = (1/C²)·Σ_{e ∈ 𝓔} E_e, where 𝓔 is the set of every entry of the arrangement: the rest energy of each of the N bodies, the energy of motion of each, and every potential energy of the arrangement, the binding of a bound arrangement included (its entry negative). Each entry is in 𝓔 exactly once, E_e is its value in A's units (item 2), and no entry is given a place (`Proofs/General/Source.lean`, `complete_amount`).
    2. **Each frame's reading, converted.** Each frame reads energies in its own units. An energy E that the observer on a platform at the place x reads at the moment T comes to f(T, x)·E in the units of the observer A at infinite distance, where f(T, x) is the clock rate there at that moment (the gravity paper's statement 1; `toA`).
    3. **The same total, at every place and every moment.** The amount of energy that the law of gravity of each observer on a platform holds, converted to A's units, is the same amount at every place and at every moment: f(T, x)·m(T, x) = 𝓜 at every moment T and every place x, where m(T, x) is the amount that the law of gravity of the observer on a platform at x holds at T (the acceleration that holds that observer is what that observer's law gives with m(T, x); no form of the law is assumed). Where f ≠ 0 this is m(T, x) = 𝓜/f(T, x) (`Proofs/ConservationGeneral.lean`: `ConservedOn`, `LawOfGravityOn`, `conservedOn_iff_law_holds_amountRead`).
    4. **Momentum, at every moment.** Changes are at once. At every moment, the forces taken at that moment add to zero: for N bodies, with p_i(T) the momentum of body i and F_i(T) the force on it, each force set by where the energy is at the same moment T, Σ_i F_i(T) = 0 at every moment T; with dp_i/dT = F_i (A4), Σ_i p_i(T) is then the same at every moment (`Proofs/FieldEquations/Moving.lean`, `momentum_conserved`; that the forces are set at the same moment and add to zero: Document 5, "Conservation Requires That Changes Are Instantaneous", stub "at-once"). MOMENTUM-1 (`one_condition`, `collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean`): at an overlap event Granularity's filter keeps the centre of energy, and the moment about every origin, exactly when the overlap's mean place is the centre of energy. Linear and angular by one condition (msg_1096: "I forgot that there are two types of momentum. Both using the same logic."). What gives the condition is not yet understood. The author's aim (msg_1095): momentum as a consequence of the Collapse and Granularity ("Personally, it think it is a natural consequence of collapse and granularity."). Central result 11 states it with its hypotheses.
    5. **Charge and the signed baryon count.** The totals of the readings are kept in every collapse (C4; `collapse_keeps_of_conservation`).

    **General relativity's version (comparison side, IMPORT).** The source of matter has zero covariant divergence, ∇_μT^μν = 0, where T is read from the curvature by Einstein's equations. It uses one metric and one clock for every observer. It gives gravity's own energy no place and no density.

    **Where general relativity's version falls short, item by item:**
    - against 1: gravity's potential energy is not an entry;
    - against 2: one metric for every observer, so no frame's reading is converted;
    - against 3: it holds for every metric whose components have three continuous derivatives on an open set U, symmetric with det g ≠ 0 at every point of U, and every κ ≠ 0 (`gr_test_passes_every_metric`), so it cannot tell a kept count from a broken one;
    - against 4: changes travel at the speed of light, so the forces at one moment do not add to zero.
~~~~

New text:

~~~~text
[^a3]: **A3: one holder.** The text of A3, its row and its note "What "conserved" means here (msg_976)" with items 1 to 5, general relativity's version and where it falls short item by item, is held by `A3_AND_P0_v0.7_candidate.md` alone. Where this file or another names "A3 item n", "A3.n" or "the note to A3", it means that file's text. (Version 0.6 held the same text here and in `A3_AND_P0_v0.6.md`; they differed only in item 4, where this file had the sentences on MOMENTUM-1. The holder now carries them word for word.)
~~~~

Authority: The brief of this edition (LIB-EDITION): "A3's text, held in two files, is given ONE holder and the other points to it". No new text of A3: the holder carries the fuller of the two v0.6 texts byte for byte. Why this holder: section 1.3 above.

### P-4. G3: its mathematics takes the general form the page carries

File: PRINCIPLES_DRAFT_v0.7_candidate.md (from PRINCIPLES_DRAFT_v0.6.md); v0.6 lines 154 to 156.

Old text:

~~~~text
- **Math** (item 5):
  - outside one body, r > L: f² = 1 − L/r, B = 1/f, L = 2G𝓜/C² (`OBJECT_GEOMETRY_v0.1.md`, Layer 1, line 0.9; OB-6);
  - light, read at one place (SA-6, `SECONDARY_AXIOMS_v0.4.md`): dℓ/dτ = C, with dτ and dℓ the frame's own readings at its place; in A's units, near one body, light's radial speed is C f² = C(1 − L/r) and its sideways speed C f (GL-1 `far_reads_local_light`);

~~~~

New text:

~~~~text
- **Math** (item 5; the general form, as the axioms page, version 0.4, carries it, on the author's word, msg_1236, item 5 (b)):
  - The clocks. For every arrangement, at every moment: the clock step ∇ₓf = g/C², with g = f · w, from A3.1 and A3.2 (R12; [`clockStep_from_conservation`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/Clock.lean#L323)); and along every path from the place x out to infinite distance, with the clock step on it, f > 0 and the integrand continuous on it and f → 1 at infinite distance, f(x) = exp(−I), with I = ∫ g·dr/(C²f) = ∫ w·dr/C², the integral of f · dr along it ([`clock_eq_exp_neg_fdr_integral_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L138)).
  - The rulers. For every family of observers in free motion let go at rest where the clock rate is f_P, with a time it shares with the observers on platforms, the rulers of the observers on platforms are h = 1 + (Γ² − 1) n n, with Γ = f_P/f and n the direction of the family's motion: the factor Γ along the motion and none across it (R13; [`joined_rods_from_bridge`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/Scale.lean#L714)). For the family let go at rest at infinite distance, Γ = 1/f.
  - Light. For every clock rate and every rulers that are functions of the place alone, with no term joining the time and a place: a path of light, h(v, v) = C²f² (SA-6), meets law (F) exactly when it is a null straightest path of −C²f²dT² + h on M^{3,1} ([`light_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/FieldEquations.lean#L1111)): gravity acts on light through the clock rate and the rulers. Law (F), the rate of the carrier's momentum: its part even in the velocity is derived for arrangements every part of which is still; that it has no part odd in the velocity rests on the premise R, that the reversal of a free path is a free path where the arrangement is the same with every velocity reversed: a hint (the author, msg_1243).
  - The clock rate from the distribution. For every clock rate and every rulers that are functions of the place alone, conservation through every box holds exactly when the time–time curvature totals over 4πG equal the amount totals ([`conserved_iff_clock_curvature_totals`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/FieldEquations.lean#L654)), with the law each observer writes, one G for every observer ([`law_from_point_amount`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/Source.lean#L386): from the author's hint that the curvature inside a region is determined by the complete amount inside it, a hint, and from Newton's law at infinite distance, an observation). Which clock rate a given distribution gives at every place: [Lean proof to come: `General/Clock.lean`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/Clock.lean).
  - Status: `clock_eq_exp_neg_fdr_integral_path` reviewed (REV-7); the others proved in Lean (kernel-checked) and reviewed (REV-10: general; agreed after the listed corrections, which are applied in the version published on 3 December 2026).

~~~~

Authority: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to question 5, part (b), as the session recorded it beside his message: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words). His condition, in his own message, quoting the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". The new text is the page's, AXIOMS_GR_v0.4.html, as it stands (4 December 2026, 08:19).

Lean: `clockStep_from_conservation`, `clock_eq_exp_neg_fdr_integral_path`, `joined_rods_from_bridge`, `light_path`, `conserved_iff_clock_curvature_totals`, `law_from_point_amount`, (and the stub General/Clock.lean: which clock rate a given distribution gives, a Lean proof to come)

### A-1. The note "What changed from v0.6"

File: A3_AND_P0_v0.7_candidate.md (from A3_AND_P0_v0.6.md); v0.6, before line 1.

Old text:

~~~~text
(nothing: inserted at the top)
~~~~

New text:

~~~~text
**A3_AND_P0, v0.7, candidate (4 December 2026). Status: CANDIDATE.** It stands in its own folder, beside version 0.6, and it is not the source of truth until the author says so (the edition's `FOR_THE_AUTHOR.md`). On his yes it becomes `A3_AND_P0_v0.7.md`. **What changed from v0.6:** this file is now the one holder of A3's text, its row A3 and the note "What "conserved" means here (msg_976)", items 1 to 5, general relativity's version and where it falls short; `PRINCIPLES_DRAFT_v0.7_candidate.md` points here and no longer restates it. Why this file: the manifest (`README.md`, edition 3) names it as the file responsible for "what "conserved" means; P0"; the secondary axioms already read A3 "as defined" in this file ("A3 read as defined (`A3_AND_P0_v0.5.md`, items 1 to 5)"); the docs-as-code build binds this file as an include (`wf\bindings.json`, `includes.A3_AND_P0_v0.5`), so a document that includes A3 includes a small file, not the whole principles draft; and the axioms page's section 1, A3.1 to A3.5, is this note's five items. The text it now holds is the fuller of the two v0.6 texts, the one in `PRINCIPLES_DRAFT_v0.6.md`, byte for byte: against `A3_AND_P0_v0.6.md` it adds the footnote mark of the row and, in item 4, the sentences on MOMENTUM-1 (from "MOMENTUM-1 (`one_condition`" to "Central result 11 states it with its hypotheses."). Nothing else in this file changed; P0 below is still also held in the principles draft, as in v0.6. Each change, with its old and new text: the edition's `CHANGES.md`.


~~~~

Authority: The edition itself: a new version is a new file beside the old (the manifest's convention); the header says what changed and points to this file.

### A-2. The row A3: the fuller v0.6 text (the footnote mark)

File: A3_AND_P0_v0.7_candidate.md (from A3_AND_P0_v0.6.md); v0.6 line 3.

Old text:

~~~~text
| A3 | **The conservation laws,** defined in the note under this table: the complete count, read by each frame and converted to one frame's units, the same at every place and every moment; momentum at every moment; charge and the signed baryon count. | gravity paper, Sections 2 and 4; the census |
~~~~

New text:

~~~~text
| A3 | **The conservation laws,** defined in the note under this table: the complete count, read by each frame and converted to one frame's units, the same at every place and every moment; momentum at every moment; charge and the signed baryon count.[^a3] | gravity paper, Sections 2 and 4; the census |
~~~~

Authority: The brief of this edition (LIB-EDITION): "A3's text, held in two files, is given ONE holder and the other points to it". No new text of A3: the holder carries the fuller of the two v0.6 texts byte for byte. Why this holder: section 1.3 above.

### A-3. Item 4: the fuller v0.6 text (the sentences on MOMENTUM-1)

File: A3_AND_P0_v0.7_candidate.md (from A3_AND_P0_v0.6.md); v0.6 line 9.

Old text:

~~~~text
    4. **Momentum, at every moment.** Changes are at once. At every moment, the forces taken at that moment add to zero: for N bodies, with p_i(T) the momentum of body i and F_i(T) the force on it, each force set by where the energy is at the same moment T, Σ_i F_i(T) = 0 at every moment T; with dp_i/dT = F_i (A4), Σ_i p_i(T) is then the same at every moment (`Proofs/FieldEquations/Moving.lean`, `momentum_conserved`; that the forces are set at the same moment and add to zero: Document 5, "Conservation Requires That Changes Are Instantaneous", stub "at-once").
~~~~

New text:

~~~~text
    4. **Momentum, at every moment.** Changes are at once. At every moment, the forces taken at that moment add to zero: for N bodies, with p_i(T) the momentum of body i and F_i(T) the force on it, each force set by where the energy is at the same moment T, Σ_i F_i(T) = 0 at every moment T; with dp_i/dT = F_i (A4), Σ_i p_i(T) is then the same at every moment (`Proofs/FieldEquations/Moving.lean`, `momentum_conserved`; that the forces are set at the same moment and add to zero: Document 5, "Conservation Requires That Changes Are Instantaneous", stub "at-once"). MOMENTUM-1 (`one_condition`, `collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean`): at an overlap event Granularity's filter keeps the centre of energy, and the moment about every origin, exactly when the overlap's mean place is the centre of energy. Linear and angular by one condition (msg_1096: "I forgot that there are two types of momentum. Both using the same logic."). What gives the condition is not yet understood. The author's aim (msg_1095): momentum as a consequence of the Collapse and Granularity ("Personally, it think it is a natural consequence of collapse and granularity."). Central result 11 states it with its hypotheses.
~~~~

Authority: The brief of this edition (LIB-EDITION): "A3's text, held in two files, is given ONE holder and the other points to it". No new text of A3: the holder carries the fuller of the two v0.6 texts byte for byte. Why this holder: section 1.3 above.

### A-4. Beside item 4's sentence "Linear and angular by one condition": its class and the N-body form (added by SERIES-ALIGN-19, 6 December 2026)

File: A3_AND_P0_v0.7_candidate.md (the candidate of 4 December; backup `A3_AND_P0_v0.7_candidate.before_align19.md`). Item 4's line stands byte for byte as before, the same as line 52 of `PRINCIPLES_DRAFT_v0.6.md` (checked by program, `theory_repo\reviews\SERIES-ALIGN-19_work\verify_item4.py`). The note is stated beside the sentence, never in its place.

(a) The note, after item 4 of the note to A3, before item 5, as a paragraph of item 4.

Old text:

~~~~text
(nothing: inserted after item 4, before item 5)
~~~~

New text:

~~~~text

       *Beside the sentence "Linear and angular by one condition" (change 5, decided by the author's msg_1435; added by SERIES-ALIGN-19, 6 December 2026). The sentence stands above word for word as version 0.6 wrote it; what follows is stated beside it, never in its place.* (i) **Its class, in the author's words.** The author (msg_1435, 6 December 2026): "This is for a collision of two particles. In nature, two particles often collide, which means this is OK." The class in the mathematics: two bodies with options at one moment, every removed option having the two at one place (an overlap); there one condition, X_R = X₀, keeps both the centre of energy and the moment about every point, for every joint odds (`docs\momentum\derive\MOMENTUM_GENERAL.md`, 3.4 (3)). Here X₀ is the centre of energy, X_R the energy-scaled mean place of the removed options, x̄_a the mean place of body a, m_a its mean place over the removed options and 𝓔_a its amount of energy (MOMENTUM_GENERAL, section 2). (ii) **The N-body form the mathematics gives, cited here and not added as a premise.** The author (3 December 2026, msg_1192): "Also, we shouldn't have one body, or two bodies. It should always by N bodies." For N bodies, in two or more coordinates, the moment about every point is zero exactly when X_R = X₀ and S = Σ_a 𝓔_a (x̄_a − X₀) ∧ (m_a − X₀) = 0 (3.4 (2)), and the two conditions together keep both; for every N of 3 or more the second does not follow from the first (3.4 (4), (4′); checked in `docs\momentum\reviews\CHECK-MOM.md`), and for two bodies on whole-history options it does not follow at a moment at which a removed history has the two apart (3.4 (3)). Its premises, with their labels (MOMENTUM_GENERAL, section 9, item 1): no IMPORT and no unreviewed law; FILTER-ODDS in its 0/1 form, DERIVED on UNTRACED premises; OVERLAP-REMOVED (on ONE-MODE and PHASE-DENSITY) and APART-PASSES, UNTRACED; AMOUNT-FIXED, a hypothesis. Not yet understood: whether the odds the Collapse and Granularity give contain, for N of 3 or more, a member that keeps the centre of energy with S ≠ 0. His later words (msg_1435) lead and neither is dropped: the sentence stands, for a collision of two particles, and the N-body form stands beside it.
~~~~

(b) The header: one passage added at the end of its first paragraph.

Old text:

~~~~text
Each change, with its old and new text: the edition's `CHANGES.md`.
~~~~

New text:

~~~~text
Each change, with its old and new text: the edition's `CHANGES.md`. **Change 5 DECIDED** (the author's msg_1435, 6 December 2026; marked by SERIES-ALIGN-19): this file as the one holder of A3, with item 4's sentences on MOMENTUM-1 word for word. One addition since 4 December: a note beside item 4's sentence "Linear and angular by one condition", giving its class in the author's words and citing the N-body form the mathematics gives (the edition's `CHANGES.md`, A-4). The sentences of item 4 are unchanged. This file becomes the source only when it is released.
~~~~

Authority: The author (msg_1435, 6 December 2026), under his quotation of the question: "This is for a collision of two particles. In nature, two particles often collide, which means this is OK." The question he answered (`GR-Dec 3\FOR_CHRIS_WHEN_HE_RETURNS.md`, 12.0, item 3; the full form in `theory_repo\reviews\AXIOMS-B2.md`, section 6) asked for A3's one holder "with the momentum sentences copied word for word as they stand, and alert C1 noted beside them". The project manager's queue (`theory_repo\specs\SERIES_ALIGN_19_QUEUE.md`, C19-1) sets the two parts of the note: (i) the class, in his words and in the mathematics' (3.4 (3)); (ii) the N-body form, cited from 3.4 (2), (4), (4′) and CHECK-MOM, with his msg_1192 quoted; his later words lead and neither is dropped. Every mathematical statement of the note is a statement of MOMENTUM_GENERAL as checked (CHECK-MOM); the note derives nothing.

Lean: `one_condition` (cited by item 4; written for two bodies). The N-body form's cards (M-4, M-4b, M-4c; MOMENTUM_GENERAL 3.4 and section 4) are scratch statements, not built Lean; its section 4: "Scratch proofs are not a build, a kernel replay or a review."

### S-1. The header line names the candidate core files

File: SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md); v0.6 line 1.

Old text:

~~~~text
Core: [PRINCIPLES_DRAFT_v0.6.md](PRINCIPLES_DRAFT_v0.6.md) (with [A3_AND_P0_v0.6.md](A3_AND_P0_v0.6.md) and [V05_CHANGES_PENDING.md](V05_CHANGES_PENDING.md)) · Anchors: [ANCHORS_v0.2.md](ANCHORS_v0.2.md) (v0.1 kept) · This file's earlier versions, each kept as it was: [v0.5](SECONDARY_AXIOMS_v0.5.md), [v0.4](SECONDARY_AXIOMS_v0.4.md), [v0.3](SECONDARY_AXIOMS_v0.3.md), [v0.2](SECONDARY_AXIOMS_v0.2.md), [v0.1](SECONDARY_AXIOMS_v0.1.md) · Alerts: [SEC1_ALERT.md](SEC1_ALERT.md)
~~~~

New text:

~~~~text
Core: [PRINCIPLES_DRAFT_v0.7_candidate.md](PRINCIPLES_DRAFT_v0.7_candidate.md) (with [A3_AND_P0_v0.7_candidate.md](A3_AND_P0_v0.7_candidate.md), the one holder of A3's text, and [V05_CHANGES_PENDING.md](V05_CHANGES_PENDING.md)) · Anchors: [ANCHORS_v0.2.md](ANCHORS_v0.2.md) (v0.1 kept) · This file's earlier versions, each kept as it was: [v0.6](SECONDARY_AXIOMS_v0.6.md), [v0.5](SECONDARY_AXIOMS_v0.5.md), [v0.4](SECONDARY_AXIOMS_v0.4.md), [v0.3](SECONDARY_AXIOMS_v0.3.md), [v0.2](SECONDARY_AXIOMS_v0.2.md), [v0.1](SECONDARY_AXIOMS_v0.1.md) · Alerts: [SEC1_ALERT.md](SEC1_ALERT.md)
~~~~

Authority: The edition itself: a new version is a new file beside the old (the manifest's convention); the header says what changed and points to this file.

### S-2. Title, and the note "What changed from v0.6"

File: SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md); v0.6 line 4.

Old text:

~~~~text
# Secondary axioms, v0.6 (3 December 2026)


~~~~

New text:

~~~~text
# Secondary axioms, v0.7, candidate (4 December 2026)

**Status: CANDIDATE (4 December 2026).** A candidate for version 0.7 of the axioms' source, in its own folder beside version 0.6; not the source of truth until the author says so (the edition's `FOR_THE_AUTHOR.md`). On his yes it becomes `SECONDARY_AXIOMS_v0.7.md`. The links to the other files of the folder of the axioms (`V05_CHANGES_PENDING.md`, `ANCHORS_v0.2.md`, the earlier versions, `SEC1_ALERT.md`) are written for that folder.

**What changed from v0.6** (the candidate edition of 4 December 2026; each change, its old text and its new text, is in the edition's `CHANGES.md`). On the author's word: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to the session's question 5, whose part (b) the session recorded beside his message as: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words); and the condition in his own message, which quotes the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". Each new text is the general form as the published axioms page, version 0.4, carries it, with the page's links to the Lean.
- **SA-6.** Its heading says "read at the observer's own place" for "read at one place", as the page's heading does since the change to its general form. Its line "Consequence, not a premise." takes the page's general form in place of light's speeds near one body: in A's units, h(v, v) = C²f², the speed C f/√(h(u, u)) along the grid direction u, on the rulers of R13 C f/Γ along the motion and C f across it, and the paths of light. Lean: `light_path` (General/FieldEquations.lean; Document 6, 6.5) and `bridge_between_two_places_at_rest` (General/Scale.lean; Document 6, 6.3). No Lean statement states the speeds themselves: they are algebra on SA-6, a definition, with the rulers (the review of the pages of 3 December, HELD-3).
- **EP-1.** In its item 2, the three lines that went from the rulers of one body to light's speed near one body (C(1 − L/r), and zero at r = L) are replaced by the page's general form: the speed in A's units along the grid direction u, where it is C in A's units, and the paths. Lean: `light_path`. Its Lean line is kept as v0.6 wrote it.
- **EP-2.** In its item 2, the line "OB-6 gives dτ_r/dt = f(r) = √(1 − L/r) < 1" is replaced by the page's general form: f(x) = exp(−I) along a path out to infinite distance, below 1 exactly where I > 0, and below 1 along a path where the acceleration that holds an observer on a platform, taken along the path, is positive. Lean: `clock_eq_exp_neg_fdr_integral_path` and `clock_compare_one_iff_fdr_integral` (AnyClock.lean; Document 6 calls both in 6.1 (iv)), and `clock_lt_one_of_g_pos` (AnyClock.lean; a general statement, not among the Lean statements Document 6 lists; the edition's `CHANGES.md` says why the entry is applied with it). Its first two lines ("a place r near a body") and its Lean line are kept as v0.6 wrote them.
- **The header line** names the candidate core files and adds v0.6 to the earlier versions.

**Held, unchanged:** SA-4 (it waits for the author's word: `FOR_THE_AUTHOR.md`). AN-5 is held in `ANCHORS_v0.2.md`, not in this file. In the text carried from the page, R12, R13 and R14 are the page's names for central results 12, 13 and 14 of the principles draft, and law (F) is the law that G3's paragraph "Light" names there.


~~~~

Authority: The edition itself: a new version is a new file beside the old (the manifest's convention); the header says what changed and points to this file.

### S-3. SA-6: its heading

File: SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md); v0.6 line 378.

Old text:

~~~~text
### SA-6. Light moves at C, read at one place (msg_1004, "It's local")
~~~~

New text:

~~~~text
### SA-6. Light moves at C, read at the observer's own place (msg_1004, "It's local")
~~~~

Authority: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to question 5, part (b), as the session recorded it beside his message: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words). His condition, in his own message, quoting the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". The new text is the page's, AXIOMS_GR_v0.4.html, as it stands (4 December 2026, 08:19).

Lean: (the heading of the page's general form)

### S-4. SA-6: its line "Consequence, not a premise." takes the general form

File: SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md); v0.6 line 385.

Old text:

~~~~text
- **Consequence, not a premise.** In A's units (the frame of the calculation: r read from circumferences, t on A's clock), light's radial speed near one body is dr/dt = C f(r)/B_r = C f² = C(1 − L/r), and its sideways speed is C f (GL-1 `far_reads_local_light`).
~~~~

New text:

~~~~text
- **Consequence, not a premise.** In A's units, with dτ = f dt and dℓ² = h(dx, dx): h(v, v) = C²f², so along the grid direction u light moves at C f/√(h(u, u)); on the rulers of R13 for the observer let go at rest at P, C f/Γ along its motion and C f across it; for P at infinite distance, Γ = 1/f: C f² along that motion and C f across it. For every clock rate and every rulers that are functions of the place alone, a path with h(v, v) = C²f² meets law (F) exactly when it is a null straightest path of −C²f²dT² + h ([`light_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/FieldEquations.lean#L1111); the factor Γ of the rulers: [`bridge_between_two_places_at_rest`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/Scale.lean#L582)).
~~~~

Authority: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to question 5, part (b), as the session recorded it beside his message: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words). His condition, in his own message, quoting the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". The new text is the page's, AXIOMS_GR_v0.4.html, as it stands (4 December 2026, 08:19).

Lean: `light_path`, `bridge_between_two_places_at_rest`

### S-5. EP-1: the three lines of values for one body take the general form

File: SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md); v0.6 lines 735 to 737.

Old text:

~~~~text
   - Sideways, the held frame's rulers are A's (B = 1; statement 4, premise 4), so f = 1 at every place.
   - Along r, B_r = 1/f (OB-4 `ruler_from_two_integrals`; OB-6), so f² = 1.
   - But OB-6 `oneBody_clock` gives f² = 1 − L/r. So near one body light's radial speed in A's units is C(1 − L/r) (GL-3), and at r = L (κ_A = 0, draft A7 CB-3a) it is 0.
~~~~

New text:

~~~~text
   - In A's units it moves at C f/√(h(u, u)) along the grid direction u: C f² along the motion of the observer let go at rest at infinite distance and C f across it, on the rulers of R13. It is C in A's units exactly where f² = h(u, u). Its paths, for every clock rate and every rulers that are functions of the place alone: the null straightest paths of −C²f²dT² + h ([`light_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/General/FieldEquations.lean#L1111)).
~~~~

Authority: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to question 5, part (b), as the session recorded it beside his message: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words). His condition, in his own message, quoting the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". The new text is the page's, AXIOMS_GR_v0.4.html, as it stands (4 December 2026, 08:19).

Lean: `light_path`

### S-6. EP-2: the line of values for one body takes the general form

File: SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md); v0.6 line 748.

Old text:

~~~~text
   - OB-6 gives dτ_r/dt = f(r) = √(1 − L/r) < 1.
~~~~

New text:

~~~~text
   - A clock at the place x runs at dτ/dt = f(x) = exp(−I), with I the integral of f · dr along a path from x out to infinite distance, with the clock step on it, f > 0 and the integrand continuous on it and f → 1 at infinite distance: below 1 exactly where I > 0 ([`clock_eq_exp_neg_fdr_integral_path`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L138), [`clock_compare_one_iff_fdr_integral`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L89)), and below 1 at every place of a path out to infinite distance along which the acceleration that holds an observer on a platform, taken along the path, is positive ([`clock_lt_one_of_g_pos`](https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/Proofs/AnyClock.lean#L103)).
~~~~

Authority: The author (msg_1236, 3 December 2026): "4,5,6,8: yes", to question 5, part (b), as the session recorded it beside his message: "apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again" (the session's record, not his words). His condition, in his own message, quoting the session's option: The author (msg_1234, 3 December 2026): "the one-body results stay on the page until Document 6 has their general proofs". The new text is the page's, AXIOMS_GR_v0.4.html, as it stands (4 December 2026, 08:19).

Lean: `clock_eq_exp_neg_fdr_integral_path`, `clock_compare_one_iff_fdr_integral`, `clock_lt_one_of_g_pos`


### 1.5 Line check

Each candidate against its v0.6 file, line by line (Python's difflib; "replace a–b → c–d" means v0.6 lines a to b became candidate lines c to d):

- PRINCIPLES_DRAFT_v0.7_candidate.md: 410 lines in v0.6, 408 in the candidate, 391 kept unchanged; changed places (v0.6 lines → candidate lines): replace 1–1 → 1–9; replace 23–23 → 31–31; replace 48–61 → 56–56; replace 154–156 → 149–154.
- A3_AND_P0_v0.7_candidate.md: 33 lines in v0.6, 35 in the candidate, 31 kept unchanged; changed places (v0.6 lines → candidate lines): insert 1–0 → 1–2; replace 3–3 → 5–5; replace 9–9 → 11–11.
- SECONDARY_AXIOMS_v0.7_candidate.md: 1016 lines in v0.6, 1024 in the candidate, 1008 kept unchanged; changed places (v0.6 lines → candidate lines): replace 1–1 → 1–1; replace 4–4 → 4–14; replace 378–378 → 388–388; replace 385–385 → 395–395; replace 735–737 → 745–745; replace 748–748 → 756–756.

### 1.6 What the general forms state less than the v0.6 text, in so many words (rule 9)

- **G3.** Its "Math" no longer states the clock and ruler of one body, f² = 1 − L/r, B = 1/f, L = 2G𝓜/C² (with OB-6, `oneBody_clock`, which is not general and is not in general_links.json), nor light's speeds near one body. In the general form, which clock rate a given distribution gives at every place is a Lean proof to come (General/Clock.lean), so no statement of G3's "Math" gives the clock of any named distribution until that proof exists. The one-body clock is not gone from the file: G3's Level 2 ("outside one body, the clock F = 1 − L/r, ...") and the section "General relativity and the conservation laws" still state it. Why: the author's word of msg_1236, item 5 (b), and the proof gate (G3, the number test: "one body" is not general).
- **SA-6 and EP-1.** They no longer state light's radial speed near one body, C(1 − L/r), nor (EP-1) that it is zero at r = L. The general form gives C f² along the motion of the observer let go at rest at infinite distance, on the rulers of R13; with the clock of one body, f² = 1 − L/r, that is C(1 − L/r), but no general Lean gives that clock yet (as for G3). EP-1's statement at r = L also named a special place, which the proof gate's test G4 does not allow. EP-1's Lean line (`Proofs/FieldEquations/OneBody.lean`; GlobalForms GL-1, GL-2, GL-3, GL-6) is kept as v0.6 wrote it.
- **EP-2.** It no longer states √(1 − L/r) < 1 for one body; the general form gives f(x) = exp(−I), below 1 exactly where I > 0.
- No other statement of v0.6 is weakened, and nothing of v0.6 is removed from the edition but these values for a single centre in the four entries' mathematics.

## 2. Differences between the page and the source that this edition did NOT apply

The page as it was built with v0.6 (3 December 2026, 15:29; copy: `GR-Dec 3\project\history\pages_edit_round_2026-12-03\pages_before\AXIOMS_GR_v0.4.html`) was compared entry by entry with the page as it stands; then each entry's mathematics was compared with v0.6 sentence by sentence (working scripts, not kept in the edition; every result below was read entry by entry).

### 2.1 Changes made to the page after v0.6 was built, not applied here

Each was applied to the page by a later round (the review of the pages, REV-PAGES, corrections PG-30 to PG-43; the pointers round of 3 December, 16:48; the rounds of 4 December on Documents 3 and 5). None was in this edition's brief, which allows only the five general forms and the holder of A3.

| Entry | What the page has now that v0.6 does not |
|---|---|
| P0 | Its words say "General relativity's definition of conservation is incomplete." (v0.6: "General relativity's version of the conservation laws is incorrect."); its (ii) names its class: "every still arrangement, N bodies of arbitrary shape: f and h functions of the place alone, with no term joining the time and a place". |
| R4 | Its title adds "with general relativity's one fixed number 𝓜 in every observer's law" before "do not agree with the complete conservation laws as properly stated". |
| R5 | Rewritten: the delayed law stated with its hypotheses (only the bodies and light hold energy; each part responds to what acts where it is; HYPOTHESES), the failure of the amount of energy (Theorem B) and of the total momentum (Theorem B′), with `delayed_law_breaks_momentum` and `delayed_law_breaks_energy` (General/AtOnce.lean, reviewed REV-11). v0.6's result 5 has the earlier statement and its line "Math". |
| R12 | Status: reviewed (REV-10) for v0.6's "independent review pending"; the stub's text. |
| R13 | The derived release's conclusions listed in full; `bridge_between_two_places_at_rest` with what it gives with the derived work step; statuses REV-10; special relativity at a place "a theorem from the frame-independence axiom and A3". |
| R14 | The class written as "clock rate and rulers that are functions of the place alone, with no term joining the time and a place"; C_u stated at every place with `clock_curv`; statuses REV-10. |
| (L) | Adds: "This κ is the constant of the frame-independence axiom, not the coupling κ of Einstein's equations in P0, R4, EP-4 and EP-6." |
| A4 | Each law carries its label: F = ma (IMPORT); Planck's relation (mathematics only; its Lean states the action, Q = nħ); special relativity at each place (a theorem from the frame-independence axiom and A3, SA-5; an import reduced to its anchors); Newton's law at infinite distance (OBSERVED; it fixes 𝓜). v0.6 gives these labels in the note [^a4], not in the row. |
| AN-2 | Adds that κ = 1/C² is "the constant of the frame-independence axiom". (AN-2 is held by `ANCHORS_v0.2.md`.) |
| EP-4 | Its class: "whose metric is −C²f² dt² + h with f and h functions of the place alone" for "that does not change in time". |
| EP-6 | Adds the circumstances of Einstein's definition from Document 3: (i) with `fixed_amount_conserved_iff_fdr_zero` (General/Circumstances.lean, REV-11B), (ii) with Theorem S and Theorem B (`delayed_law_breaks_energy`, REV-11), and the author's sentence of 3 December on where the field equations are valid. |
| EP-7 | "at infinite distance" for "far away"; adds observers in any motion: f_O = f/γ(u), and the offset 𝓜(1 − exp I(O₀, O)) with I(O₀, O) = W/C² − ln(γ(u_O)/γ(u_O₀)) (`fixed_amount_conserved_iff_fdr_zero`). |
| EP-9 | Rewritten: Theorems S, B, B2 and B′ with every hypothesis, the entry t^λ_σ of Einstein's printed law of 25 November 1915, and the Lean of General/AtOnce.lean (REV-11). v0.6 has the earlier text. |
| EP-10 | What adds is written as 1 − f(x) = ∫ g·dr/C² along a path, with f = exp(−I); "Carried by" names `law_from_point_amount` and `conserved_iff_clock_curvature_totals` (REV-10) where v0.6 has stubs; the sum over the pieces is a physics proof. |
| Notes and status | "Held until Document 6" became "Changed on Document 6's Lean" (with the sentence on SA-4 and the bridge); the note on the causal boundary gives Document 6's result 6.6 (`own_length_surface_of_every_observer`) and the author's hint (msg_1243); the note on the full text; the symbols paragraph lost its sentence on the held entries; the status line lost "except those held above". |

### 2.2 Differences that already stood when v0.6 was built, not applied here

The patch states its convention: "The sources' older words ("count", "frame", "far frame") are left where no change of the page touches them." So in the entries the page has not changed since v0.6 was built, the page has its own words where the source keeps the older ones ("the observer on a platform" for "the frame at a place"; "A at infinite distance" for "the far frame A"; "the amount of energy" where the source says "count"). Beyond words, these differences of form were found:
- **A3.5:** the page writes "ΣQ and ΣB are the same before and after a collapse"; the source says it in words ("The totals of the readings are kept in every collapse"). The page cites "(A3.2)" where the source writes "(item 2)".
- **SA-4:** the page writes one factor for the ruler at a place, dℓ = B(p)·dx; the source writes one factor for each direction, dℓ_d = B_d(p)·dx_d, "against A's units carried there (premise 4)", and adds SR-1's A-1. SA-4 waits for the author (`FOR_THE_AUTHOR.md`).
- **SA-5:** the same formulas; the page writes ℓ = ℓ₀√(1 − v²/C²), the source ℓ = ℓ₀/A with A = 1/√(1 − v²/C²), and names its Lean.
- **C1:** the page writes "One time T and one outcome label o for every wave function"; the source writes "one T and one label o for every block and frame".
- **F1:** the page writes "Overlap = 0 ⟹ F = 0"; the source names the Lean (`no_overlap_no_force`) and gives no formula.
- **EP-5:** the page names the law g = G(𝓜/f)/r²; the source says "no frame's law, with the counts that frame reads, gives it". The page's note says EP-5 "keeps its clock with a point dipole until the general class it waits on is written".
- **FD, A1, AN-4:** the same mathematics in other words.

### 2.3 AN-5: the general form the page carries, for the anchors file

AN-5 is held by `ANCHORS_v0.2.md` (row AN-5), not by the three files of this edition, so no text of it changes here. For the anchors file (task LIB-ANCHORS), word for word:
- the page's held text (before the pointers round of 3 December): words "**Each body's L.** Fixed by Newton's law far from the body: the period and radius of a distant orbit give G𝓜."; mathematics "L = 2G𝓜/C²."
- the page now: words "**The amount of energy of the N bodies, written as L.** Fixed by Newton's law at infinite distance (A4): orbits, in the limit of infinite distance, give G𝓜, with 𝓜 the total amount of energy of the N bodies."; mathematics "From every origin and along every direction, r² · g → G𝓜 as r → ∞ (A4, OBSERVED); L = 2G𝓜/C², a length in the formulas, not a place: there is no difference between inside and outside L."
- `ANCHORS_v0.2.md`, row AN-5 now: "**Each body's L = 2G𝓜/C²** | Newton's law far from the body (L1): orbits far away. Named from memory: the period and radius of an orbit give G𝓜. | L per body. Then outside L, F = f² = 1 − L/r (OB-6 `oneBody_clock`; `L_fixed_by_newton_far`) | ...".
- In the three files of this edition AN-5 is named, not stated: the note [^a4] of the principles draft (already in the general form: "from every origin and along every direction, r²·g_hold → G𝓜 as r → ∞, with 𝓜 the total amount of energy of the N bodies ... OBSERVED, the anchor AN-5"), and the secondary axioms' Part 4 ("**Newton's law far away** (L1). It is an anchor: AN-4 and AN-5.") and Part 6 ("Far away it is an anchor (AN-4, AN-5)"), whose words "far away" are not changed here.

### 2.4 Lines with values for a single centre left inside the changed entries

Not part of what the page changed, so kept as v0.6 wrote them; each still fails the number test:
- G3: "Lean, in the repository `general-relativity-lean-proofs` ...: `Proofs/FieldEquations/OneBody.lean` (the clock F = 1 − L/r) and `Proofs/FieldEquations/BeyondL.lean`, `one_law_of_count`"; its Level 2 (outside one body; two bodies, `two_body_count_headline`).
- G3: its item "the word "only" in "only through clocks and rulers": **math: to define** (`GAPS_FOR_CHRIS_2026-12-01.md`, Part 3, gap 11: "the "through" half has a sketch; "only" has no route")" is kept; the "through" half is now carried by `light_path` for clock rates and rulers of the place alone.
- SA-6: the row of its check "G3; OB-6 | The held frame at r: dℓ = dr/f and dτ = f·dt. The light it reads at C has speed C f² in A's units, a consequence (GL-1). ...".
- EP-1: its Lean line (OneBody.lean; GlobalForms GL-1, GL-2, GL-3, GL-6); none of these is in general_links.json.
- EP-2: its first two lines ("Move the far frame A's origin to a place r near a body."; "... dτ_r/dt = 1.") and its Lean line (FrameSizeND.lean, FrameSize.lean, OB-6, GlobalForms GL-4, GL-5).

## 3. Where the object, definition and selector files cite version 0.4 or 0.5 of a text that version 0.6 changed

**Method.** Every explicit citation of `PRINCIPLES_DRAFT_v0.4`/`v0.5`, `A3_AND_P0_v0.5`, `SECONDARY_AXIOMS_v0.4`/`v0.5` (and the short names that a file defines for them: the Geometry file's PR, SEC and PRIN, and PR5, SEC5) in `OBJECT_GEOMETRY_v0.1.md`, `OBJECT_GRANULARITY_v0.1.md`, `OBJECT_COLLAPSE_v0.1.md`, `DEFINITIONS_ATTRIBUTES_v0.1.md` and `SELECTORS_v0.1.md` was found by a program (284 citations), resolved to the entries it names, and each entry's text was compared between the cited version and v0.6; then every hit was read by hand. A mention with no version (a bare "A3 item 2") follows the file's header, whose citation is listed once. "What v0.6 changed" names the patch's entry. "Body" is a line that a reader of the file uses; "change log" is a row of a table that records an earlier round (left as written, since it records what was done then).

The texts v0.6 changed (from v0.5): A3 items 1 to 4 and the line "against 3" of its note (patch entries 1 to 5); P0's Lean (6); central result 4 (7); central result 5, a line of mathematics added (8); A4, its row and note: "special relativity at each place", "Newton's law at infinite distance", the labels (9); FD: "an event", "that event alone", "N clocks of the same make, at N places of it, run at the same rate", "a frame" for "one frame" (10); (L): "take any frame and any other frame", "κ a constant, the same for every v" (11); SA-5: its heading "at each place" and its statement "At every event, any frame and any other frame" (12); EP-4 (13); EP-5's words (14); EP-6 (15); EP-7 (16); EP-9 (17); EP-10, items 2 and 3, the exact statement (item 5 (c)); central results 12, 13 and 14, new.

| File | Line | What it cites | What v0.6 changed in it | Kind |
|---|---|---|---|---|
| OBJECT_GEOMETRY | 1 | header: `SECONDARY_AXIOMS_v0.5.md` (FD, (L), SA-2, SA-4 to SA-7) | FD (10), (L) (11), SA-5 (12); in this edition also SA-6 | body |
| OBJECT_GEOMETRY | 9 | the short names: SEC = `SECONDARY_AXIOMS_v0.5.md`, PR = `PRINCIPLES_DRAFT_v0.5.md`; line numbers in earlier entries are v0.4's | every SEC and PR citation below follows it | body |
| OBJECT_GEOMETRY | 104, 133, 143 | "(SEC line 169)", "(SEC line 177)": sentences of (L) | (L) (11); the sentences quoted ("through the hypothesis `hB` (P4, BRIDGE, and (L) at the event r)"; "The placing of the held frame still rests on BRIDGE (HINT) and premise 4 (FOLLOWS, PROSE ONLY).") are unchanged in v0.6, at other line numbers | body |
| OBJECT_GEOMETRY | 131 | GEO-T-2: "stated in A3 as defined, `A3_AND_P0_v0.5.md` item 2" | item 2 (2): "An energy E that the observer on a platform at the place x reads at the moment T comes to f(T, x)·E in the units of the observer A at infinite distance ..." | body |
| OBJECT_GEOMETRY | 465 | "PR central result 5" (clocked onsets at separated sites) | result 5 (8) | body |
| OBJECT_GEOMETRY | 714 | momentum: "the note to A3 and central result 11 (`PRINCIPLES_DRAFT_v0.5.md`)" | A3's note (1 to 5); the MOMENTUM-1 sentences cited are unchanged; in this edition the note's holder is `A3_AND_P0` | body |
| OBJECT_GEOMETRY | 746 | the lookup order: `A3_AND_P0_v0.5`; `SECONDARY_AXIOMS_v0.5.md` (FD, (L), SA-4 to SA-7, Part 3, Part 5, Part 6) | A3 (1 to 5), P0's Lean (6); FD, (L), SA-5; in Part 5, EP-4, EP-5, EP-6, EP-7, EP-9, EP-10 | body |
| OBJECT_GEOMETRY | 825 | "PRIN line 117" (PRIN = `PRINCIPLES_DRAFT_v0.4.md`, line 773): "Forces act at once" | result 5 (8) | body |
| OBJECT_GEOMETRY | 908 | premise table, RP premise 2: SA-5 (`SECONDARY_AXIOMS_v0.5.md`, Part 2); the note to A4 ("FOLLOWS via SA-5", `PRINCIPLES_DRAFT_v0.5.md`); SEC lines 327 to 328 and 169 | SA-5 (12), A4 (9), (L) (11); the words quoted are unchanged in v0.6 | body |
| OBJECT_GEOMETRY | 951, 953, 954, 997, 1016 | `SECONDARY_AXIOMS_v0.4.md` lines 169, 177, 327 to 328 | (L) (11), SA-5 (12) | change log |
| OBJECT_GEOMETRY | 952 | `A3_AND_P0_v0.5.md` item 2 | item 2 (2) | change log |
| OBJECT_GEOMETRY | 1069 | the note to A3 and central result 11, `PRINCIPLES_DRAFT_v0.5.md` | A3's note (1 to 5) | change log |
| OBJECT_GEOMETRY | 1116, 1118 | the header and the lookup order, v0.4 and v0.5: `SECONDARY_AXIOMS` (FD, (L), SA-4 to SA-7, Parts 3, 5, 6), `A3_AND_P0_v0.5` | FD, (L), SA-5, EP-4 to EP-10; A3, P0's Lean | change log |
| OBJECT_GEOMETRY | 1121 | "SEC5 FD (L120) has no connectedness clause" | FD (10); v0.6 still has no connectedness clause | change log |
| OBJECT_GEOMETRY | 1128, 1130 | SA-5 (SEC5 L358, `SECONDARY_AXIOMS_v0.5.md`); the note to A4 (`PRINCIPLES_DRAFT_v0.5.md`) | SA-5 (12), A4 (9) | change log |
| OBJECT_GEOMETRY | 1163 | "SEC lines 169, 177, 327 to 328; ... PR central results 5, 8, 9, 10" | (L) (11), SA-5 (12), result 5 (8) | change log |
| OBJECT_GRANULARITY | 120 | GRN-26: `A3_AND_P0_v0.5.md` item 2, quoted: "An energy E that the frame at a place reads counts f·E in the units of the far frame A" | item 2 (2): the words quoted are no longer A3's | body |
| OBJECT_GRANULARITY | 737 | ALERT G-A: "A3 (`PRINCIPLES_DRAFT_v0.5.md`, A3 and its note, item 4, "Momentum, at every moment")" | item 4's first sentences (4); the MOMENTUM-1 words quoted are unchanged; holder now `A3_AND_P0` | body |
| OBJECT_GRANULARITY | 793 | home of momentum: "the note to A3 and central result 11 in `PRINCIPLES_DRAFT_v0.5.md`" | as line 737 | body |
| OBJECT_GRANULARITY | 801 | symbols table: "A3 (`PRINCIPLES_DRAFT_v0.5.md`, A3 and its note" | A3's note (1 to 5); holder now `A3_AND_P0` | body |
| OBJECT_GRANULARITY | 834 | premise table: the conversion E ↦ f·E, "stated in A3 as defined (`A3_AND_P0_v0.5.md` item 2)" | item 2 (2) | body |
| OBJECT_GRANULARITY | 508 | what a search read: "the principles draft v0.4, V05, the secondary axioms v0.4" | the whole files (v0.5 and v0.6 changed both) | change log |
| OBJECT_GRANULARITY | 934, 1028, 1102, 1116 | `A3_AND_P0_v0.5.md` item 2; the note to A3 and result 11; A3 and its note, item 4 (`PRINCIPLES_DRAFT_v0.5.md`) | item 2 (2); A3's note (1 to 5) | change log |
| OBJECT_COLLAPSE | 1 | header: `PRINCIPLES_DRAFT_v0.5.md` (A3, A5, C1 to C5, F1); `SECONDARY_AXIOMS_v0.5.md` | A3 (1 to 5); FD, (L), SA-5, EP-4 to EP-10 | body |
| OBJECT_COLLAPSE | 42 | momentum: "the note to A3 and central result 11, `PRINCIPLES_DRAFT_v0.5.md`" | A3's note (1 to 5); MOMENTUM-1 unchanged; holder now `A3_AND_P0` | body |
| OBJECT_COLLAPSE | 131, 333 | COL-30 and TM-7: `A3_AND_P0_v0.5.md`, item 2, quoted: "An energy E that the frame at a place reads counts f·E in the units of the far frame A, where f is the clock rate there" | item 2 (2): the words quoted are no longer A3's | body |
| OBJECT_COLLAPSE | 165 | ALERT C-B: "the note to A3, item 4, and central result 11, `PRINCIPLES_DRAFT_v0.5.md`" | item 4 (4); MOMENTUM-1 unchanged; holder now `A3_AND_P0` | body |
| OBJECT_COLLAPSE | 608 | angular momentum: "the note to A3 and central result 11 in `PRINCIPLES_DRAFT_v0.5.md`" | as line 42 | body |
| OBJECT_COLLAPSE | 710, 726 | `A3_AND_P0_v0.5.md` line 5 (item 2) | item 2 (2) | change log |
| OBJECT_COLLAPSE | 812 | the note to A3 and central result 11 in `PRINCIPLES_DRAFT_v0.5.md` | A3's note (1 to 5) | change log |
| OBJECT_COLLAPSE | 846, 850 | the round CO-8b: "the axioms (`PRINCIPLES_DRAFT_v0.5.md`, cited as PR)"; the header fix from v0.4 to v0.5 | the whole files | change log |
| DEFINITIONS_ATTRIBUTES | 1 | header: `PRINCIPLES_DRAFT_v0.4.md` and `SECONDARY_AXIOMS_v0.4.md`, the whole files | v0.5 changed both (V05 items 1 to 21; CO-7) and v0.6 changed A3, P0, results 4, 5, A4, FD, (L), SA-5, EP-4 to EP-10 | body |
| SELECTORS | 5 | header: `PRINCIPLES_DRAFT_v0.4.md`, the whole file | as above for the principles draft | body |

**Cited at version 0.4 where version 0.5 changed the text and version 0.6 did not** (outside the brief's question; listed so that nothing is lost): `SECONDARY_AXIOMS_v0.4.md` line 958, Part 6's line on the spectral condition, rewritten in v0.5 as GR2′ (the Geometry file, lines 990, 1027, 1078; the Granularity file, nineteen lines from 920 to 983, mostly change-log rows; the Collapse file, lines 747, 788, 806, 813, 819); `SECONDARY_AXIOMS_v0.4.md` line 822, EP-11, to which v0.5 added REGION-ACTION (the Collapse file, lines 658, 933); `PRINCIPLES_DRAFT_v0.4.md` lines 41 and 45, G1 and G2 (the Granularity file, lines 166, 942, 943, 1089); lines 53 to 58, G4, and line 129, result 8 (the Geometry file, lines 832, 851, 967, 1119).

**Unchanged texts cited at an older version** (no change needed for the text, only the version): every other citation found, among them the note to A2 (`PRINCIPLES_DRAFT_v0.4.md` line 27: the Collapse file, lines 243, 698, 719, 752, 753), G2, A5 and its note, C3, G4 and results 1, 9 and 11 (at v0.5), EP-11 and Part 6 (at v0.5), EP-12, SA-2, SA-8 and the red-flag words (Part 3).

## 4. Seen inside the edition and left as it is

- **P0 is held twice,** in `A3_AND_P0` and in the principles draft (the same text but for one blank line). The brief asks for one holder of A3 only. The same reasons give P0 the same holder (the file is named for it); it is listed for the controlling session.
- **Older versions cited inside the candidates** (v0.6 line numbers): the principles draft, lines 33 and 65 (`SECONDARY_AXIOMS_v0.4.md`, Part 3 and SA-5), 144 and 188 (`SECONDARY_AXIOMS_v0.5.md`), 385 (`SECONDARY_AXIOMS_v0.4.md`); line 156 cited v0.4 for SA-6 and is replaced by change P-4. The secondary axioms, line 94 ("A3 read as defined (`A3_AND_P0_v0.5.md`, items 1 to 5)") and line 837. The standing-wave axiom's own header links the v0.5 core and says "Until v0.5 is assembled, this file is the axiom's place".
- **A sentence made out of date by change P-4:** the principles draft's paragraph "Checked against the principles (v0.6, results 12, 13 and 14)" says that result 12 "fixes the ratios of clock rates along paths, not the clock rate of a given distribution, so G3's mathematics, held until Document 6, is not in conflict with it". G3 is no longer held; the candidate's header says so.
- **The heading of SA-6** changes (change S-3), so the anchor a full text built from version 0.7 would give it changes too (the page links `AXIOMS_GR_v0.1.html#sa-6-light-moves-at-c-read-at-one-place-msg-1004-it-s-local`, the published full text, which does not change).
- **SA-4 and SA-6 now write the rulers differently:** SA-4 (unchanged) writes one factor per direction, dℓ_d = B_d(p)·dx_d; SA-6's general form writes dℓ² = h(dx, dx). SA-4's factors are the case where h is diagonal in the directions d. The question on SA-4 is the author's.
- **The older words** of the unchanged text ("count", "frame", "held frame", "far frame", "far away") stand as v0.6 has them, by the patch's convention; this edition changes no word outside the five changes.
