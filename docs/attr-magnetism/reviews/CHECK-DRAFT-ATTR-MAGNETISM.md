**State, Sat 5 Dec 2026, 22:43 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read. Read: the wave file's COMMON and its section "Added 21:36 PST", THEORY_COMMON (whole), the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, T1's eight points (`SERIES_STAGE_BRIEFS_2026-12-04.md`), the model report `docs\quark-up\reviews\CHECK-DRAFT-QUARK-UP.md`, `docs\attr-magnetism\SPEC.md` (whole), the deriver's brief `codex_tasks\DRAFT_ATTR_MAGNETISM.md`, `codex\draft_attr_magnetism\MESSAGE.md` (whole: its task, the division, the Iron Man protocol, G.1/G.2, the physics rules, PREMISE_RULE, PROOF_GATE, PHYSICS_FRAMING and the SPEC as sent), the draft `AttrMagnetism.lean` (whole), `CODEX_REPLY.md` (its prose and output block; its code block compared by script), `reviews\SERIES-ALIGN-2.md` (state line and item 4), and in the Lean roots the definitions and statements named below (E2, `weightedCirculation`, `modalJ`, `density`, `EL_P6`, `waveEnergy`, `moving_observer_reads`, Mathlib's divergence theorem, curve integrals, `Representation.IsIrreducible`, `Sl2`); `AUDIT-6-D.md` and `AXIOMS_GR_FULL_TEXT_v0.2.md` at the lines naming gaps D-1 and D-2. About 0.5 MB. GR_PROMPT.md not reread: the five Codex cards use no clock rate, no conservation statement, no gravity and no causal boundary (the clock condition enters only through the SPEC's domain line, item D1). The draft contains no general relativity: M2, M3 (Claude's) and M6 (after a3) are stopped, as the deriver's brief says.
**Headline.** The draft compiles in my own copy: exit 0, 29 theorem declarations and 33 definitions; 26 theorems and all 33 definitions on `propext`, `Classical.choice`, `Quot.sound` only; three on `sorryAx` (`m1_spatial_stokes`, `vector_reading_is_spin_multiple`, and the doublet instance `twelve_real_coefficients_one_scale`, which inherits the second). The axiom lines are identical, line for line, to the reply's. **Verdicts on the 29 theorems: 22 AGREE (one of them is the doublet instance, which inherits a GAP), 5 AGREE AFTER CORRECTION, 2 GAP confirmed (both statements TRUE, each with a correction to its GAP comment), 0 DOES NOT AGREE.** **Both GAPs are true statements, and no statement known to be false is kept with a `sorry`.** **Two clauses of the SPEC's 3.3 are false as written** (the loop clause needs equal temporal integrals; the impulse clause needs a zero scalar gradient). The draft does not prove either false form: it keeps the general equality and states the SPEC's form under the needed condition, and its STOP on the loop clause is right. My Lean statements K1 and K2 prove the two false cases over whole classes; corrections S1 and S2 give the exact statements. **Nothing of the theory is weakened.** Next: the project manager.

# CHECK-DRAFT-ATTR-MAGNETISM: the independent check of Codex's draft of `attr-magnetism`

## 0. What was checked, and how

- **The draft:** `docs\attr-magnetism\codex_draft\AttrMagnetism.lean` (sha256 `00c5a909395eba7f…`, identical to `LEAN\patterns_codex\Drafts\AttrMagnetism.lean` and, by script, to the code block of `CODEX_REPLY.md`). Checked against `docs\attr-magnetism\SPEC.md`.
- **The SPEC as sent.** The SPEC inside `MESSAGE.md` equals `SPEC.md` line for line except three local paths that were blanked for sending. One-line note: no alignment pass changed `attr-magnetism` today: SERIES-ALIGN-2's state line lists it under "Not changed", there is no `SPEC.before_align2.md` in its folder, and the change queued for it (A9 out of list (b), `specs\SERIES_ALIGN_3_QUEUE.md` A4) has not been made. So the draft was checked against the text Codex received.
- **The wrong first line of the message** (it named `quark-up` and its point 2.6) **changed nothing in the draft.** All five cards the "For this document" section named are drafted. IP3 (inertia) is used where 3.3 needs it (`calibrated_momentum_rate`, `hIP3`). Neither the reply nor the docstrings mention quark-up's 2.6, gravity or inertia as excluded. The one quark-named import, `Quarks.Up.Electric`, holds the plane-valued electric wave energy and the additivity lemmas M5 needs; no other module defines them (searched `Patterns`, `Quarks\Core`). Item P1 below is about that.
- **Compiled:** a copy in `LEAN\patterns_codex2\check_attr_magnetism\`, with `lake env lean check_attr_magnetism/AttrMagnetism.lean` from `LEAN\patterns_codex2\`. That root has every imported module built, and their sources are identical (sha256) to those in `patterns` and `patterns_codex`, so `lake -d …\patterns` was not needed. 19 s, exit 0, output `run1_output.txt`. One Lean process of mine at a time; free memory 15.7 GB and 14.0 GB before the runs. No `lake build`; nothing written in `patterns`, `patterns_codex`, `gemini` or any `Drafts\` folder.
- **The checker's statements:** `AttrMagnetismCheck.lean` is the draft plus K1 to K3 and one `#print axioms` for every theorem and definition. Compiled the same way: exit 0. K1, K1w, K2, K3a, K3b and K3c are all on the three standard axioms, and the only `sorryAx` lines are the draft's three (`check_run3.txt`). The Lean names:
  - K1 = `K1_loop_iff_equal_temporal`
  - K1w = `K1_witness`
  - K2 = `K2_impulse_needs_zero_scalar_gradient`
  - K3a = `K3_inclusion_continuous`
  - K3b = `K3_pauli_covariant`
  - K3c = `K3_traceless_hermitian_expand`
