# Mathematical audit of the standing-wave axiom, version 0.2

I checked all 14 items, N1 through N9a, using only the supplied message. Eight carry the label MATHEMATICS. The other six receive definition, premise, observation or completeness checks, as appropriate.

**The two corrections to N7b and N8 remove the mathematical errors described in the version history.** I find no false theorem among the eight mathematical statements. I find two gaps in the printed proofs, in N3b and N7b. The remaining substantial findings concern what the mathematics establishes about the sentences, particularly S3, S4, S7 and S8.

I distinguish a missing proof step from a false statement throughout.

## Preliminary check of section 0

| Object | Finding |
|---|---|
| \(X\) | Defined, finite and nonempty. |
| \(\mathbb C^X\) | Well defined. The usual complex inner product and its induced norm are implicit. |
| \(C\) | Well defined. Since the matrix is square and finite, \(C^\dagger C=I\) also implies \(CC^\dagger=I\). |
| \(s,A,J\) | Mathematically defined, with \(s>0\) and \(J=A/(2\pi)\). No mathematical connection between \(A\) and \(C\) is supplied in section 0. |
| \(R\) | The summation requires a positive integer. Section 0 prints only \(R\geq1\). The integer domain is implicit in the trip count and summation notation. |
| \(S_R(\mu)\) | Well defined for positive integer \(R\), including \(\mu=1\), where \(S_R(1)=R\). |

The limitation to finite sets also needs attention in N9 if “its repetitions” means every positive repetition without a bound.

All calculations below are exact. No numerical approximations are used.

---

# 1. The axiom

## N1 — DEFINITION

**1. WELL FORMED?** YES.

Both \(C\) and \(\psi\) are defined. The restriction \(\psi\ne0\) is explicit.

The zero vector satisfies \(C0=0\) for every trip table but is excluded from the definition of existence.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS LESS.**

- S1 makes an unrestricted statement about existence.
- N1 defines existence relative to a specified trip table.
- N1 excludes the zero wave, a restriction absent from S1.
- N1 makes existence for \(C\) and standing for \(C\) equivalent. The word “Only” in S1 by itself expresses a necessary condition.

**DIFFERENCE — partly right.** It correctly identifies dependence on the trip table. It misses the exclusion of zero and the equivalence introduced by the definition. N9 supplies the mathematical condition for a specified collection of trips. N9a leaves the collection itself unfixed.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- Unqualified existence.
- The universal scope of “Only standing waves exist” independently of the choice of trip tables.

---

## N2 — MATHEMATICS

**1. WELL FORMED?** YES, subject to the positive-integer domain of \(R\) identified in section 0.

**2. TRUE?** **TRUE.**

If \(C\psi=\psi\), induction gives

\[
C^r\psi=\psi
\]

for every nonnegative integer \(r\). Consequently,

\[
\sum_{r=0}^{R-1}C^r\psi
=\sum_{r=0}^{R-1}\psi
=R\psi.
\]

Conversely, the stated equality for every \(R\) includes \(R=2\), giving

\[
\psi+C\psi=2\psi
\quad\Longrightarrow\quad C\psi=\psi.
\]

The printed proof is valid, including for \(\psi=0\).

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---:|---:|
| Number of terms at \(R=2\) | \(2\) | \(2\) |
| Sum when both terms equal \(\psi\) | \(2\psi\) | \(2\psi\) |

**Stronger result.** For a unitary \(C\), equality for any one fixed integer \(R\geq2\) suffices.

Indeed, if the sum equals \(R\psi\), then

\[
\begin{aligned}
\sum_{r=0}^{R-1}\|C^r\psi-\psi\|^2
&=2R\|\psi\|^2
-2\operatorname{Re}
\left\langle\sum_{r=0}^{R-1}C^r\psi,\psi\right\rangle\\
&=0.
\end{aligned}
\]

Every summand is nonnegative, so every summand vanishes. Taking \(r=1\) gives \(C\psi=\psi\).

For \(R=1\), the sum equality holds for every wave and supplies no such conclusion.

The original printed equivalence for every \(R\) does not even require unitarity.

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS MORE.**

- S2 says “only if”. N2 proves both directions.
- N2 includes the zero vector in its mathematical equivalence.
- N2 applies to every trip table without requiring a mathematical representation of a closed geometric turn.
- Its sum includes the initial wave \(C^0\psi\) and ends at \(C^{R-1}\psi\).

**DIFFERENCE — missing.** No line records the stronger converse, the zero-vector case or the absence of a geometric closure condition.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- “round a closed turn of its Geometry” as a geometric condition.
- The identification of the specified vector sum with the intended meaning of “add in step” beyond the supplied mathematical interpretation.

---

## N3a — MATHEMATICS

**1. WELL FORMED?** YES, subject to the integer domain of \(R\).

The exclusions \(\psi\ne0\) and \(\mu\ne1\) cover the divisions used in the proof.

**2. TRUE?** **TRUE.**

Unitarity gives

\[
\|\psi\|=\|C\psi\|=\|\mu\psi\|=|\mu|\|\psi\|.
\]

Since \(\|\psi\|>0\),

\[
|\mu|=1.
\]

The eigenvector relation gives

\[
C^r\psi=\mu^r\psi,
\]

and hence

\[
\sum_{r=0}^{R-1}C^r\psi
=\frac{1-\mu^R}{1-\mu}\psi.
\]

Its norm satisfies

\[
\left\|\sum_{r=0}^{R-1}C^r\psi\right\|
=\frac{|1-\mu^R|}{|1-\mu|}\|\psi\|
\leq\frac{2\|\psi\|}{|1-\mu|}.
\]

