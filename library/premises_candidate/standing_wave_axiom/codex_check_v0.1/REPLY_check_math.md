# Mathematical audit of the standing-wave axiom, version 0.1

I checked all **14 items**, of which eight are labelled MATHEMATICS.

The most consequential finding concerns **N8**. Failure to be standing does not imply exact cancellation. N3a itself supplies the mathematical distinction.

The second concerns **N7b**. The converse fails as a general implication between phase conditions, but the stated counterexample is unavailable for some of the trip tables permitted by the setting.

## Preliminary audit

### Scope and provenance

This check uses only the supplied document. No external files, Lean proofs, observation registers or other documents have been consulted.

The following references are unavailable for independent verification.

- `tripPhase_not_implied`
- `electric_turn_action`
- `wave_exists_iff_wholeTurn`
- `wave_exists_iff_int`
- `wholeTurn_iff`
- The Lean declarations `DSpace` and `DJoint`, beyond the fragments printed here.
- M16a, M16b and M17a of the file of premise 2. M17a is mentioned in the task instructions but is not explicitly cited in the supplied document.
- The register entry AN-1 and its underlying page images and measurements.
- The external proof-gate and proof-chain documents mentioned in the standing instructions.

The mathematics that can be established independently of those references is checked below.

### Premise table

| Premise | Label | Reference | Audit finding |
|---|---|---|---|
| \(X\) finite and nonempty | Mathematical setting | §0 | Explicit |
| Waves are vectors in \(\mathbb C^X\) | Mathematical setting | §0 | Explicit |
| \(C^\dagger C=I\) | Mathematical setting | §0 | Explicit |
| \(s>0,\ A\in\mathbb R\) | Mathematical setting | §0 | Explicit |
| \(J=A/(2\pi)\) | Definition | §0, N5a | Explicit |
| Standing means the specified fixed-vector condition | Definition | N1 | Explicit for nonzero waves |
| Physical existence is determined by standing | UNTRACED as an independently derived physical premise | S1, N1 | Introduced through the definition |
| The trip factor is \(e^{iA/s}\) | MODEL PREMISE | N4 | Explicitly identified |
| The observational identification of \(s\) | OBSERVED claimed | N5b | Source evidence and identification calculation unavailable |
| Independent tensor-factor trip operators | Mathematical setting | §2 | Explicit |
| Which trips are closed paths | NOT FIXED | N9a | Explicitly unresolved |

### Law list

| Statement | Status | What rests on it | Audit disposition |
|---|---|---|---|
| Trip tables are unitary | Stated mathematical hypothesis | Norm preservation, spectral decomposition and phase bounds | All mathematical uses are conditional on the stated setting |
| Physical existence is standing | Definition carrying physical content | Interpretation of N1–N9 | No independent physical derivation supplied |
| Trip action determines its phase by N4 | MODEL PREMISE | N6 and the reading interpretation of N8 | Conditional on N4 |
| Planck's action fixes \(s\) | OBSERVED claimed | Physical calibration of the unit | Identification unavailable for verification |
| Turns act independently on tensor factors | Stated mathematical hypothesis | N7a–N9 | Conditional on the §2 setting |
| Membership in \(\Lambda\) identifies closed paths | NOT FIXED | Which standing conditions actually apply | Geometry determining membership unavailable |
| Failure to stand implies exact cancellation | UNTRACED generalization | N8 and its DIFFERENCE line | Does not follow from N3a |
| Past and future interference reduces to a trip in \(t\) | UNTRACED here | S7 interpretation | Depends on unavailable material |

No outside physical law is used in the mathematical check. The distinction between a stated mathematical hypothesis and a physical derivation is maintained throughout.

### Two preliminary issues in §0

**1. The domain of \(R\).** The finite sum requires a positive integer \(R\). Section 0 prints \(R\geq1\) without expressly specifying integrality.

All finite-sum calculations below use the integer domain implicit in the summation notation. If arbitrary real \(R\geq1\) is intended, the corresponding expressions are undefined.

**2. Finiteness.** The declaration that every set is finite is incompatible literally with the scalar spaces \(\mathbb R,\mathbb C\), the integers and an unrestricted set of repetitions. Its mathematically operative application to finite coordinate sets and finite-dimensional vector spaces is clear. Its application to \(\Lambda\) requires particular attention in N9.

All numerical calculations below are exact. The document contains no numerical experimental values or decimal calculations to reproduce. Every substantive numerical factor and numerical example appearing in its mathematics is checked below.

---

# 1. The axiom

## N1 — DEFINITION

### 1. WELL FORMED?

**YES.**

The trip table, vector and equality are defined. The nonzero restriction is explicit.

The zero vector satisfies \(C0=0\), but N1 excludes it from the domain of its existence definition.

### 2. TRUE?

**NOT APPLICABLE — DEFINITION.**

The definition is mathematically coherent.

It does not establish that any nonzero standing wave exists for an arbitrary trip table.

For example, for every nonempty finite \(X\), take

\[
C=-I.
\]

Then

\[
C\psi=\psi
\iff -\psi=\psi
\iff 2\psi=0
\iff \psi=0.
\]

There are no nonzero standing waves for this table.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS.**

- S1 makes a universal physical assertion about existence.
- N1 defines a mathematical predicate relative to a specified trip table.
- N1 identifies existence and standing within that predicate. S1's word “Only” expressly supplies a necessary condition.

**DIFFERENCE line — CORRECT BUT INCOMPLETE.**

It correctly identifies the dependence on the trip table.

It misses the distinction between defining existence and establishing a physical restriction on existence.

Its reference to N9 also goes too far if understood as saying N9 determines which trip tables must be passed. N9 calculates the consequences of a supplied \(\Lambda\). N9a leaves that set unfixed.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- The universal physical force of “Only”.
- Physical existence independently of the defined predicate.
- Which trip tables physical existence requires a wave to pass.

---

## N2 — MATHEMATICS

### 1. WELL FORMED?

**YES, subject to the integer-domain omission in §0.**

The equality is meaningful for every vector, including zero.

### 2. TRUE?

**TRUE.**

Both directions of the printed proof are valid.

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

Conversely, the document's choice \(R=2\) gives exactly

\[
C^0\psi+C^1\psi=2\psi,
\]

hence

\[
\psi+C\psi=2\psi
\iff C\psi=\psi.
\]

**Numerical recomputation**

| Document | Independent calculation |
|---|---|
| \(R=2\) | \(R=2\) |
| \(\psi+C\psi=2\psi\) | \(\psi+C\psi=2\psi\) |

**Stronger result.** The printed equivalence does not require unitarity. It holds for every linear endomorphism.

Under the stated unitarity hypothesis, even one fixed integer \(R\geq2\) suffices. Indeed,

