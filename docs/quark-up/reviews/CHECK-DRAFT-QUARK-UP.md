**State, Sat 5 Dec 2026, 21:05 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read. Read: PREMISE_RULE, PROOF_GATE (whole), the Iron Man protocol, WORDS, COMMON_RULES, PHYSICS_FRAMING (the instruction and the prompt block), template T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `SERIES_STAGE_BRIEFS_2026-12-04.md`, the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, `docs\quark-up\SPEC.md` (whole), the deriver's brief `codex_tasks\DRAFT_QUARK_UP.md` and the headings of `codex\draft_quark_up\MESSAGE.md`, the draft `QuarkUp.lean` (whole) and `CODEX_REPLY.md` (all its prose and its output block), and in the Lean root the premise definitions, targets and library lemmas named below (excerpts, about 120 KB). GR_PROMPT.md read (sections 1 to 4: the draft uses A3 in `branchTotals`). The draft contains no general relativity: point 2.6 and the comparison rows with general relativity were left to Claude, as the deriver's brief says.
**Headline.** The draft compiles in my own copy: exit 0, 70 theorem declarations, 69 on `propext`, `Classical.choice`, `Quot.sound` only (two need none), one `sorryAx` (`pulse_endpoint`, the GAP). The axiom lines are identical, line for line, to the reply's. **Verdicts on the 70 declarations: 63 AGREE, 6 AGREE AFTER CORRECTION (`upReadout`, `upAnti`, `reversals`, `freeColour`, `branchTotals`, `registry`), 1 GAP confirmed (`pulse_endpoint`), 0 DOES NOT AGREE.** **The six STOPs: all right by our rules; each names what stops; nothing else is stopped with them** (one docstring, `upAnti`'s, still claims card c7, which the c7 STOP stops: correction C2). **Nothing of the theory is weakened.** Two labels are missing or overstated (C2, C4); one modelling choice in reading 5 is not named (C3); the G8 line miscounts (C9). Next: the project manager.

# CHECK-DRAFT-QUARK-UP: the independent check of Codex's draft of `quark-up`

## 0. What was checked, and how

