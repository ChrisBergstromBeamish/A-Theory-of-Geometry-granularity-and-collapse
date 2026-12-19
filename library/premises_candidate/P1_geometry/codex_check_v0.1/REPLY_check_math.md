# Mathematical audit of *The Geometry*, version 0.1

I checked all 57 numbered N-items, including the 31 labelled MATHEMATICS. I used only the supplied message. I did not access any files or run any commands.

The most consequential finding is **N9h**. Its proof establishes that the original identification does not split factor by factor. Its concluding statement goes further and is false. There is an explicit diffeomorphism from \(G/H\) to a product of three factor quotients. I give the construction and its inverse below.

Two other findings affect the interpretation of the document throughout.

- The dimension calculation for the event space needs a manifold structure that N1c explicitly leaves unspecified.
- A return determines which factors a path **must** move in. It does not determine every factor in which that particular path moves.

## Audit conventions

- **TRUE**, **FALSE** and **TRUE BUT THE PROOF HAS A GAP** apply only to items labelled MATHEMATICS.
- A false intermediate assertion in a proof receives the proof-gap verdict when the stated theorem remains true and the faulty step can be independently resolved.
- A false concluding assertion belonging to a MATHEMATICS item receives FALSE, even when the preceding theorem is true.
- For an assertion involving an unspecified structure, I distinguish the result under the conventional mathematical structure from what follows for every structure allowed by the document.
- For NOT STATED ON FILE, I check well-formedness and whether another supplied item states the missing thing, as requested.
- **External source unavailable** means the quoted words are available here, but their transcription, surrounding context and additional premises cannot be independently checked. This applies to the register, ledger, messages, object file, site pages and the two other mathematical documents. Mathematical theorems cited by name can still be checked or applied independently.
- The proof-gate and proof-chain documents mentioned in the instructions are also unavailable under the supplied-message-only limit.

All calculations below are exact. No intermediate numerical rounding is used.

---

# 0. Audit of the setting and symbols

Before checking the numbered items, the setting itself requires six findings.

1. **The event set.** The Cartesian product
   \[
   E=\mathbb R\times\mathbb R^3
   \]
   is well-defined as a set. Its conventional Euclidean topology and smooth structure are available mathematical choices. N1c and section 11 explicitly leave them unstated as premises. Consequently, their use later requires identification.

2. **Coordinate order.** The two orders \((t,\mathbf x)\) and \((x,y,z,s)\) require a permutation of coordinates and the conversion \(s=ct\). They are not literally the same ordered tuple.

3. **The internal group.** The given definitions of \(G,H\) and the cosets \(gH\) are mathematically coherent. Normality of \(H\) is unnecessary for forming the quotient space or defining the left action. In fact, \(H\) is not normal in \(G\).

4. **The cube root of unity.** Independently,
   \[
   \zeta=\cos(2\pi/3)+i\sin(2\pi/3)
   =-\frac12+\frac{\sqrt3}{2}i,
   \]
   \[
   \zeta^2=-\frac12-\frac{\sqrt3}{2}i,\qquad
   \zeta^{-1}=\zeta^2,\qquad
   \zeta^3=1,\qquad 1+\zeta+\zeta^2=0.
   \]
   All printed values agree. For every \(k\in\mathbb Z\),
   \[
   \zeta^k=1\iff 3\mid k.
   \]
   The text sometimes uses “whole numbers” where negative integers are also required. The identity holds for all integers.

5. **Paths.** Section 0 expressly defines a path on \([0,1]\). N21c subsequently uses different parameter intervals without changing the definition or reparametrizing its paths. This affects the truth of N21c(i).

6. **Notation.** The symbol \(c\) denotes both the speed and, locally, a closed path. The symbol \(\pi\) denotes both the quotient projection and the usual mathematical constant. The intended meanings are distinguishable in the supplied formulas. Neither collision changes the calculations.

## Premise and dependency audit

| Premise or construction | Status in this check | Reference | Results depending on it |
|---|---|---|---|
| Events constitute the specified real Cartesian product | MODEL PREMISE | N1a | Event-coordinate and dimension statements |
| Conventional Euclidean manifold structure on \(E\) | UNTRACED as a model premise | N1c, §11.1 | N3b, application in N5b, N24a |
| Internal group and generators | DEFINITION | §0, N9a | All quotient calculations |
| Internal space over events is a product | MODEL PREMISE | N2b, N3a, N7 | Geometry and wave domain |
| Group dimensions and quotient properties | DERIVED mathematics | N6a, N9b–N9g | Internal dimension, lifts, metrics |
| Choice of invariant metric | NOT FIXED | N15c | Particular lengths and metric-dependent calculations |
| Positivity of \(\alpha\) in Article 4.1 | UNTRACED in supplied numerical assumptions | N15b | Positive definiteness of its claimed metric |
| Particular scalar, twisted scalar or one-form wave | NOT FIXED | N17d | Interpretation of N16–N18 |
| Identification of the coefficient multiplicity with flavour | UNTRACED as a mathematical identification | N18b, S19 | Statements interpreting the copies |

No physical law is needed to establish the group-theoretic results below. The wave equations, response laws and mass relation quoted in the document are outside the proofs checked here.

---

# 1. A1 and A2

## N1a — MODEL PREMISE

1. **WELL FORMED?** YES as a statement about a set and four real coordinates.
2. **TRUE?** Not applicable. This is a model premise. Its source attribution cannot be independently verified.
3. **AGREES.** It supplies the stated count of three place coordinates and one time coordinate. The DIFFERENCE line correctly separates that count from additional geometric structure.
4. **UNCARRIED.** Any interpretation of \(M^{3,1}\) as already specifying a metric, signature, topology or smooth structure.

**Recalculation:** document \(1+3=4\). Independent result \(1+3=4\).

## N1b — DEFINITION

1. **WELL FORMED?** Partly. The projections \(t,x,y,z\) exist on the stated product. The alternative \(s=ct\) refers forward to N4a and N4c. Its use as a coordinate requires \(c\ne0\).
2. **TRUE?** Not applicable.
3. **AGREES.** The coordinate naming agrees with S1. The alternative length coordinate adds information from S4.
4. **UNCARRIED.** None concerning the coordinate count. The physical identification of the time coordinate with a chosen clock is absent.

The printed DIFFERENCE line is correct regarding the coordinate count.

## N1c — NOT STATED ON FILE

1. **WELL FORMED?** YES. The four missing structures are distinguishable mathematical objects.
2. **OTHER ITEM STATES IT?** No numbered item explicitly assigns \(E\) a topology, smooth structure or orientation, or supplies a general metric beyond the specified special setting.
   
   N5b nevertheless uses a manifold structure on \(E\), and N24a uses a topology. Those are undeclared uses of the missing structures.

The static metric quoted in section 11 is restricted to the stated class. It does not settle the general question.

## N2a — DEFINITION

1. **WELL FORMED?** Partly. The seven attribute names and the convention for \(+\) are stated. The individual spaces \(K_Q,\ldots,K_E\) are not mathematically specified as sets or other structures. The expression consequently records a list of named spaces.
2. **TRUE?** Not applicable. The claimed supersession is a documentary assertion dependent on the unavailable messages and register.
3. **M SAYS LESS.** It records one space name per attribute. It supplies no mathematical encoding of an attribute in that space.
4. **UNCARRIED.** “Each attribute is encoded.”

**Recalculation:** the list \(Q,S,C,F,I,G,E\) contains exactly seven entries.

The printed DIFFERENCE correctly identifies the change in the number and arrangement of spaces. It misses that assigning a name to a space does not establish an encoding.

## N2b — MODEL PREMISE

1. **WELL FORMED?** YES as a set-theoretic product.
2. **TRUE?** Not applicable. The identification of this product with the selected option is a premise interpretation.
3. **M SAYS SOMETHING ELSE.** S2 specifies seven individual internal spaces. N2b specifies a common quotient space over every event.
4. **UNCARRIED.** The seven individual encodings, including the operations by which the attributes would be recovered from the internal geometry.

**Audit of the five printed DIFFERENCE statements**

1. Correct concerning the replacement of seven named spaces with a single specified 12-dimensional quotient.
2. Correct concerning the original identification and the necessary motion of lifts. The conclusion ruling out a product of three separate factor quotients is too strong. See N9h.
3. Correct concerning the absence of four additional coordinates. The identification with a three-dimensional coefficient space is restricted to the representation and congruence class in N18b.
4. Correct concerning the product group and the existence of metrics on all twelve directions. The premise N2b itself chooses no particular metric.
5. Correct that “encoded” lacks a mathematical definition here. The charge, spin and colour interpretation depends on additional wave and representation mathematics. N2b alone does not establish it.

The formulas \(n=3q_{\rm el}/e\) and \(n=3Q/e\) coincide if the two charge symbols denote the same quantity. No charge values are supplied for a numerical calculation.

---

# 2. The decision of 18 December

## N3a — MODEL PREMISE

1. **WELL FORMED?** YES as a product of sets.
2. **TRUE?** Not applicable.
3. **M SAYS MORE.** The selected option gives dimension counts and attribute roles. N3a specifies a particular quotient and a global Cartesian product.
4. **UNCARRIED.** The meaning of “carried” for the four attributes without coordinates, and the proposed future correction of A2.

The printed DIFFERENCE properly distinguishes the supplied option from the author's one-character selection. It misses that a dimension count and the names of three factors do not uniquely determine \(H\), the quotient, or a global product bundle.

## N3b — MATHEMATICS

1. **WELL FORMED?** The dimension of \(E\) requires a specified dimension-bearing structure. N1a supplies a set, and N1c expressly leaves its manifold structure unstated.
2. **FALSE as an unconditional consequence of the stated premises.**

   With conventional Euclidean structure, the arithmetic is correct:
   \[
   \dim E+\dim(G/H)=4+12=16.
   \]

   **Counterexample class.** For each positive integer \(d\), the underlying set \(\mathbb R^4\) admits a bijection with \(\mathbb R^d\). Transport the topology and smooth structure of \(\mathbb R^d\) along such a bijection. The four real-valued coordinate projections still exist as set functions, as required by N1a. The resulting manifold has dimension \(d\).

   Its product with \(G/H\) has dimension
   \[
   d+12.
   \]

   **Smallest positive-dimensional instance.** Transport the ordinary real-line manifold structure to the underlying event set. The resulting product has dimension
   \[
   1+12=13,
   \]
   whereas the document prints \(16\).

   This counterexample uses precisely the freedom left by specifying only the event set. Under the ordinary Euclidean product structure, the printed value \(16\) is exact.

3. **AGREES** with the selected numerical count, subject to the missing event-space structure.
4. **UNCARRIED.** The physical attribution of each direction and the four noncoordinate roles.

The printed DIFFERENCE does not identify the missing manifold premise.

---

# 3. Events and number of arguments

## N4a — DEFINITION

1. **WELL FORMED?** Partly. The conversion is defined algebraically. The speed and its units are identified later in N4c.
2. **TRUE?** Not applicable.
3. **AGREES.** The fourth coordinate is the stated product \(ct\).
4. **UNCARRIED.** The choice of clock, the length units of the other three coordinates and the assertion that the resulting unit is specifically the metre.

The DIFFERENCE line correctly identifies the unspecified clock.

