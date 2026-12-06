STATE (Sat 5 Dec 2026, 20:25 PST, from `date`): COMPLETE. Every declaration and claim of my part judged; the draft's copy compiled (exit 0, 76 axiom lines); checker A's appendix (CHECK A1 to A4) compiled with it (exit 0, no warning); scripts a0, a1, a2, a2b, a3 run (every check line True). On this file: `check_words.py` 0 hits; `check_numbers.py` APPROX 0, CHOICE 6 and VALUE 31, each read: "one body" (the phrase "one body seen from outside" of the task), "one place label", "one seed place" (the mathematics produces it: a unique root), "four different" (a tally of sampled values), "three objects" (a label); the dimensions d = 2, 3, 4 of recomputations and d = 3 (three distance coordinates, the specific case the author allows), R = 0 (an equation), the trivial members of the draft's examples, the parameters of the sampled members (C = L = 1, λ, b) and their recomputed digits (section 5, marked as not load bearing). Nothing in `LEAN\patterns_codex` or in checker B's files was opened or written. No git command. (An earlier state line of this file gave 20:40 PST without reading the clock; it was written between 20:02 and 20:19 by the clock. Corrected here.)

# CHECK-PAST-ZERO-5A: the independent check of Codex's round five, Q (the round exterior) and T (the three corrections)

Checker A: a Claude agent, independent of the writer, of checker B, of the checkers of rounds one to four and of Document 11. Brief: `specs\CHECK-PAST-ZERO-5_MESSAGE.md`. My part: the declarations from the start of the file through Q4's (lines 1 to 1240), the declarations of lines 1242 to 1469 (R material by topic, judged at the level of their statements only, so that no line of "about 1 to 1470" is left unread; their use in R is checker B's), and T (lines 2418 to the end).

Read in full first: `GR\specs\COMMON_RULES.md`, `RL\PROOF_GATE.md`, `RL\PREMISE_RULE.md`, `RL\PHYSICS_IRON_MAN_PROTOCOL.md`, `RL\PHYSICS_FRAMING.md`, `RL\GR_PROMPT.md`. Then `codex_tasks\PAST_ZERO_LEAN_5.md`, `PAST_ZERO_WORDS_5.md`, `PAST_ZERO_WORDS_3.md`, `PAST_ZERO_RULINGS.md`; `CODEX_REPLY_05.md` and the findings, premise table and output of `CODEX_REPLY_05_COMPLETE.md`; the draft; `CHECK-PAST-ZERO-1.md` (sections 0 to 7), `CHECK-PAST-ZERO-4A.md` (sections 0 to 2 and the rows on `inward_path`); `GR\reviews\CHECK-DOC11-PZ-A.md` (sections 0 to 9); `BEYOND_GENERAL.md` sections 2.2 and 9; `BRIDGE_PROOF.md` C1, C2, C6, F2, F3; `LAW_DERIVATION.md` Steps 3 to 7; round four's and round one's definitions (compared by script). Nothing here is set beside Einstein's equations, no textbook law is used as a check, and the author's words are HINTs that steer no verdict.

