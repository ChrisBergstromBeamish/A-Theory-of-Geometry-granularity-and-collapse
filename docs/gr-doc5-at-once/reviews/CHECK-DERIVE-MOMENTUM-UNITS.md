# CHECK-DERIVE-MOMENTUM-UNITS · the independent check of `derive\DERIVE-MOMENTUM-UNITS.md` (`gr-doc5-at-once` a4; O3; DERIVE-T NU-4 and correction 17)

**State: DONE.** Sunday 6 December 2026 (by `date`): read from 06:24 PST, scripts and Lean 06:36 to 06:46 PST, written 06:47 to 06:51 PST. GR_PROMPT.md read; THEORY_COMMON read (sections 3 to 8 whole; sections 0 to 2a by headings; its section 5 word list applied). Template T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points, in order) and the standing additions of both files (no sub-agents: none spawned; searches only in the named project folders). I did not write the derivation. **Verdicts on 16 statements: AGREE 4, AGREE AFTER CORRECTION 11, DOES NOT AGREE 1** (section 7's sentence that the momentum is the same at every moment in T_A exactly when it is in T_A + w·x). **22 corrections (48 edits); each old text is found exactly once in the derivation and they apply in order** (`verify_corrections.py`). Script `check_mu.py`: 27 lines, 27 True, exact (sympy). Lean: the two copies compile with output identical to the deriver's logs (equal sha256); the check's own two files compile, exit 0, no error (deprecation warnings only); every statement on `propext`, `Classical.choice`, `Quot.sound`. No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; the derivation, the SPEC, the Lean roots and every page unchanged. The harness refused the write of this report as a file: it is composed from `rows.json` and `corrections_block.md` by `compose_report.py` in `CHECK-DERIVE-MOMENTUM-UNITS_work\`. Next: one round of fixing the derivation with these corrections, then the freeze (T3) of the cards as corrected.

**Read** (about 3 000 lines; large files at the places cited): PHYSICS_RULES items 7 to 14 (as handed), `PROOF_GATE.md`, `GR_PROMPT.md`; THEORY_STEP_BRIEFS whole; the series T1; SERIES_WAVE_1's standing additions; the derivation whole (306 lines), its script output and both Lean files; `General/AtOnce.lean` section 8 (`momentum_window_step`, `delayed_law_breaks_momentum` with its docstring); `General/Motion.lean` M-4 (`moving_observer_reads` with its docstring); DERIVE-T's state line, rows, DT-1, DT-2 (i), DT-8 (iii) with corrections 16 and 17, the law list, NU-4, CONN and ISO; DERIVE-UNITS-A2 step 2; DERIVE-SHARE-M R4 to R8; DERIVE-INERTIA-A1 step 5 (T-1) and its P_i line; BRIDGE_PROOF B6, E5; PATHS_DERIVATION law (F) and its step on the rods; the axioms page v0.4 (A3.2, A3.4, SA-4, SA-5, A4, G3); COL-9; Document 5's visible page at every line that states Theorem B′, Lemma W, U, and its law list.

---

## 1. The verdicts

| # | Statement (the derivation's place) | Verdict | In one line | Corrections |
|---|---|---|---|---|
| S1 | MU-1 (sections 0, 1, 5) | AGREE AFTER CORRECTION | P = Bᵀp + E_A ω and E_A = fE are exact (K2a, K2b); the momentum's coefficient carries no f. Route 1 took the form c·Bᵀ as given (K1b); with pushes in every direction it gives the form and the factor at once (K1a; Lean `momentum_map_from_push`). Routes 1 and 2 share B6, A3.2, RATE and SA-4. The class of times is DERIVE-T's (R-a) (K2c) | 1 to 6, 14 |
| S2 | MU-1′ (section 6) | AGREE AFTER CORRECTION | The split's coefficients exact (K3a to K3c), on the platform's rod step dℓ, not A's grid step dx; BRIDGE E5 carries energy factors only; (iv) needs B(x) = B(x′), not only equal rulers (K4c) | 7, 8, 9 |
| S3 | MU-2, the statement (P + E_A∇k; E_A unchanged) | AGREE | K2a with ω = ∇k | none |
| S4 | MU-2's consequence (section 7: the momentum the same at every moment in T_A exactly when in T_A + w·x, and the next sentence) | DOES NOT AGREE | The totals were compared on one set of events; a moment of T_A + w·x is another set. Every total the same at every moment of T_A, and the rate of the total momentum in T_A + w·x equal to c_1 + w e_1 ≠ 0 at σ = w·x_1 (K5b: N parts, any exchange profile at places with separated w·x_a, c_1 not along w); the general statement is Document 5's T1 | 10 |
| S5 | MU-3 (section 8) | AGREE AFTER CORRECTION | Both directions of (i) and (ii) recomputed (K6) and compiled. G2: (ii) is, on the class used, the instance of `delayed_law_breaks_momentum` (c) with every ρ_a = 1 (compiled: `balance_kept_iff_one_map_from_Bprime_c`) | 13, 14 |
| S6 | MU-3a (sections 1, 8) | AGREE AFTER CORRECTION | DIR is needed (K7a) and is labelled a new HYPOTHESIS everywhere it is used. Two further hypotheses are used and not named: the classes chain the places through places they share (CONN-G; DERIVE-T's CONN joins events through worldlines: K7b) and the places fill a connected open set (FILL: K7c) | 6, 11, 12 |
| S7 | BN-1 (section 9 (i)) | AGREE AFTER CORRECTION | `window_any_rate` is `momentum_window_step` by substitution (marker places: R is met by every pair of rates) with a one-line right limit; it needs no M-2. Its hypothesis, Lemma W in one observer's units, needs the conversion at the places of the parts outside l to be the same in α and β (𝔇-CR′), unnamed | 6, 15 |
| S8 | BN-2 (section 9 (ii)) | AGREE | K8 | none |
| S9 | BN-3 (section 9 (iv), table) | AGREE AFTER CORRECTION | `energy_part_iff_affine` both directions (K10; compiled); g = −∇ln f + ∂h(v, v)/(2C²) from law (F) (K9); the zero-velocity class and the jump (K10b): exact. That every law of the class breaks the momentum needs an outcome off g's kernel to occur (COL-SPAN) and uses H2 and 𝔇-CR; d is the energy part of COL-9's jump | 6, 17 |
| S10 | Section 9 (iii): the narrowing of B′'s (b), (c) | AGREE AFTER CORRECTION | Carried by the computation: law (F)'s rate H_A g(x, v) depends on the part's own energy and velocity, and a jump of it at one place leaves no Φ_a with a joint derivative there. Its condition made exact: the rate jumps where the change alters H_A g(x_a, v_a), not wherever ∇ln f ≠ 0 or ∂h ≠ 0 (K12); so (b), (c) apply on a slightly larger set than the derivation says | 16, 21 |
| S11 | Section 9 (vi): B′ at N clock rates needs no M-2 | AGREE | No energy rate enters BN-1 or BN-2; BN-3's energy kept at the change is the Collapse's (COL with H1, H2), and law (F)'s work step is derived on its class | none |
| S12 | Section 9 (vii): BN-3 the same in every grid the pairing allows | AGREE AFTER CORRECTION | True for affine changes; with one Jacobian at the places only, ∂h(v, v) gains a term (K13) | 18 |
| S13 | Physics item 8 (section 11) | AGREE AFTER CORRECTION | The premise named as a premise, the mathematics shown to bear, observations (a), (b) named, agreement never a result. One straw edge: a total formed only with a symmetry or at infinite distance leaves out the total that Einstein's printed (8), (8a) forms in chosen coordinates with t^λ_σ | 19 |
| S14 | The cards and G8 (sections 1, 12) | AGREE AFTER CORRECTION | GENERAL: `reading_as_covector`, `regridding_keeps_balance_iff` (i), `energy_part_iff_affine`, `relations_iff_linear`. INSTANCE: `window_any_rate`; `energy_part_iff_same` (proved on its own: replaced by the substitution `energy_part_iff_same_from_affine`); MU-3 (ii) (of B′ (c)). `momentum_factor_one`: general in V, f, F, c, with the form of the conversion given: replaced by `momentum_map_from_push` with `momentum_map_eq`, of which it is the instance. After the corrections N = 4, S = 0, W = 0, T = 0 | 13, 14 |
| S15 | Section 15, told items | AGREE AFTER CORRECTION | Item 3: the gradient of the clock rate is not BN-3's class, the gradient of ln f is (K11); the hypotheses stay in the sentence; item 2 carries CONN-G and FILL; stronger than a condition on the derivative made exact | 12, 20, 21 |
| S16 | Section 14, the unfounded objections | AGREE | Each of the 15 is answered at the place named; six added (correction 22) | 22 |

---

## 2. The premises and the law list, audited before any recomputation (point 1)

Every premise of section 3 carries a label; every use of conservation names A3.1, A3.2 or A3.4 (A3.3 is not used). Nothing came in silently of the kinds the template lists: no one number for the amount carried between observers; zero divergence appears only as general relativity's premise (section 11; objection 11); general relativity's description of a region is never taken (law (F) is DERIVED on its class with R a HINT, and its agreement with the straightest-path equation is a bridge); no straightest path is a postulate; no delay in our own description (𝔇 is the comparison side only); no place is singled out and L does not occur; Paper 1 does not occur. COL-9 is used as the name of BN-3's instance and, through ISO, as a HYPOTHESIS: not as a source.

Found:
1. **LIN, unlabelled** (route 1): the factor c is, like A3.2's f, a function of the event, the same for every part read there. It is what makes a factor found at a zero-momentum instant hold for every reading. Label: DEFINITION (a change of units is a linear map of the event). Correction 6.
2. **The form c·Bᵀ, given** (route 1): the force's conversion F_A = f BᵀF̂ is fixed by how a force is read, the momentum's form is not. With one push, Bᵀ + a⊗b (b·F̂ = 0) meets A4 too (K1b). Pushes in every direction (PUSH, a condition of the class) give the form and the factor with nothing given (K1a; Lean). Correction 3 (stronger).
3. **B6, shared and unnamed in route 2's row.** Route 2's momentum part on DB is DERIVE-SHARE-M R8 (k, a and p take no factor), with k free of any factor by B6 and a by DERIVE-UNITS-A2 step 2. Both routes therefore rest on A3.2, RATE, SA-4 and B6, and differ only in A4 (route 1) against DB or VAR (route 2). Three routes on independent premises is not exact; route 3 is agreement (section 5 says so). Corrections 1, 2, 3.
4. **A4 is IMPORT and is reduced nowhere on file.** The axioms page v0.4, A4: F = ma (IMPORT); Document 5's law list: L1 A4 (IMPORT); only special relativity at a place (SA-5) is reduced to its anchors. So MU-1 through route 1 rests on an unreduced IMPORT. Section 4 of the derivation understates the other side: on DERIVE-SHARE-M's classes, route 2 with DB carries MU-1 with no A4 (DB DERIVED there, on that derivation's own premises). That route stands nearer the author's standing word that momentum is derived from the Collapse and Granularity (msg_1095, msg_1096) than A4 does. Correction 6 (stronger, told).
5. **The class of times.** MU-1 and MU-2 say every time. The tilt is defined by dτ = f(dT − ω·dx), which holds only for times of A's rate on the platforms, DERIVE-T's class (R-a), T_A + k; in a time whose rate on the platforms is φ_t times A's, the energy is fE/φ_t (K2c). Corrections 1, 2, 4, 5 (narrowing, told).
6. **CONN-G and FILL, unlabelled** (MU-3a). Corrections 6, 11, 12.
7. **COL-SPAN, unlabelled** (that every law of B′'s class breaks the momentum). BN-3 proves: for every δ, exactly when g is affine. That a law breaks the momentum needs one δ with Σ δ g ≠ 0 among the outcomes that occur: the analogue of Theorem B2's outcomes in every direction. Corrections 6, 17.
8. **𝔇-CR′, unlabelled** (BN-1). Lemma W (Document 5, 3.2 (i)) gives the parts outside l the same motion in α and β; their momenta in one observer's units are the same only if the clock rates, rulers and tilt at their places are too: 𝔇 read for the clocks at those places, the premise under test, as DT-8 (iii) reads it for Theorem B. Corrections 6, 15.

The law list (section 4) is otherwise complete, and its labels agree with the files cited. Unreviewed laws and imports after the corrections: A4 (IMPORT; MU-1 route 1, BN-1's rate); VAR (IMPORT; route 2 off DERIVE-SHARE-M's classes); SR-P (IMPORT, reduced; MU-1′, law (F)); R, R* (UNTRACED); 𝔇, 𝔇-CR, 𝔇-CR′ (IMPORT, comparison side); HOLD-P, H1, H2, ISO, CONN, DIR, CONN-G, FILL, COL-SPAN (HYPOTHESES).

---

## 3. Recomputation, by the brief's numbered tests (points 2, 4, 8)

All in `CHECK-DERIVE-MOMENTUM-UNITS_work\check_mu.py` (exact; symbolic where the class allows; the random members are exact rationals and carry no result). The deriver's 17 lines were used only to compare: each agrees with a line here.

**Test 1, MU-1 by my own route.** The action element −E dτ + p·(B dx), with dτ = f(dT − ω·dx), is, for every B, ω, p, f and E, the form −(fE)dT + (Bᵀp + fEω)·dx, and its coefficients are unique (K2a, K2b): **E_A = fE and P = Bᵀp + E_A ω, exact**; the coefficient of p is Bᵀ, with no f. Bᵀp does not depend on the turning of the rods (K2d). The route through A4, with no form given: M(T₀)F̂ = BᵀF̂ for every push, so M = Bᵀ (K1a; Lean `momentum_map_from_push`, `momentum_map_eq`). The momentum takes no clock factor, exactly, on A3.2, RATE, SA-4 and B6 (both routes), with A4, P4, LIN and PUSH (route 1) or DB or VAR (route 2), in every time of the class (R-a). The tilt term E_A ω carries f through E_A, as the derivation says. A4 is reduced nowhere (section 2, item 4). Routes 1 and 2 share B6 (section 2, item 3): B6 is what keeps the clock rate out of the momentum in both.

**Test 2, MU-1′.** M-4's split, √F(τ − u·ξ/(C²F)) with ξ = x − τu, is γ(τ − u·x/C²), x a place on the platform's rods (K3b, symbolic u). With dτ_O = γ(dτ − u·dℓ/C²) and O's rods dℓ_O = dℓ + (γ − 1)(n·dℓ)n − γu dτ, the action element gives E = γ(E_O + u·p_O) and p = p_O + (γ − 1)(n·p_O)n + γuE_O/C², with E² − C²|p|² kept (K3a, symbolic u); with p_O = 0, p = γuE_O/C² (K3c). The derivation writes the split with A's grid step dx (correction 7). The transfer to O′ through the platform at x′ is MU-1 inverted at x′ (K4a); BRIDGE E5 chains energy factors, so the momentum's leg is MU-1 with the grid's identification of components between x and x′, MU-3's question (correction 8). In the bridge's grid, B = 1 + (Γ − 1)nn gives G3's h, and n·Bᵀp = Γ n·p (K4b). In (iv), equal rulers at x and x′ make B(x′)^(−T)B(x)ᵀ a turning, the identity only where B(x) = B(x′) (K4c; correction 9).

**Test 3, MU-3 and MU-3a.** MU-3 (i) and (ii), both directions, by script (K6) and in Lean (compiled). MU-3a: **DIR is needed** (K7a, a general family: for every class whose jumps span a proper subspace S at its places, every pair of Jacobians whose inverse transposes agree on S keeps the account; the member shown has J_b^(−T) = 1 + a⊗b with b ⟂ S). DIR is labelled HYPOTHESIS in section 3, in the table row and in section 15, and is used only in MU-3a and, through MU-3a's class, in 9 (vii). Two more hypotheses are used and not named: **CONN-G** (K7b: two classes at disjoint places, every balanced family of each kept, Jacobian 1 on one and 1 + v⊗c on the other; DERIVE-T's CONN joins events through worldlines, along which the place changes) and **FILL** (K7c: J = 1 at every place holding a part while the change is not affine). Which grid is not yet understood is exact once these are named: MU-3a carries uniqueness up to an affine map on the filled set, not which affine class keeps the account (that some grid keeps it is in ISO); NU-M1 says exactly that (beyond the affine maps MU-3a allows). Neither weaker nor stronger after corrections 11 and 12.

**Test 4, BN-1.** `window_any_rate` (i) is `momentum_window_step` with the momentum space as its space of places, the marker places 0 and e ≠ 0, Φ a T y := if y = 0 then Gα a T else Gβ a T, and I = 0: a substitution; the space with no nonzero vector and the right limit (ii) are one-line steps. It uses no R (the markers meet `hR` for every pair of rates), no energy rate, and so no M-2. Its hypothesis `hout`, Lemma W in those units, needs 𝔇-CR′ (section 2, item 8).

**Test 5, BN-3.** `energy_part_iff_affine`: (⇐) Σδ g = (Σδ)Γ₀ + Λ(Σδ q) = 0; (⇒) through `relations_iff_linear` with Q_a = (1, q_a). Both directions by script on 40 members, every non-affine member with a δ found in the null space of the rows (1, q) (K10), and a Lean witness that the right side can fail (q = (0, 1, 2), g = (0, 1, 0), δ = (1, −2, 1)). From law (F) in A's grid: ∂L/∂x = −H_A∇ln f + (H_A/(2C²))∂h(v, v), ∂L/∂V = E₀hV/(C²k) = Bᵀp, q = hv/(fC²), H_A = fγE₀ (K9, symbolic): **g = −∇ln f + ∂h(v, v)/(2C²), exact, the velocity term included.** With every q_a equal (zero velocities one member) the class is g the same at every part, and with zero velocities ∇ln f the same at every place of l: exact. The two-part jump gives −d(∇ln f(x_a) − ∇ln f(x_b)), d an amount of energy (K10b). The narrowing of B′'s (b), (c) is carried by the computation (S10), with its condition made exact (K12). Published places of Document 5 that state B′ wider: section 6 below.

**Test 6, physics item 8:** section 4 below. **Test 7, the proof gate:** section 5 below.

**Test 8, both directions and the pull.** Every exactly-when of the derivation was computed both ways (K1, K6, K10, and the Lean iff statements); each hypothesis under test (DIR, CONN-G, FILL) was broken by a general family (K7). The pull, both ways: no cannot of the derivation rests on general relativity's own description (its one cannot, that no such Φ_a exists, rests on law (F)'s dependence on the part's own state, derived); no sentence of the author's is claimed as shown. The result that the textbook habit would resist is MU-1 (a momentum with no clock factor): it rests on B6 and A3.2's scope, not on a standard result, and the standard reading (one four-vector) is a bridge, not a reason (objection 16). The one statement that does not stand (S4) fails by mathematics (K5b), not by what is standard.

---

## 4. Physics item 8 (point 6)

General relativity, as it holds it: a body's energy and momentum are the components of one covector (one four-vector, with the metric), whose components change with the observer; the total of momenta at separated places has no meaning independent of a chosen path or a chosen system of coordinates; Einstein's printed law of conservation, (8) with (8a), forms such a total in his chosen coordinates with the entry t^λ_σ. The derivation states the first part in those terms and names the connection; its sentence that a total is formed only where the metric has a symmetry or at infinite distance leaves out the coordinate-dependent total of his printed law, which its own next bullet cites. That makes the departure look larger than the mathematics shows (MU-3 also names a grid). Correction 19 states the premise in full and puts the difference where the mathematics carries it: his total needs t^λ_σ (the denial of HOLD-P) and leaves the coordinates free; with HOLD-P, the account of the bodies alone fixes the grid up to an affine map (MU-3a, on its five hypotheses).

It stops at A3.4's total is carried by mathematics in this sense: with A3.4 (the author's axiom) and HOLD-P, MU-2 and MU-3 show that A3.4's total is defined in one named time and one named grid with no connection between the separated places, and MU-3a shows what fixes the grid. The mathematics does not show general relativity's premise false; the burden is put on the premise (physics item 8), and the derivation names what decides: (a) the momentum balance of N bodies at places of different clock rate through a change of the Collapse's kind, read with MU-1 (no clock factor), whose rate under a law that waits for light changes by −d(∇ln f(x_a) − ∇ln f(x_b)); (b) the directions that separated momentum jumps join, which name A3.4's grid; and, first, the size of the effect (SPEC a6, O5). No sentence takes agreement as a result: bridges (1) to (4) say agreement and draw nothing from it. One precision (in correction 19): law (F)'s local rate is read with the rods' own connection in a rigid box at each place (PATHS_DERIVATION's step on the rods); the total is taken with no connection between places.

---

## 5. The proof gate (point 7) and the instance requirement (point 3)

- **G1 to G4.** Each card names its claim; no statement singles out a place or names L; every Lean statement is for every space, every index type, every map. The numbers in the text are quantifiers, the marker places of a substitution (a transitive argument made explicit) and the instances of section 10.
- **G2.** Missed: MU-3 (ii) is `delayed_law_breaks_momentum` (c) with every ρ_a = 1 on the class where it is used (compiled; correction 13).
- **G3.** `momentum_factor_one` is general in V, f, F and c, but its class of conversions is the form c·Bᵀ, given; the claim is about every linear conversion. Replaced by `momentum_map_from_push` with `momentum_map_eq` (compiled), of which it is the instance (compiled as an `example`). Correction 14.
- **Instances with no proof of their own.** `window_any_rate`: an instance by substitution, with a one-line limit: passes. `energy_part_iff_same`: an instance proved directly, which point 1 of the gate does not allow; the check derives it from `energy_part_iff_affine` by substitution (`energy_part_iff_same_from_affine`, compiled). Section 10's list: each item names its general statement; none carries a proof.
- **G8.** After the corrections: N = 4 (`momentum_map_from_push` with `momentum_map_eq`; `reading_as_covector`; `regridding_keeps_balance_iff` (i); `energy_part_iff_affine` with `relations_iff_linear`), S = 0, W = 0, T = 0, no thought experiment. COL-9's two-part jump is an instance named in section 10, not a worked example.
- **The instance requirement, line by line (section 10).** One clock rate and constant rulers: MU-1 with constant B, BN-2's terms zero, g = 0, BN-3 empty: substitutions. The observer at infinite distance: f = 1, B = 1. N platforms with a zero integral of f · dr between them: MU-1′ (iv) (as corrected). INERTIA-A1's P_i and PATHS' lowered momentum: route 3 (K9). R8: MU-1 with B6. COL-9's pair: BN-3 with L the pair, d the energy part. The two-body Lean of Damage.lean: named SPECIFIC and never cited as general. All pass.

---

## 6. Published places of Document 5 that state Theorem B′ wider than the derivation's narrowing (for the next-release list; no page changed)

Read in `GR-Dec 3\doc5\page_visible.txt`. Theorem B′ is stated on the page with R, in A's description; the page nowhere states it at N clock rates. Places that carry R in the sentence, and so are not wider: lines 83, 127, 446, 766, 881, 1392, 1868, 2239. Places wider than B′'s class:

1. **Line 768** (3.3 (iii), its Why, In words): a delayed law gives them what acts at their new places from the old arrangement, and the sum differs unless ∂_yΦ_a = ρ_aM as above. It states R's form as what every delayed law gives l's parts. At N clock rates what the clock rates and rulers give a part depends on its own energy and velocity (law (F); BN-3), so for that part the condition is at the moment itself (Σ δ_a g_a = 0, with COL-SPAN), not ∂_yΦ_a = ρ_aM. Suggested next-release wording: a delayed law in which each part responds where it is (R) gives them ...
2. **Line 1288** (Part 5's list, 3.3 Every law that waits for light), **line 1390** (the heading 4.3 Every delayed law) and **line 3083** (the heading Result 3.3 · Every law that waits for light): headings that put `delayed_law_breaks_momentum` under every delayed law; B′ is for the laws with R (and HOLD-P). The card text under line 1390 (line 1392) names R.

---

## 7. The objections (the standing addition)

The derivation's section 14 lists 15 unfounded objections, each answered at the place it names; I read each place, and each answers it. Correction 22 adds six, each with its place (16 to 21). The objections this check raised that are founded are not in that list: each is a correction (S4 is correction 10; the others are named in section 1's table).

---

## 8. The corrections (numbered; exact old and new text; each old text found exactly once, in order)

**Correction 1** · section 0, answer 1. *Why:* Two routes carry MU-1, not three on independent premises: routes 1 and 2 share A3.2, RATE, SA-4 and B6; route 3 is agreement (section 5 says so). MU-1's class of times is DERIVE-T's (R-a): in a time of another rate the energy is fE/phi_t (check K2c).

- Old (1.1):

  > Three routes on independent premises give it (A4 read on the platform and in A's units; the action element; law (F)'s lowered momentum). Class: every event at which an observer can be on a platform, every arrangement, every moment, every time, every grid.

  New:

  > Two routes carry it, on premises that share A3.2, RATE, SA-4 and B6 (a length takes no factor in A3.2's change of units) and differ in how the momentum is tied to the reading: A4 read on the platform and in A's units (route 1), or the action element with DB or VAR (route 2); law (F)'s lowered momentum agrees (route 3, not load bearing). Class: every event at which an observer can be on a platform, every arrangement, every moment, every time of the class (R-a) of DERIVE-T (dτ = f dT along each platform: T_A + k, k a function of the place), every grid.

**Correction 2** · section 1, row MU-1. *Why:* The class of times (check K2c) and the premise B6 shared by route 2 (DERIVE-SHARE-M R8's k takes no factor by B6).

- Old (2.1):

  > (f > 0, h positive definite: POS), every arrangement, every moment, every time and every grid:

  New:

  > (f > 0, h positive definite: POS), every arrangement, every moment, every time of the class (R-a) (T_A + k) and every grid:

- Old (2.2):

  > route 2: A3.2, RATE, SA-4 and an action element the same number for both

  New:

  > route 2: A3.2, RATE, SA-4, B6 (shared with route 1) and an action element the same number for both

- Old (2.3):

  > | `momentum_factor_one` (route 1), `reading_as_covector` (route 2); script lines 1 to 4 | route 1: A3.2, RATE, SA-4, B6, P4, A4 (IMPORT, on the platform and in A's units);

  New:

  > | `momentum_map_from_push` with `momentum_map_eq` (route 1; `momentum_factor_one` its instance), `reading_as_covector` (route 2); script lines 1 to 4 | route 1: A3.2, RATE, SA-4, B6, P4, LIN, PUSH, A4 (IMPORT, on the platform and in A's units);

**Correction 3** · section 5, route 1. *Why:* Route 1 took the form c·Bᵀ as given; one push fixes only the scalar of that form, and a map Bᵀ + a⊗b with b·F̂ = 0 meets A4 at that push too (check K1b). With pushes in every direction the form and the factor follow at once, with no form assumed (check K1a; Lean `momentum_map_from_push`, `momentum_map_eq`, of which `momentum_factor_one` is the instance M = c·1). Stronger, and the premises LIN and PUSH named.

- Old (3.1):

  > **Route 1 (A4 in both descriptions; Lean `momentum_factor_one`).**

  New:

  > **Route 1 (A4 in both descriptions; Lean `momentum_map_from_push` and `momentum_map_eq` of the check, with `momentum_factor_one` their instance).**

- Old (3.2):

  > Suppose the momentum in A's units is c·Bᵀp for some factor c of the place and the moment (the form Bᵀ is fixed by how a force is read: a force is the work per unit step (P4), and the work of a grid step dx,

  New:

  > Let the momentum in A's units be M p, with M any linear map of the event (LIN: a change of units is a linear map of the event, the same for every part read there, as A3.2's f is; DEFINITION). A force is read by its work (P4: a force is the work per unit step), and the work of a grid step dx,

- Old (3.3):

  > so the force in A's units on A's grid is F_A = f BᵀF̂). Take the instant T₀ at which the platform reads the part's momentum as zero, p(T₀) = 0, with a force F̂ ≠ 0 acting.

  New:

  > so the force in A's units on A's grid is F_A = f BᵀF̂. Take the instant T₀ at which the platform reads the part's momentum as zero, p(T₀) = 0, with a force F̂ acting.

- Old (3.4):

  > A4 in A's units gives d(cBᵀp)/dT = F_A = f BᵀF̂ at T₀. The derivative of a product, at p(T₀) = 0, gives c(T₀)·f BᵀF̂ = f BᵀF̂, so **c(T₀) = 1** (f ≠ 0, BᵀF̂ ≠ 0). The factor c is, like A3.2's f, a function of the event (the place and the moment), the same for every part read there; every event is such an instant for some part and some push, so c = 1 at every event. ∎ (Lean: `momentum_factor_one`, every normed space of momenta, every f ≠ 0, F ≠ 0, every c; script line 1.)

  New:

  > A4 in A's units gives d(Mp)/dT = F_A = f BᵀF̂ at T₀. The derivative of a product, at p(T₀) = 0, gives M(T₀)·f F̂ = f BᵀF̂, so **M(T₀)F̂ = BᵀF̂** for every push (f ≠ 0). With pushes in every direction at the event (PUSH: a part that the platform reads at zero momentum can be pushed in every direction there; a condition of the class), **M = Bᵀ**: the form and the factor at once, with no form assumed. With the form c·Bᵀ taken as given, one push with BᵀF̂ ≠ 0 gives c = 1 (the instance; with one push and no form given, Bᵀ + a⊗b with b·F̂ = 0 meets A4 too). Every event is such an instant for some part, so M = Bᵀ at every event. ∎ (Lean: `momentum_map_from_push` and `momentum_map_eq` of CHECK-DERIVE-MOMENTUM-UNITS, every two real normed spaces, every map with a derivative, every f ≠ 0; `momentum_factor_one` is the instance M = c·1, B = 1; script line 1; the check's K1a to K1c.)

- Old (3.5):

  > Route 2 adds the tilt term, which route 1 does not reach, and the uniqueness.

  New:

  > Route 2 adds the tilt term, which route 1 does not reach, and the uniqueness. Routes 1 and 2 share A3.2, RATE, SA-4 and B6: route 2's momentum part on DB is R8's p = a·k, with k free of any factor by B6 and a by DERIVE-UNITS-A2 step 2; route 3 below is agreement only.

**Correction 4** · section 5, the statement and the class. *Why:* The class of times (check K2c).

- Old (4.1):

  > every moment, every time with tilt ω there, every grid,

  New:

  > every moment, every time of the class (R-a) with tilt ω there, every grid,

- Old (4.2):

  > every time (any ω), every grid (any B with BᵀB = h).

  New:

  > every time of the class (R-a) (any ω), every grid (any B with BᵀB = h).

**Correction 5** · section 2, a time and its tilt. *Why:* The tilt is defined only for times of A's rate on the platforms (check K2c).

- Old (5.1):

  > A's time T_A has the platforms' own moments (DERIVE-T §2): ω = 0. For T_A + k (k a function of the place alone), ω = ∇k.

  New:

  > A's time T_A has the platforms' own moments (DERIVE-T §2): ω = 0. For T_A + k (k a function of the place alone), ω = ∇k. The tilt is defined for the times of DERIVE-T's class (R-a) (dτ = f dT along each platform: T_A + k); in a time whose rate on the platforms is φ_t times A's, the energy of a reading is fE/φ_t (the check's K2c), so "every time" in MU-1 and MU-2 is every time of that class.

**Correction 6** · sections 3 and 4, the premise table and the law list. *Why:* Premises used and not labelled: LIN and PUSH (route 1), CONN-G and FILL (MU-3a; checks K7b, K7c), COL-SPAN (BN-3's 'breaks'), 𝔇-CR′ (BN-1's Lemma W in one observer's units). MU-1's imports by route made exact: on DERIVE-SHARE-M's classes route 2 needs no A4 (stronger).

- Old (6.1):

  > | POS | An observer can be on a platform at the event | a condition of the class | MU-1 to BN-3 |

  New:

  > | POS | An observer can be on a platform at the event | a condition of the class | MU-1 to BN-3 |
  > | LIN | A change of units is a linear map of the event, the same for every part read there (as A3.2's f is) | DEFINITION | MU-1 route 1 |
  > | PUSH | At the event, a part that the platform reads at zero momentum can be pushed in every direction | a condition of the class | MU-1 route 1 (the form; one push gives the factor of a given form) |
  > | CONN-G | The classes of the pairing chain every place holding a part through places they share | HYPOTHESIS, UNTRACED (how the Collapse works is out of scope); not DERIVE-T's CONN, which joins events through worldlines | MU-3a |
  > | FILL | The places holding a part are dense in a connected open set, and the change of grid has a continuous derivative | HYPOTHESIS | MU-3a (the affine map), 9 (vii) |
  > | COL-SPAN | The outcomes of l's change include redistributions of energy among l's parts, their velocities kept, that span every δ keeping their energy and momentum | HYPOTHESIS (on the Collapse, as Theorem B2's "outcomes in every direction") | BN-3 (that every law of its class breaks the momentum) |
  > | 𝔇-CR′ | 𝔇 read for the clock rates, the rulers and the tilt at the places of the parts outside l: the same in α and β on the window | IMPORT, the premise under test | BN-1 (Lemma W in one observer's units) |

- Old (6.2):

  > | 𝔇, 𝔇-CR | IMPORT, comparison side, the premise under test | BN-1 (Lemma W), BN-3 | never a premise of ours |

  New:

  > | 𝔇, 𝔇-CR, 𝔇-CR′ | IMPORT, comparison side, the premise under test | BN-1 (Lemma W; 𝔇-CR′ for its units), BN-3 | never a premise of ours |

- Old (6.3):

  > | ISO, CONN, DIR | HYPOTHESIS | MU-3a | stated with and without (section 8) |

  New:

  > | ISO, CONN, DIR, CONN-G, FILL | HYPOTHESIS | MU-3a | stated with and without (section 8) |
  > | COL-SPAN | HYPOTHESIS | BN-3 ("breaks") | without it, BN-3's "exactly when" holds over the outcomes that occur |
  > | LIN, PUSH | DEFINITION; a condition of the class | MU-1 route 1 | as stated |

- Old (6.4):

  > MU-1: route 1, A4 (IMPORT); route 2, VAR (IMPORT) or DB (on its classes); the two routes agree, so MU-1 rests on A4 alone through route 1.

  New:

  > MU-1: route 1, A4 (IMPORT), with LIN and PUSH; route 2, DB on DERIVE-SHARE-M's classes (DERIVED there, on that derivation's own premises) or VAR (IMPORT) elsewhere; both routes share A3.2, RATE, SA-4 and B6. So MU-1 rests on A4 through route 1, and on DERIVE-SHARE-M's classes it needs no A4 (route 2 with DB).

- Old (6.5):

  > MU-3a: ISO, CONN, DIR. BN-1: A4 as the rate, HOLD-P, 𝔇 through Lemma W. BN-3: law (F) (R a HINT), R*, 𝔇-CR, H1, H2, HOLD-P, SR-P through (F).

  New:

  > MU-3a: ISO, CONN, DIR, CONN-G, FILL. BN-1: A4 as the rate, HOLD-P, 𝔇 through Lemma W, 𝔇-CR′ for Lemma W in one observer's units. BN-3: law (F) (R a HINT), R*, 𝔇-CR, H1, H2, HOLD-P, COL-SPAN, SR-P through (F).

**Correction 7** · section 6 (i). *Why:* M-4's x is the place on the platform's rods, so the split is in the rod step dℓ, not A's grid step dx (check K3a, K3b); MU-1 then writes dℓ = B dx.

- Old (7.1):

  > gives O's own clock step dτ_O = γ(dτ − u·dx/C²) and O's rods on its grid step dξ = dx − u dτ (γ along u, unchanged across).

  New:

  > gives O's own clock step dτ_O = γ(dτ − u·dℓ/C²) and O's rods on its grid step dξ = dℓ − u dτ (γ along u, unchanged across), dℓ the platform's rod step at the place (M-4's x is a place on the platform's rods; MU-1 then writes dℓ = B dx).

**Correction 8** · section 6 (ii). *Why:* BRIDGE E5 chains energy factors; the momentum's leg is MU-1 and its inverse with the grid's identification of the components at the two places (MU-3's question).

- Old (8.1):

  > Through the platform at x′ (the chain of BRIDGE E5, made explicit):

  New:

  > Through the platform at x′ (for the energy, the chain of BRIDGE E5; for the momentum, MU-1 at x and its inverse at x′, with the grid's identification of the components at the two places, which is MU-3's question):

**Correction 9** · section 6 (iv). *Why:* Equal rulers h at the two places leave B fixed only up to a turning; the map is the identity exactly when B(x) = B(x′) (check K4c).

- Old (9.1):

  > which is the identity exactly where the grid's rulers at the two places agree.

  New:

  > which is the identity exactly where B(x) = B(x′): the rulers on A's grid agree at the two places and the rods there are taken with one orientation (with equal rulers and turned rods it is the turning; the check's K4c).

**Correction 10** · section 7, what MU-2 gives. *Why:* DOES NOT AGREE: the totals were compared on one set of events, but a moment of T_A + w·x is another set of events than a moment of T_A. Exchanges at places with separated w·x_a keep every total in T_A while the rate of the total momentum in T_A + w·x is c_1 + w e_1 ≠ 0 at σ = w·x_1 (check K5b; the general statement is Document 5's T1).

- Old (10.1):

  > In a time with one gradient of k at every place holding energy (k linear on the grid, ∇k = w), the totals differ by (Σ_a E_A,a)·w, which A3.1 keeps the same at every moment: the momentum is the same at every moment in T_A exactly when it is in T_A + w·x. Where ∇k differs between places holding energy that moves or is exchanged, the two totals cannot both be the same at every moment unless d/dT Σ_a E_A,a ∇k(x_a) = 0; which times keep the account is DT-3's and T1's question, and it is not restated here.

  New:

  > A moment of T_A + k is another set of events than a moment of T_A wherever k is not the same at the places of the parts: the total at a moment σ of T_A + k is Σ_a [P_a + E_A,a ∇k(x_a)], each part's reading taken at its event on that moment, which lies at the moment σ − k(x_a) of T_A. So the account in T_A + k is not the account in T_A plus one term, even for k = w·x: wherever parts at places with different w·x_a exchange momentum, every total can be the same at every moment of T_A while the total momentum is not the same at every moment of T_A + w·x (the check's K5b; the general statement is Document 5's T1, with HOLD-P). Which times keep the account is DT-3's and T1's question, and it is not restated here.

**Correction 11** · section 8, MU-3a, and section 1, row MU-3a. *Why:* MU-3 (ii) makes J equal at the places of each class; DERIVE-T's CONN joins events through worldlines, along which the place changes, so it does not carry J from one class's places to another's: two classes at disjoint places keep every balanced family with two Jacobians (check K7b). With J equal at a finite set of places the change need not be affine (check K7c). CONN-G and FILL named as HYPOTHESES.

- Old (11.1):

  > with CONN, J is the same at every place holding a part; on a connected open set of places that the parts fill, a change of grid with one derivative everywhere is affine (mathematics).

  New:

  > where the classes chain every place holding a part through places they share (CONN-G, a HYPOTHESIS: DERIVE-T's CONN joins events through worldlines, along which the place changes, so it does not carry J from one class's places to another's), J is the same at every place holding a part; where those places are dense in a connected open set and the change of grid has a continuous derivative (FILL, a HYPOTHESIS), the change is affine there (mathematics).

- Old (11.2):

  > keeps every hypothesis (the analogue of `offsets_free_between_unreached_groups`).

  New:

  > keeps every hypothesis (the analogue of `offsets_free_between_unreached_groups`); **without CONN-G**, two classes at disjoint places keep every balanced family of each with two Jacobians (the check's K7b); **without FILL**, J = 1 at every place holding a part while the change is not affine (K7c).

- Old (11.3):

  > and the jumps of the classes span every balanced family at the places each class joins (DIR): two grids that both keep the account have one Jacobian at every place holding a part; on a connected open set of places that the parts fill they differ by an affine map | transitive through MU-3 (ii) | ISO, CONN, DIR (HYPOTHESES); A3.4's conservation clause |

  New:

  > the jumps of the classes span every balanced family at the places each class joins (DIR) and the classes chain every place holding a part through places they share (CONN-G): two grids that both keep the account have one Jacobian at every place holding a part; where those places are dense in a connected open set (FILL) they differ there by an affine map | transitive through MU-3 (ii) | ISO, CONN, DIR, CONN-G, FILL (HYPOTHESES); A3.4's conservation clause |

**Correction 12** · MU-3a's hypotheses carried into sections 0, 13 and 15. *Why:* As correction 11: the conditions stay in every sentence that states MU-3a.

- Old (12.1):

  > where the Collapse's jumps of momentum at separated places balance class by class (ISO), reach every part (CONN) and span every direction (DIR), the grid is fixed up to an affine map,

  New:

  > where the Collapse's jumps of momentum at separated places balance class by class (ISO), reach every part (CONN), span every direction (DIR) and chain every place holding a part through places they share (CONN-G), the grid is fixed up to an affine map wherever those places fill a connected open set (FILL),

- Old (12.2):

  > MU-3a: the Collapse's momentum jumps at separated places fix it, on ISO, CONN and DIR;

  New:

  > MU-3a: the Collapse's momentum jumps at separated places fix it, on ISO, CONN, DIR, CONN-G and FILL;

- Old (12.3):

  > (on ISO, CONN and a new hypothesis DIR)

  New:

  > (on ISO, CONN and the new hypotheses DIR, CONN-G and FILL)

- Old (12.4):

  > **New hypothesis named:** DIR (section 3), used only in MU-3a; without it, the grid is fixed only on the directions the jumps span.

  New:

  > **New hypotheses named:** DIR (section 3), used only in MU-3a; without it, the grid is fixed only on the directions the jumps span. From the check: CONN-G and FILL (MU-3a), LIN and PUSH (MU-1 route 1), COL-SPAN (BN-3's "breaks"), 𝔇-CR′ (BN-1's Lemma W in one observer's units), each in section 3 with what follows without it.

**Correction 13** · section 12, card C-MU3; section 1, G8. *Why:* G2: MU-3 (ii), on the class where it is used (a real normed space of momenta, continuous linear maps, finitely many places), is the instance of `delayed_law_breaks_momentum` conjunct (c) with every ρ_a = 1 (the check's `balance_kept_iff_one_map_from_Bprime_c`, compiled against the gemini root).

- Old (13.1):

  > G2 none on file (catalog, section 13);

  New:

  > G2: (ii) is, on the class where it is used (a real normed space of momenta, continuous linear maps, finitely many places), the instance of `delayed_law_breaks_momentum` conjunct (c) with every ρ_a = 1 (the check's `balance_kept_iff_one_map_from_Bprime_c`); the card keeps (i) and calls (c) for (ii);

**Correction 14** · section 1, G8; section 12, cards C-MU1 and C-BN3. *Why:* C-MU1 carried the form c·Bᵀ as given (correction 3); `energy_part_iff_same` is an instance with a proof of its own, which the proof gate does not allow (point 1): the check derives it from `energy_part_iff_affine` by substitution (`energy_part_iff_same_from_affine`).

- Old (14.1):

  > N = 4 new general statements (`momentum_factor_one`, `reading_as_covector`, `regridding_keeps_balance_iff`, `energy_part_iff_affine` with its step `relations_iff_linear`); `energy_part_iff_same` is the instance of `energy_part_iff_affine` with every q_a equal, proved directly (the freeze may keep it as an instance or drop it);

  New:

  > N = 4 new general statements (`momentum_map_from_push` with `momentum_map_eq`, of which `momentum_factor_one` is the instance M = c·1; `reading_as_covector`; `regridding_keeps_balance_iff` (i), its (ii) a call of `delayed_law_breaks_momentum` (c) with every ρ_a = 1; `energy_part_iff_affine` with its step `relations_iff_linear`); `energy_part_iff_same` is the instance of `energy_part_iff_affine` with every q_a equal, got by substitution (the check's `energy_part_iff_same_from_affine`), with no proof of its own;

- Old (14.2):

  > **C-MU1 · `momentum_factor_one`** (MU-1, route 1).

  New:

  > **C-MU1 · `momentum_map_from_push` with `momentum_map_eq`** (MU-1, route 1; the check's general form, compiled in `LEAN\patterns_codex2\check_momentum_units\CheckMomentumUnits.lean`: for every two real normed spaces V, W, every conversion M : ℝ → (V →L W) with a derivative at T₀, every B : V →L W and every push F on a part that the platform reads at zero momentum at T₀, M T₀ F = B F; with pushes in every direction, M T₀ = B. The card below, `momentum_factor_one`, is its instance M = c·1, B = 1, kept only as such.)

- Old (14.3):

  > G8 N (the instance `energy_part_iff_same` is not included in N);

  New:

  > G8 N (the instance `energy_part_iff_same` is not included in N, and is got by substitution: `energy_part_iff_same_from_affine`);

**Correction 15** · section 9 (i), BN-1; section 1, row BN-1. *Why:* Lemma W gives the parts outside l the same motion in α and β; their momenta in one observer's units are the same only if the conversion at their places is too, which is 𝔇 read for the clock rates, rulers and tilt at those places (𝔇-CR′). Hypothesis unnamed.

- Old (15.1):

  > and the parts outside l have the same momenta in both on the window (Lemma W, in those units),

  New:

  > and the parts outside l have the same momenta in both on the window (Lemma W, in those units: their readings by Lemma W, and the conversion at their places by 𝔇-CR′, the clock rates, rulers and tilt there the same in α and β on the window),

- Old (15.2):

  > | A3.4's conservation clause with HOLD-P (HYPOTHESIS), Lemma W (𝔇 with U), D7, A4 as the rate in that observer's units |

  New:

  > | A3.4's conservation clause with HOLD-P (HYPOTHESIS), Lemma W (𝔇 with U) with 𝔇-CR′ for its units (IMPORT, under test), D7, A4 as the rate in that observer's units |

**Correction 16** · section 9 (iii). *Why:* The rate H_A g(x, v) of law (F) jumps exactly where the change alters H_A g(x_a, v_a); with ∇ln f ≠ 0 it does not jump where the change keeps H_A and alters only v (∂h = 0), nor at v → −v (check K12). Where the change only moves energy among parts that only the clock rates and rulers act on, the paths are the same in α and β (check K9b), so R fails on the open window as well, and BN-1 carries the identity.

- Old (16.1):

  > so wherever ∇ln f ≠ 0 or ∂h ≠ 0 at their places, the rate that the clock rates and rulers give a part of l jumps at T₀ between α and β at one and the same place.

  New:

  > so the rate that the clock rates and rulers give a part of l jumps at T₀ between α and β, at one and the same place, wherever the change alters H_A g(x_a, v_a) (a change of H_A where ∇ln f ≠ 0, or of H_A ∂h(v_a, v_a) where ∂h ≠ 0, unless the two cancel; a change of v alone with H_A kept where ∂h = 0, or v → −v, leaves it: the check's K12).

- Old (16.2):

  > so it reduces to BN-1's identity.

  New:

  > so it reduces to BN-1's identity. Where the change only moves energy among parts of l that only the clock rates and rulers act on, their paths are the same in α and β (law (F) gives the momentum per unit energy a rate free of the energy: the check's K9b), so R is not met on the open window either; BN-1 carries the identity there with any rates.

- Old (16.3):

  > (for law (F)'s part, where ∇ln f = 0 and ∂h = 0 at their places on A's grid, or where the change alters neither the energy nor the velocity of the part).

  New:

  > (for law (F)'s part, where the change leaves H_A g(x_a, v_a) the same for every part of l: for example where ∇ln f = 0 and ∂h = 0 at their places on A's grid, or where the change alters neither the energy nor the velocity of the part).

**Correction 17** · section 9 (iv), what BN-3 gives; section 0, answer 4. *Why:* That every law of the class breaks the momentum needs an outcome with Σδg ≠ 0 to occur (COL-SPAN), and uses H2 and 𝔇-CR; d in COL-9's instance is the energy part of the jump.

- Old (17.1):

  > On law (F)'s class, every law of B′'s class (𝔇 with R*, on HOLD-P and H1) breaks the conservation of momentum,

  New:

  > On law (F)'s class, every law of B′'s class (𝔇 with R*, on HOLD-P, H1, H2 and 𝔇-CR), where the outcomes of l's change span the redistributions that keep l's energy and momentum (COL-SPAN), breaks the conservation of momentum,

- Old (17.2):

  > COL-9's jump d at x_a met by −d at x_b (DT-3) is the instance with two parts of zero momentum per unit energy:

  New:

  > COL-9's jump d at x_a met by −d at x_b (DT-3; d here the energy part of the jump, the two parts at rest on A's grid, so its momentum part is zero) is the instance with two parts of zero momentum per unit energy:

- Old (17.3):

  > So every law of B′'s class breaks the momentum at the moment just after some change wherever the gradient of ln f differs between the places of l's parts (on law (F)'s class).

  New:

  > So every law of B′'s class (with HOLD-P, H1, H2, 𝔇-CR and COL-SPAN) breaks the momentum at the moment just after some change wherever g is not affine in q over l's parts, and, for parts with one momentum per unit energy, wherever g, the gradient of ln f with the velocity term, differs between the places of l's parts (on law (F)'s class).

- Old (17.4):

  > | law (F) (DERIVED on its class, R a HINT); R* (the class under test); 𝔇 read for the clocks and rulers (IMPORT, under test); H1, H2, HOLD-P (HYPOTHESES); COL |

  New:

  > | law (F) (DERIVED on its class, R a HINT); R* (the class under test); 𝔇 read for the clocks and rulers (IMPORT, under test); H1, H2, HOLD-P (HYPOTHESES); COL with COL-SPAN (HYPOTHESIS) for "breaks" |

**Correction 18** · section 9 (vii). *Why:* ∂h(v, v) is a covector only under an affine change near the places: with J = 1 at a place and a second derivative there it gains a term (check K13).

- Old (18.1):

  > Under a change of grid with one Jacobian J at every place (MU-3a's class), every g_a and every q_a, both covectors, change by the one map J^(−T) at every place

  New:

  > Under an affine change of grid (one Jacobian J on an open set around the places of l's parts: MU-3a's class with FILL), every g_a and every q_a, both covectors there, change by the one map J^(−T) at every place (with J the same only at the places, ∂h(v, v) gains a term from the second derivative of the change: the check's K13)

**Correction 19** · section 11, general relativity's premise. *Why:* No straw: general relativity holds that the total of momenta at separated places has no meaning independent of a chosen path or a chosen system of coordinates, and Einstein's printed (8) with (8a) forms such a total, with the entry t^λ_σ, in his chosen coordinates. The sentence said a total is formed only with a symmetry or at infinite distance.

- Old (19.1):

  > So a total momentum of parts at separated places is not defined in general; one is formed only where the metric has a symmetry (a translation it keeps) or at infinite distance, where the metric is flat.

  New:

  > So the total momentum of parts at separated places has no meaning independent of a chosen path or a chosen system of coordinates: one independent of every such choice is formed only where the metric has a symmetry (a translation it keeps) or at infinite distance, where the metric is flat; in a chosen system of coordinates his printed law of conservation, (8) with (8a) of 25 November 1915, forms a total of the bodies together with an entry t^λ_σ for the clocks and rulers, and that total depends on the choice.

- Old (19.2):

  > Where the rulers have curvature, general relativity's carried total depends on the path, ours on the grid; neither is the other's instance.

  New:

  > Where the rulers have curvature, general relativity's total depends on the path or on the chosen coordinates and needs the entry t^λ_σ (the denial of HOLD-P); ours, with HOLD-P, depends on the grid, and the account of the bodies alone fixes the grid up to an affine map (MU-3a, on ISO, CONN, DIR, CONN-G and FILL); neither is the other's instance. The total itself is taken with no path and no connection between the separated places (law (F)'s local rate is read with the rods' own connection at each place, PATHS_DERIVATION's step on the rods, and written in the grid).

**Correction 20** · section 15, told item 3. *Why:* 'The gradient of the clock rate' is not BN-3's class: the class is the gradient of ln f (check K11); the hypotheses stay in the sentence; d is an amount of energy.

- Old (20.1):

  > in its widened form, B′ says that every law that waits for light breaks the momentum at the very moment after a change that moves energy between parts of a body at places where the gradient of the clock rate differs. A jump d at one place met by −d at another is the simplest instance:

  New:

  > in its widened form, with only the bodies and light holding energy and momentum, the clock rates and rulers at the body's parts waiting for light as what acts does, and the Collapse's outcomes spanning the redistributions of energy among the parts, B′ says that every law that waits for light breaks the momentum at the very moment after a change that moves energy between parts of a body at rest on A's grid at places where the gradient of ln f (the gradient of the clock rate divided by the clock rate) differs, and, for parts in motion, wherever −∇ln f + ∂h(v, v)/(2C²) is not affine in their momenta per unit energy (on law (F)'s class). An amount of energy d moved from one place to another is the simplest instance:

**Correction 21** · section 15, narrowed. *Why:* As correction 16; and the condition at the moment itself is not logically stronger than (b)'s: it is the condition where (b) is not available, and where R holds it is met and (b) carries the content.

- Old (21.1):

  > for what the clock rates and rulers give them (law (F)), that is where ∇ln f = 0 and ∂h = 0 at their places on A's grid, or where the change alters neither.

  New:

  > for what the clock rates and rulers give them (law (F)), that is where the change leaves H_A g(x_a, v_a) the same for every part of l (for example where ∇ln f = 0 and ∂h = 0 at their places on A's grid, or where the change alters neither).

- Old (21.2):

  > which is stronger than a condition on the derivative.

  New:

  > a condition on the rate itself (where it fails, the total momentum changes in proportion to the time since the change), where (b)'s condition on the derivative is not available; where R holds, the condition at the moment is met and (b) carries the content.

**Correction 22** · section 14, the unfounded objections. *Why:* The standing addition: the objections this check raised that the document, as corrected, answers.

- Old (22.1):

  > | 15 | "Observers in motion see momentum differently, so no total exists." | Section 6 (i): each reading converts through its own split; the total is of the converted readings (MU-1′), in one time and grid |

  New:

  > | 15 | "Observers in motion see momentum differently, so no total exists." | Section 6 (i): each reading converts through its own split; the total is of the converted readings (MU-1′), in one time and grid |
  > | 16 | "Energy and momentum are one four-vector, so the momentum must take the energy's factor f." | Section 5, route 2: they are the two coefficients of one action element; the energy's carries f because dτ = f dT, the momentum's none because dℓ = B dx (B6) |
  > | 17 | "Route 1 assumes the form of the conversion." | Section 5 (as corrected): with pushes in every direction the form and the factor follow (`momentum_map_from_push`, `momentum_map_eq`) |
  > | 18 | "The total in A's grid is general relativity's coordinate-dependent total in other words." | Section 11 (as corrected): that total needs the entry t^λ_σ and holds in his chosen coordinates; with HOLD-P the account of the bodies alone fixes the grid up to an affine map (MU-3a) |
  > | 19 | "BN-1 rests on R." | Section 9 (i): `window_any_rate` substitutes marker places, so R is met by every pair of rates; BN-1 uses no R |
  > | 20 | "BN-3 is Theorem B's energy statement again." | Section 9 (iv): it is a condition on the total momentum's rate at the moment after the change, with its exact class (`energy_part_iff_affine`) |
  > | 21 | "The term ∂h(v, v) brings in general relativity's connection." | PATHS_DERIVATION's step on the rods: the rods' own connection, read in a rigid box at one place; the total is taken with no connection between places (section 11, as corrected) |


---

## 9. What is not yet understood (exact statements; nothing offered to close them)

- The derivation's NU-M1 to NU-M4 stand, NU-M1 with CONN-G and FILL added (correction 12).
- Whether the Collapse's classes chain every place holding a part through places they share (CONN-G), whether those places fill a connected open set (FILL), and whether the outcomes of a change of l span the redistributions of energy among its parts with their velocities kept (COL-SPAN): each is about how the Collapse works, out of scope (registry 2.1); each is stated as a HYPOTHESIS with what follows without it.
- MU-2 at the level of totals: which times keep the account is DT-3's and T1's question (correction 10); this check adds no statement on it beyond K5b.

## 10. For the author, and what is told (physics item 9)

**For the author: no question.** Told, nothing to answer:
1. **Narrowed by this check, with its computation:** (a) section 7's sentence that the momentum is the same at every moment in T_A exactly when it is in T_A + w·x is withdrawn (K5b; Document 5's T1); (b) MU-3a needs two further hypotheses, CONN-G and FILL (K7b, K7c); (c) that every law of B′'s class breaks the momentum (BN-3) needs the Collapse's outcomes to span the redistributions (COL-SPAN); (d) BN-1's Lemma W in one observer's units needs 𝔇 read for the clocks at the other parts' places (𝔇-CR′); (e) every time in MU-1 and MU-2 is every time of the class (R-a) (K2c); (f) 9 (vii) holds for affine changes (K13); (g) two routes, not three on independent premises, carry MU-1, and they share B6. Nothing proved is removed.
2. **Made stronger:** MU-1's route 1 needs no form of the conversion given (`momentum_map_from_push`, `momentum_map_eq`); on DERIVE-SHARE-M's classes MU-1 needs no A4 (route 2 with DB); the narrowing of B′'s (b), (c) is smaller than the derivation says (they apply wherever the change leaves H_A g(x_a, v_a) the same; K12).
3. **Physics item 8:** general relativity's premise is restated in full (the coordinate-dependent total of Einstein's printed (8), (8a) with t^λ_σ), so the difference stands where the mathematics carries it: HOLD-P, and the grid fixed by the account of the bodies.
4. **Document 5, next release:** line 768's In words drops R; three headings (lines 1288, 1390, 3083) put B′ under every delayed law.

**Alarm:** none. No result here reads against the author's words: msg_1095 and msg_1096 (momentum from the Collapse and Granularity; both momenta by one logic) are hints, and route 2 with DB is the route nearer them.

## 11. Lean (scratch; the check's folder `LEAN\patterns_codex2\check_momentum_units\`)

- **The copies.** `MomentumUnits.lean` (sha256 `92af99f6…7051`, as the derivation states), compiled with `lake env lean` run from `LEAN\patterns_codex2`: exit 0, no warning; output identical to the deriver's log (`compile_copy.log`, sha256 `a545ab8b…bef9`, equal). `MomentumUnitsWindow.lean` (sha256 `044f5580…0f7a`), compiled with `lake -d LEAN\gemini env lean` on the copy kept in the check's folder: exit 0; output identical (`compile_window_copy.log`, sha256 `c8a27d43…7267`, equal).
- **`#print axioms`**, every card: `momentum_factor_one`, `reading_as_covector`, `regridding_keeps_balance_iff`, `relations_iff_linear`, `energy_part_iff_affine`, `energy_part_iff_same`, `window_any_rate`: each `[propext, Classical.choice, Quot.sound]`.
- **The check's files.** `CheckMomentumUnits.lean` (the copy with `Additions.part` appended; `lake env lean` from `patterns_codex2`): `momentum_map_from_push`, `momentum_map_eq` (the general route 1), the derivation of `momentum_factor_one` from them, `energy_part_iff_same_from_affine`, and the witnesses below; exit 0, no error. `CheckMomentumUnitsWindow.lean` (the window copy with `AdditionsWindow.part`; `lake -d LEAN\gemini env lean`): `balance_kept_iff_one_map_from_Bprime_c` (MU-3 (ii) from B′ (c)) and the BN-1 witness; exit 0, no error. Each new statement on `propext`, `Classical.choice`, `Quot.sound`.
- **Witnesses for each card's hypotheses:** `momentum_factor_one` (a nonzero push and clock rate meet every hypothesis); `momentum_map_from_push` (its instance M = c·1 compiles from the deriver's hypotheses); `reading_as_covector`, `regridding_keeps_balance_iff`, `relations_iff_linear`, `energy_part_iff_affine`, `energy_part_iff_same` have no hypothesis beyond their types: for these the witness is that each side of each iff can fail (regridding (ii) with the maps 1 and 2·1 on two places; energy_part_iff_affine with q = (0, 1, 2), g = (0, 1, 0)); `window_any_rate` (two parts, momenta that change, rates that differ between the histories, every hypothesis met).

## 12. Files

In `docs\gr-doc5-at-once\reviews\CHECK-DERIVE-MOMENTUM-UNITS_work\`: `check_mu.py` → `check_mu_output.txt` (27 of 27 True); `check_quotes_words.py` (the author's six quotations found word for word in his archives; the brief's word list: 0 in the derivation outside his quoted words, 0 in the corrections); `corrections.json` and `verify_corrections.py` → `corrections_block.md` and `DERIVE-MOMENTUM-UNITS.as_corrected_preview.md` (a preview of the derivation with the 48 edits applied, for the fix; not the derivation); `rows.json` and `compose_report.py` (this report); copies of the Lean files and logs (`CheckMomentumUnits.lean`, `CheckMomentumUnitsWindow.lean`, `Additions.part`, `AdditionsWindow.part`, `compile_copy.log`, `compile_window_copy.log`, `compile_check.log`, `compile_check_window.log`).
