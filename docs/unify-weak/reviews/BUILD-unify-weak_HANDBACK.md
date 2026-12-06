# BUILD-unify-weak · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, work from 12:45 PST, page built 13:08 PST, this file 13:12 PST (times by `date`). Wave 5, Part V. Briefs read whole: `specs\BUILD_WAVE_1_MESSAGE.md` and `specs\BUILD_COMMON_v2.md`; THEORY_COMMON read; GR_PROMPT.md read (the page uses A3, the clock rate f/γ of a moving parent and the integral of f · dr); PROOF_GATE read; the article template read. The page `docs\unify-weak\unify-weak.html` is built from `parts\` by `tools\build.py`, in the template's order (claim box; header; the block on established physics, E1 to E7 and the GR entry; Sections 1 to 7; Appendices A to C; four figures, one animated). It derives nothing new and proves nothing new (the author's hold of 6 December 2026 on every proof is kept: no Lean written, frozen or placed; no `lake`). The weak mechanism stays set aside (the author, 30 November 2026, and 6 December 2026: "sure. it can be set aside"); Section 7.3 lists exactly what is set aside, each item with its holder. `OPEN_PROOFS.json` (24 rows) and `OBJECT_PROPERTIES.json` (21 rows) written. All checks clean; rendered in light and dark and looked at. No sub-agent; no file outside `docs\unify-weak\` written (no SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS); no push. Next: the project manager (the wave pass; publication; the review of this page, T8).

