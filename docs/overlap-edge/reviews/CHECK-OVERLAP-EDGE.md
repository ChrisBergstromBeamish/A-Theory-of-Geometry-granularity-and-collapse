STATE (CHECK-OVERLAP-EDGE, 5 December 2026; started 12:55 PST, report written 13:10 to 13:17 PST, by `date`): COMPLETE. On this report, from `GR\project\tools\` (13:15 to 13:17 PST): check_words 0 in our own sentences; check_numbers APPROX 0, CHOICE 0, VALUE 0; check_L every mention of L referenced; every quotation (the author's and the files') found character for character by fixed-string search (check_quotations pairs quotation marks across the correction texts and reports those as not found). Brief `TR\specs\CHECK-OVERLAP-EDGE_MESSAGE.md` read in full, then COMMON_RULES, PROOF_GATE, PREMISE_RULE, GR_PROMPT, the Iron Man protocol and PHYSICS_FRAMING; the derivation, its Lean (sha256 95d784468a3e6efe…, both copies identical), its script and output, its brief, and the sources it cites. My copy compiled with `lake env lean` (exit 0, five theorems on [propext, Classical.choice, Quot.sound]). My witness file compiled (exit 0). My sympy recomputation: 25 of 25 True. No file changed except this report and my scripts; no git command.

# CHECK-OVERLAP-EDGE: the independent check of OVERLAP-EDGE

Checked: `TR\docs\overlap-edge\derive\OVERLAP_EDGE.md` (259 lines, state COMPLETE 12:53 PST), `OverlapEdge.lean`, `scripts\oe1_identities.py` with its output. Against: its brief `TR\specs\OVERLAP-EDGE_MESSAGE.md`; the author's words in CW (msg_1406, msg_1407, msg_1240, msg_1243, msg_1228 with msg_1229, msg_1378 read whole; eight further quotations of the derivation found character for character by fixed-string search); `GR\doc6\derive\BOUNDARY_DERIVATION.md` (whole, with its last section "The author's answers of 3 December 2026, 16:21 to 16:29 PST"); `BRIDGE_PROOF.md` (whole); `LAW_DERIVATION.md` (D0-K, D0-A, D0-R); `RULERS_BY_POINT_AMOUNTS.md` (sections 0, 6, 7, 7B); `TR\docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md` (sections 2, 6) with `reviews\CHECK-COLLAPSE-DOMAIN.md` (the lines on O-i, V5, V14 to V16, V28); `GR\doc10\derive\BEYOND_GENERAL.md` (sections 3, 8, 9, 11, 12); `TR\plan\QVET_2.md` (FG-b1, DT-15); `TR\docs\cosmo-closure\derive\PART_B_CLOSURE.md` (3.1, P-ID); the Granularity object, its latest candidate file in `TR\library\objects_candidate\` (dated 4 December, 12:35; line 21, Constants on M3, K-M3.8). EDGE_CLOCK.md was not opened (brief: do not rely on it); every place the derivation cites it was read (see section 8). Paper 1 is not used. Nothing here is set beside Einstein's equations. There is no difference between inside and outside L: L names no region in this check; where a symbol L or L_r appears in my scripts it is the value 2G·𝓜/C² (or 2G·𝓜_inside/C²), and there is no difference between inside and outside L.

## 0. The verdicts in one table

| Item | Verdict | Rests on | Empty parts | Gate |
|---|---|---|---|---|
| OE-1 `viewer_depth_along_light_path` | AGREE AFTER CORRECTION (C2, C4) | Lean (algebra) on `hlight` (IMPORT) | (i), (ii), (iv) | GENERAL |
| OE-2 `moment_updated_share` | AGREE AFTER CORRECTION (C13) | Lean (calculus) on its hypotheses | (iii), (iv); (i), (ii), (v) thin | GENERAL |
| OE-3 `boundary_from_total_overlap` | AGREE AFTER CORRECTION (C7, C8, C16) | Lean (algebra); the content is D0-K, in prose | (i), (ii) | GENERAL; (i), (ii) fail G2 |
| OE-4 `own_length_and_registration` | AGREE AFTER CORRECTION (C9) | Lean | none | GENERAL |
| OE-5 `response_overlap_threshold_and_registration` | AGREE | Lean | none | GENERAL |
| Q1 the viewer's ruler | AGREE AFTER CORRECTION (C1, C2, C3, C14, C17); ALARM 2 | both | | |
| Q2 the overlap on that ruler | AGREE AFTER CORRECTION (C6) | prose, except two table rows (OE-3 (ii), OE-5) | | |
| Q3 the f · dr route moment by moment | AGREE AFTER CORRECTION (C4, C5, C13) | both | | |
| Q4 one boundary by both routes | AGREE AFTER CORRECTION (C7, C8, C9) | both ((a) in Lean is a definition and a division) | | |
| Q5 different viewers | AGREE AFTER CORRECTION (C10, C11) | both | | |
| Q6 at the boundary | AGREE AFTER CORRECTION (C2, C12); ALARM 1 | prose (one sentence leans on OE-1 (iii)) | | SPECIFIC step flagged (C16) |

Theorems: 1 AGREE, 4 AGREE AFTER CORRECTION, 0 DOES NOT AGREE. Answers: 6 AGREE AFTER CORRECTION, 0 DOES NOT AGREE. No step of mathematics was found that does not hold. The corrections are about what the Lean carries, labels, two sentences weaker than the file (C1, C6/C7), and sentences stronger than shown (C2, C4, C8, C10, C12).

The main findings, plainly:
1. **The overlap route, read with the total overlap, is the f · dr route in other variables (D0-K), so it gives every condition on W_T(P,x), R6.6b's own-length surface included, not only the registration edge.** The derivation shows it for the registration edge (OE-3) and leaves out the same substitution for R6.6b (my W7, compiled). So msg_1407 (B)'s first half holds for both of Document 6's finite conditions; the overlap route chooses no threshold. Document 6's leading section (msg_1240, msg_1243, HINT) reads R6.6b's surface, not the registration edge, as the causal boundary; the derivation calls the registration edge "P's causal boundary" once (section 5) and attaches (B) to it alone (C5, C6, C7).
2. **ALARM 2: "which is P's own ruler is not fixed by anything on file" is weaker than the file.** BRIDGE C7, C9 and RULERS_BY_POINT_AMOUNTS T8.1 fix the change of the rulers between P and every place as (R-c), the carrier of P's energy factor; what is not fixed is the platforms' rods h (C1).
3. **Most of the Lean is empty in the project's sense** (the conclusion is a definition or a hypothesis in another form): seven conjuncts named in section 2. The physics of Q1, Q3, Q4 (a) and M5 is in hypotheses and prose; the Lean confirms their algebra.

## 1. The compile, and the unused `T`

My copy: `LEAN\patterns_codex2\check_overlap_edge\OverlapEdge.lean` (sha256 95d784468a3e6efe5dce9c8a8f38ad604a2dfb4db1849048f344e0230347aa59, identical to both of the deriver's copies). `lake env lean check_overlap_edge/OverlapEdge.lean` from `patterns_codex2`: exit 0, 7.3 s; the five `#print axioms` lines each `[propext, Classical.choice, Quot.sound]`; no `sorry`, `axiom` or `opaque` (searched). Output kept in `reviews\scripts\OverlapEdge_compile_output.txt`.

