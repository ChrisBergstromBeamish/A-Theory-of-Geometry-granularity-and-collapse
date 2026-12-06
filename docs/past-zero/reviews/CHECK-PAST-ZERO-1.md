STATE (Sat 5 Dec 2026, 07:59 PST, from `date`): COMPLETE. On this file: `check_words.py` 0 hits in my own sentences (6 in Lean names or code spans, 1 in the author's quotation); `check_numbers.py` APPROX 0, CHOICE 3 and VALUE 1, each read: T4.4's "two places" (the mathematics produces it), "three objects" (a label), "R = 0" (the mathematics produces it). Every theorem and every claim judged; scripts c0 to c4 run (every summary line True); the draft's copy and the checker's Lean statements compiled in `LEAN\patterns_codex2\check_past_zero_1\` (exit 0, three standard axioms only). Nothing in `LEAN\patterns_codex` was opened, changed or compiled. No git command.

# CHECK-PAST-ZERO-1: the independent check of Codex's round one on the law past the zero

Checker: a Claude agent, independent of the writer. Brief: `specs\CHECK-PAST-ZERO-1_MESSAGE.md`.

Read in full first: `GR-Dec 3\specs\COMMON_RULES.md`, `PROOF_GATE.md`, `PREMISE_RULE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`. Then: the draft `docs\past-zero\codex_draft\PastZero.lean` (sha256 `010f3c42c644b8cf0ca9463599e9ba7630ddbccc55e54c126fa65774d2a0de0e`, identical, line for line, to the code block of `CODEX_REPLY_01.md`: diff empty); the reply; `codex_tasks\PAST_ZERO_LEAN.md`, `PAST_ZERO_RULINGS.md`, `PAST_ZERO_LEAN_EXCERPTS.md`; `GR_PROMPT.md`; `doc6\derive\LAW_DERIVATION.md`; `doc6\derive\BRIDGE_PROOF.md`; `doc10\derive\BEYOND_GENERAL.md` (sections 0 to 9, 11 to 14 and "For the author"; the worked examples of section 10 are not used by any verdict); the author's msg_611, msg_1396, msg_1397, msg_1399 in the archive. Nothing here is set beside Einstein's equations, and no textbook law is used as a check.

## 0. The result

- **Compilation.** The copy compiles with `lake env lean`: exit 0, no warning, no error. One `#print axioms` line per theorem (18), each `[propext, Classical.choice, Quot.sound]`. The reply's verification output is reproduced exactly. The one `sorry` (line 772) lies inside the module comment `/-! ... -/` of lines 710 to 830; that comment holds no nested `/-` or `-/`, and Lean reports no use of `sorry`.
- **Verdicts.** 18 theorems: AGREE 14, AGREE AFTER CORRECTION 3, DOES NOT AGREE 1. 16 claims of the reply: AGREE 8, AGREE AFTER CORRECTION 8, DOES NOT AGREE 0.
- **DOES NOT AGREE.** `regional_amounts`. The failing step is its docstring's sentence "The two source weights follow from the two clock comparisons". The Lean statement is division of K = G·N by a positive number: it holds for every nonzero divisor, contains no clock comparison, and no other statement or claim uses it (G7: not needed).
- **Empty derivations.** `flux_cancel` (with the share not zero, its conclusion and its hypothesis `ht` are one statement: the converse is proved, CHECK 1). `two_readings`, third conjunct (`1·m = N ↔ m = N`, a tautology that uses no γ, f, F or time). `reading_limits`, second conjunct (a constant tends to itself). `regional_amounts` (an identity of division, as above).
- **The central identities.** All recomputed and all hold: the cancellation (c1), the coefficients at F = 0 and F < 0 (c2, c4), the two readings and their limits (c3), `stationary_source` (c4). The pointwise chain of `exterior_iff` holds at 50 digits on a member with variable rulers, F not constant and V not parallel to dF, second derivatives included (c1 (c)).
- **Four findings for round two** (sections 5 to 7):
  1. The class of `exterior_iff` is HZ on U: the arrangement has no term joining the time and a place, there is one shared time w on U, and σ, V depend on the place only. The draft's table labels the shared time DERIVED.
  2. The equation past Z is not fixed by the equivalence on the platforms' side. For every real k, Q + k·σ⁻¹R/C², with R = ι_V(F db − dF∧b), is free of 1/F and equals Q wherever the shared time holds (c2 (e)). HZ continued across Z, written with no division as F db = dF∧b, fixes it (R = 0); with it, b lies along dF at every place of Z where dF ≠ 0 (c2 (f)). `Through` does not contain it.
  3. If the source is supplied as data, `familyTotals` holds for every family with constant rulers and a velocity with two continuous derivatives, with the source that family defines (CHECK 5), and `Through` is satisfiable (CHECK 6). So existence alone does not fix the far side; which source (NU-8) and which family (NU-1, HP) do.
  4. Reading (ii) uses T, the time the members of one family share. That is the author's "A's time carried inward" (msg_611) for e_C = 1. For e_C ≠ 1, T runs at e_C times A's time at fixed places, and round one moves that factor into N = M_A/e_C. T's moments differ from A's moments by w(x), and from another family's moments by a function of place.

## 1. Compilation, axioms, the `sorry`

| Check | Result |
|---|---|
| copy | `LEAN\patterns_codex2\check_past_zero_1\PastZero.lean`, same sha256 as the draft |
| `lake env lean check_past_zero_1/PastZero.lean` | exit 0 in 12 s; output: the 18 axiom lines only (`reviews\scripts\lean\PastZero_output.txt`) |
| `#print axioms` | all 18 theorems: propext, Classical.choice, Quot.sound; no `sorryAx` |
| the `sorry` | line 772, inside the comment of lines 710 to 830 (`/-! ### Appendix D ...` to `-/`); the template `theorem continuation` is not a declaration |
| the checker's file | `PastZeroCheck.lean` = the draft + `CheckAppendix.lean` (copied to `reviews\scripts\lean\`): exit 0; CHECK 1 to 7 with the three standard axioms (`PastZeroCheck_output.txt`) |
| LEANX replays | `Setting`, `fallerF`, `faller_split_place`, `faller_split`, `energyFactor`, `moving_observer_reads`: statements identical to the excerpts, whitespace aside (c0). Docstrings are shortened. The excerpt's label on `faller_split`'s reading (premise 4, HINT) is not carried, and nothing in the draft needs it, because σ is general (BRIDGE T4). |

## 2. Verdicts on the 18 theorems

The second column is what the Lean statement says, read from the statement itself, not from its docstring.

| # | Theorem | What the statement says | Verdict | Notes |
|---|---|---|---|---|
| 1 | `faller_split_place` | B2's split at a place, h v = v/F, h u = u across | AGREE | LEANX replay, word for word |
| 2 | `faller_split` | the split on U for every velocity below C; T = t + w is the split's time exactly when ∇w = v/(C²F); \|∇w\|² | AGREE | replay |
| 3 | `inverse_ruler` | h(Pp) = p for h = σ + b⊗b/(C²F), P p = σ⁻¹p − V p(V)/C², σ symmetric, F ≠ 0 | AGREE | c2 (b1). Its example proves the conclusion at v = 0 by `simp` without calling the theorem; a member through the theorem with v arbitrary: CHECK 2 |
| 4 | `shared_time_curl` | with b = C²F dw near x (w of class C²): F·(ι_u db)(z) = dF(u) b(z) − dF(z) b(u) | AGREE | c1 (b), every F, w, u, z |
| 5 | `flux_cancel` | if F k = p(V) b − b(V) p, then F⁻¹ P p = σ⁻¹(p − k/C²) | AGREE AFTER CORRECTION | **Empty as a stand-alone derivation**: with F ≠ 0 the conclusion gives `ht` back (CHECK 1, `flux_cancel_converse`; c1 (a2)). It is a rearrangement through b(V) = (1 − F)C². The shared time is not in it: it enters through `ht`, which `shared_time_curl` supplies inside `exterior_iff`. Corrected docstring: "Algebraic rearrangement: with the share not zero, the conclusion is equivalent to `ht`. The shared time enters only through `ht`, which `shared_time_curl` supplies in `exterior_iff`." Its example proves a conclusion by `simp` without calling the theorem; member through the theorem: CHECK 2 |
| 6 | `regular_flux` | s, v of class C² at x ⟹ Q of class C¹ at x; no hypothesis on F | AGREE | c2 (a): Q = adj σ (dF − ι_V db/C²)/det σ, no other denominator. The reply's "JQ and its divergence finite" is prose. It is true where det σ > 0 (J = √det σ is then smooth) and is not in Lean |
| 7 | `clock_and_current` | with f = e√F, F > 0 and F⁻¹P(dF) = q: (C²/f)·P(df) = (C²/2)q and (j/√F)·P(df) = e·(j/2)q | AGREE | the derivative of √ (mathematics) |
| 8 | `exterior_iff` | on open U with F > 0, share differentiable, w of class C², and b = C²F dw on U: `platformLaw` with l = √F ⟺ (a = (C²/2)Q on U and `familyTotals`) | AGREE AFTER CORRECTION | The mathematics holds (c1 (c), 50 digits; a member with v ≠ 0, F not constant and w = −ln(−⟪e,y⟫(2 + ⟪e,y⟫))/(2C): CHECK 7). The correction is to the label and class of `ht`: "`ht` is HZ on U (BEYOND 2.2: on the side of the platforms, the class of Document 6, 3.4 (ii), no term joining the time and a place), with one single-valued w on U (zero periods). It holds by construction for a family built from such a description by B2's split. σ and V are functions of the place only: an arrangement that changes in time is not covered (the reply's own GAP, `slice_derivative`)." `platformLaw` encodes LAW (T) times 1/e with e constant (c2 (b3): √det h·h⁻¹d(e√F) = e·(J/√F)·P(d√F)) |
| 9 | `ruler_det` | det(S + (1/(C²F))·(Sv)(Sv)ᵀ) = det S/F, F = 1 − (Sv)·v/C² ≠ 0 | AGREE | c2 (b2); any finite index |
| 10 | `slice_derivative` | the derivative of H(t − w(y), y) carries −b(z)/(C²F) times the time derivative | AGREE | c2 (d) |
| 11 | `regional_amounts` | for F > 0: (K = G N) ⟺ K/√F = G(N/√F), and (K = G N) ⟺ K/F = G(N/F) | **DOES NOT AGREE** | Failing step: the docstring's sentence "The two source weights follow from the two clock comparisons". The statement holds for every nonzero divisor x (CHECK 3), contains no clock comparison, and is used by nothing in the file or the reply (G7: not needed). It is empty of the physics claimed. Correction: withdraw it under G7, or use the docstring "Mathematics: both sides of K = G·N divided by a positive number. Which weight belongs to the source is not in it." |
| 12 | `moving_observer_reads` | M-4 | AGREE | replay, word for word (c0) |
| 13 | `native_clock` | properStep on (t·v, t) is t for t ≥ 0; properStep(v, 1)·m = N ⟺ m = N | AGREE | c3 (c): the family's line element gives dτ = dT on a member's tangent, for every σ and V. The content comes from the form of the line element. The balance form (dτ/dT)·m = N is the statement's shape, not derived |
| 14 | `two_readings` | f/γ = eF; f/γ·m = 𝓜 ⟺ m = N/F; 1·m = N ⟺ m = N; dT + ⟪u, dT·u⟫/(C²F) = dT/F | AGREE AFTER CORRECTION | Conjuncts 1, 2 and 4 hold (c3 (a)). **Conjunct 3 is empty**: a tautology with no γ, f, F, u or time in it (CHECK 3, c3 (a3)), and it does not call `native_clock`. Corrected conjunct: `properStep C (fun u z => σ u z) v v 1 * m = N ↔ m = N`, by `native_clock`. Corrected docstring: "Reading (ii)'s balance (dτ/dT)·m = N_T on the family's shared time is a premise (UNTRACED, NU-8; the author's msg_1397 'Yes' is a HINT for the time it uses)." |
| 15 | `reading_limits` | N/F → +∞ as F → 0⁺; a constant N → N; N/F < 0 for F < 0; no m with 0·m = N; γ²F ≠ 1 for F ≤ 0 | AGREE | c3 (d). The second conjunct is empty: that reading (ii) stays finite is put in by holding N_T fixed, and the reply says "a fixed finite N_T" |
| 16 | `boundary_positive` | continuous traces and a uniform lower bound c‖v‖² ≤ B(y)(v, v) near x within U ⟹ B(x)(v, v) > 0 at x ∈ closure U | AGREE | its two estimates are hypotheses, stated as UNTRACED physics |
| 17 | `stationary_source` | σ, V independent of t and `familyTotals` at every t with G ≠ 0 ⟹ N_t(B) = N_u(B) for every bounded measurable B ⊆ D | AGREE | c4 (a); one cancellation, not empty |
| 18 | `boundary_law` | K = n on U, both continuous within U at z ∈ closure U ⟹ K(z) = n(z) | AGREE | uniqueness of limits; the continuity of the source density at z is assumed (hn) |

Joint hypotheses. Every theorem's hypotheses can be met together. The draft's 18 examples show it, all with v = 0 or zero fields except `regular_flux`'s constant v; two of them do not call their theorem (3 and 5 above). Members with v ≠ 0 are in CHECK 2 (`inverse_ruler`, `flux_cancel`) and CHECK 7 (`exterior_iff`: v ≠ 0, F not constant, w not constant). They are satisfiability witnesses and carry no physics.

## 3. Verdicts on the reply's claims, sections (a) to (d) and the rest

| # | Claim | Verdict | Exact correction or note |
|---|---|---|---|
| C1 | Lead and (a): "Lean proved its equivalence to the platforms' law and clock step on F>0 ... works for variable rulers, arbitrary directions of motion and every bounded region"; file header "Each such moment is arbitrary" | AGREE AFTER CORRECTION | "on F > 0" → "on every open set U with F > 0 on which the arrangement has no term joining the time and a place (HZ on U, one single-valued w), for σ and V that depend on the place only". Header: "Each such moment is arbitrary" → "Each such moment is arbitrary for fields that do not depend on the moment; for changing fields `slice_derivative` gives the extra term (GAP)". The lead's "The remaining gap is the existence of a family solving that equation through Z, with a source amount measured on its own moments" is narrower than the open items. Corrected: "The open items are: which equation the family writes at and past Z (as the continuation of this one, it is fixed by HZ across Z, F db = dF∧b, which is not supplied); the amount on its own moments (NU-8); a family through Z matching the exterior (`Through`); and the paths (HP)." |
| C2 | (a) the formulas: Q = σ⁻¹(dF − ι_V db/C²), a = (C²/2)Q, (C²/2)∫_B div(JQ) = 4πG N(B); "Direct substitution into LAW gives J P(dF)/(2F)"; F db = dF∧b; P(dF)/F = Q; "without imposing alignment" | AGREE | c1 (a), (b), (c), with V not parallel to dF (c1 (c5)) |
| C3 | (a) table of coefficients at F = 0 and F < 0 | AGREE | c2 (a) to (d); c4: on a member through Z, Q = (−2(1 + x₁), 0, 0) is finite at F = 0 and F < 0. Also exact: h(a,a) = σ(a,a) + b(a)²/(C²F) (c2 (c)); P = h⁻¹ itself is finite at F = 0 |
| C4 | (a) GAP: a closed law on fixed family-time moments for changing sources | AGREE | `slice_derivative`'s coefficient −b/(C²F) is exact (c2 (d)) |
| C5 | (b)(i): the on-file reading compares the member's clock with A's time along its path, carried by the platforms; dτ/dt_A = f/γ = e_C F; m = N/F → +∞; at F < 0 no real γ | AGREE | c3 (a1), (a2), (b2), (d). Along a member, dt_s = dT/F and dt_A = dt_s/e_C (BEYOND T4.1), so dτ/dt_A = e_C F |
| C6 | (b)(ii): dτ/dT = 1, "so m = N_T" | AGREE AFTER CORRECTION | "so m = N_T for a regional total N_T expressed in those units" → "with the balance (dτ/dT)·m = N_T, a premise (UNTRACED, NU-8), m = N_T". dτ/dT = 1 is derived (`native_clock`); m = N_T is that premise. Which time this is: section 7 |
| C7 | (b)(iii): "The missing premise is the conversion of the complete regional source to a family-time measurement" | AGREE AFTER CORRECTION | The choice between the two readings rests on two premises. Corrected: "(1) which time the free observer's balance uses: A's time through the platform at its place (A3.2 and A3.3 as written; M-4), or the family's shared time T (A3.2 and A3.3 read for an observer in free motion; HM, A5:1; the author's msg_1397 'Yes', given after round one, is a HINT for T); (2) the conversion of the complete regional amount to a measurement on T, N_T, including whether N_T = M_A/e_C (UNTRACED; BEYOND T2.3 and section 11 item 5; NU-8)." Neither reading is chosen, as the task asked |
| C8 | (b) STOP: "Choosing a source conversion or supplying a platform by real division at zero changes A3." | AGREE | A3.2 converts through the clock rate f of a platform, which is zero at Z; supplying either would change a definition (the task's STOP list, item 2) |
| C9 | (c) `boundary_law` and `boundary_positive` as two boundary consequences | AGREE | as stated; their estimates are named UNTRACED |
| C10 | (c) "The exact remaining existence statement is `Through`" (and the GAP line "for physically compatible data") | AGREE AFTER CORRECTION | `Through` is stated exactly as a proposition and matches the reply's description. It is not empty (CHECK 6). Corrections: (1) "physically compatible data" is not written down. GAP line → "-- GAP: Through C G U z s₀ v₀ N, with the exterior data meeting `platformLaw` and `ht` on U ∩ D, and N on the regions that meet Z given by the open item NU-8." (2) It does not hold HZ across Z, so the equation it asks for past Z is one F-free choice among Q + k·σ⁻¹R/C² (section 6). (3) Existence alone does not fix the far side: with N supplied, `familyTotals` is one scalar condition per region (CHECK 5; LAW section 7, "one scalar condition per region"); nothing in `Through` makes a solution unique |
| C11 | (c) the premises for the equations of (a) at F ≤ 0 | AGREE AFTER CORRECTION | Add: "HZ across Z, written with no division as F db = dF∧b (BEYOND 2.2: 'past Z it is part of HC'). Without it, the F-free equation past Z is not fixed by the platforms' side (c2 (e1)). With it, b lies along dF at every place of Z where dF ≠ 0 (c2 (f), c4 (c2)): the family crosses Z along the σ-normal." Also, on F > 0, σ positive definite is DERIVED (σ⁻¹ = h⁻¹ + V⊗V/C², from `inverse_ruler`; c2 (b1)), not a domain hypothesis (section 5) |
| C12 | (c) STOP: "A theorem asserting Through for every time-dependent N would contradict stationary_source" | AGREE | It follows: `Through` ⟹ every regional total inside its D is the same at every moment (CHECK 4, `through_forces_stationary`). Exact scope: `Through` fails for N whose totals change in time on some region inside every neighbourhood of z; a time-dependent N whose change lies away from z does not contradict it |
| C13 | (d) the audit of BEYOND's 23 results (sections 4 to 8) | AGREE | 23 results, each listed. GAP for every result past Z, as HC is not derived. Its sharpenings are right: T2.3 (arrival at Z needs a separate argument); T3.3 (uses HP, HZ, HV as well as HC; the cone gives an inward component, not motion "along V"); T4.4 (two places above the larger endpoint, one between, none below both; BEYOND's "below t\* at one" holds only between the endpoints); T4.6 (b) (a start on Z needs forward invariance, since dφ/dT ≤ \|∇φ\|(C − \|V\|) = 0 there) |
| C14 | Verification: exit 0, empty output, then 18 axiom lines | AGREE | reproduced exactly |
| C15 | The premise table | AGREE AFTER CORRECTION | the rows to correct and to add are in section 9 |
| C16 | Last words: "The family's regional equation retains finite coefficients at the zero if its clocks and rulers extend regularly ... A physical account on the far side still requires the amount those observers measure, a matching solution for their family, and the law followed by bodies and light there." | AGREE AFTER CORRECTION | → "The F-free form of the regional law (`familyTotals`) keeps finite coefficients at the zero if the family's clocks and rulers extend regularly. That it is the law past Z needs HZ across Z or another premise that selects it. A physical account on the far side still requires that premise, the amount those observers measure, a matching solution for their family, and the law followed by bodies and light there." |

The file header's gate line ("3 LEANX theorems replayed, 15 new general theorems ... The 18 examples are the requested joint-hypothesis checks") is included in C1 and section 5. Of the 15 new theorems, `regional_amounts` fails G7 and `flux_cancel` is a rearrangement of its hypothesis. Of the 18 examples, 16 call their theorem.

## 4. Every empty derivation

| Where | Why it is empty | Check |
|---|---|---|
| `flux_cancel` (whole) | with F ≠ 0, conclusion ⟺ hypothesis `ht` (one line of algebra through b(V) = (1 − F)C²) | CHECK 1 (Lean, converse), c1 (a2) |
| `two_readings`, conjunct 3 | `(1:ℝ) * m = N ↔ m = N`: true for every m, N; no γ, f, F, u or time | CHECK 3 (`by simp`), c3 (a3) |
| `reading_limits`, conjunct 2 | `Tendsto (fun _ => N) (𝓝[>] 0) (𝓝 N)`: a constant | CHECK 3 (`tendsto_const_nhds`) |
| `regional_amounts` | (K = G N) ⟺ K/x = G(N/x) for every x ≠ 0; the clock comparisons its docstring names are not in it | CHECK 3 |

No other theorem's hypotheses hold its conclusion. `native_clock` gets its content from the form of the line element (dτ = dT on a member), and `stationary_source` and `boundary_law` each make one real step (a cancellation; uniqueness of limits).

## 5. Places stronger, or weaker, than the proof

Stronger than the proof carries:
1. `regional_amounts` docstring: "The two source weights follow from the two clock comparisons" (section 2, #11).
2. `flux_cancel` docstring: "DERIVED from B2 and the derivative of its shared time". The theorem has no shared time in it (#5).
3. File header: "Each such moment is arbitrary". `exterior_iff` covers fields that depend on the place only, in the HZ class (C1).
4. The reply's premise table: "Exterior shared time and common e_C>0: DERIVED relations within the specified family setup". `ht` is HZ on U (the class of Document 6, 3.4 (ii)), DERIVED only by construction for families split from such a description (section 9, row 10).
5. Lead and last words: they treat `familyTotals` as "the family's regional equation" at and past Z, and give existence as the remaining gap. The equation past Z is not selected without HZ across Z (C1, C16; section 6).
6. Gate line: "15 new general theorems". One fails G7 and one is a rearrangement (C1, section 4).

Weaker than the mathematics shows (the watering-down check): one item. The reply's table gives "symmetric positive-definite rulers" as a hypothesis of the domain (labelled EXPLANATION). On F > 0 it is DERIVED: σ⁻¹ = h⁻¹ + V⊗V/C² (`inverse_ruler` gives P = h⁻¹; c2 (b1)), so σ is positive definite wherever the platforms' rulers h are. No derived result is called open, "not derived" or "not shown" where the sources derive it. The (d) sharpenings of BEYOND (C13) are exact statements of what each result's hypotheses carry, not caveats: BEYOND's own steps carry no more.

## 6. The GAP `Through` and the STOPs

- **`Through` is exact as a proposition, and not empty.** A member (CHECK 6, `through_member`, Lean): flat rulers; V = C(1 + ⟪y,e⟫)e with ‖e‖ = 1; share 1 − (1 + ⟪y,e⟫)², zero at z = 0, positive on U = {−1 < ⟪y,e⟫ < 0}, negative just past z; D all places; the source is the one `familyTotals` defines, the same at every moment. On U the same velocity meets `exterior_iff` (CHECK 7). The data are chosen to meet the statement, not offered as physics.
- **What `Through` does not hold.** (1) "Physically compatible data" is in words only. (2) HZ across Z. For every real k, Q_k := Q + k·σ⁻¹R/C², with R := F ι_V db − dF(V) b + b(V) dF = ι_V(F db − dF∧b), has no 1/F and equals Q wherever the shared time holds (c2 (e2), with c1 (b)). Off that class, R ≠ 0: on the shear σ = 1, V = (αy, 0, 0), R = (0, −α²y − α⁴y³/C², 0) (c2 (e1)). So the equivalence on the platforms' side does not fix the equation past Z; F db = dF∧b across Z does (then R = 0 on D). (3) Uniqueness. With N supplied, `familyTotals` is one scalar condition per region on σ and V, and any family with constant rulers and a velocity of class C² meets it with the source it defines (CHECK 5, `familyTotals_own_source`). The far side is fixed by which source (NU-8) and which family (NU-1, HP), not by existence alone.
- **The STOP of (c) follows from `stationary_source`.** CHECK 4 (`through_forces_stationary`): `Through` ⟹ ∃ open D ∋ z with N_t(B) = N_u(B) for every bounded measurable B ⊆ D and all t, u. So a theorem asserting `Through` for every time-dependent N is false (take N whose totals change on regions inside every neighbourhood of z). Writing it as an admitted theorem would admit a false statement; the template is rightly left in the comment. This is a statement about the T-independence required by HC (BEYOND 2.2); A3.1 gives constancy only for a closed system.
- **The STOP of (b)** (C8): exact.

## 7. Reading (ii) and the author's time (msg_1397, msg_611)

The author (5 December 2026, msg_1397): "1. Yes, because it seems like this is what I previously said." It answers whether a free observer reads the amount against the free observers' shared time, the "at once" time of msg_611. The question msg_611 answers there (as the archive file records it): "at once in whose time (the time that the frames with no force share, which is A's time carried inward)". The author (25 November 2026, msg_611): "If that is correct, then the answer to all three of them is yes."

- Round one's reading (ii) uses T, the time of the family's line element −C²dT² + σ(dx − V dT, dx − V dT). On every member dτ = dT (`native_clock`; c3 (c)), so T is the time the members of one family share. It is the free observers' shared time in this sense: yes.
- At a fixed place, dT = dt_s = e_C·dt_A (BEYOND section 1, ξ_A = e_C ∂_T, and T4.1; c3 (b3)). For the family let go at rest at A's place (e_C = 1), T runs with A's time at every fixed place and each member's clock reads it: "A's time carried inward". For e_C ≠ 1, T runs at e_C times A's time; round one moves that factor into N = M_A/e_C.
- T's moments are not A's moments: T = t_s − w(x), so "at once" in T differs from "at once" in A's time by w(x). Two families' T differ by a function of place (BEYOND T4.5). So "the free observers' shared time" is one per family; for families with e_C = 1 the rates agree and the moments differ.
- In Lean, reading (ii) as `two_readings` states it uses no time at all (conjunct 3, empty). The time enters only through `native_clock`.

## 8. Where round one's statements depend on a continuum (msg_1399; listed, not judged)

The author (5 December 2026, msg_1399): "Remember that the universe is granular. The math will break if we try to do this over a consinious universe."

1. The places: a real inner-product space E (every theorem), with real-valued C, G, 𝓜, F.
2. Derivatives of fields of the place: `fderiv` in `curlV`, `Q`, `div`, `platformLaw` (d l), `exterior_iff` (hd), `faller_split` (HasFDerivAt of the shared time), `clock_and_current` (the derivative of √F), `slice_derivative`.
3. Two continuous derivatives and the symmetry of second derivatives: `shared_time_curl` (w of class C²), `regular_flux` (s, v of class C² ⟹ Q of class C¹), `exterior_iff` (hw), `Through` (`ContDiffOn ℝ 2` for σ and V through Z).
4. Neighbourhoods and open sets: `exterior_iff` (IsOpen U, `=ᶠ[𝓝 x]`), `Through` (IsOpen, IsConnected D).
5. Regions: `Regions` (every bounded measurable set, arbitrarily small), `currentTotals`, `familyTotals`, `stationary_source` (Lebesgue integral of a divergence over each region, integrability); N : Set E → ℝ, a total for every such region.
6. The zero as a limit: `reading_limits` (F → 0⁺ through the reals), `boundary_positive` and `boundary_law` (closure, continuity within U, limits of traces), `Through` (z ∈ closure(U ∩ D) and z ∈ closure{F < 0}: places of both signs arbitrarily close to z).
7. Moments: `stationary_source` and `Through` (∀ t : ℝ), `slice_derivative` (a derivative in the moment), the GAP "fixed family-time moments".
8. Paths: `moving_observer_reads`' path clause (HasDerivAt along a path, an interval integral `fdrIntegral`, exp and log, the derivative in the probe's rest amount μ at 0, neighbourhoods of the path's parameters).
9. Steps of the line element: `native_clock`, `two_readings` conjunct 4 (dτ = dT and dt_s = dT/F for every real step; `properStep` a real square root).
10. Densities: Appendix (a), "a density n per family volume, C² div(JQ)/(2J) = 4πG n"; `boundary_law`'s source and curvature densities at z.
11. The determinant and square root: J = √det σ, `ruler_det` (real matrices over any finite index).
12. The appendix's analytic statements: analytic continuation of A's time, forward invariance at the level (a local Lipschitz bound), local time primitives and zero periods (HZ), uniform coercivity, interior C² estimates, Z as a level set of a smooth function.

## 9. The premise table as I find it

| # | Premise (as it enters the draft) | Where | Label in its source | Draft's label | Finding |
|---|---|---|---|---|---|
| 1 | A3.1: every entry once, totals add | N(B), `Setting.M` | DEFINITION (axiom A3.1; GR_PROMPT 4) | UNTRACED back to the three objects | agrees (under the six labels) |
| 2 | A3.2, A3.3, SA-4 | M-4, the readings | DEFINITION | UNTRACED back to the three objects | agrees |
| 3 | A3.4 and "every moment" | `∀ t` in `stationary_source`, `Through`; LAW (T) at each moment | DEFINITION; Document 5 (COMMON_RULES); STUB-AT-ONCE in LAW | not listed | add |
| 4 | LAW (T) | `platformLaw`, second conjunct | DERIVED on H-P (HINT; its formulation the writer's) and D12 (OBSERVED) (LAW Steps 3 to 6, section 11) | DERIVED on its inputs | agrees |
| 5 | H-P | through LAW (T) | HINT (msg_534, msg_641, msg_1214), the formulation an assistant's; carried in general form after msg_1245 | UNTRACED (formulation) | agrees |
| 6 | D12 | the constant G | OBSERVED (LAW P10) | OBSERVED as reported | agrees |
| 7 | the clock step f·a = C²∇_h f | `platformLaw`, first conjunct | DERIVED (CLOCKSTEP; `clockStep_from_conservation`) | DERIVED | agrees |
| 8 | B2: h = σ + b⊗b/(C²F), P = h⁻¹, det h = det σ/F | `inverse_ruler`, `ruler_det`, the encoding of `platformLaw` | mathematics (an identity for every σ, V) | DERIVED | agrees |
| 9 | special relativity at a place | M-4's readings, (b)(i) | IMPORT, reduced (BRIDGE P7; L2) | IMPORT | agrees |
| 10 | `ht`: b = C²F dw on U | `exterior_iff` | BEYOND 2.2, 13: HZ, "HYPOTHESIS past Z (class on the side of the platforms)", the class of Document 6, 3.4 (ii); LAW D0-R: a shared time is not given by the conservation laws and law (T) for an arbitrary distribution | "DERIVED relations within the specified family setup" | correct to: the class (HZ on U) with one single-valued w; DERIVED by construction only for families split from such a description |
| 11 | a common e_C > 0, N = M_A/e_C, l = f/e | `platformLaw`, `exterior_iff` (e = 1 there), `two_readings` | DEFINITION of the family's normalization (BEYOND section 1, ξ_A = e_C ∂_T) | joined to row 10 as DERIVED | name it as the normalization; the term √F de for a varying e is noted in the draft |
| 12 | e = γf, f/e = √F | `clock_and_current`, `two_readings` | DERIVED (BRIDGE C9, E4; D1 in the still class) | cited | agrees |
| 13 | F > 0 on U; σ symmetric positive definite; differentiability, integrability, nonzero divisors | all | mathematics and the class | EXPLANATION (in the reply); "DERIVED mathematics" (in the file's premise list) | correct to "mathematics (domain) and the class": results rest on them, so they are not EXPLANATION. On F > 0, σ positive definite is DERIVED from h (section 5) |
| 14 | continuous traces; a uniform lower bound | `boundary_law`, `boundary_positive` | not on file | UNTRACED as physics | agrees |
| 15 | N_T, and N_T = M_A/e_C | reading (ii) | NOT YET UNDERSTOOD (BEYOND T2.3, section 11 item 5; NU-8) | UNTRACED | agrees |
| 16 | which time a free observer's balance uses | the choice between (i) and (ii) | HM, A5:1 (BEYOND 2.2, section 11 item 6); the author's msg_1397 "Yes" (HINT, after round one) | not named | add |
| 17 | the law on family moments for changing arrangements | the GAP of (a) | P-09, A5:1, A5:10 (LAW section 7; BRIDGE G8) | UNTRACED | agrees |
| 18 | HC | `Through` | HYPOTHESIS (NU-8) | UNTRACED | agrees |
| 19 | HZ across Z, F db = dF∧b | selects the equation past Z | part of HC past Z (BEYOND 2.2) | not named | add (section 6) |
| 20 | HP, HV, HM | (d) | HP DERIVED in the class of Document 6, 3.5 (ii) on the platforms' side, HYPOTHESIS past Z; HV, HM HYPOTHESIS | UNTRACED | agree |
| 21 | totals of regions that cut a grouping | N(B) for every bounded B | not yet understood (msg_1214; LAW section 1 and 9 item 3) | not named | add |
| 22 | 4πG in every number of distance coordinates | `currentTotals` | LAW: 4π is the whole solid angle of three distance coordinates (LAW section 1, Step 5) | "LAW's given normalization" | UNTRACED outside three coordinates; it stands on both sides of `exterior_iff` and carries nothing there |
| 23 | msg_1243 | none | HINT | HINT | agrees |

Law list. Laws met: LAW (T) (DERIVED, conditional on H-P and D12); the clock step (DERIVED); special relativity at a place (IMPORT, labelled); HZ (the class on the platforms' side; a hypothesis past Z); HC, HP, HV, HM (hypotheses on the review list). No textbook law and no part of general relativity's continued solution enters, labelled or not: the draft and the reply name no textbook coordinate system or solution (searched), and the family's description is BRIDGE's.

## 10. Recomputations (scripts in `reviews\scripts\`, each with its `_output.txt`; every summary line True)

| Script | What it recomputes |
|---|---|
| `c0_leanx_replay_diff.py` | the six LEANX statements against the excerpts: identical |
| `c1_flux_cancel.py` | (a) `flux_cancel` and its converse, for every σ, V, p; (b) `shared_time_curl` for every F, w; (c) the chain of `exterior_iff` at 50 digits on a member with variable σ (polynomials), w a polynomial, F the root of C²\|dw\|²F² + F − 1 = 0 (so that the share of V = σ⁻¹b is exactly F), V not parallel to dF: a = (C²/2)Q, X = (J/2)Q, P(dF)/F = Q, div X = div((J/2)Q). The value 3/2 for C in (c) is used only inside this identity check and carries nothing |
| `c2_coefficients.py` | Q's only denominator is det σ; h P = 1; det h = det σ/F; √det h·h⁻¹d(e√F) = e·(J/√F)·P(d√F); h(a,a); the slice coefficient −b/(C²F); R and the non-uniqueness off the shared-time class; b along dF at Z under F db = dF∧b |
| `c3_readings.py` | `two_readings` (conjunct 3 a tautology), along a member dt_s = dT/F and dτ/dt_A = e_C F, at a fixed place dT = e_C dt_A; `native_clock` for every σ, V; `reading_limits` |
| `c4_stationary_and_through.py` | `stationary_source`; the member of `Through` written out (F = 1 − (1 + x₁)², ι_V db = 0, div = −1, source the same at every t); HZ holds there and b is along dF at z |

## 11. The checker's Lean (`check_past_zero_1\CheckAppendix.lean`, appended to the draft as `PastZeroCheck.lean`; exit 0)

| | Statement | What it shows |
|---|---|---|
| CHECK 1 | `flux_cancel_converse` | `flux_cancel`'s conclusion gives `ht` back |
| CHECK 2 | two examples | members of `inverse_ruler` and `flux_cancel` through the theorems, v arbitrary |
| CHECK 3 | three examples | the two empty conjuncts hold with no hypothesis; `regional_amounts`' content for every x ≠ 0 |
| CHECK 4 | `through_forces_stationary` | the STOP follows from `stationary_source` |
| CHECK 5 | `familyTotals_own_source` | with constant rulers and a velocity of class C², `familyTotals` holds on all places with the source it defines |
| CHECK 6 | `through_member` | `Through` is satisfiable |
| CHECK 7 | `exterior_member` and an example | `exterior_iff`'s hypotheses met with v ≠ 0, F and w not constant; the equivalence instantiated |

All rest on propext, Classical.choice, Quot.sound only. CHECK 2 to 7 are satisfiability witnesses: they are not load bearing and carry no physics.

## 12. Words (COMMON_RULES; `check_words.py` on the reply)

Six hits in the reply's own sentences: `counts` (header line), `Flux` and `flux` (docstrings of `Q` and `regular_flux`), `rule` twice (in `chain rule`, a term of mathematics), `ledger`. The names `flux_cancel` and `regular_flux` also carry the word. The author (28 November 2026, msg_727): "What is a flux? Our framework doesn't require it." LAW states the law as totals over regions with nothing passing through a surface. Appendix (d) also uses "massive B" and "a rest-frame clock". These are word corrections for round two; none changes a verdict.

## 13. The premise of general relativity this touches (named; nothing compared)

BEYOND section 9 (b): "one description laid over both sides". Round one replaces it, on the platforms' side, with an exact equivalence between the platforms' law and an F-free law in the family's variables (`exterior_iff`, in the HZ class). Past Z, the description is the family's only on premises the mathematics names: HZ across Z (which selects the equation), the source on the family's moments (NU-8), a matching family (`Through`, not unique), and the paths (HP). The burden stays on those premises; none of them is general relativity's continued solution.
