# CHECK-OUTGOING-WHOLES · the independent check of DERIVE-OUTGOING-WHOLES (template T2)

**State line.** Written by CHECK-OUTGOING-WHOLES, Sunday 6 December 2026, from 18:37 PST (by `date`). I did not write the derivation. Template T2 of `specs\THEORY_STEP_BRIEFS.md` (read whole, its three standing additions included), which uses T1 of the series briefs of 4 December (`GR-Dec 3\specs\`) word for word (read). `PHYSICS_RULES.md` read first. `THEORY_COMMON.md`: sections 2 and 2a and its archive line read, not the whole file; `GR_PROMPT.md` not opened: every use of conservation was checked against A3 at its source, `AX\A3_AND_P0_v0.6.md` (items 1 to 5). My scripts: `reviews\scripts\check_outgoing_wholes.py`, output `reviews\scripts\check_outgoing_wholes_output.txt`: **75 checks, FAILED: none** (whole numbers, fractions, bitmasks, sympy; nothing rounded). The deriver's script was read only to compare its printed numbers. No file changed but this report and my scripts. No Lean, no sub-agent.

**Read.** The derivation whole; its script and output; cards OW-1 and OW-4; msg_1470, msg_1471, msg_1474, msg_1475 (archive files); the registry **v0.9** whole (entries 2.1 to 2.7); `CollapseDecay.lean` (draft) lines 33 to 254, 580 to 594, 696 to 702; collapse-decay `SPEC.md` (2.4, 3.2 to 3.4, D-2); insights 58, 81, 83; `LEDGER_COLLAPSE.md` rows C05, C08, C36, C50, C54; register rows R053, R442, R661, R829; `DERIVE-KEPT-READINGS.md` 0.5, 1.x headings; `DERIVE-PATHS-ODDS.md` 3.4, 7.1; `SOURCE-ROLLS-OCCUR.md` (S4, S7, S8, label table, "Corrections applied") and the state line of `CHECK-SOURCE-ROLLS-OCCUR.md`; the census `particle-patterns\README.md` lines 196 to 243, 306 to 336, 437 to 467, 640 to 648; `unit-electric-charge\SPEC.md` 2.6; `space-spin\SPEC.md` 3.1; the Collapse list (its reading of entry 2.1, question 4's state). Author quotations verified in `GR-Dec 3\chris_words\` and in `wp10_gr\chris_words_2026-11-12\` (msg_36, msg_685, msg_865, msg_968, msg_1467).

TR = `TR\`.

---

## 1. Verdicts in brief

| Claim of the brief | Verdict |
|---|---|
| (1) Outgoing wholes as the classes of "not apart"; each piece in exactly one; decay exactly when some pieces are apart from all the rest; totals add over the wholes; energy adds once the terms between wholes are included | **AGREE** (recomputed exhaustively to six pieces; two sharper forms added, corrections 1 and 2, both strengthenings) |
| (2a) No split finer than a space on the approved Geometry and K_S's Form | **AGREE AFTER CORRECTION** (correction 3: the exclusion holds in the coordinates of the Hopf, hyperspherical and Euler charts of GEO-S-1, and NOT in every chart of K_S; registry 2.2's first clause carries DP (a) without a chart) |
| (2b) NOT on the whole-turn readings alone on D-SPACE | **AGREE** (D-JOINT numbers 11 691 and 8 256 reproduced) |
| (2c) The lone third on D-JOINT (6.5) | **AGREE AFTER CORRECTION** (correction 4: on D-JOINT with TRIP-APART the lone third fails only if the whole's other spaces turn by wholes and halves, which is not on file) |
| (2d) DAUGHTER-PARTITION; each whole passing alone needs TRIP-APART | **AGREE** |
| (3a) Anything stable has zero split odds at every collapse (registry 2.1, 2.2, A3) | **AGREE** (stronger than written: the zero split odds and S_n = 1 need registry 2.2 and A3 per event only, correction 5) |
| (3b) The converse on C2 | **AGREE AFTER CORRECTION** (correction 6: T2 reads C2 at a joint placement of several pieces, beyond C2's words, and the Lean carrier needs `support` and `live` as well) |
| (3c) The size not yet understood | **AGREE AFTER CORRECTION** (correction 7: T3's p < 1 needs an admitted one-whole option among the options NEAREST leaves) |
| (3d) T4: registry 2.5 does not give FACTOR-PLACE | **AGREE AFTER CORRECTION** (correction 8: the reason is mathematics, couplings with equal marginals; "one label for every space" is not in registry 2.3 or C05) |
| (3e) "Between collapses" (7.5) | **AGREE AFTER CORRECTION** (correction 9: premises M20 and AMOUNT-LOCAL missing from the table; not needed for the result itself) |
| (4) The observations agree; the listing's charge sums are consequences of A3, not tests | **AGREE AFTER CORRECTION** (correction 10: S040.104 IS traced in the report; both baryon alarms are traced to prints; correction 11: the J = 1/2 citation; correction 12: ROLLS-OCCUR is now independently checked) |
| (5) R661, R053, R829, R442, C54 narrowed; question 6 waits on TRIP-APART, X-21, the collapse rate, and the least step | **AGREE AFTER CORRECTION** (correction 13: registry v0.9 makes A8 entry 2.6 and X-20 entry 2.7; corrections 14 and 15 on R053 and R829) |

Nothing reads DOES NOT AGREE. Four corrections narrow a statement because the mathematics requires it (3, 4, 6, 7); each is said in so many words in section 4.

---

## 2. The author's words (point 5 of the template)

Every quotation in sections 0.1 and 0.2 matches its archive file character for character (msg_1470 with its double space; msg_865 with "if and only iff" and its double space; msg_685; msg_36 for "12 November"; msg_968 for "1 December"; msg_1467; msg_917, msg_919 as registry 2.2 holds them; msg_1460 as insight 83 holds it). Each is used as a HINT.

One word of his bears on T4 and is not quoted: msg_968's second sentence, "Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart so that the particle is separated." It can be read as odds per space for where each space lands (the kind FACTOR-PLACE examines) or as the joint outcome's odds; the derivation adopts neither, so no result reads against it. It belongs beside 7.6 as a HINT.

His setup (0.3) is stated in his terms and not changed.

---

## 3. The premise audit (point 1, before any recomputation)

Every premise carries a label in the derivation. What is load bearing and is not mathematics, an observation, an axiom or a registry entry:

| Premise | Label given | Load bearing for | Finding |
|---|---|---|---|
| GEO-S-1 (P10) | UNTRACED, selected | N2's instance | Named. |
| **Which coordinates are K_S's three dimensions** | not in the table | N2's instance, "no dimension split", DP (a) via N2 | **Unnamed premise (DIM-CHART).** The exclusion is chart relative (K3.12 to K3.14). Correction 3. |
| TRIP-APART (P16) | UNTRACED | DP (e), T1's Adm read as every outgoing whole admitted | Named; correctly flagged as the open premise. |
| P13 OUTGOING-WHOLES-DEF | DEFINITION, with his "far enough away" | O1, O2, DP | Sound as a definition: K1.3+ shows the classes are the only grouping that is pairwise apart and holds no two groups apart from each other (the finest), so the definition is forced by "different wholes are apart" plus minimality. His first sentence then holds by this definition, as the label says. |
| P11 "apart" | X-21 NOT FIXED | every numerical verdict | Named; every result holds for every symmetric "apart" (checked). |
| P3 "the odds add to one" | JUST IS (entry 2.1 per event, the list's reading) | T1's "odds one of staying one whole" only | The list's reading of 2.1 (`COLLAPSE_LIST_FOR_THE_AUTHOR.md`: "like 2.1, the odds add to one"). T1's zero split odds and S_n = 1 do not use it (correction 5). |
| P5 "one event acts with one label" | JUST IS (registry 2.3, COL-11) | 7.6 | C05 holds "one common label selecting the outcome at every history time" as JUST IS (registry 2.3) with a DEFINITION (COL-11). It says nothing of one label for every space. Correction 8. |
| C2 (P20) | the author's word, "a registry entry only if he makes one" | T2, T3's bound | A HINT-level word, load bearing for T2 and T3's p < 1. Named. Read beyond its words in T2 (correction 6). |
| OPT-PLACE (P21), chance premises (P22), ODDS-SHARE (P23), P26 | UNTRACED | T2, T3, 7.7 | Named. P23: THEORY_COMMON 2a holds ODDS-1 (`odds_eq_share_of_physical_volume`) as settled, with its chance premises UNTRACED inside it; cite it beside P23 (part of correction 7). |
| `support`, `live` of the draft's Lean | not in the table | T1's and T2's Lean carriers | **Unnamed in the table** (UNTRACED registration; positive normalization). Corrections 5 and 6. |
| M20, AMOUNT-LOCAL, the dark fringe's conversion (law 18's second half) | not in the table | 7.5's "routes enter only through the summed amount" | **Unnamed**: M20 IMPORT; law 18's second half UNTRACED with an IMPORT part (`DERIVE-PATHS-ODDS` 3.4, 7.1 item 3). Correction 9. |
| HALF-ONLY: K_S and K_C (and the other spaces) turn only by wholes and halves on D-JOINT | not in the table | 6.5's D-JOINT half; 8.4 | **Unnamed and not on file** (a search of `theory_repo` found the phrase only in this derivation). Correction 4. |
| P2 ROLLS-OCCUR | OBSERVED, "first pass, no independent check on file" | O2 (ii), T1 | Out of date: `CHECK-SOURCE-ROLLS-OCCUR.md` (17:56 PST) and its corrections C1 to C13 (applied 18:04 PST) are on file. Correction 12 (a strengthening of the label). |
| Registry | "v0.8, entries 2.1 to 2.5" | 7.1, question 6 | The registry is **v0.9** (18:08 PST): entry 2.6 (A8, a next step exists) and entry 2.7 (A3's comparison, X-20). Correction 13. |
| A3 uses | A3.1, A3.2, A3.4, A3 item 5 | O2, T1 | Each use names its item. O2 (ii)'s additivity of momentum over wholes is A3.4's own form (Σ_i p_i over the bodies), not only the definition P14: cite it (part of correction 2). No one number for the amount of energy is carried between observers (A3.2 named at each reading); no zero divergence; no general-relativity description of a region; no place singled out; paper 1 not used. |

Labels I would change: none of the existing labels is too strong; three premises are missing from the table (DIM-CHART, HALF-ONLY, `support` and `live`), and M20 and AMOUNT-LOCAL for 7.5's side statement.

---

## 4. The recomputation and the verdicts, claim by claim (points 2 to 4)

### Claim (1): Step 1, O1 and O2 · AGREE

- **O1 (i) to (iv).** K1.1 to K1.4: every symmetric relation on n = 1 to 6 pieces (32 768 at six), every partition (203 at six), by breadth-first components and bitmasks, independent of the deriver's union-find; 300 random members with n from 7 to 14. All hold. The deriver's checks A1 to A4 printed the same verdicts to n = 5.
- **Two sharper forms (K1.3+, K1.4+), true for every n checked and with a two-line proof each:** (a) a partition of the pieces has its blocks pairwise apart EXACTLY when it is a coarsening of the classes, so there are Bell(k_o) such partitions; (b) the sets Q apart from the rest are EXACTLY the nonempty proper unions of classes, 2^{k_o} − 2 of them. Proof of (a), the new direction: two pieces in different blocks of a coarsening lie in different classes, so are apart by (ii). Proof of (b): a union of classes is apart from the rest by (ii); the converse is O1 (iv)'s (⇐). Correction 1 adds them to O1 and card OW-1 (no new Lean proof needed beyond OW-1's own steps).
- **R1 and R2.** At most |A| wholes in R1; R2 needed where several daughters carry nonconstant K_S content: agree.
- **O2 (i), (ii).** K2.1, K2.2 (400 members, exact fractions). Agree. Momentum's additivity over wholes is A3.4's Σ_i p_i.
- **O2 (iii) in the general case.** K2.3: with own amounts and a term on ANY set of two or more parts (not only pairs), the complete amount equals Σ over wholes of each whole's own amount (its pieces' own amounts and every term inside it) plus Σ over sets of two or more wholes of the terms that touch exactly those wholes; each term is owned exactly once. The derivation's pair form (K2.4) is the case of P15's quadratic Forms (insight 81: every term between parts is a pair term on those Forms). Correction 2 states O2 (iii) in this general form, so that it holds without P15's pair structure; only the uniqueness of the split needs P15.

### Claim (2): Step 2 · AGREE AFTER CORRECTION (2a, 2c); AGREE (2b, 2d)

- **N2 as mathematics: agree.** The reduction Δ_g f = Σ_j (1/w_j) Δ_{F_j} f for f independent of the base, and the conclusion under the independence of 1, 1/w_1, ..., 1/w_m, hold (K3.2, K3.3, K3.7). The independence is sufficient, not necessary (with every w_j a positive multiple of one function the modes still cannot cancel, since every coefficient −m_j² has one sign); the statement as written is true.
- **GEO-S-1 in its charts: agree, and one chart more.** I computed the round metric of S³ from ℝ⁴ in each chart (K3.1, K3.6, K3.8) rather than taking it from the file. Hopf: 1, sec²η, csc²η independent, Wronskian at π/6 equal to 1024√3/9 (K3.4, the deriver's value). Hyperspherical: K3.7. Euler chart of SU(2), whose metric (1/4)(dt² + dp² + ds² + 2 cos t dp ds) is not diagonal: a function of (p, s) alone is a standing wave only when constant (K3.10), and the side holding t carries nonconstant standing waves (K3.11). So in all three charts every split of the three coordinates leaves the side without the base coordinate constant.
- **But not in every chart (K3.12 to K3.15).** f = Re(z₁ z̄₂) = cos η sin η cos(α − β) and g = z₁ = cos η e^{iα} are standing waves of the round K_S (eigenvalues −8 and −3, exact). u = (f, Re g, Im g) is a chart wherever its Jacobian (cos 4η − 1) sin(α − β)/8 is not zero, an open dense set (at η = π/6, α = π/4, β = 0 it is −3√2/32). In the chart u, f varies along u₁ only and g along (u₂, u₃) only: the split {u₁} | {u₂, u₃} carries a nonconstant standing wave on each side, both admitted. Each has one definite phase index under the circle (α, β) ↦ (α + x, β + x) (0 and 1), so the space-spin SPEC 3.1's equivariance Φ(U h_ξ) = e^{−ikξ}Φ(U) does not remove it. So "no admitted outcome separates the dimensions of K_S with content on both sides" holds when K_S's three dimensions are the coordinates of the Hopf, hyperspherical or Euler chart (or their images under the isometries of S³), and fails for some other choice of three coordinates. Which coordinates are "the dimensions" is part of the Form, and is not named in the table. **Correction 3.**
- **Registry 2.2's first clause.** "It acts as finely as granularity allows: no finer than an internal space" (JUST IS), read on outcomes as msg_917's reason reads it ("It's impossible to have a standing wave that fine"), carries DP (a) with no chart. X-4 (on file) shows that the grain of a map alone restricts no outcome, so the clause bears on outcomes. With it, DP (a) keeps its full strength at the registry's level, and N1 with N2 is the mathematics of why, in the charts named. Correction 3 says both.
- **N3: agree** (K3.16).
- **(2b) the readings on D-SPACE never exclude a dimension split: agree.** The statement follows from the definition (K4.2). On D-JOINT, my own enumeration of the same domain (two to four readings in thirds from −1 to 1, whole joint sum, every partition into two or more groups) gives 11 691 splits and 8 256 that fail, every failing one with a reading not whole (K4.1): the deriver's numbers.
- **(2c) 6.5, the lone third.** D-SPACE: agree (K4.3; −1/2 + i√3/2 ≠ 1). D-JOINT: 1/3 + k/2 is never whole (K4.4), but that settles only a whole whose other spaces turn by wholes and halves. A separated whole with a charge turn of 1/3 passes D-JOINT exactly when its other spaces' turns add to −1/3 modulo whole numbers (K4.6); the census says the same: "A second inverse phase realizes cancellation algebraically" (README, the D-JOINT paragraph above line 219). "Colour and spin supply half turns" is not on file for D-JOINT, and the four other spaces are not mentioned. **Correction 4.** It carries into 8.4: the null fractional searches constrain D-SPACE, and D-JOINT with TRIP-APART only together with HALF-ONLY.
- **(2d) DP (a) to (d) on the named premises; (e) on TRIP-APART: agree.** Without TRIP-APART, (e) holds on D-SPACE for wholes whose pieces are whole on every space, as 6.6 says.

### Claim (3): Step 3 · AGREE (3a); AGREE AFTER CORRECTION (3b to 3e)

- **T1 (3a).** K5.1 (3 000 members): for any odds that add to one and vanish off Adm, no admitted separating option gives split odds 0 and one-whole odds 1. The line where the result enters: registry 2.2 (zero odds off Granularity's options) and A3 per event (zero odds off the options that do not carry the parent's totals). That is derived, not put in by hand. Two remarks, neither a weakening. (i) The zero split odds and, through D-1 (K5.6), S_n = 1 for every n use only registry 2.2 and A3 per event; "the odds add to one" (P3) enters only the clause "odds one of staying one whole". (ii) The Lean named as its carrier (`no_outcome_without_totals`, `stable_of_no_separating_option`, `stable_parent`) also takes the three chance premises, `live` and `support` (UNTRACED registration): the word statement is stronger than its Lean carrier. Card OW-5 (ONE-LINE) then carries T1 only on those as well. **Correction 5.** For his "Anything that's stable": derived for S-LIFE from SPEC 2.4's "stable" (no admitted separating option carrying the totals); 7.8's statement that S-ADM does not suffice (the muon) is right.
- **T2 (3b).** On the premises as the derivation reads them, it holds (K5.1's converse side; the draft's D-2 (ii)). Two missing pieces. (i) The draft's `stable_iff_no_separating_option` takes `support` and `live` as well as OCCUPY and the chance premises. (ii) C2, in the author's words, is about a wave on M3,1: "it's non zero everywhere in the causal universe". A separating option places several pieces at places apart. Its amount is the parent's amount at a joint placement, not the value of a wave at one place. Insight 83 itself calls the step from C2 to OCCUPY "this pass's reading, a candidate". So T2 rests on C2 read at joint placements (C2-JOINT, UNTRACED, a reading). **Correction 6.**
- **T3 (3c).** p = ρ_T/(ρ_T + ρ_W), and p < 1 exactly when ρ_W > 0 (K5.2). Where NEAREST narrows the options to the least passing step, a collapse at which only separating options lie at that step has p = 1 (K5.3). T3's "No whole splits with certainty at any one collapse" therefore needs the parent's own placement as one whole, or another admitted one-whole option carrying its totals, among the options left at the least step. Section 7.1 names this condition only for separating options (T2's need), not for one-whole options (T3's need). **Correction 7.** The size: not yet understood, as written (7.7 recomputed: r p = 1/τ on the Poisson instance; p = 1 − e^{−Δ/τ} < 1 for equal spacing Δ; r > 1/τ when 0 < p < 1).
- **T4 (3d).** The bound holds (proof checked; K5.5 on two-dimensional grids with Manhattan distance, 180 members, exhaustive placements, beside the deriver's lines of cells). "Registry 2.5 does not give FACTOR-PLACE": agree, and the reason is mathematics. With each space's landing odds fixed (each reads only its own block), the joint odds are not fixed. Three joints with the same marginals (1/2, 1/2) on two places give odds 1/2, 1 and 0 of landing at the same place (K5.4). The derivation's reason, "with one label for every space (registry 2.3; COL-11)", is not in registry 2.3's words or C05's (one label at every history time). **Correction 8.**
- **7.5 (3e).** "A stable whole's pieces are one whole at every collapse, whatever routes are taken": derived from T1 at every collapse and registry 2.3, and it needs nothing about routes. The side statement "the odds of an option read its routes only through their summed number" rests on M20 (IMPORT) or the dark fringe read with law 18's second half (UNTRACED, an IMPORT part) and on AMOUNT-LOCAL (`DERIVE-PATHS-ODDS` 3.4, 7.1 items 3 and 4); none is in the table. Also "every moment is an event" should read "every collapse": registry 2.2 makes a step the move between two successive collapses. **Correction 9.**

### Claim (4): Step 4 · AGREE AFTER CORRECTION

- Compton and Borexino numbers agree with `SOURCE-ROLLS-OCCUR.md` digit for digit: 38 plates, 18 within 20° (S4, p. 289); 89 traces within ±1.5 × 10⁻⁸ s (S7, p. 27); τ(e → γν) > 6.6 × 10²⁸ yr at 90 % C.L. (S8). After its check's C12, the source says "no signal found; 90% C.L. upper limit of 379 signal events"; 8.1's "unobserved" should say that (part of correction 12).
- The census (K6, parsed from the README's own tables, not typed in): charge 2 195 / 9 / 3 102; signed baryon number 2 813 / 2 / 2 491; each adds to 5 306; 2 192 daughter-inferred admissions; no mode with every charge observed; 9 charge alarms, 7 of them PDG-SINGLETON; 2 baryon alarms. The line-437 quotation is exact.
- **S040.104 is traced in the report.** README line 467: "S040.104 prints pbar K⁻ γ. The cited experiment names p K⁻ γ. Its separately certified endpoint gives Q 0 → 0 and B 1 → 1." The derivation says it "is not traced at its source in the report". Line 465 likewise traces S041.722, the other baryon alarm: "S041.722 prints an antibaryon intermediate with a proton in its daughters. LI 2019A measures the neutral Ξ_c baryon." So of the 9 charge alarms, seven rest on PDG-SINGLETON (UNTRACED), one (S040.104) on a print its cited experiment does not carry, and one (S041.609) on a print not yet traced. Both baryon alarms rest on prints their cited experiments do not carry. **Correction 10** (a strengthening: one fewer untraced alarm, and the two baryon alarms the derivation left out are traced too).
- "The listing's charge sums are consequences of A3 item 5, not tests" (insight 58, README line 437): agree.
- **8.3's citation.** "the census report gives the twelve lepton rows J = 1/2, line 215": line 215 gives the spin Form (2j = ℓ), not the lepton rows; line 640's twelve J = 1/2 rows are the quark part rows (IMPORT). The leptons' J = 1/2 is the listing's (IMPORT) in the census's S2 rows. 8.3's conclusion stands on that label: it needs two or more daughters with nonconstant K_S content, which almost every listed channel has (any channel with two daughters of nonzero J, photons included). **Correction 11.**
- 8.4: as corrected by correction 4.

### Claim (5): Step 5 · AGREE AFTER CORRECTION

- R661, R442, C54, and question 6's items (1) to (3): agree, with DP (a) read as in correction 3.
- **Question 6's item (4) and 7.1.** "the step's comparison X-20, A4 and A8 are UNTRACED": in registry v0.9, A8 is entry 2.6 ("Wherever it acts, a next step exists") and X-20 is entry 2.7 ("It compares a wave with itself one step before and one step after"), both JUST IS; A4 is being weighed in DERIVE-EPSILON-FLOOR. Item (4) then waits on A4 and on the comparison of separating and one-whole steps (now for T3 as well, correction 7). **Correction 13.** Entry 2.7 is also where TRIP-APART should be weighed (whether "itself" is each outgoing whole or the whole configuration); 2.7 does not settle it.
- **R053.** "T1 shows that on it the waves making their own trips after an event with positive odds are exactly admitted wholes": this is DP (e), not T1, and it gives one direction (each outgoing whole of an outcome with positive odds is admitted). **Correction 14.**
- **R829.** The opening criterion cites `energy_closed`, which adds daughter energies with no terms between them (`familyReading`, DAUGHTER-READ). After O2 (iii), the opening is where the outgoing wholes' own amounts plus the terms between them can equal the parent's complete amount. **Correction 15.**

---

## 5. The corrections (id, place, old words, new words, why)

1. **5.1, O1; card OW-1.** Add after (iv): "(iii′) A partition has its blocks pairwise apart exactly when it is a coarsening of the classes (Bell(k_o) of them). (iv′) The sets Q apart from the rest are exactly the nonempty proper unions of classes (2^{k_o} − 2 of them)." Why: K1.3+, K1.4+; a strengthening.
2. **5.2 (iii) and Step 1's row.** Old: "the complete amount is Σ_p e_p + Σ_{p<q} b_pq ... Each term is owned exactly once: by one whole, or by one pair of wholes." New: "with own amounts e_p and a term b_S on every set S of two or more parts (pairs only on the quadratic Forms, P15), the complete amount is Σ_wholes E_whole + Σ_{sets 𝒲 of two or more wholes} B_𝒲, each term owned exactly once, by one whole or by one set of wholes; the uniqueness of the split is P15's." And in (ii): cite A3.4's Σ_i p_i for momentum. Why: K2.3; general case (PROOF_GATE); a strengthening.
3. **6.2's last bullet, "N1 and N2 together", DP (a), Step 2's row, section 14.** Old: "So on GEO-S-1, in every split of the spin space's three coordinates into two nonempty sides, the piece on the side without the base coordinate is constant". New: "So on GEO-S-1, in every split of the three coordinates of its Hopf chart, of its hyperspherical chart, or of its Euler chart (and of their images under the isometries of S³), the piece on the side without the base coordinate is constant. In other charts of K_S this fails (CHECK-OUTGOING-WHOLES K3.12 to K3.14): which coordinates are K_S's three dimensions is part of its Form (DIM-CHART, UNTRACED, selected with GEO-S-1). DP (a) also stands on registry 2.2's first clause read on outcomes (JUST IS), which needs no chart." Add DIM-CHART to the premise table; answer objection 4 with it. Why: the mathematics requires it. **Rule 9, in so many words: this narrows N2's instance from "every split of the spin space's three coordinates" to the coordinates of the charts named; DP (a) keeps its full strength through registry 2.2's first clause.**
4. **6.5, 8.4, R053's deciding observation.** Old: "on D-JOINT a lone third would need another space's third-turn, while colour and spin supply half turns and 1/3 + k/2 is never whole (check D3b)". New: "on D-JOINT with TRIP-APART a separated whole with a charge turn of 1/3 passes exactly when its other spaces' turns add to −1/3 modulo whole numbers (the census: "A second inverse phase realizes cancellation algebraically"); if every other space of that whole turns by wholes and halves (HALF-ONLY, not on file), it fails, since 1/3 + k/2 is never whole." 8.4: the null searches constrain D-SPACE, and D-JOINT with TRIP-APART together with HALF-ONLY. Why: K4.5, K4.6. **Rule 9: this narrows the D-JOINT half of 6.5 from an exclusion to an exclusion on HALF-ONLY; the D-SPACE half is unchanged.**
5. **7.2 and card OW-5.** Add: "The zero split odds and S_n = 1 use registry 2.2 and A3 per event only; P3 enters only 'odds one of staying one whole'. The Lean on file carries T1 on the chance premises, `live` and `support` (UNTRACED) as well." Why: strength against the carrier; a strengthening of the word statement, and an honest label for the Lean.
6. **7.3, P20, the premise table.** Old: "T2 ... DERIVED on P20, P21, P22". New: "DERIVED on C2 read at a joint placement of several pieces (C2-JOINT, UNTRACED: C2's words concern a wave on M3,1; insight 83 calls the step to OCCUPY a candidate), P21, P22, and the draft's `support` and `live` (UNTRACED)." Why: the premise is used beyond its words. **Rule 9: the statement of T2 is unchanged; its label names one more UNTRACED premise.**
7. **7.4 (and 7.1).** Old: "so ρ_W > 0 and p < 1". New: "so ρ_W > 0 and p < 1 at every collapse at which the parent's own placement as one whole (or another admitted one-whole option carrying its totals) lies among the options; where NEAREST narrows them to the least passing step, it must lie at that step, which is not yet understood (as for T2's separating options)." And cite ODDS-1 (THEORY_COMMON 2a, settled; its chance premises UNTRACED) beside P23. Why: K5.3. **Rule 9: this adds a hypothesis to "No whole splits with certainty at any one collapse"; the mathematics requires it.**
8. **7.6's last paragraph; P5.** Old: "the placement on M3,1 is the event's one option, with one label for every space (registry 2.3; COL-11)". New: "and the joint odds of the placements are not fixed by each space's own odds: equal per-space odds allow joint odds of landing together from 0 to 1 (CHECK-OUTGOING-WHOLES K5.4)". P5: "one common label at every history time (C05: registry 2.3 with the DEFINITION COL-11)". Quote msg_968's second sentence beside 7.6 as a HINT. Why: attribution; the conclusion stands on mathematics.
9. **7.5 and the premise table.** Add M20 (IMPORT), AMOUNT-LOCAL and law 18's second half (UNTRACED, an IMPORT part) as the premises of "the odds read routes only through their summed number". State that the result ("one whole at every collapse, whatever routes are taken") needs only T1 and registry 2.3. Old: "every moment is an event, so a stable whole's pieces are one whole at every moment". New: "every collapse is an event (registry 2.3; a step is the move between two successive collapses, registry 2.2), so a stable whole's pieces are one whole at every collapse". Why: unnamed premises; precision.
10. **8.2 and Step 4's row.** Old: "two on prints not yet traced at their sources" and "S040.104 ... is not traced at its source in the report". New: "one (S040.104) on a print its cited experiment does not carry (AAIJ 2024P names p K⁻ γ; the certified endpoint gives Q 0 → 0 and B 1 → 1, README line 467), one (S041.609) on a print not yet traced; the two baryon alarms (S041.722, S040.104) rest on prints their cited experiments do not carry (lines 465, 467)." Why: the report says so; a strengthening.
11. **8.3.** Old: "the census report gives the twelve lepton rows J = 1/2, line 215". New: "the listing gives the twelve lepton rows J = 1/2 (IMPORT; the census's S2 rows)". Why: line 215 does not carry it.
12. **P2 and 8.1.** Old: "first pass, no independent check on file". New: "OBSERVED; checked independently (`CHECK-SOURCE-ROLLS-OCCUR.md`, 17:56 PST; corrections C1 to C13 applied 18:04 PST)". In 8.1, "unobserved" becomes "no signal found (90 % C.L. upper limit of 379 signal events)". Why: on file; the source's C12 wording.
13. **State line, P3 to P6, 7.1, question 6 item (4).** "the registry v0.8 (entries 2.1 to 2.5)" becomes v0.9 with 2.6 and 2.7. "(the step's comparison X-20, A4 and A8 are UNTRACED; ...)" becomes "(A8 is registry 2.6 and X-20 registry 2.7, both JUST IS; A4 is weighed in DERIVE-EPSILON-FLOOR; ...)". Item (4) reads: "for T2 and T3, whether separating and one-whole outcomes lie at registry 2.2's least step (A4; question 10's comparison)". Add to R053 and TRIP-APART: "entry 2.7 is where it should be weighed". Why: the registry changed at 18:08 PST.
14. **Section 9, R053.** Old: "T1 shows that on it the waves making their own trips after an event with positive odds are exactly admitted wholes". New: "DP (e) shows that on it each outgoing whole of an outcome with positive odds, which makes its own trip, is an admitted whole". Why: attribution, and one direction only.
15. **Section 9, R829.** Old: "where a separating option becomes admitted and its daughters' amounts reach the parent's (`energy_closed` below, A3.1)". New: "where a separating option becomes admitted and its outgoing wholes' own amounts plus the terms between them can equal the parent's complete amount (A3.1 with O2 (iii); `energy_closed` is the case with no terms between wholes)". Why: consistency with O2 (iii).

Weakened: corrections 3, 4, 6 (label only) and 7, each said above in so many words, each required by a computation (K3.12 to K3.14; K4.6; insight 83's own label; K5.3). Strengthened: 1, 2, 5, 10, 12, 13. Every other correction is an attribution or a citation.

---

## 6. Not yet understood (exact statements)

1. DIM-CHART: which three coordinates are K_S's dimensions (part of the Form, with GEO-S-1). On the Hopf, hyperspherical and Euler charts no split carries content on both sides; on the chart u it does.
2. HALF-ONLY: on D-JOINT, whether any space of a separated whole can turn by a third.
3. C2-JOINT: whether the parent's amount at a joint placement of several pieces at places apart is nonzero on every region with interior.
4. Whether the parent's own placement as one whole lies at registry 2.2's least step at every collapse (T3), beside the derivation's question for separating outcomes (T2); A4's part of it.
5. TRIP-APART, X-21, the number of collapses per unit of own time: as the derivation states them.

---

## 7. The list of unfounded objections (standing addition of 6 December, 00:13 PST)

The derivation's own list (section 12), with this check's verdict on each answer:

1. "The partition is assumed": answered by O1; K1.3+ shows it is the only grouping that is pairwise apart and minimal. Unfounded.
2. "Binding breaks the sum": answered by O2 (iii) (general form, correction 2) and A3.4's Σ_i p_i for momentum. Unfounded.
3. "The whole-turn test excludes dimension splits": answered by 6.4 (K4.1, K4.2). Unfounded.
4. "N2 is a statement about one chart": **founded in this form: "the exclusion depends on which coordinates are the dimensions"** (K3.12 to K3.14). The answer "both charts on file" does not meet it. Answer after correction 3: DIM-CHART names it, three charts satisfy it, and registry 2.2's first clause carries DP (a) without a chart.
5. "Small split odds are assumed": answered by T1. Unfounded.
6. "SEPARATE makes the spaces land independently": unfounded. The answer stands on K5.4 (equal marginals, joints from 0 to 1), not on "one label for every space" (correction 8).
7. "The listing confirms the daughter sums": answered by 8.2 and insight 58. Unfounded.
8. "The Collapse's workings are derived": answered by 0.3; nothing here says how it selects. Unfounded.

Added by this check, each unfounded, with the place that answers it:

9. "A decay of an unstable whole must be likely at each collapse, because each space lands independently": FACTOR-PLACE is adopted by no result (7.6), and registry 2.5 does not give it (K5.4).
10. "T1 is circular because 'stable' is defined as never splitting": T1 starts from SPEC 2.4's structural "stable" (no admitted separating option carrying the totals) and derives S_n = 1 from registry 2.2 and A3 per event (7.2; K5.1, K5.6).
11. "The outgoing wholes need an observer singled out": every reading is carried to one named observer by A3.2 (4, 5.2 (ii)); no place or observer is singled out.

---

## 8. Rule 8, and the lean toward textbook results in both directions (points 6 and 7)

- Section 10 names the textbook premise (asymptotic free states with the terms between daughters set to zero), as IMPORT, and puts the burden on it; the bridge (O2 (iii) with zero terms between wholes) and the extension (the grouping derived, the terms kept at every separation) are correct. One addition, not a correction: O2 (iii) touches general relativity's premise that gravity's own energy is not an entry (A3's note: general relativity "gives gravity's own energy no place and no density"). With A3.1 the gravitational terms between outgoing wholes are entries, each owned by one set of wholes and given no place. No observation that could decide is named here.
- Where the derivation concludes "cannot": N1 and N2's "no admitted outcome separates" rested on an unnamed chart (correction 3); the lone third on D-JOINT on an unnamed premise (correction 4). Neither rested on general relativity.
- Where it concludes that a sentence of his is shown: "far enough away → decay, and its converse" enters through the definition P13, as labelled; "Granularity will tell us" enters at N1 and N2 on the Forms, through the charts named (correction 3); "Anything that's stable" enters at T1 through registry 2.2 and A3 per event, derived. None was put in by hand without a label.

---

## 9. For the author (each item can be read alone)

1. The check agrees with the derivation's three main results: decay is exactly some pieces landing far enough from all the rest, and each piece belongs to one outgoing particle whose totals add up; a piece holding only some dimensions of one internal space is not a standing wave the Geometry has; and anything stable has zero odds of splitting at every collapse, whatever paths it takes. Nothing here reads against your msg_1470.
2. On the spin space, "the collapse can't act on individual dimensions" comes out of the shape of the space when its three dimensions are the coordinates the spin space's shape is written in (three such coordinate choices were checked). With some other choice of three coordinates, a split would leave a standing wave on both sides. So which three directions are the spin space's dimensions is part of its shape. The registry's entry 2.2 ("no finer than an internal space") says the same thing directly, with no choice of coordinates needed.
3. For an unstable particle the odds of splitting at each collapse are below one only if staying together is still among the collapse's options at that step. This is the same kind of open question as the one the derivation already lists, whether a split lies at the least step.
4. Your msg_968 ("Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart so that the particle is separated") is worth quoting beside the derivation's section on independent placements; nothing here depends on how it is read.

---

## 10. Limits, and the cost

- Two content searches made early in this check (ripgrep, `*.md` files) were rooted at `GR-Dec 3\` and at `theory_repo\`. Both folders contain `docs\object-collapse\sources\downloads\` (and `downloads_check\`) at depth, which the brief's limit forbids. Neither search returned a file from those folders, and no such folder was opened or listed. Every later search was rooted at a folder without one.
- Tokens: about 175 000 of the 350 000 budget (an estimate: about 2 600 lines read, two script runs of 75 checks, this report).
