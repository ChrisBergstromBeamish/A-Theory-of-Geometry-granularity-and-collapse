# Mathematical audit of The Geometry, version 0.3

I checked **69 numbered N items**, including **36 labelled MATHEMATICS**, from the supplied document alone.

| Label | Count |
|---|---:|
| MATHEMATICS | 36 |
| DEFINITION or DEFINITIONS | 17 |
| MODEL PREMISE | 6 |
| NOT FIXED | 4 |
| NOT STATED ON FILE | 6 |
| **Total** | **69** |

Of the 36 mathematical items, **35 are TRUE, none are FALSE, and one is TRUE BUT THE PROOF HAS A GAP**. The gap is in an additional assertion in N21c(ii).

All four mathematical errors identified in the version 0.2 history have been corrected. The missing \(d=4\) proof in N3b has also been supplied correctly.

There are additional findings concerning the DIFFERENCE lines, the distinction between a group action and a bare manifold, the distinction between a copy basis and a physical mixing operation, and statements that the supplied mathematics cannot verify.

## Scope and conventions

- I used only the supplied message. I did not access any files or run any commands.
- The referenced register, ledger, object file, messages, website, previous checks, premise-2 document, standing-wave document and proof-process documents were not supplied independently. Their contents, provenance, completeness and reported searches cannot be verified. Quotations included in the supplied document can be compared with its mathematics.
- Standard mathematical theorems cited in the document can be checked for applicability. I cannot verify the bibliographical locations independently.
- I give a truth verdict only to items labelled MATHEMATICS. For other labels, I check their mathematical content without counting them as theorems. For NOT STATED ON FILE, I perform only the two checks requested.
- Each agreement verdict compares the individual N item with its associated prose. A separate finding following each group checks the printed DIFFERENCE line against the combined mathematics.
- Every numerical calculation below is exact unless explicitly identified as an unverified approximation quoted by the document.

The eleven numbered entries of section 11 are checked separately. They are outside the count of 69 N items.

---

# Preliminary checks

## Version-history arithmetic

The historical reports themselves are unavailable. Their printed arithmetic is internally consistent.

| Historical calculation | Document | Recalculation |
|---|---:|---:|
| Version 0.2 mathematical verdicts | 35 | \(30+4+1=35\) |
| Version 0.2 other items | Implied 33 | \(68-35=33\) |
| Version 0.2 findings | 113 | \(105+8=113\) |
| Version 0.1 mathematical verdicts | 31 | \(21+8+2=31\) |
| Version 0.1 other items | Implied 26 | \(57-31=26\) |
| Version 0.1 comparison results | 57 | \(31+7+3+16=57\) |
| Version 0.1 findings | 125 | \(114+11=125\) |
| New mathematical item in version 0.3 | N17e | \(35+1=36\) |
| Current total | Implied 69 | \(68+1=69\) |

## Section 0

The setting is mathematically coherent subject to the following qualifications.

1. \(E=\mathbb R\times\mathbb R^3\) has its time coordinate first in the displayed product. The site's tuple places it last. The change of order is a coordinate permutation.
2. Replacing \(t\) by \(s=ct\) requires \(c\ne0\) for a global coordinate system.
3. The letter \(H\) names a subgroup before its generators' membership in \(G\) has been proved. N9b establishes membership.
4. The quotient topology and smooth structure are supplied by N9f. The chart premise supplies the corresponding structures on \(E\).
5. The tangent-space identification in section 0 is justified by N6a and the tangent space of a product.
6. The three occurrences of \(e\) as group identity, exponential notation and positive charge unit require their respective contexts. The charge unit is not a component of the mathematical setting.

The primitive-root arithmetic is exact.

\[
\zeta=-\frac12+\frac{\sqrt3}{2}i,\qquad
\zeta^2=-\frac12-\frac{\sqrt3}{2}i,\qquad
\zeta^3=1.
\]

Consequently,

\[
|\zeta|^2=\frac14+\frac34=1,\qquad
\zeta^{-1}=\zeta^2,\qquad
\zeta^{-2}=\zeta,\qquad
1+\zeta+\zeta^2=0.
\]

For every integer \(k\),

\[
\zeta^k=1
\iff \frac{k}{3}\in\mathbb Z
\iff 3\mid k.
\]

The inclusion of negative integers and zero in version 0.2 is correct.

---

# 1. A1 and A2 as the register has them

## N1a — MODEL PREMISE

**1. WELL FORMED?** YES. The Cartesian product and four real coordinates are defined.

**2. TRUE?** Not applicable. The assignment of this set to the events is a premise. Its coordinate count is \(1+3=4\).

**3. AGREES.** It carries the stated division into three place coordinates and one time coordinate, under the document's interpretation of \(M^{3,1}\).

**4. UNCARried PROSE.** No additional structure conventionally associated with the symbol \(M^{3,1}\) is established by this premise.

## N1b — DEFINITION

**1. WELL FORMED?** YES, with the stated condition \(c\ne0\) for replacing \(t\) by \(s\). The value and units of \(c\) depend on N4c.

**2. TRUE?** Not applicable. The four coordinate projections exist. The qualification added in version 0.3 is correct.

**3. M SAYS MORE.** It names individual coordinates and introduces the alternative time coordinate \(s\).

**4. UNCARried PROSE.** None concerning the division between place and time.

## N1c — NOT STATED ON FILE

**1. WELL FORMED?** YES. Topology, smooth structure, orientation and metric are distinguishable mathematical structures.

**Internal absence check.** N3b expressly supplies a conditional topology and smooth structure. Section 11 item 1 describes an orientation induced by the ordered chart. Section 11 item 2 records a metric for a restricted class. No N item establishes the missing structures as unconditional original-source premises.

The distinction between an absent source premise and a structure introduced by this document is essential here.

### DIFFERENCE under S1

**Correct in its main distinction.**

Additional findings:

- The set \(E\) alone does not provide the chart premise used subsequently.
- The coordinate change from \((t,x,y,z)\) to \((x,y,z,ct)\) has determinant \(-c\). For \(c>0\) the two displayed coordinate orders induce opposite orientations if each is independently declared positive.
- The assertion about the source's free equation depends on the unavailable page. The mathematical assertion about its signs cannot be independently checked from the supplied equations.
- The absence of a metric premise cannot be inferred merely from the coordinate count. The document correctly keeps those questions separate.

---

## N2a — DEFINITION

**1. WELL FORMED?** Partly. The seven attribute symbols and their corresponding space symbols are named. The expression with plus signs is explicitly an inventory. No mathematical operation on the spaces is specified. The individual \(K_a\) have no sets, dimensions or structures supplied.

**2. TRUE?** Not applicable. The inventory contains exactly seven attributes:

\[
|\{Q,S,C,F,I,G,E\}|=7.
\]

The supersession claim depends on the referenced decision and is external to the definition.

**3. M SAYS LESS.** It names one space for each attribute without giving an encoding.

**4. UNCARried PROSE.** “Each attribute is encoded in its own internal space,” specifically the mathematical meaning of “encoded.”

## N2b — MODEL PREMISE

**1. WELL FORMED?** YES. \(E\), \(G\), \(H\) and \(G/H\) are defined.

**2. TRUE?** Not applicable. A single global product is expressly assumed.

**3. M SAYS SOMETHING ELSE.** The seven-space inventory is replaced by one quotient space over every event, together with an explicit Cartesian product.

**4. UNCARried PROSE.** Seven individually assigned internal spaces, the encoding of each attribute, and the four additional attribute spaces.

### DIFFERENCE under S2

**Substantially correct.** All five numbered distinctions identify real differences.

Additional findings:

1. Saying that the earlier plus sign claims no product is compatible with subsequently choosing a product. The earlier statement does not prohibit a product.
2. The distinction in paragraph (2) between factorwise quotients, \(G\)-equivariance and bare-manifold products is mathematically correct in version 0.3.
3. The three-dimensional space in N18b is the multiplicity space, or its conjugate when parametrizing the coefficients linearly. The full space of wave functions displayed there has complex dimension \(18\). Three and eighteen count different objects.
4. The identification of the multiplicities with flavour is an additional interpretation. It does not follow from \(\dim W=3\).
5. The attribution of electric charge, spin and colour to the three factors is a naming premise. The group mathematics alone does not establish that attribution.
6. The winding formulas use opposite signs in different contexts. The inverse \(g^{-1}\) in the matrix coefficient produces \(u^{-n}\) from the representation factor \(u^n\). Thus those two signs are mathematically compatible.
7. N27b correctly establishes the existence of functions at every integer winding. It does not establish the complete set of allowable spin and colour labels at every winding.

---

# 2. The author's decision of 18 December

## N3a — MODEL PREMISE

**1. WELL FORMED?** YES.

**2. TRUE?** Not applicable. It explicitly takes the product and the quotient as the geometry.

**3. M SAYS MORE.** The selected option states dimensions and roles. N3a additionally specifies the underlying sets, their quotient and their global product.

**4. UNCARried PROSE.** The assignment of attributes, their being carried without coordinates, and the decision's historical provenance.

## N3b — MATHEMATICS

**1. WELL FORMED?** YES. The chart premise, positive integer \(d\), bijection \(b\), coordinate map \(\kappa\), transposition \(\sigma\), and distinct points \(p,q\) are sufficient. A ball has positive radius under the usual definition.

**2. TRUE.**

The product dimension is

\[
4+12=16.
\]

For every finite positive integer \(d\),

\[
|\mathbb R^4|=|\mathbb R|=|\mathbb R^d|,
\]

so the transported manifold construction exists and gives

\[
\dim(E\times G/H)=d+12.
\]

For \(d\ne4\), invariance of dimension excludes the original four coordinate functions as a \(d\)-dimensional chart.

The new \(d=4\) proof is valid. With \(b=\sigma\circ\kappa\),

\[
\kappa=\sigma\circ b
\]

and

\[
\kappa^{-1}(U)=b^{-1}(\sigma(U)).
\]

For \(0<r<|p-q|/2\) and \(x\in U=B(p,r)\),

\[
|x-q|\ge |p-q|-|x-p|>|p-q|-r>r.
\]

Thus \(q\) is an isolated point of

\[
\sigma(U)=(U\setminus\{p\})\cup\{q\},
\]

which is not open in \(\mathbb R^4\). Therefore \(\kappa\) is discontinuous in the transported topology.

The general statement and the exceptional dimension have both been covered.

**3. M SAYS MORE.** It establishes the conditional dimension and demonstrates the dependence of that result on additional structure.

**4. UNCARried PROSE.** The physical assignment of the dimensions and the historical report of the decision.

### DIFFERENCE under S3

**Correct.** The separation of the author's recorded selection from the wording of the option is appropriate.

Additional findings:

- The option does not specify a covering group, a subgroup, a global product, a smooth structure or a particular identification of the tangent directions. Those ingredients come from other premises.
- The claim about the Lean implementation requires the unavailable source. The displayed abbreviation alone specifies a type. It does not reproduce every structure used with that type.
- The choice of sixteen dimensions does not by itself determine a metric, wave type or coordinate atlas.

---

# 3. The events and the number of arguments

## N4a — DEFINITION

**1. WELL FORMED?** The formula \(s=ct\) is well formed. Its use as a coordinate requires \(c\ne0\), supplied elsewhere. Its interpretation as a length requires the stated dimensional assignments to \(c\) and \(t\).

**2. TRUE?** Not applicable. Multiplication of a speed by a time gives a length under those unit assignments.

**3. AGREES.** It gives the displayed event tuple and conversion.

**4. UNCARried PROSE.** The identification of an actual clock, the calibration of that clock and the use of metres for the three spatial coordinates.

## N4b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

For \(c\ne0\),

\[
f_c(x,y,z,t)=(x,y,z,ct),
\]

\[
f_c^{-1}(x,y,z,s)=(x,y,z,s/c).
\]

Both composites are exactly the identity.

For \(c=0\), every pair with identical spatial coordinates and distinct times has the same image.

A concrete instance is

\[
f_0(0,0,0,0)=f_0(0,0,0,1)=(0,0,0,0).
\]

Its image is the hyperplane \(s=0\), so it is also not onto.

The stronger mathematical statement is that \(f_c\) is a linear diffeomorphism for every \(c\ne0\) with the usual differentiable structures.

**3. M SAYS MORE.** It establishes invertibility for all nonzero real factors, including negative ones, and identifies the singular case.

**4. UNCARried PROSE.** Physical identification of the speed and the clock.

## N4c — DEFINITION

**1. WELL FORMED?** As an identification of symbols, yes. The register's A6 and its mathematical specification of \(C\) are unavailable. No numerical magnitude or explicit nonzero condition for \(C\) is established in this item.

**2. TRUE?** Not applicable.

**3. M SAYS LESS.** It identifies \(c\) with a referenced \(C\) without supplying the referenced definition.

**4. UNCARried PROSE.** The identification of \(C\) as the speed of light depends on the unavailable source.

### DIFFERENCE under S4

**Correct.**

The missing additional distinction is that the fixed-order scaling in N4b has determinant \(c\), while the full change from the object-file ordering to the site's ordering has determinant \(-c\).

---

## N5a — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

\[
\dim U(1)=1,
\]

\[
\dim SU(2)=2^2-1=3,
\]

\[
\dim SU(3)=3^2-1=8.
\]

Thus

\[
1+3+8=12=\dim G=\dim G/H.
\]

N6a establishes the group dimensions and N9f establishes dimension preservation.

**3. AGREES.** It carries the internal dimension count.

**4. UNCARried PROSE.** The event tuple, the fixed-place interpretation, the wave and the global meaning of its arguments.

## N5b — MATHEMATICS

**1. WELL FORMED?** YES under the ordinary fixed-dimensional manifold convention used throughout the document.

**2. TRUE.**

For dimensions \(a,b\), product charts have values in open subsets of \(\mathbb R^{a+b}\). Their transition functions are products of smooth transition functions.

The example

\[
(x,y)\mapsto(x+y,y)
\]

has inverse

\[
(u,v)\mapsto(u-v,v).
\]

Its first component depends on both variables, so it is not a product of individual charts.

