# Mathematical check of version 0.7

I checked all 53 items, including the three newly separated items M1′, M5a′ and M17a′. Of these, 34 carry the label MATHEMATICS.

**All 34 mathematical results are true in their stated settings.** I found several domain qualifications, differences between the mathematics and the sentences, two conflicts concerning the scope of definitions, and a stronger result concerning the determination of the turn factor in M11c.

I use the following conventions throughout the check.

- The nonempty condition on \(\Omega\) in section 0 applies whenever an item constructs the points of a path problem.
- Indices counting steps, repetitions and trips are integers.
- An integer multiple of \(\pi\) includes negative integer multiples.
- A previously established mathematical identity or a standard mathematical theorem may be used in a proof. Its mathematical hypotheses must hold.
- For items carrying another label, answer 2 is **NOT APPLICABLE**. I still check their internal arithmetic, claims and domains.
- The supplied document is the only source used. Statements about what an outside publication or instrument reported cannot be independently authenticated from this message.

The four numbered answers in each block follow the order of the requested questions.

# Section 1. The five lines

## M1 — DEFINITION

1. **YES.** All objects are defined. The domain includes \(n=0\), repeated points and steps from a point to itself.
2. **NOT APPLICABLE.**
3. **AGREES.** The ordered domain of the map supplies the path's own step number. No ordering of the coordinates is needed.
4. **Uncarried words:** None.

## M1′ — MATHEMATICS

1. **YES.**
2. **TRUE.** There are \(n+1\) independently chosen entries of the map, each with \(|\Omega|\) choices. The result includes \(n=0\), when the count is \(|\Omega|\).
3. **M SAYS MORE.** S1 gives no path count.
4. **Uncarried words:** None in S1 when M1 is included.

There is no printed DIFFERENCE under S1. The additional counting result is an unrecorded extension.

## M2a — DEFINITIONS

1. **YES.** A zero signed step satisfies neither the upward nor the downward condition. The zero table satisfies the forward-only condition vacuously and fails the both-directions condition in every coordinate.
2. **NOT APPLICABLE.**
3. **M SAYS LESS.** It defines the two properties without asserting that either holds.
4. **Uncarried words:** The assertion that movement in both directions is available.

## M2b — MODEL PREMISE

1. **YES**, subject to section 0's convention concerning \(t\). If \(t\) is mentioned, the coordinate set must contain it. For an empty coordinate set, the universal assertion alone is vacuous.
2. **NOT APPLICABLE.** This is a substantive restriction on \(U\) and the signed steps. A coordinate with identically zero signed steps cannot satisfy it.
3. **AGREES** with the existential reading of S2.
   - **M SAYS LESS** if S2 means both directions from every point.
   - **M SAYS LESS** if S2 means that every simultaneous combination of coordinate directions is available.
4. **Uncarried words:** Any universal assertion about the starting point or independent choice of directions.

## M2c — MATHEMATICS

