# BUILD-object-collapse · hand-back

**State:** DONE, Sunday 6 December 2026, started 07:24 PST, page final 07:55 PST, hand-back written about 08:00 PST (by `date`). Builder of `object-collapse` ("The complete Collapse"), wave 2, Part IV, on `specs\BUILD_WAVE_1_MESSAGE.md`. THEORY_COMMON read; GR_PROMPT.md read (the page uses conservation A3.1 to A3.4, at once, the clock rate, the bridge, the rulers and the causal boundary). First-pass page built, derives nothing new, proves nothing new; every result cited from its carrier. `check.py` PROBLEMS 0; quotations 37 of 37 found; words 0; numbers 1 hit (read: a SPECIFIC Lean statement, below); links 0 problems; L 0 not referenced. Rendered in light and dark and looked at. No sub-agent; no `lake` command; nothing written outside `TR\docs\object-collapse\` except two throwaway search scripts in the session scratchpad; no SPEC, derivation, FROZEN file, Lean root, HANDOFF or FOR_CHRIS touched; no push. Next: the project manager's review and publication; the open-proofs batch.

**Files.** Page `TR\docs\object-collapse\object-collapse.html` (about 281 kB, 27 500 visible words). Parts `parts\` (13 parts, 5 figures). Tools `tools\` (`build.py`, `check.py`, `check_quotes.py`, `render.py`, `pagetext.py`, `readme.txt`; adapted from `GR\doc3\tools` by way of the wave-1 adaptations). Open proofs `OPEN_PROOFS.json` (18 rows). Checks `reviews\CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_local_links.txt`, `CHECKS_L.md`; build log and the extracted Lean statements in `reviews\BUILD-object-collapse_work\`. Renders `renders\` (14 blocks × 2 themes).

Read (about 3 500 lines, large files by headings and named parts): the brief whole; PHYSICS_RULES (as handed), PROOF_GATE, GR_PROMPT, THEORY_STEP_BRIEFS (T7 and the standing additions), THEORY_COMMON, SERIES_WAVE_1_MESSAGES (standing additions), the article template, BUILD-DOC11_MESSAGE, OPEN_PROOFS_WORKFLOW, the registry of things that just are; the SPEC whole; DERIVE-C2-FDR whole; DERIVE-C2 sections 0 to 9, 14 to 21; FIX-ADDITIONS-1's hand-back; FROZEN.json's seven `object-collapse` rows; the Lean statements of the 79 cited declarations (copied by the build), `ConservationAxiom.lean` whole and `CollapseAxiom.lean`'s faces section; the check headlines (CHECK-DERIVE-C2, CHECK-DERIVE-C2-FDR, CHECK-COLLAPSE-DOMAIN, CHECK-LIB-ROLLS-OCCUR-AT, CHECK-DRAFT-GENERAL-BATCH-1 and -2); the wave-1 model pages' tools.

---

## 1. The title, and why it is that strong

Heading: the author's index entry, **The Complete Collapse**. Working title:

> The Complete Collapse: It Occurs at All Times, on M3,1 and on Each Internal Space Separately, at Once, Among the Options Granularity Passes, With the One Odds That Rise With the Curvature; Every Outcome Keeps Every Conserved Total, by Axiom A3; Where the Odds Read the Clock Rate, It Changes at Once the Odds of Exactly Those Other Waves Whose Occupied Options Do Not All Lie on One Level Set of the Change of the Integral of f · dr; How It Works Is Out of Scope

Its first and last clauses are the SPEC's F.1 title, unchanged. The SPEC allowed the phrase "and Changes the Odds of Every Wave It Overlaps" only when DERIVE-C2 carries it. The two derivations, checked and fixed, do not carry "every wave" without exception: the exceptional set E is named exactly but is not shown empty for a given arrangement (DERIVE-C2 §9 item 1, §16; DERIVE-C2-FDR §7). What they carry is the equivalence of FDR-1 (with OC-1): with B's local factor 1/f (CARRIER-VOL, or CS-P15 in one grid), B's odds change at once **exactly** when B's occupied passing options are not all on one level set of ΔW(∞, ·) = C² ln(f⁺/f⁻). The title states that, at full strength (both directions: "Exactly Those"), with its one reading named in it ("Where the Odds Read the Clock Rate"); its other conditions (P-WAVE-KEPT, the odds' form, OPT-PLACE, FILTER-KEPT, Corollary A3's hypotheses for "at once") stand in claim (C7) under it. FDR-3's stronger "no level set holds a region" is in the claim box, not the title, because it adds SCALE, real-analytic shares and a change of the read density; for a collapse that moves a centre it rests on a chosen reading of the side that is not round. Nothing in the title is wider than its carriers, and nothing carried is left out of the claim box.

## 2. Each claim with its carriers

| Claim | Carriers (state) |
|---|---|
| (C1) 3.2 occurs, draws among what passes: Σ odds = 1; positive ⟺ passing ∧ occupied; rejected ⟹ 0 | `surviving_odds_sum_one`, `exists_positive_choice`, `positive_odds_iff`, `rejected_odds_zero`, `zero_odds_of_merge`, `normalization_of_merge` (patterns root, proved, not public, no review); `chance_eq_share` (public v1.2.0); registry 2.1; chance premises UNTRACED |
| (C2) 3.3 the one odds; rises with curvature | `wf-born-rule`'s: `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff`, `curved_odds_strictMono` (public, review pending); `c3_odds_eq_f1_odds_iff`, `sampling_of_region_action`, `filtered_odds` (not public); `odds_strictMono_general`, `odds_from_local_rulers` (scratch); headline `odds_greater_in_curved_space` SPECIFIC, cited through its parts |
| (C3) 3.4 keeps every conserved total | A3 (AXIOM) as `Conservation`; `face_condition_of_conservation`, `collapse_keeps_of_conservation`, `faces_agree_of_conservation`, `rollsOccur_degenerate`, `rollsOccurAt_of_rollsOccur`, `rollsOccurAt_nonvacuous`, `conservation_axiom_needed_and_sufficient` (reviewed by CHECK-LIB-ROLLS-OCCUR-AT, not public); `keeps_on_every_roll_iff`, `dice_keeps_on_whole`, `single_is_roll`, `mixed_every_whole_outcome_changes` (not public); `history_total_kept` (geometry-baryon-constraints C1, drafted and checked); OC-2 `kept_totals_allow_absence` (drafted, checked, not frozen) |
| (C4) 3.5 separately | `SeparateMap` (public def); `some_map_iff_candidate`, `some_block_map_iff_candidate`, `shift_uses_own_space`, `dimension_replace_only` (not public); `separate_maps_obstruction` (SPECIFIC, flagged) |
| (C5) 3.6 at once, at all times | Document 5: `delayed_law_breaks_energy`, `at_once_from_energy`, `delayed_law_breaks_momentum` (public, REV-11), on HOLD-E (HYPOTHESIS); A3.4; registry 2.3; COL-10 owed |
| (C6) 3.7 domain | Document 10's `own_length_surface_of_every_observer` (public); COLLAPSE-DOMAIN (checked); the written form held here |
| (C7) 3.8 dependence | DERIVE-C2 (R1–R5) and DERIVE-C2-FDR (FDR-1–4, Lemma RO), each checked and fixed; OC-1 `collapse_changes_overlapped_odds`, OC-1b, OC-1c (placed, not public); OC-1d (i), (ii), OC-1e (frozen round 3, proved in scratch); corollary, companion, instance (scratch); `bridge_between_two_places`, `clock_eq_exp_neg_fdr_integral_path`, `clock_response_symmetric`, `joined_rods_scale_free` (public); `occ_joint`, `cross_term_eq_zero_iff` (public v1.2.0) |
| (C8) out of scope | registry 2.1; d1, d2 |

**Corrections and narrowings carried from the fixes** (FIX-DERIVE-C2, FIX-DERIVE-C2-FDR, FIX-ADDITIONS-1): all applied as the fixed derivations state them (page 7.1). The frozen `reach_levelset_continuation` is CHECK-FREEZE-ROUND3-A's stronger form (no closedness of Z); the page cites the frozen text. The corollary and companion are cited from the fixed scratch (`patterns_codex2\fix_c2_fdr\DeriveC2Fdr.lean`, local) because the copy inside TR is the pre-fix form.

**Where the page says less than its carriers: none that I found.** In the statement-by-statement pass I found four places where a first draft said less or more, and corrected each before the final build: (a) claim (C5) had dropped Theorem B's condition "after a change the earlier state does not fix, wherever that change alters, by more than one common acceleration, ..." (it was wider than the carrier; put back); (b) claim (C7) did not name the odds' form, OPT-PLACE, FILTER-KEPT and Corollary A3 (put back); (c) R3 (ii)'s exact difference of the odds (`volumeOdds_sub`) and (d) R1 item 4 (GEO 3.5's candidate, conditional) and R4 at full strength "under either placing" had been left out (added to 3.8 (i), (iii), (vii)). Words chosen narrower than the files for the word list only, meaning unchanged: "a change in a body" for "one body" (number test), "the principles draft" for its version number.

## 3. Owed items, each with its holder (all in `OPEN_PROOFS.json`)

OC-1d (i), (ii), OC-1e: placement and one Lean review (the Lean writer; after the minimum-chain audit). `reach_no_interior_of_change`, `reach_levelset_no_interior_placewise`: a freeze decision (the companion still needs a second party's check); the audit may find the corollary ONE-LINE. `odds_unchanged_iff_reach_const`: no new proof, apply the placed OC-1. OC-2: freeze on `TotalsKept.weightedTotal` (correction D6), then place. `history_total_kept`: its holder `geometry-baryon-constraints`. The curvature-invariance statement for SCALE's curvature row: to write, physics proof first (DERIVE-C2-FDR §17 item 3; likely ONE-LINE). Owed derivations: the rulers of the side that is not round (Document 6, T8.6); which local factor the odds read (CARRIER-VOL vs Γ_s; E6 (i) decides); A4 (the author's; object-geometry's motion between collapses); the response kernel (Document 6, RULERS_FROM_CYCLES Q5); COL-10 (objects-framework D4, DERIVE-T); N5 (d2, set aside); whether a given wave lies in E (GRN-OPT); the chance premises (wf-born-rule, CHANCE-LOCAL); physics derivations for the six cards (a8). Reviews, not proofs: the gate audit of the collapse modules (a2), the Lean review of `Patterns/Round2/ObjectCollapse.lean`, publication (B10), the library readme's section (a7).

## 4. Every premise the page uses, labelled for the open-proofs batch (the author's ask of 6 December: no premise leaves out Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A3.1–A3.4, A3 item 5 | JUST IS (the author's AXIOM; not on the registry as an entry, it is the axioms page) | the Collapse obeys it (registry 2.1); neither derives it, by design: "nothing derives conservation from the collapse" |
| The collapse occurs (registry 2.1); at all times (2.3) | JUST IS (registry 2.1, 2.3) | the Collapse itself |
| NEAREST, "as finely as granularity allows" (2.2) | JUST IS (registry 2.2, the author's AXIOM label) | Collapse with Granularity |
| ChanceMerge, ChanceNonneg, ChanceCertain | DERIVABLE in part (ChanceCertain from ChanceMerge and SUM-ONE, wf-born-rule C5); ChanceMerge a JUST IS candidate (beside registry 2.1), for the author's word | the Collapse (its odds), over Granularity's passing options |
| ROLLS-OCCUR at the input | JUST IS (registry 2.1, first clause), its formalization UNTRACED | the Collapse |
| SEPARATE | DERIVABLE candidate (FREE BY RESULT already shows per space = per dimension); otherwise the author's premise | the Collapse acting on each space; Granularity's "no finer than an internal space" (registry 2.2, second clause, no mathematics on file) could carry it |
| The outcome forms; ONLY-S; `Roll` | owed (N5, d2); A3 constrains them | the Collapse (its outcome), with Granularity (which outcomes pass) |
| GRN-OPT, `passes`; OPT-PLACE; FILTER-KEPT | DERIVABLE (Granularity's definitions, to finish) | Granularity |
| A top frequency (K-X.13); A5 | OBSERVATION fixes the frequency (an anchor); A5 UNTRACED, DERIVABLE candidate | Granularity |
| The odds' form; REGION-ACTION; P-AA-SAMPLE | DERIVABLE candidate (wf-born-rule) | the Collapse's odds with the Geometry's volume |
| P-WAVE-KEPT | DERIVABLE candidate (the motion between collapses), OBSERVATION decides (E6) | the Geometry; the Collapse sets where each step starts |
| MEASURE-KEPT | IMPORT | — |
| CARRIER-VOL; CS-P15 for several bodies | DERIVABLE candidate; OBSERVATION decides (E6 (i)) | the Geometry (rulers), the Collapse (its unit of volume) |
| DRAW-AFTER | DERIVABLE candidate once the tick is defined | the Collapse (the tick, COL-20) with Granularity (the least tick, object-granularity 3.5 (v)) |
| Law (T), the bridge, D0-A | DERIVED (Document 6) from A3.1, A3.2 and H-P (HINT) | the Geometry |
| SCALE | DERIVED per reading; for the rulers of the places owed (T8.6) | the Geometry |
| P13 and its place-by-place reading; DMU | DERIVABLE candidate | the Geometry with the Collapse (where a wave's amount sits) |
| JOINT | DERIVABLE candidate | the Collapse (joint outcomes) |
| HOLD-E | IMPORT-like HYPOTHESIS (Document 5's), never settled | the open-proofs workflow's first candidate insight asks whether the Collapse and Granularity carry "at once" without it |
| COL-13 | HINT (settled 17 October) | the Geometry |
| AN14 | OBSERVATION | — |
| A's units | DEFINITION | — |

## 5. The checks (read every hit)

- `tools\check.py`: PROBLEMS 0 (117 public Lean links at their tags, 25 declarations, each line a declaration of that name; 89 working-copy links; 157 local links; ids unique; E1 to E7 with five parts each; hypotheses tables in 3.2 to 3.8; no message number). Its word section passes; reported only: "agree" (14, each a check's verdict word or "the two descriptions agree" in a bridge), "rods" (2), lowercase c (as K = c, the factor, not the speed of light).
- `check_quotes.py`: 37 quotations of the author, 37 found in the archives.
- `check_words.py`: 0 in our own sentences (15 Lean names holding "rule": the id `wf-born-rule` in code).
- `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 1. The one VALUE is `n = 3` inside the Lean statement of `separate_maps_obstruction` (Appendix C), a statement on one pair event: the number test is right to flag it; the page labels it SPECIFIC, with its general form (SEPARATE with `shift_uses_own_space`) and the gate audit a2. Numerals apart: 1 599, read by sampling (exponents, section numbers, dates, release tags, labels).
- `check_local_links.py`: 157 local links, 0 problems.
- `check_L.py`: 10 region mentions of L, every one beside the no-difference sentence.
- Render: 14 blocks in light and dark (Edge headless), animations stopped so each figure shows its final state; looked at figures 1 to 5, the top, Sections 4 and 3.8 in dark: readable in both themes. Two label overlaps in figure 5 were found and moved.

