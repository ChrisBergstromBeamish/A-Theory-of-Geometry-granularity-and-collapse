# Mathematical check of version 0.5

I checked all 49 items, including the 30 labelled MATHEMATICS. I used only the supplied document and independent arithmetic. I did not consult the earlier checks, the experimental paper, the Lean file or any other file.

**The principal finding is in M11c.** Its path-sum identity is correct. Its description of the backward step as undoing the forward step is false for the step table actually printed. There is also a remaining inconsistency between M5's DIFFERENCE and M11c's corrected conclusion.

I count a false mathematical assertion within an item against that item, even when its principal equation is correct. For items carrying other labels, I check their mathematical content without counting them as proved items.

All decimal expansions below are either exact terminating decimals or explicitly identified as display prefixes. No displayed rounded result was used as an input to another calculation.

# 1. The five lines

## M1 — DEFINITION

1. **WELL FORMED?** The path, its endpoints and its steps are defined for every nonnegative integer \(n\), including \(n=0\). There is one qualification. Section 0 allows an arbitrary finite set \(\iota\), so the assertion that \(k\) is not an element of \(\iota\) is not literally guaranteed. A coordinate label can itself be the integer \(k\).

2. **TRUE?** Not a MATHEMATICS item. The cardinality claim is correct. There are \(n+1\) independently selectable points, giving \(|\Omega|^{n+1}\) maps.

3. **M SAYS MORE.** It specifies endpoints, permits repetitions, includes zero-step paths and gives the cardinality.

4. **Uncarried words.** None concerning the ordering of the chain.

## M2a — DEFINITIONS

1. **WELL FORMED?** YES. Zero signed steps satisfy neither strict inequality. The two table properties are both defined when every entry of \(U\) is zero. In that case forward-only holds vacuously and both-ways fails.

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS LESS.** It defines the two directions and two properties of a table. It does not assert that the table has either property.

4. **Uncarried words.** “May go either way in every coordinate, t included.” M2b supplies this as a premise.

## M2b — MODEL PREMISE

1. **WELL FORMED?** YES, with the named coordinate \(t\) present, as required by section 0. The premise need not be satisfiable for every setting. For example, it cannot hold in a coordinate whose signed steps are all zero.

2. **TRUE?** Not a MATHEMATICS item. This is explicitly an additional premise. It requires at least two points with a nonzero signed difference in each named coordinate and suitable nonzero table entries.

3. **AGREES**, on the interpretation that each coordinate separately admits both directions somewhere in the table.

   It does not require both directions from every point, every combination of directions, or a nonzero path that actually turns.

4. **Uncarried words.** Any interpretation of “either way in every coordinate” requiring those stronger simultaneous or local possibilities.

## M2c — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** A nonzero Level 1 table entry requires \(k'=k+1\). Therefore
   \[
   \delta_t=t_{k+1}-t_k>0.
   \]
   No negative-\(t\) entry can occur. The argument also covers \(M=0\) and identically zero tables.

   The proof establishes that the \(t\) requirement of M2b goes beyond Level 1. It does not establish that every place coordinate of every Level 1 table already satisfies M2b.

3. **M SAYS SOMETHING ELSE.** It establishes the incompatibility of the tested setting with the time-direction part of S2.

4. **Uncarried words.** The general availability of both directions in every coordinate. That is M2b's premise.

## M3a — DEFINITION

1. **WELL FORMED?** YES. The empty product is specified.

2. **TRUE?** Not a MATHEMATICS item. The zero-step assignment is consistent with the product convention.

3. **AGREES** concerning multiplication of successive step contributions.

4. **Uncarried words.** “As in the tested formula” requires the separate identification in M3f.

## M3b — DEFINITION

1. **WELL FORMED?** YES. Section 0 explicitly preserves path multiplicity, including equal summands. For \(n=0\) and \(a\ne b\), the sum is empty and equals zero.

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS MORE.** It introduces the sum over all paths at specified endpoints and step count.

4. **Uncarried words.** The experimental identification in S3.

## M3c — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** The base case gives \(G_0=I\). For the induction step, separation by the penultimate point is a disjoint and exhaustive decomposition. Consequently,
   \[
   G_{n+1}=UG_n=UU^n=U^{n+1}.
   \]
   The multiplication order is correct. Zero entries, repeated points and cancellation cause no exception.

3. **M SAYS MORE.** It proves that summing the products is matrix composition.

4. **Uncarried words.** The experimental identification.

## M3d — DEFINITION

1. **WELL FORMED?** YES. Its domain explicitly excludes \(Z_n(a)=0\).

2. **TRUE?** Not a MATHEMATICS item. On its domain,
   \[
   P_n(b\mid a)\ge0,\qquad \sum_bP_n(b\mid a)=1.
   \]
   The denominator can vanish even when some individual paths have nonzero products, because the endpoint sums may cancel.

3. **M SAYS MORE.** S3 does not contain the squared modulus or its normalization.

4. **Uncarried words.** The identification with the tested formula requires M3f.

## M3e — MATHEMATICS

1. **WELL FORMED?** YES, with the usual meaning of real phase angles. The empty family and \(A=0\) are covered.

2. **TRUE.** Expansion gives
   \[
   \left|\sum_jz_j\right|^2
   =\sum_{j,l}z_j\overline{z_l}.
   \]
   The diagonal terms give the squared sizes. Each unordered pair contributes
   \[
   z_j\overline{z_l}+z_l\overline{z_j}
   =2\operatorname{Re}(z_j\overline{z_l}).
   \]
   Substitution of the common-size representation gives the printed cosine formula exactly.

   The first identity requires no equal-size hypothesis.

3. **M SAYS MORE.** It gives the complete algebra of the squared sum, including interference between pairs.

4. **Uncarried words.** The experimental identification.

## M3f — OBSERVED

1. **WELL FORMED?** The reported formula and the numerical grid are intelligible. The message does not supply the readings, pointer reconstruction, definitions of the fidelity and error statistics, or the underlying source text. Independent verification of those reports is unavailable within this check.

2. **TRUE?** Not a MATHEMATICS item. The requested arithmetic is correct.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | \(17^4\) | 83,521 | 83,521 |
   | \(17^5\) | 1,419,857 | 1,419,857 |

   The five-step paths with both endpoints specified have four independently selectable intermediate places. With only the start specified there are five independently selectable places.

3. **M SAYS MORE.** The reported product formula agrees with S3. M3f also reports a squared-sum postulate, equal-size postulate, phase formula and experimental statistics.

4. **Uncarried words.** No additional mathematical clause of S3. The empirical identification rests on the source report.

   **Label qualification.** Camera readings, reconstructed complex entries, calculated products, postulates and fidelity statistics have different provenance. Only the registered readings are raw observations.

## M4 — DEFINITION

1. **WELL FORMED?** YES. When \(r=0\) or \(r=1\), the comparison index set is empty and the count is zero.

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS SOMETHING ELSE.** It compares consecutive nonzero movements in a coordinate. The sentence literally compares consecutive steps of the path.

   **DIFFERENCE — correct.** The sign pattern \(+,0,-\) gives one turn in M4 and none under the literal immediate-predecessor reading.

   **Missed difference.** M4 gives separate counts for each coordinate. A single step can count as a turn in several coordinates. S4 does not specify whether such a step constitutes one turn or several.

4. **Uncarried words.** “The step before it” when that step has zero movement in the coordinate.

## M5a — DEFINITION

1. **WELL FORMED?** YES. The convention \(0^0=1\) covers zero factors with zero turns. A zero complex factor has no uniquely determined phase, although any phase represents it when its size is zero. Nonzero phases are determined modulo \(2\pi\).

2. **TRUE?** Not a MATHEMATICS item. The specialization \(\tau_i=1\) for every coordinate gives the original product exactly.

3. **M SAYS MORE** concerning how factors combine. It assigns a fixed factor to each coordinate, repeats that factor for every turn in that coordinate, and multiplies the factors of simultaneous turns.

4. **Uncarried words.** “That is the number you say we can fix from the Schrödinger wave.”

## M5b — NOT FIXED

1. **WELL FORMED?** The parameters are defined. “Nothing on file” is a statement about evidence outside the mathematical definitions and cannot be independently checked from the supplied document.

2. **TRUE?** Not a MATHEMATICS item. M3f has no separately displayed turn parameter. M11c establishes specific identifiability and non-identifiability results for its particular construction.

