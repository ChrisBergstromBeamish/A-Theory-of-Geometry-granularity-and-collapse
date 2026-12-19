# Mathematical audit of version 0.4

**14 items checked. All 8 items labelled MATHEMATICS are TRUE.** The two proof steps added in version 0.3 close the gaps identified in the document's account of the previous check.

There are separate findings concerning the definitions, the status of the observation in N5b, the scope of the mathematics and the printed DIFFERENCE lines.

I used only the supplied message. The cited Lean statements, register, earlier versions, observation records and other documents were not supplied. I identify where their absence matters.

## Preliminary check of section 0

| Object | Finding |
|---|---|
| \(X,\psi,C\) | Adequately specified. |
| \(C^\dagger C=1\) | Sufficient for unitarity because \(C\) is square and finite. |
| \(A,s,J\) | Mathematically specified. No mathematical construction of the action from a trip is supplied. |
| \(R\) | Its integer domain is implicit in the finite sum. The condition \(R\geq1\) alone does not specify that domain. |
| Norm and orthogonality | The usual Hermitian inner product on \(\mathbb C^X\) is implicit in the dagger notation. It is not stated separately. |
| “every set is finite” | Literally incompatible with \(\mathbb R,\mathbb C,\mathbb Z\) and the unbounded sequence of trip counts. The finite sets used to index waves and turns cause no difficulty. The scope of this phrase is a drafting gap. |

The truth checks below use the integer trip counts implicit in the sums. No bound on the number of coordinates, turns or trips is introduced.

# 1. The axiom

## N1 — DEFINITION

**1. WELL FORMED?** YES for the stated domain \(\psi\ne0\).

The definition specifies existence relative to a particular \(C\). It does not assign a truth value to existence for the zero wave.

**2. TRUE?** Not applicable. This is a definition.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS LESS.**

- S1 makes an unrestricted assertion about existence.
- N1 defines existence relative to a specified trip table.
- N1 identifies standing and existing for that table. It does not establish that this mathematical condition determines physical existence.

**DIFFERENCE — Partly right.**

The distinction between one table and a collection of tables is correct.

The reference to N9 needs qualification. N9 supplies the condition for a given collection. N9a leaves the actual collection undetermined.

The line also misses the exclusion of the zero wave and the distinction between a definition and an assertion about what exists.

**4. CARRIED BY NO MATHEMATICS.**

The unrestricted physical assertion in “Only standing waves exist.”

---

## N2 — MATHEMATICS

**1. WELL FORMED?** YES, subject to the integer-domain omission in section 0.

The zero wave is included here.

**2. TRUE.**

If \(C\psi=\psi\), induction gives \(C^r\psi=\psi\) for every nonnegative integer \(r\). Therefore

\[
\sum_{r=0}^{R-1}C^r\psi
=\sum_{r=0}^{R-1}\psi
=R\psi.
\]

Conversely, the asserted identity at \(R=2\) gives

\[
C^0\psi+C^1\psi=2\psi,
\]

hence

\[
\psi+C\psi=2\psi
\quad\Longrightarrow\quad
C\psi=\psi.
\]

The printed proof is valid.

| Document | Recomputed |
|---|---|
| \(R=2\) | \(R=2\) |
| \(\psi+C\psi=2\psi\) | \(\psi+C\psi=2\psi\) |

**Stronger result.** Unitarity is unnecessary for the equivalence proved here. The proof works for every linear map on the vector space. The single test \(R=2\) suffices.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS MORE.**

- S2 states a necessary condition.
- N2 proves both necessity and sufficiency for being fixed by \(C\).
- N2 includes the zero wave, for which N1 does not define existence.
- N2 specifies every positive integer trip count.

No DIFFERENCE line is printed. These differences are unreported.

**4. CARRIED BY NO MATHEMATICS.**

The identification of a trip table with a “closed turn of its Geometry” is not constructed here.

---

## N3a — MATHEMATICS

**1. WELL FORMED?** YES, subject to the section 0 conventions.

The exclusions \(\psi\ne0\) and \(\mu\ne1\) cover the divisions used in the proof.

**2. TRUE.**

From unitarity,

\[
\|\psi\|=\|C\psi\|=|\mu|\|\psi\|.
\]

Since \(\|\psi\|\ne0\),

\[
|\mu|=1.
\]

Induction gives \(C^r\psi=\mu^r\psi\). Consequently,

\[
\sum_{r=0}^{R-1}C^r\psi=S_R(\mu)\psi.
\]

The finite geometric identity follows by subtraction,

