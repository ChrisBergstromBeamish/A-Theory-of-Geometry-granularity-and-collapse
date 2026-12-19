# Mathematical check of version 0.8

I checked **54 items**, including **35 labelled MATHEMATICS**. All 35 mathematical results hold in their stated mathematical settings. The principal findings concern the reach of those settings, the distinction between definitions and observations, and several differences between the sentences and their mathematics.

The new result M11d holds for every permitted \(N\). The exceptional pairs and the threshold \(N=6\) are correct.

I used only the supplied document. I independently recomputed the requested quantities using exact arithmetic and bounded high-precision calculations. The external publications, experimental records and earlier checks were unavailable under the stated limit.

## Basis of the check

| Material | Status in this check |
|---|---|
| Section 0, M1 and the subsequent mathematical definitions | Stated mathematical setting |
| M2b and M11b | MODEL PREMISE |
| Mathematical consequences of the stated settings | DERIVED, conditional on the named settings |
| Camera readings described in M3f and M10e | OBSERVED as reported in the supplied document, without independent source verification |
| The identification of the experimental action in M14 | IMPORT, attributed to the source named in M3f |
| The physical interpretation of \(j\) in M13c | IMPORT, explicitly introduced as a definition |
| Unspecified choices of step tables, turn factors and trip tables | Conditional choices wherever a result uses them |

No external physical premise enters my recomputations.

In each block, **Truth** applies to items labelled MATHEMATICS. A dash means the item has another label. The agreement assessment compares the individual item with its sentence. The assessment of each printed DIFFERENCE follows the corresponding group of items.

---

# 1. The five lines

## S1

### M1 — DEFINITION

1. **Well formed?** YES. The domain includes \(n=0\), repeated points and steps between identical points.
2. **Truth:** —
3. **Agreement — AGREES.** A map from the ordered step indices to the points gives precisely an indexed chain of points.
4. **Uncarried prose:** None.

### M1′ — MATHEMATICS

1. **Well formed?** YES.
2. **Truth — TRUE.** The \(n+1\) arguments of the map have independent choices in \(\Omega\). Their number is exactly
   \[
   \prod_{k=0}^{n}|\Omega|=|\Omega|^{n+1}.
   \]
   This includes \(n=0\) and \(|\Omega|=1\).
3. **Agreement — M SAYS MORE.** It counts the paths.
4. **Uncarried prose:** None from S1.

**DIFFERENCE assessment.** No line is printed. M1′ adds a counting result beyond S1.

---

## S2

### M2a — DEFINITIONS

1. **Well formed?** YES. A zero signed step is neither up nor down. The two predicates concerning \(U\) are both defined for the zero table.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It defines direction and the existence of supported steps in each direction. It asserts no such existence.
4. **Uncarried prose:** “may go either way in every coordinate, t included.”

### M2b — MODEL PREMISE

1. **Well formed?** YES for the universal statement. The particular reference to \(t\) requires \(t\in\iota\), as section 0 specifies wherever \(t\) is named.
2. **Truth:** — This is a restriction on the permitted tables and signed steps. It can fail to have any realization for a given setting.
3. **Agreement — AGREES** under the reading that both directions occur somewhere among supported steps.
4. **Uncarried prose:** Any reading requiring both directions from every point, or every simultaneous combination of coordinate directions.

The exact feasibility condition for the existence of some such \(U\) is that every named \(\delta_i\) be nonzero somewhere. Antisymmetry then supplies the opposite sign, and a table nonzero everywhere supplies the required support.

For \(\Omega\) a singleton and \(\iota=\{t\}\), the premise cannot be met.

### M2c — MATHEMATICS

