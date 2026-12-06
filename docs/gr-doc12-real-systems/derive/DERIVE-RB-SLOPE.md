**State: CHECKED AND FIXED, one round.** The independent check `reviews\CHECK-DERIVE-RB-SLOPE.md` (14 statements: 9 AGREE, 5 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 14 corrections, none of which weakens a result) and its corrections applied in the checker's words by FIX-DERIVE-RB-SLOPE, Sunday 6 December 2026, from 04:31 PST (by `date`), each with a note headed **[Fix N]** at its place; section 14 lists them with their places. The checker's Lean members are carried into the scratch, and the fixed scratch compiles with the three standard axioms only (section 8). Backups: `DERIVE-RB-SLOPE.md.before_fix` (sha256 0c0fd41126f6a1e004e81cb59f2524ab0beb1cb4ebba5ab59456824e1ed7cb74) and `RbSlope.lean.before_fix` (sha256 b3dd3736fa76d1774fae41926e7b25d7b86e419dc0bd390fefdd290ce2078f96), beside each. NEXT: FREEZE of card c7 (T3), then the Part I Lean writer (T4); the Exports text (section 6) and REV-16's line (section 1) are for the controlling session. **As first written** (DERIVE-RB-SLOPE, item a3 of `gr-doc12-real-systems`; Sunday 6 December 2026, read from 03:25 PST, written from 03:59 PST by `date`): UNCHECKED (no independent check yet; G10). THEORY_COMMON read; GR_PROMPT.md read (whole). Done: the general statements G-RB1 to G-RB4 (section 3), the answer for every slope (section 4), every number at full precision with the thresholds recomputed (section 5), the outcome for the seven sentences of N5 (section 6), physics item 8 (section 7), card c7 compiled and proved in scratch Lean with the three standard axioms only (section 8). Nothing published changed; no `lake build`; no git command; no web request.

# R-b for every slope: Mercury's orbit alone carries the miss wherever the class condition of R-b fails, and above the class there is no rulers (DERIVE-RB-SLOPE)

Brief: the project manager's message of 6 December 2026, 03:27 PST (item a3 of `docs\gr-doc12-real-systems\SPEC.md`, line 143), on template T1 of `specs\THEORY_STEP_BRIEFS.md` with the model `GR\specs\DERIVE-RALL_MESSAGE.md`. Read: `PHYSICS_RULES.md` (items 7 to 14), `PROOF_GATE.md`, `GR_PROMPT.md` (all three whole); `specs\THEORY_COMMON.md` (whole); T1 and the standing addition of `THEORY_STEP_BRIEFS.md`; the standing addition of `specs\SERIES_WAVE_1_MESSAGES.md`; `GR\project\WORDS.md`; the SPEC (whole, 295 lines); the derivation `GR\doc9\derive\RULERS_ALL.md` (whole); `GR\reviews\CHECK-RALL.md` (sections 2 to 4); `GR\reviews\REV-16.md` (its lines on the thresholds and on P12); the published page of Document 12 (site clone HEAD 5f7e2ce, sha256 e71707d0…4885: its lines 329, 357 to 363, 374, 578, 654, 796 to 812, 882, 1132, 1174 to 1181, 1216, 1303); the published Lean at tag `gr-site-v2.24.0` (identical, file by file, to `LEAN\gemini\Proofs\`): `Proofs/General/RulersAll.lean` (its definitions, `orbit_turn_remainder_bound`, `orbitE_divided_difference_bounds`, `rmA_dd2_E0`, `rmB_*`), `Proofs/Instances/RealSystems.lean` (lines 225 to 660 and 1100 to 1523). About 0.5 MB read. Paths: GR = `GR\`; TR = GR`theory_repo\`. Paper 1 is not used.

---

## 0. The answer in a few sentences

