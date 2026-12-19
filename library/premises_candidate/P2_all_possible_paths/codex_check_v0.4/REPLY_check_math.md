# Mathematical audit of Premise 2, version 0.4

I checked all 49 numbered items, including the 30 labelled MATHEMATICS. I used only the supplied document.

The principal findings are:

- **M11c contains a correct factorization and an overgeneralized conclusion.** At fixed path length, removing turning paths can remove the entire wave at an intermediate value of \(t\).
- **M12a, M13a, M13c and M17b contain true statements for which the printed proofs omit steps.**
- The arithmetic in M3f, M10c and M10d checks out. The numerical bound in M14 also checks out, and its decimal expansion terminates.
- Both continuum integrals in M15 are correct. The connection between either integral and the finite path sum remains unproved in this document.
- Several DIFFERENCE lines still contain claims stronger than their associated mathematics.

I count ordinary algebraic substitutions, standard mathematical identities and direct applications of previously proved results as valid proof steps. I distinguish a missing definition from a false theorem, and a missing proof from a false conclusion.

For items carrying other labels, the second answer is **N/A**, followed by any mathematical or evidential finding relevant to that label.

## Preliminary audit of section 0

The setting itself contains the following points that affect later items.

1. The condition for a coordinate to have values is correct. Necessity follows by telescoping. For sufficiency, fix \(o\in\Omega\) and put \(c_i(a)=\delta_i(a,o)\). The triangle identity gives
   \[
   \delta_i(b,a)=\delta_i(b,o)-\delta_i(a,o)=c_i(b)-c_i(a).
   \]
   The values are determined up to an additive constant.

2. The setting permits \(\iota=\varnothing\). Statements referring to a particular coordinate require that coordinate to exist.

3. Level 1 requires \(X\ne\varnothing\) through the requirement that \(\Omega\ne\varnothing\). It also requires \(M\) to be a nonnegative integer.

4. Level 2 does not require the four coordinates to have values or to distinguish points. Level 3 does not require the coordinate values to distinguish event–internal-point pairs.

5. A path is allowed even when one or more of its step-table entries are zero. This distinction matters in M6 and M11c.

6. The statement that every set is finite cannot literally apply to the later uses of \(\mathbb R\), \(\mathbb C\), \(\mathbb Z\), continuum integrals and infinite families. The finite point sets and coordinate sets remain well defined.

7. Neither a norm for vectors nor an inner product is explicitly specified. The matrix results involving unitarity and orthogonal projections use the ordinary complex Euclidean inner product.

---

# 1. The five lines

## M1 — DEFINITION

1. **WELL FORMED?** The path, its endpoints and its steps are defined for every \(n\geq0\). There is a qualification concerning the assertion that \(k\) is not one of the coordinates. Section 0 permits an arbitrary finite index set \(\iota\), including one containing the integer \(k\).

2. **TRUE?** N/A. The cardinality assertion is correct:
   \[
   |\operatorname{Path}_n|=|\Omega|^{n+1}.
   \]
   Literal set nonmembership \(k\notin\iota\) does not follow. For instance, \(\iota=\{1\}\) and \(n=1\).

3. **AGREES.** The distinction between the path index and a coordinate is meaningful as a distinction between their roles. Literal disjointness is an additional claim.

4. **UNCARRIED WORDS.** None in S1.

## M2a — DEFINITIONS

1. **WELL FORMED?** YES. A zero signed step is neither up nor down. The definitions cover that case.

2. **TRUE?** N/A. A zero table is forward only in every coordinate by vacuous implication. It goes both ways in none.

3. **M SAYS LESS.** It defines the expressions used in S2 without asserting that either direction occurs.

4. **UNCARRIED WORDS.** “A step may go either way in every coordinate, t included.”

## M2b — MODEL PREMISE

1. **WELL FORMED?** YES when \(t\in\iota\), as required by section 0.

2. **TRUE?** N/A. This is a substantive restriction on \(U\) and the signed steps. It cannot be satisfied in a coordinate for which all signed steps are zero.

3. **AGREES**, if S2 means that each coordinate separately admits both signs among steps with nonzero entries.

   **Additional distinction.** M2b does not establish that every combination of coordinate signs occurs in one step.

   For example, two coordinates can have identical signed-step functions. Both can admit both signs while no step increases one and decreases the other.

4. **UNCARRIED WORDS.** Any reading of “either way in every coordinate” that requires independent choices of direction within the same step.

## M2c — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** Every nonzero Level 1 entry has \(k'=k+1\), giving
   \[
   \delta_t=t_{k+1}-t_k>0.
   \]
   This remains true for \(M=0\) and for zero tables. Neither case supplies a negative step.

3. **M SAYS SOMETHING ELSE.** It identifies a restriction of Level 1 that conflicts with S2.

   The final sentence establishes a departure in \(t\). It does not establish that every other coordinate in every Level 1 instance satisfies M2b.

4. **UNCARRIED WORDS.** S2's assertion of two-way motion in every coordinate is not derived here.

## M3a — DEFINITION

1. **WELL FORMED?** YES, including the empty product.

2. **TRUE?** N/A.

3. **AGREES.** The path contribution is exactly the product of its step contributions.

4. **UNCARRIED WORDS.** “As in the tested formula” requires the separate identification in M3f.

## M3b — DEFINITION

1. **WELL FORMED?** YES. Section 0 explicitly preserves multiplicities in path sums. A sum over an empty family has value zero.

2. **TRUE?** N/A.

3. **M SAYS MORE.** S3 concerns the contribution of one path. M3b additionally defines the sum over all paths of a prescribed length and prescribed endpoints.

4. **UNCARRIED WORDS.** The product statement is supplied by M3a. The experimental identification is supplied by M3f.

## M3c — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** The zero-step case gives the identity matrix. Every path of \(n+1\) steps has exactly one penultimate point and exactly one initial segment of \(n\) steps. Consequently,
   \[
   G_{n+1}(b,a)=\sum_m U(b,m)G_n(m,a).
   \]
   The induction is complete. Repeated visits, zero entries and equal numerical contributions introduce no exceptions.

3. **M SAYS MORE.** It establishes an exact equivalence between the full fixed-length path sum and matrix powers.

4. **UNCARRIED WORDS.** The experimental identification.

## M3d — DEFINITION

1. **WELL FORMED?** YES on the stated domain \(Z_n(a)>0\). No probability is defined when the entire column is zero.

2. **TRUE?** N/A. On its domain,
   \[
   P_n(b\mid a)\geq0,\qquad \sum_bP_n(b\mid a)=1.
   \]

3. **M SAYS MORE.** It introduces a normalized squared magnitude, which S3 does not mention.

4. **UNCARRIED WORDS.** The particular experimental use of this normalization.

## M3e — MATHEMATICS

1. **WELL FORMED?** YES, with \(\theta_j\) understood as real phases.

2. **TRUE.** The double sum splits into the diagonal and conjugate off-diagonal pairs. For equal magnitudes,
   \[
   z_j\overline{z_l}=A^2e^{i(\theta_j-\theta_l)}.
   \]
   The result also holds for \(J=\varnothing\), one-element families and \(A=0\).

   The equal-magnitude hypothesis is unnecessary for the first identity. It is used in the second.

3. **M SAYS MORE.** It establishes the single-term and pair-term expansion of the squared path sum.

4. **UNCARRIED WORDS.** The experimental identification and the assertion that individual path contributions are products.

## M3f — OBSERVED

1. **WELL FORMED?** The equations can be compared with the supplied definitions. The source's fidelity, error, scatter and pointer reconstruction procedures are not mathematically defined in this document.

2. **TRUE?** N/A. The requested arithmetic is correct.

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | \(17^4\) | 83,521 | 83,521 |
   | \(17^5\) | 1,419,857 | 1,419,857 |

   With both endpoints fixed, a five-step path has four free intermediate places. With only the starting point fixed, it has five free places.

   The identification of equation (2) with M3d requires the normalization qualification already printed. No numerical comparison of the reported experimental percentages is possible from the supplied information alone.

   The quantities described include instrument readings, reconstructed step entries, calculated products, postulates and reported comparisons. Those categories are distinct.

3. **M SAYS MORE.** It supplies a specific experimental identification, two reported postulates and several numerical comparisons.

   **Additional difference.** The tested formula is a particular Level 1 instance. The general M3a permits arbitrary complex step tables.

4. **UNCARRIED WORDS.** No additional mathematical clause in S3. Independent verification of the source's experimental claims is outside the supplied evidence.

## M4 — DEFINITION

1. **WELL FORMED?** YES. For \(r=0\) or \(r=1\), the set of adjacent nonzero-sign pairs is empty and the turn count is zero.

2. **TRUE?** N/A.

