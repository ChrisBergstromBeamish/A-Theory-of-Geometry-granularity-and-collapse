**State, Sun 6 Dec 2026, 00:08 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read (with `PREMISE_RULE.md` whole, the proof gate's logic and its ten tests, `WORDS.md`); GR_PROMPT.md read (section 4, A3.1 to A3.4: e1 (iii) is read with A3.1, `object-geometry` c1 (ii) with A3.2 and DT-5; the draft states no clock-rate or gravity result of its own). Read: the brief (SERIES_WAVE_1 COMMON and "Added 21:36"), the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, the model report `docs\general-batch-2\reviews\CHECK-DRAFT-GENERAL-BATCH-2.md`, the task `codex_tasks\DRAFT_GENERAL_BATCH_4.md`, the three specifications at the cards and the rows the cards cite (`object-geometry` whole; `object-granularity` 3.2 to 3.9 and its cards; `space-charge-coupling` working title, 3.1 to 3.10, e1, G8, list (a)), the draft whole, `DRAFT_REPLY.md` (its prose and its output block; its code block is the Lean file byte for byte), and in the Lean root the library statements named below (about 330 KB). **Headline.** My copy compiles: exit 0, 43 declarations, every one on `propext`, `Classical.choice`, `Quot.sound` only, no other diagnostic; the 43 axiom lines equal the reply's line for line. My ten statements K1 to K10 (12 declarations) compile on the same three axioms. **Verdicts on the 43 declarations: 26 AGREE, 17 AGREE AFTER CORRECTION, 0 DOES NOT AGREE.** On the six claims the brief names: (1) the two GAPs are outside what the specifications freeze, and nothing cites them as proved, but two sentences claim a little more than (ii) proves, and the specifications' own frozen "(ii)/(iii) a member of c2's class, so c3 applies" depends on the GAPs (D4, OG2); (2) 3.7 is false as written, the counterexample and the iff are right, and the iff is the strongest pointwise statement; its family form is K5b; (3) right: K1 is a general counterexample, and the draft names both extra hypotheses (its "closed" is closability, weaker than c2's closed form, so the theorem is stronger); (4) right, and more: by K7 the rate clauses need neither ω > 0 nor ω_{Q,m} > 0 nor a continuous λ̇, so `receiver_power` becomes an instance at its own strength (K7b, gate G6); (5) not as stated: the Lean class is maps C² on all of ℝ × ℝ; K2 and K3 prove (i) at each point of every chart of any dimension; (6) zero STOPs holds; `RollsOccur` appears nowhere and no collapse premise is needed. One claim of the reply does not agree: the built module labels TRIP-PHASE AXIOM, not UNTRACED (D9). Changed under me: `object-granularity` SPEC at 23:47 (SERIES-ALIGN-5, A4-1, A4-2: rows 3.5 (v), 3.8 and For the controller 1; no card of this batch touched); the batch-2 draft at 23:10 (fix round 5), so the draft's copy of its statement is the superseded one (D1). Next: the project manager.

# CHECK-DRAFT-GENERAL-BATCH-4: the independent check of the draft of seven general cards of three specifications

## 0. What was checked, and how

- **The draft:** `docs\general-batch-4\codex_draft\GeneralBatch4.lean` (sha256 `fe993fd2…02779e1`), identical byte for byte to the code block of `DRAFT_REPLY.md` and to the drafter's working copy `LEAN\patterns_codex2\batch4_claude\GeneralBatch4.lean` (read for its hash only). Written by a Claude agent in Codex's place; its words were read as data.
- **Compiled:** a copy, `LEAN\patterns_codex2\check_general_batch_4\GeneralBatch4_copy.lean`, with `lake -d LEAN\patterns env lean <copy>` run from `LEAN\patterns_codex2\` (the draft imports `CollapseFromObservation.TotalsKept`, whose build exists only in `patterns`; `patterns_codex2` has its source and no build, so the reply's reason holds). 9 s, exit 0, output `run1_output.txt`: 43 lines, each `[propext, Classical.choice, Quot.sound]`. Free memory 19.1 GB before the run; one Lean process at a time; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`, nor in any `Drafts\` folder.
- **The checker's statements:** `GeneralBatch4Check.lean` (the draft plus `K_part.lean`, K1 to K10, 12 declarations), compiled the same way: exit 0, no warning, all 55 declarations on the three standard axioms (`check_run2.txt`). No axiom beyond `propext`, `Classical.choice`, `Quot.sound` appears anywhere.
- **The specifications against the task:** the task (23:03) calls every card "frozen in its specification's list (c)". Three are not: `object-geometry` c3 ("Freeze after c2"), `object-granularity` c1 (i) ("once T1 fixes the chart form"), `space-charge-coupling` e1 ("Freeze: after T1"). The drafter drafted them against the text as it stands and says so for c3 and c1 (i); for e1 it does not. Snapshots of the three SPECs at 23:48 are in `check_general_batch_4\spec_snapshots\`; at 00:06 their hashes were unchanged.
- **Numbers:** every number in the draft and in K1 to K10 is exact (whole numbers, 1/2, π); no physical constant enters (s, ħ, κ_E, G are free or absent). Lean checks each value exactly; no separate recomputation was needed.

Gate column below: G = a general statement that carries a card or a clause of one; C = a general corollary; I = a substitution into a general statement (general in what is left, no fixed number); T-c = a test the specification names; St = a private step inside a card's proof; M = a lemma on one member of the family; T = toy calculation (gate point 5a).

## 1. `object-geometry`: c1 `modal_totals_kept`, c3 `modal_energy_sum`, c4 `fixed_end_interval_general`, c6 `circle_modes_general`

### 1a. Verdicts, with the class each is shown for

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `modal_totals_kept` | c1 | every index type J (countable not needed), every b, b′ : J → ℂ with ‖b′_j‖ = ‖b_j‖, every q, every c: (i) summable and equal sums when q‖b‖² is summable; (ii) Σ'(cq)‖b′‖² = cΣ'q‖b‖² with no summability; (iii) every `HasSum`; (iv) every finite set | G, stronger than the card | AGREE |
| `phase_evolution_keeps_summable_totals` | c1 (i), FE-1's name | every J, q, θ, b with q‖b‖² summable: b′ = b e^{iθ} | I | AGREE |
| `clock_change_canonical` | c1 (ii)'s name | every J, ω, m, b, f, every E, A given as sums: fE and A | I | AGREE |
| `clock_change_canonical_batch2` | c1's call of batch 2 | the statement of batch 2's `InternalModes.clock_change_canonical` as Codex first wrote it (the three series sums required together) | I | AGREE AFTER CORRECTION (D1) |
| `weightedTotal_phaseMap_instance` | c1 test | every n, q, θ, b | I | AGREE AFTER CORRECTION (D2) |
| `form_modal_sum` | c3 step 2 | every real inner-product H with a Hilbert basis e (any index), λ ≥ 0, every submodule D holding the modes, every symmetric nonnegative bilinear 𝔟 on D that is lower semicontinuous on D and has each mode as an eigenmode against every ψ ∈ D: Σλ_j⟨e_j, φ⟩² = 𝔟(φ, φ) for every φ ∈ D | G | AGREE AFTER CORRECTION (D3) |
| `modal_energy_sum` | c3 | the same class, every K, d, r, every φ ∈ D, φ̇ ∈ H: (i) E = ΣE_j; (ii) with K ≥ 0 and every ω_j > 0: \|b_j\|² = E_j/ω_j, E = Σω_j\|b_j\|², and Q = Σ\|b_j\|² summable when the ω_j have a positive lower bound | G | AGREE AFTER CORRECTION (D3; OG1, OG4) |
| `fixed_end_interval_spectrum` | c4 (i) | every real inner-product V (finite dimension not needed), L > 0, λ, every u twice differentiable within [0, L]: λ = (nπ)², u = sin(nπξ/L)·c, and the converse | G, stronger than the card | AGREE |
| `fixed_end_interval_fields` | c4 (ii), the fields | every L > 0, every v, n, m ≥ 1, a, b ∈ V: orthonormal modes, the form's pairing of the modes (nπ)²δ_nm⟨a, b⟩, ω_n = nπv/L, the separated wave solves ü = v²u_ξξ | G | AGREE AFTER CORRECTION (D4) |
| `degree_one_least_energy` | G-d at degree one (c4 (ii), c6 (iii)) | every ι, degrees ≥ 1, w₁ > 0, A ≥ 0 with sums: w₁Q ≤ E, equality ⟺ all action in degree one | C (labelled "Instance of `modal_minimum`") | AGREE AFTER CORRECTION (D5) |
| `interval_least_energy` | c4 (ii) | every v, L > 0, w = πv/L | I | AGREE |
| `integral_shift_two_pi`, `periodic_cos_nat`, `periodic_sin_nat` | c6 (ii) steps | every 2π-periodic f, θ₀, n | St | AGREE |
| `circle_modes_general_spectrum` | c6 (i) | every complete real inner-product V (every finite-dimensional V an instance; completeness gives the V-valued mean its meaning), every λ, u twice differentiable, 2π-periodic, of zero mean: λ = n², u = cos nθ·u(0) + sin nθ·u′(0)/n, and the converse | G | AGREE |
| `circle_profiles_any_phase` | c6 (ii) | every θ₀, n, m ≥ 1, v, w ∈ V: cos and sin profiles orthonormal, cos ⟂ sin, zero means | G | AGREE (cite `Spectra.profile_overlap`, its V = ℝ cosine clause at a = b: D6) |
| `circle_profile_zeros` | c6 (ii) | every θ₀, n ≥ 1: zeros exactly at θ₀ + (2j + 1)π/(2n), j ∈ ℤ, and j = 0, …, 2n − 1 in one turn | G | AGREE |
| `circle_least_energy` | c6 (iii), its G-d part | every ν, F > 0, w = ν√F | I | AGREE AFTER CORRECTION (D6) |
| `circle_scaling` | c6 (iv) | every κ, ν, F, ω, d: E, every E_j and every E_j/ω_j times d²; for κ > 0, ω_j > 0, a nonempty index: the positive actions are (0, ∞), inf 0, none least | G | AGREE |

**Each card at full strength?** c1: yes, and stronger (any index type; (ii) unconditional; (iii), (iv) added). c3: yes on its class, with the two hypotheses the card does not name (section 1c). c4: (i) yes and stronger (V any real inner-product space); (ii) carries every field that does not depend on (iii) (D4, OG2); (iii) GAP for T1, as the SPEC freezes it. c6: (i), (ii), (iv) yes; (iii) carries G-d at degree one, and not the circle form's pairing of its modes, which K9 adds; (v) GAP for T1.

**Members of each class:** c1, c4, c6 obvious (b = b′ = 0; n = 1, any L, V = ℝ); c3: H = ℝ^N with its standard basis and 𝔟(x, y) = Σλ_jx_jy_j meets every hypothesis, `heig` included.

### 1b. The two GAPs (claim 1)

- **Outside what is frozen:** yes. The SPEC says "(iii) every finite-energy datum is the energy-norm limit of its truncations … GAP for T1"; "Freeze (i), (ii) now; (iii) after T1", and for c6 "(v) completeness on the energy domain: GAP for T1"; "Freeze (i) to (iv) now; (v) after T1". The draft leaves both as comments (lines 459 to 464, 739 to 747); no `sorry`, no Lean statement.
- **Never cited as proved:** no theorem uses them, and the reply's finding 6 says c3's tests on the interval wait on (iii). Two sentences claim a little more than is proved: the docstring of `fixed_end_interval_fields` says "each mode an eigenmode of the form", but the theorem proves the form's pairing of the modes among themselves; c3's `heig` is the relation against every ψ of the energy domain, which needs T1's domain; and the reply's c4 row says "(ii) proves its content field by field", but membership in c2's class needs a complete family, which is (iii). D4.
- **Is everything else independent of them?** In the draft, yes. In the specifications, no: c4 (ii) and c6 (iii) read "a member of c2's class, so c3, c1 and `modal_minimum` apply", and c2's class has "a complete orthonormal family"; so the frozen (ii) and (iii) contain (iii) and (v). OG2 splits them. The GAP itself splits too (OG3): the L² completeness of the modes is pure mathematics that does not wait on T1 (Mathlib holds the Fourier Hilbert basis of L² on the circle); only the energy domain, and the form's closedness and eigenmode relation on it, are T1's. With both and c3's own proof, 𝔮(φ − P_Fφ) = 𝔮(φ) − Σ_Fλ_jx_j² → 0 gives (iii).
- **The c6 (v) note** is right: `Pilot.Closed.inertia_modal_identification_goal_closed` is the C¹, V = ℝ case (read at its target, `Patterns.Analysis.Targets.inertia_modal_identification_goal`).

### 1c. c3 and c2 (claim 3)

The reply's finding is right. **K1** (general, gate point 5a): for every real inner-product space with a Hilbert basis having two modes i ≠ j, the form 𝔟(x, y) = ⟪x, y⟫ + (⟪eᵢ, x⟫⟪eⱼ, y⟫ + ⟪eⱼ, x⟫⟪eᵢ, y⟫)/2 on the whole space is symmetric, nonnegative, continuous (so closed), has 𝔮(e_k) = 1 = λ_k on every mode, and Σλ_k⟨e_k, φ⟩² = 2 ≠ 3 = 𝔮(φ) at φ = eᵢ + eⱼ; the eigenmode relation fails for it (by `form_modal_sum` itself). So c2's "modes e_j with 𝔮(e_j) = λ_j" does not give G-c. Nor does 𝔟-orthogonality of the modes: the Neumann form 𝔮(u) = ∫\|u′\|² on H¹(0, L), which is closed, with the Dirichlet sine basis has 𝔟(e_n, e_m) = (nπ/L)²δ_nm, yet at φ = 1 it gives 𝔮(φ) = 0 while Σλ_n⟨e_n, 1⟩² = Σ_{n odd} 8/L diverges; the end conditions must be the modes' own, which is what `heig` says.

The draft carries both extra hypotheses as named hypotheses, never hidden: `heig` (each mode an eigenmode against every ψ ∈ D) and `hclosed`. `hclosed` is lower semicontinuity of 𝔟(x, x) on D; every closed form has it, and it is equivalent to closability (if x_n → 0 in H and (x_n) is Cauchy for 𝔟, then 𝔟(x_n) ≤ liminf_m 𝔟(x_n − x_m)), which is weaker than closedness. So the theorem holds on c2's class and more; the docstring's "which for a nonnegative form is closedness" is not exact (D3). "Completeness of H is not used" says nothing: a Hilbert basis makes H complete (D3). c3's energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) is a field c2 does not list (OG1).

On Q = Σ\|b_j\|²: summable for every finite-energy datum exactly when the ω_j have a positive lower bound (K > 0): the draft proves "if"; "only if" by a datum φ = 0, ẋ_{j_k} = 2^{−k} on modes with ω_{j_k} ≤ 4^{−k}. All seven Forms have ω_j ≥ ω₁ > 0 (OG4).

### 1d. Premise table and law list

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| Free evolution b′_j = b_je^{iθ_j}, θ_j = −ω_j(u − u*) (GEO-X-20) | c1 (i), physical reading | UNTRACED (on the Form) | right |
| dτ_a = f dT (DT-5, a3); A3.2 | c1 (ii), physical reading | UNTRACED until a3; DEFINITION | right (G-e's labels) |
| `phaseMap` read as the collapse's coefficient-phase form (COLLAPSE-FORM, "MS A3's form, UNTRACED as a general law"); `weightedTotal` as ATTR-READ (UNTRACED) | c1's test | not named | name them; nothing rests on them, the identity holds for every θ and q (D2, OG6) |
| c2's fields: Hilbert basis, λ ≥ 0, domain D, symmetric nonnegative form, lower semicontinuous, `heig` | c3 | "c2, to freeze; UNTRACED until Claude freezes c2" | DEFINITION to write (c2), each Form UNTRACED; the eigenmode field is not in c2's text (OG1) |
| The energy functional E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) | c3 (i) | not named | a field of the Form c2 must state (OG1) |
| K_Q's P1 to P4, K_F's F P1 to P3; IP1, IP2, IP4, GP2 to GP4, the K_E Form | c4, c6 | UNTRACED, select the carrier, unused in proofs | right |
| `modeEnergy`, `circleEnergy` (the circle's Form at a constant tide F) | c6 (iv) | UNTRACED | right |
| ROLLS-OCCUR in either form | nowhere | — | right: no collapse premise is used or needed |

**Law list.** None beyond the selected Forms (UNTRACED) and DT-5 (UNTRACED, its physical reading only). **General relativity:** c1 (ii) touches the premise of one proper time read the same by every clock of a body only through DT-5's physical reading, which the draft leaves at its label; nothing is compared with general relativity.

## 2. `object-granularity`: c1 `granularity_two_form_period`, c2 `admitted_readings_differ_by_unit`

### 2a. Verdicts

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `granularity_two_form_period` | c1 (ii) | every complex inner-product E, every real Q, every orthonormal pair: unit values, ∂_θU, ∂_φU, the component (Q/2) sin θ, the chart integral 2πQ (a call of `sphere_period`), covering of the line up to the phase with θ ∈ [0, π] | G | AGREE AFTER CORRECTION (D7) |
| `every_line_has_a_chart` | c1 (ii), "every line" | every E, every complex plane W ⊆ E of dimension 2 | G | AGREE |
| `canonical_form_exterior_derivative` | c1 (i), first half | every b : ℝ × ℝ → E that is C² on all of ℝ × ℝ, every point, every two directions | G | AGREE AFTER CORRECTION (D8) |
| `two_form_descends` | c1 (i), second half | every Q ≥ 0, \|z\| = 1, unit u, tangent u_A, u_B, real c_A, c_B | G (pointwise algebra) | AGREE |
| `lift_derivative` | c1 (i) step | every path u, χ differentiable at s | St | AGREE |
| `granularity_two_form_on_leaf` | c1 (i) | every Q ≥ 0, every u : ℝ × ℝ → E C² on all of ℝ × ℝ with ‖u‖ = 1 everywhere, every χ C² on all of ℝ × ℝ | G | AGREE AFTER CORRECTION (D8) |
| `admitted_readings_differ_by_unit` | c2 | every s > 0, J ≠ J′, R, R′ with TRIP-PHASE and existing waves: s ≤ \|J′ − J\|, s ≤ J and s ≤ J′ when positive | G, the card word for word, plus the floor for J′ | AGREE AFTER CORRECTION (D9) |
| `return_routes_test` | c2 test | its statement is s ≤ \|2s − s\| ∧ \|2s − s\| = s, true for every s > 0 with no route in it | T-c | AGREE AFTER CORRECTION (D10) |

### 2b. The class of c1 (i) (claim 5) and the step named

- **Claim 5, "proved on every C² chart":** the Lean class is maps from ℝ × ℝ, C² on all of ℝ × ℝ, of unit norm at every point, with a phase C² on all of ℝ × ℝ. A chart of ℂP^{D−1} has 2(D − 1) coordinates on an open set. The draft's statement reaches such a chart only through its two-coordinate slices, and only where a slice is defined and C² on all of ℝ²; neither step is written. The statement itself is local, so the strongest form is pointwise: **K2** proves `canonical_form_exterior_derivative` for every real normed space F of coordinates (any dimension) and every b : F → E that is C² at the point only; **K3** proves `granularity_two_form_on_leaf` for every chart u : F → E that is C² at p and of unit norm near p, and every phase C² at p. With K3, (i) holds at every point of every C² chart; T1's choice is an instance, and (i) can be frozen chart-free (GN1). The section-independence the draft shows (every phase χ) is the descent: a two-form whose pull-back is the same for every section of the circle bundle is the pull-back of a form on the base, the base having dimension 2 or more.
- **The named step, "one-to-one off the poles":** **K4** proves it: for every orthonormal pair, if U(θ, φ) = e^{iχ}U(θ′, φ′) with θ, θ′ ∈ (0, π), then θ = θ′, e^{iφ} = e^{iφ′} and e^{iχ} = 1. With (e) (covering), the chart is a bijection from (0, π) × [0, 2π) onto the line without its two poles, a set of measure zero, so the chart integral 2πQ is the integral over the line. The card's step 3 (a unitary carrying each line to the coordinate line) is not needed (GN2).
- **Conventions checked by hand:** Θ_v = −Im⟨b, ∂_vb⟩ (Mathlib's inner product is conjugate-linear in its first slot, so ⟨b, db⟩ = b†db), −(∂_AΘ_B − ∂_BΘ_A) = 2 Im⟨∂_Ab, ∂_Bb⟩ = 2Q Im⟨∂_Au, ∂_Bu⟩ on the leaf; the chart's component (Q/2) sin θ is positive on (0, π), so the chart's orientation gives +2πQ (GRN-44).

### 2c. Premise table and law list

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| The leaf Σ\|b_j\|² = Q, b = √Q e^{−iχ}u, Θ = −Im(b†db) (GRN-41) | c1 | DERIVED in G1 | right (SPEC 3.3 (i)) |
| C-LIFT (whole leaves Q = ns) | not used | AXIOM | right |
| TRIP-PHASE, ROUTE-TURN, EXIST-READING | c2 | AXIOM (msg_1047), "UNTRACED in the module's own label" | AXIOM right; the built module `patterns\...\TripsWholeTurn.lean` (2 Dec, 19:21) labels TRIP-PHASE AXIOM; only `patterns_codex2`'s copy (30 Nov) says UNTRACED (D9) |
| ANCHOR-EXT | c2 (`TripRoutes`) | OBSERVED, provisional | right |
| s = ħ | not used (s free) | "AN-1 (OBSERVED, CAL) fixes s = ħ" | SPEC 3.2 (iii): AXIOM with AN-1; CAL OBSERVED, used as the anchor (D9) |

**Law list.** The standing-wave axiom (AXIOM); nothing else. No premise of general relativity is used.

## 3. `space-charge-coupling`: e1 `uniform_turning_receiver`

### 3a. Verdicts

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `free_solution`, `hasDerivAt_along`, `mode_turning`, `dz_eq`, `dl_eq` | e1 steps | every μ, ω ≠ 0; every differentiable Ω; every μ > 0, ω_Q > 0 and every turning rate | St | AGREE |
| `uniform_turning_receiver` | e1 (i) to (iv) | every finite set of modes with μ_m, ω_{Q,m} > 0, κ > 0, every ω, every C¹ Ω, every C¹ setting λ, every solution of Hamilton's equations **defined at every t ∈ ℝ** | G | AGREE AFTER CORRECTION (D11) |
| `uniform_turning_receiver_readings` | e1 (ii), (iv) to (vii), (vi′) | every differentiable Ω, every J, z, λ, every finite index, every normed space of centres; (iv) for every setting map, differentiable or not | G | AGREE |
| `ΩE_contDiff`, `Ω2_contDiff`, `dz_ΩE`, `dl_ΩE`, `dz_Ω2` | the two members | every c, η | M | AGREE |
| `eqp4_member` | e1 test, Ω = Ω_E | every c, η, J, ζ, λ, finite ι | I | AGREE AFTER CORRECTION (D12) |
| `two_members_test` | e1 test (3.1, I-ec "Test distinguishing forms") | every c, η, J, λ with η, J, cλ ≠ 0, at ηz = π/3 | T-c | AGREE AFTER CORRECTION (D13) |
| `receiver_power_instance` | e1 test | Ω = Ω_E, one mode, under e1's In (κ, μ, ω_Q > 0, λ̇ continuous) | I | AGREE AFTER CORRECTION (D11) |
| `joint_reversal_toy` | 3.7's false case | Ω = z²/2, J = 1, z = 1: −1 against +1 | T | AGREE AFTER CORRECTION (D14) |

Hamilton's equations were checked by hand against H = Σ_m H_m + H_E + J_QΩ with J_m = X₁P₂ − X₂P₁: ∂J/∂P₁ = −X₂, ∂J/∂P₂ = X₁, ∂J/∂X₁ = P₂, ∂J/∂X₂ = −P₁ give exactly the draft's hypotheses; `rotate` is the library's counterclockwise rotation (`Quarks.Core.Types`), so the turned free mode is X = R(Φ)X_free. **Members:** J_Q = 0 (all zero); J_Q = 1 with Ω ≡ 0, μ = ω_Q = 1, (X₁, X₂, P₁, P₂) = (cos t, sin t, −sin t, cos t), z = p = 0 meets every hypothesis; for Ω_E, ∂_zΩ_E is bounded on bounded settings, so solutions exist at every time.

### 3b. Claim 2: "3.7 is false as written"

- **The row:** 3.7 lists under "e1 (vi)" (a statement for every member) "and (z, J_Q) ↦ (−z, −J_Q) reverses F_z". The card's own (vi) says only "reversed with J". The joint reversal comes from the up file's `signs` (`Quarks.Up.Targets.ChargeCoupling.signs_goal`: "The equation is invariant under (z, J_Q) ↦ (−z, −J_Q) (the force reverses)"), a statement on EQP4's Ω_E.
- **The counterexample:** Ω = z²/2 is C¹ with no centre argument, so a member by the card's In. ∂_zΩ = z, F_z(J, z) = −Jz; F_z(−1, −1) = −1 and −F_z(1, 1) = +1. Right; Lean-checked (`joint_reversal_toy`).
- **The iff:** F_z(−J, −z) − (−F_z(J, z)) = J(∂_zΩ(−z, λ) − ∂_zΩ(z, λ)), so the reversal holds at (J, z, λ) exactly when J = 0 or ∂_zΩ(−z, λ) = ∂_zΩ(z, λ). Right, and exact at every point, so no pointwise statement is stronger.
- **The family form (strongest statement about members):** **K5** proves, for every differentiable Ω, that ∂_zΩ is even in z at every λ exactly when Ω(z, λ) + Ω(−z, λ) = 2Ω(0, λ), that is, when Ω(·, λ) − Ω(0, λ) is odd in z; **K5b** gives: the joint reversal holds at every (J, z, λ) exactly on those members. Ω_E (sin ηz) and the second member (½ sin 2ηz) are among them; so is every odd Ω plus any z-free term, which gives no force. **K6** states the false case as an existence statement (a member and a point where it fails), so that the toy illustrates a general statement, as gate point 5a asks.

### 3c. Claim 4: "e1 never uses ω > 0"

Right: ω enters only through ω² in H_E, and no hypothesis of either e1 theorem or of the instances bounds it. More is true (**K7**): e1's rate clauses (each J_m and J_Q constant, each H_m constant, Ḣ_E = F_zż, d/dt(ΣH_m + H_E + U) = J_Q∂_λΩλ̇) hold for every member with Ω differentiable, μ_m ≠ 0, κ ≠ 0, every ω_{Q,m}, every ω and every differentiable λ. ω_{Q,m} > 0 serves only the turning clause (the free mode's form), and a continuous λ̇ only the work integral. **K7b** proves `Patterns.Analysis.Receivers.receiver_power` with its own hypotheses (κ ≠ 0, μ ≠ 0, every ω_Q, every differentiable λ) and its four conclusions word for word, as an instance of K7. The drafted `receiver_power_instance` returns those conclusions only on e1's narrower In, so the SPEC's G6 ("e1 shows all that `receiver_power` … show") is met with K7, not by the draft alone (D11, SC2, SC5). The stronger statement without ω > 0 is the card's right form: the gate keeps no hypothesis that no step uses (SC2).

### 3d. Premise table and law list

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| The family U = J_QΩ(z, λ), no centre argument (EQP3, EQP4; EQP4 one member) | every e1 clause | UNTRACED | right |
| The electric Form H_m (`space-charge` 3.1) | (i) | UNTRACED | right |
| H_E (EQP2) | (ii), (iii) | UNTRACED | right |
| Hamilton's equations as the evolution | (i) to (iv) | IMPORT (canonical evolution) | right (SPEC 3.3, 3.5) |
| J_m = det(X_m, P_m); q = κ_QJ_Q | (i), (vii) | DEFINITION (DEF Q-1) | right |
| F_z, the canonical force on z | (ii), (vi) | IMPORT; "never F1's force on a centre" | right |
| The reading of ΣH_m + H_E + U as the amount of energy, each entry added in once | (iii)'s physical reading | not named | A3.1 (AXIOM), as SPEC 3.6 names it; the mathematics uses only Hamilton's equations (D11) |
| λ identified with an external setting | (iii), (iv) | not named | UNTRACED, made by no document (SPEC 3.8) (D11) |
| A collapse, ROLLS-OCCUR | nowhere | — | right: e1 is along solutions only |

**Law list.** Canonical evolution (IMPORT) and the family's form (UNTRACED), both already on the SPEC's list; A3.1 (AXIOM) for the reading of (iii). **General relativity:** e1 (iii) bears on the premise that interaction energy is held by an external field (GR6, IMPORT, comparison side): the sum of the two waves' energies and their interaction changes only by the controller's work. The draft compares nothing, as the task says.

## 4. The reply's claims

| Claim | Verdict |
|---|---|
| "43 theorem declarations, every one PROVED; the file has no `sorry`" | AGREE |
| "`#print axioms`: every theorem on `propext`, `Classical.choice`, `Quot.sound` only"; the output block "word for word" | AGREE (my compile, line for line) |
| "c1's test imports `CollapseFromObservation.TotalsKept`, which is built in `patterns` only" | AGREE |
| "GAPs: 2 … because the energy domain is T1's to fix and Mathlib at this version has no H¹" | AGREE AFTER CORRECTION (OG3: the L² completeness part does not wait on T1) |
| "STOPs: 0" | AGREE (section 5) |
| "One statement of a specification is false as written … (space-charge-coupling 3.7's joint reversal)" | AGREE; family form K5b |
| G8 line: "N = 27 general statements … I = 10 … T = 1" | AGREE AFTER CORRECTION (D16) |
| c1 row: `clock_change_canonical_batch2` "its statement word for word" | DOES NOT AGREE with the batch-2 file as it stands: it copies the statement as Codex first wrote it (the three sums together); fix round 5 (23:10) gave each series clause its own sum (D1; K8) |
| c3 row: "closed (lower semicontinuous, which for a nonnegative form is closedness)"; "Completeness of H is not used" | AGREE AFTER CORRECTION (D3) |
| c4 row: "(ii) proves its content field by field" | AGREE AFTER CORRECTION (D4) |
| c2 row: "the Lean module still labels TRIP-PHASE UNTRACED" | DOES NOT AGREE (D9) |
| e1 row: "The card's ω > 0 is not used and is dropped (stronger)" | AGREE; more by K7 |
| Findings 1 (c2), 2 (index), 3 (e1), 5 (one G-d) | AGREE |
| Finding 4: "(i) holds on every chart" | AGREE AFTER CORRECTION (D8: K2, K3) |
| Finding 6 (tests not drafted) | AGREE AFTER CORRECTION (D12: the list misses `no_centre_force`, `force_split`'s share clause, `signs`' other clauses, `profiles_orthogonal` at θ₀ = 0) |
| Notes for the conversion (c1, c3, c4, c6, granularity c1, c2, e1) | AGREE, with D3's word in the c3 note |

## 5. The proof gate, strength, STOPs, reframing, words

- **G1:** every public declaration names its card. **G2:** no drafted statement repeats a library one: `circle_profiles_any_phase`'s cosine clause at V = ℝ, a = b is `Spectra.profile_overlap` (cite it, D6); `fixed_end_interval_fields`' first clause at V = ℝ is `Spectra.flavour_modes_orthonormal`. **G3:** no approximation; fixed numbers only in the tests (π/(3η), J = s and 2s) and the toy; the two members are named members of the family, used as tests. **G4:** no place singled out; L is the interval's length only. **G5:** none. **G6:** c1, c4 (i), granularity c1 exceed their cards; e1 does not yet contain `receiver_power` at its own strength (K7b mends it). **G7:** `degree_one_least_energy` makes one proof where two stood. **G8 (mine):** N = 7 cards (`object-geometry` 4, `object-granularity` 2, e1 1), carried by 17 general theorems; C = 1; I = 8; T-c = 2 (the SPECs' named tests); St = 9; M = 5; S = 0; W = 0; T = 1, listed to the author. **G9, G10:** no physics proof written; this check carries G1 to G9.
- **Zero STOPs (claim 6):** right. No line replaced a premise by a textbook law (Hamilton's equations are the SPEC's own IMPORT, named), changed a setup or definition, concluded against a statement of the theory (3.7's correction is a mathematical correction of a SPEC row; EQP4's member keeps the reversal), added a caveat the mathematics does not carry, or took agreement as a result. `RollsOccur` and `RollsOccurAt` appear nowhere in the draft or the reply; c1 uses no collapse, and its test's `phaseMap` holds for every θ, so no collapse premise of either form is needed.
- **Nothing weakened:** no statement is weaker than its card; no UNTRACED premise is relabelled DERIVED; added hypotheses are c3's two (needed, K1) and the global-solution class of e1 (D11).
- **Rule 14 and words:** no "wrong", "refutes", "contradicts" in the prose; "false as written" only of the SPEC row, with its proof. No "mass", "weight" (only the library name `weightedTotal`), "count", "process", "parameters", "far away", "pull", "fit". "Field" is used only for a structure's fields and in "unit vector field" (line 985), a map, not a thing that holds energy.

