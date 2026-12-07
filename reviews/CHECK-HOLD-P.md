**State (Sun 6 Dec 2026, written 21:24 PST, by `date`; CHECK-HOLD-P, Claude, Opus; the independent check of four derivations, R488, R524, R526, R723).** THEORY_COMMON read. GR_PROMPT.md not opened: none of the four derivations uses a statement of conservation (A3.1 to A3.4), a clock rate, gravity or a causal boundary, and none is needed for this check. DONE: template T2 of `specs\THEORY_STEP_BRIEFS.md` (template T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points) on each of the four derivations of HOLD-DERIVE-P; every result recomputed by the checker's own scripts (`reviews\CHECK-HOLD-P_work\`, four scripts, ALL CHECKS PASS, every identity exact); every card statement written again from its card and compiled, WITH PROOFS, in scratch (`LEAN\patterns_codex2\check_hold_p\CheckR488.lean`, `CheckR524.lean`, `CheckR526.lean`, `CheckR723.lean`; `lake env lean` from `LEAN\patterns`; every theorem on `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`). VERDICT: every derivation AGREES in its mathematics; corrections below (none weakens a result without being listed apart); re-gate GO for all four cards, each with its card corrections. NEXT: the derivations' fixer applies the corrections; the gate runs again on the four cards. No other file changed; no `lake build`; no sub-agent; no Codex.

# CHECK-HOLD-P: the independent check of four derivations (R488, R524, R526, R723)

**Read.** `specs\THEORY_COMMON.md` whole; `PREMISE_RULE.md`, `PROOF_GATE.md` whole; `specs\PRE_PROOF_GATE.md`; T2 of `THEORY_STEP_BRIEFS.md` and T1 of the series briefs; the hand-back `reviews\HOLD-DERIVE-P_HANDBACK.md`; the four derivations whole; the four cards whole; the gate's lines for the four rows (`PRE-PROOF-GATE-W1.md`, `-W2.md`). Sources at the lines used: `DERIVE-COLOUR-C6.md` Step 2 (vi) and Step 3; `CheckColourC6.lean` (`trip_readings`); `DomainReadings.lean` (DSpace, DJoint, ProductReturn); `DomainWaves.lean` 188 to 214; `Confinement.lean` 28 to 40; `Roster.lean` 79 to 190, 367 to 384; AX `OBSERVATIONS_v0.1.md` OC-1, OC-10, OC-11, `DEFINITIONS_ATTRIBUTES_v0.1.md` SP3, SP4; the census `census.csv` (J and J label columns only); `space-charge-coupling\SPEC.md` 1 to 75; I-ec 56 to 215 and its premise lines 804, 841; III-pat-ec 455 to 520; `Variation.lean` 30 to 160, 590 to 705, 965 to 1101; `Ranks.lean` 15 to 49, 190 to 224; `Algebra.lean` 885 to 898; `Pilot\R\ModeEq.lean` 120 to 149; `Premises.lean` 435 to 494; `Down\Wholes.lean` 1 to 90; `Down\Electric.lean` 43 to 70; `quark-down\SPEC.md` lines 28, 42, 72; the author's archive files msg_865, msg_902, msg_937, msg_1028, msg_1043, msg_694_to_695. About 400 KB in all, most at the lines used.

**The unreviewed laws and imports these results rest on** (unchanged by this check): R488: D-JOINT (DEFINITION, which domain is physical not yet understood, EP-12), PRODUCT-RETURN, Q-READ, M1 = OPL-0177, TRIP-SIGN, TRIP-CLOSED (UNTRACED), B (IMPORT, one sentence). R524 and R526: EQP2 to EQP4 (UNTRACED), canonical evolution (IMPORT); EQP5 (UNTRACED) for the physical reading of the efforts and, after correction C524-6, for the no-work clause. R723: H-ADD, NUCLEON-ADD, DN_exhaust (UNTRACED). No item of A3; nothing of the first paper.

---

## 0. Verdicts in brief

| Row | Statement | Verdict |
|---|---|---|
| R488 | G-1: on D-JOINT a whole passes exactly when the inverse of the product of its other returns is a value of the colour multiplier | AGREE |
| R488 | G-2, G-3 (one-valued Forms; two observed wholes with different ρ exclude every one-valued Form) | AGREE |
| R488 | On T1 with OTHERS-EQUAL, OC-10 alone and OC-11 alone exclude every one-valued colour Form | AGREE |
| R488 | On T1 with OTHERS-ONE, the colour return each observed whole needs is (−1)^{2J} = (−1)^B; Forms with ±1 pass | AGREE AFTER CORRECTION (C488-2: exactly those Forms) |
| R488 | On T2 or T3 with OTHERS-ONE, the multiplier-1 Form passes OC-10 and OC-11, and every other one-valued Form fails | AGREE |
| R488 | OTHERS-FREE: no colour Form excluded | AGREE |
| R488 | The roster sentence (27 against 46) | AGREE AFTER CORRECTION (C488-3) |
| R488 | What is not yet understood (section 7) | AGREE (searched; nothing on file closes it) |
| R524 | Item 1: J̇_{E,θ} = −⟨f, w_θ⟩ | AGREE AFTER CORRECTION (C524-4, the class it is carried for) |
| R524 | Item 2: the forced response; z_a = ⟨h_a, w_θ⟩ = n z₂ | AGREE |
| R524 | Item 3: J̇_{E,θ} + Σ τ = −𝒟U; balance exactly when U is unchanged by the common turn | AGREE AFTER CORRECTION (C524-1, C524-2 widen; C524-3 makes "exactly when" exact) |
| R524 | EQP4's instance (I-ec's printed τ_a, τ_b, J̇) | AGREE |
| R524 | Items 4 and 5 (one profile; the bound by the energy) | AGREE |
| R524 | EQP5 is UNTRACED | AGREE (I-ec line 804; SPEC 3.6) |
| R524 | `loop_J_power` general, `colour_J_power` one of its cases | AGREE (proved in scratch for every return σ with σ² = 1; card pseudo code AFTER CORRECTION C524-7) |
| R526 | (i) the design matrix from the five forward equations equals `ecDesign`, det 1, rank 5 | AGREE (card AFTER CORRECTION C526-1) |
| R526 | (ii) the inverses | AGREE |
| R526 | (iii-a), (iii-c), (iii-d), (iii-e) | AGREE |
| R526 | (iii-b): the readings reach exactly c_E/R_E, κ_E/η² and g | AGREE AFTER CORRECTION (C526-2: written on data both changes keep) |
| R723 | Items 1, 2 (one reading fixes both shares; NUCLEON-ADD keeps exactly N(P + 1) = 3(r + k₀)) | AGREE |
| R723 | Item 3: the four Δ readings allow exactly the rational q_d with −1 < q_d < 0 | AGREE |
| R723 | Item 4: NUCLEON-ADD keeps exactly the families with 3 ∣ N and k₀ = 2N/3 − 2, at (2/3, −1/3); it fixes the shares, not N | AGREE |
| R723 | Item 5 (the witnesses on file as instances) | AGREE |
| R723 | Section 6 and Step 4's last paragraph | AGREE AFTER CORRECTION (C723-1 to C723-3) |

