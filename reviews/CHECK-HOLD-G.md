# CHECK-HOLD-G · the independent check of DERIVE-CLOCK-EXIST (R266), DERIVE-SPAN (R281), DERIVE-STEP-TIME (R282) and DERIVE-WWW (R286)

**State:** DONE, Sunday 6 December 2026, work from 20:57 PST to the time at the end of this file (by `date`), by CHECK-HOLD-G (the 2026 Laptop). THEORY_COMMON read; GR_PROMPT.md read. Read whole: THEORY_COMMON, PHYSICS_RULES (items 7 to 14), PREMISE_RULE, PROOF_GATE, GR_PROMPT, PRE_PROOF_GATE, template T2 of THEORY_STEP_BRIEFS and template T1 of SERIES_STAGE_BRIEFS (its eight points used word for word, in order, for each derivation), the hand-back HOLD-DERIVE-G, the four derivations and their four cards, the gate's four rows (`PRE-PROOF-GATE-W1.json`), the deriver's two scratch Lean files, registry v0.10 section 2, msg_871, msg_886, msg_914, msg_965, msg_21, msg_1483, msg_1485, msg_1489 in full; by named parts: Document 6's E1 to E8 block and 3.1 (vii), Document 2's exhibit (C.2, (70), (70a), (14)), `ATONCE_GENERAL.md` (H4's rows, Theorem B2's hypotheses), FreezeGeoDefs c3 and c2, DeriveApart's frozen definitions, LeastStep.lean and Pairing.lean (definitions, `ms25_strict`, `least_step_bound`, `Nearest`), AtOnce.lean (`at_once_from_energy`), Curvature.lean (`ricci_00`, `StillArrangement`), FieldEquationsCompared.lean (`einstein_still_components`, `fixed_number_excludes_empty_time_time`); about 420 KB in all. No sub-agents, no Codex, no `lake build`; scratch Lean only, with `lake env lean`; no file changed but this report and the scripts in `reviews\CHECK-HOLD-G_work\`. **Next:** the controller applies the corrections below (section 6) and re-gates the cards (section 7).

---

## 0. The verdicts in brief