3. **M SAYS SOMETHING ELSE.** The reference step is the most recent earlier nonzero step in the same coordinate.

   **DIFFERENCE — Correct.** The sign sequence \(+,0,-\) distinguishes the two meanings.

   **Missed difference.** The mathematics counts turns separately in each coordinate. A single step can contribute more than one coordinate turn.

4. **UNCARRIED WORDS.** “The step before it,” when read as the immediately preceding step regardless of its signed displacement.

## M5a — DEFINITION

1. **WELL FORMED?** YES. For \(\tau_i=0\), the phase is nonunique and the convention \(0^0=1\) makes the product well defined. An empty coordinate product equals one.

2. **TRUE?** N/A. The specialization \(\tau_i=1\) gives precisely M3a and M3b.

3. **M SAYS LESS.** It specifies how turn factors enter the product without deriving their values.

   **Additional difference.** A separate complex number is supplied for each coordinate. A step turning in several coordinates receives the product of their factors.

4. **UNCARRIED WORDS.** “That is the number you say we can fix from the Schrödinger wave.”

## M5b — NOT FIXED

1. **WELL FORMED?** The parameters are defined. The statement about what is contained in measured \(K\) requires a distinction between a step entry and an effect dependent on previous steps.

2. **TRUE?** N/A. The specialization to \(\tau_i=1\) is exact. The presence of a separate history-dependent turn effect inside a table indexed only by two places does not follow from that specialization.

   In Level 1, every contributing path has \(\mathrm{turns}_t=0\). Its contribution is therefore independent of \(\tau_t\) for **every** complex value of \(\tau_t\).

3. **M SAYS SOMETHING ELSE.** S5 asserts fixability. M5b records the absence of a determination.

   **DIFFERENCE — Partly correct.**

   - Correct that the measured-table representation with \(\tau=1\) does not establish uniqueness.
   - Correct that M11c's spatial factor, considered up to a nonzero scalar, does not determine \(\tau_t\).
   - Incorrect that the wave's share over the steps of \(t\) generally determines it. M11c itself supplies the counterexample \(N=3,\ \tau=0,-2\).
   - The first assertion that no mathematics in the file carries fixability for any coordinate overlooks M11c's conditional determination at \(N=2\).
   - The measured tables do not by themselves establish the claimed absorption of a history-dependent factor.

4. **UNCARRIED WORDS.** General determination of the turn factors from the Schrödinger wave and the attribution “you say.”

## M6 — MATHEMATICS

1. **WELL FORMED?** YES. The three memory states, update, indicator and weight are defined, including the first move, a resting step and a zero turn factor.

2. **TRUE.** For every ordinary path there is exactly one lift satisfying the update at every step. Every other lift has a zero indicator somewhere.

   Along the consistent lift,
   \[
   \prod_{k=1}^nW_k
   =\phi_U[\gamma]\tau^{\mathrm{turns}_i(\gamma)}.
   \]
   Summing over the final memory state gives the stated identity. At \(n=0\), the only possible final memory state with nonzero identity entry is \(\varnothing\).

   The proof's uniqueness statement applies to update-consistent lifts. Inconsistent lifts remain members of the unrestricted path set and contribute zero.

3. **M SAYS MORE.** It gives an explicit three-state construction and composition identity.

   **DIFFERENCE — Correct, with two omissions.**

   - The product construction for several coordinates is valid. For \(d\) tracked coordinates it supplies \(3^d\) memory states, without claiming all are reachable.
   - The theorem proves sufficiency of the memory construction. It does not prove that every representation must carry direction.
   - When every turn factor is one, M3c already gives composition on \(\Omega\) alone.
   - After a resting step, a \(+\) or \(-\) state records the last movement. The current step need not be moving.

4. **UNCARRIED WORDS.** “Has to carry its direction,” as a necessity claim, and any claim that exactly two parts always suffice.

## M7a — DEFINITIONS

1. **WELL FORMED?** The repetition count is not explicitly given a domain. For positive integer \(r\), the overlapping endpoint assignments agree because the path is closed. For \(r=0\), the displayed assignment specifies no value at the single point of \(\operatorname{Path}_0\).

2. **TRUE?** N/A. The zero-repetition path is underdefined when \(|\Omega|>1\).

3. **M SAYS LESS.** It defines closed paths and unit-product closure without proving anything about cancellation or standing waves.

4. **UNCARRIED WORDS.** The cancellation assertion, survival assertion, absence of an additional condition and attribution to the article.

## M7b — MATHEMATICS

1. **WELL FORMED?** The zero-repetition issue in M7a carries over. For positive integer \(r\), YES.

2. **TRUE.** The product is \(z^r\) by exact block factorization. For zero repetitions every zero-step path has product \(1=z^0\), even though M7a fails to select its base point uniquely.

   This formula does not require \(|z|=1\).

3. **M SAYS LESS.** It establishes the repeated product without establishing cancellation.

4. **UNCARRIED WORDS.** Cancellation, survival, absence of an additional condition and the article attribution.

## M7c — MATHEMATICS

1. **WELL FORMED?** YES, with \(R\) a positive integer as indicated by the finite indexed sum.

2. **TRUE.** For \(z\ne1\),
   \[
   (1-z)S_R(z)=1-z^R.
   \]
   Unit modulus gives \(|1-z^R|\leq2\). The exact zero condition is
   \[
   S_R(z)=0\iff z^R=1,\quad z\ne1.
   \]
   For example, the document's \(R=2,z=-1\) gives \(1-1=0\).

   The stronger exact magnitude formula for \(z=e^{i\theta}\ne1\) is
   \[
   |S_R(z)|=\frac{|\sin(R\theta/2)|}{|\sin(\theta/2)|}.
   \]

3. **M SAYS LESS.** It proves a bounded unnormalized sum and a vanishing normalized sum for one fixed unit-modulus factor.

4. **UNCARRIED WORDS.** General cancellation of all paths that do not close in step, and survival of only standing waves in the unrestricted path sum.

## M7d — DEFINITION

1. **WELL FORMED?** YES. The vector belongs to the complex vector space indexed by the matrix's finite index set.

2. **TRUE?** N/A.

3. **M SAYS LESS.** It assigns one precise meaning to standing without establishing that the path sum selects it.

4. **UNCARRIED WORDS.** The selection and cancellation assertions.

## M7e — MATHEMATICS

1. **WELL FORMED?** For a nonempty finite index set, YES. On an empty index set the printed maximum over unit vectors is undefined because there are no unit vectors. The zero-dimensional operator norm requires a separate convention.

2. **TRUE.** For the stated unitary trip table, the spectral decomposition gives
   \[
   E_R=\sum_{\mu\ne1}\frac{S_R(\mu)}R P_\mu.
   \]
   Orthogonality gives the stronger equality
   \[
   \|E_R\|=\max_{\mu\ne1}\frac{|S_R(\mu)|}{R}
   \leq\frac2{Rg}
   \]
   when a nonunit eigenvalue in the sense \(\mu\ne1\) exists. If \(1\) is the only eigenvalue, unitarity gives \(C=I\) and \(E_R=0\).

3. **M SAYS LESS.** The result concerns normalized averages of repeated applications of a unitary trip table.

   **DIFFERENCE — Partly correct.**

   - Correct about the exact finite-\(R\) zero condition.
   - Correct about the possible additional turns where repetitions join.
   - Correct that M7e assumes unitarity.
   - Correct that the limiting projection has range \(\{\psi:C\psi=\psi\}\).
   - The expression \(2/(R|1-z|)\) is an upper bound. It is not an exact rate or an asymptotic equality.
   - “Share of the total” has no defined denominator here. The proved scalar denominator is \(R\).
   - The projection is the limit of the normalized averages. For finite \(R\), nonstanding components generally remain.
   - M7a–M7c concern repetitions of one closed path. M7e concerns eigencomponents of a trip table. No equivalence between these decompositions is proved.
   - Unitarity is sufficient for the displayed theorem. It is not necessary for all forms of convergence to a fixed-point projection.
   - No derivation identifies the unrestricted sum over paths with this repeated-trip average.
   - The reference to steps 4 and 5 of the article has no mathematical support in the supplied material.

4. **UNCARRIED WORDS.** “What the sum leaves” for the unrestricted path sum, “not an extra condition on paths,” the article attribution and unrestricted exact cancellation over cycles.

## M8 — DEFINITION

1. **WELL FORMED?** YES, given the turn factors in M5a.

2. **TRUE?** N/A.

3. **M SAYS MORE.** It defines both a collapse point and the later complex wave from that point.

4. **UNCARRIED WORDS.** The particular numbers four and sixteen do not follow from the general definition.

## M8a — MATHEMATICS

1. **WELL FORMED?** YES, with the section 0 qualification concerning coordinates that have values.

2. **TRUE.** A zero-step path from \(o\) to \(b\) exists exactly when \(b=o\). It has no turns and contribution
   \[
   1\prod_{i\in\iota}\tau_i^0=1.
   \]
   Thus
   \[
   \psi_0^o(b)=\mathbf1_{\{b=o\}}.
   \]
   The argument works for every number of coordinates.

