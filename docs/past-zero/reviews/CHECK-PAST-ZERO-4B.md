STATE (Sat 5 Dec 2026, 14:03 PST, from `date`): COMPLETE. My part: the draft's lines 1933 to 3588 (from `FlatSystem` and `flat_witness_positive_orientation` to `grain_site_derivative` and Appendix D). Every declaration and every claim of my part judged; scripts u0 to u3 run (every computed line True); my copy of the draft and my check file compiled in `LEAN\patterns_codex2\check_past_zero_4b\` with `lake env lean` (exit 0 both). `check_words.py` on this file: 0 hits in my sentences; `check_numbers.py`: APPROX 0, CHOICE 8, VALUE 1, each read (section 13). Nothing in `LEAN\patterns_codex` or in another agent's folder was written or compiled. No git command.

# CHECK-PAST-ZERO-4B: the independent check of Codex's round four, part B (O's second part, N and P)

Checker B: a Claude agent, independent of the writer, of checker A and of the checkers of rounds one to three. Brief: `specs\CHECK-PAST-ZERO-4_MESSAGE.md`.

Read in full first: `GR-Dec 3\specs\COMMON_RULES.md`, `PROOF_GATE.md`, `PREMISE_RULE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `PHYSICS_FRAMING.md`. Then: the reply `CODEX_REPLY_04.md` (its summary table and premise table are the claims) and the findings, premise table and "In words" of `CODEX_REPLY_04_COMPLETE.md`; the task `codex_tasks\PAST_ZERO_LEAN_4.md` with `PAST_ZERO_WORDS_3.md`, `PAST_ZERO_WORDS_2.md`, `PAST_ZERO_RULINGS.md`; `reviews\CHECK-PAST-ZERO-3.md` in full and CHECKLEAN3's CHECK 3 and CHECK 4; the draft `PastZero4.lean` (its header, definitions, and lines 1925 to 3683 statement by statement). Each Lean statement was read itself, not through its docstring. The author's words are HINTs; none steers a verdict. Nothing here is set beside Einstein's equations, and paper 1 is not used.

## 0. The result

- **Compilation.** My copy (`check_past_zero_4b\PastZero4.lean`, sha256 `102aebcd9337ffa5e1a9843b3fbd3d1308def6796f877e71b954338501a8cf66`, identical to the draft and to the code block of the complete reply: u0 (1), (2)) compiles with `lake env lean`: exit 0, 24.7 s (three digits shown), no warning, no error. The draft carries its own 91 `#print axioms` lines; all 91 report exactly `[propext, Classical.choice, Quot.sound]`; no `sorryAx`. Outside comments the file has no `sorry`, `admit`, `axiom`, `opaque`, `native_decide`, `implemented_by`, `extern` or `unsafe` (u0 (3)). The project manager's compile and the reply's verification are reproduced.
- **Verdicts.** My part has 27 named theorems and lemmas (25 public, 2 private), 3 definitions (`FlatSystem`, `expSource`, `GrainScale`) and 10 examples. Named: AGREE 26, AGREE AFTER CORRECTION 1, DOES NOT AGREE 0. Definitions and examples: AGREE 13. Claims of the reply in my part: 16; AGREE 10, AGREE AFTER CORRECTION 6, DOES NOT AGREE 0.
- **Empty derivations.** None in my part: no theorem has hypotheses that already hold its conclusion. Elementary or by-construction parts are named in section 4: `focal_normal` (ii) (uses `hf` alone: CHECK B5), `flat_tube_from_distance`'s Poisson conjunct (the source is defined from s), `local_flat_prescribed_zero`'s ψ(z) and ψ′(z) (the prescribed data), and two duplicates under proof gate G2 (`unit_normal_derivative`, `flat_witness_one_coordinate`).
- **N is a theorem with no admitted step.** `no_flatSystem_expSource` compiles on the three standard axioms; round three's admitted lemma is gone and each of CHECK-PAST-ZERO-3's steps (a) to (e) is a proved declaration (section 7, point 1).
- **Findings beyond the reply.**
  1. In one distance coordinate the flat witnesses of one continuous source are labelled exactly by the zero's place, the slope ψ′ there and the sign of V (with φ's additive constant, which changes no velocity). Existence for every place and nonzero slope is the draft's; that these data fix the witness on every connected interval on which ψ > 0 is my CHECK B1 and B2 (Lean). So an exterior germ, with the source on the interval, fixes the flat witness past Z in one coordinate (section 7, point 3).
  2. The slope is free also on the spherical tubes, and fixed on the toroidal member among witnesses ψ = f(q) (u1 B1, B2). So "the slope is free" is exact in one coordinate and depends on the source in two or more.
  3. The spanning hypothesis of the exclusion is needed: the positive exponential of one linear form has a flat witness around every level in every dimension (CHECK B7, Lean; u1 C1).
  4. P is stated for the aligned flat witness. The place where its continuum description stops is the first meeting of its straight normals (a focal place or two nearest feet), not Z: the family is regular across a regular zero. For round four's two members that meeting lies on the side F < 0, where their sources are unbounded (u3 P2).
  5. The bridge from `FlatSystem`'s alignment conjunct to HZ (round three's `flat_hz_iff`) and the local criterion `flatSystem_regular_iff` are not in round four's file; they stay proved in `PastZero3.lean` (u0 (7)).

