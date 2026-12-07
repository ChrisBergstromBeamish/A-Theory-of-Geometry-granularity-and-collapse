# DERIVE-REGISTERED-SECTOR: the forced response of K_E's Form along a registered profile, and the efforts at the held marks (R524, clause (iv) with (i) to (iii))

**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:30 to 21:45 PST (by `date`; FIX-HOLD-P).** THEORY_COMMON read. Checked by CHECK-HOLD-P (`reviews\CHECK-HOLD-P.md`, section 2): every statement agrees, three after correction; none does not agree. Its corrections C524-1 to C524-8 applied in its words, each marked [Fix C524-n] where it places it (C524-7, C524-8 and parts of C524-1, C524-2 in the card); C524-9 is for the controller and is not applied here; its two objections for R524 added to section 11 [Fix §5]. Two narrowings, each said in section 12 with what, where, why and where the mathematics derives it: C524-3 (at one instant the balance holds exactly when 𝒟U = 0 at that state; over every motion exactly when 𝒟U = 0 at every state the motions reach) and C524-4 (item 1 carried for solutions with continuous second partial derivatives and any continuous forcing, and for finite-energy data under a forcing on finitely many harmonics; finite-energy data under a continuous forcing with infinitely many harmonics not yet written). Two widenings: the identity holds at every instant whether or not the marks move (C524-1), for every C¹ mean-zero periodic profile carried by its mark (C524-2). The unreviewed laws and imports the results rest on: EQP2 to EQP4 (UNTRACED), canonical evolution (IMPORT); EQP5 (UNTRACED) for the physical reading of the efforts and, after C524-6, for the no-work clause. Scripts after the fix: `scripts\registered_sector.py` ALL CHECKS PASS, output byte-identical to the stored one; the check's `r524_check.py` ALL CHECKS PASS, byte-identical; the card's statements compiled again (`LEAN\patterns_codex2\fix_hold_p\FixR524.lean`, standard axioms only). The card's gate line: re-gate: GO (CHECK-HOLD-P). `GR\project\tools\check_words.py` after the fix: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and on the card. NEXT: the gate run again on the card; C524-9 with the controller.