No statement is DOES NOT AGREE.

---

## 1. R488, `docs\space-colour\derive\DERIVE-COLOUR-OC-COMPUTE.md`

### 1.1 Audit of the premises (before any recomputation)

- Every premise carries a label, with one exception: the row "The one-trip readings" gives T1 the label "the axiom's math read on the turn as written", which is none of the six. On file (DERIVE-COLOUR-C6 Step 2 (vi), fix C10), T1 is the AXIOM's math (AXW: "A = 2πJ for a turn with reading J") read with one trip as once round and the sign outside the trip's factor; for a turn that returns −1 the axiom leaves open what one trip is, so T1's selection is as open as T2's and T3's. Section 7 item 1 says so; the label should too (C488-1).
- The trip readings on file are exactly three: T1, T2 (TRIP-SIGN, UNTRACED), T3 (TRIP-CLOSED, UNTRACED), DERIVE-COLOUR-C6 Step 2 (vi), with `trip_readings` (`LEAN\patterns_codex2\check_colour_c6\CheckColourC6.lean`:70: T1 and T2 disjoint, each implies T3, T3 holds exactly when T1 or T2 holds). No fourth reading is on file (catalog searches below). SP3 (the sign of a spin-½ whole under a 2π turn, Werner and colleagues 1975, OBSERVED) is on file: it gives σ = −1, which all three readings take as given, so it does not separate them (C488-5).
- The spin's 2π action T_{2π} = (−1)^ℓ: DERIVED in the spin document (SP3), Lean BLOCKED (S.ROUND.weights) per DEF SP3; `spin_character_parity` PROVED. The derivation's label (DERIVED; M1 = OPL-0177 UNTRACED for the turn as a physical turn) is right.
- OC-11's light-nucleus spins are CITED in OC-11, not read at a primary source on file; the derivation says so. The roster's 73 rows are not OC-11's rows (C488-3).
- B (IMPORT) enters only the sentence "(−1)^{2J} = (−1)^B": correct. PRODUCT-RETURN (UNTRACED) is carried in the statements' form (the joint return written as the product); the library's `ProductReturn` is on `Fin 7` only, and the general statements over any finite set of spaces do not need it (the seven spaces are an instance, compiled).
- Nothing silent: no place singled out; no older document used as a source for a result; no conservation statement.

### 1.2 Recomputation (`r488_check.py`, output `r488_check_output.txt`: ALL CHECKS PASS, exact)

- G-1, G-2, G-3 by brute force over multiplier sets on 3000 random families (2 to 9 spaces, 1 to 6 wholes), against the closed forms; and the general one-space form (two wholes differing at one non-colour space only: no one value passes both).
- OTHERS-FREE: for every colour value some return of the free space closes the product.
- The eight wholes (proton, neutron, three pions, deuteron, helium-3, helium-4): the spin return computed over every projection m of the multiplet under T1, T2, T3 (one value per multiplet, as stated); electric return 1; (−1)^{2J} = (−1)^B; needed colour return (−1)^{2J} on T1, 1 on T2 and T3. OTHERS-EQUAL: each pair (proton against each pion, neutron against π⁰, deuteron against helium-3) excludes every one value on T1 and on neither T2 nor T3.
- The roster parsed from `Roster.lean`: 77 keyed rows, labels 24, 36, 3, 10 and 4 open; 27 rows at integer J against 46 at half-integer J. These are rows (particle and antiparticle rows repeat): 33 distinct entries, 17 at integer J and 16 at half-integer J. The three J = 1 rows are hadron rows (H24 twice, H26).
- The census (`census.csv`): of the rows with J label OBSERVED and a definite J, 56 at integer J and 24 at half-integer J: both parities occur.

### 1.3 The instance requirement, line by line

- `electric_colour_joint_only` (DomainWaves.lean:190): its D-JOINT part is G-1 with M the one value of the colour line's return and ρ = −1 (the electric half turn); hypotheses met (ρ ≠ 0). Its ¬D-SPACE conjunct is not G-1's: it comes from `product_joint_only_iff` (C488-4). `two_negative_returns` is its instance at m = 1/2.
- The observed wholes as instances of (4) and (5): the hypotheses T1 / T2 / T3 and OTHERS-EQUAL / OTHERS-ONE are carried, never asserted. No physics is proved inside a case. No worked example is added.

### 1.4 Strength against the carrier

- G-1 to G-3 as stated equal what the Lean carries (compiled). The brief's shorthand ("on the first trip reading, OC-10 and OC-11 each exclude every single-valued colour Form; on the other two, the multiplier-1 Form passes") drops OTHERS-EQUAL and OTHERS-ONE; the derivation carries both, as it must: on T2 or T3 with OTHERS-EQUAL only, the one-valued Form c = ρ₀⁻¹ passes each pair, and it is c = 1 only when ρ₀ = 1 (script I′).
- Weaker than the mathematics in one place: with OTHERS-ONE on T1, the Forms that pass every observed whole are EXACTLY those whose multiplier set contains both 1 and −1 (G-1, both parities observed); the derivation writes only that they pass (C488-2).

### 1.5 The author's words

msg_865, msg_902 and msg_937 match the archive word for word (msg_865's archive file has two spaces after "standing wave)"; whitespace only). Each is labelled HINT and carries nothing. No result is said to read against his words.

### 1.6 Item 8 of the physics list (general relativity)

No premise of general relativity is touched. The derivation names the premise of established physics it touches (colour plays no part in which whole spins occur; (−1)^{2J} = (−1)^B from the constituents' spins), shows what the mathematics gives against it (on D-JOINT with T1 and OTHERS-EQUAL the colour return of every observed whole is tied to its spin's parity), and names the deciding observations. Correct as written.

### 1.7 The pull, in both directions

- No "cannot" rests on a hidden premise: "excluded" is stated only on T1 with OTHERS-EQUAL; "not excluded" only on T2/T3 with OTHERS-ONE or on OTHERS-FREE. Each "cannot" lists its premises.
- The new tie of the colour return to (−1)^B is not held back and not softened; it is stated on its hypotheses. Nothing standard is used to fill a gap.

### 1.8 Both directions of the tested hypothesis

"OC-10 / OC-11 exclude a one-valued colour Form" was computed in both directions: excluded under T1 with OTHERS-EQUAL; admitted under T2 or T3 with OTHERS-ONE; admitted for every Form under OTHERS-FREE. The script tried to break each claimed equivalence on every one value of a grid of roots of unity: no member of the class breaks it.

### 1.9 What is not yet understood (confirmed, exact)

1. Which reading of one trip (T1, T2, T3) holds on the spin's 2π turn (and on colour's circuit).
2. The returns of K_F, K_I, K_G, K_E on an observed whole: which cycle of each enters the joint return (K-X.1 NOT FIXED), and whether an observation fixes that return. `Confinement.lean` lines 33 to 37 say so for each, word for word as quoted.
3. Which of D-SPACE and D-JOINT is physical (EP-12); PRODUCT-RETURN as physics.