\[
\begin{aligned}
\sum_{r=0}^{R-1}\|C^r\psi-\psi\|^2
&=
2R\|\psi\|^2
-2\operatorname{Re}
\left\langle\sum_{r=0}^{R-1}C^r\psi,\psi\right\rangle\\
&=0
\end{aligned}
\]

whenever the printed sum equality holds.

Every summand is nonnegative, so the \(r=1\) summand vanishes.

For \(R=1\), the equality is automatic and provides no standing condition.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS MORE.**

- S2 asserts necessity through “only if”.
- N2 proves necessity and sufficiency.
- S2 speaks of trips around a closed turn of Geometry. N2 applies to every trip table, without establishing geometric closure.
- N2 includes the zero vector, which N1 excludes from its existence predicate.

**DIFFERENCE line — ABSENT.**

The additional converse and the absence of geometric closure from the mathematics are unreported.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- “round a closed turn of its Geometry”.
- The identification of the specified trip table with such a closed turn.

The mathematical meaning assigned to “add in step” is fully carried.

---

## N3a — MATHEMATICS

### 1. WELL FORMED?

**YES, subject to the integer-domain omission in §0.**

The denominator is nonzero because \(\mu\neq1\).

The norm is understood as the standard Hermitian norm associated with the adjoint and unitarity in §0.

### 2. TRUE?

**TRUE.**

Unitarity gives

\[
\|\psi\|^2
=\|C\psi\|^2
=\|\mu\psi\|^2
=|\mu|^2\|\psi\|^2.
\]

Since \(\psi\neq0\),

\[
|\mu|=1.
\]

For every nonnegative integer \(r\),

\[
C^r\psi=\mu^r\psi.
\]

Therefore,

\[
\sum_{r=0}^{R-1}C^r\psi
=\left(\sum_{r=0}^{R-1}\mu^r\right)\psi.
\]

The telescoping identity is

\[
(1-\mu)\sum_{r=0}^{R-1}\mu^r=1-\mu^R,
\]

so

\[
S_R(\mu)=\frac{1-\mu^R}{1-\mu}.
\]

The exact norm is

\[
\left\|\sum_{r=0}^{R-1}C^r\psi\right\|
=
\frac{|1-\mu^R|}{|1-\mu|}\|\psi\|.
\]

The triangle inequality gives

\[
|1-\mu^R|
\leq1+|\mu|^R
=1+1
=2.
\]

Hence the printed bound follows exactly.

Finally, because \(\psi\neq0\) and \(1-\mu\neq0\),

\[
S_R(\mu)\psi=0
\iff \mu^R=1.
\]

The proof is valid.

**Numerical recomputation**

| Document | Independent calculation |
|---|---|
| \(|\mu|=1\) | \(|\mu|=1\) |
| \(|1-\mu^R|\leq2\) | \(|1-\mu^R|\leq1+1=2\) |
| \(2\|\psi\|/|1-\mu|\) | \(2\|\psi\|/|1-\mu|\) |

The factor \(2\) is sharp. Take \(\mu=-1\) and any odd \(R\). Then

\[
|1-\mu^R|=|1-(-1)|=2.
\]

**Stronger result.** If \(\mu\) has finite multiplicative order \(q>1\), exact cancellation occurs precisely for positive multiples of \(q\). If \(\mu\) has infinite multiplicative order, exact cancellation never occurs at a finite positive \(R\).

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS.**

- S3 gives an unrestricted cancellation assertion.
- N3a requires an eigenvector.
- N3a gives exact cancellation only under the additional condition \(\mu^R=1\).
- The boundedness result is an additional quantitative statement absent from S3.

**Shared DIFFERENCE line — CORRECT FOR A SINGLE EIGENCOMPONENT, INCOMPLETE GENERALLY.**

The exact-zero condition is correct.

The line misses the distinction between a general nonstanding vector and a nonstanding eigenvector. It also does not explicitly identify the entire class of nonstanding eigenvectors whose sums never vanish.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- Unqualified “cancels”.
- “Otherwise” when applied to every nonstanding vector without further distinction.

The finite sum supplies the mathematical operation corresponding to the stated self-interference.

---

## N3b — MATHEMATICS

### 1. WELL FORMED?

**YES, with one spectral notation omission.**

If \(1\) is not an eigenvalue, the projection \(P\) onto the fixed subspace is still defined and equals zero.

The printed proof indexes \(P_\mu\) over eigenvalues and then writes \(P_1=P\). When \(1\) is absent from the spectrum, there is no indexed term \(P_1\) in that sum. The separately defined projection \(P=0\) covers this case.

### 2. TRUE?

**TRUE.**

The finite-dimensional spectral theorem applies because \(C\) is unitary and therefore normal.

Let \(\sigma(C)\) denote its finite spectrum. Then

\[
C=\sum_{\mu\in\sigma(C)}\mu P_\mu
\]

and

\[
C^r=\sum_{\mu\in\sigma(C)}\mu^rP_\mu.
\]

Thus,

\[
\frac1R\sum_{r=0}^{R-1}C^r\psi
=
\sum_{\mu\in\sigma(C)}
\frac{S_R(\mu)}R P_\mu\psi.
\]

For \(\mu=1\),

\[
S_R(1)=R,
\qquad
\frac{S_R(1)}R=1.
\]

For every \(\mu\neq1\),

\[
\left\|\frac{S_R(\mu)}R P_\mu\psi\right\|
\leq
\frac{2\|P_\mu\psi\|}{R|1-\mu|}.
\]

Each such term tends to zero. There are finitely many of them.

When \(1\) is absent, every term tends to zero and \(P\psi=0\), giving the same conclusion.

The absent-eigenvalue case requires no additional hypothesis.

**Numerical recomputation**

| Document | Independent calculation |
|---|---|
| \(S_R(1)/R=1\) implicitly | \(R/R=1\) |
| \(2\|P_\mu\psi\|/(R|1-\mu|)\) | \(2\|P_\mu\psi\|/(R|1-\mu|)\) |

**Stronger result.** Orthogonality gives the exact identity

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi
\right\|^2
=
\frac1{R^2}
\sum_{\mu\neq1}
\frac{|1-\mu^R|^2}{|1-\mu|^2}
\|P_\mu\psi\|^2.
\]

Consequently,

\[
\left\|
\sum_{r=0}^{R-1}C^r\psi-RP\psi
\right\|
\leq
2\left(
\sum_{\mu\neq1}
\frac{\|P_\mu\psi\|^2}{|1-\mu|^2}
\right)^{1/2}.
\]

This proves the boundedness of the entire nonstanding component, with no restriction on the number of eigenvalues.

The exact finite-sum cancellation criterion for an arbitrary vector is

\[
\sum_{r=0}^{R-1}C^r\psi=0
\]

if and only if

\[
P\psi=0
\]

and

