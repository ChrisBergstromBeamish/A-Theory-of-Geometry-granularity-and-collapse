**State, Sat 5 Dec 2026, 21:49 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read. GR_PROMPT.md read (the draft uses A3 in D-6 and D-2; it contains no general relativity: a2 is stopped). Read: the brief (`specs\SERIES_WAVE_1_MESSAGES.md`, COMMON and "Added 21:36 PST"), the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `SERIES_STAGE_BRIEFS_2026-12-04.md`, PREMISE_RULE, PROOF_GATE (whole), the example report `docs\quark-up\reviews\CHECK-DRAFT-QUARK-UP.md`, `docs\collapse-decay\SPEC.md` (whole), the deriver's brief `codex_tasks\DRAFT_COLLAPSE_DECAY.md` and the headings and task part of `codex\draft_collapse_decay\MESSAGE.md`, the draft `CollapseDecay.lean` (whole) and `CODEX_REPLY.md` (its prose and its output block; the code block compared byte for byte), and in the patterns root the definitions and statements the draft calls (`Decay.lean` lines 1 to 215 and 705 to 886, `ConservationAxiom.lean` whole, `CollapseAxiom.lean` 290 to 400, `DefinedOptions.lean` 100 to 240, `OddsJoin.lean` whole, `Momentum.lean` 140 to 175, `TotalsKept.lean` 140 to 270, `Chances.lean` 40 to 60), WORDS lines 11 to 29, the PDG listings on file for a5. About 3 000 lines. Not reread here: the Iron Man protocol and the article template (not needed for a draft check).
**Headline.** The draft compiles in my own copy: exit 0, 37 theorem declarations, all 37 on `propext`, `Classical.choice`, `Quot.sound` only, no `sorry`; the axiom lines are identical, line for line, to the reply's. **Verdicts on the 37: 24 AGREE, 13 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.** **The one STOP (a2, general relativity) is right by our rules and stops nothing else.** **Main finding (C1, new, with a Lean proof):** the library's reading of A3 together with ROLLS-OCCUR, which the SPEC prescribes and the draft uses as written, forces every conserved reading to be zero at every option as soon as one option passes (K1). So D-6, both halves of D-2 and four instances are true but carry only zero totals: D-2 (i) reduces to "no passing option splits" (K3). With ROLLS-OCCUR taken at the parent's own wave (a weaker hypothesis, implied by the drafted one), the same proofs go through and the class has members with a nonzero conserved total and a blocked separating option (K4 to K6). Codex named this point as its open item 1; it is stronger than "requires checking". The same reading sits in the library (COL-14) and in other drafts: for the project manager. Nothing of the theory is weakened by the draft. Next: the project manager.

# CHECK-DRAFT-COLLAPSE-DECAY: the independent check of Codex's draft of `collapse-decay`

## 0. What was checked, and how

- **The draft:** `docs\collapse-decay\codex_draft\CollapseDecay.lean` (sha256 `469143f4…d42e`, identical to `LEAN\patterns_codex\Drafts\CollapseDecay.lean` and to the code block of `CODEX_REPLY.md`), against `docs\collapse-decay\SPEC.md`.
- **Compiled:** a copy in `LEAN\patterns_codex2\check_collapse_decay\CollapseDecay.lean`, with `lake -d LEAN\patterns env lean check_collapse_decay/CollapseDecay.lean` run from `LEAN\patterns_codex2\` (11 s; exit 0; output `run1_output.txt`). The `-d patterns` form was needed, as Codex found: `patterns_codex2` has no built `TotalsKept`, `OddsJoin` or `Momentum`, and `patterns_codex` has none of `ConservationAxiom`, `TotalsKept`, `OddsJoin`, `Momentum` (checked; Codex's claim AGREE). In `patterns` every olean used is newer than its source. Free memory 13.3 GB; one Lean process at a time; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`.
- **The checker's scratch statements:** `CollapseDecayCheck.lean` (the draft plus twelve statements K1 to K7 at its end), compiled the same way: exit 0, all twelve on the three standard axioms (`check_run.txt`).
- **Recomputation:** `recompute.py` (exact fractions; mpmath at 50 digits): 20 checks, 0 FAIL (`recompute_output.txt`). All in the folder above.

## 1. The premises audited first (T1 point 1)