## 1. Compilation, axioms, replays

| Check | Result |
|---|---|
| copy | `LEAN\patterns_codex2\check_past_zero_4b\PastZero4.lean`, same sha256 as the draft (u0 (1)) |
| `lake env lean check_past_zero_4b/PastZero4.lean` from `patterns_codex2` | exit 0, 24.7 s; output `reviews\scripts4b\PastZero4_output.txt` |
| `#print axioms` | 91 lines in the draft itself; all three standard axioms; 27 of them are the named declarations of my part (u0 (5)) |
| replays | `FlatSystem`, `expSource`, `expSource_strict_midpoint`, `GrainScale`: statements identical to round three; `flat_witness_one_coordinate`: identical to CHECKLEAN3 CHECK 3 (u0 (6)) |
| the checker's file | `PastZero4Check.lean` = the draft + `CheckAppendix4b.lean` (copied to `reviews\scripts4b\`): exit 0, 23.3 s, no warning; CHECK B1 to B7 on the three standard axioms (`PastZero4Check_output.txt`) |
| round three not carried | 27 round-three theorem names are not in round four (u0 (7)); in my area: `flat_hz_iff`, `aligned_derivatives`, `aligned_eikonal_iff`, `aligned_sign_at`, `unsigned_aligned_tangent`, `flatSystem_iff_closed_form`, `flatSystem_regular_iff`, `local_primitive_real`, `regular_aligned_injective_source`, `no_flatSystem_plane_of_unbounded_circle_means`, `grain_sites`, `grain_far_side`, and `expSource_flat_has_constant_segment` (replaced by the exclusion). The task allowed this ("Copy what you need"); documents that cite them cite `PastZero3.lean` |

## 2. Verdicts on the declarations of my part

The second column is what the Lean statement says, read from the statement itself.

