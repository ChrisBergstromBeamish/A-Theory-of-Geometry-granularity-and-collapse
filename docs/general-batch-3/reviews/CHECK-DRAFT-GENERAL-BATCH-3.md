**State, Sat 5 Dec 2026, 23:46 PST (by `TZ=PST8PDT date`): DONE.** THEORY_COMMON read (its read-first list as the message carries it: the physics rules, the premise rule, the proof gate G1 to G10, the framing block); GR_PROMPT.md read (section 4, A3.1 to A3.4: no card of this batch uses conservation; C2 uses a clock rate only as a named function q, and its reading q = f/γ is `moving_observer_reads`', Claude's, not drafted; C3 and C5 rest on local special relativity, AS-L). Read: the brief (SERIES_WAVE_1 COMMON and "Added 21:36"), the model brief `specs\CHECK-DRAFTS_2026-12-04_MESSAGES.md`, the model report `docs\general-batch-2\reviews\CHECK-DRAFT-GENERAL-BATCH-2.md`, the deriver's task and the message (its task, its proof gate, its three specification texts, compared line by line with the files on disk), the three SPECs whole, `docs\object-geometry\SPEC.md` (header, G-f′, c6, G8), the draft whole (2,589 lines), `DRAFT_REPLY.md` whole, Codex's partial file at its card statements, the published MX page at its "Colour" and table lines (505 to 594), and in the Lean roots the library statements named below (about 600 KB in all). **Headline.** My copy compiles: exit 0, 107 declarations, every one on `propext`, `Classical.choice`, `Quot.sound` only, no other line of output; my copy with my eight statements K1 to K4b added compiles the same way (115 axiom lines, all standard) and replays in `leanchecker` with exit 0; the draft compiles the same way against the canonical root `patterns` (run 3). **Verdicts on the 107 declarations: 98 AGREE, 9 AGREE AFTER CORRECTION, 0 DOES NOT AGREE;** of the reply's claims, one reason does not agree (item 3, D4). **"Zero GAPs and zero STOPs" holds:** no `sorry`, no axiom, every card at its specification's full strength or stronger, a member built for every class (K3b for MIX c6, whose hypotheses are not obviously joint). **The five claims:** (1) MIX c1's GAP is closed: `Peano.peano_exists` is Peano's local existence theorem for every continuous time-dependent field on every finite-dimensional real normed space, with no Lipschitz condition and no compact domain, on the three standard axioms; c1's state space (ℝ² × ℝ² per mode) is finite-dimensional, so it is exactly what c1 needs. (2) HAND C5 (i) as first written is false, and more widely than the reply says: it holds on the eigenspace exactly at unit vectors (K1c); the corrected form with ‖u‖² is true, and its strongest form needs neither N² = 1 nor λ = ±1 (K1, K1b). (3) The strengthenings of C2, C3, C9, c2, c6 and INERTIA c2 are each proved and each contains what the SPEC asks. (4) MIX c6's Z_C row is labelled as resting on named inputs and claims nothing beyond them; its definition is in fact on file (MX lines 554 to 558), and K3 derives the two inputs from it. (5) C2's q and C3's change of frame enter only as named objects, except that C3's `det P = 1` carries the energy–momentum relation unnamed (D3). **Findings:** C3 does not carry 3.4's "an observer who overtakes reverses h", which needs only a change along one line (K2), not C4 as the reply says (D4, H2); c1's EQP4 test puts the two terms in two modes and needs λ C¹ (K4 gives the card's form, D6); C9's card rests on one unformalized identification (an empty derivation, D8); the reply's G8 "W = 0" is 6 (D9); the drafted INERTIA c2 is the K_I instance of `object-geometry` c6 (ii), plus a current clause c6 does not yet carry (O1). Next: the project manager.

# CHECK-DRAFT-GENERAL-BATCH-3: the independent check of the draft of sixteen general cards of three specifications

## 0. What was checked, and how

