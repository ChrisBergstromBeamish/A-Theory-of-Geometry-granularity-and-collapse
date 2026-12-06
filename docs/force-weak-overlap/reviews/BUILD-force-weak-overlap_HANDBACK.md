# BUILD-force-weak-overlap · hand-back

**State:** DONE, Sunday 6 December 2026, 07:16 PST (by `date`); final page built 07:17 PST, every check rerun on it. First-pass page of the index document `force-weak-overlap` built from its SPEC (state of 00:51 PST), in the article template's order; nothing derived and nothing proved that is new (G8: N = 0, S = 0, W = 0, T = 0). THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE.md read. The weak mechanism stays set aside (the author, 30 November 2026, and this morning); Section 7.4 lists every item it holds back, each with its holder (SPEC a6). The open-proofs list is written (`OPEN_PROOFS.json`, 20 rows). No sub-agents. No file written outside `TR\docs\force-weak-overlap\`. Next: the independent review (T8), then the one edit round; the project manager publishes.

**Files.** Page: `TR\docs\force-weak-overlap\force-weak-overlap.html`. Parts: `parts\` (12 files; the four style parts are Document 7's, unchanged). Tools: `tools\` (`build.py`, `check.py`, `check_quotes.py`, `a3_check.py`, `render.py`, `pagetext.py`, `readme.txt`; adapted from `GR\doc3\tools\`). Open-proofs list: `OPEN_PROOFS.json`. Check outputs: `CHECKS_build.txt`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_a3.txt`, `page_visible.txt`. Renders: `renders\` (light and dark, 18 blocks each).

## The title, and why it is that strong

*The Weak Nuclear Force as the Offset of the Collapse's Odds Where Particles' Waves Overlap: For Every Wave and Every Arrangement the Centre of the Odds Lies Cov(x, w·g)/E[w·g] From the Wave's Own Centre, Toward Where the Factor Rises and Away From the Options Granularity Removes, at Once and With No Energy of a Pair; How the Overlap Sets the Factor So That Nuclei Hold Is Not Yet Understood.* (The SPEC's F.1 working title; the index keeps the author's.)

- "For every wave and every arrangement ... Cov(x, w·g)/E[w·g]": 3.2 (i), carried by `filtered_mean` by substitution (PROVED, local root, kernel replay of its module 2 December, review pending, not public), on the odds of 3.1 (UNTRACED premises, listed).
- "Toward where the factor rises": F-2 (iii), a statement of mathematics fixed at `force-gravity-overlap` with a factor ≥ 0; its Lean is **to come** (not drafted; no row in FROZEN.json). The page says so in 3.2, Section 5 and Appendix B. This is the one clause of the title whose carrier is a fixed card rather than a proof; the SPEC put it in the title, and I kept the SPEC's title.
- "Away from the options Granularity removes": M-2, derived and checked (DERIVE-MOM, CHECK-MOM, EDIT-MOM), its core verified (FROZEN.json, 4 December 18:03 PST); the physics statement proved only in the derivation's scratch file.
- "At once and with no energy of a pair": 3.6 (A3.4; Document 5's Theorems A and B, reviewed REV-11, on their hypotheses).
- No stronger: that the overlap raises w (the older title's "toward the greater curvature the overlap makes") needs OVERLAP-ENERGY, set aside.

## Each claim, with its carriers

| Claim (page) | Carrier | State of the carrier |
|---|---|---|
| 3.1 odds = p w g / Σ p w g | `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff` (public, gr-site-v2.26.0); `filtered_odds`, `c3_odds_eq_f1_odds_iff` (local) | PROVED; premises P-AA-SAMPLE, REGION-ACTION + three chance premises, P-WAVE-KEPT UNTRACED; FILTER-ODDS-G UNTRACED for 0 < g < 1 |
| 3.2 (i) the offset Cov/E | `filtered_mean` (g := v, P₀ := p/Σp) | PROVED, review pending, not public |
| 3.2 (ii) to (iv) | F-2 `odds_centre_offset_every_wave` (`force-gravity-overlap`) | to come |
| 3.3 where the overlap is read | `geometry-where-when-what` 3.4, 3.5 (DEFINITIONS to write); c2, S-3 (to come); DERIVE-APART (checked and corrected: within own histories; equality not yet shown) | as stated |
| 3.4 (i) route (i) | A3.1 (`complete_amount`, reviewed), law (T) (Document 6, DERIVED on L1 HINT, L5 OBSERVED; `law_from_point_amount`, reviewed), C2 on `bridge_between_two_places` (reviewed); F-6 with DT-15 owed | OVERLAP-ENERGY set aside |
| 3.4 (ii) route (ii) | M-1, M-2 (`momentum`; derivation checked; cores verified); `wholeTurn_iff`, `wave_exists_iff_wholeTurn` (public) | physics statements to come / scratch |
| 3.5 (a) stability | `collapse-decay` 3.4 (D-1, to come); `separation_test` (PROVED, local); the substitution written out | a3: checked once (`tools\a3_check.py`, 4000 members, exact rationals, PASS) |
| 3.5 (b), (d) | 3.2 (iii); M-2; the author's words of 5 December (HINT) | constraints only |
| 3.5 (c) rest energies | `attr-amount-of-energy` 3.2; `signed_binding` (public, GENERAL); A3.1 | a3: checked once (PASS) |
| 3.6 at once, no carrier | `force-carrying-excitation` 3.3; `at_once_from_energy`, `delayed_law_breaks_energy` (reviewed REV-11); `particle-w` WZ-5, `particle-z` 3.8 | as stated |
| 7.3 what holds a nucleus (held here) | SERIES-ALIGN-8 FX1; the author's words of 30 November and 1 December | not yet understood; set aside |

**Where the page says less than its carrier:** none found. Two places where the page adds a condition the carrier implies, not a weakening: 3.5 (c) names the observer ("every amount read by the same observer on a platform", GR_PROMPT §4 and A3.2), and the claim box's item 4 states M-1's class with "every amplitude nonzero" as the card does. **Where the page could be read as wider than a carrier:** the title's "toward where the factor rises" (F-2, to come), said plainly at every place it is used.

**Applied from the SPEC's list (a):** a1 (Sections 1 to 3 and 6, Section 5 with each card's state), a3 (the two substitutions written out and checked once; the project manager may judge whether writing them is more than citing: they are one line each, as the SPEC's 3.5 (a) and (c) already state them), a5 (the stubs table, 5.3), a6 (7.4), a7 (the retired items, 7.10). **Not done, owed:** a2 (data at source: no nuclear value is read at its source on file, so none is used), a4 (the block on established physics read at its sources: the premises are stated in words as IMPORT; names and years are the SPEC's; no printed line is quoted).

## The owed items, each with its holder

1. a2 the observations of nuclei at their sources: this document (data task; Codex-eligible after 10 December).
2. a4 the textbook statements read in print: this document (Claude).
3. F-2 Lean: `force-gravity-overlap`. 4. F-4 with DT-16; F-6 with DT-15: `force-gravity-overlap`. 5. STUB:force-from-odds: `force-gravity-overlap`.
6. M-1, M-2 physics statements and review: `momentum`. 7. c2: `geometry-where-when-what`. 8. S-3: `unify-strong`. 9. D-1: `collapse-decay`.
10. The overlap's definition, "between", "apart" (converse not yet shown): `geometry-where-when-what`.
11. UNTRACED premises of 3.1 (P-AA-SAMPLE; REGION-ACTION and the chance premises; P-WAVE-KEPT; FILTER-ODDS-G): `wf-born-rule`, `momentum`. 12. ONE-MODE, PHASE-DENSITY: `momentum`. 13. OCCUPY and the separated labels of a nucleus: `collapse-decay`.
14. G_a of the spaces other than K_Q; K_S's test: `object-granularity`; `space-spin`.
15. Reviews and release of `filtered_mean`, `filtered_odds`, `c3_odds_eq_f1_odds_iff`, `separation_test` (not public): the project manager.
16. Set aside (d1, 7.4): (i) OVERLAP-ENERGY, this document; (ii) which route leads, fall-off, reach, this document; (iii) U-2's factor input, `unify-weak`; (iv) W-4 and the hand and channel strengths, this document, `attr-handedness`, `particle-w`, `particle-z`; (v) whether a weak overlap gives rise to any whole, `force-carrying-excitation` n4, `particle-w` w3; (vi) `attr-mixing` n4, n5, `geometry-baryon-constraints` n5; (vii) the candidates (D06's operator-valued overlap; II-forces §II-wF), this document.
17. The author's questions already on his list: A1 (which phenomenon), A4 (the C2 alarm), B15 (which file holds "stable").

## The premises the page uses, labelled (the author's request of 6 December: no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could the Granularity or the Collapse carry it? |
|---|---|---|
| A3.1 to A3.3 (the complete amount; a reading belongs to its observer; each observer's law holds the amount as read) | an AXIOM of the conservation laws; not on the registry; not DERIVABLE here | Neither, as the files stand: the registry's 2.1 runs the other way (the Collapse obeys conservation; "the collapse keeps everything" is a theorem from the axiom) |
| A3.4 every change acts at once | AXIOM; its at-once part DERIVABLE and derived (Document 5, Theorem B, on H1) | The Collapse could: registry 2.3 ("it happens at all times") is the candidate; not written |
| P-AA-SAMPLE; REGION-ACTION with ChanceMerge, ChanceNonneg, ChanceCertain | DERIVABLE (the task THEORY_COMMON 2a sets); JUST IS candidate if no derivation is found, on registry 2.1 (how the collapse works is out of scope) | The Collapse carries it by its nature (its odds); Granularity supplies the options (registry 2.2: "collapse can only choose between options that granularity provides") |
| P-WAVE-KEPT | DERIVABLE (the Geometry's rulers, physical volume) | The Collapse could (the wave between collapses, registry 2.3); not written |
| FILTER-ODDS (0/1, derived on UNTRACED premises); FILTER-ODDS-G | DERIVABLE | Granularity and the Collapse together (the pass share is Granularity's, the renormalised odds the Collapse's) |
| GEO-X-19 (w); g; v = w·g | DEFINITION | w is the Geometry's; g is Granularity's |
| A force is the offset (principles v0.6, F1) | DEFINITION (the author's words HINT) | The Collapse: the offset is of the Collapse's odds |
| The overlap's data; between; apart; inside a particle | DERIVABLE (definitions to write from the Geometry) | Granularity carries "Whole" (the whole-turn test) |
| FACTOR | DERIVABLE (UNTRACED today) | The Collapse could (one history per whole, registry 2.3); not written |
| The curvature is set by the rest-energy equivalent of every potential energy | HINT, the author's premise; JUST IS candidate, not on the registry ("For now, we don't know how the universe encodes the rest energy") | Neither on file; the author foreshadows a manuscript on how the rest energy is encoded |
| law (T): L1 (the point-amount hint), L5 | L1 DERIVABLE target (HINT today); L5 OBSERVATION | Neither |
| ONE-MODE | DERIVABLE (the internal space's vector space) | Granularity could (the standing-wave axiom tests the joint wave's turning) |
| PHASE-DENSITY | DERIVABLE (3.1's odds read over the phases are a share of volume, which has a density) | The Collapse (its odds) |
| OCCUPY | DERIVABLE, or JUST IS candidate (the Collapse object's C2, prose only: every object's wave is nonzero everywhere in the observable universe) | The Collapse |
| Every particle overlaps every other within the causal boundary | HINT; DERIVABLE from the same C2 once it is mathematics | The Collapse (with the Geometry's causal boundary) |
| Nuclei exist; some stable; finite sizes; rest energies | OBSERVATION (values owed, a2) | n/a |
| H1 of Document 5 | a HYPOTHESIS of Document 5 (not IMPORT, not derived) | Not on file |
| E1 to E4 premises; the GR premise (T_μν as given) | IMPORT (comparison side only) | n/a |

Unreviewed laws and imports the page rests on: L1 (HINT) under law (T); the UNTRACED premises above; the textbook statements on the comparison side only.

## Checks (all rerun on the final build, Sunday 6 December 2026, 07:17 PST; same results as below)

- `tools\check.py`: PROBLEMS 0 (53 Lean links each checked against its line at the release tag in the local public clone; 4 names marked "not public" confirmed absent from the public clones; ids unique; 25 in-page links resolve; the five E-blocks; the six hypotheses tables; no message number; no forbidden word in our sentences; four figures with title, no hard-coded colour; no toy or worked-example box).
- `tools\check_quotes.py`: 27 quotations of the author, 27 found word for word in his archives.
- `tools\a3_check.py`: ALL CHECKS PASS (3.5 (a) and (c), 4000 members each, exact rationals).
- `project\tools\check_words.py`: 0 in our own sentences (9 hits inside the id `wf-born-rule`, in code).
- `project\tools\check_numbers.py`: APPROX 0; CHOICE 1, read: "two bodies" in the stubs table 5.3, the class of the SPECIFIC Lean `skew_away`/`one_condition` that leaves with a stub (gate point 9), not a step of ours; VALUE 5, read: all five are the version label "v0.6" of the principles (a label). Numerals 863 reported: the number words were read one by one (routes, readings, labels, the classes of the SPECIFIC statements, the C1 alarm's report of the bodies-are-two case); none picks a case in a statement of ours.
- `project\tools\check_local_links.py`: 177 local links, 59 web links, 0 problems.
- Rendered with headless Edge in light and dark (18 blocks each) and looked at: the top, Figures 1 to 4 in both themes, Section 5 in dark. Fixed after looking: Figure 1's offset arrow was too short to read and its shading too faint; a literal "<internal spaces>" in a quotation was being eaten as a tag (now escaped; the quotation then checks whole).

## For the author

This page says what the weak nuclear force is in your terms, without the part you set aside on 30 November: a force is the offset of the Collapse's odds, and where particles' waves overlap, two routes on file can move those odds, the curvature of M3,1 (through whatever energy the overlap holds) and Granularity's filter (which almost never passes options where waves sit together). The exact offset holds for whatever factor the overlap turns out to set; what holds a nucleus waits with the mechanism, and the page lists every item that waits, with who holds it. Nothing here is new; one clause of the title ("toward where the factor rises") stands on a card that is fixed but not yet written in Lean. No question for you: A1, A4 and B15 are already on your list.

## Tokens

As best I can tell: about 230 KB of files read (the SPEC whole; the brief files; parts of eleven other SPECs and derivations; the Lean statements cited; the author's archive files quoted) and about 12 render images looked at; roughly 300 to 400 thousand tokens in all, most of it input; about 70 thousand tokens written.