1. **The class edges, exactly** (G-RB1, general in every slope γ, every bound K and every place u). For a rulers Y = 1 − γ·u + u²·k(u) with |k(u)| ≤ K at a place u: Y(u) > 0 forces γ < γ_e := (1 + K·u²)/u, and Y(u) > u forces γ < γ_c := (1 − u + K·u²)/u. The published R-b statement holds every slope with |γ| < γ_b := (1 − u − K·u²)/u. So with |k| ≤ K from infinite distance to the rays' bound u_* (R-b's domain), the slopes not yet carried are the band **γ_b ≤ γ < γ_e** (and γ ≤ −γ_b); from γ_e on **there is no rulers of the class at all**: every such Y is zero or negative at u_*. **[Fix 9]** The empty part starts at γ_e itself: there too Y(u_*) ≤ 0, so the earlier wording, which left γ_e out, said less than the mathematics (CHECK-DERIVE-RB-SLOPE, correction 9; Lean member `CheckRbSlope.none_from_ge_member`, section 8). Below γ_e the class is not empty: `CheckRbSlope.band_bc_member`, `CheckRbSlope.band_ce_member` (section 8).
2. **In the band, Mercury's orbit alone carries the miss** (G-RB2, G-RB3, general; the instance in section 4). The family member's turn per revolution is at least 2π(1/√((1 − γu_a)(1 − γu_p)) − 1) ≥ π·γ·(u_a + u_p) for every slope γ ≥ 0, an inequality that holds, not a truncated series; with R2 (iii), every rulers of the bound turns by at least that less R_M. At 1.6 R_S, for every K up to the largest stored threshold 225186.791093158 and every slope of the band (753780.3120033375386706 to 753781.9094888370065333), Mercury's miss is **at least 7 199 528 097 standard uncertainties of its 0.0015″** (interval arithmetic, outward rounding); with every datum anywhere in its printed uncertainty or half-unit and the rays' bound read anywhere from 1.55 to 1.65 R_S, at least 6 973 098 067; with the photosphere in place of 1.6 R_S, at least 4 499 689 547. No reading of Cassini is used.
3. **Slopes at or above 1/u_p** (1/u_p = 31152802.9704363076174927817117): in R-b's domain they lie far above γ_e, so they hold no rulers. In R-a's domain (|k| ≤ K across Mercury's orbit only), no rulers of the bound is positive at the perihelion from (1 + K·u_p²)/u_p up, and R1 (Cassini read as the light time's coefficient, published Lean) carries every slope below that, by at least 3.2773 × 10¹⁰ standard uncertainties from 753780.3 up. **[Fix 12]** A lower bound, shown cut and never rounded upward: at 753780.3 exactly it is 753779299979/23 = 32773013042.5652173913043478…, at γ_b(225186.791093158) 32773013564.449458203070949601060816431499… (exact rationals, cut; CHECK-DERIVE-RB-SLOPE `ck1_edges_output.txt` prints both rounded, 32773013042.56521739130435 at the 25th significant digit and 32773013564.4494582030709496010608164315 at the 40th). Mercury alone also carries R-a's domain from 753780 to 15 669 674 (interval arithmetic); from there to (1 − K·u_p²)/u_p Mercury alone is not computed, and no sentence needs it.
4. **So R2 carries every slope of R-b's class that the published statement leaves, and R1 every slope under R-a.** The six sentences of N5 that state the miss stand as written and gain a carrier: card c7 (section 8), proved in scratch Lean with `propext`, `Classical.choice` and `Quot.sound` only, its part 1 with no NUMERICAL hypothesis. **The seventh sentence, Exports (HTML line 363), does not stand as written:** it states the three general statements G12.1 to G12.3 without their own conditions, and no carrier can hold G12.2 without its condition 1 − (1 + γ_P)·u_* − K·u_*² > 0 (the general counterexample G-RB4). It must state those conditions. Told in so many words in section 6. **[Fix 1]** G-RB4 shows that one of G12.2's two conditions cannot be dropped, 1 − (1 + γ_P)·u_* − K·u_*² > 0; it shows nothing about the other, 1 + γ_P > K·u_*. Exports still states both, because the carrier states both (correction 2, section 6).
5. **The thresholds (SPEC a12), one value each** (section 5.4), recomputed at 90 digits from a reduction to one equation in K: R-a 3591 σ: 227.7792068068486882061081954559547913453; R-b at 1.6 R_S, 3591 σ: 20.4746597617854434317057034155083971856; 5 σ: 225186.7910931579596335154177606632900434. REV-16's stored digits agree with every full value at every digit they print; rall4's part at the 10th significant digit, CHECK-RALL's at the 13th or 14th. Every displayed K lies below every one of them.
6. **Physics item 8.** The premise is general relativity's one amount, fixed at infinite distance and the same for every observer (GR_PROMPT section 1), held in every observer's law: the merge's printed form (b). Held with the clock step and the free paths, with Mercury a probe about the Sun alone, round and still (P7, P13), the source's other rows kept (P14), and every rulers whose second coefficient stays within the limits of 3.5 (iv′), it is now excluded **for every slope**: the steep slopes, the only slopes on which the published statement was silent, are excluded by Mercury's orbit alone, which would turn by more than 1.0799 × 10⁷″ per century at the nominal data (more than 1.0459 × 10⁷″ with every datum in its box) against the source's 42.9799″ (and against the 575.3100″ of every row of its table together); the other slopes as published, Cassini read at its rays (R-b) or as the light time's coefficient (R-a). **[Fix 8]** The sentence now names the conditions under which the exclusion holds, as the page's 3.5 (v) does; the result is unchanged. **[Fix 7, carried]** The 575.3100 ± 0.0015″ total (Park et al. 2017, Table 3; its ± the root-sum-square of the table's rows) is a quantity of the source's ephemeris: IMPORT (V11). What rests on it: only the comparison with the total (section 4.5), which shows that the exclusion does not rest on Table 3's decomposition into rows or on the GE row's β and γ. The miss against the GE row rests on that row and on the table's root-sum-square 0.0015″ (P14), not on the total's value.

---

## 1. The question, and what the published carrier holds

**The question** (SPEC, item a3, line 143, quoted): "R-b for every slope (O3): for slopes at or above 753780.3 at these K, the class condition Y > u fails at 1.6 R_S, so no ray of such a rulers has its closest approach there and R3 says nothing; derive whether Mercury's orbit alone (R2, whose rulers stay positive across the orbit for every slope below 1/u_p, u_p = 3.209984029202732749 × 10⁻⁸) or R-a's coefficient (R1) carries the miss for those slopes. If it does, the seven sentences of N5 stand as written and gain a carrier (with c7); if not, each states the class, told in so many words. Never narrowed before this is tried."

**What the published carrier holds** (Document 12, 3.5 (iv′), HTML line 803; `mercury_cassini_every_bounded_rulers`, RealSystems.lean:1208):

- R-b (Cassini read at its rays, every ray at 1.6 R_S or more): at least 3591 σ for K ≤ 20.4 and 5 σ for K ≤ 2.25 × 10⁵, "each rulers of the class there: for γ_P > −1, every rulers with 1 − |γ_P|·u_* − K·u_*² > u_* (every γ_P below 753780.3 at these K; seven significant digits shown); for γ_P ≤ −1, every rulers". The Lean's R-b conjunct asks `|g| * rallUs C + K * rallUs C ^ 2 + rallUs C < 1` at every slope, so of the slopes γ ≤ −1 it states those with |γ| below the same number; the page's derivation carries the rest by R3′ (`light_turn_bound_slope_le_minus_one`).
- R-a (Cassini read as the light time's coefficient): the Lean's R-a conjunct has **no** slope condition: for γ ≤ −1 and for γ above the crossing it uses Cassini's miss with γ_P = γ (R1, `light_time_coefficient_every_rulers`), for −1 < γ ≤ g_c Mercury's. So under R-a every slope is already carried in Lean.
- The page's definition of the class (HTML line 1132): "Y = 1 − γ_P·u + u²·k(u), |k| ≤ K, Y > u on the range (7.1)"; 7.1 (line 1176): "|k| ≤ K on (0, u_*], Y three times continuously differentiable (the class of free_path) and Y > u".

So what is owed is R-b's class for γ > −1 above γ_b, and, in Lean, γ ≤ −γ_b.

A correction to a sentence on file: REV-16 (its line 2057) writes "for γ_P ≥ 753780.3 no ray reaches 1.6 R_S". That holds from γ_c on, not from γ_b: in the band γ_b ≤ γ < γ_c rulers of the page's own class (Y > u on (0, u_*]) exist, for example k ≡ K (G-RB1 (iii)), and their rays do reach 1.6 R_S; R3's enclosure only stops applying there (and G-RB4 shows it cannot be replaced by any bound in K alone). The conclusion of this derivation does not depend on which of the two readings of that sentence is taken: Mercury carries the whole band.

**[Fix 3]** The exact text for REV-16, line 2057 (`GR\reviews\REV-16.md`; CHECK-DERIVE-RB-SLOPE, correction 3, section 5.3 there), for the controlling session to apply; this round changes no file but this derivation and its scratch Lean. Old: "and for γ_P ≥ 753780.3 no ray reaches 1.6 R_S." New: "and for γ_P ≥ (1 − u* + K·u*²)/u* (753780.9092410 at K = 2.25 × 10⁵, 753780.6107732 at K = 20.4; seven significant digits shown) no ray of a rulers with |k| ≤ K on (0, u*] reaches 1.6 R_S, while from (1 − u* − K·u*²)/u* (753780.3122511 and 753780.6107190) up to there rulers with Y > u on (0, u*] exist whose rays do (DERIVE-RB-SLOPE, G-RB1)." A slip in that text, for the controlling session: its four edges show 13 significant digits, seven after the decimal point (each the exact edge rounded there, section 4.1's table), so "seven significant digits shown" would read "seven decimals shown".

---

## 2. The premise table and the law list

Every use of conservation names which of A3.1 to A3.4 it is. A3.4 is not used; A3.3 is replaced, on the comparison side, by object (2).

| # | Premise | Label | Used in |
|---|---|---|---|
| P1 | A3.1 and A3.2: the clock step C²·d ln f/dℓ = g (`clockStep_from_conservation`) | DERIVED | the setting (RULERS_ALL 2.1), so f = e^(−Λ), Λ = ∫₀ᵘ dt/Y |
| P2 | A3.1, A3.2: a free body's energy in A's units the same along its path (`free_amount_constant_from_conservation`) | DERIVED | the turn of a bound path (P-paths) |
| P3 | Einstein's one fixed number in the law of every observer on a platform, g·s² = G𝓜 (object (2), in A3.3's place) | IMPORT, comparison side: the premise under test | every statement of sections 3 and 4 |
| P4 | f → 1 at infinite distance (A's units) | DEFINITION | f = e^(−Λ) |
| P5 | The free paths and light's paths are the straightest paths of −C²f²dT² + h (`free_path`, `light_path`), with the hint R | DERIVED with the HINT R (L9) | P-paths |
| P6 | The constant of the turn J (`path_constant_of_symmetry`) | DERIVED | P-paths |
| P7 | A round arrangement every part of which is still, outside its content | HYPOTHESIS of the reading (module text of RulersAll.lean); SPECIFIC in the arrangement, flagged (B-1, SPEC P21) | reading the integrals as the turns and the light time |
| P8 | A rulers is positive: the own step along the force is ds/Y > 0; `free_path`'s class asks h positive definite with three continuous derivatives, so Y has no zero and, tending to 1, stays positive | DEFINITION (of the rulers, RULERS_ALL 2.1) with the class of P5 | G-RB1 (i): the class from γ_e on is empty **[Fix 9, carried]** |
| P9 | The class of R-b: |k| ≤ K on (0, u_*], u_* = G𝓜/(C²·b_min) | HYPOTHESIS of each statement (the class) | sections 3, 4 |
| P10 | b_min = 1.6 R_S, read as the area radius of each ray's closest approach; R_S, which the Cassini source does not print, read as V3's photospheric radius (HYPOTHESIS, as in the docstring of `mercury_cassini_every_bounded_rulers`) **[Fix 13]** | OBSERVED (V12, read twice) with a HYPOTHESIS (the reading; SPEC P22) | the place of the band only; the box of section 4.3 covers 1.55 to 1.65 R_S |
| P11 | R-b's reading of Cassini (SPEC P22) | HYPOTHESIS (IMPORT of the source's analysis) | the published part (|γ| < γ_b) only; **not used in the band** |
| P12 | R-a's reading of Cassini (SPEC P23) | IMPORT, comparison side's parametrization | R-a's sentences only (published) |
| P13 | Mercury a probe about the Sun alone, round and still; the source's a and e read as the area radii of the turning points | HYPOTHESIS (REAL_SYSTEMS P6, P7; SPEC P12 of RULERS_ALL) | u_a, u_p |
| P14 | Mercury's 42.9799″ with 0.0015″ (the GE row of Table 3, with the root-sum-square of its rows) | IMPORT (comparison side), OBSERVED through it | the miss; section 4.5 gives the band's figure also against the total 575.3100″ (IMPORT: a quantity of the source's ephemeris, V11) **[Fix 7, carried]** |
| P15 | The Julian century, 36525 days; the sidereal period 87.969 d | DEFINITION; OBSERVED (V10) | per century |
| P16 | Interval arithmetic with outward rounding (mpmath `iv`, 80 digits) for the band's figures; exact rational arithmetic for the band's edges and for Cassini under R-a | mathematics (computation) | section 4 |
| P17 | ∫₀^π dχ/(α + β·cos χ) = π/√(α² − β²) for α > |β| | mathematics | the closed-form bound of G-RB2 (ii) only; the Lean uses the linear bound, which does not need it |

**The law list.** Law (T) is not used (A3.3 is replaced by object (2)). The hint R (L9, through `free_path`); special relativity at a place (IMPORT, reduced; through G7 and G9); Table 3's decomposition (IMPORT, comparison side); the comparison side's parametrization (β_P, γ_P), only where a sentence reads Cassini. **Unreviewed laws and imports the band result rests on:** the hint R, special relativity at a place, Table 3's GE row (P14), the Sun's G𝓜 through the INPOP21a ephemeris (V4) and Mercury's a and e through JPL's Keplerian elements (V9), read as area radii (P13). **[Fix 7]** The two ephemeris imports were missing from this list; u_a and u_p rest on them. The comparison with the source's total 575.3100 ± 0.0015″ rests on a further IMPORT, the source's ephemeris through that total (V11; section 4.5). The Cassini analysis (P11, P12) is **not** among them. **Laws added by this derivation:** none. Where the derivation stops, the statement not yet computed is named (section 9); nothing is offered to close it.

---

## 3. The general statements

The class of every statement here: every slope γ (of the sign stated), every bound K ≥ 0, every place u > 0, every orbit 0 < u_a < u_p, every measurable second coefficient k of the bound. No number of bodies, no chosen clock, no chosen rulers. The setting is RULERS_ALL 2.1 (P1 to P8); the arrangement is round and still (P7, the published flag B-1). There is no difference between inside and outside L, and no statement singles out a region.

### G-RB1. The edges of the class (mathematics)

For every γ, K ≥ 0, u > 0 and every function Y = 1 − γ·u + u²·k(u) with |k(u)| ≤ K at the place u:

- (i) if Y(u) > 0, then γ·u < 1 + K·u², that is **γ < γ_e(K, u) := (1 + K·u²)/u**;
- (ii) if Y(u) > u, then **γ < γ_c(K, u) := (1 − u + K·u²)/u**;
- (iii) conversely, for every γ < γ_c with 1 + γ ≥ 2K·u, the rulers with k ≡ K is three times continuously differentiable, tends to 1 at infinite distance with the slope γ, and has Y > u on all of (0, u].

*Proof.* (i), (ii): u²·k(u) ≤ K·u², so 0 < Y(u) ≤ 1 − γ·u + K·u², and u < Y(u) ≤ 1 − γ·u + K·u². (iii): Y(t) − t = 1 − (1 + γ)t + K·t² is 1 at t = 0, positive at t = u because γ < γ_c, and its derivative −(1 + γ) + 2K·t is negative on (0, u) because 1 + γ ≥ 2K·u; so it stays positive on (0, u]. ∎ (Lean: `slope_lt_of_rulers_pos`, `slope_lt_of_rulers_gt`, section 8.)

With γ_b(K, u) := (1 − u − K·u²)/u, the published class condition 1 − |γ|·u − K·u² > u is |γ| < γ_b. So γ_b < γ_c < γ_e, with γ_c − γ_b = 2K·u and γ_e − γ_c = 1, and:
- slopes in [γ_b, γ_c): some rulers of the page's own class (Y > u) exist (iii); the published statement does not hold them;
- slopes in [γ_c, γ_e): rulers that are positive exist, but none has Y > u at u: no ray from infinite distance has its closest approach there with a finite turn (w = u·f falls or is flat at u, since dw/du = f·(Y − u)/Y);
- slopes from γ_e on: no function of the bound is positive at u; with u = u_*, R-b's class holds no rulers there.

### G-RB2. The family member's turn, from below, for every slope γ ≥ 0 (mathematics)

For every γ ≥ 0 and every orbit 0 < a < p with 1 − γ·p > 0 (so Y₀ = 1 − γ·u > 0 across it) and Π₀,lo > 0 (the quantity of R2 (iii)):

**(i) Θ₀(γ) ≥ π·γ·(a + p); (ii) Θ₀(γ) ≥ 2π·(1/√((1 − γ·a)(1 − γ·p)) − 1) ≥ π·γ·(a + p).**

*Proof.* 1. Ẽ₀ is convex on [a, p]: Ẽ₀″ = 2(2 + γ)Ẽ₀/Y₀² > 0, and `rmA_dd2_E0` (RulersAll.lean) gives 0 < Ẽ₀[a, p, u] ≤ E₂ for every u in (a, p); Ẽ₀[a, p] = E₁ > 0, since Ẽ₀(p) = exp(2∫ₐᵖ dt/Y₀) > 1. So Π₀(u) = 1 − (a + p)·Ẽ₀[a, p, u]/E₁ lies in [Π₀,lo, 1): positive (the orbit with these turning points exists) and below 1.
2. Hence 1/(Y₀·√Π₀) ≥ 1/Y₀ at every χ in (0, π), and 1/Y₀ ≥ 1 + γ·u, because (1 + γu)(1 − γu) = 1 − (γu)² ≤ 1 and 0 < Y₀ ≤ 1.
3. ∫₀^π u(χ) dχ = π(a + p)/2, since ∫₀^π cos χ dχ = 0. So Θ₀ = 2∫₀^π [1/(Y₀√Π₀) − 1] dχ ≥ 2γ·π(a + p)/2: (i).
4. For (ii), keep 1/Y₀ in step 2: Θ₀ ≥ 2∫₀^π [1/Y₀(u(χ)) − 1] dχ, with Y₀(u(χ)) = α + β·cos χ, α = 1 − γ(a + p)/2, β = γ(p − a)/2, α² − β² = (1 − γa)(1 − γp) > 0 (P17). By the arithmetic and geometric means, 1/√((1 − γa)(1 − γp)) ≥ 1/(1 − γ(a + p)/2) ≥ 1 + γ(a + p)/2. ∎

Each is an inequality that holds for every slope γ ≥ 0, not a truncated series and not an approximation. (i) is proved in Lean (`family_turn_ge_linear`); (ii) is on paper.

### G-RB3. Every rulers of the bound across the orbit, from below (mathematics)

For every γ ≥ 0, K ≥ 0, 0 < a < p, every measurable k with |k| ≤ K on [a, p], under the four conditions of R2 (iii) (y_m > 0, y₀m > 0, E₁ > D̄, Π_lo > 0):

**Θ(1 − γu + u²k(u)) ≥ Θ₀(γ) − R_M(K, γ, a, p) ≥ π·γ·(a + p) − R_M(K, γ, a, p)**,

and the orbit with these turning points exists (Π ≥ Π_lo > 0 on (a, p)). *Proof.* `orbit_turn_remainder_bound` (R2 (iii), published) gives |Θ − Θ₀| ≤ R_M; ΔΠ ≥ 0, so Π₀,lo ≥ Π_lo > 0, and G-RB2 applies. ∎ (Lean: `orbit_turn_ge_linear_sub_RM`.) By R2 (ii) (published), nothing of the rulers outside [a, p] enters.

### G-RB4. Where the class condition of R3 fails, no bound in K alone exists for a ray (a general counterexample, mathematics on paper)

For every u_* in (0, 1/3), every K > 0 and every slope γ in [γ_b(K, u_*), γ_c(K, u_*)) with 1 + γ > 2K·u_*, and for every M > 0, there is a rulers of the page's class (k three times continuously differentiable, |k| ≤ K on (0, u_*], Y > u on (0, u_*], tending to 1 at infinite distance with the slope γ) whose ray with its closest approach at u_* has a local coefficient c = δ/(2β) above M.

*Proof.* 1. D₀ := 1 − (1 + γ)u_* lies in (−K·u_*², K·u_*²] (γ_b ≤ γ < γ_c). For every ε with 0 < ε < D₀ + K·u_*², k_ε := (ε − D₀)/u_*² lies in [−K, K). Take k = k_ε + (K − k_ε)·φ(u/u_*), φ smooth and decreasing, φ = 1 on [0, 1/2], φ(1) = 0. Then |k| ≤ K and Y(u_*) − u_* = ε.
2. For u < u_*: (Y(u) − u) − ε = (1 + γ)(u_* − u) + u²k(u) − u_*²k_ε ≥ (u_* − u)((1 + γ) − (u + u_*)k_ε) ≥ (u_* − u)((1 + γ) − 2K·u_*) > 0: Y > u on (0, u_*], with Y − u ≥ ε + c₁(u_* − u), c₁ := (1 + γ) − 2K·u_* > 0. Also Y − u ≤ ε + L(u_* − u) on [u_*/2, u_*], with L = max |(Y − u)′| there, bounded independently of ε (|k′| ≤ 2K·max|φ′|/u_*).
3. By R1′ (published), δ = 2∫₀^(π/2) [1/(Y − u) − 1] dθ along u = u(β sin θ), β = w(u_*), w = u·f, dw/du = f(Y − u)/Y. On [u_*/2, u_*], f and Y lie between bounds that do not depend on ε, so β − w(u) ≥ c₂(u_* − u)² while β − β sin θ ≤ β(π/2 − θ)²/2: hence u_* − u ≤ A(π/2 − θ) near θ = π/2, with A independent of ε.
4. So 1/(Y − u) ≥ 1/(ε + LA·(π/2 − θ)) on an interval (π/2 − φ₀, π/2) that does not depend on ε, while 1/(Y − u) − 1 ≥ −1 everywhere; δ ≥ (2/(LA))·ln(1 + LA·φ₀/ε) − π, which grows without bound as ε → 0, while β ≥ u_*·exp(−∫₀^(u_*) dt/Y) stays above a bound independent of ε. ∎

So G12.2's condition 1 − (1 + γ)u_* − K·u_*² > 0 cannot be dropped: no statement can give "the turn of a ray, with its exact bound in the second coefficient" for every rulers. **[Fix 1, carried]** Only this one of G12.2's two conditions is shown indispensable: G-RB4 makes the coefficient unbounded where 1 − (1 + γ_P)·u_* − K·u_*² > 0 fails (on [γ_b, γ_c) with 1 + γ > 2K·u_*), and shows nothing about the other condition, 1 + γ_P > K·u_* (CHECK-DERIVE-RB-SLOPE, section 6.1: every step holds; the counterexample stands, GENERAL in the rulers, SPECIFIC in the arrangement, B-1). (For G12.3 the same holds at once for every γ ≥ 1/u_p: the family member Y₀ = 1 − γu is not positive at u_p, so "within R_M of the family member's turn" has nothing to compare with.)

---

## 4. The instances: Mercury and Cassini, every slope

> **WORKED EXAMPLE · an instance of the general result** (G-RB1 to G-RB3; Lean: `mercury_alone_steep_slopes`, `mercury_cassini_rb_outside_class`, `mercury_cassini_every_bounded_rulers_every_slope`; the worked example W = 1, "Mercury's orbit and the grazing light", already on the author's list for his yes by name; no new worked example). Data exactly as section 5.1. Scripts: `scripts_rb\rbs1_band.py` (the band; output `rbs1_band_output.txt`), `rbs3_ra_domain.py` (R-a's domain). Hypotheses met: R2 (iii)'s four conditions on every sub-interval of every band (interval arithmetic); not met, as on the page: the Sun turns, the planets move, Mercury is not a probe (P7, P13).

### 4.1 The band at 1.6 R_S (R-b's domain: |k| ≤ K from infinite distance to u_*)

The edges, exact rationals shown at 22 significant digits:

| K | γ_b (the published class stops) | γ_c (no Y > u at u_* from here) | γ_e (no rulers from here) |
|---|---|---|---|
| 20.4 (displayed; Lean 204/10) | 753780.6107190237309751 | 753780.6107731508142288 | 753781.6107731508142288 |
| 20.4746597617854 (REV-16) | 753780.6107189246840353 | 753780.6107732498611686 | 753781.6107732498611686 |
| 2.25 × 10⁵ (displayed; Lean 225000) | 753780.3122511428585339 | 753780.9092410316866700 | 753781.9092410316866700 |
| 225186.791093158 (stored) | 753780.3120033375386706 | 753780.9094888370065333 | 753781.9094888370065333 |

(The published "753780.3" is γ_b at K = 2.25 × 10⁵: 753780.3122511…, seven significant digits shown.)

**Mercury alone, over every slope from 753780.3120033375386706 to 753781.9094888370065333 and every K from 0 to 225186.791093158** (64 sub-intervals, interval arithmetic at 80 digits, every endpoint outward):
- R2 (iii)'s four conditions hold on every sub-interval: y_m ≥ 0.975803771336151, y₀m ≥ 0.975803771568184, E₁ − D̄ ≥ 2.04097247127964, Π_lo ≥ 0.979346171403858 (at the lowest sub-interval; 15 digits shown); over the whole band y_m ≥ 0.975803720858356, y₀m ≥ 0.975803721090388, E₁ − D̄ ≥ 2.04097247127964, Π_lo ≥ 0.979346127062429 **[Fix 5]** (the least values over the band are at γ_e, not at the lowest sub-interval; lower ends of intervals, cut at 15 digits; CHECK-DERIVE-RB-SLOPE `ck2_band_output.txt`);
- R_M per Julian century at most 0.79462289173354″ on the sub-interval of the least miss, and at most 0.794623030868920″ over the whole band (interval upper end; at γ_e with K = 225186.791093158 it is 0.79462296400853″); **[Fix 4]** The first figure holds on one sub-interval only; the bound over every slope and K of the band is the second, an upper end of an interval, shown rounded upward at 15 digits (the upper end 0.79462303086891902884556537687038492062…″, `ck2_band_output.txt`). No miss changes: each miss is computed sub-interval by sub-interval.
- the turn per century at least 10 799 335.1257181″;
- **Mercury's miss at least 7 199 528 097.21208 standard uncertainties of 0.0015″** by the bound π·γ·(u_a + u_p) − R_M, and at least 7 350 223 688.69505 by G-RB2 (ii); with the GE row's own 0.0009″, at least 11 999 213 495.3534. **[Fix 12, carried]** Each lower bound shown cut at its last digit (the script printed 15 significant digits rounded, upward here); the lower ends, `ck2_band_output.txt`: 7199528097.2120889706205606220407626…, 7350223688.6950587230159537369017972…, 11999213495.353481617700934370067937….

EVALUATION (carries no result): the family member's own turn at γ_b is 0.19542449590616713705 rad per revolution (midpoint sums of 64 and 128 nodes agree to 3.63 × 10⁻⁷²), 16 736 502.3589151″ per century, a miss of 11 157 639 586.0101; the linear bound is 0.6452564394 of it.

### 4.2 The band at the photosphere (the entries 12.2 and 1.46 × 10⁵)

Edges at K = 146358.085715592: γ_b = 471112.1960521362948871, γ_c = 471112.8173804727958654, γ_e = 471113.8173804727958654 (at K = 12.2: 471112.5066904084506431, 471112.5067422006401094, 471113.5067422006401094). Over every slope from γ_b to γ_e and every K up to 146358.085715592: the four conditions hold (at the lowest sub-interval y_m ≥ 0.984877372783099, Π_lo ≥ 0.987230738202941; over the whole band y_m ≥ 0.984877321551912, Π_lo ≥ 0.987230694165721) **[Fix 5]**; R_M per century at most 0.500591631724416″ on the sub-interval of the least miss, and at most 0.500591719160012″ over the whole band (at γ_e with K = 146358.085715592 it is 0.500591651901296″); **[Fix 4]** over the band the bound is 0.500591719160012″ (the interval's upper end 0.50059171916001171309845451667327746765…″, `ck2_band_output.txt`, shown rounded upward at 15 digits); **Mercury's miss at least 4 499 689 547.54331** (bound π·γ·(u_a + u_p)), 4 558 087 119.99733 (G-RB2 (ii)) **[Fix 12, carried]** (shown cut; the lower end 4558087119.9973398402769305170138150…, `ck2_band_output.txt`). These entries have no Lean, as before (the published photosphere rows are not Lean statements; SPEC c4).

### 4.3 Every datum anywhere in its printed uncertainty or half-unit

The box: G𝓜 ± 1.0 × 10⁸ m³ s⁻² (V4), R_S ± 140 km (V3), the rays' bound read anywhere from 1.55 R_S to 1.65 R_S (the half-unit of the printed "1.6"), a ± 5 × 10⁻⁹ au and e ± 5 × 10⁻⁹ (V9), the period 87.969 ± 0.0005 d (V10). u_* then lies from 1.2861840157145049177 × 10⁻⁶ to 1.36971482430623312 × 10⁻⁶, and the band of every u_* of the box runs from 730077.6702292972957885 to 777494.0135327968539687 (K ≤ 225186.791093158). Over all of it (256 sub-intervals): the four conditions hold; **Mercury's miss at least 6 973 098 067.84196**. At the photosphere with the box (64 sub-intervals; u_R from 2.1222036259289331142 × 10⁻⁶ to 2.123057977674661336 × 10⁻⁶; slopes 471017.3851900619398288 to 471208.6281175060077727): **at least 4 498 758 330.7598**. **[Fix 12, carried]** Shown cut at four decimals: the script printed 4498758330.75982 at 15 significant digits rounded, so the fifth decimal may have been rounded upward. **[Fix 11]** The script ran 64 sub-intervals here and 256 for the box at 1.6 R_S; with 256 the check finds the lower end 4498758330.7638656399296097424444907351… (`ck2_band_output.txt`), so the printed figure stands as a lower bound.

### 4.4 R-a's domain (|k| ≤ K across Mercury's orbit only)

- R1 carries every slope (published Lean, the R-a conjunct): Cassini's miss is (γ − 1.000021)/(2.3 × 10⁻⁵), exact; at γ = 753780.3120033375386706 it is **32 773 013 564.449458203** (exact rational, 20 digits shown), and it grows with γ.
- Mercury alone also carries every slope from 753780 to 15 669 675 for K ≤ 227.779206806848688, and to 15 669 674 for K ≤ 2200150.49648128 (2000 sub-intervals, interval arithmetic): **at least 7 199 520 450.41860**. **[Fix 12, carried]** Shown cut; the lower end with the same 2000 geometric sub-intervals is 7199520450.4186060450844988156359942… (CHECK-DERIVE-RB-SLOPE `ck2b_ra_domain_output.txt`).
- EVALUATION (carries no result): R2 (iii)'s four conditions stop holding near γ = 1.58279544643 × 10⁷ (1 − γ·u_p = 0.4919251895, K = 2.2 × 10⁶; bisection); the family member's orbit with Mercury's turning points stops existing (its Π₀ turns negative somewhere in (u_a, u_p)) near γ = 1.75078828538 × 10⁷ (256 nodes).
- Every function of the bound is positive at the perihelion below (1 − K·u_p²)/u_p and none from (1 + K·u_p²)/u_p: 31152802.97042902095375 and 31152802.97044359428124 at K = 227; 31152802.89981665897503 and 31152803.04105595625995 at K = 2.2 × 10⁶; at the thresholds 227.77920680673 and 2200150.49648128, 31152802.97042899594133, 31152802.97044361929365 and 31152802.89981182806202, 31152803.04106078717297.

### 4.5 The answer for every slope

**R-b's domain** (the reading the page leads with; |k| ≤ K on (0, u_*]):

| Slopes | What carries the miss | Least miss | Carrier |
|---|---|---|---|
| γ ≤ −γ_b | Cassini at its rays, R3′ | at least 65 000 (1.6 R_S, K ≤ 2.25 × 10⁵, Lean); more than 5.9 × 10⁴ at every entry the page displays | `light_turn_bound_slope_le_minus_one`; in Lean now by c7 part 1 |
| −γ_b < γ ≤ −1 | Cassini at its rays, R3′ | as the row above | published Lean |
| −1 < γ < γ_b(K) | Mercury below the crossing, Cassini above it | 3591 for K ≤ 20.4; 5 for K ≤ 2.25 × 10⁵ | published Lean (with its four NUMERICAL hypotheses, c1) |
| γ_b(K) ≤ γ < γ_c(K) (rulers of the page's class exist; G-RB1 (iii)) | **Mercury's orbit alone** (R2 with G-RB2, G-RB3) | 7.1995 × 10⁹ at 1.6 R_S; 4.4996 × 10⁹ at the photosphere **[Fix 12]** (lower bounds, shown cut and never rounded upward: 7199528097.212088970620560622040762602… and 4499689547.543311051161468409503403230…, CHECK-DERIVE-RB-SLOPE `ck2_band_output.txt`; cut at five significant digits the second is 4.4996 × 10⁹, since its fifth and sixth digits are 6 and 8: the display 4.4997 × 10⁹, here before and in the check's correction 12, rounds upward at the fifth digit) | c7 (Lean, 1.6 R_S); section 4.2 (photosphere, no Lean) |
| γ_c(K) ≤ γ < γ_e(K) (positive rulers, Y ≤ u at u_*: outside the page's class) | **Mercury's orbit alone** | the same | the same |
| γ ≥ γ_e(K), every slope ≥ 1/u_p among them | nothing to carry: no rulers of the bound is positive at u_* | — | G-RB1 (i), `slope_lt_of_rulers_pos` |

**R-a's domain** (|k| ≤ K across Mercury's orbit only): every slope carried by R1 (published Lean), Cassini's miss growing as (γ − 1.000021)/(2.3 × 10⁻⁵); Mercury alone also from 753780 to 15 669 674; no rulers of the bound positive at the perihelion from (1 + K·u_p²)/u_p up.

**The boundaries are exact** (rationals of the printed data): γ_b = (1 − u_* − K·u_*²)/u_*, γ_c = (1 − u_* + K·u_*²)/u_*, γ_e = (1 + K·u_*²)/u_*, and (1 ∓ K·u_p²)/u_p in R-a's domain. Where the answer changes inside the range asked (753780.3 and above), it changes only at γ_e: below it Mercury carries the miss, from it there is no rulers.

**Against the source's total.** In every band the turn alone is at least 10 799 335.1257181″ per century (1.6 R_S) and 6 749 577.30121496″ (photosphere), against the source's rate of every row of its Table 3 together, 575.3100 ± 0.0015″ (V11): at least 7 199 173 210.47875 and 4 499 334 660.80997 of its uncertainty **[Fix 12, carried]** (shown cut; the lower ends 6749577.3012149665767422026142551…″, 7199173210.4787556372872272887074292… and 4499334660.8099777178281350761700698…, `ck2_band_output.txt`). So the band's exclusion does not rest on Table 3's decomposition into rows or on the GE row's computation at the source's β and γ; it still rests on the source's ephemeris through its total, the slope of the perihelion angle in a 2000-year integration of that ephemeris (IMPORT, V11; CHECK-REAL): the other rows would have to add up to about −1.08 × 10⁷″ per century for the fixed number to meet the total. **[Fix 7]** The total is an ephemeris quantity, labelled IMPORT wherever it is used (sections 0, 2, 5.1, 7 and U-RB8). What rests on it: the two figures against the total in this paragraph (7 199 173 210.47875 and 4 499 334 660.80997, and 6 972 743 181.108629878986478612171… for the box, CHECK-DERIVE-RB-SLOPE `ck2_band_output.txt`) and the sentence that the exclusion does not rest on the decomposition. The misses against the GE row (4.1 to 4.4) do not rest on the total's value; they use the table's root-sum-square 0.0015″ (P14).

---

## 5. Every number, at full precision, with its source

### 5.1 The data, as the sources print them (from the SPEC's T.2, read there; not read again on the web)

| # | Value as printed | Source | Label |
|---|---|---|---|
| V4 | G𝓜_S = 1.327 124 400 418 × 10²⁰ m³ s⁻² [TDB], uncertainty 1.0 × 10⁸ m³ s⁻² | IAU 2026 constants, INPOP21a | OBSERVED, IMPORT of the ephemeris |
| V5 | au = 149 597 870 700 m exactly | IAU 2012 B2 | DEFINITION |
| — | C = 299 792 458 m/s exactly | the definition of the metre | DEFINITION |
| V3 | R_S = 695 658 ± 140 km (photospheric radius) | IAU 2015 B3, Note 2 | OBSERVED |
| V9 | a = 0.38709927 au, e = 0.20563593 (no uncertainty printed; half-units 5 × 10⁻⁹ used in 4.3) | JPL Keplerian Elements, Table 1 | OBSERVED, IMPORT |
| V10 | sidereal period 87.969 d (five digits; half-unit 0.0005 d in 4.3) | NASA Mercury Fact Sheet | OBSERVED |
| V11 | GE row 42.9799 ± 0.0009″ per century; total 575.3100 ± 0.0015″ (its ± the root-sum-square of Table 3) | Park et al. 2017, Table 3 | OBSERVED through the parametrization (IMPORT); the total a quantity of the source's ephemeris, the slope of the perihelion angle in its 2000-year integration (IMPORT) **[Fix 7, carried]** |
| V12 | γ = 1 + (2.1 ± 2.3) × 10⁻⁵; b_min = 1.6 R_S (Figure 1) | Bertotti, Iess and Tortora 2003 | as V11; b_min OBSERVED |
| — | the Julian century, 36525 days | DEFINITION | P15 |

### 5.2 The setting's numbers (exact rationals of the data; 30 significant digits shown; `rbs1` section 1)

- m = G𝓜/C² = 1476.62503851521245305839234479 m
- u_p = 3.20998402920273274902777314487 × 10⁻⁸ (the brief's 3.209984029202732749 × 10⁻⁸ at every digit it prints); u_a = 2.11498008198252820952340929189 × 10⁻⁸
- u_a + u_p = 5.32496411118526095855118243675 × 10⁻⁸; u_p − u_a = 1.09500394722020453950436385298 × 10⁻⁸
- 1/u_p = 31152802.9704363076174927817117
- u_* (1.6 R_S) = 1.32664419739585799798391625698 × 10⁻⁶; 1/u_* = 753781.61074608727260197123951
- u_R (photosphere) = 2.12263071583337279677426601116 × 10⁻⁶; 1/u_R = 471113.506716304545376232024694
- revolutions per Julian century 36525/87.969 = 415.203082904204890359103775194

The uncertainty of each: none beyond the data's own (exact arithmetic); the data's printed uncertainties and half-units are carried by the box of 4.3.

### 5.3 The band's figures

Sections 4.1 to 4.4, each from `rbs1_band_output.txt` or `rbs3_ra_domain_output.txt` at the digits shown there (the stored values are the scripts' outputs at 80 digits). Each "at least" is the lower end of an interval computed with outward rounding; it is a lower bound, never a central value.

### 5.4 The thresholds of 3.5 (iv′), one value each (SPEC a12)

**The computation** (`scripts_rb\rbs2_thresholds.py`, 90 digits). Mercury's bound falls and Cassini's rises with the slope across the crossing (CHECK-RALL C-3; REV-16 MC2), so the threshold of a level n is the K at which Mercury's bound equals n at the slope where Cassini's bound equals n: under R-a that slope is 1.000021 + n·2.3 × 10⁻⁵ exactly (free of K); under R-b, 1 + γ_n = max(T, (T(1 + K·u_*²) + K·u_*)/(1 + T·u_*)), T = 1.000021 + n·2.3 × 10⁻⁵ + 1 + Δ_var(u_*) (q₋ rises with γ). Then 42.9799″ − n·0.0015″ = Θ₀(γ_n) + R_M(K, γ_n) **[Fix 14]** (the level is written n, the Lean's own letter in `rallR_mercury_miss`, so that no level shares a letter with the project's name for 2G𝓜/C²), solved for K by bisection to a bracket of relative width below 10⁻⁴⁵; Θ₀ by the midpoint sum, 96 against 192 nodes agreeing to 3.4 × 10⁻⁸⁰ rad. The numerical uncertainty of each value below is the bracket width, at most 1.8 × 10⁻⁴² in K.

| Threshold | Full value (40 significant digits) | Slope at the crossing | On file | Which on-file value agrees |
|---|---|---|---|---|
| R-a, 3591 σ | 227.7792068068486882061081954559547913453 | 1.082614 (exact) | 227.779206780845 (rall4), 227.77920680673 (CHECK-RALL), 227.779206806848 (REV-16) | REV-16 at every printed digit; CHECK-RALL parts at the 13th significant digit, rall4 at the 10th |
| R-a, 5 σ | 2200150.496481280994960378673042225750733 | 1.000136 (exact) | 2200150.49648127 (rall4), 2200150.49648128 (CHECK-RALL, REV-16) | CHECK-RALL and REV-16 (rounded); rall4 parts at the 15th |
| R-a, 3 σ | 2201377.447229314286894294919112287244034 | 1.00009 (exact) | 2201377.44722929 (rall4), 2201377.44722931 (CHECK-RALL) | CHECK-RALL; rall4 parts at the 14th |
| R-b at 1.6 R_S, 3591 σ | 20.4746597617854434317057034155083971856 | 1.08264535839531595268477268476 | 20.474659761776 (CHECK-RALL), 20.4746597617854 (REV-16) | REV-16; CHECK-RALL parts at the 13th |
| R-b at 1.6 R_S, 5 σ | 225186.7910931579596335154177606632900434 | 1.29888339227130242608190927738 | 225186.791093158 (CHECK-RALL, REV-16) | both (rounded) |
| R-b at 1.6 R_S, 3 σ | 225312.3718631632954336767082953916645237 | 1.29900399351525107551349868666 | 225312.371863163 (CHECK-RALL) | CHECK-RALL |
| R-b at the photosphere, 3591 σ | 12.20030397040704208445539769616530733997 | 1.0826466100346243491475515584 | 12.2003039695929 (rall4), 12.2003039704031 (CHECK-RALL), 12.200303970407 (REV-16) | REV-16; CHECK-RALL parts at the 14th, rall4 at the 10th |
| R-b at the photosphere, 5 σ | 146358.0857155918902248011539287792907888 | 1.31080759631450602549687229985 | 146358.085715591 (rall4), 146358.085715592 (CHECK-RALL, REV-16) | CHECK-RALL and REV-16 (rounded); rall4 is its bracket's lower end |
| R-b at the photosphere, 3 σ | 146439.7064018951003297165589575187052904 | 1.31093484728088735959297899302 | 146439.706401894 (rall4), 146439.706401895 (CHECK-RALL) | CHECK-RALL |

**Which value is stored.** The SPEC's T.2 stores all of the on-file values side by side. The value to store for each threshold is the full value above, with its numerical uncertainty (bracket width at most 1.8 × 10⁻⁴² in K) and its computation (`rbs2_thresholds.py`); of the values on file, REV-16's agree with it at every digit they print. The uncertainty from the data is a separate matter, the page's worst-case entries (13.2, 2.18 × 10⁵, 7.81, 161; CHECK-RALL's table): not recomputed here. Every displayed K (20.4, 2.25 × 10⁵, 12.2, 1.46 × 10⁵, 227, 2.20 × 10⁶) and every Lean literal (204/10, 225000, 227, 2200000) lies below every on-file value of its own threshold, so no displayed statement changes. **[Fix 6]** Read literally, the earlier words were not so: 2.25 × 10⁵ is not below 227.78. The band results of section 4 hold for every K up to the largest stored value of each column, so they do not depend on these digits at all.

---

## 6. The outcome for the seven sentences of N5

Nothing below is narrowed before the derivation (it is done), and nothing published changes: the release is the author's.

| # | Where (published HTML line) | What it states | Carrier for every slope | Outcome |
|---|---|---|---|---|
| 1 | Claim box (iii), 329 | R-b: 3591 σ for K ≤ 20.4, 5 for K ≤ 2.25 × 10⁵ (12.2, 1.46 × 10⁵ at the photosphere); R-a: 227, 2.20 × 10⁶ | R-b at 1.6 R_S: the published statement for |γ| < γ_b and **c7** for the rest (Lean); photosphere: the published derivation for |γ| < γ_b and section 4.2 here for the rest (no Lean, as before); R-a: the published Lean, every slope | **stands as written** |
| 2 | Exports, 363 | "G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient" | G12.1 needs only its own hypotheses (Y bounded below near infinite distance, k measurable); G12.2 holds under 1 + γ_P > K·u_* and 1 − (1 + γ_P)u_* − K·u_*² > 0 (or γ_P ≤ −1 with K·u_*² < 1), and **no statement can hold it without its condition 1 − (1 + γ_P)u_* − K·u_*² > 0** (G-RB4) **[Fix 1]**; G12.3 holds for γ_P > −1 under its four conditions, and for γ_P ≥ 1/u_p there is no family member to compare with | **does not stand as written**: it states the conditions of G12.2 and G12.3 (see below) |
| 3 | E1, part 3, 374 | "for every rulers that tends to 1 at infinite distance with |k| ≤ 20.4 …, by 3591 σ or more, with |k| ≤ 2.25 × 10⁵ by 5 σ or more, Cassini read at its rays" | as row 1, R-b at 1.6 R_S | **stands as written** |
| 4 | Introduction, 578 | "every rulers that tends to 1 at infinite distance with its second coefficient k bounded, |k| ≤ K, is covered too: read at the rays …, at least 3591 … up to K = 20.4, and … at least 5 up to K = 2.25 × 10⁵" | as row 3 | **stands as written** |
| 5 | 2.5, 654 | "so it is for every rulers that tends to 1 at infinite distance whose second coefficient stays within 20.4, with Cassini read at its rays (by at least 5 within 2.25 × 10⁵)" | as row 3 | **stands as written** |
| 6 | 3.5 (v), 809 and 810 | "The statement, with every condition of its carrier": R-b at 1.6 R_S and at the photosphere, R-a | as row 1 | **stands as written** (with c7 its carrier has no slope condition left) |
| 7 | A.4, 1303 | "Every rulers outside the family that tends to 1 at infinite distance with its second coefficient bounded is covered as well: Mercury or Cassini misses by at least 3591 … up to K = 20.4 and by at least 5 up to K = 2.25 × 10⁵, Cassini read at its rays" | as row 3 | **stands as written** |

**The class the six sentences then hold, stated exactly:** every rulers (Y > 0, P8) Y = 1 − γ_P·u + u²·k(u) tending to 1 at infinite distance, with any real slope γ_P and any measurable second coefficient with |k| ≤ K from infinite distance to the rays' bound (R-b) or across Mercury's orbit (R-a); the setting round and still (B-1, unchanged). Wider than the page's own class (which asks Y > u): c7 needs only Y > 0 at u_*.

**Told in so many words (item 9 of the physics instructions): the one sentence that does not stand as written.** Exports (line 363) states G12.1 to G12.3 "for every rulers that tends to 1 at infinite distance … each with its exact bound in the second coefficient". The general statements that carry it hold under their own conditions, and G-RB4 shows that the turn of a ray has no bound in the second coefficient alone where G12.2's condition fails; for the turn of an orbit, R2 (iii)'s comparison asks γ_P > −1 and its four conditions. So the Exports sentence would have to state, for G12.2, "with 1 + γ_P > K·u_* and 1 − (1 + γ_P)u_* − K·u_*² > 0 (for γ_P ≤ −1, K·u_*² < 1)", and for G12.3, "for γ_P > −1, under four conditions of positivity". **What is narrowed:** one sentence of the header, to the conditions of the statements it exports. **Why:** no carrier for the wider sentence exists, and for G12.2 none can (G-RB4). **What is not narrowed:** no result. Every statement of the miss holds for every slope (rows 1 and 3 to 7), and the general statements hold exactly as their Lean states them. The premise of general relativity the wider wording would need: none; the gap is in the sentence, not in the physics. The change is the author's to release (N5 is not held by msg_1389's editing hold, as the SPEC's d1 says).

**[Fix 2] Exports, the exact text for the next release** (page, HTML line 363; for the next-release list; word for word from CHECK-DERIVE-RB-SLOPE, correction 2; each condition is a hypothesis of the Lean statement that carries the part: G12.1 `light_time_coefficient_every_rulers`; G12.2 `light_turn_enclosure` and, for γ_P ≤ −1, `light_turn_bound_slope_le_minus_one`; G12.3 `orbit_turn_remainder_bound`). Old:

```html
<dt>4. Exports</dt><dd>G12.1 to G12.3: for every rulers that tends to 1 at infinite distance, the light time's coefficient, the turn of a ray and the turn of a bound orbit, each with its exact bound in the second coefficient (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems
```

New (the rest of the line unchanged):

```html
<dt>4. Exports</dt><dd>G12.1 to G12.3, for every rulers Y = 1 − γ_P·u + u²·k(u) that tends to 1 at infinite distance, k measurable: the light time's coefficient, exactly 1 + γ_P (G12.1); the turn of each ray whose closest approach u₀ is at most u_*, exactly, and, with |k| ≤ K on (0, u_*], enclosed with its exact bound in the second coefficient when 1 + γ_P &gt; K·u_* and 1 − (1 + γ_P)·u_* − K·u_*² &gt; 0, and bounded above when γ_P ≤ −1 and K·u_*² &lt; 1 (G12.2); the turn of a bound orbit between u_a and u_p, exactly, and, with |k| ≤ K on [u_a, u_p], within R_M of the family member's with the same slope when γ_P &gt; −1 and four conditions of positivity hold (G12.3) (<a href="#r35-all">3.5 (iv′)</a>). The table of the systems
```

The release is the author's (SPEC d1: N5 not held by msg_1389). The text states both conditions of G12.2, because the carrier states both; G-RB4 shows only that one of them, 1 − (1 + γ_P)·u_* − K·u_*² > 0, cannot be dropped (Fix 1).

**Page items that become possible (an upgrade, for the author's release, not a narrowing):** 3.5 (iv′), the R-b paragraph (line 803), "each rulers of the class there: for γ_P > −1, every rulers with 1 − |γ_P|·u_* − K·u_*² > u_* (every γ_P below 753780.3 at these K …)", and the instance paragraph (line 806) and E7 (line 882), which say the Lean asks that condition, can say that with c7 every slope is held: above γ_b by Mercury's orbit alone, at least 7.1995 × 10⁹ standard uncertainties, and from γ_e on no rulers exists. **[Fix 9]**

---

## 7. Physics item 8: the premise of general relativity this touches, where it stops holding, and what decides

**Bridge first.** Where the integral of f · dr from an observer to A is zero, which is at infinite distance and along every path on which it vanishes, the one fixed number is the amount in that observer's law (`fixed_amount_conserved_iff_fdr_zero`, conjunct (iv)), and the conservation laws and Einstein's definition agree there.

**The premise, as general relativity holds it** (GR_PROMPT section 1, "His amount", from his printed lines): his derivation writes the amount of energy of the source as one number, fixed at infinite distance and the same for every observer (1915, p. 833: "α eine durch die Sonnenmasse bestimmte Konstante"; 1916, p. 818 (69), p. 819 (70a)), fixed "für eine erste Näherung" under the conditions he prints. Held in the law of every observer on a platform, g·s² = G𝓜, it is the merge's printed form (b) (Document 10, (7a), (M5); SPEC physics item 8, last row). This is his printed amount, not a straw figure (U16 below). **[Check, physics item 8]** Form (b) is Einstein's printed (7a) (1915a, p. 835: with the one constant α, the first three equations "genau die Newtonschen"; `doc2\EXHIBIT.md` A.2), held as every observer's law: not a straw figure (CHECK-DERIVE-RB-SLOPE, section 8: AGREE). It is not his 1915 calculation, whose α stands in the components of his metric and which, read with each observer's own clock and rulers, gives an observer on a platform the variable's terms to the first power of α/r (Document 12, 3.5 (vi)); and it is not a solution of his equations (every still solution of his equation for empty space gives each observer on a platform 𝓜/f; Document 3, 3.5 (iv), derived and independently checked).

**Where it stops holding, by this mathematics.** By the published general statement, the one number is the amount in every observer's law exactly when the integral of f · dr between every two of them is zero; between Mercury's turning points it is 2.19001 × 10⁻⁸ (Document 12, 3.1), not zero. Held there with the clock step (A3.1, A3.2) and the free paths, with Mercury a probe about the Sun alone, round and still, and the source's other rows kept, form (b) was excluded on the page for every rulers whose second coefficient stays within the limits of 3.5 (iv′) with slopes below γ_b; **here it is excluded for every slope**, under the same conditions: the steep slopes, where R3 is silent, are excluded by Mercury's orbit alone, by at least 7 199 528 097 standard uncertainties (1.6 R_S, nominal data), with no reading of Cassini at all; from γ_e on no rulers of the bound exists. Nothing in the rulers can rescue form (b): with the fixed number the rulers are a choice (NU-4), and the statement covers every choice of the bound within the limits of 3.5 (iv′). **[Fix 8]** The sentence names the conditions of the exclusion: Mercury a probe about the Sun alone, round and still (P7, P13; B-1), the source's other rows kept (P14), the limits on K of 3.5 (iv′) (every K up to 225186.791093158 for the band), the nominal data (with every datum in its box, at least 6 973 098 067). **[Fix 9, carried]** "from γ_e on" here too.

**Agreement, kept apart.** General relativity's own metric in area radius has the rulers Y = f with f² = 1 − 2u, slope 1: inside the published class, nowhere near the band. Its numbers are the variable's; that they meet Mercury and Cassini is agreement, stated and not a result. Nothing here is a departure from that metric: the departure is from the premise that one number is the amount in every observer's law. The burden is on that premise.

**The observation that decides.** Mercury's orbit: its turning points (V9) and its perihelion rate, the GE row 42.9799 ± 0.0009″ per century, with Table 3's 0.0015″ (V11). For the band, even the source's total rate of every row together (575.3100 ± 0.0015″; IMPORT, a quantity of the source's ephemeris, V11) decides, so the decision does not rest on Table 3's decomposition. **[Fix 7, carried]** It still rests on the source's ephemeris through that total (section 4.5). Further, from the same system: Mercury's ranging data read with the fixed number's paths (NU-8, SPEC a8).

---

## 8. The cards (c7), in Lean

**Where and how compiled.** Scratch file `LEAN\patterns_codex2\derive_rb_slope\RbSlope.lean` (750 lines; sha256 b3dd3736fa76d1774fae41926e7b25d7b86e419dc0bd390fefdd290ce2078f96), compiled from `LEAN\patterns_codex2` with **`lake -d LEAN/gemini env lean derive_rb_slope/RbSlope.lean`** (the Part I root, whose built `Proofs.General.RulersAll` and `Proofs.Instances.RealSystems` are those of tag `gr-site-v2.24.0`; it imports `Proofs.Instances.RealSystems` and Mathlib through it). 25 s; no error, no warning, no `sorry`; output `RbSlope_output.txt` beside it. No `lake build`; nothing written in `gemini`, `patterns` or `patterns_codex`. Every statement below prints the axioms **[propext, Classical.choice, Quot.sound]** and no other.

**Part G, general (for `Proofs/General/RulersAll.lean`, or a new general file beside it):**

```lean
theorem slope_lt_of_rulers_pos (g K u : ℝ) (k : ℝ → ℝ) (hkK : |k u| ≤ K)
    (hY : 0 < rulersY g k u) : g * u < 1 + K * u ^ 2
theorem slope_lt_of_rulers_gt (g K u : ℝ) (k : ℝ → ℝ) (hkK : |k u| ≤ K)
    (hY : u < rulersY g k u) : g * u < 1 - u + K * u ^ 2
theorem family_turn_ge_linear (g a p : ℝ) (ha : 0 < a) (hap : a < p) (hg : 0 ≤ g)
    (hy0m : 0 < rmY0m g a p) (hP0 : 0 < rmPi0lo g a p) :
    π * g * (a + p) ≤ orbitTurn (fun u => 1 - g * u) (orbitE (fun u => 1 - g * u) a) a p
theorem orbit_turn_ge_linear_sub_RM (g K a p : ℝ) (k : ℝ → ℝ) (ha : 0 < a) (hap : a < p)
    (hg : 0 ≤ g) (hK : 0 ≤ K) (hk : Measurable k) (hkK : ∀ u ∈ Icc a p, |k u| ≤ K)
    (hym : 0 < rmYm g K a p) (hy0m : 0 < rmY0m g a p) (hE1 : rmDbar g K a p < rmE1 g a p)
    (hPi : 0 < rmPilo g K a p) :
    π * g * (a + p) - remainderRM g K a p ≤ orbitTurn (rulersY g k) (orbitE (rulersY g k) a) a p
```

Card G-RB2/G-RB3. *Inputs:* every γ ≥ 0, K ≥ 0, 0 < a < p, every measurable k of the bound; R2 (iii)'s four conditions. *Output:* the turn per revolution at least π·γ·(a + p) − R_M. *Pseudo code:* `rmA_dd2_E0` (convexity) gives Π₀,lo ≤ Π₀ < 1; the pointwise bound 1/(Y₀√Π₀) − 1 ≥ γ·u; `rmB_integrand_intervalIntegrable`; `intervalIntegral.integral_mono_on_of_le_Ioo`; ∫₀^π γ·u(χ) dχ = π·γ·(a + p)/2 (`integral_g_orbitU`); then `orbit_turn_remainder_bound`. No gap. *Test:* compiled (above); members of the class below.

**Part I, instances (for `Proofs/Instances/RealSystems.lean`; each docstring begins "Instance of"):**

```lean
theorem mercury_alone_steep_slopes (C : ℝ)
    (hm : 1476625 / 1000 ≤ rallM C ∧ rallM C ≤ 14766251 / 10000) :
    ∀ g K : ℝ, ∀ k : ℝ → ℝ, 753780 ≤ g → g ≤ 753782 → 0 ≤ K → K ≤ 225000 → Measurable k →
      (∀ u ∈ Icc (rallUa C) (rallUp C), |k u| ≤ K) →
      7 * 10 ^ 9 ≤ rallMercuryMiss (rallMercury C g k)

-- card c7, part 1: no NUMERICAL hypothesis
theorem mercury_cassini_rb_outside_class (C : ℝ) (hC : 0 < C)
    (hm : 1476625 / 1000 ≤ rallM C ∧ rallM C ≤ 14766251 / 10000) :
    ∀ K g γP : ℝ, ∀ k : ℝ → ℝ, 0 ≤ K → K ≤ 225000 → Measurable k →
      (∀ u ∈ Ioc 0 (rallUs C), |k u| ≤ K) → 0 < rulersY g k (rallUs C) →
      1 ≤ |g| * rallUs C + K * rallUs C ^ 2 + rallUs C → RallReadingB g k (rallUs C) γP →
      65000 ≤ max (rallMercuryMiss (rallMercury C g k)) (rallCassiniMiss γP)

-- card c7, part 2: the R-b conjunct for every slope (inherits the four NUMERICAL hypotheses)
theorem mercury_cassini_every_bounded_rulers_every_slope (C : ℝ) (hC : 0 < C)
    (hm : 1476625 / 1000 ≤ rallM C ∧ rallM C ≤ 14766251 / 10000)
    (hΘb1 hΘb2 hΘa1 hΘa2 : … as in mercury_cassini_every_bounded_rulers …) :
    ∀ K g γP : ℝ, ∀ k : ℝ → ℝ, 0 ≤ K → Measurable k → (∀ u ∈ Ioc 0 (rallUs C), |k u| ≤ K) →
      0 < rulersY g k (rallUs C) → RallReadingB g k (rallUs C) γP →
      (K ≤ 204 / 10 → 3591 ≤ max (rallMercuryMiss (rallMercury C g k)) (rallCassiniMiss γP)) ∧
      (K ≤ 225000 → 5 ≤ max (rallMercuryMiss (rallMercury C g k)) (rallCassiniMiss γP))
```

with `mercury_cassini_every_bounded_rulers_every_slope_hm` (the same, calling `mercury_cassini_every_bounded_rulers_hm`, REV-16's R16-41 form), the steps `rbs_core`, `rbs_orbit_facts`, `rbs_steep_numbers`, `rbs_mercury_miss_high`, and the members `mercury_alone_steep_slopes_member` (at the C of the metre, γ = 753781, K = 0, k = 0) and `rb_outside_class_rulers_member` (the rulers of that member is positive at u_* and the class condition fails there; `RallReadingB` is a hypothesis about the source's analysis and is not constructed).

**[Check, Lean carried]** The checker's four statements, carried under their own names into the scratch (namespace `CheckRbSlope`, after `DeriveRbSlope`) from `LEAN\patterns_codex2\check_rb_slope\RbSlopeCheck2.lean` (CHECK-DERIVE-RB-SLOPE, sections 5 and 9). They show that rulers of the class exist below γ_e and that none exists from γ_e on:

```lean
theorem const_rulers_least_at_end (g K u t : ℝ) (hK : 0 ≤ K) (hg : 2 * K * u ≤ g)
    (_ht0 : 0 < t) (htu : t ≤ u) :
    rulersY g (fun _ => K) u ≤ rulersY g (fun _ => K) t
theorem band_ce_member :      -- γ = 753781.5, K = 225000: Y > 0 on (0, u*], Y(u*) ≤ u*, class condition fails
theorem band_bc_member :      -- γ = 753780.5, K = 225000: Y > u on (0, u*], class condition fails
theorem none_from_ge_member (k : ℝ → ℝ) (hk : |k (rallUs 299792458)| ≤ 225000) :
    rulersY 753782 k (rallUs 299792458) ≤ 0
```

`const_rulers_least_at_end` is a step, general in γ, K, u and t (with k ≡ K, K ≥ 0 and 2K·u ≤ γ, the rulers is least at u on (0, u]); the three members are instances at the C of the metre (each docstring begins "Instance of"), non-emptiness tests that carry no result of their own: `band_bc_member` gives rulers of the page's own class in [γ_b, γ_c) that the published Lean leaves out, `band_ce_member` positive rulers in [γ_c, γ_e) whose rays cannot turn at 1.6 R_S, `none_from_ge_member` none at γ = 753782 ≥ γ_e(225000) = 753781.9092410316866700…. Statements as the checker wrote them; in the proofs, `ht0` is written `_ht0` and `push_neg` is written `push Not`, which clears the checker's two linter warnings. The fixed scratch (833 lines, sha256 ba1c2bd1ac45bf70c739655a5abb1d69293756505cfc4a98866f90c385e68ca8; the first version kept as `RbSlope.lean.before_fix`, sha256 b3dd3736fa76d1774fae41926e7b25d7b86e419dc0bd390fefdd290ce2078f96) was compiled as a copy, `LEAN\patterns_codex2\fix_rb_slope\RbSlopeFix.lean`, with `lake -d LEAN/gemini env lean fix_rb_slope/RbSlopeFix.lean`: 28 s, exit 0, no error, no warning, no `sorry`; `#print axioms` for all 18 statements: [propext, Classical.choice, Quot.sound] and no other (`RbSlopeFix_output.txt` beside it). Besides the four carried statements, one docstring changed (part 2: hΘa1 and hΘa2 serve R-a only); no statement of the first version changed.

Card c7. *Name:* `mercury_cassini_rb_outside_class` (part 1) and `mercury_cassini_every_bounded_rulers_every_slope` (part 2), with `mercury_alone_steep_slopes`. *Inputs:* the sources' printed digits as exact rationals (V4, V5, V9, V10, V11, V12; b_min = 1.6 × 695 658 km); C through `hm`; R-b's reading as a named hypothesis; for part 2 the four NUMERICAL hypotheses of the published statement. *Output:* R-b's two entries for every slope, the class condition replaced by Y(u_*) > 0. *Pseudo code (part 1):* γ ≤ −1: R-b's second conjunct, `light_turn_bound_slope_le_minus_one`, `rall_slope_number` (Cassini at least 65 000); γ > −1: γ ≥ 0 (else the class condition holds), then 753780 ≤ γ (class condition fails, u_* ≤ 1476.6251/1113052800) and γ ≤ 753782 (`slope_lt_of_rulers_pos`, u_* ≥ 1476.625/1113052800); `rbs_steep_numbers` (R2 (iii)'s four conditions at Mercury for every such γ and K ≤ 2.25 × 10⁵, R_M ≤ 2π × 10⁻⁸, u_a + u_p ≥ 5.31 × 10⁻⁸, by exact rational bounds and |e^x − 1 − x| ≤ x²); `orbit_turn_ge_linear_sub_RM`; the turn per century at least (753780 × 5.31 × 10⁻⁸ − 2 × 10⁻⁸)·(36525/87.969)·648000 ≥ 42.9799 + 7 × 10⁹ × 0.0015. *Test:* compiled, axioms as above; the members show the hypotheses are met. *What it says less than this derivation:* the Lean's 7 × 10⁹ (crude rational bounds) against the interval arithmetic's 7.1995 × 10⁹; K ≤ 225000 (the displayed value) against the threshold 225186.79…; the nominal data only; the photosphere and the box (sections 4.2, 4.3) are not Lean statements. *Freeze:* now: the scratch statements are proved as written; the controlling session freezes them (T3) after the independent check (T2); the Part I Lean writer adds them (T4). Part 1 does not wait on c1; part 2 inherits c1's four hypotheses and loses them when c1 is done. **[Check, cards]** Part 2 inherits exactly c1's four hypotheses, hΘb1, hΘb2, hΘa1 and hΘa2, with the literals of `mercury_cassini_every_bounded_rulers` (respectively `mercury_cassini_every_bounded_rulers_hm`), as Lean's own `#check` prints them (CHECK-DERIVE-RB-SLOPE, section 9: AGREE). Two of them, hΘa1 and hΘa2, serve only the R-a conjunct, which part 2 does not state; part 2 carries them because it calls the published statement whole. The Lean writer may state part 2 with hΘb1 and hΘb2 only, by repeating the R-b branch of the published proof; it would then ask less (the check's optional note, not a correction). Part 1 has no NUMERICAL hypothesis (the check, section 9: AGREE). The independent check (T2) is done; the freeze (T3) is next.

**G8 of this derivation:** new general statements N = 3 (G-RB1 (i), G-RB2, G-RB3); G-RB1 (ii), `slope_lt_of_rulers_gt`, is called by no statement of c7 and carries no sentence of the page (G7): it is frozen only if a sentence states 'from γ_c no ray reaches 1.6 R_S' **[Fix 10]** (G-RB1 (i) carries a claim of its own, section 0 item 1 and 4.5's last row, so it is a general statement, not only a step); one general counterexample on paper (G-RB4, no Lean proposed: it decides a sentence, not a result); specific proofs S = 0 (the Part I statements are instances); worked examples W = 0 new (Mercury and Cassini are the W = 1 already on the author's list); toy calculations T = 0; thought experiments 0.

---

## 9. What is shown, and what is not yet shown

**Shown** (mathematics, with the computations named):
1. The edges of R-b's class, exactly, for every slope, bound and place (G-RB1; Lean).
2. A lower bound on the turn of a bound orbit for every slope γ ≥ 0 and every rulers of the bound across it (G-RB2, G-RB3; Lean for the linear form).
3. For every slope from 753780.3120033375386706 up, at every K up to 225186.791093158, R-b's class holds either no rulers (from γ_e) or rulers that Mercury's orbit alone misses by at least 7 199 528 097 standard uncertainties (interval arithmetic), at least 7 × 10⁹ in Lean; with every datum in its box, at least 6 973 098 067; at the photosphere, at least 4 499 689 547 (4 498 758 330 with the box).
4. Under R-a every slope is carried by R1 (published Lean); Mercury alone also from 753780 to 15 669 674 (interval arithmetic).
5. Card c7 proved in scratch Lean with the three standard axioms; part 1 needs no NUMERICAL hypothesis.
6. The thresholds at 40 significant digits; REV-16's stored digits confirmed at every printed digit.
7. G12.2's condition cannot be dropped (G-RB4, on paper). **[Fix 1, carried]** The condition is 1 − (1 + γ_P)·u_* − K·u_*² > 0; G-RB4 shows nothing about G12.2's other condition, 1 + γ_P > K·u_*.
8. **[Check, Lean carried]** Rulers of the class exist below γ_e and none from γ_e on, at the C of the metre and K = 225000 (`CheckRbSlope.band_bc_member`, `band_ce_member`, `none_from_ge_member`; section 8).

**Not yet shown:**
1. Mercury alone in R-a's domain for slopes from 15 669 674 to (1 − K·u_p²)/u_p: R2 (iii)'s conditions stop holding near 1.58 × 10⁷ and no other lower bound is derived here. No sentence needs it: R1 carries those slopes under R-a, and R-b's class holds no rulers there.
2. Lean for the photosphere band and for the box (sections 4.2, 4.3), as for the published photosphere rows (SPEC c4).
3. The independent check (G10) of this derivation and of its Lean. **[Fix round]** Done: CHECK-DERIVE-RB-SLOPE (14 statements: 9 AGREE, 5 AGREE AFTER CORRECTION, 0 DOES NOT AGREE; 14 corrections, applied here). What stays open is the freeze of c7 (T3).
4. G-RB4 in Lean (not proposed).
5. As on the page and unchanged here: the round still setting (B-1, with the author); the arrangement that is not round or not still (a6); rulers whose second coefficient exceeds the thresholds (NU-5, a10).

---

## 10. The unfounded objections, each with the place that answers it

For every reviewer of this derivation (the standing addition of 6 December, 00:13 PST). U1 to U20 of the SPEC stand; these are added.

| # | Objection | The place that answers it |
|---|---|---|
| U-RB1 | "A rulers steep enough that no ray reaches 1.6 R_S escapes the exclusion, since R3 then says nothing." | Sections 4.1, 4.5: Mercury's orbit alone misses every such slope by at least 7.1995 × 10⁹; from γ_e on no rulers of the bound exists (G-RB1 (i)) **[Fix 9]** |
| U-RB2 | "R_M needs four conditions that fail for large slopes." | Section 4.1: they hold on every sub-interval of every band (interval arithmetic); in Lean, `rbs_steep_numbers`. They fail only near 1.58 × 10⁷, in R-a's domain, where R1 carries (4.4) |
| U-RB3 | "π·γ·(a + p) is an approximation of the turn." | G-RB2: an inequality that holds for every γ ≥ 0 (Π₀ < 1, 1/Y₀ ≥ 1 + γu), not a truncated series; the turn itself is larger (4.1, EVALUATION: 0.645 of it) |
| U-RB4 | "Interval arithmetic is not a proof." | Section 8: the Lean proves the band with exact rational bounds and no NUMERICAL hypothesis (7 × 10⁹); the interval figures only sharpen it, with outward rounding |
| U-RB5 | "The thresholds disagree at the 11th digit, so the class edges are uncertain." | Section 5.4: one value each at 40 digits; and section 4 holds for every K up to the largest stored value, so no edge depends on those digits |
| U-RB6 | "Rulers with Y ≤ u at 1.6 R_S are outside the page's class; the page should not rely on them." | Section 4.5: they are carried too (Mercury needs Y > 0 across the orbit only); c7 needs only Y(u_*) > 0 |
| U-RB7 | "Such steep rulers are unphysical, so excluding them says nothing." | Document 12, 3.3 (iv), NU-4: with the fixed number nothing selects the rulers, so every choice must be excluded for form (b) to be excluded; the burden is on the premise of form (b) (section 7) |
| U-RB8 | "Mercury's 42.9799″ is computed with general relativity's β and γ, so the exclusion is circular." | Section 4.5, "Against the source's total": the band's turn exceeds the total rate of every row together (575.3100″) by more than 7.199 × 10⁹ of its uncertainty; U3, U10 for the published part; the total is itself a quantity of the source's ephemeris (IMPORT, V11): what it removes is the decomposition and the GE row's β and γ **[Fix 7]** |
| U-RB9 | "Switching from Cassini to Mercury changes the lead reading." | Section 4.1: no reading of Cassini is used for the band; it holds under R-a, under R-b and under none |
| U-RB10 | "The Sun turns and the planets move." | P7, P13: as on the page (U6, B-1); the setting is flagged SPECIFIC in the arrangement, unchanged |
| U-RB11 | "Exports needs no change once every slope is carried." | Section 6, row 2, and G-RB4: Exports states the general statements, which hold under their own conditions; no carrier can hold G12.2 without its condition 1 − (1 + γ_P)u_* − K·u_*² > 0 **[Fix 1]**; the exact Exports text, stating both conditions of G12.2 because its carrier states both, is in section 6 (Fix 2) |

No objection is answered by a new proof of its own case (the proof gate, point 2): each is answered by G-RB1 to G-RB4 or by the published statements. **[Fix round]** The check's own objections K1 to K10, each with the place that answers it, are in CHECK-DERIVE-RB-SLOPE, section 12; K8, K9 and K10 were founded in part, and corrections 7, 1 and 8 answer them here.

---

## 11. The gate, G1 to G10

- **G1 Claim.** The seven sentences of N5 (SPEC, next-release list) and the page's 3.5 (iv′), R-b paragraph: the every-rulers result for every slope.
- **G2 Not already proved.** Searched: `Proofs/General/RulersAll.lean` and `Proofs/Instances/RealSystems.lean` (no lower bound on an orbit's turn for slopes above 13/10; the published family-turn bounds are NUMERICAL hypotheses on (−1, g_c]); the catalog (`tools\catalog_search.py`): "a lower bound on the turn per revolution of a bound orbit for every slope of the rulers" (nearest: `orbit_turn_remainder_bound`, `orbit_turn_rulers_on_orbit`, `orbit_turn_divided_difference`, none a lower bound) and "rulers whose slope at infinite distance makes them vanish or fall below u at the closest approach of the rays" (nearest: `light_turn_enclosure`, `light_turn_representation`, `light_time_coefficient_every_rulers`, none of them the class edges). G-RB1 to G-RB3 are new; they call `rmA_dd2_E0`, `rmB_integrand_intervalIntegrable`, `orbit_turn_remainder_bound`.
- **G3 General.** G-RB1 to G-RB4: every slope (of the sign stated), every K, every place and orbit, every measurable k of the bound; no number but those the mathematics produces. SPECIFIC in the arrangement (round, still), as the published G12.1 to G12.3: flagged (B-1), with the author. The instances use the sources' numbers: the worked example W = 1 already on his list. One time coordinate and three distance coordinates: the allowed case.
- **G4 No special place.** No hypothesis or conclusion is confined to a region; u_*, u_a, u_p are any places. There is no difference between inside and outside L.
- **G5 Not one objection.** The steep slopes are answered by the general lower bound (G-RB2, G-RB3) and the class edges (G-RB1), not by a statement about one slope.
- **G6 Not weaker.** Nothing published is weakened; the R-b statement is widened to every slope; at K = 0 and every γ ≥ 0, G-RB3 is G-RB2.
- **G7 Needed.** Without G-RB2 and G-RB3 the steep slopes have no lower bound on Mercury's turn (the published bounds stop at 13/10); without G-RB1 (i) the class from γ_e on is not shown empty. G-RB1 (ii), `slope_lt_of_rulers_gt`, is called by no statement of c7 and carries no sentence of the page (G7): it is frozen only if a sentence states 'from γ_c no ray reaches 1.6 R_S' **[Fix 10, Fix 9 carried]**.
- **G8 Reported.** Section 8: new general statements N = 3 (G-RB1 (i), G-RB2, G-RB3); G-RB1 (ii), `slope_lt_of_rulers_gt`, is called by no statement of c7 and carries no sentence of the page (G7); plus one counterexample on paper (G-RB4); S = 0, W = 0 new, T = 0, thought experiments 0. **[Fix 10]** N was 2. The checker's carried statements add nothing to N: `const_rulers_least_at_end` is a step of G-RB1 (iii), and the three members are non-emptiness tests (section 8).
- **G9 Physics proof.** One, for G-RB1 to G-RB3 together: section 3 is its draft (to sit in `Proofs/General/RulersAll.md` beside L3).
- **G10 Reviewed.** Not yet: the independent check's brief must carry G1 to G9 and ask the GENERAL or SPECIFIC verdict on G-RB1 to G-RB4 (GENERAL in the rulers, SPECIFIC in the arrangement) and on the Part I statements (instances). **[Fix round]** Done: CHECK-DERIVE-RB-SLOPE carried G1 to G9 and gave these verdicts: G-RB1 to G-RB4 GENERAL in the rulers and SPECIFIC in the arrangement (B-1, flagged), the Part I statements instances.

---

## 12. For the author (nothing to answer unless you choose; no question is asked)

1. **The steep slopes are carried.** Wherever the class condition of R-b fails, Mercury's orbit alone misses the one fixed number by at least 7.1995 × 10⁹ standard uncertainties (Mercury a probe about the Sun alone, round and still, the source's other rows kept, the nominal data), for every K up to 225186.791093158 within the limits of 3.5 (iv′), and from γ_e on there is no rulers at all **[Fix 8, Fix 9]**. So six of the seven sentences of N5 stand as written, with card c7 as their carrier (proved in scratch Lean, three standard axioms).
2. **One sentence is narrowed to its carrier, told in so many words:** Exports (line 363) would state the conditions of G12.2 and G12.3; no result is removed, and G-RB4 shows that G12.2 cannot hold without its condition. Its release is yours. **[Fix 1, Fix 2]** That condition is 1 − (1 + γ_P)·u_* − K·u_*² > 0, one of G12.2's two; the exact release text, which states both because the Lean that carries it states both, is in section 6.
3. **The thresholds (a12):** REV-16's stored digits are the right ones at every digit they print; the full values are in section 5.4.
4. **A sentence on file to correct:** REV-16's "for γ_P ≥ 753780.3 no ray reaches 1.6 R_S" holds from γ_c, not from γ_b (section 1). **[Fix 3]** The exact text for that line is in section 1; REV-16 itself is not changed by this round.
5. **Unreviewed laws and imports the new result rests on:** the hint R, special relativity at a place, Table 3's GE row (P14), the Sun's G𝓜 through the INPOP21a ephemeris (V4) and Mercury's a and e through JPL's Keplerian elements (V9), read as area radii (P13), and Mercury read as a probe about the Sun alone, round and still (B-1). The comparison with the total 575.3100″ does not rest on the table's decomposition, but the total is itself a quantity of the source's ephemeris (IMPORT, V11) **[Fix 7]**. The Cassini analysis is not among them. None is the deriver's own.
6. **Alarm:** none. No result here reads against your words; nothing is weakened but the Exports sentence (item 2).

---

## 13. Files and checks

- This file: `TR\docs\gr-doc12-real-systems\derive\DERIVE-RB-SLOPE.md`.
- Scripts and outputs (each run with `python -I -B -X utf8`, mpmath 1.3.0) in `TR\docs\gr-doc12-real-systems\derive\scripts_rb\`: `rbs_common.py` (the data as exact rationals; the formulas of R_M and the family's turn, word for word as RulersAll.lean defines them); `rbs1_band.py` → `rbs1_band_output.txt` (sections 4.1 to 4.3, 4.5); `rbs2_thresholds.py` → `rbs2_thresholds_output.txt` (section 5.4); `rbs3_ra_domain.py` → `rbs3_ra_domain_output.txt` (section 4.4).
- Lean scratch: `LEAN\patterns_codex2\derive_rb_slope\RbSlope.lean` → `RbSlope_output.txt` (section 8). **[Fix round]** Fixed in place (the first version kept as `RbSlope.lean.before_fix`); its compiled copy and output are in `LEAN\patterns_codex2\fix_rb_slope\` (`RbSlopeFix.lean`, `RbSlopeFix_output.txt`).
- Checks on this file, run from `GR\project\tools\` (outputs in `scripts_rb\check_*`): `check_words.py`: 0 in our own sentences, 0 in Lean names; `check_numbers.py`: APPROX 1 (the words "not an approximation", naming one not used), CHOICE 4 (each read: "one value each" for the thresholds, three times, one stored value per threshold; "one amount" for general relativity's premise as GR_PROMPT section 1 states it; none a chosen case that carries a result), VALUE 183 (the sources' values, the computed values of sections 4 and 5, section labels and line numbers; no general statement rests on any); `check_L.py`: REGION 2, both beside the no-difference sentence; `check_local_links.py`: 0 problems.
- No page, part, published Lean, SPEC or other derivation was changed; no `lake build`; nothing committed or pushed.

**Finished** 04:04 PST, 6 December 2026 (by `date`). About 7 000 words.

---

## 14. The fix round (FIX-DERIVE-RB-SLOPE): the 14 corrections and their places

The check `reviews\CHECK-DERIVE-RB-SLOPE.md` (14 statements: 9 AGREE, 5 AGREE AFTER CORRECTION, 0 DOES NOT AGREE) gave 14 corrections, none of which weakens a result. Each is applied in the checker's words, with a note headed **[Fix N]** at its place; a note marked "carried" applies the same correction where the check's reasons reach a place it did not list. Notes headed **[Check, …]** carry a verdict of the check that is not one of the 14 (physics item 8, the cards, the Lean).

| N | What | Place(s) here |
|---|---|---|
| 1 | G-RB4 shows that one of G12.2's two conditions, 1 − (1 + γ_P)·u_* − K·u_*² > 0, cannot be dropped, and nothing about 1 + γ_P > K·u_* | section 0 item 4; section 6 row 2; U-RB11; carried to G-RB4's conclusion (section 3), section 9 (shown, item 7), section 12 item 2 |
| 2 | Exports (page, HTML line 363): the exact text for the next release, word for word | section 6, after "Told in so many words" |
| 3 | REV-16 line 2057: the exact text, for the controlling session (REV-16 not changed here) | section 1; section 12 item 4 |
| 4 | R_M over the band: 0.794623030868920″ (1.6 R_S) and 0.500591719160012″ (photosphere); the earlier figures hold on the sub-interval of the least miss only | sections 4.1, 4.2 |
| 5 | The four conditions over the whole band (least at γ_e): y_m ≥ 0.975803720858356, Π_lo ≥ 0.979346127062429 (1.6 R_S); y_m ≥ 0.984877321551912, Π_lo ≥ 0.987230694165721 (photosphere) | sections 4.1, 4.2 |
| 6 | "below every on-file value of its own threshold" | section 5.4 |
| 7 | The imports the band result rests on: V4 (INPOP21a) and V9 (JPL), and the total 575.3100″ as a quantity of the source's ephemeris (IMPORT) | section 2 (law list); section 4.5; section 12 item 5; U-RB8; carried to section 0 item 6, P14, V11 (5.1), section 7 |
| 8 | "Excluded for every slope", with its conditions: Mercury a probe about the Sun alone, round and still; the source's other rows kept; the limits on K of 3.5 (iv′); the nominal data | section 0 item 6; section 7; section 12 item 1 |
| 9 | "from γ_e on": the empty part of the class starts at γ_e itself | section 0 item 1; section 6 (last paragraph); U-RB1; section 12 item 1; carried to P8 (section 2), section 7 and G7 (section 11) |
| 10 | G8: N = 3 (G-RB1 (i), G-RB2, G-RB3); G-RB1 (ii) carries no sentence of the page (G7) | section 8 (G8 line); section 11, G7 and G8 |
| 11 | "64 sub-intervals" for the photosphere box | section 4.3 |
| 12 | Lower bounds shown cut, never rounded upward: 3.2773 × 10¹⁰ and, at the photosphere, 4.4996 × 10⁹ (the check's "4.4997 × 10⁹" rounds 4 499 689 547.54… upward at its fifth digit), with their full digits; carried to every lower bound of sections 4.1 to 4.5 that the deriver's scripts printed rounded at the last digit (nine figures: eight rounded upward against the check's lower ends, now cut; one, the photosphere box, cut one digit shorter because its direction is not known) | section 0 item 3; section 4.5's table; carried to 4.1, 4.2, 4.3, 4.4, 4.5 |
| 13 | P10: R_S read as V3's photospheric radius (HYPOTHESIS) | section 2, P10 |
| 14 | The level written n, the Lean's own letter, so that it shares no letter with the project's name for 2G𝓜/C² | section 5.4 |

**Physics item 8, as corrected.** Form (b) is Einstein's printed (7a), not a straw figure (section 7, the check's section 8: AGREE). "Excluded for every slope" is carried, and each sentence that states it names its conditions (correction 8).

**The cards.** Part 2 of c7 inherits exactly c1's four hypotheses; two of them, hΘa1 and hΘa2, serve R-a only (section 8). The checker's Lean (`const_rulers_least_at_end`, `band_bc_member`, `band_ce_member`, `none_from_ge_member`, from `check_rb_slope\RbSlopeCheck2.lean`) is carried into the scratch; the fixed scratch compiles with the three standard axioms only (section 8).

**Weakened by this round:** nothing. Corrections 1, 7 and 8 name a condition or an import that a sentence had dropped; correction 9 widens four sentences, and the places it is carried to, to what the mathematics carries; every result stands at the strength the check confirmed. The displays carried under correction 12 change only a last shown digit, so that each lower bound is shown at or below what the interval arithmetic gives (the largest, 4.4997 × 10⁹, stood 10 452.45668894… standard uncertainties above the bound 4 499 689 547.54331105…; it now reads 4.4996 × 10⁹); no bound changes.

Backups: `DERIVE-RB-SLOPE.md.before_fix` (sha256 0c0fd41126f6a1e004e81cb59f2524ab0beb1cb4ebba5ab59456824e1ed7cb74, the version the check read) beside this file; `RbSlope.lean.before_fix` beside the scratch. Text checks: `TR\reviews\FIX-DERIVE-RB-SLOPE_work\verify_fix.py`. Hand-back: `TR\reviews\FIX-DERIVE-RB-SLOPE_HANDBACK.md`.
