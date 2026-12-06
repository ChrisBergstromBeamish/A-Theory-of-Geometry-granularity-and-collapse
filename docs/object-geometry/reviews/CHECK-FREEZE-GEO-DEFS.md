# CHECK-FREEZE-GEO-DEFS · the independent check of the frozen c2 `InternalForm`, c5 `Geometry` and `geometry-where-when-what` c3

**State:** DONE, Sunday 6 December 2026, written from 01:14 PST (by `date`). GR_PROMPT.md read; PROOF_GATE.md and PREMISE_RULE.md read whole; THEORY_COMMON sections 0 to 2 read. Template: T2 of `specs\THEORY_STEP_BRIEFS.md`, that is T1 of `specs\SERIES_STAGE_BRIEFS_2026-12-04.md` with its eight points in order, and the standing addition of 6 December (Section 9 here). I did not write the freeze. **Verdicts:** c2 AGREE AFTER CORRECTION; c5 AGREE AFTER CORRECTION; c3 `Whole` AGREE AFTER CORRECTION, `Parts`, `Inside`, `Between` AGREE (their `g` retyped by C5); two fields DO NOT AGREE (the clock slot of a Form over an event, and `PlatformClocks` as typed), with the computation. **11 corrections** (C1 to C11), none weakening. **Corrected Lean:** `LEAN\patterns_codex2\check_freeze_geo_defs\CheckFreezeGeoDefs.lean` (1075 lines, SHA-256 `c2693f7ce0b866ef215f20eda0d33a97a72e321dafa88417516071d199fc222b`), compiled with `lake -d LEAN\patterns env lean CheckFreezeGeoDefs.lean`: exit 0, no error, no warning; every declaration checked rests on `propext`, `Classical.choice`, `Quot.sound` only (`compile5.log`). The frozen file, copied unchanged to `FrozenCopy.lean` (same SHA-256 as the freeze states, `d5bb3787…faf34`), also compiles there (exit 0). **WWW c1** states over the corrected definitions with no outside datum; **WWW c2** states over them with one exact remaining mismatch (a complex profile on M³ times a wave on a real V_a), which is the overlap's data (gww a3), not a definition's. **Recomputation:** `recompute.py`, exact arithmetic, 156 checks PASS, 0 FAIL. No `lake build`; no root and no `Drafts\` written; the freezer's folder and files not touched.

**Read** (whole unless said): the brief; `FREEZE-GEO-DEFS.md`; `FreezeGeoDefs.lean`; `THEORY_STEP_BRIEFS.md`; the series T1; `PROOF_GATE.md`; `PREMISE_RULE.md`; `GR_PROMPT.md`; `THEORY_COMMON.md` sections 0 to 2; AX `ATTRIBUTES_BY_SPACE_v0.1.md`, `GEOMETRY_TERMS_EXPANDED_v0.1.md`, `AXIOM_STANDING_WAVES_v0.5.md` lines 40 to 104; `OBJECT_GEOMETRY_v0.1.md` lines 52, 56, 185 to 194, 357, rows Q-f, C-d, F-e, G-f; `SELECTORS_v0.1.md` lines 15, 18, 49, 91 to 96, 159 to 194, 206 to 224, 384 to 430; `object-geometry\SPEC.md` whole; `geometry-where-when-what\SPEC.md` lines 40 to 84; `particle-standing-waves\SPEC.md` lines 58 to 87; `space-colour\SPEC.md` c6; `objects-framework\SPEC.md` 3.4; `SERIES_ALIGN_4_QUEUE.md` P1; in Lean `Decay.lean` whole, `DomainReadings.lean` whole, `ParticlePatterns\Reconciliation.lean` lines 15 to 164, `GeneralBatch1.lean` lines 1 to 24 and 486 to 595; the author's archive for msg_886, msg_888, msg_966, msg_1056, msg_1057, msg_1067, msg_1086, msg_1198, msg_1223.

Words. A *structure field* is a slot of a Lean structure (the freeze's sense); an *argument* is an input of a Lean definition; *constants* are the numbers a Form still needs.

---

## 1. The premise audit (point 1, before any recomputation)

| Premise met in the definitions | The freeze's label | Verdict | Correction |
|---|---|---|---|
| GEO-X-4's schema | DEFINITION, UNTRACED as physics | AGREE | |
| QUAD, every Form's action quadratic | UNTRACED (GEO line 0.5, GEO-X-5) | The label is right, but the premise sits INSIDE c2's class, so c2 decides SEL-01's open selection by definition (Section 3.1) | C1 |
| REAL-V: every Form's values a real inner-product space | not labelled (the card's text) | A premise by type. The approved dimension table (msg_1070) gives K_S "1 complex" | C2 |
| CLOCK-PER-EVENT: one clock rate k_τ per Form per event | not labelled ("the slot") | A premise by type: it fixes one internal clock rate at each event for every whole there (Section 3.6) | C3 |
| EXT-OPEN: the external block's values an argument `Ext` of `Block` | named (D1) | Leaves the whole's density and profile on M³ outside c5 and c3 (Section 3.2) | C4 |
| SEVEN-SLOTS: `Decay.Granularity`'s `Fin 7` returns and `Space`-indexed readings | named (4.4) as a difference | A SPECIFIC structure under every `Whole` (Section 3.3) | C5 |
| REAL-f: f : Event n → ℝ | named in 3.4 (6), "not decided" | The type decides it: GEO line 0.9's value f = ±i√(−F) where F < 0 cannot be written (Section 3.6) | C6 |
| VOL-SQRT: `volumeFactor = Real.sqrt (det h)` | not labelled | Lean's `Real.sqrt` of a negative number is 0, so `physVolume` gives zero weight wherever det h < 0 (Section 3.6) | C7 |
| FORMS-FIXED in `approvedLine` | UNTRACED, selected | Labelled, but not arguments: the colour Form (c6, "to state") is fixed by the instance (Section 3.5) | C8 |
| One space per attribute, GEO-X-2 | quoted as the author's | The quotation is GEO-X-2's wording, not his typed words | C9 |
| LIN-B: 𝓑 a linear subspace (`Submodule`) | not labelled | AGREE: every 𝓑 on file and every SEL-01 alternative is linear; label it DEFINITION (on file) | C10 (text) |
| ZERO-MEAN on the periodic circle (`circleForm`, σ = +1) | the selections IP1, GP2 to GP4, EQP2 | AGREE: it is in a constructor, not in c2's class; c6's card states the same class | |
| 𝖪 > 0, d > 0, r > 0 | the card | AGREE | |
| A1, A2, GEO-X-3 with GEO-P01, FIBRE-MODEL, SA-4, GEO-T-3, SA-7 | as given | AGREE | |
| ONE-SUPPORT, FACTOR | UNTRACED, hypotheses of WWW c1, c2 | AGREE | |

**The law list.** "None taken as a premise" AGREES: the one IMPORT (the variation of an action as physics) is labelled and enters only through each space's stated energy; no definition uses δS = 0. **Silent imports looked for (the series T1, point 1):** one number for the amount of energy carried between observers: none. Zero divergence as a proof of conservation: none. General relativity's description of a region: ONE, the real type of f (C6), which carries in general relativity's premise that no observer can be on a platform where F < 0 (see Section 8, point 6). Straightest paths as a postulate: none. A delay in a change: none. A place singled out: C6 and C7 make the places where F < 0 (det h < 0) different from the rest; in the one-body listed case these are the places past F = 0, and there is no difference between inside and outside L (GEO.beyondL, `one_law_allows_inside`; Documents 10 and 11). An older document as a source: none (the 26-dimension Geometry and the first paper are not used).

## 2. The recomputation (point 2)

`recompute.py` (exact, sympy 1.14.0), 156 checks, 0 FAIL (`recompute.log`):
- **Interval:** √(2/m) sin((n+1)πy) is orthonormal for the measure m·dy on [0, 1] (n, n′ = 0 to 3); −e″ = ((n+1)π)² e; the weak relation 𝔮(e, ψ) = λ⟨e, ψ⟩ against a test profile with ψ(0) = ψ(1) = 0.
- **Circle, both returns:** √2 cos(k(θ−θ₀)), √2 sin(k(θ−θ₀)) orthonormal for dθ/2π, at every phase θ₀; −e″ = k²e; e(θ+2π) = σe(θ) with σ = −1 for k ∈ ℕ + ½ and +1 for k ∈ ℕ + 1; zero mean on the periodic circle.
- **Three-sphere:** the measure (sin η cos η/2π²) dη dα dβ has total 1; −Δ(√2 z̄₁) = 3·√2 z̄₁ and the same for z̄₂ in g = dη² + cos²η dα² + sin²η dβ² (ℓ(ℓ+2) = 3); both have norm 1 and are orthogonal; the character of z̄₁ is k = 1; 𝔮(√2 z̄₁) = 3; ℓ(ℓ+2) = 3, 15, 35 for h = 0, 1, 2.
- **The seven frequency tables:** speed·√λ/size gives nπv_Q/L_Q, Ω√(ℓ(ℓ+2)), ν_C|m|, nπv_F/L_F, nv_I/a_I, nv_G√F_G/a_G (so ω² = (nv_G/a_G)²F_G), nc_E/R_E.
- **`formQ`'s energy:** (v_Q/L_Q)²∫|φ_y|² L_Q dy = v_Q²∫|u_ξ|² dξ: GEO-Q-1's energy.
- **C1:** a quadratic potential scales by c², a quartic one by c⁴ (16 against 4 at c = 2); SEL-01's candidate 5 gives ω₂² − 4ω₁² = −3Ω₀² and is a member of the quadratic class with λ_n = (nπ)² + (L_QΩ₀/v_Q)² (SEL-01's L, v are K_Q's L_Q, v_Q).
- **C3:** γ(3C/5) = 5/4, so two wholes at one event, one on a platform and one moving at 3C/5, have internal clock rates f and 4f/5, which differ by f/5 for every f > 0.
- **C6, C7:** for F < 0, (i√(−F))² = F and i√(−F) is not real; the one-body rulers past F = 0 (h = diag(1/F, r², r²)) have det h < 0.
- **Point 8:** the sine modes with a profile not zero at the ends: 𝔮(sin πy, 1 + y) = 0 while π²⟨sin πy, 1 + y⟩ = 3π, so `eigen` fails for a family that is not a member.

Every number the freeze carries is exact and is reproduced; nothing is rounded.

## 3. The six questions of the brief

### 3.1 `InternalForm` is the class of QUADRATIC actions: a choice made by definition (C1)

**Nothing on file derives a quadratic action.**
- SEL-01, `SELECTORS_v0.1.md` line 94, P3: "UNTRACED, OPL-0146. This is the dynamical part of the selected Geometry." Line 224: "This is a sufficient dynamics choice." … "NOT ON FILE is a reason from observation fixing the absence of every other invariant term." Line 18: "a common rest term, a quartic term and a doubled first-order wave survive their tests." Line 167, candidate 6 (the quartic action): "NOT EXCLUDED by conservation or the signed readings." Line 180, candidate 7 (the two-polarization first-order wave): "NOT EXCLUDED by the signed tests."
- `OBJECT_GEOMETRY_v0.1.md`: rows Q-f, C-d, F-e, G-f each list "quadratic action (choices)", state "FIXED by selection", UNTRACED. Line 52 (GEO line 0.5) writes Form_a with the quadratic S_a for every space; GEO-X-5's "To define: the selector's output" stands for six spaces (row 20 of its fix table: on file for K_Q only, as SEL-01's "sufficient, not unique"; "for the other six spaces it is still to define").
- `AXIOM_STANDING_WAVES_v0.5.md`: the axiom is e^{2πiJ/s} = 1; "the proof from the Geometry" reaches ∮Θ = 2πJ_Q on the electric Form already selected; nothing in it fixes the form of an action.
- The Forms on file are the seven selections themselves (UNTRACED).

So the frozen c2, whose action is S = (𝖪/2)∫dτ[‖φ̇‖² − (d/r)²𝔮(φ,φ)] with 𝔮 bilinear (`IsSpectral.grad_add`, `grad_smul`), excludes two candidates SEL-01 left open: the quartic term is homogeneous of degree 4 (recomputed: 16 against 4 at c = 2), and the first-order Lagrangian (γ/2)ε(u, u̇) − (b/2)|u′|² has no kinetic term ‖φ̇‖². The freeze's own 1.3 (8) says "c2 decides no selector", but by its class it does. The card c2 in `object-geometry\SPEC.md` carries the same choice ("a closed nonnegative quadratic form 𝔮"), so the card changes too (For the controller, 2).

**The corrected definition** (mathematics; Lean in Section 6). An **internal Form** is 𝔉 = (𝕜, K, μ, V, 𝒜, ℒ, E, 𝒥): 𝕜 ∈ {ℝ, ℂ} the scalars; K a measurable space with a σ-finite measure μ; V a finite-dimensional inner-product space over 𝕜; 𝒜 a 𝕜-linear subspace of the functions K → V (the end or return conditions 𝓑); **ℒ(φ, φ̇) ∈ ℝ, the action's form: S = ∫dτ_a ℒ(φ, ∂_τφ), a slot**; E(φ, φ̇) ∈ ℝ, the energy of a datum as the space states it, a slot; 𝒥 an optional turn reading. **The quadratic class** 𝔔 (QUAD, UNTRACED) is the Forms that also carry 𝔮 Hermitian and nonnegative on 𝒜, modes (e_j, λ_j ≥ 0) and constants 𝖪, d, r > 0 with ℒ = (𝖪/2)[Re⟨φ̇, φ̇⟩ − (d/r)² Re 𝔮(φ, φ)] and E = (𝖪/2)[Re⟨φ̇, φ̇⟩ + (d/r)² Re 𝔮(φ, φ)]; membership adds `IsSpectral` and `ModesComplete` as frozen. Every Form on file is in 𝔔 (check K3); SEL-01's quartic and first-order candidates are Forms outside 𝔔 (checks K1, K2). c5 holds the general Form; QUAD for space a is the named predicate `Geometry.Quadratic a`. Every result that needs modes (`object-geometry` c3, c4, c6, G-b to G-f) states over 𝔔 and so rests on QUAD by name. The widened class still assumes an action local in the Form's own clock; every Form on file and every SEL-01 alternative is written so (label UNTRACED, GEO line 0.5).

### 3.2 The whole's density and profile on M³ + M¹ (C4)

**Finding.** The frozen c5 leaves the external block's values an argument (`Block Ext`), and c3 inherits `Decay`'s generic external block, so neither holds a whole's density or profile. Queue P1 ("the card's export ALSO carries the whole's readings on M3 + M1") and `particle-standing-waves` 3.1 (ii), (iv) ("ρ_a(P(T)) = s_a(τ_a(T)) … P(T) the whole's history on M³ + M¹"; "its place is its centre in one named observer's units; the history P(T) is that place") need them. In the freeze's checks 7 and 8, P is a free argument, not tied to any history: nothing makes P(T) the place of the whole whose internal blocks are restricted.

**The exact structure fields to add to c5** (Lean, verbatim from the corrected file):
```lean
  Ext : Type
  [instExt : AddCommMonoid Ext]
  extScalar : Type
  [instExtRC : RCLike extScalar]
  profile : Ext → Place n → extScalar
  density : Ext → Place n → ℝ
