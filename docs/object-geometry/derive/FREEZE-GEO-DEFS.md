# FREEZE-GEO-DEFS · `object-geometry` c2 `InternalForm` and c5 `Geometry`; `geometry-where-when-what` c3, frozen

**State:** DONE, Sunday 6 December 2026, written from 00:43 PST (by `date`); corrected from 01:20 PST (by `date`) by FIX-FREEZE-GEO-DEFS. **Frozen after CHECK-FREEZE-GEO-DEFS's C1 to C10** (`docs\object-geometry\reviews\CHECK-FREEZE-GEO-DEFS.md`; C11 is this line): c2 `InternalForm`, its action a slot, with the quadratic class `QuadraticForm` (𝔔) and that class's two membership obligations; c5 `Geometry`, with the external block; c3 `Whole`, `Parts`, `Inside`, `Between` over any finite set of attributes (`Between` with the separation comparison left an argument, a2's). Each correction makes a definition wider or exact, and each place below says what was narrower and why it no longer is. Lean: `FreezeGeoDefs.lean` beside this file, byte-identical to `LEAN\patterns_codex2\fix_freeze_geo_defs\FreezeGeoDefs.lean` (1220 lines, SHA-256 `5b0a0a059cfdeabd5a7f3eb979a3ca1e4b1b641fc3319ce419b95f79c2ff079f`), written from the check's corrected Lean (`CheckFreezeGeoDefs.lean`, SHA-256 `c2693f7ce0b866ef215f20eda0d33a97a72e321dafa88417516071d199fc222b`) and compiled there with `lake -d LEAN\patterns env lean FreezeGeoDefs.lean`: exit 0, no error, no warning, no `sorry`; every declaration printed rests on `propext`, `Classical.choice`, `Quot.sound` only (`compile2.log`). The text and the Lean before the corrections: `FREEZE-GEO-DEFS.md.before_fix` and `FreezeGeoDefs.lean.before_fix` beside this file (the Lean's SHA-256 `d5bb3787812bed504a62f5044b4c7275f4f60e1f41994480b9fe8bb615bfaf34`). The WWW theorems of `GeneralBatch1.lean` state over the corrected definitions: c1 with no outside datum, c2 with one exact remaining mismatch, which is the overlap's data (gww a3), not a definition's (Section 5). No new theorem in the minimum set (G8: N = S = W = T = 0); no `lake build`; no root and no `Drafts\` folder written; the live object file `OBJECT_GEOMETRY_v0.1.md`, `GeneralBatch1.lean`, every SPEC card and every review not edited; the 26-dimension Geometry not opened. **Next:** `object-geometry` a2 shows each instance a member of 𝔔 (Section 2.3), and Codex may type c3 `modal_energy_sum` on 𝔔; the general Granularity data of C5 go into ROOT-L by the Lean writer (Section 10, item 2). **Changed Sun 6 Dec 2026, 02:42 PST (by `date`)** by SERIES-ALIGN-11 (`reviews\SERIES-ALIGN-11.md`): C11-1 (1.1 item 4's words widened to the `grad` slot of `FreezeGeoDefs.QuadraticForm`; its old words the named isotropic subclass 𝔔_iso, with the statements on file that rest on it). The state before this pass is `FREEZE-GEO-DEFS.md.before_align11` beside this file. No Lean changed; nothing derived; no build.

**Read** (about 450 KB, large files by headings and named parts): the brief; `object-geometry\SPEC.md` whole; `geometry-where-when-what\SPEC.md` whole; `GeneralBatch1.lean` lines 1 to 24 and 488 to 593 with `CHECK-DRAFT-GENERAL-BATCH-1.md` rows 25 to 28; `ATTRIBUTES_BY_SPACE_v0.1.md` whole; `GEOMETRY_TERMS_EXPANDED_v0.1.md` whole; `OBJECT_GEOMETRY_v0.1.md` lines 1 to 157, 158 to 250, 351 to 428, 471 to 610; the v0.3 candidate by its GEO-0, X-4, X-5 lines and headings; the seven `space-*\SPEC.md` Part T rows 3.1 to 3.4 (and `space-charge`, `space-colour` cards); `particle-standing-waves\SPEC.md` 3.1 to 3.5 and cards; `particle-photon\SPEC.md` (H-1); `build-particle-overview\SPEC.md` (the export line); `objects-framework\SPEC.md` 3.3, 3.4; `PROOF_GATE.md`; `THEORY_COMMON.md` sections 2 to 8; in Lean `Decay.lean` whole, `Ownership.lean` lines 1 to 120 and 346, `DomainReadings.lean` line 20, `Dispersion.lean` lines 1 to 90, `Spin.lean` lines 1 to 50, `ParticlePatterns.Reconciliation.Space`; Document 11's claim box. **For the correction** (FIX-FREEZE-GEO-DEFS): `CHECK-FREEZE-GEO-DEFS.md` whole and its corrected Lean whole; `PROOF_GATE.md`, `GR_PROMPT.md`, `PREMISE_RULE.md` whole; `Decay.lean` lines 1 to 110.

Words. A *structure field* is a slot of a Lean structure; the word never names a physical thing here. An *argument* is an input of a Lean definition. "Constants" are the numbers a Form still needs (GEO Layer 3).

---

## 0. What the three definitions are for

The approved line (the author, 2 December 2026, msg_1067: "Yes, that's good."):

**Geometry = M³ + M¹ + K_Q + K_S + K_C + K_F + K_I + K_G + K_E**, with "+" defined once: "the Geometry has both terms, each as its own space. It claims no product of spaces, no shared metric and no coupling."

c2 says what one internal term is, once, for every internal space (`object-geometry` 2.5, G-a). c5 gathers the line into one object (GEO-0, PROSE ONLY until now) on `objects-framework` 3.4 (i)'s four requirements. c3 says what one particle, inside one particle and between particles are, on the types the decay Lean already uses (`geometry-where-when-what` 3.4), with Granularity's data over any set of attributes (C5). The table of the seven (the author, 2 December 2026, msg_1057: "This is good. I approve. Thanks!") is carried by the seven instances of c2 (Section 2.2) and by the instance of c5 for the line itself, which takes every Form as an argument, with the selections on file as one member (Section 3.6; C8).

---

## 1. c2 `InternalForm`

### 1.1 The definition, in mathematics (DEFINITION)

An **internal Form** is 𝔉 = (𝕜, K, μ, V, 𝒜, ℒ, E, 𝒥): the scalars, the carrier with its measure, the values, the admitted profiles, the action's form ℒ (S = ∫dτ_a ℒ(φ, ∂_τφ), a slot), the energy E of a datum (a slot) and the optional turn. **The quadratic class 𝔔** (QUAD, UNTRACED) adds 𝔮 Hermitian and nonnegative on 𝒜, the modes (e_j, λ_j) and 𝖪, d, r > 0, with ℒ = (𝖪/2)[Re⟨φ̇, φ̇⟩ − (d/r)² Re 𝔮(φ, φ)] and E = (𝖪/2)[Re⟨φ̇, φ̇⟩ + (d/r)² Re 𝔮(φ, φ)]; items 4 and 5 below are its data.

*Correction C1 (CHECK-FREEZE-GEO-DEFS 3.1): what was narrower, and why it no longer is.* The frozen c2 was the class of QUADRATIC actions, so it decided by definition a selection SEL-01 leaves open. Nothing on file derives a quadratic action: SEL-01 calls its P3 "a sufficient dynamics choice" (`SELECTORS_v0.1.md` line 224) and leaves its quartic action (candidate 6, line 167) and its comparison linear in u̇ (candidate 7, line 180; line 18: "a doubled first-order wave") NOT EXCLUDED. Now the action's form is a slot, 𝔔 is a named subclass, every Form on file belongs to 𝔔 (check K3), and every result that needs modes states over 𝔔 and so rests on QUAD by name.

1. **K, μ.** K is a measurable space, the model carrier at unit size (its points named in units of the space's size r); μ is a σ-finite measure on K.
2. **𝕜, V.** 𝕜 ∈ {ℝ, ℂ}, the scalars (ℝ on six spaces, ℂ on K_S, by the approved table); V a finite-dimensional inner-product space over 𝕜: the values at a point. *Correction C2 (CHECK 3.4):* narrower before, V was real on every space, so K_S's values, "1 complex" in the approved dimension table (msg_1070), entered only as a real plane: its admitted profiles a real subspace, its modes and coordinates real, and no statement in the scalars ℂ could be made over c5's spaces. Now the scalars are chosen per space; over ℝ every frozen statement is unchanged (conj and Re are the identity).
3. **𝒜, the admitted profiles.** A 𝕜-linear subspace of the functions K → V: those of class C¹ that meet the end or return conditions 𝓑.
4. **𝔮, the gradient form (of 𝔔).** 𝔮 : 𝒜 × 𝒜 → 𝕜, Hermitian, sesquilinear, Re 𝔮(φ, φ) ≥ 0: any such form, the slot `grad` of `FreezeGeoDefs.QuadraticForm` (Hermitian by `grad_conj`, nonnegative on 𝒜 by `grad_nonneg`; sesquilinear on 𝒜 and with the eigen relation of item 5 (b) for a member, by `IsSpectral`). Nothing in c2 fixes which form. **The isotropic subclass 𝔔_iso** (a named subclass of 𝔔): the members whose 𝔮 is the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size, in V's own inner product, 𝔮(φ, ψ) = ∫_K ⟨∇φ, ∇ψ⟩ dμ. The three constructors of 2.1 and the seven Forms of 2.2 are members of 𝔔_iso by their data (∫⟨φ′, ψ′⟩ dμ on the interval and the circle; `sphereGrad` on S³). The metric of the space is g_a = r² ĝ; it enters 𝔔 only through 𝔮, μ and r. *SERIES-ALIGN-11 (queue C11-1, the project manager's decision; CHECK-COLOUR-C6 section 7, item 3): what was narrower, and why it no longer is.* Narrower before, this item's words fixed 𝔮 as the isotropic form (before, "the integral over K, with μ, of the inner product of the gradients in the carrier's own metric ĝ at unit size"), while the Lean's `grad` slot holds any Hermitian form nonnegative on 𝒜, so the words and the Lean said two things. Now the words are the slot's (the general case, PROOF_GATE G3; the action is already a slot by C1), and the old words name 𝔔_iso, so nothing proved is lost: every statement made on the old words is a statement on 𝔔_iso. A document written before SERIES-ALIGN-11 that cites "item 4's words" means 𝔔_iso. The Lean is unchanged: `QuadraticForm` already has the slot. **Statements on file that rest on 𝔔_iso**, each saying so at its place (searched in the theory repository for `QuadraticForm`, `grad`, 𝔔 and these words): (1) `space-colour`'s DERIVE-COLOUR-C6, Step 7, under X-level without the level's common phase: "not eight" on every colour Form of 𝔔 with the approved row (C19, C20; the bound g ≤ 2 uses an eigen-equation with two derivatives) holds on 𝔔_iso and stops holding on the slot, which reaches eight at a level of three oscillators (route (d)); under X-value, under X-turn, and under X-level with the level's common phase it holds on both; on C0, a member of 𝔔_iso (`formC`), it holds under every definition on both; its uses (section 0 item 6 and the line on what the result rests on, sections 5 and 6, objections 1 and 11, controller items 5 and 7, R3, the title) say so; (2) the same derivation's C17 and C18 under X-value (every map of V keeping its inner product keeps the action; 𝔔 never eight under X-value) hold on 𝔔_iso, and on the slot an anisotropic 𝔮 gives eight inside 𝔔 on other rows (route (c)); (3) GEO line 0.5 as `object-geometry`'s SPEC carries it (3.1 (ii)): its |∇φ|² and the Laplacian of its wave equation; (4) `object-geometry`'s card c4 (its input writes the action with |u_ξ|²) and card c6 (the circle Form; a note at its inputs). The search found no other statement stated over 𝔔 that uses the form of 𝔮 beyond the data of items 4 and 5.
5. **The modes (of 𝔔).** A countable index J, profiles e_j and numbers λ_j ≥ 0 with
   - (a) e_j ∈ 𝒜, every admitted profile square integrable, and ⟨e_i, e_j⟩ = δ_ij in L²(K, μ; V);
   - (b) 𝔮(e_j, ψ) = λ_j ⟨e_j, ψ⟩ for every ψ ∈ 𝒜;
   - (c) for every φ ∈ 𝒜, with x_j(φ) := ⟨e_j, φ⟩ ∈ 𝕜: Σ_j |x_j(φ)|² = ‖φ‖² and Σ_j λ_j |x_j(φ)|² = Re 𝔮(φ, φ) (over ℝ, the frozen Σ_j x_j(φ)² and 𝔮(φ, φ)).
6. **𝖪, d, r > 0 (of 𝔔).** The action coefficient, the internal speed and the size; ω_j := d √λ_j / r.
7. **No clock in the Form.** The clock τ_a of a wave is the clock of the whole that carries it (τ_a, among the fields of `particle-standing-waves` c1's card): one event carries wholes in different motions, and on file their rates differ (f/γ, DT-5). a3's target for a whole on a platform is `Geometry.ClockOnPlatform`. *Correction C3 (CHECK 3.6 (1)); the frozen slot DID NOT AGREE.* The frozen item was "k_τ ∈ ℝ, the slot of the clock": one rate in each Form, and c5 gives one Form per event, so every whole at an event x had the same internal clock rate. At one event a whole on a platform and a whole moving at 3C/5 have the rates f and 4f/5 (γ = 5/4), which differ by f/5 for every f > 0 (CHECK Section 2, recomputed exactly); one real number cannot equal both. The clock belongs to each whole. One clock rate per event is general relativity's premise and must never be built into a definition (rule 8; Section 7, item 5).
8. **𝒥, optional: the turn,** given by its reading J(φ, φ̇), where the space has one.

In 𝔔 the action is S = (𝖪/2) ∫ dτ_a [ Re ∫_K ⟨∂_τ φ, ∂_τ φ⟩ dμ − (d/r)² Re 𝔮(φ, φ) ] (GEO line 0.5), and the energy of a datum (φ, φ̇) is E = (𝖪/2)[ ‖φ̇‖² + (d/r)² Re 𝔮(φ, φ) ], with τ_a the clock of the whole that carries the wave (item 7). Outside 𝔔, ℒ and E are the space's own, each a slot.

**The closed form and the energy domain, for a member of 𝔔** (DEFINITION, from the data). Let H be the closure of 𝒜 in L²(K, μ; V). Put 𝔮̄(φ) := Σ_j λ_j |x_j(φ)|² on 𝓓 := {φ ∈ H : Σ_j λ_j |x_j(φ)|² < ∞}. By (c), 𝔮̄ = Re 𝔮 on 𝒜; through (a) and (c), φ ↦ (x_j(φ))_j carries H onto ℓ²(J; 𝕜), so 𝓓 with ‖φ‖² + 𝔮̄(φ) is a weighted ℓ², and 𝔮̄ is closed and nonnegative; the finite sums of modes lie in 𝒜 and are dense in 𝓓 in that norm. So 𝔮̄ is the card's "closed nonnegative quadratic form 𝔮 on L²(K, μ; V)", 𝓑 is read as 𝒜 (its C¹ core) and as 𝓓 (its domain), and 𝓓 × H is the energy domain on which `object-geometry` c3 states its sum.

The card c2 reads: "a carrier K with measure μ; a finite-dimensional real inner-product space V of values; the end or return conditions 𝓑 as the domain of a closed nonnegative quadratic form 𝔮 on L²(K, μ; V); a complete orthonormal family of modes e_j with 𝔮(e_j) = λ_j ≥ 0; constants K > 0, d > 0, r > 0, ω_j = d√λ_j/r; a clock τ (its identification: c2 holds the slot, a3 fills it); an optional turn with reading J. No field joins two Forms." The corrected c2 is wider than the card's text at C1 (the card's form is 𝔔's) and at C2 (the card's values are real), and it holds no clock slot (C3); on 𝔔 at 𝕜 = ℝ, with the clock taken as the whole's, it is the card exactly. The card changes at the alignment pass (CHECK-FREEZE-GEO-DEFS Section 11, For the controller 2); no SPEC card is edited here.

### 1.2 The definition, in Lean (`FreezeGeoDefs.InternalForm`, line 185; `FreezeGeoDefs.QuadraticForm`, line 215)

`structure InternalForm (𝕜 K V : Type) [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V] [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V]`. The scalars `𝕜`, the carrier `K` and the values `V` are the structure's three type arguments (C2; before, V finite-dimensional REAL was in the type). `structure QuadraticForm (𝕜 K V : Type) … extends InternalForm 𝕜 K V` is the class 𝔔 (C1).

| Structure field | Type | What it is | Source; label |
|---|---|---|---|
| `μ` | `Measure K` | dμ_a | GEO-X-4; the schema DEFINITION (assistant-written, UNTRACED as physics); each instance's measure UNTRACED with its Form |
| `sigmaFinite` | `SigmaFinite μ` | needed by every L² statement; the seven carriers are finite | instance attribute |
| `admitted` | `Submodule 𝕜 (K → V)` | 𝒜: C¹ profiles meeting 𝓑 | GEO-X-4's 𝓑_a; on S³ "smoothness replaces endpoint conditions" (GEO-S-2); C2 (before `Submodule ℝ`); LIN-B (C10) |
| `lagrangian` | `(K → V) → (K → V) → ℝ` | ℒ(φ, φ̇), the action's form: S = ∫dτ_a ℒ | C1, a slot; ACTION (GEO line 0.5, UNTRACED) |
| `energy` | `(K → V) → (K → V) → ℝ` | E(φ, φ̇), the energy of a datum as the space states it | C1, a slot; each space document's stated energy, the variation as physics IMPORT |
| `turn` | `Option ((K → V) → (K → V) → ℝ)` | 𝒥 by its reading J(φ, φ̇) | GEO-X-15 |
| *in `QuadraticForm` (𝔔):* `grad`, `grad_conj`, `grad_nonneg` | `(K → V) → (K → V) → 𝕜`; Hermitian; `0 ≤ Re 𝔮(φ, φ)` on 𝒜 | 𝔮 | GEO line 0.5 (the gradient term of S_a); C1, C2 |
| `Mode`, `countable`, `mode` | `Type`; `Countable Mode`; `Mode → K → V` | J and (e_j) | a choice of basis inside each eigenspace: row X-c NOT FIXED; a change of basis set aside (d2) |
| `eig`, `eig_nonneg` | `Mode → ℝ`; `0 ≤ eig j` | λ_j | G-b; GEO-X-16 |
| `coeff`, `speed`, `size` and their positivity | `ℝ`, `0 < _` | 𝖪, d, r | each space's constants, GEO Layer 3 (all NOT FIXED on file) |
| `lagrangian_eq`, `energy_eq` | equalities | ℒ and E of 𝔔, in 𝔮, μ, 𝖪, d, r | QUAD (UNTRACED) |

The frozen structure field `clockRate : ℝ` (k_τ) is removed: DOES NOT AGREE (C3, Section 1.1 item 7); τ_a is the whole's.

Definitions (no structure fields): on `InternalForm`, `pair φ ψ = ∫ ⟨φ y, ψ y⟩ dμ`, in 𝕜; on `QuadraticForm`, `coord j φ = pair (mode j) φ`, in 𝕜, and `omega j = speed · √(eig j) / size`. The energy is no longer a definition on c2 (C1): it is the slot `energy`, pinned in 𝔔 by `energy_eq` to coeff/2 · (Re pair φ̇ φ̇ + (speed/size)² · Re grad φ φ), the frozen formula over ℝ.

The two **membership obligations** are named `Prop` structures, not structure fields of `QuadraticForm`:
- `IsSpectral Q` (line 259): `memL2` (every admitted profile in L²), `grad_add`, `grad_smul` (𝔮(cφ, ψ) = c̄ 𝔮(φ, ψ): 𝔮 sesquilinear on 𝒜), `mode_mem`, `normed`, `orthogonal` (of the modes of one space, in L²), `eigen` (item 5 (b)).
- `ModesComplete Q` (line 273): `l2` and `energy`, the two sums of item 5 (c), with ‖x_j‖² and Re.
- `IsMember Q := IsSpectral Q ∧ ModesComplete Q` (line 279): membership of 𝔔. Over ℝ all three say exactly what the frozen ones say (conj and Re the identity, ‖x‖² = x²).

Why the obligations are named apart: on file they hold in other encodings for some instances and are gaps for others (Section 2.3). As structure fields, no instance could be written until every gap is closed; named apart, every instance is written now and every proof still owed is in plain view. **Not weaker than the card:** a member of 𝔔 is the data with `IsMember`; every card that needs modes (`object-geometry` c3 `modal_energy_sum`, c4 (ii′), c6 (iii′)) takes "a `QuadraticForm`" with `IsMember` as a hypothesis, and so rests on QUAD by name (CHECK Section 11, For the controller 2).

### 1.3 What c2 leaves open (none closed by choice)

1. **Which Form each space has.** The structure takes any Form, with any action (C1). The instances of Section 2 are the selections on file, UNTRACED (SEL-01 for K_Q: "The Form as a whole: sufficient, not unique."; no selector for the six others; colour's `space-colour` c6 not yet derived).
2. **Every constant 𝖪, d, r** (GEO Layer 3: Q-a to Q-c, S-a, S-b, S-d, C-a to C-c, F-a to F-c, I-a to I-c, G-a to G-d, E-a to E-c, all NOT FIXED), with what is free by result: (d, r) ↦ (bd, br) keeps every ω_j (`form_symmetry`; rows Q-j, C-h, I-g, G-h, E-i), and (amplitude, 𝖪) ↦ (c · amplitude, 𝖪/c²) keeps action and energy (`amplitude_symmetry`; S-b FREE BY RESULT, `object-geometry` 3.7).
3. **The internal clock** (DT-5; G-g; rows Q-g, C-f, F-g NOT FIXED; GEO-Q-5 MISSING): no longer a slot of the Form (C3). It is each whole's clock τ_a (`particle-standing-waves` c1); its identification is a3's, with `Geometry.ClockOnPlatform` the target for a whole on a platform and a whole in motion a3's. Before, it was an argument of every instance, held once per Form per event.
4. **The turn on K_C, K_F, K_I, K_G, K_E** (GEO-X-15, PROSE ONLY; C-e NOT FIXED): an argument of each of those instances.
5. **The basis inside each eigenspace** (the phase θ₀ of the circle modes; the spin family): X-c NOT FIXED, d2 set aside: arguments.
6. **The admission G_a:** Granularity's (GRN-50 to 70; `object-geometry` G-i: "G free"). c2 holds no whole-turn test.
7. **Whether a Form changes from event to event:** row X-m, carried by c5 (Section 3.4).
8. **The class.** c2 is the class of every action ℒ(φ, φ̇); the quadratic class 𝔔 is the one every Form on file instantiates, and QUAD is the named predicate `Geometry.Quadratic`. All seven selections on file are members of 𝔔 (check K3). Among the alternatives SEL-01 names for K_Q, the common-rest-frequency action (its candidate 5, with λ_n = (nπ)² + (L_QΩ₀/v_Q)²), the circle and the free ends are members of 𝔔; `space-flavour`'s named alternative (a term −(v_F/L_F)²w² inside the action) and `space-gravitational-coupling`'s (another F_G profile) are members of 𝔔. SEL-01's quartic action (candidate 6) and its comparison linear in u̇ (candidate 7, SEL-01's "a doubled first-order wave"), both NOT EXCLUDED there, are Forms of c2 outside 𝔔 (checks K1, K2: the quartic term is homogeneous of degree 4, and the Lagrangian (γ/2)ε(u, u̇) − (b/2)|u′|², linear in u̇, has no kinetic term ‖φ̇‖²); c2 decides no selector. *Narrower before (C1):* the frozen class was 𝔔 itself, so those two candidates were excluded by definition and the frozen sentence "c2 decides no selector" did not hold; now it does.
9. **The core class C¹.** 𝔮̄ is the same for every core dense in 𝓓 in the form norm; C¹ is the class the Lean on file uses (C¹ data: `space-charge` A.12, `Pilot.Closed.inertia_modal_identification_goal_closed`).

### 1.4 Premises c2 carries, with labels

GEO-X-4's schema (the page's "DEFINITION from the two constructions"; assistant-written, so UNTRACED as physics). ACTION: each Form has an action S = ∫dτ_a ℒ(φ, ∂_τφ), local in the clock τ_a of the whole that carries it; every Form on file and every SEL-01 alternative is written so (UNTRACED, GEO line 0.5); ℒ itself is a slot. LIN-B: 𝓑 is linear (a subspace of profiles): DEFINITION, on file for every Form and every SEL-01 alternative (C10: a premise inside c2 that the frozen text did not label). QUAD, every Form's action quadratic (GEO line 0.5, GEO-X-5): UNTRACED, as each selection is; it is no longer inside c2 (C1), but the class 𝔔 and the named predicate `Geometry.Quadratic`, on which every result that needs modes rests by name. The energy expression E: as each space document states it, the variation as physics IMPORT (each `space-*` 3.1); a slot of c2, pinned in 𝔔; no definition here uses δS = 0. Nothing else: no constant has a value, no number of bodies, no place, no clock.

