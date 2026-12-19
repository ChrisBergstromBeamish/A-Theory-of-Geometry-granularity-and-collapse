# Mathematical check of version 0.6

I checked all 49 items from the supplied document alone. Of these, 30 carry the label MATHEMATICS. I have separated mathematical truth, completeness of definitions, and agreement with the prose. A correct calculation does not establish an interpretation attached to it.

The principal findings are these.

- The corrected factor \(1/4\) in M11c is correct.
- The printed DIFFERENCE under S5 still makes a claim contradicted by M11c.
- M7e needs attention in the empty-set case.
- M10d counts sequences of places. M1 counts sequences of points. In Level 1 these are different sets.
- M14 gives an exact inequality. Its numerical value checks.
- Both continuum integrals in M15 are correct. Neither is derived from the finite path sum in this document.
- The distinction between closing after several trips and being unchanged after one trip is mathematically exact.

## Assessment conventions

Each block below has four entries.

1. **Form** checks definitions and domains.
2. **Truth** checks the mathematical assertion and proof. A dash means the item carries another label.
3. **Agreement** compares the item with its sentence.
4. **Uncarried** identifies prose for which the item supplies no mathematics.

I assess an explicit special case within its stated setting. I also identify where that setting is narrower than the sentence.

I count ordinary established mathematical identities, finite-dimensional spectral decomposition, and elementary calculus as available mathematics. I do not assume any additional physical premise.

## Preliminary check of section 0

The principal definitions are sufficient for finite path sums, with the following qualifications.

- The coordinate criterion is correct. If \(\delta_i(b,a)=c_i(b)-c_i(a)\), the three differences telescope. Conversely, fix \(o\in\Omega\) and put \(c_i(a)=\delta_i(a,o)\). The stated triangle identity gives
  \[
  \delta_i(b,a)=\delta_i(b,o)-\delta_i(a,o)=c_i(b)-c_i(a).
  \]
  The function \(c_i\) is determined only up to an additive constant.
- A finite coordinate set can be empty. Statements naming \(t\) require \(t\in\iota\), as section 0 specifies.
- Level 1 requires \(X\ne\varnothing\) because \(\Omega\ne\varnothing\).
- The heading “every set is finite” cannot literally include the real numbers, complex numbers, or all the indexing sets used later. Finiteness applies to the underlying sets of points and coordinates.
- A path under M1 is permitted to contain steps whose table entries vanish. This distinction matters in M6, M10 and M11.
- Section 0 does not specify a distance, a continuum limit, a choice of coordinate origins, or an identification of a physical wave with a particular mathematical function.

---

# 1. The five lines

## M1 — DEFINITION

1. **Form — YES.** The definitions cover \(n=0\). The cardinality is \(|\Omega|^{n+1}\), including \(|\Omega|\) paths of zero steps.
2. **Truth —** —. The accompanying cardinality assertion follows from the independent choice of \(n+1\) points.
3. **Agreement — M SAYS MORE.** It specifies all maps, endpoints, cardinality, and zero-step paths.
4. **Uncarried —** None of the mathematical content of S1.

The statement that \(k\) is not a coordinate is correct as a distinction between roles. Literal set disjointness is absent. For example, \(\iota=\{1\}\) is permitted, and the first step also has index \(1\).

## M2a — DEFINITIONS

1. **Form — YES.** A zero signed step is neither up nor down. The zero table satisfies the forward-only condition vacuously.
2. **Truth —** —.
3. **Agreement — M SAYS LESS.** It defines the two possibilities without asserting their occurrence.
4. **Uncarried —** “may go either way in every coordinate” and the actual occurrence of both directions in \(t\).

## M2b — MODEL PREMISE

1. **Form — YES**, with \(t\in\iota\) whenever the particular assertion about \(t\) is made.
2. **Truth —** —. This is an explicit starting premise.
3. **Agreement — AGREES**, if “may” means that some nonzero table entries realize each direction in each coordinate.
4. **Uncarried —** Any stronger reading in which both directions must be available from every point, or every combination of coordinate directions must be available together.

There are settings in which the premise cannot hold. A coordinate with \(\delta_i\equiv0\) is one whole class. The smallest instance has one point and one coordinate.

## M2c — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** The support condition on \(U\) forces \(k'=k+1\). Strict ordering of the times gives \(\delta_t>0\). There is no negative signed step with nonzero table entry. This also covers \(M=0\) and zero tables.
3. **Agreement — M SAYS SOMETHING ELSE.** It establishes the failure of S2 within Level 1.
4. **Uncarried —** The occurrence of backward steps in \(t\).

The conclusion that M2b extends beyond Level 1 is exact.

## M3a — DEFINITION

1. **Form — YES.**
2. **Truth —** —.
3. **Agreement — AGREES.** It specifies the product and its empty case.
4. **Uncarried —** The identification with the tested formula requires M3f.

## M3b — DEFINITION

1. **Form — YES.** Section 0 explicitly preserves multiplicities. An empty sum is zero.
2. **Truth —** —.
3. **Agreement — M SAYS MORE.** It introduces the sum over fixed endpoints and fixed step count.
4. **Uncarried —** The experimental identification.

An important distinction is that every path is included, including paths whose products vanish.

## M3c — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** The zero-step case gives the identity matrix. For the induction step, partitioning by the penultimate point gives
   \[
   G_{n+1}(b,a)=\sum_m U(b,m)G_n(m,a).
   \]
   Substitution of the induction hypothesis gives precisely \(U^{n+1}\). No path is lost or counted twice.
3. **Agreement — M SAYS MORE.** It proves the equivalence between the full sum and repeated matrix multiplication.
4. **Uncarried —** The experimental identification.

The proof holds for arbitrary finite complex tables, including singular and zero tables.

## M3d — DEFINITION

1. **Form — YES.** The restriction \(Z_n(a)>0\) excludes every zero denominator.
2. **Truth —** —. Nonnegativity and total sum one follow immediately.
3. **Agreement — M SAYS MORE.** It attaches normalized squared sizes to the path sum.
4. **Uncarried —** S3 does not establish that these numbers describe registered experimental frequencies.

## M3e — MATHEMATICS

1. **Form — YES**, with \(\theta_j\) understood as real angles.
2. **Truth — TRUE.** Expansion of the squared modulus gives the diagonal terms and the unordered pairs. For equal sizes,
   \[
   z_j\overline{z_l}=A^2e^{i(\theta_j-\theta_l)}.
   \]
   Taking the real part proves the second identity. Empty and singleton families are covered.
3. **Agreement — M SAYS MORE.** It proves the precise form of the squared sum and its pair terms.
4. **Uncarried —** Nothing in S3 establishes equal sizes or the experimental correspondence.

The result holds for arbitrary complex families. Equal sizes are needed only for the cosine formula with a common coefficient.

## M3f — OBSERVED

1. **Form — PARTIAL.** The source, reported reading method, grid and reported figures are identified. The underlying readings, uncertainty calculations, fidelity calculations and individual actions are unavailable in the supplied message.
2. **Truth —** —. The requested arithmetic checks exactly.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | \(17^4\) | 83,521 | 83,521 |
   | \(17^5\) | 1,419,857 | 1,419,857 |

3. **Agreement — M SAYS MORE.** It reports a particular experimental implementation, two postulates and several numerical comparisons.
4. **Uncarried —** An independent verification of the experimental claims and their extension to every possible step table.