Warnings, all of the unused-variable linter, eight (the project manager's list named three):
- `T` at 126:7 and 127:18 (OE-1's flat instance, f ≡ 1 and f_P ≡ 1), 145:20 and 145:45 (OE-1 (iv)'s instance, P's clock rate a constant p), 214:7 (OE-2's instance, a = 0 and b = 1);
- `hx` at 241:70 and `hε` at 242:5 (OE-3), `hE` at 305:64 (OE-4): hypotheses the conclusions do not use (the report says so in its section 14).

**Does an unused `T` mean the moment does not enter where the report says it does?** No. Every unused `T` is in an `example`, none in a theorem statement, and each is unused because that instance holds the clock rates constant by construction. In the theorems the moment enters through `fP T`, `f T (x T)` and `ℓ' T` (OE-1) and through `a T`, `b T`, `φ`, `ψ` (OE-2). Two facts stand beside this:
- The deriver's instances witness only the cases in which the moment does not enter (f, f_P constant; a = 0). My witness file supplies members in which it does: W1 (OE-1 (iii) with f(T, y) = 1 + T²) and W3 (OE-2 with φ = T², a = b = T, and ∫a ≠ 0, so H-W and H-E differ). Both compile.
- In OE-2 the moment enters only through arbitrary functions a, b, φ, ψ: that a is ∂_T ln f at the fixed place and b the f · dr of the step is the docstring's reading, carried by the derivative of a composite function (the deriver's sympy (c) and mine, `OE2_chain_rule_a_plus_b`, True), not by the Lean. In OE-1 (iv) the sending clock rate `fxs` is a free real number, not tied to `f Ts (x Ts)`.

