**State: CHECKED AND FIXED (Mon Dec  7 22:31:10 PST 2026, by `date`): checked by CHECK-HP-MOTION (`reviews\CHECK-HP-MOTION.md`; chpm1 40/40, chpm2 11/11, chpm3 31/31); its 31 corrections applied in its words by `tools\apply_old_new_blocks.py`; before the fix: `DERIVE-HP-MOTION.before_fix.md`. Verdicts: the author's words AGREE AFTER CORRECTIONS (msg_534's object is the gravitational curvature in a Gaussian surface; msg_1190 and msg_1506 bear on motion; his later 'Mass is the amount of curvature of m3,1.' (msg_1506) is weighed beside 'determined by'); HPM-1 AGREE AFTER CORRECTION (proof repaired through the still arrangement); HPM-2 AGREE AFTER CORRECTIONS; HPM-3 AGREE on its own reading, AFTER CORRECTIONS, (d) STRENGTHENED (A3.3 at infinite distance is the session's reading, not the axiom's text; NU-HPM-6 added: whether A3.3 constrains anything at a moment of motion depends on which law of gravity is read); HPM-4 AGREE, STRENGTHENED (every D; nonzero space-space curvature on the whole CA-4 line; with msg_1542's every observer, H-P0 holds for no member); law (T) at every moment needs AT-ONCE-STATE just after a change of the Collapse's kind. The first state line: State: DONE, UNCHECKED (Mon Dec  7 22:04:57 PST 2026, by `date`; the first `date` of this run, 21:50:23 PST, was read after the files and before the scripts; written from 21:59:54 PST)**

# `DERIVE-HP-MOTION`: the author's "determined by", read exactly, at a moment when parts move

Brief: `theory_repo\plan\DERIVE-HP-MOTION_BRIEF.md` (T1, a derivation; Claude alone: no sub-agent, no Codex). Read first: `PHYSICS_RULES.md` (instructions 7 to 14), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_FRAMING.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` with its additions A to E, `WATERING_EXAMPLES.md`, `PHYSICS_KNOWN_FALSE.md`, `GR-Dec 3\project\WORDS.md`. Then `DERIVE-ACTION-AT-ONCE-RULERS.md` (CHECKED AND FIXED; cited AAR) and its check `reviews\CHECK-ACTION-AT-ONCE-RULERS.md` (cited CA), with `caar2_alarm.py`; `doc6\derive\LAW_DERIVATION.md` sections 0 to 2 and every line that cites msg_534, msg_641 or msg_1214. The author's messages were found with `git grep --no-index` in `GR-Dec 3\chris_words\` and `design-engine-round-loop\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`.

Paper 1 is not used. Nothing is set beside Einstein's equations (msg_1190); the premise of general relativity this touches is named once, in section 8. No step names a special place: every step holds at every place where the clock rate is positive.

Labels: DEFINITION (the axioms), DERIVED, OBSERVED, HINT, IMPORT, UNTRACED, HYPOTHESIS, mathematics. Scripts are cited as hpm1 (H3); they carry nothing.

**Notation (as AAR and CA).** Parts a, p; E_a the amount of energy of part a in A's units; m_a = GE_a/C⁴; v_a = ẋ_a/C on the grid of the sum, in the time of the sum (MU-3); p_a = E_aẋ_a/C², MU-1's momentum at the coefficient of the amount (there f = 1 and the rods are flat), so p_a·ẋ_a = E_a|v_a|². What a moving part sets at once, at the order of its amount (AAR-3): ln f = −(m/r)Φ, Φ = 1 + α|v|² + β_Φ(n·v)², with A3.4's balance at the coefficient of E_aE_p giving α = 1 − ζ, β_Φ = ζ; rods (m/r)(H₀ + D), H₀ = 2[(1 − ζ)1 + ζ n⊗n]; a term joining the time and a place (m/r)(b v + b′(n·v)n + b″ v × n); NT: b = b′ = b″ = 0. Three readings of the time–time curvature at a moment (CA-2): ρ₁ = ΔF (the clock curvature, LAW_DERIVATION's Σₙ Cₙ), ρ₂ = div a, a = ∇F + ∂_tβ (the holding accelerations of the observers on platforms; law (T)'s totals form), ρ₃ = R_tt (the curvature on M3,1, msg_1223). K_k(V) := ∫_V ρ_k dV at the coefficient of the amounts (a length; one still part gives 4πm; LAW_DERIVATION's K(V) is (C²/4π)K₁(V), so 4πm reads G𝓜). Q := 3(n·v)² − |v|².

---

## 0. The answer in short

1. **msg_534, msg_641 and msg_1214 carry "determined by", not "equals".** msg_534 says the gravitational curvature in a Gaussian surface can be represented by a point amount, and msg_641 that anything can be represented by a point amount; msg_1214 says "the curvature is determined by the potential energy's rest-energy equivalent". None of the three says "equals", "4π(G/C⁴)", "the complete amount", "region", "at every moment" or "time–time". His later words (msg_1506, 7 December) say "Mass is the amount of curvature of m3,1." and "We've said that the total energy has to show up in curvature."; the first, read as written, is an identity between the amount and the amount of curvature, with no region, no moment of motion, no 4π(G/C⁴) and no time–time part, and it is read at a moment of motion under each reading below (section 1). The session's H-P (LAW_DERIVATION Step 3) added that the curvature total of every region is one function φ of one number, the complete amount inside; "equals 4π(G/C⁴) times the amount" is then DERIVED on still content (Cauchy and D12) and carried to every moment (STUB-AT-ONCE).
2. **"Determined by" admits two readings, and they part exactly at a moment of motion.** Reading A: the total is a function of the amount inside alone. Reading B: the total is a function of what is inside, its motion included (the amounts and momenta of the parts inside). On content in which every part is still the two are one, and law (T) follows as LAW_DERIVATION derives it.
3. **Reading A does not remove the conflict, for every function φ, linear or not (HPM-1).** Reading A gives H-P0 by additivity; with H-P0 and A3.4's balance the total of a region holding a moving part is 4π(G/C⁴)Σ(E_a + p_a·ẋ_a), and the arrangement with the same amounts at the same places, every part still, gives that region 4π(G/C⁴)ΣE_a: the same amount, different totals. So under Reading A the conflict needs neither H-P1 nor "equals": it is Reading A against A3.4's balance, in each of the three readings of the curvature.
4. **Reading B removes the three-way conflict exactly (HPM-2).** It gives H-P0 by additivity; A3.4's balance holds for every ζ, b, b′, b″ (AAR-4 (b)); law (T) on the still class follows as before; and **law (T) at every moment becomes, at the coefficient of each amount and for every region: K(V) = G[𝓜_inside(V) + Σ_{a∈V} p_a·ẋ_a/C²]**, the total of a still point amount of amount Σ(E_a + p_a·ẋ_a) (at every moment with AT-ONCE-STATE, HYPOTHESIS; without it, at every moment at which each moving part has moved uniformly for the light time across the region: section 4). H-P1, the session's "equals", is what gives way.
5. **The tests (HPM-3, HPM-4).** (i) R4: passed in every reading (R4's class is still). (ii) A3.3 with A3.1 at infinite distance (the observers on platforms there read 𝓜 through their law of gravity): Reading B read on the holding accelerations fails it (they read 𝓜 + Σp·ẋ/C²: the alarm again, with A3.3 in that reading, A3.3∞, in place of H-P1); Reading B read on R_tt, or on the clock curvature, meets it exactly when **ζ = 0 and b − b′ = −3**, and on that member both hold at once. A3.3∞ is the session's reading of the axiom at a moment of motion: read for each observer at infinite distance with a still point amount's law of gravity, the member narrows to ζ = 0, b = −2, b′ = 1; read on the clock gradient's totals, it is ζ = 3/2, b − b′ = 3; with NT, no reading that asks anything meets Reading B (5.2). That member needs a term joining the time and a place (NT excluded; P15, UNTRACED), and its holding accelerations near a moving part differ from C²∇ln f by ∂_tβ. (iii) Every observer: H-P0 read by every observer (all of R_μν zero in empty regions) holds for no ζ, b, b′, b″, D: the space–space curvature at degree four in v forces D = 0, and then at degree two it is not zero (new; CA-4's member, b + b′ = −4, b″ = 0 with b − b′ = 4ζ − 3, clears R_ti and R_tt but not the space–space part). (iv) The conservation cycle separates no reading: what it tests is where a pair's potential energy's rest-energy equivalent sits (msg_1214), under both. (v) ζ: Reading B gives ζ = 0 on the clock curvature or the holding accelerations with NT, ζ = 3/4 on R_tt with NT, ζ = 0 with b − b′ = −3 with A3.3 kept; the totals equal to the amount on every ball about each part give ζ = 3/2. The clock rate near a moving body, along minus across its velocity (ζ|v|² of its amount), and a cloud of free test bodies (R_tt away from it: 0, 3 or −3 times m Q/r³) decide.
6. **Not yet understood:** which reading of "determined by" holds (his to say; the mathematics gives what each implies, above); within Reading B, whether the time of the sum carries a term joining the time and a place (b − b′ = −3 keeps A3.3∞; NT keeps no reading of A3.3 at infinite distance that asks anything); which law of gravity an observer writes at a moment of motion, and so what A3.3 asks there (NU-HPM-6); where a potential energy's rest-energy equivalent sits.

---

## 1. The author's words, exactly, and what the session added

Each quoted word for word from the archives (hpm3, 13 of 13 found).

- The author (24 November 2026, msg_534): "In our model, we can represent the gravitational curvature in a gausian surface by a point mass."
- The author (25 November 2026, msg_641): "We can take anything, and represent it with a point mass. We can also find the mass equivalent of potential energy and represent that potential energy as a point mass." And: "Let's make sure we've solved the general case."
- The author (3 December 2026, msg_1214), answering the session's line "Where a potential energy's rest-energy equivalent sits (the alarm).": "For now, we don't know how the universe encodes the rest energy." And: "we just know that the curvature is determined by the potential energy's rest-energy equivalent." And: "The full proof will require several hundred pages and additional physics."

Found beside them by the same search (they cite msg_1214, or LAW_DERIVATION cites them for H-P's form in time and for the curvature):
- The author (3 December 2026, msg_1190): "I would use the thought experiment of the time invariance of the force between two gaussian surfaces for both a infinitely shell mass of objects falling inwards, and charged particles expending outwards." And: "The kinetic energy has a mass, and the curvature needs to cancel the mass." And: "Don't even compare. If you do that, you might drift."
- The author (3 December 2026, msg_1223): "It's just the mathematical definition of curvature on m3,1."
- The author (7 December 2026, msg_1506; his later words): "What is rest energy? It's charge, momentum. Mass is kind of the ability to curve space." And: "Mass is the amount of curvature of m3,1." And: "We've said that the total energy has to show up in curvature."

**What his words carry (HINT).** His word for the amount of energy is written below as the amount, and his point as a point amount, as LAW_DERIVATION and RULERS_BY_POINT_AMOUNTS write them. (a) The curvature in a Gaussian surface can be represented by one point amount (msg_534). (b) Anything can be represented by a point amount; a potential energy has an equivalent amount, also represented by a point amount (msg_641). (c) The curvature is determined by the potential energy's rest-energy equivalent; how the rest energy is encoded is not known (msg_1214). (d) The curvature is the mathematical definition on M3,1 (msg_1223). (e) On the energy of motion and on the total energy: msg_1190 and msg_1506, quoted above.

**What the session added (UNTRACED as his; each is LAW_DERIVATION Step 3's reading, "the reading written here is mine").**
1. "A region V", for his Gaussian surface.
2. The argument of "determined by": the complete amount inside, one number. msg_1214's object is "the potential energy's rest-energy equivalent", and msg_641's is "anything".
3. One function φ for every region of every arrangement (carried in its general form after msg_1245).
4. "Equals": linearity (Cauchy) and the constant G (D12) are DERIVED from items 2 and 3 on still content; "4π(G/C⁴) times the amount" is that result.
5. "At every moment" (STUB-AT-ONCE, with msg_1190 for the form in time: K(V) the same at every moment when V's content is closed).
6. The time–time part (Σₙ Cₙ), for "curvature".
7. The split into H-P0 and H-P1 at a moment of motion (AAR-6).

The brief's phrase "determined by what is inside" is also a restatement. msg_534, msg_641 and msg_1214 say nothing of momentum or of moving content. His other words above do speak of them: msg_1190's thought experiment is content in motion ("objects falling inwards"; "The kinetic energy has a mass, and the curvature needs to cancel the mass."), and msg_1506 names momentum among what rest energy is ("It's charge, momentum.") and says "Mass is the amount of curvature of m3,1.". None of them says how the curvature total of a region depends on the momenta of the parts inside it. The question is what "determined by" takes as its argument when the content moves, and what "is the amount of curvature" (msg_1506) says at such a moment. Neither reading below is chosen.

---

## 2. The conflict, exactly (on file; recomputed in hpm1 (H1), (H2))

At a moment at which part a moves, at the coefficient of its amount, for every ζ, b, b′, b″ (CA-2, AAR-5):
- away from the part, ρ_k = c_k m Q/r³ with c₁ = 2β_Φ, c₂ = 2β_Φ − (b − b′), c₃ = 2β_Φ + 2ζ − 3 − (b − b′) (Φ free; with A3.4's balance β_Φ = ζ: CA's 2ζ, 2ζ − (b − b′), 4ζ − 3 − (b − b′));
- over every ball about the part, K_k = 4πm(1 + (α + β_Φ)|v|²) − (4π/3)c_k m|v|² (hpm1 (H1));
- A3.4's balance gives α + β_Φ = 1 for every ζ.

So with H-P0 read in reading k (c_k = 0), K_k = 4πm(1 + |v|²) = 4π(G/C⁴)(E_a + p_a·ẋ_a), and for every region V of every arrangement (the parts' contributions add at this coefficient; CA-3) K_k(V) = 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a). H-P1 asks 4π(G/C⁴)Σ_{a∈V}E_a. The three statements H-P0, H-P1 and A3.4's balance cannot all hold; any two can; the difference is Σp_a·ẋ_a ≥ 0, zero exactly when every part inside V is still.

---

## 3. His words as written: the two readings, and the three statements

### 3.1 The readings

Both are readings of HINT msg_534, msg_641, msg_1214 at a moment of motion. For each reading k of the time–time curvature:
- **Reading A (the amount alone).** There is one function φ such that K_k(V) = φ(𝓜_inside(V)) for every region of every arrangement at every moment. (LAW_DERIVATION Step 3.)
- **Reading B (what is inside, its motion included).** There is one function Ψ such that K_k(V) = Ψ(the content of V): the amounts of the parts inside and their momenta and velocities on the grid of the sum, every potential energy entered once as in 𝓜_inside; not how they are spread.

On still content every momentum is zero, and Reading B is Reading A on that class: a function of the parts' amounts that depends neither on how they are spread nor on how the content is divided into point amounts (the division changes at every step of the integral: msg_1244, msg_1560) depends on still content only through their sum, every potential energy entered once, 𝓜_inside (any two divisions of still contents with the same sum are joined by splitting and joining parts).

### 3.2 HPM-1: Reading A does not remove the conflict, for every φ (new)

**Statement.** For every function φ (no regularity assumed) and each reading k, Reading A at a moment at which a part moves and A3.4's balance at the coefficient of E_aE_p cannot both hold. So under Reading A, "determined by" in place of "equals" leaves the conflict whole; it narrows it to two statements, Reading A and A3.4's balance.

**Proof.**
1. *Reading A gives H-P0.* K_k is additive over every division of a region (an integral). Divide a region with no amount inside into regions with no amount inside: φ(0) = φ(0) + φ(0), so φ(0) = 0.
2. *The same amount, different totals.* Take every arrangement with a part moving at the moment T, and the arrangement with the same parts, the same places and the same amounts in A's units, every part still (a part's amount is E = fγE₀ in A's units; at the coefficient of the amounts f = 1, and the still part has E₀ = E). Both have the same 𝓜_inside(V) for every region V. With H-P0 (step 1) and A3.4's balance, a region V holding a moving part has K_k(V) = 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a) in the first and 4π(G/C⁴)Σ_{a∈V}E_a in the second (section 2; hpm1 (H2)). They differ by 4π(G/C⁴)Σ_{a∈V}E_a|v_a|² ≠ 0. Scale every amount by ε > 0 in each arrangement. The two amounts 𝓜_inside(V) agree at the coefficient of the amounts; beyond it each part's amount carries the clock rate at its place, which the moving part changes (AAR-3), and the placement of each pair's potential energy is not yet understood (NU-HPM-3), so their equality at a finite ε is not carried, and the argument does not use it. Along the still arrangement, 𝓜_s(ε) := 𝓜_inside(V) and K_s(ε) := K_k(V) have derivatives in ε at 0 (SMOOTH), 𝓜_s′(0) = Σ_{a∈V}E_a > 0, and 𝓜_s is continuous in ε on some [0, δ], δ > 0 (SMOOTH-C, a condition of the class; SMOOTH gives derivatives at 0 only, and without SMOOTH-C the step fails: CHECK-FREEZE-9 section 4). So 𝓜_s takes every value y in some (0, y₀) at some ε_y with 0 < ε_y ≤ 2y/𝓜_s′(0) (the intermediate value theorem; 𝓜_s need not be invertible), and Reading A fixes φ(y) = K_s(ε_y) for every such y, with φ(0) = 0 (step 1): since ε_y → 0 as y → 0, φ(y)/y = K_s(ε_y)/𝓜_s(ε_y) → 4π(G/C⁴), so φ is differentiable at 0 from above with φ′(0) = 4π(G/C⁴). Along the moving arrangement 𝓜_m′(0) = Σ_{a∈V}E_a as well, so Reading A gives K_m′(0) = φ′(0)𝓜_m′(0) = 4π(G/C⁴)Σ_{a∈V}E_a, while section 2 gives K_m′(0) = 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a). They differ by 4π(G/C⁴)Σ_{a∈V}E_a|v_a|² ≠ 0. No φ exists, of any regularity: the still arrangement fixes it near zero amount, and the moving one contradicts it. ∎

**Class:** GENERAL (every arrangement with a part in motion, every region holding one, every φ, every reading k, every ζ, b, b′, b″). **Premises:** the alarm's (CA section 4.7: A3.4, HOLD-P, MU-1, law (L) on its class, the clock step at the moment, R4, GRID-ROUND, SCALE, SMOOTH); SMOOTH-C (along the still arrangement scaled by ε, the amount inside V is continuous in ε near 0; mathematics, a condition of the class: HPM-1's class is every arrangement that meets it, narrowed from SMOOTH alone, told: CHECK-FREEZE-9 section 4); Reading A; mathematics. H-P1, Cauchy and D12 are not used.

### 3.3 HPM-2: Reading B removes the three-way conflict (transitive: CA-3, LAW_DERIVATION Steps 4 to 6, and HPM-1 step 1)

**Statement.** In each reading k:
- (i) Reading B gives H-P0 (HPM-1 step 1 with Ψ(empty content) in place of φ(0)).
- (ii) With A3.4's balance, at the coefficient of each amount, Reading B holds exactly when H-P0 holds, and then K_k(V) = 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a) for every region V of every arrangement: a function of the content (each part's E_a and v_a), so Reading B is met. The line H-P0 puts on the constants: ρ₁: ζ = 0 (b, b′, b″ free); ρ₂: b − b′ = 2ζ; ρ₃: b − b′ = 4ζ − 3 (and tr D = 0 at degree four in v: hpm1 (H1)).
- (iii) A3.4's balance holds on each of these lines, for every ζ, b, b′, b″ (AAR-4 (b)).
- (iv) On still content Reading B is Reading A, and LAW_DERIVATION Steps 4 to 6 give law (T) unchanged at every order: K(V) = G𝓜_inside(V).
- (v) **The point amount** (msg_534, msg_641, under each reading). Under Reading B the total of every region V is that of one still point amount of amount Σ_{a∈V}(E_a + p_a·ẋ_a). It is that of one point amount carrying V's amount E_V = ΣE_a and momentum P_V = Σp_a, moving with velocity C²P_V/E_V, exactly when every part inside V has one velocity: for N parts, with v̄ = ΣE_av_a/E_V, ΣE_a|v_a|² = E_V|v̄|² + ΣE_a|v_a − v̄|² (hpm1 (H5)). Under Reading A the point amount is still, with the amount 𝓜_inside (LAW_DERIVATION D-0), and at a moment of motion HPM-1 applies.

**Proof.** (i) as stated. (ii) Reading B ⟹ H-P0 by (i); H-P0 with A3.4's balance gives the total by CA-3 (called), which depends on the content only through E_a and v_a; the lines are c_k = 0 (section 2). (iii) AAR-4 (b), called. (iv) Steps 4 and 5 use only still content (the half-balls about a place where the density is continuous and not zero, and the ball at infinite distance for D12); there Ψ is a function of 𝓜_inside alone (section 3.1, its last paragraph: Ψ depends neither on the spread nor on the division into point amounts). (v) Expand ΣE_a|v_a − v̄|². ∎

**Class:** GENERAL. **Premises:** HPM-1's, with Reading B in place of Reading A; for (iv) LAW_DERIVATION's (D12, OBSERVED; A3.3, SA-4, DEFINITION).

So the three statements of the alarm become: H-P0 holds; A3.4's balance holds; H-P1 is replaced by the total with Σp_a·ẋ_a. On the readings of his words: under Reading A, his words as written do not remove the conflict; under Reading B they do, and the session's H-P1 is the part that gives way.

---

## 4. Law (T) at every moment

- **Under Reading A:** no law (T) at a moment of motion meets A3.4's balance (HPM-1). Law (T) stands on the still class.
- **Under Reading B:** at the coefficient of each amount, for every region V of every arrangement, in the reading k on which H-P0 is read:

  **K(V) = G[𝓜_inside(V) + Σ_{a∈V} p_a·ẋ_a/C²],** equivalently K_k(V) = 4π(G/C⁴)Σ_{a∈V}E_a(1 + |v_a|²),

  with p_a = E_aẋ_a/C² (MU-1) and v_a on the grid of the sum, and K(V) read in reading k as (C²/4π)K_k(V); on still content, law (T) as proved, at every order. "At every moment" is at every moment with AT-ONCE-STATE (HYPOTHESIS); without it, at every moment at which each moving part has moved uniformly for the light time across the region (CA-5), which leaves out the moments just after a change of the Collapse's kind. With A3.3∞ kept (HPM-3; A3.3 read on the holding accelerations' totals at infinite distance) this holds on R_tt and on the clock curvature together, while the holding accelerations' total over every ball about each part, and through every closed surface at infinite distance, is G𝓜.
- **Beyond the coefficient of each amount at a moment of motion,** law (T) under either reading is not on file: the placement of each pair's potential energy (DERIVE-RULERS-ACROSS RAX-3 (iii); msg_1214) and the action at once beyond the coefficient of E_aE_p (NU-AAR-4) are missing.

---

## 5. The tests, with ζ

### 5.1 R4

R4 is stated for still round amounts. On still content Reading B is Reading A (HPM-2 (iv)), so R4, whose premise 1 is law (T) read on the boundary of still content, stands unchanged under both. R4 holds for every ζ (ζ says only how R4's rods sit on the grid of the sum: area radius minus grid radius (1 − ζ)m; AAR-3 step 2), so it fixes nothing among the members below. R4 for content whose parts move is not on file.

### 5.2 Every observer's reading: A3.3 at infinite distance (HPM-3, new)

A3.3: each observer's law of gravity holds the amount as that observer reads it, f·m = 𝓜 at every moment. At infinite distance f → 1, and the observers on platforms there read 𝓜 through their holding accelerations. At a moment of motion this is read here as: the total of the holding accelerations over every closed surface at infinite distance is 4π(G/C⁴)ΣE_a, that is G𝓜 in LAW_DERIVATION's units, 𝓜 = ΣE_a/C² (A3.3∞; the reading is mine, and it is LAW_DERIVATION's premise 1 and totals form restricted to those surfaces). It is a reading, not the axiom's text: A3.3 names each observer and its law of gravity, and does not say which law of gravity an observer writes at a moment of motion, nor that the holding accelerations added over a closed surface are that law. LAW_DERIVATION's premise table records that A3.3's form for every closed surface is the author's to write on the page (its P3, D7), and its own closed-surface form (its section 6, with ∮⟨∇_h f, ν⟩_h dA_h) reads the clock gradient, which differs from the holding accelerations at a moment of motion by ∂_tβ. Read on the clock gradient's totals at infinite distance (c₁ = 3), or for each observer at infinite distance with a still point amount's law of gravity (each direction: 1 − ζ − b′ = 0 and ζ + b + 2b′ = 0, from r²a·n = m[1 + (1 − ζ − b′)|v|² + (ζ + b + 2b′)(n·v)²]), A3.3 gives other members (CHECK-HP-MOTION, section 4.3); read with the law of gravity of a moving point amount as AAR-3 gives it, it holds at the coefficient of the amount for every member and asks nothing. Since ρ₂'s total over every shell about a part is zero, it is the ρ₂ total over every ball about each part.

**Statement.** On the alarm's premises, at the coefficient of each amount:
- (a) A3.3∞ holds exactly when c₂ = 3, that is b − b′ = 2ζ − 3 (hpm1 (H6)).
- (b) **Reading B read on the holding accelerations and A3.3∞ cannot both hold** (c₂ = 0 against c₂ = 3; hpm1 (H3)). With Reading B on ρ₂ the far observers read 𝓜 + Σp_a·ẋ_a/C². So in the totals form read on the holding accelerations, the conflict stands with A3.3∞, the session's reading of A3.3 (an axiom) at a moment of motion, in place of H-P1. Read on the clock gradient's totals instead, A3.3 at infinite distance and Reading B on the holding accelerations both hold, on ζ = 3/2, b − b′ = 3 (P15) (CHECK-HP-MOTION chpm1 (C4)).
- (c) **Reading B read on R_tt, together with A3.3∞, holds exactly when ζ = 0 and b − b′ = −3**; on that member Reading B also holds on the clock curvature (c₁ = 0), and Reading B on the clock curvature with A3.3∞ gives the same member (hpm1 (H3)). There: R_tt and the clock curvature are zero in every empty region and total 4π(G/C⁴)Σ(E_a + p_a·ẋ_a); the holding accelerations total 4π(G/C⁴)ΣE_a over every ball about each part and at infinite distance, with ρ₂ = 3m Q/r³ in empty regions, zero over every shell about a part.
- (d) With NT, Reading B in every reading and A3.3∞ cannot both hold (with NT c₂ = 2ζ, and Reading B gives ζ = 0 on ρ₁ and ρ₂, ζ = 3/4 on ρ₃, so c₂ is 0 or 3/2, never 3). The same holds in each reading of A3.3 at infinite distance that asks anything: the totals of the holding accelerations or of the clock gradient over closed surfaces there, and the reading of each observer there, on either, with a still point amount's law of gravity. Read for each observer, A3.3 with NT holds for no ζ, Reading B or not: the observer on a platform at infinite distance along a moving part's velocity reads m(1 + |v|²) for every ζ (AAR-3: Φ = 1 + |v|² along v) (CHECK-HP-MOTION chpm1 (C4)).
- (e) The totals equal to the amount on every ball about each part, in the clock reading and the holding reading together, hold exactly when ζ = 3/2 and b = b′ (NT on it); there c₁ = c₂ = c₃ = 3, and no reading has H-P0 (hpm1 (H3)).

**Proof.** (a) Section 2's total with A3.4's balance: 4πm(1 + |v|²(1 − c₂/3)). (b) to (e): solve the linear conditions (hpm1 (H3)). ∎

**Class:** GENERAL over AAR-3's class. **Premises:** the alarm's; A3.3 and A3.1 (DEFINITION), A3.3 read at infinite distance at a moment of motion as above (A3.3∞, an UNTRACED reading; the other readings: CHECK-HP-MOTION section 4.3); for (c) also P15 of AAR (UNTRACED), since b − b′ ≠ 0, and MU-1 extended through P15.

**What the member of (c) costs, in so many words.** It needs a term joining the time and a place (NT excluded), so it rests on P15 (UNTRACED). Its holding acceleration near a moving part is ∇F + ∂_tβ, not C²∇ln f: the clock step read for the holding accelerations holds at a moment of motion only with NT (CA-2), so on this member the clock step at the moment holds in AAR-3 step 7's reading (the rate of the momentum with the term, −E∇ln f), not for the holding accelerations.

### 5.3 Every observer's reading: H-P0 for every observer (HPM-4, new)

**Statement.** At a moment at which a part moves, on AAR-3's premises with P15, the curvature on M3,1 of what it sets at once is not zero in empty regions for every observer U = γ(1, u), for any ζ, b, b′, b″ and any D of AAR-3 (ii):
- (i) away from the part the space–space curvature at degree four in v is ½(v·∇)²(m D_ij/r), for every D of AAR-3 (ii): D is homogeneous of degree two (CA check 2, item 4), and in the linear Ricci tensor only ½∂_t²h_ij carries two time derivatives of the rods (the other terms carry at most one, on the term joining the time and a place, or none); hpm1 (H4) checks it on the family built from v, n and the flat rods. It is zero exactly when D = 0: each component is q(n)/r, and (v·∇)²(q/r) = 0 off the part makes q/r linear along every line parallel to v and zero at both ends, so q = 0;
- (ii) with D = 0 the space–space curvature at degree two away from the part is zero for no ζ, b, b′, b″ (hpm1 (H4); hpm2 (E3)); it is zero for none even with Φ's two numbers left free, A3.4's balance not used (hpm2 (E2));
- (iii) the class is closed: Φ is exactly quadratic in v (AAR-3 (i)); D is homogeneous of degree two (AAR-3 (ii)); and the term joining the time and a place is linear in v, because A3.4 with P15 needs the two entries of each pair, f(z, v)·w and f(−z, w)·v, to be one function (their difference has zero gradient and vanishes at infinite distance), and the first is linear in w and the second in v (hpm2 (E4)). So f(z, v) = M(z)v with M(−z) = M(z)ᵀ; with SCALE, M = (m/r)N(n), and a turn of the whole arrangement maps its account to the turned account (the grid of the sum is fixed up to affine maps, and turns keep A's grid), so N(Rn) = RN(n)Rᵀ for every turn R, which leaves exactly N = b1 + b′n⊗n + b″[n×] with constants b, b′, b″, each meeting N(−n) = N(n)ᵀ (CHECK-HP-MOTION chpm1 (C6)): the three constants of AAR-3 (iii) are the whole linear class. Every D enters at degree four through ½(v·∇)²(m D/r), parity-odd members such as d₇(n·v)[(v × n)⊗n + n⊗(v × n)] included (chpm1 (C5)).

So CA-4's member (b + b′ = −4, b″ = 0 with b − b′ = 4ζ − 3) clears R_ti at degree one and R_tt at degree two, and the space–space curvature at degree two does not vanish on it (for every ζ on that line, by (ii); CHECK-HP-MOTION chpm1 (C5) solves the line and finds no ζ). H-P0 read by every observer does not hold at a moment of motion on these premises; neither does Reading B read by every observer. If D were left free and the degree-four condition dropped, members exist (hpm2 (E1), (E3)): the obstruction is exactly the degree-four term.

**Class:** GENERAL over AAR-3's class. **Premises:** AAR-3's with P15; the curvature's definition (msg_1223, HINT for which curvature is meant); the reading of H-P0 by every observer (mine, CA's).

**A3.3 by each observer (route (i), called).** The factors of A3.3 (1/f, γ) belong to the observer who reads and stand on both sides of its law; the factor 1 + |v_a|² belongs to the part read (CA section 4.2). So Reading B is a statement in the frame of the calculation, with velocities on the grid of the sum and the observers on platforms reading; A3.3 neither supplies nor removes its factor.

### 5.4 The form in time (msg_1190, as LAW_DERIVATION reads it)

LAW_DERIVATION Step 3 reads msg_1190 as: K(V) is the same at every moment when V's content is closed. At a change of the Collapse's kind inside a closed content that sets parts moving (A3.1 and A3.4 kept at the change, every change at once: DO-1 (vi)), every K_k of a region holding the whole content changes at that moment by 4π(G/C⁴)ΣE_a|v_a|²(1 − c_k/3), parts still before (section 2).
- Under Reading B read in k, by 4π(G/C⁴)Σp_a·ẋ_a: K_k of a closed content is not the same at every moment.
- The force read through every closed surface round the closed content is the same at every moment exactly when ρ₂ = 0 off the parts and its total is 𝓜: H-P0 and H-P1 in the totals form, excluded with A3.4 (section 2). So that reading of msg_1190, for every surface, is the alarm itself.
- Through the surfaces at infinite distance it is the same at every moment exactly when c₂ = 3: the member of 5.2 (c) or the totals member of 5.2 (e).

msg_1190 names a thought experiment; it is a roadmap here and carries nothing (PROOF_GATE 5b). The statements above are general.

### 5.5 The conservation cycle

- At the coefficient of each amount alone there is no cycle: no force acts at zero amount, every part moves uniformly between changes, and each total is the same at every moment between them, under both readings.
- At the coefficient of a held probe's amount ε times a content's amount, the probe-and-light cycle (lower the probe before a change of the Collapse's kind inside the content, raise it after) returns to A the change of ε f at the probe's place across the change (A3.2 for the probe). By AAR-3 (i) and DO-1 (vi), at every place x, Δln f(x) = −Σ_a(m_a/r_a)[Φ(n_a, v_a′) − Φ(n_a, v_a)]. Along a part's velocity Φ = 1 + |v|² for every ζ (A3.4), so this is not zero at every change that changes a speed, under both readings. R times its mean over a sphere of radius R about the content tends, as R grows without bound, to −(G/C⁴)(1 − 2ζ/3)Δ(ΣE_a|v_a|²) (the change of the clock-reading total over 4π; section 2 with c₁ = 2ζ, and ΣE_a the same across the change by A3.1): −(G/C⁴)ΔΣp_a·ẋ_a for ζ = 0 (Reading B on ρ₁ or ρ₂ with NT; the member of 5.2 (c)), half that for ζ = 3/4, zero for ζ = 3/2 (hpm1 (H6)).
- Which body's amount takes up that work at the change is where the pair's potential energy's rest-energy equivalent sits. Entered through the held probe's own clock factor, A3.1 needs Φ(·, v′) = Φ(·, v) at every probe's place, which fails at every change of a speed for every ζ: that placement is excluded by A3.4 under both readings (AAR section 5, here in the form of the cycle). Entered through the moving parts' own factors, the probe's amount does not jump at the change, and the cycle's balance becomes a statement on the probe's motion through a changing arrangement (law (L) beyond its class, UNTRACED), which is not on file.

So the cycle separates no reading of his words. It bears on msg_1214's open question ("we don't know how the universe encodes the rest energy") under both alike.

### 5.6 ζ under each reading, and the observations that decide

| Reading or member | Conditions | ζ | b − b′ | NT | clock, along − across (×|v|² m/r) | still test body, along − across (×|v|² m/r²) | R_tt away from the part (×m Q/r³) |
|---|---|---|---|---|---|---|---|
| Reading A | — | none (HPM-1) | — | — | — | — | — |
| Reading B on ρ₁ (clock), NT | c₁ = 0 | 0 | 0 | yes | 0 | 0 | −3 |
| Reading B on ρ₂ (holding), NT | c₂ = 0 | 0 | 0 | yes | 0 | 0 | −3 |
| Reading B on ρ₃ (R_tt), NT | c₃ = 0 | 3/4 | 0 | yes | 3/4 | 3/4 | 0 |
| Reading B on ρ₃ or ρ₁, with A3.3∞ | c₃ = c₁ = 0, c₂ = 3 | 0 | −3 | no | 0 | 3b′ − 3 | 0 |
| totals = amount on every ball about each part, ρ₁ and ρ₂ | c₁ = c₂ = 3 | 3/2 | 0 | allowed | 3/2 | 3/2 + 3b′ | 3 |
| Reading B on ρ₃ or ρ₁, with A3.3 read for each observer at infinite distance (a still point amount's law, the holding accelerations) | c₃ = c₁ = 0, 1 − ζ − b′ = 0, ζ + b + 2b′ = 0 | 0 | −3 (b = −2, b′ = 1) | no | 0 | 0 | 0 |
| Reading B on ρ₃ or ρ₂, with A3.3 read on the clock gradient's totals at infinite distance | c₃ = c₂ = 0, c₁ = 3 | 3/2 | 3 | no | 3/2 | 9/2 + 3b′ | 0 |
| H-P0 by every observer | — | none (HPM-4) | — | — | — | — | — |

(The clock column is ζ; the test-body column is ζ + b + 2b′ (CA (R6)); the last is c₃ (hpm1 (H7)). The rows on ρ₁ and ρ₂ with NT are S at the coefficient.)

**The observations.**
- The clock rate near a moving body, at the moment, along minus across its velocity: ζ|v|² of its amount over r. It separates 0, 3/4 and 3/2.
- A small cloud of free test bodies still at the moment near a moving body: its own volume has second rate −C²R_tt (geodesic deviation, with free paths the straightest paths of the changing metric: law (L) on M3,1 beyond its class, UNTRACED; CA-6). It reads c₃ without the time of the sum: 0 for Reading B on R_tt (with or without A3.3∞), 3 for the totals member, −3 for Reading B on ρ₁ or ρ₂ with NT.
- The force read at infinite distance at the moment of a change of the Collapse's kind inside a closed content: unchanged for the member of 5.2 (c) and the totals member; up by Σp_a·ẋ_a/C² of amount for Reading B on ρ₂.

Together the first two separate every member, up to b′ on the line of A3.3∞, which the still test body reads (3b′ − 3); the rows on ρ₁ and ρ₂ with NT are one member, S. For a body whose speed comes from its binding to another (|v|² of the order of that other's amount, as on every orbit), ζ|v|²m/r and c₃m Q/r³ are of the order of the product of the two amounts, where the clock's and the rods' parts quadratic in the amounts enter too; those parts are not on file (NU-HPM-3, NU-HPM-4), and whether they separate along from across the velocity at that order is not computed. The observations read ζ and c₃ as stated for a body whose speed is not of the order of another amount, or once those parts are known.

---

## 6. Not yet understood (premises first)

**The premises of what stops, with labels:** A3.1, A3.2, A3.3, A3.4 (DEFINITION); HOLD-P (HYPOTHESIS); MU-1 (DERIVED; its routes on A4 or VAR, IMPORT); law (L) on its class (DERIVED on R, HINT); the clock step at the moment (DERIVED); R4 (DERIVED on its labelled premises: premise 4 HINT, premise 1 HINT, special relativity at a place IMPORT reduced); GRID-ROUND (DERIVED); SCALE, AT-ONCE-STATE, NT (HYPOTHESES; AT-ONCE-STATE not needed at moments of uniform motion, CA-5); P15 of AAR (UNTRACED); Readings A and B (UNTRACED: the session's and the brief's readings of HINT msg_534, msg_641, msg_1214); the curvature (msg_1223, HINT); A3.3∞ (A3.3, DEFINITION, in my reading at a moment of motion, UNTRACED; other readings: NU-HPM-6); D12 (OBSERVED). No law of general relativity, no expansion in G as a premise (each coefficient in the amounts is an exact derivative), no fixed amount carried between observers, nothing of paper 1, and no entry of `PHYSICS_KNOWN_FALSE.md`.

**Not yet understood, exactly.**
- **NU-HPM-1. Which reading of "determined by" the author means.** What each implies is above (HPM-1, HPM-2). It is his to say; the mathematics does not choose between his readings, and none is chosen here.
- **NU-HPM-2. Under Reading B, which time–time curvature, and whether the time of the sum carries a term joining the time and a place.** With A3.3 kept at infinite distance, Reading B on R_tt (and on the clock curvature) needs ζ = 0 and b − b′ = −3, a term joining the time and a place (P15, UNTRACED), with the holding accelerations near a moving part carrying its change in time; with NT, Reading B and A3.3∞ cannot both hold (5.2 (d)). Which time carries the moment: DERIVE-T DT-10 (f); NU-AAR-3.
- **NU-HPM-3. Where a potential energy's rest-energy equivalent sits** (msg_1214; NU-T1; NU-AAR-5). The cycle of 5.5 tests it under both readings alike.
- **NU-HPM-4. Law (T) at a moment of motion beyond the coefficient of each amount** (NU-AAR-4).
- **NU-HPM-5. What replaces H-P0 for an observer in motion.** H-P0 read by every observer holds for no member of AAR-3's class (HPM-4); what each observer in motion reads as its own curvature in empty regions near a moving part, and what of the author's words speaks to it, is not on file.
- **NU-HPM-6. Which law of gravity an observer writes at a moment of motion, and so what A3.3 asks there.** With Reading B on R_tt: the totals of the holding accelerations over closed surfaces at infinite distance (A3.3∞) give ζ = 0, b − b′ = −3; the totals of the clock gradient give ζ = 3/2, b − b′ = 3; each observer at infinite distance with a still point amount's law gives ζ = 0, b = −2, b′ = 1 on the holding accelerations and no member on the clock gradient; the law of a moving point amount as AAR-3 gives it holds the amount m at the coefficient for every member and asks nothing. With NT, no reading that asks anything meets Reading B. LAW_DERIVATION's P3 records that A3.3's form for every closed surface is the author's to write on the page (D7).

**What it is not.** It is not whether "determined by" with the amount alone survives A3.4's balance at a moment of motion (it does not, for every φ: HPM-1). It is not whether Reading B meets H-P0 and A3.4 (it does: HPM-2). It is not what law (T) is at every moment under Reading B at the coefficient of each amount (fixed: section 4).

**Nothing offered to be imposed.** No statement here is put forward as a law of the theory to be adopted.

---

## 7. The premise table and law list

| # | Premise | Label | Used in |
|---|---|---|---|
| Q1 | A3.4: the total momentum the same at every moment, every change at once | DEFINITION (the axiom) | HPM-1 to HPM-4 |
| Q2 | HOLD-P: the bodies and light hold all the momentum | HYPOTHESIS | HPM-1 to HPM-4 |
| Q3 | MU-1: a part's momentum E h ẋ/(C²f²) in a time with NT | DERIVED (CHECKED AND FIXED); routes on A4 or VAR (IMPORT) | HPM-1 to HPM-4 |
| Q4 | Law (L) on its class; the clock step at the moment | DERIVED (on R, HINT; `clockStep_from_conservation`) | through AAR-3 |
| Q5 | R4, GRID-ROUND, SCALE, SMOOTH | as AAR (P8, P9, P12 HYPOTHESIS, P11 mathematics) | through AAR-3 |
| Q5a | SMOOTH-C: along the still arrangement scaled by ε, 𝓜_inside(V) is continuous in ε on some [0, δ], δ > 0 | mathematics, a condition of the class (CHECK-FREEZE-9; SMOOTH gives derivatives at 0 only) | HPM-1 step 2 |
| Q6 | AT-ONCE-STATE | HYPOTHESIS (not needed at moments of uniform motion: CA-5) | the onset (5.4, 5.5) |
| Q7 | P15 of AAR: the term joining the time and a place enters a part's action as E ω·ẋ | UNTRACED | HPM-3 (c), HPM-4 (iii) |
| Q8 | NT | HYPOTHESIS | 5.2 (d), table rows with NT |
| Q9 | Reading A: K_k(V) = φ(𝓜_inside(V)), one φ | UNTRACED: the session's reading (LAW_DERIVATION Step 3) of HINT msg_534, msg_641, msg_1214 | HPM-1 |
| Q10 | Reading B: K_k(V) = Ψ(the content of V, its motion included; not its spread, nor its division into point amounts) | UNTRACED: the brief's reading of the same HINT messages | HPM-2, HPM-3 |
| Q11 | Which curvature: R_tt on M3,1; the readings ρ₁, ρ₂ | HINT msg_1223 for R_tt; ρ₁, ρ₂ the files' readings (LAW_DERIVATION Step 1, section 7) | throughout |
| Q12 | A3.1, A3.2, A3.3 | DEFINITION | 5.2, 5.5 |
| Q13 | A3.3∞: A3.3 at infinite distance read through the holding accelerations added over closed surfaces, at a moment of motion | A3.3 DEFINITION; the reading UNTRACED (the session's; LAW_DERIVATION P3: A3.3's form for every closed surface is the author's to write, D7); other readings give other members (5.2, NU-HPM-6) | HPM-3 |
| Q14 | H-P0 read by every observer: R(U, U) = 0 in empty regions for every observer of the definition on file (a place p, on a platform or in motion at u, U = γ(1, u); msg_1542, WORDS.md), that is every R_μν = 0 there | UNTRACED: the reading is mine (CA-4) | HPM-4 |
| Q15 | The placement of a pair's potential energy (through the probe's or the moving part's own clock factor) | HYPOTHESIS, each form; NU-T1 | 5.5 |
| Q16 | D12: r²\|a\| → G𝓜 at infinite distance | OBSERVED | HPM-2 (iv) |
| Q17 | DO-1 (vi): the onset at once | CHECKED AND FIXED (DERIVE-ONSET) | 5.4, 5.5 |

**Law list.** Readings A and B of H-P (HINT; to the author, NU-HPM-1). A3.3∞ (my reading of the axiom at a moment of motion). H-P0 by every observer (excluded, HPM-4). HOLD-P, SCALE, AT-ONCE-STATE, NT (HYPOTHESES). Law (L) (on R, HINT). P15 (UNTRACED). The placement (HYPOTHESIS, NU-T1). A4 or VAR (IMPORT, through MU-1). Special relativity at a place (IMPORT, reduced, through R4). **New premises: none** (Reading B is the brief's reading; A3.3∞ and the every-observer reading are CA's and LAW_DERIVATION's, named here).

**Unreviewed laws and imports each result rests on.** HPM-1: HOLD-P, SCALE, R (through law (L)), A4 or VAR (through MU-1), R4's premises and the reduced import; Reading A. HPM-2: the same, with Reading B. HPM-3: those, with A3.3∞; (c) also P15. HPM-4: those with P15.

**No watering down, in so many words.** Strengthened: the alarm under Reading A needs neither H-P1 nor "equals" (HPM-1); CA-4's every-observer member is excluded at degree two of the space–space curvature (HPM-4). Narrowed, each said: (1) Reading B removes the three-way conflict, but read on the holding accelerations it meets A3.3 at infinite distance for no member (HPM-3 (b)), so in the totals form read on the holding accelerations the conflict stands with A3.3∞, the session's reading of an axiom at a moment of motion, in place of H-P1 (other readings: 5.2, NU-HPM-6); (2) the member that keeps Reading B and A3.3∞ together rests on P15 (UNTRACED) and has holding accelerations that differ from C²∇ln f at a moment of motion; (3) law (T) at every moment is stated at the coefficient of each amount only.

---

## 8. The premise of general relativity this touches (named once; nothing compared)

The premise: that the part of a moving body's momentum that its motion across the force does not keep in itself is held by the pattern of clocks and rulers and handed on with a front at the speed of light (Einstein's printed (8) and (8a), 25 November 1915, p. 846; Test 3 of GR_PROMPT 3b). Ours rejects it: every change acts at once and the bodies hold the momentum (A3.4; HOLD-P, a HYPOTHESIS, never written as settled), and that balance is what fixes the mean factor 1 + |v|² of a moving part's action, and so the term Σp_a·ẋ_a in every curvature total at a moment of motion (section 2). The burden is on that premise. The observations that could decide are those of 5.6. Nothing is compared (msg_1190).

---

## 9. The gate, G1 to G10

| Result | G1 claim | G2 not already proved | G3 | G4 | G5 | G6 | G7 | G8 |
|---|---|---|---|---|---|---|---|---|
| HPM-1 | brief task 2, "whether his words as written remove the conflict" | CA-2 shows that any two of the three statements can hold; that Reading A, for every φ, fails with A3.4 alone is not on file (searched `theory_repo\docs\object-geometry` and `doc6\derive` for "function of the amount", "every φ", "determined by the complete amount": none states it) | GENERAL | none | none | contains CA-2's conflict under Reading A | needed for section 0 item 3 | new, general |
| HPM-2 | brief task 2, the four questions | CA-3, AAR-4 (b), LAW_DERIVATION Steps 4 to 6, HPM-1 step 1: a transitive argument; (v) is one expansion | GENERAL | none | none | as on file | needed for section 4 | no new proof |
| HPM-3 | brief task 3, "every observer's reading (A3.3)" | CA-2's values for H-P0 and H-P1 in one reading are on file; mixing readings, and A3.3 at infinite distance as c₂ = 3, are new | GENERAL over AAR-3's class | none | none | contains CA's values | needed for 5.2 and 5.6 | new, general |
| HPM-4 | brief task 3, "every observer's reading (b + b′ = −4, b″ = 0)" | CA-4 has R_ti at degree one and R_ij at degree zero only | GENERAL over AAR-3's class | none | none | contains CA-4 | needed for 5.3 | new, general |

**G8 for this derivation:** new general proofs N = 3 (HPM-1, HPM-3, HPM-4); HPM-2 is a transitive argument through results on file; specific S = 0; worked examples W = 0; toy calculations T = 0; thought experiments 0 (msg_1190's is quoted and set as a roadmap that carries nothing, 5.4). **The number test:** "two readings", "three readings" and "two entries" name objects of the argument (labels); 3/4, 3/2, 3, −3, 7/2, 1/2, 2/3, 4 are produced by the mathematics; "degree two" and "degree four" name the coefficients of exact polynomial identities in v, each taken whole; "one point amount" is one point amount that represents N point amounts (allowed by the number test); the counterexample of HPM-1 is the class of every arrangement with a part in motion. **G9:** each proof here is written as its physics proof. **G10:** every reviewer's brief carries G1 to G9 and asks for the GENERAL or SPECIFIC verdict on HPM-1 to HPM-4.

---

## 10. The Lean cards (the formula first; each optional by G7)

**LC-HPM-1 `amount_alone_cannot_carry_motion`.** Formula: for every K: S → ℝ and 𝓜: S → ℝ on a set S of contents, if K = φ ∘ 𝓜 then for every s, s′ with 𝓜(s) = 𝓜(s′), K(s) = K(s′); and additivity of K over divisions with 𝓜(empty) = 0 gives φ(0) = 0. For two families s(ε), s′(ε), ε ≥ 0, with K and 𝓜 differentiable at 0, 𝓜∘s continuous on some [0, δ], δ > 0 (SMOOTH-C), K = 𝓜 = 0 at ε = 0, (𝓜∘s′)′(0) = (𝓜∘s)′(0) > 0 and (K∘s)′(0) ≠ (K∘s′)′(0) (here by 4π(G/C⁴)ΣE_a|v_a|²), no φ with K = φ∘𝓜 on both families exists: the first family takes every small amount y > 0 at some ε_y ≤ 2y/(𝓜∘s)′(0) (the intermediate value theorem), so it fixes φ(y)/y → (K∘s)′(0)/(𝓜∘s)′(0) as y → 0⁺, while on the second K/𝓜 = φ(𝓜)/𝓜 tends to (K∘s′)′(0)/(𝓜∘s′)′(0), which differs. Without the continuity the formula is false: CHECK-FREEZE-9 section 4 gives a general counterexample (the amount rational along the first family and irrational along the second, each within ε² of με), compiled. Continuity along the second family is not needed. Calls: Mathlib's intermediate value theorem (`intermediate_value_Icc`) and limits of slopes (`hasDerivWithinAt_iff_tendsto_slope'`), in one variable. Form: a statement on functions, with the totals as hypotheses. Calls: nothing beyond Mathlib's functions.

**LC-HPM-3 `holding_far_and_rtt_empty_member`.** Formula: the linear system 4ζ − 3 − (b − b′) = 0, 2ζ − (b − b′) = 3 has exactly the solution ζ = 0, b − b′ = −3; the system 2ζ − (b − b′) = 0, 2ζ − (b − b′) = 3 has none. Calls: `linarith`.

**LC-HPM-4 `every_observer_empty_curvature_fails`.** Formula: the space–space components of the linear Ricci tensor of AAR-3's carried metric, at degree two in v, with D = 0, as polynomial identities in the coordinates over r⁵ (hpm1 (H4) prints them); the linear conditions on ζ, b, b′, b″ that make all six vanish have no solution. Calls: `field_simp`, `ring`, `linarith`.

**Called, no new proof:** CA-2, CA-3, CA-4, AAR-3, AAR-4 (b), LAW_DERIVATION Steps 4 to 6, `clockStep_from_conservation`, `moving_observer_reads`.

---

## 11. For the author, in plain words

You wrote that the curvature is "determined by" the potential energy's rest-energy equivalent, and that "we can represent the gravitational curvature in a gausian surface by a point mass". We had read that as "the curvature inside a region equals G times the amount of energy inside", and at a moment when parts move that reading clashed with our momentum balance. Read exactly, "determined by" can mean two things. If it means "by the amount of energy alone", the clash stays, and it is sharper than we said: no law of any form that uses only the amount works, because a moving part and a still part with the same amount give different curvature totals once momentum is balanced at once. If it means "by what is inside, motion included", the clash goes away: empty regions have no curvature, the momentum balance holds, the law for still content is exactly as before, and at every moment the curvature total of a region is its amount of energy plus, for each moving part, its momentum times its velocity. That second reading then meets one more test, your axiom that each observer's law of gravity holds the amount as that observer reads it, read here as: the forces felt by the observers on platforms at infinite distance, added over a closed surface round everything, give the whole amount. It passes with the curvature as the mathematical definition on M3,1 only if the time of the calculation carries a small term mixing time and place (ζ = 0, b − b′ = −3); without that term it fails. We also found that "no curvature in empty regions for every observer, moving ones included" cannot hold while parts move. Your later words, "Mass is the amount of curvature of m3,1.", read as written, fit the first reading, the amount alone, and the second reading only where everything is still; "It's charge, momentum." names momentum among what rest energy is. Which reading you meant is yours to say. Two measurements would decide between the possibilities: the clock rate beside a moving body, ahead of it against beside it, and how a small cloud of free test bodies near it changes its volume.

---

## 12. Checks and files

- `scripts\hpm1_readings.py`, run as `python -I -B -X utf8`: `scripts\hpm1_readings_output.txt`, SUMMARY 30 of 30 True (sympy, exact; the curvature from its definition; totals by integration over the sphere at every radius; linear conditions solved exactly at points with rational distance, then the zero forms confirmed symbolically).
- `scripts\hpm2_every_observer.py`: `scripts\hpm2_every_observer_output.txt`, SUMMARY 6 of 6 True.
- `scripts\hpm3_quotes.py`: `scripts\hpm3_quotes_output.txt`, 13 of 13 quotations of the author found word for word.
- No Lean build was run; every Lean name is cited as on file.

### 12.1 Tool runs on this file (`GR-Dec 3\project\tools`, each as `python -I -B -X utf8`)

- `check_words.py`: 0 in our own sentences; 0 in names; 9 inside the author's quoted words (lines led by "The author ("). After the corrections of CHECK-HP-MOTION: 6 more, each the author's own word inside his quoted words on a line not led by "The author (" (section 0 item 1: msg_1506; section 1: msg_1190 twice, msg_1506; section 11: msg_534, msg_1506); the tool lists them under our own sentences, and none is in our own words.
- `check_hedges.py`: 0.
- `check_numbers.py`: APPROX 0; CHOICE 4, each "one point amount" that represents the N point amounts of a region (allowed by the number test; the gate's line says so, listed as TRANSITIVE 1); VALUE 3: the archive's folder name in line 5 and the two token estimates below (not physics). The other numerals were read one by one: message numbers, dates, labels (HPM-1 to HPM-4, Q1 to Q17, G1 to G10, H1 to H7, E1 to E4), and numbers the mathematics produces (3/4, 3/2, 3, −3, 7/2, 1/2, 2/3, 4, 4π).
- `check_L.py` (report in the scratchpad): REGION 0; FORMULA 7 (the name law (L)); OTHER 0.
- `check_quotations.py chris_words`: it pairs quotation marks across lines and lists 28 stretches of our own text between two quotations as not found; none is the author's words. Each of the 13 quotations of the author is found word for word by `hpm3_quotes.py`.

**Tokens.** Not known exactly; estimated about 0.3 million (about 0.17 million read; the rest scripts, runs and writing).

**Files.** In `TR\docs\object-geometry\derive\`: `DERIVE-HP-MOTION.md` (this file); `scripts\hpm1_readings.py` and its output; `scripts\hpm2_every_observer.py` and its output; `scripts\hpm3_quotes.py` and its output. No other file was changed.
