STATE (LIB-EDITION, 4 December 2026): DONE. THEORY_COMMON read; GR_PROMPT.md read. The candidate edition 1 is written in this folder; nothing in the folder of the axioms, on the site or in any Lean folder was changed; no web, no build, no commit. Next: the author's one question (`FOR_THE_AUTHOR.md`).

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

Version 0.6 holds A3's text, its row and its note "What "conserved" means here (msg_976)", in two files: `PRINCIPLES_DRAFT_v0.6.md` (line 23 and lines 48 to 61) and `A3_AND_P0_v0.6.md` (line 3 and lines 5 to 18). The header of `A3_AND_P0_v0.6.md` says "The same text stands in `PRINCIPLES_DRAFT_v0.6.md`". It does not, in two places: the row of `A3_AND_P0_v0.6.md` has no footnote mark, and its item 4 lacks the five sentences on MOMENTUM-1 that the principles draft has (from "MOMENTUM-1 (`one_condition`, ..." to "Central result 11 states it with its hypotheses."; the patch, entry 4, says of them "the MOMENTUM-1 text after them stays word for word", in the principles draft only). Every other byte of the two texts is the same.

**The holder is `A3_AND_P0_v0.7_candidate.md`, and it carries the fuller text, the principles draft's, byte for byte** (the program checks the equality). The principles draft's row A3 and note [^a3] become pointers. Why this file and not the draft:
1. The manifest of the folder of the axioms (`README.md`, edition 3) gives `A3_AND_P0_v0.6.md` the responsibility "what "conserved" means; P0", and the principles draft "axioms, principles, central results; general relativity and its corrected derivation".
2. The secondary axioms already read A3 as defined in that file: "the axioms A1 to A6, with A3 read as defined (`A3_AND_P0_v0.5.md`, items 1 to 5)" (`SECONDARY_AXIOMS_v0.6.md`, line 94).
3. The docs-as-code build binds that file as an include (`LEAN\patterns\wf\bindings.json`, `includes.A3_AND_P0_v0.5`, pinned by hash): a document that includes A3 includes a small file, not the 95 KB draft.
4. The page's section 1, A3.1 to A3.5, is the note's five items: one small holder can feed the relativity page and a page for the whole theory alike.

What this moves (section 3 lists every place): the object files cite "the note to A3 and central result 11" in `PRINCIPLES_DRAFT_v0.5.md` for momentum, linear and angular, and `A3_AND_P0_v0.5.md` item 2 for the conversion E ↦ f·E. With one holder, both kinds of citation go to the same file; the MOMENTUM-1 sentences they cite now stand there. P0 is also held in both files (identical but for one blank line); this edition does not move it (section 4).

### 1.4 The changes, one by one

{{CHANGE_BLOCKS}}

### 1.5 Line check

Each candidate against its v0.6 file, line by line (Python's difflib; "replace a–b → c–d" means v0.6 lines a to b became candidate lines c to d):

{{DIFF_SUMMARY}}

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
