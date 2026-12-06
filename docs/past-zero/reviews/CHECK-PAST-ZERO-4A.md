STATE (Sat 5 Dec 2026, 14:07 PST, from `date`): COMPLETE. Every declaration of lines 65 to 1943 and every claim of K, L, M, the reversal and O's first part judged; scripts t0 to t6 run (every check line True; lines marked "note" state what follows from the checks above them); the draft's copy compiled (exit 0) and checker A's appendix compiled with it (exit 0). On this file: `check_words.py` 1 hit in my sentences, inside the quotation of the reply's claim K12 ("rules out"), and the draft's phrase `local light cone` in code type; `check_numbers.py` APPROX 0, CHOICE 10 and VALUE 24, each read: labels and numbers the mathematics produces ("one value per continuation", "two places", "three objects"), the equation R = 0, the member of `inward_path` (k = 1), the dimensions d = 2 and 3 of a recomputation, and recomputed digits. Nothing in `LEAN\patterns_codex` or another agent's folder was written. No git command.

# CHECK-PAST-ZERO-4A: the independent check of Codex's round four, claims K, L, M, the reversal and O's first part

Checker A: a Claude agent, independent of the writer, of checker B and of the checkers of rounds one to three. Brief: `specs\CHECK-PAST-ZERO-4_MESSAGE.md`. My part: the declarations from `forms_agree_iff_R` (line 65) to `longitudinal_signal` (line 1875), with the examples and definitions between them.

Read in full first: `GR-Dec 3\specs\COMMON_RULES.md`, `PROOF_GATE.md`, `PREMISE_RULE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `PHYSICS_FRAMING.md`, `GR_PROMPT.md`. Then `codex_tasks\PAST_ZERO_LEAN_4.md`, `PAST_ZERO_WORDS_3.md`, `PAST_ZERO_WORDS_2.md`, `PAST_ZERO_RULINGS.md`; `reviews\CHECK-PAST-ZERO-3.md` and its `CheckAppendix3.lean`; `CODEX_REPLY_04.md` and the findings, premise table and transcripts of `CODEX_REPLY_04_COMPLETE.md`; the draft `PastZero4.lean` lines 1 to 1944 and its closing premise list (3440 to 3588); `doc10\derive\BEYOND_GENERAL.md` sections 0 to 2.2, 4, 6, 8, 9; the author's msg_183, msg_1405, msg_1406 in CW. Nothing here is set beside Einstein's equations, no textbook law is used as a check, and the author's words are HINTs that steer no verdict.

## 0. The result

- **Compilation.** My copy (`LEAN\patterns_codex2\check_past_zero_4a\PastZero4.lean`, sha256 `102aebcd9337ffa5e1a9843b3fbd3d1308def6796f877e71b954338501a8cf66`, identical to the draft and to the code block of the complete reply: t0) compiles with `lake env lean`: exit 0, 28 s, no warning, 91 `#print axioms` lines, every one on `propext`, `Classical.choice`, `Quot.sound`; no `sorryAx`. No `sorry`, `admit`, `axiom` or `opaque` in the code (the two hits of "admit" are in docstrings). The project manager's compile is reproduced.
- **Verdicts.** 64 theorems and lemmas in my part: AGREE 60, AGREE AFTER CORRECTION 4, DOES NOT AGREE 0. 15 definitions: AGREE 14, AGREE AFTER CORRECTION 1. 9 examples: AGREE 9. 40 claims of the reply in my part: AGREE 31, AGREE AFTER CORRECTION 9, DOES NOT AGREE 0.
- **Empty derivations** (section 4): `profile_completion_iff` as a whole (its witnesses are forced: CHECK A1); `hz_forms`, first conjunct (the definition of Q_k, carried from round three); `source_on_regions`, first conjunct (the hypothesis divided by 4πG); `endpoint_split`, the value `none` at F = 0 (the definition of `platformValues`); `family_endpoint`, first conjunct (the definition of F). Vacuous: in one distance coordinate R = 0 and HZ hold for every F and b (`line_HZ`), so the HZ conjunct of the six one-coordinate theorems carries nothing.
- **Central identities recomputed, all hold** (section 9): the forms and the regular zero (t1), the members and their source (t2), the chain and the endpoint conversions (t3), the reversal and the moving zero (t4), the return paths (t5), the flow chart (t6).
- **Five findings beyond the reply.**
  1. **The freedom past Z is a whole function, not a one-parameter continuum.** In one distance coordinate every smooth increasing u with u = r on r ≤ 0 gives the same current −e^(−r)/2 and the same source (t2 (a)); in every d ≥ 2, `diagonal_family` (Lean) gives one solution for every positive longitudinal length a, with a source that does not see a (t2 (c)). The reply says "continuum": weaker than the mathematics shows.
  2. **The members are not relabelings of one another.** A relabeling that keeps the source measure and fixes the exterior is the identity (t2 (f1)); the share at the place where the source total from Z reaches a given value differs between members, and so does the rod between two such places (t2 (f2), (f3)). The non-uniqueness is not a choice of labels.
  3. **Uniqueness rests on analyticity alone.** `analytic_extension_unique` uses no equation of the system; every member p > 0 is outside the analytic class (CHECK A2) and agrees with the analytic member in every exterior reading and every derivative at Z (equal on x ≤ z by `longitudinal_separation`, of class C^∞ by `longitudinal_members`; t2 (e1)). No exterior observation of any order selects the analytic continuation.
  4. **The moving regular zero is a zero of the share relative to a moving grid.** In the grid y = x − z₀ − CT the same line element is T-independent, with velocity V₀(y) − C, and the family member on the moving zero is at rest relative to that grid, share 1 there (t4 (c)). It is consistent with CHECK-PAST-ZERO-3's `regular_zero_of_R`; it shows that the gloss "the velocity crosses Z" holds for a zero that does not move (section 6, the reversal).
  5. **The "no outward return" rests on the orientation of V**, and `inward_path`'s drift hypothesis is stronger than needed: the sharp bound drift < k·√σ(V,V)·(√σ(V,V) − C) suffices (CHECK A4, Lean; t5 (a) to (c)).

## 1. Compilation, axioms, replays

| Check | Result |
|---|---|
| copy | `check_past_zero_4a\PastZero4.lean`, same sha256 as the draft (t0) |
| `lake env lean check_past_zero_4a/PastZero4.lean` (from `patterns_codex2`) | exit 0, 28 s; output `scripts4a\lean\PastZero4_output.txt`: 91 axiom lines, all three standard axioms, no `sorryAx` |
| checker A's appendix | `PastZero4Check.lean` = the draft + `CheckAppendix4A.lean` (copied to `scripts4a\lean\`): exit 0, 24 s, no warning; CHECK A1 to A4 on the three standard axioms (`PastZero4Check_output.txt`) |
| replays (t0) | `forms_agree_iff_R`, `regular_zero_of_R`: identical to `CheckAppendix3.lean`; `work_ruler_defect` and the definitions `Cov` to `Qk`, `FlatSystem`: identical to round three, whitespace aside; `hz_forms`: changed as CHECK-PAST-ZERO-3 asked |
| new in my part | 74 declarations (60 theorems and lemmas, 14 definitions) |

