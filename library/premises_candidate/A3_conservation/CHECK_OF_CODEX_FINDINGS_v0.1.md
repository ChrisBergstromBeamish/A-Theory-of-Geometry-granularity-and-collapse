# Check of Codex's findings on CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.1.md

18 December 2026. Written by the Claude writer of version 0.1, for the lead. The object checked: Codex's reply `codex_check_v0.1/REPLY_check_math.md` (2817 lines, read whole). Each finding below gives: its place in the reply (line numbers of the reply); the finding in one line; my verdict, CONFIRMED, PARTLY or WRONG, with my own reason; and what happens to it: CORRECTED (the pair of `PAIRS_v0.1_to_v0.2.json`), NEEDS NONE, or LEFT FOR LATER (why). The exact checks are in `check_scripts_v0.1/check_codex_findings_v01.py` (run with `python -I -B -X utf8`; it printed "ALL CHECKS PASSED").

## Tally

- Findings: 150 in all: F1 to F112 (the findings that name a fault, a gap, a missing distinction or a stronger form) and T1 to T38 (Codex's verdict TRUE on 38 items labelled MATHEMATICS).
- Verdicts: CONFIRMED 139, PARTLY 11, WRONG 0.
- What happens: CORRECTED 27 (in pairs P3 to P31; P1 is the version line, P2 the lead's passage), NEEDS NONE 84, LEFT FOR LATER 39. A finding corrected in part and left for later in part is under CORRECTED (F95, F97, F111).
- Codex's own totals, which I confirm: 116 items in scope; of the 43 labelled MATHEMATICS, 38 TRUE, 4 FALSE (N17g, N27c, N28a, N48a), 1 TRUE BUT THE PROOF HAS A GAP (N21f).

This is a minimal round. Only these are corrected: the four FALSE items; the gap of N21f; clauses in DIFFERENCE lines, headings and running text that Codex found false or stronger than the mathematics, where I confirm it; hidden premises of MATHEMATICS items; the classes of the two examples against an implication, N21f and N30g; and the lead's passage (f). Findings that only name a further true distinction a DIFFERENCE line misses are LEFT FOR LATER.

## The pairs

P1 the version line. P2 the lead's passage (f), after "**What this file is.**". P3 O10. P4 O13. P5 the DIFFERENCE under S12. P6 N15d. P7 N17a. P8 N17c. P9 N17g. P10 the DIFFERENCE under S17, its (5). P11 N21f. P12 the DIFFERENCE under S23. P13 the DIFFERENCE under S25. P14 N27a. P15 N27c. P16 N28a. P17 N30g. P18 the DIFFERENCE under S30, its (6). P19 the DIFFERENCE under S37. P20 N44a. P21 N46a's heading. P22 N48a. P23 section 9, item 4. P24 section 10.1, energy (a). P25 section 10.1, momentum (a). P26 section 10.3, place 3. P27 section 10.3, place 9. P28 section 10.3, the places holding "count". P29 section 10.4, first bullet. P30 section 10.4, the clause on S17. P31 section 10.4, the last bullet.

By kind: (a) P9, P14, P15, P16, P22, P26; (b) P11; (c) P3, P4, P5, P6, P10, P12, P13, P18, P19, P20, P21, P23, P24, P25, P27, P28, P29, P30, P31; (d) P7, P8; (e) P11, P17; (f) P2; the version line P1.

---

## Section 0 of the reply (lines 72 to 84)

**F1** (l.74). O1: the relation between T and t is missing. CONFIRMED: O1 and O9 say so ("How T is joined to GEO's t: NOT STATED ON FILE"). NEEDS NONE.

**F2** (l.75). O2: the dimension of G/H cannot be established from the document, the generators being named without definitions. PARTLY: O2 does not print h₁, h₂, but cites GEO section 0, where they are defined and the dimension 12 is proved (GEO N9f). NEEDS NONE.

**F3** (l.76). The letter E names both the events and the values of entries (and a signed measure). CONFIRMED: O1 writes E = ℝ × ℝ³, O4 writes E : 𝓔 → ℝ, N11b a signed measure E. The meanings stay apart by their types. LEFT FOR LATER: notation only, no statement is false.

**F4** (l.77). O6: the work integral of PR's frame is underdefined. CONFIRMED: O6 quotes PR's prose; the path, the force along it and the domain are not given. LEFT FOR LATER: a further distinction; O6 already says the join is not stated.

**F5** (l.78). O8: the radial limit does not define the general observer A. CONFIRMED; O8 says so. NEEDS NONE.

**F6** (l.79; C1 l.2706). O10 admits a partial D_f, while item 3 evaluates f at every event. CONFIRMED: N17c asks f(T, x)·m(T, x) = 𝓜 at every (T, x), which has no value unless f is given there, for every 𝓜, zero included. CORRECTED: P3, P6, P7, P8, P23, P30.

**F7** (l.80). O12: two objects carry the symbol 𝓜. CONFIRMED; O12 and the ledger (section 12, item 16) say so. NEEDS NONE.

**F8** (l.81). O13: D6's g_hold r is a real number, Λ(p)(a) a linear map; their identification is absent. CONFIRMED: by their Lean types (`gHold : ℝ → ℝ` against `E3 →L[ℝ] ℝ`). Version 0.1's "is one form" and "one form of Λ" say more than the mathematics. CORRECTED: P4, P27.

**F9** (l.82). O14: MG's momentum formula carries UNTRACED. CONFIRMED; O14 quotes that label. NEEDS NONE.

**F10** (l.83). O15, O16: the identification of the readings with physical charge and baryon number is separate. CONFIRMED; N30l states it as not stated on file. NEEDS NONE.

**F11** (l.84). O17: the wedge has d(d − 1)/2 independent components; a component formula needs coordinates. PARTLY: true; and in checking it I found that O17 says "in ℝ³ its three entries are the cross product", where MG D3 says "its three independent entries are the cross product" (the array has nine entries, three of them independent). LEFT FOR LATER: Codex did not call the clause false; the word "independent" is to be put back in the next round (listed in the hand-back).

## Section 1, A3's row (lines 86 to 193)

**F12** (l.97 to 99). N1b says more than S1 (a heading). PARTLY: a MODEL PREMISE item asserts what the axiom asserts; S1 names the five items, and the axiom is the author's (msg_956). NEEDS NONE.

**F13** (l.102). The DIFFERENCE under S1 misses that N1b leaves out N21c (A4) while N7a includes it. CONFIRMED: N1b lists N4a, N17c, N21b with N20a, N30c; N7a adds "A4's N21c". LEFT FOR LATER: a difference of two lists, no false statement; to be made one list in a later round.

**F14** (l.111). The identification of S2 with 𝓜 presupposes which entries the arrangement has. CONFIRMED (N9d). LEFT FOR LATER: a further distinction.

**F15** (l.115 to 120). N3a says something else than S3; its DIFFERENCE misses the restriction to readings at a place, the domain of f and the choice of A. CONFIRMED. LEFT FOR LATER: further distinctions.

**F16** (l.124 to 127). N4a has no place argument. CONFIRMED; N4c and the DIFFERENCE say so. NEEDS NONE.

**F17** (l.156 to 158). N4b: the fixed-set argument also covers one entry; its free choice of E_{e₀} need not keep a binding entry negative. PARTLY: both true; N4b's setting is O4's (real values), where the item is true as stated, and it does not claim to keep a sign. LEFT FOR LATER: a further distinction.

**F18** (l.165 to 168). N4c's clause needs D_f total. CONFIRMED (as F6). CORRECTED through P8 (N17c states D_f = ℝ × ℝ³).

**F19** (l.170 to 175). The DIFFERENCE under S4 misses: an entry set empty at one moment forces 𝓜 = 0 at every moment; it does not force later sets empty; the sum needs no f; N4b does not keep a prescribed sign. CONFIRMED: by N4a, 𝓜(T) is one number; at a moment with no entries it is the empty sum 0. LEFT FOR LATER: further distinctions.

**F20** (l.184). The DIFFERENCE under S5 is right. CONFIRMED. NEEDS NONE.

**F21** (l.188 to 193). N6a and its DIFFERENCE: permitting negative readings does not identify the signed baryon reading. CONFIRMED (N30l). LEFT FOR LATER.

## Section 2 (lines 195 to 204)

**F22** (l.199 to 204). The DIFFERENCE under S7 misses the A4 difference between N1b and N7a, and N20a's role. CONFIRMED (as F13). LEFT FOR LATER.

## Section 3, item 1 (lines 206 to 490)

**F23** (l.219 to 222; C2 l.2719). N9a, a DEFINITION, adds a negative sign for binding entries. PARTLY: the sign is part of the object defined, taken from S11 ("its entry negative"); a definition may fix the class of its objects. NEEDS NONE.

**F24** (l.241). N9b: for N = 0, |𝓔| = |𝒰|, which need not be zero. CONFIRMED; N9b states the case "N = 0 and 𝒰 empty" only. NEEDS NONE.

**F25** (l.260). The DIFFERENCE under S9 misses finiteness, distinct labels, a binding predicate and a nonempty 𝒰 at N = 0. CONFIRMED. LEFT FOR LATER.

**F26** (l.266). N10a: a set excludes a repeated label, not two labels for one energy. CONFIRMED. LEFT FOR LATER: a further distinction; N10a claims nothing.

**F27** (l.271, 289). N10b presumes e₁ ∈ 𝓔; several errors can cancel. CONFIRMED; "one entry e₁" names a member of 𝓔. NEEDS NONE.

**F28** (l.342). The DIFFERENCE under S10 misses labels against the energies they represent. CONFIRMED. LEFT FOR LATER.

**F29** (l.375). N11c: zero bodies alone do not force a zero amount. CONFIRMED; N11c says "for N = 0 with no potential energy". NEEDS NONE.

**F30** (l.397). N11d: one body with E_{R_1} = yC², E_{K_1} = 0 already gives every value. CONFIRMED (a stronger form). NEEDS NONE.

**F31** (l.402). The DIFFERENCE under S11 misses that a signed measure need not be a continuum of entries, and that N11a does not carry S11's inventory. CONFIRMED. LEFT FOR LATER.

**F32** (l.438, 488 to 490). N12a (iii) does not establish that an entry has no place; the DIFFERENCE under S12 says "The clause "no entry is given a place" is N12a (iii)". CONFIRMED: a single entry given a place still meets N12a (iii) for every assignment, since the theorem holds for every assignment whatever else is attached to the entry. CORRECTED: P5.

**F33** (l.469 to 472). N12c says less: an entry without a reading, and several readings of one entry. CONFIRMED. LEFT FOR LATER.

## Section 4, item 2 (lines 492 to 600)

**F34** (l.505 to 508). N14a says less than S14. CONFIRMED. NEEDS NONE.

**F35** (l.512 to 527; C2 l.2721). N14b, labelled DEFINITION, quotes equalities and "E/ω invariant", which needs f ≠ 0 and ω_u ≠ 0 (at f = 0, E_T/ω_T = 0/0). CONFIRMED: from E_T = fE_u and ω_T = fω_u, E_T/ω_T = E_u/ω_u only where f ≠ 0 and ω_u ≠ 0. LEFT FOR LATER: the claim is OC's, quoted; the label of the item is to be reviewed with the other labels.

**F36** (l.558 to 560). N15b: at f ≠ 0 the conversion is also onto. CONFIRMED. NEEDS NONE.

**F37** (l.577 to 581). N15c: its converse holds. CONFIRMED. NEEDS NONE.

**F38** (l.591; C2 l.2723). N15d's "whether f is given at every (T, x), is not in A3F" fails for A3F as a whole, since item 3 asks it. CONFIRMED (as F6). CORRECTED: P6.

**F39** (l.600). The DIFFERENCE under S15 misses N17c's total domain at 𝓜 = 0 and N15c's converse. CONFIRMED. LEFT FOR LATER: the domain itself is corrected in N15d, N17a and N17c.

## Section 5, item 3 (lines 602 to 750)

**F40** (l.615; A l.2567). N17a allows D ⊄ D_f, where f(p)m(p) has no value; N17d to N17f need D ⊆ D_f. CONFIRMED. CORRECTED: P7.

**F41** (l.629 to 632). N17c needs f total. CONFIRMED. CORRECTED: P8.

**F42** (l.680 to 682; A l.2568). N17f's comparison is strict only on a nonempty D. PARTLY: true; the running sentence after N17f speaks of S17's "every place and every moment", that is D = ℝ × ℝ³, which is not empty. NEEDS NONE.

**F43** (l.687 to 723). N17g FALSE: its concluding sentence, "name one number at p only where a ↦ Λ(p)(a) is one to one". CONFIRMED: Λ(p)(a) = (a − a₀)²·ℓ with ℓ a nonzero linear map and g(p) = 0 has the one preimage a₀, since (a − a₀)²·ℓ = 0 exactly when a = a₀; and a₀ + 1, a₀ − 1 give the same map ℓ, so it is not one to one. The script checks three values of a₀. Parts (i) and (ii) are true. CORRECTED: P9 (and P26, the same claim in section 10.3).

**F44** (l.725; C4 l.2774). The DIFFERENCE under S17 repeats N17g's false claim. PARTLY: the DIFFERENCE under S17 holds no such clause; section 10.3, place 3, does ("that argument is one number only where a ↦ Λ(p)(a) is one to one"). CORRECTED: P26.

**F45** (l.725; C4 l.2786, 2787). "The whole sentence needs f" is too broad: the clause on the acceleration, g = Λ(m), holds no f; section 10.4's "Need f wholly: S14 and S15" is too broad too: S14's reading holds no f. CONFIRMED: N14a and N17b contain no f. CORRECTED: P10, P29.

**F46** (l.750). The DIFFERENCE under S18 is right on the printed theorem. CONFIRMED. NEEDS NONE.

## Section 6, item 4 (lines 752 to 1908)

**F47** (l.761). The DIFFERENCE under S19 is incomplete. CONFIRMED. LEFT FOR LATER.

**F48** (l.765 to 776). N20a: dependence on the present state does not ask a nonzero change; a constant force meets it. CONFIRMED: F_i(T) = Φ_i(Z(T)) holds with Φ_i constant. LEFT FOR LATER: a further distinction.

**F49** (l.801). N20c in a space of dimension 0 has no d ≠ 0. CONFIRMED. NEEDS NONE.

**F50** (l.813). The DIFFERENCE under S20 is incomplete. CONFIRMED. LEFT FOR LATER.

**F51** (l.867, 885). N21d and N21e do not use N20a. CONFIRMED; neither claims to. NEEDS NONE.

**F52** (l.890 to 917). N21f: TRUE, the proof has a gap: one example shows failure on one set, the statement is for every open set that is not an interval; the isolated-point clause needs a convention; for N = 0, P = 0 on every set. CONFIRMED: the general argument (a gap point c outside the set, p = 0 below c and w above) works for any number of parts; the script checks it on sets of two and five parts; for N = 0 the statement of version 0.1 is false, since P = 0 is the same at every moment. CORRECTED: P11.

**F53** (C2 l.2727). N21f's heading, "the moments must fill an interval", overstates. CONFIRMED: the item concerns what follows from N21b and N21c, not where moments may lie. CORRECTED: P11.

**F54** (l.953 to 962). N21g gives scalar values B′(u at i); the DIFFERENCE under S21 misses five points. CONFIRMED. LEFT FOR LATER: further distinctions; N21g's label of the step to forces as IMPORT is printed.

**F55** (l.966 to 971; A l.2576). N22a: x_ov needs ρ ≠ 0 and P₁ needs ΣP₀g ≠ 0; nonnegative odds are not asked; equal places can have different indices. CONFIRMED: N22b and N22c carry 0 < ρ < 1 and the filter, which give both denominators; nonnegativity is used by no proof; in Momentum.lean "one place" is one index of ι. LEFT FOR LATER: no MATHEMATICS item is false; the definitions may state their domains in a later round.

**F56** (l.1136). N22c: W = E_A + E_B ≠ 0 suffices; in one coordinate the moment condition says nothing. CONFIRMED (N22c is in ℝ³). NEEDS NONE.

**F57** (l.1148). The DIFFERENCE under S22 misses index against place, the denominators and that the moment is of shifts. CONFIRMED. LEFT FOR LATER.

**F58** (l.1165 to 1167; C1 l.2713). The DIFFERENCE under S23, "a second condition is needed" for every two-body option apart and every N ≥ 3, generalizes beyond N27e, N28b, N28c. CONFIRMED: where all the centres are at one place, x̄_a = X₀ and S = 0 for every odds (the script checks a case with N = 3). CORRECTED: P12.

**F59** (l.1201 to 1208). N25a TRUE; the DIFFERENCE under S25 ("what the theorems on file assume") reaches beyond the one theorem inspected. CONFIRMED: N25a reads the hypotheses of `one_condition` only. CORRECTED: P13.

**F60** (l.1217). N26a locates a result without checking it. CONFIRMED. LEFT FOR LATER.

**F61** (l.1221 to 1229). N27a: with N = 0, Σ_a 𝓔_a = 0 and X₀, X_R, X₁ are 0/0; nonnegative odds are not asked. PARTLY: the first is right (the empty sum is 0); the second is true and used by no proof of N27b to N28c. CORRECTED (the first): P14.

**F62** (l.1271 to 1357). N27c FALSE for N = 0. CONFIRMED: the statement and its proof divide by Σ_a 𝓔_a, which is 0 for N = 0; for every N ≥ 1 the algebra holds (the script checks 300 exact cases with N = 1 to 5, d = 2, 3). CORRECTED: P15.

**F63** (l.1406 to 1408). N27d: m_A = m_B already gives S = 0; equal centres also give S = 0. CONFIRMED. NEEDS NONE.

**F64** (l.1482). The DIFFERENCE under S27 misses N = 0, the weaker condition m_A = m_B, index against place, and an arbitrary removed set in N27e. CONFIRMED. LEFT FOR LATER (N = 0 is corrected in N27a).

**F65** (l.1484 to 1527). N28a FALSE for N = 0. CONFIRMED: for N = 0, M(O) is the empty sum 0 for every O, while X₀ and X_R are not defined; for N ≥ 1 and d ≥ 2 the equivalence holds. CORRECTED: P16.

**F66** (l.1531). N28b's signed area needs an orientation of the plane. CONFIRMED; "twice its signed area" is read in an oriented plane. NEEDS NONE.

**F67** (l.1842). N28c's "linear equations" are affine. CONFIRMED (harmless, as Codex says). NEEDS NONE.

**F68** (l.1908). The DIFFERENCE under S28 misses N = 0 and the difference between independence in a class and in every member. CONFIRMED. LEFT FOR LATER.

## Section 7, item 5 (lines 1910 to 2197)

**F69** (l.1928 to 1930). N30a at n = 0 has no roll; the phase of an occupied face is free. CONFIRMED. NEEDS NONE.

**F70** (l.1939). An empty relation Occurs makes Cons5 hold. CONFIRMED. NEEDS NONE.

**F71** (l.2075). N30g holds for a class: two positive shares adding to one and two different readings. CONFIRMED, and wider: by N30d, every input with two passing occupied faces j ≠ k (normalized or not) and every q with q_j ≠ q_k has a roll that changes wtotal (the script checks 300 random cases, none fails). CORRECTED: P17 (proof gate (e)).

**F72** (l.2129). N30h: restricted to normalized inputs, a constant reading is kept. CONFIRMED. NEEDS NONE: N30h states every input.

**F73** (l.2146, 2238; C1 l.2709, C2 l.2731). N30j and N33c are labelled NOT FIXED while REF says SET BY A PREMISE. PARTLY: OC X-12 says NOT FIXED, which meets the label's rule ("a file says it is not fixed"), and the item quotes both and says the files differ. LEFT FOR LATER: the labels of this file have no place for files that differ; for the lead.

**F74** (l.2153; C2 l.2733). N30k: `Roll` is defined here; its retirement concerns its use for the author's model. CONFIRMED. LEFT FOR LATER: a label question, no false statement.

**F75** (l.2160). N30l: Q = ne/3 where the relation applies. CONFIRMED. NEEDS NONE.

**F76** (l.2164 to 2178; C2 l.2735). N30m: a bound with model inputs, not a raw registration. CONFIRMED; the item quotes SRO's "IMPORT where the Monte Carlo efficiency 0.264 ... enter". NEEDS NONE.

**F77** (l.2190). The DIFFERENCE under S30, its (2): N30c and N30e have different domains, and N30h needs unnormalized inputs. PARTLY: true; the clause "at each input b where RollsOccurAt holds (N30e); the reading at every input is degenerate (N30h)" says this. NEEDS NONE.

**F78** (l.2194; C1 l.2711). The DIFFERENCE under S30, its (6), "Energy and momentum kept in each single event are observed at source", exceeds the measurements. CONFIRMED: what was registered is the timing of the recoil electron and the scattered quantum (N46a) and a directional excess (N46b); SRO itself says "energies are not measured calorimetrically event by event in these papers". CORRECTED: P18.

**F79** (l.2197). The DIFFERENCE under S30 misses empty relations, zero faces and the missing link from the charge label to q_j. CONFIRMED. LEFT FOR LATER.

## Section 8, the author's sentences (lines 2199 to 2553)

**F80** (l.2208). The DIFFERENCE under S31 is right. CONFIRMED. NEEDS NONE.

**F81** (l.2215 to 2217). N32a: a constant total does not exclude changes that cancel, (0, 0) and (a, −a). CONFIRMED: both families have the total 0 for every real a. LEFT FOR LATER: a further distinction; for the lead, since "we can't create or destroy energy" may say more than a constant total.

**F82** (l.2221 to 2240). N33a, N33b, N33c and the DIFFERENCE under S33 are incomplete. CONFIRMED. LEFT FOR LATER.

**F83** (l.2263 to 2270). N34b's DIFFERENCE should tell whole outcomes from whole inputs. CONFIRMED. LEFT FOR LATER.

**F84** (l.2289 to 2298). N35a, N35b and the DIFFERENCE under S35 are incomplete. CONFIRMED. LEFT FOR LATER.

**F85** (l.2303 to 2307). N36a: A4 plays no role. CONFIRMED; nothing claims it does. NEEDS NONE.

**F86** (l.2311 to 2331; A l.2590). N37b concerns an input's shares; S37's odds are joined to them by nothing printed; the DIFFERENCE under S37 says "not from the odds adding to one (N37b)". CONFIRMED. CORRECTED: P19.

**F87** (l.2338 to 2340). The DIFFERENCE under S38 is incomplete. CONFIRMED. LEFT FOR LATER.

**F88** (l.2346 to 2357). N39a. CONFIRMED. NEEDS NONE.

**F89** (l.2381 to 2384). N40b: invariance under assignment gives no information on how rest energy is encoded. CONFIRMED. LEFT FOR LATER.

**F90** (l.2400). The DIFFERENCE under S41 is incomplete. CONFIRMED. LEFT FOR LATER.

**F91** (l.2406 to 2409). N42a and the DIFFERENCE under S42 are incomplete. CONFIRMED. LEFT FOR LATER.

**F92** (l.2418). The DIFFERENCE under S43 is right. CONFIRMED. NEEDS NONE.

**F93** (l.2422 to 2427). N44a reads the f of "f dot dr" as a force: an interpretation, stated as fact in a DEFINITION. CONFIRMED: no file read here gives the formula of his phrase; and PR line 150 writes "the integral of f · dr" as "I = ∫ g·dr/(C²f) = ∫ w·dr/C²", which holds the clock rate f (a fact I found while checking; it is in the hand-back, not in the pairs). CORRECTED: P20, P31.

**F94** (l.2434 to 2438). N45a. CONFIRMED. NEEDS NONE.

**F95** (l.2442 to 2456; C2 l.2739). N46a's heading, "energy and momentum kept in each single event", exceeds the registered timing; and the item reports a 1950 experiment under the author's words on the 1925 experiments. CONFIRMED (both). CORRECTED (the heading): P21. LEFT FOR LATER (the years): S46's DIFFERENCE is to say so.

**F96** (l.2460 to 2484). N46b, its numbers. CONFIRMED. NEEDS NONE.

**F97** (l.2488 to 2504). N46c's rates are approximate; the DIFFERENCE under S46 conflicts with N46a and section 10.1 and misses the 25 years. CONFIRMED. CORRECTED in part: P21, P24, P25. LEFT FOR LATER: the years and the approximate rates in the DIFFERENCE.

**F98** (l.2513). The DIFFERENCE under S47 is right. CONFIRMED. NEEDS NONE.

**F99** (l.2515 to 2553). N48a FALSE: it inherits N = 0 from N27c and N28a, and cites N25a for hypotheses N25a did not inspect; N28b's balance Σ_a 𝓔_a(p_{a+1} − p_a) = 0 is Σ_a 𝓔_a p_{a+1} = Σ_a 𝓔_a p_a: in the two kept options the places of the bodies times their amounts have one sum. CONFIRMED (the script prints both sides for the triangle of N28b). CORRECTED: P22.

## Section A of the reply, hidden premises (lines 2555 to 2610)

Rows already in F17, F27, F40, F42, F43, F52, F54, F55, F62, F65, F66, F83, F86, F89, F99 are not repeated.

**F100** (l.2594 to 2610, and the row N11c, l.2563). The Uses lines leave out objects (O5 for N11c, O9 for N12c, O6 for N3a, and others). CONFIRMED. LEFT FOR LATER: traceability only; Codex says they change no identity.

**F101** (l.2564). N12a, N12b: the division at C = 0. CONFIRMED; both conventions are stated (O5). NEEDS NONE.

**F102** (l.2565). N12b needs a signed measure with finite values. CONFIRMED; N11b states it. NEEDS NONE.

**F103** (l.2577). N22c needs a direction independent of x_ov − X₀; ℝ³ supplies it. CONFIRMED. NEEDS NONE.

**F104** (l.2578). N23a inherits N22c's hypotheses. CONFIRMED. NEEDS NONE.

**F105** (l.2579). N25a: the external inventory is named only. CONFIRMED. NEEDS NONE.

**F106** (l.2586). N30e, N35a, N36a need every eligible roll to occur (UNTRACED). CONFIRMED; stated in N30b, N30e and section 10.2. NEEDS NONE.

## Sections B and C of the reply (lines 2612 to 2814)

**F107** (l.2645). Under N4a, an empty entry set at one moment gives 𝓜 = 0 at every moment. CONFIRMED (as F19). LEFT FOR LATER.

**F108** (l.2670 to 2672). Equal readings on eligible faces do not give the face condition for an unnormalized input (one face, q₁ = 1, b = 2e₁: total 4). CONFIRMED; no item claims it. NEEDS NONE.

**F109** (l.2674 to 2698). The numbers of the observations stay at their printed precision; the rates of N46c are approximate. CONFIRMED; every number is copied as printed. NEEDS NONE.

**F110** (l.2782). The list of places holding "count" is not complete if read as every repetition. CONFIRMED: the row quoted at the head of section 1, DIFFERENCE lines and section 10.1 repeat the word. CORRECTED: P28.

**F111** (l.2784 to 2793). Section 10.4: a reading at a place needs no f; the acceleration relation needs no f; values supplied in one observer's units need no f; a zero rate differs from an undefined one; N17c needs f defined at 𝓜 = 0 too. PARTLY: the first, second and last are CORRECTED in part (P29, P30); the rate's two cases are already told apart in 10.4 ("Where f is not given, or is zero"); the third is how version 0.1 already words "only through the units". LEFT FOR LATER in part: a closer wording of the bullet on units.

**F112** (l.2795 to 2814). No item derives the conservation axiom. CONFIRMED: every MATHEMATICS item either takes a model premise as a hypothesis or proves an identity. NEEDS NONE.

## Codex's verdicts TRUE (38 items)

Each was re-read step by step against its printed proof; the items marked (s) are also checked by the script. All CONFIRMED.

| No. | Item | Disposition |
|---|---|---|
| T1 | N4b | NEEDS NONE |
| T2 | N9b | NEEDS NONE |
| T3 | N10b | NEEDS NONE |
| T4 | N10c | NEEDS NONE |
| T5 | N10d | NEEDS NONE |
| T6 | N11c | NEEDS NONE |
| T7 | N11d | NEEDS NONE |
| T8 | N12a | NEEDS NONE (its DIFFERENCE is F32) |
| T9 | N12b | NEEDS NONE |
| T10 | N15b | NEEDS NONE |
| T11 | N15c | NEEDS NONE |
| T12 | N17d | NEEDS NONE (domain: F40) |
| T13 | N17e | NEEDS NONE (domain: F40) |
| T14 | N17f | NEEDS NONE (domain: F40) |
| T15 | N18a | NEEDS NONE |
| T16 | N20c | NEEDS NONE |
| T17 | N21d | NEEDS NONE |
| T18 | N21e | NEEDS NONE |
| T19 | N21g | NEEDS NONE |
| T20 | N22b (s) | NEEDS NONE |
| T21 | N22c (s) | NEEDS NONE |
| T22 | N23a | NEEDS NONE (its DIFFERENCE is F58) |
| T23 | N25a | NEEDS NONE (its DIFFERENCE is F59) |
| T24 | N27b (s) | NEEDS NONE |
| T25 | N27d | NEEDS NONE |
| T26 | N27e | NEEDS NONE |
| T27 | N28b (s) | NEEDS NONE |
| T28 | N28c | NEEDS NONE |
| T29 | N30d | NEEDS NONE |
| T30 | N30e | NEEDS NONE |
| T31 | N30f | NEEDS NONE |
| T32 | N30g (s) | CORRECTED, P17: the class of its example against the implication (F71) |
| T33 | N30h | NEEDS NONE |
| T34 | N34b | NEEDS NONE |
| T35 | N35a | NEEDS NONE |
| T36 | N36a | NEEDS NONE |
| T37 | N37b | NEEDS NONE (its DIFFERENCE is F86) |
| T38 | N40b | NEEDS NONE |

## Findings left for later, in groups

- Further distinctions a DIFFERENCE line misses: F13, F14, F15, F19, F21, F22, F25, F28, F31, F39, F47, F50, F54, F57, F60, F64, F68, F79, F82, F83, F84, F87, F89, F90, F91, F107; the years in F95 and F97.
- Distinctions inside items that claim nothing false: F4, F17, F26, F33, F48, F55, F81, F111 (in part).
- Labels and notation: F3, F11 (a slip of the writer, "three entries" for "three independent entries"), F35 (N14b, a DEFINITION quoting an invariance claim), F73 (N30j, N33c: files that differ), F74 (N30k), F100 (Uses lines).

*Written by Claude (writer of the conservation premise, 18 December 2026).*
