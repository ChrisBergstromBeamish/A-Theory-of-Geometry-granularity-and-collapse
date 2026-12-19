# Mathematical audit of Premise 2, version 0.3

I checked all **49 numbered items**, including the 30 labelled MATHEMATICS, using only the supplied document. I independently recomputed the requested arithmetic, enumerated the \(17^5\) place sequences, and evaluated the complex sum in M10c using high-precision interval arithmetic.

Three findings are particularly important.

- **M11c is false in its conclusions about determining \(\tau\).** Its central matrix formula is correct. Distinct turn factors can produce exactly the same complete complex wave over every time level.
- **M13c is false in its identification of the defined flow with the flow of every nearest-neighbour table of common strength.** The strength must have a particular value.
- **The DIFFERENCE lines after M18 and M19b contain false statements about stability.** The mathematical statements M17b, M18 and M19b themselves hold. The problem is the extension from individual eigenvectors to general waves, and from a sufficient construction to a necessary one.

For the truth counts, I distinguish a mathematical claim from a definition, observation or model premise. I nevertheless check mathematical assertions embedded in those other labels. I count standard mathematical identities and direct substitutions of definitions as valid proof steps. I flag missing arguments where an independent inference is required.

Section 2 says \(X\) is a finite set. I apply that literally to its abstract matrix statements. The Level 1 instance separately requires \(X\ne\varnothing\), since its \(\Omega\) must be nonempty. This distinction affects M13a.

---

# Preliminary check of section 0

The equivalence concerning coordinates that have values is correct.

If \(\delta_i(b,a)=c_i(b)-c_i(a)\), the three differences around a triangle sum to zero. Conversely, fix \(o\in\Omega\) and put \(c_i(a)=\delta_i(a,o)\). The triangle identity gives

\[
\delta_i(b,a)+\delta_i(o,b)+\delta_i(a,o)=0,
\]

hence

\[
\delta_i(b,a)=c_i(b)-c_i(a).
\]

The numerical values are determined only up to a common additive constant for each coordinate.

Other setting findings:

- \(\iota\) may be empty. Statements naming \(t\) require an instance containing \(t\), as section 0 stipulates.
- A coordinate can have identically zero signed steps.
- Section 0 imposes no relationship between the support of \(U\) and the signed steps.
- A closed direction has no mathematical definition in section 0. The assertion that it need not have values is compatible with the triangle criterion.
- Level 1 requires nonempty \(X\), nonnegative integer \(M\), and signed-step functions for its place coordinates. The last are left implicit.
- Level 2 and Level 3 specify coordinate collections without supplying their signed-step functions. They are therefore classes of instances requiring the remaining section 0 data.
- The heading “every set is finite” cannot literally include \(\mathbb R,\mathbb C,\mathbb Z\), all path lengths together, or the continuum domains subsequently introduced. The finite-index interpretation works throughout the finite calculations.

No outside physical law is needed for these conclusions.

---

# 1. The five lines

## M1 — DEFINITION

1. **WELL FORMED?** YES for the path, endpoints, steps and count. The final assertion that \(k\) is not one of the coordinates needs a distinction between mathematical roles and set membership. Section 0 permits \(\iota=\{1\}\), in which case step index \(1\) belongs to \(\iota\).
2. **TRUE?** Definition. The embedded count is correct. There are \(n+1\) independent choices from \(\Omega\), giving \(|\Omega|^{n+1}\), including \(n=0\).
3. **AGREES.** The additional count and endpoint notation are consistent with S1. No DIFFERENCE line is printed. The literal set-membership issue is missing.
4. **UNCARRIED.** None of the substantive path description. The distinction between the roles of step index and coordinate is carried, while their numerical disjointness is not.

## M2a — DEFINITIONS

1. **WELL FORMED?** YES. Zero signed steps satisfy neither strict direction predicate. A zero table is forward only vacuously and goes both ways in no coordinate.
2. **TRUE?** Definitions.
3. **M SAYS LESS.** It defines two properties of the table without asserting that either property holds. It also distinguishes allowable nonzero table entries from the unrestricted paths of M1.
4. **UNCARRIED.** “May go either way in every coordinate” and “\(t\) included” are not established by M2a alone.

## M2b — MODEL PREMISE

1. **WELL FORMED?** YES for instances containing \(t\). The general universal statement is vacuous if \(\iota=\varnothing\). Its particular assertion about \(t\) then has no instance.
2. **TRUE?** Model premise. It is satisfiable in some settings and unsatisfiable in others. Any identically zero coordinate prevents it. A singleton \(\Omega\) with a nonempty coordinate set is the smallest such setting.
3. **AGREES** under the reading that each sign occurs somewhere in the nonzero support of \(U\). The mathematics does not require both signs from every starting point, simultaneous availability of every combination of signs, or a nonzero path containing a reversal.
4. **UNCARRIED.** Any stronger reading of “a step may go either way” involving local availability, arbitrary sign combinations or actual reversals.

## M2c — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Every nonzero Level 1 entry advances from \(k\) to \(k+1\), where the time difference is strictly positive. This includes \(M=0\) and zero step tables, for which the forward-only implication is vacuous. No negative entry exists, so M2b fails for \(t\).
3. **M SAYS SOMETHING ELSE.** S2 states the two-way premise. M2c establishes its incompatibility with Level 1 in \(t\). The final clause is correct concerning \(t\), although Level 1 does not guarantee two-way motion in its place coordinates either.
4. **UNCARRIED.** Actual availability of both time directions in the tested formula.

## M3a — DEFINITION

1. **WELL FORMED?** YES, including the empty product.
2. **TRUE?** Definition.
3. **AGREES.** The product is over ordered steps, with the specified matrix-entry convention.
4. **UNCARRIED.** “As in the tested formula” requires the correspondence reported in M3f.

## M3b — DEFINITION

1. **WELL FORMED?** YES. Section 0 explicitly retains multiplicity even when path contributions coincide. For \(n=0\) and unequal endpoints the sum is empty and equals zero.
2. **TRUE?** Definition. The assertion that no path of the specified length and endpoints is omitted follows from its indexing.
3. **M SAYS MORE.** S3 concerns one path. M3b additionally defines the sum over all paths of a fixed length.
4. **UNCARRIED.** The experimental correspondence and any assertion that contributions from different lengths are summed.

## M3c — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The base case is the identity matrix. Decomposition by the penultimate point is unique, and the product factors in exactly the stated order. The induction proves the assertion for every nonnegative integer \(n\). No unitarity, symmetry, coordinate values or assumption about nonzero entries is required.
3. **M SAYS MORE.** It proves the full fixed-length sum equals matrix composition.
4. **UNCARRIED.** Experimental validation of the product convention.

## M3d — DEFINITION

1. **WELL FORMED?** YES on the stated domain \(Z_n(a)>0\). The definition correctly excludes starts for which every endpoint amplitude vanishes.
2. **TRUE?** Definition. Its normalization follows exactly:

\[
\sum_bP_n(b\mid a)=1.
\]

3. **M SAYS MORE.** S3 does not specify squared magnitudes or normalization.
4. **UNCARRIED.** The connection between this particular normalization and any measured frequency is external to the definition.

## M3e — MATHEMATICS

1. **WELL FORMED?** YES with real phase angles, as understood by the polar notation. Empty families, singleton families and \(A=0\) are covered. If the \(\theta_j\) were permitted to be complex, the second identity would fail.
2. **TRUE.** Expansion of the squared modulus gives every ordered pair once. The two off-diagonal terms associated with an unordered pair are conjugates, producing twice their common real part. With equal magnitudes their contribution is \(2A^2\cos(\theta_j-\theta_l)\).
3. **M SAYS MORE.** It establishes the complete expansion of the squared sum, including the equal-magnitude specialization.
4. **UNCARRIED.** No experimental claim follows from the expansion. Also, the expansion by itself gives no physical interpretation of the separate terms.

## M3f — OBSERVED

1. **WELL FORMED?** The reported formulas are intelligible. The document does not supply the underlying camera readings, pointer reconstruction, fidelity definitions, uncertainty calculation, complete action specification or the source itself. The percentage quantities cannot be independently reconstructed here.
2. **TRUE?** Observation label. The requested arithmetic checks exactly.

| Quantity | Document | Independent calculation |
|---|---:|---:|
| Paths to a fixed end place from a fixed start | \(17^4=83,521\) | \(83,521\) |
| Paths over all end places from a fixed start | \(17^5=1,419,857\) | \(1,419,857\) |

The first count has four freely chosen intermediate places. The second also allows the end place to vary.

The two reported postulate-I fidelities, \(94.4\%\) and \(94.9\%\), differ by exactly \(0.5\) percentage points. The document acknowledges the discrepancy. Nothing supplied resolves it.

3. **M SAYS MORE.** The reported product supports S3’s correspondence, while the postulates, measured quantities and numerical comparisons go beyond S3. The correspondence between postulate I and M3d requires the normalization distinction already mentioned in M3f.
4. **UNCARRIED.** Independent confirmation of the source, its reported agreement and its postulates. A calculated product of reconstructed steps is not itself a directly registered individual path contribution.

