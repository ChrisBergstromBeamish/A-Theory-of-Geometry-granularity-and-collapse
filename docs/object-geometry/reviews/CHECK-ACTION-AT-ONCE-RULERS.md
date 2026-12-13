**State: DONE (Mon Dec  7 21:34:12 PST 2026, by `date`; read from 20:52 PST, scripts from about 21:00 PST, written 21:28 to 21:34 PST).** The independent check (Iron Man protocol, one review round) of `docs\object-geometry\derive\DERIVE-ACTION-AT-ONCE-RULERS.md` (DONE, UNCHECKED, 314 lines) and its scripts `aar1_pair_action.py` to `aar4_quotes.py`. Written by Claude alone: no sub-agent, no Codex. Read first, whole: `PHYSICS_RULES.md` (instructions 7 to 14), `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md`, `PHYSICS_FRAMING.md`, `PHYSICS_IRON_MAN_PROTOCOL.md` with its additions A to E of 7 December, `WATERING_EXAMPLES.md`, `PHYSICS_KNOWN_FALSE.md`, `GR-Dec 3\project\WORDS.md`; the brief `plan\CHECK-ACTION-AT-ONCE-RULERS_BRIEF.md`; the derivation, its brief and its four scripts with their outputs; `DERIVE-RULERS-ACROSS.md` sections 0 to 6 and `reviews\CHECK-RULERS-ACROSS.md` sections 1 to 9; at the places the derivation names: `doc6\derive\LAW_DERIVATION.md` sections 0 to 2 and 7, `plan\PART2_DIFFERENCES_DRAFT_v0.1.md` Difference 1, GR_PROMPT section 2 for `moving_observer_reads` and section 4 for A3. Paper 1 is not used. Nothing is set beside Einstein's equations (msg_1190).

# `CHECK-ACTION-AT-ONCE-RULERS` · the independent check of how a part in motion acts on the rest at once, and of the alarm on law (T)