3. **M SAYS SOMETHING ELSE.** S5 asserts recoverability. M5b reports a lack of determination.

   **DIFFERENCE — partly incorrect.**

   - Correct that agreement at \(\tau_i=1\) does not establish its uniqueness.
   - Correct that the nonzero spatial dependence in M11c does not by itself determine \(\tau_t\), when an overall complex scalar is disregarded.
   - Incorrect as a general statement that “the wave's share over the steps of t does” fix \(\tau_t\). M11c explicitly supplies a counterexample at \(N=3\).
   - The opening statement that no mathematics in the file carries recoverability “for any coordinate” is too broad. M11c carries conditional recovery of \(\tau_t\) from one complex return amplitude at \(N=2\).
   - The line does not distinguish complex amplitudes, their sizes, normalized distributions and spatial shapes. Their information content differs.

4. **Uncarried words.** The unrestricted claim that a turn factor can be fixed from the Schrödinger wave. Also unproved is an attribution of a distinct turn contribution to the measured \(K\) entries merely from their containing no explicit \(\tau_i\).

## M6 — MATHEMATICS

1. **WELL FORMED?** YES. The update is defined for every combination of previous direction and signed movement. The initial state \(\varnothing\) covers paths with no movement yet.

2. **TRUE.** For every underlying path, the initial direction and update determine exactly one direction history satisfying the indicators. All other lifted histories contribute zero.

   A nonzero change of sign after a previous nonzero movement contributes exactly one factor \(\tau\). Zero movement preserves the stored direction. Thus the lifted product is
   \[
   \phi_U[\gamma]\tau^{\operatorname{turns}_i(\gamma)}.
   \]
   M3c and summation over the final direction give the stated identity, including \(n=0\) and \(\tau=0\).

   The proof establishes sufficiency of this enlarged state. Necessity of carrying direction does not follow. For example, at \(\tau=1\), M3c already gives the sum on \(\Omega\).

3. **M SAYS SOMETHING ELSE.** S6 asserts necessity and names two parts. M6 constructs a sufficient representation with three parts.

   **DIFFERENCE — correct but incomplete.** The product-state extension is valid for any finite number of coordinates. The line misses the absence of a necessity or minimality proof. It also misses that \(+\) and \(-\) record the last nonzero movement, which can differ from the current movement.

4. **Uncarried words.** “Has to carry its direction” as an unconditional necessity. A decomposition into exactly two parts.

## M7a — DEFINITIONS

1. **WELL FORMED?** There is a zero-repetition gap. The displayed formula for \(\lambda^r\) covers positive integer \(r\), with consistent overlap at block boundaries because \(\lambda(0)=\lambda(m)\). At \(r=0\), there is no permissible \(q\), so it assigns no value to the required point \(\lambda^0(0)\). M7c nevertheless begins its powers at zero.

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS LESS.** It specifies closed paths and exact multiplicative closure without establishing any cancellation or selection.

4. **Uncarried words.** “What the sum leaves,” “cancel over the cycles,” “only standing waves survive,” and the article attribution.

## M7b — MATHEMATICS

1. **WELL FORMED?** YES for positive integer repetitions. It inherits M7a's missing zero-repetition path if \(r=0\) is included.

2. **TRUE.** On the defined repetitions, partitioning the \(rm\) factors into \(r\) blocks gives \(z^r\). The numerical identity at zero repetitions would be \(1=z^0\) by the empty-product convention, though M7a has not specified the corresponding path.

   No assumption \(|z|=1\) is needed.

3. **M SAYS LESS.** It establishes multiplication under repetition.

4. **Uncarried words.** The cancellation, survival and article claims.

## M7c — MATHEMATICS

1. **WELL FORMED?** YES, with \(R\) a positive integer as required by the finite sum.

2. **TRUE.** For \(z\ne1\),
   \[
   (1-z)S_R(z)=1-z^R.
   \]
   Unit modulus gives \(|1-z^R|\le2\), proving both bounds. For \(z=1\) there are exactly \(R\) unit terms.

   The stronger exact magnitude formula, for \(z=e^{i\theta}\ne1\), is
   \[
   |S_R(z)|=\frac{|\sin(R\theta/2)|}{|\sin(\theta/2)|}.
   \]
   Exact cancellation occurs precisely when \(z^R=1\) and \(z\ne1\).

3. **M SAYS LESS.** It establishes a bounded unnormalized sum and a vanishing normalized sum for a unit-modulus nonclosing factor. It does not establish exact cancellation at every finite \(R\).

4. **Uncarried words.** Unqualified cancellation of all nonclosing paths and the standing-wave conclusion for general tables.

## M7d — DEFINITION

1. **WELL FORMED?** YES. A vector belongs to the complex vector space indexed by the finite set of \(C\).

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS LESS.** It defines one meaning of standing.

4. **Uncarried words.** The claim that summation selects precisely these vectors, and the article attribution.

## M7e — MATHEMATICS

1. **WELL FORMED?** There is a domain omission for an empty indexing set. A zero-dimensional space has no unit vectors, so the printed maximum defining the norm has an empty domain. It also has no eigenvalues. The two stated spectral cases do not explicitly cover that possibility. For a nonempty finite indexing set everything is defined.

2. **TRUE.** For the stated spectral cases, unitarity gives mutually orthogonal eigenspaces. The proof's coefficient bound implies the operator bound because
   \[
   \|E_R\psi\|^2
   =\sum_{\mu\ne1}
   \left|\frac{S_R(\mu)}R\right|^2\|P_\mu\psi\|^2
   \le\frac{4}{R^2g^2}\|\psi\|^2.
   \]
   In fact, whenever there are nonunit eigenvalues in the sense \(\mu\ne1\), the exact norm is
   \[
   \|E_R\|=\max_{\mu\ne1}\frac{|1-\mu^R|}{R|1-\mu|}.
   \]
   If the only eigenvalue is \(1\), unitarity gives \(C=I\) and \(E_R=0\).

   In zero dimensions the operator identity still holds, with both sides the unique zero-dimensional operator. The printed norm definition remains incomplete there.

3. **M SAYS LESS.** It establishes convergence of normalized trip averages for a unitary trip table.

   **DIFFERENCE — substantially correct, with five omissions or qualifications.**

   - The expression \(2/(R|1-z|)\) is an upper bound. It is not, in general, the actual rate with an asymptotic equality.
   - Dividing by \(R\) compares with the in-step sum. No division by the actual total of all path contributions has been defined.
   - M7c requires \(|z|=1\). M7a gives no such guarantee.
   - M7e selects the fixed subspace of a trip operator. No derivation identifies this projection with selection of individual closed paths satisfying \(\phi_U[\lambda]=1\).
   - Unitarity is a sufficient hypothesis of M7e. The limiting projection conclusion can also hold for other operators. For example, the scalar table \(C=0\) has averages \(1/R\) and fixed projection zero.

   The printed finite-cancellation condition, the join-turn qualification and the identification of the limiting fixed subspace are correct.

4. **Uncarried words.** The unrestricted path-selection claim, exact finite cancellation in general, and “steps 4 and 5 of your own article 1.0.”

## M8 — DEFINITION

1. **WELL FORMED?** YES. The origin \(o\), table and turn factors supply all arguments of \(G_n^\tau\).

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS MORE** in generality. It makes the collapse an element of any eligible \(\Omega\) and defines the resulting wave.

4. **Uncarried words.** A particular total of 16 coordinates, and the availability of numerical coordinate values in every direction.

## M8a — MATHEMATICS

1. **WELL FORMED?** YES, subject to section 0's distinction between coordinates admitting numerical values and those that do not.

2. **TRUE.** At zero steps every coordinate has zero turns. M3a and M5a give product \(1\). M3b has one such path when \(b=o\) and none otherwise. Thus
   \[
   \psi_0^o(b)=\mathbf1_{\{b=o\}}.
   \]
   The printed reference to M3a is abbreviated. The remaining steps are direct applications of the definitions.

   A further distinction concerns numerical coordinates. If \(c_i\) represents \(\delta_i\), so does \(c_i+c\) for every real constant \(c\). A point has one value under a specified realization. The difference table alone does not fix an absolute origin.

3. **M SAYS MORE** concerning arbitrary coordinate count and the step-zero wave. It establishes the one-point property independently of any dimension count.

4. **Uncarried words.** An independently established count of 16 dimensions. The assertion of a numerical value for every coordinate would also exceed section 0.

# 2. What the mathematics says

## M9.0 — MATHEMATICS

1. **WELL FORMED?** YES. The matrix assumptions, transpose, conjugation and entrywise real and imaginary parts are specified.