## M4 — DEFINITION

1. **WELL FORMED?** YES under the ordinary empty-index-set convention when there are zero or one nonzero steps in a coordinate.
2. **TRUE?** Definition.
3. **M SAYS SOMETHING ELSE.** The printed DIFFERENCE is correct concerning intervening rests. The smallest sign sequence exhibiting the distinction is \(+,0,-\). The mathematics counts one turn. The immediate-predecessor reading counts none.

   The printed line misses a second difference. M4 counts turns separately by coordinate. A single step can reverse several coordinates and contribute several coordinate turns, whereas S4 describes a step that reverses in “some coordinate.”
4. **UNCARRIED.** Immediate comparison with the preceding step in the presence of rests, and any assertion that one step reversing several coordinates constitutes exactly one turn overall.

## M5a — DEFINITION

1. **WELL FORMED?** YES. Section 0 handles zero factors raised to zero. For \(\tau_i=0\), the polar phase is nonunique, but the products are unambiguous.
2. **TRUE?** Definition. Setting every \(\tau_i=1\) recovers both the unmodified individual products and their sums.
3. **M SAYS LESS.** It supplies the factor construction without supplying any determination of the factors from a wave. It also specializes to one constant per coordinate, independent of point, step number, incoming direction and outgoing direction.

   The combined DIFFERENCE after M5b correctly identifies the first limitation but omits these additional restrictions.
4. **UNCARRIED.** “We can fix from the Schrödinger wave.” An independently varying factor for every individual turn is also uncarried.

## M5b — NOT FIXED

1. **WELL FORMED?** The factors exist by M5a. “Nothing on file” and the information available for fixing them are not mathematical objects defined here. The meaning of a wave determining a factor also depends on which wave data are supplied.
2. **TRUE?** NOT FIXED label. The absence of separate turn factors in M3f is consistent with \(\tau_i=1\). It does not establish that a physical turn contribution has been separately identified inside \(K\).

   The concluding claim about M11c is valid for the normalized dependence on place at a nonzero time slice. It fails as an unrestricted claim concerning the complete wave. See M11c.
3. **M SAYS SOMETHING ELSE.** S5 claims determinability. M5b reports absence of determination.

   **Printed DIFFERENCE — partly correct.** Its statement that agreement at \(\tau=1\) does not establish uniqueness is correct. Its assertion that the share over steps of \(t\) fixes \(\tau_t\) is false in general. It also misses the distinction between a complex amplitude and its magnitude.
4. **UNCARRIED.** Determination of any turn factor from the Schrödinger wave in general, and the claimed decomposition of a measured step table into a separately identifiable turn contribution.

## M6 — MATHEMATICS

1. **WELL FORMED?** YES. The auxiliary state space, updates, indicators, initial state and terminal sum cover zero steps, rests, zero factors and zero table entries.
2. **TRUE.** Each underlying path has exactly one auxiliary-state history obeying the update. Every inconsistent history has zero contribution. For the consistent history, the exponent of \(\tau\) counts exactly the sign reversals in M4. M3c then gives the asserted identity.

   The proof’s uniqueness statement concerns the update-consistent histories. There can be other histories in the unrestricted path set, all having zero weight.

   The stronger product-state construction for any number of coordinates follows by applying the update in each coordinate and multiplying the corresponding factors. This includes the empty product of auxiliary spaces.
3. **M SAYS SOMETHING ELSE.** The printed DIFFERENCE correctly identifies three states and the extension to several coordinates.

   It misses three distinctions.

   - The construction establishes that retaining direction suffices. It does not prove that every implementation must retain it.
   - The \(+\) and \(-\) states retain the last nonzero direction even during a rest.
   - Three available states do not imply three nonzero wave components or a minimal state-space dimension. For \(\tau=1\), M3c already supplies a construction without direction memory.
4. **UNCARRIED.** “Has to carry its direction” as a necessity claim, and an unrestricted assertion of exactly two wave parts.

## M7a — DEFINITIONS

1. **WELL FORMED?** The definition of repetition does not explicitly bind \(r\) to positive integers. If \(r=0\), its displayed formula specifies no value at the sole path index \(0\). For positive integer \(r\), adjoining blocks agree at their shared endpoints because \(\lambda(0)=\lambda(m)\).
2. **TRUE?** Definitions. The zero-repetition path is missing if repetition is intended to include zero.
3. **M SAYS LESS.** The mathematics defines closure in step by \(z=1\). It gives no cancellation theorem and no identification with a standing wave.
4. **UNCARRIED.** Cancellation, survival, validity of a standing wave and the attribution to steps 4 and 5 of the article.

## M7b — MATHEMATICS

1. **WELL FORMED?** For positive integer \(r\), YES. The zero-repetition omission in M7a remains.
2. **TRUE** for every repetition defined by M7a. The product partitions into \(r\) copies of the same \(m\)-step product. For zero repetitions, the scalar equality would also hold by the empty product once the repeated path is specified.
3. **M SAYS LESS.** It proves multiplicative repetition. The printed DIFFERENCE correctly notes the absence of turn factors. A reversal at a block boundary can contribute an additional factor.
4. **UNCARRIED.** Cancellation and selection of standing waves.

## M7c — MATHEMATICS

1. **WELL FORMED?** YES with \(R\) a positive integer, as required by the finite sum.
2. **TRUE.** For \(z\ne1\),

\[
(1-z)S_R(z)=1-z^R,
\qquad |1-z^R|\le2.
\]

All stated bounds follow. The exact zero condition is

\[
S_R(z)=0\iff z\ne1\ \text{and}\ z^R=1.
\]

The bound on the normalized sum tends to zero for each fixed \(z\ne1\).

3. **M SAYS LESS.** The printed DIFFERENCE is correct about boundedness, normalization and exact cancellation at particular \(R\).

   It misses the following.

   - Only unit-modulus factors are treated. M7a imposes no such restriction.
   - \(2/(R|1-z|)\) is an upper bound, not the exact rate or value of the normalized sum.
   - The normalization is by \(R\). No general total amplitude is defined as the denominator of a “share.”
   - The conclusion concerns repetitions of a fixed factor. It does not prove cancellation among all arbitrary nonclosing paths.

   **Instance outside the restricted hypothesis.** A one-point table \(U=(2)\) gives a closed one-step path with \(z=2\), for which \(S_R=2^R-1\).
4. **UNCARRIED.** Universal cancellation of all paths failing \(z=1\), including nonunit factors, and the assertion that only standing waves survive without specifying the averaging operation.

## M7d — DEFINITION

1. **WELL FORMED?** YES. The vector belongs to the complex vector space indexed by the matrix’s finite index set. The zero vector is included.
2. **TRUE?** Definition.
3. **M SAYS LESS.** It supplies one meaning of standing. It does not prove a selection mechanism or require nonzero standing waves.
4. **UNCARRIED.** “Valid,” the asserted cancellation, and the identification with the article’s use of standing waves.

## M7e — MATHEMATICS

1. **WELL FORMED?** YES for a nonempty finite index set. For the empty index set the stated maximum over unit vectors is undefined, since there are no unit vectors. The zero-dimensional identity itself is trivial. The gap \(g\) is correctly restricted to the case where another eigenvalue exists.
2. **TRUE.** The unitary spectral decomposition is valid. Orthogonality gives

\[
\left\|\sum_{\mu\ne1}a_\mu P_\mu\right\|
=\max_{\mu\ne1}|a_\mu|,
\]

when there are nonfixed eigenspaces. M7c supplies the bound. The identity-only spectrum gives \(C=I\) and zero error.

   The stronger exact error formula is

\[
\|E_R\|=
\max_{\mu\ne1}
\frac{|1-\mu^R|}{R|1-\mu|}.
\]

3. **M SAYS LESS.** The printed DIFFERENCE correctly identifies unitarity, the fixed subspace and the limiting mechanism.

   It misses that the result is a limit of normalized sums, that nonstanding components can remain at every finite \(R\), that the limiting projection can be zero, and that matrix eigencomponents have not been identified one-to-one with individual closed paths. Unitarity is sufficient and is the hypothesis used here. It is not necessary for every matrix averaging theorem.

   **Instance.** \(C=(1/2)\) has averages tending to zero despite being nonunitary.
4. **UNCARRIED.** Universal survival of a nonzero standing wave, individual-path cancellation in the unrestricted model, and attribution to the article.

## M8 — DEFINITION

1. **WELL FORMED?** YES, with the turn factors of M5a understood as given.
2. **TRUE?** Definition.
3. **M SAYS SOMETHING ELSE.** S8 specifies particular coordinate counts and geometric interpretations. M8 defines a collapse as an arbitrary point of the general setting and additionally defines the wave emitted from it.
4. **UNCARRIED.** Four numerical coordinate values and sixteen numerical coordinate values in every case. No dimension count follows from M8.

## M8a — MATHEMATICS