| Row | Statement | Verdict |
|---|---|---|
| R266 | (a) CE-1: for every rulers of the class, every n ≥ 3 and every nonnegative bounded density read of finite total, law (P) with f → 1 has exactly one clock rate (1 − f in D^{1,2}), 0 < f ≤ 1, f → 1 at infinite distance, f < 1 at every place when any amount lies anywhere | **AGREE** (for given rulers of the class, as the derivation states it; corrections 3, 4 to its plain words) |
| R266 | (b) CE-2: two continuous derivatives where the density read and ∂h are Hölder continuous; never where the density read jumps; so the row is false: REWRITE | **AGREE** |
| R266 | (c) CE-3, CE-4 and "that is where the comparison side's zero clock rate comes from" | **AGREE AFTER CORRECTION**: the mathematics (CE-3, CE-4) agrees in full; the sentence holds for the comparison side's one fixed number (his printed first approximation), not for a solution of his equations (section 1.6; correction 1) |
| R266 | CE-5, CE-6 | **AGREE** (CE-5 after correction 5, a step's reason; the result stands) |
| R281 | SPAN-G (a): in every d ≥ 2, full span for every body whose momentum is not zero and every body of three or more parts | **AGREE** |
| R281 | SPAN-G (b): two parts at zero momentum, exactly e₁z₁ + e₂z₂ = 0 | **AGREE** for d ≥ 2; **AGREE AFTER CORRECTION** for d = 1 (correction R281-1) |
| R281 | SPAN-G (c), d = 1 | **AGREE** as stated (its open item kept); correction R281-1 for n = 2 |
| R281 | "Document 5's H4 is now derived" | **AGREE AFTER CORRECTION**: derived for every body of SPAN-G (a) on SA-5 and COL-OPEN; COL-OPEN is new against Document 5's COL; the common outcomes of Theorem B2 (i) need Document 5's own-state hypothesis too (corrections R281-2, R281-3) |
| R282 | ST-1: on SUCC-OPT and NEAREST every step of a one-frequency packet has time part exactly zero; the row is false: REWRITE | **AGREE** (its member after correction R282-1) |
| R282 | ST-2: \|t\| > (1 − η)Q/E − ‖x‖/C for every passing step (on A4 and CB-INSIDE, with Q, E > 0 and η < 1) | **AGREE** |
| R282 | ST-3, ST-4, ST-5 | **AGREE** |
| R282 | msg_1489 and SUCC-OPT | SUCC-OPT's comparison is now the author's reading (a); the rest of SUCC-OPT stays UNTRACED; **the result does not change** (proved in scratch for every set of options closed under setting the time part to zero, and with a comparison of form (b) added) (section 3.5; correction R282-3) |
| R282 | the ALARM against registry 2.3 | **AGREE AFTER CORRECTION**: msg_871 quoted whole; the conflict stands on one reading only (correction R282-2) |
| R286 | W1, W4, the reading the files carry ("neither, as mathematics") | **AGREE** |
| R286 | W2 | **AGREE AFTER CORRECTION** (the card fixes two parts and one test: number test; general form compiled) |
| R286 | W3 and "with WITHIN-OWN they exclude each other exactly when the two parts share one support" | **AGREE AFTER CORRECTION**: W3 is the "if"; the "only if" was not in the derivation; it holds and is compiled (`excludes_iff_oneSupport`) |
| R286 | the reading of msg_965, and the ALARM | **AGREE AFTER CORRECTION**: the reading adds "apart" to the author's "overlap between particles"; without that addition the words are met by reading (a) too (section 4.5; correction R286-4) |

No statement gets DOES NOT AGREE. Each correction below is of a sentence that says more than its mathematics carries, of a Lean statement, or of a premise list; none weakens a result the mathematics carries (section 8 lists what was narrowed, where and why).

---

## 1. R266 · DERIVE-CLOCK-EXIST

### 1.1 Point 1: the premises, audited before any recomputation

| # | Premise (the derivation's table) | Label given | Audit |
|---|---|---|---|
| P1 | A3.1, A3.2 | AXIOM | right; A3.2 is the step on which CE-1 against CE-3 turns, and the derivation says so |
| P2 | Law (T), law (P) | DERIVED in Document 6 3.2 (iii) on H-P and L5 | right as labelled; nothing beyond Document 6 enters |
| P3 | H-P | HINT (Document 6 L1) | right; on the author's list already |
| P4 | Law of gravity at infinite distance | OBSERVED (L5) | right; enters only through G |
| P5 | f → 1 | DEFINITION (A's units) | right |
| P6 | Rulers h: symmetric positive definite, one continuous derivative, A's at infinite distance; **given** | DEFINITION of the class | right, and load bearing in a way the plain words drop: every statement is for rulers given in the class. The rulers an arrangement gives itself (Document 6 3.3, from the integral of f · dr) are not shown to be in the class. Corrections 3 and 9 |
| P7 | ρ_read ≥ 0, bounded, finite total | MATH, carried | right |
| P8 | n ≥ 3 | allowed case and every n ≥ 3 | right (CE-5 shows why) |
| M | Lax–Milgram, Sobolev, Stampacchia, De Giorgi–Nash–Moser, Green's functions, Calderón–Zygmund, Schauder, Morrey, the ground-state identity | mathematics | right; each used within its hypotheses (checked line by line, 1.2) |

The silent entries T1 point 1 names: one number for the amount carried between observers: **not used** in CE-1; it is reading A, named as the premise under test (CE-3), never used in CE-1. Zero divergence as a proof of conservation: not used. General relativity's own description of a region taken as given: not used. Straightest paths: not used. A delay in our own description: none. A place singled out: none; L nowhere. An older document used as a source: Document 6 (published, its law (T) DERIVED there and labelled). One unlabelled reading: "E1 read place by place" (section 6 of the derivation) is the deriver's reading of E1, not E1's words (correction 2).

### 1.2 Point 2: recomputed

The mathematics, line by line (my own reading of each step):
- Step 1: Hölder exponents 2/n + 2·(n − 2)/(2n) = 1, so |∫Wvφ| ≤ ‖W‖_{n/2}‖v‖_{2*}‖φ‖_{2*}; W ∈ L^{n/2} since n/2 ≥ 3/2 ≥ 1 and W ∈ L¹ ∩ L^∞. Step 3: (2*)′ = 2n/(n + 2) ≥ 6/5. Step 4: D^{1,2} is a Hilbert space for n ≥ 3; Lax–Milgram applies. The weak form ∫K∇f·∇φ + ∫Wfφ = 0 is (P) integrated against φ, with the sign right.
- Step 5: a(v, v⁻) = −∫K∇v⁻·∇v⁻ − ∫W(v⁻)² = ℓ(v⁻) ≥ 0, so ∇v⁻ = 0 and v⁻ = 0. Step 6: (v − 1)⁺ is in L^{2*}, supported on a set of finite measure, with gradient 1_{v>1}∇v ∈ L², so it is in D^{1,2}; the identity a(v, (v−1)⁺) − ℓ((v−1)⁺) = ∫K∇(v−1)⁺·∇(v−1)⁺ + ∫W(v − 1)(v − 1)⁺ holds. Both right.
- Step 7: the local bound with a zeroth-order term bounded uniformly in the place, and the tails of v ∈ L^{2*} and W ∈ L¹, give v → 0. Steps 8, 9: Harnack for f ≥ 0, weak Harnack for the supersolution v ≥ 0; the open–closed argument; v ≡ 0 forces ∫Wφ = 0 for every φ. Right.
- Uniqueness holds in a wider class than the derivation states: any two continuous solutions, each locally of finite gradient energy and tending to 1, agree (their difference w solves div(K∇w) = Ww with W ≥ 0 and tends to 0, and the weak maximum principle on balls gives w ≤ sup over the sphere of w⁺ → 0, and the same for −w). Not a correction; it is used in 1.6.
- Step 10 to 12 (CE-3, CE-4): ∂(K∂f) = (4πG/C²)ρ̃ with ρ̃ = fρ_read√det h is the same equation as reading B; with ρ̃ fixed it is linear; scaling and the positivity of the Green's function give the zero at λ = 1/sup u; the two maps are inverse (f has a positive lower bound because it is continuous, positive and tends to 1). Right.
- Step 15 (CE-2 (iii)): Δ_h f uses second derivatives of f and first of h only, so it is continuous, and (P) at every place gives ρ_read continuous. Right.
- Step 17 (CE-5): right in its result; its reason for f > 0 is corrected (correction 5).
- Step 18 (CE-6): testing with f⁻ = (v − 1)⁺ gives q(f⁻) = 0; the ground-state identity checked symbolically (script (F)).

By script (`CHECK-HOLD-G_work\r266_clock_exist_check_v2.py`, my own; output `r266_clock_exist_check_v2_output.txt`; closed forms in modified Bessel functions at 50 digits and more, raised with the scale): see section 1.2a for the outputs. (Version 1, `r266_clock_exist_check.py`, asked scales up to 10⁴; at several hundred digits its Bessel functions had not finished after 30 minutes, and its process could not be stopped from this session (the stop was refused); if it finishes it writes `r266_clock_exist_check_output.txt`, which this report does not use.)

### 1.2a The script's outputs

Version 2 (`r266_clock_exist_check_v2_output.txt`) for (A), (C), (D) on the members n = 3 and n = 4; parts 3 and 4 (the same file restricted to the n = 5 member, and to the n = 4 member at λ = 1000; outputs `..._part3_output.txt`, `..._part4_output.txt`, each "all checks pass"); part 2 (`r266_clock_exist_check_part2.py`, the same file with the radial loop left out, output `r266_clock_exist_check_part2_output.txt`, "all checks pass") for (B), (E), (F), (G). Numbers shown to the digits printed; the computation carries 50 digits or more.

- (A) CE-1, reading B, radial members with a density read that jumps, n = 3, 4, 5, scales λ = 0.01, 1, 100, 1000: 0 < f < 1 at every grid place, rising outward. f(0) at λ = 0.01, 1, 100, 1000: n = 3: 0.93157433176, 0.0416989079021, 3.48587064293 × 10⁻¹⁷, 2.2732204382 × 10⁻⁵³; n = 4: 0.968383127792, 0.138388098025, 2.56995261008 × 10⁻¹³, 3.47930284777 × 10⁻⁴²; n = 5: 0.987622884412, 0.389158565202, 3.65420951454 × 10⁻⁸, 5.79329614496 × 10⁻²⁶. Positive at every scale, as CE-1 says, however concentrated.
- (C) CE-4: the kernel integral of fρ_read equals 1 − f to 8.2 × 10⁻⁵⁶ (n = 3, λ = 1), 1.7 × 10⁻⁹⁵ (n = 3, λ = 100), 2.6 × 10⁻⁵⁴ (n = 4, λ = 1), 6.5 × 10⁻⁵⁵ (n = 5, λ = 1); sup u = 1 − f(0) < 1 in each. (Added at 21:57 PST, by `date`: version 2 then finished the whole of its run, "all checks pass", with the kernel integral equal to 1 − f to 4.1 × 10⁻⁸⁴ for n = 4 at λ = 100 and to 2.4 × 10⁻⁸⁹ for n = 5 at λ = 100; its other lines repeat parts 2 to 4 exactly.)
- (D) CE-2 (iii): at every density jump f′′ jumps by (W₊ − W₋)·f, never zero where W jumps (for example −0.16477183 and 0.16125212 at r = 1, 2, n = 3, λ = 1).
- (B) CE-3, reading A: f(centre) = 1.0 × 10⁻⁶ at λ = 0.999999/sup u₁, 0 at λ = 1/sup u₁, −1.0 × 10⁻⁶ at λ = 1.000001/sup u₁.
- (E) CE-5, n = 2: the amount read through every circle is 7.99047413549606 at r = 2, 10², 10⁶; f grows like ln r.
- (F) CE-6: the ground-state identity holds symbolically (two distance coordinates, general symmetric K, f, ψ).
- (G) a member with no symmetry and unequal, place-dependent rulers K = diag(k₁, k₂, k₃)(x) (discrete law (P), double precision): reading B, min f = 0.8279871, 0.2598419, 7.419374 × 10⁻³, 2.643526 × 10⁻⁸ at λ = 0.1, 1, 10, 1000, max f below 1; reading A, min f = +1.0 × 10⁻² at 0.99/max u₁ and −1.0 × 10⁻² at 1.01/max u₁.
### 1.3 Point 3: the instance requirement

The derivation carries no worked example; its script's radial members are checks of steps, in no document, and its card's test case says so. Mine likewise. Nothing to check line by line beyond that: PASS.

### 1.4 Point 4: strength against the carrier

- CE-1 against `clock_rate_exists` (card (a)): the same hypotheses and conclusions, but the card's "∃! v ∈ D^{1,2}" is false in Lean as written over functions (a change on a null set is a second v); stated instead with a continuous solution and uniqueness at almost every place (correction 8; compiled, section 5).
- Plain words (section 10 item 1 of the derivation; the hand-back's section 4 item 1): "For every arrangement of energy, each observer's clock rate exists ... above zero ... below A's at every place" is **stronger than the carrier** in two places: CE-1 is for rulers of the class given (P6), and f < 1 needs W not zero almost everywhere (corrections 3, 4).
- The rewritten row (section 8 of the derivation): not weaker than the row except where the row is false (the class clause); agreed.
- Card (b): for three distance coordinates (`lapBeltrami` is on `E3`): the allowed case; agreed.

### 1.5 Point 5: the author's words

Both quotations exact (msg_1162: "N=1 ONLY in the special case at infinity or where there is a path of f dot dr where the integral is zero"; msg_1213: "Basically, it's an arbitrary distribution of mass and energy. ..."; checked by script against both archives). The result reads with his words, not against them: CE-1 gives f < 1 at every place of ℝⁿ when any amount lies anywhere, so of his two cases for a clock rate equal to A's, the second (the integral of f · dr from the place to infinite distance zero, `clock_one_iff_fdr_integral_to_infinity_zero`) is met at no place of the arrangement's space; only the first, at infinite distance, remains. The derivation derives this in step 9; it is not put in by hand. No sentence of the derivation places a clock rate equal to A's anywhere but at infinite distance.

### 1.6 Point 6, physics item 8: point (c) in full

**The step under check.** DERIVE-CLOCK-EXIST section 6: "With reading A, it reaches zero at a place exactly when u reaches 1 there, which every amount does once scaled by 1/sup u (CE-3). So the place where a clock rate reaches zero comes from placing an amount in A's units without its conversion; the burden is on that premise." The hand-back, section 2 item 3: "The comparison side's premise (E1 place by place) is where a zero clock rate comes from (physics item 8)."

**Its premises.** (i) The operator of law (P), ∂ᵢ(Kᵢⱼ∂ⱼ·), with rulers h of the class, given (DERIVED in Document 6 on H-P, HINT, and L5, OBSERVED; DEFINITION of the class). (ii) READING A: an amount per grid volume in A's units, ρ̃ ≥ 0, bounded, of finite total, given independently of the clock rates at its places. Its label: the derivation calls it "E1, place by place". Document 6's E1 reads, word for word: "The amount of energy of the source is one number, fixed at infinite distance, the same for every observer." (IMPORT). Reading A is the deriver's place-by-place form of it: each place's observer holds the amount in A's units in place of its own reading converted by A3.2. As a reading of E1 it is UNTRACED (correction 2); as mathematics it is a hypothesis carried in CE-3. (iii) n ≥ 3; the Green's function of the operator positive and symmetric (mathematics).

**Its computation, recomputed.** Scaling (u[λρ̃] = λu[ρ̃]), the maximum of u reached at a place (u continuous, positive, tending to 0), and CE-4's inverse map: all right (1.2). By script: on a radial member, f(centre) > 0 at λ = 0.999999/sup u₁, = 0 to 10⁻⁴⁵ at λ = 1/sup u₁, < 0 at λ = 1.000001/sup u₁ (script (B)); on a member with place-dependent, unequal rulers along the three directions and no symmetry, the discrete reading B stays in (0, 1) at every scale tried up to 1000, and the discrete reading A goes negative once scaled past 1/max u₁ (script (G)); CE-4's equality u[fρ_read] = 1 − f to 10⁻⁵⁰ (script (C)).

**What the mathematics carries, at full strength (nothing here is weakened).** For every n ≥ 3 and every rulers of the class, the clock rate of law (P) reaches zero at some place **exactly when** the amount is placed in A's units place by place outside the image of A3.2's conversion (sup u ≥ 1), and every such amount is the conversion of no density read at its places (CE-3 with CE-4). With A3.2's conversion at every place, no distribution gives a zero (CE-1). So, within law (P) on rulers of the class, the only route to a zero clock rate is the unconverted amount. That is an "if and only if", stronger than the derivation's sentence; it is what CE-3 and CE-4 together give.

**Which premise of general relativity it locates, by name.** GR_PROMPT section 3: "Say which of his three objects a result tests: his test, his one fixed number, or a solution." The derivation does not say which, and the answer differs:

1. **His one fixed number: E1, located.** His printed first approximation, 1916 (70), g₄₄ = 1 − α/r, with (70a) fixing α by M (Document 2's exhibit, C.2), is an equation linear in one amount fixed in A's units, independent of the clock rates: the step of reading A, written for g₄₄ in place of f. Taken past the condition he prints for it ("in erster Näherung"; the components differ from constants "only by quantities small against 1"), it reaches g₄₄ = 0 at r = α. For this object the derivation's sentence holds: the zero comes from E1, through the same kind of step as CE-3. (The surfaces are not the same surface: reading A's zero set is {u ≥ 1} for the rulers given; DERIVE-CLOCK-EXIST does not compare the two, and nothing here rests on a comparison.)
2. **A solution: not E1 place by place; E3, with E1 for its one constant.** The comparison side's still time–time component is R₀₀ = C²f·Δ_h f (`ricci_00`, `Proofs/General/Curvature.lean:694`, proved for every still arrangement; its use as his equation is the comparison side, IMPORT). His equation sets R₀₀ equal to his source; for content at rest with energy ε and stresses pᵢ read at the place (IMPORT, comparison side), R₀₀ = (4πG/C⁴)(ε + Σpᵢ)·C²f², so Δ_h f = (4πG/C⁴)(ε + Σpᵢ)·f. That is law (P) with the reading at each place multiplied by the clock rate: **reading B's form, not reading A's.** CE-1's argument therefore applies to it unchanged (with the wider uniqueness of 1.2): every still solution whose rulers are of Document 6's class on all of ℝ³ and whose ε + Σpᵢ is nonnegative, bounded and of finite total has 0 < f < 1 at every place, and with no content at all (ε = pᵢ = 0) it has f = 1 at every place. The textbook surface of zero clock rate (Schwarzschild's (14) in the same exhibit, 1 − α/R = 0 at R = α, a solution with no content outside its centre) is therefore reached only by a solution whose rulers are not of the class on all of ℝ³ (in (14) the radial factor (1 − α/R)⁻¹ grows without bound at the zero surface itself) or whose source is not bounded. The premise of general relativity a solution's zero rests on is therefore **E3** ("The change of clocks, rulers and readings between observers at different places is fixed only by a metric obtained from field equations, so the integral of f · dr between the places cannot give it"): the solution's rulers are those its metric gives, and they are not of the class; with **E1** for the solution's one constant α fixed at infinite distance.

So "that is where the comparison side's zero clock rate comes from" is **carried for his one fixed number and not for a solution**: no line of DERIVE-CLOCK-EXIST computes a solution of his equations, and the computation above shows his still equation does not place an amount by reading A. The burden stays on general relativity's premises in both cases: on E1 for the zero of his first approximation, and on E3 for the zero of his solutions (rulers that Document 6's class, built from the integral of f · dr, does not hold). Nothing here places a causal boundary; each observer's stays at a finite value of the integral of f · dr (`own_length_surface_of_every_observer`), as the derivation says.

**The observation that could decide.** The derivation's (Document 6 3.6): the largest redshift factor at which any quantum from a place is registered, finite for every place under reading B. For a solution, what would have to be computed: the rulers Document 6 3.3 gives an arrangement from the integral of f · dr, against the rulers of the comparison side's solution, at the places where the latter's clock rate tends to zero (E3).

**What is not yet shown here (exact; a derivation task, not a question).** Whether the rulers each arrangement gives itself (Document 6 3.3, from the integral of f · dr; THEORY_COMMON 2a) are of the class for every distribution. CE-1 with those rulers in place of given ones is the statement "every arrangement has a positive clock rate"; DERIVE-CLOCK-EXIST takes the rulers as given (P6), as 3.1 (vii) does.

### 1.7 Point 7: the habit, in both directions

"Cannot" conclusions: CE-2 (iii) (no clock rate of the class where the density read jumps), CE-5 (none tends to 1 for n ≤ 2), CE-4 (an amount with sup u ≥ 1 is the conversion of no distribution). Their premises are mathematics on the stated class; none rests on general relativity's description of a region. Where it concludes a sentence of the author's (f = 1 only at infinite distance): derived in step 9, not put in by hand. Where it concludes the comparison side's zero comes from E1: put in by hand in section 6, without a computation of the comparison side (1.6; correction 1). The step that "feels obviously right because it is standard" (a fixed source ρ̃) is named, not used, as the derivation says.

### 1.8 Point 8: both directions of a tested hypothesis

CE-4 is an equivalence; both directions are derived (step 12) and both were run on members (script (C)). The "exactly when" of 1.6 (a zero ⟺ sup u ≥ 1 ⟺ not a conversion) has both directions (CE-3 and CE-4). Tried to break CE-1 on members with jumps, at scales up to 10³ (radial, n = 3, 4, 5) and with unequal place-dependent rulers (script (G)): not broken.

---

## 2. R281 · DERIVE-SPAN

### 2.1 Point 1: premises

| # | Premise | Label | Audit |
|---|---|---|---|
| P1 | ε² = C²\|p\|² + μ²C⁴, v = C²p/ε; the change of readings along V | IMPORT reduced (SA-5) | right |
| P2 | the change keeps Σp_a, Σε_a; places do not jump | DERIVED from A3.1, A3.4 with D7, H1 (HOLD-E), NL | right; every amount in the one observer's units of Document 5's setting (A3.2, A3.3 not used), and the derivation says so (its section 8 item 2 keeps N clock rates open) |
| P3 | COL-OPEN | HYPOTHESIS, named, carried | right; it is **new** against Document 5: ATONCE_GENERAL's COL says a change "can occur in any body at any moment, and keeps the amount of energy and the momentum", nothing of an open part (correction R281-3) |
| P4, P5 | d ≥ 2; μ_a > 0, E > E₀ | MATH | right |

No silent entry of T1 point 1: no amount carried between observers (one observer throughout), no place singled out, no older document as a source.

### 2.2 Point 2: recomputed

Line by line: 4.1 (finite-dimensional duality) right; 4.2: Φ strictly convex and coercive on the affine space, so O is the boundary of a compact convex body with interior points, a sphere of dimension (n − 1)d − 1, connected except n = 2, d = 1; F_λ analytic; the identity theorem on a connected analytic manifold; right. 4.3: the boost formulas, the transverse comparison, the Möbius maps and their poles: right. 4.4: right. 4.5: L and L′ have dimension (n − 2)d < (n − 1)d − 1 exactly when d ≥ 2; their union has empty interior in O; the pair's conserved set lies in O and has more than one point because v_a ≠ v_b; Lemma S2 then applies because F_λ is constant on all of O; right. 4.6: the Lagrange form and the merging of a pair; the zero-momentum two-group comparison; right.

By script (`r281_span_check.py`, my own; output `r281_span_check_output.txt`, "all checks pass"): (S1) to (S6) exact (sympy): the change of readings lands on the conserved set, each part keeps its rest amount, the transverse comparison forces ⟨λ₁, m⟩ = ⟨λ₂, m⟩ = 0, the determinants and the poles, and l₁f₁ + l₂f₂ = k forces l₁ = l₂ = k = 0. (N) 40 digits, outcomes taken only from a patch of size 10⁻³ around the state before (COL-OPEN), rank by singular values: d = 2, 3, 4 × n = 2 to 5 × P zero and not zero × equal and unequal rest amounts: rank nd in every case with P ≠ 0 or n ≥ 3, rank d with every difference on e₁z₁ + e₂z₂ = 0 (residual below 10⁻³⁹) for n = 2, P = 0; d = 1, n = 3 to 5: rank n at zero momentum and on the instances in motion. (B) edges tried, to break it: E above E₀ by a relative 10⁻¹², one rest amount 10⁻⁴, |V| near C (P = 200 in units μC), P = 10⁻¹² with equal rest amounts, n = 3 at zero momentum barely above E₀: full rank in each. Not broken.

### 2.3 Points 3 to 8

- **3 (instances).** No worked example; PASS.
- **4 (strength).** (a) and (b) against the card: the same. The card's (b) is for d ≥ 2 (COL-OPEN); the derivation's (b) and (c) also state d = 1, n = 2, where COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then the span is {0}, not one direction (correction R281-1). The hand-back's "H4 is derived": right for the bodies of (a), on a hypothesis (COL-OPEN) Document 5 does not hold (correction R281-3). Section 4.7's last bullet is **stronger than its carrier**: COL-OPEN for each of two histories gives each an open part of O, and two open parts of O need not meet; the common outcomes hold an open part only with Document 5's hypothesis that the outcome set is fixed by the changing body's own state (ATONCE_GENERAL, Theorem B2's hypotheses: "that the outcomes that can occur depend on nothing else is the hypothesis") (correction R281-2).
- **5 (words).** "Collapse happens everywhere isntantaneously." is exact (DECISIONS.md, RL-586, 7 November 2026); "collapse can only choose between options that granularity provides" is exact (msg_919). No result reads against his words.
- **6 (physics item 8).** The premise under test (a change has a front at the speed of light; Document 6's E5) is named; SPAN-G moves Corollary A1 and Theorem B2 from instances to every body of (a); the observation is named. PASS.
- **7 (the habit).** No "cannot" rests on general relativity's description; the confined case is mathematics (b). PASS.
- **8 (both directions).** "Full span ⟺ (P ≠ 0 or n ≥ 3)" for d ≥ 2: ⟸ is (a), ⟹ is (b); both run by script, and the edges above tried. PASS.

---

## 3. R282 · DERIVE-STEP-TIME

### 3.1 Point 1: premises

| # | Premise | Label | Audit |
|---|---|---|---|
| P1 | NEAREST | the author's axiom (registry 2.2) | right |
| P2 | the frame that moves with the particle | the author's entry (v0.10, msg_1485) | right; quoted exactly |
| P3 | SUCC-OPT | UNTRACED | right before msg_1489; after it, its comparison is the author's reading (a) (3.5) |
| P4 | A4, Pass = {\|A_P\| ≤ η} | UNTRACED; at η = 0 the literal reading of 2.7 | right (msg_1483 "I mean this quite literally") |
| P5 | FLAT-STEP | UNTRACED | right |
| P6 | CB-INSIDE | UNTRACED | right (ST-2 only) |
| P7 | MS A1, A6, A7 | as `least_step_bound` labels them | right |
| P8, P9 | SR at a place; A3.2 | IMPORT reduced; AXIOM | right (ST-4) |

Silent entries: none. No amount carried between observers; A3.2 converts a duration by a factor at a place.

### 3.2 Point 2: recomputed

The Lean, my own proofs, compiled (`LEAN\patterns_codex2\check_hold_g\StepTimeCheck.lean`, sha256 `767a499013abc2ce443808411047c6f052095ad9f98339f8414628de747b5c1c`, `lake -d LEAN\patterns env lean`: no error, no `sorry`; every theorem on `propext`, `Classical.choice`, `Quot.sound` only): `nearest_common_frequency_no_time_part` (the card's (a), both conjuncts), `time_part_bound` (the card's (b)), and two the checker adds (3.5). The deriver's `standing` and `standing_facts`, copied unchanged, compile; my `standing_facts_pos` restates the member at q > 0.

By script (`r282_step_time_check.py`; output `r282_step_time_check_output.txt`, "all checks pass"; 40 digits): (P1) one frequency: ‖A(x, t)‖ − ‖A(x, 0)‖ below 2 × 10⁻⁴¹ on 40 random packets; (P3) ST-2 on 5754 passing steps of 400 random packets meeting CB-INSIDE: no violation, and no pure-space passing step with ‖x‖ below (1 − η)QC/E; (P4) the member: Q = q, E = qΩ, A = e^{−iΩt}cos(κx₀), the step (π/(2κ))e₀ passes at η = 0, its least passing length π/(2|κ|) at time part 0, the spread of the phases there exactly π²/4; (P5) twenty two-frequency members: pure-space exactly when δ < 2Cκ, pure-time when δ > 2Cκ; (P6) the event (x, 0) has time part −γ⟨u, x⟩/C² for an observer moving with u.

### 3.3 Points 3 to 8

- **3.** The two-mode packet is used only to show the class not empty, general in q, Ω, κ, C; not a worked example. PASS, after correction R282-1 (at q = 0 the "packet" is empty and its pairing is zero only through Lean's 0/0 = 0).
- **4 (strength).** ST-1 against the card: the same. Stated more generally than the card needs (3.5): the general theorem is "every set of options closed under setting the time part to zero"; the one-frequency class is an instance (proof gate item 1). The row "every collapse step of a pattern takes at least τ_O of the observer's time" is false on the class of ST-1, for every observer on a platform at rest relative to the packet and for every moving observer with γ(u)|⟨u, x⟩| < C²τ_O: REWRITE agreed.
- **5 (words).** msg_1483, msg_1485, msg_996, msg_1384, msg_21 exact (script against both archives). msg_871 is quoted in part; the part left out bears on the alarm's reading (3.4).
- **6 (physics item 8).** The comparison side's premise (each successive state later on the body's own clock) named; the observation named. PASS.
- **7.** No "cannot" from general relativity's description. The alarm is listed, not decided. PASS.
- **8.** ST-1 is one direction of a class statement; step 6 gives the other side (pure-time steps when frequencies spread wider than 2Cκ), checked (P5). PASS.

### 3.4 The ALARM, re-read

msg_871 in full (archive file `msg_871_2026-11-30_yes_fetch_pi_p_data_collapse_every_space_all_times.txt`): "Finally, remember that it happens in all times as well. This is how motion is carried to the next frame (t+1). When we collapse at t, we also collapse at t+1, t-1, etc. This allows collapse to know where to use as a center of mass for t+1. Otherwise, there's no way to encode motion in the geometry." The sentences the derivation leaves out say the collapse happens at t, at t + 1 and at t − 1 together, and that motion is carried by where the collapse at t + 1 places the centre. That is the derivation's own second reading ("the collapse occurs at every moment"), under which ST-1 does not conflict. The conflict stands on one reading only: registry 2.2's "A step is the move of the whole wave configuration between two successive collapses" with "successive collapses" read as collapses at successive moments of the packet's own clock; then a step has a time part, and NEAREST on one-frequency packets (with SUCC-OPT and FLAT-STEP) takes none. The alarm is kept, with that reading named (correction R282-2). It still decides nothing.

### 3.5 msg_1489: SUCC-OPT's label, and the result

His words (6 December 2026, about 20:47, after the derivation's reading of entry 2.7 was asked as (a) "the same wave shifted in space and time" or (b) "the configuration as it was before the collapse, which can be a different wave"): "I suppose both are true. It is (a), but (b) is also true."

- **The label.** SUCC-OPT says: each step is a passing successor of the packet before it, the passing test being the overlap of that packet with its own translate (A_P at the step). msg_1489 "It is (a)" makes that comparison, the wave with itself shifted in space and time, the author's reading of entry 2.7 (HINT, msg_1489; not yet in the registry, whose v0.10 does not hold it). So the comparison object in A4 and SUCC-OPT moves from UNTRACED to the author's word. What SUCC-OPT adds beyond it stays UNTRACED: that the options are **exactly** the passing translates of the packet before the step. "(b) is also true" adds a second comparison, of the configuration after the collapse with the configuration before it, which can be a different wave; SUCC-OPT does not carry it, and no file states its mathematics.
- **The result: unchanged.** ST-1's argument uses one property of the options only: with a step, the step with the same space part and time part zero is also an option. Proved in that generality: `nearest_of_time_invariant_options` (compiled; standard axioms only). Comparison (a) has it for a one-frequency packet (the passing set is a product). For comparison (b), on the checker's form of it (`crossPairing`: the next wave translated by the step, overlapped with the wave before over one mode measure; UNTRACED, on FLAT-STEP), the modulus does not depend on the time part whenever the next wave has one frequency, whatever the wave before (`crossPairing_norm_time`; script (P2): the two moduli differ by less than 1.3 × 10⁻⁴⁰). So with the options cut by both comparisons, every step of a history whose packets each have one frequency still has time part zero (`nearest_with_both_comparisons`, compiled). msg_1489 changes SUCC-OPT's label in part and leaves ST-1, ST-2 and the REWRITE as they are; the alarm's UNTRACED premises narrow to FLAT-STEP and "exactly the options" (correction R282-3).

---

## 4. R286 · DERIVE-WWW

### 4.1 Point 1: premises

| # | Premise | Label | Audit |
|---|---|---|---|
| P1 | Whole, Parts, Inside, Between (c3) | DEFINITION, frozen by Claude | right, and it matters: Between's clause `apart` is an assistant's definition (4.5) |
| P2 | Decay's Complete, Candidate, one_or_several | DEFINITION, DERIVED | right |
| P3 | WITHIN-OWN | DERIVED in DERIVE-APART for its four candidates; frozen | right (checked against `DeriveApart.lean` 99, 102, 475: the same text) |
| P4 | ONE-SUPPORT | UNTRACED | right |
| P5 | FACTOR | UNTRACED | right (3.2 only) |
| P6 | dens | NOT FIXED | right |

The c3 definitions in the deriver's scratch are the frozen ones (compared with `FreezeGeoDefs.lean` lines 909 to 970: the same text).

### 4.2 Point 2: recomputed (Lean)

My file `LEAN\patterns_codex2\check_hold_g\WWWCheck.lean` (sha256 `0aecebaef28801781eef15be0b93f717aa0b7edeb1406c684ae604e7ebd7f4dd`; definitions copied from FreezeGeoDefs and DeriveApart, not from the deriver's file; my own proofs; no error, no `sorry`; standard axioms only): `inside_and_between_iff` (W1), `definitions_alone_do_not_exclude` (the card's W2), `definitions_alone_do_not_exclude_general` (W2 for every finite index, every two distinct parts, either domain test), `inside_not_between_of_one_support` (W3 with ONE-SUPPORT asked of the two parts only), and `excludes_iff_oneSupport`: for every density map, every whole, every decomposition and every two distinct parts k, l, **Inside excludes Between under every data, domain test and comparison meeting WITHIN-OWN exactly when OneSupport(z_k, z_l)**. Its "only if": when the two parts do not share one support, the data under which every history passes and the comparison "apart := not on one support" meet WITHIN-OWN and give both relations.

### 4.3 Points 3, 4, 6, 7, 8

- **3.** W2's member is a mathematical member of the data type, not a worked example; said so. PASS.
- **4 (strength).** (i) "with WITHIN-OWN they exclude each other exactly when the two parts share one support" (title, section 0 item 4's heading, the hand-back's table) is **stronger than the derivation's carrier**: W3 is the "if" only. The "only if" holds and is now compiled (correction R286-1). "Share one support" is OneSupport between the two parts, which ONE-SUPPORT with the whole implies and does not follow from. (ii) The card's W3 asks ONE-SUPPORT of every part (`hc : ∀ k`), while its check 8 says "the two parts only": corrected to the two parts (R286-2). In W3 the hypothesis Inside is idle: the exclusion is WITHIN-OWN with one support of two wholes. (iii) The card's W2 fixes two parts (`Fin 2`) and the per-space test: a number, G3's number test; the general form compiled (R286-3).
- **6.** The comparison side named (nuclear and hadron physics, IMPORT); the observation named (form factors and charge radii of light nuclei). PASS.
- **7.** "W4: A2 does not decide it": derived from W1 (both relations need whole parts). PASS.
- **8.** The "exactly when": both directions now (4.2).

### 4.4 Point 5: the author's words

Quotations exact: msg_886, msg_660 (both fragments), msg_914, msg_965 (its second sentence), msg_968, and the 26 November words of SPEC 2.6 (found in msg_660). Two are used in part where the part left out bears on the reading:
- msg_965 whole: "I was talking about forces. The overlap between particles causes the weak nuclear force. Isn't the weak nuclear force a force that keeps the nucleus together?" Section 6 quotes "that keeps the nucleus together" as said; it is in a question.
- msg_886: "Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1". As written it is ONE-SUPPORT for every part of a particle's wave, whole parts included if a composite passes as one whole. SPEC 3.4 reads it "for the parts that do not pass on their own": a narrowing of "Every part" (listed, section 8).

### 4.5 The reading of msg_965, checked

The derivation (section 6): "msg_914 and msg_965 place the weak force at the nucleus and call it "the overlap between particles", the force "that keeps the nucleus together": the nucleons of a nucleus are between particles." And the ALARM: under reading (a), with WITHIN-OWN and a nucleus that passes as one whole, "the nucleons would never be between particles", against msg_965.

The step from his words to "the nucleons of a nucleus are **Between**" adds c3's clause `apart` (the separation comparison) to his "overlap between particles". His words on file state an overlap between particles: msg_965 "The overlap between particles causes the weak nuclear force"; msg_660 "it's the overlap in the internal spaces between particles"; msg_914 "particle overlaps of the ... (b) nucleus". None says the particles are apart. And the derivation's own 3.2 gives that overlap for two wholes whether or not they are apart: the cross term B(y_a, y′_a) of two wholes on one space; on FACTOR, with one profile of unit norm (two wholes on one support), it is the internal pairing alone (`overlap_one_profile`, FreezeGeoDefs line 150), which is, in mathematics, msg_660's "the overlap in the internal spaces between particles".

So:
- **With "between particles" read as an overlap between two wholes** (no clause on apart): the words on file are met by both readings, whether or not a nucleus passes as one whole. Under reading (a) with a nucleus that is one whole, its nucleons are two wholes on one support, inside the nucleus, and their overlap is the internal pairing alone. msg_886 as written points to reading (a) for every part of a particle.
- **With "between particles" read as c3's Between** (apart included, as the derivation reads it): the derivation's statement stands: met by reading (b) always, and by reading (a) only if no whole has two whole parts that are apart.

Which of the two is the author's "between" is not on file; c3's `apart` clause is an assistant's definition (P1). The ALARM therefore has one more premise than it lists: the identification of the author's "between particles" with c3's Between (UNTRACED). With it, the alarm stands as listed; without it, msg_965 does not read against reading (a). Nothing is decided; no reading is chosen (correction R286-4).

---

## 5. The cards' statements, compiled by the checker

| Root | File (scratch) | Statements | Result |
|---|---|---|---|
| ROOT-G | `LEAN\gemini_scratch\check_hold_g\R266Card.lean` (sha256 `097a13946aaf95cadddee7af4ad952a3aed9ae57129aacf04995068d428311f6`), from `LEAN\gemini`, `lake env lean` | `clock_rate_exists` (statement; D^{1,2}, weak gradient and weak solution as three local definitions of mathematics; uniqueness at almost every place), `clock_class_needs_continuous_density` (statement; the rulers' regularity entry by entry, Mathlib holding no default norm on matrices) | compiles; `sorry` warnings only (statements only, as the task asks); output `R266Card.out` |
| ROOT-G | `...\gemini_scratch\check_hold_g\R281Card.lean` (sha256 `e7e2515598319a9e14216c18af35c04b19257f9efd232807e0529a45a68686c4`) | `span_every_direction`, `span_confined_two_parts` (statements, as the card writes them) | compiles; `sorry` warnings only; output `R281Card.out` |
| ROOT-L | `LEAN\patterns_codex2\check_hold_g\StepTimeCheck.lean`, `lake -d LEAN\patterns env lean` | the card's (a) and (b) with proofs; `nearest_of_time_invariant_options`, `crossPairing_norm_time`, `nearest_with_both_comparisons`, `standing_facts_pos` | compiles, no `sorry`; `propext`, `Classical.choice`, `Quot.sound` only; output `StepTimeCheck.out` |
| ROOT-L | `...\patterns_codex2\check_hold_g\WWWCheck.lean` | W1, the card's W2, W2 general, W3 (two parts), `excludes_iff_oneSupport` | compiles, no `sorry`; standard axioms only; output `WWWCheck.out` |

Copies of the four Lean files and their outputs: `reviews\CHECK-HOLD-G_work\lean\`. Scripts (sha256): `r266_clock_exist_check_v2.py` `1498a1fa06d96384cefa7b316ab0dd5c34f80da085034acc853990b7659dc465`, `r266_clock_exist_check_part2.py` `c58d44c8a09888a58cfce284f684bc2fe9f3cb1b337a729713360b752ffdc777`, `r266_clock_exist_check_part3.py` `2ac37705847519ad47c9705ae634d3722253c75779a4c645a4909478a38ff860`, `r266_clock_exist_check_part4.py` `16b79e13942fe43e4979af036ba66f8048900a0cdcd79e90bda6334389619e2d`, `r281_span_check.py` `bd2b42cce07a7b7ccc00dfcfaee62d6883bd848018507b3da7dc7b6dc513c7a0`, `r282_step_time_check.py` `c9f6ab906f155cb321e918ace834d6f11117372fb1ef5c45b04c017186e61408`. Every script is a check of steps, not load bearing.

---

## 6. Corrections, a numbered list per derivation (id, place, old words, new words, why)

### DERIVE-CLOCK-EXIST (R266)

1. **Section 6, "What the mathematics shows", last two sentences; section 0 item 7; the hand-back's section 2 item 3.** Old: "So the place where a clock rate reaches zero comes from placing an amount in A's units without its conversion; the burden is on that premise." / "The comparison side's premise (E1 place by place) is where a zero clock rate comes from (physics item 8)." New: "Within law (P), for every rulers of the class, the clock rate reaches zero at some place exactly when the amount is placed in A's units outside the image of A3.2's conversion (sup u ≥ 1; CE-3, CE-4); every such amount is the conversion of no density read at its places. On the comparison side this is the step of his one fixed number (E1): his printed first approximation, (70) g₄₄ = 1 − α/r with α fixed by M (70a), linear in one amount fixed in A's units, reaches g₄₄ = 0 at r = α once taken past the condition he prints ("in erster Näherung"). It is not the step of a solution: his still time–time equation, R₀₀ = C²f·Δ_h f (`ricci_00`) set equal to his source, is Δ_h f = (4πG/C⁴)(ε + Σpᵢ)·f with ε and pᵢ read at the place (comparison side, IMPORT), law (P) with the reading at each place multiplied by the clock rate; by CE-1's argument every still solution whose rulers are of the class on all of ℝ³ and whose ε + Σpᵢ is nonnegative, bounded and of finite total has 0 < f < 1 at every place. The textbook surface of zero clock rate (Schwarzschild's (14): 1 − α/R = 0 at R = α) is reached only with rulers outside the class (there the radial factor (1 − α/R)⁻¹ grows without bound) or a source that is not bounded: the premise there is E3, with E1 for its one constant α." Why: GR_PROMPT section 3 (say which of his three objects); no line of the derivation computes a solution; section 1.6.
2. **Section 6, the premise bullet; section 0 item 7.** Old: "read place by place, the amount per grid volume is given in A's units independently of the clock rates at its places (reading A)". New: add "(reading A is this derivation's place-by-place reading of E1, UNTRACED as a reading; E1's words are "one number, fixed at infinite distance, the same for every observer")". Why: point 1; Document 6's E1 says nothing place by place.
3. **Section 10 item 1; the hand-back's section 4 item 1.** Old: "For every arrangement of energy, each observer's clock rate exists, is unique for given rulers, is above zero at every place and below A's at every place, ..." / "Every arrangement of energy has, for each observer, one clock rate, above zero and below A's at every place, ...". New: "For every arrangement of energy and every rulers of Document 6's class, given, each observer's clock rate exists, is unique, is above zero at every place and, when any amount lies anywhere, below A's at every place; ... Whether the rulers each arrangement gives itself (Document 6 3.3, from the integral of f · dr) are of that class is not shown here." Why: P6; CE-1's hypothesis "W not zero almost everywhere".
4. **Section 0 item 2.** Old: "below 1 at every place where any amount lies anywhere". New: "below 1 at every place whenever any amount lies anywhere (W not zero almost everywhere)". Why: the old words can be read as "at the places where an amount lies", weaker than CE-1.
5. **Section 4.6, step 17.** Old: "By CE-1's steps 5 to 8 in these dimensions (which use no Sobolev embedding once f is bounded) f > 0." New: "f ≥ 0 by the strong maximum principle (a continuous f tending to 1, with W ≥ 0, has no negative minimum unless it is constant), and f > 0 by the Harnack inequality." Why: steps 5 and 6 test with v⁻ and (v − 1)⁺ in D^{1,2}, which for n ≤ 2 is not a space of functions; the result stands.
6. **Section 3 CE-3, section 4.4 step 10.** Old: "d³y". New: "dⁿy". Why: the statement is for every n ≥ 3.
7. **Section 2, the density read.** Old: "Its weight per grid volume". New: "Its amount per grid volume, times 4πG/C²". Why: THEORY_COMMON 5 (no "weight").
8. **Section 8 and card (a), the output.** Old: "∃! v ∈ D^{1,2}(ℝⁿ) with ...; and the continuous representative of f = 1 − v has ...". New: "there is a continuous f with 1 − f in D^{1,2}, solving law (P) weakly, with 0 < f ≤ 1, f → 1 at infinite distance and f < 1 everywhere when W is not zero almost everywhere; and any two solutions with 1 − f in D^{1,2} agree at almost every place" (compiled: `CheckHoldG.R266.clock_rate_exists`). Why: in Lean a member of D^{1,2} is fixed only at almost every place; "∃!" over functions is false as written.
9. **Section 7 (what is not yet understood), a fourth item.** New: "4. CE-1 with the rulers each arrangement gives itself (Document 6 3.3, from the integral of f · dr) in place of given rulers: whether those rulers are of the class for every distribution. A derivation task (THEORY_COMMON 2a), not a question." Why: section 1.6.

### DERIVE-SPAN (R281)

1. **Section 3 (b) and (c), d = 1, n = 2; section 4.4 and 4.6 step 12.** Old: "for d = 1, O has two points and S_k is that one direction" / "S_k is one direction". New: add "when the other point of O is a possible outcome (COL-OPEN on a set of two points allows the outcomes {p_b} alone, and then S_k = {0})". Why: point 4.
2. **Section 4.7, last bullet.** Old: "With COL-OPEN, the outcomes common to the two histories α and β hold an open part of O whenever k's momentum and energy are the same in both." New: "With COL-OPEN and Document 5's hypothesis on COL that the outcome set of a change is fixed by the changing body's own state (ATONCE_GENERAL, Theorem B2's hypotheses; CHECK-ATONCE correction 17), the outcomes common to α and β are that one set, and it holds an open part of O whenever k's momentum and energy are the same in both." Why: two open parts of O need not meet.
3. **Section 0 item 4, section 4.7 first bullet, the hand-back's section 2 item 4.** Old: "H4 ... is DERIVED for every body of the class above, on special relativity at a place (SA-5, IMPORT reduced) and the hypothesis that the possible outcomes hold an open part of the conserved set (COL-OPEN)." New: keep, and add: "COL-OPEN is a hypothesis Document 5's COL does not hold; when H4's rows in ATONCE_GENERAL cite SPAN-G, COL-OPEN joins its premise table. H4 stays false for a body of two parts at zero momentum (SPAN-G (b)), as Document 5 already says." Why: point 1.

### DERIVE-STEP-TIME (R282)

1. **Section 0 item 1, section 3 ST-1, the card's step 7.** Old: "for every q ≥ 0". New: "for every q > 0" (`standing_facts_pos`). Why: at q = 0 the packet is empty and its pairing is zero only through 0/0 = 0.
2. **Section 1 (registry 2.3's line) and section 8 (ALARM).** Old: msg_871 quoted as "it happens in all times as well. This is how motion is carried to the next frame (t+1)." New: quote also "When we collapse at t, we also collapse at t+1, t-1, etc. This allows collapse to know where to use as a center of mass for t+1."; and in section 8: "Read with these sentences (the collapse at t, t + 1 and t − 1 together), there is no conflict; the conflict stands on the reading of registry 2.2's "two successive collapses" as collapses at successive moments of the packet's own clock." Why: point 5; 3.4.
3. **Premise table P3, section 8's premises, the card's hSucc label.** Old: "SUCC-OPT (UNTRACED)". New: "SUCC-OPT: its comparison, the wave with itself shifted in space and time, is the author's reading (a) of entry 2.7 (msg_1489, HINT; not yet in the registry); that the options are exactly the passing translates of the packet before the step stays UNTRACED, since "(b) is also true" adds a comparison with the configuration before the collapse, which can be a different wave. ST-1 holds for every set of options closed under setting the time part to zero (`nearest_of_time_invariant_options`), so also with a comparison of form (b) added whenever each packet has one frequency (`nearest_with_both_comparisons`, on the checker's form `crossPairing`, UNTRACED, on FLAT-STEP)." And the alarm's UNTRACED premises become FLAT-STEP and "exactly the options". Why: 3.5.
4. **Section 10 and the card (a).** Old: `nearest_common_frequency_no_time_part` as the library theorem. New: `nearest_of_time_invariant_options` as the general theorem, `nearest_common_frequency_no_time_part` as its call (one proof each, as now). Why: proof gate item 1 (the claim, not the case).

### DERIVE-WWW (R286)

1. **Title, section 0 item 4, section 4, the hand-back's table.** Old: "with WITHIN-OWN they exclude each other exactly when the two parts share one support" (carried by W3, the "if" only). New: add W3′, the "only if", or state the equivalence: `excludes_iff_oneSupport` (compiled): for every density map, whole, decomposition and two distinct parts, Inside excludes Between under every data, test and comparison meeting WITHIN-OWN exactly when OneSupport(z_k, z_l); "share one support" meaning with each other. Why: point 4.
2. **The card's W3.** Old: `hc : ∀ k, dens (zs k) = fun e => c k * dens z e`. New: the same for k and l only (compiled). Why: the card's check 8 says "the two parts only"; the Lean asked every part.
3. **The card's W2.** Old: `zs : Fin 2 → History W Fr`, `Inside g .perSpace z zs 0 1`. New: every finite index K, every k ≠ l, either domain test (`definitions_alone_do_not_exclude_general`, compiled). Why: G3's number test.
4. **Section 6, "The author's words" and "What the mathematics gives with those words"; the ALARM; section 12 item 2.** Old: "msg_914 and msg_965 place the weak force at the nucleus and call it "the overlap between particles", the force "that keeps the nucleus together": the nucleons of a nucleus are between particles." / "So the words on file are met by reading (b) in every case, and by reading (a) only if no whole has two parts that are wholes and apart." / ALARM premises: three. New: quote msg_965 whole, its last sentence as the question it is; and "With "between particles" read as an overlap between two wholes (no clause on apart), the words on file are met by both readings, whether or not a nucleus passes as one whole: under reading (a) the nucleons of a nucleus that is one whole are two wholes on one support, and their overlap is the internal pairing alone (`overlap_one_profile`), msg_660's "overlap in the internal spaces between particles". With it read as c3's Between (apart included), they are met by reading (b) always and by reading (a) only if no whole has two whole parts that are apart. Which of the two the author's "between" is, is not on file." ALARM: add the premise "the author's "between particles" is c3's Between, with its clause apart (UNTRACED: c3 frozen by Claude; his words state an overlap)". And msg_886: "as written, ONE-SUPPORT for every part of a particle's wave (SPEC 3.4 reads it for the parts that do not pass alone)". Why: 4.4, 4.5.

---

## 7. The cards: re-gate recommendations

| Card | Recommendation | The statement |
|---|---|---|
| R266 (a) `clock_rate_exists` | **HOLD** (Mathlib gap, size L: D^{1,2} with weak gradients, truncation, De Giorgi–Nash–Moser, Harnack; as the card says), with the output **rewritten** as correction 8 | For every n ≥ 3, every continuous symmetric K with λ\|ξ\|² ≤ ξᵀKξ ≤ Λ\|ξ\|², K → identity at infinity, every W ≥ 0 in L¹ ∩ L^∞: there is a continuous f with 1 − f ∈ D^{1,2}, ∫K∇f·∇φ + ∫Wfφ = 0 for every smooth φ of bounded support, 0 < f ≤ 1, f → 1 at infinity, f < 1 everywhere if W is not zero almost everywhere; and any two such solutions agree at almost every place. (Compiled as a statement: `CheckHoldG.R266.clock_rate_exists`.) |
| R266 (b) `clock_class_needs_continuous_density` | **GO** (POSSIBLE) | as the card (three distance coordinates, the allowed case); compiled as a statement |
| R266, the row | **REWRITE** confirmed | to card (a) as rewritten above |
| R281 (a) `span_every_direction` | **GO** (POSSIBLE) | as the card; compiled as a statement |
| R281 (b) `span_confined_two_parts` | **GO** (LIKELY), d ≥ 2 as the card has it | as the card; compiled as a statement |
| R282 (a) `nearest_common_frequency_no_time_part` | **REWRITE of the row confirmed → GO** | the general theorem `nearest_of_time_invariant_options` (every set of options closed under setting the time part to zero; every step an option and of least combined length among them ⟹ every time part zero) with `nearest_common_frequency_no_time_part` as its call; both compiled with proofs, standard axioms only |
| R282 (b) `time_part_bound` | **GO**, ONE-LINE (written only if a page states it) | as the card; compiled with proof |
| R286 W1 `inside_and_between_iff` | ONE-LINE (no library proof) | as the card; compiled |
| R286 W3 `inside_not_between_of_one_support` | **GO**, with ONE-SUPPORT of the two parts only; better, in its place, **`excludes_iff_oneSupport`** (it carries the page's "exactly when"; W3 is its "if" direction) | compiled with proofs |
| R286 W2 `definitions_alone_do_not_exclude` | **REWRITE** (number test) | `definitions_alone_do_not_exclude_general`: every finite index K, every k ≠ l with Parts z zs, either test: ∃ g b, Inside g test z zs k l ∧ Between g test b (zs k) (zs l); written only if the page keeps "and not otherwise" (G7) |

---

## 8. Narrowings, listed apart (what, where, why)

1. **R266, the comparison side's zero** (correction 1): "the comparison side's zero clock rate comes from E1 place by place" is narrowed to his one fixed number (his first approximation), and not said of a solution. Why: computed in 1.6; a solution's still equation has reading B's form, and its zero needs rulers outside the class (E3). What the mathematics carries is not narrowed: within law (P), a zero ⟺ an unconverted amount, stated at full strength (an "if and only if").
2. **R266, the plain words** (corrections 3, 4): "every arrangement" narrowed to "every rulers of the class, given", and "below A's" to "when any amount lies anywhere". Why: the carrier's hypotheses (P6; W not zero almost everywhere).
3. **R281, d = 1, n = 2** (correction 1): one direction only when the other point of O is a possible outcome. Why: COL-OPEN on two points.
4. **R281, Theorem B2's common outcomes** (correction 2): needs Document 5's own-state hypothesis in addition to COL-OPEN. Why: two open parts need not meet.
5. **R282, the member** (correction 1): q > 0. Why: q = 0 is the empty packet.
6. **SPEC 3.4's reading of msg_886** (named in 4.4, not this derivation's text): "Every part" narrowed there to "the parts that do not pass on their own"; listed for the controller.

Widened, not narrowed: R266 uniqueness (among all continuous solutions tending to 1); R282 ST-1 (every set of options closed under setting the time part to zero; with comparison (b) added); R286 W2 (every index, either test) and the "exactly when" (proved both ways).

---

## 9. What is not yet understood (exact statements)

1. **R266:** CE-1 with the rulers each arrangement gives itself (Document 6 3.3, from the integral of f · dr) in place of given rulers of the class: whether those rulers are of the class for every distribution. A derivation task (THEORY_COMMON 2a). Also the derivation's own items (the critical case of CE-6; densities continuous but not Hölder; Document 6's Lean statements on the wider class), unchanged.
2. **R282:** the mathematics of msg_1489's comparison (b) (the configuration after the collapse against the one before it, a different wave): no file states it; the checker's `crossPairing` is one form, UNTRACED.
3. **R286:** whether the author's "between particles" carries c3's clause `apart` (4.5); with Granularity's data for a whole made of wholes, it decides between the readings for 3.5 (5).
4. **R281:** the derivation's three items, unchanged.

Searched: archive (`git grep -n -i --no-index` in both folders): "isntantaneously|instantaneous" (RL-586 found in DECISIONS.md; the archive folders hold none), and every quotation above by its exact text (script; all found, msg_871 and msg_965 read whole). Catalog (`tools\catalog_search.py --line`): "zero clock rate comes from the amount placed in A's units without conversion" (nearest SPEC:units-distance-velocity:3.6, DER:doc3/CE_I:hdd3bf2e5; none on this); "time-time equation of the field equations source multiplied by the clock rate still arrangement" (nearest ROOT-G `fixed_number_excludes_empty_time_time`, `einstein_still_components`: the comparison side's still components on file, cited; `ricci_00` used in 1.6); "rulers of the arrangement stay in the class positive clock rate fixed point" (nearest SETTLED:the-rulers-it-s-just-f, MSG:1213: the method, not this statement); "next configuration can be a different wave comparison with the configuration before the collapse" (nearest MSG:1381, MSG:46, MSG:868: none states (b)'s mathematics).

## 10. For the author (told, not asked; plain words; not load bearing)

1. Your clock-rate result holds and is now checked: with each observer's reading converted at its own place (your A3.2), every arrangement's clock rate stays above zero and below A's at every place, for the rulers of Document 6's class. Without the conversion, an amount placed in A's units reaches a zero once it is large enough. Einstein's first approximation, with its one fixed number, takes exactly that step. His exact equations for still arrangements do not: they take the source as read at each place, multiplied by the clock rate, much as yours do, and with rulers of Document 6's class and ordinary content (bounded, not negative) they also never reach a zero clock rate. Their zero surface appears only where their rulers grow without bound (or their source does): the premise that rulers come from his metric and not from the integral of f · dr.
2. Your answer that entry 2.7 is "(a), but (b) is also true" does not change the result on the time part of a step: for a wave of one frequency the nearest step is still at one moment of its own clock. Your words of 30 November, "When we collapse at t, we also collapse at t+1, t-1, etc.", read as the collapse happening at every moment together, and on that reading there is no conflict.
3. Your words on the weak force speak of an overlap between particles; they do not say the particles are apart. Read that way, they agree with both readings of the nucleus: the nucleons may share one place and still overlap as two particles, and their overlap is then the overlap in the internal spaces alone, as you said.

## 11. Limits kept; cost

`date` run before every time written (start 20:57 PST; the end below). Python as `python -I -B -X utf8`. Backslash text with Write/Edit only (one script edit by a Python heredoc whose replaced text held no backslash, and one `sed` of argument types; the files run as shown). No Downloads folder opened; no recursive search from a drive or home root; paper 1 not used. No sub-agents, no Codex, no `lake build`. `check_words.py` on this file: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words. Work ended 21:43 PST (by `date`). Tokens: about 250,000 (estimated from the session; the harness's figure is not visible to this agent).