- **The draft:** `docs\general-batch-3\codex_draft\GeneralBatch3.lean`, SHA-256 `59e1055c…715345`, the hash the reply prints; 2,589 lines; 107 theorems and lemmas, each with a `#print axioms` line (checked by name: no theorem or lemma lacks one). No `sorry`, `axiom`, `native_decide`, `set_option` or `implemented_by` in the file. Who wrote it: Codex began it (`GeneralBatch3.partial_codex.lean`, 1,625 lines, one `sorry` at `local_peano`); a Claude agent finished it (the reply's section 4 lists what was kept, fixed, rewritten, new and dropped). I read the partial file at every card statement the reply says was changed; its account is right (for example Codex's C3 assumed `cosh η = H/E` and `sinh η = k/E` as hypotheses, its C1 took `p = ρ • n` labelled P7, its C9 had one axis and diagonal values).
- **Compiled (run 1):** a byte-for-byte copy in `LEAN\patterns_codex2\check_general_batch_3\GeneralBatch3.lean`, with `lake env lean` run from `LEAN\patterns_codex2\` (the root the drafter used; its `ParticlePatterns.Handedness`, `Patterns.Analysis.{Spectra,Electric,Flavour}` and `Patterns.Finite.Algebra` are built there). 26 s, exit 0, output `run1_output.txt`: the 107 axiom lines and nothing else. Free memory 15.2 GB before the run; no `lake build`; one Lean run of mine at a time (a `lean` program seen running during my runs was another agent's, `batch4_claude`, not mine).
- **The checker's statements (run 2):** `GeneralBatch3Check.lean` = the draft + `k_block.lean` (K1 to K4b, section 7's statements are cited from there), compiled the same way: exit 0, 115 axiom lines, all standard (`check_run2.txt`; only deprecation warnings in my own lines).
- **Kernel replay:** `GeneralBatch3Check.lean` compiled to an olean inside my folder (`oleans\`, 148 s), then `leanchecker check_general_batch_3.GeneralBatch3Check` with my folder put first on `LEAN_PATH`: exit 0 in 23 s, no output (`leanchecker_run.txt`). Negative control: the same command on a module name that does not exist exits 1, "Could not find any oleans" (`leanchecker_negative_control.txt`), so the replay did find and check the module.
- **Against the canonical root (run 3):** the same copy with `lake -d LEAN\patterns env lean`, run from `LEAN\patterns_codex2\` (read only; nothing written in `patterns`): 25 s, exit 0, the same 107 axiom lines, all standard, nothing else (`run3_patterns_root.txt`). So the draft also stands on `patterns`' current `Handedness` module (built 23:06 today).
- **One difference between the roots, checked:** `patterns_codex2`'s `ParticlePatterns\Handedness.lean` is the 1 December copy (18,779 bytes); `patterns`' was rewritten at 22:02 today (24,206 bytes, now importing `CollapseFromObservation.ConservationAxiom`). Every declaration the draft uses from it (`clock_rephase`, `quarter`, `quarter_ne_zero`, `quarter_conjugation`) has the same statement in both; `Targets.lean` (T2, T4) and `AntiParityDecide.lean` (`phaseFactor`) are identical files; `Spectra`, `Electric`, `Flavour`, `Finite\Algebra` are identical files.
- **Recomputation:** `recompute.py` (sympy exact; mpmath at 60 digits; 26 checks, 0 FAIL; `recompute_output.txt`): C9's coefficient is 1/J for every J (symbolic) and at every 2J = 2 to 40, and ⟨T⟩ = ⟨σ_e⟩ = ⟨J⟩/J on random symmetric states of n = 2 to 10 doublets; C3's example H = 5, E = 3, k = 4 (det P = 1, η = ln 3, cosh η = 5/3, tanh η = 4/5); K2's example (r = −2 ln 3 gives k′ = 4 along −n, H′ = 5); C5 (iv) and the four shares (symbolic); c2's energy μA²Ω² and J = J₀ cos 2θ (symbolic); B_Q = (1 + i)/4 and its reversed loop; K3 on 200 random inputs; c5 on 100 random families with real A_j of either sign; c7 (i) on 100 random tables that are not unitary; c7 (ii) on 50 random unitary two-by-two tables; c7 (iii)'s value −1 for N = 3 to 12; Im(b₀b̄₁) = −√3/18 exactly; the 2n zeros on one turn for n = 1 to 8.
- **The specifications against the message (one line):** no card of this batch changed; the changes after the message (22:27) are `attr-handedness`'s A9 line, `attr-mixing` 3.2 (now "held by `space-flavour`") and two gate-table notes (queue F2), and `space-inertia`'s c2, 3.11, G8 and list (c), which now cite `object-geometry` c6 `circle_modes_general` as the holder of c2 (23:01 and 23:26 PST), with the same instance statement the message carried; the message masked local paths as `<>`, the files print them.
- **Files the reply cites:** the task, the message, the partial file, and the two Lean roots (`patterns_codex2`, read; `batch3_claude\`, the drafter's working folder). No Downloads folder.

Gate column: G = a new general statement (a card or a general corollary), St = a step inside a card's proof, I = an instance (a substitution with no fixed number, or a re-pointed library statement), W = a test with fixed numbers (each waits for the author's yes by name before it enters a document; HAND d4, MIX d2), F = the false case of a statement as first written.

## 1. `attr-handedness` (HAND): C5a, C1, C2, C3, C5, C6, C8, C9

### 1a. Verdicts, with the class each is shown for

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `exp_involution` | C5a | every complex Banach algebra, every N with N² = 1, every complex z | G | AGREE |
| `bloch_eq`, `dot_self_three`, `dot_self_pos`, `unitDir_sq`, `dot_orth`, `handed_core` | C1 | every doublet, every vector in three distance coordinates, every orthogonal R | St | AGREE |
| `handed_reading` | C1 | every unit doublet u (u†u = 1), every Q > 0, every S with S_i = (Q/2)u†σ_iu (P4), every p ≠ 0, every R with RᵀR = 1, every S′ = (det R)RS (P13): N² = 1, N† = N, tr N = 0, u†Nu = (2/Q)S·p̂ ∈ [−1, 1], ±1 each an eigenvalue; Rp ≠ 0, (Rp)^ = Rp̂, h′ = (det R)h | G, the card whole | AGREE |
| `one_phase_on_any_clock` | C2 | every q continuous on the whole real line, every real ω, every u₀ ∈ ℂ², every history u defined at every real time: (u(0) = u₀ and u′ = −iωqu at every t) ⟺ u(t) = e^{−iω∫₀ᵗq}u₀ at every t | G, stronger (the converse added) | AGREE AFTER CORRECTION (D11) |
| `HandBoost.generator_pairs`, `generator_examples`, `push_det`, `root_det`, `W_special`, `W_comp`, `axisExp_add`, `axisExp_pos`, `axisExp_root`, `axisExp_collinear`, `momentum_det` | C3 | every triple of complex two-by-two matrices; every A, B, every positive semidefinite P of determinant 1; every Hermitian axis and every rapidity of either sign | St | AGREE |
| `HandBoost.two_boost_actions` | C3 | (i) every K : Fin 3 → Mat₂(ℂ): both bracket systems ⟺ ∃ s ∈ {1, −1}, K_i = s(i/2)σ_i; (ii) every unit axis n, every H > 0, E > 0 and real k with det P = 1: η = arsinh(k/E) has cosh η = H/E, sinh η = k/E, tanh η = k/H, P is positive definite, P = exp(ηN), P^{1/2} = exp(ηN/2); for every A with det A = 1 and P′ = APA†, W(A, p) ∈ SU(2) and W(BA, p) = W(B, Ap)W(A, p) for every B; W = 1 for every A = exp(rN/2), r of either sign | G, stronger (the converse of (i); η constructed from the card's own hypotheses; k of either sign) | AGREE AFTER CORRECTION (D3, D4) |
| `boost_norm`, `share_formula`, `HandResponse.intensity_formula`, `gain_disk`, `total_zero`, `beta_complement`, `response_formula`, `ppar_formula`, `response_rigidity`, `family_rigidity` | C5 | every involution and eigenvector with λ = ±1 and every real t; every pair of vectors in every complex inner-product space; every nondegenerate interval of speeds in [0, 1] | St | AGREE |
| `boosted_shares` | C5 | every involution N on a complex Banach space WITH a unit eigenvector of each sign, every real η, s = ±1: (i) every eigenvector u (λ = ±1): ‖exp(sηN/2)u‖² = e^{sλη}‖u‖², the unpolarized shares (1 ± s tanh η)/2; (ii) every v₋, v₊ not both zero in every complex inner-product space: P∥ = Gβ/(1 + b√(1 − β²)) at every rapidity, G² + b² ≤ 1, P∥ = −β on a nondegenerate interval of speeds ⟺ G = −1, b = 0; (iii) every a₊, a₋, F: W(±) = \|F\|²\|a_±\|², so \|a₊\| = \|a₋\| ⟹ W(h) = W(−h); (iv) every ε ∈ (0, 1] | G, the card at full strength on its class (η of either sign; v± in any inner-product space), with (i) corrected | AGREE AFTER CORRECTION (D1) |
| `boosted_norm_false_at_zero` | C5 (i) as first written | every bounded N, every s, l, η: the statement fails (at u = 0) | F | AGREE AFTER CORRECTION (D2) |
| `time_lifts_general` | C6 | every complex w, every k ≠ 0, every real t: the two lifts give phaseFactor w 1 (−t), −k ≠ k, and the forward lift keeps the phase | G, stronger (the forward lift added) | AGREE |
| `mirror_form_general` | C8 | every type Λ (not only a finite one) with an involution, every W : {±1} × Λ → ℝ | G, stronger | AGREE (word: D10) |
| `Wu.slotOp_relabel`, `expect_slot_symm`, `symmetric_density`, `expect_smul`, `expect_add`, `expect_sum` | C9 | every n, every permutation, every one-slot operator, every density invariant under relabelling | St | AGREE |
| `wu_from_polarization` | C9 | every n ≥ 2 (n = 2J: every integer and half-integer J ≥ 1, derived from e ≠ l), every matrix ρ on n doublets invariant under every relabelling of the slots (P14(b)'s formal content; it contains every density of the slot-symmetric states), every one-slot operator O_a, every reading of the stated form (P15(b)): ⟨T_a⟩ = ⟨σ_{e,a}⟩ = ⟨J_a⟩/J; the coefficient [J(J+1) + 2 − J_f(J_f+1)]/(2J(J+1)) = 1/J; b_Wu = P∥, unique when ⟨J⟩ ≠ 0 | G on the realization; the card's abstract multiplet rests on an unformalized identification | AGREE AFTER CORRECTION (D8) |
| `exponential_tests` | C5a test | every N with N² = 1, every s, η, t | I | AGREE |
| `handed_orientations` | C1 test | every orthogonal R: det R = −1 reverses h, det R = 1 keeps it | I (wider than the test) | AGREE |
| `constant_clock` | C2 test | every constant rate q (the card's test q = f/γ is Claude's) | I | AGREE |
| `HandBoost.opposite_generator_test`, `HandBoost.collinear_test` | C3 tests | s = ±1; every unit axis, every H, E, k with det P = 1, every r | I | AGREE |
| `negative_branch` | C5 test | s = −1, every η, every involution with unit eigenvectors of both signs: P∥ = −tanh η | I | AGREE |
| `quarter_lifts`, `continued_step_instance` | C6 tests | k = ±i: HAND-1's `time_lifts`; T2 at every w, t, d > 0 (HAND-1's `continued_step`) | I | AGREE |
| `two_bin_form` | C8 test | Λ = {±1}: HAND-1's target T4 itself | I | AGREE |
| `wu_five` | C9 test | J = 5, J_f = 4 (ten doublets): factor 1/5 | W (d4: the cobalt-60 numbers) | AGREE (D9) |

**Each card at full strength?** C5a, C1, C6, C8: yes, word for word or wider. C2: yes, on histories at every real time (the card names no interval; D11 says so). C3: yes; its Out omits 3.4's "an observer who overtakes reverses h", which the draft rightly did not add, but the reply's reason is not exact (D4; K2 proves it along one line). C5: yes, after the correction of (i); the conjunction gives clause (i) only for involutions that have unit eigenvectors of both signs (true of every N = p̂·σ, C1), while `boost_norm` carries (i) for every involution (D1). C9: yes on the realization, at every density and every component; the card's statement on the abstract J multiplet rests on the identification of that multiplet with the slot-symmetric states (D8).

**Members of each class.** Obvious for C5a (N = σ_z), C1 (u = (1, 0), Q = 2, p = e₃, R = −1; S and S′ defined by the two named equations), C2 (q = 1), C3 (n = e₃, H = 5, E = 3, k = 4, recomputed; A = 1), C5 (ℂ², N = σ_z, u₊ = e₀, u₋ = e₁; V = ℂ, v₋ = 0, v₊ = 1; ε = 1), C6, C8, C9 (n = 2, ρ = ψψ† for ψ = |↑↑⟩, slot-symmetric, ⟨J_z⟩ = 1).

### 1b. The claim "HAND C5 (i) is false for the zero eigenvector"

- **The counterexample is right.** `boosted_norm_false_at_zero`: u = 0 satisfies N u = λu for every λ and gives 0 ≠ e^{sλη}. Read and compiled.
- **It is wider than the reply says.** K1c (proved): on the λ eigenspace, ‖exp(sηN/2)u‖² = e^{sλη} holds exactly when ‖u‖ = 1. So every eigenvector of norm other than 1 is a counterexample (2u₊ gives 4e^{sη}, recomputed), and the statement as first written is true exactly on unit eigenvectors, which is what 3.5 means (the unit doublet of 3.1).
- **Is the corrected form the strongest true statement?** It is true and it is the right correction of the card (it covers every vector of the eigenspace, zero included, every real η, both s). It is not the strongest: K1 and K1b (proved) show that for EVERY bounded operator N on a complex Banach space, every complex c and every u with Nu = cu, exp(zN)u = e^{zc}u; so ‖exp(sηN/2)u‖² = e^{slη}‖u‖² for every real l, with neither N² = 1 nor l = ±1. Inside the card's class (N = p̂·σ, an involution) the two forms say the same, because an eigenvector of an involution is zero or has λ = ±1; the draft's hypothesis l = ±1 is therefore harmless but not needed (D2).

### 1c. Premise table and law list

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| P4: the rotation charge S_i = (Q/2)u†σ_iu (spin M1, A1 to A4; DEF S-1) | `hP4`, C1 | UNTRACED | right |
| P7: the centre momentum p | the input `p`, C1 | UNTRACED | right |
| P13: the mirror's lift S ↦ (det R)RS | `hP13`, C1 | UNTRACED | right |
| The centre's proper-time action u′ = −iω₀qu (spin G2) | left side of C2's equivalence | UNTRACED | right |
| q = f/γ | nowhere: q is a named continuous function | Claude's (general relativity) | right |
| The brackets read as the algebra of changes of observer; P′ = APA†; A ∈ SL(2,ℂ) (P6) | C3 (i), `hP6`, `hA` | IMPORT P6 | right; but the definition of `W` carries P ↦ APA† in every clause, not only where `hP6` is named, and `det P = 1` read as H² = C²\|p\|² + E_rest² is the energy–momentum relation, unnamed: both part of P6's IMPORT (D3) |
| M1: the doublet on which W acts | reading of W | UNTRACED | right |
| The squared norms as event shares (settled entry 2a) with P15(b) | C5 | settled; UNTRACED | right |
| P15(c): the electron response used for a neutrino | C5 (iv) | UNTRACED | right |
| β = tanh η = v/C | C5's reading | IMPORT (AS-L) until C4 | right |
| JOINT-CLOCK | C6 | UNTRACED | right |
| LEADING-CP | C8 (the left side) | UNTRACED | right |
| P14(b): the channel in the J multiplet of J_f ⊗ 1; the nuclear spins | `hP14b`, C9 | UNTRACED; IMPORT | right; its formal content is relabelling invariance of ρ, which P14(b) gives only through the identification of D8 |
| P15(b): the electron's reading 1 + P∥⟨σ_e⟩·d | `hRead`, C9 | UNTRACED | right |
| The J multiplet of J_f ⊗ 1 = the symmetric states of 2J doublets, J_f on 2J − 2 slots, T on {e, l} | C9 | "standard mathematics, used and not formalized" | mathematics, true (the stretched multiplet of J_f ⊗ 1 has multiplicity one and is Sym^{2J}); an empty derivation in Lean (D8) |

**Law list.** Local special relativity in every direction (AS-L; IMPORT until C4): C3's reading and C5's β = v/C, as the SPEC says. Nothing else. General relativity's premise touched: its local clause A2, through P6, as the SPEC's block on established physics states; the step by which it merges the observers' values into one boundary is not touched.

## 2. `attr-mixing` (MIX): c1 to c7

### 2a. Peano's theorem (claim 1), line by line

**The statement** (lines 73 to 75): for every real normed space E with `[FiniteDimensional ℝ E]`, every F : ℝ → E → E with (t, x) ↦ F t x jointly continuous, every t₀ and x₀: ∃ z, z(t₀) = x₀ and z′(u) = F(u, z(u)) at every u in a neighbourhood of t₀ (a two-sided derivative on an open interval). This is Peano's local existence theorem at full strength for finite dimension: no Lipschitz condition, no bound, no compact domain (F is given on all of ℝ × E), no uniqueness claimed.

**The proof, step by step (lines 76 to 249), checked against the Mathlib statements it calls:**
1. ℝ × E finite-dimensional ⟹ E proper; K = [t₀ − 1, t₀ + 1] × B̄(x₀, 1) compact, so F is bounded there by C; M = max(C, 0) + 1 (lines 76 to 85).
2. G = trunc_M ∘ F, where trunc_M(v) = (M/max(M, ‖v‖))v: continuous, ‖G‖ ≤ M everywhere, G = F on K (`trunc_continuous`, `trunc_norm_le`, `trunc_eq`, lines 39 to 63, 86 to 90).
3. `Continuous.exists_contDiff_approx` (Mathlib, `Geometry\Manifold\SmoothApprox.lean` line 129; its hypotheses: a finite-dimensional domain, here ℝ × E, and any codomain): C¹ g_m with dist(g_m, G) < 1/(m + 1) everywhere; so ‖g_m‖ ≤ L = M + 1 (lines 91 to 110).
4. Window h = 1/(2L): each g_m is Lipschitz on the compact convex [t₀ − 2h, t₀ + 2h] × B̄(x₀, 1) (`ContDiffOn.exists_lipschitzOnWith`), so `IsPicardLindelof` holds with a = 1, r = 0, bound L, and L·2h = 1 ≤ a − r (its four fields, checked against `Analysis\ODE\PicardLindelof.lean` line 79); a solution α_m on the common window with α_m(t₀) = x₀ (lines 111 to 138).
5. ‖α_m(s) − α_m(s′)‖ ≤ L\|s − s′\| (mean value bound), so every α_m stays in B̄(x₀, 1) and the family is equicontinuous (lines 139 to 180).
6. `BoundedContinuousFunction.arzela_ascoli` (values in the compact ball) gives a uniformly convergent subsequence on I = [t₀ − h, t₀ + h], with limit X (lines 156 to 192).
7. Each α_m(t) = x₀ + ∫_{t₀}^{t} g_m(s, α_m(s)) ds (fundamental theorem); dominated convergence with the constant bound L, and g_{φ(m)}(s, α_{φ(m)}(s)) → G(s, X(s)) (uniform approximation plus continuity of G), give X(t) = x₀ + ∫ G(s, X(s)) ds on I (lines 193 to 232).
8. X stays in the closed ball; for t inside I, (t, X(t)) ∈ K (h ≤ ¼), so G(t, X(t)) = F(t, X(t)); the derivative of the integral of the continuous integrand gives X′(t) = F(t, X(t)) on the open interval (lines 233 to 249).

**What it hides.** Nothing beyond finite dimension. The Lipschitz constants and the compact sets appear only inside the proof, for the smooth approximations, never as hypotheses. Finite dimension is necessary for Peano's theorem in general, and every member of c1's class has it: each mode's state is (X_n, P_n) ∈ ℝ² × ℝ², a four-dimensional space (`Modes.peano_local_existence` is the instance at E = ℝ⁴). **Axioms:** `propext`, `Classical.choice`, `Quot.sound` only (runs 1 and 2), and the module replays in `leanchecker`.

**Is it what c1 needs?** c1's step (2) needs, at every time t and every choice of states q_n, a motion of the whole system through (q_n) at t. The draft proves the field (t, x) ↦ (∂H_n/∂P, −∂H_n/∂X) of a jointly C¹ generator continuous (the parametric derivative of a C¹ function of (t, x)), applies Peano mode by mode (the modes do not interact: the generator is a sum), and joins the modes (`through`, lines 1409 to 1418). That is exactly the existence c1 uses; nothing more is needed and nothing is assumed.

### 2b. Verdicts, with the class each is shown for

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `Peano.trunc_continuous`, `trunc_norm_le`, `trunc_eq` | c1 (Peano) | every real normed space, every M > 0 | St | AGREE |
| `Peano.peano_exists` | c1 (Peano) | as 2a | G (a general theorem of mathematics; not a card) | AGREE |
| `Modes.peano_local_existence` | c1 | E = ℝ⁴ | I | AGREE |
| `Modes.hasDerivAt_J`, `isolate_modal_rates` | c1 | every differentiable curve in ℝ⁴; every finite index set and family of fields | St | AGREE |
| `Modes.separable_motion_keeps_each_circulation` | c1 | every finite set of modes, every family of generators H_n(t, X_n, P_n) each jointly C¹, under the hypothesis that d(Σ_nJ_n)/dt = 0 at t along every motion of the system near t, for every t: (i) the rate of every J_n vanishes at every state and time; (ii) dJ_n/dt = 0 at t along every curve whose derivative at t is the motion's; (iii) J_n is constant along every motion of its mode at every real time | G, stronger than the card's Out (the rate vanishes at every state, not only along motions) | AGREE AFTER CORRECTION (D5, D12) |
| `Modes.energy_eq_modeEnergy` | c2 | every μ ≠ 0, Ω, every state: the draft's energy and J are the library's `modeEnergy` and `modeJ` at V = P/μ | St | AGREE |
| `Modes.fixed_energy_path_to_partner` | c2 | every finite set of modes, every μ_n ≠ 0 (one per mode), every real A_n, Ω_n, every s_n with s_n² = 1, every real θ: E_n(θ) = E_n(0) = μ_nA_n²Ω_n², J_n(θ) = J_n(0) cos 2θ, the path starts at h and reaches Dh at π/2, the total is (ΣJ_n(0)) cos 2θ | G, stronger (the card has one μ > 0, Ω_n, A_n > 0, θ ∈ [0, π/2]) | AGREE |
| `Modes.square_relation`, `cos_independent`, `neutral_at_every_time_iff_all` | c3 | every finite set of real frequencies; every real a | St | AGREE |
| `Modes.neutral_at_every_time_iff` | c3 | every finite tuple r_n, every real f_n: (∀t, Σr_n cos(f_nt) = 0) ⟺ ∀w ≥ 0, Σ_{\|f_n\|=w} r_n = 0 | G, the card word for word | AGREE |
| `Modes.generator_apply`, `exists_motion`, `component_derivs`, `modeJ_deriv`, `symmetric_total_torque`, `total_constant`, `mode_constant_iff` | c4 | every finite mode set, every real K (symmetric where used), every motion | St | AGREE |
| `Modes.uniform_coupling_keeps_total` | c4 | every finite mode set, every real symmetric K, the same on both value directions: ΣJ_n constant on every motion; (∀n, J_n constant on every motion) ⟺ K_nk = 0 for n ≠ k | G, the card word for word | AGREE |
| `Modes.free_oscillator_test`, `Modes.lambdaJ_test` | c1 test | every μ, Ω, state; every λ (any time dependence), t, state | St | AGREE |
| `Modes.oscillator_and_lambdaJ_instance` | c1 test | every μ, Ω, every C¹ λ: two modes, one free, one with generator λ(t)J alone | I | AGREE AFTER CORRECTION (D6) |
| `Modes.neutral_meson_paths`, `Modes.neutral_meson_rates` | c2, c3 tests | the K⁰, B_d, B_s tuples times every J_* (AS-P11); every j ≠ 0 and rates | W | AGREE (D9) |
| `Modes.opposite_pair_frequency_test` | c3 | every a ≠ 0, p, q | I | AGREE |
| `Modes.two_mode_circulation_instance` | c4 test | K = (5/2, 3/2; 3/2, 5/2): the library's `two_mode_circulation_conserved`, the same statement and binders, re-pointed | W (a SPECIFIC library row re-pointed, a8) | AGREE |
| `pairDifference`, `cis_pair` | c5 | every finite linearly ordered index, every family with equal diagonal intensities | St | AGREE |
| `odd_phase_difference` | c5 | every finite family of routes, every real A_j (of either sign), every δ_j, φ_j | G, stronger (the card has A_j ≥ 0) | AGREE |
| `overlap_swap`, `unit_profiles_every_argument` | c6 (ii) | every two profiles; every ψ: three UNIT profiles on two modes with arg B_Q = ψ ⟺ ψ ∈ (−π, π] | St | AGREE |
| `partner_and_exchange_table` | c6 (i), (ii) | every type of inputs, every finite index sets, every carrier functions and partner operation D meeting the named hypotheses (P07, P09, P10, P02, AS-P11's D; the Z_C quadratures as named inputs): the five rows for every input; and (ii) | G, stronger in (ii) (unit profiles) | AGREE AFTER CORRECTION (D7) |
| `pair_reverse_identity` | c7 | every finite band, coefficients and rates | St | AGREE |
| `reverse_difference_identity` | c7 (i) | every finite band, EVERY table U (not only unitary), every rows α, β (not only distinct), every rates (not only distinct), every τ | G, stronger | AGREE |
| `reverse_difference_two_modes` | c7 (ii) | every unitary two-by-two table, β ≠ α, every rates, τ: Σb_m = 0 and the difference is 0 | G | AGREE |
| `fourier_direction`, `fourier_conj`, `fourier_unitary`, `fourier_coeff_row`, `fourier_coeff_exp`, `fourier_disparity` | c7 (iii) | every N ≥ 1 (unitary); every N, d with N ∤ 2d, Ω ≠ 0 | St | AGREE |
| `reverse_difference_fourier` | c7 (iii) | every N ≥ 3, every Ω ≠ 0, ω_m = (m + 1)Ω: the N-point table is unitary and the difference of rows 0, 1 is −1 at some τ | G | AGREE |
| `fourier_n3_pair` | c7 test | N = 3: Im(b₀b̄₁) = −√3/18 (recomputed exactly) | W (d2) | AGREE (D9) |
| `odd_phase_two_route_test` | c5 test | two routes, every A, δ, φ: MX §13's boxed line | I | AGREE |
| `closed_product_unit_test` | c6 test | B_Q = (1 + i)/4 (recomputed exactly) | W (d2) | AGREE (D9) |

**Each card at full strength?** Yes for c2 to c5 and c7 (wider than the cards). c1: yes, on the reading of "motion" as a solution near each time, which is the reading under which step (2) is available; under the reading "a solution at every real time only", the hypothesis is weaker (it says nothing where no motion at every real time passes through a state, as can happen for a C¹ generator whose motions end in finite time) and the draft does not decide that form (D12). c6 (i), (ii): yes; (iii) is Claude's and is not drafted.

**Members of each class.** c1: `oscillator_and_lambdaJ_instance` and K4b (generators whose total is kept, with nonzero motions). c2 to c5, c7: obvious (any tuple; K = 0; one route; the identity table). **c6, not obvious, built: K3b** (proved): on the type of (charge, colour, spin, timing) profiles with D the conjugation on charge, the swap of the two colour directions, the identity on spin and timing, and Z_C from its definition, every hypothesis of `partner_and_exchange_table` is met, and at the colour profile (1, 0) Z = 1 + i while its partner image is 1 − i: the class has a member on which the Z_C row is not empty.

### 2c. MIX c6's colour-contrast row (claim 4)

- **Labelled so?** Yes. The docstring (lines 1994 to 2002) names `hP09` (Z_C given by two real quadratures, each symmetric in its inputs) and `hAS` (D keeps the even quadrature and reverses the odd one) as UNTRACED inputs, and says "its row is carried by the named inputs `hP09` and `hAS`, not by a definition". The reply's section 1 says the same.
- **Nothing claimed beyond them?** Right: the row's two conclusions, Z(Dx, Dy) = conj Z(x, y) and Z(y, x) = Z(x, y), are exactly what the two inputs give, by one line of algebra; nothing else about Z_C is stated.
- **But the definition is on file.** MX (the published page the SPEC names as its source), section "Colour", lines 554 to 558: "Let d_± be the contributions from the two directions to the normalized pairing. Then Z_C = (\|d₊\|² + \|d₋\|²) + i(\|d₊\|² − \|d₋\|²). Reflection exchanges d₊, d₋, so it conjugates Z_C. Exchanging the two input profiles conjugates each d_±, leaving Z_C unchanged. Taking this directional contrast as a transition quadrature is an assumption of the example." The message did not carry this formula (the SPEC lists Z_C only by name in its Definitions row), and the task forbade the drafter other files, so the named inputs were the drafter's right course. **K3 (proved)** derives both inputs from this definition, for every marked reflection S (an involution), every set of indices of one direction and every real coefficient per index kept by S (MX's D_C carries the coefficients Mω_m², and ω_{−m}² = ω_m²). So the row is carried by a DEFINITION on file, and the one premise left is MX's own: its use as a transition quadrature (UNTRACED, "an assumption of the example"). D7 and M1 put this into the draft and the SPEC.
- The other four rows match MX's table (lines 575 to 581) row for row, with D as MX's "companion's partner operation": conjugation of the charge plane (MX line 536), the marked reflection S on colour (line 548), the identity on spin (line 564) and on the flavour wave (line 573); the timing row's form conj(T^{(x)})T^{(y)} is MX's "ordered comparison" (line 573).

### 2d. Premise table and law list

| Premise | Where used | Draft's label | Audit |
|---|---|---|---|
| P07 with EQP4: J_n as signed circulation, ΣJ_n as the kept total | c1 (`total`), c2 to c4 readings | UNTRACED | right |
| A motion of G = Hamilton's equations of G | c1 (`canonical`) | "mathematics" | as a definition of "motion" in the theorem, mathematics; READ as how the charge modes move, it is P07 with EQP4 (UNTRACED): D5 |
| P08 / AS-P11's partner operation (Dh) | c2's reading | UNTRACED | right |
| The tuple as charge values; the rates | c3 | UNTRACED; rates IMPORT | right |
| K on P07's carrier | c4 | UNTRACED; "no construction has such a K" | right |
| P11 (two routes, signed filters), P12 (registration) | c5's reading | UNTRACED | right |
| P07, P09, P10, P02 carriers; AS-P11's partner operation | c6 | UNTRACED | right |
| Z_C's two quadratures and their behaviour | c6 (`hP09`'s Z clauses, `hAS`'s last two) | UNTRACED, as "P09" and "AS-P11" | they are consequences of Z_C's DEFINITION on file (MX 554 to 558; K3); the use as a transition quadrature is UNTRACED (MX's own words): D7 |
| P02 to P04: amplitudes and squared moduli as shares | c7's reading | UNTRACED | right |
| AS-P11's meson tuples | c2, c3 tests | UNTRACED | right |

**Law list.** None. CS-P11 is not used (it bears on 3.2 only, now held by `space-flavour`). No premise of general relativity is used.

## 3. `space-inertia` (INERTIA): c2 `circle_profiles_any_phase`

| Declaration | Card | The class, in words | Gate | Verdict |
|---|---|---|---|---|
| `circleSin_shift`, `circleCS`, `circle_core`, `circle_nodes_interval`, `circle_node_injective` | c2 | every n, m ≥ 1, every phase a | St | AGREE |
| `circle_profiles_any_phase` | c2 | every n, m ≥ 1, every θ₀ ∈ ℝ, φ_n = √2 cos n(θ − θ₀), its sine partner, dθ/2π on one turn: ⟨φ_n, φ_m⟩ = δ_nm; the same for the sine partners; cosine–sine 0; ∫φ_nφ_n′ = 0; φ_n = 0 exactly at θ₀ + (2j + 1)π/(2n), j ∈ ℤ; on [θ₀, θ₀ + 2π) exactly at the 2n points j = 0, …, 2n − 1, which are distinct | the card whole, stronger (the zero set on the line, distinctness); now the K_I instance of `object-geometry` c6 (ii) | AGREE AFTER CORRECTION (D13) |
| `profiles_orthogonal_instance` | c2 test | θ₀ = 0, every n (n = 0 directly): the library's `Spectra.profiles_orthogonal`, re-pointed | I | AGREE |

**Is the drafted c2 an instance of `object-geometry` c6?** Yes, of c6 (ii), at V = ℝ (one component, v = 1); κ, ν and F do not enter, because (ii) is a statement about the profiles in θ, which none of them changes. Two of its clauses are not in c6 (ii) as written: the zero mean angular current ∫φ_nφ_n′dθ = 0 (`space-inertia` closes I.MODE.current with it) and the distinctness of the 2n zeros. So the drafted c2 is c6 (ii)'s instance plus a remainder, until c6 (ii) carries both (O1). c6 (i), (iii), (iv), (v) are not in the draft and were not asked of it. The SPEC that holds c6 was written at 22:31 and its c2 citation at 23:01 and 23:26, after the message (22:27); the draft could not cite it.

**Premises.** The Form of K_I (IP1, IP2, IP4: UNTRACED, selected) names the class only; nothing is used. **Law list:** none. **Member:** obvious (n = m = 1, θ₀ = 0).

## 4. The reply's claims

| Claim | Verdict |
|---|---|
| "GAP: none. STOP: none." | AGREE (no `sorry`; no STOP was needed: nothing reframes or refutes a statement of the theory) |
| "`Peano.peano_exists` proves Peano's theorem for every finite-dimensional real normed space, in five steps … It is pure mathematics with standard axioms only. c1 is proved unconditionally." | AGREE (2a; my compile and the kernel replay) |
| "One statement false as written (HAND C5 (i)) … `u_λ = 0` … This corrects the In list, not the physics." | AGREE AFTER CORRECTION: the statement fails at every non-unit eigenvector and holds exactly at unit ones (K1c); the corrected form is true; its strongest form needs neither N² = 1 nor λ = ±1 (K1, K1b) (D2) |
| Item 1: "Neither the message nor the Lean roots define `Z_C`" | AGREE for the message and the roots; the definition is on file in MX lines 554 to 558, and K3 derives the two inputs from it (D7) |
| Item 2: C9's identification "standard mathematics … used here and not formalized" | AGREE that it is true mathematics; it is an empty derivation in Lean, on which the card's abstract form rests (D8) |
| Item 3: "an observer who overtakes reverses h … rests on the change of frame in every direction, which is C4" | DOES NOT AGREE with the reason (the omission itself is right: the card's Out does not ask it). The statement is along ONE line: K2 (proved) gives, for A = exp(rN/2) with η + r < 0, the changed momentum on axis −n, W = 1, and h′ = −h on every doublet; it needs P6 along one line only (SR-1's line), not C4 (D4, H2) |
| "Watering down: none. Each card is stated at the specification's strength or stronger." | AGREE (claim 3 below) |
| The strengthenings: C2 an equivalence; C3 (i) an equivalence; C3 (ii) takes the SPEC's own hypotheses and constructs η; C9 for every density and every one-slot operator; c2 for every μ_n ≠ 0, A_n, Ω_n, θ; c5 for every real A_j; c6 (ii) unit profiles; INERTIA c2 the 2n distinct zeros | AGREE, each proved, each containing what the SPEC asks (claim 3, below) |
| Section 2's register and labels | AGREE AFTER CORRECTION (D3, D5, D7) |
| "Local special relativity … C3's reading of the brackets and of P′ = APA† rests on it, and so do C5's β = v/C and (iv)" | AGREE |
| G8: "N = 18 … S = 0; W = 0; T = 0" | AGREE AFTER CORRECTION: N = 18 is right (HAND 8, MIX 9 with c7 in three, INERTIA 1); W = 6, not 0 (D9) |
| Section 3, the prose notes | AGREE, with the C9 note's "This agrees with the projection-theorem coefficient" read as an arithmetic check, not a premise |
| Section 4, what came from Codex | AGREE (spot-checked at every card statement) |
| Section 5, the output | AGREE, line for line, with my run 1 |

**Claim 3, card by card.** C2: the SPEC asks the forward direction (uniqueness); the draft adds existence; proved. C3: the SPEC's In is H, E_rest > 0, det P = 1; the draft takes exactly these and constructs η (Codex's form added two hypotheses), and adds the converse of (i), positivity of P, P = exp(ηN) and tanh η = k/H; proved. C9: the SPEC asks ⟨T⟩ = ⟨J⟩/J on the J multiplet; the draft proves it for every relabelling-invariant matrix, every one-slot operator, every component, which contains every density of the realization; proved (D8 for the abstract form). c2: the SPEC's class (one μ > 0, positive Ω_n, A_n, θ ∈ [0, π/2]) is contained in the draft's; proved. c6: three unit profiles on two modes are a fortiori three profiles; the equivalence with the principal arguments is proved. INERTIA c2: the card's zeros j = 0, …, 2n − 1, with "exactly" on the turn and their distinctness; proved.

## 5. The proof gate, strength, reframing, words

- **G1:** every public declaration names its card or its test. **G2:** `two_mode_circulation_instance` and `profiles_orthogonal_instance` restate library statements on purpose (the SPECs' re-pointing, a8 and the c2 test); nothing else repeats a library statement that I found. **G3:** no general statement carries a number; numbers occur only in the W tests; the smooth approximations inside Peano's proof are a step to an exact statement, not an approximation of a result. **G4:** L does not occur. **G5:** none. **G6:** C2, C3, C9, c2, c5, c6, c7 and INERTIA c2 exceed their cards. **G7:** every step is used; `boosted_norm_false_at_zero` carries a SPEC correction (H1). **G8 (mine):** N = 18 card statements, one general theorem of mathematics (Peano), one false case (F = 1); I = 14 (`exponential_tests`, `handed_orientations`, `constant_clock`, the two C3 tests, `negative_branch`, `quarter_lifts`, `continued_step_instance`, `two_bin_form`, `peano_local_existence`, `oscillator_and_lambdaJ_instance`, `opposite_pair_frequency_test`, `odd_phase_two_route_test`, `profiles_orthogonal_instance`); W = 6 (`wu_five`, `neutral_meson_paths`, `neutral_meson_rates`, `two_mode_circulation_instance`, `fourier_n3_pair`, `closed_product_unit_test`); private steps 67; S = 0, T = 0. **G9, G10:** no physics proof written; this check carries G1 to G9.
- **Nothing weakened; nothing reframed.** No statement is weaker than its card; no UNTRACED premise is relabelled DERIVED; no result is moved behind an added condition (C5's conjunction is the one place a clause carries hypotheses it does not need, D1). Nothing concludes against a statement of the theory.
- **Rule 14:** none of "wrong", "refutes", "contradicts", "disproves" in the prose (`contradiction` at line 845 is a Lean tactic). The C5 docstring's "general counterexample to 'the exports force a preference'" is the SPEC's own 3.5 wording.
- **Full precision:** every number exact (−√3/18, (1 + i)/4, 5/2, 3/2, 1/5, the meson tuples); no physical constant enters.
- **Words:** "two-sign weight" (line 1072); the reply's "diagonal weights" (lines 36, 225) and "at rest" (line 169, for zero initial velocity). "Field" occurs only as a vector field of mathematics in Peano's theorem and in c1's proof: allowed. The header (line 21) calls INERTIA c3 "Claude's, by the division": the SPEC makes it conditional on a1, not Claude's.

## 6. Corrections

### To the draft (id, place, old words, new words, why)

- **D1.** Lines 945 to 957 (`boosted_shares`). Old: "For every involution `N` on a complex Banach space, every `η`, `s = ±1`:". New: "For every involution `N` on a complex Banach space with a unit eigenvector of each sign (every `N = p̂·σ` has both, C1), every `η`, `s = ±1`: … (clause (i) alone holds for every involution and every eigenvector: `boost_norm`; for every bounded `N`: K1b)". In the next edition state (i) as its own theorem (a call of `boost_norm`, or K1b) so that it stands at its whole class. Why: the conjunction's hypotheses `hup`, `hum`, `hnp`, `hnm`, `hv`, `hlh`, `hε` are needed by other clauses, not by (i).
- **D2.** Lines 1031 to 1033 (`boosted_norm_false_at_zero`). Add: "More widely: on the λ eigenspace the statement as first written holds exactly when ‖u_λ‖ = 1 (K1c), so every non-unit eigenvector is a counterexample. The proved form, with ‖u_λ‖², holds for every u_λ in the eigenspace; it needs neither `N² = 1` nor `λ = ±1` (K1b)." Reply section 1, second item: the same sentence after "gives 0". Why: 1b.
- **D3.** Lines 649 to 653 (`two_boost_actions`). Add: "`det P = 1`, read as H² = C²\|p\|² + E_rest², is the energy–momentum relation of local special relativity: part of P6's IMPORT (AS-L, until C4). The definition of `W` carries the congruence P ↦ A P A† (P6, IMPORT) in every clause of (ii), not only where `hP6` names P′." Reply's C3 row: the same. Why: a premise used without its label (T2); C3's change of frame enters as named hypotheses and as a named definition, and both are said.
- **D4.** Reply section 1, third item. Old: "It rests on the change of frame in every direction, which is C4 and Claude's. It is not drafted." New: "It is along one line: with A = exp(rN/2) and η + r < 0 the changed momentum lies on the axis −p̂, W = 1, and h′ = −h on every doublet (the checker's K2). It rests on P6 along one line only (SR-1's), not on C4. It is not in C3's Out, so it is not drafted; the SPEC's C3 should carry it (H2)." Why: K2.
- **D5.** Lines 1392 to 1393 (`separable_motion_keeps_each_circulation`). Old: "The motion of `G` is Hamilton's equations (`canonical`): mathematics." New: "A motion of `G` is defined here as a solution of Hamilton's equations of `G` near each time (mathematics); reading it as how the charge modes move is P07 with EQP4 (UNTRACED)." Reply's c1 row likewise. Why: a physical reading labelled as mathematics.
- **D6.** Lines 1755 to 1757 (`oscillator_and_lambdaJ_instance`). Old: "free motion (the substitution that gives `oscillator_invariants`) and EQP4's `λ(t)J_n` with any C¹ time dependence". New: "free motion (it gives the J clause of `oscillator_invariants`; that theorem's energy clause is not c1's) and, in a second mode, the term `λ(t)J` alone with C¹ `λ`. EQP4's generator `E_n + λ(t)J_n` in ONE mode, with ANY `λ`, is the checker's K4, K4b". In the next edition add K4 and K4b as c1's EQP4 test. Why: the card's test is the sum in one generator, "any time dependence" (SPEC 3.4).
- **D7.** Lines 1994 to 2002 (`partner_and_exchange_table`) and reply section 1, item 1. Old: "`hP09`, … and the colour contrast `Z_C` given by its two real quadratures, each symmetric in its inputs (P09); … `hAS`, … the contrast's odd quadrature reversed). The definition of `Z_C` is not in the message or the Lean roots: its row is carried by the named inputs `hP09` and `hAS`, not by a definition." New: "The Z_C clauses of `hP09` and the last two clauses of `hAS` are the consequences of Z_C's definition on file (MX, 'Colour': Z_C = (\|d₊\|² + \|d₋\|²) + i(\|d₊\|² − \|d₋\|²), d_± the two directions' contributions to the pairing; DEFINITION), derived in the checker's K3; the one premise left is MX's own, the use of this contrast as a transition quadrature (UNTRACED, 'an assumption of the example')." In the next edition replace the two inputs by the definition and K3. Why: 2c.
- **D8.** Lines 1171 to 1186 (`wu_from_polarization`). Old: "every density `ρ` of the J multiplet of `J_f ⊗ 1` (realized as the slot-symmetric states of `2J` doublets …)". New: "every matrix `ρ` on `2J` doublets invariant under every relabelling of the slots (it contains every density of the slot-symmetric states, which realize the J multiplet of `J_f ⊗ 1` with `J_f` on `2J − 2` slots and the lepton triplet on `{e, l}`)". Add: "EMPTY DERIVATION (mathematics, not formalized): that the J multiplet of J_f ⊗ 1, with the operators J_f and T, is this realization (the stretched multiplet has multiplicity one and is Sym^{2J}). The card's statement on the abstract multiplet rests on it; everything stated on the realization is proved." Why: a step the Lean does not carry, named as such.
- **D9.** Reply section 2, "Proof gate", G8. Old: "S = 0; W = 0; T = 0". New: "S = 0; W = 6 (`wu_five`, `neutral_meson_paths`, `neutral_meson_rates`, `two_mode_circulation_instance`, `fourier_n3_pair`, `closed_product_unit_test`: the SPECs' own tests, each waiting for the author's yes by name before it enters a document, HAND d4, MIX d2); I = 14; T = 0". Why: G8.
- **D10.** Words. Line 1072: "every two-sign weight `W`" → "every two-sign function `W`". Reply lines 36 and 225: "diagonal weights" → "diagonal entries". Reply line 169: "at rest" → "with zero velocity". Line 21: "and INERTIA c3 (Claude's, by the division)" → "and INERTIA c3 (written only if a1 finds no substitution)". Why: WORDS; the SPEC's list (c).
- **D11.** Lines 433 to 436 (`one_phase_on_any_clock`). Old: "For every continuous clock rate `q`, every `ω₀` and every initial doublet `u₀`: a history `u` …". New: "For every clock rate `q` continuous at every real time, every real `ω₀`, every initial doublet `u₀` and every history `u` defined at every real time: …". Optional for the next edition: the same on every interval of times containing 0. Why: the class in words, exactly.
- **D12.** Lines 1383 to 1388. Add: "A motion is a solution of Hamilton's equations on an open interval of times (the hypothesis `total` and step (2) use motions near each time t); every motion at every real time is one. Whether the card holds when only motions at every real time enter the hypothesis is not decided here: a C¹ generator's motions can end in finite time, and step (2) then has no motion to use." Why: the reading of the card's word "motion", stated.
- **D13.** Lines 2447 to 2455 (`circle_profiles_any_phase`). Add: "Instance of `object-geometry` c6 `circle_modes_general` (ii) at V = ℝ (the K_I instance; `space-inertia` c2 cites c6 since 5 December, 23:01 and 23:26 PST), with two clauses c6 (ii) does not yet carry: the zero mean angular current and the distinctness of the 2n zeros." In the next edition, prove c6 (ii) once for every finite-dimensional V and make c2 its call. Why: 3; the holder of 5 December.

### To `attr-handedness` SPEC

- **H1.** 3.5 and C5 Out (i). Old: "‖B_s u_λ‖² = e^{sλη}". New: "‖B_s u_λ‖² = e^{sλη}‖u_λ‖² for every u_λ of the λ eigenspace (e^{sλη} exactly on unit eigenvectors)". Why: false as written at every non-unit eigenvector (`boosted_norm_false_at_zero`, K1c).
- **H2.** C3 Out. Add "(iii) for A = exp(rN/2) with η + r < 0: A p lies on the axis −p̂, W = 1, so h′ = −h on every doublet (an observer who overtakes reverses h; along one line)". In 3.4 and 3.8, the sentence "an observer who overtakes reverses h" then cites C3, not C4. Why: K2; it needs P6 along one line only.
- **H3.** 3.4, hypotheses. Add: "det P = 1 (H² = C²\|p\|² + E_rest²) is part of P6's IMPORT (AS-L)". Why: D3.
- **H4.** C9 In. Old: "the J multiplet of J_f ⊗ 1". New: "the J multiplet of J_f ⊗ 1, realized as the slot-symmetric states of 2J doublets (J_f on 2J − 2 slots, the lepton triplet on two); the identification is mathematics to be formalized (an empty derivation of the draft, D8)". Why: D8.
- **H5.** C6 Test and a8. Old: "it replaces `time_lifts`, `continued_step`, `quarter_conjugation`". New: "it replaces `time_lifts` and `continued_step` (by `quarter_lifts` and `continued_step_instance`); `quarter_conjugation` (±i are opposite and conjugate) stays a lemma of the instance". Why: the instance uses it; C6 says nothing of conjugation.
- **H6.** G8. Old: "W = 0 (d4)". New: "W = 1, C9's test J = 5, J_f = 4 (a d4 number), on the author's yes by name, or the test leaves". Why: G8.

### To `attr-mixing` SPEC

- **M1.** 3.6 and the PORT's Definitions row: write Z_C's definition from MX (lines 554 to 558: d_± the two directions' contributions to the normalized pairing; Z_C = (\|d₊\|² + \|d₋\|²) + i(\|d₊\|² − \|d₋\|²)) and MX's words "Taking this directional contrast as a transition quadrature is an assumption of the example" (UNTRACED). Why: the next deriver needs the definition, not named inputs (2c, K3).
- **M2.** c1 In. Old: "the motion of G; hypothesis: d(Σ_nJ_n)/dt = 0 along every motion". New: "a motion of G is a solution of Hamilton's equations of G on an open interval of times; hypothesis: d(Σ_nJ_n)/dt = 0 at every time along every motion". c1 Test. Old: "free motion gives `oscillator_invariants` by substitution; EQP4 with λ(t) gives the canonical J_n kept". New: "free motion gives the J clause of `oscillator_invariants`; EQP4's generator E_n + λ(t)J_n, in one mode, with any λ, keeps the canonical J_n (K4)". Why: D6, D12.
- **M3.** G8. Old: "W = 0 (every toy in d2)". New: "W = 4 in the Lean as the cards' own tests (the meson tuples of c2, c3; B_Q = (1 + i)/4; N = 3's −√3/18; K = (5/2, 3/2; 3/2, 5/2) re-pointed), each waiting for the author's yes by name before it enters a document". Why: G8; the cards' Tests name them.
- **M4.** c2 In (optional): widen to the class the draft proves (μ_n ≠ 0 per mode, every A_n, Ω_n, every θ). Why: G6.

### To `space-inertia` SPEC

- None. Its c2 now cites `object-geometry` c6 (23:26 PST); the drafted statement is the instance it names (3).

### To `object-geometry` SPEC

- **O1.** c6 (ii). Add: "∫⟨φ_n, φ_n′⟩dθ = 0 (zero mean angular current), and the 2n zeros on [θ₀, θ₀ + 2π) are distinct and are all the zeros there". Why: `space-inertia` c2, its K_I instance, carries both and closes I.MODE.current with the first; without them c2 is not wholly an instance.

## 7. The checker's statements (all proved; `k_block.lean`; each on `propext`, `Classical.choice`, `Quot.sound` only; replayed in `leanchecker`)

- **K1** `K1_exp_eigen`: every bounded N on a complex Banach space, every complex c, every u with Nu = cu, every complex z: exp(zN)u = e^{zc}u.
- **K1b** `K1b_norm_eigen`: every bounded N, every real l, every u with Nu = lu, every real s, η: ‖exp(sηN/2)u‖² = e^{slη}‖u‖².
- **K1c** `K1c_original_iff_unit`: on the eigenspace, ‖exp(sηN/2)u‖² = e^{slη} ⟺ ‖u‖ = 1.
- **K2** `K2_overtake_reverses`: every unit axis n, every H, E > 0, k with det P = 1, every r with arsinh(k/E) + r < 0, every doublet u: A P A† (A = exp(rN/2)) = (E cosh(η + r)1 + (−E sinh(η + r))(−n)·σ)/E with −E sinh(η + r) > 0; W = 1; u†((−n)·σ)u = −u†(n·σ)u.
- **K3** `K3_contrast_from_definition`: for every involution S of the colour indices, every set P, every real coefficient per index kept by S and every D acting on colour by S, the quadratures of Z_C's definition are symmetric, D keeps the even one and reverses the odd one.
- **K3b** `K3b_member`: a member of c6's class meeting every hypothesis of `partner_and_exchange_table`, with Z = 1 + i at the colour profile (1, 0) and 1 − i at its partner image.
- **K4** `K4_eqp4_mode`, **K4b** `K4b_eqp4_kept`: the EQP4 generator E + λ(t)J in one mode, every λ: the rate of J is zero at every state and time, and J is constant along every motion at every real time.

## 8. Not yet understood (exact statements)

1. Whether MIX c1 holds when "every motion" means only motions defined at every real time (mathematics; D12). The draft proves the card on motions near each time.
2. The Lean form of the identification of the J multiplet of J_f ⊗ 1 with the slot-symmetric states of 2J doublets (mathematics; D8, H4).
3. Which reading a transition takes for the mirror and the reversed differences (MIX n4; for Z_C, MX's "an assumption of the example"): unchanged by this batch.
4. Where the hand comes from (HAND ODD-SHARE, T-ACTION): not touched by this batch (C7 is Claude's).

## 9. For the project manager

- **Kernel replay:** done here for my copy with K1 to K4b (exit 0). A replay of the placed module in a Lean root is the Lean writer's.
- **The next edition (for Codex: pure mathematics):** state C5 (i) on its own with K1b; add K2 to C3 once H2 is in the SPEC; replace c6's Z_C inputs by the definition and K3; add K4, K4b as c1's EQP4 test; prove `object-geometry` c6 (ii) once (with O1's two clauses) and make INERTIA c2 its call; formalize C9's identification (D8); D1 to D13's docstring changes.
- **Holders:** INERTIA c2 is now cited from `object-geometry` c6 (since 23:01 and 23:26 PST, after the message).
- **For Claude:** H1 to H6, M1 to M4, O1 (SPEC text); C2's physical test q = f/γ (E4) and C4, which C3 and C5 wait on for local special relativity in every direction.

## 10. For the author

Nothing to ask. Things to know: all sixteen general cards of handedness, mixing and the inertia space are proved on the standard axioms with no gap; the one gap Codex left needed Peano's existence theorem, which is now proved in full from the tools Mathlib has; one statement of the handedness specification (the boosted norm) was false as written and holds on unit eigenvectors; the colour-contrast row of the mixing table is carried by the definition on the published Mixing page; the reversal of the handedness reading for an observer who overtakes needs only a change along one line, and is proved here. Six fixed-number tests are in the Lean (the cobalt-60 factor 1/5, the three meson tuples, the closed product (1 + i)/4, the three-mode Fourier value −√3/18, the two-mode coupling 5/2, 3/2); none goes into a document without your yes by name.