```
with `Block none := G.Ext` (no argument) and the derived definition `G.place ν e := centre ν (G.density e)` (gww 3.1, 3.6). Then P(T) = (T, G.place (ν T) (z none T)) is the whole's own place (checks K9, K10), WWW c1 needs no outside datum (K6), and WWW c2's profiles are the wholes' own (K7). Each is a slot: what the external block is (a wave and its rate, a wave alone, or coordinates as in `Decay`'s witnesses), whether the profile is real or complex (gww a3), and which density the centre uses (‖ψ‖², or the energy density of `momentum`'s centre of energy) are NOT FIXED on file, and the corrected c5 fixes none of them. The type and the readings belong to c5 (they are the M³ + M¹ term's, the same for every whole, as V_a and the turn reading are the internal terms'); the values belong to each history.

### 3.3 `Decay.Granularity`'s seven slots (C5; a library change for the Lean writer)

**Finding.** `Decay.lean` line 53 `readings : State W → (s : Space) → List (Reading s)` and line 54 `localReturn : State W → Fin 7 → ℂ`, with `DomainReadings.lean` line 20 `DSpace (u : Fin 7 → ℂ)`. So `Whole` reads seven returns and seven reading families whatever the attributes of the Geometry are: c3 states over c5 only for A = `Space`. Also, no Lean ties the `Fin 7` slots to the constructors of `Space`: `DomainReadings` orders the slots electric, colour, flavour, spin, inertia, gravitational coupling, charge coupling, while `Space` orders electric, spin, colour, flavour, inertia, gravity, receiver; only slot 0 (electric) agrees, and `electric_owner` uses only slot 0.

**What must change, and where.** Granularity's data indexed by the attributes themselves: `GranularityOver W A Rd` with `readings : State W → (a : A) → List (Rd a)`, `admitted : (a : A) → Rd a → Prop`, `localReturn : State W → A → ℂ`; D-SPACE over any index, `DSpaceOver u := ∀ a, u a = 1`; `Whole` as `Decay.Complete` over it. `Decay.Granularity` is an instance through any bijection `Space ≃ Fin 7` (`ofDecay`), and `decay_complete_iff : Decay.Complete g test z ↔ Whole (ofDecay g e) test z` is proved in the corrected file, both directions, so on the seven the corrected c3 says exactly what the frozen one says. **For the Lean writer (ROOT-L, `CollapseFromObservation`):** add `GranularityOver`, `DSpaceOver`, `TurnsOver` and the general `Complete` in a general file beside `Decay`, with `ofDecay` and `decay_complete_iff` as the member that meets them; keep `Decay.Granularity` and the `Fin 7` theorems (`electric_owner`, `joint_residue_free`, the witnesses) as instances, SPECIFIC by the number test as already listed. This is a change in a root, not mine to make; the corrected c3 in my copy shows that it compiles.

### 3.4 Real values V against complex profiles (C2)

**Is real V a choice?** On six spaces, no: the approved dimension table (msg_1070) gives them real values. On K_S, yes: the table gives "1 complex", while the frozen c2 types every V as a real inner-product space, so ℂ enters K_S only as a real plane. The values can still be written (ℂ is a real inner-product space), but the class cannot carry a complex structure: its 𝒜 is a real subspace, its modes and coordinates are real (on K_S every complex mode appears twice), and a statement in the scalars ℂ, such as WWW c2 at 𝕜 = ℂ, can be made only by naming the concrete Form `formS`, never over c5's spaces. **Correction:** the scalars are an argument of c2 (`𝕜` with `RCLike 𝕜`; ℝ on six spaces, ℂ on K_S), 𝒜 a 𝕜-subspace, 𝔮 Hermitian, the coordinates in 𝕜; c5 holds `scalar : A → Type`. Over ℝ every frozen statement is unchanged (conj and Re are the identity). The S³ constructor becomes a ℂ-Form, now general in its values (any finite-dimensional complex V), with its Hermitian 𝔮 proved conjugate-symmetric and of nonnegative real part.

**What stays open, exactly:** whether a whole's profile on M³ is real or complex (`extScalar`, gww a3). With a real profile, WWW c2 states on every space (each V_a is a real inner-product space: K12); with a complex profile, on K_S (K13), and on the six real spaces the product ψ(x)u(y) lies in V_a ⊗ ℂ, not in V_a. That is the one remaining mismatch (Section 7), and a definition must leave it open.

### 3.5 The constructors, and the Forms not yet derived (C8)

- **Every one of the seven comes from one of three constructors, by substitution, and no constructor names a space:** `intervalForm` (K_Q with V = ℝ², m = L_Q; K_F with V = ℝ, m = 1), `circleForm` (K_C with σ = −1; K_I, K_G, K_E with σ = +1; K_G at size a_G/√F_G), `sphereForm` (K_S). AGREE. The interval and the circle are general in V, the return, the phase, m and the constants; the sphere in k, the constants and the mode family, and after C2 in V. The periodic circle carries the zero-mean class (IP1, GP2 to GP4, EQP2 and c6's card); a circle with a constant mode is a member of c2's class but not of this constructor: no space on file needs it (noted, no correction).
- **Each Form an argument where it is not derived:** in c5, yes (`form` is a structure field). In `approvedLine`, no: `form7 P` fixes all seven selections, among them colour's, which `space-colour` c6 still has "to state" ("the exact data will be provided with the output of lean proof select_form_colour"). None of the seven is derived (all UNTRACED; SEL-01 "sufficient, not unique" for K_Q). **Correction C8:** `approvedLine` takes every Form as an argument, with the carriers, scalars and values of the approved tables; the selections on file are one member, `selectionsOnFile P …`, on which QUAD holds as written (K3).

### 3.6 Is everything left open truly left open? Is every physics premise labelled?

Four places where a type closes what the text calls open:
1. **The clock slot (C3). DOES NOT AGREE.** c2's `clockRate : ℝ` sits in each Form, and c5 gives one Form per event, so every whole at an event x has the same internal clock rate. On file the rate of a whole in motion is f/γ (DT-5; G-g; `moving_observer_reads`, GR_PROMPT §2). Computation: at one event, a whole on a platform and a whole moving at 3C/5 have rates f and 4f/5 (γ = 5/4), which differ by f/5 for every f > 0; one real number cannot equal both. The freeze's `PlatformClocks` (∀ a x, k_τ(𝔉_{a,x}) = f(x)) is the platform case only. **Correction:** no clock slot in a Form; the clock τ_a is the whole's (already among the fields of `particle-standing-waves` c1's card); a3's target for a whole on a platform is the named predicate `Geometry.ClockOnPlatform P τ := ∀ T, HasDerivAt τ (f(P T)) T`; a whole in motion stays a3's.
2. **f real (C6).** GEO line 0.9: "F < 0 ⇒ f = ±i√(−F)" (for an observer on a platform there, CB-6). The freeze names this value and calls it "not decided", but `clockRate : Event n → ℝ` cannot hold it. **Correction:** f valued in ℂ; nothing about its sign, reality or value is imposed.
3. **The physical volume (C7).** `volumeFactor = Real.sqrt (det h)` is 0 wherever det h < 0, so `physVolume` gives those places zero weight; the docstring calls it "the physical volume in the frame of the calculation", and the overlap's dV is gww 3.5's "DEFINITION to write there, a3". **Correction:** c5 defines no measure on M³; w² = det h is kept exactly (`volumeSq`); `place` and the checks take the measure ν as an argument (every WWW statement holds for every σ-finite ν).
4. **SEL-01 (C1), REAL-V (C2), the seven slots (C5), the fixed Forms (C8):** Sections 3.1, 3.4, 3.3, 3.5.

Everything else the freeze lists as open is open as an argument: every constant, the turn on five spaces, the basis inside each eigenspace, the admission G_a, X-m, A itself, n, the pairing between two spaces (no structure field), the signature beyond the still class, `apart`, the domain test. The ℝⁿ coordinate type is the HIDDEN CHOICE `object-geometry` 3.2 (viii) names, carried and named; AGREE.

## 4. Verdicts per definition and per field

**c2 `InternalForm`: AGREE AFTER CORRECTION** (C1, C2, C3).

| Frozen structure field or definition | Verdict | Corrected |
|---|---|---|
| `μ`, `sigmaFinite` | AGREE | kept |
| `admitted : Submodule ℝ (K → V)` | AGREE AFTER CORRECTION (C2) | `Submodule 𝕜 (K → V)` |
| `grad`, `grad_symm`, `grad_nonneg` | AGREE AFTER CORRECTION (C1, C2) | moved to `QuadraticForm`; 𝕜-valued, `grad_conj`, `0 ≤ Re 𝔮(φ, φ)` |
| `Mode`, `countable`, `mode`, `eig`, `eig_nonneg` | AGREE AFTER CORRECTION (C1) | moved to `QuadraticForm` |
| `coeff`, `speed`, `size` and positivity | AGREE AFTER CORRECTION (C1) | moved to `QuadraticForm` |
| `clockRate : ℝ` | **DOES NOT AGREE** (C3; f against 4f/5 at one event) | removed; τ_a is the whole's |
| `turn` | AGREE | kept |
| (new) `lagrangian`, `energy` | C1 | slots; `lagrangian_eq`, `energy_eq` in `QuadraticForm` |
| `pair`, `coord` | AGREE AFTER CORRECTION (C2) | 𝕜-valued |
| `omega` | AGREE | on `QuadraticForm` |
| `energy` (definition) | AGREE AFTER CORRECTION (C1) | a slot, pinned by `energy_eq` in 𝔔 |
| `IsSpectral`, `ModesComplete`, `IsMember` | AGREE AFTER CORRECTION (C1, C2) | on `QuadraticForm`, in 𝕜 (`grad_smul` with conj c; ‖x_j‖²); over ℝ identical |
| `intervalForm`, `circleForm` | AGREE | `QuadraticForm ℝ ℝ V`, no clock argument |
| `sphereForm` | AGREE AFTER CORRECTION (C2) | `QuadraticForm ℂ (ℝ×ℝ×ℝ) V`, V any finite-dimensional complex space |
| `formQ` … `formE`, `turnQ`, `turnS` | AGREE (numbers recomputed) | no clock argument |

**c5 `Geometry`: AGREE AFTER CORRECTION** (C2, C3, C4, C6, C7, C8).

| Frozen structure field or definition | Verdict | Corrected |
|---|---|---|
| `A`, `instFintype`, `instDecEq` | AGREE | kept |
| `carrier`, `instMeas` | AGREE | kept |
| `values`, `instNorm`, `instInner`, `instFinDim` | AGREE AFTER CORRECTION (C2) | over `scalar a` (new structure field `scalar`, `instRC`) |
| `form` | AGREE AFTER CORRECTION (C1, C3 through its type) | the general Form |
| (new) `Ext`, `instExt`, `extScalar`, `instExtRC`, `profile`, `density` | C4 | added |
| `C`, `C_pos` | AGREE | kept |
| `clockRate : Event n → ℝ` | AGREE AFTER CORRECTION (C6) | `Event n → ℂ` |
| `rulers`, `rulers_symm` | AGREE | kept |
| `volumeFactor`, `physVolume` | AGREE AFTER CORRECTION (C7) | `volumeSq` (w² = det h); no measure defined |
| `UnitAtInfinity` | AGREE | kept (limit 1 in ℂ) |
| `PlatformClocks` | **DOES NOT AGREE** as typed (C3; same computation) | `ClockOnPlatform P τ`, per whole |
| `FormSameEverywhere`, `MeasureSameEverywhere` | AGREE | kept |
| `Block Ext` | AGREE AFTER CORRECTION (C4) | `Block`, external block `G.Ext` |
| `blockAddCommMonoid` | AGREE | kept |
| (new) `Quadratic a`, `place` | C1, C4 | added |
| `approvedLine`, `OnFile`, `form7` | AGREE AFTER CORRECTION (C8) | Forms as arguments; `selectionsOnFile` the member |

**c3 `WhereWhenWhat`:** `Whole` AGREE AFTER CORRECTION (C5: over `GranularityOver W A Rd`, any set of attributes); `Parts` AGREE; `Inside` AGREE (g retyped); `Between` AGREE (g retyped; `apart` an argument, gww a2). **The freeze's checks 1 to 10:** AGREE as typing checks; checks 7 and 8 are superseded by K9 and K10 (P taken from the history, C4); check 10 is moot after C7. **The WWW copy:** AGREE (my `copy_check.py`: SAME, 100 lines, against `GeneralBatch1.lean` lines 492 to 591, SHA-256 `17d9be02…c8ac6`).

## 5. The corrections, as a list (id, place, old words, new words, why)

Places are in `docs\object-geometry\derive\FREEZE-GEO-DEFS.md` (F) and `FreezeGeoDefs.lean` (L). In each, the Lean is replaced by the corrected file (Section 6).

- **C1.** F 1.1, line 25. Old: "An **internal Form** is 𝔉 = (K, μ, V, 𝒜, 𝔮, (e_j, λ_j)_{j∈J}, 𝖪, d, r, k_τ, 𝒥), where:". New: "An **internal Form** is 𝔉 = (𝕜, K, μ, V, 𝒜, ℒ, E, 𝒥): the scalars, the carrier with its measure, the values, the admitted profiles, the action's form ℒ (S = ∫dτ_a ℒ(φ, ∂_τφ), a slot), the energy E of a datum (a slot) and the optional turn. **The quadratic class 𝔔** (QUAD, UNTRACED) adds 𝔮 Hermitian and nonnegative on 𝒜, the modes (e_j, λ_j) and 𝖪, d, r > 0, with ℒ = (𝖪/2)[Re⟨φ̇, φ̇⟩ − (d/r)² Re 𝔮(φ, φ)] and E = (𝖪/2)[Re⟨φ̇, φ̇⟩ + (d/r)² Re 𝔮(φ, φ)]; items 4 and 5 below are its data." F 1.3 (8), old: "c2 is the class of quadratic Forms: kinetic ∫‖φ̇‖² dμ, potential a nonnegative quadratic 𝔮 (GEO line 0.5; GEO-X-5)." New: "c2 is the class of every action ℒ(φ, φ̇); the quadratic class 𝔔 is the one every Form on file instantiates, and QUAD is the named predicate `Geometry.Quadratic`." In the same item, old: "A selector that returned a Form outside the class would need c2 widened; c2 decides no selector." New: "SEL-01's quartic action (candidate 6) and its first-order comparison (candidate 7), both NOT EXCLUDED there, are Forms of c2 outside 𝔔; c2 decides no selector." F 10 (1): the same correction. Why: nothing on file derives a quadratic action (Section 3.1); the frozen class closed SEL-01's open selection.
- **C2.** F 1.1, line 28. Old: "2. **V.** A finite-dimensional real inner-product space: the values at a point." New: "2. **𝕜, V.** 𝕜 ∈ {ℝ, ℂ}, the scalars (ℝ on six spaces, ℂ on K_S, by the approved table); V a finite-dimensional inner-product space over 𝕜: the values at a point." F 1.1 item 3: "A linear subspace" becomes "A 𝕜-linear subspace"; item 4: "𝔮 : 𝒜 × 𝒜 → ℝ, symmetric, bilinear" becomes "𝔮 : 𝒜 × 𝒜 → 𝕜, Hermitian, sesquilinear, Re 𝔮(φ, φ) ≥ 0". F 2.1: the S³ constructor's values become any finite-dimensional complex V. F 3.2 table row `values`: add the structure fields `scalar`, `instRC`. Why: Section 3.4.
- **C3.** F 1.1, line 36. Old: "7. **k_τ ∈ ℝ, the slot of the clock.** dτ_a/dT: the rate of the Form's own clock τ_a against the clock T of the observer whose readings are taken. Which observer's clock τ_a is: `object-geometry` a3 fills the slot." New: "7. **No clock in the Form.** The clock τ_a of a wave is the clock of the whole that carries it (τ_a, among the fields of `particle-standing-waves` c1's card): one event carries wholes in different motions, and on file their rates differ (f/γ, DT-5). a3's target for a whole on a platform is `Geometry.ClockOnPlatform`." F 3.3, old: "- `PlatformClocks` (line 438): ∀ a x, k_τ(𝔉_{a,x}) = f(x)." New: "- `ClockOnPlatform P τ`: ∀ T, dτ/dT = f(P(T)) for a whole on a platform along P; a3's target, named, not imposed; a whole in motion is a3's." Why: Section 3.6 (1).
- **C4.** F 3.1, after item 7, add: "8. **The external block:** a type Ext with a whole's profile ψ : Ext → (ℝⁿ → 𝕜_ext) and density ρ : Ext → (ℝⁿ → ℝ) on the places at one moment, each a slot (NOT FIXED); the place of a whole is the centre of its density for a measure of the calculation." F 3.3, old: "the external block with values `Ext` (an argument)". New: "the external block `G.Ext`, c5's own structure field". F 3.7: GEO-X-11 and X-g state with P(T) = (T, place). F 5, D1: closed by C4. Why: Section 3.2; queue P1.
- **C5.** F 4.1 and 4.2: `Whole` over `GranularityOver W A Rd` (any set of attributes, its own reading types and admission); F 4.4, old: "generalising it is a Lean change in a root, outside this freeze (For the controller, 2)." New: "the general form is `GranularityOver`; `Decay.Granularity` is its instance (`decay_complete_iff`); placing it in ROOT-L is the Lean writer's change (For the Lean writer)." Why: Section 3.3; proof gate G3.
- **C6.** F 3.1 item 6, old: "6. **f : M → ℝ,**". New: "6. **f : M → ℂ,**" and in F 3.4 (6), old: "is not representable, and is named here, not decided." New: "is representable (f valued in ℂ); c5 decides nothing about the reality, sign or value of f." Why: Section 3.6 (2).
- **C7.** F 3.3, old: "- `volumeFactor x = √det h(x)` (line 423): GEO-X-19's w. `physVolume t` (line 428) = w dⁿx at the moment t on A's clock: the physical volume in the frame of the calculation, proposed for the overlap's dV by `geometry-where-when-what` 3.5 (DEFINITION to write there, a3); σ-finite (check 10)." New: "- `volumeSq x = det h(x)`: GEO-X-19's w², exact. c5 defines no measure on M³: the overlap's dV is gww 3.5's DEFINITION to write (a3); where det h < 0, w is not real and no measure is on file." Why: Section 3.6 (3); G4.
- **C8.** F 3.6, old: "`approvedLine P C hC f h hh : Geometry 3`, with A := `ParticlePatterns.Space`". New: "`approvedLine form Ext extScalar profile density C hC f h hh : Geometry 3`, with A := `ParticlePatterns.Space`, every Form an argument; `selectionsOnFile P …` is the member with the seven selections on file". Why: Section 3.5.
- **C9.** F 3.5, old: "one space per attribute (GEO-X-2: "We assumed it does because the mathematics is much easier this way")". New: "one space per attribute (GEO-X-2; HINT, the author, msg_966, 1 December 2026: "…it's possible that each attribute does not have it's own internal space, but we made this assumption." and "the math is much easier to do it this way.")". Why: the quoted sentence is GEO-X-2's wording, not his typed words (archive, msg_966).
- **C10.** F 1.4 and F 6: add LIN-B, "𝓑 is linear (a subspace of profiles)", DEFINITION, on file for every Form and every SEL-01 alternative. Why: a premise inside c2 not labelled.
- **C11.** F state line and F 8: "Frozen" becomes "Frozen after CHECK-FREEZE-GEO-DEFS's C1 to C10", with the corrected file's hash; F 10 (2) to (4) point to Section 11 of this check. Each old text above occurs exactly once in its file (`old_text_check.py`, 16 of 16). Why: the check changes what is frozen.

## 6. The corrected Lean

The whole file: `LEAN\patterns_codex2\check_freeze_geo_defs\CheckFreezeGeoDefs.lean` (SHA-256 above). Its unchanged parts (the interval and circle measures and admissions, `hopf`, `sphereBox`, `sphereMeasure`, `turnQ`, `turnS`, the seven `formX` with their clock argument removed, `OnFile` without `clock`, the `carrier7`, `values7` families) are the frozen text. The corrected definitions, verbatim from the file except where a line is cut to its signature and marked by `...` or a comment (the full text is in the file):

```lean
structure InternalForm (𝕜 K V : Type) [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V]
    [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V] where
  μ : Measure K
  sigmaFinite : SigmaFinite μ
  admitted : Submodule 𝕜 (K → V)
  lagrangian : (K → V) → (K → V) → ℝ
  energy : (K → V) → (K → V) → ℝ
  turn : Option ((K → V) → (K → V) → ℝ)