## N4b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   Write \(F_c(x,y,z,t)=(x,y,z,ct)\). Then
   \[
   F_c^{-1}F_c(x,y,z,t)
   =(x,y,z,ct/c)=(x,y,z,t),
   \]
   \[
   F_cF_c^{-1}(x,y,z,s)
   =(x,y,z,c(s/c))=(x,y,z,s).
   \]

   The stronger mathematical result holds for every nonzero real \(c\) and every finite number \(d\) of unaffected coordinates:
   \[
   \mathbb R^d\times\mathbb R\longrightarrow
   \mathbb R^d\times\mathbb R,\qquad
   (\mathbf x,t)\longmapsto(\mathbf x,ct).
   \]

   At \(c=0\), all values of the last coordinate collapse to zero, so the map is not injective. The printed hypothesis excludes this case.

3. **M SAYS MORE.** It proves bijectivity for every positive scale factor.
4. **UNCARRIED.** The physical choice of scale factor, clock and distance units.

The printed DIFFERENCE is correct concerning the clock. It misses the general scale-factor result.

## N4c — DEFINITION

1. **WELL FORMED?** The symbol identification \(c=C\) is well formed. A6, which identifies \(C\) more fully, is unavailable.
2. **TRUE?** Not applicable.
3. **AGREES.** The speed is named. The identification with A6 relies on the quoted external source.
4. **UNCARRIED.** The value, units, constancy and measurement of that speed.

No additional numerical calculation is possible from the supplied material.

## N5a — MATHEMATICS

1. **WELL FORMED?** YES with the Lie-group and quotient structures established in N6a and N9f.
2. **TRUE.**

   Independent dimension calculation:
   \[
   \dim U(1)=1,\qquad
   \dim SU(2)=2^2-1=3,\qquad
   \dim SU(3)=3^2-1=8.
   \]
   Consequently,
   \[
   1+3+8=12.
   \]
   The finite free quotient preserves local dimension.

   | Quantity | Document | Independent |
   |---|---:|---:|
   | Charge | 1 | 1 |
   | Spin | 3 | 3 |
   | Colour | 8 | 8 |
   | Internal total | 12 | 12 |

3. **AGREES** with the direction count.
4. **UNCARRIED.** The wave's argument count and the physical meaning of the three groups.

The references are forward references. The proof is valid once those results are established.

## N5b — MATHEMATICS

1. **WELL FORMED?** The general manifold statement is well formed for ordinary finite-dimensional manifolds of specified dimensions. The application to \(E\) has the missing structure identified in N3b.
2. **FALSE as a complete item under the supplied event-set premise.**

   The mathematical product-dimension theorem is true. Given charts into open subsets of \(\mathbb R^a\) and \(\mathbb R^b\), their product gives a chart into an open subset of \(\mathbb R^{a+b}\). These charts form an atlas.

   There is a separate overstatement in the proof's assertion that the charts of a product are products of charts. Product charts suffice to construct its smooth structure. Arbitrary compatible charts can mix the coordinates.

   **Smallest instance of the chart overstatement.** On \(\mathbb R\times\mathbb R\),
   \[
   (x,y)\longmapsto(x+y,y)
   \]
   is a smooth chart with smooth inverse \((u,v)\mapsto(u-v,v)\). Its first component depends on both original factors.

   **Counterexample class for the event-space application.** The transported manifold structures described under N3b give dimension \(d+12\) for the full product.

   **Smallest positive-dimensional instance.** \(d=1\) gives \(13\) in place of \(16\).

   The printed calculations under the conventional coordinate product are exact:

   | Setting | Document | Independent |
   |---|---:|---:|
   | Full product | \(4+12=16\) | \(4+12=16\) |
   | Explicit fixed-place product | \(1+12=13\) | \(1+12=13\) |

   In general, for \(p\) spatial coordinates and \(q\) internal dimensions, the two counts are \(p+1+q\) and \(1+q\), respectively.

3. **AGREES** with S5 under the ordinary product-manifold interpretation.
4. **UNCARRIED.** The existence or particular form of a wave using these arguments.

The printed DIFFERENCE correctly distinguishes the two meanings of 13D. It misses the manifold premise and the distinction between an atlas of product charts and the collection of all compatible charts.

## N5c — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   The proof uses compactness, nonemptiness, closedness of compact subsets of Euclidean space, and connectedness of \(\mathbb R^{12}\). Every step is valid.

   The argument holds for every nonempty compact space and every positive Euclidean dimension \(d\) when the proposed image is open in \(\mathbb R^d\).

   There is a stronger result for the manifold in this item. Invariance of domain rules out even a continuous injective map of the compact boundaryless 12-manifold \(G/H\) into \(\mathbb R^{12}\).

   The representative count is independently established in N9e:
   \[
   3^2=9.
   \]

3. **M SAYS MORE.** It establishes the absence of a single global coordinate chart of the indicated type.
4. **UNCARRIED.** The existence of a particular 16-argument wave.

The printed DIFFERENCE is correct for manifold coordinates. It should not be read as ruling out arbitrary set-theoretic labellings by twelve real numbers, or redundant and constrained coordinate systems.

## N6a — MATHEMATICS

1. **WELL FORMED?** YES. The real Lie-algebra dimension and the normalization of its defining conditions are specified.
2. **TRUE.**

   For \(X^\dagger=-X\), the diagonal contributes \(n\) real parameters and the strictly upper triangle contributes
   \[
   2\frac{n(n-1)}2=n(n-1).
   \]
   The trace condition removes one real dimension. Thus
   \[
   n+n(n-1)-1=n^2-1.
   \]

   The trace functional has rank one on the skew-Hermitian matrices, as demonstrated by \(i\,\operatorname{diag}(1,0,\ldots,0)\). This confirms the independence of the trace condition.

   | Calculation | Document | Independent |
   |---|---:|---:|
   | \(SU(1)\), included by \(n\ge1\) | \(1^2-1\) | 0 |
   | \(SU(2)\) | 3 | \(2+2-1=3\) |
   | \(SU(3)\) | 8 | \(3+6-1=8\) |
   | \(SU(3)\) diagonal | 2 | \(3-1=2\) |
   | \(SU(3)\) off-diagonal | 6 | \(2\binom32=6\) |
   | \(U(1)\) | 1 | 1 |

   The exponential and determinant arguments in both directions are valid.

   For the second check,
   \[
   A=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix}
   \]
   satisfies
   \[
   A^\dagger A=(|a|^2+|b|^2)I_2,\qquad
   \det A=|a|^2+|b|^2.
   \]
   On the unit sphere these are \(I_2\) and \(1\). The inverse is projection onto the first column. Both maps are smooth, so the calculation actually gives a diffeomorphism with \(S^3\).

3. **M SAYS LESS.** It proves the real direction counts. It does not establish the complex amplitude column.
4. **UNCARRIED.** “1 per winding”, “2 per fixed right index”, “3 in a triplet”, and their specific application to selected quark harmonics.

The printed DIFFERENCE correctly identifies the omission. The amplitude counts require representation choices. A fixed column of a two-dimensional defining representation has two entries, a triplet has three, and a one-dimensional character has one complex scalar coefficient. Those conditional counts agree with the table. The supplied information does not independently establish the selection of those representations.

---

# 4. Internal space \(G/H\)

## N7 — MODEL PREMISE

1. **WELL FORMED?** YES as a product of sets.
2. **TRUE?** Not applicable.
3. **M SAYS LESS.** S7 specifies a matter profile. N7 supplies its proposed domain and adds the global product identification.
4. **UNCARRIED.** “Puts a matter profile” and the mathematical nature of that profile.

The printed DIFFERENCE correctly distinguishes the two uses of \(X\) and the absence of a specified common metric. It misses the absence of the matter profile itself. Having isomorphic fibres over every event also does not by itself prove a global product.

### S8 — Cross-reference check

S8 has no separately numbered N8 item. N9c–N9f and N11c establish its substantive mathematical claims.

The calculation is
\[
3+8+1=12.
\]
The dimension is preserved by the finite free action. The printed DIFFERENCE is correct.

## N9a — DEFINITION

1. **WELL FORMED?** YES.
2. **TRUE?** Not applicable to the definitions. The equivalence-class assertion follows directly from the subgroup conditions. Reflexivity uses \(e\), symmetry uses \(h^{-1}\), and transitivity uses multiplication in \(H\).
3. **AGREES** with the identification in S9.
4. **UNCARRIED.** The physical interpretation of spin, colour and electric labels.

The printed DIFFERENCE is correct for the definition itself.

## N9b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   Independently,
   \[
   |\zeta|^2=\frac14+\frac34=1,
   \]
   \[
   \det\operatorname{diag}(\zeta,\zeta^{-1})
   =\zeta\zeta^{-1}=1,
   \]
   \[
   \det(\zeta I_3)=\zeta^3=e^{2\pi i}=1.
   \]

   All factors belong to the specified groups.

3. **AGREES** with the generator formulas in S9.
4. **UNCARRIED.** None for generator membership.

## N9c — MATHEMATICS

1. **WELL FORMED?** YES. The formula also extends to negative integer powers.
2. **TRUE.**

   Let \(D=\operatorname{diag}(\zeta,\zeta^{-1})\). Direct multiplication gives
   \[
   h_1h_2=h_2h_1=(D,\zeta^2I_3,\zeta).
   \]
   Moreover,
   \[
   h_1^3=(I_2,I_3,1),\qquad
   h_2^3=(I_2,I_3,1).
   \]
   Neither generator is the identity. Since 3 is prime, each has order exactly 3.

   For all \(a,b\in\mathbb Z\),
   \[
   h_1^ah_2^b=(D^a,\zeta^{a+b}I_3,\zeta^b).
   \]
   This agrees exactly with the document.

3. **AGREES.** The formula explicitly identifies the powers recorded in each factor.
4. **UNCARRIED.** None for these group calculations.

## N9d — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   The proof uses commutation of the two generators. The ambient group \(G\) need not be commutative.

   Here is the complete independent calculation. The three displayed exponents specify \(D^{r_S},\zeta^{r_C}I_3,\zeta^{r_U}\).

   | \(a\) | \(b\) | \(r_S\) | \(r_C\) | \(r_U\) | Element |
   |---:|---:|---:|---:|---:|---|
   | 0 | 0 | 0 | 0 | 0 | \(e\) |
   | 1 | 0 | 1 | 1 | 0 | \(h_1\) |
   | 2 | 0 | 2 | 2 | 0 | \(h_1^2\) |
   | 0 | 1 | 0 | 1 | 1 | \(h_2\) |
   | 0 | 2 | 0 | 2 | 2 | \(h_2^2\) |
   | 1 | 1 | 1 | 2 | 1 | \(h_1h_2\) |
   | 1 | 2 | 1 | 0 | 2 | \(h_1h_2^2\) |
   | 2 | 1 | 2 | 0 | 1 | \(h_1^2h_2\) |
   | 2 | 2 | 2 | 1 | 2 | \(h_1^2h_2^2\) |

   All nine triples are distinct. Multiplication adds the first and last exponents modulo 3 and therefore adds the middle exponent modulo 3.

   \[
   |H|=3\cdot3=9,\qquad H\cong(\mathbb Z/3)^2.
   \]

   Every nonidentity element has order 3.

3. **AGREES** with the nine distinct possibilities in S9.
4. **UNCARRIED.** None for the group structure.

The printed DIFFERENCE correctly states that colour alone records only \(a+b\bmod3\).

## N9e — MATHEMATICS

1. **WELL FORMED?** YES with “without fixed points” interpreted as freeness of the action.
2. **TRUE.**

   For any group \(G\) and subgroup \(H\),
   \[
   gh=gh'\implies h=h'.
   \]
   The map \(h\mapsto gh\) is a bijection from \(H\) to \(gH\). Hence every coset here contains exactly nine elements.

   The identity translation fixes every element, as usual. The displayed proof correctly specifies that no nonidentity translation fixes a point.

