# Mathematical audit of The Geometry, version 0.5

I checked the document actually supplied, dated 18 December 2026, including the changes marked v0.2 through v0.5.

I counted **75 numbered items**, of which **42 are labelled MATHEMATICS**.

Three items contain false statements under the requested literal reading.

- **N6a** incorrectly extends the qualification about complex linearity to the inverse map.
- **N17c** makes an unrestricted statement that a one-form is not a function, contradicted by the more precise account under S17.
- **N27c** excludes equality between \(M^T\) and \(M\), including cases in which they coincide.

**N9f** has a gap in its direct chart argument. Its conclusion is true, and the separately cited quotient theorem supplies an independent justification.

The two errors reported in the version 0.4 history, concerning N13a′ and N13b(iv), have been repaired successfully.

All numerical calculations below use exact arithmetic.

## Scope and checking conventions

- I used only the supplied message.
- The register, messages, ledger, object file, site pages, previous audits, standing-wave document, premise-2 document and proof-process documents were unavailable. Statements about their contents can be checked against the extracts reproduced here only.
- Mathematical theorems cited by name can be checked for applicability. Their bibliographic locations cannot be independently verified from this message.
- A FALSE verdict covers an additional false assertion inside an otherwise correct item. I identify the surviving results separately.
- For definitions, model premises and unresolved choices, a truth verdict is inapplicable.
- For NOT STATED ON FILE, I check internal absence and formulation only, as requested.
- The comparison for each item concerns the corresponding sentence or group of sentences. A shared DIFFERENCE paragraph is assessed after its group.
- The eleven entries of section 11 are checked separately. They are outside the count of 75 numbered N-items.

## Preliminary checks

### Document counts

| Version | Printed calculation | Independent calculation |
|---|---:|---:|
| 0.1 mathematics | \(21+8+2=31\) | \(31\) |
| 0.1 comparisons | \(31+7+3+16=57\) | \(57\) |
| 0.1 findings | \(114+11=125\) | \(125\) |
| 0.2 mathematics | \(30+4+1=35\) | \(35\) |
| 0.2 findings | \(105+8=113\) | \(113\) |
| 0.3 mathematics | \(35+0+1=36\) | \(36\) |
| 0.3 findings | \(197+8=205\) | \(205\) |
| 0.4 mathematics | \(40+1+1=42\) | \(42\) |
| 0.4 findings | \(143+7=150\) | \(150\) |
| Six added items | \(69+6=75\) | \(75\) |

These additions are correct. The historical findings themselves are unavailable.

My independent count of the supplied version is as follows.

| Label | Count |
|---|---:|
| DEFINITION or DEFINITIONS | 17 |
| MODEL PREMISE | 6 |
| MATHEMATICS | 42 |
| NOT FIXED | 4 |
| NOT STATED ON FILE | 6 |
| **Total** | **75** |

### Section 0

The following identities are exact.

\[
\zeta=e^{2\pi i/3}
=-\frac12+\frac{\sqrt3}{2}i,
\qquad
\zeta^2=-\frac12-\frac{\sqrt3}{2}i.
\]

\[
\zeta^3=1,\qquad
\zeta^{-1}=\zeta^2,\qquad
\zeta^{-2}=\zeta,\qquad
1+\zeta+\zeta^2=0.
\]

For every \(k\in\mathbb Z\),

\[
\zeta^k=1
\iff \frac{k}{3}\in\mathbb Z
\iff 3\mid k.
\]

All agree with the document.

There are several forward dependencies. Section 0 uses the membership result of N9b, the tangent-space calculation of N6a and the topologies supplied later. These references resolve the dependencies, although the definitions are not presented in strict dependency order.

The expressions \(SU(n)\), \(A^\dagger\), \(\operatorname{tr}\), the named matrix families and the ordinary manifold terminology rely on standard mathematical meanings. The complete entries of the named matrices are not printed.

---

# 1. A1 and A2

## N1a — MODEL PREMISE

**1. WELL FORMED?** YES. The Cartesian product and its four projections are defined.

**2. TRUE?** Inapplicable. This specifies the event set.

**3. COMPARISON — M SAYS MORE.** S1 names three spatial and one temporal direction. N1a selects the full Cartesian product of real coordinate sets.

**4. UNCARRIED.** No topology, smooth structure, orientation or metric follows from S1 or this set specification.

## N1b — DEFINITION

**1. WELL FORMED?** YES, with the explicit dependence on N4b for exchanging \(t\) and \(s\).

**2. TRUE?** Inapplicable.

**3. COMPARISON — AGREES.** The three place coordinates and one time coordinate implement the stated count.

**4. UNCARRIED.** The physical reading of the coordinates is supplied by their names. No measurement procedure follows.

## N1c — NOT STATED ON FILE

**1. WELL FORMED?** YES. The four missing structures are identifiable.

**2. INTERNAL ABSENCE.** Confirmed with qualification. N3b supplies a conditional topology and smooth structure. Section 11 supplies a restricted metric expression. Neither establishes an unconditional choice of all four structures.

**3. COMPARISON — M SAYS LESS.** This entry records the limits of the mathematical content associated with S1.

**4. UNCARRIED.** Any additional meaning attributed to \(M^{3,1}\) beyond the coordinate count.

**S1 DIFFERENCE — substantially correct.** It correctly separates the count from additional structures. It misses that selecting the entire set \(\mathbb R\times\mathbb R^3\) already says more than counting directions. The cited external material cannot be checked independently.

---

## N2a — DEFINITION

**1. WELL FORMED?** YES as a list of named spaces. Their underlying sets, dimensions and structures are unspecified. The displayed plus signs are expressly assigned a non-arithmetic meaning.

**2. TRUE?** Inapplicable. Supersession is an external historical claim.

**3. COMPARISON — M SAYS LESS.** Seven spaces are named, while the mechanism of encoding is absent.

**4. UNCARRIED.** The clause that each attribute is encoded in its own space, beyond the assignment of a name.

## N2b — MODEL PREMISE

**1. WELL FORMED?** YES. Section 0 specifies \(G/H\) and \(E\).

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS SOMETHING ELSE.** S2 specifies seven separate internal spaces. N2b specifies one quotient over each event and a Cartesian product with the event set.

**4. UNCARRIED.** The separate-space assignment, the encoding mechanism and mathematical descriptions of all seven attributes.

**S2 DIFFERENCE — substantially correct.**

All five numbered distinctions are supported by the later mathematics, subject to the following qualifications.

- The dimensions of the three groups do not themselves establish the assignment of the three attributes.
- The absence of four additional coordinates does not establish a mechanism for carrying their attributes.
- The three-dimensional multiplicity in N18b applies to a specified class of functions.
- N9h establishes the distinction between the quotient with its specified action and the underlying smooth manifold.
- A product over every event is an additional premise.
- The descriptions of the two final attributes and their responses have no mathematical realization here.

---

# 2. The decision of 18 December

## N3a — MODEL PREMISE

**1. WELL FORMED?** YES.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS MORE.** The selected option gives a dimension count. N3a supplies a particular quotient, product and point structure.

**4. UNCARRIED.** The identification of the other four attributes with anything carried without coordinates.

## N3b — MATHEMATICS

**1. WELL FORMED?** YES. The chart premise is explicit. The construction with an open ball requires \(0<r<|p-q|/2\), implicit in the term open ball.

**2. TRUE.**

The dimension calculation gives

\[
\dim(E\times G/H)=4+12=16.
\]

For every integer \(d\geq1\),

\[
|\mathbb R^4|=|\mathbb R^d|,
\qquad
\dim(E\times G/H)=d+12
\]

after transporting the manifold structure through the selected bijection.

For \(d\ne4\), invariance of dimension excludes the four original coordinates as a chart.

For \(d=4\), the exchanged-point construction works. For \(x\in U\),

\[
|x-q|\geq |p-q|-|x-p|
>|p-q|-r>r.
\]

Consequently \(q\) is isolated in \(\sigma(U)\), which cannot be open in \(\mathbb R^4\). Thus \(\kappa\) is discontinuous for the transported topology.

The v0.3 repair is complete.

**3. COMPARISON — M SAYS MORE.** The mathematics gives both the conditional dimension and the reason the underlying set alone does not determine it.

**4. UNCARRIED.** The selected option does not establish the chart premise or the precise quotient.

**S3 DIFFERENCE — correct with one omission.** The option also does not supply the global Cartesian-product structure as a mathematical consequence. N3a supplies it as a premise. The historical claims concerning the selected option remain dependent on the quoted record.

---

# 3. Events and arguments

## N4a — DEFINITION

**1. WELL FORMED?** YES as a definition of \(s\). Calling it an interchangeable coordinate depends on \(c\ne0\).

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS LESS.** The expression \(s=ct\) is given. Its interpretation in metres is supplied by S4.

**4. UNCARRIED.** The units of the four axes and the particular clock supplying \(t\).

## N4b — MATHEMATICS

**1. WELL FORMED?** YES, including the zero case.

**2. TRUE.**

For the fixed coordinate order,

\[
A=\operatorname{diag}(1,1,1,c),
\qquad \det A=c.
\]

For \(c\ne0\),

\[
A^{-1}=\operatorname{diag}(1,1,1,1/c).
\]

For \(c=0\), the kernel has dimension \(1\), the image has dimension \(3\), and the image is exactly \(s=0\).

For the full reordering appearing in the DIFFERENCE paragraph,

\[
P=
\begin{pmatrix}
0&1&0&0\\
0&0&1&0\\
0&0&0&1\\
c&0&0&0
\end{pmatrix},
\qquad
\det P=(-1)^3c=-c.
\]

Printed \(c,-c\). Recomputed \(c,-c\).

For \(c>0\), the two indicated positive coordinate orders determine opposite orientations. For \(c<0\), they determine the same orientation.

**3. COMPARISON — M SAYS MORE.** The proof covers every real scaling factor.

**4. UNCARRIED.** Clock selection, units and the identification of the scaling factor with a particular measured speed.

## N4c — DEFINITION

**1. WELL FORMED?** YES symbolically. The numerical value of \(C\) is unavailable.

**2. TRUE?** Inapplicable.

**3. COMPARISON — AGREES.** The symbol is identified with the named speed.

**4. UNCARRIED.** Its value and measurement.

**S4 DIFFERENCE — correct.** It could additionally record the orientation-preserving case \(c<0\). The distinction between determinants \(c\) and \(-c\) is correct.

---

## N5a — MATHEMATICS

**1. WELL FORMED?** YES through N6a and N9f.

**2. TRUE.**

\[
1+(2^2-1)+(3^2-1)=1+3+8=12.
\]

The finite free identification preserves dimension.

Printed \(12\). Recomputed \(12\).

**3. COMPARISON — AGREES** with the internal dimension count.

**4. UNCARRIED.** The identification of those directions with physical attributes and any assertion of global independent real coordinates.

## N5b — MATHEMATICS

**1. WELL FORMED?** YES for manifolds of specified dimensions under the ordinary convention of manifolds without boundary.

**2. TRUE.**

For charts into \(\mathbb R^a\) and \(\mathbb R^b\), their product takes values in an open subset of \(\mathbb R^{a+b}\). The product charts cover the product and have smooth transition maps.

The example

\[
(x,y)\longmapsto(x+y,y)
\]

has inverse \((u,v)\mapsto(u-v,v)\) and determinant \(1\). Its first component depends on both original coordinates, so it is not a product of two one-variable charts.

The two dimension calculations are

\[
4+12=16,\qquad 0+1+12=13.
\]

Both agree exactly.

**3. COMPARISON — AGREES** with the two dimension counts, conditional on the chart premise.