\[
\mu^R=1
\quad\text{for every }\mu\neq1
\text{ with }P_\mu\psi\neq0.
\]

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS.**

- S3 speaks of cancellation.
- N3b establishes convergence of an average.
- The average tends to zero precisely when \(P\psi=0\).
- A nonstanding vector can have \(P\psi\neq0\).

**Instance.** Take

\[
C=
\begin{pmatrix}
1&0\\
0&-1
\end{pmatrix},
\qquad
\psi=
\begin{pmatrix}1\\1\end{pmatrix}.
\]

Then

\[
C\psi\neq\psi,
\qquad
P\psi=
\begin{pmatrix}1\\0\end{pmatrix}.
\]

The sum is exactly

\[
\sum_{r=0}^{R-1}C^r\psi
=
\begin{cases}
(R,0)^{\mathsf T},&R\text{ even},\\
(R,1)^{\mathsf T},&R\text{ odd}.
\end{cases}
\]

It never vanishes.

**Shared DIFFERENCE line — CORRECT BUT INCOMPLETE.**

Its statement about bounded and linearly growing components follows from the printed proof.

It misses three distinctions.

- A nonstanding wave can contain a standing component.
- Exact cancellation of a general vector requires simultaneous cancellation of every supported nonstanding eigencomponent and absence of a standing component.
- Convergence of the average does not establish convergence of the unnormalized sum.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- Unqualified exact cancellation.
- Cancellation of every wave failing \(C\psi=\psi\).
- Any assertion that the unnormalized sum necessarily tends to zero.

---

## N4 — MODEL PREMISE

### 1. WELL FORMED?

**YES as a stipulated eigenvector equation.**

The quantities in

\[
C\psi=e^{iA/s}\psi
\]

are defined.

Two aspects of its scope remain unspecified.

- How \(A\) is assigned to a trip.
- Whether a fixed trip table carries the same action for every wave or the premise concerns only particular waves.

These alternatives have different mathematical consequences.

### 2. TRUE?

**NOT APPLICABLE — MODEL PREMISE.**

The equation is consistent with §0.

For any real \(A\), positive \(s\) and finite nonempty \(X\), the matrix

\[
C=e^{iA/s}I
\]

is unitary and satisfies N4 for every vector.

If N4 is asserted for every vector with the same \(C,A,s\), linearity forces exactly that scalar matrix.

If it is asserted only for selected waves, it places those waves in the specified eigenspace.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**AGREES**, with the no-loss consequence supplied by N4a.

**DIFFERENCE line — PARTLY CORRECT.**

It correctly identifies that N1 does not imply N4.

This can be checked directly, without Lean. Take

\[
C=I,\qquad A=\pi s,\qquad\psi\neq0.
\]

Then

\[
C\psi=\psi
\]

and N2 holds, whereas

\[
e^{iA/s}=e^{i\pi}=-1.
\]

Thus N4 fails for this assignment.

The exact content of `tripPhase_not_implied` is unavailable.

The phrase “selects nothing unless the trip's factor is \(e^{iA/s}\)” goes beyond the demonstrated nonimplication. N1 and N2 select the fixed subspace of \(C\). They do not select the action-to-phase correspondence.

The DIFFERENCE line also misses the scope distinction concerning whether \(A\) is common to all waves of a trip table.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

The asserted phase is carried by N4 as a premise. Its derivation from the preceding mathematics is absent.

The physical assignment of the trip's action is also absent.

---

## N4a — MATHEMATICS

### 1. WELL FORMED?

**YES.**

The exponential and eigenvalue assertions are well defined.

The parenthetical phrase “unitary on that wave” is informal. Norm preservation on a particular vector and unitarity of the full operator are different mathematical properties.

### 2. TRUE?

**TRUE BUT THE PROOF HAS A GAP.**

Both mathematical assertions are true. The printed item ends with a proof symbol without providing the proof.

The missing steps are as follows.

Because \(A/s\) is real,

\[
\begin{aligned}
|e^{iA/s}|^2
&=e^{iA/s}\overline{e^{iA/s}}\\
&=e^{iA/s}e^{-iA/s}\\
&=e^0\\
&=1.
\end{aligned}
\]

Therefore,

\[
|e^{iA/s}|=1.
\]

For the second assertion,

\[
\|\psi\|^2
=\langle\psi,C^\dagger C\psi\rangle
=\|C\psi\|^2
=|\mu|^2\|\psi\|^2.
\]

Since \(\psi\neq0\),

\[
|\mu|=1.
\]

**Numerical recomputation**

| Document | Independent calculation |
|---|---|
| \(|e^{iA/s}|=1\) | \(\sqrt{e^0}=1\) |
| \(|\mu|=1\) | \(\sqrt{\|\psi\|^2/\|\psi\|^2}=1\) |

For a nonzero eigenvector, the restriction of \(C\) to its one-dimensional invariant span is unitary precisely when \(|\mu|=1\).

Preserving the norm of one vector alone does not imply global unitarity. For example,

\[
D=
\begin{pmatrix}
1&0\\
0&2
\end{pmatrix}
\]

preserves the norm of \((1,0)^{\mathsf T}\), although

\[
D^\dagger D=
\begin{pmatrix}
1&0\\
0&4
\end{pmatrix}
\neq I.
\]

This distinction does not invalidate either printed mathematical assertion.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS.**

- N4a establishes the no-loss property.
- It does not derive the particular phase assignment.
- Its second assertion applies to every eigenvalue of every unitary trip table.

**Shared DIFFERENCE line — INCOMPLETE.**

It identifies the independent phase premise but misses the distinction between norm preservation on an eigenvector and global unitarity.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

Within N4a alone, the particular assignment \(A\mapsto e^{iA/s}\) is not established.

N4 carries that assignment as a premise.

---

## N5a — DEFINITION

### 1. WELL FORMED?

**YES.**

The denominator \(2\pi\) is nonzero. The quantity \(A\) is real.

The definition repeats §0 exactly.

### 2. TRUE?

**NOT APPLICABLE — DEFINITION.**

The algebraic equivalence is exact:

\[
J=\frac{A}{2\pi}
\iff
2\pi J=A.
\]

**Numerical-factor recomputation**

| Document | Independent calculation |
|---|---|
| \(A=2\pi J\) | \(2\pi(A/(2\pi))=A\) |

No approximation to \(\pi\) is required.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS.**

- The algebraic relationship between \(A\) and \(J\) is fully carried.
- The physical meaning of trip action is not derived.
- The unit identification belongs to N5b.

**DIFFERENCE line — CORRECT BUT INCOMPLETE.**

The absence of a mathematical construction of trip action is correctly identified.

The cited result `electric_turn_action` is unavailable. Neither \(J_Q\) nor the electric-turn construction is defined in this document.

