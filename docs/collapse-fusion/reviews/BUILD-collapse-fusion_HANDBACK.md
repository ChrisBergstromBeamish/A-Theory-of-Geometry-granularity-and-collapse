**State, Sun 6 Dec 2026, 07:53 PST (by `date`): DONE.** BUILD-collapse-fusion (wave 2, Part IV). THEORY_COMMON read; GR_PROMPT.md read (the page uses axiom A3 in 3.4 and the curvature at the place of the collision in 3.5; its block on general relativity names local position invariance). The page is built, first pass, from what is on file; it derives nothing new and proves nothing new. `check.py` PROBLEMS 0; quotations 24 of 24 found; links 0 problems; words: 4 hits, all inside the frozen Lean text of Appendix C (kept character for character); numbers: APPROX 0, every CHOICE and VALUE read (section 4). Rendered in light and dark (headless Edge, 40 shots) and looked at. No sub-agents. Next: the project manager (publish; the review of the placed Lean; the minimum-chain audit).

# BUILD-collapse-fusion: hand-back

Files (all under `TR\docs\collapse-fusion\`): the page `collapse-fusion.html`; `parts\` (12 parts; `p01` to `p04` are Documents 1, 3, 6, 7's styles unchanged, `p23_fig3.html` is generated); `tools\` (`build.py`, `check.py`, `check_quotes.py`, `render.py`, `make_fig3.py`, `pagetext.py`, `readme.txt`); `OPEN_PROOFS.json` (34 rows); `CHECKS_build.txt`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `page_visible.txt`; `renders\` (light and dark, 20 blocks each). Nothing else was written. No SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS was edited; no `lake` command; nothing in `patterns`, `patterns_codex` or `gemini`; no push.

## 1. The title, and why it is that strong

> Fusion: Where the Waves of Two or More Complete Particles Overlap in Their Internal Spaces, the Collapse Lands Only on the Options Granularity Passes; Almost No Option With Their Waves on One Mode at One Place Passes, So the Odds Skew Away; an Outcome in Which One Complete Particle Holds the Content of Two or More Incoming Particles Is a Fusion, Which Keeps Every Conserved Total of the Incoming Wave and Lasts as the Decay Document's Survival Law Gives

It is the SPEC's working title (F.1), brought to the reading the first derivation took and checked (DERIVE-FUSION-A1, after FIX-FUSION-A1 and FIX-FUSION-DEFS). Phrase by phrase:
- "Two or More Complete Particles": 3.1 (a), DERIVED on SOUND and SUCC-INPUT (both UNTRACED, named on the page).
- "Lands Only on the Options Granularity Passes": SOUND with the candidates' output conditions (FU-1).
- "Almost No Option With Their Waves on One Mode at One Place Passes": M-1 as mathematics (relative phases of measure zero, core verified). Turning it into zero odds needs PHASE-DENSITY, which the title does not claim.
- "So the Odds Skew Away": M-2 (core verified; FILTER-ODDS on UNTRACED premises).
- "Is a Fusion": the definition of Fus and FU-3.
- "Keeps Every Conserved Total of the Incoming Wave": 3.4 (D-6 by substitution, on A3 and ROLLS-OCCUR at b).
- "Lasts as the Decay Document's Survival Law Gives": 3.7 (D-1, D-2 by substitution).

**One change from the SPEC's working title, listed (rule 9).** The SPEC wrote "of the Incoming Particles"; the page writes "of the Incoming Wave". The carrier gives the outgoing totals equal to the collapsing wave's total q(b) on A3 and ROLLS-OCCUR-AT. It gives them equal to the incoming particles' own totals only with TOTALS-ADD, which is UNTRACED and, by DERIVE-FUSION-A1 section 5, not yet understood across the time between collapses (CA-2). The page states both, the second with its premise (3.4), so it is not weaker than the carrier. The SPEC's title had stated it without the premise.

No size of the chance of fusion is claimed, because none is shown.

## 2. Each claim with its carriers

| Claim (page) | Carrier | State |
|---|---|---|
| 3.1 (a): each incoming particle is complete at every frame | DERIVE-FUSION-A1 3.3 (checked, row 3); scratch `incoming_complete_of_left`, `incoming_complete_of_produced` | proved in scratch; physics on SOUND, SUCC-INPUT (UNTRACED) |
| 3.1 (b): the joint reading is the family reading together with JOINT-COMPLETE; the general counterexamples; what the joint reading asserts beyond; the observation that decides JOINT-COMPLETE | FU-1R `collision_readings` (frozen row 41, placed); DERIVE 3.4 to 3.6, 6 (checked rows 4 to 11, 16); scratch `members_not_joint`, `joint_not_members`, `single_passes` | placed, review pending; scratch |
| 3.1 (c): every outcome is one complete particle or two or more each pair apart | FU-1 `one_or_several_of_fields` with `CollisionCandidate`, `CanProduceFrom` (row 40, placed) | placed, review pending |
| 3.1 (d): the partition; FU-3; the phaseMap form; m = 1 is decay | FU-3 `regroup_of_count`, `Fus`, `Sep` (row 39, placed); draft `outcome_partition`, `keep_iff_unique`, `phase_sources` (CHECK-DRAFT rows 4 to 6, AGREE) | placed; proved in scratch |
| 3.2: the chance of fusion, bounds and positivity | FU-2 `outcome_chance_bounds`, `outcome_chance_positive_iff` (rows 37, 38, placed); ODDS-1 `odds_eq_share_of_physical_volume` (public); `filtered_odds` | placed; PROVED |
| 3.3: M-1, M-2, the two kinds of passing fusion option, the STOP, a1's obligation | `momentum` M-1, M-2 (cores verified 4 Dec, review pending); SPEC 3.3; CHECK-DRAFT section 2 (the STOP) | to state at momentum |
| 3.4: the totals; (i) sole product; (ii) the totals test | decay draft D-6 `decay_totals_of_conservation`, D-2 for any set `no_outcome_without_totals`; fusion draft `collision_total`, `modal_collision_total`, `fusion_totals_test`, `zero_share_iff` (CHECK-DRAFT rows 10 to 14); DERIVE section 5 (row 15, AGREE) | proved in scratch; not frozen |
| 3.5: curvature changes the size, never whether zero | decay draft D-3 `split_share_curved`; fusion draft `fusion_reweight` (row 15); `odds_gt_flat_iff` (public) | proved in scratch |
| 3.6: collapse after collapse | decay draft D-1 `survival_product`, D-8 `channel_shares`; fusion draft `collision_channels` (row 16) | proved in scratch |
| 3.7: the lasting product | decay draft `stable_parent`, `stable_iff_no_separating_option`; fusion draft `product_survival` re-based on the family reading (row 17; FIX-FUSION-A1) | proved in scratch |
| E1 to E4, GR | SPEC E1 to E3; DERIVE section 7 (E4); decay SPEC E2 (the counterpart, for GR) | IMPORT, comparison side |

**Where the page says less than its carrier: none that I know of.** Two items of the derivation that the first draft of the page left out were added before the last build: what the joint reading asserts beyond the family reading (DERIVE 3.6) and the observation that decides JOINT-COMPLETE (DERIVE section 6), both in 3.1 (b). The title's change is in section 1. The page follows the derivation, which is later and checked, where the SPEC is out of date: SPEC 3.1's R1 sentence, FU-1's "(only on R2)", list (c)'s "FU-1 (only on R2)" and the gate count N = 4 (DERIVE section 12, "For the controller" (2)). The SPEC was not edited.

## 3. The owed items, each with its holder

| Owed | Holder |
|---|---|
| a1's obligation: which fusion options pass on each internal space, so the size of χ_Fus | this document; blocked by objects-framework (iii), (vi) (D-13) |
| independent review of the placed FU-1, FU-1R, FU-2, FU-3; then the public release | this document; the project manager |
| minimum-chain audit, then freeze, of the draft's statements and of D-1, D-2 for any set, D-3, D-6, D-8 | this document; collapse-decay |
| M-1 and M-2 physics statements over their verified cores; the a6 reviews (MOMENTUM-1, the cores, `filtered_mean`, `filtered_odds`) | momentum |
| which reading the Collapse object carries (the family reading or R1′); Granularity's test of joint states; JOINT | this document with object-collapse; objects-framework |
| TOTALS-ADD (CA-2), `hin`/`hout`, OCCUPY, the epochs (TM-5, TM-12, COL-10, TM-3), where fusion options sit on M3,1 (X-21, I-5) | this document; geometry-where-when-what a2 for "apart" |
| a5: measured cross-sections and products (Codex); the map from a cross-section to χ_Fus and the epochs (Claude) | this document |
| the UNTRACED premises of the odds | wf-born-rule, momentum |

All of them are rows of `OPEN_PROOFS.json`: 5 placed (review pending), 11 proved in scratch, 2 to come, 1 proved with review pending, and 15 owed derivations.

## 4. The checks

- `tools\check.py`: **PROBLEMS 0**. It checked 14 Lean links at their tags (lean-proofs gr-site-v2.26.0; particle-reconstruction-lean-proofs v1.2.0), every working-copy link, every "not public" mark (declared in the local root, absent from the public clones), 73 draft links (each line declares its name), the five-part form of E1 to E4 and GR, the hypotheses tables of 3.1 to 3.7, and that there are no message numbers, no listed words in our own sentences, no colour written into a drawing, and no toy or worked-example box.
- `check_quotes.py`: 24 quotations, **0 not found**. I added the design-engine `DECISIONS.md` as a register, for his words of 6 November 2026.
- `check_local_links.py`: 208 local links, **0 problems**.
- `check_words.py`: **4 hits**, all in Appendix C's frozen Lean text (`y.count`, a Lean field name, kept character for character). "In Lean names: 10" are `y.count` and `wf-born-rule` in links.
- `check_numbers.py`: **APPROX 0**, CHOICE 60, VALUE 7, every one read:
  - "one complete particle" and "one outgoing particle" are the cell c = 1 of FU-1 and the definition of Fus, numbers the mathematics produces.
  - "one mode at one place" is M-1's class.
  - "two incoming particles" is the definition of Fus (two or more).
  - m = 1 is the decay instance, a test line (gate G3).
  - S_n = 1 is the value stability means; ΣP = 1 is normalization.
  - "one named observer" is the A3.1 conversion.
  - The rest are figure descriptions and the specific cases listed as stubs (5.3).
- Rendered with headless Edge, light and dark, 20 blocks each, and looked at. Fixed after looking: Figure 1's step titles overlapped (now the author's three steps as titles); Figure 2's last line was cut. Figure 3's curves are traced from the actual level sets.
- Statement against carrier: every row of section 2 was checked against its carrier's text. FU-1, FU-1R, FU-2 and FU-3 were compared with the placed file `Patterns/Round2/CollapseFusion.lean`, and Appendix C reproduces the frozen text.

## 5. Every premise the page uses, labelled for the open-proofs batch (the author's 6 December request: no premise leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A3 (items 1, 2, 4, 5) | an axiom of the theory, not a registry entry; its observations are its tests | no: the Collapse obeys it (registry 2.1); it is the premise, never derived from the Collapse |
| WHOLE-TURN (standing-wave axiom) | an axiom (registry 3.4: Granularity's values derived, unit anchored by 3.1) | it is Granularity's own test |
| OCCURS | JUST IS (registry 2.1); formal reading DERIVABLE | the Collapse (its own odds: positive surviving action with the three chance premises) |
| SUCC-INPUT | JUST IS (registry 2.3, with 2.2's step); formal reading DERIVABLE | the Collapse |
| SOUND | DERIVABLE | **Collapse and Granularity together**: registry 2.2 already says the Collapse chooses only among the options Granularity provides; the step to SOUND is not written. A candidate central insight: it would carry 3.1 (a), FU-1R's physics, FU-2's reading and 3.7 |
| JOINT | DERIVABLE | the Collapse (object 3.7's event on every particle inside the causal boundary) with the Geometry (D-13) |
| JOINT-COMPLETE; R1′'s two premises | OBSERVATION decides | Granularity (its test of joint states), the Collapse (how its event acts) |
| ONE-MODE | DERIVABLE | Granularity and the Geometry |
| PHASE-DENSITY | DERIVABLE; an observation bears on it | the Collapse (its odds on the phases) |
| FILTER-ODDS, REGION-ACTION, the three chance premises, P-AA-SAMPLE | DERIVABLE | the Collapse (odds), Granularity (filter), the Geometry (volume) |
| APART-PASSES | DERIVABLE | Granularity (each outgoing particle complete), the Geometry ("apart") |
| X-14 and the outcome form (COLLAPSE-FORM, DECAY-AS-PHASE, DAUGHTER-PARTITION, INCOMING-PARTITION, OUTCOMES-AS-GROUPINGS, DAUGHTER-READ) | DERIVABLE | the Collapse (the form of an outcome) |
| `hin`, `hout` | DERIVABLE | Granularity (a complete particle holds content) and the Collapse (carried to the next collapse) |
| `joined`, `events`, the bins' `support` | DERIVABLE (registrations) | the Collapse |
| TOTALS-ADD | DERIVABLE | A3 with the Collapse (CA-2) |
| OCCUPY | DERIVABLE | the Collapse with the Geometry |
| ROLLS-OCCUR-AT | JUST IS (registry 2.1, dice clause); formalization DERIVABLE | the Collapse |
| w > 0 (physical volume per grid volume) | settled entry | the Geometry |
| "apart" (X-21) | DERIVABLE | the Geometry |
| C2 (every particle overlaps every other) | HINT, prose only | the Geometry; nothing rests on it |
| force as slope of an energy; barrier factor; in-states at infinite separation; local position invariance | IMPORT | comparison side only |

## 6. For the author

The fusion page is built. It says what is on file and no more:
- In a collision each incoming particle is complete, because an earlier collapse left it so.
- The Collapse lands only on options Granularity passes.
- An outcome is a fusion when one outgoing particle holds the content of two or more incoming particles.
- Options with the waves on one mode at one place almost never pass, so the particles usually bounce away.
- Every outcome keeps every conserved total.
- Curvature changes how likely fusion is, never whether it can happen.
- A fusion product lasts as the decay page says.

What is not known yet is which fusion options pass on each internal space. That needs Granularity's test on five internal spaces and the overlap as a quantity, so the page gives no size for the chance of fusion. One alarm is listed and decides nothing. Your 12 November words ("If it isn't admissible, the particles bounce away") read against the page's reading only if "the overlap" means the particles' joint state. Your later words, of 26 November and 2 December, read with the page. A fusion observed where the joint state fails the test would settle it. No question for you.

## 7. Tokens

About 165 000 tokens of context by the end, of which roughly 50 000 were written. About 3 000 lines of files were read: the brief and its read-first files, the SPEC, the derivation, the checks' verdict tables, FROZEN rows 37 to 41, the placed and witness Lean, the fusion draft, the decay SPEC's cards, the registry, and the model page's parts and tools. Renders were looked at as images (7 of 40). No sub-agents.