**4. UNCARRIED.** A function of those arguments and the interpretation of the temporal coordinate in length units.

## N5c — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The first proof correctly uses compactness, nonemptiness and connectedness of \(\mathbb R^{12}\).

The stronger assertion follows from invariance of domain applied in every chart. A continuous injection would have open image. Its compact image would also be closed, forcing it to equal the whole noncompact space \(\mathbb R^{12}\).

The cardinality assertion also holds. A nonempty manifold chart supplies at least continuum many points, while \(G\) is contained in a finite-dimensional real coordinate space and maps onto \(G/H\).

Each quotient point has exactly \(9\) representatives.

**3. COMPARISON — M SAYS MORE.** The global obstruction and the existence of discontinuous numerical labels exceed S5.

**4. UNCARRIED.** Any interpretation of the twelve internal arguments as a single global system of continuous real coordinates.

**S5 DIFFERENCE — correct.** It correctly distinguishes the two meanings of 13D. It could additionally distinguish a global point argument from twelve chart-dependent numerical arguments.

---

## N6a — MATHEMATICS

**1. WELL FORMED?** YES. The named matrix groups and adjoints have conventional mathematical meanings.

**2. FALSE.** The dimension calculation and diffeomorphism are correct. The v0.5 qualification about complex linearity is false when applied to both maps.

The general dimension calculation is

\[
n+2\frac{n(n-1)}2-1=n^2-1.
\]

| Quantity | Printed | Recomputed |
|---|---:|---:|
| \(\dim SU(1)\) by the general formula | \(1^2-1\) | \(0\) |
| \(\dim SU(2)\) | 3 | 3 |
| \(\dim SU(3)\) | 8 | 8 |
| Diagonal directions in \(su(3)\) | 2 | 2 |
| Off-diagonal directions | 6 | 6 |
| \(\dim U(1)\) | 1 | 1 |

The map

\[
L(a,b)=
\begin{pmatrix}
a&-\overline b\\
b&\overline a
\end{pmatrix}
\]

is real-linear and fails complex linearity. Its inverse on the stated image is the restriction of

\[
P(A)=Ae_1.
\]

For every complex matrix \(A\) and complex scalar \(z\),

\[
P(zA)=zP(A).
\]

Thus the inverse has a complex-linear extension.

**Counterexample class.** Every column projection from complex matrices to complex vectors is complex-linear, including the inverse used here.

**Smallest concrete instance in the stated setting.** For \(A=I_2\),

\[
P(iI_2)=
\binom i0
=iP(I_2).
\]

In contrast,

\[
L(i,0)=\operatorname{diag}(i,-i)
\ne iL(1,0).
\]

The v0.5 qualification is correct for \(L\) alone. Both restricted maps remain smooth, and the diffeomorphism conclusion survives.

**3. COMPARISON — M SAYS MORE.** The proof supplies a general formula and an explicit description of \(SU(2)\). It does not establish the amplitude column.

**4. UNCARRIED.** The claimed complex amplitude counts per winding, right index and triplet as statements about the selected waves.

**S6 DIFFERENCE — correct about the two columns.** It misses the erroneous qualification concerning the inverse map.

---

# 4. The internal quotient

## N7 — MODEL PREMISE

**1. WELL FORMED?** YES.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS LESS.** S7 places a profile over every event. N7 supplies its proposed domain only. It also explicitly selects a Cartesian product.

**4. UNCARRIED.** The existence, values and properties of the profile, and any common metric over events.

**S7 DIFFERENCE — correct.** Using the same abstract internal space at each event does not by itself establish a specified global product identification.

### S8

There is no separate N8. The referenced calculations are checked below.

**S8 DIFFERENCE — correct.** The two generating elements have the stated supports. The dimension count depends on the finite free action and the original group dimensions. The mere existence of two generators would not establish that count.

---

## N9a — DEFINITION

**1. WELL FORMED?** YES, subject to the membership verification in N9b.

**2. TRUE?** Inapplicable.

**3. COMPARISON — AGREES** with the right identification and quotient.

**4. UNCARRIED.** The generating elements' orders, number of representatives and smooth structure require the later mathematics.

## N9a′ — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.** Reflexivity uses \(e\in H\), symmetry uses closure under inverses, and transitivity uses closure under multiplication.

The argument works for every subgroup of every group.

**3. COMPARISON — M SAYS MORE.** The equivalence relation implicit in S9 is established explicitly.

**4. UNCARRIED.** None for the identification itself.

## N9b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

\[
|\zeta|^2=\frac14+\frac34=1,
\]

\[
\det\operatorname{diag}(\zeta,\zeta^{-1})=1,
\qquad
\det(\zeta I_3)=\zeta^3=1.
\]

Both generating triples belong to \(G\).

**3. COMPARISON — AGREES.** It verifies the membership implicit in S9.

**4. UNCARRIED.** None for this membership claim.

## N9c — MATHEMATICS

**1. WELL FORMED?** YES for all integer exponents.

**2. TRUE.**

Writing \(\Delta=\operatorname{diag}(\zeta,\zeta^{-1})\),

\[
h_1h_2=h_2h_1=(\Delta,\zeta^2I_3,\zeta).
\]

The general product is

\[
h_1^ah_2^b=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
\]

In particular,

\[
h_1^3=h_2^3=e.
\]

Neither generator is the identity, so both have order exactly \(3\).

**3. COMPARISON — M SAYS MORE.** It supplies the expression for every pair of integer exponents.

**4. UNCARRIED.** None for the commutation and order claims.

## N9d — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.** The generated subgroup is commutative because its two generators commute. Reduction modulo \(3\) is valid for both exponents, including negative exponents.

Equality of two products forces equality of both residues independently.

\[
|H|=3\cdot3=9,
\qquad
H\cong(\mathbb Z/3\mathbb Z)^2.
\]

Printed \(9\). Recomputed \(9\).

The reference to a commutative group must be understood as the generated subgroup. The ambient group is noncommutative.

**3. COMPARISON — M SAYS MORE.** The abstract group structure is established.

**4. UNCARRIED.** None for the finite-group count.

### Independent check of all nine elements

Each entry in the three middle columns is an exponent modulo \(3\). The factors are \(\Delta^a,\zeta^{a+b}I_3,\zeta^b\).

| \(a\) | \(b\) | Spin | Colour | Electric | Required factors |
|---:|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 0 | None |
| 0 | 1 | 0 | 1 | 1 | Colour, electric |
| 0 | 2 | 0 | 2 | 2 | Colour, electric |
| 1 | 0 | 1 | 1 | 0 | Spin, colour |
| 1 | 1 | 1 | 2 | 1 | All three |
| 1 | 2 | 1 | 0 | 2 | Spin, electric |
| 2 | 0 | 2 | 2 | 0 | Spin, colour |
| 2 | 1 | 2 | 0 | 1 | Spin, electric |
| 2 | 2 | 2 | 1 | 2 | All three |

Every row is distinct. All eight nonidentity rows have order \(3\).

## N9e — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

\[
gh=gh'\implies h=h'.
\]

Thus all nine representatives are distinct. The identity fixes every point, and every nonidentity element fixes none.

The paths of N11c establish reachability of each representative from \(g\).

**3. COMPARISON — AGREES** with the nine-endpoint statement and adds explicit path existence.

**4. UNCARRIED.** None for the endpoint count.

## N9f — MATHEMATICS

**1. WELL FORMED?** YES, with \(U\) chosen sufficiently small to lie inside a chart domain.

**2. TRUE BUT THE PROOF HAS A GAP.**

The following steps are valid.

- The finite set \(H\setminus\{e\}\) can be separated from \(e\).
- Continuity gives \(U^{-1}U\cap H=\{e\}\).
- The nine sets \(gUh\) are disjoint.
- The quotient map is open.
- Its restriction to \(gU\) is a homeomorphism onto its image.
- Each such image has nine sheets.

The gap occurs in the assertion that two transported charts differ locally by right multiplication.

The **local lifts** differ by right multiplication. Coordinate charts additionally involve the coordinate maps on \(G\).

To check the missing step, let \(s_1,s_2\) be two local lifts and \(\varphi_1,\varphi_2\) the corresponding charts on \(G\). Locally,

\[
s_2=R_h\circ s_1
\]

for a fixed \(h\in H\). The coordinate transition is therefore

\[
\varphi_2\circ R_h\circ\varphi_1^{-1},
\]

which is smooth.

Even two different charts using exactly the same lift need not have identical coordinate expressions. One may be obtained from another by multiplying every numerical coordinate by \(2\).

The cited smooth quotient theorem independently establishes the conclusion.

\[
9\text{ sheets},\qquad 3+8+1=12.
\]

Both printed numbers are correct.

**3. COMPARISON — M SAYS MORE.** The covering structure and construction of the smooth quotient go beyond S9.

**4. UNCARRIED.** None for the claimed dimension. The direct chart justification requires the missing transition step.

## N9g — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

Boundedness of matrix entries and closedness give compactness. For the path construction, if

\[
\sum_{j=1}^n\theta_j=2\pi k,
\]

subtracting \(2\pi k\) from one angle preserves its exponential and makes the sum zero.

For every \(t\in[0,1]\),

\[
\det\left(V\operatorname{diag}(e^{it\theta_j})V^{-1}\right)
=e^{it\sum_j\theta_j}=1.
\]

The path construction establishes path-connectedness for every \(n\geq1\). Continuous surjection preserves compactness and path-connectedness.

**3. COMPARISON — M SAYS MORE.** S9 does not state either result. S10 states connectedness and compactness.

**4. UNCARRIED.** None for these topological assertions.

## N9h — MATHEMATICS

**1. WELL FORMED?** YES. The left actions on the quotient products have their factorwise meanings.

**2. TRUE.**

The proposed product subgroup would contain

\[
(\Delta,I_3,1).
\]

The first and last factors force \(a=1,\ b=0\) modulo \(3\). The middle factor would then be \(\zeta I_3\), contradicting its required value.

**Part (a).** The fibres of the factorwise quotient map are precisely the cosets of the product subgroup. Equality with the fibres of \(\pi\) would force equality of the subgroups by taking the fibre through \(e\).

**Part (b).** An injective equivariant map preserves stabilizers in both directions. The stabilizer at the image point is

\[
S_0H_SS_0^{-1}
\times U_0H_CU_0^{-1}
\times H_U.
\]

It cannot equal \(H\).

The v0.5 addition is correct. The image of an equivariant map from a nonempty transitive space is a whole orbit. The target is transitive, so every such map is onto, including noninjective ones.

**Part (c).** All matrix identities check.

\[
\det\Lambda(S)=1,\qquad
\det\Theta(u)=u^{-1}u^{-1}u^2=1.
\]

\[
\operatorname{diag}(\Delta,1)
\operatorname{diag}(1,\Delta^{-1})
=\operatorname{diag}(\zeta,\zeta^{-2},\zeta)
=\zeta I_3.
\]

Hence

\[
\Lambda(S\Delta^a)=\zeta^a\Lambda(S),
\quad
\Theta(\zeta^bu)=\zeta^{-b}\Theta(u).
\]

The middle component transforms by the total scalar

\[
\zeta^{a+b}\zeta^{-a}\zeta^{-b}=1.
\]

The last component transforms by \(\zeta^{3b}=1\).

For the inverse, changing the chosen representatives multiplies its middle entry by \(\zeta^{a+b}\), exactly as required by N9c.

Both composites are identities. The local smooth selections exist because the relevant maps are smooth coverings.

The claimed diffeomorphism is valid.

**3. COMPARISON — M SAYS MORE.** The stabilizer obstruction and the explicit underlying product decomposition exceed S9.