| # | Declaration | What the statement says | Verdict | Notes |
|---|---|---|---|---|
| 1 | `flat_witness_positive_orientation` | one distance coordinate; U open convex; ψ of class C² on U, ψ > 0, Δψ = −4πGρ on U ⟹ a φ with `FlatSystem G U ρ ψ φ` and φ′ = √(2ψ) on U | AGREE | no regularity of ψ assumed; ρ any function. SPECIFIC (one coordinate), so flagged in its docstring. In one coordinate the alignment conjunct holds for every pair (u1 A); the content is the primitive of √(2ψ) |
| 2 | `flat_witness_one_coordinate` | CHECKLEAN3's statement (adds ∇ψ ≠ 0) ⟹ a flat witness | AGREE | the hypothesis `hr` is unused (the file switches the unused-variable linter off): it is #1 with one more hypothesis (G2); the task asked for it as the named carrier |
| 3 | `local_flat_prescribed_zero` | one coordinate; every continuous ρ on open U, z ∈ U, C ≠ 0, d ≠ 0, any G ⟹ an open D ∋ z inside U and ψ, φ with `FlatSystem` on D, ψ(z) = C²/2, ψ′(z) = d, ψ > 0, ψ′ ≠ 0, φ′ > 0 on D, share(∇φ(z)) = 0 and its derivative −2d/C² at z | AGREE | u1 A1, A2. The zero is regular. SPECIFIC (one coordinate), flagged |
| 4 | `expSource_strict_midpoint` | replay | AGREE | u1 C2 |
| 5 | `flatSystem_regular_positive_patch` | G ≠ 0, U open nonempty, ρ ≠ 0 on U, `FlatSystem` on U ⟹ a ball inside U on which ψ > 0 and ∇ψ ≠ 0 | AGREE | step (a) |
| 6 | `flatSystem_unit_coordinate` | D open convex, ψ > 0, `FlatSystem` on D ⟹ an s of class C² on D with \|∇s\| = 1, dψ zero on the kernel of ds, ∇φ = √(2ψ)∇s | AGREE | step (b), by a route other than CHECK3's: dφ/√(2ψ) is a closed unit covector exactly because of the alignment (u2 N(b)). Member: CHECK B6 |
| 7 | `local_factor_of_level_tangents` | D open, s and ψ of class C² on D, \|∇s(x)\| = 1, dψ zero on the kernel of ds on D ⟹ near x, ψ = f∘s with f of class C² at s(x) | AGREE | step (b); Mathlib's implicit function theorem |
| 8 | `finite_normal_projections_exclude` | d ≥ 2, G ≠ 0, V open preconnected nonempty, positive spanning exponential sum, s of class C² with unit gradient, ψ = f∘s, Δψ = −4πGρ on V, each ⟨aᵢ, ∇s⟩ takes finitely many values on V ⟹ False | AGREE | step (e): the normal is constant, s affine, ρ constant along a direction orthogonal to it, against the strict midpoint inequality. Its conclusion is False, so it has no member by design |
| 9 | `laplacian_scalar_composition` | s, f of class C² ⟹ Δ(f∘s) = f″(s)\|∇s\|² + f′(s)Δs | AGREE | step (c); u2 N(c) |
| 10 | `unit_coordinate_normal_lines` | s of class C² on open V, \|∇s\| = 1 ⟹ D∇s(∇s) = 0 at p, and near t = 0: ∇s(p + t∇s(p)) = ∇s(p), s(p + t∇s(p)) = s(p) + t | AGREE | step (c); Mathlib's local ODE existence; u2 (Hess(s)∇s = 0 for the sphere and torus distances) |
| 11 | `unit_coordinate_normal_tube` | the same, jointly in the base place and the displacement, near (x, 0) | AGREE | step (c) |
| 12 | `laplacian_along_normal_offset` | s of class C² at p: an orthonormal eigenbasis of D∇s(p) with eigenvalues κ; for every t with s of class C² at y = p + t∇s(p) and the normal persisting near p: D∇s(y)(v + tD∇s(p)v) = D∇s(p)v, 1 + tκᵢ ≠ 0 and D∇s(y)bᵢ = κᵢ/(1 + tκᵢ)·bᵢ, Δs(y) = Σκᵢ/(1 + tκᵢ) | AGREE | step (c); u2 (torus, three places, 50 digits). It also carries P's continuum fact: a C² unit coordinate with persisting normals never reaches 1 + tκ = 0 |
| 13 | `normal_restrictions_two_generators` | each gᵢ = A + B·Σⱼκᵢⱼ/(1 + tκᵢⱼ) near 0 ⟹ an i₁ such that every gᵢ times a nonzero polynomial equals a polynomial combination of g_{i₀} and g_{i₁} near 0 | AGREE | step (d); the identity recomputed for every A, B and every κ (u2 N(d)) |
| 14 | `poly_times_decaying_exp` (private) | p(t)/e^{at} → 0 for a > 0 | AGREE | step (d) |
| 15 | `poly_zero_of_limit` (private) | a polynomial with limit 0 at +∞ is 0 | AGREE | step (d) |
| 16 | `independent_exp_polynomial` | Σ_{a∈S} P_a(t)e^{at} = 0 on a nonempty open I ⟹ every P_a = 0 | AGREE | step (d). Analyticity enters here, as mathematics: the exponential polynomial is analytic and Mathlib's identity theorem extends its zero from I to the line |
| 17 | `exponential_support` | two expansions equal on a nonempty open I ⟹ every exponent with a nonzero coefficient on the left lies in the right's set | AGREE | step (d) |
| 18 | `positive_exponents_in_finite_set` | p ≠ 0 and p·(positive exponential sum over A) = an expansion over B on I ⟹ A ⊆ B | AGREE | step (d) |
| 19 | `group_positive_exponents` | equal exponents grouped: positive grouped coefficients on the image, zero off it, same sum | AGREE | step (d); u2 |
| 20 | `no_flatSystem_expSource` | finite dimension d ≥ 2, G ≠ 0, U open nonempty, cᵢ > 0, the aᵢ span E ⟹ no ψ, φ with `FlatSystem G U (expSource a c) ψ φ` | AGREE | no admitted step; point 1 |
| 21 | `flat_tube_from_distance` | s of class C² on open U, \|∇s\| = 1, Δs = 4πGρ, s < A on U ⟹ ψ = A − s, φ = −(2/3)ψ√(2ψ) form a flat witness, ∇φ = √(2ψ)∇s, share zero ⟺ s = A − C²/2, and with s(U) = (0, ε) a zero exists ⟺ C²/2 < A < C²/2 + ε | AGREE | u1 D. The Poisson conjunct is `hΔ` with ψ = A − s: the source is defined from s (a construction, labelled so). Energy, alignment and the place of the zero are real steps |
| 22 | `unit_normal_derivative` | s of class C² on open U, \|∇s\| = 1, x ∈ U ⟹ ∇s differentiable at x and D∇s(x)(∇s(x)) = 0 | AGREE AFTER CORRECTION | Its second conjunct is the first conjunct of #10 under the same hypotheses (CHECK B4; G2). Add to its docstring: "The second conjunct is `unit_coordinate_normal_lines` (first conjunct), same hypotheses (G2); this statement adds the differentiability of ∇s." |
| 23 | `normal_trajectory_is_line` | on an open preconnected time set, γ′ = λ(t)∇s(γ) inside the unit-gradient patch ⟹ (s∘γ)′ = λ, ∇s(γ(t)) constant, γ(t) = γ(a) + (s(γ(t)) − s(γ(a)))∇s(γ(a)) | AGREE | every signed speed λ |
| 24 | `distance_not_differentiable_at_two_nearest` | p ≠ q in K both nearest to x ⟹ y ↦ infDist(y, K) is not differentiable at x | AGREE | u3 P3 (one-sided slopes −1 and +1 at the midpoint of {p, q}; each branch regular) |
| 25 | `radius_two_coordinates` | u, v of class C² at x with orthonormal unit gradients, u² + v² > 0 ⟹ q = √(u² + v²) is C² at x, ∇q = q⁻¹(u∇u + v∇v), \|∇q\| = 1, Δq = (1 + uΔu + vΔv)/q | AGREE | u1 B2 |
| 26 | `focal_normal` | S linear, Sv = κv, v ≠ 0, 1 + t₀κ = 0 ⟹ u ↦ u + t₀Su is not injective; no real k with (1 + t₀κ)k = κ; κ/(1 + tκ) = 1/(t − t₀) for t ≠ t₀ | AGREE | u3 P1. Conjunct (ii) uses `hf` alone (CHECK B5): it says that `hf` forces κ ≠ 0. S is any linear map; with S = D∇s(p), (i) is the kernel of the derivative of p ↦ p + t₀∇s(p) |
| 27 | `grain_site_derivative` | S a set whose distinct points are at least ℓ apart, x ∈ S, any covector p ⟹ a smooth f, zero at every site, with derivative p at x | AGREE | u3 P4 (lattice, symbolic ℓ). It uses no flat system, no source and no HZ: a statement about sampling. Its example has one site; the separation is used only to keep the bump off the other sites |
| D | `FlatSystem`, `expSource`, `GrainScale` | replays | AGREE | u0 (6) |
| E | 10 examples (lines 2056, 2065, 2914, 2987, 3064, 3112, 3131, 3292, 3403, 3434) | membership checks | AGREE | the sphere member (every dimension ≥ 2: Δs = (d − 1)/r, a regular zero, u1 B1) and the toroidal member (three orthonormal directions, so dimension ≥ 3: Δq = (1 + (r − R)/r)/q, two densities on one zero surface, ρ(p) − ρ(w) = R(a − h)/(4πG·a(R + a)(R + h)) > 0: u1 B2) are recomputed |

