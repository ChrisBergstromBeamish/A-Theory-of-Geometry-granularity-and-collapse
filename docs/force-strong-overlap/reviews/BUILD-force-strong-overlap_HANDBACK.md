# BUILD-force-strong-overlap · hand-back

**State:** DONE, Sunday 6 December 2026, 07:17 PST (by `date`; work from 06:46 PST). THEORY_COMMON read; GR_PROMPT.md read (the page touches general relativity through route R1, law (T) and the bridge, block E4). First-pass page built: `TR\docs\force-strong-overlap\force-strong-overlap.html` (120 KB, self-contained, light and dark), with `OPEN_PROOFS.json` (19 rows; the coordinator's addition of this morning), `tools\` (build.py, check.py, render.py, pagetext.py, readme.txt, adapted from `GR-Dec 3\doc3\tools\`), `parts\` (p00 to p10), `renders\` (20 shots), and the check outputs beside the page. Nothing new derived or proved; no SPEC, derivation, other document, FROZEN file, Lean root, HANDOFF or FOR_CHRIS edited; no `lake`; no push; no sub-agents. Next: the page's one independent review (T8), then one edit round; list (a)'s owed items below.

## 1. The title, and why it is that strong

> The Strong Force Read as Gravity Is Read: the Offset in M3,1 of the Centre of the Collapse's Odds, With a Local Factor That the Overlap in the Internal Dimensions Sets; on One Support Every Share of a Whole Has the Whole's Centre for Every Local Factor, So No Offset Acts Between the Shares; a Separated Share Whose Electric Reading Is Not Whole Has Zero Odds on D-SPACE; and How the Overlap Sets the Local Factor Is Not Yet Understood

The index title stays the author's ("How the strong nuclear force flows naturally from the overlap in the internal dimensions."), shown under the page title as his.

- "Read as Gravity Is Read: the Offset in M3,1 ... With a Local Factor That the Overlap ... Sets": the definition of the class (3.2) on the author's words, with 3.1 for every wave (`filtered_mean`; F-2).
- "on One Support Every Share ... Has the Whole's Centre for Every Local Factor, So No Offset Acts Between the Shares": `centre_smul` (DERIVE-APART 3.3 (b), checked AGREE), frozen in its contrapositive `distinct_own`; c1 with the factor 1 proved in the checked draft GeneralBatch1.lean. The condition "on One Support" is ONE-SUPPORT (UNTRACED), kept in the title.
- "a Separated Share Whose Electric Reading Is Not Whole Has Zero Odds on D-SPACE": `separated_electric` and `positive_odds_iff` (both proved, not public); card S-1 joins them (to state). The condition "on D-SPACE" is kept.
- "How the Overlap Sets the Local Factor Is Not Yet Understood": 3.6, at F-6, W-2, S-5 (none can be frozen).

**Two wording changes against SPEC F.1, both to the carrier's exact strength (neither weakens):** F.1's "a Lone Share Has Zero Odds on D-SPACE" became "a Separated Share Whose Electric Reading Is Not Whole Has Zero Odds on D-SPACE" (the carrier's hypothesis is ¬(3 ∣ u + d) on the electric whole turn; "lone share" alone was wider than the carrier); "No Offset Acts Between Them" became "Between the Shares" (the same statement, its referent named).

## 2. Each claim with its carriers

| Claim | Carriers (strength) |
|---|---|
| (1) / 3.1: centre(p, w) − c = Cov_p(x, w)/E_p[w], with (ii) to (iv) | (i) `filtered_mean` (proved, review pending, not public), by substitution; ODDS-1 `odds_eq_share_of_physical_volume` (proved, review pending; linked at gr-site-v2.26.0); (ii) to (iv) F-2 (to state) |
| 3.2: centre in M3,1, none on an internal space | DEFINITION of the class on HINTs (13 and 14 November, 4 December 2026); RL-893 (1); registry 2.2 |
| 3.3: S-3 identity; on FACTOR with one support the overlap is ⟨u_A, u_B⟩ | S-3 (to state); instances `eps_add` (reviewed), `complete_cancellation` (proved), `spin_third` (proved, not public, SPECIFIC); c2 `overlap_factorizes` proved in a checked draft (CHECK-DRAFT-GENERAL-BATCH-1: AGREE, GENERAL) |
| (3) / 3.4: lone third zero odds on D-SPACE; D-JOINT facts; zero free separation work | `separated_electric`, `seven_returns`, `joint_support`, `spin_third` (proved, not public; SPECIFIC by the number test, general form C3); `dSpace_imp_dJoint`, `electric_colour_joint_only`, `colour_line_sign` (proved, public v1.2.0); `positive_odds_iff`, `surviving_odds_sum_one` (proved, not public); `free_colour` (proved, not public), `free_separation_work`, `free_separation_closed` (proved, public), on the C-loop premise (UNTRACED); S-1 (to state) |
| (2) / 3.5: one support, the whole's centre, every local factor | `centre_smul` (checked); `distinct_own`, `oneSupport_factor` (frozen 06:38 PST today); `share_centre_eq_whole_centre` with the factor 1 (proved in a checked draft) |
| (4) / 3.6: target and stop | R1 in form an instance of F-2 with C2 (DERIVE-LOCAL-FACTOR LF-0, checked and fixed, quoted: "The instance is the same for every force whose entries enter law (T)"); law (T) (Document 6, 3.2 (iii), on L1 HINT and L5 OBSERVED); `complete_amount`, `bridge_between_two_places` (reviewed); R2: LF-9 for K_Q and K_E (checked and fixed), FREEZE-GEO-DEFS D3; F-6, W-2, S-5 cannot be frozen |
| 3.7: the distance branch | `distinct_own` (frozen); DERIVE-APART 3.3 class (β) and items 2, 7 (checked and fixed); `not_candidate_of_one_supportW` (frozen); F-4 cannot be frozen |
| 3.8: at once; no carrier needed | `at_once_from_energy`, `delayed_law_breaks_energy` (reviewed, REV-11), with Theorem B's condition and H1 named; FCE 3.3, X-2 (to state), R1, n4; `particle-gluon` g1 |
| E4 | `fixed_amount_conserved_iff_fdr_zero` (reviewed, REV-11B) |

**Where the page says less than its carrier: none.** Where the page says MORE than the SPEC, because carriers on file today are stronger than the SPEC knew (each cited at the carrier's strength; for the project manager's next alignment pass): (a) 3.5 is carried by a checked derivation and frozen statements (SPEC: "c1 to prove"); (b) 3.3's FACTOR line is proved in a checked draft (SPEC: c2 "to state"); (c) c1 itself is proved in a checked draft (SPEC: "freeze now"); (d) the separation comparison of 3.7 is derived and checked (SPEC: "GWW's a2 (queue G2)"); (e) R1's form and R2 on the Forms on file are carried by DERIVE-LOCAL-FACTOR LF-0 and LF-9 (SPEC: routes only).

**Told under rule 9 (nothing weakened, said so):** the observations the SPEC's E1 bridge names (no free fractional charge, OC-6; the hadron catalogue; the planar three-jet events; deep inelastic scattering; GWW a4's form factors) are listed on the page as owed at their sources, not cited, per the caller's instruction (not read at their source in this build). No result rests on them.

## 3. Owed items and their holders

a2 DERIVE-CENTRE-M31 (this document; its core 3.5 now carried); a3 DERIVE-STRONG-FACTOR (this document; the factor's one holder `force-gravity-overlap` F-6); a4 the call-chain check of 3.5 against c1 widened (this document; c1 at `geometry-where-when-what`); a9 DERIVE-CONF for S-1 and its check (this document); a10 S-3 and its check (this document); a11 D7 restated as an offset target (this document); the observations above (E1, E2 here; GWW a4); reviews of called Lean that is proved with no review (CurvedOdds, `filtered_mean`, `complete_cancellation`, DomainWaves, DomainReadings: each file's holder); this page's one review and one edit round. Not yet understood (NU-1 to NU-9 on the page, 7.3), each with its holder. All Lean and derivations waited on: `OPEN_PROOFS.json` (19 rows: 10 to come, 3 frozen, 1 proved in scratch, 5 owed derivations).

**A finding for a3 (not on the page; nothing derived here):** on every space whose energy reading is quadratic in the wave, S-3 applied to the energy reading gives the overlap's energy inside a whole as the reading's cross terms; `complete_cancellation` is its colour instance (E[a + c] − E[a] − E[c] = 2 Σ M(νm)² Re(a c̄)). Whether that is the OVERLAP-ENERGY step R1 needs (then R1 stops only at d3, where its rest-energy equivalent sits) is a3's to derive and check.

## 4. Checks

- `tools\check.py`: **PROBLEMS 0** (49 Lean links verified at their tags in the local clones, 14 declarations; 13 frozen links and 4 working-copy links verified at their lines; no placeholder; 93 ids unique, all required present; E1 to E4 in five parts; hypothesis tables in 3.1, 3.3, 3.4, 3.5; no message number; the words: no hit in our own sentences; **36 of 36 author quotations found in his archives**; four figures with title, desc, caption; one animated).
- `check_words.py`: 0 in our own sentences (4 hits in the id `wf-born-rule`, code).
- `check_numbers.py`: APPROX 0, VALUE 0, CHOICE 2, both read: "between every two observers" (E4, twice), Document 3's criterion word for word, a universal quantifier over all pairs, not a chosen case (PHYSICS_FRAMING: keep every quantifier). Number words read one by one (own scan): "one support" is the condition ONE-SUPPORT; "seven spaces" and "thirds" carry their SPECIFIC verdict; "three shares" only in a picture and in the list of common specific cases (allowed, msg_1208).
- `check_local_links.py`: 39 local, 53 web (not fetched), 0 problems. `check_L.py`: one mention of L, beside the no-difference sentence.
- Renders: 20 shots (`renders\`), light and dark, looked at: the top and claim box, E1 to E4, the four figures, 3.5, 3.6, Section 5's table, the premise table. One fix after looking: Picture 1's red label was cut off and a dashed arrow crossed a label (both moved; re-shot and looked at again).
- Every statement against its carrier: done line by line while writing (section 2 above).

## 5. Every premise the page uses, labelled for the author's question of 6 December (DERIVABLE / JUST IS / OBSERVATION / IMPORT), and whether Granularity or the Collapse could carry it

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A3.1 to A3.3 (the complete amount; readings belong to the observer; each observer's law holds the amount as read) | JUST IS (the conservation laws' axiom A3); registry 2.1 ("the collapse obeys conservation") is its Collapse form | the Collapse: registry 2.1 says it moves content and never removes it |
| A3.4 at once | DERIVABLE (DERIVED, Document 5, Theorem A on H1 to H4) | the Collapse: each collapse acts at once on the arrangement of that moment |
| ODDS-1 (odds = share of physical volume) | DERIVABLE (settled; P-AA-SAMPLE, P-WAVE-KEPT owed by `wf-born-rule`) | the Collapse (its odds); Granularity's filter enters through the joined odds (REGION-ACTION) |
| a force is the offset of the odds' centre | none of the four: a DEFINITION, on the author's word | the Collapse: the offset is a property of its odds |
| the centre is in M3,1; no centre on an internal space | DERIVABLE candidate: an internal option is a whole value that Granularity admits, and the base induces no metric on a fibre (GEO-X-3, mathematics on GEO-P01) | Granularity (options carry no place); the Collapse (it selects there, registry 2.2) |
| the Collapse acts on every space among Granularity's options | JUST IS (registry 2.2) | both, by its statement |
| "the overlap" = the cross terms | DERIVABLE once the definition is written (GWW 3.4, a DEFINITION to write) | Geometry; the Collapse reads the overlap only through the factor (3.6) |
| quadratic readings; the Forms | OBSERVATION decides (the Forms are selected under observed constraints; UNTRACED) | Granularity fixes their whole values (whole-turn test) |
| the whole-turn test | DERIVABLE (DERIVED on G1 and the standing-wave axiom); s* = ħ JUST IS (registry 3.1, OBSERVED anchor) | Granularity |
| D-SPACE or D-JOINT as the physical domain | OBSERVATION decides (EP-12: a found fractional whole whose opposite phase another space carries) | Granularity (which test it applies) |
| PRODUCT-RETURN | DERIVABLE candidate (UNTRACED) | Granularity, on the joint return of the spaces |
| the shares' charges in thirds (SA-8) | OBSERVATION | Granularity carries the thirds' failure of the whole turn |
| the chance premises of the Collapse's own odds | DERIVABLE candidate (UNTRACED; `wf-born-rule`'s tasks) | the Collapse |
| the C-loop premise; the colour Form C0 | OBSERVATION decides (selected Form, UNTRACED) | Granularity (half-integer harmonics as its whole values with a sign) |
| ONE-SUPPORT | OBSERVATION decides (the author's A2; form factors, GWW a4), or DERIVABLE if one history per whole (GEO-X-11) is derived | the Collapse (one outcome, one place per whole) and Granularity (whether internal collapse sets the shares "sufficiently apart", the author's 1 December words) |
| law (T) | DERIVABLE (DERIVED, Document 6) on L1 (HINT: H-P) and L5 (OBSERVATION) | neither directly; it is the conservation laws' |
| C2's reading as the platforms' rulers | DERIVABLE (the bridge) with special relativity at a place IMPORT (reduced) | neither |
| FACTOR, SEPARATE | DERIVABLE candidates (UNTRACED; one history per whole, GEO-X-11) | the Collapse (one draw over places and internal outcomes, object-collapse 3.5) |
| INT-VOL; `InternalIndependent` | OBSERVATION decides, or JUST IS candidate (the author: "I think the internal dimensions are largely uneffected by GR."); `InternalIndependent` is a HINT's formal reading | Granularity (an internal space's size as its grain) |
| OVERLAP-ENERGY | DERIVABLE (target; no route on file; see the finding for a3) | Granularity's whole values bound it |
| where the rest-energy equivalent sits | set aside by the author's word (d3); JUST IS candidate | — |
| what small is (A7) | JUST IS candidate (registry 3.3, not yet registered) | Granularity (the author: "the wavelengh in an internal dimension") |
| Theorem B's H1; X-2's HOLD | HYPOTHESIS: IMPORT until derived | the Collapse (registry 2.1 for HOLD across collapses) |
| the colour group, gluon exchange, rising potential; the residual strong force | IMPORT (comparison only, not load bearing) | — |

## 6. For the author

The page reads the strong force exactly as gravity is read: a force is the offset, in M3,1, of the centre of the Collapse's odds, and for the strong force the local factor would be set by the overlap in the internal spaces. Three things are already carried, two of them stronger than the plan knew this morning: inside a particle whose quarks share the whole's support, every quark's odds have the whole's centre for every local factor, so no offset acts between the quarks (now carried by a checked derivation and a frozen statement); a lone quark whose electric reading is not whole has zero odds on D-SPACE, so it is excluded with no force at all; and colour wholes prepared apart do no separation work. How an internal overlap sets the local factor is not yet understood; the two routes on file, and where each stops, are on the page, and the derivation that would carry it (a3) has a lead: the colour energy's own cross term may be the overlap's energy. Your two questions, A2 (is there a distance between the quarks?) and A7 (what small is), are restated in full in 7.6; nothing on the page waits on them.

## 7. Tokens

As best I can tell: about 230 thousand tokens of context at the end (files read: about 450 KB, large ones by named parts: the SPEC whole; the brief and its read-first files; PROOF_GATE, GR_PROMPT, PHYSICS_FRAMING, the template; parts of THEORY_STEP_BRIEFS, THEORY_COMMON, BUILD-DOC11, the SPECs of `force-gravity-overlap`, `geometry-where-when-what`, `unify-weak`, `force-carrying-excitation`; DERIVE-APART sections 0 and 3.3; DERIVE-LOCAL-FACTOR sections 1, 6, 12; Document 6 by search; the Lean statements cited, at their lines; the author's archive by search); about 70 thousand tokens written (the page parts, tools, OPEN_PROOFS.json, this file). Summed over every tool call, the input processed is several million tokens, most of it cached. No sub-agents.