-- in namespace InternalForm, (F : InternalForm 𝕜 K V):
def pair (φ ψ : K → V) : 𝕜 := ∫ y, inner 𝕜 (φ y) (ψ y) ∂F.μ

structure QuadraticForm (𝕜 K V : Type) [RCLike 𝕜] [MeasurableSpace K] [NormedAddCommGroup V]
    [InnerProductSpace 𝕜 V] [FiniteDimensional 𝕜 V] extends InternalForm 𝕜 K V where
  grad : (K → V) → (K → V) → 𝕜
  grad_conj : ∀ φ ψ, grad ψ φ = conj (grad φ ψ)
  grad_nonneg : ∀ φ ∈ admitted, 0 ≤ RCLike.re (grad φ φ)
  Mode : Type
  countable : Countable Mode
  mode : Mode → K → V
  eig : Mode → ℝ
  eig_nonneg : ∀ j, 0 ≤ eig j
  coeff : ℝ
  speed : ℝ
  size : ℝ
  coeff_pos : 0 < coeff
  speed_pos : 0 < speed
  size_pos : 0 < size
  lagrangian_eq : ∀ φ φdot, lagrangian φ φdot = coeff / 2 *
    (RCLike.re (∫ y, inner 𝕜 (φdot y) (φdot y) ∂μ) - (speed / size) ^ 2 * RCLike.re (grad φ φ))
  energy_eq : ∀ φ φdot, energy φ φdot = coeff / 2 *
    (RCLike.re (∫ y, inner 𝕜 (φdot y) (φdot y) ∂μ) + (speed / size) ^ 2 * RCLike.re (grad φ φ))

