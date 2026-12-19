# Mathematical audit of version 0.3

**89 items checked. Of the 33 labelled MATHEMATICS, 32 are TRUE and 1 is FALSE as written. None has a missing proof step.**

The false item is **N7a**. It retains the same missing occurrence condition that version 0.3 corrected in N5a. Its own DIFFERENCE line supplies the condition missing from the item.

All three corrections specifically identified in the version history for version 0.3, N5a, N6c and N15a, pass.

## Scope and conventions

I used only the supplied message. I checked the quoted mathematical statements as printed. A citation to an unprinted statement does not count as verification of that statement.

The supplied setting governs the domains of the mathematical claims. In particular, \(0\leq\eta<1\), \(c>0\), and \(F\) is nonempty. I distinguish an empty domain from a domain containing one member.

For each item, **Truth —** means that the item does not carry the MATHEMATICS label. Its applicable definition, premise, absence or scope check follows instead.

The comparison for an individual item concerns that item's contribution to its sentence. The assessment after each group concerns the complete printed DIFFERENCE passage.

All recalculations below are exact.

# Preliminary check of section 0

| Object | Finding |
|---|---|
| \(E\) | \(\mathbb R\times\mathbb R^3\) lists time first, while \(X=(x,y,z,s)\) lists the scaled time last. These descriptions require the coordinate identification \( (t,(x,y,z))\mapsto(x,y,z,ct)\). It is invertible because \(c>0\). |
| Dimension of \(E\) | Document \(4\). Recomputed \(1+3=4\), under the stated chart premise. |
| \(G\) | The three real dimensions are \(2^2-1=3\), \(3^2-1=8\), and \(1\). Document \(12\). Recomputed \(3+8+1=12\). |
| \(H\) | The displayed generators commute, each has order \(3\), and equality of two products determines both exponents modulo \(3\). Document \(9\). Recomputed \(3^2=9\). |
| \(G/H\) | The finite quotient has dimension \(12\). Its compactness, connectedness and manifold structure are supplied in section 0. The full GEO proofs are not printed. |
| \(E\times G/H\) | Document \(16\). Recomputed \(4+12=16\), conditional on the chart premise. |
| Blocks | The displayed list contains eight block names, with \(M3,1\) read as one name. There are seven other names. The correspondence with the newer geometry is absent. |
| Wave values | \(V\) is unspecified. Assertions about addition, a norm or nonzero values of the general wave require additional structure on \(V\). |
| P2 data | Section 0 names \(U,\tau,\delta_i\) and the path sums without fully specifying their types. N1f supplies enough quoted information for its zero-step calculation. |
| Option vectors | The finite-dimensional complex setting and the squared norm suffice for N1a–N1c. The finite-dimensional space may have dimension zero. |
| Shares | Section 0 does not require \(\sum_o p_o=1\). N6a–N6c do not need that requirement. |
| Frames | No order, successor, duration or map to real time is supplied on \(F\). |
| Event | A component has no input when \(O=\varnothing\). If some \(W_i=\varnothing\), a configuration on nonempty \(F\) need not exist. |
| Pairing | The finite-packet formula uses real wave vectors and real frequencies, as required by its real phases. Their types should be understood from the displayed expression. |
| Domain | \(B_P(t)\) can be empty at some or every time. The formula for \(\mathcal D_P\) alone imposes no nonemptiness or coverage requirement. |
| Reused symbols | \(s,F,I,G,E,V,o,c\) have multiple uses. Local specifications generally distinguish them. The exceptions concerning \(o\) and the volume \(V\) are recorded below. |

The version-history arithmetic also checks:

- Document \(30+3=33\). Recomputed \(33\).
- Document \(24+4+5=33\). Recomputed \(33\).
- Document \(89+9+3=101\). Recomputed \(101\).

These equalities verify the reported counts internally. The earlier audits themselves are unavailable for comparison.

# 1. A5 as the register has it

## S1 — The collapse occurs

### N1a

1. **Well formed — YES.** The restriction \(Q_{\rm pass}>0\) protects the denominator.
2. **Truth —** Definition. Every indicated quotient is defined under that restriction.
3. **Comparison — M SAYS SOMETHING ELSE.** It defines odds conditional on a positive total.
4. **Uncarried —** Occurrence itself.

### N1b

1. **Well formed — YES.** A universal assertion about collapses is meaningful even when there are none. The draw is taken as a premise.
2. **Truth —** Model premise. Its quoted OC wording supports the common-label and nonempty-choice assertions at a collapse.
3. **Comparison — M SAYS MORE AND LESS in separate respects.** Using the requested single classification, **M SAYS SOMETHING ELSE**. It specifies properties of each collapse without asserting that one exists.
4. **Uncarried —** Existence of a collapse.

### N1c

1. **Well formed — YES.**
2. **Truth — TRUE.** Write \(a_o=\|B_o\|^2\geq0\). A finite sum of these terms is positive exactly when one term is positive. This is equivalent to a passing label with \(b_o\ne0\).

   Recalculation:

   | Document | Recomputed |
   |---|---|
   | \(0\leq\operatorname{odds}(o)\leq1\) | \(0\leq a_o/Q_{\rm pass}\leq Q_{\rm pass}/Q_{\rm pass}=1\) |
   | Sum \(1\) | \(\sum_o a_o/Q_{\rm pass}=1\) |
   | Empty sum \(0\) | \(0\) |
   | All passing vectors zero gives \(0\) | \(\sum_o0=0\) |

   The empty set, no passing labels, zero-dimensional vector space and a single nonzero passing label all satisfy the printed result. In the last case that label has odds \(1\).

   The Lean statements are named only. The printed proof suffices.
3. **Comparison — M SAYS MORE.** It establishes normalization and identifies the positive support.
4. **Uncarried —** Occurrence.

### N1d

