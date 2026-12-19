# Mathematical check of Conservation v0.3

I checked the supplied text alone, including the revised clauses, the examples, the opening decision of 9 December, and the summaries in sections 9 and 10.

**All 43 items labelled MATHEMATICS have valid mathematical conclusions and proofs under their stated settings and the conventions of section 0.** Several distinctions concerning the scope of those conclusions still matter. In particular, the independence established in N34b is relative to the specified roll conditions, and the coordinate count in N28b requires a distinction between independent linear coordinates and freely specifiable values of a single wedge.

I found no need to derive a conservation premise to complete any of the checks.

## 1. Scope, notation and preliminary checks

Each block below gives the four requested answers in order.

1. **Well formed** checks definitions, domains and exceptional cases.
2. **Truth** gives a verdict for MATHEMATICS. A dash means that the item's label calls for another kind of check.
3. **Agreement** compares the item with its sentence. The accompanying **Difference** finding checks the document's own account of the differences.
4. **Uncarried** identifies the part of the sentence that the item does not carry mathematically. Where several items divide the work, I identify the other item when applicable.

References to proofs outside the supplied text establish their reported location only. I checked the printed mathematics independently. I have not verified the contents of an unprinted theorem, source, message or experiment.

### Preliminary arithmetic

| Printed account | Independent computation | Finding |
|---|---:|---|
| Version 0.2, 43 mathematical items | \(41+1+1=43\) | Correct addition |
| Version 0.1, 43 mathematical items | \(38+4+1=43\) | Correct addition |
| 150 earlier findings by confirmation status | \(139+11=150\) | Correct addition |
| 150 earlier findings by disposition | \(27+84+39=150\) | Correct addition |
| 48 sentences | \(30+18=48\) | Correct |
| 116 items in scope | \(89+27=116\) | Correct |
| 43 MATHEMATICS items | \(32+5+6=43\) | Correct |

The earlier verdicts and the records of corrections are historical reports. Their arithmetic checks out. Their original evidence is outside the supplied text.

### The decision of 9 December 2026

- **Clause (1).** Correct as an account of S32 and S33. Neither quoted sentence introduces a place, an observer or a clock rate. N4a supplies the constant amount in time. N33a adds the closed-system scope and inclusion of each kind once. The conversion into A's units belongs to the document's mathematical representation.
- **Clause (2).** Correct. N15a defines a conversion. N17c separately asserts the equality of converted amounts everywhere. The quoted decision does not supply the particular formula for the conversion.
- **Clause (3).** The dates and file history are reported, with no new mathematical conclusion. Their independent verification is unavailable here.
- **Clause (4), revised in v0.3.** Correct with its stated qualification about units. The sum in item 1, the force and momentum expressions in item 4, and the weighted totals in item 5 can all be evaluated from given numerical inputs without evaluating \(f\). Establishing common units for those inputs is a separate question. The qualification about the amounts in the note beside item 4 is necessary and correctly included.

The opening passage claims no additional mathematical consequence beyond the items it names.

### Section 0 — setting and premises

| Object | Status in this check | Finding |
|---|---|---|
| O1 | Stated setting | \(\mathbb R\times\mathbb R^3\) is defined. The identification of \(T\) with the other time coordinate is absent. |
| O2 | Stated setting, partly external | The group dimensions give \(3+8+1=12\). The dimension of the quotient requires the dimension of \(H\). The generators are only named here. The expression \(n=3Q/e\) is defined for the stated \(e>0\). |
| O3 | Stated setting | \(N=0\) gives an empty index set. \(N=1\) gives one index. No further structure of an arrangement is supplied. |
| O4 | Definition | Finite real-valued entries are defined. The measure version is distinguished later. |
| O5 | Definition and numerical convention | Ordinary real reciprocals require \(C\ne0\). The separately stated Lean convention also assigns a value at zero. These conventions must remain distinguished. |
| O6 | Quoted premise | A connected collection of places is described. Its identification with the observers used in item 2 is absent. The multidimensional path notation is not developed here. |
| O7 | Indexing convention | A platform observer is represented by a moment and a place. Further observer structure is absent. |
| O8 | Partly defined | The radial limit is stated. A definition covering other arrangements is absent. |
| O9 | Definition and unresolved identification | \(T\in\mathbb R\) is mathematically sufficient for the printed calculations. Its identification across bodies is separately unresolved. |
| O10 | Definition | The distinction between an arbitrary \(D_f\) for item 2 and the entire event set for item 3 is sound. |
| O11 | Definition | A real-valued amount is specified. Its recovery from the acceleration is a separate inverse problem. |
| O12 | Definition and reported source distinction | The entry sum and the positive parameter are different mathematical objects until identified. No identification is printed. |
| O13 | Definition | The types of \(\Lambda\) and \(g\) agree. The radial scalar expression is a different type. Its value at \(r=0\) requires a division convention or a domain restriction. |
| O14 | Definition and reported gap | The momentum and force functions have appropriate types. The separately quoted weighted-velocity expression carries its own unresolved status. |
| O15 | Definition | The finite weighted sum exists for every real reading and every complex input. The physical readings are unspecified. |
| O16 | Stated setting | The finite roll description is defined later. No identification of every aspect of this description with the more general event is printed. |
| O17 | Definition and hypotheses | The wedge identity, normalization and positivity requirements suffice for the later results where invoked. A general filter still needs a nonzero surviving sum. |

For O17, the wedge test itself is exact. If \(u=0\), the wedge vanishes and the pair is dependent. Otherwise choose \(i\) with \(u_i\ne0\). Vanishing of every component gives
\[
u_iw_j-u_jw_i=0
\quad\Longrightarrow\quad
w_j=\frac{w_i}{u_i}u_j
\]
for every \(j\). The reverse implication follows by substitution. This includes one coordinate. In zero coordinates both vectors are zero.

The mathematical status of the substantive premises used below is as follows.

| Premise or hypothesis | Printed reference | What depends on it |
|---|---|---|
| Constant complete amount in time | N4a, N32a, N33a | N4b and the interpretation of S4 |
| Platform conversion | N15a | N15b–c and the reading of N17c |
| Universal converted amount | N17c | Its consequences N17d–f and N18a |
| Same-moment dependence | N20a | The interpretation of S20 and S42 |
| Zero sum of forces | N21b | N21d |
| Momentum derivative equals force, IMPORT | N21c | N21d–f |
| Normalized product odds and specified filter | N22a–b | N22b–c and N23a |
| Fixed positive amounts and binary filter | N27a | N27b–N28c |
| Conservation on occurring pairs | N30c | N30e, N35a and N36a |
| Occurrence of every roll at the input, UNTRACED | N30b, section 10.2 | N30e, N35a and N36a |

The unreviewed physical hypotheses in that table remain hypotheses where used. The algebraic identities proved from them need no additional physical premise.

---

# 2. Item-by-item findings

## S1–S7 — the row and the head of the note

### N1a — DEFINITION

1. **Well formed:** YES. The five items are identified by their sentence ranges.
2. **Truth:** — Definition.
3. **Agreement:** AGREES. **Difference:** Correct concerning the collective name and the four totals. The reported source column is unverified.
4. **Uncarried:** No mathematical assertion is made by the heading itself.

### N1b — MODEL PREMISE

1. **Well formed:** YES by the forward references. N21c is absent from this particular conjunction, although N7a includes it as a separate premise.
2. **Truth:** — Taken as given.
3. **Agreement:** M SAYS MORE. It specifies the conjunction represented by the heading. **Difference:** Correct about the four totals and the absence of angular momentum from the row. It misses the distinction between this conjunction and N7a's inclusion of A4.
4. **Uncarried:** The heading supplies no independent justification for the conjunction.

### N2a — DEFINITION

1. **Well formed:** YES, through O12 and N11a.
2. **Truth:** — Definition.
3. **Agreement:** AGREES. **Difference:** Correct about the substitution of the numerical amount for the prose term.
4. **Uncarried:** The completeness of the entries requires N9a and the unresolved identification in N9d.

### N3a — DEFINITION

1. **Well formed:** The conversion is defined only at points of \(D_f\). The identification of every frame with a platform observer is absent.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. It covers platform readings where \(f\) is given. **Difference:** Correct about the frame identification. It also needs the domain qualification of N15d and the limitation on readings in N12d.
4. **Uncarried:** Every frame, and the conversion of a complete amount whose entries need not all have local readings.

### N4a — MODEL PREMISE

1. **Well formed:** YES. Each moment has its own finite entry set and values, with a common nonzero \(C\).
2. **Truth:** — Taken as given.
3. **Agreement:** M SAYS LESS. It asserts equality in time. **Difference:** All four numbered distinctions are correct. The permission to use varying entry sets does not imply that such variations occur.
4. **Uncarried:** Equality at every place, covered separately by N4c and N17c.

### N4b — MATHEMATICS

1. **Well formed:** YES. The exceptional entry exists in case (i).
2. **Truth:** **TRUE.**

   Write \(B(T)=\sum_{e\ne e_0}E_e(T)\). Independently,
   \[
   \frac{C^2K-B(T)+B(T)}{C^2}=K.
   \]
   With one entry, division by the fixed nonzero \(C^2\) preserves and reflects equality. With no entries the value is \(0/C^2=0\).

   | Document | Recomputed |
   |---|---|
   | \(C^2K\) | \(C^2K\) |
   | \(\mathcal M(T)=K\) | \(K\) |
   | Empty total \(0\) | \(0\) |

   The stronger general statement is that even with varying entry sets, N4a is precisely the requirement that every sum equal the same \(C^2K\). An empty set at even one moment forces \(K=0\).
3. **Agreement:** M SAYS MORE. It describes the freedom remaining under the premise. **Difference:** Correct. The examples of redistribution express algebraic freedom under N4a alone. Other restrictions on particular entries can reduce that freedom.
4. **Uncarried:** Any actual mechanism of energy transfer and the spatial clause.

### N4c — DEFINITION

1. **Well formed:** YES through N17c.
2. **Truth:** — Definition.
3. **Agreement:** AGREES for the spatial clause. **Difference:** Correct. The complete sum has no place argument.
4. **Uncarried:** The spatial interpretation depends on the separate premise N17c.

### N5a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** AGREES. **Difference:** Correct for the momentum formula itself. The note beside item 4 has the qualification concerning common units recorded under S27.
4. **Uncarried:** The actual assertion and proof are under S21.

### N6a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS concerning the meaning of a signed baryon number. **Difference:** The terminology finding is correct. It misses that allowing negative real readings does not establish the appropriate discrete values or identify the reading.
4. **Uncarried:** The mathematical assignment of charge and signed baryon number to the faces.

### N7a — DEFINITION

1. **Well formed:** YES, by reference. Its conjunction includes A4.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS MORE. It identifies the premises represented by the heading. **Difference:** Correct concerning the messages and the time-only statements. It misses the additional A4 dependency relative to N1b.
4. **Uncarried:** The heading and cited message themselves contain no formula.

---

## S8–S12 — the complete amount

### N8a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** AGREES. No separate difference is printed.
4. **Uncarried:** The mathematical content is deferred to S9–S12.

### N9a — DEFINITION

1. **Well formed:** YES for the stated finite indexing scheme. The actual determination of \(\mathcal U\) is absent.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS MORE concerning distinct labels, finiteness and negative binding values. M SAYS LESS concerning completeness beyond the listed categories. **Difference:** Correct about the additional energy categories. It misses finiteness and distinctness as explicit mathematical choices.
4. **Uncarried:** The assertion that these labels exhaust every energy of an actual arrangement.

### N9b — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**

   The three disjoint label sets have cardinalities \(N,N,|\mathcal U|\). Hence
   \[
   |\mathcal E|=N+N+|\mathcal U|=2N+|\mathcal U|.
   \]

   | Case | Document | Recomputed |
   |---|---:|---:|
   | General | \(2N+|\mathcal U|\) | \(2N+|\mathcal U|\) |
   | \(N=0,\ \mathcal U=\varnothing\) | \(0\) | \(0\) |
   | \(N=1,\ \mathcal U=\varnothing\) | \(2\) | \(2\) |
   | \(N=0,\ |\mathcal U|=r\) | General formula | \(r\) |

   Equal numerical energy values do not merge distinct labels.
3. **Agreement:** M SAYS MORE. It computes the number of entries. **Difference:** Correct concerning the listed kinds. The cardinality requires the distinct-label convention.
4. **Uncarried:** The choice of \(\mathcal U\).

### N9c — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **Well formed:** YES. The missing dependence is identified.
2. **Truth:** — No other supplied item states the general entry-value function.
3. **Agreement:** M SAYS SOMETHING ELSE. It records the status of the entry values. **Difference:** Consistent with the printed distinction.
4. **Uncarried:** The values of the entries of an actual arrangement.

### N9d — NOT STATED ON FILE

