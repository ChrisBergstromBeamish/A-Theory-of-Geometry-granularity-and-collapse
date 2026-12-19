# Check of Codex's findings on premise 2, version 0.7

18 December 2026. Written by a Claude helper for the lead. Codex's reply `codex_check_v0.7/REPLY_check_math.md` (1436 lines) was read whole, and the file checked was `PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.7.md`. This is a minimal round. Corrections are made only for something false, a DIFFERENCE line that claims too much or would mislead, the scope of definitions, or a missing domain condition. They are the 16 pairs of `PAIRS_v0.7_to_v0.8.json` (P1 to P16, in document order), not applied. The program check (`check_scripts_v0.7/verify_pairs_general.py`) passes: each old text occurs once, no two overlap, the pairs apply in order, all 19 sentences S are unchanged and every new text carries "(v0.8)". Codex's stronger result on M11c was checked by `check_scripts_v0.7/check_m11d.py`, which reproduces the run formulas for N up to 30, the divided difference in general N, and a Gröbner search for N from 0 to 12.

**Tally.** 102 findings: 99 CONFIRMED, 3 PARTLY (F13, F14, L30), 0 WRONG. 19 lead to a correction (F1 to F20 without F18; P1 is the version line), 15 need none (the file already says it, or nothing follows), and 68 are left for a later round (listed in section 3).

**What changes in results.**
1. One result is new: **M11d**, Codex's stronger result, as its own item with Codex's proof. In M11c, with V given, two turn factors τ ≠ τ′ give the same whole wave as follows:
   - for N = 0 and 1, always;
   - for N = 2 and every N ≥ 6, never;
   - for N = 3, exactly when τ′ = −2 − τ;
   - for N = 4, only for the pair (−1 ± i√3)/2;
   - for N = 5, only for the pair (−1 ± 2i)/3.
2. One DIFFERENCE line was false in one reading: under S5, "it alone fixes no τ_i". Set beside the sum with a turn factor, the Schrödinger wave fixes τ = 1 wherever the two-step sum over turning paths is not zero (M6).
3. One clause added in v0.7 was false: under S13, "not zero for some ψ (ψ(a) = 1, ψ(b) = i)" fails when a = b. It now reads "two different places".
4. From the second reading of Wen and others 2026, M3f, M10e and two DIFFERENCE lines (S5, S10) now say that the source states the agreement of Pe with |Σ_j ϕ_j|² in one sentence and prints no number for it. Nothing the source prints is dropped.

No result is weakened.

---

## 1. Findings that lead to a correction

- **F1 · M5b, printed DIFFERENCE (l.176–189) · "alone fixes no τ_i" is false in one reading.** CONFIRMED. G_2^τ = G_2 + (τ − 1)·B (M6), so equality with the ordinary two-step wave where B ≠ 0 forces τ = 1; the instance is two places, the swap table, N = 2, G_2^τ(a, a) = τ. P4.
- **F2 · M5b DIFFERENCE, the place coordinates.** CONFIRMED (and required by the second reading). "τ = 1 ... agrees with the measurement" repeated the agreement as a fact. P4.
- **F3 · S5 DIFFERENCE, "M11c works out no N ≥ 4".** CONFIRMED by the stronger result (F4). P5.
- **F4 · M11c, stronger result (l.618–698).** CONFIRMED.
  - The run formula, F_1, F_2 − F_1 and F_3 − F_2 all check for N = 0 to 30.
  - The divided difference is −16N(N − 1)/(N − 2)⁵ for general N (sympy).
  - A direct Gröbner search gives exactly the table for N = 0 to 12.
  - The proof is complete. The formulas for F_2 − F_1 and F_3 − F_2 follow from the run rule (worked by hand for l = 2 and 3).
  - P12 adds it as M11d. P5 points there from S5.