Members of each class. Every named theorem is used by an example or by another theorem, and the classes are not empty. Lemmas #5, #6, #7, #11, #12, #13, #17, #18, #19 are applied in the file only inside the exclusion's proof, to the supposed witness; their hypothesis classes have members (tube witnesses; CHECK B6 runs #6 on the affine member). #8 concludes False and has no member by design.

## 3. Verdicts on the reply's claims (my part)

| # | Claim (where) | Verdict | Exact correction or note |
|---|---|---|---|
| 1 | O: "In one coordinate every positive regular Poisson solution has a flat witness." (REPLY_04 table) | AGREE AFTER CORRECTION | Weaker than the Lean (watering down): → "In one distance coordinate every positive Poisson solution of class C² on an open interval has a flat witness, regular or not (`flat_witness_positive_orientation`)." |
| 2 | O: "For a fixed continuous source, fixing the zero and the orientation still leaves the nonzero slope ψ′(z) free." | AGREE AFTER CORRECTION | Scope and completion: → "In one distance coordinate, for a fixed continuous source, fixing the zero and the orientation still leaves the nonzero slope ψ′(z) free (`local_flat_prescribed_zero`). The zero's place, the slope and the sign of V then fix the witness on every connected interval on which it exists with ψ > 0 (CHECK-PAST-ZERO-4B, CHECK B1 and B2)." (The complete reply's K section says "Even on a line"; the summary table does not.) |
| 3 | O: "This corrects CHECK3's proposed exhaustive labels." | AGREE AFTER CORRECTION | → "This corrects CHECK3's labels in one distance coordinate (Lean) and on spherical tubes (written; CHECK-PAST-ZERO-4B u1 B1). On a tube whose Δs is not constant along a level, such as the toroidal member, the source fixes f′ = −1 among witnesses ψ = f(s), and CHECK3's labels (the place and the sign) stand there (u1 B2; CHECK3 t2 (h))." |
| 4 | N: "PROVED, all five steps." | AGREE | section 7, point 1 |
| 5 | N: "A positive spanning sum of exponentials admits no aligned flat witness on any nonempty open patch in dimension at least two." | AGREE | the Lean class exactly, and wider in G (every G ≠ 0) |
| 6 | N: "The former admission is gone." | AGREE | u0 (3), (5) |
| 7 | N: "Lean also constructs regular flat tubes, including a curved example whose positive density varies along a single zero surface." | AGREE | the varying member needs three orthonormal directions (dimension ≥ 3; the complete reply says so); in two coordinates Lean's curved member is the circle tube, whose density is constant along its zero |
| 8 | N: "CHECK3's complete convex body with trivial global symmetry remains a written construction." | AGREE | the file's G8 note says the round-four members have axial symmetries |
| 9 | P: "PROVED in the continuum." | AGREE AFTER CORRECTION | → "PROVED in the continuum for the aligned flat witness (flat rulers). For rulers that are not flat, where the continuum description of the family stops is not derived." |
| 10 | P: "At 1+s₀κⱼ=0, the normal displacement has a nonzero kernel and the curvature equation has no finite solution." | AGREE | `focal_normal` with S the Hessian of s at the base place (substitution); the equation is the one `laplacian_along_normal_offset` proves |
| 11 | P: "Distinct nearest feet can also make distance nondifferentiable while each incoming branch is regular." | AGREE | #24 and its example |
| 12 | P: "Even agreement at **every** ℓ-separated site leaves the continuum derivative at a chosen site arbitrary." | AGREE | #27 |
| 13 | P: "GAP on the grain. The links, volumes, source transport and treatment of competing incoming directions still need a derivation." With Appendix D's GAP and its STOP | AGREE | exact; the STOP refuses to choose an outgoing normal at a meeting from ℓ alone, a choice the mathematics leaves free |
| 14 | Verification: exit 0, no output; 91 axiom lines on the three standard axioms; "No warnings or admissions." | AGREE | reproduced |
| 15 | Premise table, rows in my part (grain separation; normalization; analyticity; mathematics) | AGREE AFTER CORRECTION | Add: "Analyticity enters N only as mathematics: an exponential polynomial is analytic, and the identity theorem extends its zero from an interval to the line (`independent_exp_polynomial`). It is a property of the given source class, not the physical hypothesis used for uniqueness in K." The other rows: AGREE |
| 16 | The file's G8 audit, as it bears on my part | AGREE AFTER CORRECTION | Add: "`unit_normal_derivative`'s second conjunct is `unit_coordinate_normal_lines`' first conjunct under the same hypotheses (G2); `flat_witness_one_coordinate` is `flat_witness_positive_orientation` with one unused hypothesis (G2; kept as the task's named carrier); the toroidal member needs dimension three or more." |