**Label finding.** The camera readings, calculated products, postulates and experimental interpretations have different mathematical status. The item distinguishes them in its prose, though the single OBSERVED heading covers all of them.

The reported \(94.4\%\) and \(94.9\%\) remain different reported numbers. The message gives no basis for choosing between them.

## M4 — DEFINITION

1. **Form — YES.** When fewer than two steps move in the coordinate, the count is zero.
2. **Truth —** —.
3. **Agreement — M SAYS SOMETHING ELSE.** The comparison is with the preceding nonzero movement in that coordinate.
4. **Uncarried —** The literal requirement that the immediately preceding step be the one against which the turn is measured.

**Printed DIFFERENCE — Correct.** The smallest sequence exhibiting the difference has signs \(+,0,-\).

One additional distinction is that M4 counts turns separately in each coordinate. A single step can contribute turns in several coordinates. S4 does not specify how those are counted together.

## M5a — DEFINITION

1. **Form — YES.** Section 0 settles \(0^0=1\). For \(\tau_i=0\), the angle is nonunique and has no effect on the product.
2. **Truth —** —. The assertion for all \(\tau_i=1\) follows directly.
3. **Agreement — M SAYS MORE.** It specifies a constant factor per coordinate, repeated multiplicatively for each counted turn.
4. **Uncarried —** “we can fix from the Schrödinger wave.”

The definition also permits zero factors and simultaneous turns in multiple coordinates.

## M5b — NOT FIXED

1. **Form — PARTIAL.** The numbers being discussed are defined. “Nothing on file” extends beyond what can be audited from the supplied document.
2. **Truth —** —. Its identification claim requires the distinction between the shape and the complex magnitude of a wave.
3. **Agreement — M SAYS SOMETHING ELSE.** S5 claims that the number can be fixed. M5b reports that the available information does not fix it generally.
4. **Uncarried —** A general determination of any \(\tau_i\) from the stated wave.

**Printed DIFFERENCE — Partly incorrect.**

- Correct that the measured \(K\) tables can be used with separate factors equal to one.
- Correct that this does not establish uniqueness of that choice.
- Correct that a nonzero spatial shape considered up to a common scalar does not determine \(\tau_t\) in M11c.
- Incorrect that the wave's share over the steps of \(t\) necessarily determines it. M11c gives an explicit failure at \(N=3\).
- Missing the distinction between knowing the complex scalar, knowing its modulus, and knowing only relative spatial dependence.
- The claim that every turn contribution is already inside a particular single-step table is stronger than the identity obtained by setting the separate factors to one. The identity alone does not isolate such a contribution.

## M6 — MATHEMATICS

1. **Form — YES.** The update covers all nine input combinations. The exponent is either zero or one.
2. **Truth — TRUE.** Each original path has exactly one lift consistent with the prescribed initial direction and every update. All inconsistent lifts have zero product. The consistent lift contributes one factor \(\tau\) for each sign change after zeros have been removed. The identity holds at \(n=0\) as well.
3. **Agreement — M SAYS MORE.** It constructs three components for one coordinate and proves a sufficient way to perform the sum.
4. **Uncarried —** “has to carry its direction” as a necessity claim.

**Printed DIFFERENCE — Correct but incomplete.**

- The third component is correctly identified.
- The product construction for multiple coordinates is correct. For \(q\) tracked coordinates it uses \(3^q\) possible direction records.
- The proof establishes sufficiency. It does not establish minimality or necessity.
- The \(+\) and \(-\) components record the last nonzero movement. They can remain unchanged during a rest.

**Counterexample to necessity.** Whenever all turn factors are one, M3c already performs the sum on \(\Omega\). The smallest instance has one point and one coordinate.

## M7a — DEFINITIONS

1. **Form — GAP.** The repetition count \(r\) needs its integer domain. At \(r=0\), the displayed prescription assigns no value to \(\lambda^0(0)\). For \(r\ge1\), the overlapping assignments agree because the path is closed.
2. **Truth —** —.
3. **Agreement — M SAYS LESS.** It defines closure of a single path by its complex product.
4. **Uncarried —** Cancellation, survival, validity of a standing wave, and the attribution to the earlier article.

The zero-repetition omission does not change the value of an empty product.

## M7b — MATHEMATICS

1. **Form — GAP inherited from M7a** concerning the actual point of the zero-repetition path.
2. **Truth — TRUE.** For positive integer \(r\), the product splits into \(r\) consecutive identical blocks. At zero repetitions, every zero-step path has product one, agreeing with \(z^0=1\).
3. **Agreement — M SAYS LESS.** It establishes only the multiplication of repeated path contributions.
4. **Uncarried —** Cancellation and the survival of standing waves.

## M7c — MATHEMATICS

1. **Form — YES**, with \(R\) a positive integer.
2. **Truth — TRUE.** Multiplication by \(1-z\) telescopes. Since \(|z|=1\),
   \[
   |1-z^R|\le2.
   \]
   Both bounds follow. At \(z=1\), all \(R\) terms equal one.
3. **Agreement — M SAYS LESS.** It proves boundedness and decay of a normalized sum for a fixed unit-modulus factor different from one.
4. **Uncarried —** Exact cancellation for every finite number of cycles, unrestricted path products, and survival of a general standing wave.

The stronger exact formula is
\[
\left|\frac{S_R(e^{i\theta})}{R}\right|
=
\frac{|\sin(R\theta/2)|}{R|\sin(\theta/2)|}
\]
when \(e^{i\theta}\ne1\).

## M7d — DEFINITION

1. **Form — YES.**
2. **Truth —** —.
3. **Agreement — M SAYS LESS.** It names the vectors unchanged by a specified trip.
4. **Uncarried —** The assertion that summation selects those vectors, and any independent meaning of “valid.”

The zero vector satisfies this definition.

## M7e — MATHEMATICS

1. **Form — GAP in the empty-set case.** On a zero-dimensional vector space there is no unit vector. The stated maximum defining \(\|E\|\) therefore does not exist. The spectrum is empty, so neither stated spectral case explicitly covers it.
2. **Truth — TRUE** for the stated matrix identity and bound wherever the displayed norm and spectral cases are defined. The empty-space matrix identity itself also holds, with zero remainder. The exceptional defect is the definition of the numerical norm there.

   For the covered cases, write \(a_\mu=S_R(\mu)/R\). Orthogonality gives
   \[
   \|E_R\psi\|^2
   =\sum_{\mu\ne1}|a_\mu|^2\|P_\mu\psi\|^2
   \le\frac{4}{R^2g^2}\|\psi\|^2.
   \]
   This verifies the printed coefficient argument. If the only eigenvalue is one, unitarity gives \(C=I\).

3. **Agreement — M SAYS LESS.** It establishes convergence of averages for a unitary trip table.
4. **Uncarried —** Universal cancellation of arbitrary paths, exact finite-time elimination, and identification with the earlier article.

**Printed DIFFERENCE for S7 — Partly correct.**

Correct findings include the finite cancellation criterion, the restriction to unitary \(C\), and the omission of turn factors at joins.

The following differences remain.

- \(2/(R|1-z|)\) is an upper bound. It is not the exact decay rate.
- The normalization is by \(R\). A fraction of a general complex total is a different quantity.
- M7c requires \(|z|=1\). For \(|z|>1\), normalized repeated contributions can grow without bound.
- M7e selects fixed vectors of a matrix. M7a selects individual paths by their products. No equivalence between those selections is proved.
- The surviving vector is exactly \(P\psi\) in the limit. At finite \(R\), the remainder can be nonzero.
- The identification with steps 4 and 5 of another article cannot be checked here.