- **The draft:** `docs\quark-up\codex_draft\QuarkUp.lean` (sha256 `9870b2eb…17c0`, identical to `LEAN\patterns_codex\Drafts\QuarkUp.lean` and to the code block of `CODEX_REPLY.md`), against `docs\quark-up\SPEC.md`.
- **Compiled:** a copy in `LEAN\patterns_codex2\check_quark_up\`, with `lake env lean check_quark_up/QuarkUp.lean` from `LEAN\patterns_codex2\` (13 s; exit 0; output `run1_output.txt`). One Lean process at a time; free memory 13.8 GB before the run. No `lake build`.
- **The checker's scratch statements:** `QuarkUpCheck.lean` (the draft plus one import, `CollapseFromObservation.ConservationAxiom`, and seven statements K1 to K7 at its end), compiled the same way: exit 0, all seven on the three standard axioms (`check_run2.txt`).
- **Recomputation:** `recompute.py` (exact fractions and sympy; 31 checks, 0 FAIL; `recompute_output.txt`) and `historical_values.py` (mpmath at 50 digits; `historical_values_output.txt`). All in the check folder above.

## 1. The premises audited first (T1 point 1)

**Premise table** (the draft's labels, then mine where they differ).

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| EL P1 to P6 (the electric Form as a physical selection) | `electric`, `upReadout`, `placement`, `minimum`, `prepared`, `sameMode`, spectra | UNTRACED | right (`Quarks\Core\Premises.lean` says UNTRACED) |
| SA-8's share (2/3)s as a preparation | `upReadout` (`hshare`), `upAnti` (`hUp`) | "SA-8 preparation" | right: route A (contents IMPORT, AN-8 OBSERVED, solution DERIVED) and route B (H-ADD, DELTA-EXHAUST UNTRACED, DELTA-Q IMPORT) are proved as `nucleons` and `deltaInverse`; here it enters as a hypothesis |
| CU-P11's whole-turn clause | `admission`, `fractional_product_excluded` | AXIOM (msg_1047) | right: SPEC PORT 4 and a2; `Premises.lean` still says UNTRACED (card c2, repository work, acknowledged in the reply) |
| C-LIFT | `spin` | AXIOM | right, as above |
| TRIP-PHASE | `admission` | UNTRACED | right |
| Q-READ (index 0 is the electric space; m = 1) | `unitRatio`, `spaceTest`, `triality_grid` | UNTRACED | right |
| CC-P01 to P05 | `colour`, `freeColour`, `colour_choice` | UNTRACED | right; **missing in `freeColour`: the separation derivative of the energy read as a force is IMPORT** (THEORY_COMMON 5: "a gradient of a pair energy is an IMPORT"; SPEC PORT 8). Correction C4 |
| FL P1 to P6; UP-N1 | `flavour`, `upAnti`, `colour_choice` | UNTRACED | right; **in `upAnti` three conclusions are UP-N1 restated, not derived** (K6). Correction C2 |
| SP A1 to A3, M1 | spin theorems | UNTRACED | right |
| EQ P1 to P6; the gradient decoder; EC-canonical | `receiver`, `response`, pulse | UNTRACED; IMPORT; IMPORT | right |
| OC-1 whole tags; BNC-E01 classifications | `residual`, `roster`, `wholeChecks` | OBSERVED; IMPORT | right |
| BN-E15 dictionary | `triality`, `triality_grid` | IMPORT | right ("comparison only" in `Premises.lean`) |
| BN-P05; OPL-0102; TAB ordering; OP-02 energy | `endpoint` | OBSERVED on covered events; UNTRACED; IMPORT; IMPORT | right; only OPL-0102 is a hypothesis, so the empty endpoint set rests on the UNTRACED extension, as the reply says |
| A3; its per-outcome form; ROLLS-OCCUR | `branchTotals`, `bothBranches` | AXIOM; UNTRACED; UNTRACED | right |
| H-ADD; DELTA-EXHAUST; DELTA-Q | `deltaInverse` | UNTRACED; UNTRACED; IMPORT | right |
| Nucleon contents uud, udd; AN-8 | `contentInverse`, `nucleons` | IMPORT; OBSERVED | right |
| Lee et al. 2002 window; drop calibration | `freeSearch`, `leeThirds` | OBSERVED; IMPORT | right: `evidence\UNI-05\frac\lee_2002_primary.json` prints "no drops further than 0.15 e from the nearest integer" and "We did not find any drops with residual charge between 0.15 e and 0.85 e" |
| CODATA 2022 G; K-Q.6's s_Q = ħ; CU-P02/P13; SI h, e | `registry`, `calibration`, `siResponse` | IMPORT (evaluated); AXIOM with the SI definition; IMPORT; exact | right (G settled, THEORY_COMMON 2a) |
| HIST oil, photoelectric, torsion; HIST_step | `historical` | IMPORT; UNTRACED | right, history only |
| AS-P03 to P09; AS-P11 | `reversals`, `upAnti` | UNTRACED | right; **reading 5 also uses the active reversal on the old coordinates without naming it** (C3) |
| "The up part is any additive share of the whole's doublet" | `noPartReading` (its quantifier over every subdivision) | stated in the statement | right in the draft; see S1 for the SPEC's sentence |

**Law list.** CU-P11's whole-turn clause and C-LIFT (AXIOM, the author's); A3 (AXIOM); BN-P05 on covered events (OBSERVED) and its extension OPL-0102 (UNTRACED, on the law list already); H-ADD (UNTRACED); EC-canonical rate and the gradient reading of a force (IMPORT, comparison only); the HIST instrument reductions (IMPORT, history only); CU-P02/P13's e = κ_Q s_Q (IMPORT); the evaluated rest-energy ordering (IMPORT). No law was found that the draft does not name, except the force-as-gradient reading in `freeColour` (C4). No premise of general relativity is used. No older document of this project is a source in the Lean; the first paper appears nowhere.

## 2. The STOP lines (checked against the sources)

| STOP | Right by our rules? | Names exactly what stops? Anything else stopped? |
|---|---|---|
| c9: "Selecting the joint support or m from the observed thirds would put SA-8's output into the Geometry." | Yes. SPEC c9: "the joint closing and m from the Geometry; a derivation (T1) first. To state." Choosing m from the thirds would use SA-8's output as a Geometry input (a change of a definition). Catalog: nearest `Confinement.electric_thirds`, which is the m = 1 case only; nothing on file derives m. | Yes. The general mathematics around it is proved (`unitRatio` for every m, `jointSupport`, `spaceTest`). |
| A5: "Assigning an independent sixth-turn phase to an up share selects a spin comparison absent from the whole-wave data." | Yes. A5 is open with the author (`plan\04_QUESTIONS_FOR_CHRIS.md`: "Asked on 1 December; not yet answered"). msg_901 ("Let's go with what the math supports") answered the shares question, and msg_927/928 speak of sixths in threes; none chooses reading (a) or (b), as the SPEC says. | Yes. `noPartReading`, `coherent` and the C-LIFT clause stand. |
| Reading 6 would add an independent direction to the approved Geometry. | Yes. SPEC 3.10 (6): "stopped at its readout (it would add a direction to the approved Geometry line)". | Yes. |
| Identifying a physical decoder needs a registered clock, charge and energy on one tagged pair. | Yes. The author (30 November 2026): "We don't get to make this decision. It's what the math and observations tell us." SPEC: "Which reading is physical is not yet understood." | Yes; readings 1 to 5 are each proved on their hypotheses. |
| c7: selecting a construction would decide A11 for the author. | Yes. A11 is open (Q04 A11; QVET_2 QU-2 "ALREADY ASKED"). | Yes, except that `upAnti`'s docstring lists "c7" among its points (C2). |
| c8: the six-by-seven export needs the joint table and the two sections assigned to the other writer. | Yes. SPEC c8 waits on c1 to c5 for all six flavours and on A7; 2.6 is Claude's. | Yes. |

Catalog lines: `joint closing … primitive ratio m from the Geometry` (nearest: the reply's own 2.3, `Confinement.electric_thirds`, QUARK_MODEL_CHECK); `spin sixth turn phase …` (MSG:901, Q04:A5, MSG:927); `which antiquark reversal reading is physical` (the overview draft's `reversal_readings`, AXIOMS_AND_PREMISES); `pulse endpoint trajectory certificate` (`Pilot.Split.ec_pulse_endpoint_goal_split`: the same open leaf); `one general construction … A11` (Q04:A11, QVET2:QU-2, MSG:1284). None closes a STOP or the GAP.

**The GAP** (`pulse_endpoint`): right and exactly named. It is the open leaf `Pilot.Leaf.MA.pulse_approx` the SPEC names at 3.7; constructing a validated trajectory with residual and endpoint bounds is pure mathematics (for Codex). Nothing else depends on it (only this declaration lists `sorryAx`).

## 3. Verdicts, one per declaration, with the class each is shown for

Gate column: G = GENERAL (new), R = a citation of a frozen or library result (no new proof), I = INSTANCE, C = a constraint check on observed wholes. "Number test" notes name a fixed number in a statement.

### 3a. The 41 declarations the draft calls general

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 1 | `electric` | 3.2 | every finite set of positive modes and every finite-energy datum, every clock reading | R | AGREE |
| 2 | `upReadout` | 2.1 to 2.3 | every finite set of positive modes, every amplitude list, every occupied mode k whose circulation is (2/3)s | **I** (the value 2/3 is put into `electric`'s readout) | AGREE AFTER CORRECTION (C1) |
| 3 | `placement` | 3.3 | every finite index set, every injective placement in positive modes, every α ≥ 0, L > 0, every clock reading | G (re-indexes the library's `Electric.Lemma.mode_floor_le_energy`) | AGREE |
| 4 | `minimum` | 3.2 to 3.3 | every finite set of positive modes with a nonzero integer total; every circle; every share and budget | R. Number test on a cited part: `Composition.fixed_action_image` is fixed at three entries; the same statement holds for every number of entries N ≥ 2 (two entries realize any j in the range, since |j| + |J − j| ≤ I there, and further entries are (0, 0)) | AGREE (gate note, C6) |
| 5 | `contentInverse` | 3.3, a4 | every two linear readings in two unknowns with nonzero determinant | G. Number test: two types and two wholes; the general statement (k types, k wholes, an invertible content matrix) is Mathlib linear algebra | AGREE (gate note, C6) |
| 6 | `deltaInverse` | 3.3, a4 | every number of shares N and every u, d on H-ADD whose family's charges are {2, 1, 0, −1} | G in N; the data enter as the DELTA-Q anchor (recomputed: only N = 3, u = 2/3, d = −1/3) | AGREE |
| 7 | `admission` | 3.4, a2, c2 | every circulation J, every unit s > 0, every trip family on TRIP-PHASE, every `complete` on CU-P11 | R plus one application | AGREE |
| 8 | `unitRatio` | 3.4, c9 | every integer ratio m and all integer numbers u, d of shares (unit s = 1, a unit choice) | G; widens the library's `Confinement.electric_thirds` (its m = 1 case) | AGREE (recomputed by brute force) |
| 9 | `jointSupport` | 3.4, c9 | every set of phase vectors on the seven spaces of the approved Geometry, every electric value q | G | AGREE |
| 10 | `colour` | 3.5, a6 | every finite band support with positive quadratic coefficients | R | AGREE |
| 11 | `flavour` | 3.5 | every ω, A and indices u, d; every occupied positive mode | R plus a ring identity | AGREE |
| 12 | `spin` | 3.5, a2, c2 | every action Q, every unit s > 0, every `complete` on C-LIFT | R plus one application | AGREE |
| 13 | `receiver` | 3.7 | every finite modal support, every gain and receiver coordinate | R | AGREE |
| 14 | `residual` | 3.8 | every finite or infinite family of tags from the 41 registered wholes, repetitions allowed | C | AGREE |
| 15 | `triality` | 3.8 | all multiplicities p, n, a, b on the BN-E15 dictionary | G on an IMPORT dictionary (recomputed) | AGREE |
| 16 | `endpoint` | 3.8, a6 | every finite set of wholes, either sign of the parent's baryon number, every energy with E_p > 0 | R (the library's `signed_endpoint`) | AGREE |
| 17 | `branchTotals` | a7 | every state type, every total, every family of branches, on A3 and ROLLS-OCCUR | G; the library's `collapse_keeps_of_conservation` is its instance (K1) | AGREE AFTER CORRECTION (C5) |
| 18 | `capacity` | c6 | every multiset of nonzero integer charges, every parent charge q, every capacity C | G (recomputed: 396 396 cases, 0 mismatches) | AGREE; the frozen target is not yet shown as its instance (C7) |
| 19 | `countBound` | c6 | every charge q, every number m of charged products, every budget E and unit cost ε > 0 | G (recomputed: 8 944 cases, 0 mismatches) | AGREE; instance K2 (C7) |
| 20 | `anchorCoordinates` | 3.9, c5 | every data edition and every three anchor values k, s, g | G | AGREE |
| 21 | `constants` | 3.9, c5 | every data edition d | R | AGREE |
| 22 | `smallest` | 3.9 | every data edition, every subset of the registered readings, every constant | G | AGREE |
| 23 | `calibration` | a3 | every s > 0, h, e, κ on CU-P02/P13 | G (the conclusion is CU-P02/P13 rearranged) | AGREE |
| 24 | `reversals` | 3.10, a5 | every μ, ω and every displacement and velocity of one mode; every value of the extra coordinate | G; its conjuncts are the library's `continued_real_clock`, `hermitian_real_clock`, `continued_joint_clock`, `spectator_readout` (K3) | AGREE AFTER CORRECTION (C3) |
| 25 | `spaceTest` | 3.4 | every phase vector on the seven spaces whose electric entry is q | G | AGREE |
| 26 | `freeSearch` | 2.4, 2.8 | every family of readings inside a window disjoint from a target set | G (set logic) | AGREE |
| 27 | `prepared` | 3.2 | every list of prepared circles, every set of positive modes, every mode k > 0 | R | AGREE |
| 28 | `ranks` | 3.3 | every positive injective placement and every subset of its labels | R | AGREE |
| 29 | `axial` | 3.5 | every complex axial amplitude | G | AGREE |
| 30 | `diagonal` | 3.5 | every turn θ and factor e with both diagonal factors equal to e, every doublet | G | AGREE |
| 31 | `frequencyGap` | 3.5 | every scale Ω and degrees l, k | G | AGREE |
| 32 | `reverseShift` | 3.10 | all real a, b, c, δ | G (algebra) | AGREE |
| 33 | `pulseFromCertificate` | 3.7 | the specified pulse, given the certificate | R (conditional) | AGREE |
| 34 | `redistribution` | 3.3 | every finite family of circulations, every zero-sum change, every unit | G (algebra) | AGREE |
| 35 | `noPartReading` | 3.5 | every additive group, every finite set of at least two labels, every nonconstant part reading, every whole; the part ranges over every subdivision | G; the library's `whole_wave_no_separate_up_spin` (second clause) is its instance with three parts | AGREE |
| 36 | `coherent` | 3.5 | every number N > 0 of equal coherent parts, every doublet, each of the four quadratic readings | G (recomputed) | AGREE |
| 37 | `response` | 3.7 | every gain, receiver coordinate, finite modal support | R plus one application | AGREE |
| 38 | `sameMode` | 3.3, 3.10 | every finite set of coherent amplitudes in one mode | G (recomputed with three amplitudes) | AGREE |
| 39 | `freeColour` | 2.4 to 2.5, a6 | every finite family of separately prepared free colour waves, every separation R | G, but the content is that the energy has no separation argument (K7) | AGREE AFTER CORRECTION (C4) |
| 40 | `upAnti` | 3.2 to 3.5, 3.10 | every mode carrying (2/3)s, its reading-1 partner, the charge decoder, the UP-N1 labels | **I** (2/3) and conditional on AS-P03, AS-P11 | AGREE AFTER CORRECTION (C2) |
| 41 | `disjointMinimum` | 3.3 | every two share lists with attained least placement energies | G | AGREE |

### 3b. The 29 instances and data checks

Every docstring begins "Instance of" and names the statement whose proof it applies; I checked each proof applies the named statement. All are worked examples (the gate's W), list (d) d2 of the SPEC: none enters a document before the author's yes by name.

| Declaration | Instance of | Class (the substitution) | Verdict |
|---|---|---|---|
| `nucleons` | `contentInverse` | rows (2, 1), (1, 2), tags p = 1, n = 0 (recomputed 2/3, −1/3) | AGREE |
| `thirds_proton` | `minimum` (circle readings) | modes 1, 2, 3 at (2/3, 2/3, −1/3) | AGREE |
| `proton_spectra`, `wholes_spectra` | `prepared` | the specified preparations | AGREE |
| `least_energies` | `ranks` | the seven lists (recomputed exactly: 3, 3/2, 1, 7/3, 4/3, 4, 9; witness ![1,2,4,3,5,6] gives 9) | AGREE |
| `separated_return` | `Electric.Lemma.return_one_iff` | J = ±2/3, s = 1 (recomputed e^{±4πi/3} = −1/2 ∓ (√3/2)i) | AGREE |
| `fractional_product_excluded` | `return_one_iff` on CU-P11 | every J, s with 3J ∈ sℤ, J ∉ sℤ | AGREE |
| `three_line`, `occupied_zero`, `colour_choice` | `k_line_wave`, `occupied_zero_band`, `reflection` | k = 3; the matched bands; H14 | AGREE |
| `example_shares`, `port_example`, `bijection_count`, `transition` | `dilated_example`, `port_work`, `Fintype.card_perm`, `flavour` | the specified port data; six labels; A = Q/3 | AGREE |
| `doublet`, `coherent_shares`, `turn`, `degree_three` | `axial`, `scale_readings`, `diagonal`, `frequencyGap` | amplitude √s; thirds; θ = 2π, 4π; degrees 3 and 1 | AGREE |
| `pulse_endpoint` | `pulseFromCertificate` | the specified pulse | GAP, confirmed (section 2) |
| `roster`, `wholeChecks` | `residual`, and each conjunct's own frozen certificate | the 41 registered wholes and the frozen rows | AGREE (class C) |
| `reversed_family` | `reverseShift` | (2/3, 2/3, −1/3) | AGREE |
| `registry` | `constants` | edition 1 with CODATA 2022 G (central value) and s_Q = ħ in erg s | AGREE AFTER CORRECTION (C8) |
| `leeThirds` | `freeSearch` | Lee et al. 2002's 0.15 e window; residues ±1/3, ±2/3 at distance 1/3 | AGREE |
| `siResponse` | `calibration` | h = 6.62607015e-34 J s, e = 1.602176634e-19 C (exact SI) | AGREE |
| `historical` | `Constants.Fixes` | the frozen historical edition (recomputed: s_Q,hist = 1.0454926408892946661538558948043677845490542399006e-27 erg s, −0.86093489366393140283913233245802566699357989742949 % from ħ; G_hist/G_2022 − 1 = 0.96309725364457695938150817314175269316632455838056 %; 50 digits shown) | AGREE |
| `deuteron` | `disjointMinimum` | the deuteron's two lists (3 + 7/3 = 16/3) | AGREE |
| `bothBranches` | `branchTotals` | two branches | AGREE |
| `triality_grid` | `Composition.net_count_integrality` | the frozen grid | AGREE |

### 3c. The reply's claims

| Claim | Verdict |
|---|---|
| "70 theorem declarations. Lean checked 69 without `sorryAx`. The one GAP is `pulse_endpoint` … No other theorem depends on that gap." | AGREE (my compile) |
| "Kernel replay also passed for `Quarks.Up.Constants`, `Quarks.Up.Anti`, and `Quarks.Up.Export`." | NOT RECHECKED (no kernel replay run here; for the project manager) |
| "41 general declarations followed by 29 substitutions or data checks." | AGREE AFTER CORRECTION (C9) |
| The register table | AGREE, except the 3.10 row's "c7" for `upAnti` (C2) and the colour row's missing IMPORT for `freeColour` (C4) |
| The STOP paragraph | AGREE |
| "the installed `AntiParityDecide` object predates those declarations" | AGREE for Codex's folder (`patterns_codex` olean of 30 Nov 21:30, source 22:27); in `patterns_codex2` the built object (1 Dec 05:52) holds them, so the next edition cites them (C3) |
| Note 2.1, 2.2, 2.4, 2.5, 2.7, 2.8, 2.9 | AGREE |
| Note 2.3: "The absolute minimum is the unit circle in the first mode." | AGREE AFTER CORRECTION (C10): the carrier is over every share list with a nonzero integer total |
| Note 2.10: "Charge and energy alone leave readings one, four and five indistinguishable." | AGREE AFTER CORRECTION (C3): reading five's output is reading one's by the map used |

## 4. Empty derivations and emptiness of hypotheses

**Results put in by a hypothesis or a definition** (each is labelled correctly except where a correction is named):
- `upAnti`, conjuncts 4 to 6 (`line = 1/3`, `antiLine = −1/3`, `index true = 1`): UP-N1 restated; no electric hypothesis is used (K6). C2.
- `freeColour`: the derivative of a function that does not depend on R; the zero enters with the Form, which has no separation argument (K7). C4.
- `branchTotals`, `bothBranches`: the result is A3 applied after ROLLS-OCCUR; that is the intended form (the Collapse's workings are out of scope), and the docstring should say so (C5).
- `calibration`: CU-P02/P13 rearranged.
- `freeSearch`, `leeThirds`: the content is the observed window; the derivation is 0.15 < 1/3.
- `flavour` (first conjunct), `transition`, `redistribution`, `reverseShift`: ring identities.
- `residual`, `roster`: the hypotheses rename the frozen roster functions; the content is the frozen check.

**Are the hypotheses met by a member of each class?** Yes for every declaration with physical hypotheses: `upAnti` (K4: μ = 1, X = (1, 0), V = (0, 2/3), s = 1, the reading-1 partner, UP-N1's labels); `spin` and `admission` with `complete` true (K5: Q = s = 1, J = s = 1); TRIP-PHASE (the geometric trip family amp n = uⁿ with u = e^{iA/s} ≠ 0); `deltaInverse` (N = 3, u = 2/3, d = −1/3, Q k = 2 − k; recomputed); `endpoint` (one whole with B = sign, E = E_p, K = 0, `admitted` true); `upReadout` (any amplitude list, with s set to 3/2 of the mode's circulation). `pulseFromCertificate` is met exactly when the open leaf `pulse_approx` holds: that is the GAP.

## 5. The proof gate (G1 to G10)

- **G1 (claim):** every declaration names its SPEC point or card. Passes.
- **G2 (not already proved):** 13 declarations are citations of frozen or library results (R in 3a); they add no proof and need none. Four new statements repeat library ones and should cite them: `branchTotals` (its instance is `collapse_keeps_of_conservation`, K1), the explicit decoders in `reversals` (K3), `placement` (a re-indexing of `mode_floor_le_energy`), the helper `third` inside `unitRatio` (the first clause of `Confinement.electric_thirds`). `unitRatio`, `noPartReading`, `coherent`, `sameMode`, `capacity`, `countBound`, `smallest` widen library statements; they pass.
- **G3 (general; the number test):** `upReadout` and `upAnti` fix the value 2/3: instances, not general (C1, C2). `contentInverse` fixes two types and two wholes (general form: an invertible k-by-k content matrix). The cited `fixed_action_image` in `minimum` fixes three entries (general form: every N ≥ 2, shown in 3a row 4). The seven spaces (`Fin 7`) are the approved Geometry's number of internal spaces, not a chosen case. The 3 in `unitRatio` and the 1/3 denominators are SA-8's thirds (an anchor), and s = 1 is a unit choice. No approximation anywhere.
- **G4 (no special place):** no L and no region; passes.
- **G5:** no objection is answered.
- **G6 (not weaker):** the widened `capacity` and `countBound` replace the frozen SPECIFIC `capacity` and `annihilation_count` only once those are shown as their instances: K2 does it for the annihilation bound; for `capacity_goal`, the instance needs the partitions of the part sums 1 and 2 (recomputed: q = 1 gives {1} for C ≤ 2 and {1}, {2, −1}, {1, 1, −1} for C = 3). C7.
- **G7 (needed):** every new general statement carries a SPEC line; the four G2 repeats above are not needed once cited.
- **G8 (reported):** the draft's line tallies declarations, not the gate's N, S, W, T. By my tally: N = 26 new general statements (one of them, `residual`, a constraint check), 13 citations, S = 0, W = 31 (29 instances plus `upReadout`, `upAnti`), T = 0. The SPEC said N = 0 ("Proves here: nothing new until A11") and W = 27: both differ, and every W waits for the author's yes by name (SPEC d2). C9.
- **G9, G10:** no physics proof is written; this check carries G1 to G9.

## 6. Strength, reframing, rule 14, words

- **Nothing weakened.** Each statement was compared with its SPEC line: no statement is weaker, no UNTRACED premise is relabelled DERIVED (the AXIOM labels follow msg_1047 as the SPEC directs), no result is moved behind an added condition. One hypothesis is used without being named: the active reversal on the old coordinates in reading 5 (C3). Two places say more than the carrier: `upAnti` calls three restated labels DERIVED (C2), and note 2.3's "absolute minimum" drops the nonzero integer total (C10).
- **Reframing or refuting:** none found. The draft concludes nothing against a statement of the theory; its "cannot" results (a lone share fails its whole-turn test; no separate up spin over every subdivision; the empty proton endpoint set) each list their premises, and none rests on general relativity.
- **Rule 14:** no word of the forbidden list ("wrong", "refutes", "contradicts", "disproves", "fails") in the reply's prose or the docstrings. Appendix C states the established readings as IMPORT and names part of what agrees ("SA-8 reproduces its charge assignments on its contents and anchors"; carrier `nucleons`, `deltaInverse`) and the extension ("The transform also distinguishes preparations of equal whole charge"; carrier `proton_spectra`). For additive spins, confinement and CPT pairing it gives labels, not bridge then extension. Appendix C is a block on established physics, which the division gives to Claude: it is rewritten by Claude at the build, from the SPEC's block.
- **The author's words:** msg_112 (16 November 2026) and msg_886 (30 November 2026) are quoted exactly (compared with `chris_words\`), each labelled HINT.
- **Full precision:** G is carried as printed, (6.67430e-11, 0.00015e-11) as exact rationals; h and e exact; ħ in erg s exact through 2π. The uncertainty of G is stored but not used in `registry` (C8). No rounded number enters a calculation of the draft.
- **Words:** "parameters" (line 23) where the project says "constants"; "Separation is a free external parameter" (line 163) means a variable. "count" appears only for numbers of charges and baryon number, which is allowed. No "mass", "process", "field", "rule", "horizon", "at rest", "pull".

## 7. Corrections (id, place, old words, new words, why)

- **C1.** `QuarkUp.lean` line 55. Old: "§§2.1–2.3. DERIVED on EL. Read a mode of any tagged whole holding an up share." New: "Instance of `electric` (`signed_cosine_readout_goal`) at the SA-8 share (2/3)s. §§2.1–2.3. DERIVED on EL. Read a mode of any modal datum whose mode k carries (2/3)s." Why: the number test (G3); the statement holds for every share value through `electric`; it belongs under W.
- **C2.** Line 542. Old: "§§3.2–3.5, 3.10, c7. DERIVED on the stated preparation. hRead is UNTRACED AS-P03 (charge decoder); hPartner is UNTRACED AS-P11. hUp is the SA-8 assignment of this mode to the prepared whole. hLabel is UNTRACED UP-N1." New: "Instance of `reversals` (reading 1) at the SA-8 share (2/3)s. §§3.2–3.5, 3.10. Conditional on AS-P03 (hRead) and AS-P11 (hPartner), both UNTRACED: which reversal reading is physical is not yet understood. The conjuncts `line = 1/3`, `antiLine = -1/3` and `index true = 1` restate UP-N1 (UNTRACED); they are not derived here." Why: G3; K6; card c7 is stopped by the draft's own STOP.
- **C3.** Lines 388 to 390. Old: "On reading 5 the old readings factor through the projection. The extra coordinate can take any value." New: "On reading 5 the old coordinates are mapped by the active reversal `Reversal.electricD` (AS-P03–P09, UNTRACED) and the old readings factor through the projection, so reading 5 gives reading 1's (−q, +E) with the extra coordinate free; how the extra negative direction acts on the old data is not yet understood (SPEC 3.10 (5))." And in the next edition cite `ParticlePatterns.AntiParityDecide.continued_real_clock`, `hermitian_real_clock`, `continued_joint_clock` and `spectator_readout` in place of the local definitions (they are the same definitions, K3). Why: a hypothesis used without its name (T2, "a hypothesis added"); G2. The same applies to note 2.10.
- **C4.** Line 535. Old: "§§2.4–2.5/a6. DERIVED on CC-P01–P03 for any finite family of separately prepared free colour waves. R is arbitrary. The Form has no separation variable." New: the same, followed by "The zero enters with the Form: CC-P01–P03 (UNTRACED) give the colour energy no separation argument. Reading the separation derivative of the energy as a force is IMPORT (a gradient of an energy), comparison only, until rederived through the offset of the centre of the density." Why: THEORY_COMMON 5; SPEC PORT 8; T1 point 7 (where the result enters).
- **C5.** Line 241. Old: "This is ConservationAxiom.collapse_keeps_of_conservation with the total explicit." New: "`ConservationAxiom.collapse_keeps_of_conservation` is its instance with X = Fin n → ℂ, total = wtotal, roll = Roll passes. The physical step is A3 itself; nothing about how the Collapse works is used or derived." Also name, for each conserved total, which of A3.1 to A3.4 it is (A3.1 for the amount of energy, A3.4 for momentum) and the observer who reads it. Why: the old sentence calls two different statements the same; K1 shows which way the instance runs; registry 2.1; T1 point 1 (every use of conservation says which of A3.1 to A3.4 it is).
- **C6.** Line 80 (`minimum`), add: "The cited `Composition.fixed_action_image` is fixed at three entries; the same equivalence holds for every number of entries N ≥ 2." Line 89 (`contentInverse`), add: "Number test: two share types and two wholes; the general statement is an invertible k-by-k content matrix." Why: G3 (the number test), flagged rather than changed.
- **C7.** After `countBound`: add the frozen `Targets.Wholes.annihilation_count_goal`'s second clause as an instance (K2's proof can be copied), and add `Targets.Wholes.capacity_goal` as an instance of `capacity` with the partitions of 1 and 2. Why: G6, and the author's msg_1198 (a specific proof is replaced by the general one and then scrubbed).
- **C8.** Line 783. Old: "Instance of `constants`. c5, IMPORT CODATA 2022 central G in m³ kg⁻¹ s⁻²." New: "Instance of `constants`, at the central value. c5, IMPORT CODATA 2022 G, 6.674 30(15) x 10-11 m3 kg-1 s-2: `anchorCoordinates` and `constants` hold for every g, so every value inside the printed standard uncertainty is covered by the general statement." Why: rule 11 (the uncertainty is carried, not dropped).
- **C9.** Line 21 and the reply's paragraph 2. Old: "G8: 41 general declarations followed by 29 substitutions or data-check declarations (including one open endpoint)." New: "G8: N = 26 new general statements (one a constraint check, `residual`), 13 citations of frozen or library results, S = 0, W = 31 worked examples (29 instance declarations and `upReadout`, `upAnti`), T = 0. Each worked example waits for the author's yes by name (SPEC d2)." Why: G8.
- **C10.** Reply note 2.3. Old: "The absolute minimum is the unit circle in the first mode." New: "Over every share list with a nonzero integer total, the least energy is one unit circle in the first mode." Why: the carrier's condition (`least_energy_whole_goal`) stays in the sentence.
- **C11.** Line 23. Old: "The constants of a selected Form are parameters throughout the general calculations." New: "The constants of a selected Form stay free throughout the general calculations." Line 163. Old: "Separation is a free external parameter." New: "Separation is a free external variable." Why: words.

## 8. Not yet understood (exact statements)

1. Whether the joint closing (D-JOINT) holds for a same-preparation history, and the primitive electric ratio m from the Geometry (c9). The draft proves that closing is equivalent to the six spectator factors having the inverse electric product in one admitted preparation, and that the thirds' integrality test holds exactly when 3 ∤ m.
2. Which reversal reading is physical, and how reading 5's extra negative direction acts on the old data.
3. The validated trajectory for `pulse_approx` (pure mathematics).
4. Whether the spin space has a distinguished decomposition into parts (as the electric transform has modes). `noPartReading` covers the parts as every additive subdivision; a part reading given by a transform on the spin space is outside its class.

## 9. For the project manager

- **Findings on the SPEC, not the draft.** S1: SPEC 2.5 and its Part F sentence "no reading of the whole's spin wave gives the up part a spin of its own" omit the carrier's quantifier; the carrier (`whole_wave_no_separate_up_spin`, `noPartReading`) holds over every subdivision of the whole into parts, and the sentence keeps that condition (THEORY_COMMON 5: never stronger than the carrier). The draft's own note 2.5 keeps it. S2: SPEC 2.4 "the searches for free thirds find none" needs the correction CHECK-DRAFT-PATTERN-CHARGE gave its 2.8 (C9 there): Lee et al. 2002 report that Halyo 2000 "found 1 drop with a qr of about 0.29 e". The draft's `leeThirds` is limited to Lee 2002's window and agrees with its source. S3: the SPEC's W = 27 and N = 0 differ from the draft's (C9).
- **Not done here:** the kernel replay the reply reports for `Quarks.Up.Constants`, `Anti`, `Export` (card c3); the moves of c1 and the relabelling of c2 (repository work).
- **For Codex:** the GAP `pulse_approx` (a validated trajectory with residual and endpoint bounds; pure mathematics); the instance of `capacity_goal` (C7).
- **For Claude:** Appendix C (a block on established physics) and point 2.6.

## 10. For the author

Nothing to ask. Things to know: the draft stops exactly at your open questions A5 (the spin sixths), A11 (one general construction or not), B3 (the hold on particles) and A7 (what small is); it proves 26 new general statements around them, and it carries 31 worked examples, none of which goes into a document without your yes by name.