Paths below are under `TR\docs\unify-weak\` unless they start with a drive letter.

## The title, and why it is that strong

*The Weak Nuclear Force With Its Mechanism Set Aside: the Force Is the Offset of the Collapse's Odds Where Waves Overlap, for Every Wave; a Whole, a Nucleus Included, Has Zero Odds of Separating Exactly When No Separated Option Passes Granularity, Is Occupied by Its Wave and Carries Its Conserved Total; Decay and Fusion Are Outcomes of the Collapse Through Granularity, and the Hand and Mixing Need No Internal Space of Their Own, Each Cited From Its Own Document; a Measured Lifetime Fixes Only the Product of the Opportunity Rate and the Chance per Collapse.* The index keeps the author's: "The complete quantum theory of the weak nuclear force."

Clause by clause: "the Offset ... for Every Wave": `force-weak-overlap` 3.1, 3.2 (`filtered_mean`, PROVED, not public; F-2 to state). "Zero Odds of Separating Exactly When ...": `separation_test` (HAND-1, PROVED, review PASS WITH FINDINGS, not public), both directions, for every registered wave and every separation reading. "Decay and Fusion ...": `one_or_several` (PROVED) with `collapse-decay` D-1, D-6 (proved in its checked draft) and `collapse-fusion`'s title. "Need No Internal Space of Their Own": `attr-handedness` C1, C2 and `attr-mixing`'s title, at their strengths. "Fixes Only the Product": `poisson_clock` (PROVED) with `rate_anchor` (collapse-decay's draft, AGREE AFTER CORRECTION, an instance).

**Different from the SPEC's working title, said in so many words (rule 9).** The SPEC's F.1: "The Complete Quantum Theory of the Weak Nuclear Force: Part I's Overlap Offset Holding the Nucleus as One Standing Wave, With Decay, Fusion, Handedness and Mixing Read Through the Same One Odds From Their Own Documents." (1) "Holding the Nucleus" is the set-aside mechanism (U-2's factor input; which condition holds a given nucleus): no carrier holds it; the page carries the hold's test, both directions, and the title says that. (2) "As One Standing Wave" is the author's word (HINT) with DT-4 owed; the test in the title holds for every registered wave, so it needs no reading of the nucleus. (3) "Mixing Read Through the Same One Odds" is wider than `attr-mixing`'s carriers (free motion on the spaces, not the odds); the title states what that document carries. (4) "The Complete Quantum Theory" is kept as the index's title beside the page's; with the mechanism set aside the page claims no completeness. Nothing carried is dropped: each clause is in the claim box at its carrier's strength (Appendix B says the same on the page).

## Each claim with its carriers

| Page | Claim | Carriers | State |
|---|---|---|---|
| 3.1 | odds = p v/Σ p v; offset Cov_p(x, v)/E_p[v], v = w·g, for every wave | `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff` (public); `filtered_odds`, `filtered_mean` (local); F-2 `odds_centre_offset_every_wave` | PROVED / PROVED, review pending / to state (R268); premises UNTRACED |
| 3.2 (a) | nucleus as one wave; Q(Σu) = ΣQ(u) + Σ_{a≠b}B(u_a, u_b) | the author's words of 26 November 2026 (HINT; QVET_1 SC-b4); S-3 (ALREADY, Mathlib, R403); `cross_term_eq_zero_iff` (public) as a piece toward DT-4, not checked as its carrier | DT-4 owed; OV-QUANTITY owed |
| 3.2 (b) | zero odds on every separated option ⟺ no separated option passes, is occupied and carries the total | `separation_test`; its steps `positive_odds_iff`, `face_condition_of_conservation`; `force-weak-overlap` 3.5 (a) for w > 0 | PROVED (not public), on ChanceMerge, ChanceNonneg, ChanceCertain (UNTRACED), A3, ROLLS-OCCUR at the wave, `occupied` |
| 3.2 (c) | S_n = Π(1 − p_k); stable ⟺ every p_k = 0 | D-1 `survival_product` | proved in scratch (collapse-decay's checked draft: AGREE); R255 |
| 3.3 | motion by the offset; acceleration owed; momentum from the Collapse and Granularity; C1, C2 alarms | F-4 (to state, DT-16, R019); `momentum` 3.5 | as stated |
| 3.4 | decay: one or several; survival; totals kept; curved share; separating chance; own clock f/γ; fusion | `one_or_several`, `survival_attempts`, `collapse_keeps_of_conservation`, `decay_totals_kept` (local, PROVED); D-1, D-3 `split_share_curved`, D-6 `decay_totals_of_conservation` (scratch, checked); `separation_share`; `moving_observer_reads` (public, reviewed REV-12), `clock_one_iff_fdr_integral_to_infinity_zero`; D-5 to state; `collapse-fusion` | as stated |
| 3.5 | W = m + σb under the joint reversal; contrast 2b; one bin; bin odds; sign tests; ODD-SHARE, T-ACTION, CP-RESIDUAL not yet understood | `mirror_form_general` (scratch, attr-handedness C8); `mirror_form`, `mirror_contrast`, `pure_helicity`, `odds_contrast`, `sign_classification`, `helicity_bins`, `duplicate_branch` (HAND-1); `split_share_curved`; `attr-mixing` | as stated |
| 3.6 | no condition from conservation on a flavour label; flavour-changing outcome positive ⟺ passes and occupied; FL4 observed; census of 1,304 listed decay modes | the list of A3 (collapse-decay 3.7); `positive_odds_iff`, `collapse_keeps_of_conservation`; space-flavour 3.4; COL-36 (DECAY-C2's G5) | driver G_F MISSING (R045), F-1 NOT FIXED (R487) |
| 3.7 | the W and Z: observed through an electroweak model; no statement of its own | the author's words of 30 November 2026; particle-w WZ-1 to WZ-9; particle-z 3.1 to 3.8 | as stated |
| 3.8 | survival e^{−(rp)u}; mean (rp)^{−1}; (rs)(p/s) = rp; with epochs, e^{−λnΔ} | `poisson_clock`, `survival_ticks` (local, PROVED); `poisson_epochs`, `rate_anchor` (scratch, checked) | the Poisson number and one share UNTRACED |
| E1 to E7, GR | the block on established physics | as each entry names; the GR entry: `moving_observer_reads`, `split_share_curved`, collapse-decay E2 | IMPORT premises, comparison side only |

**Where the page says less than its carrier:** none found. **Where the page differs from the SPEC, each with its reason:**
1. The title (above).
2. `noloss` (SPEC header, "Already proved") is not cited as a carrier: `collapse-decay`'s own gate list marks it SPECIFIC (ISOLATION) and replaces it by the general D-6; the page cites D-6 and lists `noloss` in 5.3 with its stub. Stronger, not weaker.
3. V3.8 gains a Lean carrier the SPEC did not name: `rate_anchor` (with `poisson_epochs`) in collapse-decay's checked draft.
4. `moving_observer_reads`: the SPEC cites "the Decay page's τ"; the page cites the public theorem, reviewed (REV-12: AGREE AFTER R12-40, a label), with `clock_one_iff_fdr_integral_to_infinity_zero` for "where f = 1" (never "far away": only where the integral of f · dr to infinite distance is zero).
5. The census of 1,304 decay modes: the SPEC labels it OBSERVED; the Collapse object's COL-36 labels the catalogue census IMPORT. Both holders cited on the page (3.6, its table); not chosen.
6. 3.2 (b) states, from `separation_test`'s own proof, that on the conservation axiom the third clause ("carries the total") acts through the second (a passing option with other totals is never occupied), and gives the form without the axiom (`positive_odds_iff` alone). A reading of the carrier's proof, not a new statement.
7. `cross_term_eq_zero_iff` (public at v1.2.0, Joint.lean) is named as a piece toward DT-4, explicitly not checked as its carrier.
8. U-1 and U-2 carry this build's audit readings (Appendix C); the SPEC is not edited.

## Exactly what is set aside, each with its holder (page 7.3)

(i) U-2's factor input, and which of the hold's three conditions holds a given nucleus: **unify-weak** (R009). (ii) OVERLAP-ENERGY, W-2 step 2 (one statement with F-6): **force-weak-overlap** (R004). (iii) Which route leads at which separation, the fall-off, the reach (Part I a6): **force-weak-overlap** (R015). (iv) ODD-SHARE's derivation and T-ACTION: **attr-handedness** (its a3, C7); W-4: **force-weak-overlap** (R006); the hand and channel strengths in W and Z decays: **particle-w**, **particle-z**. (v) CP-RESIDUAL and which reading a transition takes: **attr-mixing** n4; the profile of a family change: **attr-mixing** n5; the baryon constraints' n5: **geometry-baryon-constraints**. (vi) Whether a weak overlap gives rise to any whole: **force-carrying-excitation** n4, **particle-w** w3. (vii) The candidates (the author's Document 06; the older appendix's F_mn and hand formula): **force-weak-overlap**.

## The owed items, each with its holder (page 7.4; not set aside)

DT-4: this document, with `geometry-where-when-what` (OV-QUANTITY, R012). The separated labels of a nucleus and OCCUPY: `collapse-decay` (R099). F-2 Lean (R268), F-4 with DT-16 (R019): `force-gravity-overlap`. D-5 (Claude, general relativity) and RATE (R083): `collapse-decay`, `units-distance-velocity`. The batch freeze of D-1, D-3, D-6, D-8: the project manager after every wave. G_F (R045) and F-1 (R487): `object-granularity`, `object-collapse`, `space-flavour`. attr-mixing n3: there. a6, the textbook statements and every value at their sources (R294, R292): this document. The UNTRACED premises: `wf-born-rule`, `momentum`, `collapse-decay`, `collapse-fusion`. The C1 alarm (R021): `momentum`; the C2 alarm: the author's A4. Reviews and release of the local Lean called: the project manager. B15 and A1: the author's, already on his list.

## The Lean audit (BUILD_COMMON_v2 addition 1; by reading, no build)

Statements this document HOLDS (the SPEC's own cards):

| Statement | Verdict | Note |
|---|---|---|
| U-1 `weak_theory_statements` | DUPLICATE | a conjunction of the cited statements; every claim of 3.1 to 3.6 names its own carrier, so taken away it leaves no claim unproved (G7): a NOT NEEDED candidate for the minimum-chain audit |
| U-2 `nucleus_held_by_overlap` | ON CHAIN | 3.2's target. With w > 0, zero odds ⟺ p g = 0 (`force-weak-overlap` 3.5 (a)), so W-2's factor is off its chain; what is left is `separation_test` with the nucleus's labels and W-3's g: a ONE-LINE candidate once the labels are defined; set aside today |

Numbers: ON CHAIN 1, STEP 0, DUPLICATE 1, SPECIFIC 0, UNUSED 0. Cited, not held here, read for the minimum-chain audit: `noloss` SPECIFIC (ISOLATION; general form D-6); `survival_attempts` and `constant_share` the one-share case of D-1 (the check's C7 says they are the same statement); `rate_anchor` SPECIFIC (the Poisson instance; general D-1 with `poisson_clock`); `mirror_form` the two-bin instance of `mirror_form_general`; HAND-1 T3 (`listed_counts`, `tag_counts`, `wider_counts`, `no_tag_gate`) SPECIFIC, a census of observations, no general form owed.

## Every premise the page uses, labelled, and whether the Granularity or the Collapse could carry it

| Premise | Label | Granularity or the Collapse? |
|---|---|---|
| A3.1 to A3.4; A3 item 5 (baryon number, electric charge) | JUST IS (axiom; registry 2.1 for the Collapse's keeping) | the Collapse obeys conservation; its keeping at a collapse is DERIVED from the axiom (`collapse_keeps_of_conservation`), not the other way |
| ROLLS-OCCUR at the collapsing wave | JUST IS candidate (registry 2.1: the collapse occurs), formal reading UNTRACED | **the Collapse**, by its nature |
| ChanceMerge, ChanceNonneg, ChanceCertain; P-AA-SAMPLE; REGION-ACTION; P-WAVE-KEPT; FILTER-ODDS-G | DERIVABLE (UNTRACED); CHANCE-LOCAL a JUST IS candidate | **the Collapse** (its odds) with **Granularity**'s options (registry 2.2) |
| `occupied` (the bins' registration); OCCUPY | DERIVABLE; OCCUPY a JUST IS candidate (C2) | **the Collapse** (C2: every wave nonzero everywhere, prose only) |
| w > 0 (GEO-X-19); v = w·g; a force is the offset (F1) | DEFINITION | w the Geometry's; g **Granularity**'s; the offset **the Collapse**'s odds |
| a nucleus is one complex standing wave | HINT (the author's words); DERIVABLE (DT-4) | **Granularity**: a whole passes the whole-turn test as one |
| the overlap is the cross terms | DERIVABLE (a definition to write) | the Geometry |
| the separated labels; DAUGHTER-PARTITION | DERIVABLE | **the Collapse** (outcomes) and **Granularity** (what passes alone is a whole) |
| registry 2.3 (at all times); the epochs; the opportunity rate | JUST IS; DERIVABLE or OBSERVATION (only through r p) | **the Collapse** (at all times); **Granularity** (the least step) |
| one share per collapse; a Poisson number of collapses | DERIVABLE (UNTRACED) | **the Collapse** |
| A3.2, the bridge, γ | DERIVABLE (DERIVED) | neither |
| SOUND, SUCC-INPUT (fusion) | DERIVABLE (UNTRACED) | **the Collapse** with **Granularity** (central insights S9) |
| PRODUCT-ODDS, APART-PASSES; F-4's inputs (P-TICK2, P-SPREAD-TICK) | DERIVABLE (UNTRACED); P-SPREAD-TICK OBSERVATION as a constraint | **the Collapse** and **Granularity** (momentum is derived from them) |
| a common label for separate-space readings; KIN | JUST IS candidate (registry 2.3, one label); IMPORT (P's action DERIVABLE) | **the Collapse** at all times |
| no flavour label among the conserved totals; FL4 | JUST IS (the axiom's list) with OBSERVATION | **the Collapse** keeps exactly the conserved totals |
| nuclei exist, some stable; lifetimes; the named experiments; the census | OBSERVATION (values owed); the census IMPORT in COL-36 | n/a |
| H1 of Document 5 | a HYPOTHESIS (E1, E3 only) | not on file |
| E1 to E7, the GR entry; the electroweak model | IMPORT (comparison side; the W's and Z's values read through it) | n/a |

Unreviewed laws and imports the page rests on: the UNTRACED premises above; the electroweak model only for the W's and Z's values (labelled so); the textbook statements on the comparison side only. No IMPORT carries a result.

## Candidate insights (BUILD_COMMON_v2 addition 2)

1. **U-2 needs no route (i) factor.** With w > 0, zero odds ⟺ p g = 0 (`force-weak-overlap` 3.5 (a), DERIVED, checked once there), so U-2 is `separation_test` with the nucleus's labels and W-3's g. Status: DERIVED with carrier (the substitution); the verdict for U-2 is the minimum-chain audit's. Settles in part: R009 (narrowed from "waits on W-2" to "waits on the separated labels and on which condition holds").
2. **The conserved totals as a route for the hold.** `collapse-decay` D-2 (i) (in its checked draft): if every separating passing option carries some conserved total other than the parent's, every split share is zero. For a nucleus the amount of energy is such a total, and the overlap's energy is an entry of the signed term B (`force-weak-overlap` 3.5 (c)); so the overlap may hold a nucleus through the totals rather than through g. Status: candidate (D-2 (i) DERIVED in scratch; whether a nucleus's separated options carry other totals is not shown, and is inside the set-aside). The author's words this would meet: "Overlaps cause higher curvature. So, we NEED an overlap." (1 December 2026, as the SPEC quotes it) and his reading of the weak force as what keeps the nucleus together. Rows: R009, R099.
3. **One missing step under five items:** what a decay's Collapse reads of the moving doublet and of the sign-holding space: ODD-SHARE, T-ACTION (attr-handedness a3), W-4 (R006), CP-RESIDUAL (attr-mixing n4), the profile of a family change (attr-mixing n5). Extends attr-handedness's candidate 2. Status: candidate, set aside. Rows: R006 and the OPEN_PROOFS rows ODD-SHARE and CP-RESIDUAL here.
4. **The opportunity rate cannot be anchored by lifetimes alone.** Lifetimes fix r p only (`rate_anchor`), so r per space (R083 EPOCHS, COL-22) needs a derivation from the Collapse and Granularity (the least step, registry 2.2; central insights S8) or an observation that reads p independently. Status: candidate. Rows: R083.
5. **A piece toward DT-4 on file:** `cross_term_eq_zero_iff` (public, Joint.lean) gives, for parts orthogonal on one fibre, when a cross term of the joint wave vanishes. Status: candidate (not checked as DT-4's carrier). Rows: DT-4 here; R012.

## Object properties (BUILD_COMMON_v2 addition 3)

`OBJECT_PROPERTIES.json`, 21 rows: Collapse 12 (keeps every conserved total, DERIVED on A3 and ROLLS-OCCUR; ROLLS-OCCUR at the wave, JUST IS candidate; positive odds exactly on passing occupied options, DERIVED on UNTRACED premises; odds follow the physical volume, DERIVED settled; successive collapses with survival the product, JUST IS with DERIVED product; opportunity rate per space, NOT YET UNDERSTOOD; decay as its outcome, DERIVED for the outcomes with the author's HINT; fusion, DERIVED there on UNTRACED premises; the odd part of a decay's odds, NOT YET UNDERSTOOD, set aside; the kept flavour reading, NOT YET UNDERSTOOD; OCCUPY, JUST IS candidate; offset to acceleration, NOT YET UNDERSTOOD), Granularity 4 (the filter on separated options; a whole passes as one, HINT; G_F, NOT YET UNDERSTOOD; overlapped options null, DERIVED), Geometry 5 (w > 0, DERIVED; the overlap as cross terms, DERIVED for the sum, NOT YET UNDERSTOOD for the identification; the own clock f/γ, DERIVED; where separating options sit on M3,1, NOT YET UNDERSTOOD; hand and mixing need no space of their own, DERIVED at their documents).

## Rebuilds (BUILD_COMMON_v2 addition 4)

No earlier page of this document exists (index: "To be written."), so no approved prose of the author's is copied and nothing published changes. The older forms (7.9 on the page), against today's carriers: the older appendix's weak section said more (its hand formula assumes an overlap amplitude per helicity that no derivation supplies: ODD-SHARE); its stop is quoted word for word. The unified plan's Part F (UNI-45 to UNI-52, never run) said more as a plan (beta decay and rates, flavour change, lifetimes and spectra, parity "if the derivation reaches it"); none is derived on file, and each is cited from its own document. The forces mechanism sketch's "waits on the next question" is superseded by the SPEC; its older word for the local factor is retired. Less than today's carriers: none found.

## Checks (all rerun on the final build, 13:08 PST)

- `tools\check.py`: **PROBLEMS 0** (28 public Lean links each checked at its line at the release tag in the local clones; 36 working-copy links to collapse-decay's draft, each at its declaring line; every "not public" mark confirmed in the local root and absent from the public clones (one name, `cross_term_eq_zero_iff`, was found public at v1.2.0 and is now linked there); 0 placeholders; 74 ids, unique, every required id present, 22 in-page links resolve; E1 to E7 and the GR entry with their five parts; a hypotheses table in each of 3.1 to 3.8; 0 message numbers; 0 forbidden words in our sentences (two hits fixed before: "rule" twice); four figures with title and no written colour; no worked-example or toy box). `CHECKS_check.txt`.
- `tools\check_quotes.py`: 21 quotations of the author, 21 found word for word in his archives. `CHECKS_quotes.txt`.
- `check_words.py`: 0 in our sentences; 5 Lean or id names holding "rule" (the id `wf-born-rule`). `reviews\CHECKS_words.txt`. A scan beyond it: a forbidden word after an author's quotation on the same line would be skipped by `check.py` (m); one such ("sum rule", 3.2 (a)) was found by hand and fixed.
- `check_numbers.py`: APPROX 0; CHOICE 7, each read: "one point" (E4's textbook premise, comparison side), "one clock" (Figure 1: the whole's one clock), "one complete particle" ×3 (fusion's definition, with "two or more"), "two places" (F-2 (iii)'s strict clause, any two), "one mode at one place" (M-1's condition, collapse-fusion's words); VALUE 11: S_n = 1, p_k = 0 (values the statements give) and "v0.6" (a version label). None picks a case in a statement of ours. `reviews\CHECKS_numbers.txt`.
- `check_local_links.py`: 247 local links, 30 web links, 0 problems. `check_L.py`: REGION 1, beside the no-difference text (the class line); FORMULA 1, OTHER 2. `reviews\`.
- Render: 19 blocks in light and 19 in dark with headless Edge (`renders\`, `reviews\CHECKS_render.txt`). Looked at: the top and claim box (light), the block on established physics (dark), 3.2 (dark), Section 5 (dark), Figures 1 to 4 in both themes. Fixed after looking: Figure 1's "cross term" labels sat on the curves (moved below the axis); Figure 2's third gate label ran out of its box (wrapped); Figure 4's smooth curve was drawn dashed like the one-share staircase (now its own solid colour). Figure 1's motion is hidden where reduced motion is asked; the static drawing stands alone.

## For the author

This page gathers the full weak theory as far as the files carry it with the mechanism set aside, as you agreed today. Plainly: the force is the overlap document's offset; a nucleus stays whole at a collapse exactly when no "separated" option passes Granularity's test, is occupied by its wave and carries its conserved totals, and the curvature changes how likely a separation is, never whether it can happen; decay, fusion, the hand and mixing are cited from their own documents; and a measured lifetime fixes only the product of the Collapse's opportunity rate and the chance per collapse. What holds a given nucleus waits with the mechanism, and Section 7.3 lists every item it holds back, with its holder. The page's title is narrower than the specification's in one place, "Holding the Nucleus", because no carrier holds that yet. No new question: A1 (this document's scope) is already on your list, and the page stands under either answer.

## For Codex (THEORY_COMMON 8; not done here)

- a6's data part: every value the block on established physics names (lifetimes, beta spectra, nuclear binding energies and radii, Fermi's constant, the weak mixing angle, the left–right asymmetry), read at its source with its printed uncertainty and unit; after the hold and the division's date.
- F-2 is pure mathematics with its statement fixed (held by `force-gravity-overlap`), for the batch after every wave.

## Tokens

As best I can tell: about 0.35 million tokens read into context (the two briefs whole, the SPEC whole, CENTRAL_INSIGHTS v0.2 whole, GR_PROMPT, PROOF_GATE, the template, THEORY_COMMON, the step briefs' T7 and additions, force-weak-overlap's hand-back, tools, parts and visible text at the sections used, attr-handedness's and attr-mixing's hand-backs and claim boxes, collapse-decay's SPEC at 3.3 to 3.8 and its draft's statements and check, the Lean statements cited, the register rows, eight renders) and about 0.1 million written (16 parts, five tools adapted, two JSON files, this report). No sub-agent.