## 2. Verdicts on the declarations (lines 65 to 1943)

The second column is what the Lean statement says, read from the statement itself.

### 2.1 Theorems and lemmas

| # | Declaration (line) | What the statement says | Verdict | Notes |
|---|---|---|---|---|
| 1 | `forms_agree_iff_R` (65) | C ≠ 0: (∀k, Q_k = Q) ⟺ R = 0 at a place | AGREE | replay of CHECK 1; a definitional identity of Q_k |
| 2 | `regular_zero_of_R` (76) | R = 0, F = 0, dF ≠ 0 at x ⟹ dF(V) ≠ 0 and b = (C²/dF(V))·dF | AGREE | replay of CHECK 2; t1 (b). Member: CHECK A3 |
| 3 | `hz_forms` (105) | R = 0 on D ⟹ Q_k = Q on D for every k, and at every regular zero in D: dF(V) ≠ 0, b = (C²/dF(V))·dF | AGREE | CHECK-PAST-ZERO-3's correction applied in full. First conjunct still the definition of Q_k (section 4) |
| 4 | `zero_HZ_iff_contracted` (118) | at a place with F = 0: HZ ⟺ R = 0 | AGREE | t1 (c): with b(V) = C² ≠ 0, R = 0 makes b parallel to dF |
| 5 | `rotating_defect` (146) | constant ruler, a, b orthonormal, l(a) = l(b) = 0, l(j) = 1, 0 < v < C, V = v cos(l)a + v sin(l)b: R = 0 and HZ fails at every place | AGREE | t1 (d): defect(j)(W) = F·v² ≠ 0. Needs three independent directions (d ≥ 3); F = 1 − v²/C² > 0, so the member lies where F > 0, outside the class of Document 6, 3.4 (ii). SPECIFIC (one construction), listed by the draft |
| 6 | `source_on_regions` (247) | familyTotals, G ≠ 0 ⟹ N(B) = C²∫_B div X/(4πG), and volume B = 0 ⟹ N(B) = 0 | AGREE | first conjunct restates the hypothesis (section 4); the second is the content |
| 7 | `defect_tangents` (261) | dF(V) ≠ 0, R = 0 ⟹ defect(u)(w) = F·curl(Pu, Pw), P along V onto ker dF | AGREE | t1 (e) |
| 8 | `tangent_trace_div` (280) | g differentiable at 0, g = 0 on [0, ε) ⟹ g(r)/r → 0 | AGREE | elementary; used by no other theorem |
| 9 | `ruler_blocks` (295) | s symmetric, s(v,v) ≠ 0 ⟹ b(Pu) = 0 and s(u,w) = b(u)b(w)/b(v) + s(Pu,Pw) | AGREE | t1 (g) |
| 10 | `analytic_extension_unique` (309) | two pairs (σ, V), (σ′, V′) analytic on a preconnected D and equal near one x ∈ D are equal on D | AGREE | Mathlib's identity theorem. No equation of the system enters: uniqueness from analyticity alone (point 2) |
| 11 | `zero_velocity` (327) | regular zero, R = 0: p(V)² = C²·p(σ⁻¹p) and V = (C²/p(V))·σ⁻¹p | AGREE | t1 (f): the two roots differ only in sign |
| 12 | `longitudinal_system` (351) | σn = a(Lx)²L, J = a·D, F = f(Lx), b = m(Lx)L, f′ = k·a ⟹ HZ on U, and familyTotals ⟺ currentTotals with X = (kD/2)n | AGREE | t2 (c): the current does not contain a |
| 13 | `longitudinal_div` (410) | div((kD/2)n) = (k/2)·dD(n) | AGREE | |
| 14 | `transverse_period_across_zero` (444) | r(∂_rB − ∂_uA) = B on (l, h) × [a, b], A closed, continuity ⟹ P(r) = r·P′(0) on (l, h) | AGREE | t6 (c), (d) |
| 15 | `defect_pullback_chart` (523) | the defect carried along any C² chart equals its value on the pushed directions | AGREE | |
| 16 | `triangle_period_transport` (546) | q·T(r) = r·T(q) for triangle periods on the signed slices | AGREE | |
| 17 | `symmetric_derivative_of_triangle_transfer` (612) | w₀ closed and its segment identities transferred to w ⟹ dw symmetric | AGREE | |
| 18 | `regular_flow_chart_HZ` (642) | chart (l, h) × S, S open convex, hR on both signs of r, dB_e symmetric at one e > 0 ⟹ dB_r symmetric and r·db = dr∧b on all pairs, every r ∈ (l, h) | AGREE | t6 (a), (b), (e). No Lean statement joins it to #15; the chart's existence (flow and inverse function theorem) and hR = R in the chart are written (comment at 677 to 694) |
| 19 | `diagonal_ruler_data` (706) | positive lengths in an orthonormal basis: the diagonal ruler, J = ∏wᵢ, symmetric, positive | AGREE | |
| 20 | `two_lengths` (750) | a ruler with lengths a, D on two axes and J = aD | AGREE | used by no other theorem |
| 21 | `diagonal_ruler_smooth` (761) | C² lengths give a C² ruler | AGREE | |
| 22 | `diagonal_family` (789) | d ≥ 2, every positive C² a, every f with f′ = k·a and f < 1, every positive C² d: s, v with share f(Lx), σn = a²L, and SliceSystem(true) ⟺ currentTotals with X = (kd/2)n | AGREE | t2 (c). Every positive a gives a solution with a source that does not see a: the freedom past Z is a whole function (section 5, weaker 1) |
| 23 | `ruler_jac_pos` (844) | symmetric positive ruler ⟹ J > 0 | AGREE | |
| 24 | `profile_completion_iff` (869) | given σ, V on open D, symmetric, positive, C²: SliceSystem ⟺ ∃F, b, X, j with currentTotals X, the spatial equation for F, b, b(V) = C²(1 − F), j > 0, σV = b, J(σ) = j, σX = (j/2)(dF − ι_V db/C²) | AGREE AFTER CORRECTION | Empty as a characterization: F, b, j are forced to be the share, σ(V,·), J (CHECK A1), and X then is (J/2)Q. Docstring "The profiles F,b and the current X are chosen before the ruler." → "The ruler s and the velocity v are given. The witnesses are forced: F is the share, b = σ(V,·), j = J (CHECK-PAST-ZERO-4A, CHECK A1) and X = (J/2)Q, so this restates SliceSystem with its derived quantities named. The inverse description (choose F, b, X, j first, then complete σ) is written linear algebra in the comment below; `ruler_blocks` is its pointwise Lean identity." |
| 25 to 36 | `line_eval`, `line_vec`, `line_J`, `line_curl`, `line_HZ`, `line_pos`, `line_dparam`, `line_share`, `line_current`, `line_dglue`, `line_regular`, `line_totals` (private, 944 to 1059) | the one-coordinate members' algebra and regularity | AGREE | `line_HZ`: HZ in one coordinate for every F, b, with no hypothesis (t2 (b)) |
| 37 | `longitudinal_members` (1085) | for every p ≥ 0 and z: C^∞ symmetric positive ruler, V > 0, share = 1 − exp(u), HZ, familyTotals with lineAmount, F(z) = 0, F′(z) = −1 | AGREE AFTER CORRECTION | t2 (a). Add to its docstring: "In one distance coordinate HZ holds for every F and b (`line_HZ`), so the HZ conjunct carries nothing here; the content is the regional balance with one source for every p." |
| 38 | `longitudinal_separation` (1115) | p < q: equal ruler, velocity and share at x ≤ z; at x > z: F_q < F_p < 0 and σ_p(1,1) < σ_q(1,1) | AGREE | t2 (f2), t3 (e) |
| 39 | `longitudinal_diagonal` (1148) | p < q, x > z, exp(u_p) ≥ 2: σ_q(1,1)/F_q < σ_p(1,1)/F_p | AGREE | t3 (g): u²/(u − 1) rises for u ≥ 2 |
| 40 | `longitudinal_all_moments` (1194) | the member, constant in T, is in AllMoments | AGREE | |
| 41 | `varying_longitudinal` (1216) | p(T) any nonnegative C² function: AllMoments | AGREE | AllMoments has no equation in T; the docstring says so |
| 42 | `analytic_longitudinal_unique` (1255) | exactly one pair on ℝ × ℝ in AllMoments with lineAmount, analytic in x at every T, equal to the p = 0 member near some x < z at every T | AGREE | its uniqueness half uses only `analytic_extension_unique`; the system enters existence only. CHECK A2: every p > 0 member is not analytic |
| 43 | `translated_longitudinal` (1296) | any C² translation z(T): AllMoments | AGREE | |
| 44 | `moving_regular_zero` (1316) | z(T) = z₀ + CT: AllMoments; V = C, F = 0, dF(V) = −C, ∂_T F = C, d/dT F(T, z(T)) = 0 | AGREE | t4 (b). The statement is mathematics; its reading: claim M5 and section 6 |
| 45 | `diagonal_common_source` (1355) | d ≥ 2, the source C²·exp(−(⟨e_i,x⟩ − anchor))/(8πG), every p ≥ 0, every z: a SliceSystem(true) member with share lineShare p z (⟨e_i,x⟩) | AGREE | t2 (d): the source depends on the anchor only |
| 46 | `matched_diagonal_families` (1398) | for that source: every p a member; every p, q equal ruler and velocity on ⟨e_i,x⟩ ≤ z; p < q ⟹ different shares at every far label | AGREE | |
| 47 | `velocity_sign_symmetry` (1435) | V → −V keeps F, the contracted curl, Q and every regional balance | AGREE | t4 (a) |
| 48 | `opposite_solution` (1459) | SliceSystem for V ⟹ SliceSystem for −V; at F = 0, −V ≠ V | AGREE | t4 (a) |
| 49 | `reversed_path` (1494) | p′(−T) = V(−T, p(−T)) ⟹ (t ↦ p(−t))′(T) = −V(−T, ·); it equals −V(T, ·) exactly when V(−T, ·) = V(T, ·) there | AGREE | |
| 50 | `family_path_crosses` (1514) | V of class C¹ at z (no T), F differentiable, F(z) = 0, dF ≠ 0, R = 0 at z: an integral curve through z on which F takes both signs in every time neighbourhood | AGREE | |
| 51 | `work_ruler_defect` (1544) | replay | AGREE | identical to round three (t0) |
| 52 | `local_clock_primitive_iff` (1561) | open convex U, F ≠ 0 on U: HZ on U ⟺ some W has dW = b/F on U | AGREE | either sign of F |
| 53 | `relay_endpoint` (1615) | nonzero factors: relay(start, middle ++ [last]) = start/last | AGREE | t3 (a). Telescoping, the transitive argument made explicit |
| 54 | `endpoint_split` (1638) | F = 0 ⟹ `none`, no H with F·H = σ(V,V), no t with (e_C²F)·t = e_C; F ≠ 0 ⟹ (e_B/(e_C²F), σ(V,V)/F), transverse σ(u,u); V → −V leaves the values | AGREE | t3 (b), (d). The `none` is the definition of `platformValues` (section 4) |
| 55 | `family_endpoint` (1671) | e(F + σ(V,V)/C²) = e; F < 0 ⟹ e/(e²F) < 0 and σ(V,V)/F < 0 | AGREE | first conjunct is the definition of F (section 4) |
| 56 | `matched_conversions` (1691) | p < q, x > z, exp(u_p) ≥ 2: the squared scale, A's duration rate, `platformValues` and the longitudinal entry all differ | AGREE | t3 (e) |
| 57 | `longitudinal_share_range` (1716) | at x > z the shares over p ≥ 0 are exactly (−∞, 1 − e^(x−z)]; a tail with exp(u_p) ≥ 2 | AGREE | t3 (f) |
| 58 | `conversions_at_every_far_place` (1753) | at every x > z a p₀ with strict separation of the three values for all p₀ ≤ p < q | AGREE | SPECIFIC (one distance coordinate), listed by the draft |
| 59 | `time_reflected_interval` (1785) | interval with −V at increment t = interval with V at increment −t | AGREE | t4 (d); an identity |
| 60 | `local_readouts` (1793) | symmetric s, r: all intervals equal ⟺ s = r and V = W | AGREE | needs common place labels and time direction for the two descriptions |
| 61 | `comoving_clock_iff` (1820) | s positive: interval = −(Ct)² ⟺ u = tV | AGREE | |
| 62 | `exterior_readouts` (1834) | A = B on open U, both continuous on its closure ⟹ equal on the closure, derivatives equal on U | AGREE | elementary topology |
| 63 | `inward_path` (1853) | g continuous, g(a) < 0, on (a, b): g′ = drift − k·s(V, V + w), k > 0, C² < s(V,V), s(w,w) ≤ C², drift < k(s(V,V) − C²)/2 ⟹ g(b) < g(a) < 0 | AGREE AFTER CORRECTION | Weaker than the mathematics: for C > 0 the hypothesis can be `drift < k*(Real.sqrt (s v v)*(Real.sqrt (s v v) - C))`, larger by k(√s(V,V) − C)²/2 (CHECK A4; t5 (a) to (c)). Exact text for the docstring, if the statement is kept: "The drift bound used here is not sharp: for C > 0, drift < k·√σ(V,V)·(√σ(V,V) − C) suffices (Cauchy–Schwarz for the semidefinite s)." |
| 64 | `longitudinal_signal` (1875) | member p, path past z on (a, b) with velocity V + w, σ(w,w) ≤ C² ⟹ γ(a) < γ(b), z < γ(b) | AGREE AFTER CORRECTION | Add to the docstring's premise list: "the orientation of this member, V > 0 past z (inward); for the reversed solution (σ, −V) of the same slice system (`opposite_solution`) every such path past z moves toward z (CHECK-PAST-ZERO-4A t5 (d))." |