3. **AGREES** with the representative count.
4. **UNCARRIED.** Their realization as endpoints of lifted paths is established later using path-connectedness and lifting.

## N9f — MATHEMATICS

1. **WELL FORMED?** YES. The quotient topology is expressly specified.
2. **TRUE.**

   The local disjointness argument is correct. Continuity of \((a,b)\mapsto a^{-1}b\) and the finite set \(H\setminus\{e\}\) give a neighbourhood \(U\) with
   \[
   U^{-1}U\cap H=\{e\}.
   \]
   It may be shrunk into a chart neighbourhood.

   If
   \[
   guh=gu'h',
   \]
   then
   \[
   u'^{-1}u=h'h^{-1}.
   \]
   Both sides belong to the intersection above, so \(u=u'\) and \(h=h'\).

   For every open \(V\subseteq G\),
   \[
   \pi^{-1}(\pi(V))=\bigcup_{h\in H}Vh,
   \]
   which is open. The local inverse charts and their transition maps therefore have the asserted properties.

   The standard finite free quotient theorem cited in the proof supplies the remaining manifold conditions. Its hypotheses hold.

   | Quantity | Document | Independent |
   |---|---:|---:|
   | Sheets | 9 | 9 |
   | \(\dim G\) | \(3+8+1=12\) | 12 |
   | \(\dim G/H\) | 12 | 12 |

   This dimension argument uses only the valid general product-dimension result in N5b. It does not require the disputed application to \(E\).

3. **AGREES** with S9 and S10.
4. **UNCARRIED.** None for the covering and smoothness claims.

## N9g — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   The closedness and boundedness assertions are valid in finite-dimensional matrix spaces. The argument proves compactness.

   For the path calculation, put
   \[
   \sum_{j=1}^n\theta_j=2\pi k,\qquad k\in\mathbb Z.
   \]
   Replacing \(\theta_1\) by \(\theta_1-2\pi k\) leaves its exponential unchanged and makes the sum zero. The resulting path has determinant
   \[
   \prod_{j=1}^ne^{it\theta_j}
   =e^{it\sum_j\theta_j}=1.
   \]
   It lies in \(SU(n)\) for every \(0\le t\le1\).

   The proof establishes the stronger conclusion of path-connectedness.

3. **M SAYS MORE.** S10 says connected. The proof establishes path-connectedness.
4. **UNCARRIED.** None for these topological properties.

The S10 statement “No difference” misses this stronger result.

## N9h — MATHEMATICS

1. **WELL FORMED?** The subgroup assertion is well formed. The concluding assertion does not specify whether equality means the original factorwise quotient, an equivariant identification, a homeomorphism or a diffeomorphism. These give different answers.
2. **FALSE as a complete item.**

   **The subgroup theorem is true.** The printed proof correctly establishes
   \[
   H\ne H_S\times H_C\times H_U
   \]
   for every choice of subgroups of the three original factors.

   A second independent check follows by counting projections:
   \[
   |\operatorname{pr}_S H|=3,\quad
   |\operatorname{pr}_C H|=3,\quad
   |\operatorname{pr}_U H|=3.
   \]
   Their product has \(27\) elements. The subgroup \(H\) has \(9\).

   The concluding assertion about the quotient as a space does not follow. In this very example there is a diffeomorphism
   \[
   \boxed{
   G/H\cong
   \bigl(SU(2)/\langle D\rangle\bigr)
   \times SU(3)
   \times\bigl(U(1)/\langle\zeta\rangle\bigr)
   }
   \]
   where \(D=\operatorname{diag}(\zeta,\zeta^{-1})\).

   **Explicit independent calculation**

   Define the following smooth matrices:
   \[
   F(S)=
   \begin{pmatrix}S&0\\0&1\end{pmatrix}
   \begin{pmatrix}1&0\\0&S^{-1}\end{pmatrix}
   \in SU(3),
   \]
   where the two blocks have sizes \(2+1\) and \(1+2\), respectively, and
   \[
   L(u)=\operatorname{diag}(u^{-1},u^{-1},u^2)\in SU(3).
   \]

   Direct multiplication gives
   \[
   \operatorname{diag}(D,1)\operatorname{diag}(1,D^{-1})
   =\operatorname{diag}(\zeta,\zeta^{-2},\zeta)
   =\zeta I_3.
   \]
   Consequently,
   \[
   F(SD)=\zeta F(S).
   \]
   Also,
   \[
   L(u\zeta)=\zeta^{-1}L(u).
   \]

   Now consider the map
   \[
   [S,U,u]\longmapsto
   \left(
   [S],\,
   UF(S)^{-1}L(u),\,
   [u]
   \right).
   \]

   Under \(h_1\), its middle component becomes
   \[
   \zeta U\,(\zeta F(S))^{-1}L(u)
   =UF(S)^{-1}L(u).
   \]
   Under \(h_2\), the middle component becomes
   \[
   \zeta U F(S)^{-1}\zeta^{-1}L(u)
   =UF(S)^{-1}L(u).
   \]
   The outer components are unchanged as cosets. The map therefore descends to \(G/H\).

   An inverse is
   \[
   ([S],A,[u])
   \longmapsto
   [S,A L(u)^{-1}F(S),u].
   \]
   Changing \(S\) to \(SD^a\) and \(u\) to \(u\zeta^b\) multiplies its middle component by \(\zeta^{a+b}\), exactly the original identification. Both composites are identities. The maps are smooth by the local quotient charts.

   Thus the concluding assertion fails even in the smooth category.

   **Counterexample class.** Nonproduct subgroups can give product quotient spaces whenever a change of variables converts the joint identification into separate factor identifications.

   **Smallest elementary instance.** Take
   \[
   G_0=(\mathbb Z/2)^2,\qquad H_0=\{(0,0),(1,1)\}.
   \]
   \(H_0\) is not a product of subgroups of the two specified factors. Nevertheless,
   \[
   G_0/H_0\cong
   (\mathbb Z/2)\times\{0\}
   \]
   through \([(a,b)]\mapsto(a+b,0)\), with addition modulo 2.

   **What the original proof establishes exactly.** The quotient cannot be obtained through separate quotient maps of the three unchanged original coordinates. It also cannot be identified equivariantly with the ordinary factorwise homogeneous product under the original \(G\)-action. The explicit diffeomorphism above mixes original coordinates and preserves neither assertion.

3. **M SAYS MORE.** S9 specifies a joint identification. The final statement in N9h additionally excludes all product presentations.
4. **UNCARRIED.** S9 makes no assertion of intrinsic nonproduct topology. The disputed stronger assertion originates in N9h.

The printed DIFFERENCE statements under S2, S9, S23 and S24 must be evaluated with this distinction. Their claims about the original \(H\)-identification survive. Any absolute exclusion of product presentations fails.

## N9i — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   For any \(h\in H\),
   \[
   \pi(kgh)=\pi(kg).
   \]
   This establishes independence of representative. Furthermore,
   \[
   k_1\cdot(k_2\cdot\pi(g))
   =\pi(k_1k_2g),\qquad e\cdot\pi(g)=\pi(g).
   \]
   The action is smooth and transitive.

3. **AGREES** with S10. The proof also establishes the representative independence required for an action.
4. **UNCARRIED.** None.

### S9 and S10 — Combined DIFFERENCE check

The power-recording calculation is correct, as is the arithmetic of nine representatives and twelve dimensions.

“No other difference” and “No difference” omit the additional conclusions associated with N9g, N9h and N9i. In particular, N9h's general nonproduct conclusion is absent from the quoted sentences and mathematically false.

---

# 5. Closed paths through multiple factors

## N11a — DEFINITIONS

1. **WELL FORMED?** YES once existence and uniqueness of the lift are supplied by N11b.
2. **TRUE?** Not applicable.
3. **M SAYS MORE.** It gives precise criteria for movement and return.
4. **UNCARRIED.** The meaning of “checking” a generator, the physical trip interpretation and the common time period.

The definition of “moves” includes any nonconstant excursion, including an excursion whose endpoints in that factor agree. This matters in N11d, N23b and N24b.