1. **WELL FORMED?** YES. A coordinate having values means a suitable \(c_i\) exists. A numerical value requires a choice of that function, which is not unique from \(\delta_i\) alone.
2. **TRUE.** For \(n=0\), there is one path from \(o\) to itself and none to another endpoint. Its product is \(1\), each turn count is zero, and every turn factor contributes \(1\). The asserted result follows.

   The printed reference to M3a alone is incomplete as a citation. The remaining operations follow directly from M1, M4, M5a and M8.
3. **M SAYS SOMETHING ELSE.** The corrected clause concerning coordinates without values is mathematically justified. It correctly leaves \(|\iota|\) unrestricted. There is no printed DIFFERENCE line identifying the absence of a derivation of sixteen dimensions.
4. **UNCARRIED.** The specific count sixteen, and the existence of a global numerical value in every coordinate of an arbitrary setting.

---

# 2. What the mathematics says

## M9.0 — MATHEMATICS

1. **WELL FORMED?** YES. The symbol \(C\) is reused for the real part of \(V\), distinct from its trip-table meaning in M7d. The local meaning is clear. The exponential example requires real \(\varepsilon\).
2. **TRUE.** Symmetry and unitarity imply

\[
V^{-1}=V^\dagger=\overline V.
\]

Multiplication gives exactly

\[
I=C^2+S^2+i(SC-CS).
\]

The real and imaginary parts yield both claimed identities. The exponential example also holds, since transposition preserves its exponent and conjugate transposition negates it.
3. **M SAYS MORE.** There is no independent S9.0. Relative to S9, it establishes the matrix properties needed for the subsequent special construction.
4. **UNCARRIED.** The identification of all forward-only waves with one exponential family, and the standing-wave conclusion.

## M9a — MATHEMATICS

1. **WELL FORMED?** YES. The exponential specialization uses a fixed real symmetric \(H\) and equal real time increments.
2. **TRUE BUT THE PROOF HAS A GAP.** The main equality and the cosine specialization are correct. The added assertion characterizing preservation of the total for every \(n\) has no printed proof.

   The missing inference follows already at \(n=1\). Preservation gives

\[
C^\mathsf TC=C^2=I.
\]

M9.0 then gives \(S^2=0\). Since \(S\) is real symmetric,

\[
\|Sv\|^2=v^\mathsf TS^2v=0
\]

for every real vector \(v\), so \(S=0\). Consequently \(V=C\) and \(V^2=I\). Every eigenvalue is \(+1\) or \(-1\). Conversely, a unitary matrix with that spectrum satisfies \(V^2=I\), and symmetry gives \(V=\overline V\). Every power then preserves the total.

   The stronger individual-\(n\) condition is that every eigenvalue satisfy \(\mu^{2n}=1\).
3. **M SAYS LESS.** The statement about equal size alone being insufficient is correct. The combined DIFFERENCE following M9c should also identify the need for the relative phase, the distinction between a real table and a real wave, and the loss of total preservation in general.
4. **UNCARRIED.** The unrestricted implication from equal size to a real standing wave and the assertion that the two-way expression includes all possible time turns.

## M9b — DEFINITION

1. **WELL FORMED?** YES for a family indexed by all integers.
2. **TRUE?** Definition.
3. **M SAYS LESS.** It defines time reflection symmetry about step zero. It does not require reality, trip invariance, preservation of size or a particular evolution.
4. **UNCARRIED.** The identification of this symmetry with every meaning of “standing wave.”

## M9c — MATHEMATICS

1. **WELL FORMED?** YES. Negative powers exist by unitarity.
2. **TRUE.** Applying \(V^n\) establishes the equivalence with \(V^{2n}\psi_0=\psi_0\). The case \(n=1\) gives necessity, and powers of \(V^2\) and its inverse give sufficiency. The two-way family is even by interchange of its two terms. Real input gives a real result.

   A stronger statement is that the forward-only standing subspace is precisely the direct sum of the \(+1\) and \(-1\) eigenspaces.

   **Smallest instance contradicting S9’s “never.”** \(X\) has one element, \(V=(1)\), and \(\psi_0=1\). The forward-only wave is constant and standing. \(V=(-1)\) gives a nonconstant example.
3. **M SAYS SOMETHING ELSE.** The printed DIFFERENCE correctly identifies the exception and the two monotone time histories.

   It misses the following qualifications.

   - “Option A” has no explicit definition.
   - The two histories are time-direction histories. Each matrix power can itself sum many place paths.
   - Equal sign and phase alignment matter, as M9a shows.
   - Reality of the vector requires a real initial vector for the stated general conclusion.
   - The claim that neither meaning of standing follows from the other requires a relationship between \(C\), \(V\) and the family. There is no universal implication for arbitrary unrelated choices. There are implications for particular choices. For example, \(C=V\) and \(V\psi_0=\psi_0\) imply forward time symmetry.

4. **UNCARRIED.** “Option A can never give a standing wave in \(t\),” and any unconditional equivalence between reality and time reflection symmetry.

## M10a — DEFINITION

1. **WELL FORMED?** YES in Level 1, including the empty sequence of updates when \(M=0\).
2. **TRUE?** Definition. With \(K_k\) supplied, the current vector determines the next vector uniquely.
3. **AGREES** with the first clause of S10 in its finite setting. The designation “Schrödinger wave” is a definition here.
4. **UNCARRIED.** The remaining claims concerning all paths, turns and measurements, and the ability to determine the next wave from the current wave without knowing the step table.

## M10b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Iterating M10a gives

\[
\psi_M=K_MK_{M-1}\cdots K_1\psi_0.
\]

The corresponding time block of \(U^M\) is that product. M3c gives the printed endpoint sum, including \(M=0\).
3. **AGREES** with the fixed-duration, full-path-sum clause. All place histories occur in the expansion, including spatial reversals where they exist. The expansion allows zero-weight terms.
4. **UNCARRIED.** A requirement that reversals exist or contribute nonzero net amplitude in every table, time reversals in Level 1, and experimental agreement.

## M10c — MATHEMATICS

1. **WELL FORMED?** The notation \(G_2(b,a)\) suppresses the Level 1 time indices. It is intelligible as the block from time \(0\) to time \(2\). At least two tables are required. The calculation uses general Level 1 tables, without the unitarity requirement on \(V\) from the separate section 2 setting.
2. **TRUE.** The sign of \((m-a)(b-m)\) partitions intermediate places exactly. This remains true when \(a=b\), in which case the only no-turn intermediate place is \(m=a\). Equality of the two sums is equivalent to the excluded aggregate being zero.

   The stronger point is that individual turning contributions can be nonzero and still cancel in aggregate. Equality does not imply their individual absence.

   **Independent numerical check.** The spacing is exactly

\[
h=\frac{97.44}{16}\,\mu\mathrm m
=6.09\,\mu\mathrm m.
\]

The phase coefficient for the round trip is determined by

\[
\frac{h^2}{\lambda\Delta z}
=
\frac{(609/10^8)^2}
{(795/10^9)(15/10^3)}
=\frac{41209}{13250000}.
\]

Thus the printed exponential sum is exact for the stated inputs.

| Quantity | Document | Independent calculation |
|---|---|---|
| Phase coefficient | \(41209/13250000\) | \(41209/13250000\) |
| \(G_2^{\rm no\ turn}\) | \(1\) | \(1\) |
| \(\lvert G_2\rvert\), displayed to six decimal places | \(15.563771\) | \(15.563771\) |
| \(1/\lvert G_2\rvert^2\), displayed to six decimal places | \(0.004128\) | \(0.004128\) |

Independent values, showing 48 digits after the decimal point, truncated only for display:

\[
\begin{aligned}
|G_2|&=
15.563771245134490866353006920421867228478313182373\ldots,\\
|G_2|^{-2}&=
0.004128291183523986138995590086680623227996313347\ldots.
\end{aligned}
\]

The longer values quoted in the document agree at every printed digit.

I evaluated the sine and cosine sums with integer interval bounds at 100 decimal places, retaining the exact rational phase coefficient throughout.

3. **M SAYS MORE.** It establishes the exact difference between the two sums and gives one numerical instance. The printed DIFFERENCE correctly distinguishes this calculation from the experiment and correctly limits its conclusion to a difference in general.

   A further distinction is that the displayed reciprocal is a ratio of squared amplitudes at one endpoint. It is not a ratio of separately normalized endpoint distributions.
4. **UNCARRIED.** Any experimental measurement of the omitted-turn sum or proof that excluding turns changes every endpoint for every table.

## M10d — MATHEMATICS

1. **WELL FORMED?** YES for unrestricted place sequences on the ordered row, starting at the middle place, with \(x\) the row coordinate. It counts sequences regardless of whether their products vanish.
2. **TRUE.** A path with no sign change after removing rests is weakly nondecreasing or weakly nonincreasing. Starting at the middle gives nine possible places in each of those two directions, including the start.

   The number of weakly increasing sequences of five choices among nine positions is

\[
\binom{9+5-1}{5}=\binom{13}{5}=1287.
\]

The constant path belongs to both classes.

