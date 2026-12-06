# BUILD-quark-strange · hand-back

**State:** DONE (first pass), Sunday 6 December 2026, started 12:45 PST, written 13:19 PST (by `date`). THEORY_COMMON read; PROOF_GATE read; GR_PROMPT.md read (the page touches general relativity in E5, one shared proper clock, and E8, the merging step, which it does not test). The page `docs\quark-strange\quark-strange.html` is built from `parts\` by `tools\build.py`, in the article template's order (claim box C1 to C5; header; the block on established physics E1 to E8; Sections 1 to 7; Appendices A to C). It derives nothing new and proves nothing new; every result is cited from its carrier at the carrier's strength. `OPEN_PROOFS.json` (16 rows) and `OBJECT_PROPERTIES.json` (20 rows) written. All checks run and read; rendered in light and dark (30 screenshots in `renders\`) and looked at. No sub-agents, no Lean written, no build of Lean. NEXT: the wave pass (merge of the two JSON files; the candidate insights below); the independent review (T8) when the author releases it.

Paths are under `TR\docs\quark-strange\` unless they start with a drive letter.

## The title, and why it is that strong

- H1: the index's title, **The strange quark**, kept.
- Working title (the SPEC's, word for word): *The Strange Quark as a Share of One Whole Standing Wave on the Seven Internal Spaces, Its Electric and Flavour Signs Set Independently, and the Antistrange.* Why that strong: `Export.Closed.strange` (STR-V1; built, reviewed once, kernel replay owed) resolves −1/3 as the first Fourier mode of a charged or a neutral whole (an instance of `sine_coeff` with the down's `circle`); `Wholes.Lemma.separate_controls` (STR-CONTROLS) reverses the electric sign and the flavour sign each with the other held, on every preparation. "Strangeness", "particle" or "derived value" would claim more: −1/3 is the down's value by TYPE-EXTENSION (IMPORT), and whether the flavour sign is the listed S is not yet understood.

## Each claim with its carriers (claim box)

| Claim | Statement (short) | Carriers, with status |
|---|---|---|
| C1 | The transform recovers every mode (every L, S, X, m); readout, additivity, persistence; the first mode of the charged (σ/3, 2σ/3) and the neutral (σ/3, −σ/3) whole reads σ/3, totals σ and 0 at energies 5\|σ\|/3 and \|σ\|; −1/3 rests on TYPE-EXTENSION; a lone share fails e^{2πiJ/s} = 1 | `sine_coeff`, `signed_cosine_readout`, `modal_additivity_closed`, `modal_persistence_closed`, `wholeTurn_iff` (PROVED, PUBLIC v1.2.0); `circle`, `signed_turns` (down, NOT PUBLIC); instances `first_mode`, `whole_accounts`, `share`, `strange` (NOT PUBLIC) |
| C2 | Re(z₁²z̄₂) the same at every time of free motion; the interval reflection reverses it at fixed modal energies (mode pair (1, 2), SPECIFIC; c6 owed); one pure mode carries no such sign; the two mirrors act independently on every preparation | `phase_witness_constant`, `reflection_sign`, `reflection_reverses_witness` (PUBLIC); `single_mode`, `separate_controls` (NOT PUBLIC) |
| C3 | For every a, b, Ω : ℝ → ℝ of the coupled motion the circulation is constant; a nonzero circulation never becomes its negative; the fixed-energy path J = εnr²cos2θ at E = n²r² joins the tags; the carrier at the measured rate not yet understood | `constant_mode`, `no_conversion`, `neutral_path` (NOT PUBLIC); `zero_reversal_rate` (PUBLIC, free case); `canonical_mode_rate` (up) |
| C4 | Checks on the 41 roster wholes, the Λ channels, CPLEAR's triples; C9: the carried total kept on every outcome of positive odds under its hypotheses; contrapositive on S | `roster_balance`, `daughter_charges`, `daughter_counts`, `classified_attachment_test`, `production_tags`, `neutral_alternatives`, `neutral_tag_ambiguity` (checks); `carried_balance` (down), `classified_residual` (PUBLIC), `collapse_keeps_of_conservation` |
| C5 | Each column reversal, flavour reflected or kept, returns on its second application; S4 (−q, E) at every mirror angle; real clock (−q, −E), joint (iq, E), Hermitian (−q, E); flavour on continued coordinates −Im(z²w̄)/(\|z\|²\|w\|); the coupled energy per reading | `both_columns` (strange); the down's `signed_pair`, `real_clock`, `joint_clock`, `hermitian_clock`; `continued_relative`, `coupled_energy_per_reading` (strange) |

Points 2.1 to 2.10 map to 3.1 to 3.10; each 3.k has a hypotheses table (Hypothesis, Label, With it, Without it).

## Where the page says less than a carrier or the SPEC, or differs from it (rule 9, in so many words)

Nothing proved is left out, and no result is written weaker than its carrier. The differences, each at the carrier's exact strength:

1. **E5, the jointly continued clock.** The SPEC writes that the joint-clock reading "meets every energy and frequency observation on file". The page says the joint clock gives the antistrange the strange's energy, so the equal-energy observations on file do not carry the premise of one shared clock. The frequency clause is left out because no carrier I read states it (it is derivable in one line from the joint clock's frequency −iω on clock iτ, but no Lean statement or derivation on file says it). This is narrower than the SPEC's sentence; the burden stays on the premise either way.
2. **S4 at every mirror angle (wider than the SPEC's citation).** The SPEC names `signed_pair`, `reading_S4` as the strange's own; the page cites the down's statements, which hold at every mirror angle θ (the strange's are their θ = 0 case). Same direction, greater generality.
3. **One pure mode (3.5).** `single_mode` carries the abstract implication. The step that the reflection acts on one pure mode as the identity (odd n) or as its free motion over half a period (even n) is said in prose, from `reflection_sign` with the free motion; no Lean statement joins the two (it would sit with c6).
4. **The neutral tags read against FL3 (an alarm, not a conclusion).** Stated as the same alarm `space-flavour` holds (3.7, E3, 7.10), with its premises (EQP1 to EQP5, AS-P11 UNTRACED; CPLEAR-TAG IMPORT).

## The owed items, each with its holder (16 rows of OPEN_PROOFS.json)

c1 GENERAL-MOVE, c2 RELABEL, c3 KERNEL (this document); c6 WIDEN-XI (this document; register R495, `space-flavour` f2, the wider statement); c7 K-MAP (this document; Collapse ledger C41, `space-flavour`'s alarm); c8 THE INSTANCE (R441, `build-particle-overview` c1); c9 QS-18 (R461, the up's c8); c10 THIRDS (R453, the up's c9; R462 TYPE-EXTENSION); c11 C9-ATTACH (this document with `collapse-decay`; R487 KEPT-READING); S-TAG (R436 X-g, `particle-standing-waves`; R456 SHARES); SBAR-TAG and SBAR-CLOCK (R460, `attr-antiparticle` 3.4); L-MAP (`collapse-decay`); CONSTANTS (`lib-anchors` c1, the up's c5); the response through the density's offset (the up's PORT 8, `space-charge-coupling`); D-JOINT for a lone share (R053 TRIP-DOMAIN); A7 what small is (the author's question). The up's c4 serves for clocks; the strange adds none.

## Every premise the page uses, labelled for the author's question of 6 December

| Premise | Page label | Kind | Could Granularity or the Collapse carry it? |
|---|---|---|---|
| Standing-wave axiom's whole-turn clause; C-LIFT | AXIOM | JUST IS candidate (the author: provable with the Geometry) | Granularity is this test (central insight 5) |
| A3.1 to A3.5 | AXIOM | JUST IS (the conservation axioms) | the Collapse obeys them (registry 2.1); A3.4's momentum: Collapse and Granularity (DERIVE-MOM) |
| Registry 2.1 (odds add to one), 2.2, 2.3, 2.4 | JUST IS | JUST IS (entries 2.1 to 2.4) | the Collapse (each is its property) |
| Electric P1 to P6 | UNTRACED | DERIVABLE candidate (the electric Form) | Granularity with the Geometry: which Form passes (selected, not derived) |
| Flavour P1 to P3, P6 | UNTRACED | DERIVABLE candidate (the flavour Form) | Granularity: the admission on K_F (G11, MISSING) |
| SHARES, H-ADD's identified modes | UNTRACED | DERIVABLE candidate, else JUST IS candidate | the Collapse: what a tagging registers (C29) |
| TYPE-EXTENSION | IMPORT | IMPORT; OBSERVATION could fix (the Ω⁻'s charge) | no: the whole-turn test admits every real share inside a returning whole |
| Contents of the strange wholes (sss, uds, ds̄, us̄) | IMPORT | IMPORT | no route on file |
| Ω⁻'s charge (CEN-1023); Λ daughter charges (OPL-0383 to 0387) | OBSERVED | OBSERVATION | no |
| Listed B and S (OPL-0101, 0112); OPL-0100 | IMPORT; UNTRACED | IMPORT | the Collapse: which reading of K_F it keeps (C20, R487) would say what S is |
| CPLEAR-TAG | IMPORT | IMPORT (the tag model) | no |
| AS-P11 (a tag as the sign of an occupied circulation) | UNTRACED | DERIVABLE candidate or OBSERVATION | the Collapse: what a tagging registers |
| AS-P03 to P09 (S4's action) | UNTRACED | OBSERVATION decides among readings | no route on file |
| SIGNED-ATTRIBUTES with QUADRATIC-READOUT | UNTRACED | OBSERVATION decides | no |
| R_F as the flavour reversal (the identity kept beside it) | UNTRACED | OBSERVATION decides (SBAR-TAG) | no |
| EQP1 to EQP5 (the coupled motion) | UNTRACED | DERIVABLE candidate | the Collapse: what carries a wave between collapses (C27) |
| EC-canonical (canonical evolution; the response as a gradient) | IMPORT | IMPORT, comparison only | the Collapse: a force is the offset of its odds' centre (central insight 4) |
| NORM-CHARGE, ATTACH | UNTRACED | DERIVABLE candidate; ATTACH a JUST IS candidate | the Collapse (properties of its outcomes) |
| EXCL; NOLOSS | proved (census); proved on PERSISTENCE (HINT) and STABLE-OUTCOME | DERIVABLE | Granularity's options with the Collapse |
| D-SPACE / D-JOINT | UNTRACED (not chosen) | DERIVABLE candidate or OBSERVATION | the Collapse (registry 2.2) with Granularity's trip domain (R053) |
| Q-READ (3 ∤ m) | UNTRACED | DERIVABLE candidate (electric Form's least return) | Granularity (least return) with the Geometry |
| GP2 to GP6; L10 | UNTRACED | DERIVABLE candidates | no |
| Special relativity at a place; IP3 | IMPORT (reduced); IMPORT | IMPORT | no (Part I's general Lean, the up's c4) |
| MX-P05 | IMPORT | IMPORT (no result rests on it) | no |
| The draft's III-09 laboratory settings (equal clock rates) | a preparation | the whole's clock (a3) DERIVABLE candidate | no; the Geometry (Y16) |

Unreviewed laws and imports the page rests on: TYPE-EXTENSION, the contents, the listed B and S, CPLEAR-TAG, EC-canonical, special relativity at a place, IP3 (IMPORT); electric and flavour P1 to P6, SHARES, AS-P11, AS-P03 to P09, SIGNED-ATTRIBUTES with QUADRATIC-READOUT, EQP1 to EQP5, NORM-CHARGE, ATTACH, D-SPACE, Q-READ, GP2 to GP6, L10 (UNTRACED). Law list (7.7): each Form's free wave law, EQP4, canonical evolution with the gradient response, the residual relation (Gell-Mann–Nishijima, R459), CPLEAR's tag model, a constant-hazard decay law (moved to `collapse-decay`); comparison-only laws E3 to E6.

## The audit of the page's own Lean (by reading; no build)

The 77 theorems of `Quarks.Strange.*` (24 frozen targets, 53 Lemma-level), one verdict each (also printed per statement in the page's Section 5 table and Appendix C):

| Verdict | Number | Statements |
|---|---|---|
| ON CHAIN | 10 | `single_mode`, `continued_encoding_real`, `continued_encoding_joint`, `continued_relative`, `constant_mode`, `no_conversion`, `coupled_energy_per_reading`, `both_columns`, `separate_controls`, `neutral_path` |
| STEP | 4 | `Colour.Lemma.reflected_index`, `reflected_band` (inside `Colour.Closed.reflection`); `phase_norm` (inside `phase_reading`, `endpoint`, `continued_trial`); `column_twice` (inside `both_columns`) |
| DUPLICATE | 28 | the up's goals proved again: `Electric.Closed.persistence`, `Colour.Closed.reflection`, `Flavour.Closed.pure_energy`, `Spin.Closed.turn`, `Inertia.Closed.energy_range`, `GravCoupling.Closed.tide`, `ChargeCoupling.Closed.receiver_signs`; the up's constants: `edition_one`, `identified`, `freedom`, `necessary_row`; `redistribution` (= the up's `one_sum_closed` at two stores); the down's: `signed_pair`, `reading_S4` (at mirror angle 0; the down's hold at every angle), `extra_projection` (= `reading_S4` on the old projection), `real_clock`, `joint_clock`, `hermitian_clock`, `inverse_return`, `reading_real_clock`, `reading_joint_clock`, `reading_hermitian`, `circle_readings` (= `circle` at φ = 0), `separated_turns` (two conjuncts of `signed_turns`), `supported_history` (= `common_history`), `attached_branch` (= `carried_balance`); `interval_modes` (= public `reflection_sign` at n = 1, 2, L = π); `opposite_tag_unreachable` (narrower than `constant_mode` with `no_conversion`, which carry every nonzero tag) |
| SPECIFIC | 33 | instances (21 Lemma-level and STR-V2-READ): `recover`, `first_mode`, `whole_accounts`, `share`, `conjugate_columns`, `as_minimum`, `eccentric_family`, `endpoint`, `four_preparations`, `laboratory_ports`, `continued_trial`, `prepared_response`, `occupied_neutral`, `prepared`, `prepared_rotation`, `prepared_energy`, `susceptibility`, `granular_controls` (its set clause general: split), `share_S4`, `share_real`, `share_joint`; the mode pair (1, 2): `phase_reading`, `Flavour.Lemma.reflection` (STR-XI), `competing_actions`; the verdicts `strange`, `antistrange`; constraint checks: `roster_balance`, `neutral_alternatives`, `daughter_charges`, `daughter_counts`, `classified_attachment_test`, `production_tags`, `neutral_tag_ambiguity` |
| UNUSED | 2 | `registered_quadratures`, `harmonic` |

Beyond the SPEC's gate table: three of the four statements the SPEC calls the strange's own (STR-PAIR, STR-READ, with `extra_projection`) are the down's at mirror angle 0; `redistribution` is the up's `one_sum_closed`; `opposite_tag_unreachable` is narrower than the pair that carries it; two Lemmas are unused. The charm repeats eight of these by name (SPEC), so the same moves apply there. All go to card c1.

## Candidate insights

1. **c6 is one line from `space-flavour`'s f2** (candidate; both to come). R495 states, for every m, n ≥ 1, T_mn = z_m^n z̄_n^m constant in free motion and multiplied by (−1)^(m+n) by the reflection; Ξ_F's numerator is T₁₂. One statement, held at `space-flavour`, would make STR-XI and `phase_reading` instances. Rows: c6.
2. **K-MAP, `space-flavour`'s alarm on FL3 and the Collapse ledger's C41 are one item** (candidate). Each finds that free motion keeps the signed reading while observed tags change; one derivation (c7) settles all three. Rows: c7.
3. **C9-ATTACH on the Λ channels and KEPT-READING (R487, COL F-1) are one property of the Collapse on K_F** (candidate): which signed reading a collapse keeps on the flavour space. The listed S changes at decays; Ξ_F is kept by free motion; what the Collapse keeps on K_F decides whether S is a reading of K_F. Rows: c11; partly c7 (if the neutral tag changes by a collapse).
4. **The step missing in three places of this page is one statement about the flavour space: which signed readings free motion keeps and which the Collapse changes** (candidate). It sits under c7 (the tag change), c11 (S on the Λ channels) and SBAR-TAG (Ξ_F reflected or kept in the antistrange). A property of the Collapse (with Granularity's admission on K_F, G11) for the author's audit of the Collapse. Rows: c7, c11, SBAR-TAG.
5. **The audit finding** (DERIVED by reading the statements on file): the strange's S4 statements are the down's at θ = 0; `redistribution` is `one_sum_closed`; `opposite_tag_unreachable` follows from `constant_mode` with `no_conversion` for every nonzero tag. Rows: c1.
6. **Already on file, cited, not new:** central insight 10 (S-TAG is X-g, R436, and SHARES, R456), insight 12 (the eccentric family is K_Q's floor, not its energy), insight 11 (the whole's clock, a3), insight 4 (the response through the odds' offset), insight 9 (D-SPACE or D-JOINT, R053).

## Object properties (OBJECT_PROPERTIES.json, 20 rows)

Collapse 10: keeps every conserved total (DERIVED); odds add to one (JUST IS 2.1); C9 on its hypotheses (DERIVED; NORM-CHARGE, ATTACH not yet understood); which reading of K_F it keeps (NOT YET UNDERSTOOD, R487); one option at every history time (JUST IS 2.3); no finer than a space (JUST IS 2.2; domain R053 not yet understood); a redistribution unseen (JUST IS 2.4); what changes a neutral tag (NOT YET UNDERSTOOD, C41); what a tagging registers (NOT YET UNDERSTOOD, C29); a Λ's daughter map (set aside; totals kept). Granularity 3: whole turns exclude a lone third (DERIVED on the axiom, D-SPACE); the admission on K_F (MISSING, R045); the options in a hadron event (NOT YET UNDERSTOOD). Geometry 7: K_F's Form and spectrum (DERIVED on the selected Form; the Form not derived); the interval reflection (DERIVED action; which involution physical not yet understood); separate spaces for charge and flavour (DERIVED on A2); the strange's value (NOT YET UNDERSTOOD, R453); the floor not the energy (DERIVED); the constants (not fixed: DERIVED; values OBSERVATION); the whole's clock (NOT YET UNDERSTOOD, a3).

## Rebuilds

No earlier page of this id (the index says "To be written"); no approved prose (the SPEC's search: only msg_1326's index line). The sources are the appendix `III-strange.md` (29 November 2026) and the draft page `quarks\pages\strange\`, hints until rebuilt. Where the draft says more or less than today's carriers (for the next edition's list; nothing published changes), listed on the page at 7.8: its equal-fall route on IP3 and the second paper's premise 2 (today Document 6, 3.5 (ii), (iv)); its laboratory total 13/3 (an example, not a rest energy); its rounded 2.302585 (exactly ln 10); its MX §12 matrix (a SPECIFIC countertest); its Λ survival law (moved to `collapse-decay`); its words ("at rest", "held clock inputs", the retired boundary word, "Process", the signed baryon reading, "first-order covariance", "orthogonal" only for sine modes).

## The checks (outputs in `reviews\`)

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 194 public Lean links (32 lines), each opening its declaration in the local clone at v1.2.0; 7 index-repository links, all present; 265 ids, unique; every required id present (claim, header, E1 to E8, p2-1 to p2-10, p3-1 to p3-10, we1 to we5, card-c1 to c11, s7-1 to s7-10, the four pictures); E1 to E8 with five parts, part 1 IMPORT; five worked-example blocks; a hypotheses table in each of 3.1 to 3.10; 0 message numbers; the brief's words: 0 in our own sentences (reported: "constituent" 4 times, all in E1 on the comparison side).
- `tools\check_quotes.py`: 11 quotations of the author, all found in his archives; 7 quotations of files, all found (`CHECKS_quotes.txt`).
- `build.py`: 172 declarations resolved from their files; the 20 public statements and their copies in the patterns root are identical (no drift).
- `project\tools\check_words.py`: 0 in our own sentences; 10 in Lean names (the variable `count` in the statements of `carried_balance` and `attached_branch`, Appendix C, the Lean's own text).
- `project\tools\check_numbers.py`: APPROX 0, CHOICE 0, VALUE 6, each read: κ_q/e = 1 and μ = 1 (the example's units); "n = 1 and \|J_n\| = 1" (the equality case of the up's statement, a number the mathematics produces); "reflection_sign at n = 1, 2 and L = π" twice (the audit naming a duplicate's instance); "2.302585" (the draft's rounded value, reported as such beside its exact ln 10); "S t = 0" (Appendix C, `single_mode`'s own conclusion). The worked-example values sit in the five marked blocks.
- `project\tools\check_local_links.py`: 142 local links, 198 web links, 0 problems.
- Rendered with headless Edge, light and dark, 15 blocks each, looked at (claim box and header, E1 to E8, the four pictures, 3.5, 3.7, 3.8, 3.10, Sections 4 and 5, 7.2, 7.6, Appendix C). Fixed after looking: the energy line of Picture 3 now says it is on its own scale; the per-line code of Appendix C keeps the files' indentation. Picture 2 is animated (SMIL; hidden under reduced motion); the screenshot shows one frame.

## For the author

This page reads the strange quark the way the up's page reads the up: inside whole kaons and hyperons, as one Fourier part of a whole wave. Its charge −1/3 is the down's value carried over by an import, not derived. What is its own is a sign on the flavour space, the relative phase of two flavour waves, which stays fixed between collapses and can be flipped without touching the charge. One alarm for your reading: if a neutral kaon's two tags are that kind of sign, free motion never turns one into the other, while your approved characteristic FL3 says they do turn in flight; the page holds this as an alarm on the identification (as the flavour space's page does), and one derivation (card c7) would settle it. Five worked examples wait for your yes by name.

## For Codex (the division of `CODEX_CLAUDE_DIVISION.md`)

X1 recompute in exact arithmetic the 41 residuals, the Λ⁰ and Λ̄⁰ balances and CPLEAR's triples from the frozen rows; X2 assemble PRIMARY-PACKET (CPLEAR 1998 sign-by-time tags, BESIII 2019 double-tag distributions, KTeV 2011 beam samples, the listing nodes), each with its printed line, every digit and its uncertainty; X3 c6's statement once frozen (pure mathematics, or as an instance of `space-flavour` f2), and c1's move (no statement changes). None of these is written now (the author holds every proof until all waves are built).

## Tokens

Roughly 240 000 tokens of context at the end of the run (the brief and its additions, the SPEC, the rules, gate and GR prompt, THEORY_COMMON and the step briefs, the up's SPEC, the model build's tools, parts and hand-back, the eleven strange Lean files and their targets in full, parts of the down's and the up's Lean, `III-strange.md` in excerpts (about 60 KB), QS-14's gaps and target map, the register and ledger rows named above, the renders looked at), and about 80 000 written (twelve parts, four pictures, six programs, the two JSON files, this file). No sub-agents.