**Smallest instance showing finite survival of a nonfixed component.** Take \(C=[-1]\), \(\psi=1\), \(R=1\). The average equals one and \(P\psi=0\).

## M8 — DEFINITION

1. **Form — YES**, given the turn factors of M5a.
2. **Truth —** —.
3. **Agreement — M SAYS MORE.** It defines a collapse point for every allowed \(\Omega\) and attaches a wave to it.
4. **Uncarried —** The particular dimension 16 and any claim that every coordinate possesses a numerical value.

## M8a — MATHEMATICS

1. **Form — YES**, subject to distinguishing the existence of coordinate values from a specified choice of their origins.
2. **Truth — TRUE.** At zero steps there is one admissible path when \(b=o\), and none otherwise. The ordinary product and every turn factor to exponent zero equal one. M3a, M5a and the endpoint restriction give the result.
3. **Agreement — M SAYS MORE.** It establishes localization at zero steps for every allowed number of coordinates.
4. **Uncarried —** Any derivation of the number 16, or a unique numerical coordinate assignment from signed steps alone.

The printed qualification concerning coordinates without values is correct. The conclusion about a coordinate value is relative to a chosen \(c_i\). Adding a constant to \(c_i\) leaves every signed step unchanged.

---

# 2. What the mathematics says

## M9.0 — MATHEMATICS

1. **Form — YES.** The hypotheses and the real and imaginary parts are specified.
2. **Truth — TRUE.** Unitarity and symmetry give
   \[
   V^{-1}=V^\dagger=\overline V.
   \]
   Multiplication gives
   \[
   I=C^2+S^2+i(SC-CS),
   \]
   proving both conclusions. The exponential assertion follows from real symmetry of \(H\) and the real time increment.
3. **Agreement — M SAYS LESS.** This is preparatory mathematics for S9.
4. **Uncarried —** The interpretation of the two directional possibilities and the assertion about standing waves.

## M9a — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** Conjugation commutes with integer powers. The half-sum is the real part. The exponential and cosine formulas follow from the matrix exponential series.

   The added necessity argument is also valid:
   \[
   C^2=I\ \Longrightarrow\ S^2=0
   \ \Longrightarrow\ S=0,
   \]
   because \(S\) is real symmetric. Conversely, the stated eigenvalue condition on unitary \(V\) gives \(V^2=I\), then \(V=\overline V\).

   The instance \(V=iI\) gives \(\operatorname{Re}V=0\) exactly.

3. **Agreement — M SAYS SOMETHING ELSE.** The real cosine follows from this particular half-sum of inverse powers, including its relative sign and phase.
4. **Uncarried —** That equal sizes alone suffice, that all forward tables have the given exponential form with a specified \(H\), and that reality alone establishes the intended meaning of standing.

A stronger general observation is that a common phase multiplying both terms can also destroy reality.

## M9b — DEFINITION

1. **Form — YES.**
2. **Truth —** —.
3. **Agreement — M SAYS LESS.** It specifies reflection symmetry about step zero.
4. **Uncarried —** Any connection between that condition and a given evolution, reality, or trip invariance.

## M9c — MATHEMATICS

1. **Form — YES.** Negative powers exist by unitarity.
2. **Truth — TRUE.** Multiplying the reflection condition by \(V^n\) gives \(V^{2n}\psi_0=\psi_0\). Taking \(n=1\) proves necessity. Integer powers of \(V^2\) prove sufficiency. The two-way family is even by direct interchange of the two terms.
3. **Agreement — M SAYS SOMETHING ELSE.** The forward family can be standing, with an exact necessary and sufficient condition.
4. **Uncarried —** “option A can never give a standing wave in t.”

**Printed DIFFERENCE — Substantially correct.**

The whole counterexample class to the sentence consists of vectors in
\[
\ker(V^2-I).
\]

**Smallest nonzero instance.** \(X\) has one element, \(V=[1]\), \(\psi_0=1\).

Additional distinctions are these.

- The two terms are two directional histories in \(t\). Each matrix power can itself contain many spatial paths.
- Equal directional sizes do not specify their relative phase.
- The forward family at negative integers is an algebraic extension by inverse powers. Level 1 supplies no negative-time layers.
- The two definitions of standing have no general implication when their tables are unrelated. For the particular identification \(C=V^2\), M9c makes them equivalent for the forward family. For \(C=V\), trip invariance implies reflection symmetry of that family.

The printed statement about neither implication needs this qualification concerning related tables.

## M10a — DEFINITION

1. **Form — YES.** Level 1 supplies the required tables and indices.
2. **Truth —** —.
3. **Agreement — AGREES** with the first mathematical clause, given that the tables are known.
4. **Uncarried —** The path expansion, counts and experimental agreement.

A wave vector alone does not determine a subsequent wave without its step table.

## M10b — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** Iteration gives
   \[
   \psi_M=K_MK_{M-1}\cdots K_1\psi_0.
   \]
   The corresponding block of \(U^M\) is exactly this product. M3c supplies the path expansion. At \(M=0\) the empty product gives the identity.
3. **Agreement — AGREES** with the path-sum clause of S10.
4. **Uncarried —** The numerical counts and camera comparison.

The result holds for arbitrary finite \(K_k\). Symmetry and unitarity are unnecessary.

## M10c — MATHEMATICS

1. **Form — MINOR NOTATION GAP.** \(G_2(b,a)\) uses place arguments in place of the full Level 1 arguments. Its intended block is determined by M10b. The calculation requires two available layers and real place coordinates.
2. **Truth — TRUE.** The conditions
   \[
   (m-a)(b-m)\ge0,\qquad (m-a)(b-m)<0
   \]
   partition all intermediate places. The second condition holds exactly outside the closed interval with endpoints \(a,b\).

   The numerical calculation independently checks as follows.

   The spacing is
   \[
   h=\frac{97.44}{16}\,\mu{\rm m}
   =6.09\,\mu{\rm m}.
   \]

   In common length units,
   \[
   \frac{h^2}{\lambda\Delta z}
   =\frac{6090^2}{795\cdot15000000}
   =\frac{41209}{13250000}.
   \]

   Thus the outward and return steps give the printed exponent.

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Grid spacing | Implied | \(6.09\,\mu{\rm m}\) |
   | Phase fraction | \(41209/13250000\) | \(41209/13250000\) |
   | \(G_2^{\rm no\ turn}\) | \(1\) | \(1\) |
   | \(|G_2|\), six decimal places | 15.563771 | 15.563771 |
   | \(1/|G_2|^2\), six decimal places | 0.004128 | 0.004128 |

   My independent values, displaying 40 decimal places by truncation, are
   \[
   \begin{aligned}
   \operatorname{Re}G_2&=13.9374087639005549974000153192732529964110\ldots\\
   \operatorname{Im}G_2&=6.9267317198533987820920614038915969844008\ldots\\
   |G_2|^2&=242.2309753708752201819382220478281032485849\ldots\\
   |G_2|&=15.5637712451344908663530069204218672284783\ldots\\
   |G_2|^{-2}&=0.0041282911835239861389955900866806232279\ldots
   \end{aligned}
   \]

   I used exact rational arithmetic for the terms of the trigonometric calculations, with bounded series remainders. No displayed rounded value was fed back into the calculation.