2. **TRUE.** Unitarity and symmetry imply
   \[
   V^{-1}=V^\dagger=\overline V.
   \]
   Multiplication gives
   \[
   (C+iS)(C-iS)=C^2+S^2+i(SC-CS)=I.
   \]
   The two real identities follow.

   The exponential example is also correct. For real symmetric \(H\) and real \(\varepsilon\), transposition preserves the exponential and conjugate transposition gives its inverse.

3. **M SAYS LESS.** It supplies the matrix identities used in S9 without establishing the whole sentence.

4. **Uncarried words.** Standing, the exclusion of option A and the assertion that equal size alone suffices.

## M9a — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** The conjugation identity is correct for every \(n\ge0\). For the exponential specialization,
   \[
   \tfrac12(e^{-iHn\varepsilon/\hbar}+e^{iHn\varepsilon/\hbar})
   =\cos(Hn\varepsilon/\hbar).
   \]
   The opposite-sign expression is \(i\operatorname{Im}(V^n)\).

   Both directions of the additional norm-preservation equivalence are valid. In the necessity direction,
   \[
   S^2=0\ \Longrightarrow\ \|Sx\|^2=x^\mathsf TS^2x=0
   \]
   for real \(x\), using symmetry. Thus \(S=0\).

   In the converse direction, unitary diagonalization gives \(V^2=I\) from the specified spectrum. M9.0 then gives \(V=\overline V\).

   The printed instance \(V=iI\) gives exactly \(\operatorname{Re}V=0\).

3. **M SAYS SOMETHING ELSE.** The cosine follows from a particular same-sign, equal-coefficient sum of powers. Equal size alone is insufficient. The exponential is an additional specialization of the matrix setting.

4. **Uncarried words.** Equal size alone, the automatic identification of reality with standing, and “option A can never.”

## M9b — DEFINITION

1. **WELL FORMED?** YES. The family includes positive, zero and negative indices.

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS LESS.** It specifies time-reflection symmetry about one chosen origin.

4. **Uncarried words.** The claimed implications of forward-only or two-way evolution.

## M9c — MATHEMATICS

1. **WELL FORMED?** YES. Unitarity supplies all negative powers.

2. **TRUE.** For the forward family,
   \[
   V^n\psi_0=V^{-n}\psi_0
   \iff V^{2n}\psi_0=\psi_0.
   \]
   Requiring this for every integer \(n\) is equivalent to its \(n=1\) condition because that condition also gives invariance under \(V^{-2}\).

   Interchanging \(n\) and \(-n\) preserves the two-way family. Its reality for real initial data follows from M9a.

3. **M SAYS SOMETHING ELSE.** It gives an exact exception to the claimed exclusion of option A.

   **DIFFERENCE — principally correct.**

   - The exception \(V^2\psi_0=\psi_0\) is exact.
   - The two terms are generally sums over spatial paths, rather than two individual paths. They represent two monotone time-direction histories.
   - The line misses the same-sign requirement, the real-initial-vector qualification, and the failure of total squared-norm preservation in general.
   - The two definitions of standing have no unconditional implication when the trip and family are independently specified. For related choices they can imply one another. In particular, for the forward family and \(C=V^2\), M7d and M9b are exactly equivalent.

4. **Uncarried words.** “Can never,” equal size as a sufficient condition by itself, and reality of every output wave without a real-input condition.

## M10a — DEFINITION

1. **WELL FORMED?** YES for the Level 1 family. Section 2's \(K_k=V\) is a specialization of this definition.

2. **TRUE?** Not a MATHEMATICS item.

3. **AGREES** with the finite recurrence part of S10.

   The sum ranges over every place. Individual coefficients can be zero, so every place need not have a nonzero influence.

4. **Uncarried words.** The all-path identity, the role and count of turns, and the experimental agreement.

## M10b — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** The only potentially contributing Level 1 paths advance one time layer per step. Consequently,
   \[
   G_M((b,M),(a,0))=(K_MK_{M-1}\cdots K_1)(b,a).
   \]
   Multiplication by the initial vector gives the printed expression. For \(M=0\) the product is the identity.

   This result holds for arbitrary complex \(K_k\). Neither symmetry nor unitarity is required.

3. **AGREES** with the full finite path-sum claim.

4. **Uncarried words.** The general necessity of retaining turns and the experimental statements.

## M10c — MATHEMATICS

1. **WELL FORMED?** The endpoint notation \(G_2(b,a)\) suppresses the Level 1 layer indices \(2,0\). The calculation requires at least two steps. The ordering in \(X\subset\mathbb R\) supplies the signed place differences.