### 2.2 Definitions and examples

| Declaration (line) | Verdict | Notes |
|---|---|---|
| `SliceSystem` (226) | AGREE AFTER CORRECTION | Label "EXPLANATION of the conditional system" → "DEFINITION of the candidate system; its use as the law past Z is UNTRACED (HC, the spatial equation past Z, the regional law on T-slices, NU-8)". Results rest on it, so it is not an EXPLANATION |
| `AllMoments` (238) | AGREE | no equation in T (the draft's closing premise list says so, line 3469) |
| `diagonalRuler`, `lineRuler`, `lineParam`, `lineLength`, `lineVelocity`, `lineShare`, `lineMetric`, `lineAmount`, `continuedLength` | AGREE | the members' data; t2 |
| `relay` (1608), `platformValues` (1629), `intervalSq` (1778) | AGREE | definitions; `platformValues` returns `none` exactly at F = 0 |
| `FlatSystem` (1933) | AGREE | replay, identical (t0); checker B's part uses it |
| examples at 201, 1180, 1207, 1245, 1451, 1502, 1553, 1682, 1907 | AGREE | each a member of its theorem's class |

**Members of each class.** Every class has a member; none is vacuous. In the file: `rotating_defect` (201), `longitudinal_members` and `longitudinal_diagonal` (1180), `longitudinal_all_moments` (1207), `varying_longitudinal` (1245), `velocity_sign_symmetry` (1451), `reversed_path` (1502), `work_ruler_defect` (1553), `relay_endpoint` (1682), and every theorem called by another. Not exhibited in the file, members here: `regular_zero_of_R`, and through it `hz_forms`' second conjunct, `zero_velocity`, `defect_tangents`, `zero_HZ_iff_contracted`, `family_path_crosses`: the p = 0 line member at its zero (CHECK A3); `regular_flow_chart_HZ` and its lemmas: b = a(r)dr + r·β(y) with β closed (t6 (e)); `inward_path`: σ = 1, V = 2C, w = 0, k = 1, drift = 0, g(t) = −1 − 4C²t; the rest have no hypothesis beyond their domains. The task's instruction 4 asked for one `example` per class; these are missing from the file.

## 3. Verdicts on the reply's claims (my part)

Quoted from `CODEX_REPLY_04.md` and the sections K, L, M, O of `CODEX_REPLY_04_COMPLETE.md`.

| # | Claim | Verdict | Exact correction or note |
|---|---|---|---|
| K1 | "One positive source and one fully specified oriented exterior can admit a continuum of smooth continuations past a regular zero. Lean proves this for nonidentity rulers, including in every finite dimension with at least two distance coordinates." | AGREE AFTER CORRECTION | "a continuum of smooth continuations" → "a whole function's worth of smooth continuations: in one distance coordinate every smooth increasing u with u = r on r ≤ 0 gives the same current and source (CHECK-PAST-ZERO-4A t2 (a)); in every dimension at least two every positive longitudinal length a gives the same source (`diagonal_family`). Lean exhibits the one-parameter families `longitudinal_members` and `matched_diagonal_families` in it." Add: "The members' exterior is planar (F and b functions of one coordinate). The members are not relabelings of one another: the source fixes the place labels, and the share at a given source total from Z differs (t2 (f))." |
| K2 | "At each marked far-side place, an explicit family gives continuum many different inferred rulers, clock rates and squared scales." | AGREE AFTER CORRECTION | add "(in Lean in one distance coordinate, `conversions_at_every_far_place`; in two or more, `matched_diagonal_families` separates the share, hence the squared scale and A's duration rate; the ruler comparison there is not in Lean)" |
| K3 | "A stronger regularity hypothesis changes the answer: one explicit exterior germ has **exactly one** spatially analytic continuation." | AGREE AFTER CORRECTION | add "Uniqueness rests on analyticity alone: `analytic_extension_unique` uses no equation of the system, which enters only the existence of the p = 0 member. 'Exactly one' is shown for that germ (one distance coordinate); 'at most one' for every germ in every dimension. Every p > 0 member lies outside the analytic class (CHECK A2) and agrees with the analytic member in every exterior reading and every derivative at Z." |
| K4 | "`profile_completion_iff` gives necessary and sufficient conditions for the whole solution set. The source constrains the divergence of the current. The spatial equation and the positive-ruler completion constrain the remaining profiles." | AGREE AFTER CORRECTION | → "`profile_completion_iff` restates SliceSystem for a given σ and V with its derived quantities named (its witnesses are forced: CHECK A1). The inverse description, in which F, b, X, j are chosen first and σ is completed, is written linear algebra (the comment after the theorem), with `ruler_blocks` as its pointwise Lean identity. The whole solution set is not characterized in Lean." |
| K5 | "Under two-sided R=0, regular matching and exterior HZ, full HZ propagates across the zero in an adapted flow chart. Lean proves the chart statement and pullback identity. The construction of the chart from the transverse flow is written mathematics." | AGREE | no Lean statement joins the two; that hR is R = 0 in the chart (F∘H = r, DH(∂_r) = V/dF(V)) is written as well (t6 (a)) |
| K6 | "At a regular zero put p=dF. Then p(V)≠0, b=C²p/p(V), p(V)²=C²p(σ⁻¹p), and V=C²σ⁻¹p/p(V). With σ and p specified only the sign remains at that event. An oriented exterior trace fixes that sign ..." | AGREE | t1 (f) |
| K7 | "In the higher-dimensional family one can hold the positive source fixed and place the zero on any parallel hyperplane." | AGREE | t2 (d) |
| K8 | The one-coordinate family: "Every member has the same current −exp(−r)/2 and the same strictly positive density C²exp(−r)/(8πG). The complete oriented data agree on r≤0, including every boundary derivative. At each r>0 the native rulers and shares separate." | AGREE | t2 (a), (e1) |
| K9 | "The parameter can even be a nonnegative C² function of T with stationary regional source." | AGREE | the system has no equation in T, so every C² time dependence of slice members qualifies |
| K10 | "In every finite dimension with two distinct axes, `matched_diagonal_families` proves full exterior equality and far-side separation for positive nonconstant source." | AGREE AFTER CORRECTION | "for positive nonconstant source" → "for the positive source C²·exp(−(⟨e_i, x⟩ − anchor))/(8πG), every anchor and every zero z; `diagonal_family` gives the source C²k·∂_n d/(8πG) for every positive C² transverse length d" |
| K11 | "The local construction in orthonormal coordinates allows an arbitrary smooth density by integrating it into the transverse volume; the general density-integral step is written mathematics." | AGREE | |
| K12 | "for G≠0 any assigned nonzero total on a volume-null region rules out the regular continuum class by `source_on_regions`. Once σ,V are specified, N_T on the tested regions is fixed. Finding the actual source on the family's cuts is still NU-8." | AGREE | |
| K13 | "In general three-dimensional data, R=0 can hold with Ω≠0. At F=0, R=0 already implies full spatial HZ." | AGREE | `rotating_defect` needs d ≥ 3 and lies where F > 0; t1 (c), (d) |
| K14 | The GAP for an arbitrarily prescribed exterior; "**STOP** on selecting a member or the parameter k from equality of all Q_k where R=0." | AGREE | |
| L1 | "Every mixed chain with nonzero energy factors gives the same endpoint factor e_A/e_B." | AGREE | Lean carries the telescoping; that each link converts by e_prev/e_next is BEYOND T6.2, DERIVED with HC |
| L2 | "The free member at Z has e_B=e_C>0." | AGREE | |
| L3 | "the undivided longitudinal ruler equation requires 0·H=C². The inverse family-clock equation requires 0·t=e_C. **The missing conversion is the diagonal platform conversion at Z.** The squared scale there equals zero." | AGREE | t3 (b) |
| L4 | "Identifying a particular observer's own surface A.L with this Z remains a **GAP** for an arbitrary arrangement." | AGREE | exact: BEYOND T1.4 (iii) gives it in the round class with all the amount inside (SPECIFIC); for an arbitrary distribution it is NOT YET UNDERSTOOD (NU-1) |
| L5 | "A reconstructs f²=e_C²F, dt_A/dτ_B=e_B/(e_C²F), and the squared ruler h(u,u)=σ(u,u)+b(u)²/(C²F). The longitudinal value is σ(V,V)/F and transverse values are σ(u,u). For F<0 the signed duration rate is negative ..." | AGREE | t3 (b), (c) |
| L6 | "For the explicit common exterior and every fixed x>z, the attainable F form exactly (−∞, 1−exp(x−z)]. At every such x a continuum of members has strictly different signed clock rates, squared scales and longitudinal ruler entries" | AGREE | one distance coordinate; t3 (e), (f) |
| L7 | "A pure reversal with the same σ and e_B gives identical reconstructed diagonal values." | AGREE | t3 (d) |
| L8 | "`local_clock_primitive_iff` gives the exact shared-time integrability condition for stationary coefficients." | AGREE | |
| L9 | "The additive time origin on a disconnected far-side component is also undetermined"; premise table: "An absolute time origin on a disconnected far-side component requires additional synchronization data." | AGREE AFTER CORRECTION | "requires additional synchronization data" → "is fixed by no reading of an observer on a platform (BEYOND T4.5, with HC, HP and HV); a stated continuation, a DEFINITION, fixes it" |
| L10 | "Its inferred squared scale, signed clock rate and longitudinal ruler can differ between interiors at the same place." | AGREE | |
| L11 | "Changing intermediate observers does not select among them." | AGREE | `relay_endpoint` |
| M1 | "With common marks, calibration, exterior fields, source, inputs and detector response, exterior local readings agree through their continuous boundary traces." | AGREE | `exterior_readouts` is topology; that the readings depend on those data only is the registration premise (UNTRACED) |
| M2 | "With the stated future path and relative-speed bound, the explicit inward pair also admits no outward return carrying a difference to A." | AGREE AFTER CORRECTION | add "for the inward orientation of the pair (V > 0 past z); the reversed solutions (σ, −V) solve the same slice system, and for them every path past z moves toward z (t5 (d)). The exterior's oriented trace selects the inward pair." |
| M3 | "After crossing, directional rods and comoving clock comparisons distinguish the local ruler and oriented velocity." | AGREE | the marks can be the source's own: the rod between the places where the source total from Z reaches 1/4 and 3/4 differs between members (t2 (f3)) |
| M4 | "For stationary C¹ velocity at a regular zero, `family_path_crosses` constructs an actual local path on which both signs occur in every time neighborhood." | AGREE | |
| M5 | "For changing data the crossing derivative is ∂T F+dF(V). The all-moment travelling solution z(T)=z₀+CT has dF(V)=−C, ∂T F=C and a comoving trajectory on the zero at all moments. Hence the stationary crossing statement and the moving example can both be tested without changing the definition of Z." | AGREE AFTER CORRECTION | add "The travelling member depends on T at fixed x. In the grid y = x − z₀ − CT the same line element is the T-independent description σ₀(y), velocity V₀(y) − C, in which the member on the moving zero is at rest relative to the grid (share 1 there) and the share's zero lies at y = 2 ln w, w⁴ − w − 1 = 0 (CHECK-PAST-ZERO-4A t4 (c)). So F = 1 − σ(V,V)/C² depends on the grid's motion where the description depends on T, and the moving zero is not a zero of A's clock rate: f² = e_C²F needs ξ_A = e_C∂_T on a description that does not depend on T (BEYOND §1)." |
| M6 | "**GAP** for registration and dynamics of arbitrary physical signals without the path, orientation, drift and detector data above." | AGREE | |
| R1 | "At a fixed time reversing V preserves F, Q, both spatial tests and each regional balance. At a regular zero it changes the oriented velocity." | AGREE | t4 (a) |
| R2 | "The reversed trajectory x(−T) has derivative −V(−T,x(−T)). It follows the sign-only field −V(T,·) exactly when the two evaluations of V agree along that path. For stationary coefficients these are the same unparametrized paths with opposite time orientation. As future-directed members in common time labels their mixed clock terms differ. A full time reversal of a changing configuration reflects σ and the source history too." | AGREE | `reversed_path`, `local_readouts`, `time_reflected_interval` |
| O1 | "`hz_forms` uses R=0 with the exact coefficient and transversality at regular zeros. `forms_agree_iff_R` proves the converse for every k." | AGREE | |
| P1 | Premise row: "Positive regular family split, R=0 or HZ past Z, and the regional law on family moments: **UNTRACED** as physical continuation laws, HC and NU-8." | AGREE | |
| P2 | Premise row: "Chain calibration and diagonal time: **DERIVED** on the domains of BEYOND T4.1/T6.1/T6.2." | AGREE AFTER CORRECTION | add "past Z with HC (UNTRACED); f² = e_C²F and A's diagonal time need ξ_A = e_C∂_T on a description that does not depend on T, so they do not apply to AllMoments members that depend on T" |
| P3 | Premise row: "Analyticity is an extra **UNTRACED** physical hypothesis used for uniqueness." | AGREE | it enters only `analytic_extension_unique` and `analytic_longitudinal_unique` |
| P4 | Premise row: "HP/HV, the speed bound and detector conditions enter the reception result." | AGREE | the orientation is part of HV (M2) |
| V | Verification: exit 0; 91 axiom lines on the three standard axioms; no admissions | AGREE | reproduced |
| W | In words: "The exterior can fix where its regular zero is, which way the family moves there, and every exterior ruler and source reading, while leaving many smooth interiors. ... Changing intermediate observers does not select among them. A crossing observer can distinguish members by comparing rods and motion against common marks." | AGREE | |

## 4. Every empty derivation

| Where | Why it is empty | Check |
|---|---|---|
| `profile_completion_iff` (whole) | with σ and V given, the right side's witnesses are forced: F = share, b = σ(V,·), j = J (CHECK A1), X = (J/2)Q; the only step is that functions equal on an open set have equal derivatives. It restates SliceSystem | CHECK A1 |
| `hz_forms`, first conjunct | Q_k := Q + (k/C²)σ⁻¹R; the hypothesis R = 0 makes the added term zero (carried from round three; `forms_agree_iff_R` is the same identity as an equivalence) | CHECK-PAST-ZERO-3, CHECK 1 |
| `source_on_regions`, first conjunct | the hypothesis C²∫div X = 4πG·N(B) divided by 4πG ≠ 0 | statement |
| `endpoint_split`, `platformValues … = none` at F = 0 | the definition of `platformValues` returns `none` exactly at F = 0 | statement |
| `family_endpoint`, first conjunct | e(F + σ(V,V)/C²) = e is the definition of F | t3 (c) |

**Vacuous conditions** (they hold for every member of the ambient class): R = 0 and HZ in one distance coordinate (`line_HZ`, no hypothesis; t2 (b)). So the HZ conjunct of `longitudinal_members`, `longitudinal_all_moments`, `varying_longitudinal`, `translated_longitudinal`, `moving_regular_zero` and `analytic_longitudinal_unique` carries nothing; in one coordinate the system is the regional balance alone, one equation on two unknown functions.

**Not empty, but what carries the step is narrower than the name suggests:** `AllMoments` has no equation in T, so "at every moment" in `varying_longitudinal`, `translated_longitudinal`, `moving_regular_zero` is slice by slice; the uniqueness of `analytic_longitudinal_unique` uses only analyticity (CHECK A2 exhibits it); `relay_endpoint`, `time_reflected_interval`, `exterior_readouts` are elementary. Every other theorem of my part makes a real step.

## 5. Places stronger, or weaker, than the proof

Stronger than the proof carries:
1. K4 and `profile_completion_iff`'s docstring: "necessary and sufficient conditions for the whole solution set"; "chosen before the ruler" (σ and V are inputs; the witnesses are forced).
2. K2: "inferred rulers" separated "including in every finite dimension": the ruler comparison is in Lean in one distance coordinate.
3. K10: "for positive nonconstant source": one exponential source family in Lean.
4. M5: "an actual moving regular zero" read beside Z: a zero of the share relative to a moving grid, in a description that depends on T; not a zero of A's clock rate.
5. `SliceSystem` labelled EXPLANATION while results rest on it.
6. `longitudinal_members`: HZ listed among its conclusions, vacuous in one coordinate.

Weaker than the mathematics shows (the watering-down check):
1. K1: "a continuum of smooth continuations". The mathematics gives a whole function's worth (t2 (a), (c); `diagonal_family` in Lean for every positive a). And the members differ in a reading free of the labels (t2 (f)), which the reply leaves as "place identification matters".
2. `inward_path`: the drift bound k(σ(V,V) − C²)/2 where k·√σ(V,V)·(√σ(V,V) − C) suffices (CHECK A4).
3. L9: "requires additional synchronization data" where BEYOND T4.5 derives that no reading of an observer on a platform fixes the constant.

No derived result of the sources is called open, "not derived" or "not shown" in my part. The GAP on A.L (L4) is exact (BEYOND T1.4 (iii), SPECIFIC; general NU-1). The GAP for an arbitrarily prescribed exterior (K14) is exact: the Lean members' exterior is planar.

## 6. The points for checker A, and the reversal

### Point 1. msg_1405 and msg_183 against K and L

The author (5 December 2026, msg_1405): "outside the causual boundary, there can be more then one solution. The same will probably apply here." HINT.

The author (19 November 2026, msg_183): "there can be two or more values for  ruler, clock and scale when we use a different frame of reference (B) to do the calculations and convert them to the original frame of reference (A). We can also say that at A.L, there will be no value and it is undefined." HINT. (His message answers the quoted report "For ruler and scale, yes. For the clock, no single value.")

Premises of what follows: HC past Z (UNTRACED); R = 0 or HZ past Z (UNTRACED; empty in one coordinate); the regional law on the family's moments (familyTotals: LAW (T) conditional on H-P, HINT, and D12, OBSERVED; on T-slices UNTRACED, NU-8); the source N_T in the family's units (NU-8); σ, V of class C² (C^∞ in the members); a common e_C; for L the split and A's diagonal time (BRIDGE C1 IMPORT L2, C6; BEYOND T4.1, T6.2 with HC); Z = {F = 0}, the platforms' zero.

**What K gives against msg_1405.** With these premises and without analyticity: one positive source and one oriented exterior, equal in every reading up to and at Z, admit more than one solution past a regular zero: more than two, a whole function's worth (finding 1). In Lean: one-parameter families in one coordinate and in every d ≥ 2, and `diagonal_family` for every positive longitudinal length. The members differ in readings that do not depend on the labels (finding 2). With analyticity added: at most one for every germ, exactly one for the p = 0 germ. The exterior of the Lean members is planar; for an arbitrary exterior the set is the reply's GAP. "The causal boundary" in his sentence and Z: the identification of an observer's own surface with Z is a GAP (L4).

**What L gives against msg_183.**
- "two or more values for ruler, clock and scale": at every far place x > z, a continuum of values of A's longitudinal ruler σ(1,1)/F, A's duration rate 1/(e_C F) and the squared scale e_C²F, one value per continuation (`conversions_at_every_far_place`, one coordinate). In d ≥ 2 the squared scale and the duration rate separate, by algebra from the shares that `matched_diagonal_families` separates.
- "when we use a different frame of reference (B)": for one continuation every chain of intermediate observers gives the same value (`relay_endpoint`, BEYOND T6.2). The values differ because the continuations differ, not because B differs; reversing V gives the same values (`endpoint_split`). Round four does not test whether different families of free observers, each continued past Z by HC, give different continuations.
- "at A.L, there will be no value": at Z, A's longitudinal ruler σ(V,V)/F and A's duration per own time have no value (0·H = C², 0·t = e_C have no real solution); the squared scale has the value zero, the clock rate share √(f²) is zero, the transverse rulers σ(u,u) and the energy factor e_C have values. So "no value" holds for the conversions that divide by F, and the scale has a value, zero. That this Z is A.L: GAP (L4).
- The quoted "For the clock, no single value": for one continuation the rate has one value; the additive constant of A's time past Z is fixed by no reading (BEYOND T4.5).

### Point 2. The job of finding general relativity's premise: the premise by which round four's uniqueness is obtained

- **The premise:** real analyticity of σ and V in the spatial labels on a connected domain that holds both sides of Z (the identity theorem, Mathlib; `analytic_extension_unique`). It enters only `analytic_extension_unique` and `analytic_longitudinal_unique`. No equation of the system enters the uniqueness: any two analytic pairs equal near one place are equal everywhere, whatever they satisfy. The system enters only the existence of the p = 0 member. Label: UNTRACED as physics (no file derives it); the identity theorem is mathematics. The reply's label is right. Analyticity is a statement relative to the labels; here the source fixes them (t2 (f1)), so "analytic in the source's labels" has a meaning.
- **Is it the premise by which general relativity picks one continuation?** The files name general relativity's premise as "one description laid over both sides" of Z (BEYOND §9 (b)), that is HC with HP. Round four shows that this premise, with the slice system, does not select one continuation: the members all satisfy HC and the system, share the exterior and the source, and differ past Z. The premise round four needs for one continuation is analyticity, a further one. Whether general relativity's single continuation is selected by analyticity or by a property of its own equations is not on file, and settling it would mean reading Einstein's equations, which the brief excludes. The burden is on the premise that one description, continued past Z, is selected by the data on A's side: round four shows the data on A's side, every derivative at Z included, do not select it.
- **The observation that could decide.** None on A's side: the smooth members agree with the analytic one in every exterior reading and every derivative at Z (t2 (e1)). A crossing observer can decide: the rod between two places fixed by the source total from Z (t2 (f3): 64/9, 10.0596894085747303343447425029, 13.9017701669356654835568821995 for p = 0, 1/2, 1, in the ruler's units, 30 digits shown; recomputation values), or the share there (t2 (f2)). Under the inward orientation and the speed bound, that reading does not return to A's side (`longitudinal_signal`). The reply names "an oriented crossing, local rod/clock comparisons and source measurements on identified cuts" (closing premise list, line 3585): the same.