## N11b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   The covering map has the path-lifting property. The endpoint lies in the fibre \(gH\), and freeness gives uniqueness of \(h\).

   For a different representative \(gh'\), the lifted path is \(\widetilde c\,h'\), with endpoint
   \[
   ghh'=(gh')\bigl((h')^{-1}hh'\bigr).
   \]
   Since \(H\) is abelian, this becomes
   \[
   (gh')h.
   \]

   The commutativity condition is exactly what removes the conjugation from this change of representative.

   Part (iii) follows because \(g\gamma\) projects to the specified path and has the required starting point. Part (iv) follows because right multiplication in each factor is bijective.

3. **M SAYS MORE.** S11 gives examples. N11b establishes general lifting and representative independence for every closed path.
4. **UNCARRIED.** The physical meaning of a trip and any statement about time periods.

## N11c — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE BUT THE PROOF HAS A GAP.**

   The endpoint conditions and the explicit path are correct. The proof contains the false statement:

   > “Each factor is unitary with determinant 1.”

   For the third factor, its determinant as a \(1\times1\) matrix is
   \[
   e^{2\pi i r_Ut/3},
   \]
   which need not be 1.

   **Smallest instance of the faulty step.** Take \(a=0,b=1,t=1\). The third factor is \(\zeta\), with determinant \(\zeta\ne1\).

   The path nevertheless lies in \(G\), because the third factor has modulus one. The first two determinants are independently
   \[
   e^{2\pi i r_St/3}e^{-2\pi i r_St/3}=1
   \]
   and
   \[
   e^{2\pi i r_Ct/3}
   e^{2\pi i r_Ct/3}
   e^{-4\pi i r_Ct/3}=1.
   \]

   At the endpoint,
   \[
   e^{-4\pi i r_C/3}
   =e^{2\pi i r_C/3}e^{-2\pi i r_C}
   =\zeta^{r_C}.
   \]

   The endpoint calculations are therefore exact.

   | Return | Document's required factors | Independent |
   |---|---|---|
   | \(h_1\) | Spin, colour | \(r=(1,1,0)\) |
   | \(h_2\) | Colour, electric | \(r=(0,1,1)\) |
   | \(h_1h_2^{-1}=h_1h_2^2\) | Spin, electric | \(r=(1,0,2)\) |
   | \(h_1h_2\) | All three | \(r=(1,2,1)\) |

   For each nonzero remainder, the relevant endpoint differs from the identity. For each zero remainder, the constructed factor is constant. This settles the theorem.

3. **M SAYS MORE.** It proves necessary motion for every lift with the stated return and the existence of a lift moving in exactly the necessary factors.
4. **UNCARRIED.** The common time period and the meaning of checking a return.

The second printed DIFFERENCE is correct. It misses the determinant error in the proof.

## N11d — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   The complete enumeration in N9d independently gives:

   | Required factors | Elements | Document | Independent |
   |---|---|---:|---:|
   | Spin and colour | \(h_1,h_1^2\) | 2 | 2 |
   | Colour and electric | \(h_2,h_2^2\) | 2 | 2 |
   | Spin and electric | \(h_1h_2^2,h_1^2h_2\) | 2 | 2 |
   | All three | \(h_1h_2,h_1^2h_2^2\) | 2 | 2 |

   Hence
   \[
   2+2+2+2=8=9-1.
   \]

   For the return \(e\), the path
   \[
   t\mapsto\pi(g(I_2,I_3,e^{2\pi it}))
   \]
   starts and ends at \(\pi(g)\), has a closed lift, and moves in the electric factor alone.

   More generally, for a return \(h\), a lift may move in **any superset** of its required factors. Independent closed excursions can be inserted in the other factors.

3. **M SAYS MORE.** It classifies all eight nonidentity returns and supplies a contrasting identity-return example.
4. **UNCARRIED.** Time-period statements and the physical interpretation of the paths.

The printed DIFFERENCE misses the distinction between required factors and all actual factors of a particular lift.

## N11e — MATHEMATICS

1. **WELL FORMED?** YES for nonnegative integers \(m\), with zero repetitions interpreted by the constant path.
2. **TRUE.**

   For a finite sequence of \(m\) based closed paths, induction gives
   \[
   k_{\mathrm{total}}=\prod_{j=1}^m k_j.
   \]
   For repeated copies,
   \[
   k_{\mathrm{total}}=k^m.
   \]
   If \(k=h_1^ah_2^b\), then
   \[
   k^m=h_1^{ma}h_2^{mb}.
   \]
   Consequently,
   \[
   k^3=h_1^{3a}h_2^{3b}=e.
   \]

   The stronger exact result is that a nonidentity return closes its lift after precisely those repetition counts divisible by 3. The identity return closes after every repetition.

3. **M SAYS LESS** regarding the unrestricted phrase “checking the generators suffices for their products.” It establishes multiplication of returns. A separate argument is required for the property being checked.
4. **UNCARRIED.** Any unspecified test on the generators, any physical explanation of why repetition adds no coordinate, and any common period in time.

**S11 DIFFERENCE audit**

1. Incomplete. Multiplication of returns establishes the composition law. Generator checking suffices for properties preserved by the relevant multiplication, such as invariance under a group action.
2. Correct.
3. Correct for the unchanged dimension of the underlying space. This does not establish an independent dynamical statement.
4. Correct. The mathematics fixes no temporal period.

## N12 — MATHEMATICS

1. **WELL FORMED?** YES for any finite subdivision, taking \(m\ge0\) with the empty-product convention.
2. **TRUE.**

   For arbitrary group elements,
   \[
   \prod_{k=1}^m(g_{k-1}^{-1}g_k)
   =g_0^{-1}g_m.
   \]
   The cancellations occur in the original order. With \(g_m=g_0h\),
   \[
   g_0^{-1}g_m=h.
   \]

   For \(m=0\), the product is \(e\), and the endpoint condition forces \(h=e\).

   The order warning is justified in general. For two legs, take a spin matrix \(A=i\sigma_1\), regarded in \(G\), and
   \[
   d_1=A,\qquad d_2=A^{-1}h_1.
   \]
   These displacements can be realized by paths because \(G\) is path-connected. Then
   \[
   d_1d_2=h_1,
   \]
   whereas
   \[
   d_2d_1=A^{-1}h_1A=(D^{-1},\zeta I_3,1)\ne h_1.
   \]

   Some particular displacements commute. The general identity requires the specified order.

3. **AGREES.** The exponents \(r,p\) are the unique residue classes determined by the endpoint.
4. **UNCARRIED.** None concerning the displacement identity.

The “None” DIFFERENCE line is correct for this result.

---

# 6. Metric on \(G/H\)

## N13a — DEFINITION

1. **WELL FORMED?** YES. The three and eight normalized Hermitian traceless generators form bases of the respective real vector spaces. The displayed quadratic expression determines a unique symmetric bilinear form by polarization.
2. **TRUE?** Not applicable as a definition. The normalization and positivity are independently consistent.
3. **AGREES** with the orthogonal product choice in S13 and S14.
4. **UNCARRIED.** Any claim that the geometry selects this metric, or fixes its three lengths.

For the usual normalized generator matrices,
\[
2\operatorname{tr}\left(\frac{\sigma_j}{2}\frac{\sigma_k}{2}\right)
=\delta_{jk},
\]
and
\[
2\operatorname{tr}\left(\frac{\lambda_a}{2}\frac{\lambda_b}{2}\right)
=\delta_{ab}.
\]

The electric coefficient uses the generator \(i\). Its unit convention is separately specified by the \(R_E^2\phi^2\) term. Applying the same \(2\operatorname{tr}\) normalization literally to the Hermitian \(1\times1\) generator \(1\) would give 2. The printed DIFFERENCE misses this convention if S14's normalization is intended to include the electric generator.

## N13b — MATHEMATICS

1. **WELL FORMED?** YES for the stated positive lengths and for \(\theta\ge0\) in the displayed path interval.
2. **TRUE.**

   **(i) Trace calculation**
   \[
   \operatorname{tr}(Y_S^2)
   =-\sum_{j,k}s_js_k\operatorname{tr}(T_jT_k)
   =-\frac12\sum_js_j^2.
   \]
   Thus
   \[
   -2R_S^2\operatorname{tr}(Y_S^2)
   =R_S^2\sum_js_j^2.
   \]
   The colour calculation is identical with eight coefficients.

   **(ii) Speed and length**
   \[
   \gamma^{-1}\dot\gamma=Y,\qquad
   \|\dot\gamma\|=\sqrt{B(Y,Y)}.
   \]
   For the respective unit generators,
   \[
   \int_0^\theta R_S\,dt=R_S\theta,\quad
   \int_0^\theta R_C\,dt=R_C\theta,\quad
   \int_0^\theta R_E\,dt=R_E\theta.
   \]
   All printed expressions agree. For travel through a signed angle, the corresponding length is \(R|\theta|\).

   **(iii)** Polarization shows that vectors supported in different factors have zero inner product.

   **(iv)** Under right multiplication by \(k\),
   \[
   (gk)^{-1}(vk)=k^{-1}(g^{-1}v)k.
   \]
   Trace invariance under conjugation establishes the metric invariance. In particular, every right translation by \(H\) is an isometry. The metric therefore descends through the covering, independently of all nine representatives.

   The resulting dimension is \(12\), as printed.

3. **M SAYS MORE.** It proves basis independence, right invariance and descent to the quotient.
4. **UNCARRIED.** The selection of numerical values, and the claim that these lengths describe a particular physical realization.

The printed DIFFERENCE omits the distinction between nonnegative path lengths and signed angle parameters.

## N15a — MATHEMATICS

1. **WELL FORMED?** YES. Invariance is precisely specified as preservation by every left multiplication on the quotient.
2. **TRUE.**

   **(i) General descent.** The equality
   \[
   (gh)^{-1}(vh)=h^{-1}(g^{-1}v)h
   \]
   proves necessity and sufficiency of the stated adjoint invariance. Because \(h^{-1}\) ranges over \(H\), the inverse in this formula causes no qualification.

   Transitivity of the left action and the stabilizer \(H\) establish the classification by invariant inner products at \(\pi(e)\).

   **(ii) Adjoint calculation.** For
   \[
   Y_S=\begin{pmatrix}ix&w\\-\bar w&-ix\end{pmatrix},
   \]
   direct multiplication gives
   \[
   DY_SD^{-1}
   =\begin{pmatrix}
   ix&\zeta^2w\\
   -\overline{\zeta^2w}&-ix
   \end{pmatrix}.
   \]
   Hence
   \[
   w\longmapsto \zeta^2w
   =\left(-\frac12-\frac{\sqrt3}{2}i\right)w.
   \]
   Its angle is \(4\pi/3\), equivalently \(-2\pi/3\). The statement “a third of a turn up to orientation” agrees exactly.

   The second generator is central in \(G\). Its adjoint action is the identity.

   The dimensions are
   \[
   \dim P=2,\qquad
   \dim Q=1+8+1=10,\qquad
   2+10=12.
   \]

   Write
   \[
   M=\begin{pmatrix}a&b\\b&d\end{pmatrix},\qquad
   J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
   \]
   Then
   \[
   MJ=\begin{pmatrix}b&-a\\d&-b\end{pmatrix},
   \qquad
   JM=\begin{pmatrix}-b&-d\\a&b\end{pmatrix}.
   \]
   Equality forces \(b=0\) and \(a=d\).

   The rotation has
   \[
   \det(R-I)=2-2\cos(4\pi/3)=3.
   \]
   Thus \(R-I\) is invertible. This proves the absence of cross terms between \(P\) and \(Q\).

   The parameter count in arbitrary complementary dimension \(q\) is
   \[
   1+\frac{q(q+1)}2.
   \]
   Here it gives

   | Calculation | Document | Independent |
   |---|---:|---:|
   | Fixed complement | 10 | 10 |
   | Symmetric-block entries | \(10\cdot11/2=55\) | 55 |
   | Rotating-plane entries | 1 | 1 |
   | Total | \(1+55=56\) | 56 |

   Positive definiteness restricts these parameters to an open subset. It does not reduce the dimension.

   **(iii) Orthogonal product metric.** On \(P\),
   \[
   Y_S^2=-|w|^2I_2,\qquad
   \operatorname{tr}(Y_S^2)=-2|w|^2,
   \]
   \[
   -2R_S^2\operatorname{tr}(Y_S^2)=4R_S^2|w|^2.
   \]
   This agrees exactly with the printed coefficient.

3. **M SAYS MORE.** It proves the full classification and explicitly identifies the left-invariance condition underlying the word “invariant.”
4. **UNCARRIED.** Any implication that these are all Riemannian metrics on the space, or that the geometry chooses one of the 56-parameter possibilities.

The printed DIFFERENCE correctly identifies the three-parameter subfamily and the plane normalization. It omits the importance of specifying the acting group in the invariance claim.

## N15b — MATHEMATICS

1. **WELL FORMED?** Incomplete. The range of \(\alpha\) is absent. The actual page values of \(p,q,\alpha\) and the conversion of \(D\) into a real coefficient column are unavailable.
2. **FALSE as an unconditional assertion about the displayed matrix under the supplied algebraic hypotheses.**

   Put
   \[
   s=Y^TY.
   \]
   The eigenvalues of
   \[
   M=\alpha I_{12}+YY^T
   \]
   are \(\alpha\) on the 11-dimensional orthogonal complement of nonzero \(Y\), and \(\alpha+s\) on its span.

   Consequently,
   \[
   \det M=\alpha^{11}(\alpha+s),
   \]
   and
   \[
   M>0\iff\alpha>0.
   \]

   The displayed inverse formula is correct wherever both denominators are nonzero. Indeed,
   \[
   \begin{aligned}
   &(\alpha I+YY^T)
   \frac1\alpha\left(I-\frac{YY^T}{\alpha+s}\right)\\
   &\quad=I+
   \left(\frac1\alpha-\frac1{\alpha+s}
   -\frac{s}{\alpha(\alpha+s)}\right)YY^T\\
   &\quad=I.
   \end{aligned}
   \]

   **Counterexample class.** For every nonzero \(Y\), every \(\alpha\le0\) fails positive definiteness. At \(\alpha=0\), the matrix has rank one.

   **Smallest simple positive-integer instance.** Take \(p=q=1\), \(\alpha=0\). Then
   \[
   r=(0,1,1),\qquad m=\frac23,
   \]
   \[
   D=\operatorname{diag}\left(-\frac23,\frac13,\frac13\right)\ne0,\qquad
   \frac m2=\frac13.
   \]
   All the displayed conditions on \(m,D\) hold. Nevertheless, the \(12\times12\) matrix \(YY^T\) has rank 1 and no inverse.

   If the external page's description “inverse metric” is taken as an independent guarantee of positive definiteness, then \(\alpha>0\) follows and the metric conclusion holds. That guarantee cannot be independently checked here.

   **Remaining calculation.** Since \(Y\) has no spin components, its rank-one term is supported entirely on the fixed complement \(Q\). Both \(M\) and its inverse have the block structure in N15a whenever they are positive definite.

   Let \(d\) be the coefficient column of \(D\). The colour-electric block is
   \[
   M_{CE}=\frac m2d,\qquad
   (M^{-1})_{CE}=-\frac{m\,d}{2\alpha(\alpha+s)}.
   \]
   With \(m>0\), \(D\ne0\) and \(\alpha>0\), both are nonzero, exactly as asserted.

3. **M SAYS MORE.** S15 classifies invariant metrics. N15b introduces a particular external inverse metric and asserts its membership in that family.
4. **UNCARRIED.** The actual parameter choices and positive-definiteness verification for Article 4.1.

The printed DIFFERENCE omits the missing parameter restriction and the external calculation needed to confirm the particular example.

## N15c — NOT FIXED

1. **WELL FORMED?** YES. The family of invariant metrics is mathematically specified by N15a. The particular metric of N15b requires its missing positivity condition.
2. **TRUE?** Not applicable. The claim regarding the range of choices on the site cannot be independently verified.
3. **M SAYS MORE.** It collects alternative metric choices and quotes separate conclusions about spectral fits.
4. **UNCARRIED.** The triangle test, its hypotheses, both fitted spectra and the claimed failure of every invariant metric under the stated wave law.

The quoted equal-radius condition yields the exact one-parameter subfamily
\[
R_S=R_C=R_E=R>0.
\]
The orthogonal product family has three positive parameters. The entire left-invariant family has 56. These counts agree.

The inference that S3 selects no metric agrees with the supplied option text.

## N15d — NOT FIXED

1. **WELL FORMED?** The three lengths are well-defined parameters. The quantities \(v\), the hypothetical partner data and the frequency equations needed for the estimates are not defined sufficiently for reproduction here.
2. **TRUE?** Not applicable. No independent numerical derivation of the estimates is possible from the supplied information.
3. **M SAYS MORE.** S13–S15 introduce lengths and metrics. N15d imports hypothetical numerical estimates from another calculation.
4. **UNCARRIED.** The relation between the proposed partner and \(R_S\), the electron and \(R_E\), and the frequency relation determining or failing to determine \(v/R_C\).

**Numerical audit**

| Document | Independent exact conversion | Independent derivation |
|---|---|---|
| \(10\ \mathrm{meV}\) | \(10^{-2}\ \mathrm{eV}\) | Hypothetical input |
| \(R_S\approx17.1\ \mu\mathrm m/\mathrm{rad}\) | Displayed magnitude \(171/10^7\ \mathrm m/\mathrm{rad}\) | Insufficient inputs |
| \(R_E\approx1.16\ \mathrm{pm}/\mathrm{rad}\) | Displayed magnitude \(116/10^{14}\ \mathrm m/\mathrm{rad}\) | Insufficient inputs |

The two radius displays each carry three significant digits. The expressions supplied already use approximation signs. No underlying full-precision values, uncertainties or rounding intervals are supplied.

The statement that the values are not fixed is consistent with their hypothetical character. The wider documentary claim that no anchor exists anywhere on file cannot be independently established.

### S13–S15 — Combined DIFFERENCE check

1. Correct regarding the three-parameter subfamily and the 56-dimensional family.
2. Correct regarding the positive scalar block.
3. Correct that these constructions concern \(G/H\). None supplies the missing general metric on \(E\times G/H\).

Missing distinctions include the electric generator normalization, the precise invariance group, the condition \(\alpha>0\), and the unavailable numerical and spectral calculations.

---

# 7. The wave

## N16a — DEFINITION

1. **WELL FORMED?** YES as a definition of a map to an arbitrary specified set \(V\). The choices in N17d are not all directly expressible as ordinary scalar-valued functions on the quotient.
2. **TRUE?** Not applicable.
3. **AGREES** with the assertion that values are assigned at every event and every internal point, for the ordinary map setting.
4. **UNCARRIED.** The determination of those values from any data, evolution in time, and the particular physical interpretation of the arguments.

The printed DIFFERENCE correctly distinguishes having an everywhere-defined map from specifying its evolution. It misses that a general twisted field or one-form requires additional fibre information.

## N16b — MATHEMATICS

1. **WELL FORMED?** YES for every set \(V\).
2. **TRUE.**

   The forward construction gives
   \[
   \widetilde\Phi(X,gh)
   =\Phi(X,\pi(gh))
   =\Phi(X,\pi(g)).
   \]
   Conversely, for an invariant function,
   \[
   \Phi(X,gH)=\widetilde\Phi(X,g)
   \]
   is independent of the representative. These two constructions are inverse.

   This result holds for an arbitrary equivalence-relation quotient and arbitrary target set. Finiteness, commutativity and smoothness are unnecessary.

3. **M SAYS MORE.** It establishes the exact equivalence between maps on the quotient and invariant maps on the cover.
4. **UNCARRIED.** Physical charge, spin and colour assignments, evolution and choice of target values.

## N16c — DEFINITION

1. **WELL FORMED?** Only if \(\theta\) is understood modulo \(2\pi\) when counting labels. The distinction between the point \(\xi\in G/H\) and its representative \(g\in G\) conflicts with N16a's use of \(\xi\).
2. **TRUE?** Not applicable to the definition. The accompanying assertion about nine labels requires qualification.

   For every fixed group representative,
   \[
   e^{i(\theta+2\pi k)}=e^{i\theta}
   \quad(k\in\mathbb Z).
   \]
   Hence there are exactly nine group representatives, and countably infinitely many labels if a label is literally a tuple with a real angle.

3. **M SAYS SOMETHING ELSE.** S16 uses \(\xi\) as the internal argument. N16c also uses it as the representative used to name that argument.
4. **UNCARRIED.** The conversion of those labels into charge, spin and colour quantum numbers.

The printed DIFFERENCE correctly distinguishes attribute numbers from internal coordinates. It misses the nine-representative versus infinitely-many-real-angle-labels distinction.

## N17a — DEFINITION

1. **WELL FORMED?** YES for complex functions on \(G\) and a specified homomorphism \(\chi\). Its reference to N16b with \(\chi=1\) requires the specialization \(V=\mathbb C\).
2. **TRUE?** Not applicable.
3. **M SAYS LESS.** It defines twisted complex functions. It does not define the twisted one-form in S17(d).
4. **UNCARRIED.** The real orthonormal family, its measure, the given eigenvalues for a particular wave, the flat line structure, differentiation and one-form transformation.

The printed DIFFERENCE overlooks the distinct mathematical type of the one-form.

## N17b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**

   Every cube root of unity is one of
   \[
   1,\zeta,\zeta^2.
   \]
   Thus the complete list of character possibilities is
   \[
   \chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb},
   \qquad r,s\in\{0,1,2\}.
   \]
   There are exactly
   \[
   3\cdot3=9
   \]
   characters, eight nontrivial.

   Multiplication gives
   \[
   \chi_{r,s}(h_1^{a+a'}h_2^{b+b'})
   =\zeta^{ra+sb}\zeta^{ra'+sb'}.
   \]
   This verifies the homomorphism claim directly.

   For S17(c),
   \[
   x=\zeta^{-1}=\zeta^2,\qquad y=1,
   \]
   so the character is \(\chi_{2,0}\), and
   \[
   \chi(h_1^ah_2^b)=\zeta^{-a}.
   \]
   Iterating the two stated transformation identities establishes precisely this condition.