3. **M SAYS SOMETHING ELSE.** The mathematics establishes one point of \(\Omega\) and the initial wave concentrated on it.

   **Missing DIFFERENCE.** A point need not be uniquely specified by its numerical coordinates. Distinct points can have identical values in every coordinate that has values. The mathematics also permits coordinates without values.

   Sixteen is an admissible coordinate count and is not selected by the derivation.

4. **UNCARRIED WORDS.** Any implication that the mathematics requires sixteen coordinates or that every point is uniquely represented by sixteen numerical values.

---

# 2. What the mathematics says

## M9.0 — MATHEMATICS

1. **WELL FORMED?** YES. The unitary and symmetric hypotheses are supplied at the beginning of section 2. The exponential example uses a real time increment.

2. **TRUE.** Symmetry gives
   \[
   V^{-1}=V^\dagger=\overline V.
   \]
   Multiplication gives
   \[
   I=C^2+S^2+i(SC-CS),
   \]
   hence both claimed identities.

   The exponential example is correct. A real symmetric \(H\) makes \(-iH\varepsilon/\hbar\) skew-Hermitian and symmetric, so its exponential is unitary and symmetric.

3. **M SAYS LESS.** It establishes the matrix identities used in S9's subsequent mathematics.

4. **UNCARRIED WORDS.** The conclusions about a standing wave and the impossibility claimed for option A.

## M9a — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** The conjugation identity proves the real-part formula for every nonnegative integer \(n\). The exponential specialization follows directly from the matrix exponential identity for powers of the same matrix.

   The additional norm-preservation equivalence is also correct. At \(n=1\), norm preservation requires \(C^2=I\), giving \(S^2=0\). Since \(S\) is real symmetric,
   \[
   \|Sv\|^2=v^\dagger S^2v=0
   \]
   for every \(v\). Hence \(S=0\), and the converse follows from the printed argument.

   The printed example \(V=iI\) gives \(\operatorname{Re}V=0\) exactly.

   A stronger fixed-\(n\) result is
   \[
   (\operatorname{Re}V^n)^\dagger\operatorname{Re}V^n=I
   \iff V^{2n}=I.
   \]

3. **M SAYS LESS.** The cosine formula requires the specified exponential table. The real average requires the same-sign coefficients and inverse backward table.

   **Additional difference.** An arbitrary forward-only Level 1 evolution need not be unitary or equal to the displayed exponential.

4. **UNCARRIED WORDS.** The general implication from forward-only motion to a pure rotation, the implication from equal size alone to a real table, and the conclusion about option A.

## M9b — DEFINITION

1. **WELL FORMED?** YES.

2. **TRUE?** N/A.

3. **M SAYS SOMETHING ELSE.** Standing is defined as temporal evenness about a specified step. The definition does not require real values.

4. **UNCARRIED WORDS.** The identification of being real with being standing, and the claimed exclusion of option A.

## M9c — MATHEMATICS

1. **WELL FORMED?** YES. Negative powers exist because \(V\) is invertible.

2. **TRUE.** Equality at \(n=1\) gives
   \[
   V\psi_0=V^{-1}\psi_0\iff V^2\psi_0=\psi_0.
   \]
   This implies the corresponding identity for all positive and negative integers. The two-way family is even by exchange of its two terms. The realness assertion follows from M9a.

   The forward-only standing criterion requires only invertibility. The temporal evenness of the two-way family also requires only invertibility.

3. **M SAYS SOMETHING ELSE.** The word “never” is contradicted by the exact criterion.

   **DIFFERENCE — Partly correct.**

   - Correct about the forward-only exception.
   - Correct that the two-way construction does not sum paths with arbitrary turns.
   - Correct that M7d and M9b impose different mathematical conditions.
   - The two terms are generally two directional evolution operators, each of which can itself contain many spatial paths. Calling them two paths is inaccurate in the full point space.
   - “Real” applies to the output for real initial data. A complex initial vector need not yield a real wave.
   - The two standing conditions require an explicit relationship between \(C\), \(V\) and the family before an implication can be assessed. When \(C=V^2\) and the family is forward-only, M9c proves their equivalence.

4. **UNCARRIED WORDS.** “Option A can never give a standing wave in t,” together with any unrestricted identification of a real wave and a standing wave.

## M10a — DEFINITION

1. **WELL FORMED?** YES. For \(M=0\), no recurrence equations are required.

2. **TRUE?** N/A. Given the matrices and \(\psi_0\), the recurrence determines a unique family.

3. **AGREES** with the first mathematical clause of S10.

   **Additional difference.** This is the specified finite-form definition. No differential equation is needed for it.

4. **UNCARRIED WORDS.** The path expansion, turn-back statement, counts and camera comparison.

## M10b — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** Iterating M10a gives
   \[
   \psi_M=K_MK_{M-1}\cdots K_1\psi_0.
   \]
   M3c identifies the relevant Level 1 block of \(U^M\) with that product. Every other time sequence has a zero step factor. For \(M=0\), both sides give \(\psi_0(b)\).

3. **AGREES** with the full-path-sum clause of S10.

   It includes paths having turns whenever such paths exist. It does not establish that their combined contribution is nonzero for every table.

4. **UNCARRIED WORDS.** The numerical counts and the experimental comparison.

## M10c — MATHEMATICS

1. **WELL FORMED?** The formula requires two available time steps, the ordinary real coordinate on \(X\), and the abbreviation \(G_2(b,a)\) for the Level 1 block with times \(0,2\). These are implicit in the calculation.

2. **TRUE.** For real \(a,b,m\),
   \[
   (m-a)(b-m)<0
   \iff m<\min(a,b)\ \text{or}\ m>\max(a,b).
   \]
   The two indexed families partition the full sum. The equality criterion follows exactly.

   The result is a statement of nonidentity in general. Particular tables can have zero omitted sum through zero entries or cancellation.

   **Independent numerical calculation**

   The grid spacing is exactly
   \[
   h=\frac{97.44}{16}\,\mu\mathrm m
   =6.09\,\mu\mathrm m
   =6090\,\mathrm{nm}.
   \]
   Consequently,
   \[
   \frac{h^2}{\lambda\Delta z}
   =\frac{6090^2}{795\cdot15000000}
   =\frac{41209}{13250000}.
   \]

   For the middle starting and ending point, every noncentral intermediate point produces a turn. The two equal contributions from opposite displacements give

   \[
   G_2=1+2\sum_{k=1}^{8}
   \exp\left(\frac{2\pi i\,41209k^2}{13250000}\right).
   \]

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Phase coefficient | \(41209/13250000\) | \(41209/13250000\) |
   | \(G_2^{\rm no\ turn}\) | \(1\) | \(1\) |
   | \(|G_2|\) | \(15.563771245134490866353006920421\ldots\) | \(15.563771245134490866353006920421867228478313182\ldots\) |
   | \(1/|G_2|^2\) | \(0.004128291183523986138995590086\ldots\) | \(0.004128291183523986138995590086680623227996313\ldots\) |
   | \(|G_2|\), six decimal places | \(15.563771\) | \(15.563771\) |
   | \(1/|G_2|^2\), six decimal places | \(0.004128\) | \(0.004128\) |

   The longer independent entries show 45 decimal places, truncated. I checked those digits using rational bounds for \(\pi\), exact rational Taylor sums through degree 64 and bounds on the omitted terms.

   **The calculation is what it claims to be.** It is a two-step calculation for one endpoint using the specified formula and parameters. The reciprocal squared magnitude is the ratio of the two unnormalized squared contributions in this example.

3. **M SAYS LESS.** It establishes the mathematical importance of turn-backs in general through a two-step identity and a particular calculation. It does not calculate the five-step experimental distribution with turns removed.

4. **UNCARRIED WORDS.** The five-step path counts, the camera comparison and the experimental date.

## M10d — MATHEMATICS

1. **WELL FORMED?** YES, with the row given its ordinary increasing real coordinate and all place sequences counted as paths.

2. **TRUE.** For \(2q+1\) ordered places, starting at the middle and taking \(n\) steps, a path with no turns is weakly increasing or weakly decreasing.

   Each direction permits \(q+1\) choices with repetition, giving
   \[
   \binom{q+n}{n}
   \]
   sequences. The constant sequence belongs to both families. Thus the general count is
   \[
   N_{\rm no\ turn}=2\binom{q+n}{n}-1,
   \]
   \[
   N_{\rm turn}=(2q+1)^n-2\binom{q+n}{n}+1.
   \]
   This includes \(n=0\) and \(q=0\).

   | Quantity | Document | Independent calculation |
   |---|---:|---:|
   | All paths | 1,419,857 | \(17^5=1,419,857\) |
   | One monotone direction | \(\binom{13}{5}\) | \(1,287\) |
   | No turns | 2,573 | \(2(1,287)-1=2,573\) |
   | At least one turn | 1,417,284 | \(1,419,857-2,573=1,417,284\) |