Catalog: searched "which reading of one trip holds on a turn that returns minus one"; nearest: DER:space-colour/DERIVE-COLOUR-C6:Q-READ (premise, `DERIVE-COLOUR-C6.md`:112); MSG:855; DER:space-colour/DERIVE-COLOUR-C6:h089f0e09 (`DERIVE-COLOUR-C6.md`:23). Catalog: searched "TRIP-SIGN TRIP-CLOSED decided spin two pi turn sign belongs to the trip"; nearest: DER:space-colour/DERIVE-COLOUR-C6:TRIP-SIGN (:101); DER:space-colour/DERIVE-COLOUR-C6:TRIP-CLOSED (:102); MSG:1047. Catalog: searched "return of flavour inertia gravitational coupling charge coupling space on an observed whole joint return cycle"; nearest: `Trips.occ_tripAveragedParts`, `Trips.fibreData_of_wholesAreParts`, `Trips.same_lattice_up_to_unit`. Searched also `verdicts.jsonl`, QVET_1, QVET_2 and both archives (`one trip`, `sign of the trip`, `trips add`, `twice around`): none closes any of the three.

### 1.10 Corrections for R488 (id; place; old words; new words; why)

1. **C488-1.** Section 2, premise table, row "The one-trip readings …", label column. Old: "T1: the axiom's math read on the turn as written (DERIVE-COLOUR-C6 Step 2 (vi))". New: "T1: the AXIOM's math (AXW, A = 2πJ for a turn with reading J) with one trip read as once round and the sign outside the trip's factor; for a turn that returns −1 the axiom leaves open what one trip is, so which of T1, T2, T3 holds is not yet understood (section 7 item 1) (DERIVE-COLOUR-C6 Step 2 (vi))". Why: the label must be one of the six and must not read T1 as settled.
2. **C488-2.** Section 0 item 3 first bullet, and section 4 Step 3 (T1 paragraph). Old: "the Forms whose multiplier set contains both 1 and −1 pass every observed whole". New: "with OTHERS-ONE, the Forms that pass every observed whole are exactly those whose multiplier set contains both 1 and −1 (G-1; both parities of 2J are observed)". Why: the mathematics gives the iff; the old words are weaker (item 9 of the physics list). A strengthening.
3. **C488-3.** Section 0 item 3 first bullet and section 4 Step 3. Old: "OC-11 alone excludes it too: the deuteron (J = 1) against helium-3 (J = 1/2); and among the roster's 73 measured-spin rows, 27 need one sign and 46 the other". New: "OC-11 alone excludes it too: the deuteron (J = 1) against helium-3 (J = 1/2). Among the 73 rows of the frozen roster table with a definite J label (T226, `roster_spin_counts`; the domain of OC-10's regularity BN-E03), 27 rows need one sign and 46 the other (rows, not distinct wholes: 33 distinct entries, 17 at integer J and 16 at half-integer J); OC-11's own census rows (the J parities by net quark number) hold both parities as well". Why: attribution (the 73 rows are not OC-11's) and rows against wholes. Not load bearing (G-3 needs one pair).
4. **C488-4.** Section 5. Old: "(`electric_colour_joint_only`, `two_negative_returns`: …) is G-1 with M the colour circuit's set and ρ = −1". New: "the D-JOINT part of `electric_colour_joint_only` (and of `two_negative_returns`, its instance at m = 1/2) is G-1 with M the one value of the colour line's return and ρ = −1; its ¬D-SPACE conjunct comes from `product_joint_only_iff`, not from G-1". Why: the instance requirement.
5. **C488-5.** Section 6, "Deciding observations", after "(none named on file)". Add: "SP3's observation (Werner and colleagues 1975, the sign of a spin-½ whole under a 2π turn) is on file; it gives σ = −1, which T1, T2 and T3 all take as given, so it does not separate them." Why: the observation nearest to the question is named, with why it does not decide.
6. **C488-6.** The card `proof_cards\R488_COLOUR-OC-COMPUTE.md`, Output and pseudo code. Add the GENERAL statement `one_space_differs_excluded`: S ≠ C → u₁ S ≠ u₂ S → (∀ a, a ≠ S → a ≠ C → u₁ a = u₂ a) → ∀ c, ¬ (DJoint (∏ a, update u₁ C c a) ∧ DJoint (∏ a, update u₂ C c a)) (no nonzero hypothesis needed); prove `parity_excludes_constant` as its instance (u₁ S = −1, u₂ S = 1; docstring "Instance of `one_space_differs_excluded`"); state `unit_rest_admits_one` as the instance of `constant_admits_all_iff` at c = 1 for its first half, and of `joint_admits_iff` with M = {c} on each whole for its second half (c = 0 fails at once), with docstrings "Instance of" (pseudo code steps 6 and 7). (The checker's scratch proves (4) through the general form; (5) is two lines of rewriting there, and the writer may keep that proof once the docstring names the general statements.) Why: THEORY_COMMON section 4 ("The case specific lean proof can ONLY use a generic lean proof"); the numbers −1 and +1 make (4) a case. Compiled and proved: `CheckR488.lean`.

### 1.11 The card R488: compiled, pseudo code, general, chance, re-gate

- Compiled with proofs (`CheckR488.lean`): `joint_admits_iff`, `constant_admits_all_iff`, `constant_excluded`, `one_space_differs_excluded`, `parity_excludes_constant` (as its instance), `unit_rest_admits_one`, and the seven-space `ProductReturn` instance; standard axioms only.
- Pseudo code: steps 2 to 5 followed as written (the Mathlib names `Finset.mul_prod_erase`, `Finset.prod_congr`, `Function.update_self`, `Function.update_of_ne`, `eq_inv_of_mul_eq_one_left`, `eq_inv_of_mul_eq_one_right`, `inv_mul_cancel₀`, `mul_inv_cancel₀` all found); steps 6 and 7 as C488-6 rewrites them.
- General: yes (every finite set of spaces, every set of wholes, every multiplier set); (4) and (5) instances.
- Chance: LIKELY (every statement proved in scratch).
- **Re-gate: GO** (with C488-6 in the card).

---

## 2. R524, `docs\space-charge-coupling\derive\DERIVE-REGISTERED-SECTOR.md`

### 2.1 Audit of the premises

- EQP2 to EQP4 UNTRACED, canonical evolution IMPORT, the efforts' definition DEFINITION (I-ec EQ-G8: "take the angle derivatives at fixed full wave"), EQP5 UNTRACED: each label right. EQP5 is UNTRACED on file: I-ec line 804 ("EQP5, OPL-0142 | UNTRACED as a physical preparation | Fixed q_s, a, b, imposed λ(t), external controller and fixed clamps"), and SPEC 3.6.
- The premise "the marks held" is labelled "hypothesis of the statement". Its physical standing is EQP5's ("fixed clamps"), and, as 2.2 shows, the identity does not use it: only the no-work clause does (C524-1, C524-6).
- "Noether's theorem as a law: IMPORT, not used": right; item 3 is derived on the Form with the exact defect.
- Nothing silent: no conservation statement (A3.1 is listed in SPEC 3.6 for e1 and e2; the derivation does not use it, and does not need it); no place on the circle singled out.

### 2.2 Recomputation (`r524_check.py`, output `r524_check_output.txt`: ALL CHECKS PASS; every identity exact, averages over the circle taken term by term in exponentials)

- J = −κ_E⟨w_t, w_θ⟩ = κ_E Σ k(x_kẏ_k − y_kẋ_k); and J̇ = −⟨f, w_θ⟩ for every forcing on the harmonics, on the periodic loop (harmonics 1, 2, 3, 5) and on the twisted loop (harmonics 1/2, 3/2, 5/2).
- z_a = ⟨∂_ah_a, w⟩ = ⟨h_a, w_θ⟩ = n z₂, n = 1, 2, 3.
- The efforts, with τ computed by differentiating U(z(w, marks), marks) at fixed full wave (the derivative of the composite taken by the algebra system, none written by hand), three registered profiles and one further mark: J̇ + Σ τ = −𝒟U, for an interaction kept by the common turn (𝒟U = 0) and one that is not (𝒟U ≠ 0), (a) on cosine profiles of degrees 2, 2, 3; (b) **on profiles of any shape h_i(θ − a_i)**; (c) **with every mark moving in time**: the rate of the reading involves no mark velocity, and the identity holds unchanged.
- EQP4, n = 1, 2, 3: C = cos n(a − b); I-ec's τ_a = −G(C_aS + CS′z_a), τ_b = −GC_bS, J̇ = GCS′z_a recovered; their sum is zero.
- One profile times an amount, for h_a and for a profile of any shape: J = 0 and ⟨h, w_θ⟩ = 0.
- The bound: E_k ∓ νJ_k = (κ_E/2)[(ẋ ± ωy)² + (ẏ ∓ ωx)²].
- The loop's boundary terms: [w_t²/2] + [w_θ²/2] over one loop = (σ² − 1)(w_t(0)² + w_θ(0)²)/2, zero exactly when σ² = 1.

### 2.3 The instance requirement, line by line

- SPEC e2's test (a free harmonic of degree k ≠ n adds κ_Eω_k²ε²/2 and leaves z): Step 2 (ii), (iii), hypotheses met.
- I-ec EQ-G8's balance: Step 3 at EQP4 (recomputed above); 𝒟U = 0 because EQP4 depends on the marks only through a − b.
- `Pilot.Closed.E_VAR_modeeq` (`Pilot\R\ModeEq.lean`:149): its clause (iii) is Step 2 (i) at EQP4's force; its hypotheses (periodic `Field`, H_EQP4, stationarity) are met by the case. No physics is proved inside a case.

### 2.4 Strength against the carrier

- **Stronger than its carrier in one place.** Section 0 item 1 and section 3 claim J̇ = −⟨f, w_θ⟩ "for every continuous forcing, every finite-energy solution". Step 1 carries it for (a) solutions with continuous second partial derivatives (the library's `Field`) and any continuous forcing, and (b) finite-energy data under a forcing on finitely many harmonics (the modal form). Finite-energy data under a continuous forcing with infinitely many harmonics is not yet written (C524-4). The series Σ_k k(x_k f_k^s − y_k f_k^c) converges absolutely there (Cauchy–Schwarz with Σ k²(x_k² + y_k²) bounded by the energy and Σ (f_k)² bounded by continuity), which names the route; the exchange of derivative and sum is the step not yet shown.
- **Weaker than the mathematics in two places.** (1) The identity of item 3 is stated "with every mark held"; it holds at every instant whether or not the marks move (script 4c); holding the marks enters only "the efforts do no work" (C524-1). (2) The profiles are the cosines √2 cos n_i(θ − a_i); the identity holds for every C¹ mean-zero periodic profile carried by its mark (∂_a h(θ − a) = −h′(θ − a); script 4b) (C524-2).
- **"Exactly when."** At one instant, the balance holds exactly when 𝒟U = 0 at that instant's state; U unchanged by every common turn is sufficient there, not necessary. Over every motion, the balance holds exactly when 𝒟U = 0 at every state the motions reach, which, where the amounts take every value, is U unchanged by every common turn (C524-3).
- A slip: Step 1 cites "absolutely summable by Step 6"; the bound is Step 5 (C524-5).

### 2.5 The author's words

The derivation quotes none, and says why (searches `torque`, `clamp`, `reference angle` find no message of his). Confirmed by the catalog: searched "efforts at the marks balance when the marks move reference angle torque moving clamps"; nearest: SPEC:space-charge-coupling:3.6 (`SPEC.md`:46); `Pilot.Closed.E_VAR_power`; MSG:1248 (on relative motion and f · dr, not on the efforts).

### 2.6 Item 8 of the physics list

No premise of general relativity is touched. The premise of established physics named (a reading is kept exactly when the law is unchanged by the corresponding turn; reactions of a constraint are external) is stated as a premise; the mathematics gives the case directly, with the exact defect −𝒟U. After C524-1 the result also says what the premise's usual form leaves implicit: the balance does not need the constraint to hold the marks still.

### 2.7 The pull, in both directions

No "cannot". The result agrees with the textbook statement where both apply; the derivation does not take that agreement as its carrier (Step 3 derives it) and does not lean on it. The two widenings above (moving marks, any profile) were held back by nothing but the setup's wording; they are mathematics and are stated.

### 2.8 Both directions of the tested hypothesis

"The balance holds exactly when 𝒟U = 0": computed with U kept by the turn (balance) and U not kept (defect exactly −𝒟U), on two profile classes and with moving marks. The card's test U = sin(a) z gives J̇ + τ_a = −z cos a (an instance of the defect).

### 2.9 What is not yet understood (confirmed, exact)

1. Whether a physical holder takes the efforts (EQP5, UNTRACED); the identities hold with τ as defined.
2. Item 1 for finite-energy data under a continuous forcing with infinitely many harmonics (the exchange of the time derivative and the modal sum). Catalog: searched "rate of the turn reading equals minus the forcing paired with the angle derivative for finite energy data"; nearest: OBJ:GEOMETRY:GEO-X-17; `Proofs.General.Motion.torques_sum_zero`; DER:force-electrostatic-overlap/DERIVE-LOCAL-FACTOR:OPT-JOINT. Catalog: searched "finite energy weak solution forced wave equation on the circle angular reading identity modal series convergence"; nearest: `Spectra.profiles_orthogonal` (Spectra.lean:613), `Targets.signed_cosine_readout_finite_energy_goal` (Targets.lean:49): neither gives it.

### 2.10 Corrections for R524

1. **C524-1.** Section 0 item 3, section 4 Step 3, and the card's inputs and (iv-3). Old: "Then, with every mark held, J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −𝒟U". New: "Then, at every instant, whether or not the marks move, J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −𝒟U (the rate of the reading involves no mark velocity). With the marks held (EQP5), the efforts do no work." Why: script 4c, exact; the old words are weaker than the mathematics (item 9 of the physics list). A widening.
2. **C524-2.** Section 0 item 3, section 3 (the class), Step 3, and the card's (iv-2), (iv-3) inputs. Old: "N registered profiles h_i = √2 cos n_i(θ − a_i) (any degrees)". New: "N profiles h_i(θ − a_i), each a C¹ mean-zero periodic profile carried by its mark (EQP3's √2 cos n_i(θ − a_i) among them)". Why: script 4b, exact; ∂_a h(θ − a) = −h′(θ − a) is all the identity uses. A widening.
3. **C524-3.** Section 0 item 3. Old: "So the reading of the turn balances the marks' efforts exactly when the interaction is unchanged by a common turn of the wave and of every mark." New: "So, at each instant, the reading of the turn balances the marks' efforts exactly when 𝒟U = 0 at that instant's state; it balances them at every instant of every motion exactly when 𝒟U = 0 at every state the motions reach, which, where the amounts take every value, is the same as U unchanged by every common turn of the wave and of every mark." Same in the card's "What it shows" and in Step 3's "The family". Why: as an iff at one instant, the old sentence puts a sufficient condition where the exact one belongs. Listed apart (section 6).
4. **C524-4.** Section 0 item 1; section 3 (the class); section 7 ("Nothing in items 1 to 5 stops"). Old: "for every solution of the forced wave equation … with f any continuous forcing density of zero mean"; "every continuous forcing density, every finite-energy solution". New: "for every solution with continuous second partial derivatives (the library's `Field`) and any continuous forcing density of zero mean, and for finite-energy data under a forcing on finitely many harmonics (the modal form)"; and in section 7 add: "Not yet written: item 1 for finite-energy data under a continuous forcing with infinitely many harmonics (the exchange of the time derivative and the modal sum; the modal series converges absolutely by Cauchy–Schwarz)". Why: Step 1 carries the two classes named, not the third. Listed apart (section 6).
5. **C524-5.** Section 4 Step 1. Old: "(absolutely summable by Step 6)". New: "(absolutely summable by Step 5)". Why: there is no Step 6.
6. **C524-6.** Section 2, premise table, row "The marks held". Old label: "hypothesis of the statement (SPEC e2 (iv): "with the marks a, b held")". New: "hypothesis of the no-work clause only; its physical standing is EQP5 (UNTRACED: "Fixed q_s, a, b, imposed λ(t), external controller and fixed clamps", I-ec line 804)". Why: the premise audit; follows C524-1.
7. **C524-7.** The card, pseudo code step 7. Old: "call colour_J_power's proof (Variation.lean:1050) with dx_periodic, dt_periodic (Variation.lean:625, 683) in place of dx_twisted, dt_twisted". New: "call colour_J_power's proof with two lemmas for any return σ, `dx_scaled` and `dt_scaled` (w(τ, θ + P) = σw(τ, θ) ⟹ w_θ and w_t at θ + P are σ times their values at θ; `HasDerivAt.comp_add_const`, `HasDerivAt.unique`, `HasDerivAt.const_mul`), and close each boundary term of `integral_mul_self_deriv` with σ² = 1". Hypothesis in the Output: σ² = 1 (both loops in one statement). Why: the step as written gives the periodic case only, not "one statement for both returns". Compiled and proved in full (`CheckR524.lean`, `loop_J_power`), with `colour_J_power` (σ = −1) and K_E's clause (σ = +1, M := κ_E, ν := c_E/R_E) as instances.
8. **C524-8.** The card, pseudo code step 4. Old: "call euler_periodic (Variation.lean:598): z obeys kappa_E (z'' + omega_n^2 z) = F". New: "project the forced equation on h_r: differentiate z = ⟨h_r, w⟩ twice under the integral (`hasDerivAt_integral_of_continuous`) and integrate by parts twice on the period with −h_r″ = n²h_r; this is the projection inside `Pilot.Closed.E_VAR_modeeq` (`Pilot\R\ModeEq.lean`:149, its clause (iii)), with F in place of EQP4's force". Why: `euler_periodic` gives the free wave equation from stationarity, not the projected forced equation.
9. **C524-9.** For the controller (the author's msg_1198 procedure). With `loop_J_power` written, `colour_J_power` is its instance at σ = −1. The pages and files that cite `colour_J_power` (on file: `docs\space-colour\SPEC.md`, `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, `docs\space-colour\parts\p01_top.html`, `p05_s3.html`, `p06_s4.html`) then cite the general statement with the instance named. Why: PROOF_GATE point 9.

### 2.11 The card R524: compiled, pseudo code, general, chance, re-gate

- Compiled with proofs (`CheckR524.lean`): `loop_J_power` for every σ with σ² = 1, with the two instances; `one_profile_reading_zero`; `registered_effort_identity` (the periodic integration by parts ⟨h, v′⟩ = ⟨−h′, v⟩); `efforts_balance_general` for N profiles and M further marks. The modal clauses (iv-6) and EQP4's (iv-4) are the deriver's (compiled in `hold_derive_p\RegisteredSector.lean`) and recomputed by script here.
- Pseudo code: steps 8 to 12 followed; steps 4 and 7 as C524-7 and C524-8 rewrite them.
- General: yes, after C524-1 and C524-2 (every return σ with σ² = 1, every number of profiles and marks, every C¹ interaction); (iv-4) an instance.
- Chance: LIKELY ((iv-1) proved in full in scratch).
- **Re-gate: GO** (with C524-1, C524-2, C524-7, C524-8 in the card; (i) to (iii) as the gate already found them).

---

## 3. R526, `docs\space-charge-coupling\derive\DERIVE-RECEIVER-ROWS.md`

### 3.1 Audit of the premises

EQP2 to EQP4 UNTRACED; canonical evolution IMPORT, used only in (iii-c); the two standards a DEFINITION, restated as the class of readings both changes keep; q = κ_QJ_Q DEFINITION. Each label right; nothing missing. The normalization dμ = dθ/2π, on which L_d's invariance rests, is EQ-G2's (I-ec line 62), inside EQP2. No conservation statement; no place singled out.

### 3.2 Recomputation (`r526_check.py`, output `r526_check_output.txt`: ALL CHECKS PASS, exact)

- (i) The matrix of ∂log reading/∂log constant, computed by differentiating the five forward equations, equals `ecDesign` as printed (`Ranks.lean`:208); det 1, rank 5.
- (ii) The five inverses return the readings.
- (iii-a) L_d and A_d (with w ↦ dw) keep the action density and the energy density; the receiver equation under A_d is itself divided by d, under L_d unchanged; every row of Step 5's table, written on the display x, is kept by both.
- (iii-b) Equal π exactly when one orbit: symbolic in both directions and on 2000 random positive rational pairs. And the point on data: κ_E z² is kept by A_d with z ↦ dz, yet at a fixed amount z it depends on κ_E alone; written on x = ηz it is (κ_E/η²)x² (C526-2).
- (iii-d) The rows of π: rank 3; kernel of dimension 2, spanned by the directions of L_d and A_d; of the forward rows only ω_n's lies in the span; D, H_E(A), Δz, F_0 each give rank 4; the energy at a known display amplitude has the row (−2, 2, 1, 0, −2), in the span.
- (iii-c) The display equation and energy, for every C¹ Ω~; EQP4's member gives −g q q_s λ C cos x; ω_n, the energy at a known display amplitude and U (controls calibrated, sin x ≠ 0) give c_E/R_E, κ_E/η², g with one solution.
- (iii-e) The source and envelope changes keep the drive; F_0 = −g q q_s λ C η scales by 1/d under A_d.

### 3.3 The instance requirement

E.N5's tests (2ω₁; 4H_E; ηz = π/3 at Δz/6; F_z/F_z(0) = 1/2) are substitutions into Steps 1 and 5; each meets its hypotheses; no physics is proved in a case. No worked example is added.

### 3.4 Strength against the carrier

- (iii-b)'s bold sentence, "every other reading depends on the five constants only through c_E/R_E, κ_E/η² and g", needs its data named: it holds for readings written on data both changes keep (the display, the angles, the controls), which is how Step 5's table writes every row; without that, an invariant reading written on the amount z is a counterexample (C526-2). Listed apart (section 6).
- The card's clause (i) compares a typed table with a typed table unless each forward equation enters the Lean; the SPEC's own finding (3.13: "E.RANK.rows BLOCKED: copied, not computed") stands until it does (C526-1).
- Step 5's table: the interaction energy reaches g with q, q_s, λ, C calibrated and sin x ≠ 0; the reciprocal phase rate needs κ_Q as well (C526-4).

### 3.5 The author's words

msg_1043 and the sentence of 27 November (archive file `msg_694_to_695_2026-11-27_we_can_never_have_a_rule.txt`) match word for word; each is a HINT and carries nothing.

### 3.6 Item 8 of the physics list

No premise of general relativity is touched. The premise of established physics named ("a constant of a wave law is fixed once its forward equations are written") is stated as a premise; the mathematics shows the readings reach three combinations without the two standards; the deciding observations (an internal ruler; an amplitude channel) are named, none on file.

### 3.7 The pull, in both directions

No "cannot" without its premise: "reaches only π" is stated for readings that use neither standard, by definition of the class. Nothing standard is used to fill a gap.

### 3.8 Both directions of the tested hypothesis

"The readings reach exactly π": computed both ways (every kept reading is a function of π on display data; each of the three is reached, so none can be dropped); the random-pair test tried to break the fibre statement and did not.

### 3.9 What is not yet understood (confirmed)

Whether an internal ruler of K_E and an amplitude channel for z exist as instruments (III-pat-ec line 464, the appendix's own sentence); no measurement of any of the five readings or of π is on file (SPEC 3.13).

### 3.10 Corrections for R526

1. **C526-1.** The card `proof_cards\R526_receiver_rows_from_forward.md`, Output (i) and pseudo code step 2. Old: "each reading is a monomial in the constants: its log is a linear form; the exponents give the matrix; compare with ecDesign entry by entry (decide / norm_num over Q)". New: "two statements: `forward_monomial`: for p with every entry nonzero, each forward reading equals its coefficient times ∏_j p_j^(E k j) (E an integer matrix; `Fin.prod_univ_five`, `zpow_neg`, `field_simp`); and `ecExp_is_ecDesign`: E cast to ℚ is `ecDesign` (`fin_cases`, `simp`); then call `ec_design_det`, `ec_design_rank`". Why: the forward equations then carry the rows in Lean, not a second typed table. Compiled and proved (`CheckR526.lean`).
2. **C526-2.** Section 0, (iii-b); section 4 Step 4, last sentence. Old: "so every other reading depends on the five constants only through c_E/R_E, κ_E/η² and g". New: "so every other reading, written on data both changes keep (the display x = ηz, the angles θ, the controls), depends on the five constants only through c_E/R_E, κ_E/η² and g". Why: κ_E z² is kept by both changes (z ↦ dz) yet at a fixed amount z depends on κ_E alone; on x it is (κ_E/η²)x² (script 4). Listed apart (section 6).
3. **C526-3.** The card, inputs. Old: "C = 2 pi R_E". New: "D = 2 pi R_E" (or 𝒞, as the SPEC). Why: C is the overlap ⟨h_r, h_s⟩ in the same card.
4. **C526-4.** Section 4 Step 5, the table. Old (row "the interaction energy"): "g (with q_s, λ calibrated)". New: "g (with q, q_s, λ, C calibrated, at sin x ≠ 0)"; and the row "the reciprocal phase rate": "g (with κ_Q, q_s, λ, C known)". Why: the conditions under which each row reaches g, as the script solves them.

### 3.11 The card R526: compiled, pseudo code, general, chance, re-gate

- Compiled with proofs (`CheckR526.lean`): `display_fibre_iff`, `display_equation_iff`, `display_second_derivative`, `display_energy`, `display_rows_rank`, `display_rows_kernel` (the kernel is EXACTLY the span of the two changes, not only that both lie in it), `omega_row_in_span`, `forward_rows_rank4` (the four rows each at rank 4; the deriver's scratch did not compile this one), `source_envelope_change`, and C526-1's `forward_monomial`, `ecExp_is_ecDesign`.
- Pseudo code: steps 3 to 7 followed; step 2 as C526-1 rewrites it.
- General: yes (every positive tuple, every control, every member written in the display; five is the Form's number).
- Chance: LIKELY (every statement proved in scratch).
- **Re-gate: GO** (with C526-1 in the card).

---

## 4. R723, `docs\quark-down\derive\DERIVE-ROUTE-B-COUNTER.md`

### 4.1 Audit of the premises

H-ADD, NUCLEON-ADD, DN_exhaust UNTRACED; the Δ readings OBSERVED as reported (BNC-E01); the proton's reading OBSERVED (AN-8). Labels right. Two things the table does not say, needed for template point 7: NUCLEON-ADD's own form 2q_u + q_d writes the proton as three shares, two of one type and one of the other, the same content as the comparison theory's uud (IMPORT); and H-ADD's gap q_u − q_d = 1 is the comparison theory's difference of share charges. Both are UNTRACED premises; neither is a reading (C723-1, C723-2). No conservation statement; no place.

### 4.2 Recomputation (`r723_check.py`, output `r723_check_output.txt`: ALL CHECKS PASS, exact)

- A: Q(k₀) = r on H-ADD gives q_d = (r + k₀ − N)/N uniquely, q_u = (r + k₀)/N; Q(k₀ + i) = r − i; every (N, k₀, r) carries a family.
- B: 2q_u + q_d = P ⟺ N(P + 1) = 3(r + k₀). With the neutron's reading too (q_u + 2q_d = N_n): on H-ADD both hold exactly when P − N_n = 1, and then the kept set is the same; at P = 1, N_n = 0 both give q_d = −1/3.
- C0: on H-ADD the values 2, 1, 0, −1 can sit only at four consecutive positions in that order (N ≤ 40, q_d on a 1/N grid): "consecutive" adds no premise (C723-4).
- C1, C4: 79 401 families for N ≤ 400 (= Σ_{N=3}^{400}(N − 2)); every q_d rational with −1 < q_d < 0; −1 and 0 never occur; 48 477 distinct values.
- C2: every −p/q in lowest terms with q ≤ 150 occurs exactly at the N = tq with (q − p)t ≥ 2 (N ≤ 400), one family at each; least N = q when q − p ≥ 2, 2q when q − p = 1.
- C3: P = 1 keeps exactly the families with 3 ∣ N and k₀ = 2N/3 − 2 (133 for N ≤ 400), every one at (2/3, −1/3); the direct evaluation 2q_u + q_d = 1 agrees on every family.
- D: (3, 0) → (2/3, −1/3), kept; `five_member_upper` (4, 1) → (3/4, −1/4), reads 3 − k, proton 5/4; `five_member_lower` (4, 0) → (1/2, −1/2), reads 2 − k, proton 1/2; six shares at (2/3, −1/3) read 4, 3, 2, 1, 0, −1, −2.
- E: no family outside the kept set has q_d = −1/3; no family with 3 ∤ N is kept.

### 4.3 The instance requirement, line by line

Each line of section 5 is Step 1 or Step 4 with numbers substituted, hypotheses met (D above): `family_realized` and `delta_inverse` at (3, 0) with DN_exhaust; `five_member_upper` (4, 1); `five_member_lower` (4, 0); `five_member_keeps_rows`; `extensions_against_nucleon` (Step 4 at N = 4, excluded, and N = 3, kept); `incomplete_family` (N = 4, shares 1/2 and 3/4). No physics proved in a case.

### 4.4 Strength against the carrier

- Items 1 to 4 equal what the Lean carries (compiled). "Between −1 and 0" is the OPEN interval: −1 and 0 never occur.
- The class can be stated wider at no cost: every H-ADD family whose readings include the four Δ readings (C723-4).
- Section 6's sentence "'three shares per baryon' is not carried by the readings … on H-ADD" is wider than the mathematics: three shares for the proton is NUCLEON-ADD's premise. What the readings do not carry is the Δ whole's number of shares N (C723-1). Listed apart (section 6).
- Step 4's last paragraph, "the two routes of SA-8 test each other only through that premise", is not what the two directions give (C723-3).
- The card's statement (5) is arithmetic over ℚ; the claim about the H-ADD class is carried only by (1) and (5) joined in prose (C723-5).

### 4.5 The author's words

msg_1028 matches the archive: he quoted the session's line "My recommendation now: SA-8 cites both routes rather than picking a main one. They agree, and between them the nucleons and the Δ test each other." and answered "Agreed". The PROOF_GATE quotations match PROOF_GATE.md. Each is a HINT. One sentence reads against the agreed line by more than the mathematics shows: "test each other only through that premise". Premises of that sentence: H-ADD, NUCLEON-ADD, DN_exhaust (all UNTRACED). The difference is in the words, not real: computed in both directions (4.8), the nucleons test the Δ class without DN_exhaust, and the Δ readings test the nucleons' value sharply only with it (C723-3).

### 4.6 Item 8 of the physics list

No premise of general relativity is touched. The premise of established physics named (baryons are wholes of exactly three shares; the Δ quartet is the four charge states of three shares of two types; shares 2/3 and −1/3) is stated as a premise; the burden is put on "exactly three"; the deciding observation (a fifth Δ member, or the search coverage excluding one) is named. Correct after C723-1, C723-2.

### 4.7 The pull, in both directions (the result matches the standard quark charges)

- **Toward the agreement.** The line where (2/3, −1/3) enters is Step 2: q_d = (P − 2)/3 follows from NUCLEON-ADD's coefficients 2 and 1 and H-ADD's gap 1 at P = 1. Both premises are UNTRACED and carry the comparison theory's content (uud; the unit difference of the share charges). So the agreement is put in by the premises, not derived from the three objects; it is neither a result nor evidence. The derivation calls it a bridge and draws nothing from it; C723-2 names the line.
- **Against the agreement.** Nothing in the derivation leans against it: "N not fixed" is algebra on the premises (every N = 3m kept, all at the same shares), stated without any claim that the theory fails; the burden sentence is on the premise "exactly three", as item 8 of the physics list requires. The five-member witnesses are not overstated: each is excluded by the proton's reading.
- No "cannot" rests on a hidden premise.

### 4.8 Both directions of the tested hypothesis (route A against route B)

- Nucleons test the Δ class, without DN_exhaust: the proton's reading keeps exactly 3 ∣ N, k₀ = 2N/3 − 2, and excludes every other member. The test can fail: for other readings the kept set is empty (for example r = 2, P = 2 gives N = k₀ + 2 against k₀ + 3 ≤ N: no family), so it is a test and not a tautology.
- The Δ readings test the nucleons' value, without DN_exhaust: only as "q_d rational with −1 < q_d < 0", which −1/3 meets; with DN_exhaust (N = 3) the test is sharp, q_d = −1/3.
- Each claimed equivalence was tried by script on every family up to N = 400; none breaks.

### 4.9 What is not yet understood (confirmed)

What fixes the number of shares N of a Δ whole: on file only DN_exhaust (UNTRACED), whose search coverage is not supplied (`Down.Targets.Electric` docstring; `quark-down` SPEC a9, DN-G14).

### 4.10 Corrections for R723

1. **C723-1.** Section 6, the sentence beginning "So "three shares per baryon"". Old: "So "three shares per baryon" is not carried by the readings 2, 1, 0, −1 and the proton's 1 on H-ADD; on file it is carried by DN_exhaust (UNTRACED), by the comparison theory's contents uud, udd (IMPORT), or by an observation not yet named here." New: "So the number of shares of the Δ whole is not carried by the readings 2, 1, 0, −1 and the proton's 1 on H-ADD and NUCLEON-ADD; on file it is carried by DN_exhaust (UNTRACED) or by an observation not yet named here. Three shares for the proton is NUCLEON-ADD's own form (2q_u + q_d: two shares of one type, one of the other), UNTRACED, the same content as the comparison theory's uud (IMPORT): it enters route A as a premise, not as a reading." Why: the old sentence is wider than the mathematics. Listed apart (section 6).
2. **C723-2.** Section 6, after "Bridge: where both are defined, the theory's route A agrees: on H-ADD and NUCLEON-ADD the shares are (2/3, −1/3) (Step 2)." Add: "They enter at Step 2 through NUCLEON-ADD's coefficients 2 and 1 and H-ADD's gap q_u − q_d = 1, both UNTRACED, at P = 1; the agreement is carried by those premises, not derived from the three objects, and decides nothing." Why: template point 7 (the line where an agreement enters).
3. **C723-3.** Section 4 Step 4, last paragraph. Old: "What fixes N = 3 on file is DN_exhaust (four members) or another observation; the two routes of SA-8 test each other only through that premise." New: "What fixes N = 3 on file is DN_exhaust (four members) or another observation. The two directions of SA-8's test differ: the nucleons test the Δ class without DN_exhaust (the proton's reading excludes every member with 3 ∤ N or k₀ ≠ 2N/3 − 2, the two five-member extensions among them; for other readings no member is kept, so the test could fail); the Δ readings test the nucleons' value without DN_exhaust only as far as "q_d rational with −1 < q_d < 0"; the sharp test, q_d = −1/3 from the Δ readings, needs DN_exhaust." Why: both directions computed (scripts B, C3, E); the old words read against the agreed line of msg_1028 by more than the mathematics shows. Part widening, part narrowing: listed apart (section 6).
4. **C723-4.** Section 3, the class. Add after "it needs N ≥ 3": "On H-ADD the readings fall by one at each position, so any family whose readings include the four values 2, 1, 0, −1 holds them at four consecutive positions in that order: the class is every H-ADD family whose readings include the four Δ readings." Why: script C0; a widening at no cost.
5. **C723-5.** The card, Output: add statement 5′ `delta_class_qd_set_hadd` (x : ℝ): (∃ N k₀ qu Q, H_ADD N qu x Q ∧ k₀ + 3 ≤ N ∧ Q k₀ = 2) ↔ ∃ y : ℚ, (y : ℝ) = x ∧ −1 < y ∧ y < 0; pseudo code: (→) `hadd_run_shares`, then (5); (←) (5), then `hadd_run_exists` at r = 2. Why: the claim "the four Δ readings on H-ADD allow exactly the rational q_d in (−1, 0)" is then one Lean statement. Compiled and proved (`CheckR723.lean`).
6. **C723-6.** The card, statement 6's parenthesis "(so 3 ∣ N and k₀ = 2N/3 − 2; shares (2/3, −1/3))". Add `kept_iff`: 2N = 6 + 3k₀ ↔ 3 ∣ N ∧ 3 ≤ N ∧ k₀ = 2(N/3) − 2 (`omega`). Why: the parenthesis is then carried. Compiled and proved.

### 4.11 The card R723: compiled, pseudo code, general, chance, re-gate

- Compiled with proofs (`CheckR723.lean`): `hadd_run_shares`, `hadd_run_readings`, `hadd_run_exists`, `nucleon_keeps_iff`, `delta_class_qd_set` (by the card's step 6: N = 2q, k₀ = 2q − 2 − 2p), `delta_class_qd_set_hadd`, `delta_nucleon_keeps_iff`, `kept_iff`.
- Pseudo code: steps 2 to 7 followed (Mathlib `Rat.num_neg`, `Rat.num_div_den`, `Rat.mul_den_eq_num`, `lt_div_iff₀`, `div_lt_iff₀`, `Nat.cast_sub`, `field_simp`, `linarith`, `omega` found).
- General: yes (every N, k₀, r, P); (5), (6) the instance's, with the observed inputs substituted.
- Chance: LIKELY (every statement proved in scratch).
- **Re-gate: GO** (with C723-5, C723-6 in the card).

---

## 5. Unfounded objections, with the place that answers each (added by this check to each derivation's section 11)

- R488: *"The roster rows decide the exclusion."* One pair of observed wholes suffices (G-3); the rows are not needed (C488-3). *"SP3 (Werner 1975) decides the trip reading."* It gives σ = −1, which T1, T2 and T3 all take as given (C488-5).
- R524: *"The balance needs the marks held still."* It holds at every instant with moving marks; holding enters only the no-work clause (2.2, script 4c; C524-1). *"The balance is a property of the cosine profiles."* It holds for every profile carried by its mark (script 4b; C524-2).
- R526: *"A reading kept by both changes can still depend on κ_E alone."* Only when written on the amount z; on the display it is a function of π (script 4; C526-2).
- R723: *"The shares are the quark model's, so the result is imported, or so it is confirmed."* Both readings are the pull: the shares enter at Step 2 through two UNTRACED premises, and the agreement decides nothing (4.7; C723-2). *"The proton's reading cannot test the Δ family."* It can fail for other readings (4.8).

## 6. Narrowings, listed apart (what, where, why)

1. **C524-3** (R524, section 0 item 3 and the card's "What it shows"): "exactly when U is unchanged by a common turn" becomes, at one instant, "exactly when 𝒟U = 0 at that state", and over every motion "exactly when 𝒟U = 0 at every reachable state (U unchanged by every common turn where the amounts take every value)". Why: at one instant invariance is sufficient, not necessary.
2. **C524-4** (R524, section 0 item 1, section 3, section 7): item 1's class narrowed from "every finite-energy solution, every continuous forcing" to the two classes Step 1 carries; the third stated as not yet written, with its route. Why: the claim was wider than its carrier.
3. **C526-2** (R526, (iii-b) in section 0 and Step 4): "every other reading depends only on π" gains "written on data both changes keep". Why: the counterexample κ_E z².
4. **C723-1** (R723, section 6): "three shares per baryon is not carried by the readings" narrowed to "the Δ whole's number of shares is not carried by the readings"; the proton's three shares named as NUCLEON-ADD's premise. Why: wider than the mathematics.
5. **C723-3** (R723, Step 4's last paragraph): "test each other only through DN_exhaust" replaced by the two directions; the nucleons' test of the Δ class is wider than the old words said, the Δ's test of the nucleons without DN_exhaust is the interval only. Why: both directions computed.

The widenings (C488-2, C488-6, C524-1, C524-2, C524-7, C526-1, C723-4, C723-5, C723-6) are corrections, not narrowings. No correction weakens a result the mathematics carries.

## 7. For the author

None. Every open item is stated in sections 1.9, 2.9, 3.9 and 4.9 as not yet understood, with the searches; no question is his to decide here.

## 8. Re-gate per card

| Card | Compiled (checker's scratch, with proofs) | General | Chance | Re-gate |
|---|---|---|---|---|
| `proof_cards\R488_COLOUR-OC-COMPUTE.md` | 5 + `one_space_differs_excluded` | yes | LIKELY | **GO** (C488-6) |
| `proof_cards\R524_registered_sector.md` | (iv-1) `loop_J_power` for every σ² = 1, (iv-2), (iv-3) for N and M, (iv-5) | yes, after C524-1, C524-2 | LIKELY | **GO** (C524-1, -2, -7, -8) |
| `proof_cards\R526_receiver_rows_from_forward.md` | (iii-b) to (iii-e) and (i) in Lean | yes | LIKELY | **GO** (C526-1) |
| `proof_cards\R723_route_b_counter.md` | all six + `delta_class_qd_set_hadd`, `kept_iff` | yes | LIKELY | **GO** (C723-5, -6) |

Scripts: `reviews\CHECK-HOLD-P_work\r488_check.py`, `r524_check.py`, `r526_check.py`, `r723_check.py`, each with its `_output.txt`. Lean scratch: `LEAN\patterns_codex2\check_hold_p\`. Precision: no measured value enters any of the four; every identity is checked exactly (no rounding anywhere).