2. **TRUE.** An intermediate point is strictly outside the closed interval between \(a,b\) exactly when
   \[
   (m-a)(b-m)<0.
   \]
   Partitioning the full sum proves the difference formula. Equality of the two kernels is exactly the vanishing of the omitted sums entry by entry.

   The mathematical statement about failure of equality in general also holds within the symmetric unitary setting. For example, the two-place exchange matrix gives a two-step return through the other place, whose contribution is omitted entirely by the no-turn sum.

   ### Independent numerical calculation

   The grid spacing is exactly
   \[
   h=\frac{97.44}{16}\,\mu\mathrm m
   =6.09\,\mu\mathrm m.
   \]
   Therefore
   \[
   \frac{h^2}{\lambda\Delta z}
   =\frac{6.09^2}{0.795\cdot15000}
   =\frac{41209}{13250000}.
   \]

   Both legs of a return through place \(k\) have equal squared displacement. I obtain precisely the printed finite sum
   \[
   G_2=1+2\sum_{k=1}^{8}
   \exp\left(\frac{2\pi i\,41209k^2}{13250000}\right).
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Phase fraction | \(41209/13250000\) | \(41209/13250000\) |
   | \(G_2^{\mathrm{no\ turn}}\) | \(1\) | \(1\) |
   | \(|G_2|\) | \(15.563771\) | \(15.563771\) |
   | \(1/|G_2|^2\) | \(0.004128\) | \(0.004128\) |

   The last two rows are rounded to six decimal places, as in the document.

   Independent display prefixes, each through 60 decimal places, are
   \[
   |G_2|=
   15.563771245134490866353006920421867228478313182373039625527917\ldots
   \]
   \[
   \frac1{|G_2|^2}=
   0.004128291183523986138995590086680623227996313347122397350330\ldots
   \]
   These digits were checked using rational upper and lower bounds for the trigonometric sums. The longer prefixes printed in the document agree.

   **The calculation is what it claims to be.** It is an evaluation of the specified formula at two steps for one endpoint. Its unit-size entry table is outside the unitary specialization of section 2, since each of its 17-entry columns has squared norm 17. The path-partition identity itself remains valid.

3. **M SAYS MORE** about the exact algebraic difference between the kernels, and less about the experimental evidence.

4. **Uncarried words.** Experimental exclusion of a no-turn alternative, if intended. No such comparison is established by this calculation.

## M10d — MATHEMATICS

1. **WELL FORMED?** YES for the specified ordered row, with the middle start, unrestricted subsequent spatial choices and the place coordinate given by the row order.

2. **TRUE.** Zero turns means the nonzero movements all have the same sign, including the possibility of no movement.

   On either side, including the centre, there are nine available places. A weakly monotone sequence of five choices from nine ordered places is counted by
   \[
   \binom{9+5-1}{5}=\binom{13}{5}=1287.
   \]
   The constant central sequence belongs to both classes.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | All paths | 1,419,857 | \(17^5=1,419,857\) |
   | One monotone direction | \(\binom{13}{5}\) | 1,287 |
   | No turns | 2,573 | \(2(1287)-1=2,573\) |
   | At least one turn | 1,417,284 | \(1,419,857-2,573=1,417,284\) |

   The general count for \(q\) ordered places, starting at rank \(p\) counted from 1, and \(n\) steps is
   \[
   q^n-\binom{q-p+n}{n}-\binom{p+n-1}{n}+1
   \]
   for paths with at least one turn.

3. **AGREES** with the numerical turning-path claim.

4. **Uncarried words.** “By observation” as the source of the count. This count follows from enumeration of the grid's possible sequences. It does not require a camera.

## M10e — OBSERVED

1. **WELL FORMED?** The path counts and comparison formula are defined. The actual readings, uncertainty model and agreement criterion are unavailable in the supplied message.

2. **TRUE?** Not a MATHEMATICS item. The arithmetic is correct.

   \[
   17^4=83,521,\qquad 17\cdot83,521=1,419,857.
   \]

3. **AGREES** with the reported comparison of the measured distribution against the full sum.

   **DIFFERENCE — substantially correct.**

   - The distinction between a full-sum comparison and a test omitting turns is correct.
   - M10c is correctly described as a calculation.
   - “Proved” is not a word in the supplied S10. Its actual wording is “By mathematics.”
   - The line misses the distinction between the combinatorially established count and the measured distribution.
   - The additional assertion of an experimental comparison with the sum of squared sizes is not independently documented by the supplied M3f account.
   - “August” is not established by the supplied bibliographic details alone.

4. **Uncarried words.** Independent experimental registration of the individual turning paths, if intended, and the month attribution.

## M11a — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** M2c establishes forward-only support in \(t\). M10b establishes the exact finite recurrence/path-sum identity. Their conjunction is valid.

3. **AGREES** with S11's first sentence, using the finite meaning of “that wave.”

4. **Uncarried words.** The identification of any additional model premise.

## M11b — MODEL PREMISE

1. **WELL FORMED?** YES, for a setting containing \(t\).

2. **TRUE?** Not a MATHEMATICS item. It is explicitly the time-direction part of M2b.

3. **AGREES** if “this part” refers to allowing both directions of time.

   M11b only asserts existence of nonzero steps in both directions. The existence of an actual time-turning path is stronger.

4. **Uncarried words.** Any claim that both-direction availability follows from the tested formula, or necessarily produces nonzero turning paths.

## M11c — MATHEMATICS

1. **WELL FORMED?** The main identity is defined for nonnegative integer \(N\), integer \(j\) with \(|j|\le N\), invertible \(V\), and steps whose endpoints remain in the stated grid. The signed time difference is supplied at the end.

   Two qualifications apply.

   - The change count has comparison indices \(1\le k<N\), so it is empty for \(N=0,1\).
   - The proof's opening assertion about every path being a sign sequence excludes zero-weight paths admitted by M1. The later parenthesis explicitly accounts for their zero contributions.

2. **FALSE as a complete item. The displayed path-sum identity is TRUE.**

   **False assertion.** The heading says “the back step undoing the forward step.” The printed forward and backward spatial blocks are
   \[
   F=\tfrac12V,\qquad B=\tfrac12V^{-1}.
   \]
   Their product is
   \[
   BF=FB=\tfrac14I.
   \]
   With the turn factor, one specified two-step reversing history contributes \(\tau I/4\).

   **Counterexample class.** Every nonempty finite \(X\) and every invertible \(V\), for a permitted forward-then-backward pair of steps, has \(BF=I/4\ne I\). In particular, this includes all the symmetric unitary matrices of section 2.

   **Smallest concrete instance.** Take \(X=\{a\}\), \(V=[1]\), \(N=2\), \(\tau=1\). A specified outward-and-return history contributes
   \[
   \tfrac12\cdot\tfrac12=\tfrac14.
   \]
   The two possible reversing histories together contribute \(1/2\). Neither calculation gives the identity return amplitude.

   The \(V\) and \(V^{-1}\) portions of the blocks do undo one another exactly. The scalar factors remain.

   **Check of the principal proof.** For every contributing sign history \(s\), the product summed over spatial choices is exactly
   \[
   \prod_{k=N}^{1}\left(\tfrac12 V^{s_k}\right)
   =2^{-N}V^{\sum_ks_k}
   =2^{-N}V^j.
   \]
   No prefix can travel farther than \(N\) from zero during \(N\) steps, so the finite boundaries omit no permitted history. The turn contribution depends only on \(s\). This proves the displayed factorization.

   At \(\tau=1\), a sign history ending at \(j\) has \((N+j)/2\) positive signs when the parity permits. The binomial formula follows.

   **Remaining generality qualification.** The sentence “The number itself does depend on \(\tau\)” is correct as a claim of possible dependence. It is false if applied to each \(N,j\). At \(j=\pm N\), \(T_N=1\) for \(N>0\). Inaccessible parity gives the constant zero. At \(N=0,j=0\), the value is constantly one.

   ### Independent numerical check

   For \(N=2\), the two time-reversing sign histories give
   \[
   T_2(0;\tau)=2\tau,\qquad
   G_2^\tau((b,0),(a,0))=\frac{\tau}{2}I(b,a).
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Return at \(\tau=1\) | \(1/2\) | \(1/2\) |
   | Return at \(\tau=-1\) | \(-1/2\) | \(-1/2\) |
   | Both return sizes | \(1/2\) | \(1/2\) |

   I also checked the corrected \(N=3\) example with the two specified turn factors. The sign histories at \(j=1\) are \(++-\), \(+-+\), and \(-++\), contributing \(\tau,\tau^2,\tau\).

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | \(T_3(1;\tau)\) | \(2\tau+\tau^2\) | \(2\tau+\tau^2\) |
   | \(T_3(1;0)\) | \(0\) | \(0\) |
   | \(T_3(1;-2)\) | \(0\) | \(-4+4=0\) |
   | \(T_3(-1;0),T_3(-1;-2)\) | Both \(0\) | Both \(0\) |
   | Amplitudes at \(j=\pm3\) | \(2^{-3}V^{\pm3}\) | \(V^{\pm3}/8\) |

   The full waves are identical at \(\tau=0,-2\). The corrected non-identifiability example is exact.

3. **M SAYS MORE.** S11 does not specify this enlarged grid, inverse spatial matrix, equal half-weights, simultaneous spatial and time steps, or turn-factor recovery.

   **DIFFERENCE — incomplete.**

   - “None with S11” applies to the combination of M11a and M11b under the stated reading of “this part.” M11c contains additional mathematical structure.
   - The three listed choices are present.
   - The line misses the equal \(1/2\) factors and their consequence for the actual inverse claim.
   - It misses the restriction to unit time-index increments for contributing paths.
   - The attribution of those choices to particular people cannot be verified mathematically.

4. **Uncarried words.** No further clause of S11 is established by the additional choices. In particular, a backward full step undoing a forward full step is not carried by the printed table.

## M12a — MATHEMATICS

1. **WELL FORMED?** YES. The continuous real parameter is explicitly introduced. Differentiability and the constant-matrix first-order equation imply the required second differentiability.

2. **TRUE.** Differentiation gives
   \[
   \psi''=-\frac{H^2}{\hbar^2}\psi.
   \]
   Reality of \(H\) gives the conjugate equation with the same \(H^2\). Addition proves the real second-order equation.

   The scalar instance is correct:
   \[
   i e^{-iEt/\hbar}
   =\sin(Et/\hbar)+i\cos(Et/\hbar),
   \]
   so \(\phi=2\sin(Et/\hbar)\), which is not even for \(E\ne0\).

   The added proof is valid. Both \(\overline{\psi(t)}\) and \(\psi(-t)\) solve the same constant-matrix first-order equation with reversed sign. Uniqueness gives equality exactly when their initial values agree.

   Symmetry is unnecessary for these conclusions. For the second-order addition alone, reality of \(H^2\) also suffices.

3. **M SAYS SOMETHING ELSE.** It establishes a real wave that need not be standing under M9b's reflection criterion. Conjugation equals time reflection exactly under the stated initial-data condition.

4. **Uncarried words.** Unqualified “standing wave” and “its mirror in time.”

## M12b — MATHEMATICS

1. **WELL FORMED?** YES. All inverse and derivative operations have stated hypotheses.

2. **TRUE.** The second-order equation gives
   \[
   \psi'=\frac12\left(\phi'-\frac{i}{\hbar}H\phi\right).
   \]
   Multiplication by \(i\hbar\) gives
   \[
   i\hbar\psi'=\frac12(i\hbar\phi'+H\phi)=H\psi.
   \]
   Reality of the two constituent vectors gives the required conjugate sum.

   Recovery of an original first-order solution also follows directly. Writing \(\psi=u+iv\) gives
   \[
   \phi=2u,\qquad \phi'=\frac2\hbar Hv.
   \]
   Invertibility therefore determines \(v\) uniquely.

   Symmetry is unnecessary for this continuous recovery proof. A real invertible \(H\) suffices.

3. **M SAYS LESS.** The formula is exact for real solutions of the stated second-order equation with invertible \(H\).

4. **Uncarried words.** Recovery for every real \(H\), every real function, or an unrestricted meaning of standing.

## M12c — MATHEMATICS

1. **WELL FORMED?** YES for a family defined at all integer indices. The converse explicitly requires invertible \(S\).

