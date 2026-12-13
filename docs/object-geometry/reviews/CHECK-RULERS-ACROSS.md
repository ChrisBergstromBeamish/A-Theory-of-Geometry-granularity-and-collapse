**State: DONE (Mon Dec  7 20:03:26 PST 2026, by `date`; read from 19:23 PST, scripts 19:48 to 19:56 PST, written 19:57 to 20:03 PST).** The independent check (Iron Man protocol, one review round) of `docs\object-geometry\derive\DERIVE-RULERS-ACROSS.md` (DONE, UNCHECKED, 296 lines) and its scripts `rax1_continuum.py`, `rax2_ownrods.py`, `rax3_shear.py`. Written by Claude alone: no sub-agent, no Codex. Read first, whole: `PHYSICS_RULES.md` (instructions 7 to 14), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_FRAMING.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` with its additions A to E of 7 December, `WATERING_EXAMPLES.md`, `PHYSICS_KNOWN_FALSE.md`, `GR-Dec 3\project\WORDS.md`; the brief `plan\CHECK-RULERS-ACROSS_BRIEF.md`; then the derivation, its brief, its three scripts with their outputs, `DERIVE-RULERS-GENERAL-RULE.md` (CHECKED AND FIXED), `reviews\CHECK-RULERS-GENERAL-RULE.md` (sections 1 to 9 and 11), `doc6\derive\RULERS_BY_POINT_AMOUNTS.md` sections 0 to 7B; for check 3: `gr-doc5-at-once\derive\DERIVE-MOMENTUM-UNITS.md` (CHECKED AND FIXED; sections 0 and 1), `doc6\derive\PATHS_DERIVATION.md` steps 6 to 8, `plan\PART2_DIFFERENCES_DRAFT_v0.1.md` (Differences 2 and 3), `library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md` (GRN-20 to GRN-22, the list "Not defined here"); the author's messages msg_1577, msg_1244, msg_1560, msg_1213, msg_1228, msg_1243, msg_1190 (`GR-Dec 3\chris_words`) and msg_641, msg_712 (`wp10_gr\chris_words_2026-11-12`). Paper 1 is not used. Nothing is set beside Einstein's equations (msg_1190).

# `CHECK-RULERS-ACROSS` · the independent check of how the own area across the force divides into lengths

"The derivation" is `DERIVE-RULERS-ACROSS`; its sections are written §n. Scripts of this check, in `CHECK-RULERS-ACROSS_work\` (each output beside it): `crax1_recompute.py` (checks 1 and 2: the derivation's identities with code written afresh and other forms; 27 of 27 True), `crax2_momentum.py` (check 3, momentum; 13 of 13 True), `crax3_buildup_odds.py` (check 3, the build-up and the Collapse's odds; 10 of 10 True), `crax4_corrections_check.py` (each "Old:" text of section 10 found exactly once at its turn; the derivation with every correction applied, in a scratch copy, through `check_words.py` and `check_hedges.py`). Sympy exact throughout; mpmath at 40 and 70 working digits where a number is printed. The scripts carry nothing; every statement below carries its own argument.

---

## 1. Verdicts

| Result | Verdict | In one line |
|---|---|---|
| RAX-0 (A as the round class carried in by the shear) | **AGREE** | Recomputed with a general across form γ (three free functions), not a unimodular parametrization: H, the shear, the Hessian across (crax1 (R0a) to (R0d)). GENERAL. |
| RAX-1 (i), (ii), (iii) (the mathematics) | **AGREE** | (ii) holds in every case of the eigenvalues (crax1 (R1a)) and on rods that are not flat (witness (R1b)); (iii)'s closed form λ = M sin²Θ/(ρ²\|∇φ\|) recomputed on unequal point amounts by a quadrature of the shear at 40 digits, equal to 25 digits at each place tested (R1c); the worked example's five 50-digit values equal the correctly rounded values digit for digit (R1e), (R1f). |
| RAX-1 (iv) and §0 item 1: the "no" to the round-across reading | **AGREE AFTER CORRECTIONS** (K-1, K-5, K-8, K-9, K-13) | The mathematics stands. The exclusion of ZS as the arrangement's rods rests on requirements that are assistants' readings, and §0, §3.3 (iv), §6 and §11 do not say so: near the places where the forces cancel, on (V) and (K) (UNTRACED); everywhere else, on the reading that the arrangement's rods are a composition of the elements' lendings on A's rods (DERIVED as a property of every such composition; UNTRACED as a requirement, and labelled HINT in §5). The observation that decides is named (section 4). |
| RAX-2 (the continuum limit) | **AGREE AFTER CORRECTIONS** (K-2, K-3) | The limits hold (crax1 (R2a) to (R2d)). "A composition that is an integral over the content therefore gives rods that are a function R(Q)" holds for compositions that depend on each element only through its lending matrix, by matrix operations symmetric in the elements; a pair term that reads the angle between two elements' lines otherwise is not a function of Q (crax1 (R2e) to (R2g)). The item left is larger outside that class. |
| RAX-3 (route (b)) | **AGREE** | (i) the family keeps the readings vector (recomputed with A as the exponential of a trace-free map, crax1 (R3a), (R3b)); (ii) the kernel recomputed from its equation (R3c); (iii) the order ε² of law (T) and the flat-grid clock's residual at a new witness place, with the plane formula times 4 (R3d) to (R3f); (iv) the coefficient R²(2ρ² − 3R²)/ρ⁶ recomputed with the shell's lendings from the mean distance over a sphere, no angular integral (R3g), (R3h). |
| RAX-4 (no requirement on file fixes A) | **AGREE**, with two additions (K-6, K-12, K-14, K-15) | Holds for its list (its example A recomputed, crax1 (R4a)). The other requirements on file leave A too (section 5); two of them read A once one more statement is given: A3.4 with a part moving across the force, and the build-up read on the rods already there. |
| §6, the "left" | **AGREE AFTER CORRECTIONS** (K-6, K-7, K-12) | On file the left stands. It is narrower than written in two named ways (section 5): the conservation of momentum reads A as soon as a part moves across the force, through the action at once of a moving part on the rest, which is not on file; under the build-up reading (UNTRACED) A is not free. |
| §5, the requirement audit | **AGREE AFTER CORRECTIONS** (K-4, K-15) | One label: the integration's limit as a requirement on the arrangement's rods is an assistants' reading of msg_1244 (UNTRACED), not "the author's cluster method itself (msg_1244, HINT)". |
| §6, the anchor statement | **AGREE AFTER CORRECTION** (K-7) | Fits the approved definition of an anchor for the part "A of the arrangement observed"; for the relation that is not yet understood, observations are constraints that choose among candidate relations, none on file. Nothing is worded as a law to adopt. |
| §8 (the premise of general relativity) | **AGREE** | Passes the takeaway test (section 7). |
| §9, the gate | **AGREE AFTER CORRECTION** (K-11) | G8: the worked example has no yes of the author's by name on file. |
| §12.1, the tools' tallies | **AGREE AFTER CORRECTION** (K-10) | `check_numbers.py` gives VALUE 7: the five in the box and two in the tokens line. |

**Check 3, the "left", in short.** Momentum (A3.4): leaves A at every moment at which every part is still (only f, df and h⁻¹df enter, and h_A keeps them); once a part moves across the force it reads A, through the term (E_A/(2C²f²))∂_ih(ẋ, ẋ) of its rate on the grid of the sum, and ties A to the part of the action at once of a moving part on the rest that depends on its motion, which is not on file; if that action depended on the moving part only through its place and its amount, A3.4 would need rods constant on the grid, which R4's round rods are not; if it depends on it only through its place, amount and speed (HYPOTHESIS S), A3.4 needs rods conformally flat on the grid, R4's are, and on a grid fixed up to affine maps (MU-3a) A is fixed. Closed cycles: leave A (every closed cycle returns zero for every rods). The build-up read on the rods already there (UNTRACED reading), in the labels of the clock functional, with each lending along the direction in which the element changes the force: A is not free (two such build-ups with one clock functional coincide wherever an added element's line is across the force); what is left is the size of each lending. Granularity: leaves A (no tensor of Granularity on M3,1 on file). The Collapse's odds: leave A as a requirement (they read √det h, which h_A keeps); the offset of a finite wave round in own lengths reads A at its fourth moments, an observation.

---

## 2. Check 5 first: the premise table, the law list and the requirement audit

1. **The integration's limit is labelled as the author's.** §5's row reads: "DERIVED for every composition continuous in its lendings (route (a)'s class); as a requirement on every reading it is the author's cluster method itself (msg_1244, HINT)". His words: The author (3 December 2026, msg_1244): "Our idea is that we can always model the arrangement as a clusted of point masses while we do the integral. We'd need to change the setup of the point masses for each step of the integral, but this is the general idea. We already know how to do the integral of f dot dr. So, we can borrow that math here." They name a cluster at each step; they do not say that the arrangement's rods are a composition of the elements' lendings on A's rods, or that the rods tend to A's as every amount tends to zero. As a requirement on the arrangement's rods it is an assistants' reading: UNTRACED (PREMISE_RULE point 2: "an assistant's restatement of a hint is the assistant's"). It carries weight: RAX-1 (iii) and §5's last paragraph exclude ZS with it (section 4). Corrected (K-4, K-5).
2. **Law (T)**: DERIVED from H-P (HINT) and D12 (OBSERVED): right, as on file. **The flat grid P6** and **the flat-grid clock P7**: UNTRACED: right. **P4** (DERIVED in its class, premise 4 HINT, special relativity at a place IMPORT reduced) and **P5** (DERIVED: T7.2's lending as a relation to the element's own observer in free motion): right; P5's use as a contribution to the composed rods is the composition, which route (a) treats as the item, rightly. **(M)** DEFINITION with msg_1195 (HINT) beside it, **(O)** DERIVED with STUB-AT-ONCE, **(U)** DERIVED with the reference carried with the region HINT, **(V)** and **(K)** UNTRACED, **the cycle** DERIVED: right, as on file after `CHECK-RULERS-GENERAL-RULE`. **P11** (where a potential energy's rest-energy equivalent sits: not yet understood): right, and used only as stated.
3. **The law list** is otherwise complete: H-P (HINT), premise 4 (HINT), premise 1 read inside a round shell (HINT), special relativity at a place (IMPORT, reduced), the reference carried with the region (HINT), P6 and P7 (UNTRACED). No law of general relativity, no expansion in G used as a premise (the expansions in ε are of exact functions, each coefficient exact), no fixed amount carried between observers, nothing of paper 1, no entry of `PHYSICS_KNOWN_FALSE.md`: confirmed by reading the whole file.
4. **The new results of this check** (section 5) rest on: A3.4 (the axiom, DEFINITION); law (L) (`PATHS_DERIVATION` step 6, the momentum law in every grid; DERIVED from (F) on R, HINT, msg_1243, as `DERIVE-MOMENTUM-UNITS` labels it; its free paths are the straightest paths of −C²f²dT² + h, step 7); MU-1 and MU-3 (`DERIVE-MOMENTUM-UNITS`, CHECKED AND FIXED, with their own route premises: A4 or VAR, IMPORT); MU-3a's hypotheses ISO, CONN, DIR, CONN-G, FILL (HYPOTHESES) where the grid is fixed up to affine maps; R4 (DERIVED on its labelled premises); the family h_A (mathematics); HYPOTHESIS S and the reading S0 (each named, never offered as a law); the build-up reading (UNTRACED, an assistants' reading of msg_1244 and msg_1560, the brief's "each added element's lending read on the rods already there"). Each result is stated conditional on its named premises.

---

## 3. Check 1: every identity recomputed

| rax | Result | crax1 |
|---|---|---|
| rax3 (c1a) to (c2b) | hold: H = ∂_f ln ω/N, the shear (ω/(2N))∂_fγ̂, Hess_h f across = II/N, for a general γ | (R0a) to (R0c) |
| §3.0 step 6 | holds: γ̂ at infinite distance diag(1/sin Θ, sin Θ) | (R0d) |
| rax3 (c4a) to (c4d) | hold; the existence of an eigen-direction with λ_i ≠ 0 and τ_i ≠ 0 checked in every case of "λ_i = 0 or τ_i = 0" at each eigen-direction | (R1a); a witness (R1b) on rods with first derivatives that are not flat, approaching along an eigen-direction whose across part is not round: ε·\|shear\| tends to \|τ\|/\|λ\|, not zero |
| rax3 (c5c) to (c5i) | hold; the closed form also for unequal point amounts (a witness of the check), the quadrature equal to the closed form to 25 digits at each place tested | (R1c) to (R1f) |
| worked example | 2√2, 0.59460355750136053335874998528023795764648604623191, 2.1590370324658132210788132507961907725097596611086, 0.68056553863839046319966086062613445004949898746176, −0.36823018666099902152882683878937462286790202829350: each equal to the value rounded from 70 digits (50 significant digits shown; the last of 1/√λ off the midplane rounds up from …4617550168…; the last of the half difference is a 0 followed by …42) | (R1e), (R1f) |
| rax1 (a1) to (a6) | hold | (R2a) to (R2d), (R2g) |
| rax1 (a5) read as "every composition is R(Q)" | holds only for compositions by matrix operations on the lending matrices | (R2e), (R2f), section 4 |
| rax2 (b1) | holds, with A = exp of a trace-free symmetric map and h by a triangular factor | (R3a), (R3b) |
| rax2 (b2a) to (b2e) | hold: the kernel (1 − f)/(4πm) solves r²fK′ = −1/(4π) with K → 0 at infinite distance | (R3c) |
| rax2 (b3a) to (b3c) | hold | (R3d) |
| rax2 (b4a) to (b4d) | hold: at a new witness place the m_a m_b part is not zero (its exact value in the output); in the plane it is the file's formula times the factor of the file's normalization of the amounts | (R3e), (R3f) |
| rax2 (b5a) to (b5e) | hold: by ⟨n⊗n/\|x − y\|⟩ = 1/ρ − Hess⟨\|x − y\|⟩, ⟨\|x − y\|⟩ = ρ + R²/(3ρ) outside the sphere, the same a and b; the same coefficient R²(2ρ² − 3R²)/ρ⁶ | (R3g), (R3h) |
| RAX-4's example A | positive, symmetric, det 1 | (R4a) |

No digit was rounded in a calculation; every printed number is rounded only for display, with the digits shown stated.

---

## 4. Check 2: RAX-0 to RAX-4, each with a counterexample search first

**RAX-0.** Counterexamples sought: a line of force that does not reach infinite distance (it ends at a place where the forces cancel, or runs from content): the class line names it ("on a line that ends at a place where the forces cancel, γ̂ is carried from that place instead"). A shear whose integral to infinite distance has no value: for content in a bounded region the shear in θ labels falls as 1/r and ∂_rγ̂ as 1/r³ (the dipole leaves the surfaces round spheres about another centre): the integral has a value, as §3.0 step 6 says. None found. GENERAL. AGREE.

**RAX-1 (ii), the theorem.** Sought: a nonzero trace-free Q with no eigen-direction along which the shear grows, among all eight sign patterns: none (crax1 (R1a)); Q with two equal eigenvalues (the case where one across part is round) gives growth along the other eigen-direction (R1b). Rods that are not flat change nothing (the Christoffel term multiplies df = O(ε)). Its class is right: empty content near p and a Hessian that is not zero. GENERAL over its class. AGREE.

**RAX-1 (iii), the limit and λ.** Recomputed for unequal amounts, which the derivation did not test: equal to 25 digits (R1c). AGREE.

**The "no" (RAX-1 (iv), §0 item 1, §6, §11): what it rests on.** ZS is σ = 0 at every place. RAX-1 (ii) shows that ZS has no rods with continuous first derivatives near every place in empty content where the forces cancel with a Hessian that is not zero; so ZS is excluded there by (V) and (K), which §5 labels UNTRACED, rightly. Elsewhere RAX-1 (iii) shows that ZS's rods do not tend to A's flat rods as every amount tends to zero at a fixed form of the content, while the rods of every composition of the elements' lendings do: so ZS is not a composition. That the arrangement's rods are a composition of the lendings on A's rods is the reading of section 2 item 1 (UNTRACED as a requirement). So the "no" stands on one of two assistants' readings, and §0 item 1 ("Two general results exclude that roundness as the arrangement's"), §6's alarm check ("no UNTRACED premise except where named (the theorem RAX-1 (ii) rests on law (T) and mathematics only)") and §11 ("the answer is no") do not say so. This is a label, not a weakening: the mathematics of RAX-1 is untouched, and the reading that decides is named with an observation. **The observation.** ZS departs from the flat rods by the factor λ of RAX-1 (iii) at every place where the transport of the flat shear is not the identity, and λ does not tend to 1 as the amounts tend to zero: near every body of small amount whose surfaces of equal clock rate are not round, ZS gives own lengths across the force that differ from the flat rods by a factor that does not shrink with the amount. The own lengths across the force near such bodies decide between ZS and every composition. Corrections K-1, K-5, K-8, K-9, K-13.

**RAX-2.** Sought: a composition of the elements' lendings whose continuum limit is not a function of Q. Found, for the class the derivation's sentence claims ("A composition that is an integral over the content therefore gives rods that are a function R(Q)"): a pair term Σ_{j≠k} q_j q_k ψ(n_j · n_k) with ψ not a polynomial of tr(L_j L_k), L_k = q_k n_k⊗n_k, survives the limit (pair terms do, (R2d)) as an integral over pairs of elements that depends on more than Q: two contents with the same Q at a place and different pair integrals of ψ(n · n′) give different rods. The general statement that does hold: for compositions by matrix operations on the lending matrices, symmetric in the elements, every product of distinct lending matrices sums to the same product of Q and every term in which one element enters twice tends to zero (R2g): those give R(Q). C1 and C2 are in that class; C4 is not (it reads the lines as vectors) and has no limit. So route (a)'s item left is R off one line for that class, and the whole pair functional (with the functionals of more elements) outside it. Corrections K-2, K-3 (a narrowing of the claim, which makes what is left larger, not smaller).

> **TOY CALCULATION (not load bearing).** This is a toy calculation to help explain the general counterexample above. It is not load bearing and is not required for the proof. Lendings along the six axis directions, each q₀, and along a regular tetrahedron's four directions, each 3q₀/2, give the same Q = 2q₀1 and the same total; the sum of q_j q_k (n_j · n_k)⁴ over ordered pairs is 12q₀² for the first and 28q₀²/3 for the second (crax1 (R2e), (R2f)).

**RAX-3.** Sought: an A for which f fails law (T) on h_A (none: (R3b) for A in exponential form); a composition whose first variation is Q and whose flat-grid residual differs (none: Φ₂ does not enter at ε², (R3d)); a round placement of the shell's potential energy that removes the coefficient of ε² in R4's residual (none: its own contribution enters linearly at ε², where every round content in isotropic form meets R4's line, rax2 (b5g), and the coefficient is not k/ρ). AGREE.

**RAX-4.** Sought: a requirement in its list that some admissible A ≠ 1 fails: none (its proof holds; its example is positive, symmetric, det 1, equal to 1 on round arrangements, near every place where the force vanishes and once g < g₀, and unchanged by a change of units). AGREE for its list. Its conclusion, "No requirement on file fixes it", is tested against the requirements outside its list in section 5.

---

## 5. Check 3: the "left", tested before agreeing

The left: given f and g at every place of every arrangement, the map A across the force (two components at each place). For each route of the brief: does it fix A, restrict it, or leave it?

### 5.1 Momentum (A3.4)

In plain words first: the total momentum of everything does not change, at any moment, and every change acts at once. A3.4 with Test 3 (GR_PROMPT 3b): dP/dT = Σ_a F_a(T) = 0 at every moment T, momentum held by bodies only. MU-3 (CHECKED AND FIXED): "A3.4's sums at N places name a time and a grid"; MU-1: a reading's momentum in A's units on that grid is P = Bᵀp, no factor of the clock rate.

**MOM-1 (the momentum of a free part, every rods, every grid).** With L = −E₀√(f² − h(ẋ, ẋ)/C²) the free paths are the straightest paths of −C²f²dT² + h (PATHS step 7); its momentum is E_A hẋ/(C²f²), MU-1's Bᵀp in A's time, and its rate is law (L): −E_A∂_i f/f + (E_A/(2C²f²))∂_i h(ẋ, ẋ), with E_A = fγE₀ the same along the path (crax2 (M1a) to (M1c)).

**MOM-2 (still moments: A3.4 leaves A).** At a moment at which every part is still, every rate is −E_A∂_i f/f (crax2 (M8)), and forces between parts at one place cancel on every grid (MU-3). Every quantity A3.4 then reads is a function of the clock functional ρ̃ ↦ f, which h_A keeps for every arrangement (rax2 (b1); crax1 (R3b)). So A3.4 at such moments holds for h_A exactly when it holds for h, for every A. GENERAL; mathematics on MOM-1 and the family.

**MOM-3 (a part moving across the force: A3.4 reads A).** Parts of one amount E_A at one place y, with grid velocities ẋ and ẋ′, have rates that differ by (E_A/(2C²f²))(∂_i h(ẋ, ẋ) − ∂_i h(ẋ′, ẋ′)) (crax2 (M2a)); a moving part and a still part of the same E_A differ by (E_A/(2C²f²))∂_i h(ẋ, ẋ) (M2b). For ẋ across the force, h_A changes this term wherever h_⊥A changes from place to place. By A3.4, at the order of the part's amount the rest takes up exactly minus the part's rate, at once: so the action at once of a moving part on the rest has a part that depends on its motion, and the rods' derivatives on the grid of the sum fix it, through MOM-1. No law of that action is on file (law (T) is the law of still content; Theorems B, B2 and B′ treat delayed laws). Hence:

- **(a) S0, an action through the place and the amount only.** If the action at once of a part on the rest depended on the part only through its place and E_A, A3.4 for a still part and a moving part of the same E_A at y would give ∂_i h(ẋ, ẋ) = 0 for every ẋ, so ∂_i h_jk = 0 at every place a part can reach (crax2 (M2c)): rods constant on the grid of the sum, that is, flat. R4's round rods are not: the curvature of the plane across the force is (1 − Y²)/s² = 2m/s³ (crax2 (M5); RULERS_BY_POINT_AMOUNTS T8.5). So A3.4, law (L), MU-1, MU-3 and R4 together exclude S0: wherever the rods are curved, a part moving across the force acts on the rest at once through its motion, not only through its amount. GENERAL (every rods, every grid); the class of R4's requirement for the exclusion.
- **(b) HYPOTHESIS S, an action through the place, the amount and the speed (not the direction).** Then A3.4 for every direction at one speed gives ∂_i h(ẋ, ẋ) the same for every ẋ of one h-length, so ∂_i h_jk = c_i h_jk (crax2 (M3)); then c_i = (1/3)∂_i ln det h is a gradient and h = e^φ h₀ with h₀ constant on each connected region of the grid (crax2 (M4a), (M4b)): rods conformally flat on the grid of the sum. R4's round rods are (s = ρ(1 + m/(2ρ))², crax2 (M6)). And on a grid fixed up to affine maps (MU-3a, on ISO, CONN, DIR, CONN-G, FILL), at most one member of the family h_A is e^φ times a constant form: two such members have h_A⁻¹df = h⁻¹df and one determinant, so e^{φ₂ − φ₁} is a constant k and df is at every place an eigen-covector of the constant map H₂⁻¹H₁ with one eigenvalue; where the directions of df span every direction (every arrangement of positive total amount: at infinite distance df points along every direction) that map is k times 1, and the two members coincide (crax2 (M7)). **Under S, with MU-3a's grid, A3.4 fixes A**: the rods across the force are the conformally flat ones on the grid of the sum. The speed part of the action is then fixed too: the rest takes up E_A∂_i f/f − (E_A/2)(1 − γ⁻²)∂_iφ. Whether a member of the family is conformally flat on that grid for every arrangement is not computed; if none is, S fails for that arrangement.
- **(c) Without S.** A3.4 makes the direction-dependent part of that action minus (E_A/(2C²f²)) times the trace-free part (for h) of ∂_i h_jk on the grid, taken on ẋ, ẋ: given the action, it is an equation for the rods' derivatives across the force; given the rods, it fixes the action. Neither is on file.

**Verdict on momentum.** On file A3.4 leaves A: at still moments exactly (MOM-2), and with motion because the action at once of a moving part is not on file. It restricts A jointly with that action (MOM-3 (c)), excludes S0 outright, and fixes A under HYPOTHESIS S with MU-3a's grid. To the brief's question, whether momentum conservation on our own definitions gives an equation of the space–space kind: yes, once a part moves across the force: (E_A/(2C²f²))∂_i h(ẋ, ẋ) plus the motion-dependent part of the action at once of the part on the rest is zero, on the grid of the sum. It is an equation for the rods' derivatives with one unknown law in it. Nothing here is offered as a law to adopt: S and S0 are named hypotheses, and S0 is shown to fail.

### 5.2 Closed cycles

Every closed cycle of probes, light and rigid bodies in an arrangement whose every part is still returns every part to its place and its motion. In A's units the amount of a configuration (A3.1, A3.2: each part's energy read where it is, converted by the clock rate there, the energies of motion included) is a single-valued function of the configuration and the motions, for every rods; so every closed cycle returns zero, for h and for h_A alike. The rods decide which configurations of a rigid body are rigid, but a closed cycle of configurations still returns zero. RULERS_FROM_CYCLES Step 3: the cycles see the rods only through √(det h)h⁻¹df, which h_A keeps. **Leaves A.** GENERAL. (A path laid out by own-length instructions that does not return to its starting place is not a cycle: the energy it returns is the difference of f between two places, not energy from nothing.)

### 5.3 The build-up, carried out on the rods already there

**The reading (UNTRACED: an assistants' reading of msg_1244 and msg_1560, the brief's words "each added element's lending read on the rods already there").** The arrangement is built element by element; T7.2's inverse form, h⁻¹ = σ⁻¹ − V_k⊗V_k/C², is read with σ the rods already there: an element added at y changes the inverse rods at x only along its own line, δh⁻¹ = −K V⊗V, V = h⁻¹ν, in the labels in which the clock functional ρ̃ ↦ f(x) is written (the places kept from step to step). Its line ν is read as the direction in which the element changes df at x (δdf = c′ν); since h_A keeps the clock functional, δdf is the same for h and h_A.

**BU-1 (exact).** Let h and h_A both be such build-ups (sizes K and K_A). ã := h⁻¹ − h_A⁻¹ meets ã·df = 0 at every step (h_A⁻¹df = h⁻¹df). Its change along a step gives −K s V + K_A s V_A + c′ãν = 0, s = ⟨ν, h⁻¹df⟩, V_A = V − ãν, which is (K_A − K)s V + (c′ − K_A s)ãν = 0 (crax3 (B0), (B1)). Hence:
- an element whose line at x is across the force (s = 0, c′ ≠ 0) gives ãν = 0, so A has the eigenvector ν⊥ with eigenvalue 1; A is positive, symmetric, of det 1, so its eigenvalues are λ and 1/λ and both are 1: **A(x) = 1** (crax3 (B2a) to (B2c));
- an element with s ≠ 0 and a line not along the force: ãν lies across the force and V does not, so either ãν = 0 (A(x) = 1) or K_A = K and c′ = K s exactly (crax3 (B3a), (B3b)); the exceptional size K = c′/s has no bound as the force at x tends to zero at a fixed change c′ (B4), so it is not T7.2's lending, which tends to zero with the element's amount.

So, under this reading, two build-ups with one clock functional coincide at every place and every step at which one added element's line is across the force, or lends other than the exceptional size: **the build-up fixes A** (at most one member of the family is such a build-up). What it leaves is the size of each lending, K(x, y) (which distance of the element on the rods already there), with the requirements (T), (R), (U), (O) on the flow; whether a size meets them is not computed here. Two limits of the statement, said plainly. (i) If the labels may change from step to step, a rank-one change is not a statement at a place (a change of labels adds ∂ξ + ∂ξᵀ, any symmetric form at a place), and BU-1 does not apply; the labels kept are those of the clock functional, in which the family h_A itself is written. (ii) If the line is read instead as the gradient of the kernel of the rods already there, the two members' lines differ (their kernels differ), the identity holds with the two lines in place of one, and A = 1 does not follow at a place by itself: not computed. GENERAL over the reading's class (every arrangement, every build-up, every place).

The build-up also tends to A's flat rods as every amount tends to zero (each lending tends to 1), so under this reading ZS is excluded too (section 4).

### 5.4 Granularity

Granularity, as the author defined it (WORDS.md): the tensor field of G1 on the spin doublet, 𝖦_Q = (Q/2) sin θ dθ∧dφ; in general a projector onto the admissible configurations of a wave, acting on the Geometry of each space. The library's object file lists as "Not defined here: a tensor of Granularity on M3,1". What Granularity says on M3,1 on file is MS (26), a floor on the displacement between successive collapse configurations of one pattern "measured on one observer's registered rulers" (GRN-20): a condition on patterns in own lengths, met for every rods; and ε, which converts as an amount of energy (f·ε): the clock only. **Leaves A.** What would read A: a Granularity tensor on M3,1 whose components come from the rods across the force; none is on file.

### 5.5 The Collapse's odds (Part II, Difference 3)

The odds of option i are p_i w_i/Σ_j p_j w_j with the local factor w = √det h (Difference 2 (b), ODDS_GENERAL 2.1); the force is the offset centre(p, w) − c = Cov_p(x, w)/E_p[w] (Difference 3 (b)). det h_A = det h, so for given shares on the places the odds and the offset are the same for every A. The local factor 1/f is derived on the class hw of `joined_rods_from_bridge` (h = 1 + (Γ² − 1)n⊗n in the grid of a family in free motion); h_A is outside that class for A ≠ 1 but has the same √det h. **As a requirement: leaves A.** **As an observation it reads A.** For shares Gaussian on the places with covariance σ²h⁻¹ (a wave round in own lengths; a reading), the σ² term of the offset is σ²h⁻¹∇w/w, the same for h_A when ∇w is along df; the σ⁴ term reads h⁻¹ across the force, through the Hessian of w across the force contracted with h_A⁻¹ − h⁻¹, and differs wherever that contraction is not zero (crax3 (O1a), (O1b)). The step from an offset to an acceleration rests on P-TICK2, P-SPREAD-TICK and P-LOCAL-READ, each UNTRACED (Difference 3 (b); its fourth consequence in (a)), so this is a reading of A, not a requirement.

> **TOY CALCULATION (not load bearing).** This is a toy calculation to help explain the general statement above. It is not load bearing and is not required for the proof. In an h-orthonormal frame with ∇w along df, w₀ = 1, the Hessian of w the projector on one direction across the force, no third derivative, and A with eigenvalues 2 and 1/2 on that direction and the other: the σ⁴ term of the offset for h minus that for h_A is −1/4 along the force (crax3 (O1b)).

### 5.6 What the left is, after the tests

On file, nothing fixes A: RAX-4 stands, with A3.4 at still moments, every closed cycle, Granularity and the Collapse's odds added to its list. Two routes read A and fix it with one statement more: A3.4 once a part moves across the force, with the law of the action at once of a moving part on the rest (fixed under S with MU-3a's grid; S0 excluded); and the build-up read on the rods already there (fixed under that reading; its lending size left). The second is an assistants' reading of the author's method; the first is the conservation of momentum, an axiom, joined to a law not on file. So, on file, the integral of f · dr with the requirements on file fixes everything §3.4 lists as fixed, and the division across the force only together with one of these statements; the nearest route on file to closing it is the conservation of momentum with parts in motion. That is stated as what is not yet understood, never as a law to adopt.

---

## 6. Check 4: the anchor statement

The derivation, §6: "An observation that fixes it. At every place, the trace-free across part of the gradient of the holding acceleration ..., divided by g, is σ; with σ at every place, A follows by RAX-0". Against the approved definition (WORDS.md, msg_1567): an anchor is an observation r, entering as its constraint c_r, used to fix a part π that the other constraints C₀ leave open: π(A(C₀ ∪ {c_r})) is one point. With π_𝔞 := A of the arrangement 𝔞 observed, place by place, the accelerometer readings fix π_𝔞 (RAX-0, with f, g and law (T) given): it fits. The part that is not yet understood, though, is the relation between the content and A at a finite amount, a part of the structure b (the Geometry's law for the rods across the force). For that part, observations of A in arrangements are constraints used to choose among candidate relations (WORDS.md, "anchor": the use of an observation that chooses the structure, not the one that fixes its numbers), and no candidate relation with constants to fix is on file. The derivation should say which π it fixes. Instruction 10 of PHYSICS_RULES (never a law to adopt): nothing is worded as a law to adopt ("Nothing is offered to close it"; "No statement here is put forward as a law of the theory to be adopted"): confirmed by reading §§0, 6, 11. Two more observations read A (section 5): the momentum the rest takes up from a part moving across the force, and the offset of a finite wave round in own lengths. Correction K-7. Also the paths of light (the straightest paths of h/f²): right.

---

## 7. Check 6: instruction 9 both ways, words, quotations, the gate, the takeaway test

**Written stronger than the mathematics shows.**
1. §0 item 1, §3.3 (iv), §5, §6's alarm check, §11: the "no" without its UNTRACED requirements (section 4). K-1, K-5, K-8, K-9, K-13.
2. §3.1 (i): "A composition that is an integral over the content therefore gives rods that are a function R(Q)" (section 4). K-2, K-3.
3. §5: the integration's limit labelled as the author's (section 2). K-4.

**Written weaker than the mathematics shows, or a result left out.**
1. §0 item 5 and §6 list the requirements that leave A and omit the one that reads it: A3.4 with a part moving across the force (section 5.1). What the omission assumes without saying so: the textbook habit of keeping momentum's balance out of the rods' equations (in the textbooks the term ½∂_i h_jk T^jk is taken up by something that is not a body, his (8) and (8a), an IMPORT per Test 3). On our definition the term has to be taken up by bodies, at once, and so it carries the rods across the force. K-6, K-12, K-14, K-15.
2. The build-up read on the rods already there, which the derivation tests only for one point amount at the centre (RAX-3 (ii)), fixes A under its reading (section 5.3). K-6, K-12.
3. The observation that decides between ZS and every composition (section 4) is left out of §0 and §6. K-1, K-5, K-9.

**Words.** `check_words.py` on the derivation: 0 in our own sentences, 4 in names, 9 inside the author's quoted words. `check_hedges.py`: 0. Read by hand for the words of WORDS.md the checker does not list: none in our own sentences. On the derivation with every correction of section 10 applied (a scratch copy outside the repository, `crax4_corrections_check.py`): `check_words.py` 0 in our own sentences; `check_hedges.py` 0; `check_numbers.py` APPROX 0, CHOICE 1, VALUE 7, the same hits as before the corrections (the corrections add none). On this file: `check_words.py` 0 in our own sentences (4 in names); `check_hedges.py` 0. The one quotation of the author in this file (msg_1244, section 2) is in the archive word for word (found by `grep`; `check_quotations.py` pairs the quotation marks of short quoted words such as "Old:" across lines and lists only stretches of our own text).

**Quotations.** `check_quotations.py` against `GR-Dec 3\chris_words`: every quotation found except msg_641; against `wp10_gr\chris_words_2026-11-12`: msg_641 found, word for word, at line 5 of the archived file, as §1 quotes it; msg_712's "1. ye." found (line 3). Every other stretch listed is between two quotation marks of our own text (table cells, the alarm check, section 9's search words, section 12), read one by one. msg_1577's question, as the archive records it, is the one §1 restates.

**The gate.** G1 to G7 as §9 states them: RAX-0 to RAX-4 GENERAL (RAX-1 (ii) over its class; the closed form over every arrangement symmetric about a line; RAX-3 (iv) over R4's class). G4: `check_L.py` finds one mention of L, next to the no-difference sentence. G8: N = 5, S = 0, T = 0 as stated; W = 1, a worked example requested by the coordinator's brief: G8 asks the author's yes to each worked example by name, and none is on file, so it is flagged to him (K-11); it carries nothing and its numbers are right (section 3). This check adds N = 4 general results (MOM-2, MOM-3 with (a) and (b), BU-1, the class statement of RAX-2's form), S = 0, W = 0, T = 2 toy calculations (sections 4 and 5.5, each boxed as PROOF_GATE 5a asks, listed to the author). `check_numbers.py` on the derivation: APPROX 0, CHOICE 1, VALUE 7 (§12.1 says VALUE 5: the two in its tokens line were added after its run). K-10.

**Addition A: the takeaway test.**

| Place | A reader concludes | Against the differences list (Part I) | Result |
|---|---|---|---|
| Header: "Nothing is set beside Einstein's equations while deriving (msg_1190)" | nothing about the textbooks' statement | nothing to weaken | passes |
| §2.1, P4, P5: "special relativity at a place (IMPORT, reduced)" | one textbook relation enters at a place, labelled | labelled, not defended | passes |
| §6, §7: "No unreduced IMPORT, no law of general relativity ... no fixed amount carried between observers" | the textbook objects are not premises | as the list asks | passes |
| §8: "That premise does not hold for the arrangements this item concerns ... with one fixed number in every observer's law not even the time–time equation for empty space has a solution around a nonzero amount, for every arrangement and every rods (Document 7, (3)) ... the textbooks' field equations are no source of the rods across the force either. The burden is on that premise." | the textbooks' field equations do not supply the rods across the force for arrangements with a force between places, and fail outside their circumstance | the list: "his field equations applied to arbitrary arrangements" hold only inside those circumstances; WATERING_EXAMPLES item 1 | passes |
| §11: "None of this rests on general relativity, on paper 1 or on an unreduced import." | the textbook objects carry nothing here | as the list asks | passes |
| This check, section 5.1: the term ½∂_i h_jk T^jk taken up by bodies at once | the textbooks' balance of momentum holds it in something that is not a body; ours does not | Test 3 (GR_PROMPT 3b) | passes |

---

## 8. The premise of general relativity this touches (named; nothing compared)

The derivation names it in §8, and it passes (section 7). This check adds one premise, at the step of section 5.1: that the balance of momentum may hold the term ½∂_i h_jk T^jk of the momentum of moving and stressed bodies in something that is not a body (his (8) and (8a) of 25 November 1915; Test 3: an IMPORT). Ours rejects it: every change acts at once and only bodies hold momentum, so a part moving across the force hands that term to the rest of the arrangement at once, and the rods across the force enter the balance. The observation that could decide: the momentum the rest of an arrangement takes up from a part moving across the force, against its rate (E_A/(2C²f²))∂_i h(ẋ, ẋ). Nothing is compared.

---

## 9. Strengthenings and narrowings, named

**Narrowings (instruction 9: each said here in so many words).**
1. The "no" to the round-across reading (§0 item 1, §3.3 (iv), §6, §11): its mathematics stands; its exclusion of ZS is now stated with the requirements it needs, (V) and (K) near the places where the forces cancel, or the composition (or build-up) reading elsewhere, each UNTRACED. Why: those are its premises (section 4). What a reader still has: the theorem RAX-1 (ii), the limit and λ of RAX-1 (iii), and an observation that decides.
2. RAX-2's form R(Q): narrowed to compositions by matrix operations on the lending matrices (section 4). This makes the item left larger outside that class.
3. §5's label of the integration's limit: from HINT to UNTRACED as a requirement (section 2).

**Strengthenings.**
1. The left is narrower than written: A3.4 reads A as soon as a part moves across the force (MOM-3), excludes S0 with R4's round rods, and fixes A under HYPOTHESIS S with MU-3a's grid; the build-up read on the rods already there fixes A under its reading (BU-1).
2. RAX-4's list extended: A3.4 at still moments, every closed cycle, Granularity and the Collapse's odds leave A (sections 5.1, 5.2, 5.4, 5.5).
3. An observation decides between ZS and every composition: the own lengths across the force near bodies of small amount (section 4); two more readings of A: the momentum taken up from a part moving across the force, the offset of a finite wave.
4. RAX-1 (iii)'s closed form recomputed for unequal point amounts; the worked example's digits confirmed to the last.

**Labels changed.** §5's row "the integration's limit": UNTRACED as a requirement. No result is weakened by a label.

---

## 10. Corrections

Each "Old:" text occurs exactly once in `DERIVE-RULERS-ACROSS.md` at its turn (checked by `crax4_corrections_check.py`); applied in the order given.

**K-1** (§0 item 1: what the exclusion rests on).

Old:
```text
Two general results exclude that roundness as the arrangement's.
```
New:
```text
Two general results exclude that roundness as the arrangement's, each together with a requirement that is an assistants' reading (UNTRACED): (a) with a value and continuity of the rods at the places where the forces cancel, (V) and (K); (b) with the reading that the arrangement's rods are a composition of the elements' lendings on A's rods, continuous in the lendings (`CHECK-RULERS-ACROSS`, section 4). The observation that decides: the own lengths across the force near bodies of small amount, where the round-across reading departs from the flat rods by the factor λ below, which does not tend to 1 as the amounts tend to zero.
```

**K-2** (§3.1 (i): the class of R(Q)).

Old:
```text
A composition that is an integral over the content therefore gives rods that are a function R(Q) at each place (with the force direction too, R(Q, ν));
```
New:
```text
A composition that depends on each element only through its lending matrix L_k = q_k n_k⊗n_k, by matrix operations symmetric in the elements (C1 and C2 among them), therefore gives rods that are a function R(Q) at each place (with the force direction too, R(Q, ν)): every product of distinct lending matrices sums to the same product of Q, and every term in which one element enters twice tends to zero. A composition whose pair terms read the angle between two elements' lines otherwise than through tr(L_j L_k) gives, in the limit, an integral over pairs of elements that is not a function of Q (`CHECK-RULERS-ACROSS` crax1 (R2e) to (R2g));
```

**K-3** (§3.1, "What route (a) gives").

Old:
```text
the part of R on every other Q (how lendings along different lines combine) is the item left,
```
New:
```text
the part of R on every other Q (how lendings along different lines combine) is the item left, within the class of (i); for compositions outside it, the item left is the whole functional of pairs of elements (and of more), not only R off one line,
```

**K-4** (§5, the row of the integration's limit: its label).

Old:
```text
as a requirement on every reading it is the author's cluster method itself (msg_1244, HINT)
```
New:
```text
as a requirement on the arrangement's rods it is UNTRACED: an assistants' reading of msg_1244 (HINT), whose words name the cluster at each step, not this limit
```

**K-5** (§5, "What the audit finds": the exclusion of ZS).

Old:
```text
Without (V) and (K), ZS still is not the integration's result: its rods do not tend to the flat rods as the amounts tend to zero.
```
New:
```text
Without (V) and (K), ZS still is not the result of any composition of the lendings: its rods do not tend to the flat rods as the amounts tend to zero. That the arrangement's rods are such a composition is an assistants' reading (UNTRACED as a requirement; row above); the observation that decides is the own lengths across the force near bodies of small amount, where ZS departs from the flat rods by the factor λ of RAX-1 (iii), which does not tend to 1 as the amounts tend to zero.
```

**K-6** (§0 item 5: the other requirements, and the two that read A).

Old:
```text
and admissible A other than 1 exist wherever the shear is not zero (RAX-4).
```
New:
```text
and admissible A other than 1 exist wherever the shear is not zero (RAX-4). The other requirements on file leave it too (`CHECK-RULERS-ACROSS`, section 5): the conservation of momentum (A3.4) at every moment at which every part is still reads only f, df and h⁻¹df, which h_A keeps; every closed cycle returns zero for every rods; no tensor of Granularity on M3,1 is on file; the Collapse's odds read the rods through √det h, which h_A keeps. Of the routes on file, these read A and fix it with one statement more. (i) A3.4 with a part moving across the force: its rate on the grid of the sum carries (E_A/(2C²f²))∂_ih(ẋ, ẋ) (law (L), PATHS_DERIVATION step 6; E_A the part's amount in A's units, ẋ its velocity on the grid), which h_A changes, and A3.4 hands it at once to the rest of the arrangement, through a part of the action at once of a moving part that depends on its motion; that action is not on file. If it depended on the moving part only through its place and its amount, A3.4 would need rods constant on that grid, which R4's round rods are not; if it depends on it only through its place, its amount and its speed (a HYPOTHESIS, not on file), A3.4 needs rods conformally flat on that grid, which R4's round rods are, and on a grid fixed up to affine maps (DERIVE-MOMENTUM-UNITS MU-3a, on its hypotheses) at most one member of the family is: A is fixed. (ii) The build-up read with each added element's lending on the rods already there (an assistants' reading, UNTRACED), in the labels of the clock functional, with each element's line the direction in which it changes the force: such build-ups that share their clock functional coincide wherever an added element's line is across the force, or lends other than one exceptional size, which has no bound as the force tends to zero; under that reading A is not free, and what is left is the size of each lending.
```

**K-7** (§6: the anchor).

Old:
```text
**An observation that fixes it.**
```
New:
```text
**An observation that fixes it, in the arrangement observed.** In the approved definition of an anchor (WORDS.md), the part this observation fixes is A of the arrangement observed, place by place. The relation between the content and A at a finite amount, which is what is not yet understood, is a part of the structure; observations of A in arrangements are constraints that choose among candidate relations (WORDS.md, "anchor": the use of an observation that chooses the structure, not the one that fixes its numbers), and no candidate relation is on file. Two more observations read A (`CHECK-RULERS-ACROSS`, section 5): the momentum the rest takes up from a part moving across the force, and the offset of the Collapse's odds for a wave of finite spread round in own lengths.
```

**K-8** (§3.3 (iv): the answer, with its premises).

Old:
```text
What the step's point amount carries across is its share of the force, not the roundness of its sphere.
```
New:
```text
What the step's point amount carries across is its share of the force, not the roundness of its sphere. The exclusion of ZS as the arrangement's rods needs, besides the mathematics, one of these assistants' readings (UNTRACED): a value and continuity of the rods at the places where the forces cancel, (V) and (K); or that the arrangement's rods are a composition of the elements' lendings on A's rods, continuous in them, or a build-up of them on the rods already there (`CHECK-RULERS-ACROSS`, sections 4 and 5.3). The observation that decides: the own lengths across the force near bodies of small amount.
```

**K-9** (§6, the alarm check).

Old:
```text
on premises with no IMPORT beyond the reduced one and no UNTRACED premise except where named (the theorem RAX-1 (ii) rests on law (T) and mathematics only).
```
New:
```text
on premises with no IMPORT beyond the reduced one. The theorem RAX-1 (ii) rests on law (T) and mathematics only; its use to exclude ZS needs (V) and (K), UNTRACED; RAX-1 (iii) excludes ZS only together with the reading that the arrangement's rods are a composition of the elements' lendings on A's rods (UNTRACED as a requirement; DERIVED as a property of every such composition). Without those readings nothing on file excludes ZS; the observation that decides is the own lengths across the force near bodies of small amount (`CHECK-RULERS-ACROSS`, section 4).
```

**K-10** (§12.1, `check_numbers.py`).

Old:
```text
CHOICE 1 and VALUE 5, all six inside the WORKED EXAMPLE box of section 3.3 (its heading and its 50-digit values), the box reported under G8;
```
New:
```text
CHOICE 1 and VALUE 7: six inside the WORKED EXAMPLE box of section 3.3 (its heading and its 50-digit values), the box reported under G8, and two in the tokens line of this section (estimates of tokens, not physics);
```

**K-11** (§9, G8: the worked example).

Old:
```text
worked examples W = 1 (the box of section 3.3, requested by the brief, listed to the author);
```
New:
```text
worked examples W = 1 (the box of section 3.3, requested by the brief, listed to the author; PROOF_GATE G8 asks the author's yes to each worked example by name, and none is on file: it stays marked WORKED EXAMPLE, carries nothing, and is brought to him);
```

**K-12** (§6, "What it is not").

Old:
```text
It is not a requirement's choice: RAX-4.
```
New:
```text
It is not a requirement's choice: RAX-4; nor is it fixed by A3.4 at a moment at which every part is still, by any closed cycle, by Granularity or by the Collapse's odds (`CHECK-RULERS-ACROSS`, section 5). A3.4 reads it as soon as a part moves across the force, through the part of the action at once of a moving part on the rest that depends on its motion, which is not on file; under the build-up reading with each lending on the rods already there it is not free (the same section).
```

**K-13** (§11, for the author: the answer and its premises).

Old:
```text
You asked whether the roundness of each step's point amount across the force is the arrangement's at that place; the integration answers it, and the answer is no.
```
New:
```text
You asked whether the roundness of each step's point amount across the force is the arrangement's at that place; the integration answers it, and the answer is no, on requirements that are our readings, not your words: either that the rulers have a value and are continuous where the forces cancel, or that the arrangement's rulers are what adding up the points' lendings gives, so that they become flat as every amount goes to zero. A measurement of lengths across the force near bodies of small amount would decide it directly.
```

**K-14** (§11, the requirements, momentum added).

Old:
```text
every requirement we have (division, order, law (T), R4, a region with no force, a value, continuity, the cycle) is met by a whole family of choices; an observation of the shear fixes it place by place.
```
New:
```text
every requirement we have (division, order, law (T), R4, a region with no force, a value, continuity, the cycle, momentum while everything is still, Granularity, the odds of the Collapse) is met by a whole family of choices; an observation of the shear fixes it place by place. Momentum does see it once something moves across the force: a body moving across the force changes its momentum by a term that depends on how the rulers across the force change from place to place, and since every change acts at once and only bodies hold momentum, the rest of the arrangement takes that term up at once; how a moving body acts on the rest at once is not yet on file, and with it momentum would give an equation for the rulers across the force. And if each added point's lending is read on the rulers already there, the division across the force is no longer free; what is left then is how large each lending is.
```

**K-15** (§5, a row for momentum after the cycle's row).

Old:
```text
| The cycle (R4's C1) | A3.1, A3.2, R4 statement 5 | DERIVED | No: f and W are kept |
```
New:
```text
| The cycle (R4's C1) | A3.1, A3.2, R4 statement 5 | DERIVED | No: f and W are kept |
| Momentum (A3.4) | the axioms page; law (L) (PATHS_DERIVATION step 6, DERIVED on R, HINT, msg_1243); MU-1, MU-3 (DERIVE-MOMENTUM-UNITS, CHECKED AND FIXED) | DEFINITION (the axiom); the rest as named | Not at a moment at which every part is still (only f, df and h⁻¹df enter, and h_A keeps them). With a part moving across the force it reads A through (E_A/(2C²f²))∂_ih(ẋ, ẋ), joined to the action at once of a moving part on the rest, which is not on file (`CHECK-RULERS-ACROSS`, section 5.1) |
```

---

## 11. Doubts for the author; tokens; files

**Doubts for the author, one at a time, each answerable by number.**
1. The answer "no" to your question rests on one of two readings that are ours, not your words: that the rulers have a value and are continuous where the forces cancel, or that the arrangement's rulers are the sum of the points' lendings, so that they become flat as every amount goes to zero. Is either of them what you mean by doing the integral over the cluster of point amounts? (Asked as what your words mean, not as a law to adopt.)
2. Momentum: when a body moves across the force, its momentum changes by a term set by how the rulers across the force change from place to place, and the rest of the arrangement has to take that term up at once. Does a moving body act on the rest at once through its speed only, or also through the direction it moves? If through its speed only, the mathematics fixes the division across the force; if through its direction too, the division and that action fix each other.
3. The worked example (equal point amounts on a line, 50 digits) was requested by our brief, not by you by name; the gate asks your yes for each worked example. Keep it?
4. Listed to you, as the gate asks: this check carries two toy calculations, each boxed and not load bearing (section 4: lendings along the axes and along a tetrahedron's directions; section 5.5: the offset of a finite wave at one witness).

**Tokens.** Not known exactly. Estimated about 0.35 million: about 0.25 million read (the instructions and WORDS about 45 thousand; the derivation, its brief, its scripts and outputs about 40 thousand; `DERIVE-RULERS-GENERAL-RULE` and its check about 65 thousand; RULERS_BY_POINT_AMOUNTS sections 0 to 7B about 30 thousand; the momentum derivation, PATHS, Part II's differences and the Granularity file at the parts named about 25 thousand; tool output the rest) and about 0.1 million written (this file, four scripts, reasoning).

**Files.** In `TR\docs\object-geometry\reviews\`:
- `CHECK-RULERS-ACROSS.md` (this file).
- `CHECK-RULERS-ACROSS_work\crax1_recompute.py`, `crax1_recompute_output.txt`: (R0) RAX-0 with a general γ; (R1) the theorem, a witness on rods that are not flat, λ for unequal amounts by quadrature, the worked example's digits; (R2) the continuum limits and the class of R(Q); (R3) route (b); (R4) RAX-4's example. 27 of 27 True.
- `CHECK-RULERS-ACROSS_work\crax2_momentum.py`, `crax2_momentum_output.txt`: (M1) law (L) from the free paths; (M2) to (M4) what A3.4 reads; (M5), (M6) R4's round rods curved and conformally flat; (M7) at most one conformally flat member; (M8) still moments. 13 of 13 True.
- `CHECK-RULERS-ACROSS_work\crax3_buildup_odds.py`, `crax3_buildup_odds_output.txt`: (B0) to (B4) the build-up identity and its cases; (O1) the Collapse's offset to σ⁴. 10 of 10 True.
- `CHECK-RULERS-ACROSS_work\crax4_corrections_check.py`, `crax4_corrections_check_output.txt`: every "Old:" text found once at its turn; the words and hedges of the corrected scratch copy.

No other file was changed.