## 4. Empty derivations

None in my part. Parts that are elementary or by construction, named so that no one reads more into them:

| Where | What it is | Check |
|---|---|---|
| `focal_normal`, conjunct (ii) | given `hf`, (ii) says κ ≠ 0; `hf` alone gives it | CHECK B5 |
| `flat_tube_from_distance`, Poisson conjunct | the source is defined as Δs/(4πG); the conjunct is `hΔ` for ψ = A − s | statement |
| `local_flat_prescribed_zero`, ψ(z) = C²/2 and ψ′(z) = d | the prescribed initial data | statement |
| `unit_normal_derivative`, second conjunct | already `unit_coordinate_normal_lines`' first conjunct (G2) | CHECK B4 |
| `flat_witness_one_coordinate` | `flat_witness_positive_orientation` with an unused hypothesis (G2) | statement |
| `grain_site_derivative` | real but elementary: a bump of radius ℓ times a linear form | u3 P4 |

## 5. Stronger, or weaker, than the proof

Stronger than the proof carries (each corrected in section 3):
1. Claim O "fixing the zero and the orientation still leaves the nonzero slope ψ′(z) free" without "in one distance coordinate": in two or more coordinates the freedom depends on the source (u1 B1: free on spherical tubes; u1 B2: fixed on the toroidal member among ψ = f(q)).
2. Claim O "corrects CHECK3's proposed exhaustive labels", read for every dimension: same scope.
3. Claim P "PROVED in the continuum" without "for the aligned flat witness".

Weaker than the mathematics shows (the watering-down check):
1. Claim O "every positive regular Poisson solution": the Lean drops "regular" (`flat_witness_positive_orientation`).
2. Not in the reply at all: in one coordinate the witness is fixed by the zero's place, the slope and the sign (CHECK B1, B2). The reply states the freedom and not the completeness of the labels. This is an omission of a result the file's own theorems nearly carry, and I report it as such.

No derived result in my part is called open, "not derived" or "not shown". The GAP on the grain is exact: no site data, operator, or value of ℓ is on file.

## 6. What rests on written mathematics, not on round four's Lean

- The reading of `FlatSystem`'s alignment conjunct as HZ for flat rulers: round three's `flat_hz_iff` (Lean, in `PastZero3.lean`, AGREE in CHECK3), not in round four's file. Round four's docstring says "DERIVED flat reduction of CHECK2".
- "On each regular flat HZ patch the flow follows signed straight normal lines": `flatSystem_unit_coordinate` and `normal_trajectory_is_line` joined by substitution; no single statement joins them.
- The identification of `focal_normal`'s S with the Hessian of s at a base place: substitution; `laplacian_along_normal_offset` supplies the eigenbasis.
- That a regular ψ (f′ ≠ 0) forces an unbounded source on approaching a focal place: written; checked on the two members (u3 P2).
- CHECK3's complete strictly convex body with no isometry other than the identity: written (the reply says so).
- The labels in two or more coordinates for the tube members (u1 B1, B2): my written computation, exact in sympy, not in Lean.
- The GAP and STOP on the grain: prose, correctly labelled.

## 7. The three points

**Point 1. N. Is the exclusion now a theorem with no admitted step? For exactly which class? Is that class as stated?**

Yes. `no_flatSystem_expSource` compiles on `propext`, `Classical.choice`, `Quot.sound` only; there is no `sorry`, `admit`, `axiom` or `opaque` in the file outside comments (u0); its proof calls only declarations proved in the file. CHECK-PAST-ZERO-3's steps, each now a proved declaration:

| Step (CHECK3 §6) | Proved by |
|---|---|
| (a) a regular place with ψ > 0 | `flatSystem_regular_positive_patch` |
| (b) the unit coordinate s and ψ = f(s) | `flatSystem_unit_coordinate` (dφ/√(2ψ) closed by the alignment, u2), `local_factor_of_level_tangents` |
| (c) straight normals and Δs = Σκⱼ/(1 + tκⱼ) | `unit_coordinate_normal_lines`, `unit_coordinate_normal_tube`, `laplacian_along_normal_offset`, `laplacian_scalar_composition` (u2: torus at 50 digits) |
| (d) independence of exponentials over rational functions | `normal_restrictions_two_generators` (u2: the identity), `independent_exp_polynomial`, `exponential_support`, `positive_exponents_in_finite_set`, `group_positive_exponents` |
| (e) constant normal ⟹ a constant segment ⟹ against the strict midpoint inequality | `finite_normal_projections_exclude`, `expSource_strict_midpoint` |

The class, read from the statement: E a real inner product space of finite dimension d ≥ 2; any finite index set; directions aᵢ whose span is E; coefficients cᵢ > 0; every G ≠ 0, of either sign; every nonempty open U, with no convexity or connectedness; every ψ, φ of class C² on U with Δψ = −4πGρ, \|∇φ\|² = 2ψ and dψ∧dφ = 0 at every place of U. Neither ψ > 0 nor ∇ψ ≠ 0 is assumed; both are derived. Flat rulers only (σ the identity): that is what "flat" names.

As stated? Yes: the reply's sentence is the Lean statement, and the Lean is wider in G. Where the class ends:
- *Spanning is needed.* A positive exponential of one linear form has a flat witness on an open set around every level, in every dimension (CHECK B7, Lean; u1 C1). So the exclusion is not a statement about positive exponentials in general.
- *Positive coefficients are used:* by the strict midpoint inequality and by the grouping of equal exponents. Whether sums with coefficients of both signs admit witnesses is not addressed.
- *Regularity:* witnesses of class C²; a less regular witness is not addressed.
- *Proof gate 5a:* this is a counterexample class of smooth positive densities, general in the dimension and in the number of terms; it is not "N bodies of arbitrary shape" (msg_1199). The file says so: "it is not a universal source exclusion". CHECK3 reported the same; it goes to the author.

**Point 2. P and the author's msg_1399.** The author (5 December 2026, msg_1399): "Remember that the universe is granular. The math will break if we try to do this over a consinious universe." A HINT; what P gives, without steering:

*Where the continuum stops (Lean, for the aligned flat witness).*
- On a patch with ψ > 0, a flat witness meeting the alignment has a C² unit coordinate s with ∇φ = √(2ψ)∇s and ψ = f(s) (`flatSystem_unit_coordinate`, `local_factor_of_level_tangents`). Every path whose velocity lies along ∇s, with either sign and any speed, is a straight normal line with a constant normal (`normal_trajectory_is_line`).
- Along a normal from a base place whose level has principal curvatures κⱼ, while s stays C² with persisting normals: Δs = Σκⱼ/(1 + tκⱼ) and 1 + tκⱼ ≠ 0 (`laplacian_along_normal_offset`), so Δψ = f″(s) + f′(s)Σκⱼ/(1 + tκⱼ) (`laplacian_scalar_composition`).
- At a focal displacement t₀ = −1/κⱼ the derivative of the normal displacement has a nonzero kernel (normals from neighbouring places meet), the undivided equation (1 + t₀κⱼ)k = κⱼ has no real solution, and κⱼ/(1 + tκⱼ) = 1/(t − t₀) (`focal_normal`). So no C² unit coordinate with persisting normals reaches that place. For a regular ψ the source would be unbounded there (written; for the members u3 P2: (n − 1)/(4πGr) at the centre of the sphere, the 1/q pole at the torus's core circle).
- Normals can also meet before any focal place: where two distinct nearest feet exist the distance is not differentiable, though each branch is regular (`distance_not_differentiable_at_two_nearest`).
- So the continuum description of this family stops at the first meeting of its normals. It does not stop at Z. At a regular zero the witness is regular (`local_flat_prescribed_zero`: F(z) = 0, F′(z) = −2d/C² ≠ 0; both tube members cross their zero inside the tube). For round four's two members the meeting lies on the side where F < 0, which is past Z toward the body (u3 P2).

*What the grain must supply (the file's GAP, which I find exact).* Which sites are linked; their distances, directions and volume coefficients; which regional amounts and boundary data belong to which sites; and how competing incoming directions, clocks and rulers fix the readings at a common site. `grain_site_derivative` shows that the values at every ℓ-separated site leave the continuum derivative at any one site free, so site values alone, or ℓ alone, give no discrete derivative and choose no outgoing branch (the STOP).

*What P does not carry.*
- No grain law, operator or value of ℓ (AN-3 has none), and no comparison between ℓ and the distance to a meeting.
- No result that the grain removes the pole or selects a branch.
- Nothing for rulers that are not flat: straight normals are a property of a Euclidean unit coordinate. Where the description of a family with rulers that are not flat stops is not yet understood.
- Nothing about the physical family meeting HZ past Z (HC, UNTRACED): P is conditional on the aligned flat witness.
- `grain_site_derivative` uses no flat system, no source and no HZ. It carries only that site values do not fix derivatives.
- Nothing places the stop at Z or at any observer's own causal boundary.

Against the hint: P shows exactly where the continuum mathematics of this family has no value (where its normals meet), and that it has a value elsewhere, across Z included. It does not show that granularity supplies the missing values. That is the GAP.

**Point 3. O. Does `local_flat_prescribed_zero` show a freedom beyond the zero's place and V's sign? What labels the flat witnesses of one source now?**

Yes, in one distance coordinate. For every continuous source, every place z and every nonzero d there is a witness with its regular zero at z, φ′ > 0 and ψ′(z) = d. The share's slope there is −2d/C², so different d are different families with the same source, zero and orientation (CHECK B3: slopes 1 and 2 for the source eˣ). What labels them now:
- *One distance coordinate (Lean, complete).* On a connected open interval on which ψ > 0, a flat witness of a fixed continuous source is fixed by the value and slope of ψ at one place and the sign of φ′ there (CHECK B1 fixes ψ without the positivity, CHECK B2 then fixes φ′; φ's additive constant changes no velocity). With a regular zero this means the labels are exactly (the zero's place z, the slope d ≠ 0, the sign of V). These are the two constants of integration of ψ″ = −4πGρ and the sign; every (z, d) occurs (`local_flat_prescribed_zero`), and both signs occur (FlatSystem is unchanged by φ → −φ). Consequence: given the source on a connected interval, an exterior germ (ψ on an open set on the platforms' side) fixes z, d and the sign, so in one coordinate with flat rulers the witness past Z is fixed by the source and the exterior. This uniqueness needs only class C², not analyticity.
- *Two or more coordinates (not determined in general).* Every witness is locally f(s) for some unit coordinate s (N's steps (a), (b)). For the spherical tube's source, among ψ = f(s): the place and the slope are free (f′ = −1 + K(R + s)^{1−n}, K free: u1 B1). For the toroidal member's source, Δq takes two values on each level, which forces f′ = −1 and f″ = 0, so ψ = A − q: only the place (A) and the sign (u1 B2). Whether other unit coordinates carry other witnesses of a tube source is not determined. For positive spanning exponential sums there is none (Lean).

So CHECK3's "a family labelled by the zero's place and the sign" omits the slope in one coordinate and on spherical tubes. It stands for tubes whose Δs varies along a level, among witnesses that are functions of that s.

## 8. The premise table as I find it (my part)

| # | Premise (as it enters) | Where | Label in its source | Reply's label | Finding |
|---|---|---|---|---|---|
| 1 | flat rulers (σ the identity), V = ∇φ | `FlatSystem`, every N, O, P statement | CHECK2's flat reduction: a class chosen inside existence and exclusion statements | DERIVED flat reduction | agrees; it is a class, not a law |
| 2 | Δψ = −4πGρ with a supplied density | `FlatSystem` | LAW (T): DERIVED on H-P (HINT) and D12 (OBSERVED in LAW); 4π outside three coordinates UNTRACED; ρ as N_T UNTRACED (NU-8) | same | agrees |
| 3 | dψ∧dφ = 0 (HZ for flat rulers) | `FlatSystem` | DERIVED on the platforms' side in the class of Document 6 §3.4(ii); past Z part of HC, UNTRACED; the equivalence with HZ is round three's `flat_hz_iff` | HC, UNTRACED | agrees; add the pointer to round three's file |
| 4 | C ≠ 0; the zero at ψ = C²/2 | O, the tubes | the share's definition (A3, UNTRACED to the three objects) | as in the sources | agrees |
| 5 | positive spanning exponential sums | N | data of a counterexample class; EXPLANATION as physics | "mathematical data for this source class" | agrees |
| 6 | a unit coordinate s and ρ := Δs/(4πG) | the tubes | data of a membership construction; ρ as N_T UNTRACED (NU-8) | same | agrees |
| 7 | mathematics | N, O, P | Mathlib: implicit function theorem, Poincaré lemma on convex sets, local ODE existence, spectral theorem, identity theorem for analytic functions, bump functions | IMPORT of mathematics | agrees; the identity theorem is used on exponential polynomials, not on physical fields |
| 8 | ℓ > 0; distinct sites at least ℓ apart at one moment | `GrainScale`, `grain_site_derivative` | HINT (msg_864, msg_1399); separation UNTRACED; no value (AN-3) | same | agrees |
| 9 | analyticity | `independent_exp_polynomial` only, in my part | mathematics (exponential polynomials are analytic) | row "Analyticity ... UNTRACED ... used for uniqueness" (K) | add the note of claim 15 |

Law list for my part. Laws met: LAW (T)'s Poisson form with 4πG (DERIVED conditional on H-P and D12; 4π UNTRACED outside three coordinates); HZ past Z, entering as the alignment conjunct (a hypothesis, HC); no grain law (the STOP refuses one). No textbook law and no continued solution enters: searched my part for textbook coordinate systems and solutions; the only hits are the author's quotation of msg_623 and the sentence "No continued GR solution or spatial field equation occurs in this test".

## 9. The proof gate (G1 to G10), my part

- **G2.** `unit_normal_derivative` repeats `unit_coordinate_normal_lines`' first conjunct (CHECK B4). `flat_witness_one_coordinate` is `flat_witness_positive_orientation` with an unused hypothesis (the task asked for it by name).
- **G3, the number test.** SPECIFIC and flagged in the file: the three one-coordinate statements. Examples with chosen data (the sphere, the torus with three orthonormal directions, κ = 1 and t₀ = −1, one site) are membership checks, not load bearing. My CHECK B3 uses the slopes 1 and 2 and the source eˣ only to show two members.
- **G3 and 5a.** The exclusion's class is general in dimension and number of terms and is a class of smooth positive densities, not "N bodies of arbitrary shape": for the author (as in CHECK3).
- **G8.** For my part: 27 named statements, 24 general, 3 SPECIFIC (one coordinate), as the file says; 10 examples.

## 10. Recomputations (`reviews\scripts4b\`, each with its `_output.txt`; every computed line True)

| Script | What it recomputes |
|---|---|
| `u0_audit.py` | sha256; the reply's code block equals the draft; no admitted step outside comments; the declarations of my part; the compile output (91 lines, three standard axioms, exit 0); replays against round three and CHECKLEAN3; round-three names not carried |
| `u1_flat_labels.py` | one coordinate: the construction of `local_flat_prescribed_zero` for a symbolic source, F(z) = 0, F′(z) = −2d/C², two slopes for eˣ, uniqueness from (ψ(z), ψ′(z)), two constants of integration; spherical tubes in 2 to 5 coordinates (Δr = (n − 1)/r, the slope free); the toroidal member in three and four coordinates (Δq, \|∇q\| = 1, its two places, ρ(p) − ρ(w), the slope fixed); spanning needed (one direction admits a witness); the midpoint identity; the tube witness |
| `u2_exclusion_identities.py` | the closedness of k(ψ)dφ exactly under alignment; Δ(f∘s); Hess(s)∇s = 0; Δq along the normal = Σκ/(1 + tκ) on the torus at 50 digits with eigenvalues {0, 1/a, cos θ/(R + a cos θ)}; N/D; the two-generator identity for every A, B, κ; grouping of exponents |
| `u3_focal_grain.py` | `focal_normal` (i) to (iii); where the members' normals meet and on which side of Z; the two-feet slopes; the bump on an ℓ-lattice with symbolic ℓ |

## 11. The checker's Lean (`check_past_zero_4b\CheckAppendix4b.lean`, appended to the draft as `PastZero4Check.lean`; exit 0)

| | Statement | What it shows |
|---|---|---|
| CHECK B1 | `checkB_one_coordinate_psi_unique` | one coordinate, connected open D: two witnesses of one source with the same ψ and ψ′ at one place have the same ψ and ψ′ on D |
| CHECK B2 | `checkB_one_coordinate_velocity_unique` | with ψ > 0 and the same sign of φ′ at that place, the same φ′ on D |
| CHECK B3 | example | one source (eˣ), one zero, one orientation, two slopes |
| CHECK B4 | example | `unit_normal_derivative`'s second conjunct from `unit_coordinate_normal_lines` |
| CHECK B5 | example | `focal_normal` (ii) from `hf` alone |
| CHECK B6 | example | a member of `flatSystem_unit_coordinate`'s class (the affine witness on its half-space) |
| CHECK B7 | example | a positive exponential of one linear form has a flat witness around every level, every dimension: spanning is needed |

All rest on `propext`, `Classical.choice`, `Quot.sound` only. They are mathematics about the draft's definitions and carry no physics.

## 12. The premise this touches (named; nothing compared)

P touches the premise of a description by functions of class C² at every place of the region described. Within the aligned flat class, P names exactly where that premise has no value: where the family's normals meet (a focal place, or two nearest feet), not at Z. The burden is on that premise there. The files name no observation that could decide; the GAP names the site data that would be needed. N touches BEYOND §9(b)'s single description only through its class: for positive spanning exponential sums no flat aligned description exists on any open patch, so a description there needs rulers that are not flat.

## 13. Words and numbers on this file

- `check_words.py`: 0 hits in my own sentences, 0 in Lean names, 0 in quotations (after rewording three uses of the word for a project requirement).
- `check_numbers.py`: APPROX 0. CHOICE 8 and VALUE 1, each read: labels ("the three points", "the three objects"); the data of round four's members ("one zero surface", "two places" of the toroidal member); numbers the mathematics produces ("at one place": the initial data of the equation ψ″ = −4πGρ; "two values" of Δq on a level: what forces f′ = −1; "near t = 0" in a statement); and "three places" of a 50-digit sample check in u2, which is a recomputation, not load bearing (the general statement is the Lean of `laplacian_along_normal_offset`).