3. **AGREES** with the numerical clause of S10.

   **Additional difference.** The path counts follow by combinatorics. They are not instrument readings.

4. **UNCARRIED WORDS.** “By observation,” as applied to the path counts, the experimental date and the camera comparison.

## M10e — OBSERVED

1. **WELL FORMED?** The path count and sum are defined. No independent numerical criterion for “agrees” is supplied here.

2. **TRUE?** N/A. The arithmetic is correct:
   \[
   17^4=83,521,\qquad17\cdot83,521=1,419,857.
   \]
   The experimental comparison is reported through M3f.

3. **AGREES** with the camera-comparison clause, at the level of the supplied report.

   **DIFFERENCE — Partly correct.**

   - Correct that M10c is a calculation and does not report the five-step experimental result.
   - Correct that agreement with the full sum alone cannot determine whether a particular reduced sum also agrees.
   - The assertion that the experiment compared with the sum of squared sizes is not documented by the supplied M3f.
   - The assertion that the experiment did not perform a turn-excluding comparison is likewise not independently established by M3f.
   - S10 says “By mathematics,” rather than “Proved.”
   - The count is mathematical. The camera comparison is the reported observational component.
   - The designation “August” is not established by the supplied citation alone.

4. **UNCARRIED WORDS.** The experimental month and any implication that the camera registered individual path counts or separately established the necessity of the turning paths.

## M11a — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** M2c establishes forward-only support in \(t\). M10b establishes exactly the finite recurrence defined in M10a. No symmetry, unitarity or exponential representation is needed.

3. **AGREES** with the mathematical part of S11, using “never turns back” for paths with nonzero contributions.

4. **UNCARRIED WORDS.** Attribution of the additional assumption to a particular person.

## M11b — MODEL PREMISE

1. **WELL FORMED?** YES.

2. **TRUE?** N/A. M2b for \(t\) is an additional premise and is incompatible with Level 1's forward-only support.

3. **AGREES** with the identification of the two-way \(t\) condition as a model premise.

4. **UNCARRIED WORDS.** “Your,” as an assertion of provenance.

## M11c — MATHEMATICS

1. **WELL FORMED?** The displayed factorization is well formed for a nonnegative integer \(N\), integer \(j\) and the stated signed time coordinate. The count of changes uses \(1\leq k<N\).

   The subsequent expression “with and without turning back in \(t\)” does not specify whether the comparison preserves \(N\), changes the number of steps to \(|j|\), or compares normalized nonzero spatial profiles.

2. **FALSE as a complete item.** The factorization is correct. The unqualified conclusions about what can be seen or fixed at one step of \(t\) do not hold in every case of the stated setting.

   **The exact factorization**

   A path with nonzero step entries must have time increments \(s_k\in\{-1,1\}\). Every such sequence starting at zero stays within \([-N,N]\) for its first \(N\) steps.

   For a fixed sign sequence the spatial composition is
   \[
   2^{-N}V^{s_N}\cdots V^{s_1}
   =2^{-N}V^{\sum_ks_k}.
   \]
   Consequently,
   \[
   G_N^\tau((b,j),(a,0))
   =2^{-N}T_N(j;\tau)(V^j)(b,a).
   \]
   This includes \(N=0\), with \(T_0(0;\tau)=1\).

   **Printed proof gap.** Its opening sentence identifies every path with a sign sequence and places. Under M1 there are also paths whose time increments are zero or have magnitude greater than one. Their step products vanish. They must be discarded by that argument.

   **Counterexample class to the unrestricted comparison**

   Take every \(N\geq2\), every reachable interior time \(|j|<N\) of the appropriate parity, any invertible \(V\), and any positive real \(\tau\).

   Every sign sequence reaching that \(j\) contains both signs. Each has at least one change. Therefore
   \[
   T_N(j;0)=0,\qquad T_N(j;\tau)>0.
   \]
   At the same \(N\) and \(j\), the wave without turning paths is zero, while the full transfer matrix is nonzero.

   The spatial profile up to multiplication by a nonzero scalar is indeed \(V^j\) whenever the scalar is nonzero. A zero profile and a nonzero profile are distinguishable. The stated qualification about the full scalar being nonzero does not ensure that the no-turn scalar is nonzero.

   **Smallest concrete instance**

   \[
   X=\{a\},\qquad V=[1],\qquad N=2,\qquad j=0.
   \]
   The sequences \(+-\) and \(-+\) each have one change. Thus
   \[
   G_2^\tau((a,0),(a,0))=\frac{\tau}{2}.
   \]
   With \(\tau=1\), the value is \(1/2\). With all turning paths removed, it is zero.

   At this single time the zero profile also determines \(\tau=0\) uniquely, even without knowledge of a nonzero normalization. Thus the unrestricted assertion that dependence on place at one time cannot fix \(\tau\) has a zero-profile exception.

   **Further general exception**

   The scalar does not depend on \(\tau\) for every \(N,j\):
   \[
   T_N(N;\tau)=T_N(-N;\tau)=1\quad(N\geq1).
   \]
   Unreachable parity classes have \(T_N=0\) identically.

   **Independent recomputation**

   For \(N=2\),
   \[
   T_2(-2;\tau)=1,\quad T_2(0;\tau)=2\tau,\quad
   T_2(2;\tau)=1.
   \]

   | \(N\) | \(\tau\) | Document | Independent calculation |
   |---:|---:|---|---|
   | 2 | \(1\) | Return magnitude \(1/2\) | Return value \(1/2\) |
   | 2 | \(-1\) | Return magnitude \(1/2\) | Return value \(-1/2\) |

   For \(N=3\), the sequences to \(j=1\) are \(++-,+-+,-++\), with one, two and one changes respectively. Hence
   \[
   T_3(1;\tau)=T_3(-1;\tau)=2\tau+\tau^2.
   \]

   | \(j\) | Document, \(\tau=0,-2\) | Independent, \(\tau=0\) | Independent, \(\tau=-2\) |
   |---:|---|---|---|
   | \(-3\) | \(V^{-3}/8\) | \(V^{-3}/8\) | \(V^{-3}/8\) |
   | \(-1\) | \(0\) | \(0\) | \(0\) |
   | \(1\) | \(0\) | \(0\) | \(0\) |
   | \(3\) | \(V^3/8\) | \(V^3/8\) | \(V^3/8\) |

   All the printed numerical examples are correct.

3. **M SAYS MORE.** S11 identifies the difference between forward-only and two-way motion. M11c adds a particular weighted bidirectional construction and makes claims about identifying its turn factor.

   **DIFFERENCE — Incomplete.**

   - The three listed additional choices are genuine.
   - The factors \(1/2\) in both directions are another choice.
   - The fixed number \(N\) of elementary steps, unrestricted sign sequences within the reachable interval and integer time increments are additional specifications.
   - A backward step has operator \(V^{-1}/2\). Its product with the forward step is \(I/4\). The inverse relation applies to the spatial matrices before the factors \(1/2\).
   - The spatial-profile comparison needs the distinction between \(V^j\) and the fixed-\(N\) sum with turning paths excluded.
   - The assertion “None with S11” overlooks all the additional identifiability conclusions.

4. **UNCARRIED WORDS.** The attribution of the premise to the author. S11 itself does not specify this particular backward table, weighting or turn mechanism.

## M12a — MATHEMATICS

1. **WELL FORMED?** YES. The scalar example uses a real scalar \(E\), with \(E\ne0\) required to exhibit failure of evenness.

2. **TRUE BUT THE PROOF HAS A GAP.** The printed differentiation proves the second-order equation. The additional exact equivalence
   \[
   \overline{\psi(t)}=\psi(-t)\ \text{for every }t
   \iff \psi(0)\text{ is real}
   \]
   is asserted without the necessary argument.

   Necessity follows at \(t=0\). For sufficiency, the constant-matrix equation gives
   \[
   \psi(t)=e^{-iHt/\hbar}\psi(0),
   \]
   and real \(H\) gives
   \[
   \overline{\psi(t)}
   =e^{iHt/\hbar}\overline{\psi(0)}
   =e^{iHt/\hbar}\psi(0)=\psi(-t).
   \]

   The printed example also checks:
   \[
   i e^{-iEt/\hbar}+ \overline{i e^{-iEt/\hbar}}
   =2\sin(Et/\hbar).
   \]
   This is real and fails temporal evenness for \(E\ne0\).

   Symmetry of \(H\) is unnecessary for the displayed derivations.

3. **M SAYS SOMETHING ELSE.** The mathematics distinguishes complex conjugation from reversal about \(t=0\), and distinguishes realness from temporal evenness.

4. **UNCARRIED WORDS.** “Standing wave” without a specified standing condition, and “its mirror in time” for arbitrary complex initial data.

