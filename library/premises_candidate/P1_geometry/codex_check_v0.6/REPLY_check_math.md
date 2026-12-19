# Mathematical audit of The Geometry, version 0.6

I checked the document supplied in the message, including the changes marked v0.2 through v0.6. I used no external files.

**Result — all 42 items labelled MATHEMATICS are true.** The three corrections to previously false statements and the repair to the proof of N9f in v0.6 succeed.

There are still differences between the prose and its mathematics, matters of provenance, conventions that need to be distinguished, and statements depending on unavailable sources. These are recorded below.

## Scope and counting

The supplied document is version 0.6, although the preliminary instruction describes version 0.3. I checked the latest text actually supplied.

| Label | Independent count |
|---|---:|
| MATHEMATICS | 42 |
| DEFINITION or DEFINITIONS | 17 |
| MODEL PREMISE | 6 |
| NOT FIXED | 4 |
| NOT STATED ON FILE | 6 |
| **Total** | **75** |

S8, S10, S14 and S19 have no separately numbered N-items. Their mathematics and DIFFERENCE lines are checked with the items to which they refer.

The eleven entries of section 11 are checked separately. They are not additional N-items.

### Sources and premises

| Starting information | Status in this check |
|---|---|
| The sets, groups, matrices and maps of section 0 | Supplied mathematical definitions |
| The topology and smooth structure of \(E\) | Explicit additional premise in N3b |
| The choice of \(E\times G/H\) | MODEL PREMISE in N2b, N3a and N7 |
| Attribution of physical names to directions | Supplied naming and MODEL PREMISE |
| Mathematical theorems named in the proofs | Checked for applicability |
| Register, messages, ledger, object file, site pages and other mathematical documents | Only the excerpts supplied are available |
| Earlier audit results and changes between versions | Arithmetic checkable, historical attribution independently unavailable |

No physical premise is needed for the group, manifold, representation or matrix calculations once their mathematical inputs have been specified.

### Reading the individual findings

Each block gives the four requested answers.

- **Well formed** concerns definitions and coverage of cases.
- **True** concerns the mathematical assertion and its proof. A dash means the item has another label.
- **Agreement** compares the item with the associated sentence.
- **Uncarried** identifies what the item leaves without mathematical support. Where another item supplies that support, I name it.

For NOT STATED ON FILE, I perform only the two checks requested for that label.

---

# 0. Setting, symbols and preliminary arithmetic

The distinction between \(X\) as an event and \(G/H\) as the internal space is maintained.

The distinction between the speed \(c\) and a closed path \(c\) is local and unambiguous.

The identity, exponential and positive unit denoted by \(e\) are distinguishable in context.

The coordinate order of \(E=\mathbb R\times\mathbb R^3\) is changed when the document writes \((x,y,z,s)\). This is legitimate through the transformation checked in N4b.

The symbols \(SU(n)\) and \(\mathfrak{su}(n)\) receive their explicit matrix descriptions in N6a. The quotient topology and the smooth structures are supplied by identified later items. These are forward references, rather than independent assumptions about the quotient.

### Root of unity

My calculation gives

\[
\begin{aligned}
\zeta&=\cos(2\pi/3)+i\sin(2\pi/3)\\
&=-\frac12+\frac{\sqrt3}{2}i,\\
\zeta^2&=-\frac12-\frac{\sqrt3}{2}i,\\
\zeta^3&=1,\qquad
\zeta^{-1}=\zeta^2,\qquad
\zeta^{-2}=\zeta,\\
1+\zeta+\zeta^2&=0.
\end{aligned}
\]

Every printed value agrees.

For every \(k\in\mathbb Z\),

\[
\zeta^k=1
\iff \frac{k}{3}\in\mathbb Z
\iff 3\mid k.
\]

This includes negative integers and zero.

### Arithmetic of the introductory audit history

| Version checked | Document | My sum |
|---|---:|---:|
| v0.5 mathematical verdicts | 42 | \(38+3+1=42\) |
| v0.5 findings | 236 | \(234+2=236\) |
| v0.4 mathematical verdicts | 42 | \(40+1+1=42\) |
| v0.4 findings | 150 | \(143+7=150\) |
| v0.3 mathematical verdicts | 36 | \(35+0+1=36\) |
| v0.3 findings | 205 | \(197+8=205\) |
| v0.2 mathematical verdicts | 35 | \(30+4+1=35\) |
| v0.2 findings | 113 | \(105+8=113\) |
| v0.1 mathematical verdicts | 31 | \(21+8+2=31\) |
| v0.1 comparison count | 57 | \(31+7+3+16=57\) |
| v0.1 findings | 125 | \(114+11=125\) |

The six recorded splits give \(69+6=75\) items and \(36+6=42\) mathematical items. Both counts agree with the supplied document.

The earlier reports themselves are unavailable.

---

# 1. A1 and A2

## N1a — MODEL PREMISE

1. **Well formed — YES.** The ordered product and its four real entries are defined.
2. **True —** — A starting premise.
3. **Agreement — M SAYS MORE.** S1 names space, time and a dimension notation. N1a specifies a global real Cartesian product with every coordinate independently ranging over \(\mathbb R\).
4. **Uncarried —** Any additional geometric meaning attributed to \(M^{3,1}\), including a particular metric, is absent.

## N1b — DEFINITION

1. **Well formed — YES.** The coordinate projections are defined. The qualification concerning \(s\) correctly refers to N4b.
2. **True —** — A definition.
3. **Agreement — M SAYS MORE.** The sentence names space and time. The mathematics identifies particular coordinate functions and introduces the alternative \(s\).
4. **Uncarried —** No further property of space or time follows from the naming.

## N1c — NOT STATED ON FILE

1. **Well formed — YES.** The missing structures are distinguishable mathematical objects.
2. **Internal absence check — PASSES with a qualification.** N3b expressly introduces a topology and smooth structure conditionally. Section 11 discusses induced orientations and a restricted metric. No item establishes these as independently supplied, unrestricted premises of A1.

The source-wide absence claim cannot be checked beyond the supplied text.

### S1 DIFFERENCE

**Substantially right.**

The following differences are missing or need qualification.

- Counting dimensions does not itself imply the global Cartesian product of N1a.
- A bare set of four real coordinates does not determine its manifold dimension without a compatible structure.
- The sign appearing in a separate equation cannot establish the unrestricted metric of \(E\).
- The source attributions concerning the separate equation are unavailable for independent verification.

## N2a — DEFINITION

1. **Well formed — YES, as a formal naming convention.** The seven symbols \(K_Q,K_S,K_C,K_F,K_I,K_G,K_E\) name spaces without specifying their underlying sets or structures. The plus sign is explicitly given a non-arithmetic meaning.
2. **True —** — A definition.
3. **Agreement — M SAYS LESS.** It supplies seven names and one space for each attribute. It gives no mathematical account of encoding.
4. **Uncarried —** “Each attribute is encoded” and the manner of encoding.

The statement concerning supersession is documentary and cannot be verified from the definition.

## N2b — MODEL PREMISE

1. **Well formed — YES.** Both sets and their product are defined.
2. **True —** — A starting premise.
3. **Agreement — M SAYS SOMETHING ELSE.** S2 assigns seven separate spaces. N2b assigns one quotient space over each event.
4. **Uncarried —** Separate spaces for all seven attributes, the encoding of each attribute and any uniquely determined geometry of the individual spaces.

### S2 DIFFERENCE

**Right in its principal mathematical distinctions.**

Independent checks give

\[
7\text{ named attributes},\qquad
3\text{ group factors},\qquad
4\text{ roles without assigned coordinates}.
\]

The distinctions concerning the group action, the bare manifold, the tangent-space split and the coefficient space are correct.

The following additional qualifications matter.

- N2b alone establishes no relation between an attribute and the behaviour of a wave.
- The existence of seven named spaces in N2a supplies no dimensions for them and no arithmetic yielding the older total of thirteen.
- A bare manifold product decomposition does not give the original factorwise quotient map.
- The three-dimensional fixed space of N18b is also distinct from the eighteen-dimensional space of functions constructed from it.
- N18b supplies its multiplicity for a specified representation. It is not a count obtained from \(G/H\) independently of a representation.
- The identification of that multiplicity with flavour is supplied by the quoted source.

---

# 2. The decision of 18 December

## N3a — MODEL PREMISE

1. **Well formed — YES.** \(X\in E\), \(\xi\in G/H\) and the ordered pair are defined.
2. **True —** — A starting premise.
3. **Agreement — M SAYS MORE.** The selected option specifies a dimensional allocation. N3a also specifies the exact quotient and a global product.
4. **Uncarried —** The author's single-character answer contains no independent mathematical description of \(H\), its action, the product or the representation of the four remaining roles.

## N3b — MATHEMATICS

1. **Well formed — YES.** The chart premise is explicit. The alternative dimensions cover every integer \(d\geq1\), including \(d=4\).
2. **True — TRUE.**

The product dimension is

\[
4+12=16.
\]

For every finite \(d\geq1\),

\[
|\mathbb R^4|=|\mathbb R^d|=|\mathbb R|.
\]

Transporting the structure through a bijection \(b\) gives dimension \(d\), and the corresponding product dimension is \(d+12\).

For \(d\ne4\), invariance of dimension applies.

For \(d=4\), let \(0<r<\|p-q\|/2\). For \(x\in B(p,r)\),

\[
\|x-q\|
\geq \|p-q\|-\|x-p\|
>2r-r=r.
\]

Consequently \(q\) is isolated in \(\sigma(B(p,r))\), so that set is not open in \(\mathbb R^4\). The calculation

\[
\kappa=\sigma\circ b
\]

is correct because \(\sigma^2=\operatorname{id}\).

The v0.3 repair covers the previously omitted case completely.

3. **Agreement — M SAYS MORE.** It supplies the precise condition under which sixteen is obtained and proves the nonuniqueness of dimension for the bare set.
4. **Uncarried —** The physical interpretation of the dimensions and the four roles without separate coordinates.

### S3 DIFFERENCE

**Right, with one provenance qualification.**

My counts are

\[
1+3+8=12,\qquad 4+12=16.
\]

The quoted option does not determine \(H\), the quotient construction or the smooth structure of \(E\).

The suggestion that all these further structures come from S7–S10 is too broad. Those passages support the internal quotient and its dimension. They do not supply the global chart premise of N3b.

The assertion about what all examined site pages agree on cannot be independently checked.

---

# 3. Events and number of arguments

## N4a — DEFINITION

1. **Well formed — YES, with an explicit dependency.** \(s=ct\) is a real-valued function for every real \(c\). Its use as an interchangeable coordinate requires \(c\ne0\), supplied by N4b.
2. **True —** — A definition.
3. **Agreement — AGREES** on the expression and order of the four entries.
4. **Uncarried —** The units and physical interpretation of the clock and speed are supplied by the sentence.

## N4b — MATHEMATICS

1. **Well formed — YES.** Positive, negative and zero values of \(c\) are covered.
2. **True — TRUE.**

In the order \((x,y,z,t)\), the matrix is

\[
D=\operatorname{diag}(1,1,1,c),\qquad \det D=c.
\]

For \(c\ne0\),

\[
D^{-1}=\operatorname{diag}(1,1,1,1/c).
\]

Both composites are the identity.

For \(c=0\), all points \((x,y,z,t)\) with the same first three entries have the same image. The image has dimension three and is exactly \(s=0\).

For the complete coordinate change from the original order, my matrix is

\[
A=
\begin{pmatrix}
0&1&0&0\\
0&0&1&0\\
0&0&0&1\\
c&0&0&0
\end{pmatrix}.
\]

Its determinant is

\[
(-1)^3c=-c.
\]

Both printed determinants agree.

3. **Agreement — M SAYS MORE.** The sentence uses the physical speed. The result covers every nonzero real scaling, proves smooth invertibility and describes failure at zero.
4. **Uncarried —** Why the chosen clock represents time and why the axes have the stated physical units.

## N4c — DEFINITION

1. **Well formed — YES as a symbolic identification.** The value and units of \(C\) cannot be independently checked from the referenced register.
2. **True —** — A definition.
3. **Agreement — AGREES** on identifying \(c\) with the named speed.
4. **Uncarried —** Its numerical magnitude, the reference clock and the assignment of physical units.

### S4 DIFFERENCE

**Right.**

For \(c>0\), the full coordinate change reverses orientation. For \(c<0\), it preserves orientation. The latter case is an additional mathematical consequence outside the physical wording of S4.

The claim concerning a particular reference clock rests on an unavailable page.

## N5a — MATHEMATICS

1. **Well formed — YES.** The dimensions are real manifold dimensions.
2. **True — TRUE.**

\[
\dim U(1)=1,\qquad
\dim SU(2)=2^2-1=3,\qquad
\dim SU(3)=3^2-1=8.
\]

Therefore

\[
1+3+8=12=\dim G=\dim G/H.
\]

All printed values agree.

3. **Agreement — AGREES** with the internal count in S5.
4. **Uncarried —** The thirteen- and sixteen-dimensional counts, the event coordinates and their units. These require other items.

## N5b — MATHEMATICS

1. **Well formed — YES** under the usual convention of manifolds of specified dimension without boundary. This is the convention used throughout the document.
2. **True — TRUE.**

For arbitrary specified dimensions \(a,b\), the product of chart domains is mapped onto an open subset of \(\mathbb R^{a+b}\). The transition maps are products of smooth transition maps.

The example

\[
(x,y)\longmapsto(x+y,y)
\]