\[
(1-\mu)S_R(\mu)=1-\mu^R.
\]

Therefore

\[
\left\|\sum_{r=0}^{R-1}C^r\psi\right\|
=
\frac{|1-\mu^R|}{|1-\mu|}\|\psi\|
\leq
\frac{2\|\psi\|}{|1-\mu|}.
\]

Finally,

\[
S_R(\mu)\psi=0
\iff
1-\mu^R=0
\iff
\mu^R=1.
\]

The printed proof is valid.

| Document | Recomputed |
|---|---|
| \(|\mu|=1\) | \(1\) |
| \(|1-\mu^R|\leq2\) | \(1+1=2\) |
| Bound \(2\|\psi\|/|1-\mu|\) | \(2\|\psi\|/|1-\mu|\) |

The constant \(2\) is sharp. Equality occurs whenever \(\mu^R=-1\).

**Additional exact check with \(R=3\).**

| Factor | Direct sum | Geometric expression | Norm for \(\|\psi\|=1\) |
|---|---|---|---|
| \(-1\) | \(1-1+1=1\) | \(2/2=1\) | \(1\) |
| \(i\) | \(1+i-1=i\) | \((1+i)/(1-i)=i\) | \(1\) |

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS LESS.**

S3 speaks generally of cancellation. N3a establishes exact cancellation under a particular algebraic condition for an eigenvector.

**DIFFERENCE — Correct for N3a's domain, incomplete for S3.**

The line correctly identifies \(\mu^R=1\).

It misses the following class of cases. For

\[
\mu=e^{2\pi i\alpha},\qquad \alpha\notin\mathbb Q,
\]

there is no positive integer \(R\) with \(\mu^R=1\).

**Smallest instance.** Take \(X\) with one element, \(C=[e^{2\pi i\sqrt2}]\) and \(\psi=1\). The sum never vanishes at any finite positive trip count.

This is a counterexample to unrestricted exact cancellation in S3. It satisfies N3a.

**4. CARRIED BY NO MATHEMATICS.**

- Unconditional cancellation.
- A physical mechanism for “interferes with itself” beyond the specified addition of vectors.

---

## N3b — MATHEMATICS

**1. WELL FORMED?** YES.

The projection onto the zero subspace exists when \(1\) is absent from the eigenvalues. The added version 0.3 sentence explicitly covers that case.

**2. TRUE.**

The finite-dimensional spectral theorem applies because \(C\) is unitary. Write its distinct eigenvalues as a finite set \(E\). Then

\[
C=\sum_{\mu\in E}\mu P_\mu,
\qquad
\sum_{\mu\in E}P_\mu=I.
\]

Consequently,

\[
\frac1R\sum_{r=0}^{R-1}C^r\psi
=
\sum_{\mu\in E}\frac{S_R(\mu)}R P_\mu\psi.
\]

For \(\mu=1\),

\[
\frac{S_R(1)}R=\frac RR=1.
\]

For every other eigenvalue, N3a gives

\[
\left\|\frac{S_R(\mu)}R P_\mu\psi\right\|
\leq
\frac{2\|P_\mu\psi\|}{R|1-\mu|}.
\]

The inequality also holds when \(P_\mu\psi=0\), directly.

Thus

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r\psi-P\psi
\right\|
\leq
\frac1R
\sum_{\substack{\mu\in E\\\mu\ne1}}
\frac{2\|P_\mu\psi\|}{|1-\mu|}.
\]

The sum on the right is a finite constant independent of \(R\). The limit is zero, including when that sum is empty.

The printed proof is valid. **The version 0.3 addition closes the identified gap.**

**Stronger result carried by the proof.**

\[
\left\|
\sum_{r=0}^{R-1}C^r\psi-RP\psi
\right\|
\leq
\sum_{\substack{\mu\in E\\\mu\ne1}}
\frac{2\|P_\mu\psi\|}{|1-\mu|}.
\]

This establishes boundedness of the entire contribution orthogonal to the fixed subspace, for every finite dimension.

It also gives the general exact cancellation test,

\[
\sum_{r=0}^{R-1}C^r\psi=0
\]

if and only if

\[
P\psi=0
\quad\text{and}\quad
\mu^R=1
\ \text{for every }\mu\ne1
\text{ with }P_\mu\psi\ne0.
\]

This follows from the orthogonality of the summands.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS SOMETHING ELSE.**

N3b establishes convergence of an average to the fixed component. S3 describes cancellation of the wave.

**DIFFERENCE — Partly right.**