**State as first written (HOLD-DERIVE-P), kept as the record: (Sun 6 Dec 2026, written 20:38 to 20:41 PST, by `date`; HOLD-DERIVE-P).** THEORY_COMMON read. GR_PROMPT.md read (no conservation statement of A3, clock rate, gravity or causal boundary is used; the balance below is derived from the Form's wave equation, and A3.4 is not used). DONE: the derivation the pre-proof gate found owed for R524 (`reviews\PRE-PROOF-GATE-W2.md`, row R524: "the derivation T1 that states (iv) (torques at the held marks)"), with (i) to (iii) restated as the forced response they are; exact symbolic checks `scripts\registered_sector.py` (output beside it: ALL CHECKS PASS); the card's (iv) compiled in scratch in its modal and pointwise parts (`LEAN\patterns_codex2\hold_derive_p\RegisteredSector.lean`, `lake env lean`, standard axioms only); the card `proof_cards\R524_registered_sector.md` updated in place. NEXT: the independent check (T2); the gate run again on the card. No register, registry, FROZEN.json or page edited; no `lake build`.

**Read, with the version.** `specs\THEORY_COMMON.md` whole; `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md` whole; `specs\PRE_PROOF_GATE.md`; `specs\THEORY_STEP_BRIEFS.md` T1; the model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. The gate's entry for R524 (`reviews\PRE-PROOF-GATE-W2.json`); the register's row R524. `docs\space-charge-coupling\SPEC.md` lines 1 to 70 (3.1 to 3.13; e2). The appendix `...\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\I-ec.md` lines 56 to 215 (EQ-G2 to EQ-G8; older than the v0.6 axioms: HINT or IMPORT until rebuilt, and rebuilt here). `docs\space-colour\derive\DERIVE-COLOUR-C6.md` Step 2 (iv) and Step 4 (ii) (the reading of a turn; K_E's turn is the translation). Lean (read, not changed), ROOT-L: `Patterns\Analysis\Spectra.lean` lines 540 to 625 (`profile_overlap`, `profile_normalization`, `profiles_orthogonal`); `Patterns\Analysis\Variation.lean` lines 37 to 145 (`Trial`, `Field`, `hasDerivAt_integral_of_continuous`), 598 to 700 (`euler_periodic`, `dx_periodic`, `dt_periodic`, `integral_mul_self_deriv`), 973 to 1100 (`colourJ`, `colour_J_power`), 1161 to 1200 (`receiver_euler`, `ec_receiver_euler`). About 110 KB. Nothing of the first paper is used.

---

## 0. The result in brief

On K_E's Form (an oriented circle θ ∈ ℝ/2πℤ, dμ = dθ/2π, one real value w of zero mean, the action (κ_E/2)∫(w_t² − ν²w_θ²) dt dμ, ν = c_E/R_E, P_E = κ_Ew_t), [Fix C524-4] for every solution of the forced wave equation **κ_E(w_tt − ν²w_θθ) = f** with continuous second partial derivatives (the library's `Field`) and any continuous forcing density of zero mean, and for finite-energy data under a forcing on finitely many harmonics (the modal form):

1. **The reading of K_E's turn changes at the forcing's effort: J̇_{E,θ} = −⟨f, w_θ⟩**, where J_{E,θ} = −⟨P_E, w_θ⟩ is the reading of the translation of the circle, the one turn of K_E's Form (DERIVE-COLOUR-C6 Step 4 (ii)). With no forcing it is constant.
2. **The forced response along a registered profile** (forcing F(t)h_a, h_a = √2 cos n(θ − a), any n ≥ 1, any mark a, F continuous): (i) z = ⟨h_a, w⟩ obeys κ_E(z̈ + ω_n²z) = F, ω_n = nν; the second profile of degree n, √2 sin n(θ − a) (a quarter wavelength from the mark), and every other harmonic are free; (ii) H_E[w] = H_E[h_az] + H_E[w − h_az], with no cross term; (iii) z, and so C, U and F_z, do not depend on w − h_az. And J̇_{E,θ} = −F z_a, with **z_a = ⟨∂_ah_a, w⟩ = ⟨h_a, w_θ⟩ = n z₂**, z₂ the amount on the second profile.
3. **(iv) The efforts at the held marks, for every interaction.** Let the forcing come from an interaction U(z₁, …, z_N; a₁, …, a_N, b₁, …, b_M), any C¹ function of the amounts z_i = ⟨h_i, w⟩ on [Fix C524-2] N profiles h_i(θ − a_i), each a C¹ mean-zero periodic profile carried by its mark (EQP3's √2 cos n_i(θ − a_i) among them) and of M further marks b_j that enter it only explicitly, so f = −Σ_i(∂U/∂z_i)h_i. Define the effort each mark takes as minus the derivative of U in that mark at fixed full wave: τ_{a_i} = −(∂_{a_i}U + ∂_{z_i}U · z_{i,a}), τ_{b_j} = −∂_{b_j}U. [Fix C524-1] Then, at every instant, whether or not the marks move,

   **J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −𝒟U,**  𝒟U = Σ_i ∂_{a_i}U + Σ_j ∂_{b_j}U (explicit derivatives) = d/dc U[w(· − c); a + c, b + c] at c = 0

   (the rate of the reading involves no mark velocity). With the marks held (EQP5), the efforts do no work.

   [Fix C524-3] So, at each instant, the reading of the turn balances the marks' efforts exactly when 𝒟U = 0 at that instant's state; it balances them at every instant of every motion exactly when 𝒟U = 0 at every state the motions reach, which, where the amounts take every value, is the same as U unchanged by every common turn of the wave and of every mark. EQP4's interaction U = G cos n(a − b) sin(ηz), G = g q q_s λ, is so unchanged (a common turn keeps z and a − b): **J̇_{E,θ} + τ_a + τ_b = 0**, with I-ec's printed forms τ_a = −G(C_aS + CS′z_a), τ_b = −GC_bS, J̇_{E,θ} = GCS′z_a recovered exactly. Held marks take efforts that do no work (ȧ = ḃ = 0).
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
| The marks held: ȧ_i = ḃ_j = 0 | item 3 | [Fix C524-6] hypothesis of the no-work clause only; its physical standing is EQP5 (UNTRACED: "Fixed q_s, a, b, imposed λ(t), external controller and fixed clamps", I-ec line 804) |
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

The class: every n ≥ 1, every mark, every number N of [Fix C524-2] profiles h_i(θ − a_i), each a C¹ mean-zero periodic profile carried by its mark (EQP3's √2 cos n_i(θ − a_i) among them), every number M of further marks, every C¹ interaction of them; [Fix C524-4] for every solution with continuous second partial derivatives (the library's `Field`) and any continuous forcing density of zero mean, and for finite-energy data under a forcing on finitely many harmonics (the modal form). No number is fixed (G3); no place on the circle is singled out (G4: a common turn of the circle changes nothing, which is item 3's content).

---

## 4. The derivation

### Step 1. Item 1: the turn's reading under any forcing (general)

For a solution with continuous second partial derivatives: J̇ = −κ_E⟨w_tt, w_θ⟩ − κ_E⟨w_t, w_θt⟩. With κ_Ew_tt = κ_Eν²w_θθ + f: J̇ = −κ_Eν²⟨w_θθ, w_θ⟩ − ⟨f, w_θ⟩ − κ_E⟨w_t, ∂_θw_t⟩. On the circle ⟨w_θθ, w_θ⟩ = (1/2π)[w_θ²/2]₀^{2π} = 0 and ⟨w_t, ∂_θw_t⟩ = (1/2π)[w_t²/2]₀^{2π} = 0 (periodicity). So **J̇_{E,θ} = −⟨f, w_θ⟩**. On the harmonics the same identity is algebra: each pair obeys κ_E(ẍ_k + ω_k²x_k) = f_k^c, κ_E(ÿ_k + ω_k²y_k) = f_k^s (the projections of f), and d/dt[κ_E k(x_kẏ_k − y_kẋ_k)] = k(x_kf_k^s − y_kf_k^c); summed over k this is −⟨f, w_θ⟩ (script check 3). For f = 0 each pair's reading is constant; for a forcing on finitely many harmonics and data of finite energy, J_{E,θ} is the finitely many forced pairs' readings plus a sum of constants (absolutely summable by Step 5 [Fix C524-5]), so the identity holds on every finite-energy solution. DERIVED.

The proof is `colour_J_power`'s (Variation.lean:1050, the twisted loop, return −1) with the periodic return in place of the twisted one: the two boundary terms vanish on both, because w_θ² and w_t² are periodic in either case.

### Step 2. Items 2 (i) to (iii): the forced response along h_a

With f = F(t)h_a: projecting the equation on the harmonics (script check 2), the pair of degree n obeys κ_E(ẍ_n + ω_n²x_n) = F cos na, κ_E(ÿ_n + ω_n²y_n) = F sin na, and every other pair is free. Rotating the pair by the mark, z = x_n cos na + y_n sin na = ⟨h_a, w⟩ and z₂ = −x_n sin na + y_n cos na = ⟨√2 sin n(θ − a), w⟩: **κ_E(z̈ + ω_n²z) = F** and **κ_E(z̈₂ + ω_n²z₂) = 0**. (ii) H_E[w] = H_E[h_az] + H_E[w − h_az]: with r = w − h_az, the kinetic cross term is κ_Eż⟨h_a, r_t⟩ = κ_Eż (d/dt)⟨h_a, r⟩ = 0, because h_a has zero overlap with the rest at every time (`profile_overlap`, `profiles_orthogonal`); the gradient cross term is κ_Eν²z⟨h_a′, r_θ⟩ = −κ_Eν²z⟨h_a″, r⟩ = κ_Eν²n²z⟨h_a, r⟩ = 0, after a periodic integration by parts and −h_a″ = n²h_a (script check 2 (ii)). (iii) ⟨h_a, w − h_az⟩ = 0, so z depends on w only through its own amount, and C, U, F_z are functions of z and the controls. These are SPEC e2 (i) to (iii) as the card already holds them (freezable now). DERIVED.

The turn's reading of the forced pair, in the rotated amounts, is κ_En(zż₂ − z₂ż) (x ẏ − y ẋ is unchanged by a rotation of the pair), and by Step 1 **J̇_{E,θ} = −F⟨h_a, w_θ⟩ = −F z_a**, where z_a = ⟨∂_ah_a, w⟩ = ⟨h_a, w_θ⟩ (∂_ah_a = −∂_θh_a and a periodic integration by parts) = **n z₂** (script check 3; Lean scratch `forced_pair_turn_rate`). So the forced pair's reading changes only through the amount on the second profile, which moves freely: if it starts empty and at rest, it stays empty, and the reading of the registered sector stays zero.

### Step 3. Item 3: the efforts at the held marks (every interaction)

Let U = U(z₁, …, z_N; a₁, …, a_N, b₁, …, b_M), C¹, with z_i = ⟨h_i, w⟩ on [Fix C524-2] N profiles h_i(θ − a_i), each a C¹ mean-zero periodic profile carried by its mark (EQP3's √2 cos n_i(θ − a_i) among them). Its variation in w is δU = Σ_i ∂_{z_i}U ⟨h_i, δw⟩, so the forcing is f = −Σ_i ∂_{z_i}U h_i, and by Step 1 and Step 2's z_{i,a} = ⟨h_i, w_θ⟩:

  J̇_{E,θ} = −⟨f, w_θ⟩ = Σ_i ∂_{z_i}U · z_{i,a}.

The derivative of U in a mark at fixed full wave takes both the explicit dependence and the dependence through z_i (∂z_i/∂a_i = z_{i,a}): τ_{a_i} = −(∂_{a_i}U + ∂_{z_i}U z_{i,a}), τ_{b_j} = −∂_{b_j}U. Adding, [Fix C524-1] at every instant, whether or not the marks move:

  **J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −(Σ_i ∂_{a_i}U + Σ_j ∂_{b_j}U) = −𝒟U**

(the rate of the reading involves no mark velocity). With the marks held (EQP5), the efforts do no work.

And 𝒟U is the derivative of U under a common turn c of the wave and every mark: the turn keeps every z_i (⟨√2 cos n_i(θ − a_i − c), w(θ − c)⟩ = z_i, script check 4c), so only the explicit dependence moves. DERIVED for every interaction (script checks 4b, 4c; Lean scratch `efforts_balance_general`).

**EQP4.** U = G cos n(a − b) sin(ηz) depends on the marks explicitly only through a − b, so 𝒟U = 0 and **J̇_{E,θ} + τ_a + τ_b = 0**. In I-ec's notation, C = cos n(a − b), C_a = −n sin n(a − b) = −C_b, S = sin ηz, S′ = η cos ηz: τ_a = −G(C_aS + CS′z_a), τ_b = −GC_bS, J̇_{E,θ} = GCS′z_a, each recovered exactly (script check 4a; Lean scratch `eqp4_efforts_balance`, `eqp4_tau_a_is_derivative`, the latter checking τ_a as the derivative at fixed full wave). With the marks held, the efforts' power −τ_aȧ − τ_bḃ is zero: they do no work, so the energy statement of e1 (iii) is untouched.

**The family.** For every member U = J_QΩ(z, λ) whose dependence on the marks, apart from that through z, is through a − b (EQP4's Ω_E among them), the balance holds; for a member with an explicit dependence on one mark alone, the balance fails by exactly −𝒟U. [Fix C524-3] So, at each instant, the reading of the turn balances the marks' efforts exactly when 𝒟U = 0 at that instant's state; it balances them at every instant of every motion exactly when 𝒟U = 0 at every state the motions reach, which, where the amounts take every value, is the same as U unchanged by every common turn of the wave and of every mark. That is the strongest statement the mathematics gives, and it is not narrowed.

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

Nothing in items 1 to 5 stops: each is proved for every member of its class. [Fix C524-4] Not yet written: item 1 for finite-energy data under a continuous forcing with infinitely many harmonics (the exchange of the time derivative and the modal sum; the modal series converges absolutely by Cauchy–Schwarz). What stays open is stated, not closed: what holds the marks (I-ec's "clamps", EQP5) is UNTRACED: the identities hold with τ defined as the mark derivatives at fixed full wave, and whether a physical holder takes them is not on file. Nothing is offered to close it.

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
5. [Fix §5] *"The balance needs the marks held still."* It holds at every instant with moving marks; holding enters only the no-work clause (CHECK-HOLD-P 2.2, script 4c; C524-1).
6. [Fix §5] *"The balance is a property of the cosine profiles."* It holds for every profile carried by its mark (CHECK-HOLD-P script 4b; C524-2).

---

## 12. Corrections applied

FIX-HOLD-P, Sunday 6 December 2026, from 21:30 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-P.md`, its corrections C524-1 to C524-9 (its 2.10), its two narrowings for R524 (its section 6: C524-3, C524-4), its unfounded objections for R524 (its section 5, "added by this check to each derivation's section 11") and its re-gate (its 2.11 and 8). The check finds no statement that does not agree. Each change stands where the check places it, in the check's words, marked [Fix C524-n]; the two objections are marked [Fix §5]. "Script n" below is a line of the check's script `TR\reviews\CHECK-HOLD-P_work\r524_check.py`. Copies before the fix, beside each file: `DERIVE-REGISTERED-SECTOR.before_fix.md` (sha256 `0ae22982…035e`), `TR\proof_cards\R524_registered_sector.before_fix.md` (`72638066…53fa`); the card after the fix: `2bfe92c3…78dc`. Two narrowings (C524-3, C524-4); four widenings (C524-1, C524-2, C524-7, C524-8 in the card); the rest correct without weakening.

- **[Fix C524-1] (a widening)** §0 item 3: "Then, with every mark held," replaced by the check's words, the displayed identity kept, and the check's "(the rate of the reading involves no mark velocity). With the marks held (EQP5), the efforts do no work." set after the display. §4 Step 3: the same words around the same display ("Adding, at every instant, whether or not the marks move:"; the parenthesis and the no-work sentence after it). The card: its inputs (the line on the marks) and (iv-3). Carried by: script 4c (marks moving in time, exact).
- **[Fix C524-2] (a widening)** §0 item 3 (the old words stood as the check quotes them), §3 the class ("every number N of registered profiles of any degrees"), §4 Step 3 (after "with z_i = ⟨h_i, w⟩", where no class was named), and the card's inputs for (iv-2), (iv-3): the check's new words. Carried by: script 4 [profiles of any shape] (exact); ∂_a h(θ − a) = −h′(θ − a).
- **[Fix C524-3] (narrowing 1)** §0 item 3: the old sentence replaced by the check's. §4 Step 3, "The family": the check's sentence added after "the balance fails by exactly −𝒟U" (the old sentence did not stand there in the check's words). The card's "What it shows": the card has no such line, and no sentence of the card states the balance's condition; nothing is changed there.
- **[Fix C524-4] (narrowing 2)** §0: the old words stand in §0's opening sentence, which gives item 1 its class (and items 2 and 3 theirs, which use Step 1; items 4 and 5 state their own class inside them); replaced there by the check's new words, the forced wave equation kept where the check's "…" stands. §3 the class: "every continuous forcing density, every finite-energy solution" replaced by the check's new words. §7: the check's sentence "Not yet written: …" added after "Nothing in items 1 to 5 stops: each is proved for every member of its class."
- **[Fix C524-5]** §4 Step 1: "(absolutely summable by Step 5)".
- **[Fix C524-6]** §2, the premise table, row "The marks held": the label in the check's words.
- **[Fix C524-7] (a widening, in the card)** The card's (iv-1): `loop_J_power` with σ² = 1, in the checker's compiled text (`LEAN\patterns_codex2\check_hold_p\CheckR524.lean`); pseudo code step 7: the old words replaced by the check's; the rest of the step after them kept. Carried by: `loop_J_power` (compiled with proof); script 8 (the boundary terms over one loop are (σ² − 1)(w_t(0)² + w_θ(0)²)/2).
- **[Fix C524-8]** The card's pseudo code step 4: the check's words; "w_perp obeys the free equation" kept after them.
- **C524-9, not applied here** (the check: "For the controller"). The files it names (`docs\space-colour\SPEC.md`, `docs\space-colour\derive\DERIVE-COLOUR-C6.md`, `docs\space-colour\parts\p01_top.html`, `p05_s3.html`, `p06_s4.html`) are outside the files this fix may change.
- **[Fix §5]** §11: objections 5 and 6, in the words of the check's section 5 ("2.2" and "script 4b" there written "CHECK-HOLD-P 2.2" and "CHECK-HOLD-P script 4b", since they name the check's section and script).
- The card's gate line: "re-gate: GO (CHECK-HOLD-P)", with C524-1, C524-2, C524-7, C524-8 in the card.

**Physics item 9, in so many words: what was narrowed, where, why, and where the mathematics derives it.** The premise of general relativity a narrower wording would assume: none (the check, 2.6: no premise of general relativity is touched).
1. **C524-3.** What: "the reading of the turn balances the marks' efforts exactly when the interaction is unchanged by a common turn of the wave and of every mark" now reads, at one instant, "exactly when 𝒟U = 0 at that instant's state", and over every motion "exactly when 𝒟U = 0 at every state the motions reach", which is U unchanged by every common turn where the amounts take every value. Where: §0 item 3; §4 Step 3, "The family". Why: at one instant U unchanged by every common turn is sufficient for the balance, not necessary (the check, 2.4). Derived: the identity J̇_{E,θ} + Σ_i τ_{a_i} + Σ_j τ_{b_j} = −𝒟U (Step 3; script 4, U kept and U not kept; script 4c). Not narrowed: the identity itself, and EQP4's zero.
2. **C524-4.** What: item 1's class, from "every continuous forcing density, every finite-energy solution" to the two classes Step 1 carries: every solution with continuous second partial derivatives (the library's `Field`) and any continuous forcing density of zero mean, and finite-energy data under a forcing on finitely many harmonics (the modal form). The third class, finite-energy data under a continuous forcing with infinitely many harmonics, is stated as not yet written, with its route (the exchange of the time derivative and the modal sum; the modal series converges absolutely by Cauchy–Schwarz). Where: §0's opening sentence, §3, §7. Why: Step 1 carries the two classes named, not the third (the check, 2.4). Derived: Step 1, pointwise on `Field` (`loop_J_power`) and by the modal algebra (scripts 1 and 2, on the periodic and the twisted loop). Items 2 and 3 are not narrowed in what they held before: item 2's forcing F(t)h_a and item 3's forcing on EQP3's cosine profiles lie on finitely many harmonics, so the modal form covers their finite-energy data as before.

**Left as written** (a sentence that states a corrected result at a place the check does not name; listed, not changed):
- C524-1: the title and the headings of §0 item 3 and §4 Step 3 ("the efforts at the held marks"); §8 item 3 ("scratch: the one-mark case"); the card's Anchor ("the held marks are hypotheses"). §0 item 3's "Held marks take efforts that do no work (ȧ = ḃ = 0)" and Step 3's EQP4 sentence on no work at held marks agree with the new words and stand.
- C524-2: Step 3's "the turn keeps every z_i (⟨√2 cos n_i(θ − a_i − c), w(θ − c)⟩ = z_i, script check 4c)", written for the cosine profiles; §8 item 2; the card's (iv-2) "(= n z_2, z_2 the amount on sqrt2 sin n(theta - a))", which holds for the cosine profiles; §9 ("three registered profiles"); §10 G3 ("every number of registered profiles").
- C524-3: §6 ("the balance against the marks' efforts holds exactly when the interaction is unchanged by a common turn of the wave and every mark, with the exact defect −𝒟U otherwise"); §11 objection 3 ("it holds for every interaction unchanged by a common turn (Step 3), and fails by −𝒟U otherwise"); Step 3's "That is the strongest statement the mathematics gives, and it is not narrowed."
- C524-4: Step 1's last sentence before "DERIVED" ("so the identity holds on every finite-energy solution"); §8's gap line ("the extension of item 1 from `Field` to every finite-energy datum is by the modal form (6)"); §10 G3 ("every continuous forcing, every finite-energy solution. GENERAL."); §11 objection 4 ("Covered through the modal form and the cone"); the card's inputs ("finite-energy data through the modal form") and its Mathlib line ("finite-energy data through (iv-6)").
- C524-6: §0's closing paragraph ("EQP5 (UNTRACED) for reading τ as what holds the marks"); §2's law list row EQP5 ("only the physical reading of τ; no identity here rests on it") and the line "EQP5 for the reading of τ only". After C524-1 and C524-6, EQP5 also stands under the no-work clause (the check's preamble: "EQP5 (UNTRACED) for the physical reading of the efforts and, after correction C524-6, for the no-work clause").
- C524-7: §8 item 1 ("Proof: `colour_J_power`'s, with `dx_periodic`, `dt_periodic` in place of `dx_twisted`, `dt_twisted`"); the card's step 7 after the replaced words ("each boundary term zero by periodicity").
- C524-8: the card's Mathlib line ("integration by parts on a period inside euler_periodic").
- Out of date, not named: §9, which describes the script as first run (this section gives the run after the fix).

**Candidates for the next check** (a change that seems to follow from a correction; none applied):
1. From C524-4: the places listed under it above, which still name every finite-energy solution.
2. From C524-3: §6, objection 3, and Step 3's "it is not narrowed".
3. From C524-6 with C524-1: EQP5 in §0's closing paragraph, the law list and the "Unreviewed laws" line, for the no-work clause.
4. From C524-1: "held marks" in the title and the two headings.
5. From C524-7: §8 item 1's proof and the card step 7's "zero by periodicity" (σ² = 1 closes them).
6. From C524-2: Step 3's turn of z_i written on the cosine; §8 item 2; the card's (iv-2) "= n z_2" (for the cosine profiles only).

**Not corrections, not carried in:** the check's 2.9 (what is not yet understood, confirmed; item 2 there is C524-4's sentence in §7) and its catalog lines; its section 7 (for the author: none); C524-9 (above).

**The scripts, re-run.** `python -I -B -X utf8 scripts\registered_sector.py` (21:35 to 21:36 PST): exit 0, ALL CHECKS PASS, its output byte-identical to the stored `scripts\registered_sector_output.txt` (sha256 `9755e01b…9a56`; script `3df47feb…4f82`, unchanged; a copy of this run's output in `TR\reviews\FIX-HOLD-P_work\registered_sector_rerun_output.txt`). No line was added to it: the widenings and narrowings above are carried by lines of the check's script (4, 4c, 1, 2, 8) and by `loop_J_power`. The check's `r524_check.py`, run again (21:36 to 21:39 PST): exit 0, ALL CHECKS PASS, its output byte-identical to `r524_check_output.txt` (`160ffbb0…1afa`), stored as `TR\reviews\FIX-HOLD-P_work\r524_check_rerun_output.txt`. The card's statements compiled again (21:31 PST): `LEAN\patterns_codex2\fix_hold_p\FixR524.lean` (the checker's file, only its namespace and its header comment changed), `lake env lean` from `LEAN\patterns`: `loop_J_power` (with its two instances), `one_profile_reading_zero`, `registered_effort_identity`, `efforts_balance_general`, each on `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`; no warning (output `FixR524_compile_output.txt` beside it). `GR\project\tools\check_words.py` after the fixes: see the state line.