### Point 3. M and "can be told apart": every premise before each "admits no outward return"

`longitudinal_signal` (the explicit pair):
1. HC: the member (σ, V) past z, of class C^∞ (UNTRACED past Z).
2. The orientation: V > 0, the family moving to larger x past z (part of HV). The reversed solution (σ, −V) solves the same slice system with the same source (`opposite_solution`); for it every path past z moves toward z (t5 (d)). The exterior's oriented trace selects V > 0.
3. The speed bound: every path has velocity V + w with σ(w,w) ≤ C² (special relativity at a place, BRIDGE C1, IMPORT L2; used past Z, where no platform exists, it is part of HP: UNTRACED).
4. A future time direction, a < b (the family's T).
5. Continuity of the path, and the first-return framing: the path past z on (a, b).
6. For "carrying a difference to A": that a difference reaches A only along such paths, with the exterior σ, V, source, inputs and detector response common (registration: UNTRACED).

`inward_path` (the general barrier): 1, 3, 4, 5 and 6 as above, plus: σ symmetric and semidefinite along the path; C² < σ(V,V) along the path (F < 0 before the first return); HV in derivative form, the barrier's change along the path −k·σ(V, ·), k > 0; the level's drift below k(σ(V,V) − C²)/2.

Stronger than the files carry? No. BEYOND T4.6 (b) uses the same three, HC, HP (with the speed bound) and HV, for a level that does not move; `inward_path` allows a moving level with a drift bound, a wider class. One hypothesis is stronger than the mathematics needs: the drift bound (CHECK A4). The task's instruction 3 (premises first) is met in both docstrings except that `longitudinal_signal` leaves the orientation inside "its HC member": correction in section 2, #64.

What can be told apart: on A's side, nothing among the members (exterior readings equal to every order, under the registration premise); past Z, the ruler, the oriented velocity, the share at a source mark and the rod between source marks (`local_readouts`, `comoving_clock_iff`, t2 (f)).

### The reversal and the moving regular zero against CHECK-PAST-ZERO-3

- **The two readings.** (i) At a fixed T, V → −V maps solutions of the slice system to solutions with the same σ, F, Q and source (`velocity_sign_symmetry`, `opposite_solution`); as future-directed families in common labels the two differ in the mixed terms of the interval (`local_readouts`). (ii) Run backwards in T: the reversed path follows −V(−T, ·) (`reversed_path`); for a description that does not depend on T this is −V(T, ·), the same paths with the opposite time direction; for one that depends on T the time reflection also takes σ and the source at −T (`time_reflected_interval`). The reply states both: AGREE.
- **The moving zero recomputed** (t4 (b)): F(T, x) = 1 − exp(x − z₀ − CT); at the zero V = C, dF(V) = −C, ∂_T F = C, so ∂_T F + dF(V) = 0 and the path dx/dT = V stays on F = 0.
- **Consistent with CHECK-PAST-ZERO-3?** Yes, for its Lean: `regular_zero_of_R` gives dF(V) ≠ 0 on each family moment, and here dF(V) = −C ≠ 0. Its words "the family's velocity is not tangent to Z" and "with R = 0 the family's velocity crosses Z" go beyond its Lean when Z moves: a path crosses {F = 0} where ∂_T F + dF(V) changes the sign of F along it, which follows from dF(V) ≠ 0 when ∂_T F = 0 (`family_path_crosses`). Correction to CHECK-PAST-ZERO-3's wording: "at a regular zero R = 0 gives dF(V) ≠ 0: on each family moment the velocity is transverse to the level F = 0; where the zero does not move, the family's path crosses it (`family_path_crosses`)."
- **What the moving zero is.** With y = x − z₀ − CT the line element −C²dT² + σ₀(x − z(T))(dx − V₀ dT)² becomes −C²dT² + σ₀(y)(dy − (V₀(y) − C)dT)², which does not depend on T (t4 (c1)). In that grid the member on the moving zero has velocity V₀(0) − C = 0 and share 1 (t4 (c2), (c3)); the share's zero lies at y = 2 ln w with w⁴ − w − 1 = 0, w = 1.220744084605759475361685349108831914432, y = 0.3989211564860107029771554367698983567856 (40 digits shown; t4 (c5)), and the family crosses it there. The moving zero is where the x-grid itself moves at the speed C relative to the family; F = 1 − σ(V,V)/C² depends on the grid's motion where the description depends on T. Which grid F refers to for such a description is not on file (BEYOND's HC does not depend on T, and the draft's closing premise list says so, line 3469). Correction: claim M5.

## 7. The premise table as I find it

| # | Premise (as it enters) | Where | Label in its source | Reply's label | Finding |
|---|---|---|---|---|---|
| 1 | HC: σ positive definite, σ and V of class C² across Z | `SliceSystem`, `AllMoments`, all members | BEYOND 2.2 (T-independent there) | UNTRACED | agrees; `AllMoments` widens it to descriptions that depend on T |
| 2 | R = 0 or HZ past Z | `SliceSystem.spatial` | BEYOND 2.2, part of HC | UNTRACED | agrees; both empty in one coordinate (`line_HZ`); two-sided R = 0 with one exterior HZ slice gives HZ near a regular crossing (`regular_flow_chart_HZ`, chart written) |
| 3 | the regional law on T-slices, 4πG in every dimension | `familyTotals` | LAW (T): DERIVED on H-P (HINT) and D12 (OBSERVED); on T-slices a candidate | UNTRACED, NU-8 | agrees |
| 4 | N_T as an observed amount | `lineAmount`, N | NU-8 | UNTRACED | agrees |
| 5 | identification of places between members | every comparison in K, L, M | not on file | "Place identification matters" (no label) | add as a premise (UNTRACED); the difference does not rest on it: the source fixes the labels and the members differ at given source totals (t2 (f)) |
| 6 | analyticity of σ, V in the spatial labels | `analytic_extension_unique`, `analytic_longitudinal_unique` | not on file | UNTRACED (physics); IMPORT (the identity theorem, mathematics) | agrees; the system does not enter uniqueness |
| 7 | the split, F = Γ⁻², f² = e_C²F, ξ_A = e_C∂_T | `platformValues`, `endpoint_split`, L | BRIDGE C1 (IMPORT, L2), C6, D3; BEYOND §1 (a description that does not depend on T) | DERIVED on the local IMPORT, HC past Z | agrees; add: not for members that depend on T (`moving_regular_zero`) |
| 8 | the chain of energy factors | `relay_endpoint` | BEYOND T6.1 (DERIVED), T6.2 (DERIVED with HC) | DERIVED on its domain | agrees |
| 9 | the additive constant of A's time past Z | L | BEYOND T4.5: fixed by no reading (DERIVED with HC, HP, HV); a DEFINITION fixes it | "requires additional synchronization data" | correct to BEYOND's statement (L9) |
| 10 | the speed bound σ(w,w) ≤ C² relative to the family | `inward_path`, `longitudinal_signal` | BEYOND T4.6 (b) with HC, HP, HV; BRIDGE C1 (IMPORT, L2) | IMPORT/UNTRACED | agrees |
| 11 | HV: orientation and alignment of the level; the drift bound | `inward_path`, `longitudinal_signal` | BEYOND 2.2 HV | UNTRACED | agrees; add the orientation by name (#64); the drift bound is stronger than needed (CHECK A4) |
| 12 | registration and detector response | M1, M2 | not on file | UNTRACED | agrees |
| 13 | the grid of a description that depends on T | `AllMoments`, `moving_regular_zero` | not on file (BEYOND's F and f² need a T-independent description; HM: Document 5's placeholder A5:1) | not listed | add (UNTRACED): F depends on the grid's motion there (t4 (c)) |
| 14 | A3.1 to A3.4, SA-4 | readings | DEFINITION (GR_PROMPT 4) | UNTRACED to the three objects | agrees |
| 15 | msg_183, msg_623, msg_1243, msg_1399, msg_1405, msg_1406 | none load bearing | HINT | HINT | agrees: no step of my part rests on a hint |

Law list: LAW (T) (DERIVED, conditional on H-P and D12); the candidate law on T-slices, `familyTotals` (UNTRACED, on the law list); R = 0 or HZ past Z (a hypothesis); special relativity at a place (IMPORT, L2) and the speed bound past Z (HP, UNTRACED); analyticity (a hypothesis on the class, UNTRACED). No textbook law, no continued solution of general relativity and no textbook coordinate system enters my part (searched: no such name in the draft). Word: the draft's `inward_path` docstring says `local light cone` (line 1848); say "the speed bound σ(w,w) ≤ C² relative to the family".

## 8. The proof gate (G1 to G10), my part

- **G3, the number test.** SPECIFIC, all listed by the draft's G8 line: `rotating_defect` (one construction, d ≥ 3), the twelve `line_*` lemmas, the eight one-coordinate theorems from `longitudinal_members` to `moving_regular_zero`, `diagonal_common_source` and `matched_diagonal_families` (one exponential source), `matched_conversions`, `longitudinal_share_range`, `conversions_at_every_far_place`, `longitudinal_signal`. Each goes to the author.
- **G3 and 5a, the counterexample class.** K's non-uniqueness is a counterexample ("one exterior does not fix the continuation"). Its widest Lean class, `diagonal_family`, is general in the dimension, the longitudinal length and the transverse length, and planar in the exterior (F and b functions of one coordinate). It is not "N bodies of arbitrary shape" (msg_1199). Reported for the author.
- **G4.** The zero's place z is free in every member; no region is singled out.
- **G8, as I find it for lines 65 to 1943:** 64 named statements, 37 general and 27 SPECIFIC; 9 examples; no admitted step. Recomputation samples in my scripts (p = 0, 1/2, 1; x = 1/10, 1, 3; C = 1) are recomputations of general identities, not results.

## 9. Recomputations (scripts in `reviews\scripts4a\`, each with its `_output.txt`; every check line True)

| Script | What it recomputes |
|---|---|
| `t0_replay_diff.py` | sha256; the complete reply's block equals the draft; no admission in the code; the copied declarations identical to round three and CHECKLEAN3 |
| `t1_forms_and_zero.py` | the defect alternating; b(V) = C²(1 − F); the regular zero; F = 0: R = 0 ⟹ HZ; `rotating_defect` (defect(j)(W) = F·v²); `defect_tangents`; `zero_velocity` (roots ±); `ruler_blocks` |
| `t2_members.py` | for every smooth increasing u: share 1 − e^u, current −e^(−r)/2, density C²e^(−r)/(8πG); HZ empty in one coordinate; the diagonal family in d = 2 and 3 (share f, HZ, current (kd/2)e_r free of a); `diagonal_common_source`; flatness of g at 0 (orders 0 to 6); the p = 0 member; the labels fixed by the source; F and the rod at source marks, 50 digits |
| `t3_chain_and_endpoint.py` | telescoping; h(V,V) = σ(V,V)/F; 0·H = C², 0·t = e_C; f² = 0 at Z; e_C(F + σ(V,V)/C²) = e_C; reversal; the separation at 50 digits; the share range; u²/(u − 1) |
| `t4_reversal_and_moving_zero.py` | sign symmetry in three coordinates; the moving member's derivatives; its T-independent form in the grid y; the share 1 there; the zero w⁴ − w − 1 = 0 at 40 digits; no zero for y < 0; the interval identity |
| `t5_return_paths.py` | the sharp bound and its gap (√σ(V,V) − C)²/2; its attainment; 300 exact random cases; V + w > 0 and −V + w < 0 past z, 1000 exact cases |
| `t6_flow_chart.py` | hR is the contraction with ∂_r in the chart; the tangential component; r·I′ = I ⟹ I = c·r; equal constants by differentiability; a member of the chart hypotheses |

## 10. Checker A's Lean (`check_past_zero_4a\CheckAppendix4A.lean`, appended to the draft as `PastZero4Check.lean`; exit 0)

| | Statement | What it shows |
|---|---|---|
| CHECK A1 | `check_profile_witnesses_forced` | the witnesses F, b, j of `profile_completion_iff` are the share, σ(V,·) and J at every place of D |
| CHECK A2 | `check_smooth_members_not_analytic` | every member p > 0 of the one-coordinate family is not analytic on the line (from `analytic_extension_unique` and `longitudinal_separation`) |
| CHECK A3 | `check_regular_zero_member` | the p = 0 line member at its zero is a member of `regular_zero_of_R`: dF(V) ≠ 0 there |
| CHECK A4 | `check_inward_path_sharp` | `inward_path` with the drift bound drift < k·√σ(V,V)·(√σ(V,V) − C), C > 0 |

All rest on `propext`, `Classical.choice`, `Quot.sound` only. They are mathematics about the draft's definitions and carry no physics.

## 11. The premise of general relativity this touches (named; nothing compared)

BEYOND §9 (b): one description laid over both sides of Z. Round four makes it exact for the system on file. HC with the spatial equation and the regional law past Z leaves, for one source and one exterior equal to every order at Z, a whole function's worth of continuations, and the members differ in readings free of the labels. A's chain through intermediate observers converts each continuation to one value per place and does not select among them. One continuation is selected only by a further premise, analyticity, which no file derives and which no reading of the exterior, of any order, can test. The burden stays on the premise that one description is continued past Z and selected by what lies on A's side.