3. **M SAYS MORE** regarding the general character classification. It covers all nine possibilities.
4. **UNCARRIED.** The original eigenvalue calculation and its connection to the particular physical waves.

For the two supplied eigenvalues \(\zeta^{-1},\zeta\), neither equals 1, so the claimed zero fixed subspace follows *if* those are the complete eigenvalues of the relevant operator. That operator and its construction are absent.

## N17c — MATHEMATICS

1. **WELL FORMED?** The scalar theorem is well formed. The final application to S17(d) lacks a definition of the transformation and norm of the one-form.
2. **FALSE as a complete item.**

   **The scalar theorem is true.** If \(F\) is both invariant and \(\chi\)-twisted for nontrivial \(\chi\), then for some \(h\),
   \[
   (\chi(h)-1)F(g)=0,
   \]
   and \(\chi(h)-1\ne0\). Hence \(F=0\).

   Also,
   \[
   |F(gh)|=|\chi(h)||F(g)|=|F(g)|.
   \]

   The final conclusion about the waves in (c) and (d) exceeds the theorem.

   **Counterexample class 1.** The identically zero function satisfies every character transformation and descends to the quotient.

   **Smallest instance.**
   \[
   F(g)=0\qquad(g\in G).
   \]
   It obeys the transformation in (c), including the nontrivial phase, and is a function on \(G/H\).

   **Counterexample class 2.** Every invariant scalar in S17(d) descends to \(G/H\). The passage explicitly takes \(F\) unchanged on both returns.

   **Smallest nonzero instance.**
   \[
   F(g)=1,\qquad\beta=0.
   \]
   This satisfies the stated transformations in (d). Its scalar component is a well-defined quotient function.

   **One-form distinction.** A one-form involves a covector at each point. Its return law acts on its argument as well as its coefficient. The scalar proof establishes no corresponding norm statement for such an object.

   If a one-form has the stated unit-modulus transformation under pullback and its norm is taken using a metric preserved by the return action, then its norm is invariant. Those are additional mathematical ingredients.

   A twisted scalar can also define a section of an associated line bundle over \(G/H\). The scalar theorem concerns descent as an ordinary complex-valued function.

3. **M SAYS SOMETHING ELSE.** Passage (d) explicitly distinguishes an invariant scalar from a twisted one-form. N17c's final sentence groups both with the twisted scalar setting.
4. **UNCARRIED.** The nonzero condition, the transformation of covector directions, the norm of \(\beta\), the flat connection and the actual physical-wave selection.

The printed DIFFERENCE is incorrect for the invariant scalar in (d), incomplete for its one-form and too broad for the zero function in (c).

## N17d — NOT FIXED

1. **WELL FORMED?** Partly. The scalar and twisted-function alternatives are mathematically specified. The one-form alternative is described in the quoted passage but lacks its complete transformation definition in the N-items.
2. **TRUE?** Not applicable. The supplied quotations demonstrate different mathematical choices. Their full external use cannot be checked.
3. **M SAYS LESS.** It catalogues possible kinds of wave and leaves out the mathematical content of the orthonormal basis, measure, differentiability and transformation of the covector.
4. **UNCARRIED.** The selection of a value space, regularity, the complex line connection, and a common mathematical description of all the quoted fields.

The second printed DIFFERENCE is supported by the supplied quotient construction. \(G\) is a covering space of \(G/H\). There is no assertion here that it is the universal covering space.

---

# 8. Four roles without coordinates

## N18a — MODEL PREMISE

1. **WELL FORMED?** YES as the assignment of roles to the selected geometry. The 16-dimensional count has the manifold dependency identified in N3b.
2. **TRUE?** Not applicable.
3. **AGREES** with the absence of four additional independent coordinates.
4. **UNCARRIED.** Mixing, the response of the whole, gravitational response, charge coupling, mass eigenvectors, transitions and calibration.

The printed DIFFERENCE correctly records the differences in names and absence of extra coordinates. The absence of extra coordinates alone does not establish the absence of every possible auxiliary space, coefficient space or mathematical representation of those attributes.