**4. UNCARRIED.** None for the group and manifold assertions.

## N9i — MATHEMATICS

**1. WELL FORMED?** YES. The matrix \(i\sigma_2\) is printed explicitly.

**2. TRUE.**

With

\[
J=
\begin{pmatrix}
0&1\\-1&0
\end{pmatrix},
\]

one obtains

\[
J^\dagger J=I_2,\qquad \det J=1,
\]

\[
J\Delta J^{-1}=\Delta^{-1}.
\]

The conjugated element would require \(a=2,\ b=0\). Its required colour component would be \(\zeta^2I_3\), whereas its actual component is \(\zeta I_3\).

Thus \(H\) is not normal. The left action is well defined, associative, unital and transitive.

**3. COMPARISON — M SAYS MORE.** The action and nonnormality establish additional results.

**4. UNCARRIED.** None for those results.

**S9 DIFFERENCE — correct with one omission.** It omits compactness, which N9g also establishes. The nine representatives determine residues, with their identification relative to a chosen starting representative. They do not determine complete winding histories.

**S10 DIFFERENCE — correct.** The dimension, free translations, smoothness and surviving left actions agree. The mathematics additionally gives the exact subgroup structure, covering degree, path-connectedness, transitivity and nonnormality.

---

# 5. Closed paths

## N11a — DEFINITIONS

**1. WELL FORMED?** YES through N11b. The return definition initially uses a starting representative.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS MORE.** It gives precise meanings to movement and return.

**4. UNCARRIED.** Any association of these internal paths with a temporal period.

## N11b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

Path lifting gives existence and uniqueness.

Changing the starting representative from \(g\) to \(gh'\) changes the lift to \(\widetilde c\,h'\). Its endpoint is

\[
ghh'=gh'h
\]

because \(H\) is commutative.

For a general noncommutative subgroup, the new return would be

