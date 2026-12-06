**Draft of the general batch 4 by a Claude agent in Codex's place (DRAFT-BATCH-4-CLAUDE; the author's word of 28 November 2026, msg_776, for Codex out of usage).** This edition carries the corrections of CHECK-DRAFT-GENERAL-BATCH-4 (D1 to D16), applied by FIX-DRAFTS-7. All seven cards are drafted, Lean first, in one file. 52 theorem declarations, every one **PROVED**; the file has no `sorry`. **GAPs: 2**, both the specification's own "GAP for T1" (c4 (iii), c6 (v): completeness of the modes on the energy domain), written as comments at their places, because the energy domain is T1's to fix and Mathlib at this version has no H¹ on an interval or a circle; of each GAP, the L² completeness of the modes is pure mathematics that does not wait on T1 (OG3), and only the energy domain, with the form's closedness and eigenmode relation on it, is T1's. The step the card names (the line chart's one-to-one property off the poles, granularity c1 (ii)) is proved (`lineChart_injective`). Drafted ahead of their freezes, against the specifications' text as it stands: `object-geometry` c3 (after c2), `object-granularity` c1 (i) (after T1's chart), `space-charge-coupling` e1 (after T1). **STOPs: 0.** One statement of a specification is false as written for the whole family and is replaced by its proved true form (space-charge-coupling 3.7's joint reversal, below; its family form `joint_reversal_family_iff`, the false case `joint_reversal_fails_in_family`). `#print axioms`: every theorem on `propext`, `Classical.choice`, `Quot.sound` only. This edition was checked with `lake -d LEAN\patterns env lean fix_drafts_7/GeneralBatch4.lean`, run from `LEAN\patterns_codex2\` (c1's test imports `CollapseFromObservation.TotalsKept`, which is built in `patterns` only, as in the first batch's check); the run (Sunday 6 December 2026, 00:31:47 to 00:31:57 PST, by `date`) exits 0 with no error and no warning, and its whole output is the 52 axiom lines under "Lean output", where the first draft's run follows, labelled. No `lake build`. The first draft's working copy is `LEAN\patterns_codex2\batch4_claude\GeneralBatch4.lean` (not changed); this edition's compiled copy is `LEAN\patterns_codex2\fix_drafts_7\GeneralBatch4.lean`, byte-identical to the file below.

G8 for the file. The checked draft (D16): N = 7 cards (`object-geometry` 4, `object-granularity` 2, e1 1) carried by 17 general theorems; 1 general corollary; 8 substitutions; 2 tests the specifications name; 9 private steps; 5 lemmas on the two members; S = 0, W = 0, T = 1. This edition adds 9 declarations (D6 to D14): 5 general theorems (`circle_form_pairing`, `lineChart_injective`, `uniform_turning_receiver_rates`, `joint_reversal_family_iff`, `joint_reversal_fails_in_family`), 3 substitutions (`canonical_form_exterior_derivative_R2` and `granularity_two_form_on_leaf_R2`, the drafted forms kept as instances of the general statements; `receiver_power_full`) and 1 private step (`dz_even_iff_odd`). So: N = 7 cards carried by 22 general theorems; 1 general corollary; 11 substitutions; 2 tests the specifications name; 10 private steps; 5 lemmas on the two members (`ΩE_contDiff`, `Ω2_contDiff`, `dz_ΩE`, `dl_ΩE`, `dz_Ω2`, general in c and η); S = 0, W = 0, T = 1 (the toy below, marked as gate point 5a asks, not load bearing, listed for the author).

### Theorems and premises

Every row is **PROVED** unless it says otherwise. Physical premises enter as named hypotheses; none is used inside a proof of mathematics except where the row says so.

| Card (specification point) | Theorems | Premises and labels |
|---|---|---|
| object-geometry **c1** `modal_totals_kept` (2.6; G-e (i), (ii); FE-1; `clock_change_canonical`) | `ObjectGeometry.modal_totals_kept` (general: every index type, every reading q, every factor c; (i) summability and sum kept, (ii) the factor, (iii) every `HasSum`, (iv) every finite set). Instances: `phase_evolution_keeps_summable_totals` (the name FE-1 cites, c1 (i)); `clock_change_canonical` (the name the card gives c1 (ii): E′ = fE, every action-type reading unchanged); `clock_change_canonical_batch2` (the first batches' `InternalModes.clock_change_canonical`, COLOUR c5, the statement as fixed by FIX-DRAFTS-5, each series clause on its own sum, with its `readings` copied, proved by calls of c1: not one line, eight, because the finite clause needs c1 (iv) three times and the series clauses c1 (iii) three times); `weightedTotal_phaseMap_instance` (the card's test, J = Fin n, returns `TotalsKept.weightedTotal_phaseMap`). | DERIVED (mathematics). Physical use only: free evolution b′ⱼ = bⱼe^{iθⱼ} (GEO-X-20, on the Form, UNTRACED); the clock change b′ = b, q = ω, c = f (A3.2 DEFINITION; dτ_a = f dT is DT-5, a3, UNTRACED until a3). The library reads `phaseMap` as the collapse's coefficient-phase form (COLLAPSE-FORM; `AlwaysCollapse`: "MS A3's form, UNTRACED as a general law") and `weightedTotal` as ATTR-READ (UNTRACED); the identity holds for every θ and every q, so it covers that reading and free evolution alike; no ROLLS-OCCUR premise, universal or at an input, is used. The card's countable index is not needed: the theorem holds for every index type (stronger). |
| object-geometry **c3** `modal_energy_sum` (2.6; G-c) | `form_modal_sum` (the card's step 2, 𝔮(φ) = Σλⱼxⱼ² on the form domain: Bessel's inequality for the form, then lower semicontinuity along the truncations); `modal_energy_sum` ((i) E = ΣEⱼ, Eⱼ = (K/2)(ẋⱼ² + ωⱼ²xⱼ²), ωⱼ = d√λⱼ/r; (ii) where every ωⱼ > 0 and K ≥ 0: \|bⱼ\|² = Eⱼ/ωⱼ, E = Σωⱼ\|bⱼ\|², and Q = Σ\|bⱼ\|² summable wherever the frequencies have a positive lower bound). | The fields of the general Form as c3 needs them, hypotheses labelled "c2, to freeze" (DEFINITION to write (c2); each instance's Form UNTRACED): a Hilbert basis of modes (any index), λⱼ ≥ 0, the domain D of a symmetric nonnegative bilinear form, lower semicontinuous on D (every closed form is; this is closability, weaker than closedness, so the statement covers c2's class and more), each mode an eigenmode of the form (`heig`). The energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) is read as c2's energy field (OG1). Finite sum or summable, both covered (GRN-U, K-X.13 NOT FIXED). A Hilbert basis makes H complete; nothing else about H is used. |
| object-geometry **c4** `fixed_end_interval_general` (G-f; `space-flavour` c1) | (i) `fixed_end_interval_spectrum`: for every real inner-product V, L > 0, λ: a nonzero solution of L²u″ = −λu with u(0) = u(L) = 0 has λ = (nπ)², u = sin(nπξ/L)·c; conversely every n ≥ 1 and c give one. Calls `Pilot.Closed.dirichlet_spectrum_interval_goal_closed` on every component. (ii) `fixed_end_interval_fields`: the modes √2 sin(nπξ/L) ⊗ a orthonormal (δₙₘ⟨a, b⟩), the Dirichlet form pairs them among themselves to (nπ)²δₙₘ⟨a, b⟩, ω_n = v√λ_n/L = nπv/L, and the separated wave solves ü = v²u_ξξ (by `Spectra.sine_orthogonality`, beside `flavour_modes_orthonormal`, the first clause at V = ℝ); `degree_one_least_energy` (G-d at degree one, general; a corollary of `modal_minimum`, general, no number); `interval_least_energy` (its instance, w = ω₁ = πv/L). (iii) **GAP** for T1 (comment in the file). | Mathematics. K_Q's P1 to P4, K_F's F P1 to P3 (UNTRACED) select the carrier and are not used in the proofs. "A member of c2's class" is not stated as a Lean membership (c2 not frozen): (ii) proves every field that does not depend on (iii): orthonormality, the form's pairing of the modes, the frequencies, the separated wave; membership in c2's class needs (iii) and T1's domain. That each mode is an eigenmode against every datum of the energy domain, c3's `heig`, waits on T1 and (iii). |
| object-geometry **c6** `circle_modes_general` (G-f′) | (i) `circle_modes_general_spectrum` (every complete real inner-product V; spectrum n² per component, by `periodic_spectrum` on every component; the converse; the solution formula). (ii) `circle_profiles_any_phase` (at every phase θ₀: cos and sin profiles ⊗ values orthonormal, every cosine orthogonal to every sine, both of zero mean; its cosine clause at V = ℝ is `Spectra.profile_overlap` at a = b = θ₀, cited; at θ₀ = 0, V = ℝ it returns `profiles_orthogonal`), `circle_profile_zeros` (zeros exactly at θ₀ + (2j + 1)π/(2n), j ∈ ℤ; in one turn exactly j = 0, …, 2n − 1), with `integral_shift_two_pi`, `periodic_cos_nat`, `periodic_sin_nat`. (iii) `circle_least_energy` (instance of `degree_one_least_energy`, w = ν√F); `circle_form_pairing` (the form's pairing of the modes: at every phase the turn derivatives of the sine profiles and of the cosine profiles pair to n²δₙₘ⟨v, w⟩, so (iii) carries the fields c4 (ii) carries). (iv) `circle_scaling` (the wave's energy, every modal energy and every modal action times d²; every positive action is attained by one mode, so the positive actions are (0, ∞), their infimum is 0, none is least). (v) **GAP** for T1 (comment in the file; the C¹, V = ℝ case is on file as `inertia_modal_identification_goal_closed`). | Mathematics. IP1, IP2, IP4 (K_I), GP2 to GP4 (K_G), the K_E Form (UNTRACED) select the carrier; not used in the proofs. κ > 0, ω_j > 0 enter (iv)'s existence clause; F > 0, ν > 0 enter (iii). |
| object-granularity **c1** `granularity_two_form_period` (2.3; 3.3 (i); PR6 G2; GRN-41, GRN-44) | (ii), frozen: `granularity_two_form_period` (for every complex inner-product space E, every real Q, every orthonormal pair: the chart U(θ, φ) = cos(θ/2)u₀ + e^{iφ}sin(θ/2)v₀ takes unit values, has the stated ∂_θU, ∂_φU, the component 2Q Im[(∂_θU)†∂_φU] = (Q/2) sin θ, the period ∫₀^{2π}∫₀^π = 2πQ by a call of `sphere_period`, and covers the line: every unit vector of span{u₀, v₀} is e^{iχ}U(θ, φ), θ ∈ [0, π]); `lineChart_injective` (the chart is one-to-one off the poles, up to the phase: U(θ, φ) = e^{iχ}U(θ′, φ′) with θ, θ′ ∈ (0, π) gives θ = θ′, e^{iφ} = e^{iφ′}, e^{iχ} = 1); `every_line_has_a_chart` (every complex plane W ⊆ E has an orthonormal pair spanning it, so every projective line is covered). No unitary is needed (the card's step 3): the pair is arbitrary. (i), not yet frozen (T1 fixes the chart form): `granularity_two_form_on_leaf` (at every point of every chart u : F → E of unit vectors, F any real normed space of coordinates, that is C² at the point and of unit norm near it, and every phase C² at the point, on the leaf b = √Q e^{−iχ}u, −dΘ has the components 2Q Im[(∂_A u)†∂_B u], whatever the phase: −dΘ descends to 𝖦_Q), by `canonical_form_exterior_derivative` (−(∂_AΘ_B − ∂_BΘ_A) = 2 Im⟨∂_A b, ∂_B b⟩ for every b C² at the point, coordinates of any dimension), `two_form_descends` and `lift_derivative`; the drafted forms (maps from ℝ × ℝ, C² on all of ℝ × ℝ) are kept as their instances `canonical_form_exterior_derivative_R2` and `granularity_two_form_on_leaf_R2`. | DERIVED (mathematics). The leaf and Θ = −Im(b†db) are GRN-41's (DERIVED in G1); the whole leaves Q = ns are the axiom's (C-LIFT, AXIOM) and are not used. The integral over the line is taken in the chart that covers it, as the card's pseudo code does (Mathlib has no integral of a two-form over a manifold); the chart is one-to-one off the poles (`lineChart_injective`) and covers the line, so the chart integral is the integral over the line. (i) holds at every point of every chart that is C² there, so T1's chart is an instance; it is flagged for the freeze. |
| object-granularity **c2** `admitted_readings_differ_by_unit` (2.2; 3.2 (ii); PR6 G2) | `admitted_readings_differ_by_unit` (s ≤ \|J′ − J\| for J ≠ J′; s ≤ J and s ≤ J′ when positive); `return_routes_test` (c2's test: `trip_least`'s return routes carry TRIP-PHASE at J = s and J′ = 2s, the wave exists, and the two admitted readings differ by exactly s, for every s > 0; the admission is in the statement, and its last two clauses alone are arithmetic only). | TRIP-PHASE, ROUTE-TURN, EXIST-READING: AXIOM (msg_1047, the standing-wave axiom; the module the draft compiles against (`patterns`, 2 December, 19:21) labels TRIP-PHASE AXIOM (the standing-wave axiom, msg_1047); the copy in `patterns_codex2` (30 November) still says UNTRACED); ANCHOR-EXT: OBSERVED, provisional; `s = ħ` on every space is AXIOM with AN-1 (SPEC 3.2 (iii)); CAL OBSERVED, used as the anchor; here s stays free. DERIVED from these. |
| space-charge-coupling **e1** `uniform_turning_receiver` (3.3, 3.5 to 3.9) | `uniform_turning_receiver` (along every solution defined at every t ∈ ℝ (a solution on an interval only, possible for a member whose ∂_zΩ grows faster than linearly, is not covered), every finite set of modes, every C¹ Ω(z, λ), every C¹ setting: (i) each J_m, J_Q, H_m kept, and (X_m, P_m)(t) is the free solution of its own data turned by Φ(t) = ∫₀ᵗΩ, at every J_Q, zero included; (ii) ∂_zU = J_Q∂_zΩ and Ḣ_E = F_zż; (iii) d/dt(ΣH_m + H_E + U) = J_Q∂_λΩλ̇ and the work over [0, T] is H(T) − H(0); (iv) along the solution J_Q = 0 gives U ≡ 0, F_z ≡ 0). `uniform_turning_receiver_rates` (the rate clauses (i) to (iii) at one time, for μ_m ≠ 0, κ ≠ 0, every ω_{Q,m}, every ω, every differentiable Ω and every differentiable setting: ω_{Q,m} > 0 serves only the turning clause and a continuous λ̇ only the work integral). `uniform_turning_receiver_readings` ((ii) at a fixed state; (iv) at J = 0, for every setting map ε ↦ λ(ε), differentiable or not; (v) zero centre derivative in every normed space, a call of `receiver_centre_fixed_controls`; (vi) F_z(J) = J·F_z(1), F_z(−J) = −F_z(J), the split over shares; (vi′) the corrected joint reversal; (vii) U depends on the modes only through ΣJ_m). The corrected 3.7 for the family: `joint_reversal_family_iff` (the joint reversal holds at every (J, z, λ) exactly on the members with Ω(·, λ) − Ω(0, λ) odd in z) and `joint_reversal_fails_in_family` (the family has a member and a point at which it fails). Lemmas: `free_solution`, `hasDerivAt_along`, `mode_turning` (uniqueness of the free solution by `harmonic_classification`), `dz_eq`, `dl_eq`, `dz_even_iff_odd`, `ΩE_contDiff`, `Ω2_contDiff`, `dz_ΩE`, `dl_ΩE`, `dz_Ω2`. Instances (the card's tests): `receiver_power_instance` (Ω = Ω_E, one mode: `receiver_power`'s four conclusions, word for word, on e1's In, narrower than `receiver_power`'s own hypotheses), `receiver_power_full` (the same at `receiver_power`'s own strength, its hypotheses and its four conclusions word for word, from `uniform_turning_receiver_rates`), `eqp4_member` (the up file's `interaction`, `force`, `neutral`, `force_split`'s fourth and fifth clauses (the split over shares and each share's force), `no_centre_force`, and `signs`' interaction and force clauses). The card's test `two_members_test` (computed from `dz_ΩE` and `dz_Ω2`; it does not call the readings: equal initial slope; F_z(π/(3η))/F_z(0) = +1/2 for Ω_E and −1/2 for ½cλ sin 2ηz, at every J, cλ, η ≠ 0). Toy: `joint_reversal_toy`. | The family's form U = J_QΩ(z, λ) with no centre argument (EQP3, EQP4 UNTRACED, selected, no selector; EQP4 one member); the electric Form H_m (`space-charge` 3.1, UNTRACED); H_E (EQP2, UNTRACED); Hamilton's equations as the evolution (canonical evolution, IMPORT); J_m = det(X_m, P_m) and q = κ_QJ_Q (DEFINITION, DEF Q-1); F_z the canonical force on z (IMPORT), never F1's force on a centre. The reading of ΣH_m + H_E + U as the amount of energy, each entry added in once, is A3.1 (AXIOM); the derivation uses Hamilton's equations only (IMPORT). λ identified with an external setting (UNTRACED, made by no document; SPEC 3.8). The card's ω > 0 is not used and is dropped (stronger). |

### GAPs, the step named, STOPs

- **GAP c4 (iii)** (the specification's "GAP for T1"): every finite-energy datum on the interval with values in V is the energy-norm limit of its modal truncations. Missing piece, in two parts (OG3): (a) the modes ⊗ a basis of V are a Hilbert basis of L²(K, μ; V), pure mathematics that does not wait on T1 (the odd 2L-periodic extension, with Fejér's theorem or Mathlib's Fourier Hilbert basis on the circle); (b) T1's energy domain (H¹₀ data with L² velocities; `full_energy_transform_goal`), with the form's closedness and eigenmode relation on it. With (a), (b) and c3's proof, 𝔮(φ − P_Fφ) → 0 for every finite-energy datum, which is (iii). Not stated in Lean, because the domain is not fixed.
- **GAP c6 (v)** (the specification's "GAP for T1", the circle's form of `full_energy_transform_goal`): completeness of the circle modes on the energy domain. Missing piece, in two parts (OG3): (a) the L² completeness of the modes ⊗ a basis of V, pure mathematics that does not wait on T1 (Mathlib's Fourier Hilbert basis of L² on the circle); (b) T1's domain (H¹ periodic data), with the form's closedness and eigenmode relation on it. On file for C¹ data and V = ℝ: `Pilot.Closed.inertia_modal_identification_goal_closed`; the vector case for such data is that statement summed over an orthonormal basis of V (not drafted).
- **The step named, now proved (c1 (ii))**: `lineChart_injective`: the line chart is one-to-one, up to the phase, on (0, π) × [0, 2π). With covering ((e) of `granularity_two_form_period`), the chart is a bijection from (0, π) × [0, 2π) onto the line without its two poles, a set of measure zero, so the chart integral 2πQ is the integral over the line.
- **STOPs: none.** No line replaced a premise by a textbook law, changed a setup or a definition, concluded against a statement of the theory, added a caveat the mathematics does not carry, or took agreement with standard physics as the result.

### A statement shown false as written, and its proved true form

`space-charge-coupling` 3.7 states, for e1 (vi), that "(z, J_Q) ↦ (−z, −J_Q) reverses F_z" for every member of the family. For a general member this is false: F_z(−J, −z) = J∂_zΩ(−z, λ) and −F_z(J, z) = J∂_zΩ(z, λ), so the two agree exactly when J = 0 or ∂_zΩ(−z, λ) = ∂_zΩ(z, λ). The proved statement (`uniform_turning_receiver_readings`, clause (vi′)) is that iff, for every member, every J, z, λ. Its family form (`joint_reversal_family_iff`): the joint reversal holds at every (J, z, λ) exactly on the members with Ω(·, λ) − Ω(0, λ) odd in z, that is, whose ∂_zΩ is even in z (`dz_even_iff_odd`). EQP4, with ∂_zΩ_E ∝ cos ηz, and the second member, with ∝ cos 2ηz, are such members, and so is every odd Ω plus any z-free term, which gives no force; `eqp4_member` proves it for EQP4. The card's own (vi), "reversed with J", holds for every member and is proved. The false case is the general statement `joint_reversal_fails_in_family`: the family has a member and a point at which the joint reversal fails. `joint_reversal_toy` (TOY CALCULATION, not load bearing: Ω(z, λ) = z²/2 at J = 1, z = 1 gives −1 against +1) illustrates it and (vi′), and is listed for the author.

### Findings for the freezes (Claude's)

1. **c2 (`object-geometry`):** "modes e_j with 𝔮(e_j) = λ_j" does not give G-c. A closed nonnegative form whose modes are not 𝔟-orthogonal has 𝔮(e_i + e_j) ≠ λ_i + λ_j. c3 needs each mode to be an eigenmode of the form, 𝔟(e_j, ψ) = λ_j⟨e_j, ψ⟩ for every ψ in the domain, and the form lower semicontinuous on D (every closed form is; this is closability, weaker than closedness, so the statement covers c2's class and more); the draft takes these as c2's fields.
2. **c1 (`object-geometry`):** the index need not be countable.
3. **e1:** ω > 0 is not used; nor do the rate clauses use ω_{Q,m} > 0 or a continuous λ̇ (`uniform_turning_receiver_rates`), so `receiver_power` is an instance at its own strength (`receiver_power_full`); (iv) holds for every setting map, differentiable or not.
4. **granularity c1 (i):** proved at each point of every chart, of any dimension, that is C² at the point and of unit norm near it (`granularity_two_form_on_leaf`; the drafted form on ℝ × ℝ is its instance `granularity_two_form_on_leaf_R2`); T1's choice of chart is an instance, so (i) can be frozen in this chart-free form.
5. **c4 (ii), c6 (iii):** the least energy at degree one is one general statement (`degree_one_least_energy`) with the interval and the circle as instances, in place of two proofs.
6. Tests of the cards not drafted as Lean: c1's one-mode tests (`clock_registration` of colour and flavour, `space-charge` A.131: different definitions; batch 2's electric `clockChange_modal` already calls the batch-2 statement, now an instance of c1); c3's tests (interval with V = ℝ, ℝ², spin's relations (4): they need the sine family as a Hilbert basis, which is c4 (iii)); c6's `profiles_orthogonal` (θ₀ = 0, V = ℝ) as its own Lean instance; e1's tests `neutral_controller_zero` and `ec_force_derivative` (`dz_ΩE` carries the latter's content), the first three clauses of `force_split`, and `signs`' source clauses (K ↦ −K: statements on EQP4's coefficient, not e1's).

### Notes for the conversion to mathematics

**c1.** Free evolution and a change of clock act on each mode's amplitude by a factor of modulus one, or not at all. So every term qⱼ|b′ⱼ|² equals qⱼ|bⱼ|², and every sum of them, finite, convergent or given as a limit, is the same. Multiplying every reading by c multiplies the sum by c. On a clock of rate f the energy, whose readings are the frequencies, is read f times; every action-type reading has no frequency in it and is read unchanged.

**c3.** Write xⱼ = ⟨eⱼ, φ⟩. For a finite set F of modes the truncation P_F = Σ_F xⱼeⱼ lies in the domain, and because each mode is an eigenmode of the form, 𝔟(φ − P_F, φ − P_F) = 𝔟(φ, φ) − Σ_F λⱼxⱼ². Nonnegativity gives Bessel's inequality Σ_F λⱼxⱼ² ≤ 𝔟(φ, φ), so the series converges. The truncations tend to φ in the norm of H, and the form is lower semicontinuous on D (every closed form is; this is closability, weaker than closedness), so 𝔟(φ, φ) is at most the limit of 𝔟(P_F, P_F) = Σ_F λⱼxⱼ². The two inequalities give 𝔟(φ, φ) = Σλⱼxⱼ². Parseval gives ‖φ̇‖² = Σẋⱼ². With ωⱼ² = (d/r)²λⱼ the energy is ΣEⱼ. The amplitude bⱼ = √(K/(2ωⱼ))(ωⱼxⱼ + iẋⱼ) has |bⱼ|² = Eⱼ/ωⱼ.

**c4.** Every component ⟨w, u⟩ of a solution solves the scalar fixed-end problem with the same λ/L². A component that is not identically zero gives λ/L² = (nπ/L)², so λ = (nπ)², and the closed scalar theorem gives it as a multiple of sin(nπξ/L). The value at ξ = L/(2n), where the sine is 1, names the vector c, and every component of u − sin(nπξ/L)c vanishes. The orthonormality and the form's values are the scalar integrals times ⟨a, b⟩. The least energy at degree one is `modal_minimum` with w = ω₁, since every frequency is a whole multiple of ω₁.

**c6.** The same component argument on the circle uses `periodic_spectrum`, and the mean of a component is the component of the mean, zero. At any phase θ₀ the integrand of every overlap is a 2π-periodic function shifted by θ₀, and the integral of a periodic function over one period does not depend on where the period starts. The turn derivatives of the profiles are n times the partner profiles, so their pairings are n·m times the overlaps, n²δₙₘ⟨v, w⟩. The zeros of cos n(θ − θ₀) are those of the cosine, divided by n and shifted; the 2n of them in one turn are the j with 0 ≤ 2j + 1 < 4n. Every energy is quadratic in (u, π), so scaling by d multiplies the energy and the action E/ω by d². One mode reaches every positive action, so no positive action is least.

**Granularity c1.** On the line through an orthonormal pair, ∂_θU and ∂_φU have the coefficients written in the file, and only the v₀-coefficients meet in the inner product: (∂_θU)†∂_φU = (i/2)cos(θ/2)sin(θ/2) = (i/4)sin θ. So the component is (Q/2)sin θ, and its integral over the sphere is 2πQ. A unit vector au₀ + bv₀ of the line is e^{i arg a}U(2 arccos|a|, arg b − arg a). Off the poles the chart is one-to-one up to the phase: the u₀-component of U(θ, φ) = e^{iχ}U(θ′, φ′) gives cos(θ/2) = e^{iχ}cos(θ′/2) with both cosines positive, so θ = θ′ and e^{iχ} = 1, and the v₀-component then gives e^{iφ} = e^{iφ′}. For (i): at every point where the lift b is C², in coordinates of any dimension, the mixed second derivatives agree, so −(∂_AΘ_B − ∂_BΘ_A) = Im⟨∂_Ab, ∂_Bb⟩ − Im⟨∂_Bb, ∂_Ab⟩ = 2 Im⟨∂_Ab, ∂_Bb⟩. On the leaf ∂b = √Q e^{−iχ}(∂u − i∂χ u), and Re⟨u, ∂u⟩ = 0 where u has unit norm near the point, so the terms in ∂χ are real and drop out of the imaginary part: Im⟨∂_Ab, ∂_Bb⟩ = Q Im⟨∂_Au, ∂_Bu⟩.

**Granularity c2.** An existing wave on routes with TRIP-PHASE passes the whole-turn test, so each reading is a whole multiple of s. Two different whole multiples differ by at least one s, and a positive one is at least s. The return routes at s and 2s carry TRIP-PHASE, the wave exists, and they attain the bound.

**e1.** Each mode's circulation J_m = det(X_m, P_m) has zero derivative, because the common turning adds Ω·(det(RX, P) + det(X, RP)) = 0, and the free part keeps it. Each H_m is kept because the turning is a rotation. Neither uses ω_{Q,m} > 0, and the rate of the sum needs λ only differentiable. Turning back by −Φ removes the Ω terms from the equations exactly, leaving the free oscillator, whose solution with given data is unique; so the mode is the free mode turned by Φ. The receiver's energy changes at the rate ż(ṗ + κω²z) = F_zż, and the interaction at the rate J_Q(∂_zΩż + ∂_λΩλ̇), so the sum changes only by J_Q∂_λΩλ̇, whose integral is the change of the whole amount. At J_Q = 0 the interaction is zero at every argument. The force is linear in J, which gives the shares and the reversal with J; the joint reversal with z holds exactly where ∂_zΩ is even in z, and at every point exactly when Ω(·, λ) − Ω(0, λ) is odd in z.

### Complete file

```lean
import Mathlib
import Patterns.Analysis.Spectra
import Patterns.Analysis.Receivers
import Pilot.MA.Closures
import InternalWaveSpeed.WholeEnergy
import MinimumScale.Action
import CollapseFromObservation.Admission
import CollapseFromObservation.TotalsKept
import Quarks.Up.ChargeCoupling

/-!
# General pure-mathematics cards, batch 4 (draft by a Claude agent in Codex's place)

Three documents, in the task's order: `object-geometry` (c1, c3, c4, c6), `object-granularity`
(c1, c2), `space-charge-coupling` (e1). Every card is stated over its whole class: every index
type, every finite-dimensional value space, every value of the constants, every phase, every
projective line, every interaction of the family. The cases come after, each an
"Instance of" its general theorem (a substitution), a "Corollary of" one (general; no number), or
a test the specification names.

This edition carries the corrections of CHECK-DRAFT-GENERAL-BATCH-4 (D1 to D16; FIX-DRAFTS-7).

Drafted ahead of their freezes, against the specifications' text as it stands: `object-geometry`
c3 (after c2); `object-granularity` c1 (i) (after T1's chart); `space-charge-coupling` e1 (after
T1). Each is to be checked against the frozen text.

Labels. DERIVED marks a mathematical implication from the named hypotheses. The physical
premises enter as named hypotheses with their labels: the Forms of the internal spaces are
UNTRACED (selected, no selector yet); the standing-wave axiom's trip premises are AXIOM
(msg_1047); canonical evolution is IMPORT (classical variational mechanics) on `space-charge-
coupling`; the fields of the general Form (`object-geometry` c2) are a DEFINITION that Claude
freezes first, so where a card needs them they enter as hypotheses, labelled "c2, to freeze".
Nothing here is general relativity, and no line compares with it.

All values are exact (whole numbers, π, the named constants). No number is rounded.

GAPs: two, both the specification's own "GAP for T1" (c4 (iii), c6 (v): completeness of the
modes on the energy domain); each is a comment at its place, not a Lean statement, because the
energy domain is T1's to fix (the L² completeness of the modes, the other part of each, is pure
mathematics that does not wait on T1: OG3). STOPs: none. No `sorry` in the file. One toy calculation
(`joint_reversal_toy`), marked as gate point 5a asks.