Consequently, the claimed electric-turn derivation cannot be verified here.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- The physical meaning of “the trip's action”.
- The operational meaning of the turn's “reading”.
- The identification of \(s\) with an observationally fixed unit.

---

## N5b — OBSERVED

### 1. WELL FORMED?

**GAP.**

The citation is identifiable, but the supplied item does not contain the observational quantities or the mathematical map from those quantities to \(s\).

Missing elements include:

- The measured stopping potentials.
- The measured frequencies.
- The printed slopes.
- Their units and uncertainties.
- The calculation identifying the measured quantity with \(s\).
- The normalization connecting that quantity to the factor \(A/s\).

### 2. TRUE?

**NOT APPLICABLE — OBSERVED CLAIM.**

The claimed observational identification cannot be independently verified from the supplied material.

The item itself states that the numerical value is unused.

The figures 1916, 7 and 355 are bibliographic identifiers, with no numerical calculation attached.

A further distinction is required for the label. Recorded measurement pairs, a slope computed from those measurements and a physical identification of that slope are separate evidentiary steps.

Only the first is expressly described as an instrument registration.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**AGREES as an assertion about the unit.**

N5b repeats the claimed identification and adds a source attribution.

**Shared DIFFERENCE line — INCOMPLETE.**

It discusses the absence of an action definition and the electric-turn citation.

It misses the unavailable observational calculation connecting the cited measurements to the particular unit \(s\).

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

“s is the unit fixed by Planck's action.”

That is the claimed observation-based identification. No supporting mathematical calculation is supplied.

---

## N6 — MATHEMATICS

### 1. WELL FORMED?

**YES.**

The nonzero restriction, real reading, positive unit and required eigenvector equation are explicit.

The standing predicate is defined by N1.

### 2. TRUE?

**TRUE.**

By N5a,

\[
A=2\pi J.
\]

Under N4,

\[
C\psi=e^{2\pi iJ/s}\psi.
\]

Subtracting \(\psi\) gives

\[
C\psi-\psi
=
\left(e^{2\pi iJ/s}-1\right)\psi.
\]

Because \(\psi\neq0\),

\[
C\psi=\psi
\iff
e^{2\pi iJ/s}=1.
\]

For real \(x\),

\[
e^{2\pi ix}=1
\iff
x\in\mathbb Z.
\]

Taking \(x=J/s\),

\[
e^{2\pi iJ/s}=1
\iff
\frac Js\in\mathbb Z
\iff
\exists n\in\mathbb Z,\ J=ns.
\]

Every step is valid.

**Exact numerical-factor check**

\[
\frac{2\pi J}{s}
=
\frac{2\pi ns}{s}
=
2\pi n,
\]

and therefore

\[
e^{2\pi in}=1.
\]

This includes \(n=0\), every positive integer and every negative integer.

The cited Lean statements are unavailable. The supplied proof independently establishes the result.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS when S6 is read independently.**

- N6 explicitly requires a nonzero wave.
- N6 explicitly requires the N4 eigenvector equation.
- N6 establishes existence relative to the specified trip table.

Within those conditions, the complete equivalence in S6 is proved.

**DIFFERENCE line — ABSENT.**

The conditional scope is unreported.

In particular, an integer reading alone does not establish that an arbitrary table possesses a nonzero wave satisfying the eigenvector hypothesis.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

No part of the stated equivalence is missing under the hypotheses of N6.

An unconditional claim that every integer reading produces a physical wave would exceed the proof.

**Dependencies:** N1, N4 and N5a. No additional physical law is used.

---

# 2. Several turns

## Audit of the additional setting

The tensor-product construction is mathematically coherent for every finite nonempty family of finite nonempty coordinate sets.

For distinct \(a,b\),

\[
T_aT_b=T_bT_a
\]

because the two operators act on separate factors.

For a product wave,

\[
\|\psi\|
=
\prod_{a\in\mathcal A}\|\psi_a\|>0.
\]

Its nonzero status therefore follows from the stated factor conditions.

Moreover,

\[
T_a\psi
=
\bigotimes_{c\neq a}\psi_c
\otimes C_a\psi_a
=
u_a\psi,
\]

with the factor positions understood as in the original tensor product.

Each \(T_a\) is unitary, as are their integer powers and finite products.

These facts justify the operator calculations used below without introducing additional physical premises.

---

## N7a — DEFINITIONS

### 1. WELL FORMED?

**YES for the two mathematical predicates.**

The finite index set and every \(u_a\) are defined.

The displayed Lean fragment for `DJoint` contains an argument `whole`. Its identification with the product of the phases is stated through the accompanying mathematics. The underlying Lean implementation is unavailable.

### 2. TRUE?

**NOT APPLICABLE — DEFINITIONS.**

Both predicates are mathematically coherent.

They have distinct operator interpretations:

\[
\forall a,\quad T_a\psi=\psi
\]

and

\[
\left(\prod_aT_a\right)\psi=\psi.
\]

These follow directly from the product-wave hypothesis.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS LESS.**

- S7 includes standing in all internal dimensions.
- N7a supplies two possible mathematical readings.
- Neither reading resolves which condition applies.
- The past and future clause has no corresponding mathematics in this item.
- N7a explicitly restricts its predicates to product waves.

**DIFFERENCE line — CORRECT IN IDENTIFYING THE AMBIGUITY, INCOMPLETE IN ITS TIME CLAIM.**

The two readings are correctly distinguished.

The assertion that past and future interference is a trip in \(t\) requires additional mathematics. The cited M16a and M16b are unavailable.

The line also misses the restriction to product waves and the absence of any mathematical identification of all internal dimensions with the supplied turns.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- “we need”, as a requirement selecting one predicate.
- “all internal dimensions”, as an identification with the supplied coordinate factors.
- “it can't interfere with itself in the past and future.”

---

## N7b — MATHEMATICS

### 1. WELL FORMED?

**GAP IN THE QUANTIFICATION OF THE CONVERSE.**

The setting supplies particular trip tables \(C_a\) before the product wave and its eigenvalues are introduced.

The printed converse claims failure whenever there are at least two turns. It does not distinguish fixed trip tables from freely variable phase assignments.

That distinction changes the truth value.

### 2. TRUE?

**FALSE as written for every setting of the supplied trip tables.**

The forward implication is universally true.

If

\[
u_a=1
\]

for every \(a\), then

\[
\prod_{a\in\mathcal A}u_a
=
\prod_{a\in\mathcal A}1
=1.
\]

The printed counterexample establishes that the converse fails as an unrestricted implication between unit-modulus phase assignments.

It does not establish failure for every given family of trip tables.

### Counterexample class

Take any finite family with

\[
|\mathcal A|\geq2
\]

and choose

\[
C_a=I_{X_a}
\]

for every \(a\), with arbitrary nonempty finite \(X_a\).