\[
(h')^{-1}hh'.
\]

Thus the stated independence genuinely uses commutativity.

Projection of \(g\gamma\) gives the converse construction. Right multiplication by a fixed invertible matrix preserves constancy and nonconstancy in each factor.

**3. COMPARISON — M SAYS MORE.** The uniqueness and representative-independence results exceed S11.

**4. UNCARRIED.** Any temporal periodicity or wave condition.

## N11c — MATHEMATICS

**1. WELL FORMED?** YES for every \(a,b\in\mathbb Z\).

**2. TRUE.**

The paths have determinant

\[
e^{2\pi ir_St/3}e^{-2\pi ir_St/3}=1
\]

in spin and

\[
e^{2\pi ir_Ct/3}
e^{2\pi ir_Ct/3}
e^{-4\pi ir_Ct/3}=1
\]

in colour.

For the final colour entry,

\[
e^{-4\pi ir_C/3}
=e^{2\pi ir_C/3}e^{-2\pi ir_C}
=\zeta^{r_C}.
\]

The electric component has modulus \(1\). Its determinant as a single-entry matrix is its actual phase, as the corrected text states.

The four printed examples recompute as follows.

| Return | \((a,b)\) | Residues \((r_S,r_C,r_U)\) |
|---|---|---|
| \(h_1\) | \((1,0)\) | \((1,1,0)\) |
| \(h_2\) | \((0,1)\) | \((0,1,1)\) |
| \(h_1h_2^{-1}\) | \((1,2)\) | \((1,0,2)\) |
| \(h_1h_2\) | \((1,1)\) | \((1,2,1)\) |

All four agree.

The construction also covers the identity, with the constant path.

**3. COMPARISON — M SAYS MORE.** It proves necessity for every path, existence with exactly the necessary movements, and the result for all nine returns.

**4. UNCARRIED.** A common temporal period.

## N11d — MATHEMATICS

**1. WELL FORMED?** YES. The local use of \(c\) for a constant group element in the cancellation example can be disambiguated from the earlier path notation.

**2. TRUE.**

The complete enumeration above gives

\[
2+2+2+2=8
\]

nonidentity returns. Six require precisely two factors and two require all three.

Multiplication by a loop based at the identity preserves both endpoints. A constant factor becomes nonconstant when multiplied by a nonconstant loop.

The cancellation example gives

\[
cL(t)L(t)^{-1}=c.
\]

For the loop based at \(J\),

\[
J^{-1}\Delta J=\Delta^{-1}.
\]

The new endpoint quotient is

\[
(\Delta^{-1},\zeta I_3,1)\notin H,
\]

as N9i established.

The electric example satisfies

\[
e^{2\pi i\cdot0}=e^{2\pi i\cdot1}=1
\]

while remaining nonconstant.

The v0.3 correction is valid.

**3. COMPARISON — M SAYS MORE.** It gives the entire classification and distinguishes necessary from additional movements.

**4. UNCARRIED.** None concerning the illustrated internal movements.

## N11e — MATHEMATICS

**1. WELL FORMED?** YES. The v0.5 addition explicitly covers zero repetitions.

**2. TRUE.**

The lift of the concatenated path ends at

\[
gk_1k_2.
\]

For every \(m\geq0\), the repeated return is \(k^m\).

For nonidentity \(k\),

\[
k^m=
\begin{cases}
e &m\equiv0\pmod3,\\
k &m\equiv1\pmod3,\\
k^2 &m\equiv2\pmod3.
\end{cases}
\]

For \(k=e\), every repetition has return \(e\).

The generator argument is valid because every element of \(H\) is expressible using nonnegative powers of the two generators. For the empty product, \(\chi(e)=1\).

The induction works for every complex vector space, including the zero space.

**3. COMPARISON — M SAYS MORE.** It establishes the exact repetition result and the specified transformation test for arbitrary complex-vector-valued maps.

**4. UNCARRIED.** A universal claim about every conceivable test of generators, or any particular temporal period.

**S11 DIFFERENCE — correct.** The v0.5 removal of the necessity claim concerning preservation under products is justified. The statement about remaining at one event can be realized by assigning a fixed event to these internal paths. The internal-path definitions themselves do not designate any particular event.

---

## N12 — MATHEMATICS

**1. WELL FORMED?** YES for every integer \(m\geq0\).

**2. TRUE.**

\[
\prod_{k=1}^m(g_{k-1}^{-1}g_k)
=g_0^{-1}g_m=h
\]

by adjacent cancellation without rearrangement.

For \(m=0\), \(g_0=gh\) gives \(h=e\).

Order matters already with two legs. For instance, choose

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

**3. COMPARISON — AGREES.** The right-displacement convention makes the ordered product precise.

**4. UNCARRIED.** None for the displacement identity.

**S12 DIFFERENCE — correct** for the identity itself. N12 additionally covers the empty product and explicitly explains order dependence.

---

# 6. The metric

## N13a — DEFINITION

**1. WELL FORMED?** YES with N13a′ supplying the basis verification. The formula specifies squared lengths. The corresponding bilinear form is uniquely determined by polarization.

**2. TRUE?** Inapplicable.

**3. COMPARISON — AGREES** with S13's stated normalization. **M SAYS SOMETHING ELSE** under S14's literal inclusion of the electric generator in the trace normalization.

**4. UNCARRIED.** A unique choice of the three numerical lengths and an unconditional identification between the two normalization conventions.

## N13a′ — MATHEMATICS

**1. WELL FORMED?** YES. The spaces of Hermitian matrices are real vector spaces.

**2. TRUE.**

For Hermitian \(A,B\),

\[
\overline{\operatorname{tr}(AB)}
=\operatorname{tr}(BA)=\operatorname{tr}(AB).
\]

For nonzero Hermitian \(A\),

\[
2\operatorname{tr}(A^2)>0.
\]

The orthonormal families have exactly the required real dimensions \(3\) and \(8\). Hence they are bases.

For every integer \(n\),

\[
\frac{d^2}{d\theta^2}e^{in\theta}
=-n^2e^{in\theta}.
\]

Consequently the first metric gives the value

\[
\frac{n^2}{R_E^2}.
\]

The literal single-entry normalization gives

\[
2T^2=1
\iff T=\pm\frac1{\sqrt2}.
\]

For both signs,

\[
d\theta^2=\frac12\,da^2,
\]

and therefore

\[
R_E^2da^2=2R_E^2d\theta^2.
\]

The second value is exactly

\[
\frac{n^2}{2R_E^2}.
\]

| \(n\) | First normalization | Second normalization |
|---:|---|---|
| 0 | \(0\) | \(0\) |
| \(1,-1\) | \(1/R_E^2\) | \(1/(2R_E^2)\) |
| \(2,-2\) | \(4/R_E^2\) | \(2/R_E^2\) |
| \(3,-3\) | \(9/R_E^2\) | \(9/(2R_E^2)\) |

The v0.5 correction handles both signs completely.

**3. COMPARISON — M SAYS MORE.** It exposes the factor-of-two distinction and gives the harmonic calculation.

**4. UNCARRIED.** Which normalization S14 intended. The printed words alone cannot settle that intention.

## N13b — MATHEMATICS

**1. WELL FORMED?** YES under the ordinary meaning of a smooth Riemannian metric and its distance, with positive \(R_S,R_C,R_E\).

**2. TRUE.**

**Part (i).**

\[
\operatorname{tr}(Y_S^2)
=-\sum_{j,k}s_js_k\operatorname{tr}(T_jT_k)
=-\frac12\sum_js_j^2.
\]

The identical calculation applies to colour. The resulting expression is independent of the normalized bases.

**Part (ii).**

For \(\gamma(t)=g\exp(tY)\),

\[
\gamma(t)^{-1}\gamma'(t)=Y.
\]

Thus the speed is constant and the signed-angle result is

\[
L=R|\theta|.
\]

The case \(\theta=0\) gives zero.

**Part (iii).** The mixed bilinear entries between distinct factors vanish by polarization.

**Part (iv).**

\[
(gk)^{-1}(vk)=k^{-1}(g^{-1}v)k.
\]

Trace invariance under conjugation preserves the first two terms. The electric component is unchanged.

The metric consequently descends, with

\[
d_{G/H}(\pi(a),\pi(b))
=\min_{h\in H}d_G(a,bh).
\]

There are exactly nine candidate distances.

Strict decrease occurs, for example, whenever \(a=e\) and \(b=h_1\). The quotient distance is \(0\), while \(d_G(e,h_1)>0\).

The attainment statement now follows from compactness, connectedness and the Hopf–Rinow theorem. The metric distances induce the manifold topologies.

The v0.5 addition closes the previously identified attainment issue. The infimum identity itself does not require attainment.

**3. COMPARISON — M SAYS MORE.** It proves basis independence, descent, lengths, the quotient distance and attainment.

**4. UNCARRIED.** A choice of the numerical lengths or of this metric for all subsequent applications.

---

## N15a — MATHEMATICS

**1. WELL FORMED?** YES. Invariance is expressly taken with respect to all left translations. The rotation matrix uses the orientation from the complex coordinate \(w\).

**2. TRUE.**

**Part (i).** The descent condition is precisely invariance under conjugation by \(H\). The stabilizer at \(\pi(e)\) is \(H\), and its tangent action is \(\operatorname{Ad}(h)\).

This establishes necessity and sufficiency for metrics preserved by every left translation.

**Part (ii).**

Direct multiplication gives

\[
\Delta
\begin{pmatrix}
ix&w\\-\overline w&-ix
\end{pmatrix}
\Delta^{-1}
=
\begin{pmatrix}
ix&\zeta^2w\\
-\overline{\zeta^2w}&-ix
\end{pmatrix}.
\]

The angle is

\[
\frac{4\pi}{3}\equiv-\frac{2\pi}{3}\pmod{2\pi}.
\]

The exact trigonometric values are

\[
\cos(4\pi/3)=-\frac12,\qquad
\sin(4\pi/3)=-\frac{\sqrt3}{2}.
\]

For

\[
M=\begin{pmatrix}a&b\\b&d\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

the equality \(MJ=JM\) gives

\[
b=0,\qquad a=d.
\]

Positivity requires \(a>0\).

Also,

\[
\det(R-I)=2-2\cos(4\pi/3)=3\ne0.
\]

Therefore all cross terms between the rotating plane and the fixed space vanish.

The fixed space has dimension

\[
1+8+1=10.
\]

A symmetric \(10\times10\) matrix has

\[
10+\frac{10\cdot9}{2}=55
\]

independent entries. The positive definite subset has the same dimension.

The family has

\[
1+55=56
\]

real parameters, subject to positivity.

**Part (iii).**

\[
Y_S^2=-|w|^2I_2,
\]

so

\[
-2R_S^2\operatorname{tr}(Y_S^2)=4R_S^2|w|^2.
\]

All printed numbers agree.

**3. COMPARISON — AGREES** with S15 under the specified meaning of invariance. The full derivation says more.

**4. UNCARRIED.** The choice of a particular member of the family.

## N15b — MATHEMATICS

**1. WELL FORMED?** YES. The coefficients of \(D\) are understood in the normalized Hermitian colour basis, as specified in the v0.3 addition. The page's source values are supplied in the document.

**2. TRUE.**

The positivity calculation is exact for every nonzero real column \(x\).

\[
x^TMx=\alpha\|x\|^2+(Y^Tx)^2>0,
\qquad \alpha=\frac{12}{73}>0.
\]

For \(\alpha\leq0\), a nonzero vector perpendicular to \(Y\) prevents positive definiteness.

Put \(s=Y^TY\). The coefficient of \(YY^T\) in the product of the proposed inverse with \(M\) is

\[
\frac1\alpha-\frac1{\alpha+s}
-\frac{s}{\alpha(\alpha+s)}
=\frac{\alpha+s-\alpha-s}{\alpha(\alpha+s)}
=0.
\]

The inverse formula is correct.

Both matrices preserve the required spin decomposition. Their colour-electric entries are

\[
\frac m2d_c,\qquad
-\frac{md_c}{2\alpha(\alpha+s)}.
\]

Since \(m>0\) and \(D\ne0\), at least one such entry is nonzero in each matrix.

### Independent exact arithmetic

| Quantity | Document | Recomputed |
|---|---:|---:|
| \(506^2\) | Implicit | \(256036\) |
| \(p^2\) | \(506^2-1\) | \(256035\) |
| \(140098^2\) | Implicit | \(19627449604\) |
| \(q^2\) | \(140098^2-1\) | \(19627449603\) |
| \(p^2+q^2\) | \(19627705638\) | \(19627705638\) |
| \(p^2q^2\) | \(5025314059104105\) | \(5025314059104105\) |
| \(49(p^2+q^2)\) | \(961757576262\) | \(961757576262\) |

The exact inputs give

\[
p=\sqrt{256035},\qquad
q=\sqrt{19627449603},
\]

\[
m=\frac{\sqrt{256035}+\sqrt{19627449603}}3.
\]

Because \(3m=p+q\),

\[
\begin{aligned}
\operatorname{tr}(D^2)
&=m^2+(p-m)^2+(q-m)^2\\
&=p^2+q^2-3m^2.
\end{aligned}
\]

Therefore

\[
\begin{aligned}
Y^TY
&=2(p^2+q^2)-6m^2+\frac{m^2}{4}\\
&=2(p^2+q^2)-\frac{23}{4}m^2\\
&=\frac{49(p^2+q^2)-46pq}{36}\\
&=\frac{961757576262-46\sqrt{5025314059104105}}{36}.
\end{aligned}
\]

This exactly reproduces every printed coefficient.

### Independent proof of the integer bounds

Let

\[
A=961757576262,\quad
D_0=5025314059104105.
\]

The two integers requiring comparison with \(46\sqrt{D_0}\) are

\[
A-36(26624907266)=3260914686,
\]

\[
A-36(26624907267)=3260914650.
\]

Both are positive. Exact squaring gives

\[
46^2D_0=10633564549064286180,
\]

\[
3260914686^2-46^2D_0=40306192416>0,
\]

\[
3260914650^2-46^2D_0=-194479663680<0.
\]

Consequently,

\[
\boxed{26624907266<Y^TY<26624907267}.
\]

The weaker printed bounds \(10^{10}<Y^TY<10^{11}\) also hold.

No rounding is involved.

The historical claims about prior numerical runs cannot be verified from the supplied text.

**3. COMPARISON — M SAYS MORE.** This is an explicit non-product member of the family described by S15.

**4. UNCARRIED.** The reason for choosing the supplied numerical inputs and the assertion that the external page actually uses them.

## N15c — NOT FIXED

**1. WELL FORMED?** YES.

**2. TRUE?** The document itself selects no unique metric. The three-parameter family, its equal-length subfamily and N15b's mixed example coexist mathematically.

The quoted assertions about fitted spectra lack the underlying calculation in this message.

**3. COMPARISON — M SAYS MORE.** It distinguishes a metric used in an individual calculation from a unique metric of the Geometry.

**4. UNCARRIED.** The external numerical fit conclusions and any unique metric selection.

## N15d — NOT FIXED

**1. WELL FORMED?** YES. The three unknown lengths have been defined.

**2. TRUE?** Their numerical determination is unavailable.

| Supplied quantity | Audit |
|---|---|
| \(10\ \mathrm{meV}\) | Hypothetical input, no derivation supplied |
| \(17.1\ \mathrm{\mu m}\) per radian | Rounded external output, underlying calculation absent |
| \(1.16\ \mathrm{pm}\) per radian | Rounded external output, underlying calculation absent |
| \(v/R_C\) | No numerical determination supplied |

These values cannot be independently recomputed from this message. No uncertainties or unrounded underlying values are supplied.

**3. COMPARISON — M SAYS MORE.** S13 and S14 name lengths. N15d records the absence of a determination within the supplied mathematics.

**4. UNCARRIED.** All numerical length estimates and their dependence on the hypothetical input.

**S13–S15 DIFFERENCE — correct.**

The five distinctions survive the audit. Two additional points merit recording.

- At \(n=0\), the two harmonic values coincide even though the metric normalizations differ.
- The assumption of preservation by all left translations is essential to the count \(56\). The document does state this qualification.

---

# 7. The wave

## N16a — DEFINITION

**1. WELL FORMED?** YES for a specified map. Since the domain is nonempty, existence of such a map entails \(V\ne\varnothing\).

**2. TRUE?** Inapplicable.

**3. COMPARISON — AGREES** with the ordinary map interpretation and the inclusion of every time.

**4. UNCARRIED.** Any mechanism relating values at different times or establishing which values occur.

## N16b — MATHEMATICS

**1. WELL FORMED?** YES, including arbitrary codomains.

**2. TRUE.**

Pullback through the quotient gives invariance. Conversely, invariance makes

\[
\Phi(X,\pi(g))=\widetilde\Phi(X,g)
\]

independent of the representative.

Surjectivity gives uniqueness.

This remains true for every equivalence relation on every set. If an involved collection of maps is empty, the correspondence is still valid.

**3. COMPARISON — M SAYS MORE.** S16 gives the notation. N16b establishes the exact descent condition.

**4. UNCARRIED.** Regularity, temporal dependence and any choice of codomain.

## N16c — DEFINITION

**1. WELL FORMED?** YES, with \(\theta\in\mathbb R\).

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS MORE.** It distinguishes the numerical label, group representative and quotient point.

**4. UNCARRIED.** The interpretation of those labels as the physical attribute values.

## N16c′ — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

For \(a,b\in\{0,1,2\}\) and \(k\in\mathbb Z\), the complete labels are

\[
\left(
\theta+\frac{2\pi b}{3}+2\pi k,\
S\Delta^a,\
\zeta^{a+b}U
\right).
\]

The three phase offsets modulo \(2\pi\) are

\[
0,\quad \frac{2\pi}{3},\quad \frac{4\pi}{3}.
\]

The nine distinct representatives each admit countably infinitely many angle representatives.

\[
9\cdot|\mathbb Z|=|\mathbb Z|.
\]

All claims agree.

**3. COMPARISON — M SAYS MORE.** S16 does not give the full nonuniqueness.

**4. UNCARRIED.** The assignment of the named attributes to particular dependence of the wave.

**S16 DIFFERENCE — substantially correct.** It should qualify its reference to the zero map by the existence of a distinguished zero in the relevant codomain. N16a allows arbitrary sets, whereas the twisted examples use complex-valued maps.

---

## N17a — DEFINITION

**1. WELL FORMED?** YES.

**2. TRUE?** Inapplicable as a definition. The observation for \(\chi=1\) follows immediately from N16b.

**3. COMPARISON — M SAYS MORE.** It generalizes the specified transformation in S17(c) to every character.

**4. UNCARRIED.** Flatness, smoothness, differentiation and the construction of the complex line mentioned in S17(c).

## N17b — MATHEMATICS

**1. WELL FORMED?** YES. The conditions \(x^3=y^3=1\) imply \(|x|=|y|=1\).

**2. TRUE.**

There are exactly three possible values for each generator,

\[
1,\ \zeta,\ \zeta^2.
\]

Hence there are exactly

\[
3^2=9
\]

characters.

For \(r,s\in\{0,1,2\}\),

\[
\chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb}.
\]

The complete list of generator images is

| \(r\) | \(s\) | \(\chi(h_1)\) | \(\chi(h_2)\) |
|---:|---:|---|---|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | \(\zeta\) |
| 0 | 2 | 1 | \(\zeta^2\) |
| 1 | 0 | \(\zeta\) | 1 |
| 1 | 1 | \(\zeta\) | \(\zeta\) |
| 1 | 2 | \(\zeta\) | \(\zeta^2\) |
| 2 | 0 | \(\zeta^2\) | 1 |
| 2 | 1 | \(\zeta^2\) | \(\zeta\) |
| 2 | 2 | \(\zeta^2\) | \(\zeta^2\) |

The specified character is \(\chi_{2,0}\).

The generator-to-product step is supplied by N11e.

**3. COMPARISON — M SAYS MORE.** It classifies all the characters.

**4. UNCARRIED.** Any additional structure of the associated complex line.

## N17c — MATHEMATICS

**1. WELL FORMED?** YES for the scalar maps and one-form transformations. The unqualified distinction between a one-form and a function is inconsistent with the later account of its codomain.

**2. FALSE.** The scalar results, transformation identities and norm result are true. The unrestricted assertion that a one-form is not a function is false.

For distinct characters, choose \(h\) with \(\chi(h)\ne\chi'(h)\). Then

\[
(\chi(h)-\chi'(h))F(g)=0
\]

forces \(F(g)=0\) for every \(g\).

Also,

\[
|F(gh)|=|\chi(h)||F(g)|=|F(g)|.
\]

Both the v0.5 generalization and the zero-map exception are correct.

For a one-form,

\[
R_h^*(\pi^*\beta_0)=\pi^*\beta_0
\]

follows from \(\pi R_h=\pi\). A nonzero one-form transforming by \(\zeta^{-1}\) under \(h_1\) cannot have this form.

The preserved metric gives an isometry of the tangent spaces, hence of their complex covector spaces. Multiplication by a unit complex number preserves the covector norm. Thus \(|\beta|\) descends.

**Counterexample class.** Every complex one-form on a manifold \(M\) is a function

\[
M\longrightarrow T^*M\otimes_{\mathbb R}\mathbb C
\]

whose value at each point lies over that point. This includes all the twisted one-forms considered here.

**Smallest concrete instance.** On \(\mathbb R\), the one-form \(dx\) is the function \(x\mapsto(x,1)\) under the ordinary identification of the cotangent bundle with \(\mathbb R^2\).

**Instance within the stated group.** Define

\[
\beta=\overline{S_{11}}\frac{du}{iu}.
\]

Under \(h_1\), the coefficient gains \(\zeta^{-1}\). Under \(h_2\), the coefficient is unchanged and \(du/u\) is unchanged. This is a nonzero example with precisely the stated transformation and with values in the complex cotangent bundle.

The assertion would be true if restricted to scalar-valued functions. That restriction is absent from the sentence inside N17c.

**3. COMPARISON — M SAYS MORE.** The supplied interpretation of the transformation of a one-form and the descent of its norm are additional mathematical statements.

**4. UNCARRIED.** The construction of the claimed flat complex line and the differentiability of a general twisted scalar map.

## N17d — NOT FIXED

**1. WELL FORMED?** YES, with one qualification. S17(d) specifies a scalar and a one-form together. The list in N17d mentions the one-form without explicitly retaining the accompanying scalar.

**2. TRUE?** No unique choice is established internally.

**3. COMPARISON — M SAYS LESS.** It records the alternatives without the complete construction of each.

**4. UNCARRIED.** A unique wave type, regularity conditions, the measure and the complete orthonormal family.

## N17e — MATHEMATICS

**1. WELL FORMED?** YES. The two-dimensional representation is distinguished from the six-dimensional representation in N18b.

**2. TRUE.**

For \(n=-3,0\),

\[
\zeta^{-3}=1,\qquad \zeta^0=1.
\]

Thus

\[
\rho_{-3}(h_2)=\rho_0(h_2)=I_2.
\]

For every integer \(n\),

\[
\rho_n(h_1)=
\operatorname{diag}(\zeta,\zeta^{-1}).
\]

Neither eigenvalue is \(1\), so its fixed space has dimension zero.

The complex span argument is valid because taking \(u=1\) already includes all of \(SU(2)\), whose complex span is the full matrix space.

Writing

\[
z=\rho_n(h)\xi-\xi,
\]

the test matrix \(A=z\eta^\dagger\) gives

\[
z^\dagger A\eta=\|z\|^2\|\eta\|^2.
\]

This proves the necessity of the fixed-vector condition for nonzero \(\eta\).

For the twisted case,

\[
\rho_n(h)\xi=\overline{\chi(h)}\xi.
\]

At \(h_1\), this gives the \(\zeta\) eigenspace \(\mathbb Ce_1\). At \(h_2\), it gives \(3\mid n\).

All signs and conjugations agree.

**3. COMPARISON — M SAYS MORE.** It extends the two printed windings to every integer and identifies the exact twisted eigenspace.

**4. UNCARRIED.** The identification of these windings with particular physical charges and the differentiability construction.

**S17 DIFFERENCE — substantially correct.** Its v0.5 explanation of a one-form as a map into a bundle directly exposes the unrestricted assertion in N17c. It correctly identifies the missing measure, complete family, regularity assumptions and line construction.

---

# 8. The four roles without coordinates

## N18a — MODEL PREMISE

**1. WELL FORMED?** YES, with the local-coordinate and chart qualifications already recorded.

**2. TRUE?** Inapplicable. The exclusion of four attributes from the coordinate assignment is a premise.

**3. COMPARISON — AGREES** with the absence-of-coordinates clause.

**4. UNCARRIED.** The proposed roles of the four attributes, their mathematical responses and the asserted mixing mechanism.

## N18b — MATHEMATICS

**1. WELL FORMED?** YES. The tensor product is complex, and \(w^\dagger\) uses its standard Hermitian inner product.

**2. TRUE.**

The representation has dimension

\[
2\cdot3=6.
\]

The two return matrices are

\[
\rho_n(h_1)=\operatorname{diag}(\zeta^2,1)\otimes I_3,
\]

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

The full residue calculation is

| \(n\bmod3\) | \(\rho_n(h_2)\) scalar | \(\dim_{\mathbb C}W\) |
|---:|---|---:|
| 0 | \(\zeta\) | 0 |
| 1 | \(\zeta^2\) | 0 |
| 2 | 1 | 3 |

For \(n\equiv2\),

\[
W=e_2\otimes\mathbb C^3.
\]

The invariance calculation is correct because

\[
w^\dagger\rho_n((gh)^{-1})v
=(\rho_n(h)w)^\dagger\rho_n(g^{-1})v.
\]

The stronger claim for every \(v\ne0\) follows from the full complex matrix span.

### Span calculation

For every \(m\geq2\), the complex span of \(SU(m)\) contains \(I\) and every derivative at zero of \(\exp(tX)\), where \(X\in su(m)\).

The span is closed because it is finite-dimensional. It thus contains \(su(m)+i\,su(m)\).

Every traceless complex matrix \(A\) has the decomposition

\[
A=\frac{A-A^\dagger}{2}
+i\frac{A+A^\dagger}{2i},
\]

with both indicated summands before multiplication by \(i\) belonging to \(su(m)\).

Adding scalar matrices gives all complex matrices.

The tensor-product span has dimension

\[
2^2\cdot3^2=4\cdot9=36=6^2.
\]

The use of this span is therefore valid.

### Copy calculation

The conjugate-linearity correction is necessary. For the ordinary tensor product,

\[
(iw)^\dagger\rho_n(g^{-1})v
=-i\,w^\dagger\rho_n(g^{-1})v,
\]

whereas placing \(i\) on \(v\) gives the opposite sign.

The conjugate vector space removes this conflict.

If the displayed sum of functions vanishes, the trace argument gives

\[
\sum_jv_jw_j^\dagger=0.
\]

The linearly independent \(w_j\) admit a dual family \(x_k\), so applying the matrix to \(x_k\) gives \(v_k=0\).

Consequently the coefficient map is injective and its image has complex dimension

\[
3\cdot6=18.
\]

Left translation acts on each \(v_j\) through \(\rho_n\). All three copies are independent.

**Stronger result.** The same proof establishes the multiplicity calculation for any finite-dimensional representation whose complex span is the full matrix space, with multiplicity equal to the dimension of its fixed subspace.

**3. COMPARISON — M SAYS MORE** about this specified sector and **M SAYS LESS** about flavour generally.

**4. UNCARRIED.** The identification of copies with flavours, mass eigenvectors, a transition between specified physical bases and any change of the wave arising from mixing.

## N18c — NOT STATED ON FILE

**1. WELL FORMED?** YES as a statement of missing mathematics. The response descriptions have no specified mathematical arguments or outputs.

**2. INTERNAL ABSENCE.** Confirmed. The quoted relation \(m=E_{\rm rest}/C^2\) appears, but no construction of a whole or response follows elsewhere in the supplied document.

**3. COMPARISON — M SAYS LESS.** It identifies the missing content of S18 and S19.

**4. UNCARRIED.** The response of a whole, binding accounting, an additional oscillator, tidal measurement, free fall, the external source, current action, calibration and polarization.

**S18–S19 DIFFERENCE — correct with one important qualification.** The coefficient-space multiplicity is established. The physical interpretation of that multiplicity and any physical transition between bases are separate. N27c supplies a passive basis change. Its v0.5 universal distinction between two matrices requires the correction identified below.

---

# 9. Where, when and what

## N20 — DEFINITION

**1. WELL FORMED?** YES for the ordinary wave of N16a. The wave dependence for the alternative twisted constructions requires the corresponding interpretation of N17.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS SOMETHING ELSE.** S20 describes a historical research aim. N20 supplies a particular mathematical reading of its terms.

**4. UNCARRIED.** The historical claim, the general attribution of all listed properties to the internal point and their specific physical meanings.

**S20 DIFFERENCE — correct.** It could also record that dependence of a wave is an added component of the definition.

---

## N21a — DEFINITION

**1. WELL FORMED?** YES for every topological space, including the empty space.

**2. TRUE?** Inapplicable.

**3. COMPARISON — AGREES** with the mathematical meaning of compactness.

**4. UNCARRIED.** The ride analogy, periodicity and the identification of dimensions with independent circular movements.

## N21b — MATHEMATICS

**1. WELL FORMED?** YES under the stated path topologies.

**2. TRUE.**

Compactness follows from N9g.

If

\[
\gamma(t)=(X_0,\gamma_K(t)),
\]

then the event projection is \(X_0\) for every \(t\), including both endpoints.

This conclusion holds for every internal space, compact or otherwise. The internal endpoints may differ.

**3. COMPARISON — M SAYS LESS.** The fixed event is established only for paths selected to have constant event part.

**4. UNCARRIED.** The proposition that compactness forces return or keeps the event fixed.

## N21c — MATHEMATICS

**1. WELL FORMED?** YES with the conventional Pauli and Gell-Mann matrices. Their entries are not all reproduced.

**2. TRUE.**

### Part (i)

The three spin generators and first seven colour generators give

\[
3+7=10
\]

directions with least group period \(4\pi\).

Their nonzero eigenvalues after the Hermitian normalization are \(\pm1/2\). Thus

\[
e^{iT/2}=1\iff T\in4\pi\mathbb Z.
\]

For the eighth colour generator,

\[
\lambda_8/2=\frac1{2\sqrt3}\operatorname{diag}(1,1,-2).
\]

At \(T=4\sqrt3\pi\), the three phases are

\[
2\pi,\quad2\pi,\quad-4\pi.
\]

The exponential is \(I_3\). The first phase requires \(T\in4\sqrt3\pi\mathbb Z\), so the printed least period is correct.

The electric period is \(2\pi\).

| Directions | Count | Printed least period | Recomputed |
|---|---:|---|---|
| Spin | 3 | \(4\pi\) | \(4\pi\) |
| First seven colour | 7 | \(4\pi\) | \(4\pi\) |
| Eighth colour | 1 | \(4\sqrt3\pi\) | \(4\sqrt3\pi\) |
| Electric | 1 | \(2\pi\) | \(2\pi\) |

Total \(10+1+1=12\).

No nonidentity element of \(H\) occupies only one factor. Hence none of these periods shortens in the quotient.

The initial velocities are independent because each \(Y_k\) is part of a basis and each scaling \(T_k\) is nonzero.

### Part (ii)

For the proposed direction, the exponential belongs to \(H\) only when it is the identity. This would require

\[
t=2\pi k,\qquad \sqrt2t=2\pi m.
\]

If \(t\ne0\), then \(k\ne0\), giving the contradiction

\[
\sqrt2=m/k.
\]

The direction never returns at nonzero parameter.

For arbitrary \(Y\), the proposed closed curve uses

\[
a(t)=\frac{\sin(2\pi t)}{2\pi}.
\]

Its endpoint and derivative data are

\[
a(0)=a(1)=0,\qquad
a'(0)=1.
\]

The chain rule gives the desired initial velocity, including the zero case.

The v0.4 repair is complete. The curve may retrace itself, precisely as the v0.5 qualification states.

### Part (iii)

Commuting skew-Hermitian matrices are simultaneously unitarily diagonalizable. The traceless diagonal subspace of \(su(n)\) has real dimension \(n-1\).

Therefore

\[
\dim A\leq(2-1)+(3-1)+1=4.
\]

The four printed diagonal directions realize the bound.

### Infinite family

Put \(c=\cos(s/2)\) and \(d=\sin(s/2)\) locally for this calculation. Matrix multiplication gives

\[
\sigma_1\sigma_3=-i\sigma_2,\qquad
\sigma_3\sigma_1=i\sigma_2,\qquad
\sigma_1\sigma_3\sigma_1=-\sigma_3.
\]

Thus

\[
\operatorname{Ad}(e^{si\sigma_1/2})(i\sigma_3/2)
=
(c^2-d^2)i\sigma_3/2+2cd\,i\sigma_2/2,
\]

which equals the printed cosine-sine expression.

It gives distinct tangent vectors for \(0\leq s<2\pi\). The definition of direction in N25a as a vector makes this distinction precise.

**Stronger result.** There are continuum many such vectors, since the displayed family is injectively parametrized by a real interval and the tangent space itself has continuum cardinality.

**3. COMPARISON — M SAYS MORE.** It distinguishes periodic exponential paths, arbitrary closed curves, independent directions and commuting directions.

**4. UNCARRIED.** Any literal identification of dimension with the total number of possible circular movements. Any assertion that compactness makes every exponential path return.

**S21 DIFFERENCE — correct.** The distinction between a retracing curve and a simple circle is important and is now explicit. The mismatch between the article's \(1,2,8\) and the chosen \(1,3,8\) is genuine.

---

## N22 — MATHEMATICS

**1. WELL FORMED?** YES for integer \(n\geq0\), with \(T^0\) understood as the trivial group if included.

**2. TRUE.**

The determinant calculations give

\[
\det(i\sigma_1)=i^2(-1)=1,
\qquad
\det(i\sigma_2)=i^2(-1)=1.
\]

Direct multiplication gives

\[
(i\sigma_1)(i\sigma_2)=-i\sigma_3,
\]

\[
(i\sigma_2)(i\sigma_1)=i\sigma_3.
\]

These are different. Embedding both matrices diagonally with a final entry \(1\) proves the corresponding result in \(SU(3)\).

For the first comparison,

\[
\dim T^2=2,\qquad \dim SU(2)=3.
\]

For the second,

\[
\pi_1(T^8)\cong\mathbb Z^8,
\qquad
\pi_1(SU(3))=\{e\}.
\]

The asserted topological distinctions follow. The cited simple-connectedness theorem is applicable.

**3. COMPARISON — M SAYS MORE.** S22 gives a qualitative distinction. N22 proves exact group and topological distinctions.

**4. UNCARRIED.** The general meaning of an arbitrary eight-component internal structure.

**S22 DIFFERENCE — correct.**

---

## N23a — DEFINITION

**1. WELL FORMED?** YES.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS MORE.** The torus interpretation selects a particular global topology and product structure.

**4. UNCARRIED.** The assertion that the author's prose uniquely determines tori.

## N23a′ — MATHEMATICS

**1. WELL FORMED?** YES under N23a's interpretation.

**2. TRUE.**

\[
\dim\left(\{X\}\times T^1\times T^2\times T^8\right)
=0+1+2+8=11.
\]

The eight colour directions in N21c are independent and periodic. N22 distinguishes \(SU(3)\) from \(T^8\).

This is a valid counterexample to the inference from a basis of periodic directions to torus topology.

**3. COMPARISON — M SAYS MORE.** It gives a dimension total and excludes a general inference suggested by the ride description.

**4. UNCARRIED.** The unique identification of the rides with the stated groups.

## N23b — MATHEMATICS

**1. WELL FORMED?** YES, including the exclusion of constant loops from the movement assertion.

**2. TRUE.**

For any product of spaces, a nonconstant loop in one component and constant paths in all other components yields a loop moving in that component alone.

In the quotient, N11d establishes the required two-factor minimum for a nonidentity return. N9h(c) separately establishes the underlying smooth product description.

The two statements are compatible.

**3. COMPARISON — M SAYS MORE.** It distinguishes independent movement in the direct product from required movement for nonidentity returns in the specified quotient.

**4. UNCARRIED.** The use of rides to measure physical attributes and the claim that a particular ride corresponds uniquely to a named attribute.

**S23 DIFFERENCE — substantially correct, with one overstatement.**

The numerical counts are exact.

| Construction | Recomputed dimension |
|---|---:|
| Three rides interpreted as \(T^1,T^2,T^8\) | 11 |
| Three positive-length circles | 3 |
| Chosen quotient | 12 |

The quoted external code is unavailable beyond its extract.

The paragraph's assertion excluding a map commuting with left multiplication requires **injectivity** if it means to exclude every such map.

For example, the factorwise subgroup

\[
K=\langle\Delta\rangle
\times\langle\zeta I_3\rangle
\times\langle\zeta\rangle
\]

contains \(H\). Consequently,

\[
gH\longmapsto gK
\]

is a well-defined equivariant surjection onto a product of the three factor quotients.

Here

\[
|K|=27,\qquad [K:H]=3.
\]

The map is three-to-one. N9h(b) correctly excludes injective equivariant maps. The more general exclusion in the DIFFERENCE paragraph does not follow unless its word “matched” entails a one-to-one correspondence.

---

# 10. Paths through all coordinates

## N24a — DEFINITION

**1. WELL FORMED?** YES under the chart premise and product topology.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS LESS.** It defines the admissible continuous paths. It does not establish that anything takes all of them.

**4. UNCARRIED.** The claim that all possible paths are taken, their contributions, their aggregation and the original three-dimensional formula.

## N24a′ — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The projection argument proves necessity. The inverse-image calculation

\[
\gamma^{-1}(W\times V)
=
\gamma_E^{-1}(W)\cap\gamma_K^{-1}(V)
\]

proves sufficiency because these products form a basis.

The argument holds for every pair of topological spaces. Its extension to arbitrary products uses the finite-coordinate basic open sets.

**3. COMPARISON — M SAYS MORE** about continuity and **M SAYS LESS** about the all-paths assertion.

**4. UNCARRIED.** Any selection, weighting or summation of paths.

## N24b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

For each evenly covered neighbourhood \(V\subseteq G/H\),

\[
(\operatorname{id}_E\times\pi)^{-1}(W\times V)
=\coprod_{h\in H}W\times V_h.
\]

Each sheet maps homeomorphically onto \(W\times V\).

There are \(9\) sheets, independently of the dimension or cardinality of \(E\).

The path lift is unique given its starting representative. Closure of a product path is precisely equality of both component endpoints.

The return classification applies to the internal component of every such closed path.

**3. COMPARISON — M SAYS MORE** about lifts and closure.

**4. UNCARRIED.** Any actual contribution or sum over paths.

## N24c — DEFINITION BY REFERENCE

**1. WELL FORMED?** The reference is identifiable. The referenced mathematical definition is absent from this message. Its domain, codomain, weighting, step conventions and summation cannot be checked.

**2. TRUE?** Inapplicable. The asserted contents of M3a and M3b cannot be verified.

**3. COMPARISON — M SAYS LESS.** The reference does not supply the requested dimensional extension inside this document.

**4. UNCARRIED.** The three-dimensional starting formula, its four-dimensional extension, its sixteen-dimensional extension, and the connection between finite-step and continuous paths.

## N24d — NOT STATED ON FILE

**1. WELL FORMED?** The missing finite subset and step table are identifiable in general terms. Their required detailed structure depends on the absent premise-2 document.

**2. INTERNAL ABSENCE.** Confirmed. No particular finite discretization and no step table are supplied.

**3. COMPARISON — M SAYS LESS.** It identifies missing ingredients of an intended finite construction.

**4. UNCARRIED.** The complete finite-path calculation.

**S24 DIFFERENCE — correct.**

The v0.5 finite-set proof is valid for every finite subset, including the empty set, for which no path from \([0,1]\) exists.

For nonempty finite \(F\) in a Hausdorff space, every singleton is closed. Every subset is a finite union of singletons, hence closed and open. Thus \(F\) is discrete.

The continuous image of connected \([0,1]\) is connected, so a path into \(F\) is constant.

The additional sampling observation is valid here because \(E\times G/H\) is path-connected under the chart premise. A finite sequence admits continuous connecting arcs, with repeated samples also allowed. No interpolation procedure or contribution assignment is specified.

---

# 11. Audit of the eleven absence entries

These are checked against the supplied document alone.

| Entry | Internal finding |
|---|---|
| 1. Event topology, smooth structure and orientation | **Qualified absence.** N3b explicitly supplies a conditional topology and smooth structure. Its coordinate order induces an orientation. There is no independent unconditional selection. N4b confirms the orientation reversal for \(c>0\). |
| 2. General event metric | **Confirmed.** The restricted expression has one negative and three positive directions when \(h\) is positive definite and \(Cf\ne0\). At \(Cf=0\), it is degenerate. No general metric is supplied. |
| 3. Product over events | **Qualified absence.** N2b, N3a and N7 explicitly state the product as a premise of this document. Its asserted absence from earlier source formulations cannot be independently checked. |
| 4. Same internal geometry at every event | **Qualified absence.** The internal set is fixed. N13a and N15a construct metrics on that set. No general requirement equates the metric assignments at all events. |
| 5. Angles, product metrics and distances between spaces | **Confirmed with qualification.** Internal mixed metrics are actually exhibited in N15b. No specified metric joining the event and internal directions is supplied. A distance between points belonging to different sets requires additional construction. |
| 6. Dimensions for four further attributes | **Confirmed under the chosen premise.** N2a names spaces without dimensions. N18a and N27a assign no additional coordinates. The dimension of the multiplicity space in N18b answers a different question. |
| 7. Paths through multiple internal factors | **Partial absence correctly identified.** N11c–N11e settle the return requirements. N16b, N17 and N18b settle several conditional wave transformations. No single compulsory collection of paths or transformation is selected. The separate standing-wave document is unavailable. |
| 8. Metric on \(E\times G/H\) | **Confirmed as an absence of selection.** No such metric is specified. Mathematical existence is a separate question, since product metrics can be constructed from choices on each component. |
| 9. Meaning of encoded | **Confirmed.** No general mathematical definition is supplied. Specific transformation behaviour is given later. |
| 10. Responses of inertia and the last two attributes | **Confirmed.** N18c and N27f identify the same absence. |
| 11. Finite internal point set and step table | **Confirmed.** N24d identifies the same missing construction. The referenced material is unavailable. |

The list of unresolved choices at the end of section 11 contains three items. The later addition of N27d brings the complete count to four.

---

# 12. Approved wording of A2

The exact approval history cannot be established from the mathematical statements. The document expressly says that the complete wording was supplied by the lead and was absent from the quoted message files.

## N25a — DEFINITION

**1. WELL FORMED?** YES through the smooth quotient construction.

**2. TRUE?** Inapplicable.

**3. COMPARISON — M SAYS MORE.** S25 names internal directions. N25a selects tangent vectors and additionally includes the internal point and wave dependence in the meaning of “what.”

**4. UNCARRIED.** A mathematical reason that this particular interpretation exhausts the intended meaning.

## N25b — MATHEMATICS

**1. WELL FORMED?** YES.

**2. TRUE.**

The map in question is

\[
Y\longmapsto d\pi_g(gY).
\]

The first map is the differential of left multiplication by \(g\), hence a linear bijection. The second is a linear bijection because \(\pi\) is a local diffeomorphism.

Their composition is a linear bijection.

\[
\dim T_\xi(G/H)=3+8+1=12.
\]

This holds for every point and all nine representatives.

**3. COMPARISON — M SAYS MORE.** The tangent-space dimension and explicit parametrization exceed the words of S25.

**4. UNCARRIED.** The assignment of physical meanings to the tangent vectors.

**S25 DIFFERENCE — correct.** It could additionally record that the dependence of a wave on the internal point is introduced by N25a and N20.

---

## N26a — MATHEMATICS

**1. WELL FORMED?** YES. The order of the direct summands is permuted using the natural permutation isomorphism.

**2. TRUE.**

\[
\dim i\mathbb R=1,\qquad
\dim su(2)=3,\qquad
\dim su(3)=8.
\]

\[
1+3+8=12=\dim(G/H).
\]

Every count agrees.

**3. COMPARISON — AGREES** with the numerical split. **M SAYS LESS** about what the directions carry.

**4. UNCARRIED.** The correspondence between the names of the attributes and these particular subspaces.

## N26b — MATHEMATICS

**1. WELL FORMED?** YES. The v0.5 addition distinguishes applying the same algebra vector at different representatives from expressing a fixed tangent vector using different representatives.

**2. TRUE.**

Let

\[
L_g(Y)=\left.\frac{d}{dt}\right|_{t=0}\pi(g\exp(tY)).
\]

Then

\[
L_{gh}(Y)=L_g(\operatorname{Ad}(h)Y).
\]

Since conjugation preserves each direct summand, the three resulting tangent subspaces are representative-independent.

For the spin component,

\[
w\longmapsto\zeta^{2a}w.
\]

The complete calculation is

| \(a\) | \(b\) | Same algebra vector | Fixed tangent vector in new terms |
|---:|---:|---|---|
| 0 | 0 | \(1\) | \(1\) |
| 0 | 1 | \(1\) | \(1\) |
| 0 | 2 | \(1\) | \(1\) |
| 1 | 0 | \(\zeta^2\) | \(\zeta\) |
| 1 | 1 | \(\zeta^2\) | \(\zeta\) |
| 1 | 2 | \(\zeta^2\) | \(\zeta\) |
| 2 | 0 | \(\zeta\) | \(\zeta^2\) |
| 2 | 1 | \(\zeta\) | \(\zeta^2\) |
| 2 | 2 | \(\zeta\) | \(\zeta^2\) |

The three forward angles are

\[
0,\quad4\pi/3,\quad2\pi/3.
\]

Each occurs three times.

A vector with \(w\ne0\) has three distinct resulting forms because multiplication by either nonidentity cube root changes a nonzero complex number.

The fixed subspace has dimension

\[
1+8+1=10.
\]

For a fixed tangent vector expressed by \(Z\) at \(g\), solve

\[
L_{gh}(Y)=L_g(Z).
\]

Since \(L_g\) is injective,

\[
Y=\operatorname{Ad}(h)^{-1}Z.
\]

The inverse exponent \(-2a\) in the v0.5 addition is correct.

**3. COMPARISON — M SAYS MORE.** It establishes representative-independent subspaces, the fixed directions and both rotation conventions.

**4. UNCARRIED.** The physical meaning assigned to the three subspaces.

## N26c — NOT STATED ON FILE

**1. WELL FORMED?** YES. The missing mathematical relation is identifiable.

**2. INTERNAL ABSENCE.** Confirmed as a general definition. N17e and N18b give particular examples of dependence on group variables. Neither supplies a universal definition of “carried by.”

**3. COMPARISON — M SAYS LESS.** It identifies the unsupported part of S26.

**4. UNCARRIED.** The assertion that the three named attributes are carried by those directions in a mathematically specified sense.

**S26 DIFFERENCE — correct.** Both the fixed-subspace count and the inverse-turn clarification survive independent calculation. The mathematical split alone does not determine the names assigned to its summands.

---

## N27a — MODEL PREMISE

**1. WELL FORMED?** YES, conditional on the chart premise for the dimension count.

**2. TRUE?** Inapplicable to the assignment of attributes.

The arithmetic is exact.

\[
4+1+3+8=16.
\]

It establishes exhaustion of the displayed dimension count. The exclusion of further attribute assignments is explicitly identified as a premise.

**3. COMPARISON — AGREES** with the absence-of-coordinates clause.

**4. UNCARRIED.** How flavour is realized, how mixing occurs and what constitutes the response of the whole.

## N27b — DEFINITION

**1. WELL FORMED?** YES. The definition now specifies the complete function class, the allowed residues, the basis and the coefficient list.

**2. TRUE?** Inapplicable. Uniqueness is moved to N27b′.

**3. COMPARISON — M SAYS MORE** about a particular copy index and **M SAYS LESS** about flavour generally.

**4. UNCARRIED.** Identification of the copy index with flavour and any physical interpretation of the coefficient list.

## N27b′ — MATHEMATICS

**1. WELL FORMED?** YES. Nonnegative integer powers are interpreted as polynomial powers, including the constant zeroth power.

**2. TRUE.**

### Part (i)

Existence follows from N27b's stated sector. Uniqueness follows from the injectivity proved in N18b.

### Part (ii)

Under \(h_1^ah_2^b\), the proposed function gains the scalar

\[
\zeta^{-nb}\zeta^a\zeta^{-(a+b)}
=\zeta^{-(n+1)b}.
\]

For \(n\equiv2\pmod3\), this is \(1\).

On the specified rotation matrices, the function becomes

\[
\cos^3t=\frac{3\cos t+\cos3t}{4}.
\]

Every function of the specified sector restricts to a complex linear combination of \(\cos t,\sin t\).

Testing three values gives

| \(t\) | \(\cos^3t\) | \(A\cos t+B\sin t\) |
|---|---:|---:|
| \(0\) | \(1\) | \(A\) |
| \(\pi/2\) | \(0\) | \(B\) |
| \(\pi/3\) | \(1/8\) | \(1/2\), after \(A=1,B=0\) |

The contradiction is exact.

### Part (iii)

The scalar gained by the general monomial is

\[
\zeta^{a(k+j)+b(k-n)}.
\]

Both exponents are divisible by \(3\) under the stated congruences.

The smallest nonnegative residue choices are

| \(n\bmod3\) | \(k\) | \(j\) | \(k+j\) |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 2 | 3 |
| 2 | 2 | 1 | 3 |

At \(S=I_2,U=I_3\), the value is \(u^{-n}\), which never vanishes.

This covers every integer winding, including negative integers and zero.

**Stronger result.** For each fixed integer winding there are infinitely many linearly independent invariant functions. Multiply a nonzero example by successive powers of the invariant quantity \(|S_{11}|^2\). Restricting to the printed rotation matrices gives independent polynomial powers on an interval where the original example is nonzero.

**3. COMPARISON — M SAYS MORE.** It establishes uniqueness within the sector and proves that winding alone does not select that sector.

**4. UNCARRIED.** Identification of this particular sector with all flavour-bearing waves.

## N27c — MATHEMATICS

**1. WELL FORMED?** YES for the basis-change calculation. The external identification denoted by \(T\) is unspecified, and the document explicitly acknowledges this.

**2. FALSE.** The transformation formulas are correct. The v0.5 universal exclusion of \(M\) as the coefficient matrix is false.

For a basis change

\[
w'_k=\sum_jM_{jk}w_j,
\]

one obtains

\[
(w'_k)^\dagger=\sum_j\overline{M_{jk}}w_j^\dagger.
\]

Consequently,

\[
v=\overline Mv',
\qquad
v'=(\overline M)^{-1}v.
\]

For orthonormal bases,

\[
M^\dagger M=I_3,
\]

and

\[
\overline M\,M^T
=\overline{MM^\dagger}
=I_3.
\]

Hence

\[
\boxed{v'=M^Tv}.
\]

This formula is correct in full generality under the orthonormality assumption.

The additional assertion excluding \(M\) fails whenever

\[
M^T=M.
\]

**Counterexample class.** Every symmetric unitary matrix, including every diagonal unitary matrix.

**Smallest concrete instance in the stated setting.**

\[
M=I_3.
\]

Then

\[
M^T=M=I_3.
\]

A distinct-basis example is

\[
M=
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&1
\end{pmatrix}.
\]

Direct calculation gives

\[
M^\dagger M=I_3,\qquad M^T=M.
\]

The first two basis vectors are exchanged, so this example does involve a change of basis.

An example where the two matrices differ is

\[
M=
\begin{pmatrix}
0&1&0\\
0&0&1\\
1&0&0
\end{pmatrix}.
\]

Here

\[
M^T=
\begin{pmatrix}
0&0&1\\
1&0&0\\
0&1&0
\end{pmatrix}
\ne M.
\]

Thus the exact distinction depends on symmetry.

The commutation with the action on \(V\) is correct because the two actions apply to separate tensor factors.

The overlap calculation is also correct under its stated common-space hypothesis.

\[
M=U_u^\dagger U_d,
\]

\[
M^\dagger M
=U_d^\dagger U_uU_u^\dagger U_d
=I_3.
\]

Whether the cited external bases satisfy that hypothesis is unresolved.

**3. COMPARISON — M SAYS MORE** about changes of basis and **M SAYS LESS** about a change of the wave itself.

**4. UNCARRIED.** The physical mixing process, the numerical matrix, the selected bases, their external identification and the interpretation of unchanged representation labels as physical attributes.

## N27d — NOT FIXED

**1. WELL FORMED?** YES as an unresolved matrix choice. The permitted general basis transformations and orthonormal special case are distinguished.

**2. TRUE?** No particular numerical matrix is fixed by the supplied Geometry.

**3. COMPARISON — M SAYS LESS.** It records the absence of a selected mixing matrix.

**4. UNCARRIED.** The physical basis selection and all numerical entries of the proposed mixing matrix.

## N27e — NOT STATED ON FILE

**1. WELL FORMED?** YES, provided the number of copies means multiplicity for a specified class of waves. Without that specification there is no single defined counting problem.

**2. INTERNAL ABSENCE.** Confirmed for a universal count. N18b proves multiplicity \(3\) or \(0\) according to the sector. The separate twisted one-form count is quoted without its construction or proof.

**3. COMPARISON — M SAYS LESS.** S27 refers generally to independent copies. The available calculation concerns a restricted class.

**4. UNCARRIED.** A universal number of copies, and the quoted count of three twisted spin-\(\tfrac12\) patterns in the external construction.

## N27f — NOT STATED ON FILE

**1. WELL FORMED?** YES. The missing whole and its response are identifiable as unresolved objects.

**2. INTERNAL ABSENCE.** Confirmed. The supplied document never constructs a whole as an appropriate mathematical object or specifies its response.

**3. COMPARISON — M SAYS LESS.** It records the absence of the mathematics needed for S27's final clause.

**4. UNCARRIED.** The meaning of the whole, what changes, what it changes in response to and how binding enters the construction.

**S27 DIFFERENCE — partly correct.**

1. The absence of additional coordinates is accurately identified as a premise.
2. The copy index is correctly distinguished from a coordinate direction.
3. The distinction between a change of basis and a changed wave is correct.
4. The v0.5 assertion that the overlap and coefficient matrices are different is false for symmetric unitary overlaps.
5. The absence of a mathematical response description is correctly recorded.
6. Omitting two earlier attribute names supplies no mathematical derivation concerning those attributes.

---

# A. Hidden premises and dependencies

## A1. Definitions and mathematical conventions

| Items | Premise or dependency | Finding |
|---|---|---|
| N3b, N5b, N21b, N24a–b, N27a | Standard coordinate topology and smooth structure on \(E\) | Explicitly conditional in N3b. Later dimension and continuity statements depend on it. |
| N5b, N5c | Fixed-dimensional manifolds without boundary | Conventional setting. The unrestricted product claim needs this convention or a separate treatment of boundaries and corners. |
| N6a, N13a, N21c, N22 | Conventional named matrices and adjoint notation | Their complete entries are absent. The calculations use their conventional normalizations. |
| N9d | Commutativity of the generated subgroup | Derived from N9c. The ambient group does not have this property. |
| N9f | A sufficiently small chart neighbourhood and local constancy of the element relating lifts | The direct chart proof omits the coordinate-transition step. |
| N9h(c) | Smooth local selections for the quotient of \(SU(2)\) and the cube map on \(U(1)\) | Valid covering facts. |
| N11b | Commutativity of \(H\) | Necessary for representative-independent return as a particular element. Proved in N9c. |
| N11e | Nonnegative generation of \(H\) | Derived from order three. Generation as an abstract subgroup alone would require handling inverses. |
| N13a′ | Real inner product on the Hermitian traceless spaces | Verified by the trace calculation. |
| N13a′ | Choice of sign for the Laplacian | Explicitly supplied by the displayed expression. |
| N13b | Standard distance induced by smooth positive Riemannian metrics | Required for the attainment argument. The compactness and completeness theorem now supplies it. |
| N15a | Invariance under every left translation | Essential and explicitly stated. |
| N15b | Generator coefficients measured in the normalized colour basis | Explicitly stated in v0.3. Essential to the value of \(Y^TY\). |
| N16a | A nonempty codomain when asserting existence of a wave | Implicit in the existence of the map from the nonempty domain. |
| N17c | Meaning of function and the complex covector norm | The unrestricted statement about functions is false. The norm result uses the metric-induced norm. |
| N17e, N18b | Standard complex inner products and the full matrix span | The inner products are implicit in the dagger notation. The span is proved in N18b. |
| N18b, N27c | Action on functions by precomposition with inverse left translation | The displayed calculations use and establish this convention. |
| N21c | Directions understood as tangent vectors, including magnitude and orientation | Explicitly resolved in N25a. |
| N23a′, N23b | Reading independent rides as a product of tori | A declared interpretation in N23a. It does not follow uniquely from the prose. |
| N27b′ | Zeroth polynomial powers represent the constant function \(1\) | Required at matrix entries equal to zero when an exponent is zero. |
| N27c | Common coordinate space for the two external orthonormal bases | Explicitly conditional. The external identification is unavailable. |

## A2. Mathematical theorems used

The following are mathematical dependencies rather than additional physical premises.

- Equality of the cardinalities of nonempty finite-dimensional real coordinate spaces.
- Invariance of dimension and invariance of domain.
- The closed-subgroup theorem for matrix groups.
- The determinant identity for matrix exponentials.
- The spectral theorem and simultaneous diagonalization of commuting normal matrices.
- The smooth quotient theorem for finite free actions.
- Existence and uniqueness of path lifting.
- Compactness and completeness results for Riemannian distances.
- Hopf–Rinow.
- The fundamental groups of tori and simple connectedness of \(SU(n)\).

Their applications are mathematically appropriate, subject to the N9f direct-proof finding. The bibliographic references themselves were unavailable.

## A3. External dependencies without supplied derivations

The following claims cannot be independently checked from the message.

- The historical decisions and exact wording of earlier documents.
- The site's choice of particular waves, lengths and numerical inputs.
- The numerical spectral-fit assertions in N15c.
- The rounded estimates in N15d.
- The external flat complex-line construction.
- The external construction producing three twisted one-form patterns.
- The common-space identification for the two mass bases.
- The finite-path construction and its purported relationship to the continuous paths.
- The asserted absence of information from files outside the supplied document.

No additional physical premise was used in my recomputations.

---

# B. Generality and approximations

## B1. Generality

| Item | Exact scope |
|---|---|
| N3b | The dimension \(16\) depends on its chart premise. The transported alternatives give \(d+12\) for every integer \(d\geq1\). |
| N4b | Bijectivity holds for every nonzero real scaling. Orientation depends on scaling and coordinate order. |
| N5b | The formula applies to products of manifolds under the stated manifold conventions. |
| N5c | The compactness obstruction applies to every nonempty compact positive-dimensional manifold without boundary mapped injectively and continuously into real coordinate space of its own dimension. |
| N6a | The dimension calculation is general in \(n\). The explicit sphere construction is specific to \(SU(2)\). |
| N9d | The result \(9\) is produced by the two independent order-three generators. |
| N9h | Failure of factorwise quotient matching concerns the specified group action. The underlying smooth product decomposition is proved separately. |
| N11b | Representative-independent return uses the commutative subgroup. |
| N11c–e | All integer exponents, all nine returns and every nonnegative repetition count are covered. |
| N12 | Every finite number of legs, including zero, is covered. |
| N13a′ | Both signs of the normalized electric generator are covered. The two harmonic values coincide at zero winding. |
| N13b | The distance and attainment statements use positive smooth metrics and compact connected spaces. |
| N15a | The \(56\)-parameter count is restricted to metrics preserved by all left translations. |
| N15b | The inverse identity is general for positive \(\alpha\). The numerical example uses its specified \(Y\). |
| N16b | The correspondence holds for arbitrary sets and equivalence relations. |
| N17c | Character separation is general. Descent of the covector norm requires the specified metric invariance. |
| N17e | The fixed-vector obstruction holds for every integer winding within the two-dimensional representation. |
| N18b | The multiplicity \(3\) belongs to the specified six-dimensional representation with \(n\equiv2\pmod3\). |
| N21c | Twelve periodic basis directions coexist with infinitely many periodic vectors, nonreturning vectors and at most four independent commuting vectors. |
| N23a′ | The count \(11\) follows from the torus interpretation. It does not establish that the article uniquely mandates this topology. |
| N24b | The product-cover result works for arbitrary event spaces. |
| N24 DIFFERENCE | The finite-set result holds for every finite subset of a Hausdorff space. |
| N26b | Representative-independent subspaces have dimensions \(1,3,8\). Individually fixed algebra vectors span dimension \(10\). |
| N27b′ | Every integer winding admits invariant functions. Winding does not determine the sector. |
| N27c | The inverse-conjugate formula holds for every invertible complex basis matrix. The transpose formula requires orthonormal bases. Equality with the original matrix occurs precisely for symmetric overlaps. |

The specified small groups, dimension counts and examples are legitimate wherever the calculation itself produces them or the document explicitly defines that setting.

## B2. Approximation audit

**N15b contains an exact inequality.** Both endpoints and both strict comparisons were established by integer arithmetic.

**N15d contains rounded external estimates.** The printed \(17.1\) and \(1.16\) are expressly approximate. No exact calculation, uncertainty or unrounded anchor is supplied. They are not used in the checked mathematical derivations.

The \(10\ \mathrm{meV}\) quantity is identified as hypothetical.

The remarks concerning previous double-precision calculations are historical assertions. Their errors cannot be reproduced without those calculations.

All other recomputed numerical identities above are exact. No intermediate rounding was used.

---

# C. Consistency

## C1. Direct mathematical conflicts

| Location | Finding |
|---|---|
| N6a, v0.5 addition | The inverse first-column projection admits a complex-linear extension. The qualification applied to both maps is false. |
| N9f, direct chart proof | Local lifts and coordinate charts are conflated. The smooth covering conclusion survives through the cited theorem and the explicit transition calculation. |
| N17c and S17 DIFFERENCE (4) | N17c's unrestricted exclusion of functions conflicts with the later correct description of a one-form as a map into the appropriate bundle. |
| N27c(iii) and S27 DIFFERENCE (3) | The transpose formula permits \(M^T=M\). The additional universal assertion that the matrices differ is false. |
| S23 DIFFERENCE and N9h(b) | Exclusion of every equivariant map would be stronger than N9h(b) and is false. Injectivity is essential. |

## C2. Labels and scope

| Location | Finding |
|---|---|
| N1b | The forward qualification about \(s=ct\) correctly separates the definition from bijectivity. |
| N2a | The historical supersession remark is outside the definition, as marked. |
| N3b | The chart premise is supplied explicitly as a hypothesis. Its absence from the earlier material remains a separate claim. |
| N6a | Its MATHEMATICS label is inconsistent with the false supplementary assertion concerning complex linearity. |
| N9a and N9a′ | The split successfully separates the identification from its equivalence proof. |
| N13a and N13a′ | The split successfully separates the metric definition from the basis and harmonic calculations. |
| N16a | Establishing existence for arbitrary codomains would exceed the definition. The wording can consistently be read as specifying an existing map. |
| N16c and N16c′ | The split successfully separates the naming convention from the cardinality of the labels. |
| N17a | Its final observation for the trivial character is a derived consequence under a DEFINITION heading. |
| N17c | Its MATHEMATICS label is inconsistent with the unrestricted statement concerning functions. |
| N23a and N23a′ | The split successfully separates the chosen interpretation from its mathematical consequences. |
| N24a and N24a′ | The split successfully separates the admissible paths from the continuity equivalence. |
| N24c | A definition by reference is incomplete as a self-contained mathematical construction because the referenced items are absent. |
| N27b and N27b′ | The split successfully separates the sector definition from uniqueness and the winding counterexample. |
| N27c | Its MATHEMATICS label is inconsistent with the universal exclusion of symmetric overlaps. |

## C3. Apparent conflicts that the mathematics resolves

The following pairs are consistent.

- **N2a and N2b.** They describe different versions of the internal-space premise. Supersession is expressly recorded.
- **N3b and N1c.** A conditional mathematical construction can coexist with the absence of an unconditional source choice.
- **N5b and N5c.** Dimension \(12\) does not require one global continuous chart.
- **N9h(a), N9h(b) and N9h(c).** The specified quotient action and underlying smooth product structure are different mathematical questions.
- **N11d and N21c.** Single-factor closed paths can have identity return. Nonidentity returns require at least two factors.
- **N13a and N13a′.** The competing electric normalizations give explicitly different metric values. Both calculations are internally consistent.
- **N13b and N15b.** The first establishes a particular orthogonal metric. The second exhibits a different invariant metric.
- **N16b and N17c.** Ordinary scalar descent and nontrivial twisted transformation intersect precisely in the zero map.
- **N17e and N18b.** The two representations act on spaces of different dimensions and have different fixed-vector calculations.
- **N18b and N27b′.** Absence of copies in one representation sector does not imply absence of invariant functions with that winding.
- **N21c(i) and N21c(ii).** A basis of periodic directions does not imply periodicity of every linear combination.
- **N21c(ii) and the v0.4 closed-curve construction.** A nonreturning exponential curve and a closed curve having its initial velocity can coexist.
- **N26b's two rotation signs.** The comparison of a fixed algebra vector and the re-expression of a fixed tangent vector use inverse transformations.
- **N27a and N18b.** A multiplicity index introduces no additional point coordinate.
- **N27c's basis-change calculation and its unchanged-wave assertion.** The simultaneous transformation of basis and coefficients preserves the wave.

## Final assessment of the v0.5 repairs

| Change | Finding |
|---|---|
| N6a complex-linearity qualification | Introduces a false supplementary assertion for the inverse |
| N9h(b) automatic surjectivity | Correct |
| N11e zero repetitions | Correct |
| N13a basis reference | Correct |
| N13a′ both normalization signs | Correct |
| N13b(iv) attainment | Correct |
| N16a relocation of twisted-map assertion | Correct |
| N17c separation of distinct characters | Correct |
| S17 explanation of bundle-valued maps | Correct, exposes the conflicting unrestricted assertion in N17c |
| S21 retracing qualification | Correct |
| S23 torus interpretation qualification | Correct |
| N24a removal of consequences from definition | Correct |
| S24 finite-set argument | Correct |
| N26b inverse rotation | Correct |
| N27c transpose identity | Correct |
| N27c exclusion of equality with \(M\) | False for symmetric unitary matrices |

**Totals — 75 items checked, 42 labelled MATHEMATICS, 38 TRUE, 3 FALSE, 1 TRUE BUT THE PROOF HAS A GAP, 33 other labels.**

**Source-term marks written — 0.**