The printed counts are correct.

| Quantity | Document | Recalculation |
|---|---:|---:|
| Event dimension | 4 | \(1+3=4\) |
| Internal dimension | 12 | \(1+3+8=12\) |
| Full dimension | 16 | \(4+12=16\) |
| Fixed-place dimension | 13 | \(0+1+12=13\) |

The general product calculation holds for arbitrary manifold dimensions in the stated setting.

**3. AGREES.** It establishes both the fixed-place and full dimensions.

**4. UNCARried PROSE.** That a particular wave uses the whole domain is a separate definition in N16a.

## N5c — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The compact-open argument is valid. Compactness implies closedness in Euclidean space. A nonempty subset that is both open and closed in connected \(\mathbb R^{12}\) must be all of \(\mathbb R^{12}\), which is not compact.

The stronger application of invariance of domain is also valid. Each restriction to a chart produces an open image. Their union is open.

The cardinality statement follows from a nonempty chart giving the lower bound and the surjection \(G\to G/H\) giving the upper bound:

\[
|\mathbb R|
\le |G/H|
\le |G|
=|\mathbb R|.
\]

Thus a bijection to \(\mathbb R^{12}\) exists, and every such bijection fails continuity.

The representative count is exactly nine by N9d–N9e.

The same obstruction applies to every nonempty compact boundaryless manifold of positive dimension \(d\) mapped continuously and injectively into \(\mathbb R^d\).

**3. M SAYS MORE.** It establishes a global obstruction absent from the sentence.

**4. UNCARried PROSE.** No global continuous system of twelve independent real labels is supplied or possible under these hypotheses.

### DIFFERENCE under S5

**Correct, with one precision point.**

- Sixteen is the dimension of the domain. It need not be the number of globally valid real coordinates.
- The count \(13\) has two different decompositions in the quoted material:

\[
12+1=13,\qquad 4+9=13.
\]

These counts agree numerically and describe different spaces.

- A global labelling by twelve real numbers can be discontinuous. A continuous map from twelve real parameters onto the manifold is a different question from a continuous injective labelling of the manifold. N5c excludes the latter.
- The supersession of the earlier interpretation depends on the recorded decision.

---

## N6a — MATHEMATICS

**1. WELL FORMED?** YES. The proof uses the ordinary matrix manifold structure and the cited closed-subgroup theorem.

**2. TRUE.**

For \(X^\dagger=-X\), the diagonal supplies \(n\) real entries. The strict upper triangle supplies

\[
\frac{n(n-1)}2
\]

complex entries, equivalent to \(n(n-1)\) real entries. Thus

\[
n+n(n-1)=n^2.
\]

The trace condition removes exactly one real dimension. It is genuinely nonzero as a linear functional, as witnessed by \(X=iI_n\).

The complete calculation is

| \(n\) | Diagonal before trace | Off diagonal | Trace restriction | Result |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 | 0 |
| 2 | 2 | 2 | 1 | 3 |
| 3 | 3 | 6 | 1 | 8 |
| General | \(n\) | \(n(n-1)\) | 1 | \(n^2-1\) |

For \(SU(3)\),

\[
3-1=2,\qquad 3(3-1)=6,\qquad 2+6=8.
\]

For \(U(1)\), the tangent space at \(1\) is \(i\mathbb R\), of dimension one.

The second check is valid:

\[
A=
\begin{pmatrix}
a&-\bar b\\
b&\bar a
\end{pmatrix},
\qquad
A^\dagger A=(|a|^2+|b|^2)I_2,
\]

\[
\det A=|a|^2+|b|^2.
\]

The inverse is extraction of the first column. Both maps are smooth. The argument therefore establishes the stronger diffeomorphism with \(S^3\).

**3. M SAYS LESS.** It carries the real-direction column and supplies a general dimension theorem. It does not establish the table's amplitude claims.

**4. UNCARried PROSE.** “1 per winding,” “2 per fixed right index,” and “3 in a triplet,” as assertions about the selected waves.

### DIFFERENCE under S6

**Correct.**

The amplitude counts are consistent with the indicated defining representations:

\[
\dim_\mathbb C\mathbb C=1,\qquad
\dim_\mathbb C\mathbb C^2=2,\qquad
\dim_\mathbb C\mathbb C^3=3.
\]

N18b subsequently gives

\[
2\cdot3=6,\qquad 3\cdot6=18.
\]

These calculations do not independently establish which harmonics the unavailable source selected.

---

# 4. The internal space \(G/H\)

## N7 — MODEL PREMISE

**1. WELL FORMED?** YES.

**2. TRUE?** Not applicable.

**3. M SAYS LESS.** It supplies the domain without the matter profile. It additionally takes a global product as a premise.

**4. UNCARried PROSE.** “Puts a matter profile” is supplied only later through the wave definitions.

### DIFFERENCE under S7

**Correct.** All three distinctions stand.

One further distinction is that specifying identical or isomorphic fibres does not by itself specify a global trivialization of a family of fibres. The product in N7 supplies that additional structure explicitly.

---

## S8 — cross-reference check

S8 has no separate N8 item.

The claims are carried by N9c–N9f and N11c–N11d. The factor support and the dimension calculation are independently verified below.

### DIFFERENCE under S8

**Correct.** The dimension follows from the group dimensions and the finite free action. The mere number of generators does not produce the dimension.

---

## N9a — DEFINITION

**1. WELL FORMED?** YES, with the subgroup membership verified in N9b.

**2. TRUE?** Not applicable to the definition. Its embedded verification of equivalence is valid.

