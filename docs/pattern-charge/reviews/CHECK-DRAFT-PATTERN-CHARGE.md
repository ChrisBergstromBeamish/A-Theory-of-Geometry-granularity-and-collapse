# CHECK-DRAFT-PATTERN-CHARGE: the independent check of Codex's draft of `pattern-charge`

**State (4 December 2026, 21:40 PST by `TZ=PST8PDT date`).** DONE. THEORY_COMMON read; 2020 rules read; GR_PROMPT.md read; ON_THE_2020_LAPTOP.md read whole; CODEX_CLAUDE_DIVISION.md read whole. **Verdicts on the 28 theorems: 25 AGREE, 3 AGREE AFTER CORRECTION (`reversal`, `thirdRows`, `neutrals`), 0 DOES NOT AGREE.** **The STOP:** right by our rules, in outcome and in scope; it names its counterexamples only in part (correction C1). **The SPEC's 2.8 sentence:** its second clause DOES NOT AGREE with its sources (computation in section 2); corrected text in C9. The reply's headline: AGREE AFTER CORRECTION (C3). Corrections C1 to C11. No Lean compiled on this laptop (section 10); the project manager's compile of 18:53 PST stands for the draft.

---

## 0. What was read, and what is not on this laptop

- The brief (`specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`): the common part and this check's section. T2 of `specs\THEORY_STEP_BRIEFS.md`; T1 of `...\GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (the eight points).
- The rule files of `projects\design-engine-round-loop\`: CLAUDE, PHYSICS_RULES, PREMISE_RULE, PHYSICS_KNOWN_FALSE, PHYSICS_FRAMING, PROOF_GATE, PHYSICS_IRON_MAN_PROTOCOL, CODEX_CLAUDE_DIVISION (whole), GR_PROMPT. Also `project\WORDS.md` and COMMON_RULES.
- The specification, `docs\pattern-charge\SPEC.md`, whole.
- The deriver's brief, `codex_tasks\DRAFT_PATTERN_CHARGE.md`, and the message Codex received, `codex\draft_pattern_charge\MESSAGE.md`. The message's SPEC copy is the SPEC with its paths scrubbed.
- The draft: `docs\pattern-charge\codex_draft\PatternCharge.lean` (689 lines; identical to the code block in `CODEX_REPLY.md`) and `CODEX_REPLY.md` (791 lines).
- The project manager's entries of 18:53 and 18:58 PST in `projects\physics-coordination\MESSAGES.md`.
- The library modules the draft calls:
  - `Images.lean`, `Reconciliation.lean`;
  - `Patterns/Analysis/Electric.lean`, `Receivers.empty_signal`;
  - `Reversal` (`charge_odd`, `fixed_charge`);
  - `CensusEd3/Coverage.lean`, `PairComparison.lean`;
  - `Numerics.q_separate_tests`, and E1's targets (including `anchorTestDisjoint`).
- The generated census batches of editions 1 to 3 (`Census`, `CensusEd2`, `CensusEd3`, `Batch01` to `Batch06`) and `PairsEd3.lean`. The census CSVs of editions 1 to 5.
- The sources of the STOP:
  - `lean\patterns\evidence\UNI-05\frac\S027_free_quark_searches_listing.md` and `lee_2002_primary.json`;
  - OBSERVATIONS_v0.1 (OC-1, OC-6, OC-8);
  - `evidence\UNI-47\neut\neutron_pdg_nodes.json` (Baumann 1988).
- The author's words: msg_865 and msg_937 in `projects\physics-coordination\work\chris_words_2026-11-12\`.

**Not on this laptop:**
- PHYSICS_ARTICLE_TEMPLATE_v0.1.md and THINGS_THAT_JUST_ARE.md;
- `quarks\evidence\census-ed{3,4,5}\census.json`, which the draft's edition-transport `run_cmd` reads (only the CSVs are here);
- the S015, S025 and S066CHR listings.

What rests on these is listed in sections 8 and 9.

---

## 1. The STOP, checked against the sources

The draft has one STOP (Lean lines 611 and 612):

> `-- STOP: 2.8, a universal zero candidate count. S027 lists candidates (Halyo,`
> `-- Basile); a candidate and a confirmed separated fractional whole are distinct.`

The reply (paragraph 3) gives it as: "Lee 2002 reports zero candidates in its stated residual-charge window. The S027 listing also records a candidate in Halyo 2000. Consequently, 'zero candidates in every search window' cannot be entered as a census fact."

The SPEC line it stops is point 2.8: "The searches: on the axiom (domain D-SPACE) a separated fractional whole has no wave, so its true rate and its detected signal are zero; every search on file found none in its window. A whole of three or more steps has a wave and no rate from its charge alone."

### What the sources record (script `s027_check.py`, output `s027_check_output.txt`)

The S027 listing on file has five sections:

| Section | Lines | Matches the listing's own count |
|---|---|---|
| S027C | 29 | yes |
| S027D | 8 | yes |
| S027FR | 70 | yes |
| S027F | 61 | yes |
| S027RHO | 50 | yes |

That is 218 lines in all. The listing gives no summary value in any section ("Summary value, 2026 edition: none given").

**Entries with a nonzero events field (nine lines):**

| Entry | Section | Charge | Events | Note on file |
|---|---|---|---|---|
| GHOSH 1992 | S027FR | 4, 5, 7, 8 e/3 | 0, 2, 0, 6 | note 4: "Out of 650 measured tracks, 2 were consistent with charge 5e/3, and 4 with 7e/3." |
| BASILE 1991 | S027FR | 1 e/3 | 1 | two lines, each with 1 event |
| HALYO 2000 | S027RHO | e/3 | 1 | Lee 2002 says this search "found 1 drop with a qr of about 0.29 e" |
| LARUE 1981 | S027RHO | +1 e/3 | 4 | value 1.E-20 quarks per nucleon (a value, not a limit) |
| LARUE 1981 | S027RHO | −1 e/3 | 4 | value 1.E-20 |
| LARUE 1979 | S027RHO | +1 e/3 | 2 | value 1.E-20 |
| LARUE 1977 | S027RHO | −1 e/3 | 1 | value 2.E-21 |
| LARUE 1977 | S027RHO | +1 e/3 | 2 | value 4.E-21; note 4: "in PHILLIPS 1988 these authors report a subtle magnetic effect which could account for the apparent fractional charges." |

**Candidate notes and values printed without a limit:**
- FABJAN 1975 (S027FR), note 13: "One candidate m <0.17 GeV."
- YOCK 1978 (S027F), note 7: charges "+-0.70, 0.68, 0.42".
- WADA 1986 and WADA 1988 (S027F) are printed as flux values. WADA 1988's note 4 reads "anisotropic".
- MCCUSKER 1969 (S027F) is printed as a flux value; note 11: "No events in subsequent experiments."

**The Lee 2002 record:**
- "We did not find any drops with residual charge between 0.15 e and 0.85 e."
- The sample: "1.7 × 10^7 drops". The two data sets hold 3,377,477 + 13,430,167 = 16,807,644 drops.
- On Halyo 2000: "this 70.1 mg search did not confirm the one unusual aspect of our previous 17 mg search, Halyo et al.[2], where we found 1 drop with a qr of about 0.29 e."
- Its Table III caption: "All experimenters reported null results except LaRue et al.[10]."

### Verdict on the STOP

**1. Right in outcome.** The clause "every search on file found none in its window" cannot be carried, under either of its readings:
- read as "zero events in every window": nine entries print nonzero events;
- read as "no search reported finding one": LaRue et al. reported fractional charges (Lee 2002, Table III).

The only way to enter the clause would be to write what the sources do not say. Stopping was the course our rules allow.

**2. Right by our rules, with one point of form.**
- The division's section 4a.3 lists five grounds for a STOP. The nearest is "conclude against a statement of the theory", here applied to an observational sentence of the SPEC rather than to a statement of the physics.
- By the division's section 3 the same result is "a counterexample": the statement is returned with the computation, never changed.
- Either way, 4a.3 sends the line to a Claude derivation and keeps the rest of the draft. The line goes back to the SPEC's writer (Claude). C9 supplies the corrected sentence.

**3. Exactly what stops, and nothing else.** Only the observational clause stops. The other two parts of 2.8 are carried:
- **The physical clause** is carried by `fractionalSignal` and `emptySignal`. They prove it more widely than the SPEC line states it: for every real charge off Δℤ, not only fractions; for every production measure on actual preparations; for every detector response; for every finite family of searches.
- **The third sentence** is carried by `positions` (every |m| ≥ 3 has a returning wave), by `lithium` (AMS +3 at an admitted step, with its rate left free) and by `chargeOnly` and `unmeasured` (no rate from charge alone).

**4. Named only in part.**
- The reply names Halyo 2000 alone. The Lean comment names Halyo and Basile.
- The listing's record is the nine nonzero lines above, the two candidate notes and the flux values printed without a limit.
- "Census fact" is not the right term: the searches are OC-6 observations (the S027 listing), not census rows.
- The OC-6 read-back `run_cmd` checks four entries: CHATRCHYAN 2013AR 0, AKERS 1995R 0, LEE 2002 0 and HALYO 2000 1. Each passes as a read-back. As a selection of four out of 218, it presents the listing as mostly empty (C2).

---

## 2. The SPEC's 2.8 sentence (the project manager's request)

**First clause** ("on the axiom (domain D-SPACE) a separated fractional whole has no wave, so its true rate and its detected signal are zero"): **AGREE.**
- It is carried by `fractionalSignal`, on its named premises: AXW on TURN-Q (UNTRACED), D-SPACE (EP-12), P5 (DEF Q-1), the step relation Δ = κs (UNTRACED), and κ, s > 0.
- It is carried with `emptySignal` for the detected sum.
- It holds at full strength and widens to every real off-lattice charge.

**Second clause** ("every search on file found none in its window"): **DOES NOT AGREE with its sources.**
- The computation is section 1's table: nine S027 lines print nonzero events.
- LaRue et al. reported fractional charges, as Lee 2002's Table III records.
- What holds is narrower: Lee 2002 found none in 0.15 e to 0.85 e among 1.7 × 10⁷ drops, and CMS, OPAL (AKERS 1995R) and DAMPE print zero in their windows.
- Which of the nonzero counts, if any, is a separated fractional whole is each search's own reduction (IMPORT). On file, follow-ups read against two of them:
  - Lee 2002 did not confirm Halyo 2000's drop;
  - LaRue's group later reported a magnetic effect that could account for their counts (PHILLIPS 1988, cited in note 4).
- For GHOSH 1992 and BASILE 1991 no follow-up is on this laptop.

**Third sentence** ("A whole of three or more steps has a wave and no rate from its charge alone"): **AGREE**, carried by `positions`, `lithium`, `chargeOnly` and `unmeasured`.

**The same clause stands in four more places:**
- Part F's item (3), "the empty searches";
- the Pictures line, Figure F, which lists fractional windows only for CMS, OPAL, DAMPE and Lee 2002;
- n1: "a separated fractional whole would select D-JOINT; none found (OC-6: …)";
- the block on established physics: "a separated fractional whole (none found, OC-6)".

OBSERVATIONS_v0.1's OC-6 column also says "The searches agree with the closing". All of these take the same correction (C9). The correction concerns an observational sentence. No result of the theory changes: `fractionalSignal` stands as proved.

---

## 3. T1's eight points

### Point 1. The premises, audited before recomputing

Every hypothesis in the 19 general theorems carries a label in its docstring. The labels agree with the SPEC's premise column (section 4 of the SPEC) except in three places:

| Place | Draft | SPEC | Finding |
|---|---|---|---|
| `neutrals` docstring; reply row `neutrals` | "S000Q and S066CHR are IMPORT evaluated limits" | 3.1: "census values at their labels (OBSERVED on tag; …)" | The census labels are S000Q (CEN-0001, γ): "OBSERVED-as-evaluated where a value is given" and S066CHR (CEN-0015/0016, ν_e/ν̄_e): "OBSERVED". The draft's own `basis` function counts these rows as own-tag observations (basis 0), and they are among the "8 own-tag observations" of the reply's 2.3. C4. |
| `reversal` and `pair` docstrings | "AS-P11 (UNTRACED)" | 3.7: "AS-P11 UNTRACED, G4 central principle" | The G4 label is not carried. C5. |
| reply, paragraph 3 (the headline) | "on AXW and D-SPACE, every real charge outside Δℤ has zero true production measure …" | 3.2's premise column: AXW, P5, QD2, step relation UNTRACED, TURN-Q UNTRACED, D-SPACE | TURN-Q, P5 and the step relation are left out, although its carrier `fractionalSignal` takes all three. C3. |

**Conservation:**
- One use: `daughterCharge`. It names "A3 item 5", as the SPEC does (3.1, 2.3). A3 item 5 is the item "The totals of the readings are kept in every collapse" (A3_AND_P0_v0.6).
- No use of A3.1 to A3.4 enters silently.

**Silent entries: none.**
- No number for energy carried between observers.
- No zero divergence used as conservation.
- No description from general relativity.
- No straightest paths.
- No delay: no theorem has a propagation time.
- No place singled out. The `L` in `ModalState μ v L` is the library Form's interval length, not the theory's radius L. The names coincide, and no region is named.
- No older document used as a source:
  - E1's `turnImage` construction is called as the SPEC's 3.6 directs;
  - the published Patterns.md enters only in a5's word check.

**One added hypothesis, named and labelled: hμ > 0** (in `image`, `rowWaves`, `positions` and `lithium`).
- It is the selected Form's positive scale (SEL-01; `space-charge` 3.8, cited by the SPEC's 3.6).
- It is not a condition added to the theory: the witness wave divides by μ.
- The draft needs fewer premises than the SPEC lists in two places, which makes those statements stronger:
  - `image` takes no positivity of v or L;
  - `fractionalSignal` takes no QD2.

### Point 2. Every result recomputed (own scripts, exact arithmetic)

**`census_check.py`** parses the generated Lean batches of editions 1 to 3 and the five CSVs, using Python Fractions.
- Every edition has 1,196 rows: 1,195 admitted, 0 alarms, and 1 row with no reading (CEN-0159, f₀(2330)).
- The basis counts:
  - edition 1: [2, 0, 25, 1154, 2, 12, 0];
  - editions 2 and 3: [8, 247, 25, 901, 2, 12, 0];
  - both equal the draft's.
- The whole sectors, in order of first occurrence, are [0, 1, −1, 2, −2]. Their counts at −2 to +2 are [26, 259, 563, 282, 26].
- There are 12 quark charges, all in {±1/3, ±2/3}. Each passes as a share and fails as a whole. No non-quark row has a share reading.
- The top window is [14/25, 18/25] = [0.64 − 0.08, 0.64 + 0.08] and contains 2/3.
- Editions 2, 4 and 5 equal edition 3 on the draft's 22 electric fields.
- From edition 1 to edition 2 there are 256 charge-label changes: 9 from IMPORT to OBSERVED, and 247 from IMPORT to "OBSERVED via daughters".

**`pairs_check.py`:**
- 665 cases: 663 admitted, 2 alarms, (CEN-0011, CEN-0011) and (CEN-0013, CEN-0013).
- The pairs with OBSERVED labels on both sides are (0011, 0012), (0015, 0016) and (0477, 0478).
- My own pairing: 255 by opposite MC number, 245 by consecutive row id, 25 census-made, 140 self flags. Its list equals the Lean's.

**`numbers_check.py`:**
- Baumann 1988, (−0.4 ± 1.1) × 10⁻²¹ e: the 68% interval is [−3/(2·10²¹), 7/10²²], so |q| ≤ 15/10²².
- The S017Q band is exactly [−1/10²¹, 3/(5·10²¹)].
- S000Q gives u = 10⁻⁴⁶ and S066CHR gives u = 4 × 10⁻³⁵; both satisfy 0 < u ≤ 1.
- The precision-pair bounds 4/10⁸, 1/10²¹ and 7/10¹⁰ equal the generated theorems' bounds. The S004MEC window is [−1/10⁹, 1/312500000].
- The separate residuals: 0.4/1.1 = 4/11, 1.1/2.1 = 11/21, and 15/22.
- The a1 coverage: 3 × (1,196 + 6) + 665 = 4,271.
- extra227 (a4):
  - √(0.02² + 0.08²) = √17/50 = 0.08246211251235321…;
  - the residual is (2/3 − 0.64)/(√17/50) = 4/(3√17) = 0.32338083338177730…;
  - with the printed 0.08 it is 1/3;
  - the rounded 0.08246 differs from √17/50 by 2.1125 × 10⁻⁶.

  Codex's a4 finding stands.

All agree with the draft and the reply.

### Point 3. The instance requirement, line by line

Each of the nine instances names a general theorem of the same file and applies it with its hypotheses discharged:
- `editions` applies `inventory`;
- `positions` applies `image`;
- `lithium` applies `positions` and `chargeOnly`;
- `neutrals` applies `windows`;
- `pairedRows` applies `pair`;
- `precisionPairs` applies `pairBound`;
- `separateTests` applies `ratios`;
- `unmeasured` applies `chargeOnly`.

No physics is proved inside a case: the case-specific parts are read-backs of observations (OC-1, OC-8), which are constraints by the author's word (SPEC R1).

**Findings:**
- **`thirdRows`.** Its docstring says "Instance of `whole` and `partWave`". The proof applies the library's `share_admitted` and `fractional_roles` (`.2`), and `partWave`; it never applies `whole`. C6.
- **a1 (in memory).** The generated docstrings name general theorems the generated proofs do not apply:
  - `_electric` rows get "Instance of `inventory` (3.5) …", but each row's proof is `decide +kernel` on its own values. The SPEC (section 5, generated certificates) reads them as "INSTANCE of `Certifies`, given meaning by 3.2 to 3.4 through `admitted_every_value`".
  - `pair_S…` rows get "Instance of `precisionPairs`". `precisionPairs` is itself an instance bundle, not a general theorem.

  C11.
- **The docstring format.** The instance docstrings do not carry the "(`<file>`)" of the Lean writer's form ("Instance of `<general theorem>` (`<file>`)."). In a single-file draft the file is `PatternCharge.lean`. The Lean writer adds it when the theorems move.
- **`editions`, editions 4 and 5.** These rest on the `run_cmd` transport check against `census.json`, which is not on this laptop. My CSV check of the same 22 fields agrees.
- **`separateTests`.** Its first `List.Disjoint` has an empty anchor list, so that conjunct holds trivially. E1's `anchorTestDisjoint` records the same: "the absolute packet anchors are empty". This is a read-back, not a finding of substance.

### Point 4. Strength: each statement against its carrier

- **Stronger than the SPEC line (good, kept):**
  - `image`: for every P ⊆ ℤ, without positivity of v and L;
  - `fractionalSignal`: for every real off-lattice charge and every production measure, without QD2;
  - `partWave`: for every real q, where the library's `share_in_unit_whole` has rational q;
  - `emptySignal`: for every finite family of preparations, where the library's `empty_signal` has one;
  - `windows`, clause 5: a closed bound 0 ≤ u < 1 selects zero alone.
- **Stronger than its carrier: the reply's headline**, which leaves out TURN-Q, P5 and the step relation (C3).
- **Weaker than its SPEC line: none.**
- **Conditions dropped: none.**
- **Hypotheses unnamed: none.** Every hypothesis is named in its docstring, at the label the SPEC gives, except the three label findings of point 1.
- **`precisionPairs`.** Its docstring says "Only the three absolute charge-sum limits directly constrain an integer sum by this argument". That is true of `pairBound`. A second argument extends it: the S004MEC window, on the ratio q(μ⁺)/q(e⁻) + 1, also fixes m(μ⁺) + m(e⁻) = 0 (C10, a strengthening).

### Point 5. The author's words

- The draft carries no quotation of the author.
- The SPEC's two quotations in n1 and n2 were compared with the archive:
  - msg_937 is exact;
  - msg_865 is exact in its first clause ("The science can tell us"). Its rest bears on n1 directly, and the SPEC leaves it out: "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave) can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea." (For the project manager.)
- No result of the draft reads against his words. `fractionalSignal` is stated on D-SPACE, and n1 keeps D-JOINT, his "allow for this idea", open.

### Point 6. Rule 8

- The draft touches no premise of general relativity.
- Two established-physics premises appear, both labelled IMPORT and used only as the census's provenance: the Standard Model's charge assignments (quark flags and assignments) and CPT pairing.
- The SPEC's block on established physics (Standard Model; CPT; general relativity with Maxwell) was left out of the draft, as the deriver's brief directs (SPEC a7, for the page).
- Codex's message carried the older rule 8 text and no rule 14 framing block. The draft did not act on the older text: it has no general-relativity content.

### Point 7. The pull, in both directions

The "cannot" conclusions:
- **`fractionalSignal`** (no off-lattice charge is produced or detected). Its premises are listed with labels: AXW on TURN-Q (UNTRACED), D-SPACE (EP-12, not yet understood), P5 (DEF Q-1), the step relation (UNTRACED), and κ, s > 0. No description from established physics enters.
- **The thirds fail the whole test** (`fractional_roles`, used in `thirdRows`). This is arithmetic on the definition of the whole test (DEF Q4a).
- **`pairBound`** and the clauses of `windows`: integer arithmetic.

No sentence of the author's is claimed as shown.

### Point 8. Both directions of each equivalence

- Every claimed equivalence is a Lean `Iff`, proved both ways: `whole`, `windows`, `certificate` (both alarm clauses), `pair`, `neutrals`, and the `positions` clause "m ∉ P ⟺ 3 ≤ |m|".
- By script I tried to break them on every member on file:
  - all 1,196 rows of each edition, with admission and alarm computed independently of the Lean;
  - all 665 pair cases, where sum zero holds exactly on the 663 admitted;
  - the neutral bounds.
- No member breaks an equivalence.
- Each hypothesis set is satisfiable. The scratch file holds a witness for the core of `fractionalSignal`: J = Q = id on ℤ, q = 1/2.

---

## 4. Nothing of the theory weakened to make a proof go through

| Kind | Finding | SPEC line |
|---|---|---|
| A statement weaker than its SPEC line | none | — |
| A premise relabelled | `neutrals`: S000Q and S066CHR are presented as IMPORT. This moves an observation toward the weaker label; the statement proved is unchanged (C4). | 3.1, "census values at their labels (OBSERVED on tag; …)"; 2.3, "8 observations on the row's own tag" |
| A premise relabelled (partly) | `reversal`, `pair`: AS-P11 is given without "G4 central principle" (C5) | 3.7, "AS-P11 UNTRACED, G4 central principle" |
| A hypothesis added | none beyond the SPEC's. hμ > 0 is the selected Form's own scale (SEL-01, `space-charge` 3.8), named and labelled. | 3.6 (premise "3.2"; cites `space-charge` 3.8) |
| A result moved behind an added condition | none. The one clause not carried (2.8, observational) is stopped openly. | 2.8 |

---

## 5. Reframing or refuting where the draft did not stop (msg_1358)

**None.** Measured against the division's five grounds (4a.3), the draft does not:
- replace a premise of the theory with a textbook law;
- change the author's setup or a definition of the object files;
- conclude against a statement of the theory;
- add a caveat that the mathematics does not carry;
- treat agreement with standard physics as the result.

Two sentences that might look like caveats are carried:
- the reply's 2.8 note, "For an admitted higher step, a production rate still requires a production model", is the SPEC's own "no rate from its charge alone" (2.8, n4);
- `precisionPairs`' "by this argument" is exact for `pairBound`.

---

## 6. The proof gate, G1 to G10, per theorem

**Tests that pass for all 28:**
- **G4:** no special place. The `L` of `ModalState` is the Form's interval length.
- **G5:** no theorem answers an objection.
- **G6:** none is weaker than the results it replaces.
- **G9:** no physics proof was written. The physics derivations (SPEC a6) come later, for the minimum set.
- **G10:** this check's brief carries G1 to G10.

**G3:** every theorem is GENERAL, or an INSTANCE by substitution of observations, which are constraints by R1 (SPEC 3.1, G3 line). No theorem is SPECIFIC. No approximation appears anywhere.

| Theorem | G1 (claim) | G2 | G7 | Verdict |
|---|---|---|---|---|
| `routing` | 3.1 | **restatement:** the `rfl` of the library's `CensusRow.electricReadings`, which the SPEC lists as a definition | the claim is carried by the definition | GENERAL; replace by a citation |
| `whole` | 3.2 | **restatement:** a bundle of `lattice_iff`, `electric_return`, `electric_trips` | carried by the library | GENERAL; replace by a citation |
| `windows` | 3.3 | clauses 1–4 are library; clause 5 (closed bound) is new | clause 5 carries `neutrals`' Baumann bound | GENERAL |
| `shares` | 3.4 | new (completion to any integer total, with modal amplitudes) | carries 3.4's "∃ modal data in a whole" for a finite family | GENERAL |
| `partWave` | 3.4 | new for real q | carries the top window's continuum | GENERAL |
| `shareTests` | 3.4 | **restatement:** `share_admitted`, `share_window`, plus `partWave` | carried by the library | GENERAL; replace by a citation |
| `image` | 3.6 | new for every P with no positivity of v, L (E1's `turnImage` is the witness) | carries 3.6 | GENERAL |
| `physicalImage` | 3.2, 3.6 | new | carries the physical reading of 3.6 | GENERAL |
| `certificate` | 3.5 | the witness clause is new; the alarm clauses are `alarm_iff`, `observed_alarm_iff` | carries 3.5's "each passing reading has its wave" | GENERAL |
| `pair` | 3.7 | new | carries 3.7's signed test | GENERAL |
| `pairBound` | 3.7 | new | carries "a pair bound under one step fixes m_a + m_b" | GENERAL |
| `reversal` | 3.7 | **restatement:** `charge_odd`, `fixed_charge` | carried by the library | GENERAL; replace by a citation |
| `emptySignal` | 3.8 | new for a finite family (the library has one preparation) | carries 3.8's sum over k | GENERAL |
| `fractionalSignal` | 3.8, 2.8 | new: 3.8's D-SPACE clause had no Lean on file | carries 2.8's first clause | GENERAL |
| `ratios` | 3.9 | **restatement:** `mul_div_mul_right`, `q_ratio_rank` | carried by `space-charge` 3.11 | GENERAL; replace by a citation |
| `daughterCharge` | 2.3, 3.1 | new | **marginal:** nothing in the draft calls it. It is needed only if the page cites it as the carrier of the 247 daughter cells. | GENERAL |
| `rowWaves` | 3.5 | new | carries 3.5 on the census | GENERAL |
| `chargeOnly` | 2.8, 2.10 | new; its content is its type (`Set.eq_univ_of_forall`) | `lithium` and `unmeasured` call it | GENERAL |
| `inventory` | 3.5 | new | carries the 1,196 certificates per edition from one count (with `editions`) | GENERAL |
| `editions` | 2.1–2.3, 3.5, a2–a3 | read-back plus `inventory` | carries 2.3 | INSTANCE of `inventory` |
| `positions` | 2.4, 3.6 | read-back plus `image` | carries 2.4 | INSTANCE of `image` |
| `lithium` | 2.4, 2.8 | read-back plus `positions`, `chargeOnly` | carries 2.4's +3 | INSTANCE |
| `thirdRows` | 2.5 | read-back plus library | carries 2.5 | INSTANCE (C6) |
| `neutrals` | 2.7 | `windows` | carries 2.7 | INSTANCE of `windows` (C4) |
| `pairedRows` | 2.6, 3.7 | read-back plus `pair` | carries 2.6 | INSTANCE of `pair` |
| `precisionPairs` | 3.7 | the six generated theorems plus `pairBound` | carries 2.6's last clause | INSTANCE of `pairBound` (C10) |
| `separateTests` | 3.9 | `ratios`, `q_separate_tests` | carries 3.9's separate tests | INSTANCE of `ratios` |
| `unmeasured` | 2.8, 2.10 | `chargeOnly` | carries 2.10 | INSTANCE of `chargeOnly` |

**G8 (reported):**
- The SPEC planned N = S = W = 0, with list (c) "Lean to write: none".
- The draft gives N = 14 new general proofs: `windows` (clause 5), `shares`, `partWave`, `image`, `physicalImage`, `certificate` (the witness clause), `pair`, `pairBound`, `emptySignal`, `fractionalSignal`, `daughterCharge`, `rowWaves`, `chargeOnly` and `inventory`.
- It also gives 5 restatements, which should become citations: `routing`, `whole`, `shareTests`, `reversal` and `ratios`.
- S = W = T = 0. The draft follows P1's default of zero toy calculations.
- **The G2 gain.** `inventory` with `editions` derives all 1,196 row certificates of each edition from one count. The SPEC's a1 can cite `editions` for them.

---

## 7. Rule 14: the framing of the reply's prose and of the docstrings

- **No verdict words.** No "wrong", "refutes", "contradicts" or the like appears in the reply or the docstrings.
- **No reframing.** The prose reports what is proved, on which premises.
- **What agrees, named exactly**, for the page's bridge:
  - every listed whole charge of the 2026 listing passes the theory's test: 1,195 of 1,195 readings, in all five editions, with 0 alarms;
  - the twelve listed thirds pass as shares;
  - 663 of the 665 pair cases have charge sums of zero, and the two self flags (μ⁻, τ⁻) are resolved by their explicit partners;
  - the neutron, photon and neutrino bounds each select step 0.
- **The extension**, for the same bridge: every step mΔ has a returning wave (`positions`); the census fixes no constant (`ratios`); and a separated off-lattice charge has zero true rate on D-SPACE (`fractionalSignal`).
- **One word against WORDS:** "positive modal mass" (Lean line 123; reply, row `shares`). WORDS: "mass (in our own sentences)" is to be replaced by the amount of energy, or the attribute named. C7.

---

## 8. Verdicts

| Statement | Verdict |
|---|---|
| The 19 general theorems | AGREE: all except `reversal` |
| `reversal` | AGREE AFTER CORRECTION. Corrected docstring: "hTag is AS-P11 (UNTRACED; G4 central principle) when the second preparation is identified by an antiparticle tag." (C5) |
| The 9 instances | AGREE: `editions`, `positions`, `lithium`, `pairedRows`, `precisionPairs`, `separateTests`, `unmeasured` |
| `thirdRows` | AGREE AFTER CORRECTION: the docstring names what the proof applies (C6) |
| `neutrals` | AGREE AFTER CORRECTION: S000Q and S066CHR at their census labels (C4) |
| The STOP | Right in outcome and in scope; its grounds and its list corrected (C1, C2) |
| The SPEC's 2.8, first clause and third sentence | AGREE |
| The SPEC's 2.8, second clause | DOES NOT AGREE with its sources (section 1's table; corrected text in C9) |
| The reply's headline (paragraph 3) | AGREE AFTER CORRECTION (C3) |

Theorem count: **25 AGREE, 3 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.**

---

## 9. Corrections

Each correction gives its place, the old words, the new words and why. The draft's corrections are for the next writer. C9 is for the SPEC's writer (Claude), as the division's 4a.3 directs. None weakens a result.

**C1. The STOP.**
- **Place:** Lean lines 611–612; reply paragraph 3; reply note 2.8.
- **Old (Lean):** "STOP: 2.8, a universal zero candidate count. S027 lists candidates (Halyo, Basile); a candidate and a confirmed separated fractional whole are distinct."
- **New (Lean):** "STOP (a counterexample, division section 3): 2.8's observational clause, 'every search on file found none in its window'. The S027 listing prints nonzero events in nine entries (GHOSH 1992; BASILE 1991, two; HALYO 2000; LARUE 1981, two; LARUE 1979; LARUE 1977, two), with candidate notes in FABJAN 1975 and YOCK 1978; LaRue et al. reported fractional charges (Lee 2002, Table III). Which count, if any, is a separated fractional whole is each search's own reduction (IMPORT). 2.8's physical clause is `fractionalSignal`."
- **Old (reply paragraph 3):** "The S027 listing also records a candidate in Halyo 2000. Consequently, 'zero candidates in every search window' cannot be entered as a census fact."
- **New (reply paragraph 3):** "The S027 listing records nonzero events in nine entries, Halyo 2000 among them. Consequently, 'zero candidates in every search window' cannot be entered as an observation of OC-6."
- **Old (reply note 2.8):** "Lee's zero and Halyo's one are both retained."
- **New (reply note 2.8):** "Lee's zero and the nine nonzero entries are retained at their own counts."
- **Why:** the list names two of nine; the searches are OC-6 observations, not census rows; under the division the result is a counterexample.

**C2. The OC-6 read-back.**
- **Place:** Lean lines 571–576.
- **Old:** `for (paper, n) in [("CHATRCHYAN 2013AR",0),("AKERS 1995R",0),("LEE 2002",0),("HALYO 2000",1)] do`
- **New:** the read-back checks the events field of every entry of the listing (218 lines), and checks the nine nonzero entries by name and count:
  - GHOSH 1992: 0,2,0,6;
  - BASILE 1991: 1 and 1;
  - HALYO 2000: 1;
  - LARUE 1981: 4 and 4;
  - LARUE 1979: 2;
  - LARUE 1977: 1 and 2.

  The comment becomes "OC-6 read-back: the listing's counts, every entry".
- **Why:** a read-back of four entries out of 218 presents a selection as the record.

**C3. The headline.**
- **Place:** reply paragraph 3, last sentence.
- **Old:** "on AXW and D-SPACE, every real charge outside Δℤ has zero true production measure and zero expected genuine signal"
- **New:** "on AXW with TURN-Q (UNTRACED) and D-SPACE, P5 (DEF Q-1) and the step relation Δ = κs (UNTRACED), every real charge outside Δℤ has zero true production measure and zero expected genuine signal, for every production measure and every detector response"
- **Why:** the old headline is stronger than its carrier `fractionalSignal`, which takes TURN-Q, P5 and hStep. The new one keeps the full width.

**C4. `neutrals`.**
- **Place:** Lean lines 485–487; reply row `neutrals`.
- **Old (Lean):** "S000Q and S066CHR are IMPORT evaluated limits, including the neutrino population and charge-asymmetry assumptions (95%)."
- **New (Lean):** "S000Q (census label OBSERVED-as-evaluated where a value is given) and S066CHR (census label OBSERVED) are evaluated limits; the neutrino limit carries the population and charge-asymmetry assumptions of its evaluation."
- **Old (reply):** "the S000Q and S066CHR **IMPORT** reductions"
- **New (reply):** "the S000Q and S066CHR evaluated limits at their census labels (OBSERVED-as-evaluated; OBSERVED)"
- **Why:** SPEC 3.1 says census values are taken at their labels, and the draft's own `basis` counts these rows as own-tag observations. The 95% and the assumptions cannot be checked on this laptop: the census quote of S066CHR has neither. Keep them once the project manager has checked S066CHR.

**C5. AS-P11's label.**
- **Place:** Lean lines 219–220 (`pair`) and 239–240 (`reversal`); reply rows `pair` and `reversal`.
- **Old:** "AS-P11, UNTRACED" and "AS-P11 (UNTRACED)"
- **New:** "AS-P11, UNTRACED, G4 central principle" and "AS-P11 (UNTRACED; G4 central principle)"
- **Why:** SPEC 3.7 gives the premise with both labels.

**C6. `thirdRows`.**
- **Place:** Lean line 470.
- **Old:** "Instance of `whole` and `partWave`."
- **New:** "Instance of `partWave` (3.4), with the library's `share_admitted` and `fractional_roles` (3.2's listed instance)."
- **Alternative:** keep the words and make the proof apply `whole` for the not-whole clause.
- **Why:** the docstring names a theorem the proof does not apply (point 3).

**C7. WORDS.**
- **Place:** Lean line 123; reply row `shares`.
- **Old:** "positive modal mass hμ" and "positive modal mass and frequency"
- **New:** "the Form's positive scale hμ" and "the Form's positive scale μ and frequency"
- **Why:** WORDS, "mass (in our own sentences)". The draft's own `physicalImage` docstring already says "the positive scales of the Form".

**C8. Figure F.**
- **Place:** Lean lines 650–657; SPEC Pictures line.
- **Old:** six rows (CMS, OPAL, DAMPE, Lee, Kinoshita, Clark), all with null fractional windows.
- **New:** the same rows, plus one row per nonzero S027 entry with its window and count:
  - GHOSH 1992: 4–8 e/3, events 0,2,0,6;
  - BASILE 1991: e/3, 1;
  - HALYO 2000: e/3, 1 (not confirmed by Lee 2002);
  - LARUE 1977–1981: ±e/3, counts 1 to 4 (PHILLIPS 1988's magnetic effect, note 4).

  The caption becomes: "Every count at its own reduction (IMPORT); none of the nine nonzero counts moves the theory's zero true rate on D-SPACE."
- **Why:** a figure of null windows only presents the record as empty. "No picture adds a claim" (SPEC).

**C9. The SPEC's 2.8 and its related lines** (for the SPEC's writer).
- **Place:** SPEC point 2.8.
- **Old:** "The searches: on the axiom (domain D-SPACE) a separated fractional whole has no wave, so its true rate and its detected signal are zero; every search on file found none in its window. A whole of three or more steps has a wave and no rate from its charge alone."
- **New:** "The searches: on the axiom (domain D-SPACE) a separated fractional whole has no wave, so its true rate and its detected signal are zero, for every search, every preparation and every detector response (`fractionalSignal`, `emptySignal`). The searches on file are constraints at their own counts. Lee 2002 found none between 0.15 e and 0.85 e among 1.7 × 10⁷ drops. The S027 listing (2026 edition, no summary value) prints nonzero events in nine entries: GHOSH 1992, BASILE 1991 (two), HALYO 2000, LARUE 1981 (two), LARUE 1979 and LARUE 1977 (two). Lee 2002 did not confirm Halyo 2000's drop, and LaRue's group later reported a magnetic effect that could account for theirs (PHILLIPS 1988). Whether a nonzero count is a separated fractional whole is each search's own reduction (IMPORT); a confirmed one would select D-JOINT (n1). A whole of three or more steps has a wave and no rate from its charge alone."
- **Related lines, same correction:**
  - Part F (3): "the empty searches" becomes "the zero true rate of a separated fractional whole on D-SPACE, with the searches at their own counts".
  - The Pictures line, Figure F: add "and the nine S027 entries with nonzero counts".
  - n1: "a separated fractional whole would select D-JOINT; none found (OC-6: none between 0.15 e and 0.85 e among 1.7 × 10⁷ drops)" becomes "a confirmed separated fractional whole would select D-JOINT; Lee 2002 found none between 0.15 e and 0.85 e among 1.7 × 10⁷ drops; the S027 listing prints nonzero counts in nine entries, each at its own reduction (OC-6)".
  - The established-physics block: "a separated fractional whole (none found, OC-6)" becomes "a separated fractional whole (nonzero counts in nine S027 entries, each at its own reduction; none in Lee 2002's window; OC-6)".
  - OBSERVATIONS_v0.1, OC-6: "The searches agree with the closing" becomes "Lee 2002 and the null entries agree with the closing; nine entries print nonzero counts, each at its own reduction".
- **Why:** section 1's computation. The theory's clause stays at full strength. Only the observational sentence changes, to what its sources record.

**C10. `precisionPairs`: a strengthening.**
- **Place:** Lean lines 509–521.
- **Old:** "Only the three absolute charge-sum limits directly constrain an integer sum by this argument."
- **New:** add `ratioBound`, as a statement for the next writer (proved in the scratch file; not compiled here):

  ∀ x y : ℤ, y ≠ 0, u · |y| ≤ 1, |x/y + 1| < u ⟹ x + y = 0

  With it, the S004MEC window [−1/10⁹, 1/312500000] (any u above its end, for example u = 1/250000000) fixes m(μ⁺) + m(e⁻) = 0, given the e⁻ row's charge −1 at its census label. The docstring then reads "The three absolute charge-sum limits, and S004MEC through `ratioBound`, each fix an integer sum."
- **Why:** an extension the data carry; it adds a fourth pair-sum result.

**C11. The a1 docstrings** (in the generator, for the Lean writer).
- **Place:** Lean lines 553 and 555.
- **Old (line 553):** "Instance of `inventory` (3.5), with `whole`, `windows` or `partWave` (3.2–3.4). OC-1 labels."
- **New (line 553):** "Instance of `certificate` (3.5): the row's certificate, given meaning by 3.2–3.4 (`whole`, `windows`, `partWave`) through `admitted_every_value`; also derivable from `editions` through `inventory`. OC-1 labels."
- **Old (line 555):** "Instance of `precisionPairs` (3.7). …"
- **New (line 555):** "Instance of `pairBound` (3.7) …" for S003DQ, S016DQ and S016DQ2; for the other three, "Instance of the OC-8 comparison of 3.7".
- **Why:**
  - the generated proofs are `decide +kernel` on the row, not applications of `inventory`;
  - the SPEC (section 5) reads them as instances of the certificate through `admitted_every_value`;
  - `precisionPairs` is an instance bundle, not a general theorem.

---

## 10. What is not yet understood (exact statements)

1. Which of the nine nonzero S027 entries, and of the candidate notes FABJAN 1975 and YOCK 1978, records a separated fractional whole. On file, a follow-up reads against two (Lee 2002 on HALYO 2000; PHILLIPS 1988 on LARUE). For GHOSH 1992 and BASILE 1991 no follow-up is on this laptop. This is the observational side of n1 (D-SPACE or D-JOINT).
2. GHOSH 1992: the events field (0, 2, 0, 6 at 4, 5, 7, 8 e/3) and its note 4 ("2 were consistent with charge 5e/3, and 4 with 7e/3") assign the counts differently. Which the listing means is not settled on file.
3. S066CHR: its confidence level (the reply's 95%) and its population and charge-asymmetry assumptions. The census CSV quote has neither, and the listing is not on this laptop.
4. Figure F's Kinoshita S015EE and Clark S025DB rows were checked only against the published page's passages (`wf/extracts/electric/passages.json`); the S015 and S025 listings are not on this laptop.
5. Editions 4 and 5 in `editions` rest on the `run_cmd` comparison of `census.json`, which is not on this laptop. My CSV comparison of the same 22 fields agrees.
6. `Scratch_PatternCharge.lean` (Mathlib-only cores and witnesses) is not compiled on this laptop. Nothing in this report rests on it alone: each point it covers is also a Lean proof in the draft, compiled by the project manager, or an exact Python computation.

---

## For the project manager

1. **The build.**
   - The draft's compile of 18:53 PST stands. Nothing here needs the project's modules built.
   - Please compile `reviews\check_draft_pattern_charge_scripts\Scratch_PatternCharge.lean` (Mathlib only; `lake env lean`) when the slot is free; `ratioBound` (C10) is in it.
   - On this laptop:
     - a first run started below the 3 GB rule, my error, and failed to allocate;
     - a second run (19:38 PST, 3.8 GB free) ended with `std::bad_alloc` while LEAN-FIX was building;
     - a third run started at 21:30:11 PST with 5.5 GB free. At about 21:33 PST I found another Lean process running, `lake env leanchecker Proofs.Instances.RealSystems`, started 21:30:05 PST. I stopped mine to keep one Lean process at a time.
2. **`census.json`** for editions 3 to 5 is not on this laptop; the draft's transport check reads it.
3. **a1, a4, a5.**
   - a1 was done in memory only (no generator change); its docstring names need C11.
   - a4 (the reviews of the E1 proofs) and a5 (the word check L1 to L9) are Codex's notes. They are not the Claude reviews and checks the SPEC's list (a) assigns. Codex's extra227 finding stands, recomputed.
   - a6 (three physics derivations) and a7's established-physics block are not in the draft, as directed.
4. **G8.**
   - The SPEC says N = 0 and "Lean to write: none". The draft gives N = 14 new general proofs, 5 restatements, and S = W = T = 0.
   - If the 14 are kept, the SPEC's G8 line and list (c) change. `fractionalSignal` is the only Lean carrier of 3.8's D-SPACE clause.
   - The 5 restatements become citations (G2).
5. **Codex's message** carried the older rule 8 text and no rule 14 framing block. The next Codex message should carry both current texts. The draft did not act on the older text.
6. **Not on this laptop:** the S015, S025 and S066CHR listings (the confidence level and assumptions in C4; Figure F's two rows).
7. **The SPEC's n1** quotes the first clause of msg_865 only. The rest, quoted in point 5, bears on n1 directly. Quoting it whole is suggested.
8. **C9** goes to the SPEC's writer, with the same correction to OBSERVATIONS_v0.1's OC-6 sentence "The searches agree with the closing".

## For the author

Nothing to ask. Things to know:

1. **The theory's result on the searches is now a proved general theorem, at full strength.** On the standing-wave axiom with TURN-Q and D-SPACE, DEF Q-1 and the step relation, every charge off the lattice Δℤ has zero true production and zero detected signal, for every search, preparation and detector (`fractionalSignal`). Before this draft that clause had no Lean.
2. **What the search listing records.** S027 prints nonzero counts in nine entries: Ghosh 1992, Basile 1991, Halyo 2000 and LaRue 1977–1981. For two of them, later work is on file: Lee 2002 did not confirm Halyo's drop, and LaRue's group later reported a magnetic effect that could account for theirs.
   - The SPEC's sentence "every search on file found none in its window" is being corrected to this record. This raises no alarm, and no result of the theory changes.
   - Whether any count is a separated fractional whole is each search's own reduction. A confirmed one would select D-JOINT, the case your words of 30 November ask us to keep open: "But, we need to allow for this idea."
3. **The census, recomputed independently:** 1,195 of 1,195 charge readings pass in every edition, with 0 alarms. The particle–antiparticle charges sum to zero on 663 of 665 cases, and the two self flags are resolved by their listed partners.
4. **The draft adds 14 new general proofs**, and no specific proofs, worked examples or toy calculations. The SPEC had planned none.

---

**Scripts** (`docs\pattern-charge\reviews\check_draft_pattern_charge_scripts\`):
- `census_check.py` (output `census_check_output.txt`);
- `pairs_check.py` (`pairs_check_output.txt`);
- `s027_check.py` (`s027_check_output.txt`);
- `numbers_check.py` (`numbers_check_output.txt`);
- `Scratch_PatternCharge.lean`;
- `run_scratch_when_memory.sh`;
- the logs `memory_log.txt` and `scratch_lean_output.txt` (the stopped third run's header only).