2. **TRUE.** M9.0 gives
   \[
   V+V^{-1}=2C,
   \]
   establishing the recurrence after taking the conjugate sum.

   In the converse, the real part calculation gives
   \[
   C\phi_n-S\chi_n=\phi_{n+1}.
   \]
   The imaginary part satisfies
   \[
   S\phi_n+C\chi_n
   =S^{-1}(\phi_n-C\phi_{n+1})
   =\chi_{n+1},
   \]
   using commutation, the quadratic identity and the recurrence. All steps are valid.

3. **M SAYS MORE.** It gives a discrete counterpart absent from S12.

   **DIFFERENCE — partly correct.**

   - The second-order equation and inverse requirements are correctly identified.
   - The statement that symmetry is needed by the continuous mathematics is too strong. Both continuous proofs work for real \(H\), with invertibility additionally required for recovery.
   - Symmetry and unitarity do enter the stated discrete matrix argument.
   - The line misses M12a's exact condition for identifying conjugation with reflection.
   - It misses the distinction between a real second-order solution and an even-in-time solution.
   - The discrete recurrence and recovery require the neighboring indices and known matrices.

4. **Uncarried words.** General equivalence between a real wave and a standing wave, unconditional identification of conjugation with time mirroring, and recovery without the necessary inverse information.

## M13a — MATHEMATICS

1. **WELL FORMED?** YES under the recovery hypotheses of M12b and M12c. The nonuniqueness assertion explicitly excludes empty \(X\).

2. **TRUE.** The real and imaginary parts follow directly by separating the two recovery expressions.

   The corrected nonuniqueness argument is valid. For \(X\ne\varnothing\), choose different real vectors \(v_1,v_2\). At a specified time the initial vectors \(u+iv_1\) and \(u+iv_2\) determine distinct solutions with identical \(\phi=2u\).

   In continuous time their derivatives of \(\phi\) differ by
   \[
   \frac2\hbar H(v_1-v_2)\ne0.
   \]
   In steps their next real waves differ by
   \[
   -2S(v_1-v_2)\ne0.
   \]
   Both inequalities use precisely the stated invertibilities.

3. **AGREES** with recovery from the wave and its change within the stated classes.

   The result concerns the entire vectors. A general matrix inverse can mix all places.

4. **Uncarried words.** “Forward half” as a unique physical decomposition, “standing” under an additional symmetry restriction, and “momentum.”

## M13b — MATHEMATICS

1. **WELL FORMED?** YES for \(\psi(x)\ne0\). The phase is an angle modulo \(2\pi\). No unique real-valued branch is specified.

2. **TRUE.** M13a gives exactly the real and imaginary components of the nonzero complex value. Their polar angle is its phase.

3. **AGREES** with the phase-recovery portion of S13, subject to the nonzero-value condition and the continuous recovery hypotheses.

4. **Uncarried words.** Momentum, the general standing-wave identification, and recovery from temporal change alone without the contemporaneous real wave.

## M13c — MATHEMATICS

1. **WELL FORMED?** YES for the specified finite row, a neighboring pair in that row, \(m\ne0\), \(h>0\), and the stated matrix hypotheses. The current definition applies only where the next place exists.

2. **TRUE.** Expanding the product gives
   \[
   \operatorname{Im}(\overline{\psi(x)}\psi(x+h))
   =\frac14\bigl(\phi(x)\chi(x+h)-\chi(x)\phi(x+h)\bigr).
   \]
   The prefactor and vanishing statement follow.

   For the general finite matrix,
   \[
   \frac{d|\psi(a)|^2}{dt}
   =\frac2\hbar\sum_bH(a,b)
     \operatorname{Im}(\overline{\psi(a)}\psi(b))
   =-\sum_bJ(a,b).
   \]
   The sign is correct. Symmetry gives \(J(a,b)=-J(b,a)\), and the diagonal term vanishes.

   The coefficient comparison is exact:
   \[
   \frac{2\kappa}{\hbar}=\frac{\hbar}{mh}
   \iff \kappa=\frac{\hbar^2}{2mh}.
   \]
   Necessity follows because the common imaginary-product factor need not vanish. For a specified neighboring pair, values \(1,i\) make it exactly one.

   The v0.5 proof supplies the previously missing derivative calculation.

3. **M SAYS SOMETHING ELSE.** It establishes identities for a specified flow expression and a matrix-derived current. It does not establish a momentum formula.

   **DIFFERENCE — correct concerning the missing momentum definition, incomplete elsewhere.**

   - The phrase “Forward half” is associated with \(\phi=\psi+\overline\psi\), which alone is not a unique decomposition.
   - Recovery additionally uses the evolution equation and invertibility.
   - The flow expression agrees with the matrix-derived neighboring current exactly at the specified coefficient.
   - General \(H\) can couple non-neighboring places.
   - The wave at the same time as well as its change enters the formulas.
   - Nothing in M13 establishes the additional time-reflection property required by M9b.

4. **Uncarried words.** “Momentum,” unconditional “forward half,” and the unrestricted standing-wave description.

# 3. Two other sentences

## M14 — MATHEMATICS

1. **WELL FORMED?** YES for real \(\Delta x\), positive \(\Delta z\), and positive wavelength. The experimental action expression is quoted within M14. Its attribution cannot be independently checked from M3f's summary, which does not itself print that Lagrangian.