-- in namespace QuadraticForm, (Q : QuadraticForm 𝕜 K V):
def coord (j : Q.Mode) (φ : K → V) : 𝕜 := Q.pair (Q.mode j) φ
def omega (j : Q.Mode) : ℝ := Q.speed * Real.sqrt (Q.eig j) / Q.size
structure IsSpectral : Prop where
  memL2 : ∀ φ ∈ Q.admitted, MemLp φ 2 Q.μ
  grad_add : ∀ φ₁ ∈ Q.admitted, ∀ φ₂ ∈ Q.admitted, ∀ ψ ∈ Q.admitted,
    Q.grad (φ₁ + φ₂) ψ = Q.grad φ₁ ψ + Q.grad φ₂ ψ
  grad_smul : ∀ c : 𝕜, ∀ φ ∈ Q.admitted, ∀ ψ ∈ Q.admitted, Q.grad (c • φ) ψ = conj c * Q.grad φ ψ
  mode_mem : ∀ j, Q.mode j ∈ Q.admitted
  normed : ∀ j, Q.pair (Q.mode j) (Q.mode j) = 1
  orthogonal : ∀ i j, i ≠ j → Q.pair (Q.mode i) (Q.mode j) = 0
  eigen : ∀ j, ∀ ψ ∈ Q.admitted, Q.grad (Q.mode j) ψ = (Q.eig j : 𝕜) * Q.pair (Q.mode j) ψ
