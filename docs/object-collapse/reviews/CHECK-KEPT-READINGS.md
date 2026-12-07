# CHECK-KEPT-READINGS: the independent check of DERIVE-KEPT-READINGS

**State line.** Written by CHECK-KEPT-READINGS (template T2 of `specs\THEORY_STEP_BRIEFS.md`, which takes template T1 of the series briefs of 4 December word for word; the standing additions read), Sun Dec 6 16:44 PST 2026 (by `date`), finished at the time of the last line. THEORY_COMMON read; GR_PROMPT.md read. I did not write the derivation. Done: the premise audit (Section 2); every claim recomputed by my own script in exact arithmetic (`reviews\scripts\check_kept_readings.py`, output `check_kept_readings.out.txt` beside it: 30 checks, 30 pass); a verdict on 29 claims (Section 1); 18 corrections, each with its place, old words, new words and reason (Section 3); what question 3 waits on, against the Collapse list and the six register rows (Section 5). No claim is DISAGREE. Five corrections narrow a sentence to what its mathematics carries; each is said in so many words (rule 9) in Section 3 and in Section 6. Four corrections make a result stronger than the derivation wrote it. No file changed but this report and its script. No Lean. Next: the deriver's one round of corrections; then the minimum-chain audit of card KR-3.

Paths: TR = `TR\`; AX = `LEAN\patterns\reports\unified\axioms_premises\`; the derivation = `TR\docs\object-collapse\derive\DERIVE-KEPT-READINGS.md` (its own script and output in `derive\scripts\`, used here only to compare outputs).

---

## 0. The author's setup, in his words (msg_1455, 6 December 2026; archived word for word, checked by script)

"I don't think one reading is enough. If there are three degrees of freedom, I think we need three reading (I think). We also collape the past and the future so we can encode velocity. For this, I think we can also "ask what the physics requires" and use that as a constraint. The real hint here is that "collapse is required for life to exist". Our guiding principle can be that is is what allows life to make choices. I think the planks constant is useful here. [...] So, we can think about what would be required for life to choose to do things, and also what is required for anything to happen."

His words are hints: they say where to look. The derivation's quotation of the whole message is exact (check WORDS).

---

## 1. Verdicts

| No. | Claim (place in the derivation) | Verdict | My check (script tag) | Corrections |
|---|---|---|---|---|
| 1 | K1 (i): whole on every turn of ℤ^D ⟺ whole on each basic turn (1.2) | AGREE | K1i | none |
| 2 | K1 (ii): testing a set Γ passes s·⟨Γ⟩*; rank r < D leaves a real family; full rank with ⟨Γ⟩ ≠ ℤ^D passes readings outside sℤ^D (1.2) | AGREE (the family has dimension exactly D − r; "at least" stands) | K1ii-a, K1ii-b, K1ii-c | none |
| 3 | The attribute on a space of D degrees of freedom is D whole readings, one per independent closed turn, with ALL-TURNS (1.2, Result of Step 1) | AGREE AFTER CORRECTION | K1-DJOINT, WORDS-865-FINDING | C2, C17 |
| 4 | K_S: three whole readings (p, q, k) ≅ (j, m, m′), each eigenspace (2j + 1)² members (1.4) | AGREE (and stronger: the three labels are whole by the Form alone, C2) | KS-H4, KS-H3 | none |
| 5 | Each of the six one-dimensional spaces: one label (an index on the intervals, a signed winding on the circles) with the readings of the values and the occupation beside it (1.4) | AGREE (with C2's note on the intervals) | D1D2, D3 | C2 |
| 6 | K2 as stated: k < D readings with whole coefficients never tell the admitted waves apart (1.3) | AGREE (and stronger: under every trip domain) | K2-whole, K2-every-domain | C1 |
| 7 | "No fewer additive readings tell its admitted standing waves apart" (1.3 last paragraph, 1.5, Result of Step 1, 5.2 R487, 7 item 1, 9) | AGREE AFTER CORRECTION (narrowed to whole or rational coefficients; required by the mathematics) | K2-real-FINDING, K2-KF | C1 |
| 8 | K-TOT: a collapse keeps totals only where A3 lists them (1.6) | AGREE (on P1 and P11) | H2 arithmetic | C14 |
| 9 | K-WHOLE: on SEPARATE and the spectator identity a spectator space keeps every reading of every whole (1.6) | AGREE (on P5 and P10; registry 2.5 does not give P10 by itself, Section 5) | Section 5, item 3 | C14 |
| 10 | K-FREE and V2: free motion keeps 2D − 1 of the 2D readings and moves the common clock phase (1.6, 2.3) | AGREE | V2 (rank 5 = 2D − 1 at D = 3) | none |
| 11 | V1: an outcome that carries motion holds twice the readings of a moment (2.1) | AGREE | (linear wave law, mode by mode) | C16 |
| 12 | V3: \|E_P e^{iΘ}\| ≤ 1, equality exactly when Θ is one value on every option of positive odds (2.4) | AGREE AFTER CORRECTION (stronger) | V3-measure | C3 |
| 13 | V3's consequence: where a fringe is observed at full visibility the internal relative phase is carried as one value on every drawn history (2.4, Result of Step 2) | AGREE AFTER CORRECTION (stronger: the shares too; one premise added) | V3-share, V3-general | C4, C15 |
| 14 | "A single value on every history is a motion" (2.4); F4 (B) "act ... by one map on every history" (4.5) | AGREE AFTER CORRECTION (narrowed to one outcome for the prepared input; required by the mathematics) | V3-general | C5 |
| 15 | V4: on a closed turn a whole reading and its angle are not both sharp (2.5) | AGREE AFTER CORRECTION (the formula's conjugate; "adjacent" for the first moment only) | V4-FINDING, V4-second | C6 |
| 16 | H1: REQ-HAPPEN needs kept readings that do not tell every admitted state apart (3.1) | AGREE | (one line) | none |
| 17 | H2 (i) and (ii) (3.2) | AGREE | (one line; G3 recomputed in F1-B-FINDING's table) | none |
| 18 | C1: with Planck's constant, options set apart by at least ħ, finitely many in any window of energy (3.3) | AGREE AFTER CORRECTION ("finitely many" holds for the whole readings only; required by C2 (c) of the same derivation) | C1 | C7 |
| 19 | C2: where a collapse that keeps every total still has room (3.4) | AGREE | (one line) | none |
| 20 | REQ-HAPPEN and REQ-CHOICE used as named HINTS only; no result rests on them (3, 3.6) | AGREE | premise audit, Section 2.2 | C15 |
| 21 | F1: A3's totals allow a neutral tag to turn and exclude the turn for a charged whole (4.2) | AGREE AFTER CORRECTION (with A3 item 5's second total the turn is allowed exactly at Q = 0 and B = 0; narrowed from every neutral whole, and the exclusion widened to the neutral baryons) | F1-B-FINDING, F1-KF, D1D2 | C8 |
| 22 | F2: if every reading of Step 1 were kept whole by whole, no flavour tag could change; FL4 excludes it on P20 (4.3) | AGREE | G3 in F1-B-FINDING | none |
| 23 | F3 / OPL-0105: a strong or electromagnetic channel keeps S, C, B′ "exactly when" its part on K_F is the spectator's (4.4) | AGREE AFTER CORRECTION ("if", not "exactly when"; P21's reach named) | F3-converse, F3-P21-FINDING | C9 |
| 24 | F4 and "the FL3 alarm moves to which reading the tag is" (4.5) | AGREE AFTER CORRECTION | V3-general | C5 |
| 25 | L1: A3 gives no zero chance to 0νββ or to μ⁺ → e⁺γ (4.6) | AGREE AFTER CORRECTION (A3.1's condition on the amount of energy) | L1 | C10 |
| 26 | L2, and "which space carries lepton number and lepton flavour: not yet understood" (4.6) | AGREE | (conditional; one line) | none |
| 27 | R460: a turn reading iJ (J real, nonzero) fails the admission (5.2) | AGREE AFTER CORRECTION (J < 0 is a gain, carried by EXIST-READING, not by `no_wave_of_lossy`) | R460 | C11 |
| 28 | R105: the reversal keeps exactly the states of zero signed winding (5.2) | AGREE AFTER CORRECTION | R105 | C12 |
| 29 | 5.3: what question 3 now waits on | AGREE AFTER CORRECTION (four questions of the list and TRIP-DOMAIN added; question 15 not closed by registry 2.5) | Section 5 | C14 |

Also checked and agreed without correction: the table of Section 5.1 (one line corrected, C13); the Lean cards and their minimum-chain verdicts of Section 6 (KR-1 ONE-LINE, KR-2 ONE-LINE, KR-3 WRITE, KR-4 NOT NEEDED, KR-5 NOT NEEDED, KR-6 ALREADY; one note, C18); the toy box (not recomputed, by the standing addition of 15:12 PST); the author's quotations (exact, check WORDS; two omissions that matter, C17).

---

## 2. The premise audit (done before any recomputation)

### 2.1 Every premise and law, with its label

| Id | Premise | Label in the derivation | Audit |
|---|---|---|---|
| P1 | A3 (A3.1 to A3.4; item 5: charge and the signed baryon number kept in every collapse) | AXIOM | Matches `AX\A3_AND_P0_v0.6.md` items 1 to 5 word for word in substance. Every use of conservation names its item (A3.1, A3.4, item 5). No use of a single number of the amount of energy carried between observers; no zero divergence used as conservation. |
| P2, P3 | Registry 2.1, 2.2 | JUST IS | Matches `THINGS_THAT_JUST_ARE.md` v0.8. The Collapse's workings are not derived anywhere (msg_955 kept). |
| P4 | Registry 2.3 with COL-11 ("one event acts on the whole history with one label") and ALL-TIMES | JUST IS; ALL-TIMES UNTRACED | Registry 2.3's words are "It happens at all times, and carries motion to the next frame"; the "one label" is COL-11 / ALL-TIMES, not the registry's words. V3 writes "(registry 2.3: one event acts on the whole history with one label ...)": the attribution should be to COL-11 (UNTRACED). V3 does not need it: Θ need only be a real function on the options (C15). |
| P5 | Registry 2.5 SEPARATE | JUST IS (msg_1454) | Matches v0.8, entry 2.5. |
| P6 | The standing-wave axiom | AXIOM (msg_1047) | Matches `AX\AXIOM_STANDING_WAVES_v0.5.md`. |
| P6′ | ALL-TURNS: the axiom on every closed turn the wave makes trips round | the axiom's words; UNTRACED as a formalization; msg_865 as HINT | **Finding (C2).** Two readings are packed in it. (a) "Every closed turn": with one basic turn per degree of freedom, ALL-TURNS tests every turn of ℤ^D; the TRIP-DOMAIN reading D-JOINT tests only the joint turn (1, …, 1), which is K1 (ii) with r = 1 (check K1-DJOINT). So ALL-TURNS takes the D-SPACE side of TRIP-DOMAIN, whose home is the axiom's file and which is "not yet understood" there (EP-12). msg_865's second half, not quoted in the derivation, asks that the other side be allowed: "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea." (b) "Closed turn" read to include closed paths of the motion (the out-and-back trip between two held ends on K_F, K_Q and K_S's η; each occupied mode's orbit), where the axiom's words say "a closed turn of its Geometry" (0.5 of the derivation widens it to "a closed path of the wave's motion or of its Geometry"). Both are now named in C2. The label UNTRACED stands. |
| P7 | s = ħ | OBSERVED, used as the anchor; h exact by definition (IMPORT) | Matches anchor AN-1 and COL S-1. |
| P8 | Each space's Form | UNTRACED | As on file (`AX\OBJECT_GEOMETRY_v0.1.md`, its table: K_Q and K_F intervals, K_S = S³ with GEO-S-1, K_C a marked circle, K_I, K_G, K_E circles). |
| P9 | Free motion keeps each mode's energy | DERIVED on P8 | Recomputed (V2). |
| P10 | The spectator identity | FIXED in the library; UNTRACED (question 15) | COL Q-2, C-2, F-2, I-2, G-2, E-2 found in `AX\OBJECT_COLLAPSE_v0.1.md` (lines 351, 387, 404, 421, 438, 453); K_S has none (S-2 is the phase measure): as the derivation says. Registry 2.5 does not give it (Section 5, item 3). |
| P11 | ROLLS-OCCUR | UNTRACED | K-TOT rests on it through P1 (`collapse_keeps_of_conservation` at the input). It is Collapse list question 4, which R487 names: missing from 5.3 (C14). |
| P12 | HIST-DIFF, ONE-T | "HYPOTHESIS" | Not one of the six labels; it is UNTRACED (a hypothesis of collapse-velocity 3.2) (C15). |
| P13 | The odds are a probability measure | DERIVED on UNTRACED premises; used as "some probability measure" | Correct use: V3 holds for every probability measure. |
| P14 | FL2, FL3, FL4, IN3, SP2 | OBSERVED | Match `AX\ATTRIBUTES_BY_SPACE_v0.1.md`, section 2 (FL3: "a neutral meson and its antimeson tag turn into each other in flight"). |
| P15 | The catalogue's quark content and tags | IMPORT, used as constraints (C63) | Correct. Used by me the same way in F1-B-FINDING and F3-P21-FINDING. |
| P16 | KamLAND's resolved fringe | OBSERVED; value not on file at full precision | Correct; nothing in the derivation rests on its value. |
| P17 | The null searches | OBSERVED (constraints) | Correct. |
| P18, P19 | REQ-HAPPEN, REQ-CHOICE | HINT | His words are the HINT; the formal statements (an outcome that differs in a reading an observation can read; two outcomes of positive odds) are the deriver's: UNTRACED as formalizations, as P6′ is (C15). |
| P20 | The tag identifications | UNTRACED | Correct. |
| P21 | Strong and electromagnetic channels leave K_F (and the tag's space) a spectator | UNTRACED | **Finding (C9).** If each quark line of the catalogue occupies K_F (the reading F1 (ii) uses), P21 cannot hold for a channel that adds or removes a line pair: K*⁺ (u s̄) → K⁰ π⁺ adds d d̄ and keeps S; π⁰ → γγ (CL3, an observation of colour's list) removes every line, and light has every store empty (ATTRIBUTES_BY_SPACE row 30). Check F3-P21-FINDING. |
| (unlisted) | "the signed baryon number ... is read on spaces D does not act on" (F1 (i)); the same for the reflection of K_F (F1 (ii)) | none | **Finding (C8).** Not on file: ATTRIBUTES_BY_SPACE row 19, "No single space's reading carries it as derived". It is UNTRACED and must be listed. |
| (unlisted) | V3's link from Θ to the observed visibility: event numbers follow the share on the detector row | none in V3 (named only under carrier (A) of 4.5) | **Finding (C4).** MX-P03, MX-P04 (UNTRACED; Collapse list question 12). The inequality (2.2) is mathematics; the sentence "the observed visibility is V·\|E_P e^{iΘ}\|" rests on question 12. |
| M | Mathematics cited | MATHEMATICS | Every item recomputed (Section 4). |

The law list (0.7) is complete except for the two unlisted premises above. Its verdicts stand: the correspondence of symmetries with kept readings, the uncertainty principle, and lepton-number conservation are named and not used; I found no place that uses them in silence. Nothing comes in from general relativity's description of a region, from straightest paths, from a delay in our own description of a change, from a place singled out, or from the first paper.

### 2.2 The two requirements, as hints

REQ-HAPPEN and REQ-CHOICE enter only in Step 3. H1 is a conditional statement; H2 (ii) is carried by FL4 without REQ-HAPPEN (the derivation says so, and the line holds); C1's spacing is carried by K1 and P7 alone; C2 by V4, H2 (i) and A3's list. Steps 1, 2 and 4 do not use either requirement: I searched the text for P18 and P19 and for their words; the only uses are in Section 3 and in the framing sentences of 0.3 and 9. The guiding principle (life choosing) carries nothing: the derivation says "Nothing here says what does the choosing; LIFE-1 stays on hold (msg_899)". The sentence "That is a finding in the direction of his guiding principle" (3.6) is EXPLANATION and claims nothing beyond C1 and C2. AGREE.

### 2.3 The list of unfounded objections (Section 7 of the derivation), checked

1. Answered by 1.2 and 1.3, after C1 and C2: the place answers it once K2's summary keeps its whole-coefficient condition and P6′ names the trip domain.
2. Answered by 3.2 (ii) and 4.3. Stands.
3. Answered by 2.4 and 4.5 (B), after C3 to C5: a draw among outcomes of different relative phase, or of different shares, lowers the visibility (V3-general).
4. Answered by 4.6 L1. Stands (C10 adds A3.1's condition).
5. Answered by 2.5. Stands (C6 corrects the formula's conjugate).
6. Answered by 4.4, after C9.
7. Answered by Section 6 (G8). Stands.
8. Answered by 4.2, after C8: the restriction comes from A3 item 5's two totals, the charge and the signed baryon number.

Added by this check (with the place that answers each, after the corrections):
9. "One reading can tell every state apart, so 'three readings' is a choice." Answered by C1: K2 holds for every reading with whole or rational coefficients (every turn's reading and every total of whole units); a reading with coefficients independent over the rationals is not the reading of any closed turn.
10. "ALL-TURNS assumes the answer to TRIP-DOMAIN." Answered by C2: it does take the D-SPACE side; on D-JOINT, K1 (ii) gives what passes, and the number D of readings needed (K2) holds on either side.

---

## 3. The corrections (each: place; old words; new words; why). Narrowings required by the mathematics are marked NARROWS; strengthenings STRONGER.

**C1 (NARROWS, required by the mathematics; with a STRONGER half).** Places: 1.3, its last paragraph and its parenthesis; 1.5, first bullet; Result of Step 1; 5.2 R487; 7 item 1; 9.
- Old: "So D additive readings tell every admitted wave apart (the D basic readings themselves do), and no fewer do." and "(A function that codes ℤ^D into one number is not of this kind: it is the reading of no closed turn and does not add over parts.)" and "no fewer additive readings tell its admitted standing waves apart (K2)" and (9) "no smaller set of readings that add up over parts can tell its standing waves apart".
- New: "So D readings tell every admitted wave apart (the D basic readings themselves do), and no fewer readings with whole or rational coefficients in the basic readings do (every reading of a closed turn, by (1.1), and every total of whole units of them). This holds under every trip domain: every whole point of sℤ^D passes every tested set of turns, so K2's two waves are admitted whatever set is tested." and "(A reading whose coefficients are independent over the rationals adds over parts and can tell every whole point apart: on K_S's Form the energy of an ℓ = 1 mode and an ℓ = 2 mode, proportional to √3·n₁ + √8·n₂, tells every pair (n₁, n₂) apart. It is the reading of no closed turn. K2 is about the readings of turns.)" and (9) "no smaller set of readings of closed turns (or of whole combinations of them) can tell its standing waves apart".
- Why: K2's proof needs a nonzero whole vector in the kernel of M, which exists for rational M and need not exist for real M. Check K2-real-FINDING: the minimal polynomial of √(3/8) is 8x² − 3, so n₁√3 + n₂√8 = 0 forces n₁ = n₂ = 0; the reading is exactly additive over the occupied modes (it is the energy, ω² = v²ℓ(ℓ + 2)/r², GEO-X-16). On K_F, where ω_n = nω₁, the energy has whole coefficients and K2 applies (check K2-KF). The narrowing is in the summaries only; the theorem K2 as the derivation states it already carries the condition. The stronger half (every trip domain) is check K2-every-domain, and it means the author's "three readings" does not rest on ALL-TURNS.

**C2 (names what P6′ settles; no result weakened).** Places: 0.6 P6′; 1.2 "What K1 says about the hint"; Result of Step 1; 5.3 item 2; 0.5 (the definition of "degree of freedom (S)").
- Old (P6′): "ALL-TURNS: the axiom holds on every closed turn the wave makes trips round (its words "a closed turn", read as written)".
- New: "ALL-TURNS: the axiom holds on every closed turn the wave makes trips round, and "closed turn" includes the closed paths of the motion (the out-and-back trip between two held ends; each occupied mode's orbit), where the axiom's words say "a closed turn of its Geometry". It takes the D-SPACE side of TRIP-DOMAIN (the axiom's file, its home: which domain is physical is not yet understood, EP-12): D-JOINT tests only the joint turn, K1 (ii) with r = 1, which passes the joint reading whole and leaves D − 1 directions free. msg_865 (HINT) asks for both: "we need a standing wave in all internal dimensions" and "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."".
- New (Result of Step 1, added): "On either side of TRIP-DOMAIN the attribute needs D readings (K2, C1); ALL-TURNS is what makes each of them whole. At the place (S), each space's d_a labels are whole by its Form alone (φ_a a function on K_a, GEO-X-4: single-valued round the α- and β-circles of S³ and round each circle, held at the two ends of each interval, regular at the two ends of η), except a seam candidate on K_C (TRIP-SIGN); ALL-TURNS is needed for their values in units of s and for the readings of the place (V)."
- New (0.5): "(S) ... the number of independent closed turns that label its standing waves: round a closed curve of K_a, or out and back between its two ends ..."
- Why: check K1-DJOINT; msg_865 read whole from the archive (check WORDS-865-FINDING); the axiom's file, "What this axiom does not settle". This keeps K1 at its strength (it was already conditional on P6′) and says which open question P6′ answers.

**C3 (STRONGER).** Place: 2.4, the statement (2.2) and its proof; card KR-3's claim.
- Old: "with equality exactly when Θ takes one value modulo 2π on every option of positive odds."
- New: "with equality exactly when Θ takes one value modulo 2π outside a set of options of zero odds (for a finite or enumerable set of options: on every option of positive odds)."
- Why: for odds with no single option of positive odds (uniform odds on an interval), the old condition is empty and so says nothing; the corrected condition is the exact equality case of |∫e^{iΘ}dP| ≤ 1 (check V3-measure: Θ = 2πu/3 under uniform odds gives |E e^{iΘ}| = sin(π/3)/(π/3) = 3√3/(2π) < 1).

**C4 (STRONGER, and one premise added).** Places: 2.4, the paragraph after (2.2) and "Consequence for the past and the future"; Result of Step 2's state; 0.6 (a premise row).
- Old: "The registered share of the two lines at equal shares and visibility V, averaged over the drawn histories, is (1 − V·Re(e^{iφ}E_P e^{iΘ}))/2 (linearity of the expectation; check F4), so the observed visibility is V·|E_P e^{iΘ}|."
- New: "On each drawn history h let the two lines leave the stretch with amplitudes (a_h, b_h). The share on the detector row at scan phase φ is (|a_h|² + |b_h|²)/2 + Re(ā_h b_h e^{iφ}); averaged over the drawn histories its visibility is 2|E_P[ā b]| ≤ 2E_P|ā b| ≤ E_P(|a|² + |b|²) ≤ 1, and it equals 1 exactly when, outside a set of zero odds, |a_h| = |b_h| = 1/√2 and arg(ā_h b_h) is one value. So full visibility fixes the shares as well as the relative phase on every drawn history; with equal shares on every history it is V·|E_P e^{iΘ}| as before. That event numbers follow the share is MX-P03, MX-P04 (UNTRACED; Collapse list question 12)." Add to 0.6: "P22 | Event numbers on a detector row follow the share (MX-P03, MX-P04) | UNTRACED (question 12) | space-flavour | 2.4, 4.5".
- Why: checks V3-share and V3-general (equal shares and one phase: visibility 1; one share pattern with a different phase on half the histories: √2/2; the same phase with the shares (9/10, 1/10) and (1/10, 9/10) on half each: 3/5). The derivation assumed equal shares on every history; the generalization drops that assumption and fixes the shares too.

**C5 (NARROWS, required by the mathematics).** Places: 2.4, the paragraph "A single value on every history is a motion"; 4.5 (B); "Where the FL3 alarm now sits"; 5.2 R608.
- Old: "If the collapses on a stretch act on a space's state by one map on every drawn history, their composition over the stretch is one map of the state: on that space they cannot be told from a motion between collapses." and (4.5 (B)) "so the collapses in flight act on the tag's space by one map on every history: a motion, not a draw. A turn of a kept sign carried this way is a coupling between lines" and "F4 narrows its second half to collapses that act as one map on every history over the flight".
- New: "Where a fringe is observed at full visibility, the collapses over the stretch leave the two lines' state (both shares and the relative phase, up to one common phase) one value on every drawn history, outside a set of zero odds, for the prepared input. On that input they cannot be told from a motion between collapses." and (4.5 (B)) "so, for the prepared input, the collapses in flight leave one two-line state on every drawn history: on that input, not a draw. A turn of a kept sign carried this way cannot be told, on that input, from a coupling between lines (the class of `two_mode_exchange`)" and "F4 narrows its second half to collapses in flight that leave one two-line state on every drawn history for each prepared input whose fringe is at full visibility".
- Why: V3 (with C4) constrains the outcome of the stretch for the input that was prepared and observed; it says nothing of other inputs, so "one map" (one outcome for every input) is more than it carries, and "is a coupling" is an identification it does not make. Rule 9: this narrows the derivation's sentence; the narrower sentence is what (2.2) with C4 proves. The conditional "wherever a fringe is observed at full visibility" stays: no value on file shows full visibility for any FL3 pair (P16's value is not on file at full precision), and a line that decays inside the stretch lowers |a|² + |b|² and with it the visibility (C4's chain), so a fringe of decaying lines is judged against the free visibility with those decays in it.

**C6 (a formula corrected; no result changed).** Place: 2.5, V4.
- Old: "the first circular moment of its density is m₁ = (1/2π)∫|ψ|²e^{iθ}dθ = Σ_n c̄_n c_{n+1}" and "the past-and-future half is carried by blends (shares and relative phases of two or more adjacent lines)".
- New: "m₁ = (1/2π)∫|ψ|²e^{iθ}dθ = Σ_n c_n c̄_{n+1}" and "carried by blends (shares and relative phases of two or more lines; for the first moment, two adjacent lines)".
- Why: check V4-FINDING gives c₀c̄₁ + c₁c̄₂ for three lines; the derivation's sum is its conjugate, with the same modulus, so (i) to (iii) stand. Check V4-second: the second moment is c₀c̄₂, so two values two apart give an angle reading modulo π.

**C7 (NARROWS, required by the mathematics).** Place: 3.3, C1, and its boxed sentence.
- Old: "In every window of energy the options are finitely many" and "every choice is a choice among options set apart by at least one unit ħ, finitely many in any window of energy."
- New: "In every window of energy the options' whole readings are finitely many" and "every choice of a whole reading is a choice among values set apart by at least one unit ħ, finitely many in any window of energy; where on M3,1 and where along its turns the outcome lands (C2 (c)) are not whole readings, and C1 says nothing of their spacing."
- Why: C2 (c) of the same derivation names the places of landing as open room; they are not points of sℤ^D. Check C1 (15 windings with n² ≤ 50, each pair at least one unit apart). Rule 9: narrowed to what K1 and P7 carry.

**C8 (NARROWS the "allows" half and widens the "excludes" half; required by the mathematics with A3 item 5's second total).** Places: 4.2 (i), (ii), the sentence after the theorem; 5.2 R608; 7 item 8; 9; 0.6 (a premise row).
- Old: "So D keeps every A3 total of the whole (... the signed baryon number, which no single space carries, is read on spaces D does not act on) exactly when J_Q = 0" and "So the kept totals do not stand against FL3: A3 allows the turn exactly where FL3's wording places it, at zero charge, and excludes it for every charged whole." and (9) "the conservation totals allow a neutral kaon to turn into its antikaon and forbid the same turn for any charged particle".
- New: "D keeps the charge total exactly when J_Q = 0, and keeps every A3 total of the whole exactly when J_Q = 0 and D keeps the signed baryon number. Where the signed baryon number is read is not on file (ATTRIBUTES_BY_SPACE row 19: "No single space's reading carries it as derived"); that D (and the reflection of K_F in (ii)) does not act on it is a premise, UNTRACED." and "(iv) The turn of a whole into its catalogue partner (every line and every tag reversed, P15) keeps A3 item 5's totals exactly when Q = 0 and B = 0: A3 allows it for K⁰, D⁰, B⁰ and B_s⁰, the neutral mesons of FL3's wording, and excludes it for every whole with Q ≠ 0 and for every neutral whole with B ≠ 0 (n, Λ, Ξ⁰: B from 1 to −1)." and "So the kept totals do not stand against FL3: A3 allows the turn exactly where FL3's wording places it, at zero charge and zero baryon number, and excludes it for every charged whole and every neutral baryon." and (9) "... and forbid the same turn for any charged particle and for any neutral baryon".
- Why: check F1-B-FINDING (nine wholes; exact fractions). Rule 9: the old wording allowed the turn for every neutral whole; with the second total of A3 item 5 it is allowed only at zero baryon number. The result about FL3 is unchanged, because FL3 is about neutral mesons; the exclusion is wider than the derivation wrote.

**C9 (NARROWS, required by the mathematics; the reach of P21 named).** Places: 4.4, F3; 5.2 R831; 7 item 6.
- Old: "a strong or electromagnetic channel keeps S, C and B′, and its daughters carry their parent's flavour totals, **exactly when** such a channel is a collapse whose part on K_F is the spectator's (P21, UNTRACED)" and "F3: kept exactly when the channel's collapse leaves K_F a spectator."
- New: "a strong or electromagnetic channel keeps S, C and B′, and its daughters carry their parent's flavour totals, **if** such a channel is a collapse whose part on K_F (and on the space that holds the tag) is the spectator's (P21, UNTRACED). The converse is not derived, and it fails as mathematics: a part that multiplies every quadrature by a positive r ≠ 1 keeps the sign of every T_mn and every J_n and is not the identity. If each quark line of the catalogue occupies K_F, P21 cannot hold for a channel that adds or removes a line pair (K*⁺ → K⁰π⁺ adds d d̄ and keeps S; π⁰ → γγ, CL3, removes every line): for those channels F3 does not carry OPL-0105, and what keeps S, C and B′ there (a part on K_F that is not the identity and keeps the signed totals) is not yet understood." and "F3: kept if the channel's collapse leaves K_F a spectator; P21 cannot hold for channels that add or remove a line pair, if each line occupies K_F."
- Why: checks F3-converse and F3-P21-FINDING. Rule 9: "exactly when" becomes "if", and OPL-0105's derivation through F3 reaches fewer channels than "on every daughter-sum identification"; both are what the mathematics carries.

**C10 (a condition named).** Place: 4.6, L1.
- Old: "Neutrinoless double-beta decay, (Z, A) → (Z + 2, A) + 2e⁻, keeps the charge and the baryon number for every Z and A and changes the lepton number by 2 ... Both keep every A3 total, so A3 gives neither a zero chance".
- New: add after "by 2": "; A3.1 keeps the complete amount of energy only where the parent's amount covers the rest energies of the daughters (in one observer's units, A3.2), so for the other nuclei A3.1 gives it zero chance" and "Both keep every A3 total wherever A3.1 is met, so A3 gives neither a zero chance there".
- Why: check L1; A3.1 is one of the totals the sentence names.

**C11 (the carrier of one half named).** Places: 5.2 R460; check I1's line.
- Old: "one trip multiplies the wave by e^{−2πJ/s}, of modulus not 1 (check I1; `no_wave_of_lossy`)".
- New: "one trip multiplies the wave by e^{−2πJ/s}, of modulus not 1: for J > 0 the trips lose size (`no_wave_of_lossy`, which needs ‖u‖ < 1); for J < 0 they gain size, and the average over N trips, (u^N − 1)/(N(u − 1)), grows without bound, so EXIST-READING's nonzero limit fails (no Lean lemma on file for the gain; a card if a page claims it)".
- Why: `TripsWholeTurn.lean` line 178 states `no_wave_of_lossy` with `‖u‖ < 1` only; check R460 (u = 2: (2^N − 1)/N → ∞; u = 1/2: → 0). The result stands for both signs.

**C12 (a sentence made exact).** Place: 5.2 R105.
- Old: "so the states it keeps (up to phase) are those of zero signed winding".
- New: "so the states it keeps (up to phase) are those with c_{−n} = λc_n for every n, |λ| = 1; each of them has zero signed winding, and not every state of zero signed winding is kept (c₂ = √(1/3), c_{−1} = √(2/3)); among pure patterns, only n = 0".
- Why: check R105.

**C13 (one line).** Place: 1.4, the table's last column heading.
- Old: "Single readings on file now (all NOT FIXED except Q-1)".
- New: "Single readings on file now (all NOT FIXED except Q-1 and S-6)".
- Why: COL S-6 is FIXED (`AX\OBJECT_COLLAPSE_v0.1.md` line 372), as the K_S row of the same table says.

**C14 (what question 3 waits on).** Place: 5.3. Add, after item 5:
- "6. **ROLLS-OCCUR** (Collapse list question 4; register R487 names it as missing): K-TOT rests on it through `collapse_keeps_of_conservation` (P11)."
- "7. **ATTACH and PERSISTENCE** (question 11; it names R487)."
- "8. **No drive between collapses** (question 19; it names R487): R487's second clause. V3 gives a constraint where a fringe is at full visibility (C4, C5), not that clause."
- "9. **Event numbers from the squared comparison** (question 12): V3's observed visibility (C4) and carrier (A) of 4.5."
- Item 2 gains: "ALL-TURNS takes the D-SPACE side of TRIP-DOMAIN (EP-12, not yet understood; "The science can tell us", msg_865)."
- Item 3 gains: "Registry 2.5 (SEPARATE) does not give it: a part on K_a that reads only K_a's block need not be the identity (a fixed phase, or any other map of the block, meets 2.5). With registry 2.2 (the Collapse chooses only among the options Granularity provides), the spectator identity holds on K_a exactly when the options passed on K_a are its input alone; that statement is not yet understood (question 15)."
- R460's row gains: "The row names observations that could decide among the remaining readings: IN3 (equal rest energies) and the fall of antihydrogen."
- Why: Section 5.

**C15 (labels).** Places: 0.6 and 2.4.
- P12: "HYPOTHESIS" becomes "UNTRACED (a hypothesis of collapse-velocity 3.2)". P18, P19: "HINT (msg_1455 ...)" becomes "HINT (his words, msg_1455); the formal statement is the deriver's, UNTRACED as a formalization". V3's "(registry 2.3: one event acts on the whole history with one label, so Θ is a function of the drawn history)" becomes "(Θ is a real function on the options of the collapses over the stretch; COL-11's "one label", ALL-TIMES, UNTRACED, is not needed)". Result of Step 2's state: "V3 on P4 and P13" becomes "V3 on P13 (any odds) and, for its observed visibility, P22 (question 12)".
- Why: rule 7 names six labels; a restatement of a hint is the assistant's; the registry's words are "It happens at all times, and carries motion to the next frame".

**C16 (wording, not load bearing).** Place: 2.2.
- Old: "To the D readings of Step 1 (the actions, or the labels), the past and the future add D more on each space: the angles conjugate to them".
- New: "An outcome that carries motion holds 2D numbers per D degrees of freedom (V1): D places and D rates, or, of the same state, D actions and D angles. The angles are what the actions leave open."
- Why: V1 is about places and rates; the actions are themselves functions of both, so "the past and the future add the angles" is a reading of the hint, not V1's content. The number 2D is unchanged.

**C17 (the author's words).** Place: 0.2.
- Add to the msg_865 line its second half (quoted in C2), and to the msg_871 line its sentence on velocity: "I think we might need to include this other premsise (how collapse encoded velicity vectors) via collasing at all points in time." Both are HINTS on exactly the two halves of Step 1 and Step 2; the archive has them (checks WORDS-865-FINDING, WORDS-871-NOTE).

**C18 (a note on card KR-3).** Place: Section 6.
- The card is stated for finite option sets; V3 is claimed for every probability measure. Either the card says "finite" and the general case stays mathematics in words, or the card's statement takes C3's form (P-almost every option). No verdict changes (WRITE stands for the finite statement).

---

## 4. The recomputation (my script; the deriver's outputs only compared)

### 4.1 The script

`TR\docs\object-collapse\reviews\scripts\check_kept_readings.py`, exact arithmetic (sympy 1.14, Python fractions); its output `check_kept_readings.out.txt`: 30 checks, 30 pass. Every number in it is exact; nothing is rounded in a calculation (rule 11); no value of a constant enters (s is carried as 1 in units of itself, every statement being homogeneous in s).

### 4.2 What each check shows, against the deriver's

- **K1 (i), (ii)** (K1i, K1ii-a, K1ii-b, K1ii-c): 1,200 random turns; 298 random tested sets of every rank r < D (D = 2 to 6), the kernel's dimension exactly D − r; 150 full-rank tested sets of index |det| > 1, a dual point outside ℤ^D passing every tested turn; the derivation's two examples. Agrees with the deriver's A1, A2, A2b.
- **D-JOINT** (K1-DJOINT): testing only (1, 1, 1) passes (1/3, 1/3, 1/3). New.
- **K2** (K2-whole; K2-every-domain): 450 random integer matrices, k < D, D = 2 to 6: two different non-negative whole points with equal readings each time; every whole point passes every tested set. Agrees with A3; the second is new (C1's stronger half).
- **K2 with real coefficients** (K2-real-FINDING, K2-KF): Section 3, C1. New.
- **K_S** (KS-H4, KS-H3): for |p|, |q| ≤ 3 and k ≤ 3 (64 waves, against the deriver's 16 at k = 0 and two at k = 1), e^{i(pα + qβ)}cos^{|p|}η sin^{|q|}η P_k^{(a,b)}(cos 2η) solves Δf = −ℓ(ℓ + 2)f with ℓ = |p| + |q| + 2k on GEO-S-1's carrier (with the Jacobi order (|q|, |p|), that is F_k = cos^{|p|}η sin^{|q|}η P_k^{(|q|,|p|)}(cos 2η); the other order fails), checked as a polynomial identity in cos η and sin η reduced by sin²η + cos²η = 1; for 2j = ℓ = 0 to 12, the labels number (ℓ + 1)² and map one to one onto (j, m, m′) by p = m + m′, q = m − m′, k = j − max(|m|, |m′|). Agrees with H3, H4, in more cases.
- **K_Q's value plane** (D1D2, D3): exact symbolic identities. Agree with D1 to D3.
- **F1** (F1-B-FINDING; F1-KF): Section 3, C8; the reflection of K_F for n, m = 1 to 12. The second agrees with E1.
- **F3** (F3-converse; F3-P21-FINDING): Section 3, C9. New.
- **V2** (V2): for D = 3 with frequencies ω, 2ω, 3ω, every witness kept along z_n e^{−inωτ}; the Jacobian of the three actions and three witnesses has rank 5 = 2D − 1 at a rational point. Agrees with B1, B2 and adds the rank.
- **V3** (V3-share, V3-general, V3-measure): Section 3, C3 and C4. Agrees with F1 to F4 on their cases and goes past them.
- **V4** (V4-FINDING, V4-second): Section 3, C6. The deriver's C1 to C3 checked moduli only, which is why the conjugate passed.
- **R460** (R460), **R105** (R105), **L1** (L1), **C1** (C1): Section 3, C11, C12, C10, C7.
- **The author's words** (WORDS, WORDS-865-FINDING, WORDS-871-NOTE): ten quotations found word for word in the archive and in the derivation.

Not recomputed: the toy box (standing addition of 15:12 PST: not load bearing, never recomputed); collapse-velocity 3.4 (i) and the Lean names cited from other pages (cited at their labels; not claims of this derivation).

---

## 5. What question 3 waits on: the derivation's 5.3 against the Collapse list and the six register rows

From `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md` (wave 8) and `TR\plan\OPEN_PROOFS_REGISTER.json` (rows read by key):

| Row | Its "missing" on file | What the derivation gives (after the corrections) | Waits on |
|---|---|---|---|
| R487 KEPT-READING | "The audit of the Collapse (the author, 6 December 2026: 'It's a property of collapse, and we haven't audited collapse yet.'); ROLLS-OCCUR is UNTRACED." Named also by Collapse list questions 4, 11 and 19 | the attribute's d_a readings (K1 on P6′, K2 under every trip domain); kept as totals where A3 lists them, whole by whole on spectator spaces, 2D − 1 by free motion; its second clause constrained, not derived (V3 with C4, C5) | each space's selector (the basis of turns); P6′ with TRIP-DOMAIN (EP-12); ROLLS-OCCUR (question 4); ATTACH and PERSISTENCE (question 11); no drive between collapses (question 19); the spectator identity (question 15) |
| R105 KE-STATE | "A derivation in space-charge-coupling." | K_E's instance; the reversal keeps exactly the states with c_{−n} = λc_n (C12) | E-1's comparison, unit and domain |
| R608 NEUTRAL-TURN | "A coupling between modes on the space that holds the sign (c4's class or wider), or the Collapse on that space; c1 excludes every separable motion." | A3 allows the turn exactly at Q = 0 and B = 0 (C8); a draw in flight excluded where a fringe is at full visibility, for that input (C4, C5) | the tag's identification (P20); question 12; an observation at full visibility for each neutral pair |
| R460 ANTI-REVERSAL | "Not yet understood which of the six readings is physical (attr-antiparticle 3.4)"; kind "OBSERVATION decides" (IN3, the fall of antihydrogen) | the readings iJ excluded for both signs of J (C11); D and the reversal give the same pure pattern | the observations the row names (C14) |
| R831 OPL-0105 | "UNTRACED for its extension to supported branches; no derivation from the three objects." | F3, if the channel leaves K_F a spectator; not for channels that add or remove a line pair, if each line occupies K_F (C9) | P21 and P20; question 15; for pair channels, what keeps S, C, B′: not yet understood |
| R872 LEPTON-KEPT | "A derivation from the three objects of which totals a collapse keeps beyond A3 item 5's list, or the author's word; the searches ... are constraints on it." | L1 (with A3.1's condition, C10); L2 conditional | which space and which reading carry lepton number and lepton flavour (none as built: ATTRIBUTES_BY_SPACE row 20) |

The derivation's five items are each on file as it says (the selector: the axiom's file, "Which turn reads an attribute ... belongs to the space's selector"; the spectator identity: question 15; the tags: R608's "missing"; lepton number: row 20). Missing from its list: questions 4, 11, 12 and 19, and TRIP-DOMAIN beside item 2 (C14).

**Item 3, the spectator identity, after registry 2.5.** Question 15 says "it may follow from SEPARATE". It does not follow from 2.5 alone. 2.5 says each internal space's part of a collapse reads only that space's own block; a part that multiplies K_a's state by a fixed phase, or sends it to any other admitted state of the same block, reads only that block and is not the identity. What 2.5 does give: the part on K_a cannot depend on the other spaces' blocks. With registry 2.2, the part is the identity exactly when the options Granularity passes on K_a are its input alone. Whether that holds on a space an event does not act on is the residue of question 15, and it is not yet understood. Nothing about how the Collapse works is derived here (msg_955).

---

## 6. What is shown and what is not yet shown

**Shown (by mathematics, on the premises named):**
- On a space of D degrees of freedom, D readings are needed among the readings of closed turns, under every trip domain (K2 with C1); with ALL-TURNS each is whole (K1 on P6′, the D-SPACE side of TRIP-DOMAIN). On K_S the three labels (p, q, k) ≅ (j, m, m′) are whole by the Form alone (C2). So the author's "three readings" on K_S is shown on the Form (P8, UNTRACED), without ALL-TURNS.
- A collapse keeps the totals A3 lists (on P11), and a spectator space whole by whole (on P5, P10); free motion keeps 2D − 1 of the 2D readings.
- An outcome that carries motion holds 2D numbers per D degrees of freedom (V1).
- Wherever a fringe of two lines is observed at full visibility, the collapses over the stretch leave both shares and the relative phase one value on every drawn history outside zero odds, for the prepared input (V3 with C3, C4; the observed visibility on question 12).
- The whole readings of the options are at least ħ apart and finitely many in any window of energy (C1 with C7).
- The turn into the catalogue partner keeps A3 item 5's totals exactly when Q = 0 and B = 0 (C8): FL3's neutral mesons are allowed; charged wholes and neutral baryons are excluded.
- A3 gives no zero chance to outcomes that change only lepton number or lepton flavour, wherever A3.1 is met (L1 with C10).
- The readings iJ of a turn fail the admission for both signs of J (C11).

**Not yet shown (exact statements):**
- Which basis of closed turns names each space's d_a readings (each space's selector).
- Which side of TRIP-DOMAIN is physical (EP-12); with it, whether each (V) reading is whole.
- That the options Granularity passes on a space an event does not act on are its input alone (the residue of question 15 after registry 2.5).
- What keeps S, C and B′ in a strong or electromagnetic channel that adds or removes a line pair, if each line occupies K_F (C9).
- Where the signed baryon number is read, and so whether D or the reflection of K_F acts on it (C8).
- Which reading the neutral tag is (P20); whether any FL3 pair shows a fringe at full visibility once each line's own decays are in its free visibility.
- Which space and which reading carry lepton number and lepton flavour.

**Weakened by this check, in so many words (rule 9):** five sentences of the derivation are narrowed to what their mathematics carries: (C1) "no fewer additive readings" becomes "no fewer readings with whole or rational coefficients"; (C5) "one map on every history" becomes "one two-line state on every history for the prepared input", and "is a coupling" becomes "cannot be told, on that input, from a coupling"; (C7) "the options are finitely many" becomes "the options' whole readings are finitely many"; (C8) "allows the turn at zero charge" becomes "at zero charge and zero baryon number"; (C9) "exactly when" becomes "if", with P21's reach named. Each comes with the computation that requires it (Section 3). **Strengthened:** K2 under every trip domain (C1); K_S's three whole labels by the Form alone (C2); V3's equality case for every probability measure (C3); full visibility fixes the shares too (C4); the exclusion of F1 widened to the neutral baryons (C8).

---

## 7. Rule 8 and established physics

The derivation touches four premises of established physics; each is named and none is used: lepton-number and lepton-flavour conservation (the observations that could decide: the null searches for μ⁺ → e⁺γ and for 0νββ, P17, as constraints on the odds); strangeness kept in strong and electromagnetic channels (here F3 on P21, with C9's limit); the uncertainty principle (V4 is Fourier mathematics on a closed turn); the correspondence of symmetries with kept readings (every kept reading computed directly). Where the derivation differs from the textbook picture (lepton number not among A3's totals; the neutral-meson turn read through A3 item 5's two totals), the burden is on the textbook premise, and the derivation names the observation for each. General relativity's premises are not touched beyond A3.1 and A3.4, used as the axiom states them (no single number of the amount of energy carried between observers; momentum at every moment).

---

## 8. For the author

Nothing from this check is his to decide: the corrections are the deriver's to apply, and the questions that remain (TRIP-DOMAIN, question 15, the tags, lepton number) are already on the Collapse list or on file as "not yet understood". One plain-words line for him, if the deriver's Section 9 is sent: "Your three readings on the spin space stand on the spin space's own geometry as it is selected on file (its Form, not yet traced to the three objects), without needing the axiom to be read on every closed turn; that each reading is a whole number on every space needs the standing-wave axiom to hold on every closed turn, which is the open question of whether a pattern in one dimension can be carried by a larger standing wave (your msg_865: 'we need to allow for this idea')."

---

*Finished Sun Dec 6 16:49 PST 2026 (by `date`). Tokens used by this check: roughly 175,000 of the 350,000 budget. Reading done for this check: the derivation whole; THEORY_STEP_BRIEFS whole; the series briefs' T1; THEORY_COMMON whole; PHYSICS_RULES; GR_PROMPT whole; msg_1455, 871, 865, 895, 919, 1446, 1454 from the archive; the Collapse list's questions 3, 4, 11, 12, 15, 19 and its head; the registry v0.8 whole; the standing-wave axiom's file whole; A3_AND_P0_v0.6 whole; ATTRIBUTES_BY_SPACE whole; OBJECT_GEOMETRY's table and ten lines; OBJECT_COLLAPSE's rows "-1" and "-2" of every space and S-6; the six register rows; `TripsWholeTurn.lean` around `no_wave_of_lossy`; the deriver's script output.*