| Count | Document | Independent calculation |
|---|---:|---:|
| Total | \(1,419,857\) | \(17^5=1,419,857\) |
| One monotonic direction | \(\binom{13}{5}\) | \(1,287\) |
| No turns | \(2,573\) | \(2(1,287)-1=2,573\) |
| At least one turn | \(1,417,284\) | \(1,419,857-2,573=1,417,284\) |

Independent exhaustive enumeration gives exactly the same counts.

The general result for \(q\) ordered places, start position \(p\in\{1,\ldots,q\}\), and \(n\ge0\) steps is

\[
\#\{\text{no turn}\}=
\binom{q-p+n}{n}+\binom{p-1+n}{n}-1.
\]

Subtracting this from \(q^n\) gives the general turn count.

3. **AGREES** with the numerical count in S10. Its provenance differs. This is a combinatorial result, whereas S10 places it under “By observation.” The printed DIFFERENCE misses that distinction.
4. **UNCARRIED.** Direct observation of the turns of \(1,417,284\) individual paths, and any assertion that all counted paths have nonzero measured contributions.

## M10e — OBSERVED

1. **WELL FORMED?** The path counts are defined. An agreement criterion, the reconstructed distribution and the directly measured distribution are not supplied.
2. **TRUE?** Observation label. The arithmetic agrees with M3f and the independent counts. The empirical comparison cannot be reconstructed from the message.
3. **AGREES** with S10’s report of comparison against the full sum, subject to the observational limitation.

   **Printed DIFFERENCE — partly supported.** The supplied material supports the distinction between M10c’s calculation and the reported full-sum measurement. It does not itself establish the further statements about which alternative comparisons the experiment did or did not make. The word “Proved” does not occur in S10.
4. **UNCARRIED.** Independent proof of camera agreement, direct measurement of each individual path, the characterization “August,” and the absence of an omitted-turn comparison in the original experiment.

## M11a — MATHEMATICS

1. **WELL FORMED?** YES for the finite Level 1 wave of M10a.
2. **TRUE.** M2c proves forward-only support and M10b proves exact equality to the finite recursion. This is an algebraic identity for the supplied tables.
3. **AGREES.** Its exactness concerns the defined finite wave. It does not assert that measurements have zero error.
4. **UNCARRIED.** Any broader identification of the finite recursion with an unspecified continuum wave, and the attribution of a model premise to a particular person.

## M11b — MODEL PREMISE

1. **WELL FORMED?** YES where \(t\in\iota\).
2. **TRUE?** Model premise. It is incompatible with Level 1 by M2c.
3. **AGREES** if “this part” means the existence of nonzero table entries of both time signs.

   The printed “None with S11” misses an ambiguity. Both signs somewhere in the support do not necessarily produce any nonzero path that turns in time.

   **Instance.** Take four points with time values \(0,1,2,3\) and only two nonzero directed steps, \(0\to1\) and \(3\to2\). Both signs occur, yet no two-step nonzero path exists.
4. **UNCARRIED.** Existence of actual reversals along a contributing path, and personal authorship of the premise.

## M11c — MATHEMATICS

1. **WELL FORMED?** Several details remain implicit.

   - \(N\) must be a nonnegative integer.
   - The signed time step must agree in sign with the change in \(j\). Section 0 alone does not require that.
   - The displayed entries at the boundary apply only when both endpoints belong to the stated point set.
   - \(\operatorname{changes}(s)\) uses \(1\le k<N\), giving zero for lengths zero and one.
   - The phrases “size of the wave” and “how the wave is shared” do not specify whether the data are complex amplitudes, magnitudes, squared magnitudes or normalized probabilities.

2. **FALSE.** The central factorization is correct with the intended time coordinate. The determination claims following it are false.

   **Check of the factorization.** A contributing sign history has partial sums between \(-N\) and \(N\). Thus the boundaries remove no history of length \(N\) starting at zero. Its place sum is

\[
2^{-N}V^{s_N}\cdots V^{s_1}
=2^{-N}V^{\sum_k s_k}
=2^{-N}V^j.
\]

The time factor depends only on the signs, so summation gives exactly the printed expression. The binomial count at \(\tau=1\) also holds.

   Strictly, the proof’s first sentence applies to the support-compatible paths. M1 also includes paths with zero entries.

### Independent calculation for \(N=3\)

There are eight sign histories. The two extreme levels each have one monotone history. At either inner level the three histories have turn counts \(1,1,2\).

\[
T_3(\pm3;\tau)=1,\qquad
T_3(\pm1;\tau)=2\tau+\tau^2.
\]

| \(\tau\) | Time level \(j\) | Document’s formula for \(T_3\) | Independent enumeration | Multiplier of \(V^j\) |
|---:|---|---:|---:|---:|
| \(1\) | \(-3,3\) | \(1\) | \(1\) | \(1/8\) |
| \(1\) | \(-1,1\) | \(3\) | \(3\) | \(3/8\) |
| \(-2\) | \(-3,3\) | \(1\) | \(1\) | \(1/8\) |
| \(-2\) | \(-1,1\) | \(0\) | \(0\) | \(0\) |

All other levels have zero amplitude.

For \(N=2\), the two returning histories each contribute \(\tau/4\), giving exactly the document’s \(\tau/2\).

### Counterexample class 1 — magnitude does not determine a complex turn factor

For every nonzero complex \(\tau\) and every real \(\alpha\),

\[
\left|\frac{\tau}{2}\right|
=
\left|\frac{e^{i\alpha}\tau}{2}\right|.
\]

Thus the size of the return fixes \(|\tau|\), leaving its phase undetermined.

**Smallest informative instance.** One place, \(V=(1)\), \(N=2\), and \(\tau=1,-1\). The returning amplitudes are \(1/2,-1/2\). Their sizes are identical.

The complex return amplitude itself does determine \(\tau\) in this particular calculation.

### Counterexample class 2 — even the complete complex wave need not determine \(\tau\)

For every complex \(\tau\),

\[
2(-2-\tau)+(-2-\tau)^2=2\tau+\tau^2.
\]

Therefore

\[
T_3(j;-2-\tau)=T_3(j;\tau)
\]

at every \(j\). For every invertible \(V\), the two complete complex wave tables agree. The turn factors are distinct whenever \(\tau\ne-1\).

**Smallest instance with this nontrivial ambiguity.** One place, \(V=(1)\), \(N=3\), and \(\tau=0,-2\). Both produce amplitude \(1/8\) at \(j=\pm3\) and zero everywhere else.

There are still smaller cases of failure of identification. For \(N=0\) and \(N=1\), no turn is possible, so every \(\tau\) gives the same wave.

### Counterexample class 3 — the unrestricted coordinate setting

If \(\delta_t\) is identically zero, the turn count is zero for every path regardless of the change in \(j\).

**Instance.** One place, \(N=2\), \(V=(1)\), \(\tau=0\), and \(\delta_t=0\). The actual return amplitude is \(1/2\). The displayed sign-change expression gives zero. The identification of time signs with changes of \(j\) is consequently load-bearing.

3. **M SAYS MORE.** S11 does not assert the inverse-step construction, its scalar factorization or the recoverability of \(\tau\).

   **Printed DIFFERENCE — incomplete.** The three listed choices are genuine conditions. Further choices include the equal \(1/2\) directional weights, unit increments in \(j\), the signed-coordinate convention, the fixed total step count and the initial time level zero.

   The backward place operator is \(V^{-1}\), while the two actual weighted step factors compose to \(I/4\). The distinction matters when comparing M11c with M16a.

   At a nonzero slice the place dependence is proportional to \(V^j\). At a zero slice, the observed vanishing can itself impose a condition on \(\tau\).
4. **UNCARRIED.** Universal determination of \(\tau\) from magnitudes or time-level shares, and universal inference of actual backward movement from those shares.

## M12a — MATHEMATICS

1. **WELL FORMED?** YES. Differentiability together with the constant-coefficient equation implies the existence of the second derivative. The example uses real \(E\).
2. **TRUE.** Differentiation gives

\[
\psi''=-\hbar^{-2}H^2\psi.
\]

Reality of \(H\) gives the corresponding conjugate equation. Addition proves the claim.

   The example checks exactly:

\[
i e^{-iEt/\hbar}
=\sin(Et/\hbar)+i\cos(Et/\hbar),
\]

so \(\phi=2\sin(Et/\hbar)\). It fails evenness for \(E\ne0\).

   The mirrored-time claim follows from

\[
\overline{\psi(t)}
=e^{iHt/\hbar}\overline{\psi(0)},\qquad
\psi(-t)=e^{iHt/\hbar}\psi(0).
\]

The common exponential is invertible. Equality holds exactly for real initial data. Symmetry of \(H\) is unnecessary here.
3. **M SAYS SOMETHING ELSE.** It proves reality and a second-order equation. It explicitly shows that reality does not imply standing in the M9b sense.

   The combined DIFFERENCE after M12c misses this distinction and the real-initial-data condition for the mirrored-time interpretation.
