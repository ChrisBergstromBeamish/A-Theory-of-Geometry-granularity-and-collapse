# DERIVE-RECEIVER-ROWS: from the five forward equations, the design matrix and its inverses, and the three combinations every other reading reaches (R526, clause (iii))

**State (Sun 6 Dec 2026, written 20:35 to 20:38 PST, by `date`; HOLD-DERIVE-P).** THEORY_COMMON read. GR_PROMPT.md read (no conservation statement, clock rate, gravity or causal boundary is used; no item of A3 enters). DONE: the derivation the pre-proof gate found owed for R526 (`reviews\PRE-PROOF-GATE-W2.md`, row R526: "the derivation T1 that states (iii)"), with clauses (i) and (ii) recomputed from the five forward equations; exact checks `scripts\receiver_rows.py` (output beside it: ALL CHECKS PASS); the card's clause (iii) compiled in scratch (`LEAN\patterns_codex2\hold_derive_p\ReceiverRows.lean`, `lake env lean`, standard axioms only); the card `proof_cards\R526_receiver_rows_from_forward.md` updated in place. NEXT: the independent check (T2); the gate run again on the card. No register, registry, FROZEN.json or page edited; no `lake build`.

**Read, with the version.** `specs\THEORY_COMMON.md` whole; `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md` whole; `specs\PRE_PROOF_GATE.md`; `specs\THEORY_STEP_BRIEFS.md` T1; the model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. The gate's entry for R526 (`reviews\PRE-PROOF-GATE-W2.json`); the register's row R526. `docs\space-charge-coupling\SPEC.md` lines 1 to 70 (3.1 to 3.13; e2, e4). The claims E.EXTRA.464 and E.EXTRA.504-512 (`LEAN\patterns\reports\LEAN-3_claims.json`) and their source, the appendix `...\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\III-pat-ec.md` lines 455 to 520 (N1 to N4; older than the v0.6 axioms: HINT or IMPORT until rebuilt, and rebuilt here). The appendix `I-ec.md` lines 56 to 215 (EQ-G2 to EQ-G8). Lean (read, not changed), ROOT-L: `Patterns\Finite\Ranks.lean` lines 21 to 43 and 195 to 220 (`rank_of_minor`, `ecDesign`, `ec_design_det`, `ec_design_rank`); `Patterns\Finite\Algebra.lean` lines 894 to 897 (`ec_regraduation`). About 90 KB. Nothing of the first paper is used.

---

## 0. The result in brief

On K_E's Form (EQP2 to EQP4; the constants R_E, c_E, κ_E, g, η, each positive) and for every solution:

1. **(i) The design matrix is computed, not printed.** The five forward equations D = 2πR_E, ω_n = nc_E/R_E, H_E = κ_Eω_n²A²/2, Δz = 2π/η, |F_0| = g q q_s λ C η give the matrix of ∂log reading/∂log constant equal to `ecDesign`, determinant 1, rank 5.
2. **(ii) The inverses** on nonzero inputs: R_E = D/(2π), c_E = R_Eω_n/n, κ_E = 2H_E/(ω_n²A²), η = 2π/Δz, g = −F_0/(q q_s λ C η).
3. **(iii) What every other reading reaches.** Call a reading *other* when it uses neither an internal ruler of K_E nor an amplitude channel for z: it is unchanged by the change of the internal length standard, (R_E, c_E) ↦ (dR_E, dc_E), and by the change of the amplitude standard, (w, P_E, κ_E, η) ↦ (dw, P_E/d, κ_E/d², η/d), for every d > 0. Then, exactly:
   - (iii-a) the Form's equations, energies and readings go over into themselves under both changes, so both are changes of description of one wave (DERIVED; `ec_regraduation` carries the amplitude part);
   - (iii-b) on positive constants, two tuples give the same (c_E/R_E, κ_E/η², g) **exactly when** they differ by the two changes (the fibres of π = (c_E/R_E, κ_E/η², g) are exactly the orbits): so **every other reading depends on the five constants only through c_E/R_E, κ_E/η² and g**;
   - (iii-c) the display x = ηz obeys (κ_E/η²)(ẍ + ω_n²x) = −J_Q∂_xΩ̃(x, λ) for every member of the interaction's family written in the display (EQP4's: (κ_E/η²)(ẍ + ω_n²x) = −g q q_s λ C cos x), and the receiver energy in the display is (κ_E/η²)(ẋ² + ω_n²x²)/2; so the display's history, every frequency, the receiver energy, the interaction energy, the reciprocal phase rate, the controller's work and the force ratio are each functions of π, the controls and the display's data, and **each of the three is reached**: ω_n gives c_E/R_E; the receiver energy at a known display amplitude gives κ_E/η²; the interaction energy or the controller's work with the source and the envelope calibrated gives g;
   - (iii-d) the log-gradients of π have rank 3, and their kernel is spanned by exactly the two changes; of the five forward readings only ω_n's row lies in their span: D needs the ruler, and H_E at amplitude A, Δz and F_0 on z need the amplitude channel;
   - (iii-e) with the source or the envelope not calibrated, (q_s, g) ↦ (d_s q_s, g/d_s) and (λ, g) ↦ (d_λ λ, g/d_λ) leave every reading unchanged: then only the product g q_s λ is reached; a calibrated force at z = 0 on z in amplitude units, with q, q_s, λ, C calibrated, gives gη.

This is the claims page's E.EXTRA.464 ("Every other reading of this Form reaches only c_E/R_E, κ_E/η² and, with calibrated source and envelope, g") and E.EXTRA.504-512 (the (R_E, c_E) invariance, the display equation, gη at z = 0, the source change), stated and derived for every solution and, for (iii-a) to (iii-d), for every member of the interaction's family written in the display.

What it rests on that is not reviewed: EQP2 to EQP4 (UNTRACED) for the Form, the registration and the interaction; canonical evolution (IMPORT) for the receiver equation as the law of the wave's motion. Items (i), (ii), (iii-b) and (iii-d) are algebra on the forward equations and rest on nothing else.

---

## 1. The author's words (HINT) and his setup

- The author (2 December 2026, msg_1043), on defining an attribute: "In this instance, we can define the list of characteristics of electric charge, and then we can show thst th turning satisfied those characteristics."
- The author (27 November 2026, rule 10 of the physics rules): "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something."

**His setup, stated before any calculation.** K_E is the charge-coupling space: an oriented circle of radius R_E with one real value of zero mean at each point, a wave law with constants c_E and κ_E (EQP2), a registered amount z read on the display r(z) = (cos ηz, sin ηz) (EQP3), and one interaction U = B sin(ηz) = J_QΩ_E with the electric wave (EQP4), B = g q q_s λ C (`space-charge-coupling` SPEC 2.1 to 2.3, 3.1 to 3.3). Its five constants are not fixed; five named measurements, each needed, would fix them (SPEC 2.13). This derivation asks only which combinations of the five the readings other than those five reach. Nothing in the setup is changed.