For each nonzero factor wave,

\[
C_a\psi_a=\psi_a=u_a\psi_a
\]

forces

\[
u_a=1.
\]

Thus every permitted product wave satisfies both predicates.

The converse holds throughout this class.

### Smallest concrete instance

Let

\[
\mathcal A=\{a,b\},
\qquad
X_a=X_b=\{0\},
\]

and

\[
C_a=C_b=[1].
\]

Choose

\[
\psi_a=\psi_b=1.
\]

Then

\[
u_a=u_b=1,
\qquad
u_au_b=1.
\]

There is no admissible choice with \(u_a=u_b=-1\) for these tables.

This uses the smallest number of turns covered by the asserted converse failure and the smallest possible coordinate sets.

### What the printed proof does establish

If the tables are allowed to vary, take

\[
C_a=-I,\qquad C_b=-I,
\]

and identity tables on all remaining factors.

Then every nonzero factor vector is an eigenvector with the required phase.

**Numerical recomputation**

| Document | Independent calculation |
|---|---|
| \((-1)(-1)=1\) | \((-1)(-1)=+1\) |
| All remaining factors \(1\) | \(1^{|\mathcal A|-2}=1\) |
| Full product \(1\) | \((-1)^2 1^{|\mathcal A|-2}=1\) |

The arithmetic is exact.

For a fixed family of trip tables, the precise condition for a counterexample is the existence of a selection

\[
u_a\in\sigma(C_a)
\]

such that

\[
\prod_a u_a=1
\]

and at least one selected \(u_a\neq1\).

The cardinality of \(\mathcal A\) alone does not establish this.

**Quantifier finding:** If N7b is intended solely as a logical nonimplication over the class of all allowed tables, that result is TRUE. The unrestricted wording about failure whenever there are at least two turns is the source of the FALSE verdict in this audit.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS SOMETHING ELSE.**

- S7 states a standing-wave requirement and a temporal interference restriction.
- N7b investigates logical relations between two candidate interpretations of the standing requirement.
- It establishes no temporal interference result.

**Shared DIFFERENCE line — INCOMPLETE.**

It correctly explains the ambiguity in S7.

It misses the spectral availability condition required by the printed counterexample when tables are fixed.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- Which of the two standing predicates is physically required.
- The identification of turns with all internal dimensions.
- The entire past and future restriction.

---

## N8 — MATHEMATICS

### 1. WELL FORMED?

**GAP IN THE CANCELLATION CLAUSE.**

The two-turn eigenvalue calculation is well defined for distinct \(a,b\).

The phrase “its trips cancel” supplies neither a trip count \(R\) nor a limiting operation. N3a distinguishes exact finite cancellation from boundedness, and N3b concerns an average.

These are different statements.

The final reading calculation introduces \(J_a,J_b\) through explicit phase equations. It is mathematically meaningful as a conditional calculation with real readings and the common positive unit \(s\).

### 2. TRUE?

**FALSE.**

The joint-standing equivalence is true. The reading equivalences are true. The unrestricted parenthetical cancellation assertion is false.

### Check of the joint-standing proof

By the product-wave hypothesis,

\[
T_aT_b\psi
=
T_a(u_b\psi)
=
u_bT_a\psi
=
u_au_b\psi.
\]

Since \(\psi\neq0\),

\[
T_aT_b\psi=\psi
\iff
u_au_b=1.
\]

Since \(|u_a|=1\),

\[
u_a\overline{u_a}=1
\]

and therefore

\[
u_au_b=1
\iff
u_b=\frac1{u_a}
=\overline{u_a}.
\]

Furthermore,

\[
u_a\neq1
\implies
C_a\psi_a\neq\psi_a.
\]

Every one of these steps is valid.

### Counterexample class to cancellation

Choose any irrational real number \(\alpha\), any nonempty finite factor sets and

\[
u_a=e^{2\pi i\alpha},
\qquad
u_b=e^{-2\pi i\alpha}.
\]

Take

\[
C_a=u_aI,
\qquad
C_b=u_bI.
\]

Then

\[
u_a\neq1,\qquad u_au_b=1.
\]

The joint wave is standing, and the individual \(a\)-wave is nonstanding.

Nevertheless, for every positive integer \(R\),

\[
u_a^R=1
\iff
R\alpha\in\mathbb Z.
\]

Because \(\alpha\) is irrational, this never occurs.

Consequently,

\[
\sum_{r=0}^{R-1}C_a^r\psi_a
=
\frac{1-e^{2\pi iR\alpha}}
     {1-e^{2\pi i\alpha}}\psi_a
\neq0
\]

for every positive integer \(R\).

The standalone trip sum never cancels exactly.

### Smallest concrete instance

Take two singleton coordinate sets and

\[
\psi_a=\psi_b=1,
\]

\[
C_a=[e^{2\pi i\sqrt2}],
\qquad
C_b=[e^{-2\pi i\sqrt2}].
\]

Then

\[
T_aT_b=[1].
\]

The joint wave exists according to N1.

For \(R=1\), the standalone sum is

\[
1.
\]

For \(R=2\), it is

\[
1+e^{2\pi i\sqrt2}\neq0.
\]

For every positive integer \(R\), its exact value remains nonzero by the irrationality of \(\sqrt2\).

This instance has the smallest possible factor dimensions and the required two turns.

### Check of the reading calculation

Under the stated phase assignments,

\[
\begin{aligned}
u_au_b
&=e^{2\pi iJ_a/s}e^{2\pi iJ_b/s}\\
&=e^{2\pi i(J_a+J_b)/s}.
\end{aligned}
\]

Thus

\[
u_au_b=1
\iff
\frac{J_a+J_b}{s}\in\mathbb Z
\iff
J_a+J_b=ns
\]

for an integer \(n\).

Similarly,

\[
u_a\neq1
\iff
\frac{J_a}{s}\notin\mathbb Z.
\]

Both reading assertions are exact.

For the concrete instance, take

\[
J_a=\sqrt2\,s,\qquad
J_b=-\sqrt2\,s.
\]

Then

\[
J_a+J_b=0=0\cdot s.
\]

The joint reading is an integer multiple with \(n=0\), while the individual readings are not integer multiples.

### Generality of the joint-standing result

The two-factor conclusion extends directly to every nonempty finite family:

\[
\left(\prod_{a\in\mathcal A}T_a\right)\psi=\psi
\iff
\prod_{a\in\mathcal A}u_a=1.
\]

For any subset \(B\subseteq\mathcal A\),

\[
\prod_{a\in\mathcal A}u_a=1
\iff
\prod_{a\notin B}u_a
=
\overline{\prod_{a\in B}u_a}.
\]

Under the common-unit phase assignments,

\[
\prod_a u_a=1
\iff
\sum_a J_a=ns.
\]

