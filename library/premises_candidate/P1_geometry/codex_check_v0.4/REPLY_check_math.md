# Mathematical audit of The Geometry, version 0.4

I checked the document supplied in the message, including the changes marked v0.2, v0.3 and v0.4, and all six new primed items.

**My result is 40 TRUE, 1 FALSE, and 1 TRUE BUT THE PROOF HAS A GAP among the 42 MATHEMATICS items.**

The two findings that affect those totals are these.

- **N13a′** contains a false implication concerning the normalization of a one-dimensional Hermitian generator. Both signs satisfy the stated normalization. The two calculated eigenvalues are correct for the respective generators.
- **N13b(iv)** establishes the formula for the infimum of lengths. Its additional assertion that a least-length curve exists is true in this setting, with a missing existence step.

The correction to **N21c(ii)** supplies the step missing from the previous version. The correction is valid.

## Scope and conventions of this check

I used only the supplied message. I read no files. The separate proof-process documents, preceding checks, register, ledger, messages, site pages and two other mathematical documents are unavailable. References to them can be checked against the excerpts reproduced here only.

The document supplied is version **0.4**, despite the introductory task note describing version 0.3.

I use the following four entries in each block.

- **W** — well formed.
- **T** — mathematical truth and proof. A dash means the item has a different label.
- **S** — agreement with the associated sentence.
- **U** — words or claims in the sentence left without mathematics in that item. Where another item supplies them, I identify it.

For NOT STATED ON FILE entries, I restrict the check to their formulation and the contents of this document.

I count the 75 named N-items. The eleven entries of section 11 receive a separate check below and do not duplicate the N-item count.

## Preliminary audit

### Labels and premises

| Premise or construction | Label | Reference | What depends on it |
|---|---|---|---|
| Events form \(\mathbb R\times\mathbb R^3\) | MODEL PREMISE | N1a | Event coordinates |
| The four event coordinates form one smooth chart | NOT STATED ON FILE, explicitly conditional | N3b | Event dimension, product dimension, event topology |
| Internal group and generators | DEFINITION | §0, N9a | All quotient calculations |
| Internal space over each event is \(G/H\), with product \(E\times G/H\) | MODEL PREMISE | N2b, N3a, N7 | The chosen Geometry |
| No additional coordinates for the four remaining roles | MODEL PREMISE | N18a, N27a | Allocation of the 16 directions |
| Particular internal metric | NOT FIXED | N15c | Lengths and distances |
| Three reference lengths | NOT FIXED | N15d | Numerical lengths |
| Kind and values of the wave | NOT FIXED | N17d | Which return conditions apply |
| Particular copy bases and mixing matrix | NOT FIXED | N27d | Numerical mixing |
| Continuous paths in the product | DEFINITION | N24a | Path lifting and closure |
| Particular finite set and step table | NOT STATED ON FILE | N24d | Connection to the finite-step calculation |

The mathematical theorems invoked in the document are legitimate mathematical tools for this check. Their physical interpretation supplies no additional premise.

The distinction between an author's decision, a definition, a model premise and a mathematical consequence is important here. In particular, selecting 16 dimensions does not mathematically determine \(H\), a product structure, a metric, a wave or a copy basis.

### Checks of the document's introductory numbers

| Printed calculation | Independent calculation | Result |
|---|---|---|
| v0.1, 31 mathematical items | \(21+8+2=31\) | Agrees |
| v0.1, 57 comparison items | \(31+7+3+16=57\) | Agrees |
| v0.1, 125 findings | \(114+11=125\) | Agrees |
| v0.2, 35 mathematical items | \(30+4+1=35\) | Agrees |
| v0.2, 113 findings | \(105+8=113\) | Agrees |
| v0.3, 36 mathematical items | \(35+0+1=36\) | Agrees |
| v0.3, 205 findings | \(197+8=205\) | Agrees |
| v0.4 additions | \(69+6=75\) | Agrees |
| v0.4 mathematical items | \(36+6=42\) | Agrees |

These verify the arithmetic of the reported counts. The preceding documents are absent, so their underlying findings cannot be independently examined here.

My independent classification of the supplied items is:

| Label | Count |
|---|---:|
| DEFINITION, including DEFINITIONS | 17 |
| MATHEMATICS | 42 |
| MODEL PREMISE | 6 |
| NOT FIXED | 4 |
| NOT STATED ON FILE | 6 |
| OBSERVED | 0 |
| **Total** | **75** |

### Section 0

The elementary complex-number calculation is exact:

\[
\zeta=e^{2\pi i/3}
=-\frac12+\frac{\sqrt3}{2}i,
\qquad
\zeta^{-1}=\zeta^2=-\frac12-\frac{\sqrt3}{2}i.
\]

\[
\zeta^3=1,\qquad
\zeta^2+\zeta+1=0.
\]

For every \(k\in\mathbb Z\),

\[
\zeta^k=1
\iff \frac{k}{3}\in\mathbb Z
\iff 3\mid k.
\]

All agree with the document.

There are four preliminary notation findings.

1. Section 0 uses \(G/H\) before N9b proves that its generators belong to \(G\). This forward reference is harmless once N9b is checked.
2. The definition of a path in \(E\) is conditional on the chart premise. The document identifies that condition.
3. The symbol \(s\) denotes both the fourth event coordinate and arclength in N13a′. Its meaning is locally distinguishable.
4. \(\mathfrak g\) is written in one factor order in section 0 and another in N26a. The intended identification is the canonical permutation of summands.

---

# 1. A1 and A2

## N1a — MODEL PREMISE

**W:** YES. The Cartesian product and its four real coordinates are defined.

**T:** — The quoted register, site and Lean excerpts support the displayed set. Their original surroundings are unavailable.

**S:** M SAYS MORE. S1 names space and time and supplies the count \(3,1\). N1a specifies all real coordinate values and their Cartesian product.

**U:** No further mathematical structure ordinarily associated with the symbol \(M^{3,1}\) is supplied by S1 itself.

## N1b — DEFINITION

**W:** YES, subject to the explicit reference to N4b for the substitution of \(s\) for \(t\).

**T:** — The v0.4 revision successfully separates the coordinate names from the proof that the substitution is invertible.

**S:** AGREES with the count and allocation in S1. The alternative coordinate \(s\) comes from S4.

**U:** None concerning the count and allocation. No clock, metric or coordinate orientation follows.

## N1c — NOT STATED ON FILE

**W:** YES. Topology, smooth structure, orientation and a metric extending beyond the stated static class are distinct questions.

**T:** — No other item selects these as unconditional premises. N3b supplies a conditional topology and smooth structure. Section 11.2 reports a restricted metric.

**S:** M SAYS MORE. The item identifies omissions that S1 does not discuss.

**U:** The additional structures listed in the item remain unspecified as premises.

### DIFFERENCE under S1

Correct concerning the count and the separation of the quoted free equation from A1.

It misses two distinctions.

- A set identified with \(\mathbb R^4\) already has a specified correspondence of elements with quadruples. Transporting the usual topology through that correspondence is an additional structural choice when the set is being treated purely as a set.
- The time coordinate's sign in a separate quadratic expression does not determine the orientation of the chart.

The claim about what the original files state cannot be checked beyond the excerpts.

## N2a — DEFINITION

**W:** YES as formal notation for seven separately named spaces. The plus sign has an explicit special meaning. The individual spaces \(K_Q,\ldots,K_E\) have no specified elements, dimensions or structures.

**T:** — This is a reported definition. The supersession claim requires the external decision record.

**S:** M SAYS LESS. It records one named space per attribute and supplies no encoding map.

**U:** “Each attribute is encoded” lacks a mathematical operation, relation or map.

## N2b — MODEL PREMISE

**W:** YES, using section 0 and N9.

**T:** — This is a choice of product and quotient.

**S:** M SAYS SOMETHING ELSE. Seven separately named spaces have been replaced by a single specified quotient over each event.

**U:** Seven individual encoding maps, the independent spaces for the remaining four roles, and the meaning of encoding.

### DIFFERENCE under S2

The five numbered distinctions are substantially correct.

Independent checks give

\[
\dim G/H=12,\qquad
\dim_{\mathbb C}W=3,\qquad
\dim_{\mathbb C}(\overline W\otimes V)=3\cdot6=18.
\]

The following qualifications are missing.

1. The three-dimensional copy space is conditional on the specified representation and return condition. The quotient alone does not single out that representation.
2. The factor names do not furnish numerical measurements of the three attributes.
3. The assertion about the numbers describing wave dependence requires additional representation data. N18b handles a specified family, without establishing a general classification of all such numbers.
4. The absence of three independent factor quotients is compatible with a representative-independent splitting of the tangent space. N26b proves that splitting.
5. The choices of metrics in N13 and N15 are permitted constructions. Membership in the family does not determine which one the Geometry uses.

---

# 2. The author's decision

## N3a — MODEL PREMISE

**W:** YES.

**T:** — The product is explicitly taken as a premise.

**S:** M SAYS MORE. The answer “1.” selects the quoted option. The option provides dimensional counts and names. N3a specifies the underlying set, quotient and product.

**U:** The allocation of attributes and the absence of separate coordinates for four roles require N18a and N27a. The author's answer alone supplies no construction of the quotient.

## N3b — MATHEMATICS

**W:** YES, subject to the explicitly named chart premise.

**T:** TRUE.

The dimension calculation is

\[
\dim E=4,\qquad
\dim G/H=12,\qquad
4+12=16.
\]

For every integer \(d\ge1\),

\[
|\mathbb R^4|=|\mathbb R^d|.
\]

Transporting both topology and smooth structure by a bijection \(b\) gives dimension \(d\), hence product dimension \(d+12\).

For \(d\ne4\), invariance of dimension excludes the original four-coordinate chart.

For \(d=4\), the two-point exchange argument is valid. Put \(D=|p-q|>0\) and choose \(0<r<D/2\). For \(x\in U\),

\[
|x-q|\ge D-|x-p|>D-r>r.
\]

Consequently \(q\) is isolated in \(\sigma(U)\), so \(\sigma(U)\) is not open. The original coordinate map is discontinuous for the transported topology.

The v0.3 repair covers the previously missing case.

**S:** M SAYS MORE. It proves the conditional dimension and demonstrates the extent of the structural choice.

**U:** The option itself does not supply the chart premise.

### DIFFERENCE under S3

Correct about the additional quotient and product choices and the unspecified metric and wave.

It misses the distinction between two separate assertions:

- A specified smooth chart supplies the dimension.
- The numerical dimension alone does not supply a smooth chart.

The Mathlib claim and the assertion about agreement across site pages cannot be independently checked.

---

# 3. Events and number of arguments

## N4a — DEFINITION

**W:** YES as a definition of \(s=ct\) and the displayed quadruple.

**T:** — The metre assignment is explicitly attributed to S4.

**S:** AGREES concerning the displayed event notation. M SAYS LESS concerning the unit justification.

**U:** The unit of \(t\), the unit of \(c\), and the reason their product has the stated unit are not established mathematically here.

## N4b — MATHEMATICS

**W:** YES.

**T:** TRUE.

For the fixed coordinate order \((x,y,z,t)\), the matrix is

\[
D=\operatorname{diag}(1,1,1,c),
\qquad \det D=c.
\]

For \(c\ne0\),

\[
D^{-1}=\operatorname{diag}(1,1,1,1/c).
\]

Both compositions are the identity. For \(c=0\), the kernel is the time axis and the image is exactly the hyperplane \(s=0\).

For the full permutation and scaling,

\[
A=
\begin{pmatrix}
0&1&0&0\\
0&0&1&0\\
0&0&0&1\\
c&0&0&0
\end{pmatrix},
\qquad
\det A=(-1)^3c=-c.
\]

Printed \(c,-c\). Independently obtained \(c,-c\).

**S:** M SAYS MORE. It covers all nonzero real scalings, smooth invertibility and the zero case.