Because the denominator and vector are nonzero,

\[
\sum_{r=0}^{R-1}C^r\psi=0
\iff \mu^R=1.
\]

Every printed step is valid.

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---:|---:|
| Upper bound for \(|1-\mu^R|\) | \(2\) | \(1+1=2\) |
| Bound on the sum | \(\frac{2\|\psi\|}{|1-\mu|}\) | \(\frac{2\|\psi\|}{|1-\mu|}\) |

The constant \(2\) is exact and sharp. Equality holds whenever \(\mu^R=-1\).

**Stronger result.** If \(\mu\) has finite multiplicative order \(d>1\), exact cancellation occurs precisely when \(d\mid R\). If \(\mu\) has infinite order, exact cancellation never occurs for positive finite \(R\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS LESS.**

- S3 refers generally to failure to add in step.
- N3a addresses a nonzero eigenvector with a single nonunit eigenvalue in the sense \(\mu\ne1\), while \(|\mu|=1\).
- S3 says “cancels”. N3a proves bounded accumulation and gives a conditional criterion for exact cancellation.

**DIFFERENCE — right for a single eigenvector, incomplete for the full sentence.** It correctly restricts exact cancellation to \(\mu^R=1\). It misses the distinction between finite and infinite order and the possibility that a general wave contains a nonzero standing component.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- Unconditional exact cancellation.
- The physical interpretation “interferes with itself” beyond the operation of vector addition.
- Application of the single-eigenvalue conclusion to every nonstanding wave.

---

## N3b — MATHEMATICS

**1. WELL FORMED?** The statement is well formed. The proof has an uncovered spectral-index case.

The projection \(P\) exists even when the fixed subspace is \(\{0\}\). In that case \(P=0\).

**2. TRUE?** **TRUE BUT THE PROOF HAS A GAP.**

The printed proof indexes the spectral projections by the eigenvalues of \(C\), then refers to “the term \(\mu=1\)”. Such a term need not occur.

**Class of uncovered cases.** Every unitary matrix having no eigenvalue \(1\).

**Smallest instance.**

\[
X=\{x\},\qquad C=[-1].
\]

Its only eigenvalue is \(-1\). The spectral sum has no term indexed by \(1\), and \(P=0\).

The claimed limit is nevertheless correct.

For the general verification, write \(E\) for the finite set of eigenvalues of \(C\). The spectral theorem gives

\[
C=\sum_{\mu\in E}\mu P_\mu.
\]

Separating the fixed subspace, including the case where it is zero, gives

\[
\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi
=
\sum_{\substack{\mu\in E\\\mu\ne1}}
\frac{1-\mu^R}{R(1-\mu)}P_\mu\psi.
\]

Orthogonality gives the exact identity

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi
\right\|^2
=
\frac1{R^2}
\sum_{\substack{\mu\in E\\\mu\ne1}}
\frac{|1-\mu^R|^2}{|1-\mu|^2}
\|P_\mu\psi\|^2.
\]

Therefore,

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi
\right\|^2
\leq
\frac4{R^2}
\sum_{\substack{\mu\in E\\\mu\ne1}}
\frac{\|P_\mu\psi\|^2}{|1-\mu|^2}.
\]

The finite sum on the right is independent of \(R\). The limit follows in every case.

The printed proof becomes complete under the convention that the absent spectral projection \(P_1\) is zero and its zero contribution may be included in the sum.

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---:|---:|
| Fixed-component coefficient | \(1\) | \(S_R(1)/R=R/R=1\) |
| Other-component bound | \(\frac{2\|P_\mu\psi\|}{R|1-\mu|}\) | \(\frac{2\|P_\mu\psi\|}{R|1-\mu|}\) |

**Stronger result.** The unaveraged sum has the exact decomposition

\[
\sum_{r=0}^{R-1}C^r\psi
=RP\psi+B_R,
\]

where

\[
\|B_R\|^2
\leq
4\sum_{\substack{\mu\in E\\\mu\ne1}}
\frac{\|P_\mu\psi\|^2}{|1-\mu|^2}.
\]