---

## 2. The carriers on file and the seven Forms

### 2.1 Three general constructors

| Lean (line) | Carrier, measure | 𝒜 | 𝔮 | Modes, λ | General in |
|---|---|---|---|---|---|
| `intervalForm b m 𝖪 d r 𝒥` (312) | [0, 1] ⊂ ℝ, μ = m·dy (`intervalMeasure`) | C¹, φ(0) = φ(1) = 0 | ∫⟨φ′, ψ′⟩ dμ | √(2/m) sin(nπy) b_i, n ≥ 1; λ = (nπ)² | V with any orthonormal basis b; m, 𝖪, d, r: the class of `object-geometry` c4 |
| `circleForm b σ 𝖪 d r θ₀ 𝒥` (388) | (0, 2π] ⊂ ℝ, μ = dθ/2π (`circleMeasure`) | C¹, φ(θ + 2π) = σφ(θ), σ = ±1; zero mean when σ = +1 | ∫⟨φ′, ψ′⟩ dμ | √2 cos(m(θ − θ₀)) b_i, √2 sin(m(θ − θ₀)) b_i; m = n + 1 (σ = +1) or n + ½ (σ = −1), n ∈ ℕ; λ = m² | V, σ, θ₀, 𝖪, d, r: the class of c6 (σ = +1) and the marked circle (σ = −1) |
| `sphereForm k 𝖪 d r J deg Y 𝒥` (482) | Hopf coordinates (η, α, β), dμ_S = (sin η cos η / 2π²) dη dα dβ (GEO-S-1; `hopfIntegral`) | Φ = G ∘ hopf, G : ℂ² → V of class C¹, G(e^{iξ}z) = e^{−ikξ}G(z) | ∫(\|Φ_η\|² + \|Φ_α\|²/cos²η + \|Φ_β\|²/sin²η) dμ_S on the diagonal, Hermitian (`sphereGrad`) | the family an argument; λ = ℓ(ℓ + 2), ℓ = \|k\| + 2h at degree h | k, V (any finite-dimensional complex space), 𝖪, d, r, the family |