has inverse \((u,v)\mapsto(u-v,v)\), determinant \(1\), and first component depending on both inputs. It is not a product of two one-variable charts.

My dimension calculations give

\[
4+12=16,\qquad 0+1+12=13.
\]

The fixed-place set is a product after the indicated coordinate permutation.

3. **Agreement — AGREES** with the two dimension counts and **M SAYS MORE** about their mathematical justification.
4. **Uncarried —** That all sixteen arguments constitute globally independent real coordinates, if the sentence is read that way.

## N5c — MATHEMATICS

1. **Well formed — YES.** Compactness, nonemptiness, Hausdorffness and absence of boundary follow from N9f and N9g.
2. **True — TRUE.**

The first proof correctly excludes a nonempty compact open subset of the connected space \(\mathbb R^{12}\).

The stronger proof correctly applies invariance of domain in charts. A continuous injection would give a compact open image, which is impossible.

The cardinality assertion also holds. One nonempty chart gives the lower bound \(|\mathbb R^{12}|\). The surjection from \(G\), a subset of a finite-dimensional real ambient space, gives the upper bound. Hence

\[
|G/H|=|\mathbb R^{12}|.
\]

Each equivalence class has exactly nine representatives.

3. **Agreement — M SAYS MORE.** S5 counts coordinates. N5c distinguishes local coordinates, discontinuous global labellings and representatives.
4. **Uncarried —** A global continuous naming by twelve real numbers is excluded by the mathematics itself.

### S5 DIFFERENCE

**Right.**

The distinction between the two meanings of thirteen dimensions is arithmetically correct.

| Interpretation | Document | My calculation |
|---|---:|---:|
| Fixed spatial point | 13 | \(1+12=13\) |
| Older allocation | 13 | \(4+9=13\) |
| Restored spatial coordinates | 16 | \(13+3=16\) |

The older allocation of nine internal directions is supplied as a report from another document. N2a does not derive it.

One further distinction is missing. A function on the sixteen-dimensional manifold need not use sixteen independently varying arguments. The count describes its domain and places no requirement of nonconstant dependence on every coordinate.

## N6a — MATHEMATICS

1. **Well formed — YES.** The real dimensions and the matrix conditions are specified.
2. **True — TRUE.**

For every integer \(n\geq1\), a skew-Hermitian matrix has

\[
n+2\frac{n(n-1)}2=n^2
\]

independent real entries.

The imaginary trace can attain every purely imaginary value, for example through \(\operatorname{diag}(ir,0,\ldots,0)\). Setting it to zero removes exactly one real dimension.

Thus

\[
\dim SU(n)=n^2-1.
\]

| Quantity | Document | My calculation |
|---|---:|---:|
| \(SU(1)\), general formula | 0 | \(1^2-1=0\) |
| \(SU(2)\) | 3 | \(4-1=3\) |
| \(SU(3)\) | 8 | \(9-1=8\) |
| Diagonal part of \(\mathfrak{su}(3)\) | 2 | \(3-1=2\) |
| Off-diagonal part | 6 | \(2\binom32=6\) |
| \(U(1)\) | 1 | 1 |

The exponential and derivative arguments are valid.

For the second calculation, the columns of

\[
A=\begin{pmatrix}a&-\bar b\\b&\bar a\end{pmatrix}
\]

have squared norms \(|a|^2+|b|^2=1\) and inner product zero. Its determinant equals one. The determinant of the version with second column multiplied by \(\lambda\) equals \(\lambda\), forcing \(\lambda=1\).

Both directions of the correspondence are restrictions of real-linear maps. In particular, the presence of complex conjugation does not obstruct real linearity.

The v0.6 correction succeeds.

3. **Agreement — M SAYS LESS** concerning the amplitude column and **M SAYS MORE** concerning arbitrary \(n\) and the diffeomorphism with \(S^3\).
4. **Uncarried —** The amplitude interpretation, the selected harmonics, the fixed right index and the physical interpretation of the rotations and mixing directions.

### S6 DIFFERENCE

**Right, although the amplitude numbers can be checked conditionally elsewhere in the document.**

For the defining complex representations used later,

\[
\dim_{\mathbb C}\mathbb C=1,\quad
\dim_{\mathbb C}\mathbb C^2=2,\quad
\dim_{\mathbb C}\mathbb C^3=3.
\]

These reproduce the three stated amplitude counts. N18b gives the product \(2\cdot3=6\) and its multiplicity. N6a alone does not derive those representation choices.

---

# 4. The internal space

## N7 — MODEL PREMISE

1. **Well formed — YES.** The quotient set and product are defined.
2. **True —** — A starting premise.
3. **Agreement — M SAYS LESS** about the matter profile and **M SAYS MORE** by specifying a global product.
4. **Uncarried —** The existence, form, regularity and values of the profile.

### S7 DIFFERENCE

**Right.**

The same abstract space over every event does not by itself imply a specified global product identification. The document explicitly takes that identification as a premise.

Neither the equality of metrics at different events nor the regularity of a profile follows from N7.

### S8 DIFFERENCE

**Right.**

The two generator supports and the dimension count follow from N9 and N11. The number twelve follows from the group dimensions and the finite free action. It does not follow from having two generators alone.

For the smooth quotient conclusion, the action also has the smoothness and properness available in this particular construction.

## N9a — DEFINITION

1. **Well formed — YES.** The relation is understood as the set of pairs \((g,gh)\) with \(h\in H\).
2. **True —** — A definition.
3. **Agreement — AGREES** with the identification specified by S9.
4. **Uncarried —** Finiteness, commutation, order, the number of representatives and the dimension are established separately.

## N9a′ — MATHEMATICS