No restriction to two internal factors is mathematically necessary for the phase-compensation result.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS SOMETHING ELSE.**

- S8 expressly considers a single-dimensional pattern as a subset of a larger wave.
- N8 treats a tensor factor of a product eigenvector.
- S8 speaks of frequency components cancelling and being carried by other internal spaces.
- N8 proves multiplication of phase factors producing unity.
- S8 considers the possibility that standalone existence depends on participation in a larger standing wave.
- N8 proves joint existence while standalone existence, in the sense of N1, fails.
- S8 contains a likelihood assessment. N8 contains no probability measure.
- N8 restricts the calculation to two factors.

**Shared DIFFERENCE line — PARTLY CORRECT.**

The necessary exclusion of the individual one-turn test follows from N9.

The following parts of the line exceed the mathematics.

1. The identification of phase compensation with frequency-component cancellation.
2. The unrestricted assertion that the individual pattern cancels.
3. The identification of the author's multiple-trip carrier hint with the specific two-factor situation in N8.
4. Any implication that excluding the individual test suffices for joint existence.
5. Any inferred stability result.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- “very unlikely”.
- “chance”, as a probability statement.
- “a subset of the full standing wave”, beyond the particular product-factor construction.
- “frequency components cancel in that one wave”.
- “are carried by other internal spaces”.
- The general existence equivalence for arbitrary patterns participating in larger waves.
- The author's expressions of doubt and requirement to allow the idea.

**Dependencies:** The joint-phase result uses the §2 setting and N1. Its reading interpretation additionally uses the supplied phase assignments. Its cancellation claim receives no support from N3a without a root-of-unity condition.

---

## N9 — MATHEMATICS

### 1. WELL FORMED?

**YES for the algebraic theorem, with two scope qualifications.**

First, \(\Lambda\) is mathematically meaningful as a set of nonnegative integer lists. Its geometric membership criterion is unavailable, as N9a acknowledges.

Second, the wording “the list with every \(p_a=1\) and its repetitions” permits an interpretation involving infinitely many distinct lists, in conflict with the literal finiteness statement in §0.

The algebraic proof works for finite or infinite \(\Lambda\), because it establishes the equivalence separately for each list.

### 2. TRUE?

**TRUE.**

For every turn and every nonnegative integer \(p_a\), induction gives

\[
T_a^{p_a}\psi=u_a^{p_a}\psi.
\]

This includes \(p_a=0\), for which

\[
T_a^0\psi=\psi,
\qquad
u_a^0=1.
\]

Applying the product of operators gives

\[
T^p\psi
=
\left(\prod_a u_a^{p_a}\right)\psi.
\]

Since \(\psi\neq0\),

\[
T^p\psi=\psi
\iff
\prod_a u_a^{p_a}=1.
\]

Universal quantification over \(\Lambda\) proves the printed equivalence.

### First special case

Suppose \(\Lambda\) includes the coordinate list \(e_a\) for every turn.

Then

\[
\prod_bu_b^{(e_a)_b}
=
u_a^1\prod_{b\neq a}u_b^0
=u_a.
\]

Consequently, passing every required trip implies

\[
u_a=1
\]

for every \(a\).

Conversely, if every \(u_a=1\), then

\[
\prod_a1^{p_a}=1
\]

for every list.

The equivalence remains true when \(\Lambda\) contains additional lists.

### Second special case

Let \(\mathbf1\) denote the list whose entries are all one.

If \(\mathbf1\in\Lambda\) and every other list in \(\Lambda\) is a repetition \(k\mathbf1\), then

\[
\prod_a u_a^{k}
=
\left(\prod_a u_a\right)^k.
\]

The primitive list \(k=1\) requires

\[
\prod_a u_a=1.
\]

That equality implies the condition for every nonnegative repetition.

The second special case is true on its stated inclusion of the primitive list.

**Numerical recomputation**

| Document | Independent calculation |
|---|---|
| Individual list entries \(1,0\) | \(u_a^1\prod_{b\ne a}u_b^0=u_a\) |
| Joint list entries all \(1\) | \(\prod_a u_a^1=\prod_a u_a\) |
| Repetition \(k\) | \(\prod_a u_a^k=(\prod_a u_a)^k\) |

### Boundary cases

**Empty \(\Lambda\).** Both universally quantified conditions are vacuously true.

**Zero list.** The associated joint trip is the identity and imposes no restriction.

**One turn.** The two displayed special cases coincide when the one-trip list is present.

**Repetitions excluding the primitive trip.** The result can differ from the second printed case.

For example, with one factor,

\[
\Lambda=\{(2)\},
\qquad
u=-1,
\]

one has

\[
u^2=(-1)^2=1,
\qquad
u\neq1.
\]

The distinction matters for the carrier hint in the DIFFERENCE line.

### Stronger general result for repeated joint trips

Suppose the permitted trips are \(k\mathbf1\) for positive integers \(k\) in a nonempty finite set \(K\).

Put

\[
U=\prod_a u_a,
\qquad
g=\gcd(K).
\]

Then

\[
\forall k\in K,\quad U^k=1
\iff
U^g=1.
\]

One direction follows because \(g\) divides every \(k\).

For the other, Bézout's identity supplies integers \(m_k\) satisfying

\[
g=\sum_{k\in K}m_kk.
\]

Since \(U\neq0\),

\[
U^g
=
\prod_{k\in K}(U^k)^{m_k}
=1.
\]

The primitive joint-standing requirement follows whenever \(g=1\), even if the primitive list itself is absent.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS MORE.**

- N9 establishes an exact condition for every supplied collection of joint-trip lists.
- S8 does not specify such a collection.
- N9 gives an additional necessary obstruction to the proposed standalone nonstanding pattern.
- N9 does not establish frequency transport, probability or stability.

**Shared DIFFERENCE line — PARTLY CORRECT.**

For \(u_a\neq1\), membership \(e_a\in\Lambda\) indeed precludes simultaneous standing for every required trip.

The line misses the following points.

**First, exclusion is insufficient.** Consider

\[
\Lambda=\{(1,1),(2,1)\}.
\]

Neither individual coordinate list belongs to this set.

The requirements are

\[
u_au_b=1,
\qquad
u_a^2u_b=1.
\]

Dividing the second equation by the first gives

\[
u_a=1,
\]

and then

\[
u_b=1.
\]

The possibility considered in N8 is therefore excluded even though the individual one-trip test is absent.

**Second, failure of a required standing test does not establish exact cancellation.** N3a gives the additional condition.

**Third, closure over multiple trips is distinct from compensation by another turn.** The one-factor example

\[
u=-1,\qquad \Lambda=\{(2)\}
\]

already establishes closure over two trips without any compensating second factor.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

