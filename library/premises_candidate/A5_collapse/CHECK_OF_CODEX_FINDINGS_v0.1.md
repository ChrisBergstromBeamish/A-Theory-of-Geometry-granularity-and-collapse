# Check of Codex's findings on the Collapse document, version 0.1

18 December 2026. A Claude helper checked every finding of Codex's reply `codex_check_v0.1/REPLY_check_math.md` (run `collapse_v01_check_math`, 1975 lines, read whole) against `COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.1.md`. Each verdict rests on a proof, an example, or the script `check_scripts_v0.1/check_v01_findings.py` (run with `python -I -B -X utf8`, the message file msg_46 as its argument; it printed 33 lines "PASS" and "ALL CHECKS PASSED"). The corrections are the pairs of `PAIRS_v0.1_to_v0.2.json` (numbered P1 to P50 in their order); version 0.1 is not changed.

**Tally.** 101 findings: CONFIRMED 89, PARTLY 9, WRONG 3. Outcomes: CORRECTED 53, NEEDS NONE 32, LEFT FOR LATER 16. (A finding with a part corrected and a part left for later is listed as CORRECTED; the part left is named in its line and in the list at the end.) Codex's 24 TRUE verdicts were re-read against the printed proofs and agree (F100).

Codex's own totals: 89 items; of the 33 labelled MATHEMATICS, 24 TRUE, 4 FALSE (N2a, N19b, N19d, N20b), 5 TRUE BUT THE PROOF HAS A GAP (N1f, N2g, N8b, N11b, N19c).

---

## Section 0 (reply lines 20 to 87)

**F1.** Reply line 80. The coordinate order of E (time first) differs from X = (x, y, z, s), and N17a writes t where section 0 has s = ct. Verdict: CONFIRMED (a point of notation; GEO N1b names t, or s = ct, a coordinate of E, so no statement is false). Outcome: LEFT FOR LATER (notation).

**F2.** Reply line 81. The letter s names a coordinate and a whole step. Verdict: CONFIRMED (both uses stand in section 0). Outcome: LEFT FOR LATER (notation).

**F3.** Reply line 82, and C1 line 1912. The exceptions for the letter o omit N11a and N11b. Verdict: WRONG. Section 0 names "N1e, N1f and S11"; N11a to N11c are the items under S11. Outcome: NEEDS NONE.