- The asserted boundedness follows from the proof of N3b.
- The limit statement alone would not establish boundedness of the unaveraged remainder.
- The fixed component grows exactly as \(RP\psi\).
- A wave that is not fixed can still have a nonzero fixed component.
- Exact cancellation for a general wave requires the simultaneous conditions above.

**Smallest mixed-component instance.**

\[
C=
\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
\psi=\begin{pmatrix}1\\1\end{pmatrix}.
\]

Here \(C\psi\ne\psi\), while

\[
\sum_{r=0}^{R-1}C^r\psi
=
\begin{pmatrix}
R\\
(1-(-1)^R)/2
\end{pmatrix}.
\]

The sum never vanishes. Its average tends to \((1,0)^{\mathsf T}\).

**4. CARRIED BY NO MATHEMATICS.**

Complete cancellation of every wave that fails the standing condition.

---

## N4 — MODEL PREMISE

**1. WELL FORMED?** The equation is well formed. The relation assigning action \(A\) to a particular trip of a particular wave is unspecified.

**2. TRUE?** Not applicable as a model premise.

Its independence from N1 and N2 can be checked directly.

Take any nonempty finite \(X\), let \(C=I\), choose \(\psi\ne0\) and let

\[
A=(2k+1)\pi s,\qquad k\in\mathbb Z.
\]

Then

\[
C\psi=\psi,\qquad
e^{iA/s}\psi=-\psi.
\]

N1 and N2 hold. N4 does not follow from them.