1. **Well formed — YES.** The induction uses \(u\in[0,1]\) and nonnegative integers \(m\) with \(mu\leq1\).
2. **Truth — TRUE.** The proof establishes the zero value, rational values, monotonicity and the extension to all real arguments in the interval.

   | Document | Recomputed |
   |---|---|
   | \(h(0)=2h(0)\) | \(h(0)=h(0)+h(0)\), hence \(h(0)=0\) |
   | \(h(1/n)=1/n\) | \(nh(1/n)=h(1)=1\) |
   | \(h(m/n)=m/n\) | \(mh(1/n)=m/n\) |
   | \(h(p)=p\) | \(r\leq h(p)\leq r'\) for every rational enclosure of \(p\) |

   Both endpoints and \(n=1\) are covered. No continuity premise is needed.
3. **Comparison — M SAYS MORE.** It establishes uniqueness of a chance function from three hypotheses.
4. **Uncarried —** Occurrence and the applicability of those three hypotheses to collapse.

### N1e

1. **Well formed — GAP.** The formula is meaningful by reference to P2. The general step table, signed steps and turn factors are not fully typed before this item. N1f subsequently quotes the relevant path formulas.
2. **Truth —** Definition. A point \(o\) exists because \(\Omega\) is nonempty.
3. **Comparison — M SAYS SOMETHING ELSE.** It identifies a collapse with a starting point of a path sum.
4. **Uncarried —** Occurrence and any identification of this point with the drawn label.

### N1f

1. **Well formed — YES for the stated zero-step calculation.** The quoted definitions resolve all cases needed for that calculation.
2. **Truth — TRUE.** The v0.2 proof closes the earlier omission.

   There are \(|\Omega|\) maps from \(\{0\}\) to \(\Omega\), exactly one beginning at \(o\). It ends at \(o\).

   | Document | Recomputed |
   |---|---|
   | Empty step product \(1\) | \(\prod_{k=1}^{0}U(\cdots)=1\) |
   | \(r=0\) | No signed steps, hence \(r=0\) |
   | Turns \(0\) | No consecutive nonzero signed steps |
   | \(\tau_i^0=1\) | \(1\), including \(\tau_i=0\) by the quoted convention |
   | Empty coordinate product \(1\) | \(1\) |
   | \(G_0^\tau(o,o)=1\) | One term of value \(1\) |
   | \(G_0^\tau(b,o)=0\) for \(b\ne o\) | Empty sum \(0\) |

   The calculation covers one point, arbitrarily many points, no coordinates and arbitrarily many coordinates.
3. **Comparison — M SAYS MORE.** It gives exact zero-step values.
4. **Uncarried —** Occurrence and the physical interpretation of index zero as a collapse in real time.

### N1g

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. No other item supplies a distinguished identification or correspondence between \(O\) and \(\Omega\).
3. **Comparison — M SAYS SOMETHING ELSE.** It records the missing correspondence.
4. **Uncarried —** Occurrence.

The mathematical existence of some functions between particular sets is separate from the absence of a specified correspondence.

### N1h

1. **Well formed — YES.**
2. **Truth —** NOT FIXED. The quoted MAP entry supports this status. N1a supplies abstract data for options without fixing their physical meaning.
3. **Comparison — M SAYS SOMETHING ELSE.**
4. **Uncarried —** Occurrence and the physical identity of an option.

**S1 DIFFERENCE — Correct, with two qualifications.**

- The v0.3 distinction between deriving occurrence and taking successive collapses as given is correct.
- N1d has no dependence on a finite option set. Its theorem is about all \(p\in[0,1]\).
- N1b includes the common label across blocks and frames, another addition to S1 that the DIFFERENCE passage does not separately identify.
- The point object is introduced by definition. Its zero-step property does not establish a physical localization event.

---

## S2 — As finely as granularity allows

### N2a

1. **Well formed — YES.** The v0.2 positive-denominator restriction is present.
2. **Truth — TRUE.**

   Document \(0/Q_{\rm pass}=0\). Recomputed \(0/Q_{\rm pass}=0\) for \(Q_{\rm pass}>0\).

   When \(Q_{\rm pass}=0\), \(B_o=0\) still holds at every failing label. The odds of the first form are undefined. Empty \(O\) contains no label to test.
3. **Comparison — M SAYS LESS.** It establishes exclusion by a test.
4. **Uncarried —** The meaning of fineness and its relation to Granularity.

### N2b

1. **Well formed — YES.** The hypotheses imply \(O\ne\varnothing\), \(K\ne\varnothing\) and \(0<s\leq1\).
2. **Truth — TRUE.** All three parts follow.

   | Document | Recomputed |
   |---|---|
   | \(1/s\geq1\) | \(0<s\leq1\Rightarrow1/s\geq1\) |
   | \(\sum Q_o=1\) | \(s/s=1\) |
   | Cross-products | \(P_iP_j/s=P_jP_i/s\) |
   | Converse | \(Q'_is=P_i\sum_{j\in K}Q'_j=P_i\) |
   | Passing mass | \(s=Q_{\rm pass}/\sum_o\|b_o\|^2\) |

   The converse handles zero individual probabilities without division by them. At \(s=1\), every retained probability is unchanged. At \(s<1\), precisely the positive retained probabilities increase strictly.

   A stronger identity is
   \[
   Q_i-P_i=\frac{P_i(1-s)}s,\qquad i\in K.
   \]
3. **Comparison — M SAYS MORE.** It characterizes the unique renormalization preserving the displayed products.
4. **Uncarried —** The origin of the test and any measure of fineness.

### N2c

1. **Well formed — YES.** This introduces an infinite sequence of configurations and their differences. It supplies no relation between different packet pairings beyond their indexing.
2. **Truth —** Definition. Successive collapses are assumed in this setting.
3. **Comparison — M SAYS MORE.** It introduces an indexed sequence and a four-coordinate displacement.
4. **Uncarried —** Why this displacement expresses the finest permitted change.

### N2d

1. **Well formed — YES as a premise about steps.** The identification of passing successors with the finite option labels remains unspecified.
2. **Truth —** Model premise. It imposes membership and minimality separately. The quoted material assigns the stated provenance to NEAREST.
3. **Comparison — M SAYS MORE.** It gives a particular minimization criterion.
4. **Uncarried —** The derivation of that criterion from Granularity and a corresponding internal-space criterion.

### N2e

1. **Well formed — YES.** Membership supplies nonemptiness, and \(d_c\geq0\).
2. **Truth — TRUE.** If \(D_k=\{d_c(s):s\in\mathrm{Pass}_k\}\), membership gives
   \[
   \inf D_k\leq d_c(s_k).
   \]
   Minimality gives
   \[
   d_c(s_k)\leq\inf D_k.
   \]
   Equality follows. The minimum is attained. Equal minima and singleton passing sets cause no exception.
3. **Comparison — M SAYS MORE.** It derives the attained-infimum statement from N2d.
4. **Uncarried —** The origin of N2d and any internal-space fineness.

### N2f

1. **Well formed — YES.**
2. **Truth — TRUE.** Closedness follows by continuity. The restricted set is nonempty, closed and bounded in a finite-dimensional real space. The extreme-value theorem applies. The origin is excluded by \(1>\eta\).

   Recomputed bounds:
   \[
   d_c(x,t)\leq L
   \ \Longrightarrow\
   \|x\|\leq L,\quad |t|\leq L/c.
   \]

   The proof works at \(\eta=0\), for arbitrary norms, disconnected passing sets and ties. No assertion is made for an empty passing set.

   For a finite packet,
   \[
   A(0,0)=\sum_jr_j e^0=\sum_jr_j=1,
   \]
   agreeing with the document.

   The same proof works in every finite spatial dimension. Strict positivity actually requires only that the origin be excluded from the closed passing set.
3. **Comparison — M SAYS MORE.** It establishes existence and positivity under explicit conditions.
4. **Uncarried —** Universal existence of a passing step and any common positive lower bound over all packets.

### N2g

1. **Well formed — YES.** The pairings are given for all indices. The step construction treats them as fixed data.
2. **Truth — TRUE.** Both directions of the equivalence hold.

   If two distances differ at one index, choose the longer step there and a passing step elsewhere. Recursive addition realizes the entire sequence. Conversely, when all distances agree separately at each index, every passing step is least.

   This proof does not depend on the toy calculation. Arbitrary nonempty passing sets require the usual countable selection principle. For the finite-packet case one can also use compact sets of minimizing steps.

   **Toy calculation**

   Set \(\Delta\omega=\omega_2-\omega_1\), with \(\Omega_\Delta=|\Delta\omega|>0\). Then
   \[
   A(x,t)=e^{i(k\cdot x-(\omega_1+\omega_2)t/2)}
           \cos(\Delta\omega t/2).
   \]

   | Document | Recomputed |
   |---|---|
   | \(r_1=r_2=1/2\) | \(1/2+1/2=1\) |
   | \(|A|=|\cos(\Omega_\Delta t/2)|\) | \(|\cos(\Omega_\Delta t/2)|\) |
   | \(t_\eta=2\arccos(\eta)/\Omega_\Delta\) | \(2\arccos(\eta)/\Omega_\Delta\) |
   | Least distance \(ct_\eta\) | \(2c\arccos(\eta)/\Omega_\Delta\) |
   | Two indicated minimizers | Exactly \((0,t_\eta)\) and \((0,-t_\eta)\) |
   | \(|\cos(3\pi/2)|=0\) | \(0\) |
   | Longer distance \(3c\pi/\Omega_\Delta\) | \(3c\pi/\Omega_\Delta\) |
   | \(3\pi/\Omega_\Delta>\pi/\Omega_\Delta\geq t_\eta\) | Exact, since \(0<\arccos(\eta)\leq\pi/2\) |

   At \(\eta=0\), the minimum is \(c\pi/\Omega_\Delta\), and the indicated longer distance is exactly three times the minimum. For \(0<\eta<1\), it exceeds three times the minimum.

   Multiplication by phase factors preserves every squared coefficient and therefore every share, provided the original total is positive. The v0.2 qualification about keeping the same wave vectors and frequencies is sufficient.

   The separate PR example gives \(\pi/(2\Omega)\) and \(3\pi/(2\Omega)\), whose ratio is exactly \(3\) for \(\Omega>0\). Its packet and Lean proof are unprinted, so the asserted passing and minimality in that example cannot be independently checked.
3. **Comparison — M SAYS MORE.** It distinguishes passing from minimizing and gives an exact criterion for their separation.
4. **Uncarried —** The physical identification of the passing sets and Granularity.

### N2h

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. No item gives a mathematical comparison of fineness with an internal space.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The internal fineness clause.

### N2i

1. **Well formed — YES.** The four-coordinate step and the missing internal displacement are distinguishable.
2. **Truth —** NOT STATED ON FILE. No item supplies the combined length or a step displacement in \(G/H\). N19d supplies possible maps of \(G/H\), without supplying a step length.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Internal displacement and its contribution to fineness.

The v0.2 removal of the claim that every length requires a metric is appropriate.

### N2j

1. **Well formed — GAP in the secondary notation.** The threshold \(\eta\) is defined. The relation of \(\eta_{\max}\) to it and the mathematical content of \(\mathcal A_a\) are not supplied.
2. **Truth —** NOT FIXED. The quotations support disagreement about the threshold and the missing tie to Granularity. A conditional reading giving \(\eta_{\max}=0\) does not fix the general case.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The actual threshold and test associated with Granularity.

**S2 DIFFERENCE — Substantially correct.**

The v0.3 qualification concerning ratios is correct. The product identity remains meaningful for zero odds.

Four distinctions need recording:

- N2f needs the stated continuity and nonemptiness conditions. Its positive-minimum conclusion also uses exclusion of the origin.
- NEAREST adds a restriction to passing precisely in settings admitting unequal passing distances. N2g includes settings in which it adds none.
- The positive minimum for an individual packet supplies no common positive floor. Indeed the toy family has minimum \(2c\arccos(\eta)/\Omega_\Delta\), whose infimum over unrestricted \(\Omega_\Delta>0\) is \(0\).
- The finite label set and the possibly infinite set of passing displacements have no specified correspondence.

The common floor attributed to another document is cited only.

---

## S3 — At all times

### N3a

1. **Well formed — YES.** A component receives and returns a function on all of \(F\).
2. **Truth —** Definition. The identity and many maps changing values belong to the type.
3. **Comparison — M SAYS LESS.** The function type gives access to every frame.
4. **Uncarried —** Actual change at every frame, and occurrence at every moment.

### N3b

1. **Well formed — YES.** One real \(T\) and one label are supplied for an event.
2. **Truth —** Model premise. The quoted OC wording supplies the common-label interpretation.
3. **Comparison — M SAYS MORE.** It adds a shared time and shared label to the all-frames reading.
4. **Uncarried —** Existence of a collapse at every moment and the identification of frames with real times.

### N3c

1. **Well formed — YES.** The assertion uses a fixed configuration and a common fixed event time.
2. **Truth — TRUE.** Let \(m=|\mathrm{Choice}|\) and \(n=|F|\). The first set is an image of an \(m\)-element set. In the alternative construction, two different assignments disagree at some frame, where the injectivity hypothesis distinguishes their outcomes.

   | Document | Recomputed |
   |---|---|
   | At most \(m\) | \(|\operatorname{im}(o\mapsto z^o)|\leq m\) |
   | Separate assignments \(m^n\) | \(m^n\) |
   | \(m^n\geq m^2>m\), \(m,n\geq2\) | \(m^n\geq m^2=m+m(m-1)>m\) |
   | Smallest strict case | \(2^2=4>2\) |

   For \(m=0,n\geq1\), both counts are \(0\). For \(m=1\), both are \(1\). For \(n=1\), the separate count is \(m\). Empty \(F\) is excluded by section 0. Extending the combinatorial statement to empty \(F\) gives one empty assignment, including when \(m=0\).

   Empty \(I\) prevents the distinguishability hypothesis when \(m\geq2\).
3. **Comparison — M SAYS MORE.** It supplies a conditional count distinguishing two constructions.
4. **Uncarried —** Temporal occurrence and any requirement of actual changes.

### N3d

1. **Well formed — GAP in the time notation.** \(t+1\) needs an interpretation on \(F\) that section 0 does not supply. The tick is identified as an unspecified quantity.
2. **Truth —** NOT FIXED. No other item fixes the next-frame value or tick. The cited quotations support this.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The next-frame result and actual timing.

### N3e

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. No item explicitly joins general \(F\) to the real time coordinate. N13a has three numerical times without establishing such a join.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Whether all frames cover all real times.

**S3 DIFFERENCE — Correct, with one logical distinction.**

The v0.3 restriction concerning labels and nontrivial value sets is correct. N15a proves that each individual frame can change at a specified input. Simultaneous change at every frame is a stronger statement that also follows.

For distinct \(u,v\in W_i\), the map sending a value \(u\) to \(v\) and every other value to \(u\) has no fixed value. Applying it pointwise changes every frame simultaneously. The identity changes none.

Those are facts about the given function type. Neither establishes actual changes.

The sequence in N2c indexes collapses without assigning their event times. Its configurations do contain a real coordinate, which has no supplied identification with event time \(T\).

---

## S4 — How it works is out of scope

### N4a

1. **Well formed — YES.**
2. **Truth —** Scope check passes. No item supplies the actual draw.
3. **Comparison — AGREES** for the named part of the exclusion.
4. **Uncarried —** None within its assigned scope.

### N4b

1. **Well formed — YES** as a list of excluded subjects.
2. **Truth —** Scope check passes. The abstract component examples elsewhere are not assigned as the actual collapse components.
3. **Comparison — AGREES** for the named exclusions.
4. **Uncarried —** None within its assigned scope.

### N4c

1. **Well formed — YES** as a scope designation.
2. **Truth —** Scope check passes. No item supplies the excluded account.
3. **Comparison — AGREES** for this exclusion.
4. **Uncarried —** None within its assigned scope.

### N4d

1. **Well formed — YES.**
2. **Truth —** Scope check passes. REF is quoted. The underlying acceptance message is named only. No item constructs the excluded analyser.
3. **Comparison — AGREES** for this exclusion.
4. **Uncarried —** None within its assigned scope.

**S4 DIFFERENCE — Correct.** The event type, abstract examples, odds, tests, minimality premise and totals can all be distinguished from the excluded subjects. The v0.2 qualification concerning N15a, N19c and N20b is accurate.

# 2. Occurrence and odds

## S5

### N5a

1. **Well formed — YES.** The v0.3 phrase “At a collapse” supplies the previously missing condition.
2. **Truth — TRUE.** N1b applies at that collapse, so Choice is nonempty. N1c gives positivity and normalization.

   | Document | Recomputed |
   |---|---|
   | \(Q_{\rm pass}>0\) | At least one strictly positive squared norm |
   | Sum over Choice \(1\) | \(Q_{\rm pass}/Q_{\rm pass}=1\) |
   | Sum off Choice \(0\) | \(\sum_{o\notin\mathrm{Choice}}0=0\) |

   When every label belongs to Choice, the last sum is empty and equals \(0\). Empty \(O\) cannot satisfy N1b at a collapse.
3. **Comparison — AGREES** for the conditional normalization argument.
4. **Uncarried —** The assertion that a future collapse is certain, independently of its occurrence being assumed.

**S5 DIFFERENCE — Correct with a qualification.** The premise supplies the positive denominator at a collapse. The sum of one follows from the quotient definition. Occurrence by itself, without N1b's nonempty-choice clause, supplies no such denominator.

The additional grounds attributed to the following message are not printed in full.

---

## S6

### N6a

1. **Well formed — YES.** The restriction \(Z>0\) is sufficient.
2. **Truth —** Definition. An empty option set, all-zero mask or zero shares at every passing option gives \(Z=0\) and no defined second-form probability.
3. **Comparison — M SAYS MORE.** It specifies a multiplicative weighting and normalization.
4. **Uncarried —** The derivation of the weights from Geometry, the test from Granularity and the particular example's labels.

### N6b

1. **Well formed — YES.** The v0.2 fixed-data conditions prevent unrelated quantities changing during the comparison.
2. **Truth — TRUE.** Nonnegative summands normalize to one. Since \(w_i>0\), positive numerator is equivalent to \(m_i=1,p_i>0\).

   | Document | Recomputed |
   |---|---|
   | \(\sum_iP_i=1\) | \(Z/Z=1\) |
   | \(P_i=a/(a+R)\) | \(a=p_iw_i\) |
   | Derivative in \(a\), \(R/(a+R)^2\) | \(((a+R)-a)/(a+R)^2=R/(a+R)^2\) |
   | \(R=0\) gives \(1\) | \(a/a=1\) |

   Directly,
   \[
   \frac{\partial P_i}{\partial w_i}
   =\frac{p_iR}{(p_iw_i+R)^2}.
   \]
   This is strictly positive exactly when \(R>0\) under the stated hypotheses. One occupied passing option gives the constant probability \(1\).
3. **Comparison — M SAYS MORE.** It establishes normalization, support and strict monotonicity with its exact exception.
4. **Uncarried —** The physical assignment of the weights and mask.

### N6c

1. **Well formed — YES for the equivalence.** In the source comparison the volume scale \(V\) is a positive real number, distinct from section 0's unspecified wave-value set also denoted \(V\). The identification of action with squared norm is used in the application.
2. **Truth — TRUE.** Positive sums exclude an empty \(K\) and identically zero vectors. Cross-multiplication yields
   \[
   a_o\sum_Kv=v_o\sum_Ka,
   \]
   so the common constant is uniquely
   \[
   c=\frac{\sum_Ka}{\sum_Kv}>0.
   \]

   Individual zero terms cause no difficulty. The two normalized arrays can agree only when their zero positions agree.

   For the application,
   \[
   K=\{o:\mathrm{passes}(o)\},\qquad
   c=\frac{Q_{\rm pass}}Z.
   \]

   The v0.3 restriction to passing options is exact. Failing options may have arbitrary unequal underlying unmasked weights.

   For one passing option with positive totals, both probabilities are \(1\). If either denominator is zero, the asserted application does not apply.

   If \(\mathrm{vol}_i=Vp_iw_i\) with \(V>0\), the constant multiplying volume is \(Q_{\rm pass}/(VZ)\). The quoted Lean result is described as having stronger hypotheses. Its complete statement is unprinted.
3. **Comparison — M SAYS MORE.** It identifies the exact compatibility condition for two different probability formulas.
4. **Uncarried —** A derivation of that proportionality from Geometry.

### N6d

1. **Well formed — YES** by reference to N6c and the quoted local-factor description.
2. **Truth —** NOT FIXED. N6c proves an equivalence without establishing that either side holds physically. No other item supplies the multi-body factors.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The actual geometric origin and general form of the weights.

### N6e

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. No item specifies a local factor or physical volume on \(G/H\).
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The internal weighting.

**S6 DIFFERENCE — Partly correct.**

- The mask and multiplicative weights agree with the printed formulas.
- The example has \(100\) sides, with three distinct named missing sides \(2,6,7\), plus an unspecified number of others. Removing the three named sides alone leaves \(100-3=97\). The final count cannot be computed.
- The exact agreement condition is proportionality on the passing set under the common-mask and positive-denominator hypotheses. The unqualified reference to REGION-ACTION can suggest a condition on all options, which N6c no longer requires.
- N6b's strict-increase result and its one-competitor exception are additional mathematics omitted from the DIFFERENCE passage.
- The asserted attribution of the factors to Geometry rests on the quoted OC statement.

---

## S7

### N7a

1. **Well formed — GAP.** The item lacks an occurrence condition. Under N1b alone, there need be neither a drawn label nor defined odds.
2. **Truth — FALSE.**

   **Counterexample class.** Consider every setting in which no collapse occurs, \(Q_{\rm pass}=0\), and at least one label fails the test. N1b is satisfied vacuously. The displayed sum contains an undefined quotient. There is also no drawn label.

   **Smallest concrete instance with a failing label.**
   \[
   O=\{a\},\qquad
   \mathrm{passes}(a)=\mathrm{false},\qquad
   b_a=0\in\mathbb C.
   \]
   Take no collapses.

   | Quantity | Recomputed |
   |---|---|
   | Choice | \(\varnothing\) |
   | \(B_a\) | \(0\) |
   | \(Q_{\rm pass}\) | \(0\) |
   | Claimed sum \(0\) | \(\operatorname{odds}(a)=0/0\), undefined |

   With \(O=\varnothing\), the drawn-label clause already lacks an object, although the empty sum itself is \(0\).

   The precise invalid step is the claim that N1b gives \(Q_{\rm pass}>0\) without an occurrence assumption.

   At a collapse, all three conclusions follow. Independently of occurrence, the inclusion of Choice in the passing set always follows from its definition.
3. **Comparison — M SAYS MORE.** It adds zero odds for failing labels to the conditional passing requirement.
4. **Uncarried —** The identification of passing options with the options supplied by Granularity.

**S7 DIFFERENCE — Its occurrence qualification is correct.** The DIFFERENCE passage recognizes the exact condition omitted by N7a. It therefore describes a valid conditional result that the printed item does not state with sufficient hypotheses.

The passing but zero-vector exception is correctly identified.

# 3. Fineness

## S8

### N8a

1. **Well formed — GAP in the explanatory dependency.** The mathematical meaning of an internal fineness comparison is explicitly absent. The assertion that a standing wave needs particular closed paths relies on a trip-domain account that is named only.
2. **Truth —** NOT STATED ON FILE. No other item specifies that comparison or the required trip domain.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The exclusion of finer changes, the claimed impossibility of the indicated standing wave, and the distinction between actual and possible exclusion.

### N8b

1. **Well formed — YES.** The group, subgroup, quotient and relevant lifting conclusion are supplied.
2. **Truth — TRUE.** The v0.2 proof establishes the factor count and then the endpoint consequence for a lifted path.

   With exponents modulo \(3\),
   \[
   h_1^ah_2^b=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
   \]

   | \((a,b)\) | Nonidentity factors | Document count | Recomputed count |
   |---|---|---:|---:|
   | \((0,0)\) | None | 1 | 1 |
   | \((1,0),(2,0)\) | Spin and colour | 2 | 2 |
   | \((0,1),(0,2)\) | Colour and electric | 2 | 2 |
   | \((1,2),(2,1)\) | Spin and electric | 2 | 2 |
   | \((1,1),(2,2)\) | All three | 2 | 2 |

   Document \(8\) nonidentity elements. Recomputed \(2+2+2+2=8\). Including the identity gives \(9\).

   For a closed path with lift beginning at \(g\), its endpoint belongs to \(gH\). Failure to close gives \(h\ne e\). In each nonidentity factor, cancellation in the group gives distinct endpoints. Those factor paths are nonconstant.

   The quoted GEO lifting statement supplies the necessary lifting fact. Closure of the projected path alone suffices to establish the endpoint relation once a lift is given.
3. **Comparison — M SAYS SOMETHING ELSE.** It concerns the factor movement of a lifted closed path.
4. **Uncarried —** Granularity's prohibition, standing-wave fineness and the proposed collapse criterion.

**S8 DIFFERENCE — Correct about the absence of a link.** The missing distinction is between failure of a lift to close and a general prohibition against movement in one factor. N8b concerns the former only. N19d explicitly exhibits single-factor maps.

The final standing-wave assertion of S8 has no mathematical test here.

---

## S9

### N9a

1. **Well formed — YES.** NEAREST is specified in N2d.
2. **Truth —** NOT STATED ON FILE. No item derives NEAREST from the other definitions. N2e assumes it. N2f establishes existence. N2g establishes the exact limitation of passing alone.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Absolute unprovability and the author's assessment of fundamentality.

**S9 DIFFERENCE — Correct within the supplied material.** N2g establishes failure of the implication from passing alone. It does not establish independence from every possible collection of additional premises.

The PR claim concerning two further statements is named and summarized. The two statements and their proof are unavailable here.

---

## S10

### N10a

1. **Well formed — GAP in the physical specification.** The single-particle measuring frame is named. Its relation to other frames and its mathematical construction are absent.
2. **Truth —** Model premise. The quoted REG text directly supports the chosen frame and units.
3. **Comparison — M SAYS LESS.** It concerns the coordinates of the step.
4. **Uncarried —** The general consistency justification and the requirement concerning all measured values.

### N10b

1. **Well formed — YES** as two identified missing specifications.
2. **Truth —** NOT STATED ON FILE. No item supplies either the multiple-particle reference frame or a conversion between reference frames.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The general reference-frame requirement and its justification.

**S10 DIFFERENCE — Correct.** The v0.2 removal of the extra identification of frames is justified by the supplied information. The two quoted measurement descriptions differ. Their mathematical relationship is unspecified.

---

## S11

### N11a

1. **Well formed — YES by reference**, subject to the general P2 data limitation in N1e.
2. **Truth —** Definition. The two levels use finite nonempty subsets of their respective spaces.
3. **Comparison — M SAYS LESS.** It identifies possible point domains.
4. **Uncarried —** Actual localization at every collapse and action over every time.

### N11b

1. **Well formed — YES with a notation inconsistency.** The item explicitly declares \(o=(X_0,\xi_0)\), overriding section 0's incomplete list of exceptions for the letter \(o\).
2. **Truth — TRUE.** The v0.2 addition of one-to-one continuity is essential and sufficient.

   | Document | Recomputed |
   |---|---|
   | Wave at the starting point \(1\) | \(1\) by N1f |
   | Wave at every other sampled point \(0\) | \(0\) by N1f |
   | Event coordinates \(4\) | \(3+1=4\) |
   | Representatives \(9\) | \(3\cdot3=9\) |
   | Internal dimension \(12\) | \(3+8+1=12\) |
   | Total dimension \(16\) | \(4+12=16\) |

   Each representative is \(gh\) with \(h\in H\). Invertibility of \(g\) makes this correspondence injective.

   The quoted manifold premise and invariance of domain give an open image for a continuous injection into \(\mathbb R^{12}\). Compactness gives a compact, hence closed, image. The image is nonempty. Connectedness of \(\mathbb R^{12}\) would force it to be all of \(\mathbb R^{12}\), contradicting its noncompactness.

   The local existence of such coordinates follows from the stated manifold structure. GEO N9f's full proof is unprinted.
3. **Comparison — M SAYS MORE.** It gives representative counts and a global coordinate obstruction alongside the zero-step statement.
4. **Uncarried —** Physical localization at every collapse, zero values outside the sampled \(\Omega\), and action over every real time.

### N11c

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. No item selects the particular finite set or step table of the intended Level 3 application.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The actual finite realization of the stated localization.

**S11 DIFFERENCE — Correct, including both v0.2 corrections.**

The compactness argument for \(G/H\) does not establish the same assertion for \(E\times G/H\). The Level 2 citation to N1f is correct.

Two further distinctions matter:

- The sampled wave is defined on \(\Omega\). Its zero values on the remainder of that finite set supply no values at unsampled points.
- One point of the quotient has nine representatives. These do not constitute nine locations of the quotient wave.

The historical October comparison is cited only.

# 4. All times and simultaneity

## S12

### N12a

1. **Well formed — YES.** The denominator is explicitly positive. Empty input and all-zero shares are excluded.
2. **Truth —** Definition. It produces a vector of \(\mathbb R^3\).
3. **Comparison — M SAYS LESS.** It supplies a spatial centre for given weighted places.
4. **Uncarried —** Its assignment to the next frame, its identification with mass, and how motion is carried.

### N12b

1. **Well formed — YES.**
2. **Truth — TRUE.** The normalized weights
   \[
   \lambda_i=\frac{p_iw_i}{\sum_jp_jw_j}
   \]
   are nonnegative, sum to \(1\), and vanish exactly where \(p_i=0\).

   | Document | Recomputed |
   |---|---|
   | \(\sum_i\lambda_i=1\) | \(\sum_ip_iw_i/\sum_jp_jw_j=1\) |
   | Common positive factor cancels | \(w\sum_ip_ix_i/(w\sum_ip_i)=\sum_ip_ix_i/\sum_ip_i\) |
   | Shift \(D\) | \(\sum_i\lambda_iD=D\) |

   A single occupied place gives that place exactly. Repeated places and zero shares cause no issue. The translation proof holds for any finite real vector-space dimension.
3. **Comparison — M SAYS MORE.** It proves convexity, cancellation and translation properties.
4. **Uncarried —** Any temporal transmission or assignment to \(t+1\).

### N12c

1. **Well formed — YES.** The proposed vector arithmetic is distinguished from the available structure on \(G/H\).
2. **Truth —** NOT STATED ON FILE. No item defines an internal centre. GEO N9i is named for the assertion about the natural group structure. N19d also demonstrates an obstruction to arbitrary right multiplication.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** An internal centre and its relationship to the subsequent frame.

**S12 DIFFERENCE — Correct, with two omissions.**

The centre has exactly three spatial components and no time coordinate. No item identifies \(p_iw_i\) with mass. No item establishes that a motion-encoding alternative is impossible.

The existence of the identity component remains decisive for the distinction between access to every frame and actual change.

---

## S13

### N13a

1. **Well formed — YES.** The two readings are explicitly separated. MEM-3's alternative reading is quoted.
2. **Truth — TRUE.** All printed arithmetic is correct.

   **Changes at the three times**

   | \(t\) | Before | After (i) | Document change (i) | Recomputed (i) | After (ii) | Document change (ii) | Recomputed (ii) |
   |---:|---:|---:|---:|---:|---:|---:|---:|
   | \(-1\) | \(-1\) | \(-0.56\) | \(0.44\) | \(0.44\) | \(-0.56\) | \(0.44\) | \(0.44\) |
   | \(0\) | \(0\) | \(0.5\) | \(0.5\) | \(0.5\) | \(0.5\) | \(0.5\) | \(0.5\) |
   | \(1\) | \(1\) | \(0.52\) | \(-0.48\) | \(-0.48\) | \(1.52\) | \(0.52\) | \(0.52\) |

   **Successive differences**

   | Reading | Document | Recomputed |
   |---|---|---|
   | Before | Linear motion | \(0-(-1)=1,\quad1-0=1\) |
   | (i) | \(1.06,\ 0.02\) | \(0.5-(-0.56)=1.06,\quad0.52-0.5=0.02\) |
   | (ii) | \(1.06,\ 1.02\) | \(0.5-(-0.56)=1.06,\quad1.52-0.5=1.02\) |

   The exact second differences are
   \[
   0.02-1.06=-1.04,\qquad
   1.02-1.06=-0.04.
   \]
   Neither is zero.

   **Differences from the proposed common change \(0.5\)**

   | Reading | Signed differences | Absolute differences |
   |---|---|---|
   | (i) | \(-0.06,0,-0.98\) | \(0.06,0,0.98\) |
   | (ii) | \(-0.06,0,0.02\) | \(0.06,0,0.02\) |

   Both readings exclude one common translation. Both exclude collinearity of the three resulting positions as functions of time.

   The three times are explicitly the supplied numerical case. The general test used here is valid for every equally spaced triple.
3. **Comparison — M SAYS MORE.** It establishes unequal changes and unequal successive slopes under both readings.
4. **Uncarried —** Effects at all other past and future times, simultaneity, and a quantitative meaning of closeness.

### N13b

1. **Well formed — YES with an ambiguity in the object of the absence claim.** The author's printed reading and his intended reading are distinguishable.
2. **Truth —** NOT STATED ON FILE for the unresolved intention. The printed reading is explicitly stated elsewhere in S13 and N13a. The document correctly records \(0.52\) twice and identifies \(1.52\) as the memory note's alternative.
3. **Comparison — M SAYS SOMETHING ELSE.** It records the ambiguity in interpreting the example.
4. **Uncarried —** Confirmation that the alternative reading expresses the author's intention.

**S13 DIFFERENCE — Partly correct.**

The v0.2 inclusion of both readings is correct. The invocation of one \(T\) and one label establishes common inputs. It does not establish that every past or future collapse was affected.

The DIFFERENCE passage omits the unequal successive slopes and the exact deviations from \(0.5\). Reading (i) has a maximum absolute deviation of \(0.98\). Reading (ii) has a maximum absolute deviation of \(0.06\). No tolerance is supplied against which to decide the closeness claim.

---

## S14

### N14a

1. **Well formed — YES.** The vector space, nonzero change, readings and indicator convention are specified.
2. **Truth — TRUE.**

   | Case | Document | Recomputed |
   |---|---|---|
   | \(T_1=T_2\) | \(Y_0\) | \(Y_0+d-d=Y_0\) after the common reading |
   | \(T_1<T_2,\ T=T_1\) | \(Y_0+d\) | \(Y_0+d\cdot1-d\cdot0=Y_0+d\) |
   | \(T_2<T_1,\ T=T_2\) | \(Y_0-d\) | \(Y_0+d\cdot0-d\cdot1=Y_0-d\) |

   The complete residual is \(d\) on \([T_1,T_2)\) in the first unequal ordering and \(-d\) on \([T_2,T_1)\) in the other. It is zero elsewhere.

   The nonzero assumption is necessary. For \(d=0\), every pair of times preserves the total.

   A stronger general result holds for finitely many changes \(d_j\) at readings \(T_j\). The total remains constant at every reading exactly when
   \[
   \sum_{j:T_j=t}d_j=0
   \]
   at each distinct change time \(t\). Ordering the distinct readings and subtracting consecutive totals proves this, including the empty collection.

   Thus the printed two-change result is an exact special case.
3. **Comparison — M SAYS LESS.** It concerns compensation at readings of one clock.
4. **Uncarried —** Universal spatial coverage, separate internal action and identification of simultaneous distant events.

### N14b

1. **Well formed — YES** as a statement of unresolved clock assignments. \(T^*\) is named without a specified mathematical relationship to \(T\).
2. **Truth —** NOT FIXED. N3b provides one input time for an event. No other item specifies which distant readings correspond to it.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The shared reading across separated bodies and the proposed complete correlated configuration.

**S14 DIFFERENCE — Correct.** The v0.2 two-change qualification is necessary for the printed equivalence. The general result above identifies exactly what persists for arbitrary finite collections.

S17 supplies a proposed domain without proving universal spatial coverage. S19 and S20 distinguish several meanings of separate action without establishing the full sentence on the 16-dimensional geometry.

---

## S15

### N15a

1. **Well formed — YES.** The v0.3 quantification over an actual \(o\in O\) resolves the missing-input problem.
2. **Truth — TRUE.** At every indicated input, the constructed component returns \(w\) at \(f\) and the original values elsewhere.

   - If \(O=\varnothing\), there are no instances of the quantified label condition.
   - If \(W_i\) has zero or one member, the specified nontrivial case is excluded.
   - If \(F\) has one member, the construction assigns that member the new value.
   - If \(F\) is infinite, the same pointwise definition remains valid.
   - If \(w=z_i(f)\), the required inequality fails and the case is excluded.

   The identity is also a component of the specified type. The existence statement and the possibility of simultaneous change at all frames are both valid.
3. **Comparison — M SAYS LESS.** It proves availability of a change at any specified frame.
4. **Uncarried —** Actual changes to the past, present and future, the identification of earlier frames, and the changed observation ten seconds earlier.

### N15b

1. **Well formed — GAP in the comparison data.** The quotation names \(R(H^+)\) and \(R(H^-)\) without defining the compared readings or the two histories.
2. **Truth —** NOT FIXED. The equality is presented as an example of a further condition. No other item imposes it.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Which recorded observations differ and how the two readings ten seconds apart are compared.

**S15 DIFFERENCE — Correct concerning possibility and unspecified readings.**

The v0.3 condition concerning labels is correct. The missing distinction is that \(10\) seconds is a numerical duration in the prose, while the mathematical setting supplies no conversion between such a duration and elements of \(F\).

---

## S16

### N16a

1. **Well formed — YES.** The vectors use a common finite complex coordinate set and both squared norms are positive.
2. **Truth —** Definition. Zero vectors and an empty mode set are excluded. The square root is strictly positive.
3. **Comparison — M SAYS MORE.** It supplies a particular normalized complex pairing.
4. **Uncarried —** Physical identification of the two configurations and the asserted absence of interference.

### N16b

1. **Well formed — YES**, with N16a's positive norms retained.
2. **Truth — TRUE.**

   | Document | Recomputed |
   |---|---|
   | \(|e^{i\theta_j}|=1\) | \(1\) for real \(\theta_j\) |
   | \(Q^+=Q^-\) | \(\sum_j|e^{i\theta_j}b^-_j|^2=\sum_j|b^-_j|^2\) |
   | Denominator \(Q^-\) | \(\sqrt{(Q^-)^2}=Q^-\) |
   | \(r_j=|b^-_j|^2/Q^-\) | \(\sum_jr_j=1\) |
   | Pairing | \(\sum_jr_je^{i\theta_j}\) |

   Zero individual coefficients contribute zero. A single nonzero coefficient gives a value of modulus \(1\).
3. **Comparison — M SAYS MORE.** It connects the coefficient pairing with phase translation under a stated hypothesis.
4. **Uncarried —** That the physical configurations satisfy the phase-translation hypothesis.

### N16c

1. **Well formed — YES.** The normalized shares exclude an empty index set.
2. **Truth — TRUE.** All four assertions hold.

   **Recalculation of bounds**

   | Document | Recomputed |
   |---|---|
   | \(|A|\leq1\) | \(\left|\sum_jr_je^{i\theta_j}\right|\leq\sum_jr_j=1\) |
   | Whole multiples of \(2\pi\) give \(A=1\) | \(\sum_jr_j=1\) |
   | \(|A|\geq2r_m-1\) | \(r_m-(1-r_m)=2r_m-1\) |
   | \(r_m>1/2\) excludes zero | \(2r_m-1>0\) |
   | Equal phases give modulus \(1\) | \(|e^{i\theta}\sum_jr_j|=1\) |
   | Equal two-mode shares | \(A=e^{i\theta_2}(e^{i(\theta_1-\theta_2)}+1)/2\) |
   | Cancellation condition | \(e^{i(\theta_1-\theta_2)}=-1\) |

   **Boundary checks**

   | \(r_m\) | Printed lower bound | Recomputed lower bound |
   |---:|---:|---:|
   | \(0\) | \(-1\) | \(-1\) |
   | \(1/2\) | \(0\) | \(0\) |
   | \(3/4\) | \(1/2\) | \(1/2\) |
   | \(1\) | \(1\) | \(1\) |

   Negative lower bounds remain true. Nonnegativity of a modulus gives the stronger universal bound
   \[
   |A|\geq\max(0,2\max_jr_j-1).
   \]

   For freely variable phases, this stronger bound is attained. To see the general result, suppose the possible lengths of a partial sum form the interval \([L,U]\). Adding a vector of length \(a\) gives all lengths from
   \[
   \max(0,L-a,a-U)
   \quad\text{to}\quad U+a.
   \]
   This follows by varying the included angle continuously for each preceding length. Starting with one vector and applying induction gives the final interval
   \[
   [\max(0,2\max_jr_j-1),1].
   \]

   Consequently, freely variable phases permit cancellation exactly when every share is at most \(1/2\). Phases constrained to arise from a common displacement need not range freely.

   A single frequency with waiting alone gives equal temporal phases. The quoted site statement about waiting is consistent with the calculation.
3. **Comparison — M SAYS MORE.** It supplies quantitative cancellation conditions.
4. **Uncarried —** That every physical step satisfies any particular cancellation condition.

### N16d

1. **Well formed — YES for the displayed inequality.** The physical identification of configurations remains unspecified.
2. **Truth —** Model premise. The inequality is exactly the membership part of N2d. The interpretation of the integrated cross term is quoted.
3. **Comparison — M SAYS LESS.** It supplies a threshold for an adjacent-step pairing.
4. **Uncarried —** Strict absence of interference when \(\eta>0\), physical identification of both neighbors, and comparisons with more distant versions.

For a single adjacent pair, reversing N16a conjugates the pairing, preserving its modulus. Thus an adjacent-pair modulus bound applies in both orders whenever the same pair is intended. The sequence beginning at zero has no provided predecessor at its initial index.

### N16e

1. **Well formed — YES.**
2. **Truth —** NOT FIXED. N16a defines a mathematical pairing and N16b establishes a conditional identity. Neither fixes the physical identification stated to be absent.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The physical meaning of the compared configurations and the actual threshold.

**S16 DIFFERENCE — Correct with two qualifications.**

At \(\eta=0\), the modulus bound gives zero. At \(\eta>0\), the condition permits zero and nonzero values up to \(\eta\). Its wording must not be read as excluding zero.

The adjacent-pair distinction and the initial endpoint are omitted. For the full generality of N16c, the exact free-phase cancellation criterion above is stronger than the two exclusions printed in the document. It supplies no additional physical identification of the phases.

# 5. Where it acts

## S17

### N17a

1. **Well formed — YES**, using the coordinate ordering \(E=\mathbb R\times\mathbb R^3\).
2. **Truth —** Definition. For each specified family of subsets, the displayed domain is a subset of \(E\), and its product with \(G/H\) is a subset of the product geometry.
3. **Comparison — M SAYS MORE.** It introduces an observer-indexed family and includes the complete internal factor.
4. **Uncarried —** The identification of these subsets with actual causal regions and the restriction to particles.

### N17b

1. **Well formed — YES as a premise naming the parts involved.** No particular action on the product geometry is supplied.
2. **Truth —** Model premise. The OC quotation supports the claim about the earlier spaces. Its extension to both parts of the newer product is the document's stated reading.
3. **Comparison — AGREES** concerning which parts are included.
4. **Uncarried —** The actual domain, its temporal extent and the cosmology assertion.

### N17c

1. **Well formed — YES.**
2. **Truth —** NOT FIXED. N17a provides a family of formal domains without fixing \(B_P(t)\). The quotations support this distinction.
3. **Comparison — AGREES** concerning incompleteness of the domain specification.
4. **Uncarried —** Necessity of cosmology work for completion.

### N17d

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. No other item supplies \(B_P(t)\) at each time. The quoted note concerns a restricted class and supplies no general equation.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Concrete past, present and future boundaries.

**S17 DIFFERENCE — Partly correct.**

The time variable runs over all reals. This alone does not make the domain contain an event at every time.

- Taking \(B_P(t)=\varnothing\) for every \(t\) gives \(\mathcal D_P=\varnothing\).
- Taking the same \(B_P(t)\) for every observer gives identical domains.
- The full product in N17a includes every internal point over each included event. It does not restrict the event to an occupied particle.

Observer indexing permits different domains. It does not prove they differ. The quoted observer-specific reading concerns the stated restricted class.

The claim that cosmology work is required remains an author's assessment.

---

## S18

### N18a

1. **Well formed — YES.**
2. **Truth — TRUE.**
   \[
   (x_a+D)-(x_b+D)=x_a-x_b+D-D=x_a-x_b.
   \]
   Every norm therefore returns exactly the original distance.

   Zero parts and one part give no distinct pair to separate. \(D=0\), coincident places and arbitrary \(n\) satisfy the same identity.

   The result holds in every real vector space, with the distance conclusion for every norm on it.
3. **Comparison — M SAYS LESS.** It proves preservation of relative positions under a common translation.
4. **Uncarried —** The necessity of internal action for decay, the assertion that decay otherwise cannot occur, action on every attribute, and the standing-wave first pass.

### N18b

1. **Well formed — YES** as an identification of two unresolved ties. The detailed secondary objects are named only.
2. **Truth —** NOT FIXED. No item identifies the test with the named Granularity construction or selects the trip domain.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Enumeration of all possible standing waves and temporal ordering of the first pass.

### N18c

1. **Well formed — YES for the missing specification.** The tangent-direction decomposition is attributed to GEO N26b, whose proof is unprinted.
2. **Truth —** NOT STATED ON FILE. N19d supplies possible maps of one factor. No item specifies an actual attribute-by-attribute collapse on \(G/H\).
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Identification of every fundamental attribute and its separate physical treatment.

**S18 DIFFERENCE — Correct, with an important further distinction.**

The mathematical result lacks both directions of the proposed decay implication. It establishes neither that absence of internal action prevents every decay nor that internal action produces a decay.

The v0.2 removal of temporal ordering is correct. The test appears in the odds definition without establishing when it takes place.

The earlier message comparison is named only.

---

## S19

### N19a

1. **Well formed — YES under its product-setting assumption.** Coordinate value sets and their products are implicit in the descriptions of the maps.
2. **Truth —** Definitions. The per-space condition permits dependence among coordinates in one block. The per-dimension condition restricts each output coordinate to its own input coordinate.
3. **Comparison — M SAYS SOMETHING ELSE.** It formalizes functional dependence.
4. **Uncarried —** The number of collapses, their statistical independence and the Granularity restriction.

### N19b

1. **Well formed — YES.** The v0.2 nonempty-value-set hypothesis supplies configurations in the ordinary product setting.
2. **Truth — TRUE.** Both directions and the strengthened equivalence hold.

   For part (i), assembling the coordinate functions into a tuple gives the required block function, including an empty tuple.

   For part (ii), the constructed output at \(d\) depends on \(d'\). Two configurations agree at \(d\) and differ at \(d'\), producing \(u\ne u'\) at \(d\). This excludes a function of \(x_{a,d}\) alone.

   Conversely, a block with at most one nontrivial coordinate is determined by that coordinate. All other coordinate values are forced. Every block map is therefore representable coordinate by coordinate.

   **Boundary checks**

   | Setting | Recomputed result |
   |---|---|
   | No blocks | One empty configuration, only the identity |
   | Block with no dimensions | One empty tuple |
   | All dimensions singleton | One block value |
   | Exactly one nontrivial dimension per block | Every per-space map is per dimension |
   | Two nontrivial dimensions in one block | A separating example exists |
   | Some empty coordinate value set | Empty configuration set, excluded from part (ii) |

   For the smallest positive example, take one block with coordinate sets \(\{0,1\}\) and \(\{0,1\}\). There are \(2\cdot2=4\) configurations. The map
   \[
   (x_1,x_2)\mapsto(x_2,x_2)
   \]
   has the required dependence across coordinates.

   For arbitrary infinite families of value sets, the inference from individual nonemptiness to existence of a full configuration uses the usual selection principle for products.
3. **Comparison — M SAYS MORE.** It establishes an exact structural distinction between two classes of maps.
4. **Uncarried —** Whether either class describes separate collapses, whether Granularity permits the maps, and the number \(26\).

### N19c

1. **Well formed — YES.** The family hypothesis specifies production at some input. The constant-map application additionally assumes a nonempty input set.
2. **Truth — TRUE.** The general assertion is the set identity
   \[
   \mathrm{Cand}\cap\bigcup_{f\in\mathcal F}\operatorname{im}f
   =\mathrm{Cand}
   \]
   under its stated coverage hypothesis.

   The proof uses that hypothesis directly. The constant maps establish it for the two indicated families.

   - Empty Cand gives equality of two empty sets.
   - Empty input and nonempty Cand cannot satisfy the first hypothesis.
   - With nonempty input, the constant map produces its target even for singleton configuration sets.
   - Outcomes outside Cand are not excluded.

   For both families on a nonempty configuration space, the union of the full images of all admitted maps is the entire configuration space. The corrected v0.2 restriction to candidates is necessary.

   The quoted DL fragment exhibits the constant-event construction. Its full surrounding type declarations are unprinted.
3. **Comparison — M SAYS SOMETHING ELSE.** It establishes existential reachability across a family of maps.
4. **Uncarried —** Absence of valid independent internal solutions, any equality of the two map families, and any necessity imposed by Granularity.

### N19d

1. **Well formed — YES.**
2. **Truth — TRUE.** Both assertions hold, including the v0.2 identity exception.

   **Left multiplication.** For every \(h\in H\),
   \[
   k(gh)=(kg)h.
   \]
   Thus the quotient class is independent of the representative. Equality \(k_SS'=S'\) is equivalent to \(k_S=I_2\).

   A stronger statement follows from N8b. For \(k_S\ne I_2\), no quotient point is fixed. A fixed point would give \(g^{-1}kg\in H\) with only its spin factor nonidentity, which N8b excludes.

   **Right multiplication.** The image of \(gh_1\) must equal the image of \(g\) multiplied on the right by some \(h_1^ah_2^b\).

   | Document | Recomputed |
   |---|---|
   | \(\zeta^b=1\) | \(b=0\) for \(b\in\{0,1,2\}\) |
   | \(\zeta^{a+b}=\zeta\) | \(a=1\) with \(b=0\) |
   | \(S\Delta M=SM\Delta\) | \(\Delta M=M\Delta\) |

   For \(M=(m_{ij})\), commutation requires
   \[
   (\zeta-\zeta^{-1})m_{12}=0,\qquad
   (\zeta^{-1}-\zeta)m_{21}=0.
   \]
   Since \(\zeta\ne\zeta^{-1}\), both off-diagonal entries vanish. Every diagonal \(M\in SU(2)\) commutes with \(\Delta\). The identity is included.

   The proof supplies the quotient checks directly, independently of the unprinted full GEO N9i proof.
3. **Comparison — M SAYS SOMETHING ELSE.** It distinguishes representative-independent single-factor maps from incompatible ones.
4. **Uncarried —** Independent collapses by dimension, their number, and the restriction to valid solutions.

### N19e

1. **Well formed — YES.**
2. **Truth —** NOT STATED ON FILE. The v0.3 restriction to an actual collapse map removes the conflict with N19d's abstract maps. No item supplies the intended split or its physical implementation.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The intended meanings of every space and every dimension on the newer geometry.

**S19 DIFFERENCE — Partly correct.**

The v0.2 qualifications about configurations and candidates are mathematically correct. Several further differences remain:

1. Per-dimension functional dependence does not count separate collapse events.
2. Deterministic coordinate dependence does not establish probabilistic independence.
3. N19c gives candidate reachability for each family. It does not establish equality of the families.
4. N19c does not exclude valid independent-coordinate solutions. Its constant-map construction reaches every candidate in the stated setting.
5. The old number \(26\) is not produced by any calculation here. The newer \(16\) follows conditionally from \(4+12\). Neither count establishes a number of collapse events.
6. The abstract product decomposition in N19a is not supplied globally for the points of \(G/H\).

The historical replacement of the dimension count relies on the named author message.

---

## S20

### N20a

1. **Well formed — YES.**
2. **Truth —** Model premise. Component dependence on \(T,o,z_i\) alone is built into the displayed event type.
3. **Comparison — AGREES** with the premise status of the contextual question.
4. **Uncarried —** The assertion concerning the existence of life.

### N20b

1. **Well formed — YES.** The v0.2 fixed-input and independence qualifications are present. The v0.3 common-label probabilities are specified.
2. **Truth — TRUE.**

   With \(T,z\) fixed, the component outputs are functions of \(o\). Their joint value is therefore a function of \(o\).

   For two finite outcome sets, independent draws assign the product of the marginals. Equality to \(P\) is precisely the displayed product identity.

   If \(P\) is supported on the diagonal, then
   \[
   P_1(y)=P_2(y)=P(y,y).
   \]
   The document's lower bound can therefore be strengthened to equality:
   \[
   P_1(y)P_2(y')=P(y,y)P(y',y')>0
   \]
   when both distinct diagonal entries are positive.

   Empty outcome products admit no probability of total one. A single occupied diagonal entry gives a deterministic distribution and is exactly reproduced by independent marginal draws.

   The general proof is independent of the toy example.

   **Toy calculation**

   | Joint outcome | Document's original distribution | Recomputed independent distribution | Document's alternative distribution |
   |---|---:|---:|---:|
   | \(++\) | \(3/4\) | \(9/16\) | \(1/2\) |
   | \(+-\) | \(0\) | \(3/16\) | \(1/4\) |
   | \(-+\) | \(0\) | \(3/16\) | \(1/4\) |
   | \(--\) | \(1/4\) | \(1/16\) | \(0\) |
   | Total | \(1\) | \(16/16=1\) | \(1\) |

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Each positive marginal | \(3/4\) | \(3/4\) in all three distributions |
   | Each negative marginal | \(1/4\) | \(1/4\) in all three distributions |
   | Original mixed probability | \(0\) | \(0+0=0\) |
   | Independent mixed probability | \(3/8\) | \(3/16+3/16=6/16=3/8\) |
   | Alternative mixed probability | \(1/2\) | \(1/4+1/4=1/2\) |

   The alternative distribution has positive marginal \(1/2+1/4=3/4\) and negative marginal \(1/4+0=1/4\).

   The shared-label construction with probabilities \(3/4,1/4\) reproduces the original distribution exactly. The v0.3 correction supplies everything required for that last numerical claim.

   A stronger finite-set result follows immediately. Any joint probability on finitely many blocks can be represented by a label ranging over the joint outcomes with their assigned probabilities and coordinate functions returning the corresponding entries.
3. **Comparison — M SAYS MORE.** It establishes common-input dependence and the criterion for independent marginal draws to reproduce a joint distribution.
4. **Uncarried —** The necessity of separate action for life.

### N20c

1. **Well formed — YES** as a missing mathematical identification.
2. **Truth —** NOT STATED ON FILE. The v0.3 distinction between one internal space and one event block is correct. No item assigns the event block structure on \(G/H\).
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The physical split in which separate action is meant.

**S20 DIFFERENCE — Correct with two additions.**

The common label need not generate nonzero statistical dependence. Constant components and certain independent joint distributions are allowed.

The test involving independent marginals is a general finite-probability result. The document does not establish that separate physical action would require independent draws.

---

## S21

### N21a

1. **Well formed — GAP in the quoted subsidiary assertion.** The wave \(\psi_X\), the range of \(X\), the observable-universe set and the zero value of the general wave-value space are not defined here.
2. **Truth —** NOT FIXED. N21b provides a conditional ratio criterion. It does not establish universal overlap or a change in every overlapped wave's odds. The quoted source statuses disagree.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Universal wave inclusion, universal overlap, universal dependence and its asserted temporal extent.

### N21b

1. **Well formed — YES.** Both totals are positive and every ratio used at an occupied passing option has a positive denominator.
2. **Truth — TRUE.**

   Direct calculation gives
   \[
   \frac{P_i^+}{P_i^-}
   =\frac{m_ip_iv_i^+}{Z^+}
    \frac{Z^-}{m_ip_iv_i^-}
   =\frac{v_i^+}{v_i^-}\frac{Z^-}{Z^+}.
   \]

   Equal factor ratios \(\rho\) give \(Z^+=\rho Z^-\). Conversely, unchanged probabilities at all occupied passing options give the common ratio \(Z^+/Z^-\).

   Unoccupied or failing options have probability zero in both distributions. With a single occupied passing option, its probability is \(1\) in both.

   **Printed numerical example**

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Factors before | \((1,2)\) | \((1,2)\) |
   | Factors after | \((2,4)\) | \((2,4)\) |
   | Absolute changes | Unequal | \((1,2)\) |
   | Ratios | Equal | \((2/1,4/2)=(2,2)\) |
   | Normalizer | Implicit doubled total | \(Z^+=2Z^-\) |
   | Odds | Unchanged | \(P_i^+=P_i^-\) |

   With equal positive shares and both options passing, the normalized probabilities in both cases are exactly \((1/3,2/3)\).

   The v0.2 correction from unequal changes to unequal ratios is necessary.
3. **Comparison — M SAYS LESS.** It gives an exact condition for a particular kind of dependence with fixed mask and shares.
4. **Uncarried —** Universal dependence and a requirement that every wave's odds actually change.

### N21c

1. **Well formed — GAP in the universal nonzero assertion.** The unspecified set \(V\) does not yet carry a designated zero. The missing local-factor relation itself is clearly identified.
2. **Truth —** NOT STATED ON FILE. No item prescribes the changes of distant local factors or establishes universal nonzero support on \(G/H\).
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Universal overlap and the proposed universal dependence.

**S21 DIFFERENCE — Correct about the ratio test.**

Two additional distinctions are needed:

- A spatial domain alone does not specify which waves are represented in the configuration.
- Overlap does not imply unequal factor ratios. The numerical example demonstrates unchanged probabilities even when all occupied factors change.

The formula concerns the second form of odds. Its transfer to the first form requires the compatibility condition in N6c.

# 6. What it keeps

## S22

### N22a

1. **Well formed — YES within the finite complex-mode setting.** The v0.2 declaration of a separate mode test resolves the previous domain ambiguity. Normalization excludes empty \(J\).
2. **Truth —** Definitions. The specified total is a weighted mean of the real readings. A roll has exactly one unit share.
3. **Comparison — M SAYS MORE.** It introduces a particular total and a restricted class of outcomes.
4. **Uncarried —** The physical applicability of the weighted total, actual preservation, and the asserted unprovability.

The three named predicates in the OC quotation are interpreted by the document. Their independent source definitions are unprinted.

### N22b

1. **Well formed — YES as an abstract premise**, with occurrence understood as a relation between permitted inputs and outcomes. The listed physical quantities require individual numerical readings that are unspecified.
2. **Truth —** Model premise. The normalized outcome condition added in v0.2 is present. ROLLS-OCCUR is an additional universal premise.
3. **Comparison — M SAYS MORE.** It adds the occurrence of every roll to preservation of weighted totals.
4. **Uncarried —** The claim of absolute unprovability and the physical identification of all numerical readings.

### N22c

1. **Well formed — YES.**
2. **Truth — TRUE.** At every passing occupied mode \(j\),
   \[
   \sum_k|(e_j)_k|^2=1,\qquad
   \operatorname{wtotal}(q,e_j)=q_j.
   \]
   The support condition makes \(e_j\) a roll. ROLLS-OCCUR and preservation in N22b give
   \[
   q_j=\operatorname{wtotal}(q,b).
   \]

   Repeating the argument for any other passing occupied mode gives equality of their readings.

   With no passing occupied modes, the assertion is vacuous. With one, its reading must equal the entire weighted input total, including any contributions from failing occupied modes.

   The Lean names are unprinted. The direct proof is complete.
3. **Comparison — M SAYS MORE.** It derives equal readings on passing occupied modes from the two premises.
4. **Uncarried —** Applicability of the retired roll setting to the actual outcome.

### N22d

1. **Well formed — YES.** Its equivalence concerns preservation by every roll.
2. **Truth — TRUE.** The v0.2 general characterization is valid independently of the toy example.

   Every roll has precisely one nonzero share, equal to one, on a passing occupied mode \(j\). Its weighted total is therefore \(q_j\). Every such mode admits \(e_j\) as a roll. These two facts give both directions.

   When no roll exists, universal preservation and the condition over passing occupied modes are both vacuously true.

   For two occupied modes with shares \(\alpha\) and \(1-\alpha\), \(0<\alpha<1\),
   \[
   \operatorname{wtotal}(q,b)
   =\alpha q_j+(1-\alpha)q_\ell.
   \]
   The deviations from the endpoint readings are
   \[
   (1-\alpha)(q_\ell-q_j),\qquad
   \alpha(q_j-q_\ell).
   \]
   Both are nonzero when the readings differ.

   **Toy calculation**

   | Quantity | Document | Recomputed |
   |---|---|---|
   | \(b\) | \((1/\sqrt2,1/\sqrt2)\) | \((1/\sqrt2,1/\sqrt2)\) |
   | Shares | \(1/2,1/2\) | \(|1/\sqrt2|^2=1/2\) each |
   | Sum of shares | \(1\) | \(1/2+1/2=1\) |
   | Input total | \(1\) | \(0(1/2)+2(1/2)=1\) |
   | First roll total | \(0\) | \(0(1)+2(0)=0\) |
   | Second roll total | Neither keeps \(1\) | \(0(0)+2(1)=2\) |

   The exact changes are \(-1\) and \(+1\).

   The general criterion also covers unequal shares, more than two modes and contributions from failing occupied modes.
3. **Comparison — M SAYS MORE.** It identifies exactly when the roll conditions alone preserve a given total.
4. **Uncarried —** Absolute unprovability and preservation for every outcome outside the roll setting.

### N22e

1. **Well formed — YES.** Normalization, the single occupied mode and its passing status are all required.
2. **Truth — TRUE.** Normalization gives \(|b_j|^2=1\). The roll has support only at \(j\), with \(|c_j|^2=1\). A complex number of unit modulus has the form \(e^{i\phi}\).

   Document and recalculation agree:
   \[
   \operatorname{wtotal}(q,c)=q_j
   =\operatorname{wtotal}(q,b).
   \]

   The conclusion holds simultaneously for every real reading vector \(q\). A stronger statement follows from N22d. Equality of all weighted totals for two normalized coefficient vectors is equivalent to equality of every squared coefficient, by testing the coordinate readings individually.
3. **Comparison — M SAYS MORE.** It identifies a class where preservation follows from the definitions alone.
4. **Uncarried —** General preservation outside this input class and absolute unprovability.

### N22f

1. **Well formed — YES as a record of distinct source statuses.**
2. **Truth —** NOT FIXED requires separate treatment of its three parts.

   - Retirement of `Roll` is explicitly stated.
   - The numerical reading of each physical total on a space remains unspecified.
   - The scope of the whole-system totals is explicitly given as settled in the quoted REF passage. The scope of an individual face is not mathematically defined by that quotation.

   No other item selects the physical outcome representation.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** General application of the displayed constructions to the intended physical configuration.

The single status heading combines a settled historical status, an unresolved specification and a disagreement about scope.

### N22g

1. **Well formed — YES.** The four named types of readings are identifiable.
2. **Truth —** NOT STATED ON FILE. No item supplies their numerical values on the modes of \(E\times G/H\). The electric winding cited from GEO is named only.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Concrete numerical conservation on the newer geometry.

**S22 DIFFERENCE — Mostly correct.**

The v0.2 requirement of both parts of N22b for N22c is correct. N22d establishes failure of a universal implication from N22a alone.

There are four qualifications:

1. N22d establishes failure of preservation by every roll in some settings. An occurrence relation could still select only preserving outcomes when such outcomes exist.
2. The absence of a consequence from one collection of definitions establishes no absolute unprovability.
3. N22e supplies a class in which an additional preservation premise is unnecessary.
4. The antecedent of the author's second sentence is deliberately omitted from the supplied document. Its exact agreement with N22b cannot be independently checked.

The angular-momentum comparison is named only.

# 7. What is there afterwards

## S23

### N23a

1. **Well formed — YES.**
2. **Truth —** NOT FIXED. The quotations explicitly state that no form is chosen. N23b compares three mathematical constructions without selecting an actual outcome form.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The asserted freezing of position, knowledge of that position and the reason for temporal extension.

The source is reported to contain five forms. The complete five-form list is unprinted, so that count cannot be independently verified.

### N23b

1. **Well formed — YES.** The v0.2 normalization, measurability, positive integral and finite first-moment conditions cover the indicated claims.
2. **Truth — TRUE.**

   **Part (i).**
   \[
   |e^{i\theta_j}b_j|^2
   =|e^{i\theta_j}|^2|b_j|^2
   =|b_j|^2.
   \]
   Every occupied mode remains occupied. Every weighted total is unchanged.

   **Part (ii).**
   \[
   |\psi'(y)|^2=|\psi(y-D)|^2.
   \]
   Translation invariance of the Lebesgue integral gives
   \[
   \int|\psi'(y)|^2\,dy=\int|\psi(u)|^2\,du.
   \]

   The first moment exists after translation because
   \[
   \int |u+D||\psi(u)|^2\,du
   \leq
   \int |u||\psi(u)|^2\,du+
   |D|\int|\psi(u)|^2\,du<\infty.
   \]

   The numerator is
   \[
   \int u|\psi(u)|^2\,du+
   D\int|\psi(u)|^2\,du.
   \]
   Division by the positive common integral gives the original centre plus \(D\).

   **Part (iii).** The roll shares sum to \(1\) and belong to \(\{0,1\}\). Exactly one is \(1\). If the input has \(r\) occupied modes, exactly \(r-1\) occupied modes are emptied. The stated input restriction ensures \(r\geq2\).

   All printed numerical constants, \(0\) and \(1\), and the centre displacement \(D\) agree with the recalculation.

   The integral argument works in every finite spatial dimension with the corresponding Lebesgue integral. The named Lean statements are unprinted.
3. **Comparison — M SAYS MORE.** It proves exact preservation and support properties for three constructions.
4. **Uncarried —** Knowledge as a cause of localization, actual freezing of position, and the reason for extension to past and future.

**S23 DIFFERENCE — Correct, including the v0.2 qualifications.**

Preserving mode magnitudes does not settle the distribution in place without a specified relation between modes and places. Translation preserves the spatial density's shape exactly.

One additional difference is that concentration at one point at index zero does not establish persistence of that position at later indices. The historical October comparison is named only.

---

## S24

### N24a

1. **Well formed — YES as a survival-product definition.** A conditional chance at an opportunity reached with probability zero has no ordinary conditional-probability determination. The product remains defined for every supplied sequence of numbers.
2. **Truth —** Definition. Every factor lies in \([0,1]\), and the empty product is \(1\).
3. **Comparison — M SAYS SOMETHING ELSE.** It introduces survival over opportunities.
4. **Uncarried —** A requirement to obtain a stable configuration, isolation of the parent and internal separation.

### N24b

1. **Well formed — YES.** The first-split opportunity may initially take the value infinity. The given positive constant chance makes that event have probability zero.
2. **Truth — TRUE.**

   **Part (i).** Every \(p_k=0\) gives \(S_n=1\). If \(p_m>0\), then
   \[
   S_m=\prod_{k=1}^m(1-p_k)\leq1-p_m<1.
   \]
   The equivalence covers arbitrary sequences, including a split chance equal to one.

   **Part (ii).** Set \(q=1-p\), with \(0\leq q<1\). The conditional opportunity definition gives the survival product directly. No independence assumption between opportunities is needed.

   | Document | Recomputed |
   |---|---|
   | \(S_0=1\) | Empty product \(1\) |
   | \(P(N>n)=(1-p)^n\) | \(q^n\) |
   | \(P(N<\infty)=1\) | \(1-\lim_{n\to\infty}q^n=1\) |
   | Mean \(1/p\) | \(\sum_{n=0}^{\infty}q^n=1/(1-q)=1/p\) |

   The tail-sum identity follows from
   \[
   N=\sum_{n=0}^{\infty}\mathbf1_{\{N>n\}}
   \]
   and summation of nonnegative expectations.

   Exact boundary and numerical checks:

   | \(p\) | \(S_n\) | Document mean | Recomputed mean |
   |---:|---|---|---|
   | \(1\) | \(S_0=1,\ S_n=0\) for \(n\geq1\) | \(1\) | \(1\) |
   | \(1/2\) | \(2^{-n}\) | \(2\) | \(1/(1-1/2)=2\) |
   | \(1/4\) | \((3/4)^n\) | \(4\) | \(1/(1-3/4)=4\) |

   At \(p=1\), later conditional chances occur after an unreachable opportunity. The supplied product still gives the first split at opportunity \(1\) with certainty. The \(n=0\) term is the empty product.

   At \(p=0\), part (i) applies and the first split never occurs. Part (ii) explicitly excludes this value.

   The mean counts opportunities. Conversion to an elapsed time requires further data.
3. **Comparison — M SAYS MORE.** It gives an exact survival criterion, a constant-chance distribution and a mean opportunity count.
4. **Uncarried —** The stable-outcome requirement, particle isolation and internal separation.

### N24c

1. **Well formed — YES.** The survival form of a named parent is distinguishable from the general product of already supplied chances.
2. **Truth —** NOT FIXED. No item fixes the particular parent chances, opportunity rate, separate split share, stability classification or single separation distance. The cited statuses support this assessment.
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** Which remaining configurations are stable and which internal separations suffice.

### N24d

1. **Well formed — YES for the missing distance specification.** The explanatory assertion that separation necessarily requires a distance is stronger than the supplied mathematics.
2. **Truth —** NOT STATED ON FILE. No item supplies a separation distance on \(G/H\).

   The cited decomposition gives three spin directions, eight colour directions and one electric direction. Document \(12\). Recomputed \(3+8+1=12\).
3. **Comparison — M SAYS LESS.**
4. **Uncarried —** The meaning and magnitude of sufficient internal separation.

**S24 DIFFERENCE — Mostly correct.**

The v0.2 distinction between the general survival product and actual split chances is correct. The mathematics does not establish that a one-to-two map is required to know the chances.

Additional differences:

- Survival of a parent and stability of the remaining configuration after decay are separate assertions.
- The displayed mean measures opportunities exclusively.
- The existence of a quantitative separation threshold is unestablished.
- A separation criterion could in principle be expressed as a relation on pairs without a numerical distance. The claim of mathematical necessity for a distance does not follow here.

The earlier-space account in OC COL-22 is cited without its relevant full mathematics.

---

## S25

### N25a

1. **Well formed — YES.**
2. **Truth —** Model premise. Nonemptiness of each passing set expresses the supplied next-step requirement in the N2c setting.
3. **Comparison — M SAYS MORE.** It imposes existence at every indexed step.
4. **Uncarried —** The necessity of a next step for life and the conclusion concerning life's existence.

### N25b

1. **Well formed — YES within section 0's domain \(0\leq\eta<1\).** The shorter phrase “every \(\eta<1\)” must be read with that previously declared domain. Negative thresholds have no definition in section 0.
2. **Truth — TRUE.**

   **Part (i).** Each nonempty passing set satisfies N2f under the supplied continuity and normalization assumptions, giving an attained positive minimum at every index.

   **Part (ii).** For common wave vector and frequency,
   \[
   A(x,t)
   =\sum_jr_je^{i(k\cdot x-\omega t)}
   =e^{i(k\cdot x-\omega t)}\sum_jr_j
   =e^{i(k\cdot x-\omega t)}.
   \]

   | Document | Recomputed |
   |---|---|
   | \(|A|=1\) | \(1\) |
   | \(1>\eta\) | True for every permitted threshold |
   | Passing set empty | \(\varnothing\) |
   | Minimum required number of different modes | At least \(2\) distinct occupied wave-vector/frequency pairs |

   The stronger occupied-mode conclusion follows because zero-share modes contribute nothing. Multiple labels carrying identical wave vectors and frequencies still give modulus \(1\).

   Distinct occupied modes are necessary and need not be sufficient. For example, two occupied modes with shares \(3/4,1/4\) have
   \[
   |A|\geq2(3/4)-1=1/2,
   \]
   so no step passes for \(0\leq\eta<1/2\).
3. **Comparison — M SAYS MORE.** It establishes a conditional existence result and a necessary packet condition.
4. **Uncarried —** The life claim.

**S25 DIFFERENCE — Correct.** The life assertion is not a mathematical consequence of the next-step premise. The additional necessary restriction on packet composition belongs to N25b.

# 8. S26 and the scope references

S26 introduces no further N item. Its five references have already been individually checked.

| Reference | Scope check |
|---|---|
| N4a | Pass |
| N4b | Pass |
| N4c | Pass |
| N4d | Pass |
| N23a | The quoted deferral and absence of a chosen outcome form are accurately recorded |

**S26 DIFFERENCE — Correct within the supplied quotations.** The first passage supplies the exclusion. The assessment of complexity receives no mathematical treatment. The outcome form carries the quoted deferral. The ordering attributed to MAP is named only.

# 9. Check of the reference inventory

The sixteen numbered entries in section 9 correspond to subjects discussed in the body. They introduce no additional N items.

| Section 9 entry | Finding |
|---:|---|
| 1 | Correct concerning the missing 16-dimensional interpretation. The abstract arithmetic and function types have wider applicability. |
| 2 | Correct. No specified option-to-point correspondence. |
| 3 | Correct. No particular Level 3 sample or table. |
| 4 | Correct. No internal fineness comparison. |
| 5 | Correct. No internal step component or combined length. |
| 6 | Correct. No general frame-to-time identification. |
| 7 | Correct. No internal centre. |
| 8 | Correct. No specified internal factor or distant update of factors. |
| 9 | Correct. No general multi-particle measuring frame or conversion. |
| 10 | Correct concerning intention. The author's actual printed number is already known. |
| 11 | Correct. The formal domain does not determine its time sections. |
| 12 | Correct. Abstract single-factor maps do not specify event blocks or physical attributes. |
| 13 | Correct. No four numerical readings on the indicated modes. |
| 14 | Correct concerning the absence of a distance. The necessity claim in N24d is unsupported. |
| 15 | Correct. No derivation of NEAREST from the remaining definitions. |
| 16 | Correct concerning the absence of a universal nonzero claim on the internal space. A zero element of \(V\) is also unspecified. |

The NOT FIXED inventory contains exactly the thirteen items it lists. N22f combines different statuses and requires the distinctions recorded under that item.

Section 9's statement that N3a works for any \(F\) is mathematically true of the function type, including empty \(F\). Section 0 specifically restricts the intended setting to nonempty \(F\).

# 10. Additional numerical and source checks

None of the candidate observations is used as a premise in the numbered proofs. Their original publications and cited reading records are unavailable in this message.

| Printed quantity | Independent check from the supplied information |
|---|---|
| One detection at one place | The quotation states one. No underlying detection record is printed. |
| Three-path bound written `10-2` | If the intended notation is \(10^{-2}\), the exact fraction is \(1/100=0.01\). The plain-text expression lacks an explicit exponent marker. |
| Two deposited strips | The quotation identifies one in each of two indicated directions, giving \(1+1=2\). |
| \(\lambda_\mu=10000000000000/21969803\ {\rm s}^{-1}\) | The fraction is already in lowest terms. Its reciprocal is exactly \(21969803/10000000000000\ {\rm s}=0.0000021969803\ {\rm s}\). The underlying measured value and uncertainty are unprinted. |
| Swapped-site sum \(2d/C\) | Two equal contributions \(d/C\) sum exactly to \(2d/C\), conditional on that assignment and \(C\ne0\). The source's derivation is unprinted. |
| Common-update sum \(0\) | Two zero lags sum to \(0\). |
| Earlier block count \(8\) | One named spacetime block and seven other named blocks give \(1+7=8\). |
| Older dimension count \(26\) | A number in the author's conditional example. No dimension calculation for that earlier setting is supplied. |
| Newer dimension count \(16\) | \(4+3+8+1=16\) under the chart premise. |
| Four conserved types | The printed list contains energy, momentum, charge and signed baryon count, giving four named types. |

Bibliographic years, dates, message numbers, line numbers and document identifiers are references. Their historical correctness cannot be recomputed from mathematical data in the message.

The v0.3 qualification in section 10 concerning named data is correct. The printed quotations for N3d and N23a explicitly deny that observations or data have been named for them.

# A. Hidden premises and dependency audit

The following distinguishes mathematical background, stated model premises and genuinely missing conditions.

## A1. Premise table

| Premise | Status and supplied reference | Results depending on it |
|---|---|---|
| Finite squared-norm option construction | DEFINITION, section 0 and N1a | N1c, N2a, N2b(iii), N5a, N7a |
| Nonempty Choice and one common drawn label at a collapse | MODEL PREMISE, N1b, quoted REG and OC | N5a, N7a |
| Existence of a collapse in the instance being discussed | Explicit in N5a, missing in N7a | N7a fails without it |
| Additivity, nonnegativity and unit normalization of \(h\) | UNTRACED as physical premises, explicitly hypothesized in N1d | N1d |
| Zero-step path and exponent conventions | DEFINITION, P2 quotations in N1f | N1f, N11b |
| Passing successor and minimum-distance requirement | MODEL PREMISE, N2d, with the stated untraced components | N2e |
| Common event time and label | MODEL PREMISE, N3b | N3c's common-label interpretation, N20b |
| Positive weights and binary masks | DEFINITION, section 0 and N6a | N6b, N6c application, N21b |
| Proportionality of action and volume | UNTRACED, N6d | Physical agreement of the two probability forms. The N6c equivalence itself does not assume that agreement. |
| Quotient geometry and its chart structure | MODEL PREMISE and supplied mathematical facts, section 0, quoted GEO passages | N8b, N11b, N19d |
| Measuring frame of the step | MODEL PREMISE, N10a | Physical interpretation of the step-length calculations |
| Step comparison threshold | MODEL PREMISE, N16d | Physical interpretation of the pairing bounds |
| Action on both parts of the product | MODEL PREMISE, N17b | Interpretation of the proposed domain |
| Separate block dependence | MODEL PREMISE, N20a | N20b |
| Weighted mode-total expression | DEFINITION with UNTRACED physical interpretation, N22a | N22c–N22e, N23b(i) |
| Preservation and ROLLS-OCCUR | MODEL PREMISE, N22b, with the stated untraced formal reading | N22c |
| Nonempty passing set at every opportunity | MODEL PREMISE, N25a | N25b(i) |

No candidate observation in section 10 carries a numbered mathematical result.

## A2. Actual missing conditions and implicit mathematical background

1. **N7a — Missing occurrence condition.** This is the sole missing condition that makes a numbered MATHEMATICS assertion false in the supplied setting.

2. **N2g — Countable selection.** The instruction to choose a member of every other nonempty passing set uses ordinary countable selection for arbitrary sets. The finite-packet setting also permits selection through compact minimizing sets.

3. **N19b — Products of nonempty sets.** If arbitrarily many blocks and coordinates are admitted, existence of a configuration from individual nonemptiness uses the corresponding selection principle. Finite products require no such extra principle.

4. **N8b — Path lifting.** The necessary lifting conclusion is quoted. Its independent GEO proof is unavailable. Once a lift is given, the factor-count argument needs only the endpoint relation and cancellation.

5. **N11b — Chart and manifold hypotheses.** The chart premise is explicit. Compactness and the twelve-dimensional manifold structure are supplied as mathematical facts. The full GEO proofs are unavailable. Invariance of domain is a named mathematical theorem.

6. **N13a — Equal time spacing.** The source numbers explicitly supply the equal increments of one. There is no hidden requirement of equal spacing in the general setting.

7. **N16b — Real phases and common mode identification.** Real phases are explicit. The common finite mode set comes from N16a. Their physical identification remains unfixed.

8. **N20b — Fixed inputs.** The v0.2 qualification correctly excludes correlation attributable to varying \(T\) or \(z\). The v0.3 label probabilities supply the missing numerical input for the example.

9. **N22c — Occurrence of every roll.** Explicitly present in N22b. This premise is essential. Preservation for occurring outcomes alone would not establish the face condition for every admissible roll.

10. **N23b — Translation invariance of integration and the triangle inequality.** These are mathematical facts used by the calculation. The v0.2 first-moment and measurability restrictions are sufficient.

11. **N24b — Conditional survival interpretation and the tail-sum identity.** The former is supplied in N24a. The latter is a general mathematical identity. Independence of successive opportunities is unnecessary.

12. **N25b — Threshold domain.** The item inherits \(0\leq\eta<1\) from section 0. Its abbreviated quantifier does not independently define negative-threshold cases.

## A3. External and untraced dependencies by result

| Result or group | Extra unreviewed physical dependencies beyond its explicit mathematical hypotheses |
|---|---|
| N1c, N1f, N2a, N2b | None for their arithmetic conclusions |
| N1d | The three chance premises for physical application |
| N2e | N2d, including its stated untraced components |
| N2f, N2g | None for the conditional mathematical results |
| N3c | None for the counting result |
| N5a | N1b at a collapse |
| N6b | None for the normalized-weight result |
| N6c | REGION-ACTION for actual agreement, none for the equivalence |
| N7a | N1b plus the missing occurrence condition |
| N8b, N11b, N19d | The stated geometry and quoted structural hypotheses |
| N12b, N13a, N14a, N15a | None beyond the stated mathematical settings |
| N16b, N16c | None for the algebra, N16d for the physical threshold interpretation |
| N18a, N19b, N19c | None for the abstract results |
| N20b | N20a for the block-dependence interpretation |
| N21b | None for the fixed-mask ratio theorem |
| N22c | N22b and the weighted-total interpretation of N22a |
| N22d, N22e | N22a's definitions for the stated roll results |
| N23b | None for the listed mathematical constructions |
| N24b | The conditional opportunity interpretation in N24a |
| N25b | N25a for part (i), none beyond the packet formula for part (ii) |

No outside physical comparison premise enters the printed proofs.

# B. Generality, exactness and special cases

## B1. Results whose scope must be kept explicit

| Item | Generality finding |
|---|---|
| N1c | Covers every finite option set, including the empty set. Defined odds require a positive denominator. |
| N1d | Covers every real argument in the entire unit interval. Its proof has no finite-detector restriction. |
| N1f | Exact at zero steps for every permitted number of coordinates. It makes no assertion of localization at positive indices. |
| N2b | Covers every retained subset of positive mass. Strict increase requires both \(s<1\) and positive retained probability. |
| N2e | Conditional on the actual chosen step satisfying membership and minimality. |
| N2f | General finite-dimensional compactness argument. It supplies no common lower bound across different packets. |
| N2g | General equivalence for given nonempty passing sets. The two-mode calculation is illustrative. |
| N3c | Exact finite cardinality result. Its second count requires frame-by-frame distinguishability. |
| N5a | Correctly restricted to a collapse in version 0.3. |
| N6b | Strict increase requires another positive contribution. The sole occupied passing option has probability one. |
| N6c | Exact on the common passing set. Failing options impose no proportionality condition. |
| N7a | Reads as an unconditional consequence of N1b and fails in the no-collapse setting. |
| N8b | Concerns closed quotient paths whose lifts fail to close. It imposes no general ban on single-factor maps. |
| N11b | Finite sample localization and a global obstruction for the compact internal quotient. No corresponding product-space obstruction is proved. |
| N12b | General weighted-centre result. Its proof is dimension-independent. |
| N13a | Declared numerical case with three equally spaced times. It establishes no universal temporal response. |
| N14a | Exact two-change theorem. The general finite-change criterion is cancellation at each distinct reading. |
| N15a | Correctly restricted to a supplied label and a nontrivial value set. It establishes availability of changes. |
| N16c | Parts (i)–(iii) cover arbitrary normalized finite shares. Part (iv) is explicitly restricted to two equal shares. |
| N18a | General for arbitrary numbers of parts under a common displacement. |
| N19b | General product result with explicit nonempty value sets. |
| N19c | General family-coverage result. It does not classify individual maps or exclude outcomes outside Cand. |
| N19d | General for the two specified multiplication families. It does not classify all possible single-factor functions. |
| N20b | General functional-dependence result. Its probability comparison is stated for two blocks and extends to finite products. |
| N21b | General with fixed mask and fixed shares. A varying mask or varying shares lies outside this implication. |
| N22c–N22e | General in the specified finite roll setting, which the document records as retired for physical application. |
| N23b | Exact results for the three displayed forms, with separate hypotheses in each case. |
| N24b | Part (i) covers arbitrary sequences. Part (ii) requires a fixed positive conditional chance. |
| N25b | Gives a necessary compositional condition. Two distinct occupied modes alone do not guarantee passing. |

## B2. Toy calculations

| Item | Arithmetic | General result independent of example |
|---|---|---|
| N2g | Correct | Yes |
| N20b | Correct, including \(3/8\) and \(1/2\) | Yes |
| N22d | Correct, including totals \(1,0,2\) | Yes |

N13a is explicitly a calculation on the supplied numbers. It is correctly scoped as such.

## B3. Approximation check

No numbered MATHEMATICS proof uses an approximation.

- N13a's finite decimals were treated as exact decimal fractions.
- N14a's piecewise residual is exact.
- N16c's inequalities are exact, including equality cases.
- N2g's trigonometric expressions are exact.
- N24b's geometric series has its exact sum.
- The prose description of closeness in S13 supplies no quantitative tolerance.
- The observational bound in section 10 has a typography ambiguity and no role in the numbered calculations.

# C. Consistency and label audit

## C1. Internal conflicts and overstatements

| Items | Finding |
|---|---|
| N1b, N5a, N7a | **Direct logical inconsistency in the treatment of occurrence.** N5a recognizes the necessary occurrence condition. N7a still omits it. |
| N7a and its DIFFERENCE | **The DIFFERENCE is more carefully qualified than the item.** Its at-a-collapse qualification is necessary. |
| Section 0 and N11b | The list of exceptions for the letter \(o\) omits its explicit use as a point in N11b. |
| Section 0 and N6c | \(V\) denotes both the unspecified wave-value set and a positive volume scale. The local meanings are distinguishable, with unnecessary notation collision. |
| N1e, N11a, N11c | The abstract finite-set definition is compatible with absence of a selected physical finite set. No contradiction. |
| N2d, N2g | Passing and minimality are independent properties in the general variable-distance setting. They coincide on passing sets of constant distance. |
| N2i, N24d | N2i removes an unsupported necessity claim about a metric. N24d still asserts that separation requires a distance without establishing that necessity. |
| N3a, N3b, N15a | Whole-history inputs and a shared label do not require any frame to change. The identity remains admissible. |
| N3b, N14b | One event-time parameter is compatible with an unspecified assignment of readings across separated bodies. |
| N3e, N13a | Three numerical times do not define a general map from \(F\) to real time. |
| N6c, S6 DIFFERENCE | The item is correctly restricted to passing options. The summary's REGION-ACTION wording can obscure that restriction. |
| N8b, N19d | No contradiction. A lifted-path endpoint restriction and admissibility of a single-factor map concern different questions. |
| N13a, N13b, section 9 item 10 | The author's printed number is settled. Its intended interpretation is unresolved. The inventory's wording can conflate them. |
| N16d, N16e | A stipulated threshold condition and an unfixed physical identification of the pairing can coexist. |
| N17a, N17c | A formal family of domains and an unfixed actual domain can coexist. |
| N17a, S17 DIFFERENCE | Observer indexing does not entail different boundaries for different observers or nonempty sections at all times. |
| N19b, N19c | Distinct map families can reach the same candidate set. No contradiction. |
| N19d, N19e | The v0.3 qualification concerning actual collapse maps resolves the earlier conflict. |
| N20a, N20b | Separate dependence on block inputs permits common-label statistical dependence. It does not require statistical independence. |
| N20c and section 0 | One internal quotient space does not determine one event block. The v0.3 distinction is correct. |
| N21a, N21b | Universal overlap would not by itself establish a probability change. Equal factor ratios preserve all the specified probabilities. |
| N22b, N22d | The toy input of N22d cannot satisfy both parts of N22b for the chosen readings. N22d explicitly removes N22b, so there is no contradiction between the theorems. |
| N22b, N1b | Universal occurrence of rolls and one drawn label need an explicit interpretation of occurrence as a relation across possible instances. No identification between mode rolls and option labels is supplied. |
| N22f and its source quotations | The quoted statuses concerning scope disagree. The whole-system total and individual-face meaning must remain distinguishable. |
| N23a, N23b | Abstract mathematical forms do not select the actual physical form. No contradiction. |
| N24a, N24c | A general product in terms of supplied chances does not specify a named parent's survival curve. |
| N25a, N25b | A8 excludes a packet with only one occupied wave-vector/frequency pair when the stated packet pairing is used. If such a packet is required to be admissible at a collapse, the combined requirements conflict. No such requirement is supplied here. |

## C2. Items whose labels require qualification

- **N7a — MATHEMATICS.** Its label promises truth throughout its setting. The no-collapse counterexample defeats that promise.
- **N8a — NOT STATED ON FILE.** Its absence claim is supported internally. The additional claim of a necessary trip-domain dependency is not established by the supplied mathematics.
- **N13b — NOT STATED ON FILE.** Valid for the author's unresolved intention. Invalid if taken to mean that his printed number is unavailable.
- **N21a — NOT FIXED.** The dependency assertion is unfixed. The separate source classification of the nonzero assertion is expressly disputed.
- **N22f — NOT FIXED.** The retirement of `Roll` is stated, and the quoted REF passage gives a whole-system scope. The heading cannot assign one unresolved status to every subsidiary statement without qualification.
- **N24d — NOT STATED ON FILE.** The missing-distance assertion passes. The claim that separation necessarily requires a distance carries an additional unsupported assertion.

## C3. Corrections in version 0.3

| Corrected passage | Verdict |
|---|---|
| S1 DIFFERENCE concerning occurrence | Pass |
| S2 DIFFERENCE concerning nonzero ratio denominators | Pass |
| S3 DIFFERENCE concerning labels and nontrivial value sets | Pass |
| N5a occurrence restriction | Pass |
| N6c restriction to passing options | Pass |
| S12 DIFFERENCE concerning possible changes | Pass |
| N15a quantified label | Pass |
| S15 DIFFERENCE concerning possible changes | Pass |
| N19e restriction to actual collapse maps | Pass |
| N20b shared-label probabilities | Pass |
| N20c distinction between an internal space and an event block | Pass |
| Section 10 qualification concerning named data | Pass |

The outstanding failure in N7a is the same logical omission removed from N5a. None of the three specifically corrected MATHEMATICS items has retained its earlier defect.

## Final count

| Classification | Count |
|---|---:|
| DEFINITION | 12 |
| MODEL PREMISE | 9 |
| MATHEMATICS | 33 |
| NOT FIXED | 13 |
| NOT STATED ON FILE | 18 |
| OUT OF SCOPE BY THE AUTHOR'S WORD | 4 |
| **Total** | **89** |

**89 items checked — 32 TRUE, 1 FALSE, 0 TRUE BUT THE PROOF HAS A GAP.**

Source-term marks used — 0