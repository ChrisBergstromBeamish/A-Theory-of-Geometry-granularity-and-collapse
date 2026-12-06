# BUILD-wf-born-rule · hand-back

**State:** DONE, Sunday 6 December 2026, first pass of the page built and checked (times by `date`; started 06:46 PST, page first built 07:09 PST, this file written from 07:18 PST). THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE read; the brief `specs\BUILD_WAVE_1_MESSAGE.md` whole, with its section "The open-proofs list" added during the build (done: `OPEN_PROOFS.json`, 42 rows, and the premise labels below). The page: `docs\wf-born-rule\wf-born-rule.html` (self-contained; light and dark). Checks: `check.py` PROBLEMS 0; `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 0, VALUE 0; `check_local_links.py` 0 problems; `check_quotes.py` 20 quotations of the author, 0 not found. Renders in light and dark looked at (headless Edge). No sub-agents; no `lake` command; nothing written outside `docs\wf-born-rule\`. Next: the project manager publishes; the review (T8) and its one edit round when the wave reaches them.

## What was built, and where

- The page: `wf-born-rule.html`, built by `tools\build.py` from `parts\p00_head.html` to `parts\p11_tail.html`. The build fills the Lean links from the files themselves (the line of each declaration read at the release tag, or in the clone of the index repository), draws the frames of Figures 2 and 3, and copies Appendix C's Lean statements from their files character for character.
- The tools, adapted from `GR-Dec 3\doc3\tools\` with this document's names: `build.py`, `check.py` (checks (a) to (l), listed in its header), `check_quotes.py`, `render.py`, `pagetext.py` (copied unchanged). `extract_cards.py`, `make_exhibit.py` and `verify_cards.py` were not copied: this page has no exhibit, and Appendix C is copied from the Lean by `build.py` itself.
- `OPEN_PROOFS.json` (42 rows), written by `reviews\BUILD-wf-born-rule_work\make_open_proofs.py`.
- Check outputs and renders: `reviews\BUILD-wf-born-rule_work\` (`CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_links.txt`, `page_visible.txt`, `build_log.txt`, `renders\`).

## The title, and why it is that strong

"The Odds of the Collapse Are Each Option's Share of Physical Volume Exactly Where the Action of Each Part Is Its Physical Volume; Where the Physical Volume a Wave Gives Each Place Depends on Its Size There Alone and Its Total Does Not Change as It Spreads Freely, That Share Is the Square of the Wave Function; and It Rises With the Curvature."

It is the SPEC's F.1 title, unchanged; every clause has a carrier at that strength:
- "exactly where the action of each part is its physical volume": C3, an equivalence for every filter (REGION-ACTION, one common positive multiple); the check: AGREE · GENERAL.
- "that share is the square of the wave function": SQ-D on LT-P17a, LT-P17b and REG0 for every motion that keeps the norm and spreads (the derivation's 5.4, checked AGREE · GENERAL; its core `linear_of_norm_keeping_spreading` frozen and proved for every d ≥ 1); or Schrödinger's motion through the second paper's E1 to E9 (HINT until rebuilt). Both conditions stand under the title in the claim box.
- "it rises with the curvature": C1-G for every two families of physical volumes, every metric (AGREE · GENERAL); in the local factors on P-WAVE-KEPT.
It is not stronger: every premise the clauses need stands under the title ("Conditions" in the claim box), each at its label. It is not weaker: the derivation's strengthenings (every metric, P-AA-ISO dropped, C5 as an equivalence, only ratios of local factors, REG0 needed on the class) are all on the page.

## Each claim with its carriers

| Point | Claim (Section 3 gives it exactly) | Carriers |
|---|---|---|
| 3.1 | J = V\|ψ\|² on LT-P17a, b and REG0, every motion with NORM and DISP, every d ≥ 1; Schrödinger's motion in the class; B24's in it with NORM by its D1 (HINT until rebuilt) and DISP shown in three distance coordinates; without REG0 only c₋n ≤ G ≤ c₊n and REG0 cannot be dropped; AA_2_3's power family gives β = 1 without REG0; the route E1 to E9 (HINT) | ODDS_GENERAL 5.1 to 5.7; CHECK-ODDS V14, V15, V17; cores `linear_of_norm_keeping_spreading`, `integral_comp_near_of_small`, `cubic_leading_coeff_eq`, `integral_dilation_mul_periodic_log` (FROZEN.json: verified 4 December 18:03); `total_kept_by_dilation` (P4); `AA_2_2`, `AA_2_3`, `AA_2_10` (public) |
| 3.2 | VOL-SPLIT for every metric; C2-G on P-AA-SAMPLE; C2 on OWN-ON-RULERS; every curvature enters and adds in the logarithm; P-WAVE-KEPT and MEASURE-KEPT in readings; the sum of readings and A3.2; w = 1/f and w_i/w_j = exp((W_i − W_j)/C²) on SA-4's form | ODDS_GENERAL 2.2, 2.4, 2.5, 4.3; CHECK-ODDS V4 to V8, V12; cores `sqrt_det_eq_sqrt_det_inv_mul_mul`, `sqrt_det_inv_mul_sq_smul`; scratch `vol_split`, `odds_from_local_rulers`, `iso_instance`; public `odds_eq_share_of_physical_volume`, `iso_on_local_rulers`, `held_volume_factor`, `bridge_between_two_places` |
| 3.3 | C3 for every filter; P-AA-SAMPLE a theorem on REGION-ACTION; region odds; own-share agreement exactly at the mean factor; C6 and its gate note; the action half on DERIVE-OPT's definitions; the volume half UNTRACED; C3's finite bins lose nothing the odds read | ODDS_GENERAL 4.1, 4.2, 4.4, 9; CHECK-ODDS V10, V11, V13; DERIVE-OPT section 7, CHECK-DERIVE-OPT S12 (corrections applied); core `div_sum_eq_div_sum_iff`, `tsum_sq_norm_repr`; scratch `odds_join_iff_filtered`, `regionAction_of_oneReading`; OPT-3 `action_of_restriction`, `option_regions_iff_volume_half` (frozen 6 December 06:38); OddsJoin.lean and DefinedOptions.lean (proved, not public) |
| 3.4 | C1-G for every metric; on p w; only ratios enter; the exact difference; the centre's offset; the table of common specific cases | ODDS_GENERAL 2.3; CHECK-ODDS V1 to V3; cores M1, M1b, M1c; scratch `share_lt_share_iff`, `odds_lt_odds_iff`, `odds_strictMono_general`, `flat_instance`, `volumeOdds_const_mul`; public `odds_gt_flat_iff`, `centre_eq_odds_mean`, `offset_eq` and the `curved_*`, `slower_clock_*` instances |
| 3.5 | SUM-ONE ⟺ ChanceMerge ∧ ChanceCertain; with ChanceNonneg h = id on [0, 1]; ChanceRule_goal ⟺ SUM-ONE ∧ ChanceNonneg; what SUM-ONE is made of; CHANCE-LOCAL not yet understood | ODDS_GENERAL 3; CHECK-ODDS V9 and P1; cores M5, M5b, `addUnit_family`; scratch `chance_eq_share_of_sumOne`, `sumOneWaves_iff`; public `chance_eq_share`, `additive_unit_interval_linear`, `one_unit_outcome_is_placement` |
| 3.6 | the chain L1 to L6; on its premises the Collapse's odds are p̃ w; region odds; Σ_B\|ψ\|² with every local factor one | the above; the SPEC's 3.6, brought up to date with DERIVE-OPT |

## Where the page says less than its carrier

None that weakens a result. Two things are on file and deliberately not repeated, neither a result: the derivation's toy calculation (5.8; not load bearing, listed to the author); and the derivation's raw member counts of the check's random trials. Where the page adds a condition, the carrier states it: B24's NORM rests on D1 (HINT until rebuilt, THEORY_COMMON 2a; CHECK-ODDS K14); the route E1 to E9 is the second paper's (SPEC 3.1: "HINT until rebuilt"); `regionAction_of_oneReading` is equivalent to its conclusion with the reading free (CHECK-ODDS's gate note); `AA_2_10` is "certified conditional on" its hypothesis (its own docstring).

One place where the page is stronger than the SPEC, carried: the SPEC's list of things not yet understood had "options as places" (its item 6) open; DERIVE-OPT (checked, corrections applied; frozen 6 December 06:38) now makes OPT-PLACE, PART-RESTRICT and WAVE-ON-PLACES definitions and the action half of REGION-ACTION a theorem. The page carries that at its state (frozen; proved in DERIVE-OPT's working file) and keeps what DERIVE-OPT leaves open (the volume half; the profile's change with the measure; CANON-PROFILE named, not used; the local factor of an option with wholes at different places).

## Owed items, each with its holder

| Item | Holder |
|---|---|
| Freeze of the physics statements of C1, C2, C3, C5, C6, C8 (and `volumeOdds_sub`, `chanceRule_goal_iff`) | the project manager (T3), then the Lean writers of ROOT-G and ROOT-L |
| Placement and review of the 14 cores of `freeze_cores\OddsCore.lean` (proved, verified 4 December) | the Lean writer; a reviewer (T5) |
| C7's physics statement `square_from_dispersion`; its instances `schrodinger_norm_disp`, `b24_norm_disp` (van der Corput's lemma may be missing from Mathlib) | the Lean writer, after the core is placed |
| C4 `square_from_local_conserved_volume` (E3 to E8 not in Lean) | the Lean writer; its derivation, the second paper's E1 to E9, to be rebuilt (DERIVE) |
| OPT-3 (`action_of_restriction`, `option_regions_iff_volume_half`) and the bins lemmas | `object-granularity` |
| Publication of OddsJoin.lean and DefinedOptions.lean | the collapse library's next release (project manager) |
| One definition of the odds across the two Lean roots | the author's question B10 |
| The wave's motion beside other bodies (decides P-WAVE-KEPT) | the author's question A4 |
| The volume half; LT-P17a, b; REG0; CHANCE-LOCAL; the exclusivity's leaves; the profile and the measure; the joint metric; the local factor of a multi-whole option; the comparison deciding E1 under B24's motion; B24's D1, D2 rebuilt; van der Corput read at its source | owed derivations: `OPEN_PROOFS.json` rows with state "owed derivation" (14) |

## The premises, labelled for the open-proofs list (the author, 6 December: no premise leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| LT-P17a: the physical volume is one function of the intensity at every place | DERIVABLE candidate | Granularity could: its packet action is ∫\|ψ\|², so a physical volume that is V times the action, place by place, is LT-P17a. Not derived. The Collapse: no (it acts at collapses only). |
| LT-P17b: its total is positive, finite and kept by the motion | DERIVABLE candidate | Granularity could: the packet action is kept by the free running between collapses (GEO-X-20); with the volume half, LT-P17b is that. Not derived; LT-P17b is not A3's amount of energy (no file joins them). The Collapse: keeps content at each collapse (registry 2.1), not between. |
| REG0: G(n)/n → V at zero intensity | DERIVABLE candidate (no carrier on file) | Granularity possibly, through the volume of a faint packet; nothing on file shows it. The Collapse: no. |
| LT-P16: Schrödinger's free motion | IMPORT | Granularity carries NORM (the packet action kept); the spreading would come from the Geometry (B24) or an observation (A4). The Collapse: no. |
| B24's G1, G2, G3 (with O), G5's second half | DERIVABLE candidates (readings of the Geometry) | G3 (a free body keeps its momentum): the Collapse and Granularity could, since momentum is derived from them (the author's standing word); the rest are the Geometry's. |
| B24's G4 (p = ħk) | OBSERVATION | Granularity's unit ħ (registry 3.1) anchors it; to be read at a primary source. |
| B24's G5 first half (every frame valid) | HINT, a law on the law list (not one of the four kinds until traced) | neither, as written |
| B24's G6 (the Lorentz form) | IMPORT (anchored on observations, not read at a primary source) | neither |
| P-AA-SAMPLE | DERIVABLE (a theorem on REGION-ACTION and the chance premises) | the Collapse (its odds) with Granularity (the action) carry it, on the volume half |
| OWN-ON-RULERS = P-WAVE-KEPT in readings | OBSERVATION decides, or DERIVABLE from the Geometry (A4) | Granularity possibly: the action of a part is the same number for every observer on a platform (the derivation's 4.3), which could fix which share other bodies leave; not shown. The Collapse: no. |
| MEASURE-KEPT | IMPORT (quantum mechanics on a curved space); nothing rests on it | — |
| The volume half of REGION-ACTION | DERIVABLE candidate | the Geometry with Granularity (CANON-PROFILE: the profile is the canonical form whose action is the packet action) |
| D-1 to D-10; c5 | DEFINITION (outside the four kinds: they assert nothing) | Granularity (options, the filter), the Collapse (the part at an option), the Geometry (c5) |
| ChanceNonneg; the additivity of exclusive chances | DEFINITION | — |
| The collapse occurs | JUST IS: registry entry 2.1 | the Collapse |
| The exclusivity of the outcomes (its leaves FIBRE-DATA and others) | DERIVABLE candidate | Granularity (whole units, the standing-wave axiom) and the Collapse (it moves content, never removes it) |
| CHANCE-LOCAL | JUST IS candidate (it would join entry 2.1: it is how the Collapse's roll treats a share; only the author adds an entry), or DERIVABLE from the Collapse with Granularity | the Collapse |
| GRN-2, the packet action | DERIVABLE (DERIVED on spin's A1 to A3, UNTRACED inputs) | Granularity |
| A3.2 and the clock rate's definition | the axioms of conservation, and a DEFINITION (outside the four kinds) | — |
| SA-4's form; Document 6's bridge | DERIVABLE (derived and reviewed: `bridge_between_two_places`) | the Geometry |

## The checks

- `tools\check.py`: PROBLEMS 0. Lean links 270 places, 74 names, 12 files: each opens its declaration (public files read at gr-site-v2.26.0 and v1.2.0 with `git show`; the index repository's clone is at origin/main). 37 document links resolve (index files in the clone; Document 6's `#p3-3` and the axioms page's `#SA-4`, `#A3-2` on the site's clone). Ids unique; 68 in-page links resolve; every 3.k has its hypotheses table and a "Carried by." line with a link; no box of a worked example or toy calculation; no message number; no local path; the author's Section 1 text word for word against his archive (the second "For a Child" text of the message of 24 November); the title equal to `build.py`'s. Words: none of the brief's list in our own sentences; "spreads" (23) reported, read as the free motion of a wave, never a change that arrives; "agree" (23) reported, all the check's verdict word AGREE or "the two odds agree exactly where".
- `GR-Dec 3\project\tools\check_words.py`: 0 in our own sentences (5 in Lean names: `ChanceRule_goal`; 3 in the author's quoted words).
- `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0; apart: quoted 57, transitive 1 (the four values of the radius in `cubic_leading_coeff_eq`), numerals 915 (section numbers, dates, exponents, the Lean of Appendix C). Fixed on the way: "no step is an approximation" became "every step is exact"; "one metric read by one observer" became "the same metric, read by the same observer"; "the three objects" became "the Geometry, Granularity and the Collapse"; "n = 0" and "v0.6" reworded.
- `check_local_links.py`: 68 local links, 0 problems (307 web links, checked by `check.py` (a) and (b)).
- `tools\check_quotes.py`: 20 quotations of the author, all found in his archives.
- Renders: `renders\light_*.png`, `renders\dark_*.png` (the top, the block on established physics, the four figures, 3.1 to 3.6, Sections 4 and 5, Appendix C), looked at. Fixed after looking: Figure 1's box text ran past its box; Figure 2's left panel showed only the widened profile (a dashed profile at the start added) and its labels overlapped; Figure 3's local-factor curve was too flat to read and its label sat on the curve. The final build's changed blocks (Figure 3, 3.3, Section 5) were shot again (`render.py fig3 p3-3 s5`) and looked at; the other shots are of the build before the last text edits of 3.3 and Section 5, which changed no layout.

## For the author

This page answers the index item "the probability as the square of the wave function, from the Collapse and M3,1" with what is on file today, and derives nothing new. In plain words: if the room a wave takes up at each place depends only on how strong the wave is there, and the total room never changes as the wave spreads, the room must be the square of the wave; the Collapse's odds are each option's share of that room exactly when each part's action matches its room; and curvature makes the room bigger, so "the higher the curvature, the more likely the collapse" holds for every arrangement. The premises the result still stands on are named under the title; the one that decides whether other bodies' curvature multiplies the odds is the wave's motion beside other bodies, your question A4, already with you. One result reads against your words only under an imported premise (MEASURE-KEPT): it is reported as an alarm on the page (7.6), not asked. No new question.

## Tokens

As best I can tell: about 230 000 tokens of files read (the SPEC, the derivation and its check whole, the brief's read-first files, the model's tools and parts, DERIVE-OPT by its parts, the Lean by grep), about 65 000 tokens written (the parts, the tools, this file, the open-proofs list), and about 25 000 in rendered images. Counting the context re-read at each step, the run used roughly 4 to 6 million tokens in all.