## 6. For the author

The page for the Collapse is up as a working draft. It says what the Collapse is, what it keeps and where it acts, all from proofs and derivations already on file. Your idea that a collapse makes everything dependent is carried this far: where the odds read the clock rate, a collapse changes, at once, the odds of exactly those other particles whose options do not all sit on one level set of the change of f · dr, and on every reading of the rulers we have tested no such level set holds any region, at any distance (no size is claimed). Three things are told, not asked. (1) The title does not say "every wave it overlaps": the excluded set is named exactly but not shown empty, so the title says the exact form. (2) Under the other reading of your question A4 (MEASURE-KEPT, imported from textbook quantum mechanics) a collapse changes no other particle's odds at its moment; this reads against your words of 1 December, rests on an import, and decides nothing. (3) Three Lean statements are SPECIFIC and flagged, each with its general result.

## 7. For Codex

Pure mathematics that passes the division's test, for after the minimum-chain audit: OC-1d (i), (ii) and OC-1e placement drafts (frozen statements); OC-2 on `TotalsKept.weightedTotal`; the curvature-invariance statement (mean and Gauss curvature of the level surfaces of f and c·f agree). Sources: DERIVE-C2-FDR section 13, the frozen rows, this page's Appendix D.

## 8. Tokens

As best I can tell: about 230 000 tokens of context by the end (the brief's files, the SPEC, the two derivations, the Lean statements, the model tools, and seven render images), with about 70 000 tokens written (the parts, the tools, the open-proofs list, this hand-back). Each tool call re-reads the context, so the billed total is several times the context; I cannot read the exact figure from inside the run.