2. **TRUE.** The inequality is exact for the full stated domain.

   With \(u=(\Delta x/\Delta z)^2\ge0\),
   \[
   1+\frac u2-\sqrt{1+u}
   =\frac{u^2/4}{1+u/2+\sqrt{1+u}}.
   \]
   The denominator is at least \(2\). Multiplication by \(\Delta z>0\) proves
   \[
   0\le
   \frac{\Delta x^2}{2\Delta z}-(L-\Delta z)
   \le\frac{\Delta x^4}{8\Delta z^3}.
   \]

   The constant \(1/8\) is sharp. The ratio of the middle expression to \(\Delta x^4/\Delta z^3\) tends to \(1/8\) as \(|\Delta x|/\Delta z\) tends to zero.

   ### Independent numerical calculation

   \[
   \Delta x=97.44\times10^{-6}\,\mathrm m,\qquad
   \Delta z=15\times10^{-3}\,\mathrm m.
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Largest displacement | \(97.44\,\mu\mathrm m\) | \(48.72-(-48.72)=97.44\,\mu\mathrm m\) |
   | Longitudinal step | \(15\,\mathrm{mm}\) | \(0.015\,\mathrm m\) |
   | Wavelength | \(795\,\mathrm{nm}\) | \(0.000000795\,\mathrm m\) |
   | Length-error bound | \(3.338761039\ldots\times10^{-12}\,\mathrm m\) | \(3.33876103938048\times10^{-12}\,\mathrm m\) exactly |

   The corresponding phase-error bound is exactly
   \[
   \frac{1698181681\pi}{202178955078125}
   \]
   in radians.

   For an arbitrary finite number of steps with positive longitudinal increments, the same argument gives the sum of the individual error bounds by addition.

3. **M SAYS LESS.** It relates a quadratic phase expression to the excess straight-segment length over the longitudinal advance, with a rigorous remainder bound.

   **DIFFERENCE — substantially correct, with qualifications.**

   - The literal length appearing in the comparison is \(L-\Delta z\).
   - Multiplication by \(2\pi/\lambda\) converts this excess length to phase.
   - A common longitudinal contribution is independent of the path when all compared paths have the same total longitudinal advance.
   - The printed numerical bound is for one step. A path with several steps requires accumulation of the bounds.
   - “Pure Geometry” remains an interpretation of the expression.

4. **Uncarried words.** “Pure Geometry” as a demonstrated origin of the experimental phase. Exact equality to the full path length in wavelengths without accounting for the common longitudinal term.

## M15a — MATHEMATICS

1. **WELL FORMED?** YES. The positive \(D,r\) hypotheses exclude the singular cases. The \(d\)-dimensional extension concerns integer dimensions \(d\ge3\).

2. **TRUE.** For general \(d\), put
   \[
   s=\frac{r^2}{4Dt},\qquad
   dt=-\frac{r^2}{4D}s^{-2}\,ds.
   \]
   Then
   \[
   \begin{aligned}
   I_d
   &=\int_0^\infty(4\pi Dt)^{-d/2}
       e^{-r^2/(4Dt)}\,dt\\
   &=\frac{r^{2-d}}{4D\pi^{d/2}}
     \int_0^\infty s^{d/2-2}e^{-s}\,ds\\
   &=\frac{\Gamma(d/2-1)}{4D\pi^{d/2}}r^{2-d}.
   \end{aligned}
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Three-dimensional prefactor before gamma integration | \(1/(4\pi^{3/2}Dr)\) | \(1/(4\pi^{3/2}Dr)\) |
   | Gamma integral at \(d=3\) | \(\sqrt\pi\) | \(\Gamma(1/2)=\sqrt\pi\) |
   | Three-dimensional result | \(1/(4\pi Dr)\) | \(1/(4\pi Dr)\) |
   | General-dimensional result | \(\Gamma(d/2-1)r^{2-d}/(4\pi^{d/2}D)\) | \(\Gamma(d/2-1)r^{2-d}/(4\pi^{d/2}D)\) |

   The stronger convergence statement for real \(d\) is precisely \(d>2\). The exponential controls the transformed upper endpoint, and integrability at zero requires \(d/2-2>-1\).

   Exact inverse distance occurs at \(d=3\) because \(2-d=-1\).

3. **M SAYS LESS.** It proves the distance dependence for the particular continuum integrand. It does not derive that integrand from the finite path sum.

4. **Uncarried words.** “The sum over all paths” as a consequence of section 1, and the designation “equal positive sizes” as an established origin of this integrand.

## M15b — MATHEMATICS

1. **WELL FORMED?** YES. The positive \(D,r,\hbar\) and nonzero real \(m\) ensure a nonzero oscillation parameter.

2. **TRUE.** With \(a=mr^2/(2\hbar)\) and \(s=|a|/t\), independent substitution gives
   \[
   (4\pi D)^{-3/2}|a|^{-1/2}
   \int_0^\infty s^{-1/2}e^{i\operatorname{sign}(a)s}\,ds.
   \]
   The oscillatory gamma integral is
   \[
   \sqrt\pi\,e^{i\operatorname{sign}(a)\pi/4}.
   \]
   Therefore the exact result is
   \[
   \boxed{\frac{e^{i\operatorname{sign}(m)\pi/4}
   \sqrt{2\hbar/|m|}}{8\pi D^{3/2}r}},
   \]
   agreeing with the document.

   The cited oscillatory integral is a mathematical identity. Its evaluation can also be checked from
   \[
   \int_0^\infty s^{-1/2}e^{-(\eta\mp i)s}\,ds
   =\sqrt\pi(\eta\mp i)^{-1/2},\qquad \eta>0,
   \]
   by the limit \(\eta\downarrow0\), with ordinary convergence supplied by Dirichlet's test.

   For general real \(d\), the transformed power is \(s^{d/2-2}\).

   - Near zero, convergence requires \(d>2\).
   - At infinity, Dirichlet's test gives convergence for \(d<4\).
   - For \(d\ge4\), each sufficiently late interval of length \(2\pi/3\) with \(\cos s\ge1/2\) contributes real part at least \(\pi/3\). This violates the Cauchy criterion.
   - Absolute convergence would require both \(d>2\) and \(d<2\).

   Thus the exact ordinary convergence interval is \(2<d<4\). The only integer dimension in it is three. The amended divergence proof is valid.

3. **M SAYS LESS.** It proves the exact inverse-distance result for this particular oscillatory integral.

   **DIFFERENCE — partly incorrect.**

   - Correct that both continuum integrals give exact results.
   - Correct that neither is derived from the finite path sum.
   - “M15b, not proved here” is incorrect if it refers to evaluation and convergence of M15b. Both are proved in the document.
   - If it refers to deriving M15b from the tested formula, that derivation is indeed absent.
   - The identification “With phases (the tested formula)” requires a derivation of the specific oscillatory kernel, including its duration-dependent prefactor.
   - The finite example is correct. For
     \[
     u=\frac{\sqrt5-1}{2},\qquad
     U=\begin{pmatrix}0&u\\u&0\end{pmatrix},
     \]
     the off-diagonal sum is
     \[
     \sum_{k=0}^\infty u^{2k+1}
     =\frac{u}{1-u^2}=1
     \]
     because \(u^2+u=1\). This equals inverse distance for the specified separation 1. The zero table gives zero instead.

4. **Uncarried words.** The unrestricted identification of the time integral with the sum over all paths, including the tested finite formula.

# 4. Standing and stability

## M16a — MATHEMATICS

1. **WELL FORMED?** YES for invertible \(V\) and nonnegative integer \(n\).

2. **TRUE.** Associativity and the inverse identities give
   \[
   (V^{-1})^nV^n=(V^n)^{-1}V^n=I.
   \]
   This includes \(n=0\). Every vector is fixed. Unitarity is unnecessary.

3. **AGREES** with S16 for a backward step that is precisely the inverse of the full forward step.

4. **Uncarried words.** Any unrestricted claim applying the same result to unspecified backward steps or to M11c's full half-weighted blocks.

## M16b — MATHEMATICS

1. **WELL FORMED?** YES. The spectral condition is explicitly for \(n\ge1\). The zero vector is included as the sum with all spectral components zero.

2. **TRUE.** The same table in both directions gives \(C=V^{2n}\). For the orthogonal decomposition,
   \[
   \|(V^{2n}-I)\psi\|^2
   =\sum_\mu|\mu^{2n}-1|^2\|P_\mu\psi\|^2.
   \]
   This vanishes exactly under the printed spectral condition.

   The case \(n=0\) would fix every vector independently of the spectrum.

3. **M SAYS LESS** concerning unconditional return invariance and more concerning its exact spectral criterion.

   **DIFFERENCE — correct.** Both limiting cases are correctly given. It misses the distinction between these two unweighted trip choices and the half-weighted contributions in M11c.

4. **Uncarried words.** Unconditional return of every wave when the same step table is used in both directions.

## M17a — DEFINITION

1. **WELL FORMED?** YES for the fixed-subspace projection, subject to M7e's zero-dimensional norm qualification.

2. **TRUE?** Not a MATHEMATICS item. Its additional mathematical assertions are correct:
   \[
   C\psi=\psi\iff P\psi=\psi,
   \]
   because the range of \(P\) is precisely the fixed subspace. M7e gives the asserted convergence of averages.

3. **M SAYS MORE.** It chooses exact invariance of the entire vector and separately identifies the stable part of an arbitrary vector.

4. **Uncarried words.** “Needs to be” as a mathematically derived requirement. The definition specifies what the chosen stability test means.

## M17b — MATHEMATICS

1. **WELL FORMED?** YES for unitary \(C\), a nonzero eigenvector in the first assertion, and positive integer \(R\).

2. **TRUE.** For a nonzero eigenvector,
   \[
   C\psi=\psi\iff(\mu-1)\psi=0\iff\mu=1.
   \]
   If \(R\) is a multiple of \(k\), then \(\mu^R=1\) and the nontrivial geometric sum is zero. The bound
   \[
   \left\|\sum_{r=0}^{R-1}C^r\psi\right\|
   \le\frac{2\|\psi\|}{|1-\mu|}
   \]
   follows directly.

   For arbitrary vectors, the added orthogonal-projection proof establishes
   \[
   C\psi=\psi
   \iff P_\mu\psi=0\quad\text{for every }\mu\ne1.
   \]
   The earlier proof omission is resolved.

   The norm bound itself holds for every unit-modulus \(\mu\ne1\), including factors that are not roots of unity.

3. **M SAYS MORE.** It gives exact spectral tests, finite cancellation and bounds for the stability definition.

4. **Uncarried words.** The necessity of adopting this stability condition for the object referred to by “it.”

## M18 — MATHEMATICS

1. **WELL FORMED?** YES. The nonzero eigenvector hypotheses guarantee nonempty component spaces. The tensor product acts on the vector space indexed by \(A\times B\).

2. **TRUE.** Directly from the tensor-product action,
   \[
   \begin{aligned}
   (C_A\otimes C_B)(\psi_A\otimes\psi_B)
   &=(C_A\psi_A)\otimes(C_B\psi_B)\\
   &=\mu_A\mu_B(\psi_A\otimes\psi_B).
   \end{aligned}
   \]
   The product vector is nonzero. M17b therefore gives exact stability if and only if \(\mu_A\mu_B=1\).

   Unitarity gives \(|\mu_A|=1\), so the condition is exactly \(\mu_B=\overline{\mu_A}\). This holds for every unit-modulus factor admitted by the component spectra.

   The result also gives the full stable subspace of a product table:
   \[
   \bigoplus_{\mu\nu=1}
   \ker(C_A-\mu I)\otimes\ker(C_B-\nu I).
   \]

3. **M SAYS MORE.** It establishes one-trip stability of a product of two eigenvectors with reciprocal factors. S18 concerns multiple-trip closure of a carrier.

   **DIFFERENCE — substantially correct.**

   - Multiple-trip closure alone does not imply M17a stability.
   - The example \(C=\operatorname{diag}(1,-1)\), \(\psi=(1,1)\) gives \(P\psi=(1,0)\) exactly.
   - The conjugate-factor test is necessary and sufficient for the specified eigenvector product.
   - For arbitrary stable vectors of a product table, the general result permits sums of complementary eigenspace products. A single product decomposition need not describe the whole vector.
   - A fixed finite pair of tables permits only its own eigenvalues. Arbitrary unit-modulus factors are possible when the tables themselves are allowed to vary.
   - The carrier and signal assignments have no derivation in the supplied mathematics.

4. **Uncarried words.** The identification of the carrier with a particular factor and the claim that the actual trip table has the required product structure.

## M19a — DEFINITION

1. **WELL FORMED?** The positive lengths make the exponential defined. A nonzero part is required if the multiplier is to be determined by its action on the part. The zero vector satisfies every multiplier equation.

   A multiplier also need not identify a unique wavelength, because the exponential is periodic.

2. **TRUE?** Not a MATHEMATICS item.

3. **M SAYS LESS.** It introduces a wavelength-to-factor relation without deriving the range.

4. **Uncarried words.** The wider range, its importance and whether it was previously considered.

## M19b — MATHEMATICS

1. **WELL FORMED?** YES. All lengths are positive and the relevant integer indices are positive.

2. **TRUE.** For one trip,
   \[
   e^{2\pi iL/\lambda}=1
   \iff L/\lambda\in\mathbb Z
   \iff \lambda=L/j,\quad j\ge1.
   \]
   For \(k\) trips,
   \[
   e^{2\pi ikL/\lambda}=1
   \iff kL/\lambda\in\mathbb Z
   \iff \lambda=kL/j,\quad j\ge1.
   \]
   Taking all positive integers \(k,j\) gives exactly the positive rational multiples of \(L\).

   For \(\lambda=(p/q)L\) in lowest terms, closure requires
   \[
   \frac{kq}{p}\in\mathbb Z.
   \]
   Coprimality makes this equivalent to \(p\mid k\). The least trip count is exactly \(p\).

   The resulting set is countably infinite, dense in the positive real lengths and unbounded above. The one-trip subset has upper bound \(L\).

3. **AGREES** with the opening of a wider mathematical set of wavelengths under the multiple-trip criterion.

   **DIFFERENCE — correct, with qualifications.**

   - The set and least-trip assertion are correct.
   - Membership outside the one-trip subset excludes stability of a nonzero eigen-part alone under M17a.
   - Product stability requires availability of the conjugate factor in the second spectrum and the product construction of M18.
   - A fixed trip table restricts the attainable factors.
   - The set is dense and countable. “Range” must not be interpreted as containing every real wavelength in an interval.
   - The mathematical calculation supplies no conclusion about historical novelty or importance.

4. **Uncarried words.** “This is important” and “I don't think we thought of before.”

# A. Hidden premises

The table distinguishes additional mathematical hypotheses, definitions carrying an interpretation, and source-dependent claims. The load-bearing physical or experimental identifications remain conditional wherever the supplied mathematics does not establish them.

| Item | Premise or dependency | Provenance and finding |
|---|---|---|
| M1 | Coordinate labels are distinct from numerical step indices | UNTRACED as a literal set-theoretic restriction. Section 0 does not impose disjointness. |
| M2b, M11b | Nonzero movement in both directions in every required coordinate | Explicit MODEL PREMISE. Its origin is untraced within this mathematical check. |
| M2c | Any suggestion that all other parts of M2b hold for Level 1 | UNTRACED. Arbitrary Level 1 place tables need not permit both spatial directions. |
| M3d | Squared magnitudes, followed by normalization, represent the stated odds | Explicit definition. Its physical identification is IMPORT from the reported experimental formula, with normalization separately introduced. |
| M3e, M5a | Angles in the polar expressions are real | Standard mathematical meaning of phase. |
| M3f, M10e | Accuracy of the reported readings, reconstructions and comparisons | Reported OBSERVED material and IMPORT from the cited paper. Independent source verification is outside the supplied evidence. |
| M5a | One constant factor per coordinate, independent of place, earlier history beyond the sign change, and step number | Explicit mathematical construction. Physical applicability is UNTRACED. |
| M6 | Necessity of direction memory | UNTRACED. The construction proves sufficiency. |
| M7b | Positive integral repetition, or a separately specified zero-repetition path | M7a leaves the zero-repetition path undefined. |
| M7c, M7e, M17b | Integer cycle counts | Implicit in the finite sums. |
| M7c | Unit magnitude of the repeated path factor | Explicit in M7c. It is absent from the general M7a path setting. |
| M7e | Nonempty indexing set for the maximum-based norm definition | Missing domain qualification. |
| M7e | Identification of an averaged trip operator with selection of individual acceptable paths | UNTRACED. No such identification is derived. |
| M8a | Existence of a fixed absolute coordinate realization | Section 0 supplies existence where applicable. Absolute origins remain undetermined by the differences. |
| M9.0–M9c | Unitary symmetric \(V\), inverse backward evolution, prescribed coefficient signs and sizes | Explicit setting and constructions. The exponential specialization additionally uses real symmetric \(H\) and a real step. |
| M10b–M10d | Level 1 time-layer restriction and ordinary numerical spatial ordering | Stated or supplied by the identified setting. M10c suppresses the layer notation. |
| M10c | Equal spacing, unit-size entries, the specified quadratic phase and fixed wavelength | Explicit inputs to a calculation. They are additional to the general kernel identity. |
| M11c | The inverse spatial matrix, equal half-weights, unit time-index changes, a spatial step accompanying a time step, and a place-independent factor | Explicit MODEL choices in the construction. Their physical identification is UNTRACED. |
| M11c | A half-weighted inverse block is the inverse of the half-weighted forward block | FALSE. The product is \(I/4\). |
| M12a–M13b | The continuous first-order equation, its second-order counterpart and specified discrete recurrence | Explicit mathematical hypotheses. Their identification as the governing wave equations is additional to section 0. |
| M12a | Existence and uniqueness for constant-matrix linear differential equations | Mathematical theorem. No additional physical premise. |
| M13a | Freedom to choose different initial imaginary vectors | DERIVED from the unrestricted initial-data spaces and existence of the corresponding linear solutions. |
| M13c | The neighboring flow expression and the constants \(m,h\) | IMPORT explicitly identified as a textbook expression used as a definition. Its equality to the matrix-derived current is conditional on the stated coefficient. |
| M14 | The experimental action formula, positive wavelength, Euclidean segment length and common longitudinal advance | The action attribution is IMPORT. The length comparison is DERIVED from the displayed inputs. Common advance is a condition on the compared paths. |
| M15a, M15b | The two duration-dependent continuum kernels | Explicit integrands. Their derivation from the finite path model is UNTRACED. |
| M15a, M15b | Gamma-integral identities, oscillatory gamma evaluation and convergence tests | Mathematical theorems. No additional physical premise. |
| M16a, M16b | The specified choice of backward operator | Explicit alternative hypotheses. S16 alone does not determine either. |
| M17a | Exact one-trip invariance as the meaning of stability | Explicit definition, with the attributed choice reported in the document. No derivation of its necessity. |
| M18 | Tensor-product structure of the trip table | Explicit hypothesis. Application to an actual carrier and signal is UNTRACED. |
| M19a, M19b | Exponential relation between wavelength and the one-trip multiplier | Explicit definition. Its physical applicability is UNTRACED. |

**Section 0's own mathematical equivalence checks out.** If \(\delta_i(b,a)=c_i(b)-c_i(a)\), the triangle sum telescopes to zero. Conversely, with a fixed \(o\in\Omega\), the triangle condition and antisymmetry give
\[
\delta_i(b,a)=\delta_i(b,o)-\delta_i(a,o).
\]
Thus a value representation exists. It is unique up to an additive constant.

The finite path identities themselves use no outside physical law beyond their displayed table, factor and coordinate definitions.

# B. Generality and approximations

| Item | Generality finding |
|---|---|
| M1 | General finite nonempty point set and every nonnegative step count. Literal disjointness of coordinate names and integers is absent. |
| M2a–M2c | The definitions are general. M2b is an additional restriction and can be unsatisfiable. M2c holds for every Level 1 table. |
| M3a–M3e | General for finite path sets and complex entries, including zero steps. M3d has the explicit positive-denominator restriction. |
| M3f | One reported experimental setting. Its numbers do not establish general table properties. |
| M4–M5a | Any finite coordinate count. The nonzero-movement comparison and independent multiplicative factors are specific defined choices. |
| M5b | Identification of a turn parameter depends on the available data and the construction. Neither global recoverability nor global non-recoverability follows. |
| M6 | The printed proof handles one active factor. The product-state construction extends exactly to any finite number of coordinates, with \(3^{|\iota|}\) direction states when every coordinate is included. This is a sufficient state count. |
| M7a–M7b | General positive repetition. Zero-repetition path specification is missing. |
| M7c | Unit-modulus factors. If \(|z|>1\), the normalized geometric sum need not tend to zero. For example \(z=2\) gives \((2^R-1)/R\). |
| M7e | Unitary finite trip operators, with the empty-space norm issue identified above. The result concerns averages as \(R\) grows. |
| M8–M8a | Arbitrary coordinate count. No specific dimension is produced. |
| M9.0–M9c | The reality identities use the symmetric unitary setting. The time-evenness criterion for the forward family only needs invertibility. |
| M10a–M10b | Arbitrary time-dependent complex step tables. No symmetry or unitarity is needed. |
| M10c | The partition identity is general for two steps on an ordered real row. The 17-place calculation is expressly a special calculation. It is exact in its symbolic expression. Its two six-place decimals are correctly rounded displays. |
| M10d | Correct special count for 17 places and five steps. The general combinatorial result is given in the M10d check above. |
| M10e | One reported experiment. Its agreement does not by itself establish uniqueness of the full-sum explanation. |
| M11a | General within Level 1. |
| M11c | The factorization holds for every \(N\), every permitted endpoint, every complex \(\tau\), and every invertible \(V\) in its construction. Parameter identification varies with \(N,j\). Its inverse-block description fails for every nonempty \(X\). |
| M12a–M12b | The continuous arguments extend to real matrices without symmetry. Invertibility is required for the displayed unrestricted reconstruction formula. |
| M12c | Discrete result requires the stated real-matrix identities. The converse additionally requires invertible \(S\). |
| M13a–M13b | Nonuniqueness uses a nonempty space with unrestricted initial data. Phase uses nonzero complex values. |
| M13c | The first flow expression is special to a neighboring pair on a row. The derivative identity holds for an arbitrary finite real symmetric matrix. Their equality requires the specified neighbor coefficient. |
| M14 | **Exact inequality for all real transverse displacements and all positive longitudinal increments.** No small-angle restriction is used in its proof. The quadratic expression is an approximation to the excess length, with an exact error bound. The printed numerical bound is correct. |
| M15a | General positive \(D,r\), with convergence for real \(d>2\). The inverse-distance exponent follows exactly at \(d=3\). |
| M15b | General nonzero real \(m\), positive \(D,r\), and ordinary convergence precisely for \(2<d<4\). The dimension three is produced by the convergence condition among integers. |
| M16a | General invertible table and any nonnegative step count, provided the backward table is the full inverse. |
| M16b, M17b | General finite unitary matrices. No fixed number of eigenvalues or dimensions is assumed. |
| M18 | General pair of finite unitary factor spaces under the product hypothesis. The same multiplication argument extends to any finite number of factors, with stability exactly when their eigenvalue product is 1. |
| M19a–M19b | General positive lengths. The closure set is exact under the stated wavelength relation. Actual availability is separately restricted by the table's spectrum. |

**Approximation finding.** No approximation occurs in the proved path identities, matrix identities, recovery identities or integral evaluations. M14 distinguishes an approximate geometric identification from its exact remainder inequality. M10c distinguishes its exact finite expression from rounded numerical displays. Both distinctions are mathematically sound.

The experimental percentages in M3f remain reported measurements or data-derived statistics. Their unspecified rounding and uncertainties cannot be reconstructed from this message.

# C. Consistency

## C1. Direct contradictions and incorrect general assertions

| Items | Finding |
|---|---|
| M5 DIFFERENCE and M11c | The assertion that the share over the time steps determines \(\tau_t\) in general conflicts with the \(N=3\), \(\tau=0,-2\) example. The entire complex wave is identical in that example. |
| M5 DIFFERENCE and M11c | The unrestricted assertion that no mathematics in the file carries turn-factor recovery conflicts with \(G_2^\tau((a,0),(a,0))=\tau/2\). |
| M11c heading and M11c table | The backward full step does not undo the forward full step. Their spatial block product is \(I/4\). |
| M11c and M16a | M16a correctly gives identity for a full inverse. Applying its conclusion to M11c's half-weighted pair would contradict the printed matrices. The two actual constructions have different hypotheses. |
| M15 DIFFERENCE and M15b | The words “not proved here” conflict with the supplied proof if they refer to the oscillatory integral itself. The finite-to-continuum derivation remains absent. |
| S9 and M9c | “Can never” conflicts with the exact nonempty class \(V^2\psi_0=\psi_0\). The printed DIFFERENCE correctly identifies this. |
| S12 and M12a | General identification of conjugation with time reflection conflicts with the established initial-value condition. A real wave constructed this way can be odd in time. |

## C2. Statements that are compatible only because their settings differ

- **M2b and M2c.** Both-way time support and Level 1 forward-only support cannot hold together. The document explicitly identifies the premise as an extension.
- **M7d and M9b.** Trip invariance and reflection symmetry are different properties. Their relation depends on the specified trip and family.
- **M9a and M11c.** M9a uses two monotone time histories. M11c sums all permitted time-sign histories. Their formulas need not coincide.
- **M10c and section 2.** The specified numerical unit-size table is not unitary. The general Level 1 path partition still applies to it.
- **M12a and M12b.** The continuous reconstruction works without matrix symmetry, despite the stronger formal hypotheses. This is an unnecessary restriction rather than a contradiction between the two proofs.
- **M16a and M16b.** Different backward tables give different trip operators.
- **M17a and M18.** A component can fail one-trip stability alone while a product containing it is stable. The vectors and operators being tested differ.
- **M17a and M19b.** Multiple-trip closure and one-trip stability select different sets. The printed mathematics distinguishes them correctly.

## C3. Items whose contents exceed their labels

| Item | Label finding |
|---|---|
| M1 — DEFINITION | Includes a correct counting theorem and a literal coordinate-index exclusion not guaranteed by section 0. |
| M3f — OBSERVED | Combines registrations, postulates, reconstructed quantities, calculated products and statistical comparisons. These have distinct evidential status. |
| M5a — DEFINITION | Includes the correct specialization theorem at unit factors. |
| M5b — NOT FIXED | Contains mathematical identifiability claims as well as an evidence-status report. M11c supplies conditional determination in one setting. |
| M10e — OBSERVED | Includes combinatorial path counts, which are derived quantities. |
| M11c — MATHEMATICS | Contains the false full-step inverse description alongside a correct factorization theorem. |
| M14 — MATHEMATICS | Includes an experimental source attribution and interpretation alongside an exact mathematical inequality. |
| M15a — MATHEMATICS | The integral is proved. Its designation as arising from equal positive path sizes is not derived. |
| M17a — DEFINITION | Also contains the correct projection equivalence and a convergence theorem inherited from M7e. |

## C4. Status of the five previously identified v0.5 repairs

| Item | Finding in this check |
|---|---|
| M11c | The corrected treatment of zero amplitudes and non-identifiability is valid. The separate full-step inverse description remains false. |
| M12a | The added uniqueness argument establishes the exact time-mirror condition. |
| M13a | The added distinct-initial-data argument establishes nonuniqueness from the contemporaneous real wave alone. |
| M13c | The added derivative calculation is correct, including the sign and coefficient. |
| M17b | The added orthogonal-decomposition argument establishes the arbitrary-vector stability criterion. |

The remaining definition-domain omissions have been recorded separately from proof gaps. None of the 29 true MATHEMATICS items requires an additional unproved mathematical lemma beyond its stated definitions and the mathematical theorems used in the printed arguments.

**49 items checked — 30 labelled MATHEMATICS: 29 TRUE, 1 FALSE, 0 TRUE BUT THE PROOF HAS A GAP.**