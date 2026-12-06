**State, Fri 4 Dec 2026, 21:31 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read; 2020 rules read; GR_PROMPT.md read. This is one independent check (template T2, T1's eight points) of Codex's draft `docs\build-particle-overview\codex_draft\BuildParticleOverview.lean` (sha256 `40a29c7bbcaa681b8b836cc554614fe41ea637eb38990a21d8795fecbb6068f8`) and its `CODEX_REPLY.md` (sha256 `a637a3519fde090c650247cc4e1c06cad9748c3bee48b2d6dd0ea3f16eb6bd80`). The check was stopped at 19:49 PST for CATALOG-1 and resumed at 21:29 PST; my files were whole when I resumed, and the draft's hashes had not changed. **Next:** the project manager runs the one edit round on the corrections below (list C1 to C17), then compiles the corrected draft in a patterns copy with the project modules.

**Verdicts, 19 theorems:** AGREE 10; AGREE AFTER CORRECTION 9 (5 proved theorems, and all 4 GAP theorems, on the wording of their GAPs); DOES NOT AGREE 0. **The two STOPs:** both AGREE. Each is right by our rules and names exactly what stops. STOP 1 left out, with it, three parts of step 5 that are not the Collapse's workings (correction C6). **The four GAPs:** each is named, and three need their blocks named more exactly (C7 to C10). The first block of all four is the undefined binding `december`. The electric half of `select_form` is pure mathematics, for Codex. The rest is physics, an observation that is not on file, or the author's A11 and A7. **Nothing of the theory was weakened to make a proof go through.** The draft reframes or refutes nothing. **The strongest new result holds:** for every data edition that has an agreeing point, the QS-10B equations give each constant its smallest fixing set. I recompiled its proof logic; the compatibility hypothesis is needed.

Read: the brief and its common part; ON_THE_2020_LAPTOP.md; THEORY_COMMON.md; T2 and T1; CODEX_CLAUDE_DIVISION.md; the five rule files, PROOF_GATE.md, PHYSICS_IRON_MAN_PROTOCOL.md, GR_PROMPT.md, WORDS.md and the Words section of COMMON_RULES.md; the SPEC, the deriver's brief and the message (81 KB; the SPEC of the up quark in it in full), the draft and the reply in full. In excerpts: `Quarks/Up/Constants.lean`, `Targets/Constants.lean`, `Core/Evidence.lean`, `Core/Premises.lean`, `TripsWholeTurn.lean`, `AntiParityDecide.lean`, `Reversal.lean`, `Confinement.lean`, and the per-space lemmas cited; `claims.json`; `SELECTORS_v0.1.md` (§§1 to 4); `OBJECT_COLLAPSE_v0.1.md` (Layer 1, the exports, COL-1, COL-8, COL-14, COL-25); `PRINCIPLES_DRAFT_v0.6.md` (G4, C1, result 9); `A3_AND_P0_v0.6.md` (A3 note); `ANCHORS_v0.2.md` (AN-1 to AN-11). About 420 KB in all. **Not on this laptop, and not read:** `THINGS_THAT_JUST_ARE.md` (the registry; I read entry 2.1 through the Collapse file, which cites it at COL-8, COL-25 and COL.stop) and `PHYSICS_ARTICLE_TEMPLATE_v0.1.md` (I read the author's msg_1097 and msg_1100 instead).