- Which lists represent the actual closed paths of Geometry.
- The asserted relationship between phase compensation and carrying frequency components.
- Probability.
- Stability.
- The identification of a particular carrier mechanism with the author's hint.

**Dependencies:** §2 and N1. Apart from the supplied geometric interpretation of \(\Lambda\), the algebra introduces no further physical premise.

---

## N9a — NOT FIXED

### 1. WELL FORMED?

**YES as a statement of missing information.**

The object \(\Lambda\) has been introduced in N9.

Its members have a mathematical type, and its intended physical interpretation is stated.

### 2. TRUE?

**NOT APPLICABLE — NOT FIXED.**

Within the supplied document, no construction determines membership in \(\Lambda\).

That local finding is verified.

The broader assertion that nothing elsewhere on file fixes it cannot be checked under the supplied evidence limit.

### 3. DOES IT SAY WHAT THE SENTENCE SAYS?

**M SAYS SOMETHING ELSE.**

N9a identifies an unresolved input to the mathematical analysis.

S8 describes a possible phenomenon. It does not expressly identify the closed-path selection problem.

**Shared DIFFERENCE line — INCOMPLETE.**

It identifies one necessary restriction on \(\Lambda\).

It does not establish the full collection of restrictions, nor does it derive \(\Lambda\) from Geometry.

The two additional quoted hints require separate treatment.

**HINT — msg_2154:** “it needs to be stable”

No stability predicate or stability calculation appears in N8 or N9.

**HINT — msg_2154:** “My gut feeling is that the carrier wave can close over multiple trips”

N9 accommodates repeated-trip conditions. N8 concerns two-factor phase compensation. Their identification is not established.

### 4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS?

The actual Geometry selecting the closed paths, the proposed carrier mechanism and the stability requirement remain without supporting mathematics in the supplied document.

---

# A. Hidden premises

The following list distinguishes omitted mathematical conventions, unstated restrictions and physical identifications.

| Item | Hidden premise or missing condition | Consequence |
|---|---|---|
| N2 | \(R\) is a positive integer | Required for the finite summation |
| N3a | Positive integer \(R\) | Required for the powers and finite sum |
| N3a | Standard Hermitian norm | Required for the norm-preservation argument |
| N3b | Finite-dimensional spectral theorem for normal complex operators | Valid mathematical theorem whose hypotheses follow from §0 |
| N3b | Absent eigenvalue \(1\) contributes zero | Required for literal coverage of the printed spectral notation |
| N4a | Real-exponential conjugation identity and the unitary norm identity | Valid mathematics, with proof omitted |
| N6 | Periodicity and exact integer kernel of \(x\mapsto e^{2\pi ix}\) | Valid mathematical theorem explicitly invoked |
| N7b | The necessary eigenvalues are available in the given trip tables | Missing for the universal converse-failure assertion |
| N8 | \(u_a\) has finite multiplicative order | Necessary for exact cancellation at some finite positive trip count |
| N8 | The chosen \(R\) is divisible by that order | Necessary for exact cancellation at the specified count |
| N8 | A tensor factor represents the stated spatial pattern | Required for the physical interpretation |
| N8 | Phase multiplication represents the stated frequency-component mechanism | No derivation supplied |
| N9 | The primitive all-ones list is included in its second special case | Present in the wording, essential unless another condition such as coprime repetitions supplies it |
| N9 | The supplied lists really are closed paths | Required for the geometric interpretation and left unfixed |
| N9 DIFFERENCE | Excluding an individual list permits the proposed compensation | Necessary exclusion established, sufficiency absent |
| N9 DIFFERENCE | Multiple-trip closure can be identified with two-factor compensation | No derivation supplied |

The tensor-product structure and commuting operators are expressly provided in §2. They are additional stated hypotheses of that section, with their mathematical consequences verified above.

N4's phase assignment is an explicit model premise. It is correctly disclosed in N6.

No external physical law is needed to establish any of the valid algebraic results.

---

# B. Generality and approximations

## B1. Restrictions on generality

### N1

Applies to nonzero waves relative to one trip table.

It supplies no unconditional existence theorem.

### N2

Holds for all finite dimensions and every positive integer trip count in the stated universal quantification.

The proof is more general than its setting requires.

### N3a

Applies to individual nonstanding eigenvectors.

Its geometric-sum formula cannot be applied with one scalar \(\mu\) to an arbitrary vector having several distinct eigencomponents.

The norm bound is exact and sharp.

### N3b

Applies to arbitrary vectors in every finite dimension.

The convergence holds for each fixed trip table.

The printed bound contains

\[
\frac1{|1-\mu|}.
\]

No uniform bound over every permissible trip table follows when nonunit eigenphases can approach \(1\).

Indeed,

\[
|1-e^{i\theta}|
=
2|\sin(\theta/2)|
\]

can be arbitrarily small for nonzero \(\theta\).

### N4

The scope of the action assignment is unspecified.

A common action assigned to every wave of one trip table forces a scalar operator. An action assignment restricted to selected eigenvectors does not.

### N4a

The no-loss result holds for every real \(A\), every positive \(s\), and every eigenvalue of a unitary matrix in every finite dimension.

### N5a

The conversion is exact for every real \(A\).

### N5b

No numerical calibration or uncertainty calculation is supplied.

### N6

The equivalence is general under its explicit phase and nonzero hypotheses.

There is no restriction to positive integers \(n\).

### N7a–N9

The stated product-wave restriction is significant.

The full tensor-product vector space also contains vectors that are not single product waves.

The standing problem can be evaluated generally without that restriction.

For each tuple of factor eigenvalues

\[
\boldsymbol\mu=(\mu_a)_{a\in\mathcal A},
\]

let

\[
Q_{\boldsymbol\mu}
=
\bigotimes_{a\in\mathcal A}P_{a,\mu_a}
\]

be the corresponding joint orthogonal spectral projection.

Every vector has the finite decomposition

\[
\psi=\sum_{\boldsymbol\mu}Q_{\boldsymbol\mu}\psi.
\]

On each such spectral subspace,

\[
T^pQ_{\boldsymbol\mu}\psi
=
\left(\prod_a\mu_a^{p_a}\right)
Q_{\boldsymbol\mu}\psi.
\]

Orthogonality gives

\[
T^p\psi=\psi
\]

if and only if

\[
\prod_a\mu_a^{p_a}=1
\]

for every tuple with

\[
Q_{\boldsymbol\mu}\psi\neq0.
\]

This holds simultaneously for every \(p\in\Lambda\).

Thus the phase condition extends to arbitrary superpositions through their supported joint eigenvalue tuples.

### N7b

The number of turns alone does not establish availability of compensating phases in fixed trip tables.

### N8

The two-factor calculation is a special case.

The phase-compensation theorem extends to arbitrary finite collections of factors. Its standalone cancellation assertion fails for every infinite-order phase.

