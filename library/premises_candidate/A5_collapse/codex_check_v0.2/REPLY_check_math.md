# Mathematical audit of The Collapse, version 0.2

I checked all **89 numbered items**, including all **33 labelled MATHEMATICS**, independently of the previous check.

I find **three false statements as written**, in N5a, N6c and N15a. In each case, a closely related statement is true. I distinguish the two explicitly below.

The numerical calculations in the numbered items are correct, including both readings of N13a. Several DIFFERENCE passages make claims beyond what their corresponding mathematics establishes.

## Scope and conventions

I used only the supplied message. I did not open any file, run any command, or consult any outside source.

The setup being checked is the document's own setup, including its distinctions between:

- A collapse label \(o\in O\) and a starting point \(o\in\Omega\).
- The occurrence of a collapse and what holds at a collapse.
- A frame \(f\in F\), the event reading \(T\), and the coordinate \(t\).
- The finite options, finite modes, and continuous step space.
- The earlier block configuration and the proposed geometry \(E\times G/H\).

I use ordinary classical mathematics, including the usual existence of choices from families of nonempty sets. I identify where that matters.

For items other than MATHEMATICS, the second answer records the appropriate check for their stated label. Those items do not enter the three mathematical verdict totals.

The abbreviations below mean:

- **D** — DEFINITION.
- **P** — MODEL PREMISE.
- **M** — MATHEMATICS.
- **NF** — NOT FIXED.
- **NS** — NOT STATED ON FILE.
- **OS** — OUT OF SCOPE BY THE AUTHOR'S WORD.

A comparison marked AGREES for an NF, NS or OS item means that its stated status is consistent with the supplied document. It does not certify the contents of an unavailable external file.

All numerical results below are exact.

---

# 0. Preliminary audit of the setting

These findings affect more than one numbered item.

### 0.1 Event coordinates

The document writes

\[
E=\mathbb R\times\mathbb R^3,\qquad X=(x,y,z,s),\qquad s=ct.
\]

The displayed coordinate order is the order of \(\mathbb R^3\times\mathbb R\), while N17a uses the order of \(\mathbb R\times\mathbb R^3\).

The coordinate identification is available because \(c>0\):

\[
(t,x,y,z)\longleftrightarrow(x,y,z,ct).
\]

It is not explicitly declared as the identification between the two displayed representations. No numerical result depends on confusing their order.

### 0.2 The quotient and its dimensions

From the printed matrices,

