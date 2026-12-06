# CHECK-DERIVE-INERTIA-A1 · The independent check of DERIVE-INERTIA-A1 (GEO-I-3's clock at rate f as a substitution into `moving_observer_reads`; card c3)

**State (Sunday 6 December 2026, 01:44 to 02:00 PST, by `date`).** DONE. GR_PROMPT.md read; PROOF_GATE.md and PHYSICS_RULES.md (rules 7 to 14) read. Model opus, effort xhigh. I did not write the derivation. Method: template T2 of `specs\THEORY_STEP_BRIEFS.md`, which is template T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` word for word (its eight points), with the standing additions of `THEORY_STEP_BRIEFS.md` (the list of unfounded objections, section 14 here) and of `specs\SERIES_WAVE_1_MESSAGES.md` (searches only in the named project folders; none of the whole disk, none of Downloads). The coordinator's update of this run (CHECK-C3-8F) is applied in test 6. Changed: nothing but this report and my own files. Finished 02:04 PST (by `date`). Checks on this text (`GR-Dec 3\project\tools\`): `check_words.py` 9 in our own sentences, each the name of a working rule (7, 8, 9, 14); `check_numbers.py` APPROX 1 ("No approximation"), CHOICE 6 (labels such as "its eight points", "the two cases"; general relativity's premises named on the comparison side: "one clock rate per event", "one metric", one number carried between observers), VALUE 5 (the test dimensions n = 2, 3; the value k = 0 the mathematics produces at x = f²; the version label v0.1), each read; no value enters a statement.

- **My scripts:** `reviews\CHECK-DERIVE-INERTIA-A1_work\check_inertia_a1.py`, output `check_inertia_a1_output.txt`: **51 checks, ALL CHECKS PASS** (sympy exact; mpmath at 60 digits for the sweeps; a general symmetric h with every entry a free symbol in 2 and 3 distance coordinates). The deriver's `a1_checks.py` was rerun only to compare: 41 PASS, output identical to its file (`deriver_a1_checks_rerun.txt`).
- **My Lean:** `LEAN\patterns_codex2\check_derive_inertia_a1\CheckInertiaA1.lean` (copy and `compile.log` in the work folder; SHA-256 `dc5796116165b050dcb6fee2864107a123bc9c021181e403f57c7d30578dc9ec`): the deriver's 12 statements, byte-identical copy first (`CheckInertiaA1Copy.lean`, SHA-256 `67f3c92f…7fec4`, the hash the derivation gives), then 6 statements of mine. **Exit 0, 18 statements, no `sorry`, all 18 printed with `propext`, `Classical.choice`, `Quot.sound` only.** How it was compiled: neither command the brief names can see `Proofs.General.Motion` (it is built only in `LEAN\gemini`), so I ran the toolchain's `lean.exe` (v4.37.0-rc1) directly with `LEAN_PATH` set to gemini's built libraries (`LEAN_PATH.txt` beside the file). This only reads gemini; no `lake`, no `lake build`, nothing written in `patterns`, `patterns_codex` or `gemini`.

---

## 0. Verdicts

The numbered statements are the deriver's claims as the brief lists them; the derivation's own corrections G-1 to G-6 follow.

| # | Statement | Verdict |
|---|---|---|
| 1 | **GEO-I-3's clock is a substitution.** With fx := f, E := the platform's rods with h(x) as inner product, u = V/f (‖u‖² = h(V, V)/f²), M-4's f/γ(u) is exactly √(f² − h(V, V)/C²) = k; card c3 is not needed | **AGREE AFTER CORRECTION.** The identity is exact (K2, unsquared; `clock_substitution`), every hypothesis of M-4 is met on the class K-CLASS ∧ POS ∧ BELOW-C at every whole's place (test 1), and both directions of the velocity reading hold: f/γ(u) = k exactly when ‖u‖ = ‖V‖/f (K-L1 `clock_iff_speed`, K3). Card c3 is not needed: nothing it would have carried is lost (test 4). Corrections CI-4, CI-5, CI-6 name what M-4's reading needs that the premise table leaves out (K-CLASS is also a hypothesis of M-4's own reading; S-H and S-I). The phrase "c3 would have frozen to nothing" is not in the derivation (CI-15). |
| 1a | u = V/f | **AGREE.** DERIVED: SA-4 (DEFINITION) with the reading of a velocity as rod length per clock time (DEFINITION), on K-CLASS (HYPOTHESIS). Not a premise beyond K-CLASS. It has no row of its own (CI-6). |
| 1b | f/γ(u) = √(f² − h(V, V)/C²), and its domain | **AGREE AFTER CORRECTION.** Exact for real f > 0 below C. Outside: real f < 0 gives f/γ = −k (K-L2 `clock_sign_neg_f`, K5a); complex f gives ±k by branch and by how the square of u is read (K5b to K5f); past C both sides are imaginary (K5g); in the Lean, past C both sides are 0 by convention (K-L4). M-4 says nothing at any of these places, as step 7 (a) says; the sign for real f < 0 is to be added (CI-9). |
| 2 | **N wholes.** Each whole has its own clock; wholes at a common place have equal clocks exactly when the platform reads the same speed for each | **AGREE.** Recomputed (K9a; `n_wholes_n_clocks`, `clock_of_each_whole`, both directions). One sentence of step 3 says more than (N) carries: CI-3 (`ClockOnPlatform`). |
| 3 | **H_A.** H_A = f·γE₀, A3.2 applied to SA-5's energy; P_i is SA-5's momentum on the platform's rods | **AGREE AFTER CORRECTION.** H_A = f·γ(u)E₀ and P_i = h_ij p^j hold exactly for every sign of E₀ (K6a to K6e; `readings_at_rate_f` (ii), (iii)). The root form the derivation also writes, H_A = f√(E₀² + C²‖p‖²) (R3), **is false as written for every E₀ < 0**: there H_A = −f√(E₀² + C²‖p‖²) (K-L3 `root_form_negative`, K6g). The derivation's class takes rest energies of any sign. CI-1. |
| 4 | **C3 at rate f.** C3's results hold unchanged at every place with f > 0: energy ×f, momentum unchanged, inertia ÷f | **AGREE AFTER CORRECTION.** T-1 and T-2 recomputed on functions of my own (K7a to K7e, a general cubic and an exp-sqrt member). The sentence "each side converts by the same factor" is exact only for statements of one kind; statements that mix energy and momentum carry powers of f (K7f, K7g: the invariant becomes (H_A)² − C²f²‖P‖² = f²e², and P = Hu/C² becomes P = H_A V/(f²C²)); the inequalities need f > 0. And (8f)'s consequences now carry −2 ≤ δᵢ ≤ 1 and eᵢ ≠ 0 (CHECK-C3-8F). CI-7, CI-8. |
| 5 | **GR3.** (a) It can fail store by store with every invariant kept, wherever a negative entry rides off the centre's clock ((7c)). (b) With every entry positive, or every negative entry on the centre's clock, it fails only where a store's own invariant breaks. (c) The decider: single-store readings (DO-7, `lab_rate`); none on file | (a) **DOES NOT AGREE as worded:** false as a universal. With every positive entry on the centre's clock and a negative entry off it, the invariants cannot all hold (CHECK-C3-8F, `invariant_signed_dichotomy`, second branch empty; my K8c, 1000 members: the value half fails, residual < 0). The exact case is "a positive entry and a negative entry both ride off the centre's clock" (K8d to K8f: (7c) at rate f). (b) **AGREE AFTER CORRECTION:** true as a sufficient condition; the exact scope is the dichotomy, for stores of nonzero energy. (c) **AGREE AFTER CORRECTION:** add a store's own pair (with eᵢ ≠ 0, dkᵢ(V) = −Pᵢ/eᵢ, kᵢ(V) = (Hᵢ − Pᵢ(V))/eᵢ) and, for a store of zero energy, its laboratory phase rate alone. CI-2. |
| 6 | **Not yet shown:** f not a positive real number or rulers not an inner product; a term joining the time and a place (M-3, M-5); that the K_I wave runs on this clock at all (γ-STORE, EXT-CLOCK, or C3 with NONNEG-BIND or INV-STORE); A3-M under SA-5; CS-P11, LOCAL and BRIDGE under M-4 (review pending) | **AGREE AFTER CORRECTION.** Each is stated exactly and nothing is offered to close it. Add: (i) outside K-CLASS, M-4's own number f/γ(u), with u the platform's own reading there, is not the whole's clock in A's time either: it is k_J/(1 − β/(C²f²)) (K4d); (ii) S-H and S-I (gap D-1) under M-4 and SA-5 in every direction; (iii) the class outside K-CLASS is "a description with a term joining the time and a place" (M-3, M-5: a distribution in motion), not only "an arrangement that changes in time". CI-4, CI-5. |
| 7 | **The joint check.** The same substitution answers the clock half of `space-flavour` a2 | **AGREE AFTER CORRECTION.** The clock half is answered for the clock of the observer moving with the whole, at every f > 0 on K-CLASS, with M-4's labels (FOLLOWS; not "DERIVED on A3" as `pattern-flavour` a6 anticipates). It leaves MX-P06, the second question for an energy carried by the whole (one store), and the own time along a path (space-flavour c5). CI-14. |
| 8 | **Its numbers:** sympy 41 checks; Lean 12 statements, standard axioms | **AGREE.** 41 PASS on rerun, output identical; the copy compiles, 12 statements, the 8 printed and the other 4 printed by me, standard axioms only. Two of the 41 (S2, R2, R3) compare squares only; the sign that R3 misses is K6g. |
| G-1 | SPEC 3.7, new text | **AGREE AFTER CORRECTION** (the root form for E₀ < 0: CI-1). |
| G-2 | "at rest the coefficient E₀/c²" holds in the platform's velocity reading; E₀h/(C²f) in A's coordinate velocity | **AGREE** (K6d; R6 recomputed). |
| G-3 | c3 leaves list (c) | **AGREE** (test 4). |
| G-4 | GEO-I-3's "RP premise 2 (IMPORT) for the moving clock" and 5a use (2) become M-4 by substitution on K-CLASS with POS | **AGREE AFTER CORRECTION**: name S-H, S-I with M-4's labels (CI-5). |
| G-5 | SPEC 3.6 (α): q at f = 1; k = f/γ(u) at every f > 0 | **AGREE.** |
| G-6 | the GR3 sentence at the scope of the C3 derivation after CC-14 | **DOES NOT AGREE as worded** after CHECK-C3-8F: the scope sentence it adopts is superseded by `invariant_signed_dichotomy` (CI-2). |

Totals, item by item (statement 5 split into its parts a, b, c): 6 AGREE (1a, 2, 8, G-2, G-3, G-5), 10 AGREE AFTER CORRECTION (1, 1b, 3, 4, 5b, 5c, 6, 7, G-1, G-4), 2 DOES NOT AGREE as worded (5a, G-6), each with its computation and its corrected text. 15 corrections (section 15; CI-13 is for a Lean writer, CI-15 for the controller). No alarm.

---

## 1. The premise table, audited before recomputing (T1 point 1)

| Row | Label in the derivation | Audit |
|---|---|---|
| A3.2 | AXIOM | Correct; used only for energies (step 4); the momentum converts by the derivative of a composition (T1a), not by A3.2. No amount is carried from one observer to another as one number: the whole's law holds 𝓜/k (A3.3 with the whole's own rate). |
| A3.3 | AXIOM for the platform; DEFINITION for the moving whole | Correct; matches CIRC_I_GENERAL line 43 and `Circumstances.lean` ("a DEFINITION of the amount in its law (in M-4 a hypothesis of the conjunct; CHECK-C1, correction 2)"). |
| SA-4 | DEFINITION, "dτ = f(x)dt on its clock, dℓ² = h(x)(dx, dx) on its rods" | Correct with one precision: SA-4's printed mathematics is dℓ_d = B_d(p)·dx_d (`SECONDARY_AXIOMS_v0.6.md`, line 323); the general symmetric h is the frozen c5's reading of it (FREEZE-GEO-DEFS 3.1, item 7: "SA-4: dℓ² = h(dx, dx); dℓ_d = B_d dx_d is the diagonal case"). The row cites "the corrected c5's f and h", so nothing is hidden. |
| K-CLASS | HYPOTHESIS | Correct as a hypothesis of the derivation. **Not stated in M-4's docstring**, whose reading of fx/γ as P's clock rate in A's units needs it: outside K-CLASS that reading misses dτ/dt by the factor (1 − β/(C²f²)) (K4d). CI-4. |
| POS | HYPOTHESIS (M-4's `hfx`; E an inner-product space) | Correct; it is M-4's own hypothesis, inherited. What the expressions do where it fails is section 5 (K5). |
| BELOW-C | HYPOTHESIS (M-4's `hu` by S1′) | Correct (`below_C_iff`). |
| M-4 | PROVED, review pending; labels of `obsClock` quoted from `Circumstances.lean` lines 89 to 96 | The quotation is exact (I read lines 70 to 110). **Incomplete:** SR-1's anchors are given as "include A3-M"; the same lines list also "every uniformly moving frame is valid" (HINT msg_609; its split A-1 to A-3 UNTRACED), S-H and S-I (unconfirmed readings of registry 1.0, gap D-1), REG, O-MERGE and O-MOTION. S-I (the energy factor depends on the speed only) is load bearing for `energyFactor C u = gam (1/C²) ‖u‖` in every direction. CI-5. |
| SA-5 | FOLLOWS (SR-1: SR-L12, SR-L14, SR-L15) on (L), A3 with A3-M, O-MERGE, O-MOTION, registry 3.2, msg_609 | Matches SA-5's "Derived" line. Precision: SR-L12, SR-L14 are written on one line (scalar w; `Circumstances.lean`: "SR-L12's flags on file (speeds on one line …)"); the vector momentum γE₀u/C² in every direction (step 4, R4) also rests on S-I. CI-5. SR-L12 has no sign condition on H 0 = E₀ (read in `FromConservation.lean` line 488): rest energies of any sign are covered. |
| γ-STORE | UNTRACED | Correct; used only by the action route and step 5. |
| VAR | IMPORT | Correct. |
| C3-PREM | as labelled in DERIVE-ENERGY-C3 | Correct; since CHECK-C3-8F, (8f)'s consequences need eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1 (CI-8). |
| OWN-1 | CoLocation, CURV-M31 formal readings of HINTs; EXT-CLOCK UNTRACED | Correct. |
| R14 | DERIVED on the still class | Correct; used only in step 6, as a computation. |
| GR3; GR-MET | IMPORT, comparison side only | Correct; never used as a premise. |
| (missing) S1, u = f⁻¹V | none | DERIVED from SA-4 and the definition of a velocity reading, on K-CLASS. CI-6. |

**Silent entries looked for.** One number for the amount carried across observers: none. Zero divergence as conservation: none. General relativity's description of a region taken as given: none (step 7 (b) uses CIRC_I_GENERAL J1's line element only to say where the substitution stops, labelled there as "a frame of the calculation, not a premise"; step 6 uses R14's metric, DERIVED on our side). Straightest paths: none. A delay in our own description: none. A place singled out: POS, inherited from M-4's `hfx` (test 9). An older document as a source: GEO-I-3 and GEO.centre are the objects under test, not sources; paper 1 does not occur. Every use of conservation names its item (A3.2 for energies, A3.3 for the amount in each law).

---

## 2. What I recomputed (T1 point 2)

| Id | What | Result |
|---|---|---|
| K1 | h(u, u) = h(V, V)/f² for u = V/f, every symmetric h, n = 2, 3 | PASS |
| K2 | f/γ(u) − k = 0 **unsquared** (the deriver's S2 compares squares); and 2000 random points at 60 digits | PASS |
| K3 | both directions of the speed reading; the reading that drops the platform's clock misses k² by h(V, V)(f² − 1)/C² | PASS |
| K4 | a line element with a joining term b: (dτ/dt)² = f² − 2b·V/C² − h(V, V)/C²; k² − k_J² = 2b·V/C²; k_J·γ_rel = f(1 − b·V/(C²f²)) (CIRC_I_GENERAL J1 recomputed from the metric); f/γ_rel = k_J/(1 − b·V/(C²f²)) | PASS, n = 2, 3 |
| K5 | the domain: real f < 0; complex f (bilinear and Hermitian squares); h not positive definite; past C | PASS (section 5) |
| K6 | P_i, H_A = E₀f²/k = fγE₀, the squared root form for every sign, the root's sign for E₀ < 0 (exact and 1000-point sweep), the coefficient at rest | PASS |
| K7 | T-1 (momentum unchanged, energy ×f, inertia ÷f) on a general cubic and on an exp-sqrt member of my own; T-2; C3-X at rate f; the invariant and P = Hu/C² in A's units | PASS |
| K8 | GR3: k ≥ q for every store that keeps its invariant on a forward clock (3000 members), equality exactly on the centre's (k, dk); the clause "wherever a negative entry rides off" tested and false as a universal (1000 members); (7c) at rate f | PASS |
| K9 | equal clocks at one event exactly at equal speeds; TEST: γ(3C/5) = 5/4, clocks f and 4f/5 (CHECK-FREEZE-GEO-DEFS C3 recomputed) | PASS |

---

## 3. Test 1 · `moving_observer_reads`: where it is, what it assumes, and whether the substitution meets it

- **File and line.** `LEAN\gemini\Proofs\General\Motion.lean`, line 592 (docstring lines 553 to 591; module header lines 52 to 59).
- **Hypotheses.** `E` any real inner-product space (`NormedAddCommGroup`, `InnerProductSpace ℝ E`); `S : Setting` (G, C, 𝓜 > 0); `fx mx : ℝ`; `hfx : 0 < fx`; `hmx : fx * mx = S.M`; `u : E`; `hu : ‖u‖² < S.c²`. The last conjunct has its own hypotheses (a still arrangement and a free path from rest) and is not used by the substitution.
- **Class.** GENERAL ("every space of places, every moment, every clock rate and amount at the place, every velocity below C; no arrangement is named in the pointwise conjuncts"); state PROVED, review pending (GR_PROMPT §2).
- **What its Lean carries, exactly.** The clock conjunct is SR-L8's identity γ(τ − κ‖u‖(‖u‖τ)) = τ/γ and the facts of the number fx/γ (0 < fx/γ ≤ fx; u = 0 ⟺ fx/γ = fx). That fx/γ IS P's clock rate in A's units is M-4's docstring reading, with its labels (CS-P11 IMPORT, reduced; BRIDGE, LOCAL through `hB`). The substitution therefore carries exactly what M-4 carries, no more.
- **The substitution, hypothesis by hypothesis, for N wholes at N places.** For each whole w at x_w: `E` := (ℝⁿ, h(x_w)) is an inner-product space exactly where h(x_w) is positive definite (POS); `hfx` exactly where f(x_w) is a positive real number (POS); `hmx` by mx := 𝓜/f(x_w) (exists since f > 0); `u` := f(x_w)⁻¹V_w is a velocity relative to the observer on the platform there, read on its rods and clock, exactly on K-CLASS (test 2); `hu` exactly where h(V_w, V_w) < C²f(x_w)² (`below_C_iff`). Each whole has its own data; nothing ties one whole to another (`n_wholes_n_clocks` takes a separate inner-product space `Ew w` for each). **Every hypothesis is met at every place the derivation claims (the class K-CLASS ∧ POS ∧ BELOW-C), and at no other.** Members exist (K-L5 `members_exist`: f = fx > 0 any, V = 0, and a moving member V = (C·fx/2)e).

---

## 4. Test 2 · u = V/f: its label, and both directions

**Label.** DERIVED. The observer on the platform at x reads, by SA-4 (DEFINITION), A's step dt as f dt on its clock and the whole's step dx = V dt as √h(dx, dx) on its rods; a velocity reading is rod length per clock time (DEFINITION); that the platform's clock reading of the whole's step is f dt, with no part from dx, is K-CLASS (HYPOTHESIS). So u = f⁻¹V and ‖u‖ = ‖V‖/f follow from definitions on one hypothesis. It is the same statement as CIRC_I_GENERAL A2 ("K's observer on the platform reads O's speed as |u|² = h(v, v)/f² (its rods h, its clock f dt)").

**Both directions.**
- **If the platform read another speed, would the clock still be k?** No. Below C and at f > 0, f/γ(u′) = k exactly when ‖u′‖ = ‖V‖/f (K-L1 `clock_iff_speed`, Lean; K3a: (f q(w))² − k² = (v²/f² − w²)f²/C²). The direction of u′ does not enter; only its speed does.
- A reading that drops the platform's clock (u′ = V on the rods) gives f√(1 − h(V, V)/C²), which misses k² by h(V, V)(f² − 1)/C² (K3b): zero only where f² = 1 or V = 0.
- A description with a joining term: the platform's own reading there gives f/γ_rel = k_J/(1 − β/(C²f²)) with β = b·V, which is neither GEO-I-3's k nor the whole's dτ/dt = k_J (K4c, K4d). So the substitution is tied to SA-4 with K-CLASS, and to nothing chosen.

---

## 5. Test 3 · The algebra f/γ(u) = √(f² − h(V, V)/C²) and its domain

Recomputed exactly: with ‖u‖ = sC (0 ≤ s < 1), h(V, V) = f²C²s², and f/γ = f√(1 − s²) = √(f²(1 − s²)) = k for f > 0 (K2, unsquared; Lean `clock_substitution`, `geoClock_eq`).

The domain, every case computed (x := h(V, V)/C²):

| Where | f/γ(f⁻¹V) against k = √(f² − x) | M-4 |
|---|---|---|
| f > 0 real, h positive definite, x < f² | **= k** exactly | applies |
| f > 0 real, x = f² | γ has no value; k = 0 | `hu` fails |
| f > 0 real, x > f² | both continue to the same imaginary number with principal roots (K5g); in the Lean both are 0 by convention (K-L4 `substitution_beyond_C`) | `hu` fails; no reading |
| f < 0 real (c5 imposes no sign) | **= −k** for every V below C (K-L2 `clock_sign_neg_f`, Lean; K5a) | `hfx` fails |
| f complex, Re f > 0, x ≥ 0, square of u read as h(u, u) = x/f² | = k (K5b, 1990 of 1990) | `hfx` fails; u not real |
| f complex, Re f < 0 | = −k (K5b, 2010 of 2010) | fails |
| f = iφ, φ > 0 (F = f² < 0), x ≥ 0 | = k (K5c) | fails |
| f = −iφ, φ > 0 | = −k (K5d) | fails |
| f = iφ, φ > 0, x < −φ² (h not positive definite) | = −k (K5e) | fails |
| f = iφ, square of u read as the Hermitian x/\|f\|² | never ±k for V ≠ 0 (K5f) | fails |

So the squares agree for every complex f ≠ 0 with the bilinear square, and the roots agree only on the branch where f·√(1 − x/f²) is the principal root. None of these continuations is a reading: no observer on a platform reads a speed there, and M-4 has no conjunct. The derivation's step 7 (a) and n1 state this. What it does not state: for real f < 0 the expression gives −k, so GEO-I-3's printed k = √(f² − h(V, V)/C²) and M-4's form f/γ(u) differ in sign there (CI-9). Which clock a whole keeps there stays not yet understood (n1); nothing here closes it.

---

## 6. Test 4 · "c3 not needed" under rule 9: everything c3 would have carried

c3's whole text (`space-inertia\SPEC.md`, line 54): "**c3 (conditional)** `centre_clock_at_rate_f`: only if a1 finds GEO-I-3's k or GEO.centre's H_A not a substitution into `moving_observer_reads`, A3.2 and SA-5. Claude (clock rates). Not freezable now." With it: line 57 (G8 "and c3 only if a1 needs it"), line 82 (list (c) "c3 only if a1 finds no substitution"), and the claims it would have held, 2.7 and 3.7.

| What c3 would have carried | Where it is carried now | Lost? |
|---|---|---|
| A Lean holder for 3.7's centre clock at rate f, k = √(f² − h_ijV^iV^j/C²) | M-4 (`moving_observer_reads`, PROVED, review pending) with the substitution shown on the page (G2: the document calls the result and shows the substitution); the algebra S2 is mathematics (√(f²y) = f√y for f > 0), shown in the page's text; `clock_substitution`, `centre_clock_is_M4` stay scratch tests | No. Listed: no library Lean statement writes k = f/γ(f⁻¹V); the page carries it as a substitution |
| 0 < k ≤ f; k = f exactly at V = 0; the amount 𝓜/k in the whole's law | M-4's conjuncts by the same substitution (`centre_clock_is_M4` reads them off M-4) | No |
| A holder for GEO.centre's H_A and P_i | SA-5 (SR-L12, SR-L14, SR-L15, `FromConservation.lean`) and A3.2 (axiom), with R1, R2 shown | No, for E₀ ≥ 0 as printed; for E₀ < 0 the root form needs CI-1 (the derived statement H_A = fγE₀ is unchanged) |
| The coefficient at rest | step 4 R5, R6 (G-2) | No |
| The condition itself (a1 decides) | a1 is decided: the condition is not met | Nothing left to carry |
| "Claude (clock rates)"; "Not freezable now" | moot once c3 leaves | No |
| G8's conditional "+1" | G8: N = 1 (c1) | No |
| The places where M-4 does not apply (f not a positive real number) | c3 was never about them; step 7 (a) and n1 state them as not yet understood | No (CI-9 adds the sign for f < 0) |

Verdict: removing c3 drops no result. The one form not kept, a library Lean statement of the substituted clock, is not required by the proof gate (G2, G7) and is listed here so that it can be seen.

---

## 7. Test 5 · H_A, C3 at rate f, and the N-whole statement, each against its carrier

- **H_A against A3.2 and SA-5.** SA-5's H = γE₀ is the energy the observer on the platform reads of the whole moving at u (SR-L12, no sign condition on E₀); A3.2 converts it by that observer's f: H_A = fγE₀. Recomputed: H_A = P_iV^i − L_t = E₀f²/k = fγE₀ exactly (K6b, K6e). P_i = E₀h_ijV^j/(C²k) = h_ij p^j, p = γE₀u/C² (K6a; `readings_at_rate_f` (iii)). The squared root form holds for every sign (K6c). **The root form H_A = f√(E₀² + C²‖p‖²) holds for E₀ ≥ 0 only; for E₀ < 0, H_A = −f√(…)** (K-L3, K6g). Carrier strength: SA-5's SR-L15 is a statement of squares (H² − (κ/χ²)P² = E₀²), so the carrier gives the square; the sign comes from H = γE₀. AGREE AFTER CORRECTION (CI-1).
- **C3 at rate f against C3's checked statements.** T-1: d(K^A)(V) = dK(u), K^A(V) − dK^A(V)(V) = f(K(u) − dK(u)(u)), d²K^A(V) = f⁻¹d²K(u) (K7a to K7c on two members of my own; T-1a, b in the deriver's Lean). T-2: f·q(V/f) = k(V) (K7d). C3-X at rate f: kᵢ^A = k(1 + δᵢ(1 − k/f)) (K7e). Every statement of C3 between readings of one kind holds unchanged; the store invariant becomes (H_A)² − C²f²‖P‖² = f²e², the same condition (K7f); SA-5's P = Hu/C² becomes P = H_A V/(f²C²) in A's units (K7g); inequalities such as kᵢ ≥ q convert because f > 0. The derivation's step 5 sentence "each side converts by the same factor" needs this precision (CI-7). With CHECK-C3-8F: every use of (8f) carries eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1 (CI-8).
- **N wholes against M-4 per whole and CHECK-FREEZE-GEO-DEFS C3.** (N) is M-4 at each whole's own data; (W): at one event (common f and h) k_w = k_w′ ⟺ ‖V_w‖ = ‖V_w′‖ ⟺ the platform reads equal speeds (K9a; Lean, both directions). AGREE. One sentence says more: "The corrected c5's `ClockOnPlatform P τ` is the case V = 0 of (N)". (N) at V = 0 gives the rate f of the observer on the platform; `ClockOnPlatform` is a3's target for a whole's OWN clock τ, "named, not imposed" (FREEZE-GEO-DEFS 3.3), and that a whole's own clock keeps the co-moving observer's rate is n3 here. CI-3.

---

## 8. Test 6 · GR3 against the fixed C3 derivation and CHECK-C3-8F

The exact form (CHECK-C3-8F, section 2; `invariant_signed_dichotomy`, `LEAN\patterns_codex2\check_c3_8f\CheckC38f.lean`, line 385): for entries of any sign, every entry of nonzero energy on a forward clock keeping its own invariant at V, and the value half Σᵢeᵢkᵢ(V) = (Σᵢeᵢ)q(V): **either** every entry of nonzero energy rides the centre's clock at V, its derivative included, **or** a positive entry and a negative entry both run off it, each faster. At rate f this holds unchanged (T-1; K7f for the invariant; the side kᵢ ≥ q converts by f > 0).

Against the derivation's sentences (section 0 item 7; section 6; G-6; section 10):
- "with every entry positive or with every negative entry on the centre's clock, [GR3 can fail store by store] only where a store's own invariant breaks": **true** as a sufficient condition (the two cases in which the second branch is empty); not the exact scope, which is "unless a positive entry and a negative entry both ride off the centre's clock", for stores of nonzero energy.
- "where a negative entry rides off the centre's clock, it can fail with every store's invariant kept (C3 (7c))": **false as a universal.** Computation: every positive entry on the centre's clock, one negative entry eₙ < 0 off it keeping its invariant; the invariant forces kₙ ≥ q, with equality only on the centre's (k, dk) (K8a, K8b); the value half then reads eₙ(kₙ − q) = 0, impossible with kₙ > q (K8c: 1000 members, residual strictly negative). The true clause: "where a positive entry and a negative entry both ride off the centre's clock" ((7c): equal and opposite entries on the platform's clock f, K8d to K8f).
- "on C3-X every store off the centre's clock breaks it ((8f))": needs eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1 (CHECK-C3-8F `c3x_g_sharp`, `store_8f`; for δᵢ > 1 or δᵢ < −2 a store off the clock keeps its invariant at one nonzero speed, `bound_needed`).
- The deciders: single-store readings (DO-7, `lab_rate`) stand; CHECK-C3-8F adds that a store's own pair decides in every case with eᵢ ≠ 0 (dkᵢ(V) = −Pᵢ/eᵢ, kᵢ(V) = (Hᵢ − Pᵢ(V))/eᵢ), and that for a store of zero energy only its laboratory phase rate does.

The corrected text is CI-2 and CI-8.

---

## 9. Test 7 · `space-flavour` a2 (the one joint check)

`space-flavour\SPEC.md` list (a), a2: "the one joint check, run once: `pattern-flavour` a6 = `attr-mixing` a2 = `quark-up` c4: is MX-P05's clock half an instance of `moving_observer_reads` (f_O = f/γ), and does anything on file carry H = γE_* for an energy carried by the moving whole? The result is held at 3.11."

- **The clock half: answered**, for the clock of the observer moving with the whole: at f = 1, `carried_flavour_clock`'s branch g = √(1 − V²/C²) is M-4's 1/γ(u) with u = V; at every f > 0 on K-CLASS, k = f/γ(f⁻¹V) (step 2), and the carried functions convert by T-1. Its label becomes FOLLOWS on M-4's labels (CS-P11 IMPORT, reduced: A3-M unless O-LIGHT, S-H, S-I, BRIDGE, LOCAL), not "DERIVED on A3", the wording `pattern-flavour` a6 anticipates ("If so MX-P05 is DERIVED on A3").
- **What it leaves.** (i) MX-P06: that the carried store keeps the moving whole's clock (UNTRACED; HINT msg_886 beside it), which is the K_F form of n3 here. (ii) The second question for an energy carried by the whole: SA-5's SR-L12 then A3.2 give H = γE₀ (×f) for the WHOLE read by the platform; for one store E_* carried by it, H = γE_* needs that store read as a body (INV-STORE: A3-M for each store, UNTRACED) or on the centre's clock (MX-P06; γ-STORE, EXT-CLOCK), as the derivation's own action route says. (iii) The own time along a path, τ = ∫ f/γ dt (`space-flavour` c5): the substitution gives its integrand at each event, not the card. (iv) The places outside K-CLASS, POS, BELOW-C.

CI-14.

---

## 10. Test 8 · Rule 8: the premises of general relativity touched, where they stop holding, what decides

- **GR3, "every clock at one place runs at one rate, whatever it is made of"** (SA-4, "Not included"; OBSERVATIONS DO-7: "GR3: one proper clock for every store of a body").
  - *Rest half.* One factor f for every energy read at a place is inside A3.2 (SA-4's row "GR3; OWN-1"). At V = 0 every store's clock in A's units is f·kᵢ(0).
  - *Motion half, where it stops holding by this mathematics, at every f > 0.* On C3-X with −2 ≤ δᵢ ≤ 1: GR3 fails store by store at every nonzero velocity while every reading of the whole is SA-5's, and each store of nonzero energy off the centre's clock breaks its own invariant. Where a positive entry and a negative entry both ride off the centre's clock ((7c) at rate f: two equal and opposite entries on the platform's clock f): GR3 fails with every store's invariant kept and every reading of the whole SA-5's (K8d to K8f). Otherwise the stores' own invariants carry GR3's motion half for every store of nonzero energy (`invariant_signed_dichotomy`). General relativity writes GR3 for every body as a premise; the burden is on it.
  - *What decides.* A single store's own pair, or its laboratory phase rate at a known speed (DO-7; `lab_rate`), at a place of known f converted by A3.2; for a store of zero energy, only its laboratory phase rate. None on file.
- **One clock rate per event** (FREEZE-GEO-DEFS section 7, item 5: one metric gives each event one time–time component, every clock read off it).
  - *As a slot of a definition* (one rate per Form per event): stops holding by (W) at every event that two wholes pass at different speeds relative to the platform there (step 3, on M-4's labels). The derivation states this in step 3 but names no premise of general relativity for it in section 6 (CI-10).
  - *As "every clock read off one metric"*: on K-CLASS the rates k_w coincide in value with the proper times of R14's metric (step 6); that coincidence is a computation, never a result. Outside K-CLASS, the two routes differ: the platform's reading with M-4 gives f/γ_rel; the metric with a joining term gives k_J = (f/γ_rel)(1 − β/(C²f²)) (K4c, K4d). Our side derives no description there (M-3, M-5), so which a whole keeps is not yet understood, and the burden is on the premise. *What could decide:* clocks carried at equal speeds relative to the platform at a common place, with b·V of opposite signs (along the joining term and against it), compared in A's time: M-4's route gives them equal rates, the metric's gives rates whose ratio is (1 − β₁/(C²f²))/(1 − β₂/(C²f²)). None on file is named here.
- **Not touched:** the step by which general relativity merges the frames' values into one causal boundary (no causal boundary enters; every statement is at one event).

---

## 11. Test 9 · The proof gate (G1 to G10), and GENERAL or SPECIFIC for every result cited

- **N bodies, N places, N clocks:** every index type of wholes, each at its own place with its own rods and its own clock (`n_wholes_n_clocks`). PASS.
- **No approximation:** every statement exact below C. PASS.
- **No place singled out:** POS is M-4's own `hfx`, a hypothesis on the readings at a whole's own place, not a region; L does not occur. The places it excludes (f ≤ 0, f complex, h not positive definite) are listed with what the expressions give there (section 5) and with n1. PASS, with CI-9.
- **The number test:** 2, 3, 4 coordinates appear in checks only (tests of "any number"); powers and ½ are produced by the mathematics. **The 3C/5 line** of step 3 ("a whole on a platform and a whole at 3C/5 at one event: f against 4f/5") is a specific case in the text, illustrating (W); G8 reports T = 0 and calls it "a test of (W), not a worked example". By PROOF_GATE 5a it is a toy calculation (it illustrates a general result) and is listed to the author, or it leaves the text and (W) stands alone. CI-11.
- **G2:** the substitution is on file in general (CIRC_I_GENERAL A1, A2; `obsClock`): I read both; PASS. **G7:** c3 not needed: PASS (test 4). **G8:** N = 0, S = 0, W = 0; T = 0 or 1 by CI-11.
- **GENERAL or SPECIFIC, every result cited:** `moving_observer_reads` GENERAL (review pending); `energyFactor_facts`, SR-1's `gam_sq`, `moving_clock`, `energy_function`, `rest_energy_relation` GENERAL (SR-L12, SR-L14 on one line: S-I carries the other directions); `obsClock` GENERAL (DEFINITION); `bridge_between_two_places`, `clockStep_from_conservation` GENERAL; E3's `own_clock_deriv`, `carried_centre_momentum`, `finite_speed_tensor` GENERAL as the C3 derivation cites them; `CoupledAction.*` INSTANCE (f = 1, one direction), as the derivation says; OWN-1's `one_clock`, `centre_reading` GENERAL on their premises (M31 = Fin 4, the allowed case; only the speed |V| enters); CHECK-C3-8F's `invariant_signed_dichotomy`, `edge_7c` GENERAL (scratch); the derivation's 12 scratch statements GENERAL (section 12).

---

## 12. Lean: each statement against the derivation; emptiness; axioms

| Statement (line in the copy) | Says what the derivation says? | Class |
|---|---|---|
| `speed_read` (37) | S1's norm part, exactly | GENERAL |
| `below_C_iff` (41) | S1′, both directions | GENERAL |
| `geoClock_eq` (47) | T-2; holds as stated for every V (both sides follow the same `Real.sqrt` convention past C) | GENERAL |
| `clock_substitution` (59) | S2, exactly below C. **Stated with no speed bound:** past C both sides are 0 by Lean's conventions (K-L4), so the statement there carries no reading. Not a defect of the derivation; if it is ever promoted, add `hV` or a docstring line (CI-13) | GENERAL |
| `centre_clock_is_M4` (73) | calls M-4 itself at u = fx⁻¹V; S1, S2, the bound, 0 < k ≤ fx, k = fx ⟺ V = 0, the amount. Omits M-4's rulers and length conjuncts, which the text reads off M-4 directly: weaker than the text's list, not false | GENERAL |
| `n_wholes_n_clocks` (101) | (N), each whole its own `Ew w`, f, m, V | GENERAL |
| `clock_of_each_whole` (112) | (W) with ‖V‖ on the rods; equal to the platform's speed reading at one common f > 0 (`speed_read`) | GENERAL |
| `geoClock_pos_sq` (133) | k > 0, k² = f² − ‖V‖²/C² below C | GENERAL |
| `geoClock_hasFDerivAt` (142) | dk(V) = −(1/(C²k))⟨V, ·⟩ | GENERAL |
| `readings_at_rate_f` (176) | (i) to (iii) exactly; (iv) is the SQUARE of the root form, which is the true strength for every sign: weaker than the text's R3, and R3 as written is false for E₀ < 0 (K-L3) | GENERAL |
| `transport_readings` (232) | T-1a, T-1b, for every f ≠ 0; T-1c is sympy only, as the derivation says | GENERAL |
| `transport_one_function` (252) | the sum of N clocks converts term by term | GENERAL |
| mine: `div_energyFactor_eq` (272), `clock_iff_speed` (281), `clock_sign_neg_f` (310), `root_form_negative` (329), `substitution_beyond_C` (353), `members_exist` (367) | K-L1 to K-L5 of this report | GENERAL |

**Emptiness.** `members_exist`: for every setting, every fx > 0 and every unit vector e, mx := 𝓜/fx meets `hmx`, V = 0 and V = (C·fx/2)e meet the speed bound, and the moving one is not zero. So `centre_clock_is_M4`, `n_wholes_n_clocks` (with V = 0 for every whole), `readings_at_rate_f`, `geoClock_hasFDerivAt` and `clock_iff_speed` all have members, a moving one included. `transport_readings` has the member K = 0.

**Axioms.** All 18 statements print `propext`, `Classical.choice`, `Quot.sound` only (`compile.log`).

---

## 13. The author's words, and the pull in both directions (T1 points 5, 7)

- **Quotations, compared with `GR-Dec 3\chris_words\`:** msg_886 ("Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1"), msg_888 ("I don't thibk so, because curvature is a function of m3,1 not m3,m1,<internal spaces>") and msg_938 (its sentences as quoted in the derivation's section 0) are exact, each a HINT. The DO-7 and GR3 lines of OBSERVATIONS_v0.1 (line 241), BRIDGE_PROOF E1 (line 142), CIRC_I_GENERAL A1, A2, J1, J2 (lines 68, 69, 133, 134), GEO-I-3 (OBJECT_GEOMETRY_v0.1 line 290) and QVET_1's DT-5 line (line 139) are exact.
- **Does a result read against his words?** (W) gives wholes at a common place, moving differently, different clocks. msg_886 speaks of the parts of a particle, which share its place AND its motion; (W) gives them a common clock. No conflict; no alarm. The reading of msg_886 as "the parts of one whole share its clock" is CHECK-FREEZE-GEO-DEFS C3's, checked.
- **Where the derivation concludes that a sentence of the author's is shown.** "QVET_1's DT-5 line … is closed for the clock factor: it FOLLOWS by M-4 at its labels." The line enters at step 2; it is derived there on M-4's labels, which include IMPORT and UNTRACED anchors; msg_938's "from conservation laws" is not shown by it in full, and the derivation does not say it is. Agreed as written. `ClockOnPlatform` (step 3) is the place where a target named from msg_886 is said to be an instance of (N) when it is not derived by (N): CI-3.
- **Toward the textbook.** k has the form of a proper time on a metric without a joining term; the derivation does not use that agreement and says so (section 6, last line). Recomputed without any metric (K2 from M-4's expression alone). No "cannot" conclusion rests on general relativity's description.
- **Both directions of a tested equivalence** (T1 point 8): (W) both ways (Lean); f/γ(u) = k ⟺ ‖u‖ = ‖V‖/f both ways (Lean, K-L1); "c3's condition not met" tried against every way the substitution could fail (section 5): it fails only off the class, where c3 was never meant to hold.

---

## 14. Unfounded objections, with the place that answers each

The derivation's own seven (its section 10), each checked against its answering place, then the ones I add from its premise table and law list.

1. "k is proper time in general relativity's metric, so it is an import." Answered: step 2 (M-4 with SA-4 at one event, no metric); this check K2 recomputes it from M-4's expression alone; section 6 (GR-MET).
2. "M-4 is stated for an observer, not for a body's internal clock." Answered: step 2 substitutes the observer moving with the centre; that the internal wave keeps that clock is stated apart (section 4 (i), n3).
3. "GEO-I-3's velocity is A's coordinate velocity, M-4's is the platform's." Answered: step 1; this check section 4 (both directions).
4. "H_A needs a conjunct M-4 does not have." Answered: step 4 (A3.2 after SA-5; BRIDGE_PROOF E1); card c3's condition names A3.2 and SA-5.
5. "One clock per event is enough for every whole at that event." Answered: step 3 (W); CHECK-FREEZE-GEO-DEFS C3.
6. "The C3 results hold only at f = 1." Answered: step 5 (T-1, T-2); this check K7.
7. "The substitution singles out the places where f > 0." Answered: section 2 (POS is M-4's own hypothesis on a whole's readings, not a region); step 7 (a); this check section 5 (what the expressions give at every other place).
8. "u = V/f is a premise put in by hand." Answered: step 1 (SA-4, DEFINITION, on K-CLASS); this check section 4.
9. "M-4's review is pending, so nothing follows." Answered: n5 (the substitution inherits that state and is stated at M-4's labels); the mathematics of the substitution stands on its own (`clock_substitution`).
10. "A negative rest energy makes H_A meaningless." Answered: H_A = fγE₀ holds for every sign (`readings_at_rate_f` (ii)); only the root form takes the sign (CI-1).
11. "The clock where f is imaginary is the analytic continuation of k." Answered: step 7 (a), n1; this check section 5: the continuation depends on the branch and on how the square of u is read, and no observer on a platform reads there.
12. "Without c3 the page has no Lean for 3.7." Answered: G2, G7 (the page calls M-4 and SA-5 with the substitution shown); this check section 6.
13. "Because k agrees with general relativity, the result is general relativity's." Answered: section 6, last line (agreement is never a result and is not used); the clock is derived per whole from readings (steps 1 to 3).

---

## 15. Corrections, for the fix round (id, place, old words, new words, why)

**CI-1 · the root form and the sign of E₀** (section 0 item 3; step 4 line (R2, R3); step 4's third bullet; section 4 (iii); G-1's new text; section 8 G6).
- Old (step 4): "**H_A = f·γ(u)E₀**,  and  **H_A = f√(E₀² + C²‖p‖²)**.  (R2, R3)"
- New: "**H_A = f·γ(u)E₀** for every E₀, and **H_A² = f²(E₀² + C²‖p‖²)**; so H_A = f√(E₀² + C²‖p‖²) for E₀ ≥ 0 and H_A = −f√(E₀² + C²‖p‖²) for E₀ < 0 (CHECK-DERIVE-INERTIA-A1, `root_form_negative`). (R2, R3)"
- Old (section 0 item 3): "GEO.centre's root is f times SR-L15's root: H_A = f√(E₀² + C²‖p‖²), p the platform's momentum reading." New: "GEO.centre's root form is f times SR-L15's root for E₀ ≥ 0: H_A = f√(E₀² + C²‖p‖²), p the platform's momentum reading; for E₀ < 0 it is −f√(E₀² + C²‖p‖²)."
- Old (step 4, third bullet): "h^{ij}P_iP_j = ‖p‖², so GEO.centre's H_A = f√(E₀² + C²h^{ij}P_iP_j) is (R3)." New: "h^{ij}P_iP_j = ‖p‖², so GEO.centre's H_A = f√(E₀² + C²h^{ij}P_iP_j) is (R3) for E₀ ≥ 0; for E₀ < 0, H_A = −f√(E₀² + C²h^{ij}P_iP_j)."
- Old (section 4 (iii)): "H_A = f·γ(u)E₀ = f√(E₀² + C²‖p‖²): A3.2 after SA-5 (step 4)." New: "H_A = f·γ(u)E₀ (every sign), = f√(E₀² + C²‖p‖²) for E₀ ≥ 0 and −f√(…) for E₀ < 0: A3.2 after SA-5 (step 4)."
- G-1's new text: after "= f·γ(u)E₀ is A3.2 after SA-5 (step 4)" add "(the root form for E₀ ≥ 0; −f√(…) for E₀ < 0)". G-2: add "GEO.centre's printed root form holds for E₀ ≥ 0; for E₀ < 0 it carries the sign of E₀".
- Section 8, G6: "(k, P_i, H_A, the root form, …)" → "(k, P_i, H_A, the root form with the sign of E₀, …)".
- Why: the class takes rest energies of any sign (state line, section 2); for E₀ < 0, fγE₀ < 0 ≤ f√(…) (K6g, K-L3). Not a weakening: H_A = fγE₀ stands for every sign; the root form is restated at its true scope.

**CI-2 · GR3, at the exact scope of CHECK-C3-8F** (section 0 item 7; section 6 "Its motion half" and "What could decide"; G-6; section 10 "Rule 9").
- Old (section 0 item 7): "GR3 can fail store by store only where a store's own invariant breaks, with every entry positive or with every negative entry on the centre's clock; where a negative entry rides off the centre's clock, it can fail with every store's invariant kept (C3 (7c), CC-14)."
- New: "With each store of nonzero energy keeping its own invariant on a forward clock and SA-5's value half for the whole, either every such store rides the centre's clock at V, its derivative included, or a positive entry and a negative entry both run off it, each faster (CHECK-C3-8F, `invariant_signed_dichotomy`); this holds at every clock rate f > 0 (step 5). So GR3 can fail store by store, for stores of nonzero energy, only where a store's own invariant breaks, unless a positive entry and a negative entry both ride off the centre's clock: never for a whole whose nonzero entries all have one sign, nor where every entry of one sign rides the centre's clock. Where a positive entry and a negative entry both ride off it, it can fail with every store's invariant kept (C3 (7c): at rate f, equal and opposite entries on the platform's clock f)."
- Old (section 6, motion half): "With every entry positive, or with every negative entry on the centre's clock, it can fail store by store only where a store's own invariant breaks ((6d), `invariant_store_C3`; `signed_one_sided`), and on C3-X every store off the centre's clock breaks it ((8f)). Where a negative entry rides off the centre's clock, it can fail with every store's invariant kept ((7c): the part off the centre's clock carries zero net energy)."
- New: "For stores of nonzero energy it can fail store by store only where a store's own invariant breaks, unless a positive entry and a negative entry both ride off the centre's clock (CHECK-C3-8F, `invariant_signed_dichotomy`; its instances with the second branch empty: every entry positive, (6d), `invariant_store_C3`; every negative entry on the centre's clock, (7b), `signed_one_sided`); on C3-X with −2 ≤ δᵢ ≤ 1 every store of nonzero energy off the centre's clock breaks it ((8f); CHECK-C3-8F `c3x_g_sharp`, `store_8f`). Where a positive entry and a negative entry both ride off the centre's clock, it can fail with every store's invariant kept ((7c): the part off the centre's clock carries zero net energy)."
- Old (section 6, what could decide, end): "in (7c), a single store's own momentum. None on file." New: "in (7c), a single store's own momentum; in every case a store's own pair, with eᵢ ≠ 0: dkᵢ(V) = −Pᵢ/eᵢ, kᵢ(V) = (Hᵢ − Pᵢ(V))/eᵢ; for a store of zero energy only its laboratory phase rate (CHECK-C3-8F, section 2). None on file."
- Old (G-6): "The C3 derivation after its correction CC-14 states this with every entry positive or with every negative entry on the centre's clock, and states that where a negative entry rides off the centre's clock, GR3 can fail with every invariant kept ((7c)). Section 6 states it at that scope: neither narrowed nor widened." New: "The exact scope is CHECK-C3-8F's `invariant_signed_dichotomy`: the stores' own invariants decide for every store of nonzero energy unless a positive entry and a negative entry both ride off the centre's clock; where they both do, GR3 can fail with every invariant kept ((7c)). The wording after CC-14 ('where a negative entry rides off the centre's clock') is false as a universal (CHECK-C3-8F, C8F-4). Section 6 states the exact scope."
- Section 10, Rule 9: "the sentence was narrower than that scope in one class ((7c))" → "the sentence was narrower than the exact scope in one class (a positive and a negative entry both off the centre's clock, (7c)), and the wording after CC-14 was wider than it (CHECK-C3-8F); section 6 states the exact scope".
- Why: K8c (the old clause fails on every member with all positive entries on the clock and a negative entry off it); CHECK-C3-8F section 2 and C8F-4, C8F-5.

**CI-3 · `ClockOnPlatform`** (step 3, last sentence; section 4 (i)).
- Old (step 3): "The corrected c5's `ClockOnPlatform P τ` is the case V = 0 of (N): dτ/dT = f(P(T))."
- New: "At V = 0, (N) gives the rate f(P(T)), the rate the corrected c5's `ClockOnPlatform P τ` names as a3's target for a whole's own clock τ; that a whole's own clock keeps the rate of the observer moving with it is a3's, and n3 here, not shown by (N)."
- Old (section 4 (i)): "at V = 0 it is the platform's f (`ClockOnPlatform`)." New: "at V = 0 it is the platform's f, the rate `ClockOnPlatform` names as a3's target (not derived here: n3)."
- Why: (N) is the clock of M-4's observer; `ClockOnPlatform` is "named, not imposed" (FREEZE-GEO-DEFS 3.3). The new text says exactly what (N) carries.

**CI-4 · K-CLASS is also a hypothesis of M-4's reading** (premise table rows K-CLASS and M-4; step 7 (b); n2).
- Row K-CLASS, add: "It is also the class in which M-4's reading of fx/γ as P's clock rate in A's units holds; M-4's docstring does not name it."
- Row M-4, add: "Its Lean clock conjunct is SR-L8's identity on SR-1's coordinates and the facts of the number fx/γ; that the number is P's clock rate in A's units is its docstring's reading, on K-CLASS."
- Step 7 (b), after "check J1 here)": add "; and M-4's own number with the platform's own speed reading there, f/γ_rel, is k_J/(1 − β/(C²f²)), not the whole's dτ/dt = k_J (CHECK-DERIVE-INERTIA-A1, K4d)".
- Step 7 (b), old: "So for an arrangement that changes in time, GEO-I-3's form of the clock is not carried, and nothing replaces it here." New: "So for a description with a term joining the time and a place (a distribution in motion, M-3, M-5, whether or not it changes in time), GEO-I-3's form of the clock is not carried, M-4's reading is not carried either, and nothing replaces them here."
- n2, old: "The clock of a whole in an arrangement that changes in time, where the readings join the time and a place (step 7 (b))" → new: "The clock of a whole where the readings join the time and a place (a distribution in motion; step 7 (b))".
- For the controller: pass to M-4's pending review that its docstring should name K-CLASS for its clock reading.
- Why: K4c, K4d; `Circumstances.lean`'s own class line ("for a frame of the calculation whose line element has no term joining the time and a place"); `Motion.lean`'s M-3, M-5 are "a distribution in motion".

**CI-5 · SR-1's anchors in full** (premise table rows M-4 and SA-5; the line "Unreviewed laws and imports"; n4; G-4's new text).
- Row M-4: "SR-1's anchors include A3-M (UNTRACED, gap D-2);" → "SR-1's anchors: A3-E, A3-P (AXIOM A3), A3-M (UNTRACED, gap D-2), 'every uniformly moving frame is valid' (HINT msg_609; its split A-1 to A-3 UNTRACED), S-H and S-I (unconfirmed readings of registry 1.0, gap D-1), REG, O-MERGE and O-MOTION (OBSERVED), C as the unit of speed (registry 3.2) (`Circumstances.lean`, the labels of `obsClock`);"
- Row SA-5, add at the end: "; in every direction also S-I (the energy factor depends on the speed only; SR-L12 and SR-L14 are written on one line)".
- Unreviewed laws, step 2: "CS-P11 (IMPORT, reduced; through it A3-M, BRIDGE, LOCAL)" → "CS-P11 (IMPORT, reduced; through it A3-M, S-H, S-I, msg_609, BRIDGE, LOCAL)". n4: add "S-H and S-I (gap D-1) under M-4 and SA-5". G-4: after "BRIDGE and LOCAL through `hB`" add ", S-H and S-I".
- Why: S-I is load bearing for `energyFactor C u = gam (1/C²) ‖u‖` and for p = γE₀u/C² in every direction; the derivation's own source lists it.

**CI-6 · a row for u = f⁻¹V** (premise table, after SA-4).
- New row: "S1 | u = f⁻¹V, ‖u‖ = ‖V‖/f: the platform's reading of the whole's velocity | DERIVED from SA-4 (DEFINITION) and the reading of a velocity as rod length per clock time (DEFINITION), on K-CLASS (HYPOTHESIS); CIRC_I_GENERAL A2 | step 1".
- Why: every premise and step carries a label (rule 7); the step is used everywhere.

**CI-7 · step 5's conversion sentence** (step 5, the paragraph after (T-1)).
- Old: "Every statement of the C3 derivation is an equality or an inequality between readings of one kind at one event, and each side converts by the same factor."
- New: "Every statement of the C3 derivation is an equality or an inequality between readings at one event; in A's units each energy carries f, each momentum none, each velocity f and each inertia 1/f, so a statement of one kind converts by one factor on both sides, and a statement that mixes kinds carries the matching powers of f (the invariant: (H_A)² − C²f²‖P‖² = f²e²; SA-5's P = Hu/C²: P = H_A V/(f²C²)); inequalities convert because f > 0."
- Why: K7f, K7g. The results are unchanged; the sentence is made exact.

**CI-8 · (8f)'s bounds** (step 5, the C3-X bullet; section 6). Wherever (8f) is used, add "with eᵢ ≠ 0 and −2 ≤ δᵢ ≤ 1 (CHECK-C3-8F, `c3x_g_sharp`, `store_8f`; outside that range a store off the centre's clock keeps its invariant at one nonzero speed, `bound_needed`)". Why: CHECK-C3-8F verdicts 1b, 1c.

**CI-9 · step 7 (a), the sign where f < 0** (step 7 (a), after "neither M-4 nor this substitution says anything.").
- Add: "As expressions only: for real f < 0 (c5 imposes no sign), f/γ(f⁻¹V) = −√(f² − h(V, V)/C²) (CHECK-DERIVE-INERTIA-A1, `clock_sign_neg_f`), so GEO-I-3's printed k and M-4's form f/γ differ in sign there; for complex f the two agree or differ in sign by the branch and by how the square of u is read (K5b to K5f). No observer on a platform reads a speed there, and none of this is a reading."
- Why: section 5. It widens what is stated; it closes nothing.

**CI-10 · rule 8: one clock rate per event** (section 6, a new bullet after GR-MET).
- New: "**One clock rate per event** (FREEZE-GEO-DEFS section 7, item 5). As a slot of a definition it stops holding by (W) at every event that two wholes pass at different speeds (step 3, on M-4's labels). As 'every clock read off one metric': on K-CLASS the values coincide with R14's proper times (a computation, not a result); outside K-CLASS the platform route gives f/γ_rel and the metric with a joining term gives (f/γ_rel)(1 − β/(C²f²)) (CHECK-DERIVE-INERTIA-A1, K4d); which a whole keeps is not yet understood on our side (M-3, M-5), and the burden is on the premise. What could decide: clocks at equal speeds relative to the platform at a common place, with b·V of opposite signs, compared in A's time. None on file is named here."
- Why: the brief names this premise; step 3 derives its first half but section 6 does not name it.

**CI-11 · the 3C/5 line** (step 3; section 8 G8).
- Either mark it "TOY CALCULATION (not load bearing)" with PROOF_GATE 5a's opening sentence and set G8's T = 1, listed to the author; or replace "whose computation (a whole on a platform and a whole at 3C/5 at one event: f against 4f/5) is the instance of (W) at those two speeds" by "whose computation is an instance of (W)".
- Why: the number test (G3); the line carries nothing, so either form loses no result.

**CI-12 · the citation of the C3 check on the rest half** (section 6, "Its rest half").
- Old: "the constant-ratio family of the C3 derivation, which breaks GR3 already at rest, is excluded by that row wherever a store's own clock is a clock at that place (CHECK-DERIVE-ENERGY-C3, section 4)."
- New: "the constant-ratio family of the C3 derivation, which breaks GR3 already at rest, is touched by that row wherever a store's own clock is a clock at that place (CHECK-DERIVE-ENERGY-C3, section 4: 'the constant-warp family ("GR3 fails already at rest") is, wherever a store's own clock is a clock at that place')."
- Why: the cited place says "touched"; "excluded" would need the step from A3.2's one factor f for energies to a store's clock rate at rest, which is derived neither here nor there. Listed so that it can be seen; if the exclusion is derived later, the stronger word returns.

**CI-13 · Lean, for a writer if the scratch is ever promoted** (`clock_substitution`). Add the hypothesis `hV : ‖V‖ ^ 2 < C ^ 2 * f ^ 2` or a docstring line: "past C both sides are 0 by Lean's conventions; the identity carries no reading there" (K-L4). Not a correction of the derivation's text.

**CI-14 · the joint check, what it leaves** (section 4 (ii); section 10 (2)).
- Add to section 4 (ii) after "every space's carried clock": "Its label is FOLLOWS on M-4's labels (CS-P11 IMPORT, reduced), not DERIVED on A3 alone. It leaves MX-P06 (that the carried store keeps the moving whole's clock: UNTRACED, HINT msg_886), the second question for one store carried by the whole (SA-5 covers the whole; one store needs INV-STORE or the store on the centre's clock), the own time along a path (`space-flavour` c5), and every place outside K-CLASS, POS, BELOW-C."
- Why: section 9; `pattern-flavour` a6's "If so MX-P05 is DERIVED on A3" would read more into the answer than M-4's labels carry.

**CI-15 · for the controller.** The phrase "c3 would have frozen to nothing" in the brief is not in the derivation; the derivation's G-3 says c3 is "Not written; it leaves list (c)". Nothing to change in the derivation.

---

## 16. What is not yet understood (exact; nothing offered to close it), rule 9, for the author, files

**Not yet understood.** (1) Which clock a whole keeps where f at its place is not a positive real number (real negative: the expressions differ in sign; complex: by branch) or the rulers are not an inner product (n1). (2) Which clock a whole keeps where the readings join the time and a place: the platform route and a metric with a joining term differ by the factor (1 − β/(C²f²)) (K4d); our side derives no description there (M-3, M-5; CIRC_I_GENERAL J2). (3) That the K_I wave keeps the clock of the observer moving with the centre (n3; MX-P06 for K_F). (4) A3-M, S-H, S-I, LOCAL, BRIDGE under M-4 and SA-5; M-4's review (n4, n5).

**Rule 9, narrowings listed.** No result is narrowed. Each correction restates a sentence at its true scope, and each is listed above where it stands: CI-1 (the root form, false as written for E₀ < 0; H_A = fγE₀ kept for every sign); CI-2 (the GR3 clause, false as a universal; the exact scope is wider than the sufficient condition, so nothing derived is lost); CI-3 (`ClockOnPlatform`, a target not derived by (N)); CI-12 (a citation brought to its source's word, "touched" for "excluded": this one is weaker in wording than the derivation's sentence, because the stronger word is not derived on file). Nothing is called "not shown" that the derivation derives.

**For the author (nothing to answer).** Card c3 is not needed: GEO-I-3's clock at a clock rate f is `moving_observer_reads`' clock by substitution, and the energy A reads is A3.2 after SA-5, on the class where the observer on the platform reads a real speed below C. Three things are listed for you to see: the root form of H_A carries the sign of a negative rest energy; where the clock rate is negative the two forms of the clock differ in sign; and the 3C/5 line is a toy calculation (CI-11).

**Files.**
- This report: `docs\space-inertia\reviews\CHECK-DERIVE-INERTIA-A1.md`.
- Work folder `docs\space-inertia\reviews\CHECK-DERIVE-INERTIA-A1_work\`: `check_inertia_a1.py` (SHA-256 `7d076ef1234fe0d6491086b34577b5fca8a0fb7bfcfbe53d599e2f4a23832bee`), `check_inertia_a1_output.txt` (51 PASS), `CheckInertiaA1.lean` (copy), `compile.log` (exit 0, 18 statements, standard axioms), `compile_copy_of_deriver.log` (the deriver's file alone, exit 0), `deriver_a1_checks_rerun.txt` (41 PASS, identical).
- Lean: `LEAN\patterns_codex2\check_derive_inertia_a1\` (`CheckInertiaA1Copy.lean`, `CheckInertiaA1.lean`, `LEAN_PATH.txt`, logs).