## N18b — MATHEMATICS

1. **WELL FORMED?** The representation and fixed subspace are well formed. The term “independent copies” needs a specification of the representation space in which the copies are counted. The standard basis vector \(e_2\) is used without explicit definition.
2. **TRUE BUT THE PROOF HAS A GAP.**

   **The fixed-space and descent calculations are correct.**

   The complex dimension is
   \[
   \dim_\mathbb C V=2\cdot3=6.
   \]
   Independent calculation gives
   \[
   \rho_n(h_1)
   =\operatorname{diag}(\zeta,\zeta^{-1})\otimes\zeta I_3
   =\operatorname{diag}(\zeta^2I_3,I_3).
   \]
   Therefore
   \[
   \operatorname{Fix}(\rho_n(h_1))
   =e_2\otimes\mathbb C^3.
   \]
   Also,
   \[
   \rho_n(h_2)=\zeta^{n+1}I_6.
   \]

   All residue classes give:

   | \(n\bmod3\) | \(\rho_n(h_2)\) | \(\dim_\mathbb C W\) |
   |---:|---|---:|
   | 0 | \(\zeta I_6\) | 0 |
   | 1 | \(\zeta^2 I_6\) | 0 |
   | 2 | \(I_6\) | 3 |

   Thus the printed value 3 is exact for the stated congruence class. The first nonnegative example is \(n=2\), for which \(\zeta^{2+1}=1\).

   For right translation by \(h\),
   \[
   w^\dagger\rho_n((gh)^{-1})v
   =(\rho_n(h)w)^\dagger\rho_n(g^{-1})v.
   \]
   If \(w\notin W\), choose \(h\) with
   \[
   \delta=\rho_n(h)w-w\ne0.
   \]
   Taking \(g=e\), \(v=\delta\), the difference between the two function values is
   \[
   \delta^\dagger\delta=\|\delta\|^2>0.
   \]
   The printed witness is valid.

   **Proof gap.** The displayed argument proves that the allowable coefficient space has complex dimension 3. It does not prove that the resulting matrix-coefficient functions constitute three independent copies of the representation. That requires a linear-independence or multiplicity argument.

   **Independent mathematical check of that missing step.** The complex linear span of \(SU(n)\) in its defining representation is the full matrix algebra for \(n\ge2\). For the two factors here, this follows directly by differentiating their one-parameter subgroups to obtain the traceless matrices in the span and adding the identity. Finite-dimensional linear subspaces are closed, so the derivatives belong to the span.

   Consequently,
   \[
   \operatorname{span}_{\mathbb C}\{\rho_n(g):g\in G\}
   =M_2(\mathbb C)\otimes M_3(\mathbb C)
   =M_6(\mathbb C).
   \]

   Choose a basis \(w_1,w_2,w_3\) of \(W\). Suppose the sum of coefficient functions vanishes:
   \[
   \sum_{j=1}^3w_j^\dagger\rho_n(g^{-1})v_j=0
   \quad\text{for every }g.
   \]
   By the span calculation,
   \[
   \operatorname{tr}\left(
   A\sum_{j=1}^3v_jw_j^\dagger
   \right)=0
   \quad\text{for every }A\in M_6(\mathbb C).
   \]
   Nondegeneracy of the trace pairing gives
   \[
   \sum_{j=1}^3v_jw_j^\dagger=0.
   \]
   Independence of the covectors \(w_j^\dagger\) implies every \(v_j=0\).

   This establishes independent copies in the indicated matrix-coefficient sector. Their combined complex dimension is
   \[
   3\cdot6=18.
   \]
   The proof printed in the document stops before this step.

3. **M SAYS LESS.** It identifies a three-dimensional multiplicity space in one specified representation sector. It does not identify the physical flavours or establish a mixing operation arising from mass eigenvectors.
4. **UNCARRIED.** The physical identification of those copies with flavour, the mass eigenvectors, the weak transition between bases and the dynamics of mixing.

The third printed DIFFERENCE is too strong in equating the quoted physical mixing with a basis change in \(W\). Basis changes exist mathematically. The physical bases and transition are not supplied.

## N18c — NOT STATED ON FILE

1. **WELL FORMED?** YES as an identification of missing mathematical constructions. The words “response of the whole” and “response laws” do not themselves define the required objects.
2. **OTHER ITEM STATES IT?** No other N-item supplies the missing geometry for these responses.

S19 does give
\[
m=E_{\rm rest}/C^2.
\]
This is a quoted relation involving mass and energy. It does not define how inertia or the couplings arise from the coordinates, quotient or metric. No numerical inputs are supplied for evaluating it.

### S18–S19 — Combined DIFFERENCE check

The first two differences are supported by the supplied quotations. The third needs the missing distinction between a mathematical coefficient space and physically selected bases or mixing.

The printed DIFFERENCE also leaves out most of S19's statements about binding, independently measurable contributions, tidal response, free fall, external sources, currents, calibration and polarization. No N-item derives them.

---

# 9. The author's article

## N20 — DEFINITION

1. **WELL FORMED?** YES for the event and internal point. “How the wave depends on it” remains dependent on the kind of wave chosen.
2. **TRUE?** Not applicable.
3. **M SAYS SOMETHING ELSE.** S20 makes a historical statement about a research programme. N20 defines terms for a particular geometry and adds the dependence of the wave.
4. **UNCARRIED.** “One of the longest-running research programs in theoretical physics”, together with the historical scope of the statement.

The printed DIFFERENCE correctly identifies the distinction concerning flavour coordinates. Its claim that flavour is carried by \(W\) requires the sector restriction and interpretation described under N18b.

## N21a — DEFINITION

1. **WELL FORMED?** YES.
2. **TRUE?** Not applicable. The definition is mathematically standard and complete.
3. **M SAYS LESS.** It defines compactness. It does not establish the circle or dimension descriptions in the article.
4. **UNCARRIED.** The Ferris-wheel analogy, the doughnut analogy, unrestricted travel, independent circular motions and their dimension counts.

Compactness by itself supplies none of those circle claims.

## N21b — MATHEMATICS

1. **WELL FORMED?** The path requires a topology on \(E\times G/H\). The assertion is valid for any such topology under which the stated path is defined.
2. **TRUE.**

   Compactness follows from N9g. For a path
   \[
   \gamma(t)=(X_0,\eta(t)),
   \]
   one has
   \[
   \operatorname{pr}_E\gamma(0)
   =X_0
   =\operatorname{pr}_E\gamma(1).
   \]
   This remains true for every parameter value.

   The conclusion requires no compactness at all. It follows from the constant event component.

3. **M SAYS LESS.** It proves that the event remains the same. It does not establish that the internal path is closed.
4. **UNCARRIED.** The claim that travel is restricted to a circle, and any implication that compactness causes a return to the initial internal point.

The printed DIFFERENCE misses the logical independence of compactness and constancy of the event component.

## N21c — MATHEMATICS

1. **WELL FORMED?** Part (i) conflicts with the path domain \([0,1]\) in section 0. Part (ii) discusses arbitrary real parameter values beyond that domain. The usual Pauli and Gell-Mann matrices are named but not individually listed.
2. **FALSE as written.**

   **Part (i).** For the specified path definition, each claimed path has parameter interval \([0,1]\). The proof instead evaluates it at \(4\pi\), \(4\sqrt3\pi\), or \(2\pi\).

   **Counterexample class.** For every \(g\in G\), the stated electric generator \(Y=(0,0,i)\) gives
   \[
   \gamma(0)=\pi(g),\qquad
   \gamma(1)=\pi(g(I_2,I_3,e^i)).
   \]
   Closure would require
   \[
   (I_2,I_3,e^i)\in H.
   \]
   An element of \(H\) having identity spin and colour has \(a=b=0\bmod3\), so its electric component must be 1. But \(e^i\ne1\).

   **Smallest instance.** Take \(g=e\) and only the single electric generator. The printed path is not closed on \([0,1]\).

   **Independent period calculations.** The periods used in the proof itself are correct.

   | Generators | Count | Document's return parameter | Independent |
   |---|---:|---:|---:|
   | \(i\sigma_j/2\) | 3 | \(4\pi\) | \(4\pi\) |
   | \(i\lambda_a/2,\ a\le7\) | 7 | \(4\pi\) | \(4\pi\) |
   | \(i\lambda_8/2\) | 1 | \(4\sqrt3\pi\) | \(4\sqrt3\pi\) |
   | \(i\) | 1 | \(2\pi\) | \(2\pi\) |

   The first ten have eigenvalues among \(i/2,-i/2,0\), with a nonzero pair, so \(4\pi\) returns their exponentials to identity.

   For the eighth colour generator,
   \[
   \frac{4\sqrt3\pi}{2\sqrt3}=2\pi,\qquad
   -\frac{4\sqrt3\pi}{\sqrt3}=-4\pi,
   \]
   giving
   \[
   \operatorname{diag}(e^{2\pi i},e^{2\pi i},e^{-4\pi i})=I_3.
   \]
   The counts are
   \[
   3+7=10,\qquad 10+1+1=12.
   \]

   Thus twelve linearly independent periodic directions exist. Their actual periods do not fit the unreparametrized paths printed in (i).

   **Part (ii) is true.** The stated colour generator is traceless:
   \[
   1+\sqrt2-1-\sqrt2=0.
   \]
   Since the other two factors are identity, a return must be the identity. It would require
   \[
   t=2\pi k,\qquad \sqrt2\,t=2\pi m
   \]
   for integers \(k,m\). For \(t\ne0\), this gives \(\sqrt2=m/k\), a contradiction. The calculation proves nonreturn for every nonzero real \(t\).

   **Part (iii) is true.** Commuting skew-Hermitian matrices are simultaneously unitarily diagonalizable. The maximum dimensions of the three commuting subspaces are
   \[
   2-1=1,\qquad3-1=2,\qquad1.
   \]
   Hence
   \[
   \dim A\le1+2+1=4.
   \]
   The four printed generators are independent and commute, attaining equality.

   More generally, for a product of special unitary factors and \(r\) circle factors, the maximum commuting dimension is
   \[
   \sum_j(n_j-1)+r.
   \]

3. **M SAYS MORE.** It distinguishes periodic directions, a nonperiodic direction and the maximum commuting dimension. Its first displayed path assertion fails under the specified domain.
4. **UNCARRIED.** A literal equality between dimension and the total number of ways to move in a circle.

There are infinitely many distinct periodic directions. For example, conjugating a fixed nonzero spin generator by elements of \(SU(2)\) produces a continuum of periodic directions. The number 12 counts the size of a basis of periodic directions, while 4 counts the maximum size of a commuting independent family.

**S21 DIFFERENCE audit**

1. Correct concerning the nonperiodic example and commuting dimension. Its claim about the twelve closed paths overlooks the parameter-domain failure. It also misses the difference between a basis count and the total number of possible periodic directions.
2. Correct concerning the discrepancy between \(1,2,8\) and \(1,3,8\).

## N22 — MATHEMATICS

