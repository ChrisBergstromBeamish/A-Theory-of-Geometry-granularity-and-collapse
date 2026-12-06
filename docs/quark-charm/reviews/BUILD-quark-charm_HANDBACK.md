# BUILD-quark-charm · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 12:45 PST, written 13:19 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E4 and E6 only, and in card c4). The page `docs\quark-charm\quark-charm.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box; header; the block on established physics, E1 to E6; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. The charm is an instance of the one general construction (A11, decided on file): wherever the up's (or the down's, the strange's, F560's) general statement carries a result, the page cites it. The 8 re-proofs of the up's propositions and the 8 calls into the up's and the down's case files are listed as such (page 4.3) and none is written or cited as a carrier. No proof of any kind written (the author's hold until all waves are built). `OPEN_PROOFS.json` (18 rows) and `OBJECT_PROPERTIES.json` (18 rows) written. All checks run and read; rendered in light and dark (32 screenshots in `renders\`) and looked at. No sub-agents. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); later the independent review (T8).

Paths are under `TR\docs\quark-charm\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The charm quark**, kept.
- Working title (subtitle), the SPEC's word for word: *The Charm Quark as a Two-Thirds Share of One Whole Standing Wave on the Seven Internal Spaces, Its Flavour Reading at Equal Charge, and the Anticharm.* Why that strong: CH-V1 (`charm`, an instance of `first_share`, itself an instance of the up's `signed_cosine_readout`) reads +2/3 in mode one of a neutral whole that passes the whole-turn test; F560 (`phase_witness_constant`, `reflection_reverses_witness`, public v1.2.0) with `same_charge_independent_flavour` carries "its flavour reading at equal charge"; the reversal readings carry "the anticharm". "Particle", "identified charm" or "derived value" would claim more: a charm share's 2/3 is comparison (TYPE-EXTENSION, CEN-0027, IMPORT) and preparation data; C = 2W_F would read the preparation's normalization back.

## Each claim with its carriers (claim box C1 to C5)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | The electric share is the up share's statement; the charm's whole H_s reads 2s/3 in mode one with Q = 0, E_Q = 2abs(s); charged whole Q = s, E_Q = 4abs(s)/3; a lone ±2/3 share fails the whole-turn test (D-SPACE) | the up's `signed_cosine_readout`, `modal_persistence_closed`, `separated_return_closed` (PROVED, PUBLIC); `wave_exists_iff_wholeTurn` (PUBLIC); `first_share`, `whole_accounts` (instances, NOT PUBLIC) |
| C2 | ω abs(J) ≤ E for every μ, ω ≥ 0; a circle attains it for every μ, ω > 0; the charm's +2/3 rests on TYPE-EXTENSION (IMPORT) and A₁² = 2/3 (UNTRACED); the split free on file at Q = 0, E_Q = 2E₀ only | `mode_energy_bound_closed` (PUBLIC); `circular_witness` (NOT PUBLIC); `continuum` (SPECIFIC); c6 (ii) owed |
| C3 | W_F = Re(z₁² z̄₂) constant in free motion for every Ω, t, z₁, z₂; reversed by z₂ ↦ −z₂; the reflection multiplies mode n by (−1)^(n+1) for every L > 0, n, ξ | F560 `phase_witness_constant`, `reflection_reverses_witness`, `reflection_sign` (PROVED, PUBLIC; on flavour P1 to P3, UNTRACED); the general T_mn owed at `space-flavour` f2 (R495) |
| C4 | Classified changes (2, 0, −1, −1, 0) and the conjugate (constraint checks); floor Σ nω abs(a r_n) on five modes (SPECIFIC), parent 5, daughters 4 + 2 in J_*ω₁; the symmetric drive's zero projection on every even mode; the tag invertible exactly at 1 − w₊ − w₋ ≠ 0 | `classified_vectors`, `daughters` (C); `sharp_floor` (S), `channel_floors`; `midpoint_even_projection`, `tag_rank` (GENERAL, NOT PUBLIC) |
| C5 | 𝒞 twice = identity on every column, with or without 𝒫_F; alike on the electric column; (κ, η) per reading; bilinear W_F ↦ −iW_F; which reading is physical not yet understood | `both_columns`, `competing_actions`, `reading_S4` (NOT PUBLIC); the down's `real_clock`, `joint_clock`, `hermitian_clock` (NOT PUBLIC); `continued_bilinear` (NOT PUBLIC) |

Points 2.1 to 2.10 map to 3.1 to 3.10; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier, or differs from the SPEC (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. Differences from the SPEC, each at the carrier's exact strength:

1. **The split (SPEC 2.3: "A whole's Q and E_Q do not select the split (a continuum)").** The carrier `continuum` holds it at Q = 0 and E_Q = 2E₀ only (the SPEC itself classes it SPECIFIC, card c6). The page states it at that strength and names c6 (ii) for every charge and energy. The state of the carrier, not a weakening.
2. **The class G′ calls.** The SPEC: "Each card cites the general statement instead (... in the general files c1 makes)". Those files do not exist yet, so the page cites the down's statements (`Quarks.Down.Anti.Closed.real_clock`, `joint_clock`, `hermitian_clock`, `Lemma.inverse_return`) and the up's `baseline`, `full_rank`, which are general in content but still sit in case files; it says so ("in the general file c1 makes").
3. **`circular_witness`.** The SPEC lists it among the copies; read, it holds attainment for every μ, ω > 0 (wider than the up's circle readings at μ = 1, ω = n), so the page cites it as the charm's general step of `sharp_floor`. Stronger fidelity, not a weakening.
4. **`laboratory_ports`.** Cited at its holder (`Quarks.Strange.Wholes.Lemma.laboratory_ports`); the charm's copy is listed as a call.
5. **a8's sentence** is quoted as the words of the list of 1 December 2026 ("Decided without a question"), not as the author's own words: it is that file's text.
6. **c4.** The SPEC quotes III-charm's covariance "at first order"; the page writes "III-charm keeps only the linear term, and the proof gate passes no approximation" (same content; the phrase is on the word list).
7. **"The observations on file fix only ωk"** (SPEC, the established-physics row) is cited to its holder, `attr-antiparticle`'s claim on amounts and clocks.
8. **Worked examples.** The SPEC's G8 counts W = 3 (CH-KF, CH-FLOOR, CH-V2-READ) plus the two verdicts. The page's six blocks W1 to W6 hold those five and the named instance theorems of the charm's files (`first_share`, `whole_accounts`, `distinct_neutral_spectra`, `detuned`, `same_charge_independent_flavour`, `driven_reading`, `marked_overlap`, `prepared`, `susceptibility`, `zero_tide_test`, `prepared_response`, `share_real`, `share_joint`, `conjugate_columns`, `continued_trial`) and III-28's tilt numbers: all are listed here for the author's yes by name. No toy calculation (T = 0).

## The owed items, each with its holder (OPEN_PROOFS.json, 18 rows)

`build_particle` and c7 (R441; `build-particle-overview` c1); c1 GENERAL-MOVE and c2 RELABEL (this document, after the up's c1; placements, no statement); c3 KERNEL (this document); c4 PART-I CLOCKS (this document and `quark-up` c4; R097, `object-geometry` a3); c5 ANCHORS (`lib-anchors` c1); c6 (i) and (ii) (this document; candidate R463 at `space-charge` c6); the charm share's value, a10 and c9 (this document; `quark-up` c9, R453; R462); T_mn (R495, `space-flavour` f2); which flavour readings the collapse keeps (R487, `collapse-decay`); the tag-to-wave map and R-PROBE (R456, `quark-attributes`; Collapse C29); D-SPACE or D-JOINT (R053, `objects-framework`, `object-granularity`); the physical reversal reading (R460, `attr-antiparticle`); A7 (the author); `Quarks.All.Table` (R461, `quark-up` c8); the scalar spin branch and A5 (R457, `pattern-spin`, `space-spin`); the a9 samples (this document, sources and data).

## Every premise the page uses, labelled for the author's question of 6 December

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| The standing-wave axiom; CU-P11's whole-turn clause; C-LIFT | AXIOM | JUST IS candidate | Granularity is this test (insight 5) |
| A3 (A3.1 to A3.5) | AXIOM | JUST IS (A3.1, A3.2); DERIVABLE form on file for A3 item 5 | the Collapse obeys it (registry 2.1) |
| Electric P1 to P6 | UNTRACED | DERIVABLE candidate (SEL-01: sufficient, not unique) | no; the Geometry's Form |
| Flavour P1 to P3, P6 | UNTRACED | DERIVABLE candidate (no selector) | Granularity (the flavour closing) with the Geometry's Form |
| The preparations P_s, H_s, the station | UNTRACED | OBSERVATION decides (the tag-to-wave map) | the Collapse (what a tagging registers, C29) |
| TYPE-EXTENSION; CEN-0027 | IMPORT | IMPORT; OBSERVATION could fix it (a10) | no |
| BN classifications; BN-CONJ | IMPORT | IMPORT | no |
| The whole charges | OBSERVED (via daughters) | OBSERVATION | the Collapse keeps charge |
| AS-P11 | UNTRACED | DERIVABLE candidate or OBSERVATION | no route on file |
| AS-P03 to P09 | UNTRACED | OBSERVATION decides (R460) | no route on file |
| SIGNED-ATTRIBUTES, QUADRATIC-READOUT, CONTINUED-COORDINATE | UNTRACED | OBSERVATION decides | no route on file |
| D-SPACE or D-JOINT | not chosen | OBSERVATION decides or DERIVABLE from what the Collapse acts on | the Collapse (registry 2.2) and Granularity (TRIP-DOMAIN) |
| The totals route's premises (COLLAPSE-FORM, SEPARATE, ATTR-READ, DAUGHTER-PARTITION, DECAY-AS-PHASE, DAUGHTER-READ, OUTCOMES-AS-GROUPINGS) | UNTRACED as formalizations | DERIVABLE candidates; SEPARATE a JUST IS candidate (registry 2.2) | the Collapse |
| Flavour changes in weak decays (not a conserved total) | OBSERVED (FL4); labels IMPORT | OBSERVATION | the Collapse keeps only conserved totals |
| q = κ_Q ΣJ_n; e = κ_Q s_q | IMPORT | IMPORT | Granularity fixes s (registry 3.1); κ_Q no |
| GP2 to GP6; EQP1 to EQP6 | UNTRACED | DERIVABLE candidates | no route on file |
| EC-canonical (force as a gradient) | IMPORT | IMPORT (comparison until rederived through the offset of the density's centre) | the Collapse's odds (insight 4) would replace it |
| IP3; the second paper's premises 2, 3, 5 | IMPORT; HINT | IMPORT | momentum from the Collapse and Granularity (insight 4) would replace IP3 |
| Special relativity at a place | IMPORT, reduced | IMPORT | no |
| One clock for every part of a whole | HINT (30 November 2026) | DERIVABLE (a3 owed, R097) | no; the Geometry (M3,1) |
| C = 2W_F | UNTRACED, named, not used | IMPORT if ever used | no |
| The scalar spin branch for a ground-state D | HINT (III-33) | DERIVABLE | Granularity (the spin space's admitted wholes) |

Unreviewed laws and imports the page rests on: TYPE-EXTENSION, CEN-0027, BN and BN-CONJ, q = κ_Q ΣJ_n and e = κ_Q s_q, EC-canonical, IP3, special relativity at a place (IMPORT); electric and flavour P1 to P6, AS-P03 to P11, the totals route's formalization premises, GP2 to GP6, EQP1 to EQP6, SIGNED-ATTRIBUTES, QUADRATIC-READOUT, CONTINUED-COORDINATE (UNTRACED). Law list (page 7.7): constituent numbers per species, a squared amplitude as odds, Q = I₃ + (B + S + C + B′ + T)/2, confinement, universality of free fall and a finite speed of change, CPT pairing, ∇T = 0 as conservation, force as a gradient, the variational principle, OPL-0003/0004/0240 and OPL-0102.

## The audit of the page's own Lean (by reading; no build)

The charm's QS-15 theorems the page cites (62; the 24 frozen targets among them):

| Verdict | Number | Which |
|---|---|---|
| ON CHAIN | 12 | `both_columns` (CH-REV), `reading_S4` (CH-READ), `competing_actions`, `read_ports`, `constant_mode`, `midpoint_even_projection`, `tag_rank`, `calibrated_inverse`, `charge_modal_total`, `bilinearKF_real`, `continued_bilinear`, `circular_witness` |
| STEP | 1 | `column_twice` (inside `both_columns`) |
| DUPLICATE | 20 | the 8 re-proofs: `Electric.Closed.persistence` (= the up's `modal_persistence_closed`), `Colour.Closed.reflection` (= the up's colour `reflection_closed`), `Flavour.Closed.pure_energy` (= `pure_mode_closed`), `Spin.Closed.turn` (= `turn_closed`), `Inertia.Closed.energy_range` (= `standing_wave_closed`), `GravCoupling.Closed.tide` (= `tidal_reading_closed`), `ChargeCoupling.Closed.receiver_signs` (= the up's `ChargeCoupling.Closed.signs`), `Anti.Lemma.signed_pair` (= the up's electric `reflection_closed` times μ); the 8 case-file calls: `edition_one`, `identified`, `freedom`, `necessary_row` (= `Quarks.Up.Constants`), `Anti.Lemma.inverse_return`, `Anti.Closed.real_clock`, `joint_clock`, `hermitian_clock` (= `Quarks.Down.Anti`); and `separated` (= `separated_return_closed`'s conjuncts), `phase_under_reflection` (= `reflection_reverses_witness`), `Wholes.Lemma.laboratory_ports` (= the strange's), `coupled_energy_per_reading` (= the strange's) |
| SPECIFIC | 29 | instances (worked examples, the author's yes by name): `first_share`, `whole_accounts`, `charm` (CH-V1), `anticharm` (CH-V2), `share_S4` (CH-V2-READ), `share_real`, `share_joint`, `conjugate_columns`, `phase_reading` (CH-KF), `detuned`, `same_charge_independent_flavour`, `driven_reading`, `marked_overlap`, `prepared`, `susceptibility`, `zero_tide_test`, `prepared_response`, `floors` (CH-FLOOR), `continued_trial`, `distinct_neutral_spectra`; general form owed: `sharp_floor`, `continuum` (c6), `channel_floors`, `required_work` (c6 (i) on AS-P11's tuples); constraint checks on classified rows (B14's default: to the pattern documents): `daughters` (CH-KPI), `classified_vectors`, `conjugate_channels`, `classified_attachment_test`, `baryon_holdout` |
| UNUSED | 0 cited | not cited, seen by reading: `sector_test`, `charm_mode_obstruction`, `wrong_sign_paths`, `singular_tag`, `granular_controls`, `attached_branch` (not needed, the totals route), `redistribution`, `centre_coefficient`, `station_owners`, `general_tag_adjugate`, `energies`, `continued_reading`, `interval_modes` (= `reflection_sign`), `extra_projection` (= `reading_S4`), the remaining `Anti` and `Export` lemmas |

Numbers: 62 cited; ON CHAIN 12, STEP 1, DUPLICATE 20, SPECIFIC 29, UNUSED 0 among the cited (14 further theorems read and not cited).

## Candidate insights

1. **c6 (i) and (ii) may be one substitution into R463** (candidate): `space-charge`'s c6 `modal_spectrum_realizable` (a signed reading J on every finite set of modes is realizable at energy E exactly when Σ ω_n abs(J_n) ≤ E) gives the floor over every finite set (the "only if" half: c6 (i), widening `sharp_floor` and `daughter_minimum`) and, with two or more modes, a continuum of splits at every Q and every E above the floor (c6 (ii), the general counterexample of `continuum`). Status: candidate; settles OPEN_PROOFS rows c6 (i), c6 (ii); ties to insight 12 (the attribute sets a floor, not the energy).
2. **One missing forward map under three charm gaps** (candidate): the tag-to-wave map (whether W_F or a share is what a charm tag registers), R-PROBE, and which flavour-space readings the collapse keeps all ask what an outside registration reads of an internal mode. Status: candidate; a property of the Collapse (C29) with the Geometry's forward map (insight 13); rows R456, R487.
3. **W_F does not oscillate, so it is not FL3** (DERIVED with carrier, `space-flavour` 3.8 and F560): the reading that tells the charm's two preparations apart is constant in free flight, so it cannot by itself carry a neutral meson turning into its antimeson; FL3 needs another reading or a collapse (C41). Status: DERIVED (cited, not new); bears on `attr-mixing` and `pattern-flavour`, and on the a9 samples' interpretation.
4. **The instance requirement is mechanical for the six quarks** (candidate, method): every flavour's class G re-proofs are word-for-word copies of the up's frozen propositions and every class G′ is a call into a case file; one placement (the up's c1) settles all six at once. Rows: c1 of each quark document.
5. **Already on file, cited, not new:** central insight 5 (whole turns: the lone share fails), 6 (the Collapse keeps every conserved total; its workings out of scope), 10 (one whole; what a share is), 11 (the clock belongs to the body), 12 (the floor), 13 (no Form selected without an observation through a forward map); S4, S6.

## Object properties (OBJECT_PROPERTIES.json, 18 rows)

Geometry 8 (seven spaces, JUST IS candidate; the electric Form's readings, DERIVED on P1 to P6; the flavour Form's ω_n = nω₁ and W_F, DERIVED on P1 to P3; the floor and the unselected split, DERIVED at one charge and energy, general owed; the reversal per space, DERIVED, the physical one NOT YET UNDERSTOOD; the charm share's value, NOT YET UNDERSTOOD; the forward map, NOT YET UNDERSTOOD; every part on the whole's clock, NOT YET UNDERSTOOD as a general statement). Granularity 4 (whole turns, DERIVED on the axiom and D-SPACE; TRIP-DOMAIN, NOT YET UNDERSTOOD; the scalar spin whole, NOT YET UNDERSTOOD in Lean; what small is, JUST IS candidate). Collapse 6 (keeps every conserved total through a decay, DERIVED on the totals route, JUST IS at 2.1; which flavour readings it keeps, NOT YET UNDERSTOOD; SEPARATE, JUST IS candidate at 2.2; the daughters' map, out of scope, with what is needed of it; what a tagging registers, NOT YET UNDERSTOOD; lifetimes and odds, NOT YET UNDERSTOOD).

## Rebuilds

No earlier page of this id is published (the index: "To be written."). Approved prose: none on file (the SPEC searched "charm|charmed|anticharm" in both archives); the author's outline of 4 December 2026 names the entry "The charmed Quark", listed for him. The local draft `LEAN\patterns\quarks\pages\charm\` ("Charm and anticharm") is not published; read as hints. Where it says more or less than today's carriers (for the next edition's list; nothing published changes): it names the reading K_F (today W_F, since K_F is the flavour space's name); its verdicts rest on the case files (today the instance requirement); it uses the retired boundary word once, "at rest" in a layer label and "process" once; it carries III-20's decay-time measure (CH-EVENT), which moves to `collapse-decay`.

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 142 public Lean links (18 lines), each opening its declaration in the local clone of `particle-reconstruction-lean-proofs` at v1.2.0; 11 index-repository links, all present; 195 ids, unique; every required id present; E1 to E6 with five parts, part 1 IMPORT; six worked-example blocks in form, no toy box; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; the brief's words: 0 in our own sentences (reported: 6 "constituent", all on the comparison side; 1 hedge "may", in card c6's candidate verdict).
- `tools\check_quotes.py`: 10 quotations of the author, all found in his archives; 10 quotations of files, all found (`CHECKS_quotes.txt`).
- `build.py`: 99 declarations resolved (17 PUBLIC, 72 NOT PUBLIC, 10 definitions); the public statements and their copies in the patterns root are identical (no drift).
- `project\tools\check_words.py`: 0 hits.
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 0, VALUE 6; every hit read: all 6 are inside the marked worked examples W1 (t = 0) and W4 (III-28's tilt numbers at the source's ten digits and the replay's full digits).
- `project\tools\check_local_links.py`: 113 local links, 147 web links, 0 problems.
- Rendered with headless Edge, light and dark, 16 blocks each, looked at: the claim box, E1 to E6, the five pictures, 3.3, 3.5, 3.8, 3.10, Sections 4 and 5, 7.2, 7.5 to 7.6, Appendix C. Fixed after looking: Picture 4's value labels overlapped the axis caption and the arrow between panels was clipped (moved); Picture 3's dial labels ran past the panel (narrowed). Picture 3 is animated (SMIL); the screenshot shows its first frame.

## For the author

This page reads the charm quark the way the up quark is read: as a share of one observed charmed whole, looked for in the whole's wave on each internal space. On the electric space it is exactly the up's statement (2/3 inside a whole that closes, failing on its own), and for the charm the 2/3 is the catalogue's value and a preparation choice, not something fixed on a charmed whole yet. What is new is on the flavour space: two preparations with the same charge and the same flavour energies carry opposite values of one reading that does not change as the wave moves. The decay D⁰ → K⁻π⁺ is tested at its labels and on the five-mode code; how the daughters are made is the Collapse's and stays out of scope. Six worked examples (the charm's own values and verdicts) wait for your yes by name. Two questions are already with you: what small is (A7), and the spin sixths (A5, held by pattern-spin).

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

After the hold on proofs is lifted: c6 (i) and (ii) (pure mathematics on the electric Form; first check whether R463 gives both by substitution); c1's move of the sixteen listed statements (a placement, mathematics unchanged). Sources and data: a9, the samples III-21 names (LHCb, Phys. Rev. Lett. 111, 251801; BESIII, Phys. Rev. Lett. 116, 052001; the PDG 2024 charmed rows' primary sources; Phys. Rev. D 66, 012002) into `evidence\III-charm\` with `sources.md`, each reduction through quantum electrodynamics or general relativity marked. c4 touches general relativity: Claude's.

## Tokens

Roughly 260 000 tokens of context at the end of the run (the brief and its additions, the SPEC, the rules, gate and GR prompt, THEORY_COMMON, the model build's tools and two of its parts, the up's SPEC, the charm's eleven Lean files and targets, F560, III-charm in excerpts, register, insights and ledgers in excerpts, the renders looked at), and about 75 000 written (twelve parts, five pictures, five programs, the two JSON files, this file). No sub-agents.
