# CHECK-DERIVE-OVERLAP · the independent check of DERIVE-OVERLAP (geometry-where-when-what; blocker 1 of the open proofs)

**State: DONE.** Sunday 6 December 2026, started 10:17 PST, written 10:42 to 10:46 PST (times by `date`; the 2026 Laptop). Corrections verified by script: 38 corrections in 47 old/new pairs, each old text found exactly once, also in sequence (`CHECK-DERIVE-OVERLAP_work\verify_corrections_output.txt`; apply-ready `corrections.json`); words check 0 hits. THEORY_COMMON read; GR_PROMPT.md read. Template T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), the standing additions of both and of `specs\SERIES_WAVE_1_MESSAGES.md` (no sub-agents were spawned; no search outside the named folders). Nothing in the derivation, a SPEC, a page, a library file or a Lean root was changed; no `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`. NEXT: the controller applies the corrections of section 5 (one edit round), then the freeze of the cards.

**Checked:** `derive\DERIVE-OVERLAP.md` (UNCHECKED, 350 lines, read whole); its scripts `derive\scripts_overlap\` (read; outputs compared, not re-run, since running them rewrites files in the derivation's folder); its scratch Lean `LEAN\patterns_codex2\derive_overlap\DeriveOverlap.lean` (SHA-256 `3c257aa93e44041770ffb22251603fdcc73eebecdeb3f2be849173c2a98c6674`, as the derivation states), copied to `LEAN\patterns_codex2\check_overlap\CheckOverlapCopy.lean` and compiled with `lake env lean` from `patterns_codex2`: exit 0, the thirteen checks on `propext`, `Classical.choice`, `Quot.sound` only (`CHECK-DERIVE-OVERLAP_work\compile_copy.log`).

**Read:** `PHYSICS_RULES.md` 7 to 14, `PROOF_GATE.md`, `GR_PROMPT.md`, `THEORY_COMMON.md` whole; T2, T1 and the standing additions named; ARCH `msg_1444_1445_…tilt.txt` and `msg_1446_…txt` whole; `reviews\NOTES-OVERLAP.md` and `reviews\SOURCE-DO11.md` whole; `DERIVE-LOCAL-FACTOR.md` sections 7 to 9 and its premise table (by search); the SPEC of `geometry-where-when-what` (Part T 3.5, 3.7, the four lists); Lean, read only: `Ownership.lean` (lines 40 to 300 and the declaration list), `OwnershipTargets.lean`, `Projection.lean` (declaration list, lines 35 to 75, 586 to 662), `SpeedFix.lean` (by search), `TwoBodyCount.lean` (the headline), `General/Clock.lean` (D0-K's hypotheses). Roughly 300 KB.

**My own computations:** `CHECK-DERIVE-OVERLAP_work\check_overlap.py` (exact sympy rationals and symbols and Python Fractions; mpmath at 40 digits for K7 and 50 digits for K8): **255 checks, 255 pass** (`check_output.txt`, `check_rows.json`); `maxwell_halfspace.py` (mpmath, 25 digits; `maxwell_halfspace_output.txt`). **My own Lean:** `LEAN\patterns_codex2\check_overlap\CheckOverlapExtra.lean` (SHA-256 `2d4262f20d2b339085c4d99c741d40d25e757c88a3752767c8fcdb4edb46d2a3`; copy in the work folder), six statements over every finite index of directions, every external block, every cross block and every invertible internal block: `zero_momentum_is_zero_momentum`, `zero_momentum_full_clock`, `inverse_external_block`, `inverse_cross_block`, `inverse_internal_block`, `reversal_isometry_iff`; `lake env lean`: exit 0, no error, no `sorry`, each on `propext`, `Classical.choice`, `Quot.sound` only (`compile_extra.log`; three linter warnings: two unused section variables, and the hypothesis `hM` of `reversal_isometry_iff` is not used, so the statement holds without M·M = 1).

---

## 1. Verdicts at a glance

| # | Claim | Verdict |
|---|---|---|
| V1 | OV-0: the pairing, data once; F1 to F6b instances, zero included; nothing says whether spaces are orthogonal | AGREE AFTER CORRECTION (C33) |
| V2 | OV-1: the overlap as a quantity | AGREE AFTER CORRECTION (C8; C17 STRENGTHENS (6)) |
| V3 | OV-2: from the overlap to the factor or the share; F-6 as its instance | AGREE |
| V4 | OV-3: the parity theorem, both directions, every quadratic reading, every space, N waves | AGREE as mathematics; its reading AGREE AFTER CORRECTION (C1, C2) |
| V5 | OV-4: the cross block and the volume | AGREE; (c) AGREE AFTER CORRECTION, STRENGTHENED (C5, C6, C7) |
| V6 | Proved unable: F1 alone, F2, F5, F3 except K_Q, F3 on K_Q for opposite circular charges, F6a through an angle alone, F6b through the volume alone | AGREE for each; F3 except K_Q after C2; F3 on K_Q after C3 (PAIR-ACTION named) |
| V7 | Able in form, each "missing" one datum | AGREE AFTER CORRECTION (C14, C15, C16) |
| V8 | OV-6: DO-11 excludes F3 at fixed profiles as the force carrier | AGREE AFTER CORRECTION, NARROWED to a named premise (C19 to C23) |
| V9 | OV-5 (1): F1's overlap energy is exactly −𝒪 | AGREE AFTER CORRECTION (C9) |
| V10 | OV-5 (2): held twice by the readings, added once by A3.1 | AGREE |
| V11 | OV-5 (3): the cross-term energy linear in the receiver's charge, at its own places | AGREE AFTER CORRECTION (C10 to C13) |
| V12 | OV-5 (4), (5): placement of a local quadratic energy; entry into the curvature of M3,1 through law (T)'s totals | AGREE |
| V13 | OV-5 (6): conservation does not fix the placement; the totals of regions that cut the pair decide | AGREE AFTER CORRECTION, STRENGTHENED (C18, C28, C29) |
| V14 | Section 12, physics instruction 8: the premise as general relativity holds it | AGREE AFTER CORRECTION (C24, C26, C30, C31) |
| V15 | Section 12, bridge (1): Maxwell's placement integrated over every region holding both charges holds the same total | DOES NOT AGREE (K7; corrected text C25) |
| V16 | Section 12: the decider | defined; not shown performable (C27) |
| V17 | Cards: OV-DEF WRITE, OV-TYPE WRITE, everything else ONE-LINE or ALREADY | OV-TYPE AGREE; OV-DEF AGREE AFTER CORRECTION (C32, C33); two ONE-LINE rows rest on a hypothesis (C34); one row's description (C35) |
| V18 | The 17 results to re-prove in the wider type | AGREE AFTER CORRECTION: one result on `Blocks` and one family on a product symbol are missing (C36) |
| V19 | Section 7's finding (with every pairing of kind (α) or (β) zero the observed sign cannot come from the Geometry, on REV and QUAD) | AGREE |
| V20 | The scratch Lean as described | AGREE (compiled again; one docstring's reading narrowed in C35) |

---

## 2. Audit of the premise table and the law list (before any recomputation)

**Labels present and correct:** A3.1 to A3.4 (each use says which); GEO-X-3 (DEFINED on GEO-P01, UNTRACED); msg_1446 (1) as HINT (the author's decision, quoted exactly; ARCH file compared word for word); F-2 (frozen); the odds' form (UNTRACED); OC-1; law (T) (DERIVED on H-P, HINT); H-P; linearity for given rulers (DERIVED); REV, CIRC, QUAD, LOCAL, FACTOR, OPT-PLACE (UNTRACED); LIN-SYM (DERIVED for F1, HYPOTHESIS for a cross block); COL-13 (HINT); E-4 (i) (OBSERVED); DO-11 (OBSERVED, on M-3 UNTRACED and F-3 IMPORT). No one number for the amount of energy is carried between observers; zero divergence is nowhere used as conservation; no place is singled out (no mention of L); no older document is a source; the Kaluza-Klein form is IMPORT and a structure to test, never a premise; PRODUCT-ISO is not used. Nothing says two spaces are orthogonal or that they are not (search for "orthogonal": line 7 and 110 say it is not determined; line 171 is the ĝ-orthogonal complement of the internal directions, linear algebra inside one metric; line 342 is an objection's words).

**Findings in the table:**
1. **REV is wider than the derivation can use.** It says ℛ "is an isometry of each comparison form it acts on". A comparison form with a cross block X between the charge space and M3,1 (or another space) is kept by ℛ = 1 ⊕ M exactly when X·M = X (compiled `reversal_isometry_iff`; K2 on random members and on the value-plane connection form). Read literally, REV would therefore remove by hypothesis the odd part on which F6a and F6b rest (OV-5 (3) and OV-7 call them "able in form"). REV is needed only as an isometry of the charge space's own inner product (F5's marginal, S11). Correction C1.
2. **"ℛ acts on K_Q alone"** is used in the F3 row ("on every other space: kept by ℛ (ℛ acts on K_Q alone)") but is not in REV. It is on file as LF-6 item 3 ("A charge's reversal acts on K_Q alone"). Correction C1 adds it; C2 states F3's verdict for its whole class (every space on which ℛ is the identity).
3. **Premises used and not in the table:** PAIR-ACTION (F3 row, "on CIRC and PAIR-ACTION"); ONE-RATE (OV-5 (6), section 12); EQP4 (OV-6, F6a); M-1's premises ONE-MODE and PHASE-UNIFORM, and OPT-JOINT (the F3 row's filter part, through LF-6). All UNTRACED on file (DERIVE-LOCAL-FACTOR's table). Correction C3; the line "Unreviewed laws and imports" gains them (C37).
4. **"Kernel positivity" has no label of the six kinds.** In the Lean on file the kernel's existence, symmetry and representation are the HYPOTHESIS `hrep` of D0-K (`General/Clock.lean`, gemini root: "theorems of mathematics (Littman, Stampacchia and Weinberger, 1963; Grüter and Widman, 1982) ... that the Lean library does not have"). Positivity is of the same kind. OV-1 (4) and (6) rest on them. Corrections C4, C34.
5. **EXT-CLOCK-X is labelled NOT NAMED, but part of it is derived** (section 3, V5). Corrections C5 to C7.

**Law list:** every law met is listed with a label. Two rows need text: Maxwell's placement is described as "between the charges", which is not Maxwell's placement (K7; C30), and the comparison side should carry Tolman's form, the form in which Einstein's equations give the clock-rate totals of a region that does not change in time (C24, C30; IMPORT, comparison side, a premise of nothing). **Unreviewed laws and imports the results rest on**, after the corrections: H-P (through law (T)); REV, QUAD, LOCAL, CIRC, PAIR-ACTION, FACTOR, OPT-PLACE, EQP4, ONE-RATE, the odds' form (UNTRACED); LIN-SYM where named; the kernel's symmetry and positivity (mathematics not in the Lean library, held as a hypothesis); F-3 (IMPORT) and M-3 (UNTRACED) under DO-11.

---

## 3. The verdicts, claim by claim

**V1. OV-0, the pairing.** AGREE AFTER CORRECTION. The five data and two readings are stated once; the witnesses compile (`f1Data` with `f1Data_density` for F1; `crossData` with `jointForm` for F6a and F6b); F2, F3, F4, F5 are instances by their readings (D2); zero cross blocks are an instance (`jointForm_zero_cross`). The approved "+" is the instance with every cross block zero, and the widening is the author's (msg_1446 (1), exact). Correction C33: (D4) says the inner product is symmetric and OV-1 (4) uses it, but `PairingData.form` is any bilinear form; the card should carry `form_symm`, and it should say that (D3)'s comparison enters only through `form`'s dependence on the point and that its units are not carried.

**V2. OV-1.** AGREE AFTER CORRECTION. (1), (3), (4), (5) agree (K12 recomputes the symmetric-kernel identity; S6 and Mathlib's `map_sum` carry (2) for every quadratic reading). (2)'s sentence on F1 is incomplete: law (T)'s amount holds the once-added pair amounts as entries (A3.1), each makes a deficit, and every whole reads it, so whole C's reading holds −𝒪_F1(e_C, u_{σ_AB}), of degree one in each of A, B and C (K6). "No term joins three or more wholes" is true of every quadratic reading (the mathematics of (2)); F1's readings are not quadratic in the wholes once the pair amounts are entries. Correction C8. **(6) STRENGTHENED:** the proof needs no COL-13. u_B > 0 at every place by the kernel's positivity, so every share of positive total, one held at a single place included, gives a positive overlap (K10). Correction C17.

**V3. OV-2.** AGREE. The identity centre(p̃, w) − c = (c̃ − c) + 𝒪(p̃, (x − c̃)w)/𝒪(p̃, w) is F-2 (i) rewritten (K10, every dimension tried, exact). F-6's instance gives the receiver's mean clock rate over its share, E_p[f] = 1 − 𝒪_F1(p, u)/Σp (K10); the factor at each place is law (T)'s and C2's, as the text says ("the offset needs the receiver's share paired with the whole factor"). So F-6 is a call chain of C2, law (T) and F-2, as the audit's ALREADY says.

**V4. OV-3, the parity theorem.** As mathematics: AGREE, in full generality and in both directions.
- *The identity.* For every real vector space, every quadratic form Q and every real-linear involution ℛ: Q(v) − Q(ℛv) = 2·polar_Q(v₊, v₋) (Mathlib's polar, Q(a + b) − Q(a) − Q(b)). Compiled again (`odd_part_eq_polar`).
- *Both directions.* Q∘ℛ = Q exactly when polar_Q(V₊, V₋) = 0 (`invariant_iff_no_cross`, compiled again; any module, any linear ℛ with ℛ∘ℛ = id). K1 rebuilt both directions on N wholes (N from one to five, blocks of one to three dimensions, the receiver's involution in a non-orthogonal basis): the symmetrized form is kept and pairs V₊ with V₋ to zero; adding a pairing makes the form change by exactly twice it.
- *N waves, and the two kinds.* With ℛ acting on the receiver's block alone, polar(v₊, v₋) splits exactly into Σ over the other wholes of polar(s_k, r₋) (kind (α)) plus polar(r₊, r₋) (kind (β)) (K1). The split is exhaustive.
- *Every reversal of the right kind.* A complex conjugation is real-linear, so the theorem covers it (K1, Hermitian forms).
- *The reading* ("every dependence of a receiver's odds on the sign of its charge comes through such a pairing; where every such pairing is zero, E-4 (i) fails for one of the two signs") holds on REV, QUAD, the odds' form, F-2 and OC-1, as the text names them. It is a necessary condition only; the derivation claims no converse except OV-3 (5), whose hypotheses K11 confirms (and K11's HYPOTHESIS member shows that the strictly ordered pair must be among occupied options, as the text's "on them" says). AGREE AFTER CORRECTION for the reading: REV as worded keeps every comparison form, which would exclude by hypothesis the cross-block forms that OV-7 calls able (section 2, finding 1). Corrections C1, C2.

**V5. OV-4.** (1) to (3), (a), (b): AGREE (K9: Schur's determinant, evenness in X, g_E = g_hor exactly when X = 0 for definite g_I; the HYPOTHESIS member for indefinite g_I; Lean `joint_det`, `joint_det_even` compiled again). (c): AGREE AFTER CORRECTION, **STRENGTHENED**. Which block a store's clock reads is not only a premise to name: it follows from the store's internal state, by mathematics.
- At zero internal momentum along the joined directions, Xᵀv + g_I w = 0, that is w = −g_I⁻¹Xᵀv, the full clock square vᵀg_E v + 2vᵀXw + wᵀg_I w equals vᵀ(g_E − Xg_I⁻¹Xᵀ)v, the horizontal one (compiled `zero_momentum_full_clock`, `zero_momentum_is_zero_momentum`; K4 on every size tried, any signature).
- The external block of the inverse joint metric is g_hor⁻¹ (compiled `inverse_external_block`; K3). So the jet energy of a wave with zero internal momenta, which uses ĝ^{μν}, reads g_hor.
- At zero internal velocity the clock reads g_E.
- With internal momenta k, the jet energy adds 2ĝ^{μa}k_a j_μ, so the store's clock depends on its charge moment.
What stays not yet understood is which internal state the observers' clocks have along the joined directions. Corrections C5, C6, C7. This also gives `one_clock`'s re-proof its hypothesis: under CurvM31 restated on g_hor, stores of zero internal momentum share one clock (V17).

**V6. Proved unable.** Each proof was checked.
- *F1 alone* ("alone" means no entry odd in the receiver's charge): the receiver enters through its share, which ℛ keeps, and the others' deficits do not involve it. AGREE.
- *F2*: both readings kept. AGREE.
- *F5*: the internal norm is kept by REV's isometry of the charge space's own inner product (S11), and the internal measure is a datum of the Geometry, not of the receiver's state. AGREE.
- *F3 on every space but K_Q*: AGREE AFTER CORRECTION C2. The proof is "ℛ acts as the identity there". That is a premise (LF-6 item 3), now named in REV, and the statement holds for its whole class (every space on which ℛ is the identity).
- *F3 on K_Q for opposite circular charges*: AGREE (LF-4 (iv): no cross term in J or E at any phase, on CIRC; LF-5 (2), on PAIR-ACTION; PAIR-ACTION added by C3).
- *F6a through an angle alone*: AGREE (LF-8; an angle is a datum, kept by ℛ).
- *F6b through the volume alone*: AGREE (OV-4 (b): every volume read on g_E or g_hor is even in X and holds no wave; this holds whether the reversal is read on the state or, through θ → −θ, as X → −X).

**V7. Able in form, and what each waits on.** AGREE AFTER CORRECTION.
- *F1 with an odd entry*: the coefficient κ = 4πG/C² is derived (law (T)). The row says it waits on "the entry's amount and its placement (OV-5 (6))". For an entry that is a local quadratic energy (LOCAL), OV-5 (4) derives the placement (the marginal of its polar density). So only the amount is missing there, and the placement is missing only for an entry that is a response. Correction C16: nothing derived may be called missing.
- *F4* waits on the profile p (not derived), on `Forces.Targets`' identification and on the placement. AGREE as on file.
- *F6a reading J_Q*: AGREE, waiting on the tilt's law of change (D3), or on Ω₀, or on a K_E Form that depends on place (LF-7). One reading needs correction: F6a's energy term 2k_ak_bĝ^{ab}|ψ|² uses an entry of the INVERSE metric. That entry is made also by cross blocks joining K_a and K_b to M3,1, where the metric has no a–b entry (K3: a member with ĝ_{ab} = 0 and ĝ^{ab} = −16/45). So the term is not F6a's alone. Corrections C14, C15.
- *F6b through the energy and the motion*: AGREE, waiting on the law of change of the cross block. Its formulas need the corrections of V11.
- "Missing" is otherwise exact; I found no derived result called missing elsewhere, except the part of EXT-CLOCK-X in V5.

**V8. OV-6, DO-11.** AGREE AFTER CORRECTION, **NARROWED** (physics instruction 9: what, where and why below).
- *The observation itself, recomputed.* Feldker's balance on the outer ion gives d³ ∝ R + 1/4, so R = (5/4)·1.21³ − 1/4 = 1.96445125 exactly from the printed 21 %, and L = (9/5)^(1/3) for R = 2 (K8).
- *The exponent* of the source's charge: p = log₂R = 0.97412636619012925579, over 0.86665712514786381443 to 1.0784204854242702941 for ±1 µm (K8; R values read from `SOURCE-DO11_work\rows.json` at their stored digits; 20 significant digits shown).
- *Millikan's exponent* of the receiver's charge: 0.99608650875704319561, standard error 0.0018670896043027990739 (SOURCE-DO11's least-squares exponent in ln e_n against ln n over the 13 values, on M-3; 20 digits shown).
- Both exclude ½ and hold 1, so E-4 (ii)'s product reading stands as OBSERVED, as the text says.
- *The step that excludes F3.* It rests on an unstated premise: that the force is proportional to F3's cross term (of degree one in it). The cross term at fixed profiles goes as √(J_aJ_b) (LF-4 (i), `scaled_mode`), so a force proportional to it gives √2, and the observed ratio 2 excludes it. But a force odd and of degree two in the cross term c (c·|c|) gives the product (K8, HYPOTHESIS check).
- *What is on file.* F3 reaches an offset only through Granularity's filter (LF-5 (1): "Route (b) changes the share p, not the factor w. ... Route (b) reaches an offset only through w ... or through Granularity's share g (LF-6)"), and the derivation itself says DO-11 does not decide LF-C1, whose filter part this is.
- *So the exact statement:* DO-11 excludes every force proportional to F3's cross terms at fixed profiles; it does not decide F3's route through Granularity's filter. Corrections C19 to C23.

**V9. OV-5 (1).** AGREE AFTER CORRECTION. The identity ∫f de_A = E_A − Σ_j 𝒪_F1(e_A, u_j) is exact for every decomposition 1 − f = Σ_j u_j, and the premise table says j runs over the entries of law (T)'s amount. The text instead says "j over every whole". Law (T)'s amount holds each once-added pair amount σ (A3.1, OV-5 (6)), with its own deficit u_σ, so A's reading also holds −𝒪_F1(e_A, u_σ). That term depends on the placement and is not zero (K6, nine families, exact). The overlap energy of A with B, defined as the term of B's own entry, is exactly −𝒪_F1(e_A, u_B), as claimed. Correction C9.

**V10. OV-5 (2).** AGREE (K12: Σ_aΣ_{b≠a}K_{ab}m_am_b = 2Σ_{a<b}K_{ab}m_am_b for every N tried; R7's `two_body_count_headline` carries the two-body instance on file, "beside each body: the potential energy twice"). The claim covers every N and every symmetric kernel, so it is general.

**V11. OV-5 (3).** AGREE AFTER CORRECTION.
- *The odd part.* It is exactly 2k_a[Σ_μ ĝ^{μa}j_μ + Σ_{b≠a}ĝ^{ab}k_b|ψ|²], linear in k_a (S4 and my K5, symbolic). On K_Q's value plane it is −2Σ_μ s_μX_μ ε(u, ∂_μu) (S5).
- *Three readings need correction.* (i) The coefficients ĝ^{μa}, ĝ^{ab} are entries of the inverse metric: ĝ^{μa} = −(g_hor⁻¹Xg_I⁻¹)^{μa} (compiled `inverse_cross_block`). The text calls ĝ^{0a} "the time–internal part of the metric" and identifies it with ĝ(∂_t, ∂_a) = X_{ta}. These differ: K3 gives a member with ĝ_{ta} = 1 and ĝ^{ta} = 0, and one with ĝ_{ta} = 0 and ĝ^{ta} = −3/91, wherever g_hor has a time–space entry. The entries ĝ^{μa} are not all zero exactly when X is not zero. (ii) For a receiver standing still, the odd density is 2k_aφ²(−ωĝ^{0a} + Σ_{b≠a}ĝ^{ab}k_b). S13's −2k_aωĝ^{0a}φ² drops the second term, which is not zero wherever the receiver has another internal momentum and ĝ^{ab} ≠ 0 (K5). (iii) "A cross block's energy: linear in the receiver's charge moment" holds for the part odd in the moment. The cross block also changes the parts even in it: the internal block of the inverse becomes g_I⁻¹ + g_I⁻¹Xᵀg_hor⁻¹Xg_I⁻¹, which enters quadratically in the moments, and the external block becomes g_hor⁻¹ (compiled `inverse_internal_block`, `inverse_external_block`; K3b).
- *What stands.* Only the odd part bears on E-4 (i) (OV-3), and it is linear in the receiver's charge moment; the claim's substance stands. It sits at the receiver's own places by GEO-X-3, as stated.
- Corrections C10 to C13.

**V12. OV-5 (4), (5).** AGREE. Fubini on the fibre (the form of `marginal_clock_work`); law (T) through totals for every region; no curvature of an internal space is used (msg_888, msg_1223 exact).

**V13. OV-5 (6).** AGREE AFTER CORRECTION, **STRENGTHENED**.
- *The general counterexample* (every σ = λ_Aσ_A + λ_Bσ_B + τ with τ of total zero gives U_AB once to every region holding its whole support) is right, and it covers N bodies of arbitrary shape (τ any signed density). Conservation (A3.1, A3.2, the totals of regions holding the arrangement) does not fix the placement.
- *Two things need correction.* (i) "Maxwell's placement (all of it between the charges)" is not Maxwell's placement (V15, K7). (ii) "The curvature totals of the regions that cut the pair read it": for a placement that reaches beyond the arrangement, as Maxwell's does, a region that holds both charges already reads the difference. The ball of radius R > d about one charge holds U(1 − d/R) of Maxwell's placement, against U for every placement within the arrangement (K7).
- *So the deciding regions are those that cut the support of the placement.* This widens the decider: no region need cut the pair to tell Maxwell's placement from the others. Corrections C18, C28, C29.

**V14. Section 12, the premise as general relativity holds it.** AGREE AFTER CORRECTION.
- *What agrees.* Einstein's equations with Maxwell's stress-energy beside matter's, the Lorentz force added to straightest paths, and the rest energy read the same at every place are general relativity's premises, stated as it holds them.
- *Two straw parts.* (1) "The electric energy is spread through the space between the charges": Maxwell's density ε₀|E|²/2 is at every place of space, and its interaction part for two charges, ε₀E_A·E_B, is signed. For two point charges at separation d it puts none of U inside any ball about either charge of radius less than d, U(1 − d/R) inside such a ball of radius R > d, net zero in the slab between the planes through the two charges, and U/2 beyond each (K7, by the surface-integral argument and by quadrature to 16 or more digits). It is negative midway between like charges. (2) The comparison that law (T) needs is the clock-rate total of a region. For an arrangement that does not change in time, Einstein's equations give, with N = f, Δ_h f = (4πG/C⁴)·f·(ε + Σ_i p_i), ε the energy density and p_i the principal stresses (from R_tt = f·Δ_h f and R_tt = (8πG/C⁴)(T_tt − ½T g_tt); Tolman's form; IMPORT, comparison side). For Maxwell's E, ε + Σ_i p_i = ε₀|E|², twice its energy density (K12), and whatever holds the charges apart enters with its own stresses. So general relativity's placement for the clock-rate totals is Tolman's, not ε₀|E|²/2 alone.
- Corrections C24, C26, C30, C31. The burden stays on general relativity's premise, as the derivation puts it; with the corrections, the premise is the one general relativity holds.

**V15. Section 12, bridge (1).** DOES NOT AGREE. The text: "The curvature total of every region that holds both charges holds their potential energy once ..., and Maxwell's placement integrated over such a region holds the same total." The computation: the ball of radius R > d about charge A holds both charges, and Maxwell's interaction amount inside it is U(1 − d/R). The surface integral of ε₀E_A·E_B over the sphere of radius s about A is (q_Aq_B/4πε₀)·s⁻² for s > d and 0 for s < d, since E_A is normal and of one size on that sphere and E_B's surface integral over it is zero when B is outside; integrated, 0 for R < d and U(1 − d/R) for R > d. K7 confirms it at R/d = 0.5, 2 and 5 for two separations, to 10⁻⁹ or better. Only over all of space does Maxwell's placement hold U. Corrected text: C25.

**V16. The decider.** The observation named (curvature totals of regions that cut the support of the placement, against the amounts inside) is defined. The exact quantity is: two placements σ, σ′ differ, in the boundary integral of f·h^{ij}a_j√det h over ∂V (a the holding acceleration, a_j = C²∂_j ln f), by 4πG∫_V(σ − σ′) in law (T)'s units (law (T) through totals with the divergence theorem). The text adds "for an arrangement whose binding is a large share of its amount". It names no arrangement, and none on file has an electric binding that is a large share of its amount; the size of the difference against what instruments read is not computed. So the decider is defined, not yet shown performable. With V13's widening, a region that holds both charges suffices against Maxwell's placement. Correction C27.

**V17. Cards and the minimum-chain audit.**
- *OV-TYPE `BlocksX`: AGREE.* It is needed: every result on `Blocks` assumes no cross block by its type, so by msg_1446 (1) and the proof gate each is now the zero-cross instance. `pathRateH_ofBlocks` compiles. Its freeze waits on EXT-CLOCK-X, now narrowed by V5.
- *OV-DEF `PairingData`: AGREE AFTER CORRECTION.* As a definition in the library (GEO-X-17) it is needed by R012, R004 and R011. But no Lean statement of this derivation uses it: every one is ONE-LINE or ALREADY on Mathlib, and c2 `overlap_factorizes` has its own types. By G7, its Lean form is written with the first frozen statement stated on it (c2 restated as its FACTOR instance, or F-6's call chain). Corrections C32, C33.
- *OV-1 (4) and (6)*: "ONE-LINE" holds only on the kernel's symmetry and positivity, which the Lean library does not have (D0-K holds them as a hypothesis). Correction C34.
- *The row "`one_clock` does not carry to the full clock"*: `cross_changes_full_clock` proves that the cross block enters the full clock linearly (2vᵀXw) for some internal velocity. The full clock already differs between co-located stores of different internal velocities at zero cross block (wᵀg_I w). With `zero_momentum_full_clock`, `one_clock` carries, on `pathRateH`, to stores of zero internal momentum. Correction C35.
- *All other verdicts (ONE-LINE, ALREADY, NOT NEEDED): AGREE.*

**V18. The list of 17 to re-prove.** I checked the 14 of OWN-1 and the 3 of PROJ-1 against every live use of `Blocks`, `pathRate`, `CurvM31`, `NoWarp` and `one_clock` in the `patterns` root (search of `*.lean`, excluding the `codex_out` and `reports` copies). They are as listed, with the two users to re-point. Missing:
- `CollapseFromObservation.OwnershipTargets.physical_clock_goal`, a target stated on `Blocks` (to restate).
- On the same footing as PROJ-1's base-only clock, which the list includes though it is not on `Blocks`: the product symbol of SPEED-3, `InternalWaveSpeed.SpeedFix.symbol`, with `OneSpeedProduct` and `external_block_gives_clock`; `Ownership.product_mode_clock`; and their use in `MinimumScale.InsideSource`. Their dispersion Ω² = C²k² + w² has no cross term; with a cross block the symbol gains 2ĝ^{μa}k_μl_a and its external part is g_hor⁻¹.
In the gemini root, the block matrices found (`General/Beyond.lean`) join time and place inside M3,1, not internal directions. Correction C36.

**V19. Section 7's finding.** AGREE, with its premises as stated (REV, QUAD), and with REV corrected by C1. It says nothing about whether two internal spaces pair to zero.

**V20. The scratch Lean.** AGREE: thirteen checks compile as described. One docstring (`cross_changes_full_clock`: "So `one_clock`, stated on the external block, does not carry over to the full clock in the wider class without a hypothesis on the cross block") reads more into the statement than it proves (V17). The scratch file is not edited here; the derivation's row is corrected by C35.

---

## 4. Objections, each with the place that answers it

The derivation's list (section 18), audited:
1. "Too general to say anything": answered (section 4; OV-1 to OV-5).
2. "Must be Kaluza-Klein with one speed": answered (section 10 F6b; DERIVE-ISPEED section 11).
3. "Orthogonal: block-diagonal": answered (ORTH verdict 1; msg_1446 (3)).
4. Answered, but the objection's own words carry the straw figure: corrected by C31.
5. "Cross terms are the electric interaction": answered (LF-4 (iv); OV-6). OV-6's half is read with C19.
6. to 11.: answered at the places named. Objection 10 is answered more strongly after C17.

Added (unfounded objections, with the place in the corrected document that answers each):
12. *"With a cross block the clocks of co-located stores differ, so `one_clock` and everything on it fail."* OV-4 (c) as corrected: a store of zero internal momentum reads g_hor exactly (`zero_momentum_full_clock`); `pathRateH_ofBlocks` makes every `Blocks` result the zero-cross instance; the re-proofs of section 13 go through on `pathRateH`.
13. *"The odd part needs a tilt between two internal spaces."* OV-3 (4), kind (β): it can join M3,1 and K_Q directly (F6b). And ĝ^{ab} is made by cross blocks with M3,1 too (K3), so a term in ĝ^{ab} does not by itself show a tilt between two internal spaces.
14. *"A cross block's energy is quadratic in the charge, so the force goes as the square."* OV-5 (3): the part odd in the charge moment is linear in it; the even parts are the same for a charge and its reverse and carry no sign (OV-3).
15. *"Maxwell's density is the established placement; leaving the placement open is a gap."* OV-5 (6): A3.1 and A3.2 do not fix it; the burden is on general relativity's premise (physics instruction 8); the deciding observation is named (section 12, as corrected).

---

## 5. Corrections (numbered; each old text occurs exactly once in `derive\DERIVE-OVERLAP.md`, checked by `CHECK-DERIVE-OVERLAP_work\verify_corrections.py`)

**C1** · premise table, REV · why: section 2, findings 1 and 2.
~~~old
keeps the others' waves and the receiver's share on M3,1, is an isometry of each comparison form it acts on, and is symplectic for the motion
~~~
~~~new
acts only on the receiver's state on the space that holds its charge (K_Q on file; LF-6 item 3), keeps the others' waves and the receiver's share on M3,1, is an isometry of that space's own inner product (its diagonal block), and is symplectic for the motion; it keeps a comparison form whose cross block X joins that space to another exactly when X∘ℛ = X (CHECK-DERIVE-OVERLAP K2, compiled `reversal_isometry_iff`), so it is not assumed to keep any form with a cross block
~~~

**C2** · section 10, F3 row, parity cell · why: the statement for its whole class, with its premise named.
~~~old
on every other space: kept by ℛ (ℛ acts on K_Q alone)
~~~
~~~new
on every space on which ℛ acts as the identity (on REV, every space but K_Q): kept by ℛ
~~~

**C3** · premise table, after CIRC · why: premises used and not listed.
~~~old
| CIRC | the charges' modal states are circular | UNTRACED | F3 on K_Q (LF-4 (iv)) |
~~~
~~~new
| CIRC | the charges' modal states are circular | UNTRACED | F3 on K_Q (LF-4 (iv)) |
| PAIR-ACTION | the internal pairing that the share's normalization reads on K_Q is the action (energy over ω per mode) | UNTRACED (DERIVE-LOCAL-FACTOR's premise table) | F3 on K_Q (LF-5 (2)) |
| ONE-RATE | every make's rest amount, read in the own units, is the same at every place (GR3) | UNTRACED, a premise under examination (DERIVE-LOCAL-FACTOR; GR3 IMPORT, comparison side) | OV-5 (6) (LF-3 (ii)'s instance); section 12 |
| EQP4 | K_E's interaction U = B sin(ηz) = J_QΩ_E, with B = g q_Q q_s λ C | UNTRACED, selected (`space-charge-coupling`) | OV-6; F6a's instance on file |
| ONE-MODE, PHASE-UNIFORM, OPT-JOINT | M-1's premises; what the whole-turn test is applied to where two waves overlap | UNTRACED; OPT-JOINT not on file (DERIVE-LOCAL-FACTOR) | F3's part through Granularity's filter (LF-6; section 10) |
~~~

**C4** · premise table, kernel positivity · why: no label of the six kinds; the Lean holds it as a hypothesis.
~~~old
as Document 6 3.1 (vii) states the kernel ("runs continuously from infinity at x to zero at infinite distance"); a Lean form not searched in this run
~~~
~~~new
mathematics that the Lean library does not have (Littman, Stampacchia and Weinberger 1963; Grüter and Widman 1982: the kernel of a uniformly elliptic operator is positive and symmetric); in Lean, D0-K (`General/Clock.lean`, gemini root) holds the kernel's existence, symmetry and representation as its HYPOTHESIS `hrep`; Document 6 3.1 (vii) describes it ("runs continuously from infinity at x to zero at infinite distance")
~~~

**C5** · premise table, EXT-CLOCK-X · why: V5, STRENGTHENED.
~~~old
| which block of a metric with a cross block the observers' clocks and rulers read: the external block g_E or the horizontal metric g_hor | NOT NAMED (a premise of the wider class, named here, not chosen) |
~~~
~~~new
| which block of a metric with a cross block a store's clock reads | DERIVED as mathematics for two internal states (CHECK-DERIVE-OVERLAP K3, K4; compiled `zero_momentum_full_clock`, `inverse_external_block`): at zero internal momentum along the joined directions, w = −g_I⁻¹Xᵀv, the full clock square is the horizontal one, and the jet energy of a wave with zero internal momenta has the external block g_hor⁻¹; at zero internal velocity the clock reads g_E; with internal momenta k the jet energy adds 2ĝ^{μa}k_a j_μ. NOT YET UNDERSTOOD: which internal state the observers' clocks have |
~~~

**C6** · OV-4, consequence (c) · why: V5.
~~~old
(c) Which block the observers' clocks and rulers read (EXT-CLOCK-X) is a premise of the wider class: named here, not chosen.
~~~
~~~new
(c) Which block a store's clock reads (EXT-CLOCK-X) follows from its internal state: at zero internal momentum along the joined directions (w = −g_I⁻¹Xᵀv) the full clock square vᵀg_E v + 2vᵀXw + wᵀg_I w is vᵀg_hor v, and the inverse metric's external block, which a wave of zero internal momenta reads in its jet energy, is g_hor⁻¹; at zero internal velocity the clock reads g_E (CHECK-DERIVE-OVERLAP K3, K4; compiled `zero_momentum_full_clock`, `inverse_external_block`). Which internal state the observers' clocks have is what is not yet understood.
~~~

**C7** · section 11, not yet understood, item 4 · why: V5.
~~~old
4. EXT-CLOCK-X: which block of a metric with a cross block the observers' clocks and rulers read (OV-4 (c)).
~~~
~~~new
4. EXT-CLOCK-X, narrowed: which internal state the observers' clocks have along the joined directions (zero internal momentum reads g_hor, zero internal velocity g_E; OV-4 (c)).
~~~

**C8** · OV-1 (2), F1's sentence · why: V2; K6.
~~~old
what does not add is the rods (Document 6 3.1 (vii)).
~~~
~~~new
what does not add is the rods (Document 6 3.1 (vii)); and the once-added pair amounts, entries of law (T) in their own right (OV-5 (6)), make deficits that every whole reads, so whole C's reading holds −𝒪_F1(e_C, u_{σ_AB}), a term of degree one in each of A, B and C (CHECK-DERIVE-OVERLAP K6).
~~~

**C9** · OV-5 (1) · why: V9; K6. Two places.
~~~old
j over every whole, A's own entry included (script S14).
~~~
~~~new
j over every entry of law (T)'s amount: every whole's, A's own included, and every once-added pair amount at its placement σ (item 6), whose deficit u_σ A's reading also holds, −𝒪_F1(e_A, u_σ) (script S14; CHECK-DERIVE-OVERLAP K6: without the pair entries the identity misses a term that is not zero).
~~~
~~~old
is exactly −𝒪_F1(e_A, u_B)**: a linear function of the overlap.
~~~
~~~new
is exactly −𝒪_F1(e_A, u_B)**, u_B the deficit of B's own entry: a linear function of the overlap; the pair amount's own deficit adds −𝒪_F1(e_A, u_{σ_AB}), which depends on its placement.
~~~

**C10** · OV-5 (3), its heading · why: V11 (iii).
~~~old
3. **A cross block's energy: linear in the receiver's charge moment, at the receiver's own places.**
~~~
~~~new
3. **The part of a receiver's energy that a cross block makes odd in its charge moment: linear in that moment, at the receiver's own places.** (The cross block also changes the parts even in the moments: the internal block of the inverse metric becomes g_I⁻¹ + g_I⁻¹Xᵀg_hor⁻¹Xg_I⁻¹, which enters quadratically in the moments, and the external block becomes g_hor⁻¹; CHECK-DERIVE-OVERLAP K3, compiled `inverse_internal_block`, `inverse_external_block`.)
~~~

**C11** · OV-5 (3), the receiver standing still · why: V11 (i), (ii); K3, K5.
~~~old
the odd density is −2k_aωĝ^{0a}φ² (script S13): proportional to the receiver's charge moment, to the time–internal part of the metric, and to the receiver's own density.
~~~
~~~new
the odd density is 2k_aφ²(−ωĝ^{0a} + Σ_{b≠a}ĝ^{ab}k_b) (script S13 holds its first term, the whole of it where the receiver has no other internal momentum; CHECK-DERIVE-OVERLAP K5): proportional to the receiver's charge moment and to its own density, with coefficients from the inverse metric, ĝ^{μa} = −(g_hor⁻¹Xg_I⁻¹)^{μa} (compiled `inverse_cross_block`), not all zero exactly when X is not zero.
~~~

**C12** · OV-5 (3), the pairing and the parallel · why: V11 (i). Two places.
~~~old
As a pairing, it is k_a times the F1-type overlap of the receiver's density with the cross block's time part.
~~~
~~~new
As a pairing, it is k_a times the F1-type overlap of the receiver's density with 2(−ωĝ^{0a} + Σ_{b≠a}ĝ^{ab}k_b).
~~~
~~~old
a cross-block route pairs it with the time–internal part, ĝ(∂_t, ∂_a), times the receiver's charge moment. ĝ(∂_t, ∂_a) is the higher-dimensional dot product of the time direction with an internal direction (msg_1445's words), and its being not zero is the tilt between an internal direction and M3,1
~~~
~~~new
a cross-block route pairs it with the time–internal entry of the inverse metric, ĝ^{0a} = ĝ(dt, dθ^a), times the receiver's charge moment. ĝ(dt, dθ^a) is a higher-dimensional dot product (msg_1445's words), of the time covector with an internal one; it and the metric's own ĝ(∂_t, ∂_a) = X_{ta} need not vanish together where g_hor has a time–space entry (CHECK-DERIVE-OVERLAP K3); the entries ĝ^{μa} are not all zero exactly when the cross block X is not zero, the tilt between an internal direction and M3,1
~~~

**C13** · section 1, OV-5 row · why: V11 (iii), V13. Two places.
~~~old
a cross block's energy is linear in the receiver's charge moment and sits at the receiver's own places
~~~
~~~new
the part of a receiver's energy that a cross block makes odd in its charge moment is linear in that moment and sits at the receiver's own places (the cross block also makes parts even in it)
~~~
~~~old
the curvature totals of regions that cut the pair decide it.
~~~
~~~new
the curvature totals of regions that cut the support of the placement decide it (against Maxwell's placement, regions that hold both charges already do).
~~~

**C14** · section 10, F6a row, energy cell · why: V7; K3.
~~~old
2k_a k_b ĝ^{ab}\|ψ\|² (OV-5 (3)); U = J_QΩ_E
~~~
~~~new
2k_a k_b ĝ^{ab}\|ψ\|² (OV-5 (3)), ĝ^{ab} an entry of the inverse metric that cross blocks joining K_a and K_b to M3,1 also make where the metric has no a–b entry (CHECK-DERIVE-OVERLAP K3); U = J_QΩ_E
~~~

**C15** · section 10, msg_1445's sentences · why: V7, V11 (i).
~~~old
ĝ(∂_t, ∂_a) (F6b) and ĝ(∂_a, ∂_b) (F6a) are such dot products
~~~
~~~new
ĝ^{0a} = ĝ(dt, dθ^a) (F6b) and ĝ^{ab} = ĝ(dθ^a, dθ^b) (F6a; also made by cross blocks with M3,1, CHECK-DERIVE-OVERLAP K3) are such dot products
~~~

**C16** · section 10, F1 row, verdict · why: V7, nothing derived called missing.
~~~old
waits on the entry's amount and its placement (OV-5 (6))
~~~
~~~new
waits on the entry's amount and, for an entry that is a response, on its placement (OV-5 (6)); for an entry that is a local quadratic energy (LOCAL) the placement is derived, the marginal of its polar density (OV-5 (4))
~~~

**C17** · OV-1 (6) · why: V2, STRENGTHENED; K10.
~~~old
With COL-13 every share reaches every place, so the overlap is positive for every pair:
~~~
~~~new
COL-13 is not needed: u_B > 0 at every place, so every share of positive total, one held at a single place included, gives a positive overlap (CHECK-DERIVE-OVERLAP K10), and the overlap is positive for every pair:
~~~

**C18** · OV-5 (6) · why: V13, V15; K7. Two places.
~~~old
Maxwell's placement (all of it between the charges, IMPORT) and half at each receiver are two instances;
~~~
~~~new
Maxwell's placement (its interaction density ε₀E_A·E_B at every place of space, IMPORT; a τ of unbounded support, CHECK-DERIVE-OVERLAP K7) and half at each receiver are two instances;
~~~
~~~old
The curvature totals of the regions that cut the pair read it (law (T)), so an observation of those totals decides it.
~~~
~~~new
The curvature totals of the regions that cut the support of the placement read it (law (T)); for a placement that reaches beyond the arrangement, as Maxwell's does, these include regions that hold the whole arrangement (K7). An observation of those totals decides it.
~~~

**C19** · OV-6 and section 1's OV-6 row · why: V8, NARROWED to the carrier. Three places.
~~~old
- **Excluded as the force-carrying form, by this observation:** F3's cross terms at fixed profiles, which go as √(J_a J_b) (`scaled_mode`; LF-5 (3)).
~~~
~~~new
- **Excluded by this observation:** every force proportional to F3's cross terms at fixed profiles, since these go as √(J_a J_b) (`scaled_mode`; LF-5 (3)). The premise "proportional" is named: a force odd and of degree two in the cross term c, such as c·|c|, would go as the product of the charges (CHECK-DERIVE-OVERLAP K8, a HYPOTHESIS check). On file F3 reaches an offset only through Granularity's filter (LF-5 (1), LF-6), whose dependence on the charges as an amount is not computed, so DO-11 does not decide that route (as for LF-C1 below).
~~~
~~~old
So E-4 (ii) is decided as the product of the charges (OBSERVED), not √|q_a q_b|.
~~~
~~~new
So E-4 (ii) is decided as the product of the charges (OBSERVED), not √|q_a q_b|: the exponent of the source's charge read from Feldker's ratio is log₂R = 0.97412636619012925579 (0.86665712514786381443 to 1.0784204854242702941 for ±1 µm), and Millikan's exponent of the receiver's charge is 0.99608650875704319561 with standard error 0.0018670896043027990739 (from `reviews\SOURCE-DO11_work\rows.json`, on M-3; 20 significant digits shown; CHECK-DERIVE-OVERLAP K8).
~~~
~~~old
F3's cross terms at fixed profiles (√ of the product) are excluded as the force-carrying form by this observation;
~~~
~~~new
a force proportional to F3's cross terms at fixed profiles (√ of the product) is excluded by this observation (their route through Granularity's filter is not decided);
~~~

**C20** · section 10, F3 row, DO-11 cell · why: V8.
~~~old
√ of the product at fixed profiles: **excluded** as the force-carrying form (OV-6)
~~~
~~~new
√ of the product at fixed profiles: a force proportional to it **excluded** (OV-6); its route through Granularity's filter not decided
~~~

**C21** · section 11 · why: V8.
~~~old
Excluded by observation, not by mathematics: F3 at fixed profiles as the force-carrying form (OV-6).
~~~
~~~new
Excluded by observation, not by mathematics: a force proportional to F3's cross terms at fixed profiles (OV-6).
~~~

**C22** · section 12, the observations · why: V8.
~~~old
it excludes F3 at fixed profiles as the force carrier and keeps the forms linear in the charges.
~~~
~~~new
it excludes a force proportional to F3's cross terms at fixed profiles and keeps the forms linear in the charges.
~~~

**C23** · section 16, for the author (4) · why: V8.
~~~old
(4) DO-11 (ratio 2) excludes the cross terms of amplitudes at fixed profiles as the carrier of the force.
~~~
~~~new
(4) DO-11 (ratio 2) excludes a force proportional to the cross terms of amplitudes at fixed profiles; it does not decide their route through Granularity's filter.
~~~

**C24** · section 12, general relativity's premise · why: V14, the premise as general relativity holds it.
~~~old
The electric energy is spread through the space between the charges, with energy per unit volume ε₀|E|²/2 at each place (E Maxwell's electric vector), and its stress-energy tensor stands beside matter's as a source of curvature in Einstein's equations, G_μν = (8πG/C⁴)(T_μν of matter + T_μν of Maxwell).
~~~
~~~new
The electric energy is spread through all of space, with energy per unit volume ε₀|E|²/2 at each place (E Maxwell's electric vector; for two charges its interaction part is ε₀E_A·E_B, signed), and its stress-energy tensor stands beside matter's as a source of curvature in Einstein's equations, G_μν = (8πG/C⁴)(T_μν of matter + T_μν of Maxwell). For an arrangement that does not change in time these equations give, with the clock rate f, Δ_h f = (4πG/C⁴)·f·(ε + Σ_i p_i), ε the energy density and p_i the principal stresses (Tolman's form): the clock-rate total of every region is the integral of f·(ε + Σ_i p_i), which for Maxwell's E is ε₀|E|², twice its energy density, with whatever holds the charges apart entering with its own stresses.
~~~

**C25** · section 12, bridge (1) · why: V15, DOES NOT AGREE.
~~~old
(1) The curvature total of every region that holds both charges holds their potential energy once (OV-5 (5), with A3.1), and Maxwell's placement integrated over such a region holds the same total. This is a comparison, not a result.
~~~
~~~new
(1) The curvature total of every region that holds the whole support of the placement holds the pair's potential energy once (OV-5 (5), with A3.1). Maxwell's placement has no bounded support: for two point charges at separation d it puts none of their interaction energy inside any ball about either charge of radius less than d, U(1 − d/R) inside such a ball of radius R > d (a region that holds both charges), net zero in the slab between the planes through the two charges, and U/2 beyond each (CHECK-DERIVE-OVERLAP K7); it holds U once only over all of space. This is a comparison, not a result.
~~~

**C26** · section 12, "The place" · why: V14, V15. Three places.
~~~old
The premise that the source of curvature must be given at every event (Maxwell's stress-energy at every place between the charges) is not needed for any region that holds both charges: law (T) through totals reads only 𝓜_inside(V) (Document 6, Q5).
~~~
~~~new
The premise that the source of curvature is given at every event by Maxwell's stress-energy (in Tolman's form for the clock-rate totals) is not needed by A3.1 and A3.2: law (T) through totals reads only 𝓜_inside(V) (Document 6, Q5), and A3.1 fixes 𝓜_inside(V) for every region that holds the whole support of the placement, not the placement inside it.
~~~
~~~old
For the regions that cut a pair, the placement is OV-5 (6)'s σ, and Maxwell's (all between the charges) is one instance among those A3.1 allows.
~~~
~~~new
For the regions that cut the support of the placement, the placement is OV-5 (6)'s σ, and Maxwell's (ε₀E_A·E_B at every place, CHECK-DERIVE-OVERLAP K7) is one instance among those A3.1 allows.
~~~
~~~old
The burden is on the premise that the place between the charges is the one.
~~~
~~~new
The burden is on the premise that Maxwell's placement, read for the clock-rate totals in Tolman's form, is the one.
~~~

**C27** · section 12, the deciding observations · why: V16.
~~~old
The curvature totals of regions that cut a charged pair, read from the holding accelerations of observers on platforms around each region and set against the amounts inside, for an arrangement whose binding is a large share of its amount (Document 6's observation): these decide the placement.
~~~
~~~new
The curvature totals of regions that cut the support of the placement, read from the holding accelerations of observers on platforms on each region's boundary and set against the amounts inside (two placements σ, σ′ differ in the boundary integral of f·h^{ij}a_j√det h, a the holding acceleration, by 4πG∫_V(σ − σ′) in law (T)'s units): these decide the placement; against Maxwell's placement a region that holds both charges already decides (CHECK-DERIVE-OVERLAP K7). No arrangement is named, and none on file has an electric binding that is a large share of its amount, so the size of the difference against what instruments read is not computed: the decider is defined, not yet shown performable.
~~~

**C28** · section 11, not yet understood, item 3 · why: V13.
~~~old
3. The placement of a response route's once-added amount across regions that cut the pair (d1, OV-5 (6)): decided by the curvature totals of such regions, not on file.
~~~
~~~new
3. The placement of a response route's once-added amount across regions that cut its support (d1, OV-5 (6)): decided by the curvature totals of such regions (for a placement that reaches beyond the arrangement, regions that hold the whole arrangement among them), not on file.
~~~

**C29** · section 16, for the author (3) · why: V13.
~~~old
for the other routes it is read by the curvature of regions that cut the pair.
~~~
~~~new
for the other routes it is read by the curvature of regions that cut its support (against Maxwell's placement, a region that holds both charges already reads it).
~~~

**C30** · law list, Maxwell's row · why: V14, V15.
~~~old
| Maxwell's placement of the electric energy (ε₀\|E\|²/2 between the charges) and its stress-energy as a source of curvature |
~~~
~~~new
| Maxwell's placement of the electric energy (ε₀\|E\|²/2 at every place) and its stress-energy as a source of curvature, read for the clock-rate totals of a region that does not change in time in Tolman's form (f times the energy density plus the principal stresses: ε₀\|E\|² for Maxwell's E) |
~~~

**C31** · section 18, objection 4 · why: the objection's words carry the straw figure.
~~~old
4. *"The electric energy sits in the space between the charges, so its placement is known."* OV-5 (6): A3.1, A3.2 and the totals of whole regions do not fix it; Maxwell's placement is one instance; Document 6 Q5; section 12.
~~~
~~~new
4. *"The electric energy sits where Maxwell's ε₀|E|²/2 puts it, so its placement is known."* OV-5 (6): A3.1, A3.2 and the totals of whole regions do not fix it; Maxwell's placement is one instance, and it is not "between the charges": for two point charges it nets zero between the planes through them (CHECK-DERIVE-OVERLAP K7); Document 6 Q5; section 12.
~~~

**C32** · section 13, the audit's OV-0 row · why: V17 (G7).
~~~old
| **WRITE** (a definition) | R012, R004 and R011 need it; GEO-X-17 is MISSING; GEO-X-10's type is prose with neither cross blocks nor a law of change |
~~~
~~~new
| **WRITE with the first Lean statement stated on it** (a definition) | R012, R004 and R011 need it as the library's definition (GEO-X-17 is MISSING; GEO-X-10's type is prose with neither cross blocks nor a law of change); every Lean statement of this file is ONE-LINE or ALREADY and none uses it, so by G7 its Lean form goes with the first frozen statement on it (c2 `overlap_factorizes` restated as its FACTOR instance, or F-6's call chain) |
~~~

**C33** · card OV-DEF · why: V1.
~~~old
`form : ∀ y, LinearMap.BilinForm ℝ (W y)` (cross blocks allowed); `vol : Measure D`.
~~~
~~~new
`form : ∀ y, LinearMap.BilinForm ℝ (W y)` (cross blocks allowed); `form_symm : ∀ y, (form y).IsSymm` ((D4)'s symmetry, which OV-1 (4) uses; the scratch structure lacks it); `vol : Measure D`. (D3)'s comparison enters only through `form`'s dependence on the point; its units are not carried.
~~~

**C34** · section 13, rows OV-1 (4) and (6) · why: V17. Two places.
~~~old
| OV-1 (4) F1's symmetry | ONE-LINE | the kernel's symmetry (Document 6, law4 (b)) |
~~~
~~~new
| OV-1 (4) F1's symmetry | ONE-LINE on a hypothesis | the kernel's symmetry (Document 6, law4 (b)), held in Lean only as the HYPOTHESIS `hrep` of D0-K (`General/Clock.lean`, gemini root) |
~~~
~~~old
| OV-1 (6) F1's overlap positive | ONE-LINE | `integral_pos` on the kernel's positivity |
~~~
~~~new
| OV-1 (6) F1's overlap positive | ONE-LINE on a hypothesis | `integral_pos` on the kernel's positivity, mathematics the Lean library does not have (Grüter and Widman 1982), of the same kind as `hrep` |
~~~

**C35** · section 13, the `one_clock` row · why: V17, V20.
~~~old
| `one_clock` does not carry to the full clock with a cross block | ONE-LINE | check `cross_changes_full_clock` (a general counterexample: every cross block, every tangent it does not annihilate) |
~~~
~~~new
| The cross block enters the full clock (for every cross block and every tangent it does not annihilate, some internal velocity changes the full clock from the zero-cross one); at zero internal momentum the full clock is the horizontal clock, so `one_clock` carries, on `pathRateH`, to stores of zero internal momentum | ONE-LINE | checks `cross_changes_full_clock`; `zero_momentum_full_clock` (CHECK-DERIVE-OVERLAP's scratch) |
~~~

**C36** · section 13, the list to re-prove · why: V18.
~~~old
- Users that call `one_clock` (re-point once it is re-proved): `ParticlePatterns.AntiParityDecide.pair_projected_clock`, `ParticlePatterns.Handedness.projected_event_clock`.
~~~
~~~new
- Users that call `one_clock` (re-point once it is re-proved): `ParticlePatterns.AntiParityDecide.pair_projected_clock`, `ParticlePatterns.Handedness.projected_event_clock`.
- Also stated on `Blocks` (restate): `CollapseFromObservation.OwnershipTargets.physical_clock_goal`.
- On a product dispersion with no cross term, on the same footing as PROJ-1's base-only clock: `InternalWaveSpeed.SpeedFix.symbol` with `OneSpeedProduct` and `external_block_gives_clock`; `Ownership.product_mode_clock`; their use in `MinimumScale.InsideSource`. With a cross block the symbol gains 2ĝ^{μa}k_μl_a and its external part is g_hor⁻¹ (CHECK-DERIVE-OVERLAP, `inverse_external_block`, `inverse_cross_block`).
~~~

**C37** · section 3, the unreviewed laws and imports · why: section 2, findings 3 and 4.
~~~old
**Unreviewed laws and imports the results rest on:** H-P (through law (T)); REV, QUAD, LOCAL, CIRC, FACTOR, OPT-PLACE and the odds' form (UNTRACED); LIN-SYM where named; F-3 (IMPORT) and M-3 (UNTRACED) under DO-11.
~~~
~~~new
**Unreviewed laws and imports the results rest on:** H-P (through law (T)); REV, QUAD, LOCAL, CIRC, PAIR-ACTION, FACTOR, OPT-PLACE, EQP4, ONE-RATE and the odds' form (UNTRACED); LIN-SYM where named; the kernel's symmetry and positivity (mathematics the Lean library does not have, held as a hypothesis); F-3 (IMPORT) and M-3 (UNTRACED) under DO-11.
~~~

**C38** · section 18, after objection 11 · why: the standing addition (every reviewer gets the list).
~~~old
11. *"Curvature now lives on the internal spaces."*
~~~
~~~new
12. *"With a cross block the clocks of co-located stores differ, so `one_clock` and everything on it fail."* OV-4 (c): a store of zero internal momentum reads g_hor exactly (`zero_momentum_full_clock`); `pathRateH_ofBlocks` makes every `Blocks` result the zero-cross instance; section 13's re-proofs go through on `pathRateH`.
13. *"The odd part needs a tilt between two internal spaces."* OV-3 (4), kind (β), joins M3,1 and K_Q directly (F6b); ĝ^{ab} is made by cross blocks with M3,1 too (OV-5 (3)), so a term in ĝ^{ab} does not by itself show a tilt between two internal spaces.
14. *"A cross block's energy is quadratic in the charge, so the force goes as the square."* OV-5 (3): the part odd in the charge moment is linear in it; the even parts are the same for a charge and its reverse and carry no sign (OV-3).
15. *"Maxwell's density is the established placement; leaving the placement open is a gap."* OV-5 (6): A3.1 and A3.2 do not fix it; the burden is on general relativity's premise (section 12); the deciding observation is named there.
11. *"Curvature now lives on the internal spaces."*
~~~
(C38 inserts the four new objections before objection 11's text so that the old text is found once; the controller may renumber 11 to 15 in order.)

---

## 6. Strengthened, narrowed (physics instruction 9)

- **Strengthened:** EXT-CLOCK-X is no longer only a premise: at zero internal momentum the clock is the horizontal one, at zero internal velocity the external one (V5; compiled). OV-1 (6) needs no COL-13 (V2). The decider of the placement widens: against Maxwell's placement a region that holds both charges decides (V13, V16).
- **Narrowed, with the reason:** OV-6's exclusion of F3 "as the force-carrying form" becomes the exclusion of every force proportional to F3's cross terms at fixed profiles (C19 to C23). The derivation's sentence was stronger than its carrier: no derivation on file makes the force proportional to the cross term, and the one route on file by which F3 reaches an offset (Granularity's filter) is one the derivation itself says DO-11 does not decide. The premise of general relativity that the wider wording assumed: none; the narrowing is the mathematics' (a force c·|c| gives the product).
- **Does not agree:** section 12's bridge (1) (V15), replaced by C25. Its replacement puts the burden more clearly on general relativity's premise, not less.
- Nothing else is weakened. No correction adds a caveat to a derived result.

## 7. Not yet understood (exact statements, nothing offered to close them)

1. Which internal state the observers' clocks have along the joined directions (zero internal momentum, zero internal velocity, or another), so which block they read where a cross block is not zero.
2. Whether the observers' clocks carry an internal momentum along a joined direction (a charged clock reads 2ĝ^{μa}k_a j_μ beside g_hor).
3. The derivation's items 1, 2, 3 (widened by C28), 5 and 6 stand as written.

## 8. For the author (told, nothing asked)

- The parity theorem holds in full: for every quadratic reading, every space and every number of particles, the only part that changes sign with a particle's charge is a pairing between the part of the state the reversal reverses and the part it keeps (both directions, compiled).
- Maxwell's own placement of the electric energy of two charges is not "between the charges": it nets zero between the planes through them and holds half beyond each. And general relativity's clock-rate source is Tolman's density, which for the electric vector is twice the energy density. Both are comparison-side facts (IMPORT); they move physics instruction 8's burden onto the premise as general relativity actually holds it.
- DO-11 excludes a force proportional to the cross terms at fixed profiles, not F3's route through Granularity's filter.

## 9. Gate and words

**Proof gate:** this check proves nothing new for the documents. Its Lean and scripts are checks of the derivation's general statements, each over its whole class (every finite index of directions, every cross block, every N tried). The two-charge members of K7 are the TOY CALCULATION kind: they illustrate the general description of Maxwell's placement (its density at every place) and carry nothing; they are listed here for the author. G8: N = 0, S = 0, W = 0, T = 1 (K7, a toy calculation, not load bearing). The surface-integral statement behind it holds for every charge A whose E is normal and of one size on spheres about its centre, and every other charge outside the sphere.

**Words:** `GR-Dec 3\project\tools\check_words.py` run on this report (result in `CHECK-DERIVE-OVERLAP_work\check_words_output.txt`).

**Tokens:** about 230,000 used by this run (the session's estimate; the harness's number is the one to keep).
