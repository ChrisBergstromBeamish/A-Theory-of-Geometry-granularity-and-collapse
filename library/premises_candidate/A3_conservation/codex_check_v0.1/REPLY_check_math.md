# Mathematics check of Conservation v0.1

## Scope and verdicts

I checked the supplied document alone. I used no files, external sources or commands. I excluded N31b as instructed.

There are **116 items in scope, including 43 labelled MATHEMATICS**.

The principal findings are these.

- **N17g is FALSE.** Its two numbered propositions are true. Its concluding sentence confuses uniqueness for one given reading with uniqueness for every possible reading.
- **N27c and N28a are FALSE over the full advertised setting.** Their algebra is correct for every positive number of bodies. With zero bodies, the three centres used in their statements are undefined.
- **N48a inherits the failure at zero bodies.** Its citation of N25a also does not cover all the hypotheses it attributes to that item.
- **N21f has a proof gap.** Its example establishes the failure of the implication on one disconnected open set. The general assertion needs the argument for an arbitrary disconnected open set.
- The wedge expansions, their signs, the polygon construction and the construction with prescribed centres all check out on their stated nonempty domains.
- No item derives the conservation axiom. N21d and N21e establish an equivalence conditional on N21c. N30e applies the conservation premise to specified outcomes.

## Audit conventions

Each block answers the four requested questions.

- **Form** answers question 1.
- **Truth** answers question 2. A dash means the item does not carry a MATHEMATICS label.
- **Sentence** answers question 3.
- **Uncarried** answers question 4.

The assessments of printed DIFFERENCE lines follow their respective groups.

A universal mathematical assertion that requires an undefined quantity in an expressly included case receives FALSE for its advertised scope. I distinguish that failure from an incorrect equality between defined quantities.

For the three restricted missing-information labels, I perform only the checks requested for those labels. I do not infer the contents of an unread source. Where an item identifies an external theorem, the verdict concerns the statement and proof printed here.

All calculations below are exact. Numbers identifying messages, dates, pages, source lines and theorem names are references, not calculated results.

## Preliminary premise and dependency audit

The author's setup includes the following statements.

**HINT — msg_1192**

> Also, we shouldn't have one body, or two bodies. It should always by N bodies.

**HINT — msg_1692**

> the total amount of energy of a closed system, every kind added in once, does not change; energy cannot be created or destroyed.

**HINT — msg_1435**

> This is for a collision of two particles. In nature, two particles often collide, which means this is OK.

The instructions for this check expressly establish the conservation premises as axioms. Their status is therefore settled for this audit.