- **Recomputation:** `recompute.py` (sympy, exact; mpmath at 40 digits for one quadrature): 16 checks, 0 FAIL (`recompute_output.txt`). The checks: M1's Euler–Lagrange identity, the triple product, the gauge clauses and the test, on general cubic Ω, a, χ with free coefficients; the n-dimensional form of the cross term; K1 and K2 in numbers; the M1 GAP statement on a curved patch with a nonlinear **a**, where boundary circulation and flux are both −79/60 exactly (this fixes its orientation and sign); M4 at n = 1, where covariance leaves one free real scale and the Pauli triple is covariant under a general SU(2) element; M5's profile formula on a random three-line wave with a five-term profile (difference 2.3 × 10⁻⁴¹, 40 digits); M7's identity and both sign witnesses; M8.

## 1. The premises audited first (T1 point 1)

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| P7: the charge comparison on paths, A = Ω dt − **a**·d**X** | `hP7` (M1), `hPhase` (`path_angle_loop`), `hB` (M8) | UNTRACED | right (SPEC 3.3: "P7 (UNTRACED, under test)") |
| The centre variation of an action read as a force (the Euler–Lagrange reading) | `hVariation` (`calibrated_momentum_rate`), `hEL` (`uniform_drive_impulse`), the physical reading of `gauge_kinetic_impulse` | IMPORT | right. **Half of the SPEC's line is missing:** "IMPORT under the standing words: a force is the offset of the density centre, and −J_Q∇Ω is the gradient of a pair energy". The draft names neither the standing word nor the pair-energy gradient (D1). No docstring calls a force energy released or stored. |
| IP3, **P** = γM_I**V**, M_I = E_*/C² | `hIP3` | UNTRACED | right. γ is any function of time, so the statement holds at every speed and uses no change of frame (MG-P3 does not enter). |
| q = κ_QJ_Q | `hq` | none ("the charge calibration") | DEFINITION (DEF Q-1, SPEC 3.2) (D2) |
| **E**, **B** as calibrated responses | the `let`s of `calibrated_momentum_rate` | none | DEFINITION (SPEC 3.1) (D2) |
| One time coordinate read over the whole laboratory | `SpaceTime := ℝ × V3` in every M1 statement | not named | SPEC 3.3's domain: "a laboratory over which the integral of f · dr between every two parts is zero (`same_clock_iff_fdr_integral_zero`); the general form carries the clock step (a2)". A hypothesis that carries physics, unnamed (D1). The draft's STOP "Clock transport … belong to a2" points there. |
| The spin construction's M1 (a turn lifts to the multiplet, OPL-0177), A1 to A4 | the physical reading of M4 | UNTRACED | right. "M1" collides with card M1 (D8). |
| Independent preparation of every pair of outcomes | `prepare` | the identification UNTRACED | right |
| The exports' split: no term joining spin and setting | `hSplit` (`uncoupled_spin_slope`) | UNTRACED | right (SPEC 3.5: "Exports with no spin-and-𝓔 cross term") |
| Electric P1 to P6 | M5's wave, energy and finite energy (`EL_P6`) | UNTRACED | right (`Quarks\Core\Premises.lean`) |
| P9, H = −ΛW(**S**/s₀)·**B** | `hP9` | UNTRACED (called "MG-P9" in one docstring, "P9" in another) | right; one name (D8) |
| A zero-mean profile | `h₀` | a named hypothesis | right (SPEC 3.6: "(zero-mean profile)") |
| μ = −dE/dB | `hSlope`, `hMoment` | "defines" | DEFINITION (SPEC 3.8: μ_h = −E′_h); right |
| MG-P11, the specimen's mean | `hSample` | UNTRACED | right |
| MG-P12 (exchange) | not used | — | right: M7's identity does not need it |
| MG-P3 (the change of frame) | not used (M2 stopped) | — | the SPEC's relabelling is audited in S3 |
| A3 (conservation) | not used by any card drafted | — | no use of A3.1 to A3.4 to name |

**Law list.** The centre variation of an action read as a force is an IMPORT. It is load bearing for every momentum reading in M1 (`calibrated_momentum_rate`, `uniform_drive_impulse`, the reading of `gauge_kinetic_impulse`), and it waits on F1's offset (`force-electrostatic-overlap` E-3). Its −J_Q∇Ω term is the gradient of a pair energy (IMPORT), and the draft does not name it (D1). P7 is UNTRACED and under test. IP3 is UNTRACED. The Euler–Lagrange form of the kinetic part, inside `hVariation`, is an IMPORT. Apart from the pair-energy gradient, I found no law that the draft does not name. No premise of general relativity is used. The first paper appears nowhere. The page (v2.6.0) is cited only to say where the chosen setting of `uniform_drive_impulse`, `path_angle_loop` and `uncoupled_spin_slope` comes from (§§9, 11); each of those settings is an explicit hypothesis of its statement, so the page carries nothing.

## 2. The STOP lines and the GAPs (checked against the sources)