## 6. Corrections

### To the draft (id, place, old words, new words, why)

- **D1.** Lines 109 to 131 (`clock_change_canonical_batch2`) and the reply's c1 row. Old: the statement with `(∀ {E J I : ℝ} (_sumE …) (_sumJ …) (_sumI …), … ∧ … ∧ …)`; "its statement word for word". New: the statement of `docs\general-batch-2\codex_draft\GeneralBatch2.lean` as fixed at 23:10 (each infinite clause on its own `HasSum`), proved by calls of c1 (iii), (iv), as K8 does; "the statement as fixed by FIX-DRAFTS-5". Why: the batch-2 file changed before this draft; the old form is weaker.
- **D2.** Lines 132 to 134 (`weightedTotal_phaseMap_instance`). Add: "The library reads `phaseMap` as the collapse's coefficient-phase form (COLLAPSE-FORM; `AlwaysCollapse`: "MS A3's form, UNTRACED as a general law") and `weightedTotal` as ATTR-READ (UNTRACED). The identity holds for every θ and every q, so it covers that reading and free evolution alike; no ROLLS-OCCUR premise, universal or at an input, is used." Why: every premise named; the brief's point on `RollsOccurAt`.
- **D3.** Lines 153 to 162, 214 to 218, 220 to 231, the reply's c3 row, finding 1 and the c3 note. Old: "closed (lower semicontinuous in `H`'s norm, the closedness of a nonnegative form)" and "(lower semicontinuous, which for a nonnegative form is closedness)". New: "lower semicontinuous on D (every closed form is; this is closability, weaker than closedness, so the statement covers c2's class and more)". Old: "completeness of `H` is not used". New: "a Hilbert basis makes H complete; nothing else about H is used". Old label: "UNTRACED until Claude freezes c2". New: "DEFINITION to write (c2); each instance's Form UNTRACED". Add to `modal_energy_sum`: "the energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) is read as c2's energy field (OG1)". Why: exactness of the class and of the labels.
- **D4.** Lines 376 to 384 (`fixed_end_interval_fields`) and the reply's c4 row. Old: "(each mode an eigenmode of the form with `λ_n = (nπ)²`, and different modes pair to zero)". New: "(the form pairs the modes among themselves to `(nπ)²δ_nm⟨a, b⟩`; that each mode is an eigenmode against every datum of the energy domain, c3's `heig`, and the completeness of the family wait on T1 and (iii))". Cite `Spectra.sine_orthogonality` (the proof's) beside `flavour_modes_orthonormal`. Reply: "(ii) proves its content field by field" → "(ii) proves every field that does not depend on (iii): orthonormality, the form's pairing of the modes, the frequencies, the separated wave; membership in c2's class needs (iii) and T1's domain". Why: claim 1.
- **D5.** Lines 429 to 434 (`degree_one_least_energy`). "Instance of `InternalWaveSpeed.modal_minimum` at `w = w₁`" → "Corollary of `InternalWaveSpeed.modal_minimum` (general; no number): w = w₁, ω_i = deg_i·w₁, and ω_i = w₁ ⟺ deg_i = 1". Why: batch 2's D2; "Instance of" is kept for substitutions.
- **D6.** After line 667: add the circle's form pairing of its modes (K9: the derivatives of the sine profiles pair to n²δ_nm⟨v, w⟩; likewise the cosine profiles), so that c6 (iii) carries the same fields as c4 (ii). In `circle_profiles_any_phase`'s docstring cite `Spectra.profile_overlap` (a = b) as the V = ℝ cosine clause. Why: c6 (iii) at the strength of c4 (ii); G2.
- **D7.** Lines 782 to 793 and the reply's "Named, not drafted". Add K4 as a lemma `lineChart_injective`; (d) then reads "the integral of 𝖦_Q over the line, taken in the chart, which is one-to-one off the poles (`lineChart_injective`) and covers the line (e)". Why: the named step is proved.
- **D8.** Lines 899 to 903, 985, 990 to 997 and the reply's finding 4. Replace `canonical_form_exterior_derivative` and `granularity_two_form_on_leaf` by K2 and K3 (any real normed space of coordinates, C² at the point, unit norm near the point), keeping the drafted forms as instances, or add K2, K3 beside them. Old class words: "every `C²` map `b` from a two-parameter chart … (every chart of `ℂP^{D−1}` lifted to the leaf …)". New: "every map from ℝ × ℝ, C² on all of ℝ × ℝ; every chart of any dimension, C² at the point, is K3's". Line 985: "a unit vector field `u`" → "a chart `u` of unit vectors". Why: claim 5.
- **D9.** Lines 1073 to 1076 and the reply's c2 row. Old: "UNTRACED in the module's own label"; "the Lean module still labels TRIP-PHASE UNTRACED". New: "the module the draft compiles against (`patterns`, 2 December, 19:21) labels TRIP-PHASE AXIOM (the standing-wave axiom, msg_1047); the copy in `patterns_codex2` (30 November) still says UNTRACED". Old: "AN-1 (OBSERVED, CAL) fixes `s = ħ`". New: "`s = ħ` on every space is AXIOM with AN-1 (SPEC 3.2 (iii)); CAL OBSERVED, used as the anchor; here s stays free". Why: labels read at the source.
- **D10.** Lines 1086 to 1102 (`return_routes_test`). Replace the statement by K10's: the return routes carry TRIP-PHASE at J = s and J′ = 2s, the wave exists, s ≤ \|2s − s\| and \|2s − s\| = s. Why: the drafted statement is arithmetic true with no route in it; the admission was proved inside the proof only.
- **D11.** Lines 1228 to 1244 (`uniform_turning_receiver`), 1492 to 1494 (`receiver_power_instance`). (a) Class words: "along every solution of Hamilton's equations" → "along every solution defined at every t ∈ ℝ (a solution on an interval only, possible for a member whose ∂_zΩ grows faster than linearly, is not covered)". (b) Add K7 (the rate clauses on μ_m, κ ≠ 0, every ω_{Q,m}, every differentiable λ) and K7b, and say in `receiver_power_instance`: "on e1's In, narrower than `receiver_power`'s own hypotheses; K7b is the instance at that strength". (c) Premises: add "the reading of ΣH_m + H_E + U as the amount of energy, each entry added in once, is A3.1 (AXIOM); the derivation uses Hamilton's equations only (IMPORT)" and "λ identified with an external setting (UNTRACED, made by no document; SPEC 3.8)". Why: G6; every premise named; GR_PROMPT section 4.
- **D12.** Lines 1445 to 1449 (`eqp4_member`) and the reply's finding 6. Old: "the force at one whole splits over its shares (the up file's `force_split`, last two clauses)". New: add the share clause (F_z(J_m) = (J_m/J_Q)F_z(J_Q) at J_Q ≠ 0, from the readings (vi)) so both are stated, or say "its fourth clause". Add `no_centre_force` (the readings (v) at Xs = ℝ) and `signs`' interaction clause (Ω_E is odd in z), or list them as not drafted; `signs`' source clauses (K ↦ −K) are statements on EQP4's coefficient, not e1's. Add `profiles_orthogonal` (θ₀ = 0, V = ℝ) to the list. Why: the test list complete and the docstring exact.
- **D13.** Lines 1473 to 1476 (`two_members_test`). "Instance of `SpaceChargeCoupling.uniform_turning_receiver_readings` at the two members on file (e1's test …)" → "The card's test (3.1; I-ec, "Test distinguishing forms"), computed from `dz_ΩE` and `dz_Ω2`; it does not call the readings". Why: the proof applies no general theorem.
- **D14.** Lines 1549 to 1554 (`joint_reversal_toy`). Add K6 before it (the family has a member and a point where the joint reversal fails) and K5b (the members on which it holds); the toy then "illustrates K6 and (vi′)". The box words are already gate point 5a's. Why: gate point 5a, a false statement is carried by a general statement.
- **D15.** The header (lines 1 to 36) and the reply's opening: name the three cards drafted ahead of their freezes (c3 after c2; granularity c1 (i) after T1's chart; e1 after T1), as the reply already does for two of them. Why: the project manager's queue.
- **D16.** Reply, line 3. Old: "N = 27 general statements (the cards and their general lemmas), … I = 10 instances …". New: "N = 7 cards (`object-geometry` 4, `object-granularity` 2, e1 1) carried by 17 general theorems; 1 general corollary; 8 substitutions; 2 tests the specifications name; 9 private steps; 5 lemmas on the two members; S = 0, W = 0, T = 1". Why: G8 counts new general proofs by the claims they carry.