**Premise table** (the draft's labels, then mine where they differ).

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| `initial`, `loss` (S₀ = 1; S_k − S_{k+1} = p_k S_k) | D-1, D-8, instances | "define survival and the conditional split share" | right (SPEC: DEFINITION) |
| μ ≥ 0, Σμ = 1, p ∈ [0, 1]; `rangeP`, `nn`, `partition` | `survival_mixture`, `channel_shares` | probability bounds | right (mathematics) |
| A3 as `Conservation Occurs Conserved` | D-6, D-2, `supported_family_total`, three a4 instances | axiom of the theory; per-roll reading UNTRACED | label right; **which of A3.1 to A3.4 is not said** (C4) |
| ROLLS-OCCUR as `RollsOccur passes Occurs` (every roll from EVERY input vector occurs) | same | registry 2.1; formal reading UNTRACED | label right; **with A3 it forces every conserved reading to zero (K1); also on normalized inputs only, one value at every option (K1b)**. C1 |
| DAUGHTER-PARTITION, DAUGHTER-READ (`owner`, `daughterTotal`, `familyReading`) | D-6, D-2 | UNTRACED | right |
| ChanceMerge, ChanceNonneg, ChanceCertain | D-2, `split_at_collapse`, `zero_split_iff_unoccupied` | UNTRACED | right |
| `support` (the odds' bins occupied exactly where the face wave is) | D-2 (i), (ii), `stable_parent` | UNTRACED registration | right; **not in the SPEC's card**, but it widens the card (any bin registration with the face wave's support) and is derived for coordinate bins (`face_bins`, used in K6); not a weakening |
| OCCUPY (`occupy`) | D-2 (ii) | UNTRACED | right (SPEC 3.4 (ii)) |
| `sound` (positive outputs supported and candidates) | `split_at_collapse` | UNTRACED registration | right (the library's own hypothesis) |
| w > 0 (`hw`) | D-3 and instances | "CurvedOdds' domain" | right; the SPEC's a1 question "whether the class admits w = 0 anywhere" is not answered by the draft (it is Claude's a1); (i) fails at w = 0 (recompute) |
| REGION-ACTION; P-AA-SAMPLE | `passing_odds` | UNTRACED | right |
| COLLAPSE-FORM (`phaseMap`), GEO-X-20 | `phase_share`, `roll_share`, `phase_totals` | UNTRACED | right |
| The Roll form (X-14) | `roll_share` | UNTRACED, X-14 | right, but X-14 is NOT FIXED (ALARM 2, with the author; msg_992); **one premise unnamed: SAME-LABELS** (the next collapse's options, split set and factors are the previous ones, its input the outcome turned in phase only). C5 |
| C2 (prose); `hExt`, `c2`, `reading` | `external_occupation` | HINT; UNTRACED readings | right; the conclusions are the hypotheses restated (C6) |
| `cutoff`, `ordered` (epochs chronological, finitely many up to u) | `own_survival_counts`, `first_epoch` | mathematics on the epochs | right; the epochs are inputs ("in one clock cycle", HINT; the cycle per space TM-5/TM-12 not yet understood: the draft's Appendix D says so) |
| measurability; `conditional` | `forget_label`, `first_channel_law` | mathematics; DEFINITION | right |
| one share at every collapse; equal spacing; a Poisson number of collapses | instances, `rate_anchor` | UNTRACED | right |
| C-LIFT, C-DOMAIN, C-END; `tag` | `analyser_lifetime`, `tagged_channel` | UNTRACED | right (SPEC 3.1 (I)) |
| LT-P14, the comparison exponential | header | IMPORT, supplies no premise | right |
| a5 values (MuLan, UCNτ, Nico, Rossi–Hall, BESIII, aCORN, OPAL, PIENU) | register comment | IMPORT (evaluated); OBSERVED for registered counts | right; see section 2 |
| msg_908 | header | HINT | right; quoted exactly (`chris_words\msg_908_2026-11-30_…txt`, line 3) |

**Law list.** A3 and registry 2.1 (axioms of the theory, not laws to review). Their formal readings: `Conservation` (per roll) and `RollsOccur` (UNTRACED), whose conjunction is degenerate (K1): on the law list with C1. The three chance premises; OCCUPY; DAUGHTER-PARTITION, DAUGHTER-READ; COLLAPSE-FORM; the Roll form (X-14); SAME-LABELS (new, unnamed in the draft); REGION-ACTION, P-AA-SAMPLE; one share at every collapse, equal spacing, the Poisson number; C-LIFT, C-DOMAIN, C-END (all UNTRACED); LT-P14 (IMPORT, comparison only). No premise of general relativity is used. No older document of this project is a source in the Lean (the page's LT-V5 and LT-V7 are named as HINT and IMPORT forms); the first paper appears nowhere.

## 2. The STOP line and the reply's open items

| Item | Verdict |
|---|---|
| STOP: "a2 is general relativity (the division)" | **Right.** SPEC D-5: "Q1 yes: Claude"; the deriver's brief asked for exactly this line. It names what stops (3.6, D-5, block E2); nothing else is stopped: the own-clock survival (3.3) is drafted and exported, as the reply's note 3.6 says. |
| GAPs | none; no `sorry` (my compile) |
| Open item 1: "`RollsOccur` quantifies over every input coefficient vector, including unnormalized vectors … requires checking the domain of the preparation" | **Right, and stronger than stated.** It is not a domain to check: with it and A3, every conserved reading is zero at every option once one option passes (K1: input 2·e_j, outcome e_j gives q_j = 4 q_j; then input e_j + e_i gives q_i = 0). Restricting to normalized inputs does not repair it: every conserved reading then takes one value at every option (K1b, inputs (3/5)e_j + (4/5)e_i), so `incompatible` is false for every normalized parent wave. The repair is ROLLS-OCCUR at the parent's own wave (C1; K4 to K6). |
| Open item 2: a5 partly verified | **Right.** Checked against the PDG RPP 2026 listings on file (`LEAN\patterns\quarks\evidence\census-ed2\work\text\`): MuLan (WEBBER 11) 2.1969803 ± 0.0000022 μs, agrees (the listing marks it superseded by TISHCHENKO 13, PR D87 052003, 2.1969803 ± 0.0000021 ± 0.0000007 μs, 1.6 × 10¹² μ⁺ events: for a5); UCNτ (GONZALEZ 21) 877.75 ± 0.28 +0.22 −0.16 s, agrees; NICO 05 886.3 ± 1.2 ± 3.2 s, OPAL 2.4948 ± 0.0041 GeV (4.57M events) and PIENU 1.2344 ± 0.0023 ± 0.0019 × 10⁻⁴, present with every printed digit (the extracted text offsets the columns of the first two). Rossi–Hall, BESIII α₋, aCORN a, the sample sizes, Rutherford and Bailey: not rechecked (no local source found here). No value is rounded; Bailey's numbers are left out rather than taken from memory (rule 11 kept). |
| "CHECK-DECAY … is also outstanding" | right: that is the check of a1's derivation, not this one |

## 3. Verdicts, one per declaration, with the class each is shown for

Gate column: G = GENERAL (new), R = a citation of a library or Mathlib result (no new proof), I = INSTANCE (the gate's W). "K1" marks a statement whose conserved totals are all zero on the drafted hypotheses.

### 3a. The 25 declarations the draft calls general

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 1 | `survival_product` | D-1, 3.3, 3.4 | every real sequence of shares p_k and every S with S₀ = 1 and the conditional loss; no bound on p needed | G | AGREE (recomputed) |
| 2 | `survival_mixture` | D-1 | every finite family of histories with μ ≥ 0, Σμ = 1, every share in [0, 1] | G (the card's class; the measure form of 3.3's definition is not carried: section 9) | AGREE |
| 3 | `daughter_balance` | 3.7 | every grouping `owner` of the modes into daughters, every reading q, every b, c with equal totals | R (`sum_daughterTotal` plus the hypothesis) | AGREE |
| 4 | `decay_totals_of_conservation` | D-6 | every grouping, every conserved reading, every roll; on A3 with universal ROLLS-OCCUR | G; **K1** | AGREE AFTER CORRECTION (C1, C4) |
| 5 | `supported_family_total` | a1, 3.4/3.7 | every family of daughter readings, every passing occupied option | R (`face_condition_of_conservation` at q := `familyReading read`); **K1** | AGREE AFTER CORRECTION (C1) |
| 6 | `stable_of_no_separating_option` | D-2 (i) | every event on k options, every bin registration B with the face wave's support, every chance function on the three premises | G; **K1, K3** | AGREE AFTER CORRECTION (C1) |
| 7 | `split_share_curved` | D-3 | every finite set of options, every a ≥ 0 with Σa > 0, every w > 0, every subset T | G (recomputed: 3 000 exact cases) | AGREE |
| 8 | `channel_shares` | D-8 | every survival sequence, every finite set of channels with q ≥ 0 partitioning p ≤ 1 | G (recomputed) | AGREE |
| 9 | `stable_iff_no_separating_option` | D-2 (ii) | as row 6, with OCCUPY | G; **K1** (`occupy` becomes "the wave occupies every passing option") | AGREE AFTER CORRECTION (C1) |
| 10 | `produced_family` | 3.1 | every event, granularity, test, boundary, history and family | R (`Candidate` fields and `one_or_several`) | AGREE |
| 11 | `space_dimension` | 3.1, X-4 | every granularity, test, boundary, time, history and family | R (two library equivalences) | AGREE |
| 12 | `passing_odds` | 3.2 | the class of `OddsJoin.filtered_odds` | R (an alias; its docstring says DERIVED: it is a citation) | AGREE (gate note) |
| 13 | `split_at_collapse` | 3.2 | every event on k options and every bin registration, on the chance premises and `sound` | R plus one application (COLLAPSE-1's odds; curvature enters through the bins on REGION-ACTION, `filtered_odds`) | AGREE |
| 14 | `face_bins` | a1 | every face wave, every option | G (one `simp`) | AGREE |
| 15 | `successive_shares` | a1, 3.3 | every two finite option totals with positive sums | R (Mathlib's `div_eq_div_iff`) | AGREE (gate note) |
| 16 | `phase_share` | a1, 3.3 | every split set, factors, phases and wave | G (from `normSq_phaseMap`) | AGREE |
| 17 | `roll_share` | a1, 3.3 | every Roll outcome whose occupied option is outside T, every factors and phases, the next collapse on the same labels | G, conditional on X-14 and SAME-LABELS | AGREE AFTER CORRECTION (C5) |
| 18 | `external_occupation` | a1, 3.4 | every wave on places × internal values, every option read at one place | G, empty (C6) | AGREE AFTER CORRECTION (C6) |
| 19 | `own_survival_counts` | 3.3 | every history measure, shares in [0, 1], epochs whose cut at u is the first count(h) | G (recomputed) | AGREE |
| 20 | `forget_label` | 3.8 | every measurable projection and measurable event | R (Mathlib's `Measure.map_apply`; SPEC 3.8 says "No card (G2: the definition carries it)") | AGREE (gate note) |
| 21 | `partition_channels` | 3.8 | every finite split set and channel labelling | R (Mathlib's `Finset.sum_fiberwise`) | AGREE (gate note) |
| 22 | `first_channel_law` | 3.8 | every probability measure on histories, every first-split labelling with measurable events | G (recomputed on exact finite spaces) | AGREE |
| 23 | `first_epoch` | 3.3 | every epoch sequence and split indicator; the second clause for chronological epochs | G | AGREE |
| 24 | `zero_split_iff_unoccupied` | 3.4 | every event and bin registration on the chance premises | G; no conservation needed: the clean content of stability | AGREE |
| 25 | `rate_anchor` | a5, TM-10 | the Poisson instance: every r p > 0 and every rescaling s > 0 | **I** (its class is the Poisson instance) | AGREE AFTER CORRECTION (C3) |

### 3b. The 12 instance declarations

Every docstring begins "Instance of"; I checked that each proof applies the statement it names.

| Declaration | Instance of | Class (the substitution) | Verdict |
|---|---|---|---|
| `constant_share` | `survival_product` | p_k = p | AGREE AFTER CORRECTION (C7: it is the library's `survival_attempts`, word for word) |
| `regular_epochs` | `survival_product`, `survival_ticks` | p_k = p < 1, epochs (k + 1)Δ ("the first opportunity is at Δ") | AGREE (recomputed at 50 digits; see S1 on the SPEC) |
| `poisson_epochs` | `survival_product`, `poisson_clock` | p_k = p, a Poisson number of mean r u | AGREE (recomputed) |
| `constant_channels` | `channel_shares` | constant q_f, 0 < p ≤ 1 | AGREE (recomputed) |
| `phase_totals` | `daughter_balance` | c = phaseMap θ b | AGREE AFTER CORRECTION (C7: it is the library's `decay_totals_kept`) |
| `one_option` | `split_share_curved` | T = {i} (the card's test; the form of ODDS-2's `odds_gt_flat_iff`) | AGREE |
| `two_preparations` | `split_share_curved` | normalized first odds, relative factor at the second | AGREE |
| `no_split_lifetime` | `first_epoch` | no split at any epoch | AGREE |
| `analyser_lifetime` | `first_epoch` | every output one packet | AGREE AFTER CORRECTION (C8) |
| `energy_closed` | `supported_family_total` | ≠ specialized to <; **K1**: `excess` reads 0 < 0, never met | AGREE AFTER CORRECTION (C1, C8) |
| `tagged_channel` | `supported_family_total` | two daughters; **K1**: 0 + 0 = 0 | AGREE AFTER CORRECTION (C1, C8) |
| `stable_parent` | `survival_product` with D-2 (i) | **not an instance**: every parent, options and bins changing from collapse to collapse; **K1** | AGREE AFTER CORRECTION (C1, C2) |

**Definitions.** `lifetime` (SPEC's U*, ∞ when no split): AGREE. `ownSurvival` (SPEC's S(u), as the infimum of partial products; equal to the product over the epochs up to u when the shares lie in [0, 1], which every theorem using it assumes): AGREE. `familyReading`, `incompatible` (SPEC 3.4's "carries some conserved total different from the parent's", the parent's total being `wtotal q b`): AGREE; meaningful only after C1 (K2). `atRisk`, `firstAt`, `firstChannel`: AGREE. `ensemble`: unused (C11).

### 3c. The reply's claims

| Claim | Verdict |
|---|---|
| "Lean checked all 37 theorems … only `propext`, `Classical.choice`, and `Quot.sound` … no `sorry`" | AGREE (my compile; identical output) |
| "25 general declarations, 12 instance declarations" | AGREE AFTER CORRECTION (C9) |
| "The supplied checkout lacks the compiled `ConservationAxiom` import" | AGREE (also `TotalsKept`, `OddsJoin`, `Momentum`) |
| "The only project file I changed was the draft." | NOT RECHECKED |
| The register table | AGREE, except rows D-6, D-2 (C1), `roll_share` (C5), `rate_anchor` (C3), `stable_parent` (C2), and the words (C10) |
| Notes 3.1, 3.2, 3.5, 3.6, 3.8 | AGREE |
| Note 3.3: "A surviving single-face roll gives zero split weight on those same labels after a phase turn." | AGREE AFTER CORRECTION (C5) |
| Note 3.4: "A passing, occupied face carries the parent's conserved totals." | AGREE AFTER CORRECTION (C1): on the drafted hypotheses those totals are all zero |
| Note 3.7 | AGREE AFTER CORRECTION (C1, C4) |

## 4. Empty derivations and emptiness of hypotheses

**Results put in by a hypothesis, a definition or a library line:**
- **K1 (the main one):** `decay_totals_of_conservation`, `supported_family_total`, `stable_of_no_separating_option`, `stable_iff_no_separating_option`, `energy_closed`, `tagged_channel`, `stable_parent`. On `Conservation` with the universal `RollsOccur` and one passing option, every conserved reading is zero at every option (K1), so the balance of D-6 reads 0 = 0, `incompatible` is false everywhere (K2), `blocked` holds exactly when no passing option splits (K3: D-2 (i) is then the trivial half of `zero_split_iff_unoccupied`), `occupy` becomes "every passing option is occupied", `excess` is never met. With no passing option, no roll exists and `live` fails. C1 removes this.
- `external_occupation`: both conclusions are the hypotheses (`hExt` by function extensionality; `c2` through `reading`). C6.
- `analyser_lifetime`, `no_split_lifetime`: the empty infimum; `packet` puts in "never two daughters".
- `face_bins` (`simp`), `successive_shares` (cross-multiplication), `passing_odds` (alias), `daughter_balance` (a library sum and the hypothesis), the second conjunct of `rate_anchor` (`field_simp`).
- `constant_share`, `phase_totals`: library statements restated (C7).

**Are the hypotheses met by a member of each class?** After C1, yes for every declaration: K5 builds a two-option member (the parent's wave on option 0; option 1 splits into two daughters; one conserved reading with values 1 and 2; `Occurs` the rolls from the parent's wave), shows `Conservation`, ROLLS-OCCUR at the parent's wave, and `incompatible` at the separating option, and shows that NO `Occurs` gives `Conservation` with the universal `RollsOccur` for that reading; K6 applies the corrected D-2 (i) to it with coordinate bins (`face_bins`) and the chance function id: split share 0, with `blocked` met non-trivially. Before C1: met only with zero conserved readings, or none.

## 5. The proof gate (G1 to G10)

- **G1 (claim):** every declaration names its SPEC point or card. Passes.
- **G2 (not already proved):** nine declarations are citations (R in 3a): they add no proof. Two restate library statements under new names: `constant_share` (= `Decay.survival_attempts`) and `phase_totals` (= `TotalsKept.decay_totals_kept`); each is welcome as the proof that the library statement is an instance of the general one (msg_1198), and should say so (C7). `one_option` is the card's test (the form of `odds_gt_flat_iff`, ROOT-G).
- **G3 (general; the number test):** `rate_anchor` is the Poisson instance (C3); `tagged_channel` fixes two daughters (an instance, C8); `stable_parent` is general, not an instance (C2). The "2" in `2 ≤ count` is the definition of a separating outcome (passes). `survival_mixture` is over finite families of histories, the card's class. No approximation anywhere.
- **G4 (no special place):** no L, no region; every share may depend on every body (nothing assumes isolation). Passes.
- **G5:** no objection is answered.
- **G6 (not weaker):** each card statement carries at least its SPEC line; C1's hypothesis is weaker than the drafted one (K4a), so every corrected statement is stronger. `stable_parent` and `channel_shares` widen the SPEC (options changing with the collapse; convergence included).
- **G7 (needed):** `ensemble` is unused (C11); `analyser_lifetime` and `tagged_channel` are not needed once a4's sentences cite `first_epoch` and `supported_family_total` (C8); `forget_label` is a Mathlib line where the SPEC wanted no card.
- **G8 (reported):** the draft says "25 general theorem declarations including library calls, 12 instance declarations, zero worked examples". By my tally: N = 16 new general statements (the cards D-1, D-2 (i), D-2 (ii), D-3, D-6, D-8 as `survival_product`, `survival_mixture`, the two stability theorems, `split_share_curved`, `decay_totals_of_conservation`, `channel_shares`; and `face_bins`, `phase_share`, `roll_share`, `external_occupation`, `own_survival_counts`, `first_epoch`, `zero_split_iff_unoccupied`, `first_channel_law`, `stable_parent`), 9 citations, S = 0, W = 12 (11 instance declarations and `rate_anchor`), T = 0. The SPEC said N = 5 or 6: the nine extra statements each carry a SPEC line (a1's obligations, 3.3's definitions, 3.4, 3.8). Every W waits for the author's yes by name (SPEC d3). C9.
- **G9, G10:** no physics proof is written; this check carries G1 to G9.

## 6. Strength, the author's words, rule 8, the pull, rule 14, words

- **Nothing weakened.** Each statement was compared with its SPEC line: none is weaker, no UNTRACED premise is relabelled DERIVED, no result is moved behind an added condition. The one added hypothesis, `support`, widens D-2 (any bin registration). The degeneracy of C1 comes from the SPEC's own prescription ("A3 as `Conservation Occurs Conserved` with ROLLS-OCCUR"), which the draft followed and flagged.
- **The author's words:** msg_908 is quoted exactly, labelled HINT. One result reads against his words: `roll_share` gives a zero split share at the next collapse, against his "Correct." of 27 November 2026 to "each has the same chance …". Its premises: the Roll form (X-14, NOT FIXED, ALARM 2, already with him; msg_992: "mark anything related to N5 as not solvable until de have fully defined N5") and SAME-LABELS (UNTRACED, unnamed in the draft). Under phaseMap the share is the same at every collapse (`phase_share`). Not a new alarm; C5 names the premises.
- **Rule 8:** the draft touches E1's premise (a constant chance per unit of the parent's time): `survival_product` gives survival Π(1 − p_k) for every sequence of shares, the exponential being its instance with one share at evenly spaced collapses (exact at each collapse, constant between) or with a Poisson number (every time). The header says the comparison exponential supplies no premise. The observation that could decide is in the SPEC (E1): the ratio of decays in successive equal age bins of matched parents. The block itself is Claude's (a3).
- **The pull:** the "cannot"-type results (`zero_split_iff_unoccupied`, D-3 (i), `roll_share`) list their premises; none rests on general relativity. The only conclusion that agrees with a textbook law (the exponential) is an instance, not a result.
- **Point 8 (both directions):** every equivalence (D-1's, `survival_mixture`, D-2 (ii), D-3's two, D-8's ratio criterion, `space_dimension`, `zero_split_iff_unoccupied`) is proved both ways in Lean; my random members broke none.
- **Rule 14:** no word of the forbidden list ("wrong", "refutes", "contradicts", "disproves", "fails") in the reply or the docstrings. The reply names what agrees (the exponential from one share) as instances; the extension (Π(1 − p_k), shares that follow the curvature) is stated. Bridge then extension is Claude's to write (a3).
- **Full precision:** no number enters a calculation of the draft; the register prints every value with its printed uncertainty.
- **Words:** "mass" (a probability total, prose and variable names) on 11 lines, "weights" on 2 (plus the library name `weightedTotal`), "fit/fitted" on 5, "parameter" on 1, "record/recorded" on 6 (C10). `count` and `field_simp` are code names (allowed). No "process", "pull", "field" as a thing, "rule" (only the id `wf-born-rule`), "at rest", "horizon".

## 7. Corrections (id, place, old words, new words, why)

- **C1.** `CollapseDecay.lean` lines 92 to 98, 109 to 114, 129 to 133, 244 to 250, 577 to 580, 588 to 591, 601 to 606 (every `occurs : RollsOccur passes Occurs`). Old: `(occurs : RollsOccur passes Occurs)`, with `face_condition_of_conservation passes Occurs Conserved ax occurs hq b` and `collapse_keeps_of_conservation … ax occurs hq b c roll`. New: `(occurs : ∀ c, Roll passes b c → Occurs b c)` (ROLLS-OCCUR at the parent's own wave b: registry 2.1's first clause with the dice clause; UNTRACED as a formalization), with the face condition `(keeps_on_every_roll_iff passes q b).mp fun c hc => ax q hq b c (occurs c hc)` and D-6's step `(keeps_on_every_roll_iff passes q b).mpr (that face condition) c roll`; the docstrings add: "ROLLS-OCCUR over every input vector would, with A3, make every conserved reading zero at every option (CHECK-DRAFT-COLLAPSE-DECAY, K1); it is taken here at the parent's wave only, which the universal form implies." Why: K1, K1b, K2, K3 (the drafted statements carry only zero totals); K4a to K4e (the corrected statements are stronger and compile with the draft's own proofs); K5, K6 (the corrected class has members with nonzero totals). The same correction for `CODEX_REPLY.md` rows D-6, D-2, `supported_family_total`, `energy_closed`, `tagged_channel`, `stable_parent`, notes 3.4 and 3.7, and open item 1 ("requires checking the domain" becomes "is degenerate with A3; taken at the parent's wave").
- **C2.** Line 597. Old: "Instance of `survival_product`. a4, electron and proton. At every epoch the geometry must establish blocked; neither complete geometry is on file." New: "§3.4, D-1 with D-2 (i) at every collapse. GENERAL: for every parent whose passing separating options are each incompatible with its conserved totals at every collapse (options, bins and wave may change from collapse to collapse), survival is 1 at every n. The electron and the proton are entries of a4's list (one sentence each, citing this theorem); neither complete geometry is on file." Move it to the general part. Why: G3, G8 (no case is fixed; it is 3.4's statement).
- **C3.** Lines 482 to 484; move `rate_anchor` to the instances. Old: "a5, TM-10. DERIVED. positive is the finite-mean domain of the Poisson law. scale preserves the fitted combination wherever both parameter pairs are admissible. MuLan's fitted mean and its uncertainty are IMPORT (see the source register)." New: "Instance of `poisson_epochs` (`poisson_clock`). a5, TM-10. DERIVED on one share at every collapse and a Poisson number of collapses (both UNTRACED). positive is the domain of a finite mean. Rescaling r by s and p by 1/s leaves r p, so the own-clock mean 1/(r p) fixes only the product r p, wherever both pairs of constants are admissible (p/s ≤ 1). The reported MuLan mean, 2.1969803(22) μs, is IMPORT (see the source register)." Why: G3; words.
- **C4.** Lines 88 to 90. Old: "hq selects a conserved reading (energy/momentum per A3, other conservations OBSERVED where anchored)." New: "hq selects a conserved reading: the amount of energy on the whole closed account in one named observer's units (A3.1, with A3.2 for every reading carried to that observer), momentum (A3.4), or another observed conservation (OBSERVED anchor)." Why: T1 point 1 (each use of conservation names which of A3.1 to A3.4); SPEC 3.7.
- **C5.** Lines 328 to 330, and reply note 3.3. Old: "a1, §3.3. DERIVED. roll is the Roll form (UNTRACED, X-14). On its occupied face a surviving outcome has zero split share on the same labels, also after any diagonal phase turn. Factors may be arbitrary." New: "a1, §3.3. DERIVED, conditional on the Roll form (X-14, NOT FIXED: ALARM 2, with the author; msg_992) and on SAME-LABELS (UNTRACED: the next collapse's options, split set and local factors are this collapse's, and its input is the outcome c turned in phase only, GEO-X-20). On these, a parent that survives one collapse has zero split share at the next. Through these two premises only, this reads against the author's "Correct." of 27 November 2026 (the same chance at every collapse); under phaseMap the share is the same at every collapse (`phase_share`)." Why: THEORY_COMMON 5 (a result that reads against the author's words lists its premises); T1 point 7.
- **C6.** Lines 342 to 345. Add: "Both conclusions are the hypotheses restated (`hExt` by extensionality, `c2` through `reading`): an empty derivation. It does not discharge D-2 (ii)'s `occupy`, which ranges over options that differ in internal values too." Why: T1 point 7 (where the result enters).
- **C7.** Line 493 (`constant_share`): add "The library's `Decay.survival_attempts` is this statement; here it is an application of D-1 (msg_1198)." Line 534 (`phase_totals`): add "The library's `TotalsKept.decay_totals_kept` is this statement." Line 284 (`passing_odds`): Old "DERIVED on ODDS-JOIN." New "Citation of `OddsJoin.filtered_odds` (no new proof)." Lines 378, 386, 313 (`forget_label`, `partition_channels`, `successive_shares`): add "Citation of Mathlib's `Measure.map_apply` / `Finset.sum_fiberwise` / `div_eq_div_iff`." Why: G2.
- **C8.** Lines 559 to 595. Remove `analyser_lifetime` and `tagged_channel` (a4's sentences cite `no_split_lifetime`/`first_epoch` and `supported_family_total`); keep `energy_closed` with the docstring: "§3.4/3.7. On the hypotheses of `supported_family_total`: a passing option whose daughters' summed reading of a conserved total exceeds the parent's total is unoccupied; with the amount of energy on the closed account (A3.1) such a channel is closed. The free and the bound neutron are entries of a4's list that cite it." Why: proof gate logic 2 (msg_1208: a case on the list gets one sentence and no proof of its own); SPEC a4; G7.
- **C9.** Line 19 and the reply's paragraph 1. Old: "G8: five in-scope cards, 25 general theorem declarations including library calls, 12 instance declarations, zero worked examples and zero toy calculations." New: "G8: N = 16 new general statements (the cards D-1, D-2 (i), D-2 (ii), D-3, D-6, D-8, and ten for a1, 3.3, 3.4 and 3.8), 9 citations of library or Mathlib results, S = 0, W = 12 (11 instance declarations and `rate_anchor`), T = 0. Each worked example waits for the author's yes by name (SPEC d3)." Why: G8.
- **C10.** Words. Lines 39, 41, 51, 60: "mass is normalization", `mass` → "total is normalization", `total`. Line 149: "raw wave weights a" → "raw wave shares a". Lines 152 to 153: "a positive-mass denominator when T has flat mass. At zero flat mass" → "a positive denominator when T has a positive flat share. At zero flat share". Line 313: "option masses" → "option totals". Lines 386 to 390: "partitions its mass", `mass` → "partitions its share", `share`. Line 447: "records a realized split" → "marks a realized split". Line 560: "empty records the absence" → "empty states the absence". Line 620: "an evaluated fit or corrected quantity" → "an evaluated or corrected quantity". Lines 624, 634: "The local record identifies" → "The local copy identifies". Line 635: "The original fit and errors require verification." → "The original evaluation and its uncertainties are not yet read at the source." Line 640: "Recorded event yields" → "Observed event yields". Line 641: "fitted Z width" → "evaluated Z width". Line 649: "record absorption" → "observe absorption". Line 654: "the normalized weights" → "the normalized shares". Reply rows: "weights" → "shares", "masses" → "totals", "the MuLan fitted mean" → "MuLan's reported mean". Why: WORDS (mass, weight, fit, parameter, record).
- **C11.** Lines 72 to 74 (`ensemble`): remove, or use it to state `survival_mixture` over a general history measure (the mixture is 1 at every n exactly when μ-almost every history has every share zero). Why: G7.

## 8. Not yet understood (exact statements)

1. Which formal reading of "the collapse occurs and rolls the dice" carries registry 2.1: ROLLS-OCCUR at the actual parent wave (C1's form, non-degenerate with A3) or over a stated class of prepared waves. Over every input vector it is degenerate with A3 (K1); over every normalized input it makes every conserved reading the same at every option (K1b).
2. SAME-LABELS: how the options, the split set and the local factors of the next collapse relate to those of the last one, under each outcome form of X-14. `roll_share` and `phase_share` give the two answers on SAME-LABELS; which holds is ALARM 2's question.
3. Whether the class of D-3 admits w = 0 at some option (where (i) does not hold): SPEC a1, not answered by the draft.
4. OCCUPY on options that differ only in internal values (the draft's Appendix D says so).

## 9. For the project manager

- **C1 reaches beyond this draft.** The same universal `RollsOccur` is in the library (`CollapseFromObservation\ConservationAxiom.lean`: `face_condition_of_conservation`, `collapse_keeps_of_conservation`, `faces_agree_of_conservation`, `conservation_axiom_needed_and_sufficient`; the Collapse object's COL-14 states it), in `ParticlePatterns\Handedness.lean`, in the quark-up draft (`branchTotals`, `bothBranches`; CHECK-DRAFT-QUARK-UP's C5 did not see it), in `patterns_codex\Drafts\CollapseFusion.lean`, and in the SPECs of collapse-fusion, particle-electron and space-charge. A Lean writer's task in the patterns root: add K4b's per-input face condition beside the library's (the universal form implies it, K4a, so every caller keeps compiling) and move the callers to it. Searched: `RollsOccur|ROLLS-OCCUR` with `unnormal|degenera|every input|vanish|normaliz` in TR and `patterns\reports`: only Codex's own open item. Catalog: "ROLLS-OCCUR over every input vector forces every conserved reading to be zero" → COL-14, MSG:956, MSG:963 (none records the degeneracy).
- **Findings on the SPEC, not the draft.** S1: 3.3 (I) "u_k = kΔ gives (1 − p)^{⌊u/Δ⌋}": with the index from zero the count of epochs up to u is ⌊u/Δ⌋ + 1 (K7, recomputed); write "u_k = (k + 1)Δ". S2: 3.4 (i) and 3.7 cite `face_condition_of_conservation` "on A3 and ROLLS-OCCUR" and say the sketch was "checked against the Lean": C1 applies. S3: a5's TM-10 anchor cites MuLan's 2011 letter; the PDG listing on file marks it superseded by TISHCHENKO 13 (2.1969803 ± 0.0000021 ± 0.0000007 μs).
- **The deriver's brief.** `codex_tasks\DRAFT_COLLAPSE_DECAY.md` line 1 (and the MESSAGE Codex received) carries quark-up's division line ("The document `quark-up` is not general relativity … point 2.6"); so do `DRAFT_ATTR_EXCLUSION.md`, `DRAFT_COLLAPSE_FUSION.md`, `DRAFT_PATTERN_MATH.md`. Codex ignored it here.
- **Not done here:** a kernel replay; a recheck of Rossi–Hall, BESIII, aCORN, the sample sizes, Rutherford, Bailey.
- **For Codex:** C1 to C11 in the draft (pure mathematics and docstrings); a5's remaining sources read at source; the measure form of `survival_mixture` (C11).
- **For Claude:** a1's open items (w = 0; SAME-LABELS; OCCUPY on internal values), a2 (D-5, block E2), a3 (the block on established physics).

## 10. For the author

Nothing to ask. Things to know: the draft proves, in the general case, the survival of a parent as the product of (1 − p_k) over its own collapses, the stability statement, how the curvature changes the split share without deciding whether it is zero, and the law of the channels. One finding concerns a formal reading written by an assistant (UNTRACED), not your axiom: the library's form of "the collapse rolls the dice", applied to every possible input, makes every conserved total zero once your conservation axiom is added; read at the parent's own wave it carries your statement, and the proofs go through unchanged. ALARM 2 (the outcome's form), already with you, decides whether the split share is the same at every collapse; the draft states both answers with their premises. The 12 worked examples wait for your yes by name.