| STOP | Right by our rules? | Names exactly what stops? Anything else stopped? |
|---|---|---|
| "Dropping the temporal difference solely from common endpoints would change P7." | **Yes.** The SPEC's loop clause "ΔΦ = −∮**a**·d**X** between two paths with the same ends" is false as written. With **a** = 0, for every Ω, every two paths with common ends and every Φ on P7, ΔΦ = −∮**a**·d**X** holds exactly when the two temporal integrals agree (**K1**). They differ in general: Ω(t, X) = X₀, x = 0 and y(t) = (t − t²)e₀ have the same ends, and the temporal integrals differ by 1/6 (**K1w**, exact). Proving the clause would mean dropping the Ω dt part of P7's one comparison. | Yes. The general equality keeps both terms (`path_angle_loop`, first clause), and the SPEC's form is stated under its two named conditions (second clause). The Stokes line goes on (`m1_spatial_stokes`). The wording could be sharper: "the SPEC's clause holds only where the two temporal integrals are equal (K1); the general difference keeps them" (D9). |
| "The moving source and its frame comparison require M2." | Yes: M2 is Claude's (the change of frame is Part I's ground). | Yes. |
| "Clock transport and the all-speed orbital extension belong to a2." | Yes: a2 is Claude's. | Yes. |
| "Converting the spin direction into a turn rate requires M3." | Yes: M3 is Claude's. Nothing in M4's card needs it; the line is a marker. | Yes. |
| "An axial impulse delivered to a rod requires M6 and the momentum check a3." | Yes: M6 waits for a3. | Yes. |

**GAP 1, `m1_spatial_stokes` (M1's loop clause, surface form). TRUE; correctly isolated; the comment needs widening (D3).**
- **Statement.** For every open U ⊆ ℝ³, every C¹ **a** on U, every finite integer-weighted list of C² square patches into U, and every two C¹ paths γ₁, γ₂ in U: if γ₁ − γ₂ equals the chain's boundary up to reversal, subdivision and increasing C¹ reparametrization, then ∫γ₁ **a**·d**X** − ∫γ₂ **a**·d**X** = Σ n_σ ∫₀¹∫₀¹ (∇×**a**)(σ)·(∂_uσ × ∂_vσ) dv du.
- **Why it is true.**
  - The line integral depends only on the curve on [0, 1]: the derivative can differ only at the two endpoints, a null set.
  - It vanishes on each of the three relations: interval additivity for subdivision, t ↦ 1 − t for reversal, and substitution for reparametrization.
  - On each patch, Green's theorem on the square applies to P = **a**(σ)·∂_uσ and Q = **a**(σ)·∂_vσ. Then ∂_uQ − ∂_vP = (∇×**a**)(σ)·(∂_uσ × ∂_vσ), because σ's mixed second derivatives are equal.
  - The draft's boundary (bottom + right − top − left) is counterclockwise, which matches the sign. My exact check on a curved patch gives −79/60 for both sides.
- **Is it exactly the missing theorem?** Yes, in a correct general form of the SPEC's "Stokes on a surface with that boundary". But "not found in the installed Mathlib" undersells what Mathlib has. The installed Mathlib has:
  - Green's theorem on a rectangle (`MeasureTheory.integral2_divergence_prod_of_hasFDerivAt_off_countable`, and the `Icc` forms);
  - curve integrals along paths (`curveIntegral`, `∫ᶜ`, with `curveIntegral_symm`, `curveIntegral_trans`, `curveIntegral_eq_intervalIntegral_deriv`);
  - the same identity for a closed 1-form on one C² square: `ContinuousMap.Homotopy.curveIntegral_add_curveIntegral_eq_of_hasFDerivWithinAt` (`Mathlib.MeasureTheory.Integral.CurveIntegral.Poincare`), the case ∇×**a** = 0.

  What it lacks is that identity with the flux term kept, for a 1-form that is not closed. Its private proof (`…_off_countable_real`) is the template.
- **Independence.** Nothing else in M1 depends on the GAP: only this declaration lists `sorryAx`, and `path_angle_loop` already carries the SPEC's line-integral form.
- **Pure mathematics, for Codex.**

**GAP 2, `vector_reading_is_spin_multiple` (M4). TRUE; the comment misses one prerequisite (D4).**
- **Where the `sorry` sits.** It is inside the proof, at `have ladder : HasSpinLadderData U M`. What remains open is that statement, from continuity, irreducibility, Hermiticity and covariance. It is true:
  - J (the generators) is itself a covariant triple in the draft's convention;
  - an irreducible SU(2) multiplet has simple weights −n/2, …, n/2;
  - the unnormalized J₊-ladder from the lowest weight vector makes `raise` = J₊, and [J₊,[J₊,M_z]] = −[J₊,M₊] = 0;
  - the bases on the other two axes are U-rotations of the z basis;
  - a half-turn about x reverses the weights and the readings: e(n − k) = −e(k).
- **Base cases.** At n = 0 the representation is trivial (SU(2) has no nontrivial homomorphism to U(1)), and covariance gives M = 0.
- **The hypotheses are met.** K3a and K3b: the defining representation is continuous, and the Pauli triple is covariant for every SU(2) element. Irreducibility of the defining representation is standard and is not proved here.
- **What the proof needs, which the GAP comment does not name.** Before anything else: t ↦ U(g_i(t)) must be differentiable. Otherwise `turnGenerator` is Lean's junk derivative 0, and the conclusion would claim M = 0. The axis turns form a one-parameter subgroup (g_i(t + s) = g_i(t)g_i(s)), so this is "a continuous one-parameter subgroup of U(n + 1) is t ↦ exp(tA)". I found no such theorem in the installed Mathlib (searched "one-parameter", "OneParameter"). It is provable with the standard integral argument: for small ε, B = ∫₀^ε U(s) ds is invertible, and U(t)B = ∫ₜ^{t+ε} U(s) ds is differentiable in t.
- **Then.**
  - Differentiating covariance and the homomorphism gives [J_i, J_j] = iε_ijkJ_k and [J_i, M_j] = iε_ijkM_k.
  - The axis turns generate SU(2) (Euler angles), so irreducibility passes to the J's.
  - Either the draft's ladder route (Mathlib's `IsSl2Triple`, `HasPrimitiveVectorWith`, `exists_nat`), or the shorter Schur route the SPEC's card names. In the Schur route, J² and J·M commute with every U(g), so by `Representation.IsIrreducible.finrank_intertwiningMap_self` (= 1 over ℂ), J² = λ·1 and J·M = c·1. The identity [J²,[J²,M_i]] = 2(J²M_i + M_iJ²) − 4(J·M)J_i then gives λM_i = cJ_i. λ ≠ 0 for n ≥ 1: J² = 0 forces every J_i = 0, and then U is trivial. c is real because J·M is Hermitian.
