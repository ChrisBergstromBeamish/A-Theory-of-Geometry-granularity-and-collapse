**State: DONE (Sunday 6 December 2026, 20:43 to 21:18 PST by `date`; at 20:51 PST the coordinator added point 8, the author's msg_1489, answered in 4.8).** THEORY_COMMON read; GR_PROMPT.md read (the checked file carries no amount of energy between observers; its one use of conservation is A3.1 as a hypothesis of E9; nothing here uses A3.2 to A3.4). Template T2 of `specs\THEORY_STEP_BRIEFS.md` = template T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points in its order, with the standing additions of THEORY_STEP_BRIEFS. Verdicts: 17 AGREE, 11 AGREE AFTER CORRECTION, 1 DOES NOT AGREE; 16 corrections to DSE (section 11); 6 exact corrections for DERIVE-FOUR-DISTANCE and CHECK-FOUR-DISTANCE, not applied (11b); 6 narrowings and 4 strengthenings listed apart (11a). New: the bell on the causal boundary has no zero, proved (V5). Script 19 PASS of 19; scratch Lean 5 statements plus the deriver's 4, all compiled with `lake env lean`, three standard axioms each; check_words 0. No other file changed. Next: the fixer applies section 11; the controlling session decides on 11b; the author's msg_1486 against reading R1 to R3 of msg_1489 is an ALARM (4.8).

# CHECK-STEP-EVERY-WAVE · the independent check of DERIVE-STEP-EVERY-WAVE (`object-collapse`)

TR = `TR\`; GR = its parent; REG = `RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md` (v0.10, read, not edited); MSL = `LEAN\patterns\minimum-scale\MinimumScale\`; AX = `LEAN\patterns\reports\unified\axioms_premises\`; DSE = the checked file, `TR\docs\object-collapse\derive\DERIVE-STEP-EVERY-WAVE.md`; DFD = `TR\docs\object-granularity\derive\DERIVE-FOUR-DISTANCE.md`; CFD = `TR\docs\object-granularity\reviews\CHECK-FOUR-DISTANCE.md`. V-lines are my script's (`reviews\scripts\check_step_every_wave.py`), E-lines the deriver's.

---

## 0. The answers in brief

- **Verdicts (29 statements, section 3):** 17 AGREE, 11 AGREE AFTER CORRECTION, 1 DOES NOT AGREE (DSE section 11's sentence that DFD's NU-8 and CFD's correction 19 "lack A3's comparison": DFD's own P3, line 78, is A3's comparison; what is wrong there is its label). 16 corrections to DSE (section 11), 6 exact corrections for DFD and CFD (section 11b, not applied: those files are not mine to change), 6 narrowings and 4 strengthenings listed apart (section 11a).
- **Point 1.** S needs exactly one premise beyond the author's entries 2.6 and 2.7, his reading msg_1483, mathematics and the UNTRACED P3: DSE's P4. P4 has two parts. **P4a**, what entry 2.7 compares (the wave against its own copy shifted by the step), had no word of his when DSE was written; since msg_1489 it is a HINT. **P4b**, how a shift acts on a packet (each mode times a unit phase), stays UNTRACED. msg_1474's "Agreed" answered item 2 of the open list as it was pasted to him in chat; the pasted words are not archived. The archive keeps only the session's summary of part (a), "the comparison with the old configuration shifted by one step", which carries P4 on one of its two readings. The written Collapse list (Question 10, before the answers) carries P4 explicitly: "compares the old configuration with the new one as the translate of the packet by the step". So the list's wording carried a reading of P4, not his.
- **Point 2.** Confirmed exactly (V1a to V1c; Lean `two_mode_identity`).
- **Point 3.** A Gaussian law in all four directions puts a share erfc(m_ω/(√2 s_ω))/2 > 0 at negative frequency, so it is not a packet (V3). Gaussian wave vectors at one frequency fail CB-INSIDE (V4). For the admissible cases: **on the boundary (ω = C‖k‖), the isotropic Gaussian law of wave vectors has no zero. This is now PROVED (V5), for every spread and every C, where DSE had only a scan.** Strictly inside (ω = √(W² + C²‖k‖²), W > 0) it is still only a scan. My wider scan (V6b; W/(Cs) from 0.03 to 5, far beyond DSE's region) found no zero. No proof and no counterexample.
- **Point 4.** True: on file the Collapse leaves an outcome among Granularity's options (DERIVE-OPT D-2; COL R3; msg_919). As mathematics, shifts enter only through MS A3 with SUCC-OPT (since msg_1489, the comparison's shift also has his HINT). "NEAREST holds vacuously" is true of the Lean definition `Nearest` only. NEAREST as registry 2.2 words it ("the collapse takes one" of "the next configurations Granularity allows") and as the axioms write it (PRINCIPLES_DRAFT_v0.6 line 72: "its step s_k … is a passing successor …, s_k ∈ S_η(P_k)") includes the membership, so on that wording it fails at a packet with no passing step (Lean `worded_nearest_fails_of_pass_empty`).
- **Point 5.** Quantum mechanics' premise stops holding where DSE says, but DSE's reading-K clause leaves out "at every registered step of the others" (correction 6). FLAT-STEP's own limit is sharper than "none named": it reads one frequency per mode at both ends of a step, and on file two clock rates agree exactly when the integral of f · dr between the places is zero. So FLAT-STEP can hold only across steps where that integral is zero (correction 7). P-CONT: agreed.
- **Point 6.** REFUTED as worded, CONFIRMED in substance. DFD's NU-8 and CFD's correction 19 rest on DFD's P3, "A3: the Collapse compares the configuration with its translate, the pairing". That is this file's P4, but it is labelled "REGISTRY 2.7 … an anchor", and CFD section 1 audited that label "Right". The translate clause is the session's pointer inside the entry. Both files also lack FLAT-STEP for the Gaussian half, and they call a Gaussian law of four-wavevectors a packet. The exact corrections are in section 11b.
- **Point 7.** The deriver's four scratch statements compile again (`lake env lean` from `LEAN\patterns`, exit 0, each on `propext`, `Classical.choice`, `Quot.sound` only). My five also compile (section 9). One narrowing: `pairing_atom_bound` is stated on the Lean packet's bilinear `phase`, so Z1's "no FLAT-STEP" was carried by the hand proof only; my `atom_bound_any_phases` carries it for any measurable phases.
- **Point 8 (msg_1489).** His answer can be read in four ways (R1 to R4, section 4.8). S follows on R1, R2 and R3, which include "(a) for the comparison, (b) for what the Collapse leaves". There, a wave whose overlap with its own shifted copy never reaches zero has no allowed step, **whatever the Collapse leaves and whatever point's move measures the step**. S does not follow on R4, where (b) is the comparison and (a) only its case when the Collapse leaves the shifted copy. On R1 to R3 the result reads against his msg_1486 ("Not really"): ALARM, with the premises listed first (section 4.8).

---

## 1. The premises, audited before any recomputation (template point 1)

| # | DSE's label | Audit |
|---|---|---|
| P1 | REGISTRY 2.7 | Right; the entry's words read at REG line 55. |
| P1r | HINT msg_1483 | Right; the quotation is exact (archive file read). |
| P1g | UNTRACED (the session's pointer "(A3's comparison, X-20; …)") | Right (PREMISE_RULE item 5). |
| P2 | mathematics | Right: |ψ⁻ + e^{iφ}ψ⁺|² has the cross term 2Re(e^{iφ}⟨ψ⁻, ψ⁺⟩) (convention aside), zero for every φ exactly when ⟨ψ⁻, ψ⁺⟩ = 0. Reading "interference" as that cross term is the definition DERIVE-EPSILON-FLOOR Fix C2 uses; it is a definition, not a law. |
| P3 | UNTRACED (X-20 NOT FIXED) | Right. Its scope matters: the mode pairing Σ conj(b⁻_j)b⁺_j/√(Q⁻Q⁺) is the overlap of the two waves when distinct modes give zero overlap in the comparison. Over M3,1 that holds for distinct four-wavevectors. Over M3 at one moment it fails for two modes with one wave vector and two frequencies (the cross term then depends on the moment). P3 carries this choice, as labelled. |
| **P4** | UNTRACED, with hints | **Right when DSE was written (20:44 PST); now it splits (msg_1489, 20:47).** P4a, that the comparison is of the wave with its own copy shifted by the step, is HINT: the author (6 December 2026): "I suppose both are true. It is (a), but (b) is also true." P4b, that the shift multiplies each mode by a unit phase (b_j ↦ b_j e^{iθ_j(X)}, MS A3, `canonical_pairing`'s `hA3`), stays UNTRACED; for Z1 any phases suffice, for Z2 to Z6 and V5 FLAT-STEP is needed. Hint list: "msg_1474's "Agreed" to the list whose item (a) the session worded …" overstates what is on file (point 1, correction 1). |
| P5 | REGISTRY 2.6 | Right. |
| P5g | UNTRACED | Right; not needed. |
| P6 | FLAT-STEP, UNTRACED | Right. |
| P7 | REGISTRY 2.2 (msg_1485) | Right. |
| P8 | SHARE-M, UNTRACED | Right. |
| P9 | MS class UNTRACED as physics; A1 DERIVED with CAL OBSERVED; CB-INSIDE UNTRACED | Right (Granularity file line 552 and `Pairing.lean` line 209 read: quotations exact). |
| P10 | mathematics | Right; the theorems are free (PREMISE_RULE item 12). |

**Missing from the table (no new premise, but unnamed):** the join **J**, which says that a step the Collapse takes from a configuration it registered is subject to 2.7's comparison "one step after". It is the entry's own clause (REGISTRY 2.7, "and one step after"; msg_1475: "Yes, and also with itself on step in the future"). S-T's proof (iv) uses it without naming it (correction 3). DSE's 2.2 quotes registry 2.2 as "d = ‖x‖ + c|t|", the registry's own words; that is right inside a quotation.

**Uses of conservation.** A3.1 only as a stated hypothesis of E9. Right. E8b's momentum is kept by K's definition, not by A3.4. Right.

**What comes in silently** (the template's list): one number for the amount of energy carried between observers: none. Zero divergence used as conservation: none. General relativity's description of a region: none. Straightest paths: none. A delay in our own description: none. A place singled out: none (L appears nowhere). An older document as a source: LEAST_STEP_v0.1, DERIVE-OPT, CHECK-FOUR-DISTANCE and central insight 18 are cited with their labels; the first paper: nowhere. One import is named but not as one: special relativity's one inertial chart over a finite step (FLAT-STEP), named in DSE section 7.

**Law list.** Complete except two rows (correction 10): NEAREST's worded membership clause (point 4) and P4's split (P4a HINT, P4b UNTRACED).

---

## 2. Recomputation (template point 2)

My own script, written without the deriver's (`reviews\scripts\check_step_every_wave.py`, output `check_step_every_wave_output.txt`; hashes in section 10). Lines:

- **V0** (EXACT): the four files DSE section 15 names have the SHA-256 it prints.
- **V1a to V1c** (EXACT): the two-mode identity; zero exactly when p₁ = p₂ > 0 and Δθ ≡ π; the hyperplanes nonempty exactly when the four-wavevectors differ.
- **V2** (60 digits): Z1 with arbitrary phases that are not bilinear, 3 000 random families.
- **V3, V4** (EXACT): the negative-frequency share; the share outside the causal boundary.
- **V5a to V5d** (EXACT and 30 to 40 digits): the proof for the bell on the boundary (section 4.3).
- **V6a, V6b** (COR): the detector finds zeros where they exist; no zero of the bell strictly inside the boundary on seven ranges of W/(Cs).
- **V7** (60 digits): Z3 by my own construction (grouping into at most three sides, each never above one half).
- **V8** (50 digits): Z4's three-point criterion, by numerical roots, a method different from DSE's E5.
- **V9** (EXACT): Z5's cube roots.
- **V10** (60 digits): Theorem K with atoms and an atomless part.
- **V11, V12** (EXACT): E9 and E10.

The deriver's script was not run; its stored output was read only to compare. My values agree with each E-line they recompute: E1a, E1b with V1; E3, E4 with V7; E5a to E5c with V8 (the same 861 vectors, 162 without a zero, the same first example (1/20, 19/40, 19/40)); E6a with V9; E7b, E7c with V3, V4; E8a with V10; E9 with V11; E10 with V12. E12c's least value 0.00798541 is √(2/π) times my least gap on its grid (V5c; its R carries the factor √(2/π)). Physics item 11: every load-bearing line is exact or at 30 to 60 digits. The COR lines are not load bearing and are not computed at full precision.

---

## 3. Verdicts, statement by statement

| # | DSE statement | Verdict | Carrier / reason |
|---|---|---|---|
| D1 | 0.1, 3: S follows only on P4 (unequal: no FLAT-STEP; bell: FLAT-STEP) | AGREE AFTER CORRECTION | Right at 20:44. Since msg_1489, P4a is HINT and P4b with P3 stays UNTRACED; the "Agreed" sentence is the archive's summary (corrections 1, 2) |
| D2 | Theorem S-T | AGREE AFTER CORRECTION | "the steps the Collapse may take … are exactly Z(P)" is stronger than carried: 2.7 allows Z(P), and NEAREST takes one of least d there; J unnamed (correction 3) |
| D3 | instance: unequal two-mode, no FLAT-STEP | AGREE | V1, V2; Lean for any phases: `ne_zero_any_phases` |
| D4 | instance: bell curve, needs FLAT-STEP | AGREE AFTER CORRECTION | Z2's laws are not admissible packets; the admissible bell on the boundary is carried by V5; strictly inside it is not shown (correction 4) |
| D5 | "Without P4": K and O | AGREE | Theorem K (V10), E9 (V11) |
| D6 | with 2.3, on T: Z(P_k) = Z(P_0); every configuration that exists has a nonempty zero set | AGREE | On T the share law is kept (stated "On T"); point 8 gives its scope under (b) |
| D7 | the frame (E10, SHARE-M) | AGREE | V12 |
| D8 | 4.1 admissibility (four bullets) | AGREE | V3, V4; quotations exact |
| D9 | Z1 | AGREE | V2; the Lean |
| D10 | Z2 | AGREE | the standard argument (Lévy continuity), checked line by line |
| D11 | Z3 with the polygon lemma | AGREE | V7; the merge step's bound 2/N ≤ 1/2 checked |
| D12 | Z4 | AGREE | V8 |
| D13 | Z5 | AGREE | V9 |
| D14 | Z6 | AGREE | the product of characteristic functions of independent summands |
| D15 | 4.3 two-mode zero set in the own frame | AGREE | V1; the own frame as mean wave vector zero (DFD section 12) |
| D16 | 4.4 table | AGREE AFTER CORRECTION | row 4's "none" rested on a COR line; now V5 carries it (strengthening S1) |
| D17 | 4.5 table | AGREE AFTER CORRECTION | a row for the bell on the boundary; row 3 narrowed to W > 0 (correction 4) |
| D18 | Theorem K | AGREE | V10; the countable case by compactness, checked by hand |
| D19 | 4.7 | AGREE | V11; R644 cited as a general counterexample |
| D20 | section 5 (Q3) | AGREE AFTER CORRECTION | "NEAREST … forces nothing" holds of the Lean `Nearest` only (correction 5) |
| D21 | section 6 (Q4), S′, no card | AGREE AFTER CORRECTION | msg_1489 changes P4a's label (correction 2); S′ and "no card" stand |
| D22 | section 7 table (physics item 8) | AGREE AFTER CORRECTION | K clause (correction 6); FLAT-STEP's limit (correction 7) |
| D23 | section 8 premise table and law list | AGREE AFTER CORRECTION | J, P4a/P4b, NEAREST's membership (correction 10) |
| D24 | section 9 NU-1 to NU-6 | AGREE AFTER CORRECTION | NU-1 answered in part by msg_1489; NU-4 narrowed by V5 (correction 11) |
| D25 | section 10 objections | AGREE | objection 6 gains V5 (correction 4) |
| D26 | section 11: DFD 0.2/NU-8 and CFD corr. 19 "lack A3's comparison" | **DOES NOT AGREE** | DFD line 78: "| P3 | A3: the Collapse compares the configuration with its translate, the pairing | REGISTRY 2.7 (v0.9; msg_1475, msg_1476): an anchor |", cited by NU-8 ("DERIVED on P3, P4 and registry 2.6", line 324). The premise is there; its label is wrong (correction 8; section 11b) |
| D27 | section 12 For the author | AGREE AFTER CORRECTION | item 1's "Agreed" sentence; msg_1489 (correction 9) |
| D28 | section 14 gate lines | AGREE | N = S = W = T = 0; Z4, Z5 whole classes |
| D29 | section 15 hashes and compile | AGREE | V0; my recompile (section 9) |

---

## 4. The points the brief asked to be settled

### 4.1 Point 1: is S's premise list complete and rightly labelled; what did "Agreed" answer

**Complete.** S needs, beyond registry 2.6 and 2.7, msg_1483's literal reading, P2 and P10 (mathematics) and P3 (UNTRACED): exactly P4, with the join J, which is 2.7's own clause and not a new premise. P5g and P1g are not needed. P7 and P8 are needed only to read the shares and to carry Z(P) between readers. For the bell instance, FLAT-STEP (P6) is also needed. For admissibility, the packet class and CB-INSIDE (P9) are needed. Nothing else enters: NEAREST is not used, and conservation is not used except A3.1 in E9.

**Labelled right when written; since msg_1489, split.** P4a (the comparison is of the wave with its own copy shifted by the step) is HINT: the author (6 December 2026): "I suppose both are true. It is (a), but (b) is also true." P4b (the shift multiplies each of the packet's modes by a unit phase) is UNTRACED. With P3 it gives the overlap A_P(X) = ∫ p_j e^{iθ_j(X)} dμ. For the unequal example, any unit phases suffice. For bilinear phases, FLAT-STEP.

**What "Agreed" answered.** The archive file of msg_1474 (both archives, identical) says: "answering item 2 of the open list (what the Collapse compares: (a) the comparison with the old configuration shifted by one step; (b) distinguishable, a threshold eta below 1; (c) a next step exists; I had asked: fold (b) into the epsilon derivation, derive (c) from his question-7 word, and is "not interfering with its own past and future" the right reading for (a)?). He pasted the first part of my item 2, then wrote:". So:
- the words he saw are not archived. The parenthesis is the session's summary, and the HANDOFF entry of 18:05 PST words the same item as "(a) A3's comparison X-20, (b) A4 distinguishable at eta < 1, (c) A8 a successor exists";
- the summary's wording, "the comparison with the old configuration shifted by one step", carries P4 on one reading (the old configuration compared with its own shifted copy) and not on the other (the new configuration compared with the old one moved by the step, the new one left open);
- the written Collapse list, Question 10 before the answers (`TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.before_answers2.md` line 171), carries P4 outright: "The Collapse compares the old configuration with the new one as the translate of the packet by the step (A3's comparison, X-20)". Nothing on file says that this text is what he pasted;
- his "Agreed" is qualified ("but I don't know if we can derive them, this is more just like logic"), and in msg_1475 he wrote "I'm answering questions pretty fast" of the item's first question. His own reading of part (a), in msg_1475, is "not interfering with its own past and future", which carries no translate. Registry 2.7 took that reading as its text.

So, before msg_1489, the list's wording carried a reading of P4 and his words did not. msg_1489 is the first of his words on the shifted copy.

### 4.2 Point 2: the two-mode formula

|A|² = |p₁e^{iθ₁} + p₂e^{iθ₂}|² = p₁² + p₂² + 2p₁p₂cos Δθ = (p₁ − p₂)² + 2p₁p₂(1 + cos Δθ), exact for every real p₁, p₂, θ₁, θ₂ (V1a; Lean `two_mode_identity`, three standard axioms). With p₁, p₂ ≥ 0 both terms are ≥ 0. So |A| ≥ |p₁ − p₂| at every step with any phases, and A = 0 exactly when p₁ = p₂ > 0 and Δθ ≡ π (mod 2π) (V1b). On FLAT-STEP, Δθ = (ω₁ − ω₂)τ − ⟨k₁ − k₂, s⟩, a linear form on M3,1 with gradient (ω₁ − ω₂, −(k₁ − k₂)). So with equal shares the zero set is a family of parallel hyperplanes, nonempty exactly when the two four-wavevectors differ (V1c). In the particle's own frame (mean wave vector p₁k₁ + p₂k₂ = 0, msg_1485), equal shares give k₂ = −k₁ and the zeros (ω₁ − ω₂)τ − 2⟨k₁, s⟩ ≡ π, as DSE 4.3 says. One wording: "at rest (k₁ = 0) a step in time alone" means the zero set is fixed by the time part alone, τ ≡ π/(ω₁ − ω₂) (mod 2π/|ω₁ − ω₂|), with any space part. Its least step is the pure-time one.

### 4.3 Point 3: the bell-shaped cases, and a proof for the bell on the boundary

- Gaussian in all four directions: the share below ω = 0 is erfc(m_ω/(√2 s_ω))/2 > 0 (V3). `nonneg_ω` asks ω_j ≥ 0 of every mode, so this is not a packet of the class. Confirmed.
- Gaussian wave vectors at one frequency W: the share above ‖k‖ = W/C is erfc(u/√2) + √(2/π)·u·e^{−u²/2} > 0, u = W/(Cs) (V4, by derivative and limit, exact). CB-INSIDE fails. Confirmed. (Its pairing e^{−iWt}e^{−s²‖x‖²/2} has no zero; it is Z2's case.)
- **On the boundary, ω = C‖k‖, the isotropic Gaussian law of wave vectors (any spread s > 0, any C > 0) has no zero. DERIVED on FLAT-STEP, P3 and P4b (V5).** In units s = C = 1 (the general case by A_{s,C}(r, t) = A_{1,1}(sr, sCt)): A(r, t) = √(2/π)/r ∫₀^∞ k e^{−k²/2} sin(kr) e^{−ikt} dk. Put h(u) = u e^{−u²/2} and I(u) = ∫₀^u e^{v²/2} dv. Then:
  1. ∫₀^∞ k e^{−k²/2} sin(ku) dk = √(π/2)·h(u) (exact).
  2. Rc(u) := ∫₀^∞ k e^{−k²/2} cos(ku) dk = 1 − h(u)I(u). By parts Rc = 1 − uG with G(u) = ∫₀^∞ e^{−k²/2} sin(ku) dk. G and e^{−u²/2}I(u) both solve y′ = 1 − uy, y(0) = 0, so they are equal (exact; 40 digits at five points, V5a).
  3. Hence A(r, t) = √(2/π)/(2ir)·[Rc(a) − Rc(b) + i√(π/2)(h(b) − h(a))], a = t − r, b = t + r (against direct quadrature, 30 digits, V5b).
  4. A zero with r > 0 needs h(a) = h(b) =: H and Rc(a) = Rc(b). On that set Rc(a) − Rc(b) = H(I(b) − I(a)) = H∫_a^b e^{v²/2} dv. For t ≥ 0, b = t + r > 0, so H = h(b) > 0; and b > a. So Rc(a) − Rc(b) > 0: **no zero** (V5c). For t < 0, A(r, −t) = conj A(r, t).
  5. At r = 0: Re A(0, t) = (1 − t²)e^{−t²/2} vanishes only at t = ±1, where Im A = ∓√(2/π)·∫₀^∞ k²e^{−k²/2} sin k dk = ∓√(2/π) ≠ 0, the integral being −Rc′(1) = 1 (V5d).

  So DSE's E12c (COR, 30 digits along a grid) is now a proof. In the own frame the mean wave vector is zero, and on SHARE-M (P8) the zero set is one set of events for every reader (E10), so no other frame needs a separate proof. Not covered: an anisotropic or non-centred Gaussian on the boundary.
- **Strictly inside, ω = √(W² + C²‖k‖²), W > 0: a scan only.** DSE's E12b covered W/(Cs) = 0.5, 1, 2 on r ≤ 30C/W, t ≤ 30 to 80/W. My V6b covers W/(Cs) = 0.03, 0.1, 0.3, 0.5, 1, 2, 5, up to t = 400/(Cs) at the smallest value. That is t = 12 C/W there (400 × 0.03 = 12), the range where the wave crosses from its form on the boundary to its slow form. No winding cell, so no zero found where |A| ≥ 10⁻¹¹ (double precision; not load bearing; not computed at full precision). The detector finds zeros where they exist (V6a). In both limits the pairing has none: W → 0 is V5, and W/(Cs) → ∞ gives the free slow-wave Gaussian, whose modulus is a positive Gaussian (not load bearing). **No proof and no counterexample.** NU-4 stands for W > 0. Why no short proof follows (an explanation, not load bearing): with W > 0 the exponent −k²/2 + i(kr − t√(W² + C²k²)) has more than one saddle, so the single-Gaussian factorization of step 3 does not occur.

### 4.4 Point 4: what the Collapse leaves; shifts; NEAREST

- **On file the Collapse leaves an outcome among Granularity's options: TRUE.** DERIVE-OPT 0.1 (CHECKED, its 22 corrections applied): "An option of a collapse is one label o of the collapse's event, together with what the collapse would leave there and the collapsing wave's part there". The Collapse file R3: "what is there after, X⁺ (COL-4; values out of scope, form not yet fixed)". msg_919 (in the older archive only, `wp10_gr\chris_words_2026-11-12`; not in GR\chris_words): "I think codex forgot that collapse can only choose between options that granularity provides". Registry 2.2: "of all the next configurations Granularity allows, the collapse takes one".
- **Shifts enter only through MS A3 with SUCC-OPT: TRUE as mathematics, at the time of writing.** In words, the shift also stood on the adopted one-list item 2 ("a step is the move of the whole wave configuration between two successive collapses", msg_1107), which is a hint toward a move, and on COL-17's gloss ("MS A3's translate of the whole configuration"). DSE lists both. Since msg_1489, the comparison's shift has his HINT; what the Collapse leaves does not ("(b) … which can be a different wave"). One precision: the Lean's SUCC-OPT, `hSucc : ∀ k, cfg (k + 1) - cfg k ∈ Pass (Pk k) η`, makes the step a passing step of the packet before it and leaves `Pk (k + 1)` free. That the configuration after is the translate is DERIVE-OPT section 6's prose, not the Lean's hypothesis. This matters for point 8 (reading R3 is exactly `hSucc` at η = 0).
- **NEAREST holds vacuously with no passing step: TRUE of the Lean `Nearest` only.** `Nearest c η cfg Pk := ∀ k, ∀ s ∈ Pass (Pk k) η, d c (cfg (k + 1) - cfg k) ≤ d c s` (`LeastStep.lean`, read): at an index whose passing set is empty its clause holds (my `nearest_clause_of_pass_empty`, pointwise; DSE's `nearest_of_pass_empty` needs every index empty). NEAREST **as worded** includes the membership:
  - registry 2.2: "of all the next configurations Granularity allows, the collapse takes one at the least distance";
  - the one list's item 1, adopted (msg_1107; `STOP_LIST_FOR_THE_AUTHOR_v1.0.md` line 11), has the same words;
  - PRINCIPLES_DRAFT_v0.6 line 72: "For every collapse k of a pattern, its step s_k = (x_k, t_k) is a passing successor of the packet P_k before it, s_k ∈ S_η(P_k)";
  - COL-12 says the same.

  On that wording NEAREST fails at a packet with no passing step (my `worded_nearest_fails_of_pass_empty`). So "SUCC-OPT, not NEAREST, leaves no step" describes the Lean's split into `Nearest` and `hSucc`. In the author's adopted words, "the collapse takes one" of the configurations Granularity allows is his; what is UNTRACED is that those configurations are the passing translates (A3, A4).

### 4.5 Point 5: physics item 8

- **Quantum mechanics** (IMPORT, comparison side): a state evolves by a unitary group between registrations and need never be at zero overlap with its own earlier state. Its survival amplitude Σ p_j e^{−iE_jt/ħ} is the pairing on time alone, so its mathematics agrees with Z1. Agreement is not a result. Where it stops holding: on 2.7 read literally, every registered step is at zero overlap, on every reading. On T, and on R1 to R3 of point 8, a packet with an empty zero set has no registered step at all. On K, so has a configuration with one mode above half the share, and every registered step of the others is at zero overlap. DSE's section 7 drops this last clause for K (correction 6). The observation: as DSE says, none on file, with the kind named.
- **P-CONT** (general relativity: configurations arbitrarily close): agreed. A_P(0) = 1 and A_P is continuous, so every zero lies at a positive distance from the origin. DFD's π²/4 on the phase law's variance is cited correctly (fifty digits as DFD prints them).
- **FLAT-STEP** (special relativity's one inertial chart over a finite step): DSE says only that our Z2 to Z6 are conditional on it. Where it stops holding can be said more sharply. FLAT-STEP gives each mode one frequency ω_j at both ends of the step. On file, the clock rates at two places agree exactly when the integral of f · dr between them is zero (`same_clock_iff_fdr_integral_zero`, GR_PROMPT section 2). So FLAT-STEP can hold only across steps over which that integral is zero. Across every other step it is not the phase on file, and what the phase is there is not yet written. Where the integral is zero, whether one chart spans the step is not yet understood (CFD 12.1). On special relativity's own premises Z2 to Z6 and V5 are exact. Correction 7.
- The merge: not touched (agreed).

### 4.6 Point 6: DFD's NU-8 and CFD's correction 19

**Refuted as DSE words it ("their premise list lacks A3's comparison or SUCC-OPT"); confirmed in substance.** DFD's premise table, line 78: "| P3 | A3: the Collapse compares the configuration with its translate, the pairing | REGISTRY 2.7 (v0.9; msg_1475, msg_1476): an anchor | every zero, every floor |". NU-8 (line 324) and 0.2's [Fix C19] sentence rest on "P3, P4 and registry 2.6". So A3's comparison (DSE's P4) is in their list, labelled as the author's entry. CFD section 1 audited that label as "Right (registry v0.9, read)". SUCC-OPT is not needed beside it: with the comparison fixed as the wave against its own shifted copy, the allowed steps are Z(P) whatever is left (point 8, R3). What is wrong, exactly:

1. P3's translate clause is the session's pointer inside the entry (PREMISE_RULE item 5). It was UNTRACED when DFD was fixed (20:25 PST); since msg_1489 its comparison half is HINT and its shift half (P4b) stays UNTRACED.
2. NU-8's "every Gaussian law of four-wavevectors" needs FLAT-STEP (DFD's P9), which NU-8 does not list. A Gaussian law in all four directions is not a packet of the class (V3), and the one-frequency case fails CB-INSIDE (DFD's P6).
3. Registry 2.6 has no row in DFD's table (DFD's own candidate list, line 475, item 7, says so).
4. The author's word on the statement, msg_1486, is cited in neither file.

The exact corrections are in section 11b.

### 4.7 Point 7: the scratch Lean, compiled by me

Section 9.

### 4.8 Point 8: the author's msg_1489, "I suppose both are true. It is (a), but (b) is also true."

His question and answer, word for word from the archive file (`GR\chris_words\msg_1489_2026-12-06_both_true_it_is_a_but_b_also_true.txt`): "Do you mean (a) the same wave shifted in space and time, or (b) the configuration as it was before the collapse, which can be a different wave?" and "I suppose both are true. It is (a), but (b) is also true."

**ALARM first (PREMISE_RULE item 8; THEORY_COMMON 5).** Below, S follows on three readings of msg_1489. The author's word on S itself is msg_1486 (6 December 2026, about 20:14): "Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it." msg_1489 (about 20:47) is later but speaks to (a) and (b), not to S. The premises of S on those readings, with their labels:

| # | Premise | Label |
|---|---|---|
| E27 | Registry 2.7: "It compares a wave with itself one step before and one step after: a configuration the Collapse registers does not interfere with its own past and its own future" | REGISTRY (msg_1475, msg_1476) |
| L | 2.7 read literally: no interference at any relative phase, so overlap zero (with P2) | HINT msg_1483; P2 mathematics |
| Ha | (a): the comparison is with "the same wave shifted in space and time" | HINT msg_1489 |
| Hb | (b): it is also with "the configuration as it was before the collapse, which can be a different wave" | HINT msg_1489 |
| SH | P4b with P3: a shift multiplies each mode of a packet by a unit phase, and the overlap is the mode pairing; so the overlap of a wave with its own shift by X is A_P(X) | UNTRACED (MS A3 `canonical_pairing`'s `hA3`; X-20 NOT FIXED) |
| FS | FLAT-STEP, for the bell instances only | UNTRACED |
| E26 | Registry 2.6: "Wherever it acts, a next step exists" | REGISTRY (msg_1474, msg_1476) |
| J | a step the Collapse takes from a configuration it registered is subject to 2.7's comparison "one step after" | 2.7's own clause (msg_1475) |
| OPT | what the Collapse leaves is an option Granularity provides | HINT msg_919; DERIVE-OPT D-2 (checked) |

SH and FS are UNTRACED, so by PREMISE_RULE item 8 the result decides nothing against msg_1486. The conflict is reported as his msg_1486 against SH (and FS), and against the readings R1 to R3 of his msg_1489. Neither his words nor the result is bent.

**Notation.** ψ_k is the configuration left by collapse k, P_k its packet, X_{k+1} ∈ M3,1 the step from collapse k to collapse k + 1. When ψ_{k+1} is not a translate, which point's move X measures is DSE's NU-5. Nothing below depends on it.

**The readings in which (a) and (b) both hold, and what each gives (derived, not chosen):**

- **R1, one configuration under two names.** "Itself one step before" in the sense of (a), T_{−X}ψ_{k+1}, is the configuration before the collapse in the sense of (b), ψ_k. So ψ_{k+1} = T_Xψ_k: the Collapse leaves the shifted copy, and (b)'s "a different wave" is the shifted wave. **S follows** (DSE's S-T, on E27, L, Ha, SH, E26, J). With 2.3, Z(P_k) = Z(P_0) for every k.
- **R2, two tests at every step.** (a) holds for each configuration against its own copies shifted by the steps before and after it, and (b) holds between each configuration and the one before the collapse. A step X from ψ_k then needs A_{P_k}(X) = 0 (by (a), "one step after", with J). The configuration left needs ⟨ψ_k, ψ_{k+1}⟩ = 0 (by (b)) and A_{P_{k+1}}(−X) = conj A_{P_{k+1}}(X) = 0 (by (a), "one step before"). So **X ∈ Z(P_k) ∩ Z(P_{k+1})**, and ψ_{k+1} has zero overlap with ψ_k. If Z(P_k) = ∅ there is no step. **S follows**, and (b) adds two conditions on what is left.
- **R3, (a) for the comparison, (b) for what the Collapse leaves** (the coordinator's example). Each step X from ψ_k is tested by A_{P_k}(X) = 0, and ψ_{k+1} is any option (OPT), a different wave allowed. If Z(P_k) = ∅, no X ∈ M3,1 passes, X = 0 included (A_{P_k}(0) = 1). That holds **whatever ψ_{k+1} is and whatever point's move X measures**. So a wave whose overlap with its shifted copy never reaches zero has no allowed step, and with E26 the Collapse acts only on waves whose zero set is not empty. **S follows.** This is the Lean's SUCC-OPT at η = 0 exactly (on the Lean packet's bilinear phases): `hSucc k : cfg (k + 1) - cfg k ∈ Pass (Pk k) 0` with `Pk (k + 1)` free, and `not_succOpt_of_pass_empty` (DSE scratch) is its one-line consequence.
- **R4, (b) is the comparison and (a) is its case.** The test is ⟨ψ_k, ψ_{k+1}⟩ = 0 (X-20's A(−, +)), and it reads as A_{P_k}(X) = 0 only when the Collapse leaves the shifted copy. **S does not follow.** The question becomes DSE's reading K or O. On K (KEEP-SHARES, UNTRACED), every share law with no mode above half the share, every bell-shaped law among them, has a configuration of zero overlap (Theorem K, V10). The unequal two-mode wave has none among configurations that keep its shares, and none among outcomes on the same two modes that keep Q and E (E9, V11). On O (outcomes on other modes) it is not yet understood (DSE 4.7; R644). R4 takes "It is (a)" as a case of (b), which his sentence orders the other way ("It is (a), but (b) is also true"). That ordering is a fact about the sentence, not a choice made here.

**So, exactly:** S follows on every reading in which (a) is the test applied to the configuration the Collapse acts on, at the step it takes (R1, R2, R3). It does not follow on the reading in which (b) is the test and (a) only its case (R4). The answer to the coordinator's question: under "(a) for the comparison and (b) for what the Collapse leaves" (R3), a wave whose overlap with its shifted copy never reaches zero has **no** allowed step.

**With P4a now his HINT, does S follow?** On R1 to R3, yes. It follows on two registry entries (E26, E27), two of his readings (L: msg_1483; Ha: msg_1489), mathematics, and one UNTRACED premise (SH). The bell instances also rest on FS. In the general case: every packet whose zero set is empty, with no FLAT-STEP for the unequal instance (any phases, `ne_zero_any_phases`), on FS for the infinitely divisible laws (Z2) and for the bell on the boundary (V5). For the bell strictly inside the boundary it is not shown, because no zero set is known to be empty there. What DSE called "UNTRACED as mathematics" in P4 is now UNTRACED only in SH.

**What (b) also being true changes.**
1. On R2 and R3, nothing in S's conclusion. The (a) test on ψ_k alone removes every step when Z(P_k) = ∅.
2. Under (b) with a different wave, S-T's closure "Z(P_k) = Z(P_0) for every k" holds only where the Collapse leaves the translate (R1). Elsewhere each configuration has its own zero set, and S reads: every configuration the Collapse acts on has a nonempty zero set.
3. On R2, (b) adds two conditions on what is left: zero overlap with the configuration before, and the step being a zero of the new configuration's own pairing too. With E26 and OPT, wherever the Collapse acts there must then be an option meeting both. Whether Granularity's options always hold one is not yet understood (DSE's NU-2).
4. That the next configuration is a translate is not needed for S on any of R1 to R3. Of SUCC-OPT, only the Lean's form (the step is a passing step of the packet before) is used.

**On his msg_1486's condition** ("if it follow naturally and we can write a lean proof to prove it"), told, not asked. On R1 to R3 the general step is one line: a packet with Z(P) = ∅ has no step (`not_succOpt_of_pass_empty`, compiled scratch). The unequal instance compiles for any phases (`ne_zero_any_phases`, compiled scratch). The bell on the boundary has a hand proof (V5) and no Lean. The bell strictly inside has neither. Under the pre-proof gate and the minimum-chain audit, no page or SPEC claims S, so no card is proposed here (DSE's verdict stands).

---

## 5. The instance requirement, line by line (template point 3)

DSE carries no worked example (W = 0) and no toy calculation (T = 0). Its instances of S-T name their general statements:
- The unequal two-mode packet → Z1, hypotheses met (an atom of share max(p₁, p₂) > 1/2).
- The bell curve → Z2, hypotheses met (infinitely divisible). The instance is not an admissible packet (corrections 4 and 8 make that visible where it is stated).

Z4's three-point criterion and Z5's three-share class are general counterexamples over whole classes (every spacing, every W, every irrational ρ), each pointing to its general statement. They pass G3. E6b and E12 are corroboration, marked so. My V5 is a general statement over every spread and every C (isotropic and centred); V6b is corroboration.

---

## 6. Strength against the carrier (template point 4)

- **Stronger than carried:**
  - S-T's "exactly Z(P)" (correction 3);
  - 4.4 row 4's "none" on a COR line (now carried by V5);
  - section 7 row 3's "a bell-curve wave read literally has no step on T" for the admissible bell strictly inside the boundary (correction 7);
  - section 5's "NEAREST, registry 2.2's mathematics, forces nothing" (true of the Lean definition, not of the registry's words; correction 5);
  - section 12's "Your "Agreed" … was to the list that worded it so" (correction 9).
- **Weaker than carried:**
  - Z1's Lean is stated on bilinear phases, while the text claims any phases (the text is right; the Lean is now there: `atom_bound_any_phases`);
  - the bell on the boundary, "none found" in NU-4's neighbourhood (now proved).
- **A condition dropped:** J in S-T (iv). **A hypothesis unnamed:** NEAREST's membership clause in the law list.
- **Not weaker than what is on file:** DSE says, rightly, that DFD's NU-8 is stronger than its carriers; its fault is how it says so (point 6).

---

## 7. The author's words (template point 5)

Every quotation in DSE compared with the archive files: msg_1474, msg_1475, msg_1476, msg_1483, msg_1485, msg_1486 (identical in both archives); msg_919 (in `PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` only, not in `GR\chris_words\`; DSE quotes it exactly); msg_1107/1108 and the one list's items 1 and 2 (`STOP_LIST_FOR_THE_AUTHOR_v1.0.md` lines 11 and 13); msg_868. All exact. Two places quote the session, not him, and are named as such in DSE: the header's summary of item 2 (point 1), and the registry's parenthesis. DSE's "the archive's header" wording in section 1 is right; its section 12 wording is not (correction 9). Each quotation is a HINT. msg_1381 ("every particle has an overlap with every other particle within the causal boundary (this includes in the past and future)") speaks of two particles, not of a wave against itself: no conflict with S.

---

## 8. Physics item 8, and the trained habit in both directions (template points 6 and 7)

Physics item 8: point 4.5 (QM's premise, P-CONT, FLAT-STEP; the merge not touched). The burden is put on each premise of established physics, and the observation kind is named.

The trained habit:
- The "cannot" conclusions ("a packet with an empty zero set has no step", "S does not follow on K/O/R4") each list their premises: SH or P4, KEEP-SHARES, X-20. None rests on general relativity's own description of a region.
- In the other direction, no sentence of the author's is claimed as shown. S is the session's sentence, and DSE places the conflict on P4, as PREMISE_RULE item 8 asks.
- Where DSE treats the textbook agreement of Z1 with quantum mechanics, it says "agreement is not a result". Right.
- One place leaned toward caution beyond the carrier: 4.4 row 4 kept the bell on the boundary at "none (COR)" when a two-line proof exists. Now V5.

Both directions of the tested hypothesis (template point 8): S on P4 (⟸) and S without P4 (K, O: fails or undecided) are both computed in DSE. Theorem K, Z3 and Z4 are computed in both directions (V7, V8, V10). Point 8's four readings are computed each way.

---

## 9. The scratch Lean (point 7)

Compiled from `LEAN\patterns` with `lake env lean <file>`, never `lake build`:

- **The deriver's** `LEAN\patterns_codex2\derive_step_every_wave\StepEveryWave.lean`, unchanged (SHA-256 as DSE prints). Exit 0, no error and no warning. `nearest_of_pass_empty`, `not_succOpt_of_pass_empty`, `pairing_atom_bound`, `pairing_ne_zero_of_heavy_set` each depend on [propext, Classical.choice, Quot.sound] (my log: `LEAN\patterns_codex2\check_step_every_wave\recompile_deriver.log`). Notes:
  1. `pairing_atom_bound` is stated on `P.phase x t j = ⟪k j, x⟫ − ω j t`, the bilinear phase, so it carries Z1 on FLAT-STEP's phases. Z1 for any phases is the hand proof, and now `atom_bound_any_phases`.
  2. `nearest_of_pass_empty` asks every index's passing set to be empty. The pointwise statement DSE uses in words is `nearest_clause_of_pass_empty`.
  3. The file's header says "Three statements" and lists three; it holds four (`pairing_ne_zero_of_heavy_set` is the fourth). Scratch only; nothing rests on it.
- **Mine,** `LEAN\patterns_codex2\check_step_every_wave\CheckStepEveryWave.lean`: `atom_bound_any_phases`, `ne_zero_any_phases` (any measurable phases, any mode measure), `two_mode_identity` (every real p, q, a, b), `nearest_clause_of_pass_empty`, `worded_nearest_fails_of_pass_empty`. Exit 0, no error and no warning; each depends on [propext, Classical.choice, Quot.sound] (`compile.log` there). General statements, none a card, none placed. Minimum-chain verdict for each: NOT NEEDED until a page states S, S-T or Theorem K.

---

## 10. Files

- This report: `TR\docs\object-collapse\reviews\CHECK-STEP-EVERY-WAVE.md`.
- Script: `TR\docs\object-collapse\reviews\scripts\check_step_every_wave.py`; output `check_step_every_wave_output.txt` (hashes and run time: section 15).
- Scratch Lean: `LEAN\patterns_codex2\check_step_every_wave\CheckStepEveryWave.lean`, `compile.log`, `recompile_deriver.log`.
- No other file changed. DFD, CFD, DSE, REG and the Lean roots were read, not edited.

---

## 11. Corrections to DSE (for the fixer; each: place, old words, new words, why)

1. **Section 1, row P4 (line 40), and 0.1 (line 11).** Old (0.1): "(UNTRACED as mathematics: central insight 18; the session's wording of item (a), "the comparison with the old configuration shifted by one step", to which the author wrote "Agreed" in msg_1474; the registry's pointer "(A3's comparison, X-20)")". New: "in two parts: P4a, what entry 2.7 compares at a step X is the wave the Collapse acts on against the same wave shifted by X (HINT since msg_1489, the author, 6 December 2026: "I suppose both are true. It is (a), but (b) is also true."; its readings: CHECK-STEP-EVERY-WAVE 4.8); P4b, the shift multiplies each mode by a unit phase, b_j ↦ b_j e^{iθ_j(X)}, so that with P3 the overlap is A_P(X) (UNTRACED: MS A3, `canonical_pairing`'s `hA3`; central insight 18). msg_1474's "Agreed" answered item 2 of the open list as pasted in chat; the archive keeps only the session's summary of its part (a), "the comparison with the old configuration shifted by one step"; the Collapse list's Question 10 as written before the answers carried the translate outright ("compares the old configuration with the new one as the translate of the packet by the step")". In row P4's hints: the same replacement for "msg_1474's "Agreed" to the list whose item (a) the session worded …", and add msg_1489. Why: point 1; msg_1489 is later than DSE.
2. **State line, 0.4 (line 14), section 6 (line 179).** Old: "S follows from the author's entries only with P4, which is UNTRACED as mathematics and which his latest word on S (msg_1486) does not take as his meaning." New: "S follows from registry 2.6 and 2.7 with the author's readings msg_1483 (literal) and msg_1489 ((a), on the readings R1 to R3 of CHECK-STEP-EVERY-WAVE 4.8) and P4b with P3 (UNTRACED); the bell instances also on FLAT-STEP. It does not follow on reading R4. His word on S itself, msg_1486 ("Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it."), stands; the result reads against it (ALARM, premises in CHECK-STEP-EVERY-WAVE 4.8)." Why: point 8.
3. **Theorem S-T (line 68) and its proof (iv) (line 70).** Old: "the steps the Collapse may take from a packet P are exactly Z(P)." New: "the steps entry 2.7 allows from a packet P are exactly Z(P), and every step the Collapse takes from P lies in Z(P) (on NEAREST, registry 2.2, one of least d there)". In (iv), after "Registry 2.6, "Wherever it acts, a next step exists":" add "with J, 2.7's own clause that a step the Collapse takes is compared "one step after" (msg_1475)". Why: NEAREST chooses among the zeros; J was used unnamed. Narrowing N1.
4. **The bell instance (line 74), 0.2 (line 12), table 4.4 row 4 (line 128), table 4.5 (after line 136), NU-4 (line 225), objection 6 (line 238).**
   - Line 74, after "(a Gaussian law of linear phases)": add "Z2's laws are not admissible packets (4.1). Of the admissible bell-shaped laws, the isotropic Gaussian law of wave vectors on the boundary (ω = C‖k‖, every spread, every C) has Z(P) = ∅, DERIVED on FLAT-STEP (CHECK-STEP-EVERY-WAVE V5: on h(a) = h(b) = H > 0, Rc(a) − Rc(b) = H∫_a^b e^{v²/2} dv > 0); for ω = √(W² + C²‖k‖²), W > 0, no zero is found and none is proved".
   - Line 128, carrier: old "E12c (COR, 30 digits)"; new "CHECK-STEP-EVERY-WAVE V5 (DERIVED on FLAT-STEP; E12c corroborates)".
   - Table 4.5: new row "| isotropic Gaussian wave vectors on the boundary (ω = C‖k‖) | empty | FLAT-STEP | CHECK-STEP-EVERY-WAVE V5 |"; the row "Gaussian wave vectors inside the boundary" becomes "Gaussian wave vectors strictly inside the boundary (W > 0) | none found (E12b; CHECK V6b, W/(Cs) from 0.03 to 5)".
   - NU-4: after "none found (E12b), not proved" add "(on the boundary, W = 0, none: CHECK-STEP-EVERY-WAVE V5)".
   - Objection 6: "None found" → "On the boundary none, proved (CHECK V5); strictly inside none found (E12b, CHECK V6b)".

   Why: point 3. Strengthening S1; narrowing N2 (Z2 is not the admissible bell).
5. **Section 5, line 163; 0.3 (line 13); objection 2 (line 234).** Old: "So NEAREST, registry 2.2's mathematics, forces nothing on a packet with no passing step." New: "So the Lean definition `Nearest` forces nothing at a packet with no passing step (pointwise: `nearest_clause_of_pass_empty`, CHECK scratch). NEAREST as registry 2.2 words it ("of all the next configurations Granularity allows, the collapse takes one at the least distance"; the one list's item 1, msg_1107) and as the axioms write it (PRINCIPLES_DRAFT_v0.6 line 72: "its step s_k = (x_k, t_k) is a passing successor of the packet P_k before it, s_k ∈ S_η(P_k)"; COL-12) includes the membership, and on that wording fails at a packet with no passing step (`worded_nearest_fails_of_pass_empty`). The split into `Nearest` and `hSucc` is the Lean's." In 0.3 and objection 2: "NEAREST" → "the Lean's `Nearest`". Why: point 4. Narrowing N3.
6. **Section 7, row 1 (line 191), and 0.5 (line 15).** Old: "on reading K only at configurations with one mode above half the share." New: "on reading K at configurations with one mode above half the share (no registered step at all) and at every registered step of the others". Why: on 2.7 literal every registered step is at zero overlap on every reading (the row's own first sentence).
7. **Section 7, row 3 (line 193).** Old: "On special relativity's own premises Z2 to Z6 are exact, so on its premises a bell-curve wave read literally has no step on T. On our side they are conditional on FLAT-STEP". New: "On special relativity's own premises Z2 to Z6 and CHECK-STEP-EVERY-WAVE V5 are exact, so on its premises a packet whose share law is infinitely divisible, or is the isotropic Gaussian law of wave vectors on the boundary, read literally, has no step on T; for the bell strictly inside the boundary that is not shown. Where FLAT-STEP stops holding: it reads one frequency for each mode at both ends of the step, and the clock rates at two places agree exactly when the integral of f · dr between them is zero (`same_clock_iff_fdr_integral_zero`); so FLAT-STEP can hold only across steps over which that integral is zero, and across every other step it is not the phase on file (what the phase is there is not yet written); where the integral is zero, whether one chart spans the step is not yet understood (CHECK-FOUR-DISTANCE 12.1). On our side Z2 to Z6 and V5 are conditional on FLAT-STEP". Why: point 5. Narrowing N4; strengthening S4.
8. **Section 11, line 247.** Old: "their premise list lacks A3's comparison or SUCC-OPT (this file's P4), and, for "every Gaussian law of four-wavevectors", FLAT-STEP". New: "their premise list carries A3's comparison as DERIVE-FOUR-DISTANCE's P3 ("A3: the Collapse compares the configuration with its translate, the pairing", line 78), labelled "REGISTRY 2.7 (v0.9; msg_1475, msg_1476): an anchor", which CHECK-FOUR-DISTANCE section 1 audited "Right"; the translate clause is the session's pointer inside the entry (PREMISE_RULE item 5), so the label is what is wrong; and, for "every Gaussian law of four-wavevectors", it lacks FLAT-STEP (the exact corrections: CHECK-STEP-EVERY-WAVE 11b)". Why: D26. Narrowing N5.
9. **Section 12, item 1 (line 253).** Old: "Your "Agreed" of msg_1474 was to the list that worded it so ("the comparison with the old configuration shifted by one step")." New: "Your "Agreed" of msg_1474 answered the list item as it was pasted to you; the archive keeps only the session's summary of it, "the comparison with the old configuration shifted by one step". Since then you wrote (msg_1489): "I suppose both are true. It is (a), but (b) is also true." Where the comparison is the wave the Collapse acts on against its own copy shifted by the step it takes, S follows whatever the Collapse leaves; where the comparison is the configuration left against the one before, and the shifted copy is only the case where the Collapse leaves it, S does not follow." And in its last sentence, "the bell-curve example also needs the flat chart" → "the bell-curve examples also need the flat chart (and for a bell strictly inside the causal boundary no zero-free proof exists yet)". Why: point 1, point 8. Narrowing N6.
10. **Section 8, premise list and law list (lines 203 to 216).** Add: "J: a step the Collapse takes from a configuration it registered is compared "one step after" (REGISTRY 2.7's own clause, msg_1475)". Replace the law row "A3's comparison (P4) … UNTRACED" with two rows: "P4a, the comparison with the same wave shifted | HINT (msg_1489) | S, S-T | his word, not a law to review" and "P4b, a shift multiplies each mode by a unit phase (with P3, the overlap is A_P) | UNTRACED | S, S-T, NU-8 of DERIVE-FOUR-DISTANCE | law list". Add "NEAREST as worded (the step taken is one of the next configurations Granularity allows) | the author's AXIOM (msg_1102, msg_1107) | least_step's hSucc in words; on A3, A4 (UNTRACED) it is `s_k ∈ S_η(P_k)` | just is". Why: points 1, 4.
11. **Section 9, NU-1 (line 222).** Old: "Whether what entry 2.7 compares at a step is the old packet's own translate (P4), or the configuration the Collapse leaves against the old one (X-20's A(−, +) with a b⁺ that is not a translate). S holds on the first and does not follow on the second." New: "The author answered (msg_1489): "I suppose both are true. It is (a), but (b) is also true." What is not yet understood: which of the readings R1 to R4 of "both" (CHECK-STEP-EVERY-WAVE 4.8) the entries carry. S holds on R1 to R3 and does not follow on R4." Why: point 8.
12. **Section 6, line 183.** Old: "compiles in the general case (any mode measure)". New: "compiles in the general case (any mode measure, on the Lean packet's phases ⟨k_j, x⟩ − ω_j t; for any phases: CHECK-STEP-EVERY-WAVE `atom_bound_any_phases`)". Why: point 7.
13. **Section 3, "What S-T says with registry 2.3" (line 82).** After "On T the share law is the same at every step, so Z(P_k) = Z(P_0) for every k" add: "(where the Collapse leaves a different wave, msg_1489's (b), each configuration has its own zero set, and the statement reads: every configuration the Collapse acts on has a nonempty zero set, on R1 to R3 of CHECK-STEP-EVERY-WAVE 4.8)". Why: point 8.
14. **Section 4.3 (line 119).** Old: "at rest (k₁ = 0) a step in time alone, τ = π/|ω₁ − ω₂| first; at one frequency (ω₁ = ω₂) a step in space alone". New: "at rest (k₁ = 0) the zero set is fixed by the time part alone (any space part), its least step the pure-time τ = π/|ω₁ − ω₂|; at one frequency (ω₁ = ω₂) it is fixed by the space part alone (any time part)". Why: the hyperplanes τ = const contain mixed steps (point 2).
15. **Section 15, the Lean bullet.** Add: "the header's "Three statements" lists three of the four (`pairing_ne_zero_of_heavy_set` is the fourth)". Why: point 7 (scratch; nothing rests on it).
16. **Section 1, P3 row (line 39).** Add: "(over M3,1 distinct four-wavevectors give zero overlap; over M3 at one moment two modes with one wave vector and two frequencies do not, so P3 carries the choice of the comparison's domain)". Why: point 1, the scope of P3.

### 11a. Narrowings and strengthenings, listed apart (physics item 9: what, where, why)

Narrowings (each: no premise of general relativity is assumed by the narrower wording; the burden stays where DSE puts it):
- **N1** (corr. 3): S-T's "exactly Z(P)" becomes "2.7 allows exactly Z(P); every step taken lies in it". Why: NEAREST picks among the zeros.
- **N2** (corr. 4): the bell instance through Z2 is named as not an admissible packet. Why: V3, V4. (Its strengthening S1 covers the admissible bell on the boundary.)
- **N3** (corr. 5): "NEAREST forces nothing" becomes "the Lean's `Nearest` forces nothing". Why: the worded axiom includes the membership.
- **N4** (corr. 7): "a bell-curve wave … has no step" on special relativity's premises is restricted to infinitely divisible laws and the bell on the boundary. Why: strictly inside the boundary nothing is shown.
- **N5** (corr. 8): "lacks A3's comparison" becomes "carries it under a wrong label". Why: DFD line 78.
- **N6** (corr. 9): "Your Agreed was to the list that worded it so" becomes "to the item as pasted; the archive keeps a summary". Why: the archive file's header.

Strengthenings:
- **S1** (corr. 4): the isotropic Gaussian bell on the boundary has no zero, proved for every spread and every C (V5), where DSE had a COR line.
- **S2** (corr. 12): Z1 for any phases is carried in Lean (`atom_bound_any_phases`).
- **S3** (corr. 1, 2): P4a has the author's HINT (msg_1489); S follows on R1 to R3 with only SH (and FLAT-STEP for bell instances) UNTRACED.
- **S4** (corr. 7): FLAT-STEP's limit is named (where the integral of f · dr across the step is not zero).

### 11b. Exact corrections for DERIVE-FOUR-DISTANCE and CHECK-FOUR-DISTANCE (point 6; for the controlling session; NOT applied here)

1. **DFD section 3, row P3 (line 78).** Old: "| P3 | A3: the Collapse compares the configuration with its translate, the pairing | REGISTRY 2.7 (v0.9; msg_1475, msg_1476): an anchor | every zero, every floor |". New: "| P3 | A3: the Collapse compares the configuration with its translate, the pairing | the comparison with itself one step before and one step after: REGISTRY 2.7 (v0.9; msg_1475, msg_1476); "the same wave shifted in space and time": HINT (msg_1489: "I suppose both are true. It is (a), but (b) is also true."; its readings, CHECK-STEP-EVERY-WAVE 4.8); the shift's action on the modes (each multiplied by a unit phase, `canonical_pairing`'s `hA3`) and the overlap as the mode pairing (X-20): UNTRACED (MS A3; central insight 18; the registry's "(A3's comparison, X-20; …)" is the session's pointer, PREMISE_RULE item 5) | every zero, every floor |". Why: point 6, item 1.
2. **DFD NU-8 (line 324) and 0.2's [Fix C19] sentence.** Old: "and every Gaussian law of four-wavevectors (|A| = exp(−q_P/2)). With registry 2.6 ("Wherever it acts, a next step exists") the Collapse acts only on packets whose zero set is not empty (DERIVED on P3, P4 and registry 2.6)." New: "and, on P9, every packet whose share law is infinitely divisible (a Gaussian law, |A| = exp(−q_P/2), among them; a Gaussian law in all four directions has negative frequencies and is not a packet of the class, and a Gaussian law of wave vectors at one frequency fails P6) and the isotropic Gaussian law of wave vectors on the boundary, ω = C‖k‖ (CHECK-STEP-EVERY-WAVE V5). With registry 2.6 ("Wherever it acts, a next step exists") the Collapse acts only on packets whose zero set is not empty (DERIVED on P3, its translate clause UNTRACED and its comparison clause the author's msg_1489 on the readings R1 to R3 of CHECK-STEP-EVERY-WAVE 4.8, P4 and registry 2.6; it does not follow on reading R4). The author's word on this statement (msg_1486): "Not really, but if it follow naturally and we can write a lean proof to prove it, then we can adopt it."" Why: point 6, items 1, 2, 4.
3. **DFD section 3, a new row after P19.** "| P20 | Registry 2.6: "Wherever it acts, a next step exists" | REGISTRY (msg_1474, msg_1476) | NU-8 and 0.2's [Fix C19] sentence only |". Why: DFD line 475, item 7.
4. **CFD section 1, row P3 (line 25).** Old: "| P3 | registry 2.7, an anchor | Right (registry v0.9, read). |". New: "| P3 | registry 2.7, an anchor | Right for the entry's words; its translate clause ("compares the configuration with its translate") is the session's pointer inside the entry (PREMISE_RULE item 5), UNTRACED as mathematics; since msg_1489 its comparison clause has the author's HINT, its shift clause stays UNTRACED (CHECK-STEP-EVERY-WAVE 4.6, 4.8). |". Why: point 6.
5. **CFD section 11, correction 19.** Its "New:" text is replaced by the new words of item 2 above. Why: as item 2.
6. **CFD section 14, item 2.** Old: "Read literally, entry 2.7 means a wave whose overlap with itself never reaches zero has no step Granularity allows: for example two components of unequal size, or a smooth bell-shaped spread." New: "Read literally, with the comparison of a wave with its own shifted copy (your msg_1489: "It is (a)") and one premise not yet traced (shifting a wave only turns the phase of each of its parts), entry 2.7 means a wave whose overlap with its shifted copy never reaches zero has no step Granularity allows: for example two components of unequal size, or, on the flat chart (FLAT-STEP), a smooth bell-shaped spread on the causal boundary." Why: point 6; strength against the carrier.

---

## 12. What is not yet understood (exact statements; nothing offered to close them)

1. Whether the isotropic Gaussian law of wave vectors with ω = √(W² + C²‖k‖²), W > 0, has a zero of its pairing anywhere in M3,1 (no zero found on V6b's ranges; no proof; no counterexample). And for the bell on the boundary: whether a non-isotropic or non-centred Gaussian law has a zero.
2. Which of the readings R1 to R4 of msg_1489 the entries carry (S holds on R1 to R3, not on R4).
3. On R2: whether, wherever the Collapse acts, Granularity's options always include a configuration with zero overlap with the one before whose own pairing vanishes at the step (DSE's NU-2 in this form).
4. SH: why a shift of a packet acts on each mode as a unit phase over a finite step (with FLAT-STEP's limit, correction 7).
5. DSE's NU-2, NU-3, NU-5, NU-6 stand as written.

---

## 13. Unfounded objections (the standing addition), with the place that answers each

DSE's eight stand, with corrections 4 and 5 applied to its objections 2 and 6. Four added:
1. *"The bell on the boundary was only scanned, so it may have zeros near the front."* No: V5 proves none, for every spread and every C (4.3).
2. *"(b) being true undoes S: the Collapse can leave a different wave."* Not on R1 to R3: the (a) test on the wave the Collapse acts on removes every step when its zero set is empty, whatever is left (4.8).
3. *"NEAREST alone never forbids a step."* True of the Lean's `Nearest`; false of NEAREST as registry 2.2 and the axioms word it (4.4).
4. *"msg_1474's Agreed adopted the translate."* The archive does not hold what he pasted; his own reading of part (a) was "not interfering with its own past and future" (msg_1475); his first word on the shifted copy is msg_1489 (4.1).

---

## 14. For the author (told, not asked; plain words; not load bearing)

1. On your msg_1489, "It is (a), but (b) is also true". If the comparison is the wave the Collapse acts on against its own copy shifted by the step it takes, then a wave that never stops overlapping that shifted copy has no next step. That holds whatever the Collapse leaves, a different wave included. It rests on your entries, your two readings and one premise not yet traced: that shifting a wave keeps each of its parts and only turns its phase. Your "Not really" (msg_1486) reads against this, and that premise is where the two meet. If instead the comparison is the new configuration against the old, and the shifted copy is only the case where the Collapse leaves one, S does not follow.
2. A smooth bell-shaped wave on the causal boundary never stops overlapping its shifted copy, on the flat chart. That is now proved, not just scanned. For a bell-shaped wave inside the boundary no zero has been found, and none is proved.
3. In the words of your axiom (registry 2.2, "the collapse takes one" of the next configurations Granularity allows), the step taken is one of Granularity's next configurations. So where Granularity allows none, the axiom as worded already leaves no step. Only the Lean's split puts that in a separate premise.

## 15. Checks on this file, hashes, and what was read

- Script `reviews\scripts\check_step_every_wave.py` (SHA-256 `6861c24f21d56e7f463d67ffb4d974b79030eb13e4a4327f7a0c9b7d34c8a8b8`), output `check_step_every_wave_output.txt` (SHA-256 `1cf82d2affa37dca68aacbb5df43ceb978c7bfe4c0eb439be17a0d9fd71bc452`): 19 lines, 19 PASS, exit 0. V6b's scan took 318 s; the whole run about six minutes. On the first runs, V4 failed (sympy left the closed form unsimplified; now proved by derivative and limit) and V9 failed (an unsimplified complex expression; now by `expand_complex`). Neither failure concerned the mathematics.
- Scratch Lean `LEAN\patterns_codex2\check_step_every_wave\CheckStepEveryWave.lean` (116 lines, SHA-256 `b3f93d4be8b8ee77459f9c99e84f26eb78d84ad0cfb30fd7cf59bbd41e4fd81c`), `compile.log` (SHA-256 `1c5b36ff636e231da5a9264d500f45ea534e66ed378c4289fcc9f2962ee20275`). Its first compile failed on `two_mode_identity` (`nlinarith`), and `linear_combination` closed it. My recompile of the deriver's file, `recompile_deriver.log`, is byte-identical to the deriver's `compile.log` (SHA-256 `75f56903c8d42697f867558b3584f54f6ecd30858f7e08417d8872e845285095`).
- `GR\project\tools\check_words.py` on this file (21:15 PST): 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words. The first run found 5 hits, the word for the physics items, now written "physics item".
- `check_numbers.py`: APPROX 0 (one "≈" replaced by the exact t = 12 C/W), CHOICE 9, VALUE 37 (the extra ones are in this section, which names the others), each read:
  - section numbers and version labels (0.1 to 0.6, v0.9, v0.10);
  - the template's "eight points";
  - "five points" of a sampled 40-digit check;
  - "two places" and "two clock rates" in the statement of `same_clock_iff_fdr_integral_zero`, which holds for every pair of places;
  - "two particles" describing msg_1381;
  - "two places quote the session" and "one place leaned toward caution", which number places in a document;
  - the scan's parameters (W/(Cs) values, ranges; COR, not load bearing);
  - E12c's display value.
- `check_quotations.py` against both archives (`GR\chris_words\` and `PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`): every quotation of the author's words is found in at least one. msg_919 is in the second archive only. The 85 and 81 strings listed are spans between two quotations, or the words of the registry, the one list, the axioms, DFD, CFD and DSE, and the old and new words of corrections, each named as such.
- `check_local_links.py`: 0 problems.
- Catalog (THEORY_COMMON 2a), four searches:
  - `Catalog: searched "zeros of the pairing of a Gaussian spread of wave vectors on the mass shell"; nearest: SPEC:force-electrostatic-overlap:3.6, MSG:524, MSG:1190` (none states it);
  - `Catalog: searched "the collapse compares a wave with its own shifted copy and also with the configuration before the collapse"; nearest: CollapseFromObservation.Defined.Accepted, MSG:868, MSG:714` (msg_868 read: his paste of an older file's summary, a HINT);
  - `Catalog: searched "a wave that never stops overlapping its shifted copy has no allowed step"; nearest: MSG:660, COLLAPSE_DOMAIN_DERIVATION:C-c, MSG:1381` (msg_1381 read: two particles, no conflict; C-c read: a separation bound at threshold η, the zero set's extent not shown);
  - `Catalog: searched "positive frequency Klein Gordon Gaussian wave packet has no zero"; nearest: cosmo-closure PART_A_RECOVERY, MSG:860, attr-exclusion CODEX_REPLY` (none relevant).

  Archive: msg_1472 to msg_1476, msg_1483, msg_1485, msg_1486, msg_1489 (`git grep` for "shifted by one step", "what the Collapse compares", "open list"), the HANDOFF entries of 18:03 to 18:07 and the one after DSE, and the Collapse list's Question 10 in its `.before_answers2` and current forms.
- Read, roughly 2 500 lines:
  - in full: PHYSICS_RULES 7 to 14, PREMISE_RULE, PROOF_GATE, GR_PROMPT, PHYSICS_IRON_MAN_PROTOCOL, WORDS, COMMON_RULES, the article template, THEORY_COMMON, THEORY_STEP_BRIEFS, and T1 of the series briefs; DSE whole; MSL `Pairing.lean` lines 1 to 120 and `LeastStep.lean` lines 1 to 70, 150 to 185 and 380 to 457;
  - by section: REG section 2 and its changes; CFD sections 1 and 11 to 15; DFD's state line, premise table, NU-8 and Fix C19/C20 lines; DERIVE-OPT 0.1, 0.7 and section 6; the Collapse file's COL-12, COL-17, M-12, R3 and X-20 lines; PRINCIPLES_DRAFT_v0.6 line 72; STOP_LIST items 1 and 2.

  Not opened: the first paper, any Downloads folder, any fetched folder. No sub-agent, no Codex, no `lake build`.