"The derivation" is `DERIVE-ACTION-AT-ONCE-RULERS`; its sections are written §n. Scripts of this check, in `CHECK-ACTION-AT-ONCE-RULERS_work\` (each output beside it), run as `python -I -B -X utf8`, sympy exact, mpmath at 70 working digits where a number is printed:
- `caar1_pair.py` (checks 1 and 2: the coefficient of E_aE_p written afresh from the action of a free part; 18 of 18 True);
- `caar2_alarm.py` (checks 3 and 5: the curvature of M3,1 from the Christoffel symbols, every component, each total over a ball computed through its sphere by an exact formula for the sphere's moments; 29 of 29 True);
- `caar3_rods_example.py` (checks 3, 6, 7 and 8: which premises make the two parts of H-P incompatible, A's linear part, law (T) at the coefficient of two amounts, the worked example at 50 digits, the size of the deciding observation; 17 of 17 True);
- `caar4_corrections_quotes.py` (check 9: every "Old:" text of section 10 found exactly once at its turn, the corrected copy written to the scratchpad only, every quotation of the author found word for word).

The scripts carry nothing; every statement below carries its own argument.

---

## 1. Verdicts

| Result | Verdict | In one line |
|---|---|---|
| AAR-1, AAR-2 | **AGREE** | MOM-3 and crax2 (M8) called rightly; AAR-2's transitive argument is explicit. GENERAL. |
| AAR-3 (the action Φ, the exchange identity, the term joining the time and a place) | **AGREE AFTER CORRECTIONS** (K-5, K-6, K-19, K-21, K-22) | Exact for every arrangement, every pair and every velocity: the rates follow from the action of a free part exactly in v, with E_a = γE₀ (caar1 (P1)); Φ is forced for an arbitrary Φ(n) (P2). SCALE is a HYPOTHESIS, not mathematics: the theory carries ħ, and √(Għ/C³) does not depend on the amount; without SCALE, ζ is not one number, while (i)'s form survives (P5). Every D of (ii) is homogeneous of degree two in v; a new member whose trace depends on n (P4). GENERAL. |
| AAR-4 | **AGREE** | GENERAL. |
| AAR-5 | **AGREE**, with an addition (K-7) | Recomputed from the Christoffel symbols with every component (caar2 (R0), (R1)). The total 4πm(1 + \|v\|²) under the empty-region part holds for every D as well. |
| AAR-6 (i) (S excluded, ζ = 3/4 with NT) | **AGREE on its reading; AFTER CORRECTIONS** (K-1, K-4, K-8, K-10, K-16, K-20, K-24, K-25) | On H-P0 read on R_tt, exact. On H-P0 read in law (T)'s totals form, which LAW_DERIVATION section 7 carries "at each moment", S holds at the coefficient with NT (ζ = 0) (caar2 (R2)). The verdict on S is the verdict of the reading. Read by every observer, H-P0 also needs b + b′ = −4, b″ = 0, so it excludes NT (caar2 (R4)). |
| AAR-6 (ii), **the alarm** | **AGREE: it STANDS**, sharper and narrower in its premises (K-2, K-9, K-11, K-14, K-23) | In every one of three readings of the time–time curvature at a moment of motion, the empty-region part gives the total 4π(G/C⁴)(E_a + p_a·ẋ_a), p_a MU-1's momentum; for every region, ΣE_a + Σp_a·ẋ_a over the parts inside, where law (T) asks ΣE_a. AT-ONCE-STATE and P15 are not needed. Section 4. |
| AAR-6 (iii) | **AGREE AFTER CORRECTION** (K-9) | The clock-curvature form is law (T)'s totals form as carried at each moment, not only "law (T)'s form for arrangements in which every part is still"; with a term joining the time and a place its empty-region part is b − b′ = 2ζ, total 4πm(1 + \|v\|²) again. |
| AAR-6 (iv), (v) | **AGREE** | |
| AAR-7 (i) | **AGREE** | Recomputed (caar3 (S1)): conformally flat on the grid x − ζ∇χ for every ζ. GENERAL. |
| AAR-7 (ii), (iii) | **AGREE** | |
| AAR-7, "what it leaves", and §6's box | **AGREE AFTER CORRECTIONS** (K-3, K-12, K-15) | The clock's part quadratic in the amounts is fixed by law (T) for still content from h₁ and the placement of each pair's potential energy (DERIVE-RULERS-ACROSS RAX-3 (iii), rax2 (b3), on file; caar3 (S2)). What is missing narrows to that placement (not yet understood) and the action at once beyond the coefficient of E_aE_p. |
| §5, the tests | **AGREE** | |
| §6, the worked example | **AGREE** | Every digit confirmed from a fresh computation (caar3 (S3)). The G8 flag stands: no yes of the author's by name is on file. |
| §7, NU-AAR-1 to NU-AAR-5 | **AGREE AFTER CORRECTIONS** (K-14, K-15, K-16, K-17) | NU-AAR-2's list corrected to the premises the conflict needs. |
| §8, premise table and law list | **AGREE AFTER CORRECTIONS** (K-6, K-11, K-13, K-18 to K-24) | SCALE's label; AT-ONCE-STATE's role; P13's second reading. |
| §9, the premise of general relativity | **AGREE** | It passes the takeaway test (section 9.2). |
| §10, the gate | **AGREE** | N = 5, S = 0, W = 1, T = 0 as stated. |
| §12, for the author | **AGREE AFTER CORRECTION** (K-25, K-26) | It gave one reading of his hint as what his idea gives. |
| §13.1, the tools' tallies | **AGREE AFTER CORRECTION** (K-27 to K-29) | `check_numbers.py` CHOICE 5; `check_L.py` REGION 3; `check_quotations.py` 14 checked, 5 not found, none of them the author's words. |

**Check 3, the alarm, in short.** It stands, and it is sharper than written.
1. In each of three readings of the time–time curvature at a moment of motion (the clock curvature; the divergence of the holding accelerations of the observers on platforms, which is law (T)'s totals form carried "at each moment"; R_tt on M3,1), the empty-region part gives the total round a moving part 4π(G/C⁴)(E_a + p_a·ẋ_a), with p_a = E_aẋ_a/C² MU-1's momentum. For every region and every arrangement it gives 4π(G/C⁴)Σ(E_a + p_a·ẋ_a) over the parts inside, where law (T) asks 4π(G/C⁴)ΣE_a. The two agree exactly when every part inside is still.
2. Route (i) does not dissolve it. A3.3 gives the observers on platforms the amount E_a and an observer moving with the part γE_a, and in each observer's law the observer's own factor stands on both sides. The factor 1 + |v|² belongs to the moving part's velocity, and 1 + |v|² − γ = |v|²/2 − (3/8)|v|⁴ + …; it vanishes for 0 < |v| < 1 only at |v|² = (√5 − 1)/2.
3. Routes (iii), (iv) and (v) do not dissolve it. AT-ONCE-STATE and P15 are not needed, and law (L) enters only on its class. The files' own totals form gives the alarm: with NT, the empty regions give ζ = 0 and the total gives ζ = 3/2.
4. Route (ii) locates it. Momentum enters exactly as p·ẋ, through A3.4 with HOLD-P, MU-1 and R4's rods. With Φ left free, both parts of H-P hold together exactly when Φ's mean factor is zero; A3.4's balance makes it 1 for every ζ. The mathematics does not choose among H-P0, H-P1 and that balance.
5. The verdict on S depends on the reading of H-P0: S is excluded on R_tt (ζ = 3/4 with NT) and holds on the totals form (ζ = 0 with NT). The observation of ζ (0, 3/4 or 3/2 with NT) decides among the readings.

---

## 2. Check 1: every identity recomputed

| aar | Result | caar |
|---|---|---|
| aar1 (A1), (A2) | hold; written afresh with Φ an arbitrary function of the direction (a sympy function of n), not a trial polynomial; the radial derivative −R(n)/r² forces R = 0 without using f → 1 at infinite distance | (P2) |
| aar1 (A3) to (A5) | hold; along v, Φ = 1 + \|v\|² for every ζ; across, 1 + (1 − ζ)\|v\|² | (P3) |
| aar1 (A6) | holds; plus the member D = α(n·v)²n⊗n, whose trace depends on n (the pair's total rate is zero) | (P4) |
| aar1 (A7) | holds | (P6) |
| step 4's rates | the rate of a part moving through what a still part sets, from L = −E₀√(f² − h(v, v)) exactly in v: −γE₀(∇F − ½∇k(v, v)); the momentum γE₀v, so p·ẋ = E_a\|v\|² exactly | (P1) |
| aar2 (B1) | holds, and the other components from the same Christoffel symbols | caar2 (R0), (R4) |
| aar2 (B2), (B3), (B4) | hold; the totals recomputed by a different method (each component of the Ricci tensor written as a divergence, d_tX = −d_k(v_kX), and the sphere's moments integrated exactly) | (R1), (R2) |
| aar3 (C4), (C4b) | hold, and the pull-back to the grid x − ζ∇χ gives (1 + 2V)1 exactly | caar3 (S1) |
| aar3 (C5) and the worked example | every value equal digit for digit: 3√2/8 = 0.53033008588991064330063327157863677946362695326636; (237√5 + 927√13)/9490 = 0.40803942497603458722555239983503289883818529770100; 5/4 and 17/16 | caar3 (S3) |

No value was rounded in a calculation; the 50-digit values are shown from 70 working digits.

---

## 3. Check 2: the coefficient of E_aE_p

**Counterexamples sought first.**
1. **A rate that is not exact in the velocity.** None: the rate of a part crossing what a still part sets, at the coefficient of the other's amount, is the derivative at zero amount of the exact rate. The action L = −E₀√(f² − h(ẋ, ẋ)/C²) gives it with E_a = γE₀ exactly, at every speed below C (caar1 (P1)). So Φ = 1 + ½H₀(n)(v, v) is exact in v, a polynomial of degree two.
2. **A self term or a third part entering the coefficient.** None: with every other amount at zero, the coefficient of E_aE_p holds the pair's cross terms only. Self terms are of degree two in one amount, and terms with a third part are of degree three.
3. **The still part in a changing setting.** At the coefficient, part a crosses what p sets while p is still at the moment, and p's motion starts only at the order of m_a. So a crosses an arrangement that does not change in time at this coefficient: law (L) on its class. Part p is still in what the moving a sets, which changes in time. Its canonical rate at ẋ_p = 0 is ∂L/∂x = −E_p∇ln f, because every term carrying the change in time multiplies ẋ_p. This is the clock step at the moment (P7), as the derivation says.
4. **Does the exchange identity allow D of any degree in v?** No. Put sv for v in D(n, v)(w, w) = D(−n, w)(v, v): D(n, sv)(w, w) = s²D(n, v)(w, w) for s > 0, and −v gives the same, so every D that meets it is homogeneous of degree two in v and even (CA-1 (a), caar1 (P4)). So "D enters only at |v|⁴" (AAR-5 (b)) is exact.

**Is ζ one number?** On the derivation's premises, yes. The step from R4's area-radius labels to the grid of the sum is radial (GRID-ROUND: a turn about the part maps the grid to itself up to an affine map, and an affine map of the order of m that keeps A's grid at infinite distance is a step). It is a number times m only by SCALE, "a point amount has no length but its m", and SCALE is not mathematics: the theory carries ħ (Granularity's minimum value), and √(Għ/C³) is a length that does not depend on the amount. At the coefficient of E_a the length ħC/E_a drops out, but √(Għ/C³) does not. With a step m u(R) of any form, the still rods are (m/R)[2u(1 − n⊗n) + (2 + 2Ru′)n⊗n], and they are of the form H₀ with one number ζ exactly when u′ = 0 (caar1 (P5)). AAR-3 (i)'s form survives with that H(n, r) in place of H₀(n): the pair coefficient vanishes for Φ = 1 + ½H(n, r)(v, v) (P5). So SCALE is load bearing for "ζ one number", and it is a HYPOTHESIS: no constant but G and C in what a point amount sets at the coefficient of its amount (CA-1 (b); corrections K-6, K-11, K-13, K-19, K-21, K-22). ζ does not vary with the pair, the place or the amount on the derivation's premises.

**S0 excluded for every ζ.** Yes: Φ = 1 for every n would need 1 − ζ = 0 and ζ = 0 together, and along v the factor is 1 + |v|² for every ζ (caar1 (P3)).

Verdict: AAR-3 GENERAL, AGREE AFTER CORRECTIONS (the label of SCALE; the new member of (ii)).

---

## 4. Check 3: the alarm, tried before agreeing

The derivation's alarm (AAR-6 (ii)): with the empty-region part H-P0, the total round a moving part is 4πm(1 + |v|²); H-P1 asks 4πm.

### 4.1 First, what the alarm is, recomputed in three readings (CA-2)

At a moment of motion the files carry two expressions of law (T)'s K(V), one for each side of LAW_DERIVATION Step 1's identity. One is the clock curvature, (C²/4π)∫Δ_h f dV_h. The other is the holding accelerations read by the observers on platforms on ∂V, (1/4π)∮ f a·ν dA_h. LAW_DERIVATION section 7 says "The totals form holds at each moment (STUB-AT-ONCE). The curvature form for an arrangement that changes in time waits on its metric." The derivation reads a third expression, R_tt on M3,1 (msg_1223). For an arrangement that does not change in time all three are one. At a moment of motion they separate. In what a moving part sets at once, at the coefficient of its amount (carried with it, d_t = −v·∇):
- ρ₁ = ΔF (the clock curvature);
- ρ₂ = div a, with a = ∇F + ∂_tβ the holding acceleration of an observer on a platform. Here a = Γ^i_tt = −ẍ for a part still at the moment, from the straightest paths of the metric (caar2 (R0)); with NT, a = ∇F, the clock step;
- ρ₃ = R_tt = ρ₂ − ½∂_t² tr k.

Away from the part each reading is c_k·m(3(n·v)² − |v|²)/r³, with c₁ = 2ζ, c₂ = 2ζ − (b − b′) and c₃ = 4ζ − 3 − (b − b′). The total over every ball about the part is

  4πm(1 + |v|²) − (4π/3)c_k m|v|²  (caar2 (R1)).

So in every reading the empty-region part (c_k = 0) gives the total 4πm(1 + |v|²) = 4π(G/C⁴)(E_a + p_a·ẋ_a), with p_a = E_aẋ_a/C² MU-1's momentum at the coefficient (f = 1, h = 1; caar1 (P1)). With Φ left free, Φ = 1 + α|v|² + β_Φ(n·v)², the same three readings give

  4πm(1 + (α + β_Φ)|v|²) − (4π/3)c_k m|v|²  (caar3 (S5)).

Both parts of H-P then hold together exactly when α + β_Φ = 0; in the clock reading that is Φ = 1, S0. A3.4's balance at the coefficient of E_aE_p gives α + β_Φ = (1 − ζ) + ζ = 1 for every ζ. So the conflicting set is exactly H-P0, H-P1 and A3.4's balance at that coefficient: drop any one and the other two can hold (CA-2).

**For every arrangement (CA-3).** At the coefficient of each amount, what the parts set adds, so a region V's total is Σ_{a∈V}[4πm_a(1 + |v_a|²) − (4π/3)c m_a|v_a|²], with c the reading's coefficient for each part. With the empty-region part it is 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a). Since p_a·ẋ_a = E_a|v_a|² ≥ 0, it equals law (T)'s 4π(G/C⁴)Σ_{a∈V}E_a exactly when every part inside V is still on the grid of the sum. GENERAL: N parts, every region, every reading. Under H-P0 the regions where law (T) fails are exactly those that hold a moving part. Under H-P1 instead, the empty regions near moving parts carry curvature.

So far the derivation's alarm is confirmed and made independent of its reading. The routes follow.

### 4.2 Route (i): the amount inside as each observer reads it

A3.3: "m = 𝓜/f for an observer on a platform (for an observer in motion, 𝓜·γ/f: `moving_observer_reads`), so that f · m = 𝓜". At the coefficient of the amount, f = 1 + O(m), so the conversions by f are of the order of m² in the totals.
- **The observers on platforms**, whose time–time curvature R_tt is (and whose holding accelerations ρ₂ adds), read 𝓜/f → E_a. The total under H-P0 is E_a(1 + |v|²). They differ by E_a|v|² = p_a·ẋ_a.
- **An observer moving with the part** reads γ𝓜/f → γE_a, γ = (1 − |v|²)^{−1/2}. Exactly, (1 + |v|²) − γ = |v|²/2 − (3/8)|v|⁴ + … (caar2 (R3)). Its zeros for 0 < |v| < 1 are the roots of (1 + u)²(1 − u) = 1, u = |v|², and the only one is u = (√5 − 1)/2. So the two agree at one speed and not as an identity: at the part of degree two in v they differ by E_a|v|²/2. Relative to the rest amount E₀ the total is γ(1 + |v|²) = (2γ² − 1)/γ. The platform reading is γ and the moving reading is γ²; neither equals it.
- **That observer's own time–time curvature**, R(U, U) with U = γ(1, v), over the slice T = const (a moment, WORDS.md). Take the member in which that observer's own empty-region part holds too (b + b′ = −4, b″ = 0; section 4.3). In its part of degree two in v the total is 4πm(1 − |v|²) (caar2 (R5)). In that observer's law the factor γ of its reading stands on both sides (its units, as 1/f_p does in LAW_DERIVATION Step 6), so in A's units its law asks 4πm. Not met either.

The structural reason: A3.3's factors (1/f, γ) belong to the observer who reads, and they stand on both sides of that observer's law. The factor 1 + |v|² belongs to the velocity of the part read. A3.3 cannot supply it. **Route (i) does not dissolve the alarm.** Read from the other side, the alarm says this: the observers on platforms round a moving part read, through their holding accelerations added over a closed surface (A3.3 per region, LAW_DERIVATION's premise 1), the amount 𝓜 + Σp·ẋ, where A3.3 with A3.1 asks f·m = 𝓜.

### 4.3 Route (ii): momentum, and frames

**Does momentum enter the time–time totals?** Yes, exactly. The excess is p_a·ẋ_a, with p_a MU-1's momentum (caar1 (P1)), and it enters through A3.4 with HOLD-P. The rest of the arrangement takes up at once minus the moving part's rate. That rate carries law (L)'s term (E_a/(2C²))∇h(ẋ, ẋ), which uses MU-1's momentum and R4's rods at the coefficient of the amount, and it fixes Φ's mean factor at 1 + |v|² (section 4.1). So momentum enters through A3.4, HOLD-P, MU-1 and R4's rods together. This locates the alarm; it does not dissolve it.

**The other components (CA-4).** They are computed from the same Christoffel symbols (caar2 (R4)). Away from the part:
- R_ti, in its part of degree one in v, is m(2 + (b + b′)/2)(v·∇)∂_i(1/r) + b″m(v × n)_i/r³. It is zero exactly when b + b′ = −4 and b″ = 0. With NT it is 2m(v·∇)∂_i(1/r) ≠ 0.
- R_ij, in its part of degree zero in v, is zero for every ζ.

The totals over every ball are R_ti: (4π/3)(b + b′ − 2)m v_i, and R_ij: 4πmδ_ij at degree zero. So H-P0 read by every observer (each its own time–time curvature, R(U, U) = 0 for every U, so all of R_μν zero away from the part) needs b − b′ = 4ζ − 3, b + b′ = −4 and b″ = 0: b = 2ζ − 7/2, b′ = −2ζ − 1/2 (caar2 (R5)). **It excludes NT.** For that member the totals are 4π(G/C⁴)[E_a(1 + |v|²), −2Cp_a, E_aδ + O(|v|²)]: the time–time total is E + p·ẋ, the time–place total minus twice the momentum (times C).

**"Read in different frames?"** In the derivation both parts of H-P are read in one frame, the grid and time of the sum. In a grid of the sum in which the part is still, both parts hold (v = 0 in AAR-5). One can read the H-P0 family as the still part's own curvature seen from a grid in which it moves. That reading needs special relativity at a place applied to the whole at-once arrangement (IMPORT, reduced; not a premise of AAR-3 or of this check, and not load bearing here). On it, H-P1 holds in the part's own grid and fails by p·ẋ in every grid in which the part moves. For parts in relative motion no grid makes them all still, so on that reading no grid gives H-P1 for a region holding them. **Route (ii) does not dissolve the alarm.** It gives the quantity the alarm is made of: Σp_a·ẋ_a.

### 4.4 Route (iii): the at-once state

AT-ONCE-STATE (P10, HYPOTHESIS): what a part sets at once is a function of its present place, amount and velocity, with no dependence on its earlier configuration on M3,1. At the coefficient of the amounts no force acts at zero amount (law (L) with f = 1, h = 1: rate zero). So between changes of the Collapse's kind every part moves uniformly. Take a moment at which the moving part has moved uniformly for the light time across the region about it (every moment of a long uniform stretch). At such a moment every law that depends on its configuration on M3,1, at once or not, gives what it sets in that region as a function of its present place and velocity, carried with it: x_a(T − s) = x_a(T) − ẋ_a s. So AAR-3's derivation of Φ, AAR-5's carried form and the conflict hold without AT-ONCE-STATE (CA-5). **AT-ONCE-STATE is not what gives way**, and it is not in the conflicting set. It stays a premise of the onset statement (Φ's jump at a change), which this check does not touch.

### 4.5 Route (iv): law (L) in a changing arrangement, and P15

- **With NT** there is no term joining the time and a place, and P15 is not used. Law (L) is used on its class only (section 3, item 3), and the still part's rate is the clock step at the moment. The alarm holds with NT in every reading (caar2 (R2)).
- **With a term joining the time and a place**, it moves only the coefficient c_k away from the part, never the total's term 4πm(1 + |v|²) (caar2 (R1)).

So neither P15 nor law (L) beyond its class is in the conflicting set. **Route (iv) does not dissolve the alarm.**

### 4.6 Route (v): H-P0 at a moment of motion, and the reading the files carry

The files carry law (T) "at every moment" (LAW_DERIVATION section 1, STUB-AT-ONCE), and in section 7 they say which form: the totals form, K(V) = (1/4π)∮ f a·ν dA_h = G𝓜_inside(V) for every bounded region V. Its instance for a region with no amount inside is H-P0 read on the holding accelerations (ρ₂). So H-P0 at a moment of motion is on file, in that form. The R_tt form is the derivation's own, resting on msg_1223's definition of curvature. The files say that form "waits on its metric", and the derivation supplies the metric of the at-once arrangement. Both are assistants' readings of the author's hint (LAW_DERIVATION Step 3: "the reading written here is mine"). The alarm holds on both:
- **the totals form, with NT:** the empty regions give ζ = 0 and the total gives ζ = 3/2;
- **the totals form, with a term joining the time and a place:** the empty regions give b − b′ = 2ζ, and the total is 4πm(1 + |v|²);
- **R_tt:** the empty regions give b − b′ = 4ζ − 3, the total is 4πm(1 + |v|²), and H-P1 alone with NT gives ζ = 3/2.

**Route (v) does not dissolve the alarm.** It changes the verdict on S: on the totals form, the empty-region part with NT gives ζ = 0, which is S at the coefficient, and without NT its line b − b′ = 2ζ holds S. The derivation states this in AAR-6 (iii), but it labels the totals form "law (T)'s form for arrangements in which every part is still". §0, the verdict on S and §12 then give the R_tt result alone as what H-P0 gives. That is stronger than the mathematics, which leaves the verdict to the reading (corrections K-1, K-4, K-9, K-10, K-24 to K-26).

### 4.7 Which premise gives way, by mathematics

The conflicting set is exactly: **H-P0** (in the reading used), **H-P1** with the complete amount, and **A3.4's balance at the coefficient of E_aE_p**. That balance is HOLD-P, MU-1's momentum, law (L) on its class, the clock step at the moment, and R4's rods at the coefficient of the amount, with GRID-ROUND, SCALE and SMOOTH giving Φ its form. Each two of the three can hold together (section 4.1). AT-ONCE-STATE and P15 are not in it. What separates them is Σp_a·ẋ_a. **The mathematics does not say which gives way**, and nothing on file decides it.

**The alarm stated exactly.** Take a moment T at which a part a moves (velocity ẋ_a ≠ 0 on the grid of the sum), for every arrangement, every ζ, b, b′, b″ and every D of AAR-3 (ii). The premises:
- A3.4 (DEFINITION);
- HOLD-P (HYPOTHESIS);
- MU-1 (CHECKED AND FIXED; its routes rest on A4 or VAR, IMPORT);
- law (L) on its class (DERIVED on R, HINT);
- the clock step at the moment (DERIVED);
- R4 (DERIVED on premise 4, HINT, premise 1, HINT, and special relativity at a place, IMPORT reduced);
- GRID-ROUND (DERIVED on MU-3a's HYPOTHESES);
- SCALE (HYPOTHESIS);
- SMOOTH (a condition of the class).

On these premises, in each reading of the time–time curvature (clock curvature; holding accelerations, law (T)'s totals form; R_tt), law (T)'s two parts, H-P0 and H-P1 (HINT, read at a moment of motion), cannot both hold for a region holding a moving part. With H-P0 that region's total is 4π(G/C⁴)Σ(E_a + p_a·ẋ_a). HOLD-P and SCALE are hypotheses, MU-1's routes rest on an IMPORT, and law (L) and R4 rest on hints, so the conflict decides nothing against H-P (PREMISE_RULE point 8). It is reported as H-P at a moment of motion against those premises, and nothing is put against the author's idea.

---

## 5. Check 4: what the alarm does to law (T)

**Nothing proved is narrowed.**
- `conserved_iff_clock_curvature_totals` holds "for every clock rate and every rulers that are functions of the place alone" (Part II, Difference 1 (b), as the axioms page's EP-10 carries its class). At a moment at which a part moves, f and h change in time (carried with the part), outside that class. The theorem stands as proved.
- Part II, Difference 1, is stated in prose for "every clock rate and rulers that are functions of the place alone": not narrowed.

**What is narrowed: the extension "at every moment".**
- LAW_DERIVATION's law (T) "at every moment" (STUB-AT-ONCE), with section 7's "The totals form holds at each moment", cannot hold for every region at a moment at which a part moves, on the premises of section 4.7.
- With H-P0 kept, it fails exactly for the regions that hold a moving part, by Σp·ẋ (CA-3). With H-P1 kept instead, it fails for empty regions near moving parts.
- So law (T), read at every moment with the complete amount, is carried at moments at which every part is still. At other moments it is in conflict with A3.4's balance at the coefficient of E_aE_p on HOLD-P, MU-1, law (L) and R4.

**One sentence of the Part II draft reads wider than its class.** Its Summary bullet, "Its time–time part in every region is the complete amount of energy there", carries no class. At a moment of motion, on the premises above, that is stronger than what is carried. The qualifier of Difference 1 (a) and (b), "for clock rates and rulers that are functions of the place alone", belongs with it, and the alarm belongs in the draft's list of what is not yet understood, with its premises. This is for the coordinator; this check changes no file but its own.

**Instruction 9 both ways.**
- Nothing weaker: law (T) for still arrangements, the theorem and Difference 1 in their class keep their full strength, and the alarm decides nothing against H-P.
- Nothing stronger: law (T)'s "at every moment" with the complete amount is not carried at moments of motion on those premises. The derivation's §8 narrowing (2) says so; correction K-24 makes it region-exact and names what is not narrowed.

---

## 6. Check 5: b − b′ = 4ζ − 3, and ζ = 3/4 on NT

**The values.**
- Recomputed: R_tt away from the part is (4ζ − 3 − (b − b′))m(3(n·v)² − |v|²)/r³ (caar2 (R1)). With NT, ζ = 3/4; H-P1 alone with NT gives ζ = 3/2 in this reading too (6 − 4ζ = 0), which the derivation states for the clock form only (K-8).
- b − b′ − 4ζ is unchanged by the two changes of labels carried with the part that keep AAR-3's form: a time step λ₁m(n·v) and a radial step λ₂m n, with λ₁ = −λ₂, change ζ by λ₂ and b − b′ by 4λ₂. So it is the invariant part of the pair (ζ, b − b′), and H-P0 on R_tt fixes it at −3.
- ζ itself is fixed by the grid and time of the sum (GRID-ROUND, SCALE; MU-3).

**NT's label and its uses.** NT is labelled HYPOTHESIS ("the class GR_PROMPT §2 names; which time carries the moment: DERIVE-T DT-10 (f)"): right. It is used for:
- ζ = 3/4 (AAR-6 (i));
- the clock-form values (AAR-6 (iii));
- MU-1 itself. MU-1's momentum is stated "in a time with no term joining the time and a place" (P3), so every result with b, b′, b″ ≠ 0 also rests on P15 to extend MU-1 and law (L). The derivation lists P15 for those, rightly.

New here: H-P0 read by every observer excludes NT (section 4.3, CA-4). With NT, an observer moving at u reads the time–time curvature 2γ²u·R_t ≠ 0 in empty regions near a moving part.

---

## 7. Check 6: A's linear part, and whether more can be closed

**Recomputed** (caar3 (S1)): (1 − ζ)tr(Q)1 + ζQ = 2V·1 − 2ζ Hess χ, with −2ζ Hess χ = ∂ξ + ∂ξᵀ, ξ = −ζ∇χ. On the grid x − ζ∇χ the linear rods are (1 + 2V)1. Conformally flat for every ζ: AGREE.

**Beyond the linear part.**
- **The clock's part quadratic in the amounts.** The derivation says it is "not on file". It is on file up to one item. DERIVE-RULERS-ACROSS RAX-3 (iii) (rax2 (b3)) gives law (T)'s readings vector at the coefficient of two amounts as ∇f₂ + ((tr h₁)/2 − h₁)∇f₁, recomputed here (caar3 (S2)). With h₁ now fixed by AAR-7 (i), law (T) for still content (P19) fixes f₂ as the solution, vanishing at infinite distance, of Δf₂ + div((½tr h₁ 1 − h₁)∇f₁) = (4πG/C²)σ₂. Here σ₂ is the placement of each pair's potential energy, which is not yet understood (DERIVE-OVERLAP OV-5's family; msg_1214; NU-T1). So what §4 and §6 call missing narrows to that placement, and to the action at once beyond the coefficient of E_aE_p for the rods' part quadratic in the amounts (K-3, K-12, K-15). Whether RAX-0's A at the next order needs more than f₂ and h₁ is not computed here.
- **Granularity.** No tensor of Granularity on M3,1 is on file, so it leaves A (CHECK-RULERS-ACROSS 5.4, unchanged).
- **The Collapse's odds.** They read √det h; they leave A as a requirement (5.5, unchanged).
- **The build-up reading** (UNTRACED). At the linear order, with each element's line its direction n_k, its lendings are of the form Q, that is, ζ = 1 in the labels of the clock functional (AAR-6 (iv)'s case). Beyond it, it fixes A under its reading (BU-1, on file). Nothing new is closed by it for A3.4.

AAR-7's claim that A3.4 does not fix A beyond the linear part stands: AGREE.

---

## 8. Check 7: the deciding observation

**Carried?** Yes, by AAR-3 (i): ln f = −(m/r)Φ, Φ along v = 1 + |v|² for every ζ, across 1 + (1 − ζ)|v|². Along minus across is ζ|v|² of the body's amount (caar1 (P3)). Three precisions:
1. **What the clock rate reads.** The clock rate of an observer on a platform reads ζ with or without a term joining the time and a place. It is read against A's clock in the time of the sum (the moments of A3.4). A different time function changes Φ's direction term at the same order: a time step λ₁m(n·v)/C changes Φ by λ₁(|v|² − (n·v)²). So the observation reads ζ with the moment as WORDS.md defines it, Δt = 0 in the time of the frame of the calculation, as AAR-3 does.
2. **What the acceleration reads.** The acceleration of a still test body toward the moving body, along minus across, is (ζ + b + 2b′)|v|²m/r² (caar2 (R6)). It reads ζ with NT. With a term joining the time and a place it also reads that term's change in time (K-4).
3. **What decides.** With NT the values decide among the readings: ζ = 0 is H-P0 on the totals form (S); ζ = 3/4 is H-P0 on R_tt; ζ = 3/2 is H-P1 in every reading.

**A second observation, not in the derivation (CA-6).** R_tt itself is read without the time of the sum by a small cloud of free test bodies still at the moment near a moving body. Its own volume has second rate −C²R_tt, by geodesic deviation from the definition of curvature on M3,1, with free paths the straightest paths of the changing metric (law (L) read on M3,1 beyond its class: UNTRACED). At the coefficient of the amount R_tt is (4ζ − 3 − (b − b′))m(3(n·v)² − |v|²)/r³: zero on H-P0 read on R_tt, and −3m(3(n·v)² − |v|²)/r³ under S. At this coefficient the reading does not depend on the labels (K-17).

> **WORKED EXAMPLE (not load bearing).** The size of the clock-rate observation for a body like the Earth. Requested by the brief; reported to the author under G8 (this check's W = 1; his yes by name is not on file). It is a substitution into AAR-3 (i). The values used are exact by definition: C = 299792458 m/s; au = 149597870700 m (IAU 2012); the IAU 2015 nominal values GM_☉ = 1.3271244 × 10²⁰ m³ s⁻², GM_⊕ = 3.986004 × 10¹⁴ m³ s⁻² and R_⊕ = 6.3781 × 10⁶ m. The body's speed is the circular speed at one au, |v|² = GM_☉/(au C²) (the Earth's speed differs from it through the year by its orbit's eccentricity). The test body is still on the grid of the sum at the distance R_⊕ from the body's centre. Exact rationals, 70 working digits, 50 significant digits shown (caar3 (S4)):
> - |v|² = 9.8706287137690170989043351413486151397885606240993 × 10⁻⁹;
> - m/r = 6.9535246766747891772152385447767003003834852290603 × 10⁻¹⁰;
> - along minus across in ln f, ζ|v|²m/r: for ζ = 3/4, 5.1476745251615696092393897759044662613260459638702 × 10⁻¹⁸; for ζ = 3/2, 1.0295349050323139218478779551808932522652091927740 × 10⁻¹⁷; for ζ = 0, zero.
>
> The measured GM_⊕ differs from the nominal value in its seventh digit (3.986004418 × 10¹⁴ m³ s⁻², IERS Conventions 2010); the example carries the nominal value as stated.

---

## 9. Checks 8 and 9

### 9.1 Check 8: the worked example

Every value of §6's box was recomputed from a fresh construction: the direction across in the meridian plane taken as e_az × (the unit force direction), and Q summed over the two point amounts. ζ/√2 at (D, 0); 2ζ(79√5 + 309√13)/4745 at (D, D/2); with ζ = 3/4 the two 50-digit values agree digit for digit; Φ = 5/4 along, 17/16 across at |ẋ| = C/2 (caar3 (S3)). It carries nothing. It stays marked WORKED EXAMPLE and goes to the author under G8. AGREE.

### 9.2 Check 9: labels (audited first), words, quotations, the gate, the takeaway test

**The premise table and the law list, audited before any recomputation (PREMISE_RULE).**
- P1 to P9, P11, P14 to P19: right as labelled.
- P12 SCALE: labelled "mathematics (dimensions)"; it is a HYPOTHESIS (section 3). K-6, K-19, K-21, K-22.
- P10 AT-ONCE-STATE: right, HYPOTHESIS. Its use is narrower than the law list implies: it is not needed for AAR-6 (ii) (section 4.4). K-18, K-11.
- P13 H-P0: right as the derivation's reading. The files carry a second reading of the same hint at each moment (section 4.6). K-20.
- §7's premise line and §8's law list repeat SCALE's label. K-13, K-21.
- No law of general relativity, no expansion in G as a premise (each coefficient is an exact derivative at zero amount of an exact identity), no fixed amount carried between observers, nothing of paper 1 and no entry of `PHYSICS_KNOWN_FALSE.md`: confirmed by reading the whole file. The new results of this check rest on the derivation's premises, with the labels stated beside each (section 11).

**Words.**
- `check_words.py` on the derivation: 0 in our own sentences, 0 in names, 10 inside the author's quoted words.
- `check_hedges.py`: 0.
- On the derivation with every correction of section 10 applied (a scratch copy outside the repository, caar4): the results are in section 13.
- On this file: in section 13.

**Quotations.**
- The derivation's 9 quotations of the author are found word for word (aar4, and caar4's own search).
- `check_quotations.py` against `GR-Dec 3\chris_words` lists 14 checked and 5 not found. The 5 are at lines 124, 128, 232, 258 and 265, each a stretch of our own text between two quotation marks ("at every moment" quoting LAW_DERIVATION, table cells, section 10's search words), read one by one. §13.1 says 13 such stretches; the tool now gives 5 (K-29).
- This file quotes the author once (msg_1223, below); caar4 finds it word for word.

**The gate.**
- AAR-3 to AAR-7 are GENERAL (AAR-7 (ii) over S's class), with G1 to G7 as §10 states them.
- G4: `check_L.py` gives REGION 3, each beside the no-difference text: line 7, and two in §13.1's own tally line, which says REGION 1 (K-28).
- G8: as stated. `check_numbers.py` gives CHOICE 5: three in the box, and two in §13.1's tally line itself, "one VALUE" and "two VALUE" (K-27). VALUE 3: as stated.
- This check adds N = 6 general results (CA-1 to CA-6), S = 0, W = 1 (section 8, requested by the brief, flagged to the author), T = 0.

**Addition A: the takeaway test.**

| Place | A reader concludes | Against the differences list | Result |
|---|---|---|---|
| Header: "Nothing is set beside Einstein's equations while deriving (msg_1190)" | nothing about the textbooks' statement | nothing to weaken | passes |
| §9: the term ½∂_ih_jkẋ^jẋ^k "may be held by the pattern of clocks and rulers ... Ours rejects it ... The burden is on that premise" | the textbooks' balance of momentum holds part of it in something that is not a body; ours does not, and the burden is on theirs | Test 3 (GR_PROMPT 3b) | passes |
| §7, §8: "No law of general relativity, no expansion in G used as a premise" | the textbook objects carry nothing here | as the list asks | passes |
| This check, section 4.3: special relativity at a place applied to the whole at-once arrangement, an IMPORT, used only to read the H-P0 family | one textbook relation is used as a labelled reading, carrying nothing | labelled, not defended | passes |

No sentence of the derivation leaves a textbook statement standing where the list shows that it fails.

---

## 10. Corrections

Each "Old:" text occurs exactly once in the derivation at its turn, applied in order (caar4 (W1)).

**K-1** (§0 item 2: the reading of H-P0, and the totals form)

Old:
```text
So H-P (HINT; LAW_DERIVATION writes it at every moment), in its empty-region part (no amount inside a region, no time–time curvature inside it), excludes S at a moment at which a part moves, on every grid and in every time of the class (AAR-6).
```
New:
```text
So H-P (HINT; LAW_DERIVATION writes it at every moment), in its empty-region part read with the curvature of M3,1 (no amount inside a region, no R_tt inside it), excludes S at a moment at which a part moves, on every grid and in every time of the class (AAR-6). Read in law (T)'s totals form, which LAW_DERIVATION carries at each moment (the holding accelerations of the observers on platforms through a closed surface with no amount inside add to zero), the same empty-region part gives b − b′ = 2ζ, and with NT ζ = 0, which is S at the coefficient (CHECK-ACTION-AT-ONCE-RULERS, CA-2). So whether S holds at the coefficient turns on which time–time curvature H-P0 reads at a moment of motion; the two differ by the rods' change in time, −½∂_t² tr k, and the observation of item 5 decides between them.
```

**K-2** (§0 item 3: the alarm, in its exact form)

Old:
```text
So law (T) as LAW_DERIVATION writes it, at every moment with the complete amount, is carried where every part is still (there its clock curvature is the time–time curvature on M3,1); at a moment of motion its two parts, HOLD-P with MU-1's momentum, law (L) read in a changing arrangement, and the form of the at-once state cannot all hold. Which gives way is not yet understood (section 7).
```
New:
```text
The same holds in each of three readings of the time–time curvature at a moment of motion: the clock curvature, the divergence of the holding accelerations of the observers on platforms (law (T)'s totals form, which LAW_DERIVATION carries at each moment), and R_tt. In each, the empty-region part gives every region the total 4π(G/C⁴)Σ(E_a + p_a·ẋ_a) over the parts inside it, p_a = E_aẋ_a/C² being MU-1's momentum, where the complete amount gives 4π(G/C⁴)ΣE_a; they agree exactly when every part inside is still (CHECK-ACTION-AT-ONCE-RULERS, CA-2, CA-3). So law (T) as LAW_DERIVATION writes it, at every moment with the complete amount, is carried where every part is still (there its clock curvature is the time–time curvature on M3,1); at a moment of motion its two parts and A3.4's balance at the coefficient of E_aE_p (HOLD-P, MU-1's momentum, law (L) on its class, the clock step at the moment, R4's rods at the order of the amount) cannot all hold, and each two of the three can. AT-ONCE-STATE and P15 are not needed for the conflict. Which gives way is not yet understood (section 7).
```

**K-3** (§6's box: what is missing)

Old:
```text
needs the clock rate of two point amounts in its part quadratic in the amounts (the shape of the clock surfaces), and the action at once beyond the coefficient of E_aE_p; neither is on file, and nothing is put in their place.
```
New:
```text
needs the clock rate of two point amounts in its part quadratic in the amounts (the shape of the clock surfaces), which law (T) for still content fixes from the rods' linear part and the placement of the pair's potential energy (DERIVE-RULERS-ACROSS RAX-3 (iii), rax2 (b3)), that placement not yet understood (msg_1214), and the action at once beyond the coefficient of E_aE_p, which is not on file; nothing is put in their place.
```

**K-4** (§0 item 5: what the observation decides)

Old:
```text
Zero is S; 3/4 is H-P0 with no term joining the time and a place. The same observation fixes the grid of the sum at the order of the amounts.
```
New:
```text
Zero is S, and H-P0 in law (T)'s totals form with no term joining the time and a place; 3/4 is H-P0 read on R_tt with no such term; 3/2 is H-P1 with no such term, in every reading. The clock rate reads ζ in the time of the sum with or without such a term; the acceleration of a still test body, along minus across, is (ζ + b + 2b′)|v|² of the body's amount over r², so it reads ζ with no such term, and with one it also reads the term's change in time. The same observation fixes the grid of the sum at the order of the amounts.
```

**K-5** (AAR-3 (ii): a new member, and the degree of D)

Old:
```text
(D = 0 meets it; so do α|v|²1 and α v⊗v; α(n·v)²1 is not);
```
New:
```text
(D = 0 meets it; so do α|v|²1, α v⊗v and α(n·v)²n⊗n, whose trace depends on n; α(n·v)²1 is not; every D that meets it is homogeneous of degree two in v and even: put sv for v with s > 0, then −v);
```

**K-6** (AAR-3 step 2: SCALE is a hypothesis)

Old:
```text
A point amount has no length but m, so at the order of m that step is a number times m (SCALE): ζ is a pure number.
```
New:
```text
A point amount has no length but m, so at the order of m that step is a number times m (SCALE, a HYPOTHESIS: the theory carries ħ through Granularity, and √(Għ/C³) is a length that does not depend on the amount; with a step m u(R) of any form the rods are (m/R)[2u(1 − n⊗n) + (2 + 2Ru′)n⊗n], of the form H₀ with one number exactly when u′ = 0, and (i) below holds with that H(n, r) in place of H₀(n): CHECK-ACTION-AT-ONCE-RULERS CA-1): ζ is a pure number.
```

**K-7** (AAR-5 (c): every D)

Old:
```text
with R_tt zero away from the part (b − b′ = 4ζ − 3), 4πm(1 + |v|²) for every ζ (aar2 (B3)).
```
New:
```text
with R_tt zero away from the part (b − b′ = 4ζ − 3), 4πm(1 + |v|²) for every ζ (aar2 (B3)), and for every D of AAR-3 (ii): D is of degree two in v, so it enters R_tt only at degree four, as −½(v·∇)²(m tr D/r), and R_tt zero away from the part at that degree makes tr D zero (a function q(n)/r with (v·∇)²(q/r) = 0 off the part is linear along every line parallel to v and tends to zero both ways along it, so q = 0).
```

**K-8** (AAR-6 (ii): the excess is MU-1's momentum times the velocity)

Old:
```text
H-P1 asks 4πm. They differ by 4πm|v|² ≠ 0.
```
New:
```text
H-P1 asks 4πm. They differ by 4πm|v|² = 4π(G/C⁴)p_a·ẋ_a ≠ 0, with p_a = E_aẋ_a/C² MU-1's momentum. H-P1 alone, with NT, gives ζ = 3/2 in this reading too ((6 − 4ζ)/3 = 0).
```

**K-9** (AAR-6 (iii): the totals form, as carried at each moment)

Old:
```text
- (iii) **The clock-curvature form.** Read with the clock curvature in place of R_tt (law (T)'s form for arrangements in which every part is still), the empty-region part gives ζ = 0 and the total gives ζ = 3/2 (aar2 (B4)); they cannot both hold either. Its empty-region part alone, with NT, would give S at the coefficient; that form is not the curvature on M3,1 at a moment of motion (AAR-5 (a)).
```
New:
```text
- (iii) **The clock-curvature form and the totals form.** Read with the clock curvature in place of R_tt, or with the holding accelerations of the observers on platforms through closed surfaces (law (T)'s totals form, which LAW_DERIVATION section 7 carries at each moment; with NT the two are one), the empty-region part gives ζ = 0 and the total gives ζ = 3/2 (aar2 (B4)); they cannot both hold either. With a term joining the time and a place, the holding accelerations carry its change in time (∇F + ∂_tβ at the order of the amount), the empty-region part gives b − b′ = 2ζ, and the total is 4πm(1 + |v|²) again (CHECK-ACTION-AT-ONCE-RULERS CA-2). So the empty-region part of the totals form, with NT, gives S at the coefficient; R_tt differs from it at a moment of motion by the rods' change in time, −½∂_t² tr k (AAR-5 (a)).
```

**K-10** (the verdict on S)

Old:
```text
On H-P0, read with the curvature on M3,1 as the author defines it, S does not hold: for every ζ and every such term, the action at once of a moving part on the rest depends on its direction, and with no term joining the time and a place the direction factor is ζ = 3/4. That is the strongest statement the file carries.
```
New:
```text
On H-P0, read with the curvature on M3,1 as the author defines it (R_tt), S does not hold: for every ζ and every such term, the action at once of a moving part on the rest depends on its direction, and with no term joining the time and a place the direction factor is ζ = 3/4. On H-P0 read in law (T)'s totals form, which LAW_DERIVATION carries at each moment, S holds at the coefficient with no such term (ζ = 0), and with one it lies on that reading's line b − b′ = 2ζ. Those are the strongest statements the file carries; which reading of H-P0 holds at a moment of motion is decided by the observation of ζ (section 7).
```

**K-11** (§3.2's alarm check: SCALE's label; AT-ONCE-STATE not needed)

Old:
```text
SCALE, SMOOTH (mathematics); AT-ONCE-STATE (HYPOTHESIS). HOLD-P and AT-ONCE-STATE are hypotheses and law (L) rests on a hint, so the conflict decides nothing against H-P: it is reported as H-P at a moment of motion against those premises.
```
New:
```text
SCALE (HYPOTHESIS); SMOOTH (mathematics); AT-ONCE-STATE (HYPOTHESIS). HOLD-P and SCALE are hypotheses, MU-1's routes rest on an IMPORT, and law (L) and R4 rest on hints, so the conflict decides nothing against H-P: it is reported as H-P at a moment of motion against those premises. AT-ONCE-STATE is not among the premises of the conflict: at every moment at which the moving part has moved uniformly for the light time across the region (at the coefficient every part moves uniformly between changes of the Collapse's kind), every law that depends on its configuration on M3,1 gives what it sets there as a function of its present place and velocity, and the conflict is unchanged (CHECK-ACTION-AT-ONCE-RULERS, CA-5).
```

**K-12** (AAR-7, what it leaves: the clock's quadratic part is fixed by law (T) up to the placement)

Old:
```text
needs the clock rate in its part quadratic in the amounts (the shape of the clock surfaces), which is not on file; A at a finite amount is not computed.
```
New:
```text
needs the clock rate in its part quadratic in the amounts (the shape of the clock surfaces). Law (T) for still content (P19) fixes that part from h₁ of (i), f₁ and the placement σ₂ of each pair's potential energy: Δf₂ + div((½tr h₁ 1 − h₁)∇f₁) = (4πG/C²)σ₂, f₂ → 0 at infinite distance (DERIVE-RULERS-ACROSS RAX-3 (iii), rax2 (b3); recomputed in CHECK-ACTION-AT-ONCE-RULERS caar3 (S2)). The placement is not yet understood (DERIVE-OVERLAP OV-5's family; msg_1214, NU-T1), so f₂ is fixed once it is given and not before; A at a finite amount is not computed.
```

**K-13** (§7, the premises of what stops)

Old:
```text
SCALE, SMOOTH (mathematics); AT-ONCE-STATE (HYPOTHESIS); P15 (UNTRACED)
```
New:
```text
SCALE (HYPOTHESIS); SMOOTH (mathematics); AT-ONCE-STATE (HYPOTHESIS); P15 (UNTRACED)
```

**K-14** (NU-AAR-2: the conflicting set)

Old:
```text
- **NU-AAR-2. Which premise gives way at a moment of motion (AAR-6 (ii)).** H-P0, H-P1, HOLD-P with MU-1's momentum, law (L) read in a changing arrangement (P15 included), AT-ONCE-STATE, GRID-ROUND: on the coefficient of E_aE_p they cannot all hold. The mathematics does not say which.
```
New:
```text
- **NU-AAR-2. Which premise gives way at a moment of motion (AAR-6 (ii)).** H-P0 (in the reading used), H-P1 with the complete amount, and A3.4's balance at the coefficient of E_aE_p (HOLD-P, MU-1's momentum, law (L) on its class, the clock step at the moment, R4's rods at the order of the amount, with GRID-ROUND, SCALE and SMOOTH): they cannot all hold, in each of the three readings of the time–time curvature (the clock curvature, the holding accelerations, R_tt). Each two of the three can hold: without H-P1 the total is 4π(G/C⁴)Σ(E_a + p_a·ẋ_a); without H-P0 empty regions carry curvature; without that balance Φ is free, and both parts of H-P hold exactly when its mean factor is zero (CHECK-ACTION-AT-ONCE-RULERS CA-2). AT-ONCE-STATE and P15 are not needed for the conflict, and law (L) enters only on its class. What separates them is Σp_a·ẋ_a, MU-1's momentum times the velocity, which the totals carry beside the complete amount. The mathematics does not say which gives way.
```

**K-15** (NU-AAR-4)

Old:
```text
the clock rate of an arrangement in its part quadratic in the amounts.
```
New:
```text
the clock rate of an arrangement in its part quadratic in the amounts, which law (T) for still content fixes once the placement of each pair's potential energy is given (DERIVE-RULERS-ACROSS RAX-3 (iii); CHECK-ACTION-AT-ONCE-RULERS, check 6).
```

**K-16** (§7, the observation: what each value tests)

Old:
```text
(with H-P0 and NT it is a test of ζ = 3/4)
```
New:
```text
(with NT: ζ = 3/4 tests H-P0 read on R_tt, ζ = 0 tests H-P0 in law (T)'s totals form, which is S, and ζ = 3/2 tests H-P1 in every reading)
```

**K-17** (§7, a second observation)

Old:
```text
The same observation at the moment of a change of the body's velocity tests the onset at once (DO-1 (vi)).
```
New:
```text
The same observation at the moment of a change of the body's velocity tests the onset at once (DO-1 (vi)). A second observation reads R_tt without the time of the sum: a small cloud of free test bodies still at the moment near a moving body has its own volume change with second rate −C²R_tt, R_tt = (4ζ − 3 − (b − b′))m(3(n·v)² − |v|²)/r³ at the order of the amount (geodesic deviation, with free paths the straightest paths of the changing metric: law (L) read on M3,1 beyond its class, UNTRACED): zero on H-P0 read on R_tt, −3m(3(n·v)² − |v|²)/r³ under S (CHECK-ACTION-AT-ONCE-RULERS CA-6).
```

**K-18** (P10: AT-ONCE-STATE's role)

Old:
```text
no dependence on its earlier configuration on M3,1 is the hypothesis) | AAR-3 step 3 |
```
New:
```text
no dependence on its earlier configuration on M3,1 is the hypothesis) | AAR-3 step 3; not needed at moments at which the moving part has moved uniformly for the light time across the region (every law that depends on its configuration on M3,1 gives a function of its present place and velocity there), so not needed for AAR-6 (ii) (CHECK-ACTION-AT-ONCE-RULERS CA-5) |
```

**K-19** (P12: SCALE's label)

Old:
```text
| P12 | SCALE: a point amount has no length but its m | mathematics (dimensions) | AAR-3 steps 2, 3 |
```
New:
```text
| P12 | SCALE: a point amount has no length but its m, so what it sets at the order of its amount carries no constant but G and C | HYPOTHESIS (the theory carries ħ through Granularity, and √(Għ/C³) is a length that does not depend on the amount; without SCALE nothing makes ζ one number, while AAR-3 (i) holds with H(n, r) in place of H₀(n): CHECK-ACTION-AT-ONCE-RULERS CA-1) | AAR-3 steps 2, 3 |
```

**K-20** (P13: the second reading on file)

Old:
```text
read at a moment of motion (the reading is mine) | AAR-6 (i), (ii) |
```
New:
```text
read at a moment of motion (the reading is mine); LAW_DERIVATION section 7 carries law (T) at each moment in its totals form, the holding accelerations through closed surfaces, a second reading of the same hint (AAR-6 (iii)); read by every observer, R(U, U) = 0 for every U, it needs also b + b′ = −4 and b″ = 0 and excludes NT (CHECK-ACTION-AT-ONCE-RULERS CA-4) | AAR-6 (i), (ii) |
```

**K-21** (the law list: new premises)

Old:
```text
**New premises: SMOOTH and SCALE (mathematics), GRID-ROUND (derived), AT-ONCE-STATE (named here as the hypothesis Document 5's results leave open).**
```
New:
```text
**New premises: SMOOTH (mathematics, a condition of the class), SCALE (HYPOTHESIS: no constant but G and C in what a point amount sets at the order of its amount), GRID-ROUND (derived), AT-ONCE-STATE (named here as the hypothesis Document 5's results leave open; not needed for AAR-6 (ii)).**
```

**K-22** (unreviewed laws, AAR-3)

Old:
```text
AAR-3: those, with R4's premise 4, premise 1 and the reduced import, MU-3a's hypotheses, AT-ONCE-STATE; (iii) also P15.
```
New:
```text
AAR-3: those, with R4's premise 4, premise 1 and the reduced import, MU-3a's hypotheses, SCALE, AT-ONCE-STATE; (iii) also P15.
```

**K-23** (unreviewed laws, AAR-6)

Old:
```text
AAR-6: those of AAR-5 with H-P (HINT) at a moment of motion; (i)'s value ζ = 3/4 also NT; (iv) P16.
```
New:
```text
AAR-6: those of AAR-5 with H-P (HINT) at a moment of motion; (i)'s value ζ = 3/4 also NT; (iv) P16; (ii) holds with NT, so without P15, and without AT-ONCE-STATE (CHECK-ACTION-AT-ONCE-RULERS, CA-5).
```

**K-24** (§8, the narrowings, stated exactly)

Old:
```text
(1) S's failure is conditional on H-P0 at a moment of motion, because that is its premise; (2) H-P cannot hold whole at a moment of motion on these premises, which narrows law (T)'s "at every moment" on file to arrangements in which every part is still, until NU-AAR-2 is understood;
```
New:
```text
(1) S's failure is conditional on H-P0 at a moment of motion read on R_tt, because that is its premise (on law (T)'s totals form with NT, S holds at the coefficient); (2) H-P cannot hold whole at a moment of motion on these premises, which narrows law (T)'s "at every moment" on file (its totals form, LAW_DERIVATION section 7, on STUB-AT-ONCE) to moments at which every part is still (with H-P0 kept, to the regions whose parts are all still at that moment), until NU-AAR-2 is understood; `conserved_iff_clock_curvature_totals` and Part II, Difference 1, stated for clock rates and rulers that are functions of the place alone, are not narrowed;
```

**K-25** (§12, for the author: both readings)

Old:
```text
Your idea that the curvature inside a region is determined by the amount inside does: in its plain part, that an empty region has no curvature, with the curvature as the mathematical definition on M3,1, it gives ζ = 3/4 (or a mixing of time and place along the velocity), and so the action depends on the direction: a moving body acts more strongly along its line of motion than across it. The same mathematics shows that, round a moving body, the total curvature then comes to its amount times 1 + v², not its amount alone; so at a moment when things move, the two parts of that idea, and our other premises (momentum held by bodies, the law of free paths read while things move), cannot all hold, and which one gives way is not yet understood.
```
New:
```text
Your idea that the curvature inside a region is determined by the amount inside does, once we say which curvature is meant while things move. In its plain part, that an empty region has no curvature, with the curvature as the mathematical definition on M3,1, it gives ζ = 3/4 (or a mixing of time and place along the velocity), and so the action depends on the direction: a moving body acts more strongly along its line of motion than across it. Read instead through the accelerations that observers held still on a closed surface read, the form in which our law of gravity is carried at every moment, the same plain part gives ζ = 0: no dependence on the direction. In every one of these readings the same mathematics shows that, round a moving body with nothing in the empty regions, the total curvature comes to its amount plus its momentum times its velocity (its amount times 1 + v²), not its amount alone; so at a moment when things move, the two parts of that idea and our momentum balance (momentum held by bodies, with the rulers of a still point) cannot all hold, and which one gives way is not yet understood.
```

**K-26** (§12, the last sentence)

Old:
```text
A measurement of the clock rate, or of the acceleration of a still test body, ahead of and beside a moving body would decide ζ directly.
```
New:
```text
A measurement of the clock rate, or of the acceleration of a still test body, ahead of and beside a moving body would decide ζ directly, and with it which reading of your idea holds while things move: ζ = 0, 3/4 or 3/2.
```

**K-27** (§13.1, `check_numbers.py`)

Old:
```text
- `check_numbers.py`: APPROX 0; CHOICE 3 and VALUE 3:
```
New:
```text
- `check_numbers.py`: APPROX 0; CHOICE 5 (three in the box, and two in this line's own words) and VALUE 3:
```

**K-28** (§13.1, `check_L.py`)

Old:
```text
- `check_L.py` (report in the scratchpad): REGION 1, in the sentence that there is no difference between inside and outside L;
```
New:
```text
- `check_L.py` (report in the scratchpad): REGION 2 on the file as corrected, the sentence that there is no difference between inside and outside L and this line's own mention, beside that sentence's words;
```

**K-29** (§13.1, `check_quotations.py`)

Old:
```text
lists 13 stretches of our own text
```
New:
```text
lists 5 stretches of our own text
```

---

## 11. Strengthenings and narrowings, named; the new results and their premises

**Narrowings (instruction 9: each said here in so many words).**
1. **The verdict on S** (§0 item 2, the verdict paragraph, §12). Its exclusion holds on H-P0 read on R_tt. On H-P0 read in law (T)'s totals form, which LAW_DERIVATION carries at each moment, S holds at the coefficient with NT. Why: that is what the mathematics gives on each reading (caar2 (R2)). What a reader still has: the exclusion on R_tt at full strength, ζ = 3/4 with NT, and an observation that decides. The textbook premise a weaker wording would assume: none; this is a choice between two of our own readings.
2. **SCALE's label**: from mathematics to HYPOTHESIS. Why: the theory carries ħ (section 3). What a reader still has: AAR-3 (i)'s form, which does not need SCALE.

**Strengthenings.**
1. **The alarm, sharper.**
   - It is independent of the reading of the time–time curvature: the files' own totals form gives it.
   - It holds for every region and every arrangement, with the exact excess Σp_a·ẋ_a (MU-1's momentum times the velocity).
   - The conflicting set is exactly H-P0, H-P1 and A3.4's balance at the coefficient of E_aE_p.
   - AT-ONCE-STATE and P15 are not needed (CA-2, CA-3, CA-5).
2. **Route (i) answered exactly**: no reading of A3.3 supplies the factor (section 4.2).
3. **H-P0 read by every observer** needs b + b′ = −4 and b″ = 0 beside b − b′ = 4ζ − 3, and so excludes NT (CA-4).
4. **AAR-3 (ii)**: every D is homogeneous of degree two in v; a new member whose trace depends on n. **AAR-5 (c)** holds for every D (CA-1).
5. **The clock's part quadratic in the amounts** is fixed by law (T) for still content up to the placement of each pair's potential energy; the missing item narrows to that placement (section 7).
6. **Two observations made precise.** The acceleration reads ζ + b + 2b′. A cloud of free test bodies reads R_tt without the time of the sum (CA-6).

**The new results of this check, with their premises (G8: N = 6, S = 0, W = 1, T = 0).**

| # | Result | Class | Premises with labels |
|---|---|---|---|
| CA-1 | (a) every D of AAR-3 (ii) is homogeneous of degree two in v, even; (b) SCALE is needed for ζ to be one number; AAR-3 (i)'s form holds with H(n, r) | GENERAL | AAR-3's premises; mathematics |
| CA-2 | in the clock curvature, the holding accelerations and R_tt, the total is 4πm(1 + (α + β_Φ)\|v\|²) − (4π/3)c m\|v\|²; A3.4's balance gives α + β_Φ = 1; so the empty-region part gives 4π(G/C⁴)(E_a + p_a·ẋ_a), and H-P0, H-P1 and that balance are exactly the conflicting set | GENERAL (every ζ, b, b′, b″, D) | AAR-3's premises (A3.4, HOLD-P, MU-1, law (L) on its class, the clock step, R4, GRID-ROUND, SCALE, SMOOTH); the holding acceleration with a term joining the time and a place from the straightest paths of the changing metric (P15, UNTRACED; not needed with NT); mathematics |
| CA-3 | every region's total under the empty-region part is 4π(G/C⁴)Σ_{a∈V}(E_a + p_a·ẋ_a); equal to law (T)'s exactly when every part inside is still | GENERAL (N parts, every region) | CA-2; mathematics (addition at the coefficient of each amount) |
| CA-4 | R_ti and R_ij of what a moving part sets, away from it and in total; H-P0 read by every observer needs b + b′ = −4, b″ = 0 and excludes NT; an observer moving with the part reads 4πm(1 − \|v\|²) on its slice | GENERAL over AAR-3's class | AAR-3's premises; the curvature's definition (msg_1223, HINT for which curvature is meant); the reading of H-P0 by every observer (mine) |
| CA-5 | AT-ONCE-STATE is not needed for AAR-6 (ii) | GENERAL | law (L) at zero amount (DERIVED); mathematics |
| CA-6 | the acceleration of a still test body reads (ζ + b + 2b′)\|v\|²; a cloud of free test bodies reads R_tt | GENERAL over AAR-3's class | AAR-3's premises; geodesic deviation with law (L) read on M3,1 beyond its class (UNTRACED) for the cloud |

**Unreviewed laws and imports these rest on.** HOLD-P (HYPOTHESIS); SCALE (HYPOTHESIS); MU-3a's hypotheses; A4 or VAR (IMPORT, through MU-1); R (HINT, through law (L)); R4's premises 4 and 1 (HINT) and special relativity at a place (IMPORT, reduced); P15 (UNTRACED) for the term joining the time and a place; H-P (HINT) read at a moment of motion. Section 4.3 also uses special relativity at a place applied to the whole at-once arrangement, an IMPORT, only to read the H-P0 family. It carries nothing.

---

## 12. For the author, in plain words

The derivation found that when a body moves, its momentum has to be taken up at once by the rest of the arrangement, and that this fixes how a moving body acts on the others: like a still body whose amount is its own times 1 + (1 − ζ)v² + ζ(n·v)². That part is right, for every arrangement and every speed. It also raised an alarm: while something moves, your idea that the curvature inside a region is determined by the amount inside cannot hold in both of its parts on our premises. I tried every way the brief named to make the alarm go away, and it does not go away. It gets sharper. There are three ways to read "the curvature" while things move: the clock curvature, the accelerations that observers held still on a closed surface read (the form in which our law is carried at every moment), and the full time–time curvature on M3,1. In every one of them, if empty regions have no curvature, the total round a moving body is its amount plus its momentum times its velocity, not its amount alone. For any region, the excess is the sum of momentum times velocity over the moving bodies inside it, so the law holds exactly where everything inside is still. Reading the amount as each observer reads it does not supply that excess, because each observer's reading factor sits on both sides of its own law. Whether changes act at once has no part in it either. So three things cannot all hold at a moment of motion: your idea's empty-region part, its total, and our momentum balance (momentum held by bodies, with the rulers of a still point). Each two of the three can hold, and nothing on file yet says which one gives way. One correction to the derivation: whether a moving body acts more strongly along its line of motion depends on which reading of your idea's empty-region part holds. The full curvature gives ζ = 3/4; the held observers' accelerations give ζ = 0, no direction at all. A measurement of the clock rate ahead of and beside a moving body decides it: with no mixing of time and place along the velocity, 0 or 3/4 for the two readings of the empty-region part, and 3/2 if the total is the part that holds. Nothing here says your idea fails. The conflict rests on premises that are hypotheses, imports or readings of hints, and it is reported against them.

The author (3 December 2026, msg_1223): "It's just the mathematical definition of curvature on m3,1." HINT.

---

## 13. The premise of general relativity this touches; the tools on this file; tokens; files

**The premise of general relativity.** The derivation names it in §9 and it passes (section 9.2). This check adds no new one. The excess Σp·ẋ is our own result, stated on our premises, and nothing is set beside Einstein's equations (msg_1190).

**Tools on this file and on the corrected copy** (`GR-Dec 3\project\tools`, each run as `python -I -B -X utf8`; the corrected copy is the derivation with K-1 to K-29 applied, in the scratchpad):
- `check_words.py`: this file 0 in our own sentences, 0 in names, 0 in the author's words; the corrected copy 0, 0, and 10 inside the author's quoted words (as before).
- `check_hedges.py`: 0 on this file; 0 on the corrected copy.
- `check_numbers.py` on the corrected copy: APPROX 0, CHOICE 5, VALUE 3, as K-27 states.
- `check_L.py` on both: the corrected copy REGION 2, as K-28 states, each beside the sentence that there is no difference between inside and outside L; this file REGION 3, two inside section 10's quotation of the derivation's tally line and one in this line, each beside the same words (not near them: 0).
- `check_quotations.py` on this file: it pairs quotation marks across lines and lists 10 stretches, each our own text or a quotation of a file (LAW_DERIVATION, A3.3, the derivation's own sentences in section 9.2's table), none the author's words; the one quotation of the author (msg_1223) is found word for word by caar4 (W3).

**Tokens.** Not known exactly; estimated at about 0.3 million (about 0.15 million read: the instructions, WORDS, the derivation, its scripts, the two files of the rulers across, LAW_DERIVATION's sections, Part II's Difference 1; the rest written: four scripts, their runs, this file and reasoning).

**Files.** In `TR\docs\object-geometry\reviews\`:
- `CHECK-ACTION-AT-ONCE-RULERS.md` (this file);
- `CHECK-ACTION-AT-ONCE-RULERS_work\caar1_pair.py` with `caar1_pair_output.txt`;
- `CHECK-ACTION-AT-ONCE-RULERS_work\caar2_alarm.py` with `caar2_alarm_output.txt`;
- `CHECK-ACTION-AT-ONCE-RULERS_work\caar3_rods_example.py` with `caar3_rods_example_output.txt`;
- `CHECK-ACTION-AT-ONCE-RULERS_work\caar4_corrections_quotes.py` with `caar4_corrections_quotes_output.txt`.

No other file was changed. The corrected copy of the derivation and the `check_L.py` report are in the session's scratchpad only.
