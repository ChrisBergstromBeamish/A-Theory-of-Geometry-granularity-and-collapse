# BUILD-particle-tau · hand-back (build wave 7, Part VII)

**State:** DONE (first pass), Sunday 6 December 2026, started 14:06 PST, written 14:38 PST (by `date`). Read: BUILD_WAVE_1_MESSAGE and BUILD_COMMON_v2 whole; PROOF_GATE and GR_PROMPT whole (the page touches general relativity in E2, the moving clock inside every tau mean life, and E7, equal fall); T7 and the standing additions of THEORY_STEP_BRIEFS and SERIES_WAVE_1_MESSAGES; the SPEC whole; the model page `particle-electron` (its parts, tools and hand-back whole); the "Candidate insights" of the wave-6 hand-backs of `particle-electron`, `pattern-flavour`, `pattern-inertia`; `collapse-decay`'s SPEC whole and its draft and check at the lines used; CENTRAL_INSIGHTS v0.4 (the list and entry 36); the register and the three ledgers by search. The page `docs\particle-tau\particle-tau.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C0 to C14; header; the block on established physics, E1 to E7; Sections 1 to 7, Section 7 in ten parts; Appendices A to C; five pictures, one animated). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength; the tau is written as an instance of `build_particle`, with what it shares with the electron cited at `particle-electron`. No proof of any kind was written (msg_1449's hold). `OPEN_PROOFS.json` (36 rows, 23 with a register id) and `OBJECT_PROPERTIES.json` (40 rows) written by `tools\make_json.py`. Every check run and every hit read; rendered in light and dark with headless Edge (30 shots) and looked at. No sub-agent; no file outside `docs\particle-tau\` changed (SPEC untouched); no `lake`, no push. NEXT: the wave pass (the merge of the two JSON files; the candidate insights below); the independent review (T8).

Paths are under `TR\docs\particle-tau\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The tau**, kept (the author's outline of 4 December 2026, "44 - xxx reconstruction of the remaining particles in the Standard model": a HINT).
- Working title, the SPEC's Part F word for word: *The Tau as One Observed Whole on the Seven Internal Spaces: the Electron's General Statements at the Tau's Own Readings (Charge −1 and +1 on the Whole-Turn Lattice, Spin ½ on the Occupied Winding, One Rest-Energy Band, Four Spaces with No Reading); Alone of the Three It Has Separating Options with Hadron Daughters: Every Option Keeps the Parent's Totals and Each Hadron Daughter Is Tested on Its Own by the Hadron Identity; Every Listed Mean of Its Rest Energy and Its Survival Takes In Both Signs, So Each Sign's Value Rests on the CPT Pairing; Every Reading of Its Survival Is Taken in Flight and Reaches Its Own Clock Through the Integral of f/γ; What Separates It from the Electron and the Muon Is Not Yet Understood.* Carriers: "an instance" (`build_particle`, drafted with named gaps); "alone of the three" by `energy_closed` (checked draft) with A3.1 and IP3, D_e < D_μ < D_π⁰ < D_π± < D_K± < D_τ, and a census-wide check by script (the 1010 meson and baryon rows that give a rest energy have none below D_π⁰); "keeps the parent's totals" by D-6 `decay_totals_of_conservation` (checked draft) with the 144 mode certificates as its constraint checks (no alarm); "tested on its own" by `classified_residual` and III-38; "rests on the CPT pairing" by U3 (decided on file); "through the integral of f/γ" by `moving_observer_reads` (PROVED, PUBLIC at lean-proofs gr-site-v2.26.0, review pending), the integral being a definition; D-5 itself is still to derive at `collapse-decay` (said so in the state box and at 3.11). "Reconstructed" would claim more: the construction has named gaps and no observation reads the tau's wave on each Form.

## Each claim with its carriers

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C0 | the tau = the substitution W = its observed preparations into `build_particle` | `build_particle` (checked draft of `build-particle-overview`, line 438, GAPs; R441); card c1 to come |
| C1 | every census row and space; instance CEN-0013, CEN-0014: 3 admitted, 4 + sector NO-READING, editions 1 to 3; pair check admitted; self-pair ALARM on the database flag | `Certifies` (DEFINITION), `admitted_every_value`, `admitted_every_observed`, `alarm_iff` (not public; held at `pattern-overview` 3.2); 16 certificates of edition 3 (the build checks the same 16 at the same lines in editions 1 and 2); row results and `pair_0013_*` (not public) |
| C2 | whole q admitted ⟺ q ∈ ℤ; wave ⟺ whole turn; least energy one circle; charge kept in every collapse; τ⁻'s −1 through its daughters | `lattice_iff`, `electric_return`, `collapse_keeps_of_conservation` (not public); `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `least_energy_whole_closed` with its frozen goal (PUBLIC v1.2.0); A3 item 5 (AXIOM); `particle-tau-neutrino` 3.2 (the ν_τ tag's 0) |
| C3 | j admitted ⟺ 2j ∈ ℕ on a winding; exclusion on EX-P05 to P07 | `spin_projection` (not public); `attr-exclusion` C3 to C5 (proved in scratch) |
| C4 | one binding; cap; floor on L_Q; band test; the joint constraint on (D_τ, d_ντ) held here | `signed_binding`, `cap_iff_remainder`, `unit_charge_size` (PUBLIC); `pattern-inertia` 2.2, 2.5 |
| C5 | R_C = R_F = R_G = R_E = []; the tag "tau" a label | census routing; `pattern-colour` C1 (R745) |
| C6 | moment along the spin, one k; k_τ unfixed; the AAD 25BB interval a constraint | `attr-magnetism` C4, C5; the substitution k − 1 = (g − 2)/2 not shown (`particle-muon` c2) |
| C7 | handedness; the decay coefficients constraints | `attr-handedness` C1, C3, C5 (proved in scratch); HAND-1 `spin_projection`, `no_tag_gate` (not public) |
| C8 | S_n = Π(1 − p_k); stable ⟺ every share zero; channel shares; one share and a Poisson number give e^{−rpu}, the mean fixes only r p; λ_τ NOT FIXED | `survival_product`, `channel_shares`, `poisson_epochs`, `rate_anchor` (collapse-decay checked draft, proved in scratch); `lib-anchors` row TAU; central insight 36 |
| C9 | options in excess of the parent's amount unoccupied; pion and kaon options closed to the muon; the tau's observed hadronic channels within its amount | `energy_closed` (checked draft, AGREE AFTER CORRECTION C1, C8); `space-inertia` 3.6 (i) on IP3 |
| C10 | daughters' totals = parent's; kept on every history; hadron identity per daughter; 144 mode certificates: charge admitted 50 / no reading 94, baryon admitted 53 / no reading 91, no alarm | `decay_totals_of_conservation` (collapse-decay), `history_total_kept` (general-batch-2 draft), proved in scratch; `classified_residual` (PUBLIC); `CompositionEd3.mode_S035_*` (not public; tallied by the build) |
| C11 | clock rate f/γ; D-5; no sameness of the share in flight assumed | `moving_observer_reads` (PROVED, PUBLIC, REVIEW PENDING); D-5 to derive (R690) |
| C12 | 𝒞 keeps every store's energy; six readings; pooled values rest on the CPT pairing | AS-E02 (`attr-antiparticle` C1); `reversal_readings` (checked draft); U3 |
| C13 | each constant fixed or strongly free; none fixed by the tau's row | `constants_procedure` (checked draft) |
| C14 | e, μ, τ share Q, J; what separates them not yet understood | card c2 = `pattern-flavour` c3; `lepton_ratio`, `held_out_roots`, `held_out_values` (PUBLIC; arithmetic, relation IMPORT) |
| E1 to E7 | constant decay chance and universality; the moving clock (GR item 8); Dirac's 2; family numbers; CPT; quarks in hadronic decays; free fall | as C8, C11, C6, C10, C12, C10, and Document 6 3.5 (ii), (iv) |

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