1. **YES.** The Level 1 condition covers \(M=0\), as well as zero entries and entirely zero tables.
2. **TRUE.** Every nonzero entry requires \(k'=k+1\), giving
   \[
   \delta_t=t_{k+1}-t_k>0.
   \]
   There is consequently no nonzero entry with negative signed step in \(t\). This remains true when there are no nonzero entries.
3. **M SAYS MORE.** It identifies exactly why Level 1 cannot satisfy the asserted condition in \(t\).
4. **Uncarried words:** The availability of backward movement in Level 1.

**Printed DIFFERENCE — Correct, incomplete.**

It correctly distinguishes existence somewhere from availability at every point. It misses the simultaneous-direction interpretation. It also leaves implicit that M2b can fail because the coordinate itself admits no nonzero signed step, independently of the choice of \(U\).

## M3a — DEFINITION

1. **YES.** The empty product is explicitly covered.
2. **NOT APPLICABLE.**
3. **AGREES** concerning multiplication of step entries.
4. **Uncarried words:** The identification with the tested expression depends on M3f.

## M3b — DEFINITION

1. **YES.** Section 0 explicitly preserves multiplicity when distinct paths contribute identical numbers. The empty sum is zero.
2. **NOT APPLICABLE.**
3. **M SAYS MORE.** S3 specifies the contribution of one path. M3b also specifies the sum over fixed endpoints and a fixed number of steps.
4. **Uncarried words:** None concerning the individual product, given M3a.

## M3c — MATHEMATICS

1. **YES.**
2. **TRUE.** The base case and induction are valid. Every path of \(n+1\) steps has exactly one penultimate point. Conversely, each shorter path with that endpoint has exactly one extension to the specified final point. The equality
   \[
   G_{n+1}=UG_n
   \]
   follows with the printed order of multiplication. No assumption about invertibility, symmetry or preservation of size is needed.
3. **M SAYS MORE.** It proves the exact composition identity for the entire sum.
4. **Uncarried words:** None concerning the product or composition.

## M3d — DEFINITION

1. **YES.** The restriction \(Z_n(a)>0\) covers precisely the domain on which division is possible. The expression is undefined when the entire column vanishes.
2. **NOT APPLICABLE.** The additional immediate consequence is
   \[
   \sum_bP_n(b\mid a)=1.
   \]
3. **M SAYS MORE.** S3 specifies no conversion from the sum of complex contributions to normalized odds.
4. **Uncarried words:** S3 does not assert that this normalization follows from multiplication of step entries.

## M3e — MATHEMATICS

1. **YES.** The empty family, zero entries and \(A=0\) are covered. The phases need not be unique when \(A=0\).
2. **TRUE.** The diagonal terms and the paired off-diagonal terms exhaust the Cartesian product \(J\times J\). For equal sizes,
   \[
   \operatorname{Re}(z_j\overline{z_l})
   =A^2\cos(\theta_j-\theta_l).
   \]
   The proof is complete.
3. **M SAYS MORE.** It establishes the complete expansion of the squared size of the sum, including the equal-size specialization.
4. **Uncarried words:** None concerning the identity itself. Equality of the path sizes remains a separate hypothesis.

## M3f — OBSERVED

1. **Partly.** The numerical settings are supplied. The individual readings, the reconstruction procedure in mathematical detail, and the definitions of the reported fidelity and error statistics are absent. The source's \(S_j\) is named here and receives a more specific expression in M14.
2. **NOT APPLICABLE.** The requested arithmetic is correct.

| Quantity | Document | Independent calculation |
|---|---:|---:|
| \(17^4\) | 83,521 | 83,521 |
| \(17^5\) | 1,419,857 | 1,419,857 |

   The reported \(94.4\%\) and \(94.9\%\) differ by exactly \(0.5\) percentage points. The document records this discrepancy. It supplies no basis for choosing between them.
3. **M SAYS MORE.** It includes the reported experimental comparison, equal-size expression, phase expression and numerical statistics.
4. **Uncarried words:** The reported experimental agreement is supported here by an attributed account. Independent reconstruction from the readings is unavailable.

**Missing DIFFERENCE under S3.**

- Multiplication of entries, summation, squaring and normalization are four distinct mathematical operations.
- The tested paths use successive time layers. M1 also includes paths whose products vanish before any experimental comparison.
- Equal path sizes are additional information. They do not follow from M3a.
- A reported comparison with measured quantities does not establish exact equality of the experimentally reconstructed sizes.
- The reported common factor \(Z\) must be positive for M3d to apply.

## M4 — DEFINITION

1. **YES.** With fewer than two nonzero signed steps there are zero turns. This includes a path of zero steps and every path stationary in that coordinate.
2. **NOT APPLICABLE.**
3. **M SAYS SOMETHING ELSE** under the immediate-predecessor reading of S4.
   - A zero signed step is skipped when identifying the preceding direction.
   - Turns are counted independently in every coordinate.
4. **Uncarried words:** “the step before it” when it means the immediately preceding step regardless of movement.

**Printed DIFFERENCE — Correct.** Both substantive differences are identified. The mathematics also makes clear that a step stationary in the coordinate cannot itself be a turn in that coordinate.

## M5a — DEFINITION

1. **YES**, with a minor notation ambiguity. The phase is real, and the imaginary unit in the exponential must be distinguished from the coordinate index \(i\). At \(\rho_i=0\), the phase is arbitrary. Section 0 handles \(0^0\).
2. **NOT APPLICABLE.**
3. **M SAYS MORE** concerning how several coordinate turns combine.
   - It takes one fixed factor for all turns in a given coordinate.
   - It allows different factors in different coordinates.
   - It multiplies the factors when several coordinates turn together.
   - **M SAYS LESS** concerning determination of the factors from a wave.
4. **Uncarried words:** “we can fix from the Schrödinger wave.”

## M5a′ — MATHEMATICS

1. **YES.** The empty coordinate set gives the empty product, equal to 1.
2. **TRUE.** Every factor is 1, including factors with exponent zero. The equality holds path by path and consequently after summation.
3. **M SAYS MORE.** It establishes an exact special case in which the extra factors make no difference.
4. **Uncarried words:** Determination of the factors from measured or calculated waves.

## M5b — NOT FIXED

1. **YES** concerning the mathematical parameters. The statement about everything on file has no independently checkable domain within the supplied message.
2. **NOT APPLICABLE.** The identification of the expression without separate turn factors with \(\tau_i=1\) follows from M5a′. In Level 1, the time-turn factor can have any value without changing the sum because every path with a nonzero product moves forward in \(t\).
3. **M SAYS SOMETHING ELSE.** S5 asserts determination. M5b reports absence of a determination and refers to one particular family where partial determination is possible.
4. **Uncarried words:** The unrestricted assertion that the turn factor can be fixed from the Schrödinger wave.

**Printed DIFFERENCE — Substantially correct, with one important qualification.**

The claims concerning \(N=0,1,2,3\) in M11c are correct.

The assertion that the ordinary wave “alone fixes no \(\tau_i\)” has two possible meanings.

- The ordinary recurrence contains no free turn parameter. This is correct.
- Its values could never identify the corresponding parameter in a specified larger family with known tables. This is false.

**Counterexample class.** Whenever M6's two-step turning sum \(B(b,a)\) is nonzero,
\[
G_2^\tau(b,a)=G_2(b,a)+(\tau-1)B(b,a).
\]
Consequently equality with the ordinary two-step sum determines \(\tau=1\).

**Smallest instance.** Two places, the interchange matrix, and two steps returning to the starting place give \(G_2^\tau(a,a)=\tau\) and \(G_2(a,a)=1\).

The distinction between absence of a parameter in an expression and identification of that parameter by comparison with a larger family is missing.

## M6 — MATHEMATICS

1. **YES.** The update includes zero signed steps, the initial empty direction, and every combination of current direction and new sign.
2. **TRUE.** Each underlying path has exactly one direction history satisfying the update. Other direction histories contribute zero. The unique history remains defined when the underlying product is zero or a turn factor vanishes.

   At \(n=0\), the sum over final directions gives the identity as required.

   The added impossibility result is also true. Equality at \(n=1\) forces \(U'=U\). The two-step discrepancy is then
   \[
   (\tau-1)\sum_{\text{turning }m}U(b,m)U(m,a),
   \]
   which is nonzero under the printed hypotheses.

3. **M SAYS SOMETHING ELSE.** The construction proves sufficiency of the three-direction history and a conditional impossibility on the original point set. S6 asserts necessity and names only two parts.
4. **Uncarried words:** Unconditional “has to” and the implication that precisely two parts suffice in the stated general setting.

**Printed DIFFERENCE — Correct.**

One further qualification is available. Failure of the two-step obstruction does not establish that a table on \(\Omega\) suffices. A discrepancy may first occur after more steps.

**Instance.** Three points \(a,b,c\), with the only nonzero entries corresponding to \(a\to b\to c\to a\), each equal to 1. Give the coordinate values \(0,1,1\), respectively. Starting at \(a\), the signed steps are \(+,0,-\). No turn occurs on that particular two-step prefix, whereas a turn occurs on the three-step path. More generally, direction information can first matter after stationary steps. The printed obstruction is sufficient and makes no claim of necessity.

## M7a — DEFINITIONS

1. **YES.** The index ranges provide exactly one value at each index. At \(r=0\), only the final assignment remains. The requirement \(m\geq1\) prevents overlapping zero-length blocks.
2. **NOT APPLICABLE.**
3. **M SAYS LESS.** It defines exact closure of the product of a closed path. It establishes no cancellation.
4. **Uncarried words:** Cancellation, survival of standing waves and the attribution to the article.

## M7b — MATHEMATICS

1. **YES.**
2. **TRUE.** The last step of each block ends at \(\omega\), so every block has the original product \(z\). At \(r=0\), both sides equal 1, including when \(z=0\).
3. **M SAYS LESS.** It calculates repeated products and establishes no cancellation by itself.
4. **Uncarried words:** The selection of standing waves and the attribution.

## M7c — MATHEMATICS

1. **YES**, with two domain details. The summation requires positive integer \(R\). The displayed definition initially introduces \(S_R\) for \(|z|=1\), while the subsequent two extensions use the same finite polynomial for arbitrary complex \(z\). The polynomial itself is defined without difficulty there.
2. **TRUE.** For \(z\ne1\),
   \[
   (1-z)S_R(z)=1-z^R.
   \]
   All four cases and the trigonometric identity follow.

   The exact finite cancellation criterion is
   \[
   S_R(z)=0\iff z^R=1,\quad z\ne1.
   \]

   A stronger complete limit statement follows:
   \[
   \lim_{R\to\infty}\frac{S_R(z)}R=
   \begin{cases}
   1,&z=1,\\
   0,&|z|\leq1,\ z\ne1.
   \end{cases}
   \]
   For \(|z|>1\), the size tends to infinity. For \(|z|<1\), the unnormalized sum tends to \(1/(1-z)\), which is nonzero.
3. **M SAYS SOMETHING ELSE.** General finite cancellation is replaced by an exact criterion and a limit of normalized sums.
4. **Uncarried words:** Unqualified “paths that do not close in step cancel over the cycles.”

## M7d — DEFINITION

1. **YES.** The vector must belong to the complex vector space indexed by the finite set. The empty set gives only the zero vector.
2. **NOT APPLICABLE.**
3. **M SAYS LESS.** It states one meaning of standing for a specified trip.
4. **Uncarried words:** The assertion that the path sum itself produces and selects precisely these vectors.

## M7e — MATHEMATICS

1. **YES.** The norm definition covers zero-dimensional spaces. The condition defining \(g\) excludes an empty minimum. Positive integer \(R\) is understood.
2. **TRUE.** Orthogonality of the spectral subspaces gives, more strongly,
   \[
   \|E_R\|=
   \max_{\mu\ne1}\frac{|1-\mu^R|}{R|1-\mu|}
   \]
   when there is an eigenvalue other than 1.

   Indeed,
   \[
   \|E_R\psi\|^2
   =\sum_{\mu\ne1}
       \left|\frac{S_R(\mu)}R\right|^2\|P_\mu\psi\|^2.
   \]
   The printed bound follows. If no such eigenvalue exists, \(E_R=0\), including on the empty set.

   A stronger exact finite result is
   \[
   E_R=0\iff C^R=I
   \]
   for the unitary tables under consideration.

3. **M SAYS LESS** concerning unconstrained path sums.
   **M SAYS MORE** concerning the precise normalized limit, projection and finite error.
4. **Uncarried words:** The unconditional selection assertion, the direct identification of individual closing paths with the projected part, and the reference to the article.

**Printed DIFFERENCE under S7 — Correct, with three omissions.**

- Averages and unnormalized sums differ even on the surviving part. The latter contains \(RP\psi\).
- The unitary hypothesis is sufficient for the stated result. It is not necessary for convergence of every average. For example, \(C=0\) has average \(I/R\) and fixed space \(\{0\}\) on a nonzero space.
- Individual path products and eigenvalues of a trip table generally obey different equations. The missing identification is substantive.

**Smallest illustration of the last point.** On two points take
\[
C=\frac12
\begin{pmatrix}
1+i&1-i\\
1-i&1+i
\end{pmatrix}.
\]
Its eigenvalues are \(1,i\). Every entry has size \(1/\sqrt2\), so every nonempty individual path product has size strictly below 1. Nevertheless, the fixed space contains \((1,1)\).

Thus a nonzero surviving part can exist even when no individual nonempty path closes in the sense of M7a.

## M8 — DEFINITION

1. **YES.** The wave is defined for every \(n\geq0\) by the earlier weighted sum.
2. **NOT APPLICABLE.**
3. **AGREES** concerning selection of one point.
   **M SAYS MORE** concerning the wave from that point.
4. **Uncarried words:** Any assertion that all coordinate names necessarily have simultaneous numerical values.

## M8a — MATHEMATICS

1. **YES.** Section 0 specifies the meaning of a coordinate having values.
2. **TRUE.** At zero steps there is exactly one path if \(b=o\), and none otherwise. The existing path has empty step product 1 and every turn count zero. Consequently
   \[
   G_0^\tau(b,o)=[b=o].
   \]
   The printed reference to M3a is abbreviated. M4, M5a and the fixed-endpoint sum supply the remaining immediate definition substitutions.

   The additive-constant statement is also true. If \(c_i,\widetilde c_i\) give the same differences, then
   \[
   \widetilde c_i(b)-c_i(b)=\widetilde c_i(a)-c_i(a)
   \]
   for every pair \(a,b\).

3. **M SAYS MORE** concerning arbitrary coordinate counts and the initial wave.
   **M SAYS LESS** if the sentence requires a numerical value for each coordinate.
4. **Uncarried words:** The particular number 16 as a derived requirement. Also, uniqueness of a point from its numerical coordinates is unproved.

**Missing DIFFERENCE under S8.**

- The number of coordinates remains arbitrary.
- A signed coordinate need not have numerical values.
- Even when every coordinate has values, two distinct points may share every numerical coordinate value. Section 0 has no requirement that the combined coordinate map distinguish points.

# Section 2. What the mathematics says

## M9.0 — MATHEMATICS

1. **YES.** The section supplies \(V,C,S\). The exponential statements use a real time increment and a real symmetric matrix \(H\).
2. **TRUE.** Symmetry and unitarity give
   \[
   V^{-1}=V^\dagger=\overline V.
   \]
   Expanding the product with \(C-iS\) gives both real identities.

   The converse proof is valid because commuting real symmetric matrices admit simultaneous real orthogonal diagonalization. Every pair \(c_k,s_k\) lies on the unit circle, so the required real \(\theta_k\) exists.

   The exponential representation is generally nonunique. Independently replacing any \(\theta_k\) by \(\theta_k+2\pi l_k\), with \(l_k\in\mathbb Z\), gives another admissible \(H\).
3. **M SAYS MORE.** It proves existence of an exponential representation for every table in the stated class.
4. **Uncarried words:** Any implied uniqueness of \(H\), and any claim that every forward-only table belongs to this class.

## M9a — MATHEMATICS

1. **YES.**
2. **TRUE.** Entrywise conjugation respects multiplication, giving the stated real and imaginary identities.

   For the size-preservation equivalence, the condition at \(n=1\) gives \(C^2=I\), hence \(S^2=0\). A real symmetric matrix with square zero is zero. The converse follows from the diagonalization of the unitary \(V\).

   The example \(V=iI\) gives \(\operatorname{Re}V=0\), exactly as printed.

   More strongly, at a particular integer \(n\),
   \[
   (\operatorname{Re}V^n)^\dagger\operatorname{Re}V^n=I
   \iff V^{2n}=I.
   \]

3. **M SAYS SOMETHING ELSE** concerning equal size alone. The same sign and the specified mutually inverse matrices are used.
4. **Uncarried words:** The unconditional implication from equal size to a real cosine table.

## M9b — DEFINITION

1. **YES.** The family is defined for all integer indices.
2. **NOT APPLICABLE.**
3. **M SAYS LESS.** It supplies a temporal reflection condition and makes no assertion about the two proposed families.
4. **Uncarried words:** The identification of reality alone with temporal reflection symmetry.

## M9c — MATHEMATICS

1. **YES.** Invertibility allows all negative powers.
2. **TRUE.** The forward-only condition gives
   \[
   \forall n,\quad V^{2n}\psi_0=\psi_0.
   \]
   Necessity follows at \(n=1\), and sufficiency follows by integer powers of \(V^2\).

   The second family is unchanged under index reversal. The real-matrix identity extends to negative indices by exchanging the two summands.

   A stronger characterization is that the forward-only family is even exactly when \(\psi_0\) lies in the sum of the \(+1\) and \(-1\) eigenspaces.

3. **M SAYS SOMETHING ELSE.** S9 excludes all forward-only standing families. M9c identifies the entire exception.
4. **Uncarried words:** “option A can never give a standing wave in t.”

**Counterexample class to S9.** Every nonzero vector in the \(+1\) or \(-1\) eigenspaces, and every sum of such vectors.

**Smallest instance.** One place, \(V=[1]\), \(\psi_0=1\).

**Printed DIFFERENCE — Correct, incomplete.**

It correctly distinguishes the two standing conditions, the forward-only exception, and the exclusion of paths that change time direction. It misses the following.

- Forward-only movement alone does not imply a fixed exponential table with real symmetric \(H\). The additional section 2 hypotheses carry that result.
- Equal sizes alone do not imply the real sum. M9a gives the explicit opposite-sign calculation.
- The matrix of the even family is real. Its output need not be real for complex initial data.
- The equal-weight two-family expression generally fails to preserve the squared norm.

## M10a — DEFINITION

1. **YES.** It is a finite recurrence with \(X\ne\varnothing\), including \(M=0\).
2. **NOT APPLICABLE.** For fixed tables and specified current vector, the next vector is uniquely determined.
3. **AGREES** concerning determination at the next step from the whole current vector.
4. **Uncarried words:** Any assertion of reverse determination, or that an individual value at one place suffices.

## M10b — MATHEMATICS

1. **YES.**
2. **TRUE.** Successive substitution gives
   \[
   \psi_M=K_MK_{M-1}\cdots K_1\psi_0.
   \]
   The corresponding block of \(U^M\) is exactly this product. M3c identifies it with the specified sum over paths. At \(M=0\), the identity matrix supplies the result.
3. **AGREES** concerning the unrestricted sum in Level 1.
   **M SAYS MORE** by allowing arbitrary complex tables.
4. **Uncarried words:** The experimental comparison and numerical count.

## M10c — MATHEMATICS

1. **YES**, with the setting understood to use the actual real coordinate of \(X\) for \(x\). The numerical calculation additionally specifies equal spacing, step sizes, phase, wavelength, longitudinal separation and endpoints.
2. **TRUE.** For any real \(a,b,m\),
   \[
   (m-a)(b-m)<0
   \iff m<\min(a,b)\ \text{or}\ m>\max(a,b).
   \]
   The two sets of intermediate places partition \(X\). Subtracting the restricted sum therefore gives exactly the omitted sum.

   The two-place interchange example is correct. At \(a=b=0\), the intermediate place \(1\) contributes 1 and the intermediate place \(0\) contributes 0. The full sum is 1 and the restricted sum is 0.

### Independent numerical calculation

The grid spacing is exactly
\[
h=\frac{97.44}{16}\,\mu\mathrm m
=6.09\,\mu\mathrm m
=6090\,\mathrm{nm}.
\]

The coefficient in the return-path phase is
\[
\frac{h^2}{\lambda\Delta z}
=\frac{6090^2}{795\cdot15000000}
=\frac{41209}{13250000}.
\]

Thus the return sum is exactly
\[
1+2\sum_{k=1}^8
\exp\left(2\pi i\frac{41209k^2}{13250000}\right).
\]

I evaluated the expression using rational bounds for \(\pi\), rational polynomial evaluation and a bounded exponential remainder. The two independently calculated decimal prefixes below contain 48 digits after the decimal point.

| Quantity | Document | Independent calculation |
|---|---|---|
| Phase coefficient | \(41209/13250000\) | \(41209/13250000\) |
| Restricted sum | \(1\) | \(1\) |
| \(\lvert G_2\rvert\) | \(15.563771245134490866353006920421\ldots\) | \(15.563771245134490866353006920421867228478313182373\ldots\) |
| \(1/\lvert G_2\rvert^2\) | \(0.004128291183523986138995590086\ldots\) | \(0.004128291183523986138995590086680623227996313347\ldots\) |
| First value, six decimal places | \(15.563771\) | \(15.563771\) |
| Second value, six decimal places | \(0.004128\) | \(0.004128\) |

The exact sum and every printed decimal agree.

For the precision check, the largest exponential argument is below \(13/10\). Through degree 52 the individual remainder is bounded by
\[
\frac{(13/10)^{53}}{53!}.
\]
The rational bounds used for \(\pi\) differ by less than \(10^{-61}\). Propagating both bounds leaves the displayed 48-digit prefixes unchanged.

3. **M SAYS MORE.** It proves precisely when omission changes the two-step result, and supplies two concrete calculations.
4. **Uncarried words:** Any assertion that the reported experiment conducted this particular two-step comparison.

**The numerical example is exactly what it claims to be.** It is a calculation from specified entries. Its six-decimal displays are correctly identified as rounded values.

## M10d — MATHEMATICS

1. **YES.** The specific grid uses five steps, six time layers and the initial middle place at layer zero. The general formula requires nonnegative integer counts \(\alpha,\beta,n\) and \(P=\alpha+\beta+1\).
2. **TRUE.** Ignoring zero moves, a sequence with no reversal is weakly increasing or weakly decreasing. The only overlap is the constant sequence.

   The number of weakly increasing sequences with the specified starting place is the number of multisets of size \(n\) drawn from \(\alpha+1\) admissible places,
   \[
   \binom{\alpha+n}{n}.
   \]
   The decreasing count follows in the same way.

   The proof includes \(n=0\), a one-place grid, endpoints of the grid and asymmetric starts.

| Quantity | Document | Independent calculation |
|---|---:|---:|
| Number of points | \(17\cdot6=102\) | \(102\) |
| Five unrestricted later points | \(102^5=11,040,808,032\) | \(11,040,808,032\) |
| Five successive place choices | \(17^5=1,419,857\) | \(1,419,857\) |
| Increasing count | \(\binom{13}{5}=1,287\) | \(1,287\) |
| No turn | \(2,573\) | \(2(1,287)-1=2,573\) |
| With a turn | \(1,417,284\) | \(1,419,857-2,573=1,417,284\) |

   The number of M1 paths from that starting event excluded solely by the time-layer restriction is exactly
   \[
   11,040,808,032-1,419,857
   =11,039,388,175.
   \]

3. **M SAYS MORE.** It gives a general counting formula and distinguishes two path sets.
   **M SAYS SOMETHING ELSE** concerning the evidential status of the count. The count is mathematical.
4. **Uncarried words:** “By observation” as applied to the count of turning paths.

## M10e — OBSERVED

1. **YES** concerning the counting domain. Four intermediate places are free for fixed starting and ending places.
2. **NOT APPLICABLE.** The arithmetic is exact:
   \[
   17^4=83,521,\qquad
   17\cdot83,521=1,419,857.
   \]
   The experimental comparison is reported through M3f.
3. **AGREES** concerning the reported comparison with the entire squared sum.
4. **Uncarried words:** Direct observation of individual path histories, quantitative significance of the agreement beyond the supplied report, and the calendar attribution to August.

**Printed DIFFERENCE under S10 — Correct, incomplete.**

It identifies the distinction between calculation and observation, and the absence of a direct experimental comparison against the turn-excluded sum.

It additionally needs to distinguish the complex sum from its squared size, the common normalization where required, and the fact that the camera comparison does not identify the separate contribution of each turning path.

## M11a — MATHEMATICS

1. **YES.**
2. **TRUE.** M2c and M10b establish exactly the two statements. Neither requires the tables to be unitary.
3. **AGREES.** The mathematical expression in Level 1 is forward only in \(t\) and obeys the defined finite recurrence exactly.
4. **Uncarried words:** An assertion of exact experimental equality, should “exactly” be extended from the expression to the readings.

## M11b — MODEL PREMISE

1. **YES.** It requires \(t\in\iota\).
2. **NOT APPLICABLE.** This premise is incompatible with Level 1 if imposed on its same table, by M2c.
3. **AGREES** if “this part” refers to the introduction of backward time steps.
4. **Uncarried words:** The attribution of the premise to a particular person is outside the mathematics.

## M11c — MATHEMATICS

1. **YES**, with three details.
   - \(N\) is a nonnegative integer and \(j\) is an integer with \(|j|\leq N\).
   - Only entries whose endpoints belong to the specified grid are present.
   - The point set is nonempty under section 0, hence \(X\ne\varnothing\). The statements about identifying \(\tau\) require this condition.

2. **TRUE.** The path decomposition and ordered product are valid. A prefix of any \(N\)-step sign sequence has absolute sum at most \(N\), so the finite grid excludes none of the relevant sign sequences.

   For a fixed sign sequence,
   \[
   \prod_{k=N}^{1}\left(\frac12 V^{s_k}\right)
   =2^{-N}V^{\sum_k s_k}.
   \]
   The turn count is exactly the number of sign changes. All spatial sums therefore share the matrix factor \(V^j\).

   At \(N=0\), the empty sign sequence has sum zero, no changes and product \(I\).

   The binomial formula at \(\tau=1\) follows because the number of positive signs must be \((N+j)/2\).

### Independent enumeration

For \(N=2\),
\[
T_2(0;\tau)=2\tau,
\qquad
G_2^\tau(0,0)=\frac{\tau}{2}I.
\]

For \(N=3\),
\[
T_3(\pm1;\tau)=2\tau+\tau^2,\qquad
T_3(\pm3;\tau)=1.
\]

| Quantity | Document | Independent calculation |
|---|---|---|
| Forward then backward matrix product | \(I/4\) | \(I/4\) |
| \(N=2,\ j=0\) | \(\tau I/2\) | \(\tau I/2\) |
| \(T_3(1;\tau)\) | \(2\tau+\tau^2\) | \(2\tau+\tau^2\) |
| \(T_3(1;-2)\) | \(0\) | \(0\) |
| \(T_3(1;0)\) | \(0\) | \(0\) |
| Extreme coefficient at \(N=3\) | \(2^{-3}\) | \(1/8\) |

At \(N=3\), equality of the two polynomials is equivalent to
\[
(\tau'-\tau)(\tau'+\tau+2)=0.
\]
The uniqueness claim at \(\tau=-1\) is exact.

For an additional independent check I chose \(N=4\) and enumerated all 16 sign sequences at \(\tau=1,-2\).

| \(j\) | Document's general formula, expanded | Enumeration at \(\tau=1\) | Enumeration at \(\tau=-2\) |
|---:|---|---:|---:|
| \(-4\) | \(1\) | 1 | 1 |
| \(-2\) | \(2\tau+2\tau^2\) | 4 | 4 |
| \(0\) | \(2\tau+2\tau^2+2\tau^3\) | 6 | \(-12\) |
| \(2\) | \(2\tau+2\tau^2\) | 4 | 4 |
| \(4\) | \(1\) | 1 | 1 |

Odd \(j\) gives zero at both parameter values. The matrix coefficients are the displayed numbers divided by 16 and multiplied by \(V^j\).

3. **M SAYS MORE.** It specifies a particular backward table, step size, common turn factor and complete time-step distribution.
4. **Uncarried words:** No assertion in S11 determines these choices.

**Printed DIFFERENCE — Correct concerning the mathematical choices.** The initial sentence claiming no difference between S11 and M11a–M11b requires the reading of “this part” described above. The particular two-way formula is additional mathematics.

### Stronger result from M11c — Complete determination of the turn factor

The document ends its detailed identification calculation at \(N=3\). The same mathematics supplies the answer for every \(N\).

Assume \(X\ne\varnothing\), known invertible \(V\), and the full complex values over all \(j\).

| Number of steps | Exact determination of \(\tau\) |
|---|---|
| \(N=0,1\) | No dependence on \(\tau\) |
| \(N=2\) | Unique for every \(\tau\) |
| \(N=3\) | The alternatives are \(\tau\) and \(-2-\tau\), coincident only at \(-1\) |
| \(N=4\) | Unique except for the pair \((-1\pm i\sqrt3)/2\) |
| \(N=5\) | Unique except for the pair \((-1\pm2i)/3\) |
| Every \(N\geq6\) | Unique for every complex \(\tau\) |

**Derivation.** Put
\[
F_l(x)=T_N(N-2l;x).
\]
Here \(l\) counts the negative signs.

For a word containing \(p\) positive signs and \(q\) negative signs, with both positive, a decomposition into \(a\) positive runs and \(b\) negative runs has
\[
\binom{p-1}{a-1}\binom{q-1}{b-1}
\]
choices for the run lengths. There are two possible starting signs when \(a=b\), one when \(|a-b|=1\), and none otherwise. The number of changes is \(a+b-1\).

This gives
\[
F_1(x)=2x+(N-2)x^2
\]
and, for \(N\geq4\),
\[
F_2(x)-F_1(x)
=\frac{N-3}{2}\left(4x^3+(N-4)x^4\right).
\]

Suppose distinct \(x,y\) give the same whole wave. Since \(V^j\) is invertible, the corresponding \(F_l\) must agree. Set \(s=x+y\) and \(q=xy\).

Equality of \(F_1\) gives
\[
s=-\frac2{N-2}.
\]

Equality of \(F_2-F_1\), after dividing by \(x-y\), gives
\[
4(s^2-q)+(N-4)(s^3-2sq)=0.
\]
Substitution yields
\[
q=\frac{N}{(N-2)^2}.
\]

The only possible distinct pair is therefore
\[
x,y=\frac{-1\pm i\sqrt{N-1}}{N-2}.
\]

For \(N=4,5\), reversal of every sign gives \(F_l=F_{N-l}\). Thus the coefficients already checked exhaust the distinct possibilities. The indicated pairs really do give identical waves.

For \(N\geq6\), the same run count gives
\[
\begin{aligned}
F_3(x)-F_2(x)
={}&\frac{N-5}{2}\left(4x^3+(N-4)x^4\right)\\
&+\frac{(N-4)(N-5)}6
\left(6x^5+(N-6)x^6\right).
\end{aligned}
\]

The first bracket already agrees at \(x,y\). For the second bracket the divided difference is
\[
\begin{aligned}
&6(s^4-3s^2q+q^2)\\
&\quad +(N-6)(s^5-4s^3q+3sq^2)\\
&=-\frac{16N(N-1)}{(N-2)^5}\ne0.
\end{aligned}
\]
Consequently \(F_3(x)\ne F_3(y)\). No distinct pair survives for \(N\geq6\).

This is a result of the specified M11c construction alone. It does not require symmetry or unitarity of \(V\).

## M12a — MATHEMATICS

1. **YES.** The real argument is locally specified. The constant matrix makes the first differentiability assumption sufficient for the second derivative to exist.
2. **TRUE.** Differentiation gives
   \[
   \psi''=-\frac{H^2}{\hbar^2}\psi.
   \]
   Conjugation gives the same equation when \(H^2\) is real. Adding yields the printed second-order equation.

   The one-place example is correct:
   \[
   i e^{-iEt/\hbar}
   =\sin(Et/\hbar)+i\cos(Et/\hbar),
   \]
   hence \(\phi=2\sin(Et/\hbar)\), which is odd for \(E\ne0\).

   The two functions in the mirror proof satisfy the same reversed first-order equation when \(H\) is real. Uniqueness of the finite-dimensional initial-value problem proves the equivalence.

   The added weakening of the hypothesis to real \(H^2\) for the second-order claim is correct.

3. **M SAYS SOMETHING ELSE.** It proves a reality statement and a differential equation. Actual reflection in time additionally requires real initial data for the stated conjugation identity.
4. **Uncarried words:** Unconditional “mirror in time” and conditional identification of reality with standing.

## M12b — MATHEMATICS

1. **YES.** The hypotheses provide the inverse, real vectors and derivatives.
2. **TRUE.** Substituting the second-order equation gives
   \[
   \psi'=\frac12\left(\phi'-\frac{i}{\hbar}H\phi\right).
   \]
   Multiplication by \(i\hbar\) gives \(H\psi\).

   The real and imaginary parts give the prescribed real sum. The reverse calculation
   \[
   i\hbar H^{-1}\phi'=\psi-\overline\psi
   \]
   establishes recovery of the original solution.

   Symmetry is unnecessary.

   The invertibility condition is also necessary for unique recovery over all initial vectors in the real-matrix setting. For any nonzero real \(v\in\ker H\), adding \(iv\) to a solution leaves its entire \(\phi\) unchanged.
3. **M SAYS LESS** concerning arbitrary real functions and arbitrary real matrices.
   **M SAYS MORE** by supplying exact two-sided recovery under the stated hypotheses.
4. **Uncarried words:** Unrestricted recovery for singular \(H\), or for an arbitrary real function of time.

## M12c — MATHEMATICS

1. **YES**, with integer indices understood to extend through all indices used in the centered recurrence. The phrase concerning multiples of \(\pi\) must include negative integer multiples.
2. **TRUE.** The forward calculation follows from \(V+V^{-1}=2C\).

   In the reverse calculation, \(CS=SC\) permits \(C\) to commute with \(S^{-1}\). Therefore
   \[
   S\phi_n+C\chi_n
   =S^{-1}(\phi_n-C\phi_{n+1})
   =\chi_{n+1}.
   \]
   Together with the real-part identity, this proves the recurrence for \(\psi_n\).

   Diagonalization gives exactly
   \[
   S=-\sin(H\varepsilon/\hbar).
   \]
   Its invertibility is equivalent to
   \[
   h\varepsilon/\hbar\notin\pi\mathbb Z
   \]
   for every eigenvalue \(h\).

   The one-place example gives \(V=-1\), \(S=0\), with \(H=\pi\hbar/\varepsilon\ne0\).

   A stronger statement is available. The discrete proof only uses
   \[
   V^{-1}=\overline V,
   \qquad S\ \text{invertible for recovery}.
   \]
   The first identity already gives the two identities concerning \(C,S\).

3. **M SAYS MORE.** S12 gives only the continuous recovery expression. M12c supplies its discrete counterpart and the extra spectral restriction.
4. **Uncarried words:** An unrestricted equivalence between continuous and discrete recoverability.

**Printed DIFFERENCE under S12 — Correct, with three qualifications.**

- The real \(H^2\) extension in M12a applies specifically to the real second-order sum.
- The unitary and symmetric assumptions are sufficient for M12c. The weaker algebraic condition just exhibited also suffices.
- A real even \(\phi\) can exist without the original \(\psi\) being determined when \(H\) is singular.

## M13a — MATHEMATICS

1. **YES.** The references supply invertibility and the relevant solution conditions. The nonempty restriction covers the claim of nonuniqueness from one real vector.
2. **TRUE.** Taking real and imaginary parts gives exactly the four expressions.

   The two initial values \(u+iv_1\) and \(u+iv_2\) have identical \(\phi=2u\) and different imaginary parts. Both extend to solutions by the respective evolution equations. In the discrete case the invertibility of \(V\) permits both time directions.

   The stronger exact statement is that, under the recovery hypotheses, the pairs \((\phi,\phi')\) and \((\phi_n,\phi_{n+1})\) separately give one-to-one descriptions of the complex state.
3. **M SAYS LESS** concerning momentum and the assertion of standing.
   **M SAYS MORE** concerning exactly which data determine the state.
4. **Uncarried words:** “momentum” and the unconditional standing description.

## M13b — MATHEMATICS

1. **YES**, using the continuous recovery setting of M13a and M12b. The phase is defined modulo \(2\pi\) for a nonzero value.
2. **TRUE.** The formula is the argument of the complex number with precisely the displayed real and imaginary parts.

   The support assertion follows from
   \[
   (H^{-1}\phi')(x)=\sum_yH^{-1}(x,y)\phi'(y).
   \]
   The printed statement concerns which derivative entries can enter. It does not assert that varying each such entry changes the phase at every possible state.
3. **M SAYS MORE** concerning dependence on spatially separated derivative values.
   **M SAYS LESS** concerning momentum and any phase at zero amplitude.
4. **Uncarried words:** An assertion that the derivative at \(x\) alone always carries the phase at \(x\).

## M13c — MATHEMATICS

1. **YES**, for adjacent places for which \(x+h\in X\), with the printed restrictions on \(m,h,H\). The coefficient comparison requires an existing pair of distinct neighbours.
2. **TRUE.** Direct multiplication gives
   \[
   \operatorname{Im}(\overline{\psi(x)}\psi(x+h))
   =\frac14\bigl(\phi(x)\chi(x+h)-\chi(x)\phi(x+h)\bigr).
   \]

   The separate derivative identity has the printed sign:
   \[
   \frac{d|\psi(a)|^2}{dt}
   =\frac2\hbar\sum_bH(a,b)
        \operatorname{Im}(\overline{\psi(a)}\psi(b))
   =-\sum_bJ(a,b).
   \]

   For \(H(x,x+h)=-\kappa\),
   \[
   J(x,x+h)=\frac{2\kappa}{\hbar}
       \operatorname{Im}(\overline{\psi(x)}\psi(x+h)).
   \]
   The coefficient comparison gives exactly
   \[
   \kappa=\frac{\hbar^2}{2mh}.
   \]
   Necessity for every \(\psi\) follows by choosing the two entries to be \(1,i\).

   A stronger identity is
   \[
   J(a,b)=-J(b,a),
   \]
   since \(H\) is real symmetric. This gives exact cancellation in the sum over all ordered pairs.

3. **M SAYS SOMETHING ELSE.** It calculates a specified expression involving neighbouring places and derives the pairwise contributions to the change in squared size. Momentum is never defined.
4. **Uncarried words:** “momentum” as a separately established quantity.

**Printed DIFFERENCE under S13 — Correct, with three additions.**

- The nonzero example for non-neighbouring \(a,b\) requires distinct places. For \(a=b\), \(J(a,a)=0\) identically.
- Changes in time alone do not determine phase in general. M13b also uses the current value of \(\phi(x)\).
- The forward and conjugate solutions sum to a real vector. M12a shows that this vector need not satisfy M9b's standing condition.

# Section 3. Two other sentences

## M14 — MATHEMATICS

1. **YES** for the inequality and arithmetic. The symbols \(\lambda,\Delta z,\Delta x,L\) have the needed domains. The initial identification with the experimental action is an attributed input. The source expression is supplied within M14.
2. **TRUE.** The inequality is exact.

   Write
   \[
   u=\left(\frac{\Delta x}{\Delta z}\right)^2.
   \]
   Then
   \[
   \begin{aligned}
   &\frac{(\Delta x)^2}{2\Delta z}-(L-\Delta z)\\
   &\quad=\Delta z\left(1+\frac u2-\sqrt{1+u}\right)\\
   &\quad=\frac{\Delta z\,u^2}
        {4(1+u/2+\sqrt{1+u})}.
   \end{aligned}
   \]
   The denominator in the last expression is at least 8. Equality occurs at \(u=0\), and both printed inequalities are strict for \(u>0\).

   An equivalent exact remainder is
   \[
   \frac{(\Delta x)^4}
   {2\Delta z(L+\Delta z)^2}.
   \]

   The coefficient \(1/8\) is best possible as a universal coefficient because
   \[
   \lim_{u\to0^+}
   \frac{1+u/2-\sqrt{1+u}}{u^2}=\frac18.
   \]

### Independent arithmetic

The exact quantities in metres are
\[
\Delta x=\frac{97440}{10^9}\,\mathrm m,\qquad
\Delta z=\frac{15000000}{10^9}\,\mathrm m,\qquad
\lambda=\frac{795}{10^9}\,\mathrm m.
\]

| Quantity | Document | Independent calculation |
|---|---|---|
| Length bound, exact fraction in metres | \(\frac{5094545043}{1525878906250000000000}\) | \(\frac{5094545043}{1525878906250000000000}\) |
| Length bound, exact decimal in metres | \(3.33876103938048\cdot10^{-12}\) | \(3.33876103938048\cdot10^{-12}\) |
| Phase bound | \(\frac{1698181681\pi}{202178955078125}\) | \(\frac{1698181681\pi}{202178955078125}\) |

All printed values agree exactly.

For \(n\) steps, every individual remainder has the same nonnegative sign. Consequently the stronger two-sided statement is
\[
\begin{aligned}
0\leq{}&
\sum_{k=1}^n\frac{\pi(\Delta x_k)^2}{\lambda\Delta z}
-\frac{2\pi}{\lambda}
 \left(\sum_{k=1}^nL_k-n\Delta z\right)\\
\leq{}&
\frac{2\pi}{\lambda}\sum_{k=1}^n
\frac{(\Delta x_k)^4}{8\Delta z^3}.
\end{aligned}
\]
The lower and upper equalities occur precisely when every transverse displacement vanishes, including the empty path.

3. **M SAYS MORE** by giving an exact error bound valid for every real transverse displacement.
   **M SAYS LESS** concerning the interpretation of the experimentally reported phase as pure Geometry.
4. **Uncarried words:** “pure Geometry” as a conclusion beyond dependence on the listed lengths and the supplied action expression.

**Printed DIFFERENCE — Correct, with one further distinction.**

The bound is on the difference from the excess-length phase. The constant \(2\pi n\Delta z/\lambda\) is common only to paths with the same total longitudinal separation as specified. An unrestricted comparison across different durations cannot discard it on the strength of this calculation.

**M14 contains an exact inequality.** The quadratic phase is an approximation to the length expression with a proved error, and the inequality itself contains no approximation.

## M15a — MATHEMATICS

1. **YES.** The continuum integral has its own explicit domain \(D>0,r>0\). The general extension specifies real \(d\).
2. **TRUE.** With
   \[
   s=\frac{r^2}{4Dt},\qquad
   t=\frac{r^2}{4Ds},\qquad
   dt=-\frac{r^2}{4D}s^{-2}\,ds,
   \]
   the integral becomes
   \[
   \frac{r^{2-d}}{4\pi^{d/2}D}
   \int_0^\infty s^{d/2-2}e^{-s}\,ds.
   \]
   Convergence at zero requires
   \[
   \frac d2-2>-1\iff d>2.
   \]
   The exponential gives convergence at infinity for all real \(d\).

| Quantity | Document | Independent calculation |
|---|---|---|
| General coefficient | \(\frac{\Gamma(d/2-1)}{4\pi^{d/2}D}\) | \(\frac{\Gamma(d/2-1)}{4\pi^{d/2}D}\) |
| Distance power | \(r^{2-d}\) | \(r^{2-d}\) |
| Convergence | \(d>2\) | \(d>2\) |
| \(d=3\) coefficient before gamma evaluation | \(\frac1{4\pi^{3/2}Dr}\) | \(\frac1{4\pi^{3/2}Dr}\) |
| Gamma value | \(\sqrt\pi\) | \(\sqrt\pi\) |
| Final \(d=3\) integral | \(\frac1{4\pi Dr}\) | \(\frac1{4\pi Dr}\) |

   The general calculation produces the dimension giving inverse distance:
   \[
   2-d=-1\iff d=3.
   \]
3. **M SAYS LESS.** It proves the integral for the stated positive integrand. It does not establish that this integrand is generated by all paths in section 1.
4. **Uncarried words:** “the sum over all paths” as the provenance of this integrand.

## M15b — MATHEMATICS

1. **YES.** \(D,r,\hbar>0\), \(m\ne0\) real, and the general convergence assertion concerns real \(d\).
2. **TRUE.** Set \(a=mr^2/(2\hbar)\). The substitution gives
   \[
   (4\pi D)^{-3/2}|a|^{-1/2}
   \int_0^\infty s^{-1/2}e^{i\operatorname{sign}(a)s}\,ds.
   \]
   The printed oscillatory gamma integral has value
   \[
   \sqrt\pi e^{i\operatorname{sign}(a)\pi/4}.
   \]
   Substituting \(|a|^{-1/2}=\sqrt{2\hbar/|m|}/r\) gives precisely
   \[
   \frac{e^{i\operatorname{sign}(m)\pi/4}
   \sqrt{2\hbar/|m|}}
   {8\pi D^{3/2}r}.
   \]

   The quoted gamma identity can also be checked by integrating with a positive damping parameter \(u\), giving
   \[
   \int_0^\infty s^{-1/2}e^{-(u\mp i)s}\,ds
   =\sqrt\pi(u\mp i)^{-1/2}.
   \]
   The ordinary improper integral exists by the printed convergence argument, so its value equals the limit as \(u\downarrow0\).

   In the general case, the exponent is \(d/2-2\). The convergence requirements are
   \[
   d>2\quad\text{at zero},\qquad d<4\quad\text{at infinity}.
   \]
   The printed intervals with \(\cos s\geq1/2\) have length \(2\pi/3\), and the lower bound \(\pi/3\) on their real contributions is correct.

   Absolute convergence would require simultaneously \(d>2\) and \(d<2\). No real \(d\) satisfies both.

3. **M SAYS LESS** concerning the origin of the integrand.
   **M SAYS MORE** concerning phase, conditional convergence and the full dimension range.
4. **Uncarried words:** The identification of this particular continuum expression with the sum over every path of the tested formula.

**Printed DIFFERENCE under S15 — Correct, with one qualification and two further findings.**

The phrase identifying M15b with the tested formula requires the same missing derivation that the DIFFERENCE subsequently acknowledges.

The finite two-place calculation is exact:
\[
u=\frac{\sqrt5-1}{2},\qquad
u^2+u=1,\qquad
\frac{u}{1-u^2}=1.
\]
Also \(0<u<1\), so the summed powers converge.

The document's illustration with just one distance cannot establish a distance dependence. The general failure can be demonstrated with several distances.

**Counterexample class to the unrestricted S15 reading.** Any finite placement with distinct points and \(U=0\) gives zero between every distinct pair after summing all nonnegative powers.

**Smallest instance.** Two points a positive distance apart, with \(U=0\).

**Stronger multi-distance instance.** Three places at \(0,1,3\), with
\[
U=\begin{pmatrix}
0&1&1\\
0&0&0\\
0&0&0
\end{pmatrix}.
\]
Here \(U^2=0\). The entries of \(I+U\) from the second and third places to the first are both 1, although the distances are 1 and 3. No common nonzero inverse-distance coefficient exists.

# Section 4. Standing and stability

## M16a — MATHEMATICS

1. **YES.** Invertibility suffices. The resulting trip table is the identity and belongs to the unitary trip setting.
2. **TRUE.** For every nonnegative integer \(n\),
   \[
   (V^{-1})^n=(V^n)^{-1}.
   \]
   This includes \(n=0\).
3. **AGREES** under the specified inverse-step interpretation.
   **M SAYS MORE** by establishing the assertion for every invertible \(V\).
4. **Uncarried words:** The choice of the inverse as the backward step.

## M16b — MATHEMATICS

1. **YES.** The nontrivial classification uses \(n\geq1\). At \(n=0\), every vector is fixed.
2. **TRUE.** The spectral components are mutually orthogonal, so
   \[
   \sum_\mu(\mu^{2n}-1)P_\mu\psi=0
   \]
   exactly when every component with \(\mu^{2n}\ne1\) vanishes.

   The zero vector is included as the empty sum of allowed components.
3. **M SAYS SOMETHING ELSE.** S16 asserts preservation without a spectral restriction. The same-table return gives the exact restriction.
4. **Uncarried words:** Unconditional preservation for this choice of return step.

## M16c — MATHEMATICS

1. **The product is well formed.** There is a scope conflict with the section's unitary trip-table setting. The resulting table is unitary precisely when \(|\tau|=4^n\), on a nonempty space.
2. **TRUE.** There is exactly one sign change in the specified nonempty outgoing-and-returning sequence. Therefore
   \[
   \tau( \tfrac12V^{-1})^n(\tfrac12V)^n
   =\tau4^{-n}I.
   \]
   A nonzero vector is fixed precisely when \(\tau=4^n\).

   The conclusion remains algebraically true for nonunitary products.

   A stronger result follows for repeated copies of this particular trip. Concatenating \(r\geq1\) copies gives \(2r-1\) sign changes, including the joins. Its complete factor is
   \[
   \tau^{2r-1}4^{-nr}I.
   \]
   Taking the \(r\)-th power of the isolated trip factor instead gives
   \[
   \tau^r4^{-nr}I.
   \]
   The two expressions generally differ. The difference is exactly the turn information at the joins.
3. **M SAYS SOMETHING ELSE.** Preservation is conditional on a particular turn factor and trip length.
4. **Uncarried words:** Unconditional preservation for this construction.

**Printed DIFFERENCE under S16 — Correct, incomplete.**

It omits three consequences.

- The M16c product generally falls outside the unitary trip setting of section 4.
- One fixed \(\tau\) cannot make every positive trip length preserve nonzero waves in M16c.
- Repeated isolated trip products generally fail to count turns at the joins. M6 supplies the additional history needed to retain them.

## M17a — DEFINITION

1. **YES.** The unitary trip setting and M7e supply the projection. The definition includes the zero vector.
2. **NOT APPLICABLE.**
3. **M SAYS LESS.** It assigns a mathematical meaning to stability.
4. **Uncarried words:** “needs to be.”

## M17a′ — MATHEMATICS

1. **YES.** The exception concerning absence of a nonidentity eigenvalue is covered.
2. **TRUE.** An orthogonal projection fixes exactly its range. The asserted equivalence follows immediately.

   The convergence bound is
   \[
   \left\|\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi\right\|
   \leq\frac{2\|\psi\|}{Rg}
   \]
   whenever \(g\) is required. Otherwise the difference is identically zero.

   The stronger conclusion is convergence uniformly over the unit ball, by M7e.
3. **M SAYS MORE** concerning exact convergence of averages.
   **M SAYS LESS** concerning any requirement on the original wave.
4. **Uncarried words:** Necessity of stability of the entire original wave.

## M17b — MATHEMATICS

1. **YES.** Positive integer \(R\), nonzero eigenvectors, and the general-vector extension are all covered.
2. **TRUE.** The eigenvector claim follows from
   \[
   C\psi-\psi=(\mu-1)\psi.
   \]
   The finite sum is \(S_R(\mu)\psi\). Unitarity gives \(|\mu|=1\), so M7c applies.

   For \(\mu\ne1\), the exact cancellation criterion is stronger than the printed sufficient condition:
   \[
   \sum_{r=0}^{R-1}C^r\psi=0
   \iff \mu^R=1.
   \]
   If the least positive order is \(k\), cancellation holds exactly at multiples of \(k\).

   The general-vector proof follows from orthogonality as printed.
3. **M SAYS MORE** concerning characterization and finite cancellation.
   **M SAYS LESS** concerning necessity of the entire wave being stable.
4. **Uncarried words:** “needs to be.”

**Printed DIFFERENCE under S17 — Correct.** It accurately distinguishes stability of the whole wave from convergence of its average to the stable part. Nothing in these items forces the original wave to equal its projection.

## M18 — MATHEMATICS

1. **YES.** The nonzero factor-vector hypotheses require nonempty factor spaces whenever such vectors are asserted to exist. The direct-sum identity also covers zero-dimensional spaces.
2. **TRUE.** On a pure product,
   \[
   (C_A\otimes C_B)(\psi_A\otimes\psi_B)
   =(C_A\psi_A)\otimes(C_B\psi_B)
   =\mu_A\mu_B(\psi_A\otimes\psi_B).
   \]
   The tensor product of the two nonzero vectors is nonzero, so the fixed-vector criterion is exact.

   The spectral decomposition is valid. The projections
   \[
   P^A_\mu\otimes P^B_\nu
   \]
   have mutually orthogonal ranges and sum to the identity. The stated direct sum follows.

   The stronger dimension identity is
   \[
   \dim\ker(C_A\otimes C_B-I)
   =\sum_\mu
      \dim E_A(\mu)\,\dim E_B(\overline\mu),
   \]
   with unavailable eigenspaces contributing zero.

   The multiple-trip condition is unnecessary for this product result. Every unit-size \(\mu_A\) admits the same algebraic matching when the needed eigenvalue occurs.

3. **M SAYS SOMETHING ELSE.** S18 concerns a carrier closing over several trips. M18 establishes one-trip stability of a combined vector under a specified product construction.
4. **Uncarried words:** Identification of the mathematical factors as carrier and signal, and any requirement that the carrier itself close after finitely many trips.

**Printed DIFFERENCE — Correct, with three qualifications.**

- The example \(C=\operatorname{diag}(1,-1)\), \(\psi=(1,1)\) gives \(P\psi=(1,0)\), exactly as printed.
- It is the normalized averages that converge to \(P\psi\). The unnormalized sums need not converge.
- Every table admits a trivial product with a one-dimensional identity factor. The meaningful unproved assertion concerns a nontrivial decomposition representing the two stated parts.

There is also a direct general characterization of multiple-trip closure without assuming any product form:
\[
C^k\psi=\psi
\iff
P_\mu\psi=0
\quad\text{for every }\mu\text{ with }\mu^k\ne1.
\]
This follows from the same orthogonal decomposition. It gives the precise distinction between closure over \(k\) trips and stability over one.

## M19a — DEFINITION

1. **YES.** Both lengths are positive. The expression always gives a complex factor of size 1.
2. **NOT APPLICABLE.**
3. **M SAYS LESS.** It specifies the relation between wavelength, length and trip factor. It gives no range by itself.
4. **Uncarried words:** The importance, novelty and existence of an enlarged range in a particular construction.

One unrecorded property is that a trip factor generally fails to determine a unique wavelength. For any \(\alpha\in[0,1)\) with \(\mu=e^{2\pi i\alpha}\), all admissible wavelengths giving that factor satisfy
\[
\lambda=\frac{L}{j+\alpha},
\qquad j\in\mathbb Z,\quad j+\alpha>0.
\]

## M19b — MATHEMATICS

1. **YES.** The positivity assumptions make the relevant integer counts positive. \(k\) is a positive integer.
2. **TRUE.** For positive real \(x\),
   \[
   e^{2\pi ix}=1\iff x\in\mathbb Z_{>0}.
   \]
   Applying this to \(L/\lambda\) and \(kL/\lambda\) gives both results.

   For \(\lambda=(p/q)L\) in lowest positive terms,
   \[
   \mu^k=1\iff \frac{kq}{p}\in\mathbb Z
   \iff p\mid k.
   \]
   The least positive number of trips is therefore \(p\).

   The positive rational multiples are countable and dense, with no interval of positive length. All three printed observations are correct.

   A stronger result for a fixed finite trip table follows. Its available factors form a finite set. If the finite orders among them are \(p_1,\ldots,p_s\), every wavelength closing over finitely many trips has a reduced numerator among those orders. In particular, the admitted closing wavelengths have an upper bound
   \[
   L\max_{1\leq a\leq s}p_a
   \]
   whenever at least one finite-order factor is available.

3. **M SAYS MORE** concerning the exact mathematical set and minimal trip count.
   **M SAYS LESS** concerning which wavelengths a particular trip table actually realizes.
4. **Uncarried words:** “important” and “that I don't think we thought of before.”

**Printed DIFFERENCE — Correct.** The further distinction is that density belongs to the unrestricted set of candidate wavelengths. A fixed finite table need not realize a dense set. In fact, the finite collection of its factors prevents density in any positive-length interval.

# A. Hidden premises and domain dependencies

The following distinguishes mathematical necessities from empirical inputs and from choices confined to a particular calculation.

| Item | Dependency | Finding |
|---|---|---|
| M1′, M3c, M7b | Nonnegative integer step counts | Supplied by M1 and M7a. |
| M2c | Strictly increasing Level 1 times | Explicit in section 0. |
| M3c | Ordinary empty sum and identity matrix conventions | Mathematical conventions. No additional substantive premise. |
| M5a′, M6, M8a | Zero powers and empty products | Supplied by section 0 and M3a. |
| M6 | A single coordinate factor independent of step and place | Explicit specialization. |
| M7c, M7e, M17a′, M17b | Integer \(R\) | Required by the finite sums. Several displays specify only a numerical inequality for \(R\). |
| M7e | Complex Euclidean inner product and its norm | Implicit in unitarity and orthogonal projection. |
| M8a | Nonempty point set and the weighted zero-step sum | Earlier definitions supply both. M3a alone is an abbreviated reference. |
| M9.0 | Real increment and simultaneous diagonalization | The first is implicit in the continuous-time description. The second is a mathematical theorem with satisfied hypotheses. |
| M9a–M9c | Same \(V\) at every step, symmetry and unitarity | Explicit in section 2. These do not follow from forward movement alone. |
| M10b | Successive substitution of the recurrence | Immediate from M10a and the Level 1 structure. |
| M10c | The real coordinate of each place determines the sign | Required for interpreting its interval test as M4 turns. |
| M10c numerical example | Equal step sizes, phase expression, grid and endpoints | Explicit calculation inputs. The underlying source expression is supplied later in M14. |
| M10d | Successive time layers, five steps from layer zero and the order of the row | Supplied by the experiment's setting and the counting statement. |
| M11c | \(N\) and \(j\) integral, admissible grid endpoints, nonempty \(X\) for identification | The last follows when the constructed points satisfy section 0. |
| M11c | Same invertible \(V\), backward inverse, both factors \(1/2\), no nonzero time-rest entries, place-independent turn factor | All are explicit choices of this construction. |
| M12a | Uniqueness for a finite-dimensional constant-matrix differential equation | Applicable mathematical theorem. |
| M12b | Real invertible \(H\) | Explicit and genuinely required for the unrestricted recovery claim. |
| M12c | Two-sided indexing and signed integer multiples of \(\pi\) | Required by the recurrence and the sine-zero condition. |
| M13b | Continuous recovery hypotheses of M12b | Inherited through M13a. |
| M13c | Existing distinct neighbours and the stipulated expression for \(j\) | The expression is expressly introduced as a definition. |
| M14 | Source action expression, straight segment length, common longitudinal step and common wavelength | The algebraic inequality needs only its defined lengths. The experimental interpretation needs the separately attributed expression. |
| M15a | Positive integrand of the specified form | Explicit integral. Its origin from the finite path construction is absent. |
| M15b | Specified oscillatory integrand and the oscillatory gamma identity | The identity is mathematical. The origin of the integrand from measured steps is absent. |
| M16a–M16c | Meaning of the return step | Three separate explicit choices. S16 does not determine one. |
| M16c | A single isolated trip begins without prior direction history | Required for exactly one turn. Repeated trips need the joins counted. |
| M17a′, M17b | Unitary trip table | Supplied by section 4. |
| M18 | Tensor-product factorization | Explicit additional hypothesis. |
| M19b | The exponential wavelength relation | Supplied by M19a. No further relation between wavelength and the earlier step entries is established. |

**No additional substantive premise is required for the 34 mathematical identities once their stated settings and earlier definitions are applied.** The missing premises arise principally when conclusions are extended from the identities to the wider prose claims.

# B. Generality and approximations

## B1. Results that are genuinely general

- **M1′, M3c, M3e, M5a′, M6 and M8a** cover arbitrary finite point sets and their permitted step counts. M6 specializes to one coordinate while explicitly identifying the extension.
- **M7b and M7c** cover every permitted repetition count. M7c's extensions collectively cover every complex \(z\).
- **M7e** covers arbitrary finite-dimensional unitary trip tables, including the zero-dimensional case.
- **M10d** contains the general asymmetric-start count. The numbers 17, 5 and 8 are inputs to one application.
- **M11c** holds for every nonnegative step count with its specified time-step construction. The stronger determination result above covers all \(N\).
- **M14** holds for every real transverse displacement and positive longitudinal displacement.
- **M15a** identifies exactly the real dimensions for convergence and produces \(d=3\) from the inverse-distance exponent.
- **M15b** produces \(d=3\) as the only integer dimension giving ordinary improper convergence.
- **M18** classifies the entire stable subspace for every finite product construction of the specified form.
- **M19b** establishes the complete candidate wavelength set independently of any particular choice of a finite table.

## B2. Special cases whose associated prose reads more generally

| Item | Exact restriction |
|---|---|
| M2b | Both signs exist somewhere for each coordinate. |
| M3f | One specified experimental arrangement. |
| M5a | A single constant factor per coordinate. |
| M6 | The impossibility conclusion uses the nonzero two-step obstruction. |
| M7b | Repeated products without separate turn factors. |
| M7e | Averages of powers of one unitary table. |
| M8a | Numerical coordinate values require the section 0 existence condition. |
| M9a | Equal-sign combination of mutually inverse powers. |
| M9c | Temporal reflection about step zero with the stated fixed-table families. |
| M10c | Two steps in a real row for the explicit interval comparison. |
| M11c | Unit time increments and mutually inverse spatial factors with equal prefactors. |
| M12b | Real invertible \(H\) and the specified second-order equation. |
| M12c | The discrete recovery requires invertible \(S\). |
| M13b | Nonzero amplitude and complete required spatial derivative data. |
| M13c | The chosen neighbouring-place expression and its coefficient restriction. |
| M14 | Common longitudinal spacing and wavelength for the path comparison. |
| M15a–M15b | Two particular continuum integrands. |
| M16a–M16c | Three particular meanings of return. |
| M17a′–M17b | Fixed-vector stability and averages for a unitary trip. |
| M18 | The product structure and matching eigenvalues. |
| M19b | Candidate wavelengths permitted by phase closure, independently of availability in a particular table. |

## B3. Approximation audit

**M10c.** The exponential sum is exact for its assigned entries. Both six-decimal values are correctly rounded for display. The attribution as a calculation is correct. No substitution of rounded intermediate values is required.

**M14.** The inequality, constants and numerical bounds are exact. The quadratic expression differs from the excess-length expression for every nonzero transverse displacement. Its deviation has the exact positive remainder computed above.

**M3f and M10e.** Reported empirical percentages and agreement statements cannot be promoted to exact mathematical equalities. The supplied text does not contain the underlying readings required to recompute those statistics.

**M15a and M15b.** Both are exact integral evaluations. Neither is established as a limit of the earlier finite path sums.

**M7c, M7e and M17a′.** Limit statements are exact. Finite residuals can remain nonzero. Replacing a finite normalized sum by its infinite-trip limit would require the displayed bounds or an exact cancellation condition.

## B4. Stronger results established in this check

1. The exact error norm and finite vanishing criterion in M7e.
2. The precise fixed-\(n\) preservation condition in M9a.
3. Complete complex turn-factor determination for all \(N\) in M11c, including uniqueness from \(N=6\) onward.
4. Necessity of invertibility for unrestricted continuous recovery in M12b.
5. Sufficiency of \(V^{-1}=\overline V\) for the algebra used by M12c.
6. Antisymmetry of the pairwise quantities in M13c.
7. The exact remainder and optimal universal coefficient in M14.
8. The joined-trip factor in M16c.
9. Exact cancellation at multiples of the least order in M17b.
10. The dimension of the stable product subspace in M18.
11. The additional wavelength restriction imposed by a fixed finite trip table in M19b.

# C. Consistency

## C1. Conflicts and scope mismatches

### M2b against M2c

M2b requires a negative time step with nonzero entry. M2c proves that Level 1 has none.

This is an explicit incompatibility if both are imposed on the same table. The document recognizes the distinction between the tested setting and the extended premise.

### M3f against unrestricted M1 paths

The equal-size statement attributed to the tested expression concerns paths indexed by successive time layers. Under M1 there are also many paths having zero product.

Applying the equal-size statement to every M1 path would force every product in that comparison to vanish whenever even one forbidden time step occurs. The distinction is essential.

### M5b against the unrestricted determination claim in S5

M5b supports absence of an independently established factor in the printed experimental account. A universal impossibility of determining the factor would conflict with M6 and M11c.

In particular, the M11c two-step complex wave determines \(\tau\), and the stronger result establishes unrestricted uniqueness within that construction for every \(N\geq6\).

### M7b against repeated turn-weighted trips

M7b is correct for \(\phi_U\). Extending its power formula directly to \(\phi_{U,\tau}\) would generally conflict with M4, M5a and M16c because of the joins.

### M7d against M9b

These are distinct definitions of standing. There is no contradiction between their formulas. An inference from either to the other without a link would be invalid.

For the particular forward family, M9c supplies the link through \(C=V^2\).

### M8a against numerical identification of events

One point of \(\Omega\) need not be uniquely identified by its numerical coordinate values. There is no contradiction when the event is the point itself. An additional uniqueness interpretation would exceed section 0.

### M9a against unrestricted equal-size reasoning in S9

Equal size alone allows opposite signs. The resulting imaginary expression in M9a establishes the difference directly.

### M9c against S9

The sentence's universal exclusion is contradicted by the entire subspace fixed by \(V^2\).

### M11c against an empty reading of section 2

Section 2 introduces \(X\) as finite, while section 0 requires a nonempty point set for a path construction.

If the section 2 wording were read independently to permit \(X=\varnothing\) in M11c, its two-step identification claim would be false. Every matrix on the empty set is the same empty matrix, including \(\tau I/2\) for all \(\tau\).

The counterexample class consists of empty spatial sets and distinct turn factors. The smallest instance has \(N=2,\tau=0,\tau'=1\).

The section 0 condition excludes this case from M11c's path setting. This is therefore a domain issue rather than a false result in the combined setting.

### M12a against S12 and S13

Reality of \(\phi\) does not imply reflection symmetry. The printed sine example proves the distinction. The same distinction applies to the standing description in S13.

### M16c against the setting of section 4

The table \(\tau4^{-n}I\) generally fails to be unitary. Section 4 introduces a unitary trip-table setting, while M16c calculates products outside that class.

The algebra in M16c remains valid. Applying M7e or M17a′ indiscriminately to those products would exceed their hypotheses.

**Smallest instance.** One place, \(n=1,\tau=1,V=1\). The trip product is \(1/4\), whose squared size is \(1/16\).

### M17a against a multiple-trip reading of stability

A vector with \(C^k\psi=\psi\) and \(C\psi\ne\psi\) fails M17a's one-trip requirement. M18 and M19b do not change that condition. They establish separate statements about matching and closure.

## C2. Items whose labels require qualification

| Item | Label issue |
|---|---|
| M3f | OBSERVED combines instrument readings, reconstructed step entries, calculated products, attributed postulates and reported statistical summaries. These have different origins. |
| M5b | NOT FIXED also contains a mathematical equivalence at \(\tau=1\) and an attributed experimental conclusion. |
| M9.0 | MATHEMATICS includes the interpretation of an exponential representation as a continuous-time step. The representation is proved. Its use as the time evolution is an additional interpretation. |
| M10e | OBSERVED contains a derived combinatorial count alongside the reported comparison. |
| M13c | MATHEMATICS contains an expressly identified definition of \(j\). The subsequent calculations are proved from that definition. |
| M14 | MATHEMATICS contains the attributed experimental action expression. The geometric bound follows exactly from the supplied expression and lengths. |
| M15a–M15b | MATHEMATICS correctly labels the integral evaluations. The associated prose goes beyond the established origin of the integrands. |
| M16c | MATHEMATICS correctly labels the product calculation, with the unitary-setting mismatch recorded above. |
| M19a | DEFINITION assigns a phase relation. Its converse is generally many-to-one, so a unique wavelength cannot be inferred from a trip factor alone. |

The movement of the counting assertion to M1′, the unit-factor assertion to M5a′ and the projection assertions to M17a′ successfully separates those mathematical results from their preceding definitions.

## C3. Remaining uncarried conclusions

The following are the principal claims for which the document supplies no general derivation.

1. Both directions being available from every point, or in independently chosen coordinate combinations.
2. A general experimental determination of the extra turn factors.
3. Necessity or minimality of a particular direction-history representation.
4. Identification of individually closing paths with the surviving part of a summed trip table.
5. Selection of a specific number of coordinates.
6. Exclusion of every forward-only standing family.
7. Identification of a real wave with a temporally even wave for arbitrary initial data.
8. Identification of the neighbouring-place expression with momentum.
9. Derivation of either continuum integrand from the earlier finite path sum.
10. Necessity that the entire original wave be stable.
11. A general nontrivial product decomposition into carrier and signal.
12. Realization of the entire dense candidate wavelength set by any specified finite trip table.

**53 items checked — 34 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP, 19 carrying other labels.**

Source-term marks written: 0