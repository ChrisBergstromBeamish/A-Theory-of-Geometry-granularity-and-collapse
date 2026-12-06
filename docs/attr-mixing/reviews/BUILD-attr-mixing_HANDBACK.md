# BUILD-attr-mixing: hand-back

**State, Sunday 6 December 2026, 12:34 PST (by `date`; work from 12:07 PST): DONE, first pass (a rebuild in the new form, wave 4).** THEORY_COMMON read; GR_PROMPT.md read (the page reads a moving pattern's own clock and Part I's M-4). The page `docs\attr-mixing\attr-mixing.html` is built from `parts\` by `tools\build.py`; `tools\check.py` PROBLEMS 0; the word, number, L and link checks read hit by hit (below); rendered in light and dark with headless Edge and looked at. `OPEN_PROOFS.json` (24 rows) and `OBJECT_PROPERTIES.json` (20 rows) written. Nothing derived; no proof written (the author holds every proof until all waves are built); no Lean built or edited; no file outside `docs\attr-mixing\` changed; no sub-agent. The weak mechanism stays set aside (n4, n5). Next: the project manager (publication; the review of this page, T8).

## The title, and why it is that strong

*Mixing, Oscillation and the Mirror-Reversed Partner Have Room on the Existing Internal Spaces, and No New Space Is Needed to Represent Them; a Free Flavour Mode Never Becomes Another and Every Free Share Returns After 2π/ω_F; on the Pattern's Own Clock the Phase Goes Exactly as ℓ/p; No Motion Acting Mode by Mode Turns a Neutral Pattern into Its Partner While the Charge Is Kept*

The SPEC's working title, kept; the index title ("Mixing, oscillation, and the difference between a reaction and its mirror.") is shown beside it, and the conditions stand under the title on the page. "Room ... to represent them": the earlier page's realizations (MX §§9 to 15), checked in November (CHECK_cp1 "AGREE AFTER THE LISTED CORRECTIONS"; "It is a statement about room."; RECHECK_cp1 "READY AFTER THE LISTED WORDING CORRECTIONS (4)"), carried in the general case by the classes of 3.8 (c2, c5 to c7 here; f1 to f3 at `space-flavour`), all cards to come: the page says so under the title. "Never becomes another": `Pilot.Closed.F_WAVE_modalE` (every smooth solution with both ends held; repair round, re-audit pending). "Returns": `flavour_period_iff` at k = g, on the quadratures (bridge c1 (iii) owed at `space-flavour`). "Exactly as ℓ/p": `flight_phase` on the branch `carried_flavour_clock` derives from MX-P06 (UNTRACED) and MX-P05 (IMPORT), at fixed E_* > 0. "No motion acting mode by mode": c1, derived on the earlier page (MX §12), Lean to come; the partner is AS-P11's D (UNTRACED; one of two candidates, DEF D-6). No clause is stronger than its carrier, and none weaker.

## Each claim with its carriers

| Page | Claim | Carrier | State |
|---|---|---|---|
| 3.1 | each E_n kept, pure stays pure; every state returns exactly at (2π/(gω_F))ℤ, shortest 2π/(gω_F), so every share returns at 2π/ω_F; one shared line gives a constant | `F_WAVE_modalE`; `flavour_period_iff`, `shortest_return`; `single_line_constant`; f1 (general share) | repair round / PROVED / VERIFIED; f1 to come (`space-flavour`) |
| 3.2 | p_F = −g′E_F, H_F = (g − Vg′)E_F for every g; E_F ≠ 0, H_F = γE_F, p_F(0) = 0 ⟹ g = 1/γ; ΔΦ_d = dω_FℓE_*/(VH) = dω_FℓE_*/(C²p) exactly; the high-speed form exact; own time → 0 as V → C; the laboratory clock excluded (constraint) | `momentum_hamiltonian`, `carried_flavour_clock`, `flight_phase`, `flight_high_speed`; `moving_observer_reads` (for a2); earlier page §11 with CHECK_cp1 H3 and RECHECK_cp1 H3 (the exclusion, the ε family) | VERIFIED / PROVED reviewed (REV-12); converse and F.CLOCK.timelike owed (`space-flavour`) |
| 3.3 | dE_*ω_F = 2πVH/Δℓ = 2πC²p/Δℓ exactly; gaps in whole-number ratio; exclusion of neighbouring lines | `flight_inverse` with `flight_phase`'s definitions (G2); `pattern-flavour` 3.9 (cited) | VERIFIED; KamLAND spacing a5 |
| 3.4 | c1 (separable motions keep each J_n); free and EQP4 instances; the wider zero (colour, flavour); c2 (path at fixed energies, J_n(0) cos 2θ); c3 (neutral at every time iff); the meson constraint (substitution) | `oscillator_invariants`, `evolveMode_invariants`, `free_evolution_conserves`, `zero_reversal_rate`; c1, c2, c3; earlier page §12; CHECK_cp1 H4 | VERIFIED; cards to come |
| 3.5 | c4 (uniform symmetric coupling keeps the total; each J_n kept ⟺ K diagonal) | c4; `two_mode_exchange`, `two_mode_circulation_conserved` (SPECIFIC); RECHECK_cp1 (the check's D3 reversed) | to come |
| 3.6 | c5 (two-route identity); c6 (the five-row table; arg B_Q every value; (iii) owed); c7 (reverse identity, zero on two modes, nonzero class for every N ≥ 3); f2 | c5, c6, c7; f2 (`space-flavour`); `reflection_sign`; earlier page §13; CHECK_cp1's 1,000-table test | to come; PROVED (`reflection_sign`) |
| 3.7 | f3; single cosine gives 1 or 0; second cosine gives any ratio, put in | f3 (`space-flavour`); earlier page §§10, 14 | to come |
| 3.8 | the verdict and the author's three possibilities row by row | the classes above; CHECK_cp1, RECHECK_cp1 | as above |
| E1–E5 | the block on established physics | SPEC's block; GR_PROMPT §§3, 4 | IMPORT premises, none used in the mathematics |

## Where the page says less than a carrier, or differs from the SPEC

None says less than a carrier. Listed for the reviewer:
1. **3.1, persistence mode by mode**: the SPEC says "not in Lean (DEF FL1a): f1"; the page cites `Pilot.Closed.F_WAVE_modalE` (public at v1.2.0, Pilot/R/Rect.lean line 1113, as `space-flavour` 3.3 cites it): stronger, from a carrier the SPEC did not list. Its repair round awaits re-audit; the page says so.
2. **2.3 "exactly on the pattern's own clock"** (both directions in the SPEC): `carried_flavour_clock` carries ⟹ only. The page states ⟹ and lists the converse as owed (`space-flavour`'s row). Exactly the carrier.
3. **`moving_observer_reads`**: SPEC "REVIEW PENDING"; the page "PROVED, reviewed (REV-12)", from the later carrier. Only f/γ is used (REV-12's P1 respected).
4. **The meson constraint (3.4)**: the page shows the two printed rates with their uncertainties and states their difference (17.277 ps⁻¹) and the sum of the four printed uncertainties (0.191 ps⁻¹), exact arithmetic, instead of the earlier page's rounded ratio 36.04; the exact ratio 17770/493 = 36.0446247464503042596348884381 is in 7.8 (a3).
5. **The re-check's ε family (3.2)**: written as "g/g₀ → 1 as V → C" instead of "the same high-energy dependence", to keep the statement exact; same content.
6. **`zero_reversal_rate`**: SPEC "GENERAL per mode; first conjunct duplicates `oscillator_invariants`"; the page adds that its second conjunct (the rotation identity) is a step of c1's EQP4 instance. A reading, not a weakening.
7. **The two-state neutral-pair formulas** moved to 7.3 as the comparison side (the SPEC's PORT); route amplitudes renamed e_j to keep g for the clock ratio.
8. **P6's label** "conditional and diagnostic" is carried as the SPEC labels it; its source sentence was not re-read here.

## The owed items, with holders (also `OPEN_PROOFS.json`, 24 rows)

This page: c1 to c7 (to come; c6 (iii) Claude's derivation, not frozen); a2 (Claude; joint with `pattern-flavour` a6 and `quark-up` c4); the laboratory-clock exclusion as a one-line substitution with a5's rows; a5 (Codex, sources); a6 (physics derivations); a8 (re-pointing); n3, n6 (not yet understood); n4, n5 (set aside with the weak mechanism). `space-flavour`: f1, f2, f3, c4, c5, the converse of `carried_flavour_clock`, F.CLOCK.timelike, c1 (iii), the re-audit of the repair round. `object-geometry`: WHOLE-CLOCK (R097), behind MX-P06. `pattern-flavour` / `space-flavour`: n1 (R045 in part). `attr-antiparticle`: n2. `attr-standing-waves`: n7 (C7; R012 via ASW07). No register row named `attr-mixing` existed (searched `plan\OPEN_PROOFS_REGISTER.md` for the id and for the statements); register ids used: R097, R045 (part), R012.

## Lean audit (BUILD_COMMON_v2 addition 1; by reading, no build)

Statements this document HOLDS (the SPEC's c1 to c7 and the queue F2 statements):

| Statement | Verdict |
|---|---|
| c1 `separable_motion_keeps_each_circulation` | ON CHAIN (2.5, the title's last clause); to come |
| c2 `fixed_energy_path_to_partner` | ON CHAIN (2.5, 3.8's neutral-conversion class); to come |
| c3 `neutral_at_every_time_iff` | ON CHAIN only while 2.5 carries "one rate per mode cannot give the three rates" (G7); a NOT NEEDED candidate if that clause leaves |
| c4 `uniform_coupling_keeps_total` | ON CHAIN (2.6); to come |
| c5 `odd_phase_difference` | ON CHAIN (2.7); to come |
| c6 (i), (ii) `partner_and_exchange_table` | ON CHAIN (2.7, Figure 4); to come |
| c6 (iii) | Not on any claim's chain until n2 decides DEF D-6: a NOT NEEDED candidate for now |
| c7 `reverse_difference_identity` | ON CHAIN (2.7); to come |
| `zero_reversal_rate` (Flavour.lean 677) | DUPLICATE (first conjunct: `oscillator_invariants` at the same strength, with P = μẊ) and STEP (second conjunct, the rotation identity, inside c1's EQP4 instance) |
| `two_mode_circulation_conserved` (780) | SPECIFIC (K entries 5/2, 3/2; two modes) → c4 |
| `two_mode_exchange` (758) | SPECIFIC → c4; its exchange at t = π is a toy (d2) that no claim needs: UNUSED once c4 stands |
| `harmonic_classification` (Flavour.lean 699) | STEP (inside `two_mode_exchange`); `Spectra.lean` line 30 states its first conjunct only (weaker; not held here) |

Numbers: ON CHAIN 7 (c1, c2, c4, c5, c6 (i)(ii), c7, and c3 conditionally), NOT NEEDED candidate 1 (c6 (iii)), DUPLICATE 1 and STEP 1 (`zero_reversal_rate`, one statement with two verdicts), SPECIFIC 2, STEP 1 (`harmonic_classification`), UNUSED 0 today (`two_mode_exchange` becomes UNUSED once c4 stands). Cited but not held here (not audited): the flavour and clock theorems (`space-flavour`'s), the electric free theorems (`space-charge`'s), `moving_observer_reads` (Part I's).

## Every premise the page uses, labelled (no premise leaves out the Granularity and the Collapse)

| Premise | Label | Could Granularity or the Collapse carry it? |
|---|---|---|
| A3.1 (every energy once; the complete amount) | JUST IS (axiom; registry 2.1 for the Collapse's keeping) | Collapse: keeps the complete amount (DERIVED from the conservation axiom) |
| P01 numbers of events, tracks, vertices | OBSERVATION | Collapse: each is an observation that collapses the wave (the author's hint, 28 Nov) |
| P02 P1–P3, the flavour Form | DERIVABLE candidate (UNTRACED today; OBSERVATION decides between Forms) | Granularity's whole-turn test among the selector's constraints: not shown |
| P02 P4 (reading as type) | DEFINITION | — |
| P02 P6 (diagnostic drive) | UNTRACED; DERIVABLE candidate (an overlap) | Collapse or an overlap: not shown |
| P03 reciprocal tags | DERIVABLE candidate | Collapse: its options at source and detector (n1) |
| P04 event rate ∝ \|amplitude\|² | DERIVABLE candidate (`wf-born-rule` C1, C2) | Collapse: its odds (central insight 4) |
| MX-P05 clock half (f/γ) | DERIVABLE (DERIVED in SR-1 through M-4; instance check a2) | — |
| MX-P05 energy half (H = γE_*) | IMPORT (CS-P11, reduced) | — (a2; BRIDGE_PROOF C2, E1 a candidate) |
| MX-P06 (carried store H_F = γE_F, zero momentum at rest) | DERIVABLE candidate (WHOLE-CLOCK, R097; the author's hint of 30 Nov) | Collapse: the parts of a whole at one place (the hint's reading); not shown |
| P07 electric construction, q = κJ, EQP4 | UNTRACED; DERIVABLE candidate as far as the selectors go | Granularity: whole turns on the charge plane (charge's units); not the dynamics |
| P08 AS-P11's equation (1) and partner operation | UNTRACED; OBSERVATION decides (n2) | Granularity and Collapse of the space that holds the sign (n2) |
| P09 colour, P10 spin | UNTRACED | — |
| P11 two routes, filters, exponential loss | UNTRACED; the loss DERIVABLE at `collapse-decay` (D-1, D-5) | Collapse: survival over ticks |
| P12 transition reading, registration | set aside (weak mechanism) | Collapse at a transition: n4 |
| P13 channel factorization | IMPORT candidate (experiments' response models) | — |
| P14 classifications, extracted values | IMPORT | — |
| P15 the author's words | HINT | — |
| G4 (one distance imaginary) | HINT (principle) | — |
| Free motion the same forwards and backwards (S5) | JUST IS candidate (the author's words, HINT) | — |
| Hamilton's equations / the variation of an action as physics | IMPORT | Collapse (the holder of what happens): not shown |
| CS-P11 local special relativity at a place | IMPORT (reduced) | — |

Unreviewed laws and imports the page rests on: CS-P11 (3.2's energy half, 3.3); the variation of an action as physics (3.2, c1 and c4's class); UNTRACED premises MX-P06, P02, P07, P08 (and P03, P04 only for event shares).

## Candidate insights (BUILD_COMMON_v2 addition 2)

1. **a2's energy half may be on file.** REV-12 (finding 1, P1) reads BRIDGE_PROOF C2 and E1 as giving, with the same import that gives f/γ (CS-P11, reduced), the platform's reading γ times the moving observer's own for an energy at rest with it. That is MX-P05's energy half. Candidate (DERIVED with carrier, IMPORT reduced). Settles: a2 (energy half); bears on n6.
2. **One premise for the whole flavour series: the whole's clock (MX-P06 = WHOLE-CLOCK, R097).** Missing in `attr-mixing` 3.2, `space-flavour` 3.11, `pattern-flavour`, `quark-up` c4 and the neutrino documents; the author's hint (30 Nov: every part of a particle's standing wave runs on one clock, being at one location in M3,1) points to a Geometry statement. Candidate (Geometry; HINT). Settles: the MX-P06 row; with it the converse and F.CLOCK.timelike become steps.
3. **What changes a conserved-looking sign is one gap in three places.** c1 shows every separable motion keeps each modal circulation; the free colour energies and flavour timings are kept too. So n3 here, `pattern-flavour` n4 and DEF FL3 wait on one statement: a coupling between modes (c4's class or wider) on the space that holds the sign, or the Collapse on that space. Candidate (Geometry or Collapse). Settles: n3 here and its twins.
4. **c1 in a wider form.** The "zero is wider" (CHECK_cp1 H4) suggests one statement for every family of per-mode quadratic readings whose total a separable motion keeps, on every space (charge circulations, colour single-harmonic energies, flavour timings). Candidate (Geometry). Settles: c1 and the wider-zero sentences of 3.4 and `pattern-flavour` 3.8 in one proof.
5. **P04 is the Collapse's odds.** Event shares as \|amplitude\|² here, at `space-flavour` and `pattern-flavour` are the general form of `wf-born-rule` C1, C2. Candidate (Collapse). Settles: P04's label in three documents.
6. **P11's exponential loss is `collapse-decay` D-1 on the own clock (D-5).** Candidate (Collapse; DERIVED there as a definition-based product). Settles: the loss part of P11.
7. **Which modes occur (n1) is one Granularity premise** with `space-flavour` n1 (R045) and `pattern-flavour` n1, n2: the trip domain and the admission G_F. Candidate (Granularity). Settles: n1 here.
8. **Time symmetry (central insights S5) under f2's reversal row and c7's reversed comparison.** The author (3 December 2026), on why free motion is the same forwards and backwards: "They just are. Time symmetry I suppose." (HINT; JUST IS candidate). Settles: the reading of "reversing every rate" as a physical motion in 3.6 (no OPEN_PROOFS row; a premise label).

## Object properties (BUILD_COMMON_v2 addition 3)

`OBJECT_PROPERTIES.json`, 20 rows: Geometry 11 (K_F free evolution, whole-number spectrum, carried clock: DERIVED; the clock of a moving whole's internal wave: NOT YET UNDERSTOOD, R097; K_Q one phase rate per mode: DERIVED on P07; separable motions keep each circulation, the path to the partner, the reading table: DERIVED on the earlier page, Lean to come; where the sign is held, a coupling between modes, the assembly of a whole: NOT YET UNDERSTOOD), Granularity 2 (which modes occur: NOT YET UNDERSTOOD, R045; lifetimes per space: HINT), Collapse 7 (keeps every conserved total: DERIVED/JUST IS; the odds: UNTRACED, DERIVABLE candidate; what a source prepares and a detector reads: NOT YET UNDERSTOOD; the neutral sign's change at its own rate: NOT YET UNDERSTOOD, a JUST IS candidate only as a statement; survival: `collapse-decay`'s; each event an observation: HINT; which reading a transition takes: NOT YET UNDERSTOOD, set aside).

## Rebuild (BUILD_COMMON_v2 addition 4)

The earlier page (`general-relativity` v2.6.0, Attributes/Mixing-and-Mirror-Reversal) went out on the standing go of 27 November: no prose of it is the author's approved prose, so Section 1 is written new; the author's own words it quotes are carried word for word (four in the opening, found in his archive). Page 7.8 lists where it said more than today's carriers (eleven items: the verdict on realizations with the general classes owed; c1 with no Lean; "to leading order with ℓ/H" (expansion, d4); the anchor's expansion; positive rest energy with no Lean; the own-clock identification on MX-P06; "H2 of the gravity paper" as a carrier; the reading table and reverse identity without general cards; the two-mode coupling; its dimension table carried by a test; its comparison row on general relativity's boundary). Less than today's carriers: none found. Its rounded values and their full forms (a3): 17770/493 = 36.0446247464503042596348884381; 2π/17.77 ps = 0.353583866470432553569233920459 ps; arctan(1/√20) = 12.6043826483791820431607314927°; the §11 displays exactly √101/10, √101, 2/√3, 4/√15. Nothing published changes here.

## The checks

- `tools\check.py`: **PROBLEMS 0** (`BUILD-attr-mixing_work\CHECKS_check.txt`): 16 links to public Lean at v1.2.0 and gr-site-v2.26.0, each declaration at its line and named in its row; Appendix D's 21 links at declarations; ids unique, every in-page link resolves, every required id present; no placeholder; no message number; the brief's word list: 0 failures in our sentences, 6 NOTES inside quotations of the earlier page (its title's "process", "to leading order", "Parameter count", "timelike"), each listed in 7.8; no worked-example or toy box; 11 quotations of the author found word for word in his archives; "orthogonal" nowhere; 9 Lean names at the lines the page gives; three 30-digit numbers recomputed with mpmath.
- `check_words.py`: 1 in our sentences, "Parameter count" inside the quotation of the earlier page's retired words (7.8); 5 Lean names holding "rule" (the id `wf-born-rule`).
- `check_numbers.py`: APPROX 0; CHOICE 16, read: the value plane's two directions (the Form), "the one clock comparison" (naming the statement, every pattern), "one whole's clock" and "one metric" (the deciding observation; general relativity's premise, comparison side), "Three things that particles are seen to do" (the introduction's list), "one real value" (the Form), "one place" (the author's hint), "two printed central values", "six places", "three objects" (labels); VALUE 20, read: the printed observation values with their uncertainties (IMPORT) and their exact difference and sum, the 30-digit displays, Σ b_m = 0 and Σ J_n = 0 as conditions, "m, n = 1, 2" naming a SPECIFIC statement, "OBSERVATIONS_v0.1" (a file name), "J_n = 0" in Figure 3's label, "L = 0" inside a Lean statement. None picks a case in a general statement.
- `check_L.py` (`CHECKS_L.md`): REGION 0, FORMULA 12, OTHER 30: every L is L_F or L_Q (the intervals' lengths) or the Lean's; no mention of the one-body L.
- `check_local_links.py` (`CHECKS_local_links.txt`, run after this file and the JSON files were written): 51 local links, 39 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 26 screenshots (`..._work\renders\`), light and dark: the top, the block on established physics, Figures 1 to 5, 3.4, 3.6, 3.8, Section 5, 7.5, Appendix D. Looked at: top (light), against (dark), Figures 1 (light), 2 (dark), 3 (light), 5 (light, dark), 3.8 (dark), Section 5 (dark). Fixed after the first look: the figure titles' capitals turned 2π/ω into 2Π/Ω (no capitals transform now); Figure 5's labels overlapped and one was cut; Figure 1's right label was cut. All readable in both themes after the fixes. Figure 1 is animated (SMIL; paused where reduced motion is asked).

## For the author

This page answers your question of 27 November for mixing, oscillation and the mirror: none of the three needs a new internal space; each has room on the spaces we have, the way an empty shelf has room for a book. The page also says plainly what the room alone does not do: every motion that acts on the charge plane's modes one by one keeps the antiparticle sign fixed, so what turns a neutral kaon into its antiparticle at its own rate is not yet understood (a coupling between modes, or the Collapse on that space). None of the measured blends, phases or rates comes out; each is put in. Nothing waits on you.

## For Codex

a3's remaining values and a5 (the observation rows at their sources, every digit and uncertainty as printed); after T1 and T2, the drafts of c1 to c5, c7 and c6 (i), (ii) from the cards (pure mathematics; not general relativity). Claude keeps a2 and c6 (iii).

## Tokens

As best I can tell: about 0.33 million tokens read into context (the brief and BUILD_COMMON_v2, PROOF_GATE, GR_PROMPT, the template, THEORY_COMMON, the step briefs' T7 and standing additions, the SPEC whole, the earlier page's §§1 to 16 and 18 to 19, the public Flavour.lean in its statements and Electric.lean's heads, REV-12's finding on M-4, the register and FROZEN searched, CENTRAL_INSIGHTS' table and entries 6 and S1 to S7, `space-flavour`'s hand-back, tools and parts as models, the archive quotations, twelve renders) and about 0.11 million written (the page's parts, six tools, the two JSON files, this report). No sub-agent.

## Files

- The page: `docs\attr-mixing\attr-mixing.html` (built from `parts\p00_head.html` to `p12_tail.html`; `p01_style.html` and `p02a_style.html` are Document 3's, unchanged).
- `docs\attr-mixing\OPEN_PROOFS.json`, `docs\attr-mixing\OBJECT_PROPERTIES.json` (by `tools\make_open_proofs.py`).
- `tools\`: `build.py`, `check.py`, `render.py`, `lean_rows.py`, `figs.py`, `make_open_proofs.py`, `pagetext.py` (Document 3's), and `from_doc3\` (Document 3's tools, copied unchanged from `GR\doc3\tools\`).
- `reviews\BUILD-attr-mixing_work\`: `CHECKS_check.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_L_run.txt`, `CHECKS_local_links.txt`, `renders\`.