No place where the page writes a result weaker than its carrier. Differences from the SPEC, each at the carrier's present strength:

1. **3.9's carrier.** The SPEC cites "collapse-decay 3.7 (D-6 with the amount of energy)"; the page cites `energy_closed`, the checked statement of the decay draft that carries exactly this (a passing option in excess is unoccupied), and names the step the SPEC leaves implicit: each daughter's amount is at least its rest energy (`space-inertia` 3.6 (i), on IP3). More precise; not weaker.
2. **3.9 adds** the neutral pion's row (CEN-0035, 134.9768 ± 0.0005 MeV) and a census-wide check by script (of 1164 meson and baryon rows, the 1010 that give a rest energy have none below D_π⁰; 154 give none), labelled a constraint check, not a proof. It carries the title's "alone of the three" over every listed hadron with a rest energy, where the SPEC names the charged pion and kaon only.
3. **"Open to the tau"** is stated through the observation: the tau's hadronic channels are observed, so by `energy_closed` none exceeds the parent's amount. The energy comparison of rest energies alone would need d_ντ, which is read only jointly with D_τ (3.4); the observation carries it without that step. Same content as the SPEC's.
4. **`moving_observer_reads`** is linked at the public lean-proofs repository (tag gr-site-v2.26.0, line 592): "PROVED, PUBLIC, REVIEW PENDING", where the SPEC says "PROVED, REVIEW PENDING". The build reads it with `git show` at the tag; `check.py` (a2) checks the link.
5. **Card c4** is shown with its status PROVED IN SCRATCH, CHECKED (the SPEC lists it as a card); the to-come table carries each card's own status.
6. **Words:** the listing's label for an evaluation is not printed (the word list); it is "the listing's evaluation, produced by HFLAV". "Parameters" → "decay coefficients". The listing's header's "ruled out" is paraphrased as "exclusions". The census's own word for a node's quantity is never printed. "A test of CPT invariance" is quoted as "test of CPT invariance" (the lifetime line prints "Test of CPT invariance"; both found in the text layer).
7. **III-46's flight age** is written with u for own time (the decay document writes τ(t)); 3.11 and Section 6 say so.
8. **`held_out_values`'s roots and residual** (3.31736, 1776.969027 MeV, −0.039027 MeV) are printed in 3.14 as the statement prints them, labelled a worked example, not carried; the statement is UNUSED in the audit.
9. **Picture 5** is the electron's fourth picture with two marks added (π±, K±), for 3.9.
10. **Message numbers** of the SPEC are not on the page (the check forbids them); the author's quotations carry their dates.
11. **The mean-life sources:** only BELOUS 14's value is printed beside the listing's average; the other five are named without values, because the text layer shifts the document-name column (a1 reads them on the PDF). The SPEC also prints only BELOUS 14's.