\[
h_1^ah_2^b
=
(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
\]

Equality of two such triples first gives equality of \(b\) modulo \(3\), then equality of \(a\) modulo \(3\). Thus there are exactly \(3^2=9\) elements.

| Quantity | Document | Independent check |
|---|---:|---:|
| Spin directions | 3 | \(2^2-1=3\) |
| Colour directions | 8 | \(3^2-1=8\) |
| Electric directions | 1 | \(1\) |
| Internal dimension | 12 | \(3+8+1=12\) |
| Event dimension under the chart premise | 4 | \(1+3=4\) |
| Product dimension | 16 | \(4+12=16\) |
| Representatives of each quotient point | 9 | \(3\cdot3=9\) |
| Nonidentity elements of \(H\) | 8 | \(9-1=8\) |

The quotient-manifold results cited as GEO N9f and N9g are not proved in full in the supplied text. N11b supplies the statements needed for its compactness argument.

### 0.3 Distinct uses of the same symbols

The following distinctions are essential:

- The two uses of \(o\) are explicitly distinguished.
- \(F\) names both a set of frames and one earlier block.
- \(I\) names both the block index set and an earlier block.
- \(s\) names an event coordinate and a four-component step.
- \(V\) names the wave's value set and, in N6c, a volume multiplier.
- \(p\) appears as a share, a probability and a split chance.
- \(w_i\) in N12a has no stated connection to a mode reading in N22a.
- The tests on \(O\) and \(J\) are distinct unless a connection is supplied.
- The \(\tau\) of P2's turn factors is distinct from the tick in N3d.

These are mostly manageable through local context. The two uses of \(V\) in particular should not be combined mathematically.

### 0.4 External claims

Lean names, ledger references, file versions, message numbers and source line numbers are references. They are not proofs supplied by this message.

The independently checkable arithmetic in the introductory account is consistent:

\[
24+4+5=33,\qquad 89+9+3=101.
\]

Those sums do not establish the accuracy of the earlier findings.

---

# 1. A5 as the register has it

## S1 — Occurrence

### N1a — D

1. **WELL FORMED — YES.** The condition \(Q_{\rm pass}>0\) excludes division by zero.
2. **Definition check — PASS.** The numerator and denominator are nonnegative real numbers. No odds are assigned when the denominator vanishes.
3. **M SAYS SOMETHING ELSE.** It defines odds for a supplied collection of options.
4. **Uncarried —** The actual occurrence of a collapse.

### N1b — P

1. **WELL FORMED — YES**, as a universally quantified statement about collapses that occur. The collection of such events is not separately specified.
2. **Premise check — PASS.** Nonempty Choice and one common drawn label are explicit assumptions. The quoted existence of an option with positive odds alone does not establish that a draw occurs.
3. **M SAYS LESS** about existence and **MORE** about the properties of an occurring collapse.
4. **Uncarried —** That at least one collapse takes place.

A collection containing no collapses satisfies the universal statement. This distinction matters in N5a.

### N1c — M

1. **WELL FORMED — YES.**
2. **TRUE.** For each label,

   \[
   \|B_o\|^2>0
   \iff \operatorname{passes}(o)\land b_o\ne0.
   \]

   A finite sum of nonnegative terms is positive precisely when at least one term is positive. For a positive denominator,

   \[
   0\le\frac{\|B_o\|^2}{Q_{\rm pass}}\le1,\qquad
   \sum_o\frac{\|B_o\|^2}{Q_{\rm pass}}=1.
   \]

   The empty sum is \(0\). All three zero cases in (iii) are correct. The printed proof is complete.
3. **M SAYS MORE.** It establishes normalization and the exact support of the odds.
4. **Uncarried —** Actual occurrence.

### N1d — M

1. **WELL FORMED — YES.** The induction uses \(u\in[0,1]\), as required by the domain of \(h\).
2. **TRUE.** Every printed step is valid:

   \[
   h(0)=2h(0)\Rightarrow h(0)=0,
   \]

   \[
   nh(1/n)=1\Rightarrow h(1/n)=1/n,
   \]

   \[
   h(m/n)=m/n.
   \]

   Nonnegativity and restricted additivity give monotonicity. Rational lower and upper bounds converge to the same real number. No continuity premise is needed. The endpoints \(0\) and \(1\) are covered.
3. **M SAYS MORE.** It characterizes a chance function under three additional hypotheses.
4. **Uncarried —** Occurrence and the applicability of the three hypotheses to actual collapses.

The three hypotheses are explicitly identified as UNTRACED. The theorem is conditional on them.

### N1e — D

1. **WELL FORMED — YES** at the level of the referenced P2 construction. The detailed general step table, signed steps and turn factors are not reproduced in full.
2. **Definition check — PASS.** It identifies the starting point and the path sum.
3. **M SAYS SOMETHING ELSE.** A point and a wave calculated from that point are specified.
4. **Uncarried —** The occurrence of the event and its connection to a label in \(O\).

### N1f — M

1. **WELL FORMED — YES.** The v0.2 quotations supply everything needed at zero steps.
2. **TRUE.** There is exactly one map from \(\{0\}\) having prescribed value \(o\). Its terminal point is \(o\).

   | Quantity | Document | Independent check |
   |---|---:|---:|
   | Number of steps | 0 | 0 |
   | Number of turns in each coordinate | 0 | 0 |
   | Empty step product | 1 | 1 |
   | Each turn factor, including a zero factor | 1 | \(\tau_i^0=1\) |
   | Product for no coordinates | 1 | 1 |
   | Sum when \(b=o\) | 1 | 1 |
   | Sum when \(b\ne o\) | 0 | 0 |

   Thus

   \[
   \psi_0^o(b)=\mathbf1_{\{o\}}(b).
   \]

   The corrected proof is complete for arbitrary finite coordinate sets, including the empty coordinate set.
3. **M SAYS MORE.** It establishes exact localization of this particular path sum at its starting step.
4. **Uncarried —** Occurrence and the identification of the path sum with the actual outcome of a collapse.

### N1g — NS

1. **WELL FORMED — YES.** A specified correspondence between the two sets is absent.
2. **Status check — PASS.** No numbered item supplies such a correspondence.
3. **M SAYS SOMETHING ELSE.** It records an absent connection.
4. **Uncarried —** Occurrence and the identification of a drawn label with a point.

The absence concerns a specified correspondence. It does not establish the nonexistence of mathematical maps between the sets.

### N1h — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** Section 0 supplies abstract labels and a test without determining what a physical option represents.
3. **M SAYS SOMETHING ELSE.**
4. **Uncarried —** Occurrence and the physical identity of an option.

### S1 DIFFERENCE — PARTLY RIGHT

Correct:

- N1b alone permits no collapses.
- N1c and N1d establish their stated conditional results.
- The two meanings of \(o\) are not joined.
- No specific options on the proposed product geometry are supplied.
- No numbered item derives occurrence.

Two qualifications are missing.

1. The statement that **no item says that a collapse takes place** is too broad. N2c introduces a configuration for each of a sequence of successive collapses. Taken as an instantiated setup, it presupposes such a sequence. N22b also asserts occurrence of every roll when those rolls exist in its separate setting.
2. N1d is a theorem about \(h\) on \([0,1]\). It does not require a finite option set at all. Its application to finite options is valid, and its mathematical scope is wider.

---

## S2 — Fineness and passing steps

### N2a — M

1. **WELL FORMED — YES.** The corrected positive-denominator condition is essential.
2. **TRUE.**

   \[
   \operatorname{passes}(o)=\mathrm{false}
   \Rightarrow B_o=0
   \Rightarrow \operatorname{odds}(o)=\frac0{Q_{\rm pass}}=0.
   \]

   When \(Q_{\rm pass}=0\), the numerator remains zero and the quotient is undefined. The correction covers both cases.
3. **M SAYS LESS.** It establishes exclusion by a test.
4. **Uncarried —** The meaning of fineness and its connection to Granularity.

### N2b — M

1. **WELL FORMED — YES.** A probability excludes an empty \(O\), and \(s>0\) excludes an empty or zero-mass retained set.
2. **TRUE.** Since \(0<s\le1\),

   \[
   1/s\ge1,\qquad
   \sum_{o\in O}Q_o=s/s=1.
   \]

   Summing the asserted cross-products gives

   \[
   Q'_is=P_i\sum_{j\in K}Q'_j=P_i.
   \]

   This works also when \(P_i=0\). The converse is direct.

   The application to N1a gives

   \[
   s=\frac{Q_{\rm pass}}{\sum_o\|b_o\|^2}.
   \]

   The stronger exact condition for a strict increase at a retained label is

   \[
   Q_i>P_i\iff P_i>0\ \land\ s<1.
   \]

   Equal values, a singleton retained set and the removal of only zero-probability options are all covered.
3. **M SAYS MORE.** It establishes normalization, proportionality and uniqueness of the retained distribution.
4. **Uncarried —** Which labels Granularity removes and why.

The corrected heading is accurate. Ordinary ratios involving a zero denominator remain undefined. The cross-product formulation avoids that problem.

### N2c — D

1. **WELL FORMED — YES** for a supplied sequence of configurations and pairings. No association of those pairings with the evolving configurations is specified.
2. **Definition check — PASS.** The differences \(s_k\) and sets \(\mathrm{Pass}_k\) are defined.
3. **M SAYS MORE.** An indefinitely indexed sequence and a particular step representation are introduced.
4. **Uncarried —** Leastness and the physical connection between passing and Granularity.

The sequence is a setup assumption wherever instantiated. Its existence does not follow from N1b.

### N2d — P

1. **WELL FORMED — YES.**
2. **Premise check — PASS.** Membership and minimization are distinct conditions. Membership already implies nonemptiness of every \(\mathrm{Pass}_k\).
3. **M SAYS MORE.** It specifies a particular comparison, threshold, length and minimization requirement.
4. **Uncarried —** That the prose uniquely selects this comparison or this length.

The designation SUCC-OPT and the identification of passing successors with collapse options are additional to the membership inequality.

### N2e — M

1. **WELL FORMED — YES.** Nonemptiness follows from N2d. Lengths are bounded below by zero.
2. **TRUE.**

   \[
   \inf_{s\in\mathrm{Pass}_k}d_c(s)\le d_c(s_k)
   \]

   by membership, while leastness gives the reverse inequality. The infimum is attained. No uniqueness is claimed or required.
3. **M SAYS MORE.** It establishes the attained-infimum formulation.
4. **Uncarried —** Why the actual step satisfies N2d.

### N2f — M

1. **WELL FORMED — YES.**
2. **TRUE.** All printed proof steps hold.

   - The passing set is closed.
   - A selected passing point gives a nonempty bounded sublevel set.
   - The intersection is compact.
   - The continuous length attains a minimum there.
   - Every passing point outside has strictly greater length than the selected comparison point.
   - The origin is excluded by \(1>\eta\).

   Consequently the attained minimum is strictly positive.

   For the finite packet,

   \[
   A(0,0)=\sum_jr_j=1.
   \]

   Continuity follows from a finite sum of continuous functions. Nothing depends on having exactly three spatial coordinates. The proof works in every finite-dimensional real normed space with the corresponding time coordinate.
3. **M SAYS MORE.** It proves existence and positivity under explicit hypotheses.
4. **Uncarried —** Actual selection of a minimum and any common positive minimum across different packets.

### N2g — M

1. **WELL FORMED — YES.** The pairings are given for every \(k\). The proof treats their passing sets as fixed before the sequence of steps is selected.
2. **TRUE.** The corrected equivalence holds.

   If one passing set contains two lengths \(d<d'\), selecting the longer step there and any passing step at every other index gives the required sequence. The recursion

   \[
   \mathrm{cfg}_{k+1}=\mathrm{cfg}_k+s_k
   \]

   realizes those steps. Conversely, if every passing set has one length, each passing step is least.

   For arbitrary nonempty passing sets indexed by the natural numbers, the simultaneous selection uses countable choice. This is an ordinary mathematical existence principle. In the continuous finite-packet setting, one can also select from compact minimizing sets.

   The proof does not establish the same equivalence for pairings constrained by earlier selected steps through some unspecified evolution.

#### Independent check of the toy calculation

Write

\[
\delta=\omega_2-\omega_1,\qquad \Omega_\Delta=|\delta|>0.
\]

Direct factorization gives

\[
A(x,t)
=e^{ik\cdot x-i(\omega_1+\omega_2)t/2}
\cos(\delta t/2).
\]

Hence

\[
|A(x,t)|=|\cos(\Omega_\Delta t/2)|.
\]

| Quantity | Document | Independent check |
|---|---:|---:|
| Each share | \(1/2\) | \(1/2\) |
| Sum of shares | \(1\) | \(1/2+1/2=1\) |
| Earliest passing absolute time | \(2\arccos(\eta)/\Omega_\Delta\) | \(2\arccos(\eta)/\Omega_\Delta\) |
| Minimum length | \(ct_\eta\) | \(2c\arccos(\eta)/\Omega_\Delta\) |
| Larger passing time | \(3\pi/\Omega_\Delta\) | \(3\pi/\Omega_\Delta\) |
| Pairing magnitude there | \(0\) | \(|\cos(3\pi/2)|=0\) |
| Larger length | \(3c\pi/\Omega_\Delta\) | \(3c\pi/\Omega_\Delta\) |

The comparison is exact:

\[
0<t_\eta\le\frac{\pi}{\Omega_\Delta}
<\frac{3\pi}{\Omega_\Delta}.
\]

At \(\eta=0\), the minimum is \(c\pi/\Omega_\Delta\). For every allowed \(\eta\), the minimizers are precisely

\[
(0,t_\eta),\quad(0,-t_\eta).
\]

The conditional statement about multiplying coefficients by phases is correct because

\[
|e^{i\theta_j}b_j|^2=|b_j|^2.
\]

The general equivalence was proved independently of this example.

The quoted PR times \(\pi/(2\Omega)\) and \(3\pi/(2\Omega)\) have ratio \(3\). Their claimed passing and leastness for MS (41) cannot independently be checked because that packet and its complete hypotheses are not printed.

3. **M SAYS MORE.** Passing and leastness are distinguished by an exact condition.
4. **Uncarried —** That the actual packet sequence has the freely specified pairings used in the equivalence.

### N2h — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No numbered item supplies an internal fineness comparison.
3. **M SAYS LESS.**
4. **Uncarried —** The internal meaning of fineness.

### N2i — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No numbered item supplies the asserted internal step or combined length. N19d supplies examples of maps, without a step-length comparison.
3. **M SAYS LESS.**
4. **Uncarried —** The internal contribution to fineness.

The v0.2 removal of the asserted necessity of a metric is justified.

### N2j — NF

1. **WELL FORMED — YES.** The symbol \(\eta_{\max}\) is named without a complete mathematical definition.
2. **Status check — PASS.** A quoted conditional reading gives zero for \(\eta_{\max}\), while no item fixes the operative threshold generally. The connection to Granularity is also absent.
3. **M SAYS LESS.**
4. **Uncarried —** The numerical threshold and the physical meaning of the test.

### S2 DIFFERENCE — PARTLY RIGHT

The distinction between the two readings, the status of NEAREST, and the corrected discussion of a common floor are accurate.

Three qualifications are needed.

1. N2b preserves ordinary ratios only when their denominators are nonzero. Its cross-product result is valid without that restriction.
2. N2g proves that passing alone does not imply leastness over its stated class. For a particular family of passing sets, the implication holds exactly when each set has a single length.
3. The finite option set and the possibly infinite set of passing steps have no stated correspondence. The toy calculation itself has infinitely many passing spatial displacements.

N2f supplies no common positive floor. In the toy family, with fixed \(c,\eta\),

\[
\frac{2c\arccos(\eta)}{\Omega_\Delta}\longrightarrow0
\quad\text{as }\Omega_\Delta\longrightarrow\infty.
\]

This is an exact statement about the unrestricted toy family. It makes no determination about the separately named Granularity result.

---

## S3 — All times

### N3a — D

1. **WELL FORMED — YES.**
2. **Definition check — PASS.** The component maps accept whole histories and return whole histories. The type alone imposes no change.
3. **M SAYS SOMETHING ELSE.** It specifies the domain and codomain of an event component.
4. **Uncarried —** Occurrence at every time and an actual change at every time.

### N3b — P

1. **WELL FORMED — YES.**
2. **Premise check — PASS.** The common reading and common label are explicit.
3. **M SAYS MORE** about a single event and **LESS** about repeated occurrence.
4. **Uncarried —** That an event occurs at every moment, and that the frames correspond to all real times.

### N3c — M

1. **WELL FORMED — YES.** The comparison assumes fixed \(T,z\), with the event maps supplied.
2. **TRUE.**

   Put \(m=|\mathrm{Choice}|\) and \(n=|F|\). A single label has at most \(m\) distinct outputs. Separate labels give \(m^n\) assignments. Framewise injectivity makes their resulting configurations distinct.

   | Case | Document's bound or count | Independent check |
   |---|---:|---:|
   | \(m=0,\ n\ge1\) | 0 | \(0^n=0\) |
   | \(m=1\) | 1 | \(1^n=1\) |
   | \(n=1\) | \(m\) | \(m^1=m\) |
   | \(m=n=2\) | More than 2 | \(2^2=4>2\) |
   | \(m,n\ge2\) | \(m^n>m\) | \(m^n\ge m^2>m\) |

   An empty \(F\) is excluded by section 0. Without framewise injectivity the claimed exact separate-draw count would not follow.
3. **M SAYS MORE.** It proves a configuration-count distinction.
4. **Uncarried —** Actual occurrence at every time.

### N3d — NF

1. **WELL FORMED — YES** as a record of unspecified quantities. \(t+1\) is not an intrinsically defined successor in the abstract set \(F\).
2. **Status check — PASS.** No numbered item fixes the next-frame content or the tick.
3. **M SAYS LESS.**
4. **Uncarried —** The next-frame content and elapsed time.

### N3e — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No item specifies an identification of \(F\) with real times.
3. **M SAYS LESS.**
4. **Uncarried —** The identification of all frames with all moments.

### S3 DIFFERENCE — PARTLY RIGHT

The two readings and the corrected count are accurately distinguished.

The assertion that the type allows a change at every frame needs the value-set qualification of N15a. A singleton value set admits no change. An empty block collection admits no change of any block.

The identity history transformation is available. Thus neither an actual change nor repeated occurrence follows from the event type.

N2c supplies an indexed sequence without specifying its relation to event readings. A countably indexed sequence alone cannot supply an event at every distinct real time.

---

## S4 — The scope boundary

### N4a — OS

1. **WELL FORMED — YES.**
2. **Scope check — PASS.** No numbered item specifies which actual label is drawn.
3. **AGREES.** The specific exclusion is consistent with S4.
4. **Uncarried —** None requiring mathematical treatment under the stated scope.

### N4b — OS

1. **WELL FORMED — YES.**
2. **Scope check — PASS.** Abstract examples of component maps elsewhere do not assign actual collapse component values.
3. **AGREES.**
4. **Uncarried —** None requiring mathematical treatment under the stated scope.

### N4c — OS

1. **WELL FORMED — YES.**
2. **Scope check — PASS.** No numbered item supplies the excluded account. N14a considers conditional totals for two changes.
3. **AGREES.**
4. **Uncarried —** None requiring mathematical treatment under the stated scope.

### N4d — OS

1. **WELL FORMED — YES.**
2. **Scope check — PASS.** The REF quotation supplies the reported scope decision. The underlying message is not reproduced.
3. **AGREES.**
4. **Uncarried —** None requiring mathematical treatment under the stated scope.

### S4 DIFFERENCE — RIGHT

The v0.2 distinction between abstract examples and the actual excluded content is correct.

The document contains mathematics concerning permitted inputs, distributions, restrictions and conditional consequences. None of the numbered items supplies the excluded account.

---

# 2. Occurrence and odds

## S5 — The sum of the odds

### N5a — M

1. **WELL FORMED — GAP.** The statement does not explicitly restrict its two sums to an occurring collapse or otherwise require \(Q_{\rm pass}>0\).
2. **FALSE AS WRITTEN.**

   N1b states what happens at every collapse. It does not, by itself, imply an occurring collapse or nonempty Choice in an arbitrary supplied option setting.

   **Counterexample class.** Take no collapses and any finite option setting with \(Q_{\rm pass}=0\). N1b is then satisfied universally. The odds are undefined.

   **Smallest instance.** Take

   \[
   O=\varnothing,\qquad \mathrm{Choice}=\varnothing,
   \]

   and no collapses.

   Then N1b holds, and the sum over the empty Choice has value \(0\), whereas N5a asserts \(1\).

   **Second instance showing the denominator problem.** Take one failing label with \(b_o=0\) and no collapses. The asserted sum outside Choice requires an undefined odds value.

   **The result at an occurring collapse is true.** There N1b gives nonempty Choice, N1c gives \(Q_{\rm pass}>0\), and

   \[
   \sum_{o\in\mathrm{Choice}}\operatorname{odds}(o)=1,
   \qquad
   \sum_{o\notin\mathrm{Choice}}\operatorname{odds}(o)=0.
   \]

   Those are exactly the document's numerical values under that condition.

3. **M SAYS LESS.** Normalization at an occurring collapse does not establish that one will occur.
4. **Uncarried —** The assertion that collapse is going to happen and the identification of that assertion with probability one.

### S5 DIFFERENCE — INCOMPLETE

It correctly distinguishes the odds definition from the extra ground concerning continued existence.

It misses the distinction identified in its own S1 DIFFERENCE. Nonempty Choice follows from N1b **at an occurring collapse**. N1b alone does not establish occurrence.

---

## S6 — Weighted and removed options

### N6a — D

1. **WELL FORMED — YES.** \(Z>0\) is explicit.
2. **Definition check — PASS.** All terms are nonnegative. The definition works whether or not the unweighted shares themselves sum to one.
3. **M SAYS MORE.** It specifies multiplication by a local factor followed by normalization.
4. **Uncarried —** The attribution of the factors and mask to the stated physical objects, actual removal of some options, and occurrence of a draw.

### N6b — M

1. **WELL FORMED — YES.**
2. **TRUE.**

   \[
   \sum_oP_o=\frac Z Z=1,
   \]

   and \(P_o>0\) precisely when \(m_o=1\) and \(p_o>0\).

   With \(m_i=1\), \(p_i>0\) and the other quantities fixed,

   \[
   \frac{dP_i}{dw_i}
   =
   \frac{p_iR}{(p_iw_i+R)^2}.
   \]

   This is strictly positive for \(R>0\), and zero for \(R=0\), when \(P_i=1\).

   The v0.2 fixed-quantity clause is sufficient. The printed derivative with respect to \(a=p_iw_i\) is also correct.
3. **M SAYS MORE.** It establishes strict monotonicity exactly when a passing occupied competitor exists.
4. **Uncarried —** The physical derivation of the local factor and the mask.

### N6c — M

1. **WELL FORMED — PARTLY.** The abstract theorem is well formed. The application changes from all options \(O\) to passing options \(K\), then states proportionality at each option without retaining that restriction explicitly. The volume multiplier \(V\) is also a separate quantity from section 0's value set.
2. **FALSE AS WRITTEN in the application to each option.** The abstract equivalence on \(K\) is true and its proof is complete.

   Write

   \[
   A_K=\sum_{o\in K}a_o,\qquad V_K=\sum_{o\in K}v_o.
   \]

   For \(A_K,V_K>0\),

   \[
   \frac{a_o}{A_K}=\frac{v_o}{V_K}
   \iff
   a_o=\frac{A_K}{V_K}v_o
   \quad(o\in K).
   \]

   Zero entries are covered. The multiplier is positive and unique.

   Agreement of the masked odds imposes **no proportionality requirement on excluded options**.

   **Counterexample class.** Take a nonempty passing set with positive proportional actions and weighted shares, together with an excluded option whose action violates that proportionality.

   **Smallest instance.**

   \[
   O=\{1,2\},\qquad K=\{1\},
   \]

   \[
   m=(1,0),\quad
   p=(1/2,1/2),\quad
   w=(2,2),\quad
   a=(1,2).
   \]

   Then

   \[
   v=(1,1),\quad Q_{\rm pass}=1,\quad Z=1.
   \]

   Both odds are exactly

   \[
   (1,0).
   \]

   Proportionality at option 1 requires \(c=1\). At option 2 it requires \(c=2\). No common multiplier exists on \(O\).

   The v0.2 parenthesis identifying \(K\) correctly identifies the domain of the theorem. The subsequent unrestricted expression concerning each option and the unrestricted REGION-ACTION conclusion exceed that domain.

   With proportionality understood exclusively on passing options, the conclusion is true. With every option passing, it holds across \(O\). Absorbing the volume multiplier into a positive constant additionally requires its stated positivity.

3. **M SAYS MORE.** It gives an exact characterization of agreement between two normalized constructions.
4. **Uncarried —** The physical origin of proportionality and its validity on excluded options.

### N6d — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** N6c characterizes an equality condition. It does not establish that the physical inputs satisfy the condition. No item supplies the multiple-body factor.
3. **M SAYS LESS.**
4. **Uncarried —** The physical specification of the weights.

### N6e — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No numbered item gives the required internal factor or physical volume assignment.
3. **M SAYS LESS.**
4. **Uncarried —** How weights are determined at internal points.

### S6 DIFFERENCE — PARTLY RIGHT

The mask, weighted shares and normalization correspond to the stated analogy.

The numerical example in S6 supplies 100 sides and three specifically named missing sides. Removing exactly those three would leave

\[
100-3=97.
\]

Further unspecified removals prevent an exact remaining count. No numbered item uses any of those side numbers.

The passage misses four distinctions:

- The mask permits all options to pass.
- It permits all options to fail, in which case \(Z=0\).
- Agreement of odds characterizes proportionality on the passing set.
- A local weight on product points could be independent of the internal coordinate. The formula does not establish that there must be nontrivial internal dependence.

The derivation of the physical factors is not supplied.

---

## S7 — Choosing among permitted options

### N7a — M

1. **WELL FORMED — YES in the stated context of a drawn label.** Unlike N5a, the assertion expressly concerns the drawn label, and its accompanying DIFFERENCE specifies an occurring collapse.
2. **TRUE.**

   At such a collapse,

   \[
   o_{\rm drawn}\in\mathrm{Choice}
   \subseteq\{o:\operatorname{passes}(o)\}.
   \]

   Nonempty Choice gives \(Q_{\rm pass}>0\). Each failing label then has odds zero, and their finite sum is zero, including when there are no failing labels.

   The v0.2 reference to positivity is correct in this context.
3. **M SAYS MORE** by excluding passing zero-vector labels, and **LESS** concerning the physical origin of the test.
4. **Uncarried —** Identification of the abstract test with Granularity's provision of options.

### S7 DIFFERENCE — MOSTLY RIGHT

The corrected occurring-collapse qualification is sufficient. The extra exclusion of zero-vector options is correct.

It misses that the connection from the test to Granularity remains unspecified under N2j and N18b.

---

# 3. Fineness, internal spaces and reference frames

## S8 — Internal fineness and standing waves

### N8a — NS

1. **WELL FORMED — PARTLY.** The absent internal comparison is identifiable. The claim that a standing wave requires the named trip domain is an additional assertion whose derivation is not supplied.
2. **Status check — PASS** for the absence of an internal fineness comparison and a specified trip domain.
3. **M SAYS LESS.**
4. **Uncarried —** The claimed prohibition, impossibility of such a standing wave, and distinction between what does not happen and what can never happen.

### N8b — M

1. **WELL FORMED — YES.** The v0.2 quotations provide the group elements and the endpoint statement about lifted paths.
2. **TRUE.**

   For \(a,b\in\{0,1,2\}\), the three factors are the identity precisely under the respective conditions

   \[
   a=0,\qquad a+b\equiv0\pmod3,\qquad b=0.
   \]

   The complete enumeration is:

   | \((a,b)\) | Nonidentity factors | Count |
   |---|---|---:|
   | \((0,0)\) | None | 0 |
   | \((1,0),(2,0)\) | Spin, colour | 2 each |
   | \((0,1),(0,2)\) | Colour, electric | 2 each |
   | \((1,2),(2,1)\) | Spin, electric | 2 each |
   | \((1,1),(2,2)\) | All three | 3 each |

   | Quantity | Document | Independent check |
   |---|---:|---:|
   | Elements | 9 | 9 |
   | Nonidentity elements | 8 | 8 |
   | Each two-factor class | 2 | 2 |
   | All-three class | 2 | 2 |
   | Nonidentity elements using exactly one factor | 0 | 0 |

   For a lift from \(g\) to \(gh\), invertibility gives

   \[
   g_jh_j=g_j\iff h_j=e_j.
   \]

   Different endpoints in a factor force a nonconstant path in that factor. The claimed lower bound of two is correct and attained.

   The proof uses the quoted GEO path-lifting statement. The underlying proof of that statement is not reproduced.
3. **M SAYS SOMETHING ELSE.** It establishes a restriction on endpoints of lifted closed paths.
4. **Uncarried —** Internal fineness, the standing-wave prohibition and the asserted restriction on collapse.

### S8 DIFFERENCE — MOSTLY RIGHT

The separation between the quotient-path result and the claimed internal prohibition is correct.

It misses that N8a's asserted necessity of the particular trip-domain description does not follow from the supplied mathematics.

NEAREST concerns the specified external step. No inference about internal fineness follows from N8b.

---

## S9 — The status of NEAREST

### N9a — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** N2e uses NEAREST. N2f establishes existence. N2g distinguishes passing from leastness. None derives NEAREST from the remaining physical descriptions.
3. **AGREES** concerning the absence of a supplied derivation.
4. **Uncarried —** That no proof or disproof is possible.

### S9 DIFFERENCE — RIGHT WITH A LIMIT

N2g establishes nonimplication from passing alone in the specified family.

The further PR result represents an external assertion about additional premises. Its complete mathematical hypotheses and proof are unavailable here.

Failure to derive a statement from one set of hypotheses does not establish its absolute unprovability.

---

## S10 — The frame of measurement

### N10a — P

1. **WELL FORMED — PARTLY.** The single-particle measurement prescription is identifiable. There is no mathematical assignment of a moving frame, its units or a transformation between frames.
2. **Premise check — PASS** as the stated measurement convention for the situation where the frame is supplied.
3. **M SAYS LESS.** It applies to the step coordinates and does not establish the wider claim about every measured value.
4. **Uncarried —** The claimed necessity, its stated reason, the wider measurement assertion and any conversion between frames.

### N10b — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No numbered item supplies the joint moving frame or a conversion.
3. **M SAYS LESS.**
4. **Uncarried —** The multiple-particle case and comparison of measurements by different observers.

### S10 DIFFERENCE — RIGHT

The v0.2 deletion of the unsupported assertion concerning coincident frames is justified.

The two quoted descriptions refer to different frame specifications. Their equivalence or incompatibility in a particular situation cannot be determined without a relation between them.

---

## S11 — A point in the product geometry

### N11a — D

1. **WELL FORMED — YES**, subject to the referenced P2 setting.
2. **Definition check — PASS.** Both levels are meaningful for supplied finite nonempty point sets.
3. **M SAYS LESS.** It specifies two possible domains of a path sum.
4. **Uncarried —** Actual localization at each collapse and the relation of step number to event time.

### N11b — M

1. **WELL FORMED — YES.** The chart premise is explicitly conditional. The quoted material provides the compactness, manifold and representative statements needed.
2. **TRUE.**

   N1f gives the exact values

   \[
   \psi_0^o(o)=1,\qquad \psi_0^o(b)=0\quad(b\ne o).
   \]

   The representative count is \(9\), because right multiplication by distinct members of \(H\) gives distinct representatives.

   Under the chart premise, the event has four coordinates. The quotient has dimension \(12\), giving

   \[
   4+12=16.
   \]

   Suppose a continuous injection

   \[
   f:G/H\longrightarrow\mathbb R^{12}
   \]

   exists. Applying invariance of domain in each chart makes the image open. Compactness makes it compact and therefore closed. It is nonempty. Connectedness of \(\mathbb R^{12}\) then gives

   \[
   f(G/H)=\mathbb R^{12},
   \]

   contradicting compactness.

   This is a complete proof given the stated manifold results and the named mathematical theorem. The v0.2 addition of injectivity is essential.

   The assertion concerns the whole internal manifold. Any finite subset, including the internal points used by a particular finite \(\Omega\), can be continuously and injectively labelled even by one real number.

3. **M SAYS MORE** about representatives and the global coordinate obstruction, and **LESS** about an actual collapse.
4. **Uncarried —** Physical resolution of the wave at every collapse and the stated clue from all values of \(t\).

### N11c — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No particular Level 3 point set or step table is supplied.
3. **M SAYS LESS.**
4. **Uncarried —** The actual product points and transition data.

### S11 DIFFERENCE — RIGHT, WITH ONE ADDITION

The corrected attribution of Level 2 localization to N1f is right.

The internal compactness argument does not establish the corresponding global assertion about the noncompact product. The v0.2 withdrawal of that conclusion is justified.

The additional distinction is between the whole quotient and any finite sample of it. The coordinate obstruction in N11b imposes no corresponding obstruction on labelling a finite \(\Omega\).

No mathematical identification between the starting point and the actual drawn label is supplied.

---

# 4. All times and simultaneous action

## S12 — Motion and the centre

### N12a — D

1. **WELL FORMED — YES.** The positive denominator excludes an empty collection and all-zero positive-weight contributions.
2. **Definition check — PASS.** The result is a vector in \(\mathbb R^3\).
3. **M SAYS SOMETHING ELSE.** It defines a weighted centre.
4. **Uncarried —** Its identification with a centre of mass, its assignment to \(t+1\), and its role in carrying motion.

### N12b — M

1. **WELL FORMED — YES.**
2. **TRUE.**

   \[
   \lambda_i=\frac{p_iw_i}{\sum_jp_jw_j}\ge0,
   \qquad
   \sum_i\lambda_i=1.
   \]

   Terms with \(p_i=0\) vanish. Thus the centre is a convex combination of the occupied places.

   A common positive weight cancels. Translation gives

   \[
   \sum_i\lambda_i(x_i+D)
   =\sum_i\lambda_ix_i+D.
   \]

   The singleton case returns its sole occupied point. Coincident places and zero-share places cause no problem.

   A stronger result is available. The centre belongs to the relative interior of the convex hull of the positive-share places because each of those places has positive coefficient.
3. **M SAYS MORE.** It establishes three exact geometric properties.
4. **Uncarried —** An actual next-frame centre, the conveyance of motion and the necessity claimed in the sentence.

### N12c — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No internal centre or internal arithmetic of the form used in N12a is supplied. GEO N9i is named for the separate quotient-group assertion.
3. **M SAYS SOMETHING ELSE.**
4. **Uncarried —** A centre or corresponding construction in the internal space.

### S12 DIFFERENCE — MOSTLY RIGHT

The centre has exactly three spatial coordinates and no time coordinate. The v0.2 clarification is correct.

The passage misses two distinctions:

- The weighted centre has not been identified with the centre of mass through the stated inputs.
- A history transformation does not establish changes at \(t+1,t-1\), because there is no identification between these expressions and members of \(F\).

The claim that no other encoding of motion is possible has no mathematical support here.

---

## S13 — Three recorded positions

### N13a — M

1. **WELL FORMED — YES.** Both numerical readings are identified separately.
2. **TRUE.** All arithmetic is correct.

#### Reading (i), with the printed \(0.52\)

| \(t\) | Before | After | Document's change | Independent change |
|---:|---:|---:|---:|---:|
| \(-1\) | \(-1\) | \(-0.56\) | \(0.44\) | \(-0.56+1=0.44\) |
| \(0\) | \(0\) | \(0.5\) | \(0.5\) | \(0.5-0=0.5\) |
| \(1\) | \(1\) | \(0.52\) | \(-0.48\) | \(0.52-1=-0.48\) |

Successive differences after the change:

\[
0.5-(-0.56)=1.06,
\qquad
0.52-0.5=0.02.
\]

The document gives \(1.06,0.02\). Both agree.

The second difference is

\[
0.02-1.06=-1.04.
\]

#### Reading (ii), with the memory note's \(1.52\)

| \(t\) | Before | After | Document's change | Independent change |
|---:|---:|---:|---:|---:|
| \(-1\) | \(-1\) | \(-0.56\) | \(0.44\) | \(0.44\) |
| \(0\) | \(0\) | \(0.5\) | \(0.5\) | \(0.5\) |
| \(1\) | \(1\) | \(1.52\) | \(0.52\) | \(1.52-1=0.52\) |

Successive differences after the change:

\[
0.5-(-0.56)=1.06,
\qquad
1.52-0.5=1.02.
\]

The document gives \(1.06,1.02\). Both agree.

The second difference is

\[
1.02-1.06=-0.04.
\]

#### Exact comparison with a common shift of \(0.5\)

| Reading | Deviations from \(0.5\) | Maximum absolute deviation |
|---|---|---:|
| (i) | \(-0.06,0,-0.98\) | \(0.98\) |
| (ii) | \(-0.06,0,0.02\) | \(0.06\) |

Initially, the two successive differences are exactly \(1,1\). Both after-configurations fail the equal-difference test for a straight line.

The general reasoning used here is valid for any number of sampled times. Unequal displacements exclude a common translation. Unequal successive slopes exclude one affine trajectory.

The numerical example itself concerns exactly the three supplied samples. It makes no universal claim about other collapses.

3. **AGREES** concerning the unequal shifts. **M SAYS MORE** concerning the failure of straight-line motion after the change.
4. **Uncarried —** Simultaneous influence on all past and future collapses and the unspecified degree of closeness.

### N13b — NS

1. **WELL FORMED — YES**, provided the question concerns intended meaning.
2. **Status check — PASS** for the absence of a confirmed alternative intention. The supplied author quotation gives \(0.52\) twice. It does not give \(1.52\).
3. **AGREES** concerning the two reported interpretations, with different evidential status.
4. **Uncarried —** Confirmation that the author intended \(1.52\).

### S13 DIFFERENCE — PARTLY RIGHT

The corrected listing of both numerical readings is accurate.

The passage overstates what one common reading and label establish. They do not imply that every past and future value changes.

The precise maximum departures from \(0.5\) are \(0.98\) and \(0.06\). No closeness tolerance is supplied.

The printed \(0.52\) is settled by the supplied quotation. The remaining uncertainty concerns intention.

---

## S14 — Simultaneous compensation

### N14a — M

1. **WELL FORMED — YES.** The nonzero hypothesis on \(d\) is necessary.
2. **TRUE.**

   For \(T_1<T_2\),

   \[
   Y(T)=
   \begin{cases}
   Y_0&T<T_1,\\
   Y_0+d&T_1\le T<T_2,\\
   Y_0&T\ge T_2.
   \end{cases}
   \]

   For \(T_2<T_1\), the intermediate residual is \(-d\). For equal readings, the residual is zero everywhere.

   | Case | Document | Independent check |
   |---|---|---|
   | \(T_1=T_2\) | \(Y_0\) | \(Y_0\) |
   | \(T_1<T_2\), at \(T_1\) | \(Y_0+d\) | \(Y_0+d\) |
   | \(T_2<T_1\), at \(T_2\) | \(Y_0-d\) | \(Y_0-d\) |

   For \(d=0\), excluded by the hypothesis, every pair of event readings would preserve the total.

   The stronger finite-event result is that the total remains fixed at every reading exactly when the sum of changes assigned to each distinct reading is zero. Group equal readings and subtract consecutive cumulative totals. This proves necessity and sufficiency for any finite number of changes.

   The printed two-change result does not require a restriction on vector-space dimension.
3. **M SAYS LESS.** It proves a condition on two specified changes on one clock.
4. **Uncarried —** Everywhere, the actual simultaneity of all collapse effects, and independent action in every internal dimension.

### N14b — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** A supplied event reading does not specify a physical clock assignment across separated bodies.
3. **M SAYS LESS.**
4. **Uncarried —** The cross-body identification of readings and the proposed common \(T^*\).

### S14 DIFFERENCE — RIGHT WITH QUALIFICATIONS

The v0.2 restriction to two changes is correct.

The result concerns equal values of a specified scalar reading. It does not supply a correspondence of distant events with that reading.

The domain of S17 is a parameterized set. Membership in it does not establish a change at every member.

The quoted account of the other site's calculation cannot be checked from the supplied mathematical expressions.

---

## S15 — Changing earlier values

### N15a — M

1. **WELL FORMED — GAP.** The proposed replacement value must lie in \(W_i\). More importantly, the displayed update is a unary history transformation, while the declared event component has domain

   \[
   \mathbb R\times O\times(F\to W_i).
   \]

   No assumption guarantees an available label.
2. **FALSE AS WRITTEN** for the whole setting of section 0.

   **Counterexample class.** Let \(O=\varnothing\), let \(F\) be nonempty, and let at least one \(W_i\) contain two values. Supply an initial history.

   The domain of every event component is empty:

   \[
   \mathbb R\times\varnothing\times(F\to W_i)
   =\varnothing.
   \]

   There is no input at which such a component can change a frame.

   **Smallest instance.**

   \[
   I=\{i\},\quad F=\{f\},\quad W_i=\{0,1\},
   \quad O=\varnothing,\quad z_i(f)=0,\quad w=1.
   \]

   The unary history update exists. An evaluated event component giving that update does not exist.

   For an available \(o\in O\), a fixed \(T\), and \(w\in W_i\setminus\{z_i(f)\}\), the independent mathematical construction is valid. The component can ignore its first two arguments and replace the value at \(f\), preserving all other values.

   Thus the freedom of an evaluable component is established for every frame under those conditions.

   No ordering of \(F\) follows from the construction. The v0.2 distinction concerning earlier frames is correct.

3. **M SAYS LESS.** Permission to change a value does not establish an actual change.
4. **Uncarried —** Actual changes in past, present and future, the comparison ten seconds earlier, and a difference in previously observed readings.

### N15b — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No specified family of durable readings or equality condition is imposed elsewhere.
3. **M SAYS LESS.**
4. **Uncarried —** The asserted difference in earlier observations.

### S15 DIFFERENCE — PARTLY RIGHT

The passage correctly distinguishes possibility from an actual history.

Its claim about changes at every frame requires an available event label and suitable value sets. Neither the identity transformation nor a singleton value set requires any change.

The two references to ten seconds in S15 have no numerical counterpart in the mathematics.

---

## S16 — Pairing with earlier and later configurations

### N16a — D

1. **WELL FORMED — YES.** Both positive norms are required. They exclude empty mode sets and zero vectors.
2. **Definition check — PASS.** The denominator is a positive real number.
3. **M SAYS SOMETHING ELSE.** A normalized complex pairing is specified.
4. **Uncarried —** Its identification with the physical comparison described in S16.

### N16b — M

1. **WELL FORMED — YES**, with N16a's domain retained.
2. **TRUE.**

   \[
   Q^+=\sum_j|e^{i\theta_j}b_j^-|^2
   =Q^-,
   \]

   \[
   \sqrt{Q^-Q^+}=Q^->0.
   \]

   Therefore

   \[
   A(-,+)=
   \sum_j\frac{|b_j^-|^2}{Q^-}e^{i\theta_j}.
   \]

   The shares are nonnegative and sum to one. Zero individual coefficients pose no problem.

   Substitution of the printed phases gives exactly the section 0 pairing.
3. **M SAYS MORE.** It identifies a class of coefficient changes giving the translated pairing.
4. **Uncarried —** That the actual configurations are related by those phase changes and satisfy the stated comparison.

### N16c — M

1. **WELL FORMED — YES.** The sum-one hypothesis excludes an empty collection of modes.
2. **TRUE.** All four clauses are correct.

   | Claim | Document | Independent check |
   |---|---|---|
   | Upper bound | \(1\) | \(\sum_jr_j=1\) |
   | All phases multiples of \(2\pi\) | \(A=1\) | \(\sum_jr_j=1\) |
   | Lower bound for mode \(m\) | \(2r_m-1\) | \(r_m-(1-r_m)=2r_m-1\) |
   | Dominant share threshold | \(1/2\) | \(2r_m-1>0\iff r_m>1/2\) |
   | Equal phases | \(|A|=1\) | \(|e^{i\theta}|=1\) |
   | Two equal shares | \(1/2,1/2\) | \(1/2+1/2=1\) |
   | Cancellation condition | \(e^{i(\theta_1-\theta_2)}=-1\) | Same |

   The exact combined bound is

   \[
   \boxed{\max(0,2r_{\max}-1)\le |A|\le1.}
   \]

   For independently variable phases, the lower bound is attainable. If the largest share is at least half, align all others opposite it. If it is at most half, the lengths satisfy the closed-polygon inequalities and can form a closed polygon.

   Consequently, for independently variable phases,

   \[
   \exists(\theta_j):A=0
   \iff
   r_{\max}\le\frac12.
   \]

   A restriction to phases arising from a common displacement can reduce the attainable set. The printed proof makes no unjustified claim about that restricted case.

   At exactly \(r_{\max}=1/2\), cancellation is possible for suitable phases. The lower bound alone does not require cancellation.

3. **M SAYS MORE.** It establishes exact constraints on cancellation.
4. **Uncarried —** That actual comparisons take these values and that actual past and future configurations meet the proposed exclusion.

### N16d — P

1. **WELL FORMED — YES** as a stepwise magnitude condition.
2. **Premise check — PASS.** The inequality is the same membership condition used in N2d. The physical interpretation as an integrated cross term is reported without a separate derivation.
3. **M SAYS LESS.** It compares adjacent configurations through a tolerance.
4. **Uncarried —** Exact absence of interference when \(\eta>0\), comparison with every past and future version, and a physical identification of the pairing.

At an interior index, adjacent comparisons occur on both sides of that configuration. At the initial index \(0\), no earlier member of N2c's sequence is present.

### N16e — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** N16a defines a mathematical expression without fixing its physical identification. No operative threshold is supplied.
3. **M SAYS LESS.**
4. **Uncarried —** Which configurations are physically compared and the numerical tolerance.

### S16 DIFFERENCE — MOSTLY RIGHT

The v0.2 treatment of positive \(\eta\) is correct when understood as allowing nonzero values. Zero is also allowed.

The following distinctions are missing:

- At \(\eta>0\), cancellation and passing are different conditions.
- A share exceeding \(1/2\) prevents cancellation. It prevents passing whenever

  \[
  2r_{\max}-1>\eta.
  \]

- N16d concerns adjacent steps. It does not establish the assertion for arbitrary temporal separation.
- The initial index lacks an earlier member of the sequence.
- The mathematical pairing and its physical identification are separate.

---

# 5. Where collapse acts

## S17 — The domain

### N17a — D

1. **WELL FORMED — YES**, using the event-coordinate identification discussed in section 0 of this audit.
2. **Definition check — PASS.** For any supplied subsets \(B_P(t)\),

   \[
   \mathcal D_P\subseteq E,\qquad
   \mathcal D_P\times G/H\subseteq E\times G/H.
   \]

   Empty and full subsets are both permitted.
3. **M SAYS MORE.** It gives an observer-indexed product domain.
4. **Uncarried —** Which places belong to the causal region, which particles are included, and actual action at those places.

### N17b — P

1. **WELL FORMED — PARTLY.** The two proposed parts of the geometry are identified. The meaning of acting on them is not supplied as a map on that product.
2. **Premise check — PASS** as the stated scope of action.
3. **AGREES** with the broad spatial and internal coverage in S17.
4. **Uncarried —** Restriction to particles within a particular causal region and specification of its past and future membership.

### N17c — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** N17a is a parameterized definition and leaves \(B_P(t)\) arbitrary. The quoted sources report different statuses.
3. **AGREES** with the absence of a complete domain specification.
4. **Uncarried —** The claimed connection to the completion of cosmology work.

### N17d — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No numbered item specifies \(B_P(t)\) for all times. The quoted special-class interpretation supplies no such equation.
3. **M SAYS LESS.**
4. **Uncarried —** The actual boundary and its evolution for every observer.

### S17 DIFFERENCE — PARTLY RIGHT

The product-domain description and the lack of an equation for \(B_P(t)\) are correctly distinguished.

The passage misses two points.

1. Permitting \(t\in\mathbb R\) does not imply that any point is present at every time. A time slice may be empty.
2. Indexing domains by observers does not establish that different observers have different domains. The assignment can be constant in \(P\).

The universal distinction between observers' boundaries therefore does not follow from N17a alone.

---

## S18 — Common motion and separation

### N18a — M

1. **WELL FORMED — YES.**
2. **TRUE.**

   \[
   (x_a+D)-(x_b+D)=x_a-x_b.
   \]

   Applying any norm gives exactly the original distance. The result holds for every number of parts, including zero parts vacuously, one part, coincident parts and \(D=0\).

   It also holds in every vector-space dimension. The stronger statement that every relative displacement is preserved is already proved by the displayed identity.
3. **M SAYS LESS.** It establishes the effect of one common translation.
4. **Uncarried —** The necessity of internal action for decay, the claim concerning every fundamental attribute, and the enumeration of possible standing waves.

### N18b — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** No item gives the identified tie to Granularity or supplies a trip domain.
3. **M SAYS LESS.**
4. **Uncarried —** The asserted first pass, temporal ordering and complete list of standing waves.

### N18c — NS

1. **WELL FORMED — YES** as a statement concerning the absent specification of attributes on the product geometry.
2. **Status check — PASS.** N19d supplies particular examples of factor changes. It supplies no exhaustive attribute assignment. The tangent-direction statement relies on GEO N26b, which is only named.
3. **M SAYS LESS.**
4. **Uncarried —** Actual independent action on each fundamental attribute.

### S18 DIFFERENCE — PARTLY RIGHT

The corrected removal of an ordering in time is justified.

The passage identifies one unsupported implication, that internal change produces decay. It also needs to identify the converse implication actually central to the sentence.

N18a does not establish that an absence of internal action forces all places to undergo a single common translation. It therefore does not establish that decay requires internal action.

No definition of decay as the separation tested in N18a is supplied.

---

## S19 — Per-space and per-dimension maps

### N19a — D

1. **WELL FORMED — YES** on the stated product interpretation, with coordinate value sets understood. These sets are not separately named by symbols.
2. **Definition check — PASS.** Both map classes are meaningful. A product of no coordinate sets consists of one empty tuple.
3. **M SAYS SOMETHING ELSE.** It characterizes functional dependence of outputs on inputs.
4. **Uncarried —** The number of collapses, their independent occurrence, the stated absence of valid independent solutions and Granularity's restriction.

### N19b — M

1. **WELL FORMED — YES.** The v0.2 existence condition handles the empty configuration issue. For arbitrary infinite products, the ordinary choice assumption is relevant.
2. **TRUE.**

   **Part (i).** A family of coordinate maps directly defines one map on each product block.

   **Part (ii), sufficiency.** Suppose two coordinates in a block have at least two possible values each. The printed construction makes the output at one coordinate depend on the other. Two inputs agreeing at the first coordinate and differing at the second force different outputs at the first. A coordinate-only map cannot do this.

   **Part (ii), necessity.** If a block has no variable coordinate, its product has one point. If it has one variable coordinate, that coordinate determines its entire input. Every map of that block is therefore a map of the single variable coordinate together with the uniquely determined remaining coordinates.

   The corrected converse is complete.

   | Configuration case | Independent result |
   |---|---|
   | No blocks | One configuration, one map, both kinds |
   | Block with no dimensions | Singleton block |
   | All coordinate sets singletons | Both kinds coincide |
   | Exactly one variable coordinate per block | Both kinds coincide |
   | Two variable coordinates in one block | A separating map exists |
   | Empty configuration set | Its unique endomap belongs to both kinds |

   The smallest nontrivial separating instance uses one block with two binary coordinates. Its configuration set has \(2\cdot2=4\) members.

3. **M SAYS MORE.** It establishes an exact classification of when the two classes differ.
4. **Uncarried —** That the physical collapse belongs to one class, the number of events and the claimed absence of valid independent solutions.

### N19c — M

1. **WELL FORMED — YES.** The general statement concerns only candidates. The specialization explicitly requires an available input and candidate configurations.
2. **TRUE.**

   Let \(R\) be the range reached by the family. The hypothesis is precisely

   \[
   \mathrm{Cand}\subseteq R.
   \]

   Consequently

   \[
   R\cap\mathrm{Cand}=\mathrm{Cand}.
   \]

   This is valid for the empty candidate set, a singleton and arbitrary larger sets.

   For configuration-valued candidates, every constant map is per dimension and per space. An available input ensures that its output is reached.

   The stronger result for the unrestricted families is that each reaches the entire configuration set. Candidate restrictions are additional.

   The quoted DL fragment supports the use of a constant event for a candidate. Its surrounding types and full declarations are not reproduced, so equivalence with every detail of the abstract statement is not independently established.

3. **M SAYS SOMETHING ELSE.** It establishes equality of candidate reachability for unrestricted map classes.
4. **Uncarried —** The claimed absence of valid solutions involving independent internal dimensions and the asserted explanation of apparent per-space behavior.

### N19d — M

1. **WELL FORMED — YES.**
2. **TRUE.**

   **Part (i).** Left multiplication respects the equivalence classes:

   \[
   k(gh)=(kg)h.
   \]

   For every spin representative \(S'\),

   \[
   k_SS'=S'\iff k_S=I_2.
   \]

   Thus the corrected identity qualification is exact.

   A stronger quotient statement follows from N8b. For \(k_S\ne I_2\), the resulting quotient point also changes at every input. Otherwise \(g^{-1}kg\) would be a nonidentity member of \(H\) differing only in the first factor.

   **Part (ii).** For right multiplication by \(M\), compatibility with \(h_1\) forces

   \[
   b=0,\qquad a=1,\qquad \Delta M=M\Delta.
   \]

   Conversely commutation supplies compatibility with every \(h\in H\).

   Write

   \[
   M=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
   \]

   The two off-diagonal commutation conditions are

   \[
   (\zeta-\zeta^{-1})b=0,\qquad
   (\zeta^{-1}-\zeta)c=0.
   \]

   Since \(\zeta\ne\zeta^{-1}\), both off-diagonal entries vanish. Every diagonal \(M\in SU(2)\) commutes with \(\Delta\), including \(I_2\).

   The proof is complete from the printed group expressions.
3. **M SAYS SOMETHING ELSE.** It classifies particular maps on a quotient.
4. **Uncarried —** Physical action on every dimension, the count of collapses and the restriction to valid outcomes.

### N19e — NS

1. **WELL FORMED — PARTLY.** The absent physical assignment is identifiable. The assertion that no per-attribute map is on file is broader than the examples in N19d allow if factor changes are themselves called attribute changes.
2. **Status check — PASS** for the absence of a specified full per-dimension collapse on \(G/H\). Some isolated factor maps are explicitly present.
3. **M SAYS LESS.**
4. **Uncarried —** A correspondence between the earlier dimension descriptions and the proposed internal product geometry.

### S19 DIFFERENCE — PARTLY RIGHT

The v0.2 corrections to the equivalence in N19b and reachability in N19c are mathematically sound.

The passage misses four distinctions:

1. Independence of functional inputs does not count physically separate collapse events.
2. Equal candidate reachability does not establish equality of maps, probabilities, joint distributions or behavior at a fixed input under a fixed map.
3. Constant maps demonstrate that independent coordinate maps can reach every candidate in the stated abstract class. They do not support the claim that no valid independent solutions exist.
4. The change from 26 to 16 dimensions is reported from an external decision. Neither dimension count implies a corresponding number of collapse events.

The supplied mathematics uses

\[
16=4+12,
\]

and has no derivation of 26 collapse events.

---

## S20 — Separate block inputs and joint outcomes

### N20a — P

1. **WELL FORMED — YES.**
2. **Premise check — PASS.** The restriction is already built into the type of section 0 and N3a.
3. **AGREES** with the status of the stated premise. The mathematical form is more specific than the sentence.
4. **Uncarried —** The stated reason concerning life.

The restriction concerns the ordinary block inputs. A shared \(T\) and a shared label remain available to every block.

### N20b — M

1. **WELL FORMED — YES.** The v0.2 assumptions fix \(T,z\) and explicitly require independence for the product calculation.
2. **TRUE.**

   For fixed \(T,z\), each output has the form

   \[
   Y_i=f_i(o),
   \]

   hence the joint output is

   \[
   Y=(f_i(o))_{i\in I}.
   \]

   This does not require the outputs actually to be correlated. Constant outputs and product distributions are possible.

   For two independent draws,

   \[
   P_{\rm independent}(y_1,y_2)=P_1(y_1)P_2(y_2).
   \]

   Equality to \(P\) holds precisely under the displayed factorization condition.

   For a diagonal distribution positive at two different diagonal pairs,

   \[
   P(y,y')=0,\qquad
   P_1(y)P_2(y')>0.
   \]

   The product distribution therefore differs. A diagonal distribution supported at exactly one point is an equality case.

   A nonempty probability distribution excludes an empty product of outcome sets.

#### Independent check of the toy calculation

| Outcome | Original joint distribution | Independent draws | Alternative dependent draws |
|---|---:|---:|---:|
| \(++\) | \(3/4\) | \(9/16\) | \(1/2\) |
| \(+-\) | \(0\) | \(3/16\) | \(1/4\) |
| \(-+\) | \(0\) | \(3/16\) | \(1/4\) |
| \(--\) | \(1/4\) | \(1/16\) | \(0\) |
| Total | \(1\) | \(1\) | \(1\) |

For independent draws,

\[
\frac34\frac14+\frac14\frac34
=\frac3{16}+\frac3{16}
=\frac6{16}
=\boxed{\frac38}.
\]

For the alternative dependent distribution,

\[
\frac14+\frac14=\boxed{\frac12}.
\]

Its two positive-sign marginals are each

\[
\frac12+\frac14=\frac34.
\]

Its negative-sign marginals are each \(1/4\).

All printed numbers agree.

The shared-label example reproduces the stated joint distribution when the labels \(++\) and \(--\) have probabilities \(3/4\) and \(1/4\), respectively. The sign maps alone do not assign those probabilities.

The general result was proved independently of the example.

3. **M SAYS MORE.** It establishes a precise dependence representation and a product-distribution criterion.
4. **Uncarried —** The necessity of the premise for life and any assertion that actual outputs must be correlated.

### N20c — NS

1. **WELL FORMED — YES** as the absence of a specified split.
2. **Status check — PASS**, with a qualification. The existence of one internal manifold does not determine that it is one event block or determine a basis for component maps.
3. **M SAYS LESS.**
4. **Uncarried —** The physical split to which the premise applies.

### S20 DIFFERENCE — MOSTLY RIGHT

The v0.2 corrections concerning fixed inputs and independence are correct.

Three refinements are necessary.

- A common label permits dependence. It does not require it.
- The deterministic dependence on a common label for fixed \(T,z\) follows even for a general deterministic joint map of those fixed inputs and that label. That conclusion alone cannot establish SEPARATE.
- The shared-label example uses the specified probability distribution in addition to the sign maps.

The quoted reason concerning life is correctly identified as carrying no mathematical consequence here.

---

## S21 — Dependence of other waves

### N21a — NF

1. **WELL FORMED — PARTLY.** The intended dependence claim is identifiable. The universal statement involving \(\psi_X(x)\) lacks a supplied definition of the family, the indexing set and the observable domain.
2. **Status check — PASS.** No item proves universal odds changes. The two quoted source statuses disagree.
3. **M SAYS LESS.**
4. **Uncarried —** Universal collapse of every wave and universal dependence.

### N21b — M

1. **WELL FORMED — YES.** Positive denominators and positive occupied-option factors ensure the displayed ratios exist.
2. **TRUE.**

   For every occupied passing option,

   \[
   \frac{P_i^+}{P_i^-}
   =
   \frac{v_i^+}{v_i^-}\frac{Z^-}{Z^+}.
   \]

   If all local ratios equal \(\rho\), then

   \[
   Z^+=\rho Z^-,
   \]

   so all odds remain unchanged. Conversely, unchanged odds force

   \[
   \frac{v_i^+}{v_i^-}=\frac{Z^+}{Z^-}.
   \]

   The one-occupied-option case gives probability one both before and after.

   **Independent numerical check.**

   \[
   (1,2)\longrightarrow(2,4).
   \]

   The additive changes are \(1,2\). The multiplicative changes are

   \[
   2/1=2,\qquad4/2=2.
   \]

   Both factors therefore double and the normalized odds remain unchanged for every fixed mask and share vector with positive total.

   For equal occupied shares, the normalized pairs are explicitly

   \[
   (1/3,2/3)\longrightarrow(1/3,2/3).
   \]

   The v0.2 replacement of unequal additive changes by unequal ratios is correct.

   A stronger statement identifies the direction of each change. The quotient \(Z^+/Z^-\) is the weighted average of the local ratios under \(P^-\). An occupied probability increases precisely when its local ratio exceeds that average.

3. **M SAYS LESS** about universal dependence and **MORE** about its exact conditional probability criterion.
4. **Uncarried —** That a collapse actually changes those factors, that all waves overlap, and that all observable contents become dependent.

### N21c — NS

1. **WELL FORMED — YES** as a record of two absent connections.
2. **Status check — PASS.** Neither universal internal nonvanishing nor the asserted remote factor changes are supplied elsewhere.
3. **M SAYS LESS.**
4. **Uncarried —** Universal overlap and the actual changes of remote odds.

### S21 DIFFERENCE — MOSTLY RIGHT

The corrected ratio criterion is accurate.

The first part of the passage identifies the issue as a domain question. A spatial domain alone does not establish that every wave is represented in the event configuration, nor that an event changes each represented wave.

The mathematics also leaves distinct:

- Presence in the configuration.
- Nonzero overlap.
- Change in odds.
- Statistical dependence.

None of the four is generally equivalent to the others under the printed definitions.

---

# 6. What is kept

## S22 — Totals and rolls

### N22a — D

1. **WELL FORMED — YES**, with the coefficients understood as complex scalars, consistently with the preceding coefficient setting.
2. **Definition check — PASS.** The normalization condition excludes empty \(J\). The test on modes is now explicitly local to this construction.

   A roll has exactly one unit-magnitude entry and all other entries zero. Its occupied entry must lie at a passing mode with initially nonzero coefficient.

   A normalized input need not admit any roll. This happens when none of its occupied modes passes.
3. **M SAYS MORE.** It specifies one weighted-total expression and one restricted output class.
4. **Uncarried —** Physical validity of that total expression and its identification with conserved quantities.

The full meanings of the three Lean predicates are not supplied independently of the writer's interpretation.

### N22b — P

1. **WELL FORMED — YES** as a condition on a supplied occurrence relation, conserved readings, normalized inputs and normalized outputs. The occurrence relation is not independently defined extensionally.
2. **Premise check — PASS.** Both conservation and occurrence of every roll are explicitly assumed.

   The latter is stronger than mere existence of one occurring outcome.

   The v0.2 requirement that occurring outputs are normalized makes their weighted totals well formed.
3. **M SAYS MORE.** It adds a particular total expression, a specified list and the occurrence of every roll.
4. **Uncarried —** Absolute unprovability and the applicability of the retired roll setting to actual product-geometry configurations.

### N22c — M

1. **WELL FORMED — YES.**
2. **TRUE.** For a passing occupied mode \(j\),

   \[
   \sum_k|(e_j)_k|^2=1,\qquad
   \operatorname{wtotal}(q,e_j)=q_j.
   \]

   The unit vector is a roll, and ROLLS-OCCUR makes it an occurring outcome. Conservation therefore gives

   \[
   q_j=\operatorname{wtotal}(q,b).
   \]

   Every pair of passing occupied modes consequently agrees for every conserved reading.

   With no passing occupied mode, the universal claim is vacuous. With one such mode, the conclusion remains substantive because other occupied but excluded modes can contribute to the input total.

   All steps are valid.
3. **M SAYS MORE.** It establishes a strong necessary face condition under two premises.
4. **Uncarried —** That these premises hold in the intended physical setting.

### N22d — M

1. **WELL FORMED — YES**, with keeping interpreted as keeping the total for every roll from the supplied input.
2. **TRUE.**

   A roll has exactly one occupied coordinate \(j\), with magnitude one. Hence

   \[
   \operatorname{wtotal}(q,c)=q_j.
   \]

   Every passing occupied \(j\) admits \(e_j\). Therefore

   \[
   \begin{aligned}
   &\text{every roll preserves the total}\\
   &\iff
   q_j=\operatorname{wtotal}(q,b)
   \text{ for every passing occupied }j.
   \end{aligned}
   \]

   The equivalence remains valid with no rolls. Both universal statements are then vacuously true.

   For two occupied modes with \(\alpha=|b_j|^2\in(0,1)\), the total is

   \[
   \alpha q_j+(1-\alpha)q_l.
   \]

   Its difference from \(q_j\) is

   \[
   (1-\alpha)(q_l-q_j),
   \]

   which is nonzero whenever \(q_l\ne q_j\). The corresponding difference from \(q_l\) is also nonzero.

   This proves the general claim independently of the toy calculation.

#### Independent check of the toy calculation

\[
b=(1/\sqrt2,1/\sqrt2),\qquad q=(0,2).
\]

| Quantity | Document | Independent check |
|---|---:|---:|
| First share | \(1/2\) | \(|1/\sqrt2|^2=1/2\) |
| Second share | \(1/2\) | \(1/2\) |
| Sum of shares | 1 | \(1/2+1/2=1\) |
| Input total | 1 | \(0(1/2)+2(1/2)=1\) |
| First roll total | 0 | \(0(1)+2(0)=0\) |
| Second roll total | 2, implicit in quotation | \(0(0)+2(1)=2\) |

The changes from the input total are exactly \(-1\) and \(+1\).

Both rolls fail to preserve the input total. The example is valid.

3. **M SAYS MORE.** It gives an exact criterion and proves nonimplication from the roll definitions.
4. **Uncarried —** Absolute unprovability of conservation and its application outside the roll setting.

### N22e — M

1. **WELL FORMED — YES**, with complex coefficients and N22a's normalization.
2. **TRUE.** If \(b\) is supported only at \(j\), then

   \[
   |b_j|^2=1.
   \]

   Every roll is supported on the same coordinate and satisfies

   \[
   |c_j|=1.
   \]

   Every complex number of magnitude one has the form \(e^{i\phi}\) for some real \(\phi\). Thus

   \[
   c=e^{i\phi}e_j,\qquad
   \operatorname{wtotal}(q,c)=q_j
   =\operatorname{wtotal}(q,b).
   \]

   The v0.2 qualification concerning N22b is correct.

   The stronger result is that all rolls supported on a common-reading subset preserve the total whenever that common reading equals the input total, as N22d proves.
3. **M SAYS MORE.** It identifies a class that needs no additional conservation premise.
4. **Uncarried —** The general physical conservation assertion.

### N22f — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS WITH A RECORDED CONFLICT.** The supplied quotations establish different reported positions concerning the physical setting and scope of a face. No numbered mathematical item settles the correspondence between a complete closed system and a mode of \(J\).
3. **M SAYS LESS.**
4. **Uncarried —** The physical reading of each total and the scope of the configurations to which it applies.

### N22g — NS

1. **WELL FORMED — YES.**
2. **Status check — PASS.** The four specified classes of readings are not assigned to modes of the proposed product geometry. Naming an electric winding does not supply those assignments.
3. **M SAYS LESS.**
4. **Uncarried —** The four physical mode readings on \(E\times G/H\).

### S22 DIFFERENCE — MOSTLY RIGHT

The v0.2 recognition that N22c needs both parts of N22b is correct.

The exact conclusion of N22d concerns the preservation of every permitted roll. It does not independently characterize preservation by a separately specified subset of actually occurring outcomes.

The stated nonimplication from the roll definitions is proved. Absolute unprovability is not.

The passage should also distinguish two logically different possibilities:

- Different readings among passing occupied modes.
- A common reading among passing occupied modes that nevertheless differs from the input total because excluded modes contribute.

N22c excludes both under its premises.

The full statement immediately preceding the second quoted sentence of S22 is omitted. Its exact identification with a particular mathematical assertion therefore cannot be checked.

---

# 7. What is there afterwards

## S23 — Forms of the outcome

### N23a — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** Several mathematical constructions are present. None is declared to be the uniquely selected physical outcome form.
3. **M SAYS LESS.**
4. **Uncarried —** The asserted freezing of position and the explanation based on knowledge of position.

### N23b — M

1. **WELL FORMED — YES.** Part (i) now includes normalization. Part (ii) supplies the measure, measurability and positive norm. Part (iii) uses the roll definition.
2. **TRUE.**

   **Part (i).**

   \[
   |e^{i\theta_j}b_j|^2=|b_j|^2.
   \]

   Hence every mode share, the set of occupied modes and every stated weighted total are unchanged. The result also covers zero coefficients.

   **Part (ii).**

   \[
   |\psi'(y)|^2=|\psi(y-D)|^2.
   \]

   Translation invariance of the Lebesgue integral gives

   \[
   \int|\psi'|^2=\int|\psi|^2.
   \]

   Finiteness of the moved first moment follows from

   \[
   \int |u+D||\psi(u)|^2\,du
   \le
   \int |u||\psi(u)|^2\,du+
   |D|\int|\psi(u)|^2\,du.
   \]

   With the common positive denominator,

   \[
   \frac{\int y|\psi'(y)|^2\,dy}{\int|\psi'|^2\,dy}
   =
   \frac{\int u|\psi(u)|^2\,du}{\int|\psi|^2\,du}+D.
   \]

   The proof uses an ordinary change of integration variable. The finite-moment justification follows directly from the displayed bound above.

   For \(D=0\), the density and centre are unchanged. The measurable phase may vary arbitrarily.

   This proof works in every finite spatial dimension.

   **Part (iii).** The roll has one occupied coordinate. All other originally occupied coordinates are emptied. The stronger statement applies even with one passing occupied mode and additional failing occupied modes.

3. **M SAYS SOMETHING ELSE.** It establishes what three mathematical constructions preserve or change.
4. **Uncarried —** Actual freezing of position, the role of knowledge, and the asserted extension into past and future.

### S23 DIFFERENCE — RIGHT

The v0.2 distinction between mode occupancy and spatial localization is essential and correct.

The translated density has unchanged shape under translation. The phase-only construction preserves mode shares. The roll preserves a single occupied mode. No general spatial localization conclusion for the first or third construction follows without a supplied relation between modes and spatial values.

The report of five external forms cannot be independently checked from the three forms reproduced here.

---

## S24 — Stability and survival

### N24a — D

1. **WELL FORMED — YES.** The \(p_k\) are supplied numbers in \([0,1]\), and \(S_0=1\) gives the empty-product case.
2. **Definition check — PASS.** The survival expression is mathematically defined even after a previous zero survival value. A conditional probability at an unreachable opportunity is not uniquely determined by observed survival.
3. **M SAYS SOMETHING ELSE.** It describes survival through a sequence of opportunities.
4. **Uncarried —** The stability of the selected solution, isolation of a parent and spatial separation of internal contents.

### N24b — M

1. **WELL FORMED — YES.** The survival interpretation supplies the event \(N>n\). The first split time may initially be allowed to take the value infinity.
2. **TRUE.**

   **Part (i).**

   If all \(p_k=0\),

   \[
   S_n=\prod_{k=1}^n1=1.
   \]

   If some \(p_m>0\),

   \[
   0\le S_m\le1-p_m<1.
   \]

   Both directions are proved for arbitrary sequences.

   **Part (ii).**

   Put \(q=1-p\), so \(0\le q<1\). Then

   \[
   P(N>n)=q^n.
   \]

   Thus

   \[
   P(N=\infty)=\lim_{n\to\infty}q^n=0.
   \]

   The tail-sum identity follows from

   \[
   N=\sum_{n=0}^\infty\mathbf1_{\{N>n\}},
   \]

   followed by summation of nonnegative terms.

   Therefore

   \[
   \mathbb E[N]
   =\sum_{n=0}^\infty q^n
   =\frac1{1-q}
   =\boxed{\frac1p}.
   \]

   | Quantity | Document | Independent check |
   |---|---:|---:|
   | \(S_0\) | 1 | Empty product \(=1\) |
   | Constant-chance survival | \((1-p)^n\) | \((1-p)^n\) |
   | Probability of eventual splitting for \(p>0\) | 1 | \(1-\lim q^n=1\) |
   | Mean opportunity | \(1/p\) | \(1/p\) |
   | Endpoint \(p=1\) | Covered | \(N=1,\ \mathbb E[N]=1\) |
   | Endpoint \(p=0\) | Excluded in (ii) | \(S_n=1,\ N=\infty\) |

   For \(p=1\), the zeroth survival term is the empty product \(1\), and every subsequent term is \(0\). There is no division by zero.

   A stronger general result for varying opportunities is

   \[
   P(N=\infty)=\lim_{n\to\infty}\prod_{k=1}^n(1-p_k),
   \]

   \[
   \mathbb E[N]
   =
   \sum_{n=0}^\infty\prod_{k=1}^n(1-p_k),
   \]

   with the mean allowed to be infinite.

   Constant conditional split chances suffice for the printed result. Independence of a separate collection of trials is unnecessary.

3. **M SAYS LESS.** It establishes a survival criterion and a constant-chance mean.
4. **Uncarried —** That actual outcomes are stable, that no other particles are present, and that sufficient internal separation occurs.

### N24c — NF

1. **WELL FORMED — YES.**
2. **Status check — PASS.** N24a defines a conditional survival expression. N24b establishes properties for supplied chances. Neither gives the chance sequence of a named parent or establishes the stated physical stability theorem.
3. **M SAYS LESS.**
4. **Uncarried —** The stability of actual configurations, a specified physical survival function and an applicable separation condition.

The v0.2 distinction between an abstract survival expression and the survival of a named parent is correct.

### N24d — NS

1. **WELL FORMED — PARTLY.** The missing internal separation comparison is identifiable. The claim that the word “apart” necessarily requires a distance is stronger than the supplied mathematics establishes.
2. **Status check — PASS** concerning the absence of a specified internal separation comparison or metric.
3. **M SAYS LESS.**
4. **Uncarried —** The meaning of sufficient internal separation in the proposed geometry.

### S24 DIFFERENCE — MOSTLY RIGHT

The stability criterion is correctly restricted to survival at every opportunity. The withdrawal of the asserted necessity of the one-to-two map is justified.

The passage misses that:

- The criterion \(S_n=1\) concerns the whole sequence of survival values. It says nothing about whether a specified actual configuration satisfies it.
- A mean number of opportunities is not a mean elapsed time.
- The existence of a single universal separation distance does not follow from the abstract survival expression.
- The necessity of a numerical distance for every possible meaning of “apart” has not been established.

The wording about isolation has no mathematical counterpart.

---

## S25 — Existence of a next step

### N25a — P

1. **WELL FORMED — YES.**
2. **Premise check — PASS.** Nonemptiness is precisely the stated condition on the supplied passing sets.

   In the N2d setting this is already implied by the membership of the selected steps.
3. **M SAYS MORE.** It supplies an explicit universal existence premise.
4. **Uncarried —** The stated argument concerning the existence of life.

### N25b — M

1. **WELL FORMED — YES** within section 0's domain \(0\le\eta<1\). The phrase concerning every \(\eta<1\) inherits that threshold domain.
2. **TRUE.**

   Part (i) follows immediately from N2f at each \(k\).

   For part (ii), if every occupied mode has the same wave vector and frequency,

   \[
   A(x,t)=
   e^{i(k\cdot x-\omega t)}
   \sum_jr_j
   =
   e^{i(k\cdot x-\omega t)}.
   \]

   Hence

   \[
   |A(x,t)|=1>\eta,
   \qquad
   \mathrm{Pass}(A,\eta)=\varnothing.
   \]

   The statement is valid for a single mode and every larger number of identical modes.

   The stronger necessary condition is that at least two **positive-share** modes have different wave vectors or frequencies. Adding distinct modes of zero share cannot help.

   Distinct occupied modes alone are insufficient. N16c gives the additional necessary condition

   \[
   r_{\max}\le\frac{1+\eta}{2}.
   \]

   For instance, with shares \(3/4,1/4\), every pairing magnitude is at least

   \[
   2(3/4)-1=1/2.
   \]

   No displacement passes for \(\eta<1/2\), even when the two modes differ.

   The printed item asserts necessity, so this stronger observation does not contradict it.

3. **M SAYS MORE.** It proves existence of a minimum under conditions and excludes a class of packets from the premise.
4. **Uncarried —** The claims connecting life to the existence or absence of a next step.

### S25 DIFFERENCE — RIGHT

The stated distinction between the physical motivation, the model premise and its mathematical consequences is correct.

The result also establishes a direct compatibility requirement. N25a cannot apply at an index carrying one of the excluded packets with the section 0 pairing.

---

# 8. S26 — The author's scope statement

S26 introduces no additional numbered N items. Its cross-references to N4a–N4d and N23a have already been checked.

**DIFFERENCE — RIGHT**, with one textual qualification.

The supplied material records the scope restriction and the status of the outcome's form. No numbered item establishes the assertion about complexity, and none supplies mathematical content for the excluded matters.

The reported MAP ordering is an external citation whose surrounding material is unavailable.

---

# 9. Audit of the document's summary lists

## 9.1 The sixteen entries reported as absent

| Entry | Independent finding |
|---|---|
| 1. Options and vectors on the 16 | Confirmed absent as a specified physical construction. Abstract definitions are present. |
| 2. Join of labels and points | Confirmed absent. |
| 3. Level 3 finite set and table | Confirmed absent. |
| 4. Internal fineness | Confirmed absent. |
| 5. Internal step and combined length | Confirmed absent. |
| 6. Frames and event times | Confirmed absent. |
| 7. Internal centre | Confirmed absent. |
| 8. Internal weights and remote changes | Confirmed absent. |
| 9. Multiple-particle measurement frame and conversions | Confirmed absent. |
| 10. Intended reading of the third line | The alternative intention is unconfirmed. The printed value is explicitly \(0.52\). |
| 11. Boundary equation for every time | Confirmed absent. |
| 12. Attributes, dimensions and component split | Full collapse specification absent. N19d contains particular factor maps. |
| 13. Four conserved readings on product modes | Confirmed absent. |
| 14. Internal separation distance | Confirmed absent. Its necessity for every separation comparison is not established. |
| 15. Derivation of NEAREST | Confirmed absent from the supplied mathematics. |
| 16. Universal internal nonvanishing | Confirmed absent. |

The corrected section 9 item 1 has one minor scope discrepancy. Section 0 declares \(F\) nonempty, while the summary says N3a works for any set \(F\). Its type does extend mathematically to the empty set, where there is exactly one history per block. That is an extension of the declared setting.

The summary's list of thirteen NF items is complete.

## 9.2 Counts of labels

| Label | Independent count |
|---|---:|
| DEFINITION, including plural headings | 12 |
| MATHEMATICS | 33 |
| MODEL PREMISE | 9 |
| NOT FIXED | 13 |
| NOT STATED ON FILE | 18 |
| OUT OF SCOPE BY THE AUTHOR'S WORD | 4 |
| OBSERVED | 0 |
| **Total** | **89** |

\[
12+33+9+13+18+4=89.
\]

---

# 10. Audit of the lead's notes

The candidate observations are not inputs to any of the 33 mathematical proofs.

The original publications and measurement records are unavailable in the supplied message. Their empirical accuracy cannot be independently established here.

The following numerical statements can nevertheless be checked or distinguished from derived results.

| Printed quantity | Independent check |
|---|---|
| Three-path bound \(10^{-2}\) | \(10^{-2}=1/100=0.01\) exactly. The empirical bound itself is quoted. |
| \(\lambda_\mu=10000000000000/21969803\ {\rm s}^{-1}\) | Exact stated fraction. Its reciprocal is \(21969803/10000000000000\ {\rm s}=0.0000021969803\ {\rm s}\). |
| Two equal propagation contributions \(2d/C\) | \(d/C+d/C=2d/C\), for \(C\ne0\). The physical assumptions producing the two contributions are not supplied. |
| Common-update value \(0\) | Equal readings have difference \(0\). The complete proposed comparison is not reproduced. |

No uncertainties for the quoted lifetime fraction are printed. None can be recovered by arithmetic alone.

There is a direct textual inconsistency in the closing paragraph of section 10. It describes four NF subjects as having data named. N3d quotes a source saying no observation is named for the next-frame centre, and N23a quotes a source saying no data are named for the outcome's form. The assertion about all four subjects having named data is unsupported by the supplied material.

The requested check excludes external physical comparisons. None has been used to decide a mathematical verdict.

---

# A. Hidden premises and dependencies

This list distinguishes assumptions actually missing from mathematical arguments from premises that are explicitly stated and therefore legitimate conditions of the corresponding results.

## A1. Missing or insufficiently restricted premises

| Item | Premise or restriction | What depends on it |
|---|---|---|
| N5a | An occurring collapse, or independently \(Q_{\rm pass}>0\) | Definition and normalization of the odds |
| N6c | Proportionality restricted to passing options, or every option passing for the all-option conclusion | Necessity of the stated proportionality |
| N6c | Positive volume multiplier when switching to the quoted volume expression | Absorption of that multiplier into a positive constant |
| N15a | An available event label | Evaluation of a component at an event |
| N15a | \(w\in W_i\) and the distinction between a unary update and the full component type | Validity of the proposed history update |
| N20b toy | Probabilities \(3/4,1/4\) assigned to the two common labels | Reproduction of the stated joint distribution |

## A2. Ordinary mathematical ingredients

| Item | Ingredient | Finding |
|---|---|---|
| N1d | Rational density and order completeness | Legitimate mathematical facts |
| N1f | Empty-product and zeroth-power conventions | Explicitly supplied in v0.2 |
| N2f | Finite-dimensional norm equivalence, compactness and continuous attainment | Legitimate and identified |
| N2g | Countable choice for arbitrary nonempty passing sets | Used implicitly in the simultaneous selection |
| N8b | Endpoint property of a lifted closed path | Quoted from GEO and used correctly |
| N11b | Compact boundaryless manifold, local charts and invariance of domain | Stated or quoted and used correctly |
| N19b | Nonempty products of nonempty coordinate sets | Automatic in finite products, ordinary choice for unrestricted products |
| N22e | Unit complex numbers have real phase representations | Elementary mathematical fact |
| N23b | Translation invariance and change of integration variable | Legitimate mathematical facts |
| N24b | Continuity of probability for decreasing events, tail-sum identity and geometric summation | Legitimate mathematical facts |

These mathematical ingredients do not supply additional physical assumptions.

## A3. Explicit physical and model dependencies

The following dependencies remain conditional. None is established as an observation by this document.

| Dependency | Status in the supplied material | Results depending on it |
|---|---|---|
| Nonempty Choice and one drawn label at a collapse | MODEL PREMISE, N1b | N5a in its occurring-collapse setting, N7a |
| Restricted additivity, nonnegativity and certainty | UNTRACED, N1d | Interpretation of the chance function as the share |
| Passing successors and NEAREST | SUCC-OPT UNTRACED, NEAREST MODEL PREMISE | N2e and the physical reading of N2f–N2g |
| The chosen pairing and threshold | Partly UNTRACED and NF | Physical readings of N2d–N2g, N16b–N16d, N25b |
| One common reading and label | MODEL PREMISE, N3b | Interpretation of N3c and N20b |
| REGION-ACTION | UNTRACED | Physical equivalence of the two odds expressions |
| Product geometry and chart | MODEL PREMISE and conditional chart premise | Geometric interpretation of N8b, N11b and N19d |
| Particle-frame measurement | MODEL PREMISE, N10a | Physical interpretation of the step length |
| Separate block inputs | MODEL PREMISE, N20a | Interpretation of the common-label argument |
| Weighted-total expression | UNTRACED, N22a | Physical reading of N22c–N22e |
| Conservation and occurrence of every roll | MODEL PREMISE, with the latter formalization UNTRACED | N22c |
| Existence of a passing successor | MODEL PREMISE, N25a | N25b(i) |

For the abstract mathematical deductions, additional external physical premises used in my audit are **none**.

---

# B. Generality and exactness

## B1. Results proved for their full stated classes

The following general proofs are valid within their mathematical hypotheses:

- N1c and N1d, including zero probabilities and rational endpoints.
- N1f, including zero steps, zero turn factors and no coordinates.
- N2a and N2b, with positive retained mass.
- N2e and N2f, including tied minima.
- N2g, for a supplied family of nonempty passing sets.
- N3c, for finite frame and choice sets under the stated injectivity condition.
- N6b, including the singleton-competitor case.
- The abstract proportionality theorem of N6c on \(K\).
- N7a at an occurring collapse.
- N8b, for every element and every applicable lifted closed path.
- N11b, under the stated geometric premises.
- N12b, for arbitrary finite weighted point collections satisfying the denominator condition.
- N14a, for every nonzero change vector and pair of real event readings.
- N16b and N16c, for arbitrary finite mode collections satisfying their normalization conditions.
- N18a, for arbitrary collections of translated parts.
- N19b and N19c, including singleton and empty-product cases.
- N19d, including identity multiplication.
- N20b, for arbitrary finite joint distributions of two blocks, and the arbitrary-block common-label representation.
- N21b, including one occupied passing option.
- N22c–N22e, including cases with no permitted roll wherever their universal statements apply.
- N23b, with the stated normalization and integrability conditions.
- N24b, including \(p=1\).
- N25b, including every allowed threshold and one-mode packets.

## B2. Special cases whose scope must remain explicit

| Item | Exact limitation |
|---|---|
| N2g | Pairings are supplied in advance. Its proof does not handle arbitrary dependence on previously selected configurations. |
| N6c | The normalized equality concerns the common retained support. |
| N8b | The result concerns lifted closed paths with distinct endpoints in the covering space. |
| N11b | The global coordinate obstruction concerns the complete compact internal manifold. |
| N13a | Exactly the three supplied samples and two reported numerical readings are tested. |
| N14a | Two specified compensating changes are tested. |
| N15a | An actual component evaluation requires a label and suitable value sets. |
| N16b | The stated translation expression requires phase-related coefficients. |
| N16c(iv) | The exact opposite-phase criterion is the two-equal-share case. |
| N18a | Every part receives the same translation. |
| N19d | The quotient result classifies two particular classes of multiplication maps. |
| N20b | The product criterion is printed for two blocks. The common-label representation has arbitrary block count. |
| N21b | Mask and shares are fixed, and both normalizations remain positive. |
| N22c–N22e | The calculations use the specified roll construction. |
| N23b | Three proposed mathematical forms are examined. |
| N24b(ii) | The mean \(1/p\) requires constant positive conditional split chance. |
| N25b(ii) | Different occupied modes are necessary and are not sufficient in general. |

## B3. Approximations

No numbered mathematical proof requires an approximation.

The following are exact:

\[
d_c(s_k)=\inf_{s\in\mathrm{Pass}_k} d_c(s),
\]

\[
t_\eta=\frac{2\arccos(\eta)}{\Omega_\Delta},
\]

\[
\max(0,2r_{\max}-1)\le |A|\le1,
\]

\[
P_{\rm mixed}=\frac38,\qquad
P_{\rm mixed,alternative}=\frac12,
\]

\[
\operatorname{wtotal}(q,b)=1,\qquad
\operatorname{wtotal}(q,e_1)=0,
\]

\[
\mathbb E[N]=1/p.
\]

The decimals in N13a were used at every printed digit. No rounding was performed.

The phrase concerning closeness to \(0.5\) has no stated tolerance and therefore supplies no exact mathematical test.

All three passages headed as toy calculations are arithmetically correct. Their preceding general conclusions have independent proofs.

---

# C. Consistency

## C1. Direct inconsistencies or overstatements

### C1.1 N1b, S1 DIFFERENCE and N5a

S1 DIFFERENCE correctly recognizes that N1b can hold without any collapse.

N5a uses N1b as though it supplied positive total action without an occurring-collapse condition.

The empty-collapse counterexample distinguishes those assertions.

### C1.2 N2c and the assertion that no item says a collapse takes place

N2c introduces a sequence indexed by successive collapses. Its instantiated setting presupposes those collapses.

The claim that no derivation establishes occurrence is accurate. The stronger statement concerning every possible item is not.

### C1.3 N6c and S6 DIFFERENCE

The theorem on the retained set is correct.

The unrestricted proportionality statement concerning each option is stronger than the normalized-odds equality. Excluded entries are unconstrained by that equality.

### C1.4 N15a and the empty option set

Section 0 permits \(O=\varnothing\).

N15a claims availability of a change through the event-component type without supplying an event label. The unary update and an evaluated event component have different requirements.

### C1.5 N19e and N19d

A complete per-attribute collapse specification is absent.

N19d nevertheless supplies particular valid maps that change one factor alone. A blanket assertion excluding even the existence of such examples conflicts with N19d.

### C1.6 N20c and section 9

N20c refers to one internal block. Section 9 says blocks on the product geometry are not supplied.

One internal manifold is specified. Its status as precisely one event block does not follow from that fact.

### C1.7 Section 10 and N3d/N23a

The closing paragraph says data are named for all four listed NF subjects. Two of the supplied quotations explicitly report the absence of named data or observations.

### C1.8 Document version in the closing attribution

The header identifies the document as version 0.2. The closing attribution identifies version 0.1.

This is a metadata inconsistency and has no effect on the calculations.

## C2. Conditional incompatibilities

These are genuine restrictions on combining items. They do not invalidate the individual conditional proofs.

### N2d and N25a against N25b(ii)

For a packet with identical occupied wave vectors and frequencies,

\[
\mathrm{Pass}(A,\eta)=\varnothing.
\]

N25a requires a nonempty passing set. N2d requires a selected member.

Those premises cannot simultaneously hold for such a packet and the section 0 pairing.

### N16d against dominant shares

For

\[
2r_{\max}-1>\eta,
\]

N16c excludes every passing phase configuration. N16d cannot apply to such a packet at that threshold.

### N22b against unequal passing readings

If two passing occupied modes have distinct readings, N22c shows that conservation and occurrence of every roll cannot both hold at that input.

The N22d example makes this exact:

\[
q_1=0,\qquad q_2=2,\qquad
\operatorname{wtotal}(q,b)=1.
\]

Neither unit roll preserves the input total.

This conflict exists within the specified roll construction. It establishes no further result about an unspecified physical outcome form.

### N1b and N22b

One drawn label per collapse and occurrence of every roll are not directly contradictory in the supplied mathematics. There is no specified identification of labels with rolls and no precise common quantification of their occurrence relations.

A contradiction cannot be inferred merely from the ordinary word “occurs” appearing in both.

## C3. Statements that remain mutually consistent

The following pairs do not conflict:

- N1f localization at step zero and N3a's history-valued event type.
- N2f existence of a least step and N2g existence of longer passing steps.
- N8b's lifted closed-path restriction and N19d's single-factor maps.
- N11b's internal coordinate obstruction and the existence of finite point sets.
- N12a's spatial centre and the absence of an internal centre.
- N17a's parameterized domain and N17c's unspecified actual domain.
- N19b's difference between map classes and N19c's equality of candidate reachability.
- N20a's separate block inputs and the dependence possible through one common label.
- N22d's general counterexample and N22e's single-occupied-mode result.
- N24a's survival expression and N24c's unspecified survival of an actual parent.

## C4. Label integrity

The following status findings survive the audit:

- No numbered item qualifies as an independently verified observation from the supplied message.
- The corrected mathematical proofs N1f, N2g, N8b, N11b and N19c are complete within their respective mathematical settings.
- The corrections in N2a, N19b and N19d cover the previously identified zero, existence and identity cases.
- The independence and fixed-input corrections in N20b are mathematically sufficient for the general proof.
- N6c contains a valid theorem followed by an overextended application.
- N5a and N15a require conditions missing from their printed general statements.
- No OS item has been treated as a missing mathematical derivation.

---

# Verdict register

| Verdict | Items | Count |
|---|---|---:|
| TRUE | N1c, N1d, N1f, N2a, N2b, N2e, N2f, N2g, N3c, N6b, N7a, N8b, N11b, N12b, N13a, N14a, N16b, N16c, N18a, N19b, N19c, N19d, N20b, N21b, N22c, N22d, N22e, N23b, N24b, N25b | 30 |
| FALSE | N5a, N6c, N15a | 3 |
| TRUE BUT THE PROOF HAS A GAP | None | 0 |
| Other labels checked | Definitions, premises and status items | 56 |

**89 items checked — 30 TRUE, 3 FALSE, 0 TRUE BUT THE PROOF HAS A GAP.**

**Source-term marks used — 0.**