- **Pure mathematics, for Codex.**

**The doublet instance, `twelve_real_coefficients_one_scale`.** It is a correct substitution, n = 1, into the general statement, for every continuous irreducible two-dimensional U and every twelve real coefficients. It inherits GAP 2 and closes when GAP 2 closes. It needs no proof of its own (the gate's point 1). It is not false at any member: at n = 1 my recomputation leaves exactly one real scale.

## 3. Verdicts, one per declaration, with the class each is shown for

Gate column: G = a new general statement; H = a step inside a proof (gate point 7; not a separate proof); I = an instance; W = an instance fixed by a number (a worked example); T = a toy calculation.

| # | Declaration | SPEC | The class it is shown for, in words | Gate | Verdict |
|---|---|---|---|---|---|
| 1 | `m1DotMap_apply` | 3.3 | every two vectors of ℝ³ | H | AGREE |
| 2 | `m1_decompose` | 3.3 | every velocity | H | AGREE |
| 3 | `m1_gradient_velocity` | 3.3 | every J, Ω, **a**, event, velocity and axis | H | AGREE |
| 4 | `m1_gradient_position` | 3.3 | every J, every Ω and **a** differentiable at the event, every velocity and axis | H | AGREE |
| 5 | `path_comparison_centre_force` | 3.3, M1 | every J; every Ω and **a** differentiable at the path's event (the card asked for C² on an open set: this is stronger); every path differentiable at t; every speed | G | AGREE AFTER CORRECTION (D1) |
| 6 | `m1_gauge` | 3.3 | every J; Ω, **a** differentiable and χ C² at the event; every differentiable path | G | AGREE |
| 7 | `calibrated_momentum_rate` | 3.3 | every J; κ ≠ 0 with q = κJ; every E₀ and C; every function γ (every speed); Ω, **a**, path as in 5; on `hVariation` | G | AGREE AFTER CORRECTION (D2) |
| 8 | `uniform_drive_impulse` | 3.3 | every J and interval; every drive with Ω and **a** functions of time alone, differentiable there; every differentiable path; every P with `hEL` | G | AGREE. Its added hypothesis (zero scalar gradient) is **needed**: the SPEC's clause without it is false (K2, S1) |
| 9 | `gauge_kinetic_impulse` | 3.3 | every interval; Ω, **a**, χ and path as in 6 at every time of it | G | AGREE |
| 10 | `path_angle_loop` | 3.3 | every Ω, **a** and two paths over [0, 1] (a time normalization) with common ends and integrable pullbacks; second clause: every static **a** and equal temporal integrals | G | AGREE (the SPEC's clause corrected: S2) |
| 11 | `m1_spatial_stokes` | 3.3, M1 | as stated in section 2 | G | **GAP, confirmed TRUE**; AGREE AFTER CORRECTION of its comment (D3) |
| 12 | `axisTurnMatrix_mem` | 3.5 | every axis and angle | H | AGREE |
| 13 | `vector_reading_is_spin_multiple` | 3.5, M4 | every n; every continuous unitary representation of SU(2) on ℂⁿ⁺¹ that is irreducible as a complex representation; every covariant Hermitian triple | G | **GAP, confirmed TRUE**; AGREE AFTER CORRECTION of its comment (D4) |
| 14 | `coordinatesHermitian` | 3.5 | every four real numbers | H | AGREE |
| 15 | `independently_preparable_joint_readings` | 3.5, M4 | every finite-dimensional complex inner-product space; every two Hermitian readings with injective value labels on any finite outcome sets; a joint state for every pair. Bound: product of outcome numbers ≤ dimension | G (widens the SPEC's "four") | AGREE |
| 16 | `uncoupled_spin_slope` | 3.5 | every set of branches, every common setting dependence, every pair, every setting | G (the zero enters with `hSplit`) | AGREE |
| 17 to 20 | `samplerPolynomial_coeff`, `profileSampler_expand`, `profileSampler_fourier`, `finiteProfile_mean` | 3.6 | every L > 0, v > 0, every finite set of positive modes, all amplitudes; every integrable profile, every finite cosine profile | H | AGREE |
| 21 | `sampled_readout_general` | 3.6, M5 | every L > 0, v > 0, every finite set of positive lines, all amplitudes, every α. Every interval-integrable profile (wider than the SPEC's "bounded"). Reflection and linear wave: every place and clock reading. Onto: for every α > 0, every two distinct positive lines k, j and every real r, a neutral finite-energy wave with W̄_{2k} = r (wider than the SPEC's W̄₂). Calls E2; never restates it | G | AGREE |
| 22 | `susceptibility_identity` | 3.8, M7 | every finite set of preparations with C² energies and C¹ populations, every volume, every B | G | AGREE (its normalization hypothesis is unused: D10) |
| 23 | `curl_has_no_source` | 3.9, M8 | every **a** that is C² at the event (time-dependent allowed), every constant scale, every event | G | AGREE |
| 24 | `scalar_comparison_force` | M1 test | **a** = 0; every J, Ω and path | I | AGREE |
| 25 | `twelve_real_coefficients_one_scale` | M4 test | n = 1 | W | AGREE as an instance; **GAP inherited** |
| 26 | `two_independent_binary_readings_need_four` | 3.5 | two outcomes each | W | AGREE |
| 27 | `sampled_readout_two_line` | M5 test | L = π, v = 1, α = 2/π, lines {1, 2}, the stored two-line wave: W₀ = 0, W₂ = −½, W₄ = +½ | T | AGREE AFTER CORRECTION (D5) |
| 28 | `sampled_pair_moments` | 3.6 | every index set of preparations, every finite zero-mean profile, every Λ and B, every pair i, j with μ_j ≠ 0 | G (labelled "Instance") | AGREE AFTER CORRECTION (D6) |
| 29 | `susceptibility_signs` | 3.8, M7 | every finite set of fixed populations summing to 1, every volume > 0, every curvature c > 0, every B: each sign occurs | G (a class witness; labelled "Instance") | AGREE AFTER CORRECTION (D6) |

**The reply's claims.**

| Claim | Verdict |
|---|---|
| "Of 29 theorem declarations, 26 are proved without `sorryAx`. Two have marked gaps, and the doublet instance inherits one of them." | AGREE (my compile) |
| "M5, M7 and M8 are proved in full." | AGREE |
| "M1's open step is the surface form of Stokes." / "The required Stokes theorem was not found in the installed Mathlib." | AGREE AFTER CORRECTION (D3): Mathlib has the closed-form case and Green on a rectangle; it lacks the flux form |
| "M4's open step is constructing the spin weight bases and differentiating covariance in those bases." | AGREE AFTER CORRECTION (D4): first, the differentiability of U along the axis turns |
| "The four-state dimension bound is proved independently." | AGREE |
| "Five general cards have six applications below. The only numerical toy is the requested two-line M5 test." | AGREE AFTER CORRECTION (D7): the G8 tally |
| The STOP paragraph | AGREE |
| Notes M1, M4, M5, M7, M8 | AGREE; M1's note also needs "where the two temporal integrals are equal", which it says ("§9's equal temporal integrals") |

## 4. Empty derivations, and whether each class has a member

**Results put in by a hypothesis or a definition.** Each is labelled correctly except where a correction is named.
- `uncoupled_spin_slope`: the zero enters with `hSplit`. E1 differentiates a constant.
- `calibrated_momentum_rate`: the momentum statement enters with `hVariation` (IMPORT). The rest is M1's identity and q = κJ (D2).
- `uniform_drive_impulse`: `hEL` (IMPORT) and the fundamental theorem of calculus.
- `gauge_kinetic_impulse`: `m1_gauge`'s second clause, integrated.
- `path_angle_loop`: linearity of the integral. The second clause enters with its two conditions.
- `sampled_pair_moments`: `hP9` is linear in B, so μ = −ΛW/2 by definition. The content is M5's formula.
- `susceptibility_signs`: fixed populations make the redistribution term zero; the content is the change-of-state term's sign.
- `vector_reading_is_spin_multiple`: after the GAP, a second-difference argument. All the representation theory is in the GAP.

**Does each class have a member?**
- M1: any differentiable Ω, **a** and path. `hVariation` and `hEL` are met by uniform motion with Ω = **a** = 0.
- `m1_spatial_stokes`: met. My one-patch example, with γ₁ and γ₂ the two halves of the boundary.
- M4: continuity and covariance are met by the defining representation with the Pauli triple (K3a, K3b). Irreducibility of the defining representation is standard (not proved here).
- `independently_preparable_joint_readings`: σ_z ⊗ 1 and 1 ⊗ σ_z on ℂ⁴.
- M5, M7, M8: no physical hypothesis can fail to be met (`h₀`: any profile with w₀ = 0).

## 5. The proof gate (G1 to G10)

- **G1:** every theorem names its SPEC point. Passes.
- **G2:**
  - E1 and E2 are called, not restated.
  - `spatialLine` duplicates Mathlib's `curveIntegral`; the closed-form homotopy theorem exists (D3). Optional: restate GAP 1 with `curveIntegral`.
  - No project Lean on file proves M4 or M8: catalog searches "a vector reading on an irreducible spin multiplet is a multiple of the spin generator", "continuous representation of SU(2) differentiable along one parameter subgroup generators", "Stokes theorem loop integral equals flux of curl through a surface with that boundary", "uniform drive impulse equals minus J times change of a". Nearest: MSG:660, OBJ:GEOMETRY:GEO-S-5, `AttrStandingWaves.spin_generator` (the doublet's generator only, not a vector-reading result), MSG:646, MSG:609. None closes a GAP.
- **G3 (general; the number test):**
  - `Fin 3`, the cross product and the curl use three distance coordinates. msg_1198 item 5 allows that, and msg_1196 item 4 asks for a sketch in any number of dimensions. The sketch: the cross term is the contraction Σ_j V_j(∂_i a_j − ∂_j a_i), checked in `recompute.py`, and M8 becomes the vanishing exterior derivative of that antisymmetric form (D1, D11).
  - [0, 1] in `path_angle_loop` and `spatialLine` is a normalization of the time interval and of a curve's parameter.
  - The 2 of SU(2) is the spin construction's group, not a chosen case.
  - ½ and 2 in M5 are produced by the mathematics.
  - Instances fixed by a number: n = 1 (W), 2 × 2 (W), the two-line toy (T).
  - No approximation anywhere.
- **G4:** "L" in M5 is the length of the electric value interval [0, L], not a place of M3,1. Audited: no region of space or time is singled out.
- **G5:** no objection is answered.
- **G6:** nothing is weaker than its card.
  - Stronger: the pointwise smoothness of M1 and M8; every γ in `calibrated_momentum_rate`; every integrable profile and every W̄_{2k} in M5; the general outcome-number bound in M4.
  - Hypotheses added: the zero scalar gradient (`uniform_drive_impulse`) and the equal temporal integrals with a static **a** (`path_angle_loop`'s second clause). Both are needed; the SPEC's clauses without them are false (K1, K2).
- **G7:** every general statement carries a SPEC line.
- **G8:** the draft's line, "Five general cards have six applications", does not give the gate's tally. Mine:
  - N = 15 new general statements (13 proved, 2 GAP);
  - 10 steps inside proofs;
  - 4 instances: 1 by substitution without a number (**a** = 0), W = 2 (n = 1; two two-valued readings), T = 1 (the two-line wave);
  - S = 0.

  The SPEC's line ("N = 8 … W = 0, T = 0") differs: its own cards ask for a toy test in M5 (and in M3, and a numerical one in M6) and for an n = 1 test in M4 (S4). Each W and T waits for the author's yes by name. The SPEC already lists the two-line neutral wave among the items that stay out until he says yes by name ("Listed, no question" (2)).
- **G9, G10:** no physics proof is written; this check carries G1 to G9.

## 6. Strength, reframing, rule 8, rule 14, words, precision

- **Nothing weakened.** Each statement was compared with its SPEC line and card. No UNTRACED premise is relabelled. No result is moved behind a condition it does not need. The two added conditions are needed (K1, K2). Two hypotheses that carry physics are unnamed: the laboratory's one clock (D1) and the pair-energy gradient inside the force reading (D1). Two definitions are unlabelled: q = κJ and **E**, **B** (D2).
- **Reframing or refuting:** none. The draft concludes nothing against a statement of the theory. Its zero results (the spin-linked slope, ∇·**B**) list their premises, and none rests on general relativity. Where the SPEC's sentence is false (3.3, two clauses), the draft keeps the general statement and names the condition. It does not prove the false form, and it does not drop it silently.
- **Rule 8:** the draft touches no premise of general relativity. The one the SPEC touches (the comparison of clocks between observers in relative motion) is M2's, which is stopped.
- **Rule 14:** the reply and the docstrings carry no block on established physics (it is Claude's, a7) and none of "wrong", "refutes", "contradicts", "disproves", "fails".
- **Words:**
  - "differentiability of the fields" (line 98): our sentences say there are no fields as things (D8).
  - "Geometric changes of parameter" (line 283): a curve's parametrization; "reparametrizations" avoids the word (D8).
  - "counts" (line 473) is the number of outcomes; allowed.
  - No "mass", "rule", "process", "pull", "at rest", "horizon", "light cone".
- **Full precision:** no measured value enters, and every number is exact (½, 1/6, 2/π, π).
- **The author's words:** the draft quotes none. Its five quoted SPEC lines are exact.

## 7. Corrections to the draft (place, old words, new words, why)

- **D1.** Lines 96 to 98 (`path_comparison_centre_force`), and the header's lines 19 to 21.
  - Old: "P7 (UNTRACED) supplies the interaction. Interpreting the centre variation as force is the Euler–Lagrange IMPORT. DERIVED on hΩ, ha and hx. The identity holds at every point of every open domain of the stated smoothness, using only differentiability of the fields and path there."
  - New: "P7 (UNTRACED) supplies the interaction. DERIVED on hΩ, ha and hx: the identity holds at every event where Ω and a are differentiable and the path is differentiable. Reading this Euler–Lagrange term as a force is IMPORT under the standing words: a force is the offset of the centre of the collapse's density (F1, COL-24); its term −J∇Ω is the gradient of a pair energy (IMPORT) until F1's offset gives it. One time coordinate is read over the whole laboratory: the SPEC's domain, a laboratory over which the integral of f · dr between every two parts is zero (`same_clock_iff_fdr_integral_zero`); the form with the clock step is a2. Three distance coordinates (allowed, msg_1198); in n distance coordinates the term V × (∇ × a) is Σ_j V_j(∂_i a_j − ∂_j a_i)."
  - Why: THEORY_COMMON 5 (a gradient of a pair energy is an IMPORT); SPEC 3.3 (the IMPORT line and the domain); a hypothesis that carries physics, unnamed; msg_1196 item 4.
- **D2.** Lines 177 to 180 (`calibrated_momentum_rate`).
  - Old: "The charge calibration `hq` and the definitions of E and B use the nonzero unit `hκ`."
  - New: "`hq` is DEFINITION (DEF Q-1, q = κ_Q J_Q); E and B are DEFINITION (SPEC 3.1: calibrated responses), with the nonzero unit `hκ`. γ is any function of time: the statement holds at every speed and uses no change of frame."
  - Why: labels (PREMISE_RULE 4).
- **D3.** Lines 320 and 321 (the GAP comment of `m1_spatial_stokes`), Appendix D's M1 paragraph, and the reply's register row.
  - New: "GAP (true; pure mathematics): Stokes with the flux term for a 1-form that is not closed, on integer chains of C² square patches. Mathlib has Green on a rectangle (`integral2_divergence_prod_of_hasFDerivAt_off_countable`), curve integrals (`curveIntegral`, `curveIntegral_symm`, `curveIntegral_trans`) and the closed-form case on one patch (`ContinuousMap.Homotopy.curveIntegral_add_curveIntegral_eq_of_hasFDerivWithinAt`); its private real proof is the template with the antisymmetric part kept. Then the line integral vanishes on the three edge relations (interval additivity, t ↦ 1 − t, `intervalIntegral.integral_comp_mul_deriv`) and descends by `AddSubgroup.closure_induction`."
  - Why: G2; the reply's "not found" undersells what exists.
- **D4.** Lines 416 to 418 (the GAP comment of `vector_reading_is_spin_multiple`), Appendix D's M4 paragraph, and the reply's note on M4. Add before the existing text:
  - New: "First: t ↦ U(gᵢ(t)) is differentiable, since a continuous one-parameter subgroup of U(n+1) is t ↦ exp(tA); not in Mathlib; proof: B = ∫₀^ε U(s) ds is invertible for small ε and U(t)B = ∫ₜ^{t+ε} U(s) ds. Without it `turnGenerator` is the junk value 0. Then the commutators [Jᵢ,Jⱼ] = iεᵢⱼₖJₖ and [Jᵢ,Mⱼ] = iεᵢⱼₖMₖ; irreducibility passes to the J's because the axis turns generate SU(2); then the ladder data, or Schur (`Representation.IsIrreducible.finrank_intertwiningMap_self`) on J² and J·M with [J²,[J²,M]] = 2(J²M + MJ²) − 4(J·M)J."
  - Why: the GAP's named step is not the whole of what blocks it.
- **D5.** Lines 882 and 883 (`sampled_readout_two_line`).
  - Old: "Instance of `sampled_readout_general` for the two occupied lines with opposite unit circulation."
  - New: "TOY CALCULATION (not load bearing). This is a toy calculation to help explain the general result above. It is not load bearing and is not required for the proof. Instance of `sampled_readout_general` and E2 at L = π, v = 1, α = 2/π, lines {1, 2} with circulations +1 and −1; listed for the author (SPEC, Listed (2))."
  - Why: the gate's point 5a; G8.
- **D6.** Line 898 (`sampled_pair_moments`) and line 926 (`susceptibility_signs`).
  - Old: "Instance of …".
  - New: "§3.6. General over every index set of preparations and every pair; uses `sampled_readout_general`." and "§3.8, M7. A class on which each sign occurs (every finite fixed population, every volume, every c > 0, every B); uses `susceptibility_identity`."
  - Why: G8 (neither fixes a number).
- **D7.** Lines 25 and 26 and the reply's paragraph 2.
  - Old: "Five general cards have six applications below. The only numerical toy is the requested two-line M5 test."
  - New: "G8: N = 15 new general statements (13 proved, 2 GAP), 10 steps inside proofs, 4 instances (1 by substitution, `scalar_comparison_force`; W = 2, `twelve_real_coefficients_one_scale` at n = 1 and `two_independent_binary_readings_need_four`; T = 1, `sampled_readout_two_line`), S = 0. Each W and T waits for the author's yes by name."
  - Why: G8.
- **D8.** Words and names:
  - Line 98: "of the fields and path" → "of Ω, a and the path".
  - Line 283: "Geometric changes of parameter preserving an oriented boundary chain." → "Reparametrizations that keep an oriented boundary chain."
  - Lines 352 and 407: "M1, A1–A4" → "the spin construction's M1 (a turn lifts to the multiplet, OPL-0177) and A1–A4".
  - Line 713: "MG-P9" → "P9".
  - Why: WORDS ("field" as a thing); the collision of the spin construction's M1 with card M1; one name per premise.
- **D9.** Line 276 (the STOP).
  - Old: "STOP: Dropping the temporal difference solely from common endpoints would change P7."
  - New: "STOP: The SPEC's clause ΔΦ = −∮a·dX holds only where the two temporal integrals are equal (K1 of the check); dropping them would remove the Ω dt part of P7. The general difference keeps them."
  - Why: name exactly what stops.
- **D10.** Optional strengthenings (G6, never weaker):
  - drop the unused `_hnorm` from `susceptibility_identity` (the identity holds without it);
  - in `sampled_readout_general`'s onto clause, `0 < α` → `α ≠ 0` (the exact condition: α = 0 makes every reading zero).
- **D11.** Appendix D (lines 948 to 958): give each gap the four items of the Iron Man protocol, point 6 (exact gap; why it matters: M1's flux form of the loop clause and M4's moment along the spin, which 2.5 and 2.9 rest on; current status; what closes it, D3 and D4). Add the n-dimensional sketch of M8: in n distance coordinates, ∂_iF_jk + ∂_jF_ki + ∂_kF_ij = 0 for F_ij = ∂_ia_j − ∂_ja_i.

## 8. Corrections to the specification (for the project manager; I edit no specification)

- **S1.** 3.3, the impulse clause (and card M1's "the impulse clause").
  - Old: "a uniform curl-free drive gives ΔP = −J_Q[**a**(t₂) − **a**(t₁)]".
  - New: "a spatially uniform drive (Ω and **a** functions of t alone along the path, so ∇Ω = 0 and ∇ × **a** = 0) gives ΔP = −J_Q[**a**(t₂) − **a**(t₁)] (`uniform_drive_impulse`)".
  - Why: K2 proves the old clause false on a whole class. With **a** = 0 (uniform, curl-free), Ω = **e**·**X**, **e** ≠ 0, J ≠ 0 and t₁ ≠ t₂, a momentum with the Euler–Lagrange rate changes by −(t₂ − t₁)J**e** ≠ 0.
- **S2.** 3.3, the loop clause, card M1's "the loop clause", and 2.3's last sentence.
  - Old: "ΔΦ = −∮**a**·d**X** between two paths with the same ends" and "two paths with the same ends differ in the charge wave's angle by the loop integral of a".
  - New: "between two paths over one clock interval with the same ends, ΔΦ = ∫[Ω(t, **X**₁) − Ω(t, **X**₂)] dt − (∫**a**·d**X**₁ − ∫**a**·d**X**₂) (`path_angle_loop`); where the two temporal integrals are equal and **a** does not change with t, ΔΦ = −∮**a**·d**X**, and by Stokes on any C² surface with that boundary, ΔΦ = −∫∫(∇ × **a**)·d**S** (`m1_spatial_stokes`, GAP)". In 2.3: "… by the loop integral of a, where their temporal integrals are equal".
  - Why: K1 (the class) and K1w (a member: the temporal integrals differ by 1/6).
- **S3.** a6, and "For the author" item (5) (MG-P3).
  - Old: "MG-P3 relabelled from IMPORT to DERIVED on SR-1's premises (one line of motion) and `moving_observer_reads` (any velocity)" and "MG-P3 is now carried by Part I's derivation".
  - New: "MG-P3: DERIVED in SR-1 along one line of motion, on its premises: A3-M (UNTRACED, gap D-2), S-H and S-I (UNTRACED, gap D-1), the anchor of msg_609 (HINT). `moving_observer_reads` (proved, review pending) gives the split of the interval for any velocity as algebra; its reading as the change of frame in every direction rests on S-I (UNTRACED, gap D-1)."
  - Why: 3.3 keeps these conditions, but a6 and item (5) drop them. A result on UNTRACED premises is "conditional on" them (PREMISE_RULE 3). AUDIT-6-D (line 158) says the step from one line of motion to every direction is S-I.
- **S4.** The G8 line.
  - Old: "N = 8 (M1 to M8), S = 0, W = 0, T = 0".
  - New: "N = 8 cards (the drafted five give 15 general statements; see the check), S = 0, W = 1 now (M4's n = 1 test; with the two-outcome instance of 3.5, 2), T = 1 now (M5's two-line test; M3's and M6's tests to come), each waiting for the author's yes by name".
  - Why: the SPEC's own cards mark these tests.
- **S5.** 3.5.
  - Old: "a second independently preparable two-valued label needs at least four joint states".
  - New: "two independently preparable readings with p and q distinct values need at least pq joint states (`independently_preparable_joint_readings`); two two-valued labels, four".
  - Why: the number test (the general bound is proved).
- **S6.** Optional, 3.6.
  - Old: "on neutral finite-energy waves W̄₂ takes every real value".
  - New: "on neutral finite-energy waves every W̄_{2k} (k ≥ 1) takes every real value, already on two lines (α ≠ 0)".
  - Why: the draft proves the stronger form.
- A9 in list (b) is already queued (`SERIES_ALIGN_3_QUEUE.md` A4). Not repeated here.

## 9. Not yet understood (exact statements)

1. GAP 1: Stokes with the flux term for a 1-form that is not closed, on C² chains (pure mathematics; D3).
2. GAP 2: the ladder data, or the Schur route, from a continuous irreducible unitary representation of SU(2), starting with the differentiability of its one-parameter subgroups (pure mathematics; D4).
3. What 3.3's physics still needs, outside the draft: whether F1's offset of a moving charge's odds gives the Euler–Lagrange term (Q-4), and the clock-step form over a laboratory where the integral of f · dr between parts is not zero (a2).

## 10. For the project manager

- **Not done here:** a kernel replay; irreducibility of the defining representation in Lean (stated as standard).
- **For Codex (pure mathematics):** GAP 1 (D3) and GAP 2 (D4); the corrections D1 to D11 to the draft's text.
- **For Claude:** M2, M3, a2, a7; S1 to S6 in the SPEC (an alignment pass).
- **P1 (the library edition).** The general M5 statements use `waveEnergy`, `periodAverage_sum` and `modal_additivity_closed` from `Quarks.Up.Electric`, a module named for one quark. They are general (every α, v, L, mode set), but the instance requirement runs the other way: cite them from a general electric module once the library holds one.

## 11. For the author

Nothing to ask. Things to know:
- The draft proves 13 general statements for magnetism's cards, and two more are true statements left open as pure mathematics (Stokes with a flux; a vector reading on a spin multiplet is a multiple of the spin).
- Two sentences of the specification's 3.3 were stated too broadly, and the corrections are listed (S1, S2). The loop result needs the two temporal integrals to agree. The impulse result needs no scalar slope along the path.
- One toy calculation (the two-line neutral wave) and two worked examples (n = 1; two two-valued readings) wait for your yes by name.
- The unreviewed laws these results rest on: the reading of a centre variation as a force (IMPORT, with its pair-energy gradient), P7, IP3, P9, MG-P11, the spin construction's M1 and A1–A4, and electric P1 to P6 (all UNTRACED).
