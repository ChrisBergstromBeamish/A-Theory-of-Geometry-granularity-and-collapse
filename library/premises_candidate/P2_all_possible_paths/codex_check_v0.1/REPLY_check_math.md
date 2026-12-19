# Mathematical audit of Premise 2, version 0.1

I checked all 42 items, using only the supplied document. I independently recomputed the requested numbers.

**The principal findings are these.**

- The path composition identity, the interference identity, the direction-memory construction, the unitary averaging theorem, and the continuous and discrete recovery formulas are mathematically sound.
- Both reported path counts are exact.
- M10c's calculated decimals are correctly rounded, but the printed equalities are inexact.
- M11c's factorisation is correct. Its unrestricted conclusion about the dependence on place and the inability to determine the turn factor is false.
- The document uses two different definitions of standing waves. Neither definition establishes all the standing-wave claims made in the sentences.
- M15a proves an integral identity. It does not establish the identification of its integrand with the document's sum over paths.

## Audit conventions

There are **24 items labelled MATHEMATICS** and 18 items carrying other labels. I assign the requested truth verdicts to the 24 mathematical items. For the other items I check their definitions, internal assertions, provenance and agreement with their sentences.

A mathematical item's verdict includes its printed mathematical conclusions, including conclusions following the proof symbol. I distinguish a correct central equation from an incorrect additional conclusion.

I read sums over paths as indexed sums, preserving multiplicity, because M3b expressly specifies one term per path. The consequences of reading the printed braces as ordinary sets are recorded in list A.

All numerical calculations below retain their exact expressions. Where decimal expansions are supplied for nonterminating numbers, I give explicit bounds or identify the displayed precision.

## Preliminary audit of section 0

| Premise | Document reference | Status |
|---|---|---|
| Finite nonempty point set | §0, Ω | Stated |
| Finite coordinate index set | §0, ι | Stated, possibly empty |
| Antisymmetric signed steps vanishing on the diagonal | §0, δᵢ | Stated |
| Existence of a numerical coordinate value at every point | §0 | Not supplied in general |
| Complex step table | §0, U | Stated |
| Positive real ℏ | §0 | Stated |
| Forward time layers | §0, Level 1 | Stated for that instance |
| Unitary symmetric V | §2 | Stated for that section |
| Equal amplitudes, inverse backward steps and independent turn factors | Various later items | Additional hypotheses or constructions, not consequences of §0 |

The distinction between signed steps and coordinate values matters. Antisymmetry alone does not imply that there is a function \(c_i\) satisfying

\[
\delta_i(b,a)=c_i(b)-c_i(a).
\]

Such a function exists precisely when the signed steps satisfy the corresponding additive identity around every triangle. Section 0 never requires that identity in its general setting.

---

# 1. The five lines

## M1 — Definition of a path

**1. WELL FORMED?** YES. The definition includes zero steps, repeated points, stationary steps and arbitrary finite lengths.

**2. TRUE?** Not applicable to the definition. Its counting assertion is correct. With \(q=|\Omega|\), each of the \(n+1\) argument positions has \(q\) independent choices, giving exactly \(q^{n+1}\) paths.

The assertion that the index is not a coordinate is a distinction of mathematical roles. Literal nonmembership \(k\notin\iota\) does not follow, since \(\iota\) could contain integers.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** It specifies the entire collection of maps, including repeated points, zero-length paths and their count.

**4. UNCarried clauses.** None concerning the ordering of the path.

---

## M2a — Directions of steps and tables

**1. WELL FORMED?** YES. Zero signed steps satisfy neither the positive nor the negative test. The definitions of forward-only and both-ways tables also cover the zero table.

**2. TRUE?** Not applicable. These are definitions.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It defines the directional properties without asserting that any table possesses them.

**4. UNCarried clauses.** “May go either way in every coordinate, t included” requires M2b.

---

## M2b — Both directions in every coordinate

**1. WELL FORMED?** The universal statement is well formed. “In particular for \(i=t\)” requires \(t\in\iota\), which is not guaranteed in the general setting.

**2. TRUE?** Not applicable. This is explicitly a MODEL PREMISE.

It requires, for every coordinate, at least one positive and one negative signed step with nonzero table entries. It cannot be satisfied on a singleton point set with a nonempty coordinate set, or for an identically zero signed-step function.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** with the reading that each coordinate separately permits both directions somewhere in the table.

It does not require both directions from every point, every combination of coordinate directions, or nonzero weights for every possible step.

**4. UNCarried clauses.** Any stronger reading of “a step may go either way” that requires simultaneous or locally available choices.

---

## M2c — Forward time in Level 1

**1. WELL FORMED?** YES.

**2. TRUE.** The printed proof is valid.

For any nonzero entry,

\[
k'=k+1
\]

and therefore

\[
\delta_t=t_{k+1}-t_k>0.
\]

This remains true when every table entry is zero or when \(M=0\), by vacuous implication. In those cases the both-ways condition still fails.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS SOMETHING ELSE.** It proves that the Level 1 instance excludes the time-direction property asserted in S2.

**4. UNCarried clauses.** The availability of backward time steps. The proof also does not establish that time is the only coordinate for which Level 1 might fail M2b. Arbitrary Level 1 tables can fail it in place coordinates too.

---

## M3a — Product of steps

**1. WELL FORMED?** YES. The empty product is explicitly covered.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** with the product clause.

**4. UNCarried clauses.** “As in the tested formula” requires the separate source identification in M3f.

---

## M3b — Sum over all paths

**1. WELL FORMED?** YES under the explicitly stated one-term-per-path interpretation. The ordinary empty-sum convention supplies zero when there are no paths with the specified endpoints.

The printed braces alone would denote a set of distinct values and could discard multiplicity. The explanatory statement resolves the intended interpretation.

**2. TRUE?** Not applicable. This is a definition.

For \(n\geq1\), the number of paths with fixed endpoints is exactly

\[
|\Omega|^{n-1}.
\]