1. **WELL FORMED?** YES, using the usual Pauli matrices and standard group topology.
2. **TRUE.**

   Independently,
   \[
   \sigma_1=
   \begin{pmatrix}0&1\\1&0\end{pmatrix},
   \quad
   \sigma_2=
   \begin{pmatrix}0&-i\\i&0\end{pmatrix},
   \quad
   \sigma_3=
   \begin{pmatrix}1&0\\0&-1\end{pmatrix}.
   \]
   Both \(i\sigma_1\) and \(i\sigma_2\) are unitary, and
   \[
   \det(i\sigma_1)=\det(i\sigma_2)=i^2(-1)=1.
   \]
   Direct multiplication yields
   \[
   (i\sigma_1)(i\sigma_2)
   =\begin{pmatrix}-i&0\\0&i\end{pmatrix}
   =-i\sigma_3,
   \]
   \[
   (i\sigma_2)(i\sigma_1)
   =\begin{pmatrix}i&0\\0&-i\end{pmatrix}
   =i\sigma_3.
   \]
   The embedded \(3\times3\) matrices likewise fail to commute.

   The torus is commutative because every coordinate group is commutative.

   | Comparison | Document | Independent |
   |---|---|---|
   | \(\dim T^2\) | 2 | 2 |
   | \(\dim SU(2)\) | 3 | 3 |
   | \(\dim T^8\) | 8 | 8 |
   | \(\dim SU(3)\) | 8 | 8 |
   | \(\pi_1(T^8)\) | \(\mathbb Z^8\) | \(\mathbb Z^8\) |
   | \(\pi_1(SU(3))\) | Trivial | Trivial |

   The latter calculation can be independently confirmed from the fibration
   \[
   SU(2)\longrightarrow SU(3)\longrightarrow S^5,
   \]
   obtained by sending a matrix to its first column. The fibre is \(SU(2)\cong S^3\), and both \(S^3\) and \(S^5\) have trivial fundamental group. The homotopy exact sequence then gives trivial fundamental group for \(SU(3)\).

3. **M SAYS MORE.** S22 states that the behaviours need not agree. N22 proves specific algebraic and topological distinctions.
4. **UNCARRIED.** The unspecified “coupled” behaviour and the general “eight-component internal structure.”

The printed “None” is incorrect. The mathematics proves stronger and more specific statements than the sentence.

## N23a — DEFINITION

1. **WELL FORMED?** The torus product is well formed. The expression “Ride \(n\)” is ambiguous because the article numbers the rides 1, 2 and 3, whereas their dimensions are 1, 2 and 8. In particular, the third ride is assigned \(T^8\).
2. **TRUE?** Not applicable to the choice of torus model. The accompanying arithmetic is correct:
   \[
   1+2+8=11.
   \]
3. **M SAYS MORE.** The article describes circular directions. The definition assigns the full topology and commutative product structure of tori.
4. **UNCARRIED.** The measured cyclic property, the association of the other rides with specific attributes and the physical meaning of boarding and leaving a ride.

The inference from independent periodic directions to a torus is not automatic. N21c itself demonstrates that a noncommutative group can have a basis of periodic directions.

## N23b — MATHEMATICS

1. **WELL FORMED?** YES with movement interpreted as nonconstancy in the relevant component, as defined in N11a.
2. **FALSE as written.**

   **Counterexample class.** Every constant closed loop in a ride gives a constant closed path in the full product. It moves in no factor.

   **Smallest instance.** On the first ride,
   \[
   \gamma(t)=1\in U(1),\qquad0\le t\le1.
   \]
   Holding the other rides fixed gives
   \[
   t\longmapsto (1,(1,1),(1,\ldots,1)).
   \]
   Every component is constant. The assertion that every closed loop moves in that ride alone fails under the document's movement definition.

   The substantive product-independence result is valid. A nonconstant loop placed in one factor with the other factors fixed moves only in that factor.

   The assertion about the original \(H\)-identification and nonclosing lifts in \(G\) is also true. N9h shows the original identification is joint, and N11d gives the two-factor lower bound.

   The stronger intrinsic inference that no product presentation exists is false, as independently established under N9h.

3. **M SAYS MORE.** It makes a universal claim about every closed loop and compares it with a particular covering and identification.
4. **UNCARRIED.** The physical measurement of charge winding and the interpretation of the rides as physical attribute spaces.

### S23 — Extended DIFFERENCE audit

The numerical comparisons give:

| Construction | Document | Independent |
|---|---:|---:|
| Article's three proposed rides | \(1+2+8=11\) | 11 |
| Product of three circle coordinates | 3 | 3, assuming three genuine circle factors |
| Chosen group quotient | \(1+3+8=12\) | 12 |
| Spin dimension | 3 | 3 |
| Colour dimension | 8 | 8 |

The conclusion about the Lean expression depends on nondegenerate circle lengths and the actual Lean definitions. Those are unavailable. The theorem quoted for \(n=1,2,8\) likewise cannot be inspected.

The printed DIFFERENCE correctly identifies the arithmetic discrepancy and the distinctions proved in N22. It misses three matters:

- Independent periodic directions alone do not imply a torus.
- A constant loop moves in no ride.
- The original joint identification does not exclude the product diffeomorphism established under N9h.

---

# 10. Paths through all the coordinates

## N24a — DEFINITION

1. **WELL FORMED?** Partly. A topology on \(E\) is necessary to define continuity in the stated product. N1c leaves it unspecified.
2. **TRUE?** Not applicable.
3. **M SAYS LESS.** It specifies the proposed path domain and allows nonmonotone time projections. S24 asserts that all possible paths are taken and requests an extension of a formula.
4. **UNCARRIED.** “It also takes all possible paths”, the original three-dimensional formula, the operation extending it to four dimensions, and the operation extending it to sixteen.

For a conventional product topology, continuity of a path is equivalent to continuity of every component. The absence of a monotonicity restriction permits decreasing, increasing, constant and reversing time components. It establishes no sum or measure over such paths.

## N24b — MATHEMATICS

1. **WELL FORMED?** The product covering requires some topology on \(E\). Its proof works for any choice of topological space \(E\), with the product topology.
2. **FALSE as a complete item.**

   **The covering and lifting claims are true.** For an evenly covered neighbourhood \(V\subseteq G/H\),
   \[
   \pi^{-1}(V)=\bigsqcup_{j=1}^9V_j,
   \]
   whence
   \[
   (\operatorname{id}_E\times\pi)^{-1}(W\times V)
   =\bigsqcup_{j=1}^9(W\times V_j).
   \]
   The covering has exactly nine sheets.

   The lift is uniquely
   \[
   (\gamma_E,\widetilde\gamma_K)
   \]
   after choosing its starting representative. Closure is equivalent to equality of both component endpoints.

   **The final determination of which factors the path moves in is too strong.** N11c and N11d determine the necessary factors from a return. They do not determine all the factors traversed by a given lift.

   **Counterexample class.** For any return whose list of necessary factors omits a factor, insert a nonconstant closed excursion into an omitted factor. The return remains unchanged and the movement set changes.

   **Smallest instance.** Take a fixed event \(X_0\) and initial group element \(e\). The two paths
   \[
   \gamma_0(t)=(X_0,\pi(e))
   \]
   and
   \[
   \gamma_1(t)=
   (X_0,\pi(I_2,I_3,e^{2\pi it}))
   \]
   are closed and have return \(e\). The first moves in no internal factor. The second moves in the electric factor.

   **Nonidentity instance.** Begin with N11c's path for \(h_1\):
   \[
   \eta(t)=
   \left(
   \operatorname{diag}(e^{2\pi it/3},e^{-2\pi it/3}),
   \operatorname{diag}(e^{2\pi it/3},e^{2\pi it/3},e^{-4\pi it/3}),
   1
   \right).
   \]
   Its endpoint is \(h_1\), and it moves in spin and colour. Multiplying its electric component by \(e^{2\pi it}\) produces another path with endpoint \(h_1\) that moves in all three factors.

   Thus the distinction persists for a nonclosing lift.

3. **M SAYS MORE** concerning covering and lifting, and **less** concerning the claimed all-path physical operation. The overall comparison is **M SAYS SOMETHING ELSE**.
4. **UNCARRIED.** The contribution of a path, the sum over paths and the extension of the formula from three through four to sixteen dimensions.

The printed DIFFERENCE misses the necessary-versus-actual-motion distinction.

## N24c — POINTER

1. **WELL FORMED?** YES as a pointer to a named external document. Its referenced mathematics is unavailable.
2. **TRUE?** Not applicable. The claimed content of the premise-2 file cannot be checked.
3. **M SAYS LESS.** It directs the reader elsewhere for the operation explicitly requested in S24.
4. **UNCARRIED.** The initial formula, its dimensional extensions, path contributions, summation, limiting procedure and any equality between the finite construction and the continuous path domain.

The printed DIFFERENCE correctly recognizes the limited scope here. The phrase “a finite set of pairs” alone does not establish a construction of all continuous paths.

## N24d — NOT STATED ON FILE

1. **WELL FORMED?** Partly. A finite subset of \(G/H\) is mathematically meaningful. “Step table” and “Level 3” depend on the unavailable premise-2 file.
2. **OTHER ITEM STATES IT?** No supplied item provides a selected finite internal sampling set together with the step table needed for the referenced path construction.

N9e supplies nine representatives of one quotient point. These are nine elements of \(G\), not nine different points of \(G/H\). N11d enumerates elements of \(H\), all of which project to the same base point.

Any finite collection of the explicitly constructed path points can be formed mathematically, but the document specifies no such collection as the required Level 3 construction.

### S24 — Combined DIFFERENCE check

1. Correct under the event-manifold structure and the local meaning of internal coordinates.
2. Correct concerning the original factorwise identification. The stronger exclusion of product spaces fails by N9h.
3. Correct that an internal component is added to a path. The supplied mathematics contains no calculation of the requested formula extension.

The DIFFERENCE also misses the absence of a mathematical operation implementing the phrase “takes all possible paths.”

---

# 11. Cross-check of the eleven NOT STATED ON FILE entries

These are checked separately from the 57 numbered N-items. No external absence claim can be independently established from the message.

| §11 item | Well-formedness and internal check |
|---:|---|
| 1 | Well formed. No supplied item expressly assigns the topology, smooth structure or orientation to \(E\). N5b and N24a use missing structures. |
| 2 | Well formed with the stated restriction. No general event metric is supplied. For the quoted static form, the one-negative-direction statement additionally requires \(Cf\ne0\) and positive-definite \(h\). |
| 3 | The distinction between source documents and this draft is essential. N2b, N3a and N7 explicitly state the product as a MODEL PREMISE of this document. Its absence from the underlying source premises cannot be independently checked. |
| 4 | Well formed. The same set is assigned at every event. No item explicitly specifies event-independent metric parameters as a geometry premise. |
| 5 | Partly well formed. An angle between tangent directions, a metric on a product and a distance between points of separate spaces are different mathematical questions. N13 supplies an internal metric alone. |
| 6 | Well formed concerning the seven-space version of A2. No dimensions are assigned to four separate internal base spaces in the selected model. N18b supplies a three-dimensional complex coefficient space in one representation sector. |
| 7 | Partly well formed. N11 establishes necessary movement for the stated covering. It does not select the wave's trip domain or determine every actual movement. The standing-wave file is unavailable. |
| 8 | Well formed. No supplied item gives a metric on the full product or establishes the absence of mixed terms in such a metric. |
| 9 | Well formed. No N-item defines “encoded” in the general sense used in A2. |
| 10 | Well formed as the identification of missing response mathematics. S19's quoted mass relation does not supply that geometry. |
| 11 | The finite-subset component is well formed. The specific step-table meaning depends on the unavailable premise-2 file. No supplied item provides the requested pair of constructions. |

For the restricted static metric in item 2, the exact matrix calculation is
\[
\det
\begin{pmatrix}
-C^2f^2&0\\
0&h
\end{pmatrix}
=-C^2f^2\det h.
\]
When \(h\) is positive definite and \(Cf\ne0\), the matrix has one negative and three positive directions. At \(Cf=0\) it is degenerate. No numerical values are supplied.

