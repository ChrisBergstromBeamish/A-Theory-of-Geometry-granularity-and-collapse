# DERIVE-REGISTERED-SECTOR: the forced response of K_E's Form along a registered profile, and the efforts at the held marks (R524, clause (iv) with (i) to (iii))

**State (Sun 6 Dec 2026, written 20:38 to 20:41 PST, by `date`; HOLD-DERIVE-P).** THEORY_COMMON read. GR_PROMPT.md read (no conservation statement of A3, clock rate, gravity or causal boundary is used; the balance below is derived from the Form's wave equation, and A3.4 is not used). DONE: the derivation the pre-proof gate found owed for R524 (`reviews\PRE-PROOF-GATE-W2.md`, row R524: "the derivation T1 that states (iv) (torques at the held marks)"), with (i) to (iii) restated as the forced response they are; exact symbolic checks `scripts\registered_sector.py` (output beside it: ALL CHECKS PASS); the card's (iv) compiled in scratch in its modal and pointwise parts (`LEAN\patterns_codex2\hold_derive_p\RegisteredSector.lean`, `lake env lean`, standard axioms only); the card `proof_cards\R524_registered_sector.md` updated in place. NEXT: the independent check (T2); the gate run again on the card. No register, registry, FROZEN.json or page edited; no `lake build`.

**Read, with the version.** `specs\THEORY_COMMON.md` whole; `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md` whole; `specs\PRE_PROOF_GATE.md`; `specs\THEORY_STEP_BRIEFS.md` T1; the model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. The gate's entry for R524 (`reviews\PRE-PROOF-GATE-W2.json`); the register's row R524. `docs\space-charge-coupling\SPEC.md` lines 1 to 70 (3.1 to 3.13; e2). The appendix `...\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\I-ec.md` lines 56 to 215 (EQ-G2 to EQ-G8; older than the v0.6 axioms: HINT or IMPORT until rebuilt, and rebuilt here). `docs\space-colour\derive\DERIVE-COLOUR-C6.md` Step 2 (iv) and Step 4 (ii) (the reading of a turn; K_E's turn is the translation). Lean (read, not changed), ROOT-L: `Patterns\Analysis\Spectra.lean` lines 540 to 625 (`profile_overlap`, `profile_normalization`, `profiles_orthogonal`); `Patterns\Analysis\Variation.lean` lines 37 to 145 (`Trial`, `Field`, `hasDerivAt_integral_of_continuous`), 598 to 700 (`euler_periodic`, `dx_periodic`, `dt_periodic`, `integral_mul_self_deriv`), 973 to 1100 (`colourJ`, `colour_J_power`), 1161 to 1200 (`receiver_euler`, `ec_receiver_euler`). About 110 KB. Nothing of the first paper is used.

---

## 0. The result in brief

On K_E's Form (an oriented circle θ ∈ ℝ/2πℤ, dμ = dθ/2π, one real value w of zero mean, the action (κ_E/2)∫(w_t² − ν²w_θ²) dt dμ, ν = c_E/R_E, P_E = κ_Ew_t), for every solution of the forced wave equation **κ_E(w_tt − ν²w_θθ) = f**, with f any continuous forcing density of zero mean:

1. **The reading of K_E's turn changes at the forcing's effort: J̇_{E,θ} = −⟨f, w_θ⟩**, where J_{E,θ} = −⟨P_E, w_θ⟩ is the reading of the translation of the circle, the one turn of K_E's Form (DERIVE-COLOUR-C6 Step 4 (ii)). With no forcing it is constant.
2. **The forced response along a registered profile** (forcing F(t)h_a, h_a = √2 cos n(θ − a), any n ≥ 1, any mark a, F continuous): (i) z = ⟨h_a, w⟩ obeys κ_E(z̈ + ω_n²z) = F, ω_n = nν; the second profile of degree n, √2 sin n(θ − a) (a quarter wavelength from the mark), and every other harmonic are free; (ii) H_E[w] = H_E[h_az] + H_E[w − h_az], with no cross term; (iii) z, and so C, U and F_z, do not depend on w − h_az. And J̇_{E,θ} = −F z_a, with **z_a = ⟨∂_ah_a, w⟩ = ⟨h_a, w_θ⟩ = n z₂**, z₂ the amount on the second profile.
3. **(iv) The efforts at the held marks, for every interaction.** Let the forcing come from an interaction U(z₁, …, z_N; a₁, …, a_N, b₁, …, b_M), any C¹ function of the amounts z_i = ⟨h_i, w⟩ on N registered profiles h_i = √2 cos n_i(θ − a_i) (any degrees) and of M further marks b_j that enter it only explicitly, so f = −Σ_i(∂U/∂z_i)h_i. Define the effort each mark takes as minus the derivative of U in that mark at fixed full wave: τ_{a_i} = −(∂_{a_i}U + ∂_{z_i}U · z_{i,a}), τ_{b_j} = −∂_{b_j}U. Then, with every mark held,

   **J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −𝒟U,**  𝒟U = Σ_i ∂_{a_i}U + Σ_j ∂_{b_j}U (explicit derivatives) = d/dc U[w(· − c); a + c, b + c] at c = 0.

   So the reading of the turn balances the marks' efforts **exactly when the interaction is unchanged by a common turn of the wave and of every mark**. EQP4's interaction U = G cos n(a − b) sin(ηz), G = g q q_s λ, is so unchanged (a common turn keeps z and a − b): **J̇_{E,θ} + τ_a + τ_b = 0**, with I-ec's printed forms τ_a = −G(C_aS + CS′z_a), τ_b = −GC_bS, J̇_{E,θ} = GCS′z_a recovered exactly. Held marks take efforts that do no work (ȧ = ḃ = 0).
4. **On one profile times an amount the reading is zero:** on w = h z, P_E = h p, for every real periodic profile h, J_{E,θ} = 0 and z_a = 0 (⟨h, h′⟩ = 0); in particular on w = h_az (SPEC e2 (iv)'s second clause).
5. **The reading is bounded by the energy:** ν|J_k| ≤ E_k for every harmonic pair, so (c_E/R_E)|J_{E,θ}| ≤ H_E on every wave of finite energy.

What the results rest on that is not reviewed: EQP2 (the Form), EQP3 (the registration), EQP4 (the interaction, for item 3's instance), all UNTRACED; canonical evolution (IMPORT) for the forced wave equation as the wave's law of motion; the efforts' definition (DEFINITION, I-ec EQ-G8) with EQP5 (UNTRACED) for reading τ as what holds the marks. Items 1, 2, 4 and 5 are mathematics on the forced wave equation; item 3's identity is mathematics for every interaction; its zero is EQP4's.

---

## 1. The author's words (HINT) and his setup

No message of the author speaks of the efforts at the marks or of the receiver's turn reading (searches below); the setup is the specification's, from the published charge-coupling page.

**His setup, stated before any calculation.** K_E is the charge-coupling space with its selected Form (EQP2): an oriented circle of radius R_E, one real value of zero mean at each point, the wave law with constants c_E and κ_E; the registered amount z = ⟨h_r, w⟩ on the profile h_r = √2 cos n(θ − a) with its mark a, and the source profile h_s = √2 cos n(θ − b) with its mark b, C = ⟨h_r, h_s⟩ = cos n(a − b) (EQP3); one interaction U = B sin(ηz) = J_QΩ_E, B = g q q_s λ C (EQP4) (`space-charge-coupling` SPEC 2.1 to 2.3, 3.1 to 3.3, 3.6, 3.10). The gate's open clause: "with the marks a, b held, J̇_{E,θ} + τ_a + τ_b = 0, and J_{E,θ} = 0 on w = h_rz (I-ec EQ-G8)". Nothing in the setup is changed; this derivation says nothing about how K_E sits beside any other space.

Searched (both archives): `torque`, `clamp`, `reference angle` (no message of the author; the efforts are the appendix's, I-ec EQ-G8, UNTRACED until rebuilt here). Catalog: searched "reference angle efforts at the held marks balance the turn reading of the receiver circle"; nearest: SPEC:space-charge-coupling:3.6 (`SPEC.md`:46, the claim itself); OBJ:GEOMETRY:GEO-E-3; ROOT-L `receiver_power` (Receivers.lean:305, the energy balance, not the efforts). No statement on file gives item 3; `colour_J_power` (Variation.lean:1050) gives item 1 on the twisted loop (return −1), by a proof that does not use the return's sign except through the periodicity of products (section 8).

---

## 2. Premises, labels and the law list

| Premise | Where it is used | Label and source |
|---|---|---|
| EQP2: K_E = ℝ/2πℤ, dμ = dθ/2π, w real, periodic, mean zero; the action (κ_E/2)∫(w_t² − ν²w_θ²) | every item | UNTRACED (selected, no selector; SPEC 3.1) |
| EQP3: the registered profiles h_i = √2 cos n_i(θ − a_i) and their marks; z_i = ⟨h_i, w⟩; C = ⟨h_r, h_s⟩ | items 2, 3, 4 | UNTRACED (SPEC 3.3) |
| EQP4: U = G cos n(a − b) sin(ηz), G = g q q_s λ (q = κ_QJ_Q) | item 3's instance | UNTRACED (SPEC 3.3) |
| The forced wave equation κ_E(w_tt − ν²w_θθ) = f, f = −δU/δw | items 1 to 3 | IMPORT: canonical evolution (classical variational mechanics), as SPEC 3.3 labels it |
| τ_m = −∂U/∂m at fixed full wave, for each mark m | item 3 | DEFINITION (I-ec EQ-G8: "take the angle derivatives at fixed full wave"); reading τ as the effort on whatever holds the mark: EQP5, UNTRACED |
| The marks held: ȧ_i = ḃ_j = 0 | item 3 | hypothesis of the statement (SPEC e2 (iv): "with the marks a, b held") |
| Finite energy; for Lean, the library's class `Field` (continuous second partial derivatives, periodic) | every item | the class; the modal form (item 2's pairs) carries finite-energy data |

**Law list.**

| Law | Label | What rests on it | Disposition |
|---|---|---|---|
| EQP2 to EQP4 | UNTRACED | every item (EQP4 only item 3's zero) | already on the law list (SPEC 3.1 to 3.3); every result here is stated *on EQP2 to EQP4* |
| Canonical evolution | IMPORT | items 1 to 3 | already listed (SPEC 3.3) |
| EQP5 (what holds the marks, I-ec's "clamps") | UNTRACED | only the physical reading of τ; no identity here rests on it | listed; the identities hold with τ as defined |
| "A reading is kept when the law is unchanged by the turn" (Noether's theorem as a law) | IMPORT, not used | nothing | item 3 derives the case on the Form directly, with the exact defect −𝒟U; criterion 1 |

**Unreviewed laws and imports the results rest on:** EQP2 to EQP4 (UNTRACED); canonical evolution (IMPORT); EQP5 for the reading of τ only. No item of A3 is used.

---

## 3. Notation and the class

⟨f, g⟩ = (1/2π)∫₀^{2π} f g dθ. A wave of finitely many harmonics: w = Σ_k √2(x_k cos kθ + y_k sin kθ); its energy H_E = Σ_k E_k, E_k = (κ_E/2)(ẋ_k² + ẏ_k² + ω_k²(x_k² + y_k²)), ω_k = kν (`space-inertia`'s circle statements, cited by SPEC 3.2). The reading of the turn: the translation g_c: w(θ) ↦ w(θ − c) is the circle's one flow of maps of the Geometry (DERIVE-COLOUR-C6 Step 4 (ii)); its reading is J_{E,θ} = κ_E⟨w_t, Xw⟩ with X = −∂_θ, that is J_{E,θ} = −⟨P_E, w_θ⟩ (Step 2 (iv) there; on the circle it is the up file's and the claims page's J_{E,θ}). On the harmonics, J_{E,θ} = Σ_k κ_E k(x_kẏ_k − y_kẋ_k) (script check 1).

The class: every n ≥ 1, every mark, every number N of registered profiles of any degrees, every number M of further marks, every C¹ interaction of them, every continuous forcing density, every finite-energy solution. No number is fixed (G3); no place on the circle is singled out (G4: a common turn of the circle changes nothing, which is item 3's content).

---

## 4. The derivation

### Step 1. Item 1: the turn's reading under any forcing (general)

For a solution with continuous second partial derivatives: J̇ = −κ_E⟨w_tt, w_θ⟩ − κ_E⟨w_t, w_θt⟩. With κ_Ew_tt = κ_Eν²w_θθ + f: J̇ = −κ_Eν²⟨w_θθ, w_θ⟩ − ⟨f, w_θ⟩ − κ_E⟨w_t, ∂_θw_t⟩. On the circle ⟨w_θθ, w_θ⟩ = (1/2π)[w_θ²/2]₀^{2π} = 0 and ⟨w_t, ∂_θw_t⟩ = (1/2π)[w_t²/2]₀^{2π} = 0 (periodicity). So **J̇_{E,θ} = −⟨f, w_θ⟩**. On the harmonics the same identity is algebra: each pair obeys κ_E(ẍ_k + ω_k²x_k) = f_k^c, κ_E(ÿ_k + ω_k²y_k) = f_k^s (the projections of f), and d/dt[κ_E k(x_kẏ_k − y_kẋ_k)] = k(x_kf_k^s − y_kf_k^c); summed over k this is −⟨f, w_θ⟩ (script check 3). For f = 0 each pair's reading is constant; for a forcing on finitely many harmonics and data of finite energy, J_{E,θ} is the finitely many forced pairs' readings plus a sum of constants (absolutely summable by Step 6), so the identity holds on every finite-energy solution. DERIVED.

The proof is `colour_J_power`'s (Variation.lean:1050, the twisted loop, return −1) with the periodic return in place of the twisted one: the two boundary terms vanish on both, because w_θ² and w_t² are periodic in either case.

### Step 2. Items 2 (i) to (iii): the forced response along h_a

With f = F(t)h_a: projecting the equation on the harmonics (script check 2), the pair of degree n obeys κ_E(ẍ_n + ω_n²x_n) = F cos na, κ_E(ÿ_n + ω_n²y_n) = F sin na, and every other pair is free. Rotating the pair by the mark, z = x_n cos na + y_n sin na = ⟨h_a, w⟩ and z₂ = −x_n sin na + y_n cos na = ⟨√2 sin n(θ − a), w⟩: **κ_E(z̈ + ω_n²z) = F** and **κ_E(z̈₂ + ω_n²z₂) = 0**. (ii) H_E[w] = H_E[h_az] + H_E[w − h_az]: with r = w − h_az, the kinetic cross term is κ_Eż⟨h_a, r_t⟩ = κ_Eż (d/dt)⟨h_a, r⟩ = 0, because h_a has zero overlap with the rest at every time (`profile_overlap`, `profiles_orthogonal`); the gradient cross term is κ_Eν²z⟨h_a′, r_θ⟩ = −κ_Eν²z⟨h_a″, r⟩ = κ_Eν²n²z⟨h_a, r⟩ = 0, after a periodic integration by parts and −h_a″ = n²h_a (script check 2 (ii)). (iii) ⟨h_a, w − h_az⟩ = 0, so z depends on w only through its own amount, and C, U, F_z are functions of z and the controls. These are SPEC e2 (i) to (iii) as the card already holds them (freezable now). DERIVED.

The turn's reading of the forced pair, in the rotated amounts, is κ_En(zż₂ − z₂ż) (x ẏ − y ẋ is unchanged by a rotation of the pair), and by Step 1 **J̇_{E,θ} = −F⟨h_a, w_θ⟩ = −F z_a**, where z_a = ⟨∂_ah_a, w⟩ = ⟨h_a, w_θ⟩ (∂_ah_a = −∂_θh_a and a periodic integration by parts) = **n z₂** (script check 3; Lean scratch `forced_pair_turn_rate`). So the forced pair's reading changes only through the amount on the second profile, which moves freely: if it starts empty and at rest, it stays empty, and the reading of the registered sector stays zero.

### Step 3. Item 3: the efforts at the held marks (every interaction)

Let U = U(z₁, …, z_N; a₁, …, a_N, b₁, …, b_M), C¹, with z_i = ⟨h_i, w⟩. Its variation in w is δU = Σ_i ∂_{z_i}U ⟨h_i, δw⟩, so the forcing is f = −Σ_i ∂_{z_i}U h_i, and by Step 1 and Step 2's z_{i,a} = ⟨h_i, w_θ⟩:

  J̇_{E,θ} = −⟨f, w_θ⟩ = Σ_i ∂_{z_i}U · z_{i,a}.

The derivative of U in a mark at fixed full wave takes both the explicit dependence and the dependence through z_i (∂z_i/∂a_i = z_{i,a}): τ_{a_i} = −(∂_{a_i}U + ∂_{z_i}U z_{i,a}), τ_{b_j} = −∂_{b_j}U. Adding:

  **J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −(Σ_i ∂_{a_i}U + Σ_j ∂_{b_j}U) = −𝒟U.**

And 𝒟U is the derivative of U under a common turn c of the wave and every mark: the turn keeps every z_i (⟨√2 cos n_i(θ − a_i − c), w(θ − c)⟩ = z_i, script check 4c), so only the explicit dependence moves. DERIVED for every interaction (script checks 4b, 4c; Lean scratch `efforts_balance_general`).

**EQP4.** U = G cos n(a − b) sin(ηz) depends on the marks explicitly only through a − b, so 𝒟U = 0 and **J̇_{E,θ} + τ_a + τ_b = 0**. In I-ec's notation, C = cos n(a − b), C_a = −n sin n(a − b) = −C_b, S = sin ηz, S′ = η cos ηz: τ_a = −G(C_aS + CS′z_a), τ_b = −GC_bS, J̇_{E,θ} = GCS′z_a, each recovered exactly (script check 4a; Lean scratch `eqp4_efforts_balance`, `eqp4_tau_a_is_derivative`, the latter checking τ_a as the derivative at fixed full wave). With the marks held, the efforts' power −τ_aȧ − τ_bḃ is zero: they do no work, so the energy statement of e1 (iii) is untouched.

**The family.** For every member U = J_QΩ(z, λ) whose dependence on the marks, apart from that through z, is through a − b (EQP4's Ω_E among them), the balance holds; for a member with an explicit dependence on one mark alone, the balance fails by exactly −𝒟U. That is the strongest statement the mathematics gives, and it is not narrowed.

### Step 4. Item 4: the reading on one profile times an amount

On w = h(θ)z(t), P_E = κ_Eh ż for any real periodic C¹ profile h: J_{E,θ} = −κ_E z ż ⟨h, h′⟩ and ⟨h, h′⟩ = (1/2π)[h²/2]₀^{2π} = 0; and z_a = ⟨h_a, (h_az)_θ⟩ = z⟨h_a, h_a′⟩ = 0 when h = h_a (script check 5; Lean scratch `one_profile_reading_zero`). So on the registered sector alone, w = h_az, J_{E,θ} = 0 and the efforts cancel. DERIVED.

### Step 5. Item 5: the reading is bounded by the energy

For each pair, E_k ∓ (ω_k/k)J_k = (κ_E/2)[(ẋ_k ± ω_ky_k)² + (ẏ_k ∓ ω_kx_k)²] ≥ 0, with ω_k/k = ν = c_E/R_E (script check 6). So ν|J_k| ≤ E_k and, summing, (c_E/R_E)|J_{E,θ}| ≤ H_E (the circle's counterpart of `colour_cone`). This is what makes the sum of the free pairs' readings converge on every finite-energy wave (Step 1). DERIVED.

---

## 5. The instances

SPEC e2's test (w_⊥ = h_kε cos(ω_kt + φ), k ≠ n, adds κ_Eω_k²ε²/2 and leaves z) is Step 2 (ii), (iii) with one free harmonic. I-ec EQ-G8's balance is Step 3 at EQP4. `Pilot.Closed.E_VAR_modeeq` (the selected member's coupled law and free harmonics) is Step 2 at EQP4 (the gate: "the selected member's instance only"). No worked example is added.

---

## 6. Exactly where this goes against established physics

- **Premise (established physics; IMPORT as a law): a reading is kept exactly when the law is unchanged by the corresponding turn (Noether's theorem), and a constraint's reactions are external to the system.** **What the mathematics shows here, without that premise:** on K_E's Form the turn's reading changes at −⟨f, w_θ⟩ for every forcing (Step 1), and the balance against the marks' efforts holds exactly when the interaction is unchanged by a common turn of the wave and every mark, with the exact defect −𝒟U otherwise (Step 3). The theorem is not used; the case is derived, with the condition named. Nothing here differs from the premise where both apply; the result adds the exact defect for interactions that single out one mark. **Deciding observation:** none is needed for an identity; whether the marks are held by anything physical (EQP5) is not on file.

---

## 7. What is not yet understood, exactly

Nothing in items 1 to 5 stops: each is proved for every member of its class. What stays open is stated, not closed: what holds the marks (I-ec's "clamps", EQP5) is UNTRACED: the identities hold with τ defined as the mark derivatives at fixed full wave, and whether a physical holder takes them is not on file. Nothing is offered to close it.

---

## 8. The Lean obligation (the card, `proof_cards\R524_registered_sector.md`, clause (iv))

In ROOT-L, beside `Patterns\Analysis\Spectra.lean` (`profiles_orthogonal`), importing `Patterns.Analysis.Spectra` and `Patterns.Analysis.Variation`:

1. `loop_J_power` (GENERAL, one statement for both returns σ = ±1): on a `Field` with w(θ + 2π) = σw(θ) solving M(w_ττ − ν²w_θθ) = f, `HasDerivAt (colourJ M w) (−⟨f, w_θ⟩) τ`. `colour_J_power` is its σ = −1 instance; K_E's clause is its σ = +1 instance (M := κ_E, ν := c_E/R_E). Proof: `colour_J_power`'s, with `dx_periodic`, `dt_periodic` in place of `dx_twisted`, `dt_twisted` (both give the vanishing boundary terms of `integral_mul_self_deriv`). The return +1 case compiled in scratch as `periodic_J_power` (`LEAN\patterns_codex2\hold_derive_p\LoopJPower.lean`, standard axioms only).
2. `registered_effort_identity`: ⟨h_a, w_θ⟩ = ⟨∂_ah_a, w⟩ on a periodic slice (`intervalIntegral.integral_mul_deriv_eq_deriv_mul` with periodicity); and ⟨Σ_iF_ih_i, w_θ⟩ = Σ_iF_i z_{i,a} (`intervalIntegral.integral_finset_sum`).
3. `efforts_balance_general`: J̇ + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −(Σ_i ∂_{a_i}U + Σ_j ∂_{b_j}U) (`Finset.sum` algebra; scratch: the one-mark case).
4. `eqp4_efforts_balance` and `eqp4_tau_a_is_derivative` (instances; compiled in scratch).
5. `one_profile_reading_zero` (compiled in scratch): ∫₀^{2π} h h′ = 0 for every C¹ profile with h(2π) = h(0).
6. The modal form for finite-energy data: `forced_pair_turn_rate`, `free_pair_turn_rate` (compiled in scratch), and the cone ν|J_k| ≤ E_k (`modal_bound`'s algebra, Down/Electric.lean, with ω in place of 1).

Mathlib: `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_mul_deriv_eq_deriv_mul`, `intervalIntegral.integral_finset_sum`, `HasDerivAt.mul`, `HasDerivAt.sin`, `HasDerivAt.cos`, `HasDerivAt.congr_deriv`, `linear_combination`; the library's `hasDerivAt_integral_of_continuous`, `integral_mul_self_deriv`, `dx_periodic`, `dt_periodic`. Gap: none for the library's class `Field`; the extension of item 1 from `Field` to every finite-energy datum is by the modal form (6), as the circle statements on file extend. Chance: **LIKELY**.

---

## 9. Checks run, and precision

`scripts\registered_sector.py` (sympy; exact integrals over the circle), output `scripts\registered_sector_output.txt`: checks 1 to 6 as named in Steps 1 to 5, on waves of three harmonics (degrees 2, 3, 5) with symbolic amounts, a symbolic forcing on each, symbolic interactions U(z, a, b) and V(z₁, z₂, z₃; a₁, a₂, a₃, b) of three registered profiles (two on one degree), and EQP4's U: ALL CHECKS PASS. No number with an uncertainty enters; every identity is exact.

---

## 10. The proof gate, G1 to G10

- G1 Claim: `space-charge-coupling` 2.6 (the marks' efforts), 2.10; `pattern-charge-coupling` claim item 8, 3.9 (register R524).
- G2 Not already proved: `colour_J_power` is item 1 on the twisted loop only; the card widens it to both returns (one general statement, two instances), and proves nothing twice. `E_VAR_modeeq` is EQP4's instance of item 2. No statement on file gives item 3 (catalog, section 1).
- G3 General: every n, every mark, every number of registered profiles and marks, every C¹ interaction, every continuous forcing, every finite-energy solution. GENERAL.
- G4 No special place: no point of the circle is singled out; item 3 is the statement that a common turn changes nothing exactly when 𝒟U = 0.
- G5 Not one objection.
- G6 Not weaker: SPEC e2 (iv) as written (J̇ + τ_a + τ_b = 0, J = 0 on w = h_rz, no work at fixed marks) is the EQP4 instance of item 3 and item 4; nothing is dropped.
- G7 Needed: without (iv), SPEC 2.6's "the two reference angles take opposite efforts and do no work" has no carrier.
- G8 Reported: N = 1 (clause (iv) of the one card, with `loop_J_power` replacing a twisted-only statement by its general form), S = 0, W = 0, T = 0.
- G9 Physics proof: this file.
- G10 Reviewed: the check (T2) gets G1 to G9.

---

## 11. Objections, with the place that answers each

1. *"The balance is Noether's theorem, imported."* Unfounded: derived on the Form, with the exact defect (Step 3, section 6).
2. *"The efforts need the physical clamps."* The identities hold with τ defined at fixed full wave; only the physical reading needs EQP5 (section 7).
3. *"The balance is EQP4's alone."* Unfounded: it holds for every interaction unchanged by a common turn (Step 3), and fails by −𝒟U otherwise.
4. *"Finite-energy data are not covered."* Covered through the modal form and the cone (Steps 1, 5).