My witness file: `reviews\scripts\CheckWitnesses.lean` (the deriver's file unchanged, with my section `OverlapEdgeCheck` appended; sha256 8ff661bd2c5d4d9f…), compiled in my folder with `lake env lean`: exit 0, no error; `#print axioms` for my theorem W7: `[propext, Classical.choice, Quot.sound]`. Its numerals are labels of witnesses only, as in the deriver's instances.

## 2. Each theorem: what the Lean statement says, and every empty derivation

The project's definition (`theory_repo\codex_tasks\PAST_ZERO_LEAN.md`, item 4): "A theorem whose hypotheses already hold its conclusion in another form is not a derivation". CHECK-PAST-ZERO-1 applied it to an identity of division and a tautology. I apply it in the same way.

**OE-1.** Statement read: for every type E, every C > 0, f, path x, f_P, f_Q, ℓ′, T_s, T_r, with f > 0 and f_P > 0 on [T_s, T_r] and `hlight` ℓ′ = C·f(T, x(T)):
- (i) ∫f_P = (1/C)∫exp(W(f_P, f))·ℓ′. With `hlight` the two integrands are the same function (exp W = f_P/f, so the right integrand is f_P). **EMPTY**: `hlight` multiplied by f_P/(C·f) and integrated. The report's sentence "C·τ_P = ∫e^(W_T(P,x(T))) dℓ_T (PROVED, OE-1 (i))" holds; what carries it is `hlight` (SA-5, IMPORT, reduced) with the definition τ_P = ∫f_P dT. The weight's reading as "the curvature seen from the viewer" (Step 3) is prose (BRIDGE G7).
- (ii) f_P = c·f_Q on the interval ⟹ ∫f_P = c·∫f_Q. **EMPTY**: the hypothesis integrated (linearity). It uses no path: it compares P's clock with Q's over the same shared-time interval.
- (iii) with 0 < m ≤ f along the path, f_P ≤ M, T_s ≤ T_r and integrability: ∫f_P ≤ M/(C·m)·∫ℓ′. Not empty: a monotonicity step. Verified pointwise (`OE1_iii_bound_factor`). **Stated more strongly in prose than proved (C2):** the bound holds at a bounded rods' length; with the clock rate bounded below, the depth has no bound wherever the rods' length has none (`OE1_iii_unbounded_without_f_to_zero`: f = f_P = 1 gives τ_P = T_r − T_s). So "it can have no bound only where the clock rate along the path goes to zero" needs "at a bounded rods' length".
- (iv) share(f_P(T_r), f_xs)·∫f_P = f_xs·∫f_P/f_P(T_r). **EMPTY**: an identity of division; it uses no hypothesis of the theorem except f_P(T_r) ≠ 0. The cancellation M5 states (P's clock rate scaled by any c > 0 leaves the product unchanged) is read off its right side and is not a conjunct; my W4 proves it as a statement (compiled) and `M5_scale_invariance` checks it (True). **For P in motion (C4):** the docstring's share f_xs/f_P(T_r), with f_P = f/γ, is R6.6's share only for quanta arriving across P's motion; R6.6's second line gives s = [f(x)/f(x_P)]·γ_P(1 − u_P·n_P/C), so the product is f(x)·(1 − u_P·n_P/C)·(T_r − T_s) for constant rates: the clock rate cancels, the direction factor does not (`M5_moving_direction_factor_stays`, `OE1_iv_share_for_moving_P_is_transverse_only`, both True).

**OE-2.** Statement read: for every φ, ψ, a, b, T_s, T_r with φ′ = a + b on the interval and a, b integrable:
- (i) Δ(ψ − φ) = Δψ − ∫(a + b): `hφ` integrated (the fundamental theorem of calculus). THIN.
- (ii) ψ′ = a ⟹ Δ(ψ − φ) = −∫b: the two hypotheses integrated. THIN.
- (iii) ψ′ = 0 ⟹ Δ(ψ − φ) = −Δφ. **EMPTY**: the conclusion is ψ(T_r) = ψ(T_s), which its hypothesis states in the form of a derivative.
- (iv) (Δψ − ∫(a + b)) + ∫b = Δψ − ∫a. **EMPTY and not the statement its docstring names**: it is linearity of the integral, true for every ψ, and uses no hypothesis but integrability. The docstring's "(iv) the two differ by exactly ∫ a" (H-W's closed form −∫b minus H-E's −Δφ) holds: it follows from conjunct (i) and linearity. My W2 proves it (compiled); `OE2_general_difference` and the exact family `OE2_family_HW_minus_HE_is_int_a` check it (True), and `OE2_family_int_a_not_zero_when_clock_changes` shows the difference is not zero where the clock at a fixed place changes (C13).
- (v) a = 0 ⟹ ∫b = Δφ: `hφ` integrated. THIN.

All five are GENERAL and true. Their physics (the split of the change of ln f, ψ as the quantum's entry, H-W, H-E) is in the hypotheses and the docstring; the Lean carries the calculus.

**OE-3.** Statement read: for every U_P < 1, U_x < 1, ε > 0, E_cap > 0:
- (i) W(1 − U_P, 1 − U_x) = ln((1 − U_P)/(1 − U_x)), proved by `rfl`. **EMPTY**: the definition of W. The physics sentence of the docstring ("the integral of f · dr between x and P is ln((1 − UP)/(1 − Ux))") is D0-K, in prose, not proved here.
- (ii) E_cap(1 − U_x) ≤ ε(1 − U_P) ⟺ 1 − ε/E_cap ≤ 1 − share. **EMPTY**: D9 with f written 1 − U, divided by E_cap(1 − U_P) > 0 (`OE3_ii_registration_overlap_form`, True). By G2 it is CB-L3's conjunct (R) (`registration_edge_of_every_observer`, on file) with D0-K substituted: no new proof is needed for it (C16).
- (iii) for all u_P, u_x in [0, 1) and σ > 0 there are r_P, r_x ≥ 0 with totals below 1 and share σ. Not empty: a construction (both branches of the minimum checked, `OE3_iii_share_*`, True). **Stated more strongly in the report than proved (C8):** it is proved for real values of the rest; that an arrangement of the class realises every such choice of the values of the rest is not proved (the docstring says so; the report's Q4 (b) writes PROVED without it).

**OE-4.** Statement read, for every topological space X, ε > 0, E_cap > 0:
- (i) at a place with R, L_in, f_x > 0: (for every t > 0, t·R = L_in ⟺ E_cap·f_x = ε·t) ⟺ L_in·ε = E_cap·f_x·R. Both directions checked (`OE4_i_same_t_iff_relation`, `OE4_i_converse`).
- (ii) under that relation, t·R < L_in ⟺ ε·t < E_cap·f_x (`OE4_ii_sides_reversed`).
- (iii) with R ≥ 0 and the two "beyond" equivalences for t₁ < t₂ at every place, no place has ε·t₁ < E_cap·f ≤ ε·t₂ (proof read: from E_cap·f ≤ ε·t₂ to t₂R < L_in to t₁R < L_in to E_cap·f ≤ ε·t₁).
- (iv) intermediate values on a preconnected set with f continuous.
Not empty. Members of (iii) and (iv) exist (my W5 with a positive area radius, W6). The relation is D7b's threshold equal to κ: Λ_x/R = 2ā(x)R(x)/C² (`OE4_D7b_ratio`) = E_cap/ε = e^κ (`OE4_relation_is_e_kappa`). One wording (C9): (ii)'s "where P's one-number calculation has no real clock rate, BEYOND_GENERAL T1.5" is the round class, SPECIFIC there. A consequence the derivation does not state, recomputed as algebra only (`OE4_relation_on_a_stretch_means_fR_same`): on a stretch of clock surfaces with the same amount inside, the relation holds on every surface of the stretch exactly when f(x)·R(x) is the same on all of them. Whether an arrangement does that is not on file.

**OE-5.** Statement read: for positive k, f_x, g, θ, ε, f_P: (for every E > 0, θ ≤ k·f_x·E·g ⟺ ε·f_P ≤ E·f_x) ⟺ θ = k·g·ε·f_P. Both directions read; `OE5_same_threshold_iff` True. Not empty. Its premises (P13 UNTRACED for B's placing, STOP-4 for the product, D8 HINT) are named in the report.

**Every empty derivation, in one list:** OE-1 (i), (ii), (iv); OE-2 (iii), (iv); OE-3 (i), (ii). Thin (the fundamental theorem of calculus on the hypotheses): OE-2 (i), (ii), (v). **A member of each class:** every theorem's hypotheses can be met together: the deriver's instances, and mine for the classes they leave without one (W1, W3, W5, W6).

**The deriver's script.** I reran nothing of it; I read it. Its lines j_* (msg_1403) assign C·τ = ℓ and then test that assignment: they carry only the flat instance, which OE-1's flat example carries. Its line g_one_surface_condition tests one direction of OE-4 (i). Every identity it tests for OE-1 to OE-5, my script tests independently, with both directions where there are two; its Granularity lines (i) I read and did not repeat.

## 3. The answers

### Q1. The viewer's ruler. AGREE AFTER CORRECTION. Rests on both.

What holds: C·τ_P = ∫e^(W_T(P, x(T))) dℓ_T on `hlight` (Lean OE-1 (i), algebra; recomputed `OE1_i_integrand`); the ratio between observers (OE-1 (ii)); the finite depth at a bounded rods' length (OE-1 (iii)); the time enters only as P's clock reading along the path, no C·(time) leg is added (msg_1403; the flat instance). The five GAPs are exact and are the needs of the moment-by-moment version. The Granularity hint test holds as stated: the object as written (line 21: "one unit for every space"; Constants on M3, "one step common to every observer and epoch" NOT FIXED, K-M3.8) holds nothing that changes along the path back in time; what changes is the share, by the bridge (D1).

Corrections:
- **C1 (ALARM 2; weaker than the file, item 9).** Section 3, Step 4, last paragraph: replace "The mathematics gives the three readings; which is "P's own ruler" is not fixed by anything on file, and none is chosen. The one P reads with its own instruments without carrying a rod is (R-b)." by: "On file, the change of the rulers between P and every place, the change that the integral of f · dr gives (the author's msg_1228 and msg_1229), is (R-c): the rods of P's make, carried by the carrier of P's energy factor, read a step of the platform along the carrier's motion as s_T(P,·) times the platform's own reading and across it the same (BRIDGE C7, C9; RULERS_BY_POINT_AMOUNTS T8.1, item 3). Along the light's path the carrier moves along the path (C10: every direction of passing gives a carrier), so each step reads s_T(P,·)·dℓ_T. Not fixed on file, exactly: the platforms' own rods h, the lengths between places of an arrangement that is not round (RULERS_BY_POINT_AMOUNTS T8.3, T8.6; BRIDGE section 9, item 1), on which all three readings rest through dℓ_T (GAP-3). (R-b) is P's clock reading of the light's flight, times C; (R-a) is the platforms' rods, with no factor between observers." And in section 0, item 1, replace "The mathematics gives all three and selects none." by "On file, P's ruler in the sense of msg_1228 and msg_1229 is (R-c) (BRIDGE C7, C9; RULERS_BY_POINT_AMOUNTS T8.1); (R-b) is P's clock reading times C; the platforms' rods h, on which all three rest, are not fixed on file for an arrangement that is not round."
- **C17.** Step 4 (R-c): after "Along the path, with the carrier moving along it: ∫e^(−W_T(P,·)) dℓ_T" add "over the parts of the path at or below P's clock rate; at a place above it no carrier of P's energy factor exists (BRIDGE C1: the speed is real only for Γ ≥ 1), and BRIDGE A4 takes the carrier of that place's energy factor passing P".
- **C2.** Step 6: replace "it can have no bound only where the clock rate along the path goes to zero" by "at a bounded rods' length it can have no bound only where the clock rate along the path comes arbitrarily close to zero; with the clock rate bounded below, it has no bound wherever the rods' length has none". The same in section 8, third bullet ("every observer's depth on its clock ruler has no bound only along paths reaching places where f → 0" gains "at a bounded rods' length").
- **C3.** Step 3: replace "(BRIDGE G7, DERIVED for the metric of the slice)" by "(BRIDGE G7, DERIVED for an arrangement that does not change in time, along straightest paths of the rods from P; at a moment of an arrangement that changes, the metric of the slice is P-09, GAP-3)".
- **C14.** Premise P1: BRIDGE labels B4 and B6 DEFINITION and B5 DERIVED; write "DEFINITION (A3.2); BRIDGE B4, B6 DEFINITION, B5 DERIVED".

### Q2. The overlap on that ruler. AGREE AFTER CORRECTION. Rests on prose, except two table rows.

What holds: a ruler assigns a number to each place and changes no value of an overlap at a place, so on every ruler the overlap alone gives a falling chance, not an edge (COLLAPSE_DOMAIN R2, checked there), except bounded supports; a limit brought to a finite reading is of the zero kind. This is prose, on definitions on file; the Lean carries only the C-a row (OE-3 (ii)) and the C-b on O-i row (OE-5). Every candidate is reported.

- **C6 (stated more strongly than shown, and a result left out).** Section 4, "So, plainly", and section 0, item 2, last sentence: replace "What makes an edge that each observer has as its own: a positive threshold on the observer's own reading of the TOTAL response overlap, 1 − s ≥ 1 − ε/E_cap (OE-3), which is C-a." (and the paragraph's "What would make an edge that is each observer's own and separates observers joined by a net force: a positive threshold … E_cap finite.") by: "Thresholds on the observer's own reading of the TOTAL response overlap give edges that each observer has as its own; by D0-K every condition on W_T(P, x) is one. Two are on file: the registration edge, 1 − s ≥ 1 − ε/E_cap (OE-3 (ii); C-a; E_cap finite, STOP 2), and R6.6b's own-length surface, 1 − s ≤ 1 − R(x)/Λ_x, that is (1 − U(x_P))·R(x) ≤ 2G·𝓜_inside(x)/C² (D7b with D0-K; CHECK-OVERLAP-EDGE W7). Each separates observers joined by a net force (I2). The overlap read as the total chooses no threshold of its own." Recomputed: `R66b_overlap_form_positive_factor` (True): (1 − R/Λ_x) − (1 − s) = (1 − U_x)(L_in − (1 − U_P)R)/((1 − U_P)L_in), a positive factor times R6.6b's own inequality; Lean W7 `own_length_surface_from_total_overlap`, compiled.
- The derivation's section 1 writes "his edge is the observer's causal boundary". With that, Q2's "edge" (a finite crossing of a threshold) and the author's edge are different words: the corrected text above keeps them apart.

### Q3. The f · dr route on the same ruler. AGREE AFTER CORRECTION. Rests on both.

What holds: OE-2's general form with the exchange term ψ(T_r) − ψ(T_s) (STUB-AT-ONCE-5); H-W gives ln(1/s_γ) = ∫b, the f · dr of each step read at the moment the light takes it; H-E gives s_γ = f(T_s, x)/f(T_r, x_P) for P on a platform; they differ by exactly ∫∂_T ln f dT along the path (recomputed in general and on an exact family; Lean via my W2); with no change in time both are Document 6's W_T (D9's instance). Neither H-W nor H-E is derived: stated so.

- **C5 (against the leading section of Document 6).** Section 5, first sentence: replace "x lies on or beyond P's causal boundary for that path exactly when E_cap·s_γ ≤ ε" by "x lies on or beyond P's registration edge for that path exactly when E_cap·s_γ ≤ ε (Document 6's last section, on the author's msg_1240 and msg_1243: the registration edge is never called the causal boundary)".
- **C4.** Section 5 (iii), and OE-1 (iv)'s docstring: after "s_γ = f(T_s, x)/f_P(T_r)" add "for P on a platform; for P in motion the share carries R6.6's direction factor, s_γ = [f(T_s, x)/f(T_r, x_P)]·γ_P(1 − u_P·n_P/C), which is f(T_s, x)/f_P(T_r) with f_P = f/γ only for quanta arriving across P's motion".
- **C13.** OE-2's docstring (iv), and the report's citation of it: the Lean conjunct (iv) is the linearity identity (Δψ − ∫(a + b)) + ∫b = Δψ − ∫a; "the two differ by exactly ∫a" follows from conjunct (i) with linearity (CHECK-OVERLAP-EDGE W2). Either cite it so, or replace conjunct (iv) by W2's statement.

### Q4. One boundary by both routes. AGREE AFTER CORRECTION. Rests on both.

What holds: (a) with U the total response overlap, W_T(P, x) = ln((1 − U(x_P))/(1 − U(x))) and the registration edge is a threshold on P's own reading of the deficit, exactly (D0-K substituted; Lean OE-3 (i), (ii) carry the definition and the division). (b) The pairwise overlap does not fix the share (for real values). (c) OE-4 in full; the difference ln(Λ_x/R(x)) − κ when the relation does not hold; nothing on file supplies Λ_x/R(x) = E_cap/ε (I searched Document 6, BEYOND and RULERS_BY_POINT_AMOUNTS: no such relation).

**Label of the reading the brief names (item 4 of "How to check").** The derivation does not read msg_1378's overlap as D0-K's total: it reads msg_1378 ("the overlap of the particle observing, and the particle being observed in m3,1") as pairwise and shows that a pairwise overlap does not fix the share (OE-3 (iii)); it reads msg_1381 ("every particle has an overlap with every other particle within the causal boundary") as the total. Both are readings. What carries Q4 (a), with labels:
- 1 − f = Σ_j u_j: D0-K, DERIVED (law (T) on H-P, HINT; D12 OBSERVED; Green's function theorems, mathematics).
- u_j and U named "the response overlap O-i": COLLAPSE_DOMAIN's DEFINITION, resting on QVET_2 FG-b1 (the author's words, HINT: gravity's overlap is reading (i), "ANSWERED ON FILE"); the overlap (i) as a quantity in mathematics for every arrangement is DT-15, "Not yet understood" on file.
- U taken at a point (a probe at y), not over the observing particle's wave: a further reading. For a spread wave, O-i of P with the whole arrangement is 1 − (the mean of f over P's shares), not 1 − f_P.
- "This is the unification msg_1406 points at": a reading, UNTRACED. The identity is D0-K, renamed; it is not a second route that arrives at the same place.

Corrections:
- **C7 (a reading labelled; and a result left out, item 9).** Section 6 (a): replace "This is the unification msg_1406 points at, in exact form: the integral of f · dr between the places P and x is the logarithm of the ratio of the complements of their total overlaps with the arrangement, which is msg_493's "curvature of the overlap" and msg_1073's "Field --> A result of Curvature and overlaps", read through D0-K." by "In exact form, by D0-K: the integral of f · dr between P and x is the logarithm of the ratio of the complements of their total overlaps with the arrangement. That this U is the author's overlap (msg_1406, msg_1381; msg_493, msg_1073) is a reading, UNTRACED, resting on QVET_2 FG-b1 (HINT) with DT-15 (the overlap (i) as a quantity for every arrangement: not yet understood); taking U at a point, not over the observing particle's wave, is a further reading." And replace "Both halves of msg_1407 (B) hold for it" by "Both halves of msg_1407 (B) hold for it, and, by the same substitution, for R6.6b's own-length surface: the overlap route with the total overlap gives that surface exactly (1 − s ≤ 1 − R(x)/Λ_x; CHECK-OVERLAP-EDGE W7), and R(x) ≤ Λ_P(x) is the same condition in each observer's own units (D7b). So the two routes are one statement for each of Document 6's finite conditions; the overlap route does not choose between them. Document 6's last section (msg_1240, msg_1243, HINT) reads R6.6b's surface as the causal boundary and does not call the registration edge so." The bottom line of Q4 then reads: the routes are one statement (D0-K) for the registration edge and for R6.6b's surface; OE-4's relation is the condition for the two thresholds to agree, not for the two routes to agree.
- **C8.** Section 6 (b), "(PROVED, OE-3 (iii))": add "for real values of the rest; that an arrangement of the class realises every such choice of the values of the rest is not proved".
- **C9.** Section 6 (c) (ii): after "BEYOND T1.5" add "(round class, SPECIFIC there)". The same in OE-4's docstring (ii).

### Q5. Different viewers, different distances. AGREE AFTER CORRECTION. Rests on both.

What holds: zero ∫f · dr gives the same edge, the same R6.6b surface and the same weights (I1; OE-1 (ii) with c = 1); a net force gives both differences at once (I2; inverse factors for (R-b) and (R-c)). M1 to M4: each premise named, each label right (M1, M2 UNTRACED; M3, M4 on file). The observation is named (the largest redshift factor at which any quantum from a place is registered, compared between observers on platforms at different clock rates; for M1 and M5, the durations read on own clocks for one received signal).

- **C10 (M5 stated more strongly than shown).** Section 7, M5 row and section 0, item 5: replace "so any edge set by an energy times a duration on the same receiver's clock against ħ is a merge" by "so any edge set by an energy times a duration on the same receiver's clock against ħ holds no level of the receiver's clock rate: it removes the one-for-one shift by the f · dr between observers (I2). Observers on platforms at different places still get edges that differ through the shared-time durations of their light paths, and for an observer in motion R6.6's direction factor (1 − u_P·n_P/C) stays". The brief's summary "Five readings give every observer the same distance" is, exactly: five readings remove the f · dr between observers from the edge (the derivation's own sentence after the table says this).
- **C11 (item 8: the list is not complete).** Three more readings remove the observer's clock rate from the edge, by the derivation's own findings and COLLAPSE_DOMAIN's definitions, and are not in M1 to M5:
  - M6, C-b on O-ii (ρ_𝒫 ≥ 1/n_A): shares of action are the same numbers in every observer's units (section 4 table; section 6 (b)). Premise: STOP-2 (what a place is), STOP-4 (which product).
  - M7, C-b on O-iii at one moment (|A_AB| ≥ (n_A n_B)^(−1/2)): the share changes no size of the action coefficients (COLLAPSE_DOMAIN section 2, cd1 (h)). Premises: A1 (STOP-1), A3, A5 (UNTRACED).
  - M8, C-b on O-i (O-i(A|B) ≥ 1/n_A), written "In A's units" (COLLAPSE_DOMAIN section 2; its summary table: the observer's clock rate does not enter): observers at the same place joined by a net force (by acceleration) get the same edge; observers at different places differ through the kernel only. Premises: P13 (UNTRACED), STOP-4.
  Each is the one-boundary step for observers at the same place. The observation that decides: the same as for M1 to M5, and, for observers at the same place in different motion, the deepest place each registers from (under D8 with R6.6's second line it moves with the motion's f · dr; under M6 to M8 it does not).

The premise of general relativity touched is named: one boundary for every observer. The burden is on it.

### Q6. At the boundary. AGREE AFTER CORRECTION. Rests on prose.

What holds: at the registration edge nothing is undefined (W = κ finite, clock rate e^(−κ)·f_P > 0, finite depth). (α) stops only at Z, one set for every observer (BEYOND T1.2, DERIVED). (β) has s̃_P² = 1 − Λ_P/R → 0 on P's own surface (T1.5, round class, SPECIFIC; general: NU-1). Nothing is required to hold at a boundary. Recomputed as a TOY CHECK in the round class (not load bearing; there is no difference between inside and outside L): (α) is zero only at r = L_r for every P (`Q6_alpha_zero_only_at_r_eq_L_for_every_P`); (β) is zero at r = L_r/f_P (`Q6_beta_zero_at_own_surface`); ∫dR/s̃² has no bound at a simple zero (`Q6_beta_time_without_bound_at_simple_zero`).

- **C12 (a reading labelled; never settled by a new meaning of the author's words).** Section 8, second bullet: replace "msg_1407 (A) … holds in exactly this form: in each observer's own (β), on its own-length surface, with that observer's time." by "msg_1407 (A) holds in this form only with "A's time" read as the time of the observer in whose calculation the boundary is, which (β) takes as the clock at infinite distance (BEYOND T1.1 (β); msg_1243, HINT): that reading is UNTRACED. Read with A the observer at infinite distance, A's time has no bound only at Z (T1.3 (ii)), which in the round class with all the amount inside is A's own surface (T1.4 (iii)); at every other observer's own surface where f > 0 it is finite (T1.3 (i); BEYOND section 12, alarm 2). The unbounded (β) time on P's own surface is a step of this derivation (T1.3 (ii)'s mathematics applied inside (β), at a simple zero, round class): not on file, SPECIFIC, flagged."
- C2 applies to the third bullet.

## 4. The three alarms, answered (premises first)

### ALARM 1: Q6 beside msg_1407 (A) and msg_1243

The author's words. The author (msg_1407, 5 December 2026): "yes to both questions above", to the session's question (A): "the curvature was 0 at the edge, and at t=infinity": on file, what is zero at each observer's causal boundary is the clock rate (A's time reaches infinity there) … Can "curvature was 0" be read as "the clock rate was 0"? (the session's text, archived with his answer). The author (msg_1243, 3 December 2026): "The causal boudary of the frame of reference we're doing the calculations in." The author (msg_1240, 3 December 2026): "The definition of the causual boundary is where the math breaks down."

Premises of Q6, with labels: A3.2 and the bridge (DEFINITION, DERIVED); D6 (mathematics); BEYOND T1.1 (DEFINITION of (α) and (β)); T1.2 (DERIVED); T1.3 (DERIVED; (ii) on HC, HP for reaching Z, NU-8); T1.5 (round class, SPECIFIC; law (T) on H-P HINT; the joined rulers on premise 4 HINT; A3.3 in its one-number form inside (β), Einstein's definition, named as such); the (β) time step (this derivation's, prose, round class); D8 (HINT) and E_cap (STOP 2) for the registration edge.

**Whose clock rate, in whose units.**
- In (α): the clock rate of the place x in P's units, f(x)/f_P (A3.2 conversion), or f(x) in A's units: zero only at Z, the same set for every observer whose clock rate is finite and not zero (D6, T1.2).
- In (β): P's one-number clock-rate share s̃_P, in P's units with P's number laid over every place: zero on P's own surface R = Λ_P (round class).

**Does Q6 put every observer's causal boundary in the same place?** No. Q6 calls Z the place where (α) stops; it does not call Z any observer's causal boundary. It puts each observer's boundary (where that observer's calculation breaks down, msg_1243) on that observer's own surface, where its (β) clock rate is zero: different surfaces for observers joined by a net force (I2). So Q6 says both: each observer's boundary is where the clock rate is zero in its (β), and it is not where the (α) clock rate is zero.

**What reading of msg_1407 (A) each branch needs.**
- Branch (β), Q6's: "the clock rate" is the clock rate in the one-number calculation of the observer whose boundary it is; "A's time" is that observer's time, which (β) takes as the clock at infinite distance (T1.1 (β)). Carried in the round class only (T1.5; general NU-1); the unbounded time is the derivation's own step (C12). The (β) calculation carries one number for the amount from P to every other observer, the definition GR_PROMPT section 1 names, which holds only where the integral of f · dr from P is zero (BEYOND T1.1). So in this branch the boundary is where the calculation of one fixed number breaks down. BEYOND section 12, alarm 1 records the same.
- Branch (α): "the clock rate" is f (or f/f_P) and "A's time" is the time of the observer at infinite distance, literally. Zero and without bound only at Z (T1.2, T1.3 (ii)), one set for every observer joined by a finite f · dr: that branch is the merge (the zero kind, D6). It reads against msg_1119 and against msg_1407 (B)'s "not that every observer gets the same distance", both of which the author said yes to.
- Branch (registration): the clock rate at the registration edge is e^(−κ)·f_P > 0 and every reading has a value, so (A) holds there in no reading; with msg_1240 the registration edge is not where the mathematics breaks down. Document 6's last section says the same.

Of the three branches on file, only (β)'s own surface, R6.6b's, holds (A), msg_1119 and msg_1407 (B) together, and it does so in the round class. For that surface, (B)'s first half holds by the overlap route read with the total overlap (W7) and its second half by D7b. The derivation attaches (B) to the registration edge only (C7). None of this decides anything against the author's words. The result that the literal reading of (A) gives one set for every observer (branch (α)) rests on D6 and T1.2 (mathematics, DERIVED) and, for A's time without bound, on HC and HP (NU-8); the burden is on the one-boundary premise.

### ALARM 2: Q1, "the mathematics does not say which one is P's ruler"

The author (msg_1406, 5 December 2026): "This will be the ruler that measures the distance." The author (msg_1228, 3 December 2026): "We already showed this, it's just f dot dr." The author (msg_1229, 3 December 2026): "I feel like we need to make the proof that shows how the curvature of two points derived from f dot dr lets us calculate the change in rulers, mass and scale."

Premises of the derivation's sentence: BRIDGE B6 (a length has no factor in A3.2's change of units: DEFINITION), BRIDGE C1 to C10 (DERIVED, special relativity at a place IMPORT reduced), OE-1 (ii) (on `hlight`, IMPORT).

**Does a document on file fix which length is the observer's own? Yes, for the change of the rulers between P and every place.** RULERS_BY_POINT_AMOUNTS T8.1, item 3 (DERIVED; Lean `bridge_between_two_places`): "Taken between P and Q, the observer carrying P's energy factor passes Q with γ = Γ(P, Q), in any direction, and reads Q's rods Γ along its motion and 1 across (BRIDGE C1 to C7, D3, (viii); Lean `bridge_between_two_places`, General/Scale.lean). This is the change of the rulers, of the amount each observer reads and of the scale that msg_1229 asks for, between every observer and every other." BRIDGE C9: what the carrier carries from P is "P's energy factor (C2), and clocks and rods of the make of P's". That is (R-c). What the file leaves open is the platforms' own rods h, the lengths between places of an arrangement that is not round (T8.3, T8.6; BRIDGE section 9, item 1), and, for one step, which direction the carrier passes in (C10), which along the light's path is the path's own direction.

So the sentence is weaker than the file (item 9), and COMMON_RULES' instruction on msg_1228 applies ("Never write "not yet understood", "not fixed" or "not derived" of a result he holds as shown before you have found the place where it is derived and said exactly which statement you mean"). Correction C1 gives the exact text. msg_1406's "different observers will have a different ruler and that will change the distance" holds for (R-c) (factor f_Q/f_P between P and Q, inverse to (R-b)'s) and for (R-b); the derivation says so.

### ALARM 3: Q3's sentence beside msg_1406

The author (msg_1406, 5 December 2026): "Also, remember to update the curvature as we travel back in time." And: "I think the last point iss key. It's why the causal boundary is dependent on the curvature in the frame of reference of the viewer. This will be the ruler that measures the distance. So, different observers will have a different ruler and that will change the distance to the causual boundary."

What the derivation carries, part by part, with premises:
1. "update the curvature as we travel back in time": carried as the clock-rate factor read at each moment the light passes (OE-1's weights; OE-2's share), on `hlight` (IMPORT), on H-W or H-E (HYPOTHESIS each; the general term is GAP-5, STUB-AT-ONCE-5), and on GAP-1 to GAP-4 (the slices, f in time, the rods in time, the light's path in time). The curvature form of the factor (BRIDGE G7) is carried for an arrangement that does not change in time; moment by moment only the clock-rate factor is carried, and its curvature form waits on the metric of an arrangement that changes (P-09; GAP-3). So the word "curvature" is carried at one moment of a still arrangement, and "update" for the factor, not yet for the curvature.
2. "It's why the causal boundary is dependent on the curvature in the frame of reference of the viewer": carried. Both of Document 6's finite conditions are conditions on W_T(P, x), the curvature integrated from P with P's accelerometer reading (G7). Moment by moment: the registration edge through s_γ (under H-W or H-E); R6.6b at the moment of passage (GAP-6). Premises: D8 (HINT), E_cap finite (STOP 2), law (T) (H-P, HINT). With C7, this holds for the surface Document 6 reads as the causal boundary (R6.6b), not only for the registration edge.
3. "This will be the ruler that measures the distance. So, different observers will have a different ruler": carried for (R-c), the ruler on file (alarm 2), and for (R-b): their factors between observers are the f · dr between them (OE-1 (ii); BRIDGE C7).
4. "Updating moment by moment moves where the edge is; the ruler only gives the distance to it" is exact for the registration edge (no length enters D9). For R6.6b's surface the platforms' rods h enter where it lies (through R(x), D7b); neither (R-b) nor (R-c) does. His sentence speaks of the distance, not of the edge moving with the ruler, so this does not read against his words.

## 5. Strength, both ways

Stronger than shown: C2 (depth without bound), C4 (the share of an observer in motion), C8 (OE-3 (iii) for arrangements), C10 (M5 as "the same distance"), C12 (the reading of (A); the (β) time step), C6 (the registration threshold as the one that makes each observer's edge), and the Lean docstrings of OE-3 (i) (D0-K's sentence proved by `rfl`) and OE-2 (iv).

Weaker than the mathematics or the files (item 9), each said in so many words: C1 (P's ruler is on file as (R-c): the sentence "not fixed by anything on file" weakens BRIDGE C7, C9 and RULERS_BY_POINT_AMOUNTS T8.1); C6 and C7 (the result that the overlap route, read with the total overlap, gives R6.6b's surface exactly, by the same substitution as OE-3, is left out, and with it (B) for the surface Document 6 reads as the causal boundary).

Nothing else found weaker: OE-4 is stated in both directions with its hypotheses; Document 6's I1 and I2 are kept at strength; "not yet understood" and GAP are written of statements that are not on file (I checked GAP-1 to GAP-6, STOP-A and STOP-B against Document 6, BRIDGE section 9 and BEYOND section 11).

## 6. The gate (G1 to G10)

- G3: OE-1 to OE-5 GENERAL (every space of places, every clock rate and every moment, every path, every observer, every amount and radius). My W7 GENERAL. The instances' numerals are labels of witnesses.
- G2/G7 (C16): OE-3 (i) and (ii) are D0-K substituted into CB-L3's (R) (on file): a document can call those, with no new proof. OE-3 (iii) stands as the new statement.
- G8 (C16): the (β) time on P's own surface (Q6) is a new step in the round class: the derivation's G8 line becomes S = 1, flagged to the author by name. Its mathematics at a simple zero is supported by my `Q6_beta_time_without_bound_at_simple_zero` (True); its general statement waits on NU-1, as T1.5's does.
- G4: no hypothesis or conclusion names L; there is no difference between inside and outside L.

## 7. The premise table, as I find it

| # | Premise (the derivation's numbering) | Label in the derivation | My finding |
|---|---|---|---|
| P1 | A3.2; durations ×1/s, energies ×s, lengths no factor | DEFINITION; BRIDGE B4 to B6 DERIVED | DEFINITION; BRIDGE B4, B6 DEFINITION, B5 DERIVED (C14) |
| P2 | clock step; W path-independent; CB-L1 at every moment | DERIVED | agree |
| P3 | `hlight`: light at C on each observer's own clock and rods | IMPORT (SA-5), reduced | agree; it carries OE-1 (i) to (iii) whole |
| P4 | the shared time's slices | HINT (msg_611, msg_1397); STUB-AT-ONCE-1 | agree |
| P5 | f(T, ·) fixed by the arrangement at T | DERIVED (Document 5, Corollary A3) | agree (cited on file by COLLAPSE_DOMAIN too) |
| P6 | BRIDGE G7 | DERIVED (still metric of a slice) | DERIVED for an arrangement that does not change in time; at a moment of one that changes, P-09 (C3) |
| P7 | the carrier and its rods | DERIVED with special relativity at a place | agree; on file it is P's ruler (alarm 2) |
| P8 | H-W, H-E | HYPOTHESIS each | agree |
| P9 | D8; D9 with E_cap | HINT; E_cap DEFINITION, finite STOP 2 | agree |
| P10 | ε, E_cap own numbers | DEFINITION (D3) | agree |
| P11 | D0-K | DERIVED (law (T) on H-P HINT, D12 OBSERVED) | agree |
| P12 | O-i, O-ii, O-iii, C-a, C-b, C-c | as COLLAPSE_DOMAIN | agree |
| P13 | R6.6b, law (T), D0-S | DERIVED; H-P HINT | agree |
| P14 | R6.6b's surface read as the causal boundary | HINT | agree; add: Document 6's last section, on msg_1240 and msg_1243 (HINT), does not call the registration edge the causal boundary (C5) |
| P15 | BEYOND T1.2, T1.3, T1.5 | DERIVED (T1.5 SPECIFIC) | agree |
| P16 | the Granularity object's constants | as the object labels them | agree (read at line 21 and K-M3.8) |
| P17 | P-ID | UNTRACED | agree |
| P18 | intermediate values, the fundamental theorem of calculus, monotonicity | mathematics | agree; add linearity of the integral |
| P19 | EDGE_CLOCK.md | IMPORT (unchecked); nothing rests on it | verified (section 8) |
| P20 (missing) | U, D0-K's 1 − f at a point, read as the author's overlap (msg_1406, msg_1381) | not in the table | UNTRACED reading, on QVET_2 FG-b1 (HINT) with DT-15 (not yet understood); carries Q4 (a)'s "unification" (C7) |
| P21 (missing) | U taken at a point, not over the observing particle's wave | not in the table | reading (UNTRACED) |
| P22 (missing) | msg_1407 (A)'s "A's time" read as the calculating observer's time | not in the table | UNTRACED reading, supported by T1.1 (β) and msg_1243 (HINT) (C12) |
| P23 (missing) | (β)'s time without bound on P's own surface | not in the table | this derivation's step, prose, round class, SPECIFIC (C12, C16) |
| P24 (missing) | an arrangement of the class realises every choice of the values of the rest at the ends (OE-3 (iii)) | in the docstring only | the class's statement, not proved (C8) |

**Law list, as I find it.** D8 (HINT, on the list); special relativity at a place (IMPORT, reduced); law (T) through D0-K and D0-S (H-P, HINT); H-W and H-E (hypotheses, neither adopted). Missing from the derivation's list: the identification of U with the author's overlap (P20, UNTRACED), on which the "unification" sentence of Q4 (a) rests. No law is offered to be imposed here; where the derivation stops, it says what is not yet understood.

**Unreviewed laws and imports each corrected answer rests on.** Q1: SA-5 (IMPORT); BRIDGE's special relativity at a place (IMPORT, reduced) for (R-c). Q2: D8 (HINT); P13 (UNTRACED), A1 to A5 (STOP-1, UNTRACED) for the C-b rows. Q3: D8 (HINT); H-W or H-E (HYPOTHESIS). Q4: D0-K on H-P (HINT); D8 (HINT); P20 (UNTRACED) for the naming only. Q5: as Q1 and Q3; P-ID (UNTRACED) for M5. Q6: T1.5's H-P and premise 4 (HINT); HC, HP (NU-8) for branch (α); P22, P23.

## 8. EDGE-CLOCK: nothing rests on it

The derivation cites EDGE_CLOCK.md at its lines 1 (state), 83 (Step 5: "gives the same difference"), 96 (the five needs; the depth convention, "EDGE-CLOCK says the same"), 157 (Q5: "finds the same"), 171 (M5: "finds M5's cancellation independently"), 220 (P19) and 231 (G2). Each is a statement beside a result derived here, labelled IMPORT (unchecked); none is a step of a result, and the Lean imports Mathlib only. The difference stated at line 96 between P's own elapsed time and a duration converted with P's clock rate at arrival, ∫(f_P(T) − f_P(T_r))dT, is algebra on the two definitions and needs nothing from EDGE-CLOCK. Verified.

## 9. Files

All in `TR\docs\overlap-edge\reviews\`:
- `CHECK-OVERLAP-EDGE.md` (this report).
- `scripts\ck_oe_identities.py` and `scripts\ck_oe_identities_output.txt`: my recomputation (sympy, exact; symbols and undefined functions; one family with symbolic constants and one round-class toy check, each marked): OE-1 (i), (iii) and its bound's limit, M5's scale invariance and the moving observer's direction factor, OE-2's split by the derivative of a composite function (three distance coordinates) and the H-W minus H-E difference in general and on an exact family, OE-3 (ii) and both branches of (iii), R6.6b in total-overlap form, OE-4 (i) both directions, (ii), D7b's ratio, e^κ, the stretch consequence, OE-5, Q6's (α) and (β). Run with `python -I -B -X utf8`. SUMMARY: all True (25 of 25).
- `scripts\CheckWitnesses.lean` and `scripts\CheckWitnesses_output.txt`: the deriver's Lean unchanged with my witnesses W1 to W7 appended (W7 `own_length_surface_from_total_overlap`: R6.6b with the total overlap). Compiled in `LEAN\patterns_codex2\check_overlap_edge\` with `lake env lean`: exit 0.
- `scripts\OverlapEdge_compile_output.txt`: the compile of my copy of the deriver's file.