## M12b — MATHEMATICS

1. **WELL FORMED?** YES.

2. **TRUE.** Both substitutions are valid:
   \[
   \psi'=\frac12\left(\phi'-\frac{i}{\hbar}H\phi\right),
   \]
   \[
   i\hbar\psi'=\frac12(i\hbar\phi'+H\phi)=H\psi.
   \]
   Reality gives \(\psi+\overline\psi=\phi\).

   Uniqueness follows directly by taking real and imaginary parts of \(i\hbar\psi'=H\psi\). Invertibility determines the entire imaginary part.

   Real invertible \(H\) suffices. Symmetry is unnecessary for this identity.

3. **M SAYS LESS.** Recovery is established under the second-order equation and invertibility. S12 gives neither qualification explicitly beyond the use of the inverse.

4. **UNCARRIED WORDS.** Unrestricted recovery for every real \(H\) and every real standing wave, and the general interpretation of conjugation as time reflection.

## M12c — MATHEMATICS

1. **WELL FORMED?** YES, for families indexed by all integers as required by the recurrence.

2. **TRUE.** The forward implication follows from
   \[
   V+V^{-1}=2C.
   \]
   The converse uses the invertibility of \(S\) and \(CS=SC\), giving
   \[
   S\phi_n+C\chi_n
   =S^{-1}(\phi_n-C\phi_{n+1})
   =\chi_{n+1}.
   \]
   Every displayed step is valid.

   The invertibility condition has the exact equivalent
   \[
   S\text{ invertible}\iff V\text{ has neither }1\text{ nor }-1
   \text{ as an eigenvalue}.
   \]
   This follows from \(2iS=V-V^{-1}\).

3. **M SAYS MORE.** It supplies a discrete recovery theorem absent from S12.

   **DIFFERENCE — Partly correct.**

   - Correct about the second-order equation and the inverse required for full recovery.
   - Symmetry of \(H\) is unnecessary for M12a and M12b. The claim that all three listed conditions are needed overstates the continuous result.
   - The discrete recovery requires its own matrix conditions. These do not establish the necessity of symmetric \(H\) in the continuous result.
   - The line misses the distinction between conjugation and time reflection proved in the additional assertion of M12a.
   - It also misses the distinction between real solutions and temporally even solutions.
   - The discrete formulas are additional results beyond S12.

4. **UNCARRIED WORDS.** The unrestricted time-mirror interpretation and an identification with either standing condition in M7d or M9b.

## M13a — MATHEMATICS

1. **WELL FORMED?** YES. The nonempty-\(X\) qualification covers the zero-dimensional exception to nonuniqueness.

2. **TRUE BUT THE PROOF HAS A GAP.** The displayed expressions for the real and imaginary parts follow immediately from M12b and M12c. The additional claim that one value of \(\phi\) alone does not determine \(\psi\) needs an existence argument for distinct admissible solutions.

   In the continuous case, choose any real vector \(u\) and any two distinct real vectors \(v_1,v_2\). At a prescribed time \(t_0\), the two solutions
   \[
   \psi_l(t)=e^{-iH(t-t_0)/\hbar}(u+iv_l),\qquad l=1,2,
   \]
   have identical \(\phi(t_0)=2u\) and distinct values of \(\psi(t_0)\).

   In the discrete case,
   \[
   \psi^{(l)}_n=V^{n-n_0}(u+iv_l)
   \]
   supplies the same general construction.

   The proof as printed does not supply this step or its equivalent.

3. **M SAYS LESS.** It determines the complex state from the real state and its time change. It does not establish a momentum statement or either standing condition.

   The nonuniqueness claim also concerns the unrestricted solution families. Restricting a forward-only family to M9b's standing condition can change that question.

4. **UNCARRIED WORDS.** “Forward half,” “standing wave” in either defined sense, and “momentum.”

## M13b — MATHEMATICS

1. **WELL FORMED?** YES, with phase understood modulo \(2\pi\). The hypothesis excludes zero.

2. **TRUE.** The angle is
   \[
   \arg\psi(x)
   =\operatorname{atan2}\!\left(
   \hbar(H^{-1}\phi')(x),\phi(x)\right)
   \pmod{2\pi}.
   \]
   The common positive factor \(1/2\) does not change the angle.

3. **AGREES** with the phase-recovery clause, subject to M12b's hypotheses.

   **Additional difference.** \(H^{-1}\) can couple all places. Recovery of the phase at one place can require the time changes at other places.

4. **UNCARRIED WORDS.** The momentum and standing-wave claims, and any implication that the time change alone determines the phase without \(\phi\).

## M13c — MATHEMATICS

1. **WELL FORMED?** The printed parameters and neighboring-point restriction define \(j\). The equality criterion involving \(\kappa\) requires an actual neighboring pair. A row with only one point has no such pair.

2. **TRUE BUT THE PROOF HAS A GAP.** The printed proof establishes the expansion involving \(\phi,\chi\), and hence the zero-flow assertion. It does not prove the new continuity identity or its coefficient equivalence.

   The missing computation is
   \[
   \begin{aligned}
   \frac d{dt}|\psi(a)|^2
   &=2\operatorname{Re}\big(\overline{\psi(a)}\psi'(a)\big)\\
   &=\frac2{\hbar}\operatorname{Im}
   \left(\overline{\psi(a)}\sum_bH(a,b)\psi(b)\right)\\
   &=-\sum_bJ(a,b).
   \end{aligned}
   \]
   Real symmetry gives \(J(b,a)=-J(a,b)\).

   For an existing neighboring pair,
   \[
   H(x,x+h)=-\kappa
   \]
   gives
   \[
   J(x,x+h)
   =\frac{2\kappa}{\hbar}
   \operatorname{Im}\big(\overline{\psi(x)}\psi(x+h)\big).
   \]
   Equality with \(j(x)\) for every \(\psi\) is therefore equivalent to
   \[
   \frac{2\kappa}{\hbar}=\frac{\hbar}{mh}
   \iff \kappa=\frac{\hbar^2}{2mh}.
   \]
   Necessity can be tested with \(\psi(x)=1,\ \psi(x+h)=i\). That makes the common imaginary part one.

   The printed signs and factor of \(h\) are correct for the two expressions actually given.

3. **M SAYS SOMETHING ELSE.** The mathematics concerns a defined flow and the flow obtained from a specified matrix evolution. It supplies no mathematical definition of momentum.

   **DIFFERENCE — Partly correct.**

   - Correct that momentum has no definition of its own.
   - The claim that momentum is carried by M13c is unsupported. No identity connecting momentum to either \(j\) or \(J\) is supplied.
   - The line omits the new matrix-dependent derivation and the exact restriction on \(\kappa\).
   - The decomposition into \(\psi+\overline\psi\) alone does not imply that the resulting family is standing under M7d or M9b.
   - The phase requires both the value and the change of the real field, together with the operator.

4. **UNCARRIED WORDS.** “Momentum,” the asserted standing condition, and an unrestricted identification of the forward half with one component of a time-mirrored pair.

---

# 3. Two other sentences

## M14 — MATHEMATICS

1. **WELL FORMED?** The inequality is well formed for all real \(\Delta x\) and \(\Delta z>0\). The phase comparison also requires \(\lambda>0\). The action identification introduces \(c,\varepsilon\) and the quoted Lagrangian, which are not specified in M3f's displayed formulas.

2. **TRUE** for the mathematical inequality and the conditional phase comparison.

   Put \(u=(\Delta x/\Delta z)^2\). Rationalizing gives exactly
   \[
   1+\frac u2-\sqrt{1+u}
   =\frac{u^2}{4(1+u/2+\sqrt{1+u})}.
   \]
   The denominator is at least eight after including the factor four. This proves both inequalities for every allowed displacement.

   The stronger exact error identity is
   \[
   \frac{\Delta x^2}{2\Delta z}-(L-\Delta z)
   =\frac{\Delta x^4}{2\Delta z(L+\Delta z)^2}.
   \]
   Both bounds are attained at \(\Delta x=0\). For nonzero displacement the two inequalities are strict. The upper-bound coefficient \(1/8\) is sharp as \(\Delta x/\Delta z\to0\).

   **Independent numerical calculation**

   | Quantity | Document | Independent calculation |
   |---|---|---|
   | Largest transverse displacement | \(97.44\,\mu\mathrm m\) | \(48.72-(-48.72)=97.44\,\mu\mathrm m\) |
   | Longitudinal displacement | \(15\,\mathrm{mm}\) | \(0.015\,\mathrm m\) |
   | Wavelength | \(795\,\mathrm{nm}\) | \(0.000000795\,\mathrm m\) |
   | \(\Delta x/\Delta z\) | — | \(0.006496\) exactly |
   | Length error bound | \(3.338761039\ldots\,10^{-12}\,\mathrm m\) | \(3.33876103938048\,10^{-12}\,\mathrm m\) exactly |

   More explicitly,
   \[
   \frac{(97.44\cdot10^{-6})^4}{8(15\cdot10^{-3})^3}
   =\frac{5094545043}{1525878906250000000000}\,\mathrm m.
   \]

   The corresponding phase error bound is exactly
   \[
   \frac{2\pi}{795\cdot10^{-9}}
   \left(3.33876103938048\cdot10^{-12}\right).
   \]

   **The inequality is exact.** Its proof employs no truncation or small-angle assumption. Identifying the quadratic action with the exact excess-length phase involves the bounded approximation.

   The statement about the experiment's action rests on a separately supplied formula. The inequality does not derive that experimental attribution.

3. **M SAYS LESS.** It compares a particular action formula with the excess length of a Euclidean straight segment.

   **DIFFERENCE — Partly correct.**

   - Correct that the bound quantifies the small-angle comparison.
   - The comparison uses \(L-\Delta z\). S14 refers to the path's length. The omitted longitudinal term is common only under the stated fixed-longitudinal-distance condition.
   - The factor \(2\pi\) converts length measured in wavelengths to the phase appearing in the formula.
   - The displayed estimate is per step. For a path of \(n\) steps its accumulated error is bounded by
     \[
     \frac{2\pi}{\lambda}
     \sum_{k=1}^{n}\frac{\Delta x_k^4}{8\Delta z_k^3}.
     \]
   - The premise that the experiment uses the quoted action is not documented in M3f's displayed mathematics.
   - “Pure Geometry” remains an interpretation. The algebra uses the specified wavelength and Euclidean length formula.

4. **UNCARRIED WORDS.** “Pure Geometry” as a derived identification, the unconditional identification with the full path length, and the experimental attribution beyond the supplied quotation.

## M15a — MATHEMATICS

1. **WELL FORMED?** YES for \(D>0,r>0\), with the \(d\)-dimensional form understood to replace the exponent \(-3/2\) by \(-d/2\).

2. **TRUE.** Independent evaluation in general dimension gives
   \[
   I_d=\int_0^\infty(4\pi Dt)^{-d/2}
   e^{-r^2/(4Dt)}\,dt.
   \]
   With
   \[
   s=\frac{r^2}{4Dt},\qquad
   dt=-\frac{r^2}{4D}s^{-2}\,ds,
   \]
   one obtains
   \[
   \begin{aligned}
   I_d
   &=\frac{r^{2-d}}{4\pi^{d/2}D}
   \int_0^\infty s^{d/2-2}e^{-s}\,ds\\
   &=\frac{\Gamma(d/2-1)}{4\pi^{d/2}D}r^{2-d}.
   \end{aligned}
   \]

   | Case | Document | Independent calculation |
   |---|---|---|
   | \(d=3\), factor before gamma integral | \(1/(4\pi^{3/2}Dr)\) | \(1/(4\pi^{3/2}Dr)\) |
   | Gamma integral | \(\sqrt\pi\) | \(\Gamma(1/2)=\sqrt\pi\) |
   | \(d=3\), final result | \(1/(4\pi Dr)\) | \(1/(4\pi Dr)\) |
   | General \(d\) | \(\Gamma(d/2-1)r^{2-d}/(4\pi^{d/2}D)\) | \(\Gamma(d/2-1)r^{2-d}/(4\pi^{d/2}D)\) |

   The stronger convergence statement for real \(d\) is \(d>2\) exactly. For \(d\leq2\) the integral diverges at large \(t\). Among integer dimensions the exponent is \(-1\) precisely at \(d=3\).

   Both the coefficient and the dimensional dependence check out.

3. **M SAYS LESS.** It proves the integral identity for one specified positive kernel.

   The heading “equal positive sizes” does not follow from the integral. No decomposition of this kernel into equal-positive-size path contributions is given.

4. **UNCARRIED WORDS.** “The sum over all paths between two places” as an identification with the integration kernel. The sum-to-integral connection is absent.

## M15b — MATHEMATICS

1. **WELL FORMED?** YES, with \(D>0,r>0,\hbar>0\) and real \(m\ne0\). The dimension parameter in the convergence test is real.

2. **TRUE.** Put \(a=mr^2/(2\hbar)\). The substitution gives
   \[
   (4\pi D)^{-3/2}|a|^{-1/2}
   \int_0^\infty s^{-1/2}e^{i\,\operatorname{sign}(a)s}\,ds.
   \]
   The stated oscillatory gamma integral gives
   \[
   (4\pi D)^{-3/2}
   \frac{\sqrt{2\hbar/|m|}}r
   \sqrt\pi e^{i\,\operatorname{sign}(m)\pi/4}
   =
   \frac{e^{i\,\operatorname{sign}(m)\pi/4}\sqrt{2\hbar/|m|}}
   {8\pi D^{3/2}r}.
   \]
   The coefficient is correct.

   In general dimension the exponent after substitution is \(d/2-2\). At zero the condition is
   \[
   d/2-2>-1\iff d>2.
   \]
   At infinity Dirichlet's test applies exactly in the decreasing-to-zero range \(d<4\). For \(d\geq4\), the intervals in the printed proof have length \(2\pi/3\) and contribute real part at least \(\pi/3\) each. This violates the Cauchy criterion.

   The printed convergence range \(2<d<4\) is correct. Absolute convergence would require simultaneously \(d>2\) and \(d<2\), so there is no absolutely convergent real dimension.

3. **M SAYS LESS.** It supplies one particular oscillatory continuum integral giving inverse distance.

   **DIFFERENCE — Partly correct.**

   - Correct that neither integral has been derived from the finite path sum.
   - Correct that the general finite-table claim does not follow.
   - The printed two-place example checks. With
     \[
     u=\frac{\sqrt5-1}{2},\qquad u^2+u=1,
     \]
     the off-diagonal sum over powers is
     \[
     \sum_{l=0}^\infty u^{2l+1}
     =\frac{u}{1-u^2}=1,
     \]
     exactly the reciprocal of the stated distance.
   - The phrase “M15b, not proved here” is inaccurate if it refers to the integral identity. M15b supplies its proof. The identification with the tested formula is what remains unproved.
   - The accompanying claim that the tested formula with phases *is* this integral has no derivation in the file.
   - The line omits the difference between the positive integral's convergence in every \(d>2\) and the oscillatory integral's ordinary convergence only for \(2<d<4\).
   - The line omits the restriction to distinct points, \(r>0\), and the dimension-dependent normalization.

4. **UNCARRIED WORDS.** The identification of the integrand with the sum over all paths, the unrestricted generality of that sum, and its identification with the experiment.

---

# 4. Standing and stability

## M16a — MATHEMATICS

1. **WELL FORMED?** YES. The identity is defined for all invertible matrices, including those beyond the unitary setting of section 4.

2. **TRUE.** Since
   \[
   (V^{-1})^n=(V^n)^{-1},
   \]
   the trip is the identity for every \(n\geq0\). At \(n=0\), both powers are identities.

   Invertibility is sufficient. No unitarity or symmetry is needed.

3. **M SAYS LESS.** It proves S16 for a particular relation between the forward and backward operators.

4. **UNCARRIED WORDS.** The unconditional identification of every round trip with this inverse construction.

## M16b — MATHEMATICS

1. **WELL FORMED?** YES. The zero vector is included through the zero spectral components.

2. **TRUE.** Orthogonality of eigenspaces gives
   \[
   \|V^{2n}\psi-\psi\|^2
   =\sum_\mu|\mu^{2n}-1|^2\|P_\mu\psi\|^2.
   \]
   This vanishes exactly under the printed spectral condition.

   The result also holds for diagonalizable matrices using their eigenspace decomposition. Unitarity supplies the orthogonal proof written here.

3. **M SAYS SOMETHING ELSE.** For this backward-table choice, leaving a wave unchanged is a spectral condition.

   **DIFFERENCE — Correct, with omissions.**

   - Correct that the two backward operators yield different results.
   - Correct that the inverse trip selects every vector.
   - Correct about the full-space and zero-space extremes of M16b.
   - For intermediate cases the exact selected space is the sum of the eigenspaces whose eigenvalues satisfy \(\mu^{2n}=1\).
   - The two constructions do not exhaust possible backward matrices.
   - Neither construction includes M11c's factors \(1/2\) or its turn factor.
   - A single prescribed return trip and the sum over all time-direction sequences are separate mathematical objects.

4. **UNCARRIED WORDS.** The general assertion that a round trip leaves every wave unchanged without specifying its backward operator.

## M17a — DEFINITION

1. **WELL FORMED?** YES, subject to M7e's inner-product and zero-dimensional qualifications.

2. **TRUE?** N/A. The mathematical assertions included in the definition are correct:
   \[
   C\psi=\psi\iff P\psi=\psi,
   \]
   and M7e gives convergence of the averages to \(P\psi\).

3. **M SAYS MORE.** S17 uses “stable” without a mathematical criterion. M17a chooses exact one-trip invariance and separately defines a stable component.

   **Missing DIFFERENCE.** The assertion that something needs to be stable does not select this particular meaning of stability by mathematics alone.

4. **UNCARRIED WORDS.** “Needs to be,” as a requirement on which vectors occur or survive.

## M17b — MATHEMATICS

1. **WELL FORMED?** YES, with \(R\) a positive integer and \(P_\mu\) given by M7e.

2. **TRUE BUT THE PROOF HAS A GAP.** The printed proof establishes the eigenvector sum and bound. Its final general assertion is about arbitrary vectors and requires the omitted spectral argument.

   In detail,
   \[
   C\psi-\psi=\sum_{\mu\ne1}(\mu-1)P_\mu\psi.
   \]
   Orthogonality gives
   \[
   \|C\psi-\psi\|^2
   =\sum_{\mu\ne1}|\mu-1|^2\|P_\mu\psi\|^2.
   \]
   This is zero exactly when every listed component vanishes.

   The eigenvector statements are correct. For a root of unity of order \(l>1\), the stronger exact condition is
   \[
   \sum_{r=0}^{R-1}C^r\psi=0\iff l\mid R.
   \]
   The supplied \(k\) need not be the least order.

3. **M SAYS MORE.** It provides exact spectral and cancellation criteria after the meaning of stability has been chosen.

4. **UNCARRIED WORDS.** The necessity expressed by “needs to be stable” remains a requirement external to these identities.

## M18 — MATHEMATICS

1. **WELL FORMED?** YES. The tensor product and nonzero eigenvectors determine a nonzero product vector.

2. **TRUE.** Directly,
   \[
   (C_A\otimes C_B)(\psi_A\otimes\psi_B)
   =(C_A\psi_A)\otimes(C_B\psi_B)
   =\mu_A\mu_B(\psi_A\otimes\psi_B).
   \]
   M17b gives stability exactly for \(\mu_A\mu_B=1\). Since both eigenvalues have modulus one, this is equivalent to
   \[
   \mu_B=\overline{\mu_A}.
   \]

   The root-of-unity restriction is unnecessary for the product stability result.

   A stronger general result for arbitrary vectors in this tensor-product space is that the full stable subspace equals
   \[
   \bigoplus_{\mu}
   E_A(\mu)\otimes E_B(\overline\mu),
   \]
   with absent eigenspaces contributing zero.

3. **M SAYS SOMETHING ELSE.** S18 concerns closure of the carrier over multiple trips. M18 establishes one-trip stability of a combined product of two eigenvectors.

   **DIFFERENCE — Largely correct.**

   - Correct about the distinction between multiple-trip closure and one-trip stability.
   - Correct about the example
     \[
     C=\operatorname{diag}(1,-1),\quad\psi=(1,1),\quad P\psi=(1,0).
     \]
   - The stable part need not be nonzero. A pure nonunit eigenvalue component has zero stable part.
   - The phrase “the sum over the trips leaves its stable part” requires the normalized limiting average in M17a.
   - Necessary conjugate pairing applies to the product eigencomponents. A general stable vector can be a sum of such components.
   - The existence of a conjugate eigenvalue in the second table is an additional spectral condition.
   - The carrier's own multiple-trip closure follows directly from \(C_A^k\psi_A=\mu_A^k\psi_A\). The second factor is unnecessary for that particular conclusion.
   - Correct that the carrier/signal identification is an interpretation.

4. **UNCARRIED WORDS.** “Carrier wave,” as a mathematically identified object, and the subjective attribution “My gut feeling.”

## M19a — DEFINITION

1. **WELL FORMED?** The phase-factor equation is defined for \(L,\lambda>0\). A “part” is not independently defined. If it denotes an eigencomponent, its nonzero status matters for identifying a multiplier.

2. **TRUE?** N/A. The equation does not assign a unique wavelength to a given one-trip factor.

   Indeed, for \(x=L/\lambda>0\), replacing \(x\) by \(x+l\) for any integer \(l\) preserving positivity leaves the factor unchanged.

3. **M SAYS MORE.** It introduces a particular mathematical relationship between wavelength, length and one-trip factor.

4. **UNCARRIED WORDS.** The importance, novelty and claim about a newly opened range.

## M19b — MATHEMATICS

1. **WELL FORMED?** YES, given M19a's positive lengths and wavelengths.

2. **TRUE.** Directly,
   \[
   \mu^k=1
   \iff \frac{kL}{\lambda}\in\mathbb Z
   \iff\frac{kL}{\lambda}\in\mathbb Z_{>0}
   \iff\lambda=\frac{kL}{j},\quad j\geq1.
   \]
   Taking the union over positive integers \(k\) gives exactly
   \[
   L\mathbb Q_{>0}.
   \]

   If \(\lambda=(p/q)L\) in lowest terms, then
   \[
   \mu^k=1\iff p\mid kq\iff p\mid k.
   \]
   The least positive number of trips is therefore exactly \(p\), as printed.

   The stronger structural result is that these wavelengths are countably infinite, dense in the positive real line and unbounded above. They contain no nonempty real interval.

3. **M SAYS MORE.** It specifies the exact set of wavelengths satisfying the chosen closure equation.

   **DIFFERENCE — Correct, with qualifications.**

   - Correct about one-trip wavelengths, the least number of trips and the limitation imposed by the spectrum of a given table.
   - Correct about combined stability when the required second eigencomponent exists.
   - The word “range” does not distinguish a dense countable set from a continuous interval.
   - A given multiplier does not select a unique wavelength under M19a.
   - One-trip stability of the combined wave does not by itself require either factor to close after finitely many trips. M18 permits arbitrary conjugate unit-modulus factors.
   - Consequently, rational multiples of \(L\) characterize finite-trip closure of the individual factor. They do not exhaust the wavelengths compatible with combined one-trip stability under M18.
   - Nothing in the derivation establishes novelty.

4. **UNCARRIED WORDS.** “This is important,” “opens up,” and “that I don't think we thought of before.”

---

# A. Hidden premises

The following list separates additional mathematical hypotheses from interpretations and externally supplied information.

| Item | Additional premise or dependency | What depends on it |
|---|---|---|
| M1 | Literal disjointness of path indices and coordinate labels | The claim that an integer step index cannot belong to \(\iota\) |
| M2c | Nonzero support with both spatial signs, if \(t\) is claimed to be the sole departure | Exclusivity of the departure from M2b |
| M3e | Real phase angles | The cosine formula |
| M3f, M10e | Experimental reconstruction and comparison procedures | The reported agreement and interpretation of camera readings |
| M5b | A history-dependent effect can be represented inside a measured two-point table | The assertion about what the measured \(K\) contains |
| M6 | Restriction to update-consistent lifts after zero terms are discarded | Uniqueness of the lifted path |
| M7a–M7c | Integer repetition indices and a specified zero-repetition base point | Repetition as a path, including \(r=0\) |
| M7e | Ordinary complex Euclidean inner product and a nonempty unit sphere for the printed norm maximum | Spectral norm and projection statements |
| M8a | Coordinates have values and distinguish points, if the coordinate tuple is intended to identify the point | Identification of a point by its numerical coordinates |
| M9.0–M9c | Section 2's unitary and symmetric table; real time increment in the exponential example | Conjugation identity, real average and exponential specialization |
| M10b | The forward-only Level 1 support when reducing the full path sum to spatial matrix products | The spatial-product identification |
| M10c | Two available steps and the ordinary signed real displacement on the row | The interval characterization of turns |
| M10c | Constant unit step-entry magnitudes, prescribed quadratic phases, grid and wavelength parameters | The numerical example |
| M10d | Ordinary ordering of the row, repeated places allowed, all place sequences counted | The binomial count |
| M11c | Discarding paths with zero step products | Identification with sign sequences |
| M11c | Comparing nonzero spatial profiles up to a scalar, or comparing with \(V^j\) independently of the fixed path length | The claim that reversing time cannot be detected in the spatial dependence |
| M12a | Uniqueness of the constant-matrix evolution or its exponential solution | The time-reflection equivalence |
| M13a | Availability of distinct admissible imaginary initial data | Nonuniqueness from the real value alone |
| M13b | Phase defined modulo \(2\pi\) | The angle statement |
| M13c | Existence of a neighboring pair and arbitrary complex initial data at that pair | Necessity of the coefficient equality |
| M14 | Positive wavelength, quoted action, Euclidean segment length and common longitudinal advance | The phase and experimental interpretation |
| M15a | The particular positive integration kernel | The inverse-distance coefficient |
| M15b | The particular oscillatory kernel and its normalization | The complex inverse-distance coefficient |
| M15a–M15b | An unidentified correspondence from the finite path sum to the kernels | The interpretation as the sum over all paths |
| M16a–M16b | Specific backward operators with no additional scalar factors | The respective round-trip conclusions |
| M17a–M17b | Section 4's unitary trip table and the chosen definition of stability | Spectral characterization and the stable-part interpretation |
| M18 | Product structure and availability of conjugate eigencomponents | Combined one-trip stability |
| M19a–M19b | The prescribed wavelength–factor relationship | The rational-multiple wavelength classification |

The spectral theorem, geometric-series identity, ordinary matrix-exponential identities, gamma integral, oscillatory gamma integral, counting identities and Dirichlet convergence test are mathematical results. Their use does not introduce an additional physical premise.

# B. Generality and approximations

## B1. Generality

| Item | Exact extent of the result |
|---|---|
| M2b | Separate existence of both signs in each coordinate. Independent simultaneous sign choices do not follow. |
| M3c | Every finite nonempty point set, every complex table and every nonnegative integer path length. |
| M3d | Only columns with strictly positive squared norm. |
| M3e | The first identity is fully general. The cosine expression requires equal magnitudes. |
| M4 | Turns compare consecutive nonzero signed movements within a coordinate. |
| M6 | Fully general in path length and point count for one tracked coordinate. The direct product extends it to every finite coordinate count. Necessity of this representation is unproved. |
| M7b | Exact for repeated unweighted path products. Turn factors can introduce additional junction contributions. |
| M7c | The geometric identity is general. The uniform numerator bound uses unit modulus. |
| M7e | Fixed finite unitary trip table with a spectral gap from \(1\) among the remaining eigenvalues. The displayed bound is not uniform over all such tables. |
| M8a | Concentration on one point holds independently of the coordinate count. A numerical coordinate representation requires more structure. |
| M9a | Same-sign equal coefficients, inverse evolution and the conjugation identity. Equal magnitudes alone do not suffice. |
| M9c | The forward standing criterion and two-way evenness hold for every invertible matrix. The realness claim requires additional structure. |
| M10a–M10b | Every finite Level 1 recurrence. No general requirement of unitarity. |
| M10c | General two-step partition on a real row. It proves nonidentity in general without establishing a nonzero difference for every table. |
| M10d | The given count is a particular instance of the general monotone-sequence count. |
| M11c | Factorization holds for every invertible \(V\), every \(N\), every permitted \(j\) and every complex \(\tau\). Its unqualified identifiability conclusion does not. |
| M12a–M12b | Real constant matrices suffice for the principal continuous identities. Full recovery additionally requires invertibility. |
| M12c | Recovery requires invertible \(S\), equivalent to exclusion of the eigenvalues \(1,-1\) under the section 2 hypotheses. |
| M13a | Nonuniqueness from one real value concerns the unrestricted solution space with \(X\ne\varnothing\). |
| M13b | A phase exists only at a nonzero component. Recovery can use spatially nonlocal information. |
| M13c | The algebraic flow identity is conditional on the supplied definition. Equality with the matrix-derived neighbor flow has the specified coefficient condition. |
| M14 | The inequality holds for every real transverse displacement and every positive longitudinal displacement. |
| M15a | The positive integral converges for real \(d>2\). Inverse first power occurs exactly at \(d=3\). |
| M15b | Ordinary improper convergence occurs exactly for \(2<d<4\). Among integer dimensions only three qualifies. |
| M16a | Every invertible matrix, every nonnegative integer trip length. |
| M16b | The specified same-table backward construction. It does not cover arbitrary backward operators. |
| M17b | The spectral criterion covers arbitrary vectors. The printed cancellation calculation directly covers eigenvectors. |
| M18 | Combined stability of product eigenvectors, extended by linearity to sums of conjugate-paired eigenspaces. |
| M19b | Positive rational multiples characterize finite-trip closure under M19a. They do not characterize every wavelength permitted by combined stability in M18. |

## B2. Approximations and exactness

1. **M10c — Correctly labelled calculation.** The finite exponential sum is exact for the supplied inputs. The two six-decimal displays are correctly rounded. The calculation does not use the experiment's measured step entries.

2. **M14 — Exact inequality.** The rationalization proves the bound across the full domain. The quadratic expression's identification with the excess length is an approximation having that exact error bound.

3. **M14 — Numerical display.** The displayed decimal prefix is correct. The full terminating value is
   \[
   3.33876103938048\times10^{-12}\,\mathrm m.
   \]

4. **M7c and M7e — Exact bounds.** Neither bound is an approximation. Neither supplies an equality for the magnitude of the remaining contribution.

5. **M15a and M15b — Exact continuum evaluations.** No finite-to-continuum limit is established. The integrals themselves require no approximation.

6. **M3f and M10e — Reported measurements.** The printed percentages are reported experimental quantities. No derivation from raw readings is available in the message.

# C. Consistency

## C1. Contradictions and incompatible claims

1. **M5b DIFFERENCE against M11c.** The general assertion that the wave's share over the steps of \(t\) fixes \(\tau_t\) conflicts with the explicit \(N=3\) equality for \(\tau=0,-2\).

2. **M5b DIFFERENCE against M11c.** The assertion that no mathematics carries fixability for any coordinate overlooks the \(N=2\) complex return value, which fixes \(\tau_t\) under M11c's specified assumptions.

3. **M11c against its own fixed-length sum.** At a reachable interior time, removing turning paths gives zero. The full wave can be nonzero at that same \(N,j\). The unconditional agreement of the two spatial dependences fails.

4. **M11c against its own zero-profile example.** At \(N=2,j=0\), a zero profile determines \(\tau=0\). The unrestricted assertion that dependence on place at one time cannot fix \(\tau\) omits this case.

5. **M11c proof against M1.** Unrestricted paths include zero-weight time increments outside \(\{-1,1\}\). The proof's opening identification omits them.

6. **S9 against M9c.** Forward-only families are standing about zero exactly on \(\ker(V^2-I)\). The word “never” excludes established cases.

7. **S12 against M12a.** Complex conjugation is time reflection about zero exactly under the specified initial reality condition. The printed sine example demonstrates the distinction.

8. **M15 DIFFERENCE against M15b.** The statement that M15b is unproved conflicts with its printed proof if it refers to the integral itself. Only the connection to the tested formula remains unproved.

9. **S13 against the claimed mathematical coverage in its DIFFERENCE line.** No momentum quantity is defined. The flow identities cannot establish the momentum assertion without a relationship absent from the document.

## C2. Distinctions that are consistent when their hypotheses are retained

1. M2b and M2c describe incompatible support conditions, explicitly assigned to different settings. This is an identified departure, not a contradiction within either derivation.

2. M7d and M9b supply distinct standing conditions. M17a selects M7d for section 4. A relationship between the two conditions can arise when the trip table is specified in terms of the temporal evolution.

3. M12a's real solutions can fail temporal evenness. This agrees with the sine example and the exact initial-data condition.

4. M16a and M16b give different outcomes because their backward operators differ.

5. M17a and M18 consistently distinguish one-trip stability of the whole vector from finite-trip closure of an individual factor.

6. M19b's rational-multiple set is consistent with M18's broader conjugate-pair result because they answer different closure questions.

## C3. Conflicts with labels

| Item | Label issue |
|---|---|
| M1 | DEFINITION includes a cardinality theorem and a literal nonmembership assertion not guaranteed by section 0. |
| M3f | OBSERVED combines reported readings, reconstructed quantities, postulates, calculations and experimental interpretations. |
| M5b | NOT FIXED includes an assertion about history-dependent effects inside measured tables that the document does not derive. |
| M8a | MATHEMATICS establishes concentration on one point. Unique numerical representation by a coordinate tuple requires additional hypotheses. |
| M10e | OBSERVED includes a combinatorial path count and a reported comparison, rather than instrument readings alone. |
| M11c | MATHEMATICS promises validity for every case. The unrestricted spatial comparison and identifiability conclusions fail in the cases identified above. |
| M12a | MATHEMATICS includes a true additional equivalence whose proof is missing. |
| M13a | MATHEMATICS includes a true nonuniqueness assertion whose proof is missing. |
| M13c | MATHEMATICS contains a separately stipulated flow definition and true additional claims whose proof is missing. |
| M14 | MATHEMATICS includes an experimental action identification that the inequality does not establish. |
| M15a | MATHEMATICS describes equal positive path sizes without deriving the kernel from such a path family. |
| M17a | DEFINITION also incorporates an equivalence and convergence result. Both are supported by earlier mathematics. |
| M17b | MATHEMATICS includes a true arbitrary-vector conclusion not proved by the printed eigenvector calculation. |
| M19a | DEFINITION supplies a relationship allowing multiple wavelengths for a single multiplier. It does not determine a unique wavelength. |

**49 items checked — 30 labelled MATHEMATICS: 25 TRUE, 1 FALSE, 4 TRUE BUT THE PROOF HAS A GAP.**