**Smallest instance.** \(X\) has one element, \(C=[1]\), \(\psi=1\), \(s=1\), \(A=\pi\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — AGREES**, together with N4a for “with no loss.”

**DIFFERENCE — Partly right.**

The independence of N4 is correct. The cited `tripPhase_not_implied` statement is unavailable.

The claim that the equivalence “selects nothing” needs its scope distinguished. N2 selects precisely the fixed waves when imposed on a given \(C\). It determines no function relating an arbitrary action to a trip multiplier.

The final qualification about different actions is consistent with the equation. The document gives no general assignment of actions to waves.

**4. CARRIED BY NO MATHEMATICS.**

The physical identification of the multiplier with the specified function of action is carried only by N4 as a premise. It is not derived in this document.

---

## N4a — MATHEMATICS

**1. WELL FORMED?** YES for both mathematical statements.

The parenthetical expression “unitary on that wave” has no separate definition. For a nonzero eigenvector, the associated invariant one-dimensional subspace supplies a precise mathematical interpretation.

**2. TRUE.**

Since \(A/s\) is real,

\[
|e^{iA/s}|^2
=e^{iA/s}e^{-iA/s}
=1.
\]

Therefore

\[
|e^{iA/s}|=1.
\]

For the second assertion,

\[
\|\psi\|=\|C\psi\|=|\mu|\|\psi\|,
\]

and division by the nonzero norm gives \(|\mu|=1\).

The printed proof is valid.

| Document | Recomputed |
|---|---|
| \(|e^{iA/s}|=1\) | \(1\) |
| \(|\mu|=1\) | \(1\) |

On the span of a nonzero eigenvector, multiplication by \(\mu\) preserves the norm exactly when \(|\mu|=1\). Preservation on that span alone would not establish unitarity on the whole space.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS MORE.**

N4a establishes the magnitude statement for every eigenvalue of every trip table, independently of the action formula.

**DIFFERENCE — Incomplete.**

The shared line correctly separates N4 from N1. It does not identify the more general eigenvalue result in N4a or the distinction between one invariant subspace and the entire space.

**4. CARRIED BY NO MATHEMATICS.**

None for the stated interpretation of “with no loss.” The action dependence belongs to N4.

---

## N5a — DEFINITION

**1. WELL FORMED?** YES.

It repeats the definition already given in section 0.

**2. TRUE?** Not applicable as a definition.

The rearrangement is exact,

\[
2\pi J=2\pi\frac{A}{2\pi}=A.
\]

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS LESS.**

N5a carries the algebraic relationship between \(A\) and \(J\). It supplies no independent construction of either quantity from a trip.

**DIFFERENCE — Correct concerning the missing action construction.**

The cited `electric_turn_action` statement is unavailable. Neither the electric turn nor \(J_Q\) is defined in the supplied mathematics. That special result cannot be checked here.

**4. CARRIED BY NO MATHEMATICS.**

- The physical identification of \(A\) as the action of a particular trip.
- The physical meaning of a turn's reading.
- The fixation of \(s\), which is addressed separately in N5b.

---

## N5b — OBSERVED

**1. WELL FORMED?** Several gaps.

- \(h\) and \(\hbar\) have no mathematical relationship specified in the supplied document.
- The physical units of \(A,J,s\) are not specified in section 0.
- The reported instrument readings, uncertainties, slopes and calculations are absent.
- The register's row AN-1 is quoted but unavailable independently.

**2. TRUE?** Not applicable as a proved mathematical statement.

The numerical transcription permits the exact arithmetic check

\[
6.62607015\times10^{-34}
=
\frac{662607015}{10^{42}}.
\]

| Document | Recomputed exactly |
|---|---|
| \(6.62607015\times10^{-34}\ \mathrm{J\,s}\) | \(\dfrac{662607015}{10^{42}}\ \mathrm{J\,s}\) |

The value has nine displayed significant digits and is described as exact by definition. No measured uncertainty is supplied or implied by that description.

There is an internal identification problem. The quoted register assigns \(s=\hbar\), while N5b subsequently identifies the number of the unit using \(h\).

**Conditional numerical check.** If the missing relationship is \(\hbar=h/(2\pi)\), the resulting value is exactly

\[
s=\frac{662607015}{2\pi\,10^{42}}\ \mathrm{J\,s}.
\]

That relationship is not supplied in the document. The conditional calculation does not establish it.

The observations themselves cannot be recomputed from dates and bibliographic references.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS MORE.**

N5b adds an account of the anchor, its numerical provenance, the role of two experiments and the correction history.

**DIFFERENCE — Incomplete.**

The printed line addresses the definition of action. It misses all of the following.

- The distinction between \(h\) and \(\hbar\).
- The distinction between the model's identification of its unit and an imported defining value.
- The absence of raw instrument readings.
- The absence of a mathematical test connecting those readings to \(s\).
- The dependence of the correction history on unavailable records.

**4. CARRIED BY NO MATHEMATICS.**

- “s is the unit fixed by Planck's action” as an inference from observations.
- The assertion that the two experimental routes test the specified unit.
- The assertion that the earlier versions misstated the register, beyond the correction history reported here.

**Label finding.** The OBSERVED label does not accurately describe the entire item. The item includes a model premise, a numerical definition explicitly identified as IMPORT, and historical assertions. No raw observation is printed.

---

## N6 — MATHEMATICS

**1. WELL FORMED?** YES.

The nonzero condition, real reading, positive unit and multiplier hypothesis cover the required cases.

**2. TRUE.**

By N1 and the stated hypothesis,

\[
C\psi=\psi
\iff
(e^{2\pi iJ/s}-1)\psi=0.
\]

Since \(\psi\ne0\),

\[
(e^{2\pi iJ/s}-1)\psi=0
\iff
e^{2\pi iJ/s}=1.
\]

For real \(J/s\),

\[
e^{2\pi iJ/s}=1
\iff
J/s\in\mathbb Z
\iff
\exists n\in\mathbb Z,\ J=ns.
\]

All three equivalences hold. The printed proof is valid.

The integer is unique because \(s>0\). Zero and negative integers are included.

The cited Lean statements `wave_exists_iff_wholeTurn`, `wave_exists_iff_int` and `wholeTurn_iff` are unavailable. The printed proof is independently sufficient.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — AGREES**, within the stated setting of N1 and N4.

The mathematics makes explicit the nonzero restriction and the multiplier hypothesis omitted from the isolated sentence.

No DIFFERENCE line is printed. Those dependencies should be recorded in the audit.

**4. CARRIED BY NO MATHEMATICS.**

None within the explicit hypothesis. An unconditional application to a wave whose multiplier has not been established would exceed the proof.

# 2. Several turns

## Preliminary check of the several-turn setting

The construction is mathematically valid for arbitrary finite nonempty \(\mathcal A\) and arbitrary finite nonempty \(X_a\).

Using the natural identification

\[
\mathbb C^{\prod_a X_a}
\cong
\bigotimes_a\mathbb C^{X_a},
\]

the maps \(T_a\) commute because they act on separate factors.

For a product wave,

\[
T_a\psi=u_a\psi,\qquad |u_a|=1,
\]

and therefore

\[
T^p\psi=
\left(\prod_a u_a^{p_a}\right)\psi.
\]

These results follow directly from the stated construction. The identification of internal dimensions with independent tensor factors remains a choice of setting.

## N7a — DEFINITIONS

**1. WELL FORMED?** YES for the two displayed mathematical conditions.

The accompanying Lean expression involving `whole` does not itself establish that `whole` is the product of the individual factors. The required surrounding Lean material is absent.

**2. TRUE?** Not applicable as definitions.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS LESS.**

N7a gives two candidate mathematical readings for product waves. S7 also speaks of past and future and states a requirement.

**DIFFERENCE — Partly right.**

The ambiguity between separate and joint trips is correctly identified.

The identification of past and future with a trip in \(t\) is not established here. The cited M16a and M16b are unavailable.

The line also misses the restriction to product waves and the absence of a demonstration that these two readings exhaust the possible trip collections.

**4. CARRIED BY NO MATHEMATICS.**

- “we need” as a physical necessity.
- The identification of internal dimensions with the given factors.
- “it can't interfere with itself in the past and future.”

---

## N7b — MATHEMATICS

**1. WELL FORMED?** YES.

The distinction between arbitrary lists of unit-magnitude factors and factors available from specified trip tables is explicit.

**2. TRUE.**

For every finite nonempty \(\mathcal A\),

\[
(\forall a,\ u_a=1)
\Longrightarrow
\prod_a u_a=1.
\]

For every \(|\mathcal A|\geq2\), choose distinct \(a,b\) and set

\[
u_a=u_b=-1,\qquad u_c=1
\quad(c\notin\{a,b\}).
\]

Then

\[
\prod_c u_c=(-1)(-1)=1,
\]

although two factors differ from \(1\).

| Document | Recomputed |
|---|---|
| Minimum of two turns for the unrestricted converse to fail | \(2\) |
| \((-1)(-1)=1\) | \(1\) |

For one turn, the two conditions coincide exactly.

For specified trip tables, write \(E_a\) for the eigenvalues of \(C_a\). The converse fails precisely when

\[
\exists (u_a)\in\prod_a E_a:
\quad
\prod_a u_a=1
\quad\text{and}\quad
\exists a,\ u_a\ne1.
\]

Necessity follows from the definition of a product wave. Sufficiency follows by choosing a nonzero eigenvector of each \(C_a\) for the specified eigenvalue. Their tensor product is nonzero.

The printed proof is valid. **The version 0.3 addition closes the identified gap.**

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS MORE.**

N7b proves the exact logical relationship between the two proposed readings and determines when the converse fails for given tables.

**DIFFERENCE — Correct about the ambiguity, incomplete about the mathematical result.**

It omits the distinction between unrestricted factors and available eigenvalues, the one-turn case and the exact criterion for specified tables.

**4. CARRIED BY NO MATHEMATICS.**

The temporal and physical requirements identified under N7a remain outside this result.

---

## N8 — MATHEMATICS

**1. WELL FORMED?** YES for the specified two-turn product wave.

The reading formulas introduce \(J_a,J_b\) through their displayed conditional relationships. No independent construction of those readings is supplied.

**2. TRUE.**

For the stated product wave,

\[
T_aT_b\psi
=T_a(u_b\psi)
=u_bu_a\psi.
\]

Since \(\psi\ne0\),

\[
T_aT_b\psi=\psi
\iff
u_au_b=1.
\]

As \(|u_a|=1\),

\[
u_a^{-1}=\overline{u_a}.
\]

Thus

\[
u_au_b=1
\iff
u_b=\overline{u_a}.
\]

If \(u_a\ne1\), then

\[
C_a\psi_a=u_a\psi_a\ne\psi_a.
\]

N3a gives the stated boundedness and exact zero condition. N3b gives the zero limit of the average because \(\psi_a\) belongs to an eigenspace orthogonal to the fixed subspace.

For the reading statements,

\[
u_au_b=e^{2\pi i(J_a+J_b)/s}.
\]

Applying the real exponential identity used in N6 gives

\[
u_au_b=1
\iff
J_a+J_b\in s\mathbb Z,
\]

and

\[
u_a\ne1
\iff
J_a\notin s\mathbb Z.
\]

The printed proof and cited preceding results suffice.

**Exact instance.**

\[
J_a=\frac{s}{4},\qquad J_b=\frac{3s}{4}.
\]

Then

\[
u_a=i,\qquad u_b=-i,\qquad
u_au_b=1,\qquad J_a+J_b=s.
\]

Neither individual factor is fixed. Their product is fixed by the specified joint trip.

**Stronger general result.** For any finite number of turns, one distinguished factor \(u_a\) satisfies the joint condition precisely when

\[
\prod_{c\ne a}u_c=\overline{u_a}.
\]

This follows by multiplying the full product equation by \(u_a^{-1}\).

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS SOMETHING ELSE.**

N8 establishes existence of the product wave for a specified joint trip. S8 speaks of existence of a pattern in one space conditional on membership in a larger standing wave.

Under N1, the individual factor with \(u_a\ne1\) remains nonexisting for \(C_a\), even when the product wave exists for \(T_aT_b\).

**DIFFERENCE — Partly right.**

The mathematical possibility of joint closure without separate closure is correctly identified.

The assertion “That is N8” misses the distinction between existence of a factor and existence of its tensor product. It also misses the distinction between a subset and a tensor factor.

Nothing in N8 constructs frequency components or demonstrates their transfer between internal spaces.

**4. CARRIED BY NO MATHEMATICS.**

- “very unlikely” and “chance.”
- The identification of a pattern with a subset of the full wave.
- The claimed equivalence concerning the individual pattern's existence.
- “frequency components cancel in that one wave but are carried by other internal spaces.”
- The author's doubt and the requirement to allow the idea.

---

## N9 — MATHEMATICS

**1. WELL FORMED?** YES for a specified \(\Lambda\) of nonnegative integer lists.

Two qualifications concerning the printed second special case are needed.

- Its wording includes the all-ones list itself.
- If every positive repetition is intended to belong to \(\Lambda\), that collection is infinite, conflicting with the literal statement that every set is finite.

The algebra works for finite or infinite \(\Lambda\).

**2. TRUE.**

Let

\[
q(p)=\prod_a u_a^{p_a}.
\]

For every permitted list,

\[
T^p\psi=q(p)\psi.
\]

Because \(\psi\ne0\),

\[
T^p\psi=\psi\iff q(p)=1.
\]

Taking the universal condition over \(\Lambda\) proves the principal equivalence.

For the first special case, let \(e_a\) denote the list with its single \(1\) at \(a\). Then

\[
q(e_a)=u_a.
\]

If every \(e_a\in\Lambda\), all individual factors must equal \(1\). Conversely, those equalities make every joint multiplier \(1\).

For the second special case, let \(\mathbf1\) denote the all-ones list. For every nonnegative integer \(k\),

\[
q(k\mathbf1)=
\left(\prod_a u_a\right)^k.
\]

The inclusion of \(k=1\) proves necessity. The same expression proves sufficiency for every repetition.

The printed proof is valid. The two bullets are direct substitutions into its identity.

**Boundary cases.**

- If \(\Lambda=\varnothing\), both universal conditions hold vacuously.
- If \(\Lambda=\{0\}\), the joint trip is the identity.
- If the all-ones list is omitted and only selected repetitions are admitted, the second conclusion need not hold.

**Smallest instance of the last distinction.** One turn, one coordinate, \(u=-1\) and \(\Lambda=\{(2)\}\). Then \(u^2=1\), although \(u\ne1\).

This does not contradict the printed second bullet, which includes the all-ones list.

**Stronger result for arbitrary repetition counts.** If the permitted positive repetition counts form a nonempty finite set \(K\), their simultaneous condition is exactly

\[
\left(\prod_a u_a\right)^{\gcd(K)}=1.
\]

This follows from divisibility and Bézout's identity, since every multiplier is nonzero.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS MORE.**

N9 supplies an exact criterion for any specified collection of joint trips. S8 gives no such criterion.

**DIFFERENCE — Correct in its necessary condition, incomplete in its interpretation.**

For \(u_a\ne1\), inclusion of \(e_a\) prevents existence for every permitted trip. Its absence is necessary.

Its absence is insufficient by itself.

For example, take two turns and

\[
\Lambda=\{(1,1),(1,2)\}.
\]

The simultaneous requirements are

\[
u_au_b=1,\qquad u_au_b^2=1.
\]

Dividing gives \(u_b=1\), hence \(u_a=1\). Neither individual one-trip list belongs to \(\Lambda\).

The final claim concerning the carrier closing over multiple trips also exceeds N8.

**Smallest instance.** One turn, one coordinate, \(u=-1\), two trips. The carrier returns because

\[
(-1)^2=1.
\]

No second turn is involved.

Conversely, joint closure with \(u_b=\overline{u_a}\) can occur even when \(u_a^R\ne1\) for every positive integer \(R\).

Thus repeated closure of one factor and joint closure of several factors are mathematically distinct possibilities.

**4. CARRIED BY NO MATHEMATICS.**

- Which lists correspond to closed paths of the Geometry.
- The identification of stability with the displayed joint-trip condition.
- The identification of the carrier's multiple-trip closure with N8.
- The frequency-component and probability claims of S8.

---

## N9a — NOT FIXED

**1. WELL FORMED?** YES as an identification of an unspecified collection.

The association between integer lists and actual closed paths remains unspecified.

**2. TRUE?** Not applicable as a proved mathematical statement.

The supplied document does leave \(\Lambda\) undetermined. The broader assertion that nothing elsewhere fixes it cannot be checked from the supplied material.

**3. DOES IT SAY WHAT THE SENTENCE SAYS? — M SAYS LESS.**

N9a records the missing information needed to apply N9. It does not determine whether the possibility described in S8 occurs.

**DIFFERENCE — Partly right.**

The dependence on the permitted trips is correct. The carrier interpretation and stability claim remain unestablished for the reasons given under N9.

**4. CARRIED BY NO MATHEMATICS.**

The actual collection of closed trips, the occurrence of the proposed pattern and its stability.

# A. Hidden premises and dependencies

## Premise audit

| Premise or dependency | Classification | Reference and effect |
|---|---|---|
| Finite complex vector spaces and unitary trip tables | Explicit mathematical setting | Section 0. Used throughout. |
| Positive integer trip counts | Implicit mathematical domain | Required by N2, N3a and N3b. |
| Usual Hermitian inner product and induced norm | Implicit mathematical convention | Required by N3a, N3b and N4a. |
| Existence means fixed by the specified table | DEFINITION | N1. Used by N6, N8 and N9. |
| Action determines the exponential multiplier | MODEL PREMISE, UNTRACED as a derivation | N4. Required for applying N6 to action and for interpreting the readings in N8. |
| The unit is identified with \(\hbar\) | MODEL PREMISE reported in N5b | The quoted register is unavailable. |
| Numerical value of \(h\) | IMPORT | SI defining value as reported in N5b. No mathematical proof in this document uses its numerical value. |
| Experimental observations test the unit | UNTRACED in the supplied mathematics | Instrument records and the calculation connecting them to the unit are absent. |
| Independent tensor factors represent the turns | Explicit mathematical setting | Section 2. Required by N7b, N8 and N9. |
| Product-wave restriction | Explicit hypothesis | N7a through N9. |
| Permitted trips correspond to closed paths | UNTRACED as a geometric derivation | N9 and N9a. |

## Mathematical dependencies by proved item

| Item | Dependencies outside section 0 |
|---|---|
| N2 | Elementary induction and vector addition. |
| N3a | Induced norm, geometric sum and triangle inequality. |
| N3b | Finite-dimensional spectral theorem, orthogonality and N3a. |
| N4a | Complex exponential identity and norm homogeneity. |
| N6 | N1, explicitly stated N4 hypothesis and periodicity of the complex exponential. |
| N7b | Section 2, N7a and existence of eigenvectors corresponding to eigenvalues. |
| N8 | Section 2, N1, N3a, N3b and the exponential identity used in N6. |
| N9 | Section 2, N1 and ordinary multiplication of the joint factors. |

The mathematical theorems in this table introduce no additional physical assumptions.

**No hidden physical premise is needed for the eight mathematical proofs as conditional statements.** Their application to the Geometry requires the separately identified premises and unresolved identifications.

# B. Generality and precision

1. **N1.** Restricted to nonzero waves and one specified trip table.

2. **N2.** Fully general in dimension and trip count. The proof actually needs less than the stated unitarity hypothesis.

3. **N3a.** Restricted to an eigenvector with eigenvalue different from \(1\). The bound is exact and sharp. There is no uniform bound independent of \(\mu\) as \(\mu\) approaches \(1\).

4. **N3b.** Fully general for finite-dimensional unitary tables and arbitrary waves. The printed proof handles an empty fixed subspace. Its convergence statement is exact.

5. **N4.** A multiplier description restricts each participating nonzero wave to an eigenspace of its trip table. A general superposition of components with distinct eigenvalues does not have a single multiplier.

6. **N4a.** Fully general within its hypotheses.

7. **N5b.** The displayed numerical value is described as exact by definition. The missing relation between \(h\) and \(\hbar\) prevents an unconditional numerical calculation of \(s\) from this document.

8. **N6.** Fully general for the stated multiplier hypothesis. Includes every integer.

9. **N7a and N7b.** General for any finite nonempty number of turns within the product-wave setting. The threshold of two turns for failure of the unrestricted converse is mathematically produced.

10. **N8.** Explicitly a two-turn result. Its mathematical conclusion extends to an arbitrary finite number of turns through the product of the remaining factors.

11. **N9.** General in the number of turns and trip counts within the product-wave setting. The principal equivalence also holds for infinite collections of lists.

12. **N9a.** Correctly identifies an unresolved input within the supplied document.

### General waves beyond the product-wave restriction

The restriction in section 2 matters because the wave space also contains sums of product waves.

For each turn choose its spectral projections \(P_{a,u_a}\). For each tuple of eigenvalues define

\[
P_{\boldsymbol u}=\bigotimes_a P_{a,u_a}.
\]

The projections form an orthogonal decomposition of the entire product space. For an arbitrary wave,

\[
\psi=\sum_{\boldsymbol u}P_{\boldsymbol u}\psi,
\]

and

\[
T^p\psi=
\sum_{\boldsymbol u}
\left(\prod_a u_a^{p_a}\right)
P_{\boldsymbol u}\psi.
\]

Orthogonality gives the exact general criterion,

\[
T^p\psi=\psi\quad\text{for every }p\in\Lambda
\]

if and only if every tuple with \(P_{\boldsymbol u}\psi\ne0\) satisfies

\[
\prod_a u_a^{p_a}=1
\quad\text{for every }p\in\Lambda.
\]

This generalization follows from the supplied mathematics. It requires no additional physical premise.

### Numerical and approximation check

All eight mathematical items use exact identities, exact inequalities or exact limits. None uses a numerical approximation.

The historical count arithmetic also checks,

\[
6+0+2=8,\qquad 5+2+1=8.
\]

The document contains 14 items, consisting of eight mathematical statements and six items with other labels. The earlier audit outcomes themselves cannot be independently verified from this message.

# C. Consistency

| Items | Finding |
|---|---|
| Section 0 and N1 | The zero vector is a wave in section 0. Its existence is outside N1's stated domain. |
| N1 and N2 | Consistent on nonzero waves. N2 additionally holds for the zero wave. |
| N3a and N3b | Consistent. Exact finite cancellation, bounded sums and convergence of averages are distinct conclusions. |
| N3a, N3b and S3 | Unrestricted complete cancellation exceeds both results. |
| N4 and N4a | Consistent. N4 specifies a multiplier whose magnitude N4a proves. |
| N5a and N6 | Algebraically consistent. |
| N5b internally | The identification of the unit with \(\hbar\) and the subsequent use of \(h\) as its numerical value are unresolved and incompatible if the usual factor \(2\pi\) between them is intended. |
| N5b and its label | OBSERVED does not describe the entire item. It contains an imported numerical definition and a model identification. |
| N7a and N7b | Consistent, including the distinction between unrestricted factors and available eigenvalues. |
| N8 and N9 | Consistent. N8 establishes joint closure for one specified trip. N9 determines whether closure holds for every permitted trip. |
| N8 and the final DIFFERENCE line | Multiple trips around one turn are not equivalent to one trip around each of two turns. |
| N9 and N9a | Consistent. A conditional criterion can be proved while its geometric input remains undetermined. |
| Section 0 and N9 | The literal finiteness of every set conflicts with admitting every positive repetition as a distinct list. |
| N9a and its label | Supported within the supplied document. The assertion about all other material remains unverifiable. |

### Remaining gaps and what would close them

| Gap | Why it matters | Current status | Required mathematical or observational evidence |
|---|---|---|---|
| Assignment of action to a trip | Determines applicability of N4 and N6. | \(A\) is supplied as a real number. | A construction of \(A\) from the specified trip and wave. |
| Numerical identification of \(s\) | Determines the numerical scale of the reading condition. | N5b names both \(h\) and \(\hbar\). | Their exact relationship and the numerical identification consistent with the stated anchor. |
| Experimental test of \(s\) | Determines what the observations establish. | Historical references only. | Raw readings, uncertainties and the mathematical calculation relating them to \(s\). |
| Temporal trips | Determines the temporal content of S7. | External items cited. | The missing mathematical construction of the trip in \(t\) and its consequences. |
| Individual pattern and larger wave | Determines whether S8's claimed equivalence follows. | Joint fixedness proved in N8. | A mathematical relation between the individual pattern's existence and the larger wave's existence. |
| Closed paths | Determines which joint conditions must hold. | Arbitrary \(\Lambda\). | A derivation of the permitted integer lists from the Geometry. |
| Carrier stability | Determines whether repeated return supplies the intended stability. | Several distinct closure conditions are available. | The mathematical quantity being tested for stability and its relationship to the permitted trips. |

**No two of the eight proved mathematical items contradict each other. No item labelled MATHEMATICS has a remaining proof gap.** The substantive discrepancies concern the reach of the prose, the classification and numerical identification in N5b, and the interpretation of joint and repeated closure.

**14 items checked — 8 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP, 6 outside the truth classification.**

Source-term marks used — 0.