1. **Well formed — YES.** The subgroup definition gives the identity, inverses and closure.
2. **True — TRUE.** Reflexivity uses \(e\), symmetry uses \(h^{-1}\), and transitivity uses \(hh'\). The proof covers every pair of group elements.
3. **Agreement — M SAYS MORE.** It verifies that the stated identification defines equivalence classes.
4. **Uncarried —** The numerical claims of S9, supplied by subsequent items.

## N9b — MATHEMATICS

1. **Well formed — YES.**
2. **True — TRUE.**

\[
|\zeta|^2=\frac14+\frac34=1,
\]

\[
\det\Delta=\zeta\zeta^{-1}=1,
\qquad
\det(\zeta I_3)=\zeta^3=1.
\]

The identity matrices have determinant one and the electric entries have absolute value one.

3. **Agreement — M SAYS MORE.** It verifies membership required by the displayed definitions.
4. **Uncarried —** All subsequent assertions about the subgroup.

## N9c — MATHEMATICS

1. **Well formed — YES.** All integer exponents are covered.
2. **True — TRUE.**

My multiplication gives

\[
h_1h_2=h_2h_1=(\Delta,\zeta^2I_3,\zeta)
\]

and

\[
h_1^3=h_2^3=e.
\]

For all \(a,b\in\mathbb Z\),

\[
h_1^ah_2^b=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
\]

Negative powers follow by inversion.

Both generators differ from the identity, so their orders are exactly three.

3. **Agreement — AGREES** on commutation and orders and **M SAYS MORE** by providing all integer powers.
4. **Uncarried —** The representative and dimension counts, supplied separately.

## N9d — MATHEMATICS

1. **Well formed — YES.** The use of commutativity concerns the subgroup generated by the commuting elements. The ambient group need not be commutative.
2. **True — TRUE.**

The full independent enumeration follows. The three middle columns are exponents of \(\Delta,\zeta I_3,\zeta\), respectively, reduced modulo three.

| Index | \((a,b)\) | Spin | Colour | Electric | Element |
|---:|---|---:|---:|---:|---|
| 0 | \((0,0)\) | 0 | 0 | 0 | \(e\) |
| 1 | \((0,1)\) | 0 | 1 | 1 | \(h_2\) |
| 2 | \((0,2)\) | 0 | 2 | 2 | \(h_2^2\) |
| 3 | \((1,0)\) | 1 | 1 | 0 | \(h_1\) |
| 4 | \((1,1)\) | 1 | 2 | 1 | \(h_1h_2\) |
| 5 | \((1,2)\) | 1 | 0 | 2 | \(h_1h_2^2\) |
| 6 | \((2,0)\) | 2 | 2 | 0 | \(h_1^2\) |
| 7 | \((2,1)\) | 2 | 0 | 1 | \(h_1^2h_2\) |
| 8 | \((2,2)\) | 2 | 1 | 2 | \(h_1^2h_2^2\) |

All nine are distinct.

I also recomputed all 81 ordered products. Entries refer to the indices above.

| \(\cdot\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 1 | 1 | 2 | 0 | 4 | 5 | 3 | 7 | 8 | 6 |
| 2 | 2 | 0 | 1 | 5 | 3 | 4 | 8 | 6 | 7 |
| 3 | 3 | 4 | 5 | 6 | 7 | 8 | 0 | 1 | 2 |
| 4 | 4 | 5 | 3 | 7 | 8 | 6 | 1 | 2 | 0 |
| 5 | 5 | 3 | 4 | 8 | 6 | 7 | 2 | 0 | 1 |
| 6 | 6 | 7 | 8 | 0 | 1 | 2 | 3 | 4 | 5 |
| 7 | 7 | 8 | 6 | 1 | 2 | 0 | 4 | 5 | 3 |
| 8 | 8 | 6 | 7 | 2 | 0 | 1 | 5 | 3 | 4 |

The table is symmetric. The inverse pairs are

\[
(1,2),\quad(3,6),\quad(4,8),\quad(5,7).
\]

Every nonidentity element has order three.

The map from \((\mathbb Z/3)^2\) preserves multiplication by componentwise addition, is injective by the spin and electric entries, and is surjective by generation.

3. **Agreement — M SAYS MORE.** It proves the precise group isomorphism.
4. **Uncarried —** The covering and smooth manifold assertions.

## N9e — MATHEMATICS

1. **Well formed — YES.** “Without fixed points” is explicitly expressed as freeness for nonidentity elements.
2. **True — TRUE.**

\[
gh=g\implies g^{-1}gh=g^{-1}g\implies h=e.
\]

Similarly \(gh=gh'\) implies \(h=h'\). The nine representatives therefore occur at every point.

The paths in N11c supply all nine endpoints after multiplication by \(g\).

3. **Agreement — AGREES** with the representative count and **M SAYS MORE** by establishing freeness and reachability.
4. **Uncarried —** Any count of whole turns along a path.

## N9f — MATHEMATICS

1. **Well formed — YES.** The quotient topology is specified. The identity neighbourhood may be chosen inside a chart domain.
2. **True — TRUE.**

The dimension calculation is \(3+8+1=12\).

Choose an identity neighbourhood \(U\) with

\[
U^{-1}U\cap H=\{e\}.
\]

Such a neighbourhood exists by continuity and finiteness of \(H\). Shrinking it to a chart neighbourhood preserves this property.

The disjointness and injectivity calculations are correct. For every open \(V\subset G\),

\[
\pi^{-1}(\pi(V))=\bigcup_{h\in H}Vh
\]

is open.

The repaired transition calculation can be checked explicitly. On an overlap set put

\[
a(\xi)=s_1(\xi)^{-1}s_2(\xi).
\]

This is continuous and takes values in the finite discrete set \(H\). It is locally constant. Thus near every overlap point,

\[
s_2=R_h\circ s_1
\]

for a fixed \(h\), and the transition is precisely

\[
\varphi_2\circ R_h\circ\varphi_1^{-1}.
\]

It is smooth.

The finite free action is proper. The cited quotient theorem applies. Second countability also follows from the open surjection from a second-countable space.

The nine disjoint sheets and the dimension twelve follow.

**The v0.6 repair succeeds.**

3. **Agreement — M SAYS MORE.** It proves the local smooth structure and covering properties that support S9.
4. **Uncarried —** The physical interpretation of the twelve directions.

## N9g — MATHEMATICS

1. **Well formed — YES.**
2. **True — TRUE.**

The matrix groups are closed and bounded in finite-dimensional real ambient spaces. Their product is compact.

For the path calculation, write

\[
\sum_{j=1}^n\theta_j=2\pi m,\qquad m\in\mathbb Z.
\]

Replacing \(\theta_1\) by \(\theta_1-2\pi m\) preserves the matrix and makes the angle sum zero. The path has determinant

\[
\exp\left(it\sum_j\theta_j\right)=1
\]

at every \(t\).

Thus \(G\) is path-connected. Its continuous image \(G/H\) is compact and path-connected.

3. **Agreement — M SAYS MORE.** These properties exceed S9 and strengthen the connectedness assertion of S10.
4. **Uncarried —** No further assertion about closed paths follows from compactness alone.

## N9h — MATHEMATICS

1. **Well formed — YES.** The three different claims about products are distinguished.
2. **True — TRUE.**

**Subgroup calculation.** A factorwise product subgroup containing \(h_1\) would contain \((\Delta,I_3,1)\). The exponent table forces \(a=1,b=0\) modulo three, giving colour entry \(\zeta I_3\). The required element is absent.

**Part (a).** Equality of partitions into cosets would imply equality of the classes containing \(e\), hence equality of the subgroups. The product subgroup possibility has been excluded.

**Part (b).** For an equivariant injection, the stabilizers of a point and its image coincide. The stabilizer of \(\pi(e)\) is \(H\), whereas a point in the proposed product has stabilizer

\[
S_0H_SS_0^{-1}\times U_0H_CU_0^{-1}\times H_U.
\]

This contradicts the subgroup calculation. The image of any equivariant map from the nonempty transitive source into this transitive target is the whole target.

**Part (c).** All displayed matrices have determinant one.

My independent multiplication gives

\[
\begin{aligned}
\operatorname{diag}(\Delta,1)
\operatorname{diag}(1,\Delta^{-1})
&=\operatorname{diag}(\zeta,\zeta^{-2},\zeta)\\
&=\zeta I_3.
\end{aligned}
\]

Consequently

\[
\Lambda(S\Delta^a)=\zeta^a\Lambda(S),
\qquad
\Theta(\zeta^bu)=\zeta^{-b}\Theta(u).
\]

For every one of the nine pairs,

\[
\begin{aligned}
&\zeta^{a+b}U
(\zeta^a\Lambda(S))^{-1}
\zeta^{-b}\Theta(u)\\
&=U\Lambda(S)^{-1}\Theta(u).
\end{aligned}
\]

The third component is unchanged because

\[
(\zeta^bu)^3=u^3.
\]

For the inverse, changing the two choices multiplies its middle component by \(\zeta^{a+b}\), exactly as required by N9c.

The two compositions cancel the factors in their printed order. No commutation of \(\Lambda(S)\) with \(\Theta(u)\) is needed.

Local smooth choices of representatives and cube roots establish smoothness of both maps.

The complete statement, including the distinction between bare product structure and equivariance, holds.

3. **Agreement — M SAYS MORE.** S9 specifies the identification. N9h establishes its exact implications for three different notions of separation.
4. **Uncarried —** No assertion about physical independence or interaction follows solely from these product calculations.

## N9i — MATHEMATICS

1. **Well formed — YES.** The matrix denoted by \(i\sigma_2\) is explicitly supplied.
2. **True — TRUE.**

Associativity proves the action identity and the compatibility with right multiplication. Transitivity follows by acting on \(\pi(e)\).

For

\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\]

my calculation gives \(J^{-1}=-J\), \(J^\dagger J=I_2\), \(\det J=1\), and

\[
J\Delta J^{-1}=\Delta^{-1}.
\]

The conjugate of \(h_1\) therefore has exponents

\[
(2,1,0)
\]

in spin, colour and electric position. The table shows that the element with spin exponent two and electric exponent zero has colour exponent two. Hence the conjugate is outside \(H\).

The conclusion concerns the natural quotient multiplication.

3. **Agreement — M SAYS MORE.** The result includes transitivity and failure of normality.
4. **Uncarried —** No other group structure on the bare manifold is excluded by this proof.

### S9 DIFFERENCE

**Right.**

The spin and electric entries recover separately \(a,b\pmod3\). The colour entry recovers \(a+b\pmod3\).

One further qualification is needed. At an arbitrary base representative \(g\), these powers are read from the relative element \(g^{-1}g'\). An endpoint \(g'\) with no specified starting representative does not itself determine the relative powers.

The statements about the quotient, the covering, the bare manifold and the action agree with the calculations.

The phrase concerning use of a spin matrix, colour matrix and electric angle at every event is supplied as a choice of representative variables. It does not establish a continuously chosen representative over the entire quotient.

### S10 DIFFERENCE

**Right.**

The nine right translations are distinct because evaluation at \(e\) distinguishes them.

Left and right multiplications commute exactly,

\[
L_kR_h(g)=kgh=R_hL_k(g).
\]

The mathematics additionally proves transitivity, path-connectedness and failure of normality.

---

# 5. Closed paths

## N11a — DEFINITIONS

1. **Well formed — YES.** A moving factor is defined by nonconstancy. The return is defined through the uniquely based lift supplied by N11b.
2. **True —** — Definitions.
3. **Agreement — M SAYS MORE.** The definitions give a precise meaning to the informal trips of S11.
4. **Uncarried —** A time period and the relationship between repeated internal trips and time.

## N11b — MATHEMATICS

1. **Well formed — YES.** The starting representative is fixed and the path is defined on the interval required by section 0.
2. **True — TRUE.**

The covering gives existence and uniqueness of the lift. Its endpoint belongs to \(gH\), and cancellation makes \(h\) unique.

For the lift starting at \(gh'\), the endpoint is

\[
ghh'=gh'h
\]

because \(H\) is commutative.

In general the representative change would conjugate the return by \(h'\). Here that conjugation is trivial.

The converse follows directly by projection. Right multiplication by a fixed invertible matrix preserves constancy and nonconstancy in each factor.

3. **Agreement — M SAYS MORE.** It establishes lift uniqueness, converse construction and independence of representative.
4. **Uncarried —** The physical significance of the trips and any time-period condition.

## N11c — MATHEMATICS

1. **Well formed — YES.** Integer powers, all possible residues and the identity endpoint are covered.
2. **True — TRUE.**

For the displayed path, the spin determinant is

\[
e^{2\pi ir_St/3}e^{-2\pi ir_St/3}=1.
\]

The colour determinant is

\[
e^{2\pi ir_Ct/3}
e^{2\pi ir_Ct/3}
e^{-4\pi ir_Ct/3}=1.
\]

The electric entry has absolute value one and determinant \(e^{2\pi ir_Ut/3}\) as a one-by-one matrix.

At \(t=1\),

\[
e^{-4\pi ir_C/3}
=e^{2\pi ir_C/3}e^{-2\pi ir_C}
=\zeta^{r_C}.
\]

A component with residue zero is constant. Each component with residue one or two has distinct endpoints.

My independent special-case calculations are

| Element | Document's required factors | My exponents | My required factors |
|---|---|---|---|
| \(h_1\) | Spin, colour | \((1,1,0)\) | Spin, colour |
| \(h_2\) | Colour, electric | \((0,1,1)\) | Colour, electric |
| \(h_1h_2^{-1}\) | Spin, electric | \((1,0,2)\) | Spin, electric |
| \(h_1h_2\) | All three | \((1,2,1)\) | All three |

For the identity, all three residues are zero and the construction gives the constant path.

3. **Agreement — M SAYS MORE.** It proves necessity and provides a path attaining exactly the required support for every return.
4. **Uncarried —** A time period or any relation to motion in \(E\).

## N11d — MATHEMATICS

1. **Well formed — YES.** The distinction between required movement and actual movement is explicit.
2. **True — TRUE.**

The complete enumeration gives

| Required factors | Document | My count |
|---|---:|---:|
| None | 1 | 1 |
| Exactly one | 0 | 0 |
| Spin and colour | 2 | 2 |
| Colour and electric | 2 | 2 |
| Spin and electric | 2 | 2 |
| All three | 2 | 2 |

Thus \(2+2+2+2=8\) nonidentity elements.

For the additional-loop calculation, if the component is a constant \(c\) and \(\ell\) is nonconstant, then \(c\ell(t)\) is nonconstant by cancellation.

If the original component is \(cL(t)\), pointwise multiplication by \(L(t)^{-1}\) produces \(c\).

For a spin loop based at \(J=i\sigma_2\), the endpoint relative to the new start is

\[
(J^{-1}\Delta J,\zeta I_3,1)
=(\Delta^{-1},\zeta I_3,1)\notin H.
\]

The electric example \(e^{2\pi it}\) is nonconstant and has identical endpoints.

The v0.3 qualifications are mathematically sufficient.

3. **Agreement — M SAYS MORE.** It classifies all returns and explains when additional movement can occur.
4. **Uncarried —** Any requirement that a particular path move in exactly the minimum number of factors.

## N11e — MATHEMATICS

1. **Well formed — YES.** Nonnegative repetitions, including zero, and complex vector-valued maps are covered.
2. **True — TRUE.**

The two lifted endpoints give

\[
g\longmapsto gk_1\longmapsto gk_1k_2.
\]

For every \(m\geq0\),

\[
(h_1^ah_2^b)^m=h_1^{ma}h_2^{mb}.
\]

For a nonidentity element this equals \(e\) exactly when \(3\mid m\). For the identity it holds for every \(m\).

My repetition check gives

| \(m\) | Return for \(k\ne e\) |
|---:|---|
| 0 | \(e\) |
| 1 | \(k\) |
| 2 | \(k^{-1}\) |
| 3 | \(e\) |
| 4 | \(k\) |

For the character test, the induction uses associativity, the two generator identities, and the homomorphism property. Inverses need no additional hypothesis because \(h_i^{-1}=h_i^2\).

3. **Agreement — M SAYS MORE** for the stated return and transformation tests. **M SAYS LESS** if the sentence intends an unrestricted statement about every possible test.
4. **Uncarried —** The assertion that merely checking generators settles an arbitrary predicate and the assertion about a common period in time.

### S11 DIFFERENCE

**Right.**

The qualification concerning preservation under products is sufficient. The v0.5 removal of the purported necessary condition is justified.

One additional distinction is missing. Equality of the return after three repetitions does not establish that the threefold path contracts to a point. It establishes closure of its lift.

The section establishes independence of movement from the representative, which the DIFFERENCE line does not explicitly mention.

## N12 — MATHEMATICS

1. **Well formed — YES.** The leg count includes zero, the displacement order is specified, and the lift fixes the total endpoint.
2. **True — TRUE.**

For arbitrary \(m\geq1\),

\[
\begin{aligned}
d_1\cdots d_m
&=(g_0^{-1}g_1)(g_1^{-1}g_2)\cdots
(g_{m-1}^{-1}g_m)\\
&=g_0^{-1}g_m\\
&=h.
\end{aligned}
\]

For \(m=0\), \(g_0=gh=g\), so \(h=e\).

Order matters in general even with the required final endpoint.

For an explicit two-leg instance, put

\[
d_1=(J,I_3,1),\qquad d_2=d_1^{-1}h_1.
\]

Then

\[
d_1d_2=h_1
\]

whereas

\[
d_2d_1=(\Delta^{-1},\zeta I_3,1)\notin H.
\]

Both legs can be realized by paths because \(G\) is path-connected.

3. **Agreement — AGREES** on the ordered displacement identity. The extension to zero legs and the warning about reordering are additional mathematical content.
4. **Uncarried —** None in the central displacement assertion.

### S12 DIFFERENCE

**Right about the central identity.** “None” overlooks the explicit zero-leg extension and the general warning concerning permutations of the legs.

---

# 6. Metrics

## N13a — DEFINITION

1. **Well formed — YES.** The real coefficients, positive lengths and normalized generators are specified. The quadratic expression determines the associated symmetric bilinear form by polarization.
2. **True —** — A definition.
3. **Agreement — AGREES** with the spin and colour normalization of S13 and S14. **M SAYS SOMETHING ELSE** for the literal all-representation interpretation of S14.
4. **Uncarried —** An identification of the electric generator \(i\) with the generator obtained by imposing the same trace normalization in dimension one.

The named Pauli and Gell-Mann choices use their conventional matrix normalizations. Their entries are not all printed, although the abstract conditions suffice for the metric definition.

## N13a′ — MATHEMATICS

1. **Well formed — YES.** The bases are real bases of the Hermitian traceless spaces. The sign convention for the Laplacian is explicit.
2. **True — TRUE.**

Multiplication by \(i\) identifies each real space of Hermitian traceless matrices with the corresponding skew-Hermitian traceless space.

The dimensions are therefore three and eight. Orthonormality supplies linear independence and the dimension counts supply spanning.

For every \(n\in\mathbb Z\),

\[
\frac{d^2}{d\theta^2}e^{in\theta}
=-n^2e^{in\theta}.
\]

The first eigenvalue is therefore

\[
\frac{n^2}{R_E^2}.
\]

For a one-by-one Hermitian matrix \(T\in\mathbb R\),

\[
2T^2=1
\iff
T=\pm\frac1{\sqrt2}.
\]

The angle and parameter satisfy

\[
\theta=\pm\frac a{\sqrt2},\qquad da^2=2\,d\theta^2.
\]

The alternative squared length and eigenvalue are exactly

\[
2R_E^2d\theta^2,\qquad
\frac{n^2}{2R_E^2}.
\]

| Winding | First convention | Literal trace convention |
|---:|---:|---:|
| 0 | \(0\) | \(0\) |
| \(1,-1\) | \(1/R_E^2\) | \(1/(2R_E^2)\) |
| \(2,-2\) | \(4/R_E^2\) | \(2/R_E^2\) |
| \(3,-3\) | \(9/R_E^2\) | \(9/(2R_E^2)\) |

The v0.5 treatment of both signs is correct.

3. **Agreement — M SAYS MORE.** It derives the consequences of two possible readings and shows their exact factor-of-two difference.
4. **Uncarried —** Which interpretation the original source intended. The additional harmonic expression is attributed to a page unavailable here.

## N13b — MATHEMATICS

1. **Well formed — YES.** All radii are positive, and the quotient maps, curves and tangent spaces have been supplied.
2. **True — TRUE.**

For the spin component,

\[
\begin{aligned}
\operatorname{tr}(Y_S^2)
&=-\sum_{j,k}s_js_k\operatorname{tr}(T_jT_k)\\
&=-\frac12\sum_js_j^2.
\end{aligned}
\]

The colour calculation is identical with eight coefficients.

Thus the coefficients \(-2R_S^2\) and \(-2R_C^2\) are correct.

Along \(g\exp(tY)\), the left-translated velocity is \(Y\), giving constant speed \(\sqrt{B(Y,Y)}\). The signed-angle length is \(R|\theta|\).

Right translation gives

\[
(gk)^{-1}vk=k^{-1}(g^{-1}v)k.
\]

Trace invariance proves the required preservation of squared lengths.

The precise differential identity underlying the descent is

\[
d\pi_{gh}\circ dR_h|_g=d\pi_g.
\]

The quotient distance calculation gives

\[
d_{G/H}(\pi(a),\pi(b))
=\min_{h\in H}d_G(a,bh).
\]

Each curve lifts with the same length, and every candidate endpoint projects correctly.

The inequality can be strict. Take \(a=e,b=h_1\). The quotient distance is zero, whereas the distance in \(G\) is positive.

Both manifolds are compact, connected Riemannian manifolds. Their associated distances give complete metric spaces. Hopf–Rinow supplies an attaining curve in each case.

The v0.5 repair succeeds.

3. **Agreement — M SAYS MORE.** The argument establishes basis independence, constant speeds, descent, distance minimization and existence of shortest curves.
4. **Uncarried —** Any unique selection of the three positive lengths.

## N15a — MATHEMATICS

1. **Well formed — YES.** Invariance is specified as invariance under all left multiplications by \(G\). The relevant tangent-space split is defined.
2. **True — TRUE.**

For \(h\in H\), the change of representative acts on left-translated tangent vectors as \(\operatorname{Ad}(h^{-1})\). Quantifying over all \(h\) is equivalent to quantifying over their inverses.

The stabilizer at \(\pi(e)\) is \(H\). The displayed exponential calculation gives its tangent action as \(\operatorname{Ad}(h)\). This establishes both directions of the metric correspondence.

My conjugation calculation gives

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

The rotation has

\[
\cos(4\pi/3)=-\frac12,\qquad
\sin(4\pi/3)=-\frac{\sqrt3}{2}.
\]

The rotation matrix in the usual oriented real coordinates is

\[
R=
\begin{pmatrix}
-\frac12&\frac{\sqrt3}{2}\\
-\frac{\sqrt3}{2}&-\frac12
\end{pmatrix}.
\]

Its characteristic polynomial is \(x^2+x+1\), and

\[
\det(R-I)=3.
\]

Hence no nonzero vector of the plane is fixed.

For

\[
M=\begin{pmatrix}a&b\\b&d\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

the equation \(MJ=JM\) gives \(b=0\) and \(a=d\).

The mixed block vanishes because \(R-I\) is invertible.

The remaining dimension and parameter counts are

| Quantity | Document | My calculation |
|---|---:|---:|
| Rotating plane | 2 | 2 |
| Fixed complement | 10 | \(1+8+1=10\) |
| Symmetric complement entries | 55 | \(10(10+1)/2=55\) |
| Plane entries after invariance | 1 | 1 |
| Total | 56 | \(55+1=56\) |

Positive definiteness restricts these parameters to an open subset of the indicated real space. Its dimension remains 56.

Finally,

\[
Y_S^2=-|w|^2I_2
\]

gives

\[
-2R_S^2\operatorname{tr}(Y_S^2)
=4R_S^2|w|^2.
\]

All printed numerical factors agree.

3. **Agreement — AGREES** with the metric classification in S15 and **M SAYS MORE** by proving its exact connection with the quotient action.
4. **Uncarried —** A choice among the 56 parameters and any physical interpretation of the resulting lengths.

## N15b — MATHEMATICS

1. **Well formed — YES**, using the normalized generator coordinates identified in the item. The source values are supplied in the excerpt.
2. **True — TRUE.**

### Positivity and inverse

Write \(s=Y^{\mathsf T}Y\). Then

\[
(YY^{\mathsf T})^2=sYY^{\mathsf T}.
\]

The coefficient left after multiplying the two proposed inverse matrices is

\[
\frac1\alpha-\frac1{\alpha+s}
-\frac{s}{\alpha(\alpha+s)}
=\frac{\alpha+s-\alpha-s}{\alpha(\alpha+s)}
=0.
\]

Therefore

\[
M^{-1}
=\frac1\alpha\left(I_{12}
-\frac{YY^{\mathsf T}}{\alpha+s}\right).
\]

The calculation holds for any real column \(Y\) and \(\alpha>0\). More generally the inverse formula holds whenever \(\alpha\ne0\) and \(\alpha+s\ne0\).

In the stated dimension, if \(\alpha\leq0\), choose a nonzero \(x\) orthogonal to \(Y\). Then \(x^{\mathsf T}Mx=\alpha\|x\|^2\leq0\). The document's positivity qualification is correct.

The spin coordinates of \(Y\) vanish. Both matrices therefore have the required invariant spin block and no spin cross terms.

### Exact numerical recomputation

| Quantity | Document | My calculation |
|---|---:|---:|
| \(\alpha\) | \(12/73\) | \(12/73\) |
| \(506^2\) | Implicit | \(256036\) |
| \(p^2\) | \(506^2-1\) | \(256035\) |
| \(140098^2\) | Implicit | \(19627449604\) |
| \(q^2\) | \(140098^2-1\) | \(19627449603\) |
| \(p^2+q^2\) | \(19627705638\) | \(19627705638\) |
| \(p^2q^2\) | \(5025314059104105\) | \(5025314059104105\) |
| \(49(p^2+q^2)\) | \(961757576262\) | \(961757576262\) |

The exact unsimplified quantities are

\[
p=\sqrt{256035},\qquad q=\sqrt{19627449603},
\]

\[
m=\frac{\sqrt{256035}+\sqrt{19627449603}}3.
\]

For \(D\),

\[
\operatorname{tr}D=p+q-3m=0.
\]

Also,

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
s
&=2\operatorname{tr}(D^2)+\frac{m^2}{4}\\
&=2(p^2+q^2)-\frac{23}{4}m^2\\
&=\frac{49(p^2+q^2)-46pq}{36}\\
&=\frac{961757576262-
46\sqrt{5025314059104105}}{36}.
\end{aligned}
\]

Every printed coefficient agrees.

### Exact bounds

With

\[
A=961757576262,\qquad B=5025314059104105,
\]

my integer calculations are

\[
46^2B=10633564549064286180.
\]

For the lower bound \(L=26624907266\),

\[
A-36L=3260914686,
\]

\[
3260914686^2=10633564589370478596.
\]

The positive difference from \(46^2B\) is

\[
40306192416.
\]

For the upper bound \(U=26624907267\),

\[
A-36U=3260914650,
\]

\[
3260914650^2=10633564354584622500.
\]

The positive difference between \(46^2B\) and this square is

\[
194479663680.
\]

Both quantities being squared are positive. The comparisons therefore prove exactly

\[
\boxed{26624907266<Y^{\mathsf T}Y<26624907267}.
\]

The wider bounds \(10^{10}<Y^{\mathsf T}Y<10^{11}\) also hold.

### Mixed entries

Since \(m>0\) and \(D\ne0\), at least one \(d_c\ne0\). For that coordinate,

\[
M_{cE}=\frac m2d_c\ne0,
\]

\[
(M^{-1})_{cE}
=-\frac{md_c}{2\alpha(\alpha+s)}\ne0.
\]

Thus both matrices contain the claimed cross terms.

The report about a previous numerical calculation using finite precision is documentary. Its particular implementation cannot be reproduced from the message. The displayed exact identity needs no such calculation.

3. **Agreement — M SAYS MORE.** S15 classifies the family. N15b verifies a separate, fully specified example and its inverse.
4. **Uncarried —** The source's reason for choosing \(\alpha,p,q\), the source's wider calculation and any assertion that this is the uniquely selected metric.

## N15c — NOT FIXED

1. **Well formed — YES.** The metric family and the alternatives can be distinguished.
2. **True —** — The supplied mathematics does not choose one member of the family.
3. **Agreement — M SAYS MORE.** It distinguishes a family, particular choices and the absence of a unique selection.
4. **Uncarried —** The quoted joint-fit claims. Neither the data nor the proofs of those claims are supplied.

The equal-radius choice is a one-parameter subfamily of the three-parameter orthogonal family.

## N15d — NOT FIXED

1. **Well formed — YES** as a report of conditional numerical estimates. The partner hypothesis and \(v=c\) are named.
2. **True —** — No numerical determination of the three lengths follows from the supplied mathematics.
3. **Agreement — M SAYS MORE.** S13 and S14 introduce lengths. N15d reports conditional numerical estimates from elsewhere.
4. **Uncarried —** The derivations of the two estimates, the numerical anchors and the asserted indeterminacy of \(v/R_C\) from the quoted frequencies.

The exact unit conversions of the printed quantities are

| Printed quantity | Conversion of the printed digits |
|---|---|
| \(10\,\mathrm{meV}\) | \(10^{-2}\,\mathrm{eV}\) |
| \(17.1\,\mu\mathrm m\) per radian | \(171\times10^{-7}\,\mathrm m\) per radian |
| \(1.16\,\mathrm{pm}\) per radian | \(116\times10^{-14}\,\mathrm m\) per radian |

The two length estimates each display three significant digits. Their original unrounded values and uncertainties are absent. Nothing here permits an independent recomputation of the estimates themselves.

### S13–S15 DIFFERENCE

**Right in the mathematics.**

The following additional distinctions apply.

- An orthogonal product metric on \(G\) descends to the quotient. Its presentation as a product upstairs does not establish a factorwise quotient downstairs.
- The factor-of-two result concerns keeping the same numerical \(R_E\) while changing the parameter convention.
- The 56 parameters count the invariant metrics before any additional equivalence between metrics is imposed.
- The source's absence of a unique selection cannot be established over unavailable documents.
- The three positive lengths in N13a are independent parameters of that chosen family. Equality of the three is an additional restriction.
- The assertion that other metrics exist is mathematically valid. For example, multiplying an invariant metric by a smooth positive nonconstant function gives a metric that cannot remain invariant under the transitive action.

---

# 7. The wave

## N16a — DEFINITION

1. **Well formed — YES.** The domain, codomain and evaluation are specified. As \(E\times G/H\) is nonempty, any existing such map has a nonempty codomain.
2. **True —** — A definition.
3. **Agreement — AGREES** with an ordinary wave defined at all events and internal points. **M SAYS MORE** by specifying a general codomain.
4. **Uncarried —** Regularity, evolution, the interpretation of its values and any determination of future values from other values.

## N16b — MATHEMATICS

1. **Well formed — YES.** No topology on \(V\) is required.
2. **True — TRUE.**

For an invariant map upstairs, define its value downstairs by choosing a representative \(g\). If \(g'=gh\), its value is unchanged. This proves independence of choice.

Surjectivity gives uniqueness. Pulling the resulting map back recovers the original map, and the other composite also gives the identity.

The proof applies to any quotient set, with invariance replaced by constancy on each equivalence class. The empty cases introduce no exception.

3. **Agreement — M SAYS MORE.** The representative-independence criterion is absent from S16.
4. **Uncarried —** The physical meanings assigned to the arguments and the wave's dependence on time.

## N16c — DEFINITION

1. **Well formed — YES.** The distinction between a label, a representative and a quotient point is explicit.
2. **True —** — A definition.
3. **Agreement — M SAYS SOMETHING ELSE** if the equality in S16 is read literally. A triple labels a point through a representative.
4. **Uncarried —** Any unique coordinate interpretation of the triple.

## N16c′ — MATHEMATICS

1. **Well formed — YES.** All angular representatives and all nine subgroup elements are covered.
2. **True — TRUE.**

The nine representatives have labels

\[
\left(
\theta+\frac{2\pi b}{3}+2\pi k,\;
S\Delta^a,\;
\zeta^{a+b}U
\right),
\]

with \(a,b\in\{0,1,2\}\) and \(k\in\mathbb Z\).

The electric offsets modulo \(2\pi\) are

\[
0,\qquad \frac{2\pi}{3},\qquad\frac{4\pi}{3}.
\]

For each offset there are three spin choices. These give nine representatives.

Each representative has countably infinitely many angular labels. The union of nine such sets is countably infinite.

3. **Agreement — M SAYS MORE.** It supplies the full equivalence of labels omitted by S16.
4. **Uncarried —** Any identification of the numerical labels of a representation with the coordinates of an internal point.

### S16 DIFFERENCE

**Right.**

Additional distinctions follow.

- A point of the quotient and the label \((\theta,S,U)\) are objects of different types.
- Being defined for every \(t\) does not impose a relation among the values at different times.
- The general map of N16a has no continuity, differentiability or integrability requirement.
- The references to a separate evolution equation cannot be checked from the supplied excerpts.

## N17a — DEFINITION

1. **Well formed — YES.** The character, domain, codomain and transformation identity are defined.
2. **True —** — A definition.
3. **Agreement — M SAYS MORE** than the particular twist of S17(c). **M SAYS LESS** than the full collection of wave types in S17.
4. **Uncarried —** The real orthonormal family, its measure, the geometric construction underlying the prescribed phases and the one-form transformation.

## N17b — MATHEMATICS

1. **Well formed — YES.** The cube-root hypotheses imply \(|x|=|y|=1\).
2. **True — TRUE.**

There are three choices for each generator image,

\[
1,\;\zeta,\;\zeta^2.
\]

Every character is of the form

\[
\chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb},
\qquad r,s\in\{0,1,2\}.
\]

The nine image pairs are

\[
\begin{array}{ccc}
(1,1)&(1,\zeta)&(1,\zeta^2)\\
(\zeta,1)&(\zeta,\zeta)&(\zeta,\zeta^2)\\
(\zeta^2,1)&(\zeta^2,\zeta)&(\zeta^2,\zeta^2).
\end{array}
\]

The exponent formula respects addition modulo three. The particular character has \((r,s)=(2,0)\).

The generator conditions for \(F\) extend to every element by N11e.

3. **Agreement — M SAYS MORE.** It establishes all possible characters and uniqueness.
4. **Uncarried —** Why the particular character of the quoted source is selected.

## N17c — MATHEMATICS

1. **Well formed — YES.** The scalar and one-form cases are distinguished. The additional metric condition for the one-form norm is explicit.
2. **True — TRUE.**

For distinct characters choose \(h\) with \(\chi(h)\ne\chi'(h)\). Then

\[
(\chi(h)-\chi'(h))F(g)=0
\]

forces \(F(g)=0\) for every \(g\).

The absolute value satisfies

\[
|F(gh)|=|\chi(h)|\,|F(g)|=|F(g)|.
\]

The zero map has every character and descends.

For the one-form case,

\[
(R_h^*\beta)_g(v)=\beta_{gh}(vh).
\]

If \(\beta=\pi^*\beta_0\), then

\[
R_h^*\beta=(\pi\circ R_h)^*\beta_0
=\pi^*\beta_0=\beta.
\]

For \(h_1\), the twist gives

\[
(\zeta^{-1}-1)\beta=0,
\]

so \(\beta=0\).

For the norm, right multiplication is an isometry under the stated hypothesis. Its differential therefore induces an isometry on the corresponding complex covectors. Equivalently, an orthonormal frame is transported to an orthonormal frame, preserving the sum of squared absolute component values.

Consequently,

\[
|\beta|_{gh}=|R_h^*\beta|_g
=|\chi(h)\beta|_g=|\beta|_g.
\]

The corrected v0.6 argument establishes both assertions.

3. **Agreement — M SAYS MORE.** It proves descent obstructions, the zero exception, invariant norms and the general distinction between characters.
4. **Uncarried —** The construction of the geometric object described in S17(c), differentiation of arbitrary maps and the choice of the one-form interpretation.

## N17d — NOT FIXED

1. **Well formed — YES.** The different types are identifiable, although the fourth alternative is a pair consisting of an ordinary scalar and a twisted one-form.
2. **True —** — No unique selection is supplied by the mathematical items.
3. **Agreement — M SAYS LESS.** It summarizes the alternatives and omits the simultaneous scalar in its short description of S17(d).
4. **Uncarried —** The source's reason for changing the kind of wave and the criterion for choosing between the alternatives.

## N17e — MATHEMATICS

1. **Well formed — YES.** The two-dimensional representation is explicitly distinguished from the six-dimensional one in N18b.
2. **True — TRUE.**

For \(n=-3\) and \(n=0\),

\[
\zeta^{-3}=1,\qquad \zeta^0=1.
\]

Therefore both give the identity on \(h_2\).

For every integer \(n\),

\[
\rho_n(h_1)=\Delta
=\begin{pmatrix}\zeta&0\\0&\zeta^{-1}\end{pmatrix}.
\]

Its eigenvalues are distinct, and

\[
(\zeta-1)(\zeta^{-1}-1)
=2-(\zeta+\zeta^{-1})=3.
\]

Thus \(\Delta-I\) is invertible and its fixed space is zero.

For the coefficient function, put \(d=\rho_n(h)\xi-\xi\). Invariance implies

\[
d^\dagger A\eta=0
\]

for every complex two-by-two matrix \(A\), since the complex span contains the defining \(SU(2)\) matrices and is all such matrices.

Taking \(A=d\eta^\dagger\) gives

\[
\|d\|^2\|\eta\|^2=0.
\]

The two nonzero-vector hypotheses are used correctly.

For the twist,

\[
\rho_n(h)\xi=\overline{\chi(h)}\xi.
\]

The generator \(h_1\) requires eigenvalue \(\zeta\), whose eigenspace is \(\mathbb Ce_1\). The generator \(h_2\) requires \(3\mid n\).

My full residue calculation is

| \(n\bmod3\) | \(\rho_n(h_2)\) | Ordinary fixed space | Particular twisted space |
|---:|---|---|---|
| 0 | \(I_2\) | \(0\) | \(\mathbb Ce_1\) |
| 1 | \(\zeta I_2\) | \(0\) | \(0\) |
| 2 | \(\zeta^2I_2\) | \(0\) | \(0\) |

All printed cases agree.

3. **Agreement — M SAYS MORE.** It establishes the eigenvalue assertion, extends it to all integer windings and proves the exact twist criterion.
4. **Uncarried —** The physical identification of the two selected charges and the additional geometric and differential assertions of S17(c).

### S17 DIFFERENCE

**Substantially right.**

The missing or overstated portions are as follows.

- The claim that all other statements of S17 lack mathematics is too broad. The scalar transformation statements of (c) and (d) are covered by N16b, N17a–N17c.
- The measure, completeness, real orthonormality and differentiation assertions are indeed unsupported here.
- The existence of a flat geometric construction is not proved by the definition of a character alone in this document.
- In the complex one-form case, a pointwise covector must be attached to the relevant base point. The added qualification in v0.5 captures this.
- The character formulas permit nonzero functions in the stated two-dimensional representation under precisely the conditions of N17e. This is stronger than the summary in the DIFFERENCE line.
- No unique regularity class is selected.

---

# 8. Roles without coordinates

## N18a — MODEL PREMISE

1. **Well formed — YES**, using N3b for the manifold count.
2. **True —** — A starting allocation.
3. **Agreement — AGREES** with the absence of extra coordinates in S18. **M SAYS LESS** about how the four roles are realized.
4. **Uncarried —** The identification of flavour with copies, their mixing, the response of the whole and the two remaining responses.

The arithmetic alone does not exclude one existing coordinate from being used to describe more than one attribute.

## N18b — MATHEMATICS

1. **Well formed — YES.** The representation, tensor product, Hermitian pairing, fixed space, winding class and range of coefficient vectors are supplied. The conjugate-space correction is present.
2. **True — TRUE.**

### Fixed spaces

The representation space has dimension

\[
2\cdot3=6.
\]

For \(h_1\),

\[
\begin{aligned}
\rho_n(h_1)
&=\Delta\otimes\zeta I_3\\
&=\operatorname{diag}(\zeta^2,1)\otimes I_3.
\end{aligned}
\]

Its eigenvalue multiplicities are three for \(\zeta^2\) and three for \(1\).

For \(h_2\),

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

The complete residue check gives

| \(n\bmod3\) | \(\rho_n(h_2)\) | \(\dim_{\mathbb C}W\) | Resulting coefficient dimension |
|---:|---|---:|---:|
| 0 | \(\zeta I_6\) | 0 | 0 |
| 1 | \(\zeta^2 I_6\) | 0 | 0 |
| 2 | \(I_6\) | 3 | 18 |

More generally, for each of the nine elements,

\[
\rho_n(h_1^ah_2^b)
=\operatorname{diag}
\left(
\zeta^{2a+(n+1)b},
\zeta^{(n+1)b}
\right)\otimes I_3.
\]

When \(n\equiv2\pmod3\), the second block is always \(I_3\), and the first block is \(I_3,\zeta^2I_3,\zeta I_3\) for \(a=0,1,2\), respectively.

Thus

\[
W=e_2\otimes\mathbb C^3.
\]

### Invariance

Unitarity gives

\[
w^\dagger\rho_n((gh)^{-1})v
=(\rho_n(h)w)^\dagger\rho_n(g^{-1})v.
\]

For \(w\notin W\), choose \(h\) with \(d=\rho_n(h)w-w\ne0\).

The printed first witness \(g=e,v=d\) gives difference \(\|d\|^2>0\).

The stronger claim for every \(v\ne0\) follows from the full matrix span and \(A=dv^\dagger\).

### Span calculation

For arbitrary \(m\geq1\), the complex span of \(SU(m)\) is closed in the finite-dimensional matrix space and contains derivatives of its exponential curves at zero.

Every complex traceless matrix \(A\) decomposes as

\[
A=\frac{A-A^\dagger}{2}
+i\frac{A+A^\dagger}{2i}.
\]

Both displayed matrix components belong to \(\mathfrak{su}(m)\). Adding the identity supplies arbitrary trace.

For \(m=2,3\), the dimensions of the matrix spaces are \(4,9\), giving

\[
4\cdot9=36=6^2.
\]

The tensor-product span assertion follows.

### Independence of copies

The correction from \(W\) to \(\overline W\) is necessary. For a nonzero coefficient function \(f\),

\[
(iw)^\dagger\rho_n(g^{-1})v=-if(g),
\]

while

\[
w^\dagger\rho_n(g^{-1})(iv)=if(g).
\]

These agree with the document's two opposite signs.

In the corrected domain \(\overline W\otimes V\), the formula is complex-bilinear in the two arguments.

Writing

\[
B=\sum_{j=1}^3v_jw_j^\dagger,
\]

the zero-function hypothesis gives \(\operatorname{tr}(AB)=0\) for every \(A\). Taking \(A=B^\dagger\) establishes \(B=0\). Linear independence of the \(w_j\) gives dual vectors \(x_k\), hence

\[
Bx_k=v_k=0.
\]

The claimed injection is proved.

The resulting dimension is exactly

\[
3\cdot6=18.
\]

Left translation acts on each copy by \(v_j\mapsto\rho_n(k)v_j\), as printed.

A stronger statement also follows. Every equivariant linear map from \(V\) to scalar functions on \(G/H\) is determined by evaluation at \(\pi(e)\), and that evaluation must be an \(H\)-invariant linear functional. Conversely every such functional supplies the displayed coefficient functions. Thus the multiplicity in this representation is exactly three when \(n\equiv2\pmod3\), and zero otherwise.

3. **Agreement — M SAYS MORE** about the construction and exact count of copies. **M SAYS LESS** about flavour and the physical meaning of mixing.
4. **Uncarried —** Identification with flavour, the particular mass bases, the transition between them and the response statements of S18–S19.

## N18c — NOT STATED ON FILE

1. **Well formed — YES.** The missing mathematics is identified by the quantities and responses it would have to describe.
2. **Internal absence check — PASSES.** N27f repeats the absence. The quoted relation involving rest energy supplies no mathematical specification of what is responding, what acts on it, or the dependence of the response on the internal geometry.

The unavailable source pages prevent a wider absence check.

### S18–S19 DIFFERENCE

**Substantially right.**

The mathematical allocation and copy calculation agree with the stated qualifications.

Additional findings are as follows.

- The three copies refer to an exact representation and winding class.
- A change of basis preserves the represented function. It does not furnish an active change from one physical state to another.
- The matrix on the coefficient list generally differs from the matrix specifying the replacement basis.
- The phrase concerning independent copies at the same charge is demonstrated inside the chosen representation through its common \(u^n\) factor.
- The source's claim about mass eigenvectors requires additional matrices and their eigenspaces. None are supplied.
- The relation \(m=E_{\rm rest}/C^2\) is present as a quotation. Its applicability, treatment of binding and connection with the Geometry are not derived.
- The other assertions concerning independent measurements, external sources, calibration and polarization remain outside the mathematics supplied.

---

# 9. The author's article

## N20 — DEFINITION

1. **Well formed — YES.** The three expressions are identified using previously defined objects.
2. **True —** — A definition.
3. **Agreement — M SAYS MORE** by selecting the product and wave dependence. **M SAYS LESS** about the historical claim.
4. **Uncarried —** The duration and historical significance of the research programme, and the identification of the named physical properties with mathematical objects.

### S20 DIFFERENCE

**Right.**

The wave dependence adds content beyond identifying the internal point. The distinction between the point and the coefficients carrying copies should also be retained in evaluating “what”.

## N21a — DEFINITION

1. **Well formed — YES.** This is the usual open-cover definition of compactness.
2. **True —** — A definition.
3. **Agreement — AGREES** on the mathematical meaning of compactness.
4. **Uncarried —** All the ride interpretations, dimensional counts and closure properties of paths.

## N21b — MATHEMATICS

1. **Well formed — YES.**
2. **True — TRUE.**

Compactness follows from N9g.

For any path

\[
\gamma(t)=(X,\xi(t)),
\]

the event projection is \(X\) for every \(t\), so the starting and ending events agree.

No compactness assumption is needed for this second conclusion. No equality of \(\xi(0)\) and \(\xi(1)\) follows.

3. **Agreement — M SAYS LESS.** It establishes return to the same event for the stipulated constant event projection.
4. **Uncarried —** That an arbitrary internal path is a circle, that it closes, or that remaining at the same event follows from compactness.

## N21c — MATHEMATICS

1. **Well formed — YES.** The twelve generators, their factor assignments and the scaling from real parameters to \([0,1]\) are specified. The conventional Pauli and Gell-Mann matrix notation is used.
2. **True — TRUE.**

### Part (i) — independent closed paths

For the Pauli generators, eigenvalues of the Hermitian halves are \(\pm1/2\).

For the first seven Gell-Mann halves, the eigenvalues are \(1/2,-1/2,0\).

Thus the first ten generators return at

\[
T=4\pi,
\]

with no earlier positive return in their respective groups.

For the eighth colour generator,

\[
\frac{\lambda_8}{2}
=\operatorname{diag}
\left(\frac1{2\sqrt3},\frac1{2\sqrt3},-\frac1{\sqrt3}\right).
\]

The printed parameter gives

\[
\frac{4\sqrt3\pi}{2\sqrt3}=2\pi,\qquad
-\frac{4\sqrt3\pi}{\sqrt3}=-4\pi.
\]

Therefore the exponential is \(I_3\), and the first diagonal entry already requires the least positive period \(4\sqrt3\pi\).

The electric generator returns first at \(2\pi\).

| Directions | Number | Document's least period | My least period |
|---|---:|---|---|
| Spin | 3 | \(4\pi\) | \(4\pi\) |
| First seven colour | 7 | \(4\pi\) | \(4\pi\) |
| Eighth colour | 1 | \(4\sqrt3\pi\) | \(4\sqrt3\pi\) |
| Electric | 1 | \(2\pi\) | \(2\pi\) |

The total is \(3+7+1+1=12\).

Each path stays in one original group factor relative to its start. N11d excludes any earlier return through a nonidentity element of \(H\).

The twelve unscaled generator directions are independent. Multiplying them by the twelve positive periods and applying the tangent-space bijection preserves independence.

### Part (ii) — a nonclosing one-parameter path

For the stated \(Y\),

\[
1+\sqrt2+(-1-\sqrt2)=0.
\]

It is a traceless diagonal colour direction.

Its other components are identities along the exponential path. The subgroup table forces a quotient return to have \(a=b=0\pmod3\).

A nonzero return parameter would require

\[
t=2\pi k,\qquad \sqrt2t=2\pi m
\]

with \(k\ne0\), hence \(\sqrt2=m/k\), which is impossible.

The construction of a different closed curve for every starting velocity is valid. Put

\[
q(t)=\frac{\sin(2\pi t)}{2\pi}.
\]

Then

\[
q(0)=q(1)=0,\qquad q'(0)=1.
\]

The velocity after composition with the exponential and projection is the required velocity. N25b gives all tangent vectors.

The v0.4 repair succeeds. The construction includes zero velocity, and it allows retracing.

### Part (iii) — commuting directions

For a commuting subspace, projection to each factor preserves commutation. The map to the direct sum of the projected subspaces is injective.

Simultaneous unitary diagonalization gives the bounds

\[
\dim A_S\leq2-1=1,
\]

\[
\dim A_C\leq3-1=2,
\]

\[
\dim A_U\leq1.
\]

Thus

\[
\dim A\leq1+2+1=4.
\]

The four indicated generators are independent and commute, so the bound is attained.

### Infinite family

Writing \(c=\cos(s/2)\) and \(d=\sin(s/2)\) for this calculation, direct Pauli multiplication gives

\[
\sigma_1\sigma_3=-i\sigma_2,\qquad
\sigma_3\sigma_1=i\sigma_2,
\]

\[
\sigma_1\sigma_3\sigma_1=-\sigma_3.
\]

The conjugate therefore has coefficients

\[
c^2-d^2=\cos s,\qquad 2cd=\sin s.
\]

This reproduces

\[
\operatorname{Ad}(k)Y
=\cos s\,\frac{i\sigma_3}{2}
+\sin s\,\frac{i\sigma_2}{2}.
\]

The parameter interval \([0,2\pi)\) gives distinct vectors. The document uses directions as tangent vectors, consistent with N25a.

3. **Agreement — M SAYS SOMETHING ELSE** if S21 counts all circular motions as the dimension. **M SAYS MORE** by separating basis size, commuting dimension and the total collection of periodic directions.
4. **Uncarried —** The assignment of the two-dimensional ride to the selected spin space, the inference that compactness makes every one-parameter path close, and literal identification of all possible circular motions with dimension.

### S21 DIFFERENCE

**Right.**

The exact distinctions are

\[
12\text{ independent periodic directions},
\]

\[
4\text{ independent commuting directions at most},
\]

and infinitely many distinct periodic directions.

The selected model has dimensions \(1,3,8\), whereas the article says \(1,2,8\).

An additional distinction is worth recording. The twelve specifically constructed periodic paths have no repeated points before their least positive periods. They therefore give genuine embedded circles after identifying the endpoints. The general sine construction of part (ii) need not have that property.

## N22 — MATHEMATICS

1. **Well formed — YES.** The tori and matrix groups are defined.
2. **True — TRUE.**

Componentwise multiplication gives commutativity of \(U(1)^n\) for every nonnegative integer \(n\).

The two Pauli determinants are

\[
i^2(-1)=1.
\]

My product calculation gives

\[
(i\sigma_1)(i\sigma_2)
=\begin{pmatrix}-i&0\\0&i\end{pmatrix},
\]

\[
(i\sigma_2)(i\sigma_1)
=\begin{pmatrix}i&0\\0&-i\end{pmatrix}.
\]

The products differ. Embedding the matrices with a final diagonal entry one preserves this difference and gives determinant-one unitary three-by-three matrices.

The dimensions of \(T^2\) and \(SU(2)\) are two and three.

For the equal-dimensional case,

\[
\pi_1(T^8)\cong\mathbb Z^8,\qquad
\pi_1(SU(3))=\{e\}.
\]

The latter can also be obtained from the fibration with fibre \(SU(2)\cong S^3\) over \(S^5\), whose relevant fundamental groups are trivial.

Both nonhomeomorphism conclusions follow.

3. **Agreement — M SAYS MORE.** It proves exact group and topological distinctions.
4. **Uncarried —** The general interpretation of an unspecified eight-component structure or of an unspecified relationship between two circles.

### S22 DIFFERENCE

**Right.**

The nonhomeomorphism of equal-dimensional spaces requires the additional topological distinction. Noncommutativity alone would not establish that conclusion for their underlying spaces.

## N23a — DEFINITION

1. **Well formed — YES.** Ride number and dimension are distinguished correctly.
2. **True —** — A declared interpretation.
3. **Agreement — M SAYS MORE.** S23 describes independent circular movements. The definition selects full torus products.
4. **Uncarried —** That the described movements uniquely determine a torus, and that winding measures a specified physical property.

## N23a′ — MATHEMATICS

1. **Well formed — YES.**
2. **True — TRUE.**

A singleton contributes zero dimensions. Thus

\[
0+1+2+8=11.
\]

The eight generators of \(SU(3)\) in N21c give eight independent periodic directions. N22 establishes

\[
SU(3)\not\cong T^8
\]

as topological spaces.

The counterexample to the inference from independent periodic directions to a torus is valid.

3. **Agreement — M SAYS MORE.** It establishes both the total and the failure of a proposed inference from the ride descriptions.
4. **Uncarried —** The interpretation of the rides as unique mathematical spaces.

## N23b — MATHEMATICS

1. **Well formed — YES.** The nonconstant qualification and the original factor coordinates are specified.
2. **True — TRUE.**

In a Cartesian product, a path with exactly one nonconstant projection and the other projections constant moves in exactly one factor. Closure is componentwise.

In \(G/H\), the nonproduct subgroup calculation and N11d establish the stated obstruction for nonclosing lifts.

The bare manifold product of N9h(c) remains compatible with that result.

3. **Agreement — M SAYS SOMETHING ELSE** concerning the relation between the rides and the selected quotient. It proves the stated independent motion in the torus interpretation and distinguishes the quotient construction.
4. **Uncarried —** A universal assertion that each possible return in the selected quotient uses only one original factor, and the physical measurement assigned to each ride.

### S23 DIFFERENCE

**Right, including its v0.6 distinction concerning the bare manifold.**

My independent dimensional comparison is

| Construction | Document | My calculation |
|---|---:|---:|
| Three rides interpreted as tori | 11 | \(1+2+8=11\) |
| Three positive-length circles in the quoted appendix | 3 | \(1+1+1=3\) |
| Selected quotient | 12 | \(1+3+8=12\) |

The three quoted constructions are different.

The appendix's dimensions follow conditionally from its quoted product of three positive-length circles. The authorship, complete definitions and theorem mentioned in that appendix are unavailable.

Additional missing differences are as follows.

- The three ride descriptions do not require every periodic generator to commute with every other one.
- The phrase about riding one loop independently is compatible with the twelve single-factor circles of N21c. It does not establish the absence of other, joined returns.
- The identification of Ride 2 with spin and Ride 3 with colour is not explicitly supplied in S23.
- The cited additional article and its equations are unavailable, so the claimed documentary route to the count twelve cannot be checked.

---

# 10. Paths through all coordinates

## N24a — DEFINITION

1. **Well formed — YES.** The product topology, interval, event part and internal part are supplied. Absence of a restriction on time direction is subject to continuity.
2. **True —** — A definition.
3. **Agreement — M SAYS LESS.** The item specifies which continuous paths are available. S24 also asserts participation of all possible paths.
4. **Uncarried —** That every path contributes, what it contributes, the original three-dimensional formula and the extensions of that formula.

## N24a′ — MATHEMATICS

1. **Well formed — YES.** The relevant topologies and projections are defined.
2. **True — TRUE.**

Both projections are continuous. Conversely,

\[
\gamma^{-1}(W\times V)
=\gamma_E^{-1}(W)\cap\gamma_K^{-1}(V)
\]

is open for each basic open rectangle. Arbitrary open sets are unions of such rectangles.

This proof holds for any two topological spaces and extends to arbitrary products with the product topology.

3. **Agreement — M SAYS MORE.** It proves the exact continuity criterion for the chosen path definition.
4. **Uncarried —** The participation or weighting of the paths.

## N24b — MATHEMATICS

1. **Well formed — YES.** The base point, representative and covering construction are specified.
2. **True — TRUE.**

For \(W\subset E\) open and an evenly covered neighbourhood \(V\subset G/H\),

\[
(\operatorname{id}_E\times\pi)^{-1}(W\times V)
=\coprod_{h\in H}W\times V_h,
\]

where each \(V_h\) maps homeomorphically onto \(V\).

There are exactly nine sheets. The path-lifting theorem applies with the starting point specified.

Endpoint equality in the product is equivalent to endpoint equality in both components. The internal return and required supports are therefore exactly those already calculated in N11.

3. **Agreement — M SAYS MORE** about lifting and closure and **M SAYS LESS** about the proposed sum over paths.
4. **Uncarried —** Any mathematical weighting, summation or physical requirement that the full collection contributes.

## N24c — DEFINITION BY REFERENCE

1. **Well formed — GAP.** The referenced M3a and M3b are unavailable. The supplied phrase about a finite set of pairs does not define a path contribution or a sum. The reference is identifiable, although its mathematical content cannot be checked.
2. **True —** — A reference, with no internally supplied formula to evaluate.
3. **Agreement — M SAYS LESS.** S24 requests a formula and its extensions. N24c points elsewhere.
4. **Uncarried —** The three-dimensional formula, the four-dimensional extension, the sixteen-dimensional extension, contributions, aggregation and the relationship between finite and continuous paths.

## N24d — NOT STATED ON FILE

1. **Well formed — YES.** The missing finite internal sampling set and step table have identifiable intended domains.
2. **Internal absence check — PASSES.** No finite sampling scheme and corresponding step table for that other document's calculation appear here. The finite subgroup \(H\) is a set of representatives' displacements and does not supply such a sampling scheme.

The referenced premise document and unread site article are unavailable.

### S24 DIFFERENCE

**Right, including the correction concerning constant paths.**

The exact assertion about continuous finite-range paths holds.

A finite subset \(F\) of a Hausdorff space is discrete in its subspace topology. The continuous image of the connected interval \([0,1]\) is connected. Every nonempty connected subset of a finite discrete space is a singleton.

For \(F=\varnothing\), no map from \([0,1]\) into \(F\) exists, so the universal statement still holds.

A finite sequence of sampled points can be joined by continuous paths because \(E\times G/H\) is path-connected. This alone does not distinguish one interpolation from another.

The following differences are missing.

- Continuity is an additional choice. The phrase “all possible paths” does not itself specify continuity.
- No monotonicity, fixed endpoints, differentiability or bounded variation have been imposed.
- The three-dimensional to four-dimensional formula is absent even before the internal extension.
- The existence of a path space provides no numerical process for combining its members.
- The qualified freedom of the time coordinate does not include discontinuous time histories under N24a.

---

# 11. Internal check of the eleven absence entries

These findings concern the supplied document alone.

| Entry | Well formed? | Internal absence finding |
|---|---|---|
| 1. Topology, smooth structure and orientation of \(E\) | YES | Qualified. N3b supplies a conditional choice. Section 0 and subsequent calculations use it. No independent unrestricted source premise is established. |
| 2. General metric on \(E\) | YES | Passes. The restricted expression is present. No unrestricted metric is supplied. |
| 3. Attachment over events | YES | Qualified. The product is explicitly supplied by N2b, N3a and N7. The missing part concerns provenance as a premise in the earlier sources. |
| 4. Equality of internal geometry between events | YES | Passes for an expressly selected metric over all events. The fixed quotient set is already supplied. |
| 5. Distances and angles across spaces | YES | Passes for the missing comparisons involving \(E\). N13 and N15 already supply metrics within the internal space. |
| 6. Dimensions of the four additional spaces | YES | Passes. The historical definition names them. The selected allocation supplies no such coordinate spaces. |
| 7. Closed-path domain for the wave | YES | Passes for the choice of which returns are required and the kind of transformation. N11 supplies the possible returns. |
| 8. Metric joining \(E\) with \(G/H\) | YES | Passes. No such metric is selected and no prohibition is established. |
| 9. Meaning of encoding | YES | Passes. Examples of representation dependence do not amount to a general definition. |
| 10. Mathematics of the three responses | YES | Passes. The quoted rest-energy relation does not supply the missing response mechanisms. |
| 11. Finite sampling set and step table | YES | Passes. No such pair is instantiated for the referenced sum. |

### Additional mathematical checks in section 11

For the coordinate orientation, N4b gives exactly

\[
\det A=-c.
\]

For the restricted metric expression, in a basis diagonalizing the positive definite three-dimensional spatial form, its four diagonal signs are determined by

\[
-C^2f^2,\quad \lambda_1,\quad\lambda_2,\quad\lambda_3,
\qquad \lambda_j>0.
\]

Exactly one entry is negative when \(Cf\ne0\). When \(Cf=0\), the first entry is zero and the expression is degenerate. The qualification printed in section 11 is correct.

The four NOT FIXED references listed at the end of section 11 agree with my independent count.

The documentary searches described in this section cannot be reproduced from the message.

---

# 12. The approved wording of A2

The two approval messages and the lead's exact record of the approved wording are unavailable independently. The mathematical comparison below uses S25–S27 as supplied.

## N25a — DEFINITION

1. **Well formed — YES.** The smooth manifold and its tangent spaces have been established.
2. **True —** — A definition.
3. **Agreement — M SAYS MORE.** S25 names directions. N25a identifies them with a particular tangent space and adds the point and wave dependence.
4. **Uncarried —** The physical significance of the tangent vectors.

## N25b — MATHEMATICS

1. **Well formed — YES.** The representative, exponential curve and differential of the covering are defined.
2. **True — TRUE.**

The derivative at zero is

\[
\left.\frac{d}{dt}\right|_{t=0}
\pi(g\exp(tY))
=d\pi_g(gY).
\]

The two maps

\[
Y\longmapsto gY,\qquad
v\longmapsto d\pi_g(v)
\]

are linear bijections, the first by left multiplication and the second because the covering is a local diffeomorphism.

Their composite is a linear bijection. The dimension is

\[
3+8+1=12.
\]

3. **Agreement — M SAYS MORE.** It supplies the number of directions and an explicit tangent-space identification for every representative.
4. **Uncarried —** Any preferred representative or uniquely selected basis.

### S25 DIFFERENCE

**Right.**

In addition, the representative-based identification does not choose a preferred ordered list of twelve tangent vectors. That distinction remains even after the three invariant subspaces have been identified.

## N26a — MATHEMATICS

1. **Well formed — YES.** The summands have been reordered relative to section 0. This is the same internal direct-sum decomposition with its summands listed in the order of S26.
2. **True — TRUE.**

My calculation gives

\[
\dim i\mathbb R=1,\qquad
\dim\mathfrak{su}(2)=3,\qquad
\dim\mathfrak{su}(3)=8,
\]

and

\[
1+3+8=12.
\]

3. **Agreement — AGREES** on the allocation of dimensions under the supplied factor names.
4. **Uncarried —** The physical meaning of “carried by”.

## N26b — MATHEMATICS

1. **Well formed — YES.** The comparison of one Lie algebra vector at different representatives is distinguished from the coordinate representation of one fixed tangent vector.
2. **True — TRUE.**

For \(h\in H\),

\[
gh\exp(tY)
=g\exp(t\operatorname{Ad}(h)Y)h.
\]

Projecting removes the final \(h\), so if \(F_g\) denotes the tangent identification of N25b,

\[
F_{gh}=F_g\circ\operatorname{Ad}(h).
\]

The three summands are preserved.

For the spin component,

\[
w\longmapsto\zeta^{2a}w.
\]

The independently recomputed table is

| \(a\bmod3\) | Number of representatives | Same input vector | Forward angle | Fixed tangent vector | Inverse angle |
|---:|---:|---|---|---|---|
| 0 | 3 | \(w\) | \(0\) | \(w\) | \(0\) |
| 1 | 3 | \(\zeta^2w\) | \(4\pi/3\) | \(\zeta w\) | \(2\pi/3\) |
| 2 | 3 | \(\zeta w\) | \(2\pi/3\) | \(\zeta^2w\) | \(4\pi/3\) |

For \(w\ne0\), the three values are distinct. For \(w=0\), every value agrees.

The fixed tangent inputs have dimension

\[
1+8+1=10.
\]

For a fixed geometric vector \(F_g(Z)\), its input at \(gh\) must be

\[
\operatorname{Ad}(h)^{-1}Z.
\]

Thus the inverse exponent \(-2a\) is correct.

3. **Agreement — M SAYS MORE.** It proves representative independence of the splitting and the precise dependence of individual spin directions.
4. **Uncarried —** A mathematical identification of the physical attributes with the subspaces and a preferred basis of all twelve directions.

## N26c — NOT STATED ON FILE

1. **Well formed — YES.** The missing semantic relationship is identifiable.
2. **Internal absence check — PASSES.** N26a and N26b establish dimensions and invariant subspaces. N17e and N18b give particular representation dependences. None defines a general mathematical relation corresponding to “carried by”.

### S26 DIFFERENCE

**Right.**

The numerical count, representative behaviour and joining of the factors are established.

One distinction is missing. The ten-dimensional fixed subspace concerns identification using the maps of N25b. It does not establish the impossibility of constructing other globally defined directions by another choice of mathematical construction.

The physical assignments remain supplied names.

## N27a — MODEL PREMISE

1. **Well formed — YES**, with the chart premise required for the dimension of the total manifold.
2. **True —** — A starting allocation. Its arithmetic is correct.
3. **Agreement — AGREES** with the absence of separate flavour and inertia coordinates. **M SAYS LESS** concerning their realization.
4. **Uncarried —** The use of independent copies, the meaning of mixing and the response of the whole.

The independent arithmetic is

\[
4+1+3+8=16.
\]

The v0.3 qualification correctly distinguishes exhaustion of the named dimensional allocation from the assertion that these coordinates cannot also have another interpretation.

## N27b — DEFINITION

1. **Well formed — YES.** The sector, basis, coefficient list and representation are explicitly restricted.
2. **True —** — A definition.
3. **Agreement — M SAYS MORE** by specifying a three-component coefficient index in a particular representation. **M SAYS LESS** about flavour in general.
4. **Uncarried —** Identification of the index with flavour, physical mixing and inertia.

## N27b′ — MATHEMATICS

1. **Well formed — YES.** The fixed basis and winding class are specified. In part (iii), the exponents \(k,j\) may be chosen as the nonnegative residues.
2. **True — TRUE.**

### Part (i)

Existence follows from the sector definition. Uniqueness follows from the injection established in N18b.

There are three vectors of six complex entries each, yielding eighteen independent complex coefficients.

### Part (ii)

Under \(h_1^ah_2^b\),

\[
u^{-n}\longmapsto\zeta^{-nb}u^{-n},
\]

\[
S_{11}\longmapsto\zeta^aS_{11},
\]

\[
\overline{U_{11}}\longmapsto
\zeta^{-(a+b)}\overline{U_{11}},
\]

while \(|S_{11}|^2\) is unchanged.

The combined exponent is

\[
-nb+a-(a+b)=-(n+1)b.
\]

It is divisible by three for the specified sector.

On the proposed rotation subgroup, the function restricts to

\[
\cos^3t=\frac{3\cos t+\cos3t}{4}.
\]

Every member of the chosen sector restricts to a linear combination of \(\cos t\) and \(\sin t\).

My numerical check is

| \(t\) | \(\cos^3t\) | \(A\cos t+B\sin t\) |
|---|---|---|
| \(0\) | 1 | \(A\) |
| \(\pi/2\) | 0 | \(B\) |
| \(\pi/3\) | \(1/8\) | \(A/2+\sqrt3B/2\) |

The first two force \(A=1,B=0\). The third would require \(1/8=1/2\), a contradiction.

The example proves the claimed strict distinction.

### Part (iii)

The general exponent is

\[
a(k+j)+b(k-n).
\]

Both coefficients are divisible by three under the stated congruences.

The smallest nonnegative residue choices are

| \(n\bmod3\) | \(k\) | \(j\) | \(k+j\) | \(k-n\bmod3\) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 2 | 3 | 0 |
| 2 | 2 | 1 | 3 | 0 |

These satisfy the invariance test for all nine elements. At \(S=I_2,U=I_3\), the value is \(u^{-n}\), which is nonzero for every \(u\in U(1)\).

The argument covers negative integers and zero.

3. **Agreement — M SAYS MORE.** It establishes uniqueness within a sector, strict inclusion in the full space of functions of a given winding, and existence for all windings.
4. **Uncarried —** The assertion that three coefficients are the universal number of flavours or that a winding selects the complete physical sector.

## N27c — MATHEMATICS

1. **Well formed — YES** for the abstract basis calculation. The final application to the source is explicitly conditional on identifying the two bases in a common \(W\). The source's \(T\) is unavailable.
2. **True — TRUE.**

### Part (i)

For

\[
w'_k=\sum_jM_{jk}w_j,
\]

conjugate transposition gives

\[
w_k'{}^\dagger=\sum_j\overline{M_{jk}}w_j^\dagger.
\]

Thus equality of the waves requires

\[
v_j=\sum_k\overline{M_{jk}}v'_k.
\]

In column notation this is

\[
v=\overline Mv',
\qquad
v'=(\overline M)^{-1}v.
\]

The uniqueness result of N27b′ ensures that this is the unique compensating coefficient change.

### Part (ii)

For every \(g\in G\) and every coefficient index,

\[
\sum_j((\overline M)^{-1})_{kj}\rho_n(g)v_j
=
\rho_n(g)
\sum_j((\overline M)^{-1})_{kj}v_j.
\]

The actions commute because the matrix entries on the copy index are complex scalars.

The represented function is unchanged. Its dependence on the three group factors therefore remains unchanged.

### Part (iii)

Orthonormality of both bases gives

\[
M^\dagger M=I_3.
\]

For a square matrix this implies \(MM^\dagger=I_3\). Taking complex conjugates yields

\[
\overline M M^{\mathsf T}=I_3,
\]

and therefore

\[
\boxed{(\overline M)^{-1}=M^{\mathsf T}}.
\]

The v0.6 correction is correct.

### Independent unitary example

Take the nonsymmetric complex unitary matrix

\[
M=
\begin{pmatrix}
0&i&0\\
1&0&0\\
0&0&1
\end{pmatrix}.
\]

Then

\[
M^\dagger=
\begin{pmatrix}
0&1&0\\
-i&0&0\\
0&0&1
\end{pmatrix},
\]

whereas

\[
M^{\mathsf T}=
\begin{pmatrix}
0&1&0\\
i&0&0\\
0&0&1
\end{pmatrix}.
\]

Direct multiplication gives

\[
M^\dagger M=I_3,\qquad
\overline M M^{\mathsf T}=I_3.
\]

The changed basis is

\[
(w'_1,w'_2,w'_3)=(w_2,iw_1,w_3).
\]

The required coefficients are

\[
(v'_1,v'_2,v'_3)=(v_2,iv_1,v_3).
\]

The second term acquires the cancelling scalar factor \((-i)i=1\). This verifies the transpose in a case where the transpose and conjugate transpose differ.

### Source overlap matrix

Under the stated common-space hypothesis,

\[
M=U_u^\dagger U_d.
\]

My product calculation gives

\[
M^\dagger M
=U_d^\dagger U_uU_u^\dagger U_d
=I_3.
\]

The coefficient matrix is therefore

\[
M^{\mathsf T}=U_d^{\mathsf T}\overline{U_u}.
\]

The basis expansion printed in the document has the correct index order.

The unavailable identification \(T\) prevents an unconditional application to the quoted matrices. The abstract proof does not depend on it.

3. **Agreement — M SAYS LESS** if “mixing” means a change of the wave. **M SAYS MORE** concerning exact coordinate changes that preserve the wave.
4. **Uncarried —** A specified physical transformation between distinct waves, the identification of the relevant bases, their entries and the physical interpretation of the overlap.

## N27d — NOT FIXED

1. **Well formed — YES.** The relevant matrices and basis choices are identifiable.
2. **True —** — No numerical mixing matrix is determined by the supplied mathematics.
3. **Agreement — M SAYS MORE.** The sentence mentions mixing. N27d distinguishes the existence of possible matrices from determination of a particular one.
4. **Uncarried —** Every numerical matrix entry, the selection of bases and their physical identification.

## N27e — NOT STATED ON FILE

1. **Well formed — YES.** The missing quantity is one universal number of copies independent of the wave sector.
2. **Internal absence check — PASSES.** N18b gives three or zero in a particular representation, depending on the winding. N27b′ supplies other functions, without assigning them a universal multiplicity. No item selects one number for the entire Geometry.

The quoted count of three for twisted one-forms cannot be recomputed from the supplied document. Its relevant representation and survival calculation are absent.

## N27f — NOT STATED ON FILE

1. **Well formed — YES.** It identifies the missing underlying object, the response and its dependence.
2. **Internal absence check — PASSES.** Neither the wave definitions nor the quoted rest-energy relation defines those missing structures. N18c records the same absence.

### S27 DIFFERENCE

**Right, including the v0.6 transpose correction.**

The following additional distinctions apply.

- The number of copies is mathematically derived within N18b's sector. The source supplies the interpretation of those copies as flavour.
- The presence of a nonzero fixed space in another, unspecified sector would not itself establish three copies.
- An invertible change of basis can be made without an orthonormal basis. Unitarity requires the stronger hypothesis.
- The overlap matrix specifies the relationship between bases only after the two spaces have been identified.
- The matrix preserving the represented function through the corresponding coefficient change is \((\overline M)^{-1}\), specializing to \(M^{\mathsf T}\).
- The quoted second count of three belongs to an unavailable calculation.
- Neither inertia nor its relation to the whole is supplied by the copy calculation.

---

# A. Hidden premises

The items below distinguish genuine additional premises from ordinary mathematical conventions and cited mathematical theorems.

## A1. Premises and dependencies affecting mathematical items

| Items | Dependency | Finding |
|---|---|---|
| N3b, N5b, N21b, N24a′, N24b | Compatible topology of \(E\) | Explicit in N3b and section 0. No hidden physical premise. |
| N5b | Manifolds with specified dimensions in the convention used by the document | Implicit mathematical convention. Products with unrestricted boundary conventions would require separate treatment. |
| N5c | Nonempty boundaryless manifold, quotient compactness, invariance of domain | Established or explicitly cited. |
| N6a | Closed-subgroup theorem, exponential determinant identity, real dimension convention | Mathematical inputs. Their hypotheses hold. |
| N9d | Commutation of the generators | Proved in N9c. No commutativity of \(G\) is required. |
| N9f | Choice of \(U\) within a chart neighbourhood and discreteness of finite \(H\) | Available by shrinking and Hausdorffness. No additional premise is needed. |
| N9f | Local constancy of the difference between two local sections | Follows from the continuous map into finite \(H\). The repaired transition argument is valid. |
| N9g | Unitary diagonalization and compactness of closed bounded subsets in finite dimension | Mathematical theorems, applicable here. |
| N9h(c) | Smooth local choices of representatives and cube roots | Supplied by the covering constructions. |
| N11b, N13b, N24b | Unique path lifting | The covering hypotheses are established. |
| N13a′ | Real scalar structure for Hermitian bases and the positive-sign convention for the Laplacian | The first follows from the matrix spaces in use. The second is printed explicitly. |
| N13b | Length distance induces the given manifold topology, compactness implies completeness, Hopf–Rinow | Mathematical dependencies, applicable here. |
| N15a | Left invariance as the meaning of invariance | Explicitly specified in the mathematical statement. |
| N15b | Normalized generator coordinates for the real column \(Y\) | Explicit in the item. Other normalizations would change the numerical norm calculation. |
| N17c | Norm on complex covectors induced by the invariant metric | The induced norm is preserved by the isometries used. |
| N17e, N18b | Standard Hermitian pairing, complex matrix span, unitary representations | Supplied by the displayed matrices and proved span argument. |
| N18b | Conjugate scalar structure in the multiplicity argument | Explicitly supplied by the v0.3 correction. |
| N21c, N22 | Conventional Pauli and Gell-Mann matrices | Named mathematical conventions. The proof uses their stated eigenvalues and multiplication identities. |
| N21c | Simultaneous diagonalization | Applicable to commuting skew-Hermitian matrices. |
| N22 | Fundamental groups of tori and simple connectedness of \(SU(3)\) | Mathematical theorems. The conclusion holds. |
| N23a′, N23b | Reading the rides as tori | Explicit interpretation in N23a. No uniqueness follows from the prose. |
| N25b, N26b | Tangent identification through a specified representative | Explicit and justified by N9f. |
| N27c | Common identification of the two source bases | Explicit condition for the source application. Its satisfaction cannot be checked here. |

**Finding.** No undisclosed physical premise is required to make any of the 42 mathematical statements true in its specified setting.

## A2. Additional premises carrying the interpretation

These are separate from the mathematical proofs.

| Premise | Where used | What depends on it |
|---|---|---|
| Events form the specified real Cartesian product | N1a | The event set |
| The four coordinates form a global chart | N3b | The particular smooth dimension four |
| The internal space is this particular \(G/H\) | N2b, N3a, N7 | The quotient dimension, representative structure and available returns |
| The total space is a global product | N2b, N3a, N7 | Global pairs of event and internal point |
| Physical names are assigned to the three group factors | Section 0, N18a, N26a | Interpretation of the three tangent subspaces |
| Four roles receive no separate coordinates | N18a, N27a | The stated allocation |
| Particular wave representations and windings are selected | N17e, N18b | The relevant fixed-space dimensions |
| The copies are interpreted as flavour | S18, S19, S27 | The physical meaning of the multiplicity |
| A particular metric or wave type is selected | N15c, N17d | Numerical lengths and the specific transformation behaviour |

The last row remains unselected in this document.

---

# B. Generality and approximations

## B1. Scope of the mathematical findings

| Items | Exact scope |
|---|---|
| N3b | Every finite positive integer dimension \(d\) in the alternative-structure argument, including four |
| N4b | Every real \(c\), with separate treatment of zero |
| N5b | Every pair of manifolds in the specified dimensional convention |
| N6a | Every integer \(n\geq1\) |
| N9c–N9d | Every integer exponent pair, reduced exactly modulo three |
| N9e–N9i | The specific group and subgroup of section 0 |
| N11b–N11d | Every continuous path in the stated quotient, with the specified starting lift |
| N11e | Every nonnegative repetition count and every stated character test |
| N12 | Every nonnegative number of legs |
| N13a′ | Every integer winding, including zero and negative integers |
| N13b | Every positive radius choice and every specified tangent vector |
| N15a | All left-invariant Riemannian metrics for this quotient |
| N15b | The specified numerical metric, with the inverse calculation valid in arbitrary positive dimension under the printed positivity condition |
| N16b | Arbitrary sets and quotient equivalence relations |
| N16c′ | Every quotient point and every one of its real angular labels |
| N17b–N17c | Every character of this \(H\), with the stated metric condition for one-form norms |
| N17e | Every integer winding for the specified two-dimensional representation |
| N18b | The specified six-dimensional representation, with all three winding residue classes |
| N21c | The specified Lie algebra, all its tangent inputs for the closed-curve construction and all commuting subspaces |
| N22 | General torus commutativity and the two stated comparisons |
| N23a′–N23b | The selected ride interpretation and the specified quotient |
| N24a′ | General product continuity |
| N24b | Every continuous path in the total product |
| N25b–N26b | Every internal point and each of its nine representatives |
| N27b′ | All stated sector functions and every integer winding |
| N27c | Every invertible complex three-by-three basis matrix, with its orthonormal special case |

The fixed numbers \(1,2,3,4,6,8,9,10,11,12,13,16,18,36,55,56\) appear for different reasons. The underlying group and representation choices are specified inputs. The resulting dimensions, group orders, multiplicities and parameter counts have been recomputed.

## B2. Places where the prose is broader than the established result

1. **S1.** A dimension count alone does not determine the full event structure.
2. **S2.** A general description of seven encoded attributes exceeds the selected quotient construction.
3. **S3.** Selecting sixteen dimensions does not independently choose a particular quotient or smooth structure.
4. **S5.** The internal twelve-dimensional manifold has no single continuous global real coordinate labelling of length twelve.
5. **S6.** The amplitude counts require particular representations.
6. **S7.** A matter profile requires more specification than a domain.
7. **S11.** Checking generators suffices for the proved transformation tests. An arbitrary predicate need not be preserved under products.
8. **S11.** Repeated returns impose no time period in this document.
9. **S13–S15.** The 56-parameter classification concerns left-invariant metrics.
10. **S14.** The literal electric normalization differs by a factor of two in squared length and harmonic eigenvalue from the convention used in N13a.
11. **S16–S17.** An arbitrary map lacks the additional mathematical structure required for the differentiation and orthonormality assertions.
12. **S18–S19.** The count three is sector-dependent.
13. **S20.** The historical statement is outside the mathematics.
14. **S21.** Compactness does not ensure periodicity of every one-parameter path.
15. **S21.** The number of periodic directions, the number of independent periodic directions and the largest commuting independent set are different quantities.
16. **S23.** Independent circular movements do not uniquely determine a torus.
17. **S24.** Continuous paths, finite-step lists and a numerical sum over paths are distinct mathematical constructions.
18. **S26.** The split into three subspaces does not establish what carrying a physical attribute means.
19. **S27.** A basis change preserving the same wave supplies no active transformation between different waves.
20. **S27.** The response of the whole has no mathematical specification in the supplied document.

## B3. Approximations and exact arithmetic

**N15b contains no approximation in its mathematical result.** Both strict inequalities have been verified by exact integer comparisons. The displayed radical expression retains its complete precision.

The reported finite-precision failure is a statement about an earlier computation. It is not used in the proof.

**N15d contains two explicitly approximate source values.** They have three displayed significant digits each. No unrounded values or uncertainties are supplied, and the estimates cannot serve as exact numerical inputs.

The article's dimensional counts and the earlier audit counts are ordinary integer arithmetic. All checkable sums agree.

The preliminary references to other numbered calculations concern a different document. None of those foreign calculations was introduced into this check.

---

# C. Consistency

## C1. Direct mathematical contradictions

**None between the 42 mathematical items.**

The principal apparent conflicts resolve as follows.

| Items | Consistency finding |
|---|---|
| N3b and N5b | Sixteen dimensions follow under the chart premise. The alternative carried-over structures concern a different choice of structure on the same set. |
| N4b and S4 DIFFERENCE | The determinants \(c\) and \(-c\) concern different coordinate orders. |
| N5b and N5c | Dimension twelve is compatible with the absence of one global chart. |
| N9h(a), N9h(b), N9h(c) | A factorwise quotient, an equivariant product identification and a bare manifold product are distinct assertions. |
| N9h and N26b | Joined identifications coexist with a representative-independent tangent-space split. |
| N11c and N11d | A minimum set of moving factors does not exclude extra movement. |
| N11d and N21c | One-factor closed lifts have return \(e\). The two-factor minimum concerns nonidentity returns. |
| N11e and N21c | A return becoming the identity after three repetitions does not establish a common period for all one-parameter paths. |
| N13a and N13a′ | The two electric conventions are explicitly distinguished. |
| N13b and N15a | The three-parameter metric family is contained in the 56-parameter family. |
| N13b and N15b | A nonorthogonal invariant metric can coexist with the orthogonal subfamily. |
| N16a, N16b and N17c | Nonzero twisted maps do not descend as ordinary scalar maps. The zero map is the stated exception. |
| N17e and N18b | The two results concern different representations of dimensions two and six. |
| N18b and N27b′ | Absence of one representation sector does not exclude other functions of the same winding. |
| N21b and N21c | Constancy of the event projection does not require closure of the internal projection. |
| N23a′ and N5a | Eleven is the dimension of the torus interpretation. Twelve is the dimension of the selected quotient. |
| N26b and N27c | Changing a tangent representative and changing a copy basis are different transformations. |
| N27c(i) and N27c(iii) | The unitary identity \(M^{\mathsf T}=(\overline M)^{-1}\) makes the special case agree with the general result. |

## C2. Differences between the selected premises and historical wording

These are genuine differences of content. They remain visible in the supplied version.

1. N2a names seven internal spaces. N2b selects a single combined quotient space.
2. The older thirteen-dimensional allocation and the fixed-place thirteen-dimensional allocation count different objects.
3. The article's ride interpretation gives eleven internal dimensions. Its quoted three-circle appendix gives three. The selected quotient gives twelve.
4. S14's literal all-representation trace convention and N13a's electric convention produce different numerical eigenvalues at the same \(R_E\).
5. The scalar and twisted descriptions of S17 apply to different classes of objects.
6. The global allocation in S27 and a sector-dependent copy count require distinct statements.

The document marks these alternatives and distinctions. They do not create contradictions among its mathematical proofs.

## C3. Item labels

### Definitional content

The six v0.4 splits correctly extract mathematical claims into N9a′, N13a′, N16c′, N23a′, N24a′ and N27b′.

The remaining issues are limited.

- **N1b and N4a.** The use of \(s\) as an interchangeable coordinate depends on N4b and \(c\ne0\). The cross-reference identifies the condition.
- **N2a.** The historical supersession statement is documentary content attached to a definition.
- **N4c.** The report concerning the register's fixed values is documentary content.
- **N13a.** The existence of the generator expansions and their uniqueness rely on N13a′. The dependency is explicit.
- **N16a.** The absence of a surjectivity requirement is consistent with the definition of a map.
- **N24c.** Its classification as a definition relies entirely on an unavailable reference. It supplies no checkable local definition of the contribution or sum.
- **N25a.** It includes the interpretive naming of the point and the wave dependence in addition to the tangent-space definition.

No one of these issues changes a mathematical truth verdict.

### NOT STATED ON FILE content

N1c and section 11 require careful reading. A topology and smooth structure are stated conditionally within this document. Their asserted absence concerns the independently sourced premises.

Section 11 item 3 likewise acknowledges that the product is present as a premise in this document. Its absence claim concerns the other sources.

N18c, N24d, N26c, N27e and N27f have no internally supplied solution to the missing question identified in each.

### Documentary claims inside mathematical items

N15b's account of previous numerical tests, N17e's attribution of a representation to the source, N18b's identification of the copies with flavour and N27c's attribution of the overlap matrix cannot be independently authenticated here.

Their separation from the proved mathematical statements is sufficient to preserve the mathematical verdicts.

## C4. Specific v0.6 corrections

| Item | Independent finding |
|---|---|
| N6a | Both maps in the \(S^3\) correspondence are restrictions of real-linear maps. The correction succeeds. |
| N9f | The local sections differ locally by right multiplication by a fixed member of finite \(H\). The transition formula is smooth. The proof repair succeeds. |
| N17c | The one-form transformation includes the transformed tangent vector. The descent and norm arguments both succeed. |
| N23 DIFFERENCE | The bare product statement and the obstruction to an equivariant factorwise identification are compatible. |
| N27c | For unitary \(M\), the coefficient matrix is exactly \(M^{\mathsf T}\). The correction succeeds. |
| N27 DIFFERENCE | The corrected coefficient transformation agrees with N27c. |
| Section 11 | Adding N27d makes the NOT FIXED inventory complete. |

**75 items checked — 42 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP. The other 33 items carry nonmathematical assertion labels.**

Source-term marks written — 0.