Searched (both archives): `reaches only`, `every other reading`, `standard` with `ruler` (no message of the author on these words; the sentence is the appendix's, `III-pat-ec.md` line 463, UNTRACED until rebuilt here). Catalog: searched "every other reading reaches only c_E/R_E kappa_E/eta^2 and g"; nearest: SPEC:space-charge-coupling:e4 (`SPEC.md`:60, the card itself); OBJ:GRANULARITY:GRN-70; SPEC:lib-anchors:T.5. No statement on file gives (iii): the gate's check 4 is re-confirmed (`ec_regraduation` covers only the (κ_E, η) part of (iii-a)).

---

## 2. Premises, labels and the law list

| Premise | Where it is used | Label and source |
|---|---|---|
| EQP2: K_E = ℝ/2πℤ, ds² = R_E²dθ², dμ = dθ/2π, action (κ_E/2)∫(w_t² − (c_E/R_E)²w_θ²), mean-zero finite-energy data | ω_n, H_E, the receiver equation | UNTRACED (selected, no selector; SPEC 3.1) |
| EQP3: z = ⟨h_r, w⟩; the display r(z) = (cos ηz, sin ηz); C = ⟨h_r, h_s⟩ | Δz, the display x = ηz | UNTRACED (SPEC 3.3) |
| EQP4 and its family: U = J_QΩ(z, λ); EQP4's member Ω_E = gκ_Q q_s λ C sin(ηz), so U = g q q_s λ C sin(ηz) with q = κ_QJ_Q | F_0, U, Φ̇, the controller's work; (iii-c) | UNTRACED (SPEC 3.3; q = κ_QJ_Q DEFINITION, DEF Q-1) |
| Canonical evolution: κ_E(z̈ + ω_n²z) = −J_Q∂_zΩ, the free remainder free | (iii-c) | IMPORT (classical variational mechanics; SPEC 3.3, 3.10) |
| The five forward equations as readings of named measurements | (i), (ii) | the Form's equations (EQP1 to EQP5) evaluated; the measurements are not on file (SPEC 3.13: "no census value has a forward equation to the five") |
| The two standards (an internal length unit ℓ_E; a receiver-amplitude unit) | the definition of an *other* reading | DEFINITION (I-ec's register "declares the internal length unit ℓ_E and the receiver-amplitude unit as standards", `III-pat-ec.md` line 463; restated here as the class of readings unchanged by them) |

**Law list.**

| Law | Label | What rests on it | Disposition |
|---|---|---|---|
| EQP2 to EQP4 (the Form, the registration, the interaction) | UNTRACED | every clause | already on the law list (SPEC 3.1 to 3.3); every result here is stated *on EQP2 to EQP4* |
| Canonical evolution as the wave's law of motion | IMPORT | (iii-c) only | already listed (SPEC 3.3); (i), (ii), (iii-a)'s algebra, (iii-b), (iii-d), (iii-e) do not use it |

No conservation statement and no item of A3 is used. **Unreviewed laws and imports the results rest on:** EQP2 to EQP4 (UNTRACED); canonical evolution (IMPORT) for (iii-c).

---

## 3. Notation and the class

The constants p = (R_E, c_E, κ_E, g, η) ∈ ℝ₊⁵. The controls and preparations (n ≥ 1, q, q_s, λ(t), C, the marks a, b, the amplitude A, the phases) are registered data, not constants. The two changes of standards act on p by

  L_d: (R_E, c_E) ↦ (dR_E, dc_E), the rest unchanged;  A_d: (κ_E, η) ↦ (κ_E/d², η/d), with w ↦ dw, P_E ↦ P_E/d, z ↦ dz, the rest unchanged;

for every d > 0. A reading is *other* when its value does not change under L_d and A_d for every d > 0 (it uses neither standard). π(p) = (c_E/R_E, κ_E/η², g).

The class: every positive p, every n ≥ 1, every registered control, every finite-energy solution, and for (iii-a) to (iii-d) every member of the interaction's family whose interaction, written in the display, is a fixed C¹ function Ω̃(x, λ) (EQP4's: Ω̃ = gκ_Q q_s λ C sin x). Five is the number of the Form's constants (the register N = 5 of SPEC 3.13), a number the Form produces (G3).

---

## 4. The derivation

### Step 1. Clause (i): the design matrix from the forward equations

Each forward reading is a monomial in the constants (the controls held): D = 2πR_E; ω_n = n c_E R_E⁻¹; H_E = (nA)²/2 · κ_E c_E² R_E⁻²; Δz = 2π η⁻¹; |F_0| = (q q_s λ C) g η. Its logarithm is linear in (log R_E, log c_E, log κ_E, log g, log η) with the exponents as coefficients:

  D: (1, 0, 0, 0, 0); ω_n: (−1, 1, 0, 0, 0); H_E: (−2, 2, 1, 0, 0); Δz: (0, 0, 0, 0, −1); |F_0|: (0, 0, 0, 1, 1).

This is `ecDesign` row by row; its determinant is 1 (`ec_design_det`) and its rank 5 (`ec_design_rank`). So `ecDesign` is computed from the Form, not copied (E.RANK.rows). DERIVED (script check 1).

### Step 2. Clause (ii): the inverses

On nonzero inputs, solving the five equations in order: R_E = D/(2π); c_E = R_Eω_n/n; κ_E = 2H_E/(ω_n²A²); η = 2π/Δz; g = −F_0/(q q_s λ C η) (F_0 signed as SPEC 3.3 writes it). Substituting back returns the readings (script check 2). DERIVED.

### Step 3. Clause (iii-a): the two changes are changes of description

Under A_d: the kinetic energy P_E²/(2κ_E) ↦ (P_E/d)²/(2κ_E/d²) = P_E²/(2κ_E); the gradient energy κ_E(c_E/R_E)²w_θ²/2 ↦ (κ_E/d²)(c_E/R_E)²d²w_θ²/2, the same; the display ηz ↦ (η/d)(dz) = ηz; so H_E, U = J_QΩ̃(ηz, λ), the force ratio and the reciprocal phase are unchanged (`ec_regraduation`, GENERAL, carries the three identities). The receiver equation κ_E(z̈ + ω_n²z) = −J_Q η∂_xΩ̃ becomes (κ_E/d²)(dz̈ + ω_n²dz) = −J_Q(η/d)∂_xΩ̃, which is the same equation divided by d. Under L_d: ω_n = nc_E/R_E ↦ n dc_E/(dR_E) = ω_n, and every frequency, energy and amount on K_E is unchanged (the internal length enters the Form only through c_E/R_E once μ is normalized, EQ-G2: dμ = dθ/2π). So both changes send solutions to solutions with every other reading kept. DERIVED (script check 4).

### Step 4. Clause (iii-b): the fibres of π are exactly the orbits

Let p, p′ be positive with π(p) = π(p′). Put d₁ = R′_E/R_E and d₂ = η′/η, both positive. Then c′_E = (c_E/R_E)R′_E = d₁c_E, and κ′_E = (κ_E/η²)η′² = d₂²κ_E, and g′ = g: so p′ = A_{1/d₂} L_{d₁} p. Conversely L and A keep π: c_E/R_E ↦ dc_E/(dR_E), κ_E/η² ↦ (κ_E/d²)/(η/d)², g unchanged. So the functions of p that every L_d and A_d keep are exactly the functions of π (each such function is constant on each orbit, which is a fibre of π). Hence **every other reading depends on the five constants only through c_E/R_E, κ_E/η² and g**. DERIVED (script check 5; Lean scratch `display_fibre_iff`).

### Step 5. Clause (iii-c): the display equation, and the three are reached

With Ω(z, λ) = Ω̃(ηz, λ) and x = ηz: ∂_zΩ = η∂_xΩ̃, and κ_E(z̈ + ω_n²z) = −J_Qη∂_xΩ̃ is, after division by η and with z = x/η,

  **(κ_E/η²)(ẍ + ω_n²x) = −J_Q ∂_xΩ̃(x, λ)**,

for every C¹ Ω̃ (script check 3; Lean scratch `display_equation_iff`, `display_second_derivative`). For EQP4, J_QΩ̃ = g q q_s λ C sin x, so (κ_E/η²)(ẍ + ω_n²x) = −g q q_s λ C cos x (the appendix's equation, `III-pat-ec.md`, now derived). The receiver energy of the registered sector is κ_E(ż² + ω_n²z²)/2 = (κ_E/η²)(ẋ² + ω_n²x²)/2 (Lean scratch `display_energy`). So, with the display's initial data, the controls and the electric wave's J_Q, the display's history is a solution of an equation whose only constants are ω_n = n(c_E/R_E) and κ_E/η² (and Ω̃'s), and the readings on it are:

| Reading (no ruler, no amplitude channel) | In the display | Reaches |
|---|---|---|
| the frequency of a harmonic of known degree n | ω_n = n(c_E/R_E) | c_E/R_E |
| the registered sector's energy at a known display amplitude X | (κ_E/η²)ω_n²X²/2 | κ_E/η² (with c_E/R_E) |
| the interaction energy | U = g q q_s λ C sin x | g (with q_s, λ calibrated) |
| the reciprocal phase rate | Φ̇ = gκ_Q q_s λ C sin x | g |
| the controller's work | W = ∫ g q q_s C sin x dλ | g |
| the force on the display | −∂_xU = −g q q_s λ C cos x | g |
| the force ratio | F_z(z)/F_z(0) = cos x | none |

Each of the three is reached by at least one row, so none of them can be dropped from the list of what the other readings reach. DERIVED (script check 4 verifies that every row is unchanged by L_d and A_d).

### Step 6. Clause (iii-d): rank, kernel, and which forward readings need a standard

The log-gradients of π in the order (R_E, c_E, κ_E, g, η) are (−1, 1, 0, 0, 0), (0, 0, 1, 0, −2), (0, 0, 0, 1, 0): rank 3 (a nonzero 3 × 3 minor in columns c_E, κ_E, g; Lean scratch `display_rows_rank` through `rank_of_minor`); kernel spanned by (1, 1, 0, 0, 0) and (0, 0, 2, 0, 1), which are L_d's and A_d's directions (Lean scratch `display_rows_kernel`). Of `ecDesign`'s rows, ω_n's (−1, 1, 0, 0, 0) is the first row of π's (Lean scratch `omega_row_in_span`); the rows of D, H_E at amplitude A, Δz and F_0 each raise the rank to four (script check 6): D needs the internal ruler, the other three the amplitude channel. So the five-reading design reaches rank 5 only with both standards realized, and without them the readings reach rank 3: exactly c_E/R_E, κ_E/η² and g.

### Step 7. Clause (iii-e): the source and the envelope

The drive enters every reading as the product g q q_s λ C (Steps 1 and 5). So (q_s, g) ↦ (d_s q_s, g/d_s) and (λ, g) ↦ (d_λλ, g/d_λ) leave every reading unchanged (script check 7): with an uncalibrated source or envelope only g q_s λ is reached, and "with calibrated source and envelope, g" is exactly the condition under which g itself is reached. At z = 0, a force on z read in amplitude units with q, q_s, λ, C calibrated gives F_0 = −g q q_s λ C η, that is gη (Step 1's last row).

---

## 5. The instances

The claims page's tests E.N5 (2ω₁, 4H_E, ηz = π/3 at Δz/6, F_z/F_z(0) = 1/2) are substitutions into Steps 1 and 5 (n = 2 doubles ω₁; doubling A quadruples H_E; z = Δz/6 gives ηz = π/3; cos(π/3) = 1/2); they carry no result of their own. No worked example is added.

---

## 6. Exactly where this goes against established physics

The result is mathematics on the Form; it uses no premise of established physics except canonical evolution (IMPORT), named, for (iii-c). It touches one textbook habit, stated as a premise: **that a constant of a wave law is fixed once its forward equations are written.** What the mathematics shows: without an internal ruler and an amplitude channel the readings reach three combinations of the five constants, not five (Steps 4 and 6). The observation that could decide each remaining direction: an independent internal ruler reading D on K_E, and an amplitude channel for z independent of the display; neither is on file (`III-pat-ec.md` N2, "Whether such instruments exist is not yet understood").

---

## 7. What is not yet understood, exactly

Nothing in (i) to (iii) stops: each is proved for every member of its class. What the mathematics leaves open is stated, not closed: whether an internal ruler of K_E and an amplitude channel for z exist as instruments is not yet understood (the appendix's own sentence, `III-pat-ec.md` line 463); without them the five constants are fixed only up to L_d and A_d, and π is what any other reading can fix. No measurement of any of the five readings, or of π, is on file (SPEC 3.13). Nothing is offered to close either.

---

## 8. The Lean obligation (the card, `proof_cards\R526_receiver_rows_from_forward.md`)

Clause (iii), beside `Patterns\Finite\Ranks.lean` (`ecDesign`), importing it and Mathlib:

1. `display_fibre_iff`: on positive constants, `c/R = c′/R′ ∧ κ/η² = κ′/η′² ∧ g = g′ ↔ ∃ d₁ d₂ > 0, R′ = d₁R ∧ c′ = d₁c ∧ κ′ = d₂²κ ∧ η′ = d₂η ∧ g′ = g`.
2. `display_equation_iff` (pointwise) with `display_second_derivative` (the second derivative of ηz is η z̈): `κ(z̈ + ω²z) = −J(η∂ₓΩ̃) ↔ (κ/η²)(ηz̈ + ω²ηz) = −J∂ₓΩ̃`.
3. `display_energy`: `κ(ż² + ω²z²)/2 = (κ/η²)((ηż)² + ω²(ηz)²)/2`.
4. `display_rows_rank`, `display_rows_kernel`, `omega_row_in_span`; and the four rows of D, H_E, Δz, F_0 each with the three display rows at rank 4 (`rank_of_minor` on a 4 × 4 minor).
5. `source_envelope_change`: `(g/d_s)(d_s q_s) = g q_s` and `(g/d_λ)(d_λλ) = gλ` (`field_simp`).

Items 1 to 4 compiled in scratch with `lake env lean` (standard axioms only); 5 is one line. Mathlib: `field_simp`, `linear_combination`, `HasDerivAt.const_mul`, `Matrix.det_fin_three`, `Matrix.mulVec`; the library's `rank_of_minor`. Chance: **LIKELY**.

---

## 9. Checks run, and precision

`scripts\receiver_rows.py` (sympy, exact), output `scripts\receiver_rows_output.txt`: checks 1 to 7 as named in Steps 1 to 7; ALL CHECKS PASS. No measured value enters; every number is exact.

---

## 10. The proof gate, G1 to G10

- G1 Claim: `space-charge-coupling` claim item 9; 2.13 (register R526).
- G2 Not already proved: `ec_regraduation` (Algebra.lean:894) covers the amplitude part of (iii-a) only and is called; `ec_design_det`, `ec_design_rank` are called for (i); no statement on file gives (iii-b) to (iii-e) (catalog, section 1).
- G3 General: every positive tuple of constants, every control, every solution, every member of the family written in the display; five is the Form's number of constants. GENERAL.
- G4 No special place: none.
- G5 Not one objection.
- G6 Not weaker: E.EXTRA.464 and 504-512 as the appendix words them, each derived; nothing dropped.
- G7 Needed: without (iii), SPEC 2.13's "a change of the unit of z moves κ_E and η together" and the claims E.EXTRA.464, 504-512 stay BLOCKED.
- G8 Reported: N = 1 (clause (iii) of the one card), S = 0, W = 0, T = 0.
- G9 Physics proof: this file.
- G10 Reviewed: the check (T2) gets G1 to G9.

---

## 11. Objections, with the place that answers each

1. *"Five forward equations of rank 5 fix the five constants."* Only with both standards realized: Step 6.
2. *"The display equation is the appendix's assertion."* Derived for every member written in the display: Step 5.
3. *"g is reached by the force at z = 0."* Only as gη, and only with the amplitude channel: Step 7.