### To `object-geometry` SPEC

- **OG1.** c2, Fields. Old: "a complete orthonormal family of modes e_j with 𝔮(e_j) = λ_j ≥ 0". New: "a complete orthonormal family of modes e_j in 𝓑, each an eigenmode of the form: 𝔟(e_j, ψ) = λ_j⟨e_j, ψ⟩ for every ψ ∈ 𝓑, λ_j ≥ 0". Add the field "the energy E = (K/2)(‖φ̇‖² + (d/r)²𝔮(φ)) on 𝓑 × L²(K, μ; V)". Why: K1 (the diagonal values alone do not give G-c), the Neumann-with-sine example (𝔟-orthogonality does not either); c3 reads the energy. "Closed" stays; c3 uses only its lower semicontinuity on 𝓑.
- **OG2.** c4 (ii) and c6 (iii), and their Freeze lines. Old: "(ii) a member of c2's class, so c3, c1 and `modal_minimum` (w = ω₁) apply"; "Freeze (i), (ii) now"; the same for c6 (iii) and "(i) to (iv) now". New: "(ii) the fields: orthonormal modes, the form's pairing of the modes (nπ)²δ_nm⟨a, b⟩ (on the circle n²δ_nm⟨v, w⟩), ω_n, the separated wave; G-d at degree one (`degree_one_least_energy`); freeze now. (ii′) a member of c2's class, so c3 applies: with (iii) (resp. (v)), after T1". Why: c2's class has a complete family; the frozen clause contained the GAP.
- **OG3.** c4 (iii), c6 (v). Split the GAP: (a) the modes ⊗ a basis of V are a Hilbert basis of L²(K, μ; V): pure mathematics now (Mathlib's Fourier Hilbert basis on the circle; the odd extension on the interval), For Codex; (b) the energy domain, and the form's closedness and eigenmode relation on it: T1. With (a), (b) and c3's proof, 𝔮(φ − P_Fφ) → 0 for every finite-energy datum, which is (iii). Why: only (b) waits on T1.
- **OG4.** G-c and c3. Old: "Q = Σ\|b_j\|²". New: "Q = Σ\|b_j\|², finite for every finite-energy datum exactly when the ω_j have a positive lower bound (true on the seven Forms, ω_j ≥ ω₁ > 0)". Why: section 1c.
- **OG5.** c1, Inputs. Old: "a countable index J"; "q : J → ℝ with j ↦ q_j\|b_j\|² summable". New: "every index type J"; "(i) under summability of j ↦ q_j\|b_j\|²; (ii) for every q (the sum in ℝ needs no summability)". Why: the drafted card is stronger.
- **OG6.** c1, Test. Add: "`weightedTotal_phaseMap`'s map is, in the library's reading, the collapse's coefficient-phase form (COLLAPSE-FORM, UNTRACED as a general law); c1 holds for every phase, so the test covers that reading; no ROLLS-OCCUR premise is used". Why: D2.
- **OG7.** For the controller: c3 is drafted ahead of c2's freeze; once c2 is frozen with OG1, c3 becomes a call on the structure's fields (the draft's hypotheses are those fields).

### To `object-granularity` SPEC

- **GN1.** c1 (i) and its Freeze line. Old: "(i) on each chart of ℂP^{D−1}, −dΘ restricted to the leaf descends to 𝖦_Q"; "Freeze: … (i) once T1 fixes the chart form". New: "(i) at every point of every chart of ℂP^{D−1} (any coordinates, C² at the point, lifted to unit vectors) and for every C² phase, −dΘ on the leaf has the components 2Q Im[(∂_A u)†∂_B u]: it does not depend on the phase, so it descends to 𝖦_Q" (K3); "Freeze: (i) and (ii) now; T1's chart is an instance". Why: claim 5; no chart needs choosing.
- **GN2.** c1, pseudo code. Step 2's "GAP: Mathlib's forms on ℂP^{D−1}" and step 3's unitary: "The integral over each line is taken in the chart through an orthonormal pair of it (`every_line_has_a_chart`), one-to-one off the poles (K4) and covering the line; no unitary is needed". Why: section 2b.
- **GN3.** c2: none; met word for word.

### To `space-charge-coupling` SPEC

- **SC1.** 3.7. Old: "and (z, J_Q) ↦ (−z, −J_Q) reverses F_z". New: "and (z, J_Q) ↦ (−z, −J_Q) reverses F_z at (J_Q, z, λ) exactly when J_Q = 0 or ∂_zΩ(−z, λ) = ∂_zΩ(z, λ) (`uniform_turning_receiver_readings` (vi′)); at every point exactly on the members with Ω(·, λ) − Ω(0, λ) odd in z (K5b), EQP4's Ω_E and the second member among them; the up file's `signs` is EQP4's instance". Why: claim 2; the counterexample z²/2 (K6).
- **SC2.** e1, In. Old: "one receiver amount (z, p) with κ_E, ω > 0". New: "with κ_E > 0 and every ω". Add: "The rate clauses hold for μ_m, κ_E ≠ 0, every ω_{Q,m} and every differentiable λ (K7); ω_{Q,m} > 0 serves the turning clause and a continuous λ̇ the work integral". Why: claim 4; G6.
- **SC3.** e1, Out. Old: "Out, along every solution of Hamilton's equations". New: "Out, along every solution of Hamilton's equations defined at every time (the interval form: For Codex)". Why: D11.
- **SC4.** e1, Test. Old: "Ω = Ω_E returns … the up file's `force_split`, `neutral`, `no_centre_force`, `signs`". New: "… `signs`' force and interaction clauses (Ω_E odd in z); `signs`' source clauses (K ↦ −K) are statements on EQP4's coefficient". Why: D12.
- **SC5.** G8, G6 sentence. Old: "e1 shows all that `receiver_power`, … show, for every member". New: add "with its rate clauses stated at `receiver_power`'s strength (K7, K7b)". Why: the drafted e1 alone does not contain `receiver_power` at μ, κ ≠ 0, every ω_Q, every differentiable λ.
- **SC6.** e1, Freeze "after T1": the draft stands ahead of the freeze; T1 checks it against the frozen text.

## 7. Not yet understood (exact statements)

1. Which energy domain each Form carries (T1): the domain on which the eigenmode relation, the closedness and the completeness of c4 (iii) and c6 (v) are stated.
2. c2's fields as Claude freezes them (OG1); c3 is drafted on the fields it needs.
3. e1 along solutions that end in finite time, for members whose ∂_zΩ grows faster than linearly: not covered by the drafted statement.
4. Which member of the family the physics selects (`space-charge-coupling` n1): unchanged; the joint reversal now splits the family into the members with Ω(·, λ) − Ω(0, λ) odd in z and the rest, and DO-10's signed force at finite amplitude still tells members apart.

## 8. For the project manager

- **Compiled here:** the draft (43 declarations) and K1 to K10 (12 declarations), all on the three standard axioms, in `LEAN\patterns_codex2\check_general_batch_4\` (`run1_output.txt`, `check_run2.txt`, `K_part.lean`, `GeneralBatch4Check.lean`, `spec_snapshots\`). No kernel replay was done (the reply claims none).
- **For Codex (pure mathematics):** OG3 (a), the L² completeness of the interval and circle modes ⊗ a basis of V; the c6 (v) vector case for C¹ data (`inertia_modal_identification_goal_closed` summed over an orthonormal basis of V); e1 on an interval of time (SC3); the adoption of K2 to K10 into the next edition (D6 to D14).
- **For Claude:** OG1 (c2's freeze), OG2, OG4 to OG7, GN1, GN2, SC1 to SC6 (SPEC text); D15 (the three cards ahead of their freezes).
- **The task file:** `codex_tasks\DRAFT_GENERAL_BATCH_4.md` calls all seven cards frozen; c3, granularity c1 (i) and e1 were not (section 0).

## 9. For the author

Nothing to ask. Things to know: the seven general cards of three documents are drafted in Lean with no `sorry` and on the standard axioms only; two completeness steps wait on the choice of each space's energy domain, as the specifications planned. One row of `space-charge-coupling` (3.7) said that reversing both the receiver's displacement and the charge reverses the receiver force for every interaction of the family; that holds exactly for the interactions that are odd in the displacement (EQP4's among them) and fails for the others; the draft proves the exact statement, and one toy calculation illustrates it (`joint_reversal_toy`, not load bearing).