1. **Well formed:** YES. The question is sufficiently specified.
2. **Truth:** — No other supplied item determines \(\mathcal U\) from an arrangement.
3. **Agreement:** M SAYS LESS. **Difference:** Correct. Naming groupings or kinds does not produce their indexing set.
4. **Uncarried:** The exhaustive identification of potential energies.

### N10a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. A set prevents a repeated member. It does not prevent two different labels from representing the same physical contribution. **Difference:** The printed account correctly limits the cited identities, but misses this distinction.
4. **Uncarried:** Assurance that distinct labels correspond to distinct contributions and that every contribution has a label.

### N10b — MATHEMATICS

1. **Well formed:** YES. In \(\mu_e-1\), the multiplicity is interpreted in the real numbers when multiplying the energy. This matters at \(\mu_e=0\).
2. **Truth:** **TRUE.**
   \[
   \begin{aligned}
   \frac{\sum_e\mu_eE_e}{C^2}-\mathcal M
   &=\frac{\sum_e\mu_eE_e-\sum_eE_e}{C^2}\\
   &=\frac{\sum_e(\mu_e-1)E_e}{C^2}.
   \end{aligned}
   \]

   | Change | Document | Recomputed |
   |---|---|---|
   | One entry twice | \(E_{e_1}/C^2\) | \((2-1)E_{e_1}/C^2=E_{e_1}/C^2\) |
   | One entry omitted | \(-E_{e_1}/C^2\) | \((0-1)E_{e_1}/C^2=-E_{e_1}/C^2\) |
   | Empty set | \(0\) | \(0-0=0\) |

   Both individual changes vanish exactly for \(E_{e_1}=0\). Multiple changes can cancel even when all affected entries are nonzero.
3. **Agreement:** M SAYS MORE. **Difference:** Correct about the limits of the cited identities. The possible cancellation of multiple changes is an additional distinction.
4. **Uncarried:** Identification of physical contributions with labels.

### N10c — MATHEMATICS

1. **Well formed:** YES for ordinary real arithmetic at \(c\ne0\) and separately for the stated Lean convention.
2. **Truth:** **TRUE.**
   \[
   \frac{2GE_1}{c^4}+\frac{2GE_2}{c^4}+
   \frac{2GU_{12}}{c^4}
   =\frac{2G(E_1+E_2+U_{12})}{c^4}.
   \]
   The document's coefficient \(2G/c^4\) and my coefficient \(2G/c^4\) agree. Under the separately specified convention, both sides at \(c=0\) equal \(0\).
3. **Agreement:** M SAYS LESS. It proves a three-term identity for arbitrary values. **Difference:** Correct in all substantive respects. The named Lean proof was not supplied in full.
4. **Uncarried:** General enumeration and inclusion exactly once.

### N10d — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**
   \[
   \frac{E_1+E_2+U}{c^2}
   +\sigma_1+\sigma_2-\sigma_1-\sigma_2
   =\frac{E_1+E_2+U}{c^2}.
   \]
   Document and independent calculation both give cancellation of the two added shares and the coefficient \(1/c^2\). Neither positivity of \(G\) nor positivity of \(\mathcal M\) is used.
3. **Agreement:** M SAYS LESS. **Difference:** Correct. This identity also permits negative shares and zero energies.
4. **Uncarried:** The general enumeration and the actual distribution of a potential energy.

### N11a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. It defines the sum for any finite family. The listed kinds and binding sign require N9a. **Difference:** Correct concerning finiteness, \(C\), place, moment and units.
4. **Uncarried:** Entry identification and the binding sign within this item alone.

### N11b — DEFINITION

1. **Well formed:** YES with the finite-valued signed measure and the division convention of O5.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS MORE. The measure version extends the finite sum. **Difference:** Correct. A continuum of entries alone does not determine a measure.
4. **Uncarried:** The choice of measure and the correspondence of its measurable subsets with the listed energy categories.

### N11c — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** Independent computation gives
   \[
   \sum_{e\in\varnothing}E_e=0,\qquad
   \mathcal M=0/C^2=0.
   \]
   The document gives \(0\). For \(N=0\) and no potential energies, N9b gives precisely the required empty family.
3. **Agreement:** M SAYS MORE. **Difference:** Correct. Zero bodies alone do not force the empty family under N9a.
4. **Uncarried:** Nothing additional concerning this special case.

### N11d — MATHEMATICS

1. **Well formed:** YES in the setting expressly named, N11a.
2. **Truth:** **TRUE.** Since \(C^2>0\),
   \[
   \operatorname{sign}\!\left(\frac{\sum E_e}{C^2}\right)
   =\operatorname{sign}\!\left(\sum E_e\right).
   \]
   The witness has value \(yC^2\), giving \(yC^2/C^2=y\), exactly as printed. This includes \(y=0\) and every negative \(y\).

   Even if two labels are required, values \(yC^2\) and \(0\) give the same total in the unrestricted numerical setting.
3. **Agreement:** M SAYS MORE. **Difference:** Correct about the absence of a positive-total premise. The one-entry witness is a family under N11a, with no assertion that it is a complete one-body arrangement of N9a.
4. **Uncarried:** Realizability of every real total by an actual arrangement.

### N12a — MATHEMATICS