Paths: TR = `TR\`; scripts and outputs in `TR\docs\past-zero\reviews\scripts5a\`; Lean copy in `LEAN\patterns_codex2\check_past_zero_5a\`.

---

## 0. The result

- **Compilation.** My copy (sha256 `d7dd8d481e50c509f888af1edb5d2c2af9d7a7ad79d563cea7061bb0f6688e05`, identical to the draft and to the code block of the complete reply: a0) compiles with `lake env lean check_past_zero_5a/PastZero5.lean` from `patterns_codex2`: exit 0, 25 s, no warning; 76 `#print axioms` lines, every one `[propext, Classical.choice, Quot.sound]`; no `sorry`, `admit`, `axiom` or `opaque` in the code (the three text hits of "sorry"/"admit" are in docstrings and comments: "admitted seed", "admits the comoving path", "admits independent ..."). 76 named theorems and lemmas (two of them private) and 13 examples. The project manager's compile is reproduced.
- **Checker A's appendix** (`scripts5a\CheckAppendix5A.lean`, appended to a copy: `PastZero5Check.lean`): exit 0, 30 s, no warning; CHECK A1 to A4 on the three standard axioms.
- **Verdicts.** 49 theorems and lemmas read in my part (Q 30, T 8, lines 1242 to 1469: 11): AGREE 46, AGREE AFTER CORRECTION 3, DOES NOT AGREE 0. 39 definitions: AGREE 39. 8 examples: AGREE 8. 28 claims of the reply in my part: AGREE 22, AGREE AFTER CORRECTION 6, DOES NOT AGREE 0.
- **Empty derivations** (section 4): the central amount of Q4 (`central_source_transfer`, `inward_central_matched`): every region the system tests avoids the centre, so M enters no equation; one and the same family of members meets the system for every real M at once (CHECK A1), and the hypothesis 0 < M is unused. In `regional_amounts_with_remainder` the factors √F and F are a common nonzero divisor of both sides (CHECK A2). The new third conjunct of `two_readings_native` is `native_clock`'s second conjunct, as CHECK-PAST-ZERO-1 asked; its content is that the line element on the member's tangent gives 1.
- **Central identities recomputed, all hold** (a1, a3): the deformation in full matrix form for d = 2, 3, 4 with a general symmetric ruler (share h, β scaled by a²k, det S = a^(2d) det s, the current unchanged exactly when a^d h′ = a²); the two seeds (F = k(r² − z) with density C²dk/(4πG); F = 1 − L/r, V = ∇(−2C√(Lr)), divergence (d − 3)L/(2r³)); the marks; the three corrections of T.
- **Seven findings beyond the reply.**
  1. **The members are not relabelings, by readings an observer makes** (section 5). On the draft's own line element (`properStep`), the analytic member of Q4 has Ricci scalar R4 = 0 at every place r > 0; the sampled members λ = 1, −1, 1/10 have R4 ≠ 0 at r = L/2 (20.0027..., −16.299..., 1.9492...; 50-digit arithmetic, C = L = 1), and λ = 1 at 59 of 59 sampled places of r < 2L/3. For the positive-density family the seed's R4 is strictly monotone in r and no place of the seed has a sampled member's pair (R4, Kretschmann scalar) at the mark. The family's own cut is flat in each seed and curved in each sampled member. So those members differ from the seed in tidal readings and in the rods of the family's own cut, and the sampled members of Example II's set are analytic in no labels: the selection by analyticity is not a choice of labels (scripts a2, a2b; not in Lean; sampled members, not every B). (There is no difference between inside and outside L; L is Example II's constant.)
  2. **The multiplicity theorem is wider than "an explicit family of densities"** (no watering down, both ways: weaker than the Lean). `round_matched_family` holds for every smooth round continuation with F < 1 that reaches F < b < 0 inside; `isotropic_profile_deformation` needs no roundness at all, only a closed velocity covector aligned with dF. The explicit families are where such a continuation is exhibited.
  3. **In the full spatial class the alignment hypothesis follows from closedness** (CHECK A3): F dβ = dF∧β with dβ = 0 gives dF∧β = 0. So in that class the deformation needs only a closed β.
  4. **The positive family's "exterior" is not one body seen from outside**: U is the bounded shell z < r² < z + 1/k, filled with the same uniform density, and the domain ends where F = 1 and the family is at rest relative to the labels (a1 (d5)). The only exterior of Q reaching infinite distance is Example II's, whose bulk source is zero.
  5. **The central amount cannot select a member, even with an enclosing balance**: the current is the same at every place for every member (`round_matched_family`'s last conjunct), so its outward total across every sphere about c is 2πL for every member, and a balance C²·2πL = 4πG·M gives M = C²L/(2G) for all of them (a1 (c10); written, not in Lean; that balance is not in the draft's system).
  6. **Every member of Q moves in the seed's direction at every place** (V = k(F)·v with k > 0; S = a²s scales ∇_σφ by a⁻²): HV holds in a member exactly where it holds in the seed, and F < 0 in a member exactly where F < 0 in the seed. Q's multiplicity lies inside one orientation; it is not the reversal.
  7. **`inward_path_sharp`'s bound is sharp, not only sufficient** (CHECK A4; a3 (t8)): at equality a member with the constant level meets every other hypothesis and does not decrease.

---

## 1. Compilation, copies, replays

| Check | Result |
|---|---|
| copy | `check_past_zero_5a\PastZero5.lean`, same sha256 as the draft (a0) |
| `lake env lean check_past_zero_5a/PastZero5.lean` | exit 0, 25 s; output `scripts5a\lean\PastZero5_output.txt`: 76 axiom lines, all three standard axioms, no `sorryAx` |
| checker A's appendix | `PastZero5Check.lean` = the draft + `CheckAppendix5A.lean`: exit 0, 30 s, no warning; `scripts5a\lean\PastZero5Check_output.txt` |
| replays (a0) | definitions `Cov` to `AllMoments` (16): identical to round four; `Setting`, `fallerF`, `gam`, `energyFactor`, `properStep`: identical to round one; statements of `native_clock`, `two_readings`, `regional_amounts`: identical to round one; `inward_path`, `velocity_sign_symmetry`, `opposite_solution`: identical to round four (docstrings removed before comparing) |

---

## 2. Verdicts on the declarations

The second column is what the Lean statement says, read from the statement itself.

### 2.1 Definitions

| Definition (line) | What it says | Verdict |
|---|---|---|
| `Cov`, `Ruler`, `Euclidean`, `share`, `beta`, `curlV`, `J`, `div`, `Regions`, `Q`, `currentTotals`, `familyTotals`, `defect`, `HZAt`, `SliceSystem`, `AllMoments` (13 to 71) | round four's, identical (a0) | AGREE |
| `RoundOn` (79) | for every linear isometry A about c (reflections included): D is invariant, v(g x) = A v(x), s(g x)(Au, Aw) = s(x)(u, w), N(g B) = N(B) for B ⊆ U | AGREE |
| `Continues` (91) | `SliceSystem` on D with N, s and v of class C^∞ on D, s = s₀ and v = v₀ on U | AGREE. N is one function on every region of D, interior regions included: the members share the whole regional source, not only the source on the platforms' side (stronger than the task asked) |
| `ProperRoundOn` (202) | the same for det A = 1 | AGREE |
| `RoundExterior` (214) | z > 0, e_C > 0, U ⊆ D outside the sphere t = z, `SliceSystem` on U, C^∞ on U, `ProperRoundOn` on U, a rate > 0 with rate² = e_C²·share on U, and at each place of the sphere: in D and in the closure of U, share → 0 and dF → p ≠ 0 from U | AGREE. Not empty (`positive_exterior_problem` builds one). The rate is a function of the share on U, so rulers and velocity equal on U give equal clocks |
| `MatchesRoundExterior` (232) | `Continues` with the datum's s₀, v₀, D, U, N | AGREE: no symmetry on D (Q1 as asked); the clocks are fixed through the share on U |
| `sharePrimitive` (245), `insideLength` (286), `scaleRuler` (305) | ∫₀^y exp((2 − d)B); λ·expNegInvGlue(b − u); a²·s | AGREE |
| `shellDomain`, `shellVelocity`, `shellAmount` (597 to 601) | 0 < t, k(t − z) < 1; v = −C√((1 − k(t − z))/t)(x − c); N(B) = C²·vol(B)·dk/(4πG) | AGREE (a1 (c1) to (c5)). Its exterior D ∩ {t > z} is the bounded shell z < t < z + 1/k; D ends where F = 1 and v = 0 (a1 (d5)) |
| `inwardM`, `inwardP`, `inwardK`, `inwardV` (863 to 866) | Example II in t = r² | AGREE (a1 (c6) to (c9)) |
| `centralAmount` (1127) | M if c ∈ B, else 0 | AGREE as a definition; it is 0 on every region the system tests (all avoid c) |
| `Setting`, `fallerF`, `gam`, `energyFactor`, `properStep` (2419 to 2432) | round one's, identical (a0) | AGREE |
| `speed`, `rate` (1335, 1338) | v + Cu/a; √(1 − u²) | AGREE (statement; use: checker B) |

### 2.2 Theorems and lemmas: Q (lines 99 to 1240)

| # | Theorem (line) | What the statement says | Verdict | Class it is shown for; notes |
|---|---|---|---|---|
| 1 | `radius_sq_derivative` (99) | d‖x − c‖² = 2⟨x − c, ·⟩ | AGREE | every inner product space |
| 2 | `radial_seed` (110) | v = m(t)(x − c), Euclidean rulers, 1 − m²t/C² = p(t), p′ = k, and `currentTotals` for k(t)(x − c) with N ⟹ `SliceSystem true` on U, F = p(t), dF = 2k·⟨x − c, ·⟩, curl zero, alignment | AGREE | every open U on which the hypotheses hold (the docstring's "excluding the centre" is narrower than the statement; harmless) |
| 3 | `radial_div` (186) | div(k(t)(x − c)) = d·k + 2t·k′ | AGREE | a1 (c3), (c8) |
| 4 | `smooth_profiles` (250) | a = e^B, h = ∫₀ e^((2−d)B): C^∞, a^d h′ = a², a = 1 and h = id on [b, ∞), h strictly increasing, h < 1 below 1 | AGREE | every C^∞ B vanishing on [b, ∞), b ≤ 0, every d (a1 (b1)) |
| 5 | `insideLength_data` (289) | λ·glue(b − u) is C^∞, zero on [b, ∞), positive below b for λ > 0 | AGREE | |
| 6 | `scaleRuler_apply` (309) | (a²s)(u) = a²·s(u) | AGREE | definitional |
| 7 | `scaleRuler_J` (314) | J(a²s) = a^d·J(s) | AGREE | a1 (a3) |
| 8 | `isotropic_profile_regular` (327) | the new ruler and velocity are C^n where s, v, a, h are | AGREE | any parameter space P (time included) |
| 9 | `isotropic_profile_equivariance` (354) | an isometry carrying (s, v) from x to y carries (S, V) too | AGREE | |
| 10 | `scaleRuler_separates` (368) | a ≠ 1, s(u, u) > 0 ⟹ (a²s)(u, u) ≠ s(u, u) | AGREE | |
| 11 | `isotropic_profile_deformation` (382) | `SliceSystem full` with F < 1, h(F) < 1, a^d h′(F) = a², β closed, dF∧β = 0 on U ⟹ `SliceSystem true` for (S, V) with the same N; share h(F); the current (J/2)Q unchanged at every place; S = s, V = v where a = 1 and h(F) = F | AGREE | every slice of either spatial class, any N, any finite dimension, with β closed and aligned with dF; **no roundness** (finding 2). In the full class `hw` follows from `hc` (CHECK A3). a1 (a1) to (a5) |
| 12 | `round_profile_continuation` (491) | for a round C^∞ seed with F < 1, β closed and aligned, U ⊆ D with F ≥ b, b < 0, and every C^∞ B zero on [b, ∞): (S, V) continues the seed (`Continues true`), is round on D, equals the seed on the open collar {F > b} (and on {F ≥ b}), has the same zero set and the same current, and differs in every nonzero rod wherever B(F) ≠ 0 | AGREE | every smooth round seed of that kind in every finite dimension; a whole function's worth (every B) |
| 13 | `round_matched_family` (549) | the same with B = λ·glue: for every real λ a continuation, round, equal on {F ≥ b}, the same zero set and current; at a mark z with F(z) < b every nonzero rod reading strictly increasing in λ; λ ↦ S_λ(z) injective | AGREE | every smooth round seed with F < 1, β closed and aligned, and an interior mark F < b < 0 |
| 14 | `positive_round_seed` (608) | the shell data meet `SliceSystem true` with N = shellAmount, are round, F = k(t − z), dF = 2k⟨x − c, ·⟩, curl zero, aligned | AGREE | every C, G, k > 0, every real z, centre and finite dimension (a1 (c1) to (c5)) |
| 15 | `changing_round_seed` (665) | for C^∞ k(T) > 0 and z(T), the shell data at each T are in `AllMoments` | AGREE | every such history, every dimension and centre. `AllMoments` carries no equation joining the moments, so the zero's history z(T) is unconstrained by the law (the docstring says so) |
| 16 | `positive_round_continuations` (696) | for C, G, k, z > 0 and d ≥ 2: ρ > 0, N = ρ·vol, the collar W = {t > z/2} open, and for every unit e a mark p (t = z/4) and a family (S_l, V_l): `Continues`, round, equal to the seed on W, zero set exactly t = z with dF = 2k⟨x − c, ·⟩ ≠ 0 there, rods strictly increasing in l at p, injective | AGREE | the uniform positive densities, every d ≥ 2 (the proof uses only d ≥ 1) |
| 17 | `positive_exterior_problem` (791) | a `RoundExterior` datum with rate = e_C√F exists for the shell data, and a family matching it, orientation-preserving round on D, injective at the mark | AGREE | the uniform positive densities, every e_C > 0, d ≥ 2 |
| 18 | `inward_profiles` (870) | the scalar identities of Example II | AGREE | t > 0 |
| 19 | `inward_divergence` (891) | div(K(t)(x − c)) = (d − 3)·K | AGREE | a1 (c8) |
| 20 | `inward_analytic_gradient` (909) | inwardV analytic at x ≠ c, and the gradient of −2C√L·t^(1/4) | AGREE | a1 (c9) |
| 21 | `inward_vacuum_data` (929) | d = 3: `SliceSystem true` on {c}ᶜ with N = 0; F = 1 − L/‖x − c‖; curl zero; aligned | AGREE | Example II, d = 3 |
| 22 | `inward_vacuum_system` (964) | its first part and the share | AGREE | |
| 23 | `inward_radial_data` (973) | radial speed −C√(L/r), zero exactly at r = L, F′ = L/r² | AGREE | |
| 24 | `inward_regular` (1001) | dF ≠ 0 at every x ≠ c; F′(L) = 1/L | AGREE | |
| 25 | `inward_round` (1024) | Example II with N = 0 is round about c | AGREE | |
| 26 | `inward_matched` (1039) | d = 3: a mark at r = L/2 and a family for every real λ: `Continues` with N = 0 on {c}ᶜ and exterior r > L, round, equal to Example II for r > 2L/3, zero exactly at r = L with dF ≠ 0 there; rods strictly increasing in λ at the mark; injective | AGREE | Example II's exterior; an instance of #13 (a1 (d1), (d2)). There is no difference between inside and outside L; here L is Example II's constant in its place labels and r = L is where its share is zero |
| 27 | `inward_unique_analytic` (1100) | a pair (s, v) analytic on {c}ᶜ and equal to Example II's rulers AND velocity for r > L equals it on {c}ᶜ | AGREE | Example II; no equation of the system enters: uniqueness from analyticity alone, with the oriented exterior. An instance of round four's `analytic_extension_unique` (G2: it could call it) |
| 28 | `central_source_transfer` (1134) | a continuation and roundness with N = 0 on {c}ᶜ give the same with `centralAmount c M`, for every real M | AGREE | **EMPTY of the central amount** (section 4) |
| 29 | `inward_central_matched` (1157) | `inward_matched` with `centralAmount c M`; hypothesis `_hM : 0 < M` | AGREE AFTER CORRECTION | the hypothesis 0 < M is unused, and one family serves every real M at once (CHECK A1). Docstring "Shown for: the prescribed Example II with an arbitrary positive central M, a common exterior and identical amounts on every tested region." → "Shown for: Example II with any real central M (every tested region avoids c, so M enters no equation and 0 < M is unused: CHECK A1), a common exterior and identical amounts, zero, on every tested region." |
| 30 | `SliceSystem.stationary_allMoments` (1198) | a slice system gives `AllMoments` on ℝ × D with the same N at every T | AGREE | |

Examples: line 297 (calls `insideLength_data`), 1180 (Example II with `centralAmount` is a member of the same set: the falling member is in the set), 1212 and 1231 (members with `AllMoments`; 1231 passes `hM` to `inward_central_matched`, where it is unused): AGREE 4.

### 2.3 Lines 1242 to 1469 (R by topic; statements read, their use is checker B's)

| Theorem (line) | What the statement says | Verdict |
|---|---|---|
| `velocity_sign_symmetry` (1249), with its example (1265) | share, ι_V dβ, Q and `familyTotals` are even in v | AGREE (round four's statement, a0) |
| `opposite_solution` (1274) | `SliceSystem full` for v gives it for −v with the same N; at a zero of the share −v ≠ v | AGREE (round four's, a0) |
| `outward_family_crossing` (1312) | v of class C¹ at z, F differentiable at z, F(z) = 0, dF(v(z)) > 0 ⟹ an integral curve of v through z with F < 0 before and F > 0 after, near the crossing | AGREE (any finite dimension; F is any differentiable function) |
| `quadrature`, `travel_times` (1343, 1365) | change of variables along a path whose radial speed has no zero | AGREE |
| `distinguished_rates` (1378) | u = 0: speed v, rate 1; u = ±1: speed v ± C/a, rate 0 | AGREE |
| `min_speed` (1386) | u ≥ −1, C, a > 0 ⟹ v − C/a ≤ v + Cu/a | AGREE |
| `barrier` (1394) | r′ ≥ −K(r − R) ⟹ e^(Kt)(r − R) nondecreasing | AGREE |
| `zero_lower_bound` (1419) | differentiability at a zero gives a linear lower bound on one side | AGREE |
| `no_finite_arrival`, `no_first_hit` (1432, 1445) | with u ≥ −1 and the bound, a path from r > R does not reach R | AGREE |

AGREE 11 (and the example at 1265).

### 2.4 Theorems and lemmas: T (lines 2418 to the end)

| # | Theorem (line) | What the statement says | Verdict | Class; notes |
|---|---|---|---|---|
| 1 | `native_clock` (2437) | `properStep` on (t·v, t) is t for t ≥ 0; `properStep`(v, v, 1)·m = N ⟺ m = N | AGREE | round one's statement (a0) |
| 2 | `two_readings` (2446) | round one's four conjuncts, the third `1·m = N ↔ m = N` | AGREE | retained unchanged, as the task asked; its docstring now says the third conjunct is arithmetic only. The proof no longer calls `moving_observer_reads`: conjuncts 1, 2 and 4 follow from γ²F = 1 by algebra (a3 (t1) to (t3)) |
| 3 | `two_readings_native` (2482) | conjuncts 1, 2, 4 of `two_readings`; the third: `properStep S.c s v v 1 * m = N ↔ m = N` for every ruler s and velocity v | AGREE AFTER CORRECTION | exactly CHECK-PAST-ZERO-1's corrected conjunct. Class: every u with ‖u‖² < c², f > 0, every ruler and velocity of the member (v and s are free: not tied to u, f or F; a3 (t4′)). Docstring: add CHECK-PAST-ZERO-1's clause after "Reading the full balance on T is UNTRACED, NU-8.": "(the author's msg_1397 'Yes' is a HINT for the time it uses)" |
| 4 | `regional_amounts` (2501) | round one's statement | AGREE | retained unchanged; its docstring now carries CHECK-PAST-ZERO-1's correction in substance ("Its two divisions carry no interpretation of clock comparisons or regional weights") |
| 5 | `regional_amounts_general` (2513) | A − eN = ∫(w − e)r dμ + A_other − e·N_other, with A = ∫wr dμ + A_other, N = ∫r dμ + N_other | AGREE | every measure, integrable signed r and w·r, every e, A_other, N_other (a3 (t5)). Linearity of the integral; no F in it, so it has a value at a platform zero. G7: used by no other declaration; it is the "general form" the task asked for |
| 6 | `regional_amounts_with_remainder` (2530) | with γᵢfᵢ = e a.e., e > 0, F > 0: A/(e√F) = N/√F ⟺ A_other = e·N_other, and A/(eF) = N/F ⟺ the same | AGREE AFTER CORRECTION | its content is "A = eN ⟺ A_other = e·N_other" under a common calibrated weight; √F and F are a common nonzero divisor (CHECK A2, a3 (t6)); `_hi` unused. Docstring: add "The factors √F and F enter only as a common nonzero divisor of both sides; the equivalence holds for every nonzero divisor (CHECK-PAST-ZERO-5A, CHECK A2), so it selects neither weight." |
| 7 | `inward_path` (2561) | round four's statement | AGREE | retained unchanged (a0) |
| 8 | `inward_path_sharp` (2583) | `inward_path` with C > 0 and drift < k·√s(v,v)·(√s(v,v) − C) | AGREE | exactly CHECK-PAST-ZERO-4A's bound (CHECK A4 there). Class: every symmetric semidefinite ruler, every E, C > 0. The new threshold exceeds the old by k(√s(v,v) − C)²/2 (a3 (t7)); it is sharp (a3 (t8); CHECK A4 here) |

Examples: 2494 (the member u = 0), 2552 (the trivial member r = 0, F = e = 1), 2619 (s Euclidean on ℝ, v = 2, w = 0, drift 0; this member meets the old bound too; a3 (t9) gives one, drift 9/5 with v = 2 and C = k = 1, that only the new bound admits): AGREE 3.

---

## 3. Verdicts on the reply's claims (Q and T), each with the class it is shown for

| # | Claim (reply; complete reply where marked) | Verdict | Class shown; exact correction |
|---|---|---|---|
| Q1 | Headline: "One fully specified round exterior admits infinitely many smooth continuations, even when the interior must also be round." | AGREE AFTER CORRECTION | Shown for: each round exterior that has one smooth round continuation with F < 1 reaching F < b < 0 inside (`round_matched_family`), in every finite dimension; exhibited for the uniform positive densities (d ≥ 2) and Example II's exterior (d = 3). Not shown: an arbitrary round exterior with an independently prescribed source (GAP), and N bodies of arbitrary shape. New text: "Each round exterior exhibited here (a uniform positive density in every dimension two or more, its exterior the shell where 0 < F < 1; Example II's exterior in three dimensions), and every round exterior that has one smooth round continuation reaching a share below some b < 0 inside, admits infinitely many smooth continuations, even when the interior must also be round." |
| Q2 | "For Example II's own oriented exterior, the falling family is one of those continuations and is the unique one analytic in the given place labels." | AGREE | Example II, d = 3; analytic on the whole puncture, with the exterior's rulers AND velocity. The mathematics shows more for the sampled members: they are analytic in no labels (section 5) |
| Q3 | "Q1–Q3 PROVED for an explicit family of strictly positive round source densities in every finite dimension d≥2." | AGREE AFTER CORRECTION | Narrower than the Lean (finding 2), and the family's exterior is not described. New text: "Q1–Q3 PROVED for every smooth round continuation with F < 1 that reaches F < b < 0 inside, in every finite dimension (`round_matched_family`; the deformation itself needs no roundness, only β closed and aligned with dF). An exterior with such a continuation is exhibited for the uniform densities C²dk/(4πG) > 0 in every d ≥ 2: their exterior is the bounded shell z < r² < z + 1/k, filled with that density, ending where F = 1." |
| Q4 | "The centre, exterior rulers, clock calibration, oriented velocity and whole regional source are fixed." | AGREE | the clocks through rate² = e_C²·share on U; the whole regional source on every region of D, interior regions included |
| Q5 | "The continuations agree on an open collar containing the zero sphere, so every boundary derivative agrees." | AGREE | equal on the open set {F > b} ⊇ the zero sphere and on U |
| Q6 | "At one common interior mark, the squared reading of every nonzero rod increases strictly with the family parameter." | AGREE | a reading at one place label; the identification of labels across members is UNTRACED (premise table). The difference by readings that need no identification: section 5 |
| Q7 | The free function: a = e^B, h(y) = ∫₀^y a^(2−d), share h(F), "a^d h′ = a² preserves the vector inside every regional integral" | AGREE | every slice with F < 1, β closed and aligned with dF (a1 (a1) to (a5), (b1)) |
| Q8 | "All the exhibited members are round. This answers Q2 and Q3 with the same witnesses." | AGREE | `RoundOn c D` for every member |
| Q9 | "Q4 PROVED on Example II's entire three-dimensional domain r>0." | AGREE | {c}ᶜ, d = 3 |
| Q10 | "the constructed members agree throughout r>2L/3, have the same regular zero r=L, and give distinct rod readings at r=L/2" | AGREE | `inward_matched` (a1 (d1), (d2)). There is no difference between inside and outside L |
| Q11 | "The analytic falling member belongs to this set." | AGREE | the example at line 1180 (it is the member λ = 0) |
| Q12 | "Its bulk source on the punctured domain is zero." | AGREE | d = 3 (`inward_vacuum_data`); in other d the divergence is (d − 3)K ≠ 0 |
| Q13 | "A prescribed positive central amount is common to all members; relating its magnitude to L requires enclosing data." | AGREE AFTER CORRECTION | Empty (CHECK A1), and it leaves out finding 5. New text: "A central amount M at c enters no equation of the system, because every tested region avoids c: one and the same family of members meets the system for every real M (CHECK A1), so neither its sign nor its relation to L is tested. If an enclosing balance is added, the current is the same at every place for every member, so its outward total across every sphere about c is 2πL for each member, and the balance gives the same M, C²L/(2G), for all of them (written; not in Lean)." |
| Q14 | "This distinguishes Example II's source from the strictly positive bulk density used above." | AGREE | |
| Q15 | GAP: "Existence and classification for arbitrary prescribed round exterior fields and independently prescribed regional totals remain open. The construction also leaves open which nonround interiors can share a given exterior." | AGREE | add to the GAP: "and every exterior that is not round (N bodies of arbitrary shape)" (G3, section 9) |
| Q16 | (complete) "The exterior side is completely specified up to the outer boundary of this domain." | AGREE | |
| Q17 | (complete) "Distinct values of B on the attained range give different rod readings there." | AGREE | from S_B = e^(2B(F))·s (`scaleRuler_apply`); the Lean states the comparison with the seed |
| Q18 | (complete) "In dimension two h(y)=y for this construction and the rods still separate." | AGREE | a1 (b2) |
| Q19 | (complete) "The identity theorem makes it the unique member analytic throughout the puncture in the same labels with that *oriented* exterior." | AGREE | |
| Q20 | (complete, Appendix D) "STOP: choosing an interior from equal exterior jets would select one member of these sets without a selection hypothesis." | AGREE | |
| Q21 | (complete) the comparison premise: "BEYOND §9(b): a single physical continuation selected by the exterior. The same regional law and the same oriented round data have multiple smooth extensions in the classes proved here." | AGREE | BEYOND 9(b) names "one description laid over both sides"; "selected by the exterior" is Document 11's E3 wording; in the classes shown |
| T1 | `two_readings_native` "PROVED for every positive exterior clock and subluminal passing velocity. The native clock factor comes from evaluating the line element on the member's tangent." | AGREE | as #3 of 2.4 |
| T2 | `regional_amounts_general` "PROVED for arbitrary integrable signed entries with individual weights and independent regional remainders." | AGREE | every measure |
| T3 | "For common calibrated weight e, the two proposed exterior conversions hold exactly when A_other = eN_other." | AGREE AFTER CORRECTION | New text: "For a common calibrated weight e, A = e·N exactly when A_other = e·N_other. The division by √F or by F is a common nonzero divisor of both sides (the same holds for every nonzero divisor: CHECK A2), so the two proposed conversions are one statement and the theorem selects neither weight." |
| T4 | "GAP: physical transport of those remaining entries between general cuts." | AGREE | |
| T5 | `inward_path_sharp` "PROVED for every symmetric semidefinite ruler in the original path class, with C>0. The sufficient drift bound is k√σ(V,V)(√σ(V,V)−C)"; (complete) "Its increase over the old threshold is exactly k(√σ(V,V)−C)²/2." | AGREE | a3 (t7); the bound is also sharp (CHECK A4) |
| P | The premise table | AGREE AFTER CORRECTION | rows to add: section 8 |
| W | "In words": "For one body with the specified round exterior, the mathematics gives a whole function's worth of smooth interiors. The falling analytic description is one member." | AGREE AFTER CORRECTION | New text: "For each round exterior of the classes shown, and for every round exterior that has one smooth round continuation reaching a share below some b < 0 inside, the system (HC, the full spatial equation, the regional law with the same total on every region) gives a whole function's worth of smooth interiors, round ones included; for N bodies of arbitrary shape this is not shown. The falling analytic description is one member." |

---

## 4. Every empty derivation in my part

| Where | Why it is empty | Check |
|---|---|---|
| `central_source_transfer` (the central datum) | every region tested by `familyTotals` on {c}ᶜ avoids c, so `centralAmount c M` is 0 on all of them: the conclusion is the hypothesis with N = 0 rewritten; M enters nothing | CHECK A1 (Lean): one family meets the system for every real M at once |
| `inward_central_matched`, hypothesis `_hM : 0 < M` (and the example at 1231) | unused; "positive" carries nothing | CHECK A1 |
| `regional_amounts_with_remainder`, the divisors √F and F | a common nonzero divisor of both sides; the statement holds for every x ≠ 0 | CHECK A2 (Lean), a3 (t6) |
| `two_readings_native`, third conjunct | not a tautology: its content is `properStep`(v, v, 1) = 1 (the line element on the member's tangent), as CHECK-PAST-ZERO-1 asked; v and s are free and are not joined to u, f or F | a3 (t4) |
| `two_readings`, third conjunct | retained, empty as CHECK-PAST-ZERO-1 found; the docstring now says "arithmetic only" | |
| `regional_amounts` | retained, empty as CHECK-PAST-ZERO-1 found; the docstring now says so | |

Not empty: the deformation (a real identity, a^d h′ = a²), the seeds, the matched families, `inward_path_sharp` (a Cauchy–Schwarz step). `inward_unique_analytic` is not empty, but no equation of the system enters it: its content is the identity theorem. A member of each class: `positive_exterior_problem` and the examples at 1180, 1212, 1231 (Q), and 2494, 2552, 2619 (T), with a3 (t9) for the new range of `inward_path_sharp`.

---

## 5. Are the members different by a reading an observer makes, or relabelings?

The Lean separates members by the rod reading at one place label (`StrictMono`, `Injective`). That reading needs the identification of place labels across members (UNTRACED). A relabeling keeps every scalar built from the curvature of the line element. So I computed such scalars on the draft's own line element, `properStep`: C²dτ² = C²dT² − s(dx − v dT, dx − v dT), that is g = −C²dT² + s(dx − v dT)². Curvature here is the Riemann curvature of that metric on M3,1 (COMMON_RULES). No field equation is used and nothing is compared with one.

For a round member in three distance coordinates with S = e^(2φ)(dr² + r² dΩ²) and V = −C√(1 − η)e^(−φ), where φ = B(F(r)) and η = h(F(r)), script a2 gives
R4 = (2 − 2η − 4rη′ − r²η″ − 2ηr²φ′² − 8ηrφ′ − 4ηr²φ″ − 3η′r²φ′)·e^(−2φ)/r².

| Member | Result | Script |
|---|---|---|
| Example II (φ = 0, η = 1 − L/r) | R4 = 0 and Kretschmann K = 12L²/r⁶ at every r > 0 (computed symbolically) | a2 (e1), (e2) |
| Example II's members λ = 1, −1, 1/10 at r = L/2 (C = L = 1, b = −1/2) | R4 = 20.002690726629228144, −16.299011017102598162, 1.9492531328039513382 (20 of 50 digits shown); the family's own cut has scalar curvature −7.1538742175423049571, −12.29257217204574463, −0.091271872410245053857 (each seed cut: 0) | a2 (e3) |
| λ = 1 at 59 sampled places r < 2L/3 | R4 ≠ 0 at all 59 | a2 |
| λ = 0 | the seed again: R4 = 0, K = 12L²/r⁶ | a2 (e4) |
| positive family (C = k = z = 1), seed | R4(r) = 2(1 + kz − 6kr²)/r², strictly decreasing; K(r) = 4(5k²r⁴ + k²(r² − z)² − 2k(r² − z) + 1)/r⁴ | a2 |
| its members λ = ±1 at the mark r = √z/2 | (R4, K) = (6.3970317450701510638, 153.33745511715255859) and (1.652873788099759437, 321.9427444646902534); the one seed place with the same R4 has K = 288.86265004883828347 and 155.7894675213824372 | a2, a2b (f1) |
| Example II's members λ = 1/10, 1/2, 1, −1 | four different largest values of \|R4\| on 170 sampled places of r ∈ [0.1, 0.663] (11.58..., 35.45..., 70.07..., 1886.6...): an indication, sampled, that they differ from one another too | a2b (g1) |

**What this shows.** No place of the analytic member has the curvature that each sampled member has at r = L/2, so none of those members is a relabeling of the analytic member, even near that place: they differ in the tidal readings of a free observer there, and in what the family's own rods measure on its own cut (curved in the member, flat in the seed; the cut T = constant is the family's own: g(u, ·) = −C²dT for the comoving u). The same holds for the sampled members of the positive family against their seed. A member of Example II's set analytic in some labels would have an analytic R4, zero on the open exterior collar and so zero on the whole connected puncture; the sampled members of Example II's set are therefore analytic in no labels. **What it does not show:** that every B ≠ 0 gives R4 ≠ 0 somewhere, or pairwise non-equivalence of all members (sampled only). All of it is computation (scripts), not Lean. The sampled values are a checker's computation, in the manner of a toy calculation: not load bearing, and shown only for the members sampled.

---

## 6. The points for checker A

**(1) The exact class of "a whole function's worth of continuations for one round body".**
- Carried in Lean (`round_profile_continuation`, `round_matched_family`): every smooth round seed (s, v) on an open D in any finite dimension (invariant under every isometry about c), solving the slice system of either spatial class with any regional input N, with F < 1 on D, β closed and aligned with dF (for the full class, closedness suffices: CHECK A3), and with a place where F < b for some b < 0; for every C^∞ function B vanishing on [b, ∞), the pair S = e^(2B(F))·s, V = e^(−B(F))·√((1 − h(F))/(1 − F))·v meets the full system with the same N on every region of D, is round, equals the seed on the open collar {F > b} (every order at the zero sphere and on U), has the same zero set and the same current at every place, and differs from the seed in every nonzero rod wherever B(F) ≠ 0. The set of B is a whole function's worth.
- Exhibited seeds: the uniform positive densities ρ = C²dk/(4πG), F = k(r² − z), every d ≥ 2, exterior the bounded shell z < r² < z + 1/k filled with ρ and ending where F = 1; Example II, d = 3, exterior r > L to infinite distance, bulk source zero on the puncture, the central amount untested. (There is no difference between inside and outside L.)
- Stationary members (`stationary_allMoments`). Not shown: an arbitrary round exterior with an independently prescribed interior source (the reply's GAP; with flat rulers inside, the regional law integrates inward as one linear equation, (t^(d/2)K)′ = (2πG/C²)·n·t^(d/2−1) for the current K(t)(x − c) with K = F′(t), so a seed with flat rulers inside exists exactly when the F so obtained stays below 1, and the multiplicity then needs it to go below some b < 0; seeds with other rulers are not examined: written here, not in Lean, not load bearing); nonround interiors; exteriors that are not round, so N bodies of arbitrary shape (G3); sources that change in time, beyond slice by slice.

**(2) The job (physics instruction 8): general relativity's description of a body's inside, and what picks it.**
- *The premise touched:* one description laid over both sides of Z, selected by what lies on A's side (BEYOND 9(b); Document 11's E3).
- *What Q shows, for Example II's exterior (d = 3):* the falling analytic member is one member of a whole function's worth of members of the same system (HC, the full spatial equation, the regional law with the same total, zero, on every tested region), all round, all equal to it on the open collar r > 2L/3 (every exterior reading of every order: rulers, clocks, oriented velocity, source), all with the same regular zero r = L, all moving inward at every place (finding 6). The sampled members differ from it in curvature at r = L/2 (section 5). There is no difference between inside and outside L.
- *What picks it:* analyticity on the whole puncture in the place labels (UNTRACED as physics), together with the inward orientation of the exterior velocity, which is exterior data (the reversed exterior has its own analytic member). Nothing else in the system picks it: not the source (common to all, the central amount included: finding 5), not roundness (all members are round), not any exterior reading. Within the classes shown, the burden is on general relativity's premise that the exterior selects the inside: the system here does not carry that selection, and analyticity is the premise that does.
- *The observation that could decide:* none made on the platforms' side, of any order (the members are equal on an open collar of Z). A reading made past the collar does: the tidal readings of an observer in free motion at r < 2L/3 (in Example II's labels), or the circumference of the round sphere through its place against the rod distance between two such spheres on its family's own cut. In every inward member, under HC, HV and HP, round four's barrier holds alike (the members share the collar and the direction), so no such reading reaches a platform; whether one is carried outward in a reversed member is R's question (checker B), and its registration needs transport and a detector (GAP).

**(3) The author's msg_1405 (HINT).** The author (5 December 2026, msg_1405): "This is true. We already confirmed that things exist outside the caousal boundary, and we can use intermediate frames of reference to infer what happens on the other side. The only wrinkle is that outside the causual boundary, there can be more then one solution. The same will probably apply here." What Q gives against it, on the premises HC, the full spatial equation and the regional law past Z (each UNTRACED as physics): past Z, for one exterior (every order) and one source (the same total on every region), there is not one solution but a whole function's worth, round ones included, in the classes of point (1). That reads with "there can be more then one solution", and goes further: infinitely many, rod readings at one mark taking every positive multiple of the seed's (e^(2λg) for λ ∈ ℝ), and, in d ≥ 3, the family's share differing too (h ≠ id). Two qualifications, from the mathematics, not against his words: Q speaks of places past Z, the zero of the platforms' clock rate; "past Z" and "outside A's causal boundary" are one statement only where A's own surface is Z, which is the UNTRACED reading of NU-9 (CHECK-DOC11-PZ-A, A-16); and Q's members share one orientation, so this multiplicity is not the reversal. No theorem rests on the HINT, and nothing here was steered by it.

---

## 7. Strength, both ways

**Stated more strongly than the Lean carries:** the headline and "In words" without a class (Q1, W); the central amount as a property of the members (Q13: it enters no equation); "the two proposed exterior conversions" (T3: one statement); `inward_central_matched`'s "arbitrary positive central M" (0 < M unused).

**Stated more weakly than the mathematics shows:** Q3's "explicit family" (the theorem covers every round seed of its kind, and the deformation needs no roundness: finding 2); the selection by analyticity read as "in the given place labels" (for the sampled members, in no labels: section 5); "relating its magnitude to L requires enclosing data" leaves out that every member gives the same enclosing total, so that datum selects nothing (finding 5); "sufficient drift bound" (it is sharp: finding 7); the alignment hypothesis, which follows from closedness in the full class (finding 3). Nothing derived on file is called "not derived", "not shown" or "open" in my part: each GAP of the reply is a real gap (existence for a prescribed source; classification; nonround interiors; transport of the remaining entries).

---

## 8. The premise table, as I find it (my part)

| Premise | Draft's label | Verdict | Where it enters |
|---|---|---|---|
| HC past Z: positive C² rulers, the split and its time T continue through Z, independent of T | UNTRACED (BEYOND 2.2) | AGREE (BEYOND 2.2: HYPOTHESIS, NU-8, not derived) | Q membership past Z |
| The spatial equation (full HZ or the contraction R = 0) past Z | UNTRACED | AGREE; Q's members meet the full equation | Q |
| The regional law on the family's cuts past Z, and what N is (NU-8) | UNTRACED | AGREE | Q (the same N on every region) |
| The clock split on a stationary exterior, f² = e_C²F | DERIVED conditional on the local boost, BRIDGE C1/C6 (IMPORT L2) | AGREE (BRIDGE C1 is IMPORT, special relativity at a place; C6 is B2 at a place) | `RoundExterior.clocks`, T |
| The identification of place labels, rods, clock calibration and grid across members | UNTRACED | AGREE; add: "the same source" is the same total on the same labelled region; the family-measured volume of that region differs by a^d, so the density per the family's own volume differs where B ≠ 0 (positive family: ρ/a^d; a1 (a3)) | Q's comparisons |
| Roundness past Z | UNTRACED selection | AGREE: it leaves the multiplicity | Q3 |
| Analyticity in the place labels | UNTRACED selection; the identity theorem mathematics | AGREE: it picks Q4's member, with the oriented exterior | Q4 |
| The inward orientation of Example II's exterior | exterior data | AGREE; every member keeps the seed's direction at every place (finding 6) | Q4 |
| Example II itself | an explicit member, entering "only as a member to be located" | AGREE: it enters no proof of the multiplicity (`round_matched_family` is general; `inward_matched` substitutes into it). Its physical role is the comparison side (general relativity's description of the inside), not a premise | Q4 |
| The central amount M | "untallied on cuts avoiding the centre" | add the row: it enters no equation; one family serves every real M (CHECK A1) | none |
| F < 1 on D (the seed's family moves relative to the labels everywhere) | not listed | add: a mathematical hypothesis of the construction, met by both seeds | Q |
| The balance (dτ/dT)·m = N_T on T | UNTRACED, NU-8 (`two_readings_native`) | AGREE AFTER CORRECTION: add the HINT on the time it uses (msg_1397), as CHECK-PAST-ZERO-1 asked | T |
| A common calibrated weight γᵢfᵢ = e | DERIVED from BRIDGE C2/F2 (IMPORT L2) | AGREE (C2: A3.2 DEFINITION with special relativity at a place) | T |
| HV, HP and the drift bound in `inward_path_sharp` | UNTRACED past Z | AGREE | T |
| H-P (the point-amount hint) and D12 | HINT reading; OBSERVED | AGREE: background to the platforms' law, used for no regional transfer | none |
| msg_629, WORDS3, WORDS5 | HINT, no dependency | AGREE: no declaration of my part has a hypothesis from them | none |

**Law list (my part).** HC, the spatial equation past Z and the regional law past Z (UNTRACED; for the author's review); analyticity and roundness as physical selections (UNTRACED); the local boost (IMPORT L2). Each Q result is conditional on the first three by name. No law of my part passes criterion 1 (derived from the three objects); none is an unlabelled import.

---

## 9. The proof gate (G3) for my part

| Result | GENERAL or SPECIFIC | Note |
|---|---|---|
| `isotropic_profile_deformation` | GENERAL in dimension and source; its class is the slices with β closed and aligned with dF | for the non-implication "the exterior fixes the inside" it is a counterexample class of round and planar kinds, not N bodies of arbitrary shape (PROOF_GATE 5a): **SPECIFIC for the author** |
| `round_profile_continuation`, `round_matched_family` | SPECIFIC (round, still) | general within round still seeds; the task asked for the round case |
| `positive_round_seed`, `changing_round_seed`, `positive_round_continuations`, `positive_exterior_problem` | SPECIFIC (one family of profiles, existence witnesses; marks z/2, √z/2 chosen) | substitutions into `round_matched_family` |
| `inward_*`, `inward_matched`, `inward_central_matched`, `inward_unique_analytic` | SPECIFIC (Example II, d = 3; marks L/2, 2L/3 chosen) | allowed as a marked TEXTBOOK CASE: it shows that general relativity's description of the inside is one member of many for its exterior, and names the general result (`round_matched_family`, `isotropic_profile_deformation`); `inward_unique_analytic` is an instance of round four's `analytic_extension_unique` (G2) |
| T: `two_readings_native`, `regional_amounts_general`, `regional_amounts_with_remainder`, `inward_path_sharp` | GENERAL | `regional_amounts_general` is used by nothing (G7 note) |
| lines 1242 to 1469 | GENERAL (mathematics for any functions); `velocity_sign_symmetry`, `opposite_solution` for every slice | |

---

## 10. Scripts and outputs (`scripts5a\`)

| Script | What it checks | Result |
|---|---|---|
| `a0_replays.py` → `a0_output.txt` | sha256; the complete reply's code block = the draft; 16 definitions of round four, 5 of round one, 6 retained statements | all True |
| `a1_deformation.py` → `a1_output.txt` | the deformation for d = 2, 3, 4 with a general symmetric ruler; a^d h′ = a² for every d; d = 2: h = id; both seeds; the outward total 2πL; the marks; the positive family's outer edge | all True |
| `a2_invariants.py` → `a2_output.txt` | Ricci scalar and Kretschmann scalar of the draft's line element for round members; seeds and sampled members | all True |
| `a2b_pairs.py` → `a2b_output.txt` | the positive family against its seed through the monotone R4; four Example II members by sampled largest \|R4\| | all True |
| `a3_T.py` → `a3_output.txt` | the conjuncts of `two_readings(_native)`; linearity; the free divisor; the sharp bound, its increase, a member only the new bound admits | all True |
| `CheckAppendix5A.lean` (with the draft: `lean\PastZero5Check_output.txt`) | CHECK A1 `check_central_every_M`; A2 `check_remainder_any_divisor`; A3 `check_aligned_of_closed`; A4 `check_sharp_at_equality` | exit 0, three standard axioms |