### N9

The general theorem covers arbitrary collections of lists, including the empty collection and the zero list.

The two displayed special cases do not exhaust the possible constraints.

The distinction between a primitive trip and its repetitions is mathematically consequential.

## B2. Exactness and approximations

There are **no numerical approximations** in the supplied mathematics.

The following are exact:

\[
|1-\mu^R|\leq2,
\]

\[
\left\|\sum_{r=0}^{R-1}C^r\psi\right\|
\leq
\frac{2\|\psi\|}{|1-\mu|},
\]

and

\[
\left\|\frac{S_R(\mu)}R P_\mu\psi\right\|
\leq
\frac{2\|P_\mu\psi\|}{R|1-\mu|}.
\]

The bound involving \(2\) is sharp.

The limit in N3b is an exact convergence theorem.

Neither an exact inequality nor an exact convergence theorem establishes exact cancellation at a specified finite \(R\).

All phase identities, integer conditions and numerical-factor calculations in this audit retain exact arithmetic.

---

# C. Consistency

## C1. N3a against N8

**Direct mathematical conflict.**

N3a establishes

\[
\sum_{r=0}^{R-1}C_a^r\psi_a=0
\iff
u_a^R=1
\]

for the relevant nonstanding eigenvector.

N8 invokes N3a to assert cancellation from

\[
u_a\neq1.
\]

The implication

\[
u_a\neq1
\implies
\exists R\geq1,\ u_a^R=1
\]

is false.

The irrational-phase counterexample establishes the conflict for an entire class of admissible trip tables.

## C2. N3a against the N9 DIFFERENCE line

The same conflict recurs in the assertion that an individual pattern cancels when its individual trip is required.

The actual consequence of N9 is failure of the standing condition.

Exact cancellation additionally requires the N3a root-of-unity condition.

## C3. N3b against unrestricted interpretations of S3

A nonstanding vector can satisfy

\[
P\psi\neq0.
\]

Consequently, its averaged trip sum has a nonzero limit.

The two-dimensional example in N3b demonstrates this explicitly.

N3a and N3b are mutually consistent. The unrestricted prose interpretation exceeds both.

## C4. N7b against the fixed-table setting

The stated setting permits trip tables whose only eigenvalue is \(1\).

The universal converse-failure assertion cannot hold for those tables.

The unrestricted logical nonimplication between phase predicates remains valid.

## C5. N8 against N9

The valid joint-standing calculation in N8 is consistent with N9.

For

\[
\Lambda=\{(1,1)\},
\]

N9 gives exactly

\[
u_au_b=1.
\]

For

\[
\Lambda=\{(1,0),(0,1)\},
\]

N9 gives

\[
u_a=u_b=1.
\]

These are different choices of required trips. They produce different conditions without algebraic contradiction.

## C6. N9 against the literal finiteness declaration

The collection

\[
\{k\mathbf1:k=1,2,3,\ldots\}
\]

is infinite.

If “and its repetitions” requires every positive repetition to belong to \(\Lambda\), the literal declaration that every set is finite is violated.

The proof of N9 itself remains valid for that infinite collection.

## C7. N1 against N8's DIFFERENCE line

N1 expressly makes existence relative to a trip table.

In N8,

\[
\psi_a
\]

fails existence relative to \(C_a\), while

\[
\psi_a\otimes\psi_b
\]

satisfies existence relative to \(T_aT_b\).

These are distinct vectors tested by distinct operators.

The identification of this result with the standalone pattern itself acquiring existence through participation in the larger wave requires an additional mathematical relationship.

## C8. Item labels

| Item | Label finding |
|---|---|
| N1 | Coherent as a definition. Its physical interpretation carries additional content. |
| N2 | Consistent with MATHEMATICS. |
| N3a | Consistent with MATHEMATICS. |
| N3b | Consistent with MATHEMATICS, subject to the absent-eigenvalue notation issue. |
| N4 | Consistent with MODEL PREMISE. |
| N4a | Both assertions true. The required printed proof is missing. |
| N5a | Consistent with DEFINITION. |
| N5b | OBSERVED identification cannot be established from the supplied observational evidence. |
| N6 | Consistent with MATHEMATICS under its explicit hypotheses. |
| N7a | Consistent with DEFINITIONS. |
| N7b | Universal fixed-table interpretation conflicts with MATHEMATICS. |
| N8 | Cancellation assertion conflicts with MATHEMATICS. |
| N9 | Consistent with MATHEMATICS. |
| N9a | Consistent with NOT FIXED within the supplied document. |

---

# Appendix D. Open Gaps and What Is Required to Close Each

| Exact gap | Why it matters | Current status | What would close it |
|---|---|---|---|
| N1 and N9a — physical existence tests | Determines which waves qualify as standing | Existence is defined relative to supplied tables | A derivation identifying the required trip tables and closed paths from Geometry |
| N3a, N3b and N8 — cancellation | Determines whether a nonstanding component vanishes exactly | Exact root-of-unity criterion and average convergence are established | A derivation that the relevant phases satisfy the required finite-order and trip-count conditions, if exact cancellation is claimed |
| N4 — action-to-phase relationship | Carries the reading condition in N6 | Explicit model premise | A derivation of the phase assignment from the stated underlying objects |
| N4a — missing proof | Required by the document's MATHEMATICS label | Both identities verified independently above | The exponential-modulus and unitary-norm calculations |
| N5a — trip action | Determines what \(J\) measures | Algebraic conversion is defined | A mathematical construction of \(A\) for the specified trip |
| N5b — unit calibration | Determines the numerical and observational identification of \(s\) | Source citation supplied without data | Raw readings, units, uncertainties and the complete identification calculation |
| N7a — temporal condition | Determines the mathematical content of past and future interference | External items cited | The actual temporal trip construction and its interference calculation |
| N7b — available phases | Determines whether compensation occurs for given tables | Abstract phase counterexample verified | Spectral availability of a nontrivial tuple with product one |
| N8 — pattern and frequency components | Determines whether phase compensation establishes the mechanism described in S8 | Tensor-factor calculation established | A mathematical relationship between the relevant patterns, frequency components and their carrying spaces |
| N9 — closed paths | Determines the complete phase constraints | General conditional theorem established | The actual set \(\Lambda\) derived from Geometry |
| N9 DIFFERENCE — carrier closure | Distinguishes repetition of one trip from compensation across turns | Both mechanisms are algebraically possible | The carrier's trip operator and its permitted lists of repetitions |
| N9 DIFFERENCE — stability | Determines the content of the quoted stability hint | No stability calculation supplied | A mathematically specified stability property and its derivation for the relevant waves |

**14 items checked — 5 TRUE, 2 FALSE, 1 TRUE BUT THE PROOF HAS A GAP, 6 non-MATHEMATICS items.**