## The owed items, each with its holder (`OPEN_PROOFS.json`, 36 rows)

This page: PTA01 c1 `tau_instance` (after `build_particle`; worked example: the author's yes by name); PTA20 a single-sign own-clock mean (an observation, a2); PTA32 the census's 5-event charge cell (H3, a data item); PTA33 a1 and PTA34 a2 (data readings); PTA36 the physics derivation beside c1 if it is in the minimum set. Held elsewhere: `build_particle` (R441), X-g (R436), select_form (R102), the admission on five spaces (R045), EX-P05/P07 (R431), EX-P06 (R556), P8 (R107), the substitution k − 1 = (g − 2)/2 (`particle-muon` c2), D-5 (R690), the review of `moving_observer_reads` (R402), the freeze of D-1, D-8, `energy_closed`, D-6 with `history_total_kept` (R132), `poisson_epochs`/`rate_anchor` (R691, SPECIFIC), DAUGHTER-PARTITION (R661), IP3's parts (R757), the epochs (R083), ALARM 2 / X-14 (R072), the share in flight (t8), the channel odds (t9), R-PROBE (R710), the ownership map (R442), the physical reversal reading (R460), equal survival, AS-P03 to P09 and AS-P14 (R790), c2 `charged_family` (`pattern-flavour`), A7 (R668), TRIP-PHASE (R426), `pattern-colour` C1 (R745), the recomputation of `held_out_values` at full precision (H4, `pattern-inertia`).

## Every premise the page uses, labelled (the author's request of 6 December: none leaves out the Granularity and the Collapse)

| Premise | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|
| A2, one space per attribute | JUST IS (registry 1.0 to 1.7) | The Collapse: registry 2.2 ("no finer than an internal space") |
| The standing-wave axiom's whole-turn clause; C-LIFT | JUST IS candidate (AXIOM) | Granularity: it is Granularity's test (central insight 5) |
| TRIP-PHASE | DERIVABLE (UNTRACED today, R426) | Granularity with the Geometry's turn |
| A3.1, A3.2, A3.4, A3 item 5 | JUST IS candidates (AXIOM) | The Collapse obeys them (registry 2.1); nothing derives them from it |
| s = ħ (AN-1), the unit of charge (AN-8) | OBSERVATION (anchors) | Granularity holds s = ħ (registry 3.1) |
| C (AN-2) | JUST IS (registry 3.2) | No |
| Census rows (OC-1), their labels; the self flag | OBSERVATION; classifications and flag IMPORT | No |
| Correction 11: rows are constraints | decided on file | No |
| Electric P1 to P6, P5 | DERIVABLE candidate (UNTRACED) | Granularity with the Geometry's Form |
| The ν_τ tag's 0 through two beam-dump bounds | OBSERVATION through IMPORT reductions | No |
| τ⁺'s +1 and J; EX-P09 at the tau | IMPORT | No |
| Spin A1 to A3, M1; EX-P05 to P07 | DERIVABLE (UNTRACED) | Granularity (G18) for P05, P07; the Collapse for P06 (a kind's character kept by every collapse; candidate) |
| The QED pair cross section, the threshold's rise by spin, branching ratios (inside J's label) | IMPORT | No |
| I-store, CAP | DERIVABLE (UNTRACED) | Granularity (each store's floor); the Collapse (which modes a whole holds, C30) |
| SPEED-C | HINT | No route on file |
| D_τ (S035M) with its threshold models and "mν = 0" | OBSERVATION; the models IMPORT | No |
| P7, P8; k − 1 = (g − 2)/2 | DERIVABLE (UNTRACED; NOT YET SHOWN) | Granularity: what turns a packet's axes (G36) |
| The cross-section comparison inside k_τ's interval | IMPORT | No |
| The change of frame at one place (SR-1), its converse | DERIVED along one line; UNTRACED | No route on file |
| ROLLS-OCCUR at the parent's own wave | JUST IS candidate (registry 2.1) | The Collapse (C03) |
| DAUGHTER-PARTITION, DAUGHTER-READ | DERIVABLE or JUST IS candidate (UNTRACED, R661) | The Collapse: its outcome grouped into wholes (C54) |
| One share at every collapse; a Poisson number of collapses | UNTRACED (instance only) | The Collapse: ALARM 2 (C35) and the epochs (C60) |
| The epochs (one per clock cycle on each space) | HINT; the length NOT FIXED | The Collapse and Granularity (C60; the least step) |
| Each daughter's amount ≥ its rest energy (IP3) | DERIVED on IP3 (three parts labelled at `space-inertia`) | The Collapse and Granularity: momentum from MOMENTUM-1 (never a law) |
| The classifications of hadron daughters; B(τ) = 0 | IMPORT | No (ATTR-READ, Y53, is the Geometry's) |
| C-2, C-4 | OBSERVATION | The Collapse: C-4 is which flavour readings a collapse changes (C41) |
| The own time as the integral of f/γ | DEFINITION on `moving_observer_reads` (DERIVED from A3) | No: the Geometry's clocks (Y15) |
| The moving-clock conversion inside each listed mean | IMPORT | No |
| The sameness of the share in flight and at rest | not assumed; OBSERVATION decides | The Collapse: the share follows the physical volume (C11, C13) |
| AS-P03 to P09, AS-P14; τ⁺ as the 𝒞-image | DERIVABLE (UNTRACED, R790); OBSERVATION decides | The Geometry of each space; no route through the Collapse |
| The CPT pairing behind the pooled nodes | IMPORT | No |
| The relation of `lepton_ratio` / `held_out_roots` | IMPORT | No |
| The premises of E1 to E7 | IMPORT (comparison only) | — |

Unreviewed laws and imports the page names (none carries a result): the constant decay chance per unit time, lepton universality, special relativity's moving clock and local Lorentz invariance of the decay law, Dirac's 2 and the computed tau value, family and lepton number kept, the CPT theorem and the pooled node, the weak current making quarks, λ_G = 0, the listing's T/P/CP statements on the dipoles, "(V −A) theory predicts", the threshold's rise by spin, the lepton-ratio relation. UNTRACED: TRIP-PHASE, P1 to P6, spin A1 to A3 and M1, EX-P05 to P07, I-store, CAP, P7, P8, A-1e, L-1e, DAUGHTER-PARTITION, DAUGHTER-READ, one share and the Poisson number, AS-P03 to P09, AS-P14, the identification of τ⁺. Law list on the page (7.5).

## The audit of this page's own Lean (BUILD_COMMON_v2 item 1; by reading, no build)

| Statement held for the tau | Verdict |
|---|---|
| `r0013_*`, `r0014_*` of edition 3 (16) | ON CHAIN (C1's instance; general form on file) |
| the same 16 in editions 1 and 2 (32) | DUPLICATE |
| `CompositionEd3.mode_S035_*` (144) | ON CHAIN (C10's instance: read-backs of listed modes, constraint checks of D-6 and C-4; SPECIFIC in form; general form D-6 on file) |
| `SpinCompositionEd3.r0013`, `r0014`; `CompositionEd3.row0013`, `row0014` (4) | UNUSED (row read-backs held by `quark-attributes`) |
| `pair_0013_0014`, `pair_0013_0013` (2) | SPECIFIC (read-backs of `pattern-charge` 3.7's check) |
| `no_tag_gate` (1) | SPECIFIC (audited by `unify-weak`) |
| `row_counts`, `lepton_ratio`, `held_out_values`, `held_out_roots` (4) | UNUSED |

Numbers: 203 statements; ON CHAIN 160, DUPLICATE 32, SPECIFIC 3, UNUSED 8. Held elsewhere and called (the census statement, the images, the public analysis statements, the decay and batch drafts' statements, `moving_observer_reads`) are audited by their holders. Nothing removed. The build reports drift between the public clone and the patterns root for `lepton_ratio` and `held_out_values` only (known from the electron's item 11); the public statements are linked.

## Candidate insights (BUILD_COMMON_v2 item 2)

1. **One statement over the census's listed modes.** The tau's 144 mode certificates (and their analogues for every parent in `CompositionEd3\Modes01` to `Modes17`) are each a decided read-back of one listed mode against D-6 and C-4. One general decidable statement ("for every census parent and every listed mode whose daughters are classified rows, the charge and baryon balances are admitted or NO-READING, never an alarm") would make them instances, as the electron's candidate 2 does for the editions' copies. Status: candidate (pure mathematics over the data). Rows: PTA15; R132.
2. **Which lifetimes can anchor a Collapse constant at all.** The tau's means are pooled over both signs and read in flight; the muon's TM-10 is the one single-sign own-clock anchor on file. A census-wide tally by script of every finite lifetime cell by its node flag ("default node for all charge states") and by whether any reading is at rest would say, once for the series, which λ can be an anchor today (U3 applied everywhere). Status: candidate (a data item). Rows: PTA20; `lib-anchors` row TAU; R691.
3. **One missing step under three pages: is the share at each collapse the same in flight as at rest?** For the tau no rest reading exists (t8); `collapse-decay` 3.5 makes the share follow the physical volume on the separating options; the muon has on file both a stopped μ⁺ mean and the storage-ring samples (III-leptons Appendix C: 64.419 ± 0.058 and 64.368 ± 0.029 μs, DY), the one comparison at very different speeds. Compared at equal own-clock age through D-5, those muon readings are a constraint on the same Collapse property the tau's t8 needs (ledger C11, C13). Status: candidate (a property of the Collapse; OBSERVATION decides). Rows: PTA21, PTA10; R690.
4. **"Alone of the three" for every lepton in one line.** `energy_closed` with IP3 gives, for every parent and every listed hadron h with D_h above the parent's rest energy, every option with h among its daughters closed; the census-wide minimum (D_π⁰ among the 1010 hadron rows with a rest energy) makes this one constraint check for the electron, the muon and the neutrino tags together. Status: DERIVED (the statement is a substitution into `energy_closed`; the minimum by script). Rows: PTA14, PTA17.
5. **A register id in the electron's JSON.** `particle-electron`'s OPEN_PROOFS uses R456 for R-PROBE; the register's key R-PROBE is R710 (R456 is SHARES). A data item for the merge. Status: DERIVED by reading. Row: PTA23.
6. **Already on file, cited, not new:** central insights 36 (lifetimes fix r p only), 11 (the body's clock), 20 (kept on every history), 6 (the Collapse, its workings out of scope), 25 (R-PROBE), 13 (no Form selected by targets alone), 10 (one whole, one preparation).

## Object properties (BUILD_COMMON_v2 item 3)

`OBJECT_PROPERTIES.json`, 40 rows: Collapse 19 (workings out of scope, JUST IS; keeps every total, DERIVED; ROLLS-OCCUR, JUST IS candidate; groups its outcome into wholes, one_or_several DERIVED with DAUGHTER-PARTITION UNTRACED; daughters' totals and every history, DERIVED in scratch; options in excess unoccupied, DERIVED in scratch; the survival product and channel shares, DERIVED in scratch; draws among Granularity's options, JUST IS; the opportunity rate per space, NOT YET UNDERSTOOD; the same share at every collapse, NOT YET UNDERSTOOD; the share follows the physical volume, DERIVED for the direction, size NOT YET UNDERSTOOD; the channel odds for a named parent, equal survival of partners, what a registration reads, the rest-energy allocation, the action read in a decay: NOT YET UNDERSTOOD; per space with lifetime needing no space, JUST IS and DERIVED; a census reading is a collapse, JUST IS candidate). Granularity 8; Geometry 13; each with its ledger row (the field `ledger`, kept from the model's schema for the merge). None derives the Collapse's workings.

## Rebuilds (BUILD_COMMON_v2 item 4)

No published page of this id; no approved prose (the SPEC's search: none). Where the earlier sources said more or less than today's carriers (for the next edition; nothing published changes): the pages' tau lines (Flavour and Spin Patterns; Electric-Charge Patterns, the ν_τ row; the Higgs page HG-D03) are prose, no Lean, HINT or IMPORT; their November verdicts cited, never redone (mm1; lifetimes need no space of their own). III-leptons (29 November): carried at its labels; its III-46 "carried-clock premise" retired for D-5 on `moving_observer_reads`; its illustrative tau kinematics a worked example (waits); its words rewritten (C; own clock; observer on a platform; the amount of energy; collapse). The SPEC itself is behind three later or more precise carriers (items 1, 2, 4 above).

## The checks (outputs in `reviews\BUILD-particle-tau_work\`)

- `tools\build.py` (`CHECKS_build.txt`): 60 declarations resolved at their lines (PUBLIC 12, PUBLIC REVIEW PENDING 1, NOT PUBLIC 36, SCRATCH 9, GAP 1, DEFINITION 1); the 16 certificates of edition 3 identical, line for line, in editions 1 and 2; the 144 mode certificates tallied (charge admitted 50 / no reading 94; baryon admitted 53 / no reading 91; alarms 0; 153 boundaries, 9 certificates with two; strange transfer stated at 148: −1 at 21, 0 at 29, no reading at 98; 5 certificates state none) and no mode of S035 outside `Modes01.lean`; exact checks: the Lean band of S035M is the database value less and plus its two errors in exact fractions ([1776.84488494235588594, 1777.01738008800323055] MeV), √53/5 = 1.456021977856103654… against the database's 1.456021977856104, √(0.13² + 0.04²) = 0.136014705087354433… against 0.1360147050873544; drift: `lepton_ratio`, `held_out_values` (known).
- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 64 public links at v1.2.0 each at a declaration line; 8 lean-proofs links at gr-site-v2.26.0 each at its declaration (read at the tag); 113 index-repository links, files present; 156 ids unique, every required id present (claim, header, against, contents, s1 to s7, Appendices A to C, fig1 to fig5, p2-1 to p2-14, p3-1 to p3-14, E1 to E7, card-c1 to c4, s7-1 to s7-10); E1 to E7 each with five parts, part 1 IMPORT, part 3 naming a carrier; a hypotheses table in each of 3.1 to 3.14; 0 message numbers; the brief's words: 0 in our own sentences (reported apart: one "agree" inside the citation of a check's verdict, "agree after corrections C1 and C8"; "count" and "weight" only in Appendix C's Lean text).
- `tools\check_quotes.py`: 12 quotations of the author, all found in his archives; 27 quotations of files (III-leptons, the SPEC, the census Lean, the RPP 2026 tau listing's text layer with its ligatures read as letters, CA2b), all found (`CHECKS_quotes.txt`).
- `project\tools\check_words.py` (`CHECKS_words.txt`): page 0 in our own sentences (2 in Lean names); `OPEN_PROOFS.json` 0; `OBJECT_PROPERTIES.json` 41, all the field name `ledger` and its one description (the model's schema, kept for the merge).
- `project\tools\check_numbers.py` (`CHECKS_numbers.txt`): APPROX 0, CHOICE 17, VALUE 138; every hit read. CHOICE: "one place" (the whole's place; the change of frame at one place), "one evaluated value" and "one listed value" (a listing entry), "one metric" (the comparison side), "nine internal dimensions" (the series' line), "Three points" (a picture's description), "one point" (numbering), "one per clock cycle" (the epochs' hint), "one pooled value", "one listed charge state" (a definition). VALUE: the observations at full precision, the instance numbers (k = 1, n, m = 0 in quoted statements), Appendix C's Lean text. None picks a case for a general statement.
- `project\tools\check_L.py` (`CHECKS_L.md`): REGION 1, referenced (Section 6's sentence beside the no-difference text); FORMULA 10, OTHER 8: L_Q in two Lean statements, A-1e and L-1e, L_flight, Section 6's definition.
- `project\tools\check_local_links.py`: 184 local links, 76 web links, 0 problems.
- Render: `tools\render.py`, headless Edge, 15 blocks in light and dark (`renders\`). Looked at: the top (light), Pictures 2 to 5 (light and dark), 3.8 (dark), Section 5 (dark). Fixed after looking: Picture 2's branch labels crossed the branch lines (moved beside the parent boxes). Picture 4 is animated (SMIL); headless renders show its first frame. Readable in both themes.

## For Codex (THEORY_COMMON 8; not done here; Codex is out until 10 December, so a Claude data agent)

(1) a1: every tau line used here read again on the listing's PDF (the shifted document-name column; the five other mean-life readings; the violating-mode limits; S044CTT, S044CTN). (2) a2: the sources at their sources with every printed digit (BELOUS 14's reduction and any single-sign mean; BELOUS 07, AUBERT 09AK; ABLIKIM 14D, ANASHIN 23A, BAI 96; BRANDELIK 78, FELDMAN 78, KIRKBY 79; AAD 25BB). (3) If the audit chooses it: candidate insight 1's general statement over the listed modes. None touches general relativity; D-5 and the block E2 stay with Claude.

## For the author

This page builds the tau the way the electron was built: from the tau as it is seen, one standing wave read on each of the seven internal spaces, with nothing proved here that a general statement already proves. Its charge, spin and rest energy pass the same tests as the electron's. What is new is in its decays: its rest energy lies above the pion's and the kaon's, so it can break up into hadrons where the muon cannot, and every way it breaks up keeps its charge, its baryon number and its amount of energy. Every listed tau lifetime was measured on taus in flight and on both signs together, so none of them can fix the tau's Collapse constant, and the page says so instead of picking one; a lifetime of one sign, read at its source, would. What separates the tau from the electron and the muon is not yet understood. Nothing new to ask you; your question A7 (what small is) stands as already asked. One worked example (the tau's numbers put into the general construction) waits for your yes by name and is not shown.

## Tokens

As best I can tell: about 230 000 tokens read into context (the brief and its additions, PROOF_GATE, GR_PROMPT, the step briefs' T7 and standing additions, the SPEC whole, the electron's parts, tools and hand-back, three hand-backs' candidate insights, `collapse-decay`'s SPEC and the check's tables, the central insights' list and entry 36, the register and ledgers by search, III-leptons at its lines, the census and Lean by script, the listing's text by search, the renders looked at), and about 95 000 written (twelve parts and five pictures, five adapted programs and one new one, the two JSON files, this report). No sub-agent.

## Files

- The page: `particle-tau.html` (built from `parts\p00_head.html` to `p11_tail.html` and `parts\fig_*.html`).
- `OPEN_PROOFS.json`; `OBJECT_PROPERTIES.json`.
- `tools\`: `build.py`, `check.py`, `check_quotes.py`, `render.py`, `make_json.py`, `pagetext.py` (the electron's, unchanged).
- `reviews\BUILD-particle-tau_work\`: `CHECKS_build.txt`, `CHECKS_check.txt`, `CHECKS_quotes.txt`, `CHECKS_words.txt`, `CHECKS_numbers.txt`, `CHECKS_L.md`, `CHECKS_local_links.txt`, `CHECKS_render.txt`, `renders\`.