**F4.** Reply line 83. No value set W_i, or value set of a dimension, is said to be nonempty; this matters for N19b. Verdict: CONFIRMED (the script's case [[2, 2, 0]] has two dimensions with two values each and no configuration). Outcome: CORRECTED (P30, P31).

**F5.** Reply line 84. F carries no order, successor or tie to real time. Verdict: CONFIRMED; N3e says so. Outcome: CORRECTED where an item reads an order (N15a, P27); elsewhere "t + 1" and "earlier" are the files' words in quotations.

**F6.** Reply line 85. A pairing is any map A; the finite packet formula is one class of pairings. Verdict: CONFIRMED; section 0 already gives both. Outcome: NEEDS NONE.

**F7.** Reply line 86. The mask m_o and the test passes are tied only in words; the comparisons of the two forms of the odds need m_o = 1 exactly when passes(o). Verdict: CONFIRMED. Outcome: CORRECTED (P14, in N6c's application).

**F8.** Reply line 87. τ names the turn factors (P2) and the tick (N3d). Verdict: CONFIRMED. Outcome: LEFT FOR LATER (notation).

## Section 1 (S1 to S4)

**F9.** Reply lines 106 to 109; C1 line 1894; B1 line 1836. N1b says what holds "at every collapse" and does not say that a collapse takes place; the S1 DIFFERENCE line reads it as occurrence. Verdict: CONFIRMED: a setting with no collapse meets every statement of the form "at every collapse …". Outcome: CORRECTED (P3).

**F10.** Reply line 209. The S1 DIFFERENCE line says N1d holds for every finite O, but N1d has no set O. Verdict: PARTLY: the clause is true (N1d is about h on [0, 1] and holds whatever O is); it is not false. Outcome: NEEDS NONE.

**F11.** Reply lines 170, 175 to 191, 209; A line 1790; C3 line 1943. N1f's proof cites P2 M3a and M5a without printing them (N1e uses the same sum), and the S1 DIFFERENCE line treats the zero-step calculation as checkable here. Verdict: CONFIRMED: the proof needs M1 (paths), M3a (the empty product), M4 (the number of turns of a path with no step) and M5a (the sum), none printed. Outcome: CORRECTED (P2: the four definitions and the convention on powers 0 printed word for word with their lines, and the proof step written out, ι empty and τ_i = 0 included).

**F12.** Reply lines 217 to 242; C1 line 1893; C3 line 1939; A line 1791; B1 line 1840. N2a is FALSE as written: without Q_pass > 0 the odds are not defined. Verdict: CONFIRMED: O = {a}, passes(a) false, b_a = 1 gives Q_pass = 0 (script, "N2a"). Outcome: CORRECTED (P4; P15 and P16 bring N7a's proof and the S7 DIFFERENCE line in line with it).

**F13.** Reply lines 275 to 279; C1 line 1895; A line 1792; B1 line 1841. N2b's heading says "raises"; the factor is 1/s ≥ 1, equal to 1 when s = 1, and an odds 0 stays 0. Verdict: CONFIRMED: P = (1, 0), K = {1} gives s = 1 and Q = P (script, "N2b"). Outcome: CORRECTED (P5).

**F14.** Reply line 285. N2c does not say how the packet before step k relates to the configuration cfg_k. Verdict: CONFIRMED (N2c names the pairing A_k "of the packet before step k" and nothing more). Outcome: LEFT FOR LATER (no file on disk states it; it touches X-20, N16e). N2g no longer leans on it (P6).

**F15.** Reply line 338; B1 line 1842. N2f's proof works in every finite number of place dimensions. Verdict: CONFIRMED (the proof uses only that all norms of a finite-dimensional space give the same bounded sets). Outcome: LEFT FOR LATER (a wider setting, no fault).

**F16.** Reply lines 344 to 398; A line 1793; C3 line 1943. N2g has a gap: that a step keeps the shares, wave vectors and frequencies, so that the pairing is the same before every step, is asserted without the relation of N2c's packets. Verdict: CONFIRMED: N2c leaves the packets' relation open; the non-implication holds once the same pairing is given at every k, which N2c allows. Outcome: CORRECTED (P6, P7: the pairings are given data; the keeping of the shares is stated with its condition and proof; and, by the proof gate, the class for which every step passing does not give NEAREST is stated and proved, "(v0.2, added while checking Codex's findings; not in Codex's reply)", with the two-mode example kept as a toy calculation; script "N2g class").

**F17.** Reply line 411. N2i says a length on G/H "needs a metric", more than the mathematics gives. Verdict: PARTLY: true if "metric" means a distance, more than shown if it means a metric of GEO's kind (GEO N15c). Outcome: CORRECTED (P8).

**F18.** Reply line 418. η_max and 𝒜_a are not defined in the document. Verdict: CONFIRMED; they appear only inside quotations in a NOT FIXED item. Outcome: NEEDS NONE.

**F19.** Reply line 423; C1 line 1896; B2 line 1876. The S2 DIFFERENCE line says a floor is "not taken up here", but N2f proves a positive least passing length for each pairing it covers (no floor common to all packets). Verdict: CONFIRMED. Outcome: CORRECTED (P9). The limit c·t_η → 0 as Ω_Δ grows (B2) is LEFT FOR LATER (a further result).

**F20.** Reply line 423. The S2 DIFFERENCE line misses the undefined odds of N2a, the strict increase of N2b, the hypothesis |A(0, 0)| = 1 of N2f, and the packets of N2g. Verdict: PARTLY: the first, second and fourth are corrected at their items (P4, P5, P6); the line's clause on N2f says only that a least passing step exists, which holds without |A(0, 0)| = 1 (positivity is not claimed there). Outcome: NEEDS NONE beyond those pairs.

**F21.** Reply lines 433 to 441, 477; C1 line 1897. The type of the event allows a change at every frame and requires none (the identity map is of the type); the S3 and S12 DIFFERENCE lines do not say so. Verdict: CONFIRMED. Outcome: CORRECTED (P10, P22).

**F22.** Reply line 477. A sequence of collapses k = 0, 1, 2, … does not give a collapse at every moment; the S3 DIFFERENCE line said the first reading "is carried only as" that sequence. Verdict: CONFIRMED: the sequence ties no collapse to any moment. Outcome: CORRECTED (P10).

**F23.** Reply line 477. The S3 DIFFERENCE line's "not |Choice|^{|F|}" needs N3c's condition. Verdict: CONFIRMED (with |Choice| = 1 or |F| = 1, or without distinct values, the two numbers can agree). Outcome: CORRECTED (P10).

**F24.** Reply line 477. "t is one of the four coordinates of E" should also name s = ct. Verdict: WRONG: GEO N1b names "t (or s = ct …) and x, y, z" the coordinates of E; the clause is true. Outcome: NEEDS NONE.

**F25.** Reply line 465. N3d has no successor on F. Verdict: CONFIRMED; N3e states it. Outcome: NEEDS NONE.

**F26.** Reply lines 488, 493, 511. Read literally, the S4 DIFFERENCE line "no item … gives any of it mathematics" conflicts with the example maps of N15a and N20b. Verdict: PARTLY: the line means the collapse's own maps; the examples are maps of the type, not the collapse's. Outcome: CORRECTED (P11, a qualifying sentence).

**F27.** Reply line 488. With one label in Choice, N1b fixes the drawn label. Verdict: CONFIRMED; it follows from the premise and is no construction of the draw. Outcome: NEEDS NONE.

## Section 2 (S5 to S7)

**F28.** Reply line 534. The S5 DIFFERENCE line calls Q_pass > 0 "the premise of occurrence"; it is weaker than N1b, and a normalization draws nothing. Verdict: CONFIRMED (Q_pass > 0 is Choice ≠ ∅, one part of N1b). Outcome: CORRECTED (P12).

**F29.** Reply line 530. N5a does not use that the drawn label is unique. Verdict: CONFIRMED. Outcome: NEEDS NONE.

**F30.** Reply line 549; A line 1794. N6b (iii) needs the other quantities held fixed while w_i varies. Verdict: CONFIRMED (R is defined from the other options, and p_i must stay fixed). Outcome: CORRECTED (P13).

**F31.** Reply lines 577, 605; A line 1795; B1 line 1846. N6c's application needs one option set, the same passing set (m_o = 1 exactly when passes(o)), and positive denominators. Verdict: CONFIRMED: N6c's hypotheses Σ_K a > 0 and Σ_K v > 0 are Q_pass > 0 and Z > 0 with K the passing options. Outcome: CORRECTED (P14).

**F32.** Reply line 605. The die of S6 has 100 sides, three named missing (2, 6, 7), so 97 at most remain; the unnamed missing sides leave the number open. Verdict: CONFIRMED (100 − 3 = 97). Outcome: NEEDS NONE (the DIFFERENCE line says no item uses those numbers).

**F33.** Reply line 605. The S6 DIFFERENCE line overstates the Geometry's role. Verdict: WRONG: the line reports what OC says, with OC's words quoted ("their factors p_i and w_i are held by the Geometry, GEO-X-19"). Outcome: NEEDS NONE.

**F34.** Reply lines 613, 625. N7a's use of N2a needs Q_pass > 0, which N1b gives; the S7 DIFFERENCE line misses this and the open tie of the test to Granularity. Verdict: CONFIRMED for the first: after P4, N2a asks for Q_pass > 0, which N1b gives by N1c (i). Outcome: CORRECTED (P15, P16). The tie of the test (N1h, N2j) in that line: LEFT FOR LATER (a further distinction).

## Section 3 (S8 to S11)

**F35.** Reply lines 643 to 669; A line 1796; C3 line 1943. N8b's proof is only a reference to GEO N11d. Verdict: CONFIRMED. Outcome: CORRECTED (P17: GEO N11d, its consequence on line 222, N9c, N9d and N11b (i) printed word for word with their lines, and the case analysis of the nine elements and the lift step written out; it agrees with Codex's table of the nine elements).

**F36.** Reply line 673. The S8 DIFFERENCE line could set the endpoint statement of N8b apart from a move in one factor alone (N19d). Verdict: CONFIRMED (a true further distinction). Outcome: LEFT FOR LATER.

**F37.** Reply lines 684, 686. A missing derivation, an adopted premise and a proof that no derivation exists are three different things; N9a claims only the first. Verdict: CONFIRMED (no clause of N9a or the S9 DIFFERENCE line claims unprovability). Outcome: LEFT FOR LATER (a further distinction).

**F38.** Reply line 686. The stronger statement on file (PR line 69) cannot be checked here. Verdict: CONFIRMED; the line cites PR as on file and does not prove it. Outcome: NEEDS NONE.

**F39.** Reply line 694. "The frame that moves with the particle" is no mathematical object. Verdict: CONFIRMED; N10a is a MODEL PREMISE quoted from REG. Outcome: NEEDS NONE.

**F40.** Reply line 706. The S10 DIFFERENCE line says that for a particle at rest in the observer's frame the two frames are one; no item shows it. Verdict: CONFIRMED. Outcome: CORRECTED (P18: the clause is deleted).

**F41.** Reply line 714. N11a rests on P2's sum, not printed. Verdict: CONFIRMED. Outcome: NEEDS NONE beyond P2, which prints it.

**F42.** Reply lines 721 to 737; A lines 1797, 1798; B1 line 1848; C3 line 1943. N11b's proof is only references; "twelve real numbers name … continuously" needs "one to one": without it the claim fails. Verdict: CONFIRMED. Own reason for the second part: (Y_S, Y_C, φ) ↦ π(exp Y_S, exp Y_C, e^{iφ}) maps ℝ³ × ℝ⁸ × ℝ continuously onto G/H, because every A ∈ SU(n) is V·diag(e^{iθ_1}, …, e^{iθ_n})·V⁻¹ with V unitary and θ_1 + … + θ_n = 0 (GEO N9g's proof), so A = exp(V·diag(iθ_1, …, iθ_n)·V⁻¹), an exponential of an element of su(n); such a map is not one to one. Outcome: CORRECTED (P19: "one to one" written into the statement; P20: GEO N3b, N9e, N9g and N5c printed word for word with their lines, and the steps written out). The surjection itself is not added to the document.

**F43.** Reply line 748; C1 line 1899. The S11 DIFFERENCE line gives the Level 2 statement as N11b, which is stated for Level 3. Verdict: CONFIRMED (it is N1f with Ω as in Level 2). Outcome: CORRECTED (P21).

**F44.** Reply line 748. The obstruction for G/H alone does not show that sixteen numbers cannot name the points of E × G/H everywhere; the line said they cannot. Verdict: CONFIRMED: N11b's argument uses that G/H is compact, and E × G/H is not compact; no proof on file settles the case of sixteen numbers. Outcome: CORRECTED (P21: "not shown here").

**F45.** Reply line 748. The line does not set coordinates (one to one) apart from parametrizations that are not one to one. Verdict: CONFIRMED (as F42). Outcome: CORRECTED (P19, P21).

## Section 4 (S12 to S16)

**F46.** Reply line 797; C1 line 1900. The centre is a point of ℝ³, not an event of E; the S12 DIFFERENCE line called it "a place of E". Verdict: PARTLY: "place" names the ℝ³ part, so the clause is not false, but it is loose. Outcome: CORRECTED (P23).

**F47.** Reply line 797. The S12 DIFFERENCE line equates "collapse at t+1, t−1" with one T and one label, which allows changes and requires none. Verdict: CONFIRMED (as F21). Outcome: CORRECTED (P22).

**F48.** Reply lines 805, 857 to 860; C1 line 1901; C3 line 1945. The author's message prints 0.52 for the third line and 0.52 again for the centre; 1.52 is the memory note's reading, not his print. Verdict: CONFIRMED: msg_46 holds "(0,0,0.52,1)" and "(0,0,0.52)" and no "1.52" (script, "N13b"). Outcome: CORRECTED (P24: what he printed, twice; the other reading as the memory note's; no decision).

**F49.** Reply line 862. The S13 DIFFERENCE line gives the changes under reading (ii) only. Verdict: CONFIRMED: it leans toward the reading he did not print; the changes under (i) are 0.44, 0.5, −0.48 (script, "N13a"). Outcome: CORRECTED (P25). The deviations from 0.5 (up to 0.98 under (i)) are not added: LEFT FOR LATER.

**F50.** Reply line 862. The example shows changes at three times, no universal result. Verdict: CONFIRMED; the line claims none. Outcome: NEEDS NONE.

**F51.** Reply lines 879 to 894; B1 line 1851. N14a is for one change d and one change −d; with more changes the balance needs only that the changes at each reading add to zero, and pairwise matching does not follow; the S14 DIFFERENCE line states the necessity without the restriction. Verdict: CONFIRMED: d, −d/2, −d/2 at one reading balance with no pair matching (script, "S14"). Outcome: CORRECTED (P26, the restriction). The general condition for several changes: LEFT FOR LATER (a further result).

**F52.** Reply line 894. The domain of S17 is a family of sets and does not show that every place belongs to the event. Verdict: PARTLY: the S14 line only names the domain as the meaning of "everywhere" and claims nothing of its extent. Outcome: NEEDS NONE.

**F53.** Reply lines 902, 920; A line 1800; C1 line 1898. N15a's "earlier than T" needs an order that F does not have. Verdict: CONFIRMED (N3e). Outcome: CORRECTED (P27: the statement is for every frame; "earlier" is the files' reading).

**F54.** Reply line 907. N15a needs two distinct values, which its statement asks for. Verdict: CONFIRMED. Outcome: NEEDS NONE.

**F55.** Reply line 920. "Ten seconds" has no conversion to a frame of F. Verdict: CONFIRMED (a true further distinction). Outcome: LEFT FOR LATER.

**F56.** Reply lines 1007 to 1016; B2 line 1877. N16c admits a stronger exact result for free phases, min |A| = max(0, 2·max_j r_j − 1), not attained in general by phases tied to one step. Verdict: CONFIRMED (the vectors r_j e^{iθ_j} close into a polygon exactly when no length exceeds the sum of the others, that is max_j r_j ≤ 1/2; above it, opposing all others gives 2·max_j r_j − 1). Outcome: LEFT FOR LATER (a new result).

**F57.** Reply lines 1024 to 1027, 1036; C1 line 1902. At η > 0 a nonzero pairing passes; the test is a forward step, not a comparison with both neighbours; A(−x, −t) is the conjugate of A(x, t). Verdict: CONFIRMED. Outcome: CORRECTED for η > 0 (P28); the forward test against the two neighbours and the conjugate identity: LEFT FOR LATER.

**F58.** Reply line 1036. The S16 DIFFERENCE line says N16c tells "when that is possible at all"; N16c gives only two cases in which it is impossible. Verdict: CONFIRMED. Outcome: CORRECTED (P28).

## Section 5 (S17 to S21)

**F59.** Reply lines 1046 to 1051. N17a uses t for E's time coordinate and admits B_P(t) = ∅. Verdict: CONFIRMED; it is a definition, and both are allowed. Outcome: NEEDS NONE.

**F60.** Reply line 1074. Indexing by observers does not make the sets differ; a region at each t need not be nonempty; the particle restriction is missing. Verdict: PARTLY: the line says "one set for each observer P", which is the indexing, and quotes OC's reading; no clause is false. Outcome: NEEDS NONE (the particle restriction: LEFT FOR LATER, listed under F60 at the end).

**F61.** Reply line 1055. No relation joins the 2 December blocks to both parts of E × G/H. Verdict: CONFIRMED; section 9, item 1 says so. Outcome: NEEDS NONE.

**F62.** Reply line 1113. The S18 DIFFERENCE line's "the test comes before the odds" gives no order in time and no list of standing waves. Verdict: CONFIRMED: the test enters the definition of the odds; no item orders them in time. Outcome: CORRECTED (P29).

**F63.** Reply lines 1128 to 1156; C1 line 1903; C3 line 1940; A line 1802; B1 line 1856. N19b (ii) is FALSE on an empty set of configurations; with configurations present, the two classes differ exactly when some block has two dimensions with at least two values each. Verdict: CONFIRMED, both parts: the empty case has one map, of both kinds; the characterization holds (proof in P31, both directions; script "N19b" on ten small cases, empty sets and blocks without dimensions included). Outcome: CORRECTED (P30, P31; the "exactly when" marked as from Codex's reply; the proof of the converse marked as added).

**F64.** Reply lines 1162 to 1181; A lines 1803, 1804; C1 line 1904; C3 line 1943. N19c's proof uses constant maps for any family; its last sentence says both classes "reach exactly Cand", while the constant maps produce every configuration. Verdict: CONFIRMED: the family {identity} on {0, 1} meets the hypothesis for Cand = {0, 1} and holds no constant map (script, "N19c"); and with Cand = {0} the constant maps produce 1 as well. Outcome: CORRECTED (P32, P33: the hypothesis gives the candidates reached; the application to the two classes keeps the constant maps, with its condition: an input exists and every candidate is a configuration).

**F65.** Reply lines 1188 to 1242; C1 line 1905; C3 line 1941; A line 1805; B1 line 1858. N19d (i) is FALSE for k_S = I₂, which changes nothing; (ii) is true. Verdict: CONFIRMED: k_S·S′ = S′ exactly when k_S = I₂; (ii) rechecked (script, "N19d"). Outcome: CORRECTED (P34, P35).

**F66.** Reply line 1253. The S19 DIFFERENCE line says "not conversely" without condition, and "reach exactly the candidates" without the restriction to candidates. Verdict: CONFIRMED. Outcome: CORRECTED (P36).

**F67.** Reply lines 1268 to 1327; A lines 1806, 1807; C1 line 1906; C3 line 1942; B1 line 1859. N20b is FALSE as written: the marginals do not give the 3/8, which needs the two separate draws independent; the fixed T and z are what make o the only varying input. Verdict: CONFIRMED: with the same marginals, P(+, +) = 1/2, P(+, −) = P(−, +) = 1/4, P(−, −) = 0 gives a mixed outcome 1/2 (script, "N20b"). Outcome: CORRECTED (P37: independence stated; the role of fixed T and z stated, from Codex's reply; the class for which independent draws differ from the joint outcome stated and proved, marked as added; 3/8 kept as a toy calculation with Codex's other distribution beside it).

**F68.** Reply line 1327. With T and z fixed, the outcome is a function of o even without SEPARATE. Verdict: CONFIRMED (any map of the type of N3a with T and z fixed depends on o only). Outcome: LEFT FOR LATER (N20b's "Under N20a" is not false).

**F69.** Reply line 1338. The S20 DIFFERENCE line misses independence and the fixed T and z. Verdict: CONFIRMED. Outcome: CORRECTED (P38).

**F70.** Reply line 1346. Overlap and the domain of ψ_X are not defined. Verdict: CONFIRMED; N21a is NOT FIXED and quotes OC. Outcome: NEEDS NONE.

**F71.** Reply lines 1368 to 1370; A line 1808; C1 line 1907. N21b's last sentence says "unequally"; it must mean ratios that are not all equal. Verdict: CONFIRMED: factors (1, 2) changed to (2, 4) change by unequal amounts and keep the odds (1/3, 2/3) (script, "N21b"). Outcome: CORRECTED (P39).

**F72.** Reply line 1381. The S21 DIFFERENCE line drops the fixed mask and shares and the unequal ratios. Verdict: CONFIRMED. Outcome: CORRECTED (P40).

## Section 6 (S22)

**F73.** Reply line 1391; A line 1809; C1 line 1908. Section 0 types passes on the options O; N22a uses passes on modes j. Verdict: CONFIRMED. Outcome: CORRECTED (P41: a test on the modes, as OC writes it).

**F74.** Reply line 1396; line 1760. A normalized b needs a nonempty set of modes. Verdict: CONFIRMED (an empty sum is 0 ≠ 1). Outcome: CORRECTED (P50, in section 9, item 1).

**F75.** Reply lines 1400, 1810. N22b's totals need normalized outcomes. Verdict: CONFIRMED (wtotal is defined in N22a for normalized vectors). Outcome: CORRECTED (P42).

**F76.** Reply line 1403. The statement named in msg_956's quotation is given only by its place. Verdict: CONFIRMED; S22's note says so. Outcome: NEEDS NONE.

**F77.** Reply line 1428. In the roll setting, every roll keeps a total exactly when every passing occupied mode carries the input's total. Verdict: CONFIRMED (proof in P43: a roll has one share 1, at a passing occupied mode, and each such mode has its roll e_j). Outcome: CORRECTED (used as N22d's class, P43, marked as from Codex's reply).

**F78.** Reply line 1454; B1 line 1862. N22d's example belongs to the class of two positive shares with different readings, whose average lies strictly between them. Verdict: CONFIRMED (script, "N22d class", three cases). Outcome: CORRECTED (P43: the class stated and proved, the example kept as a toy calculation).

**F79.** Reply line 1479. N22e's heading "needs no premise" means "needs no N22b"; the definitions of N22a are still used. Verdict: CONFIRMED. Outcome: CORRECTED (P44).

**F80.** Reply line 1497. N22c needs ROLLS-OCCUR as well as conservation; the S22 DIFFERENCE line says "with it". Verdict: PARTLY: "it" was N22b, which holds both; the line is made explicit. Outcome: CORRECTED (P45).

**F81.** Reply line 1497. The quotation of msg_956 has an omitted antecedent; the angular momentum comparison is outside the proof. Verdict: CONFIRMED; both are said in the document. Outcome: NEEDS NONE.

## Section 7 (S23 to S25)

**F82.** Reply line 1514; A line 1811. N23b needs real phases, a normalized b for wtotal, a measurable ϑ, D ∈ ℝ³ and Lebesgue measure. Verdict: CONFIRMED. Outcome: CORRECTED (P46).

**F83.** Reply lines 1564, 1568; A line 1812; C1 line 1909. The S23 DIFFERENCE line says (i) and (ii) "do not narrow the wave" and (iii) does; (i) and (iii) are statements on modes, and narrowing in place needs a relation of modes to places. Verdict: CONFIRMED. (ii) does keep |ψ|² up to the move by D. Outcome: CORRECTED (P47).

**F84.** Reply line 1552; B1 line 1864. N23b (ii) holds on ℝ^d for every d ≥ 1. Verdict: CONFIRMED. Outcome: LEFT FOR LATER (a wider setting).

**F85.** Reply lines 1576 to 1581. N24a's p_k are conditional chances; after a zero factor the later p_k change nothing. Verdict: CONFIRMED; N24a's wording ("for a parent that reached it whole") carries it. Outcome: NEEDS NONE.

**F86.** Reply lines 1633 to 1639. The mean for varying chances is Σ_n ∏_{k≤n}(1 − p_k). Verdict: CONFIRMED (the mean of a variable with values 1, 2, … is the sum of its tail probabilities). Outcome: LEFT FOR LATER (a further result).

**F87.** Reply line 1647; C1 line 1910; C3 line 1946. N24c says the survival form is NOT FIXED, while N24a fixes the discrete product as a definition. Verdict: CONFIRMED: REF COL-017 concerns which of the forms on file holds for a named parent. Outcome: CORRECTED (P48).

**F88.** Reply line 1659. The S24 DIFFERENCE line takes S_n = 1 as the meaning of "stable" and says the split chances "need the one-to-two map"; neither is shown; the line also misses the mean and the difference of opportunity number and time. Verdict: CONFIRMED for the first two. Outcome: CORRECTED (P49: "stability against decay is read as", with its source; the "need" removed). The mean and the opportunities against time: LEFT FOR LATER.

**F89.** Reply lines 1668, 1717; C1 line 1911; C2 line 1935. N25a follows from SUCC-OPT of N2d: s_k ∈ Pass_k makes Pass_k nonempty. Verdict: CONFIRMED (one line). No clause of the document says otherwise. Outcome: LEFT FOR LATER (to the lead: registry 2.6 is implied by SUCC-OPT for every sequence that meets it).

**F90.** Reply lines 1705 to 1713; B1 line 1866. N25b's necessary condition is stronger with "positive-share modes"; it is not sufficient (shares 3/4, 1/4 give |A| ≥ 1/2, so η < 1/2 passes nothing). Verdict: CONFIRMED (N16c (ii) gives |A| ≥ 2·(3/4) − 1 = 1/2). Outcome: LEFT FOR LATER (N25b as written is true; the stronger form is a new result).

**F91.** Reply line 1717. The S25 DIFFERENCE line misses F89 and F90. Verdict: CONFIRMED. Outcome: LEFT FOR LATER (as F89, F90).

## Sections 8 to 10 and the lists

**F92.** Reply line 1727. The S26 DIFFERENCE line: "a very complex operation" has no mathematics; MAP's order cannot be checked here. Verdict: CONFIRMED; the line says no item gives it mathematics. Outcome: NEEDS NONE.

**F93.** Reply line 1760; C1 line 1913. Section 9, item 1 says N1a, N3a and N22a "hold for any finite sets": N1a needs Q_pass > 0, N3a does not need finiteness, N22a needs a nonempty set of modes. Verdict: CONFIRMED. Outcome: CORRECTED (P50).

**F94.** Reply line 1769. "10-2" in section 10 is ambiguous. Verdict: PARTLY: it is the source's own text inside a quotation (premise.json, observed[3]); the document does not restate it. Outcome: NEEDS NONE.

**F95.** Reply line 1771. λ_μ = 10000000000000/21969803 s⁻¹ is the exact inverse of 2.1969803 μs. Verdict: CONFIRMED (21969803/10¹³ s = 2.1969803 × 10⁻⁶ s). Outcome: NEEDS NONE.

**F96.** Reply line 1778. N24b's 1/p has no conversion to a rate. Verdict: CONFIRMED; no clause equates them. Outcome: NEEDS NONE.

**F97.** Reply line 1944. N2j, N21a and N22f report files that disagree; the document does not settle them. Verdict: CONFIRMED; they are NOT FIXED by their labels. Outcome: NEEDS NONE.

**F98.** Reply line 1847. N8b is specific to the group H given. Verdict: CONFIRMED; it is stated for that H. Outcome: NEEDS NONE.

**F99.** Reply lines 1849, 1855. N12b and N18a hold in every real vector space. Verdict: CONFIRMED. Outcome: LEFT FOR LATER (a wider setting).

**F100.** Reply lines 1962 to 1964 and the item checks. The 24 items Codex finds TRUE. Verdict: CONFIRMED: the printed proofs of N1c, N1d, N2b, N2e, N2f, N3c, N5a, N6b, N6c, N7a, N12b, N13a, N14a, N15a, N16b, N16c, N18a, N21b, N22c, N22d, N22e, N23b, N24b and N25b were re-read; each holds on its hypotheses (with the qualifications of F13, F30, F31, F51, F53, F71, F82 written into the pairs). Outcome: NEEDS NONE.

**F101.** Reply lines 1915 to 1935 (C2). The potential conflicts that the mathematics resolves. Verdict: CONFIRMED (each pair of items concerns different premises or different objects, as the reply says). Outcome: NEEDS NONE.

---

## Left for later, in groups

- **Notation** (F1, F2, F8): the coordinate order of E, the letter s, the letter τ.
- **Wider settings, no fault** (F15, F84, F99): N2f in any finite dimension; N23b on ℝ^d; N12b and N18a in any real vector space.
- **Further true results not added** (F19 the limit c·t_η → 0; F51 the condition for several changes; F56 the exact minimum of |A|; F86 the mean for varying chances; F90 the stronger condition of N25b; F68 N20b without SEPARATE).
- **Further distinctions a DIFFERENCE line could make** (F34 the tie of the test; F36 endpoints against moves in one factor; F37 premise, missing proof, unprovability; F49 the deviations from 0.5; F55 ten seconds against frames; F57 the forward test against both neighbours, and A(−x, −t) the conjugate of A(x, t); F60 the particle restriction of the domain; F88 opportunities against time; F91).
- **Definitions not on file** (F14: how the packet before a step relates to the configuration).
- **For the lead** (F89, F91): registry 2.6 (N25a) follows from SUCC-OPT (N2d) for every sequence that meets it.

*Written by Claude (checker of Codex's findings, 18 December 2026).*