1. **Well formed?** YES. The case \(M=0\) is covered.
2. **Truth — TRUE.** A nonzero entry requires \(k'=k+1\), giving
   \[
   \delta_t=t_{k+1}-t_k>0.
   \]
   With \(M=0\), the forward-only implication holds vacuously and the both-ways predicate fails.
3. **Agreement — M SAYS SOMETHING ELSE.** It identifies a setting in which the assertion of S2 fails.
4. **Uncarried prose:** The existence of backward supported steps in \(t\) in the tested formula.

**DIFFERENCE assessment.** Correct about the distinction between existence somewhere and existence from every point.

It misses three distinctions.

- M1 permits paths containing steps whose entries of \(U\) vanish. M2b concerns supported steps.
- Separate existence in each coordinate does not entail existence of every joint sign pattern.
- Some settings of section 0 cannot meet M2b at all.

---

## S3

### M3a — DEFINITION

1. **Well formed?** YES. Orientation of the entries and the empty product are explicit.
2. **Truth:** —
3. **Agreement — AGREES** with the product assertion.
4. **Uncarried prose:** “as in the tested formula” requires the separate source identification in M3f.

### M3b — DEFINITION

1. **Well formed?** YES. Section 0 settles multiplicity when distinct paths have identical products. The empty sum is zero.
2. **Truth:** —
3. **Agreement — M SAYS MORE.** It adds the sum over all paths of a fixed length with fixed endpoints.
4. **Uncarried prose:** The experimental identification.

### M3c — MATHEMATICS

1. **Well formed?** YES.
2. **Truth — TRUE.** The zero-step case gives the identity matrix. For the induction step, partitioning by the penultimate point is exhaustive and disjoint. Consequently,
   \[
   G_{n+1}(b,a)=\sum_m U(b,m)G_n(m,a)
   =(U^{n+1})(b,a).
   \]
   Zero entries and repeated points cause no exception.
3. **Agreement — M SAYS MORE.** It proves the equivalence between the path sum and matrix composition.
4. **Uncarried prose:** The experimental identification.

### M3d — DEFINITION

1. **Well formed?** YES on its explicitly restricted domain \(Z_n(a)>0\). No \(P_n(\,\cdot\mid a)\) is defined when that column of \(G_n\) vanishes.
2. **Truth:** —
3. **Agreement — M SAYS MORE.** It introduces normalized squared sizes.
4. **Uncarried prose:** The source identification.

The definition gives \(\sum_bP_n(b\mid a)=1\) throughout its domain. It supplies no normalization at a zero column.

### M3e — MATHEMATICS

1. **Well formed?** YES. Empty families, singleton families, \(A=0\) and repeated complex numbers are covered.
2. **Truth — TRUE.** Expanding the squared size gives the diagonal terms and conjugate pairs. Each pair contributes
   \[
   z_j\overline{z_l}+z_l\overline{z_j}
   =2\operatorname{Re}(z_j\overline{z_l}).
   \]
   The equal-size formula follows exactly.
3. **Agreement — M SAYS MORE.** S3 contains no assertion concerning squared sums or pairs.
4. **Uncarried prose:** The experimental identification.

### M3f — OBSERVED

1. **Well formed?** The reported calculation and the distinction between camera readings and quantities calculated from single steps are intelligible. The supplied document contains no independent data with which to verify the source attribution, the quoted percentages, their uncertainties or the claimed completeness of the source reading. The comparison with M3d requires \(Z>0\) and a common normalization.
2. **Truth:** — Requested arithmetic verified.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | \(17^4\) | 83,521 | 83,521 |
   | \(17^5\) | 1,419,857 | 1,419,857 |

3. **Agreement — M SAYS MORE.** It identifies the product formula, attributes additional statements to the source and describes the measurement and calculation procedures.
4. **Uncarried prose:** A claim that the individual whole-path products were directly measured, or that agreement with the camera independently establishes the product assignment for each path.

The equal-size assertion attributed to the source is a postulate. The reported scatter concerns calculated sizes. Neither is itself a raw observation of equal whole-path sizes.

**DIFFERENCE assessment.** No line is printed. The following distinctions are missing from the comparison with S3.

- M3a defines the product. M3f attributes a product formula to the source.
- The source paths are restricted to forward time steps. M1 has a larger domain.
- M3d introduces normalization.
- M3e introduces a squared-sum identity.
- The camera comparison concerns an end distribution. It does not separately identify each path product.

---

## S4

### M4 — DEFINITION

1. **Well formed?** YES. When \(r=0\) or \(r=1\), the set of adjacent sign changes is empty.
2. **Truth:** —
3. **Agreement — M SAYS SOMETHING ELSE.** It compares successive nonzero moves in each coordinate separately.
4. **Uncarried prose:** The literal requirement “the step before it” when the immediately preceding step rests in that coordinate. The sentence's single count of a step reversing several coordinates also lacks a corresponding single count in M4.

**DIFFERENCE assessment.** Correct and covers the two principal differences.

For signed steps \(+1,0,-1\), M4 gives one turn. Comparison solely with the immediately preceding step gives none.

More generally, deleting every zero from a coordinate's sign sequence leaves its M4 count unchanged. This is an exact property of the definition.

---

## S5

### M5a — DEFINITION

1. **Well formed?** YES for the factors, products and sums. Phase is nonunique modulo \(2\pi\), and at \(\rho_i=0\) any real angle represents the same factor. No calculation uses a uniquely determined angle at zero. Section 0 covers \(0^0\).
2. **Truth:** —
3. **Agreement — M SAYS MORE.** It assigns a common complex factor to every turn in each coordinate and multiplies factors for simultaneous coordinate reversals.
4. **Uncarried prose:** “That is the number you say we can fix from the Schrödinger wave.” No identification result follows from this definition.

### M5a′ — MATHEMATICS

1. **Well formed?** YES.
2. **Truth — TRUE.** Each factor is \(1^{\operatorname{turns}_i}=1\), including exponent zero. An empty coordinate product is also one.
3. **Agreement — M SAYS MORE.** It identifies the exact reduction to M3a and M3b.
4. **Uncarried prose:** Recovery of an unknown factor from a wave.

### M5b — NOT FIXED

1. **Well formed?** The conditional mathematical comparisons are defined. The documentary claim about everything on file cannot be verified from this message. The identification with the tested formula concerns a representation with the measured \(K_k\) held fixed.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It records the absence of a separate identified turn factor in the stated comparison.
4. **Uncarried prose:** General recovery of the turn factors from the Schrödinger wave.

**DIFFERENCE assessment.** The algebraic claims are correct, including the new conclusions from M11d.

For one unknown factor, put
\[
B_i(b,a)=
\sum_{\substack{m\\a,m,b\text{ turns in }i}}
U(b,m)U(m,a).
\]
Then
\[
G_2^\tau(b,a)-G_2(b,a)=(\tau-1)B_i(b,a).
\]
Consequently, equality at even one entry with \(B_i(b,a)\ne0\) fixes \(\tau=1\).

The line misses the following distinctions.

- Equality of two complete transition tables is stronger than equality of their products with one initial vector. For one initial vector \(v\), the relevant condition is \(B_iv\ne0\).
- Equality of complex values is stronger than equality of squared sizes.
- The two-step conclusion concerns a single unknown factor with the others fixed at one.
- The general sentence does not distinguish a factor common to every turn in a coordinate from factors that vary with the point, step or direction.
- The \(N=4\) and \(N=5\) exceptions are only referenced. They are genuine two-element ambiguities, verified below.

The sentence's attribution to the author has no mathematical proof in this document.

---

## S6

### M6 — MATHEMATICS

1. **Well formed?** YES. The initial direction \(\varnothing\), zero signed steps, \(\tau=0\), \(n=0\), and arbitrary finite \(\Omega\) are covered.
2. **Truth — TRUE.** For each underlying path \(\gamma\), exactly one direction sequence obeys the update starting at \(\varnothing\). Its exponent at each step is exactly the indicator for a turn in M4. All inconsistent lifts have zero product. Summing over final directions therefore gives the stated identity.

   For the second assertion, comparison at \(n=1\) forces \(U'=U\). Comparison at \(n=2\) then gives the stated nonzero difference, excluding such a table.

3. **Agreement — M SAYS SOMETHING ELSE.** The construction has three direction states. Its necessity result excludes a table on \(\Omega\) under specified conditions.
4. **Uncarried prose:** Unconditional necessity of carrying direction, uniqueness of that information, and sufficiency of precisely two parts in every setting.

**DIFFERENCE assessment.** Correct. The stated extension to several coordinates follows by updating each direction separately and multiplying the corresponding factors.

One additional distinction is missing. The two-step obstruction is sufficient for excluding a table on \(\Omega\), and it is not necessary.

For example, take four points in a directed chain, with coordinate values \(0,1,1,0\), all three successive entries of \(U\) equal to one and all others zero. The only three-step chain has signs \(+,0,-\). Every two-step turn sum vanishes. At three steps its contribution is \(\tau\), while the corresponding entry of \(U^3\) is one. For \(\tau\ne1\), no table on \(\Omega\) reproduces all lengths.

---

## S7

### M7a — DEFINITIONS

1. **Well formed?** YES. The indexing covers every integer from \(0\) through \(rm\) exactly once, including \(r=0\).
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It defines closure of a point sequence and closure of its complex product.
4. **Uncarried prose:** Cancellation, survival, standing vectors, and the attribution to article 1.0.

### M7b — MATHEMATICS

1. **Well formed?** YES.
2. **Truth — TRUE.** Each copy contributes \(z\). The zero-copy contribution is one, including \(z=0\).
3. **Agreement — M SAYS LESS.** It proves how repetition affects a product.
4. **Uncarried prose:** Cancellation and selection of standing vectors.

### M7c — MATHEMATICS

1. **Well formed?** YES. The initial definition now covers all complex \(z\). The subsequent cases exhaust their possible sizes.
2. **Truth — TRUE.** For \(z\ne1\),
   \[
   (1-z)S_R(z)=1-z^R.
   \]
   The triangle inequality gives the two upper bounds for \(|z|\le1\). The reverse triangle inequality gives the stated lower bound for \(|z|>1\). The sine identity gives the exact normalized size for \(z=e^{i\theta}\ne1\).

   The complete limiting classification is
   \[
   \lim_{R\to\infty}\frac{S_R(z)}R=
   \begin{cases}
   1,&z=1,\\
   0,&|z|\le1,\ z\ne1.
   \end{cases}
   \]
   For \(|z|>1\), its absolute size tends to infinity.

   The stronger bound for \(|z|<1\) is
   \[
   |S_R(z)|\le \frac{1+|z|^R}{|1-z|}.
   \]
3. **Agreement — M SAYS SOMETHING ELSE.** Exact cancellation, bounded unaveraged sums, vanishing averages and growing averages are distinct cases.
4. **Uncarried prose:** Universal cancellation of paths that do not close in step and universal survival of only standing waves.

### M7d — DEFINITION

1. **Well formed?** YES. The zero vector is included.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It defines standing for a specified trip.
4. **Uncarried prose:** Selection by summation and the meaning of “valid.”

### M7e — MATHEMATICS

1. **Well formed?** YES with the usual Euclidean norm on the finite complex vector space. The empty index set and the absence of a nonunit eigenvalue are explicitly covered.
2. **Truth — TRUE.** The spectral decomposition supplies mutually orthogonal components. In particular,
   \[
   \|E_Rv\|^2
   =
   \sum_{\mu\ne1}
   \left|\frac{S_R(\mu)}R\right|^2
   \|P_\mu v\|^2
   \le
   \frac{4}{R^2g^2}\|v\|^2.
   \]
   This verifies the transition from bounds on individual coefficients to the stated matrix norm bound.

   The stronger exact result, when there is an eigenvalue other than one, is
   \[
   \|E_R\|=
   \max_{\mu\ne1}\left|\frac{S_R(\mu)}R\right|.
   \]
3. **Agreement — M SAYS LESS.** It proves convergence of averages of powers of a unitary trip table.
4. **Uncarried prose:** Universal selection by the unaveraged path sum, identification with individually closing paths, and the article attribution.

**DIFFERENCE assessment.** All five numbered qualifications are correct.

The example \(C=[-1]\), \(R=1\), \(\psi=1\) gives average \(1\) and \(P\psi=0\), as printed.

Three additional findings follow.

- M7e averages over numbers of trips, including zero trips. M3b sums paths at one fixed number of steps.
- A standing vector can exist even when no individual nonempty closed path has product one. Take
  \[
  C=\frac1{\sqrt2}
  \begin{pmatrix}1&1\\1&-1\end{pmatrix}.
  \]
  It has eigenvalue one. Every nonempty path product has size \(2^{-m/2}<1\).
- The joining-turn issue mentioned in the DIFFERENCE has an exact general expression. Let \(b_i\) equal one if the first and last nonzero signs in coordinate \(i\) differ, and zero otherwise, including an absence of moves. For \(r\ge1\),
  \[
  \operatorname{turns}_i(\lambda^r)
  =r\,\operatorname{turns}_i(\lambda)+(r-1)b_i.
  \]
  A repetition need not carry the \(r\)th power of the single-trip factor when turn factors are present.

---

## S8

### M8 — DEFINITION

1. **Well formed?** YES, given the factors of M5a.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It names one point in the general set \(\Omega\).
4. **Uncarried prose:** The assertion of exactly 16 coordinates and a numerical value for each of them without the corresponding coordinate functions.

### M8a — MATHEMATICS

1. **Well formed?** YES. The qualifications concerning coordinates with values are essential.
2. **Truth — TRUE.** At \(n=0\), there is one path from \(o\) to itself and none to any different endpoint. Its step product is one. Each coordinate has zero turns, so every additional factor is also one. Hence
   \[
   G_0^\tau(b,o)=[b=o].
   \]
   The printed citation to M3a supplies the empty step product. The remaining facts follow immediately by unfolding M1, M4, M5a and M8.

   For two choices \(c_i,\widetilde c_i\) representing the same signed steps,
   \[
   \bigl(c_i(b)-\widetilde c_i(b)\bigr)
   -
   \bigl(c_i(a)-\widetilde c_i(a)\bigr)=0.
   \]
   Their difference is constant.
3. **Agreement — M SAYS MORE** about the initial wave and **less** about numerical coordinates. Overall, **M SAYS SOMETHING ELSE**.
4. **Uncarried prose:** The unconditional numerical interpretation of every coordinate and the particular selection of 16.

**DIFFERENCE assessment.** No line is printed. The qualifications in M8a are correct. An additional missing distinction is that even when every coordinate has values, the combined coordinate map need not be injective. Distinct points can have identical values in every coordinate.

---

# 2. What the mathematics says

## Preliminary result for S9

### M9.0 — MATHEMATICS

1. **Well formed?** YES. The exponential statements use the same finite index set, a real symmetric \(H\) and \(\varepsilon>0\).
2. **Truth — TRUE.** For a unitary symmetric \(V\),
   \[
   V^{-1}=V^\dagger=\overline V=C-iS.
   \]
   Multiplication by \(C+iS\) gives the two stated identities.

   Conversely, commuting real symmetric matrices admit simultaneous real orthogonal diagonalization. The diagonal pairs satisfy \(c_k^2+s_k^2=1\), so the stated construction gives exactly
   \[
   e^{-iH\varepsilon/\hbar}=V.
   \]
   The forward exponential assertion follows by real orthogonal diagonalization of \(H\). The empty index set causes no exception.
3. **Agreement — M SAYS MORE.** It proves a converse representation result beyond S9.
4. **Uncarried prose:** The standing-wave conclusions and the exclusion of option A.

The construction proves existence of \(H\). It does not establish uniqueness. Adding independent integer multiples of \(2\pi\) to the diagonal angles preserves \(V\).

---

## S9

### M9a — MATHEMATICS

1. **Well formed?** YES under section 2. “Keep the total” is given mathematical content by the displayed matrix identity.
2. **Truth — TRUE.** Entrywise conjugation commutes with positive integer powers. Thus
   \[
   \frac12(V^n+V^{-n})=\operatorname{Re}(V^n),
   \qquad
   \frac12(V^n-V^{-n})=i\operatorname{Im}(V^n).
   \]
   The exponential cosine formula follows from diagonalizing \(H\).

   The preservation criterion is correct. The case \(n=1\) gives \(C^2=I\), hence \(S^2=0\). Since \(S\) is real symmetric this forces \(S=0\). The converse follows from unitary diagonalizability and \(\mu^2=1\).

   For \(V=iI\), \(\operatorname{Re}V=0\), as printed.
3. **Agreement — M SAYS SOMETHING ELSE.** The equal coefficients and equal signs are specified. Equal absolute sizes alone do not determine their relative phase.
4. **Uncarried prose:** The standing-wave conclusion from reality alone, and the universal exclusion of option A.

For a particular \(n\), the stronger exact criterion for preservation is \(\mu^{2n}=1\) for every eigenvalue of \(V\). Requiring preservation for all \(n\) reduces to the printed \(\mu=\pm1\).

### M9b — DEFINITION

1. **Well formed?** YES. The family is indexed by all integers.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It defines equality at opposite step indices relative to step zero.
4. **Uncarried prose:** The exponential and cosine claims and the conclusion concerning option A.

### M9c — MATHEMATICS

1. **Well formed?** YES. Negative powers exist by unitarity.
2. **Truth — TRUE.** Multiplication by \(V^n\) gives
   \[
   V^n\psi_0=V^{-n}\psi_0
   \iff V^{2n}\psi_0=\psi_0.
   \]
   Taking \(n=1\) gives necessity. Taking integer powers of the resulting equality gives sufficiency. The two-way expression is even in \(n\). Real initial data give real output because the matrix in M9a is real.
3. **Agreement — M SAYS SOMETHING ELSE.** The forward family is standing precisely on the eigenspaces of \(V\) with eigenvalues \(1\) and \(-1\).
4. **Uncarried prose:** “option A can never give a standing wave in t.”

A whole class contradicting that clause of S9 consists of all nonzero initial vectors in \(\ker(V^2-I)\).

**Smallest instance:** One place, \(V=[1]\), \(\psi_0=1\). Then \(\Phi_n=1\) for every integer \(n\).

**DIFFERENCE assessment.** Correct concerning option A, the two monotone families, the two meanings of standing, and their stated link.

It misses the following differences.

- S9's equal-size wording omits the relative sign or phase. M9a itself identifies this issue.
- A real matrix acting on a complex vector need not produce a real vector. M9c explicitly requires real initial data for its reality conclusion.
- \(t=n\varepsilon\) in the discrete exponential comparison. M9.0 proves existence of a continuous exponential representation without fixing a unique \(H\).
- The cosine expression does not generally preserve the total squared size.

---

## S10

### M10a — DEFINITION

1. **Well formed?** YES. The recursion ranges over \(1\le k\le M\), with initial vector \(\psi_0\). At \(M=0\) no recursion is required.
2. **Truth:** —
3. **Agreement — AGREES** with the specified mathematical dependence once the tables are given.
4. **Uncarried prose:** The path expansion, turn-back assertion, numerical count and experimental comparison.

The sum contains every place as an index. An individual place can have zero coefficient.

### M10b — MATHEMATICS

1. **Well formed?** YES.
2. **Truth — TRUE.** Iterating M10a gives
   \[
   \psi_M=K_M\cdots K_1\psi_0.
   \]
   A nonzero term in the corresponding block of \(U^M\) must traverse the successive time layers \(0,1,\ldots,M\). M3c therefore gives exactly the displayed formula, including \(M=0\).
3. **Agreement — AGREES** with the finite path-sum assertion.
4. **Uncarried prose:** The experiment-specific count and observation. The consequence of deleting turns needs M10c.

### M10c — MATHEMATICS

1. **Well formed?** YES with the stated real place coordinates, fixed positive numerical wavelength and longitudinal spacing. The numerical example specifies the step sizes and phases separately from the experiment's data.
2. **Truth — TRUE.** The sets defined by
   \[
   (m-a)(b-m)\ge0,\qquad (m-a)(b-m)<0
   \]
   partition the intermediate places. The latter consists precisely of places strictly outside the closed interval between \(a\) and \(b\). Subtracting the first partial sum from the complete sum gives the displayed identity.

   The two-place example checks exactly.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | Full sum at \(a=b=0\) | 1 | 1 |
   | Sum without turns | 0 | 0 |

   For the 17-place calculation, the spacing is
   \[
   h=\frac{97.44}{16}\,\mu\mathrm m
   =6.09\,\mu\mathrm m=6090\,\mathrm{nm}.
   \]
   The exact dimensionless coefficient is

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | \(h^2/(\lambda\Delta z)\) | \(41209/13250000\) | \(\displaystyle\frac{6090^2}{795\cdot15000000}=\frac{41209}{13250000}\) |
   | \(G_2\) | \(\displaystyle1+2\sum_{k=1}^8e^{2\pi i41209k^2/13250000}\) | Same exact finite sum |
   | \(G_2^{\rm no\ turn}\) | \(1\) | \(1\) |
   | \(|G_2|\), six decimal places | 15.563771 | 15.563771 |
   | \(1/|G_2|^2\), six decimal places | 0.004128 | 0.004128 |

   Independent high-precision results follow. The displayed decimal prefixes below are truncated, with the exact value strictly between each prefix and that prefix plus \(10^{-36}\).

   \[
   \begin{aligned}
   \operatorname{Re}G_2&=13.937408763900554997400015319273252996\ldots\\
   \operatorname{Im}G_2&=6.926731719853398782092061403891596984\ldots\\
   |G_2|^2&=242.230975370875220181938222047828103248\ldots\\
   |G_2|&=15.563771245134490866353006920421867228\ldots\\
   |G_2|^{-2}&=0.004128291183523986138995590086680623\ldots
   \end{aligned}
   \]

   Both longer decimal prefixes in the document agree digit for digit.

   I evaluated the trigonometric functions with rational upper and lower bounds, bounding the omitted series terms and carrying those bounds through the square root and reciprocal. The six-place rounding is correct.

3. **Agreement — M SAYS MORE.** It gives a precise deletion identity, an example with symmetric unitary tables and a separate numerical calculation.
4. **Uncarried prose:** A measured disagreement between the camera and a sum excluding turns. The numerical example concerns two steps and one endpoint.

### M10d — MATHEMATICS

1. **Well formed?** YES in the five-step grid specified by M3f and S10, with the start in its initial time layer. The general combinatorial formula requires a linearly ordered set of places and a specified start.
2. **Truth — TRUE.** A sequence with no reversal is weakly increasing or weakly decreasing. The common intersection consists of the constant sequence.

   The counts of the two classes are the numbers of size-\(n\) multisets chosen from \(\alpha+1\) or \(\beta+1\) ordered places. Thus their union has size
   \[
   \binom{\alpha+n}{n}+\binom{\beta+n}{n}-1.
   \]
   The complement among \(P^n\) place sequences gives the printed formula. At \(n=0\), the count with no turns is one and the count with turns is zero.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | Time layers | 6 | 6 |
   | \(|\Omega|=17\cdot6\) | 102 | 102 |
   | \(102^5\) | 11,040,808,032 | 11,040,808,032 |
   | \(17^5\) | 1,419,857 | 1,419,857 |
   | \(\binom{13}{5}\) | 1,287 | 1,287 |
   | \(2\binom{13}{5}-1\) | 2,573 | 2,573 |
   | \(17^5-2573\) | 1,417,284 | 1,417,284 |

   The additional count of M1 paths excluded by the time-layer restriction is exactly
   \[
   102^5-17^5=11,039,388,175.
   \]

3. **Agreement — M SAYS SOMETHING ELSE.** It proves a count by combinatorics. S10 places the count under observation.
4. **Uncarried prose:** The classification of that count as an observation.

The count includes all time-compatible place sequences, including any whose particular measured entries might vanish.

### M10e — OBSERVED

1. **Well formed?** The attribution and comparison are specified. The numerical camera distribution and a quantitative agreement measure are absent. The source statement cannot be independently verified from the supplied material.
2. **Truth:** — The arithmetic \(17^4=83,521\) and \(17^5=1,419,857\) is correct.
3. **Agreement — AGREES** with the sentence's qualitative attribution of camera agreement.
4. **Uncarried prose:** Any quantitative strength of agreement and any comparison that removes turn-backs.

**DIFFERENCE assessment.** The three numbered findings are correct.

Additional distinctions are missing.

- M10b describes a linear combination over starting places. The fixed-start experimental calculation is a special initial vector.
- “From every place” describes the summation domain. It does not guarantee a nonzero contribution from every place.
- The \(17^5\) paths are time-compatible sequences. Particular \(K_k\) can make some of their contributions zero.
- Agreement with a full calculation alone cannot identify the contribution of its individual subsets.

---

## S11

### M11a — MATHEMATICS

1. **Well formed?** YES.
2. **Truth — TRUE.** M2c and M10b directly give both assertions. No unitarity or symmetry is required.
3. **Agreement — AGREES** with the first sentence of S11.
4. **Uncarried prose:** The identification of “this part” as a model premise requires M11b and a specified antecedent.

### M11b — MODEL PREMISE

1. **Well formed?** YES for \(t\in\iota\).
2. **Truth:** —
3. **Agreement — AGREES** if “this part” refers to allowing supported backward steps in \(t\).
4. **Uncarried prose:** The antecedent of “this part” is not explicit in S11 itself. A reading that makes forward-only propagation the premise would give the opposite identification.

### M11c — MATHEMATICS

1. **Well formed?** YES for nonnegative integer \(N\), integer \(|j|\le N\), and entries whose endpoints lie in the displayed grid. The signed time step \(\delta_t=j'-j\) is specified at the end of the item, after its first use. That is a presentation-order defect, with the needed definition supplied in the item.
2. **Truth — TRUE.**

   For every permitted sign sequence, all partial sums obey
   \[
   |s_1+\cdots+s_k|\le k\le N.
   \]
   Consequently, the finite boundary eliminates no sequence counted in \(T_N\).

   The sum over the intermediate places at a fixed sign sequence is
   \[
   \left(\frac12V^{s_N}\right)\cdots
   \left(\frac12V^{s_1}\right)
   =2^{-N}V^{\sum_k s_k}.
   \]
   Multiplication by \(\tau^{\operatorname{changes}(s)}\) and summation proves the formula. At \(N=0\), the empty sequence gives \(T_0(0)=1\) and \(V^0=I\).

   For \(\tau=1\), choosing the \((N+j)/2\) plus signs gives the stated binomial coefficient. The parity restriction is exact.

   **Independent small-\(N\) calculation.** Choose \(N=3\) and the two factors \(0\) and \(-2\). The three sequences with \(j=1\) give contributions \(\tau,\tau,\tau^2\). Reversing every sign gives the same expression at \(j=-1\).

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Forward followed by backward | \(I/4\) | \(I/4\) |
   | \(T_2(0,\tau)\) | \(2\tau\), implicit | \(2\tau\) |
   | \(G_2^\tau\) at \(j=0\) | \(\tau I/2\) | \(\tau I/2\) |
   | \(T_3(\pm3,\tau)\) | 1 | 1 |
   | \(T_3(\pm1,\tau)\) | \(2\tau+\tau^2\) | \(2\tau+\tau^2\) |
   | Interior value at \(\tau=0\) | 0 | 0 |
   | Interior value at \(\tau=-2\) | 0 | \(-4+4=0\) |
   | Endpoint matrices, both factors | \(V^{\pm3}/8\) | \(V^{\pm3}/8\) |
   | \(T_3(j,\tau)\) for even \(j\) | 0 | 0 |

   The remaining ambiguity calculation is exact:
   \[
   (\tau^2+2\tau)-(\tau'^2+2\tau')
   =(\tau-\tau')(\tau+\tau'+2).
   \]
   A singleton recovery set therefore occurs precisely at \(\tau=-1\).

3. **Agreement — M SAYS MORE.** It introduces and evaluates a particular realization of the extra premise.
4. **Uncarried prose:** No identification of this specific realization from S11 or from the measured forward tables alone.

The proof's stated dependence on invertibility alone is correct for the matrix product. Its reduction to the sign polynomial also uses the fixed steps, fixed weights, signed time increments and place-independent turn factor stated in the item.

### M11d — MATHEMATICS

1. **Well formed?** YES. M11c supplies nonempty \(X\), invertible \(V\), the integer step domain and the definition of the whole wave. Exceptional pairs are unordered pairs of distinct complex numbers.
2. **Truth — TRUE.** The general proof checks in full.

   **Run count.** Put \(p=N-l\), \(q=l\), with \(p,q\ge1\). If the signs form \(a\) plus runs and \(b\) minus runs, the number of assignments of their lengths is
   \[
   \binom{p-1}{a-1}\binom{q-1}{b-1}.
   \]
   There are two alternating orders for equal run counts, one when they differ by one, and none otherwise. The number of changes is \(a+b-1\).

   The coefficients of the first six possible positive powers are therefore
   \[
   \begin{array}{c|l}
   \text{Power}&\text{Coefficient}\\ \hline
   1&2\\
   2&N-2\\
   3&2(p-1)(q-1)\\
   4&(p-1)(q-1)(N-4)/2\\
   5&(p-1)(p-2)(q-1)(q-2)/2\\
   6&(p-1)(p-2)(q-1)(q-2)(N-6)/12
   \end{array}
   \]
   For \(l=1,2,3\) these exhaust the required powers. Substitution gives precisely the three polynomials and differences printed in M11d.

   **Necessary pair for \(N\ge4\).** For distinct \(x,y\), put \(s=x+y\) and \(q=xy\), now using \(q\) in the second sense of the document. Equality of \(F_1\) gives
   \[
   s=-\frac2{N-2}.
   \]
   Equality of \(F_2-F_1\), after cancelling its nonzero common factor and \(x-y\), gives
   \[
   4(s^2-q)+(N-4)(s^3-2sq)=0.
   \]
   Equivalently,
   \[
   [4+2(N-4)s]q=4s^2+(N-4)s^3.
   \]
   The coefficient on the left is \(8/(N-2)\ne0\). Substitution gives exactly
   \[
   q=\frac{N}{(N-2)^2}.
   \]
   The roots of \(z^2-sz+q=0\) are
   \[
   z=\frac{-1\pm i\sqrt{N-1}}{N-2}.
   \]

   **Remaining obstruction.** For \(N\ge6\), let \(d=N-2\). Substitution in the final divided difference gives
   \[
   \begin{aligned}
   &6(s^4-3s^2q+q^2)
     +(N-6)(s^5-4s^3q+3sq^2)\\
   &=
   \frac{6(N-2)(16-12N+N^2)
   +(N-6)(-32+32N-6N^2)}
   {(N-2)^5}\\
   &=-\frac{16N(N-1)}{(N-2)^5}.
   \end{aligned}
   \]
   It is nonzero throughout the required domain. The factor \((N-4)(N-5)/6\) cancelled in this step is also nonzero there.

   **Independent classification.**

   | \(N\) | Document's distinct pairs | Independent result |
   |---|---|---|
   | 0 | Every pair | Every pair |
   | 1 | Every pair | Every pair |
   | 2 | None | None |
   | 3 | \(y=-2-x\), \(x\ne y\) | Same |
   | 4 | \(\{(-1+i\sqrt3)/2,(-1-i\sqrt3)/2\}\) | Same |
   | 5 | \(\{(-1+2i)/3,(-1-2i)/3\}\) | Same |
   | Every \(N\ge6\) | None | None |

   For \(N=4,5\), sign reversal leaves only \(F_0,F_1,F_2\) to check. The derived pair satisfies those equalities. For larger \(N\), \(F_3\) separates that pair. This proves necessity and sufficiency.

3. **Agreement — M SAYS MORE.** S11 makes no claim about uniqueness of a complex turn factor.
4. **Uncarried prose:** The identification of these mathematical choices with a measured backward step or with an independently fixed factor.

A stronger result follows from the proof. At every \(N\ge6\), knowledge of the complex transition matrices at just \(j=N-2,N-4,N-6\) suffices to fix \(\tau\) when \(V\) is given. The whole collection of time layers is unnecessary for injectivity.

**DIFFERENCE assessment.** Correct about M11a, M11b under the indicated reading, and the additional choices in M11c.

The line misses the following.

- M11d is a new result beyond S11 and is absent from this DIFFERENCE.
- M11d requires equality of complex values. Squared sizes cannot distinguish \(\tau\) and \(\overline{\tau}\) in the scalar polynomials, since their coefficients are real.
- The time grid and the fixed total path length \(N\) are additional features of M11c.
- The stated nonempty-\(X\) restriction is necessary for its identification claims.
- The antecedent of “this part” in S11 is implicit.

---

## S12

### M12a — MATHEMATICS

1. **Well formed?** YES. A differentiable solution of the constant-matrix equation has a differentiable derivative, so the second derivative exists.
2. **Truth — TRUE.** Differentiating the given equation twice as required gives
   \[
   \psi''=-\frac{H^2}{\hbar^2}\psi.
   \]
   The conjugate satisfies the same second-order equation when \(H^2\) is real. Addition gives the claimed real solution.

   The one-place example checks:
   \[
   i e^{-iEt/\hbar}=\sin(Et/\hbar)+i\cos(Et/\hbar),
   \]
   so \(\phi=2\sin(Et/\hbar)\).

   For real \(H\), conjugation and time reversal give solutions of the same reversed first-order equation. Uniqueness with a given initial vector proves the stated equivalence.

3. **Agreement — M SAYS SOMETHING ELSE.** It distinguishes reality, time symmetry and conjugation.
4. **Uncarried prose:** The unconditional identification of the conjugate with the time mirror and of every resulting real wave with a time-even wave.

The exact stronger condition for time-even \(\phi\), with real \(H\), is
\[
H\operatorname{Im}\psi(0)=0.
\]
Indeed, \(\phi'(0)=2H\operatorname{Im}\psi(0)/\hbar\). Uniqueness of the second-order initial-value problem makes zero initial derivative equivalent to evenness. When \(H\) is invertible, this reduces to real initial data for \(\psi\).

### M12b — MATHEMATICS

1. **Well formed?** YES. The inverse and the differentiability requirements are explicit.
2. **Truth — TRUE.** Substitution of \(\phi''=-H^2\phi/\hbar^2\) yields
   \[
   i\hbar\psi'=\tfrac12(i\hbar\phi'+H\phi)=H\psi.
   \]
   Reality of \(H^{-1}\phi'\) gives the required conjugate sum. The additional calculation establishing recovery of the original \(\psi\) is exact. Symmetry is unnecessary.
3. **Agreement — AGREES** with the recovery formula on the specified domain.
4. **Uncarried prose:** Recovery for every real \(H\), including singular matrices, and recovery from arbitrary real time functions.

For real singular \(H\), the missing information can be exhibited exactly. If \(v\in\ker H\) is real, then \(\psi\) and \(\psi+iv\) have identical \(\phi\) for all time. Thus even the complete real time history cannot determine this component.

### M12c — MATHEMATICS

1. **Well formed?** YES with integer-indexed sequences as in M9b. The inverse is used only under its explicit existence condition.
2. **Truth — TRUE.** Both directions check. In the converse,
   \[
   C\phi_n-S\chi_n=\phi_{n+1}
   \]
   by construction, and commutation gives
   \[
   S\phi_n+C\chi_n
   =S^{-1}(\phi_n-C\phi_{n+1})
   =\chi_{n+1}.
   \]
   Thus the real and imaginary parts agree separately.

   The diagonalization of \(H\) gives
   \[
   S=-O\,\operatorname{diag}(\sin(h_k\varepsilon/\hbar))\,O^T.
   \]
   The condition excludes every integer multiple of \(\pi\), including zero and negative multiples. For the printed one-place example \(H=[\pi\hbar/\varepsilon]\), the matrix \(H\) is invertible and \(S=[0]\).

3. **Agreement — M SAYS MORE.** It establishes a discrete recurrence, recovery formula and a separate invertibility criterion.
4. **Uncarried prose:** Unconditional recovery and unconditional time symmetry.

**DIFFERENCE assessment.** Correct concerning the differential equation, invertibility, symmetry restrictions, the distinction between conjugation and time reflection, and the two meanings of standing.

It misses three qualifications.

- The first second-order conclusion of M12a needs only real \(H^2\), as the item itself establishes.
- The continuous real-wave inverse problem has precisely the invisible imaginary components in \(\ker H\) described above.
- In steps, reality and time symmetry remain distinct. An invertible \(S\) does not by itself impose time symmetry on \(\phi_n\).

---

## S13

### M13a — MATHEMATICS

1. **Well formed?** YES through the hypotheses of M12b and M12c. The nonuniqueness assertion explicitly excludes empty \(X\).
2. **Truth — TRUE.** Separating real and imaginary parts gives the displayed identities. At a specified time, every complex initial vector defines a solution through the matrix exponential, or through integer powers of \(V\) in steps. Distinct imaginary vectors with the same real vector give the same instantaneous \(\phi\).
3. **Agreement — M SAYS LESS.** It reconstructs the complex vector under specific hypotheses.
4. **Uncarried prose:** The independent meaning of momentum and the assertion of standing in the sense of M9b.

### M13b — MATHEMATICS

1. **Well formed?** YES in the continuous setting of M12b. The phase is understood modulo \(2\pi\), and the zero value is explicitly excluded.
2. **Truth — TRUE.** The angle of the displayed ordered pair is precisely the phase. The support statement follows from
   \[
   (H^{-1}\phi')(x)=\sum_yH^{-1}(x,y)\phi'(y).
   \]
   The off-diagonal condition is exact.
3. **Agreement — AGREES** with phase recovery, subject to the stated conditions and the required value of \(\phi(x)\).
4. **Uncarried prose:** Momentum, unrestricted locality and standing.

### M13c — MATHEMATICS

1. **Well formed?** YES on adjacent pairs \(x,x+h\), with \(m\ne0\), \(h>0\) and the specified \(H\). The restrictions on \(m,h,H\) occur after the first display using them. No adjacent pair exists on a singleton, so the assertion for a given neighbouring pair has no instance there.
2. **Truth — TRUE.** The product expansion gives
   \[
   \operatorname{Im}(\overline{\psi(x)}\psi(x+h))
   =\frac14[\phi(x)\chi(x+h)-\chi(x)\phi(x+h)].
   \]
   The result when \(\phi'=0\) follows immediately.

   Differentiation gives the stated sign:
   \[
   \frac{d}{dt}|\psi(a)|^2
   =\frac2\hbar\operatorname{Im}
   (\overline{\psi(a)}(H\psi)(a))
   =-\sum_bJ(a,b).
   \]
   For an adjacent entry \(-\kappa\), equality with \(j\) for every \(\psi\) requires
   \[
   \frac{2\kappa}{\hbar}=\frac{\hbar}{mh}
   \iff
   \kappa=\frac{\hbar^2}{2mh}.
   \]
   Necessity is witnessed by \(\psi(x)=1,\ \psi(x+h)=i\). The common imaginary factor then equals one.

3. **Agreement — M SAYS SOMETHING ELSE.** It proves identities for two specified expressions for flow. It supplies no independent mathematical definition of momentum.
4. **Uncarried prose:** “momentum” and its identification with the displayed expressions.

For arbitrary real symmetric \(H\), the additional exact identity
\[
J(a,b)=-J(b,a)
\]
follows from symmetry and complex conjugation. Consequently, the sum of the derivatives of all squared sizes is zero.

**DIFFERENCE assessment.** Correct about the first-order equations, the role of both \(\phi\) and its change, the spatial dependence through \(H^{-1}\), the absence of a momentum definition, and the coefficient condition.

It misses the distinction between a real \(\phi\) and a time-even \(\phi\) already established in M12a. The word “standing” in S13 still requires that distinction.

The result \(\phi'=0\Rightarrow j=0\) has no general converse. For example, any vector whose entries share one complex phase and have real relative coefficients has zero \(j\) on every edge, while \(\phi'\) can be nonzero.

---

# 3. Two other sentences

## S14

### M14 — MATHEMATICS

1. **Well formed?** The inequality is fully defined for real \(\Delta x\) and positive \(\Delta z\). The phase comparison requires \(\lambda>0\), which is supplied later in the item. The initial source identification uses \(c,\varepsilon,\lambda\) before giving a complete domain for them. Only their stated product \(\Delta z=c\varepsilon>0\) and \(\lambda>0\) enter the comparison.
2. **Truth — TRUE** for the mathematical inequality, strictness, numerical results and accumulated bound. The attribution of the initial expression to the experiment is a separate source claim.

   With \(u=(\Delta x/\Delta z)^2\),
   \[
   1+\frac u2-\sqrt{1+u}
   =
   \frac{u^2}{4(1+u/2+\sqrt{1+u})}.
   \]
   Therefore the exact error is
   \[
   \frac{(\Delta x)^2}{2\Delta z}-(L-\Delta z)
   =
   \frac{(\Delta x)^4}
   {4\Delta z^3(1+u/2+\sqrt{1+u})}.
   \]
   Its denominator is at least \(8\Delta z^3\), with strict inequality for \(u>0\). Both equalities at \(\Delta x=0\) and both strict inequalities elsewhere follow exactly.

   **Independent numerical calculation.**

   \[
   \Delta x=\frac{97440}{10^9}\,\mathrm m,\qquad
   \Delta z=\frac{15}{1000}\,\mathrm m,\qquad
   \lambda=\frac{795}{10^9}\,\mathrm m.
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Largest transverse step | \(97.44\,\mu\mathrm m\) | \(48.72-(-48.72)=97.44\,\mu\mathrm m\) |
   | Longitudinal step | \(15\,\mathrm{mm}\) | \(15\,\mathrm{mm}\) |
   | Length bound, fraction in metres | \(\frac{5094545043}{1525878906250000000000}\) | \(\frac{5094545043}{1525878906250000000000}\) |
   | Length bound, decimal in metres | \(3.33876103938048\cdot10^{-12}\) | \(3.33876103938048\cdot10^{-12}\) |
   | Phase bound | \(\frac{1698181681\pi}{202178955078125}\) | \(\frac{1698181681\pi}{202178955078125}\) |

   The decimal length bound is exact. The phase bound has decimal prefix
   \[
   0.000026387489694112046101842904443811358066\ldots
   \]
   with 42 decimal places displayed by truncation. Its exact value is the fraction times \(\pi\) above.

   For arbitrary \(n\), each signed error in the stated subtraction is nonnegative. Their sum consequently satisfies
   \[
   0\le
   \sum_{k=1}^{n}
   \left[
   \frac{\pi(\Delta x_k)^2}{\lambda\Delta z}
   -\frac{2\pi}{\lambda}(L_k-\Delta z)
   \right]
   \le
   \frac{2\pi}{\lambda}
   \sum_{k=1}^{n}\frac{(\Delta x_k)^4}{8\Delta z^3}.
   \]
   The lower equality occurs precisely when all transverse steps vanish. The same is true of equality with the upper bound.

3. **Agreement — M SAYS SOMETHING ELSE.** It proves an exact bound on the difference between the quadratic phase and the excess-length phase. S14 describes the quadratic expression as a small-angle form.
4. **Uncarried prose:** “pure Geometry” as an exclusive physical interpretation, and independent confirmation of the experimental action assignment.

**DIFFERENCE assessment.** Correct about the bounded approximation and the common \(2\pi n\Delta z/\lambda\) subtraction.

The final statement that the formula contains only a path length and \(\lambda\) needs a further distinction. The quadratic expression is not determined by the single total Euclidean path length.

For example, set \(\Delta z=1\) and take four transverse increments.

- Path A has increments \(0,0,\sqrt8,-\sqrt8\).
- Path B has increments \(\sqrt3,-\sqrt3,\sqrt3,-\sqrt3\).

Both return to the same transverse location. Both have total segment length \(8\). Their sums of squared transverse increments are \(16\) and \(12\), respectively. Their quadratic phases differ.

The individual segment geometry supplies more information than the total length alone.

The displayed inequality itself uses **no approximation**. The identification of the quadratic expression with the length expression incurs precisely the bounded error.

---

## S15

### M15a — MATHEMATICS

1. **Well formed?** YES for \(D>0,\ r>0\) and positive integration variable \(t\). The generalization explicitly permits real \(d\).
2. **Truth — TRUE.** Under
   \[
   s=\frac{r^2}{4Dt},\qquad
   dt=-\frac{r^2}{4D}s^{-2}\,ds,
   \]
   the general integral becomes
   \[
   \begin{aligned}
   I_d
   &=
   \int_0^\infty(4\pi Dt)^{-d/2}
   e^{-r^2/(4Dt)}\,dt\\
   &=
   \frac{r^{2-d}}{4\pi^{d/2}D}
   \int_0^\infty s^{d/2-2}e^{-s}\,ds.
   \end{aligned}
   \]
   At zero the exponent must exceed \(-1\), giving \(d>2\). At infinity the exponential ensures convergence for every real \(d\).

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Three-dimensional prefactor before the remaining integral | \(\frac1{4\pi^{3/2}Dr}\) | \(\frac1{4\pi^{3/2}Dr}\) |
   | Remaining integral for \(d=3\) | \(\sqrt\pi\) | \(\Gamma(1/2)=\sqrt\pi\) |
   | Three-dimensional result | \(\frac1{4\pi Dr}\) | \(\frac1{4\pi Dr}\) |
   | General result | \(\frac{\Gamma(d/2-1)}{4\pi^{d/2}D}r^{2-d}\) | \(\frac{\Gamma(d/2-1)}{4\pi^{d/2}D}r^{2-d}\) |
   | Convergence | \(d>2\) | \(d>2\) |

   The inverse first power occurs exactly at \(d=3\), since \(2-d=-1\).

3. **Agreement — M SAYS LESS.** It proves the exact integral for a specified positive integrand.
4. **Uncarried prose:** The identification of that integrand with the sum over all paths between the two places, and the assertion for unspecified path contributions.

### M15b — MATHEMATICS

1. **Well formed?** YES for the stated \(D,r,m,\hbar\). The convergence generalization concerns the stated replacement of the time exponent.
2. **Truth — TRUE.** The substitution gives
   \[
   (4\pi D)^{-3/2}|a|^{-1/2}
   \int_0^\infty s^{-1/2}e^{i\operatorname{sign}(a)s}\,ds,
   \qquad a=\frac{mr^2}{2\hbar}.
   \]
   The definite integral used in the proof is the correct classical oscillatory Gamma integral,
   \[
   \int_0^\infty s^{-1/2}e^{\pm is}\,ds
   =\sqrt\pi e^{\pm i\pi/4}.
   \]
   Substitution gives exactly
   \[
   \frac{e^{i\operatorname{sign}(m)\pi/4}}{8\pi D^{3/2}r}
   \sqrt{\frac{2\hbar}{|m|}}.
   \]

   For real \(d\), the transformed power is \(s^\alpha\), with \(\alpha=d/2-2\). At zero, convergence requires \(\alpha>-1\). At infinity, decreasing amplitude tending to zero gives convergence for \(\alpha<0\). The printed intervals with \(\cos s\ge1/2\) have length \(2\pi/3\) and supply increments at least \(\pi/3\) when \(\alpha\ge0\) and \(s\ge1\). This proves failure of the improper-integral Cauchy condition.

   Thus the exact domain is \(2<d<4\). Absolute convergence would require both \(d>2\) and \(d<2\), so there is no such real \(d\).

3. **Agreement — M SAYS LESS.** It proves the inverse-distance dependence for a specified oscillatory integral with a prescribed time weighting.
4. **Uncarried prose:** Derivation of the integrand from the path sum, its identification with the tested formula over arbitrary durations, and a general assertion independent of contribution sizes and phases.

**DIFFERENCE assessment.** The principal qualifications are correct.

The two-place example checks exactly:
\[
u=\frac{\sqrt5-1}{2},\qquad
u^2+u=1,\qquad
\frac{u}{1-u^2}=1.
\]

There are four additional findings.

- Both integrals exclude \(r=0\).
- M3b defines sums for integer numbers of steps. Neither M15 item supplies a correspondence between step count and the continuous integration measure.
- The reference to the tested formula in the second numbered qualification goes beyond the proved identification. A complex phase alone does not select the integrand in M15b.
- The failure of a universal inverse-distance conclusion on finite sets can be shown for whole classes. Every diagonal \(U\) gives zero between distinct points at every step. Every nonzero distance has a nonzero reciprocal.

**Smallest instance for that failure of S15's general finite reading:** Two points at distance one and \(U=0\). Every power has zero off-diagonal entries. Their sum is zero.

There is also a stronger finite existence result. For any finite set with specified symmetric positive distances between distinct points, put \(B_{ab}=1/r_{ab}\) off the diagonal and zero on it. Choose a real \(c\) large enough that every eigenvalue of \(A=cI+B\) exceeds \(1/2\). Then
\[
U=I-A^{-1}
\]
has every eigenvalue strictly between \(-1\) and \(1\), and
\[
\sum_{n=0}^{\infty}U^n=A.
\]
Thus the off-diagonal sums can be exactly inverse to all the specified distances simultaneously. The choice of table determines that result.

---

# 4. Standing and stability

## S16

### M16a — MATHEMATICS

1. **Well formed?** YES. The identity includes \(n=0\).
2. **Truth — TRUE.** For invertible \(V\),
   \[
   (V^{-1})^nV^n=V^{-n}V^n=I.
   \]
   The resulting trip table is unitary even when \(V\) itself lacks that property.
3. **Agreement — AGREES** for the specified inverse return.
4. **Uncarried prose:** The choice of the inverse as the return step.

### M16b — MATHEMATICS

1. **Well formed?** YES. The spectral selection statement is explicitly restricted to \(n\ge1\).
2. **Truth — TRUE.** The outward and return products multiply to \(V^{2n}\). Orthogonality of the spectral components gives
   \[
   \|(V^{2n}-I)\psi\|^2
   =\sum_\mu|\mu^{2n}-1|^2\|P_\mu\psi\|^2.
   \]
   It vanishes precisely on the stated direct sum. The zero vector is included as the empty sum.
3. **Agreement — M SAYS SOMETHING ELSE.** Only selected waves return unless \(V^{2n}=I\).
4. **Uncarried prose:** Unconditional return of every wave.

### M16c — MATHEMATICS

1. **Well formed?** YES as the stated product of the two step matrices on \(X\), with the sign sequence beginning without a prior direction. If evaluated on a particular finite grid of M11c, the grid must contain the outward excursion.
2. **Truth — TRUE.** There is exactly one sign change in \(+^n-^n\) for \(n\ge1\). Consequently,
   \[
   C=\tau(1/2)^{2n}V^{-n}V^n
   =\tau4^{-n}I.
   \]
   For nonzero \(\psi\), \(C\psi=\psi\) is equivalent to \(\tau=4^n\).
3. **Agreement — M SAYS SOMETHING ELSE.** Exact return now imposes a specified condition on \(\tau\).
4. **Uncarried prose:** Unconditional return independent of step weight, turn factor and trip length.

**DIFFERENCE assessment.** Correct for all three individual trip constructions.

It misses two consequences.

- A single constant \(\tau\) in M16c cannot make every outward length \(n\ge1\) return a nonzero wave unchanged, since \(4^n\) differs for distinct \(n\).
- Repeated trips carrying the previous direction through the join give extra turns. For \(r\ge1\), concatenating \(r\) copies of \(+^n-^n\) gives \(2r-1\) turns. Its factor is
  \[
  4^{-nr}\tau^{2r-1}I.
  \]
  The \(r\)th power of the isolated-trip table gives \(4^{-nr}\tau^r I\). These generally differ.

In particular, a one-trip fixed vector of the isolated M16c table need not remain fixed under repeated concatenated paths with the direction retained.

---

## S17

### M17a — DEFINITION

1. **Well formed?** YES under the unitary trip setting of section 4. The projection is defined in M7e.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It specifies one mathematical meaning of stable.
4. **Uncarried prose:** “needs to be” and any necessity for selecting a stable wave.

### M17a′ — MATHEMATICS

1. **Well formed?** YES. The unitary setting covers every case used in M7e.
2. **Truth — TRUE.** An orthogonal projection fixes precisely its range. The error estimate applied to a vector gives
   \[
   \left\|\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi\right\|
   \le\frac{2\|\psi\|}{Rg}
   \]
   whenever \(g\) is needed. The remaining case has zero error.
3. **Agreement — M SAYS MORE.** It characterizes the stable vectors and proves convergence to their projected part.
4. **Uncarried prose:** Necessity that the initial wave itself be stable.

### M17b — MATHEMATICS

1. **Well formed?** YES. The first assertion excludes zero eigenvectors. \(R\) and \(k\) have the positive integer domains already used in the cited items.
2. **Truth — TRUE.** For an eigenvector,
   \[
   \sum_{r=0}^{R-1}C^r\psi=S_R(\mu)\psi.
   \]
   Unitarity supplies \(|\mu|=1\). The bound and exact cancellation at multiples of \(k\) follow from M7c.

   For a general vector, orthogonality gives
   \[
   \|(C-I)\psi\|^2
   =\sum_\mu|\mu-1|^2\|P_\mu\psi\|^2.
   \]
   The stated condition is necessary and sufficient.
3. **Agreement — M SAYS MORE.** It provides exact stability and cancellation criteria.
4. **Uncarried prose:** A mathematical requirement that the wave be stable.

**DIFFERENCE assessment.** Correct. None of these three items proves necessity of stability.

The distinction between a wave and its stable part is exact. For example, \(C=\operatorname{diag}(1,-1)\) and \(\psi=(1,1)\) give \(P\psi=(1,0)\ne\psi\). The average converges while the original wave fails the stability test.

---

## S18

### M18 — MATHEMATICS

1. **Well formed?** YES in the supplied product setting. The nonzero eigenvectors imply nonempty factor sets. The availability of a prescribed eigenvalue for a particular table depends on its spectrum.
2. **Truth — TRUE.** Direct multiplication gives
   \[
   (C_A\otimes C_B)(\psi_A\otimes\psi_B)
   =\mu_A\mu_B(\psi_A\otimes\psi_B).
   \]
   The product vector is nonzero. Its stability is therefore equivalent to \(\mu_A\mu_B=1\).

   Since \(|\mu_A|=1\), the matching value is \(\overline{\mu_A}\). Orthogonal spectral decompositions of both factors give
   \[
   \ker(C_A\otimes C_B-I)
   =
   \bigoplus_{\mu\nu=1} E_A(\mu)\otimes E_B(\nu).
   \]
   The proof covers vectors that are sums of products.

3. **Agreement — M SAYS SOMETHING ELSE.** It proves one-trip stability of a combined vector, with a factor that can separately have a longer period.
4. **Uncarried prose:** Identification of a particular factor as the carrier, a required second physical component, and the suggestion that the carrier alone meets the one-trip stability test.

**DIFFERENCE assessment.** Correct about the product restriction, matching factors, the need for the matching spectral value, and the absence of a root-of-unity restriction on combined stability.

One clause needs correction as a finding. The unqualified assertion that the sum over trips leaves \(P\psi\) does not follow from the mathematics. M17a′ proves the assertion for the limiting **average**.

For the printed example,
\[
C=\operatorname{diag}(1,-1),\qquad\psi=(1,1),
\]
the exact unaveraged sum is
\[
\sum_{r=0}^{R-1}C^r\psi
=
\left(R,\frac{1-(-1)^R}{2}\right).
\]
It does not tend to \((1,0)\). Division by \(R\) gives the stated limiting projection.

A stronger general result directly addressing multiple trips follows from M17b. For any unitary \(C\),
\[
C^k\psi=\psi
\iff
\psi\in\bigoplus_{\mu^k=1}E(\mu).
\]
A nonzero vector closes over some finite number of trips precisely when every spectral value present in it has finite multiplicative order. Its least positive return count is the least common multiple of those orders.

This conclusion needs no product decomposition.

---

## S19

### M19a — DEFINITION

1. **Well formed?** The relation is defined for \(L,\lambda>0\). The word “part” lacks an explicit nonzero requirement. A zero vector satisfies multiplication by every \(\mu\). For a nonzero eigenvector the multiplier is unique, while \(\lambda\) need not be unique.
2. **Truth:** —
3. **Agreement — M SAYS LESS.** It introduces a relation between a positive length, wavelength and trip multiplier.
4. **Uncarried prose:** A range of permitted wavelengths, physical occurrence, importance and historical novelty.

### M19b — MATHEMATICS

1. **Well formed?** YES as a statement about the multiplier of M19a. Positivity of \(L,\lambda\) ensures that all relevant integral quotients are positive.
2. **Truth — TRUE.** The exact exponential criterion is
   \[
   e^{2\pi ix}=1\iff x\in\mathbb Z.
   \]
   Both substitutions in the printed proof have positive arguments. Therefore
   \[
   \mu^k=1
   \iff \frac{kL}{\lambda}=j,\quad j\in\mathbb Z_{\ge1}
   \iff \lambda=\frac{kL}{j}.
   \]
   Setting \(k=1\) gives the one-trip set. Taking the union over all \(k\ge1\) gives \(L\mathbb Q_{>0}\).

   For \(\lambda=(p/q)L\) in lowest terms,
   \[
   \mu^k=1\iff p\mid kq\iff p\mid k.
   \]
   The least positive count is exactly \(p\).

3. **Agreement — M SAYS MORE.** It characterizes the arithmetic set exactly, including its one-trip subset and lengths exceeding \(L\).
4. **Uncarried prose:** The significance and novelty of the range, its actual realization by a given table, and any interpretation as an interval.

**DIFFERENCE assessment.** Correct about the least count, countability, density, absence of an interval, and the restriction to available eigenvalues.

It misses two further distinctions.

- For a fixed nonzero eigenvector with multiplier \(e^{2\pi i\alpha}\), \(0\le\alpha<1\), every admissible wavelength obeys
  \[
  \lambda=\frac{L}{j+\alpha},
  \qquad j\in\mathbb Z,\quad j+\alpha>0.
  \]
  The multiplier alone need not distinguish these wavelengths.
- Combined one-trip stability in M18 also permits \(\lambda/L\) irrational when the second multiplier is the complex conjugate. Such a first factor never closes separately over a finite number of trips.

A fixed finite trip table has only finitely many eigenvalues. Its separately closing wavelengths form a finite union of the corresponding sequences above. The dense set of M19b describes the possibilities across multipliers.

---

# A. Hidden premises and dependencies

The following table distinguishes mathematical dependencies already supplied elsewhere in the document from assumptions that would be needed for stronger interpretations.

| Items | Dependency or missing premise | Status and consequence |
|---|---|---|
| M1′, M3c, M3e, M5a′ | Empty-product, empty-sum and finite-index conventions | Supplied in section 0 or ordinary finite mathematics |
| M2c | Strict increase of the time layers | Supplied in Level 1 |
| M6 | Chosen initial direction \(\varnothing\), fixed \(\tau\), and last nonzero direction update | Explicit in M6 |
| M7b–M7c | Repetitions use the unsigned-by-turn product \(\phi_U\) | Explicit in M7a |
| M7e | Euclidean norm and finite-dimensional unitary spectral decomposition | Mathematical convention and theorem. Unitarity is explicit |
| M8a | All zero-step turn counts vanish | DERIVED from M4. The short printed proof cites only the empty step product |
| M9.0–M9c | Symmetric unitary \(V\) | Supplied in section 2 |
| M9.0 | Choice of real angles for eigenvalues | Mathematical existence. Uniqueness is absent |
| M10b | The given \(K_k\), with support only between successive time layers | Supplied in Level 1 |
| M10c | A real place coordinate with its ordinary signed differences | Supplied by the numerical place setting and the displayed differences |
| M10c numerical example | Unit step sizes, specified phase, equally spaced places and fixed numerical inputs | Explicit calculation assumptions |
| M10d | Initial time layer, five available forward steps and a linearly ordered place coordinate | Supplied by the experiment-specific context |
| M11a | Identification of the finite recursion with the named wave | DEFINITION M10a |
| M11c | A single invertible \(V\), its inverse, equal weights, signed unit steps, fixed turn factor and initial time zero | Explicit choices. They do not follow from M2b |
| M11d | Nonempty \(X\), known \(V\), complex transition values | Explicit or inherited from M11c |
| M12a–M12b | Time-independent matrices and uniqueness of finite constant-coefficient differential equations | Supplied matrix setting and mathematical theorem |
| M12c | Integer-indexed sequences with the required neighbours available | Inherited from the discrete setting. The item would need boundary qualifications on a finite truncated sequence |
| M13a | Existence of solutions with arbitrary complex initial data | DERIVED from the exponential or invertible discrete evolution |
| M13b | Phase modulo \(2\pi\) at nonzero values | Mathematical convention |
| M13c | The specified expression for \(j\) | IMPORT, explicitly used as a definition. Identifying it with momentum requires further mathematics |
| M14 | Experimental attribution of the starting action | IMPORT. The inequality is independent of this attribution |
| M14 | Positive \(\lambda\), common positive longitudinal increment and Euclidean segment length | Explicit in the item, with some restrictions appearing after first use |
| M15a–M15b | Particular continuum integrands and integration measure | Explicit mathematical hypotheses. No derivation from M3b is supplied |
| M15a–M15b | Gamma and oscillatory Gamma integral identities | Mathematical identities. Their physical interpretation carries no part of the integration proof |
| M16a–M16c | Choice of return step and treatment of the initial direction | Conditional choices of the trip |
| M16c | Sufficient time-grid extent if interpreted literally inside M11c | Required for that finite-grid interpretation |
| M17a′–M17b | Unitary \(C\) | Supplied in section 4 |
| M18 | Product point set, tensor product trip and matched spectral values | Explicit. General trip tables are not shown to possess this structure |
| M19b | Relation between wavelength and trip phase | DEFINITION M19a. Its physical applicability is outside the exponential identity |

## A.1 Substantive assumptions that the mathematics does not establish

| Assumption | What depends on it |
|---|---|
| Every coordinate admits supported steps both ways | M2b and M11b as model premises |
| The measured forward formula determines a backward step | Any experimental identification of M11c |
| One common factor applies to every turn in a coordinate | Application of M5a beyond its definition |
| The isolated-trip product can be repeated without remembering direction | Identifying powers of the M16c trip with uninterrupted repeated paths |
| A limiting trip average represents the physical selection of waves | The necessity suggested in S7 and S17 |
| The continuum integrands of M15 represent the finite path sums | The general all-path identification in S15 |
| Carrier and signal correspond to the two factors of M18 | The physical interpretation in S18 |
| The multiplier relation of M19a selects the wavelengths that actually occur | The realization claim suggested in S19 |

None of these assumptions is needed to establish the corresponding conditional algebraic identities.

---

# B. Generality and approximations

## B.1 Special settings and their exact reach

| Item | Generality finding |
|---|---|
| M1–M6 | Arbitrary finite nonempty point sets and finite coordinate sets, with M6 initially treating one distinguished coordinate |
| M2b | Can be unsatisfiable for a valid section 0 setting |
| M3f | One experiment with 17 places and five steps |
| M5a | One fixed factor per coordinate. It excludes variation of the factor with the location or path history beyond the count |
| M7a–M7c | Repetition of one fixed closed path. No sum over different closed paths is derived there |
| M7e | Arbitrary finite unitary trip tables. The result concerns arithmetic averages |
| M8a | Arbitrary \(|\iota|\). No derivation of 16 |
| M9.0–M9c | Symmetric unitary step tables. The cosine form concerns a pair of monotone evolution families |
| M10a–M10b | Arbitrary Level 1 tables, including nonunitary or nonsymmetric ones |
| M10c | Two steps on a line for the deletion identity. One specified endpoint for the numerical calculation |
| M10d | The numerical instance has a general proof for arbitrary \(P,n,\alpha,\beta\) |
| M11c | Arbitrary path length in a specified homogeneous two-direction construction. Its matrix calculation needs only invertibility |
| M11d | Every permitted \(N\), over complex turn factors, with the given M11c construction. The values \(2,3,4,5,6\) arise from the mathematics |
| M12a–M12b | Arbitrary finite \(X\). The principal real-matrix results extend beyond symmetry |
| M12c | The stated discrete matrix setting. The inverse condition excludes exactly the listed spectral values |
| M13a–M13b | Recovery on the domains of M12b and M12c. Phase requires a nonzero complex value |
| M13c | The first flow expression uses a row of equally spaced places. The subsequent identity for \(J\) covers arbitrary finite place sets with real symmetric \(H\) |
| M14 | Every real transverse displacement and positive longitudinal increment. Accumulation covers arbitrary finite path length |
| M15a | Every real \(d>2\) for the given positive integral |
| M15b | Exactly \(2<d<4\) for ordinary improper convergence. Three is the only integer in that interval |
| M16a | Every invertible \(V\) |
| M16b | Every unitary \(V\), with the stated return choice |
| M16c | Isolated trips of arbitrary positive outward length, with the stated weights and initial direction |
| M17a′–M17b | Every finite unitary trip table, including the empty index set where applicable |
| M18 | Arbitrary finite product settings. The factorization is a genuine restriction |
| M19b | Every positive \(L,\lambda\) under M19a. The arithmetic set concerns possible multipliers across choices of trip table |

## B.2 Approximation findings

**M10c.** The finite exponential sum is an exact calculation from the specified inputs. Its two six-place decimals are correctly rounded and explicitly labelled as display values. The calculation contains no measured experimental distribution. Its stated status as a calculation is correct.

**M14.** The inequality, its strictness conditions, rational bound, terminating decimal length bound and phase bound are exact. The quadratic formula is an approximation to the segment excess-length phase whenever the transverse displacement is nonzero. The document supplies a rigorous error bound. The approximation is not an equality.

**M7c and M7e.** The displayed inequalities are exact. Convergence in the limit does not imply exact cancellation at a finite number of repetitions.

**M3f and M10e.** The experimental percentages are reported source values. Their printed precision, uncertainty provenance and statistical meaning cannot be checked independently here. The reported qualitative comparison supplies no numerical error bound for the five-step camera distribution.

**M15a and M15b.** Both are exact integrals. Neither calculation contains a discretization estimate or a limiting derivation from the finite path sum.

No intermediate rounding was needed for any of the exact mathematical results checked.

---

# C. Consistency

## C.1 Statements that cannot hold together under the same interpretation

| Items | Finding |
|---|---|
| M2b and M2c | A Level 1 table cannot satisfy both-way support in \(t\). The document explicitly recognizes this distinction |
| M2b and M11a | The same exclusion applies. M11b names the extension |
| S4 and M4 | Immediate-step comparison and comparison with the last nonzero move differ when a rest lies between opposite moves |
| S6 and M6 | Two named directional parts omit the initial or no-move part of the construction |
| S7 and M7c | Universal cancellation fails for \(|z|>1\), and finite exact cancellation has the stated root condition |
| S7 and M7e | An unqualified surviving-wave assertion exceeds convergence of unitary trip averages |
| S9 and M9c | The absolute exclusion of option A fails for every nonzero vector in \(\ker(V^2-I)\) |
| S10 and M10d | The count is a combinatorial result. Its classification as observation is unsupported |
| S12 and M12a | Complex conjugation and reflection in time agree under the stated initial-data condition. A real solution can fail to be even |
| S12 and M12b | Real \(H\) alone does not ensure recovery |
| S13 and M13c | The sentence identifies momentum. The mathematics defines and relates flow expressions |
| S14 and M14 | An exact total-length interpretation fails for nonzero transverse displacement. The bounded small-angle interpretation is consistent |
| S15 and M15a–M15b | The inverse-distance calculations are exact for their stated integrands. The general path-sum identification is absent |
| S16 and M16b–M16c | Unconditional return fails for the stated classes of trips outside their exact fixed-vector conditions |
| S17 and M17a′–M17b | The mathematics characterizes stability without establishing its necessity |
| S18 DIFFERENCE and M17a′ | The unaveraged trip sum generally fails to converge to \(P\psi\). The average does converge |
| General repeated-trip use of M16c and M4–M5a | Carrying direction through trip boundaries produces extra turn factors |
| S19 and M19b | A dense countable arithmetic set contains no interval of positive length. Occurrence for any one table is separately restricted |

The mathematical results M7d and M9b use different definitions of standing. Their distinction is recorded. They do not contradict each other.

The same holds for M16a, M16b and M16c. Their return steps or weights differ.

M11c and M11d agree at every overlapping value of \(N\). The exceptional pairs at four and five add information without altering the earlier classifications.

## C.2 Items whose labels need qualification

**M3f — OBSERVED.** The block combines attributed postulates, calculations from measured steps, reported comparisons with theory, instrument readings and a qualitative source statement. Its internal distinctions are valuable. The OBSERVED label does not apply equally to every assertion in the block.

**M5b — NOT FIXED.** The stated uncertainty about the actual factors is consistent with conditional recoverability in M6, M11c and M11d. Availability of the necessary complex values is a separate question. No contradiction follows.

**M10e — OBSERVED.** The camera distribution is the reported observation. Its comparison with a calculated distribution is a source assessment. The number of paths is mathematics.

**M13c — MATHEMATICS.** The algebra is proved. The initial identification of \(j\) is a definition supplied from outside the derivation and expressly acknowledged as such.

**M14 — MATHEMATICS.** The inequality and numerical comparison are mathematical results. The initial experimental attribution is a source claim within the same block.

**M19a — DEFINITION.** The multiplier relation is a legitimate definition. It does not assign a unique wavelength to each nonzero part, and zero parts require separate care.

There is no contradiction between the proved mathematical conclusions themselves when their stated settings and distinct definitions are retained.

---

# Appendix D. Open Gaps and What Is Required to Close Each

| Exact gap | Why it matters | Current status | What would close it |
|---|---|---|---|
| M2b, M11b — backward supported steps in \(t\) | Determines whether the extension is selected | Model premise | A derivation of the relevant nonzero entries of \(U\), or observations that distinguish them |
| M3f, M10e — quantitative comparison with the camera | Determines the strength of the reported agreement | One qualitative source statement described | Camera values, calculated values, normalization and uncertainties for every endpoint |
| M5b — actual turn factors | Determines which weighted sum applies | Conditional uniqueness results | Specified complex data and an injectivity calculation for the actual tables and unknown factors |
| M6 — minimum required direction information | Determines whether the construction is minimal | A sufficient construction and a conditional obstruction | A general minimality argument for the permitted class of step-by-step representations |
| M7a–M7e — individual path closure versus standing vectors | Determines whether either selection identifies the other | Separate results for products and matrix averages | A derivation relating the individual products to the fixed subspace of the chosen trip table |
| M8 — number and numerical interpretation of coordinates | Determines whether one point has the particular coordinate description in S8 | Arbitrary finite coordinate count | A derivation of the count and the required compatible coordinate functions |
| M11c — actual backward step and equal weights | Determines the applicability of M11d | Specific conditional construction | Independent derivation or identification of both directed step matrices and the turn weighting |
| M13c — momentum | Determines whether S13's claim follows | Flow identities only | A mathematical definition of momentum and a derivation relating it to the recovered wave |
| M14 — source action assignment | Determines whether the exact bound applies to the stated experimental formula | Source attribution in the supplied text | The original expression and its parameter definitions, verified against the source |
| M15a–M15b — finite sums to continuum integrals | Determines whether S15 follows | Two exact conditional integrals | A specified sequence of finite sums and a demonstrated limit giving the integrand and duration measure |
| M16c — repeated trips | Determines whether the isolated fixed-vector result survives concatenation | Extra boundary turns occur | Composition retaining the relevant direction state, followed by its exact fixed-vector analysis |
| M17 — necessity of stability | Determines whether every admissible wave must be fixed | Exact characterization and limiting averages | A derivation that admissible waves lie in \(\ker(C-I)\) |
| M18 — physical factorization | Determines whether the matched-product result applies to the carrier and signal | Conditional tensor product calculation | A derivation identifying the point sets, trip factors and corresponding vectors |
| M19 — realized wavelengths | Determines which members of the arithmetic set occur | Exact multiplier criterion | The spectrum of the applicable trip table and the correspondence between its parts and wavelengths |

**Final assessment.** The mathematical proof additions in version 0.8 are sound. The most consequential remaining distinctions are between a fixed-length sum and an average over repetitions, between isolated and concatenated trips, between complex-wave recovery and recovery from squared sizes, and between the exact continuum integrals and the finite path sums.

**54 items checked — 35 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP. The other 19 items have non-MATHEMATICS labels.**

**Source-term marks written — 0.**