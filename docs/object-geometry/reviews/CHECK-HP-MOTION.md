**State: DONE (Mon Dec  7 22:29:53 PST 2026, by `date`; read from 22:06 PST, scripts from 22:17 PST, written 22:24 to 22:30 PST).** The independent check (Iron Man protocol, one review round) of `docs\object-geometry\derive\DERIVE-HP-MOTION.md` (DONE, UNCHECKED, 22:04:57 PST, 292 lines) and its scripts `hpm1_readings.py` (30/30), `hpm2_every_observer.py` (6/6), `hpm3_quotes.py` (13/13). Written by Claude alone: no sub-agent, no Codex, no Lean build. Read first, whole: `PHYSICS_RULES.md` (instructions 7 to 14), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_FRAMING.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` with its additions A to E of 7 December, `WATERING_EXAMPLES.md`, `PHYSICS_KNOWN_FALSE.md`, `GR-Dec 3\project\WORDS.md`; the brief `plan\DERIVE-HP-MOTION_BRIEF.md`; the derivation and its three scripts with their outputs; `DERIVE-ACTION-AT-ONCE-RULERS.md` (cited AAR) whole and `reviews\CHECK-ACTION-AT-ONCE-RULERS.md` (cited CA) sections 1 to 8; `doc6\derive\LAW_DERIVATION.md` sections 6 and 7 and its premise table; the author's messages msg_534, msg_641, msg_1190, msg_1214, msg_1223, msg_1506 and msg_1542, whole, in both archives. Paper 1 is not used. Nothing is set beside Einstein's equations (msg_1190).

# `CHECK-HP-MOTION` · the independent check of the two readings of the author's "determined by" at a moment of motion

"The derivation" is `DERIVE-HP-MOTION`; its sections are written §n. Scripts of this check, in `CHECK-HP-MOTION_work\` (each output beside it), run as `python -I -B -X utf8`, sympy, exact:
- `chpm1_curvature.py` (checks 1, 3 and 4; 40 of 40 True). A route of its own: the Ricci tensor from the linear formula R_μν = ½(∂_ρ∂_μh^ρ_ν + ∂_ρ∂_νh^ρ_μ − □h_μν − ∂_μ∂_νh), not from the Christoffel symbols. Every "zero away from the part" is an exact polynomial identity: each expression is written as (a + b r)/den with a, b polynomials in the labels and r = √(x·x), and every coefficient of a and b is set to zero; no sample points. Every total over a ball is computed through a sphere of symbolic radius, integrated exactly in the angles. D carries a parity-odd member, d₇(n·v)[(v × n)⊗n + n⊗(v × n)], which meets AAR-3 (ii)'s exchange identity too. A3.3 at infinite distance is read four ways.
- `chpm2_quotes.py` (check 2; 11 of 11 True): every quotation of the author found word for word in both archives; the words of his that bear on the readings.
- `chpm3_old_texts.py` (section 10): every "Old:" text below (31) found exactly once in the derivation at its turn; the corrected copy written to the scratchpad only.

The scripts carry nothing; every statement below carries its own argument.

---

## 1. Verdicts

| Result | Verdict | In one line |
|---|---|---|
| §1, the author's words | **AGREE AFTER CORRECTIONS** (K-1, K-2, K-6, K-27 to K-29; labels K-20, K-21, K-30) | All 14 quotations word for word. Two restatements are not his words: msg_534's object is "the gravitational curvature in a gausian surface", not "the content"; and "His words say nothing of momentum or of moving content" is not so of msg_1190 and msg_1506, which the derivation itself quotes. His later words, "Mass is the amount of curvature of m3,1.", are not weighed beside "determined by". |
| HPM-1 (Reading A fails with A3.4, every φ) | **AGREE AFTER CORRECTION** (K-8, K-26) | True for every φ, with no regularity. The proof compared φ at "the same 𝓜_inside(V)" at a finite amount, which is carried only at the coefficient of the amounts; the repair goes through the still arrangement, which fixes φ near zero amount, and the moving one contradicts it. GENERAL. |
| HPM-2 (Reading B removes the three-way conflict) | **AGREE AFTER CORRECTIONS** (K-7, K-9) | (i) to (iii) and (v) recomputed. (iv), "on still content Reading B is Reading A", needs one sentence: a function of the parts' amounts that depends neither on their spread nor on how the content is divided into point amounts depends on still content only through 𝓜_inside. GENERAL. |
| HPM-3 (A3.3 at infinite distance) | **AGREE on its reading, AFTER CORRECTIONS** (K-4, K-5, K-11, K-12, K-14, K-17, K-19, K-22, K-24); (d) **STRENGTHENED** (K-13) | (a) to (e) are exact on A3.3∞, the holding accelerations added over closed surfaces at infinite distance. A3.3∞ is the session's reading, not the axiom's text. Read on the clock gradient's totals, (b) fails: Reading B on the holding accelerations and A3.3 both hold on ζ = 3/2, b − b′ = 3. Read for each observer at infinite distance with a still point amount's law, (c)'s member narrows to ζ = 0, b = −2, b′ = 1. With NT no reading that asks anything meets Reading B. GENERAL over AAR-3's class. |
| HPM-4 (H-P0 by every observer) | **AGREE**, two strengthenings (K-15, K-16) | No counterexample. "Every observer" is read as msg_1542 defines it: every place, on a platform or in motion; R(U, U) = 0 for every such U is exactly all of R_μν = 0. The degree-four step covers every D, parity-odd ones included; the linear term joining the time and a place is exactly b, b′, b″ once turns are used; the space–space part is zero on no ζ of CA-4's whole line, not only at one member. GENERAL. |
| §4, law (T) at every moment | **AGREE AFTER CORRECTIONS** (K-3, K-10) | The formula is exact at the coefficient of each amount. "At every moment" needs AT-ONCE-STATE at the moments just after a change of the Collapse's kind; without it, it holds at the moments at which each moving part has moved uniformly for the light time across the region (CA-5). |
| §5.1, §5.4, §5.5 | **AGREE** | Recomputed: the mean of Φ, the change of each total at a change, the cycle's limit. |
| §5.6, ζ and the observations | **AGREE AFTER CORRECTIONS** (K-17, K-18) | Rows recomputed; two rows added (the other readings of A3.3). The two rows with NT are one member. For a body whose speed comes from its binding, the observations reach the order of a product of two amounts, where the clock's part quadratic in the amounts is not on file. |
| §6, §7 (not yet understood; the premise table and law list) | **AGREE AFTER CORRECTIONS** (K-19 to K-24, K-30) | Readings A and B, A3.3∞ and the every-observer reading are the session's readings (UNTRACED), not HINT or DEFINITION. New NU-HPM-6: which law of gravity an observer writes at a moment of motion. |
| §8, the premise of general relativity | **AGREE AFTER CORRECTION** (K-25) | It passes the takeaway test (section 6). HOLD-P is named as a HYPOTHESIS. |
| §9, the gate | **AGREE** | N = 3 (HPM-1, HPM-3, HPM-4), S = 0, W = 0, T = 0. K-16 removes the one specific member cited in HPM-4. |
| §10, the Lean cards | **AGREE AFTER CORRECTION** (K-26) | LC-HPM-1's formula carries the equal-amount premise of the old proof; given in the form of K-8. |
| §11, for the author | **AGREE AFTER CORRECTIONS** (K-27 to K-29) | msg_534 restated as "the content"; A3.3's reading given as his axiom's text; msg_1506 left out. |
| §12, scripts and tools | **AGREE**; K-31 brings §12.1 up to date after the corrections | `check_words.py` 0 / 0 / 9 and `check_hedges.py` 0, as stated. |

**Check 3, the counterexamples, in short.**
1. HPM-1 and HPM-2: no counterexample. HPM-1's proof leaned on an equality of the amounts at a finite amount that is not carried; repaired, the result is unchanged, for every φ.
2. HPM-3: counter-readings, not counterexamples. "A3.3 at infinite distance still bites" holds in the session's reading A3.3∞; read on the clock gradient's totals, (b) fails (Reading B on the holding accelerations meets A3.3 at ζ = 3/2, b − b′ = 3). Read for each observer, the member of (c) narrows to one point. Read with a moving point amount's own law of gravity as AAR-3 gives it, A3.3 asks nothing at this coefficient. (d), "with NT, Reading B and A3.3 at infinite distance cannot both hold", holds in all four readings that ask anything.
3. HPM-4: no counterexample, and it is general. Every observer of msg_1542, every D (parity-odd ones too), and every linear term joining the time and a place (exactly b, b′, b″ by turns): the space–space curvature at degree two is zero for no member.

---

## 2. Check 1: every identity recomputed

| hpm | Result | chpm1 |
|---|---|---|
| hpm1 (H1) | c₁ = 2β_Φ, c₂ = 2β_Φ − (b − b′), c₃ = 2β_Φ + 2ζ − 3 − (b − b′), Φ free; R_tt at degree four is −½(v·∇)²(m tr D/r): hold, as exact polynomial identities | (C1) |
| hpm1 (H1) totals | 4πm(1 + (α + β_Φ)\|v\|²) − (4π/3)c_k m\|v\|² over every ball, every radius: holds, by exact integration through a sphere of symbolic radius; R_tt = div[∇F − v div β − ½v(v·∇)tr k] checked at every degree with D free | (C2) |
| hpm1 (H2) | α + β_Φ = 1 under A3.4; with H-P0 in reading k the total is 4πm(1 + \|v\|²), for every ζ, b, b′, b″; the three lines ζ = 0, b − b′ = 2ζ, b − b′ = 4ζ − 3 | (C3) |
| hpm1 (H3) | ζ = 0, b = b′ − 3 (R_tt or the clock with A3.3∞); none (holding with A3.3∞); ζ = 3/2, b = b′ (both totals): hold | (C4), (C7) |
| hpm1 (H4), hpm2 (E2), (E3) | R_ti at degree one: b + b′ = −4, b″ = 0; R_ij at degree four forces D = 0 (here with d₇ too); R_ij at degree two with D = 0: no solution with A3.4's balance; all of R_μν at degrees one and two with D = 0: no solution with Φ free | (C5) |
| hpm1 (H5) | ΣE_a\|v_a − v̄\|² = ΣE_a\|v_a\|² − E_V\|v̄\|² | (C3) |
| hpm1 (H6), (H7) | the change of each total at a change; along minus across: ζ for the clock, ζ + b + 2b′ for a still test body, c₃ for the cloud | (C4), (C7) |
| hpm2 (E4) | linear term: checked on one cubic trial term in hpm2; here in general (M(z)v·w = M(−z)w·v for every v, w exactly when M(−z) = M(z)ᵀ) | (C6) |
| hpm3 | 13 of 13 quotations, and the 14th on the same lines | chpm2 (Q1) |

No value was rounded; no number in a result was evaluated in floating point.

---

## 3. Check 2: the author's words

**Word for word.** Every quotation on the derivation's lines led by "The author (" (14 quotations, of msg_534, msg_641, msg_1214, msg_1190, msg_1223, msg_1506) is found word for word, whitespace joined, in `GR-Dec 3\chris_words\` or `design-engine-round-loop\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\` (chpm2 (Q1); msg_534 and msg_641 are in the second archive only). Dates and the context line of msg_1214 are as the files give them. In §11, "determined by" is his; the other four phrases in quotation marks there are the session's own readings, not his words (chpm2 (Q1b)).

**What his words carry, and what the session added.** The list of seven additions in §1 is right: "region", the argument of "determined by" as one number, one φ, "equals", "at every moment", the time–time part, and the split into H-P0 and H-P1 are LAW_DERIVATION Step 3's reading ("the reading written here is mine"). None of msg_534, msg_641, msg_1214 contains "equal", "momentum" or "region" (chpm2 (Q8)).

**Three restatements that are not his words.**
1. **msg_534's object.** He wrote: "In our model, we can represent the gravitational curvature in a gausian surface by a point mass." §0 item 1 and §11 write "the content of a Gaussian surface" (chpm2 (Q2), (Q3)). The point amount represents the curvature in the surface; which amount it carries is what the two readings differ on. Corrections K-1, K-27.
2. **"His words say nothing of momentum or of moving content"** (§1). It is so of msg_534, msg_641 and msg_1214. It is not so of the two messages §1 quotes beside them. msg_1190's thought experiment is content in motion: "a infinitely shell mass of objects falling inwards", with "The kinetic energy has a mass, and the curvature needs to cancel the mass." msg_1506 names momentum among what rest energy is: "What is rest energy? It's charge, momentum." (chpm2 (Q4), (Q6), (Q7)). Correction K-6.
3. **"His words carry 'determined by', not 'equals'"** (§0 item 1). It is so of the three messages. His later words (msg_1506, 7 December, later than msg_1214) say "Mass is the amount of curvature of m3,1." and "We've said that the total energy has to show up in curvature." (chpm2 (Q5)). Read as written, the first is an identity between the amount and the amount of curvature. It names no region, no moment of motion, no 4π(G/C⁴) and no time–time part, but it is nearer to "equals" than "determined by" is. His later words lead, and neither is dropped. Correction K-2, and K-29 for §11.

**Are Readings A and B fair to his words?** Yes, after K-1, K-2, K-6, K-27 to K-29.
- Each is a reading of "determined by" at a moment of motion, and neither is chosen. Reading A adds "alone" and "the complete amount"; Reading B adds "motion included". Neither addition is in his words, and §1 and §3.1 say so.
- What each reading implies against his later words: Reading A takes "Mass is the amount of curvature of m3,1." as written, and then meets HPM-1. Reading B makes it hold where every part is still, and at a moment of motion the amount of curvature is the amount plus Σp_a·ẋ_a. "It's charge, momentum." names momentum, and "the total energy has to show up in curvature" holds under both, since under Reading B the amount appears in the total with the momentum term beside it. These words settle neither reading, and the corrected §11 says what each implies without choosing.
- Nothing is put in his mouth once §11's two restatements are corrected (K-27: msg_534; K-28: A3.3 described as "your axiom that the observers at infinite distance read the whole amount through the force they feel", which is the session's reading of A3.3, section 5).
- His words are labelled HINT. Readings A and B are the session's readings of them, and an assistant's restatement of a hint is the assistant's (PREMISE_RULE item 2): Q9 and Q10 become UNTRACED readings of HINT messages (K-20, K-21), and so does §6's list (K-30).

---

## 4. Check 3: counterexamples first

### 4.1 HPM-1: Reading A, every φ

**Sought.**
- (a) A φ that separates the two arrangements because their amounts differ beyond the coefficient.
- (b) An observer's reading of "the amount" that supplies the factor 1 + |v|² (CA route (i)).
- (c) Reading A in one reading k, with H-P0 not in that reading.

**Found.** (b) and (c): none. Reading A in reading k gives H-P0 in that same reading by additivity (step 1). CA 4.2 shows that A3.3's factors (1/f, γ) belong to the observer who reads, not to the part read.

(a) is where the proof as written leaks. Step 2 says "Both have the same 𝓜_inside(V)", then scales every amount by ε and compares "φ(ε𝓜)" for both. That equality is carried at the coefficient of the amounts (f = 1, potential energies of higher order). At a finite ε, each part's amount E = fγE₀ carries the clock rate at its place, which the other part's motion changes (AAR-3), and 𝓜_inside(V) carries the placement of each pair's potential energy, which is not yet understood (NU-HPM-3). So "the same 𝓜 at every ε" is not carried. With different arguments, a φ with no regularity could take the two values.

**The repair (K-8), for every φ.** SMOOTH gives the totals and 𝓜_inside(V) derivatives in ε at 0.
1. Along the still arrangement, 𝓜_s′(0) = Σ_{a∈V}E_a > 0, so 𝓜_s is invertible near 0. Reading A then fixes φ(y) = K_s(𝓜_s⁻¹(y)) for every y in some (0, y₀), and φ(0) = 0 (step 1). So φ is differentiable at 0, with φ′(0) = 4π(G/C⁴).
2. Along the moving arrangement, 𝓜_m′(0) = Σ_{a∈V}E_a as well, so Reading A gives K_m′(0) = φ′(0)𝓜_m′(0) = 4π(G/C⁴)Σ_{a∈V}E_a.
3. Section 2 gives K_m′(0) = 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a). The two differ by 4π(G/C⁴)Σ_{a∈V}E_a|v_a|² ≠ 0.

No φ exists, of any regularity: the still arrangement fixes it near zero amount, and the moving one contradicts it. The statement stands at full strength. GENERAL: every arrangement with a part in motion, every region holding one, every reading k, every ζ, b, b′, b″.

### 4.2 HPM-2: Reading B

**Sought.**
- (a) Reading B met with c_k ≠ 0.
- (b) A region not a ball.
- (c) Reading B's "content" on still content.

**Found.**
- (a) None. With c_k ≠ 0, the total of an empty region depends on the parts outside it, so it is no function of its (empty) content. So Reading B holds exactly when c_k = 0.
- (b) None. With c_k = 0, the curvature vanishes off the parts, so every region's total is the sum of its parts' ball totals (chpm1 (C2), every radius).
- (c) needs one sentence. Reading B, as §3.1 writes it, is a function of "the amounts of the parts inside and their momenta and velocities". On still content that is a function of the list of amounts, which need not be a function of their sum (Σg(E_a) with g not linear, for one). It reduces to 𝓜_inside because the content's division into point amounts is not fixed: the setup changes at every step of the integral (msg_1244, msg_1560, AAR §1). So Ψ cannot depend on the division, and any two divisions of still contents with the same sum are joined by splitting and joining parts. With that sentence (K-7, K-9), (iv) holds and LAW_DERIVATION Steps 4 to 6 apply.
- (v): ΣE_a|v_a|² = E_V|v̄|² + ΣE_a|v_a − v̄|², exact for N parts (chpm1 (C3)). With V's amount and momentum given, one point amount represents V's total exactly when every part inside has one velocity.

### 4.3 HPM-3: A3.3 at infinite distance

**Sought: a reading of A3.3 under which (b), (c) or (d) changes.** The axiom's text (GR_PROMPT §4): "Each observer's law of gravity holds the amount of energy AS THAT OBSERVER READS IT: m = 𝓜/f for an observer on a platform …, so that f · m = 𝓜 at every moment and place". It does not say which law of gravity an observer writes at a moment of motion. The derivation reads it through the holding accelerations added over closed surfaces at infinite distance (A3.3∞). chpm1 (C4) computes what an observer on a platform at infinite distance reads in the direction n, at the coefficient of the amount, from what a moving part sets at once:
- the holding acceleration (what it feels holding still, a = ∇F + ∂_tβ), r² a·n = m[1 + (1 − ζ − b′)|v|² + (ζ + b + 2b′)(n·v)²];
- the clock gradient, r² n·∇F = mΦ(n, v).

Four readings of "the observers at infinite distance read 𝓜", each with Reading B (chpm1 (C4)):

| A3.3 at infinite distance read as | alone | with B on R_tt | with B on the clock curvature | with B on the holding accelerations | with NT |
|---|---|---|---|---|---|
| the holding accelerations added over a closed surface (A3.3∞, the derivation's) | b − b′ = 2ζ − 3 | ζ = 0, b − b′ = −3 | the same | none | ζ = 3/2 alone; with B: none |
| the clock gradient added over a closed surface (LAW_DERIVATION section 6's form, with ∇f) | ζ = 3/2 | ζ = 3/2, b − b′ = 3 | none | ζ = 3/2, b − b′ = 3 | ζ = 3/2 alone; with B: none |
| each observer, each direction, a still point amount's law, on the holding accelerations | b′ = 1 − ζ, b = ζ − 2 | ζ = 0, b = −2, b′ = 1 | the same | none | none, for every ζ |
| each observer, each direction, on the clock gradient | none (Φ ≡ 1 is S0, excluded by A3.4) | none | none | none | none |

A fifth reading: each observer's law of gravity for moving content is the at-once law AAR-3 gives, ln f = −(m/r)Φ(n, v). The amount in that law is m, so A3.3 holds at the coefficient for every member and asks nothing.

**What this does to HPM-3.**
- (a), (c), (d) and (e) are exact on A3.3∞ (chpm1 (C4)).
- (b), "Reading B read on the holding accelerations and A3.3∞ cannot both hold", is carried on that reading only. Read on the clock gradient's totals, both hold, on ζ = 3/2 and b − b′ = 3 (P15).
- (c)'s member narrows, read for each observer on the holding accelerations, to the one point ζ = 0, b = −2, b′ = 1 of its line. On that point a still test body reads no direction (ζ + b + 2b′ = 0), and nor does the clock or the cloud.
- (d) holds in all four readings that ask anything, so it is stronger than written. Read for each observer, A3.3 with NT holds for no ζ without Reading B: the observer on a platform at infinite distance along a moving part's velocity reads m(1 + |v|²) for every ζ (AAR-3: Φ = 1 + |v|² along v).
- That A3.3 at infinite distance bites at all depends on the law of gravity read at a moment of motion (the fifth reading). That is a new item not yet understood, NU-HPM-6 (K-19).

Which reading is the axiom's is a question about the form of A3.3 at a moment of motion. LAW_DERIVATION's premise table records that A3.3's form for every closed surface is the author's to write on the page (its P3, D7). This check does not choose. It names the readings and what each gives (K-4, K-11, K-12, K-13, K-17, K-22).

### 4.4 HPM-4: H-P0 by every observer

**Is "every observer" read as the definition on file reads it?** Yes. msg_1542 and WORDS.md: "Observer O is shorthand for the frame of reference that the Observer exists in": a place p in the frame of the calculation, with its clock and rulers, on a platform or in motion at velocity u relative to the platform at its place (`moving_observer_reads`). Its time–time curvature at p is R(U, U) with U = γ(1, u). R(U, U) = 0 for every |u| < 1 is a quadratic polynomial in u vanishing on an open ball, which holds exactly when every component R_μν is zero (chpm1 (C5)). That is HPM-4's object.

**Sought.**
- (a) A D outside the script's family.
- (b) A term joining the time and a place outside b, b′, b″.
- (c) A member on CA-4's line other than the one shown.
- (d) Φ left free.

**Found: none.**
- (a) The degree-four step R_ij = ½(v·∇)²(m D_ij/r) holds for every D, since only ½∂_t²h_ij carries two time derivatives of the rods. The argument (q(n)/r linear along every line parallel to v and zero at both ends) forces every component to zero. chpm1 (C5) checks it on the family with the parity-odd member d₇, which meets AAR-3 (ii)'s identity (chpm1 (C6)) and is not in hpm1's family.
- (b) HPM-4 (iii) shows the term is linear: the two entries of a pair must agree, since their difference has zero gradient and vanishes at infinite distance. So f(z, v) = M(z)v with M(−z) = M(z)ᵀ. With SCALE, M = (m/r)N(n). A turn of the whole arrangement maps its account to the turned account (the grid of the sum is fixed up to affine maps, and turns keep A's grid), so N(Rn) = RN(n)Rᵀ for every turn R. That leaves exactly N = b1 + b′n⊗n + b″[n×] with constant b, b′, b″, each meeting N(−n) = N(n)ᵀ (chpm1 (C6)). The class is the whole linear class: a strengthening of (iii) (K-15).
- (c) On CA-4's whole line (b = 2ζ − 7/2, b′ = −2ζ − 1/2, b″ = 0), R_ij at degree two is zero for no ζ (chpm1 (C5)); this follows from (ii). The derivation cites one member, ζ = 0, b = −7/2, b′ = −1/2. That is a number standing for the line, and the general statement replaces it (K-16).
- (d) With Φ free and D = 0, all of R_μν = 0 at degrees one and two has no solution (chpm1 (C5), as hpm2 (E2)).

HPM-4 is GENERAL over AAR-3's class (every arrangement at the coefficient of each amount, since the parts' contributions add; every ζ, b, b′, b″, D).

---

## 5. Check 4: instruction 9 both ways

### 5.1 A3.3 at infinite distance at a moment of motion: is the deriver's reading the axiom's text?

No. The text names each observer and its law of gravity, at every moment and place. A3.3∞ instead adds the holding accelerations of the observers on platforms over closed surfaces at infinite distance. That is LAW_DERIVATION's closed-surface form (its section 7), whose premise table says the form "for every closed surface is the author's to write on the page (D7)". It is read on the holding accelerations, where LAW_DERIVATION's own formula (its section 6, ∮⟨∇_h f, ν⟩_h dA_h) reads the clock gradient. The two are one with NT and differ at a moment of motion by ∂_tβ (CA-2).

**Stronger than carried:**
- "the conflict stands with A3.3 with A3.1, an axiom, in place of H-P1" (5.2 (b)), with the same in §0 item 5 and §7's narrowing (1). What is carried is A3.3 in the session's reading A3.3∞ (K-4, K-12, K-24).
- Q13's label "DEFINITION in my reading". The axiom is DEFINITION; the reading is UNTRACED (K-22, and K-14, K-30 for the premises of 5.2 and §6).
- (b)'s "cannot both hold". It is carried on the holding reading only (K-12).

**Weaker than carried:**
- (d). With NT, Reading B meets no reading of A3.3 at infinite distance that asks anything. Read for each observer, A3.3 with NT holds for no ζ, Reading B or not (K-13).
- (c)'s member is one point, not a line, when A3.3 is read for each observer (K-4, K-11, K-17).

### 5.2 "Law (T) at every moment"

**Stronger than carried.** "At every moment" (§0 item 4, §4). What a moving part sets is taken as a function of its present place and velocity, carried with it. CA-5 shows this needs no AT-ONCE-STATE only at moments at which the moving part has moved uniformly for the light time across the region. At the moments just after a change of the Collapse's kind it rests on AT-ONCE-STATE (HYPOTHESIS), which §4 does not name. Corrections K-3, K-10.

**Notation.** In §4, K(V) is LAW_DERIVATION's (C²/4π)K₁(V). The law is stated "in the reading k on which H-P0 is read", so K(V) there is (C²/4π)K_k(V) (K-10).

**Weaker than carried: none found.**
- "Beyond the coefficient of each amount … not on file" is so (the placement, NU-T1; the action at once beyond E_aE_p, NU-AAR-4).
- Under Reading A, "no law (T) at a moment of motion meets A3.4's balance" is at full strength.

### 5.3 Other statements

**Stronger than carried:**
- "His words carry 'determined by', not 'equals'" and "His words say nothing of momentum" (section 3; K-1, K-2, K-6).
- "Together the first two separate every row" (§5.6). The two rows with NT are one member (S). For a body whose speed comes from its binding to another, |v|² is of the order of that other's amount, so ζ|v|²m/r and c₃mQ/r³ are of the order of a product of two amounts. There the clock's and the rods' parts quadratic in the amounts enter too. They are not on file (NU-HPM-3, NU-HPM-4), and whether they separate along from across the velocity is not computed. The observations read ζ and c₃ as stated for a body whose speed is not of the order of another amount, or once that part is known (K-18).

**Weaker than carried: none found.** §0 item 3, §3.2 and the strengthening "the alarm under Reading A needs neither H-P1 nor 'equals'" are at full strength. The "not yet understood" items each name what is missing.

---

## 6. Check 5: labels (audited first), words, the takeaway test

**The premise table (PREMISE_RULE: a check audits it first).**
- Q1 to Q8, Q11, Q12, Q15 to Q17: right.
- Q9, Q10: "HINT … in the session's reading" and "HINT … in the brief's reading". The readings are assistants' restatements, UNTRACED readings of HINT words (K-20, K-21).
- Q13: the axiom is DEFINITION, its reading UNTRACED (K-22).
- Q14: no label. UNTRACED, with the definition of an observer named (K-23).
- §6's list carries the same (K-30).
- Missing: none. The turns used in K-13 are those of GRID-ROUND (Q5).
- No IMPORT is load bearing beyond the two the derivation names (A4 or VAR through MU-1; special relativity at a place, reduced, through R4). No law of general relativity, no expansion in G as a premise, nothing of paper 1, and no entry of `PHYSICS_KNOWN_FALSE.md`.

**Tools** (`GR-Dec 3\project\tools`, each as `python -I -B -X utf8`):
- On the derivation: `check_words.py` 0 in our own sentences, 0 in names, 9 inside the author's quoted words; `check_hedges.py` 0. As §12.1 states.
- On this file: see section 11.

**Words.**
- No word of WORDS.md's lists of words never to write stands in the derivation's own sentences (check_words 0). The corrections quote the author's own words in four places off the lines led by "The author ("; the tool lists his word there under our own sentences, and K-31 says so in §12.1.
- §11 sets four of the session's own phrases in quotation marks in a paragraph addressed to the author (chpm2 (Q1b)). Each reads as ours in its sentence ("We had read that as …", "If it means …"), and the corrected paragraph keeps them.

**The takeaway test (addition A).**
- §8: "the part of a moving body's momentum that its motion across the force does not keep in itself is held by the pattern of clocks and rulers and handed on with a front at the speed of light (Einstein's printed (8) and (8a) …). Ours rejects it." A reader concludes that the textbooks keep the momentum balance by holding momentum in something that is not a body, that ours does not, and that the burden is on that premise. The differences list says the same ("keep the balance of momentum by holding momentum between the bodies in something that is not a body; Einstein's printed entry of 25 November 1915, his (8) and (8a), is such a term"). It passes. K-25 names HOLD-P as the HYPOTHESIS it is (GR_PROMPT §2: "never to be written as settled").
- No other sentence touches textbook physics.

**The gate.** N = 3, S = 0, W = 0, T = 0, as stated. The number test: the corrections add no number but those the mathematics produces (3/2, 3, 9/2, −2, 1). K-16 removes the one member that stood for a line.

---

## 7. The new findings and their premises

- **F-1 (HPM-3, other readings of A3.3).** On the alarm's premises with P15, at the coefficient of each amount, for every arrangement: the table of section 4.3. Premises: AAR-3's class; A3.3 (DEFINITION) in each named reading (UNTRACED); a still point amount's law of gravity for the readings of each observer (`law_from_point_amount`, the point amount still).
- **F-2 (HPM-3 (d) strengthened).** With NT, no reading of A3.3 at infinite distance that asks anything meets Reading B in any reading of the curvature. Read for each observer on the holding accelerations or the clock gradient, A3.3 with NT holds for no ζ. Premises: as F-1, with NT (HYPOTHESIS).
- **F-3 (HPM-4 (iii) completed).** The linear terms joining the time and a place allowed by A3.4 with P15, SCALE and turns are exactly b1 + b′n⊗n + b″[n×].
- **F-4 (HPM-1's proof).** The still arrangement fixes φ near zero amount, for every φ.

No finding is put against the author's words. F-1 and F-2 are statements on readings of A3.3 at a moment of motion, each named. Where a reading conflicts with A3.4's balance, the conflict is reported as that reading against the premises of A3.4's balance (HOLD-P a HYPOTHESIS, SCALE a HYPOTHESIS, MU-1's routes an IMPORT), so it decides nothing against the axiom (PREMISE_RULE item 8).

---

## 8. Strengthenings and narrowings, named

**Strengthened:**
1. HPM-3 (d): with NT, Reading B meets no reading of A3.3 at infinite distance that asks anything (four readings, not one). Read for each observer, A3.3 with NT holds for no ζ without Reading B.
2. HPM-3 (c): read for each observer, the member is the one point ζ = 0, b = −2, b′ = 1.
3. HPM-4 (iii): the three constants b, b′, b″ are the whole linear class.
4. HPM-4: the space–space part is zero on no ζ of CA-4's whole line; the degree-four step covers every D, parity-odd ones included.
5. HPM-1: true for every φ, by a proof that uses no equality of the amounts beyond the coefficient.

**Narrowed:**
1. HPM-3 (b) and "an axiom in place of H-P1": carried on A3.3∞, the session's reading of A3.3 on the holding accelerations; on the clock gradient's totals, Reading B on the holding accelerations meets A3.3.
2. "Law (T) at every moment" under Reading B: at every moment with AT-ONCE-STATE (HYPOTHESIS); without it, at the moments at which each moving part has moved uniformly for the light time across the region.
3. "His words carry 'determined by', not 'equals'" and "say nothing of momentum": carried of msg_534, msg_641, msg_1214; msg_1190 and msg_1506 speak of moving content and momentum, and msg_1506 has "Mass is the amount of curvature of m3,1.".
4. §5.6: the observations read ζ and c₃ as stated for a body whose speed is not of the order of another amount; for a bound body the parts quadratic in the amounts enter at the same order and are not on file.
5. Labels: Readings A and B, A3.3∞ and the every-observer reading are UNTRACED readings.

Nothing else is weakened, and nothing is left out.

---

## 9. For the author, in plain words

You wrote that "the curvature is determined by the potential energy's rest-energy equivalent", that "we can represent the gravitational curvature in a gausian surface by a point mass", and later, "Mass is the amount of curvature of m3,1." When nothing moves, these say one thing, and our law of gravity follows from them. When parts move, balancing momentum at once, with only bodies holding it, makes the curvature round a moving part larger than round a still part with the same amount of energy, by its momentum times its velocity. So your words can be read in two ways at a moment when parts move. In the first, the curvature inside a surface depends on the amount of energy inside and on nothing else. Then a moving part and a still part with the same amount would have to give the same curvature, and the momentum balance says they do not, whatever form the dependence takes. In the second, the curvature depends on everything inside, its motion included. Then empty places have no curvature, the momentum balance holds, and the curvature total of a region is its amount of energy plus, for each moving part, its momentum times its velocity; "Mass is the amount of curvature" then holds wherever everything is still. The question is only what your words mean when parts move: does "determined by" mean by the amount of energy alone, or by everything inside, motion included?

---

## 10. Corrections

Each "Old:" text occurs exactly once in the derivation at its turn, applied in order (chpm3).

**K-1** (§0 item 1: msg_534's object; msg_1506)

Old:
```text
1. **His words carry "determined by", not "equals".** msg_534 and msg_641 say the content of a Gaussian surface, and anything, can be represented by one point amount;
```
New:
```text
1. **msg_534, msg_641 and msg_1214 carry "determined by", not "equals".** msg_534 says the gravitational curvature in a Gaussian surface can be represented by a point amount, and msg_641 that anything can be represented by a point amount;
```

**K-2** (§0 item 1, its end: his later words)

Old:
```text
None of the three says "equals", "4π(G/C⁴)", "the complete amount", "region", "at every moment" or "time–time".
```
New:
```text
None of the three says "equals", "4π(G/C⁴)", "the complete amount", "region", "at every moment" or "time–time". His later words (msg_1506, 7 December) say "Mass is the amount of curvature of m3,1." and "We've said that the total energy has to show up in curvature."; the first, read as written, is an identity between the amount and the amount of curvature, with no region, no moment of motion, no 4π(G/C⁴) and no time–time part, and it is read at a moment of motion under each reading below (section 1).
```

**K-3** (§0 item 4: at every moment)

Old:
```text
the total of a still point amount of amount Σ(E_a + p_a·ẋ_a). H-P1, the session's "equals", is what gives way.
```
New:
```text
the total of a still point amount of amount Σ(E_a + p_a·ẋ_a) (at every moment with AT-ONCE-STATE, HYPOTHESIS; without it, at every moment at which each moving part has moved uniformly for the light time across the region: section 4). H-P1, the session's "equals", is what gives way.
```

**K-4** (§0 item 5 (ii): A3.3∞ is a reading)

Old:
```text
(they read 𝓜 + Σp·ẋ/C²: the alarm again, with an axiom in place of H-P1); Reading B read on R_tt, or on the clock curvature, meets it exactly when **ζ = 0 and b − b′ = −3**, and on that member both hold at once.
```
New:
```text
(they read 𝓜 + Σp·ẋ/C²: the alarm again, with A3.3 in that reading, A3.3∞, in place of H-P1); Reading B read on R_tt, or on the clock curvature, meets it exactly when **ζ = 0 and b − b′ = −3**, and on that member both hold at once. A3.3∞ is the session's reading of the axiom at a moment of motion: read for each observer at infinite distance with a still point amount's law of gravity, the member narrows to ζ = 0, b = −2, b′ = 1; read on the clock gradient's totals, it is ζ = 3/2, b − b′ = 3; with NT, no reading that asks anything meets Reading B (5.2).
```

**K-5** (§0 item 6: not yet understood)

Old:
```text
within Reading B, whether the time of the sum carries a term joining the time and a place (b − b′ = −3 keeps A3.3 at infinite distance; NT does not);
```
New:
```text
within Reading B, whether the time of the sum carries a term joining the time and a place (b − b′ = −3 keeps A3.3∞; NT keeps no reading of A3.3 at infinite distance that asks anything); which law of gravity an observer writes at a moment of motion, and so what A3.3 asks there (NU-HPM-6);
```

**K-6** (§1: momentum and moving content in his words)

Old:
```text
The brief's phrase "determined by what is inside" is also a restatement. His words say nothing of momentum or of moving content; the question is what "determined by" takes as its argument when the content moves. Neither reading below is chosen.
```
New:
```text
The brief's phrase "determined by what is inside" is also a restatement. msg_534, msg_641 and msg_1214 say nothing of momentum or of moving content. His other words above do speak of them: msg_1190's thought experiment is content in motion ("objects falling inwards"; "The kinetic energy has a mass, and the curvature needs to cancel the mass."), and msg_1506 names momentum among what rest energy is ("It's charge, momentum.") and says "Mass is the amount of curvature of m3,1.". None of them says how the curvature total of a region depends on the momenta of the parts inside it. The question is what "determined by" takes as its argument when the content moves, and what "is the amount of curvature" (msg_1506) says at such a moment. Neither reading below is chosen.
```

**K-7** (§3.1: Reading B on still content)

Old:
```text
On still content every momentum is zero and Reading B is Reading A on that class.
```
New:
```text
On still content every momentum is zero, and Reading B is Reading A on that class: a function of the parts' amounts that depends neither on how they are spread nor on how the content is divided into point amounts (the division changes at every step of the integral: msg_1244, msg_1560) depends on still content only through their sum, every potential energy entered once, 𝓜_inside (any two divisions of still contents with the same sum are joined by splitting and joining parts).
```

**K-8** (HPM-1, proof step 2: no equality of the amounts beyond the coefficient)

Old:
```text
Scale every amount by ε > 0: the two totals differ by ε times a nonzero number plus terms with ε² (SMOOTH), so φ(ε𝓜) cannot equal both for every ε in an interval (0, ε₀). ∎
```
New:
```text
Scale every amount by ε > 0 in each arrangement. The two amounts 𝓜_inside(V) agree at the coefficient of the amounts; beyond it each part's amount carries the clock rate at its place, which the moving part changes (AAR-3), and the placement of each pair's potential energy is not yet understood (NU-HPM-3), so their equality at a finite ε is not carried, and the argument does not use it. Along the still arrangement, 𝓜_s(ε) := 𝓜_inside(V) and K_s(ε) := K_k(V) have derivatives in ε at 0 (SMOOTH) and 𝓜_s′(0) = Σ_{a∈V}E_a > 0, so 𝓜_s is invertible near 0 and Reading A fixes φ(y) = K_s(𝓜_s⁻¹(y)) for every y in some (0, y₀), with φ(0) = 0 (step 1): φ is differentiable at 0 with φ′(0) = 4π(G/C⁴). Along the moving arrangement 𝓜_m′(0) = Σ_{a∈V}E_a as well, so Reading A gives K_m′(0) = φ′(0)𝓜_m′(0) = 4π(G/C⁴)Σ_{a∈V}E_a, while section 2 gives K_m′(0) = 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a). They differ by 4π(G/C⁴)Σ_{a∈V}E_a|v_a|² ≠ 0. No φ exists, of any regularity: the still arrangement fixes it near zero amount, and the moving one contradicts it. ∎
```

**K-9** (HPM-2, proof (iv))

Old:
```text
there Ψ is a function of 𝓜_inside alone.
```
New:
```text
there Ψ is a function of 𝓜_inside alone (section 3.1, its last paragraph: Ψ depends neither on the spread nor on the division into point amounts).
```

**K-10** (§4: the reading k, AT-ONCE-STATE, A3.3∞)

Old:
```text
with p_a = E_aẋ_a/C² (MU-1) and v_a on the grid of the sum; on still content, law (T) as proved, at every order. With A3.3 kept at infinite distance (HPM-3) this holds on R_tt and on the clock curvature together,
```
New:
```text
with p_a = E_aẋ_a/C² (MU-1) and v_a on the grid of the sum, and K(V) read in reading k as (C²/4π)K_k(V); on still content, law (T) as proved, at every order. "At every moment" is at every moment with AT-ONCE-STATE (HYPOTHESIS); without it, at every moment at which each moving part has moved uniformly for the light time across the region (CA-5), which leaves out the moments just after a change of the Collapse's kind. With A3.3∞ kept (HPM-3; A3.3 read on the holding accelerations' totals at infinite distance) this holds on R_tt and on the clock curvature together,
```

**K-11** (§5.2, the reading A3.3∞)

Old:
```text
(A3.3∞; the reading is mine, and it is LAW_DERIVATION's premise 1 and totals form restricted to those surfaces).
```
New:
```text
(A3.3∞; the reading is mine, and it is LAW_DERIVATION's premise 1 and totals form restricted to those surfaces). It is a reading, not the axiom's text: A3.3 names each observer and its law of gravity, and does not say which law of gravity an observer writes at a moment of motion, nor that the holding accelerations added over a closed surface are that law. LAW_DERIVATION's premise table records that A3.3's form for every closed surface is the author's to write on the page (its P3, D7), and its own closed-surface form (its section 6, with ∮⟨∇_h f, ν⟩_h dA_h) reads the clock gradient, which differs from the holding accelerations at a moment of motion by ∂_tβ. Read on the clock gradient's totals at infinite distance (c₁ = 3), or for each observer at infinite distance with a still point amount's law of gravity (each direction: 1 − ζ − b′ = 0 and ζ + b + 2b′ = 0, from r²a·n = m[1 + (1 − ζ − b′)|v|² + (ζ + b + 2b′)(n·v)²]), A3.3 gives other members (CHECK-HP-MOTION, section 4.3); read with the law of gravity of a moving point amount as AAR-3 gives it, it holds at the coefficient of the amount for every member and asks nothing.
```

**K-12** (§5.2 (b): which reading carries it)

Old:
```text
So in the totals form, the conflict stands with A3.3 with A3.1, an axiom, in place of H-P1.
```
New:
```text
So in the totals form read on the holding accelerations, the conflict stands with A3.3∞, the session's reading of A3.3 (an axiom) at a moment of motion, in place of H-P1. Read on the clock gradient's totals instead, A3.3 at infinite distance and Reading B on the holding accelerations both hold, on ζ = 3/2, b − b′ = 3 (P15) (CHECK-HP-MOTION chpm1 (C4)).
```

**K-13** (§5.2 (d): strengthened)

Old:
```text
- (d) With NT, Reading B in every reading and A3.3∞ cannot both hold (with NT c₂ = 2ζ, and Reading B gives ζ = 0 on ρ₁ and ρ₂, ζ = 3/4 on ρ₃, so c₂ is 0 or 3/2, never 3).
```
New:
```text
- (d) With NT, Reading B in every reading and A3.3∞ cannot both hold (with NT c₂ = 2ζ, and Reading B gives ζ = 0 on ρ₁ and ρ₂, ζ = 3/4 on ρ₃, so c₂ is 0 or 3/2, never 3). The same holds in each reading of A3.3 at infinite distance that asks anything: the totals of the holding accelerations or of the clock gradient over closed surfaces there, and the reading of each observer there, on either, with a still point amount's law of gravity. Read for each observer, A3.3 with NT holds for no ζ, Reading B or not: the observer on a platform at infinite distance along a moving part's velocity reads m(1 + |v|²) for every ζ (AAR-3: Φ = 1 + |v|² along v) (CHECK-HP-MOTION chpm1 (C4)).
```

**K-14** (§5.2, its premises)

Old:
```text
A3.3 read at infinite distance at a moment of motion as above;
```
New:
```text
A3.3 read at infinite distance at a moment of motion as above (A3.3∞, an UNTRACED reading; the other readings: CHECK-HP-MOTION section 4.3);
```

**K-15** (HPM-4 (iii): the whole linear class)

Old:
```text
and the term joining the time and a place is linear in v, because A3.4 with P15 needs the two entries of each pair, f(z, v)·w and f(−z, w)·v, to be one function, and the first is linear in w and the second in v (hpm2 (E4)).
```
New:
```text
and the term joining the time and a place is linear in v, because A3.4 with P15 needs the two entries of each pair, f(z, v)·w and f(−z, w)·v, to be one function (their difference has zero gradient and vanishes at infinite distance), and the first is linear in w and the second in v (hpm2 (E4)). So f(z, v) = M(z)v with M(−z) = M(z)ᵀ; with SCALE, M = (m/r)N(n), and a turn of the whole arrangement maps its account to the turned account (the grid of the sum is fixed up to affine maps, and turns keep A's grid), so N(Rn) = RN(n)Rᵀ for every turn R, which leaves exactly N = b1 + b′n⊗n + b″[n×] with constants b, b′, b″, each meeting N(−n) = N(n)ᵀ (CHECK-HP-MOTION chpm1 (C6)): the three constants of AAR-3 (iii) are the whole linear class. Every D enters at degree four through ½(v·∇)²(m D/r), parity-odd members such as d₇(n·v)[(v × n)⊗n + n⊗(v × n)] included (chpm1 (C5)).
```

**K-16** (§5.3: the line, not one member)

Old:
```text
(hpm1 (H4) shows it on ζ = 0, b = −7/2, b′ = −1/2)
```
New:
```text
(for every ζ on that line, by (ii); CHECK-HP-MOTION chpm1 (C5) solves the line and finds no ζ)
```

**K-17** (§5.6: two rows for the other readings of A3.3)

Old:
```text
| totals = amount on every ball about each part, ρ₁ and ρ₂ | c₁ = c₂ = 3 | 3/2 | 0 | allowed | 3/2 | 3/2 + 3b′ | 3 |
```
New:
```text
| totals = amount on every ball about each part, ρ₁ and ρ₂ | c₁ = c₂ = 3 | 3/2 | 0 | allowed | 3/2 | 3/2 + 3b′ | 3 |
| Reading B on ρ₃ or ρ₁, with A3.3 read for each observer at infinite distance (a still point amount's law, the holding accelerations) | c₃ = c₁ = 0, 1 − ζ − b′ = 0, ζ + b + 2b′ = 0 | 0 | −3 (b = −2, b′ = 1) | no | 0 | 0 | 0 |
| Reading B on ρ₃ or ρ₂, with A3.3 read on the clock gradient's totals at infinite distance | c₃ = c₂ = 0, c₁ = 3 | 3/2 | 3 | no | 3/2 | 9/2 + 3b′ | 0 |
```

**K-18** (§5.6, its last line: one member; bound bodies)

Old:
```text
Together the first two separate every row.
```
New:
```text
Together the first two separate every member, up to b′ on the line of A3.3∞, which the still test body reads (3b′ − 3); the rows on ρ₁ and ρ₂ with NT are one member, S. For a body whose speed comes from its binding to another (|v|² of the order of that other's amount, as on every orbit), ζ|v|²m/r and c₃m Q/r³ are of the order of the product of the two amounts, where the clock's and the rods' parts quadratic in the amounts enter too; those parts are not on file (NU-HPM-3, NU-HPM-4), and whether they separate along from across the velocity at that order is not computed. The observations read ζ and c₃ as stated for a body whose speed is not of the order of another amount, or once those parts are known.
```

**K-19** (§6: NU-HPM-6)

Old:
```text
- **NU-HPM-5. What replaces H-P0 for an observer in motion.** H-P0 read by every observer holds for no member of AAR-3's class (HPM-4); what each observer in motion reads as its own curvature in empty regions near a moving part, and what of the author's words speaks to it, is not on file.
```
New:
```text
- **NU-HPM-5. What replaces H-P0 for an observer in motion.** H-P0 read by every observer holds for no member of AAR-3's class (HPM-4); what each observer in motion reads as its own curvature in empty regions near a moving part, and what of the author's words speaks to it, is not on file.
- **NU-HPM-6. Which law of gravity an observer writes at a moment of motion, and so what A3.3 asks there.** With Reading B on R_tt: the totals of the holding accelerations over closed surfaces at infinite distance (A3.3∞) give ζ = 0, b − b′ = −3; the totals of the clock gradient give ζ = 3/2, b − b′ = 3; each observer at infinite distance with a still point amount's law gives ζ = 0, b = −2, b′ = 1 on the holding accelerations and no member on the clock gradient; the law of a moving point amount as AAR-3 gives it holds the amount m at the coefficient for every member and asks nothing. With NT, no reading that asks anything meets Reading B. LAW_DERIVATION's P3 records that A3.3's form for every closed surface is the author's to write on the page (D7).
```

**K-20** (§7, Q9)

Old:
```text
| Q9 | Reading A: K_k(V) = φ(𝓜_inside(V)), one φ | HINT (msg_534, msg_641, msg_1214) in the session's reading (LAW_DERIVATION Step 3) | HPM-1 |
```
New:
```text
| Q9 | Reading A: K_k(V) = φ(𝓜_inside(V)), one φ | UNTRACED: the session's reading (LAW_DERIVATION Step 3) of HINT msg_534, msg_641, msg_1214 | HPM-1 |
```

**K-21** (§7, Q10)

Old:
```text
| Q10 | Reading B: K_k(V) = Ψ(the content of V, its motion included) | HINT (the same messages) in the brief's reading | HPM-2, HPM-3 |
```
New:
```text
| Q10 | Reading B: K_k(V) = Ψ(the content of V, its motion included; not its spread, nor its division into point amounts) | UNTRACED: the brief's reading of the same HINT messages | HPM-2, HPM-3 |
```

**K-22** (§7, Q13)

Old:
```text
| Q13 | A3.3∞: A3.3 at infinite distance read through the holding accelerations at a moment of motion | DEFINITION in my reading | HPM-3 |
```
New:
```text
| Q13 | A3.3∞: A3.3 at infinite distance read through the holding accelerations added over closed surfaces, at a moment of motion | A3.3 DEFINITION; the reading UNTRACED (the session's; LAW_DERIVATION P3: A3.3's form for every closed surface is the author's to write, D7); other readings give other members (5.2, NU-HPM-6) | HPM-3 |
```

**K-23** (§7, Q14)

Old:
```text
| Q14 | H-P0 read by every observer | the reading is mine (CA-4) | HPM-4 |
```
New:
```text
| Q14 | H-P0 read by every observer: R(U, U) = 0 in empty regions for every observer of the definition on file (a place p, on a platform or in motion at u, U = γ(1, u); msg_1542, WORDS.md), that is every R_μν = 0 there | UNTRACED: the reading is mine (CA-4) | HPM-4 |
```

**K-24** (§7, narrowing (1))

Old:
```text
so in the totals form the conflict stands with an axiom in place of H-P1;
```
New:
```text
so in the totals form read on the holding accelerations the conflict stands with A3.3∞, the session's reading of an axiom at a moment of motion, in place of H-P1 (other readings: 5.2, NU-HPM-6);
```

**K-25** (§8: HOLD-P's label)

Old:
```text
Ours rejects it: every change acts at once and the bodies hold the momentum (A3.4, HOLD-P),
```
New:
```text
Ours rejects it: every change acts at once and the bodies hold the momentum (A3.4; HOLD-P, a HYPOTHESIS, never written as settled),
```

**K-26** (§10, LC-HPM-1's formula)

Old:
```text
With K(s) − K(s′) = 4π(G/C⁴)ΣE_a|v_a|² ≠ 0 at 𝓜(s) = 𝓜(s′), no φ exists.
```
New:
```text
For two families s(ε), s′(ε), ε ≥ 0, with K and 𝓜 differentiable at 0, K = 𝓜 = 0 at ε = 0, (𝓜∘s′)′(0) = (𝓜∘s)′(0) > 0 and (K∘s)′(0) ≠ (K∘s′)′(0) (here by 4π(G/C⁴)ΣE_a|v_a|²), no φ with K = φ∘𝓜 on both families exists: the first family fixes φ near 0 as a differentiable function, and the derivative of the composition on the second contradicts it. Calls: Mathlib's derivatives of an inverse function and of a composition, in one variable.
```

**K-27** (§11: msg_534's words)

Old:
```text
and that the content of a Gaussian surface can be represented as a point.
```
New:
```text
and that "we can represent the gravitational curvature in a gausian surface by a point mass".
```

**K-28** (§11: A3.3's reading)

Old:
```text
your axiom that the observers at infinite distance read the whole amount through the force they feel.
```
New:
```text
your axiom that each observer's law of gravity holds the amount as that observer reads it, read here as: the forces felt by the observers on platforms at infinite distance, added over a closed surface round everything, give the whole amount.
```

**K-29** (§11: his later words)

Old:
```text
Which reading you meant is yours to say.
```
New:
```text
Your later words, "Mass is the amount of curvature of m3,1.", read as written, fit the first reading, the amount alone, and the second reading only where everything is still; "It's charge, momentum." names momentum among what rest energy is. Which reading you meant is yours to say.
```

**K-30** (§6, the premises of what stops: the labels of the readings)

Old:
```text
Readings A and B (HINT, msg_534, msg_641, msg_1214, in the session's and the brief's readings); the curvature (msg_1223, HINT); A3.3∞ (A3.3 in my reading at a moment of motion);
```
New:
```text
Readings A and B (UNTRACED: the session's and the brief's readings of HINT msg_534, msg_641, msg_1214); the curvature (msg_1223, HINT); A3.3∞ (A3.3, DEFINITION, in my reading at a moment of motion, UNTRACED; other readings: NU-HPM-6);
```

**K-31** (§12.1: the words tally after these corrections)

Old:
```text
- `check_words.py`: 0 in our own sentences; 0 in names; 9 inside the author's quoted words (lines led by "The author (").
```
New:
```text
- `check_words.py`: 0 in our own sentences; 0 in names; 9 inside the author's quoted words (lines led by "The author ("). After the corrections of CHECK-HP-MOTION: 6 more, each the author's own word inside his quoted words on a line not led by "The author (" (section 0 item 1: msg_1506; section 1: msg_1190 twice, msg_1506; section 11: msg_534, msg_1506); the tool lists them under our own sentences, and none is in our own words.
```

---

## 11. The tools on this file; files; tokens

**Tools on this file** (`GR-Dec 3\project\tools`, each as `python -I -B -X utf8`):
- `check_words.py`: 17 listed under our own sentences, 0 in names. Each of the 17 is the author's own word "mass" inside his quoted words (msg_534, msg_1190, msg_1506) on a line not led by "The author ("; none is in our own words.
- `check_hedges.py`: 0.
- On the derivation as corrected (the scratchpad copy written by chpm3): `check_words.py` 6 listed under our own sentences, each his word inside his quoted words (K-31), 9 on the lines led by "The author ("; `check_hedges.py` 0.
- One working note: the count in `chpm3_old_texts.py` was changed from 30 to 31 with `sed`, not with Edit (a change of one number, no backslash). The file was read back as it stands.

**Files.** In `TR\docs\object-geometry\reviews\`:
- `CHECK-HP-MOTION.md` (this file);
- `CHECK-HP-MOTION_STATE.md` (the state file kept for the pause, msg_1593);
- `CHECK-HP-MOTION_work\chpm1_curvature.py` and its output (40 of 40 True);
- `CHECK-HP-MOTION_work\chpm2_quotes.py` and its output (11 of 11 True);
- `CHECK-HP-MOTION_work\chpm3_old_texts.py` and its output (31 of 31 Old texts found exactly once at their turn).

No other file was changed. The derivation and its scripts were read, not run (running hpm1 to hpm3 rewrites their outputs).

**Tokens.** Not known exactly; estimated about 0.25 million (about 0.15 million read: the instruction files, WORDS, the derivation, AAR, CA sections 1 to 8, LAW_DERIVATION's sections 6 and 7, the author's messages, the scripts and their outputs; the rest scripts, runs and writing).
