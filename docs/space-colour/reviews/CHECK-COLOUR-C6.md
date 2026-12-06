STATE (Sun 6 Dec 2026, written from 01:55 PST by `date`; work from 01:32): DONE, the one independent check of `docs\space-colour\derive\DERIVE-COLOUR-C6.md` (SHA-256 `ed328d0a…d1fa1`, the state line of 01:25). Verdicts on 17 statements: 9 AGREE, 6 AGREE AFTER CORRECTION, 2 DOES NOT AGREE (each with its computation); 34 corrections (C1 to C33, with C9a and C9b), every old text found exactly once in the derivation by script. Recomputed with my own script (`check_c6.py`, 26 checks, exact: fractions and sympy integer ranks, ALL PASS) and my own Lean (`CheckColourC6.lean`, 7 theorems, exit 0, no warning, no `sorry`, `propext`, `Classical.choice`, `Quot.sound` only), in `LEAN\patterns_codex2\check_colour_c6\`, compiled with `lake -d LEAN\patterns env lean`; copies of the scripts in `reviews\check_colour_c6_scripts\` beside this file. The deriver's Lean (SHA-256 `e88420cb…f566`, as it states) compiles again from a copy, and its script reproduces its output byte for byte. Text checks (`GR-Dec 3\project\tools\`, 01:59 PST): `check_words.py` 0; `check_numbers.py` APPROX 0, CHOICE 24 and VALUE 16, each read (labels, the approved row, the counterexample classes, test ranges, the observations carried from DEF C-1). PROOF_GATE.md and PREMISE_RULE.md read whole; THEORY_COMMON lines 40 to 54 (the archives) and sections 3 to 7 read; GR_PROMPT.md not read (no clock rate, gravity or causal boundary enters this check). NEXT: the controller places the corrections (one edit round), then T3 freezes section 8. No `lake build`; no root, no SPEC, no page and nothing in the deriver's folder written.

# CHECK-COLOUR-C6: the independent check of DERIVE-COLOUR-C6

Template T1 of `specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), by T2 of `specs\THEORY_STEP_BRIEFS.md`, with the standing addition of 6 December, 00:13 (Section 9 below). Checker: Claude (Opus); I did not write the derivation.

**Read, with versions.** The derivation whole; `DeriveColourC6.lean`, `c6_checks.py` and its output whole. `FREEZE-GEO-DEFS.md` as corrected (SHA-256 `56501232…222b`, 367 lines) sections 1 and 2 whole, `FREEZE-GEO-DEFS.md.before_fix` lines 79 and 263; `FreezeGeoDefs.lean` as corrected (SHA-256 `5b0a0a05…079f`) lines 165 to 284 and 720 to 810; `CHECK-FREEZE-GEO-DEFS.md` lines 85 and 153; `reviews\FIX-FREEZE-GEO-DEFS_HANDBACK.md` whole (written 01:40). `AXIOM_STANDING_WAVES_v0.5.md` lines 1 to 96. `DEFINITIONS_ATTRIBUTES_v0.1.md` lines 148 to 177 and 449 to 476. `SELECTORS_v0.1.md` lines 15, 21, 361 to 376. `OBSERVATIONS_v0.1.md` rows OC-1, OC-6, OC-10, OC-11, OC-37 to OC-39. `AUDIT_B_collapse_geometry.md` lines 255 to 274; `AUDIT_C_particles_forces.md` by search. `SEQ_AUDIT_quarks_strong.md` line 67. `TripsTargets.lean` lines 1 to 88; `Confinement.lean` lines 1 to 130; the statements of `electricThirds`, `separatedElectric` and `colour_closings` printed by Lean. `GeneralBatch2.lean` lines 505 to 530 (`line_count_iff`). `A3_AND_P0_v0.6.md` lines 1 to 10. `space-colour\SPEC.md` lines 16, 23, 48, 60, 76, 86 to 96. The author's archives: msg_1047, msg_1057, msg_1069 to msg_1071, msg_937, msg_1045, msg_112, msg_490, msg_697, msg_887, msg_888, msg_1223, read whole; eleven further quotations found by `git grep -F`. About 0.45 MB in all.

Words. *𝔔*: the quadratic class of the corrected c2 (QUAD, UNTRACED). *The approved row*: colour's row of the approved table of dimensions (msg_1070), one real value on a one-dimensional carrier, typed in c5's `approvedLine` as `scalar7 .colour = ℝ`, `values7 .colour = ℝ`. *T1, T2, T3*: the three readings of one trip on a turn that returns the wave times −1 (Section 1, test 4).

---

## 0. Verdicts

