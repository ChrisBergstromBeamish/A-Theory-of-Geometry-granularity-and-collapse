# SPEC · `pattern-charge` · The pattern in the electric charge space (K_Q)

**State (4 December 2026, 12:15 PST, by the clock).** THEORY_COMMON read; GR_PROMPT.md read. DONE: this specification (T0 with its PORT part, written as the model for the six other pattern documents), with the census Lean taken through the proof gate by classes. NEXT: the controller's read; list (a); the decision P1. **Aligned Sat 5 Dec 2026, 21:47 PST (by `date`)** by the series' consistency pass (`reviews\PATTERN-SERIES-ALIGN.md`): 3.5 cites `pattern-overview` 3.2; 3.8 holds `empty_signal` for the series. **Changed Sat 5 Dec 2026, 22:04 PST (by `date`)** by SERIES-ALIGN-2 (`reviews\SERIES-ALIGN-2.md`): secondary (4) points to `unit-electric-charge`; `fits_shift` cited at `lib-anchors`. Nothing derived; no other file changed. Read about 230 KB: the published page whole but its 110 row lines; the claims page; the census README by its electric, S3 and S4 sections; the Lean heads named below. **Changed Sat 5 Dec 2026, 23:26 PST (by `date`)** by SERIES-ALIGN-4 (`reviews\SERIES-ALIGN-4.md`): P2 (`photonZeroWave` to `space-charge`, G-c's K_Q instance). Nothing derived; no build.

**Sources.** SITE = `SITES\general-relativity\`: `Internal-Spaces\Electric-Charge\Patterns.md` (= `.html`, v2.10.0; source `III-pat-q.md`). PRL = `...\particle-reconstruction-lean-proofs\`: `internal-spaces\Electric-Charge\README.md` (claims page, LEAN-3: 96 claims), `Patterns\Finite\Census.lean`, `Roster.lean`, `Algebra.lean`, `Numerics.lean`. ROOT-L = `LEAN\patterns\`: `particle-patterns\` (README; `ParticlePatterns\Images.lean`, `Reconciliation.lean`, `Census\`, `CensusEd2\`, `CensusEd3\`, `PairsEd3.lean`, `Reversal.lean`; `reports\`); `quarks\evidence\census\` to `census-ed5\`; `Pilot\Pages\InternalSpaces\Electric\E1\Proofs.lean`; `wf\pages\electric\article\parts_v02\` (2.11, 3.11, 5.11, Figure C, Appendix A). AX: DEF Q-1; AXW; SEL-01; A3_AND_P0_v0.6 item 5; ANCHORS_v0.2; OBSERVATIONS_v0.1. TR: `docs\space-charge\SPEC.md`; Surveys A, D, E (Part VII, 33 to 40), GH_B; `plan\DOCUMENTS.json`. Edition: THEORY_COMMON §2; no result here cites G3, AN-5, SA-6, EP-1 or EP-2.

---

## Part F · functional (not load bearing)

**Working title.** *The Pattern in the Electric Charge Space (K_Q): On the Standing-Wave Axiom, Every Charge in the Particle Census Has a Wave (No Alarm), the Whole Particles Occupy Only the Steps −2 to +2, and the Listed Thirds Pass Only as Parts of a Whole.*

**What it builds.** (1) The test of one charge reading on K_Q, in general, from `space-charge`'s image Δℤ: a whole passes exactly when it is a whole number of steps Δ = κ_Q ħ, a window when it holds a step, a share always. (2) Its instance on every particle entry of the Particle Data Group's 2026 database (the census: 1,196 rows, five label editions), with what each passing cell rests on. (3) What the pattern leaves: the unoccupied steps, the empty searches, and no constant fixed.

**Points** (2.k, 3.k, 4.k, 5.k are one point).
- 2.1 The census is the observed population, read as constraints: the author (30 November 2026): "make sure the rest of the observed particles (all particles in the SM + all particles found in particle accelerators fit the pattern)".
- 2.2 The test of one reading: whole, window, bound, share (as above); a bound narrower than one step selects exactly one step.
- 2.3 The result, in every edition: 1,195 cells pass, 0 alarms, 1 with no charge given (f₀(2330)). What a passing cell rests on: 8 observations on the row's own tag, 247 through the daughters of a decay on the conservation axiom, 25 attributions, 901 assignments ("a statement about an assignment, never about an observation"), 2 search hypotheses, 12 parts with no test.
- 2.4 Five occupied whole positions, −2, −1, 0, +1, +2. The whole steps no listed particle has are exactly those of size 3 or more; each has a wave. Outside the listing, lithium nuclei at +3 are observed (AMS).
- 2.5 The thirds: the twelve quark rows (±1/3, ±2/3) fail the whole test and pass as parts. No measurement on file reads a part's charge inside a tagged whole; the top-quark window 0.64 ± 0.08 holds +2/3 and a continuum of other shares.
- 2.6 Particle and antiparticle: opposite listed charges on every pair found by entry and Monte Carlo number, never by charge. The census's two exceptions are the listing's self flags on μ⁻ and τ⁻, which their explicitly listed partners resolve. Three pairs have charge observed on both signs; the precision comparisons bound the sum of the two steps.
- 2.7 Neutral wholes: the neutron's bound is far narrower than one step and selects step 0; the photon and the neutrinos likewise.
- 2.8 The searches: on the axiom (domain D-SPACE) a separated fractional whole has no wave, so its true rate and its detected signal are zero; every search on file found none in its window. A whole of three or more steps has a wave and no rate from its charge alone.
- 2.9 The census fixes no constant of K_Q: every listed charge is a ratio to the proton's step (`space-charge` 2.11).
- 2.10 No census row reads the electric wave's energy, so no row bears on how charge enters the complete amount of energy (`space-charge` 2.14).
- 2.11 What is not yet understood (n1 to n5 below).

**Pictures.** Figure C, moved here from `space-charge` and rebuilt on the census: wholes by listed charge (filled bars −2 to +2), the twelve parts (outlined thirds), open circles at |m| ≥ 3 (a wave, no listed particle), lithium's +3 marked outside the listing. Figure D: the 1,196 electric cells as one bar by basis (8 · 247 · 25 · 901 · 2 · 12 · 1). Figure E: each pair mirrored across zero, the two self-flagged rows beside their partners. Figure F: the search windows (fractional: CMS, OPAL, DAMPE, Lee 2002; higher: S015) against the whole steps. No picture adds a claim.

---

## Part T · technical (load bearing)

Notation: Q = q/e, e = q_p (QD2); Δ = κ_Q s, s = ħ by the axiom and AN-1 (the series' one form, `pattern-overview`); a reading v of row r on K_Q is `Reading .electric` (whole q, share q, band [lo, hi], limit |q| < u); K = {−2, …, 2}. Labels in full; AXIOM, DEFINITION and DECISION are the library's labels for the core.

| k | (G) general statement | Hypotheses, labels | Library | Lean on file | (I) |
|---|---|---|---|---|---|
| 3.1 | R_Q(r): a whole q for a row not flagged as a quark, a share for a quark-flagged row, each property window as printed | census values at their labels (OBSERVED on tag; via daughters; IMPORT assignment; attribution; search hypothesis); quark routing on the family flag, IMPORT | OC-1 (census ed. 5) | `CensusRow.electricReadings` (def) | none |
| 3.2 | ∀q ∈ ℚ: Admitted(whole q) ⟺ ∃m ∈ ℤ, q = m ⟺ returnMultiplier(q, 1) = 1; on TRIP-1's route ⟺ WaveExists | standing-wave axiom AXIOM (msg_1047); P5 DEFINITION (DEF Q-1); QD2 DECISION (AN-8); step relation Δ = κ_Q s UNTRACED; TURN-Q UNTRACED (selector); D-SPACE (EP-12, not yet understood) | DEF Q4a, Q4b; `space-charge` 3.8 (cite) | `lattice_iff`, `electric_return`, `electric_trips` | `fractional_roles`: ±1/3, ±2/3 fail |
| 3.3 | Admitted(band) ⟺ ∃m ∈ ℤ ∩ [lo, hi]; Admitted(\|q\| < u) ⟺ ∃m, \|m\| < u; ⌈lo⌉ = ⌊hi⌋ = m ⟹ m alone; 0 < u ≤ 1 ⟹ m = 0 alone | mathematics | DEF Q2, Q4 | `charge_window`, `neutral_window`, `unique_sector_in_band`, `only_zero_under_one_step` | neutron: Baumann 1988, \|q_n\| ≤ 1.5 × 10⁻²¹ e (68%) ⟹ m_n = 0 |
| 3.4 | ∀q: Admitted(share q); ∀q ∃ modal data in a whole of one step with a part reading q | the Form (selected, SEL-01) | `space-charge` 3.10; DEF Q4c | `share_admitted`, `share_window`, `share_in_unit_whole` | the 12 quark cells: no test |
| 3.5 | the series' one census statement, `pattern-overview` 3.2, at σ = Q (cited, not restated); with 3.2 to 3.4 each passing reading has its wave | 3.2 to 3.4; census rows as constraints (msg_950, HINT) | OC-1 | `admitted_every_value`, `admitted_every_observed`, `alarm_iff`, `observed_alarm_iff` (`pattern-overview` 3.2's) | 1,196 certificates per edition; `counts_electric` = (1195, 0, 1) |
| 3.6 | ∀ population with occupied whole set P ⊆ ℤ: ΔP ⊆ R(A_q) = Δℤ; each unoccupied step of Δ(ℤ ∖ P) has a returning wave | 3.2 | `space-charge` 3.8 | `Candidate` (def); E1 `turnImage_proof` | P = K: `observedInImage_proof`, `sectorsLeft_proof` (R(A_q) ∖ ΔK = {mΔ : \|m\| ≥ 3}), PROVED, review pending; census candidate cells, ed. 3 |
| 3.7 | ∀ pair (a, ā) found by entry and MC number: Q_a + Q_ā = 0 is checked; a self-flagged row has q = −q ⟹ q = 0; a pair bound under one step fixes m_a + m_b | listing pairing IMPORT; the antiparticle as the reversed wave AS-P11 UNTRACED, G4 central principle; the CPT pairing IMPORT (103 flagged cells, 25 census-made rows) | DEF Q3, Q3a, Q3b; OC-8; `space-charge` 3.5 (cite) | `Reversal.fixed_charge`; `PairsEd3` (665; charge 663 / 2); 6 pair theorems; PRL `conjugate_census`, `conjugate_values` | CEN-0011 μ⁻, CEN-0013 τ⁻: alarms on the IMPORT self flag, resolved by the explicit rows |
| 3.8 | ∀ preparations k: zero true rate ⟹ s_det = Σ_k X_k ∫ r_k a_k ε_k dy = 0; on 3.2 with D-SPACE a separated fractional whole has zero true rate | 3.2; each search's exposure and response IMPORT | OC-6; DEF Q4b | `Receivers.empty_signal` | S027, S015, S025 as constraints; yields: P1 |
| 3.9 | every listed whole charge is m_iΔ/(m_pΔ): its row in (L, v, α, κ, s) is zero, so the census fixes no constant | — | `space-charge` 3.11 (cite; not proved again) | `Ranks.q_ratio_rank` (`space-charge`'s); `fits_shift` (`lib-anchors`', the joint register, `pattern-overview` S3; cited) | separate tests: `q_separate_tests` (0.36, 0.52, 0.68 reported errors); `anchorTestDisjoint` |

**Function cards to write: none.** Every statement is called from the library; the census certificates are instances by substitution (G2). **G8:** N = 0, S = 0, W = 0; T = 0 on P1's default (else 3). The certificates are instances by observation, constraints by the author's word (R1), not new proofs. G3: K and the listed values are observations put into general statements; no approximation in 3.1 to 3.9. G4: no special place.

---

## The census Lean through the proof gate, by class

| Class | Lean | Verdict | Goes to |
|---|---|---|---|
| General electric theorems | Images: `lattice_iff`, `electric_return`, `electric_trips`, `charge_window`, `neutral_window`, `unique_sector_in_band`, `only_zero_under_one_step`, `share_admitted`, `share_window`; `Receivers.empty_signal` (held here for the series, `pattern-overview` S5); `Reversal.fixed_charge` | GENERAL | Section 4 (3.2 to 3.8); Reconciliation's `alarm_iff`, `admitted_every_value`, `admitted_every_observed`, `observed_alarm_iff` are `pattern-overview` 3.2's, cited in 3.5 |
| Instances by a chosen number | `complementary_circles` (modes 1, 2), `share_in_unit_whole` (one step), `fractional_roles` (the four thirds), `Algebra.sector_rows` (m = −2 to 2), E1 `sectorsLeft`, `observedInImage` (P = K), E1 `extra217` | INSTANCE, each named; `extra217` duplicates `only_zero_under_one_step`: cite the general | Section 4 list |
| Generated certificates | per edition 1,196 electric row certificates (of 8,372 row–space), 6 pair theorems; `PairsEd3` 665 (charge column) | INSTANCE of `Certifies`, given meaning by 3.2 to 3.4 through `admitted_every_value`; their docstring reads "Generated from the hash-verified census by gen_reconcile.py.", and must begin "Instance of" (THEORY_COMMON §4; msg_1284) | one card for all; the table in an appendix |
| Read-backs of listed data | Coverage `counts_*` (×3); PRL Census: `row_counts`, `charges_known`, `charge_histograms`, `fractional_and_whole`, `conjugate_census`, `conjugate_values`, `all_paired_narrow`, `all_paired_wide`, `frozen_lines`, `row_25_is_Q123`; E1 `fracIds`, `pairIds` | SPECIFIC by the number test: observations, not claims of the theory; constraints. Two populations (PRL 109 and 1,170; census 1,196) check the same thing twice (G2) | the census carries; PRL's stay with the published page |
| Arithmetic on source numbers | E1 `extra52`, `extra57`, `extra200`, `extra204_215`, `extra227`, `extra414`; `q_separate_tests`; E1 `anchorTestDisjoint` | checks of observations | Section 7 |
| Toy calculations | E1 `cmsYield`, `leeCount`; `Numerics.lee_expectation` | T; they carry rounded inputs (R2) | P1 (default: out) |
| Moving out | `delta_exhaustion`, `nucleon_inverse`, `pion_relations`, `antiproton_closure`, `difference_alone_*`, E1 `bottomFamily`, S3 composition → `quark-attributes`; E1 `photonZeroWave` → `space-charge`, K_Q's instance of the zero kernel held at `object-geometry` G-c (its name to lose "photon", a Lean task; the emptiness of light's stores is `attr-amount-of-energy` C2; `particle-photon` cites both: queue P2); Roster `five_mode_counts`, `blind_daughters`, `total_fixes_no_component`, `shear_roster` → Part VIII (`bsm-pattern`, `bsm-new-particles`); E1 `colourCensus` → `pattern-colour`; `q_si_values` → the anchors file; Ranks, Constants, `q_scaling_family`, E1 `electricFibre`, `forwardRows`, `extra471`, `oilStep`, `clockChange` → `space-charge` (cited) | — | as named |
| Set aside | E1 `rowJoinCovered` (gap 31) | (d) | — |

**Editions.** Lean exists for editions 1 to 3; 4 and 5 relabel J and P only. The electric labels are the same in editions 2 to 5 (OC-1 reads edition 5); edition 1 differs only in 253 cells (247 now through daughters and 6 now on own tag were then assignments). Edition 3, the last with Lean, carries; 1 and 2 stay as history. ParticlePatterns had one independent review with its disposition; its axiom scan is clean on 9,639 theorems per edition; it is not public (04 B4, B10).

---

## The four lists

- **(a) Solvable now (7):** a1 regenerate the census Lean's docstrings as "Instance of …" naming 3.2 to 3.5 (`gen_reconcile.py`, `gen_pairs.py`; the Lean writer; no proof changes); a2 bring labels to the edition (next section); a3 state the population: census edition 5, Lean edition 3, the page's 109 and 1,170 lists kept with the published page; a4 the reviews of the E1 proofs used ("PROVED, review pending": `turnImage`, `sectorsLeft`, `observedInImage`, `fracIds`, `pairIds`, `extra52` to `extra414`, `anchorTestDisjoint`); a5 the word check of the carried prose (L1 to L9); a6 three physics derivations (3.3, 3.5, 3.8; those of 3.2 and 3.4 are `space-charge`'s 2.8 and 2.10); a7 Figures C to F and the established-physics block.
- **(b) Not solvable without a hint: none.** What is not yet understood is a task for the mathematics or waits on observation: **n1** which waves make their own trips (D-SPACE or D-JOINT, EP-12): the author (30 November 2026): "The science can tell us"; a separated fractional whole would select D-JOINT; none found (OC-6: none between 0.15 e and 0.85 e among 1.7 × 10⁷ drops). **n2** which wave a tagged antiparticle prepares (AS-P11, G4): the author (30 November 2026): "We don't get to make this decision. It's what the math and observations tell us."; charge observed on both signs: 3 pairs. **n3** why listed wholes stop at ±2: on file only on the composition H-ADD (S3; `quark-attributes`; UNTRACED and IMPORT); no general statement for a whole of any number of parts; nuclei reach +3. **n4** the rate at which a whole of a given step is made: none from charge alone; the odds of a collapse are settled (THEORY_COMMON §2a, ODDS-1), and writing them for a production event is Part VIII's task. **n5** a part's charge inside a tagged whole: ⟨J[g_k]⟩ = −J_k/2 (`space-charge`'s); no registered internal probe on file.
- **(c) Lean to write: none.**
- **(d) Set aside by the author (3):** d1 gap 31, the table's fourth column: "set it aside." (2 December 2026). d2 the page's Appendix D row on individual placement: "yes to all 6 questions above." (1 December 2026), item 3 of which, as the archive records it, was "drop the "independent identification" demands, census rows as constraints". d3 the inner workings of a charge-changing event: the author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"." The totals kept in every collapse (A3 item 5) and the odds (n4) stay in scope.

---

## UNTRACED then, carried now

| On the page | Label there | Now | Carrier |
|---|---|---|---|
| CU-P11, the signed whole return of every complete packet | UNTRACED | AXIOM: the standing-wave axiom | the author (2 December 2026), "yes" to its wording (AXW); DEF Q4a; the TRIP-1 docstrings relabelled |
| P5, q = κJ_Q, κ > 0 | UNTRACED | DEFINITION; QD1, QD2 DECISION (AN-8) | DEF Q-1: "Electric charge is the attribute that has the characteristics Q1 to Q6" |
| P1 to P4, P6 (interval, two oriented values, action, fixed ends, finite energy) | UNTRACED | selected: sufficient, not unique (SEL-01) | msg_1045; the choice among candidates is `space-charge` b1 |
| OPL-0240, charge balances across a complete event | IMPORT | AXIOM: A3 item 5, "The totals of the readings are kept in every collapse" | A3_AND_P0_v0.6; the author (30 November 2026, HINT): "It has to be conserved because the probabilities of where it goes add up to one" |
| the primitive-sector identification | UNTRACED | QD2 DECISION for the unit; the step relation Δ = κ_Q s stays UNTRACED; s = ħ (AN-1) | DEF QD2; AN-7, AN-8 |
| AS-P11 | UNTRACED | stays UNTRACED; G4 is the later principle | DEF Q3b; n2 |

So the 247 daughter cells rest on A3 item 5 and on the daughters' own listed charges; being integers, they cannot fail the whole test apart from those labels. H-ADD, PH-P02 to P14 and OPL-0005/0007 keep their labels and leave with their content.

---

## What exists and what must change (PORT)

The published page's prose is carried word for word where it carries over: THEORY_COMMON §3 reads the author's "The prose there is perfect." (1 December 2026) as covering the internal-space pages, and this page stands under Internal-Spaces. Sentences made out of date are LISTED (L1 to L9), not changed.

| Section | Carries over (word for word) | Rebuilt | Retired or moved |
|---|---|---|---|
| Claim box, header | | claim in words and mathematics; Requires (AXW, DEF Q-1, A3 item 5, OC-1, `space-charge` 3.5, 3.8, 3.10, 3.11) · already proved (3.2 to 3.8) · proves here: nothing new · exports (the census verdict, K, the unoccupied steps) | |
| 1 Intro | the abstract; "The pattern of this space"; §8's three summaries | the numbers to the census | |
| 2 Points | P (wholes, relative precision, pairs, inside wholes, range); L's tables | 2.1 to 2.3, 2.10 | M's Form and modal sums → `space-charge` 3.1 to 3.3; the photon → `particle-photon`; the Δ inverse → `quark-attributes`; III-search → Part VIII |
| 3 Mathematics | V's two tables; equation (5) | 3.1 to 3.9 | N1 to N4, N6, N7 → `space-charge` 3.11 and AN-1 |
| 4 Cards | | by class, above | the PowerShell program as a carrier (kept in 7 as reproduction) |
| 5 Status | the claims page's statuses, brought up to date (q-O1 carried by the census; the BLOCKED rows closed in E1) | after (a) | |
| 6 Definitions | | census fields, `Reading`, `Admitted`, `Certifies`, `Candidate`, K, Δ, P | |
| 7 Rest | §1's q-O1 to q-O4, §2, §7's tests; the search tables | premise table and law list to the edition | Appendix D rows 3 and 5 → (d); the yields → P1 |

**Listed:** L1 "CU-P11 … UNTRACED" (abstract, M, Outcomes, L, §§3, 6, 8): now the axiom. L2 "electric P5, UNTRACED": now a definition. L3 "OPL-0240, IMPORT": now A3 item 5. L4 "No tested pair fails" and the "548 pairs" of DEF Q3 and v0.2's 2.11: 107 of the frozen list's 108 distinct (entry, MC) keys are also in the wider list (checked by program), so 548 counts checks in two lists, not 548 distinct pairs; the census pair table has 665 cases and the two self-flag alarms. L5 "a common horizon" (Appendix C, own voice): causal boundary. L6 "no separate field store": field as a thing. L7 "count" 45 times: most count rows and may stand; one by one. L8 "first-order variance" (N5) and "suffice to first order" (N6): approximations, failing G3; they move with N to `space-charge`. L9 the frozen 109 and 1,170 against the census's 1,196. Nothing found rests on the first paper.

---

## The line to `space-charge` (word for word as its SPEC states it; "this document's" there is `space-charge`'s)

"A statement over the waves of K_Q (readings, floor, the image Δℤ, the share range, the space's constants) is this document's. A statement that names a particle, a listing row or a measured particle value is `pattern-charge`'s (the census, the 548 pairs, K = {−2, …, 2} against Δℤ, the searches), `quark-attributes`' (uud, udd, the Δ quartet) or the anchors file's. `pattern-charge` cites 3.11 and does not prove it again. The intro's one census sentence stays and links there."

Applied: Figure C and the 28 cards A.38 to 40, 42, 71, 72, 75 to 84, 86 to 94, 96, 107, 130 come here (`space-charge` D3, its default); A.34 to 36, 68 to 70, 73 go to `quark-attributes`, A.95 to `pattern-colour`, A.106 to the anchors file. Of the 28: A.86, 92, 93 are P1's yields; A.87, 88 (five-mode roster) are cited and handed on to Part VIII; A.94 is d1. To align in both SPECs: "the 548 pairs" (L4).

---

## Exactly where this goes against established physics

- **Premise (Standard Model, IMPORT):** charge comes in whole units through the representations and hypercharges assigned to each family, and each quark's third is fixed by its assignment. **The mathematics:** on the standing-wave axiom every complete wave of every family has q ∈ Δℤ with one Δ = κ_Q ħ, with no representation (3.2; `space-charge` 3.8); every listed whole passes; the Form does not fix the thirds: every share passes (3.4), and the listed thirds are assignments that the electric Form does not select (only H-ADD with the Δ exhaustion selects them, `quark-attributes`). The burden is on the premise that whole units need the assignments. **Deciding observations:** the signed moment ⟨J[g_k]⟩ = −J_k/2 on a tagged whole (none on file); a separated fractional whole (none found, OC-6).
- **Premise (CPT pairing, IMPORT):** an antiparticle carries the opposite charge by the CPT theorem; the census carries it on 103 flagged cells and 25 census-made rows. **The mathematics:** the reversal gives −q at equal energy (`space-charge` 3.5); which wave a tagged antiparticle prepares is n2. Agreement on charge is no result; the two operations part on parity (census S4, Appendix C). **Deciding observation:** a relative-parity reading on one fermion–antifermion system (not on file).
- **Premise (general relativity with Maxwell):** the balance of a charge-changing event is carried by changes that move at the speed of light. **The mathematics:** A3 item 5 keeps the totals in every collapse and A3.4 has every change act at once; no theorem here has a propagation time. **Deciding observation:** none named yet for charge.
- **Not touched:** general relativity's merging of the frames' values into one event horizon (its term): no row gives two frame-specific readings. Einstein–Maxwell sourcing is `space-charge`'s block; no census row reads E_Q.

## Secondary documents

(1) The published "III-pat-q · The pattern of the electric charge space" (v2.10.0), as a moved page with its frozen lists and its program. (2) The census editions 1 to 5 (summaries, label rules, the 2026 Listings) as the evidence page. (3) The census pair table, charge column, with the two self-flag rows. (4) `unit-electric-charge`, the index document since msg_1353 (its a8 and S3), in place of the old page "The Unit of Electric Charge" (CU-P01/P12: Millikan, Anderson, STAR, AMS). (5) The search lines S015, S025, S027 with equation (5), shared with Part VIII. (6) The claims page (LEAN-3), superseded by Section 5.

---

## For the author

**Reports (nothing to answer unless you disagree):**

- **R1. The census stands as constraints, each row an instance.** The 1,196 certificates per edition are instances of 3.2 to 3.5, not new proofs (N = S = W = 0). This rests on your words: "all particles in the SM + all particles found in particle accelerators fit the pattern" (30 November 2026); "We can reconcile these patterns with the observed patterns" (30 November 2026); "yes to all 6 questions above" (1 December 2026, item 3: census rows as constraints); "The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry." (27 November 2026); "The case specific lean proof can ONLY use a generic lean proof and show that this is a valid example of the proof." (4 December 2026).
  Searched: "fit the pattern|census|all particles in the SM|particle accelerators" and "constraints? used to help|as constraints|census rows" in both archives (`git grep -i --no-index`): found msg_880, msg_881, msg_882, msg_883, msg_891, msg_913, msg_923, msg_950, and msg_118, msg_694/695, msg_884 (12 November archive); in the 3 December archive only msg_1326 and msg_1327 (the index titles); report folders by file name (yield, toy, worked, census, search, pattern, charge): `PROOF-2_WorkedFall.md` (gravity) and the build logs of `Patterns.Finite.Census`, nothing in the author's words.
- **R2. Full precision.** The Lee yield (A.93, then A.86) uses 6.022 × 10²³ for Avogadro's number, exact by definition at 6.02214076 × 10²³, and carries the rounded 4.22 into 4.94: a rounded number carried into a calculation (rule 11). Searched: none needed (a finding in the files; THEORY_COMMON §2a: constants fixed by definition stay exact).
- **R3. Two census alarms, against the listing, not against you.** The listing gives μ⁻ and τ⁻ the self flag at charge −1; read as "its own partner" that needs q = −q, so q = 0. The alarm rests on the IMPORT flag; the explicitly listed μ⁺ and τ⁺ rows give opposite charges. An alarm decides nothing about your ideas. Searched: "antiparticle|anti-particle|CPT|opposite charge" in both archives: found msg_691, msg_789, msg_891, msg_903, msg_905, msg_906, msg_924 to msg_926, msg_937, msg_938 (12 November archive), none in the 3 December archive; nothing on these two flags.
- **R4. "548 pairs" counts checks in two overlapping lists** (L4): the distinct pairs of the published lists are the wider list's 500 or very nearly; the census table has 665 cases. Searched: as R3, and "548" in both archives: no message.

**P1 (decision).** The published page multiplies a hypothetical 1 fb cross section by the CMS exposure (5⟨aε⟩ events) and Lee's oil by the published limit (about 4.94 before selection), and says itself that this "does not reproduce the experiment's confidence procedure"; no result rests on either. Under the proof gate these are toy calculations. Do they leave the document (default), or stay in a box marked "TOY CALCULATION (not load bearing)", recomputed at full precision?
Searched: "toy calc|toy example|worked example|yield|expected (count|signal)|cross section" in both archives (`git grep -i --no-index`): found msg_1184 and msg_1189 (worked examples only once the theory is complete; a toy calculation only to illustrate a general counterexample, marked), msg_1284 (case proofs only as instances), msg_1116 (a worked-example document for relativity); nothing on these yields. Report folders `LEAN\gemini\reports\proofs\` and `LEAN\patterns\reports\` by file name (yield, toy, worked, census, search, pattern, charge): `PROOF-2_WorkedFall.md` (gravity) and build logs; nothing on them.

**Joined, not asked again:** `space-charge` D1 (the template), D3 (this SPEC takes its default), D5 (κ_Q's uncertainty; unused here, every reading being a ratio); 04 B3 (the hold on particles), B4 and B10 (where ParticlePatterns is published).