structure ModesComplete : Prop where
  l2 : ∀ φ ∈ Q.admitted, HasSum (fun j => ‖Q.coord j φ‖ ^ 2) (RCLike.re (Q.pair φ φ))
  energy : ∀ φ ∈ Q.admitted,
    HasSum (fun j => Q.eig j * ‖Q.coord j φ‖ ^ 2) (RCLike.re (Q.grad φ φ))
def IsMember : Prop := Q.IsSpectral ∧ Q.ModesComplete

-- the S³ constructor (C2): values any finite-dimensional complex V
def sphereAdmitted (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℂ V] (k : ℤ) :
    Submodule ℂ (ℝ × ℝ × ℝ → V)   -- Φ = G ∘ hopf, G C¹, G (e^{iξ} • z) = e^{−ikξ} • G z
def sphereDensity (Φ Ψ : ℝ × ℝ × ℝ → V) (p : ℝ × ℝ × ℝ) : ℂ :=
  inner ℂ (dEta Φ p) (dEta Ψ p) +
    (((Real.cos p.1 ^ 2)⁻¹ : ℝ) : ℂ) * inner ℂ (dAlpha Φ p) (dAlpha Ψ p) +
    (((Real.sin p.1 ^ 2)⁻¹ : ℝ) : ℂ) * inner ℂ (dBeta Φ p) (dBeta Ψ p)