- **F5 · M11c, form (l.553–556) and C1 "M11c against an empty reading of section 2" (l.1375–1383).** CONFIRMED. With X empty every τ gives the same empty wave, and M11c's statements on fixing τ fail. These are the first of Codex's two scope conflicts: the set X must be nonempty. P11.
- **F6 · M16c, form (l.1061) and C1 "M16c against the setting of section 4" (l.1389–1395).** CONFIRMED. τ·4^{−n}·1 is not unitary unless |τ| = 4^n (X nonempty). This is the second scope conflict: section 4 defined a trip table as unitary. P16 states the set the definition ranges over, with M16c excepted.
- **F7 · C1 "M3f against unrestricted M1 paths" (l.1341–1345).** CONFIRMED. M3f's ϕ_j are the source's paths, which go one step forward in t at every step. P3 says so inside the M3f rewrite, with no new item.
- **F8 · M7c, form (l.229).** CONFIRMED. S_R was defined only for |z| = 1, but the v0.7 lines use it for |z| ≠ 1. P6 defines S_R for every complex z and a whole number R ≥ 1.
- **F9 · M12c, form (l.747), and A (l.1250).** CONFIRMED. "A whole multiple of π" can be read as nonnegative only, and then the statement fails for a negative eigenvalue with hε/ℏ = −π. P13 and P14 now say "integer multiple, negative multiples included".
- **F10 · S13 DIFFERENCE, first addition (l.851).** CONFIRMED. For a = b, J(a, a) = 0 for every ψ, and ψ(a) = 1, ψ(b) = i is not possible. P15.
- **F11 · S7 DIFFERENCE, second omission (l.291).** CONFIRMED. "M7e needs C unitary" claims a necessity. C = 0 on a nonempty set is not unitary, and its averages I/R still tend to its P = 0. P7 now reads "assumes".
- **F12 · M3f, uncarried (l.126), and B3 "M3f and M10e" (l.1311).** CONFIRMED. A reported agreement is not an exact equality. P3, P8.
- **F13 · C2, label M3f (l.1405).** PARTLY. The label OBSERVED stays, as the lead asked. P3 now says inside the item which part is a reading (Pe), which came through the source's method for single steps (each K), which are calculations (ϕ_j, Pq, Pc), and which numbers compare with theory.
- **F14 · C2, label M10e (l.1408).** PARTLY. The label stays. P8 rewrites the observed statement, and the number 17⁴ stays as arithmetic.
- **F15 · S10 DIFFERENCE (l.531–535).** CONFIRMED in the part the second reading also requires: (1) and (3) said "compared" and "agreement" without the missing number. P9, P10. The rest is left for later (section 3).
- **F16 · M10e, uncarried (l.529): quantitative size of the agreement.** CONFIRMED. P8.
- **F17 · M3f, form (l.116): readings, reconstruction and statistics absent.** CONFIRMED. P2 names the second reading, and P3 says what was and was not printed.
- **F19 · C1 "M5b against the unrestricted determination claim in S5" (l.1347–1351).** CONFIRMED. P4, P5, P12.
- **F20 · B4 item 3 (l.1321).** CONFIRMED. As F4. P12.

## 2. Findings that need no correction