| Premise or dependency | Status in this check | Reference and consequence |
|---|---|---|
| Every finite number of bodies, including zero | Stated setting | O3. Applies throughout unless an item explicitly restricts it. |
| Finite entry set, including the empty set | Stated setting | O4. Empty sums equal zero. |
| Real \(C\ne0\) in ordinary division | Stated setting | O5. The separately identified Lean convention also assigns a value at zero. |
| Complete amount constant in time | MODEL PREMISE | N4a, N32a, N33a. Taken as given. |
| Converted amount constant at every event | MODEL PREMISE | N17c. Taken as given. Requires a defined clock rate at every event. |
| Forces determined at the same moment | MODEL PREMISE | N20a. Taken as given. |
| Forces sum to zero | MODEL PREMISE | N21b. Taken as given. |
| \(p_i'=F_i\) | MODEL PREMISE, IMPORT | N21c, PR line 59. Required by N21d and N21e. |
| Conservation of specified readings at occurring outcomes | MODEL PREMISE | N30c. The formal interpretation is labelled UNTRACED in its source. |
| Every eligible roll at the specified input occurs | UNTRACED | N30b, N30e, section 10.2. Required to extend the premise to every eligible roll. |
| Product odds and the specified two-body filter | UNTRACED as reported | N22b, S22 DIFFERENCE. Required for that particular filter calculation. |
| Amounts fixed across options | Explicit hypothesis | N27a. Required by the centre and moment calculations. |
| Forces obtained by differentiating an amount | IMPORT | N21g. Required for interpreting its derivative identity as a statement about the forces. |
| Further external sources and formal proofs | Named or quoted only | Only their printed mathematical content can be checked here. |

No additional physical premise is needed for the finite-sum identities, real-number identities, wedge expansions or outcome calculations below.

### Section 0 checks affecting later items

- **O1.** The event space has \(1+3=4\) real coordinates. The relation between \(T\) and \(t\) is expressly missing.
- **O2.** The dimensions of the three factors are \(2^2-1=3\), \(3^2-1=8\) and \(1\). Their sum is \(3+8+1=12\). The stated dimension of the quotient additionally depends on \(H\). Its generators are named without their definitions, so the quotient dimension cannot be independently established from the message.
- **O3–O5.** The index set has cardinality \(N\), including zero. The energy-entry index set and the event space share the letter \(E\) in different type settings. Their meanings remain distinguishable.
- **O6.** The path integral, its domain of paths and its force along each path are underdefined. The displayed one-variable integral does not itself define work along arbitrary paths in three coordinates.
- **O8.** A radial limiting condition is printed. It does not define the general observer at infinite distance.
- **O10.** The declared partial domain of \(f\) conflicts with several later unrestricted evaluations unless the domain requirement is made part of those premises.
- **O12.** The two quantities sharing the notation \(\mathcal M\) have different stated hypotheses. No formal identification is printed.
- **O13.** The radial formula has a scalar output. The general \(g(p)\) has a linear-map output. The identification of the radial component with that scalar is absent.
- **O14.** The proposed momentum expression from MG carries its own UNTRACED status. It supplies no established dependence of \(p_i\) on the entries here.
- **O15–O16.** The outcome reading is mathematically defined. Its identification with the specified physical readings remains separate.
- **O17.** The wedge has \(d(d-1)/2\) independent components. This gives \(0\) in one coordinate, \(1\) in two coordinates and \(3\) in three coordinates. The three cross-product components correspond to the ordering \(23,31,12\). In a general vector space, a component formula requires a choice of coordinates.

# 1. A3's row

### N1a

1. **Form — YES.** The five items are identifiable by the printed cross-reference.
2. **Truth —** —
3. **Sentence — AGREES.** The clause identifies the five items collectively.
4. **Uncarried —** None within the naming clause.

### N1b

1. **Form —** The conjunction is identifiable. Its evaluation inherits the domain of N17c and the unspecified arrangement in N20a.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It asserts the joint holding of premises where S1 supplies a heading.
4. **Uncarried —** None of the heading. The historical grounds for joint adoption are documentary.

**DIFFERENCE — Partly right.** The row lists four quantities, namely one complete amount, momentum, charge and signed baryon number. My count is \(1+1+1+1=4\). Angular momentum is absent from the row. The line misses the distinction between naming the five items and asserting their conjunction. It also misses N1b's omission of N21c from that conjunction, although N7a includes it.

### N2a

1. **Form — YES.** O12 gives the amount before the forward reference to N11a.
2. **Truth —** —
3. **Sentence — AGREES.** The prose's collective quantity is identified with \(\mathcal M\).
4. **Uncarried —** None, given that identification.

**DIFFERENCE — Right.** The vocabulary issue is recorded. The identification additionally presupposes which entries constitute the arrangement.

### N3a

1. **Form —** A platform reading and its conversion are identifiable. The relation between a frame and an observer on a platform is missing. Evaluation requires \((T,x)\in D_f\).
2. **Truth —** —
3. **Sentence — M SAYS SOMETHING ELSE.** Each frame becomes each platform observer. The destination is specifically A.
4. **Uncarried —** The claim that every frame has the stated platform representation, and that every complete reading is available for conversion.

**DIFFERENCE — Partly right.** It records the missing frame identification and the use of \(f\). It misses the restriction to readings made at a place, the unspecified domain of \(f\), and the additional identification of the destination with A.

### N4a

1. **Form — YES.** O4, O5 and the time-indexed entry families give a finite sum at every \(T\). The premise does not require the same entry set at different moments.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It states equality across moments. It has no place argument.
4. **Uncarried —** “at every place”, supplied separately by N17c.

### N4b

1. **Form — YES.** Its fixed-set cases and its everywhere-empty case are defined.
2. **Truth — TRUE.**

   **Independent calculation**

   Put \(A(T)=\sum_{e\ne e_0}E_e(T)\). Then

   \[
   \sum_eE_e(T)=C^2K-A(T)+A(T)=C^2K.
   \]

   Hence

   \[
   \mathcal M(T)=\frac{C^2K}{C^2}=K.
   \]

   | Case | Document | My result |
   |---|---:|---:|
   | At least two entries | \(K\) | \(K\) |
   | One entry | \(E_e(T)/C^2\) | \(E_e(T)/C^2\) |
   | Empty set | \(0\) | \(0\) |

   The singleton equivalence follows because multiplication by \(1/C^2\) is injective.

   The stronger statement is that the fixed-set argument also works for one entry by taking the complementary sum to be empty.

   The construction applies to unrestricted real-valued entries. If an entry is separately required to be negative, an arbitrarily selected compensating value need not respect that requirement.

3. **Sentence — M SAYS MORE.** It establishes freedom to redistribute values while preserving the sum.
4. **Uncarried —** Spatial equality and a mechanism that produces any particular redistribution.

### N4c

1. **Form —** The reference is clear. Its universal evaluation requires \(D_f=\mathbb R\times\mathbb R^3\).
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It connects spatial equality to the particular product \(fm\) and to a specified amount.
4. **Uncarried —** A derivation that a frame's complete reading is the stated \(m\).

**DIFFERENCE — Partly right.** Its four observations about time indexing, changing entries, the time coordinate and the conversion are supported. It misses the following.

- A varying entry family that is empty at even one moment must have \(\mathcal M=0\) at every moment under N4a.
- An empty entry family at one moment does not require all later entry families to be empty.
- The equality of sums, once the values are supplied in common units, requires no evaluation of \(f\).
- N4b's unrestricted construction does not preserve an independently prescribed negative sign automatically.

### N5a

1. **Form — YES.** The cross-reference is identifiable.
2. **Truth —** —
3. **Sentence — AGREES.** It identifies item 4.
4. **Uncarried —** The actual equality of momenta is in N21d, conditional on N21b and N21c.

**DIFFERENCE — Right as a cross-reference.** The direct mathematics contains no clock rate. The sentence itself does not distinguish linear momentum from the additional moment calculation.

### N6a

1. **Form — YES.** A real-valued reading permits negative values.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** Permitting negative readings does not identify the signed baryon reading.
4. **Uncarried —** The actual reading assigned to charge and signed baryon number, including what determines the sign.

**DIFFERENCE — Incomplete.** The vocabulary observation is right. The missing identification of the readings is more substantial and appears later in N30l.

# 2. Head of the note

### N7a

1. **Form —** The conjunction is identifiable. N17c and N20a retain their respective domain and arrangement issues.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** A heading is expanded into a specific conjunction that includes A4.
4. **Uncarried —** The source attribution in the heading gives no formula of its own.

**DIFFERENCE — Partly right.** The printed messages distinguish temporal constancy from the later reading and place conditions. The line misses that N7a includes A4 in the definition while N1b lists the conservation premises without it. It also misses the separate contemporaneous-force premise N20a's role.

# 3. Item 1

### N8a

1. **Form — YES.**
2. **Truth —** —
3. **Sentence — AGREES.** It identifies the heading with the following mathematics.
4. **Uncarried —** None as a heading.

No DIFFERENCE line is printed. No additional discrepancy is needed for the heading itself.

### N9a

1. **Form —** The formal label set is defined, including \(N=0\). Which members of \(\mathcal U\) represent binding is not specified mathematically.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It adds finite indexing, mutually distinct labels and a negative binding value. The last also appears in S11.
4. **Uncarried —** An exhaustive correspondence between every actual energy and exactly one of these labels.

### N9b

1. **Form — YES.**
2. **Truth — TRUE.**

   The three disjoint label families have cardinalities \(N,N,|\mathcal U|\).

   \[
   |\mathcal E|=N+N+|\mathcal U|=2N+|\mathcal U|.
   \]

   | Inputs | Document | My result |
   |---|---:|---:|
   | General | \(2N+|\mathcal U|\) | \(2N+|\mathcal U|\) |
   | \(N=0,\ |\mathcal U|=0\) | \(0\) | \(0\) |
   | \(N=1,\ |\mathcal U|=0\) | \(2\) | \(2\) |

   The one-body labels are exactly \(\{R_1,K_1\}\). More generally, \(N=0\) gives \(|\mathcal E|=|\mathcal U|\), which need not be zero under N9a.

3. **Sentence — M SAYS MORE.** It derives the cardinality of the chosen entry representation.
4. **Uncarried —** Its cardinality does not establish exhaustiveness of the physical entry list.

### N9c

1. **Form — YES.** The question concerns the value of each entry.
2. **Truth —** —
3. **Sentence —** The quotation records missing information beyond S9's inventory.
4. **Uncarried —** No other item supplies the general potential-energy value described in the quotation.

### N9d

1. **Form — YES.** The missing set-selection information is identifiable.
2. **Truth —** —
3. **Sentence —** The statement records an unspecified part of the entry inventory.
4. **Uncarried —** No other item supplies \(\mathcal U\) as a function of an arbitrary arrangement.

**DIFFERENCE — Partly right.** It correctly distinguishes three named kinds and records the uncertainty about other forms. It misses the added finiteness, distinct-label assumption, the lack of a binding-label predicate, and the possibility of nonempty \(\mathcal U\) at \(N=0\).

### N10a

1. **Form — YES.** Set membership has no repeated occurrence of the same member.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** A set eliminates repeated identical labels. It does not eliminate two different labels representing the same energy.
4. **Uncarried —** Uniqueness of representation of each physical energy.

### N10b

1. **Form — YES.** The singled-out entry cases require \(e_1\in\mathcal E\), as their wording implies.
2. **Truth — TRUE.**

   \[
   \begin{aligned}
   \frac1{C^2}\sum_e\mu_eE_e-\mathcal M
   &=\frac1{C^2}\left(\sum_e\mu_eE_e-\sum_eE_e\right)\\
   &=\frac1{C^2}\sum_e(\mu_e-1)E_e.
   \end{aligned}
   \]

   | Multiplicity | Document | My result |
   |---|---:|---:|
   | Every entry once | \(0\) implicitly | \(0\) |
   | \(e_1\) twice | \(E_{e_1}/C^2\) | \((2-1)E_{e_1}/C^2=E_{e_1}/C^2\) |
   | \(e_1\) omitted | \(-E_{e_1}/C^2\) | \((0-1)E_{e_1}/C^2=-E_{e_1}/C^2\) |
   | Empty set | \(0\) | \(0-0=0\) |

   A single duplicated value is undetectable in the sum exactly when that value is zero. Multiple multiplicity errors can also cancel.

3. **Sentence — M SAYS MORE.** It computes the consequences of deviations from once-only addition.
4. **Uncarried —** The actual selection of one entry per physical energy.

### N10c

1. **Form — YES.** Ordinary real division has the printed restriction \(c\ne0\). The separate Lean convention is expressly identified.
2. **Truth — TRUE.**

   \[
   2G(E_1/c^2)/c^2=\frac{2GE_1}{c^4},
   \]

   with the same calculation for \(E_2,U_{12}\). Hence

   \[
   \frac{2GE_1+2GE_2+2GU_{12}}{c^4}
   =\frac{2G(E_1+E_2+U_{12})}{c^4}.
   \]

   | Quantity | Document | My result |
   |---|---:|---:|
   | Common factor | \(2G/c^4\) | \(2G/c^4\) |
   | Lean value at \(c=0\), left | \(0\) | \(0+0+0=0\) |
   | Lean value at \(c=0\), right | \(0\) | \(0\) |

   The identity extends to any finite number of terms by distributivity.

3. **Sentence — M SAYS LESS.** It proves a three-term identity and does not establish uniqueness of entry labels.
4. **Uncarried —** Which entries exist and whether each actual energy occurs once.

### N10d

1. **Form — YES.** The scalar types and the nonzero denominator are supplied.
2. **Truth — TRUE.**

   \[
   \begin{aligned}
   &\frac{E_1}{c^2}+\sigma_1+
   \frac{E_2}{c^2}+\sigma_2+
   \frac U{c^2}-\sigma_1-\sigma_2\\
   &=\frac{E_1+E_2+U}{c^2}
   +(\sigma_1-\sigma_1)+(\sigma_2-\sigma_2)\\
   &=\frac{E_1+E_2+U}{c^2}.
   \end{aligned}
   \]

   The document's residual is zero. My residual is \(0+0=0\). Neither \(G>0\) nor \(\mathcal M>0\) enters. The identity also holds under the stated Lean convention at \(c=0\).

3. **Sentence — M SAYS LESS.** Redistribution among three specified contributions preserves their sum. This does not establish the inventory.
4. **Uncarried —** Unique representation and the general arrangement's potential entries.

**DIFFERENCE — Partly right.** The two-body specialization, algebraic nature of the identities and extra factor are correctly identified. The line misses the distinction between uniqueness of labels and uniqueness of the energies represented. N12a establishes independence of normalized sharing, which is a different claim from completeness of the inventory.

### N11a

1. **Form — YES.**
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It gives the finite sum with \(C\ne0\). Its entry set is arbitrary.
4. **Uncarried —** The particular inventory and the binding sign come from N9a.

### N11b

1. **Form — YES under O5.** The signed measure has finite real values and \(C\ne0\).
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It introduces a measure description of entries.
4. **Uncarried —** The correspondence between individual physical energies and the measurable sets, including which sets represent binding.

### N11c

1. **Form — YES.**
2. **Truth — TRUE.**

   \[
   \mathcal E=\varnothing
   \quad\Longrightarrow\quad
   \mathcal M=\frac{\sum_{\varnothing}E_e}{C^2}
   =\frac0{C^2}=0.
   \]

   Document \(0\). My result \(0\).

   For \(N=0\) and no potential entry, N9b gives \(2(0)+0=0\) entries.

3. **Sentence — M SAYS MORE.** It derives the empty-set consequence.
4. **Uncarried —** The stronger assertion that zero bodies alone force zero amount is neither stated nor proved.

### N11d

1. **Form — YES.** Its setting is explicitly N11a's arbitrary finite family.
2. **Truth — TRUE.**

   Since \(C^2>0\),

   \[
   \operatorname{sign}(\mathcal M)
   =\operatorname{sign}\left(\sum_eE_e\right).
   \]

   For the proposed singleton,

   \[
   \mathcal M=\frac{yC^2}{C^2}=y.
   \]

   Document \(y\). My result \(y\), including \(y=0\).

   Even the N9a inventory permits every real total algebraically by taking one body, no potential entry, \(E_{R_1}=yC^2\) and \(E_{K_1}=0\). This stronger observation uses the absence of a sign restriction on those two entries in the supplied mathematics.

3. **Sentence — M SAYS MORE.** It establishes sign equivalence and the range of the sum.
4. **Uncarried —** No physical selection of a particular value of \(\mathcal M\).

**DIFFERENCE — Right with two omissions.** Its five observations are supported. An arbitrary signed measure need not represent a continuum of distinct physical entries. Also, a finite set in N11a does not by itself carry the inventory or sign restrictions of S11.

### N12a

1. **Form — YES with the division conventions distinguished.** The printed Lean scope permits any \(C\). The ordinary real expression uses O5. The symbols \(s,\mathcal E\) denote the same finite entry set in the proof.
2. **Truth — TRUE.**

   \[
   \begin{aligned}
   \sum_{j\in t}\mathcal M_j(\sigma)
   &=\frac1{C^2}\sum_{j\in t}\sum_{e\in\mathcal E}
       \sigma_{ej}E_e\\
   &=\frac1{C^2}\sum_{e\in\mathcal E}
       E_e\sum_{j\in t}\sigma_{ej}\\
   &=\frac1{C^2}\sum_{e\in\mathcal E}E_e
   =\mathcal M.
   \end{aligned}
   \]

   Repeating this for \(\sigma'\) gives equality of the two totals.

   For an assignment \(\pi\),

   \[
   \sum_{j\in t}[\pi(e)=j]=1.
   \]

   | Case | Document | My result |
   |---|---|---|
   | Empty entries, nonempty pieces | \(0\) | Each piece is \(0\), total \(0\) |
   | Nonempty entries, empty pieces | Hypothesis fails | \(0=1\) would be required |
   | Both empty | \(0=0\) | \(0=0\) |
   | Lean \(C=0\) | Allowed | Every amount is \(0\) |

   Nonnegative shares are unnecessary for this identity.

3. **Sentence — M SAYS SOMETHING ELSE.** It establishes invariance of the sum under sharing and assignment. It does not establish that an entry has no place.
4. **Uncarried —** A prohibition on assigning a place, the physical completeness of the entry set, and the conversion to A's units.

### N12b

1. **Form — YES under N11b and O5.** Finite-valued signed measures and measurable disjoint pieces are specified. The separate Lean convention covers \(C=0\).
2. **Truth — TRUE.**

   Countable additivity gives

   \[
   \sum_iE(A_i)
   =E\left(\bigcup_i A_i\right)
   =E(\alpha).
   \]

   Multiplication by the common scalar gives

   \[
   \sum_i\frac{E(A_i)}{C^2}=\frac{E(\alpha)}{C^2}.
   \]

   Document \(E(\alpha)/C^2\). My result \(E(\alpha)/C^2\).

   For the empty partition the union must be empty and \(E(\varnothing)=0\). Under the stated Lean zero-division convention both amounts are zero.

3. **Sentence — M SAYS MORE.** It handles measurable partitions and countably many pieces.
4. **Uncarried —** A physical identification of the pieces or the absence of an actual placement.

### N12c

1. **Form —** The evaluation requires \((T,x)\in D_f\). This condition is supplied in N15a, which is cited.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It specifies the conversion for a single local reading.
4. **Uncarried —** Conversion for an entry that lacks such a reading, and consistency among several readings of the same entry.

### N12d

1. **Form — YES.** The particular missing conversion is identifiable.
2. **Truth —** —
3. **Sentence —** It identifies a limitation of the conversion clause.
4. **Uncarried —** No other item specifies the clock rate for such an entry. N17c concerns a total and supplies no entry-level choice.

### N12e

1. **Form —** The quotation identifies the placement question.
2. **Truth —** —
3. **Sentence —** It records the stated absence of the placement information.
4. **Uncarried —** No other item supplies the placement named in the quotation.

**DIFFERENCE — Incorrect in its first identification.** N12a(iii) proves that the total is unchanged by assigning entries to pieces. It does not establish that no entry has a place.

For example, a singleton entry with a predetermined physical place still satisfies N12a(iii) for every mathematical assignment of that entry to pieces. The remaining observations about the conversion and the absence of \(f\) from the sharing identity are correct.

# 4. Item 2

### N13a

1. **Form — YES.**
2. **Truth —** —
3. **Sentence — AGREES.** It identifies the heading with S14–S15.
4. **Uncarried —** None as a heading.

No DIFFERENCE line is printed.

### N14a

1. **Form — YES as a real-valued reading.** No assignment of common units to an entire frame is defined.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** A platform observer's assigned number is specified.
4. **Uncarried —** Every frame, the construction of its units and the existence of readings for all energies.

### N14b

1. **Form —** The apparatus variables \(u,\tau,\omega_u,\omega_T\) and the relation of \(f_{\rm lab}\) to \(f\) are incompletely defined. The quotient \(E/\omega\) requires a nonzero denominator.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It introduces differential clock readings, frequency conversion and additional equalities.
4. **Uncarried —** The identification of the apparatus's units with the platform observer's units and of the units of \(T\) with A's units.

The quoted quotient requires particular attention. From \(E_T=fE_u\) and \(\omega_T=f\omega_u\),

\[
\frac{E_T}{\omega_T}
=\frac{fE_u}{f\omega_u}
=\frac{E_u}{\omega_u}
\]

requires \(f\ne0\) and \(\omega_u\ne0\). At \(f=0\), the left quotient becomes \(0/0\) in ordinary real arithmetic.

**DIFFERENCE — Incomplete.** It correctly identifies the extra apparatus source and the missing specification of units. It misses the zero-rate quotient, the undefined apparatus variables and the missing identification of the units of \(T\) with A's units.

### N15a

1. **Form — YES.** It explicitly restricts evaluations to \(D_f\).
2. **Truth —** —
3. **Sentence — AGREES on \(D_f\).** It gives the specified multiplication.
4. **Uncarried —** Global availability of \(f\), the construction of A and the physical basis for this conversion. The latter is taken as given here.

### N15b

1. **Form — YES.**
2. **Truth — TRUE.**

   Write \(r=f(T,x)\). Direct expansion gives

   \[
   r(E+E')=rE+rE',\qquad
   r(\lambda E)=\lambda(rE).
   \]

   Moreover,

   \[
   rE=rE'\iff r(E-E')=0
   \iff r=0\ \text{or}\ E=E'.
   \]

   | Rate | Document | My result |
   |---|---|---|
   | \(r=0\) | Every output \(0\) | \(0E=0\) for every real \(E\) |
   | \(r\ne0\) | One-to-one | One-to-one and onto \(\mathbb R\) |

   At a nonzero rate the inverse is multiplication by \(1/r\). Negative rates also give an invertible linear map.

3. **Sentence — M SAYS MORE.** It proves linearity, injectivity and the zero-rate consequence.
4. **Uncarried —** Which rates actually occur.

### N15c

1. **Form — YES.**
2. **Truth — TRUE.**

   \[
   f_xE_x=f_yE_y
   \iff E_x=\frac{f_y}{f_x}E_y,\qquad f_x\ne0.
   \]

   Document \(f_yE_y/f_x\). My result \(f_yE_y/f_x\).

   - \(f_y=0\) gives \(E_x=0\).
   - \(x=y\) gives \(E_x=E_y\), since \(f_x\ne0\).
   - If both rates are zero the initial converted equality holds for arbitrary readings. That case lies outside the stated hypothesis.

   The converse is also true under the stated hypothesis.

3. **Sentence — M SAYS MORE.** It derives a relation between two local readings.
4. **Uncarried —** That two local readings of a given energy actually have equal converted values.

### N15d

1. **Form — YES.** The domain question is precise.
2. **Truth —** —
3. **Sentence —** It records the missing general domain information.
4. **Uncarried —** N17c does require \(f\) at every event. Thus the unqualified missing-domain claim fails for the conjunction containing N17c. The domain of item 2 considered alone remains unspecified.

### N15e

1. **Form — YES.**
2. **Truth —** —
3. **Sentence —** It records the absence of an unconditional sign.
4. **Uncarried —** No other item fixes a universal sign of \(f\). N17d excludes zero at the specified nonzero amount and leaves the two possible nonzero signs.

**DIFFERENCE — Mostly right.** The five observations are supported by the printed material. The moving-observer statement is named without a derivation. The line misses that N17c requires a total domain even when \(\mathcal M=0\), and that N15c's converse holds.

# 5. Item 3

### N16a

1. **Form — YES.**
2. **Truth —** —
3. **Sentence — AGREES.** It identifies the heading with S17–S18.
4. **Uncarried —** None as a heading.

No DIFFERENCE line is printed.

### N17a

1. **Form —** The stated \(D\subseteq\mathbb R\times\mathbb R^3\) need not be a subset of \(D_f\). In that case \(f(p)m(p)\) is undefined for some \(p\in D\).
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It gives a condition on a potentially smaller domain and omits the relation to \(\Lambda\).
4. **Uncarried —** Every moment and place unless \(D\) is the full event space, and the acceleration clause.

### N17b

1. **Form — YES with O13's types.** If the restricted \(m\) of N17a is used, its domain is exactly the set on which it is evaluated.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It supplies the acceleration relation alone.
4. **Uncarried —** Equality of converted amounts and recoverability of an amount from the acceleration.

### N17c

1. **Form —** It requires a total \(f\) and a total \(m\). O10 admits partial \(f\). The premise itself requires resolution of that domain issue.
2. **Truth —** —
3. **Sentence — AGREES.** It asserts the specified product equality and the acceleration relation at every event.
4. **Uncarried —** The independent identification of the supplied total with an observer's complete reading, and uniqueness of \(m\) from \(\Lambda\) and \(g\) alone.

### N17d

1. **Form — YES wherever N17a is evaluable.**
2. **Truth — TRUE.**

   If \(f(p)=0\), then \(f(p)m(p)=0\). If \(m(p)=0\), the same equality follows. Either conflicts with \(\mathcal M\ne0\).

   Document nonzero factors. My result nonzero factors at every \(p\in D\). For \(D=\varnothing\), the universal conclusion holds vacuously.

3. **Sentence — M SAYS MORE.** It derives the nonzero-factor consequence.
4. **Uncarried —** Positivity of either factor. The mathematics requires no such positivity.

### N17e

1. **Form — YES wherever N17a is evaluable.**
2. **Truth — TRUE.**

   \[
   f(p)m(p)=0\iff f(p)=0\ \text{or}\ m(p)=0.
   \]

   | \(f(p)\) | \(m(p)\) | Document's product condition | My result |
   |---|---|---|---|
   | \(0\) | \(0\) | Holds | \(0\) |
   | \(0\) | Nonzero | Holds | \(0\) |
   | Nonzero | \(0\) | Holds | \(0\) |
   | Nonzero | Nonzero | Fails | Nonzero |

   The alternatives may differ from point to point. The empty-domain case holds.

3. **Sentence — M SAYS MORE.** It gives the exact zero-amount alternatives.
4. **Uncarried —** Any determination of \(m(p)\) where both the total and the rate vanish.

### N17f

1. **Form — YES on the evaluable domain.** The empty case uses pairwise equality, as expressed in the first sentence.
2. **Truth — TRUE.**

   For any \(p,q\in D\),

   \[
   f(p)m(p)=\mathcal M=f(q)m(q).
   \]

   Conversely, for a nonempty domain, fixing \(p_0\in D\) gives the common value \(f(p_0)m(p_0)\). Choosing \(\mathcal M\) equal to that value yields the condition. On an empty domain both universal equalities hold for every prescribed \(\mathcal M\).

   The distinction in the concluding sentence is exact for nonempty domains with a prescribed total. For example, constant product \(1\) and prescribed \(\mathcal M=0\) satisfy pairwise equality and fail the specified-total equality.

   On an empty domain there is no strict difference in strength.

3. **Sentence — M SAYS MORE.** It distinguishes constancy from equality to a particular independently specified value.
4. **Uncarried —** The identification with the entry sum when only constancy is known.

### N17g

1. **Form — YES.** O13 supplies the map types. The concluding claim concerns a fixed \(p\) and a fixed reading \(g(p)\).
2. **Truth — FALSE.**

   **Part (i) is true.** The condition on \(fm\) contains neither \(\Lambda\) nor \(g\).

   **Part (ii) is true.** Empty, singleton and multiple-element inverse images are possible. Injectivity is equivalent to every inverse image containing at most one element.

   **The concluding sentence is false.** A function can be noninjective and still have exactly one preimage of a particular value.

   **Counterexample class.** For any nonzero linear map \(\ell:\mathbb R^3\to\mathbb R\) and any \(a_0\in\mathbb R\), take

   \[
   \Lambda(p)(a)=(a-a_0)^2\ell,\qquad g(p)=0.
   \]

   Then

   \[
   \Lambda(p)(a)=g(p)\iff a=a_0.
   \]

   Yet for every \(t\ne0\),

   \[
   \Lambda(p)(a_0+t)=\Lambda(p)(a_0-t).
   \]

   **Smallest concrete instance.** One event, \(a_0=0\), \(\ell(v)=v_1\), \(g(p)=0\). The unique amount is \(0\), while \(1\) and \(-1\) give the same nonzero map.

   This instance also permits \(f(p)=1\), \(m(p)=0\), \(\mathcal M=0\), so it satisfies the product equality.

   There is a second distinction. Even an injective \(\Lambda(p)\) need not admit a preimage of an arbitrary \(g(p)\). Existence follows when the relation N17b already holds.

3. **Sentence — M SAYS MORE.** It adds an incorrect necessity claim concerning injectivity. S17 assumes no particular functional form.
4. **Uncarried —** An inference from a given acceleration to an amount without checking its particular inverse image. The full premise may separately determine \(m\) through \(fm=\mathcal M\).

**DIFFERENCE — Partly incorrect.** The observations about the two amounts, platform observers, zero rates and unrestricted form are supported. The repeated uniqueness claim inherited from N17g is false. The count of four occurrences of the flagged source word in S17 is correct. The acceleration relation itself needs no \(f\), so the statement that every part of S17 needs \(f\) is too broad.

### N18a

1. **Form — YES.** Its own hypotheses give total real functions and nonzero \(f\) on \(D\).
2. **Truth — TRUE.**

   \[
   f(p)m(p)=\mathcal M
   \iff m(p)=\frac{\mathcal M}{f(p)}.
   \]

   Each direction follows by multiplication or division by a nonzero number.

   | Case | Document | My result |
   |---|---|---|
   | \(\mathcal M=0,\ f(p)\ne0\) | Covered by extension | \(m(p)=0\) |
   | \(\mathcal M<0,\ f(p)\ne0\) | Covered by extension | Same equivalence |
   | \(D=\varnothing\) | Both hold | Both hold |

   No assumption on \(G,c\), the sign of \(\mathcal M\), or \(\Lambda\) enters the algebra.

3. **Sentence — AGREES.** It proves the indicated division equivalence.
4. **Uncarried —** The source's allocation of dependencies to other named theorems cannot be checked from their names alone.

**DIFFERENCE — Right on the printed theorem.** The absence of the acceleration relation from this equivalence is directly checkable. The exclusive use attributed to the other external theorem is named only.

# 6. Item 4

### N19a

1. **Form — YES.** The empty vector sum has the value \(0\in\mathbb R^3\).
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It specifies a vector sum and equality between arbitrary real moments.
4. **Uncarried —** The dependence of each body's momentum on the arrangement or its energies.

**DIFFERENCE — Right but incomplete.** N21d gives the equality under its premises. The choice of continuous real time and three coordinates is additional to the heading.

### N20a

1. **Form —** The state space of \(Z\), the domains of \(\Phi_i\), the relevant places and the relevant amounts are unspecified. The functional-dependence claim can still be understood abstractly.
2. **Truth —** —
3. **Sentence — M SAYS SOMETHING ELSE.** Dependence only on a current state does not require a nonzero change in response to every current change.
4. **Uncarried —** Which changes produce a response, its nonzero size and the claimed immediate change of any quantity other than the force.

An immediate mathematical consequence of the printed functional dependence is

\[
Z(T_1)=Z(T_2)\Longrightarrow F_i(T_1)=F_i(T_2).
\]

Conversely, that equality permits a well-defined \(\Phi_i\) on the range of \(Z\). A constant force function meets the printed dependence claim.

### N20b

1. **Form — YES.** The missing state and map information is identifiable.
2. **Truth —** —
3. **Sentence —** It records the absent functional specification.
4. **Uncarried —** No other item gives the general \(\Phi_i\) or fully specifies \(Z\). N21g supplies an identity for a differentiated scalar function under additional hypotheses.

### N20c

1. **Form — YES.**
2. **Truth — TRUE.**

   \[
   Y(T)-Y_0=([T\ge T_1]-[T\ge T_2])d.
   \]

   | Case | Document | My result |
   |---|---|---|
   | \(T_1=T_2\) | \(Y_0\) | \(Y_0+(1-1)d=Y_0\) after the common time |
   | \(T_1<T_2\), at \(T_1\) | \(Y_0+d\) | \(Y_0+(1-0)d=Y_0+d\) |
   | \(T_2<T_1\), at \(T_2\) | \(Y_0-d\) | \(Y_0+(0-1)d=Y_0-d\) |
   | \(d=0\) | \(Y_0\) always | \(Y_0\) always |

   The result holds in every real vector space admitting the specified nonzero \(d\). In the zero-dimensional space that hypothesis is impossible.

3. **Sentence — M SAYS LESS.** It establishes the timing requirement for exactly two opposite, nonzero step changes.
4. **Uncarried —** A general implication concerning arbitrary changes, arbitrary numbers of contributions or the force maps of N20a.

### N20d

1. **Form — YES.** The question concerning the shared coordinate across separated bodies is identifiable.
2. **Truth —** —
3. **Sentence —** The quoted status remains distinct from the existence of a real time coordinate.
4. **Uncarried —** No other item mathematically identifies whose time \(T\) is. O9 reports statements about a shared clock without supplying that identification.

**DIFFERENCE — Incomplete.** The source status and the extra instrument claim are correctly recorded. It misses the difference between functional dependence, a guaranteed immediate response and the special two-change calculation. The named proofs are unavailable here.

### N21a

1. **Form — YES.** At \(N=0\) the family is empty.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It gives the types of the forces.
4. **Uncarried —** Same-moment dependence, zero sum and the momentum conclusion.

### N21b

1. **Form — YES.**
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It supplies the force-sum premise alone.
4. **Uncarried —** Functional dependence and the derivative relation.

At \(N=0\), the premise reads \(0=0\). At \(N=1\), it reads \(F_1(T)=0\) for every \(T\).

### N21c

1. **Form — YES.** The independent variable is real and the momentum functions have vector values.
2. **Truth —** —
3. **Sentence — AGREES with its A4 clause.** It makes differentiability explicit.
4. **Uncarried —** The physical identification of \(p_i\) from other variables. The printed IMPORT status is applicable.

### N21d

1. **Form — YES.**
2. **Truth — TRUE.**

   For finite \(N\),

   \[
   P'(T)
   =\left(\sum_{i=1}^Np_i\right)'(T)
   =\sum_{i=1}^Np_i'(T)
   =\sum_{i=1}^NF_i(T)=0.
   \]

   For any coordinate \(r\), and \(T_1<T_2\), the mean value theorem gives a point \(s_r\in(T_1,T_2)\) such that

   \[
   P_r(T_2)-P_r(T_1)
   =(T_2-T_1)P_r'(s_r)=0.
   \]

   Equality also holds at equal moments and under reversed order.

   | Bodies | Document | My result |
   |---|---|---|
   | \(0\) | \(P=0\) | Empty sum \(0\) |
   | \(1\) | \(F_1=0,\ p_1\) constant | \(p_1'=0\), hence constant |
   | Arbitrary finite \(N\) | \(P(T_1)=P(T_2)\) | \(P(T_2)-P(T_1)=0\) |

   The argument works in any finite number of coordinates. It uses N21b and N21c. N20a is unnecessary for this implication.

3. **Sentence — AGREES with the momentum consequence.**
4. **Uncarried —** The derivation of the contemporaneous dependence or the zero-force-sum premise. Neither is claimed by this proof.

### N21e

1. **Form — YES.**
2. **Truth — TRUE.**

   Constant \(P\) gives \(P'=0\). Therefore

   \[
   \sum_iF_i(T)=\sum_ip_i'(T)=P'(T)=0.
   \]

   The calculation is exact for zero, one and arbitrary finite \(N\).

   N21d and N21e give a genuine equivalence under N21c. The converse does not use N20a.

3. **Sentence — M SAYS MORE.** S21 states the forward direction. This item establishes the converse.
4. **Uncarried —** No determination of when or how individual forces depend on the arrangement.

### N21f

1. **Form —** Differentiation on a restricted time domain needs the convention that an isolated point carries no uniquely defined derivative from values on that domain alone.
2. **Truth — TRUE BUT THE PROOF HAS A GAP.**

   **Recomputation of the printed example**

   \[
   \mathcal T=(0,1)\cup(2,3),\qquad N=1.
   \]

   Take \(w=(1,0,0)\).

   | Quantity | Document | My result |
   |---|---|---|
   | \(P(1/2)\) | \(0\) | \((0,0,0)\) |
   | \(P(5/2)\) | \(w\) | \((1,0,0)\) |
   | \(P'(T)\) on either interval | \(0\) | \((0,0,0)\) |
   | \(\sum F_i(T)\) | \(0\) | \(F_1(T)=(0,0,0)\) |
   | Difference of totals | Nonzero | \(w-0=(1,0,0)\) |

   **Gap.** A single example establishes failure in the class of disconnected domains. The printed first assertion concerns every open set that is not an interval.

   The general argument is available. Such a set has points \(a<b\) in it and a point \(c\in(a,b)\) outside it. Assign constant momentum \(0\) on the part below \(c\) and a fixed \(w\ne0\) on the part above \(c\). Every point has a neighbourhood within its own part. Thus the derivative is zero everywhere on the domain and the two constants differ.

   At an isolated point, a punctured-neighbourhood limit has no uniquely determined value. Under a convention permitting vacuous limit inequalities, every candidate meets those inequalities. This is why the printed claim about nonexistence of a limit needs precision.

   With \(N=0\) fixed, \(P=0\) on every time set. The nonimplication concerns the class allowing at least one body.

3. **Sentence — M SAYS MORE.** It investigates changes to the printed time setting.
4. **Uncarried —** A determination of which time set the physical moments actually occupy.

### N21g

1. **Form — YES.** The derivative is a linear map from the finite product of position spaces to \(\mathbb R\).
2. **Truth — TRUE.**

   Put \(U=(u,\ldots,u)\) and let \(U_i\) have \(u\) in position \(i\) alone.

   \[
   U=\sum_iU_i.
   \]

   By shift invariance,

   \[
   \left.\frac{d}{dt}B(P+tU)\right|_{t=0}=0.
   \]

   By differentiability and linearity,

   \[
   0=B'(U)=B'\left(\sum_iU_i\right)=\sum_iB'(U_i).
   \]

   Thus

   \[
   \sum_i-c^2B'(U_i)=-c^2(0)=0.
   \]

   Document \(0\). My result \(0\). For zero bodies the sum is empty. For one body the entire derivative vanishes. At \(c=0\) the final identity holds directly.

3. **Sentence — M SAYS SOMETHING ELSE.** It proves a scalar directional identity for a shift-invariant differentiable quantity.
4. **Uncarried —** Identification of those directional values with the components of the specified body forces, and the contemporaneous arrangement dependence.

**DIFFERENCE — Mostly right.** Its seven points are supported or correctly marked as unread. It misses the following.

- N21d and N21e require no contemporaneous-force hypothesis.
- The converse is stronger than S21.
- N21f needs the general disconnected-domain argument.
- N21g yields scalar evaluations for every \(u\). An additional identification is needed to obtain the body-force vectors of S21.
- The derivative identity does not derive the conservation premise adopted in N21b.

### N22a

1. **Form —** The unrestricted definitions require \(\rho\ne0\) for \(x_{\rm ov}\) and \(\sum P_0g\ne0\) for \(P_1\). Neither follows from the two displayed normalizations alone. O17 supplies the intended restriction \(0<\rho<1\), and N22b supplies the particular filter. Nonnegativity of the functions called odds is absent from the printed type and normalization.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It introduces a two-body product model, an index-based filter and a precise moment of shifts.
4. **Uncarried —** Identity between coincident physical places and equal option indices, applicability of the filter to the named process, and the relation of these shifts to the moment of actual momentum.

Two equal physical places can have distinct indices if \(x\) is not injective. A filter based on \(i=j\) then differs from one based on \(x_i=x_j\).

### N22b

1. **Form — YES.** Its filter and strict bounds on \(\rho\) resolve both division issues.
2. **Truth — TRUE.**

   **Normalization**

   \[
   \begin{aligned}
   \sum_{i,j}P_0(i,j)g(i,j)
   &=\sum_{i,j}p_A(i)p_B(j)-\sum_ip_A(i)p_B(i)\\
   &=\left(\sum_ip_A(i)\right)\left(\sum_jp_B(j)\right)-\rho\\
   &=1\cdot1-\rho=1-\rho.
   \end{aligned}
   \]

   **Body A**

   \[
   \begin{aligned}
   \sum_{i,j}P_0(i,j)g(i,j)x_i
   &=\sum_ip_A(i)x_i\sum_jp_B(j)-\sum_ip_A(i)p_B(i)x_i\\
   &=\bar x_A-\rho x_{\rm ov}.
   \end{aligned}
   \]

   Therefore

   \[
   \begin{aligned}
   \bar x_A^1-\bar x_A
   &=\frac{\bar x_A-\rho x_{\rm ov}-(1-\rho)\bar x_A}{1-\rho}\\
   &=\frac{\rho(\bar x_A-x_{\rm ov})}{1-\rho}\\
   &=-k(x_{\rm ov}-\bar x_A).
   \end{aligned}
   \]

   **Body B**

   \[
   \sum_{i,j}P_0(i,j)g(i,j)x_j
   =\bar x_B-\rho x_{\rm ov},
   \]

   and hence

   \[
   \bar x_B^1-\bar x_B=-k(x_{\rm ov}-\bar x_B).
   \]

   | Quantity | Document | My result |
   |---|---|---|
   | Passing share | \(1-\rho\) | \(1-\rho\) |
   | Numerator A | \(\bar x_A-\rho x_{\rm ov}\) | \(\bar x_A-\rho x_{\rm ov}\) |
   | Numerator B | \(\bar x_B-\rho x_{\rm ov}\) | \(\bar x_B-\rho x_{\rm ov}\) |
   | Shift A | \(-k(x_{\rm ov}-\bar x_A)\) | Same |
   | Shift B | \(-k(x_{\rm ov}-\bar x_B)\) | Same |

   **Independent exact instance.** Take two places \(0,e_1\) and both distributions \((1/3,2/3)\).

   \[
   \rho=\frac19+\frac49=\frac59,\qquad
   k=\frac{5/9}{4/9}=\frac54.
   \]

   \[
   \bar x_A=\bar x_B=\frac23e_1,\qquad
   x_{\rm ov}=\frac{4/9}{5/9}e_1=\frac45e_1.
   \]

   The two surviving options have equal conditional shares \(1/2\), giving

   \[
   \bar x_A^1=\bar x_B^1=\frac12e_1.
   \]

   Direct shift \(1/2-2/3=-1/6\). Printed formula evaluated independently gives

   \[
   -\frac54\left(\frac45-\frac23\right)
   =-\frac54\frac2{15}=-\frac16.
   \]

   Equal places give zero shifts. The proof also holds in one coordinate.

3. **Sentence — M SAYS LESS.** This is the shift calculation used by the one-condition result.
4. **Uncarried —** The centre and moment equivalence, supplied by N22c.

### N22c

1. **Form — YES.** The setting has three coordinates, positive amounts and \(0<\rho<1\).
2. **Truth — TRUE.**

   Write \(W=E_A+E_B\).

   **Centre calculation**

   \[
   \begin{aligned}
   E_A\Delta_A+E_B\Delta_B
   &=-k[E_A(x_{\rm ov}-\bar x_A)+E_B(x_{\rm ov}-\bar x_B)]\\
   &=-k[Wx_{\rm ov}-(E_A\bar x_A+E_B\bar x_B)]\\
   &=-kW(x_{\rm ov}-X_0).
   \end{aligned}
   \]

   Division by \(W\ne0\) gives

   \[
   X_1-X_0=-k(x_{\rm ov}-X_0).
   \]

   **Moment calculation**

   Put \(r_a=\bar x_a-O\) and \(s=x_{\rm ov}-O\). Then

   \[
   \begin{aligned}
   r_a\times\Delta_a
   &=-kr_a\times(s-r_a)\\
   &=-kr_a\times s+kr_a\times r_a\\
   &=-kr_a\times s.
   \end{aligned}
   \]

   Consequently,

   \[
   \begin{aligned}
   M(O)
   &=-k[E_A(\bar x_A-O)+E_B(\bar x_B-O)]\times(x_{\rm ov}-O)\\
   &=-kW(X_0-O)\times(x_{\rm ov}-O).
   \end{aligned}
   \]

   At \(x_{\rm ov}=X_0\), this is zero for every \(O\).

   Otherwise let \(v=x_{\rm ov}-X_0\ne0\), select \(e\) independent of \(v\), and set \(O=X_0-e\). Then

   \[
   (X_0-O)\times(x_{\rm ov}-O)
   =e\times(v+e)=e\times v\ne0.
   \]

   All signs and factors agree with the document.

   Using the preceding exact instance with \(E_A=E_B=1\) and \(O=e_2\),

   \[
   X_1-X_0=-\frac16e_1,
   \]

   and

   \[
   M(e_2)
   =-\frac54(2)
   \left(\frac45-\frac23\right)e_3
   =-\frac13e_3.
   \]

   Both conditions fail together, as stated.

   The stronger algebraic result permits any real amounts with \(W\ne0\). In one coordinate the all-origin moment condition is automatic, so the separate equivalence of that condition with centre preservation does not extend to one coordinate.

3. **Sentence — AGREES in the specified two-body setting.**
4. **Uncarried —** Application beyond the printed filter and the identification of the moment of shifts with conserved angular momentum of moving bodies.

### N22d

1. **Form — YES.** The offset and acceleration are distinct types of quantity.
2. **Truth —** —
3. **Sentence —** It records a missing connection.
4. **Uncarried —** No other item fixes the step from the calculated offset to an acceleration.

**DIFFERENCE — Mostly right.** The two-body setting, product assumption, absence of motion and source labels are correctly identified. It misses the distinction between index equality and place equality, the denominator issues in N22a and the fact that the displayed moment is expressly a moment of shifts. The proof needs only a nonzero total weight in place of separate positivity.

### N23a

1. **Form — YES through its explicit reference to N22c.**
2. **Truth — TRUE.** N22c proves

   \[
   X_1=X_0\iff x_{\rm ov}=X_0
   \iff \forall O,\ M(O)=0.
   \]

   The single common condition is exactly one vector equality. The number of bodies is explicitly two.

3. **Sentence — M SAYS LESS.** It supplies the centre and shift-moment versions of the two named notions.
4. **Uncarried —** Linear momentum of moving bodies, angular momentum of moving bodies and any spin contribution.

**DIFFERENCE — Incorrect in one generalization.** The extension to joint odds with coincident removed places is established by N27d. N27e and N28c establish that the extra condition is independent in specified classes. They do not establish that it is needed independently for every arrangement having an apart removed option or for every particular arrangement with \(N\ge3\).

For example, common centres give \(S=0\) identically even for \(N\ge3\). Two bodies with apart removed places can also have \(m_A-m_B\) parallel to \(\bar x_A-\bar x_B\), giving \(S=0\).

### N24a

1. **Form —** The quotation identifies the condition \(x_{\rm ov}=X_0\).
2. **Truth —** —
3. **Sentence — AGREES.**
4. **Uncarried —** No other item states what gives that condition in the sense of the quoted question.

**DIFFERENCE — Right.**

### N25a

1. **Form — YES for the hypotheses printed in N22b and N22c.**
2. **Truth — TRUE.** The ten listed hypotheses can be counted directly.

   \[
   2\text{ normalizations}
   +1\text{ product}
   +2\text{ filter restrictions}
   +1\text{ conditional distribution}
   +2\text{ bounds on }\rho
   +2\text{ amount inequalities}
   =10.
   \]

   Document \(10\) named hypotheses. My count \(10\).

   None explicitly states preservation of the centre, the shift moment, an energy total through a change, or N21c. The conditional distribution does entail normalization after filtering:

   \[
   \sum P_1=\frac{\sum P_0g}{\sum P_0g}=1.
   \]

   Thus the literal inspection claim is correct. A stronger reading denying even preservation of normalized total probability would fail.

   The external ledger and Lean theorem were not supplied in full. Their complete inventories cannot be independently checked.

3. **Sentence — M SAYS SOMETHING ELSE.** The sentence states an aim. The mathematics inspects hypotheses of a particular conditional theorem.
4. **Uncarried —** The derivation of momentum from the two named objects.

**DIFFERENCE — Right with a scope limitation.** The inspection concerns the one-condition theorem only. It does not inspect all of the later general hypotheses.

### N26a

1. **Form — YES as a source location.**
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It gives the location of a result.
4. **Uncarried —** The full statement of that external result and its complete hypothesis list. Only fragments are quoted elsewhere.

No DIFFERENCE line is printed. The distinction between locating the result and checking its contents is missing.

### N27a

1. **Form — NO for \(N=0\).** The fixed positive amounts give

   \[
   W=\sum_{a=1}^N\mathcal E_a.
   \]

   At \(N=0\), \(W=0\). The numerators defining \(X_0,X_R,X_1\) are also zero. All three centres then contain \(0/0\). The expressions using those centres inherit the defect.

   The strict condition \(0<\rho<1\) ensures that the other denominators are nonzero. It also excludes an empty option set. The printed odds are real and normalized without an explicit nonnegativity condition.

2. **Truth —** —
3. **Sentence — M SAYS MORE.** It generalizes the two-body class to arbitrary finite bodies and arbitrary removed subsets, with fixed positive amounts.
4. **Uncarried —** The correspondence between a physical collision and the specified option restriction, and the full history interpretation.

### N27b

1. **Form — YES.** The shift and removed mean require no division by the number of bodies or their total amount. With zero bodies the statement for every body is vacuous.
2. **Truth — TRUE.**

   \[
   \sum_oP_0(o)g(o)=\sum_{o\notin R}P_0(o)=1-\rho.
   \]

   \[
   \begin{aligned}
   \sum_oP_0(o)g(o)x_a(o)
   &=\sum_oP_0(o)x_a(o)-\sum_{o\in R}P_0(o)x_a(o)\\
   &=\bar x_a-\rho m_a.
   \end{aligned}
   \]

   Thus

   \[
   \begin{aligned}
   \Delta_a
   &=\frac{\bar x_a-\rho m_a}{1-\rho}-\bar x_a\\
   &=\frac{\bar x_a-\rho m_a-\bar x_a+\rho\bar x_a}{1-\rho}\\
   &=\frac{\rho(\bar x_a-m_a)}{1-\rho}
   =-k(m_a-\bar x_a).
   \end{aligned}
   \]

   Document and recomputation agree at all four steps.

   Equal removed and initial means give \(\Delta_a=0\). The identity holds in every dimension and requires no product assumption.

3. **Sentence — M SAYS MORE.** It proves a general shift identity for any joint distribution meeting the stated filter hypotheses.
4. **Uncarried —** The simultaneous preservation claim is separate.

### N27c

1. **Form — NO at \(N=0\).** The positive total used in the proof does not follow from the stated setting when the body family is empty.
2. **Truth — FALSE over the advertised setting.**

   **Counterexample class.** Every zero-body arrangement with a normalized finite option set and \(0<\rho<1\) has \(W=0\), making the claimed centre expressions undefined.

   **Smallest concrete instance.** Take \(N=0\), one coordinate, two option labels \(r,s\), \(P_0(r)=P_0(s)=1/2\), \(R=\{r\}\). Then

   \[
   \rho=\frac12,\qquad k=1,\qquad W=0.
   \]

   All three centre numerators are zero. The claimed division is \(0/0\).

   **Full recomputation for every \(N\ge1\)**

   Write \(W=\sum_a\mathcal E_a>0\). Then

   \[
   \begin{aligned}
   \sum_a\mathcal E_a\Delta_a
   &=-k\sum_a\mathcal E_a(m_a-\bar x_a)\\
   &=-k(WX_R-WX_0)\\
   &=-kW(X_R-X_0).
   \end{aligned}
   \]

   Consequently,

   \[
   X_1-X_0=-k(X_R-X_0).
   \]

   This agrees exactly with the document.

   For the wedge calculation, put

   \[
   r_a=\bar x_a-X_0,\quad
   s_a=m_a-X_0,\quad
   h=X_0-O.
   \]

   First,

   \[
   \begin{aligned}
   (\bar x_a-O)\wedge\Delta_a
   &=-k(\bar x_a-O)\wedge(m_a-\bar x_a)\\
   &=-k(\bar x_a-O)\wedge
      [(m_a-O)-(\bar x_a-O)]\\
   &=-k(\bar x_a-O)\wedge(m_a-O).
   \end{aligned}
   \]

   Next,

   \[
   \begin{aligned}
   (r_a+h)\wedge(s_a+h)
   &=r_a\wedge s_a+r_a\wedge h+h\wedge s_a+h\wedge h\\
   &=r_a\wedge s_a+r_a\wedge h+h\wedge s_a.
   \end{aligned}
   \]

   The four weighted terms are exactly

   | Term | Document | My result |
   |---|---|---|
   | First | \(S\) | \(S\) |
   | Second | \(0\) | \((WX_0-WX_0)\wedge h=0\) |
   | Third | \(h\wedge W(X_R-X_0)\) | \(h\wedge(WX_R-WX_0)\) |
   | Fourth | \(0\) | \(Wh\wedge h=0\) |

   Hence

   \[
   M(O)=-k\left[S+W(X_0-O)\wedge(X_R-X_0)\right].
   \]

   Every sign and factor is correct for positive \(N\).

   For \(N=1\), \(X_0=\bar x_1\), \(X_R=m_1\), \(S=0\). For one coordinate all wedges vanish while the centre-shift identity remains exact.

3. **Sentence — M SAYS MORE.** It establishes general centre and moment identities beyond the collision class.
4. **Uncarried —** A defined centre in the zero-body case and the physical identification of the filter.

### N27d

1. **Form — YES.** Two positive amounts guarantee a nonzero denominator.
2. **Truth — TRUE.**

   Write \(A=\mathcal E_A\), \(B=\mathcal E_B\), \(W=A+B\).

   \[
   A(\bar x_A-X_0)+B(\bar x_B-X_0)=0.
   \]

   In particular,

   \[
   B(\bar x_B-X_0)=-A(\bar x_A-X_0).
   \]

   Expand \(S\):

   \[
   \begin{aligned}
   S
   &=\sum_a\mathcal E_a(\bar x_a-X_0)\wedge m_a\\
   &\quad-\left(\sum_a\mathcal E_a(\bar x_a-X_0)\right)\wedge X_0\\
   &=A(\bar x_A-X_0)\wedge m_A
     -A(\bar x_A-X_0)\wedge m_B\\
   &=A(\bar x_A-X_0)\wedge(m_A-m_B).
   \end{aligned}
   \]

   The document's expression is exact.

   On coincident removed options,

   \[
   m_A-m_B=
   \frac1\rho\sum_{o\in R}P_0(o)(x_A(o)-x_B(o))=0.
   \]

   Hence \(S=0\) and

   \[
   M(O)=-kW(X_0-O)\wedge(X_R-X_0).
   \]

   For \(d\ge2\), a nonzero \(X_R-X_0\) admits an independent vector \(X_0-O\), giving a nonzero wedge. In \(d=1\), the moment vanishes for every origin.

   Equal initial centres also force \(S=0\), even when some removed places differ.

   **Stronger result.** Equality \(m_A=m_B\) suffices. Option-by-option coincidence is unnecessary for that implication.

3. **Sentence — AGREES in the stated collision class for the joint preservation claim.** It additionally distinguishes the separate equivalences by dimension.
4. **Uncarried —** That actual collisions always satisfy the specified removed-option condition.

### N27e

1. **Form — YES.** The positive amounts and strict bounds on \(\rho\) make all divisions valid.
2. **Truth — TRUE.**

   Let \(v=\bar x_A-\bar x_B\ne0\). Choose \(u\) independent of \(v\). With \(W=A+B\), the indicated choice can be verified explicitly by

   \[
   m_A=X_0+\frac BWu,\qquad
   m_B=X_0-\frac AWu.
   \]

   Then

   \[
   Am_A+Bm_B=WX_0,\qquad m_A-m_B=u.
   \]

   For each body the kept position \(y_a\) satisfies

   \[
   \rho m_a+(1-\rho)y_a
   =\rho m_a+\bar x_a-\rho m_a
   =\bar x_a.
   \]

   Furthermore,

   \[
   \bar x_A-X_0
   =\frac{B}{A+B}(\bar x_A-\bar x_B).
   \]

   Thus

   \[
   S=\frac{AB}{A+B}v\wedge u\ne0.
   \]

   The difference of kept places is

   \[
   y_A-y_B=\frac{v-\rho u}{1-\rho}\ne0
   \]

   because \(u,v\) are independent.

   Document and recomputation agree on the two shares, both means, the weighted balance, the factor \(AB/(A+B)\) and both noncoincidence claims.

   **Exact instance.** Take \(A=B=1\), \(\bar x_A=e_1\), \(\bar x_B=-e_1\), \(\rho=1/2\), \(m_A=e_2\), \(m_B=-e_2\). Then

   \[
   X_0=X_R=0,\quad k=1,\quad
   y_A=2e_1-e_2,\quad y_B=-2e_1+e_2,
   \]

   and

   \[
   S=\frac12(2e_1)\wedge(2e_2)=2e_1\wedge e_2.
   \]

   \[
   M(X_0)=-2e_1\wedge e_2\ne0.
   \]

3. **Sentence — M SAYS MORE.** It establishes a class outside S27's coincident-removed-options setting.
4. **Uncarried —** That the constructed removal is produced by a physical process or by a filter that only removes current overlaps.

**DIFFERENCE — Mostly right.** The distinction between joint odds and product odds is correct, as is the amount hypothesis. The line misses the undefined centres at zero bodies, the sufficient weaker condition \(m_A=m_B\), index equality versus place equality, and the fact that N27e uses an arbitrary removed subset even though its removed positions are apart.

### N28a

1. **Form — NO at \(N=0\).** The restriction \(d\ge2\) does not make the empty weighted centres defined.
2. **Truth — FALSE over the advertised setting.**

   **Counterexample class.** Every zero-body setting permitted by N27a with at least two coordinates has undefined centres.

   **Smallest concrete instance.** Use two coordinates, \(N=0\), two option labels of shares \(1/2,1/2\), and remove one. Then \(k=1\), \(W=0\), the empty moment sum is zero for every \(O\), and \(X_R=X_0\) cannot be evaluated because both centres contain \(0/0\).

   **Recomputation for every \(N\ge1,\ d\ge2\)**

   At the origin \(O=X_0\),

   \[
   M(X_0)=-k[S+W(0)\wedge(X_R-X_0)]=-kS.
   \]

   Thus vanishing for every origin forces \(S=0\).

   Set \(v=X_R-X_0\). The remaining condition is

   \[
   -kW(X_0-O)\wedge v=0
   \]

   for every \(O\). Since \(kW\ne0\) and \(X_0-O\) ranges over \(V\), this requires

   \[
   u\wedge v=0\quad\text{for every }u\in V.
   \]

   For \(d\ge2\), this is equivalent to \(v=0\).

   Conversely \(S=0\) and \(v=0\) make both terms zero. The centre is then preserved by N27c.

   | Case | Document | My result |
   |---|---|---|
   | \(d\ge2,\ N\ge1\) | Both conditions necessary and sufficient | Same |
   | \(d=1,\ N\ge1\) | Every moment zero | Every wedge zero |
   | \(N=1,\ d\ge2\) | Covered | \(S=0\), remaining condition \(m_1=\bar x_1\) |
   | \(N=0\) | Included by setting | Undefined centres |

3. **Sentence — AGREES for positive \(N\) and the stated dimension range.**
4. **Uncarried —** A defined zero-body centre and the whole-history two-body clause.

### N28b

1. **Form — YES for the wedge identity.** The polygon statement uses the conventional interpretation of signed area in its oriented plane. In a general \(V\), its coordinate-free value is a planar area element.
2. **Truth — TRUE.**

   **Collision calculation**

   An option has body \(a\) at \(p_{a+o_a}\). Equality of two distinct bodies' positions requires

   \[
   b-a\equiv o_a-o_b\pmod N.
   \]

   The difference of the two binary digits lies in \(\{-1,0,1\}\). Distinct bodies exclude \(0\) modulo \(N\). For \(N\ge3\), the remaining residues correspond to adjacent indices.

   For \(b=a+1\),

   \[
   o_a-o_{a+1}=1
   \iff(o_a,o_{a+1})=(1,0).
   \]

   Every nonconstant cyclic binary string has a transition from \(1\) to \(0\). Exactly the two constant strings survive.

   | Quantity | Document | My result |
   |---|---|---|
   | Total binary options | \(\{0,1\}^N\) | \(2^N\) |
   | Surviving options | \(2\) | \(2\) |
   | Removed options | Implicit | \(2^N-2\) |
   | First surviving share | \(\alpha^N\) | \(\alpha^N\) |
   | Second surviving share | \((1-\alpha)^N\) | \((1-\alpha)^N\) |

   Therefore

   \[
   \rho=1-\alpha^N-(1-\alpha)^N.
   \]

   For \(0<\alpha<1\) and \(N\ge3\),

   \[
   0<\alpha^N<\alpha,\qquad
   0<(1-\alpha)^N<1-\alpha,
   \]

   so \(0<\rho<1\).

   **Conditional share**

   \[
   \beta=\frac{\alpha^N}{\alpha^N+(1-\alpha)^N}.
   \]

   This agrees exactly with the document.

   **Shift calculation**

   \[
   \begin{aligned}
   \Delta_a
   &=[\beta p_a+(1-\beta)p_{a+1}]
      -[\alpha p_a+(1-\alpha)p_{a+1}]\\
   &=(\beta-\alpha)p_a+(\alpha-\beta)p_{a+1}\\
   &=(\beta-\alpha)(p_a-p_{a+1}).
   \end{aligned}
   \]

   Hence

   \[
   \sum_a\mathcal E_a\Delta_a
   =-(\beta-\alpha)\sum_a\mathcal E_a(p_{a+1}-p_a)=0.
   \]

   **First wedge expansion**

   Set \(u=p_a-O,\ w=p_{a+1}-O\). Then

   \[
   \begin{aligned}
   &(\alpha u+(1-\alpha)w)\wedge(u-w)\\
   &=\alpha u\wedge u-\alpha u\wedge w
     +(1-\alpha)w\wedge u-(1-\alpha)w\wedge w\\
   &=-\alpha u\wedge w-(1-\alpha)u\wedge w\\
   &=-(\alpha+1-\alpha)u\wedge w\\
   &=-u\wedge w.
   \end{aligned}
   \]

   Document coefficient \(-1\). My coefficient \(-1\).

   **Second wedge expansion**

   \[
   \begin{aligned}
   (p_a-O)\wedge(p_{a+1}-O)
   &=p_a\wedge p_{a+1}-p_a\wedge O-O\wedge p_{a+1}+O\wedge O\\
   &=p_a\wedge p_{a+1}+(p_{a+1}-p_a)\wedge O.
   \end{aligned}
   \]

   Its weighted second part is

   \[
   \left[\sum_a\mathcal E_a(p_{a+1}-p_a)\right]\wedge O
   =0\wedge O=0.
   \]

   Consequently,

   \[
   M(O)=-(\beta-\alpha)\sum_a\mathcal E_ap_a\wedge p_{a+1}.
   \]

   This matches the document for every origin.

   **Nonzero factor**

   \[
   \begin{aligned}
   \beta=\alpha
   &\iff\alpha^N=\alpha[\alpha^N+(1-\alpha)^N]\\
   &\iff\alpha^N(1-\alpha)=\alpha(1-\alpha)^N\\
   &\iff\alpha^{N-1}=(1-\alpha)^{N-1}\\
   &\iff\alpha=1-\alpha\\
   &\iff\alpha=\frac12.
   \end{aligned}
   \]

   Division by \(\alpha(1-\alpha)>0\) is valid. The positive-real power is injective because \(N-1\ge2\).

   **Polygon members**

   With equal positive amounts, the balance telescopes:

   \[
   \sum_a(p_{a+1}-p_a)
   =\sum_ap_{a+1}-\sum_ap_a=0.
   \]

   Translation by \(c\) changes the wedge sum by

   \[
   \begin{aligned}
   \sum_a[p_a\wedge c+c\wedge p_{a+1}+c\wedge c]
   &=(\sum_ap_a)\wedge c+c\wedge(\sum_ap_{a+1})\\
   &=0.
   \end{aligned}
   \]

   In oriented planar coordinates the sole planar component is

   \[
   \sum_a(x_ay_{a+1}-y_ax_{a+1})=2A_{\rm signed}.
   \]

   Document factor \(2\). My factor \(2\). In higher-dimensional coordinates the area element lies in the wedge space of that plane.

   **Smallest exact polygon instance**

   Take \(N=3\), \(p_0=0,\ p_1=e_1,\ p_2=e_2\), equal unit amounts and \(\alpha=1/3\).

   \[
   2^3=8,\qquad 8-2=6.
   \]

   \[
   \alpha^3=\frac1{27},\quad
   (1-\alpha)^3=\frac8{27},\quad
   1-\rho=\frac9{27}=\frac13.
   \]

   \[
   \rho=\frac23,\quad k=2,\quad
   \beta=\frac{1/27}{9/27}=\frac19.
   \]

   The signed area is \(1/2\). The wedge sum is \(e_1\wedge e_2\). Therefore

   \[
   M(O)=-\left(\frac19-\frac13\right)e_1\wedge e_2
   =\frac29e_1\wedge e_2.
   \]

   Since \(X_R=X_0\),

   \[
   S=-\frac{1}{k}M(O)=-\frac19e_1\wedge e_2.
   \]

   This verifies the sign and nonzero conclusion independently.

3. **Sentence — AGREES with the claimed independence for every \(N\ge3\).** It provides a particular constructive family.
4. **Uncarried —** Which members of that family are supplied by the specified physical process. N28d records that separate question.

### N28c

1. **Form — YES.** All denominators are nonzero. The relative parameter space for \(\eta\) is finite-dimensional.
2. **Truth — TRUE.**

   **Existence of the three selected indices**

   Choose a pair \(i,j\) with distinct centres. Positive amounts imply that

   \[
   \mu_{ij}=
   \frac{\mathcal E_i\bar x_i+\mathcal E_j\bar x_j}
        {\mathcal E_i+\mathcal E_j}
   \]

   lies strictly between those two centres.

   If the chosen third centre equals \(\mu_{ij}\), the new pair \(i,l\) is distinct and its weighted mean lies strictly between \(\bar x_i\) and \(\bar x_l\). It cannot equal \(\bar x_j\). The selection argument is valid even with repeated centres among other bodies.

   **Balance of the displacement**

   Write \(A=\mathcal E_i+\mathcal E_j\). Then

   \[
   \begin{aligned}
   \sum_a\mathcal E_a\delta_a
   &=\mathcal E_itu+\mathcal E_jtu
      -\mathcal E_l\frac{tA}{\mathcal E_l}u\\
   &=tAu-tAu=0.
   \end{aligned}
   \]

   With the prescribed constraint on \(\eta\),

   \[
   \sum_a\mathcal E_am_a
   =WX_0+0+0=WX_0.
   \]

   Thus \(X_R=X_0\).

   **Means and the removed coincidence**

   \[
   \rho m_a+(1-\rho)y_a
   =\rho m_a+\bar x_a-\rho m_a
   =\bar x_a.
   \]

   Since \(\delta_i=\delta_j\) and \(\eta_i=\eta_j\),

   \[
   m_i-m_j=0.
   \]

   **Wedge calculation**

   Write \(r_a=\bar x_a-X_0\). Then

   \[
   \begin{aligned}
   \sum_a\mathcal E_ar_a\wedge\delta_a
   &=t\left[\mathcal E_ir_i+\mathcal E_jr_j-Ar_l\right]\wedge u\\
   &=t\left[\mathcal E_i\bar x_i+\mathcal E_j\bar x_j-A\bar x_l\right]\wedge u\\
   &=tA(\mu_{ij}-\bar x_l)\wedge u\\
   &=tAw\wedge u.
   \end{aligned}
   \]

   Consequently,

   \[
   S=tAw\wedge u+
   \sum_a\mathcal E_a(\bar x_a-X_0)\wedge\eta_a.
   \]

   All terms, signs and coefficients agree with the document. The first term is nonzero. At fixed \(t\ne0\), continuity gives a neighbourhood of \(\eta=0\) in which \(S\ne0\).

   **Kept places**

   \[
   y_i-y_j
   =\frac{\bar x_i-\bar x_j-\rho(m_i-m_j)}{1-\rho}
   =\frac{\bar x_i-\bar x_j}{1-\rho}\ne0.
   \]

   For any other pair, choose \(a\notin\{i,j\}\) in the pair and use the printed perturbation

   \[
   \eta_a=v,\qquad
   \eta_i=\eta_j=-\frac{\mathcal E_a}{A}v.
   \]

   Its weighted sum is

   \[
   \mathcal E_av-A\frac{\mathcal E_a}{A}v=0.
   \]

   The change in \(m_a-m_b\) is

   \[
   \begin{cases}
   v,&b\notin\{i,j\},\\[2mm]
   (1+\mathcal E_a/A)v,&b\in\{i,j\}.
   \end{cases}
   \]

   Both are nonzero when \(v\ne0\). Accordingly the change in \(y_a-y_b\) is the above vector multiplied by \(-\rho/(1-\rho)\ne0\).

   Each unwanted equality therefore defines a proper affine subset of the allowed parameter space. There are at most

   \[
   \frac{N(N-1)}2-1
   \]

   such pairs beyond the already separated pair \(i,j\). A finite union of proper affine subsets has empty interior. The required parameters exist within the open set where \(S\ne0\).

   The printed description as linear equations is harmless when understood as systems with possibly nonzero right-hand sides. Their solution sets are affine.

   **Equal-centre case**

   When every \(\bar x_a=x_*\),

   \[
   X_0=\frac{Wx_*}{W}=x_*,
   \]

   so every first wedge factor is zero and hence \(S=0\).

   **Independent exact instance with repeated centres**

   Take \(N=3\), unit amounts,

   \[
   \bar x_1=0,\quad \bar x_2=e_1,\quad\bar x_3=0,
   \quad \rho=\frac12.
   \]

   Choose \(i=1,j=2,l=3,u=e_2,t=1,\eta=0\). Then

   \[
   X_0=\frac13e_1,\quad
   w=\frac12e_1,\quad A=2,
   \]

   and

   \[
   \delta_1=\delta_2=e_2,\qquad\delta_3=-2e_2.
   \]

   Removed places:

   \[
   m_1=m_2=\frac13e_1+e_2,\qquad
   m_3=\frac13e_1-2e_2.
   \]

   Kept places:

   \[
   y_1=-\frac13e_1-e_2,\quad
   y_2=\frac53e_1-e_2,\quad
   y_3=-\frac13e_1+2e_2.
   \]

   These are pairwise distinct. Direct weighting gives \(X_R=X_0\) and

   \[
   S=1\cdot2\cdot\frac12e_1\wedge e_2
   =e_1\wedge e_2\ne0.
   \]

3. **Sentence — M SAYS MORE.** It proves existence for every positive choice of amounts, every allowed removed share and every centre family that is not entirely coincident.
4. **Uncarried —** Physical selection of these constructed odds and the two-body history claim.

### N28d

1. **Form —** The quoted class and question are identifiable.
2. **Truth —** —
3. **Sentence — AGREES.**
4. **Uncarried —** No other item states whether the specified physical odds contain the member in question.

**DIFFERENCE — Mostly right.** It correctly distinguishes the conditional mathematics, the missing physical selection, the unread review and the absent whole-history calculation. It misses N27a's zero-body failure and the distinction between independence somewhere in a class and independence for every member of that class. The printed provenance labels do not establish the external review status by themselves.

# 7. Item 5

### N29a

1. **Form — YES.**
2. **Truth —** —
3. **Sentence — AGREES.** It identifies the heading.
4. **Uncarried —** The physical reading assignments appear only as a missing-information issue in N30l.

No DIFFERENCE line is printed.

### N30a

1. **Form — YES.** O15 provides the reading type, and the finite face set provides all sums.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It supplies a particular mathematical representation of an input, an outcome, a reading and an eligible roll.
4. **Uncarried —** The identification of the reading vectors with actual charge and signed baryon values.

At \(n=0\), the weighted total is \(0\), the whole-share condition is vacuous, and the sum-one condition requires \(0=1\). Consequently no roll exists.

The complex amplitude of an occupied outcome face need only have modulus one. Its phase is unrestricted.

### N30b

1. **Form — YES.** The relation and reading set may be arbitrary, including empty.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It separates equality on occurring pairs from availability of every eligible outcome.
4. **Uncarried —** Which pairs actually occur and whether every occurring collapse is a roll.

An empty occurrence relation makes Cons5 vacuously true. An empty conserved-reading set also makes Cons5 vacuously true. N30c adds membership requirements for two specified readings.

### N30c

1. **Form —** The abstract premise is well formed once the two reading vectors are supplied. Their physical values are not specified.
2. **Truth —** —
3. **Sentence — AGREES for the occurring pairs represented by the premise.**
4. **Uncarried —** The identification of those pairs with all physical collapses and the actual reading functions.

### N30d

1. **Form — YES.**
2. **Truth — TRUE.**

   For any eligible face \(j\),

   \[
   \sum_i|(e_j)_i|^2=1,\qquad
   \operatorname{wtotal}(q,e_j)=q_j.
   \]

   Therefore preservation for every roll gives \(q_j=\operatorname{wtotal}(q,b)\).

   Conversely a finite collection of zeros and ones sums to one exactly when it contains one \(1\). Hence every roll has a unique occupied face \(j\) with

   \[
   |c_j|^2=1,\qquad |c_i|^2=0\quad(i\ne j).
   \]

   Thus

   \[
   \operatorname{wtotal}(q,c)
   =q_j(1)+\sum_{i\ne j}q_i(0)=q_j.
   \]

   The face condition supplies equality to the input total.

   | Case | Document | My result |
   |---|---|---|
   | Zero faces | Both statements hold | Empty sum \(0\ne1\), no eligible outcome, both universal conditions true |
   | No passing occupied faces | Implicit | No rolls, both conditions true |
   | One eligible face | Implicit | Equality precisely when its reading equals the input total |
   | Multiple eligible faces | General equivalence | Every such reading must equal the same total |

   The unit-vector argument needs no restriction on the outcome phase beyond the printed conditions.

3. **Sentence — M SAYS MORE.** It gives a necessary and sufficient condition for all eligible outcomes.
4. **Uncarried —** Whether all eligible outcomes occur and the physical meaning of \(q\).

### N30e

1. **Form — YES.**
2. **Truth — TRUE.**

   For any eligible outcome,

   \[
   \operatorname{Roll}(b,c)
   \Longrightarrow \operatorname{Occurs}(b,c)
   \Longrightarrow
   \operatorname{wtotal}(q,c)=\operatorname{wtotal}(q,b).
   \]

   N30d gives the face condition. Two eligible faces then satisfy

   \[
   q_j=\operatorname{wtotal}(q,b)=q_k.
   \]

   All three conclusions follow. If there are no eligible faces, all universal conclusions stand vacuously.

3. **Sentence — M SAYS MORE.** In addition to total preservation it derives equality of the readings on eligible faces.
4. **Uncarried —** The hypothesis that every eligible roll at the given input occurs. It is assumed explicitly.

### N30f

1. **Form — YES.**
2. **Truth — TRUE.**

   The input conditions give exactly one occupied face \(j_0\) and

   \[
   \operatorname{wtotal}(q,b)=q_{j_0}.
   \]

   Every roll must occupy that same face. Therefore its total is also \(q_{j_0}\).

   If the face fails the passing condition, no roll exists and the claim remains true. At \(n=0\) the input normalization cannot hold.

   Document one occupied face. My result exactly one.

3. **Sentence — M SAYS LESS.** It gives an unconditional algebraic preservation result for the special class of whole normalized inputs.
4. **Uncarried —** General inputs with several occupied faces and arbitrary actual collapses.

### N30g

1. **Form — YES.** Both faces pass and the complex input is given exactly.
2. **Truth — TRUE.**

   For each component,

   \[
   \left|\frac{1+i}{2}\right|^2
   =\frac{(1+i)(1-i)}4
   =\frac{1-i^2}{4}
   =\frac24=\frac12.
   \]

   Thus

   \[
   \sum_j|b_j|^2=\frac12+\frac12=1.
   \]

   | Quantity | Document | My result |
   |---|---:|---:|
   | First share | \(1/2\) | \(1/2\) |
   | Second share | \(1/2\) | \(1/2\) |
   | Total share | \(1\) | \(1\) |
   | Input total for \(q=(0,1)\) | \(1/2\) | \(0/2+1/2=1/2\) |
   | Outcome \(e_2\) total | \(1\) | \(0(0)+1(1)=1\) |
   | Difference | Nonzero | \(1-1/2=1/2\) |

   The other eligible outcome \(e_1\) has total \(0\) and difference \(-1/2\).

   For the additional cited choice \(q=(0,2)\), the same input gives

   \[
   \operatorname{wtotal}(q,b)=1,\quad
   \operatorname{wtotal}(q,e_2)=2,\quad
   \operatorname{wtotal}(q,e_1)=0.
   \]

   The differences are \(1\) and \(-1\).

   More generally two positive input shares adding to one and distinct eligible readings produce an input weighted mean strictly between the two readings. Neither corresponding whole outcome preserves that mean.

3. **Sentence — M SAYS SOMETHING ELSE.** It proves that the specified outcome conditions alone do not imply the conservation premise.
4. **Uncarried —** Actual violation by a physical collapse. The counterexample concerns the restricted mathematical hypotheses.

### N30h

1. **Form — YES.** The input is expressly allowed to be unnormalized.
2. **Truth — TRUE.**

   For a passing face \(j\),

   \[
   |2|^2=4.
   \]

   Thus

   \[
   \operatorname{wtotal}(q,2e_j)=4q_j,\qquad
   \operatorname{wtotal}(q,e_j)=q_j.
   \]

   Preservation gives

   \[
   4q_j=q_j
   \iff3q_j=0
   \iff q_j=0.
   \]

   For \(i\ne j\),

   \[
   \operatorname{wtotal}(q,e_j+e_i)=q_j+q_i.
   \]

   The roll \(e_j\) remains eligible regardless of whether \(i\) passes. Hence

   \[
   q_j+q_i=q_j\iff q_i=0.
   \]

   | Quantity | Document | My result |
   |---|---:|---:|
   | Input \(2e_j\) total | \(4q_j\) | \(4q_j\) |
   | Outcome total | \(q_j\) | \(q_j\) |
   | Resulting coefficient | Implicit | \(4-1=3\) |
   | Reading on \(j\) | \(0\) | \(0\) |
   | Input \(e_j+e_i\) total | \(q_j+q_i\) | \(q_j+q_i\) |
   | Reading on every other face | \(0\) | \(0\) |

   With one passing face and \(n=1\), the first argument suffices. With no passing face, the stated trigger fails. At zero faces there is no passing face.

   The proof does require the universal occurrence hypothesis for the specified unnormalized inputs. Restricting the universal occurrence hypothesis to normalized inputs changes the conclusion. A constant nonzero reading vector then preserves its total on every normalized input and normalized outcome.

3. **Sentence — M SAYS MORE.** It derives the degeneracy of a stronger occurrence hypothesis.
4. **Uncarried —** The actual restriction of occurring inputs in the external implementation. N30e exhibits the local hypothesis used by its own theorem.

### N30i

1. **Form — YES.** It identifies how a conserved quantity is read on a space as the missing information.
2. **Truth —** —
3. **Sentence —** The quoted status concerns the physical reading assignment.
4. **Uncarried —** No other item fixes that physical assignment. N30a provides an abstract function of supplied \(q\) and \(b\).

### N30j

1. **Form — YES.** The two alternative scopes are identifiable.
2. **Truth —** —
3. **Sentence —** The item reports incompatible source statuses.
4. **Uncarried —** Its own REF quotation reports that the scope has been set by a premise. N33b further reports the whole-closed-system wording. The unqualified NOT FIXED label therefore fails the internal consistency check.

### N30k

1. **Form — YES as a report of source status.**
2. **Truth —** —
3. **Sentence —** The cited quotation distinguishes a defined retired setting from a future restatement.
4. **Uncarried —** N30a explicitly defines Roll. Its mathematical definition is consequently fixed within this document. Its applicability to the author's complete model remains a separate matter.

### N30l

1. **Form — YES.** The requested readings and geometric baryon object are distinguishable.
2. **Truth —** —
3. **Sentence —** It records the missing identification.
4. **Uncarried —** O2 gives \(n=3Q/e\), so algebraically \(Q=ne/3\) where that relation applies. No item supplies a mapping from the faces in N30a to those mode labels, or the baryon reading on those faces. The stated missing assignments remain missing.

### N30m

1. **Form —** The quoted experimental result, channel, confidence level and source are identified. The underlying event records, efficiencies and statistical calculation are absent.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** A bound in one channel does not establish equality of both named totals in every collapse.
4. **Uncarried —** Universal preservation, the baryon reading and the identification of this measurement with every eligible roll.

   **Numerical audit**

   | Printed value | Exact arithmetic check |
   |---|---|
   | \(90\%\) | \(90/100=9/10\) |
   | \(379\) signal events | Quoted upper bound \(379\), no underlying calculation supplied |
   | \(6.6\times10^{28}\ {\rm yr}\) | \(66\times10^{27}\ {\rm yr}\), with the same reported precision |
   | \(0.264\) | \(264/1000=33/125\) |

   The reported lifetime bound cannot be recomputed from the efficiency and event limit alone. The source itself identifies additional model and statistical inputs.

### N30n

1. **Form — YES as a named-only record.** It does not provide a primary reading.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It gives a reported absence of observed changes.
4. **Uncarried —** The universal equality in every collapse, the signed reading assignment and the underlying event evidence.

**DIFFERENCE — Partly incorrect.**

1. The broader abstract reading set is correctly identified.
2. N30c asserts equality for every occurring pair. N30e extends that result to every roll at the specified input. These two domains are distinct. N30h's degeneration requires all inputs, including unnormalized ones.
3. The weighted reading's source status is correctly identified.
4. The retirement of the particular Roll setting is correctly reported.
5. The observer dependence is unspecified.
6. The characterization of N46a and N46b as direct observations of energy and momentum preservation in each single event exceeds the printed measurement information. The timing, directional excess and imported angle relation must remain distinguishable.
7. The extra angular-momentum claim is named only.

The line also misses empty occurrence relations, empty passing sets, zero faces and the missing link from the geometric charge label to \(q_j\).

# 8. The author's sentences

### N31a

1. **Form — YES.** The five-item reference is identifiable.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It supplies the reference for the proposed definition.
4. **Uncarried —** The author's further stated purpose and proposed top-level statement are outside the mathematical content of this item.

**DIFFERENCE — Right within the permitted scope.** The message provides no formula. Detailed authorship attribution depends on the named ledger.

### N32a

1. **Form — YES.** N4a supplies the time-indexed amount.
2. **Truth —** —
3. **Sentence — AGREES concerning constancy of the total.**
4. **Uncarried —** A prohibition on separately creating and removing equal contributions at the same moment is stronger than constancy of the total and is not encoded.

**DIFFERENCE — Incomplete.** The time-only distinction is correct. The identification of no creation or destruction with an unchanged scalar total does not exclude exactly compensating individual changes. For example, the two-entry families \((0,0)\) and \((a,-a)\) have identical totals for every real \(a\).

### N33a

1. **Form —** The scalar equality is identifiable. The mathematical predicate specifying which systems are closed is absent.
2. **Truth —** —
3. **Sentence — AGREES concerning the stated total, conditional on the system and entry inventory.**
4. **Uncarried —** The precise closed-system boundary, exhaustive once-only representation and any stronger prohibition on compensating individual changes.

### N33b

1. **Form — YES.** It identifies the missing system-membership and closure conditions.
2. **Truth —** —
3. **Sentence —** It records an unspecified phrase.
4. **Uncarried —** No other item supplies a mathematical predicate for being a closed system. A reference to the scope of totals does not provide that predicate.

### N33c

1. **Form — YES as a cross-reference.**
2. **Truth —** —
3. **Sentence —** It reports the same scope question as N30j.
4. **Uncarried —** N30j and N33b report that REF has adopted the whole-system scope. An unqualified NOT FIXED status is inconsistent with that report.

**DIFFERENCE — Incomplete.** The distinction between a closed system and an arrangement is correct. The line misses the source-status conflict, the distinction between a kind of energy and each individual entry of that kind, and the distinction between total constancy and individual compensating changes.

### N34a

1. **Form — YES through N1b, subject to the previously identified domain requirements.**
2. **Truth —** —
3. **Sentence — AGREES with the instruction to take conservation as an axiom.**
4. **Uncarried —** The claims about the absence of a mechanism and absolute impossibility of proof.

### N34b

1. **Form — YES using N30a's placement of SharesSumOne and WholeShares on the outcome \(c\).**
2. **Truth — TRUE.**

   N30g supplies the counterexample

   \[
   \operatorname{wtotal}(q,b)=\frac12,\qquad
   \operatorname{wtotal}(q,e_2)=1.
   \]

   N30e supplies equality under Cons5 and the specified occurrence hypothesis.

   WholeShares on the input would give a different hypothesis and would invoke N30f. The printed reference to the outcome conditions is essential.

   The negative implication proved here concerns the specified dice assumptions. Compatibility of those assumptions with preservation is also demonstrated by N30f.

3. **Sentence — M SAYS LESS.** It establishes relative nonimplication and conditional implication.
4. **Uncarried —** Absolute unprovability and the assertion that no mechanism can change the total.

**DIFFERENCE — Right with a qualification.** It correctly limits the result to the named premises. It should also distinguish whole outcomes from whole inputs.

### N35a

1. **Form — YES through N30e.**
2. **Truth — TRUE.**

   The implication is exactly

   \[
   \operatorname{Roll}(b,c)
   \Longrightarrow\operatorname{Occurs}(b,c)
   \Longrightarrow
   \operatorname{wtotal}(q,c)=\operatorname{wtotal}(q,b)
   \]

   for every \(q\) in the supplied conserved-reading set, under its two stated hypotheses.

3. **Sentence — M SAYS LESS.** It establishes equal totals on eligible outcomes.
4. **Uncarried —** The movement of identifiable content, preservation of individual pieces, and preservation of quantities outside the specified reading set.

### N35b

1. **Form — YES.** The missing distinction between totals and individual pieces is identifiable.
2. **Truth —** —
3. **Sentence —** It records the missing meaning of content.
4. **Uncarried —** No other item defines the individual content said to move or demonstrates its continued identity.

**DIFFERENCE — Incomplete.** The distinction between all conservation statements and the specified readings is correct. The stronger movement claim is separate from a total staying equal. The quoted external session interpretation of loss is not independently available.

### N36a

1. **Form — YES through N30e.**
2. **Truth — TRUE.** The stated result follows from the conservation premise plus RollsOccurAt. Its conclusions include equality on each eligible roll and equality of the eligible face readings.
3. **Sentence — M SAYS LESS.** The theorem concerns every reading in a supplied set at the specified input.
4. **Uncarried —** Keeping everything in the unrestricted sense and obtaining the result from the axiom without the extra occurrence hypothesis.

**DIFFERENCE — Right.** It identifies both the restricted reading set and the additional occurrence hypothesis. A4 plays no role in this proof.

### N37a

1. **Form —** The finite option family and its normalized odds are identified by the quoted equation. No correspondence is specified between these odds and the squared amplitudes of N30a.
2. **Truth —** —
3. **Sentence — AGREES with the normalization clause.**
4. **Uncarried —** The identity of the quantity being placed and the inference from normalization to preservation of charge.

### N37b

1. **Form — YES through N30g.**
2. **Truth — TRUE.** The two-face example has normalized input shares and an eligible whole outcome:

   \[
   \frac12+\frac12=1,\qquad
   \frac12\ne1.
   \]

   It disproves the general implication from the printed share conditions to preservation on every roll.

3. **Sentence — M SAYS SOMETHING ELSE.** The sentence asserts an implication. The item establishes its failure in the supplied formal representation.
4. **Uncarried —** The identification of the author's outcome probabilities with the input squared amplitudes and the physical charge reading with \(q=(0,1)\).

**DIFFERENCE — Partly right.** The later adoption of the axiom is recorded. The counterexample directly tests the printed weighted-total representation. The message's normalization of outcome odds and the input normalization in N30g are distinct unless a correspondence is supplied.

### N38a

1. **Form — YES.** The missing link between energy entries and admissible waves is identifiable.
2. **Truth —** —
3. **Sentence —** It identifies an unstated mathematical requirement.
4. **Uncarried —** No item joins all energy entries to admissible particle states. No item supplies a decay with more than two products or conditions governing its multiplicity.

**DIFFERENCE — Incomplete.** It correctly identifies the valid-particle requirement. It misses the separate claim concerning more than two decay products and the identification of a valid particle with the proposed wave condition.

### N39a

1. **Form — YES through N9a and N11a.**
2. **Truth —** —
3. **Sentence — AGREES with the requested use of every potential entry divided by \(C^2\).**
4. **Uncarried —** The actual membership and values of the potential entries, and whether an external formal proof uses that complete inventory.

The potential contribution calculated from the printed definitions is exactly

\[
\frac1{C^2}\sum_{k\in\mathcal U}E_{U_k}.
\]

It is zero for \(\mathcal U=\varnothing\).

**DIFFERENCE — Mostly right.** N9c and N9d identify the principal missing inputs. Verification of the external proof's actual use of all such entries is also unavailable.

### N40a

1. **Form —** The reference to the quotation in N12e is identifiable.
2. **Truth —** —
3. **Sentence — AGREES with the quoted author statement.**
4. **Uncarried —** No other item states how the rest energy is encoded.

### N40b

1. **Form — YES through N12a(iii).**
2. **Truth — TRUE.**

   For every admissible assignment,

   \[
   \sum_j\mathcal M_j
   =\frac1{C^2}\sum_eE_e\sum_j[\pi(e)=j]
   =\frac1{C^2}\sum_eE_e=\mathcal M.
   \]

   For empty entries the total is zero. For nonempty entries and empty pieces there is no assignment.

3. **Sentence — M SAYS SOMETHING ELSE.** It proves invariance under an accounting assignment.
4. **Uncarried —** How rest energy is encoded or physically located.

**DIFFERENCE — Incomplete.** The observation about later sentences is documentary. The central mathematical distinction is that assignment invariance supplies no encoding information.

### N41a

1. **Form — YES as a missing-information item.** The wave and the clock rate are identifiable as the quantities in question.
2. **Truth —** —
3. **Sentence —** It records part of the absent contemporaneous dependence.
4. **Uncarried —** No other item supplies the stated general dependence of the instrument's wave and clock rate on the current arrangement. N20a concerns forces. N17c relates two local quantities to a total without specifying their dependence on the arrangement separately.

### N41b

1. **Form — YES.** The missing registration-time relation is identifiable.
2. **Truth —** —
3. **Sentence —** It records the absence of the requested mathematical timing relation.
4. **Uncarried —** No other item relates the instrument's registered time to the motion time and separation.

**DIFFERENCE — Incomplete.** The distinction between the wave, ruler, clock, grain and force is correct. The missing mathematics also includes the specified one-light-second separation, the one-second registration delay, the nonzero size of the immediate changes and the claim concerning their smallness. No numerical magnitude for those changes is supplied.

### N42a

1. **Form —** It inherits the unspecified state and force maps of N20a.
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It takes the contemporaneous force dependence as a premise.
4. **Uncarried —** The claimed proof from conservation, the exclusion of every late response and extension from forces to all interactions.

**DIFFERENCE — Right but incomplete.** The named external proofs cannot be checked from their names. A dependence on present state alone does not guarantee a nonzero immediate response to every change.

### N43a

1. **Form — YES as a cross-reference to the five items.**
2. **Truth —** —
3. **Sentence — M SAYS LESS.** It identifies the requested definition.
4. **Uncarried —** The requested derivation of instantaneous propagation of changes to a mass.

**DIFFERENCE — Right.** N20a takes a particular contemporaneous dependence as a premise. The quoted external sources do not supply the requested derivation in this document.

### N44a

1. **Form —** The five items are identifiable. A path, the force evaluated along it, the integration parameter and the conditions for existence of the integral are unspecified. O14 gives forces as functions of time, which does not by itself provide the displayed path dependence.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It interprets the source's \(f\) as a force and names its integral as work.
4. **Uncarried —** The precise starting work expression and its connection to the proposed derivation.

**DIFFERENCE — Partly right.** The distinction between the two uses of \(f\) is reasonable from the words concerning work. It is an interpretation. The mathematical path integration needed to make that interpretation evaluable is absent.

### N45a

1. **Form — YES as a reference to section 10.4.**
2. **Truth —** —
3. **Sentence — M SAYS SOMETHING ELSE.** It inventories clock-rate dependencies in A3.
4. **Uncarried —** The author's stated dispensability claims, including the claim concerning \(4\pi G\). No formula in this item tests that claim.

The exact printed numerical factor is \(4\pi\). No numerical value of \(G\) is supplied for evaluation, and no calculation using that factor is given.

**DIFFERENCE — Right.** The proposed chain in the message and the existing occurrence of \(f\) in A3 are distinct questions.

### N46a

1. **Form —** The reported event count, timing window, bibliographic source and reading method are supplied. The individual measurements and the inference to conserved totals are absent.
2. **Truth —** —
3. **Sentence — M SAYS SOMETHING ELSE.** The author specifies the 1925 experiments. This item reports a 1950 experiment and a stronger interpretation of its timing.
4. **Uncarried —** The 1925 anchor in this item, direct event-by-event energy and momentum measurements, and identification of registered events with all formal rolls.

   **Numerical audit**

   | Document | My result |
   |---|---|
   | \(89\) measured events | Quoted count \(89\), individual records absent |
   | \(\pm1.5\times10^{-8}\ {\rm s}\) | \(\pm15\ {\rm ns}\) |
   | Implied full symmetric window | \(30\ {\rm ns}\) |
   | 1950 relative to 1925 | \(1950-1925=25\) years later |

   The reported timing window cannot independently establish the equality of unmeasured energy totals.

### N46b

1. **Form —** The event fraction, angular window and excess are stated. The expected-angle expression uses symbols and an inline denominator whose full conventions are unavailable.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It supplies a particular 1925 directional measurement and its theoretical comparison template.
4. **Uncarried —** A direct measurement of both conserved totals in each event and the identification of these cases with formal rolls.

   **Numerical audit**

   | Document | My result |
   |---|---|
   | \(20^\circ\) | \(\pi/9\) radians exactly |
   | \(18\) of \(38\) cases | \(18/38=9/19\) |
   | Remaining cases | \(38-18=20\) |
   | Excess \(7.9\pm0.7\) | \(79/10\pm7/10\) |
   | Arithmetic endpoints | \(7.2,\ 8.6\) |
   | Chance \(1/250\) | \(0.004=0.4\%\) |

   If the quoted excess is the difference between the reported 18 cases and a reference count, the implied central reference count is

   \[
   18-7.9=10.1.
   \]

   This subtraction does not independently verify the statistical procedure, its uncertainty or its chance value.

   The angular relation and the parameter \(\alpha\) cannot be evaluated numerically without the measurements and parameter conventions. Their IMPORT status is stated.

### N46c

1. **Form —** The rate observations and source are identifiable. Underlying counts, exposure and the subtraction of accidental coincidences are absent.
2. **Truth —** —
3. **Sentence — M SAYS MORE.** It reports the rate from one of the specified 1925 experiments.
4. **Uncarried —** A direct reading of the conserved quantities and an exact event-by-event identification with the mathematical outcomes.

   **Numerical audit**

   The document reports approximately one coincidence in 10 and approximately one in 11. The arithmetic of the two displayed central ratios is

   \[
   \frac1{10}-\frac1{11}=\frac1{110},\qquad
   \frac{1/11}{1/10}=\frac{10}{11}.
   \]

   These are exact calculations on the displayed denominators. The original rate statements remain approximate observations. They cannot be promoted to exact measured ratios from the supplied text.

**DIFFERENCE — Important and substantially right.** The printed distinction between registration, inferred energy and direct energy measurements is necessary. It conflicts with the stronger OBSERVED wording in N46a and section 10.1. The line misses the \(25\)-year difference between N46a's source and the requested 1925 anchor. It also misses the explicitly approximate nature of the two rates.

### N47a

1. **Form — YES as a named-only cross-reference.**
2. **Truth —** —
3. **Sentence — M SAYS SOMETHING ELSE.** The message records assent to a proposed anchor. N47a records the evidence status of a claimed observation.
4. **Uncarried —** The underlying primary measurements and the proposed derivation from the Geometry.

**DIFFERENCE — Right.** The absence of a supplied primary reading is correctly identified.

### N48a

1. **Form —** It inherits the zero-body defect in N27c and N28a. N25a's inspected hypothesis list covers N22b and N22c alone.
2. **Truth — FALSE over the stated general setting.**

   **Counterexample class.** Every zero-body case satisfying N27a's option and removed-share conditions leaves the centres in the cited general results undefined.

   **Smallest concrete instance.** Two coordinates, no bodies, two options of weight \(1/2\) each and one removed option. Then

   \[
   \rho=\frac12,\quad k=1,\quad
   \sum_a\mathcal E_a=0.
   \]

   N27c and N28a cannot be applied as claimed.

   **Additional proof defect.** N25a inspects the ten hypotheses associated with N22b and N22c. It does not inspect the hypotheses of N27a through N28c.

   In particular N28b expressly requires

   \[
   \sum_a\mathcal E_a(p_{a+1}-p_a)=0.
   \]

   Rearrangement gives

   \[
   \sum_a\mathcal E_ap_{a+1}
   =\sum_a\mathcal E_ap_a.
   \]

   Thus the equality of the weighted position totals in the two constant options is already a hypothesis of that construction. The blanket statement about the absence of any total-preserving hypothesis does not follow from N25a.

   The actual positive-body algebra established in N22b, N22c and N27b–N28c remains intact on the domains checked above.

3. **Sentence — M SAYS LESS.** The cited results concern option means, centre shifts and moments of shifts.
4. **Uncarried —** A derivation of the \(p_i(T)\) of N19a, the connection of the shifts to those momenta, and a demonstration that the derived quantities satisfy both momentum and energy conservation in the author's requested sense.

**DIFFERENCE — Incomplete.** N22d and N24a are correctly identified. The missing zero-body domain, the overextension of N25a and the lack of a check using the actual energy sum and momentum functions are additional findings.

# A. Hidden premises and dependencies

The following list distinguishes hidden mathematical requirements from dependencies that the document already discloses.

| Item | Requirement or dependency | Audit result |
|---|---|---|
| N4b | Arbitrary entry values compatible with any separate sign restrictions | The sum identity holds without signs. Applying its unrestricted construction to binding entries requires checking negativity. |
| N10b | The singled-out entry exists | Implicit in selecting \(e_1\). The general identity covers the empty set. |
| N11c | \(C\ne0\) in ordinary division | Supplied by O5, omitted from its Uses list. |
| N12a–N12b | Division convention at \(C=0\) | Supplied by O5 for Lean. Ordinary real division still requires the nonzero restriction. |
| N12b | Finite real-valued signed measure | Supplied by N11b. Necessary for its ordinary real-valued sum. |
| N15b–N15c | Actual evaluability of the rates | Explicit in the hypotheses. No hidden sign condition. |
| N17d–N17f | \(D\subseteq D_f\) | Required for evaluation. Missing from the unrestricted definition N17a. |
| N17f | A nonempty domain for strict logical weakness | Needed for the strict comparison. On the empty domain both statements hold. |
| N17g | Injectivity as a necessary condition for uniqueness at one specified value | Incorrect additional inference. The counterexample establishes its failure. |
| N18a | Nonzero rate on the domain | Explicit. Positive \(\mathcal M\) and the form of \(\Lambda\) are unnecessary. |
| N20c | Exactly two opposite step contributions | Explicit in the formula. Required for the timing equivalence. |
| N21d–N21e | Differentiability and the derivative identification | Explicit IMPORT in N21c. No further physical premise enters. |
| N21f | A convention for differentiation at isolated points | Missing. The proof also needs the general disconnected-domain argument. |
| N21g | Identifying directional derivatives with the specified body forces | IMPORT already disclosed. The scalar identity itself is mathematical. |
| N22b | Product odds, exact filter, nonzero removed and surviving shares | Explicit. No hidden independence assumption beyond the printed product. |
| N22b–N22c | Equality of option indices represents equality of physical places | Needed for that interpretation. Injectivity of the place map is absent. |
| N22c | Existence of an independent direction | Guaranteed by its stated three-dimensional setting. The moment equivalence needs at least two coordinates. |
| N23a | All of N22c's hypotheses | Inherited by reference. Its short prose does not repeat them. |
| N25a | Exact external hypothesis inventory | The printed ten are checkable. The external inventory is named only. |
| N27c, N28a, N48a | \(W=\sum_a\mathcal E_a>0\) | Missing at \(N=0\). This is the principal domain defect of the general centre argument. |
| N27d–N27e | Positive amounts and nonzero available shares | Supplied by N27a. |
| N28b | Weighted balance of successive places | Explicit mathematical hypothesis. It already equates weighted position totals for the two constant options. |
| N28b | Oriented plane and identification of a planar component with signed area | Implicit in the polygon illustration. The general wedge statement itself needs no such scalar identification. |
| N28c | Finite-dimensional topology and the finite-union property of proper affine subsets | Mathematical facts available for the stated real vector space. No additional physical premise. |
| N30d | Whole normalized outcomes | Explicit. No normalization of \(b\) is needed. |
| N30e, N35a, N36a | Every eligible outcome occurs at the specified input | Explicit UNTRACED premise. Conservation on occurring pairs alone does not supply it. |
| N30f | Whole normalized input | Explicit and essential to the special implication. |
| N30h | Occurrence of rolls from unnormalized inputs | Explicit and essential to the zero-reading conclusion. |
| N34b | WholeShares refers to the outcome | Supplied by N30a. Applying it to the input would change the result. |
| N37b | Identification of normalized outcome odds with input squared amplitudes | Missing for the direct comparison with S37. |
| N40b | Assignment to pieces represents physical encoding | Absent. No such interpretation is needed for the identity. |
| N48a | N25a covers the later hypothesis lists | Unsupported and contradicted by the explicit scope of N25a. |

## Additional Uses-list omissions

The printed Uses lines do not consistently record every object required by the mathematics or its interpretation.

- N1b and N7a inherit the arrangement, nonzero conversion constant and acceleration relation through their referenced premises.
- N3a's discussion of frames requires O6.
- N4c uses the event space and the product premise. The supplied list does not identify the arrangement or the time-indexed definition of the complete amount.
- N11c uses O5.
- N12c uses O9.
- N17a requires both the event space and \(D_f\)'s restriction.
- N17g uses O10 and O12 in part (i).
- N21d and N21e use the finite body family of O3.
- N27c and N28a need the positive-body restriction missing from O17.
- N33a uses O5 through the complete amount.
- N44a invokes a force along a path, which O14 alone does not supply.

These omissions concern traceability. They do not change the valid algebraic identities.

# B. Generality, special cases and precision

## B1. Generality by number of bodies

| Setting | Exact result |
|---|---|
| Zero bodies, no potential entries | \(\mathcal M=0\), \(P=0\), force sum \(0\). |
| Zero bodies, arbitrary permitted \(\mathcal U\) | \(|\mathcal E|=|\mathcal U|\). Zero total does not follow automatically. |
| Zero bodies under N27a | The weighted centres are undefined because \(W=0\). |
| One body under N21b–N21c | \(F_1=0\), hence \(p_1\) is constant. |
| One body under N27a | \(S=0\), \(X_0=\bar x_1\), \(X_R=m_1\). |
| Two bodies with coincident removed places | \(S=0\) for every joint distribution satisfying the filter hypotheses. |
| Two bodies with different removed means | \(S\) is proportional to \((\bar x_A-\bar x_B)\wedge(m_A-m_B)\). It may vanish or be nonzero. |
| Every \(N\ge3\) | N28b constructs a family with centre preserved and nonzero moment. |
| Every \(N\ge3\) with prescribed positive amounts and centres not all equal | N28c establishes the stronger existence result for arbitrary \(\rho\in(0,1)\). |
| Every positive \(N\) with all initial centres equal | \(S=0\) for every allowed distribution. |

## B2. Generality by number of coordinates

- The finite sum identities are independent of coordinate count.
- N20c holds in every real vector space in which \(d\ne0\) is possible.
- N21d and N21e hold coordinate by coordinate in every finite dimension.
- N22b holds in every real vector space for which the finite weighted means are defined.
- N22c uses a three-coordinate cross product. Its wedge version gives the separate moment equivalence for \(d\ge2\).
- In one coordinate, \(u\wedge v=0\) for every pair. Vanishing of every moment then conveys no information about centre preservation.
- In zero coordinates all place vectors are zero. The positive-body centre conditions and all moments are automatically satisfied.
- N27e, N28b and N28c expressly need at least two coordinates for their nonzero wedges.

## B3. Empty sets and zero quantities

| Case | Finding |
|---|---|
| Empty entry set | Every complete-amount sum equals zero. |
| Empty entry set at one moment under N4a | Every moment has zero total amount. |
| Empty pieces and nonempty entries in N12a | The normalization hypothesis cannot hold. |
| Empty entries and empty pieces | The normalized-sharing assertion is vacuous and the totals are zero. |
| Empty domain in N17a | Universal product equality holds for every prescribed total. |
| Zero rate with nonzero total | No real \(m\) satisfies the product equality at that event. |
| Zero rate with zero total | Every real \(m\) satisfies the product equality there. |
| Nonzero rate with zero total | Necessarily \(m=0\). |
| Empty option set | Incompatible with normalized total odds. |
| \(\rho=0\) | The removed mean is undefined under the printed formula. |
| \(\rho=1\) | The conditional passing distribution is undefined. |
| Zero faces | No roll, weighted total zero, face condition vacuous. |
| No passing occupied faces | No roll, even with positive face count. |
| Empty occurrence relation | Cons5 alone holds vacuously. |
| Whole normalized input | Every eligible roll preserves every reading, by N30f. |

## B4. Equal places and equal values

Several distinctions disappear in special cases.

- Equal values are not equal labels. N9b counts distinct labels even when their numerical values coincide.
- Equal physical places are not necessarily equal option indices under N22a.
- Equal before and removed means give zero shift.
- Equal before centres for two bodies give \(S=0\) regardless of the removed means.
- Equal removed means give \(S=0\) regardless of the before centres.
- Parallel differences also give \(S=0\).
- Equal face readings on eligible faces follow from N30e. Equality of the eligible readings alone does not always imply the face condition for arbitrary unnormalized inputs.

For the last point, one eligible face with \(q_1=1\) and \(b=2e_1\) has trivially equal eligible readings. Its input total is \(4\), while the only eligible face reads \(1\).

## B5. Exactness and approximations

All 43 MATHEMATICS items use exact algebra or exact logical claims. No rounding is needed in their successful calculations.

The observation items require separate treatment.

| Reported quantity | Precision finding |
|---|---|
| N30m, \(379\), \(90\%\), \(6.6\times10^{28}\ {\rm yr}\), \(0.264\) | Preserve the printed values and source precision. The complete statistical reconstruction is absent. |
| N46a, \(89\), \(\pm1.5\times10^{-8}\ {\rm s}\) | Preserve the event count and the reported timing window. |
| N46b, \(18/38\), \(20^\circ\), \(7.9\pm0.7\), \(1/250\) | The exact arithmetic conversions are given above. The statistical derivations are unavailable. |
| N46c, one per 10 and one per 11 | The source expressly gives approximate rates. They are not exact empirical equalities. |

The additional numerical claims in section 10.1 admit the following arithmetic checks.

| Document | My result |
|---|---|
| \(4.4\times10^{-7}\) | \(44/100000000=11/25000000\), preserving the originally reported precision |
| \(24\) readings searched | The count is named only. No list of 24 readings is supplied. |
| \(247\) of \(1196\) census rows | \(247/1196=19/92\) |
| Rows outside that group | \(1196-247=949\) |

The reduction of \(247/1196\) follows from \(247=13\cdot19\) and \(1196=13\cdot92\).

None of these arithmetic conversions supplies additional experimental precision.

# C. Consistency and label audit

## C1. Direct inconsistencies

| Items | Finding |
|---|---|
| O10, N15d, N17a, N17c | A partial clock-rate domain is admitted, while the full conservation premise requires every event to lie in its domain. |
| N17g(ii), its concluding sentence, section 10.3 item 3 | Uniqueness at a particular reading does not require injectivity on the whole amount domain. |
| O3, N27a, N27c, N28a, N48a | Zero bodies are included by the setting. The centre calculations divide by a total that then equals zero. |
| N30j, N33c, their REF quotations | The missing-status label conflicts with the report that a premise has fixed the scope. |
| N30k, N30a | The specific Roll setting is mathematically defined here. Its reported retirement is a separate source-status issue. |
| N46a, S46 DIFFERENCE, section 10.1 | The stronger observational description exceeds the printed timing and directional measurements. The document itself states that individual energies were not measured calorimetrically. |
| N25a, N48a | The later item attributes a broader hypothesis inspection to N25a than N25a performs. |
| S23 DIFFERENCE, N27d, N28c | The general statement that a second independent condition is needed for every specified arrangement conflicts with cases where \(S\) vanishes identically. |

## C2. Items contradicting or exceeding their labels

**N1b and N7a.** The two conjunctions give different treatment to A4. The distinction between the conservation premises and additional mathematics used to obtain the momentum conclusion is not consistently maintained.

**N9a.** The negative binding value adds a substantive sign constraint to an item described as naming an object. The constraint is supplied by S11 and O4, so it has a traceable source.

**N14b.** Its DEFINITION label contains several equalities and a quotient-invariance claim whose domains require additional conditions. Its source describes the conversion as an axiom.

**N15d.** Its missing-domain statement is accurate for item 2 alone. It is inaccurate as an unrestricted assertion about the whole document containing N17c.

**N17g.** The concluding claim exceeds the valid proof under its MATHEMATICS label.

**N21f.** Its proof is incomplete for the general first assertion. Its heading also overstates the need for an interval if read as an assertion that a constant momentum function cannot exist on other time sets. The result concerns what follows from zero derivative alone.

**N27a.** The claim to define the three centres for the full body setting fails at zero bodies.

**N30j and N33c.** The conflicting source statuses prevent an unqualified missing-status conclusion.

**N30k.** The supplied quotation expressly reports a defined, retired setting. The item combines definition status with applicability status.

**N30m.** The source separates direct registration from the statistical and model-dependent bound. The OBSERVED label can carry the reported experimental outcome with that qualification. It cannot turn the full inferred bound into a raw registration.

**N30n and N47a.** Both are explicitly named only. They meet the document's weaker reporting convention and do not supply a primary observation.

**N46a.** The event timing is an identified observation. The stronger claim that both totals were independently registered as equal in every one of those events exceeds the supplied measurement description.

**N46b.** The observed directional excess and the imported expected-angle calculation are separately identified. That distinction is necessary throughout the summaries.

**N46c.** The source gives approximate rates. An exact arithmetic evaluation of their nominal ratios does not make the measurements exact.

**N48a.** Its combined MATHEMATICS claim inherits the zero-body domain failure and exceeds the inspected source scope of N25a.

## C3. Section 9 cross-check

The sixteen numbered missing-information entries are identifiable. The following qualifications are necessary.

1. The arrangement beyond its bodies and entries remains unspecified.
2. The potential inventory and its values remain unspecified.
3. The entry-level conversion without a local place remains unspecified.
4. The rate domain is required to be total by N17c. No unconditional sign is supplied.
5. Neither the identification of \(T\) with \(t\) nor whose time \(T\) is follows from the printed mathematical objects.
6. No formal identification of the two quantities denoted by \(\mathcal M\) is printed.
7. A radial limiting statement does not settle the general observer at infinite distance.
8. The force maps and an established momentum formula remain absent. O14 does quote a proposed formula with its UNTRACED status.
9. N19a and N21a choose real moments for their mathematical setting. Whether those moments are the intended full physical setting remains a different question.
10. The electric mode relation is printed. Face-level readings and the baryon object remain unspecified.
11. The mathematical closed-system predicate is absent.
12. The standing-wave connection to all energy entries is absent.
13. The contemporaneous instrument dependencies and subsequent registration formulas are absent.
14. The identity of the content that moves is absent.
15. The frame-to-platform identification is absent.
16. Separate light-energy and internal-space entry membership remains unspecified.

## C4. Section 10 cross-check

**Section 10.1.** The strongest observational statements should be read against the actual reported registrations. Timing, directional excess, rate, statistical upper bound and named-only absence of observed changes have distinct evidential content.

**Section 10.2.** Its list correctly distinguishes the principal conservation premises, the derivative IMPORT and the separately identified assumptions. Its formal interpretation of occurrence remains UNTRACED as reported.

**Section 10.3.** The five note items are correctly counted. S17 contains four occurrences of the flagged source word. The entry associated with recovery of a particular amount repeats N17g's false necessity claim.

The printed occurrence counts for the author's listed sentences are arithmetically consistent:

\[
3+2+1+2+1+2+1+1=13.
\]

The printed list of places containing the vocabulary concerning counting is not exhaustive if applied to all repetitions in definitions, quotations and summaries. It is usable as a list of selected source locations.

**Section 10.4.** The direct algebraic dependencies need several distinctions.

- S14's local assignment of an energy number can be expressed without \(f\). S15's conversion uses \(f\).
- N17b's acceleration relation uses \(\Lambda,m,g\), without \(f\).
- The finite sum, its time equality, the entry cardinality and the sharing identities take their values as supplied. Their calculation has no direct clock-rate dependence.
- Conversion of those values from local readings is a separate dependency.
- Recording the amounts in one observer's units does not itself entail a numerical application of \(f\) when the amounts are already supplied in those units.
- The general filter identities contain no explicit \(f\).
- A zero rate and an undefined rate have different consequences. Zero is a real input to the conversion. An undefined rate gives no conversion value.
- N17c requires a defined rate everywhere even at \(\mathcal M=0\).

## C5. Conservation-premise check

No mathematical item derives the conservation axiom from an independent physical claim.

- N4b describes the families satisfying the time-constancy premise.
- N10b–N12b establish arithmetic and sharing identities.
- N17d–N18a establish consequences and equivalent expressions of the specified product condition.
- N20c establishes an exact timing equivalence in a particular two-step setting.
- N21d–N21e establish an equivalence under the separately declared derivative premise.
- N21g proves a conditional derivative identity.
- N22b–N28c calculate changes under specified filtering hypotheses.
- N30d characterizes preservation for all eligible rolls.
- N30e applies the conservation premise and the occurrence hypothesis.
- N30f proves a restricted identity for whole normalized inputs.
- N30g proves nonimplication from the outcome conditions alone.
- N30h proves the consequence of strengthening occurrence to every input.
- N34b–N37b reuse these conditional results.
- N48a does not establish the requested derivation of momentum and simultaneous energy preservation.

The exact successful results therefore remain available with their printed premises and the domain distinctions identified above.

**Items checked: 116 — MATHEMATICS: 43 — TRUE: 38 — FALSE: 4 — TRUE BUT THE PROOF HAS A GAP: 1.**

**[SOURCE TERM] marks used: 0.**