Scripts, all in `docs\build-particle-overview\reviews\check_draft_build_overview_scripts\`:
- `s1_claims_and_copies.py`: recomputes the freeze counts from `claims.json`, compares the draft with the reply's code block, and counts the theorems, `sorry` terms, GAPs and STOPs;
- `s2_atom_labels.py`: the frozen labels of every atom the draft names;
- `s3_words_and_table.py`: the framing words and the word list; the step table against the SPEC row by row; both quotations against the archive;
- `s4_reversal_readings_exact.py`: the five reversal readings in exact rational and complex arithmetic;
- `s5_constants_editions_exact.py`: the two holders of s_Q, and G, in exact arithmetic;
- `CheckBPO.lean` with `CheckBPO_output.txt`: a Mathlib-only scratch file, compiled by `lake env lean` (exit 0, standard axioms only).

---

## 1. The STOP lines (checked first, against the sources)

**STOP 1, line 198:** "Computing which branch Collapse chooses would supply its workings at registry 2.1."
- **Right by our rules. AGREE.**
  - THEORY_COMMON §5: "the Collapse obeys conservation and its inner workings are out of scope (never derive them)".
  - The SPEC's step 5 ("its workings out of scope (registry 2.1)"), and its list (d), d1. The author (1 December 2026): "We might want to put a note saying "How collapse works is out of scope of this document"."
  - `OBJECT_COLLAPSE_v0.1.md`. COL-8 says which member is drawn is "supplied by Collapse (registry 2.1)". COL-25 lists "Which label is drawn …: OUT OF SCOPE, by his word (msg_955)". COL.stop reads "stops at registry entry 2.1 (just is)".
  - By section 4a.3 of the division, the line falls under "change the author's setup". The author set the draw aside.
- **It names exactly what stops:** the draw (COL-8).
- **Something else was left out with it (a finding, correction C6).** The SPEC's step-5 row also names the Collapse file's C1 to C5, SA-8, BN-P05 and the settled odds. The draft carries only the charge sum, the roster residual and the equal times (`whole_checks`). Codex's note 2.6 says these "require no branch-selection calculation". With no GAP, the draft leaves out:
  - COL.occurs: the odds of the passing options sum to one, and some option has positive odds (`surviving_odds_sum_one`, `exists_positive_choice`);
  - the settled odds, the share of physical volume (THEORY_COMMON 2a; COL.curved-odds; in this root `OddsJoin.c3_odds_eq_f1_odds_iff`);
  - COL.keeps: every conserved total is kept (`collapse_keeps_of_conservation`; A3's note, item 5);
  - SA-8's thirds and BN-P05.

  None of these is the draw: "Holding the odds is not holding how the collapse works" (the Collapse file, COL-7). By rule 9, leaving a result out is watering it down.

**STOP 2, line 291:** "Giving an independently occupied extra direction a readout would change the approved Geometry."
- **Right by our rules. AGREE.**
  - The approved Geometry line (THEORY_COMMON §2) is M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E: seven internal spaces, nine internal dimensions.
  - The SPEC of the up quark, on the anti-up reading 6: "stopped at its readout (it would add a direction to the approved Geometry line)".
  - `AntiParityDecide.lean` says of one extra negative direction: "y is independent unless a construction relates it to the old coordinates. Old observables pull back along projection." The ANTI-P2 README adds: "A mirror acting on the extra direction needs its character there. The square of the metric does not supply it."
  - So a readout for an occupied direction would define new Geometry. By section 4a.3, that is "change … a definition of the object files".
- **Exact, and nothing else is stopped with it.** Readings 1 to 5 are all carried: `reversal_readings`, and the five constructors of `ReversalReading`. Reading 5, the spectator, is carried as the library's `spectator_readout` states it. The STOP decides nothing between the readings. That matches result 9 ("Which reading is physical is not yet understood") and the author's word of 30 November 2026: "We don't get to make this decision. It's what the math and observations tell us."

QS-18 is recorded as unrun, not as a STOP (`entry .join`, `ran = false`). That is right.

## 2. T1's eight points, in order

**1. The premises, audited before any recomputation** (`s2_atom_labels.py`, against `claims.json`).
- Every label in the draft agrees with `claims.json`, or with the SPEC where the SPEC relabels, except three:
  - **`I03_TIME`** is UNTRACED in `claims.json`. Its label note reads: "the atoms state the author's setup (common time …) at the label of the selections OPL-0005/0007, UNTRACED". The draft calls it "A3.4, the reviewed at-once premise" (`whole_checks`) and puts it among "Reviewed object premises" (its register). The content is A3.4's "every change acts at once": A3's note, item 4, and GR_PROMPT A3.4. The SPEC names A3.4 as the library entry of step 5. But no SPEC line relabels the atom; only CU-P11 and C-LIFT are relabelled (the up quark's PORT 4 and c2). Correction C4 gives both, without changing the hypothesis.
  - **`IP3`**: the register says "IP3 … (IMPORT)". UP-V1 and UP-V2 use `IP3_coupling`, which is UNTRACED. `IP3_clock` is the IMPORT one. Correction C13.
  - **The CE worked preparation** (`CE_worked`, COL-P08 to P16, UNTRACED) is among the atoms of UP-V1 and UP-V2, for persistence through the CE event. The register does not name it. Correction C13.
- AXIOM for G1 (TRIP-PHASE, ROUTE-TURN, EXIST-READING; msg_1047) follows the SPEC and the library's own docstrings (`TripsWholeTurn.lean`; SELECTORS §1: "A2 and G1 are AXIOMS"). ANCHOR-EXT OBSERVED, TRIP-SIGN UNTRACED, EL-P5 UNTRACED, AS-P03 to P09 and AS-P11 UNTRACED, BNC-E01 charges OBSERVED and classifications IMPORT: all as frozen.
- Conservation: A3.4 is named for the times. Nothing else of A3 is used.
- Nothing comes in silently:
  - no one number for an amount carried between observers;
  - no zero divergence;
  - no description of a region by general relativity;
  - no straightest paths;
  - no delay. The one "travel" (line 404) is about data that goes with a Form, not a change (word fix in C14);
  - no L;
  - no older document as a source. "RP premise 2" is labelled IMPORT, as the up quark's PORT 11 requires.

**2. Every result recomputed, with my own scripts.**
- **Freeze counts:** `claims.json` has 93 atoms (71 UNTRACED, 20 IMPORT, 2 OBSERVED) and 101 targets. That equals `freezeCounts% = (71, 20, 2, 93, 101)` (s1).
- **The reversal readings:** (1) (−q, +E), (2) (−q, −E), (3) (iq, E), (4) (−q, +E), (5) (−q, E).
  - Proved on local copies of the decoders: `CheckBPO.reading_active`, `reading_bilinear`, `reading_joint`, `reading_hermitian`, `reading_embedded`.
  - Also checked in exact arithmetic at 300 rational points (s4: 300/300 for each).
- **Copied and recompiled, Mathlib only:** `constants_procedure`, `discharge`, `decoupled_read` (CheckBPO).
- **The strongest new result** (`historical_constants`, conjunct 4):
  - I restated it over abstract types. The library lemmas it uses (`kept`, `read_anchor`, `read_candidate`, `reading_cases`, `probe_diff`, `support_suffices`, the anchor row of `holds`) are hypotheses there, each holding for every edition d. The deriver's proof goes through for every d with an agreeing point and never uses edition 1 (`CheckBPO.smallest_sets_every_compatible`).
  - The compatibility hypothesis cannot be dropped. With no point agreeing on the non-anchor rows, the equivalence fails at J = ∅ for every constant (`CheckBPO.iff_fails_without_compatibility`). `distinguishing_nonzero` gives every constant a nonzero inverse entry.
  - Incompatible editions exist in the type `Data`. For example, two meson windows can force an irrational ratio of integer gaps.
- **The two holders of s_Q** (s5):
  - `Fixes.electric_action` (Millikan) gives s_Q/ħ = 18768640/18931629 = 0.99139065106336068597…, that is −0.86093489366393140284 % (40 digits computed; 20 shown). π cancels; h = 6.626 070 15 × 10⁻³⁴ J s exactly.
  - So no point agrees with an edition that holds both holders as rows. "Keep both s_Q holders" therefore means two editions (C9).
  - Millikan's volt conversion 1/300 alone gives 299.792458/300 = 0.99930819333….

**3. The instance requirement, line by line.**
- **`edition_one_constants`:** the general theorem exists (`historical_constants`). The case meets its hypothesis, shown (`Nonempty.edition_one`). No physics is proved inside it. Its statement is the library's `Lemma.smallest_sets`, word for word. PASSES. It is a worked example (edition-1 data) and needs the author's yes by name (gate point 5, G8).
- **`up_electric`:** a projection of `per_space_readout` at the electric space. It is general on the electric Form, and nothing in it is the up's. PASSES; docstring correction C12.
- **`electric_packet`:** applies `admission` after `electric_turn_action`. It is general over every finite family of value-plane data, and no physics is proved inside it. PASSES.
- **`up_exports`:** FAILS as an "instance". `discharge` is a logic lemma (the leaves of a finite proof tree prove its root), and the content comes from QS-11's `up_verdict` and `anti_up_verdict`. It is a citation of UP-V1 and UP-V2 (class P of the up quark's SPEC, which depends on A11), not an instance of a general physical result. Correction C11.
- **`up_card`:**
  - It applies `build_particle`, so the general statement is named.
  - It does not show that the proton meets the hypotheses: hForms, hA2, hG1 and hAnchors are taken, not discharged.
  - The conjunct `up_verdict_goal` comes from `up_exports`, not from `build_particle`. So it does not yet give the SPEC's test, "the up quark as an instance gives UP-V1's statement".
  - Its GAP names only the address equality. Correction C10.

**4. Strength.** Each statement against its SPEC line is in §3, theorem by theorem. No statement is weaker than its SPEC line and none is stronger.
- `select_form`'s electric clause (a second sufficient Form that is not the same Form) is SEL-Q.nonunique, which SELECTORS lists as DERIVED. It is not a new claim.
- Two places say less than their carriers: the step table drops three qualifiers (C2); the reply's sentence on the revised anchors (C16).
- No condition is dropped. Two hypotheses are unused: hObserved and hA2 in `build_particle`, and hTag in `up_card`. They wait for the GAPs that will use them.

**5. The author's words.** Both quotations are exact:
- msg_112, 16 November 2026;
- msg_886, 30 November 2026 (s3). The header gives this one as "30 November, up SPEC §2.1, ruling ID not supplied". The ruling is msg_886 (C15).

No result reads against his words.

**6. Rule 8.** The draft touches no premise of general relativity: no clock rate, ruler, curvature or causal boundary. The deriver's brief kept the block on established physics with Claude, and the SPEC's block (constituent quarks with fixed properties) stands as written. Nothing to check in the draft.

**7. The pull, in both directions.**
- There is no "cannot" in the draft. The GAP comments state what is on file ("No such joint binding is on file"; "no sufficient Form has been selected from their inputs (SELECTORS §4)"), and both are true of the files.
- No sentence of the author's is presented as shown.
- The caveats that are there are carried by the mathematics. "No assertion here identifies a laboratory tag with a mode" is carried by SA-8 and III-up D2. "It addresses a prepared share and makes no assertion about the spectrum of every proton" is carried by III-up §III-33: "the least-energy proton has no fractional share".

**8. The tested equivalences.** Each equivalence has both directions proved:
- `historical_constants` (conjunct 4), and I tried to break it without its hypothesis (point 2);
- `admission`, from the library;
- the reversal identities.

## 3. Verdict for each statement, with the proof gate

The proof gate, for all 19 theorems:
- **G4** (no special place), **G5** (not one objection) and **G6** (not weaker) pass for every theorem: no L, no objection answered, nothing replaced.
- **G9:** a physics proof is owed only for the members of the minimum set marked below.
- **G10:** this check is the review.
- Below: G1 (claim), G2 (not already proved), G3 (GENERAL or SPECIFIC), G7 (needed).

| # | Theorem | Verdict | G1 | G2 | G3 | G7 |
|---|---|---|---|---|---|---|
| 1 | `receipt_coverage` | AGREE AFTER CORRECTION (C1, C2) | a1, a2 | new | about the draft's own strings | **fails**: a transcription check, not a proof of a claim |
| 2 | `edition_details` | AGREE AFTER CORRECTION (C3) | a1, a3, a4 | new | as 1 | only the freeze-count conjunct ties to a file on disk; the rest fails G7 |
| 3 | `discharge` | AGREE | 2.3, 2.4 | new | GENERAL (every finite proof tree) | method (EXPLANATION level) |
| 4 | `decoupled_read` | AGREE | 2.2 | new | GENERAL | the decoupling sits in the type of `read` (A2, the Geometry line, QS-02B's two ports); the theorem is substitution |
| 5 | `per_space_readout` | AGREE | 2.4, card 2 | **re-export** of seven library results, all held in the up's case files | GENERAL in content (each is ∀ over its parameters) | not a new proof; cite the library names; waits on the up quark's c1 GENERAL-MOVE |
| 6 | `admission` | AGREE | 2.5, card 3 | **re-export**: `wave_exists_iff_wholeTurn` ∧ `wave_exists_iff_int` | GENERAL | not a new proof |
| 7 | `candidate_comparisons` | AGREE | 2.5, c3 | **re-export** of `Confinement` | GENERAL | not a new proof |
| 8 | `whole_checks` | AGREE AFTER CORRECTION (C4, C5, C6) | 2.1, 2.6 | new assembly | charge sum and times GENERAL; the **roster residual is a constraint check on the 41 classified wholes** (class C of the up quark's SPEC table; `cases w <;> decide`) | split |
| 9 | `constants_procedure` | AGREE | 2.7, card 5 | new | GENERAL. Its first conjunct restates hCompatible, and the dichotomy is logic (`CheckBPO.dichotomy_is_logic` needs no hypothesis). The content is the least-cardinality fixing subset | yes |
| 10 | `historical_constants` | AGREE (the reply's sentence: C16) | 2.7 (QS-10B), up SPEC 3.9 | conjunct 4 **new**: no library theorem states it beyond `Row.edition1` (searched the patterns root: only `Lemma.smallest_sets`, and the five flavours' `identified` for κ_Q, s_Q, G); conjuncts 1 to 3 re-export `Closed.baseline` and `ForAll.full_rank` | GENERAL over every compatible data edition, on the fixed QS-10B equations (the historical reductions IMPORT, the primitive step UNTRACED) | yes (the strongest result) |
| 11 | `reversal_readings` | AGREE | 2.8, card 6 | assembles library identities; reading 5 new | GENERAL | yes |
| 12 | `select_form` | GAP: AGREE AFTER CORRECTION (C7) | c2, card 1 | n/a | about the one binding `december` (a `sorry`): see §5 | yes |
| 13 | `packet_comparison` | GAP: AGREE AFTER CORRECTION (C8) | c3 | n/a | as 12 | yes |
| 14 | `build_particle` | GAP: AGREE AFTER CORRECTION (C9) | c1, A11 reading 1 | n/a | as 12; waits on A11 (SPEC c1) | yes, under reading 1 |
| 15 | `edition_one_constants` | AGREE | QS-10B | the same statement as `Lemma.smallest_sets` | INSTANCE (worked example, edition-1 data) | the instance check; the author's yes needed (G8) |
| 16 | `up_electric` | AGREE AFTER CORRECTION (C12) | card 2 | re-export of `signed_cosine_readout_closed` | general on the electric Form | not needed |
| 17 | `electric_packet` | AGREE | card 3 | new specialisation | general on the electric turn | yes |
| 18 | `up_exports` | AGREE AFTER CORRECTION (C11, C13) | 2.9, 2.10 | citation of UP-V1 and UP-V2 | class P (depends on A11) | not needed as a proof |
| 19 | `up_card` | GAP: AGREE AFTER CORRECTION (C10) | the SPEC's test case | n/a | INSTANCE (worked example: the proton, 2/3) | the author's yes needed (G8) |

**G8 recount.** The header's "eleven closed general declarations including two inventory checks, four closed substitutions" counts re-exports as new proofs. Under G2 and G8:
- **New general proofs, N = 6:** `discharge`, `decoupled_read`, `constants_procedure`, conjunct 4 of `historical_constants`, `reversal_readings`, and `whole_checks` after its split.
- **Re-exports:** 3 (`per_space_readout`, `admission`, `candidate_comparisons`).
- **Transcription checks:** 2.
- **General specialisations:** 2 (`up_electric`, `electric_packet`).
- **Citation:** 1 (`up_exports`).
- **Worked examples, W = 2** (`edition_one_constants`, `up_card`), each needing the author's yes by name (gate point 5; the up quark's SPEC, (d) d2).
- **S = 0. T = 0.**
- **General GAPs:** 3.

**Compiled.** The project manager's compile (MESSAGES.md, 18:58 PST) stands: exit 0. 15 theorems are free of `sorryAx`: 13 on the standard axioms, and 2 (`receipt_coverage`, `discharge`) on none. 4 are on `sorryAx`. Codex's printed output agrees. My scratch file confirms the self-contained parts only.

## 4. The four GAPs: what blocks each, and whose it is

The first block of all four is the definition `december : Bindings := sorry` (line 363).
- Every statement about `december` is about an undefined term, so none of the four can be frozen as written (T3 hashes a determined statement).
- `december` is the binding of the SPEC's fixed inputs: SEL-Q.generic's tests, the candidate families, `meets`, `sameForm`, the comparisons, the rows and the forward functions. Writing it is a statement-writing (freeze) task, so it is Claude's (division §3: "Freezing every statement before anyone proves it").

| GAP | Named exactly? | What blocks it | Pure mathematics or physics |
|---|---|---|---|
| `select_form` (c2) | Nearly. "bind the published sufficiency proof" says more than is on file: SELECTORS §2 says "The sufficiency theorem is a new declaration to write. No compiled selector is supplied." (C7) | (a) `december`; (b) electric: the Lean of SEL-Q.sufficiency and SEL-Q.nonunique (`select_form_electric`, `electric_form_not_unique`), with the open analytic step W.TRACE.QCFIGE.Q (interval energy data with modal data); (c) the six other spaces: "No Form is selected" (SELECTORS §4, SEL-Q.generic: inputs only) | (b) **pure mathematics** once `Meets` and `SameForm` are frozen (SELECTORS' proof inventory: "Arithmetic" and "Analytic"): **for Codex**. (c) **physics**: a derivation first (SPEC c2), on the theory's own objects (division question 2: yes). Under §4a Codex may draft it; Claude checks it and freezes the statement |
| `packet_comparison` (c3) | Nearly. It omits the electric space, whose comparison is registered (C8) | `december`; which turn the prepared packet makes on colour, flavour, inertia and the two couplings (III-up D4, D5, D15). Electric: TURN-Q, "unique among the two closed turns on file, on the domain D-SPACE" (SELECTORS item 7, RECORDED). Spin: its registered family | **physics** (SPEC c3: "a derivation first, to state") |
| `build_particle` (c1) | `joint`: yes in substance (C9 names `december` and D2, D3). `inventory`: inexact (C9, C16) | (a) `december`; (b) `joint`: one prepared point read by the whole's own wave on every Form, which is a registration not on file (III-up D2, the modal spectrum of an independently tagged whole; D3); (c) `inventory`: rows for AN-1's holder s_Q = ħ (K-Q.6), AN-2 (C) and AN-3 (not registered), and two editions for the two s_Q holders (point 2). G at CODATA 2022 and AN-7 already enter on QS-10B's own rows; (d) the statement exists only under A11 reading 1 (SPEC c1: "waits on A11") | (b) **physics and an observation** (an O leaf); (c) AN-3 waits on **the author's A7** (list (b)); the values (CODATA 2022 G with its uncertainty, h and e exact) are **data, for Codex**; the rows are Claude's freeze; (d) **the author's A11** |
| `up_card` (the SPEC's test) | Partly. It names the address equality only (C10) | `build_particle`'s GAPs; the hypotheses for the proton tag, taken and not discharged; the address of the prepared mode (D2, D3: no tagged readout) | **physics and an observation**; not Codex's |

## 5. The corrections (id, place, old words, new words, why)

None of these weakens a result. Each either says what the carrier says, or restores a qualifier the SPEC carries.

- **C1**, line 65, the docstring of `receipt_coverage`.
  - Old: "DERIVED by lookup in the EXPLANATION inventory."
  - New: "A check of this file's own transcription of the step table (EXPLANATION). It checks no receipt on disk."
  - Why: DERIVED means shown from the three objects and raw observations (PREMISE_RULE 4).
- **C2**, lines 47 to 61, `entry`.
  - Old, the `.read` library cell: "select_form, per-space Geometry". New: "select_form (electric Form sufficient, not unique; no Form selected for the other six), per-space Geometry".
  - Old, the `.constants` library cell: "AN-1/2/3/7/8/9/11". New: "AN-1/2/3 (not registered)/7/8/9/11".
  - Old, the `.reuse` receipt cell: "QS-12 skeletons, QS-13 through QS-17 local". New: "QS-12 skeletons (kernel replay then held), QS-13 through QS-17 local".
  - Why: the SPEC's rows carry these qualifiers (s3). Without them, an unregistered anchor reads like the registered ones.
- **C3**, lines 90 to 93, the docstring of `edition_details`.
  - Old: "DERIVED checks on the dated EXPLANATION transcript. … QS-02A–07 public in v1.2.0, QS-08–17 local. QS-12–14 replay held, whole-library replay reached 3600 s. The gate audit first appears in the up SPEC. No prior overview physics derivations. QS-01 named Claude runners."
  - New: "Checks: the unrun UNI interval; the freeze counts read from claims.json at compile time; three lookups in this file's own lists. Stated in the SPEC, not proved here: QS-02A to QS-07 public in v1.2.0 and QS-08 to QS-17 local; the QS-12 to QS-14 replay held; the whole-library replay at the 3600 s limit; the gate audit first in the up quark's SPEC; no physics derivation of this document on file; the plan named the runners."
  - Why: a docstring states no more than its theorem carries (THEORY_COMMON §5).
- **C4**, line 188, the docstring of `whole_checks`; the same at line 434 (`build_particle`) and at line 550 (the register).
  - Old: "hTime is A3.4, the reviewed at-once premise (I03_TIME)." Line 434, old: "hA3 is A3.4 on the event times."
  - New: "hTime is I03_TIME, UNTRACED in claims.json (the author's setup of one common time, at the label of OPL-0005/0007). Its content is A3.4's 'every change acts at once' (A3's note, item 4), the library entry the SPEC's step 5 names. The relabel of the atom belongs to a new claims.json edition."
  - Why: a premise is not relabelled without its SPEC line.
- **C5**, `whole_checks`, its statement.
  - Old: the conclusion includes the roster residual.
  - New: conclude the charge sum and the equal times only. Cite `Quarks.Up.Wholes.Closed.roster_residual` beside it as a constraint check on the 41 classified wholes (classifications IMPORT).
  - Why: G3. A finite data check bundled into a general theorem makes the whole SPECIFIC (THEORY_COMMON 2a on `odds_greater_in_curved_space`; class C of the up quark's SPEC table).
- **C6**, step 5, after line 198.
  - Old: nothing.
  - New: a call, or a GAP that names its block, for each of these:
    - COL.occurs (`surviving_odds_sum_one`, `exists_positive_choice`; the chance premises UNTRACED);
    - the settled odds (`OddsJoin.c3_odds_eq_f1_odds_iff` on REGION-ACTION, UNTRACED). The general forms `odds_eq_share_of_physical_volume`, `odds_gt_flat_iff` and `curved_odds_strictMono` are in the gemini root, which shares no definitions with this one (B10): a GAP;
    - COL.keeps (`collapse_keeps_of_conservation`, cited "if its hypotheses hold", as the up quark's (d) d1 has it; it is stated on `Roll`, RC-6);
    - SA-8;
    - BN-P05 (OBSERVED on the covered events).
  - Why: the SPEC's step-5 row names them, and the STOP covers only the draw (rule 9: "leaving a result out").
- **C7**, lines 376 to 378, the GAP of `select_form`.
  - Old: "For electric, bind the published sufficiency proof including its energy-space identification."
  - New: "First block: `december` is not yet Lean data (SEL-Q.generic's tests, the candidate families, meets, sameForm). Electric: write the Lean of SEL-Q.sufficiency and SEL-Q.nonunique (SELECTORS §2: derived in prose, Lean to write); its open analytic step is W.TRACE.QCFIGE.Q."
  - Why: SELECTORS §2.
- **C8**, lines 387 to 388, the GAP of `packet_comparison`.
  - Add: "First block: `december.comparison` is not yet Lean data. Electric: TURN-Q on D-SPACE (SELECTORS item 7, RECORDED). Spin: its registered family. Colour, flavour, inertia and the two couplings: not yet understood (III-up D4, D5, D15; SPEC c3)."
- **C9**, lines 431 and 446 to 459, `build_particle`.
  - The docstring adds: "Waits on the author's A11 (SPEC c1)."
  - The `joint` GAP adds: "First block: `december`. Physical block: a registration that reads the whole's own wave on each Form at one prepared point (III-up D2, D3)."
  - The `inventory` GAP. Old: "establish the forward/fixing inventory on the revised AN-1/2/3/7/8/9/11 edition. QS-10B's inverse uses historical rows. AN-3 is unregistered. Keep both s_Q holders."
  - New: "G at CODATA 2022 and AN-7 enter on QS-10B's own rows (torsion: θ.c G; oil and voltage: κ_Q s_Q and 1/κ_Q), where historical_constants holds for every compatible edition. Rows are missing for AN-1's holder s_Q = ħ (K-Q.6), AN-2 (C) and AN-3 (not registered; the author's A7). The two s_Q holders cannot be rows of one edition: Millikan's reduction gives s_Q/ħ = 18768640/18931629, so no point agrees with both. Each holder is its own edition."
  - Why: `Lemma.oil_voltage_torsion`; `ANCHORS_v0.2.md` AN-7; s5.
- **C10**, lines 504 and 522 to 523, `up_card`.
  - The docstring. Old: "Instance of `build_particle`." New: "Instance of `build_particle`; its hypotheses are taken, not discharged (see the GAP)."
  - The GAP adds: "Also assumed for the proton tag, not discharged: hForms, hA2, hG1, hAnchors (they wait on select_form and `december`). The conjunct up_verdict_goal comes from up_exports, not from build_particle."
  - Why: the instance requirement (T1, point 3).
- **C11**, lines 489 to 492, `up_exports`.
  - Old: "Instance of `discharge`. Steps 8–9, the two frozen QS-11 propositions, DERIVED on their named Forms."
  - New: "Citation of UP-V1 and UP-V2 (QS-11; class P of the up quark's SPEC, depending on A11), packaged by `discharge`, which carries no physics."
  - Why: THEORY_COMMON §4.
- **C12**, lines 475 to 476, `up_electric`.
  - Old: "The up's electric call, DERIVED on the electric Form."
  - New: "The electric call of per_space_readout: the general electric readout (`signed_cosine_readout_closed`), with nothing particular to the up."
- **C13**, line 554, the register row "QS-11 physical reading".
  - Old: "… ownership (UNTRACED), IP3 and RP premise 2 (IMPORT)."
  - New: "… ownership (UNTRACED); IP3 (coupling), UNTRACED (UP-V1 and UP-V2 use `IP3_coupling`, not the IMPORT `IP3_clock`); I03-TIME, I03-SPACE and the CE worked preparation COL-P08 to P16 (UNTRACED), for persistence through the CE event; RP premise 2 (IMPORT; UP-V2 and III-10's clause)."
  - Why: the labels as `claims.json` holds them.
- **C14**, words.
  - Lines 551 and 554. Old: "Refer to Chris." New: "Refer to the author." (WORDS. The message Codex received did not contain the name; s3.)
  - Line 404. Old: "travel with the Form". New: "are carried with the Form" (WORDS).
  - The strings "Codex producer", "Claude integrator" and "independent Claude review" (line 72), and "Claude" (line 93): never on a page (WORDS, "On a page, never"). Keep them out of the cards `extract_cards.py` makes.
- **C15**, line 12, the header.
  - Old: "HINT (30 November, up SPEC §2.1, ruling ID not supplied)".
  - New: "HINT (30 November 2026, msg_886)".
- **C16**, `CODEX_REPLY.md`, line 5.
  - Old: "The revised anchors require their own forward equations."
  - New: as C9: G at CODATA 2022 and AN-7 enter on QS-10B's own rows; AN-1's holder, AN-2 and AN-3 need rows of their own.
  - Why: the old sentence says less than the mathematics gives (rule 9).
- **C17**, lines 19 to 21, the header's gate count.
  - Old: "eleven closed general declarations including two inventory checks, four closed substitutions …"
  - New: the G8 recount of §3, with W = 2 and the note that each worked example needs the author's yes by name.

## 6. Rule 14 and the Iron Man protocol

- `CODEX_REPLY.md`'s prose and the docstrings write no meeting point with established physics. The deriver's brief kept the block with Claude.
- s3 finds none of "wrong", "incorrect", "disproves", "refutes", "contradicts", "falsified", "unphysical", "impossible" or "fails" in either.
- The textbook items present are the historical reductions (Stokes drag with slip, the stopping-potential work relation, the inverse-square torsion reduction). They are labelled IMPORT and compared with nothing. **Nothing to reframe.**
- Iron Man: the gaps are logged with what closes each (the draft's Appendix D). The corrections above make that appendix exact.

## 7. What is not yet understood (exact statements)

1. For colour, flavour, inertia, the gravitational coupling and the charge coupling: which turn the prepared packet makes, that is, its comparison cycle (III-up D4, D5, D15).
2. For each of the six spaces other than electric: a Form, selected from SEL-Q.generic's inputs, that meets its tests (SELECTORS §4).
3. A registration that reads an independently tagged whole's own wave on each Form at one prepared point, and the address of a share in it (III-up D2, D3).
4. In mathematics only: the identification in both directions of interval energy data with modal data, carrying energy, turning and evolution (W.TRACE.QCFIGE.Q).
5. The length anchor AN-3 ("what small is", registry 3.3): not registered.

## For the project manager

- **Needs a build** (the 2026 Laptop): the corrected draft, in a patterns copy (it reads `../quarks/reports/claims.json`). Then `#print axioms` and a kernel replay of the 15 theorems free of `sorryAx`. My scratch file covers only the self-contained parts. Its version of `historical_constants` checks the proof logic over abstract types, not the module itself.
- **For Codex:**
  - pure mathematics: the electric half of `select_form` (SELECTORS §2's two statements, once `Meets` and `SameForm` are frozen) and W.TRACE.QCFIGE.Q;
  - data: CODATA 2022 G with its printed uncertainty (carried beside the Lean edition: a Lean real holds no uncertainty), and h and e exact by the SI definition, for the revised editions.
- **For Claude:**
  - the freeze of `december`;
  - the statement form of the four GAP theorems. Note: `historical_constants` is general over editions with a compatibility hypothesis. `build_particle` is stated on one edition. A form over every binding needs the same kind of compatibility hypothesis: for a binding whose rows no point meets, no `Export` exists, since `Export.agrees` requires a point of `agreeing b`. The present GAPs must stay as GAPs, never turned into hypotheses;
  - the derivations of c2 (the six Forms) and c3;
  - the step-5 additions (C6).
- **Kept from the SPEC:** nothing is built before the author answers B3 (the hold on particles), and `build_particle` waits on A11. This draft and its check do not lift either.
- **The message Codex received** (`codex\draft_build_particle_overview\MESSAGE.md`) carries rule 8 in its old wording ("show that parts of general relativity are wrong") and no rule 14 framing block. Later messages should carry both: PHYSICS_FRAMING.md says `codex_dispatch.py` copies the framing block.
- **For the up quark's edit, not this draft's:** UP-V1's persistence through the CE event rests on the CE worked preparation (branch shares p± = 1/2 ± n·S/Q_s; UNTRACED). The up quark's SPEC, (d) d1, sets the CE event's branch values aside. The draft cites UP-V1 whole (`up_exports`, `up_card`).
- **Not on this laptop:** `THINGS_THAT_JUST_ARE.md` and `PHYSICS_ARTICLE_TEMPLATE_v0.1.md`.

## For the author

Nothing to ask. A11, A7 and B3 are already asked. Things to know:
- Codex stopped two lines, and both stops are right.
  - It did not compute which branch the Collapse draws. Your word: how the Collapse works is out of scope.
  - It gave no readout to an occupied extra direction, which would change your approved Geometry. Both antimatter readings with an extra direction stay open, undecided.
- Its strongest new result holds and is general: for every data edition that some point agrees with, each historical constant's smallest fixing set is exactly the readings with a nonzero inverse coefficient.
- One exact result for the constants: Millikan's numbers give s_Q = 0.99139… ħ, exactly 18768640/18931629 of it. So the two holders of s_Q cannot sit in one edition; each is its own edition.
- Nothing of the theory was weakened. The corrections only name labels, blocks and gaps more exactly, and add three step-5 results the draft left out.
- Two worked examples in the draft (the edition-1 constants, and the proton's 2/3 share) will need your yes by name before they go on a page.