4. **UNCARRIED.** Unconditional identification of conjugation with time reflection and the claim that every resulting real wave is standing about time zero.

## M12b — MATHEMATICS

1. **WELL FORMED?** YES. The real, invertible \(H\) makes every displayed operation defined.
2. **TRUE.** Both differentiations and the multiplication by \(i\hbar\) in the proof are exact. Recovery of the original \(\psi\) from M12a also follows directly. Writing \(\psi=u+iv\),

\[
\phi=2u,\qquad
\phi'=\frac{2}{\hbar}Hv,
\]

hence

\[
v=\frac{\hbar}{2}H^{-1}\phi'.
\]

The result is unique. Symmetry of \(H\) is unnecessary for this direction too.

For singular real \(H\), an invisible constant imaginary component exists for every real vector in \(\ker H\). This proves the general obstruction to unique recovery.

3. **M SAYS LESS.** The recovery formula agrees with S12 on the stated solution domain. The printed DIFFERENCE correctly identifies the differential equation and invertibility. It overstates the need for symmetry in the continuum argument.
4. **UNCARRIED.** Recovery from an arbitrary real standing function without the dynamical equation, and recovery of an arbitrary imaginary kernel component when \(H\) is singular.

## M12c — MATHEMATICS

1. **WELL FORMED?** YES for sequences indexed by all integers, with the inverse required only in the converse.
2. **TRUE.** The forward recurrence follows from \(V+V^{-1}=2C\). In the converse, \(CS=SC\) implies that \(C\) commutes with \(S^{-1}\). The two identities

\[
C\phi_n-S\chi_n=\phi_{n+1},
\]

\[
S\phi_n+C\chi_n
=S^{-1}(\phi_n-C\phi_{n+1})
=\chi_{n+1}
\]

prove the complete complex recurrence.

   Invertibility of \(S\) is also necessary for unique recovery over the full solution space in this setting. If \(0\ne v\in\ker S\) is real, then \(V^n(iv)\) remains purely imaginary, since \(C\) preserves \(\ker S\). Such a component is invisible in all \(\phi_n\).
3. **M SAYS MORE.** It gives a discrete result absent from the continuum sentence.

   **Printed DIFFERENCE — partly correct.** The discrete condition on \(S\) is correct. The symmetry condition is sufficient for M9.0’s step-table identities. The claim that the continuum mathematics needs real symmetry is contradicted by M12a’s own final statement and M12b’s proof. The distinctions between reality, time symmetry and conjugation are also missing.
4. **UNCARRIED.** S12’s unqualified mirrored-time interpretation and any inference that every real discrete solution is standing about zero.

## M13a — MATHEMATICS

1. **WELL FORMED?** YES with the inverses required in M12b and M12c. The abstract setting of section 2 permits an empty finite \(X\) unless its Level 1 interpretation is imposed throughout.
2. **FALSE** in the literal abstract finite-set setting, solely in the final non-determination clause for the empty index set. The displayed reconstruction equations are correct.

   **Counterexample class.** In zero-dimensional vector spaces there is one vector, one linear endomorphism, and one possible wave. The unique endomorphism is invertible because it is the identity on that space. The current \(\phi\) alone therefore fixes \(\psi\).

   **Smallest instance.** \(X=\varnothing\), with the unique \(0\times0\) matrices \(H\) and \(V\). Both waves are the unique empty vector.

   For every **nonempty** \(X\), the entire assertion holds. The printed proof gives no explicit witness for the final non-determination claim. Such witnesses exist in full generality. Choose any nonzero real vector \(v\). Initial states \(u\) and \(u+iv\) have the same \(\phi=2u\), and each has an admissible evolution under the respective first-order equation. Their derivatives, or next real vectors in the discrete case, distinguish them because the corresponding matrix is invertible.

   If Level 1’s nonempty-\(X\) requirement is intended throughout section 2, this item is true on that intended domain, with that last proof step missing.
3. **M SAYS LESS.** It establishes recovery of the complex state from two pieces of real data. It gives neither a definition of momentum nor a proof that the real wave is time-even. The printed DIFFERENCE correctly associates the reconstruction with neighbouring time data, while omitting the need for knowledge of \(H\) or \(V\).
4. **UNCARRIED.** “Forward half” as a directional selection theorem, unconditional standing, and momentum.

## M13b — MATHEMATICS