Reflexivity uses \(e\in H\). Symmetry uses \(h^{-1}\in H\). Transitivity uses \(hh'\in H\).

**3. AGREES.** It implements precisely the right identification in S9.

**4. UNCARried PROSE.** The order, commutation, endpoint count and dimension require the subsequent results.

## N9b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

\[
\det\Delta=\zeta\zeta^{-1}=1,
\]

\[
\det(\zeta I_3)=\zeta^3=1,
\]

\[
\Delta^\dagger\Delta=I_2,\qquad
(\zeta I_3)^\dagger(\zeta I_3)=I_3.
\]

Both generators belong to \(G\).

**3. M SAYS MORE.** It explicitly proves membership, which S9 uses implicitly.

**4. UNCARried PROSE.** All remaining claims concerning the group generated by these elements.

## N9c — MATHEMATICS

**1. WELL FORMED?** YES, for all integers \(a,b\).

**2. TRUE.**

Direct multiplication gives

\[
h_1h_2=h_2h_1=(\Delta,\zeta^2I_3,\zeta).
\]

For all integers,

\[
h_1^ah_2^b
=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
\]

The formula also holds for negative powers because each factor is invertible.

\[
h_1^3=(I_2,I_3,1)=h_2^3.
\]

Neither generator is the identity. Since three is prime, both have exact order three.

**3. M SAYS MORE.** It provides the complete integer-power formula.

**4. UNCARried PROSE.** The distinctness and exact count of all representatives require N9d–N9e.

## N9d — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The commutation of the two generators makes their generated subgroup commutative, even though \(G\) itself is not commutative.

The complete enumeration follows. Entries in the middle three columns are exponents modulo three.

| \((a,b)\) | Spin \(a\) | Colour \(a+b\) | Electric \(b\) | Element |
|---|---:|---:|---:|---|
| \((0,0)\) | 0 | 0 | 0 | \(e\) |
| \((1,0)\) | 1 | 1 | 0 | \(h_1\) |
| \((2,0)\) | 2 | 2 | 0 | \(h_1^2\) |
| \((0,1)\) | 0 | 1 | 1 | \(h_2\) |
| \((0,2)\) | 0 | 2 | 2 | \(h_2^2\) |
| \((1,1)\) | 1 | 2 | 1 | \(h_1h_2\) |
| \((1,2)\) | 1 | 0 | 2 | \(h_1h_2^2\) |
| \((2,1)\) | 2 | 0 | 1 | \(h_1^2h_2\) |
| \((2,2)\) | 2 | 1 | 2 | \(h_1^2h_2^2\) |

The spin and electric columns uniquely recover \((a,b)\). Addition of pairs modulo three agrees with multiplication.

\[
|H|=3\cdot3=9,\qquad
H\cong(\mathbb Z/3\mathbb Z)^2.
\]

The calculation is exhaustive.

**3. M SAYS MORE.** The isomorphism and the full multiplication description go beyond the sentence.

**4. UNCARried PROSE.** The quotient's manifold structure and dimension.

## N9e — MATHEMATICS

**1. WELL FORMED?** YES. “Without fixed points” is used in the standard free-action sense for nonidentity elements.

**2. TRUE.**

For any \(g\in G\),

\[
gh=gh'\implies h=h'.
\]

Thus \(h\mapsto gh\) is a bijection from \(H\) to the fibre over \(\pi(g)\). Every fibre has nine elements.

The endpoint interpretation also uses existence of paths reaching the representatives, established in N9g and explicitly in N11c.

**3. AGREES.** It proves the representative count.

**4. UNCARried PROSE.** The existence of the actual trips reaching the nine endpoints is not proved within N9e alone.

## N9f — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The neighbourhood can be chosen inside a chart neighbourhood of \(e\). The finite set \(H\setminus\{e\}\) is closed, and continuity of \((a,b)\mapsto a^{-1}b\) gives the required \(U\).

For overlapping sheets,

\[
guh=gu'h'
\implies
u'^{-1}u=h'h^{-1}\in U^{-1}U\cap H=\{e\}.
\]

Hence \(h=h'\) and \(u=u'\).

For open \(V\),

\[
\pi^{-1}(\pi(V))=\bigcup_{h\in H}Vh
\]

is open, so \(\pi\) is open. The nine sheets are disjoint and each projects homeomorphically onto the same neighbourhood.

The chart transitions are locally given by right multiplication by a fixed group element. The finite free smooth action satisfies the cited manifold quotient theorem.

\[
\dim G/H=3+8+1=12.
\]

The construction works generally for finite subgroups acting by right translation on a Lie group.

**3. M SAYS MORE.** It establishes the explicit covering structure and smooth local identifications.

**4. UNCARried PROSE.** None concerning smoothness and dimension.

## N9g — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

Bounded entries and closed defining equations give compactness.

For the connectivity argument, write

\[
\sum_{j=1}^{n}\theta_j=2\pi m,\qquad m\in\mathbb Z.
\]

Replacing \(\theta_1\) by \(\theta_1-2\pi m\) preserves its exponential and gives zero total angle. The displayed path then has determinant

\[
\exp\left(it\sum_j\theta_j\right)=1
\]

for every \(t\).

The product \(G\) is path-connected, and its continuous image \(G/H\) is compact and path-connected.

**3. M SAYS MORE.** Compactness and path-connectedness extend S9. Path-connectedness strengthens S10's connectedness.

**4. UNCARried PROSE.** None concerning these properties.

## N9h — MATHEMATICS

**1. WELL FORMED?** YES. The quotient notation denotes coset spaces, with no normality requirement.

**2. TRUE.**

### The nonproduct subgroup

The alleged product decomposition would include

\[
(\Delta,I_3,1).
\]

The spin and electric factors force

\[
a\equiv1,\qquad b\equiv0\pmod3.
\]

The colour factor must then be \(\zeta I_3\), a contradiction.

### Part (a)

The fibre through the identity of a factorwise quotient map is precisely

\[
H_S\times H_C\times H_U.
\]

It cannot equal \(H\). The conclusion follows without any topological hypotheses on those subgroups.

### Part (b)

The stabilizer of \(\pi(e)\) is \(H\).

The stabilizer of a point in the proposed product is

\[
S_0H_SS_0^{-1}\times
U_0H_CU_0^{-1}\times H_U.
\]

An injective equivariant map preserves stabilizers exactly. This proves the stronger statement that even an equivariant injection into such a product is excluded. Surjectivity is unnecessary.

### Part (c)

All displayed construction steps check.

\[
\operatorname{diag}(\Delta,1)
\operatorname{diag}(1,\Delta^{-1})
=
\operatorname{diag}(\zeta,\zeta^{-2},\zeta)
=\zeta I_3.
\]

Consequently,

\[
\Lambda(S\Delta^a)=\zeta^a\Lambda(S).
\]

Also,

\[
\det\Theta(u)=u^{-1}u^{-1}u^2=1,
\]

\[
\Theta(\zeta^bu)=\zeta^{-b}\Theta(u).
\]

For the complete nine-element action, the middle entry acquires multiplier

\[
\zeta^{a+b}\zeta^{-a}\zeta^{-b}=1.
\]

The last entry acquires multiplier

\[
\zeta^{3b}=1.
\]

Thus the map descends for all nine representatives.

For the inverse, changing \(S\) and \(u\) gives

\[
V\Theta(\zeta^bu)^{-1}\Lambda(S\Delta^a)
=\zeta^{a+b}V\Theta(u)^{-1}\Lambda(S).
\]

This is precisely the representative change in N9c.

The two composite middle entries reduce to

\[
U\Lambda(S)^{-1}\Theta(u)\Theta(u)^{-1}\Lambda(S)=U
\]

and

\[
V\Theta(u)^{-1}\Lambda(S)\Lambda(S)^{-1}\Theta(u)=V.
\]

Smooth local representatives and smooth local cube roots exist. In particular, the circle cubing map has nonzero derivative in angular coordinates.

Therefore the claimed diffeomorphism is valid.

**3. M SAYS MORE.** It distinguishes three different questions about the quotient and proves all three answers.

**4. UNCARried PROSE.** None concerning the stated group and manifold conclusions.

## N9i — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The left action is well defined because left and right multiplication commute as maps:

\[
L_kR_h(g)=kgh=R_hL_k(g).
\]

The action law and transitivity follow from group multiplication.

For

\[
J=i\sigma_2=
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\]

\[
J^\dagger J=I_2,\qquad \det J=1,
\]

\[
J\Delta J^{-1}=\Delta^{-1}.
\]

The conjugated element has exponents constrained by \(a=2,b=0\). Its colour exponent would have to be two. Its actual colour exponent is one.

Hence \(H\) is not normal.

The natural coset multiplication therefore fails to give a quotient group.

**3. M SAYS MORE.** Transitivity and nonnormality go beyond S9 and S10.

**4. UNCARried PROSE.** None concerning the surviving left action.

### DIFFERENCE under S9

**Correct, with two additions.**

- The nine representatives determine exponents modulo three. They do not recover unrestricted integer winding counts.
- The role of an actual lifted endpoint also depends on a chosen starting representative. The relative endpoint element is independent of that choice by N11b.

The printed assertion concerning the colour exponent is correct:

\[
\zeta^{a+b}
\]

has exactly three possible values, each furnished by three of the nine pairs.

### DIFFERENCE under S10

**Correct.**

The extra results are path-connectedness, transitivity and nonnormality. The nine-sheeted covering and the detailed smooth construction are further mathematical content.

---

# 5. Closed paths through more than one factor

## N11a — DEFINITIONS

**1. WELL FORMED?** YES. The meaning of a return is justified by N11b, including representative independence.

**2. TRUE?** Not applicable.

**3. M SAYS MORE.** It supplies precise tests for movement and return that the prose leaves informal.

**4. UNCARried PROSE.** Trip composition, repetition and any common temporal period.

## N11b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The covering lifting theorem gives precisely one lift from the chosen initial point.

If its endpoint is \(gh\), the lift commencing at \(gh'\) is \(\widetilde c\,h'\), with endpoint

\[
ghh'=gh'h=(gh')h.
\]

The commutativity of \(H\) is essential to the unchanged return element.

For a general noncommutative subgroup the corresponding return would be

\[
(h')^{-1}hh'.
\]

Part (iii) follows by direct projection and uniqueness.

For part (iv), right multiplication by a fixed group element is injective on each factor. It preserves exactly whether a path is constant.

All four parts are established.

**3. M SAYS MORE.** The existence, uniqueness and representative independence assertions extend the trip examples.

**4. UNCARried PROSE.** The common temporal period is outside these results.

## N11c — MATHEMATICS

**1. WELL FORMED?** YES. Integer remainders lie in \(\{0,1,2\}\), including for negative exponents.

**2. TRUE.**

For the spin path,

\[
\det\gamma_S(t)
=e^{2\pi ir_St/3}e^{-2\pi ir_St/3}=1.
\]

For the colour path,

\[
\det\gamma_C(t)
=e^{2\pi ir_Ct/3}e^{2\pi ir_Ct/3}e^{-4\pi ir_Ct/3}=1.
\]

For the electric path,

\[
|\gamma_U(t)|=1,\qquad
\det\gamma_U(t)=e^{2\pi ir_Ut/3}.
\]

The last determinant need not equal one. The version 0.2 correction is correct.

At the other endpoint,

\[
e^{-4\pi ir_C/3}
=e^{2\pi ir_C/3}e^{-2\pi ir_C}
=\zeta^{r_C}.
\]

All factors are constant exactly for zero remainder.

The four particular calculations are

| Return | Recalculated element | Required factors |
|---|---|---|
| \(h_1\) | \((\Delta,\zeta I_3,1)\) | Spin, colour |
| \(h_2\) | \((I_2,\zeta I_3,\zeta)\) | Colour, electric |
| \(h_1h_2^{-1}=h_1h_2^2\) | \((\Delta,I_3,\zeta^2)\) | Spin, electric |
| \(h_1h_2\) | \((\Delta,\zeta^2 I_3,\zeta)\) | All three |

The general proof establishes both necessity and existence with exactly the necessary factors.

**3. M SAYS MORE.** It proves universal lower bounds on movement and constructs paths attaining them.

**4. UNCARried PROSE.** Repetition and temporal periods.

## N11d — MATHEMATICS

**1. WELL FORMED?** YES. Movement of a projected path is understood through its lifts, whose factor constancy is representative-independent.

**2. TRUE.**

The complete group table from N9d gives

| Required support | Number printed | Recalculation |
|---|---:|---:|
| Spin and colour | 2 | 2 |
| Colour and electric | 2 | 2 |
| Spin and electric | 2 | 2 |
| All three | 2 | 2 |
| Exactly one | 0 | 0 |
| Total nonidentity | 8 | \(2+2+2+2=8\) |

The count agrees with

\[
|H|-1=9-1=8.
\]

The version 0.3 loop argument also checks.

If an original lift factor is constant \(a\) and \(\ell\) is nonconstant with \(\ell(0)=\ell(1)=e\), then \(a\ell(t)\) is nonconstant with both endpoints equal to \(a\).

If the original factor is \(aL(t)\), multiplying by \(L(t)^{-1}\) gives the constant \(a\).

For the nonidentity-based spin loop,

\[
[J^{-1}\Delta J,\zeta I_3,1]
=(\Delta^{-1},\zeta I_3,1)\notin H,
\]

where the brackets here indicate the ordered factors. This is exactly the nonmembership calculation of N9i.

Finally,

\[
t\mapsto \pi(g(I_2,I_3,e^{2\pi it}))
\]

has return \(e\) and moves in the electric factor alone.

The modified lift generally projects to a different closed path. It retains the original return under the stated endpoint conditions.

**3. M SAYS MORE.** It gives the exhaustive classification and distinguishes necessary movement from actual movement.

**4. UNCARried PROSE.** No statement concerning temporal periodicity follows.

## N11e — MATHEMATICS

**1. WELL FORMED?** YES. Repetition uses nonnegative integer counts. The group power criterion extends to all integer exponents.

**2. TRUE.**

The two successive lifted endpoints are

\[
gk_1,\qquad gk_1k_2.
\]

Induction gives the return \(k^m\).

In exponent coordinates,

\[
k^m=h_1^{ma}h_2^{mb}.
\]

Thus \(k^3=e\). For \(k\ne e\), at least one of \(a,b\) is nonzero modulo three, and

\[
k^m=e\iff 3\mid m.
\]

For zero repetitions the empty product is \(e\).

The generator test is valid for every complex vector space. Scalar multiplication satisfies

\[
\chi(h_i)\chi(k)F(g)=\chi(kh_i)F(g).
\]

Every element has a positive-word expression because

\[
h_i^{-1}=h_i^2.
\]

The induction therefore covers the whole group.

**3. M SAYS MORE.** It gives the complete repetition criterion, return multiplication law and an exact class of generator tests.

**4. UNCARried PROSE.** No relation to a temporal period is established.

### DIFFERENCE under S11

**Correct in its five main findings.**

Additional findings:

- “Checking the generators suffices” needs a specified property. N11e proves it for the displayed transformation law and group returns. It does not establish an unrestricted principle for arbitrary tests.
- A return of \(e\) establishes closure of the lift. It does not establish that the lifted loop is constant or contractible.
- The path parameter is a parameter in \([0,1]\). No clock or elapsed-time function is attached to it.
- Repetition leaves the dimension unchanged because the domain is unchanged. This does not require the order-three calculation.
- The count of three repetitions concerns returns. It is not a count of possible paths.

---

## N12 — MATHEMATICS

**1. WELL FORMED?** YES, including the empty sequence of legs.

**2. TRUE.**

For every positive integer \(m\),

\[
\begin{aligned}
d_1\cdots d_m
&=(g_0^{-1}g_1)(g_1^{-1}g_2)\cdots(g_{m-1}^{-1}g_m)\\
&=g_0^{-1}g_m\\
&=g^{-1}gh=h.
\end{aligned}
\]

For \(m=0\),

\[
g_0=gh=g,
\]

so \(h=e\), equal to the empty product.

The order assertion can be checked within this exact setting. Take

\[
d_1=(J,I_3,1),\qquad d_2=d_1^{-1}h_1.
\]

Then

\[
d_1d_2=h_1,
\]

whereas

\[
d_2d_1=(\Delta^{-1},\zeta I_3,1)\notin H.
\]

These displacements can be realized by successive paths in connected \(G\). Two legs already suffice to demonstrate the importance of order.

**3. AGREES.** The central equality is exactly the displayed sentence, using \(h=h_1^rh_2^p\).

**4. UNCARried PROSE.** None concerning the ordered product.

### DIFFERENCE under S12

“None” is correct for the central equality. The mathematics additionally covers the empty product and supplies the reason ordering matters.

---

# 6. The metric on \(G/H\)

## N13a — DEFINITION

**1. WELL FORMED?** YES. The normalized bases and three strictly positive lengths determine a positive quadratic form. Polarization determines its associated symmetric bilinear form.

**2. TRUE?** Not applicable to the definition. Its supporting calculations are correct.

For Hermitian traceless matrices,

\[
2\operatorname{tr}(A^2)>0\quad(A\ne0).
\]

The spaces have respective dimensions \(3\) and \(8\), so the displayed orthonormal systems are bases.

For the conventional matrices,

\[
2\operatorname{tr}\left(\frac{\sigma_j}{2}\frac{\sigma_k}{2}\right)
=\delta_{jk},
\]

\[
2\operatorname{tr}\left(\frac{\lambda_a}{2}\frac{\lambda_b}{2}\right)
=\delta_{ab}.
\]

The generator \(i\) corresponds to the usual circle parameter.

**3. M SAYS SOMETHING ELSE.** It agrees with the spin, colour and orthogonality prescriptions. It excludes the electric factor from the literal universal trace normalization in S14.

**4. UNCARried PROSE.** S14's application of the trace normalization “in each defining representation” is not implemented for \(U(1)\).

The claim about the coefficient of the electric harmonic additionally requires a specified wave operator. It does not follow from the naming of \(B\) alone.

## N13b — MATHEMATICS

**1. WELL FORMED?** YES, with the ordinary Riemannian conventions for tangent norms, curve lengths and distance defined by infimum.

**2. TRUE.**

### Part (i)

For the spin factor,

\[
\begin{aligned}
\operatorname{tr}(Y_S^2)
&=-\sum_{j,k}s_js_k\operatorname{tr}(T_jT_k)\\
&=-\frac12\sum_j s_j^2.
\end{aligned}
\]

The same calculation applies to the colour factor, yielding the stated formula.

### Part (ii)

For \(\gamma(t)=g\exp(tY)\),

\[
\gamma(t)^{-1}\dot\gamma(t)=Y.
\]

Hence the speed is constant and the length for a signed parameter interval is

\[
|\theta|\sqrt{B(Y,Y)}.
\]

For the three normalized generator types the answers are precisely

\[
R_S|\theta|,\qquad R_C|\theta|,\qquad R_E|\theta|.
\]

These are path lengths. The paths need not minimize the distance between their endpoints.

### Part (iii)

Polarization of the displayed quadratic form gives no cross-factor terms.

### Part (iv)

Under right multiplication by \(k\),

\[
(gk)^{-1}(vk)=k^{-1}(g^{-1}v)k.
\]

Conjugation preserves the trace of the square. Its electric component is unchanged. Right translation is therefore an isometry for this particular metric.

The quotient metric is well defined, and \(\pi\) is a local isometry.

For the new distance assertion, all lifted endpoint possibilities are exactly \(bh\), with \(h\in H\). Consequently,

\[
d_{G/H}(\pi(a),\pi(b))
=
\min_{h\in H}d_G(a,bh).
\]

The proof's use of the infimum is valid since the set of nine possible endpoints is finite. The path-lifting theorem cited in N11b applies to open paths as well as closed paths, although N11b(i) itself is worded for closed paths.

A direct strict inequality occurs for \(b=ah_1\):

\[
d_{G/H}(\pi(a),\pi(ah_1))=0
<
d_G(a,ah_1).
\]

The positive distance on the right follows because \(h_1\ne e\).

The distance formula requires no assertion about attainment of individual curve-length infima. If “least length” is also read as claiming an actual minimizing curve, that additional fact follows here from compactness and the existence of minimizing geodesics on connected complete Riemannian manifolds. The printed proof uses the infimum formulation.

**3. M SAYS MORE.** It establishes basis independence, the descended metric, preservation of lengths and the exact quotient-distance formula.

**4. UNCARried PROSE.** The universal electric normalization issue in S14 remains separate.

---

## N15a — MATHEMATICS

**1. WELL FORMED?** YES. The positive symmetric forms, adjoint action and decomposition \(P\oplus Q\) are defined.

**2. TRUE.**

### Part (i)

The descent condition is exactly

\[
B'(\operatorname{Ad}(h^{-1})Y,\operatorname{Ad}(h^{-1})Y)
=B'(Y,Y).
\]

Inversion permutes \(H\), so this is equivalent to the stated condition.

Transitivity determines an invariant metric from its value at \(\pi(e)\). The stabilizer acts there through \(\operatorname{Ad}(H)\), as shown by the displayed exponential identity.

The v0.3 distinction between a length and its square is correct.

### Part (ii)

For

\[
Y_S=\begin{pmatrix}ix&w\\-\bar w&-ix\end{pmatrix},
\]

direct conjugation gives

\[
\Delta Y_S\Delta^{-1}=
\begin{pmatrix}
ix&\zeta^2w\\
-\overline{\zeta^2w}&-ix
\end{pmatrix}.
\]

Thus the off-diagonal spin plane undergoes the rotation

\[
\frac{4\pi}{3}\equiv-\frac{2\pi}{3}\pmod{2\pi}.
\]

This is one third of a turn up to orientation.

The remaining dimension is

\[
1+8+1=10.
\]

For a symmetric matrix

\[
M=\begin{pmatrix}a&b\\b&d\end{pmatrix},
\quad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

\[
MJ=\begin{pmatrix}b&-a\\d&-b\end{pmatrix},
\quad
JM=\begin{pmatrix}-b&-d\\a&b\end{pmatrix}.
\]

Equality forces

\[
b=0,\qquad a=d.
\]

Positivity gives \(a>0\).

The eigenvalues of \(R-I\) are \(\zeta^2-1\) and \(\zeta-1\), with product

\[
(\zeta^2-1)(\zeta-1)=3.
\]

Thus \(R-I\) is invertible and every mixed \(P,Q\) entry vanishes.

The independent-entry calculation is

| Quantity | Document | Recalculation |
|---|---:|---:|
| Dimensions in \(P\) | 2 | 2 |
| Dimensions in \(Q\) | 10 | \(12-2=10\) |
| Symmetric entries in \(Q\) | 55 | \(10+10\cdot9/2=55\) |
| Independent entries in \(P\) | 1 | 1 |
| Total | 56 | \(1+55=56\) |

Positive definiteness restricts these parameters to an open subset. It does not reduce the parameter dimension.

### Part (iii)

For \(x=0\),

\[
Y_S^2=-|w|^2I_2,
\]

so

\[
-2R_S^2\operatorname{tr}(Y_S^2)=4R_S^2|w|^2.
\]

The factor four is correct.

The three-parameter orthogonal metric is contained in the 56-parameter family.

**3. AGREES.** It establishes the stated invariant-metric classification and supplies its exact invariance group.

**4. UNCARried PROSE.** None concerning the classification with the identified meaning of invariant.

---

## N15b — MATHEMATICS

**1. WELL FORMED?** YES. The version 0.3 specification of the normalized generator coefficients resolves the normalization needed for \(Y^TY\). The attribution of the numbers to the article cannot be checked independently.

**2. TRUE.**

### Membership and positivity

The spin component of \(Y\) is zero. The rank-one term therefore acts entirely within the ten-dimensional fixed block.

The matrix is positive definite when \(\alpha>0\):

\[
x^TMx=\alpha\|x\|^2+(Y^Tx)^2>0
\]

for all nonzero \(x\).

For the supplied nonzero \(Y\), the eigenvalues are

\[
\alpha\quad\text{with multiplicity }11,
\qquad
\alpha+Y^TY\quad\text{with multiplicity }1.
\]

For \(\alpha\le0\), choose a nonzero \(x\perp Y\). Then \(x^TMx\le0\), confirming the printed qualification.

The supplied value is exactly

\[
\alpha=\frac{12}{73}>0.
\]

### Inverse

Write \(s=Y^TY\). Then

\[
(YY^T)^2=sYY^T.
\]

Multiplying the proposed inverse gives the coefficient of \(YY^T\)

\[
\frac1\alpha-\frac1{\alpha+s}
-\frac{s}{\alpha(\alpha+s)}
=\frac{\alpha+s-\alpha-s}{\alpha(\alpha+s)}
=0.
\]

Thus the displayed inverse is exact.

### Numerical recomputation

| Quantity | Document | Independent calculation |
|---|---:|---:|
| \(506^2\) | Implicit | \(256036\) |
| \(p^2\) | \(506^2-1\) | \(256035\) |
| \(140098^2\) | Implicit | \(19627449604\) |
| \(q^2\) | \(140098^2-1\) | \(19627449603\) |
| \(p^2+q^2\) | \(19627705638\) | \(19627705638\) |
| \(p^2q^2\) | \(5025314059104105\) | \(5025314059104105\) |
| \(49(p^2+q^2)\) | \(961757576262\) | \(961757576262\) |

Therefore,

\[
p=\sqrt{256035},\qquad
q=\sqrt{19627449603},
\]

\[
m=\frac{\sqrt{256035}+\sqrt{19627449603}}3>0.
\]

The colour matrix is

\[
D=\operatorname{diag}\left(
-\frac{p+q}{3},
\frac{2p-q}{3},
\frac{2q-p}{3}
\right).
\]

Its trace is exactly zero. It is nonzero since \(0,p,q\) are not equal.

In the normalized diagonal Gell-Mann basis the two nonzero generator coefficients are

\[
d_3=-p,\qquad d_8=\frac{p-2q}{\sqrt3}.
\]

Consequently,

\[
\begin{aligned}
Y^TY
&=p^2+\frac{(p-2q)^2}{3}+\frac{(p+q)^2}{36}\\
&=\frac{49p^2+49q^2-46pq}{36}\\
&=\frac{961757576262-46\sqrt{5025314059104105}}{36}.
\end{aligned}
\]

This independently confirms the full printed radical.

The alternative calculation also agrees:

\[
\operatorname{tr}(D^2)=p^2+q^2-3m^2,
\]

\[
2\operatorname{tr}(D^2)+\frac{m^2}{4}
=2(p^2+q^2)-\frac{23m^2}{4}.
\]

### Exact integer bounds

Let

\[
A=70889449,\qquad P=5025314059104105.
\]

Direct integer arithmetic gives

\[
A^2=5025313979523601,
\]

\[
P-A^2=79580504.
\]

Moreover,

\[
25(79580504)=1989512600
<
30A+9=2126683479.
\]

Hence

\[
A<\sqrt P<A+\frac35.
\]

The required comparison follows from

\[
46A=3260914654
\]

and

\[
961757576262-36(26624907266)
=3260914686.
\]

Indeed the stronger exact bounds are

\[
26624907266+\frac{11}{90}
<
Y^TY
<
26624907266+\frac89.
\]

In particular:

| Document | Recalculation |
|---|---|
| \(26624907266<Y^TY<26624907267\) | \(26624907266<Y^TY<26624907267\) |

Both strict inequalities are correct.

### Cross-factor entries

Since \(d_3=-p\ne0\),

\[
M_{3,E}=-\frac{mp}{2}\ne0
\]

where \(3\) denotes the indicated colour generator.

The corresponding entry of the inverse is

\[
(M^{-1})_{3,E}
=\frac{mp}{2\alpha(\alpha+Y^TY)}\ne0.
\]

Thus both matrices join the colour and electric directions.

The previous rational tests and the reported double-precision failure are historical statements. Their particular inputs and procedures are unavailable. The exact algebra establishes the identity independently.

**3. M SAYS MORE.** It presents a specific nonorthogonal member of the invariant family, its inverse and its exact numerical properties.

**4. UNCARried PROSE.** The article's reason for selecting these particular constants is outside the supplied derivation.

---

## N15c — NOT FIXED

**1. WELL FORMED?** YES. The question selects an element of the family established in N15a.

**2. TRUE?** Not applicable. The supplied mathematics contains multiple distinct metrics and gives no selection criterion that determines one of them.

**3. M SAYS MORE.** It distinguishes calculation-specific metric choices from a globally selected geometry.

**4. UNCARried PROSE.** The reported triangle test, spectra and joint-fit conclusions have no supplied proof or numerical data.

The one-length family is the specialization

\[
R_S=R_C=R_E=R>0.
\]

Its parameter count is one, compared with three and fifty-six for the two larger families.

## N15d — NOT FIXED

**1. WELL FORMED?** YES for the question of determining the three positive lengths. The quantities \(v\), partner data, frequencies and equations needed for the quoted estimates are missing.

**2. TRUE?** Not applicable. The supplied inputs do not determine the three lengths.

The quoted numerical quantities can be converted exactly as written:

| Quoted display | Exact conversion of the displayed digits |
|---|---|
| \(10\,\mathrm{meV}\) | \(10^{-2}\,\mathrm{eV}\) |
| \(17.1\,\mathrm{\mu m/rad}\) | \(171/10^7\,\mathrm{m/rad}\) |
| \(1.16\,\mathrm{pm/rad}\) | \(116/10^{14}\,\mathrm{m/rad}\) |

The last two are explicitly approximate source values with three displayed significant digits each. Their underlying unrounded values and uncertainties are unavailable.

**3. M SAYS MORE.** It introduces hypothetical numerical estimates and their dependence on additional inputs.

**4. UNCARried PROSE.** The calculation connecting the quoted partner and electron data to the two radii, and the claimed frequency degeneracy.

### DIFFERENCE under S13–S15

**Correct in its principal conclusions.**

The electric normalization comparison in paragraph (4) checks exactly.

In the one-dimensional defining representation,

\[
2\operatorname{tr}(T^2)=1
\iff T^2=\frac12
\iff T=\pm\frac1{\sqrt2}.
\]

Choosing the positive orientation gives \(i/\sqrt2\).

If its parameter is \(a\), then

\[
\theta=\frac{a}{\sqrt2}.
\]

A length \(R_E\) per unit \(a\) gives

\[
ds^2=R_E^2\,da^2=2R_E^2\,d\theta^2.
\]

The inverse metric component is therefore \(1/(2R_E^2)\). Applying the corresponding positive circle Laplacian to \(e^{in\theta}\) gives

\[
\frac{n^2}{2R_E^2}e^{in\theta}.
\]

With generator \(i\), the result is

\[
\frac{n^2}{R_E^2}e^{in\theta}.
\]

The factor of two is correct.

Additional findings:

1. The sign of the normalized one-dimensional Hermitian generator is not fixed by the normalization equation. The two choices give the same metric.
2. The harmonic eigenvalue statements require the corresponding Laplacian. The geometry supplies its metric coefficient once the operator has been chosen.
3. The 56-parameter classification presupposes positive-definite Riemannian metrics invariant under the specified left \(G\)-action.
4. Invariance under left multiplication within \(G/H\) does not imply identical metric parameters at different events.
5. A left-invariant metric on \(G\) initially has squared lengths \(B'(g^{-1}v,g^{-1}v)\). Descent and its converse require precisely the stabilizer calculation in N15a. The version 0.3 correction preserves this distinction.

---

# 7. The wave

## N16a — DEFINITION

**1. WELL FORMED?** YES for an ordinary map with a chosen codomain \(V\). The phrase “set of its values” admits both a codomain and an actual image interpretation. N16b works with a codomain whether or not the map is onto.

This definition does not encompass every nontrivially twisted function or every one-form subsequently mentioned.

**2. TRUE?** Not applicable.

**3. AGREES.** It expresses an ordinary wave defined over the full product for every real time.

**4. UNCARried PROSE.** How its values are determined, how they depend on different events, and the interpretation of the three internal labels.

## N16b — MATHEMATICS

**1. WELL FORMED?** YES, for any set \(V\).

**2. TRUE.**

Given \(\Phi\), the pullback satisfies

\[
\widetilde\Phi(X,gh)
=\Phi(X,\pi(gh))
=\Phi(X,\pi(g)).
\]

Conversely, an invariant map defines a unique value on each equivalence class because any two representatives differ by the prescribed right action.

Surjectivity of the quotient map proves uniqueness.

The argument works for an arbitrary equivalence relation on a set, including empty sets and arbitrary codomains. The bijection between the corresponding function sets still holds when both are empty.

**3. M SAYS MORE.** It establishes existence and uniqueness of the quotient formulation.

**4. UNCARried PROSE.** No evolution or physical label interpretation follows.

## N16c — DEFINITION

**1. WELL FORMED?** YES, provided the distinction between a real-angle label, a representative of the quotient and the quotient point is maintained.

The opening wording identifies the label with the group element. The concluding calculation correctly establishes that the map from real-angle labels to group elements is many-to-one.

**2. TRUE?** Not applicable to the definition. The added classification is mathematically correct.

The representative action is

\[
(S,U,e^{i\theta})h_1^ah_2^b
=
(S\Delta^a,\zeta^{a+b}U,e^{i(\theta+2\pi b/3)}).
\]

Every real-angle label is consequently of the form

\[
\left(
\theta+\frac{2\pi b}{3}+2\pi k,\;
S\Delta^a,\;
\zeta^{a+b}U
\right),
\]

where

\[
a,b\in\{0,1,2\},\qquad k\in\mathbb Z.
\]

There are exactly nine group representatives. There are countably infinitely many real-angle labels:

\[
9|\mathbb Z|=\aleph_0.
\]

**3. M SAYS MORE.** It gives the full ambiguity of the labelling.

**4. UNCARried PROSE.** The association of the labels with the named attributes.

### DIFFERENCE under S16

**Correct.** The zero-map qualification added in version 0.3 is necessary and correct.

Further distinctions:

- A nontrivially twisted scalar cannot descend as an ordinary complex-valued function unless it vanishes.
- A scalar on the quotient and a twisted one-form on the cover are different mathematical types.
- The wording of S16 does not itself assert a transformation law, a choice of \(V\), differentiability or any evolution equation.
- The theta ambiguity is countably infinite, while the number of group representatives is exactly nine.

---

## N17a — DEFINITION

**1. WELL FORMED?** YES.

**2. TRUE?** Not applicable. For the trivial character the displayed transformation law becomes ordinary right invariance.

**3. AGREES.** It carries the twisted scalar transformation law of S17(c), generalized to any character.

**4. UNCARried PROSE.** A flat complex line as a geometric object, differentiation, the orthonormal family, the measure, and the one-form transformation.

## N17b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The cube roots of unity are exactly

\[
\{1,\zeta,\zeta^2\}.
\]

There are therefore

\[
3\cdot3=9
\]

possible pairs \((x,y)\).

The complete character table can be parametrized by

\[
\chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb},
\qquad r,s\in\{0,1,2\}.
\]

| \(r\backslash s\) | 0 | 1 | 2 |
|---|---|---|---|
| 0 | \((1,1)\) | \((1,\zeta)\) | \((1,\zeta^2)\) |
| 1 | \((\zeta,1)\) | \((\zeta,\zeta)\) | \((\zeta,\zeta^2)\) |
| 2 | \((\zeta^2,1)\) | \((\zeta^2,\zeta)\) | \((\zeta^2,\zeta^2)\) |

Well-definedness follows from the unique residue pair. The homomorphism calculation is

\[
x^{a+a'}y^{b+b'}
=x^ay^bx^{a'}y^{b'}.
\]

Uniqueness follows from generation.

The character in S17(c) is

\[
\chi_{2,0}(h_1^ah_2^b)=\zeta^{-a}.
\]

The extension from generators to the full group follows from N11e.

**3. M SAYS MORE.** It classifies every character.

**4. UNCARried PROSE.** The wave selection and geometric flat-line interpretation.

## N17c — MATHEMATICS

**1. WELL FORMED?** YES. The one-form interpretation is explicitly identified as the document's interpretation. The norm on complex covectors uses the metric-induced norm.

**2. TRUE.**

For a nontrivial character choose \(h\) with \(\chi(h)\ne1\). Simultaneous invariance and twisting give

\[
(\chi(h)-1)F(g)=0.
\]

It follows that \(F(g)=0\) for all \(g\).

Conversely, the zero map satisfies every character law and ordinary invariance.

For every character,

\[
|F(gh)|=|\chi(h)||F(g)|=|F(g)|.
\]

For one-forms,

\[
R_h^*\pi^*\beta_0=(\pi\circ R_h)^*\beta_0=\pi^*\beta_0.
\]

If \(R_{h_1}^*\beta=\zeta^{-1}\beta\), descent would imply

\[
(1-\zeta^{-1})\beta=0,
\]

hence \(\beta=0\).

For the norm, right translation is an isometry for the stated metrics, so its differential carries orthonormal frames to orthonormal frames. The induced covector norm is unchanged. The phase has absolute value one.

Consequently,

\[
|\beta|_{gh}=|\beta|_g.
\]

All scalar and one-form conclusions hold in the stated generality.

**3. M SAYS MORE.** It establishes non-descent, zero-field exceptions and descent of sizes.

**4. UNCARried PROSE.** The existence of particular solutions, flatness, differentiation and the quantitative harmonic content.

## N17d — NOT FIXED

**1. WELL FORMED?** YES. It records different possible mathematical types.

A complex one-form and a complex scalar are distinct kinds of fields. The source passage (d) uses a pair consisting of one of each.

**2. TRUE?** Not applicable. No selection among these alternatives follows from the supplied premise S3.

**3. M SAYS LESS.** It records the alternatives without supplying the complete constructions or selecting among them.

**4. UNCARried PROSE.** The orthonormal family, measure, flat-line construction and differentiability assumptions.

## N17e — MATHEMATICS

**1. WELL FORMED?** YES. This \(\rho_n\) is the two-dimensional representation in the displayed quotation. It is distinct from the six-dimensional representation also denoted \(\rho_n\) in N18b.

**2. TRUE.**

The full calculation is

| \(n\) | \(\rho_n(h_1)\) | \(\rho_n(h_2)\) | Common fixed dimension |
|---:|---|---|---:|
| \(-3\) | \(\operatorname{diag}(\zeta,\zeta^{-1})\) | \(\zeta^{-3}I_2=I_2\) | 0 |
| \(0\) | \(\operatorname{diag}(\zeta,\zeta^{-1})\) | \(\zeta^0I_2=I_2\) | 0 |

Both eigenvalues of the first matrix differ from one.

The argument for matrix coefficients is valid. If the coefficient is invariant under \(h\), set

\[
d=\rho_n(h)\xi-\xi.
\]

Then

\[
d^\dagger A\eta=0
\]

for every matrix in the linear span of the representation. This span is the full \(2\times2\) complex matrix algebra. Taking

\[
A=d\eta^\dagger
\]

gives

\[
\|d\|^2\|\eta\|^2=0.
\]

For \(\eta\ne0\), \(d=0\). The first generator then forces \(\xi=0\).

A stronger general result follows. For every integer \(n\), the first generator in this representation is still \(\Delta\), so the common invariant-vector space is zero for every \(n\). The second generator acts trivially exactly when \(3\mid n\).

For the specific twist in S17(c), and \(3\mid n\), the coefficient transformation instead permits the one-dimensional choice

\[
\xi\in\mathbb Ce_1,
\]

because the conjugate of its \(\zeta\) eigenvalue is \(\zeta^{-1}\).

**3. AGREES.** It establishes the stated eigenvalues and the obstruction to ordinary scalar descent, with a stronger coefficient-level conclusion.

**4. UNCARried PROSE.** The chosen representation's source provenance, the flat-line construction and local differentiation.

### DIFFERENCE under S17

**Correct in the principal mathematical distinctions.**

It misses or incompletely records the following:

1. The character equations alone define the transformation condition. A geometric construction of the asserted flat complex line is not supplied.
2. N17a imposes no continuity or differentiability on a twisted function.
3. The space \(V\) of ordinary function values does not by itself specify a one-form or its base-dependent covector space.
4. The first-generator obstruction in N17e holds for every integer winding in that representation.
5. The two representation families labelled \(\rho_n\) have different dimensions and different fixed-space calculations. They must remain distinguished.
6. The complete family and measure in (a) are indeed unestablished, as the printed DIFFERENCE recognizes.

The numbering order (1), (3), (2) is an editorial inconsistency without mathematical effect.

---

# 8. The four roles without coordinates

## N18a — MODEL PREMISE

**1. WELL FORMED?** YES, with the chart premise for the dimension count and the local-coordinate qualification from N5c.

**2. TRUE?** Not applicable. The arithmetic is

\[
4+12=16.
\]

The assignment of none of the arguments to the four other attributes is expressly a premise.

**3. M SAYS LESS.** It carries the absence of additional coordinate directions. It does not establish how the four roles operate.

**4. UNCARried PROSE.** Flavour mixing, response of the whole, the two response mechanisms and all the additional S19 claims.

## N18b — MATHEMATICS

**1. WELL FORMED?** YES. The change from \(W\otimes V\) to the conjugate space \(\overline W\otimes V\) resolves the earlier complex-linearity problem.

**2. TRUE.**

### The fixed space

\[
\dim_{\mathbb C}V=2\cdot3=6.
\]

Direct calculation gives

\[
\rho_n(h_1)
=\operatorname{diag}(\zeta^2,1)\otimes I_3.
\]

Its two eigenspaces each have dimension three.

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

All residue cases are

| \(n\bmod3\) | \(\rho_n(h_2)\) | \(\dim W\) | Copies | Total coefficient dimension |
|---:|---|---:|---:|---:|
| 0 | \(\zeta I_6\) | 0 | 0 | 0 |
| 1 | \(\zeta^2I_6\) | 0 | 0 | 0 |
| 2 | \(I_6\) | 3 | 3 | 18 |

For \(n\equiv2\pmod3\),

\[
W=e_2\otimes\mathbb C^3.
\]

For all other winding classes \(W=0\).

### Invariant coefficients

Unitarity gives the printed transformation exactly:

\[
w^\dagger\rho_n((gh)^{-1})v
=(\rho_n(h)w)^\dagger\rho_n(g^{-1})v.
\]

If \(w\notin W\), choose \(h\) with

\[
d=\rho_n(h)w-w\ne0.
\]

At \(g=e\), choosing \(v=d\) gives difference

\[
d^\dagger d=\|d\|^2>0.
\]

This proves the stated existential claim.

The spanning argument later in the item establishes the stronger result that for \(w\notin W\), no nonzero \(v\) gives an invariant coefficient.

### The version 0.3 tensor correction

On the ordinary complex tensor product,

\[
(iw)\otimes v=w\otimes(iv).
\]

The proposed coefficient would send the left expression to

\[
-iw^\dagger\rho_n(g^{-1})v
\]

and the right expression to

\[
iw^\dagger\rho_n(g^{-1})v.
\]

For a nonzero coefficient these differ. The historical problem is exactly identified.

In \(\overline W\), scalar multiplication by \(a\) acts through multiplication by \(\bar a\) on the underlying vector. The dagger then contributes \(a\).

Thus the corrected map is complex-linear in both factors.

### The spanning argument

Let \(L_m\) be the complex span of \(SU(m)\). It is a finite-dimensional linear subspace, hence closed. It contains

\[
\frac{\exp(tX)-I}{t}
\]

for \(X\in\mathfrak{su}(m)\) and \(t\ne0\). It therefore contains \(X\).

For any traceless complex matrix \(A\),

\[
A=\frac{A-A^\dagger}{2}
+i\frac{A+A^\dagger}{2i},
\]

and both terms before the displayed factor \(i\) belong to \(\mathfrak{su}(m)\). Adding scalar matrices gives all of \(M_m(\mathbb C)\).

This works for every \(m\ge2\), including both \(m=2\) and \(m=3\).

Hence the tensor-product span has complex dimension

\[
2^2\cdot3^2=4\cdot9=36=6^2.
\]

It is the full \(6\times6\) matrix algebra.

### Independence of the three copies

Put

\[
D=\sum_{j=1}^{3}v_jw_j^\dagger.
\]

A vanishing coefficient sum implies

\[
\operatorname{tr}(AD)=0
\]

for all \(A\). Taking \(A=D^\dagger\) gives

\[
\operatorname{tr}(D^\dagger D)
=\sum_{r,s}|D_{rs}|^2=0.
\]

Therefore \(D=0\).

Since \(w_1,w_2,w_3\) are independent, the stipulated vectors \(x_k\) exist. Applying \(D\) to them gives each \(v_k=0\).

Thus the map is injective and the dimension is exactly

\[
3\cdot6=18.
\]

The left action is

\[
f(k^{-1}g)
=\sum_jw_j^\dagger\rho_n(g^{-1})\rho_n(k)v_j.
\]

It acts as three copies of the representation.

The same independence calculation applies to an arbitrary finite-dimensional representation whose matrix span is the full matrix algebra, with any fixed-space dimension \(r\), producing \(r\dim V\) independent coefficients.

**3. M SAYS MORE.** It establishes the full sector-specific multiplicity calculation, its winding condition and the group action.

**4. UNCARried PROSE.** The identification of the copies with flavour, the mass eigenvectors, the weak transition and a specified mixing operation.

## N18c — NOT STATED ON FILE

**1. WELL FORMED?** YES. It identifies the missing mathematical content and distinguishes it from the displayed relation \(m=E_{\rm rest}/C^2\).

**Internal absence check.** No N item supplies a geometry of the whole and its response, defines a gravitational or electric response map, or derives the quoted inertia relation. N27f records the same missing information.

The quoted relation does occur in the document. Its occurrence does not furnish the missing response mathematics.

### DIFFERENCE under S18–S19

**Correct in the main findings.**

Additional findings:

1. The coefficient-space interpretation is mathematically precise only after a representation sector is fixed.
2. The multiplicity space of the coefficient functions is naturally \(\overline W\), with \(W\) furnishing the invariant vectors used in the construction.
3. The assertion of independent copies is established. An identification of those copies with particular flavours remains external.
4. A passive change of basis establishes freedom to use different descriptions of the same function. It does not by itself establish the process described by “can mix.”
5. No mathematical criterion for an independently measurable oscillator, binding counted once, calibration or polarization is supplied.
6. The formula \(m=E_{\rm rest}/C^2\) is quoted. Its domain, underlying quantities and derivation are missing from the geometry mathematics.

---

# 9. The author's own article

## N20 — DEFINITION

**1. WELL FORMED?** YES for the ordinary wave domain and the chosen product.

**2. TRUE?** Not applicable.

**3. M SAYS SOMETHING ELSE.** It assigns specific mathematical meanings to three phrases. S20 makes a historical statement about a research programme.

**4. UNCARried PROSE.** “One of the longest-running research programs in theoretical physics,” together with the identification of flavour as an internal property carried by the chosen construction.

### DIFFERENCE under S20

**Correct.**

The definition also includes the dependence of the wave on its internal argument. That additional ingredient is not determined by the point of the geometry alone.

---

## N21a — DEFINITION

**1. WELL FORMED?** YES.

**2. TRUE?** Not applicable. This is the standard open-cover definition of compactness.

**3. M SAYS LESS.** It defines compactness without establishing any of the circular-path interpretations.

**4. UNCARried PROSE.** The ferris-wheel interpretation, the listed dimensions, the number of circular motions and identification of dimensions with degrees of freedom.

## N21b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

Compactness is proved by N9g.

A path with constant event component has the form

\[
\gamma(t)=(X,\gamma_K(t)).
\]

Its endpoint projections satisfy

\[
\operatorname{pr}_E\gamma(0)
=X
=\operatorname{pr}_E\gamma(1).
\]

No compactness hypothesis is needed for this equality.

Its internal endpoints can coincide or differ. The added qualification is correct.

**3. M SAYS LESS.** It establishes compactness and unchanged event position. It does not establish that every internal trip is a circle or closes.

**4. UNCARried PROSE.** “Only in a circle,” unrestricted completion of circular motion, and the dimension interpretation.

## N21c — MATHEMATICS

**1. WELL FORMED?** YES, with two distinctions.

- The \(T_k\) are periods of the unscaled one-parameter curves \(s\mapsto\pi(g\exp(sY_k))\). Their displayed parametrizations on \([0,1]\) complete the corresponding trip at \(t=1\).
- A direction here is a tangent vector as specified in N25a. If directions meant unoriented lines, opposite vectors would represent the same line.

**2. TRUE BUT THE PROOF HAS A GAP.**

Parts (i), (ii)'s displayed nonclosure example, (iii), the least-period calculations and the infinite family of directions are all correct.

The added assertion in part (ii) that **other closed curves can leave \(\pi(g)\) in any direction** is true. The printed proof never establishes it.

### Part (i), independent closed directions

For each Pauli generator, the Hermitian eigenvalues are

\[
\frac12,-\frac12.
\]

For each of the first seven Gell-Mann generators divided by two they are

\[
\frac12,-\frac12,0.
\]

In each case the first positive common period of the exponential is

\[
4\pi.
\]

The eighth colour generator has eigenvalues

\[
\frac1{2\sqrt3},\quad
\frac1{2\sqrt3},\quad
-\frac1{\sqrt3}.
\]

At \(T=4\sqrt3\pi\) the exponential entries are

\[
e^{2\pi i},\quad e^{2\pi i},\quad e^{-4\pi i},
\]

all equal to one. The first entry alone requires \(T\) to be an integer multiple of \(4\sqrt3\pi\).

The electric factor has least positive period \(2\pi\).

| Direction family | Document count | Recalculated count | Least positive unscaled period |
|---|---:|---:|---|
| Spin | 3 | 3 | \(4\pi\) |
| First seven colour directions | 7 | 7 | \(4\pi\) |
| Eighth colour direction | 1 | 1 | \(4\sqrt3\pi\) |
| Electric | 1 | 1 | \(2\pi\) |
| Total | 12 | \(3+7+1+1=12\) | — |

The first ten directions are exactly \(3+7=10\).

No nonidentity member of \(H\) has support confined to one factor. Therefore none of these periods is shortened by passage to \(G/H\).

The twelve tangent directions are independent because their generators form a basis and the quotient differential is invertible.

For the rescaled curves

\[
t\mapsto\pi(g\exp(tT_kY_k)),
\]

the first positive return in the parameter \(t\) is \(1\), as follows by dividing the unscaled period by \(T_k\).

### Part (ii), nonclosing direction

The colour generator has trace

\[
i(1+\sqrt2-1-\sqrt2)=0,
\]

so it belongs to \(\mathfrak{su}(3)\).

Closure would require

\[
e^{it}=1,\qquad e^{i\sqrt2t}=1.
\]

For nonzero \(t\),

\[
t=2\pi k,\qquad \sqrt2t=2\pi m
\]

would give

\[
\sqrt2=\frac mk.
\]

This is excluded by irrationality. The argument holds for positive and negative nonzero \(t\).

The same argument applies to every colour generator of the displayed form with an irrational ratio of the first two frequencies.

### Missing proof of the additional v0.3 assertion

The printed proof proceeds directly from the irrational-frequency example to the commutativity bound. It contains no construction for arbitrary initial direction.

The assertion can be checked directly without an additional physical premise.

For arbitrary \(Y\in\mathfrak g\), consider

\[
c_Y(t)=
\pi\left(g\exp\left(\frac{\sin(2\pi t)}{2\pi}Y\right)\right).
\]

Then

\[
c_Y(0)=c_Y(1)=\pi(g).
\]

The scalar multiplying \(Y\) has derivative \(1\) at zero. Therefore

\[
\dot c_Y(0)=d\pi_g(gY).
\]

N25b gives every tangent vector in this form.

This verifies the additional assertion for every point and every tangent vector. The printed proof lacks this step or an equivalent argument.

### Part (iii), commuting directions

Any commuting family of skew-Hermitian matrices can be simultaneously unitarily diagonalized. A traceless imaginary diagonal \(n\times n\) matrix has dimension \(n-1\).

Consequently,

\[
(2-1)+(3-1)+1=1+2+1=4.
\]

The four displayed diagonal generators are independent and commute. Both the upper bound and its attainment are established.

### Infinitely many closed directions

Direct Pauli multiplication gives

\[
\sigma_1\sigma_3=-i\sigma_2,
\]

\[
\sigma_3\sigma_1=i\sigma_2,
\]

\[
\sigma_1\sigma_3\sigma_1=-\sigma_3.
\]

The displayed conjugation is therefore

\[
\operatorname{Ad}\left(e^{si\sigma_1/2}\right)
\frac{i\sigma_3}{2}
=
\cos(s)\frac{i\sigma_3}{2}
+\sin(s)\frac{i\sigma_2}{2}.
\]

The ordered pairs \((\cos s,\sin s)\) are distinct for \(0\le s<2\pi\). This gives uncountably many different tangent vectors generating closed one-parameter curves.

**3. M SAYS MORE.** It distinguishes a basis of periodic generators, arbitrary closed curves, one-parameter nonclosure and simultaneous commutation.

**4. UNCARried PROSE.** The claim that the number of internal dimensions literally equals the number of circular motions, and the identification of the factor dimensions as one, two and eight.

### DIFFERENCE under S21

**Correct, with an important remaining distinction.**

The statement “not every direction does” is accurate for the unscaled one-parameter exponential motion. Without that qualification it conflicts with the true additional assertion in N21c(ii) concerning arbitrary closed curves.

The mathematics establishes four different counts or properties:

| Question | Result |
|---|---|
| Internal tangent dimension | 12 |
| Size of a basis of periodic generators | 12 |
| Number of distinct periodic generator directions | Infinite, indeed uncountable |
| Largest number of independent commuting generators | 4 |

There is also a distinction between compactness and periodicity. The compactness result alone establishes neither a period for every motion nor a fixed number of circular directions.

---

## N22 — MATHEMATICS

**1. WELL FORMED?** YES. The torus is defined for the finite nonnegative integer powers under consideration.

**2. TRUE.**

For each of the two matrices,

\[
\det(i\sigma_j)=i^2\det\sigma_j=(-1)(-1)=1.
\]

Their products are

\[
(i\sigma_1)(i\sigma_2)=-i\sigma_3,
\]

\[
(i\sigma_2)(i\sigma_1)=i\sigma_3.
\]

They differ, proving noncommutativity of \(SU(2)\). The upper-block embedding preserves the products and proves the \(SU(3)\) assertion.

The dimension calculation is

\[
\dim T^2=2,\qquad \dim SU(2)=3.
\]

Invariance of dimension excludes a homeomorphism.

For the eight-dimensional comparison,

\[
\pi_1(T^8)=\mathbb Z^8,\qquad
\pi_1(SU(3))=\{e\}.
\]

These groups are not isomorphic. The cited simple-connectivity theorem supplies the second equality.

**3. M SAYS MORE.** It establishes group and topological distinctions absent from the informal statement.

**4. UNCARried PROSE.** The meaning of a general “coupled” space and the unspecified eight-component structure are not mathematically defined here.

### DIFFERENCE under S22

**Correct.** The calculations support each stated distinction.

The noncommutativity comparison and the nonhomeomorphism comparison are logically different. The document proves each independently.

---

## N23a — DEFINITION

**1. WELL FORMED?** YES as the document's proposed mathematical reading.

**2. TRUE?** Not applicable. Its dimension calculation is

\[
1+2+8=11.
\]

The interpretation as

\[
T^1\times T^2\times T^8=T^{11}
\]

is mathematically consistent with that definition.

**3. M SAYS MORE.** It supplies the torus group and product structure. Independent closed directions alone do not determine either.

**4. UNCARried PROSE.** Measurement of charge winding and the interpretation of the three rides as the stated physical properties.

## N23b — MATHEMATICS

**1. WELL FORMED?** YES. The product coordinates and the original \(G\)-factor coordinates are distinguished.

**2. TRUE.**

For any one ride index \(j\), let \(\ell_j\) be a nonconstant closed loop in that factor. Holding all other entries fixed produces a nonconstant closed product path. Its other projections remain constant.

A constant loop moves in no factor, as correctly noted.

The product has coordinatewise equality, so no additional identification couples the three rides.

In the quotient, the conclusions concerning \(H\) follow from N9h and N11d.

The assertion about the bare manifold agrees with the explicit diffeomorphism in N9h(c).

The product-loop result generalizes to any finite family of spaces and any chosen factor admitting a nonconstant closed loop.

**3. AGREES.** It carries the separate-lane property under the explicit torus reading and contrasts it with the original quotient identification.

**4. UNCARried PROSE.** Measurement, physical interpretation and the assertion that the original article uniquely specifies the torus reading.

### DIFFERENCE under S23

**Partly correct. One closing qualification is mathematically false if read as a bare-manifold assertion.**

The printed dimension comparisons check:

\[
1+2+8=11,
\]

\[
1+1+1=3,
\]

\[
1+3+8=12.
\]

The quotation concerning three `AddCircle` factors does not itself provide their periods or all the assumptions of the unavailable Lean construction. Its claimed compact-circle interpretation requires the corresponding circle structures.

The printed phrase

> “but not of a space for each of the three factors of G”

is too broad immediately after the qualification “as a bare manifold.”

**Counterexample class.** The diffeomorphism of N9h(c), together with arbitrary diffeomorphisms of its three target factors, supplies such bare-manifold product descriptions.

**Concrete instance.**

\[
G/H\cong
\bigl(SU(2)/\langle\Delta\rangle\bigr)
\times SU(3)\times U(1).
\]

Each target factor is a space associated with one of the three original groups.

What N9h excludes is a factorwise quotient map or an equivariant identification for the specified factorwise left action. The v0.3 qualification under S2 correctly respects this distinction. The ending under S23 does not preserve it clearly.

Other omissions:

- The first ride's reference to charge winding does not assign attributes to the remaining rides.
- The torus interpretation is an additional mathematical interpretation explicitly acknowledged in N23a.
- The source's independent circular motions do not themselves assert a particular multiplication law.

---

# 10. Paths through all the coordinates

## N24a — DEFINITION

**1. WELL FORMED?** YES, using the chart premise and product topology.

**2. TRUE?** Not applicable. The componentwise continuity assertion is valid for every product of two topological spaces with the product topology.

The time projection may be any continuous real-valued function on \([0,1]\). In particular it can increase, decrease, remain constant or reverse direction.

**3. M SAYS LESS.** It defines the path domain without establishing that anything takes all such paths.

**4. UNCARried PROSE.** “It also takes all possible paths,” the particular formula, and the successive extension of that formula.

## N24b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

For an evenly covered neighbourhood \(\pi(gU)\),

\[
(\operatorname{id}_E\times\pi)^{-1}
(W\times\pi(gU))
=
\bigsqcup_{h\in H}W\times gUh.
\]

There are exactly nine sheets, each mapped homeomorphically onto the base neighbourhood.

The event component of a lift is forced. The internal component is the unique lift supplied by the covering theorem.

For any product path,

\[
\gamma(0)=\gamma(1)
\iff
\gamma_E(0)=\gamma_E(1)
\quad\text{and}\quad
\gamma_K(0)=\gamma_K(1).
\]

The endpoint support calculation transfers to the internal lift by multiplication by the fixed initial representative. Additional factor movement remains possible.

The covering statement holds for the product of an arbitrary covering with the identity on an arbitrary topological space.

**3. M SAYS MORE.** It proves the covering and lifting structure, closure criterion and return constraints.

**4. UNCARried PROSE.** The assertion that all paths contribute, their contributions and the extension of a formula.

## N24c — DEFINITION BY REFERENCE

**1. WELL FORMED?** Incomplete within the supplied material. The external file's M3a and M3b are unavailable. No path contribution, summation operation or precise finite-step admissibility criterion can be reconstructed from the reference alone.

**2. TRUE?** Not applicable. The accuracy and completeness of the referenced definitions cannot be checked.

**3. M SAYS LESS.** The intended formula and its extension are referred elsewhere.

**4. UNCARried PROSE.** The formula in three dimensions, its four-dimensional and sixteen-dimensional extensions, the path contributions and their sum.

## N24d — NOT STATED ON FILE

**1. WELL FORMED?** YES as a question about a particular finite sampling and step table. The referenced Level 3 requirements are unavailable.

**Internal absence check.** No N item selects the finite set of internal points or provides the step table. N24b supplies a continuous covering and N24c refers to another document. Neither supplies the requested discrete data.

The article explicitly marked unread prevents an exhaustive external absence determination.

### DIFFERENCE under S24

**Correct.**

An additional mathematical distinction is important here.

For a finite subset \(F\) of the Hausdorff manifold \(E\times G/H\), the subspace topology on \(F\) is discrete. Every continuous map

\[
[0,1]\longrightarrow F
\]

is constant because the interval is connected.

This holds for every finite \(F\), including the empty case in which no such path exists.

Thus nonconstant finite-step paths cannot literally be continuous paths taking values entirely in the finite sample. A relationship between discrete steps and continuous paths requires further mathematics. The version 0.3 DIFFERENCE correctly identifies the missing relationship.

The document also does not give the original three-dimensional formula, an extension operation, a weighting or a measure.

---

# 11. What no file states

These eleven entries are checked as requested for mathematical formulation and internal absence. Their claims about searches of unavailable sources cannot be independently established.

| Entry | Well formed? | Internal absence check |
|---|---|---|
| **11.1** Topology, smooth structure and orientation of \(E\) | YES | N3b supplies a conditional topology and smooth structure. An ordered global chart induces an orientation. No original-source choice is established internally. |
| **11.2** Metric on \(E\) beyond the restricted class | YES | The displayed restricted metric is present. No general metric or signature away from that class is given. |
| **11.3** How the internal space stands over events | YES, with its source qualification | N2b, N3a and N7 expressly state the product as this document's premise. A literal claim that this document contains no product premise would fail. |
| **11.4** Identical internal geometry at every event | YES | The fibre set is fixed. No item requires an event-independent metric or supplies event-dependent parameters. |
| **11.5** Relations between spaces | YES | N13a–N15b specify internal metrics. No interspace distance or mixed event-internal metric is supplied. |
| **11.6** Dimensions for the remaining attributes | YES | No separate attribute-space dimensions are assigned. The multiplicity dimension in N18b is a different quantity. |
| **11.7** Closed-path domain for the wave | YES in its qualified form | N11 classifies returns. N17 specifies alternative transformation laws. No single model-wide choice or trip domain is selected. |
| **11.8** Metric joining \(E\) and \(G/H\) | YES | No N item supplies such a metric or establishes its nonexistence. |
| **11.9** Mathematical definition of “encoded” | YES | No general encoding map or criterion is given. Particular representation formulas exist. |
| **11.10** Geometry of inertia and responses | YES | N18c and N27f record the absence. The quoted inertia relation does not provide the missing construction. |
| **11.11** Finite sample and step table | YES | N24d records the same omission. No sample or table is specified. |

## Restricted metric calculation in 11.2

The displayed expression is

\[
-C^2f^2\,dT^2+h.
\]

For \(h\) positive definite of spatial dimension three, its block matrix has the form

\[
\begin{pmatrix}
-(Cf)^2&0\\
0&H
\end{pmatrix},
\qquad H>0.
\]

When \(Cf\ne0\), it has one negative and three positive eigenvalues.

When \(Cf=0\), it has one zero and three positive eigenvalues. It is degenerate.

The corresponding determinant is

\[
-(Cf)^2\det H.
\]

The qualification concerning \(Cf\ne0\) is correct. Positivity of \(f\) is sufficient together with \(C\ne0\). It is stronger than necessary for this signature calculation.

## Further findings on section 11

- An ordered global chart induces one of two orientations. It does not establish that an independently meaningful orientation was chosen in the source material.
- The notation \(\Phi(X,\xi)\) supports the product-domain interpretation once its domain has been specified. The notation alone cannot establish every aspect of global product structure.
- A wave transformation law for all \(h\in H\) is supplied conditionally in N17a–N17c. Missing selection among alternatives differs from absence of every transformation law.
- The final NOT FIXED list in section 11 contains three entries. N27d subsequently adds a fourth. The document's concluding addition makes the complete count four.

---

# 12. The wording of A2

The approval history and the correspondence between the displayed wording and the exact message choices cannot be verified independently. The mathematical comparison below uses S25–S27 as printed.

## N25a — DEFINITION

**1. WELL FORMED?** YES. \(G/H\) has the requisite smooth structure by N9f.

**2. TRUE?** Not applicable.

**3. M SAYS MORE.** It identifies internal directions with tangent vectors and gives the broader interpretation of “what” from N20.

**4. UNCARried PROSE.** No general mathematical link between named attributes and tangent directions is supplied merely by defining the tangent space.

## N25b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

Define

\[
L_g:\mathfrak g\longrightarrow T_{\pi(g)}(G/H),
\qquad
L_g(Y)=d\pi_g(gY).
\]

Left translation by \(g\) is a diffeomorphism, so \(Y\mapsto gY\) is a linear bijection on tangent spaces. The local diffeomorphism \(\pi\) gives another linear bijection.

The composition is therefore a linear bijection.

Differentiation gives

\[
\left.\frac{d}{dt}\right|_{t=0}
\pi(g\exp(tY))
=d\pi_g(gY).
\]

Finally,

\[
\dim T_\xi(G/H)=3+8+1=12.
\]

The argument is valid at every point and for every representative.

**3. M SAYS MORE.** The dimension and explicit tangent identification go beyond the heading S25.

**4. UNCARried PROSE.** No additional mathematical content in the short heading remains.

### DIFFERENCE under S25

**Correct.**

The new wording does not determine the group, finite identification, metric or global geometry. The distinction between a tangent space at a point and the internal point itself is an additional aspect supplied by N25a.

---

## N26a — MATHEMATICS

**1. WELL FORMED?** YES. The order of the direct summands is being permuted through the canonical factor permutation.

**2. TRUE.**

\[
\dim i\mathbb R=1,\quad
\dim\mathfrak{su}(2)=3,\quad
\dim\mathfrak{su}(3)=8.
\]

Hence

\[
1+3+8=12.
\]

The tangent dimensions agree with the quotient dimension by N9f.

**3. M SAYS LESS.** It proves the numerical split. It does not mathematically identify the three factors with the three named attributes.

**4. UNCARried PROSE.** “Electric charge, spin and colour are carried by,” beyond the assignment of names.

## N26b — MATHEMATICS

**1. WELL FORMED?** YES. The comparison is between images of identical Lie algebra vectors using different representatives, as specified in the proof.

**2. TRUE.**

For \(h\in H\),

\[
\begin{aligned}
\pi(gh\exp(tY))
&=\pi(g\exp(t\operatorname{Ad}(h)Y)h)\\
&=\pi(g\exp(t\operatorname{Ad}(h)Y)).
\end{aligned}
\]

Thus

\[
L_{gh}(Y)=L_g(\operatorname{Ad}(h)Y).
\]

The adjoint action preserves each direct summand, so the three corresponding subspaces are independent of representative.

On a spin vector,

\[
(x,w)\mapsto(x,\zeta^{2a}w).
\]

The complete representative calculation is

| \(a\) | \(b\) choices | Multiplier | Rotation |
|---:|---:|---|---|
| 0 | 3 | \(1\) | \(0\) |
| 1 | 3 | \(\zeta^2\) | \(4\pi/3\) |
| 2 | 3 | \(\zeta^4=\zeta\) | \(2\pi/3\) |

For \(w=0\), all nine representatives give the same vector.

For \(w\ne0\), the three multipliers give three distinct vectors, each occurring for exactly three representatives.

The colour and electric adjoint actions are trivial for every member of \(H\). Thus every individual colour and electric generator gives a representative-independent tangent vector.

A further precise consequence is that the pointwise fixed Lie algebra of the representative changes has dimension

\[
1+8+1=10.
\]

This confirms the correction of version 0.2's overbroad assertion concerning individual spin directions.

**3. M SAYS MORE.** It establishes subspace invariance and the exact representative dependence of individual spin vectors.

**4. UNCARried PROSE.** The physical meaning of “carried by.”

## N26c — NOT STATED ON FILE

**1. WELL FORMED?** YES. It identifies an absent general mathematical meaning of the phrase.

**Internal absence check.** The document attaches names to factors, defines tangent subspaces and supplies several representation examples. None defines a general relation “attribute is carried by these directions.”

The supplied examples do not settle a general definition.

### DIFFERENCE under S26

**Correct.**

Additional details:

- All eight individual colour directions and the single electric direction are unchanged by representative changes.
- The contiguous two-dimensional off-diagonal spin plane is invariant as a subspace. Its individual nonzero vectors change through the three indicated rotations.
- The number twelve does not determine these particular subspaces without the group and subgroup data.
- The statement about the full dimension sixteen requires the event chart premise. The purely internal twelve-dimensional result does not require it.

---

## N27a — MODEL PREMISE

**1. WELL FORMED?** YES under the previously stated dimension and chart hypotheses.

**2. TRUE?** Not applicable. The arithmetic is exact:

\[
4+1+3+8=16.
\]

The mathematical count does not establish exclusive ownership of coordinates by named roles. The version 0.3 qualification correctly identifies that distinction.

**3. AGREES.** It expressly carries the absence of separately assigned flavour and inertia coordinates.

**4. UNCARried PROSE.** The mechanism of flavour mixing and the response of the whole.

## N27b — DEFINITION

**1. WELL FORMED?** YES. The restriction to the explicitly displayed representation sector and the fixed basis resolves ambiguity about winding alone.

**2. TRUE?** Not applicable to the definition. All its embedded calculations check.

### First example

For

\[
f(S,U,u)=u^{-n}S_{11}\overline{U_{11}}|S_{11}|^2,
\]

the right action gives

\[
S_{11}\mapsto\zeta^aS_{11},
\]

\[
\overline{U_{11}}\mapsto
\zeta^{-(a+b)}\overline{U_{11}},
\]

\[
u^{-n}\mapsto\zeta^{-nb}u^{-n}.
\]

Its multiplier is exactly

\[
\zeta^{a-(a+b)-nb}=\zeta^{-(n+1)b}.
\]

For \(n\equiv2\pmod3\), this equals one for all nine returns.

On the specified rotation subgroup,

\[
f=\cos^3t.
\]

The triple-angle identity gives

\[
\cos3t=4\cos^3t-3\cos t,
\]

and therefore

\[
\cos^3t=\frac{3\cos t+\cos3t}{4}.
\]

Every function of the restricted N18b sector is a linear combination of \(\cos t\) and \(\sin t\) on that subgroup.

A direct exact test also establishes exclusion. If

\[
\cos^3t=A\cos t+B\sin t,
\]

then \(t=0\) gives \(A=1\), and \(t=\pi/2\) gives \(B=0\). At \(t=\pi/3\), the equation would require

\[
\frac18=\frac12,
\]

which fails.

Thus the invariant function lies outside the sector despite having the same winding.

### Every integer winding

For

\[
f=u^{-n}U_{11}^kS_{11}^j,
\]

the multiplier is

\[
\zeta^{a(k+j)+b(k-n)}.
\]

Both exponent coefficients vanish modulo three under the stated conditions.

The smallest nonnegative choices are

| \(n\bmod3\) | \(k\) | \(j\) | \(k+j\bmod3\) | \(k-n\bmod3\) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 2 | 0 | 0 |
| 2 | 2 | 1 | 0 | 0 |

At identity values of \(S,U\), these functions equal \(u^{-n}\), so they are nonzero and have the stated dependence for every integer \(n\), including negative integers.

The coefficient uniqueness is established by N18b.

**3. M SAYS MORE.** It defines the copy sector precisely and proves that winding alone does not specify it.

**4. UNCARried PROSE.** The identification of copies with flavour and the actual role of mixing.

## N27c — MATHEMATICS

**1. WELL FORMED?** YES. The two bases are bases of the same complex inner-product space. The external identification denoted by \(T\) in the quotation is not specified independently.

**2. TRUE.**

### Part (i)

With

\[
w'_k=\sum_jM_{jk}w_j,
\]

the dagger gives

\[
w_k'^\dagger=\sum_j\overline{M_{jk}}w_j^\dagger.
\]

Consequently,

\[
\sum_kw_k'^\dagger\rho_n(g^{-1})v'_k
=
\sum_jw_j^\dagger\rho_n(g^{-1})
\left(\sum_k\overline{M_{jk}}v'_k\right).
\]

By coefficient uniqueness, the same function requires

\[
v=\overline Mv'.
\]

Therefore

\[
v'=(\overline M)^{-1}v.
\]

The conjugation and index placement are correct.

A small exact check takes

\[
M=\operatorname{diag}(i,1,1).
\]

Then

\[
(\overline M)^{-1}
=\operatorname{diag}(i,1,1).
\]

The first term gains the scalar product

\[
(-i)i=1,
\]

as required.

### Part (ii)

The two actions on the coefficient space have the form

\[
A\otimes I_6,\qquad I_3\otimes\rho_n(k).
\]

Their products in either order equal

\[
A\otimes\rho_n(k).
\]

Thus the change of basis commutes with the entire displayed group representation.

The same wave is preserved by the change of basis, which is stronger than preserving its group representation labels.

### Part (iii)

For orthonormal bases,

\[
\langle w'_k,w'_l\rangle
=(M^\dagger M)_{kl}
=\delta_{kl}.
\]

Hence \(M\) is unitary.

For unitary \(M\),

\[
(\overline M)^{-1}=M^T.
\]

This is the exact coefficient transformation in that case.

Finally, for square unitary \(U_u,U_d\),

\[
(U_u^\dagger U_d)^\dagger(U_u^\dagger U_d)
=U_d^\dagger U_uU_u^\dagger U_d
=I.
\]

The overlap is unitary.

The algebra holds for arbitrary finite copy dimension \(r\) and arbitrary finite representation dimension \(d\), replacing \(3,6\) by \(r,d\).

**3. M SAYS MORE.** It gives the precise change-of-basis law and its commutation property.

**4. UNCARried PROSE.** A specified operation that transfers a wave between copies, the selection of the bases, and their identification with flavours.

The claim that the site's matrix is of this kind is conditional on the stated unitary bases being identified in a common inner-product space. The unavailable source's map \(T\) cannot be checked.

## N27d — NOT FIXED

**1. WELL FORMED?** YES. The set of possible invertible change-of-basis matrices is \(GL(3,\mathbb C)\). For orthonormal bases it is \(U(3)\).

**2. TRUE?** Not applicable. The geometry and representations supplied here select no particular numerical matrix.

**3. M SAYS MORE.** It distinguishes existence of the matrix description from determination of its entries.

**4. UNCARried PROSE.** Which copies mix, the chosen bases, matrix elements and the energies.

## N27e — NOT STATED ON FILE

**1. WELL FORMED?** YES as a question concerning a geometry-wide numerical multiplicity. A number of copies requires specification of a wave space or representation to count.

**Internal absence check.** The document proves three copies in the N18b sector and zero in the other two winding residue classes of that representation. It quotes three for a twisted one-form sector without supplying the corresponding proof.

No N item establishes a single number independent of wave type and representation sector.

## N27f — NOT STATED ON FILE

**1. WELL FORMED?** YES. It identifies the missing definition of the whole and the response.

**Internal absence check.** Neither a set of wholes nor a response map is defined. The reference to \(m=E_{\rm rest}/C^2\) occurs in S19 and N18c. That relation alone does not supply either missing object.

### DIFFERENCE under S27

**Correct in its main distinctions.**

The version 0.3 distinction between passive basis change and an operation changing the wave is particularly important.

Additional findings:

1. A nonzero invariant-vector space is necessary for the displayed scalar coefficient construction. Other field types can have multiplicities defined through a different construction. N27e itself cites such a case.
2. The number three in the N18b sector is derived from the supplied group and representation data. Its identification with three flavours is an additional attribution.
3. The algebra supplies many possible linear maps on the coefficient index. No particular active transformation is selected.
4. The quoted overlap calculation establishes unitarity under its explicit hypotheses. It does not independently select the two bases or an identification between their underlying spaces.
5. The last two attributes of the earlier wording are omitted from S27. The earlier negative coordinate assignment remains an explicit model premise in N18a.

---

# A. Hidden premises

The following list distinguishes mathematical dependencies, added interpretations and missing source information. A cited mathematical theorem whose hypotheses are satisfied is legitimate mathematical input. The relevant concern is any unannounced additional condition carrying a conclusion.

| Item | Dependency or hidden qualification | Finding |
|---|---|---|
| N3b | A topology and smooth structure making the four coordinates a chart | Explicitly stated. The underlying set alone cannot establish dimension sixteen. |
| N4b | \(c\ne0\) | Explicit and necessary. The separate identification \(c=C\) does not establish nonzero magnitude within the supplied material. |
| N5b | Ordinary fixed-dimensional manifolds with Euclidean chart domains | Implicit in the manifold convention and chart proof. |
| N5c | Positive dimension, compactness, absence of boundary, invariance of domain | All satisfied for \(G/H\). |
| N6a | Standard matrix Lie group structures and the closed-subgroup theorem | Explicitly invoked. Trace nontriviality follows from \(iI_n\). |
| N9d | Commutativity of the generated subgroup | Follows from N9c. No commutativity of the ambient group is needed. |
| N9e | Reachability when representatives are called trip endpoints | Supplied by N9g and N11c. |
| N9f | Hausdorffness, suitable chart neighbourhoods and smooth free proper action | Available from the Lie group setting and the cited finite-action result. |
| N9h(c) | Smooth local choices of representatives and cube roots | Available from the quotient construction and the circle cubing map. |
| N11b(ii) | Commutativity of \(H\) for representative-independent return elements | Explicit and essential. |
| N11d | Based loops and initially constant factors for the added-movement claim | Both conditions are now explicit. |
| N11e | Transformation identity must hold for every starting \(g\) | Explicit and essential to the induction. |
| N12 | Displacements defined by right multiplication | Explicit. Reversing product order can change the return. |
| N13b | Standard Riemannian distance and curve-length conventions | Implicit mathematical convention. The minimum over nine endpoint distances is established. |
| N13b | Open-path lifting, beyond the closed-path wording of N11b(i) | Supplied by the general covering theorem already invoked. |
| N15a | Invariance means invariance under the whole left \(G\)-action | Explicit in the theorem. Essential to exhaustiveness. |
| N15a | Positive-definite real symmetric forms | Explicit. The count concerns a positive cone of dimension 56. |
| N15b | Coefficients in the selected normalized reference basis | Explicit in version 0.3. Essential to the exact numerical value. |
| N16b | \(V\) functions as a codomain | Needed for the arbitrary-set statement. Surjectivity onto \(V\) is unnecessary. |
| N17c | A right-\(H\)-invariant metric and induced complex covector norm | Explicit in version 0.3. |
| N17e | The particular two-dimensional representation supplied by the quotation | Explicit mathematical hypothesis. The source attribution is unverifiable. |
| N18b | The particular six-dimensional representation and the selected matrix coefficients | Explicit. These determine the sector-specific count. |
| N18b | Geometric or physical identification of the copies as flavour | No mathematical derivation. The item correctly identifies the attribution as external. |
| N21c | The ability of arbitrary tangent vectors to occur as initial velocities of closed curves | True. The printed proof omits its derivation. |
| N21c | Distinction between generator period and rescaled path parameter | Necessary to interpret the printed least periods correctly. |
| N22 | Simple connectivity of \(SU(3)\) | Cited mathematical theorem. Applicable. |
| N23b | The torus interpretation of the rides | Defined explicitly in N23a. The prose alone does not force it. |
| N24b | Product topology | Explicit in section 0 and N24a. |
| N26b | Comparison of identical generator inputs at different representatives | Made precise by the printed adjoint identity. |
| N27c | Common inner-product space for the quoted overlap formula | Necessary for its interpretation as the displayed change of orthonormal basis. The external identification \(T\) is unavailable. |

## Interpretations that carry no independent mathematical derivation here

These are the principal additional premises or missing constructions outside the theorem proofs:

1. Assigning the group factors to electric charge, spin and colour.
2. Assigning the multiplicity space to flavour.
3. Assigning a response of the whole to inertia.
4. Selecting one internal metric or one wave type.
5. Using the same internal metric at every event.
6. Assigning the quoted period, measurement and harmonic formulas their intended physical meanings.
7. Selecting path contributions, admissible finite steps, a sum or a measure.
8. Selecting an actual mixing operation.
9. Inferring differentiability or a flat bundle construction merely from a character transformation law.
10. Inferring the contents of external files from references to them.

None of these is required to establish the valid abstract group, manifold, path-lifting, metric-classification or representation calculations above.

---

# B. Generality and approximation

## B1. Results whose numbers are mathematically produced

The following finite counts are consequences of their stated mathematical settings.

| Result | Exact origin |
|---|---|
| \(3\) spin dimensions | \(2^2-1\) |
| \(8\) colour dimensions | \(3^2-1\) |
| \(1\) electric dimension | Tangent dimension of the circle |
| \(12\) internal dimensions | \(3+8+1\) |
| \(9\) representatives | \(3^2\) distinct residue pairs |
| \(8\) nonidentity returns | \(9-1\) |
| Two returns of each of four support types | Exhaustive residue-pair calculation |
| \(3\) repetitions for every nonidentity return | Exponent of \(H\) |
| \(10\) fixed adjoint directions | \(1+8+1\) |
| \(55\) symmetric entries | \(10\cdot11/2\) |
| \(56\) invariant metric parameters | \(1+55\) |
| \(4\) independent commuting directions | \(1+2+1\) |
| \(3\) copies in N18b's allowed sector | Dimension of \(e_2\otimes\mathbb C^3\) |
| \(18\) complex coefficients | \(3\cdot6\) |
| Three forms of a non-diagonal spin vector | Orbit size of multiplication by \(\zeta^2\) |
| Three representatives for each form | Three choices of \(b\) |

The numbers four and sixteen for the event and total dimensions additionally depend on the event chart premise.

## B2. Results with restricted scope

1. **N5b** applies to fixed-dimensional manifolds in the ordinary convention used by its proof. Manifolds with boundary and corners require the corresponding chart conventions.
2. **N5c** uses the positive-dimensional compact boundaryless setting. A nonempty zero-dimensional manifold consisting of one point can inject into \(\mathbb R^0\). The proof does not claim otherwise.
3. **N9h** proves a specific bare-manifold product through a construction particular to these groups and this subgroup. It is not a general product theorem for all finite subgroup quotients.
4. **N11b** has representative-independent return elements because \(H\) is commutative. The result is not universal for arbitrary subgroups.
5. **N11d** classifies necessary factor movement. It does not classify every possible movement of an arbitrary lift.
6. **N11e** concerns the transformation property displayed there. A general unspecified test is not established by checking generators.
7. **N13b** establishes right invariance under all \(G\) for the orthogonal metric of N13a. The full 56-parameter family ordinarily has only the right invariance needed for descent.
8. **N15a** exhausts left-\(G\)-invariant Riemannian metrics. It does not exhaust all Riemannian metrics on the quotient.
9. **N15b** verifies one explicit nonorthogonal choice and a general rank-one inverse identity. It does not select a universal metric.
10. **N17e** uses the two-dimensional representation. Its first-generator obstruction actually holds for every integer \(n\).
11. **N18b** establishes multiplicity for one representation sector. Winding by itself does not give that sector.
12. **N21c** concerns periodic one-parameter curves when discussing nonclosure. Arbitrary closed curves have a different initial-direction property.
13. **N23a–N23b** use a specified torus interpretation of the rides. Independent periodic tangent directions alone do not force a torus.
14. **N24b** proves a result for continuous paths. It does not supply a relationship with arbitrary finite-step sums.
15. **N26b** distinguishes globally defined factor subspaces from the representative dependence of individual spin generators.
16. **N27c** establishes passive basis change. It leaves the choice of an active mixing operation undetermined.
17. **N27e** quotes a count for twisted one-forms. The proof of that count is unavailable.

## B3. Approximation audit

| Location | Finding |
|---|---|
| Section 0, \(\zeta\) | Exact. |
| N6a dimensions | Exact. |
| N9 and N11 group calculations | Exact and exhaustive. |
| N13 and N15 metric calculations | Exact. |
| N15b printed radical | Exact and independently confirmed. |
| N15b strict bounds | Exact integer inequalities. Both verified. |
| N15b “of order \(10^{10}\)” | A qualitative magnitude description. The subsequent exact bounds establish \(10^{10}<Y^TY<10^{11}\). |
| N15b historical double-precision failure | Particular computation unavailable. It is not needed by the proof. |
| N15d \(10\,\mathrm{meV}\) | A quoted hypothetical input. No independent anchor or uncertainty is supplied. |
| N15d \(17.1\,\mathrm{\mu m}\) | Explicitly approximate. Three displayed significant digits. Underlying calculation unavailable. |
| N15d \(1.16\,\mathrm{pm}\) | Explicitly approximate. Three displayed significant digits. Underlying calculation unavailable. |
| N17–N18 representation calculations | Exact. |
| N21c periods and rotations | Exact. |
| N27b winding examples | Exact. |
| N27c basis changes | Exact. |

No approximate numerical value is needed to establish any of the 36 mathematical verdicts.

The two rounded estimates in N15d cannot be independently recomputed from the supplied material. Their units and displayed digits can be checked, as done above. There is no equation or unrounded input from which to recover the underlying radii.

---

# C. Consistency

## C1. Mathematical contradictions and qualifications

### 1. N9h(c) and the final qualification under S23

**A genuine overstatement remains in the DIFFERENCE line.**

N9h(c) constructs a bare-manifold product with one space associated with each original group factor. The closing phrase under S23 can be read as denying exactly that.

The restriction established by N9h(a)–(b) concerns the original factorwise quotient and specified \(G\)-action.

This finding affects the DIFFERENCE line. N9h and N23b are both mathematically true.

### 2. N13a and the literal normalization of S14

The electric trace normalization and the chosen electric generator give different scales:

\[
2\operatorname{tr}(1^2)=2,
\]

whereas

\[
2\operatorname{tr}\left((1/\sqrt2)^2\right)=1.
\]

The DIFFERENCE line correctly identifies the discrepancy. It is a disagreement between the literal sentence and the implementation.

### 3. N16a and N17a–N17d

An ordinary map on the quotient does not encompass a nonzero nontrivially twisted scalar on the covering space.

N17c establishes the precise obstruction. The revised DIFFERENCE under S16 acknowledges it.

There is no contradiction if N16a denotes the ordinary-wave case and N17 describes alternatives. Treating N16a as the definition of every wave type would produce a contradiction.

### 4. N16c's opening identification and its own label count

The real-angle tuple, a group representative and a quotient point have different multiplicities.

The concluding calculation is correct. A literal one-to-one identification of the angle tuple with a group element would contradict the infinitely many labels differing by \(2\pi k\).

### 5. N18b and N27b

These are consistent.

\[
W=0
\]

outside the specified residue class means there are no copies of the indicated representation in the indicated construction. It does not exclude all functions with that winding.

N27b's invariant monomials expressly verify the distinction.

### 6. N21c and the S21 DIFFERENCE

The two statements are compatible under their actual quantifiers:

- Some one-parameter exponential directions never return.
- Every tangent vector can occur as the initial velocity of another closed curve.

The abbreviation “not every direction does” loses the first qualification if read independently.

### 7. N21c's two path parameters

The least periods

\[
4\pi,\quad4\sqrt3\pi,\quad2\pi
\]

belong to the original one-parameter curves. The normalized paths displayed on \([0,1]\) first return at parameter \(1\).

This is a distinction of parameterization. The printed period proof uses the unscaled parameter correctly.

### 8. N2a compared with N2b, N3a, N7 and N18a

The earlier inventory and the adopted product describe different mathematical premises. The historical supersession is explicitly recorded. They cannot simultaneously serve as identical descriptions of the chosen internal spaces.

### 9. N3b and section 11 item 1

These are consistent because the chart premise is introduced conditionally in N3b. The external-source absence statement remains unverified.

### 10. Section 11 item 3 and N2b, N3a, N7

The product premise is explicitly present in this document. The absence claim must retain its external-source qualification.

### 11. Section 11 item 7 and N17

Transformation laws exist conditionally for different wave types. The missing selection is a separate matter. An unconditional statement that no transformation law is written anywhere in this document would be false.

### 12. N27a and the arithmetic of N26a

The revised version correctly separates the dimension sum from assignment of attribute ownership.

\[
4+1+3+8=16
\]

does not independently prove that a flavour or inertia interpretation cannot use combinations of existing variables.

---

## C2. Items containing more than their labels advertise

The document defines DEFINITION as naming an object with nothing claimed. Several definition blocks include genuine assertions, proofs or counterexamples in addition to their definitions.

| Item | Additional mathematical content |
|---|---|
| N1b | The condition under which \(s\) can replace \(t\). |
| N4a | The dimensional identification of \(ct\) as a length. |
| N9a | Proof that the relation is an equivalence relation. |
| N13a | Basis assertion and the claimed requirement arising from a harmonic coefficient. |
| N16c | Exact complete classification of labels and representative counts. |
| N23a | Dimension calculation and the assertion that periodic independent directions do not determine a torus. |
| N24a | Componentwise continuity theorem for the product topology. |
| N27b | Two nontrivial invariant-function constructions, exclusion from a representation sector, and existence at every winding. |

These embedded calculations were checked above. Their placement under DEFINITION conflicts with the document's strict description of that label.

N24c has a different problem. It is a definition by reference whose mathematical substance was not supplied for this check.

Several MATHEMATICS items also contain historical or source assertions beyond their proofs. In particular, N3b's Lean attribution, N9h's historical numerical check and N15b's previous computational tests are not mathematical consequences of the displayed proofs.

---

## C3. Status of the specific version 0.3 repairs

| Previous finding | Current status |
|---|---|
| N3b, missing \(d=4\) construction | **Corrected.** The point-exchange proof is valid. |
| N11d, uncontrolled modification of a lift | **Corrected.** The endpoint and movement conditions are explicit, and the counterexamples check. |
| N15a, length versus squared length | **Corrected.** The quadratic form now explicitly supplies squared lengths. |
| N18b, conjugate-linearity on \(W\otimes V\) | **Corrected.** Both the basis construction and conjugate tensor construction are valid. |
| N26b, representative dependence of individual spin directions | **Corrected.** Exactly the nonzero off-diagonal part changes. |
| N13b, quotient distance | **Correct.** The minimum over nine endpoint distances is exact. |
| N15b, exact numerical normalization and bounds | **Correct.** Every printed integer and radical checks. |
| N16c, complete label ambiguity | **Correct.** Nine representatives and countably infinitely many real-angle labels. |
| N17e, lepton representation eigenvalue calculation | **Correct.** The fixed-space obstruction holds for every integer winding in that representation. |
| N21c, least periods | **Correct** for the unscaled generator parameters. |
| N21c, arbitrary initial direction of other closed curves | **True with missing proof.** The general construction is given in this audit. |
| N27a, coordinate ownership | **Corrected.** The assignment is recognized as a premise. |
| N27b, winding versus representation sector | **Correct.** Both examples check. |
| N27c, change of basis versus a changed wave | **Correctly distinguished.** |

---

## Final verdict register

| Mathematical verdict | Items | Count |
|---|---|---:|
| TRUE | N3b, N4b, N5a, N5b, N5c, N6a, N9b, N9c, N9d, N9e, N9f, N9g, N9h, N9i, N11b, N11c, N11d, N11e, N12, N13b, N15a, N15b, N16b, N17b, N17c, N17e, N18b, N21b, N22, N23b, N24b, N25b, N26a, N26b, N27c | 35 |
| FALSE | None | 0 |
| TRUE BUT THE PROOF HAS A GAP | N21c | 1 |
| Other labels | All remaining numbered N items | 33 |

**69 items checked — 36 labelled MATHEMATICS — 35 TRUE, 0 FALSE, 1 TRUE BUT THE PROOF HAS A GAP.**