The interval and the circle are `QuadraticForm ℝ ℝ V` and the sphere is `QuadraticForm ℂ (ℝ × ℝ × ℝ) V`: each is a member of 𝔔 by its data (`lagrangian_eq`, `energy_eq` by `rfl`), and none takes a clock (C3). *Correction C2 at the sphere:* narrower before, the S³ constructor's values were ℂ only, taken as a real plane with a real 𝔮; now its values are any finite-dimensional complex V, 𝒜 is a ℂ-subspace, and its Hermitian 𝔮 is proved conjugate-symmetric (`integral_conj`, `inner_conj_symm`) with nonnegative real part (`integral_re`, or `integral_undef`, with `inner_self_nonneg`).

A profile on the circle is a function on ℝ with the return condition, so the function space needs no chart; the mark of the marked circle (θ = 0, where the angle starts, GEO-C-1) enters no definition. On S³ the mode family is an argument because the spectrum, the multiplicity and the completeness are goals on file (`space-spin` S1); only ℓ = 1 is written (√2 z̄₁, √2 z̄₂).

### 2.2 The seven, each by substitution (lines 545 to 593)

| Term | Lean | Substitution | Constants on file | Turn |
|---|---|---|---|---|
| K_Q | `formQ` | `intervalForm`, V = ℝ² (Euclidean, its standard basis), m = L_Q (GEO-Q-1: "In y = ξ/L_Q the measure is L_Q dy"), 𝖪 = α_Q, d = v_Q, r = L_Q | L_Q, v_Q, α_Q (Q-a to Q-c); Q-j free by result | J_Q = α_Q ∫ ε(u, u̇) dξ (GEO-Q-6, Q-8; `turnQ`) |
| K_S | `formS` | `sphereForm`, 𝕜 = ℂ, V = ℂ, 𝖪 = I_S, d = v_S, r = a_S, so Ω = v_S/a_S (SIZE-S) | Ω, I_S, a_S (S-a, S-b, S-d); k = 1 on file (S-g; OPL-0379 UNTRACED), an argument | Q = −I_S Im⟨Φ, Φ_τ⟩ (GEO-S-4, S-5; `turnS`) |
| K_C | `formC` | `circleForm`, σ = −1, V = ℝ, 𝖪 = M_C, d = v_C, r = a_C | a_C, v_C, M_C (C-a to C-c); C-h | an argument (C-e NOT FIXED) |
| K_F | `formF` | `intervalForm`, V = ℝ, m = 1 (dξ_F/L_F = dy), 𝖪 = 𝓘_F, d = v_F, r = L_F | L_F, v_F, 𝓘_F (F-a to F-c) | an argument |
| K_I | `formI` | `circleForm`, σ = +1, V = ℝ, 𝖪 = κ_I, d = v_I, r = a_I | a_I, v_I, κ_I (I-a to I-c); I-g | an argument |
| K_G | `formG` | `circleForm`, σ = +1, V = ℝ, 𝖪 = κ_G, d = v_G, r = a_G/√F_G, F_G > 0 | a_G, v_G, κ_G, λ_G (G-a to G-d); 𝒯 supplied (G-e); G-h | an argument |
| K_E | `formE` | `circleForm`, σ = +1, V = ℝ, 𝖪 = κ_E, d = c_E, r = R_E | R_E, c_E, κ_E (E-a to E-c); E-i | an argument |