3. **Agreement — M SAYS MORE** about the effect of omission in a two-step calculation, and less about the five-step observation.
4. **Uncarried —** An experimental comparison with omitted turn-backs and the specific five-step count.

**Generality finding.** The numerical example uses unit-modulus entries on 17 places. Such a table has squared column norm 17 and cannot be unitary. The calculation is valid in general Level 1. It lies outside the unitary restriction at the beginning of section 2.

The assertion that omissions can matter remains true even within the symmetric unitary restriction.

**Smallest instance.** Take \(X=\{0,1\}\) and
\[
K_1=K_2=
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
At \(a=b=0\), the full sum is one and the sum excluding turns is zero.

## M10d — MATHEMATICS

1. **Form — YES for the explicitly described sequences of places.** The distinction from unrestricted point paths in M1 is essential.
2. **Truth — TRUE.** For a fixed middle start, a nondecreasing sequence uses nine available positions, including its start. The number of weakly ordered selections of five positions is
   \[
   \binom{9+5-1}{5}=\binom{13}{5}=1287.
   \]
   Reflection gives the same number of nonincreasing sequences. Their intersection consists of the constant sequence.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | All place sequences | 1,419,857 | \(17^5=1,419,857\) |
   | One monotone direction | Implied | 1,287 |
   | No turn | 2,573 | \(2(1287)-1=2,573\) |
   | At least one turn | 1,417,284 | \(1,419,857-2,573=1,417,284\) |

   For \(2q+1\) ordered places, fixed middle start and \(n\) steps, the general count with turns is
   \[
   (2q+1)^n-2\binom{q+n}{n}+1.
   \]

3. **Agreement — AGREES** with the combinatorial assertion about the grid.
4. **Uncarried —** Camera agreement and the attribution of the count itself to observation.

**Scope finding.** Under unrestricted M1 paths on the Level 1 set, with six time layers and a fixed starting point, the number of five-step maps is instead
\[
102^5=11,040,808,032.
\]
Only \(17^5\) follow the prescribed time layers. The other maps have zero product. The numerical count in M10d is exact for place sequences.

## M10e — OBSERVED

1. **Form — PARTIAL.** The experimental statement depends on M3f. Its arithmetic is fully specified.
2. **Truth —** —. The counts check:
   \[
   17^4=83,521,\qquad17\cdot83,521=1,419,857.
   \]
3. **Agreement — AGREES** with the stated camera comparison at the level of reported information.
4. **Uncarried —** Independent experimental verification or evidence that the camera separately distinguishes turn-back contributions.

**Printed DIFFERENCE for S10 — Partly correct.**

- Correct that the numerical comparison of M10c is calculated.
- Correct that M10b proves the full finite path expansion.
- Correct that omission changes the result in general.
- The claim about an additional comparison with the sum of squared sizes is not documented explicitly in the supplied M3f.
- The quoted word “Proved” does not occur in S10.
- The count is mathematical. The camera comparison is observational.
- The unrestricted path distinction under M1 is omitted.

## M11a — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** M2c and M10b supply precisely the two assertions.
3. **Agreement — AGREES** with the first sentence of S11, using the finite definition of M10a.
4. **Uncarried —** Any extension to a particular continuous-time equation without an additional identification of the step tables.

## M11b — MODEL PREMISE

1. **Form — YES**, with \(t\in\iota\).
2. **Truth —** —.
3. **Agreement — AGREES**, if the second sentence of S11 refers to permitting backward steps in \(t\).
4. **Uncarried —** The attribution of this precise mathematical premise to another person cannot be established from the mathematics.

## M11c — MATHEMATICS

1. **Form — YES**, with \(N\) a nonnegative integer, \(j\) an integer, and the table assignments restricted to existing layers. The later specification of \(\delta_t\) supplies the signed steps.

2. **Truth — TRUE.** The corrected heading is exact:
   \[
   \left(\frac12V^{-1}\right)\left(\frac12V\right)
   =\frac14I.
   \]

   For a sign sequence \(s\), every partial sum remains between \(-N\) and \(N\). Thus no contributing sequence is lost at a boundary.

   The product for its place sum is
   \[
   2^{-N}V^{s_N}\cdots V^{s_1}
   =2^{-N}V^{\sum_k s_k}
   =2^{-N}V^j.
   \]

   The turn count is independent of the places. Summing over signs proves the formula.

   The opening identification of a path with a sign sequence is too broad if read literally under M1. The parenthetical statement later in M11c explicitly excludes all other paths from the contributing sum by their zero factors. That supplies the needed justification.

   At \(\tau=1\), a sequence ending at \(j\) has \((N+j)/2\) positive signs, proving the binomial formula.

   **Independent calculation for \(N=3\).**

   The entire sign count is

   | \(j\) | Sign sequences | \(T_3(j;\tau)\) |
   |---:|---|---|
   | \(3\) | \(+++\) | \(1\) |
   | \(1\) | \(++-,+-+,-++\) | \(2\tau+\tau^2\) |
   | \(-1\) | \(--+,-+-,+--\) | \(2\tau+\tau^2\) |
   | \(-3\) | \(---\) | \(1\) |
   | Other allowed layers | None | \(0\) |

   Consequently,

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | \(T_3(1;0)\) | \(0\) | \(0\) |
   | \(T_3(1;-2)\) | \(0\) | \(-4+4=0\) |
   | \(G_3^{0}\) at \(j=\pm3\) | \(V^{\pm3}/8\) | \(V^{\pm3}/8\) |
   | \(G_3^{-2}\) at \(j=\pm3\) | \(V^{\pm3}/8\) | \(V^{\pm3}/8\) |
   | Both waves at \(j=\pm1\) | \(0\) | \(0\) |

   For the additional \(N=2\) calculation,
   \[
   T_2(0;\tau)=2\tau,\qquad
   G_2^\tau\big|_{j=0}=\frac{\tau}{2}I.
   \]

   At \(\tau=1\) this gives \(I/2\), and at \(\tau=-1\) it gives \(-I/2\). Their sizes coincide.

   The \(N=0\) case also holds with the unique empty sign sequence and \(T_0(0;\tau)=1\).

   **Stronger result.** At \(N=3\), the entire wave depends on \(\tau\) only through
   \[
   \tau^2+2\tau=(\tau+1)^2-1.
   \]
   Consequently, every pair
   \[
   \tau,\qquad -2-\tau
   \]
   gives identical complete waves. These are distinct except at \(\tau=-1\). The printed pair \(0,-2\) is one instance of the whole class.

3. **Agreement — M SAYS MORE.** It introduces a particular bidirectional construction and establishes exactly which features can depend on the turn factor.
4. **Uncarried —** Any claim that this construction follows uniquely from S11 or M11b.

**Printed DIFFERENCE — Incomplete.**

The three listed choices are genuine. Further choices include equal directional coefficients \(1/2\), a common place table at all layers, unit signed increments in \(t\), and exclusion of all other temporal increments from the contributing sum.

The statement that there is no difference with S11 overlooks that S11 does not assert the particular construction or its consequences.

The \(1/4\) correction resolves the earlier heading problem for an existing forward-and-back pair. It does not make the full finite-layer step table invertible.

## M12a — MATHEMATICS

1. **Form — YES.** For the scalar example, \(E\) is a real scalar, with \(E\ne0\) needed to exhibit failure of evenness.
2. **Truth — TRUE.** Differentiability and the equation give a second derivative. Direct differentiation gives
   \[
   \psi''=-\hbar^{-2}H^2\psi.
   \]
   Real \(H\) permits conjugation of the same second-order equation. Addition proves the assertion.

   For the mirror claim, both functions satisfy the same first-order equation. Uniqueness reduces equality to equality at zero.

   The example checks:
   \[
   i e^{-iEt/\hbar}
   =\sin(Et/\hbar)+i\cos(Et/\hbar),
   \]
   giving \(\phi=2\sin(Et/\hbar)\).

3. **Agreement — M SAYS SOMETHING ELSE.** Reality and conjugation are established. Reflection in time requires the initial reality condition.
4. **Uncarried —** Calling every such \(\phi\) standing in the sense of M9b, and calling every conjugate the mirrored-time wave.

Symmetry is unnecessary for the displayed differentiation and mirror arguments. For the second-order identity alone, the weaker condition that \(H^2\) be real also suffices.

## M12b — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** Substitution gives
   \[
   i\hbar\psi'
   =\frac12(i\hbar\phi'+H\phi)
   =H\psi.
   \]
   Reality of \(H^{-1}\phi'\) gives the recovery of \(\phi\).

   The inverse direction also holds exactly. For an initial first-order solution,
   \[
   \phi'=-\frac{i}{\hbar}H(\psi-\overline\psi).
   \]
   Hence
   \[
   \frac12(\phi+i\hbar H^{-1}\phi')=\psi.
   \]
3. **Agreement — M SAYS LESS.** Recovery requires the second-order equation and invertibility.
4. **Uncarried —** Recovery for arbitrary real \(H\), arbitrary real functions, or the unconditional mirror interpretation.

The stronger statement is that symmetry is unnecessary here too. Real invertibility suffices.

## M12c — MATHEMATICS

1. **Form — YES**, for sequences indexed by all integers.
2. **Truth — TRUE.** The forward direction uses \(V+V^{-1}=2C\). In the converse, the real component gives \(\phi_{n+1}/2\). Commutation gives
   \[
   S\phi_n+C\chi_n
   =S^{-1}(\phi_n-C\phi_{n+1}),
   \]
   and the recurrence identifies this with \(\chi_{n+1}\). All signs and factors agree.
3. **Agreement — M SAYS MORE.** It proves a separate exact discrete recovery formula.
4. **Uncarried —** Any claim that the continuous formula applies unchanged to discrete time, and unconditional reflection symmetry.

**Printed DIFFERENCE for S12 — Partly correct.**

- Correct concerning the second-order equation and invertibility.
- Correct that the discrete argument is made for symmetric \(V\).
- Incorrect if read as saying that the continuous recovery mathematics requires symmetry of \(H\).
- Missing the necessary initial reality condition for identifying conjugation with time reflection.
- Missing the distinction between real-valued and even functions.
- Missing the restriction to an exponential representation when passing from a particular \(H\) to a particular \(V\).

## M13a — MATHEMATICS

1. **Form — YES**, with the invertibility conditions inherited from the recovery parts of M12b and M12c.
2. **Truth — TRUE.** The real and imaginary parts follow directly. For fixed real \(u\) and distinct real \(v_1,v_2\), the two initial vectors give the same \(2u\). The first-order equations admit both choices as initial data. Invertibility distinguishes their derivative or next-step data.
3. **Agreement — M SAYS LESS.** It determines the complex wave from the specified real data. It does not define momentum.
4. **Uncarried —** “forward half” as a directional identification and the momentum assertion.

The condition \(X\ne\varnothing\) is correctly included for nonuniqueness from \(\phi\) alone.

## M13b — MATHEMATICS

1. **Form — YES**, with phase understood modulo \(2\pi\), and with the continuous recovery setting of M12b.
2. **Truth — TRUE.** Substitution of the two real components gives the argument of the nonzero complex number.
3. **Agreement — AGREES** with the continuous phase assertion under the stated recovery conditions.
4. **Uncarried —** Momentum, a discrete phase formula explicitly written in this item, and a claim of strictly local recovery at one place.

The last qualification matters because \((H^{-1}\phi')(x)\) can depend on data at many places.

## M13c — MATHEMATICS

1. **Form — YES.** The neighbor condition, \(m\ne0\), \(h>0\), and the relevant hypotheses on \(H\) are present.
2. **Truth — TRUE.** Expansion gives
   \[
   \operatorname{Im}(\overline{\psi(x)}\psi(x+h))
   =\frac14[\phi(x)\chi(x+h)-\chi(x)\phi(x+h)].
   \]
   Thus \(\phi'=0\) implies \(j=0\).

   For the second calculation,
   \[
   \frac{d|\psi(a)|^2}{dt}
   =\frac2\hbar\sum_b H(a,b)
   \operatorname{Im}(\overline{\psi(a)}\psi(b)).
   \]
   This equals \(-\sum_bJ(a,b)\) with the printed sign. For \(H(x,x+h)=-\kappa\), equality of the two expressions for every wave requires
   \[
   \frac{2\kappa}{\hbar}=\frac{\hbar}{mh},
   \]
   giving exactly
   \[
   \kappa=\frac{\hbar^2}{2mh}.
   \]
   Necessity follows by choosing neighboring values \(1,i\), whose product in the displayed imaginary part gives one.

3. **Agreement — M SAYS SOMETHING ELSE.** It calculates a defined flow of squared sizes and its relation to the evolution table.
4. **Uncarried —** Momentum itself and any general identification between that quantity and the defined flow.

**Printed DIFFERENCE for S13 — Substantially correct but incomplete.**

- Correct concerning the missing definition of momentum.
- Correct concerning the reconstruction formulas.
- The decomposition \(\phi=\psi+\overline\psi\) alone does not identify the components as physically forward and backward.
- The displayed neighboring-place formula requires a particular matrix entry for agreement with the derived flow.
- General real symmetric \(H\) can also connect nonneighboring places.
- The recovery uses \(H^{-1}\) or \(S^{-1}\), which can combine different places.

---

# 3. Two other sentences

## M14 — MATHEMATICS

1. **Form — MINOR GAP.** The parameters \(c,\epsilon\) enter through the supplied experimental formula. Their product is specified as \(\Delta z\). Positivity of \(\lambda\) is required for the stated phase bound and is satisfied by the reported wavelength.
2. **Truth — TRUE.** The exact identity underlying the inequality is
   \[
   1+\frac u2-\sqrt{1+u}
   =
   \frac{u^2}{4(1+u/2+\sqrt{1+u})}.
   \]
   Its denominator is at least eight. Multiplication by \(\Delta z>0\) gives exactly the two printed inequalities.

   The inequalities are strict on both sides for \(\Delta x\ne0\). Both become equalities at \(\Delta x=0\).

   **Independent numerical check**

   \[
   \Delta x=\frac{9744}{10^8}\ {\rm m},\qquad
   \Delta z=\frac{15}{1000}\ {\rm m}.
   \]

   Thus
   \[
   \frac{(\Delta x)^4}{8\Delta z^3}
   =
   \frac{5094545043}{1525878906250000000000}\ {\rm m}.
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Maximum transverse step | \(97.44\,\mu{\rm m}\) | \(97.44\,\mu{\rm m}\) |
   | Longitudinal step | \(15\,{\rm mm}\) | \(15\,{\rm mm}\) |
   | Wavelength | \(795\,{\rm nm}\) | Used as supplied |
   | Length error bound | \(3.338761039\ldots\times10^{-12}\,{\rm m}\) | \(3.33876103938048\times10^{-12}\,{\rm m}\), exact for supplied inputs |

   The exact corresponding fraction of one wavelength is
   \[
   \frac{1698181681}{404357910156250}.
   \]

   The exact phase error bound is therefore
   \[
   \frac{1698181681\pi}{202178955078125}.
   \]

3. **Agreement — M SAYS LESS.** It proves the quadratic approximation to the excess length with an exact error bound.
4. **Uncarried —** “pure Geometry” as a conclusion about the origin of the phase.

**Printed DIFFERENCE — Correct but incomplete.**

The comparison uses \(L-\Delta z\), not the entire segment length \(L\). For a fixed number of steps and a common \(\Delta z\), the omitted longitudinal contribution is common to all paths.

For \(n\) steps, the total error bound obtained from the displayed result is
\[
\frac{2\pi}{\lambda}
\sum_{k=1}^n\frac{(\Delta x_k)^4}{8(\Delta z_k)^3}.
\]
The printed numerical bound concerns one step.

The source formula quoted in M14 is not printed in M3f itself. Its experimental provenance cannot be independently confirmed from the message.

## M15a — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** For the general dimension, substitute
   \[
   s=\frac{r^2}{4Dt},\quad
   t=\frac{r^2}{4Ds},\quad
   dt=-\frac{r^2}{4D}s^{-2}\,ds.
   \]
   The integral becomes
   \[
   \frac{r^{2-d}}{4D\pi^{d/2}}
   \int_0^\infty s^{d/2-2}e^{-s}\,ds.
   \]

   Therefore the independent result is
   \[
   \boxed{\frac{\Gamma(d/2-1)}{4D\pi^{d/2}}r^{2-d}}.
   \]

   | Case | Document | Independent calculation |
   |---|---|---|
   | \(d=3\) | \(1/(4\pi Dr)\) | \(1/(4\pi Dr)\) |
   | General integer \(d\ge3\) | \(\Gamma(d/2-1)r^{2-d}/(4\pi^{d/2}D)\) | Identical |
   | \(d=4\) | Implied | \(1/(4\pi^2Dr^2)\) |
   | \(d=5\) | Implied | \(1/(8\pi^2Dr^3)\) |

   The \(d=3\) coefficient follows from \(\Gamma(1/2)=\sqrt\pi\).

   The stronger convergence statement for real \(d\) is exactly \(d>2\). At \(d=2\) the transformed integrand has a logarithmic divergence at zero.

3. **Agreement — M SAYS LESS.** It establishes the inverse-distance result for the specified continuum integrand.
4. **Uncarried —** The assertion that the integrand equals the sum over all paths of the finite construction, and the unrestricted identification of the result with every choice of path sizes.

The heading “equal positive sizes” does not follow from the integral alone. Its integrand depends on both \(r\) and \(t\). The individual path contributions leading to it have not been constructed here.

## M15b — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** With \(a=mr^2/(2\hbar)\), substitution gives
   \[
   (4\pi D)^{-3/2}|a|^{-1/2}
   \int_0^\infty s^{-1/2}e^{i\operatorname{sign}(a)s}\,ds.
   \]

   The oscillatory integral equals
   \[
   \sqrt\pi e^{i\operatorname{sign}(a)\pi/4}.
   \]
   Combining the constants gives exactly
   \[
   \frac{e^{i\operatorname{sign}(m)\pi/4}}
   {8\pi D^{3/2}r}
   \sqrt{\frac{2\hbar}{|m|}}.
   \]

   The dimension test is correct. At zero the exponent \(d/2-2\) must exceed \(-1\). At infinity it must be negative for the stated oscillatory convergence. Together these give
   \[
   2<d<4.
   \]

   For \(d\ge4\), the printed positive-cosine intervals give a fixed lower bound on differences of arbitrarily late partial integrals. This violates the Cauchy criterion.

   Absolute convergence would require both \(d>2\) at one end and \(d<2\) at the other. It occurs for no real \(d\).

3. **Agreement — M SAYS LESS.** It proves a second inverse-distance integral, with particular complex phases and weights.
4. **Uncarried —** The derivation from the tested finite path sum and the claim that arbitrary path weights give the same distance dependence.

**Printed DIFFERENCE for S15 — Partly incorrect.**

- Correct that the two integrals are exact.
- Correct that neither is derived from the finite path sum here.
- Correct that the sentence does not specify sizes and phases.
- The phrase saying M15b is “not proved here” is incorrect if it refers to the integral itself. Its proof is present. The missing step is the identification with the tested formula.

The finite two-place example checks directly. For
\[
U=\begin{pmatrix}0&u\\u&0\end{pmatrix},
\qquad u=\frac{\sqrt5-1}{2},
\]
one has \(u^2+u=1\), so
\[
\sum_{n=0}^\infty (U^n)(2,1)
=\frac{u}{1-u^2}=1.
\]
This equals the inverse of the stipulated separation one.

It demonstrates existence for that table and separation. A single distinct distance cannot establish a varying inverse-distance dependence.

---

# 4. Standing and stability

## M16a — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** Integer powers of an invertible matrix satisfy
   \[
   (V^{-1})^nV^n=V^{-n+n}=I.
   \]
   This includes \(n=0\).
3. **Agreement — AGREES** under the specified inverse-step choice.
4. **Uncarried —** The assertion that this is necessarily the correct backward step.

The proof needs invertibility alone.

## M16b — MATHEMATICS

1. **Form — YES.**
2. **Truth — TRUE.** The orthogonal eigenspace decomposition makes
   \[
   \|(V^{2n}-I)\psi\|^2
   =\sum_\mu|\mu^{2n}-1|^2\|P_\mu\psi\|^2.
   \]
   The sum is zero exactly under the printed condition.
3. **Agreement — M SAYS SOMETHING ELSE.** The round trip leaves only specified vectors unchanged unless \(V^{2n}=I\).
4. **Uncarried —** Universal invariance without specifying the backward step.

**Printed DIFFERENCE for S16 — Correct but incomplete.**

Both extreme cases are correct. Between them, the preserved vectors form the direct sum of the eigenspaces satisfying \(\mu^{2n}=1\).

The printed discussion omits the third construction already present in M11c. With the half-sized steps and an existing out-and-back sequence, the place-table product is
\[
4^{-n}I.
\]
For \(n\ge1\), no nonzero vector is unchanged by that product.

## M17a — DEFINITION

1. **Form — YES** for the definition of stability, with the empty-space norm qualification inherited from M7e for the cited bound.
2. **Truth —** —. The two stated consequences are correct. An orthogonal projection fixes exactly its range, and the mean of the repeated trips converges to \(P\psi\).
3. **Agreement — M SAYS MORE.** It gives “stable” the precise meaning of invariance under one trip.
4. **Uncarried —** The necessity expressed by “needs to be,” and any conclusion that an actual wave satisfies the definition.

A vector with only a nonzero stable component need not itself be stable. The change from version 0.3 correctly preserves that distinction.

## M17b — MATHEMATICS

1. **Form — YES.** The section supplies unitary \(C\), and the eigenvector is explicitly nonzero.
2. **Truth — TRUE.** For the eigenvector,
   \[
   C\psi=\psi\iff(\mu-1)\psi=0\iff\mu=1.
   \]
   For \(\mu^k=1\) and \(k\mid R\), the finite geometric sum vanishes. The printed norm bound follows from \(|1-\mu^R|\le2\).

   For arbitrary \(\psi\),
   \[
   \|(C-I)\psi\|^2
   =\sum_\mu|\mu-1|^2\|P_\mu\psi\|^2.
   \]
   The added proof correctly establishes the general assertion.

   A stronger result is that the norm bound holds for every unit-modulus \(\mu\ne1\), whether or not it is a root of unity.

3. **Agreement — M SAYS MORE.** It supplies exact spectral and cancellation criteria.
4. **Uncarried —** The assertion that stability is required of the particular object intended by S17.

**Missing DIFFERENCE under S17.** A definition and a characterization of stability do not establish its necessity. No item under S17 supplies that step.

## M18 — MATHEMATICS

1. **Form — YES.** Nonzero factor vectors exclude the empty-factor cases automatically.
2. **Truth — TRUE.** The tensor product identity gives
   \[
   (C_A\otimes C_B)(\psi_A\otimes\psi_B)
   =(\mu_A\mu_B)(\psi_A\otimes\psi_B).
   \]
   The product vector is nonzero. Hence stability is equivalent to \(\mu_A\mu_B=1\). Since \(|\mu_A|=1\), this is equivalent to
   \[
   \mu_B=\overline{\mu_A}.
   \]
   Every unit-modulus \(\mu_A\) is possible across the class of such constructions. A particular fixed table admits only its own eigenvalues.
3. **Agreement — M SAYS SOMETHING ELSE.** It establishes one-trip stability of a product containing a component that can close after several trips.
4. **Uncarried —** Identification of either factor as the carrier, existence of a second factor in the intended application, and closure of a particular carrier.

**Printed DIFFERENCE — Substantially correct.**

The general product result extends beyond the printed single-product eigenvector. If \(E_A(\mu)\) and \(E_B(\nu)\) are the corresponding eigenspaces, then
\[
\ker(C_A\otimes C_B-I)
=
\bigoplus_{\mu\nu=1}
E_A(\mu)\otimes E_B(\nu).
\]

Thus every stable vector of this product table is a sum of matched contributions. It need not itself be one product vector.

The printed mixed example checks:
\[
C=\operatorname{diag}(1,-1),\quad
\psi=(1,1),\quad
C^2\psi=\psi,\quad
P\psi=(1,0).
\]

Additional distinctions are that \(k\) need not be the least closure count, and a fixed pair of tables need not contain the desired matched eigenvalues.

## M19a — DEFINITION

1. **Form — YES** as a relation between positive \(L,\lambda\) and a trip factor. A unique wavelength cannot be recovered from \(\mu\) alone.
2. **Truth —** —.
3. **Agreement — M SAYS MORE.** It introduces the precise relation connecting wavelength and one-trip phase.
4. **Uncarried —** The existence of an actual closed direction with that relation, the importance of the consequence, and the claim about what was previously considered.

For example, \(\mu=1\) admits every \(\lambda=L/j\) with positive integer \(j\).

## M19b — MATHEMATICS

1. **Form — YES.** Positivity of both length quantities ensures positive integer indices.
2. **Truth — TRUE.** Directly,
   \[
   \mu^k=1
   \iff\frac{kL}{\lambda}\in\mathbb Z
   \iff\lambda=\frac{kL}{j},\quad j\ge1.
   \]
   Taking the union over positive integers \(k\) gives \(L\mathbb Q_{>0}\).

   For \(\lambda=(p/q)L\) in lowest terms,
   \[
   \mu^k=1
   \iff p\mid kq
   \iff p\mid k.
   \]
   Therefore the least closure count is exactly \(p\).

   The stronger set-theoretic result is that this collection is countably infinite and dense among positive lengths. It contains no nonempty interval.

3. **Agreement — M SAYS MORE.** It determines the precise set of wavelengths allowed by finite-trip closure under M19a.
4. **Uncarried —** Actual occurrence of those wavelengths, their importance, and the historical claim about previous consideration.

**Printed DIFFERENCE — Correct with two qualifications.**

- Stability with a second factor requires the matching eigenvalue to occur in that second table.
- The mathematical range is a dense countable set. The prose does not distinguish this from a continuous interval.

---

# A. Hidden premises and dependency audit

The following table separates mathematical inputs from statements that would be needed for broader interpretations.

| Items | Input or dependency | Status | What depends on it |
|---|---|---|---|
| M1 | Choice of step indices as a distinct mathematical role | DEFINITION | The distinction between path order and coordinates |
| M2c | Level 1 support and increasing times | DEFINITION, section 0 | Exclusively forward temporal contributions |
| M3c | Endpoint partition and finite distributivity | DERIVED | Exact path composition |
| M3d | Normalization by squared complex sizes | DEFINITION | The numbers called odds |
| M3e | Real phase angles in the equal-size formula | Mathematical convention | The cosine identity |
| M3f | Experimental readings and reported comparisons | OBSERVED as reported | Experimental identification only |
| M6 | One tracked coordinate and constant turn factor | Explicit hypothesis | The three-component construction |
| M7b | Nonnegative integer repetition | Implicit indexing convention | Repeated path products |
| M7c | Unit-modulus factor and fixed \(z\) as \(R\) varies | Explicit hypothesis | Boundedness and normalized decay |
| M7e | Nonempty underlying set for the printed norm definition | Missing domain condition | Existence of the stated maximum |
| M7e | Orthogonal spectral decomposition | Mathematical theorem | Projection and convergence estimate |
| M8a | Choice of \(c_i\) where values exist | Additional choice for numerical values | Absolute coordinate values |
| M9.0–M9c | Symmetric unitary \(V\) | Explicit section hypothesis | Conjugation and real half-sum arguments |
| M9a | Exponential representation with real symmetric \(H\) | Explicit special case | The displayed cosine in terms of \(H\) |
| M10b | Known step tables | Explicit through M10a | Determination of subsequent waves |
| M10c | Place-block interpretation of \(G_2\) | Implicit notation | Two-step calculation |
| M10c | Calculated unit-modulus entries | Explicit special calculation | The numerical example |
| M10d | Fixed temporal progression when interpreted in Level 1 | Implicit in the grid count | \(17^5\) place sequences |
| M11c | Inverse backward table, equal coefficients, constant \(\tau\), unit temporal increments | Explicit construction | Factorization and identification results |
| M12a | Uniqueness of finite-dimensional linear initial-value solutions | Mathematical theorem | Mirror-time equivalence |
| M12b | Real invertible \(H\) | Explicit hypothesis | Recovery |
| M12c | Invertible \(S\) in the converse | Explicit hypothesis | Discrete recovery |
| M13a | Availability of arbitrary complex initial vectors | Consequence of the stated linear equations | Failure of recovery from one real vector alone |
| M13c | Particular neighboring-place expression | IMPORT, named in M13c | The quantity denoted \(j\) |
| M13c | \(\kappa=\hbar^2/(2mh)\) | DERIVED as an equivalence condition | Equality of the two flow expressions |
| M14 | Experimental quadratic phase formula | IMPORT, quoted in M14 | Interpretation of the geometric inequality as a phase comparison |
| M14 | Positive wavelength | Supplied by the reported instance | Direction of the phase bound |
| M15a | Particular positive continuum integrand | Explicit mathematical input | The first inverse-distance result |
| M15b | Particular complex continuum integrand | Explicit mathematical input | The second inverse-distance result |
| M15a–M15b | Gamma and oscillatory integral identities | Mathematical identities | Integral evaluation |
| M16a–M16b | Choice of the backward step | Explicit alternatives | Which vectors survive a round trip |
| M17a–M17b | Stability identified with one-trip invariance | DEFINITION | Every stability characterization |
| M18 | Product trip table and factor eigenvectors | Explicit hypothesis | Conjugate-factor matching |
| M19a–M19b | Wavelength-to-phase relation | DEFINITION | The rational-multiple classification |

### Dependencies that remain unestablished

1. **S2.** Derivation of M2b from the earlier definitions.
2. **S5.** General identification of the turn factors from wave data.
3. **S6.** Necessity or minimality of carrying direction records.
4. **S7.** Equivalence between individual path closure and the fixed subspace of a trip matrix.
5. **S8.** The particular choice of 16 coordinates.
6. **S9.** Identification of real-valued evolution with every stated meaning of standing.
7. **S10.** Experimental discrimination between the full sum and the sum excluding turns.
8. **S11.** Derivation of the particular bidirectional table from the permission to move both ways.
9. **S12–S13.** Identification of conjugation with physical time reversal in every case, and a mathematical definition connecting the calculated quantity to momentum.
10. **S14.** The interpretation of the phase's origin beyond the proved length comparison.
11. **S15.** The passage from the finite path sum to either continuum integrand.
12. **S17.** Necessity of stability.
13. **S18.** Identification of the intended carrier with one factor of the product construction.
14. **S19.** Realization of the classified wavelengths by particular trip tables.

No external physical premise is needed for the algebraic conclusions of M3c, M3e, M6, M7b–M7e, M8a, M9.0–M9c, M10b–M10d, M11a, M11c, M12a–M12c, M13a–M13b, M16a–M16b, M17b or M18 within their specified mathematical settings. The exceptional domain and notation issues are recorded above.

# B. Generality and approximation

| Item | Exact scope or limitation |
|---|---|
| M1 | Arbitrary finite nonempty point set and every nonnegative integer step count |
| M2b | Can fail for entire classes of settings, including constant coordinates |
| M2c | Level 1 only |
| M3a–M3e | General finite construction, with the stated normalization and equal-size restrictions |
| M3f | One reported experimental implementation |
| M4 | Last nonzero direction in each coordinate |
| M5a | One fixed complex factor per coordinate |
| M6 | One-coordinate proof, extending by the product construction |
| M7b | Repeated copies of a fixed path without the additional turn factors |
| M7c | Fixed unit-modulus factor |
| M7e | Unitary trip tables, with the empty-space norm defect |
| M8a | Arbitrary number of coordinates, without deriving 16 |
| M9a | Particular same-sign inverse-power combination |
| M9c | Reflection about step zero |
| M10b | All finite Level 1 tables |
| M10c | General two-step identity and a separate 17-place calculation |
| M10d | Five steps, 17 ordered places and a fixed middle start |
| M11c | Arbitrary nonnegative \(N\) within its particular bidirectional construction |
| M12a–M12b | Constant real matrices, with invertibility for recovery |
| M12c | Symmetric unitary table, with invertible imaginary part for recovery |
| M13c | General derived flow for real symmetric \(H\), plus a special neighboring-place comparison |
| M14 | Exact inequality for all real transverse displacements and positive longitudinal displacements |
| M15a | Particular continuum integral, converging for real \(d>2\) |
| M15b | Particular improper integral, converging exactly for \(2<d<4\) |
| M16a | Every invertible forward table with the specified inverse return |
| M16b | Unitary forward table reused on return |
| M17b | Every finite-dimensional unitary trip table |
| M18 | Product-form trip tables |
| M19b | All positive wavelength ratios satisfying M19a, independently of their actual realization |

### Exactness findings

**M10c.** The complex finite sum is exact for the supplied numerical inputs. Both six-decimal displays are correctly rounded. The calculation is correctly identified as a calculation. The experimental data needed to turn it into an experimental comparison are absent.

**M14.** The inequality is exact over its entire domain. The quadratic expression approximates excess length. The bound itself involves no approximation. The printed numerical prefix is correct.

**M7c and M7e.** The inequalities are exact. Equality with the upper bounds is not asserted by the mathematics. The prose describing the decay needs the distinction between an upper bound and an exact rate.

**M15a and M15b.** The integral evaluations are exact. No limiting approximation from the finite construction has been established.

**M3f.** The experimental percentages are retained at the precision supplied. Several uncertainties are unavailable, and no justified extra digits can be recovered from the message.

# C. Consistency

## C1. Direct conflicts

| Items | Finding |
|---|---|
| S5 DIFFERENCE and M11c | The claim that the wave's distribution over time steps determines \(\tau_t\) is contradicted by the complete \(N=3\) example. |
| S9 and M9c | “Can never” conflicts with the exact condition \(V^2\psi_0=\psi_0\). |
| S12 and M12a | The unconditional identification of conjugation with mirrored time conflicts with the initial reality condition. |
| S15 DIFFERENCE and M15b | The integral is proved in the document. Only its identification with the finite tested construction remains absent. |
| Section 2 setting and M10c's numerical example | The unit-modulus 17-place table fails the section's unitarity condition. The numerical calculation is a valid separate Level 1 calculation. |

## C2. Distinctions that do not constitute contradictions

- **M2b and M2c.** One is the extended model premise. The other proves that Level 1 does not satisfy it.
- **M3c and M6.** They concern different weighting constructions.
- **M7d and M9b.** They define different mathematical properties.
- **M10d and M1.** The count is correct for place sequences. Applying it to all unconstrained Level 1 point maps would be incorrect.
- **M11c and M16a.** The former includes coefficients \(1/2\) on both steps. The latter uses unscaled inverse tables.
- **M16a and M16b.** They explicitly examine different return tables.
- **M17b and M18.** An individual component can fail one-trip stability while a matched product is stable.
- **M17b and M19b.** Closure after several trips and one-trip stability are distinct conditions.

## C3. Label and definition issues

- **M1.** Its DEFINITION heading also contains a cardinality theorem and a statement about the role of the step index.
- **M3f.** Its OBSERVED heading includes experimental postulates and computed quantities alongside registered readings.
- **M5b.** Its NOT FIXED heading is defensible for a general identification claim. Particular recovery is proved in M11c.
- **M7a.** The zero-repetition path is incompletely specified.
- **M7e.** Its stated norm definition does not cover the empty underlying set.
- **M10e.** The experimental comparison and combinatorial calculation have different sources of justification.
- **M13c.** The heading explicitly distinguishes the imported definition from the subsequent derived identities. That distinction is correct.
- **M14.** The exact mathematical inequality and the reported experimental formula have different sources of justification.
- **M15a.** The “equal positive sizes” description is not established by the displayed integral.
- **M17a.** Its DEFINITION heading includes two mathematical consequences, both correct.

## Final accounting

The 49 items comprise 30 mathematical assertions, 14 definition items, two model premises, two reported observational items and one item marked NOT FIXED.

The mathematical verdicts credit explicit qualifications supplied within the same item, including the zero-contribution explanation in M11c. The domain defects in M7a and M7e remain separate well-formedness findings. The incorrect DIFFERENCE statements remain findings against the prose.

**49 items checked — 30 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP.**

**0 source-term marks written.**