For \(n=0\), it is \([a=b]\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** S3 specifies one path's contribution. M3b additionally specifies how different path contributions are combined.

**4. UNCarried clauses.** The experimental identification.

---

## M3c — Composition identity

**1. WELL FORMED?** YES under M3b's multiplicity convention.

**2. TRUE.** The proof is valid for every finite nonempty \(\Omega\), every complex table and every integer \(n\geq0\).

The zero-step case gives the identity matrix. For the induction step, decomposition by the penultimate point is a bijection and gives

\[
G_{n+1}(b,a)
=\sum_{m\in\Omega}U(b,m)G_n(m,a)
=(U^{n+1})(b,a).
\]

No invertibility, unitarity, symmetry or restriction on directions is needed.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** It establishes that the full indexed path sum equals matrix composition.

**4. UNCarried clauses.** The identification with the tested experimental formula.

---

## M3d — Normalised squared magnitudes

**1. WELL FORMED?** YES on its expressly restricted domain \(Z_n(a)>0\).

If the entire relevant column of \(U^n\) vanishes, the definition supplies no odds. This case is excluded explicitly.

**2. TRUE?** Not applicable. The definition does imply exactly

\[
P_n(b\mid a)\geq0,\qquad
\sum_bP_n(b\mid a)=1.
\]

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** S3 contains no squared-magnitude or normalisation prescription.

**4. UNCarried clauses.** The experimental identification. The product definition alone does not imply this prescription.

---

## M3e — Singles and pairs

**1. WELL FORMED?** YES, with the usual meaning of real phase angles \(\theta_j\). Their real domain could be made explicit.

**2. TRUE.** The proof is valid, including empty families, singleton families, zero amplitudes and repeated complex values.

The general identity follows by separating the diagonal in

\[
\sum_{j,l}z_j\overline{z_l}.
\]

For each unordered pair the two ordered terms add to

\[
2\operatorname{Re}(z_j\overline{z_l}).
\]

The equal-magnitude identity then follows exactly from the real-phase parametrisation.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** It proves a consequence of squaring a sum of complex contributions. Equal sizes are an additional hypothesis for the second formula.

**4. UNCarried clauses.** Experimental provenance and the assertion that actual path contributions have equal sizes.

---

## M3f — Reported experiment

**1. WELL FORMED?** The reported formulas are intelligible. The path index \(j\), the measured arrays, the pointer reconstruction, the action assigned to each path and the definitions of the quoted statistical measures are not supplied in enough detail to reproduce the experimental analysis.

**2. TRUE?** Not applicable. The label is OBSERVED. The supplied message permits the following independent arithmetic check.

| Quantity | Document | Independent calculation |
|---|---:|---:|
| \(17^4\) | 83,521 | **83,521** |
| \(17^5\) | 1,419,857 | **1,419,857** |

Both are exact.

The two reported fidelity figures, \(94.4\%\) and \(94.9\%\), differ by exactly \(0.5\) percentage points. The document acknowledges the discrepancy.

The experimental claims cannot be independently verified from the message.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** It attributes the product formula to a source and additionally reports a squared-sum postulate, an equal-size postulate and experimental comparisons.

The observation of camera readings, the reconstruction of step amplitudes, the calculation of path products and the experimental postulates have different evidential status.

**4. UNCarried clauses.** Direct observation of individual complete path products. The document itself says that those products were calculated from reconstructed steps.

---

## M4 — Counting turns

**1. WELL FORMED?** YES, taking the index range to be empty when there are fewer than two nonzero signed steps.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS SOMETHING ELSE.**

The printed DIFFERENCE is **correct** concerning intervening rests.

For example, the sign sequence

\[
(+1,0,-1)
\]

has one turn under M4 and none under literal comparison with the immediately preceding step.

One further difference is missing. M4 counts turns separately in each coordinate. A single step reversing several coordinates can therefore produce several counted turns, whereas S4 describes one step as a turn when it reverses in some coordinate.

**4. UNCarried clauses.** Immediate adjacency as a necessary condition, and an unambiguous single count for a step reversing several coordinates.

---

## M5a — Turn factors

**1. WELL FORMED?** Two conventions are implicit.

- A factor with exponent zero must equal one, including \(0^0\) when \(\tau_i=0\).
- The phase of a zero complex factor is arbitrary and is not uniquely determined.

The empty product over an empty coordinate set is one.

**2. TRUE?** Not applicable to the definition. Its assertion for all \(\tau_i=1\) is correct.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE** concerning the factor construction and less concerning its determination.

The formula assigns a separate, constant factor to each coordinate. It multiplies contributions from simultaneous reversals and uses the same factor for both senses of reversal. None of those restrictions appears in S5.

**4. UNCarried clauses.** “That is the number you say we can fix from the Schrödinger wave.”

---

## M5b — Whether the factors are fixed

**1. WELL FORMED?** The factors are defined. The phrase “inside the measured tables \(K\)” has no specified mathematical decomposition or identification procedure.

**2. TRUE?** Not applicable to the NOT FIXED label. Its subsidiary assertions require separate findings.

The absence of a separate turn factor is represented exactly by \(\tau_i=1\). This establishes a representation. It does not establish that the measurement identified a distinct turn factor.

An ordinary one-step table generally cannot represent a history-dependent factor while retaining its original one-step values. A step from \(b\) to \(a\) can follow either an earlier step from \(a\) to \(b\) or a step continuing in the same direction. The current ordered pair alone need not distinguish these histories.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The printed DIFFERENCE is **partly incorrect**.

- It correctly identifies the absence of an independently supplied \(\tau_t\).
- M3f does not establish that a separate place-turn factor can be determined from the Schrödinger wave.
- M11c establishes independence of the nonzero normalised spatial shape under its hypotheses. It does not establish independence of the full amplitude.

**4. UNCarried clauses.** The claimed determination of a separate turn factor from the Schrödinger wave, including the place-coordinate case.

---

## M6 — Direction memory and enlarged composition

**1. WELL FORMED?** YES, with the zero-exponent convention identified in M5a.

**2. TRUE.** The composition identity is valid for every finite point set, every step count, arbitrary signed steps and every complex turn factor.

For a given projected path, the initial state \(\varnothing\) and the update operation uniquely determine the compatible sequence of direction states. Every incompatible lifted path has zero weight. The compatible path contributes

\[
\prod_{k=1}^{n}U(\gamma(k),\gamma(k-1))
\;\tau^{\operatorname{turns}_i(\gamma)}.
\]

The proof's uniqueness statement applies to compatible lifts. It does not assert that all formal paths in the enlarged space are compatible.

The same reasoning proves the multi-coordinate construction with

\[
3^{|\iota|}
\]

possible direction-state tuples, including the case \(|\iota|=0\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS SOMETHING ELSE.**

The printed DIFFERENCE correctly identifies the third state and the product construction.

It misses three distinctions.

- The proof establishes sufficiency of this memory representation, not its necessity or minimality.
- A \(+\) or \(-\) state records the last nonzero movement. A stationary current step can retain either state.
- For \(\tau=1\), the original table \(U\) already computes the sum without separate direction memory.

**4. UNCarried clauses.** “Has to carry its direction” as a universal necessity, and exactly two wave components in the general setting.

---

## M7a — Closed paths and repetition

**1. WELL FORMED?** There is a zero-repetition gap. The displayed construction determines \(\lambda^r\) for positive integer \(r\). When \(r=0\), its range of \(q\) is empty, so it assigns no value to \(\lambda^0(0)\).

At shared block endpoints the formula is consistent because \(\lambda(0)=\lambda(m)\).

**2. TRUE?** Not applicable. These are definitions.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It defines closure and exact unit product for closed paths. It establishes no cancellation or survival theorem.

It also uses the original product \(\phi_U\), without M5a's turn factors.

**4. UNCarried clauses.** Cancellation, standing-wave survival, validity as a consequence of the sum and the attribution to the author's article.

---

## M7b — Product of repeated paths

**1. WELL FORMED?** YES for positive integer repetitions. Zero repetitions inherit M7a's missing definition.

**2. TRUE.** For every repetition defined by M7a, partitioning the product into \(r\) successive blocks gives exactly

\[
\phi_U[\lambda^r]=\prod_{q=1}^{r}z=z^r.
\]

The proof works for arbitrary complex \(z\), including zero.

The corresponding assertion for turn-weighted products would require additional analysis because a turn can occur across a block boundary.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** Repetition gives a power. Cancellation requires the additional sum and hypotheses in M7c.

**4. UNCarried clauses.** Cancellation of all nonclosing paths and survival only of standing waves.

---

## M7c — Scalar cycle sum

**1. WELL FORMED?** YES for positive integer \(R\). Integrality is implicit in the finite sum.

**2. TRUE.** Both identities and both inequalities are exact.

For \(z\neq1\),

\[
(1-z)S_R(z)=1-z^R.
\]

With \(|z|=1\),

\[
|1-z^R|\leq1+|z|^R=2.
\]

There is also an exact finite cancellation criterion:

\[
S_R(z)=0
\iff z^R=1,\quad z\neq1.
\]

For \(z=e^{i\theta}\neq1\),

\[
|S_R(z)|
=\frac{|\sin(R\theta/2)|}{|\sin(\theta/2)|}.
\]

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The printed DIFFERENCE is **incorrect** in saying that for fixed \(R\) nothing is exactly zero.

**Counterexample class.** Every nontrivial \(R\)th root of unity.

**Smallest instance.** \(R=2,\ z=-1\), giving \(1-1=0\).

The stated \(2/(R|1-z|)\) is an upper bound, not an equality or an exact rate for every \(R\).

The result concerns repetitions of one unit-modulus factor, not every path in the general setting.

**4. UNCarried clauses.** Universal cancellation of paths that fail to close in step, and cancellation of unrepeated open paths.

---

## M7d — Standing for a trip

**1. WELL FORMED?** YES. The fixed-vector equation is defined for a finite square matrix, including its zero vector.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It defines one meaning of standing. It does not establish that the path sum selects it.

**4. UNCarried clauses.** “Is what the sum leaves,” cancellation and survival.

---

## M7e — Unitary trip average

**1. WELL FORMED?** YES for a nonempty finite underlying set, with the standard complex Euclidean inner product.

For an empty underlying set the stated maximum over unit vectors does not exist. The identity on the zero-dimensional space is trivial, but the printed norm definition and eigenvalue cases do not cover that domain.

**2. TRUE.** On the stated norm's domain the proof is valid.

The orthogonal spectral decomposition gives

\[
E_R=\sum_{\mu\ne1}\frac{S_R(\mu)}R P_\mu.
\]

Orthogonality supplies the precise norm identity

\[
\|E_R\|
=\max_{\mu\ne1}\frac{|S_R(\mu)|}{R}
\leq\frac{2}{Rg},
\]

when a nonunit eigenvalue in the sense \(\mu\ne1\) exists. All eigenvalues of a unitary matrix have modulus one.

If the only eigenvalue is \(1\), unitarity gives \(C=I\) and \(E_R=0\).

A stronger exact finite statement is

\[
E_R=0\iff C^R=I.
\]

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The printed DIFFERENCE correctly identifies the unitary hypothesis and the limiting fixed-vector projection.

It misses or misstates the following.

- The expression is an average over trip counts.
- The unnormalised sum need not converge.
- Exact finite cancellation is possible.
- The result is for a fixed matrix \(C\), with the bound depending on its spectral gap \(g\).
- There is no proof that the general path construction produces a unitary trip matrix.
- Selection of a fixed-vector subspace does not classify every individual path by its scalar product.

**4. UNCarried clauses.** Universal survival of only standing waves, independently of trip operator and averaging procedure. The attribution to the author's article is also unchecked.

---

# 2. Collapse and the wave calculations

## M8 — Collapse as a point

**1. WELL FORMED?** YES. The given starting point and M5a determine the wave, subject to the previously identified product conventions.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE** in allowing arbitrary finite point sets and specifying a propagated wave. It does not establish the particular dimensionalities.

**4. UNCarried clauses.** The existence of exactly 16 coordinates and an assignment of numerical coordinate values to all points in the general setting.

---

## M8a — Initial wave and coordinate values

**1. WELL FORMED?** The wave identity is well formed. The statement about one value of every coordinate requires coordinate-value maps absent from the general setting.

**2. FALSE as a complete item.** The initial-wave identity is true.

There is one zero-step path from \(o\) to itself and none to any other point. Every turn count is zero. Thus

\[
\psi_0^o(b)=[b=o].
\]

The printed reference to M3a alone omits the zero-turn observation and the endpoint sum in M5a. Both steps follow immediately from M4 and M5a.

The additional conclusion about coordinate values is not guaranteed by the stated signed-step mathematics.

**Counterexample class.** Signed-step functions possessing a triangle with nonzero circulation.

A coordinate-value representation would require

\[
\delta_i(b,a)+\delta_i(c,b)+\delta_i(a,c)=0.
\]

**Smallest instance.** Three points \(a,b,c\), with

\[
\delta_i(b,a)=\delta_i(c,b)=\delta_i(a,c)=1,
\]

reverse entries \(-1\) and diagonal entries zero.

These satisfy every general signed-step hypothesis. Their displayed circulation is \(3\), so no real coordinate-value function can produce those steps. This example can occupy one coordinate of Level 2 or Level 3.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** Concentration at one point is established. The claimed coordinate-value interpretation and the number 16 are not established.

There is no printed DIFFERENCE identifying this gap.

**4. UNCarried clauses.** “One point of all 16” as a conclusion about specified numerical coordinates.

---

## M9.0 — Algebra of symmetric unitary matrices

**1. WELL FORMED?** YES. The parenthetical exponential statement additionally uses a real time step.

**2. TRUE.** The proof is valid.

Symmetry and unitarity give

\[
V^{-1}=V^\dagger=\overline V.
\]

Consequently,

\[
I=(C+iS)(C-iS)
=C^2+S^2+i(SC-CS),
\]

giving both real matrix identities.

For real symmetric \(H\) and real \(\varepsilon\), the exponential is symmetric and unitary by transposition and conjugate transposition of its power series.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It supplies the necessary matrix identities for S9's calculation. It does not establish the standing-wave conclusion.

**4. UNCarried clauses.** The implications for standing waves and the exclusion of option A.

---

## M9a — Average of forward and inverse powers

**1. WELL FORMED?** YES.

**2. TRUE.** Entrywise conjugation commutes with finite matrix multiplication, so

\[
(V^{-1})^n=\overline{V^n}.
\]

Averaging gives exactly \(\operatorname{Re}(V^n)\).

For the stated exponential instance, the matrix power series gives exactly

\[
\operatorname{Re}\left(e^{-iHn\varepsilon/\hbar}\right)
=\cos(Hn\varepsilon/\hbar).
\]

There is no approximation.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The calculation is for the arithmetic mean of two inverse evolutions with a specified common coefficient. Equal magnitudes alone do not fix their relative phase.

For example, replacing the plus sign by a minus sign retains equal coefficient magnitudes and generally produces a purely imaginary matrix.

**4. UNCarried clauses.** The interpretation as a general sum over both directions, standing-wave status and impossibility of forward-only standing waves.

---

## M9b — Standing about step zero

**1. WELL FORMED?** YES.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It defines temporal evenness. It neither requires real values nor identifies that definition with M7d's fixed-vector condition.

**4. UNCarried clauses.** The exponential and cosine results and the universal exclusion of option A.

---

## M9c — Exact forward-only exception

**1. WELL FORMED?** YES. Negative powers exist because \(V\) is unitary.

**2. TRUE.** The proof is valid.

For all integer \(n\),

\[
V^n\psi_0=V^{-n}\psi_0
\iff V^{2n}\psi_0=\psi_0.
\]

Taking \(n=1\) gives necessity. Integer powers of \(V^2\) give sufficiency.

The complete forward-only standing subspace is

\[
\ker(V^2-I)
=\ker(V-I)\oplus\ker(V+I).
\]

The two-way family is even by inspection. Its realness for real initial data follows from M9a.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS SOMETHING ELSE.**

The printed DIFFERENCE correctly identifies the exact exception to “can never.”

**Counterexample class to S9.** Every nonzero initial state supported on the \(+1\) and \(-1\) eigenspaces.

**Smallest instance.** \(X\) a singleton, \(V=[1]\), \(\psi_0=1\).

The printed DIFFERENCE misses the following.

- The two terms are two matrix evolutions. Each can already contain many spatial paths.
- Equal magnitudes do not specify equal coefficients.
- Realness of the matrix does not imply that its output is real for arbitrary complex initial data.
- The forward-only family is defined using inverse powers for negative indices. Level 1 by itself supplies only its forward layers.
- “Option A” has no separate formal definition in the document.

**4. UNCarried clauses.** “Option A can never give a standing wave in t.”

---

## M10a — Finite Schrödinger wave

**1. WELL FORMED?** YES, including \(M=0\).

**2. TRUE?** Not applicable. This is a definition of a finite linear recurrence.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It establishes by definition how one vector generates the next for supplied tables.

It does not derive the choice of tables or establish an equivalence to every meaning of the Schrödinger wave used elsewhere.

**4. UNCarried clauses.** The full path expansion, numerical turn counts and experimental comparisons.

---

## M10b — Expansion of the finite recurrence

**1. WELL FORMED?** YES.

**2. TRUE.** Iterating M10a gives

\[
\psi_M=K_MK_{M-1}\cdots K_1\psi_0.
\]

In Level 1, a nonzero product from layer zero to layer \(M\) in \(M\) steps must visit the successive layers in order. M3c therefore gives exactly the printed expansion.

For \(M=0\), the empty composition gives the initial vector.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** with its mathematical path-expansion clause.

The sum includes spatially reversing paths. It does not require their individual or combined contributions to be nonzero.

**4. UNCarried clauses.** The experimental claims and numerical classifications.

---

## M10c — Exclusion of turn-backs and numerical calculation

**1. WELL FORMED?** The mathematical partition requires \(a,b\in X\), two available layers and ordinary real-coordinate differences. The abbreviated notation \(G_2(b,a)\) suppresses the Level 1 time indices.

These are recoverable from the item, although the time indices are not literally those of M3b.

**2. FALSE as printed.** The partition identity is true. The numerical equalities are inexact.

For real \(a,b,m\),

\[
(m-a)(b-m)<0
\iff
m<\min(a,b)\ \text{or}\ m>\max(a,b).
\]

Consequently the two disjoint classes partition every intermediate place. The proof and the stated necessary-and-sufficient cancellation condition are valid.

### Independent calculation

The grid spacing is exactly

\[
h=\frac{97.44}{16}\,\mu\mathrm m
=6.09\,\mu\mathrm m.
\]

Using the supplied numerical inputs in common units,

\[
\lambda=0.795\,\mu\mathrm m,\qquad
\Delta z=15000\,\mu\mathrm m.
\]

For a return to the middle place, the two step phases add. Therefore the exact result is

\[
G_2
=1+2\sum_{k=1}^{8}
\exp\left(2\pi i\frac{41209k^2}{13250000}\right).
\]

The only nonturning intermediate point is the middle point itself. Hence

\[
G_2^{\mathrm{no\ turn}}=1.
\]

I evaluated the exact expression using bounded series and interval arithmetic. Each noninteger decimal in the independent column below is a lower endpoint, with the exact value lying less than \(10^{-30}\) above it.

| Quantity | Document | Independent calculation |
|---|---:|---:|
| \(\lvert G_2\rvert\) | 15.563771 | 15.563771245134490866353006920421 |
| \(\lvert G_2^{\mathrm{no\ turn}}\rvert\) | 1 | **1 exactly** |
| \(\lvert G_2\rvert^2\) | Not printed | 242.230975370875220181938222047828 |
| No-turn square divided by full square | 0.004128 | 0.004128291183523986138995590086 |

The printed decimals are correctly rounded to six decimal places. Neither printed noninteger equality is exact.

**Counterexample class to exact finite-decimal equalities.** Calculations whose exact magnitudes or ratios differ from their finite decimal displays.

**Smallest instance of this general numerical issue.** Two intermediates with unit contributions \(1\) and \(e^{i\pi/3}\) give magnitude \(\sqrt3\), which has no exact finite decimal representation. The document's own 17-place calculation directly disproves its two printed exact decimal equalities.

The substantive claim that turn-backs cannot generally be omitted is established even without this numerical example.

**Smallest instance of a nonzero omitted contribution.** \(X=\{0,1\}\), \(a=b=0\), all entries of \(K_1,K_2\) equal to one. Then the full sum is \(2\) and the nonturning sum is \(1\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE** concerning the mathematical effect of deleting reversals. It supplies no experimental comparison with deletion.

The printed DIFFERENCE correctly distinguishes formula calculation from measured data. Its reference to “Proved” as a word in S10 is inaccurate. S10 says “By mathematics.”

It also misses that the numerical illustration concerns two steps and one endpoint, whereas the experimental sentence concerns five steps and a distribution.

**4. UNCarried clauses.** Any assertion that the experimental data themselves determined the effect of deleting all turning paths.

---

## M10d — Number of turning paths

**1. WELL FORMED?** YES for the given ordered row, specified middle starting place and unrestricted successive place choices.

**2. TRUE.** All printed counts are exact.

The general calculation for \(L\) ordered places, \(n\) steps and a starting rank \(p\), numbered from \(0\) through \(L-1\), gives

\[
N_{\mathrm{no\ turn}}
=
\binom{n+L-p-1}{n}
+\binom{n+p}{n}-1.
\]

The first term counts nondecreasing sequences, the second nonincreasing sequences, and the constant sequence is common to both.

Thus

\[
N_{\mathrm{turn}}
=L^n-N_{\mathrm{no\ turn}}.
\]

This also covers zero steps and a singleton place set.

For the document's \(L=17,\ p=8,\ n=5\),

| Quantity | Document | Independent calculation |
|---|---:|---:|
| All paths | 1,419,857 | \(17^5=\mathbf{1,419,857}\) |
| One monotone direction | Implicit | \(\binom{13}{5}=\mathbf{1,287}\) |
| No turns | 2,573 | \(2(1,287)-1=\mathbf{2,573}\) |
| At least one turn | 1,417,284 | \(1,419,857-2,573=\mathbf{1,417,284}\) |

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** with the numerical classification.

The classification is combinatorial. It counts paths whether or not their products vanish.

The printed DIFFERENCE misses that the number of paths with reversals is calculated, rather than itself observed by a camera.

**4. UNCarried clauses.** Observation of the individual turning paths.

---

## M10e — Reported full-distribution comparison

**1. WELL FORMED?** The path counts are defined. The criterion for “agrees” and the underlying experimental distributions are unavailable.

**2. TRUE?** Not applicable. This is labelled OBSERVED.

The arithmetic is exact:

\[
17^4=83,521,\qquad
17\cdot83,521=1,419,857.
\]

These counts require a fixed initial place, four freely chosen intermediate places and a specified final place for the first count.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** with the reported full-sum comparison.

The printed DIFFERENCE correctly distinguishes a comparison with the full sum from a comparison with a no-turn sum. Its assertion about an additional comparison with the sum of squared sizes is not independently documented in M3f's supplied account.

**4. UNCarried clauses.** An experimental determination that the turning paths individually occurred, or that removing them was experimentally tested.

---

## M11a — Level 1 and forward time

**1. WELL FORMED?** YES.

**2. TRUE.** M2c proves the support restriction. M10b proves the exact finite recurrence expansion.

The conclusion applies for every Level 1 table, including singular and zero tables.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** with the first sentence of S11, provided “never turns back” refers to nonzero contributions.

Formal paths with backward layer steps exist in M1. Their products vanish in Level 1.

**4. UNCarried clauses.** The identification of backward time motion as an additional model premise is supplied separately by M11b.

---

## M11b — Backward time as a premise

**1. WELL FORMED?** YES when \(t\in\iota\).

**2. TRUE?** Not applicable. It is explicitly a MODEL PREMISE.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? AGREES** if “this part” means allowing both time directions.

The printed DIFFERENCE for S11 does not acknowledge that its pronoun requires this interpretation.

**4. UNCarried clauses.** Any claim that the premise follows from the tested forward-time formula.

---

## M11c — Turning in time and factorisation

**1. WELL FORMED?** Several domains are implicit.

- \(N\) is a nonnegative integer.
- The time signed step is the difference of the integer time coordinates.
- Matrix entries are assigned only at endpoints belonging to the prescribed range.
- The change count uses \(1\leq k<N\).
- The empty sign sequence has zero changes and sum zero.
- Zero exponents use the earlier product convention.

**2. FALSE as a complete item.** The factorisation and binomial specialisation are true. The concluding unrestricted claims about the wave are false.

### Factorisation

Each contributing sequence of \(N\) signs satisfies

\[
j=\sum_{k=1}^Ns_k.
\]

Every partial sum lies between \(-N\) and \(N\), so there is no additional boundary restriction at this step count.

For a fixed sign sequence, summing over intermediate places gives

\[
2^{-N}V^{s_N}\cdots V^{s_1}
=2^{-N}V^j.
\]

The turn factor is independent of those places. Therefore the printed factorisation follows exactly.

At \(\tau=1\), a sequence ending at \(j\) must contain exactly \((N+j)/2\) positive signs. This proves the binomial formula and the parity restriction.

The proof works for every invertible \(V\). Symmetry and unitarity are unnecessary for this factorisation.

### Independent small-\(N\) calculation

Choose \(N=2\) and \(\tau=0,1\).

| \(j\) | Sign sequences | Document's \(T_2(j;\tau)\) | Computed \(T_2(j;0)\) | Computed \(T_2(j;1)\) |
|---:|---|---:|---:|---:|
| −2 | \(--\) | \(1\) | 1 | 1 |
| −1 | None | \(0\) | 0 | 0 |
| 0 | \(+-,-+\) | \(2\tau\) | 0 | 2 |
| 1 | None | \(0\) | 0 | 0 |
| 2 | \(++\) | \(1\) | 1 | 1 |

Hence the exact amplitudes are

\[
\begin{array}{c|cc}
j&\tau=0&\tau=1\\ \hline
-2&V^{-2}/4&V^{-2}/4\\
-1&0&0\\
0&0&I/2\\
1&0&0\\
2&V^2/4&V^2/4
\end{array}
\]

All entries agree with the factorisation.

### Failure of the concluding inference

**Counterexample class.** For every nonempty \(X\), every invertible \(V\) and \(N=2\),

\[
G_2^\tau((b,0),(a,0))
=\frac{\tau}{2}[b=a].
\]

Consequently, the full return amplitude determines the turn factor exactly:

\[
\tau=2G_2^\tau((a,0),(a,0)).
\]

**Smallest instance.** One place, \(V=[1]\), \(N=2\), \(j=0\). The return amplitude is zero for \(\tau=0\) and \(1/2\) for \(\tau=1\).

Two steps are minimal because a change of direction requires two steps.

There is a further failure when the scalar multiplying \(V^j\) vanishes. The zero wave has no nonzero spatial shape to identify with the forward wave.

This can even happen for nonzero \(\tau\). For example,

\[
T_3(1;\tau)=2\tau+\tau^2
\]

vanishes at \(\tau=-2\).

The exact result established by the factorisation is that, whenever the scalar is nonzero, the spatial amplitude vectors are proportional. Their separately normalised spatial squared magnitudes then agree. The full amplitude and the relative weights of different time layers can retain information about \(\tau\).

Knowledge of \(V^j\) alone contains no \(\tau\). Knowledge of the full weighted wave can contain it.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.**

The printed DIFFERENCE saying “None with S11” is **incorrect**. S11 contains no factorisation theorem or inference about recovering the turn factor.

The three additional choices it lists are genuine. It misses the equal coefficient \(1/2\), the homogeneous use of \(V\), the fixed total step count, the parity restriction, the possibility of zero scalar factors and the distinction between full amplitudes and normalised spatial shape.

The information about who originally proposed those choices cannot be verified from their algebra.

**4. UNCarried clauses.** No additional S11 clause requires this construction. Its stronger conclusions about invisibility and identification are not carried by the factorisation in their unrestricted form.

---

# 3. Continuous and discrete recovery

## M12a — Real second-order equation

**1. WELL FORMED?** YES.

**2. TRUE.** The first-order equation itself ensures the required second derivative:

\[
\psi'=-\frac{i}{\hbar}H\psi,
\qquad
\psi''=-\frac1{\hbar^2}H^2\psi.
\]

Since \(H\) is real, conjugation gives the same second-order equation for \(\overline\psi\). Adding proves the result.

The proof actually requires only a constant real matrix \(H\). Symmetry is unnecessary.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

It proves reality and a second-order equation. It does not establish temporal evenness or that \(\overline{\psi(t)}=\psi(-t)\).

**Counterexample class to that identification.** Initial data with nonzero imaginary components outside the kernel of \(H\).

**Smallest instance.** \(H=[1]\), \(\hbar=1\), \(\psi(t)=ie^{-it}\). Then

\[
\phi(t)=2\sin t,
\]

which is real and satisfies the required equation, but is odd about zero.

**4. UNCarried clauses.** “Standing wave” under M9b's temporal-evenness meaning, and “its mirror in time” as literal time reversal about zero.

---

## M12b — Continuous recovery

**1. WELL FORMED?** YES. Invertibility and differentiability are stated.

**2. TRUE.** Every printed algebraic step is valid.

The formula also recovers the original \(\psi\) uniquely when \(\phi\) arose from M12a and \(H\) is invertible.

Indeed, writing \(\psi=u+iv\) gives

\[
\phi=2u,\qquad
\phi'=\frac2\hbar Hv.
\]

Thus

\[
u=\frac12\phi,\qquad
v=\frac{\hbar}{2}H^{-1}\phi'.
\]

For singular real symmetric \(H\), adding \(iw\) with any real \(w\in\ker H\) leaves \(\phi\) unchanged and preserves the first-order equation. Therefore unrestricted unique recovery fails exactly when such invisible components are available.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS** concerning arbitrary real standing waves, while supplying a precise sufficient equation and recovery result.

The printed DIFFERENCE correctly identifies the second-order equation and invertibility requirement.

Its claim that symmetry is needed for this continuous algebra is too strong. Every constant real invertible \(H\) supports the printed recovery proof.

It also misses the fact that the second-order equation does not imply evenness about step or time zero.

**4. UNCarried clauses.** Recovery from arbitrary real temporal functions, and the unqualified identification of these functions as standing waves.

---

## M12c — Discrete recovery

**1. WELL FORMED?** YES, with a bi-infinite sequence or another domain supporting every index used.

**2. TRUE.** The printed proof is valid.

The forward relation gives

\[
\psi_{n+1}+\psi_{n-1}
=(V+V^{-1})\psi_n=2C\psi_n.
\]

Adding its conjugate gives the asserted real recurrence.

For the converse,

\[
\chi_n=S^{-1}(C\phi_n-\phi_{n+1})
\]

gives the required real component directly. The commuting identities yield

\[
S\phi_n+C\chi_n
=S^{-1}(\phi_n-C\phi_{n+1})
=\chi_{n+1}.
\]

Therefore \(V\psi_n=\psi_{n+1}\).

A stronger result follows within the document's setting. If \(S\) is singular, a nonzero real \(w\in\ker S\) gives an initial imaginary component \(iw\) that remains purely imaginary under all powers of \(V\), since \(C\) preserves \(\ker S\). It is invisible in every \(\phi_n\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS MORE.** It supplies a discrete counterpart absent from S12.

The printed DIFFERENCE correctly notes the role of \(S^{-1}\) and the restricted class of step tables. It misses the missing standing-wave and literal time-mirror conditions.

The discrete algebra itself uses \(V^{-1}=\overline V\) and the resulting identities. Unitary symmetry is a sufficient source of these identities.

**4. UNCarried clauses.** Temporal evenness and automatic identification of conjugation with reversal of the time index.

---

## M13a — Recovery of real and imaginary parts

**1. WELL FORMED?** YES under the invertibility conditions of M12b and M12c, and with a nonempty state space.

**2. TRUE.** The component identities follow exactly from the recovery formulas.

The nonuniqueness from a single real snapshot also follows directly. Holding its real part fixed leaves the imaginary part arbitrary at the selected time. Each chosen initial complex vector generates a solution.

For example, for any real \(u\) and distinct real vectors \(v_1,v_2\),

\[
\psi^{(1)}=u+iv_1,\qquad
\psi^{(2)}=u+iv_2
\]

have the same instantaneous \(\phi=2u\).

There is a domain distinction. If additional temporal-evenness conditions are imposed and the selected time is the symmetry centre, then \(\phi'(0)=0\), and M12b fixes the imaginary component to zero. M13a does not impose that restriction.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.** It proves recoverability of the complex vector from real data and temporal variation under the stated equations. It proves neither a universal standing-wave interpretation nor a momentum formula.

**4. UNCarried clauses.** “Forward half” as a directional identification, “standing wave” without additional conditions, and “momentum.”

---

## M13b — Phase

**1. WELL FORMED?** YES for nonzero components under M12b's hypotheses. The angle is defined modulo \(2\pi\) unless a branch is selected.

**2. TRUE.** The real and imaginary coordinates from M13a give the complex argument exactly:

\[
\arg\psi(x)
=
\arg\!\left(
\phi(x)+i\hbar(H^{-1}\phi')(x)
\right)
\pmod{2\pi}.
\]

The common positive factor \(1/2\) leaves the angle unchanged.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The phase is determined by the pair consisting of the real snapshot and its transformed derivative. The derivative alone does not generally determine the phase.

Furthermore, \(H^{-1}\) can mix spatial positions. The phase at \(x\) need not be recoverable from the temporal variation at \(x\) alone.

**4. UNCarried clauses.** Momentum, an unrestricted standing-wave interpretation and any claim of purely local temporal recovery.

---

## M13c — Neighbouring-place flow

**1. WELL FORMED?** NO in its unrestricted printed domain.

- \(m\) is not defined or required to be nonzero.
- The spacing must be nonzero.
- A finite row has a last place with no successor \(x+h\).
- No boundary value or boundary operation is supplied.
- The formula for \(\chi\) inherits M12b's invertibility requirement.

**2. FALSE as a complete item.** The algebraic identity is correct on every existing neighbouring pair with nonzero denominator.

The product expands to

\[
\frac14\left[
\phi(x)\phi(x+h)+\chi(x)\chi(x+h)
+i\bigl(\phi(x)\chi(x+h)-\chi(x)\phi(x+h)\bigr)
\right].
\]

Its imaginary part gives exactly the printed expression. If the entire vector \(\phi'\) is zero, then \(\chi=0\), and the flow vanishes on every defined neighbouring pair.

The assertion “at every place” exceeds the definition.

**Counterexample class.** Every nonempty finite row with positive spacing and no supplied successor outside the row.

**Smallest instance.** \(X=\{0\}\), \(h=1\), \(m=1\), \(H=[1]\), \(\hbar=1\), and \(\phi(t)=2\cos t\). At \(t=0\), \(\phi'=0\), but \(j(0)\) requires \(\psi(1)\), which is undefined.

The same failure occurs at the final place of every longer finite row.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS SOMETHING ELSE.**

The printed DIFFERENCE correctly acknowledges that the flow is introduced as a definition and that momentum lacks its own definition.

It misses the endpoint-domain defect and the fact that there is no derivation connecting this flow expression to the general recurrence for arbitrary \(H\) or \(K_k\).

**4. UNCarried clauses.** “Momentum.” The supplied calculation establishes an identity for a defined flow expression on existing neighbouring pairs.

---

# 4. Geometry and the duration integral

## M14 — Geometric length and the quadratic expression

**1. WELL FORMED?** The inequality is well formed for every real \(\Delta x\) and positive \(\Delta z\).

The phase comparison additionally requires positive \(\lambda\), and the preceding identification uses \(c\) and \(\varepsilon\) without independently defining them in section 0. Only their product enters the inequality.

The quoted experimental action is not printed in M3f itself.

**2. TRUE.** The inequality is exact and valid over the entire stated domain.

Writing \(u=(\Delta x/\Delta z)^2\),

\[
1+\frac u2-\sqrt{1+u}
=
\frac{u^2}
{4(1+u/2+\sqrt{1+u})}.
\]

The denominator is at least \(8\), giving the upper bound. Nonnegativity follows from

\[
(1+u/2)^2-(1+u)=u^2/4\geq0.
\]

In fact, the exact error is

\[
\frac{(\Delta x)^2}{2\Delta z}
-(L-\Delta z)
=
\frac{(\Delta x)^4}
{4\Delta z^3
\left(1+\frac{(\Delta x)^2}{2\Delta z^2}
+\sqrt{1+\frac{(\Delta x)^2}{\Delta z^2}}\right)}.
\]

Both printed inequalities are strict for \(\Delta x\ne0\).

The coefficient \(1/8\) is optimal as a uniform coefficient because the ratio of the exact error to \((\Delta x)^4/\Delta z^3\) tends to \(1/8\) as \(\Delta x/\Delta z\to0\).

### Independent numerical calculation

Using the exact supplied inputs,

\[
\Delta x=97.44\times10^{-6}\ \mathrm m,
\quad
\Delta z=15\times10^{-3}\ \mathrm m,
\quad
\lambda=795\times10^{-9}\ \mathrm m,
\]

gives

| Quantity | Document | Independent calculation |
|---|---:|---:|
| Largest transverse step | \(97.44\,\mu\mathrm m\) | \(48.72-(-48.72)=97.44\,\mu\mathrm m\) |
| \(\Delta z\) | \(15\,\mathrm{mm}\) | \(0.015\,\mathrm m\) exactly |
| \(\lambda\) | \(795\,\mathrm{nm}\) | \(0.000000795\,\mathrm m\) exactly |
| Quadratic length | Not printed | \(3.1648512\times10^{-7}\,\mathrm m\) exactly |
| Error bound | \(3.338761039\ldots\times10^{-12}\,\mathrm m\) | **\(3.33876103938048\times10^{-12}\,\mathrm m\) exactly** |

The actual length error satisfies

\[
3.338690596692432691603849463784
<
\frac{\text{error}}{10^{-12}\,\mathrm m}
<
3.338690596692432691603849463785.
\]

The exact phase-error bound is

\[
\frac{2\pi}{795\times10^{-9}}
(3.33876103938048\times10^{-12}),
\]

which lies between \(0.000026387489694112046101842904\) and \(0.000026387489694112046101842905\) radians.

The document's printed numerical bound is correct.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The printed DIFFERENCE correctly identifies the quadratic expression as a bounded approximation to the geometric length expression.

It misses the following distinctions.

- The comparison uses \(L-\Delta z\), the excess length over a common longitudinal segment.
- The expression \(L/\lambda\) counts wavelengths. The phase in radians has an additional factor \(2\pi\).
- A common longitudinal contribution is path-independent only under the corresponding common-duration or common-longitudinal-distance conditions.
- The displayed bound concerns one step. For a path, the sum of its individual step bounds gives a bound for total error.
- The geometrical identification does not establish that every measured phase has no other contribution.

**4. UNCarried clauses.** “The phase is pure Geometry” as an experimentally established universal conclusion.

---

## M15a — Integral over durations

**1. WELL FORMED?** The displayed integral is well formed for \(D>0\), \(r>0\) and the stated dimensions.

The association with “equal positive sizes” is not defined by a path measure or a preceding continuum construction.

**2. TRUE.** The integral and its general-dimensional extension are exact.

Let

\[
I_d(r,D)=
\int_0^\infty
(4\pi Dt)^{-d/2}
e^{-r^2/(4Dt)}\,dt.
\]

Under

\[
s=\frac{r^2}{4Dt},
\qquad
dt=-\frac{r^2}{4D}s^{-2}\,ds,
\]

the exact transformed integral is

\[
I_d(r,D)
=
\frac{r^{2-d}}{4D\pi^{d/2}}
\int_0^\infty s^{d/2-2}e^{-s}\,ds.
\]

Thus

\[
I_d(r,D)
=
\frac{\Gamma(d/2-1)}
{4\pi^{d/2}D}r^{2-d}.
\]

Convergence holds precisely for real \(d>2\), and therefore for integer dimensions \(d\geq3\).

### Independent comparison

| Quantity | Document | Independent calculation |
|---|---|---|
| Power of \(s\), \(d=3\) | \(-1/2\) | \(-1/2\) |
| Gamma integral | \(\sqrt\pi\) | \(\Gamma(1/2)=\sqrt\pi\) |
| Prefactor before gamma integral | \(1/(4\pi^{3/2}Dr)\) | \(1/(4\pi^{3/2}Dr)\) |
| Three-dimensional result | \(1/(4\pi Dr)\) | **\(1/(4\pi Dr)\)** |
| General-dimensional coefficient | \(\Gamma(d/2-1)/(4\pi^{d/2}D)\) | **\(\Gamma(d/2-1)/(4\pi^{d/2}D)\)** |
| Distance exponent | \(2-d\) | **\(2-d\)** |

Additional exact dimensional checks give

\[
I_4=\frac1{4\pi^2Dr^2},
\qquad
I_5=\frac1{8\pi^2Dr^3}.
\]

For \(d=2\), the upper-duration integral diverges logarithmically. For \(d<2\), it diverges by a power.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The printed DIFFERENCE correctly identifies the special continuum expression and the unspecified path weights in S15.

It misses that the integral's integrand has not been derived from M3b, M3c or M5a. Equal positive individual path sizes alone do not determine its normalisation or its dependence on \(t\) and \(r\).

Its categorical assertion about finite grids is false.

**Counterexample class to the finite-grid assertion.** On any finite set with prescribed positive pairwise distances, let \(B\) have off-diagonal entries \(B_{ab}=1/r_{ab}\) and zero diagonal. For symmetric distances, choose \(c\) sufficiently large that all eigenvalues of \(A=cI+B\) exceed \(1/2\). Put

\[
U=I-A^{-1}.
\]

Every eigenvalue of \(U\) then has absolute value less than one, and

\[
\sum_{n=0}^{\infty}U^n=A.
\]

Its off-diagonal entries are exactly inverse distances.

**Smallest instance.** Two places separated by unit distance and

\[
U=
\begin{pmatrix}
0&u\\u&0
\end{pmatrix},
\qquad
u=\frac{\sqrt5-1}{2}.
\]

Since \(u^2+u=1\),

\[
\left(\sum_{n=0}^{\infty}U^n\right)_{12}
=\frac{u}{1-u^2}=1.
\]

The general finite setting neither requires nor excludes an exact inverse-distance sum.

**4. UNCarried clauses.** “The sum over all paths” as an identification established by the document's earlier mathematics, and “over every duration” for unspecified path weights.

---

## M15b — Oscillatory duration integral

**1. WELL FORMED?** The label NOT PROVED HERE is absent from the document's initial label catalogue. The parameter \(m\) has no declared domain.

The convergence statement about a phase requires real \(m\). The nontrivial oscillatory calculation additionally requires \(m\ne0\).

**2. TRUE?** Not applicable to the printed label. The asserted failure of absolute convergence is nevertheless correct for real \(m\).

For the three-dimensional expression, define

\[
a=\frac{mr^2}{2\hbar}.
\]

Since \(|e^{ia/t}|=1\),

\[
\int_0^\infty
\left|(4\pi Dt)^{-3/2}e^{ia/t}\right|dt
=(4\pi D)^{-3/2}\int_0^\infty t^{-3/2}\,dt,
\]

which diverges at zero.

### Stronger result

For real \(m\ne0\), the ordinary improper integral **does converge conditionally**.

Substitution \(s=|a|/t\) gives

\[
\frac1{(4\pi D)^{3/2}\sqrt{|a|}}
\int_0^\infty s^{-1/2}
e^{i\,\operatorname{sgn}(a)s}\,ds.
\]

The integral at zero converges by the power \(s^{-1/2}\). At infinity it converges by integration by parts or the Dirichlet test.

Its exact value, obtained by inserting \(e^{-\eta s}\) and taking \(\eta\downarrow0\), is

\[
\sqrt{\pi}\,e^{i\,\operatorname{sgn}(a)\pi/4}.
\]

Consequently,

\[
\boxed{
\int_0^\infty
(4\pi Dt)^{-3/2}
e^{imr^2/(2\hbar t)}\,dt
=
\frac{e^{i\,\operatorname{sgn}(m)\pi/4}}
{8\pi D^{3/2}r}
\sqrt{\frac{2\hbar}{|m|}}
}
\]

for \(D>0,\ r>0,\ \hbar>0,\ m\in\mathbb R\setminus\{0\}\).

Thus the specified oscillatory integral also has exact inverse-distance dependence in three dimensions.

For general real \(d\), ordinary conditional convergence of this nonzero-phase integral requires

\[
2<d<4.
\]

Among integer space dimensions, that condition selects \(d=3\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? M SAYS LESS.**

The printed DIFFERENCE correctly reports that the document does not prove the oscillatory result. Failure of absolute convergence does not decide ordinary conditional convergence.

The stronger calculation above resolves the stated integral. Its identification with the tested path summation remains unestablished.

**4. UNCarried clauses.** The assertion that the particular duration integrand represents the sum over all paths of the tested model.

---

# A. Hidden premises

The following list separates genuine additional mathematical conditions from ordinarily understood notation.

| Items | Hidden or incompletely supplied premise | What rests on it |
|---|---|---|
| M1 | Coordinate labels and step indices are distinguished by their mathematical roles | Literal assertion that an index cannot belong to \(\iota\) |
| M2b, M11b | \(t\in\iota\) | Applying the premise specifically to time |
| M3b–M3c, M5a, M10c, M11c | Indexed sums preserve repeated values | Matrix composition and path multiplicities |
| M3e, M5a | Phase angles are real | Equal-size trigonometric identities |
| M5a, M6, M8a, M11c | Zero exponent gives one even at a zero base | Paths with no turns when a turn factor is zero |
| M7a–M7c | Integer repetition counts and the zero-repetition path | The interpretation of the \(r=0\) contribution |
| M7c | A unit-modulus scalar | Uniform boundedness of the nonclosing geometric sum |
| M7e | Standard Euclidean inner product and a nonempty domain for the printed norm | Orthogonal projection and maximum over unit vectors |
| M8a | Coordinate-value maps, or equivalent consistency of signed differences | One numerical value of each coordinate at a point |
| M9a | Specified relative phase and weights for the two evolutions | The real cosine average |
| M9c | Extension to negative indices by inverse powers | Forward-only temporal symmetry test |
| M10c | Real coordinate differences, two layers, fixed units and specified illustrative kernel | Turn partition and numerical calculation |
| M10d | Total order, fixed middle start and unrestricted choices of places | Exact path counts |
| M11c | Integer time differences, valid boundary indices and empty-sequence conventions | Sign-sequence factorisation |
| M11c | Nonzero scalar and a comparison restricted to separately normalised spatial shapes | Invariance of spatial shape |
| M12a–M12c | Additional symmetry of the initial data | Identifying conjugation with time reversal |
| M13a | Freedom to vary the imaginary initial component | Nonuniqueness from one real snapshot |
| M13b | A branch choice if a single real phase number is required | Unique numerical angle |
| M13c | Nonzero \(m,h\), existing neighbour and invertible \(H\) | Defined flow identity |
| M14 | Positive wavelength and common longitudinal contribution | Phase comparison across paths |
| M15a | A specified continuum kernel or path measure | Interpretation of the integral as a path sum |
| M15b | Real nonzero \(m\) for the oscillatory result | Conditional convergence and inverse-distance result |

### Multiplicity check

If the braces in M3b were interpreted as ordinary sets of complex values, M3c would be false.

For all-ones tables on any \(q\geq2\) points, every two-step path between fixed endpoints contributes one. Matrix multiplication gives \(q\). The ordinary set of distinct contributions is \(\{1\}\), whose sum is one.

The smallest instance is two points and two steps. M3b's explicit instruction to retain every path avoids this failure.

### Provenance of load-bearing mathematical choices

- **Definitions supplied by the document:** path products, path sums, normalised squared magnitudes, coordinate turns, turn factors and the two meanings of standing.
- **Explicit model premise:** nonzero steps in both directions in every coordinate.
- **Explicit restricted mathematical constructions:** unitary trip matrices, symmetric unitary \(V\), inverse backward steps, equal half-weights and homogeneous evolution.
- **Externally attributed expressions:** experimental kernel and postulates, the neighbouring-flow expression and the experimental action formula. Their provenance cannot be independently checked from the supplied message.
- **Unestablished identifications:** separate measured turn factors, temporal standing from reality alone, momentum from the defined flow, and the continuum kernel from the finite path sum.

No outside physical premise is needed for the algebraic checks in this report.

---

# B. Generality and approximations

| Item | Exact scope |
|---|---|
| M1–M3c | Arbitrary finite nonempty point sets and arbitrary complex tables |
| M2b | A restricted class of tables and signed-step functions |
| M3e | General first identity, equal magnitudes for the cosine reduction |
| M4 | Coordinate-by-coordinate reversals after deleting zero movements |
| M5a | Constant coordinate-specific factors, independent of place, step number and reversal sense |
| M6 | Full result for one coordinate, with exact product-state extension to arbitrary finite coordinate sets |
| M7b | Unweighted repeated closed paths |
| M7c | Repeated scalars of modulus one |
| M7e | Unitary trip operators and averages over successive powers |
| M8a | General point concentration, with extra structure needed for numerical coordinate values |
| M9.0–M9c | The stated matrix class and the specific two-evolution average |
| M10b | Arbitrary Level 1 tables |
| M10c | Two steps on a real ordered row. Its deletion identity is an exact special case |
| M10d | The displayed numbers are one grid instance. The general count was derived above |
| M11c | Homogeneous inverse-step construction with a place-independent turn factor |
| M12a–M12b | Constant real matrices suffice for the continuous algebra. Recovery additionally needs invertibility for arbitrary data |
| M12c | The stated restricted discrete algebra and invertible \(S\) for recovery |
| M13a–M13b | Recoverable real and imaginary components with the stated operators |
| M13c | Existing neighbouring pairs on a row, with a separately defined flow |
| M14 | The inequality holds globally. The identification of the quadratic expression with length is approximate |
| M15a | The specified continuum kernel, whose integral converges for \(d>2\) |
| M15b | For the displayed oscillatory kernel, nonzero real \(m\) gives ordinary conditional convergence in \(2<d<4\) |

## Approximation findings

1. **M10c is a calculation from the stated formula.** Its input arithmetic is consistent. The two noninteger displayed decimals are rounded. Their use with exact equality signs is the numerical defect.

2. **M14 is an exact inequality.** Its proof never truncates a series. The quadratic expression being compared with the geometric excess length is an approximation with a rigorous global error bound.

3. **M7c and M7e give exact inequalities.** Their limiting conclusions do not imply finite cancellation for every factor. Exact finite cancellation occurs under the root-of-unity conditions identified above.

4. **M15a is an exact improper integral evaluation.** Its continuum interpretation is an additional mathematical identification absent from the earlier finite construction.

5. **M15b's failure of absolute convergence is exact.** Ordinary conditional convergence survives in three dimensions under the stated nonzero-phase conditions.

---

# C. Consistency

## C1. Conflicts and incompatible interpretations

| Items | Finding |
|---|---|
| M2b and M2c | The both-ways time premise and Level 1's forward-only property are incompatible for the same table. The document explicitly recognises this. |
| M3b and literal set notation | Discarding duplicate values would contradict M3c. The one-term-per-path instruction resolves the intended meaning. |
| M4 and S4 | Intervening rests and simultaneous reversals produce different counting interpretations. |
| M5a and M7a–M7b | The cycle calculations use the original product. They do not automatically apply to the earlier turn-weighted product. |
| M5b and M11c | The full weighted wave can determine \(\tau\), contrary to the unrestricted inference that it cannot. |
| M7c and its DIFFERENCE | “For a fixed R nothing is exactly zero” contradicts the displayed geometric-sum formula. |
| M7d and M9b | Fixed under one matrix and even about an index are different definitions of standing. Neither generally implies the other. |
| M9c and S9 | The exact \(\pm1\) eigenspace exception contradicts “can never.” |
| M9b and the interpretation of M12 | Real solutions of the second-order equations need not be even about zero. |
| M11c and its final conclusion | Its own factorisation exhibits dependence of the full amplitude on \(\tau\), including complete cancellation. |
| M13c and its domain | The expression requires an existing successor, while its conclusion covers every place. |
| M15a and its DIFFERENCE | The claim excluding exact inverse-distance finite-grid sums has explicit finite counterexamples. |

## C2. Label inconsistencies

- **M1 — DEFINITION.** Contains an additional correct counting theorem and a coordinate-index distinction.
- **M3f — OBSERVED.** Contains instrument readings, reconstructed quantities, calculated products, theoretical postulates and reported statistical conclusions under one label.
- **M5a — DEFINITION.** Contains an additional correct specialisation at unit factors.
- **M5b — NOT FIXED.** Combines absence of identification, a choice of unit representation and an unsupported interpretation of measured tables.
- **M8a — MATHEMATICS.** Its initial-point theorem is correct, while its coordinate-value conclusion exceeds the setting.
- **M10c — MATHEMATICS.** Combines an exact identity with rounded numerical equalities.
- **M10e — OBSERVED.** Combines a reported measurement comparison with mathematical path counts.
- **M11c — MATHEMATICS.** Its factorisation is correct, while its unrestricted concluding inference is false.
- **M13c — MATHEMATICS.** Its algebra is correct on defined neighbouring pairs, while its every-place conclusion exceeds that domain.
- **M14 — MATHEMATICS.** Combines an exact mathematical inequality with an externally attributed experimental formula.
- **M15a — MATHEMATICS.** The integral is proved. The description of its integrand as a continuum path sum with equal positive sizes is not derived.
- **M15b — NOT PROVED HERE.** Uses a label missing from the initial catalogue. Its absolute-divergence assertion is correct, and the stronger conditional result has been calculated above.

## C3. Verdict accounting

The four FALSE verdicts concern M8a, M10c, M11c and M13c. In each case the central mathematical calculation survives. The failure is in an additional assertion, an exact numerical equality or a universal domain claim.

The 18 items without mathematical truth verdicts retain their original definition, premise, observational or other labels. They are included in the total checked.

**42 items checked — 20 TRUE, 4 FALSE, 0 TRUE BUT THE PROOF HAS A GAP, 18 without a MATHEMATICS truth verdict.**