---

# A. Hidden premises

These are the assumptions used by MATHEMATICS items beyond their stated hypotheses or the structures actually supplied in section 0.

| Item | Hidden or incompletely stated premise | Consequence |
|---|---|---|
| N3b | \(E\) has its conventional four-dimensional Euclidean manifold structure. | Required for dimension 16. |
| N5b | The event coordinates supply the conventional product-manifold structure. | Required for its application to the full event space. |
| N5b | Product charts form a sufficient atlas. | True mathematical fact. The claim that every chart is a product chart exceeds it. |
| N5c | The word “coordinates” means an ordinary manifold chart. | The proof excludes a global open Euclidean chart, not arbitrary labels. |
| N9h | Failure of the original subgroup to split implies failure of every possible quotient-space product presentation. | False implication. Explicit counterexample given above. |
| N11c | An element of \(U(1)\) must have determinant 1. | False intermediate assertion. Modulus one is sufficient for the proof. |
| N11e | The unspecified property checked on generators is preserved under multiplication. | Needed for the prose claim about checking generators. |
| N12 | The number of legs is a nonnegative integer and zero legs use the empty-product convention. | Needed for complete coverage of finite subdivisions. |
| N13b | The interval \(0\le t\le\theta\) represents nonnegative angular travel. | Necessary for the displayed length \(R\theta\). |
| N15b | \(\alpha>0\). | Necessary and sufficient for the displayed matrix to be positive definite. |
| N15b | The external page supplies the stated \(m,D\) and their generator-coordinate interpretation. | Needed to verify the specific metric and its mixed components. |
| N17c | The twisted function under discussion is nonzero. | Required to conclude failure of ordinary scalar descent in every individual case. |
| N17c | A twisted one-form is governed by the same descent and norm argument as a scalar. | The one-form requires its own transformation and metric argument. |
| N18b | Independent coefficient vectors yield independent copies of the representation as functions. | True here, with the additional proof given above. |
| N18b | These representation copies identify the physical flavours. | No such identification is established in the supplied mathematics. |
| N21b | A topology on the product is available. | Needed to speak of continuous paths. The endpoint implication works for every such topology. |
| N21c | The paths may be evaluated over the listed periods instead of section 0's interval. | The printed paths fail to be closed on their stipulated domain. |
| N23b | A closed loop is necessarily nonconstant. | False under section 0. |
| N24b | A topology on \(E\) and the product topology are available. | The covering result itself holds for arbitrary topological \(E\). |
| N24b | The necessary factors of a return are all actual factors of every lift with that return. | False. Closed excursions can be inserted. |

The named closed-subgroup, covering-space, simultaneous-diagonalization and manifold-dimension results are mathematical theorems. Their use introduces no additional physical premise.

---

# B. Generality and approximation

## B1. Results that genuinely hold in the general case

The following arguments have general mathematical scope beyond the displayed dimensions or group sizes.

- **N4b:** every nonzero real scale and every finite number of unaffected coordinates.
- **N5b:** arbitrary finite-dimensional manifolds, for its product-dimension theorem.
- **N5c:** every nonempty compact space against a proposed open Euclidean chart of positive dimension.
- **N6a:** every integer \(n\ge1\), including the zero-dimensional group \(SU(1)\).
- **N9e:** every subgroup acting by right translation.
- **N9f:** every finite subgroup acting freely by translations on a Lie group.
- **N11b:** the lifting statements for covering maps. Representative-independent returns here additionally use the commutativity of \(H\).
- **N11e:** every finite number of concatenated paths. The exponent three comes from the computed group structure.
- **N12:** every finite number of legs in every group, including the empty product.
- **N15a:** invariant-metric descent and its reduction to the stabilizer action. The count 56 is produced by this particular adjoint representation.
- **N16b:** arbitrary sets, target sets and equivalence-relation quotients.
- **N17c:** the scalar descent theorem for every nontrivial unitary character and every scalar function satisfying its transformation.
- **N24b:** every base topological space in the product-covering theorem.

## B2. Special cases presented or interpreted too generally

| Item | Generality finding |
|---|---|
| N3b, N5b | Four real coordinate functions on a bare set do not force manifold dimension four. |
| N5c, N16c | Absence of one global manifold chart does not exclude other global labels. Nine group representatives do not give nine real-angle tuples. |
| N9h | Nonproduct identification in the original coordinates does not exclude a product diffeomorphism. |
| N11c–N11d | Required movement is a lower bound on the movement of an individual path. |
| N11e | Generator checking works for the relevant composable property. It is not a theorem about arbitrary tests. |
| N13b | A positive length is proportional to absolute angular travel when signed parameters are admitted. |
| N15a | The 56 parameters classify metrics invariant under the given left \(G\)-action. They do not exhaust all metrics. |
| N15b | The rank-one matrix belongs to the metric family only in its positive-definite range. |
| N17c | The scalar proof does not establish the general twisted one-form conclusion. |
| N18b | The three-dimensional fixed space belongs to the specific representation \(u^n(S\otimes U)\) with \(n\equiv2\bmod3\). Other residue classes give zero. |
| N21b | Constant event projection does not require compactness and does not imply a closed internal path. |
| N21c | A basis of periodic directions, the set of all periodic directions and a commuting family of directions are three distinct quantities. |
| N23a | Circular directions alone do not establish torus topology. |
| N23b | Constant paths defeat the universal claim of movement. |
| N24a–N24c | A continuous path space, a finite set of states and a sum over paths are different constructions. The last two are unavailable here. |

The fixed group sizes \(2,3,1\), generator orders 3 and the selection of the event-coordinate count are part of the supplied setup. The resulting numbers \(8,9,10,12,13,16,55,56\) have been checked individually. The dimension results involving \(E\) carry the previously identified structural dependency.

## B3. Approximation audit

There is exactly one numbered item containing approximate numerical parameter estimates, **N15d**.

The two printed radius estimates use explicit approximation signs. They cannot be reproduced from the supplied data. They also cannot be used as full-precision inputs.

The hypothetical \(10\ \mathrm{meV}\) premise is not an observed anchor.

All group calculations, dimension counts, matrix identities, trigonometric values, angles, periods and inequalities checked in the MATHEMATICS items use exact mathematics. The errors identified above concern premises, domains, logical implications and object types. None is attributable to numerical rounding.

---

# C. Consistency

## C1. Contradictions and incompatible uses within the document

1. **N1c and §11.1 against the unconditional applications in N3b and N5b.** The event-space smooth structure is explicitly left unstated, while a definite manifold dimension is subsequently used.

2. **N9h against the actual quotient construction.** The valid nonproduct subgroup result is followed by a false conclusion excluding the product diffeomorphism constructed above.

3. **N11c against section 0's definition of \(U(1)\).** Unit modulus is the membership condition. The proof asserts determinant one for the electric factor.

4. **N16a against N16c.** The symbol \(\xi\) denotes a quotient point in one item and a group representative in the other. The distinction is material to the nine-label claim.

5. **N16a against an unrestricted reading of N17d.** Ordinary maps into one common value set do not, without additional structure, specify all the twisted fields and one-forms listed as alternatives.

6. **N17c against S17(d).** S17(d) explicitly assigns an invariant scalar \(F\). N17c's final statement includes that passage in a blanket assertion against quotient functions.

7. **N17c against its own theorem.** The theorem permits the zero function to be both twisted and invariant. The categorical final conclusion omits that case.

8. **N21c against section 0.** The path definition fixes the parameter domain \([0,1]\). The proof establishes returns at parameters outside that interval.

9. **N23a against the ride numbering in S23.** Ride 3 is the eight-dimensional ride. The phrase “Ride \(n\)” cannot simultaneously index the ride number and its dimension.

10. **N23b against the movement convention of N11a.** A constant loop is closed and moves in no factor.

11. **N24b against N11c–N11d's precise necessary-motion result.** The return determines the universally required factors, while additional factors can move on particular lifts.

12. **Section 11 item 3 against N2b, N3a and N7, if “no file” includes the supplied draft.** The draft expressly adopts the product as a model premise. The claim concerning absence from the underlying source documents remains externally unverified.

## C2. Items inconsistent with their own labels

| Item | Label issue |
|---|---|
| N2a | DEFINITION includes a documentary claim of supersession. |
| N3b | MATHEMATICS asserts an unconditional dimension without the required structure. |
| N5b | MATHEMATICS combines a valid general theorem with an unconditional application lacking its premises. |
| N9a | DEFINITION includes an equivalence-class assertion. That assertion is mathematically valid. |
| N9h | MATHEMATICS includes a false concluding inference. |
| N11c | MATHEMATICS has a true theorem with a false proof step. |
| N13a | DEFINITION includes a basis-expansion assertion. It follows from normalization and the dimensions already established. |
| N15b | MATHEMATICS omits the positivity condition on its matrix parameter. |
| N16c | DEFINITION includes a representative-count assertion that depends on the angle convention. |
| N17c | MATHEMATICS ends with an unsupported and partly false application to different field types. |
| N18b | MATHEMATICS reaches the copy interpretation without the necessary independence argument. |
| N21c | MATHEMATICS asserts closed paths that fail the document's explicit path definition. |
| N23a | DEFINITION includes a dimension assertion and a model interpretation of the prose. The arithmetic is correct. |
| N23b | MATHEMATICS excludes the permitted constant-loop case through its universal wording. |
| N24b | MATHEMATICS overstates the information determined by a return. |
| N24c | POINTER is a useful descriptive label, but is absent from the document's opening list of labels. |

## C3. Apparent conflicts that the mathematics resolves

- **Nine representatives and twelve dimensions** are consistent. The former is a fibre cardinality of the finite covering. The latter is a local manifold dimension.
- **Three metric lengths and 56 invariant-metric parameters** are consistent. The orthogonal product metrics form a three-parameter subfamily.
- **Twelve independent periodic directions and four independent commuting directions** are consistent once the actual periods are used. Linear independence does not require commutation.
- **Three complex coefficient dimensions and no additional flavour coordinates** are consistent as mathematical statements about a coefficient space and a wave domain. Their physical identification requires further mathematics.
- **The original linked identification and a product diffeomorphism** are consistent. The diffeomorphism changes the coordinates linking the factors.
- **Thirteen dimensions at a fixed place and sixteen dimensions with spatial coordinates included** are consistent under the specified conventional manifold interpretation. The separate historical \(4+9=13\) construction is a different dimension allocation.

---

# Verdict register

| Verdict | Items | Count |
|---|---|---:|
| TRUE | N4b, N5a, N5c, N6a, N9b, N9c, N9d, N9e, N9f, N9g, N9i, N11b, N11d, N11e, N12, N13b, N15a, N16b, N17b, N21b, N22 | 21 |
| FALSE | N3b, N5b, N9h, N15b, N17c, N21c, N23b, N24b | 8 |
| TRUE BUT THE PROOF HAS A GAP | N11c, N18b | 2 |
| Other labels, checked without truth verdicts | Definitions, model premises, NOT FIXED, NOT STATED ON FILE and pointer | 26 |

The two event-dimension verdicts concern the expressly unspecified structure of \(E\). The numerical results \(4+12=16\) and \(1+12=13\) are exact under the ordinary Euclidean product structure. The N15b verdict concerns the missing parameter restriction. Its stated metric calculation is valid for \(\alpha>0\).

**57 items checked — 21 TRUE, 8 FALSE, 2 TRUE BUT THE PROOF HAS A GAP, 26 other-labelled items.**