**U:** The physical identity and units of the scaling constant are outside this calculation.

## N4c — DEFINITION

**W:** YES as an identification of two symbols. The value and origin of \(C\) depend on the unavailable register.

**T:** — No numerical value is claimed or required.

**S:** AGREES with the named speed in S4, conditional on the quoted identification.

**U:** Which clock supplies the reading and the numerical anchor of \(C\).

### DIFFERENCE under S4

Correct. The opposite orientations follow for \(c>0\) when each ordering is separately declared positive.

The missing qualification is that the two coordinate orders do not by themselves select an orientation of the underlying event manifold.

## N5a — MATHEMATICS

**W:** YES.

**T:** TRUE.

\[
1+(2^2-1)+(3^2-1)=1+3+8=12.
\]

The quotient preserves this dimension by N9f.

**S:** AGREES with S5's internal dimension count.

**U:** The event count, units and number of wave arguments depend on other items.

## N5b — MATHEMATICS

**W:** YES under the ordinary fixed-dimensional manifold convention used in this document.

**T:** TRUE.

For dimensions \(a,b\), a product of chart domains has coordinates in an open subset of \(\mathbb R^{a+b}\). Product transition maps have the required smoothness.

The example

\[
(x,y)\longmapsto(x+y,y)
\]

has inverse \((u,v)\mapsto(u-v,v)\). Its first component depends on both inputs, so it is not a product of two one-variable charts.

The two numerical calculations are

\[
4+12=16,\qquad 0+1+12=13.
\]

Both agree.

**S:** AGREES concerning the two counts, conditional on the chart premise.

**U:** The distinction between locally available coordinates and one global coordinate system requires N5c. The correspondence with an actual wave requires N16a.

## N5c — MATHEMATICS

**W:** YES.

**T:** TRUE.

The compactness and connectedness argument correctly excludes a homeomorphism onto an open subset of \(\mathbb R^{12}\).

The stronger assertion also follows. A continuous injection would be open by invariance of domain applied in every chart. Its nonempty compact image would then be both open and closed in \(\mathbb R^{12}\), giving a contradiction.

The cardinality statement can be checked in both directions. A nonempty chart supplies continuum many points, and the finite collection of real and complex matrix entries supplies an upper bound of continuum. Therefore

\[
|G/H|=|\mathbb R^{12}|.
\]

The representative count is \(9\).

**S:** M SAYS MORE. It establishes the obstruction to a global continuous naming by twelve real numbers.

**U:** The existence and type of the wave are separate matters.

### DIFFERENCE under S5

Correct about local coordinates, discontinuous global labels and the two meanings of 13.

The other reported count is arithmetically correct:

\[
4+9=13.
\]

The difference misses one point. A function on \(E\times G/H\) can be written with two arguments, one from each space. Sixteen is the dimension of its domain under the chart premise. It need not be the number of separate arguments in every presentation.

## N6a — MATHEMATICS

**W:** YES. The adjoint dagger and matrix exponential have their usual mathematical meanings.

**T:** TRUE.

For every integer \(n\ge1\), the anti-Hermitian condition leaves

\[
n+2\frac{n(n-1)}2=n^2
\]

real entries. The trace condition removes one real degree of freedom. Its independence follows, for example, from the existence of \(\operatorname{diag}(i,0,\ldots,0)\).

\[
\dim SU(n)=n^2-1.
\]

| Quantity | Document | Recomputed |
|---|---:|---:|
| \(\dim SU(1)\), implicit general case | \(1^2-1\) | 0 |
| \(\dim SU(2)\) | 3 | 3 |
| \(\dim SU(3)\) | 8 | 8 |
| Diagonal directions in \(su(3)\) | 2 | \(3-1=2\) |
| Off-diagonal directions | 6 | \(3(3-1)=6\) |
| \(\dim U(1)\) | 1 | 1 |

The second calculation for \(SU(2)\) is valid. For

\[
A=
\begin{pmatrix}
a&-\overline b\\
b&\overline a
\end{pmatrix}
\]

one obtains

\[
A^\dagger A=(|a|^2+|b|^2)I_2,\qquad
\det A=|a|^2+|b|^2.
\]

The converse column argument gives \(\lambda=1\).

The final smoothness statement is valid with linearity over **the real numbers**. Complex conjugation prevents the displayed map from being complex-linear.

**S:** AGREES with the real-direction column. M SAYS LESS than the complete table.

**U:** The complex-amplitude column, the selection of harmonics, the fixed right index and the triplet interpretation.

### DIFFERENCE under S6

Correct that the amplitude column is separate.

The displayed amplitude counts are consistent with the dimensions of \(\mathbb C\), \(\mathbb C^2\) and \(\mathbb C^3\). Their application to the selected waves requires the corresponding representations and return conditions. N17e and N18b supply particular calculations.

---

# 4. The internal space

## N7 — MODEL PREMISE

**W:** YES.

**T:** — The product is specified directly.

**S:** M SAYS LESS concerning the matter profile and M SAYS MORE concerning the unconditional product choice. Overall, M SAYS SOMETHING ELSE by separating these two claims.

**U:** The existence, values, regularity and dependence of the matter profile.

### DIFFERENCE under S7

Correct concerning notation, the profile and the absence of a selected event-independent metric.

It should also distinguish having an isomorphic internal space over every event from having a specified global identification of all those spaces. The product premise supplies the latter.

## S8 — cross-reference

S8 has no separate N-item. The proposed references are appropriate.

\[
h_1=(\Delta,\zeta I_3,1),
\qquad
h_2=(I_2,\zeta I_3,\zeta).
\]

The first moves spin and colour, the second colour and the electric factor. These are established in N11c.

\[
3+8+1=12.
\]

The DIFFERENCE is correct. The reason for the unchanged dimension also requires the smooth quotient construction. Finiteness and the free action hold here.

## N9a — DEFINITION

**W:** YES, with the membership check deferred to N9b.

**T:** — The v0.4 split correctly places the equivalence-relation proof in N9a′.

**S:** AGREES with the quotient identification in S9.

**U:** Commutation, order, representative count and dimension require subsequent items.

## N9a′ — MATHEMATICS

**W:** YES.

**T:** TRUE.

Every subgroup admits the argument given:

\[
g=ge,\quad
g'=gh\Longrightarrow g=g'h^{-1},\quad
g''=g'h'\Longrightarrow g''=g(hh').
\]

The proof covers every case, including the identity subgroup.

**S:** M SAYS MORE. S9 specifies an identification and the item verifies that it defines classes.

**U:** The specific structure and size of \(H\) remain for N9b–N9d.

## N9b — MATHEMATICS

**W:** YES.

**T:** TRUE.

\[
|\zeta|^2=\frac14+\frac34=1,
\]

\[
\det\Delta=\zeta\zeta^{-1}=1,
\qquad
\det(\zeta I_3)=\zeta^3=1.
\]

All factors have the required membership.

**S:** M SAYS MORE by verifying the displayed generators.

**U:** Their orders, commutation and the resulting quotient.

## N9c — MATHEMATICS

**W:** YES.

**T:** TRUE.

For all \(a,b\in\mathbb Z\),

\[
h_1^ah_2^b=
\left(
\begin{pmatrix}\zeta^a&0\\0&\zeta^{-a}\end{pmatrix},
\zeta^{a+b}I_3,\zeta^b
\right).
\]

The spin factors commute because one is the identity. The colour factors are scalar matrices. The electric factors commute.

For the two cubes,

\[
h_1^3=(I_2,I_3,1)=h_2^3.
\]

Neither generator is the identity. Their orders are exactly \(3\).

**S:** AGREES with S9 and supplies the general power formula.

**U:** The number of distinct products requires N9d.

## N9d — MATHEMATICS

**W:** YES.

**T:** TRUE.

The opening statement about a commutative group applies to the subgroup generated by the two commuting generators. The ambient \(G\) is noncommutative. N9c supplies precisely the commutation needed to reorder every word.

Here is the complete independent enumeration. The entries in the three middle columns are exponents modulo \(3\), describing \(\Delta^a,\zeta^{a+b}I_3,\zeta^b\).

| \(a,b\) | Spin | Colour | Electric | Required factors |
|---|---:|---:|---:|---|
| 0,0 | 0 | 0 | 0 | None |
| 1,0 | 1 | 1 | 0 | Spin, colour |
| 2,0 | 2 | 2 | 0 | Spin, colour |
| 0,1 | 0 | 1 | 1 | Colour, electric |
| 0,2 | 0 | 2 | 2 | Colour, electric |
| 1,1 | 1 | 2 | 1 | All three |
| 1,2 | 1 | 0 | 2 | Spin, electric |
| 2,1 | 2 | 0 | 1 | Spin, electric |
| 2,2 | 2 | 1 | 2 | All three |

The first and last exponent columns recover the ordered pair uniquely.

\[
|H|=3^2=9,\qquad H\cong(\mathbb Z/3)^2.
\]

The multiplication table in its complete general form is

\[
(a,b)(a',b')=(a+a',b+b')\pmod3.
\]

This checks all \(9^2=81\) products by one formula.

**S:** AGREES and gives the stronger explicit group isomorphism.

**U:** None concerning the order and distinctness.

## N9e — MATHEMATICS

**W:** YES.

**T:** TRUE.

Cancellation gives

\[
gh=gh'\iff h=h'.
\]

Thus each orbit has exactly nine elements. For each \(h\), N11c supplies a path from \(e\) to \(h\). Left translation supplies a path from \(g\) to \(gh\).

**S:** AGREES and establishes the endpoint interpretation.

**U:** The covering property requires N9f.

## N9f — MATHEMATICS

**W:** YES.

**T:** TRUE.

The separation argument uses that \(G\) is Hausdorff and the finite set \(H\setminus\{e\}\) is closed. Continuity of \((a,b)\mapsto a^{-1}b\) supplies the required neighbourhood.

The overlap calculations reproduce exactly:

\[
guh=gu'h'
\Longrightarrow
u'^{-1}u=h'h^{-1}\in U^{-1}U\cap H
\Longrightarrow h=h'.
\]

The covering has nine sheets. The neighbourhood \(U\) can be shrunk to a chart domain without losing the separation property.

The quoted finite-group quotient theorem supplies the remaining smooth-manifold conditions.

\[
\dim G/H=3+8+1=12.
\]

**S:** AGREES with the dimension and M SAYS MORE concerning smoothness and covering charts.

**U:** None concerning the stated quotient dimension.

## N9g — MATHEMATICS

**W:** YES.

**T:** TRUE.

Compactness follows from closedness and boundedness in finite-dimensional real coordinate spaces.

For the connectedness calculation, if

\[
\sum_{j=1}^n\theta_j=2\pi m,
\]

replace \(\theta_1\) by \(\theta_1-2\pi m\). The endpoint is unchanged and the sum becomes zero.

The determinant along the resulting path is

\[
\exp\left(it\sum_j\theta_j\right)=1
\]

for every \(t\). The argument also covers \(n=1\).

The proof establishes path-connectedness.

**S:** M SAYS MORE than S9. It also supplies the compactness and connectedness in S10.

**U:** None for these topological statements.

## N9h — MATHEMATICS

**W:** YES. The group action used in part (b) is subsequently justified in N9i.

**T:** TRUE, including all three parts.

The proposed product decomposition of \(H\) forces \((\Delta,I_3,1)\in H\). The table shows that the only element with spin exponent \(1\) and electric exponent \(0\) has colour exponent \(1\). This excludes the product.

**Part (a).** Correct for every choice of subgroups. The fibre at the identity already distinguishes the two identifications.

**Part (b).** The stabilizer of \(\pi(e)\) is \(H\). Equivariance and injectivity force equality with the stabilizer of the image. That stabilizer is a product of three conjugate subgroups, contradicting the first result.

The v0.4 strengthening from a bijection to an injection is valid. In fact an equivariant map into the displayed transitive product automatically has image equal to the whole product.

**Part (c).** The calculation is exact:

\[
\operatorname{diag}(\Delta,1)
\operatorname{diag}(1,\Delta^{-1})
=\operatorname{diag}(\zeta,\zeta^{-2},\zeta)
=\zeta I_3.
\]

The order of the factors in the argument for \(\Lambda(S\Delta)\) is important:

\[
\begin{aligned}
\Lambda(S\Delta)
&=\operatorname{diag}(S,1)
\operatorname{diag}(\Delta,1)
\operatorname{diag}(1,\Delta^{-1})
\operatorname{diag}(1,S^{-1})\\
&=\zeta\Lambda(S).
\end{aligned}
\]

Likewise,

\[
\Theta(\zeta u)=\zeta^{-1}\Theta(u).
\]

Both \(\Lambda\) and \(\Theta\) have determinant \(1\).

For a general return \((a,b)\),

\[
\Lambda(S\Delta^a)=\zeta^a\Lambda(S),\qquad
\Theta(\zeta^bu)=\zeta^{-b}\Theta(u).
\]

The central factors in the middle coordinate multiply to

\[
\zeta^{a+b}\zeta^{-a}\zeta^{-b}=1.
\]

The inverse changes its representative by exactly \(h_1^ah_2^b\). Both composites and local smoothness follow as printed.

**S:** M SAYS MORE. S9 defines the quotient. N9h establishes three distinct structural results.

**U:** None concerning those three mathematical distinctions. No physical interpretation of the mixing of coordinates follows automatically.

## N9i — MATHEMATICS

**W:** YES.

**T:** TRUE.

Left translation respects equivalence classes,

\[
k(gh)=(kg)h.
\]

The action is transitive. With

\[
J=
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
J^{-1}=
\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

direct multiplication gives

\[
J\Delta J^{-1}=\Delta^{-1}.
\]

The conjugated element has exponent triple \((2,1,0)\). The unique row of the enumeration with first and last exponents \(2,0\) is \((2,2,0)\). Therefore it lies outside \(H\).

**S:** M SAYS MORE. It proves the group action, transitivity and failure of normality.

**U:** None for these conclusions.

### DIFFERENCE under S9

Correct. The recoverable information consists of the two residues and their sum. For example, replacing \(a\) by \(a+3r\) and \(b\) by \(b+3s\) changes no representative for arbitrary integers \(r,s\).

Additional differences omitted there are:

- the explicit group isomorphism in N9d,
- the distinction between freely acting translations and a normal subgroup,
- the stronger impossibility of an equivariant injection in N9h(b),
- the nine-sheet covering structure, beyond merely counting representatives.

## S10 — cross-reference

The references establish every mathematical clause of S10.

The DIFFERENCE correctly identifies path-connectedness, transitivity and nonnormality as additional results.

The quotient covering and N9h's factorization distinctions are further results beyond S10.

---

# 5. Closed paths

## N11a — DEFINITIONS

**W:** YES, with the return definition justified by N11b.

**T:** — Motion means nonconstancy of the corresponding factor of a lift.

**S:** M SAYS MORE by specifying a mathematical meaning of movement and return.

**U:** The sentence's conclusions about particular trips, repetitions and time require subsequent work.

## N11b — MATHEMATICS

**W:** YES.

**T:** TRUE.

The covering gives unique lifting from a prescribed start. Endpoint cancellation gives the unique return.

For another starting representative \(gh'\),

\[
\widetilde c'(1)=ghh'=gh'h.
\]

The last equality uses commutativity of \(H\). For a noncommutative subgroup, the corresponding return would generally be \(h'^{-1}hh'\).

The converse construction and preservation of constancy under right multiplication by a fixed invertible factor are valid.

**S:** M SAYS MORE. S11 does not supply the lifting or representative-independence results.

**U:** The period in time and the particular return tests require other items.

## N11c — MATHEMATICS

**W:** YES.

**T:** TRUE.

Write \(r_S,r_C,r_U\) for the three residues. The determinants of the first two components of the proposed path are

\[
e^{2\pi ir_St/3}e^{-2\pi ir_St/3}=1
\]

and

\[
e^{2\pi ir_Ct/3}
e^{2\pi ir_Ct/3}
e^{-4\pi ir_Ct/3}=1.
\]

The electric factor has modulus \(1\). Its one-dimensional determinant is its own value.

At the endpoint,

\[
e^{-4\pi ir_C/3}
=e^{2\pi ir_C/3}e^{-2\pi ir_C}
=\zeta^{r_C}.
\]

Each nonzero residue produces a nonconstant component. Each zero residue gives a constant component.

The four printed special cases independently give:

| Return | Document | Recomputed residues |
|---|---|---|
| \(h_1\) | Spin, colour | \((1,1,0)\) |
| \(h_2\) | Colour, electric | \((0,1,1)\) |
| \(h_1h_2^{-1}\) | Spin, electric | \((1,0,2)\) |
| \(h_1h_2\) | All three | \((1,2,1)\) |

**S:** M SAYS MORE. It establishes the required factors for every return, including necessity and simultaneous attainability.

**U:** Repetition, common time periods and the unspecified test of the generators.

## N11d — MATHEMATICS

**W:** YES.

**T:** TRUE.

The nine-row enumeration in N9d gives

\[
2+2+2+2=8
\]

nonidentity elements, six requiring two factors and two requiring three.

The v0.3 correction about multiplying by a loop is valid. A nonconstant loop based at the identity makes a previously constant component nonconstant, with unchanged endpoints.

If the original component is \(cL(t)\), then

\[
cL(t)L(t)^{-1}=c.
\]

The example using a loop based at \(J\) gives

\[
J^{-1}\Delta J=\Delta^{-1},
\]

and the resulting endpoint difference is outside \(H\), as established independently in N9i.

For the final example,

\[
e^{2\pi i\cdot0}=e^{2\pi i\cdot1}=1,
\]

and the electric component is nonconstant.

**S:** M SAYS MORE. It supplies the complete classification and distinguishes required motion from additional motion.

**U:** No common time period is calculated.

## N11e — MATHEMATICS

**W:** YES for whole numbers of repetitions \(m\ge0\), with zero repetitions understood as the constant path. Negative powers of an element are defined, while negative repetitions would require an explicit reversal convention.

**T:** TRUE.

Joining the lifts gives the product \(k_1k_2\). Induction gives \(k^m\).

For \(k=h_1^ah_2^b\),

\[
k^m=e\iff 3\mid ma\ \text{and}\ 3\mid mb.
\]

For \((a,b)\ne(0,0)\pmod3\), this is equivalent to \(3\mid m\).

The generator test holds in every complex vector space, including the zero vector space. Every element of \(H\) is represented by a word with nonnegative powers of the two generators. The printed induction is valid.

**S:** M SAYS MORE for the specified multiplicative test. M SAYS LESS if S11 is read as asserting that every conceivable test can be settled on generators.

**U:** An unrestricted meaning of “Checking the generators suffices” and any actual period in time.

### DIFFERENCE under S11

The five points are substantially correct.

Two qualifications are missing.

1. Preservation under products is a sufficient general mechanism for a generator test. Without a precise definition of the class of tests, the unrestricted assertion that this mechanism is necessary is too broad.
2. Repetition giving return \(e\) establishes closure of the lift at the endpoint. It establishes neither a least temporal period nor equality of intermediate points with those of another trip.

## N12 — MATHEMATICS

**W:** YES for every finite number \(m\ge0\) of legs.

**T:** TRUE.

The ordered product telescopes:

\[
\prod_{k=1}^m(g_{k-1}^{-1}g_k)
=g_0^{-1}g_m=g^{-1}gh=h.
\]

For \(m=0\), it is \(e\), and the endpoint condition gives \(h=e\).

The order warning can be demonstrated within the setting. Take the noncommuting matrices \(A=i\sigma_1\), \(B=i\sigma_2\) from N22, embedded in the spin factor, and displacements

\[
A,\quad B,\quad (AB)^{-1}.
\]

Their ordered product is \(e\). Interchanging the first two gives

\[
BA(AB)^{-1}=-I_2
\]

in the spin factor, which is a different endpoint displacement.

**S:** AGREES with S12 after fixing right displacements and writing \(h=h_1^rh_2^p\).

**U:** None for that interpretation.

### DIFFERENCE under S12

The printed “None” is substantially correct. The choice of right displacement and the explicit zero-leg case are additional specifications.

---

# 6. The metric on \(G/H\)

## N13a — DEFINITION

**W:** YES. The lengths are positive real parameters. The bases are defined by trace normalization and their completeness is demonstrated in N13a′.

**T:** — The electric generator convention is explicitly supplied.

**S:** AGREES with S13. M SAYS SOMETHING ELSE under a literal application of S14's trace normalization to every factor.

**U:** S14's uniform normalization is not implemented for the electric factor.

## N13a′ — MATHEMATICS

**W:** The harmonic \(e^{in\theta}\) on \(U(1)\) requires \(n\in\mathbb Z\). That domain is used later in the document and should be explicit here. Arclength \(s=R_E\theta\) is local or lifted arclength.

**T:** **FALSE**, because of the printed implication

\[
2\operatorname{tr}(T^2)=1
\quad\Longrightarrow\quad T=\frac1{\sqrt2}
\]

in the one-dimensional Hermitian case.

For every real scalar \(T\),

\[
2T^2=1
\iff
T\in\left\{-\frac1{\sqrt2},\frac1{\sqrt2}\right\}.
\]

**Counterexample class.** Every negatively oriented normalized generator of the one-dimensional Hermitian space satisfies the normalization and violates the asserted positive value.

**Smallest concrete instance.**

\[
T=\begin{pmatrix}-1/\sqrt2\end{pmatrix}.
\]

Then \(T^\dagger=T\) and \(2\operatorname{tr}(T^2)=1\), while \(T\ne1/\sqrt2\).

The rest of the item is correct.

For part (i), multiplication by \(i\) identifies the real spaces of Hermitian traceless matrices with the corresponding anti-Hermitian spaces. Their dimensions are \(3\) and \(8\). The normalized sets are bases.

For part (ii),

\[
-\frac{d^2}{ds^2}e^{in\theta}
=\frac{n^2}{R_E^2}e^{in\theta}
\]

when \(s=R_E\theta\).

For either sign of the trace-normalized generator,

\[
ds^2=2R_E^2d\theta^2,
\]

so

\[
-\frac{d^2}{ds^2}e^{in\theta}
=\frac{n^2}{2R_E^2}e^{in\theta}.
\]

| Quantity | Document | Recomputed |
|---|---|---|
| Spin basis size | 3 | 3 |
| Colour basis size | 8 | 8 |
| Trace-normalized electric generator | \(1/\sqrt2\) | \(\pm1/\sqrt2\) |
| First eigenvalue | \(n^2/R_E^2\) | \(n^2/R_E^2\) |
| Second eigenvalue | \(n^2/(2R_E^2)\) | \(n^2/(2R_E^2)\) |

The eigenvalue discrepancy by a factor of \(2\) is real and survives either orientation.

**S:** M SAYS MORE. It derives consequences of two normalizations that S13 and S14 do not calculate.

**U:** The sign selection has no premise in the trace equation. The quoted article's choice of eigenvalue cannot be independently checked against its original page.

## N13b — MATHEMATICS

**W:** YES for smooth or piecewise smooth curves in the length calculation. The extension to rectifiable continuous curves is also valid.

**T:** **TRUE BUT THE PROOF HAS A GAP.**

Parts (i)–(iii) are correct.

\[
\operatorname{tr}(Y_S^2)
=-\frac12\sum_j s_j^2,
\qquad
\operatorname{tr}(Y_C^2)
=-\frac12\sum_a c_a^2.
\]

The two coefficients \(-2R_S^2,-2R_C^2\) are correct.

For \(g(t)=g\exp(tY)\),

\[
g(t)^{-1}g'(t)=Y.
\]

The speed is \(\sqrt{B(Y,Y)}\) and the length over a signed parameter interval is \(R|\theta|\) for a normalized direction.

Right multiplication gives

\[
(gk)^{-1}(vk)=k^{-1}(g^{-1}v)k.
\]

Trace invariance under conjugation proves preservation of lengths.

For part (iv), path lifting and projection establish

\[
d_{G/H}(\pi(a),\pi(b))
=
\min_{h\in H}d_G(a,bh).
\]

The minimum over nine real numbers exists. Each individual distance is defined as the infimum of curve lengths.

**Missing step.** The printed proof also calls the distance the least length of such curves. Existence of a curve attaining an infimum does not follow from identifying the infimum.

The missing step is available in the document's actual setting. N9g proves compactness and path-connectedness of \(G\). A compact connected Riemannian manifold is complete and admits a minimizing geodesic between any two points by the Hopf–Rinow theorem. Choose a minimizing representative among the nine and project its minimizing geodesic. This establishes attainment.

The strict distance reduction also has a direct instance. Take \(a=e,\ b=h_1\). Then

\[
d_G(e,h_1)>0,\qquad
d_{G/H}(\pi(e),\pi(h_1))=0.
\]

**S:** M SAYS MORE. It establishes the invariances, descent and distance formula in addition to the stated reference lengths.

**U:** No numerical radius is fixed by these calculations.

## N15a — MATHEMATICS

**W:** YES. Invariance is explicitly defined through the left action of \(G\).

**T:** TRUE.

For a metric arising from \(B'\), descent requires invariance under right multiplication by \(H\), which in the displayed coordinates is precisely invariance under \(\operatorname{Ad}(H)\). The converse from the stabilizer at \(\pi(e)\) is correct.

For the spin matrix,

\[
\Delta
\begin{pmatrix}ix&w\\-\bar w&-ix\end{pmatrix}
\Delta^{-1}
=
\begin{pmatrix}
ix&\zeta^2w\\
-\overline{\zeta^2w}&-ix
\end{pmatrix}.
\]

Since

\[
\zeta^2=-\frac12-\frac{\sqrt3}{2}i,
\]

the rotation is \(4\pi/3\), equivalently \(-2\pi/3\).

The fixed complement has dimension

\[
1+8+1=10.
\]

For completeness, write

\[
M=\begin{pmatrix}a&b\\b&d\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

The equation \(MJ=JM\) gives \(b=0\) and \(a=d\). Positivity gives \(a>0\).

Also,

\[
\det(R-I)
=2-2\cos(4\pi/3)=3,
\]

so the mixed block with the ten-dimensional complement vanishes.

The parameter count is

\[
\frac{10(10+1)}2=55,\qquad 1+55=56.
\]

Positive definiteness restricts the permitted values to an open subset of the corresponding real parameter space. It does not reduce its dimension.

For the product metric on the transverse plane,

\[
Y_S^2=-|w|^2I_2,\qquad
-2R_S^2\operatorname{tr}(Y_S^2)
=4R_S^2|w|^2.
\]

All printed numbers agree.

**S:** AGREES with S15 for the defined invariance. M SAYS MORE by establishing necessity, sufficiency and membership of the product family.

**U:** The selection of a particular member of the family remains unspecified.

## N15b — MATHEMATICS

**W:** YES. The identification of \(D\) with its real generator coefficients uses the normalized Hermitian basis of N13a. The input constants are quoted from an unavailable page.

**T:** TRUE.

The matrix \(M=\alpha I_{12}+YY^T\) is positive definite for \(\alpha>0\). Its eigenvalues are \(\alpha\) on \(Y^\perp\) and \(\alpha+Y^TY\) on the span of \(Y\), when \(Y\ne0\).

For \(\alpha\le0\), every nonzero vector perpendicular to \(Y\) gives a nonpositive quadratic value. The printed qualification is correct.

The inverse multiplication reduces to

\[
\frac1\alpha-\frac1{\alpha+Y^TY}
-\frac{Y^TY}{\alpha(\alpha+Y^TY)}
=0.
\]

The entries involving both colour and the electric direction are nonzero for some colour coefficient because \(m>0\) and \(D\ne0\).

### Independent exact numerical calculation

| Quantity | Document | Recomputed |
|---|---:|---:|
| \(\alpha\) | \(12/73\) | \(12/73\) |
| \(506^2\) | Implicit | \(256036\) |
| \(p^2\) | \(506^2-1\) | \(256035\) |
| \(140098^2\) | Implicit | \(19627449604\) |
| \(q^2\) | \(140098^2-1\) | \(19627449603\) |
| \(p^2+q^2\) | \(19627705638\) | \(19627705638\) |
| \(p^2q^2\) | \(5025314059104105\) | \(5025314059104105\) |
| \(49(p^2+q^2)\) | \(961757576262\) | \(961757576262\) |

Thus

\[
p=\sqrt{256035},\qquad q=\sqrt{19627449603},
\qquad m=\frac{p+q}{3}.
\]

For \(D=\operatorname{diag}(-m,p-m,q-m)\),

\[
\operatorname{tr}D=p+q-3m=0,
\]

and

\[
\begin{aligned}
\operatorname{tr}(D^2)
&=m^2+(p-m)^2+(q-m)^2\\
&=p^2+q^2-2m(p+q)+3m^2\\
&=p^2+q^2-3m^2.
\end{aligned}
\]

Consequently,

\[
\begin{aligned}
Y^TY
&=2\operatorname{tr}(D^2)+m^2/4\\
&=2(p^2+q^2)-\frac{23}{4}m^2\\
&=\frac{49(p^2+q^2)-46pq}{36}\\
&=\boxed{\frac{961757576262-46\sqrt{5025314059104105}}{36}}.
\end{aligned}
\]

The displayed exact expression agrees.

Let

\[
A=961757576262,\quad B=5025314059104105,
\quad L=26624907266,\quad U=26624907267.
\]

The strict inequalities can be decided entirely by integers:

\[
A-36L=3260914686,
\]

\[
A-36U=3260914650,
\]

\[
46^2B=10633564549064286180.
\]

The two squared comparisons give

\[
\begin{aligned}
3260914686^2
&=10633564589370478596\\
&=46^2B+40306192416,
\end{aligned}
\]

and

\[
\begin{aligned}
3260914650^2
&=10633564354584622500\\
&=46^2B-194479663680.
\end{aligned}
\]

Both quantities being squared are positive. Therefore

\[
\boxed{26624907266<Y^TY<26624907267}.
\]

The weaker printed bounds \(10^{10}<Y^TY<10^{11}\) also follow exactly.

The claim about a preceding floating-point calculation cannot be reproduced without that calculation's implementation and error criterion. The exact symbolic identity and bounds stand independently.

**S:** M SAYS MORE than S15, by exhibiting and checking a particular member with mixed entries.

**U:** The provenance and rationale for \(506,140098,12/73\) require the source page. Their arithmetic is checked here.

## N15c — NOT FIXED

**W:** YES. It distinguishes the metric family from a selection within it.

**T:** — The supplied excerpts identify alternative metrics. No item selects one as the Geometry's unique metric.

**S:** M SAYS MORE by reporting that the selections in S13–S15 do not settle the general choice.

**U:** The reported joint-fit failure has no proof or numerical input in this document.

## N15d — NOT FIXED

**W:** The three radii are defined. The velocity \(v\), the proposed partner, the frequency relation and the numerical anchor are absent from the supplied mathematics.

**T:** — No independent calculation of the two quoted lengths is possible from the supplied inputs.

The exact unit conversions of the printed decimal values are:

| Printed value | Exact conversion of the printed digits |
|---|---|
| \(10\ \mathrm{meV}\) | \(10^{-2}\ \mathrm{eV}\) |
| \(17.1\ \mathrm{\mu m}\) | \(171/10^7\ \mathrm m\) |
| \(1.16\ \mathrm{pm}\) | \(116/10^{14}\ \mathrm m\) |

The conversions preserve the displayed digits. They establish no further precision for the original estimates.

**S:** M SAYS MORE by identifying which numerical selections remain unsettled.

**U:** The derivation of both lengths, the hypothetical input, the chosen velocity, the uncertainties and the claimed indeterminacy of \(v/R_C\).

### DIFFERENCE under S13–S15

Points (1), (2), (3) and (5) correctly distinguish the metric family, a chosen example and the absence of a selected full product metric.

Point (4) correctly identifies the factor of \(2\) in the harmonic calculation. Its assertion that trace normalization determines the positive generator misses the second sign, as found in N13a′.

Other omissions are:

- Arclength on a circle is represented by a lifted or local coordinate.
- The eigenfunctions displayed require integer winding.
- A general symmetric positive matrix has entries subject to positivity inequalities.
- The formula for quotient distances requires the distinction between an infimum and an attained least length.
- The separate spectral fit claim is unsupported by calculations in this document.

---

# 7. The wave

## N16a — DEFINITION

**W:** YES for a chosen codomain \(V\). If \(V=\varnothing\), there is no such map because the domain is nonempty. The conditional description of a map remains meaningful.

**T:** — The v0.4 distinction between codomain and attained values is correct.

**S:** AGREES for an ordinary wave with the specified domain.

**U:** The kind of values, regularity, dependence on events and any restriction selecting one wave.

## N16b — MATHEMATICS

**W:** YES.

**T:** TRUE.

Given an invariant map \(\widetilde\Phi\), put

\[
\Phi(X,\pi(g))=\widetilde\Phi(X,g).
\]

If \(\pi(g')=\pi(g)\), then \(g'=gh\), so the assigned value is independent of the representative. Surjectivity supplies uniqueness.

Conversely, every pullback through \(\pi\) is invariant.

This works for arbitrary sets, including an empty quotient domain or an empty codomain, with the resulting existence or nonexistence of maps respected on both sides.

**S:** M SAYS MORE by proving the exact equivalence between two descriptions.

**U:** No restriction governing the values or their evolution.

## N16c — DEFINITION

**W:** YES. A real angle, two matrices and their order in the group are specified.

**T:** — The v0.4 distinction between a label and a group element is correct.

**S:** AGREES with S16 as a convention for labels.

**U:** Numerical attributes and uniqueness of the label.

## N16c′ — MATHEMATICS

**W:** YES.

**T:** TRUE.

For every representative and every integer \(k\),

\[
e^{i(\theta+2\pi b/3+2\pi k)}
=\zeta^be^{i\theta}.
\]

Together with N9d this gives exactly

\[
\left(\theta+\frac{2\pi b}{3}+2\pi k,\,
S\Delta^a,\,
\zeta^{a+b}U\right).
\]

Distinct pairs \((a,b)\) give distinct representatives. Each representative has countably infinitely many real-angle labels.

\[
9\cdot|\mathbb Z|=|\mathbb Z|.
\]

**S:** M SAYS MORE by proving the complete label multiplicity.

**U:** None concerning that multiplicity.

### DIFFERENCE under S16

Correct concerning the nonuniqueness, the ordinary and twisted cases, and the absence of the event-dependence equation from the Geometry.

An additional distinction is that the zero function can satisfy every twist simultaneously. Nonzero maps with distinct characters cannot satisfy both characters unless their difference vanishes on all returns.

## N17a — DEFINITION

**W:** YES.

**T:** — A character and the corresponding return condition are explicitly defined.

**S:** AGREES with S17(c)'s scalar return convention, generalized to arbitrary characters.

**U:** Flatness, local differentiation, regularity, the real orthonormal family and the one-form.

## N17b — MATHEMATICS

**W:** YES.

**T:** TRUE.

Since \(x^3=y^3=1\),

\[
|x|=|y|=1.
\]

The formula is independent of the exponent representatives. Multiplication follows from addition of residues.

The complete set of characters is

\[
\chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb},
\qquad r,s\in\{0,1,2\}.
\]

There are \(3^2=9\) characters.

The character in S17(c) is precisely \((r,s)=(2,0)\).

The implication from the two generator conditions to the complete return condition also uses N11e.

**S:** M SAYS MORE by classifying every character.

**U:** The existence or choice of a particular nonzero twisted wave.

## N17c — MATHEMATICS

**W:** YES. The one-form calculation uses a complex-valued covector on the real tangent space, with a norm induced by the stated metric.

**T:** TRUE.

For a nontrivial character, choose \(h\) with \(\chi(h)\ne1\). Invariance and twisting imply

\[
(\chi(h)-1)F(g)=0
\]

for every \(g\). Thus \(F=0\).

Since \(|\chi(h)|=1\),

\[
|F(gh)|=|F(g)|.
\]

For a pulled-back one-form,

\[
R_h^*\pi^*\beta_0=(\pi\circ R_h)^*\beta_0=\pi^*\beta_0.
\]

Combining that identity with the specified nontrivial phase forces the pulled-back form to vanish.

The right translations are isometries for the metrics under discussion. The corresponding transport of covectors therefore preserves the induced norm. A unit complex multiplier also preserves that norm.

The zero exceptions and the distinction between the scalar and one-form are all handled correctly.

**S:** M SAYS MORE by proving the obstruction to descent and the descent of sizes.

**U:** The interpretation of the quoted one-form return as the displayed pullback condition is explicitly an additional reading. Local differentiability of arbitrary twisted functions is absent.

## N17d — NOT FIXED

**W:** YES.

**T:** — The supplied excerpts use different kinds of values. No mathematical item selects a unique kind.

**S:** AGREES as a report of the alternatives.

**U:** The measure, orthonormal family, particular twist, regularity and actual choice of wave.

## N17e — MATHEMATICS

**W:** YES. Here \(e_1,e_2\) are the coordinate basis vectors of \(\mathbb C^2\). The representation differs from that in N18b, as explicitly stated.

**T:** TRUE.

For the two printed exponents,

\[
\zeta^{-3}=1,\qquad \zeta^0=1.
\]

Therefore

\[
\rho_{-3}(h_2)=\rho_0(h_2)=I_2.
\]

For every integer \(n\),

\[
\rho_n(h_1)=\Delta
\]

with eigenvalues \(\zeta,\zeta^{-1}\), neither equal to \(1\).

For the general twist test, put

\[
d=\rho_n(h)\xi-\overline{\chi(h)}\xi.
\]

If the coefficient satisfies the required transformation for every \(g\), then

\[
d^\dagger A\eta=0
\]

for every \(2\times2\) complex matrix \(A\), by the span calculation supplied in N18b.

Choosing \(A=d\eta^\dagger\) gives

\[
\|d\|^2\|\eta\|^2=0.
\]

Since \(\eta\ne0\), this forces \(d=0\).

For the specified twist,

\[
\overline{\chi(h_1)}=\zeta,\qquad
\overline{\chi(h_2)}=1.
\]

Hence

\[
\xi\in\mathbb C e_1,\qquad 3\mid n.
\]

The conjugation of the character is essential and is correct in the printed proof.

**S:** M SAYS MORE than S17(c). It proves the ordinary obstruction for every integer \(n\) and the exact twisted selection condition.

**U:** The construction of the flat complex line, the local differentiability assertion and the source's physical interpretation.

### DIFFERENCE under S17

Correct concerning the individual kinds of mathematical objects, the absent measure and orthonormal family, the identity of the covering space, and the missing construction of the line.

Two omissions are worth recording.

1. The return condition alone places no continuity requirement on a function.
2. The one-form is a function assigning a covector to each point, with the covector required to belong to the appropriate tangent dual. A single set of possible values can be constructed by taking the total cotangent bundle. The missing information in N16a is the pointwise compatibility condition, together with the required geometric structure.

---

# 8. The four roles without coordinates

## N18a — MODEL PREMISE

**W:** YES as a declaration allocating the already counted directions. Its dimension statement is conditional on N3b.

**T:** — It explicitly excludes additional coordinates.

**S:** AGREES with the final sentence of S18. M SAYS LESS than S18 and S19 as a whole.

**U:** Mixing, inertia, response, mass bases, transitions and measurements.

## N18b — MATHEMATICS

**W:** YES. The tensor products and complex conjugate space are consistently defined.

**T:** TRUE.

The calculations give

\[
\rho_n(h_1)=
\operatorname{diag}(\zeta^2,1)\otimes I_3,
\]

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

The first fixed space is exactly

\[
e_2\otimes\mathbb C^3.
\]

The second return supplies the following complete residue check.

| \(n\bmod3\) | \(\zeta^{n+1}\) | \(\dim_{\mathbb C}W\) |
|---:|---|---:|
| 0 | \(\zeta\) | 0 |
| 1 | \(\zeta^2\) | 0 |
| 2 | \(1\) | 3 |

Thus the specified \(W\) has complex dimension \(3\).

The strengthened claim for every \(v\ne0\) is correct. If \(w\notin W\), choose \(h\) with \(d=\rho_n(h)w-w\ne0\). Invariance would imply

\[
d^\dagger Av=0
\]

for every \(A\in\mathbb C^{6\times6}\). Taking \(A=dv^\dagger\) gives a strictly positive number.

The span argument is valid. Explicitly, for a traceless complex matrix \(A\),

\[
X=\frac{A-A^\dagger}{2},
\qquad
Y=\frac{A+A^\dagger}{2i}
\]

are anti-Hermitian traceless matrices and \(A=X+iY\). Adding the identity supplies the trace component.

The complex spans consequently have dimensions

\[
2^2=4,\qquad 3^2=9,\qquad4\cdot9=36=6^2.
\]

The tensor-product correction is also correct:

\[
(iw)^\dagger Av=-i\,w^\dagger Av,
\qquad
w^\dagger A(iv)=i\,w^\dagger Av.
\]

The original complex-bilinear interpretation would fail. Passing to \(\overline W\) supplies complex linearity in the first argument.

For injectivity, put

\[
B=\sum_jv_jw_j^\dagger.
\]

Then \(\operatorname{tr}(AB)=0\) for every \(A\). Choosing \(A=B^\dagger\) gives

\[
\operatorname{tr}(B^\dagger B)
=\sum_{p,q}|B_{pq}|^2=0.
\]

So \(B=0\), and application to the dual vectors gives every \(v_j=0\).

The numerical conclusion is

\[
\dim_{\mathbb C}V=2\cdot3=6,
\qquad
\dim_{\mathbb C}(\overline W\otimes V)=3\cdot6=18.
\]

Finally,

\[
\rho_n((k^{-1}g)^{-1})
=\rho_n(g^{-1})\rho_n(k),
\]

so the left action is three copies of \(\rho_n\).

**S:** M SAYS MORE concerning a specific family of scalar waves. M SAYS LESS concerning the identification with flavours and the physical mixing described in S18–S19.

**U:** The meaning of flavour, the particular mass bases, transition data, inertia and the remaining response statements.

## N18c — NOT STATED ON FILE

**W:** YES. It distinguishes a quoted mass relation from a mathematical construction of response in the Geometry.

**T:** — No other item supplies the requested response mathematics. N27f records the same omission for inertia.

**S:** M SAYS LESS. It reports the absence of the indicated mathematics.

**U:** The whole, its response, what produces that response, and the measurements mentioned in S19.

### DIFFERENCE under S18–S19

The four distinctions are substantially correct, including the corrected use of \(\overline W\).

Further differences are:

- A three-dimensional multiplicity space allows an arbitrary number of basis choices. The quotient does not select one basis.
- Three copies in the specified sector do not establish a universal number of flavours.
- The quoted relation \(m=E_{\rm rest}/C^2\) is a displayed mathematical relation. It supplies no mathematical description of the composition of the whole, the treatment of binding or the response of that whole.
- A change of basis and a transformation that modifies the wave have different mathematical effects. N27c establishes the former.

The original pages are needed to assess the reported distinction between their terminology and the register's terminology.

---

# 9. The author's article

## N20 — DEFINITION

**W:** YES as a definition using the ordinary-wave setting.

**T:** — It assigns meanings to the three quoted expressions.

**S:** M SAYS MORE by specifying a product and wave dependence. M SAYS LESS concerning the historical assertion and the listed internal attributes.

**U:** The research-history claim and the identification of particular kinds of wave dependence with all named attributes.

### DIFFERENCE under S20

Correct. The flavour assignment is conditional on a chosen sector and the interpretation of its copy space.

The definition also goes beyond S20 by identifying the attachment with a specific product.

## N21a — DEFINITION

**W:** YES. It is the general open-cover definition of compactness.

**T:** — It claims no mathematical consequence.

**S:** AGREES with the word “compact” as a mathematical term.

**U:** The analogy with circular travel and the dimensions of the rides.

## N21b — MATHEMATICS

**W:** YES.

**T:** TRUE.

N9g proves compactness.

If \(\gamma_E(t)=X\) for all \(t\), then

\[
\gamma_E(0)=X=\gamma_E(1).
\]

The conclusion does not use compactness. It holds for every internal topological space.

A stronger statement is available concerning the premises. Constancy of the event component alone gives the endpoint result even without continuity.

**S:** AGREES with the claim of remaining at the same event.

**U:** Closure of the internal path, possible indefinite circular motion and the assertion that internal dimensions count possible circles.

## N21c — MATHEMATICS

**W:** YES. The Pauli and Gell-Mann matrices are referred to by their established names. N13a supplies their normalization. The periods are explicitly distinguished from the unit interval used for the paths.

**T:** TRUE, including the v0.4 repair.

### Part (i)

The three Pauli generators have eigenvalues \(\pm1/2\). The first seven normalized Gell-Mann generators have eigenvalues \(1/2,-1/2,0\).

Thus the first ten directions have least positive period \(4\pi\).

For the eighth colour generator,

\[
\frac{\lambda_8}{2}
=\frac1{2\sqrt3}\operatorname{diag}(1,1,-2).
\]

At \(T=4\sqrt3\pi\),

\[
\frac{T}{2\sqrt3}=2\pi,\qquad
-\frac{T}{\sqrt3}=-4\pi.
\]

All diagonal exponentials equal \(1\). The first exponent alone requires \(T\in4\sqrt3\pi\mathbb Z\).

For the electric generator, the least positive period is \(2\pi\).

| Directions | Document | Recomputed |
|---|---|---|
| \(3+7=10\) directions | \(4\pi\) | \(4\pi\) |
| Eighth colour direction | \(4\sqrt3\pi\) | \(4\sqrt3\pi\) |
| Electric direction | \(2\pi\) | \(2\pi\) |
| Total | 12 | \(10+1+1=12\) |

The least periods survive passage to the quotient because the enumeration of \(H\) contains no nonidentity element supported in one factor.

The velocities of the scaled paths are \(T_k\) times the images of \(Y_k\) under N25b. All \(T_k\) are nonzero, so independence is preserved.

### Part (ii)

For

\[
Y=(0,i\operatorname{diag}(1,\sqrt2,-1-\sqrt2),0),
\]

the trace of its colour component is zero.

An endpoint in \(H\) with identity spin and electric components must be \(e\). Consequently closure would imply

\[
t=2\pi k,\qquad
\sqrt2\,t=2\pi m
\]

for integers \(k,m\). If \(t\ne0\), then \(k\ne0\) and \(\sqrt2=m/k\), a contradiction.

The new closed-curve construction is valid for every \(Y\in\mathfrak g\):

\[
a(t)=\frac{\sin(2\pi t)}{2\pi}.
\]

\[
a(0)=a(1)=0,\qquad
a'(t)=\cos(2\pi t),\qquad a'(0)=1.
\]

Hence the starting velocity is

\[
d\pi_g(gY).
\]

N25b proves that these exhaust the tangent space.

**The previous proof gap has been closed.**

The constructed curve can retrace its route. The claim requires a closed curve with the given starting velocity, which this construction supplies.

### Part (iii)

For each projected commutative subspace, simultaneous unitary diagonalization bounds its real dimension by \(n-1\) in \(su(n)\).

\[
(2-1)+(3-1)+1=1+2+1=4.
\]

The four named diagonal directions are independent and mutually commuting.

For the conjugation example,

\[
\sigma_1\sigma_3=-i\sigma_2,\qquad
\sigma_3\sigma_1=i\sigma_2,\qquad
\sigma_1\sigma_3\sigma_1=-\sigma_3.
\]

Writing \(c=\cos(s/2)\) and \(d=\sin(s/2)\), direct multiplication gives

\[
(cI+i d\sigma_1)\sigma_3(cI-i d\sigma_1)
=(c^2-d^2)\sigma_3+2cd\,\sigma_2.
\]

Therefore

\[
\operatorname{Ad}(k)Y
=\cos s\,i\sigma_3/2+\sin s\,i\sigma_2/2.
\]

The directions are distinct as vectors for \(s\in[0,2\pi)\). N25a defines directions as tangent vectors, so the treatment of opposite vectors is consistent.

**S:** M SAYS MORE by establishing several precise and distinct counts. M SAYS SOMETHING ELSE if the prose equates dimension with the total number of circular directions.

**U:** The assertion that counting all possible circles gives the dimension, the two-dimensional ride as a description of spin, and the literal ride analogy.

### DIFFERENCE under S21

Correct, including the distinction among:

- twelve independent periodic directions,
- infinitely many periodic directions,
- four independent commuting directions,
- directions whose one-parameter paths never return,
- arbitrary starting velocities of closed curves.

Two further distinctions are missing.

1. Compactness alone does not force every one-parameter path to close. N21c(ii) supplies a counterexample within this compact quotient.
2. A closed curve with a given initial direction can retrace its route and need not be an embedded circle.

## N22 — MATHEMATICS

**W:** YES.

**T:** TRUE.

The torus is commutative by componentwise multiplication.

Direct calculation gives

\[
\det(i\sigma_1)=i^2(-1)=1,\qquad
\det(i\sigma_2)=i^2(-1)=1.
\]

The products are

\[
(i\sigma_1)(i\sigma_2)
=\begin{pmatrix}-i&0\\0&i\end{pmatrix},
\]

\[
(i\sigma_2)(i\sigma_1)
=\begin{pmatrix}i&0\\0&-i\end{pmatrix}.
\]

They differ. The block embedding preserves the determinants and unequal products in \(SU(3)\).

The dimension comparison gives

\[
\dim T^2=2,\qquad \dim SU(2)=3.
\]

For the other comparison,

\[
\pi_1(T^8)\cong\mathbb Z^8,\qquad
\pi_1(SU(3))=\{e\}.
\]

The second assertion invokes the mathematical theorem that \(SU(n)\) is simply connected. The cited book itself is unavailable. The theorem applies here.

**S:** M SAYS MORE. It establishes precise algebraic and topological distinctions.

**U:** An unspecified eight-component structure need not have either of the particular structures examined.

### DIFFERENCE under S22

Correct. The scope restriction to the named groups is important.

## N23a — DEFINITION

**W:** YES.

**T:** — The identification of each ride with a torus is expressly assigned to the document's interpretation.

**S:** M SAYS MORE. The prose describes independent loops. The definition chooses a product of circles with specified dimensions.

**U:** The uniqueness of that interpretation and the measurement of a cyclic property.

## N23a′ — MATHEMATICS

**W:** YES.

**T:** TRUE.

\[
\dim\{X\}=0,
\qquad
0+1+2+8=11.
\]

For arbitrary integers \(n\ge0\),

\[
\dim U(1)^n=n.
\]

The eight colour generators form a basis of periodic directions in \(SU(3)\), while N22 proves that \(SU(3)\) is not homeomorphic to \(T^8\).

This is a valid counterexample to inferring a torus from independent periodic directions alone.

**S:** M SAYS MORE. It establishes the dimensional consequence of the chosen interpretation and its nonuniqueness.

**U:** The assignment of particular physical attributes to the rides and the measurement claims.

## N23b — MATHEMATICS

**W:** YES.

**T:** TRUE.

For a product \(A_1\times\cdots\times A_r\), a nonconstant closed path in \(A_j\), with the remaining coordinates fixed, is nonconstant in exactly that component.

The statement is valid for any finite positive number of factors. It also holds componentwise for arbitrary products with their product topology.

For \(G/H\), N11d proves that a closed path with nonidentity return requires motion in at least two original group factors.

The qualification about a constant loop is correct.

**S:** M SAYS MORE. It establishes the difference between the selected product of rides and the particular quotient identification.

**U:** The claim of measuring charge by riding a loop and any implication that all closed internal paths in \(G/H\) must involve multiple factors.

### DIFFERENCE under S23

The numerical comparisons are correct:

| Description | Document | Recomputed |
|---|---:|---:|
| Three interpreted rides | 11 | \(1+2+8=11\) |
| Three positive-length circles in the reported Lean definition | 3 | \(1+1+1=3\) |
| Chosen quotient | 12 | \(1+3+8=12\) |

The claim concerning the Lean definition is conditional on the quoted type and positivity statements. The original code is unavailable.

The difference misses that a one-factor closed path in \(G/H\) can exist with trivial return. N11d and N21c supply such paths. The genuine distinction concerns the original identifications and the minimum motion required for nonidentity returns.

It also treats the rides as independent circles more definitively than the article's prose alone establishes. N23a correctly calls that an interpretation.

---

# 10. Paths through all coordinates

## N24a — DEFINITION

**W:** YES under the explicitly specified product topology and chart premise.

**T:** — It defines a continuous path with no monotonicity condition on the time coordinate.

**S:** AGREES concerning the extension of the path domain. M SAYS LESS concerning what takes all paths and how they contribute.

**U:** “It also takes all possible paths” and the formula to be extended from three to four to sixteen dimensions.

## N24a′ — MATHEMATICS

**W:** YES.

**T:** TRUE.

Continuity of the two projections proves necessity. For basic open sets,

\[
\gamma^{-1}(W\times V)
=\gamma_E^{-1}(W)\cap\gamma_K^{-1}(V).
\]

The right side is open under the componentwise continuity assumption. Arbitrary unions of basic open sets complete the proof.

The result is valid for arbitrary topological spaces, without any dimension restriction.

**S:** M SAYS MORE by establishing the componentwise criterion.

**U:** The path contributions, weighting and summation.

## N24b — MATHEMATICS

**W:** YES.

**T:** TRUE.

For an evenly covered neighbourhood \(O=\pi(gU)\),

\[
(\operatorname{id}_E\times\pi)^{-1}(W\times O)
=\coprod_{h\in H}W\times gUh.
\]

Each restriction maps homeomorphically onto the same base neighbourhood. There are exactly nine sheets.

Unique path lifting follows with only the internal start needing a representative. The event component stays the given event path.

Closure is exactly equality of both coordinate endpoints.

The required-motion conclusion for a nonidentity return applies to the internal lift and does not restrict the event path.

**S:** M SAYS MORE by supplying covering and closure results.

**U:** Any amplitude, sum, measure or formula over paths.

## N24c — DEFINITION by reference

**W:** INCOMPLETE within the supplied material. The definitions of the path contribution and sum are delegated to unavailable items M3a and M3b.

**T:** — No formula is supplied here to check.

**S:** M SAYS LESS. S24 requests a formula and its extensions. N24c directs the reader elsewhere.

**U:** The formula in three dimensions, its four-dimensional extension, its sixteen-dimensional extension, the path weight and the sum.

The external file is indispensable for checking those claims.

## N24d — NOT STATED ON FILE

**W:** YES, understood as asking for a **specified** finite set and step table for the referenced calculation.

**T:** — No other item specifies those data. The document does exhibit finite subsets of \(G/H\) implicitly, including singleton sets, which does not settle the requested construction.

**S:** M SAYS LESS by identifying missing discretization data.

**U:** The selected points, transitions, path contributions and relation to continuous paths.

### DIFFERENCE under S24

The dimension and quotient distinctions are correct.

The added v0.4 proof concerning a finite subset is also valid. If \(F\) is finite in a Hausdorff space, then for each \(x\in F\),

\[
F\setminus\{x\}
\]

is closed in \(F\), so \(\{x\}\) is open. The subspace is discrete.

A continuous image of a connected interval in a discrete space contains at most one point. Thus every continuous path into \(F\) is constant. For \(F=\varnothing\), there is no such path.

The printed statement that the two paths cannot be the same is too broad if it includes constant paths as common geometric trajectories. The precise distinction established by the proof is the exclusion of nonconstant continuous paths taking all their values in a finite set.

A finite sequence can also record samples of a continuous path that passes outside the finite set between samples. No such correspondence is defined in this document.

---

# 11. What no file states

These eleven entries are additional absence checks. External absence claims cannot be independently established with the supplied excerpts.

## 11.1 — Event topology, smooth structure and orientation

**W:** YES.

**T:** — The chart premise and the two induced coordinate orientations are explicitly discussed. No unconditional choice is made elsewhere.

**S:** AGREES with the identified omission in N1c.

**U:** Selection of one of the available structures as a premise.

The orientation calculation gives \(-c\) for the full coordinate change. For \(c>0\) its sign is negative, as printed.

## 11.2 — Metric on the event space

**W:** YES. The restricted expression requires \(C f\ne0\) and positive-definite \(h\).

**T:** — No other item extends the restricted metric to the general case.

**S:** AGREES with N1c.

**U:** The metric beyond that class.

The displayed restricted expression has one negative and three positive directions when \(Cf\ne0\). At \(Cf=0\), the time coefficient is zero and the expression is degenerate. The document's qualification is correct.

## 11.3 — How the internal space stands over events

**W:** YES because the entry expressly distinguishes the reported source material from the current document.

**T:** — N2b, N3a and N7 explicitly state the product as a premise here.

**S:** AGREES with the limited claim about an omission in the source material.

**U:** An independent derivation of the product choice.

The two-variable expression \(\Phi(X,\xi)\) alone does not establish a global product structure without specifying a common domain for the second argument.

## 11.4 — Equality of internal geometry at different events

**W:** YES after separating equality of the underlying set from equality of the metric.

**T:** — The product fixes the same underlying quotient at every event. No other item selects an event-independent metric as the actual one.

**S:** AGREES in the metric sense.

**U:** The choice and event dependence of the metric.

## 11.5 — Metric or distance between different spaces

**W:** YES. An angle in a product tangent space, a metric on a product and a distance on a union of separate spaces are different constructions.

**T:** — N13 and N15 give internal metrics. No item supplies all the additional constructions requested.

**S:** AGREES with the stated partial omission.

**U:** The relevant joint metric, or a specified larger space and distance for comparisons between its separate parts.

## 11.6 — Dimensions for the remaining four roles

**W:** YES as a question concerning separately assigned spaces.

**T:** — N18a excludes extra coordinates. N18b supplies a three-dimensional coefficient space for one particular role in one sector. It supplies no additional coordinate space in the Geometry.

**S:** AGREES with the distinction in S2 and S18.

**U:** Dimensions of independent geometric spaces associated with those four roles.

## 11.7 — Which closed paths involve multiple spaces

**W:** YES after distinguishing the returns of paths from the return conditions imposed on a wave.

**T:** — N11c and N11d settle the required factors. N17a–N17e examine particular wave conditions. No item chooses a universal collection of permitted or required trips.

**S:** AGREES with the qualified absence claim.

**U:** The selected trip domain and a particular universal return condition.

The independent standing-wave document is unavailable.

## 11.8 — Metric on the complete product

**W:** YES.

**T:** — No item selects a full metric on \(E\times G/H\), with or without mixed entries.

**S:** AGREES.

**U:** The full product metric and any mixed entries.

## 11.9 — Meaning of encoding

**W:** YES as an unresolved request for a precise mathematical meaning.

**T:** — N18b and N27b supply examples of representation dependence. They do not define a general correspondence for the seven attributes of the earlier A2.

**S:** AGREES.

**U:** A domain, codomain and mapping or relation specifying the encoding.

## 11.10 — Mathematics of response

**W:** YES.

**T:** — N18c and N27f repeat the same omission. No response construction is supplied.

**S:** AGREES.

**U:** The mathematical description of the whole and its response.

## 11.11 — Finite set and step table

**W:** YES for a specifically selected finite construction.

**T:** — N24d records the same omission.

**S:** AGREES.

**U:** The vertices, allowable steps, associated numerical contributions and correspondence with the continuous product.

### Section 11 list of NOT FIXED items

The three entries named at that point are correct. Section 12 adds N27d, bringing the complete count to four.

---

# 12. The approved wording of A2

The two quoted messages establish what is reproduced of the author's replies. The document expressly says that the final wording itself is absent from those messages and is reproduced from the lead's account. Its exact provenance cannot be verified from the supplied material.

## N25a — DEFINITION

**W:** YES.

**T:** — The definition chooses tangent vectors as the meaning of internal directions.

**S:** M SAYS MORE. The short sentence names internal directions without specifying a manifold or tangent space.

**U:** The connection between particular directions and particular attributes.

## N25b — MATHEMATICS

**W:** YES.

**T:** TRUE.

For a representative \(g\),

\[
\left.\frac d{dt}\right|_{t=0}g\exp(tY)=gY.
\]

The velocity in the quotient is

\[
L_g(Y)=d\pi_g(gY).
\]

Left translation has an invertible differential, and \(d\pi_g\) is invertible because the quotient map is a local diffeomorphism.

Thus \(L_g\) is a linear bijection.

\[
\dim T_\xi(G/H)=3+8+1=12.
\]

This holds at every point and for every representative.

**S:** M SAYS MORE. It establishes both the count and the parameterization by \(\mathfrak g\).

**U:** The physical identification of the resulting tangent vectors.

### DIFFERENCE under S25

Correct. The choice of a family of possible metrics is additional mathematics. The wording does not select a metric.

It also does not select a unique representative-dependent frame of twelve named directions.

## N26a — MATHEMATICS

**W:** YES under the canonical reordering of the three direct summands.

**T:** TRUE.

\[
\dim i\mathbb R=1,\qquad
\dim su(2)=3,\qquad
\dim su(3)=8.
\]

\[
1+3+8=12.
\]

The equality with the dimension of \(G/H\) follows from N9f.

**S:** AGREES with the count and its allocation by the given factor names.

**U:** The meaning of “carried by” does not follow from these dimensions.

## N26b — MATHEMATICS

**W:** YES. The comparison direction is made explicit in the proof by expressing the result at \(gh\) relative to the identification at \(g\).

**T:** TRUE.

With the notation of N25b,

\[
L_{gh}(Y)=L_g(\operatorname{Ad}(h)Y).
\]

This follows from

\[
gh\exp(tY)=g\exp(t\operatorname{Ad}(h)Y)h.
\]

Every factor subspace is invariant under \(\operatorname{Ad}(H)\). On the transverse spin component the multiplier is

\[
\zeta^{2a}.
\]

The complete calculation is:

| \(a\) | Multiplier | Rotation modulo \(2\pi\) | Representatives |
|---:|---|---|---:|
| 0 | \(1\) | \(0\) | 3 |
| 1 | \(\zeta^2\) | \(4\pi/3\) | 3 |
| 2 | \(\zeta^4=\zeta\) | \(2\pi/3\) | 3 |

For \(w\ne0\), the three resulting vectors are distinct. For \(w=0\), all agree.

The fixed subspace has dimension

\[
1+8+1=10.
\]

The complement has dimension \(2\), giving \(10+2=12\).

For clarity about the direction of comparison, the coordinates of a **fixed tangent vector** expressed using the new representative transform by the inverse multiplier \(\zeta^{-2a}\). The proof compares the same algebra vector at different representatives, for which its printed \(\zeta^{2a}\) is correct.

**S:** M SAYS MORE. S26 gives counts without specifying the changes of frames under the nine representatives.

**U:** The interpretation of the factor names and the mathematical meaning of carrying an attribute.

## N26c — NOT STATED ON FILE

**W:** YES.

**T:** — No other item supplies a general definition of “carried by.” N18b supplies a particular wave construction.

**S:** M SAYS LESS by identifying the missing mathematical correspondence.

**U:** How an internal direction, point or wave determines a numerical attribute.

### DIFFERENCE under S26

Correct on all four principal points.

The missing distinction is between comparing the same algebra vector across representatives and expressing one fixed tangent vector in different representative-dependent bases. These use mutually inverse rotations.

The representative-independent splitting and the failure of a representative-independent complete spin basis are both established.

## N27a — MODEL PREMISE

**W:** YES, subject to the chart premise for the event dimension.

**T:** — The arithmetic is correct:

\[
4+1+3+8=16.
\]

The explicit separation between arithmetic and the allocation premise is valid.

**S:** AGREES with the absence of separate coordinates for flavour and inertia.

**U:** The independent copies, their mixing and response of the whole require further mathematics.

## N27b — DEFINITION

**W:** YES for the specified sector \(n\equiv2\pmod3\) and a chosen basis of \(W\).

**T:** — The three coefficient vectors and the copy index are well defined.

**S:** M SAYS MORE by giving a particular mathematical realization of copies. M SAYS LESS concerning their identification with flavour.

**U:** The physical meaning of the copy index, choice of basis and actual mixing.

## N27b′ — MATHEMATICS

**W:** YES. The exponents \(j,k\) are nonnegative integers and \(n\) is any integer in part (iii). The usual polynomial convention \(z^0=1\), including at \(z=0\), applies.

**T:** TRUE.

### Part (i)

Existence is part of the specified sector's definition. Uniqueness follows from the injectivity proved in N18b.

### Part (ii)

Under a return \((a,b)\),

\[
S_{11}\longmapsto\zeta^aS_{11},
\]

\[
\overline{U_{11}}\longmapsto
\zeta^{-(a+b)}\overline{U_{11}},
\]

\[
u^{-n}\longmapsto\zeta^{-nb}u^{-n}.
\]

The squared absolute value is unchanged. The total multiplier is

\[
\zeta^{a-(a+b)-nb}=\zeta^{-(n+1)b}=1.
\]

For the real rotation subgroup,

\[
S^{-1}=
\begin{pmatrix}
\cos t&\sin t\\
-\sin t&\cos t
\end{pmatrix}.
\]

The sector functions restrict to combinations of \(\cos t,\sin t\), while the proposed function restricts to

\[
\cos^3t=\frac{3\cos t+\cos3t}{4}.
\]

The three evaluations reproduce exactly:

| \(t\) | \(\cos^3t\) | Consequence of the proposed linear combination |
|---|---:|---|
| \(0\) | 1 | \(A=1\) |
| \(\pi/2\) | 0 | \(B=0\) |
| \(\pi/3\) | \(1/8\) | \(A/2+B\sqrt3/2=1/2\) |

Since \(1/8\ne1/2\), the example lies outside the sector.

### Part (iii)

The total multiplier is

\[
\zeta^{-nb+k(a+b)+ja}
=\zeta^{a(k+j)+b(k-n)}.
\]

The two congruence conditions make both integer coefficients divisible by \(3\).

Minimal nonnegative residue choices are:

| \(n\bmod3\) | \(k\) | \(j\) |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 1 | 2 |
| 2 | 2 | 1 |

At \(S=I_2,\ U=I_3\), the function equals \(u^{-n}\), which never vanishes.

This establishes the existence of invariant functions for every integer winding, including negative winding and zero.

**S:** M SAYS MORE. It proves uniqueness in the chosen sector and establishes the limits of what winding alone determines.

**U:** The identification of those copies with flavour and the physical interpretation of the larger collection of invariant functions.

## N27c — MATHEMATICS

**W:** YES. The source's identification \(T\) is unavailable, and the final result is explicitly conditional on a common space and orthonormal reference basis.

**T:** TRUE.

Let \(W_{\rm col}\) denote the matrix whose columns are \(w_j\). The change of basis is

\[
W'_{\rm col}=W_{\rm col}M.
\]

Conjugate transposition gives

\[
w_k'{}^\dagger=\sum_j\overline{M_{jk}}w_j^\dagger.
\]

Equality of the two wave representations requires

\[
v=\overline M\,v',
\]

hence

\[
v'=(\overline M)^{-1}v.
\]

This is the printed expression.

An independent small complex check takes \(M=iI_3\). Then

\[
\overline M=-iI_3,\qquad
(\overline M)^{-1}=iI_3.
\]

Thus

\[
(iw_j)^\dagger A(iv_j)
=(-i)i\,w_j^\dagger Av_j
=w_j^\dagger Av_j.
\]

This verifies the conjugation and inverse signs.

The general action commutes with the left action because

\[
(B\otimes I_6)(I_3\otimes\rho_n(k))
=B\otimes\rho_n(k)
=(I_3\otimes\rho_n(k))(B\otimes I_6)
\]

for every \(3\times3\) complex matrix \(B\).

For two orthonormal bases,

\[
\langle w'_k,w'_l\rangle=(M^\dagger M)_{kl}
=\delta_{kl}.
\]

Therefore \(M^\dagger M=I_3\).

The conditional overlap computation also checks:

\[
M=U_u^\dagger U_d,
\]

\[
M^\dagger M
=U_d^\dagger U_uU_u^\dagger U_d
=I_3.
\]

The distinction between the basis matrix \(M\) and the coefficient transformation is important. For unitary \(M\),

\[
(\overline M)^{-1}=M^T.
\]

Consequently the overlap matrix and the matrix acting on the coefficient list need not be numerically identical.

**S:** M SAYS LESS than a claim of actual changes between physical copies. M SAYS MORE by proving the complete passive basis transformation and its commutation properties.

**U:** Which bases are physically selected, the identification \(T\), numerical entries and an actual transformation changing the wave.

## N27d — NOT FIXED

**W:** YES. The unspecified matrix is identified by N27c.

**T:** — No other item supplies numerical entries or uniquely determined bases.

**S:** M SAYS LESS concerning actual mixing.

**U:** The particular bases, identification and mixing data.

## N27e — NOT STATED ON FILE

**W:** YES, with the distinction between a universal copy count and a count in a particular sector.

**T:** — N18b proves the scalar counts \(3\) and \(0\) for the stated alternatives. No item proves the reported twisted one-form count. No item gives a sector-independent number.

**S:** M SAYS MORE by distinguishing sector-specific counts from a general count.

**U:** A universal number of copies and the reported three surviving one-form patterns.

The latter depends on the unavailable Article 4.3 calculation.

## N27f — NOT STATED ON FILE

**W:** YES.

**T:** — No item defines the whole as a set or specifies the response as a mathematical dependence. N18c records the same omission.

**S:** M SAYS LESS.

**U:** “Inertia concerns the response of the whole” in its entirety, beyond the separately quoted mass relation.

### DIFFERENCE under S27

The principal distinctions are correct.

The following additional differences are missing.

1. N27b′ proves that specifying a winding does not select the sector, even where the sector has three copies.
2. The count of three in the scalar sector is derived mathematically from the selected representation and \(H\). Its identification with flavour comes from the site.
3. The passive coefficient transformation uses \((\overline M)^{-1}\). Even in the unitary case, identifying the displayed overlap matrix directly with the coefficient transformation requires attention to its transpose.
4. The quoted count for the twisted one-form sector lacks its derivation here.
5. The two replies about the approved wording do not themselves reproduce the final wording.

---

# A. Hidden premises and dependencies

The following list separates missing assumptions from ordinary mathematical facts and already identified model premises.

| Item | Additional premise or dependency | Effect |
|---|---|---|
| N3b | A specified topology and smooth structure on the event set | Explicitly conditional. Necessary for the dimension claim. |
| N4b | A fixed real scalar \(c\) throughout a coordinate transformation | Explicit in the mathematical quantifier. No physical value selected. |
| N5b | Manifolds of fixed dimension under the usual smooth-manifold convention | The printed chart argument uses Euclidean chart domains. |
| N5c | Hausdorff compact quotient and manifold charts without boundary | Supplied by N9f–N9g. |
| N6a | Real linearity of the displayed matrix parameterization | Needed for the smoothness argument involving conjugation. |
| N9d | The two generators commute | Supplied by N9c. The whole group need not commute. |
| N9f | Hausdorffness of \(G\), and the ability to shrink \(U\) to a chart neighbourhood | Supplied by the Lie-group structure. |
| N9h(c) | Smooth local choices of representatives and cube roots | Available from the stated coverings. |
| N11b | Commutativity of \(H\) for literal representative independence | Established in N9c–N9d. |
| N11e | A nonnegative whole repetition count, or an explicit reversal convention | Negative group powers alone do not define negative path repetitions. |
| N13a′ | Integer \(n\) for a single-valued circle harmonic | Missing locally. Later sections use integer winding. |
| N13a′ | Positive choice of the normalized one-dimensional generator | Missing. The trace equation admits both signs. |
| N13b | An appropriate class of curves for length and distance | Standard mathematical interpretation. |
| N13b(iv) | Existence of a length-minimizing curve | True here by compactness and completeness. The printed proof omits the step. |
| N15a | Invariance means preservation by every left translation of \(G\) | Explicitly stated. A different invariance question could yield a different family. |
| N15b | The quoted constants and normalized generator coordinates | Constants are external inputs. Their arithmetic and matrix consequences check. |
| N17b | Propagation of the generator test to products | Supplied by N11e. |
| N17c | Pullback interpretation of the one-form return and induced covector norm | Explicitly introduced as an interpretation. |
| N17e | Unitary representation and full complex matrix span | Both check from the displayed representation and N18b. |
| N18b | The particular representation and ordinary scalar return condition | Necessary for the counts \(3\) and \(18\). |
| N21c | The stated Pauli and Gell-Mann normalization | Named in N13a. Independent calculations agree. |
| N22 | Simple connectedness of \(SU(3)\) | A legitimate mathematical theorem. Original citation unavailable. |
| N23a′ | The interpretation of the rides as products of circles | Explicitly assigned to the document. |
| N24b | Product topology | Explicit in N24a. |
| N25b–N26b | The identification determined by each representative | Dependence is examined correctly. |
| N27b′ | The sector is precisely the finite-dimensional span defined in N27b | Explicit. Winding alone does not imply sector membership. |
| N27c | A common copy space for the two reported bases | Explicitly conditional. The external identification is absent. |

### External claims that cannot be independently checked

The supplied material is insufficient to verify the following.

- The precise contents and authority of the register, ledger and decision records.
- The historical verdicts of preceding document checks.
- The Lean declarations beyond the quoted excerpts.
- The original eigenvalue and joint-fit calculations in the site articles.
- The derivations of the two rounded reference lengths.
- The proposed three-copy calculation for twisted one-forms.
- The finite-step definition, contribution and path sum in the separate premise document.
- The trip domain in the separate standing-wave document.
- The provenance of the final wording attributed to the author's approval.
- The claims about the outcome of prior numerical computations.

None of these external claims was used as a substitute for checking the supplied algebra.

---

# B. Generality and approximations

## B1. Statements that are general in their stated setting

The following proofs genuinely cover their stated general cases.

- N3b covers every positive integer dimension \(d\), including \(d=4\).
- N4b covers every real scaling \(c\), including zero and negative values.
- N5b supplies the product-dimension calculation for arbitrary dimensions under its chart convention.
- N6a covers every \(n\ge1\).
- N9a′ applies to every subgroup.
- N9c covers all integer powers, including negative powers.
- N11b covers every closed continuous path in the quotient.
- N11c–N11d cover every return.
- N11e covers every nonnegative number of repetitions and every complex vector space.
- N12 covers every finite number of legs, including zero.
- N15a covers every left-invariant Riemannian metric for this quotient.
- N16b applies to arbitrary sets and equivalence relations.
- N17b covers all nine characters.
- N17e covers every integer winding for its specified representation.
- N18b covers every integer winding for its specified representation.
- N21c(ii) covers every real nonzero return parameter in the irrational example and every prescribed tangent vector in the closed-curve construction.
- N24a′ is valid for arbitrary product spaces.
- N25b–N26b cover every point and representative.
- N27b′(iii) covers every integer winding.
- N27c covers every invertible complex change of copy basis.

## B2. Statements whose scope is narrower than some surrounding prose

| Item | Exact scope |
|---|---|
| N1a | Four specified event coordinates are a premise. |
| N2b, N3a, N7 | The chosen quotient and product do not follow from a dimension count. |
| N5c | Twelve internal coordinates are local continuous coordinates. |
| N11c–N11d | Required movement is determined by the return. A particular lift may have extra movement. |
| N11e | The generator argument applies to tests compatible with multiplication in the required manner. |
| N13a | The electric convention is specified separately from the trace normalization. |
| N13a′ | Positive generator selection is an extra choice. |
| N15a | The 56 parameters describe the stated invariant family. |
| N15b | One example with specified constants. |
| N17c | The size of the one-form descends under the specified isometric return action. |
| N17e | A particular two-dimensional representation. |
| N18b | A particular six-dimensional representation and its multiplicity space. |
| N21b | Constancy of the event component gives the endpoint claim, independently of compactness. |
| N21c | Periodic one-parameter paths, arbitrary closed curves and mutually commuting directions are separate questions. |
| N22 | The comparisons concern the named groups and tori. |
| N23a | The product of circles is one interpretation of the rides. |
| N24a–N24b | Continuous paths are defined. Their contributions to a sum are absent. |
| N26b | A split of tangent directions is established. The physical meaning of that split is separate. |
| N27b′ | A winding does not determine a representation sector. |
| N27c | A passive basis change is proved. An active change of the wave requires additional mathematics. |
| N27e | Three copies are established only in the supplied scalar calculation. |

## B3. Exact statements and approximations

The exact arithmetic in N15b passes, including the strict unit-width bound

\[
26624907266<Y^TY<26624907267.
\]

No approximation is needed for that result.

The quoted numbers in N15d are marked as rounded. They supply no exact radius, uncertainty or reproducible derivation from the given inputs.

The integer counts, matrix identities, roots of unity, eigenvalues, radii factors and periods elsewhere in the checked mathematics are exact.

The claim about the preceding double-precision computation is a report of another calculation. It is not needed for the exact result.

The task's earlier references to items M14, M10c and other M-items do not correspond to this document. I applied their numerical-check requirement to the N-items instead.

---

# C. Consistency and labels

## C1. Direct mathematical inconsistency

**N13a′, one-dimensional normalization.**

The implication selecting \(T=1/\sqrt2\) from \(2T^2=1\) excludes a valid negative solution. The same issue occurs in point (4) of the DIFFERENCE under S13–S15.

The two proposed metric coefficients and harmonic values remain correct.

## C2. Proof completeness

**N13b(iv).**

The infimum calculation is correct. The attainment claim needs the complete-manifold existence step identified above.

**N21c(ii).**

The previous gap has been resolved. The added curve supplies every prescribed initial tangent vector, including the zero vector.

## C3. Apparent conflicts resolved by the document

| Items | Finding |
|---|---|
| N1c and N3b | Consistent. An absent source premise is used conditionally. |
| N2a and N2b | Different constructions, explicitly distinguished as earlier and selected formulations. |
| N3b and N5b | Consistent dimension calculations. |
| N4b and the S4 DIFFERENCE | Determinants \(c\) and \(-c\) refer to different coordinate orders. |
| N5b and N5c | Sixteen-dimensional domain and lack of twelve global continuous internal coordinates are compatible. |
| N9h(a), (b), (c) | Compatible. A bare diffeomorphism and an equivariant factorization are different assertions. |
| N9h and N26b | Compatible. The quotient identification can join factors while their tangent subspaces remain well defined. |
| N11c and N11d | Compatible. Required movement and actual movement need not be equal. |
| N13a and N15a | The three-parameter family is contained in the 56-parameter family. |
| N15a and N15b | The mixed colour–electric example belongs to the general family. |
| N16a and N17c | Compatible after restricting N16a to ordinary waves. |
| N17e and N18b | The representations have different dimensions and different first-return actions. |
| N18a and N18b | A coefficient space can exist without additional point coordinates. |
| N18b and N27b′ | No copies in one representation sector is compatible with invariant functions of every winding. |
| N21c(i) and (ii) | A basis of periodic directions is compatible with other directions having no return. |
| N21c and N23a′ | Eight independent periodic directions do not imply an eight-dimensional torus. |
| N24a and N24d | A continuous path space can be specified while a particular finite-step calculation remains absent. |
| N27a and N27c | No additional coordinates is compatible with changes of copy basis. |

## C4. Items whose labels require qualification

1. **N1b and N4a.** The v0.4 changes successfully separate the definitions from their invertibility and unit claims.
2. **N9a′, N13a′, N16c′, N23a′, N24a′ and N27b′.** The six new mathematical labels correctly identify assertions requiring proof. N13a′ still contains the sign error.
3. **N13a.** The sentence asserting that every \(Y\) has the indicated expansion is a mathematical consequence of the basis claim. N13a′ supplies it. The definition still contains the consequence inline.
4. **N16a.** The statement concerning a nonzero twisted wave is a mathematical consequence rather than a definition. It is correctly supported by N17c.
5. **N24a.** The statement that the time component may increase, decrease, rest or turn follows from the absence of an imposed restriction and the availability of continuous real functions. It is a consequence accompanying the definition.
6. **N24c.** This is a definition by external reference with no recoverable formula in the supplied material. It is incomplete as a self-contained definition.
7. **N27a.** The arithmetic and the allocation premise are correctly separated in v0.3.
8. **Section 11.** Its absence claims must be read with the source scope indicated in each entry. Applied indiscriminately to the current document, they would conflict with several explicit conditional constructions and model premises.

## C5. Additional assertions outside the numbered MATHEMATICS items

Three explanatory passages require particular care.

- The general necessity claim about generator tests under S11 exceeds the demonstrated result without a precise class of tests.
- The claim under S17 about a single codomain misses the possibility of taking the total cotangent bundle together with a compatibility condition.
- The assertion under S24 that continuous and finite-step paths cannot be the same needs the qualification concerning constant trajectories and possible sampling or interpolation.

These are findings in the explanatory passages. They do not change the truth counts of the named MATHEMATICS items.

---

# Final verdict register

| Section | MATHEMATICS items | TRUE | FALSE | TRUE BUT THE PROOF HAS A GAP |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 0 |
| 3 | 5 | 5 | 0 | 0 |
| 4 | 9 | 9 | 0 | 0 |
| 5 | 5 | 5 | 0 | 0 |
| 6 | 4 | 2 | 1 | 1 |
| 7 | 5 | 5 | 0 | 0 |
| 8 | 1 | 1 | 0 | 0 |
| 9 | 5 | 5 | 0 | 0 |
| 10 | 2 | 2 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |
| 12 | 5 | 5 | 0 | 0 |
| **Total** | **42** | **40** | **1** | **1** |

The complete group calculation, quotient construction, representative-independent tangent splitting, invariant metric classification, exact large-number bounds, scalar copy calculation, corrected closed-curve construction and copy-basis transformation all pass.

**75 items checked — 42 MATHEMATICS — 40 TRUE, 1 FALSE, 1 TRUE BUT THE PROOF HAS A GAP.**  
**Source-term marks written — 0.**