No Form takes a clock (C3): the clock τ_a is the whole's. Before, a clock slot k_τ was an argument of all seven. Labels: every Form UNTRACED, selected (P1 to P4, P6; A1 to A3 with M1; CC-P01, CC-P02; F P1 to P3; IP1, IP2, IP4; GP2 to GP4; EQP2).

- **Frequencies.** Each instance's ω_j is the table on file (`InternalWaveSpeed.Mode.factor`): nπv_Q/L_Q; Ω√(ℓ(ℓ + 2)); ν_C\|m\|, m ∈ ℕ + ½; nπv_F/L_F; nv_I/a_I; nv_G√F_G/a_G; nc_E/R_E. For K_G, c2 reads the size on K_G's own rulers, dℓ_G = (a_G/√F_G)dθ (GEO-G-1), so λ = n² and r = a_G/√F_G; `Dispersion` writes the same ω with eigenvalue n²F_G and r = a_G.
- **Energies.** Each instance's `energy` slot is the energy on file: for K_Q, (α_Q/2)∫(\|u̇\|² + v_Q²\|u_ξ\|²)dξ; for K_S, (I_S/2)∫(\|Φ_τ\|² + Ω²\|∇Φ\|²)dμ_S; for the circles, (𝖪/2)∫(u̇² + (d/r)²u_θ²)dθ/2π; for K_F, (𝓘_F/2)∫(ẇ² + v_F²w_ξ²)dξ_F/L_F.
- **Two writings of the interval's measure on file.** GEO-Q-1 writes K_Q with dξ (total L_Q) and warns: "Dropping the electric factor would change the calculated circulation and energy." `object-geometry` c4 writes the interval with dξ/L (total 1). The action and every reading are linear in the pair (𝖪, μ), so (μ, 𝖪) and (μ/L, 𝖪L) give one action: c4's instance at V = ℝ² is `formQ` with 𝖪 = α_Q L_Q. `formQ` keeps GEO-Q-1's writing.
- **K_E's clock on file.** `space-charge-coupling` 3.1 writes S_E with dt (and GEO-Q-5: "EQP1 registers it to the apparatus clock of the charge-coupling receiver"). Under the corrected c2 no Form holds a clock (C3): which clock S_E's dt is belongs to the whole that carries the wave, and its identification is a3's, as on the six others.
- **Not part of any Form** (readings or preparation data, so not in c2): κ_Q (q = κ_Q J_Q, DEF Q-1); spin's ε (the analyser A5, GEO-S-5); K_E's g and η (EQP3, EQP4); K_I's spring K_s, ℓ_s and IP3; K_F's drive w_d and ε_F.
- **K_G and M³.** GP2's registration B_α ties a tangent of K_G to a unit direction e of M³ (UNTRACED). c2 and c5 carry it only through the number F_G(x) = 1 + λ_G eᵀ𝒯(x)e, a constant of the Form over the event x (X-14 (b), the one internal metric on file that depends on the place; GEO line 0.10: "of an internal metric only through its Form"). No structure field joins K_G and M³.

### 2.3 The membership obligations of each instance, as they stand on file

| Instance | `IsSpectral` on file (another encoding) | `ModesComplete` on file |
|---|---|---|
| interval: K_Q, K_F | `Pilot.Closed.dirichlet_spectrum_interval_goal_closed` (GENERAL), `Spectra.sine_orthogonality`, `flavour_modes_orthonormal`; `space-charge` A.5, A.6 | L²: by the odd extension and Fourier, not in Lean; energy norm: `full_energy_transform_goal` not proved (c4 (iii), GAP for T1) |
| circle, σ = +1: K_I, K_G, K_E | `Spectra.periodic_spectrum`, `profile_normalization`, `profiles_orthogonal`; c6 (i), (ii) to write (at any phase θ₀) | L²: Mathlib's `fourierBasis` on `AddCircle` (complex; the real zero-mean form not written); Parseval on C¹: `Pilot.Closed.inertia_modal_identification_goal_closed` (closed); energy norm: c6 (v), GAP for T1 |
| circle, σ = −1: K_C | `twisted_spectrum`, `harmonic_twisted_iff`, `twisted_reconstruction` | `space-colour` c2 `holonomy_circle_bridge` through `twisted_to_periodic` (conditional) |
| sphere: K_S | spectrum and multiplicity: goals (`space-spin` S1); ℓ = 1: `spin_highest_norm` | S.EXTRA.274; goal S1 |

None is restated yet in 𝔔's encoding (functions K → V and the measures above; on K_S in the scalars ℂ). Showing each instance a member of 𝔔 is `object-geometry` a2 (DERIVE-FORM, Claude), the proofs then Codex's.

---

## 3. c5 `Geometry`

### 3.1 The definition, in mathematics (DEFINITION)

A **Geometry with n distance coordinates** is 𝒢 = (A, (𝕜_a, K_a, V_a)_{a∈A}, (𝔉_{a,x})_{a∈A, x∈M}, (Ext, 𝕜_ext, ψ, ρ), C, f, h), where:

1. **M = ℝ × ℝⁿ, the events** x = (t, **x**), in the units of the observer at infinite distance, A (A1; GEO-M3-1, GEO-T-1; n = 3 the case the author allows: "we can have only one time coordinate and three distance coordinates"). Past, present and future: every t ∈ ℝ, no order on t used.
2. **A, the attributes:** a finite set (GEO-X-1); A2's seven an instance.
3. **𝕜_a, K_a, V_a:** for each a, the scalars (ℝ or ℂ, chosen per space: C2), the model carrier and the values. The fibre over x, K_{a,x} = π_a⁻¹(x), is a copy of K_a, labelled point for point (GEO-X-3).
4. **𝔉_{a,x}:** for each a and each event x, an internal Form (c2) on (𝕜_a, K_a, V_a), with any action (C1) and no clock (C3): the Form on the fibre over x.
5. **C > 0,** with κ = 1/C² at every event (GEO-T-3, DERIVED from (L); its value AN-2's).
6. **f : M → ℂ,** the clock rate of the observer on a platform at x's place, read against A (SA-4: dτ = f dt). *Correction C6 (CHECK 3.6 (2)):* narrower before, f : M → ℝ could not hold GEO line 0.9's value "F < 0 ⇒ f = ±i√(−F)" (for an observer on a platform there, CB-6), and the real type carried in general relativity's premise that an observer on a platform has a real clock rate, so that none exists where F < 0 (Section 7, item 4). Now nothing about the sign, the reality or the value of f is imposed.
7. **h : M → symmetric bilinear forms on ℝⁿ,** that observer's rulers (SA-4: dℓ² = h(dx, dx); dℓ_d = B_d dx_d is the diagonal case).
8. **The external block:** a type Ext with a whole's profile ψ : Ext → (ℝⁿ → 𝕜_ext) and density ρ : Ext → (ℝⁿ → ℝ) on the places at one moment, each a slot (NOT FIXED); the place of a whole is the centre of its density for a measure of the calculation. *Correction C4 (CHECK 3.2):* narrower before, c5 left the external block's values an argument (`Block Ext`), and c3 inherited `Decay`'s generic external block, so neither held a whole's density or profile on M³; in the frozen checks 7 and 8 the place P was a free argument, tied to no history. Now the type and the readings belong to c5 (they are the M³ + M¹ term's, the same for every whole, as V_a and the turn reading are the internal terms'), the values belong to each history, and P(T) = (T, place) is the whole's own place, taken from its own history (queue P1; `particle-standing-waves` 3.1 (ii), (iv)). What the external block is (a wave and its rate, a wave alone, or coordinates as in `Decay`'s witnesses), whether the profile is real or complex (gww a3), and which density the centre uses (‖ψ‖², or the energy density of `momentum`'s centre of energy) are NOT FIXED on file, and c5 fixes none of them.

Nothing else: no metric on M, no structure field taking two attributes, no pairing of two terms, no curvature as a structure field.

**How "+" is met.** (i) Each internal space enters as its own family 𝔉_{a,·}; no structure field takes two attributes, and none joins an internal Form to M³ + M¹. (ii) No inner product, metric or measure joins two terms: the comparison 𝒪_ab of GEO.compare has a value only with its data, which c5 does not hold (the data are `geometry-where-when-what` 3.5's, a3; the pairing between two spaces is `object-geometry` 3.6's, MISSING, d1). (iii) A point of a fibre, (x, y) with y ∈ K_a, states that space a sits over every event (GEO-X-3); no measure or metric is given to such pairs, so nothing makes a product of M³ + M¹ with K_a. Dπ_a = 0 on internal tangents holds because moving inside a fibre leaves x fixed (GEO.noExternalSize). (iv) The pair (t, **x**) is GEO line 0.1, the example the "+" text itself gives of how M³ and M¹ sit together ("an event is a place and a time, x = (t, **x**) ∈ ℝ × ℝ³"); c5 gives the pair no metric: the time reading f and the rulers h are separate structure fields.

**What "3,1" carries in c5** (`objects-framework` 3.4 (i) (3)): a tally, one time and n distance coordinates, and the readings f, h. On every arrangement that does not change in time, central result 14 builds from them ĝ = −C²f²dT² + h and its curvature, the mathematical definition of curvature on M3,1 (msg_1223); beyond that class row 1-b is NOT FIXED, and c5 holds no metric, so nothing there is decided. **General** (3.4 (i) (4)): f and h are given for every arrangement of every number of bodies; central results 12 and 13 (the clock rates, the amounts read and the rulers between any places, by the integral of f · dr) are statements about f and h, not structure fields; lines 0.9 and 0.10 (one body) are one listed case (`object-geometry` 3.2 (vi)). **Observers in motion** read the platform readings through results, never through a structure field: f/γ (`moving_observer_reads`); the rulers along and across the motion (central result 13 (iii)).

### 3.2 The definition, in Lean (`FreezeGeoDefs.Geometry`, line 608)

`abbrev Place (n : ℕ) := Fin n → ℝ`; `abbrev Event (n : ℕ) := ℝ × Place n`. The coordinate type's own Lean norm is used for no reading; the rulers are `rulers`.

| Structure field | Type | What it is | Source; label |
|---|---|---|---|
| `A`, `instFintype`, `instDecEq` | `Type`, `Fintype A`, `DecidableEq A` | the attributes | GEO-X-1 (registry 1.1 to 1.7); GEO-X-2, one space per attribute (HINT, msg_966, Section 3.5) |
| `carrier`, `instMeas` | `A → Type`, measurable | K_a | GEO-X-3 with GEO-P01 (UNTRACED) |
| `scalar`, `instRC` | `A → Type`, `RCLike (scalar a)` | 𝕜_a | C2; ℝ or ℂ per space (the approved table's values, instance data) |
| `values`, `instNorm`, `instInner`, `instFinDim` | `A → Type`, finite-dimensional inner-product over `scalar a` | V_a | GEO-X-4; C2 (before: real) |
| `form` | `(a : A) → Event n → InternalForm (scalar a) (carrier a) (values a)` | 𝔉_{a,x} | GEO-X-5; each Form an argument; the general Form (C1), no clock (C3) |
| `Ext`, `instExt` | `Type`, `AddCommMonoid Ext` | the external block's values | C4; GEO-X-11's one history; `particle-standing-waves` 3.1 (iv); queue P1 |
| `extScalar`, `instExtRC` | `Type`, `RCLike extScalar` | 𝕜_ext, the scalars of a whole's profile on M³ | C4; real or complex: the overlap's data (gww a3), NOT FIXED |
| `profile` | `Ext → Place n → extScalar` | ψ, read from a whole's external block | C4; gww 3.5's ψ_A; a slot |
| `density` | `Ext → Place n → ℝ` | ρ, read from a whole's external block | C4; gww 3.6; which density NOT FIXED |
| `C`, `C_pos` | `ℝ`, `0 < C` | C | GEO-T-3; AN-2 |
| `clockRate` | `Event n → ℂ` | f | SA-4 (DEFINITION); C6 (before: `Event n → ℝ`) |
| `rulers`, `rulers_symm` | `Event n → LinearMap.BilinForm ℝ (Place n)`, symmetric | h | SA-4 (DEFINITION) |

`RCLike` takes its type as a semi-out-parameter, so the two `RCLike` instance structure fields of `Geometry` and the family `scalar7RC` are registered under `set_option synthInstance.checkSynthOrder false in` (a lint on instance order only; no axiom, no `sorry`).

### 3.3 Definitions on c5 and named predicates (none a structure field)

- `volumeSq x = det h(x)`: GEO-X-19's w², exact. c5 defines no measure on M³: the overlap's dV is gww 3.5's DEFINITION to write (a3); where det h < 0, w is not real and no measure is on file. (Line 668.) *Correction C7 (CHECK 3.6 (3)):* narrower before, the frozen `volumeFactor x = √det h(x)` used Lean's `Real.sqrt`, which is 0 for a negative number, so `physVolume t` gave measure zero to every place where det h < 0 (in the one-body listed case, the places past F = 0, where h = diag(1/F, r², r²)), while its docstring called it "the physical volume in the frame of the calculation". Now no measure is defined, w² is kept exactly, and `place` and every check take the measure ν as an argument: every WWW statement holds for every σ-finite ν. The frozen check 10 (σ-finiteness of `physVolume`) is moot.
- `UnitAtInfinity` (line 672): SA-7, f → 1 at infinite distance (the limit 1 in ℂ); a DEFINITION, a choice of unit, applied where a result uses it.
- `Quadratic a` (line 677): QUAD for space a, its Form over every event of the class 𝔔 (C1). A named predicate, never a structure field; the selections on file meet it on every space (check K3).
- `ClockOnPlatform P τ` (line 687): ∀ T, dτ/dT = f(P(T)) for a whole on a platform along P; a3's target, named, not imposed; a whole in motion is a3's. Hints msg_886 ("Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1": the parts of one whole share its clock) and msg_888; `geometry-where-when-what` 3.3 (i): QVET_1 SC-b5, answered on file at one place. *Correction C3; the frozen predicate DID NOT AGREE as typed (CHECK 3.6 (1)).* The frozen `PlatformClocks` (∀ a x, k_τ(𝔉_{a,x}) = f(x)) was the platform case only, on a clock rate held once per Form per event: at one event a whole on a platform runs at f and a whole moving at 3C/5 at 4f/5, and one rate per event cannot hold both. Now the statement is the same per whole, and nothing per event is imposed. One clock rate per event is general relativity's premise and must never be built into a definition (rule 8; Section 7, item 5).
- `FormSameEverywhere a` (line 691): row X-m for space a; NOT FIXED. On file it fails on K_G wherever the tide changes.
- `MeasureSameEverywhere a` (line 694): the measure clause of `geometry-where-when-what` 3.5's class FACTOR.
- `Block` (line 698): the blocks of a history over c5 on `Decay`'s `Option` indexing: the external block `G.Ext`, c5's own structure field (C4), and on each internal space the state s_a = (φ_a, ∂_τφ_a) (GEO-X-4).
- `place ν e` (line 711): `centre ν (G.density e)`, the place of a whole at one moment, the centre of its density for a measure ν of the calculation (gww 3.1, 3.6; C4). DEFINITION.

### 3.4 What c5 leaves open (none closed by choice)

1. **A itself:** any finite set. Whether the seven are fundamental (msg_1056: "there's a good chance that our seven attributes are not truly fundamental") is not decided.
2. **Every Form:** an argument (each space's selection; colour's c6).
3. **X-m:** whether a Form changes with the event (K_G's does on file, through F_G).
4. **The pairing between two spaces** (`object-geometry` 3.6, GEO-X-17 MISSING; the decision set aside, d1): no structure field. No sentence here says two spaces are orthogonal.
5. **Beyond the still class:** the signature (row 1-b); M³'s topology, smooth structure and orientation (M3-b to M3-d). The coordinate type ℝ × ℝⁿ brings ℝ^{n+1}'s with its Lean type: the HIDDEN CHOICE `object-geometry` 3.2 (viii) names for its a1, carried here unchanged and named.
6. **The values of f and h:** central results 12 to 14 on the still class; a4 for every arrangement (THEORY_COMMON 2a, the integral of f · dr with point amounts whose setup changes at each step). No sign is imposed on f, no positivity on h. f is typed complex (C6): Document 11's continued accounts keep it real ("the time of the observer at infinite distance runs the other way along the body"), and the imaginary value GEO-T-6 gives an observer on a platform at a place where f² < 0 (the one-body formula past F = 0; CB-6, for such observers only) is representable (f valued in ℂ); c5 decides nothing about the reality, sign or value of f.
7. **SA-7:** a predicate where used.
8. **The internal clocks** (a3): each whole's (C3); `ClockOnPlatform` names the target for a whole on a platform; c5 holds no clock rate per event for the wholes there.
9. **n.**
10. **The moment shared by separated bodies** (COL-10 with TM-3, the Collapse's): c5 holds none; every reading is on one named observer's clock.
11. **The second clock on file**, `Ownership.pathRate` on one supplied external metric (GEO-T-2 (b), EXT-CLOCK UNTRACED): c5 carries SA-4's reading (a) and no external metric, so (b) needs a supplied metric. Whether `pathRate` on result 14's ĝ is Cf on a platform and Cf/γ in motion is a3's (`object-geometry` 3.2 (vii)).
12. **The external block's content** (C4): its type, whether a whole's profile on M³ is real or complex (`extScalar`, gww a3), and which density the centre uses: slots, NOT FIXED.
13. **The measure on M³** (C7): none; the overlap's dV is gww 3.5's DEFINITION to write (a3).

### 3.5 Premises c5 carries, with labels

A1, the events (registry 1.0, "just is"). A2, the attributes (registry 1.1 to 1.7); one space per attribute (GEO-X-2; HINT, the author, msg_966, 1 December 2026: "…it's possible that each attribute does not have it's own internal space, but we made this assumption." and "the math is much easier to do it this way."). *Correction C9:* the frozen text quoted GEO-X-2's wording ("We assumed it does because the mathematics is much easier this way") as the author's; it is not his typed words (CHECK Section 8, point 5; archive, msg_966). GEO-X-3, a fibre over every event (GEO-P01, UNTRACED). FIBRE-MODEL, the fibres of one space over every event are copies of one model carrier, point for point (UNTRACED, with GEO-P01; on file every Form is written on one carrier). SA-4, the readings (DEFINITION), f valued in ℂ (C6). GEO-T-3, κ = 1/C² at one event (DERIVED from (L)). SA-7 (DEFINITION, a choice of unit), as a predicate only. The scalars, ℝ on six spaces and ℂ on K_S: the approved dimension table (msg_1070), instance data of `approvedLine`, not premises of c2 or c5. The external block, its profile and its density: slots, NOT FIXED; `place` a DEFINITION (gww 3.1, 3.6).

### 3.6 The approved line as one instance of c5 (lines 715 to 907)

`approvedLine form Ext extScalar profile density C hC f h hh : Geometry 3` (line 803), with A := `ParticlePatterns.Space` (its seven constructors: electric, spin, colour, flavour, inertia, gravity, receiver), every Form an argument; `selectionsOnFile P …` (line 902) is the member with the seven selections on file. The carriers, scalars and values are those of the approved table (`carrier7`, `scalar7`, `values7`: an interval, a three-sphere, a marked circle, an interval, three circles; values 2 real, 1 complex, five times 1 real; scalars ℂ on K_S, ℝ on the six others). `form7 P` (line 891) gives the seven instances of Section 2.2 over every event, each a member of 𝔔, and `selectionsOnFile` puts them in. Only K_G's Form depends on the event, through F_G(x) = 1 + λ_G eᵀ𝒯(x)e > 0 (GP2: F_G > 0). `OnFile` (line 826) holds every constant and open choice on file as an argument: none is fixed. The external block, C, f and h stay arguments. *Correction C8 (CHECK 3.5):* narrower before, the frozen `approvedLine P C hC f h hh` fixed all seven selections through `form7 P`, colour's among them, which `space-colour` c6 still has "to state"; none of the seven is derived (all UNTRACED; SEL-01 "sufficient, not unique" for K_Q). Now every Form is an argument, and the selections on file are one member, on which QUAD holds as written (check K3). A `Fintype` instance for `ParticlePatterns.Space` is derived inside this file (`deriving instance`); no root file is changed. Check 6 (kept): for the seven, `Option A` is `Decay.Block` itself, by `rfl`.

### 3.7 What c5 lets be stated (the brief's two demands)

- **GEO-X-11's restriction**, ρ_a(P(T)) = s_a(τ_a(T)) (held by `particle-standing-waves` 3.1 (ii)), states with P(T) = (T, place): the whole's place at each moment T is `G.place (ν T) (z none T)`, the centre of the density read from its own history's external block (check K9, C4; before, the frozen check 7 took P as a free argument, tied to no history). τ_a : ℝ → ℝ, the whole's clock (C3); s_a and ρ_a valued in the states over K_a. Its rate form, Dρ_a(P)Ṗ = (dτ_a/dT)ṡ_a, needs the state in a normed space: 𝔔 supplies L²(K_a, μ_a; V_a) through `IsSpectral.memL2`.
- **X-g's set** Y_W = {R_W(T) : T ∈ D}, with R_W(T) = ((f(P(T)), h(P(T)), P(T), ψ(T)), (R_a(ρ_a(P(T))))_a) and P(T) = (T, place) (check K10, C4; before, the frozen check 8 with P free): the readings on M³ + M¹, the whole's profile among them, beside each internal reading. This is the photon specification's finding (`build_particle`'s export carries the whole's readings on M³ + M¹ beside the seven internal Forms; queue P1). The photon's seven empty cells: the zero state is admitted by every Form over every event (check K11).

Neither is frozen here: both belong to `particle-standing-waves` (c1 `WholeAcrossSpaces`, after c2 and gww c3).

---

## 4. c3 `WhereWhenWhat.Defs`

### 4.1 The definitions, in mathematics (DEFINITION)

On a history z = (z_i)_{i∈I}, z_i : F → W_i, over blocks I (`Ownership.History`), with Granularity's data g over a set of attributes A (its returns, readings and admission indexed by A itself: C5) and a domain test (D-SPACE or D-JOINT):
- **Whole(z)** :⟺ Complete(g, test, z): at every frame every value allowed, every registered cycle a whole turn, every reading admitted, and the turn test (`Decay.Complete`'s test, line 64 of `Decay.lean`, with the attributes any set A; on the seven, `Decay.Complete` itself: `decay_complete_iff`).
- **Parts(z; (z_k)_{k∈K})** :⟺ K finite and z_i(f) = Σ_k z_{k,i}(f) for every block i and frame f (PARTS-ADD).
- **Inside(z; z_k, z_l)** :⟺ k ≠ l ∧ Parts(z; (z_j)_j) ∧ Whole(z). No test on a share alone.
- **Between(y, y′)** :⟺ Whole(y) ∧ Whole(y′) ∧ apart(y, y′), apart the separation comparison `Decay.Boundary.apart`.

### 4.2 The definitions, in Lean (`FreezeGeoDefs.WhereWhenWhat`, lines 911 to 1026)

| Lean (line) | Arguments | Meaning |
|---|---|---|
| `GranularityOver W A Rd` (921) | blocks `W`, attributes `A`, reading types `Rd : A → Type` | `Decay.Granularity`'s data with `readings : State W → (a : A) → List (Rd a)`, `admitted : (a : A) → Rd a → Prop`, `localReturn : State W → A → ℂ` (C5) |
| `DSpaceOver u`, `TurnsOver g test x` (932, 934) | `u : A → ℂ` | D-SPACE over any A, `∀ a, u a = 1`; the turn test |
| `Whole g test z` (946) | `g : GranularityOver W A Rd`, `test : DomainTest`, `z : History W Fr` | `Decay.Complete`'s test over A |
| `Parts z zs` (953) | `[∀ i, AddCommMonoid (W i)]`, `K` finite, `zs : K → History W Fr` | `∀ i f, z i f = ∑ k, zs k i f` |
| `Inside g test z zs k l` (958) | as above, `k l : K` | `k ≠ l ∧ Parts z zs ∧ Whole g test z` |
| `Between g test b y y'` (964) | `b : Boundary W Fr` | `Whole g test y ∧ Whole g test y' ∧ b.apart y y'` |
| `ofDecay g e`, `toDecay g e` (970, 997) | `e : Space ≃ Fin 7`, any bijection | `Decay.Granularity` as general data, and back |
| `decay_complete_iff` (983) | `g`, `e`, `test`, `z` | `Decay.Complete g test z ↔ Whole (ofDecay g e) test z`, both directions |
| `decayEquiv e` (1012) | `e` | `Decay.Granularity W ≃ {g : GranularityOver W Space Reading // g.admitted = fun _ r => r.Admitted}` |

All are general in the block index I, the block values W and the frames Fr, and the c3 definitions in the attributes A. `Parts` asks only that block values add (`AddCommMonoid`); the vector spaces of the dimension table (real, and complex on K_S) are where they live.

### 4.3 What c3 leaves open (none closed by choice)

1. **apart** (`geometry-where-when-what` a2; X-21 NOT FIXED): an argument. The card says "`Between` after a2"; frozen here is the form 3.4 writes, with apart open; a2 fills the argument and changes nothing else.
2. **The domain test** (D-SPACE or D-JOINT; which is physical is not yet understood, EP-12): an argument.
3. **ONE-SUPPORT and FACTOR** (UNTRACED, GEO-X-11): hypotheses of WWW c1 and c2 (Section 5), not parts of c3.
4. **The finding of 3.4** (whether "the parts of a whole share its history in M3,1" is read for every whole or for the parts that do not pass alone): c3 chooses neither; A2 is with the author.

### 4.4 Agreement with `Decay`, and the general form (C5)

- **Check K5.** `Between` (over `ofDecay g e`) is the relation `Decay.Candidate` asks of two daughters, so `one_or_several` reads: one particle, or two or more, each pair between particles.
- **Check K4.** c3 states over c5's blocks for every finite set of attributes, the attributes themselves indexing the returns and the readings (typing).
- **What was narrower, exactly.** `Decay.Granularity` fixes seven return slots: `localReturn : State W → Fin 7 → ℂ` (`Decay.lean` line 54), with `DSpace (u : Fin 7 → ℂ)` (`DomainReadings.lean` line 20); its readings range over the seven-constructor `ParticlePatterns.Space` (`Decay.lean` line 53). The frozen `Whole` was `Decay.Complete` itself, so on c5's blocks `Option A` its turn test read those seven slots, not one per attribute of A: the frozen c3 stated over c5 for A = `Space` only (A2's seven; check 6). No Lean ties the `Fin 7` slots to the constructors of `Space`: `DomainReadings` orders the slots electric, colour, flavour, spin, inertia, gravitational coupling, charge coupling, while `Space` orders electric, spin, colour, flavour, inertia, gravity, receiver; only slot 0 (electric) agrees (CHECK 3.3). By the number test (G3) that structure is SPECIFIC at exactly these lines; the general form is `GranularityOver`; `Decay.Granularity` is its instance (`decay_complete_iff`); placing it in ROOT-L is the Lean writer's change (For the Lean writer). The bijection `e : Space ≃ Fin 7` is an argument, so no order of the slots is chosen here. `decay_complete_iff` is proved in both directions, so on the seven the corrected c3 says exactly what the frozen one says; `decayEquiv` shows the data in both directions: through any `e`, `Decay.Granularity` is exactly the general data at A = `Space` whose admission is `Reading`'s own. Over every other finite A only the general form states.

---

## 5. The WWW theorems of `GeneralBatch1.lean` over the definitions

**How it was checked.** Lines 492 to 591 of `docs\general-batch-1\codex_draft\GeneralBatch1.lean` (SHA-256 `17d9be02a1a964be9f950eaa49b4632aed50912e74e6bbab99b43b7be4fc8ac6`; the section WWW: `centre`, `share_centre_eq_whole_centre`, `two_bump_centre`, `independent_centres`, `overlap_factorizes`, `overlap_one_profile`, `real_overlap`) are copied unchanged into `FreezeGeoDefs.DraftCopy` (lines 62 to 167, between the markers at lines 64 and 165) and compiled there. `copy_check.py` compares the copy with the source: SAME (100 lines, identical line for line; `fix_freeze_geo_defs\copy_check.log`). Then checks K6 to K8, K12 and K13 apply the theorems to the corrected c2 and c5.

| What the theorem uses | What the corrected c2, c5, c3 give | Verdict |
|---|---|---|
| c1: E, a real Banach space with a measurable structure | `Place n` (every n) | AGREE |
| c1: ν, any measure on E | any; c5 defines none (C7) | AGREE |
| c1: ρ and the shares, densities on E at one moment | `G.density` read from each history's own external block (C4) | AGREE (K6; D1 closed by C4) |
| c1: K finite; c : K → ℝ≥0 (ONE-SUPPORT) | `Parts`' finite K; ONE-SUPPORT the hypothesis `hOne` on `G.density` | AGREE (c1 does not use PARTS-ADD: it holds for every family of shares proportional to the whole's density) |
| c2: X with a σ-finite ν | `Place n` with any σ-finite ν (C7) | AGREE |
| c2: Y with a σ-finite μ | `carrier a` with `(form a x₀).μ` (structure field `sigmaFinite`) | AGREE |
| c2: V an inner-product space over 𝕜 ∈ {ℝ, ℂ} | V_a over its own scalars 𝕜_a (C2) | AGREE at each space's own scalars on every space (K8); at the profile's scalars wherever V_a is an inner-product space over them (`hV`, K7): the one remaining mismatch is a complex profile on the six real V_a (D2) |
| c2: u, v ∈ Lp V 2 μ | the internal block holds functions | AGREE: the square integrability of the internal blocks stays a hypothesis, as the theorem has it; for a member of 𝔔 it is `IsSpectral.memL2` (D3) |
| c2: a, b ∈ Lp 𝕜 2 ν, profiles on M3,1 | `G.profile eA`, `G.profile eB`, the two wholes' own (C4), in L²(ν) as hypotheses (`MemLp`) | AGREE (K7: the M³ factor written with the profiles themselves, the L² classes replaced by `MemLp.coeFn_toLp`) |
| c2: the product measure ν × μ with μ the same over every x (FACTOR) | `MeasureSameEverywhere a`; the measure of D is the comparison's data, not c5's | AGREE (a hypothesis, named: `hFactor`) |

**WWW c1 (`share_centre_eq_whole_centre`) states, with no mismatch left** (check K6): for every Geometry, every history z over its blocks, every finite family of shares zs and every measure ν, with ONE-SUPPORT (`G.density (zs k none f) = c_k · G.density (z none f)`) and c1's own conditions on the density (measurable, nonnegative, finite positive total, finite first moment): `G.place ν (zs k none f) = G.place ν (z none f)` for every c_k > 0.

**WWW c2 (`overlap_factorizes`) states, with one exact mismatch left, which is a3's data** (checks K7, K8): for every Geometry and every space a whose values are an inner-product space over the profiles' scalars (`hV`), with the two wholes' own profiles `G.profile eA`, `G.profile eB` in L²(ν), internal waves u_A, u_B in L²(μ_a) and FACTOR's equalities, the overlap is (∫ conj(ψ_A)ψ_B dν)·∫⟨u_A, u_B⟩ dμ_a; and at each space's own scalars on every space (K8: K_S at ℂ with V = ℂ, the six others at ℝ).

**D1, closed by C4.** The frozen text named as a difference the whole's datum on M³ + M¹: c1's ρ and c2's profiles a, b on M3,1 are the external block's content, and the frozen c5 left the external block's values an argument, so neither a density nor a profile was held; check 1 then needed an outside datum `dens`. Now c5 holds `density` and `profile` as readings of the external block, and c1 and c2 state with the wholes' own (K6, K7). Given the profile ψ and the internal state's class u, FACTOR says the wave over D is ψ(x)u(y), and c2's hA is then the definition of that wave.

**D2, the one remaining mismatch, exactly: `hV`.** It holds for a real profile on every space (K12: each V_s is a real inner-product space) and for a complex profile on K_S (K13: V_S = ℂ). For a complex profile on the six real spaces the wave ψ(x)u(y) lies in V_a ⊗ ℂ, outside V_a. Whether the profile on M3,1 is real or complex is gww 3.5's data (a3), left open as `extScalar`; a definition must leave it open, and c5 does. It is the overlap's data (gww a3), not a definition's. On K_S, `real_overlap` gives the real overlap of the complex statement.

**D3. Functions and classes; hypotheses that stay hypotheses, as the theorem has them.** WWW c2 takes L² classes; c5's internal block holds the state as functions (φ_a, ∂_τφ_a). The square integrability of the profiles (`MemLp`) and of the internal blocks stays a hypothesis: the general Form has no `memL2`; for a member of 𝔔, `IsSpectral.memL2` supplies it, and c2's hA, hB are read on the class's representative. On every space on file the Form's measure is the same over every event (K_G's F_G enters its size, not its measure dθ/2π), so FACTOR's measure clause (`MeasureSameEverywhere`) holds for the seven as written. Which σ-finite ν is the physical volume is gww a3's (C7).

---

## 6. Premise table and law list

| Premise | Where | Label |
|---|---|---|
| GEO-X-4's schema (domain, metric g_a, measure, values, conditions) | c2 | DEFINITION (the page's); assistant-written, UNTRACED as physics |
| ACTION: each Form has an action S = ∫dτ_a ℒ(φ, ∂_τφ), local in the clock τ_a of the whole that carries it | c2 (`lagrangian`, a slot) | UNTRACED (GEO line 0.5); every Form on file and every SEL-01 alternative is written so; ℒ itself a slot |
| LIN-B: 𝓑 is linear (a subspace of profiles) | c2 (`admitted : Submodule 𝕜 (K → V)`) | DEFINITION, on file for every Form and every SEL-01 alternative (C10; not labelled in the frozen text) |
| QUAD: every Form's action quadratic, kinetic Re∫⟨φ̇, φ̇⟩dμ minus a nonnegative Hermitian 𝔮 | the class 𝔔 and the named predicate `Geometry.Quadratic`; no longer inside c2 (C1) | UNTRACED (GEO line 0.5, GEO-X-5; SEL-01's P3, "a sufficient dynamics choice") |
| Each Form on file | the seven instances, members of 𝔔 | UNTRACED, selected (P1 to P4, P6; A1 to A3, M1, k = 1 OPL-0379; CC-P01, CC-P02; F P1 to P3; IP1, IP2, IP4; GP2 to GP4; EQP2) |
| The energy expression from the action | `energy`, a slot (in 𝔔, `energy_eq`) | as each space document states it; the variation as physics IMPORT |
| The scalars: ℝ on six spaces, ℂ on K_S | `scalar7`, instance data of `approvedLine` | the approved dimension table (msg_1070); not a premise of c2 or c5 (C2) |
| A1, events | c5 | registry 1.0 |
| A2, attributes; one space per attribute | c5 | registry 1.1 to 1.7; GEO-X-2 (HINT, msg_966, Section 3.5; C9) |
| GEO-X-3 with GEO-P01; FIBRE-MODEL | c5 | UNTRACED |
| SA-4, the readings f and h, f valued in ℂ | c5 | DEFINITION; no sign, reality or value imposed on f (C6) |
| The external block, its profile ψ and density ρ | c5 (C4) | slots, NOT FIXED; `place` a DEFINITION (gww 3.1, 3.6) |
| κ = 1/C² at one event | c5 | DERIVED from (L) (GEO-T-3) |
| SA-7, f → 1 at infinite distance | `UnitAtInfinity` | DEFINITION (a choice of unit); a predicate only |
| A whole's internal clock on the platform clock, for a whole on a platform | `ClockOnPlatform`, per whole (C3) | to derive (a3); HINT msg_886, msg_888; a whole in motion a3's (f/γ: `moving_observer_reads`, DERIVED on file, review pending) |
| `Decay`'s types, with Granularity's data over any set of attributes; PARTS-ADD | c3 (`GranularityOver`, C5) | DEFINITION (ROOT-L, generalised here; the root change is the Lean writer's); DEFINITION |
| apart; the domain test | c3 arguments | X-21 NOT FIXED; EP-12 |
| ONE-SUPPORT; FACTOR | WWW c1, c2 hypotheses | UNTRACED (GEO-X-11) |

**Law list:** none taken as a premise. The one statement from established physics the definitions touch is the variation of an action as physics (IMPORT), and only through the energy expression each space document already states; no definition here uses δS = 0. The corrections C1 to C10 add no law (CHECK-FREEZE-GEO-DEFS Section 10). **Unreviewed laws and imports the definitions rest on:** that IMPORT, as labelled; nothing else. The comparison-side premises of general relativity named in Section 7 are IMPORTS on the comparison side; no definition rests on them.

---

## 7. Where these definitions meet established physics (bridge, then extension)

1. **Premise (general relativity, IMPORT, comparison side; RC-10): one metric for every observer, the clocks read off it.** Bridge: on every arrangement that does not change in time, the metric made of c5's f and h, ĝ = −C²f²dT² + h, carries the Riemann curvature by its definition (central result 14). Extension: c5 holds each observer's readings and no metric; the clocks, the amounts read and the rulers between any places come from the integral of f · dr (results 12, 13); the burden is on the premise. Decides: as `object-geometry` names it (HOR and SURF; clocked onsets at separated sites).
2. **Premise (quantum field theory and the standard model, IMPORT): one product of internal spaces with one symmetry group on a fibre over each event.** Bridge: c5 has an internal space over every event, and no internal value is a distance in M3,1. Extension: one structure per space, no product, no shared metric; the angle between two spaces is not yet defined (3.6). Decides: full-wave registrations on one identified preparation (GEO-X-9); none made.
3. **Premise (relativistic kinematics carried into an internal space, IMPORT; IIG line 646): a universal internal speed and a common internal metric.** Bridge: every internal mode obeys ω_j = d√λ_j/r, the table of a wave on an interval, a circle or a sphere. Extension: each Form has its own d and r, and only d/r is read (`form_symmetry`); v_a = C stays a hint under test (SPEED-C). Decides: an internal speed registered on the same rulers and clock as C (SPEED-3); none made.
4. **Premise (general relativity, IMPORT, comparison side): an observer on a platform has a real clock rate, so that none exists where F < 0** (general relativity's static observers exist only where the time–time component of its one metric keeps its sign). The frozen c5 carried it in through the real type of f (C6; CHECK Section 8, point 6). Bridge: wherever f is real, the corrected c5 holds the same readings as before. Extension: f is valued in ℂ, so c5 holds GEO line 0.9's reading f = ±i√(−F) where F < 0 (for an observer on a platform there, CB-6), and decides nothing about the reality, sign or value of f; the burden is on the premise. No observation that decides it is named on file.
5. **Premise (general relativity, IMPORT, comparison side): one clock rate per event.** Its one metric gives each event one time–time component, and every clock there is read off that one metric (RC-10; item 1): the step that merges the different values of the frames into one. The frozen c2 and c5 carried it in by type: a clock rate `clockRate : ℝ` in each Form, one Form per event, so every whole at an event ran at one internal rate (C3). One clock rate per event is general relativity's premise and must never be built into a definition (rule 8). On file the clock belongs to each whole: at one event a whole on a platform runs at f and a whole moving at 3C/5 at 4f/5 (DT-5; G-g; `moving_observer_reads`, review pending). Extension: c5 holds no internal clock; `ClockOnPlatform` names a3's target for a whole on a platform, and a whole in motion is a3's. No observation that decides it is named on file.

---

## 8. Gate report (G8) and checks

**Frozen after CHECK-FREEZE-GEO-DEFS's C1 to C10**, with the corrected file's hash (SHA-256 `5b0a0a059cfdeabd5a7f3eb979a3ca1e4b1b641fc3319ce419b95f79c2ff079f`, 1220 lines). N = 0, S = 0, W = 0, T = 0. Definitions: c2 with its slots, and the quadratic class `QuadraticForm` with `IsSpectral`, `ModesComplete`, `IsMember`; three general constructors, members of 𝔔; the seven instances, each by substitution; c5 with its derived definitions (`volumeSq`, `Block`, `place`) and named predicates (`UnitAtInfinity`, `Quadratic`, `ClockOnPlatform`, `FormSameEverywhere`, `MeasureSameEverywhere`); the approved line as one instance of c5 with every Form an argument, and `selectionsOnFile` its member with the selections on file; c3's four definitions over `GranularityOver`, with `DSpaceOver`, `TurnsOver`, `ofDecay` and `toDecay`. Checks: the check's K1 to K13 and the freeze's check 6, each an `example`, a typing check or a call of an on-file theorem, no new statement; one instance check, `decay_complete_iff` (both directions), and one equivalence of the data, `decayEquiv`, offered to the Lean writer with C5 (the member that meets the new general structure), neither in the minimum set. The copied WWW theorems are the drafted c1 and c2, recompiled, not new. Number test: n and A are general; the numbers inside the constructors are produced by the mathematics (√2, π, ½, 2π, ℓ(ℓ + 2)); 3, the seven and `Fin 7` appear only in `approvedLine`, `selectionsOnFile`, `ofDecay`, `toDecay` and `decayEquiv`, as instances (the allowed case of one time and three distance coordinates; A2's list as one instance of a general finite set). G3: the corrections remove specific choices (the seven slots, real scalars, real f, one clock rate per event) and add no number. G4: no special place; C6 and C7 remove what made the frozen definitions treat the places where F < 0 (det h < 0) differently from the rest. G6: no correction is weaker than the frozen text: each widens a class or adds a slot; `PlatformClocks` is replaced by the same statement per whole; `physVolume` is removed as a definition and every statement that used it now holds for every measure. Checks on the corrected text and Lean (`GR-Dec 3\project\tools\`, 01:37 PST): `check_words.py` on this text 3 in our own sentences, each the name of the eighth working instruction, read, and 4 Lean names, each the root's `Family.count`; on the Lean file 5: the names of the seventh and eighth working instructions (3) and `y.count` twice (the root's `Family.count`, check K5). `check_numbers.py` on this text APPROX 0, CHOICE 19 and VALUE 20, each read: labels (GEO line numbers, version numbers), terms on file named as such ("one object" of GEO-0, "one particle" of A11 and of `one_or_several`, "one internal metric" on file, "one named observer's clock", "one supplied external metric" of GEO-T-2 (b), the one-body listed case, "one place" of QVET_1), general relativity's premises named on the comparison side in Section 7 ("one metric"; "one clock rate per event", C3), the allowed case of three distance coordinates, and the on-file writings of m and k for K_F and K_S, each an argument or a label, none a premise of a definition; on the Lean statements APPROX 0, CHOICE 0, VALUE 0 (four hits of a first run were SEL-01's name for its candidate 7, which is linear in u̇, and are now written so, with SEL-01's words in quotation marks). `check_L.py` REGION 0, FORMULA 26 in this text and 7 in the Lean (square-integrable classes, the sizes of K_Q and K_F, the root's name), OTHER 0. Checks on the text as first frozen (00:46 PST): `check_words.py` 0 in our own sentences; `check_numbers.py` APPROX 0, CHOICE 11 and VALUE 13, each read: labels (GEO line numbers, version numbers), terms on file named as such ("one object" of GEO-0, "one particle" of A11, "one named observer's clock", "one supplied external metric" of GEO-T-2 (b), the one-body listed case, general relativity's "one metric" as the premise named in Section 7), the allowed case n = 3, and the on-file writings m = 1 (K_F's dξ_F/L_F) and k = 1 (S-g), each an argument or a label, none a premise of a definition. On the Lean file `check_words.py` reports only `Decay`'s own name `Family.count` (in check 4), a name of the root.

---

## 9. For Codex (pure mathematics; not general relativity; nothing against textbook physics)

1. `object-geometry` c3 `modal_energy_sum` on 𝔔 (`QuadraticForm`): its steps 1 and 2 are `ModesComplete.l2` (on φ̇) and `ModesComplete.energy` (on φ); with `IsSpectral` the rest is algebra, then the energy domain 𝓓 by continuity.
2. Once a2 states them: `IsSpectral` and `ModesComplete` for `intervalForm`, `circleForm` (both σ) and, given S1, `sphereForm`, in 𝔔's encoding, calling the on-file results of Section 2.3. For `sphereForm` over ℂ they follow `space-spin` S1; for the interval and the circle over ℝ nothing changes from the frozen text.
3. `object-geometry` c1 `modal_totals_kept` needs nothing of c2 (an index, b, b′, q, c).

## 10. For the controller

1. **c2 is the class of every action; the quadratic class is 𝔔** (Section 1.3 (8); C1): SEL-01's quartic action (candidate 6) and its comparison linear in u̇ (candidate 7, SEL-01's "a doubled first-order wave"), both NOT EXCLUDED there, are Forms of c2 outside 𝔔; c2 decides no selector. The SPEC cards carry the narrower choices and change at the alignment pass (CHECK-FREEZE-GEO-DEFS Section 11, For the controller 2, with the old and new words for `object-geometry` c2, c5, G-a, c3, c4, c6, gww c3 and `particle-standing-waves` c1); a2 (DERIVE-FORM) shows the seven members of 𝔔, not of c2 (ibid., 3).
2. **`Decay.Granularity`'s seven slots** (Section 4.4; C5): the general form `GranularityOver`, with `ofDecay`, `decay_complete_iff` and `decayEquiv`, is in `FreezeGeoDefs.lean` and compiles there. Placing it in ROOT-L, beside `Decay.lean`, is a change in the root, the Lean writer's (task L10 of `reviews\FIX-FREEZE-GEO-DEFS_HANDBACK.md`; CHECK-FREEZE-GEO-DEFS Section 11, For the Lean writer; holders `object-granularity` and `attr-standing-waves` C3).
3. **A letter in `particle-standing-waves` c2 `restriction_rate`:** it writes s_a : ℝ → V_a and ρ_a : E → V_a. Under c2, V_a is the value at a point and s_a(τ) is a profile, an element of L²(K_a, μ_a; V_a) over the scalars 𝕜_a. The card is general in normed spaces, so it applies with that space; only the letter changes (the alignment pass; CHECK-FREEZE-GEO-DEFS Section 11). Its c1 card's clock τ_a becomes "the clock τ_a of this whole (a3's target `ClockOnPlatform` on a platform)" (ibid.).
4. **`Between`** is frozen with apart an argument; gww's card says "after a2": a2 fills the argument (CHECK-FREEZE-GEO-DEFS Section 11; its `g` is retyped by C5).
5. **c4 and GEO-Q-1** write the interval's measure two ways (Section 2.2); `formQ` keeps GEO-Q-1's. The library row for c4's test "V = ℝ² gives `space-charge`'s A.5, A.6, A.10, A.12, A.43" reads with 𝖪 = α_Q L_Q.
6. **`approvedLine`** takes every Form, the external block, C, f and h as arguments (C8); `OnFile` fixes nothing, and `selectionsOnFile` shows that c5 holds the approved line with the selections on file and every constant open.

## 11. For the author

None. Every choice met here is decided on file or is a derivation task (a2, a3, a4; DERIVE-APART; the overlap's data, a3 of gww); A2 (a distance between the shares of one whole) is already with the author and nothing here waits on it. After the corrections, as CHECK-FREEZE-GEO-DEFS Section 11 says: QUAD stays the selections' premise (SEL-01's stop stands); real or complex profiles are a3's; the clock of a whole in motion is a3's; the type of the external block is the mathematics' to fix.

---

## 12. Files

- `FreezeGeoDefs.lean` (this folder): the corrected structures, the quadratic class, the constructors, the seven instances, the approved line and its member with the selections, c3 over the general Granularity data with `decay_complete_iff` and `decayEquiv`, the WWW copy, the checks K1 to K13 and check 6.
- `FREEZE-GEO-DEFS.md.before_fix`, `FreezeGeoDefs.lean.before_fix` (this folder): the text and the Lean as frozen before CHECK-FREEZE-GEO-DEFS (the Lean's SHA-256 `d5bb3787812bed504a62f5044b4c7275f4f60e1f41994480b9fe8bb615bfaf34`).
- `LEAN\patterns_codex2\fix_freeze_geo_defs\`: `FreezeGeoDefs.lean` (the same bytes as this folder's), `compile1.log`, `compile2.log` (the last: exit 0, the axioms lines only), `copy_check.py` (run: `python -I -B -X utf8 copy_check.py <GeneralBatch1.lean> FreezeGeoDefs.lean`) and `copy_check.log` (SAME).
- Unchanged: `LEAN\patterns_codex2\freeze_geo_defs\` (the frozen Lean, the same bytes as `FreezeGeoDefs.lean.before_fix`, with its logs) and `check_freeze_geo_defs\` (the check's corrected Lean and logs).