| # | Statement (the derivation's section 0, and the brief's items) | Verdict |
|---|---|---|
| 1 | No observation on file selects the colour Form; every Form of c2's class meets everything on file | **AGREE AFTER CORRECTION** (C8, C9a, C9b): exact on D-SPACE for every Form of the corrected c2; on D-JOINT the inventory omits the forward maps that take each whole's colour multiplier, and the statement holds there for every two Forms whose multiplier takes every phase (C0 and C+ among them), not shown for a Form with a constant multiplier |
| 2a | `select_form_colour` (i): every real loop meets the four targets | **AGREE** (Lean compiled again; my exhaustive check) |
| 2b | (ii) a zero reading closes on the circuit with its own return exactly when the return is +1 | **AGREE** (on TRIP-SIGN for the return −1, as the docstring says; C30 adds that to the words of Section 8) |
| 2c | (iii) and `twisted_ne_periodic`: C0 and C+ are two Forms (ratios 1 : 3 : 5 against 1 : 2 : 3); C0 sufficient, not unique | **AGREE AFTER CORRECTION** (C30): the conclusion agrees; the words of (iii) in Section 8 claim "one Form exactly when", and the Lean proves "one harmonic set exactly when" |
| 3a | On READ-TURN the one turn of C0 is the circuit, unique up to direction and rate; the common phase and the time evolution are never turns | **AGREE** on READ-TURN (the second part holds by READ-TURN's own definition, Section 1, test 4) |
| 3b | 2J_C ∈ ħℤ | **AGREE AFTER CORRECTION** (C10 to C12): it holds under every reading of one trip, not only on the derivation's; the derivation attributes it to "the axiom" with an unlabelled premise (TRIP-CLOSED) |
| 3c | With TRIP-SIGN, J_C ∈ ħ(ℤ + ½), and no wave with J_C = 0 stands alone | **AGREE** (on D-SPACE) |
| 3d | III-14's J_C ∈ ħℤ "is the closing of no closed turn" | **DOES NOT AGREE**: it is the closing on T1, the approved math read with the circuit as the turn and its sign outside the trip's factor (`trip_readings`; C10 to C15, C32) |
| 4a | On the electric space READ-TURN gives exactly TURN-Q | **AGREE** (K_Q's carrier has no isometry flow; its values' flows are the rotations of the plane) |
| 4b | READ-TURN "passes the one test on file" | **AGREE AFTER CORRECTION** (C16): it passes, and so do other readings that give colour a different answer; the test excludes only "the common phase reads charge" |
| 4c | Without READ-TURN, the closed cycles are a rank-three lattice Λ; `ColourTurn_goal`'s five disjuncts are incomplete | **AGREE** for the three commuting flows named (Lean again; exhaustive on 60,025 triples; (1, ½, 0) is closed and its factor is none of the five) |
| 5 | Triality and the lone-third exclusion come from the electric space for every colour Form | **AGREE AFTER CORRECTION** (C22, C23): proved on D-SPACE (`electric_thirds`, `separated_electric` take no colour argument; standard axioms only); on D-JOINT not for every colour Form (the derivation's own Step 6) |
| 5′ | No statement on file gives C0 three of anything | **AGREE** |
| 6a | On C0 the independent exchanges number 0, 3 (4 with the level's phase) or 1, never 8 | **AGREE**, recomputed exactly; and a stronger general statement holds (C19, C20): never 8 on every Form of 𝔔 with the approved row |
| 6b | Eight needs ℂ³ values with a kept complex structure and volume form, which c2's class does not hold | **DOES NOT AGREE** (C17, C18, C21, C22, C24 to C26): under X-level eight occurs inside 𝔔 with real values (three real values on an interval; one real value on a two-sphere at ℓ = 1); the corrected c2 holds ℂ³ values with the complex structure as its own datum (𝕜 = ℂ), and a volume form through its action slot (an action kept exactly by SU(3), dimension 8) |
| 7 | B-2's test, as worded, cannot select a colour Form | **AGREE** (D07's quotation found at `SEQ_AUDIT_quarks_strong.md` line 67) |
| 8 | Step 8 (iii), curvature | **AGREE AFTER CORRECTION** (C27 to C29): the conclusion stands; the reading of the author's word "curvature" as the carrier's metric curvature is not his (msg_490) |

---

## 1. The brief's six tests

### Test 1. Which c2 class was used

**The derivation used the c2 of before the correction.** Its Section 3 writes the Form as "(K, μ, V, 𝒜, 𝔮, (e_j, λ_j), 𝖪, d, r, k_τ, 𝒥)" with "V a finite-dimensional real inner-product space" and the action "S = (𝖪/2)∫dτ[‖u̇‖² − (d/r)²𝔮(u, u)]": the tuple of `FREEZE-GEO-DEFS.md.before_fix`, with the clock slot k_τ that CHECK-FREEZE-GEO-DEFS's C3 found DOES NOT AGREE. Its Step 7 quotes FREEZE-GEO-DEFS 1.3 (8): "A selector that returned a Form outside the class would need c2 widened"; that sentence stands only in `.before_fix` (line 79); the corrected 1.3 (8) reads "c2 is the class of every action ℒ(φ, φ̇); the quadratic class 𝔔 is the one every Form on file instantiates, ... c2 decides no selector." The times agree: the derivation was written from 01:03; the check of the freeze was written at 01:20 and the freeze corrected from 01:20 (its Lean in place 01:36, the hand-back 01:40).

**What the corrected class holds** (FREEZE-GEO-DEFS 1.1 and `FreezeGeoDefs.lean` lines 185 to 241):
- **ℂ³ values: yes.** `InternalForm (𝕜 K V)` takes `[RCLike 𝕜]` and any finite-dimensional inner-product space V over 𝕜; 𝔔 (`QuadraticForm 𝕜 K V`) likewise. 𝕜 = ℂ, V = ℂ³ is a member. Not on the approved line: c5's `approvedLine` types colour as `InternalForm ℝ ℝ ℝ` (`scalar7 .colour = ℝ`, `values7 .colour = ℝ`, "the approved table, msg_1070"). The general c5 `Geometry` takes `scalar a` and `values a` free.
- **A kept complex structure: yes, as the class's own datum at 𝕜 = ℂ.** 𝒜 is a `Submodule 𝕜`, 𝔮 is Hermitian and sesquilinear (`grad_conj`, `IsSpectral.grad_smul`), and the pairing is ℂ-valued. The maps of V that keep its (ℂ-valued) inner product are the unitary ones (with the antiunitary ones), so the value maps in the identity component are U(3), dimension 9 (my C2, C5), with no further structure. In the derivation's words "with a kept turn of the values, U(3), 9" the turn is no longer an addition: it is c2's 𝕜.
- **A kept complex volume form: not in 𝔔; yes in c2, through the action slot.** In 𝔔 at 𝕜 = ℂ the action (𝖪/2)[Re⟨φ̇, φ̇⟩ − (d/r)² Re 𝔮(φ, φ)] is kept by every value map u ↦ e^{iα}u (𝔮 sesquilinear and Hermitian gives 𝔮(cφ, cφ) = |c|²𝔮(φ, φ)), so the kept group always holds the common value phase and is never SU(3) alone. Outside 𝔔 the action ℒ is a slot (`lagrangian : (K → V) → (K → V) → ℝ`): the action (𝖪/2)[‖φ̇‖² − (d/r)²‖∂_θφ‖²] + g·Re∫det(φ, ∂_θφ, φ̇)dμ on a periodic carrier with V = ℂ³ (or V = ℝ⁶ at 𝕜 = ℝ) is a member of c2, and the maps of V keeping its inner product and this action are exactly SU(3): dimension 8 (my C3 and C5: so(6) ∩ stab(Re Ω) = 8, u(3) ∩ stab(Re Ω) = 8, exact ranks; C4: stab(Re Ω) in gl(6, ℝ) is 16 = dim sl(3, ℂ), so Re Ω alone fixes the complex structure; Lean `re_det_kept_iff`: any 3 × 3 complex matrix U, unitary or not, keeps Re det(U·M) = Re det M for every M exactly when det U = 1). On the twisted carrier, where det of three values changes sign once round, the term Re[det(φ, ∂_θφ, φ̇)²] does the same with det U = ±1, whose identity component is SU(3).

**What changes in the "never 8" claim.** On C0: nothing. C0 is `formC`, a member of 𝔔 at 𝕜 = ℝ, V = ℝ; X-value = 0 for every action (O(1) is discrete), X-level = 4 (3), X-turn = 1. The general sentence changes: "eight needs ... a kept complex volume form on V, which is not a structure of c2's class" is false on the corrected c2 (the action slot holds one), and "with a kept turn" is c2's 𝕜, not an addition. Independently of the correction, the sentence is false under the derivation's own X-level (Test 3). What keeps colour from eight is the approved row (one real value on a one-dimensional carrier), not the class (C19 to C21).

Also changed by the correction: Steps 2 and 7 say "every Form of c2's class" where they use modes, levels or 𝔮; those exist only in 𝔔 (C1, C2, C6, C7, C17). READ-TURN's "keeping its measure and gradient form" becomes "keeping its measure, its admitted profiles and its action (on 𝔔 its gradient form)" (C6). The derivation's section 12 item 6 ("nothing here waits on it") no longer holds (C4).

### Test 2. Is "no observation on file selects the Form" exact

Each characteristic against `DEFINITIONS_ATTRIBUTES_v0.1.md` (DEF C-1, lines 159 to 172) and D-7 to D-9 (lines 449 to 451):

| | The derivation's words | On file, word for word | Forward map from a colour wave on file? |
|---|---|---|---|
| CL1 | "The Form supplies no production equation" | line 159: "The Form supplies no production equation, and the complete wholes that leave a colour event need the colour space's Granularity and Collapse" | none (D-7) |
| CL2 | "The colour Form supplies no production and detection equation, so no rate is a function of the colour reading" | line 160, the same words | none (D-7) |
| CL3 | "the Form gives no decay rate" | line 161: "the Form gives no decay rate and no equation τ = T_m" | none |
| CL4 | "the colour wave of a tagged whole (E2.P2.C) and the exchange sign of identical parts inside one whole" | line 162, the same words | none (D-8); arithmetic lower bound d ≥ 3 only, which C0 meets |
| CL5 | "the comparison G_C"; "own predicates are electric response, production and tracks" | line 163, both found | none (D-9); `empty_signal` by the fixture's definition |
| CB1, CB2 | "None known" | lines 171, 172: "None known", and no number of independently identified exchanges is known | not observations |

So on D-SPACE the statement is exact for CL1 to CL5. Three things on file are not in the inventory:
1. **The D-JOINT forward maps.** OC-6's own row (`OBSERVATIONS_v0.1.md` line 150) lists D-JOINT among its uses; under PRODUCT-RETURN "the six remaining multipliers must multiply to the inverse electric multiplier on the *same* preparation" (`Confinement.lean` lines 40 to 42); the derivation's own Step 6 says C0's factor "can supply the opposite phase of a third". So on D-JOINT the forward maps of OC-1, OC-6, OC-10 and OC-11 take each whole's colour multiplier, and Step 1's "Π_o takes no argument from K_C" does not hold there. What does hold: no observation on file gives the colour reading of a tagged whole (CB1), so a whole is admitted on D-JOINT exactly when some colour reading makes the product 1; for every Form whose colour multiplier takes every phase as its reading varies (C0 and C+ under each of T1, T2, T3; the factors e^{2πiJ/s}, −e^{2πiJ/s}, e^{2πi·2J/s} each run over the whole unit circle), the admitted set is the same. For a Form whose multiplier takes one value only (a Form with no turn) the admitted set differs; whether OC-10 or OC-11 then excludes it is not computed.
2. **`AUDIT_B_collapse_geometry.md` line 267** (GB-5): "Deciding: free fractional charge searches; the census J parities for the spin and colour turns." and OC-11's row: "the spin and colour turns (AUDIT_C, AUDIT_B)". An audit's proposal, UNTRACED; no forward map from a colour turn to the J parities is on file. It is the D-JOINT item above.
3. **`SEQ_AUDIT_quarks_strong.md` line 67**: "The census constraints choose the colour Geometry." The derivation read these lines and does not answer this sentence. It is an assistant's sentence (UNTRACED) and names no forward map; on D-SPACE the census rows' maps take no colour argument.

Verdict: AGREE AFTER CORRECTION (C8, C9a, C9b).

### Test 3. The three definitions of "independent exchanges"

Each is exact as written, and each value on C0 is right (exact ranks, my D1 to D5):
- **X-value** (maps of V keeping the action and any turn acting on V): C0, V = ℝ: O(1) = {±1} is discrete, so 0, for every action, inside 𝔔 or not. A nonlinear map f applied at each point keeps ‖u̇‖² only if f′ = ±1, and the constant shift breaks the return u(θ + 2π) = −u(θ); so 0 stands for continuous maps too.
- **X-level** (energy-keeping linear canonical maps of one level): sp(2g, ℝ) ∩ so(2g) = u(g), dimension g² (g = 1 to 4, exact). C0's levels are the bands |m| ∈ ℕ + ½, each with the two modes cos mθ, sin mθ: g = 2, so 4, and 3 without the level's common phase.
- **X-turn** (the group of maps of the Geometry, on READ-TURN): the rotations of the circle, 1.

**Is any definition chosen to give the answer?** On C0, no: each is a natural measure of the exchanges, none is shaped to the result, and the general statement of C19 shows all three stay at or below 0, 4 (3) and 1 for every Form of 𝔔 with the approved row (a connected one-dimensional carrier and one real value: O(1) discrete; with a measure that has a positive density, as every constructor's has, the modes of one level solve one linear differential equation with two derivatives on the carrier, whose solutions form a space of dimension two, so g ≤ 2; a connected one-dimensional carrier has at most a one-dimensional group of isometry flows). But the general sentence "Among the natural value groups, 8 occurs only as SU(3) on ℂ³" looks at X-value only. Under the derivation's own X-level, eight (su(3) = u(3) without the level's phase) occurs at every Form of 𝔔 whose levels hold three oscillators: three real values on an interval with fixed ends (modes √2 sin(kπy) e_i, i = 1, 2, 3: g = 3 on every level; my D4), and one real value on a two-sphere at ℓ = 1 (g = 2ℓ + 1 = 3; my D6). The derivation notes "X-level's g² − 1 = 8 also at g = 3 only" and says nothing of which Forms have g = 3. Neither needs complex values or a volume form. So the general sentence is not exact (C18). The per-level choice of X-level is stated; over all levels together the group is a product of U(2)s, of infinite dimension, also not eight.

### Test 4. Is READ-TURN the only reading

**The axiom's exact words** (`AXIOM_STANDING_WAVES_v0.5.md` line 16, the wording of msg_1047, the author's answer "yes"): "**Only standing waves exist.** A wave that makes trips round a closed turn of its Geometry exists only if its trips add in step. Otherwise it interferes with itself and cancels." Its math (line 18): "One trip multiplies the wave by e^(iA/s), with no loss. A is the trip's action (A = 2πJ for a turn with reading J), and s is the unit fixed by Planck's action. The wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s, with n an integer." The same file, "What this axiom does not settle" (lines 58, 65): "**Which turn reads an attribute** ... It is part of the space's Form, so it belongs to the space's selector" and "**A turn that returns the wave to σ times itself** (TRIP-SIGN): no result uses it with σ ≠ 1."

**READ-TURN is one reading of several**, at two places in the sentence:

(1) *"a closed turn of its Geometry"*:
- R1, READ-TURN: flows of point maps of the carrier and the values. On C0: the circuit.
- R2, the values alone: flows of maps of V keeping its inner product. On K_Q: the rotations of the value plane, TURN-Q, so it passes the electric test. On C0 (one real value): no turn, so the axiom puts no step on J_C.
- R3, the turn as the Form's own datum, chosen with the Form: c2's slot 𝒥 (FREEZE-GEO-DEFS 1.3 (4): "an argument of each of those instances") and AXW's "belongs to the space's selector". On K_Q it passes with TURN-Q as the datum; on C0 the turn is part of a selection that no observation on file makes (Test 2).
- R4, any closed cycle of the Form's commuting motions, with observation choosing (SEL-01's own method for TURN-Q): on C0 the lattice Λ (rank three for the three named flows; one generator per line if every line's own phase is a flow), with no observation on file to choose.

The electric test does not single out R1: R1, R2, R3 and R4 with its observation all give TURN-Q. It excludes only readings under which the common phase reads charge. R1 excludes the common phase by its definition ("acting alike on displacement and velocity"), and Lemma P is that definition on one mode; so the agreement with Q4 is not independent of the definition.

(2) *"one trip"*, on a turn that returns the wave times −1 (C0's circuit). AXW's own line 65 calls such a flow "a turn", and its math gives "A = 2πJ for a turn with reading J". Three readings, three lattices in one unit s = ħ (Lean `trip_readings`; my B1, B2):
- T1, once round with the sign outside the trip's factor (the approved math as written, with the circuit as the turn): J_C ∈ ħℤ (III-14's form);
- T2, once round with the sign inside (TRIP-SIGN, UNTRACED): J_C ∈ ħ(ℤ + ½);
- T3, the least run that returns the wave unchanged (call it TRIP-CLOSED, UNTRACED; the derivation's Step 2 (vi), labelled there "AXIOM"): 2J_C ∈ ħℤ.

T1 and T2 are disjoint, each implies T3, and T3 holds exactly when T1 or T2 holds. So **2J_C ∈ ħℤ holds on READ-TURN under every reading of one trip**, a statement stronger in its footing than the derivation's, and III-14 is not excluded by mathematics: it is T1. The derivation's "in one unit that lattice is the closing of no closed turn" rests on TRIP-CLOSED, a premise it does not label (C10 to C15, C31, C32).

**The text for the author** is in Section 10 (R2 there replaces the derivation's R2).

### Test 5. Is "triality and the lone-third exclusion come from the electric space for every colour Form" proved

On D-SPACE, yes. `ParticlePatterns.Confinement.electric_thirds` and `separated_electric` (root `particle-patterns`) print, in scratch, with `propext`, `Classical.choice`, `Quot.sound` only. `electricThirds` is "(∀ n, WholeTurn 1 (n/3) ↔ 3 ∣ n) ∧ ∀ u d, WholeTurn 1 ((2u − d)/3) ↔ 3 ∣ u + d"; `separatedElectric` concludes, for every x : Fin 7 → ℝ with x 0 = (2u − d)/3, that D-SPACE holds exactly when 3 ∣ u + d and every other slot's factor is 1. No colour reading enters the electric conclusion, so it holds for every colour Form of the corrected c2, whatever its action. My G1, G2: 3 ∣ 2u − d ⟺ 3 ∣ u + d on u, d = −30 to 30, and no single share has a whole charge. The premises are the derivation's, each labelled: AXW; Q-READ (UNTRACED; `unit_ratio_turns`: the statement holds exactly when 3 ∤ m, and Q-READ takes m = 1); SA-8 (its two routes, IMPORT and UNTRACED parts); OPL-0107 (UNTRACED); SIGNED-B (IMPORT); D-SPACE (DEFINITION; which domain is physical is not yet understood, EP-12). Triality here is 3 ∣ u + d, the net share number mod 3, which is the comparison theory's triality as a number, given the share charges 2/3 and −1/3.

On D-JOINT, no: the colour multiplier enters, and on C0 it can supply a third's opposite phase (Step 6's own paragraph). The derivation's Step 6 and section 0 item 5 say "on D-SPACE"; its section 6, R-lines and objection 4 drop it (C22, C23).

### Test 6. Does anything steer toward the textbook or away from it

**Away from it, beyond what the mathematics carries:**
- "eight needs ℂ³ values with a kept complex structure and volume form, which c2's class does not hold", with R3's "two kept structures that the textbook brings" and section 12 item 5's "would need c2 widened": false under X-level inside 𝔔 with real values, and false on the corrected c2 under X-value (Tests 1 and 3). The textbook's eight is reachable in c2; the approved row is what keeps colour from it.
- "III-14 ... the closing of no closed turn": III-14 is the literal reading of the approved math on the circuit (T1); dismissing it is a choice of TRIP-CLOSED, not a derivation.

**Toward it:** none found in a result. READ-TURN's form (point symmetries, the circle's rotation as the one turn, half-odd steps on an antiperiodic loop under T2) has the textbook's form, and the derivation labels it UNTRACED and gives the alternative (w1); that is correct handling. No step uses a comparison-theory law as a premise; every comparison block is marked IMPORT and decides nothing.

---

## 2. The eight points of T1

1. **Premises audited first.** Labels as given are right except: the c2 premise (Test 1: the pre-fix class); Step 2 (vi) labelled "AXIOM" for σ = −1, where the double circuit as one trip is TRIP-CLOSED, UNTRACED (Test 4); the approved table's colour row is used by no step but is the premise of the stronger general statement C19 (HINT, msg_1070; its values column comes from the selections, UNTRACED). Conservation: A3 item 5 is cited once, not load bearing, and named as such; no other use. No place singled out; no general-relativity description; no clock rate; no older document used as a source, except that two audit sentences were read and not answered (Test 2, items 2 and 3). The law list lacks TRIP-CLOSED (C15).
2. **Recomputed.** Section 3.
3. **The instance requirement.** Each instance of the derivation's Section 5 names its general statement and is a substitution: `twisted_targets`, `periodic_targets` into (i); `twisted_zero_fails` into (ii); `twisted_ne_periodic` into (iii); the electric turn into Step 2. One fails as written: "C0's exchange numbers: Step 7's three definitions at V = ℝ, g = 2" names definitions, not a general result; the general result is C19 (every Form of 𝔔 with the approved row), with C0 its instance. The cited root theorems (`electric_thirds`, `separated_electric`, `colour_closings`, `circuit_closing_excludes_zero`, `line_count_iff`) are not in `GR-Dec 3\project\general_links.json`.
4. **Strength.** Stronger than the carrier: section 0 item 1 and G-A on D-JOINT (a condition dropped); the dismissal of III-14 (a hypothesis unnamed); "c2's class does not hold" (false); section 8 (iii)'s words "one Form exactly when" (the Lean says one harmonic set); "for every Form" in Steps 2 and 7 where 𝔔 is meant. Weaker than available: "never 8 on C0" where every Form of 𝔔 with the approved row carries it (C19); "2J_C ∈ ħℤ on the axiom" where every trip reading carries it (C11).
5. **The author's words.** All quotations exact: msg_1047, msg_1057, msg_937, msg_1045, msg_112 (with its two spaces) read in the archive; msg_1043, msg_107, msg_109, msg_865, msg_697, msg_887, msg_888, msg_1056, the 26-dimension line, msg_1223 and the proof gate's line found by `git grep -F`, one file each. Two readings against his words: (a) Step 8 (iii) reads "curvature in the internal dimensions" (msg_697) as the carrier's metric curvature, but his own meaning is "the literal cuvature of the wave function" (msg_490, 23 November 2026, cited in the session's note on msg_1223); a colour wave on a one-dimensional carrier has that curvature, so nothing is excluded and no later word is needed to resolve it (C27 to C29). (b) The approved math "The wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s" for "a turn with reading J", read on the circuit, gives J_C ∈ ħℤ; the derivation excludes it without saying that it reads against the approved math. Its premise is TRIP-CLOSED (UNTRACED), so the exclusion decides nothing (PREMISE_RULE 8); with C10 to C15 the conflict does not arise.
6. **The premise of general relativity.** "Premise of general relativity touched: none" is right (no clock rate, no metric of M3,1, no amount of energy read by an observer). The comparison premise (SU(3) colour) is named as a premise, the burden is put on it, CB1 and CB2 are named as deciding. Its "what the mathematics shows" needs C22.
7. **Both directions.** "Cannot" conclusions and their premises: "C0 has no turn but the circuit" (READ-TURN); "the common phase and time are never turns" (READ-TURN's definition, put in by hand there, not derived separately); "no wave with J_C = 0 stands alone" (TRIP-SIGN, D-SPACE: listed); "never 8 on C0" (derived); "c2 does not hold eight" (false); "III-14 is no closing" (TRIP-CLOSED, unlabelled). Sentences of the author's shown: R1 ("sufficient, not unique", msg_937) enters at Step 1 and `select_form_colour`, derived (on D-SPACE); msg_112's "you might see the patterns" enters at `line_count_iff` (three lines allowed at every reading, forced at none), derived. Steering: Test 6.
8. **Equivalences tried, to break them.** `closed_cycle_lattice`: both directions, exhaustive on 60,025 triples with bands −39/2 to 39/2, and proved again in Lean by my own route; it also generalizes to every real loop (O1). `net_count_integrality`: both directions on a box. READ-TURN on K_Q ⟺ TURN-Q: no member breaks it (the interval's isometries are the identity and the reflection). `harmonics_eq_iff`: holds; its words "one Form exactly when" break at two loops with ε = 0 and different constants a, v, M (one harmonic set, two Forms). "Eight only as SU(3) on ℂ³": broken by the interval with V = ℝ³ under X-level and by the Re det action under X-value.

---

## 3. Recomputation

All in `LEAN\patterns_codex2\check_colour_c6\` (copies in `reviews\check_colour_c6_scripts\`).

**`check_c6.py`** (SHA-256 of the version run: see Section 11), 26 checks, ALL PASS, exact (fractions; sympy integer matrices with exact rank; no floating point):
- A1 Λ on the three commuting flows: closed ⟺ α, γ ∈ ℤ and β − (α + γ)/2 ∈ ℤ; exhaustive, 60,025 triples. A2 of the four untwisted disjuncts the circuit is not closed, the other three are. A3 (1, ½, 0) is closed and its factor e^{2πi(J + I/2)/s} differs from each of the five on explicit waves. A4 over every real loop (2ε ∈ ℤ): closed ⟺ α ± γ ∈ ℤ and β + ε(α ± γ) ∈ ℤ; at ε = ½ it is Λ; at ε = 0 it holds (½, 0, ½).
- B1, B2 the three trip readings: T1 ∩ T2 = ∅, T1 ∪ T2 = T3; J = 0 passes T1 and T3, fails T2; J = s/2 passes T2 and T3, fails T1.
- C1 so(n) = n(n − 1)/2 (n = 1 to 7); C2 u(d) = d² (d = 1 to 3); C3 so(6) ∩ stab(Re dz₁∧dz₂∧dz₃) = 8; C4 stab(Re Ω) in gl(6, ℝ) = 16; C5 u(3) = 9, u(3) ∩ stab(Re Ω) = 8; C6 Re(c·z) = Re z for every z exactly when c = 1.
- D1 sp(2g) ∩ so(2g) = g² (g = 1 to 4); D2 g² − 1 = 8 only at g = 3; D3 C0: g = 2 on every level; D4 interval with three real values: g = 3 on every level (X-level 9, and 8 without the level's phase); D5 one real value on a one-dimensional carrier: g ≤ 2; D6 two-sphere with one real value: g = 2ℓ + 1, 3 at ℓ = 1.
- E1 Lemma P exact in θ. F1 electric I = s, J_Q = s/3. F2 3R/2 = 3.570, 0.090, and 6.30% of 3.570 = 0.22491, exact. F3 the share condition n² ∣ 2J/s (n = 1 to 7, 2J/s = 1 to 59). F4 J/s ∈ ℤ + N/2 on every occupation 0 to 2 of four lines. F5 the ratios 1, 3, 5, 7, 9 and 1, 2, 3, 4, 5. G1, G2 triality from the charges.

**`CheckColourC6.lean`** (SHA-256 `7ef45fef…ec98`), compiled with `lake -d LEAN\patterns env lean`: exit 0, no error, no warning, no `sorry`; `#print axioms` (`axioms.log`): each of `cycle_lattice_check`, `trip_readings`, `unit_sign_flow_trivial` (a clopen-set proof, not the deriver's intermediate-value proof), `rotation_is_point_map_iff`, `re_scale_kept_iff`, `re_det_kept_iff`, `level_eight_iff` rests on `propext`, `Classical.choice`, `Quot.sound` only. **`CheckCited.lean`**: the root theorems `electric_thirds`, `separated_electric`, `unit_ratio_turns`, `colour_closings` print with the same three axioms; their statements are printed in `cited.log`.

**The deriver's files, from copies** (`deriver_copy\`): `DeriveColourC6.lean` exit 0; `c6_checks.py` reproduces its 32 PASS output identically.

Precision: every number exact; the observations at their printed digits with their uncertainties (R = 2.380 ± 0.060, 6.30%; Γ_γγ = 7.802 ± 0.052 ± 0.105 eV, as DEF C-1 prints them); nothing rounded.

---

## 4. Corrections

The old text of each is, character for character, the string under the same id in `check_old_strings.py`; each occurs exactly once in the derivation (run 01:54 PST). New texts are mine.

**The class (Test 1)**

- **C1** (K1, Section 3). Old: "A Form is 𝔉 = (K, μ, V, 𝒜, 𝔮, (e_j, λ_j), 𝖪, d, r, k_τ, 𝒥) as `object-geometry` c2 defines it (FREEZE-GEO-DEFS 1.1): carrier K with measure μ; V a finite-dimensional real inner-product space of values; ... the action S = (𝖪/2)∫dτ[‖u̇‖² − (d/r)²𝔮(u, u)]." New: "A Form is 𝔉 = (𝕜, K, μ, V, 𝒜, ℒ, E, 𝒥) as the corrected `object-geometry` c2 defines it (FREEZE-GEO-DEFS 1.1, corrected from 01:20 PST on 6 December): the scalars 𝕜 ∈ {ℝ, ℂ}; the carrier K with its measure μ; V a finite-dimensional inner-product space over 𝕜; 𝒜 the admitted C¹ profiles, a 𝕜-subspace, with their end or return conditions; the action's form ℒ and the energy E, each a slot; the optional turn 𝒥; no clock slot (the clock τ_a is the whole's). The quadratic class 𝔔 (QUAD, UNTRACED) adds 𝔮 Hermitian and nonnegative, the modes e_j with λ_j ≥ 0, 𝖪, d, r > 0, ω_j = d√λ_j/r, and ℒ = (𝖪/2)[Re⟨u̇, u̇⟩ − (d/r)² Re 𝔮(u, u)]. Every statement below that uses modes, levels or 𝔮 is over 𝔔 and rests on QUAD by name." Why: the derivation used the class before CHECK-FREEZE-GEO-DEFS's C1 to C3.
- **C2** (K2, the premise table). New row: "| c2's class (the action a slot: ACTION, LIN-B) and its quadratic class 𝔔 (QUAD) | c2: the class of Forms (Step 1); 𝔔: every statement with modes, levels or 𝔮 (Steps 2, 3, 5, 7) | c2: the schema DEFINITION (GEO-X-4), ACTION UNTRACED, LIN-B DEFINITION; 𝔔: QUAD UNTRACED (FREEZE-GEO-DEFS 1.4, corrected) |". Why: as C1.
- **C3** (K3, the read list). New: "TR: `docs\object-geometry\derive\FREEZE-GEO-DEFS.md` as corrected after its check (`docs\object-geometry\reviews\CHECK-FREEZE-GEO-DEFS.md`, C1 to C11; `reviews\FIX-FREEZE-GEO-DEFS_HANDBACK.md`);". Why: the check and the fix are on file.
- **C4** (K4, section 12 item 6). New: "6. FREEZE-GEO-DEFS was corrected after its check (the action a slot, the scalars per space, no clock slot); this derivation states on the corrected class (Section 3), and its statements with modes on 𝔔." Why: as C1.
- **C5** (K6, section 0 item 3). New: "the mathematics gives, for every Form of 𝔔:". Why: Lemma P and the conservation of a turn's reading use modes and the operator of 𝔮.
- **C6** (K5, the READ-TURN row). New: "| **READ-TURN**: "a closed turn of its Geometry" is a closed flow of maps (φ_t, R_t) of the Form's carrier (keeping its measure, its admitted profiles and its action; on 𝔔 its gradient form) and values (keeping their inner product over the Form's scalars 𝕜),". Why: the corrected c2 has no 𝔮 outside 𝔔; at 𝕜 = ℂ the maps keeping V's inner product are the unitary ones.
- **C7** (K7, section 8 (iii)). New: "To state over the corrected `FreezeGeoDefs.QuadraticForm` with `IsMember` for (a), and over `FreezeGeoDefs.InternalForm` for (b) and (c), once `object-geometry` a2 has shown the constructors members: no structure field holds the maps of the Geometry, so the statement takes the flow (φ_t, R_t) as an argument with its keeping hypotheses (μ, 𝒜 and ℒ; on 𝔔 also 𝔮; R_t keeping V's inner product over 𝕜)." Why: as C1.

**Step 1 (Test 2)**

- **C8** (O1, Step 1, G-A). New: "On D-SPACE, for every o ∈ 𝒪, either Π_o takes no argument from K_C, or no Π_o is on file; hence for every two colour Forms 𝔉, 𝔉′ of the class, and every o with a forward map on file, Π_o(…, 𝔉, …) = Π_o(…, 𝔉′, …). On D-JOINT (PRODUCT-RETURN, UNTRACED; OC-6's row lists D-JOINT among its uses) the forward maps of OC-1, OC-6, OC-10 and OC-11 take each whole's colour multiplier. No observation on file gives the colour reading of a tagged whole (CB1), so a whole is admitted there exactly when some colour reading makes the product of its multipliers 1; for every two Forms whose colour multiplier takes every phase as the reading varies (C0 and C+ under each reading of one trip among them), the predictions agree. Whether, on D-JOINT, OC-10 or OC-11 excludes a Form whose colour multiplier takes one value only (a Form with no turn) is not computed here. Not answered by any map on file: `AUDIT_B_collapse_geometry.md` line 267, "the census J parities for the spin and colour turns", and `SEQ_AUDIT_quarks_strong.md` line 67, "The census constraints choose the colour Geometry." (each UNTRACED, neither with a forward map)." Why: Test 2.
- **C9a** (O2, section 0 item 1). New: "So for every two Forms of c2's class, every prediction on file agrees on D-SPACE, and on D-JOINT for every two Forms whose colour multiplier takes every phase (Step 1)." Why: Test 2.
- **C9b** (O3, R1). New: "On D-SPACE no observation on file reads a colour wave through any equation of ours, so the mathematics allows every Form of the class, and the twisted loop is one of them; on D-JOINT it allows every Form whose colour reading's factor takes every phase, the twisted loop among them." Why: Test 2.

**The cycle (Test 4)**

- **C10** (T1, Step 2 (vi)). New: "(vi) **The axiom's closing on a turn** (AXIOM for σ = 1; on READ-TURN for *turn*). For σ = −1 the axiom's math ("A = 2πJ for a turn with reading J") leaves open what one trip is, and three readings give three closings: T1, once round with σ outside the trip's factor: e^{iTJ_g/s} = 1; T2 (TRIP-SIGN, UNTRACED), σ inside: σe^{iTJ_g/s} = 1; T3 (TRIP-CLOSED, UNTRACED: one trip is the least run that returns every admitted profile unchanged): e^{i2TJ_g/s} = 1. T1 and T2 are disjoint, each implies T3, and T3 holds exactly when T1 or T2 holds (`trip_readings`, CHECK-COLOUR-C6)." Why: Test 4.
- **C11** (T6, section 0 item 3). New: "Its closing on the standing-wave axiom in the one unit s = ħ, under every reading of one trip on a turn that returns −1 (Step 2 (vi)): **2J_C ∈ ħℤ**; exactly that, so J_C ∈ (ħ/2)ℤ, on TRIP-CLOSED; J_C ∈ ħℤ with the sign outside the trip's factor (III-14)." Why: the statement holds on every reading (stronger footing), and the reading that gives exactly (ħ/2)ℤ is TRIP-CLOSED.
- **C12** (T2, Step 3 (iv), first bullet). New: "- On READ-TURN, under every reading of one trip (Step 2 (vi)): **2J_C ∈ ħℤ**. On TRIP-CLOSED exactly that: every point of (ħ/2)ℤ, zero included (`colour_closings`, second line). With the sign outside the trip's factor (T1, the approved math read with the circuit as the turn): J_C ∈ ħℤ (III-14)." Why: as C10.
- **C13** (T3, the III-14 row). New: "| e^{2πiJ_C/s} (III-14) | the circuit through 2π, its return −1 left outside the trip's factor | holds on T1 (the axiom's math, "A = 2πJ for a turn with reading J", with the circuit as the turn); excluded on T2; inside T3 | the circuit returns −1 (`colour_circuit_returns_neg`); whether the sign belongs to the trip (TRIP-SIGN) and whether one trip is once round (TRIP-CLOSED) are UNTRACED; AXW: "A turn that returns the wave to σ times itself (TRIP-SIGN): no result uses it with σ ≠ 1." |". Why: Test 4; `trip_readings`.
- **C14** (T4, the double-circuit row). New: "| e^{2πi·2J_C/s} | the double circuit through 4π | holds on TRIP-CLOSED; implied by T1 and by T2 | Step 3 (iii), (iv); `trip_readings` |". Why: as C13.
- **C15** (T5, section 0 item 3, last sentence). New: "Of the five disjuncts of `ColourTurn_goal`, three are closings of the one turn READ-TURN gives, one for each reading of one trip on a turn that returns −1: the first (III-14) with the sign outside the trip's factor, the second (the circuit with its sign) on TRIP-SIGN, the third (the return through 4π) on TRIP-CLOSED; each of the first two implies the third. The other two, the common phase and the temporal return, are not turns of the Geometry on READ-TURN (Lemma P)." And in the law list after the TRIP-SIGN row (T7), add: "| TRIP-CLOSED | UNTRACED | J_C ∈ (ħ/2)ℤ exactly; the exclusion of III-14's form as the closing | to the author's review |". Why: Test 4.
- **C16** (R1 id, Step 4 (i), end). New: "So READ-TURN passes the one test on file. The test does not single READ-TURN out: it excludes only readings under which the common phase reads charge, which READ-TURN excludes by its definition. A reading that takes only flows of the values gives K_Q the same turn TURN-Q and passes the test, and on C0 (one real value) it gives colour no turn and no step on J_C; a reading that takes the turn as the Form's own datum (c2's 𝒥; AXW: "It is part of the space's Form, so it belongs to the space's selector") passes it with TURN-Q as K_Q's datum, and leaves colour's turn to a selection no observation on file makes (Step 1). This is a test of a reading against an observation of this theory, not agreement with a comparison theory." Why: Test 4.
- **C31** (T8, w2). New: "- **w2. What one trip is on a turn that returns the wave times −1.** Once round with the sign outside the trip's factor (T1): J_C ∈ ħℤ. Once round with the sign inside (T2, TRIP-SIGN): J_C ∈ ħ(ℤ + ½), and no colour wave with J_C = 0 stands alone on D-SPACE. The least run that returns the wave unchanged (T3, TRIP-CLOSED): J_C ∈ (ħ/2)ℤ, zero included. Every reading gives 2J_C ∈ ħℤ." (Its next sentence, on CB1, stays.) Why: Test 4.
- **C32** (T9, objection 6) and **C33** (R2 id, objection 5): the new texts are in Section 9, items 6 and 5. Why: Test 4.

**Exchanges (Tests 1 and 3)**

- **C17** (E1, Step 7, X-value). New: "For every Form of 𝔔 whose 𝔮 is the gradient form of V's own inner product (FREEZE-GEO-DEFS 1.1 item 4), the action is (𝖪/2)∫(‖u̇‖² − (d/r)²⟨∇u, ∇u⟩), so every map of V keeping its inner product keeps the action; at 𝕜 = ℂ those maps are the unitary ones, U(n), dimension n²; outside 𝔔 the action is a slot and can keep a smaller group: an action with the term g·Re∫det(u, ∂_θu, u̇)dμ on a periodic carrier with V = ℂ³ (or V = ℝ⁶) is kept, among the maps of V keeping the inner product, exactly by SU(3), dimension 8 (CHECK-COLOUR-C6, C3 to C6, `re_det_kept_iff`);". Why: Test 1.
- **C18** (E2, Step 7, "Where eight occurs"). New: "In the corrected c2 eight occurs by two routes, each with a colour row other than the approved table's (msg_1070: one real value on a one-dimensional carrier; `approvedLine`: `values7 .colour = ℝ`). (a) X-level, inside 𝔔 and with real values: every Form whose levels hold three oscillators, such as three real values on an interval with fixed ends, or one real value on a two-sphere at ℓ = 1, gives u(3), 9, and su(3), 8, without the level's common phase (CHECK-COLOUR-C6, D4, D6). (b) X-value, outside 𝔔: values ℂ³ (𝕜 = ℂ, whose maps keeping V's inner product are U(3), 9) with an action that keeps a complex volume form, kept exactly by SU(3), 8. 𝔔 with the gradient form of V's own inner product gives n(n − 1)/2 (𝕜 = ℝ) or n² (𝕜 = ℂ) under X-value, never eight." Why: Tests 1 and 3; the quoted sentence of FREEZE-GEO-DEFS 1.3 (8) is superseded.
- **C19** (E3, Step 7, before "On C0"). New, inserted before it: "**On every colour Form of 𝔔 with the approved row** (a connected one-dimensional carrier, one real value; the row is msg_1070's table, HINT, its values from the selections, UNTRACED): X-value = 0, for every action (O(1) is discrete); X-level ≤ 4, and ≤ 3 without the level's common phase (with a measure that has a positive density, as every constructor's has, the modes of one level solve one linear differential equation with two derivatives on the carrier, whose solutions form a space of dimension two, so g ≤ 2); X-turn ≤ 1 (a connected one-dimensional carrier has at most a one-dimensional group of isometry flows, and one real value has none). C0 is its instance with g = 2 on every level and the circle's rotations. **On C0:** X-value = 0 (V = ℝ; `continuous_unit_sign_const`);". Why: the proof gate (G3, G6): the general statement exists and carries more than the case.
- **C20** (E4). New: "**So: on every colour Form of 𝔔 with the approved row, C0 among them, the number of independent colour exchanges is not eight, under every definition written here; eight needs another row (route (a) or (b) above).**" Why: C19.
- **C21** (E5, section 0 item 6). New: "Eight occurs in the corrected c2 only with a colour row other than the approved table's: under X-level at levels of three oscillators (three real values on an interval, or one on a two-sphere at ℓ = 1), and under X-value with values ℂ³ and an action outside 𝔔 that keeps a complex volume form; on every Form of 𝔔 with the approved row it is never eight." Why: Tests 1 and 3.
- **C22** (E6, section 6). New: "on D-SPACE, triality and the exclusion of a lone third come from the electric space for every colour Form (Step 6), and on D-JOINT C0's colour multiplier can supply a third's opposite phase; eight requires a colour row other than the approved table's: levels of three oscillators (X-level), or values ℂ³ with an action outside 𝔔 that keeps a complex volume form (X-value)." Why: Tests 1, 3, 5.
- **C23** (D1, objection 4). New: "4. *Triality is a property of colour.* Step 6: on D-SPACE, `net_count_integrality` and `electric_thirds` take no colour argument." Why: Test 5.
- **C24** (E7, section 12 item 5). New: "5. The corrected c2 holds SU(3)-type values without widening (𝕜 = ℂ, V = ℂ³, an action outside 𝔔 that keeps a complex volume form), and under X-level 𝔔 itself reaches eight at levels of three oscillators; the approved line's colour row (one real value on a one-dimensional carrier) reaches it under no definition (Step 7)." Why: Tests 1 and 3.
- **C25** (E8, R3): replaced by R3 in Section 12. Why: Tests 1 and 3.
- **C26** (E9, Step 5's table, C3's turns). New: "| turns on READ-TURN | one (the circuit) | one (the translation) | the translation and the flows of SO(6) at 𝕜 = ℝ, of U(3) at 𝕜 = ℂ: more than one, so more than one lattice |". Why: Test 1.

**Curvature (point 5)**

- **C27** (W1, Step 8 (iii), first two sentences). New: "(iii) **Curvature.** In the author's words curvature is "the literal cuvature of the wave function" (msg_490, 23 November 2026), and its mathematical definition is on M3,1 ("curvature is a function of m3,1 not m3,m1,<internal spaces>", msg_888; "It's just the mathematical definition of curvature on m3,1.", msg_1223). A colour wave on a one-dimensional carrier has curvature in that sense (its second derivative along the carrier), so msg_697's "(curvature in the internal dimensions)" constrains no carrier dimension; the carrier's own metric curvature, zero on every one-dimensional carrier, is not what his words name." And delete the next two sentences of (iii) ("The later words lead: ... no carrier dimension is forced." and W2, "Not an alarm: ... on C0."), replacing W2 with "No alarm." Why: PREMISE_RULE 8, "Never settle it by giving Chris's words a new meaning"; his own word settles the meaning.
- **C28** (W3, R4): replaced by R4 in Section 12.
- **C29** (W4, objection 8). New: "8. *A one-dimensional colour space cannot carry the strong force.* Step 8 (iii): in the author's sense curvature is the wave function's own (msg_490), which a wave on a one-dimensional carrier has; the strong force on file uses Granularity's options and the offset of the odds' centre." Why: as C27.

**The freeze statement**

- **C30** (L1, section 8, c6 (i) words). New: "(iii) two loops have one harmonic set exactly when their half-shifts differ by a whole number, so loops whose half-shifts differ by a half are two Forms. So C0 is sufficient and not unique". In the same words, (ii) "on the circuit with its own return" becomes "on the circuit with its own return (on TRIP-SIGN when the return is −1)"; and the docstring of `select_form_colour` in `DeriveColourC6.lean`, "(iii) Two loops are one Form exactly when their half-shifts differ by a whole number.", becomes "(iii) Two loops have one harmonic set exactly when their half-shifts differ by a whole number." The Lean statement is unchanged. Why: the Lean proves equality of harmonic sets; two loops with ε = 0 and different a, v, M have one harmonic set and are two Forms.

**Optional widening (not a correction; for the freeze, G3):** **O1.** `closed_cycle_lattice` can be stated over every real loop: the cycle (α, β, γ) returns every line m = b + ε (m ≠ 0) exactly when α ± γ ∈ ℤ and β + ε(α ± γ) ∈ ℤ (my A4); C0's Λ is its instance at ε = ½, and at ε = 0 it holds (½, 0, ½).

---

## 5. No watering down: what narrows and what strengthens

Narrowed, each because the mathematics carries the narrower statement and not the wider one (the computation named): item 1 on D-JOINT (C8, C9a, C9b: the D-JOINT maps take the colour multiplier; not computed for a Form with a constant multiplier); the exclusion of III-14 (C11 to C15: `trip_readings`, T1); "c2 does not hold eight" (C17, C18, C21, C22, C24: D4, D6, C3 to C6, `re_det_kept_iff`); "for every colour Form" for triality (C22, C23: on D-JOINT the derivation's own Step 6). In each the premise of the wider wording is named: D-SPACE; TRIP-CLOSED; the pre-fix c2 and X-value alone; D-SPACE.

Strengthened: 2J_C ∈ ħℤ holds under every reading of one trip (C11); "not eight" holds on every Form of 𝔔 with the approved row, not on C0 alone (C19, C20); III-14 is kept as a reading (T1) and not lost.

No result is weakened beyond what the computations show; nothing is left out.

---

## 6. What is not yet understood

1. Whether, on D-JOINT, the census J parities (OC-11) or the measured whole spins (OC-10) exclude a colour Form whose colour multiplier takes one value only.
2. What one trip is on a turn that returns the wave times −1: T1, T2 or T3 (w2 corrected). Every reading gives 2J_C ∈ ħℤ.
3. What "a closed turn of its Geometry" is: R1 (READ-TURN), R2, R3 or R4 (Test 4). The one observation on file (Q4 on K_Q) does not separate R1, R2, R3.
4. The derivation's w1, w3 to w8 stand as written.

---

## 7. For the controller

1. The corrections C1 to C33 into the derivation, one edit round; then T3 freezes c6 (i) and (ii) (their Lean statements are unchanged; C30 changes words and a docstring only) and c6 (iii)'s words after C7.
2. `FREEZE-GEO-DEFS.md`'s state line (line 3) gives the Lean SHA-256 `2153f4e6…`; the file in place and line 337 and the fix's hand-back give `5b0a0a05…079f`. The state line is stale.
3. In `FreezeGeoDefs.QuadraticForm` the `grad` slot is any Hermitian nonnegative form, wider than 1.1 item 4's words ("the integral over K, with μ, of the inner product of the gradients"). With an anisotropic `grad`, X-value = 8 occurs inside 𝔔 (U(2) × U(2) on ℂ⁴, or O(4) × O(2) × O(2) on ℝ⁸). For `object-geometry` a2 to settle (the words or the slot); C17 and C18 state on item 4's words.
4. T2 of the series asks for "Scripts beside the file": the deriver's Lean and script are only in `patterns_codex2\derive_colour_c6\`, not in `docs\space-colour\derive\`.
5. The root theorems the derivation cites (G2) are not in `project\general_links.json`.

---

## 8. The proof gate on c6 (G1 to G10)

| | c6 (i) `select_form_colour` | c6 (ii) `closed_cycle_lattice` | c6 (iii) `turns_of_geometry` |
|---|---|---|---|
| G1 | `space-colour` 2.1 | 2.8, n1 | 2.8 |
| G2 | not on file (searched as the derivation says; `colour_closings` gives closings, not targets) | not on file | not on file |
| G3 | GENERAL (every ε with 2ε ∈ ℤ, every s ≠ 0, every finite wave) | GENERAL in α, β, γ for C0's claim; O1 widens it to every real loop | GENERAL over 𝔔 for (a), over c2 for (b), (c) after C7 |
| G4 | no place | no place | no place |
| G5 | C+ and C3 are members tested, not new proofs | — | — |
| G6 | holds `circuit_closing_excludes_zero` as (ii) at ε = ½ | holds the four closed cycles of `colour_cycle_actions` | — |
| G7 | needed (sufficient, not unique) | needed (the goal's completeness) | needed (the turn on READ-TURN) |
| G8 | N = 3, S = 0, W = 0, T = 0, as the derivation reports; C19 adds a derivation in the text, no proof | | |
| G9, G10 | one physics proof each, after the corrections; this check carries G1 to G9 | | |

---

## 9. The unfounded objections (the standing addition), audited

The derivation's own list (its Section 11), each with the place that answers it, and my verdict:

1. *Colour is SU(3); a Form without eight exchanges is wrong.* Unfounded: SU(3) is IMPORT, no observation reads a number of exchanges (CB2). Answer: Section 6 and Step 7 as corrected (C18 to C22): the answer is the approved row, not the class.
2. *Three colours are observed in R, the π⁰ width and the Δ⁺⁺.* Unfounded: each through an IMPORT model; CL4's arithmetic gives d ≥ 3, met by C0 (Step 6).
3. *Confinement needs colour.* Unfounded on D-SPACE (Step 6, `separated_electric`). On D-JOINT the colour multiplier enters; the objection is then open, not answered (Step 6's second paragraph).
4. *Triality is a property of colour.* Unfounded on D-SPACE (C23).
5. *The common phase (or the temporal return) is the natural colour cycle.* Unfounded on READ-TURN (Lemma P). Without READ-TURN, not unfounded: the common phase is one closed cycle of Λ and nothing on file excludes it on K_C; the electric observation excluded it on K_Q only (w1). Corrected answer (C33, old text R2 id): "5. *The common phase (or the temporal return) is the natural colour cycle.* On READ-TURN, Steps 2 (ii) and 4 (i): it is not a map of the Geometry (`rotation_point_form`). Without READ-TURN it is one closed cycle of Λ, and nothing on file excludes it on K_C (w1); on the electric space the observation excluded it."
6. *III-14's J_C ∈ ħℤ is the colour closing.* **Not unfounded:** it is the closing on T1 (C13). Corrected answer (T9): "6. *III-14's J_C ∈ ħℤ is the colour closing.* It is the closing on one reading of one trip (T1, Step 2 (vi)); which reading holds is not yet understood (w2); every reading gives 2J_C ∈ ħℤ."
7. *The result is weak: the Form is not fixed.* Unfounded: Step 1 derives that nothing on file fixes it (on D-SPACE; C8 for D-JOINT), and Section 7 names what would.
8. *A one-dimensional colour space cannot carry the strong force.* Unfounded; answer as C29.
9. *Two loops make the selector a specific case.* Unfounded: (i) is general in ε, s and every finite wave; the counterexample class is every periodic loop (PROOF_GATE 5a).
10. *Without TRIP-SIGN the occupied zero test is empty.* Unfounded: on T1 and T3 C0 passes T4′; on T2 it fails; all are stated after C10.

Added by this check (each unfounded, with its answer):
11. *The corrected c2 holds ℂ³ and a volume form, so colour is SU(3).* Membership in the class decides nothing: the approved row for colour is one real value on a one-dimensional carrier, and on it no Form gives eight (C19); which Form colour has is not selected by any observation on file (Step 1).
12. *Lemma P proves the common phase is not a turn.* Lemma P restates READ-TURN's definition on one mode; the exclusion is READ-TURN's (Test 4), and READ-TURN is UNTRACED, on the law list.

---

## 10. For the author (the exact text for his review; replaces the derivation's R2, R3, R4)

**R2. What your axiom's words give on the colour loop, reading by reading.** Nothing to answer unless you disagree.

Your axiom, with your "yes" (2 December, msg_1047): "Only standing waves exist. A wave that makes trips round a closed turn of its Geometry exists only if its trips add in step. Otherwise it interferes with itself and cancels." Its math, in the same message: "one trip multiplies the wave by e^(iA/s), with no loss. A is the trip's action (2πJ for a turn with reading J), and s is the unit fixed by Planck's action. The wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s."

The selected colour space is a loop whose one real value comes back as minus itself after one circuit, and as itself after two. Two phrases of the axiom can be read in more than one way. The mathematics gives a different result on each reading, and it does not choose between them.

(1) "A closed turn of its Geometry":
- (a) a motion of the space's own loop and values (sliding round the loop, turning the values), never the common phase of the wave's oscillations and never its motion in time: colour's only turn is the slide round the loop;
- (b) a motion of the values alone: one real value cannot be turned, so colour has no turn, and the axiom puts no steps on the colour reading;
- (c) the turn is part of the space's Form, chosen with it (as the axiom file says): no observation on file chooses the colour Form, so none chooses its turn;
- (d) any closed cycle of the wave's motions: on the colour loop these form a lattice with three independent directions, and the axiom's words do not pick one.

On the electric space, (a), (b) and (c) all give the turn of the value plane, the one the observed whole charges selected, and (d) with that observation does too. That observation cannot tell these readings apart.

(2) "One trip", on the slide round the loop, which brings the wave back as minus itself:
- (a) once round, with the minus sign left out of the trip's factor (the math as written): J_C = n·ħ;
- (b) once round, with the minus sign in the trip's factor: J_C = (n + ½)·ħ, and a colour wave with J_C = 0 cannot stand alone;
- (c) the shortest run that brings the wave back unchanged (twice round): J_C = n·ħ/2.

All three give 2J_C = n·ħ.

**R3. Not eight.** On every colour space with one real value on a one-dimensional carrier (the colour row of your approved table of dimensions, msg_1070), the twisted loop among them, the number of independent colour exchanges is at most 0, 3 or 1 under the three definitions written (on the twisted loop exactly 0, 3 or 1). Eight needs another row: three oscillations of one frequency on each level (for example three real values on a segment), or three complex values with an action that keeps a complex volume form. The textbook's eight (SU(3)) is its own premise; no observation on file reads a number of exchanges.

**R4. Curvature in the internal dimensions.** In your words curvature is "the literal cuvature of the wave function" (msg_490, 23 November). A colour wave on the loop has it, so nothing in your words of 27 November excludes a one-dimensional colour space. No alarm.

Unreviewed laws and imports these rest on: READ-TURN, TRIP-SIGN, TRIP-CLOSED (UNTRACED), QUAD (UNTRACED), CC-P01, CC-P02 (UNTRACED), the variation as physics (IMPORT), D-SPACE (DEFINITION) and PRODUCT-RETURN (UNTRACED) where named; the approved row (HINT, msg_1070; its values UNTRACED) for R3's general statement.

---

## 11. Files

| File | SHA-256 |
|---|---|
| `LEAN\patterns_codex2\check_colour_c6\check_c6.py` | in `reviews\check_colour_c6_scripts\SHA256.txt` |
| `...\check_c6_output.txt` (26 PASS) | as above |
| `...\CheckColourC6.lean` | `7ef45feff9607faaa101127730bc468ebdb5c9b93411fc6452ca5cb2017bec98` |
| `...\CheckColourC6_axioms.lean`, `axioms.log` | `9714816478b86743cc093f7f7c9b2b27c2e33fa53771937ee3c07b0cd3b13c17` |
| `...\CheckCited.lean`, `cited.log` | `a751962b2d39a20d3afec0e0cbbbc0e3644f97f98e74767939c1cf99d068381b` |
| `...\check_old_strings.py` (the old texts of Section 4, each found once) | as above |
| `...\deriver_copy\` (the deriver's Lean and script, compiled and run from copies) | the Lean `e88420cb6728ff567b7ee1656b28925d706867a74b9d1feffb1310971184f566` |