- **N1 · All 34 MATHEMATICS items TRUE, none false, none with a gap (l.5, l.1434).** CONFIRMED.
- **N2 · M1, M2a, M3a, M3b, M3c, M3d, M3e, M4, M5a′, M7a, M7b, M7d, M8, M9b, M10a, M10b, M11a, M11b, M13a, M13b, M15a, M15b, M16a, M16b, M17a, M17b: form, truth and agreement as stated.** CONFIRMED (one line for these routine verdicts).
- **N3 · M10c numbers (l.441–485).** CONFIRMED. They agree to 48 digits with the helper's 50 digits of v0.6.
- **N4 · M10d table (l.500–513).** CONFIRMED. 102⁵ − 17⁵ = 11,039,388,175 (recomputed).
- **N5 · M14 numbers (l.889–904).** CONFIRMED (the same fractions as v0.6's check).
- **N6 · M15a table (l.950–962).** CONFIRMED.
- **N7 · M4 printed DIFFERENCE correct (l.145).** CONFIRMED.
- **N8 · M6 printed DIFFERENCE correct (l.207).** CONFIRMED.
- **N9 · M17 printed DIFFERENCE under S17 correct (l.1136).** CONFIRMED.
- **N10 · C1 M2b/M2c, M7d/M9b, M9a, M9c/S9, M12a (l.1335–1387).** CONFIRMED. The file already states each.
- **N11 · C1 M7b against turn-weighted trips (l.1353).** CONFIRMED. S7's DIFFERENCE already says the joins are not written.
- **N12 · C1 M8a against numerical identification (l.1363).** CONFIRMED. There is no contradiction, as Codex says.
- **N13 · C2 movement into M1′, M5a′, M17a′ (l.1415).** CONFIRMED.
- **N14 · A, no additional substantive premise (l.1262).** CONFIRMED.
- **N15 · B1 general results (l.1266–1277).** CONFIRMED.

## 3. Left for a later round (true or worth having, misleading no one)

- **L1 · M1′ (l.34): no DIFFERENCE under S1 for the number of paths.** CONFIRMED.
- **L2 · S2 DIFFERENCE (l.63–65): the combination reading; a coordinate with δ_i ≡ 0.** CONFIRMED.
- **L3 · S3, missing DIFFERENCE (l.128–134).** CONFIRMED. P3 now covers the point about reported comparisons; four other points remain: four operations, the M1 paths with zero product, equal sizes as extra information, Z > 0.
- **L4 · M3d (l.95): the odds add up to 1.** CONFIRMED.
- **L5 · M5a (l.149): i as index and as the imaginary unit.** CONFIRMED.
- **L6 · M5b (l.168): in Level 1, τ_t changes nothing.** CONFIRMED.
- **L7 · M6 (l.209–211): the two-step obstruction is not necessary; the three-point instance.** CONFIRMED.
- **L8 · M7c (l.236–249): the exact limit for every z.** CONFIRMED.
- **L9 · M7e (l.263–282): ‖E_R‖ exactly; E_R = 0 exactly when C^R = 1.** CONFIRMED.
- **L10 · S7 DIFFERENCE (l.290): averages against sums.** CONFIRMED.
- **L11 · S7 DIFFERENCE (l.292–304): no path closes, yet the fixed space is not zero (the 2 × 2 example).** CONFIRMED (its eigenvalues are 1 and i, checked by hand: trace 1 + i, determinant i).
- **L12 · S8, missing DIFFERENCE (l.333–337): two points may share every coordinate value.** CONFIRMED.
- **L13 · M8a (l.321): the reference to M3a is abbreviated.** CONFIRMED.
- **L14 · M9.0 (l.352): H is not unique.** CONFIRMED. The item claims no uniqueness.
- **L15 · M9a (l.365–369): the condition at one n is V^{2n} = 1.** CONFIRMED.
- **L16 · M9c (l.392): the sum of the ±1 eigenspaces.** CONFIRMED.
- **L17 · S9 DIFFERENCE (l.401–408), four points.** CONFIRMED.
- **L18 · S10 DIFFERENCE (l.535): complex sum against squared size; normalization; the camera does not show turning paths separately.** CONFIRMED.
- **L19 · M11c DIFFERENCE (l.616): the reading of "this part" in S11.** CONFIRMED.
- **L20 · M12b (l.740): invertibility is needed for recovery from every start.** CONFIRMED.
- **L21 · M12c (l.770–775): V⁻¹ = conj(V) suffices.** CONFIRMED.
- **L22 · S12 DIFFERENCE (l.780–784), three qualifications.** CONFIRMED.
- **L23 · M13a (l.793): one-to-one descriptions.** CONFIRMED.
- **L24 · M13c (l.840–844): J(a, b) = −J(b, a).** CONFIRMED.
- **L25 · S13 DIFFERENCE (l.852–853), two further additions.** CONFIRMED.
- **L26 · M14 (l.877–887, 906–918): the exact remainder (Δx)⁴/(2Δz(L + Δz)²), 1/8 is the best constant, the two-sided bound for n steps.** CONFIRMED. The remainder checks: (Δx)²/(2Δz) − (L − Δz) = (Δx)²(L − Δz)/(2Δz(L + Δz)) = (Δx)⁴/(2Δz(L + Δz)²).
- **L27 · S14 DIFFERENCE (l.926): the total separation along z.** CONFIRMED. With the same Δz at every step, as M14 has, the line is exact.
- **L28 · S15 DIFFERENCE (l.1006–1030): the multi-distance instance at 0, 1, 3.** CONFIRMED (U² = 0, and both entries of 1 + U are 1).
- **L29 · M16c (l.1071–1079): joined trips give τ^{2r−1}·4^{−nr}.** CONFIRMED.
- **L30 · S16 DIFFERENCE (l.1083–1089), three consequences.** PARTLY. The first is now handled by P16; the other two are left.
- **L31 · M17a′ (l.1110): convergence is uniform.** CONFIRMED.
- **L32 · M17b (l.1124–1129): the sum vanishes exactly when μ^R = 1.** CONFIRMED.
- **L33 · M18 (l.1155–1163): the dimension of the stable space.** CONFIRMED.
- **L34 · S18 DIFFERENCE (l.1168–1181): averages; the trivial product; closure over k trips.** CONFIRMED. "It does not show that every trip table has that form" is true but could be sharpened.
- **L35 · M19a (l.1190–1194): μ fixes λ only up to L/(j + α).** CONFIRMED.
- **L36 · M19b (l.1214–1218): a fixed table bounds the closing wavelengths.** CONFIRMED.
- **L37 · S19 DIFFERENCE (l.1224): density belongs to the candidate set.** CONFIRMED.
- **L38 · C2 labels M5b, M9.0, M13c, M14, M15a–b, M16c, M19a (l.1406–1413).** CONFIRMED. None of these labels is wrong; each mixes a statement with an attributed or interpreted part that the item names.
- **L39 · A table (l.1232–1260), 30 rows.** CONFIRMED. They are domain notes; the ones that needed a correction are F5, F6, F8 and F9.

(L39 stands for 30 findings in the tally. The other L lines are one each.)