1. **Well formed:** YES. The printed reciprocal uses O5. The cited theorem's unrestricted \(C\) includes its own zero-division convention.
2. **Truth:** **TRUE.**
   \[
   \begin{aligned}
   \sum_{j\in t}\mathcal M_j(\sigma)
   &=\frac1{C^2}\sum_{j\in t}\sum_{e\in\mathcal E}
      \sigma_{ej}E_e\\
   &=\frac1{C^2}\sum_{e\in\mathcal E}E_e
      \sum_{j\in t}\sigma_{ej}\\
   &=\frac1{C^2}\sum_{e\in\mathcal E}E_e=\mathcal M.
   \end{aligned}
   \]
   Repeating the calculation with \(\sigma'\) proves (ii). For (iii), exactly one indicator equals \(1\) for each assigned entry.

   | Cases | Document | Independent check |
   |---|---|---|
   | No entries | All sums \(0\) | All sums \(0\) |
   | No pieces, some entries | Hypothesis fails | Inner sum \(0\ne1\) |
   | Neither entries nor pieces | \(0=0\) | \(0=0\) |
   | \(C=0\), stated Lean convention | Any \(C\) | Both totals \(0\) |

   No positivity of the shares is required.
3. **Agreement:** M SAYS MORE concerning reassignment invariance and M SAYS LESS concerning physical location. **Difference:** The v0.2 qualification is correct. Fixed numerical values are held throughout every reassignment.
4. **Uncarried:** Absence of a physical location and determination of A's values.

### N12b — MATHEMATICS

1. **Well formed:** YES using N11b's finite-valued signed measure and O5's division conventions.
2. **Truth:** **TRUE.** Countable additivity gives
   \[
   \sum_i E(A_i)=E\!\left(\bigcup_i A_i\right)=E(\alpha).
   \]
   Multiplying the convergent sum by \(1/C^2\) gives the printed result. Finite partitions are included. An empty partition requires \(\alpha=\varnothing\), in which case the result is \(0=0\). The stated Lean convention gives the zero series at \(C=0\).
3. **Agreement:** M SAYS MORE. **Difference:** The document correctly distinguishes the continuum extension. The named library result is not printed, although the stated additivity property suffices.
4. **Uncarried:** The actual measure and any physical localization.

### N12c — DEFINITION

1. **Well formed:** The point \((T,x)\) must belong to \(D_f\), as required by N15a.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning conversion of an entry read at a place.
4. **Uncarried:** Conversion of entries without a single local reading and compatibility of multiple local readings of one entry.

### N12d — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No other supplied item determines the required conversion for an entry without a local reading.
3. **Agreement:** M SAYS LESS. **Difference:** Correct.
4. **Uncarried:** Selection of the conversion factor in that case.

### N12e — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **Well formed:** YES.
2. **Truth:** — No other supplied item states where the equivalent amount of a potential energy is situated.
3. **Agreement:** M SAYS SOMETHING ELSE. It records the stated absence of understanding. **Difference:** The distinction between assignment invariance and physical location is correct.
4. **Uncarried:** Physical placement or encoding.

---

## S13–S18 — readings and converted amounts

### N13a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Heading.
3. **Agreement:** AGREES. No separate difference is printed.
4. **Uncarried:** The identification of frames and platform observers remains separate.

### N14a — DEFINITION

1. **Well formed:** YES for a real reading indexed by a moment and place.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the missing definition of the observer's units and the interpretation of a frame.
4. **Uncarried:** The universality of the reading over frames and construction of the units.

### N14b — DEFINITION

1. **Well formed:** The quoted relations do not supply complete definitions of \(u,\omega_u,\omega_T,f_{\rm lab}\), their domains, or the denominator conditions for \(E/\omega\). The ratio is undefined in ordinary arithmetic when \(\omega=0\).
2. **Truth:** — Reported definition and premise.
3. **Agreement:** M SAYS MORE. **Difference:** Correct about the separate origin. It misses the conditions needed for the invariant ratio and the unresolved connection between the apparatus's \(u\) and the other time variables.
4. **Uncarried:** Identification of every frame's units with these apparatus units.

### N15a — DEFINITION

1. **Well formed:** YES, including \(f=0\).
2. **Truth:** — Definition.
3. **Agreement:** AGREES on \(D_f\). **Difference:** The radial restriction, missing external statement, separate moving-observer expression and zero-rate cases are correctly distinguished.
4. **Uncarried:** Existence of the conversion outside \(D_f\), and the construction of A in the general arrangement.

### N15b — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** Write \(s=f(T,x)\). Then
   \[
   s(E+E')=sE+sE',\qquad s(\lambda E)=\lambda(sE).
   \]
   Equality of outputs is \(s(E-E')=0\). For \(s\ne0\), equality implies \(E=E'\). For \(s=0\), both \(0\) and \(1\) map to \(0\). All outputs then equal \(0\).

   The stronger conclusion is that the map is bijective exactly when \(s\ne0\).
3. **Agreement:** M SAYS MORE. **Difference:** Correct, including the zero-rate case.
4. **Uncarried:** No mathematical claim about which rates actually occur.

### N15c — MATHEMATICS

1. **Well formed:** YES. Only the denominator rate must be nonzero.
2. **Truth:** **TRUE.**
   \[
   f_xE_x=f_yE_y
   \quad\Longrightarrow\quad
   E_x=\frac{f_y}{f_x}E_y.
   \]
   For \(f_y=0\), the independent result is \(E_x=0\), matching the document. For \(x=y\), the rate ratio equals \(1\), giving \(E_x=E_y\). The converse also holds under the printed assumptions.
3. **Agreement:** M SAYS MORE. **Difference:** Correct. Equality of the converted readings is an explicit hypothesis here.
4. **Uncarried:** A reason why two readings must have the same converted value.

### N15d — NOT STATED ON FILE

1. **Well formed:** YES. Its scope is item 2 alone.
2. **Truth:** — The revised qualification is correct. N17c fixes \(D_f\) for the combined premises. It does not determine the numerical rate at each unoccupied place.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the domain distinction.
4. **Uncarried:** The domain supplied by item 2 independently of item 3.

### N15e — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No supplied item imposes positivity on \(f\) throughout item 2. N17d gives nonvanishing under an additional condition. Positivity in the quoted path result is a separate hypothesis.
3. **Agreement:** AGREES concerning the absence of a sign restriction. **Difference:** Correct.
4. **Uncarried:** Any universal sign requirement.

### N16a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Heading.
3. **Agreement:** AGREES. No separate difference is printed.
4. **Uncarried:** The actual equality is supplied under S17.

### N17a — DEFINITION

1. **Well formed:** YES. The v0.2 condition \(D\subseteq D_f\) resolves the possible missing evaluation.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. It defines a condition on any domain. **Difference:** Correct concerning the distinction between constancy and a specified amount.
4. **Uncarried:** The claim that the condition holds everywhere and the acceleration relation.

### N17b — DEFINITION

1. **Well formed:** YES with the functions of O13 restricted to the indicated points.
2. **Truth:** — Definition.
3. **Agreement:** AGREES for the acceleration clause. **Difference:** Correct that this relation itself needs no \(f\).
4. **Uncarried:** The equality of converted totals and uniqueness of the amount recovered from acceleration.

### N17c — MODEL PREMISE

1. **Well formed:** YES. The full domain requirement applies at zero and nonzero \(\mathcal M\).
2. **Truth:** — Taken as given.
3. **Agreement:** AGREES with the printed universal formula and acceleration relation. **Difference:** Correct concerning the distinction between the two mathematical requirements. The positive source parameter and N11a's unrestricted sign remain separate.
4. **Uncarried:** Any assertion that \(\Lambda\) and \(g\) independently determine a unique amount. Also the identification of the dimensions or units of the entry sum divided by \(C^2\) with the amount described in S17 is not developed.

### N17d — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** At each point,
   \[
   fm=\mathcal M\ne0\quad\Longrightarrow\quad f\ne0,\quad m\ne0.
   \]
   For \(D=\varnothing\) the implication is vacuous. For the universal domain of N17c it applies everywhere.
3. **Agreement:** M SAYS MORE. **Difference:** Correct for every nonzero \(\mathcal M\), including negative values.
4. **Uncarried:** No positivity conclusion follows.

### N17e — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**
   \[
   fm=0\iff f=0\ \text{or}\ m=0.
   \]
   Both factors may vanish. Where \(f=0\), any real \(m\) satisfies the product equality. Where \(f\ne0\), precisely \(m=0\) does. The empty domain satisfies both conditions vacuously.
3. **Agreement:** M SAYS MORE. **Difference:** Correct, including the empty-entry example.
4. **Uncarried:** The acceleration relation may impose additional restrictions on \(m\).

### N17f — MATHEMATICS

1. **Well formed:** YES, reading constancy on the empty domain as pairwise equality.
2. **Truth:** **TRUE.** Under Cons,
   \[
   f(p)m(p)=\mathcal M=f(q)m(q).
   \]
   On a nonempty domain choose \(p_0\), and let the common value be \(f(p_0)m(p_0)\). This proves the converse for that value of \(\mathcal M\).

   On the empty domain every prescribed \(\mathcal M\) satisfies Cons. The image is empty and has no uniquely attained value.

   The distinction from a prescribed total is strict on any nonempty domain. For example, \(f=m=1\) everywhere gives constant product \(1\), which fails Cons for \(\mathcal M=0\).
3. **Agreement:** M SAYS MORE. **Difference:** Correct concerning the distinction between constancy and the specified total. Strict weakness does not distinguish the two conditions on an empty domain.
4. **Uncarried:** Identification of the common value with the particular entry sum requires the premise.

### N17g — MATHEMATICS

1. **Well formed:** YES. In (i), the same \(\mathcal M\) is understood to be fixed throughout.
2. **Truth:** **TRUE.**

   For (i), varying \(\Lambda\) or \(g\) leaves the predicate \(fm=\mathcal M\) unchanged.

   For (ii), put \(L(a)=\Lambda(p)(a)\).

   | Printed construction | Independent inverse image |
   |---|---|
   | \(L(a)=0,\ g(p)=0\) | \(\mathbb R\) |
   | \(L(a)=0,\ g(p)\ne0\) | \(\varnothing\) |
   | \(L(a)=a\ell,\ g(p)=b\ell,\ \ell\ne0\) | \(\{b\}\) |
   | \(L(a)=(a-a_0)^2\ell,\ g(p)=0\) | \(\{a_0\}\) |

   In the corrected example,
   \[
   L(a_0+1)=1^2\ell=\ell,\qquad
   L(a_0-1)=(-1)^2\ell=\ell.
   \]
   Both the document and the independent calculation give the same two outputs, despite distinct arguments.

   Every inverse image has at most one member exactly when the function is injective. A particular inverse image can be a singleton without global injectivity.
3. **Agreement:** M SAYS MORE. **Difference:** The v0.2 correction is correct for recovery of the amount from \(\Lambda\) and \(g\) alone. There are exactly four occurrences of the particular source term identified in S17. One additional distinction is needed. Under the full product premise with \(f\ne0\), the amount is already uniquely specified by \(\mathcal M/f\), even when the acceleration relation alone has many solutions.
4. **Uncarried:** Any physical identification that makes inversion of the acceleration relation the sole means of specifying \(m\).

### N18a — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** Pointwise,
   \[
   f(p)m(p)=\mathcal M
   \iff m(p)=\frac{\mathcal M}{f(p)}
   \]
   because \(f(p)\ne0\). This includes \(\mathcal M=0\). Both universal conditions are vacuous for \(D=\varnothing\). No sign of \(\mathcal M\) or reference to \(\Lambda\) is needed.
3. **Agreement:** AGREES. **Difference:** Correct concerning the unused positive parameter and acceleration relation. The claim about the other uses of that relation in the external source is unverified.
4. **Uncarried:** Nothing in the stated nonzero-rate rearrangement.

---

## S19–S26 — force, momentum and the two-body filter

### N19a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition. The empty vector sum is \(0\), as printed.
3. **Agreement:** AGREES as the mathematical form of the heading. **Difference:** Correct.
4. **Uncarried:** The equality of the totals requires N21d or a separate premise.

### N20a — MODEL PREMISE

1. **Well formed:** The dependency is intelligible. The state space of \(Z\), its contents and the domains of the \(\Phi_i\) are unspecified.
2. **Truth:** — Taken as given.
3. **Agreement:** M SAYS SOMETHING ELSE in part. Same-moment functional dependence is a precise restriction. It does not by itself guarantee a nonzero immediate response to every change. **Difference:** Correct about the separate premise and unread proofs. It misses this response distinction.
4. **Uncarried:** The occurrence, size and immediacy of an actual change in every affected quantity.

### N20b — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No other item supplies the general \(\Phi_i\) and \(Z\). N21g gives a different conditional mathematical construction.
3. **Agreement:** M SAYS LESS. **Difference:** Correct.
4. **Uncarried:** The actual dependence on the arrangement.

### N20c — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**

   | Case | Document | Recomputed |
   |---|---|---|
   | \(T_1=T_2\) | \(Y_0\) | \(Y_0+(1-1)d=Y_0\) after the change |
   | \(T_1<T_2\), at \(T_1\) | \(Y_0+d\) | \(Y_0+(1-0)d\) |
   | \(T_2<T_1\), at \(T_2\) | \(Y_0-d\) | \(Y_0+(0-1)d\) |
   | \(d=0\) | Always \(Y_0\) | Always \(Y_0\) |

   The proof covers every real ordering of the two moments and every nonzero displacement in a real vector space.
3. **Agreement:** M SAYS LESS. It establishes simultaneity for a specified pair of equal and opposite step changes. **Difference:** The document correctly identifies the wider unresolved issue. It should also distinguish this two-change construction from the general assertion concerning all arrangement changes.
4. **Uncarried:** The general representation of changes by this particular pair of steps.

### N20d — NOT FIXED

1. **Well formed:** YES.
2. **Truth:** — No other supplied item fixes the identification of \(T\) across separated bodies. The quoted statements in O9 do not supply the mathematical identification.
3. **Agreement:** M SAYS LESS. **Difference:** Correct.
4. **Uncarried:** The precise common-time interpretation.

### N21a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the remaining force specification.
4. **Uncarried:** The force dependence, zero sum and momentum consequence.

### N21b — MODEL PREMISE

1. **Well formed:** YES. For \(N=0\) the equality is \(0=0\). For \(N=1\) it requires \(F_1(T)=0\).
2. **Truth:** — Taken as given.
3. **Agreement:** AGREES for the force-sum clause. **Difference:** Correct.
4. **Uncarried:** The same-moment dependence and derivative relation are separate premises.

### N21c — MODEL PREMISE

1. **Well formed:** YES on the stated real time domain.
2. **Truth:** — Taken as given, with the printed IMPORT status.
3. **Agreement:** AGREES for the derivative clause. **Difference:** Correct. The separate expression involving mass and acceleration in the source quotation is not established by the displayed derivative relation alone.
4. **Uncarried:** Identification of momentum with any particular function of the arrangement.

### N21d — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**
   \[
   P'(T)=\sum_{i=1}^Np_i'(T)=\sum_{i=1}^NF_i(T)=0.
   \]
   For distinct \(T_1,T_2\), the mean value theorem on the intervening closed interval applies to each coordinate. For equal moments the assertion is immediate.

   | Case | Document | Recomputed |
   |---|---|---|
   | \(N=0\) | \(P=0\) | \(P=0\) |
   | \(N=1\) | \(F_1=0,\ p_1\) constant | Same |
   | Arbitrary finite \(N\) | \(P(T_1)=P(T_2)\) | Same |

   The calculation also works in every finite coordinate dimension.
3. **Agreement:** AGREES for the implication in S21. **Difference:** Correct concerning the time domain and the derivative premise. The additional same-moment dependence N20a is unnecessary for this implication.
4. **Uncarried:** Any derivation of the force premises themselves.

### N21e — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**
   \[
   P\text{ constant}\Longrightarrow
   0=P'=\sum_i p_i'=\sum_iF_i.
   \]
   This includes zero bodies and one body. Unlike N21d, this direction needs no mean value theorem.
3. **Agreement:** M SAYS MORE. It supplies the converse. **Difference:** The printed distinctions are correct.
4. **Uncarried:** Same-moment dependence still does not follow from the equivalence.

### N21f — MATHEMATICS

1. **Well formed:** YES. The definitions of interval, openness and isolated point are sufficient for the three assertions.
2. **Truth:** **TRUE.**

   **General class in (i).** Every noninterval subset contains \(a<b\) with a missing \(c\) strictly between them. An open such set gives every member a neighborhood contained entirely on one side of \(c\). Consequently the constructed \(p_1\) is locally constant at every member. All derivatives and all forces vanish, independently of the number of components. The two values at \(a,b\) differ.

   **Case (ii).** The sum over zero bodies is always the zero vector.

   **Case (iii).** At an isolated point there are no distinct nearby points in the domain from which to determine a difference quotient limit. No unique derivative is selected by those values.

   **Toy calculation.**

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Domain | \((0,1)\cup(2,3)\) | Two disjoint open intervals |
   | \(N\) | \(1\) | \(1\) |
   | Total force | \(0\) | \(0\) throughout |
   | \(P(1/2)\) | First branch \(0\) | \(0\) |
   | \(P(5/2)\) | Second branch \(w\) | \(w\ne0\) |
   | Derivative on either branch | \(0\) | \(0\) |

   The general proof is independent of this example. The empty set and singleton are intervals under the printed definition. Equality of total momentum is vacuous or automatic on those sets.

   A stronger result holds wherever derivatives are interpreted through local differentiable extensions. The same missing-point construction works on every noninterval subset, including nonopen subsets, because the two constant branches extend locally.
3. **Agreement:** M SAYS MORE. **Difference:** The v0.2 general proof is valid. Its final sentence is justified for the universal implication on open time domains. The printed proof has not selected a derivative convention for every nonopen domain.
4. **Uncarried:** Identification of the actual moments of the model with a particular time domain.

### N21g — MATHEMATICS

1. **Well formed:** YES. The displayed result is scalar-valued for each direction \(u\).
2. **Truth:** **TRUE.** Let \(U=(u,\ldots,u)\). Differentiating the constant function of \(t\) gives
   \[
   0=B'(U)=B'\!\left(\sum_i U_i\right)=\sum_iB'(U_i).
   \]
   Hence
   \[
   \sum_i-c^2B'(U_i)=0.
   \]
   For zero bodies \(U\) is the unique empty tuple and the sum is \(0\). For \(c=0\) the conclusion also holds.
3. **Agreement:** M SAYS SOMETHING ELSE in part. It gives an identity of directional derivatives. **Difference:** Correct about the separate source premise. It misses the distinction between this scalar identity for every direction and S21's vector force equation.
4. **Uncarried:** The identification of each directional expression with the corresponding force component and its general same-moment dependence.

### N22a — DEFINITIONS

1. **Well formed:** The overlap mean requires \(\rho\ne0\). O17 supplies \(0<\rho<1\). The general \(P_1\) also requires \(\sum P_0g\ne0\), which an arbitrary pass share in this item alone does not ensure. The hypotheses of N22b ensure it. Nonnegativity of the individual odds is not printed.
2. **Truth:** — Definitions.
3. **Agreement:** M SAYS MORE concerning the chosen mathematical representation, and M SAYS LESS concerning the physical identification of the overlap process. **Difference:** Correct about the two-body setting. It misses the normalization-domain issue in N22a considered alone.
4. **Uncarried:** The identification of the filter with the actual physical event.

### N22b — MATHEMATICS

1. **Well formed:** YES. The additional filter hypotheses and overlap bound resolve both denominators.
2. **Truth:** **TRUE.**

   Let \(Z=\sum P_0g\). Independently,
   \[
   Z=\left(\sum_i p_A(i)\right)\left(\sum_j p_B(j)\right)
   -\sum_i p_A(i)p_B(i)=1-\rho.
   \]
   For the first body,
   \[
   \begin{aligned}
   \sum_{i,j}p_A(i)p_B(j)g(i,j)x_i
   &=\sum_i p_A(i)x_i\sum_jp_B(j)
     -\sum_i p_A(i)p_B(i)x_i\\
   &=\bar x_A-\rho x_{\rm ov}.
   \end{aligned}
   \]
   Therefore
   \[
   \bar x_A^1-\bar x_A
   =\frac{\bar x_A-\rho x_{\rm ov}-(1-\rho)\bar x_A}{1-\rho}
   =-k(x_{\rm ov}-\bar x_A).
   \]
   Exchanging the body indices gives the same expression for B.

   | Document | Recomputed |
   |---|---|
   | \(Z=1-\rho\) | \(1-\rho\) |
   | A numerator \(\bar x_A-\rho x_{\rm ov}\) | Same |
   | B numerator \(\bar x_B-\rho x_{\rm ov}\) | Same |
   | Shift coefficient \(-\rho/(1-\rho)\) | \(-\rho/(1-\rho)\) |

   **Independent numerical check.** Take places \(0,e_1\), odds \(p_A=(3/4,1/4)\), \(p_B=(1/2,1/2)\). Then
   \[
   \rho=\frac12,\quad k=1,\quad
   x_{\rm ov}=\frac14e_1,\quad
   \bar x_A=\frac14e_1,\quad\bar x_B=\frac12e_1.
   \]
   The surviving joint shares are \(3/4,1/4\). The new means are \(\frac14e_1,\frac34e_1\), giving shifts \(0,\frac14e_1\) by both calculations.

   An empty place set fails normalization. A singleton normalized place set gives \(\rho=1\), excluded by the hypotheses.
3. **Agreement:** M SAYS MORE. It calculates the shifts needed for S22. **Difference:** Correct concerning the restricted filter and product odds.
4. **Uncarried:** The conclusions about both conserved quantities require N22c.

### N22c — MATHEMATICS

1. **Well formed:** YES. The positive amounts give a nonzero denominator, and three coordinates permit a nonparallel direction.
2. **Truth:** **TRUE.**

   Put \(W=E_A+E_B\). The weighted shift is
   \[
   \begin{aligned}
   E_A\Delta_A+E_B\Delta_B
   &=-k(Wx_{\rm ov}-E_A\bar x_A-E_B\bar x_B)\\
   &=-kW(x_{\rm ov}-X_0).
   \end{aligned}
   \]
   Hence \(X_1-X_0=-k(x_{\rm ov}-X_0)\).

   For each body, put \(v=\bar x_a-O\) and \(z=x_{\rm ov}-O\). Then
   \[
   v\times[-k(z-v)]=-k(v\times z-v\times v)=-kv\times z.
   \]
   Summing gives
   \[
   M(O)=-kW(X_0-O)\times(x_{\rm ov}-O).
   \]
   With \(O=X_0-e\),
   \[
   e\times(x_{\rm ov}-X_0+e)
   =e\times(x_{\rm ov}-X_0),
   \]
   which is nonzero for the stated choice when the two places differ.

   | Document | Recomputed |
   |---|---|
   | Weighted shift \(-kW(x_{\rm ov}-X_0)\) | Same |
   | Centre shift \(-k(x_{\rm ov}-X_0)\) | Same |
   | Moment coefficient \(-kW\) | \(-kW\) |
   | Self-product | \(0\) |

   For the numerical check of N22b with \(E_A=E_B=1\),
   \[
   X_0=\frac38e_1,\quad X_1=\frac12e_1,\quad
   X_1-X_0=\frac18e_1.
   \]
   At \(O=e_2\), direct computation gives \(M(O)=\frac14e_3\). The printed formula gives the same value. For equal means at the overlap location all shifts and moments vanish.
3. **Agreement:** AGREES for the specified class. **Difference:** Correct about the two-body interpretation, restrictions and missing motion. The theorem establishes equivalence of each individual condition with the overlap condition.
4. **Uncarried:** Identification with dynamical momentum and the physical origin of the equality \(x_{\rm ov}=X_0\).

### N22d — NOT FIXED

1. **Well formed:** YES.
2. **Truth:** — No other supplied item determines the step from an offset to an acceleration.
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** Correct concerning the absence of motion in the filter calculation.
4. **Uncarried:** The relation between a shift and an acceleration.

### N23a — MATHEMATICS

1. **Well formed:** YES through N22c.
2. **Truth:** **TRUE.** N22c proves both
   \[
   (a)\iff(c),\qquad(b)\iff(c),
   \]
   and therefore \((a)\iff(b)\). The proof has the required two directions.
3. **Agreement:** M SAYS LESS than an unrestricted reading of S23. **Difference:** The v0.2 qualifications are correct for \(d\ge2\), including the existence of exceptions for separated removed options and for \(N\ge3\). The two-body claim for general joint odds needs the dimensional qualification of N27d when asserting equivalence of the moment condition alone.
4. **Uncarried:** Spin, a general dynamical momentum result, and the unrestricted equivalence outside the named class.

### N24a — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **Well formed:** YES.
2. **Truth:** — No other supplied item states what produces the equality for the physical odds.
3. **Agreement:** AGREES. **Difference:** Correct.
4. **Uncarried:** The origin of the condition.

### N25a — MATHEMATICS

1. **Well formed:** YES for the listed hypotheses. The external declaration and ledger entry are only named.
2. **Truth:** **TRUE** for the ten printed hypotheses.

   Their number is
   \[
   2+1+2+1+2+2=10,
   \]
   comprising the two normalizations, product assumption, two filter clauses, filtered distribution, two overlap bounds and two positive amounts.

   None expressly assumes preservation of a before-and-after total or the derivative relation N21c. Normalization does imply a unit sum of the filtered odds wherever its denominator is nonzero. That is a consequence of the definition.
3. **Agreement:** M SAYS SOMETHING ELSE. It checks the hypotheses of a particular theorem. **Difference:** The v0.2 restriction to N22b–c is correct. Inspection of the exact external declaration is unavailable.
4. **Uncarried:** The stated aim of deriving momentum from the two named objects.

### N26a — DEFINITION

1. **Well formed:** YES as a location reference.
2. **Truth:** — No text of the whole cited result is supplied.
3. **Agreement:** M SAYS LESS. The location is given. The complete statement and hypotheses at that location cannot be checked here.
4. **Uncarried:** Confirmation that the cited central result contains precisely the claimed theorem and hypotheses.

---

## S27–S28 — the general filter and wedge calculations

### N27a — DEFINITIONS

1. **Well formed:** YES with the v0.2 restriction \(N\ge1\) on the centres and expressions requiring them. The empty sum defining \(M(O)\) at \(N=0\) has its natural value \(0\). Normalization excludes empty \(\Omega\). The overlap bounds require at least a removed and a surviving contribution. Nonnegativity of every \(P_0(o)\) is unspecified.
2. **Truth:** — Definitions and a fixed-amount hypothesis.
3. **Agreement:** M SAYS MORE. It defines the general \(N\)-body setting. **Difference:** Correct concerning the binary filter and amount hypothesis. It misses the absence of an explicit nonnegativity assumption if the weights are to be probabilities.
4. **Uncarried:** The identification of the odds with physical collisions or the origin of the amounts.

### N27b — MATHEMATICS

1. **Well formed:** YES. No centre or total amount is needed.
2. **Truth:** **TRUE.**
   \[
   \sum_oP_0(o)g(o)=1-\rho,
   \]
   \[
   \sum_oP_0(o)g(o)x_a(o)=\bar x_a-\rho m_a,
   \]
   \[
   \begin{aligned}
   \Delta_a
   &=\frac{\bar x_a-\rho m_a}{1-\rho}-\bar x_a\\
   &=\frac{\rho\bar x_a-\rho m_a}{1-\rho}\\
   &=-k(m_a-\bar x_a).
   \end{aligned}
   \]
   Every coefficient agrees with the document. For \(N=0\) the assertion over all bodies is vacuous. For one body it applies directly.
3. **Agreement:** M SAYS MORE. **Difference:** Correct that product odds are unnecessary.
4. **Uncarried:** The centre and moment conclusions require the subsequent items.

### N27c — MATHEMATICS

1. **Well formed:** YES. The corrected domain \(N\ge1\) is necessary for these centre formulas.
2. **Truth:** **TRUE.**

   Set
   \[
   W=\sum_a\mathcal E_a,\quad
   r_a=\bar x_a-X_0,\quad s_a=m_a-X_0,\quad h=X_0-O.
   \]
   Then \(W>0\),
   \[
   \sum_a\mathcal E_ar_a=0,\qquad
   \sum_a\mathcal E_as_a=W(X_R-X_0).
   \]

   **Centre calculation**
   \[
   \begin{aligned}
   W(X_1-X_0)
   &=\sum_a\mathcal E_a\Delta_a\\
   &=-k\sum_a\mathcal E_a(m_a-\bar x_a)\\
   &=-kW(X_R-X_0).
   \end{aligned}
   \]
   Division gives the printed result.

   **Wedge calculation**
   \[
   \begin{aligned}
   (\bar x_a-O)\wedge\Delta_a
   &=-k(\bar x_a-O)\wedge(m_a-\bar x_a)\\
   &=-k(\bar x_a-O)\wedge
       [(m_a-O)-(\bar x_a-O)]\\
   &=-k(\bar x_a-O)\wedge(m_a-O)\\
   &=-k(r_a+h)\wedge(s_a+h)\\
   &=-k[r_a\wedge s_a+r_a\wedge h
        +h\wedge s_a+h\wedge h].
   \end{aligned}
   \]

   | Term after weighting and summing | Document | Recomputed |
   |---|---|---|
   | First | \(S\) | \(S\) |
   | Second | \(0\) | \(0\wedge h=0\) |
   | Third | \(W(X_0-O)\wedge(X_R-X_0)\) | Same |
   | Fourth | \(0\) | \(W(h\wedge h)=0\) |

   Thus
   \[
   M(O)=-k[S+W(X_0-O)\wedge(X_R-X_0)].
   \]

   For \(N=1\), \(r_1=0\), so \(S=0\). For \(d=1\), all wedge terms vanish. For zero bodies the centres have no value, as the correction states.
3. **Agreement:** M SAYS MORE. **Difference:** Correct concerning the domain and joint odds.
4. **Uncarried:** Physical selection of the removed set and the center-preserving condition.

### N27d — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.**

   From
   \[
   \mathcal E_A r_A+\mathcal E_B r_B=0
   \]
   obtain
   \[
   \begin{aligned}
   S
   &=\mathcal E_A r_A\wedge m_A+
      \mathcal E_B r_B\wedge m_B
      -(\mathcal E_A r_A+\mathcal E_B r_B)\wedge X_0\\
   &=\mathcal E_A r_A\wedge m_A-
      \mathcal E_A r_A\wedge m_B\\
   &=\mathcal E_A r_A\wedge(m_A-m_B).
   \end{aligned}
   \]
   Equality of the places on every removed option implies equality of their weighted means, hence \(S=0\). This gives exactly the moment expression printed in N27d.

   For \(d\ge2\), if \(X_R-X_0\ne0\), some \(X_0-O\) is independent of that difference. The moment then fails to vanish for that origin. In one dimension it always vanishes. In zero dimensions the places all coincide.
3. **Agreement:** AGREES for the collision class in at least two coordinates. **Difference:** Correct that the entire overlap set need not be removed. Only equality of the two places on the removed set is used. In fact, the weaker equality \(m_A=m_B\) is sufficient.
4. **Uncarried:** Physical identification of all collisions with this mathematical class.

### N27e — MATHEMATICS

1. **Well formed:** YES. The phrase concerning arbitrary amounts inherits positive amounts from N27a.
2. **Truth:** **TRUE.**

   Put \(W=\mathcal E_A+\mathcal E_B\) and \(r=\bar x_A-\bar x_B\ne0\). Choose \(v\) independent of \(r\), and explicitly take
   \[
   m_A=X_0+\frac{\mathcal E_B}{W}v,\qquad
   m_B=X_0-\frac{\mathcal E_A}{W}v.
   \]
   Then \(m_A-m_B=v\) and their weighted centre is \(X_0\). The kept places
   \[
   y_a=\frac{\bar x_a-\rho m_a}{1-\rho}
   \]
   satisfy \(\rho m_a+(1-\rho)y_a=\bar x_a\), while
   \[
   y_A-y_B=\frac{r-\rho v}{1-\rho}\ne0.
   \]
   Therefore
   \[
   S=\frac{\mathcal E_A\mathcal E_B}{W}r\wedge v\ne0,
   \qquad M(X_0)=-kS\ne0.
   \]
   All factors and signs agree with the document.

   **Instance.** In two coordinates choose unit amounts, \(\rho=1/2\), means \(e_1,-e_1\) and removed places \(e_2,-e_2\). The kept places are \(2e_1-e_2,-2e_1+e_2\). The result is
   \[
   X_R=X_0=0,\qquad S=2e_1\wedge e_2,\qquad M(X_0)=-2e_1\wedge e_2.
   \]
3. **Agreement:** M SAYS MORE. It establishes the limitation outside the collision class. **Difference:** Correct concerning the one-moment setting. This construction uses a filter that removes an option with separated bodies.
4. **Uncarried:** Extension of such an option to a whole physical history.

### N28a — MATHEMATICS

1. **Well formed:** YES. The corrected restrictions \(N\ge1,\ d\ge2\) are appropriate.
2. **Truth:** **TRUE.** Setting \(O=X_0\) gives
   \[
   M(X_0)=-kS.
   \]
   As \(k\ne0\), universal vanishing requires \(S=0\). The remaining term vanishes for every origin exactly when \(X_R-X_0=0\), since \(W>0\) and a nonzero vector has an independent vector in dimension at least two.

   Conversely both equalities eliminate every term. For \(N=1\), \(S=0\) automatically. For \(N=0\) the moment is the empty sum \(0\), and the two centres are undefined. For \(d=1\) all wedge expressions are zero. All printed exceptional cases are correct.
3. **Agreement:** AGREES on the defined domain. **Difference:** Correct concerning conditional status. It should explicitly record that S28's unrestricted \(N\) requires the positive-body qualification for its centre expressions.
4. **Uncarried:** The zero-body centre statement has no mathematical value.

### N28b — MATHEMATICS

1. **Well formed:** YES. The \(N\) places are distinct, the coordinates in a plane are specified using two independent vectors, and the denominators are positive.
2. **Truth:** **TRUE.** The v0.3 polygon calculation is correct.

   **Surviving options.** Equality of two occupied places requires
   \[
   b-a\equiv o_a-o_b\pmod N.
   \]
   Since the difference lies in \(\{-1,0,1\}\), distinct colliding indices must be neighbors. For \(b=a+1\) the colliding values are \(o_a=1,\ o_{a+1}=0\). Every nonconstant cyclic binary string has a transition from \(1\) to \(0\). Exactly the two constant strings survive.

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Number of options | \(2^N\) | \(2^N\) |
   | Number kept | \(2\) | \(2\) |
   | First surviving share before normalization | \(\alpha^N\) | \(\alpha^N\) |
   | Other surviving share | \((1-\alpha)^N\) | \((1-\alpha)^N\) |
   | Removed share | \(1-\alpha^N-(1-\alpha)^N\) | Same |
   | First surviving normalized share | \(\beta\) | \(\alpha^N/[\alpha^N+(1-\alpha)^N]\) |

   Since \(0<\alpha<1\) and \(N>1\), both surviving terms are positive and their sum is less than \(\alpha+(1-\alpha)=1\). Hence \(0<\rho<1\).

   **Centre calculation.**
   \[
   \begin{aligned}
   \bar x_a&=\alpha p_a+(1-\alpha)p_{a+1},\\
   \bar x_a^1&=\beta p_a+(1-\beta)p_{a+1},\\
   \Delta_a&=(\beta-\alpha)(p_a-p_{a+1}),\\
   \sum_a\mathcal E_a\Delta_a
   &=-(\beta-\alpha)\sum_a\mathcal E_a(p_{a+1}-p_a)=0.
   \end{aligned}
   \]
   The centre is preserved exactly as printed.

   **Wedge calculation.** For \(u=p_a-O,\ w=p_{a+1}-O\),
   \[
   \begin{aligned}
   [\alpha u+(1-\alpha)w]\wedge(u-w)
   &=\alpha u\wedge u-\alpha u\wedge w\\
   &\quad +(1-\alpha)w\wedge u-(1-\alpha)w\wedge w\\
   &=-\alpha u\wedge w-(1-\alpha)u\wedge w\\
   &=-u\wedge w.
   \end{aligned}
   \]
   Independently expanding the translated places gives
   \[
   \begin{aligned}
   (p_a-O)\wedge(p_{a+1}-O)
   &=p_a\wedge p_{a+1}-p_a\wedge O-O\wedge p_{a+1}\\
   &=p_a\wedge p_{a+1}+(p_{a+1}-p_a)\wedge O.
   \end{aligned}
   \]
   The weighted second term is zero by the balance hypothesis. Thus my result and the document's result coincide:
   \[
   M(O)=-(\beta-\alpha)\sum_a\mathcal E_ap_a\wedge p_{a+1}.
   \]

   **Nonzero coefficient.**
   \[
   \begin{aligned}
   \beta=\alpha
   &\iff\alpha^N(1-\alpha)=\alpha(1-\alpha)^N\\
   &\iff\alpha^{N-1}=(1-\alpha)^{N-1}\\
   &\iff\alpha=1-\alpha\\
   &\iff\alpha=\frac12.
   \end{aligned}
   \]
   The excluded value is exactly \(1/2\).

   **Polygon calculation in coordinates.** Translation through a common vector \(c\) changes the unweighted wedge sum by
   \[
   \left(\sum_a p_a\right)\wedge c+
      c\wedge\left(\sum_a p_{a+1}\right)
      +N(c\wedge c)=0.
   \]
   The common displacement \(c_0\) can therefore be removed. Each remaining wedge equals
   \[
   \begin{aligned}
   &(x_ae_1+y_ae_2)\wedge(x_{a+1}e_1+y_{a+1}e_2)\\
   &\quad=x_ax_{a+1}e_1\wedge e_1+
       x_ay_{a+1}e_1\wedge e_2+
       y_ax_{a+1}e_2\wedge e_1+
       y_ay_{a+1}e_2\wedge e_2\\
   &\quad=(x_ay_{a+1}-x_{a+1}y_a)e_1\wedge e_2.
   \end{aligned}
   \]
   Consequently
   \[
   \sum_a p_a\wedge p_{a+1}
   =2A(e_1\wedge e_2),\qquad
   A=\frac12\sum_a(x_ay_{a+1}-x_{a+1}y_a).
   \]
   Both the factor \(2\) and the sign agree with the document. The polygon's coordinate area is nonzero for ordered corners of a nondegenerate convex polygon.

   **Instance with the smallest permitted \(N\).** Take
   \[
   N=3,\quad p_0=(0,0),\quad p_1=(1,0),\quad
   p_2=(0,1),\quad\mathcal E_a=1,\quad\alpha=\frac13.
   \]
   Independent results are
   \[
   \begin{aligned}
   A&=\frac12(0+1+0)=\frac12,\\
   \sum p_a\wedge p_{a+1}&=e_1\wedge e_2,\\
   \rho&=1-\frac1{27}-\frac8{27}=\frac23,\qquad k=2,\\
   \beta&=\frac{1/27}{1/27+8/27}=\frac19,\\
   \beta-\alpha&=-\frac29,\\
   X_0=X_1=X_R&=(1/3,1/3),\\
   M(O)&=\frac29e_1\wedge e_2,\qquad
   S=-\frac19e_1\wedge e_2.
   \end{aligned}
   \]
   These agree with the general formulas.

   **Coordinate count.** The number of independent linear coordinates of an alternating two-vector is
   \[
   \sum_{i=1}^{d-1}(d-i)=\frac{d(d-1)}2,
   \]
   as printed. This gives \(0,1,3,6\) for \(d=1,2,3,4\). The values of those coordinates for a *single* wedge have additional algebraic restrictions in dimension four and higher. This distinction is detailed in list B.
3. **Agreement:** AGREES for the existence assertion at every \(N\ge3\). **Difference:** Correct about conditional mathematical odds and the missing physical selection. The corrected coordinate-area statement is exact.
4. **Uncarried:** Whether the actual physical odds include such a member.

### N28c — MATHEMATICS

1. **Well formed:** YES. Finite-dimensional real vector spaces supply the topology used in the small-perturbation argument.
2. **Truth:** **TRUE.**

   **Choice of indices.** Start with \(i,j\) having distinct means. If a third mean \(\bar x_l\) equals their positive weighted mean, it lies strictly between them. Then the weighted mean of \(i,l\) lies strictly between \(\bar x_i\) and \(\bar x_l\) and cannot equal \(\bar x_j\). The replacement therefore succeeds even for exactly three bodies.

   **Balance.** Put \(D=\mathcal E_i+\mathcal E_j\). The printed displacements give
   \[
   \sum_a\mathcal E_a\delta_a
   =\mathcal E_itu+\mathcal E_jtu-\mathcal E_l\frac{tD}{\mathcal E_l}u=0.
   \]
   As the perturbations also have weighted sum zero,
   \[
   X_R=X_0.
   \]
   The means are recovered exactly:
   \[
   \rho m_a+(1-\rho)\frac{\bar x_a-\rho m_a}{1-\rho}=\bar x_a.
   \]

   **Wedge calculation.**
   \[
   \begin{aligned}
   S_\delta
   &=t[\mathcal E_i(\bar x_i-X_0)
      +\mathcal E_j(\bar x_j-X_0)
      -D(\bar x_l-X_0)]\wedge u\\
   &=t[\mathcal E_i\bar x_i+\mathcal E_j\bar x_j
      -D\bar x_l]\wedge u\\
   &=tD(\mu_{ij}-\bar x_l)\wedge u\\
   &=tD w\wedge u\ne0.
   \end{aligned}
   \]
   Thus
   \[
   S=tD w\wedge u+\sum_a\mathcal E_a(\bar x_a-X_0)\wedge\eta_a,
   \]
   agreeing in coefficient and sign with the document. For fixed nonzero \(t\), continuity preserves nonvanishing near \(\eta=0\).

   **Separation of the kept places.** Since \(m_i=m_j\),
   \[
   y_i-y_j=\frac{\bar x_i-\bar x_j}{1-\rho}\ne0.
   \]
   For any other pair choose \(a\notin\{i,j\}\). Changing \(\eta_a\) by \(v\) and the two designated perturbations by \(-\mathcal E_av/D\) changes \(y_a-y_b\) by
   \[
   -\frac{\rho}{1-\rho}v
   \]
   when \(b\notin\{i,j\}\), and by
   \[
   -\frac{\rho}{1-\rho}\left(1+\frac{\mathcal E_a}{D}\right)v
   \]
   when \(b\in\{i,j\}\). Both are nonzero. Each prohibited equality is therefore a proper affine subset of the allowed parameter space. A finite union of such subsets has empty interior. There is an allowed choice eliminating every prohibited equality while retaining \(S\ne0\).

   For all equal means each \(\bar x_a-X_0=0\), giving \(S=0\) term by term.

   **Instance.** Take \(N=3\), three unit amounts,
   \[
   \bar x_1=e_1,\quad\bar x_2=-e_1,\quad\bar x_3=e_1,\qquad
   \rho=\frac12.
   \]
   Choose \(i=1,j=2,l=3,\ u=e_2,\ t=1,\ \eta=0\). Then
   \[
   X_0=\frac13e_1,\quad w=-e_1,
   \]
   \[
   m_1=m_2=\frac13e_1+e_2,\quad
   m_3=\frac13e_1-2e_2,
   \]
   \[
   y_1=\frac53e_1-e_2,\quad
   y_2=-\frac73e_1-e_2,\quad
   y_3=\frac53e_1+2e_2.
   \]
   These kept places are pairwise distinct, and
   \[
   X_R=X_0,\qquad S=-2e_1\wedge e_2.
   \]
3. **Agreement:** M SAYS MORE. It proves the existence assertion for arbitrary fixed positive amounts and all centres except the explicitly excluded coincident class. **Difference:** Correct concerning the conditional status of the odds.
4. **Uncarried:** Membership of these odds in the physical class.

### N28d — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **Well formed:** YES.
2. **Truth:** — Neither N28b nor N28c specifies the actual odds produced by the named objects. No other supplied item states the missing result.
3. **Agreement:** AGREES. **Difference:** Correct.
4. **Uncarried:** The stated physical membership question.

---

## S29–S30 — charge and signed baryon number

### N29a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Heading.
3. **Agreement:** AGREES. No separate difference is printed.
4. **Uncarried:** Identification of the two readings is deferred.

### N30a — DEFINITIONS

1. **Well formed:** YES for a fixed passing set, every \(n\in\mathbb N\), and the stated vectors.
2. **Truth:** — Definitions. At \(n=0\), the total is \(0\) and no outcome can have shares summing to \(1\).
3. **Agreement:** M SAYS MORE concerning the specified formal representation. **Difference:** Correct about the status of the weighted-sum definition and retired roll setting.
4. **Uncarried:** Identification of the actual readings and the actual collapse outcomes.

### N30b — DEFINITIONS

1. **Well formed:** YES.
2. **Truth:** — Definitions. The occurrence condition is an inclusion of all rolls among occurring pairs. Its converse is absent.
3. **Agreement:** M SAYS MORE concerning the formal representation. **Difference:** The document correctly identifies the input-specific hypothesis. It misses the distinction between occurring pairs generally and the rolls among them.
4. **Uncarried:** Which pairs occur and which readings belong to Conserved.

### N30c — MODEL PREMISE

1. **Well formed:** YES as a premise about a set of designated real readings. Their specific values remain absent.
2. **Truth:** — Taken as given.
3. **Agreement:** AGREES for the designated readings on every occurring pair. **Difference:** Correct about the stated provenance. The scope of Cons5 already covers occurring pairs, independently of the extra hypothesis needed to reach every roll.
4. **Uncarried:** Actual numerical charge and baryon readings and their interpretation.

### N30d — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** For every passing occupied face \(j\), the outcome \(e_j\) has shares
   \[
   |(e_j)_i|^2=[i=j],
   \]
   summing to \(1\). Its total is \(q_j\). Preservation for every roll therefore implies the face condition.

   Conversely a finite sum of zeros and ones equal to \(1\) has precisely one unit term. Its face must pass and be occupied. Thus the outcome total is the reading at that face, equal to the input total by the face condition.

   With no passing occupied faces, both assertions are vacuous. This includes \(n=0\) and the zero input.
3. **Agreement:** M SAYS MORE. It gives an exact equivalence. **Difference:** Correct concerning the conditional roll interpretation.
4. **Uncarried:** Whether all rolls actually occur.

### N30e — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** For every roll \(c\) from \(b\),
   \[
   \mathrm{Roll}(b,c)\Longrightarrow\mathrm{Occurs}(b,c)
   \Longrightarrow wtotal(q,c)=wtotal(q,b).
   \]
   N30d gives the face condition and hence
   \[
   q_j=wtotal(q,b)=q_k.
   \]
   All conclusions hold vacuously where appropriate for no passing occupied faces. One passing occupied face gives a single required equality.
3. **Agreement:** M SAYS MORE about the consequences, while requiring the occurrence hypothesis for rolls. **Difference:** Correct concerning the per-input scope.
4. **Uncarried:** Establishment of the occurrence hypothesis and of the readings.

### N30f — MATHEMATICS

1. **Well formed:** YES.
2. **Truth:** **TRUE.** The two input conditions imply a unique occupied face \(j_0\) with share \(1\). Accordingly
   \[
   wtotal(q,b)=q_{j_0}.
   \]
   If it passes, every roll has its sole unit share on that face. If it fails, there is no roll. At \(n=0\), the normalized-input hypothesis cannot hold. The conclusion follows in every case.
3. **Agreement:** M SAYS LESS in scope and M SAYS MORE concerning the sufficient input condition. **Difference:** The general preservation assertion is separate from this special class.
4. **Uncarried:** Preservation for unrestricted inputs.

### N30g — MATHEMATICS

1. **Well formed:** YES. The two faces are distinct, occupied and passing.
2. **Truth:** **TRUE.** The v0.2 class is fully established. Both \(e_j\) and \(e_k\) are rolls, with different totals \(q_j\ne q_k\). They cannot both equal the single real number \(wtotal(q,b)\). The argument needs no normalization of \(b\).

   For \(q=e_k\), the two readings are exactly \(0\) and \(1\). For \(n=0,1\) no two distinct faces exist.

   **Toy calculation.**
   \[
   \left|\frac{1+i}{2}\right|^2
   =\frac{(1+i)(1-i)}4
   =\frac{1+1}4=\frac12.
   \]

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | First squared magnitude | \(1/2\) | \(1/2\) |
   | Second squared magnitude | \(1/2\) | \(1/2\) |
   | Sum | \(1\) | \(1/2+1/2=1\) |
   | Input total for \((0,1)\) | \(1/2\) | \(0/2+1/2=1/2\) |
   | Outcome total at \(e_2\) | \(1\) | \(0+1=1\) |
   | Change | Unequal | \(1-1/2=1/2\) |
   | Input total for \((0,2)\) | Same construction | \(1\) |
   | Outcome total for \((0,2)\) | Same construction | \(2\) |

   The last two calculations follow directly from the printed reading. The external CM calculation was not supplied.
3. **Agreement:** M SAYS SOMETHING ELSE. It establishes failure of an implication from the roll conditions alone. **Difference:** Consistent with the separate conservation premise. The toy presupposes the necessary passing faces.
4. **Uncarried:** Identification of the counterexample reading with either physical reading designated in N30c.

### N30h — MATHEMATICS

1. **Well formed:** YES with the fixed passing set of N30a and the unrestricted input quantifier.
2. **Truth:** **TRUE.** For a passing face \(j\),
   \[
   |2|^2=4,\qquad
   wtotal(q,2e_j)=4q_j,\quad wtotal(q,e_j)=q_j.
   \]
   Hence \(4q_j=q_j\), so \(3q_j=0\) and \(q_j=0\).

   For \(i\ne j\),
   \[
   wtotal(q,e_j+e_i)=q_j+q_i,\qquad
   wtotal(q,e_j)=q_j.
   \]
   Equality gives \(q_i=0\).

   | Document | Recomputed |
   |---|---|
   | \(4q_j\) | \(4q_j\) |
   | \(q_j=4q_j\) | \(3q_j=0\) |
   | \(q_j=q_j+q_i\) | \(q_i=0\) |

   For one passing face in a one-face space, the first calculation suffices. With no passing face the antecedent concerning existence of a passing face fails. The converse concerning zero readings also holds, since their weighted totals always vanish.
3. **Agreement:** M SAYS MORE. **Difference:** Correct concerning unrestricted inputs and the resulting degeneracy. The mathematical implication alone does not determine how an external proof chose its input quantifier.
4. **Uncarried:** The physical class of allowed inputs.

### N30i — NOT FIXED

1. **Well formed:** YES.
2. **Truth:** — No other item supplies the physical reading on each relevant space.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the unspecified reading.
4. **Uncarried:** The numerical assignment of conserved readings.

### N30j — NOT FIXED

1. **Well formed:** YES as a report of conflicting source statuses.
2. **Truth:** — N33b expressly quotes the whole closed system as the scope reported by REF. The supplied material therefore contains a source-level fixing of the scope alongside the earlier unresolved status. No mathematical realization of that scope is printed.
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** The document acknowledges the disagreement. The unqualified label does not describe both reported statuses.
4. **Uncarried:** A common mathematical realization of the scope.

### N30k — NOT FIXED

1. **Well formed:** The quoted source distinguishes a defined, retired setting from its future replacement.
2. **Truth:** — N30a defines the roll setting itself. The replacement on the author's eventual model is unspecified. The supplied quotation labels the former as defined.
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** Correct about retirement. The item label is imprecise concerning which setting remains unfixed.
4. **Uncarried:** The eventual replacement setting.

### N30l — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No other supplied item constructs the required readings on the stated modes. The electric winding formula in O2 does not supply the requested reading functions.
3. **Agreement:** M SAYS LESS. **Difference:** Correct.
4. **Uncarried:** The actual charge and signed baryon readings.

### N30m — OBSERVED

1. **Well formed:** YES as a reported single-channel result with stated confidence and units.
2. **Truth:** — The source is quoted through SRO. The input data and statistical construction needed to recompute the bound are absent.

   | Printed quantity | Exact arithmetic available |
   |---|---|
   | \(90\%\) | \(9/10\) |
   | 379 signal events | 379, reported upper bound |
   | \(6.6\times10^{28}\ \mathrm{yr}\) | \(66\times10^{27}\ \mathrm{yr}\), same quoted precision |
   | Efficiency \(0.264\) | \(264/1000=33/125\) |

   These are equivalent representations of the supplied values. They do not independently reproduce the experimental limit.
3. **Agreement:** M SAYS LESS. **Difference:** Section 10.1's v0.3 qualification to one channel and a bound is correct. The efficiency and statistical treatment retain the reported IMPORT status.
4. **Uncarried:** Charge preservation in every collapse.

### N30n — OBSERVED, named only

1. **Well formed:** YES as a report of an observation listing.
2. **Truth:** — No direct source measurement is printed. The distinction between direct counts and the imported signed interpretation is explicit.
3. **Agreement:** M SAYS LESS. **Difference:** Correct about the absence of a source reading.
4. **Uncarried:** The signed reading and universal preservation in every collapse.

---

## S31–S40 — the author's statements

### N31a — DEFINITION

1. **Well formed:** YES.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. **Difference:** Correct that the quoted message supplies no mathematical formula.
4. **Uncarried:** The remaining assertions and intentions of the message are outside the mathematical content of this item.

### N32a — MODEL PREMISE

1. **Well formed:** YES.
2. **Truth:** — Taken as given. Equality of real amounts at every pair of moments is equivalent to the absence of a larger or smaller total at another moment.
3. **Agreement:** AGREES with the time-only statement of the amount. **Difference:** Correct concerning place, observer, conversion and clock rate.
4. **Uncarried:** Any stronger assertion about separate creation and destruction processes whose changes cancel in the total.

### N33a — MODEL PREMISE

1. **Well formed:** Conditional on a specified closed system and its entries. The general mathematical definition of closed is absent.
2. **Truth:** — Taken as given.
3. **Agreement:** AGREES concerning the constant total. **Difference:** Correct about the different scopes. It misses a distinction between each kind appearing once and distinct contributions of the same kind appearing once each.
4. **Uncarried:** Which contributions belong to the system and how completeness is established.

### N33b — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No other item gives the mathematical membership and closure conditions. The reference to a closed surface does not establish them.
3. **Agreement:** M SAYS LESS. **Difference:** Correct.
4. **Uncarried:** The mathematical meaning of a closed system.

### N33c — NOT FIXED

1. **Well formed:** YES as a reference to N30j.
2. **Truth:** — The same conflicting statuses occur as in N30j. N33b quotes the later whole-system scope.
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** The distinction between the closed system and a platform observer is valid. The source disagreement needs the qualification identified under N30j.
4. **Uncarried:** The mathematical realization of the face scope.

### N34a — MODEL PREMISE

1. **Well formed:** YES through N1b.
2. **Truth:** — Taken as given.
3. **Agreement:** AGREES with the decision to use an axiom. **Difference:** Correct concerning the distinction between an axiom and a derivation.
4. **Uncarried:** The general assertion concerning impossibility of proof from every other available premise.

### N34b — MATHEMATICS

1. **Well formed:** YES. The roll conditions apply to the outcome \(c\). The additional whole-share input condition in the positive example applies to \(b\).
2. **Truth:** **TRUE.** The v0.3 addition supplies the previously missing direction for the stated independence relative to the roll conditions.

   **Failure of implication.** For the class in N30g, the two distinct occupied passing faces give rolls with different totals. At least one changes the input total.

   **Failure of exclusion.** For every normalized whole-share input with its occupied face passing, the input itself satisfies the three outcome conditions:
   \[
   \sum_j|b_j|^2=1,\quad |b_j|^2\in\{0,1\},
   \]
   and its sole occupied face is a passing occupied input face. Thus \(c=b\) is a roll, and N30f proves preservation for every roll and reading from that input.

   **Smallest nonvacuous positive instance.** One passing face, \(b=(1)\), \(q=(1)\). Every roll has squared magnitude \(1\), giving total \(1\).

   **Common two-face setting for both directions.** Take two passing faces and \(q=(0,1)\). The input \(e_2\) gives preservation for all rolls. The two-face input of N30g gives a changing roll. Thus even the number of faces, passing set and reading can be kept fixed between the examples.

   The final implication from Cons5 and RollsOccurAt follows from N30e.

   The independence is a statement that the roll conditions allow both kinds of cases. It does not assert that both outcomes are possible for each fixed input, or that all the other premises of the entire work leave preservation independent.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the restricted basis of the result. The v0.3 positive direction is nonvacuous.
4. **Uncarried:** Absolute unprovability from every other premise, and the account of mechanisms of gain or loss.

### N35a — MATHEMATICS

1. **Well formed:** YES with N30e's hypotheses.
2. **Truth:** **TRUE.** The two implications in N30e give preservation of every designated total on every roll at the specified input. No additional assumption about pieces enters the proof.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the scope of Conserved. It also needs the occurrence hypothesis explicitly.
4. **Uncarried:** Movement of every piece of content and exclusion of its removal.

### N35b — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No other item gives the requested mathematical identification of content.
3. **Agreement:** M SAYS LESS. **Difference:** Correct about the scope of the weighted totals.
4. **Uncarried:** The meaning and persistence of individual pieces.

### N36a — MATHEMATICS

1. **Well formed:** YES through N30e.
2. **Truth:** **TRUE.** Cons5 yields the equality for every occurring pair. RollsOccurAt extends it to every roll at the input. The additional face conclusions follow by N30d.
3. **Agreement:** M SAYS LESS. **Difference:** Correct about the designated readings and input-specific premise.
4. **Uncarried:** Preservation of everything beyond the designated totals and a derivation from conservation alone without the occurrence hypothesis.

### N37a — DEFINITION

1. **Well formed:** YES as a statement of normalization. A probability interpretation also requires nonnegative odds.
2. **Truth:** — Definition.
3. **Agreement:** AGREES with the normalization clause. **Difference:** Correct that no identification of this sum with the squared magnitudes has been printed.
4. **Uncarried:** The asserted necessity of charge preservation.

### N37b — MATHEMATICS

1. **Well formed:** YES through N30g. The counterexample class requires two passing occupied faces and a separating reading.
2. **Truth:** **TRUE.** The normalized member of N30g suffices. Both input shares equal \(1/2\); the roll shares are whole and sum to \(1\); the designated numerical test reading changes from \(1/2\) to \(1\).
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** The v0.2 qualification is correct and essential. The result concerns the squared shares in the roll setting. The author's stated odds have no printed identification with them.
4. **Uncarried:** Any conclusion about the actual charge reading from the normalization of the author's odds alone.

### N38a — NOT STATED ON FILE

1. **Well formed:** YES as a missing correspondence.
2. **Truth:** — No other supplied item identifies every entry with an admissible wave.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the additional particle requirement. It also omits the stated possibility of more than two decay products.
4. **Uncarried:** The multiplicity of decay products and the assignment of all energy to valid particles.

### N39a — DEFINITION

1. **Well formed:** YES with \(C\ne0\).
2. **Truth:** — Definition. Every listed potential term contributes \(E_e/C^2\) to the sum.
3. **Agreement:** AGREES with the mathematical prescription for the entries that have been identified. **Difference:** Correct concerning N9c and N9d.
4. **Uncarried:** Completeness of the actual potential-energy list and confirmation of its use in the external proof.

### N40a — NOT YET UNDERSTOOD, IN THE FILE'S OWN WORDS

1. **Well formed:** YES.
2. **Truth:** — No other supplied item states how the rest energy is encoded.
3. **Agreement:** AGREES with the quoted absence of understanding. **Difference:** The report about the following sentences is external to the supplied quotation.
4. **Uncarried:** The encoding itself.

### N40b — MATHEMATICS

1. **Well formed:** YES through N12a, including its empty-set cases.
2. **Truth:** **TRUE.** For every existing assignment,
   \[
   \sum_j\sum_e[\pi(e)=j]E_e
   =\sum_eE_e\sum_j[\pi(e)=j]
   =\sum_eE_e.
   \]
   If no assignment exists because the target is empty and the entry set is nonempty, the universal assignment statement is vacuous.
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** The printed line misses the distinction between assignment invariance and a mathematical account of encoding.
4. **Uncarried:** The physical encoding of rest energy.

---

## S41–S48 — timing, interpretation, observations and the final aim

### N41a — NOT STATED ON FILE

1. **Well formed:** YES as a request for a missing same-moment dependence.
2. **Truth:** — No other supplied item gives that dependence for the wave and clock rate. N20a concerns forces.
3. **Agreement:** M SAYS LESS. **Difference:** Correct about the distinction from item 4. It misses the nonzero magnitude, smallness and the additional ruler, scale and grain changes.
4. **Uncarried:** The specific immediate changes of the wave, ruler, scale, clock and grain, including their magnitude.

### N41b — NOT STATED ON FILE

1. **Well formed:** YES.
2. **Truth:** — No supplied item gives the registration-time formula. The quoted GRP sentence states the timing in words.
3. **Agreement:** M SAYS LESS. **Difference:** Correct.
4. **Uncarried:** The one-second delay for the stated one-light-second separation. The two printed quantities correspond to one light-travel time by the meaning of the distance unit. That correspondence does not derive the instrument's registration delay.

### N42a — MODEL PREMISE

1. **Well formed:** Subject to the unspecified state and maps in N20a.
2. **Truth:** — Taken as given.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the unread proofs and the distinction between asserting immediate dependence and proving it.
4. **Uncarried:** The claimed derivation of immediate interactions and exclusion of every late response.

### N43a — DEFINITION

1. **Well formed:** YES as a collective reference.
2. **Truth:** — Definition.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the author's request for a derivation and the existing premise in item 4.
4. **Uncarried:** A derivation of instantaneous propagation of changes to mass.

### N44a — DEFINITION

1. **Well formed:** The collective reference is defined. The path-work expression and the identity of its \(f\) remain unspecified. O10 and O14 do not establish that identity.
2. **Truth:** — Definition and source report.
3. **Agreement:** M SAYS LESS. **Difference:** The v0.2 and v0.3 qualifications correctly avoid identifying the author's symbol by inference. The separately quoted PR expression involves \(g,w,f\) whose relations are not defined sufficiently here to verify the integral equality or its derivation. Continuity on an unbounded path alone would not establish convergence.
4. **Uncarried:** The path-work formula, the precise integrand, and its connection to the proposed starting argument.

### N45a — DEFINITION

1. **Well formed:** YES as a reference to section 10.4.
2. **Truth:** — The classification of direct and indirect uses of \(f\) is checked below.
3. **Agreement:** M SAYS SOMETHING ELSE. **Difference:** Correct that the message concerns a different proof chain. A list of occurrences of a symbol cannot establish that it can be removed from that proof chain.
4. **Uncarried:** The dispensability claims in the message, including the expression \(4\pi G\). No numerical value of \(G\) is provided or needed for this finding.

### N46a — OBSERVED

1. **Well formed:** YES as a reported timing observation with a quoted resolution.
2. **Truth:** — The source report gives 89 events and
   \[
   \pm1.5\times10^{-8}\ \mathrm{s}=\pm15\ \mathrm{ns}.
   \]
   The conversion is exact at the printed precision. The event records needed to recount the 89 observations are absent.
3. **Agreement:** M SAYS SOMETHING ELSE in part. The cited experiment is dated 1950, whereas S46 specifies 1925. **Difference:** The v0.2 separation of timing from total-energy measurement is correct. The date difference should also be identified.
4. **Uncarried:** Actual measurement of the two conserved totals in each event and the occurrence of the mathematical roll.

### N46b — OBSERVED

1. **Well formed:** YES as a report of the directional comparison. The physical angle formula is separately labelled IMPORT.
2. **Truth:** — Independent arithmetic available from the supplied values gives

   | Printed quantity | Recomputed equivalent |
   |---|---|
   | \(20^\circ\) | \(\pi/9\) radians |
   | 18 of 38 | \(18/38=9/19\) |
   | \(7.9\pm0.7\) | \(79/10\pm7/10\) |
   | Corresponding displayed endpoints | \(7.2,\ 8.6\) |
   | Chance \(1/250\) | \(0.004=0.4\%\) |

   The reported excess and chance probability cannot be derived from the event count alone. The relevant statistical calculations are absent.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the role of the angle relation and the absence of direct event-by-event energy measurements.
4. **Uncarried:** The occurrence and detailed behavior of every mathematical roll.

### N46c — OBSERVED

1. **Well formed:** YES as an approximate reported rate.
2. **Truth:** — The printed report gives approximately one coincidence per eleven deflections. The separate expected rate is approximately one per ten.

   The arithmetic on the displayed central ratios is
   \[
   \frac1{11}-\frac1{10}=-\frac1{110},\qquad
   \frac{1/11}{1/10}=\frac{10}{11}.
   \]
   These are exact calculations on the quoted ratios. The underlying experimental rates remain approximate. The event counts and subtraction of random coincidences are unavailable.
3. **Agreement:** M SAYS LESS. **Difference:** Correct about the limits of the coincidence evidence. It should explicitly retain the approximate nature of both rates.
4. **Uncarried:** Exact event-by-event preservation and the full occurrence relation.

### N47a — OBSERVED, named only

1. **Well formed:** YES as a reference to the named-only observation.
2. **Truth:** — N30n supplies no independently checkable event data.
3. **Agreement:** M SAYS LESS. **Difference:** Correct concerning the absent source reading.
4. **Uncarried:** The proposed observational basis and any derivation from the Geometry.

### N48a — MATHEMATICS

1. **Well formed:** YES. The v0.2 restrictions on the centre calculations are correctly included. Each cited theorem retains its own further conditions.
2. **Truth:** **TRUE.** The cited mathematical implications have been checked individually above. In particular,
   \[
   \begin{aligned}
   \sum_a\mathcal E_a(p_{a+1}-p_a)=0
   &\iff
   \sum_a\mathcal E_ap_{a+1}-\sum_a\mathcal E_ap_a=0\\
   &\iff\sum_a\mathcal E_ap_{a+1}=\sum_a\mathcal E_ap_a.
   \end{aligned}
   \]
   This is precisely the equality of the weighted position sums in the two surviving options. The document's interpretation is correct.

   For \(N=0\), N27b is vacuous and the centre results have no content. For \(N=1\), N27c and N28a apply with \(S=0\). N27d–e retain the two-body setting. N28b–c retain \(N\ge3\).

   N25a checks only the hypotheses of N22b–c. The corrected citation no longer attributes a wider inspection to N25a.
3. **Agreement:** M SAYS LESS. **Difference:** Correct about the missing connection from offset to acceleration and the status of the centre condition. It also needs to distinguish the calculated centre and moment shifts from the momentum functions \(p_i(T)\) and to account for the separate energy-preservation request.
4. **Uncarried:** The complete derivation of dynamical momentum and the requested check of both momentum and energy for the actual physical process.

---

# 3. Checks of sections 9 and 10

## Section 9 — catalogue of missing information

| No. | Finding |
|---:|---|
| 1 | Correct. No complete mathematical arrangement object is given. |
| 2 | Correct. Neither the general potential indexing set nor its values are determined. |
| 3 | Correct. The conversion of an entry without a local reading is unspecified. |
| 4 | Correct with the v0.2 distinction between item 2 alone and item 3. |
| 5 | Correct. Neither time identification is supplied mathematically. |
| 6 | Correct as a report about the supplied evidence. The broader source-search claim is unverified. |
| 7 | Correct. Only the radial limiting description is supplied. |
| 8 | Correct concerning A3's force maps and momentum identification. O14 quotes a separately unresolved proposed expression. |
| 9 | Correct concerning A3F as quoted. The mathematical setting used for N21d expressly takes all real moments. |
| 10 | Correct. The mode readings and baryon construction are absent. |
| 11 | Correct. The reported choice of whole-system scope does not define mathematical closure. |
| 12 | Correct. The required entry-to-wave correspondence is absent. |
| 13 | Correct. N41a mentions fewer quantities than this catalogue entry. |
| 14 | Correct. Content is undefined beyond the alternative interpretations. |
| 15 | Correct. No general frame-to-platform identification is provided. |
| 16 | Correct. No explicit assignment of the additional energy categories is supplied. |

The reference list of unfixed items needs the status distinctions already identified for N30j, N33c and N30k.

## Section 10.1 — observation candidates

The separation of registered timing, directional excess, reported rate and inferred conservation is mathematically appropriate.

Additional arithmetic available from the section is as follows.

| Document | Independent calculation |
|---|---|
| Agreement to \(4.4\times10^{-7}\) | \(44/100000000=11/25000000\), at the supplied precision |
| 24 listed readings | 24 reported, no underlying list supplied |
| 247 of 1196 rows | \(247/1196=19/92\) |
| Remaining rows | \(1196-247=949\) |
| 89 timing events | 89 reported, underlying event records absent |

The equality at \(4.4\times10^{-7}\) cannot be independently reproduced from the supplied information. The 247 rows explicitly depending on the premise cannot independently establish that premise.

The v0.3 charge qualification is correct. A single-channel bound from a search without a detected signal is different from a measurement of charge preservation at every event.

## Section 10.2 — premise classification

The listed premises and definitions are properly separated except for these points.

- N15a mathematically defines multiplication by \(f\). The physical identification of that multiplication with the observer conversion is additional content.
- N1b and N7a use overlapping conjunctions. A4 appears explicitly in N7a.
- N30c asserts preservation for occurring pairs. The separate occurrence assumption extends the result to every formal roll at the selected input.
- The filter results depend on their explicitly named input assumptions. The algebra does not establish their physical provenance.
- The amount-to-force identification in N21g remains separately identified as IMPORT.

## Section 10.3 — terminology inventory

The cited source terminology has the following mathematical referents within the supplied text.

1. The collective five-item definition is correctly identified.
2. The map \(\Lambda(p)\) has the stated type.
3. The v0.2 singleton condition is correct for inversion of that map alone.
4. The acceleration relation is correctly identified.
5. The nonzero-rate rearrangement uses no hypothesis involving \(\Lambda\).
6. The external claim concerning the exclusive use of the acceleration relation cannot be independently checked.
7. The derivative premise used by N21d is correctly identified.
8. The reported MG premise-table classification cannot be independently checked.
9. The radial expression and the general linear-map output have different types. The v0.2 distinction is necessary.
10. The separate GRP wording does not add a printed derivation.
12. The author's quoted occurrences in the listed sentences total
   \[
   3+2+1+2+1+2+1+1=13.
   \]
   This agrees with the inventory's multiplicities.

The count-related inventory identifies relevant locations. Its N2a reference to msg_1151 is actually in the accompanying DIFFERENCE paragraph. The inventory therefore uses the sentence block as a location, even though it says repetitions in those paragraphs are omitted.

## Section 10.4 — dependence on the clock rate

| Classification | Finding |
|---|---|
| S3, S15, S17's product, S18 and the spatial part of S4 | Correct. These explicitly require \(f\). |
| S14's local reading | Correct for N14a. N14b separately contains rate relations. |
| S17's acceleration clause | Correct. Its defining relation contains no \(f\). |
| S4's time equality, S2 and S12 | Correct when the inputs already use common A units. |
| S27 and S28 | Correct with the qualification regarding common observer units. |
| S1, S5–S11, S19–S26, S29 and S30 | Correct concerning direct use in the indicated formulas. |
| Missing \(f\) in item 2 | Correct. No conversion has been defined there. |
| Missing \(f\) in item 3 | Correct. The full premise requires its value everywhere. |
| \(f=0,\ \mathcal M\ne0\) | No real \(m\) satisfies the product equality. |
| \(f=0,\ \mathcal M=0\) | Every real \(m\) satisfies the product equality. |
| \(f\ne0,\ \mathcal M=0\) | Exactly \(m=0\) satisfies the product equality. |
| S32 and S33 | Correct concerning the author's own words. |
| S44 | Correctly leaves the interpretation of the symbol unresolved. |

The catalogue does not separately classify the headings S13 and S16. They contain no formula themselves, and their referenced sections include formulas using \(f\).

---

# A. Hidden premises

These findings distinguish assumptions actually needed by the mathematical proofs from additional assumptions needed to carry their prose interpretations.

## A1. Mathematical dependencies

1. **N10b.** Subtraction of \(1\) from a zero multiplicity must occur after interpreting the multiplicity as a signed numerical value. Truncated subtraction of natural numbers would give the incorrect omission calculation.

2. **N12a–b.** At \(C=0\), validity depends on the expressly stated Lean convention. Ordinary real division supplies no such value. N12b additionally relies on the finite-valued signed measure of N11b.

3. **N17f.** Constancy on an empty domain must mean pairwise equality or satisfaction of a constant-value formula. The image of an empty domain is not a singleton.

4. **N17g.** The common \(\mathcal M\) must remain fixed when varying \(\Lambda\) and \(g\). This follows from the predicate's definition.

5. **N21d.** Differentiability on the whole real domain supplies the continuity required by the mean value theorem. No further continuity assumption on the forces is needed.

6. **N21f.** The extension from open time domains to arbitrary nonopen domains needs a specified meaning of derivative. The three printed assertions avoid relying on such a general convention.

7. **N22a–b.** The surviving denominator must be nonzero. N22b proves this from its filter assumptions. N22a's unrestricted pass share does not ensure it alone.

8. **N23a and N48a.** Their references inherit all hypotheses of the earlier results, including positive amounts, dimension restrictions and the specified filter.

9. **N27c–N28c.** Positive total amount is essential when centres are formed. The revised body restrictions supply it. The shift identity N27b needs no positive total amount.

10. **N28c.** The perturbation argument uses the ordinary finite-dimensional real topology and the fact that finitely many proper affine subsets have empty interior. These are mathematical facts about the stated setting.

11. **N30g and N37b.** The two occupied faces must pass and the test reading must separate them. Those hypotheses appear in N30g. Occupation alone would not suffice.

12. **N30h.** The same passing set is used across inputs, and unnormalized inputs are allowed. Both are significant.

13. **N34b.** The normalized whole-share condition in the positive witness concerns the input. The three defining conditions of a roll concern the outcome. Interchanging these roles would invalidate the independence argument.

No additional physical premise is needed for the 43 mathematical conclusions once their stated and inherited hypotheses are retained.

## A2. Additional dependencies in the prose interpretations

| Items | Additional content required by the broader prose |
|---|---|
| N3a, N14a | Identification of every frame with the indexed platform observer |
| N9a–N10a | Complete and nonduplicating identification of physical energy contributions |
| N12c | Compatibility of local readings and conversion of entries without a single place |
| N14b | Defined time variables, frequency domains and the meaning of the apparatus conversion |
| N17c–g | Distinction between specifying an amount and recovering it from acceleration alone |
| N20a | An actual change of output when the arrangement changes |
| N21g | Identification of the directional derivative expressions with force components |
| N22a–N28c | Physical status of the odds, nonnegative probabilities where intended, and the relation of shifts to dynamical momentum |
| N30a–N37b | Actual readings, admissible inputs, occurrence relation and correspondence with the author's odds |
| N46a–c | Experimental interpretation beyond the directly reported registrations |
| N48a | Identification of the filter quantities with the requested dynamical energy and momentum accounts |

None of these additional interpretations is a consequence merely of the numerical identities.

---

# B. Generality

## B1. Special cases and exact scope

| Item | Exact scope |
|---|---|
| N4b | The explicit arbitrary-entry construction uses a fixed entry set. The sum condition itself allows varying sets. |
| N9b | The count is fully general for the finite labels of N9a. |
| N10c–d | Two bodies and one potential contribution. Their algebra extends to finite sums, while their printed source forms remain special cases. |
| N11d | Every real amount occurs for an unrestricted finite numerical family. Realizability by every category of physical arrangement is a different assertion. |
| N12a–b | Arbitrary finite sharing or countable measurable partition of fixed values. |
| N15c | The rate in the denominator is nonzero. Equal places and a zero numerator rate are covered. |
| N17d–f | Empty domains and zero totals are covered with the qualifications above. |
| N20c | Exactly two specified opposite step changes. |
| N21d–e | Every finite number of bodies on the stated real time domain. |
| N21f | Every open noninterval domain for the counterexample construction, including infinitely many components. |
| N21g | A directional identity from differentiability and translation invariance. |
| N22b–c | Two bodies, product odds, the specified overlap removal and \(0<\rho<1\). |
| N23a | The two-body equivalence of N22c. |
| N27b | Every finite number of bodies, including zero, with the binary filter. |
| N27c | Every positive number of bodies. |
| N27d | Two bodies, general joint odds with coincident removed places, and at least two coordinates for the individual moment equivalence. |
| N27e | Two distinct means in at least two coordinates, with a removed option having separated places. |
| N28a | Positive number of bodies and at least two coordinates. |
| N28b | Every \(N\ge3\), with the printed balance and nonzero wedge sum. |
| N28c | Every \(N\ge3\), positive amounts and means that do not all coincide. |
| N30d–f | Every finite face count including zero, subject to the indicated input hypotheses. |
| N30g | Every input with two distinct passing occupied faces and a separating reading. |
| N30h | Every input, including unnormalized inputs, with one or more passing faces. |
| N34b | Independence relative to the stated roll conditions across admissible cases. |
| N48a | The collection of the preceding conditional results, each on its own domain. |

## B2. The coordinate count in N28b

The printed number \(d(d-1)/2\) is correct for independent linear coordinates in the alternating two-vector space. Each coordinate pair \(i<j\) supplies one basis direction \(e_i\wedge e_j\).

There is a stronger reading of “independent entries” that would be false. The values of every coordinate of a single wedge cannot be freely prescribed once \(d\ge4\).

**General class.** For \(W=u\wedge v\), any four distinct coordinate indices satisfy the quadratic identity
\[
W_{ij}W_{kl}-W_{ik}W_{jl}+W_{il}W_{jk}=0.
\]
It follows by substituting \(W_{ij}=u_iv_j-u_jv_i\) and cancelling the products.

**Smallest instance.** In dimension four, assigning
\[
W_{12}=W_{34}=1,\qquad
W_{13}=W_{14}=W_{23}=W_{24}=0
\]
gives \(1-0+0=1\ne0\). No pair \(u,v\) has those six wedge coordinates.

The coordinate count in N28b is used as a linear coordinate count. Its polygon identity never requires freely assignable values, and the corrected calculation holds exactly.

## B3. Approximations

There is **no numerical approximation in any of the 43 mathematical proofs**.

- N21f's two-interval calculation is exact and illustrative.
- N30g's complex-vector calculation is exact and illustrative.
- N28b's polygon formula is an exact coordinate identity.
- N28c's small-perturbation argument proves existence on an open set. It does not replace an exact equality with an approximation.
- N30m, N46a and N46b retain reported experimental precision, confidence or uncertainty.
- N46c explicitly reports approximate rates. Those are the only approximate rates used in its arithmetic.
- The numerical observations in section 10.1 do not supply enough underlying data for independent reproduction of their statistical or experimental results.

All numerical calculations above retain exact fractions or the precision of the quoted source values.

---

# C. Consistency

## C1. Internal discrepancies requiring attention

1. **N1b and N7a — scope of the conjunction.** N7a explicitly includes N21c, while N1b's list does not. These can coexist if N21c is separately supplied as A4. Their respective lists should not be interpreted as identical conjunctions.

2. **N14b and N15b — zero-rate domain.** N15b correctly permits zero rate. The unqualified ratio in the quoted N14b expressions cannot be evaluated at zero frequency in ordinary real arithmetic. The supplied material gives no general domain for that ratio.

3. **N22a and N22b — existence of filtered odds.** N22a permits an arbitrary pass share in its isolated definition. An identically zero pass share makes its denominator zero. N22b's stronger assumptions eliminate that case.

4. **N30j, N33b and N33c — scope of a face.** An earlier unresolved status and a later premise fixing the whole-system scope are both reported. N33b prints the latter scope. The blanket unresolved designation does not capture both reports.

5. **N30k and N30a — status of the roll setting.** N30a defines it explicitly. N30k quotes its status as defined and retired. The unresolved matter is its replacement.

6. **N46a and S46 — date.** The timing experiment named in N46a is from 1950. S46 specifically names the experiments of 1925. N46b and N46c supply the latter dates.

7. **N44a and its Uses line.** The correction declines to identify the author's \(f\) in the path expression. The listed O10 and O14 references cannot establish that identification.

8. **Section 10.4 — completeness of the catalogue.** S13 and S16 are headings without an individual classification. Their substantive sections are classified.

## C2. Apparent conflicts that the mathematics resolves

- **N11c–d and the positive source parameter.** The general entry sum can be zero, negative or positive. A separately positive parameter is compatible with a restricted setting. No printed identification makes the two universally equal.

- **N15b and N17d–e.** The conversion exists at zero rate. The universal product premise then requires a zero complete amount. The two assertions are consistent.

- **N17g and N18a.** Nonunique recovery from the acceleration relation alone is compatible with unique recovery from the converted amount where \(f\ne0\).

- **N21b and N21e.** The converse proves a conditional equivalence under A4. It does not derive the force-sum premise independently of a momentum-preservation hypothesis.

- **N22c and N27e.** The latter uses a removed option with separated bodies, outside the former's specified filter.

- **N23a and N28b–c.** The two-body overlap equivalence and the general \(N\)-body counterexamples have different hypothesis sets.

- **N28a and zero bodies.** The corrected theorem excludes undefined centres. The empty moment remains exactly zero.

- **N30c and N30g.** A counterexample to preservation under the roll conditions alone does not contradict a premise restricting the readings and occurring pairs.

- **N30e and N30h.** Occurrence at a selected input is compatible with the degeneracy resulting from occurrence at every unrestricted input.

- **N30f and N34b.** The positive witness now establishes that preservation is permitted by the roll conditions, while N30g establishes that it is not forced.

- **N37b and S37.** The tested shares and the author's stated odds have no printed mathematical identification. The counterexample therefore establishes the result about the specified roll setting only.

## C3. Final assessment of the marked corrections

| Corrected passage | Finding |
|---|---|
| N17a, N17c and related domain statements | Correct for zero and nonzero complete amounts |
| N17g | Correct singleton inverse-image criterion and noninjective example |
| N21f | Correct general proof for every open noninterval time set |
| N23 and N25 | Correctly restricted conclusions and hypothesis inspection |
| N27a, N27c, N28a | Correct exclusion of zero-body centre expressions |
| N28b, v0.3 | Correct wedge expansion, factor of two, coordinate area and nonzero conclusion |
| N30g | Correct general counterexample class and toy arithmetic |
| N34b, v0.3 | Both directions of the stated relative independence are established |
| N37b | Correct distinction between the two kinds of normalized quantities |
| N44a, v0.3 | Correctly avoids inferring the author's intended integrand |
| N46a and section 10.1 | Correct separation of registration, inferred preservation and single-channel bounds |
| N48a | Correct restrictions by body number and corrected extent of N25a's inspection |
| Opening decision, v0.3 | Correct qualification regarding common observer units |

The mathematical corrections succeed. The remaining findings concern definitions, scope, source status, and the extent to which particular prose claims are carried by the printed mathematics.

**116 items checked — 43 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP, 73 items with other labels.**  
**Source-term marks written — 0.**