Thus the nonstanding component remains bounded for all \(R\), and the standing component grows exactly as \(R\). The average converges to zero precisely when \(P\psi=0\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS SOMETHING ELSE.**

- S3 states cancellation.
- N3b establishes convergence of an average to the standing projection.
- A nonstanding wave can have a nonzero standing projection.
- The original sum can grow without bound even though the wave fails N1.

**Smallest instance of the last distinction.**

\[
C=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
\psi=\begin{pmatrix}1\\1\end{pmatrix}.
\]

Then

\[
C\psi\ne\psi,
\]

but

\[
\sum_{r=0}^{R-1}C^r\psi
=
\begin{pmatrix}
R\\
(1-(-1)^R)/2
\end{pmatrix},
\qquad
P\psi=\begin{pmatrix}1\\0\end{pmatrix}.
\]

The complete sum never vanishes for positive \(R\).

**DIFFERENCE — substantially right, incomplete.** The bounded and linearly growing components are correctly distinguished. The boundedness follows from the estimates in the proof. The line misses the exact criterion for cancellation of a general wave.

That criterion is

\[
\sum_{r=0}^{R-1}C^r\psi=0
\iff
\begin{cases}
P\psi=0,\\
\mu^R=1\quad\text{for every }\mu\ne1
\text{ with }P_\mu\psi\ne0.
\end{cases}
\]

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- Cancellation of the entire wave whenever it fails to stand.
- Exact finite cancellation without restrictions on the contributing eigenvalues.
- The interpretation of the averaging operation as a physical cancellation process.

---

## N4 — MODEL PREMISE

**1. WELL FORMED?** The equation is well formed. The applicability condition “makes a trip of action \(A\)” has no independent mathematical definition.

Section 0 supplies \(A\) as a real number. It supplies no function assigning an action to a particular wave or trip table.

**2. TRUE?** Not applicable. This is a model premise.

Its mathematical content restricts the applicable wave to an eigenspace of \(C\) with eigenvalue \(e^{iA/s}\).

N1 and N2 do not imply this relation.

For example,

\[
X=\{x\},\quad C=[1],\quad \psi=1,\quad A=\pi s
\]

satisfies N1 and the in-step condition of N2, whereas

\[
e^{iA/s}\psi=e^{i\pi}=-1\ne C\psi.
\]

There is a further consequence concerning action. Even if the eigenvalue is given, the equation determines \(A\) only modulo \(2\pi s\), since

\[
e^{i(A+2\pi ks)/s}=e^{iA/s}
\qquad(k\in\mathbb Z).
\]

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **AGREES**, for a wave to which the premise applies.

The multiplier is exactly the one printed in S4. Its modulus is established in N4a.

**DIFFERENCE — partly right.**

- The independence of N4 from N1 is correct and independently demonstrated above.
- The statement that N4 does not impose the same action on every wave is correct.
- The cited Lean statement `tripPhase_not_implied` is unavailable.
- The words “selects nothing unless the trip's factor is \(e^{iA/s}\)” do not follow from N1 and N2. Those items select the fixed subspace of \(C\) independently of any action formula.

The example \(C=[1]\), \(A=\pi s\) demonstrates this last distinction.

The line also misses the ambiguity of \(A\) modulo \(2\pi s\).

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- An independent derivation of the action-to-factor relation.
- A procedure assigning the trip's action.
- A criterion identifying which waves make such a trip.

The factor relation itself is explicitly carried as a model premise.

---

## N4a — MATHEMATICS

**1. WELL FORMED?** YES for both mathematical statements.

The parenthetical expression “unitary on that wave” has no formal definition in the document. Its norm-preservation meaning is clear for the stated nonzero eigenvector.

**2. TRUE?** **TRUE.**

Because \(A/s\) is real,

\[
\left|e^{iA/s}\right|^2
=e^{iA/s}e^{-iA/s}=1.
\]

Hence

\[
|e^{iA/s}|=1.
\]

For a nonzero eigenvector,

\[
\|\psi\|^2
=\langle\psi,C^\dagger C\psi\rangle
=\|C\psi\|^2
=|\mu|^2\|\psi\|^2.
\]

Division by the nonzero squared norm gives

\[
|\mu|=1.
\]

The printed proof is valid.

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---:|---:|
| \(|e^{iA/s}|\) | \(1\) | \(1\) |
| \(|\mu|\) | \(1\) | \(1\) |

The equivalence with preservation of the norm on the eigenvector's one-dimensional span is exact.

Preservation of the norm of one vector alone would not establish global unitarity. Global unitarity is already a section 0 hypothesis.

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS LESS.**

- N4a establishes the “with no loss” part.
- It does not derive the particular action-dependent multiplier.
- Its eigenvalue result applies to every nonzero eigenvector of every finite unitary trip table.

**DIFFERENCE — correct about the independent status of N4.** The distinction between a unit-modulus factor and the specific function \(e^{iA/s}\) is essential. The cited Lean evidence remains unavailable.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

Within N4a alone, the assertion that one trip actually produces the stated action-dependent multiplier. N4 carries that assertion as a premise.

---

## N5a — DEFINITION

**1. WELL FORMED?** YES.

The definition repeats section 0. Since \(2\pi\ne0\), it is defined for every real \(A\).

**2. TRUE?** Not applicable. This is a definition.

The algebraic equivalence is exact:

\[
J=\frac{A}{2\pi}
\iff A=2\pi J.
\]

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---|---|
| Conversion of \(A\) to \(J\) | \(A/(2\pi)\) | \(A/(2\pi)\) |
| Conversion of \(J\) to \(A\) | \(2\pi J\) | \(2\pi J\) |

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS LESS.**

- It supplies the conversion between \(A\) and \(J\).
- It supplies no independent mathematical content for the word “action”.
- It supplies no independent measurement or construction of a turn reading.
- It says nothing about fixing \(s\).

**DIFFERENCE — right about the absence of an action construction.** Section 0 names \(A\) as the action but supplies only its real-number type. The cited `electric_turn_action` statement is unavailable. The symbol \(J_Q\) is also undefined in the supplied document.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- The physical identification of \(A\) as the trip's action.
- The physical identification of \(J\) as a turn reading.
- The fixing of \(s\) by Planck's action.

---

## N5b — OBSERVED

**1. WELL FORMED?** The reference is identifiable as a citation. The observation and numerical calibration are unavailable for checking.

Missing from the supplied material are the register row AN-1, image scans, printed slopes, measured values, uncertainties, units and the calculation connecting those quantities to \(s\).

**2. TRUE?** Not applicable as a mathematical theorem. The observational claim is **unverified from the supplied material**.

No numerical value of \(s\) is printed. No numerical recomputation is possible.

The assertion that the subsequent mathematics does not use its numerical value is correct. The proofs require \(s>0\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS LESS.**

N5b repeats the claimed source of the unit and identifies a cited measurement. It does not exhibit the mathematical connection between the measurement and the chosen unit.

**DIFFERENCE — incomplete.** The printed line discusses \(A\) and an electric turn. It does not identify the missing observational calibration for \(s\).

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- “the unit fixed by Planck's action”, as a demonstrated calibration.
- The relationship between the reported experimental slopes and \(s\).

The observation label alone does not supply that relationship.

---

## N6 — MATHEMATICS

**1. WELL FORMED?** YES.

The conditions \(\psi\ne0\), \(s>0\), \(J\in\mathbb R\) and the specific eigenvector relation are available.

**2. TRUE?** **TRUE.**

Set

\[
z=e^{2\pi iJ/s}.
\]

Then

\[
C\psi-\psi=(z-1)\psi.
\]

Since \(\psi\ne0\),

\[
C\psi=\psi\iff z=1.
\]

For real \(x\),

\[
e^{2\pi ix}=1\iff x\in\mathbb Z.
\]

Consequently,

\[
e^{2\pi iJ/s}=1
\iff
\frac Js\in\mathbb Z
\iff
\exists n\in\mathbb Z,\ J=ns.
\]

The proof is complete independently of the unavailable Lean statements.

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---|---|
| Exponent after substituting \(A=2\pi J\) | \(2\pi iJ/s\) | \(2\pi iJ/s\) |
| Permitted readings | \(ns\) | \(ns\) |

An additional exact consequence is

\[
A=2\pi ns.
\]

The allowed integers include zero and negative integers. There is no positivity restriction on \(J\) or \(A\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **AGREES**, within the hypotheses supplied by N1 and N4.

- The mathematical statement explicitly requires a nonzero eigenvector satisfying N4.
- S6 leaves these conditions implicit.
- Existence remains relative to \(C\).

**DIFFERENCE — missing.** A qualification identifying the dependence on N4 and on a specified trip table is absent.

The three cited Lean statements cannot be inspected. The printed proof establishes the result without them.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

No clause within the stated mathematical hypotheses. Unconditional application to waves outside N4 is unsupported.

---

# 2. Several turns

## Check of the section setting

The product-space construction is mathematically sound for every finite nonempty \(\mathcal A\) and every finite nonempty \(X_a\).

There is a canonical identification

\[
\mathbb C^{\prod_a X_a}
\cong
\bigotimes_a\mathbb C^{X_a}.
\]

For distinct \(a,b\), the operators \(T_a,T_b\) commute because they act on different tensor factors.

For a product wave,

\[
\|\psi\|=\prod_a\|\psi_a\|>0,
\]

and

\[
T_a\psi=u_a\psi.
\]

The section introduces substantive restrictions beyond section 0. It assumes independently acting trip tables and considers product waves built from individual eigenvectors.

These restrictions matter when comparing the mathematics with S7 and S8.

---

## N7a — DEFINITIONS

**1. WELL FORMED?** YES.

The factors \(u_a\) exist under the product-wave hypothesis. N4a establishes \(|u_a|=1\).

**2. TRUE?** Not applicable. These are definitions.

The two predicates are mathematically meaningful for every finite nonempty \(\mathcal A\).

They coincide when \(|\mathcal A|=1\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS LESS.**

- N7a supplies two possible standing conditions.
- It does not establish which condition the sentence requires.
- It restricts consideration to product waves.
- It introduces no temporal variable, order of events or mathematical description of past and future.

**DIFFERENCE — partly right.**

The ambiguity between individual and joint closure is correctly identified.

The assertion that “In the past and future” is a trip in \(t\) is an additional interpretation. It is neither defined nor derived here. The referenced M16a and M16b are unavailable.

The line misses the product-wave restriction.

The two Lean definitions cannot be independently inspected.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- “we need” as a necessity.
- Identification of the turns with all internal dimensions.
- “it can't interfere with itself in the past and future.”
- Identification of that clause with a particular trip in \(t\).

---

## N7b — MATHEMATICS

**1. WELL FORMED?** YES.

In the given-table clause, “factors” must refer to eigenvalues available from the corresponding \(C_a\), as established by the section setting.

**2. TRUE?** **TRUE BUT THE PROOF HAS A GAP.**

The first implication is immediate:

\[
(\forall a,\ u_a=1)
\Longrightarrow
\prod_a u_a=1.
\]

The free-factor counterexample is valid for every \(|\mathcal A|\geq2\). Choose distinct \(a,b\), set

\[
u_a=u_b=-1,
\]

and take \(u_c=1\) for every remaining turn. Then

\[
\prod_cu_c=(-1)(-1)\prod_{c\notin\{a,b\}}1=1.
\]

The individual-turn condition fails.

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---:|---:|
| \(|-1|\) | \(1\) | \(1\) |
| \((-1)(-1)\) | \(1\) | \(1\) |
| Minimum number of turns permitting the free-factor counterexample | \(2\) | \(2\) |

The printed proof ends before establishing the added given-table clause, particularly the assertion that given tables need not provide suitable factors.

For the general verification, let \(E_a\) be the eigenvalue set of \(C_a\). The converse fails for the given tables precisely when

\[
\exists (u_a)\in\prod_a E_a,\qquad
\prod_a u_a=1
\quad\text{and}\quad
\exists b,\ u_b\ne1.
\]

Each such tuple supplies nonzero eigenvectors whose tensor product is a counterexample. Conversely, every product-wave counterexample supplies such a tuple.

The final existence claim follows by taking

\[
C_a=I
\]

for every turn. Then every \(E_a=\{1\}\), so the required nontrivial tuple does not exist.

**Smallest instance showing the distinction between free factors and given tables.**

Two singleton factors with

\[
C_a=C_b=[1].
\]

The abstract choice \((-1,-1)\) is unavailable for these tables.

With

\[
C_a=C_b=[-1],
\]

the counterexample is available.

The version 0.2 distinction is mathematically correct.

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS MORE.**

- N7b proves a logical implication between two readings.
- It proves the general failure of the converse for unrestricted factors.
- It identifies the exact condition for failure for specified tables.
- S7 states none of those mathematical relationships.

The temporal clause remains outside N7b.

**DIFFERENCE — right about the ambiguity, incomplete about the mathematics.** It does not record that the two readings coincide for one turn or that their distinction for given tables depends on their spectra.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- The necessity of either reading.
- The temporal interference prohibition.
- The identification of the mathematical factors with the intended physical dimensions.

---

## N8 — MATHEMATICS

**1. WELL FORMED?** YES, with \(a\) and \(b\) understood as distinct turns.

The readings \(J_a,J_b\) in the final paragraph must be real, following the real reading of section 0.

**2. TRUE?** **TRUE.**

For the nonzero product wave,

\[
T_aT_b\psi
=T_a(u_b\psi)
=u_au_b\psi.
\]

N1 therefore gives

\[
\psi\text{ exists for }T_aT_b
\iff u_au_b=1.
\]

Since \(|u_a|=1\),

\[
u_a\overline{u_a}=1,
\]

and hence

\[
u_au_b=1\iff u_b=\overline{u_a}.
\]

When \(u_a\ne1\),

\[
C_a\psi_a=u_a\psi_a\ne\psi_a.
\]

The individual accumulated sum obeys

\[
\left\|\sum_{r=0}^{R-1}C_a^r\psi_a\right\|
\leq\frac{2\|\psi_a\|}{|1-u_a|}.
\]

Its exact zero condition is

\[
u_a^R=1.
\]

Furthermore,

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C_a^r\psi_a
\right\|
\leq
\frac{2\|\psi_a\|}{R|1-u_a|}
\longrightarrow0.
\]

This last conclusion follows directly from N3a, independently of the omitted spectral case in the printed proof of N3b.

For the readings,

\[
u_au_b
=e^{2\pi iJ_a/s}e^{2\pi iJ_b/s}
=e^{2\pi i(J_a+J_b)/s}.
\]

Applying the real-exponential identity from N6,

\[
u_au_b=1
\iff
J_a+J_b=ns,\quad n\in\mathbb Z.
\]

Likewise,

\[
u_a\ne1\iff J_a\notin s\mathbb Z.
\]

Every mathematical assertion in N8 follows.

**Arithmetic check**

| Calculation | Document | Recomputed |
|---|---|---|
| Reciprocal of a unit-modulus factor | \(\overline{u_a}\) | \(\overline{u_a}\) |
| Joint reading | \(J_a+J_b\) | \(J_a+J_b\) |
| Joint closure | \(ns\) | \(ns\) |
| Individual averaged limit | \(0\) | \(0\) |

**Exact two-turn instance.**

Take

\[
J_a=J_b=\frac{s}{2},
\qquad
u_a=u_b=-1.
\]

Then

\[
J_a+J_b=s,\qquad u_au_b=1.
\]

For each individual wave,

\[
S_R(-1)=\frac{1-(-1)^R}{2}
=
\begin{cases}
0,&R\text{ even},\\
1,&R\text{ odd}.
\end{cases}
\]

The joint sum equals \(R\psi\) for every positive integer \(R\).

**Stronger general result.** For any finite nonempty \(\mathcal A\), a product wave stands for the trip that makes one turn in every factor precisely when

\[
\prod_a u_a=1.
\]

For any selected factor \(b\), this is equivalent to

\[
u_b=\overline{\prod_{a\ne b}u_a}.
\]

In readings, the condition is

\[
\sum_aJ_a=ns,\qquad n\in\mathbb Z.
\]

The two-turn result is the smallest case allowing a nonstanding factor to participate in such joint closure.

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS SOMETHING ELSE.**

- S8 discusses a pattern existing if and only if it is part of a larger standing wave.
- N8 explicitly establishes that the selected individual factor does not exist for its own trip table when \(u_a\ne1\).
- It establishes existence of the tensor product for a specified joint trip.
- Membership in an existing product wave is a different predicate from individual existence under N1.
- S8 mentions frequency components and their cancellation. N8 establishes multiplication of complex factors.
- S8 mentions likelihood. N8 supplies no probability space or probability measure.

**DIFFERENCE — partly right.**

It correctly identifies the possibility of joint closure with individual nonclosure.

It overstates the identification of this result with individual existence only as part of a larger wave. The mathematical predicates differ.

It correctly observes that an individual closed trip with \(u_a\ne1\) prevents satisfaction of all the requirements in N9. The absence of that trip alone does not guarantee joint existence.

The author's later statements about stability and closure over multiple trips are not equivalent to N8. Multiple-trip closure is a separate condition treated by N9.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- “very unlikely”.
- “chance” in a probabilistic sense.
- Individual existence conditional on membership in a larger wave, as an independent existence predicate.
- Frequency components being carried by other internal spaces.
- Cancellation of frequency components.
- Stability.
- The necessity of allowing this mechanism in the intended Geometry.

---

## N9 — MATHEMATICS

**1. WELL FORMED?** The main statement is well formed.

Two qualifications concern the second special case.

- The all-ones list must itself belong to \(\Lambda\).
- If “its repetitions” requires every positive repetition, \(\Lambda\) is infinite, in tension with section 0's finite-set restriction. Any finite selection containing the all-ones list suffices for the conclusion.

The empty set \(\Lambda\) is permitted by the printed main statement.

**2. TRUE?** **TRUE**, with the printed second case understood to include the named all-ones list.

For every nonnegative integer \(p_a\),

\[
T_a^{p_a}\psi=u_a^{p_a}\psi.
\]

Commutativity gives

\[
T^p\psi
=\left(\prod_a u_a^{p_a}\right)\psi.
\]

The wave is nonzero. Thus

\[
T^p\psi=\psi
\iff
\prod_a u_a^{p_a}=1.
\]

Universal quantification over \(\Lambda\) proves the main statement.

### First special case

For each turn \(a\), write \(e_a\) for the list with entry \(1\) at \(a\) and zero elsewhere. Then

\[
\prod_bu_b^{(e_a)_b}=u_a.
\]

Consequently, inclusion of every \(e_a\) forces every \(u_a=1\).

Conversely, if every \(u_a=1\), then every joint trip has factor \(1\), including any additional lists in \(\Lambda\).

### Second special case

Let \(\mathbf1\) denote the all-ones list. Its factor is

\[
U=\prod_a u_a.
\]

For a repetition \(k\mathbf1\),

\[
\prod_a u_a^k=U^k.
\]

Since the base list is included, the conditions require \(U=1\). That value also satisfies every repetition.

Both special cases follow directly from the printed factor formula.

**Arithmetic check**

| List | Document's result | Recomputed |
|---|---|---|
| \(e_a\) | \(u_a\) | \(u_a^1\prod_{b\ne a}u_b^0=u_a\) |
| \(\mathbf1\) | \(\prod_a u_a\) | \(\prod_a u_a^1=\prod_a u_a\) |
| \(k\mathbf1\) | Repetition of joint condition | \((\prod_a u_a)^k\) |
| Zero list | Implicit | \(\prod_a u_a^0=1\) |

### Boundary cases

If \(\Lambda=\varnothing\), every product wave satisfies the universal condition vacuously.

If \(\Lambda\) contains only the zero list, every product wave satisfies it.

If only selected repetitions are present and the base list is absent, the conclusion of the second special case need not hold.

For a nonempty finite collection of positive repetition counts \(K\), the exact condition is

\[
U^k=1\quad(\forall k\in K)
\iff
U^{\gcd(K)}=1.
\]

This follows from integer Bézout coefficients and the existence of inverses for unit-modulus factors.

**Smallest instance distinguishing the two readings of “repetitions”.**

\[
\mathcal A=\{a\},\qquad \Lambda=\{(2)\},\qquad u_a=-1.
\]

Then

\[
u_a^2=1,\qquad u_a\ne1.
\]

This does not contradict the printed case containing the base list. It demonstrates why that inclusion matters.

### Stronger general result

For arbitrary \(\Lambda\), the equations for the lists also imply the equations for every integer linear combination of those lists.

Indeed, define

\[
F(p)=\prod_a u_a^{p_a}
\]

for integer lists. Then

\[
F(p+q)=F(p)F(q),\qquad
F(-p)=F(p)^{-1}.
\]

Thus

\[
F(p)=1\quad(\forall p\in\Lambda)
\]

is equivalent to

\[
F(q)=1
\quad
\bigl(\forall q\in\operatorname{span}_{\mathbb Z}\Lambda\bigr).
\]

In particular, individual standing can be forced even without an individual trip appearing in \(\Lambda\).

**Small concrete instance.**

\[
\Lambda=\{(1,1),(2,1)\}.
\]

The conditions give

\[
u_au_b=1,\qquad u_a^2u_b=1.
\]

Dividing the second equation by the first yields

\[
u_a=1,
\]

and substitution gives \(u_b=1\).

Neither individual list \((1,0)\) nor \((0,1)\) is present.

The readings version of the general result is

\[
\forall p\in\Lambda,\qquad
\sum_a p_aJ_a\in s\mathbb Z.
\]

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS MORE.**

N9 supplies the exact simultaneous standing condition for arbitrary specified joint-trip lists. S8 supplies no such general mathematical criterion.

It also imposes the restriction to product eigenvector waves.

**DIFFERENCE — correct concerning necessity, incomplete concerning sufficiency.**

Absence of the individual trip is necessary for a nonstanding factor to participate in a wave standing for every required trip. Other combinations can still force individual standing, as the preceding example proves.

The statement concerning closure over multiple trips requires the actual repetition counts. N8 alone does not establish it.

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- Which joint trips the Geometry actually permits or requires.
- A geometric derivation of the closure lists.
- Stability beyond satisfaction of the specified standing equations.
- The probability and frequency-component claims of S8.

---

## N9a — NOT FIXED

**1. WELL FORMED?** YES.

The object \(\Lambda\) is defined in N9. Its actual membership is unspecified.

**2. TRUE?** Not applicable as a mathematical theorem.

Within the supplied document, \(\Lambda\) is indeed unfixed. The broader assertion that nothing anywhere on file fixes it cannot be checked from the message.

**3. DOES IT SAY WHAT THE SENTENCE SAYS?** **M SAYS SOMETHING ELSE.**

S8 proposes a possibility concerning a component of a larger standing wave. N9a records the absence of the geometric information needed to decide which trip conditions apply.

**DIFFERENCE — incomplete.** The line identifies one necessary exclusion concerning an individual trip. It does not establish which \(\Lambda\) is realized or whether that exclusion suffices.

The later quoted statements about stability and carrier-wave closure do not determine \(\Lambda\).

**4. ANYTHING CARRIED BY NO MATHEMATICS?**

- The actual closed paths of the Geometry.
- The selection of the required standing condition.
- Whether the intended carrier wave closes over multiple trips.
- Any conclusion that the particular possibility in S8 is realized.

---

# A. Hidden premises

The following table separates mathematical conventions, explicit dependencies on other numbered items and additional assumptions that the prose would require.

| Item | Premise or dependency | Finding |
|---|---|---|
| N2, N3a, N3b | \(R\) is a positive integer | Implicit in the sum. Section 0 gives only the inequality. |
| N2 | Powers of \(C\) represent repeated applications of the same trip | Mathematical iteration is implicit. Its interpretation as the intended geometric journey is additional. |
| N3a | Norm induced by the usual complex inner product | Standard mathematical convention implicit in unitarity. |
| N3b | Finite-dimensional spectral theorem for unitary matrices | Valid mathematical theorem. No additional physical premise. |
| N3b | Zero spectral projection for an absent eigenvalue \(1\) | Required to make the printed proof's indexing valid in every case. |
| N4a | The eigenvector is nonzero | Explicit in the statement. Essential to division by its norm. |
| N4a | Meaning of “unitary on that wave” | Informal. The eigenvector relation supplies the invariant line on which norm preservation can be checked. |
| N6 | N1's existence definition | Explicit cross-item dependency. |
| N6 | N4's action-dependent eigenvalue | Explicit model-premise dependency. The conditional mathematical equivalence is proved. |
| N7b | Independently available eigenvectors can be tensored | Supplied by the section 2 setting and finite-dimensional tensor-product mathematics. |
| N7b | Given tables may have only eigenvalue \(1\) | True, with identity tables as a witness. The printed proof omits this witness. |
| N8 | Distinct turns, nonzero product eigenvectors and independent factor actions | Section 2 restrictions. |
| N8 | Real \(J_a,J_b\) and common \(s>0\) | Inherited from the single-turn setting when applied to both readings. |
| N9 | Nonnegative integer trip counts with independently acting commuting operators | Section 2 setting. |
| N9 | Inclusion of the all-ones list in the second special case | Essential to the reduction as printed. |
| N9 | A closed path can be represented by its list of trip counts | Assumed by the setting. No geometric derivation is supplied. |

## Premise and source audit

| Source of a claim | Status within this check | What rests on it |
|---|---|---|
| Section 0's unitary trip-table setting | Stated mathematical hypothesis | Norm preservation, spectral decomposition and the bounds in N3 |
| N1 | Definition | Every use of existence for a specified trip |
| N4 | MODEL PREMISE | Interpretation of eigenvalues through action |
| N5a | Definition | Conversion between action and reading |
| N5b | OBSERVED label, source unavailable | Numerical calibration of \(s\), unused by the proofs |
| Section 2's independent tensor factors | Stated setting | N7a through N9 |
| N9a | Explicitly unfixed | Selection of the applicable standing conditions |

No additional physical law is needed to prove the eight conditional mathematical statements.

The mathematical results do not determine the physical origin of the unitary trip table, its relationship to the action, or the Geometry's closed paths.

## Unavailable references

The following could not be checked from the supplied material.

- The earlier version and its audit.
- The original axiom and cited author-message records.
- `tripPhase_not_implied`.
- `electric_turn_action`.
- `wave_exists_iff_wholeTurn`.
- `wave_exists_iff_int`.
- `wholeTurn_iff`.
- The Lean definitions `DSpace` and `DJoint`.
- The referenced M16a and M16b.
- Register row AN-1, the Millikan page images and the reported slopes.
- The external proof-gate and proof-chain documents.

The printed proofs were checked independently of these references. The version-history arithmetic is internally consistent:

\[
5+2+1=8.
\]

Its historical accuracy cannot be independently established here.

---

# B. Generality

## B1. Scope of each item

| Item | Generality finding |
|---|---|
| N1 | Every finite nonempty \(X\), every trip table, every nonzero wave. Relative to one table. |
| N2 | Every wave, including zero. Every positive integer number of terms. A single fixed \(R\geq2\) also suffices under unitarity. |
| N3a | Every nonzero eigenvector with \(\mu\ne1\). Restricted to a single eigenvalue. |
| N3b | Every wave and every finite-dimensional unitary table, including tables with no fixed eigenvectors. |
| N4 | Restricted to waves that satisfy the assumed scalar action relation. |
| N4a | Every real action and positive unit. Every nonzero eigenvector of every unitary table. |
| N5a | Every real \(A\). |
| N5b | A particular claimed empirical calibration, unavailable for verification. |
| N6 | Every nonzero wave satisfying N4, every real reading and every positive unit. |
| N7a | Every finite nonempty collection of turns, restricted to product eigenvector waves. |
| N7b | General in the number of turns. The number two is mathematically produced as the smallest count allowing the unrestricted converse to fail. |
| N8 | Explicitly restricted to two turns and one trip around each. Its central condition extends to arbitrary finite turn counts. |
| N9 | Every specified collection of nonnegative joint-trip lists, subject to the finite-set issue, for product eigenvector waves. |
| N9a | Records an unspecified collection of paths. |

## B2. The product-wave restriction can be examined exactly

N7a through N9 concern product waves. Section 0 permits arbitrary vectors, including sums of product waves.

For each \(a\), take the orthogonal eigenspace decomposition of \(C_a\). Write \(E_a(u_a)\) for the eigenspace belonging to an available eigenvalue \(u_a\).

The complete product space decomposes as

\[
\bigotimes_a\mathbb C^{X_a}
=
\bigoplus_{(u_a)}
\bigotimes_a E_a(u_a).
\]

On each summand,

\[
T^p=\left(\prod_a u_a^{p_a}\right)I.
\]

Consequently, the full simultaneous fixed subspace is exactly

\[
\boxed{
\bigcap_{p\in\Lambda}\ker(T^p-I)
=
\bigoplus_{\substack{(u_a)\\
\forall p\in\Lambda,\ \prod_a u_a^{p_a}=1}}
\bigotimes_a E_a(u_a).
}
\]

This proves two stronger results.

1. A nonzero simultaneous standing wave exists precisely when at least one allowed eigenvalue tuple satisfies all the trip equations.
2. An arbitrary standing wave may be a sum of vectors from several qualifying tensor-product eigenspaces.

Thus the product-wave restriction does not lose the existence test under the stated independent-factor construction. It does omit the general form of the standing wave.

## B3. Exact cancellation and boundedness

The document encounters four mathematically distinct properties.

| Property | Exact condition |
|---|---|
| Standing | \(C\psi=\psi\), with \(\psi\ne0\) |
| Bounded accumulated sums | \(P\psi=0\) |
| Average tending to zero | \(P\psi=0\) |
| Exact cancellation after \(R\) terms | \(P\psi=0\) and \(\mu^R=1\) for every contributing nonfixed eigenvalue |

The boundedness equivalence follows from the orthogonal decomposition into \(RP\psi\) and a bounded remainder.

A wave failing to stand need not satisfy any of the final three properties.

## B4. Exactness and numerical precision

Every printed mathematical bound in N3a and N3b is an exact inequality.

Every exponential, product and integer condition in N4a, N6, N7b, N8 and N9 is exact.

The limits in N3b and N8 are proved limits. They make no finite-step approximation.

No numerical physical constant, measured slope or uncertainty is printed in the supplied document. No rounded value enters any of its printed proofs.

The two-turn calculation in N8 is a restricted use case. It does not establish that there are exactly two turns in the Geometry.

---

# C. Consistency

## C1. Mathematical statements against one another

**No pair of the eight mathematical statements contradicts each other.**

The following distinctions explain the apparent tensions.

| Items | Finding |
|---|---|
| N1 and N2 | The zero vector satisfies the algebraic equality in N2 and is excluded by N1. The statements are consistent. |
| N2 and N3a | A nonzero eigenvector with \(\mu\ne1\) fails the in-step condition. Its accumulated sum remains bounded. |
| N3a and N3b | The single-eigenvalue result is consistent with the general projection limit. |
| N4 and N4a | N4 supplies a particular factor. N4a establishes its unit modulus. |
| N6 and N8 | Individual readings can fail the whole-multiple condition while their sum satisfies it for the joint trip. |
| N7a and N7b | The two definitions give distinct predicates for suitable spectra. |
| N8 and N9 | Joint standing in N8 satisfies N9 when the specified collection imposes compatible equations. |
| N9 and N9a | N9 gives a conditional classification. N9a leaves its geometric input unspecified. |

## C2. Statements against their labels

**N3b — MATHEMATICS.** The theorem is true. The printed proof omits the absent-\(1\)-eigenvalue case.

**N7b — MATHEMATICS.** The theorem is true. The printed proof establishes the unrestricted-factor example and omits the added given-table justification.

**N5b — OBSERVED.** The supplied text identifies a source and reports a calibration conclusion. It contains no actual instrument readings or calibration calculation to verify against the label's stated meaning.

**N9a — NOT FIXED.** Correct within the supplied document. The stronger claim about everything on file is unavailable for verification.

## C3. Prose and DIFFERENCE lines against the mathematics

### S1

The document defines table-relative existence. Unqualified existence remains dependent on the missing selection of trips.

### S3

The unrestricted cancellation sentence exceeds both N3a and N3b. Exact cancellation, bounded sums, zero limiting average and failure to stand are distinct conditions.

### S4

The independence of the action-dependent factor is established. The additional statement that the standing criterion selects nothing without that particular factor is unsupported by N1 and N2 and fails for \(C=I\).

### S5

The conversion \(A=2\pi J\) is exact. The meaning and independent construction of the action and the calibration of \(s\) are unavailable.

### S7

The mathematical distinction between individual and joint standing is established. The temporal clause has no corresponding mathematics in the supplied document.

### S8

The exact mathematical result is that an individually nonstanding eigenvector can participate in a jointly standing product wave.

Three additional claims remain unsupported by that result:

1. That the individual factor itself acquires existence under N1 by participating in the product.
2. That the mechanism is cancellation or transport of frequency components.
3. That the exclusion of its individual trip suffices to allow its participation.

The exact trip equations in N9 decide the third point once \(\Lambda\) is supplied.

## C4. Finite-set consistency

If section 0's finite-set restriction applies to \(\Lambda\), the collection containing every positive repetition of the all-ones list is outside that setting whenever \(\mathcal A\) is nonempty.

This does not invalidate the second implication in N9. Its conclusion already follows from inclusion of the base list and remains valid for every finite collection of its repetitions containing that list.

---

**14 items checked — 6 TRUE, 0 FALSE, 2 TRUE BUT THE PROOF HAS A GAP, 6 non-MATHEMATICS items.**