def sphereGrad (Φ Ψ : ℝ × ℝ × ℝ → V) : ℂ := ∫ p, sphereDensity Φ Ψ p ∂sphereMeasure
def sphereForm ... : QuadraticForm ℂ (ℝ × ℝ × ℝ) V   -- grad_conj by `integral_conj`,
  -- `inner_conj_symm`; grad_nonneg by `integral_re` (or `integral_undef`) and `inner_self_nonneg`

structure Geometry (n : ℕ) where
  A : Type
  [instFintype : Fintype A]
  [instDecEq : DecidableEq A]
  carrier : A → Type
  [instMeas : ∀ a, MeasurableSpace (carrier a)]
  scalar : A → Type
  [instRC : ∀ a, RCLike (scalar a)]
  values : A → Type
  [instNorm : ∀ a, NormedAddCommGroup (values a)]
  [instInner : ∀ a, InnerProductSpace (scalar a) (values a)]
  [instFinDim : ∀ a, FiniteDimensional (scalar a) (values a)]
  form : (a : A) → Event n → InternalForm (scalar a) (carrier a) (values a)
  Ext : Type
  [instExt : AddCommMonoid Ext]
  extScalar : Type
  [instExtRC : RCLike extScalar]
  profile : Ext → Place n → extScalar
  density : Ext → Place n → ℝ
  C : ℝ
  C_pos : 0 < C
  clockRate : Event n → ℂ
  rulers : Event n → LinearMap.BilinForm ℝ (Place n)
  rulers_symm : ∀ x u w, rulers x u w = rulers x w u