1. **WELL FORMED?** YES in the continuum conditions of M12b, with phase understood modulo \(2\pi\). A unique real-number branch of the angle has not been specified.
2. **TRUE.** The assertion follows immediately from M13a’s real and imaginary components and the definition of the argument of a nonzero complex number.
3. **M SAYS LESS.** Phase is determined by the real value together with the reconstructed imaginary component. The latter can use \(\phi'\) at every place through \(H^{-1}\). A local time derivative at \(x\) need not suffice.
4. **UNCARRIED.** Determination by the change alone, exclusively local determination, and the momentum clause.

## M13c — MATHEMATICS

1. **WELL FORMED?** The algebraic definition is well formed with the stated \(m\ne0\), \(h>0\), real data and available neighbour. The later assertion about flow leaves the common link strength unspecified. It also does not state whether the wave has unit norm when referring to normalized odds.
2. **FALSE.** The displayed product expansion and the zero-current conclusion are correct. The subsequent identification of this \(j\) with the flow for every common-strength nearest-neighbour table is false.

   Directly from the supplied first-order equation,

\[
\frac{d}{dt}|\psi(a)|^2
=\frac{2}{\hbar}\sum_b
\operatorname{Im}
\bigl(\overline{\psi(a)}H(a,b)\psi(b)\bigr).
\]

Consequently the outgoing pair flow in the document’s convention is

\[
J_{ab}=-\frac2\hbar
\operatorname{Im}
\bigl(\overline{\psi(a)}H(a,b)\psi(b)\bigr).
\]

Real symmetry gives \(J_{ba}=-J_{ab}\). The printed general pair expression follows.

   If the nearest-neighbour entries all equal a real constant \(q\), then

\[
J_{x,x+h}
=-\frac{2q}{\hbar}
\operatorname{Im}(\overline{\psi(x)}\psi(x+h)).
\]

Equality with the defined \(j\) for every state requires

\[
-\frac{2q}{\hbar}=\frac{\hbar}{mh},
\qquad
q=-\frac{\hbar^2}{2mh}.
\]

Common strength alone does not imply this equation.

   **Counterexample class.** Every nonempty nearest-neighbour graph of the indicated kind with a link strength

\[
q\ne-\frac{\hbar^2}{2mh}
\]

and a wave having nonzero imaginary cross-product on that link.

   **Smallest instance.** Two places, \(m=h=\hbar=1\),

\[
H=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\psi=\frac1{\sqrt2}\begin{pmatrix}1\\i\end{pmatrix}.
\]

The table is real symmetric, invertible, and has one common nearest-neighbour strength. The two expressions give

\[
j=\frac12,\qquad J_{12}=-1.
\]

The complete state is normalized, so the discrepancy does not depend on normalization.

   The general pair current satisfies a local balance equation. An individual pair current need not be constant in time.

3. **M SAYS SOMETHING ELSE.** It derives a particular flow and discusses a general pair current. S13 names momentum.

   The printed DIFFERENCE correctly acknowledges that momentum has no definition. It misses the missing link-strength condition, the normalized-odds issue and the absence of a derivation equating momentum with this flow.
4. **UNCARRIED.** Momentum, recovery of momentum from neighbouring time data, and universal identification of the defined expression with nearest-neighbour flow.

---

# 3. The two other sentences

## M14 — MATHEMATICS

1. **WELL FORMED?** The inequality is well formed for the stated \(\Delta z>0\) and all real \(\Delta x\). The phase comparison additionally requires \(\lambda>0\). The source identification requires the quoted Lagrangian, which is given in M14 itself and is not reproduced in M3f. A common longitudinal increment across paths is an additional condition of the application.
2. **TRUE.** The inequality is exact. No approximation enters the proof.

   With \(u=(\Delta x/\Delta z)^2\),

\[
1+\frac u2-\sqrt{1+u}
=
\frac{u^2}{4(1+u/2+\sqrt{1+u})}.
\]

The denominator is at least \(8\), with equality at \(u=0\). Multiplication by \(\Delta z\) gives the printed inequality.

   The upper coefficient \(1/8\) is sharp, since

\[
\lim_{u\to0^+}
\frac{1+u/2-\sqrt{1+u}}{u^2}
=\frac18.
\]

For nonzero \(\Delta x\), both inequalities are strict.

   **Independent numerical check.**

\[
\Delta x=\frac{9744}{10^8}\ \mathrm m,\qquad
\Delta z=\frac{15}{10^3}\ \mathrm m.
\]

Therefore

\[
\frac{(\Delta x)^4}{8\Delta z^3}
=
\frac{5094545043}{1525878906250000000000}\ \mathrm m.
\]

| Quantity | Document | Independent calculation |
|---|---|---|
| Largest separation | \(97.44\,\mu\mathrm m\) | \(48.72-(-48.72)=97.44\,\mu\mathrm m\) |
| Longitudinal step | \(15\,\mathrm{mm}\) | \(15/1000\,\mathrm m\) |
| Error bound | \(3.338761039\ldots\times10^{-12}\,\mathrm m\) | \(3.33876103938048\times10^{-12}\,\mathrm m\), exact |
| Wavelength | \(795\,\mathrm{nm}\) | \(795/10^9\,\mathrm m\) |

The corresponding exact phase-error bound is

\[
\frac{1698181681}{202178955078125}\pi.
\]

For a path of several steps with positive longitudinal increments, summing these exact inequalities gives a total error bounded by

\[
\frac{2\pi}{\lambda}
\sum_k\frac{(\Delta x_k)^4}{8(\Delta z_k)^3}.
\]

3. **M SAYS LESS.** The printed DIFFERENCE is correct that the small-angle formula has a controlled residual. It misses three precise distinctions.

   - The length in the comparison is the **excess length** \(L-\Delta z\).
   - The phase contains \(2\pi\) times the length measured in wavelengths.
   - The printed bound is per step. The total path bound requires summation, and removing the common longitudinal contribution requires fixed total longitudinal length.

   “Pure Geometry” remains an interpretation beyond the inequality.
4. **UNCARRIED.** Exact identity of the quadratic phase with the full segment length in wavelengths, the asserted experimental provenance independently of the supplied quotation, and any stronger meaning of “pure Geometry.”

## M15a — MATHEMATICS

1. **WELL FORMED?** YES as an explicitly introduced continuum integral with \(D,r>0\). The dimension-dependent statement uses the corresponding replacement of \(3/2\) by \(d/2\). There is no definition connecting the integrand to equal positive path sizes in the finite model.
2. **TRUE.** Independent calculation in arbitrary dimension gives, with \(s=r^2/(4Dt)\),

\[
t=\frac{r^2}{4Ds},\qquad
dt=-\frac{r^2}{4D}s^{-2}\,ds.
\]

Hence

\[
\begin{aligned}
I_d
&=\int_0^\infty (4\pi Dt)^{-d/2}
e^{-r^2/(4Dt)}\,dt\\
&=\frac{r^{2-d}}{4\pi^{d/2}D}
\int_0^\infty s^{d/2-2}e^{-s}\,ds\\
&=\frac{\Gamma(d/2-1)}
{4\pi^{d/2}D}r^{2-d}.
\end{aligned}
\]

The integral converges exactly for real \(d>2\). In particular it holds for every integer \(d\ge3\).

| Case | Document | Independent calculation |
|---|---|---|
| \(d=3\), substitution prefactor | \(1/(4\pi^{3/2}Dr)\) | \(1/(4\pi^{3/2}Dr)\) |
| Remaining integral | \(\sqrt\pi\) | \(\Gamma(1/2)=\sqrt\pi\) |
| \(d=3\), result | \(1/(4\pi Dr)\) | \(1/(4\pi Dr)\) |
| General \(d\) | \(\Gamma(d/2-1)r^{2-d}/(4\pi^{d/2}D)\) | Identical |
| \(d=4\) as an additional check | General formula | \(1/(4\pi^2Dr^2)\) |
| \(d=5\) as an additional check | General formula | \(1/(8\pi^2Dr^3)\) |

The exponent \(2-d=-1\) produces \(d=3\) uniquely. The number three is earned by this calculation.

3. **M SAYS LESS.** The printed DIFFERENCE correctly identifies the continuum setting and missing derivation from finite paths. The heading “equal positive sizes” is not established by the displayed integral. No measure or underlying positive-weight path sum is supplied.
4. **UNCARRIED.** That this integral is the sum over the document’s paths, that its positive kernel follows from equal individual path sizes, and that every admissible step table has this distance dependence.

## M15b — MATHEMATICS

1. **WELL FORMED?** YES for \(D,r,\hbar>0\) and real \(m\ne0\). The convergence statement uses an ordinary oscillatory improper integral.
2. **TRUE BUT THE PROOF HAS A GAP.** The substitution and coefficient are correct. The general-dimensional proof asserts the necessity of decay at infinity without proving that oscillation cannot supply convergence when the power stays constant or grows.

   Put \(a=mr^2/(2\hbar)\). The printed substitution gives

\[
I=(4\pi D)^{-3/2}|a|^{-1/2}
\int_0^\infty s^{-1/2}e^{i\operatorname{sign}(a)s}\,ds.
\]

Using the stated oscillatory gamma integral yields

\[
I=
\frac{e^{i\operatorname{sign}(m)\pi/4}}
{8\pi D^{3/2}r}
\sqrt{\frac{2\hbar}{|m|}},
\]

exactly as printed.

   For the general-dimensional convergence check, write \(p=d/2-2\). At zero the integrand is integrable exactly when \(p>-1\). At infinity, convergence for \(p<0\) follows by integration by parts or the Dirichlet test.

   The missing necessity step follows from the Cauchy criterion. For \(p\ge0\), integrate over

\[
[2\pi n,\,2\pi n+\pi/3].
\]

On that interval \(\cos s\ge1/2\), so the real part of the integral is at least

\[
\frac{\pi}{6}(2\pi n)^p.
\]

These tail increments do not tend to zero. Thus convergence requires \(p<0\).

   Combining the endpoints gives exactly \(2<d<4\). Absolute convergence would require both \(p>-1\) and \(p<-1\), which is impossible. The stronger result is that no real dimension gives absolute convergence for this whole improper integral.

3. **M SAYS LESS.** It proves inverse-distance dependence for one specified oscillatory kernel. The printed DIFFERENCE correctly identifies the missing finite-to-continuum derivation.

   Its wording “M15b, not proved here” is ambiguous. The integral identity is mathematically supported, with the general convergence detail identified above. What is absent is the derivation of that kernel from the tested formula.

   The finite two-place example in the DIFFERENCE checks. With \(u=(\sqrt5-1)/2\),

\[
u^2+u=1,\qquad
\sum_{k=0}^{\infty}u^{2k+1}
=\frac{u}{1-u^2}=1.
\]

This establishes the indicated off-diagonal value at distance one. It does not establish a general distance law.
4. **UNCARRIED.** The identification of the tested step tables with this oscillatory kernel, an unrestricted inverse-distance law for all paths over all durations, and the required continuum limiting operation.

---

# 4. Which meaning of standing, and what stable requires

## M16a — MATHEMATICS

1. **WELL FORMED?** YES for integer \(n\ge0\) and every invertible square matrix \(V\). The resulting trip table is the identity and therefore unitary even if the individual \(V\) is only invertible.
2. **TRUE.**

\[
(V^{-1})^nV^n=(V^n)^{-1}V^n=I.
\]

This includes \(n=0\), every vector and every finite dimension.
3. **M SAYS LESS.** It proves S16 conditional on the backward operation being the inverse. The printed DIFFERENCE correctly identifies that this construction selects no preferred nonzero wave.

   A further distinction is that M11c’s weighted steps do not themselves compose to this identity. The present calculation concerns the unweighted operators.
4. **UNCARRIED.** An unconditional assertion that every interpretation of an out-and-back trip preserves the wave.

## M16b — MATHEMATICS

1. **WELL FORMED?** YES. The zero vector is included as the empty sum of eigenvectors or a zero linear combination.
2. **TRUE.** The spectral projections have mutually orthogonal ranges. Therefore

\[
\|V^{2n}\psi-\psi\|^2
=\sum_\mu |\mu^{2n}-1|^2\|P_\mu\psi\|^2.
\]

Every term is nonnegative. The sum vanishes exactly when each component with \(\mu^{2n}\ne1\) vanishes.

   The stronger dimension statement is

\[
\dim\ker(V^{2n}-I)
=\sum_{\mu^{2n}=1}\dim\ker(V-\mu I).
\]

3. **M SAYS LESS.** The result is conditional on using \(V\) in both directions and restricts the allowed spectral components.

   **Printed DIFFERENCE — partly false.** “With M16b it selects” is not true if this means a proper selection in every case. For any \(V\) satisfying \(V^{2n}=I\), every wave passes. If no eigenvalue satisfies \(\mu^{2n}=1\), only the zero vector passes.

   **Smallest instances.** \(V=(1)\) selects every vector. With \(n=1\), \(V=(i)\) selects only zero.
4. **UNCARRIED.** Unconditional preservation of all waves under the same-table interpretation, and unconditional nontrivial selection.

## M17a — DEFINITION

1. **WELL FORMED?** YES through M7e’s fixed-space projection.
2. **TRUE?** Definition. Its embedded equivalence is true because the averages converge in norm to \(P\psi\), which is nonzero exactly under the specified definition.
3. **M SAYS MORE.** It chooses one precise mathematical meaning for “stable.” S17 does not specify a normalized average, a nonzero fixed projection or the trip table.

   No DIFFERENCE line identifies that this stability condition allows a wave to change substantially over successive trips.
4. **UNCARRIED.** The necessity expressed by “needs to be,” the identification of this definition with the intended meaning of stability, and stability of the entire original vector under repeated trips.

## M17b — MATHEMATICS

1. **WELL FORMED?** YES for nonzero eigenvectors of the unitary trip table, positive integer \(R\), and integer \(k\ge2\).
2. **TRUE.** Unitarity gives \(|\mu|=1\). The eigenvector relation gives

\[
\sum_{r=0}^{R-1}C^r\psi=S_R(\mu)\psi.
\]

For \(\mu=1\), the normalized sum equals \(\psi\). Otherwise its norm tends to zero. If \(\mu^k=1\), every positive multiple of \(k\) gives zero for the unnormalized sum. The bound follows from M7c.

   The stronger exact cancellation criterion is \(\mu^R=1\) with \(\mu\ne1\). The integer \(k\) need not be the least such period.
3. **M SAYS MORE.** It gives a precise stability classification for eigenvectors. It says nothing equivalent about every periodic vector outside a single eigenspace.

   No DIFFERENCE line under S17 identifies this restriction. It becomes consequential in the next two sections.
4. **UNCARRIED.** An unrestricted classification of every wave that returns after several trips, and the necessity of adopting this particular stability test.

## M18 — MATHEMATICS

1. **WELL FORMED?** YES. The product point space, tensor product operator and nonzero factor eigenvectors are specified. The particular clause concerning an arbitrary root of unity requires compatible factor spectra, or freedom to choose the factor tables.
2. **TRUE.** The defining tensor-product action gives

\[
\begin{aligned}
(C_A\otimes C_B)(\psi_A\otimes\psi_B)
&=(C_A\psi_A)\otimes(C_B\psi_B)\\
&=\mu_A\mu_B(\psi_A\otimes\psi_B).
\end{aligned}
\]

The product vector is nonzero, so M17b applies. Since the eigenvalues have modulus one,

\[
\mu_A\mu_B=1
\iff \mu_B=\overline{\mu_A}.
\]

This holds for every unit-modulus \(\mu_A\), a stronger result than the stated root-of-unity example. The factor need not return after any finite number of trips for the product to be fixed.

   For fixed \(C_A,C_B\), only their actual eigenvalues are available. For an existence assertion, one-dimensional matrices with the desired factors suffice.

3. **M SAYS MORE.** It exhibits a mathematically sufficient paired construction and a necessary-and-sufficient condition within its product-eigenvector hypotheses.

   **Printed DIFFERENCE — false in its unrestricted first claim.** A wave returning after several trips without returning after one can be stable alone under M17a.

   **Counterexample class.** Any vector

\[
\psi=u+v,\qquad
Cu=u,\qquad Cv=\mu v,
\]

where \(u,v\ne0\), \(\mu\ne1\) and \(\mu^k=1\), has

\[
C^k\psi=\psi,\qquad
C\psi\ne\psi,\qquad
P\psi=u\ne0.
\]

   **Smallest instance.**

\[
C=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
\psi=\begin{pmatrix}1\\1\end{pmatrix}.
\]

Then \(C^2\psi=\psi\), \(C\psi\ne\psi\), and

\[
P\psi=\begin{pmatrix}1\\0\end{pmatrix}\ne0.
\]

The failure occurs because M17b assumes a single eigenvector. A general periodic wave need not be one.

   The printed attribution of “carrier” and “signal” to the lead’s interpretation is appropriately distinguished from the mathematics.
4. **UNCARRIED.** A mathematical definition of carrier or signal, the necessity of a second physical part for every multitrip wave, and a derivation requiring the tensor-product trip table.

## M19a — DEFINITION

1. **WELL FORMED?** The scalar formula is well formed for \(L,\lambda>0\). A “part” is not separately defined as a nonzero eigenvector. A closed direction with length \(L\) is additional structure absent from section 0. The factor does not determine a unique wavelength.
2. **TRUE?** Definition. For a fixed factor \(e^{2\pi i\alpha}\), all positive solutions of \(L/\lambda\equiv\alpha\pmod1\) give that same factor.
3. **M SAYS MORE.** It supplies a specific wavelength-to-trip-factor relation. S19 itself gives no such formula.
4. **UNCARRIED.** A derivation of that relation from the general path mathematics, existence of a closed direction of the given length, and the historical assertion about previously considered wavelengths.

## M19b — MATHEMATICS

1. **WELL FORMED?** YES with \(L,\lambda>0\) and positive integer \(k\). The exponent condition here concerns positive real arguments, so the use of positive whole numbers is sufficient.
2. **TRUE.** Directly,

\[
\mu^k=1
\iff \frac{kL}{\lambda}\in\mathbb Z_{>0}
\iff \lambda=\frac{kL}{j},\quad j\in\mathbb Z_{>0}.
\]

Taking the union over all positive \(k\) gives

\[
\{\lambda:\exists k\ge1,\ \mu^k=1\}
=L\mathbb Q_{>0}.
\]

The one-trip subset is exactly \(\{L/j:j\ge1\}\). It has maximum \(L\). The multiple-trip set is unbounded above and is countable and dense in the positive real line.

   A stronger exact result concerns the least period. If

\[
\frac{\lambda}{L}=\frac pq,\qquad
p,q\in\mathbb Z_{>0},\quad \gcd(p,q)=1,
\]

then

\[
\mu^k=1\iff p\mid k.
\]

The least positive return count is therefore \(p\).

3. **AGREES** with the mathematical possibility of additional wavelengths, conditional on M19a and the allowance of multitrip closure.

   **Printed DIFFERENCE — false.** The assertion that a part with such a wavelength is stable **only** together with a second part of conjugate factor fails.

   **Counterexample class.** Every wavelength \(L/j\) already gives \(\mu=1\). Every nonzero eigenvector with that factor is stable alone by M17b.

   **Smallest instance.** One-dimensional \(C=(1)\), \(\psi=1\), and \(\lambda=L\). Then \(P\psi=\psi\ne0\), with no second part.

   For a single eigenvector with a nontrivial root of unity, instability alone does follow from M17b. M18 proves that conjugate pairing suffices and is necessary within the stated product-eigenvector construction. It does not establish that every possible stable construction must have that form.

   The printed line also omits the restriction imposed by a fixed trip table’s actual spectrum. A finite fixed table need not realize every root of unity.
4. **UNCARRIED.** Prior historical knowledge, the assertion of importance, physical availability of the entire rational set, and universal necessity of a second conjugate part.

---

# A. Hidden premises

The following list distinguishes mathematical domain requirements, additional model assumptions and conclusions that were used beyond their proved scope.

| Item | Hidden or insufficiently stated premise | What depends on it |
|---|---|---|
| M1 | Step indices and coordinate labels are disjoint as sets | Literal final assertion of M1 |
| M3e | Phase angles are real | Equal-size cosine identity |
| M6 | Direction memory is necessary or minimal | S6’s “has to,” beyond the construction |
| M7a–M7b | Positive integer repetition count, with a separate zero case if needed | Definition of the repeated path |
| M7c, M7e, M17b | Integer averaging count | Finite sums and divisibility assertions |
| M7e | Nonempty index set for the displayed maximum definition | Definition of operator norm |
| M8a | A numerical coordinate function has been chosen when values exist | Particular numerical coordinate assignments |
| M9.0–M9a | Real time increment and fixed generator in the exponential specialization | Cosine and exponential interpretation |
| M9a | The additional spectral argument concerning preservation of total | Necessity of the \(\pm1\) spectrum |
| M9c | A relationship between trip operator, forward operator and wave family | Claims of independence between meanings of standing |
| M10c | The intended Level 1 time block, at least two steps and supplied phase-only entries | The numerical calculation |
| M10d | Unrestricted ordered place histories with the signed coordinate agreeing with row order | Identification of monotonicity with zero turns |
| M11c | The time coordinate has the same step signs as changes in \(j\) | Equality of sign changes and M4 turn counts |
| M11c | Magnitudes determine complex phases | Claimed recovery from return size, false |
| M11c | The scalar time-profile map is injective in \(\tau\) | Claimed recovery from the whole profile, false |
| M12a | Real \(H\), plus real initial data for mirrored-time identification | Equality of conjugation with time reflection |
| M13a | Nonempty \(X\) for non-determination | Existence of two distinct waves with one real component |
| M13b | An angular convention or phase modulo \(2\pi\) | Numerical uniqueness of the phase |
| M13c | \(H(x,x+h)=-\hbar^2/(2mh)\) | Identification of the two current formulas |
| M13c | Unit wave norm or division by the common norm | Interpretation as normalized odds flow |
| M14 | Positive wavelength, supplied action expression and fixed longitudinal geometry | Experimental and common-phase interpretation |
| M15a | A relationship between the positive kernel and equal individual path sizes | Path interpretation of the integral |
| M15b | A relationship between the oscillatory kernel and the tested finite formula | Experimental and path interpretation |
| M16a | The backward map is the actual inverse without additional scalar weights | Identity trip |
| M16b DIFFERENCE | At least one allowed and one excluded spectral component | Nontrivial selection |
| M17a | Stability is to mean survival of a nonzero fixed projection | Identification of S17 with this definition |
| M18 DIFFERENCE | Every multitrip wave is a single eigenvector | Claim of instability when alone, false |
| M18–M19b | Availability of factor spectra and the product-table construction | Realization of the paired examples |
| M19a | A closed direction of specified length and the exponential wavelength relation | All wavelength conclusions |
| M19b DIFFERENCE | Exclusion of one-trip wavelengths and universal necessity of tensor-product pairing | Claimed necessity of a second part, false |

The finite spectral theorem, complex conjugation identities, elementary counting identities, gamma integral and oscillatory integration identities are mathematical tools. They introduce no additional physical law.

---

# B. Generality and approximations

## B1. Results established in the general finite setting

The following conclusions genuinely hold without a specified number of points, steps or coordinates, subject to the domains stated in the items.

- M3c’s path-sum composition.
- M3e’s pair expansion.
- M6’s direction-memory construction, including its product extension.
- M7b’s repetition product.
- M7c’s unit-circle sum and bound.
- M7e’s finite unitary averaging result.
- M8a’s localized initial wave.
- M9.0–M9c within the given matrix hypotheses.
- M10b’s finite recursion.
- M12a–M12c within their respective solution domains.
- M16a–M16b’s trip identities.
- M17b’s eigenvector classification.
- M18’s tensor-product eigenvector result.
- M19b’s arithmetic characterization of closure.

## B2. Special cases or conditional constructions

| Item | Restriction and consequence |
|---|---|
| M2c | Level 1 support only. It does not classify general \(U\). |
| M3f, M10d, M10e | One reported grid, five steps and a designated start. The general counting formula is given under M10d. |
| M5a | One constant factor per coordinate, independent of point and direction. |
| M6 | One active coordinate in the principal proof. The product extension is valid for arbitrary finite coordinate sets. |
| M7c | Unit-modulus factors and repetitions of a fixed contribution. |
| M7e | Unitary trip tables and normalized averages. |
| M9a | Symmetric unitary forward table and equal-sign pairing of two monotone time histories. |
| M10c | Two steps, a real row coordinate and a numerical calculation at one endpoint. |
| M11c | A particular two-way table, inverse place operator, equal weights, unit time increments and place-independent turn factor. |
| M12b–M12c | Recovery on specified solution spaces, with the indicated inverses available. |
| M13c | A one-dimensional row and a specified expression for neighbour flow. |
| M14 | A straight segment with positive longitudinal increment. Application to whole paths requires summation. |
| M15a–M15b | Two particular continuum kernels. No finite-to-continuum derivation is supplied. |
| M16a–M16b | Two specified backward-step choices. They do not exhaust possible trip tables. |
| M17b | Individual eigenvectors. A general wave can contain several spectral components. |
| M18 | Product trip operator and product eigenvector. |
| M19b | The exponential wavelength relation of M19a. Arithmetic availability does not imply spectral availability for a fixed table. |

## B3. Exactness and approximations

**M10c is what it claims to be.** Its illustrative sum is exact for the stated numerical inputs and the specified phase table. Both six-decimal displays are correctly rounded. The higher-precision digits also check. No experimental data are reconstructed by that calculation.

**M14 is what it claims to be.** The inequality is exact for every real transverse separation and positive longitudinal separation. The quadratic expression approximates excess length, and the residual has the stated exact bound. Its numerical bound is correct at every printed digit. The coefficient \(1/8\) is optimal.

**M15a and M15b are exact integral evaluations.** The first has the general dimensional dependence \(r^{2-d}\). The second converges as an ordinary improper integral exactly for \(2<d<4\). Neither result depends on an approximation.

**M7c and M7e give bounds and limits.** Their finite sums generally retain nonzero nonfixed contributions. Replacing an upper bound with an exact rate or replacing convergence with exact finite cancellation would strengthen the result beyond the mathematics.

**M3f and M10e report empirical agreement.** The supplied percentages retain their printed precision. They cannot be converted into exact equality or independently reconstructed measurement uncertainties from this message.

---

# C. Consistency

## C1. Direct contradictions and invalid cross-item conclusions

| Items | Finding |
|---|---|
| M2b and M2c | Incompatible when applied simultaneously to Level 1 with \(t\). This incompatibility is explicitly acknowledged. |
| M5b DIFFERENCE and M11c | Both claim general determination of the turn factor from the time-level shares. The \(N=3\) polynomial admits identical profiles for distinct factors. |
| M7a and M7c | The repetition definition omits the zero-repetition case used in the cycle sum’s path interpretation. The scalar geometric sum remains well defined. |
| M9a and S9 | Equal magnitudes alone do not give the real symmetric sum. M9a correctly exposes the missing phase condition. |
| M9c and S9 | Forward-only standing waves exist exactly on the \(V^2\)-fixed subspace. S9’s universal “never” fails. |
| M10d and S10 | The number of turning paths is mathematically counted. Its classification as an observation is unsupported. |
| M11c and M16a | The weighted one-step maps in M11c compose to \(I/4\). M16a’s unweighted inverse trip composes to \(I\). These are distinct calculations requiring explicit separation. |
| M12a and the M12 DIFFERENCE | M12a correctly says symmetry is unnecessary. The DIFFERENCE describes symmetry as a condition the mathematics needs without separating the continuum and discrete arguments. |
| M12a and S12 | A real \(\phi\) can be odd in time. Conjugation also need not be reflection for complex initial data. |
| M13c and its own general-current clause | Arbitrary common nearest-neighbour strength does not produce the defined \(j\). The two expressions coincide only at the derived strength. |
| M16b and its DIFFERENCE | The spectral condition can admit every vector. A proper selection is not guaranteed. |
| M17a and the M18 DIFFERENCE | A periodic vector with a nonzero fixed component is stable even if it does not return after one trip. |
| M17b and the M19 DIFFERENCE | One-trip eigenvectors are stable alone. The asserted universal necessity of a second conjugate part contradicts M17b. |
| M18 and the M19 DIFFERENCE | M18 proves a conditional product construction. The DIFFERENCE treats it as an unrestricted necessity. |

## C2. Distinctions that prevent actual contradictions

- **M7d and M9b** define different predicates. One applies to a vector and trip operator, the other to an entire integer-indexed family. A comparison requires a specified connection between them.
- **M7d and M17a** define different conditions. For a nonzero wave, \(C\psi=\psi\) implies stability, but stability allows additional nonfixed components. The zero vector is standing under M7d and fails stability under M17a.
- **M16a and M16b** use different backward steps. Their different conclusions follow from those different mathematical choices.
- **M17b and M18** are consistent. A factor eigenvector can have zero fixed projection by itself while its product with a conjugate-factor eigenvector is fixed.
- **M19b and M17b** distinguish finite-period closure from stability of an individual eigenvector. An eigenvector having least period greater than one has zero fixed projection.
- **M15a and M15b** give two distinct kernels with the same three-dimensional radial exponent. This does not make their kernels, convergence properties or path interpretations identical.

## C3. Label inconsistencies

| Item | Label issue |
|---|---|
| M1 | DEFINITION includes a correct counting theorem and an unsupported literal disjointness assertion. |
| M3f | OBSERVED includes postulates, reconstructed quantities, computed products and comparisons alongside directly registered readings. |
| M5a | DEFINITION includes a correct specialization claim. |
| M5b | NOT FIXED includes claims about measured-table interpretation and identifiability that require separate mathematical justification. |
| M7a | DEFINITIONS leaves zero repetitions incomplete if the later cycle interpretation includes them. |
| M8 | DEFINITION names a source point and its wave. It does not derive a collapse mechanism or numerical dimension. |
| M9a | MATHEMATICS includes a correct additional spectral claim without its required argument. |
| M10e | OBSERVED includes calculated path counts and a reported comparison. |
| M11c | MATHEMATICS includes false identification conclusions following a correct factorization. |
| M13a | MATHEMATICS includes a universal non-determination clause requiring nonempty \(X\). |
| M13c | MATHEMATICS includes a definition of current and a false general identification with common-strength tables. |
| M14 | MATHEMATICS contains an exact inequality together with an externally attributed experimental action formula. |
| M15a | MATHEMATICS includes “equal positive sizes” without establishing the path interpretation of its integrand. |
| M15b | MATHEMATICS gives the correct convergence interval but omits the necessity argument at the oscillatory endpoint. |
| M17a | DEFINITION includes a correct equivalence theorem following from M7e. |
| M19a | DEFINITION introduces a substantive wavelength-to-trip-factor relation that is not derived from section 0. |

The most consequential result for the newly added section 4 is that **all five of its MATHEMATICS items are true**. The errors occur in the attached interpretations of M16b, M18 and M19b. In particular, M18’s conjugate pairing is valid, M19b’s positive-rational wavelength set is exact, and neither establishes the unrestricted necessity claimed in the final DIFFERENCE.

**49 items checked — 25 TRUE, 3 FALSE, 2 TRUE BUT THE PROOF HAS A GAP, 19 items carrying other labels.**