Checked with `lake -d LEAN\patterns env lean` run from `patterns_codex2`:
`CollapseFromObservation.TotalsKept` (c1's test) is built in `patterns` only.
-/

open scoped BigOperators
open Real

/-! ## object-geometry · c1 `modal_totals_kept` (2.6; G-e; FE-1; `clock_change_canonical`) -/

namespace ObjectGeometry

/-- **c1 `modal_totals_kept`** (object-geometry 2.6, G-e (i), (ii); GEO-X-20 and DT-7 on every
space). For every index type `J` (the card's countable index is an instance: finite, countably
infinite, or any other), every two amplitude families with `‖b′ⱼ‖ = ‖bⱼ‖` for every `j`, every
reading `q` and every factor `c`:
(i) if `j ↦ qⱼ‖bⱼ‖²` is summable, so is `j ↦ qⱼ‖b′ⱼ‖²`, with the same sum;
(ii) `∑(c·qⱼ)‖b′ⱼ‖² = c·∑qⱼ‖bⱼ‖²`;
(iii) the same two statements for every sum `S` given as a `HasSum` (no summability assumed
beyond the one named);
(iv) the same two statements on every finite set of modes.
DERIVED (mathematics). Physical use: `b′ⱼ = bⱼ e^{iθⱼ}` is free evolution between collapses
(GEO-X-20, on the Form, UNTRACED); `b′ = b`, `q = ω`, `c = f` is the change to a clock of rate `f`
(DT-5, `dτ_a = f dT`, a3; A3.2, DEFINITION), whose identification with a physical clock rate is
UNTRACED until a3. -/
theorem modal_totals_kept {J : Type*} (b b' : J → ℂ) (hb : ∀ j, ‖b' j‖ = ‖b j‖) (q : J → ℝ)
    (c : ℝ) :
    ((Summable fun j => q j * ‖b j‖ ^ 2) →
      Summable (fun j => q j * ‖b' j‖ ^ 2) ∧
        ∑' j, q j * ‖b' j‖ ^ 2 = ∑' j, q j * ‖b j‖ ^ 2) ∧
    ∑' j, c * q j * ‖b' j‖ ^ 2 = c * ∑' j, q j * ‖b j‖ ^ 2 ∧
    (∀ S : ℝ, HasSum (fun j => q j * ‖b j‖ ^ 2) S →
      HasSum (fun j => q j * ‖b' j‖ ^ 2) S ∧
        HasSum (fun j => c * q j * ‖b' j‖ ^ 2) (c * S)) ∧
    (∀ F : Finset J, ∑ j ∈ F, q j * ‖b' j‖ ^ 2 = ∑ j ∈ F, q j * ‖b j‖ ^ 2 ∧
      ∑ j ∈ F, c * q j * ‖b' j‖ ^ 2 = c * ∑ j ∈ F, q j * ‖b j‖ ^ 2) := by
  -- Step 1 of the card: ‖b′ⱼ‖ = ‖bⱼ‖ termwise, so the two totals are one function.
  have e : (fun j => q j * ‖b' j‖ ^ 2) = fun j => q j * ‖b j‖ ^ 2 :=
    funext fun j => by rw [hb j]
  have e' : (fun j => c * q j * ‖b' j‖ ^ 2) = fun j => c * (q j * ‖b j‖ ^ 2) :=
    funext fun j => by rw [hb j, mul_assoc]
  refine ⟨fun hq => ⟨by rw [e]; exact hq, by rw [e]⟩, by rw [e', tsum_mul_left],
    fun S hS => ⟨by rw [e]; exact hS, by rw [e']; exact hS.mul_left c⟩,
    fun F => ⟨Finset.sum_congr rfl fun j _ => by rw [hb j], ?_⟩⟩
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by rw [hb j, mul_assoc]

/-- Instance of `ObjectGeometry.modal_totals_kept` (c1 (i), the name FE-1 cites,
`phase_evolution_keeps_summable_totals`): turning every mode by its own phase `θⱼ` keeps the
summability and the value of every modal total. `b′ⱼ = bⱼ e^{iθⱼ}`; free evolution is the case
`θⱼ = −ωⱼ(u − u*)` (GEO-X-20, on the Form, UNTRACED). -/
theorem phase_evolution_keeps_summable_totals {J : Type*} (q θ : J → ℝ) (b : J → ℂ)
    (hq : Summable fun j => q j * ‖b j‖ ^ 2) :
    Summable (fun j => q j * ‖b j * Complex.exp (θ j * Complex.I)‖ ^ 2) ∧
      ∑' j, q j * ‖b j * Complex.exp (θ j * Complex.I)‖ ^ 2 = ∑' j, q j * ‖b j‖ ^ 2 :=
  (modal_totals_kept b _ (fun j => by rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one])
    q 1).1 hq

/-- Instance of `ObjectGeometry.modal_totals_kept` (c1 (ii) and (iii) at `b′ = b`; the name
`clock_change_canonical` cites this part). On a clock of rate `f` every frequency is read as
`f·ωⱼ` and the amplitudes are kept: the energy `∑ωⱼ‖bⱼ‖²` is read as `f` times itself, and every
action-type reading `∑mⱼ‖bⱼ‖²` (`m = 1`: the action) is read unchanged. For every sum given as
a `HasSum`. The identification of `f` with a physical clock rate is DT-5 (a3), UNTRACED. -/
theorem clock_change_canonical {J : Type*} (ω m : J → ℝ) (b : J → ℂ) (f : ℝ) {E A : ℝ}
    (hE : HasSum (fun j => ω j * ‖b j‖ ^ 2) E) (hA : HasSum (fun j => m j * ‖b j‖ ^ 2) A) :
    HasSum (fun j => f * ω j * ‖b j‖ ^ 2) (f * E) ∧
      HasSum (fun j => 1 * m j * ‖b j‖ ^ 2) (1 * A) :=
  ⟨((modal_totals_kept b b (fun _ => rfl) ω f).2.2.1 E hE).2,
    ((modal_totals_kept b b (fun _ => rfl) m 1).2.2.1 A hA).2⟩

/-- The three canonical readings of `GeneralBatch2.lean` (`InternalModes.readings`), copied
word for word so that the next theorem states that draft's statement exactly. -/
noncomputable def readings {ι : Type*} (sum : (ι → ℝ) → ℝ) (ω m : ι → ℝ) (b : ι → ℂ) :=
  (sum (fun k => ω k * ‖b k‖ ^ 2), sum (fun k => m k * ‖b k‖ ^ 2), sum (fun k => ‖b k‖ ^ 2))

/-- Instance of `ObjectGeometry.modal_totals_kept`: the statement of `GeneralBatch2.lean`'s
`InternalModes.clock_change_canonical` (COLOUR c5) as fixed by FIX-DRAFTS-5 (each infinite clause
on its own `HasSum`), word for word, proved by calls of c1 (iii) and (iv) at `b′ = b`,
`q ∈ {ω, m, 1}`, `c ∈ {f, 1}`. Not one line: the finite clause needs (iv) three times and the
series clauses (iii) three times. -/
theorem clock_change_canonical_batch2 {ι : Type*} (ω m : ι → ℝ) (b b' : ι → ℂ) (f : ℝ)
    (hω : ∀ k, 0 ≤ ω k) (hf : 0 < f) (hb : b' = b) :
    (∀ S : Finset ι, let sum := fun u : ι → ℝ => ∑ k ∈ S, u k
      let v := readings sum ω m b
      readings sum (fun k => f * ω k) m b' = (f * v.1, v.2)) ∧
    (∀ {E : ℝ}, HasSum (fun k => ω k * ‖b k‖ ^ 2) E →
      HasSum (fun k => (f * ω k) * ‖b' k‖ ^ 2) (f * E)) ∧
    (∀ {J : ℝ}, HasSum (fun k => m k * ‖b k‖ ^ 2) J →
      HasSum (fun k => m k * ‖b' k‖ ^ 2) J) ∧
    (∀ {I : ℝ}, HasSum (fun k => ‖b k‖ ^ 2) I → HasSum (fun k => ‖b' k‖ ^ 2) I) ∧
    (∀ k, 0 ≤ f * ω k) := by
  have hn : ∀ k, ‖b' k‖ = ‖b k‖ := fun k => by rw [hb]
  have c1 := fun q c => modal_totals_kept b b' hn q c
  refine ⟨fun S => ?_, fun hE => ((c1 ω f).2.2.1 _ hE).2, fun hJ => ((c1 m 1).2.2.1 _ hJ).1,
    fun hI => ?_, fun k => mul_nonneg hf.le (hω k)⟩
  · simp only [readings, Prod.mk.injEq]
    exact ⟨((c1 ω f).2.2.2 S).2, ((c1 m 1).2.2.2 S).1,
      by simpa using ((c1 (fun _ => 1) 1).2.2.2 S).1⟩
  · simpa using ((c1 (fun _ => 1) 1).2.2.1 _ (by simpa using hI)).1

open CollapseFromObservation CollapseFromObservation.TotalsKept in
/-- Instance of `ObjectGeometry.modal_totals_kept` at `J = Fin n` (c1's test): it returns
`TotalsKept.weightedTotal_phaseMap`, the finite coefficient-phase form on file. The library reads
`phaseMap` as the collapse's coefficient-phase form (COLLAPSE-FORM; `AlwaysCollapse`: "MS A3's
form, UNTRACED as a general law") and `weightedTotal` as ATTR-READ (UNTRACED). The identity holds
for every θ and every q, so it covers that reading and free evolution alike; no ROLLS-OCCUR
premise, universal or at an input, is used. -/
theorem weightedTotal_phaseMap_instance {n : ℕ} (q θ : Fin n → ℝ) (b : Fin n → ℂ) :
    weightedTotal q (phaseMap θ b) = weightedTotal q b := by
  have h := ((modal_totals_kept b (phaseMap θ b) (fun j => by
    simp only [phaseMap, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]) q 1).2.2.2
    Finset.univ).1
  simp only [weightedTotal, Complex.normSq_eq_norm_sq]
  exact h

end ObjectGeometry

/-! ## object-geometry · c3 `modal_energy_sum` (2.6; G-c) -/

namespace ObjectGeometry

section ModalEnergy

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] {J : Type*}

/-- **c3, step 2: the form on its domain is the sum of its modal values** (`𝔮(φ) = Σλⱼ|xⱼ|²`
on the form domain). For every real inner-product space `H` with a Hilbert basis (L²(K, μ; V) of every Form an
instance; a Hilbert basis makes `H` complete; nothing else about `H` is used),
every complete orthonormal family of modes `e` (a Hilbert basis, any index), every nonnegative
`λ`, every form domain `D` and every symmetric nonnegative bilinear form `𝔟` on `D` that is
lower semicontinuous on `D` (every closed form is; this is closability, weaker than closedness,
so the statement covers c2's class and more) and has each
mode as an eigenmode (`𝔟(eⱼ, ψ) = λⱼ⟨eⱼ, ψ⟩` for every `ψ ∈ D`): for every `φ ∈ D`,
`Σⱼ λⱼ⟨eⱼ, φ⟩² = 𝔟(φ, φ)`. DERIVED (mathematics): Bessel's inequality for the form, then the lower
semicontinuity along the modal truncations. The hypotheses are the fields of the general Form as
c3 needs them (c2, to freeze: DEFINITION to write (c2); each instance's Form UNTRACED). -/
theorem form_modal_sum (e : HilbertBasis J ℝ H) (lam : J → ℝ) (hlam : ∀ j, 0 ≤ lam j)
    (D : Submodule ℝ H) (B : LinearMap.BilinForm ℝ D)
    (hsymm : ∀ x y, B x y = B y x) (hpos : ∀ x, 0 ≤ B x x)
    (hclosed : LowerSemicontinuous (fun x : D => B x x))
    (he : ∀ j, e j ∈ D) (heig : ∀ j (ψ : D), B ⟨e j, he j⟩ ψ = lam j * inner ℝ (e j) (ψ : H))
    (φ : D) :
    HasSum (fun j => lam j * inner ℝ (e j) (φ : H) ^ 2) (B φ φ) := by
  classical
  set x : J → ℝ := fun j => inner ℝ (e j) (φ : H) with hx
  let ed : J → D := fun j => ⟨e j, he j⟩
  let P : Finset J → D := fun F => ∑ j ∈ F, x j • ed j
  have hPcoe : ∀ F, ((P F : D) : H) = ∑ j ∈ F, x j • e j := fun F => by
    simp [P, ed]
  have hinnerP : ∀ F, ∀ j ∈ F, inner ℝ (e j) ((P F : D) : H) = x j := fun F j hj => by
    rw [hPcoe, inner_sum, Finset.sum_eq_single j]
    · rw [real_inner_smul_right, real_inner_self_eq_norm_sq, e.orthonormal.1 j]; ring
    · intro i _ hij
      rw [real_inner_smul_right, e.orthonormal.2 (Ne.symm hij), mul_zero]
    · intro h; exact absurd hj h
  have hlin : ∀ F (ψ : D), B (P F) ψ = ∑ j ∈ F, x j * B (ed j) ψ := fun F ψ => by
    simp only [P, map_sum, LinearMap.sum_apply, map_smul, LinearMap.smul_apply, smul_eq_mul]
  have hBPφ : ∀ F, B (P F) φ = ∑ j ∈ F, lam j * x j ^ 2 := fun F => by
    rw [hlin]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [heig]; ring
  have hBPP : ∀ F, B (P F) (P F) = ∑ j ∈ F, lam j * x j ^ 2 := fun F => by
    rw [hlin]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [heig, hinnerP F j hj]; ring
  have hbessel : ∀ F, ∑ j ∈ F, lam j * x j ^ 2 ≤ B φ φ := fun F => by
    have h := hpos (φ - P F)
    simp only [map_sub, LinearMap.sub_apply] at h
    rw [hsymm φ (P F), hBPφ, hBPP] at h
    linarith
  have hnn : ∀ j, 0 ≤ lam j * x j ^ 2 := fun j => mul_nonneg (hlam j) (sq_nonneg _)
  have hsum : Summable (fun j => lam j * x j ^ 2) := summable_of_sum_le hnn hbessel
  have hle : ∑' j, lam j * x j ^ 2 ≤ B φ φ := hsum.tsum_le_of_sum_le hbessel
  have hge : B φ φ ≤ ∑' j, lam j * x j ^ 2 := by
    have hT : Filter.Tendsto P Filter.atTop (nhds φ) := by
      rw [tendsto_subtype_rng]
      simp only [hPcoe]
      have h := e.hasSum_repr (φ : H)
      simp only [e.repr_apply_apply] at h
      exact h
    refine le_of_forall_lt fun y hy => ?_
    obtain ⟨F, hF⟩ := (hT.eventually (hclosed φ y hy)).exists
    calc y < B (P F) (P F) := hF
      _ = ∑ j ∈ F, lam j * x j ^ 2 := hBPP F
      _ ≤ ∑' j, lam j * x j ^ 2 := hsum.sum_le_tsum F (fun j _ => hnn j)
  exact hsum.hasSum_iff.mpr (le_antisymm hle hge)

-- Note for c2's freeze (Claude's): c2 lists "modes e_j with 𝔮(e_j) = λ_j". That alone does not
-- give G-c: a closed nonnegative form whose modes are not 𝔟-orthogonal (𝔟(e_i, e_j) ≠ 0 for some
-- i ≠ j) has 𝔮(e_i + e_j) ≠ λ_i + λ_j. c3 uses that each mode is an eigenmode of the form,
-- 𝔟(e_j, ψ) = λ_j⟨e_j, ψ⟩ for every ψ in the domain (`heig`), and that the form is lower
-- semicontinuous on D (`hclosed`; every closed form is; this is closability, weaker than
-- closedness, so the statement covers c2's class and more).

/-- **c3 `modal_energy_sum`** (object-geometry 2.6, G-c). For every Form's data as c3 needs
them from c2 (a real Hilbert space `H` = L²(K, μ; V); a complete orthonormal family of modes `e`,
any index; `λⱼ ≥ 0`; the end or return conditions as the domain `D` of a nonnegative symmetric
form `𝔟`, lower semicontinuous on `D` (every closed form is; this is closability, weaker than
closedness, so the statement covers c2's class and more), with each mode an eigenmode; constants
`K`, `d`, `r`; `ωⱼ = d√λⱼ/r`), and every datum `(φ, φ̇)` of finite energy (`φ ∈ D`, `φ̇ ∈ H`),
with `E = (K/2)(‖φ̇‖² + (d/r)²𝔟(φ, φ))` (the energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) is read as
c2's energy field, OG1):
(i) `E = Σⱼ Eⱼ`, `Eⱼ = (K/2)(ẋⱼ² + ωⱼ²xⱼ²)`, `xⱼ = ⟨eⱼ, φ⟩`, `ẋⱼ = ⟨eⱼ, φ̇⟩`;
(ii) where every `ωⱼ > 0` and `K ≥ 0`, with `bⱼ = √(K/(2ωⱼ))(ωⱼxⱼ + iẋⱼ)`: `|bⱼ|² = Eⱼ/ωⱼ`,
`E = Σωⱼ|bⱼ|²`, and wherever the frequencies have a positive lower bound the action
`Q = Σ|bⱼ|²` is summable (finite sums and summable families both covered). DERIVED
(mathematics); step 1 Parseval on `φ̇` (`HilbertBasis.hasSum_inner_mul_inner`), step 2
`form_modal_sum`, step 3 the sum. The fields of c2 (DEFINITION to write (c2); each instance's
Form UNTRACED) are the hypotheses; finite sum or summable, both covered (GRN-U, K-X.13 NOT
FIXED). -/
theorem modal_energy_sum (e : HilbertBasis J ℝ H) (lam : J → ℝ) (hlam : ∀ j, 0 ≤ lam j)
    (D : Submodule ℝ H) (B : LinearMap.BilinForm ℝ D)
    (hsymm : ∀ x y, B x y = B y x) (hpos : ∀ x, 0 ≤ B x x)
    (hclosed : LowerSemicontinuous (fun x : D => B x x))
    (he : ∀ j, e j ∈ D) (heig : ∀ j (ψ : D), B ⟨e j, he j⟩ ψ = lam j * inner ℝ (e j) (ψ : H))
    (K d r : ℝ) (φ : D) (φdot : H) :
    HasSum (fun j => K / 2 * (inner ℝ (e j) φdot ^ 2 +
        (d * √(lam j) / r) ^ 2 * inner ℝ (e j) (φ : H) ^ 2))
      (K / 2 * (‖φdot‖ ^ 2 + (d / r) ^ 2 * B φ φ)) ∧
    (0 ≤ K → (∀ j, 0 < d * √(lam j) / r) →
      (∀ j, ‖((√(K / (2 * (d * √(lam j) / r))) : ℝ) : ℂ) *
          ((d * √(lam j) / r) * inner ℝ (e j) (φ : H) + inner ℝ (e j) φdot * Complex.I)‖ ^ 2 =
        K / 2 * (inner ℝ (e j) φdot ^ 2 + (d * √(lam j) / r) ^ 2 * inner ℝ (e j) (φ : H) ^ 2) /
          (d * √(lam j) / r)) ∧
      HasSum (fun j => (d * √(lam j) / r) * ‖((√(K / (2 * (d * √(lam j) / r))) : ℝ) : ℂ) *
          ((d * √(lam j) / r) * inner ℝ (e j) (φ : H) + inner ℝ (e j) φdot * Complex.I)‖ ^ 2)
        (K / 2 * (‖φdot‖ ^ 2 + (d / r) ^ 2 * B φ φ)) ∧
      (∀ w, 0 < w → (∀ j, w ≤ d * √(lam j) / r) →
        Summable (fun j => ‖((√(K / (2 * (d * √(lam j) / r))) : ℝ) : ℂ) *
          ((d * √(lam j) / r) * inner ℝ (e j) (φ : H) + inner ℝ (e j) φdot * Complex.I)‖ ^ 2))) := by
  -- step 1: Parseval on φ̇
  have hpar : HasSum (fun j => inner ℝ (e j) φdot ^ 2) (‖φdot‖ ^ 2) := by
    have h := e.hasSum_inner_mul_inner φdot φdot
    rw [real_inner_self_eq_norm_sq] at h
    convert h using 1
    funext j; rw [real_inner_comm, sq]
  -- step 2: the form
  have hform := form_modal_sum e lam hlam D B hsymm hpos hclosed he heig φ
  have hω2 : ∀ j, (d * √(lam j) / r) ^ 2 = (d / r) ^ 2 * lam j := fun j => by
    rw [div_pow, mul_pow, Real.sq_sqrt (hlam j), div_pow]; ring
  -- step 3: add
  have hE : HasSum (fun j => K / 2 * (inner ℝ (e j) φdot ^ 2 +
      (d * √(lam j) / r) ^ 2 * inner ℝ (e j) (φ : H) ^ 2))
      (K / 2 * (‖φdot‖ ^ 2 + (d / r) ^ 2 * B φ φ)) := by
    have := (hpar.add (hform.mul_left ((d / r) ^ 2))).mul_left (K / 2)
    convert this using 1
    funext j; rw [hω2]; ring
  refine ⟨hE, fun hK hω => ?_⟩
  -- step 4: the canonical amplitudes
  have hb : ∀ j, ‖((√(K / (2 * (d * √(lam j) / r))) : ℝ) : ℂ) *
      ((d * √(lam j) / r) * inner ℝ (e j) (φ : H) + inner ℝ (e j) φdot * Complex.I)‖ ^ 2 =
      K / 2 * (inner ℝ (e j) φdot ^ 2 + (d * √(lam j) / r) ^ 2 * inner ℝ (e j) (φ : H) ^ 2) /
        (d * √(lam j) / r) := fun j => by
    have hωj := hω j
    have hz : ((d * √(lam j) / r) * inner ℝ (e j) (φ : H) + inner ℝ (e j) φdot * Complex.I : ℂ) =
        ((d * √(lam j) / r * inner ℝ (e j) (φ : H) : ℝ) : ℂ) +
          ((inner ℝ (e j) φdot : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [hz, norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs,
      Real.sq_sqrt (by positivity), Complex.sq_norm, Complex.normSq_add_mul_I]
    field_simp
    ring
  refine ⟨hb, ?_, fun w hw hlow => ?_⟩
  · convert hE using 1
    funext j
    rw [hb j, mul_div_cancel₀ _ (hω j).ne']
  · refine Summable.of_nonneg_of_le (fun j => sq_nonneg _) (fun j => ?_) (hE.summable.div_const w)
    rw [hb j]
    have hEj : 0 ≤ K / 2 * (inner ℝ (e j) φdot ^ 2 +
        (d * √(lam j) / r) ^ 2 * inner ℝ (e j) (φ : H) ^ 2) := by positivity
    exact div_le_div_of_nonneg_left hEj hw (hlow j)

end ModalEnergy

end ObjectGeometry


/-! ## object-geometry · c4 `fixed_end_interval_general` (G-f; `space-flavour` c1, held here;
queue F1) -/

namespace ObjectGeometry

section Interval

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- **c4 (i), the fixed-end spectrum per component** (G-f; calls
`Pilot.Closed.dirichlet_spectrum_interval_goal_closed` on every component). For every real
inner-product space `V` of values (every finite-dimensional `V` an instance), every length
`L > 0`, every `λ` and every `u : [0, L] → V`, twice differentiable on the closed interval, with
`L² u″ = −λu`, `u(0) = u(L) = 0` and `u ≠ 0`: `λ = (nπ)²` for a positive integer `n`, and
`u(ξ) = sin(nπξ/L)·c` on `[0, L]` for one `c ∈ V`. Conversely every `n ≥ 1` and every `c ∈ V` give
such a solution at `λ = (nπ)²`. So the spectrum is `{(nπ)² : n ≥ 1}` on every component, in the
normalization `ω_n = d√λ_n/r` with `d = v`, `r = L` (`ω_n = nπv/L`). The constants `v`, `α` of the
action `S = (α/2)∫∫(|u̇|² − v²|u_ξ|²) dξ/L` do not enter the spatial spectrum. DERIVED
(mathematics); the Forms (K_Q's P1 to P4, K_F's F P1 to P3) are UNTRACED and are not used
inside the proof. -/
theorem fixed_end_interval_spectrum {L : ℝ} (hL : 0 < L) :
    (∀ {u u' : ℝ → V} {lam : ℝ},
      (∀ x ∈ Set.Icc 0 L, HasDerivWithinAt u (u' x) (Set.Icc 0 L) x) →
      (∀ x ∈ Set.Icc 0 L, HasDerivWithinAt u' (-(lam / L ^ 2) • u x) (Set.Icc 0 L) x) →
      u 0 = 0 → u L = 0 → (∃ x ∈ Set.Icc 0 L, u x ≠ 0) →
      ∃ n : ℕ, 0 < n ∧ lam = ((n : ℝ) * π) ^ 2 ∧
        ∃ c : V, ∀ x ∈ Set.Icc 0 L, u x = sin (n * π / L * x) • c) ∧
    (∀ (n : ℕ) (c : V), 0 < n →
      (∀ x, HasDerivAt (fun x => sin (n * π / L * x) • c) ((n * π / L * cos (n * π / L * x)) • c) x) ∧
      (∀ x, HasDerivAt (fun x => (n * π / L * cos (n * π / L * x)) • c)
        (-(((n : ℝ) * π) ^ 2 / L ^ 2) • (sin (n * π / L * x) • c)) x) ∧
      sin (n * π / L * 0) • c = 0 ∧ sin (n * π / L * L) • c = 0) := by
  have hL0 : L ≠ 0 := hL.ne'
  refine ⟨fun {u u' lam} hu hu' h0 hL' hne => ?_, fun n c hn => ?_⟩
  · -- every component solves the scalar problem
    have hc : ∀ (w : V), ∀ x ∈ Set.Icc 0 L, HasDerivWithinAt (fun x => inner ℝ w (u x))
        (inner ℝ w (u' x)) (Set.Icc 0 L) x := fun w x hx => by
      simpa using HasDerivWithinAt.inner ℝ (hasDerivWithinAt_const x _ w) (hu x hx)
    have hc' : ∀ (w : V), ∀ x ∈ Set.Icc 0 L, HasDerivWithinAt (fun x => inner ℝ w (u' x))
        (-(lam / L ^ 2) * inner ℝ w (u x)) (Set.Icc 0 L) x := fun w x hx => by
      simpa [real_inner_smul_right] using
        HasDerivWithinAt.inner ℝ (hasDerivWithinAt_const x _ w) (hu' x hx)
    have scalar := fun (w : V) (hw : ∃ x ∈ Set.Icc 0 L, inner ℝ w (u x) ≠ 0) =>
      Pilot.Closed.dirichlet_spectrum_interval_goal_closed L (lam / L ^ 2) hL _ _ (hc w) (hc' w)
        (by simp [h0]) (by simp [hL']) hw
    obtain ⟨x₀, hx₀, hux₀⟩ := hne
    obtain ⟨n, hn, hlam, -⟩ := scalar (u x₀) ⟨x₀, hx₀, by
      simpa [real_inner_self_eq_norm_sq] using hux₀⟩
    have hlam' : lam = ((n : ℝ) * π) ^ 2 := by
      field_simp at hlam; linarith
    refine ⟨n, hn, hlam', u (L / (2 * n)), fun x hx => ext_inner_left ℝ fun w => ?_⟩
    have hnr : (0 : ℝ) < n := by exact_mod_cast hn
    have hmid : L / (2 * n) ∈ Set.Icc 0 L := ⟨by positivity, by
      rw [div_le_iff₀ (by positivity)]; nlinarith [show (1 : ℝ) ≤ n by exact_mod_cast hn]⟩
    have hsin : sin (n * π / L * (L / (2 * n))) = 1 := by
      rw [show (n : ℝ) * π / L * (L / (2 * n)) = π / 2 by field_simp, sin_pi_div_two]
    rw [real_inner_smul_right]
    by_cases hw : ∃ y ∈ Set.Icc 0 L, inner ℝ w (u y) ≠ 0
    · obtain ⟨m, hm, hlm, cw, hcw⟩ := scalar w hw
      have hmn : (m : ℝ) = n := by
        have hmr : (0 : ℝ) < m := by exact_mod_cast hm
        have e : ((m : ℝ) * π / L) ^ 2 = ((n : ℝ) * π / L) ^ 2 := hlm.symm.trans hlam
        have := (sq_eq_sq₀ (by positivity) (by positivity)).mp e
        field_simp at this
        nlinarith [Real.pi_pos]
      rw [hmn] at hcw
      rw [hcw x hx, hcw _ hmid, hsin, mul_one, mul_comm]
    · push Not at hw
      rw [hw x hx, hw _ hmid, mul_zero]
  · have hd : ∀ x, HasDerivAt (fun x : ℝ => (n : ℝ) * π / L * x) ((n : ℝ) * π / L) x := fun x => by
      simpa using (hasDerivAt_id x).const_mul ((n : ℝ) * π / L)
    refine ⟨fun x => ((hd x).sin.smul_const c).congr_deriv (by rw [mul_comm]),
      fun x => ?_, by simp, ?_⟩
    · have := (((hd x).cos).const_mul ((n : ℝ) * π / L)).smul_const c
      convert this using 1
      rw [smul_smul]; congr 1; field_simp
    · rw [show (n : ℝ) * π / L * L = n * π by field_simp, sin_nat_mul_pi, zero_smul]

/-- **c4 (ii), the fields of the Form on the interval** (G-f; every field that does not depend on
(iii): orthonormality, the form's pairing of the modes, the frequencies, the separated wave;
membership in c2's class needs (iii) and T1's domain; c2 itself is Claude's to freeze). For every
`L > 0`, every `v ∈ ℝ`, every degrees `n, m ≥ 1` and every values `a, b ∈ V`, in `dμ = dξ/L`:
the modes `√2 sin(nπξ/L) ⊗ a` are orthonormal across degrees with `V`'s inner product
(`δ_nm⟨a, b⟩`); the Dirichlet form `𝔮(u) = L²∫|u_ξ|² dμ` pairs them to `(nπ)² δ_nm⟨a, b⟩`
(the form pairs the modes among themselves to `(nπ)²δ_nm⟨a, b⟩`; that each mode is an eigenmode
against every datum of the energy domain, c3's `heig`, and the completeness of the family wait on
T1 and (iii)); and the frequency `ω_n = v√λ_n/L` is `nπv/L`, so the separated wave
`cos(ω_n t)·sin(nπξ/L)·a` solves `ü = v²u_ξξ` for every `t, ξ`. DERIVED (mathematics;
`Spectra.sine_orthogonality`, the proof's, beside `Spectra.flavour_modes_orthonormal`, the first
clause at `V = ℝ`; `Spectra.sine_derivative_orthogonality`). Completeness (c4 (iii)) is a GAP for
T1, below. -/
theorem fixed_end_interval_fields {L : ℝ} (hL : 0 < L) (v : ℝ) {n m : ℕ} (hn : 0 < n)
    (hm : 0 < m) (a b : V) :
    1 / L * ∫ ξ in (0 : ℝ)..L, inner ℝ ((√2 * sin (n * π / L * ξ)) • a)
      ((√2 * sin (m * π / L * ξ)) • b) = (if n = m then 1 else 0) * inner ℝ a b ∧
    L ^ 2 * (1 / L * ∫ ξ in (0 : ℝ)..L,
      inner ℝ ((√2 * (n * π / L * cos (n * π / L * ξ))) • a)
        ((√2 * (m * π / L * cos (m * π / L * ξ))) • b)) =
      (if n = m then ((n : ℝ) * π) ^ 2 else 0) * inner ℝ a b ∧
    v * √(((n : ℝ) * π) ^ 2) / L = n * π * v / L ∧
    ∀ t ξ, HasDerivAt (fun t => (cos (n * π * v / L * t) * sin (n * π / L * ξ)) • a)
        ((-(n * π * v / L) * sin (n * π * v / L * t) * sin (n * π / L * ξ)) • a) t ∧
      HasDerivAt (fun t => (-(n * π * v / L) * sin (n * π * v / L * t) * sin (n * π / L * ξ)) • a)
        (v ^ 2 • ((cos (n * π * v / L * t) * -((n * π / L) ^ 2 * sin (n * π / L * ξ))) • a)) t := by
  have h2 : √2 * √2 = (2 : ℝ) := Real.mul_self_sqrt (by norm_num)
  have hL0 := hL.ne'
  have pull : ∀ f g : ℝ → ℝ, (fun ξ => inner ℝ ((√2 * f ξ) • a) ((√2 * g ξ) • b)) =
      fun ξ => (2 * inner ℝ a b) * (f ξ * g ξ) := fun f g => by
    funext ξ
    simp only [real_inner_smul_left, real_inner_smul_right]
    linear_combination (f ξ * (g ξ * inner ℝ a b)) * h2
  refine ⟨?_, ?_, ?_, fun t ξ => ⟨?_, ?_⟩⟩
  · rw [pull (fun ξ => sin (n * π / L * ξ)) (fun ξ => sin (m * π / L * ξ)),
      intervalIntegral.integral_const_mul, Patterns.Analysis.Spectra.sine_orthogonality hL hn hm]
    split_ifs
    · field_simp
    · simp
  · rw [pull (fun ξ => n * π / L * cos (n * π / L * ξ)) (fun ξ => m * π / L * cos (m * π / L * ξ)),
      intervalIntegral.integral_const_mul,
      Patterns.Analysis.Spectra.sine_derivative_orthogonality hL hn hm]
    split_ifs
    · field_simp
    · simp
  · rw [Real.sqrt_sq (by positivity)]; ring
  · have hd : HasDerivAt (fun t : ℝ => n * π * v / L * t) (n * π * v / L) t := by
      simpa using (hasDerivAt_id t).const_mul ((n : ℝ) * π * v / L)
    have := ((hd.cos).mul_const (sin (n * π / L * ξ))).smul_const a
    convert this using 1
    congr 1; ring
  · have hd : HasDerivAt (fun t : ℝ => n * π * v / L * t) (n * π * v / L) t := by
      simpa using (hasDerivAt_id t).const_mul ((n : ℝ) * π * v / L)
    have := (((hd.sin).const_mul (-(n * π * v / L))).mul_const (sin (n * π / L * ξ))).smul_const a
    convert this using 1
    rw [smul_smul]; congr 1; field_simp

/-- **The least energy at degree one** (G-d on every Form whose frequencies are whole multiples
of one lowest frequency: c4 (ii) "modal_minimum (w = ω₁) apply", c6 (iii) "modal_minimum
(w = degree one) apply"). For every family of modes with degrees `deg i ≥ 1` and frequencies
`deg i · w₁`, `w₁ > 0`, and every family of nonnegative modal actions with total `Q` and energy
`E`: `w₁Q ≤ E`, with equality exactly when all action sits in degree one. Corollary of
`InternalWaveSpeed.modal_minimum` (general; no number): w = w₁, ω_i = deg_i·w₁, and
ω_i = w₁ ⟺ deg_i = 1. -/
theorem degree_one_least_energy {ι : Type*} (deg : ι → ℕ+) {w₁ : ℝ} (hw : 0 < w₁)
    {A : ι → ℝ} {Q E : ℝ} (hA : ∀ i, 0 ≤ A i) (hQ : HasSum A Q)
    (hE : HasSum (fun i => ((deg i : ℕ) : ℝ) * w₁ * A i) E) :
    w₁ * Q ≤ E ∧ (E = w₁ * Q ↔ ∀ i, A i = 0 ∨ deg i = 1) := by
  have hlow : ∀ i, w₁ ≤ ((deg i : ℕ) : ℝ) * w₁ := fun i => by
    have : (1 : ℝ) ≤ ((deg i : ℕ) : ℝ) := by exact_mod_cast (deg i).pos
    nlinarith
  obtain ⟨h1, h2⟩ := InternalWaveSpeed.modal_minimum hA hlow hQ hE
  refine ⟨h1, h2.trans (forall_congr' fun i => or_congr Iff.rfl ?_)⟩
  constructor
  · intro h
    have : ((deg i : ℕ) : ℝ) = 1 :=
      mul_right_cancel₀ hw.ne' (show ((deg i : ℕ) : ℝ) * w₁ = 1 * w₁ by linear_combination h)
    exact PNat.coe_eq_one_iff.mp (by exact_mod_cast this)
  · intro h; rw [h]; simp

/-- Instance of `ObjectGeometry.degree_one_least_energy` on the fixed-end interval (c4 (ii)):
`ω_n = nπv/L`, `w = ω₁ = πv/L`. Every value component and every degree. -/
theorem interval_least_energy {ι : Type*} (deg : ι → ℕ+) {v L : ℝ} (hv : 0 < v) (hL : 0 < L)
    {A : ι → ℝ} {Q E : ℝ} (hA : ∀ i, 0 ≤ A i) (hQ : HasSum A Q)
    (hE : HasSum (fun i => ((deg i : ℕ) : ℝ) * (π * v / L) * A i) E) :
    π * v / L * Q ≤ E ∧ (E = π * v / L * Q ↔ ∀ i, A i = 0 ∨ deg i = 1) :=
  degree_one_least_energy deg (by positivity) hA hQ hE

-- GAP (c4 (iii), "GAP for T1" in the specification): every finite-energy datum on the interval
-- with values in V is the energy-norm limit of its modal truncations (completeness of the modes
-- √2 sin(nπξ/L) ⊗ e_k on the energy domain, by the odd extension and Fejér kernels). Not stated in
-- Lean: the energy domain (H¹₀ data with L² velocities) is T1's to fix, and Mathlib at this
-- version has no H¹₀ on an interval. What blocks it, in two parts (CHECK-DRAFT-GENERAL-BATCH-4,
-- OG3): (a) the modes ⊗ a basis of V are a Hilbert basis of L²(K, μ; V): pure mathematics that
-- does not wait on T1 (the odd 2L-periodic extension, with Fejér's theorem or Mathlib's Fourier
-- Hilbert basis on the circle); (b) the energy domain, and the form's closedness and eigenmode
-- relation on it: T1's choice of domain (`full_energy_transform_goal`). With (a), (b) and c3's
-- proof, 𝔮(φ − P_Fφ) = 𝔮(φ) − Σ_F λ_j x_j² → 0 for every finite-energy datum, which is (iii).

end Interval

end ObjectGeometry


/-! ## object-geometry · c6 `circle_modes_general` (G-f′; `space-inertia` c2, 3.4, 3.5;
`space-gravitational-coupling` c2 (i) to (v); `space-charge-coupling` H3) -/

namespace ObjectGeometry

section Circle

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The periodic shift of the interval integral: for every `2π`-periodic `f` and every phase
`θ₀`, `∫₀^{2π} f(θ − θ₀) dθ = ∫₀^{2π} f`. Mathematics (`Function.Periodic.intervalIntegral_add_eq`). -/
lemma integral_shift_two_pi {f : ℝ → ℝ} (hf : Function.Periodic f (2 * π)) (θ₀ : ℝ) :
    ∫ θ in (0 : ℝ)..(2 * π), f (θ - θ₀) = ∫ θ in (0 : ℝ)..(2 * π), f θ := by
  rw [intervalIntegral.integral_comp_sub_right, show (0 : ℝ) - θ₀ = -θ₀ by ring,
    show 2 * π - θ₀ = -θ₀ + 2 * π by ring, hf.intervalIntegral_add_eq (-θ₀) 0, zero_add]

lemma periodic_cos_nat (n : ℕ) : Function.Periodic (fun x => cos (n * x)) (2 * π) := fun x => by
  simp only [mul_add]; exact cos_add_nat_mul_two_pi _ n

lemma periodic_sin_nat (n : ℕ) : Function.Periodic (fun x => sin (n * x)) (2 * π) := fun x => by
  simp only [mul_add]; exact sin_add_nat_mul_two_pi _ n

/-- **c6 (i), the spectrum per component** (G-f′; `Patterns.Analysis.Spectra.periodic_spectrum`
called on every component). For every real inner-product space `V` of values (complete; every
finite-dimensional `V` is an instance), every `λ` and every twice-differentiable `2π`-periodic
`u : ℝ → V` of zero mean with `u″ = −λu` and `u ≠ 0`: `λ = n²` for a positive integer `n`, and
`u(θ) = cos nθ · u(0) + sin nθ · u′(0)/n`. Conversely every `n ≥ 1` and every `a, b ∈ V` give such a
solution at `λ = n²`. So the spectrum of the circle is `{n² : n ≥ 1}` on every component.
DERIVED (mathematics); the circle's Form (IP1, IP2, IP4 on K_I; GP2 to GP4 on K_G; the K_E Form)
is UNTRACED and is not used inside the proof. -/
theorem circle_modes_general_spectrum [CompleteSpace V] :
    (∀ {u u' : ℝ → V} {lam : ℝ}, (∀ x, HasDerivAt u (u' x) x) →
      (∀ x, HasDerivAt u' (-lam • u x) x) → (∀ x, u (x + 2 * π) = u x) →
      ∫ x in (0 : ℝ)..(2 * π), u x = 0 → (∃ x, u x ≠ 0) →
      ∃ n : ℕ, 0 < n ∧ lam = (n : ℝ) ^ 2 ∧
        ∀ x, u x = cos (n * x) • u 0 + sin (n * x) • ((1 / (n : ℝ)) • u' 0)) ∧
    (∀ (n : ℕ) (a b : V), 0 < n →
      (∀ x, HasDerivAt (fun x => cos (n * x) • a + sin (n * x) • b)
        ((n : ℝ) • (-(sin (n * x)) • a + cos (n * x) • b)) x) ∧
      (∀ x, HasDerivAt (fun x => (n : ℝ) • (-(sin (n * x)) • a + cos (n * x) • b))
        (-((n : ℝ) ^ 2) • (cos (n * x) • a + sin (n * x) • b)) x) ∧
      (∀ x, cos (n * (x + 2 * π)) • a + sin (n * (x + 2 * π)) • b = cos (n * x) • a + sin (n * x) • b) ∧
      ∫ x in (0 : ℝ)..(2 * π), (cos (n * x) • a + sin (n * x) • b) = 0) := by
  refine ⟨fun {u u' lam} hu hu' hper hmean hne => ?_, fun n a b hn => ?_⟩
  · have hc : ∀ (v : V) x, HasDerivAt (fun x => inner ℝ v (u x)) (inner ℝ v (u' x)) x :=
      fun v x => by simpa using HasDerivAt.inner ℝ (hasDerivAt_const x v) (hu x)
    have hc' : ∀ (v : V) x, HasDerivAt (fun x => inner ℝ v (u' x)) (-lam * inner ℝ v (u x)) x :=
      fun v x => by simpa [real_inner_smul_right] using HasDerivAt.inner ℝ (hasDerivAt_const x v) (hu' x)
    have hcont : Continuous u := continuous_iff_continuousAt.2 fun x => (hu x).continuousAt
    have hmc : ∀ v : V, ∫ x in (0 : ℝ)..(2 * π), inner ℝ v (u x) = 0 := fun v => by
      have := (innerSL ℝ v).intervalIntegral_comp_comm
        (hcont.intervalIntegrable (μ := MeasureTheory.volume) 0 (2 * π))
      simp only [innerSL_apply_apply] at this
      rw [this, hmean, inner_zero_right]
    obtain ⟨x₀, hx₀⟩ := hne
    obtain ⟨n, hn, hlam, -⟩ := Patterns.Analysis.Spectra.periodic_spectrum (hc (u x₀)) (hc' (u x₀))
      (fun x => by simp only [hper]) (hmc (u x₀)) ⟨x₀, by simpa [real_inner_self_eq_norm_sq] using hx₀⟩
    refine ⟨n, hn, hlam, fun x => ext_inner_left ℝ fun v => ?_⟩
    have hk : (0 : ℝ) < n := by exact_mod_cast hn
    have h := Patterns.Analysis.Spectra.harmonic_classification hk (hc v)
      (fun x => by rw [show -(n : ℝ) ^ 2 = -lam by rw [hlam]]; exact hc' v x) x
    rw [h, inner_add_right, real_inner_smul_right, real_inner_smul_right, real_inner_smul_right]
    ring
  · have hd : ∀ x, HasDerivAt (fun x : ℝ => (n : ℝ) * x) (n : ℝ) x := fun x => by
      simpa using (hasDerivAt_id x).const_mul (n : ℝ)
    refine ⟨fun x => ?_, fun x => ?_, fun x => ?_, ?_⟩
    · have := (((hd x).cos).smul_const a).add (((hd x).sin).smul_const b)
      convert this using 1
      module
    · have := ((((hd x).sin).neg.smul_const a).add (((hd x).cos).smul_const b)).const_smul (n : ℝ)
      convert this using 1
      module
    · rw [show (n : ℝ) * (x + 2 * π) = n * x + n * (2 * π) by ring, cos_add_nat_mul_two_pi,
        sin_add_nat_mul_two_pi]
    · have hn' : ((n : ℤ) : ℝ) = (n : ℝ) := by push_cast; rfl
      rw [intervalIntegral.integral_add, intervalIntegral.integral_smul_const,
        intervalIntegral.integral_smul_const]
      · have h1 : ∫ x in (0 : ℝ)..(2 * π), cos ((n : ℝ) * x) = 0 := by
          have := Patterns.Analysis.Spectra.integral_cos_int_two_pi (n : ℤ)
          rw [hn'] at this
          rw [this]
          exact ite_eq_right_iff.mpr fun h => absurd h (by exact_mod_cast hn.ne')
        have h2 := Patterns.Analysis.Spectra.integral_sin_int_two_pi (n : ℤ)
        rw [hn'] at h2
        rw [h1, h2, zero_smul, zero_smul, add_zero]
      · exact (by fun_prop : Continuous fun x : ℝ => cos (n * x) • a).intervalIntegrable _ _
      · exact (by fun_prop : Continuous fun x : ℝ => sin (n * x) • b).intervalIntegrable _ _

/-- **c6 (ii), the profiles at any phase** (G-f′; `space-inertia` c2 `circle_profiles_any_phase`).
For every phase `θ₀`, every degrees `n, m ≥ 1` and every values `v, w ∈ V`, in `dμ = dθ/(2π)`:
the profiles `√2 cos n(θ − θ₀) ⊗ v` and `√2 sin n(θ − θ₀) ⊗ v` are orthonormal across degrees with
the value space's inner product (`δ_nm ⟨v, w⟩`), every cosine profile is orthogonal to every sine
profile (the sine partner, at every degree, `n = m` included), and both have zero mean.
DERIVED (mathematics; the periodic shift and `Spectra.integral_cc`, `integral_ss`, `integral_cs`).
At `V = ℝ`, `v = w = 1` the first clause, the cosine clause, is `Spectra.profile_overlap` at
`a = b = θ₀` (cited). At `θ₀ = 0`, `V = ℝ`, `v = w = 1`, `n = m` the third clause returns
`Spectra.profiles_orthogonal`. -/
theorem circle_profiles_any_phase (θ₀ : ℝ) {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (v w : V) :
    1 / (2 * π) * ∫ θ in (0 : ℝ)..(2 * π),
      inner ℝ ((√2 * cos (n * (θ - θ₀))) • v) ((√2 * cos (m * (θ - θ₀))) • w) =
        (if n = m then 1 else 0) * inner ℝ v w ∧
    1 / (2 * π) * ∫ θ in (0 : ℝ)..(2 * π),
      inner ℝ ((√2 * sin (n * (θ - θ₀))) • v) ((√2 * sin (m * (θ - θ₀))) • w) =
        (if n = m then 1 else 0) * inner ℝ v w ∧
    1 / (2 * π) * ∫ θ in (0 : ℝ)..(2 * π),
      inner ℝ ((√2 * cos (n * (θ - θ₀))) • v) ((√2 * sin (m * (θ - θ₀))) • w) = 0 ∧
    ∫ θ in (0 : ℝ)..(2 * π), cos (n * (θ - θ₀)) = 0 ∧
    ∫ θ in (0 : ℝ)..(2 * π), sin (n * (θ - θ₀)) = 0 := by
  have h2 : √2 * √2 = (2 : ℝ) := Real.mul_self_sqrt (by norm_num)
  have hπ : (2 * π) ≠ 0 := by positivity
  have key : ∀ (f g : ℝ → ℝ), Function.Periodic (fun x => f x * g x) (2 * π) →
      ∫ θ in (0 : ℝ)..(2 * π), inner ℝ ((√2 * f (θ - θ₀)) • v) ((√2 * g (θ - θ₀)) • w) =
        2 * inner ℝ v w * ∫ θ in (0 : ℝ)..(2 * π), f θ * g θ := fun f g hp => by
    have e : (fun θ => inner ℝ ((√2 * f (θ - θ₀)) • v) ((√2 * g (θ - θ₀)) • w)) =
        fun θ => 2 * inner ℝ v w * ((fun x => f x * g x) (θ - θ₀)) := by
      funext θ
      simp only [real_inner_smul_left, real_inner_smul_right]
      linear_combination (f (θ - θ₀) * (g (θ - θ₀) * inner ℝ v w)) * h2
    rw [e, intervalIntegral.integral_const_mul, integral_shift_two_pi hp]
  have hcn := periodic_cos_nat n
  have hsn := periodic_sin_nat n
  have hcm := periodic_cos_nat m
  have hsm := periodic_sin_nat m
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [key (fun x => cos (n * x)) (fun x => cos (m * x)) (hcn.mul hcm),
      Patterns.Analysis.Spectra.integral_cc hn hm]
    split_ifs
    · field_simp
    · simp
  · rw [key (fun x => sin (n * x)) (fun x => sin (m * x)) (hsn.mul hsm),
      Patterns.Analysis.Spectra.integral_ss hn hm]
    split_ifs
    · field_simp
    · simp
  · rw [key (fun x => cos (n * x)) (fun x => sin (m * x)) (hcn.mul hsm),
      Patterns.Analysis.Spectra.integral_cs n m]
    ring
  · rw [integral_shift_two_pi hcn]
    have h1 := Patterns.Analysis.Spectra.integral_cos_int_two_pi (n : ℤ)
    rw [ite_eq_right_iff.mpr fun h => absurd h (by exact_mod_cast hn.ne')] at h1
    exact_mod_cast h1
  · rw [integral_shift_two_pi hsn]
    exact_mod_cast Patterns.Analysis.Spectra.integral_sin_int_two_pi (n : ℤ)

/-- **c6 (ii), the still points** (2.2: "The n-th standing wave has 2n still points"). For every
phase `θ₀` and degree `n ≥ 1`, the profile `cos n(θ − θ₀)` vanishes exactly at
`θ₀ + (2j + 1)π/(2n)`, `j ∈ ℤ`; within one turn `[θ₀, θ₀ + 2π)` exactly at `j = 0, …, 2n − 1`.
DERIVED (mathematics). -/
theorem circle_profile_zeros (θ₀ : ℝ) {n : ℕ} (hn : 0 < n) (θ : ℝ) :
    (cos (n * (θ - θ₀)) = 0 ↔ ∃ j : ℤ, θ = θ₀ + (2 * j + 1) * π / (2 * n)) ∧
    (θ₀ ≤ θ → θ < θ₀ + 2 * π →
      (cos (n * (θ - θ₀)) = 0 ↔ ∃ j : ℕ, j < 2 * n ∧ θ = θ₀ + (2 * j + 1) * π / (2 * n))) := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have iff1 : cos (n * (θ - θ₀)) = 0 ↔ ∃ j : ℤ, θ = θ₀ + (2 * j + 1) * π / (2 * n) := by
    rw [Real.cos_eq_zero_iff]
    constructor
    · rintro ⟨k, hk⟩
      refine ⟨k, ?_⟩
      field_simp
      linarith
    · rintro ⟨k, hk⟩
      refine ⟨k, ?_⟩
      rw [hk]
      field_simp
      ring
  refine ⟨iff1, fun h1 h2 => ?_⟩
  rw [iff1]
  have hc : 0 < π / (2 * n) := by positivity
  constructor
  · rintro ⟨k, hk⟩
    have e : θ - θ₀ = (2 * k + 1) * (π / (2 * n)) := by rw [hk]; ring
    have a1 : (0 : ℝ) ≤ 2 * k + 1 := by
      by_contra hneg
      push Not at hneg
      nlinarith
    have a2 : (2 * k + 1 : ℝ) < 4 * n := by
      by_contra hneg
      push Not at hneg
      have : (4 * n) * (π / (2 * n)) = 2 * π := by field_simp; ring
      nlinarith
    have b1 : (0 : ℤ) ≤ 2 * k + 1 := by exact_mod_cast a1
    have b2 : 2 * k + 1 < 4 * (n : ℤ) := by exact_mod_cast a2
    refine ⟨k.toNat, by omega, ?_⟩
    rw [hk]
    have : ((k.toNat : ℕ) : ℝ) = (k : ℝ) := by exact_mod_cast Int.toNat_of_nonneg (by omega)
    rw [this]
  · rintro ⟨j, -, hj⟩
    exact ⟨j, by rw [hj]; push_cast; ring⟩

/-- Instance of `ObjectGeometry.degree_one_least_energy` on the circle (c6 (iii): "`modal_minimum`
(w = degree one) apply"). On a circle of rate `ν` at a constant tide `F > 0` (`F = 1` on K_I and
K_E), every mode of degree `n ≥ 1` (any value component, either profile, any phase) has frequency
`n·ν√F`; for every family of nonnegative modal actions with total `Q` and energy `E`:
`ν√F·Q ≤ E`, with equality exactly when all action sits in degree one. -/
theorem circle_least_energy {ι : Type*} (deg : ι → ℕ+) {ν F : ℝ} (hν : 0 < ν) (hF : 0 < F)
    {A : ι → ℝ} {Q E : ℝ} (hA : ∀ i, 0 ≤ A i) (hQ : HasSum A Q)
    (hE : HasSum (fun i => ((deg i : ℕ) : ℝ) * (ν * √F) * A i) E) :
    ν * √F * Q ≤ E ∧ (E = ν * √F * Q ↔ ∀ i, A i = 0 ∨ deg i = 1) :=
  degree_one_least_energy deg (mul_pos hν (Real.sqrt_pos.2 hF)) hA hQ hE

/-- **c6 (iii), the form's pairing of the modes** (G-f′; the circle's counterpart of the second
clause of `fixed_end_interval_fields`, so that c6 (iii) carries the same fields as c4 (ii)). For
every phase `θ₀`, every degrees `n, m ≥ 1` and every values `v, w ∈ V`, in `dμ = dθ/(2π)`: the
turn derivatives of the sine profiles `√2 sin n(θ − θ₀) ⊗ v`, that is `√2 n cos n(θ − θ₀) ⊗ v`,
pair to `n²δ_nm⟨v, w⟩`; likewise the turn derivatives of the cosine profiles,
`−√2 n sin n(θ − θ₀) ⊗ v`. So the form `∫‖u_θ‖² dμ` (eigenvalues `n²`, c6 (i)) pairs the modes
among themselves to `n²δ_nm⟨v, w⟩`; that each mode is an eigenmode against every datum of the
energy domain, and the completeness of the family, wait on T1 and (v). DERIVED (mathematics; the
first and second clauses of `circle_profiles_any_phase`). -/
theorem circle_form_pairing (θ₀ : ℝ) {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (v w : V) :
    1 / (2 * π) * ∫ θ in (0 : ℝ)..(2 * π),
      inner ℝ ((√2 * ((n : ℝ) * cos (n * (θ - θ₀)))) • v)
        ((√2 * ((m : ℝ) * cos (m * (θ - θ₀)))) • w) =
      (if n = m then ((n : ℝ) ^ 2) else 0) * inner ℝ v w ∧
    1 / (2 * π) * ∫ θ in (0 : ℝ)..(2 * π),
      inner ℝ ((√2 * (-((n : ℝ) * sin (n * (θ - θ₀))))) • v)
        ((√2 * (-((m : ℝ) * sin (m * (θ - θ₀))))) • w) =
      (if n = m then ((n : ℝ) ^ 2) else 0) * inner ℝ v w := by
  have h := circle_profiles_any_phase θ₀ hn hm v w
  refine ⟨?_, ?_⟩
  · have e : (fun θ => inner ℝ ((√2 * ((n : ℝ) * cos (n * (θ - θ₀)))) • v)
        ((√2 * ((m : ℝ) * cos (m * (θ - θ₀)))) • w)) =
        fun θ => ((n : ℝ) * m) * inner ℝ ((√2 * cos (n * (θ - θ₀))) • v)
          ((√2 * cos (m * (θ - θ₀))) • w) := by
      funext θ; simp only [real_inner_smul_left, real_inner_smul_right]; ring
    rw [e, intervalIntegral.integral_const_mul, mul_left_comm, h.1]
    split_ifs with hnm
    · subst hnm; ring
    · ring
  · have e : (fun θ => inner ℝ ((√2 * (-((n : ℝ) * sin (n * (θ - θ₀))))) • v)
        ((√2 * (-((m : ℝ) * sin (m * (θ - θ₀))))) • w)) =
        fun θ => ((n : ℝ) * m) * inner ℝ ((√2 * sin (n * (θ - θ₀))) • v)
          ((√2 * sin (m * (θ - θ₀))) • w) := by
      funext θ; simp only [real_inner_smul_left, real_inner_smul_right]; ring
    rw [e, intervalIntegral.integral_const_mul, mul_left_comm, h.2.1]
    split_ifs with hnm
    · subst hnm; ring
    · ring

/-- The energy of one real modal coordinate, `p²/(2κ) + κω²x²/2` (the circle's Form, UNTRACED). -/
noncomputable def modeEnergy (κ ω x p : ℝ) : ℝ := p ^ 2 / (2 * κ) + κ * ω ^ 2 * x ^ 2 / 2

/-- The energy of a circle wave with values in `V`, from its momentum density `π` and its turn
derivative `u_θ`: `(1/2π)∫(‖π‖²/(2κ) + κν²F‖u_θ‖²/2) dθ` (the K_G form at a constant tide `F`;
`F = 1` on K_I and K_E). -/
noncomputable def circleEnergy (κ ν F : ℝ) (π' uθ : ℝ → V) : ℝ :=
  1 / (2 * π) * ∫ θ in (0 : ℝ)..(2 * π), (‖π' θ‖ ^ 2 / (2 * κ) + κ * ν ^ 2 * F * ‖uθ θ‖ ^ 2 / 2)

/-- **c6 (iv), scaling and the least positive action** (G-f′; K-E.6, K-I.7, K-G.7). For every
`d`: `(u, π) ↦ d(u, π)` multiplies the wave's energy by `d²`, every modal energy by `d²`, and every
modal action `E_j/ω_j` (hence every total of them) by `d²`. For every `κ > 0`, every family of
positive frequencies on a nonempty index: every positive action `Q` is the action of a wave (one
mode), so the positive actions are exactly `(0, ∞)`, their infimum is `0` and none is least.
DERIVED (mathematics) on the Form (UNTRACED). -/
theorem circle_scaling {ι : Type*} (κ ν F : ℝ) (ω : ι → ℝ) :
    (∀ (d : ℝ) (π' uθ : ℝ → V),
      circleEnergy κ ν F (fun θ => d • π' θ) (fun θ => d • uθ θ) = d ^ 2 * circleEnergy κ ν F π' uθ) ∧
    (∀ (d : ℝ) (x p : ι → ℝ) (E Q : ℝ),
      HasSum (fun j => modeEnergy κ (ω j) (x j) (p j)) E →
      HasSum (fun j => modeEnergy κ (ω j) (x j) (p j) / ω j) Q →
      HasSum (fun j => modeEnergy κ (ω j) (d * x j) (d * p j)) (d ^ 2 * E) ∧
      HasSum (fun j => modeEnergy κ (ω j) (d * x j) (d * p j) / ω j) (d ^ 2 * Q)) ∧
    (0 < κ → (∀ j, 0 < ω j) → Nonempty ι →
      {Q : ℝ | 0 < Q ∧ ∃ x p : ι → ℝ,
        HasSum (fun j => modeEnergy κ (ω j) (x j) (p j) / ω j) Q} = Set.Ioi 0 ∧
      sInf {Q : ℝ | 0 < Q ∧ ∃ x p : ι → ℝ,
        HasSum (fun j => modeEnergy κ (ω j) (x j) (p j) / ω j) Q} = 0 ∧
      ¬ ∃ Q₀, IsLeast {Q : ℝ | 0 < Q ∧ ∃ x p : ι → ℝ,
        HasSum (fun j => modeEnergy κ (ω j) (x j) (p j) / ω j) Q} Q₀) := by
  have hm : ∀ d ω x p, modeEnergy κ ω (d * x) (d * p) = d ^ 2 * modeEnergy κ ω x p := by
    intro d ω x p; unfold modeEnergy; ring
  refine ⟨fun d π' uθ => ?_, fun d x p E Q hE hQ => ⟨?_, ?_⟩, fun hκ hω hne => ?_⟩
  · unfold circleEnergy
    simp only [norm_smul, mul_pow, Real.norm_eq_abs, sq_abs]
    rw [show (fun θ => d ^ 2 * ‖π' θ‖ ^ 2 / (2 * κ) + κ * ν ^ 2 * F * (d ^ 2 * ‖uθ θ‖ ^ 2) / 2) =
      fun θ => d ^ 2 * (‖π' θ‖ ^ 2 / (2 * κ) + κ * ν ^ 2 * F * ‖uθ θ‖ ^ 2 / 2) by funext θ; ring,
      intervalIntegral.integral_const_mul]
    ring
  · simp only [hm]; exact hE.mul_left _
  · simp only [hm, mul_div_assoc]; exact hQ.mul_left _
  · classical
    obtain ⟨j₀⟩ := hne
    have hset : {Q : ℝ | 0 < Q ∧ ∃ x p : ι → ℝ,
        HasSum (fun j => modeEnergy κ (ω j) (x j) (p j) / ω j) Q} = Set.Ioi 0 := by
      ext Q
      refine ⟨fun h => h.1, fun hQ => ⟨hQ, ?_⟩⟩
      have hQ' : (0 : ℝ) < Q := hQ
      refine ⟨(Pi.single j₀ (√(2 * Q / (κ * ω j₀))) : ι → ℝ), 0, ?_⟩
      have hval : modeEnergy κ (ω j₀) ((Pi.single j₀ (√(2 * Q / (κ * ω j₀))) : ι → ℝ) j₀)
          ((0 : ι → ℝ) j₀) / ω j₀ = Q := by
        have hpos : 0 ≤ 2 * Q / (κ * ω j₀) := by have := hω j₀; positivity
        simp only [Pi.single_eq_same, Pi.zero_apply, modeEnergy]
        rw [Real.sq_sqrt hpos]
        have := (hω j₀).ne'
        have := hκ.ne'
        field_simp
        ring
      have hs := hasSum_single (f := fun j => modeEnergy κ (ω j)
        ((Pi.single j₀ (√(2 * Q / (κ * ω j₀))) : ι → ℝ) j) ((0 : ι → ℝ) j) / ω j) j₀
        (fun j hj => by simp [modeEnergy, Pi.single_eq_of_ne hj])
      rw [hval] at hs
      exact hs
    refine ⟨hset, by rw [hset, csInf_Ioi], ?_⟩
    rintro ⟨Q₀, hQ₀, hlow⟩
    rw [hset] at hQ₀ hlow
    have h0 : (0 : ℝ) < Q₀ := Set.mem_Ioi.mp hQ₀
    have := hlow (Set.mem_Ioi.mpr (half_pos h0))
    linarith

-- GAP (c6 (v), "GAP for T1" in the specification: the circle's form of
-- `full_energy_transform_goal`): completeness of the modes √2 cos nθ ⊗ e_k, √2 sin nθ ⊗ e_k on the
-- energy domain, that is, every finite-energy periodic zero-mean datum with values in V has
-- E = Σ modal energies and is the energy-norm limit of its truncations. Not stated in Lean: the
-- energy domain (H¹ periodic data with L² velocities) is T1's to fix, and Mathlib at this version
-- has no H¹ on the circle. On file for continuously differentiable data and V = ℝ:
-- `Pilot.Closed.inertia_modal_identification_goal_closed` (Parseval with the derivative); the
-- vector case for such data is that statement summed over an orthonormal basis of V (not drafted
-- here). What blocks the finite-energy statement, in two parts (CHECK-DRAFT-GENERAL-BATCH-4,
-- OG3): (a) the L² completeness of the modes ⊗ a basis of V: pure mathematics that does not wait
-- on T1 (Mathlib's Fourier Hilbert basis of L² on the circle); (b) the energy domain, and the
-- form's closedness and eigenmode relation on it: T1's choice of domain. With (a), (b) and c3's
-- proof, (v) follows as (iii) does on the interval.

end Circle

end ObjectGeometry

/-! ## object-granularity · c1 `granularity_two_form_period` (2.3; 3.3 (i); PR6 G2;
GRN-41, GRN-44) -/

namespace ObjectGranularity

open Complex

section TwoForm

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- The chart of the projective line through an orthonormal pair `(u₀, v₀)`:
`U(θ, φ) = cos(θ/2) u₀ + e^{iφ} sin(θ/2) v₀`, a unit vector of the line for every `(θ, φ)`. -/
noncomputable def lineChart (u₀ v₀ : E) (θ φ : ℝ) : E :=
  ((Real.cos (θ / 2) : ℝ) : ℂ) • u₀ + (exp (φ * I) * ((Real.sin (θ / 2) : ℝ) : ℂ)) • v₀

/-- `∂_θU`. -/
noncomputable def lineChartθ (u₀ v₀ : E) (θ φ : ℝ) : E :=
  ((-(Real.sin (θ / 2) / 2) : ℝ) : ℂ) • u₀ + (exp (φ * I) * ((Real.cos (θ / 2) / 2 : ℝ) : ℂ)) • v₀

/-- `∂_φU`. -/
noncomputable def lineChartφ (v₀ : E) (θ φ : ℝ) : E :=
  (exp (φ * I) * I * ((Real.sin (θ / 2) : ℝ) : ℂ)) • v₀

/-- The component of the two-form `𝖦_Q` in the chart, `(𝖦_Q)_{θφ} = 2Q Im[(∂_θU)†∂_φU]`
(3.3 (i), GRN-41; G05 to G14). -/
noncomputable def lineDensity (Q : ℝ) (u₀ v₀ : E) (θ φ : ℝ) : ℝ :=
  2 * Q * (inner ℂ (lineChartθ u₀ v₀ θ φ) (lineChartφ v₀ θ φ)).im

/-- **c1 (ii) `granularity_two_form_period`** (object-granularity 2.3, 3.3 (i); PR6 G2: "Proof
to write: the tensor 𝖦_Q itself (G05–G14)"; GRN-44). For every complex inner-product space `E`
(`ℂ^D`, every `D ≥ 2`, is an instance), every `Q` (every `Q > 0` of the leaf, and every other real
`Q`), every orthonormal pair `(u₀, v₀)` (every projective line of `P(E)` is spanned by one, see
`every_line_has_a_chart`), the chart `U(θ, φ) = cos(θ/2)u₀ + e^{iφ}sin(θ/2)v₀` of that line:
(a) takes unit values; (b) has `∂_θU`, `∂_φU` as written; (c) the component of `𝖦_Q` in it is
`2Q Im[(∂_θU)†∂_φU] = (Q/2) sin θ` at every `(θ, φ)`; (d) the period over the line,
`∫₀^{2π}∫₀^π (𝖦_Q)_{θφ} dθ dφ`, is `2πQ` (a call of `sphere_period`): the integral of 𝖦_Q over
the line, taken in the chart, which is one-to-one off the poles (`lineChart_injective`) and covers
the line (e); (e) the chart covers the line:
every unit vector of `span{u₀, v₀}` is `e^{iχ}U(θ, φ)` for some `χ`, some `θ ∈ [0, π]`, some `φ`.
No unitary is needed: the pair is arbitrary, so every line is covered at once. DERIVED
(mathematics). The leaf `Σ|b_j|² = Q` with `b = √Q e^{−iχ}u` and `Θ = −Im(b†db)` are GRN-41's
(DERIVED in G1); the whole leaves `Q = n s` are the axiom's (C-LIFT, AXIOM), not used here. -/
theorem granularity_two_form_period (Q : ℝ) {u₀ v₀ : E} (hu : ‖u₀‖ = 1) (hv : ‖v₀‖ = 1)
    (huv : inner ℂ u₀ v₀ = 0) :
    (∀ θ φ, ‖lineChart u₀ v₀ θ φ‖ = 1) ∧
    (∀ θ φ, HasDerivAt (fun θ => lineChart u₀ v₀ θ φ) (lineChartθ u₀ v₀ θ φ) θ) ∧
    (∀ θ φ, HasDerivAt (fun φ => lineChart u₀ v₀ θ φ) (lineChartφ v₀ θ φ) φ) ∧
    (∀ θ φ, lineDensity Q u₀ v₀ θ φ = Q / 2 * Real.sin θ) ∧
    (∫ φ in (0 : ℝ)..(2 * π), ∫ θ in (0 : ℝ)..π, lineDensity Q u₀ v₀ θ φ) = 2 * π * Q ∧
    (∀ w ∈ Submodule.span ℂ ({u₀, v₀} : Set E), ‖w‖ = 1 →
      ∃ χ θ φ : ℝ, θ ∈ Set.Icc 0 π ∧ w = exp (χ * I) • lineChart u₀ v₀ θ φ) := by
  have hvu : inner ℂ v₀ u₀ = 0 := by rw [← inner_conj_symm, huv, map_zero]
  have huu : inner ℂ u₀ u₀ = (1 : ℂ) := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
  have hvv : inner ℂ v₀ v₀ = (1 : ℂ) := by rw [inner_self_eq_norm_sq_to_K, hv]; simp
  have hexp : ∀ φ : ℝ, (starRingEnd ℂ) (exp (φ * I)) * exp (φ * I) = 1 := fun φ => by
    rw [← Complex.exp_conj, map_mul, conj_ofReal, conj_I, ← Complex.exp_add]
    rw [show (φ : ℂ) * -I + φ * I = 0 by ring, Complex.exp_zero]
  -- the inner product of two vectors of the line, in coordinates
  have pair : ∀ a b c d : ℂ, inner ℂ (a • u₀ + b • v₀) (c • u₀ + d • v₀) =
      (starRingEnd ℂ) a * c + (starRingEnd ℂ) b * d := fun a b c d => by
    simp only [inner_add_left, inner_add_right, inner_smul_left, inner_smul_right, huu, hvv, huv,
      hvu]
    ring
  have hdens : ∀ θ φ, lineDensity Q u₀ v₀ θ φ = Q / 2 * Real.sin θ := fun θ φ => by
    have e : lineChartφ v₀ θ φ = (0 : ℂ) • u₀ + (exp (φ * I) * I * ((Real.sin (θ / 2) : ℝ) : ℂ)) • v₀ := by
      simp [lineChartφ]
    unfold lineDensity
    rw [e, lineChartθ, pair]
    have h1 : (starRingEnd ℂ) (exp (φ * I) * ((Real.cos (θ / 2) / 2 : ℝ) : ℂ)) *
        (exp (φ * I) * I * ((Real.sin (θ / 2) : ℝ) : ℂ)) =
        ((starRingEnd ℂ) (exp (φ * I)) * exp (φ * I)) * I *
          ((Real.cos (θ / 2) / 2 * Real.sin (θ / 2) : ℝ) : ℂ) := by
      rw [map_mul, conj_ofReal]; push_cast; ring
    rw [h1, hexp, mul_zero, zero_add, one_mul, mul_comm I, Complex.mul_I_im, ofReal_re]
    have h2 : Real.sin θ = 2 * Real.sin (θ / 2) * Real.cos (θ / 2) := by
      rw [← Real.sin_two_mul]; ring_nf
    rw [h2]; ring
  refine ⟨fun θ φ => ?_, fun θ φ => ?_, fun θ φ => ?_, hdens, ?_, fun w hw hw1 => ?_⟩
  · -- (a) unit values
    have h := pair ((Real.cos (θ / 2) : ℝ) : ℂ) (exp (φ * I) * ((Real.sin (θ / 2) : ℝ) : ℂ))
      ((Real.cos (θ / 2) : ℝ) : ℂ) (exp (φ * I) * ((Real.sin (θ / 2) : ℝ) : ℂ))
    rw [← lineChart] at h
    have h1 : inner ℂ (lineChart u₀ v₀ θ φ) (lineChart u₀ v₀ θ φ) = 1 := by
      rw [h, map_mul, conj_ofReal, conj_ofReal,
        show (starRingEnd ℂ) (exp (φ * I)) * ((Real.sin (θ / 2) : ℝ) : ℂ) *
          (exp (φ * I) * ((Real.sin (θ / 2) : ℝ) : ℂ)) =
          ((starRingEnd ℂ) (exp (φ * I)) * exp (φ * I)) * ((Real.sin (θ / 2) ^ 2 : ℝ) : ℂ) by
            push_cast; ring, hexp, one_mul,
        show ((Real.cos (θ / 2) : ℝ) : ℂ) * ((Real.cos (θ / 2) : ℝ) : ℂ) =
          ((Real.cos (θ / 2) ^ 2 : ℝ) : ℂ) by push_cast; ring, ← ofReal_add,
        Real.cos_sq_add_sin_sq, ofReal_one]
    have h2 : ‖lineChart u₀ v₀ θ φ‖ ^ 2 = 1 := by
      rw [norm_sq_eq_re_inner (𝕜 := ℂ), h1]; simp
    have hn := norm_nonneg (lineChart u₀ v₀ θ φ)
    nlinarith [h2]
  · -- (b) ∂_θ
    have hc : HasDerivAt (fun θ : ℝ => ((Real.cos (θ / 2) : ℝ) : ℂ)) ((-(Real.sin (θ / 2) / 2) : ℝ)) θ := by
      have := ((hasDerivAt_id θ).div_const 2).cos
      exact (this.congr_deriv (by simp; ring)).ofReal_comp
    have hs : HasDerivAt (fun θ : ℝ => ((Real.sin (θ / 2) : ℝ) : ℂ)) ((Real.cos (θ / 2) / 2 : ℝ)) θ := by
      have := ((hasDerivAt_id θ).div_const 2).sin
      exact (this.congr_deriv (by simp [div_eq_mul_inv])).ofReal_comp
    have := (hc.smul_const u₀).add ((hs.const_mul (exp (φ * I))).smul_const v₀)
    exact this
  · -- (c) ∂_φ
    have he : HasDerivAt (fun φ : ℝ => exp (φ * I)) (exp (φ * I) * I) φ := by
      have := ((hasDerivAt_id φ).ofReal_comp.mul_const I).cexp
      simpa using this
    have := (hasDerivAt_const φ (((Real.cos (θ / 2) : ℝ) : ℂ) • u₀)).add
      ((he.mul_const ((Real.sin (θ / 2) : ℝ) : ℂ)).smul_const v₀)
    rw [zero_add] at this
    exact this
  · -- (d) the period: a call of `sphere_period`
    simp only [hdens]
    exact CollapseFromObservation.sphere_period Q
  · -- (e) the chart covers the line
    obtain ⟨a, b, rfl⟩ := Submodule.mem_span_pair.mp hw
    have hab : ‖a‖ ^ 2 + ‖b‖ ^ 2 = 1 := by
      have h := pair a b a b
      rw [inner_self_eq_norm_sq_to_K, hw1] at h
      have e1 : (starRingEnd ℂ) a * a = ((‖a‖ ^ 2 : ℝ) : ℂ) := by
        rw [conj_mul']; push_cast; ring
      have e2 : (starRingEnd ℂ) b * b = ((‖b‖ ^ 2 : ℝ) : ℂ) := by
        rw [conj_mul']; push_cast; ring
      rw [e1, e2] at h
      have : (((‖a‖ ^ 2 + ‖b‖ ^ 2 : ℝ)) : ℂ) = ((1 : ℝ) : ℂ) := by push_cast at h ⊢; rw [← h]; simp
      exact_mod_cast this
    have ha1 : ‖a‖ ≤ 1 := by nlinarith [norm_nonneg a, norm_nonneg b]
    have ha0 := norm_nonneg a
    refine ⟨arg a, 2 * Real.arccos ‖a‖, arg b - arg a,
      ⟨by have := Real.arccos_nonneg ‖a‖; linarith,
        by have := Real.arccos_le_pi_div_two.mpr ha0; linarith⟩, ?_⟩
    have hcos : Real.cos (2 * Real.arccos ‖a‖ / 2) = ‖a‖ := by
      rw [show 2 * Real.arccos ‖a‖ / 2 = Real.arccos ‖a‖ by ring]
      exact Real.cos_arccos (by linarith) ha1
    have hsin : Real.sin (2 * Real.arccos ‖a‖ / 2) = ‖b‖ := by
      rw [show 2 * Real.arccos ‖a‖ / 2 = Real.arccos ‖a‖ by ring, Real.sin_arccos,
        show 1 - ‖a‖ ^ 2 = ‖b‖ ^ 2 by linarith, Real.sqrt_sq (norm_nonneg b)]
    simp only [lineChart, hcos, hsin, smul_add, smul_smul]
    congr 1
    · congr 1
      rw [mul_comm]; exact (norm_mul_exp_arg_mul_I a).symm
    · congr 1
      rw [← mul_assoc, ← Complex.exp_add, show (arg a : ℂ) * I + ((arg b - arg a : ℝ) : ℂ) * I = arg b * I by
        push_cast; ring, mul_comm]
      exact (norm_mul_exp_arg_mul_I b).symm

/-- **c1 (ii), the chart is one-to-one off the poles** (the step the card's pseudo code names).
For every complex inner-product space `E` and every orthonormal pair: if
`U(θ, φ) = e^{iχ}U(θ′, φ′)` with `θ, θ′ ∈ (0, π)`, then `θ = θ′`, `e^{iφ} = e^{iφ′}` and
`e^{iχ} = 1`. With `granularity_two_form_period` (e), the chart is a bijection from
`(0, π) × [0, 2π)` onto the line without its two poles, a set of measure zero, so the chart
integral `2πQ` is the integral over the line. DERIVED (mathematics). -/
theorem lineChart_injective {u₀ v₀ : E} (hu : ‖u₀‖ = 1) (hv : ‖v₀‖ = 1)
    (huv : inner ℂ u₀ v₀ = 0) {θ θ' φ φ' χ : ℝ} (hθ : θ ∈ Set.Ioo 0 π)
    (hθ' : θ' ∈ Set.Ioo 0 π)
    (h : lineChart u₀ v₀ θ φ = Complex.exp (χ * Complex.I) • lineChart u₀ v₀ θ' φ') :
    θ = θ' ∧ Complex.exp (φ * Complex.I) = Complex.exp (φ' * Complex.I) ∧
      Complex.exp (χ * Complex.I) = 1 := by
  have hvu : inner ℂ v₀ u₀ = 0 := by rw [← inner_conj_symm, huv, map_zero]
  have huu : inner ℂ u₀ u₀ = (1 : ℂ) := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
  have hvv : inner ℂ v₀ v₀ = (1 : ℂ) := by rw [inner_self_eq_norm_sq_to_K, hv]; simp
  have h1 := congrArg (fun w => inner ℂ u₀ w) h
  have h2 := congrArg (fun w => inner ℂ v₀ w) h
  simp only [lineChart, smul_add, smul_smul, inner_add_right,
    inner_smul_right, huu, hvv, huv, hvu, mul_one, mul_zero, add_zero, zero_add] at h1 h2
  have hc : 0 < Real.cos (θ / 2) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hθ.1, Real.pi_pos], by linarith [hθ.2]⟩
  have hc' : 0 < Real.cos (θ' / 2) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hθ'.1, Real.pi_pos], by linarith [hθ'.2]⟩
  have hs : 0 < Real.sin (θ / 2) :=
    Real.sin_pos_of_pos_of_lt_pi (by linarith [hθ.1]) (by linarith [hθ.2, Real.pi_pos])
  have hn := congrArg norm h1
  simp only [norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul, Complex.norm_real,
    Real.norm_eq_abs, abs_of_pos hc, abs_of_pos hc'] at hn
  have hhalf : θ / 2 = θ' / 2 :=
    Real.injOn_cos ⟨by linarith [hθ.1], by linarith [hθ.2, Real.pi_pos]⟩
      ⟨by linarith [hθ'.1], by linarith [hθ'.2, Real.pi_pos]⟩ hn
  have hθθ : θ = θ' := by linarith
  subst hθθ
  have hc0 : ((Real.cos (θ / 2) : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hc.ne'
  have hs0 : ((Real.sin (θ / 2) : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hs.ne'
  have hχ1 : Complex.exp (χ * Complex.I) = 1 := by
    have : Complex.exp (χ * Complex.I) * ((Real.cos (θ / 2) : ℝ) : ℂ) =
        1 * ((Real.cos (θ / 2) : ℝ) : ℂ) := by rw [one_mul]; exact h1.symm
    exact mul_right_cancel₀ hc0 this
  refine ⟨rfl, ?_, hχ1⟩
  rw [hχ1, one_mul] at h2
  exact mul_right_cancel₀ hs0 h2

/-- **c1 (i), first half: the exterior derivative of the canonical one-form.** For every complex
inner-product space `E`, every real normed space `F` of chart coordinates (any dimension;
`2(D − 1)` for a chart of `ℂP^{D−1}`), every map `b : F → E` that is `C²` at the point `p` only (a
chart on an open set, lifted to the leaf, is such a map at each of its points) and every two
coordinate directions `v_A`, `v_B`, with `Θ_v(q) = −Im⟪b(q), ∂_v b(q)⟫` (`Θ = −Im(b†db)`, GRN-41):
`−(∂_AΘ_B − ∂_BΘ_A) = 2 Im⟪∂_A b, ∂_B b⟫` at `p`. DERIVED (mathematics; the symmetry of the second
derivative of a map `C²` at a point). -/
theorem canonical_form_exterior_derivative {b : F → E} {p : F} (hb : ContDiffAt ℝ 2 b p)
    (vA vB : F) :
    -(fderiv ℝ (fun q => -(inner ℂ (b q) (fderiv ℝ b q vB)).im) p vA -
        fderiv ℝ (fun q => -(inner ℂ (b q) (fderiv ℝ b q vA)).im) p vB) =
      2 * (inner ℂ (fderiv ℝ b p vA) (fderiv ℝ b p vB)).im := by
  have hb1 : DifferentiableAt ℝ b p := hb.differentiableAt (by norm_num)
  have hfd : DifferentiableAt ℝ (fderiv ℝ b) p :=
    (hb.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  have hg : ∀ v : F, HasFDerivAt (fun q => fderiv ℝ b q v)
      ((fderiv ℝ (fderiv ℝ b) p).flip v) p := fun v => by
    have := hfd.hasFDerivAt.clm_apply (hasFDerivAt_const v p)
    simpa using this
  have hΘ : ∀ v w : F, fderiv ℝ (fun q => -(inner ℂ (b q) (fderiv ℝ b q v)).im) p w =
      -(inner ℂ (b p) (fderiv ℝ (fderiv ℝ b) p w v) +
        inner ℂ (fderiv ℝ b p w) (fderiv ℝ b p v)).im := fun v w => by
    have hin := hb1.hasFDerivAt.inner ℂ (hg v)
    have h : HasFDerivAt (fun q => -(inner ℂ (b q) (fderiv ℝ b q v)).im) _ p :=
      (Complex.imCLM.hasFDerivAt.comp p hin).neg
    rw [h.fderiv]
    simp [fderivInnerCLM_apply]
  have hs := hb.isSymmSndFDerivAt (n := 2) (by simp)
  rw [hΘ, hΘ, hs vB vA]
  have hc : (inner ℂ (fderiv ℝ b p vB) (fderiv ℝ b p vA)).im =
      -(inner ℂ (fderiv ℝ b p vA) (fderiv ℝ b p vB)).im := by
    rw [← inner_conj_symm, Complex.conj_im]
  simp only [Complex.add_im, hc]
  ring

/-- Instance of `ObjectGranularity.canonical_form_exterior_derivative` at `F = ℝ × ℝ` (the drafted
form, kept): every map from ℝ × ℝ, C² on all of ℝ × ℝ; every chart of any dimension, C² at the
point, is `canonical_form_exterior_derivative`'s. -/
theorem canonical_form_exterior_derivative_R2 {b : ℝ × ℝ → E} (hb : ContDiff ℝ 2 b)
    (p vA vB : ℝ × ℝ) :
    -(fderiv ℝ (fun q => -(inner ℂ (b q) (fderiv ℝ b q vB)).im) p vA -
        fderiv ℝ (fun q => -(inner ℂ (b q) (fderiv ℝ b q vA)).im) p vB) =
      2 * (inner ℂ (fderiv ℝ b p vA) (fderiv ℝ b p vB)).im :=
  canonical_form_exterior_derivative hb.contDiffAt vA vB

/-- **c1 (i), second half: the form descends.** For every `Q ≥ 0`, every phase `z` with `|z| = 1`
(`e^{−iχ}`), every unit vector `u` and every two tangent vectors `u_A`, `u_B` of the unit sphere at
`u` (`Re⟪u, u_A⟫ = Re⟪u, u_B⟫ = 0`), and every real `c_A`, `c_B` (the phase's derivatives `∂χ`):
with `∂b = √Q z (∂u − i ∂χ u)` (the derivative of `b = √Q e^{−iχ}u`, `lift_derivative`):
`Im⟪∂_A b, ∂_B b⟫ = Q Im⟪u_A, u_B⟫`. The phase and its derivatives drop out, so `−dΘ` on the
leaf is `𝖦_Q`, `(𝖦_Q)_{AB} = 2Q Im[(∂_A u)†∂_B u]`, a form on `ℂP^{D−1}`. DERIVED (mathematics). -/
theorem two_form_descends {Q : ℝ} (hQ : 0 ≤ Q) {z : ℂ} (hz : ‖z‖ = 1) {u uA uB : E} (cA cB : ℝ)
    (hu : ‖u‖ = 1) (hA : (inner ℂ u uA).re = 0) (hB : (inner ℂ u uB).re = 0) :
    (inner ℂ ((((√Q : ℝ) : ℂ) * z) • (uA - ((cA : ℂ) * I) • u))
      ((((√Q : ℝ) : ℂ) * z) • (uB - ((cB : ℂ) * I) • u))).im = Q * (inner ℂ uA uB).im := by
  have huu : inner ℂ u u = (1 : ℂ) := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
  have hzz : (starRingEnd ℂ) z * z = 1 := by
    rw [mul_comm, mul_conj, Complex.normSq_eq_norm_sq, hz]; simp
  have hAu : (inner ℂ uA u).re = 0 := by rw [← inner_conj_symm, Complex.conj_re, hA]
  rw [inner_smul_left, inner_smul_right, ← mul_assoc,
    show (starRingEnd ℂ) (((√Q : ℝ) : ℂ) * z) * (((√Q : ℝ) : ℂ) * z) = ((Q : ℝ) : ℂ) by
      rw [map_mul, conj_ofReal,
        show ((√Q : ℝ) : ℂ) * (starRingEnd ℂ) z * (((√Q : ℝ) : ℂ) * z) =
          (((√Q * √Q) : ℝ) : ℂ) * ((starRingEnd ℂ) z * z) by push_cast; ring,
        hzz, mul_one, Real.mul_self_sqrt hQ]]
  simp only [inner_sub_left, inner_sub_right, inner_smul_left, inner_smul_right, huu, map_mul,
    conj_ofReal, conj_I, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.sub_im,
    Complex.sub_re, Complex.mul_re, Complex.I_re, Complex.I_im, Complex.neg_re, Complex.neg_im,
    Complex.one_re, Complex.one_im, hB, hAu]
  ring

/-- The derivative of a lift `b = √Q e^{−iχ}u` along a path: `ḃ = √Q e^{−iχ}(u̇ − iχ̇u)`; and a path
of unit vectors has `Re⟪u, u̇⟫ = 0`. Mathematics (the hypotheses of `two_form_descends` along every
coordinate path of a chart). -/
lemma lift_derivative {Q : ℝ} {u : ℝ → E} {χ : ℝ → ℝ} {u' : E} {χ' s : ℝ}
    (hu : HasDerivAt u u' s) (hχ : HasDerivAt χ χ' s) :
    HasDerivAt (fun s => (((√Q : ℝ) : ℂ) * exp (-(χ s : ℂ) * I)) • u s)
      ((((√Q : ℝ) : ℂ) * exp (-(χ s : ℂ) * I)) • (u' - ((χ' : ℂ) * I) • u s)) s ∧
    ((∀ t, ‖u t‖ = 1) → (inner ℂ (u s) u').re = 0) := by
  constructor
  · have he : HasDerivAt (fun s => ((√Q : ℝ) : ℂ) * exp (-(χ s : ℂ) * I))
        (((√Q : ℝ) : ℂ) * (exp (-(χ s : ℂ) * I) * (-(χ' : ℂ) * I))) s :=
      ((hχ.ofReal_comp.neg.mul_const I).cexp).const_mul _
    refine (he.smul hu).congr_deriv ?_
    rw [smul_sub, smul_smul, sub_eq_add_neg, ← neg_smul]
    congr 2
    ring
  · intro h1
    have hc : HasDerivAt (fun t => inner ℂ (u t) (u t)) (inner ℂ (u s) u' + inner ℂ u' (u s)) s :=
      HasDerivAt.inner ℂ hu hu
    have hconst : (fun t => inner ℂ (u t) (u t)) = fun _ => (1 : ℂ) := by
      funext t; rw [inner_self_eq_norm_sq_to_K, h1 t]; simp
    rw [hconst] at hc
    have h0 := hc.unique (hasDerivAt_const s (1 : ℂ))
    have hre := congrArg Complex.re h0
    rw [Complex.add_re, ← inner_conj_symm u' (u s), Complex.conj_re, Complex.zero_re] at hre
    linarith

/-- The lift of a chart `u` of unit vectors to the leaf of action `Q` with phase `χ`, on chart
coordinates in every real normed space `F`: `b = √Q e^{−iχ}u` (GRN-41's `b = √Q e^{−iχ}u`). -/
noncomputable def leafLift (Q : ℝ) (χ : F → ℝ) (u : F → E) (q : F) : E :=
  (((√Q : ℝ) : ℂ) * exp (-(χ q : ℂ) * I)) • u q

/-- **c1 (i) `granularity_two_form_period`, the tensor** (2.3, 3.3 (i); G05 to G14). For every
complex inner-product space `E`, every `Q ≥ 0`, every real normed space `F` of chart coordinates
(any dimension; `2(D − 1)` for a chart of `ℂP^{D−1}`, `D ≥ 2`), every chart `u : F → E` of unit
vectors that is `C²` at the point `p` and of unit norm near `p`, every phase `χ` that is `C²` at
`p`, and every two coordinate directions: on the leaf `b = √Q e^{−iχ}u`, `−dΘ` (`Θ = −Im(b†db)`)
at `p` has the components `2Q Im[(∂_A u)†∂_B u]`, whatever the phase: `−dΘ` restricted to the
leaf descends to `𝖦_Q = Q da`. So (i) holds at every point of every chart that is `C²` there.
DERIVED (mathematics), by `canonical_form_exterior_derivative`, `lift_derivative` and
`two_form_descends`. No chart is chosen: the statement holds on every chart T1 may fix, so T1's
chart is an instance. -/
theorem granularity_two_form_on_leaf {Q : ℝ} (hQ : 0 ≤ Q) {u : F → E} {χ : F → ℝ} {p : F}
    (hu : ContDiffAt ℝ 2 u p) (hχ : ContDiffAt ℝ 2 χ p) (hunit : ∀ᶠ q in nhds p, ‖u q‖ = 1)
    (vA vB : F) :
    -(fderiv ℝ (fun q => -(inner ℂ (leafLift Q χ u q)
          (fderiv ℝ (leafLift Q χ u) q vB)).im) p vA -
        fderiv ℝ (fun q => -(inner ℂ (leafLift Q χ u q)
          (fderiv ℝ (leafLift Q χ u) q vA)).im) p vB) =
      2 * Q * (inner ℂ (fderiv ℝ u p vA) (fderiv ℝ u p vB)).im := by
  have hc : ContDiffAt ℝ 2
      (fun q => ((√Q : ℝ) : ℂ) * Complex.exp (-(χ q : ℂ) * Complex.I)) p :=
    contDiffAt_const.mul
      (((Complex.ofRealCLM.contDiff.contDiffAt.comp p hχ).neg.mul contDiffAt_const).cexp)
  have hb : ContDiffAt ℝ 2 (leafLift Q χ u) p := by
    unfold leafLift
    exact hc.smul hu
  rw [canonical_form_exterior_derivative hb vA vB]
  have hu1 : DifferentiableAt ℝ u p := hu.differentiableAt (by norm_num)
  have hχ1 : DifferentiableAt ℝ χ p := hχ.differentiableAt (by norm_num)
  have hb1 : DifferentiableAt ℝ (leafLift Q χ u) p := hb.differentiableAt (by norm_num)
  -- along the line through `p` in direction `v`
  have line : ∀ v : F, HasDerivAt (fun s : ℝ => p + s • v) v 0 := fun v => by
    simpa using ((hasDerivAt_id (0 : ℝ)).smul_const v).const_add p
  have along : ∀ v : F,
      fderiv ℝ (leafLift Q χ u) p v =
        (((√Q : ℝ) : ℂ) * Complex.exp (-(χ p : ℂ) * Complex.I)) •
          (fderiv ℝ u p v - ((fderiv ℝ χ p v : ℂ) * Complex.I) • u p) ∧
      (inner ℂ (u p) (fderiv ℝ u p v)).re = 0 := fun v => by
    have hp0 : p = p + (0 : ℝ) • v := by simp
    have hul : HasDerivAt (fun s : ℝ => u (p + s • v)) (fderiv ℝ u p v) 0 :=
      hu1.hasFDerivAt.comp_hasDerivAt_of_eq 0 (line v) hp0
    have hχl : HasDerivAt (fun s : ℝ => χ (p + s • v)) (fderiv ℝ χ p v) 0 :=
      hχ1.hasFDerivAt.comp_hasDerivAt_of_eq 0 (line v) hp0
    have hbl : HasDerivAt (fun s : ℝ => leafLift Q χ u (p + s • v))
        (fderiv ℝ (leafLift Q χ u) p v) 0 :=
      hb1.hasFDerivAt.comp_hasDerivAt_of_eq 0 (line v) hp0
    obtain ⟨hlift, -⟩ := lift_derivative (Q := Q) hul hχl
    refine ⟨?_, ?_⟩
    · have := hbl.unique hlift
      simpa using this
    · have hc2 := HasDerivAt.inner ℂ hul hul
      have ht : Filter.Tendsto (fun s : ℝ => p + s • v) (nhds 0) (nhds p) := by
        have := (line v).continuousAt.tendsto
        simpa using this
      have hev : (fun s : ℝ => inner ℂ (u (p + s • v)) (u (p + s • v))) =ᶠ[nhds 0]
          fun _ => (1 : ℂ) := by
        filter_upwards [ht.eventually hunit] with s hs
        rw [inner_self_eq_norm_sq_to_K, hs]; simp
      have hconst : HasDerivAt (fun s : ℝ => inner ℂ (u (p + s • v)) (u (p + s • v))) 0 0 :=
        (hasDerivAt_const (0 : ℝ) (1 : ℂ)).congr_of_eventuallyEq hev
      have h0 := hc2.unique hconst
      simp only [zero_smul, add_zero] at h0
      have hre := congrArg Complex.re h0
      rw [Complex.add_re, ← inner_conj_symm (fderiv ℝ u p v) (u p), Complex.conj_re,
        Complex.zero_re] at hre
      linarith
  rw [(along vA).1, (along vB).1]
  have hz : ‖Complex.exp (-(χ p : ℂ) * Complex.I)‖ = 1 := by
    rw [show -(χ p : ℂ) * Complex.I = ((-(χ p) : ℝ) : ℂ) * Complex.I by push_cast; ring]
    exact Complex.norm_exp_ofReal_mul_I _
  rw [two_form_descends hQ hz _ _ hunit.self_of_nhds (along vA).2 (along vB).2]
  ring

/-- Instance of `ObjectGranularity.granularity_two_form_on_leaf` at `F = ℝ × ℝ` (the drafted
form, kept): every chart from ℝ × ℝ, C² on all of ℝ × ℝ, of unit norm at every point, and every
phase C² on all of ℝ × ℝ; every chart of any dimension, C² at the point, is
`granularity_two_form_on_leaf`'s. -/
theorem granularity_two_form_on_leaf_R2 {Q : ℝ} (hQ : 0 ≤ Q) {u : ℝ × ℝ → E} {χ : ℝ × ℝ → ℝ}
    (hu : ContDiff ℝ 2 u) (hχ : ContDiff ℝ 2 χ) (hunit : ∀ q, ‖u q‖ = 1) (p vA vB : ℝ × ℝ) :
    -(fderiv ℝ (fun q => -(inner ℂ (leafLift Q χ u q) (fderiv ℝ (leafLift Q χ u) q vB)).im) p vA -
        fderiv ℝ (fun q => -(inner ℂ (leafLift Q χ u q) (fderiv ℝ (leafLift Q χ u) q vA)).im) p vB) =
      2 * Q * (inner ℂ (fderiv ℝ u p vA) (fderiv ℝ u p vB)).im :=
  granularity_two_form_on_leaf hQ hu.contDiffAt hχ.contDiffAt (Filter.Eventually.of_forall hunit)
    vA vB

/-- **c1, every projective line has such a chart.** For every complex inner-product space `E`
and every complex plane `W ⊆ E` (`finrank W = 2`: every projective line `P(W)` of `P(E)`), there is
an orthonormal pair `(u₀, v₀)` with `W = span{u₀, v₀}`, so `granularity_two_form_period` applies
to every projective line. Mathematics (`stdOrthonormalBasis`). -/
theorem every_line_has_a_chart (W : Submodule ℂ E) [FiniteDimensional ℂ W]
    (hW : Module.finrank ℂ W = 2) :
    ∃ u₀ v₀ : E, ‖u₀‖ = 1 ∧ ‖v₀‖ = 1 ∧ inner ℂ u₀ v₀ = 0 ∧
      W = Submodule.span ℂ ({u₀, v₀} : Set E) := by
  let b := (stdOrthonormalBasis ℂ W).reindex (finCongr hW)
  refine ⟨(b 0 : E), (b 1 : E), b.orthonormal.1 0, b.orthonormal.1 1,
    b.orthonormal.2 (show (0 : Fin 2) ≠ 1 by decide), ?_⟩
  have hspan : Submodule.span ℂ (Set.range b) = ⊤ := by
    rw [← b.coe_toBasis]; exact b.toBasis.span_eq
  have hr : Set.range (fun i => (b i : E)) = ({(b 0 : E), (b 1 : E)} : Set E) := by
    ext x; simp [Fin.exists_fin_two, eq_comm]
  have hc : (fun i => (b i : E)) = W.subtype ∘ b := rfl
  rw [← hr, hc, Set.range_comp, Submodule.span_image, hspan, Submodule.map_top,
    Submodule.range_subtype]

end TwoForm

end ObjectGranularity


/-! ## object-granularity · c2 `admitted_readings_differ_by_unit` (2.2; 3.2 (ii); PR6 G2) -/

namespace ObjectGranularity

open CollapseFromObservation CollapseFromObservation.Trips MinimumScale.Action

/-- **c2 `admitted_readings_differ_by_unit`** (object-granularity 2.2, 3.2 (ii); PR6 G2's
statement, the composition AUDIT_B row 8 names). For every unit `s > 0`, every two route
families `R`, `R′` with TRIP-PHASE at the readings `J`, `J′` and an existing wave on each, and
`J ≠ J′`: the two readings differ by at least one unit, `s ≤ |J′ − J|`; and every positive
admitted reading is at least `s`. Premises: `TripPhase` (TRIP-PHASE, AXIOM msg_1047, the
standing-wave axiom; the module the draft compiles against (`patterns`, 2 December, 19:21) labels
TRIP-PHASE AXIOM (the standing-wave axiom, msg_1047); the copy in `patterns_codex2` (30 November)
still says UNTRACED), `TripRoutes` (ROUTE-TURN, AXIOM; ANCHOR-EXT, OBSERVED, provisional),
`WaveExists` (EXIST-READING, AXIOM). `s = ħ` on every space is AXIOM with AN-1 (SPEC 3.2 (iii));
CAL OBSERVED, used as the anchor; here `s` stays free. DERIVED from these. -/
theorem admitted_readings_differ_by_unit {s J J' : ℝ} (hs : 0 < s) {R R' : TripRoutes}
    (hp : TripPhase s (2 * π * J) R) (hp' : TripPhase s (2 * π * J') R')
    (hw : R.WaveExists) (hw' : R'.WaveExists) (hne : J ≠ J') :
    s ≤ |J' - J| ∧ (0 < J → s ≤ J) ∧ (0 < J' → s ≤ J') := by
  have h := (wave_exists_iff_wholeTurn hp).mp hw
  have h' := (wave_exists_iff_wholeTurn hp').mp hw'
  exact ⟨action_difference hs h h' (Ne.symm hne), fun hJ => wholeTurn_pos_ge hs hJ h,
    fun hJ => wholeTurn_pos_ge hs hJ h'⟩

/-- Instance of `ObjectGranularity.admitted_readings_differ_by_unit` at `J = s`, `J′ = 2s` (c2's
test, the specification's own): `trip_least`'s return routes carry TRIP-PHASE at `J = s` and at
`J′ = 2s`, the wave they leave exists, and the two admitted readings differ by exactly `s`, so the
bound is attained for every `s > 0`. The admission is in the statement (the first three
clauses). The last two clauses alone, `s ≤ |2s − s|` and `|2s − s| = s`, are arithmetic only,
true for every `s > 0` with no route in them; they were the whole of the first draft's
statement. -/
theorem return_routes_test {s : ℝ} (hs : 0 < s) :
    TripPhase s (2 * π * s) returnRoutes ∧ TripPhase s (2 * π * (2 * s)) returnRoutes ∧
      returnRoutes.WaveExists ∧ s ≤ |2 * s - s| ∧ |2 * s - s| = s := by
  have hr (k : ℤ) : TripPhase s (2 * π * (k * s)) returnRoutes := by
    unfold TripPhase
    have hk : WholeTurn s (k * s) := (wholeTurn_iff hs.ne').mpr ⟨k, rfl⟩
    rw [(tripFactor_eq s (k * s)).trans ((turnFactor_div_eq_one_iff s (k * s)).mpr hk)]
    exact returnRoutes_eachTrip
  have hw (k : ℤ) : returnRoutes.WaveExists :=
    (wave_exists_iff_wholeTurn (hr k)).mpr ((wholeTurn_iff hs.ne').mpr ⟨k, rfl⟩)
  have h1 := hr 1
  have h2 := hr 2
  simp only [Int.cast_one, one_mul, Int.cast_ofNat] at h1 h2
  refine ⟨h1, h2, hw 1, (admitted_readings_differ_by_unit hs h1 h2 (hw 1) (hw 2) (by linarith)).1,
    ?_⟩
  rw [show 2 * s - s = s by ring, abs_of_pos hs]

end ObjectGranularity

/-! ## space-charge-coupling · e1 `uniform_turning_receiver` (3.3, 3.5 to 3.9) -/

namespace SpaceChargeCoupling

open Quarks.Core.Types.Electric.Port

/-- The energy of one electric mode, `H_m = |P|²/(2μ) + μω_Q²|X|²/2` (`space-charge` 3.1; the
electric Form, UNTRACED). -/
noncomputable def modeH (μ ωQ x₁ x₂ p₁ p₂ : ℝ) : ℝ :=
  (p₁ ^ 2 + p₂ ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (x₁ ^ 2 + x₂ ^ 2) / 2

/-- The receiver amount's energy, `H_E = p²/(2κ_E) + κ_Eω²z²/2` (e1's In; EQP2, UNTRACED). -/
noncomputable def receiverH (κ ω z p : ℝ) : ℝ := p ^ 2 / (2 * κ) + κ * ω ^ 2 * z ^ 2 / 2

/-- The free electric mode with data `(x₀, p₀)` at `t = 0`: `x₀ cos ωt + (p₀/(μω)) sin ωt`. -/
noncomputable def freeX (μ ω x₀ p₀ t : ℝ) : ℝ := x₀ * cos (ω * t) + p₀ / (μ * ω) * sin (ω * t)

/-- The free electric mode's momentum, `p₀ cos ωt − μω x₀ sin ωt`. -/
noncomputable def freeP (μ ω x₀ p₀ t : ℝ) : ℝ := p₀ * cos (ω * t) - μ * ω * x₀ * sin (ω * t)

/-- `∂_zΩ` at `(z, λ)`. -/
noncomputable def dz (Ω : ℝ × ℝ → ℝ) (q : ℝ × ℝ) : ℝ := fderiv ℝ Ω q (1, 0)

/-- `∂_λΩ` at `(z, λ)`. -/
noncomputable def dl (Ω : ℝ × ℝ → ℝ) (q : ℝ × ℝ) : ℝ := fderiv ℝ Ω q (0, 1)

/-- The whole's signed charge reading `J_Q = ∑_m det(X_m, P_m)` at time `t` (`space-charge` 3.4;
q = κ_Q J_Q is DEF Q-1). -/
noncomputable def JQ {ι : Type*} [Fintype ι] (X₁ X₂ P₁ P₂ : ι → ℝ → ℝ) (t : ℝ) : ℝ :=
  ∑ m, circulation (X₁ m t, X₂ m t) (P₁ m t, P₂ m t)

/-- The interaction `U = J·Ω(z, λ)` of every member of the family (EQP4 is `Ω = Ω_E`). -/
noncomputable def U (Ω : ℝ × ℝ → ℝ) (J : ℝ) (q : ℝ × ℝ) : ℝ := J * Ω q

/-- The canonical force on the internal amount `z`, `F_z = −∂_zU = −J·∂_zΩ` (IMPORT: canonical
evolution's force on `z`; never F1's force on a centre). -/
noncomputable def Fz (Ω : ℝ × ℝ → ℝ) (J : ℝ) (q : ℝ × ℝ) : ℝ := -(J * dz Ω q)

/-- The free mode solves the free canonical equations and starts at its data. Mathematics. -/
lemma free_solution {μ ω : ℝ} (hμ : μ ≠ 0) (hω : ω ≠ 0) (x₀ p₀ t : ℝ) :
    HasDerivAt (freeX μ ω x₀ p₀) (freeP μ ω x₀ p₀ t / μ) t ∧
      HasDerivAt (freeP μ ω x₀ p₀) (-(μ * ω ^ 2) * freeX μ ω x₀ p₀ t) t ∧
      freeX μ ω x₀ p₀ 0 = x₀ ∧ freeP μ ω x₀ p₀ 0 = p₀ := by
  have h1 : HasDerivAt (fun y => ω * y) ω t := by simpa using (hasDerivAt_id t).const_mul ω
  refine ⟨?_, ?_, by simp [freeX], by simp [freeP]⟩
  · have := ((h1.cos).const_mul x₀).add ((h1.sin).const_mul (p₀ / (μ * ω)))
    convert this using 1
    · funext s; simp [freeX]
    · simp only [freeP]; field_simp; ring
  · have := ((h1.cos).const_mul p₀).sub ((h1.sin).const_mul (μ * ω * x₀))
    convert this using 1
    · funext s; simp [freeP]
    · simp only [freeX]; field_simp; ring

/-- The chain rule for `Ω` along `(z, λ)`: `d/dt Ω(z, λ) = ∂_zΩ ż + ∂_λΩ λ̇`. Mathematics. -/
lemma hasDerivAt_along {Ω : ℝ × ℝ → ℝ} (hΩ : Differentiable ℝ Ω) {z lam : ℝ → ℝ} {z' l' t : ℝ}
    (hz : HasDerivAt z z' t) (hl : HasDerivAt lam l' t) :
    HasDerivAt (fun s => Ω (z s, lam s)) (dz Ω (z t, lam t) * z' + dl Ω (z t, lam t) * l') t := by
  have h : HasDerivAt (fun s => Ω (z s, lam s)) (fderiv ℝ Ω (z t, lam t) (z', l')) t :=
    (hΩ (z t, lam t)).hasFDerivAt.comp_hasDerivAt t (hz.prodMk hl)
  convert h using 1
  have e : ((z', l') : ℝ × ℝ) = z' • ((1 : ℝ), (0 : ℝ)) + l' • ((0 : ℝ), (1 : ℝ)) := by
    ext <;> simp
  rw [e, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul, dz, dl]
  ring

/-- One electric mode under a common turning rate: with `Φ̇ = Ω_t`, `Φ(0) = 0`, the mode is the
free mode of its own data turned by `Φ`. Mathematics (the step "(X_m, P_m)(t) is the free solution
turned by Φ(t)" of e1 (i), with uniqueness of the free solution by `harmonic_classification`). -/
lemma mode_turning {μ ωQ : ℝ} (hμ : 0 < μ) (hωQ : 0 < ωQ) {Φ Ωt x₁ x₂ p₁ p₂ : ℝ → ℝ}
    (hΦ : ∀ t, HasDerivAt Φ (Ωt t) t) (hΦ0 : Φ 0 = 0)
    (hx₁ : ∀ t, HasDerivAt x₁ (p₁ t / μ - Ωt t * x₂ t) t)
    (hx₂ : ∀ t, HasDerivAt x₂ (p₂ t / μ + Ωt t * x₁ t) t)
    (hp₁ : ∀ t, HasDerivAt p₁ (-(μ * ωQ ^ 2) * x₁ t - Ωt t * p₂ t) t)
    (hp₂ : ∀ t, HasDerivAt p₂ (-(μ * ωQ ^ 2) * x₂ t + Ωt t * p₁ t) t) (t : ℝ) :
    (x₁ t, x₂ t) = rotate (Φ t) (freeX μ ωQ (x₁ 0) (p₁ 0) t, freeX μ ωQ (x₂ 0) (p₂ 0) t) ∧
      (p₁ t, p₂ t) = rotate (Φ t) (freeP μ ωQ (x₁ 0) (p₁ 0) t, freeP μ ωQ (x₂ 0) (p₂ 0) t) := by
  have hμ0 := hμ.ne'
  -- the un-turned coordinates rot(−Φ)X, rot(−Φ)P solve the free equations
  set Y₁ := fun s => cos (Φ s) * x₁ s + sin (Φ s) * x₂ s with hY₁
  set Y₂ := fun s => -(sin (Φ s) * x₁ s) + cos (Φ s) * x₂ s with hY₂
  set Q₁ := fun s => cos (Φ s) * p₁ s + sin (Φ s) * p₂ s with hQ₁
  set Q₂ := fun s => -(sin (Φ s) * p₁ s) + cos (Φ s) * p₂ s with hQ₂
  have dY₁ : ∀ s, HasDerivAt Y₁ (Q₁ s / μ) s := fun s => by
    have := (((hΦ s).cos).mul (hx₁ s)).add (((hΦ s).sin).mul (hx₂ s))
    convert this using 1; simp only [hQ₁]; field_simp; ring
  have dY₂ : ∀ s, HasDerivAt Y₂ (Q₂ s / μ) s := fun s => by
    have := ((((hΦ s).sin).mul (hx₁ s)).neg).add (((hΦ s).cos).mul (hx₂ s))
    convert this using 1; simp only [hQ₂]; field_simp; ring
  have dQ₁ : ∀ s, HasDerivAt (fun s => Q₁ s / μ) (-ωQ ^ 2 * Y₁ s) s := fun s => by
    have := ((((hΦ s).cos).mul (hp₁ s)).add (((hΦ s).sin).mul (hp₂ s))).div_const μ
    convert this using 1; simp only [hY₁]; field_simp; ring
  have dQ₂ : ∀ s, HasDerivAt (fun s => Q₂ s / μ) (-ωQ ^ 2 * Y₂ s) s := fun s => by
    have := (((((hΦ s).sin).mul (hp₁ s)).neg).add (((hΦ s).cos).mul (hp₂ s))).div_const μ
    convert this using 1; simp only [hY₂]; field_simp; ring
  have fY₁ := Patterns.Analysis.Spectra.harmonic_classification hωQ dY₁ dQ₁ t
  have fY₂ := Patterns.Analysis.Spectra.harmonic_classification hωQ dY₂ dQ₂ t
  have fQ₁ := Patterns.Analysis.Spectra.harmonic_deriv hωQ dY₁ dQ₁ t
  have fQ₂ := Patterns.Analysis.Spectra.harmonic_deriv hωQ dY₂ dQ₂ t
  simp only [hY₁, hY₂, hQ₁, hQ₂, hΦ0, cos_zero, sin_zero, one_mul, zero_mul, add_zero,
    zero_add, neg_zero] at fY₁ fY₂ fQ₁ fQ₂
  have hpy := sin_sq_add_cos_sq (Φ t)
  have eX₁ : freeX μ ωQ (x₁ 0) (p₁ 0) t = cos (Φ t) * x₁ t + sin (Φ t) * x₂ t := by
    rw [fY₁, freeX]; field_simp
  have eX₂ : freeX μ ωQ (x₂ 0) (p₂ 0) t = -(sin (Φ t) * x₁ t) + cos (Φ t) * x₂ t := by
    rw [fY₂, freeX]; field_simp
  have eP₁ : freeP μ ωQ (x₁ 0) (p₁ 0) t = cos (Φ t) * p₁ t + sin (Φ t) * p₂ t := by
    have : cos (Φ t) * p₁ t + sin (Φ t) * p₂ t =
        μ * ((cos (Φ t) * p₁ t + sin (Φ t) * p₂ t) / μ) := by field_simp
    rw [this, fQ₁, freeP]; field_simp; ring
  have eP₂ : freeP μ ωQ (x₂ 0) (p₂ 0) t = -(sin (Φ t) * p₁ t) + cos (Φ t) * p₂ t := by
    have : -(sin (Φ t) * p₁ t) + cos (Φ t) * p₂ t =
        μ * ((-(sin (Φ t) * p₁ t) + cos (Φ t) * p₂ t) / μ) := by field_simp
    rw [this, fQ₂, freeP]; field_simp; ring
  refine ⟨?_, ?_⟩
  · simp only [rotate, Prod.mk.injEq]
    rw [eX₁, eX₂]
    exact ⟨by linear_combination (-(x₁ t)) * hpy, by linear_combination (-(x₂ t)) * hpy⟩
  · simp only [rotate, Prod.mk.injEq]
    rw [eP₁, eP₂]
    exact ⟨by linear_combination (-(p₁ t)) * hpy, by linear_combination (-(p₂ t)) * hpy⟩

/-- **e1 `uniform_turning_receiver`, along every solution defined at every time**
(space-charge-coupling 3.3, 3.5, 3.6, 3.8; 2.5, 2.6, 2.8). For every finite set of electric modes
`(X_m, P_m)` with `μ_m, ω_{Q,m} > 0`, one receiver amount `(z, p)` with `κ_E > 0` and any `ω` (the
card's `ω > 0` is not used), every interaction `U = J_Q Ω(z, λ)` of the family
(`Ω` any `C¹` function of `(z, λ)`, the same at every point of K_Q, with no argument of the
centre: EQP4 is the member `Ω = Ω_E`), and every `C¹` setting `λ(t)`, along every solution defined
at every `t ∈ ℝ` (a solution on an interval only, possible for a member whose `∂_zΩ` grows faster
than linearly, is not covered) of Hamilton's equations of `H = ∑H_m + H_E + J_QΩ(z, λ(t))`:
(i) each `J_m`, `J_Q` and each `H_m` is the same at every moment, and `(X_m, P_m)(t)` is the free
solution of its own data turned by `Φ(t) = ∫₀ᵗ Ω`, at every `J_Q`, zero included;
(ii) `∂_zU = J_Q ∂_zΩ`, so `F_z = −J_Q ∂_zΩ`, and `Ḣ_E = F_z ż`;
(iii) `d/dt(∑H_m + H_E + U) = J_Q ∂_λΩ λ̇`, so the work over `[0, T]`, `∫₀ᵀ J_Q ∂_λΩ λ̇ dt`, is
`H(T) − H(0)`;
(iv) along the solution, `J_Q = 0` gives `U ≡ 0` and `F_z ≡ 0`.
(The static clauses (iv) to (vii) are `uniform_turning_receiver_readings`. The rate clauses
hold on a wider class, at `receiver_power`'s strength: `uniform_turning_receiver_rates`.)
Premises: the family's form `U = J_QΩ(z, λ)` (EQP3, EQP4 UNTRACED, selected, no selector; EQP4
one member); the electric Form `H_m` (`space-charge` 3.1, UNTRACED); the receiver's `H_E` (EQP2,
UNTRACED); Hamilton's equations as the evolution (canonical evolution, IMPORT); `J_m = det(X_m, P_m)`
(DEFINITION, DEF Q-1 with q = κ_QJ_Q); the reading of ΣH_m + H_E + U as the amount of energy,
each entry added in once, is A3.1 (AXIOM); the derivation uses Hamilton's equations only
(IMPORT); λ identified with an external setting (UNTRACED, made by no document; SPEC 3.8).
DERIVED from these. -/
theorem uniform_turning_receiver {ι : Type*} [Fintype ι]
    (μ ωQ : ι → ℝ) (hμ : ∀ m, 0 < μ m) (hωQ : ∀ m, 0 < ωQ m)
    {κ ω : ℝ} (hκ : 0 < κ)
    (Ω : ℝ × ℝ → ℝ) (hΩ : ContDiff ℝ 1 Ω)
    (lam lam' : ℝ → ℝ) (hlam : ∀ t, HasDerivAt lam (lam' t) t) (hlam' : Continuous lam')
    (X₁ X₂ P₁ P₂ : ι → ℝ → ℝ) (z p : ℝ → ℝ)
    (hX₁ : ∀ m t, HasDerivAt (X₁ m) (P₁ m t / μ m - Ω (z t, lam t) * X₂ m t) t)
    (hX₂ : ∀ m t, HasDerivAt (X₂ m) (P₂ m t / μ m + Ω (z t, lam t) * X₁ m t) t)
    (hP₁ : ∀ m t, HasDerivAt (P₁ m) (-(μ m * ωQ m ^ 2) * X₁ m t - Ω (z t, lam t) * P₂ m t) t)
    (hP₂ : ∀ m t, HasDerivAt (P₂ m) (-(μ m * ωQ m ^ 2) * X₂ m t + Ω (z t, lam t) * P₁ m t) t)
    (hz : ∀ t, HasDerivAt z (p t / κ) t)
    (hp : ∀ t, HasDerivAt p (-(κ * ω ^ 2) * z t - JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) t) :
    -- (i)
    (∀ m t, circulation (X₁ m t, X₂ m t) (P₁ m t, P₂ m t) =
        circulation (X₁ m 0, X₂ m 0) (P₁ m 0, P₂ m 0) ∧
      modeH (μ m) (ωQ m) (X₁ m t) (X₂ m t) (P₁ m t) (P₂ m t) =
        modeH (μ m) (ωQ m) (X₁ m 0) (X₂ m 0) (P₁ m 0) (P₂ m 0) ∧
      (X₁ m t, X₂ m t) = rotate (∫ s in (0 : ℝ)..t, Ω (z s, lam s))
        (freeX (μ m) (ωQ m) (X₁ m 0) (P₁ m 0) t, freeX (μ m) (ωQ m) (X₂ m 0) (P₂ m 0) t) ∧
      (P₁ m t, P₂ m t) = rotate (∫ s in (0 : ℝ)..t, Ω (z s, lam s))
        (freeP (μ m) (ωQ m) (X₁ m 0) (P₁ m 0) t, freeP (μ m) (ωQ m) (X₂ m 0) (P₂ m 0) t)) ∧
    (∀ t, JQ X₁ X₂ P₁ P₂ t = JQ X₁ X₂ P₁ P₂ 0) ∧
    -- (ii)
    (∀ t, HasDerivAt (fun ζ => U Ω (JQ X₁ X₂ P₁ P₂ t) (ζ, lam t))
        (JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) (z t) ∧
      HasDerivAt (fun s => receiverH κ ω (z s) (p s))
        (Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) * (p t / κ)) t) ∧
    -- (iii)
    (∀ t, HasDerivAt (fun s => ∑ m, modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s) +
        receiverH κ ω (z s) (p s) + U Ω (JQ X₁ X₂ P₁ P₂ s) (z s, lam s))
        (JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t) t) ∧
    (∀ T, ∫ t in (0 : ℝ)..T, JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t =
      (∑ m, modeH (μ m) (ωQ m) (X₁ m T) (X₂ m T) (P₁ m T) (P₂ m T) +
        receiverH κ ω (z T) (p T) + U Ω (JQ X₁ X₂ P₁ P₂ T) (z T, lam T)) -
      (∑ m, modeH (μ m) (ωQ m) (X₁ m 0) (X₂ m 0) (P₁ m 0) (P₂ m 0) +
        receiverH κ ω (z 0) (p 0) + U Ω (JQ X₁ X₂ P₁ P₂ 0) (z 0, lam 0))) ∧
    -- (iv) along the solution
    (JQ X₁ X₂ P₁ P₂ 0 = 0 → ∀ t, U Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) = 0 ∧
      Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) = 0) := by
  have hΩd : Differentiable ℝ Ω := hΩ.differentiable one_ne_zero
  have hzc : Continuous z := continuous_iff_continuousAt.2 fun t => (hz t).continuousAt
  have hlc : Continuous lam := continuous_iff_continuousAt.2 fun t => (hlam t).continuousAt
  have hΩc : Continuous fun s => Ω (z s, lam s) := hΩ.continuous.comp (hzc.prodMk hlc)
  -- each circulation: `canonical_mode_rate` per mode
  have dJm : ∀ m t, HasDerivAt (fun s => circulation (X₁ m s, X₂ m s) (P₁ m s, P₂ m s)) 0 t :=
    fun m t => Quarks.Up.ChargeCoupling.Lemma.canonical_mode_rate (X₁ m) (X₂ m) (P₁ m) (P₂ m) t
      (μ m)⁻¹ (μ m * ωQ m ^ 2) (Ω (z t, lam t)) ((hX₁ m t).congr_deriv (by ring))
      ((hX₂ m t).congr_deriv (by ring)) (hP₁ m t) (hP₂ m t)
  have dJ : ∀ t, HasDerivAt (JQ X₁ X₂ P₁ P₂) 0 t := fun t => by
    have := HasDerivAt.fun_sum (u := Finset.univ) fun m _ => dJm m t
    rw [Finset.sum_const_zero] at this
    exact this
  have dHm : ∀ m t, HasDerivAt (fun s => modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s))
      0 t := fun m t => by
    have h0 := (hμ m).ne'
    have := ((((hP₁ m t).pow 2).add ((hP₂ m t).pow 2)).div_const (2 * μ m)).add
      (((((hX₁ m t).pow 2).add ((hX₂ m t).pow 2)).const_mul (μ m * ωQ m ^ 2)).div_const 2)
    convert this using 1
    · funext s; rfl
    · norm_num; field_simp; ring
  have const : ∀ {f : ℝ → ℝ}, (∀ t, HasDerivAt f 0 t) → ∀ t, f t = f 0 := fun hf t =>
    is_const_of_deriv_eq_zero (fun s => (hf s).differentiableAt) (fun s => (hf s).deriv) t 0
  have hΦ : ∀ t, HasDerivAt (fun t => ∫ s in (0 : ℝ)..t, Ω (z s, lam s)) (Ω (z t, lam t)) t :=
    fun t => (hΩc.integral_hasStrictDerivAt 0 t).hasDerivAt
  have hJc : ∀ t, JQ X₁ X₂ P₁ P₂ t = JQ X₁ X₂ P₁ P₂ 0 := const dJ
  -- (ii)
  have hUz : ∀ J l ζ, HasDerivAt (fun ζ' => U Ω J (ζ', l)) (J * dz Ω (ζ, l)) ζ := fun J l ζ => by
    have h := hasDerivAt_along hΩd (hasDerivAt_id ζ) (hasDerivAt_const ζ l)
    simpa [U] using h.const_mul J
  have hHE : ∀ t, HasDerivAt (fun s => receiverH κ ω (z s) (p s))
      (Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) * (p t / κ)) t := fun t => by
    have h0 := hκ.ne'
    have := (((hp t).pow 2).div_const (2 * κ)).add ((((hz t).pow 2).const_mul (κ * ω ^ 2)).div_const 2)
    convert this using 1
    · funext s; rfl
    · simp only [Fz]; norm_num; field_simp; ring
  -- (iii)
  have hH : ∀ t, HasDerivAt (fun s => ∑ m, modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s) +
      receiverH κ ω (z s) (p s) + U Ω (JQ X₁ X₂ P₁ P₂ s) (z s, lam s))
      (JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t) t := fun t => by
    have hsum := HasDerivAt.fun_sum (u := Finset.univ) fun m _ => dHm m t
    have hU := (dJ t).mul (hasDerivAt_along hΩd (hz t) (hlam t))
    have := (hsum.add (hHE t)).add hU
    convert this using 1
    · funext s; rfl
    · simp only [Fz, Finset.sum_const_zero]
      ring
  have hint : Continuous fun t => JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t := by
    have c1 : Continuous (JQ X₁ X₂ P₁ P₂) :=
      continuous_iff_continuousAt.2 fun t => (dJ t).continuousAt
    have c2 : Continuous fun t => dl Ω (z t, lam t) :=
      ((hΩ.continuous_fderiv one_ne_zero).comp (hzc.prodMk hlc)).clm_apply continuous_const
    exact (c1.mul c2).mul hlam'
  refine ⟨fun m t => ⟨const (dJm m) t, const (dHm m) t, ?_⟩, hJc, fun t => ⟨hUz _ _ _, hHE t⟩,
    hH, fun T => intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hH t)
      (hint.intervalIntegrable _ _), fun h0 t => ?_⟩
  · exact mode_turning (hμ m) (hωQ m) hΦ (by simp) (hX₁ m) (hX₂ m) (hP₁ m) (hP₂ m) t
  · rw [hJc t, h0]; simp [U, Fz]

/-- **e1's rate clauses at `receiver_power`'s strength** (space-charge-coupling e1 (i) to (iii);
gate G6). At every time `t`, along every solution defined at every time of Hamilton's equations of
`H = ∑H_m + H_E + J_QΩ(z, λ(t))`, for every finite set of modes with `μ_m ≠ 0` and every
`ω_{Q,m}`, every `κ_E ≠ 0` and every `ω`, every differentiable member `Ω` and every differentiable
setting `λ` (no continuity of `λ̇`): `J_Q` and each `H_m` have zero rate, `Ḣ_E = F_z ż`, and
`d/dt(∑H_m + H_E + U) = J_Q ∂_λΩ λ̇`. `ω_{Q,m} > 0` serves only the turning clause of
`uniform_turning_receiver` (the free mode's form), and a continuous `λ̇` only its work integral.
Premises as `uniform_turning_receiver`. DERIVED. -/
theorem uniform_turning_receiver_rates {ι : Type*} [Fintype ι] (μ ωQ : ι → ℝ)
    (hμ : ∀ m, μ m ≠ 0) {κ ω : ℝ}
    (hκ : κ ≠ 0) (Ω : ℝ × ℝ → ℝ) (hΩ : Differentiable ℝ Ω)
    (lam lam' : ℝ → ℝ) (hlam : ∀ t, HasDerivAt lam (lam' t) t)
    (X₁ X₂ P₁ P₂ : ι → ℝ → ℝ) (z p : ℝ → ℝ)
    (hX₁ : ∀ m t, HasDerivAt (X₁ m) (P₁ m t / μ m - Ω (z t, lam t) * X₂ m t) t)
    (hX₂ : ∀ m t, HasDerivAt (X₂ m) (P₂ m t / μ m + Ω (z t, lam t) * X₁ m t) t)
    (hP₁ : ∀ m t, HasDerivAt (P₁ m) (-(μ m * ωQ m ^ 2) * X₁ m t - Ω (z t, lam t) * P₂ m t) t)
    (hP₂ : ∀ m t, HasDerivAt (P₂ m) (-(μ m * ωQ m ^ 2) * X₂ m t + Ω (z t, lam t) * P₁ m t) t)
    (hz : ∀ t, HasDerivAt z (p t / κ) t)
    (hp : ∀ t, HasDerivAt p (-(κ * ω ^ 2) * z t - JQ X₁ X₂ P₁ P₂ t * dz Ω (z t, lam t)) t)
    (t : ℝ) :
    HasDerivAt (JQ X₁ X₂ P₁ P₂) 0 t ∧
    (∀ m, HasDerivAt (fun s => modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s)) 0 t) ∧
    HasDerivAt (fun s => receiverH κ ω (z s) (p s))
      (Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) * (p t / κ)) t ∧
    HasDerivAt (fun s => ∑ m, modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s) +
        receiverH κ ω (z s) (p s) + U Ω (JQ X₁ X₂ P₁ P₂ s) (z s, lam s))
      (JQ X₁ X₂ P₁ P₂ t * dl Ω (z t, lam t) * lam' t) t := by
  have dJm : ∀ m t, HasDerivAt (fun s => circulation (X₁ m s, X₂ m s) (P₁ m s, P₂ m s)) 0 t :=
    fun m t => Quarks.Up.ChargeCoupling.Lemma.canonical_mode_rate (X₁ m) (X₂ m) (P₁ m) (P₂ m) t
      (μ m)⁻¹ (μ m * ωQ m ^ 2) (Ω (z t, lam t)) ((hX₁ m t).congr_deriv (by ring))
      ((hX₂ m t).congr_deriv (by ring)) (hP₁ m t) (hP₂ m t)
  have dJ : HasDerivAt (JQ X₁ X₂ P₁ P₂) 0 t := by
    have := HasDerivAt.fun_sum (u := Finset.univ) fun m _ => dJm m t
    rw [Finset.sum_const_zero] at this
    exact this
  have dHm : ∀ m, HasDerivAt (fun s => modeH (μ m) (ωQ m) (X₁ m s) (X₂ m s) (P₁ m s) (P₂ m s))
      0 t := fun m => by
    have h0 := hμ m
    have := ((((hP₁ m t).pow 2).add ((hP₂ m t).pow 2)).div_const (2 * μ m)).add
      (((((hX₁ m t).pow 2).add ((hX₂ m t).pow 2)).const_mul (μ m * ωQ m ^ 2)).div_const 2)
    convert this using 1
    · funext s; rfl
    · norm_num; field_simp; ring
  have hHE : HasDerivAt (fun s => receiverH κ ω (z s) (p s))
      (Fz Ω (JQ X₁ X₂ P₁ P₂ t) (z t, lam t) * (p t / κ)) t := by
    have := (((hp t).pow 2).div_const (2 * κ)).add
      ((((hz t).pow 2).const_mul (κ * ω ^ 2)).div_const 2)
    convert this using 1
    · funext s; rfl
    · simp only [Fz]; norm_num; field_simp; ring
  refine ⟨dJ, dHm, hHE, ?_⟩
  have hsum := HasDerivAt.fun_sum (u := Finset.univ) fun m _ => dHm m
  have hU := dJ.mul (hasDerivAt_along hΩ (hz t) (hlam t))
  have := (hsum.add hHE).add hU
  convert this using 1
  · funext s; rfl
  · simp only [Fz, Finset.sum_const_zero]
    ring

/-- **e1 `uniform_turning_receiver`, the readings at a fixed state** (3.7 to 3.9; 2.7 to 2.9;
e1 (ii), (iv) to (vii)). For every interaction `U = J·Ω(z, λ)` of the family (`Ω` differentiable;
no argument of the centre):
(ii) `∂_zU = J ∂_zΩ`, so `F_z = −J ∂_zΩ`;
(iv) at `J = 0`: `U = 0`, `F_z = 0` at every `(z, λ)`, and `ε ↦ U(z, λ(ε))` has derivative `0`
for every setting map `ε ↦ λ(ε)` (differentiable or not) and every `z`;
(v) `U` has zero derivative in the centre `(X, V)`, in every normed space of centre positions
and velocities (a call of `receiver_centre_fixed_controls`; its physics is the hypothesis that
`Ω` has no centre argument, EQP4's form, UNTRACED);
(vi) at fixed `(Ω, z, λ)`, `F_z(J) = J·F_z(1)`; `F_z(−J) = −F_z(J)`; over shares `J_m` of a
whole with `J_Q = ∑J_m`, `∑F_z(J_m) = F_z(J_Q)` and, at `J_Q ≠ 0`, `F_z(J_m) = (J_m/J_Q)F_z(J_Q)`;
(vi′) the joint reversal `(z, J) ↦ (−z, −J)` reverses `F_z` exactly when `J = 0` or
`∂_zΩ(−z, λ) = ∂_zΩ(z, λ)` (corrected statement: 3.7 states it for every member; it holds for
every member whose `∂_zΩ` is even in `z`, EQP4 and the second member among them, and for no
other member at `J ≠ 0`; its family form is `joint_reversal_family_iff`, and the false case
`joint_reversal_fails_in_family`);
(vii) `U` depends on the electric modes only through `∑_m J_m`.
Premises as `uniform_turning_receiver`. DERIVED. -/
theorem uniform_turning_receiver_readings {ι : Type*} [Fintype ι] (Ω : ℝ × ℝ → ℝ)
    (hΩ : Differentiable ℝ Ω) {Xs : Type*} [NormedAddCommGroup Xs] [NormedSpace ℝ Xs] :
    (∀ J ζ l, HasDerivAt (fun ζ' => U Ω J (ζ', l)) (J * dz Ω (ζ, l)) ζ ∧
      Fz Ω J (ζ, l) = -(J * dz Ω (ζ, l))) ∧
    (∀ J, J = 0 → (∀ q, U Ω J q = 0 ∧ Fz Ω J q = 0) ∧
      ∀ (ζ : ℝ) (lamε : ℝ → ℝ) (ε : ℝ), HasDerivAt (fun ε => U Ω J (ζ, lamε ε)) 0 ε) ∧
    (∀ J q (c : Xs × Xs), HasFDerivAt (fun _ : Xs × Xs => U Ω J q) (0 : Xs × Xs →L[ℝ] ℝ) c) ∧
    (∀ J q, Fz Ω J q = J * Fz Ω 1 q ∧ Fz Ω (-J) q = -Fz Ω J q) ∧
    (∀ (Jm : ι → ℝ) q, ∑ m, Fz Ω (Jm m) q = Fz Ω (∑ m, Jm m) q ∧
      ((∑ m, Jm m) ≠ 0 → ∀ m, Fz Ω (Jm m) q = Jm m / (∑ m, Jm m) * Fz Ω (∑ m, Jm m) q)) ∧
    (∀ J ζ l, Fz Ω (-J) (-ζ, l) = -Fz Ω J (ζ, l) ↔ J = 0 ∨ dz Ω (-ζ, l) = dz Ω (ζ, l)) ∧
    (∀ (a a' : ι → (ℝ × ℝ) × (ℝ × ℝ)),
      ∑ m, circulation (a m).1 (a m).2 = ∑ m, circulation (a' m).1 (a' m).2 →
      ∀ q, U Ω (∑ m, circulation (a m).1 (a m).2) q = U Ω (∑ m, circulation (a' m).1 (a' m).2) q) := by
  refine ⟨fun J ζ l => ⟨?_, rfl⟩, fun J hJ => ⟨fun q => by simp [U, Fz, hJ], fun ζ lamε ε => ?_⟩,
    fun J q c => Patterns.Analysis.Receivers.receiver_centre_fixed_controls _ c,
    fun J q => ⟨by simp only [Fz]; ring, by simp only [Fz]; ring⟩, fun Jm q => ⟨?_, ?_⟩,
    fun J ζ l => ?_, fun a a' h q => by rw [h]⟩
  · have h := hasDerivAt_along hΩ (hasDerivAt_id ζ) (hasDerivAt_const ζ l)
    simpa [U] using h.const_mul J
  · subst hJ; simpa [U] using hasDerivAt_const ε (0 : ℝ)
  · simp only [Fz, ← Finset.sum_neg_distrib, Finset.sum_mul]
  · intro h m
    simp only [Fz]
    field_simp
  · simp only [Fz]
    constructor
    · intro h
      by_cases hJ : J = 0
      · exact Or.inl hJ
      · right
        have : J * (dz Ω (-ζ, l) - dz Ω (ζ, l)) = 0 := by linarith
        exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_left hJ)
    · rintro (h | h)
      · simp [h]
      · rw [h]; ring

/-- `∂_zΩ` read off the derivative along `z` at fixed `λ`. Mathematics. -/
lemma dz_eq {Ω : ℝ × ℝ → ℝ} (hΩ : Differentiable ℝ Ω) {ζ l d : ℝ}
    (h : HasDerivAt (fun ζ' => Ω (ζ', l)) d ζ) : dz Ω (ζ, l) = d := by
  have h1 := hasDerivAt_along hΩ (hasDerivAt_id ζ) (hasDerivAt_const ζ l)
  simp only [id, mul_one, mul_zero, add_zero] at h1
  exact h1.unique h

/-- `∂_λΩ` read off the derivative along `λ` at fixed `z`. Mathematics. -/
lemma dl_eq {Ω : ℝ × ℝ → ℝ} (hΩ : Differentiable ℝ Ω) {ζ l d : ℝ}
    (h : HasDerivAt (fun l' => Ω (ζ, l')) d l) : dl Ω (ζ, l) = d := by
  have h1 := hasDerivAt_along hΩ (hasDerivAt_const l ζ) (hasDerivAt_id l)
  simp only [id, mul_one, mul_zero, zero_add] at h1
  exact h1.unique h

/-- EQP4's member of the family, `Ω_E(z, λ) = c λ sin(ηz)` with `c = gκ_Q q_s C` (EQP4,
UNTRACED). -/
noncomputable def ΩE (c η : ℝ) (q : ℝ × ℝ) : ℝ := c * q.2 * sin (η * q.1)

/-- The second member on file (I-ec, "Test distinguishing forms"), `½ c λ sin(2ηz)`: the same
initial slope as `Ω_E`. -/
noncomputable def Ω2 (c η : ℝ) (q : ℝ × ℝ) : ℝ := c * q.2 * (sin (2 * η * q.1) / 2)

lemma ΩE_contDiff (c η : ℝ) : ContDiff ℝ 1 (ΩE c η) := by unfold ΩE; fun_prop

lemma Ω2_contDiff (c η : ℝ) : ContDiff ℝ 1 (Ω2 c η) := by unfold Ω2; fun_prop

lemma dz_ΩE (c η ζ l : ℝ) : dz (ΩE c η) (ζ, l) = c * l * η * cos (η * ζ) := by
  refine dz_eq ((ΩE_contDiff c η).differentiable one_ne_zero) ?_
  have := (((hasDerivAt_id ζ).const_mul η).sin).const_mul (c * l)
  convert this using 1
  · funext x; simp [ΩE]
  · simp; ring

lemma dl_ΩE (c η ζ l : ℝ) : dl (ΩE c η) (ζ, l) = c * sin (η * ζ) := by
  refine dl_eq ((ΩE_contDiff c η).differentiable one_ne_zero) ?_
  have := ((hasDerivAt_id l).const_mul c).mul_const (sin (η * ζ))
  convert this using 1
  · funext x; simp [ΩE]
  · simp

lemma dz_Ω2 (c η ζ l : ℝ) : dz (Ω2 c η) (ζ, l) = c * l * η * cos (2 * η * ζ) := by
  refine dz_eq ((Ω2_contDiff c η).differentiable one_ne_zero) ?_
  have := ((((hasDerivAt_id ζ).const_mul (2 * η)).sin).div_const 2).const_mul (c * l)
  convert this using 1
  · funext x; simp [Ω2, mul_assoc]
  · simp; ring

/-- Instance of `SpaceChargeCoupling.uniform_turning_receiver_readings` at `Ω = Ω_E` (e1's
test): `U` and `F_z` are the up file's `interaction (cλ) J η z` and `force (cλ) J η z`; at `J = 0`
both vanish (the up file's `neutral`); the force at one whole splits over its shares, and at
`J_Q ≠ 0` each share's force is `F_z(J_m) = (J_m/J_Q)F_z(J_Q)` (the up file's `force_split`, its
fourth and fifth clauses, from the readings (vi)); `U` has zero derivative in the centre (the up
file's `no_centre_force`, from the readings (v) at `Xs = ℝ`); and `(z, J) ↦ (−z, −J)` keeps `U`
(`Ω_E` is odd in `z`) and reverses `F_z` (the up file's `signs`, its interaction and force
clauses), the latter since `∂_zΩ_E` is even in `z`. `signs`' source clauses (`K ↦ −K`) are
statements on EQP4's coefficient, not e1's, and are not drafted here. -/
theorem eqp4_member {ι : Type*} [Fintype ι] (c η J ζ l : ℝ) (Jm : ι → ℝ) :
    U (ΩE c η) J (ζ, l) = Quarks.Core.Types.ChargeCoupling.interaction (c * l) J η ζ ∧
    Fz (ΩE c η) J (ζ, l) = Quarks.Core.Types.ChargeCoupling.force (c * l) J η ζ ∧
    (Quarks.Core.Types.ChargeCoupling.interaction (c * l) 0 η ζ = 0 ∧
      Quarks.Core.Types.ChargeCoupling.force (c * l) 0 η ζ = 0) ∧
    (∑ m, Quarks.Core.Types.ChargeCoupling.force (c * l) (Jm m) η ζ =
      Quarks.Core.Types.ChargeCoupling.force (c * l) (∑ m, Jm m) η ζ) ∧
    ((∑ m, Jm m) ≠ 0 → ∀ m, Quarks.Core.Types.ChargeCoupling.force (c * l) (Jm m) η ζ =
      Jm m / (∑ m, Jm m) * Quarks.Core.Types.ChargeCoupling.force (c * l) (∑ m, Jm m) η ζ) ∧
    (∀ X : ℝ, HasDerivAt (fun _ : ℝ => Quarks.Core.Types.ChargeCoupling.interaction (c * l) J η ζ)
      0 X) ∧
    Quarks.Core.Types.ChargeCoupling.interaction (c * l) (-J) η (-ζ) =
      Quarks.Core.Types.ChargeCoupling.interaction (c * l) J η ζ ∧
    Quarks.Core.Types.ChargeCoupling.force (c * l) (-J) η (-ζ) =
      -Quarks.Core.Types.ChargeCoupling.force (c * l) J η ζ := by
  have R := uniform_turning_receiver_readings (ι := ι) (Xs := ℝ) (ΩE c η)
    ((ΩE_contDiff c η).differentiable one_ne_zero)
  have hU : ∀ J ζ, U (ΩE c η) J (ζ, l) = Quarks.Core.Types.ChargeCoupling.interaction (c * l) J η ζ :=
    fun J ζ => by simp only [U, ΩE, Quarks.Core.Types.ChargeCoupling.interaction]; ring
  have hF : ∀ J ζ, Fz (ΩE c η) J (ζ, l) = Quarks.Core.Types.ChargeCoupling.force (c * l) J η ζ :=
    fun J ζ => by
      simp only [Fz, dz_ΩE, Quarks.Core.Types.ChargeCoupling.force]; ring
  have h0 := (R.2.1 0 rfl).1 (ζ, l)
  refine ⟨hU J ζ, hF J ζ, ⟨by rw [← hU]; exact h0.1, by rw [← hF]; exact h0.2⟩, ?_, ?_, ?_, ?_,
    ?_⟩
  · simp only [← hF]; exact (R.2.2.2.2.1 Jm (ζ, l)).1
  · intro h m
    simp only [← hF]
    exact (R.2.2.2.2.1 Jm (ζ, l)).2 h m
  · intro X
    have hv := (R.2.2.1 J (ζ, l) ((X, 0) : ℝ × ℝ)).comp_hasDerivAt X
      ((hasDerivAt_id X).prodMk (hasDerivAt_const X (0 : ℝ)))
    rw [zero_apply] at hv
    rw [← hU]
    exact hv
  · unfold Quarks.Core.Types.ChargeCoupling.interaction
    rw [show η * -ζ = -(η * ζ) by ring, Real.sin_neg]
    ring
  · rw [← hF, ← hF]
    refine ((R.2.2.2.2.2.1 J ζ l).2 (Or.inr ?_))
    rw [dz_ΩE, dz_ΩE, mul_neg, cos_neg]

/-- The card's test (3.1; I-ec, "Test distinguishing forms"), computed from `dz_ΩE` and `dz_Ω2`;
it does not call the readings (e1's test; 3.1, 2.1): `Ω_E` and `½ cλ sin(2ηz)` have the same
initial slope in `z`, and at
`ηz = π/3` the force ratios `F_z(z)/F_z(0)` are `+1/2` and `−1/2`: a signed force at finite
amplitude tells the members apart, for every nonzero `J`, `cλ` and `η`. -/
theorem two_members_test (c η J l : ℝ) (hη : η ≠ 0) (hJ : J ≠ 0) (hc : c * l ≠ 0) :
    dz (ΩE c η) (0, l) = dz (Ω2 c η) (0, l) ∧
    Fz (ΩE c η) J (π / (3 * η), l) / Fz (ΩE c η) J (0, l) = 1 / 2 ∧
    Fz (Ω2 c η) J (π / (3 * η), l) / Fz (Ω2 c η) J (0, l) = -1 / 2 := by
  have e1 : η * (π / (3 * η)) = π / 3 := by field_simp
  have e2 : 2 * η * (π / (3 * η)) = π - π / 3 := by field_simp; ring
  have hne : J * (c * l * η) ≠ 0 := mul_ne_zero hJ (mul_ne_zero hc hη)
  refine ⟨by rw [dz_ΩE, dz_Ω2]; simp, ?_, ?_⟩
  · simp only [Fz, dz_ΩE, e1, mul_zero, cos_zero, mul_one, cos_pi_div_three]
    field_simp
    exact div_self hc
  · simp only [Fz, dz_Ω2, e2, mul_zero, cos_zero, mul_one, cos_pi_sub, cos_pi_div_three]
    field_simp
    rw [div_self hc]

/-- Instance of `SpaceChargeCoupling.uniform_turning_receiver` at `Ω = Ω_E` and one electric
mode (e1's test: "Ω = Ω_E returns `receiver_power`"). Under e1's In (`κ_E, μ, ω_Q > 0`, a `C¹`
setting), the four conclusions of `Patterns.Analysis.Receivers.receiver_power`, word for word:
on e1's In, narrower than `receiver_power`'s own hypotheses; `receiver_power_full` is the
instance at that strength. -/
theorem receiver_power_instance {κ ω μ ωQ g κQ qs C η : ℝ} (hκ : 0 < κ) (hμ : 0 < μ)
    (hωQ : 0 < ωQ) {z p lam X₁ X₂ P₁ P₂ lam' : ℝ → ℝ}
    (hlam : ∀ t, HasDerivAt lam (lam' t) t) (hlam' : Continuous lam')
    (hz : ∀ t, HasDerivAt z (p t / κ) t)
    (hp : ∀ t, HasDerivAt p (-κ * ω ^ 2 * z t -
      g * κQ * qs * lam t * C * η * Real.cos (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t)) t)
    (hX₁ : ∀ t, HasDerivAt X₁ (P₁ t / μ - g * κQ * qs * lam t * C * Real.sin (η * z t) * X₂ t) t)
    (hX₂ : ∀ t, HasDerivAt X₂ (P₂ t / μ + g * κQ * qs * lam t * C * Real.sin (η * z t) * X₁ t) t)
    (hP₁ : ∀ t, HasDerivAt P₁ (-μ * ωQ ^ 2 * X₁ t - g * κQ * qs * lam t * C * Real.sin (η * z t) * P₂ t) t)
    (hP₂ : ∀ t, HasDerivAt P₂ (-μ * ωQ ^ 2 * X₂ t + g * κQ * qs * lam t * C * Real.sin (η * z t) * P₁ t) t)
    (t : ℝ) :
    HasDerivAt (fun t => X₁ t * P₂ t - X₂ t * P₁ t) 0 t ∧
    HasDerivAt (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2) 0 t ∧
    HasDerivAt (fun t => p t ^ 2 / (2 * κ) + κ * ω ^ 2 * z t ^ 2 / 2)
      ((-(g * κQ * qs * lam t * C * (X₁ t * P₂ t - X₂ t * P₁ t)) * η * Real.cos (η * z t)) *
        (p t / κ)) t ∧
    HasDerivAt (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2 +
      (p t ^ 2 / (2 * κ) + κ * ω ^ 2 * z t ^ 2 / 2) +
      g * κQ * qs * lam t * C * Real.sin (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t))
      (g * κQ * qs * C * lam' t * Real.sin (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t)) t := by
  set c := g * κQ * qs * C with hc
  have hJ : ∀ s, JQ (fun _ : Unit => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) s =
      X₁ s * P₂ s - X₂ s * P₁ s := fun s => by simp [JQ, circulation]
  have hΩ : ∀ s, ΩE c η (z s, lam s) = g * κQ * qs * lam s * C * Real.sin (η * z s) := fun s => by
    simp only [ΩE, hc]; ring
  obtain ⟨hi, -, hii, hiii, -, -⟩ := uniform_turning_receiver (ι := Unit) (fun _ => μ) (fun _ => ωQ)
    (fun _ => hμ) (fun _ => hωQ) (ω := ω) hκ (ΩE c η) (ΩE_contDiff c η) lam lam' hlam hlam'
    (fun _ => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) z p
    (fun _ s => (hX₁ s).congr_deriv (by rw [hΩ])) (fun _ s => (hX₂ s).congr_deriv (by rw [hΩ]))
    (fun _ s => (hP₁ s).congr_deriv (by rw [hΩ]; ring)) (fun _ s => (hP₂ s).congr_deriv (by rw [hΩ]; ring))
    hz (fun s => (hp s).congr_deriv (by rw [hJ, dz_ΩE, hc]; ring))
  refine ⟨?_, ?_, ?_, ?_⟩
  · have e : (fun t => X₁ t * P₂ t - X₂ t * P₁ t) = fun _ => X₁ 0 * P₂ 0 - X₂ 0 * P₁ 0 :=
      funext fun s => (hi () s).1
    rw [e]; exact hasDerivAt_const t _
  · have e : (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2) =
        fun _ => modeH μ ωQ (X₁ 0) (X₂ 0) (P₁ 0) (P₂ 0) := funext fun s => (hi () s).2.1
    rw [e]; exact hasDerivAt_const t _
  · refine (hii t).2.congr_deriv ?_
    simp only [Fz, dz_ΩE, hJ, hc]; ring
  · have e : (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2 +
        (p t ^ 2 / (2 * κ) + κ * ω ^ 2 * z t ^ 2 / 2) +
        g * κQ * qs * lam t * C * Real.sin (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t)) =
        fun s => ∑ m : Unit, modeH ((fun _ => μ) m) ((fun _ => ωQ) m) ((fun _ => X₁) m s)
          ((fun _ => X₂) m s) ((fun _ => P₁) m s) ((fun _ => P₂) m s) +
          receiverH κ ω (z s) (p s) +
          U (ΩE c η) (JQ (fun _ : Unit => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) s) (z s, lam s) := by
      funext s
      simp only [Finset.univ_unique, Finset.sum_singleton, modeH, receiverH, U, hJ, hΩ]
      ring
    rw [e]
    refine (hiii t).congr_deriv ?_
    rw [hJ, dl_ΩE, hc]; ring

/-- Instance of `SpaceChargeCoupling.uniform_turning_receiver_rates` at `Ω = Ω_E` and one electric
mode (e1's test: "Ω = Ω_E returns `receiver_power`"), at `receiver_power`'s own strength:
`Patterns.Analysis.Receivers.receiver_power`'s hypotheses (`κ ≠ 0`, `μ ≠ 0`, every `ω_Q`, every
differentiable setting, no continuity of `λ̇`) and its four conclusions, word for word. -/
theorem receiver_power_full {κ ω μ ωQ g κQ qs C η : ℝ} (hκ : κ ≠ 0) (hμ : μ ≠ 0)
    {z p lam X₁ X₂ P₁ P₂ lam' : ℝ → ℝ}
    (hlam : ∀ t, HasDerivAt lam (lam' t) t)
    (hz : ∀ t, HasDerivAt z (p t / κ) t)
    (hp : ∀ t, HasDerivAt p (-κ * ω ^ 2 * z t -
      g * κQ * qs * lam t * C * η * Real.cos (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t)) t)
    (hX₁ : ∀ t, HasDerivAt X₁ (P₁ t / μ - g * κQ * qs * lam t * C * Real.sin (η * z t) * X₂ t) t)
    (hX₂ : ∀ t, HasDerivAt X₂ (P₂ t / μ + g * κQ * qs * lam t * C * Real.sin (η * z t) * X₁ t) t)
    (hP₁ : ∀ t, HasDerivAt P₁ (-μ * ωQ ^ 2 * X₁ t - g * κQ * qs * lam t * C * Real.sin (η * z t) * P₂ t) t)
    (hP₂ : ∀ t, HasDerivAt P₂ (-μ * ωQ ^ 2 * X₂ t + g * κQ * qs * lam t * C * Real.sin (η * z t) * P₁ t) t)
    (t : ℝ) :
    HasDerivAt (fun t => X₁ t * P₂ t - X₂ t * P₁ t) 0 t ∧
    HasDerivAt (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2) 0 t ∧
    HasDerivAt (fun t => p t ^ 2 / (2 * κ) + κ * ω ^ 2 * z t ^ 2 / 2)
      ((-(g * κQ * qs * lam t * C * (X₁ t * P₂ t - X₂ t * P₁ t)) * η * Real.cos (η * z t)) *
        (p t / κ)) t ∧
    HasDerivAt (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2 +
      (p t ^ 2 / (2 * κ) + κ * ω ^ 2 * z t ^ 2 / 2) +
      g * κQ * qs * lam t * C * Real.sin (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t))
      (g * κQ * qs * C * lam' t * Real.sin (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t)) t := by
  set c := g * κQ * qs * C with hc
  have hJ : ∀ s, JQ (fun _ : Unit => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) s =
      X₁ s * P₂ s - X₂ s * P₁ s := fun s => by
    simp [JQ, circulation]
  have hΩ : ∀ s, ΩE c η (z s, lam s) = g * κQ * qs * lam s * C * Real.sin (η * z s) :=
    fun s => by simp only [ΩE, hc]; ring
  obtain ⟨hi, hii, hiii, hiv⟩ := uniform_turning_receiver_rates (ι := Unit) (fun _ => μ)
    (fun _ => ωQ) (fun _ => hμ)
    (ω := ω) hκ (ΩE c η) ((ΩE_contDiff c η).differentiable one_ne_zero) lam lam' hlam
    (fun _ => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) z p
    (fun _ s => (hX₁ s).congr_deriv (by rw [hΩ])) (fun _ s => (hX₂ s).congr_deriv (by rw [hΩ]))
    (fun _ s => (hP₁ s).congr_deriv (by rw [hΩ]; ring))
    (fun _ s => (hP₂ s).congr_deriv (by rw [hΩ]; ring))
    hz (fun s => (hp s).congr_deriv (by rw [hJ, dz_ΩE, hc]; ring)) t
  refine ⟨?_, hii (), ?_, ?_⟩
  · have e : JQ (fun _ : Unit => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) =
        fun t => X₁ t * P₂ t - X₂ t * P₁ t := funext hJ
    rw [e] at hi
    exact hi
  · refine hiii.congr_deriv ?_
    simp only [Fz, dz_ΩE, hJ, hc]; ring
  · have e : (fun t => (P₁ t ^ 2 + P₂ t ^ 2) / (2 * μ) + μ * ωQ ^ 2 * (X₁ t ^ 2 + X₂ t ^ 2) / 2 +
        (p t ^ 2 / (2 * κ) + κ * ω ^ 2 * z t ^ 2 / 2) +
        g * κQ * qs * lam t * C * Real.sin (η * z t) * (X₁ t * P₂ t - X₂ t * P₁ t)) =
        fun s => ∑ m : Unit, modeH ((fun _ => μ) m) ((fun _ => ωQ) m) ((fun _ => X₁) m s)
          ((fun _ => X₂) m s) ((fun _ => P₁) m s) ((fun _ => P₂) m s) +
          receiverH κ ω (z s) (p s) +
          U (ΩE c η) (JQ (fun _ : Unit => X₁) (fun _ => X₂) (fun _ => P₁) (fun _ => P₂) s)
            (z s, lam s) := by
      funext s
      simp only [Finset.univ_unique, Finset.sum_singleton, modeH, receiverH, U, hJ, hΩ]
      ring
    rw [e]
    refine hiv.congr_deriv ?_
    rw [hJ, dl_ΩE, hc]; ring

/-- **3.7, the class of the joint reversal: a step.** For every differentiable member `Ω`:
`∂_zΩ` is even in `z` at every `λ` exactly when `Ω(·, λ) − Ω(0, λ)` is odd in `z` at every `λ`
(`Ω(−z, λ) + Ω(z, λ) = 2Ω(0, λ)`). Mathematics. -/
theorem dz_even_iff_odd {Ω : ℝ × ℝ → ℝ} (hΩ : Differentiable ℝ Ω) :
    (∀ ζ l, dz Ω (-ζ, l) = dz Ω (ζ, l)) ↔ (∀ ζ l, Ω (-ζ, l) + Ω (ζ, l) = 2 * Ω (0, l)) := by
  have hg : ∀ l ζ, HasDerivAt (fun x => Ω (-x, l) + Ω (x, l)) (-dz Ω (-ζ, l) + dz Ω (ζ, l)) ζ := by
    intro l ζ
    have h1 := hasDerivAt_along hΩ (hasDerivAt_neg ζ) (hasDerivAt_const ζ l)
    have h2 := hasDerivAt_along hΩ (hasDerivAt_id ζ) (hasDerivAt_const ζ l)
    exact (h1.add h2).congr_deriv (by simp only [id]; ring)
  constructor
  · intro h ζ l
    have hd : ∀ x, HasDerivAt (fun x => Ω (-x, l) + Ω (x, l)) 0 x := fun x => by
      have := hg l x
      rwa [h x l, neg_add_cancel] at this
    have := is_const_of_deriv_eq_zero (fun x => (hd x).differentiableAt) (fun x => (hd x).deriv) ζ 0
    simp only [neg_zero] at this
    rw [this]; ring
  · intro h ζ l
    have hc : HasDerivAt (fun x => Ω (-x, l) + Ω (x, l)) 0 ζ := by
      have e : (fun x => Ω (-x, l) + Ω (x, l)) = fun _ => 2 * Ω (0, l) := funext fun x => h x l
      rw [e]; exact hasDerivAt_const _ _
    have := (hg l ζ).unique hc
    linarith

/-- **The family form of the corrected 3.7** (space-charge-coupling 3.7, e1 (vi′)). For every
differentiable member `Ω` of the family: the joint reversal `(z, J) ↦ (−z, −J)` reverses `F_z` at
every `(J, z, λ)` exactly when `Ω(·, λ) − Ω(0, λ)` is odd in `z` at every `λ`. EQP4's `Ω_E`
(`cλ sin ηz`) and the second member (`½cλ sin 2ηz`) are such members; so is every odd `Ω` plus any
`z`-free term, which gives no force. DERIVED (mathematics) from (vi′) and `dz_even_iff_odd`;
premises as `uniform_turning_receiver`. -/
theorem joint_reversal_family_iff {Ω : ℝ × ℝ → ℝ} (hΩ : Differentiable ℝ Ω) :
    (∀ J ζ l, Fz Ω (-J) (-ζ, l) = -Fz Ω J (ζ, l)) ↔
      (∀ ζ l, Ω (-ζ, l) + Ω (ζ, l) = 2 * Ω (0, l)) := by
  rw [← dz_even_iff_odd hΩ]
  have R := (uniform_turning_receiver_readings (ι := Unit) (Xs := ℝ) Ω hΩ).2.2.2.2.2.1
  constructor
  · intro h ζ l
    rcases (R 1 ζ l).1 (h 1 ζ l) with h1 | h1
    · exact absurd h1 one_ne_zero
    · exact h1
  · intro h J ζ l
    exact (R J ζ l).2 (Or.inr (h ζ l))

/-- **3.7 as written does not hold for the whole family** (gate point 5a: the false case carried
by a general statement). The family (every `C¹` function `Ω` of `(z, λ)`, with no centre argument)
has a member and a point at which the joint reversal `(z, J) ↦ (−z, −J)` does not reverse `F_z`:
`Ω = z²/2` at `J = 1`, `z = 1`. DERIVED (mathematics), by its own computation; `joint_reversal_toy`
illustrates it and is not used. -/
theorem joint_reversal_fails_in_family :
    ∃ Ω : ℝ × ℝ → ℝ, ContDiff ℝ 1 Ω ∧ ∃ J ζ l : ℝ, Fz Ω (-J) (-ζ, l) ≠ -Fz Ω J (ζ, l) := by
  refine ⟨fun q => q.1 ^ 2 / 2, by fun_prop, 1, 1, 0, ?_⟩
  have hd : ∀ ζ, dz (fun q : ℝ × ℝ => q.1 ^ 2 / 2) (ζ, 0) = ζ := fun ζ => by
    refine dz_eq (by fun_prop) ?_
    have h : HasDerivAt (fun x : ℝ => x ^ 2 / 2) ζ ζ := by
      have := (hasDerivAt_pow 2 ζ).div_const 2
      convert this using 1; norm_num
    exact h
  simp only [Fz, hd]
  norm_num

/-- TOY CALCULATION (not load bearing). This is a toy calculation to help explain the general
counterexample above. It is not load bearing and is not required for the proof. It illustrates
`joint_reversal_fails_in_family` and `uniform_turning_receiver_readings` (vi′): the member
`Ω(z, λ) = z²/2` (`C¹`, no centre argument) at `J = 1`, `z = 1` has `F_z(−J, −z) = −1` and
`−F_z(J, z) = +1`, so 3.7's joint reversal `(z, J_Q) ↦ (−z, −J_Q)` does not hold for every member
of the family; (vi′) states exactly where it holds. -/
theorem joint_reversal_toy (l : ℝ) :
    Fz (fun q : ℝ × ℝ => q.1 ^ 2 / 2) (-1) (-1, l) = -1 ∧
      -Fz (fun q : ℝ × ℝ => q.1 ^ 2 / 2) 1 (1, l) = 1 := by
  have hd : ∀ ζ, dz (fun q : ℝ × ℝ => q.1 ^ 2 / 2) (ζ, l) = ζ := fun ζ => by
    refine dz_eq (by fun_prop) ?_
    have h : HasDerivAt (fun x : ℝ => x ^ 2 / 2) ζ ζ := by
      have := (hasDerivAt_pow 2 ζ).div_const 2
      convert this using 1; norm_num
    exact h
  simp only [Fz, hd]
  norm_num

end SpaceChargeCoupling

#print axioms ObjectGeometry.modal_totals_kept
#print axioms ObjectGeometry.phase_evolution_keeps_summable_totals
#print axioms ObjectGeometry.clock_change_canonical
#print axioms ObjectGeometry.clock_change_canonical_batch2
#print axioms ObjectGeometry.weightedTotal_phaseMap_instance
#print axioms ObjectGeometry.form_modal_sum
#print axioms ObjectGeometry.modal_energy_sum
#print axioms ObjectGeometry.fixed_end_interval_spectrum
#print axioms ObjectGeometry.fixed_end_interval_fields
#print axioms ObjectGeometry.degree_one_least_energy
#print axioms ObjectGeometry.interval_least_energy
#print axioms ObjectGeometry.integral_shift_two_pi
#print axioms ObjectGeometry.periodic_cos_nat
#print axioms ObjectGeometry.periodic_sin_nat
#print axioms ObjectGeometry.circle_modes_general_spectrum
#print axioms ObjectGeometry.circle_profiles_any_phase
#print axioms ObjectGeometry.circle_profile_zeros
#print axioms ObjectGeometry.circle_least_energy
#print axioms ObjectGeometry.circle_form_pairing
#print axioms ObjectGeometry.circle_scaling
#print axioms ObjectGranularity.granularity_two_form_period
#print axioms ObjectGranularity.lineChart_injective
#print axioms ObjectGranularity.canonical_form_exterior_derivative
#print axioms ObjectGranularity.canonical_form_exterior_derivative_R2
#print axioms ObjectGranularity.two_form_descends
#print axioms ObjectGranularity.lift_derivative
#print axioms ObjectGranularity.granularity_two_form_on_leaf
#print axioms ObjectGranularity.granularity_two_form_on_leaf_R2
#print axioms ObjectGranularity.every_line_has_a_chart
#print axioms ObjectGranularity.admitted_readings_differ_by_unit
#print axioms ObjectGranularity.return_routes_test
#print axioms SpaceChargeCoupling.free_solution
#print axioms SpaceChargeCoupling.hasDerivAt_along
#print axioms SpaceChargeCoupling.mode_turning
#print axioms SpaceChargeCoupling.uniform_turning_receiver
#print axioms SpaceChargeCoupling.uniform_turning_receiver_rates
#print axioms SpaceChargeCoupling.uniform_turning_receiver_readings
#print axioms SpaceChargeCoupling.dz_eq
#print axioms SpaceChargeCoupling.dl_eq
#print axioms SpaceChargeCoupling.ΩE_contDiff
#print axioms SpaceChargeCoupling.Ω2_contDiff
#print axioms SpaceChargeCoupling.dz_ΩE
#print axioms SpaceChargeCoupling.dl_ΩE
#print axioms SpaceChargeCoupling.dz_Ω2
#print axioms SpaceChargeCoupling.eqp4_member
#print axioms SpaceChargeCoupling.two_members_test
#print axioms SpaceChargeCoupling.receiver_power_instance
#print axioms SpaceChargeCoupling.receiver_power_full
#print axioms SpaceChargeCoupling.dz_even_iff_odd
#print axioms SpaceChargeCoupling.joint_reversal_family_iff
#print axioms SpaceChargeCoupling.joint_reversal_fails_in_family
#print axioms SpaceChargeCoupling.joint_reversal_toy
```

### Lean output

`lake -d LEAN\patterns env lean fix_drafts_7/GeneralBatch4.lean`, run from `LEAN\patterns_codex2\`, Sunday 6 December 2026, 00:31:47 to 00:31:57 PST (by `date`), exit 0; this edition's output, word for word:

```text
'ObjectGeometry.modal_totals_kept' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.phase_evolution_keeps_summable_totals' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.clock_change_canonical' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.clock_change_canonical_batch2' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.weightedTotal_phaseMap_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.form_modal_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.modal_energy_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.fixed_end_interval_spectrum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.fixed_end_interval_fields' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.degree_one_least_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.interval_least_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.integral_shift_two_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.periodic_cos_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.periodic_sin_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_modes_general_spectrum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_profiles_any_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_profile_zeros' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_least_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_form_pairing' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_scaling' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.granularity_two_form_period' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.lineChart_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.canonical_form_exterior_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.canonical_form_exterior_derivative_R2' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.two_form_descends' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.lift_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.granularity_two_form_on_leaf' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.granularity_two_form_on_leaf_R2' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.every_line_has_a_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.admitted_readings_differ_by_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.return_routes_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.free_solution' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.hasDerivAt_along' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.mode_turning' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.uniform_turning_receiver' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.uniform_turning_receiver_rates' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.uniform_turning_receiver_readings' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dl_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.ΩE_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.Ω2_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_ΩE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dl_ΩE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_Ω2' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.eqp4_member' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.two_members_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.receiver_power_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.receiver_power_full' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_even_iff_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.joint_reversal_family_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.joint_reversal_fails_in_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.joint_reversal_toy' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The first draft's run (DRAFT-BATCH-4-CLAUDE, 43 declarations, before the corrections), kept as it was: `lake -d LEAN\patterns env lean batch4_claude/GeneralBatch4.lean`, run from `LEAN\patterns_codex2\`, Saturday 5 December 2026, 23:46:18 to 23:46:26 PST (by `date`), exit 0; the output, word for word:

```text
'ObjectGeometry.modal_totals_kept' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.phase_evolution_keeps_summable_totals' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.clock_change_canonical' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.clock_change_canonical_batch2' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.weightedTotal_phaseMap_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.form_modal_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.modal_energy_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.fixed_end_interval_spectrum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.fixed_end_interval_fields' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.degree_one_least_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.interval_least_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.integral_shift_two_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.periodic_cos_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.periodic_sin_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_modes_general_spectrum' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_profiles_any_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_profile_zeros' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_least_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGeometry.circle_scaling' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.granularity_two_form_period' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.canonical_form_exterior_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.two_form_descends' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.lift_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.granularity_two_form_on_leaf' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.every_line_has_a_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.admitted_readings_differ_by_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'ObjectGranularity.return_routes_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.free_solution' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.hasDerivAt_along' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.mode_turning' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.uniform_turning_receiver' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.uniform_turning_receiver_readings' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dl_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.ΩE_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.Ω2_contDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_ΩE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dl_ΩE' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.dz_Ω2' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.eqp4_member' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.two_members_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.receiver_power_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpaceChargeCoupling.joint_reversal_toy' depends on axioms: [propext, Classical.choice, Quot.sound]
```