-- in namespace Geometry, (G : Geometry n):
def volumeSq (x : Event n) : ℝ := (LinearMap.BilinForm.toMatrix' (G.rulers x)).det
def UnitAtInfinity : Prop :=
  ∀ t, Filter.Tendsto (fun p => G.clockRate (t, p)) (Bornology.cobounded (Place n)) (nhds 1)
def Quadratic (a : G.A) : Prop :=
  ∀ x, ∃ Q : QuadraticForm (G.scalar a) (G.carrier a) (G.values a), Q.toInternalForm = G.form a x
def ClockOnPlatform (P : ℝ → Event n) (τ : ℝ → ℂ) : Prop :=
  ∀ T, HasDerivAt τ (G.clockRate (P T)) T
def FormSameEverywhere (a : G.A) : Prop := ∀ x y, G.form a x = G.form a y
def MeasureSameEverywhere (a : G.A) : Prop := ∀ x y, (G.form a x).μ = (G.form a y).μ
def Block : Option G.A → Type
  | none => G.Ext
  | some a => (G.carrier a → G.values a) × (G.carrier a → G.values a)
def place (ν : MeasureTheory.Measure (Place n)) (e : G.Ext) : Place n := centre ν (G.density e)

def approvedLine (form : (s : Space) → Event 3 → InternalForm (scalar7 s) (carrier7 s) (values7 s))
    (Ext : Type) [AddCommMonoid Ext] (extScalar : Type) [RCLike extScalar]
    (profile : Ext → Place 3 → extScalar) (density : Ext → Place 3 → ℝ)
    (C : ℝ) (hC : 0 < C) (f : Event 3 → ℂ)
    (h : Event 3 → LinearMap.BilinForm ℝ (Place 3)) (hh : ∀ x u w, h x u w = h x w u) :
    Geometry 3   -- A := Space, scalar7 (ℂ on spin, ℝ on the six), carrier7, values7
def selectionsOnFile (P : OnFile) ... : Geometry 3 :=
  approvedLine (fun s x => (form7 P s x).toInternalForm) Ext extScalar profile density C hC f h hh

-- c3, namespace WhereWhenWhat:
structure GranularityOver (W : I → Type) (A : Type) (Rd : A → Type) where
  values : (i : I) → Set (W i)
  unitSize : I → ℝ
  positive : ∀ i, 0 < unitSize i
  cycles : (i : I) → W i → Set ℝ
  readings : State W → (a : A) → List (Rd a)
  admitted : (a : A) → Rd a → Prop
  localReturn : State W → A → ℂ
  jointReturn : State W → ℂ
def DSpaceOver {A : Type} (u : A → ℂ) : Prop := ∀ a, u a = 1
def TurnsOver (g : GranularityOver W A Rd) (test : DomainTest) (x : State W) : Prop :=
  match test with
  | .perSpace => DSpaceOver (g.localReturn x)
  | .joint => CollapseFromObservation.Domain.DJoint (g.jointReturn x)
def Whole (g : GranularityOver W A Rd) (test : DomainTest) (z : History W Fr) : Prop :=
  ∀ f, (∀ i, z i f ∈ g.values i ∧
      ∀ J ∈ g.cycles i (z i f), CollapseFromObservation.WholeTurn (g.unitSize i) J) ∧
    (∀ a, ∀ r ∈ g.readings (slice z f) a, g.admitted a r) ∧ TurnsOver g test (slice z f)
def Parts [∀ i, AddCommMonoid (W i)] {K : Type} [Fintype K] (z : History W Fr)
    (zs : K → History W Fr) : Prop := ∀ i f, z i f = ∑ k, zs k i f
def Inside ... (g : GranularityOver W A Rd) ... : Prop := k ≠ l ∧ Parts z zs ∧ Whole g test z
def Between (g : GranularityOver W A Rd) (test : DomainTest) (b : Boundary W Fr)
    (y y' : History W Fr) : Prop := Whole g test y ∧ Whole g test y' ∧ b.apart y y'
def ofDecay (g : Decay.Granularity W) (e : Space ≃ Fin 7) : GranularityOver W Space Reading
theorem decay_complete_iff (g : Decay.Granularity W) (e : Space ≃ Fin 7) (test : DomainTest)
    (z : History W Fr) : Decay.Complete g test z ↔ Whole (ofDecay g e) test z
```

In the file, `RCLike` takes its type as a semi-out-parameter, so the two `RCLike` instance structure fields of `Geometry` and the family `scalar7RC` are registered under `set_option synthInstance.checkSynthOrder false in` (a lint on instance order only; no axiom, no `sorry`).

**The checks in the file** (each an `example` except `decay_complete_iff`): K1 SEL-01's quartic action is a c2 Form; K2 its first-order comparison (values ℝ⁴) is a c2 Form; K3 the selections on file satisfy `Quadratic` on every space; K4 c3 states over c5 for every finite A; K5 `Between` is `Decay.Candidate`'s relation; K6 WWW c1; K7, K8 WWW c2; K9 GEO-X-11 with P from the history; K10 the reading map R_W with the readings on M³ + M¹; K11 the empty cell admitted; K12, K13 the scalars of Section 3.4.

## 7. WWW c1 and c2 over the corrected definitions

- **WWW c1 (`share_centre_eq_whole_centre`): states, no mismatch left.** K6: for every Geometry, every history z over its blocks, every finite family of shares zs and every measure ν, with ONE-SUPPORT (`G.density (zs k none f) = c_k · G.density (z none f)`) and c1's own conditions on the density (measurable, nonnegative, finite positive total, finite first moment): `G.place ν (zs k none f) = G.place ν (z none f)` for every c_k > 0. The frozen D1 (the outside datum `dens`) is closed by C4.
- **WWW c2 (`overlap_factorizes`): states; one exact mismatch left, which is a3's data.** K7: for every Geometry and every space a whose values are an inner-product space over the profiles' scalars (`hV`), with the two wholes' own profiles `G.profile eA`, `G.profile eB` in L²(ν), internal waves u_A, u_B in L²(μ_a) and FACTOR's equalities, the overlap is (∫ conj(ψ_A)ψ_B dν)·∫⟨u_A, u_B⟩ dμ_a, the M³ factor written with the profiles themselves (the L² classes replaced by `MemLp.coeFn_toLp`). K8: at each space's own scalars for every space. **The remaining mismatch, exactly:** `hV`. It holds for a real profile on every space (K12) and for a complex profile on K_S (K13); for a complex profile on the six real spaces the wave ψ(x)u(y) lies in V_a ⊗ ℂ, outside V_a. Whether the profile is real or complex is gww 3.5's data (a3), left open as `extScalar`. **Hypotheses that stay hypotheses, as the theorem has them:** square integrability of the profiles (`MemLp`) and of the internal blocks (the general Form has no `memL2`; only `QuadraticForm.IsSpectral` supplies it); FACTOR's measure clause (`MeasureSameEverywhere`, which the seven selections meet as written: μ does not depend on the event, K_G's F_G entering its size). Which σ-finite ν is the physical volume is gww a3's (C7).

## 8. Points 3 to 8 of the template

- **3. The instance requirement, line by line.** The seven Forms: each is one constructor with named substitutions, and the constructor's class is the general one (Section 3.5); no physics is proved inside a case. `approvedLine` with the selections is one member of c5 (C8). `Decay.Granularity` is one member of `GranularityOver` (`decay_complete_iff`, both directions). The freeze's checks 1 to 10 are typing checks or calls, no physics inside them. No case fails.
- **4. Strength.** The frozen c2 and c5 are NARROWER than the carriers allow at C1, C2, C3, C5, C6, C7, C8 (each a choice the files leave open); none is wider. The corrected definitions hold every carrier's class and the selections as members; nothing weaker results (G6).
- **5. The author's words.** Checked against the archive: msg_1056, msg_1057 ("This is good. I approve. Thanks!"), msg_1067 ("Yes, that's good."; the brief writes it with "that is", the freeze's quotation is exact), msg_1198 ("we can have only one time coordinate and three distance coordinates"), msg_1223, msg_886, msg_888, msg_1086 ("We need to "know how to make the decision". We don't need to make the decision."): exact. One not exact: GEO-X-2's sentence (C9).
- **6. The premise of general relativity.** The freeze's three blocks (one metric for every observer, RC-10; one product of internal spaces with one symmetry group; a universal internal speed) name the premise, bear the mathematics on it, and name the deciding observation or say none is made: AGREE. **One more premise of general relativity was inside the definitions:** that an observer on a platform has a real clock rate, so that none exists where F < 0 (IMPORT, comparison side: general relativity's static observers exist only where the time–time component of its one metric keeps its sign). The real type of f carried it in; with C6 the definition holds GEO line 0.9's reading there, and the burden is on that premise. No observation that decides it is named on file.
- **7. The pull, in both directions.** The freeze's "cannot" statements: "is not representable" (f; it rested on the type, C6), "c3 states over c5 … only once `Decay.Granularity` is indexed by the attributes" (it rested on a library structure, C5), "the quartic action is not [a member]" (it rested on the class, C1). Each rested on a choice inside the definitions, none on mathematics or an observation. No sentence of the author's is claimed as shown.
- **8. Both directions.** `decay_complete_iff` is proved both ways. The freeze's claim "not weaker than the card" for `IsMember` holds: from `IsSpectral` and `ModesComplete`, the map φ ↦ (x_j(φ)) carries the closure of 𝒜 onto ℓ², the closed form is Σλ_j|x_j|² on its domain, the finite mode sums lie in 𝒜 and are dense in it, and the eigen relation on the core extends to the domain by continuity in the form norm. The other direction: a family that is not a member is refused. The sine modes with profiles not zero at the ends (the free-end class, as in CHECK-DRAFT-GENERAL-BATCH-4's Neumann-with-sine example) fail `eigen` as written: 𝔮(sin πy, 1 + y) = 0 while π²⟨sin πy, 1 + y⟩ = 3π (`recompute.py`, item 9).

## 9. The document's unfounded objections, each with the place that answers it (standing addition)

The freeze has no list; written from its premise table and law list, with this check's corrections.
1. "c5 must hold one metric on M3,1, as general relativity does." Answered: F 3.1 ("no metric on M"), F 7 item 1; result 14 builds ĝ from f and h on the still class; GR_PROMPT §3.
2. "The internal spaces form one product with one symmetry group." Answered: F 3.1 "How '+' is met", F 7 item 2; the author's d4 (26 November 2026): "I disagree with your premise of combining internal spaces. We tried that and it didn't work."
3. "Two internal spaces are orthogonal." Answered: F 3.4 (4); `object-geometry` 3.6; msg_1086.
4. "Every internal wave moves at C." Answered: F 7 item 3; `form_symmetry`; SPEED-C a hint under test.
5. "The internal clock is the proper time along a worldline of one metric." Answered: C3 (the clock is the whole's; a3's target named, not imposed); G-g; msg_888.
6. "The energy of a Form follows from δS = 0 and Noether's theorem." Answered: F 1.4, F 6 (the variation is IMPORT; no definition uses δS = 0; the energy is each space's stated energy, a slot after C1).
7. "The quadratic action is the standard, lowest-order choice, so it is the Form." Answered: C1; SEL-01 lines 18, 167, 180, 224 (P3 a "sufficient dynamics choice"; quartic and first-order candidates NOT EXCLUDED).
8. "f is real and positive everywhere." Answered: F 3.4 (6) (no sign imposed); C6 (no reality imposed); GEO line 0.9.
9. "A particle has a point position, not a centre of a density." Answered: gww 3.1, 3.6; C4 (`place`); `particle-standing-waves` 3.1 (iv).
10. "There are exactly seven attributes." Answered: F 3.4 (1) (A any finite set; msg_1056: "there's a good chance that our seven attributes are not truly fundamental"); C5 extends it to c3.
11. "Curvature lives on the internal spaces too." Answered: F 2.2 (K_G only through F_G); msg_888 (HINT): "curvature is a function of m3,1 not m3,m1,<internal spaces>"; msg_1223.

## 10. Premise table, law list and gate report of this check

| Premise this check uses or adds | Label |
|---|---|
| ACTION: each Form has an action local in its own clock, S = ∫dτ_a ℒ(φ, ∂_τφ) | UNTRACED (GEO line 0.5); every Form on file and every SEL-01 alternative is written so; ℒ itself a slot |
| QUAD, as the named predicate `Geometry.Quadratic` | UNTRACED, as on file; no longer inside a definition |
| The scalars ℝ on six spaces, ℂ on K_S | the approved dimension table (msg_1070); instance data of `approvedLine`, not premises of c2 or c5 |
| The external block, its profile and density | slots, NOT FIXED; `place` a DEFINITION (gww 3.1, 3.6) |
| f/γ for a whole in motion (used only to show C3) | DERIVED on file (`moving_observer_reads`, review pending, GR_PROMPT §2) |
| GEO line 0.9 (F < 0 gives f = ±i√(−F)) | the object file's one-body listed case (GEO-T-6, CB-6), used only to show C6 |
| LIN-B | DEFINITION, on file |

**Law list:** none taken as a premise; no new law. **Unreviewed laws and imports the corrections rest on:** none; the freeze's one IMPORT (the variation as physics) stays where the freeze labels it. **Gate (G8) for this check:** no proof added to the library's minimum set (N = 0, S = 0, W = 0, T = 0). The check file holds one Lean theorem, `decay_complete_iff`, an instance check offered to the Lean writer with the change of Section 3.3 (the member that meets the new general structure, as T4 asks). G3: the corrections remove specific choices (seven slots, real scalars, real f) and add no number; 3, the seven and `Fin 7` appear only in `approvedLine`, `selectionsOnFile` and `ofDecay`, as instances. G4: no place singled out; C6 and C7 remove the two places where the frozen definitions treated F < 0 differently, and there is no difference between inside and outside L (GEO.beyondL, `one_law_allows_inside`; Documents 10 and 11). **Weaker than the freeze or a source: none.** Every correction widens a class or adds a slot; `PlatformClocks` is replaced by the same statement per whole; `physVolume` is removed as a definition and every statement that used it now holds for every measure.

## 11. For the controller, the Lean writer, Codex and the author

**For the controller.**
1. The freeze is not frozen as it stands: apply C1 to C11 (Section 5), or have the freezer apply them, then re-freeze with the corrected file's hash.
2. The SPEC cards carry the same choices and change at the alignment pass: `object-geometry` c2, old "a finite-dimensional real inner-product space V of values; the end or return conditions 𝓑 as the domain of a closed nonnegative quadratic form 𝔮 on L²(K, μ; V)", new: the general Form of C1 and C2 with the quadratic class 𝔔 named; old "a clock τ (its identification: c2 holds the slot, a3 fills it)", new: "no clock in the Form; τ_a is the whole's (`particle-standing-waves` c1)"; c5: add the external block with its profile and density, and f in ℂ; G-a's row: the general Form, with 𝔔 for the rows that need modes; c3 `modal_energy_sum`, c4 (ii′), c6 (iii′): their input is a `QuadraticForm` (QUAD by name); gww c3: `Whole` over any finite set of attributes; `particle-standing-waves` c1: "the clock τ_a (the slot of `object-geometry` c2, filled by its a3)" becomes "the clock τ_a of this whole (a3's target `ClockOnPlatform` on a platform)".
3. a2 (DERIVE-FORM) shows the seven members of 𝔔, not of c2.

**For the Lean writer** (ROOT-L `CollapseFromObservation`, your change, not this check's): add `GranularityOver`, `DSpaceOver`, `TurnsOver` and the general `Complete` (my `Whole`) in a general file beside `Decay.lean`, with `ofDecay` and `decay_complete_iff` (Section 3.3; the text compiles in my copy). Keep `Decay.Granularity` and its `Fin 7` theorems as instances. When c2, c5 and c3 are typed in the root, `RCLike` fields need `set_option synthInstance.checkSynthOrder false in` at their instance registration, as in my file.

**For Codex** (pure mathematics, after the re-freeze): `IsSpectral` and `ModesComplete` for `sphereForm` over ℂ follow `space-spin` S1; for the interval and the circle over ℝ nothing changes from the freeze's Section 9.

**For the author: none.** Nothing here is his to decide: QUAD stays the selections' premise (SEL-01's stop stands); real or complex profiles are a3's; the clock of a whole in motion is a3's; the type of the external block is the mathematics' to fix.

## 12. Files

All in `LEAN\patterns_codex2\check_freeze_geo_defs\`:
- `CheckFreezeGeoDefs.lean`: the corrected definitions, the WWW copy, `decay_complete_iff` and checks K1 to K13; `compile1.log` to `compile5.log` (the last: exit 0, the axioms lines only).
- `FrozenCopy.lean` (the freeze's bytes, SHA-256 `d5bb3787812bed504a62f5044b4c7275f4f60e1f41994480b9fe8bb615bfaf34`) and `frozen_compile.log` (exit 0).
- `recompute.py` (`python -I -B -X utf8 recompute.py`) and `recompute.log` (156 PASS, 0 FAIL).
- `copy_check.py` (`python -I -B -X utf8 copy_check.py <GeneralBatch1.lean> <file>`) and `copy_check.log` (SAME, for my file and for the frozen copy).
- `old_text_check.py` and `old_text_check.log` (each old text of Section 5 and of For the controller 2 found once: 16 of 16).

The report's own checks (`GR-Dec 3\project\tools\`): `check_words.py` 0 in our own sentences; `check_L.py` 2 REGION mentions, both beside the result that there is no difference between inside and outside L.
