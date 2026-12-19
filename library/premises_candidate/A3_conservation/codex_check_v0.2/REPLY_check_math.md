# Mathematical audit of Conservation v0.2

I checked the supplied document from this message alone. I used no external files, commands, searches or additional sources.

I counted **116 items in scope, including 43 labelled MATHEMATICS**. The excluded item is outside both the audit and the totals.

My findings for the 43 mathematical items are **41 TRUE, 1 FALSE, and 1 TRUE BUT THE PROOF HAS A GAP**.

The false statement is the unrestricted identification of a wedge sum with a scalar signed area in N28b. Its principal construction and its nonzero-moment conclusion are correct. The proof gap is in the independence claim in N34b.

The corrections to the earlier four false items and the earlier proof gap have substantially succeeded. I distinguish below between what those corrections establish and what their surrounding explanatory sentences still leave unresolved.

## Preliminary audit

### The premises used in this check

| Premise | Status | Reference and dependence |
|---|---|---|
| The complete amount is constant in time | MODEL PREMISE | N4a, N32a, N33a. Taken as given. |
| Conversion of a local reading uses multiplication by \(f\) | DEFINITION | N15a. |
| The converted amount equals \(\mathcal M\) everywhere | MODEL PREMISE | N17c. Taken as given. |
| Forces depend on the arrangement at the same moment | MODEL PREMISE | N20a. Taken as given. |
| Forces sum to zero at each moment | MODEL PREMISE | N21b. Taken as given. |
| \(p_i'=F_i\) | MODEL PREMISE, explicitly IMPORT | N21c. Used by N21d–N21f. |
| The specified totals are kept in occurrences | MODEL PREMISE | N30c. Taken as given. |
| Every roll from the particular input occurs | Additional hypothesis, UNTRACED | N30e, N35a, N36a. |
| The specific overlap filter and product odds | Additional hypotheses, UNTRACED | N22b, N22c, N23a. |
| Fixed positive amounts across options | Additional hypothesis | N27a–N28c. |
| The particular odds and removal choices in the constructions | Mathematical hypotheses | N27e, N28b, N28c. Their physical availability is not a conclusion of those constructions. |

Other mathematical findings below use no additional physical import unless specifically identified.

### The passage concerning 9 December 2026

1. The quoted messages support distinguishing the author's time-only statement of conservation from the observer-reading premise. N33a and N4a express constancy in time.
2. N15a defines a conversion. N17c imposes an equality involving that conversion. Thus the passage correctly locates the additional premise, although N15a alone is a definition.
3. The dates and historical contents of the external files cannot be independently verified from this message. The supplied quotations establish what is being attributed to them.
4. The statement that items 1, 4 and 5 use no clock rate in their **own mathematics** needs a qualification already present elsewhere in the document. N12c explicitly uses \(f\), and the discussion beside item 4 refers to the units established through conversion. The sums and filter identities themselves can indeed be evaluated from already supplied values without \(f\).

The passage derives no new mathematical result from the author's decision. It does not establish whose time \(T\) is, determine \(f\), or identify a closed system with an arbitrary arrangement.

### Arithmetic in the introduction

| Printed | Independent calculation |
|---|---|
| 43 mathematical items in v0.1 | \(38+4+1=43\) |
| 116 items | \(43+73=116\) |
| 150 earlier findings | \(139+11=150\) |
| 150 earlier findings by disposition | \(27+84+39=150\) |
| 48 sentences | \(30+18=48\) |
| Five items of the note | \(1+1+1+1+1=5\) |
| 17 setting objects | O1 through O17 gives 17 |
| Four totals in the row | One complete amount, momentum, charge and signed baryon number gives 4 |

The counts of earlier findings are internally consistent. Their historical classification cannot be independently checked without the earlier material.

## Section 0 — Setting and symbols

These are setting objects, outside the 116 numbered audit blocks. Their defects matter wherever a numbered item relies on them.

| Object | Finding |
|---|---|
| O1 | The real product space is well formed. Its dimension is \(1+3=4\). The identification of \(T\) with the other time coordinate is absent, as acknowledged. |
| O2 | The dimensions of the three factors are \(2^2-1=3\), \(3^2-1=8\), and \(1\). Their sum is \(3+8+1=12\). The dimension of the quotient does not follow merely from naming two generators. Neither generator nor the required properties of the subgroup are supplied. The quotient dimension is an externally attributed premise here. The displayed relation gives \(Q=ne/3\) when the stated positive \(e\) is used. |
| O3 | The finite indexing convention covers zero and one body. The arrangement beyond these data is unspecified. |
| O4 | The finite family of real values is well formed. A finite signed measure is a different mathematical setting. The passage between these settings is not defined. |
| O5 | The ordinary real-arithmetic convention \(C\ne0\) is sufficient. The separately described Lean convention must remain distinguished from it. Several later statements say “any C” without repeating this distinction. |
| O6 | The quoted description does not completely define the paths, their integration, or the force along them. Zero work between endpoints and zero work along every path are distinct assertions unless suitable hypotheses connect them. |
| O7 | An index \((T,x)\) is defined. An observer beyond that index is unspecified. |
| O8 | The radial limiting expression is meaningful. It does not construct an observer at infinite distance for general arrangements. |
| O9 | \(T\in\mathbb R\) is mathematically sufficient for the statements on the entire real line. The quoted messages do not identify the physical clock represented by \(T\). |
| O10 | The corrected domain \(D_f\) is sufficient for local conversion. The all-place premise separately requires the full domain. The quoted relations involving ratios require attention to zero denominators. |
| O11 | A real-valued function is well formed. Specifying its values and recovering its values uniquely from other functions are different matters. |
| O12 | The two displayed mathematical constructions have different hypotheses. In particular, strict positivity is absent from the finite sum. The document correctly identifies the missing connection. |
| O13 | The function types are sufficient. A scalar radial acceleration and a linear map into the reals have different types. The corrected distinction is correct. The radial quotient also requires a convention at radius zero. |
| O14 | The momentum and force functions are mathematically sufficient for the differentiation arguments. The separate proposed energy expression has no derivation here. |
| O15 | The weighted sum is well formed. The identification of its readings with the two specified physical quantities is missing. |
| O16 | The finite roll setting is given later. The quoted general collapse description does not specify the domains and codomains of the component maps. |
| O17 | The wedge criterion is correct in a real vector space. In coordinates there are \(d(d-1)/2\) independent antisymmetric entries, giving \(0,1,3,6\) for \(d=1,2,3,4\), respectively. In three coordinates the usual cross-product components require the appropriate ordering and signs, namely \((W_{23},-W_{13},W_{12})\). The odds interpretation additionally needs nonnegative weights. |

The dimensional distinction in O17 becomes important in N28b.

---

# 1. A3's row

In each block, the four numbered answers are the requested formation check, truth check, comparison with the sentence, and unsupported words or clauses. A dash in answer 2 means that the item does not carry the MATHEMATICS label.

## S1

### N1a — DEFINITION

1. **YES.** The five items are identifiable by their sentence ranges.
2. —
3. **AGREES.** This is a collective name.
4. None within the naming clause.

### N1b — MODEL PREMISE

1. **YES**, as a conjunction defined through the referenced later items. The individual objects are supplied in section 0.
2. —
3. **M SAYS MORE.** It expressly imposes simultaneous validity and identifies the particular premises.
4. The cited messages do not themselves give the complete mathematical conjunction.

**DIFFERENCE — Correct, incomplete.** The list of four totals is correct. The collective label does have a mathematical representation as a conjunction in N1b and N7a, even though it does not name a single numerical quantity. N1b also omits A4 from its explicit conjunction while N7a includes it.

## S2

### N2a — DEFINITION

1. **YES**, through O12 and N11a.
2. —
3. **AGREES.** It identifies the quantity.
4. Completeness depends on the membership of the entry set, which is not determined by the number alone.

**DIFFERENCE — Correct, incomplete.** The remaining issue is the completeness of the supplied entries, independently of the terminology.

## S3

### N3a — DEFINITION

1. **GAP.** Conversion is defined only at points of \(D_f\). The identification of every frame with the platform observers is missing.
2. —
3. **M SAYS LESS.** It covers the specified platform readings.
4. “Each frame” in its unrestricted sense, and conversion of a complete arrangement when its entries have no reading place.

**DIFFERENCE — Correct.** It should also identify the distinction between conversion of an individual reading and conversion of the complete amount.

## S4

### N4a — MODEL PREMISE

1. **YES.** The time-dependent finite sums are well formed for \(C\ne0\), including varying finite sets.
2. —
3. **M SAYS LESS.** It supplies constancy in time.
4. “At every place” is supplied separately through N17c.

### N4b — MATHEMATICS

1. **YES** for real entry families with the stated cardinalities.
2. **TRUE.**

   For the first case, write \(A(T)=\sum_{e\ne e_0}E_e(T)\). My calculation gives
   \[
   \sum_e E_e(T)=C^2K-A(T)+A(T)=C^2K,
   \qquad
   \mathcal M(T)=K.
   \]
   This agrees with the printed calculation.

   For one member,
   \[
   \mathcal M(T_1)-\mathcal M(T_2)
   =\frac{E_e(T_1)-E_e(T_2)}{C^2}.
   \]
   The equality is equivalent to constancy of that entry.

   For no entries, the printed value is \(0\). My value is \(0/C^2=0\).

   The stronger statement for a varying entry set is that at every moment the sum must equal the same \(C^2K\). If even one moment has no entries, \(K=0\).

3. **M SAYS MORE.** It characterizes freedom left by the sum.
4. It does not establish a particular physical transfer between entries. If the compensating entry is required to be negative, completely arbitrary choices for the others need not respect that restriction.

### N4c — DEFINITION

1. **YES**, through N17c.
2. —
3. **AGREES** with the place clause through the stated identification.
4. The sentence alone supplies no mathematical relation between the complete sum and the local reading.

**DIFFERENCE — Correct, incomplete.** All four listed distinctions are valid. The arbitrary-function construction concerns the sum constraint alone. It does not ensure that the resulting family satisfies additional entry-specific restrictions.

## S5

### N5a — DEFINITION

1. **YES.**
2. —
3. **AGREES.**
4. The heading itself establishes no momentum equality.

**DIFFERENCE — Correct.**

## S6

### N6a — DEFINITION

1. **YES** as a reference to two real-valued readings.
2. —
3. **AGREES** as a naming clause.
4. The actual signed baryon reading is not constructed. Real-valuedness permits negative values and does not establish an integer-valued reading.

**DIFFERENCE — Incomplete.** The absence of an integrality condition and the missing identification of the readings are additional distinctions.

---

# 2. The head of the note

## S7

### N7a — DEFINITION

1. **YES**, as a conjunction with cross-references.
2. —
3. **M SAYS MORE.** The heading announces a meaning. The definition supplies the particular conjunction and includes A4.
4. The cited message does not supply the formulas or independently establish the identification of this conjunction with the author's wording.

**DIFFERENCE — Correct, incomplete.** The treatment of A4 differs between N1b and N7a. The observer-reading additions are correctly distinguished from constancy in time.

---

# 3. Item 1 — The complete amount

## S8

### N8a — DEFINITION

1. **YES.**
2. —
3. **AGREES.**
4. None beyond the dependencies of S9–S12.

No separate DIFFERENCE line is printed.

## S9

### N9a — DEFINITION

1. **YES** for the stipulated finite collection of distinct labels.
2. —
3. **M SAYS MORE** through finiteness, distinct labels, and the negative sign. It also says less concerning the unrestricted word “every.”
4. No characterization ensures that the listed kinds exhaust every energy present.

### N9b — MATHEMATICS

1. **YES.**
2. **TRUE.** The three collections are disjoint by construction.

   | Case | Document | My calculation |
   |---|---|---|
   | General | \(2N+|\mathcal U|\) | \(N+N+|\mathcal U|=2N+|\mathcal U|\) |
   | \(N=0,\ |\mathcal U|=0\) | Empty | \(2(0)+0=0\) |
   | \(N=1,\ |\mathcal U|=0\) | \(\{R_1,K_1\}\) | \(2(1)+0=2\) |
   | \(N=0\), arbitrary finite \(\mathcal U\) | General formula | \(2(0)+|\mathcal U|=|\mathcal U|\) |

   Equal numerical energies do not merge distinct labels.

3. **M SAYS MORE.** It establishes the cardinality.
4. It supplies no test of physical completeness.

### N9c — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **YES.** The quoted missing quantity is identifiable.
2. —
3. **M SAYS LESS.** It records a missing determination of the values.
4. No other supplied item gives the general potential-energy values described here.

### N9d — NOT STATED ON FILE

1. **YES.** The missing dependence of \(\mathcal U\) on the arrangement is identifiable.
2. —
3. **M SAYS LESS.**
4. No other item supplies that dependence. Naming every grouping does not enumerate the energies attached to a grouping.

**DIFFERENCE — Correct, incomplete.** The distinction concerning light and internal spaces is appropriate. Finiteness, distinct indexing, and the absence of a criterion for recognizing a separate entry should also be recorded.

## S10

### N10a — DEFINITION

1. **YES.**
2. —
3. **M SAYS LESS.** Set membership prevents repetition of the same label.
4. It does not prevent two different labels from representing the same physical contribution.

### N10b — MATHEMATICS

1. **YES.** The multiplicities are interpreted as real coefficients when multiplying the energies.
2. **TRUE.** My subtraction gives
   \[
   \frac{\sum_e\mu_e E_e}{C^2}
   -\frac{\sum_e E_e}{C^2}
   =\frac{\sum_e(\mu_e-1)E_e}{C^2}.
   \]

   | Case | Document | My calculation |
   |---|---|---|
   | Added twice | \(E_{e_1}/C^2\) | \((2-1)E_{e_1}/C^2=E_{e_1}/C^2\) |
   | Omitted | \(-E_{e_1}/C^2\) | \((0-1)E_{e_1}/C^2=-E_{e_1}/C^2\) |
   | Added once | Implicitly zero change | \((1-1)E_{e_1}/C^2=0\) |
   | Zero-valued entry | Zero change | \(0/C^2=0\) |
   | Empty collection | Both sides zero | \(0-0=0\) |

   The one-entry statements require an entry to select. They make no existence assertion for the empty set.

   A stronger finding is that simultaneous multiplicity errors can cancel whenever
   \[
   \sum_e(\mu_e-1)E_e=0.
   \]
   Equality of the totals alone cannot certify that every multiplicity is one.

3. **M SAYS MORE.** It calculates the consequences of changing multiplicity.
4. It does not establish the actual multiplicities of physical contributions.

### N10c — MATHEMATICS

1. **YES** under the printed ordinary-arithmetic condition \(c\ne0\). The Lean zero convention is separately identified.
2. **TRUE.** My calculation gives
   \[
   \frac{2GE_1}{c^4}+\frac{2GE_2}{c^4}+\frac{2GU_{12}}{c^4}
   =\frac{2G}{c^4}(E_1+E_2+U_{12}).
   \]
   The printed common coefficient \(2G/c^4\) is correct. The exponent is \(2+2=4\).

   Under the stated Lean convention the two sides at \(c=0\) are both \(0\). Ordinary real division has no value there.

   The same distributive identity holds for any finite family, including the empty family.

3. **M SAYS LESS.** It concerns three terms and proves distributivity. It adds a scale factor absent from S10.
4. Neither completeness nor the absence of duplicate contributions follows from distributivity.

### N10d — MATHEMATICS

1. **YES.**
2. **TRUE.** My calculation gives
   \[
   \frac{E_1+E_2+U}{c^2}
   +\sigma_1+\sigma_2-\sigma_1-\sigma_2
   =\frac{E_1+E_2+U}{c^2}.
   \]
   The coefficient of each \(\sigma_i\) is \(1-1=0\). The printed result agrees.

   Every real \(c\ne0\) suffices. Neither \(G\) nor \(\mathcal M\) occurs in the identity.

3. **M SAYS LESS.** It establishes invariance under a particular redistribution.
4. It does not show that the three supplied contributions are complete or physically distinct.

**DIFFERENCE — Correct, incomplete.** The two named identities are special cases. N12a handles normalized sharing of any finite set. The missing distinction is between unique labels and unique physical contributions. N10b also shows why a correct numerical total does not certify unique inclusion.

## S11

### N11a — DEFINITION

1. **YES.**
2. —
3. **AGREES** with the finite sum. The physical membership conditions are supplied by N9a.
4. The formula alone does not determine the entry set or its values.

### N11b — DEFINITION

1. **YES**, with a finite-valued signed measure and the nonzero denominator convention.
2. —
3. **M SAYS MORE.** It introduces a measure-based setting.
4. S11 does not specify measurability or a measure, and no correspondence between a physical arrangement and that measure is supplied.

### N11c — MATHEMATICS

1. **YES.**
2. **TRUE.** The document prints \(0\). My result is
   \[
   \mathcal M=\frac{1}{C^2}\sum_{e\in\varnothing}E_e
   =\frac{0}{C^2}=0.
   \]
   The second conclusion follows from N9b with \(N=0\) and \(\mathcal U=\varnothing\).

   Zero bodies alone does not force an empty collection under the abstract possibilities of N9a.

3. **M SAYS MORE.**
4. None for the explicitly conditioned zero-body case.

### N11d — MATHEMATICS

1. **YES.**
2. **TRUE.** Since \(C\ne0\), \(C^2>0\) and \(1/C^2>0\). Consequently,
   \[
   \operatorname{sgn}(\mathcal M)=\operatorname{sgn}\left(\sum_e E_e\right).
   \]
   For the printed construction, my calculation gives
   \[
   \frac{yC^2}{C^2}=y
   \]
   for every real \(y\), including \(y=0\).

   A stronger finding is surjectivity for every fixed nonempty abstract entry set whose values are unrestricted. The empty set gives only \(0\).

3. **M SAYS MORE.**
4. The construction does not establish that every real value is realized by a physical arrangement satisfying all entry-specific requirements.

**DIFFERENCE — Correct, incomplete.** The positivity distinction and the zero-denominator distinction are correct. A continuum requires more structure than an unrestricted set. The signed-measure construction covers the stated measurable case.

## S12

### N12a — MATHEMATICS

1. **YES** under O5 for ordinary arithmetic, or under the separately described Lean convention. The words “any C” require that distinction.
2. **TRUE.** My general calculation is
   \[
   \begin{aligned}
   \sum_{j\in t}\mathcal M_j(\sigma)
   &=\frac1{C^2}\sum_{j\in t}\sum_{e\in\mathcal E}\sigma_{ej}E_e\\
   &=\frac1{C^2}\sum_{e\in\mathcal E}E_e\sum_{j\in t}\sigma_{ej}\\
   &=\frac1{C^2}\sum_{e\in\mathcal E}E_e
   =\mathcal M.
   \end{aligned}
   \]
   The same calculation applies to \(\sigma'\). For the assignment shares, precisely one indicator is \(1\) for each entry.

   | Case | Document | My result |
   |---|---|---|
   | Empty entries | \(0\) | \(0\) |
   | Empty pieces, nonempty entries | Hypothesis fails | \(0\ne1\) for each entry |
   | Both empty | \(0=0\) | \(0=0\), with the unique empty assignment |
   | One piece | Implicit | Every share is \(1\) |

   Nonnegative shares are unnecessary for this identity.

3. **M SAYS SOMETHING ELSE.** It proves independence of the total from a normalized sharing.
4. It does not establish the absence of a place for any entry.

### N12b — MATHEMATICS

1. **YES** with the finite-valued measure convention of N11b and the denominator distinction of N12a.
2. **TRUE.** Countable additivity over a measurable disjoint partition gives
   \[
   E(\alpha)=E\left(\bigcup_i A_i\right)=\sum_iE(A_i).
   \]
   Multiplication by \(1/C^2\) gives the printed result. For a finite-valued signed measure the disjoint series is absolutely convergent. An empty partition of the empty space gives \(0=0\).

   The named Lean result is not printed independently. The mathematical assertion follows directly from the measure hypotheses.

3. **M SAYS MORE.** It adds measurable partitions and countable sums.
4. No measurable representation of the arrangement is supplied by S12.

### N12c — DEFINITION

1. **GAP.** It must operate at \((T,x)\in D_f\). N17c supplies that domain globally when imposed.
2. —
3. **M SAYS LESS.** It supplies a conditional conversion for an entry with a local reading.
4. Conversion of entries with no such reading and consistency of multiple local readings are absent.

### N12d — NOT STATED ON FILE

1. **YES.** The missing choice of conversion rate is identifiable.
2. —
3. **M SAYS LESS.**
4. No other item specifies a conversion for an entry without a reading place.

### N12e — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **YES.**
2. —
3. **M SAYS LESS.** It identifies the missing placement statement.
4. No other item determines that placement. N12a permits arbitrary assignments without choosing one.

**DIFFERENCE — The v0.2 correction is correct.** Invariance under assignment does not prove absence of placement. A further distinction remains between the absence of an assigned place in the representation and the physical absence of a place. The former is visible in the formula. The latter is not established.

---

# 4. Item 2 — Conversion of readings

## S13

### N13a — DEFINITION

1. **YES.**
2. —
3. **AGREES.**
4. The heading supplies no conversion formula itself.

No separate DIFFERENCE line is printed.

## S14

### N14a — DEFINITION

1. **YES** for a real reading indexed by a platform observer.
2. —
3. **M SAYS LESS.**
4. The identification with every frame and the mathematical determination of the observer's units are absent.

### N14b — DEFINITION

1. **GAP.** The quoted \(u,\omega_u,\omega_T,\Delta u,\Delta T\) are not fully defined. The ratio \(E/\omega\) requires a nonzero denominator. The relationship of \(f_{\rm lab}\) to \(f\) is unspecified.
2. —
3. **M SAYS MORE.** It introduces clock increments, frequency, energy transformations and an invariant ratio.
4. S14 does not establish those transformations or identify the apparatus units with every frame's units.

For the quoted arithmetic,
\[
\frac{E_T}{\omega_T}=\frac{fE_u}{f\omega_u}
=\frac{E_u}{\omega_u}
\]
requires \(f\ne0\) and \(\omega_u\ne0\). At \(f=0\) the transformed numerator and denominator both vanish. A quotient \(0/0\) does not establish invariance in ordinary real arithmetic.

**DIFFERENCE — Correct, incomplete.** The missing denominator conditions and the distinction between the two clock-rate symbols should be included.

## S15

### N15a — DEFINITION

1. **YES.** The domain condition is explicit.
2. —
3. **AGREES** for the represented local reading.
4. The physical identification of the target units with the observer at infinite distance is supplied as an interpretation, without a general mathematical construction of that observer.

### N15b — MATHEMATICS

1. **YES.**
2. **TRUE.** For a fixed point write \(r=f(T,x)\). My calculation gives
   \[
   r(E+E')=rE+rE',
   \qquad r(\lambda E)=\lambda(rE).
   \]
   Also,
   \[
   rE=rE'\iff r(E-E')=0
   \iff r=0\ \text{or}\ E=E'.
   \]
   When \(r=0\), both \(0\) and \(1\) convert to \(0\). When \(r\ne0\), the inverse is \(A\mapsto A/r\).

   Thus the stronger result is that the conversion is bijective exactly when \(f(T,x)\ne0\).

3. **M SAYS MORE.**
4. No unsupported arithmetic clause.

### N15c — MATHEMATICS

1. **YES.**
2. **TRUE.** My calculation is
   \[
   f_xE_x=f_yE_y
   \iff E_x=\frac{f_y}{f_x}E_y
   \]
   under \(f_x\ne0\).

   If \(f_y=0\), the result is \(E_x=0\). If \(x=y\), the result reduces to \(E_x=E_y\). If both converted readings are zero, the conclusion still holds under the stated denominator condition.

3. **M SAYS MORE.**
4. It does not establish that arbitrary readings at different places represent the same energy. That equality is a hypothesis.

### N15d — NOT STATED ON FILE

1. **YES.** The corrected restriction to item 2 alone is essential.
2. —
3. **M SAYS LESS.**
4. No other item determines the domain from item 2 alone. N17c expressly imposes the full domain for item 3.

### N15e — NOT STATED ON FILE

1. **YES**, as a statement about the sign imposed by the item itself.
2. —
3. **M SAYS LESS.**
4. No general sign condition is imposed. N17d establishes nonvanishing for nonzero \(\mathcal M\), which does not establish positivity.

**DIFFERENCE — Correct, incomplete.** All five printed distinctions hold for the supplied material. The zero conversion also destroys recoverability of the local reading. A nonzero negative rate remains mathematically permitted.

---

# 5. Item 3 — Equality at every place and moment

## S16

### N16a — DEFINITION

1. **YES.**
2. —
3. **AGREES.**
4. None beyond S17 and S18.

## S17

### N17a — DEFINITION

1. **YES.** The v0.2 condition \(D\subseteq D_f\) makes every product meaningful, including the empty domain.
2. —
3. **M SAYS LESS.** It defines a property on arbitrary subsets.
4. The global domain and the acceleration relation are separate.

### N17b — DEFINITION

1. **YES**, using the function types in O13 and functions defined on \(D\).
2. —
3. **AGREES** with the acceleration clause.
4. The existence or uniqueness of an amount recovered from \(g(p)\) alone is not established.

### N17c — MODEL PREMISE

1. **YES.** The full domain condition covers every value of \(\mathcal M\).
2. —
3. **AGREES** with the product formula and acceleration relation.
4. It supplies no construction of the functions from the arrangement.

The premise requires both relations simultaneously. The product relation alone places no restriction on \(\Lambda\). The second relation can restrict which \(m\) are compatible with already specified \(\Lambda\) and \(g\).

### N17d — MATHEMATICS

1. **YES.**
2. **TRUE.** If either factor were zero, the product would be \(0\), contradicting \(\mathcal M\ne0\). For \(D=\varnothing\), the universal conclusion holds vacuously.

   The stronger pointwise conclusion is
   \[
   m(p)=\frac{\mathcal M}{f(p)},\qquad
   f(p)=\frac{\mathcal M}{m(p)}
   \]
   at every point of \(D\).

3. **M SAYS MORE.**
4. It establishes neither positivity nor the existence of a platform observer at each point.

### N17e — MATHEMATICS

1. **YES.**
2. **TRUE.** The real zero-product equivalence gives
   \[
   f(p)m(p)=0\iff f(p)=0\ \text{or}\ m(p)=0.
   \]

   | \(f(p)\) | \(m(p)\) | My product |
   |---|---|---|
   | \(0\) | \(0\) | \(0\) |
   | \(0\) | Nonzero | \(0\) |
   | Nonzero | \(0\) | \(0\) |
   | Nonzero | Nonzero | Nonzero |

   The zero factor can vary from point to point. The empty domain also satisfies the equivalence.

3. **M SAYS MORE.**
4. The formula does not select a unique \(m\) wherever both \(\mathcal M=0\) and \(f=0\).

### N17f — MATHEMATICS

1. **YES**, interpreting the empty-domain statement as pairwise equality.
2. **TRUE.** If each product equals \(\mathcal M\), then any two products are equal. Conversely, for a nonempty domain choose \(p_0\in D\) and set \(K=f(p_0)m(p_0)\). Pairwise equality gives \(f(p)m(p)=K\) everywhere.

   On the empty domain, both universal equalities hold for every assigned \(\mathcal M\). No unique common value is selected.

   The strict distinction printed after the proof holds on a nonempty domain when \(\mathcal M\) is independently fixed. For instance, \(f=m=1\) gives the constant product \(1\), which does not equal an independently assigned \(\mathcal M=0\).

3. **M SAYS MORE.**
4. Pairwise equality alone cannot identify the value with the sum of item 1.

### N17g — MATHEMATICS

1. **YES.** The functions and their types are sufficient.
2. **TRUE** for the question this item identifies, namely recovery from \(\Lambda(p)\) and \(g(p)\) alone.

   N17a contains only \(f,m,\mathcal M,D\). Changing \(\Lambda\) and \(g\) with these fixed leaves its truth value unchanged.

   For the constant-zero function,
   \[
   \{a:\Lambda(p)(a)=g(p)\}=
   \begin{cases}
   \mathbb R,&g(p)=0,\\
   \varnothing,&g(p)\ne0.
   \end{cases}
   \]

   For \(\Lambda(p)(a)=a\ell\), with \(\ell\ne0\), the equation \(a\ell=b\ell\) implies \(a=b\).

   **Independent calculation of the corrected example**
   \[
   \begin{aligned}
   \Lambda(p)(a_0)&=0^2\ell=0,\\
   \Lambda(p)(a_0+1)&=1^2\ell=\ell,\\
   \Lambda(p)(a_0-1)&=(-1)^2\ell=\ell.
   \end{aligned}
   \]
   The zero preimage is exactly \(\{a_0\}\). The two distinct arguments differ by \(2\) and have the same image. Every printed value is correct.

   A necessary distinction remains. Unique recovery from the acceleration relation alone differs from uniqueness under both relations in N17c.

   For the entire class \(f(p)\ne0\), a compatible amount is already uniquely determined by \(\mathcal M/f(p)\), even if the acceleration relation has many solutions.

   **Instance.** Take \(\mathcal M=0,\ f=1,\ g=0\), and \(\Lambda(p)(a)=0\) for every \(a\). The acceleration relation admits all real amounts. The two relations together select exactly \(m=0\).

   Consequently, the corrected singleton criterion is valid for recovery through the specified inverse set. It cannot be extended to uniqueness under the whole of N17c.

3. **M SAYS MORE.** It distinguishes dependence, existence, uniqueness and injectivity.
4. S17 does not establish unique recovery from the acceleration relation alone.

**DIFFERENCE — Mostly correct.** The v0.2 domain and zero-rate corrections are correct. The distinction between the product relation and the acceleration relation is correct. The four occurrences counted in S17 are indeed four. The remaining missing distinction is the one between uniqueness from the acceleration relation and uniqueness from the joint premises.

The cited claims about the external Lean implementation and the squared clock factor are not independently checkable here.

## S18

### N18a — MATHEMATICS

1. **YES.**
2. **TRUE.** Pointwise,
   \[
   f(p)m(p)=\mathcal M
   \iff \frac{f(p)m(p)}{f(p)}=\frac{\mathcal M}{f(p)}
   \iff m(p)=\frac{\mathcal M}{f(p)}.
   \]
   All divisions are justified by the hypothesis.

   This holds for positive, negative and zero \(\mathcal M\). For \(D=\varnothing\), both universal statements hold. No acceleration function is used.

3. **AGREES** with the displayed rearrangement and establishes the converse.
4. The applicability of the separately named acceleration relation does not follow from the rearrangement.

**DIFFERENCE — Correct.** The claim about the sole use of a named Lean hypothesis is an externally attributed file-search result.

---

# 6. Item 4 — Momentum

## S19

### N19a — DEFINITION

1. **YES.**
2. —
3. **M SAYS MORE.** It specifies the total, the real time domain and the equality to be tested.
4. The heading alone supplies no derivation.

For \(N=0\), the sum is the zero vector. For \(N=1\), the total is precisely \(p_1(T)\).

**DIFFERENCE — Correct.**

## S20

### N20a — MODEL PREMISE

1. **GAP.** The state space of \(Z\), its exact contents and the corresponding domains of the maps \(\Phi_i\) are unspecified.
2. —
3. **M SAYS SOMETHING ELSE.** Dependence on the present state is a particular mathematical reading of instantaneous change.
4. The premise supplies no requirement that a given change of arrangement produces a nonzero immediate response.

For example, every constant \(\Phi_i\) satisfies the displayed functional dependence. It produces no change at all.

### N20b — NOT STATED ON FILE

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item determines the general maps or the contents of \(Z(T)\). N21g supplies a different, conditional scalar identity.

### N20c — MATHEMATICS

1. **YES.**
2. **TRUE.** If \(T_1=T_2\), the two indicators agree at every \(T\). Their contributions cancel.

   If \(T_1<T_2\), my calculation at \(T_1\) is
   \[
   Y(T_1)=Y_0+1d-0d=Y_0+d.
   \]
   If \(T_2<T_1\), my calculation at \(T_2\) is
   \[
   Y(T_2)=Y_0+0d-1d=Y_0-d.
   \]
   Both differ from \(Y_0\) because \(d\ne0\). For \(d=0\) the result is identically \(Y_0\), as printed.

3. **M SAYS LESS.** The result covers an exactly specified pair of equal and opposite step changes.
4. It does not establish instantaneous change for arbitrary histories, arbitrary numbers of changes or arbitrary arrangements.

### N20d — NOT FIXED

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item identifies the physical time shared across separated bodies. Assigning a real coordinate to every body does not supply that identification.

**DIFFERENCE — Correct, incomplete.** The differing status of the instantaneous-change statement is accurately reported. The limited two-step construction in N20c and the possibility of constant response maps in N20a should also be distinguished from the unrestricted prose.

## S21

### N21a — DEFINITION

1. **YES.**
2. —
3. **AGREES** with the mathematical type of the forces.
4. Their determination by the arrangement is separate.

### N21b — MODEL PREMISE

1. **YES**, including \(N=0\).
2. —
3. **AGREES** with the zero-sum clause.
4. It does not establish same-moment dependence or differentiability.

### N21c — MODEL PREMISE

1. **YES.**
2. —
3. **AGREES** with S21's stated differential hypothesis.
4. No further mechanics follows from its attribution alone.

The document correctly identifies the IMPORT and uses it explicitly in the subsequent equivalence.

### N21d — MATHEMATICS

1. **YES.**
2. **TRUE.** For arbitrary finite \(N\),
   \[
   P'(T)=\sum_{i=1}^N p_i'(T)
        =\sum_{i=1}^N F_i(T)=0.
   \]
   For each coordinate \(r\) and \(T_1<T_2\), the mean value theorem gives
   \[
   P_r(T_2)-P_r(T_1)=P_r'(\xi_r)(T_2-T_1)=0.
   \]
   The coordinate points \(\xi_r\) need not coincide.

   When \(T_1=T_2\), the equality is immediate. Reverse ordering follows by exchanging the moments.

   | Case | Document | My result |
   |---|---|---|
   | \(N=0\) | \(P=0\) | Empty vector sum \(=0\) |
   | \(N=1\) | \(F_1=0,\ p_1\) constant | \(p_1'=F_1=0\) |
   | Arbitrary finite \(N\) | Constant total | \(P(T_2)-P(T_1)=0\) |

   The proof works in every finite coordinate dimension.

3. **AGREES** with the stated implication.
4. The same-moment dependence in N20a is unused. The conclusion rests on N21b and the explicitly imported N21c.

### N21e — MATHEMATICS

1. **YES.**
2. **TRUE.** Differentiating a constant vector gives
   \[
   0=P'(T)=\sum_i p_i'(T)=\sum_iF_i(T).
   \]
   This also holds for zero and one body.

3. **M SAYS MORE.** It proves the converse.
4. It does not derive a conservation premise without assuming the other equality and N21c.

### N21f — MATHEMATICS

1. **YES.** The v0.2 definition of interval covers the empty set and a single point.
2. **TRUE.** The previous proof gap is closed.

   Let \(\mathcal T\) be any open noninterval. By the stated definition there exist \(a,b\in\mathcal T\) and \(c\notin\mathcal T\) with
   \[
   a<c<b.
   \]
   Define \(p_1\) by the two sides of \(c\), with values \(0\) and \(w\ne0\). Set every other momentum and every force to zero.

   For each \(t\in\mathcal T\), openness supplies \(\epsilon_1>0\) with its surrounding interval in \(\mathcal T\). Since \(t\ne c\), take
   \[
   \epsilon=\min\{\epsilon_1,|t-c|/2\}>0.
   \]
   The momentum is constant throughout that neighborhood. Thus every derivative vanishes. Nevertheless,
   \[
   P(a)=0,\qquad P(b)=w\ne0.
   \]
   This proves the whole stated class independently of the toy calculation.

   **Toy calculation**

   | Quantity | Document | My calculation |
   |---|---|---|
   | Time set | \((0,1)\cup(2,3)\) | Two disjoint open intervals |
   | Bodies | \(1\) | \(N=1\) |
   | Force | \(0\) | \(P'=0\) on both intervals |
   | First total | \(0\) | \(P(1/2)=0\) |
   | Second total | \(w\) | \(P(5/2)=w\) |
   | Difference | Two different values | \(P(5/2)-P(1/2)=w\ne0\) |

   **Boundary cases**

   - For \(N=0\), the total is zero on every time set.
   - For the empty set, equality at every pair of moments holds vacuously.
   - For a singleton, the only comparison is a point with itself.
   - At an isolated point, the punctured set supplies no approaching quotient and therefore no distinguished derivative value.
   - For arbitrary noninterval sets without isolated points, the same cut construction also works with derivatives taken relative to the set.
   - A finite set of two or more distinct moments is a noninterval with isolated points. Its treatment depends on the derivative convention, exactly as part (iii) recognizes.

   The interval requirement concerns a uniform guarantee from the derivative hypothesis. A particular constant momentum history can of course remain constant on a disconnected set.

3. **M SAYS MORE.** It exposes the time-domain dependence of the implication.
4. S21 does not specify the meaning of differentiation on an arbitrary noninterval or discrete set.

### N21g — MATHEMATICS

1. **YES**, taking \(c\) as a real scalar and the printed derivative hypothesis literally.
2. **TRUE.** Write \(U=(u,\ldots,u)\). Differentiating the constant function of \(t\) at zero gives
   \[
   0=B'(U).
   \]
   The direction vector satisfies \(U=\sum_i U_i\), so
   \[
   -c^2\sum_iB'(U_i)=-c^2 B'(U)=0.
   \]
   For \(n=0\) the sum is \(0\). For \(n=1\) the derivative vanishes in every direction. For \(c=0\) the scaled expression is \(0\) directly.

   Translation invariance along the specified lines through \(P\) suffices. Global translation invariance at every configuration is unnecessary for this result.

3. **M SAYS SOMETHING ELSE.** It gives a scalar directional identity conditional on a differentiable invariant function.
4. Identification of each directional expression with the corresponding physical force component is additional and explicitly attributed as an IMPORT.

**DIFFERENCE — Correct, incomplete.** N21d and N21e never use N20a. N21g likewise does not establish the physical identification of the forces or their same-moment dependence. The force expression and the derivative of the momentum are separate inputs.

## S22

### N22a — DEFINITIONS

1. **GAP.** The normalized post-filter odds require \(\sum P_0g\ne0\). The overlap mean requires \(\rho\ne0\). The inequalities in O17 and the later N22b hypotheses remove these problems for the particular overlap calculation. They do not establish a nonzero denominator for arbitrary \(g\) in N22a itself.
2. —
3. **M SAYS MORE.** It selects two bodies, three coordinates, product odds and specific mean-place quantities.
4. The general filter of Granularity is not identified by these definitions. Nonnegative odds and the correspondence between equal labels and equal physical places are also absent.

If distinct indices \(i\ne j\) can satisfy \(x_i=x_j\), an off-diagonal option can have equal physical places. This matters for the interpretation of the removed options.

### N22b — MATHEMATICS

1. **YES** under its own hypotheses.
2. **TRUE.** The normalization calculation is
   \[
   \begin{aligned}
   \sum_{i,j}P_0(i,j)g(i,j)
   &=\sum_{i,j}p_A(i)p_B(j)-\sum_i p_A(i)p_B(i)\\
   &=\left(\sum_i p_A(i)\right)\left(\sum_jp_B(j)\right)-\rho\\
   &=1\cdot1-\rho=1-\rho>0.
   \end{aligned}
   \]
   For body A,
   \[
   \begin{aligned}
   \sum_{i,j}P_0(i,j)g(i,j)x_i
   &=\sum_i p_A(i)x_i\sum_jp_B(j)
     -\sum_i p_A(i)p_B(i)x_i\\
   &=\bar x_A-\rho x_{\rm ov},\\
   \bar x_A^1&=\frac{\bar x_A-\rho x_{\rm ov}}{1-\rho},\\
   \Delta_A&=\frac{\bar x_A-\rho x_{\rm ov}-(1-\rho)\bar x_A}{1-\rho}\\
   &=\frac{\rho(\bar x_A-x_{\rm ov})}{1-\rho}
   =-k(x_{\rm ov}-\bar x_A).
   \end{aligned}
   \]
   For body B,
   \[
   \bar x_B^1=\frac{\bar x_B-\rho x_{\rm ov}}{1-\rho},
   \qquad
   \Delta_B=-k(x_{\rm ov}-\bar x_B).
   \]
   These agree exactly with the document.

   The algebra holds even for signed normalized weights under its numerical hypotheses. Calling them odds requires the further sign condition.

   An empty index set cannot satisfy normalization. A one-member index set has \(\rho=1\), excluded here. Coincident physical coordinates do not invalidate the indexed algebra.

3. **M SAYS LESS.** It gives the shifts under a particular filter.
4. The actual applicability of this filter and the origin of its hypotheses are not established.

### N22c — MATHEMATICS

1. **YES.**
2. **TRUE.** Put \(W=E_A+E_B>0\). My calculation gives
   \[
   \begin{aligned}
   E_A\Delta_A+E_B\Delta_B
   &=-k\left(Wx_{\rm ov}-E_A\bar x_A-E_B\bar x_B\right)\\
   &=-kW(x_{\rm ov}-X_0),\\
   X(\bar x_A^1,\bar x_B^1)-X_0
   &=-k(x_{\rm ov}-X_0).
   \end{aligned}
   \]
   Since \(k>0\), the centre is kept exactly when \(x_{\rm ov}=X_0\).

   For each body,
   \[
   \begin{aligned}
   (\bar x_a-O)\times\Delta_a
   &=-k(\bar x_a-O)\times
   \left[(x_{\rm ov}-O)-(\bar x_a-O)\right]\\
   &=-k(\bar x_a-O)\times(x_{\rm ov}-O).
   \end{aligned}
   \]
   Summing gives
   \[
   M(O)=-kW(X_0-O)\times(x_{\rm ov}-O).
   \]
   If \(x_{\rm ov}=X_0\), this is zero.

   Otherwise choose \(e\) independent of \(x_{\rm ov}-X_0\) and \(O=X_0-e\). Then
   \[
   e\times(x_{\rm ov}-X_0+e)
   =e\times(x_{\rm ov}-X_0)+0\ne0.
   \]
   Each printed sign and factor is correct.

   Equal mean places cause no exception. The same proof in wedge notation works in every dimension \(d\ge2\). In one coordinate the moment condition alone is automatic.

   The algebra actually needs \(W\ne0\) and \(k\ne0\). Individual positivity is stronger than required for the equivalence itself.

3. **AGREES** within the named two-body setting.
4. A physical interpretation as conservation of momentum through motion or through time is absent.

### N22d — NOT FIXED

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item supplies the specified step from offset to acceleration.

**DIFFERENCE — Correct, incomplete.** The restriction to two bodies and product odds is correctly identified. The indexed filter removes diagonal pairs. Identifying those with all and only physical overlaps additionally requires suitable uniqueness of the place labels.

## S23

### N23a — MATHEMATICS

1. **YES**, through N22c.
2. **TRUE.** N22c proves
   \[
   (a)\iff(c),\qquad(b)\iff(c),
   \]
   so \((a)\iff(b)\) in that setting.
3. **M SAYS LESS.** It concerns the specified centre and shift moment.
4. The broader interpretation of linear and angular momentum, including the unrepresented spin part, is not established.

**DIFFERENCE — The v0.2 correction is correct.** The claims about the existence of counterexamples and the possibility of special cases with \(S=0\) are valid. Equal centres force \(S=0\). The separate history-wide assertion is not printed as a proof.

## S24

### N24a — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **YES.**
2. —
3. **AGREES.**
4. No other item establishes what supplies the condition. Examples satisfying it do not establish what produces it.

**DIFFERENCE — Correct.**

## S25

### N25a — MATHEMATICS

1. **YES**, for inspection of the hypotheses printed in N22b and N22c.
2. **TRUE.** The list contains ten named hypotheses. My count is
   \[
   2\text{ normalizations}+1\text{ product}+2\text{ pass conditions}
   +1\text{ filter}+2\text{ overlap bounds}+2\text{ amount bounds}=10.
   \]
   None explicitly states preservation of the centre, momentum, total energy or another physical total across the event. None is \(p_i'=F_i\).

   Normalization of the odds is among the hypotheses, and normalization of the resulting odds is a consequence. This does not insert the physical preservation claims into the theorem.

   The external ledger and actual Lean declaration are not independently available. The printed hypotheses suffice for the inspection.

3. **M SAYS LESS.** It inspects the hypotheses of the specified implication.
4. The aim of deriving physical momentum from Collapse and Granularity is not established.

**DIFFERENCE — The v0.2 correction is correct.** The inspection is confined to the two specified results. It does not cover every later construction.

## S26

### N26a — DEFINITION

1. **YES** as a location reference.
2. —
3. **M SAYS LESS.**
4. The actual statement and complete hypotheses of the external central result are not printed here.

No separate DIFFERENCE line is printed.

## S27

### N27a — DEFINITIONS

1. **YES**, with an interpretation issue for \(N=0\). The v0.2 restriction correctly excludes all three centres when the total amount is zero. \(S\) also contains \(X_0\) and lacks an independent definition in that case. The expression for \(M(O)\) can be evaluated as an empty sum without a centre.
2. —
3. **M SAYS MORE.** It gives arbitrary finite \(N\), a binary filter, positive fixed amounts, and a vector space of places.
4. Nonnegative odds are unstated. The mathematical options are not independently identified with actual particle collisions.

For the two denominator conditions,
\[
0<\rho<1\implies 1-\rho>0,\quad k>0.
\]
Since every amount is positive, \(\sum_a\mathcal E_a>0\) exactly when \(N\ge1\).

The empty option set cannot satisfy normalization. A singleton option set cannot satisfy the binary-filter condition \(0<\rho<1\).

### N27b — MATHEMATICS

1. **YES.**
2. **TRUE.** My calculation for every body is
   \[
   \begin{aligned}
   \sum_oP_0(o)g(o)
   &=\sum_oP_0(o)-\sum_{o\in R}P_0(o)=1-\rho,\\
   \sum_oP_0(o)g(o)x_a(o)
   &=\bar x_a-\sum_{o\in R}P_0(o)x_a(o)\\
   &=\bar x_a-\rho m_a,\\
   \sum_oP_1(o)x_a(o)
   &=\frac{\bar x_a-\rho m_a}{1-\rho},\\
   \Delta_a
   &=\frac{\bar x_a-\rho m_a-(1-\rho)\bar x_a}{1-\rho}\\
   &=\frac{\rho(\bar x_a-m_a)}{1-\rho}
   =-k(m_a-\bar x_a).
   \end{aligned}
   \]
   Every printed step agrees.

   No product assumption is used. For \(N=0\), the statement for every body holds vacuously.

3. **M SAYS MORE.** It supplies a general shift identity for the given binary filter.
4. It does not establish which options are physically removed.

### N27c — MATHEMATICS

1. **YES.** The v0.2 restriction \(N\ge1\) repairs the undefined centres.
2. **TRUE.** Write
   \[
   W=\sum_a\mathcal E_a,\quad
   A_a=\bar x_a-X_0,\quad B_a=m_a-X_0,\quad h=X_0-O.
   \]
   Then
   \[
   \sum_a\mathcal E_a A_a=0,\qquad
   \sum_a\mathcal E_a B_a=W(X_R-X_0).
   \]

   **Centre calculation**
   \[
   \begin{aligned}
   W(X_1-X_0)
   &=\sum_a\mathcal E_a\Delta_a\\
   &=-k\sum_a\mathcal E_a(m_a-\bar x_a)\\
   &=-k(WX_R-WX_0).
   \end{aligned}
   \]
   Dividing by \(W>0\) gives the printed
   \[
   X_1-X_0=-k(X_R-X_0).
   \]

   **Wedge calculation**
   \[
   \begin{aligned}
   (\bar x_a-O)\wedge\Delta_a
   &=-k(\bar x_a-O)\wedge(m_a-\bar x_a)\\
   &=-k(\bar x_a-O)\wedge
     [(m_a-O)-(\bar x_a-O)]\\
   &=-k(\bar x_a-O)\wedge(m_a-O).
   \end{aligned}
   \]
   Expanding the last wedge gives
   \[
   \begin{aligned}
   (A_a+h)\wedge(B_a+h)
   &=A_a\wedge B_a+A_a\wedge h+h\wedge B_a+h\wedge h\\
   &=A_a\wedge B_a+A_a\wedge h+h\wedge B_a.
   \end{aligned}
   \]
   After summation,
   \[
   \begin{aligned}
   \sum_a\mathcal E_a A_a\wedge B_a&=S,\\
   \sum_a\mathcal E_a A_a\wedge h&=0\wedge h=0,\\
   \sum_a\mathcal E_a h\wedge B_a&=Wh\wedge(X_R-X_0).
   \end{aligned}
   \]
   Consequently,
   \[
   M(O)=-k[S+W(X_0-O)\wedge(X_R-X_0)].
   \]
   Every sign, factor and cancelled term agrees.

   **Boundary cases**

   - \(N=1\) gives \(X_0=\bar x_1,\ X_R=m_1,\ S=0\).
   - \(d=1\) gives \(M(O)=0\) and \(S=0\), independently of centre displacement.
   - For equal centres \(A_a=0\) for every body, hence \(S=0\).
   - \(N=0\) is correctly excluded from the centre statement.

3. **M SAYS MORE.** The decomposition applies to arbitrary \(N\ge1\).
4. No physical origin of the joint odds or amount hypotheses follows.

### N27d — MATHEMATICS

1. **YES.**
2. **TRUE.** My expansion is
   \[
   \begin{aligned}
   S&=\sum_a\mathcal E_a(\bar x_a-X_0)\wedge m_a\\
   &\quad-\left(\sum_a\mathcal E_a(\bar x_a-X_0)\right)\wedge X_0\\
   &=\mathcal E_A(\bar x_A-X_0)\wedge m_A
   +\mathcal E_B(\bar x_B-X_0)\wedge m_B.
   \end{aligned}
   \]
   Since
   \[
   \mathcal E_B(\bar x_B-X_0)=-\mathcal E_A(\bar x_A-X_0),
   \]
   this gives the printed
   \[
   S=\mathcal E_A(\bar x_A-X_0)\wedge(m_A-m_B).
   \]

   Equal removed places give
   \[
   m_A-m_B
   =\rho^{-1}\sum_{o\in R}P_0(o)[x_A(o)-x_B(o)]
   =0.
   \]
   Hence \(S=0\). N27c and N28a supply both stated equivalences in \(d\ge2\).

   The stronger sufficient condition here is equality of the two removed means. Pointwise equality on every removed option is sufficient and need not be necessary.

   In \(d=1\) the moment condition is automatic. The centre condition remains meaningful.

3. **AGREES** with the stated mathematical class in S27.
4. Identifying every physical collision with precisely this removed-option class is not established.

### N27e — MATHEMATICS

1. **YES**, with the positive amounts of N27a.
2. **TRUE.** Let \(A=\mathcal E_A,\ B=\mathcal E_B,\ W=A+B\), and choose \(v\) independent of \(\bar x_A-\bar x_B\). An explicit verification of the printed existence step is
   \[
   m_A=X_0+\frac BWv,\qquad
   m_B=X_0-\frac AWv.
   \]
   Then
   \[
   Am_A+Bm_B=WX_0,\qquad m_A-m_B=v.
   \]
   For either body the two-option average is
   \[
   \rho m_a+(1-\rho)\frac{\bar x_a-\rho m_a}{1-\rho}
   =\bar x_a.
   \]
   Also,
   \[
   \bar x_A-X_0=\frac B W(\bar x_A-\bar x_B),
   \]
   so
   \[
   S=\frac{AB}{W}(\bar x_A-\bar x_B)\wedge v\ne0.
   \]
   The kept difference is
   \[
   \frac{\bar x_A-\bar x_B-\rho v}{1-\rho}\ne0.
   \]
   Both arguments of nonvanishing follow from independence. Finally,
   \[
   M(X_0)=-kS\ne0.
   \]
   Since \(X_R=X_0\), the stronger conclusion is \(M(O)=-kS\ne0\) for **every** origin.

   **Smallest explicit instance of the construction.** In two coordinates take equal unit amounts,
   \[
   \bar x_A=(1,0),\quad\bar x_B=(-1,0),\quad \rho=\tfrac12,
   \]
   and removed places \((0,1),(0,-1)\). The kept places are \((2,-1),(-2,1)\). Both means are as specified, \(X_R=X_0=0,\ k=1,\ S=2\), and \(M(O)=-2\).

3. **M SAYS MORE.** It exhibits failure outside the equal-removed-place class.
4. Its two options are one-moment options. Realization by the separately mentioned whole histories is absent.

**DIFFERENCE — Mostly correct.** The printed distinctions concerning product odds, amount assumptions and histories are correct. The claim equating diagonal options with physical coincidence in the earlier setting needs uniqueness of place labels. The additional restriction \(0<\rho<1\) should also be explicit in any unrestricted use of “every joint odds.”

## S28

### N28a — MATHEMATICS

1. **YES.** The corrected conditions \(N\ge1,\ d\ge2\) suffice.
2. **TRUE.** If \(X_R=X_0\) and \(S=0\), N27c gives \(M(O)=0\).

   Conversely,
   \[
   M(X_0)=-k[S+W\,0\wedge(X_R-X_0)]=-kS.
   \]
   Hence \(S=0\). The remaining condition is
   \[
   W(X_0-O)\wedge(X_R-X_0)=0
   \]
   for every origin. If \(X_R-X_0\ne0\), dimension at least two supplies an independent vector \(u\). Taking \(O=X_0-u\) gives a nonzero wedge, a contradiction.

   **Boundary cases**

   - \(N=0\) gives the empty moment sum \(0\). The centres are undefined.
   - \(N=1\) gives \(S=0\), leaving precisely the centre condition in dimension at least two.
   - \(d=1\) gives identically zero moments.
   - In dimension zero all places agree and every wedge is zero.
   - Equal centres give \(S=0\). The remaining condition is \(X_R=X_0\).

3. **AGREES** for \(N\ge1,\ d\ge2\).
4. The unrestricted wording of S28 does not itself exclude zero bodies.

### N28b — MATHEMATICS

1. **GAP in the polygon sentence.** The setting equips \(V\) with real vector-space structure. A scalar signed area in an arbitrary plane requires a specified area coordinate or an equivalent identification. The wedge sum itself is well formed.
2. **FALSE as written**, because the unrestricted scalar area identification is included in the item. The principal construction, balance calculation, wedge formula and nonvanishing conclusion are true.

   **General construction check**

   Distinct bodies coincide precisely when
   \[
   a+o_a\equiv b+o_b\pmod N.
   \]
   Since \(o_a-o_b\in\{-1,0,1\}\), a collision between distinct bodies requires neighboring indices. For \(b=a+1\) it requires \(o_a=1,\ o_{a+1}=0\).

   Every nonconstant binary cycle contains a transition from \(1\) to \(0\). Consequently precisely two options survive.

   | Quantity | Document | My calculation |
   |---|---|---|
   | Total options | \(\{0,1\}^N\) | \(2^N\) |
   | Kept options | \(2\) | \(2\) |
   | Removed options | Implicit | \(2^N-2\) |
   | First kept share | \(\alpha^N\) | \(\prod_{a=1}^N\alpha=\alpha^N\) |
   | Second kept share | \((1-\alpha)^N\) | \(\prod_{a=1}^N(1-\alpha)=(1-\alpha)^N\) |
   | Removed share | \(1-\alpha^N-(1-\alpha)^N\) | Same |
   | First normalized share | \(\beta\) | \(\alpha^N/[\alpha^N+(1-\alpha)^N]\) |

   Both kept options have positive share, and a nonconstant option has positive share. Thus \(0<\rho<1\).

   The mean displacement is
   \[
   \begin{aligned}
   \Delta_a
   &=\beta p_a+(1-\beta)p_{a+1}
     -\alpha p_a-(1-\alpha)p_{a+1}\\
   &=(\beta-\alpha)(p_a-p_{a+1}).
   \end{aligned}
   \]
   Therefore
   \[
   \sum_a\mathcal E_a\Delta_a
   =-(\beta-\alpha)\sum_a\mathcal E_a(p_{a+1}-p_a)=0.
   \]

   **Wedge calculation**
   \[
   \begin{aligned}
   (\alpha u+(1-\alpha)w)\wedge(u-w)
   &=\alpha u\wedge u-\alpha u\wedge w\\
   &\quad +(1-\alpha)w\wedge u-(1-\alpha)w\wedge w\\
   &=-\alpha u\wedge w-(1-\alpha)u\wedge w\\
   &=-u\wedge w.
   \end{aligned}
   \]
   The origin-dependent term expands as
   \[
   \begin{aligned}
   (p_a-O)\wedge(p_{a+1}-O)
   &=p_a\wedge p_{a+1}-p_a\wedge O-O\wedge p_{a+1}\\
   &=p_a\wedge p_{a+1}+(p_{a+1}-p_a)\wedge O.
   \end{aligned}
   \]
   Its second part sums to zero. Consequently,
   \[
   \boxed{M(O)=-(\beta-\alpha)\sum_a\mathcal E_ap_a\wedge p_{a+1}}.
   \]
   The printed expression is correct for every origin.

   **Check of the exceptional share**
   \[
   \begin{aligned}
   \beta=\alpha
   &\iff \alpha^N=\alpha[\alpha^N+(1-\alpha)^N]\\
   &\iff \alpha^N(1-\alpha)=\alpha(1-\alpha)^N\\
   &\iff \alpha^{N-1}=(1-\alpha)^{N-1}\\
   &\iff \alpha=1-\alpha\\
   &\iff \alpha=\tfrac12.
   \end{aligned}
   \]
   All divisions use positive factors. The final equivalence follows from strict increase of the positive integer power.

   For equal amounts the balance telescopes to zero, and the translation calculation gives
   \[
   \sum_a (p_a+c)\wedge(p_{a+1}+c)
   -\sum_a p_a\wedge p_{a+1}
   =\left(\sum_a p_a\right)\wedge c+
   c\wedge\left(\sum_a p_{a+1}\right)=0.
   \]

   **False clause and counterexample class**

   For a polygon in any plane of a space with \(d\ge3\), the ambient wedge sum is an element of \(\bigwedge^2 V\). A scalar signed area is a number. Translation into a plane through the origin does not supply an identification of these two objects.

   For every independent pair \(u,v\), the triangle with corners \(0,u,v\) has wedge sum \(u\wedge v\). In ambient coordinates this need not have a single nonzero component.

   **Smallest instance.** Take \(N=3,\ d=3\), unit amounts, and
   \[
   p_0=(0,0,0),\quad p_1=(1,0,1),\quad p_2=(0,1,0).
   \]
   The three independent wedge components, in order \(12,13,23\), give
   \[
   \sum_a p_a\wedge p_{a+1}=(1,0,-1).
   \]
   The ordinary Euclidean triangle area is \(\sqrt2/2\). Twice its unsigned area is \(\sqrt2\). Neither choice of scalar sign gives the ambient object \((1,0,-1)\).

   The area assertion is correct in oriented plane coordinates, with the corresponding identification understood. The unrestricted ambient equality is missing that identification.

   The required **nonzero wedge conclusion survives in every dimension**. The planar coordinate determinant is nonzero, and inclusion of the plane into \(V\) preserves the nonzero wedge.

   **Independent numerical test of the principal construction.** With the same triangle and \(\alpha=1/3\),
   \[
   \begin{aligned}
   \alpha^3&=\frac1{27},&
   (1-\alpha)^3&=\frac8{27},\\
   \rho&=1-\frac9{27}=\frac23,&
   \beta&=\frac19,\\
   \beta-\alpha&=-\frac29,&
   k&=2.
   \end{aligned}
   \]
   Thus
   \[
   M(O)=\frac29(1,0,-1)\ne0
   \]
   at every origin, while the centre is kept.

3. **AGREES** with S28's nonimplication for every \(N\ge3\). It adds a polygon characterization whose scalar identification requires more structure.
4. The construction does not establish that the actual physical odds include these particular members.

### N28c — MATHEMATICS

1. **YES.** The stated finite-dimensional real setting and positive amounts suffice.
2. **TRUE.** The proof works for all the stated centres, including repeated centres short of complete coincidence.

   **Choice of three bodies**

   Choose \(\bar x_i\ne\bar x_j\) and a third body \(l\). If
   \[
   \bar x_l=\frac{\mathcal E_i\bar x_i+\mathcal E_j\bar x_j}
   {\mathcal E_i+\mathcal E_j},
   \]
   positivity places \(\bar x_l\) strictly between the first two. The weighted mean of \(i,l\) then lies strictly between \(\bar x_i,\bar x_l\) and cannot equal \(\bar x_j\). The replacement pair therefore works.

   **Amounts and means**

   Put \(A=\mathcal E_i+\mathcal E_j\) and \(L=\mathcal E_l\). Independent verification gives
   \[
   \begin{aligned}
   \sum_a\mathcal E_a\delta_a
   &=\mathcal E_i tu+\mathcal E_j tu
     -L\frac{tA}{L}u=0,\\
   \sum_a\mathcal E_a m_a
   &=WX_0+0+0=WX_0,\\
   X_R&=X_0,\\
   \rho m_a+(1-\rho)y_a&=\rho m_a+\bar x_a-\rho m_a
   =\bar x_a.
   \end{aligned}
   \]
   Since \(m_i=m_j\), the removed option contains a coincident pair.

   **Wedge calculation**

   The contribution of the \(\delta\) terms is
   \[
   \begin{aligned}
   &t\mathcal E_i(\bar x_i-X_0)\wedge u
   +t\mathcal E_j(\bar x_j-X_0)\wedge u
   -tA(\bar x_l-X_0)\wedge u\\
   &\quad=t[\mathcal E_i\bar x_i+\mathcal E_j\bar x_j-A\bar x_l]
   \wedge u\\
   &\quad=tA(\mu_{ij}-\bar x_l)\wedge u\\
   &\quad=tAw\wedge u.
   \end{aligned}
   \]
   Hence
   \[
   S=tAw\wedge u+
   \sum_a\mathcal E_a(\bar x_a-X_0)\wedge\eta_a.
   \]
   At any fixed \(t\ne0\), the first term is nonzero. Continuity gives a neighborhood of \(\eta=0\) where the whole sum is nonzero.

   **Kept-place calculation**

   For the selected pair,
   \[
   y_i-y_j=\frac{\bar x_i-\bar x_j}{1-\rho}\ne0.
   \]
   For another pair choose \(a\notin\{i,j\}\). Take the allowed perturbation
   \[
   \eta_a=v,\qquad
   \eta_i=\eta_j=-\frac{\mathcal E_a}{A}v
   \]
   with the other entries zero. Its weighted sum is
   \[
   \mathcal E_av-A\frac{\mathcal E_a}{A}v=0.
   \]
   If \(b\notin\{i,j\}\), the change in \(y_a-y_b\) is
   \[
   -\frac{\rho}{1-\rho}v\ne0.
   \]
   If \(b\in\{i,j\}\), the change is
   \[
   -\frac{\rho}{1-\rho}\left(1+\frac{\mathcal E_a}{A}\right)v\ne0.
   \]
   Thus every unwanted equality determines an empty or proper affine subset of the allowed parameter space.

   There are at most \(N(N-1)/2\) such pair conditions. A finite union of proper affine subsets of a finite-dimensional real vector space has empty interior. The required simultaneous avoidance therefore follows.

   This last argument remains valid when \(N=3\). The allowed perturbations then still change the remaining pair differences.

   **Equal-centre exception**

   Where every \(\bar x_a=x\),
   \[
   X_0=\frac{Wx}{W}=x,\qquad
   S=\sum_a\mathcal E_a\,0\wedge(m_a-X_0)=0.
   \]
   The printed exception is exact.

3. **M SAYS MORE.** It proves existence for every positive amount list, every nonconstant centre list, and every allowed removed share.
4. The generated joint odds are not shown to belong to the physically produced class.

### N28d — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **YES.**
2. —
3. **AGREES.**
4. No other item establishes membership of the constructed odds in the physical class described in the quotation.

**DIFFERENCE — Mostly correct.** The extra hypotheses, unprinted history argument and status of the physical odds are correctly distinguished. It misses the zero-body limitation in the prose and the distinction between an ambient wedge and a scalar polygon area. The external review and premise classifications are named only.

---

# 7. Item 5 — Charge and signed baryon number

## S29

### N29a — DEFINITION

1. **YES.**
2. —
3. **AGREES.**
4. The heading supplies neither reading.

## S30

### N30a — DEFINITIONS

1. **YES** for all \(n\in\mathbb N\).
2. —
3. **M SAYS MORE.** It introduces complex inputs and outcomes, squared magnitudes, passing faces, and whole outcomes.
4. The selection of these mathematical quantities as the actual readings of the two physical totals is absent.

For \(n=0\) the weighted sum is zero, the whole-share condition is vacuous, and the normalization condition fails because \(0\ne1\).

### N30b — DEFINITIONS

1. **YES.**
2. —
3. **M SAYS MORE.** It distinguishes allowed occurrence from mathematical roll.
4. The actual occurrence relation and conserved-reading set are not constructed.

The implication from roll to occurrence at an input does not imply that every occurrence is a roll.

### N30c — MODEL PREMISE

1. **YES**, with the two readings taken as abstract members of the specified set.
2. —
3. **AGREES** with preservation over occurrences.
4. The numerical readings and their realization on the stated geometry remain unspecified.

### N30d — MATHEMATICS

1. **YES.**
2. **TRUE.** Let \(J\) be the passing occupied faces. For each \(j\in J\), the unit vector \(e_j\) is a roll and
   \[
   \operatorname{wtotal}(q,e_j)
   =q_j\cdot1+\sum_{i\ne j}q_i\cdot0=q_j.
   \]
   Preservation for all rolls implies the face condition.

   Conversely, the shares belong to \(\{0,1\}\) and sum to \(1\), so exactly one share equals \(1\). Its index belongs to \(J\). The weighted total is therefore precisely the corresponding \(q_j\).

   This conclusion allows an arbitrary complex phase at the occupied outcome face.

   For \(J=\varnothing\), there are no rolls and the face condition is vacuous. This includes \(n=0\) and the zero input.

3. **M SAYS MORE.** It proves a necessary and sufficient condition.
4. It does not establish that every mathematical roll occurs.

### N30e — MATHEMATICS

1. **YES.**
2. **TRUE.** At the specified input,
   \[
   \operatorname{Roll}(b,c)
   \implies\operatorname{Occurs}(b,c)
   \implies\operatorname{wtotal}(q,c)=\operatorname{wtotal}(q,b).
   \]
   N30d then gives
   \[
   q_j=\operatorname{wtotal}(q,b)=q_k
   \]
   on passing occupied faces.

   Empty passing support makes all three conclusions vacuous. A single passing occupied face makes the pair equality immediate while retaining the nontrivial face condition.

3. **M SAYS MORE.** It derives restrictions on the individual readings from the occurrence and preservation premises.
4. The physical assertion that every relevant roll occurs is an additional hypothesis.

### N30f — MATHEMATICS

1. **YES.**
2. **TRUE.** Whole nonnegative shares summing to one imply exactly one occupied input face \(j_0\). Therefore
   \[
   \operatorname{wtotal}(q,b)=q_{j_0}.
   \]
   Every roll, when one exists, occupies the same face and has the same total. If that face does not pass, there are no rolls.

   For \(n=0\), the input hypothesis fails. For \(n=1\), it gives the usual single occupied face.

3. **M SAYS MORE.** It gives a sufficient special case without N30c.
4. It does not establish preservation for arbitrary normalized inputs.

### N30g — MATHEMATICS

1. **YES** for the universal statement. The toy roll requires face 2 to pass, as supplied by the preceding class when applied to the example.
2. **TRUE.** The v0.2 class is proved independently of the example.

   For any two passing occupied faces with \(q_j\ne q_k\), the two unit rolls have respective totals \(q_j\) and \(q_k\). A single real input total cannot equal both distinct numbers. At least one roll changes the total.

   This argument uses neither normalization of \(b\) nor normalization of its support weights. For \(q=e_k\),
   \[
   q_j=0,\qquad q_k=1.
   \]
   Two different indices require \(n\ge2\).

   **Toy calculation**

   Write \(z=(1+i)/2\). Then
   \[
   |z|^2=\frac{(1+i)(1-i)}4=\frac{2}{4}=\frac12.
   \]

   | Quantity | Document | My calculation |
   |---|---|---|
   | First share | \(1/2\) | \(1/2\) |
   | Second share | \(1/2\) | \(1/2\) |
   | Sum | \(1\) | \(1/2+1/2=1\) |
   | Input total for \((0,1)\) | \(1/2\) | \(0(1/2)+1(1/2)=1/2\) |
   | Outcome total at \(e_2\) | \(1\) | \(0(0)+1(1)=1\) |
   | Change | Unequal | \(1-1/2=1/2\) |
   | Input total for \((0,2)\) | Same example cited | \(0(1/2)+2(1/2)=1\) |
   | Outcome total for \((0,2)\) | Same example cited | \(0(0)+2(1)=2\) |
   | Change for \((0,2)\) | Implicit | \(2-1=1\) |

   The broader class includes inputs with more than two occupied faces.

3. **M SAYS MORE.** It proves that the roll conditions alone do not force preservation for every reading.
4. The particular constructed reading is not identified as actual electric charge or signed baryon number.

### N30h — MATHEMATICS

1. **YES.**
2. **TRUE.** Assume a passing face \(j\).

   | Input and outcome | Document | My calculation |
   |---|---|---|
   | \(2e_j\) | \(4q_j\) | \(|2|^2q_j=4q_j\) |
   | \(e_j\) | \(q_j\) | \(|1|^2q_j=q_j\) |
   | Equality | \(q_j=0\) | \(4q_j=q_j\Rightarrow3q_j=0\Rightarrow q_j=0\) |
   | \(e_j+e_i,\ i\ne j\) | \(q_j+q_i\) | \(1q_j+1q_i=q_j+q_i\) |
   | Roll \(e_j\) | \(q_j\) | \(q_j+q_i=q_j\Rightarrow q_i=0\) |

   The proof works for \(n=1\) through the first input alone. For \(n=0\), or no passing face, the antecedent requiring a passing face fails. An empty conserved-reading set gives a vacuous conclusion.

   **Stronger result concerning the domain of inputs.** If every roll occurs only for every normalized input, the same all-zero conclusion does not follow. For a constant reading \(q_i=r\), the weighted total of every normalized input and every roll is \(r\), including \(r\ne0\). The unnormalized inputs in the printed proof are essential to its particular conclusion.

3. **M SAYS MORE.** It establishes a degeneracy under quantified occurrence for every input.
4. It does not establish that only a single input can satisfy the occurrence hypothesis. The distinction is between the stated quantifiers.

### N30i — NOT FIXED

1. **YES.**
2. —
3. **M SAYS LESS.**
4. The abstract weighted formula does not supply the physical readings on a space.

### N30j — NOT FIXED

1. **YES** as a report of differing source statuses.
2. —
3. **M SAYS LESS.**
4. The document also quotes a source which selects the whole closed system by premise. Thus an unqualified claim that no source fixes the scope would conflict with the supplied material. The item explicitly acknowledges the difference.

### N30k — NOT FIXED

1. **GAP in label agreement.** The quotation describes the abstract setting as defined and retired. It identifies the future correspondence with the author's model as unfinished.
2. —
3. **M SAYS LESS.**
4. N30a explicitly defines the abstract setting. Consequently that setting itself cannot be treated as mathematically undefined in this document.

### N30l — NOT STATED ON FILE

1. **YES.**
2. —
3. **M SAYS LESS.**
4. O2 supplies an electric winding formula. It supplies neither the required face-reading functions nor the signed baryon quantity. No other item supplies them.

### N30m — OBSERVED

1. **YES** as a report of the quoted single-channel bound, subject to the stated source and statistical qualifications.
2. —
3. **M SAYS LESS.** A bound in one channel does not establish preservation in every occurrence.
4. The universal preservation statement and the weighted-total representation are unsupported by this observation alone.

   **Numerical audit**

   | Printed | Independent check |
   |---|---|
   | \(379\) signal events, upper limit | \(379\), supplied bound |
   | \(90\%\) | \(90/100=9/10\) |
   | \(6.6\times10^{28}\ {\rm yr}\) | \((66/10)10^{28}=66\times10^{27}\ {\rm yr}\), using the printed digits |
   | \(0.264\) efficiency | \(264/1000=33/125\), using the printed digits |

   The source counts, exposure, likelihood and full reduction are missing. The numerical bound cannot be independently reconstructed from the supplied inputs. The efficiency and statistical construction are explicitly identified as imported.

### N30n — OBSERVED

1. **YES** as a named-only attribution.
2. —
3. **M SAYS LESS.**
4. No primary event record, signed reading construction or direct verification of universal preservation is supplied.

**DIFFERENCE — Mostly correct.** The v0.2 distinction between the registered coincidences and the inferred energy and momentum statements is important and correct.

Additional findings are that occurrence and roll are distinct relations, that the all-input argument uses unnormalized inputs, that N30k's abstract setting is defined, and that N30j reports a conflicting status. The reading at source in N30m is a statistical bound. It is not a direct registration of the specified conserved total.

---

# 8. The author's sentences

## S31

### N31a — DEFINITION

1. **YES**, as a reference to the five-item note.
2. —
3. **M SAYS LESS.**
4. The author's stated objectives beyond defining the items have no mathematical argument in N31a.

**DIFFERENCE — Correct within the requested scope.** The message supplies no formula. The document's attribution of subsequent wording to particular writers cannot be independently verified from this message.

## S32

### N32a — MODEL PREMISE

1. **YES.**
2. —
3. **AGREES** with constancy of the complete amount.
4. The premise constrains the net total. It does not separately track creation and destruction of equal amounts that cancel in the total.

For real \(a,b\),
\[
\neg(a>b)\land\neg(a<b)\iff a=b.
\]
Thus the printed equivalence between no larger or smaller total and equality at every pair of moments is exact.

**DIFFERENCE — Correct.** The quoted words have no explicit spatial, observer or clock-rate condition.

## S33

### N33a — MODEL PREMISE

1. **GAP.** The predicate identifying a closed system is absent. The sum is well formed once its finite entry collection and values are supplied.
2. —
3. **AGREES** with the time constancy of the stated total. The phrase identifying each kind with an entry can read more restrictively than N9a, which allows multiple entries of one kind.
4. The boundary and membership of the closed system are unspecified.

### N33b — NOT STATED ON FILE

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item mathematically characterizes closedness. A closed surface and a closed system are not identified by the supplied formulas.

### N33c — NOT FIXED

1. **YES** as a cross-reference to the differing statuses reported in N30j.
2. —
3. **M SAYS SOMETHING ELSE.** It concerns the scope of a face.
4. S33 alone supplies no model of faces.

**DIFFERENCE — Correct, incomplete.** The distinction between closed system and arrangement is valid. There is also a distinction between including every kind and identifying every kind with precisely one entry.

## S34

### N34a — MODEL PREMISE

1. **YES**, through N1b.
2. —
3. **AGREES** with taking conservation as given.
4. The author's broader claims about derivability and mechanisms are not mathematical consequences of the declaration.

### N34b — MATHEMATICS

1. **YES**, using the definitions and distinguishing input shares from outcome shares.
2. **TRUE BUT THE PROOF HAS A GAP.**

   The two implications in the body are established. N30g supplies failure of preservation under the roll conditions. N30e supplies preservation under the extra premises.

   The heading expressly claims independence from the dice premises. Mathematical independence additionally requires that preservation is compatible with those premises. The displayed proof cites a conditional implication from additional hypotheses without establishing that those joint hypotheses can hold.

   **Missing direction, independently checked**

   Fix one face, let it pass, and take \(b=e_1\). For any real reading \(q_1=r\), every roll \(c\) has
   \[
   |c_1|^2=1,\qquad
   \operatorname{wtotal}(q,c)=r=\operatorname{wtotal}(q,b).
   \]
   The roll premises hold and preservation holds. N30f already contains the relevant general result. For any finite number of faces, every whole normalized input gives the same general compatibility argument.

   For the opposite direction, N30g supplies the class with distinct readings on two occupied passing faces. The normalized two-face toy calculation gives \(1/2\ne1\).

   These two classes establish the claimed independence of preservation from the roll conditions. If independence is understood specifically for Cons5, the occurrence relation must also be accounted for. Choosing occurrences from the preserving example gives a compatible instance. Including the changing roll in the occurrence relation of the counterexample violates Cons5.

   The printed proof therefore proves nonimplication. It leaves the compatibility direction of its heading implicit.

3. **M SAYS LESS.** It is a logical result relative to the named roll premises.
4. Universal unprovability from all possible premises, and the absence of any mechanism producing gains or losses, are not established.

**DIFFERENCE — Correct about scope, incomplete about proof.** Nonimplication from the named assumptions is established. The stronger independence heading needs both directions.

## S35

### N35a — MATHEMATICS

1. **YES.**
2. **TRUE.** This is precisely N30e(ii), with the additional occurrence hypothesis at the specified input. Every reading in the conserved set has its weighted total preserved on each such roll.
3. **M SAYS LESS.**
4. Moving content, preserving individual pieces, never removing a particular entry, and preserving quantities outside the specified reading set do not follow.

### N35b — NOT STATED ON FILE

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item defines content as individual pieces or as the conserved totals alone.

**DIFFERENCE — Correct, incomplete.** The premise preserves totals. The possible replacement of entries with different entries having the same total is another distinction.

## S36

### N36a — MATHEMATICS

1. **YES.**
2. **TRUE.** N30e applies with exactly its stated hypotheses. Preservation on occurrences plus occurrence of each roll from \(b\) gives preservation on each roll from \(b\).
3. **M SAYS LESS.**
4. “Keeps everything” extends beyond the specified readings. The extra occurrence hypothesis is necessary for the quoted inference concerning all mathematical rolls.

**DIFFERENCE — Correct.** The identification of A4 as imported is supported by the supplied PR quotation.

## S37

### N37a — DEFINITION

1. **YES** as a normalization equation. The full probability interpretation additionally requires nonnegative odds.
2. —
3. **AGREES** with the normalization clause.
4. The normalization equation alone says nothing about the preserved physical quantity.

### N37b — MATHEMATICS

1. **YES**, for a nonimplication concerning the roll setting of N30g.
2. **TRUE.** N30g's normalized two-face example has input shares \(1/2,1/2\), whole outcomes, and a roll whose total changes from \(1/2\) to \(1\).

   This proves that the specified conditions do not imply preservation. It does not assert that every reading changes, or that every two-face input fails. Constant readings on normalized inputs provide preserving examples.

3. **M SAYS SOMETHING ELSE.** It tests the shares and roll conditions. The sentence concerns probabilities of where the quantity goes.
4. The identification of the two probability descriptions, and the identification of \(q\) with electric charge, are missing.

**DIFFERENCE — The v0.2 correction is correct.** The document now explicitly avoids treating unconnected input shares and the author's stated probabilities as identical.

## S38

### N38a — NOT STATED ON FILE

1. **YES** as a missing-connection report.
2. —
3. **M SAYS LESS.**
4. No supplied mathematics identifies every energy entry with an admitted particle after a decay. No supplied item establishes the possibility of more than two daughter particles.

**DIFFERENCE — Correct, incomplete.** It identifies the valid-particle condition. The statement about the number of possible decay products is also unsupported.

## S39

### N39a — DEFINITION

1. **YES**, under \(C\ne0\).
2. —
3. **AGREES** with assigning \(E_e/C^2\) to every supplied potential-energy entry.
4. It does not determine all physical sources or establish their numeric values.

For arbitrary finite \(\mathcal U\),
\[
\frac1{C^2}\sum_{k\in\mathcal U}E_{U_k}
=\sum_{k\in\mathcal U}\frac{E_{U_k}}{C^2}.
\]
The empty case gives zero.

**DIFFERENCE — Correct**, subject to the already identified missing completeness criterion.

## S40

### N40a — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **YES.**
2. —
3. **AGREES.**
4. No other item determines the encoding described by the author.

### N40b — MATHEMATICS

1. **YES**, with the same hypotheses as N12a.
2. **TRUE.** Each assignment contributes exactly one occurrence of \(E_e/C^2\), since
   \[
   \sum_{j\in t}[\pi(e)=j]=1.
   \]
   For empty entries and empty pieces the total is zero. For nonempty entries and empty pieces no assignment exists.
3. **M SAYS SOMETHING ELSE.** It establishes assignment independence of a total.
4. It supplies no mathematical description of the encoding of rest energy.

**DIFFERENCE — Incomplete.** The fact that the author's later material is omitted is correctly stated. The distinction between encoding and invariance under sharing should also be explicit.

## S41

### N41a — NOT STATED ON FILE

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item gives the dependence of the instrument's wave, ruler, scale, clock and grain on the arrangement at that moment. N20a is restricted to forces.

### N41b — NOT STATED ON FILE

1. **YES.**
2. —
3. **M SAYS LESS.**
4. No other item supplies the instrument's registration-time equation.

The quoted distance of one light second and delay of one second are supplied together as part of the setup. There is no propagation or response equation here from which to recompute the delay independently. Neither the magnitude nor the asserted nonzero instantaneous response is quantified.

**DIFFERENCE — Correct, incomplete.** The sentence's magnitude claim, including its nonzero condition, has no mathematical support in this document.

## S42

### N42a — MODEL PREMISE

1. **GAP.** It inherits the unspecified state and response maps from N20a.
2. —
3. **M SAYS LESS.** It imposes a same-moment dependence on specified forces.
4. It does not supply a derivation of immediate interactions or establish that every late response is excluded.

**DIFFERENCE — Correct.** The named external proofs are unavailable here. The present-state functional dependence alone does not force a nonzero response to each individual change.

## S43

### N43a — DEFINITION

1. **YES** as a reference to the five items.
2. —
3. **M SAYS LESS.**
4. The requested derivation of instantaneous propagation of a mass change is absent. N20a is a premise and N20c is a conditional two-step result.

**DIFFERENCE — Correct.**

## S44

### N44a — DEFINITION

1. **GAP.** The symbol appearing in the path expression has no determined mathematical type here. There is no definition of the path integral belonging to the author's expression.
2. —
3. **M SAYS LESS.** The collective reference to A3 is supplied.
4. The path expression, its relation to work, and the proposed starting point for a derivation carry no completed mathematical argument.

**DIFFERENCE — The v0.2 correction correctly withdraws the unsupported interpretation of the author's symbol.**

The added external quotation contains
\[
f(x)=\exp(-I),\qquad
I=\int\frac{g\cdot dr}{C^2f}=\int\frac{w\cdot dr}{C^2}.
\]
The equality of the two integrals is asserted in the quotation. No definition of \(w\) or derivation of the equality is supplied here. The scalar clock rate \(f\) and a quantity suitable for a dot product with \(dr\) cannot be identified by the shared letter alone.

Positivity, continuity and the far-distance limit alone also do not guarantee convergence of every displayed improper integral. The external derivation is named only.

## S45

### N45a — DEFINITION

1. **YES** as a location reference.
2. —
3. **M SAYS SOMETHING ELSE.** It catalogues where the current document uses \(f\).
4. The author's statements concerning what is unnecessary for deriving gravity, including the coefficient \(4\pi G\), are not tested by this catalogue.

**DIFFERENCE — Correct.** The coefficient is symbolic, and no numerical value or calculation involving \(G\) is supplied.

## S46

### N46a — OBSERVED

1. **YES** as an attributed timing observation. The underlying page readings are unavailable in the supplied message.
2. —
3. **M SAYS MORE** in giving a result from 1950. S46 specifies the experiments of 1925.
4. The timing observation alone does not establish an occurrence for every roll or measure both conserved totals in each event.

   | Printed | Independent arithmetic |
   |---|---|
   | 89 measured events | 89 as supplied |
   | \(\pm1.5\times10^{-8}\ {\rm s}\) | \(\pm15\times10^{-9}\ {\rm s}=\pm15\ {\rm ns}\) |
   | Full symmetric width, implicit | \(30\ {\rm ns}\) |
   | Source pages 24–28 | \(28-24+1=5\) pages |

   The event count and uncertainty cannot be reconstructed without the underlying measurements.

### N46b — OBSERVED

1. **YES** as a report of an angular excess. The displayed angular relation needs nonzero denominators and an explicit interpretation of the symbols in \(\alpha\).
2. —
3. **AGREES** with citing a 1925 observation. It adds an imported angular template and reported statistical interpretation.
4. The reported excess does not establish the mathematical roll model or universal preservation by itself.

   | Printed | Independent calculation |
   |---|---|
   | 18 of 38 | \(18/38=9/19\) |
   | Outside that category | \(38-18=20\) |
   | Within \(20^\circ\) | \(20\pi/180=\pi/9\) radians |
   | Excess \(7.9\pm0.7\) | \(79/10\pm7/10\), using the printed digits |
   | Corresponding central background, if excess is observed minus background | \(18-7.9=10.1\) |
   | Chance \(1/250\) | \(0.004=0.4\%\) |
   | Source pages 289–299 | \(299-289+1=11\) pages |

   The chance probability cannot be reconstructed from the count \(18/38\) alone. In particular, \(1/250\) cannot simply be treated as an individual-event background probability and multiplied by 38 to reproduce the stated excess.

### N46c — OBSERVED

1. **YES** as an approximate frequency reported by the experiment.
2. —
3. **AGREES** with citing a 1925 experiment.
4. The result concerns a frequency after background subtraction. It does not independently determine the per-occurrence conservation or occurrence premises.

   | Printed | Independent arithmetic on the quoted central descriptions |
   |---|---|
   | Expected approximately one per 10 | Nominal fraction \(1/10\) |
   | Observed approximately one per 11 | Nominal fraction \(1/11\) |
   | Difference | \(1/11-1/10=-1/110\) |
   | Observed-to-expected ratio | \((1/11)/(1/10)=10/11\) |
   | Source pages 440–441 | \(441-440+1=2\) pages |

   These exact fractions describe the arithmetic of the printed nominal numbers. The source explicitly gives approximate frequencies. They cannot be upgraded to exact measured frequencies.

**DIFFERENCE — Correct, incomplete.** The timing, angular and rate observations are correctly separated from the interpretation of energy preservation. N46a is from 1950, whereas two of the three sources are from 1925. The quoted angular relation and the statistical chance calculation have no independent derivations in the supplied material.

## S47

### N47a — OBSERVED

1. **YES** as the named-only reference to N30n.
2. —
3. **M SAYS LESS.** It identifies the proposed observational anchor.
4. The agreement to use an anchor is not an observation. No primary reading or geometric derivation is supplied.

**DIFFERENCE — Correct.**

## S48

### N48a — MATHEMATICS

1. **YES** for the specified filter conclusions. The corrected restriction to \(N\ge1\) where centres are used is essential.
2. **TRUE.** The two-body shift and equivalence results follow from N22b and N22c. The arbitrary-body shift and moment conclusions follow from N27b–N28c, including the valid nonimplication construction in N28b.

   The defective scalar-area identification in the extra polygon explanation of N28b is unnecessary for any filter or moment conclusion asserted in N48a.

   The corrected use of N25a is confined to the two-body hypotheses.

   **Balance calculation**
   \[
   \begin{aligned}
   \sum_a\mathcal E_a(p_{a+1}-p_a)=0
   &\iff\sum_a\mathcal E_ap_{a+1}
       -\sum_a\mathcal E_ap_a=0\\
   &\iff\sum_a\mathcal E_ap_{a+1}
       =\sum_a\mathcal E_ap_a.
   \end{aligned}
   \]
   Every printed step is correct.

   For equal amounts the balance holds by cyclic reindexing. For unequal amounts it is an additional hypothesis and need not hold automatically.

   The zero-body restriction is now correct. The one-body centre formula is valid. One-coordinate wedges vanish. Equal initial centres force \(S=0\).

3. **M SAYS LESS.** The filter results concern centres and the moment of shifts. They do not derive the time-dependent momenta \(p_i(T)\).
4. The requested derivation of momentum, its connection to the shifts, and the full check of both energy and momentum preservation for the physically generated histories are not supplied.

**DIFFERENCE — Correct, incomplete.** The missing offset-to-acceleration relation and the condition described in S24 are correctly identified. The additional distinction is between fixed amounts across options and preservation of the complete energy account of N4a. The former does not establish the latter.

---

# 9. Audit of the document's consolidated missing-item list

The sixteen entries of section 9 agree with the corresponding numbered findings, subject to the following distinctions.

| Section 9 item | Finding |
|---|---|
| 1 | Correct. No general arrangement object is supplied. |
| 2 | Correct. N9a indexes potential energies and does not determine their membership or values. |
| 3 | Correct. No other conversion for an unplaced entry is supplied. |
| 4 | The v0.2 distinction is correct. Item 2 alone leaves the domain open. Item 3 requires the full domain. |
| 5 | Correct. A real coordinate and the identification of its physical clock remain distinct. |
| 6 | Correct within the supplied material. The external search itself cannot be repeated here. |
| 7 | Correct. A radial limit is the only mathematical characterization printed. |
| 8 | Correct. N21g does not identify the physical forces or construct the momenta from the energies. |
| 9 | Correct as a statement about the source wording. The mathematical proof explicitly uses all real moments. |
| 10 | Correct. The electric winding formula does not determine the face readings. |
| 11 | Correct. A closed system has no mathematical membership criterion here. |
| 12 | Correct. No relation between the entries and admitted waves is supplied. |
| 13 | Correct. The same-moment force premise does not establish the complete instrument scenario. |
| 14 | Correct. Equality of totals does not identify the individual content. |
| 15 | Correct. Platform observers and the frame definition are not mathematically identified. |
| 16 | Correct. The complete enumeration of energy kinds is missing. |

The list of items marked NOT FIXED contains six names, namely N20d, N22d, N30i, N30j, N33c and N30k. Two names refer to the same disputed face-scope question. N30k's abstract roll setting is defined elsewhere in the document.

---

# 10. Audit of the concluding material

## 10.1 Observations and numerical statements

The separation of timing, directional excess, rate and inferred totals has improved in v0.2.

Further numerical checks follow.

| Printed | Independent calculation or status |
|---|---|
| \(4.4\times10^{-7}\) | \(44/100000000=11/25000000\), using the printed digits |
| 24 readings searched | 24 as reported. The readings themselves are unavailable. |
| 1196 census rows | 1196 as reported |
| 247 rows bearing the specified label | \(247/1196=19/92\) |
| Remaining rows | \(1196-247=949\) |
| Remaining fraction | \(949/1196=73/92\) |
| Check of partition | \(247+949=1196\), and \(19/92+73/92=1\) |
| 89 measured events | 89 as reported. Individual records are unavailable. |
| Two 1925 experiments and one 1950 experiment | \(2+1=3\) cited experimental reports in N46 |

The document correctly excludes results that already use conservation as an input from serving as independent registration of that same premise.

The phrase “one channel, per event” beside the charge observation overstates what N30m supplies. N30m reports a search result and a statistical upper bound. It supplies no measured list of the relevant totals in every individual event.

## 10.2 Model premises and hypotheses

The classification is substantially correct.

- N4a, N17c, N20a, N21b and N30c are taken as given.
- N21c is expressly marked IMPORT.
- N15a is a definition of conversion.
- The occurrence hypothesis is additional to Cons5.
- The filter and fixed-amount assumptions remain distinguishable from the derived algebra.

The heading's division between premises and definitions should be read with the N1b/N7a difference concerning A4 in mind.

The document does not derive the conservation axioms from the other objects. N21d and N21e establish an equivalence conditional on A4. N30e establishes a consequence of the preservation premise and the occurrence hypothesis. N21g proves a separate conditional mathematical identity.

## 10.3 Terminology and function references

The corrected distinction between the radial scalar and the linear-map-valued function is correct.

The following counting checks agree with the printed source occurrences.

| Location | Printed | My count |
|---|---:|---:|
| Specified repeated term in S17 | 4 | 4 |
| S31 | 3 | 3 |
| S34 | 2 | 2 |
| S35 | 1 | 1 |
| S36 | 2 | 2 |
| S42 | 1 | 1 |
| S43 | 2 | 2 |
| S44 | 1 | 1 |
| S48 | 1 | 1 |
| Total across the eight author sentences | Implicit | \(3+2+1+2+1+2+1+1=13\) |

The list of 12 numbered terminology locations has 12 entries. The six A3F sentence numbers listed for the word “count” or its inflections are S2, S6, S8, S9, S10 and S29. My count is six.

The reference to msg_1151 is located in the DIFFERENCE passage after N2a. The actual mathematical definition in N2a contains no such quotation.

Two substantive distinctions remain.

1. The inverse-set singleton condition identifies uniqueness from the acceleration relation alone. The complete pair of relations can specify a unique amount without a singleton inverse set.
2. A source classification declaring that no row carries a particular label does not establish the derivation or review history of all the hypotheses. The printed assumptions have their separately stated statuses.

## 10.4 Clock-rate classification

The v0.2 corrections concerning S14, S17 and missing or zero rates are mathematically sound when their individual clauses are distinguished.

| Clause | Finding |
|---|---|
| S3 | Explicit conversion needs \(f\). |
| S4, place clause | Requires \(f\) through N17c. |
| S4, time clause | The numerical sum can be computed from supplied values. Converting local inputs needs \(f\). |
| S12 | Conditional local conversion requires \(f\) at the reading point. |
| S14 | N14a itself does not use \(f\). N14b explicitly does. |
| S15 | Multiplication by \(f\) is defined at every point of \(D_f\), including zero rates. |
| S17, product clause | Requires \(f\) on the entire domain. |
| S17, acceleration clause | Does not contain \(f\). |
| S18 | Dividing by \(f\) requires a nonzero value. |
| S19–S26 | The force and centre calculations operate without an explicit rate once their numerical inputs are supplied. |
| S27–S28 | The filter identities operate on already supplied amounts. The stated provenance of those amounts may involve conversion. |
| S29–S30 | No explicit rate occurs in the weighted-sum mathematics. |
| S32–S33 | The author's quoted conservation statements have no explicit rate. |
| S44 | The mathematical identity of the symbol in the author's path expression is unsettled in this document. |

S13 and S16 are missing as numbered headings from the exhaustive classification. Their subjects inherit the dependencies of the mathematical items beneath them.

The treatment of units is also uneven. S2 and S12 are classified through the provenance of their inputs while S11 is classified by the arithmetic of its sum. S11, S22 and S27 all permit two distinct questions concerning the use of already supplied values and the determination of those values by conversion.

**Complete product check**

| \(\mathcal M\) | \(f\) | Permitted \(m\) from the product equality |
|---|---|---|
| Nonzero | Undefined | Equality has no value |
| Nonzero | \(0\) | No solution |
| Nonzero | Nonzero | Exactly \(\mathcal M/f\) |
| \(0\) | Undefined | Equality has no value |
| \(0\) | \(0\) | Every real \(m\) |
| \(0\) | Nonzero | Exactly \(0\) |

The additional acceleration relation can further restrict compatible solutions. No sign of \(f\) is required for this table.

---

# A. Hidden premises

The following list distinguishes genuine extra mathematical requirements from explicitly stated physical hypotheses and ordinary mathematical theorems.

| Items | Hidden or incompletely stated requirement | Effect |
|---|---|---|
| N4b | Entry-specific sign or admissibility restrictions, if the construction is interpreted as a physical realization | The unrestricted construction proves freedom under the sum constraint. |
| N10a–N10b | A correspondence between labels and distinct physical contributions | Unique label membership alone does not establish unique physical inclusion. |
| N12a–N12b | Consistent interpretation of “any C” under the two division conventions | Ordinary real expressions require the nonzero condition of O5. |
| N12b | Finite-valued signed measure | Supplied through N11b. Without this restriction arbitrary finite real totals cannot be assumed. |
| N12c | Membership in \(D_f\) and consistent conversion of multiple readings | Needed before one local conversion can be identified with an entry value. |
| N14b | Nonzero denominator conditions and the relationships between the time and frequency symbols | The invariant quotient is undefined in the zero-rate example. |
| N17f | Nonempty domain for selection of a common attained value | The empty-domain pairwise equality is vacuous. |
| N17g | Restricting the uniqueness question to the inverse set of the acceleration relation | The product equality can independently select one amount. |
| N20a | State space and precise contents of \(Z\) | Same-state dependence cannot be fully evaluated without these data. |
| N20c | The exactly paired step description, if used to infer general instantaneous change | Explicitly present in the mathematics. Its physical generalization is unsupported. |
| N21d–N21f | A4 | Explicit IMPORT, fully identified. The proof of time constancy depends on it. |
| N21g | Identification of directional derivatives with force components | Explicitly attributed as an additional IMPORT. The scalar identity does not make this identification. |
| N22a | Nonzero normalization and overlap denominators for its unrestricted definitions | Required even before the mean places can be calculated. |
| N22a–N22c | Nonnegative weights for the probability interpretation | The printed algebra itself remains valid under the stated real normalization hypotheses. |
| N22a–N22c | Distinct place labels representing distinct physical locations | Required to equate the diagonal filter with every physical overlap. |
| N22b–N23a | Product odds and the particular pass conditions | Explicit hypotheses. Their stated external provenance is UNTRACED. |
| N25a | Completeness of the reproduced external hypothesis list | The inspection is independently valid for the printed list only. |
| N27a–N28c | Fixed positive amounts across options | Explicit hypothesis. The premises do not establish that every physical option has these amounts. |
| N27e | Selection of the displaced removed means | Valid by the explicit construction checked above. No additional physical hypothesis is required. |
| N28b | A chosen identification of oriented planar wedge quantities with scalar area | Missing for the unrestricted ambient equality. |
| N28b | Weighted cyclic balance for unequal amounts | Explicit hypothesis, correctly recognized in N48a. |
| N28c | Proper affine exclusions cannot cover an open region after finitely many exclusions | An ordinary finite-dimensional mathematical theorem. Its applicability was verified above. |
| N30e, N35a, N36a | Occurrence at the particular input | Explicit additional hypothesis, independent of the abstract roll definition. |
| N30g | Face 2 passes in the toy example | Supplied by the preceding class when the example is read as an instance of it. |
| N34b | Compatibility of preservation with the roll premises | The missing direction of the printed independence proof. |
| N37b | Identification of the author's probability description with the input shares, if the result is applied to his statement | The v0.2 DIFFERENCE correctly acknowledges its absence. |
| N48a | A connection from centre shifts to physical momenta and energy accounting | Needed for the author's aim. The corrected mathematical summary itself does not claim that connection. |

The following proof tools require no added physical premise in their stated uses. They are finite-sum interchange, linearity, the mean value theorem, countable additivity, bilinearity and antisymmetry of the wedge, the elementary criterion for independent vectors, continuity in finite dimensions, and the finite-union property of proper affine subsets.

---

# B. Generality and approximations

## B1. General results and their exact limits

| Item | Generality finding |
|---|---|
| N4b | All stated finite cardinalities are covered. The first construction fixes an entry set and applies to unrestricted real values. |
| N9b | Every finite \(N\), including zero, is covered. |
| N10b | Every finite entry set is covered. A singled-out affected entry presupposes its existence. |
| N10c, N10d | Three-term identities. They illustrate distributivity and redistribution. They do not establish arbitrary physical completeness. |
| N11c | Zero bodies with no potential entries. Zero bodies alone do not force the displayed value under the abstract definitions. |
| N11d | Every real total is attainable in the unrestricted abstract family. |
| N12a | Every finite normalized sharing, including signed shares, is covered. |
| N12b | Finite or countable measurable disjoint partitions. No assertion about arbitrary uncountable summation follows. |
| N15b–N15c | Zero and negative rates are handled exactly, with a nonzero denominator in N15c. |
| N17d–N17g | Empty domains, zero amounts, zero rates and nonunique inverse sets are distinguished. |
| N18a | Every real amount under nonzero rates. |
| N20c | Exactly two equal and opposite step changes. The result is not a proof for arbitrary changes. |
| N21d–N21e | Every finite number of bodies, including zero and one. Their proofs extend to arbitrary finite coordinate dimension. |
| N21f | The full stated class of open nonintervals is covered. The toy case makes no contribution to the general proof. |
| N21g | Every finite number of bodies. This is a directional scalar identity. |
| N22b–N22c | Two bodies with product odds and a specific filter. The shift algebra is more general than the three-coordinate presentation. |
| N23a | The one-condition result is expressly confined to its hypotheses. |
| N27b | Every body count, with the zero-body universal statement vacuous. |
| N27c | Every \(N\ge1\), every finite dimension, every allowed share. |
| N27d | Two bodies. Separate equivalence of the moment condition requires \(d\ge2\). |
| N27e | Two bodies with distinct initial centres and an independently selectable removed configuration. The construction covers every positive amount pair and allowed share. |
| N28a | Every \(N\ge1,\ d\ge2\). The zero-body exclusion is correct. |
| N28b | Every \(N\ge3,\ d\ge2\) admits the nonimplication construction. Its scalar area statement has the additional geometric identification problem. |
| N28c | Every \(N\ge3,\ d\ge2\), positive amount list, nonconstant centre list and allowed share. Equal centres form an exact exception. |
| N30d–N30f | Zero, one and arbitrary finite face counts are covered. |
| N30g | Every input with two distinct passing occupied faces and distinct readings there. Proof independent of the normalized example. |
| N30h | The all-input degeneracy uses unnormalized inputs. The normalized-input restriction changes the result. |
| N34b | Relative logical independence only. The printed proof omits its compatibility direction. |
| N48a | The corrected restrictions on centres and the scope of N25a are valid. The result concerns the filter calculations. |

## B2. Exactness

There is no approximation in the finite-sum identities, product equalities, derivative argument, filter identities or wedge decompositions.

The inequalities
\[
C^2>0,\qquad 0<\rho<1,\qquad
k>0,\qquad W>0,\qquad \alpha\ne\tfrac12
\]
are exact under their stated hypotheses.

The two passages explicitly headed as toy calculations are correctly presented as illustrations. Both general statements have proofs independent of the examples.

The reported experimental quantities have different statuses.

- N30m gives statistical bounds and a numerical efficiency.
- N46a gives a measured timing window.
- N46b gives an angular window, counts, a reported excess and a chance probability.
- N46c gives approximate frequencies.
- Section 10.1 contains a named numerical agreement with an imported reduction.

No precision beyond the supplied digits is justified. I have carried reported decimals as exact fractions only when checking the arithmetic of their printed representations. I have not treated those representations as additional measurement precision.

Dates, message identifiers, source locations, theorem line numbers and bibliographic numbering are references. The supplied message contains no independent means of recomputing their historical assignments.

---

# C. Consistency

## C1. Actual conflicts and label problems

1. **N28b and O17.** O17 defines the ambient wedge with multiple independent components. N28b identifies the polygon sum directly with a scalar signed area in unrestricted dimension. The needed identification is absent. The principal nonzero-moment result remains valid.

2. **N34b and the proof requirement of its MATHEMATICS label.** Its heading claims independence. Its printed proof establishes one direction and an implication under extra assumptions. Compatibility with the original roll premises is not exhibited in that proof.

3. **N30k and N30a.** N30a defines the abstract roll setting. N30k's quotation also describes it as defined and retired. Its NOT FIXED label is inaccurate if applied to the abstract definition itself.

4. **N30j and N33c against the quoted REF status.** One supplied source leaves face scope unsettled. Another assigns a premise selecting the scope. The disagreement is acknowledged. The document cannot support a single unqualified status common to both sources.

5. **N14b and the zero-rate setting.** An unrestricted invariant quotient is undefined at a zero transformed frequency. N15b correctly permits a zero conversion. The quoted additional ratio statement lacks the necessary domain conditions.

6. **N12a–N12b and O5.** The external “any C” formulation and ordinary division have different behavior at zero. The real-arithmetic version requires the stated nonzero convention. The external convention gives zero in that case.

7. **N1b and N7a.** The named conjunctions differ in their explicit treatment of A4. They can coexist if one is understood as the conservation premises and the other as those premises together with the mechanical hypothesis. They are not identical lists.

8. **N44a and its appended DIFFERENCE.** N44a says the document gives no formula identified with the author's path expression. The additional passage quotes a related integral. No mathematical identification of all its symbols with the author's expression is supplied. The new quotation cannot by itself settle that identification.

9. **N30m and section 10.1.** The cited search result is a statistical bound. Describing it as direct per-event preservation goes beyond the supplied reading.

10. **The introductory division of clock-rate dependence and section 10.4.** The claim concerning items 1 and 4 is true for their arithmetic on already supplied values. The document itself contains conversion dependencies in N12c and in the provenance of the amounts beside item 4.

## C2. Apparent conflicts that the mathematics resolves

- **N11c and N17c.** An empty complete sum is compatible with the global product premise whenever at least one factor vanishes at each point.
- **N15b and N17d.** Conversion remains defined at zero rate. A nonzero complete amount excludes such a rate under N17c. These are consistent statements with different hypotheses.
- **N17e and N18a.** Division is confined to nonzero rates. The zero product case is separately covered.
- **N17g and N17c.** Multiple inverse solutions of the acceleration relation can coexist with a uniquely selected amount under the complete pair of relations.
- **N21d and N21f.** The former works on the entire real line. The latter exhibits failure of a general implication on open disconnected time sets.
- **N22c and N27e.** Equal removed places and separated removed places define different classes.
- **N27d and N28c.** The two-body overlap result and the arbitrary-body counterexamples have different hypotheses.
- **N28a and the one-coordinate exception.** Every one-coordinate wedge vanishes. The theorem correctly requires at least two coordinates for its converse.
- **N28c and equal initial centres.** The construction excludes precisely the all-equal case in which its desired nonzero \(S\) cannot occur.
- **N30e and N30g.** Preservation plus occurrence gives the former. The roll conditions alone admit the latter.
- **N30e and N30h.** Occurrence at a specified input and occurrence at every input have different quantifiers.
- **N30g and N37b.** The normalized counterexample is a valid member of the broader class.
- **N25a and N48a.** The corrected final item restricts the hypothesis inspection to the original two-body results and explicitly acknowledges the separate cyclic balance hypothesis.

## C3. Disposition of the five previously identified mathematical defects

| Earlier defect | v0.2 finding |
|---|---|
| N17g concluding uniqueness statement | Correct for recovery from the acceleration relation alone. The inverse-set calculation is exact. |
| N21f missing general proof | Corrected. The argument covers every open noninterval in its stated class. |
| N27c zero-body centres | Corrected. The theorem now requires \(N\ge1\). |
| N28a zero-body centres | Corrected. The theorem now requires \(N\ge1\) and distinguishes the empty moment sum. |
| N48a inherited domain and overextended hypothesis inspection | Corrected. Both restrictions are now present. |

The surviving false clause in N28b concerns the scalar identification in its polygon explanation. The filter construction and the nonimplication for every \(N\ge3\) stand. The proof gap in N34b concerns the stronger independence heading. The nonimplication established by N30g stands.

**116 items checked — 43 MATHEMATICS — 41 TRUE — 1 FALSE — 1 TRUE BUT THE PROOF HAS A GAP — 73 other labelled items.**

**Source-term marks written — 0.**