# Mathematical audit of The Geometry, version 0.2

**68 numbered items checked.** Of the 35 labelled MATHEMATICS, I find 30 TRUE, 4 FALSE, and 1 TRUE BUT THE PROOF HAS A GAP.

The four false items, taking their statements exactly as written, are **N11d, N15a, N18b and N26b**. N3b has a missing step.

Several distinctions matter for interpreting those findings.

- N11d's classification of the nine returns is correct. Its additional assertion about multiplying a lift by a loop is too general.
- N15a's classification of invariant inner products and its count of 56 parameters are correct. Its opening identification of a quadratic form with length is false.
- N18b's three independent copies and 18 complex amplitudes are correct. The displayed map from the complex tensor product is not well defined.
- N26b's three representative-independent subspaces are correct. Its assertion about individual spin directions has exceptions.

I used only the supplied message. I did not access any files. The two other mathematics documents, the site pages, the message files, the register, the ledger, the earlier checks and the proof-process documents were unavailable. Their contents, provenance and completeness cannot be independently verified.

## Preliminary premise and law audit

The following table identifies what carries the calculations in this check.

| Premise | Status | Reference and dependence |
|---|---|---|
| Events form the set \(\mathbb R\times\mathbb R^3\) | MODEL PREMISE | N1a. Used for event coordinates and products. |
| The four event coordinates form a global smooth chart | Conditional premise | N3b. Required for the specified event dimension and topology. |
| The internal space is the stated quotient \(G/H\) | MODEL PREMISE | N2b, N3a, N7 and section 0. |
| The internal space stands over events as a product | MODEL PREMISE | N2b, N3a, N7. |
| The specified matrices, groups and quotient relation | DEFINITION | Section 0 and N9a. Their asserted properties are checked below. |
| The selected metric forms | DEFINITION or conditional choice | N13a, N15a, N15b. The Geometry's choice remains unfixed. |
| The wave type, representation and return transformation | Conditional mathematical hypotheses | N16–N18. No unique wave type follows from the Geometry. |
| The author's answers and descriptions | HINT | S3, S24 and section 12, with the supplied message identifiers. They do not prove a mathematical statement. |

### Law list

| Statement encountered | Status in this check |
|---|---|
| The free wave law mentioned under S1, S15, S16 and section 11 | UNTRACED as a physical premise. Its derivation is unavailable. No mathematical verdict below uses it. |
| The return transformation prescribed for twisted waves | A conditional mathematical hypothesis. The consequences are checked in N17. Its selection as a physical requirement is not derived here. |
| The representation and charge–winding identification | The representation is a stated mathematical hypothesis in N18b. The physical identification is not derived here. |
| The response laws mentioned in S18 and S19 | UNTRACED. No equations for those responses are supplied. |
| The inertia relation quoted in S19 and N27f | UNTRACED as a physical premise. It is excluded from the calculations in the document. |
| The sum over paths and what a path contributes | External definitions unavailable. No result about that sum is established in this document. |

The mathematical theorems invoked below are mathematical inputs. No additional physical law is used in this audit.

## Counting and numerical checks

The document's previous-version counts satisfy

\[
21+8+2=31,\qquad
31+7+3+16=57,\qquad
114+11=125.
\]

The eight listed false items and two listed proof-gap items in the version 0.1 summary have the stated counts. The earlier verdicts themselves cannot be checked without the earlier documents.

My independent count for version 0.2 is

| Label | Count |
|---|---:|
| MATHEMATICS | 35 |
| DEFINITION, including DEFINITIONS | 17 |
| MODEL PREMISE | 6 |
| NOT FIXED | 4 |
| NOT STATED ON FILE | 6 |
| **Total** | **68** |

S8, S10, S14 and S19 share mathematics with other sentences. They introduce no additional numbered N-items.

In the blocks below, **—** in the truth field means the item does not carry the MATHEMATICS label. I still check mathematical assertions embedded in those items.

For the six NOT STATED ON FILE items, I apply the narrower check requested in the question.

---

# Section 0 — Setting and symbols

The basic group calculations are

\[
\zeta=-\frac12+\frac{\sqrt3}{2}i,\qquad
\zeta^2=-\frac12-\frac{\sqrt3}{2}i,
\]

\[
\zeta^3=1,\qquad
\zeta^{-1}=\zeta^2,\qquad
\zeta^{-2}=\zeta,\qquad
1+\zeta+\zeta^2=0.
\]

All agree with the document.

For every integer \(k\),

\[
\zeta^k=1
\iff \exp(2\pi ik/3)=1
\iff k\in3\mathbb Z.
\]

This includes negative integers and zero.

The notation for the event belongs to two different ordered products. The correspondence is

\[
(t,(x,y,z))\longmapsto(x,y,z,ct).
\]

The permutation of coordinates is harmless. The scaling is invertible exactly when \(c\ne0\).

Section 0 uses forward references for topology, smooth structure and tangent spaces. These are resolvable within the document. The event topology remains conditional on N3b.

---

# Section 1 — A1 and A2

### N1a — MODEL PREMISE

1. **WELL FORMED?** YES. The set and the four coordinate projections are defined.
2. **TRUE?** — The count is \(1+3=4\).
3. **AGREES.** S1's interpretation of the symbol as a count of coordinates is the supplied interpretation. The DIFFERENCE line correctly separates additional geometric structure.
4. **UNCARRIED.** Any metric, signature, topology, orientation or physical meaning beyond the stipulated coordinate roles.

### N1b — DEFINITION

1. **WELL FORMED?** The functions \(t,x,y,z\) are defined. The alternative \(s\) depends on the later definition of \(c\). Its use as a replacement coordinate requires \(c\ne0\).
2. **TRUE?** — The definition of \(s=ct\) is mathematically meaningful for every real \(c\).
3. **M SAYS MORE.** N1b specifies the coordinate functions and introduces the scaled clock coordinate. The DIFFERENCE line misses the nonzero condition for interchangeable coordinates.
4. **UNCARRIED.** Physical identification of a particular clock and spatial measurement procedure.

### N1c — NOT STATED ON FILE

1. **WELL FORMED?** YES. The missing structures are identifiable.
2. **INTERNAL CHECK.** N3b explicitly supplies a conditional topology and smooth structure. Section 11 gives a conditional static metric. No item supplies an unconditional general event metric or a chosen orientation.
3. **SCOPE.** The absence claim concerns the underlying source premises. The present document itself states the chart premise.
4. **FINDING.** The distinction between a structure available for calculation and one fixed by the source is necessary. No unconditional source choice is established here.

### N2a — DEFINITION

1. **WELL FORMED?** The seven formal names are supplied. The individual spaces \(K_a\) have no mathematical construction. The plus sign is expressly denied the meaning of a usual mathematical operation.
2. **TRUE?** — The seven labels are \(Q,S,C,F,I,G,E\). Count \(7\), agreeing with the document.
3. **M SAYS LESS.** The naming of spaces does not define encoding. DIFFERENCE (1), (4) and (5) identify this correctly.
4. **UNCARRIED.** “Each attribute is encoded,” beyond assigning each attribute a space name. The dimensions, maps and structure of those spaces are unspecified.

### N2b — MODEL PREMISE

1. **WELL FORMED?** YES. The product is a defined set.
2. **TRUE?** — The product and quotient are chosen premises.
3. **M SAYS SOMETHING ELSE.** S2 names seven separate spaces. N2b specifies a single quotient above each event. DIFFERENCE (1)–(5) correctly identifies the principal change.
4. **UNCARRIED.** The seven separate encodings, the representation of each listed attribute, and the meaning of encoding itself.

**Additional findings on the S2 DIFFERENCE lines**

- (1) The count \(12\) is correct, conditional on the group and quotient calculations.
- (2) The revised distinction between the quotient action and the bare manifold is correct. The final claim about having no three separate spaces requires the qualification about formation from the original factors and their action. N9h(c) expressly constructs a three-factor manifold.
- (3) The assertion that other windings have no copies holds for the particular representations of N18b. It does not exclude all scalar waves at other windings.
- (4) The existence of metrics is proved. Selection of one metric is absent.
- (5) The representation numbers and their physical interpretation require further structure. N18b proves specific transformation properties, without defining the general meaning of encoding.

---

# Section 2 — The decision of 18 December

### N3a — MODEL PREMISE

1. **WELL FORMED?** YES.
2. **TRUE?** — The Cartesian product consists of the stated pairs.
3. **M SAYS MORE.** The option names dimensions and roles. N3a chooses a specific quotient and Cartesian product. The DIFFERENCE line recognizes the additional quotient choice.
4. **UNCARRIED.** The assignment of flavour and inertia to particular mathematical mechanisms, and any selection of metric or wave type.

The author's supplied answer is **HINT, msg_2159, “1.”** The detailed mathematics comes from the stated interpretation of the option.

### N3b — MATHEMATICS

1. **WELL FORMED?** YES, with the explicitly stated chart premise. The subsequent alternative-structure argument needs a more specific choice of bijection when \(d=4\).
2. **TRUE BUT THE PROOF HAS A GAP.** The principal dimension statement is proved. The final claim about choosing structures in which the four coordinates cease to be a chart has a missing step for \(d=4\).
3. **M SAYS MORE.** N3b identifies the additional chart premise and describes alternative smooth structures. The DIFFERENCE line correctly identifies the dimensional interpretation. It misses the exceptional argument required at \(d=4\).
4. **UNCARRIED.** The physical assignment of the internal directions and the choice of their metric.

**Recalculation**

\[
\dim E=4,\qquad
\dim G/H=12,\qquad
\dim(E\times G/H)=4+12=16.
\]

With a transported \(d\)-dimensional structure,

\[
\dim(E\times G/H)=d+12.
\]

Both formulas agree with the document.

For \(d\ne4\), the four-coordinate map cannot be a manifold chart of dimension \(d\).

For \(d=4\), cardinality alone does not establish that the existing coordinate map ceases to be a chart.

**Instance of the missing step.** Take the ordinary coordinate bijection as \(b\). Transporting the ordinary smooth structure by this bijection leaves the four coordinates a chart.

The existential assertion can be proved. Compose that bijection with a permutation of \(\mathbb R^4\) exchanging two distinct points and fixing every other point. This permutation is discontinuous in the ordinary topology. In the transported structure, the original coordinates then fail even to be continuous.

Thus the existence claim is true for every \(d\ge1\). An arbitrary bijection does not give the claimed failure at \(d=4\).

---

# Section 3 — Events and number of arguments

### N4a — DEFINITION

1. **WELL FORMED?** The algebraic expression is defined by the forward reference to N4c. Its length unit requires \(c\) to have units of length per time and \(t\) to have units of time.
2. **TRUE?** — The dimensional calculation is \([ct]=(L/T)T=L\).
3. **AGREES.** The DIFFERENCE line correctly identifies the missing choice of clock. The choice of metres also presupposes a unit convention.
4. **UNCARRIED.** Which clock supplies the reading and how its scale is fixed.

### N4b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The inverse is correct for every real \(c\ne0\). The excluded zero case is correctly identified.
3. **M SAYS MORE.** The extension to negative \(c\) and the zero-case conclusion are additional mathematical results. The DIFFERENCE line omits this extension.
4. **UNCARRIED.** The physical value and identification of the speed.

For \(F_c(x,y,z,t)=(x,y,z,ct)\),

\[
F_{1/c}F_c=F_cF_{1/c}=I_4
\]

when \(c\ne0\). Its determinant is \(c\).

For \(c=0\), every pair of events with equal spatial coordinates and unequal times has the same image.

**Instance.** The times \(0\) and \(1\) at the spatial origin both give \((0,0,0,0)\).

### N4c — DEFINITION

1. **WELL FORMED?** The identification \(c=C\) is formal. The referenced A6 is unavailable, so its numerical value, sign and operational definition cannot be verified.
2. **TRUE?** —
3. **M SAYS LESS.** S4 describes the speed as the speed of light and supplies its purpose. N4c identifies a symbol through an external premise.
4. **UNCARRIED.** The numerical speed, its measurement and its physical interpretation.

### N5a — MATHEMATICS

1. **WELL FORMED?** YES, through N6a and N9f.
2. **TRUE.**
3. **M SAYS LESS.** It establishes the internal dimension alone. S5 also describes the event and the two argument counts. The DIFFERENCE line addresses the broader count.
4. **UNCARRIED.** The wave interpretation and the measurement units.

\[
1+(2^2-1)+(3^2-1)=1+3+8=12.
\]

A finite free quotient preserves this local dimension. Document \(12\), recomputation \(12\).

### N5b — MATHEMATICS

1. **WELL FORMED?** YES under the ordinary convention of fixed-dimensional manifolds without boundary used in the proof.
2. **TRUE.** Product charts cover the product, and their transition functions are smooth. The v0.2 correction concerning nonproduct charts is correct.
3. **AGREES.** The two argument counts agree, subject to the event chart premise. The DIFFERENCE line correctly distinguishes the two meanings of 13D.
4. **UNCARRIED.** A particular wave and its dependence on those arguments.

Generally, if \(\dim A=p\) and \(\dim B=q\), product charts take values in open subsets of \(\mathbb R^{p+q}\).

The displayed nonproduct chart has matrix

\[
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad \det=1,
\]

and inverse \((u,v)\mapsto(u-v,v)\). Its first component depends on both input coordinates.

| Quantity | Document | Recomputed |
|---|---:|---:|
| Event and internal space | \(4+12=16\) | \(16\) |
| Fixed place, time and internal space | \(1+12=13\) | \(13\) |
| Earlier alternative count quoted | \(4+9=13\) | \(13\) |

The two 13-dimensional counts describe different settings.

### N5c — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Both the compactness proof and the stronger invariance-of-domain proof are valid.
3. **M SAYS MORE.** The first DIFFERENCE line correctly restricts charts to parts of the quotient. It does not explicitly distinguish continuous injection from arbitrary set-theoretic labelling.
4. **UNCARRIED.** Any particular global coordinate system for the wave.

A continuous injection into \(\mathbb R^{12}\) would be open by invariance of domain applied to each chart. Its image would be nonempty, compact and open. No such subset exists.

The cardinality assertion also holds. A nonempty chart gives a lower bound of continuum cardinality, and the quotient of the finite-dimensional matrix group gives the matching upper bound.

Document \(9\) representatives, recomputation \(9\).

### N6a — MATHEMATICS

1. **WELL FORMED?** YES. Standard matrix notation and the quoted closed-subgroup theorem suffice.
2. **TRUE.** The Lie algebra computation and the second-column argument are correct.
3. **M SAYS LESS.** The complex amplitude column is omitted, as the DIFFERENCE line acknowledges. N6a also establishes the general formula for \(SU(n)\).
4. **UNCARRIED.** “1 per winding,” “2 per fixed right index,” and “3 in a triplet” as statements about selected wave amplitudes.

For general \(n\ge1\),

\[
n+2\frac{n(n-1)}2=n^2,
\qquad
\dim SU(n)=n^2-1.
\]

The trace functional is nonzero on the skew-Hermitian matrices, for example on \(iE_{11}\). Its kernel therefore removes exactly one real dimension.

| Quantity | Document | Recomputed |
|---|---:|---:|
| \(SU(1)\) | General formula | \(0\) |
| \(SU(2)\) | \(3\) | \(4-1=3\) |
| \(SU(3)\) | \(8\) | \(9-1=8\) |
| Diagonal part of \(\mathfrak{su}(3)\) | \(2\) | \(3-1=2\) |
| Off-diagonal part | \(6\) | \(2\binom32=6\) |
| \(U(1)\) | \(1\) | \(1\) |

For the second check,

\[
A=
\begin{pmatrix}a&-\bar b\\b&\bar a\end{pmatrix}
\]

has mutually orthogonal unit columns when \(|a|^2+|b|^2=1\), and

\[
\det A=|a|^2+|b|^2=1.
\]

The inverse reads off the first column. Both maps are smooth, so the result is stronger than a bijection.

The amplitude counts \(1,2,3\) agree with the dimensions of the respective defining complex representations. Their selection as the stated harmonics needs the wave hypotheses.

---

# Section 4 — The internal space

### N7 — MODEL PREMISE

1. **WELL FORMED?** YES.
2. **TRUE?** —
3. **M SAYS SOMETHING ELSE.** N7 specifies the product structure. S7 also specifies a profile. The three DIFFERENCE points correctly identify the notation, omitted profile and metric question.
4. **UNCARRIED.** The existence and nature of the matter profile, and whether its metric is independent of the event.

S8 shares the following calculations with S9 and S11. Its statements are checked through those items.

### N9a — DEFINITION

1. **WELL FORMED?** YES.
2. **TRUE?** — Its embedded equivalence-relation proof is correct. Identity, inverse and multiplication in \(H\) establish the three required properties.
3. **M SAYS LESS.** It defines the identification. It leaves the assertions about the generators and dimensions to subsequent items.
4. **UNCARRIED.** The physical interpretation of the three factors.

### N9b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.**
3. **M SAYS LESS.** It verifies membership of the generators. The remaining claims of S9 require subsequent items.
4. **UNCARRIED.** The choice of these particular returns as the physical ones.

Writing \(\Delta=\operatorname{diag}(\zeta,\zeta^{-1})\),

\[
\Delta^\dagger\Delta=I_2,\qquad
\det\Delta=\zeta\zeta^{-1}=1,
\]

\[
(\zeta I_3)^\dagger(\zeta I_3)=I_3,\qquad
\det(\zeta I_3)=\zeta^3=1.
\]

The electric entries have modulus \(1\). All printed membership calculations agree.

### N9c — MATHEMATICS

1. **WELL FORMED?** YES, including negative and zero exponents.
2. **TRUE.**
3. **AGREES.** The formula also proves exactly which residues the factors record. The DIFFERENCE line correctly describes the colour residue.
4. **UNCARRIED.** Any significance of a return beyond the group operation.

Direct multiplication gives

\[
h_1h_2=h_2h_1=(\Delta,\zeta^2I_3,\zeta),
\]

\[
h_1^2=(\Delta^2,\zeta^2I_3,1),\qquad
h_2^2=(I_2,\zeta^2I_3,\zeta^2),
\]

\[
h_1^3=h_2^3=e.
\]

For arbitrary integers,

\[
h_1^ah_2^b=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
\]

Every formula agrees.

### N9d — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The argument needs the two generators to commute. N9c supplies this, even though \(G\) itself is noncommutative.
3. **M SAYS MORE.** It obtains the abstract group isomorphism in addition to the nine endpoints.
4. **UNCARRIED.** None of the mathematical group claims.

The kernel of the exponent map from \(\mathbb Z^2\) is exactly \(3\mathbb Z^2\), by its spin and electric components.

Consequently,

\[
H\cong(\mathbb Z/3\mathbb Z)^2,\qquad |H|=3^2=9.
\]

The complete calculation of its nine elements is given below with N11d.

### N9e — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Cancellation gives freeness, and each orbit has nine elements.
3. **AGREES.** Path-connectedness, proved in N9g, additionally ensures that the representatives can all occur as endpoints of paths from a chosen representative.
4. **UNCARRIED.** None.

\[
gh=gh'\iff h=h'.
\]

Document \(9\), recomputation \(9\).

### N9f — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The neighbourhood, disjointness, openness and smooth quotient arguments are valid, using the cited standard quotient theorem.
3. **M SAYS MORE.** It proves the exact covering structure and local diffeomorphism in addition to dimension and smoothness.
4. **UNCARRIED.** No mathematical clause concerning the covering remains unsupported.

The disjointness calculation is

\[
guh=gu'h'
\implies u'^{-1}u=h'h^{-1}\in U^{-1}U\cap H=\{e\}.
\]

Thus \(h=h'\) and \(u=u'\).

The covering neighbourhood has precisely

\[
|H|=9
\]

disjoint sheets, each diffeomorphic locally to the base.

\[
\dim G/H=3+8+1=12.
\]

Both counts agree.

The chosen \(U\) can be shrunk into an ordinary coordinate neighbourhood. In local coordinates the transitions are the coordinate expressions of right multiplication, which establishes their smoothness.

### N9g — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Compactness and path-connectedness both follow.
3. **M SAYS MORE.** The S9 and S10 DIFFERENCE lines correctly identify the stronger path-connectedness conclusion.
4. **UNCARRIED.** None.

If \(\sum_j\theta_j=2\pi m\), replace \(\theta_1\) by \(\theta_1-2\pi m\). The eigenvalues are unchanged, and the new angle sum is zero.

The path has determinant

\[
\exp\left(it\sum_j\theta_j\right)=1
\]

for every \(t\in[0,1]\).

This proof holds for all \(n\ge1\).

### N9h — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The nonproduct subgroup result, the equivariant obstruction and the explicit bare-manifold diffeomorphism are all correct.
3. **M SAYS MORE.** The revised DIFFERENCE lines correctly distinguish formation from the three original factors, equivariance, and bare-manifold structure.
4. **UNCARRIED.** No additional mathematical assertion about the quotient decomposition is needed.

**Independent check of the nonproduct result**

The projections of \(H\) have orders \(3,3,3\). Their direct product has order

\[
3\cdot3\cdot3=27,
\]

whereas \(H\) has order \(9\). Equality is excluded.

The stabilizer proof in (b) is valid. The stabilizer of a point in the target product must itself be a product of conjugate subgroups. The source stabilizer is \(H\).

**Independent check of the diffeomorphism**

The two relevant identities are

\[
\begin{aligned}
\operatorname{diag}(\Delta,1)
\operatorname{diag}(1,\Delta^{-1})
&=\operatorname{diag}(\zeta,\zeta^{-2},\zeta)\\
&=\zeta I_3,
\end{aligned}
\]

and

\[
\Theta(\zeta u)
=\operatorname{diag}(\zeta^{-1}u^{-1},
\zeta^{-1}u^{-1},\zeta^2u^2)
=\zeta^{-1}\Theta(u).
\]

The determinants of both matrices defining \(\Lambda(S)\) are \(1\), and

\[
\det\Theta(u)=u^{-1}u^{-1}u^2=1.
\]

For all residues \(a,b\),

\[
\Lambda(S\Delta^a)=\zeta^a\Lambda(S),
\quad
\Theta(\zeta^bu)=\zeta^{-b}\Theta(u).
\]

Consequently, the transformed middle component is

\[
\zeta^{a+b}U\,
\zeta^{-a}\Lambda(S)^{-1}
\zeta^{-b}\Theta(u)
=U\Lambda(S)^{-1}\Theta(u).
\]

The other two components are unchanged because

\[
S\Delta^a\langle\Delta\rangle=S\langle\Delta\rangle,
\qquad(\zeta^bu)^3=u^3.
\]

For the inverse, changing choices contributes exactly \(\zeta^{a+b}\) to its middle component. Both compositions cancel in the printed order, without commuting \(\Lambda\) past \(\Theta\).

Smooth local choices exist for both finite coverings.

The constructed diffeomorphism is valid.

### N9i — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The action is well defined and transitive. The nonnormality calculation is correct.
3. **M SAYS MORE.** The S9 DIFFERENCE line covers the additional results. The S10 DIFFERENCE line misses the nonnormality conclusion.
4. **UNCARRIED.** None of the stated action claims.

With

\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\]

one has

\[
J^\dagger J=I_2,\qquad\det J=1,\qquad
J\Delta J^{-1}=\Delta^{-1}.
\]

The conjugate of \(h_1\) has exponent requirements \(a=2,\ b=0\) modulo \(3\). Its colour component would have to be \(\zeta^2I_3\), whereas it is \(\zeta I_3\).

These differ because \(\zeta^2\ne\zeta\).

**Shared S8 and S10 findings**

- S8's \(3+8+1=12\) is correct. Finiteness and freeness establish dimension preservation.
- Its two linked generator descriptions are correct.
- S10's nine distinct free translations, compactness, connectedness, smoothness and surviving left translations are proved.
- S10's mathematics also proves transitivity, path-connectedness and nonnormality.

---

# Section 5 — Closed paths and returns

### N11a — DEFINITIONS

1. **WELL FORMED?** YES. The lift and independence of representative are supplied by N11b.
2. **TRUE?** —
3. **M SAYS LESS.** It defines movement and return. The possible endpoints and products require the remaining items.
4. **UNCARRIED.** Temporal periods, wave-return requirements and consequences of repetition.

### N11b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** All four parts follow from covering-space lifting and commutativity of \(H\).
3. **M SAYS MORE.** It establishes uniqueness and independence of representative. The DIFFERENCE line does not explicitly enumerate these additional results.
4. **UNCARRIED.** A temporal period and any physical restriction on allowed paths.

For another representative \(gh'\), the lifted endpoint is

\[
ghh'=gh'h.
\]

Thus its return remains \(h\).

More generally, without commutativity the new return would be \(h'^{-1}hh'\). Here that expression equals \(h\).

Each factor is multiplied by a fixed invertible matrix, preserving constancy in both directions.

### N11c — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The v0.2 determinant correction is correct. The necessity and existence arguments apply to every integer pair \(a,b\).
3. **M SAYS MORE.** The DIFFERENCE line correctly distinguishes existence from necessity.
4. **UNCARRIED.** The assertion that these trips determine temporal behaviour.

Set

\[
r_S=a\bmod3,\qquad r_C=(a+b)\bmod3,\qquad r_U=b\bmod3.
\]

For the printed path,

\[
\det\gamma_S(t)
=e^{2\pi ir_St/3}e^{-2\pi ir_St/3}=1,
\]

\[
\det\gamma_C(t)
=e^{2\pi ir_Ct/3}e^{2\pi ir_Ct/3}
e^{-4\pi ir_Ct/3}=1.
\]

The electric determinant is

\[
\det\gamma_U(t)=e^{2\pi ir_Ut/3},
\]

which has modulus \(1\) and can differ from \(1\).

The endpoint calculation gives

\[
e^{-4\pi ir_C/3}
=e^{2\pi ir_C/3}e^{-2\pi ir_C}
=\zeta^{r_C}.
\]

The constant factors are exactly the factors whose residues vanish.

All four printed examples agree with the following complete enumeration.

### N11d — MATHEMATICS

1. **WELL FORMED?** The movement classification is well formed. The additional loop multiplication lacks conditions on its starting point and on the original factor.
2. **FALSE.** The classification is true. The unrestricted assertion that multiplication by a nonconstant closed loop leaves the return unchanged and adds that factor is false.
3. **M SAYS MORE.** The DIFFERENCE line correctly reports the necessary factors. It misses the conditions needed for the added-loop assertion.
4. **UNCARRIED.** No common temporal period follows from these results.

**Complete nine-element recomputation**

The entries in the three middle columns are the exponents of \(\Delta,\zeta I_3,\zeta\), reduced modulo \(3\).

| \(a\) | \(b\) | Spin | Colour | Electric | Factors required |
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

The printed classification gives \(2+2+2+2=8\) nonidentity elements. My recomputation gives exactly those eight.

In particular,

\[
h_1h_2^{-1}=h_1h_2^2=(\Delta,I_3,\zeta^2),
\]

\[
h_1h_2=(\Delta,\zeta^2I_3,\zeta).
\]

**Counterexample class 1 — Cancellation**

For any nonconstant loop \(L(t)\) based at the identity in a factor, the nonconstant loop \(L(t)^{-1}\) cancels it pointwise.

**Smallest concrete instance.** In the electric factor,

\[
L(t)=e^{2\pi it},\qquad K(t)=e^{-2\pi it}.
\]

Both are nonconstant closed loops, yet

\[
L(t)K(t)=1
\]

for all \(t\). The multiplication removes movement.

This counterexample also works alongside a lift with return \(h_1\), whose electric component can be chosen to be \(L(t)\).

**Counterexample class 2 — Changed basepoint**

A closed loop based at a factor element \(k\) need not be based at the identity. Right multiplication of a lift by that loop changes the endpoint displacement to \(k^{-1}hk\), which need not belong to \(H\).

**Instance.** Use the spin matrix \(J=i\sigma_2\) from N9i, a nonconstant spin loop based at \(J\), and a lift ending at \(h_1\). The new displacement has spin component \(\Delta^{-1}\) and colour component \(\zeta I_3\). N9i proves that this element is outside \(H\).

The stronger valid conclusion is that **every unused factor can be added** by multiplying that constant factor by a nonconstant identity-based loop. Every required factor remains required.

### N11e — MATHEMATICS

1. **WELL FORMED?** The return statements are defined. The generator-test paragraph omits the codomain of \(F\). Its scalar products require a compatible \(U(1)\) action, as supplied for complex-valued functions in N17a.
2. **TRUE** for the stated return mathematics and the scalar transformation test in its supplied context.
3. **M SAYS MORE.** The general order and transformation results are additional. The DIFFERENCE line correctly limits the generator claim to tests preserved under composition.
4. **UNCARRIED.** Any unrestricted claim that every possible test follows from testing generators. A temporal period is also absent.

The lift of the second path from \(gk_1\) ends at

\[
(gk_1)k_2=g(k_1k_2).
\]

For every nonnegative integer \(m\),

\[
(h_1^ah_2^b)^m=h_1^{am}h_2^{bm}.
\]

For nonidentity \(k\),

\[
k^m=e\iff3\mid m.
\]

This includes \(m=0\), with the empty repetition giving the constant loop. Negative powers also satisfy the algebraic formula, although a negative repetition needs a reversal convention.

For the scalar test,

\[
F(gkh_i)=\chi(h_i)\chi(k)F(g)=\chi(kh_i)F(g).
\]

Every element of \(H\) is a product of zero or more positive generator factors, because \(h_i^{-1}=h_i^2\). The induction is valid.

The assertion that repeating a path adds no coordinate follows from the fixed path domain, independently of the return calculation.

### N12 — MATHEMATICS

1. **WELL FORMED?** YES, including \(m=0\).
2. **TRUE.** The ordered telescoping product is valid for every finite number of legs.
3. **AGREES.** The printed DIFFERENCE statement is correct for the main assertion. The item additionally treats the empty product and the significance of order.
4. **UNCARRIED.** None of the mathematical endpoint assertion.

For arbitrary \(m\ge1\),

\[
\prod_{k=1}^{m}(g_{k-1}^{-1}g_k)
=g_0^{-1}g_m
=g^{-1}gh=h.
\]

At \(m=0\), both sides equal \(e\).

Order matters in general. With two legs, take

\[
d_1=k,\qquad d_2=k^{-1}h_1,
\]

where \(k\) is the element used in N9i. Then

\[
d_1d_2=h_1,\qquad d_2d_1=k^{-1}h_1k\notin H.
\]

The order claim does not mean that every pair of particular legs fails to commute.

---

# Section 6 — The metric

### N13a — DEFINITION

1. **WELL FORMED?** YES with the supplied normalized bases and positive lengths. The Pauli and Gell-Mann names invoke their conventional matrices.
2. **TRUE?** — The embedded basis and positivity assertions are true.
3. **M SAYS SOMETHING ELSE** for the literal scope of S14's normalization. N13a normalizes spin and colour by the trace convention and takes the electric generator to be \(i\). The shared DIFFERENCE line misses this distinction.
4. **UNCARRIED.** The meaning of applying the same trace normalization to the electric defining representation, and the external derivation of the stated electric convention.

For the Hermitian traceless matrices,

\[
2\operatorname{tr}(AB)
\]

is real and positive definite on the diagonal \(A=B\ne0\).

The basis counts are \(3\) and \(8\).

For the Pauli and Gell-Mann conventions,

\[
2\operatorname{tr}\left(\frac{\sigma_j}{2}
\frac{\sigma_k}{2}\right)=\delta_{jk},
\]

\[
2\operatorname{tr}\left(\frac{\lambda_a}{2}
\frac{\lambda_b}{2}\right)=\delta_{ab}.
\]

For the electric Hermitian generator \(T=1\),

\[
2\operatorname{tr}(T^2)=2.
\]

The value is \(2\), whereas the trace normalization in S14 would give \(1\). A trace-normalized one-dimensional Hermitian generator has magnitude \(1/\sqrt2\).

The convention used by N13a is internally coherent. S14's wording leaves its electric normalization ambiguous.

### N13b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** All four parts follow from the specified quadratic form.
3. **M SAYS MORE.** It proves basis independence, speed, invariance and quotient descent. The shared DIFFERENCE line does not enumerate all these consequences.
4. **UNCARRIED.** Selection of the metric and its three length parameters.

For spin,

\[
\operatorname{tr}(Y_S^2)
=-\frac12\sum_j s_j^2,
\]

and for colour,

\[
\operatorname{tr}(Y_C^2)
=-\frac12\sum_a c_a^2.
\]

Thus the printed factors \(-2\) are correct.

For \(q(t)=g\exp(tY)\),

\[
q(t)^{-1}\dot q(t)=Y.
\]

Consequently,

\[
\|\dot q(t)\|=\sqrt{B(Y,Y)}.
\]

The three normalized generator lengths are respectively

\[
R_S|\theta|,\qquad R_C|\theta|,\qquad R_E|\theta|.
\]

The signed-angle correction is correct.

Right multiplication transforms a left-translated tangent vector by conjugation. Cyclicity of trace gives

\[
\operatorname{tr}((k^{-1}Yk)^2)=\operatorname{tr}(Y^2).
\]

This proves preservation of tangent-vector and curve lengths on the nine-sheeted covering.

It does not establish equality of arbitrary endpoint distances between \(G\) and \(G/H\).

### N15a — MATHEMATICS

1. **WELL FORMED?** The inner product, rotation and block decomposition are defined. The opening use of \(B'(g^{-1}v,g^{-1}v)\) as a length conflicts with N13a and N13b.
2. **FALSE** as written. The opening length assertion fails. The invariant-inner-product classification and parameter count are true.
3. **AGREES** on the classification and count. The shared DIFFERENCE line misses the length versus squared-length discrepancy.
4. **UNCARRIED.** No selection of a particular invariant metric follows from the classification.

**Counterexample class**

For every positive-definite inner product and nonzero vector \(v\),

\[
B'(av,av)=a^2B'(v,v).
\]

A length must scale by \(|a|\). These expressions disagree whenever \(|a|\notin\{0,1\}\).

**Smallest concrete instance.** Take a unit electric vector \(v\) with \(B'(v,v)=1\). The displayed length prescription gives

\[
B'(2v,2v)=4.
\]

The length of \(2v\) is \(2\).

N13a correctly calls the quadratic expression squared length. N13b correctly takes its square root.

**Independent verification of the invariant-inner-product theorem**

Right multiplication gives

\[
(g h)^{-1}(v h)=h^{-1}(g^{-1}v)h.
\]

Thus descent is equivalent to \(\operatorname{Ad}(H)\)-invariance of the inner product. The transitive left action makes the inner product at the identity coset sufficient, and its stabilizer acts by \(\operatorname{Ad}(H)\).

The adjoint action of \(h_2\) is the identity.

For \(h_1\),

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

The rotation angle is

\[
\arg(\zeta^2)=\frac{4\pi}{3}
\equiv-\frac{2\pi}{3}\pmod{2\pi}.
\]

This is one third of a turn up to orientation.

Its real matrix is

\[
R=
\begin{pmatrix}
-\frac12&\frac{\sqrt3}{2}\\
-\frac{\sqrt3}{2}&-\frac12
\end{pmatrix}.
\]

The fixed complement has dimension

\[
1+8+1=10.
\]

For a symmetric matrix

\[
M=\begin{pmatrix}a&b\\b&d\end{pmatrix},
\]

the relation \(MJ=JM\) gives

\[
b=0,\qquad a=d.
\]

Also,

\[
\det(R-I)=3\ne0.
\]

Hence the mixed block between the rotating plane and its fixed complement vanishes.

The general count for a two-dimensional rotating plane and a \(q\)-dimensional fixed complement is

\[
1+\frac{q(q+1)}2.
\]

In total dimension \(d=q+2\), this becomes

\[
1+\frac{(d-2)(d-1)}2.
\]

For the supplied group,

| Quantity | Document | Recomputed |
|---|---:|---:|
| Rotating plane | \(2\) | \(2\) |
| Fixed complement | \(10\) | \(10\) |
| Symmetric complement entries | \(55\) | \(10\cdot11/2=55\) |
| Total independent real parameters | \(56\) | \(1+55=56\) |

Finally,

\[
Y_S^2=-|w|^2I_2
\]

on the rotating plane, giving

\[
-2R_S^2\operatorname{tr}(Y_S^2)=4R_S^2|w|^2.
\]

The printed coefficient \(4\) is correct.

### N15b — MATHEMATICS

1. **WELL FORMED?** YES, using N13a's generator coefficient convention for the Hermitian matrix \(D\). The external reason for selecting the printed constants is unavailable.
2. **TRUE.** The positivity, inverse, invariant block structure and nonzero mixed entries are established.
3. **M SAYS MORE.** It gives a specific additional example within the classified family. The shared DIFFERENCE line correctly recognizes this.
4. **UNCARRIED.** The external fit, the reason for the numerical inputs and what the quoted normalization makes equal to one.

**Exact numerical recomputation**

| Quantity | Document | Recomputed |
|---|---|---|
| \(\alpha\) | \(12/73\) | \(12/73>0\) |
| First square | \(506^2\) | \(256036\) |
| \(p\) | \(\sqrt{506^2-1}\) | \(\sqrt{256035}\) |
| Second square | \(140098^2\) | \(19627449604\) |
| \(q\) | \(\sqrt{140098^2-1}\) | \(\sqrt{19627449603}\) |
| \(m\) | \((p+q)/3\) | \((\sqrt{256035}+\sqrt{19627449603})/3\) |

In particular,

\[
p^2+q^2=19627705638,
\]

\[
p^2q^2=5025314059104105.
\]

The diagonal matrix is

\[
D=\frac13\operatorname{diag}(-p-q,2p-q,2q-p).
\]

Its trace is exactly zero, and \(D\ne0\).

With the specified normalized generators its two diagonal colour coefficients are

\[
d_3=-p,\qquad
d_8=\frac{p-2q}{\sqrt3}.
\]

Therefore

\[
\begin{aligned}
Y^\mathsf TY
&=2\operatorname{tr}(D^2)+\frac{m^2}{4}\\
&=2(p^2+q^2)-\frac{23}{4}m^2\\
&=\frac{49(p^2+q^2)-46pq}{36}\\
&=\frac{961757576262-
46\sqrt{5025314059104105}}{36}.
\end{aligned}
\]

An exact integer enclosure is

\[
\boxed{26624907266<Y^\mathsf TY<26624907267}.
\]

The document's order-of-magnitude claim \(10^{10}\) is correct. The enclosure was obtained by integer comparisons, without rounding the radicals.

**Positive definiteness**

\[
x^\mathsf TMx=
\frac{12}{73}\|x\|^2+(Y^\mathsf Tx)^2>0
\]

for every nonzero real \(x\).

The assertion concerning \(\alpha\le0\) is also correct in dimension 12. Choose a nonzero \(x\perp Y\).

**Inverse calculation**

Writing \(s=Y^\mathsf TY\), the coefficient of \(YY^\mathsf T\) in the product is

\[
\frac1\alpha-\frac1{\alpha+s}
-\frac{s}{\alpha(\alpha+s)}
=\frac{\alpha+s-\alpha-s}{\alpha(\alpha+s)}=0.
\]

The inverse is exactly as printed.

The general identity is valid in every finite dimension for which the denominators are nonzero.

The mixed colour-electric entry on the third colour generator is

\[
M_{3,E}=-\frac{mp}{2}\ne0,
\]

and its inverse counterpart is

\[
(M^{-1})_{3,E}
=\frac{mp}{2\alpha(\alpha+s)}\ne0.
\]

Both matrices therefore couple the indicated directions.

**Rounding check**

I independently evaluated the nonzero \(3\times3\) block with ordinary double-precision arithmetic. One diagonal entry of the residual \(MM^{-1}-I\) was

\[
-0.0000057220458984375.
\]

The exact residual is zero. The numerical discrepancy is reproducible.

The claim that the earlier helper performed a rational-arithmetic check cannot be independently verified. The identity itself follows by exact symbolic arithmetic. The particular numerical entries involve irrational numbers.

### N15c — NOT FIXED

1. **WELL FORMED?** YES. The mathematical family is identifiable through the invariant-inner-product result in N15a.
2. **TRUE?** — The supplied document indeed contains distinct permitted metrics and selects no unique one.
3. **M SAYS MORE.** S13 and S14 specify a metric choice for their calculation. N15c distinguishes that use from a unique Geometry-wide choice. The DIFFERENCE line is correct.
4. **UNCARRIED.** The two external claims about failure of spectral fits. No spectra, fitting conditions or triangle-test proof are supplied.

The three-radius family has three positive parameters. The equal-radius subfamily has one. The invariant family has 56. N15b supplies an example outside the orthogonal three-radius family.

### N15d — NOT FIXED

1. **WELL FORMED?** The three radii are defined. The variable \(v\), the hypothetical partner model and the equations determining the estimates are unavailable.
2. **TRUE?** — The absence of a determining calculation within this document is confirmed. The external numerical estimates cannot be independently recomputed.
3. **M SAYS MORE.** The entry records unfixed parameters and conditional external estimates. The shared DIFFERENCE line does not enumerate their numerical assumptions.
4. **UNCARRIED.** The derivation of the quoted radii and the assertion that the quoted frequencies leave \(v/R_C\) undetermined.

The checkable unit conversions are

\[
10\ \mathrm{meV}=10^{-2}\ \mathrm{eV},
\]

\[
17.1\ \mu\mathrm m/\mathrm{rad}
=1.71\times10^{-5}\ \mathrm m/\mathrm{rad},
\]

\[
1.16\ \mathrm{pm}/\mathrm{rad}
=1.16\times10^{-12}\ \mathrm m/\mathrm{rad}.
\]

The last two numbers are the source's rounded estimates, each printed with three significant digits. No additional precision or uncertainty can be recovered from the supplied text.

The two estimates are explicitly marked as approximate. They are not exact numerical consequences of this document.

**Shared S13–S15 DIFFERENCE assessment**

- (1) Correct concerning the three-parameter subfamily, the 56-parameter family and the absence of a selected metric.
- (2) Correct concerning the rotating plane, with the stated normalization.
- (3) Correct concerning the absence of an event–internal metric in the supplied mathematics.
- Missing differences include the electric normalization ambiguity in S14, N15a's use of squared length as length, and the distinction between choosing a calculation metric and choosing the Geometry's metric.

---

# Section 7 — The wave

### N16a — DEFINITION

1. **WELL FORMED?** The codomain \(V\) can be an arbitrary set. Its specific type remains unfixed. Calling \(V\) the set of actual values could additionally imply surjectivity, which is unnecessary and unstated elsewhere.
2. **TRUE?** —
3. **AGREES** for an ordinary wave defined on the quotient. The DIFFERENCE line correctly identifies the broader possibilities introduced later.
4. **UNCARRIED.** A determination of the wave's values, their evolution, and whether every allowed wave is an ordinary quotient-valued function.

### N16b — MATHEMATICS

1. **WELL FORMED?** YES, for every set \(V\).
2. **TRUE.** The quotient factorization is exact and general.
3. **M SAYS MORE.** It establishes an equivalence of function descriptions. The DIFFERENCE line does not explicitly state uniqueness of the factored function.
4. **UNCARRIED.** No evolution or physical interpretation follows.

If \(\widetilde\Phi\) is invariant, define its value at \((X,\pi(g))\) by its value at \((X,g)\). Equality on equivalence classes makes this independent of \(g\), and surjectivity makes it unique.

The proof works for arbitrary equivalence relations on arbitrary sets, including the empty-set cases wherever the function sets exist.

### N16c — DEFINITION

1. **WELL FORMED?** YES, provided the real-angle label and the quotient point are kept distinct.
2. **TRUE?** — Both the nine-representative assertion and the infinitely many real-angle labels are correct.
3. **M SAYS MORE.** It resolves the ambiguity of S16's label. The DIFFERENCE line should explicitly mention the additional angular multiplicity.
4. **UNCARRIED.** The claim that physical charge, spin and colour values are the components of \(\xi\).

The complete labels associated with a representative \((S,U,e^{i\theta})\) have the form

\[
\left(
\theta+\frac{2\pi b}{3}+2\pi k,\,
S\Delta^a,\,
\zeta^{a+b}U
\right),
\]

where \(a,b\in\{0,1,2\}\) and \(k\in\mathbb Z\).

The point has exactly nine representatives in \(G\) and countably infinitely many real-angle labels.

The printed family using \(2\pi k\) alone demonstrates infinitude even though it lists only one representative's angular labels.

### N17a — DEFINITION

1. **WELL FORMED?** YES.
2. **TRUE?** — For the trivial character, the transformation condition reduces to ordinary invariance.
3. **M SAYS LESS.** It defines the scalar twist. S17 also names a real orthonormal family, a flat complex line, charge tests and a one-form.
4. **UNCARRIED.** The measure, completeness, orthonormality, flat structure, differentiability and the one-form transformation.

### N17b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Each ordered pair of cube roots gives exactly one character.
3. **M SAYS MORE** concerning general characters and **M SAYS LESS** concerning S17(c)'s charge and fixed-space tests. Overall, **M SAYS SOMETHING ELSE** beyond the shared return formula.
4. **UNCARRIED.** “The second return passes for both charges,” the specified first-return eigenvalue calculation and the local differential structure.

Each root is one of

\[
1,\zeta,\zeta^2.
\]

The total number of characters is

\[
3\cdot3=9.
\]

Their general formula is

\[
\chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb},
\quad r,s\in\{0,1,2\}.
\]

The character of (c) is

\[
(r,s)=(2,0),\qquad
\chi(h_1^ah_2^b)=\zeta^{-a}.
\]

In particular,

\[
\chi(h_1)=\zeta^2=\zeta^{-1},
\quad \chi(h_2)=1.
\]

All agree.

If an operator really has only eigenvalues \(\zeta^{-1},\zeta\), its fixed space is zero, since neither eigenvalue equals \(1\). The operator giving that spectrum in the cited sector is absent.

### N17c — MATHEMATICS

1. **WELL FORMED?** YES for the function claims and the explicitly conditional pullback reading of the one-form. The one-form norm requires the indicated induced metric convention.
2. **TRUE.** The scalar and one-form arguments are valid.
3. **M SAYS MORE.** The v0.2 correction properly separates the zero function, the ordinary scalar of (d), and the twisted one-form. The DIFFERENCE line misses some of S17's other unproved statements.
4. **UNCARRIED.** The source's precise intended one-form convention, the physical selection of the twist and the asserted local differential description.

For a nontrivial character, choose \(h\) with \(\chi(h)\ne1\). Ordinary invariance and twisted invariance imply

\[
(\chi(h)-1)F(g)=0.
\]

Thus \(F=0\).

For every character and every corresponding twisted function,

\[
|F(gh)|=|\chi(h)||F(g)|=|F(g)|.
\]

For a one-form that is a pullback,

\[
R_h^*\pi^*\beta_0
=(\pi\circ R_h)^*\beta_0
=\pi^*\beta_0.
\]

The stipulated nontrivial twist then forces the form to vanish.

The induced cotangent norm is invariant under isometries, and multiplication by a unit complex number preserves the norm. Consequently its magnitude descends to the quotient.

The corrected results apply to nonzero twisted fields with nontrivial character. The zero field is an exception to any blanket statement that twisted fields cannot descend.

### N17d — NOT FIXED

1. **WELL FORMED?** YES as a list of alternatives. A one-form needs a bundle-valued description, which differs from a single fixed scalar codomain.
2. **TRUE?** — The alternatives appear explicitly in the supplied quotations. No unique selection is present.
3. **AGREES.** The DIFFERENCE line correctly separates the scalar and one-form cases.
4. **UNCARRIED.** The intended single choice of wave, the measure and complete orthonormal family, the two-charge calculation, and the differential or flat-line construction.

**Additional S16 and S17 DIFFERENCE findings**

S16 DIFFERENCE (2) remains too broad. A nonzero function with a nontrivial twist fails to descend as an ordinary scalar function. The zero function descends, as N17c expressly proves. The field pair in S17(d) also includes an ordinary descending scalar.

---

# Section 8 — The roles without coordinates

### N18a — MODEL PREMISE

1. **WELL FORMED?** YES, conditional on the event chart premise and the specified internal factor allocation.
2. **TRUE?** — The count is \(4+12=16\).
3. **M SAYS LESS.** It states the coordinate exclusion. S18 and S19 also assign mechanisms and responses.
4. **UNCARRIED.** The mechanisms of flavour, inertia and the two responses.

The count establishes the dimensions of the specified domain. The assignment of those coordinates exclusively to the named roles is a model premise. Dimension arithmetic alone does not determine which properties can be represented using existing coordinates.

### N18b — MATHEMATICS

1. **WELL FORMED?** The representation and fixed space are defined. The displayed map from \(W\otimes_{\mathbb C}V\) is not well defined because the first argument is conjugate-linear.
2. **FALSE.** The tensor-product assertion fails. The fixed-space calculation, three-copy result, dimension 18 and left action are correct independently of that assertion.
3. **M SAYS MORE.** The mathematical sector and its multiplicity are more specific than the prose. The DIFFERENCE lines correctly distinguish the site identification of copies with flavour from the mathematical multiplicity.
4. **UNCARRIED.** The physical identification of the copies with flavours, the selected mass bases, transition operator and physical mixing.

**Fixed-space recomputation**

\[
\dim_{\mathbb C}V=2\cdot3=6.
\]

For \(h_1\),

\[
\begin{aligned}
\rho_n(h_1)
&=\operatorname{diag}(\zeta,\zeta^{-1})\otimes\zeta I_3\\
&=\operatorname{diag}(\zeta^2,1)\otimes I_3.
\end{aligned}
\]

Its fixed space is

\[
e_2\otimes\mathbb C^3
\]

of dimension \(3\).

For \(h_2\),

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

The complete residue calculation is

| \(n\bmod3\) | \(\rho_n(h_2)\) | \(\dim_{\mathbb C}W\) |
|---:|---|---:|
| 0 | \(\zeta I_6\) | 0 |
| 1 | \(\zeta^2I_6\) | 0 |
| 2 | \(I_6\) | 3 |

All three results agree with the document.

Unitarity gives

\[
w^\dagger\rho_n((gh)^{-1})v
=(\rho_n(h)w)^\dagger\rho_n(g^{-1})v.
\]

When \(\rho_n(h)w-w\ne0\), the proposed witness \(g=e\), \(v=\rho_n(h)w-w\) gives a difference equal to

\[
\|\rho_n(h)w-w\|^2>0.
\]

That proof is valid.

**Counterexample class — The tensor-product map**

A map defined on a complex tensor product through a formula on pure tensors must respect

\[
(aw)\otimes v=w\otimes(av).
\]

The proposed formula gives

\[
(aw)^\dagger\rho_n(g^{-1})v
=\bar a\,w^\dagger\rho_n(g^{-1})v
\]

on the left, and

\[
w^\dagger\rho_n(g^{-1})(av)
=a\,w^\dagger\rho_n(g^{-1})v
\]

on the right.

For every nonreal \(a\) and every nonzero coefficient function these differ.

**Smallest concrete instance within the stated sector.**

Take \(n=2\),

\[
w=v=e_2\otimes e_1,\qquad a=i,\qquad g=e.
\]

The two equal tensors

\[
(iw)\otimes v=w\otimes(iv)
\]

are assigned respectively

\[
-i\quad\text{and}\quad i.
\]

Therefore the displayed map is not a function on the stated tensor product.

The conjugate vector space \(\overline W\) accounts for the conjugate-linearity. This identifies the precise mathematical source of the failure.

**Independent check of the multiplicity**

The document's fixed-basis argument remains valid.

For every \(m\ge2\), the complex linear span of \(SU(m)\) contains its Lie algebra, its complex span of traceless matrices and the identity. It therefore contains every complex \(m\times m\) matrix.

In this case,

\[
\dim_{\mathbb C}M_2(\mathbb C)=4,\qquad
\dim_{\mathbb C}M_3(\mathbb C)=9,
\]

\[
4\cdot9=36=6^2.
\]

The representation matrices span all of \(M_6(\mathbb C)\).

For a fixed basis \(w_1,w_2,w_3\), let

\[
B=\sum_jv_jw_j^\dagger.
\]

If the corresponding function vanishes identically, then

\[
\operatorname{tr}(AB)=0
\]

for every \(6\times6\) complex matrix \(A\). Taking \(A=B^\dagger\) gives

\[
\operatorname{tr}(B^\dagger B)=0,
\]

so \(B=0\).

The dual-vector argument then forces every \(v_j=0\).

The three coefficient lists are independent. Their dimension is exactly

\[
3\cdot6=18.
\]

Left translation acts by

\[
v_j\longmapsto\rho_n(k)v_j
\]

on each list.

Thus the three independent copies and 18 amplitudes survive the tensor-product error.

The absence of copies at other windings applies to the specified \(\rho_n\), with precisely the given spin and colour representation.

### N18c — NOT STATED ON FILE

1. **WELL FORMED?** YES. The missing mathematical descriptions of response are identifiable.
2. **INTERNAL CHECK.** N27f raises the same absence for inertia. No other item supplies the requested Geometry-based response maps.
3. **SCOPE.** The document does contain the quoted relation \(m=E_{\rm rest}/C^2\). It does not derive it or give a response mechanism.
4. **FINDING.** The absence claim is internally consistent when restricted to the mathematical response mechanism of the Geometry.

**Shared S18–S19 DIFFERENCE assessment**

- (1) Correctly records the terminology differences in the supplied quotations.
- (2) Correctly separates coordinates from the coefficient space. The latter carries a conjugate-linearity distinction missed by the document.
- (3) A change of copy basis can indeed be expressed by a matrix. A physical transition between two distinguished bases requires additional information.
- (4) Correctly identifies the missing mathematical treatment of binding, oscillator contributions, tidal response, free fall, current, calibration and polarization.
- The site claim of three copies is proved for the particular scalar sector. No statement about every possible wave sector follows.

---

# Section 9 — Where, when and what

### N20 — DEFINITION

1. **WELL FORMED?** YES, conditional on an ordinary wave or an appropriate extension to the selected field type.
2. **TRUE?** —
3. **M SAYS SOMETHING ELSE.** It defines the terms for this mathematical setting. S20 also makes a historical claim. The DIFFERENCE line correctly identifies the historical omission.
4. **UNCARRIED.** “One of the longest-running research programs in theoretical physics,” and the identification of flavour with the calculated coefficient multiplicity.

### N21a — DEFINITION

1. **WELL FORMED?** YES.
2. **TRUE?** — This is the usual open-cover definition.
3. **M SAYS LESS.** The definition supplies compactness alone. S21 contains further claims about circles and dimensions.
4. **UNCARRIED.** The ride analogy, closedness of motions, and the proposed counting of dimensions by circular motions.

### N21b — MATHEMATICS

1. **WELL FORMED?** YES. The product path is defined with N3b's topology.
2. **TRUE.** Compactness follows from N9g. Constancy of the event part independently gives equality of its endpoints.
3. **M SAYS LESS.** The mathematics guarantees the same event. It does not guarantee the same internal point or circular travel.
4. **UNCARRIED.** The requirement that the internal ride close and that it travel only in a circle.

If \(\gamma_E(t)=X\) for every \(t\), then

\[
\gamma_E(0)=X=\gamma_E(1).
\]

No compactness assumption is required for that equality.

In particular, an arbitrary path in a compact internal space can have unequal endpoints.

### N21c — MATHEMATICS

1. **WELL FORMED?** YES, using the conventional Pauli and Gell-Mann matrices. “Direction” in the last paragraph refers to a generator vector. If directions are treated as unoriented lines, antipodal vectors determine the same line.
2. **TRUE.** All three main claims and the existence of infinitely many periodic generator directions hold. The corrected path parameterization is valid.
3. **M SAYS MORE.** The DIFFERENCE line correctly distinguishes dimension, infinitely many periodic generators and four independent commuting generators.
4. **UNCARRIED.** A literal identification of dimension with the unrestricted number of circular motions.

**Recomputation of the twelve periods**

For three Pauli generators and the first seven Gell-Mann generators, the nonzero eigenvalues of the Hermitian generators are \(\pm1/2\). Therefore

\[
e^{4\pi i/2}=e^{2\pi i}=1,
\qquad
e^{-4\pi i/2}=1.
\]

The count is

\[
3+7=10.
\]

For the eighth colour generator,

\[
\frac{\lambda_8}{2}
=\frac1{2\sqrt3}\operatorname{diag}(1,1,-2).
\]

At \(T=4\sqrt3\pi\),

\[
\exp(Ti\lambda_8/2)
=\operatorname{diag}(e^{2\pi i},e^{2\pi i},e^{-4\pi i})
=I_3.
\]

For the electric generator,

\[
\exp(2\pi i)=1.
\]

| Generator class | Document | Recomputed |
|---|---|---|
| First ten | \(4\pi\) | \(4\pi\) |
| Eighth colour | \(4\sqrt3\pi\) | \(4\sqrt3\pi\) |
| Electric | \(2\pi\) | \(2\pi\) |
| Number of independent generators | \(12\) | \(10+1+1=12\) |

These periods are also the least positive periods of these particular one-factor exponential paths in \(G/H\), because no nonidentity element of \(H\) occupies only one factor.

**Nonperiodic direction**

For the printed \(Y\),

\[
\operatorname{tr}\operatorname{diag}
(1,\sqrt2,-1-\sqrt2)=0.
\]

Membership of \(\exp(tY)\) in \(H\) forces \(a=b=0\) from the spin and electric entries.

A return would therefore require

\[
t=2\pi k,\qquad \sqrt2t=2\pi m.
\]

For nonzero \(t\), this implies \(\sqrt2=m/k\), which is impossible.

The conclusion holds for every nonzero real \(t\).

This concerns exponential trajectories. It does not prohibit arbitrary closed curves with the same initial tangent.

**Commuting directions**

For general \(\mathfrak{su}(n)\), simultaneous diagonalization gives a maximum commuting-subspace dimension \(n-1\).

Here the maximum is

\[
(2-1)+(3-1)+1=1+2+1=4.
\]

The four named generators are independent and commute. The bound is attained.

**Infinitely many periodic generators**

Direct multiplication gives

\[
\sigma_1\sigma_3=-i\sigma_2,\qquad
\sigma_3\sigma_1=i\sigma_2,\qquad
\sigma_1\sigma_3\sigma_1=-\sigma_3.
\]

Writing \(c=\cos(s/2)\), \(d=\sin(s/2)\), conjugation gives

\[
\operatorname{Ad}(e^{si\sigma_1/2})(i\sigma_3/2)
=(c^2-d^2)i\sigma_3/2+2cd\,i\sigma_2/2.
\]

This equals the printed

\[
\cos(s)i\sigma_3/2+\sin(s)i\sigma_2/2.
\]

The signs and factors are correct. There are infinitely many distinct vectors, and infinitely many distinct unoriented directions as well.

### N22 — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The commutator, dimension and fundamental-group arguments are valid.
3. **M SAYS MORE.** The v0.2 DIFFERENCE line is correct.
4. **UNCARRIED.** The general meaning of a coupled internal structure and its physical consequences.

For the Pauli matrices,

\[
\det(i\sigma_1)=\det(i\sigma_2)=i^2(-1)=1.
\]

Also,

\[
(i\sigma_1)(i\sigma_2)=-i\sigma_3,
\]

\[
(i\sigma_2)(i\sigma_1)=i\sigma_3.
\]

These differ. The same block embedding into \(SU(3)\) preserves the failure to commute.

The numerical dimension comparison is

\[
\dim T^2=2,\quad \dim SU(2)=3,
\]

\[
\dim T^8=8,\quad \dim SU(3)=8.
\]

The second pair requires more than dimension to distinguish them. The fundamental groups are

\[
\pi_1(T^8)=\mathbb Z^8,\qquad
\pi_1(SU(3))=\{1\}.
\]

They are not isomorphic.

### N23a — DEFINITION

1. **WELL FORMED?** YES. The ride indices and dimensions are now distinguished.
2. **TRUE?** — The dimension calculation is correct. The torus interpretation is an additional choice, acknowledged in the item.
3. **M SAYS MORE.** Independent closed directions alone do not determine a torus. The DIFFERENCE line and v0.2 qualification recognize this.
4. **UNCARRIED.** Identification of the rides with particular internal attributes, apart from the stated example of charge winding.

The independent counts are

\[
1+2+8=11,
\]

\[
1+3+8=12,
\]

\[
\dim(U(1)^3)=3.
\]

These agree with the three numerical readings described in the document.

The claim about the Lean construction's three-dimensionality additionally requires its three circle periods to be nonzero. Their definitions are unavailable. The cited external theorem for arbitrary \(n\) is also unavailable.

### N23b — MATHEMATICS

1. **WELL FORMED?** YES, with the stipulated torus interpretation and the original factor coordinates of \(G\).
2. **TRUE.** The constant-loop correction is correct, and the quotient assertion follows from the valid classification in N11d.
3. **AGREES** for the independent-lane interpretation and **M SAYS MORE** in its quotient comparison. The revised DIFFERENCE line preserves the bare-manifold distinction.
4. **UNCARRIED.** Physical measurement of charge winding and the identification of the other two rides with the chosen group factors.

For every positive number of product factors, a nonconstant loop inserted in one factor with constant entries in all the others is a closed loop moving in that factor alone.

The quotient also admits one-factor closed paths whose lifts close. N11d restricts the paths with nonidentity return. N23b correctly preserves that distinction.

The relevant counts are

\[
11\quad\text{for the stipulated rides},\qquad
12\quad\text{for }G/H.
\]

The article-to-site correspondence and the authorship of the Lean appendix cannot be independently checked.

---

# Section 10 — Paths through all coordinates

### N24a — DEFINITION

1. **WELL FORMED?** YES, with the event topology explicitly made conditional on N3b.
2. **TRUE?** — The product continuity assertion is correct.
3. **M SAYS LESS.** The definition gives the possible domain of paths. S24 additionally concerns taking all paths and extending a formula. The DIFFERENCE line correctly identifies the missing sum.
4. **UNCARRIED.** “It also takes all possible paths,” the contribution of each path, and the formula extended through the successive dimensions.

For the product topology, continuity is equivalent to continuity of the two projections. No monotonicity in the time coordinate follows.

The author's statements here are **HINT, msg_2149**. They identify a proposed domain and calculation programme. They do not supply a path measure or summation operation.

### N24b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** The covering, uniqueness and closedness statements are correct. The v0.2 qualification concerning additional factor movement is correct.
3. **M SAYS MORE** about lifts and **M SAYS LESS** about taking all paths. Overall, **M SAYS SOMETHING ELSE** beyond the shared path domain.
4. **UNCARRIED.** Any path contribution, sum, measure or selection of a finite step model.

For an evenly covered neighbourhood \(U\subset G/H\),

\[
\pi^{-1}(U)=\bigsqcup_{j=1}^{9}U_j.
\]

Therefore, for every open \(W\subset E\),

\[
(\operatorname{id}_E\times\pi)^{-1}(W\times U)
=\bigsqcup_{j=1}^{9}(W\times U_j).
\]

The number of sheets remains \(9\).

For any product path,

\[
\gamma(0)=\gamma(1)
\iff
\gamma_E(0)=\gamma_E(1)
\ \text{and}\
\gamma_K(0)=\gamma_K(1).
\]

The internal lift has a return precisely when its projection closes. This condition does not require closure of the event component if considered separately.

The proof holds for an arbitrary event topological space. The chart premise supplies the particular event topology used here.

### N24c — DEFINITION BY REFERENCE

1. **WELL FORMED?** Incomplete within the supplied message. The referenced path-contribution and sum definitions are absent.
2. **TRUE?** — No referenced formula can be checked.
3. **M SAYS LESS.** A pointer does not establish the requested extension. The DIFFERENCE line correctly recognizes this.
4. **UNCARRIED.** The formula in three dimensions, its four-dimensional extension, its sixteen-dimensional extension, and the correspondence between continuous paths and finite sequences.

The quoted phrase “a finite set of pairs” specifies a possible type of state set. It supplies neither an explicit state set nor a step operator.

### N24d — NOT STATED ON FILE

1. **WELL FORMED?** YES as a request for a selected finite internal set and a step table.
2. **INTERNAL CHECK.** No other item supplies both objects for the referenced Level 3 calculation.
3. **SCOPE.** Finite subsets exist mathematically. For example, \(\{\pi(e)\}\) is a finite subset. Existence of a finite subset and designation of a particular calculation set are separate questions.
4. **FINDING.** No contradiction with the absence of a designated grid and step table. The external files and unread article cannot be checked.

**Shared S24 DIFFERENCE assessment**

All three numbered points are correct within their stated scope. The additional missing connection is the mathematical correspondence between the continuous paths defined here and the finite-step paths mentioned by reference.

---

# Section 11 — Internal check of the eleven absence claims

These eleven entries are separate from the numbered N-item count.

| Entry | Well formed and internally consistent? | Finding |
|---|---|---|
| 1. Event topology, smooth structure, orientation | Qualified YES | N3b supplies a conditional chart structure. No orientation is selected. A global ordered chart also makes an orientation available, without forcing its selection. |
| 2. General event metric | YES | The static expression is present. No general event metric is specified. |
| 3. How the internal space stands over the event | Qualified YES | N2b, N3a and N7 expressly state the product as a premise of this document. The source-file provenance distinction is essential. |
| 4. Same internal Geometry at every event | YES | The same set is stipulated. No item requires an event-independent metric as a general Geometry premise. |
| 5. Metric or distance between spaces | YES | N13 concerns the internal tangent directions. No event–internal distance construction is given. |
| 6. Dimensions for the four additional roles | YES | N18a excludes independent coordinates. N18b gives a coefficient-space dimension, which has a different meaning. |
| 7. Closed paths and required wave returns | Qualified YES | The possible factor returns are classified. No unique required wave-return domain is selected. |
| 8. Metric on the event–internal product | YES | The product set is stated. No mixed metric or general exclusion of one is stated. |
| 9. Meaning of encoded | YES | N20 supplies a description of the “what.” No general mathematical encoding operation is specified. |
| 10. Mathematical response mechanisms | YES | The isolated inertia relation appears. No Geometry-based response mechanism follows. |
| 11. Finite set and step table | YES | No designated state set and step table appear together. |

The arithmetic implicit in entry 2 can also be checked. For a three-dimensional positive-definite \(h\), the block form

\[
-C^2f^2\,dT^2+h
\]

has one negative and three positive directions exactly when \(Cf\ne0\).

If \(Cf=0\), it has one zero and three positive directions. The v0.2 correction correctly identifies the nondegeneracy condition.

The references to the unavailable standing-wave file, premise-2 file and site materials provide no independently checkable additional results here.

---

# Section 12 — Approved wording of A2

The supplied messages are **HINT, msg_2160 and msg_2162**. The document itself reports that the complete approved wording is absent from the message files. Its precise provenance cannot be independently certified from the supplied material.

### N25a — DEFINITION

1. **WELL FORMED?** YES, through the smooth-manifold construction in N9f.
2. **TRUE?** — The indicated tangent space is a real vector space.
3. **M SAYS MORE.** S25 names internal directions. N25a identifies them with tangent vectors and also specifies a meaning of the “what.”
4. **UNCARRIED.** Any selection of the particular group, quotient, metric or wave follows from other premises, independently of the short wording.

The DIFFERENCE line is correct concerning the additional group and quotient structure. Its statement that the chosen mathematics “has” a metric must distinguish the available family from a unique selected metric, which N15c leaves unfixed.

### N25b — MATHEMATICS

1. **WELL FORMED?** YES.
2. **TRUE.** Its proof is valid at every point and for every representative.
3. **M SAYS MORE.** The sentence gives no tangent-space dimension or explicit linear parametrization.
4. **UNCARRIED.** No physical interpretation of an individual tangent vector is derived.

The derivative is

\[
\left.\frac{d}{dt}\right|_{t=0}\pi(g\exp(tY))
=d\pi_g(gY).
\]

The first mapping is \(dL_g\), a linear isomorphism. The second is a linear isomorphism because \(\pi\) is a local diffeomorphism.

Consequently,

\[
\dim T_\xi(G/H)=3+8+1=12.
\]

Document \(12\), recomputation \(12\).

### N26a — MATHEMATICS

1. **WELL FORMED?** YES, with the direct-sum factors reordered relative to section 0.
2. **TRUE.**
3. **M SAYS LESS.** It establishes dimensions. It does not establish the meaning of “carried by.” DIFFERENCE (1) is correct on the dimension split.
4. **UNCARRIED.** The physical assignment of charge, spin and colour to these vector subspaces.

\[
\dim i\mathbb R=1,\qquad
\dim\mathfrak{su}(2)=3,\qquad
\dim\mathfrak{su}(3)=8,
\]

\[
1+3+8=12.
\]

All counts agree.

### N26b — MATHEMATICS

1. **WELL FORMED?** The three subspaces and their representative transformations are defined. The assertion about a single spin direction lacks the case distinction between fixed and rotating vectors.
2. **FALSE** as a general assertion about an individual spin direction. The three-subspace independence result is true.
3. **M SAYS MORE.** It studies representative dependence, which S26 does not mention. The DIFFERENCE line misses the exact fixed-direction exception.
4. **UNCARRIED.** The meaning of the attributes being carried by their assigned subspaces.

The transformation calculation is correct:

\[
\pi(gh\exp(tY))
=\pi(g\exp(t\operatorname{Ad}(h)Y)).
\]

Therefore the three factor subspaces at \(\xi\) are independent of representative.

For the spin component, the full calculation for all nine representatives is

\[
\operatorname{Ad}(h_1^ah_2^b)
\begin{pmatrix}ix&w\\-\bar w&-ix\end{pmatrix}
=
\begin{pmatrix}
ix&\zeta^{2a}w\\
-\overline{\zeta^{2a}w}&-ix
\end{pmatrix}.
\]

**Counterexample class**

Every diagonal spin direction is fixed by all nine representatives.

**Smallest concrete instance.**

\[
Y_S=\frac{i\sigma_3}{2}
=\begin{pmatrix}i/2&0\\0&-i/2\end{pmatrix}.
\]

For every \(h\in H\),

\[
\operatorname{Ad}(h)Y_S=Y_S.
\]

Thus this single nonzero spin direction is representative-independent.

The exact classification is

| Spin component | Distinct resulting vectors across nine representatives |
|---|---:|
| \(w=0\) | 1 |
| \(w\ne0\) | 3 |

For \(w\ne0\), the rotations are by

\[
0,\quad \frac{4\pi}{3},\quad \frac{2\pi}{3}
\pmod{2\pi}.
\]

Each occurs for three values of the electric exponent \(b\).

The statement is true if understood existentially, since individual transverse spin vectors do depend on the representative. It fails as the unqualified general statement requested for this check.

The entire fixed subspace in \(\mathfrak g\) has dimension \(10\), exactly as N15a establishes.

### N26c — NOT STATED ON FILE

1. **WELL FORMED?** YES. The absence being claimed is a general mathematical definition of the quoted relation.
2. **INTERNAL CHECK.** N20 describes dependence, N26a and N26b give subspaces, and N18b gives one representation. No item defines a general relation of being “carried by.”
3. **SCOPE.** The specific transformation mathematics does give examples of dependence. It does not fix a unique general meaning.
4. **FINDING.** No internal contradiction.

**Shared S26 DIFFERENCE assessment**

- (1) Correct for the three tangent subspaces.
- (2) Correct concerning linked identifications and nonidentity returns.
- (3) Correct concerning the \(4+12\) dimension count.
- Missing are the diagonal spin direction exception and the absence of a mathematical definition connecting the physical attribute names to the tangent subspaces.

### N27a — MODEL PREMISE

1. **WELL FORMED?** YES, conditional on the event chart, the specified argument domain and the attribute allocation.
2. **TRUE?** — The count is correct.
3. **M SAYS LESS.** It accounts for the absence of additional coordinates. The mixing and inertia clauses require separate mathematics.
4. **UNCARRIED.** The mechanisms of flavour and inertia.

\[
4+1+3+8=16.
\]

The count exhausts the specified coordinate allocation. It cannot independently prove that other attributes have no way of depending on existing coordinates. Their lack of dedicated coordinates is a model premise.

### N27b — DEFINITION

1. **WELL FORMED?** YES for the fixed-basis coefficient-function sector of N18b. The assertion about every wave requires “sector” to refer to that precise representation space.
2. **TRUE?** — The uniqueness statement is true in the specified coefficient-function space, independently of the erroneous tensor-product map in N18b.
3. **M SAYS MORE.** It supplies a three-valued copy index and six-component coefficient vectors. The DIFFERENCE line correctly distinguishes an index from a geometric direction.
4. **UNCARRIED.** The identification of this particular multiplicity with every instance of flavour.

For a specified basis, the coefficient list belongs to

\[
V^3,\qquad \dim_{\mathbb C}V^3=3\cdot6=18.
\]

The fixed-basis trace argument in N18b proves uniqueness.

There is an important generality limitation. The winding congruence alone does not specify this entire function sector.

For example, with \(n\equiv2\pmod3\), the function

\[
F(S,U,u)=u^{-n}S_{11}\overline{U_{11}}|S_{11}|^2
\]

is invariant under \(H\). Under \(h_1^ah_2^b\), its phase changes by

\[
\zeta^{-nb+a-(a+b)}
=\zeta^{-(n+1)b}=1.
\]

It has the stated electric winding. On the real spin rotation subgroup with \(U=I_3,\ u=1\), it restricts to \(\cos^3t\), which contains a third harmonic. The fixed representation's coefficient functions on that subgroup are linear combinations of \(\cos t\) and \(\sin t\).

Thus the specified representation sector is essential.

### N27c — MATHEMATICS

1. **WELL FORMED?** YES. The copy-index basis and coefficient vectors are defined. The physical identification of the external overlap requires its stated identification of the two spaces.
2. **TRUE.** The conjugation, inverse, commutation and unitarity calculations are correct.
3. **M SAYS MORE.** The item derives the exact coordinate transformation. The DIFFERENCE line correctly identifies the unfixed matrix. It misses the distinction between a passive basis change and a physical transition.
4. **UNCARRIED.** The numerical bases, the transition identification \(T\), the physical selection of a mixing matrix and the assertion that a particular physical interaction performs this transformation.

For arbitrary copy multiplicity \(r\), take

\[
w'_k=\sum_{j=1}^rM_{jk}w_j,
\qquad M\in GL(r,\mathbb C).
\]

Then

\[
(w'_k)^\dagger=\sum_j\overline{M_{jk}}w_j^\dagger.
\]

Equality of the represented waves gives

\[
v=\overline M\,v',
\qquad
v'=(\overline M)^{-1}v.
\]

The result is valid for every positive integer \(r\). The document's \(r=3\) follows from N18b's fixed-space count.

**Explicit complex check**

Take

\[
M=\operatorname{diag}(i,1,1).
\]

Then

\[
\overline M=\operatorname{diag}(-i,1,1),
\]

\[
(\overline M)^{-1}=\operatorname{diag}(i,1,1).
\]

The first transformed term acquires the two factors \(-i\) and \(i\), whose product is \(1\). The wave is unchanged.

This verifies that the conjugation in N27c is necessary. It also independently exposes the first-factor conjugate-linearity missed in N18b.

**Commutation**

For every copy-index matrix \(A\),

\[
(A\otimes I_6)(I_3\otimes\rho_n(k))
=A\otimes\rho_n(k)
=(I_3\otimes\rho_n(k))(A\otimes I_6).
\]

The action on the six-dimensional representation and the action on the three-dimensional index commute.

**Orthonormal bases**

\[
(w'_k)^\dagger w'_\ell
=\sum_j\overline{M_{jk}}M_{j\ell}
=(M^\dagger M)_{k\ell}.
\]

Thus both bases are orthonormal exactly when

\[
M^\dagger M=I_3.
\]

In that case,

\[
(\overline M)^{-1}=M^\mathsf T.
\]

The overlap of two unitary matrices satisfies

\[
(U_u^\dagger U_d)^\dagger(U_u^\dagger U_d)
=U_d^\dagger U_uU_u^\dagger U_d
=I_3.
\]

This verifies unitarity. It does not identify which convention connects that overlap to the passive coefficient transformation for the particular external bases.

### N27d — NOT FIXED

1. **WELL FORMED?** YES.
2. **TRUE?** — No specific mixing matrix is selected anywhere in the supplied mathematics.
3. **AGREES.** The DIFFERENCE line correctly identifies this missing choice.
4. **UNCARRIED.** The numerical matrix entries, the two distinguished bases and the numerical energies mentioned in the quotation.

There are infinitely many possible invertible matrices, and infinitely many unitary ones even after imposing orthonormality. The count of three copies fixes matrix size only.

### N27e — NOT STATED ON FILE

1. **WELL FORMED?** YES, provided the question concerns a Geometry-wide number independent of wave sector.
2. **INTERNAL CHECK.** N18b gives multiplicity \(3\) for one representation family and \(0\) in its other winding residues. Neither establishes a universal number for the Geometry.
3. **SCOPE.** The quoted three twisted one-form patterns are an external assertion. No item here derives that count.
4. **FINDING.** No supplied item fixes a universal multiplicity. The external one-form calculation cannot be checked.

### N27f — NOT STATED ON FILE

1. **WELL FORMED?** YES. The missing state space, response quantity and dependence are identified.
2. **INTERNAL CHECK.** N18c raises the same issue. No other item supplies the missing response mechanism.
3. **SCOPE.** The quoted isolated inertia relation is present, and its derivation is absent.
4. **FINDING.** No contradiction with the absence of a mathematical response mechanism.

**Shared S27 DIFFERENCE assessment**

1. Correct as a statement of the model premise about dedicated coordinates.
2. Correct for the specified representation sector. The three-copy result is established directly by the fixed-basis argument.
3. Correct for a mathematical change of copy basis. A particular physical transition remains unspecified.
4. Correct concerning the absence of an inertia response calculation.
5. Correct concerning the omission of the last two earlier attributes and the absence of response mathematics.

The final list addition correctly includes N27d among the NOT FIXED items and identifies all six numbered NOT STATED ON FILE entries.

---

# A. Hidden premises and missing hypotheses

The following list distinguishes conventional mathematical inputs from missing model information.

| Item | Hidden premise, missing hypothesis or unresolved dependency | Consequence |
|---|---|---|
| N3b | A transported structure that fails to preserve the original coordinate chart requires a suitable bijection when \(d=4\). | Missing proof step. |
| N4b | Interchanging the physical event labels requires \(c\ne0\). | The theorem states the condition. Its physical satisfaction depends on the unavailable definition of \(C\). |
| N5b | Fixed-dimensional manifolds with the usual chart convention are intended. | The proof uses open Euclidean chart domains. |
| N5c | Invariance of domain, compactness properties and continuum cardinality of nonempty manifold charts. | Valid mathematical inputs. |
| N6a | Closed-subgroup theorem, matrix exponential determinant formula and elementary spectral facts. | Valid mathematical inputs. |
| N9f | The Lie-group topology is Hausdorff and second countable. Local neighbourhoods may be shrunk to coordinate neighbourhoods. | Standard manifold facts supporting the quotient proof. |
| N9g | Spectral theorem for unitary matrices and finite-dimensional compactness. | Valid mathematical inputs. |
| N9h | Smooth local representatives and cube roots. | Supplied by the covering properties. |
| N11b | Path-lifting theorem. | Explicitly cited mathematical input. |
| N11d | Multiplication that adds movement requires an unused factor and an appropriate loop basepoint. | Unqualified extension is false. |
| N11e | The codomain of \(F\) supports the indicated multiplicative scalar action. | The formula otherwise lacks a defined operation. |
| N12 | The finite-leg product is ordered and interpreted in \(G\). | Explicitly supplied, with valid empty-product treatment. |
| N13b | Length means the positive square root of the quadratic form. | Explicitly applied correctly here. |
| N15a | The opening occurrence of “lengths” uses the squared-length expression. | Literal length claim is false. |
| N15a | Positive symmetric matrices describe inner products relative to a fixed basis. | Required for the parameter count and rotation calculation. |
| N15b | Hermitian colour coefficients use N13a's normalized basis. | Necessary for the exact value of \(Y^\mathsf TY\). |
| N15b | The origin and physical purpose of the numerical constants are external. | Only the conditional matrix calculation is established. |
| N16b | Equality on every equivalence class. | Explicit and sufficient. |
| N17b | The generator conditions hold for every \(g\). | Required to extend the transformation to products. |
| N17c | The source's one-form instruction is interpreted by pullback. | Explicitly identified as this document's reading. |
| N17c | A metric-induced norm is intended for the complex one-form. | Required for the norm argument. |
| N18b | A conjugate-linear first argument cannot define the printed complex tensor-product map. | The map fails before injectivity can be considered. |
| N18b | The representation matrices span the full matrix algebra. | Proved in the document. |
| N21c | “Direction gives a closed path” concerns the exponential trajectory in that direction. | Essential for the nonperiodic-direction claim. |
| N22 | Invariance of dimension, the fundamental group of a torus and simple connectedness of \(SU(3)\). | Valid mathematical inputs. |
| N23b | The rides are interpreted as tori and movement refers to the original factor coordinates. | Both restrictions are stated. |
| N24b | The product topology and covering-space lifting theorem. | Sufficient and available within the mathematical setting. |
| N25b | The quotient differential is invertible. | Proved through N9f. |
| N26b | Dependence of an individual spin vector requires a nonzero transverse component. | Omitted exception to its general wording. |
| N27c | The physical labels are identified with the representation action and the external bases share an identification. | The representation commutation is proved. The physical identification is conditional. |

No standard physical law is needed for these mathematical conclusions.

---

# B. Generality and approximations

## B1. Results that hold in the general mathematical case

The following results are genuinely general within their declared settings.

- N4b holds for all nonzero real scaling constants.
- N5b proves the product dimension formula for arbitrary finite manifold dimensions.
- N5c's compactness obstruction holds for every nonempty compact manifold without boundary of positive dimension mapping injectively into Euclidean space of the same dimension.
- N6a proves \(\dim SU(n)=n^2-1\) for every \(n\ge1\).
- N9f's covering construction extends to arbitrary finite subgroups of Lie groups acting by translations.
- N11b applies to every continuous path with the stated endpoint conditions.
- N11c covers all integer exponents.
- N11e covers every finite repetition and every generator product.
- N12 covers every finite number of legs, including zero.
- N15a's invariant-form argument applies generally to a nontrivial rotation plane with a fixed complement, subject to the rotation not being a half-turn.
- N15b's rank-one inverse identity extends to arbitrary finite matrix dimensions with nonzero denominators.
- N16b applies to arbitrary equivalence relations.
- N17c's scalar argument applies to every unitary character.
- N18b's matrix-span argument extends to the indicated defining representations for arbitrary matrix size, with the fixed-space dimension determined separately.
- N21c's commuting-subspace bound for \(\mathfrak{su}(n)\) is \(n-1\).
- N23b's independent-loop result applies to arbitrary products.
- N24b's product-cover argument applies to arbitrary event topological spaces.
- N27c's basis transformation works for arbitrary positive copy multiplicity.

## B2. Claims requiring narrower scope

| Item | Generality finding |
|---|---|
| N3b | The \(d=4\) transported-structure argument needs a deliberate choice of bijection. |
| N5b | The numbers 13 and 16 arise from the specified event and internal dimensions. |
| N9–N11 | The exact nine-element return classification belongs to this particular \(H\). An arbitrary finite subgroup need not have exponent three or the same support classification. |
| N11d | Arbitrary multiplication by a nonconstant closed loop does not guarantee additional movement or preservation of the return. |
| N13–N15 | The 56-parameter count applies to metrics invariant under the specified left action. It does not count every Riemannian metric. |
| N15b | The numerical example depends on the stated positive \(\alpha\) and nonzero mixed vector components. |
| N17 | A twisted function descends as an ordinary scalar if its character is trivial or the function is zero. |
| N18b | The multiplicities \(3\) and \(0\) belong to the specified representation family. |
| N21c | The nonperiodic example concerns one-parameter exponential motion. Arbitrary closed curves can have other prescribed initial tangents. |
| N23a | A basis of periodic directions does not establish torus topology. |
| N24 | Continuous paths and finite-step paths are distinct mathematical constructions. No correspondence between them is supplied. |
| N26b | Transverse spin directions vary with representative. The diagonal spin direction is fixed. |
| N27b | Winding congruence by itself does not restrict all quotient functions to an 18-dimensional coefficient space. |
| N27c | A passive basis change preserves the represented wave. A specified physical transition requires additional mathematics. |

## B3. Approximation and precision findings

| Location | Printed quantity | Check |
|---|---|---|
| Section 0 | Cube roots and powers | Exact. |
| N3–N6 | Dimensions | Exact integers. |
| N9–N12 | Group orders, residues, returns and periods of repetition | Exact. |
| N13–N15a | Metric coefficients, rotation angle and parameter counts | Exact. |
| N15b | \(506,\ 140098,\ 12/73\) and radical formulas | Treated exactly as supplied. Their external origin cannot be verified. |
| N15b | \(Y^\mathsf TY\) of order \(10^{10}\) | Correct order of magnitude. Exact enclosure supplied above. |
| N15b | Double-precision failure | Independently reproduced. Exact algebra gives zero residual. |
| N15d | \(10\ \mathrm{meV}\) | Hypothetical input. No uncertainty supplied. |
| N15d | \(17.1\ \mu\mathrm m/\mathrm{rad}\) | Three-significant-digit external estimate. Deriving data absent. |
| N15d | \(1.16\ \mathrm{pm}/\mathrm{rad}\) | Three-significant-digit external estimate. Deriving data absent. |
| N18b | \(3\cdot6=18\) | Exact. |
| N21c | \(4\pi,\ 4\sqrt3\pi,\ 2\pi\) | Exact. |
| N22–N27 | Dimensions and matrix sizes | Exact integers. |

No rounded radius was used in any calculation in this check.

The mathematical inequalities actually present are exact. In particular,

\[
x^\mathsf TMx\ge\alpha x^\mathsf Tx>0
\]

in N15b follows exactly from the given positive \(\alpha\) and nonzero \(x\).

---

# C. Consistency

## C1. Direct mathematical inconsistencies

### 1. N13a and N13b against N15a

N13a identifies the quadratic expression as squared length. N13b takes its square root for speed. N15a calls the quadratic expression length.

The scale factors \(2\) and \(4\) for a doubled unit vector distinguish them exactly.

### 2. N18b against its own tensor-product assertion

The formula is conjugate-linear in \(w\). The domain is the ordinary complex tensor product.

Equal tensors receive unequal function values. The failure occurs independently of the group calculation.

### 3. N18b against the conjugation explicitly used in N27c

N27c correctly derives

\[
(w'_k)^\dagger=\sum_j\overline{M_{jk}}w_j^\dagger.
\]

That same conjugation prevents the N18b formula from being balanced over the ordinary complex tensor product.

The fixed-basis arguments in both items agree.

### 4. N15a(ii) against the unrestricted individual-direction wording of N26b

N15a proves that the diagonal spin direction is fixed. N26b states general representative dependence of a single spin direction without that exception.

The three-subspace result is consistent with N15a.

### 5. N11d against its own loop-extension assertion

The classification correctly distinguishes required movement from optional movement. The unrestricted claim that multiplication adds a factor fails by cancellation and, for loops with other basepoints, by conjugation.

### 6. S16 DIFFERENCE against N17c

S16 DIFFERENCE (2) treats the twisted kinds as incapable of being ordinary quotient maps. N17c explicitly proves that the zero function descends.

The scalar of S17(d) also descends.

## C2. Label and scope inconsistencies

- N9a is labelled DEFINITION and contains a mathematical equivalence-relation proof. That proof is correct.
- N13a is labelled DEFINITION and contains mathematical assertions about bases and normalization. The basis assertions are correct.
- N16c is labelled DEFINITION and contains mathematical counting assertions. They are correct.
- N23a is labelled DEFINITION and contains a dimension calculation. It is correct.
- N24a is labelled DEFINITION and contains a product-topology theorem. It is correct.
- N24c is labelled DEFINITION by reference. The definition is unavailable within the supplied document.
- N27b is labelled DEFINITION and contains a uniqueness theorem. Its fixed-representation proof is available in N18b.
- N3b contains a conditional chart premise while N1c and section 11 describe the source choice as absent. This is consistent because the present document expressly introduces the condition.
- N2a names seven spaces while N2b selects a single quotient. The explicit supersession distinguishes the two premises.
- N15c leaves the unique metric unfixed, while N25's DIFFERENCE says the chosen mathematics has a metric. Existence and selection must remain distinct.
- N18a and N27a contain attribute-allocation premises that do not follow from dimension arithmetic alone.

## C3. Apparent contradictions that the mathematics resolves

The following pairs are consistent.

1. **N9h(a),(b) and N9h(c).** The original quotient identification is linked, and the underlying smooth manifold admits the displayed product decomposition.
2. **N11d and N23b.** Single-factor closed paths exist when their lifts close. A nonidentity return requires at least two factors.
3. **N16a and N17c.** An ordinary quotient scalar and a nonzero twisted scalar are different mathematical field types.
4. **N18a and N18b.** The absence of dedicated flavour coordinates is compatible with a three-dimensional coefficient multiplicity.
5. **N21c(i),(ii),(iii).** A basis of twelve periodic generators, other nonperiodic generators, and a maximum of four independent commuting generators coexist.
6. **N26a and N9h.** A representative-independent splitting of tangent subspaces does not imply a factor-by-factor quotient.
7. **N27b and N27c.** Unique coefficients in a fixed basis are compatible with different coefficient lists after changing that basis.

---

# Appendix D. Open Gaps and What Is Required to Close Each

| Exact gap | Why it matters | Current status | What closes it |
|---|---|---|---|
| N3b, transported structure for \(d=4\) | The claimed alternative-chart construction covers every positive dimension. | Existence is true. The supplied proof omits this case. | An explicit bijection whose transition with the original chart is not a diffeomorphism. Such a witness was given above. |
| N11d, conditions on loop multiplication | Determines whether the resulting path gains movement and preserves its return. | The unrestricted assertion has counterexamples. | Establish constancy of the factor being augmented and the appropriate identity-based loop condition, or analyze the resulting endpoint conjugation explicitly. |
| N15a, length and squared length | Determines the scaling of the metric quantity. | Quadratic-form classification is proved. Literal length scaling fails. | Distinguish the quadratic form from its associated norm throughout the argument. |
| N18b, complex tensor balance | Determines whether the proposed map exists. | The ordinary tensor-product map fails. The multiplicity proof survives. | Account for conjugate-linearity in the first factor and verify the resulting balanced map. |
| N26b, fixed spin direction | Determines the exact representative dependence. | The three subspaces are invariant. Individual vectors divide into fixed and rotating cases. | Use the full adjoint calculation for \(w=0\) and \(w\ne0\), established above. |
| N15d, numerical radii | Determines the numerical internal metric scale. | Only two rounded conditional estimates appear. | Supply the original equations, all inputs, their units, uncertainties and the hypothetical partner assumption. |
| N17 and N27e, wave type and multiplicity | Determines which representation calculation applies. | The scalar sector is checked. The external twisted one-form count is unavailable. | Supply its field space, transformation action and complete fixed-space calculation. |
| N24c–N24d, path contributions | Determines the mathematical meaning of taking all paths. | The continuous domain and covering are established. | Supply the referenced contribution formula, finite state set, transition table and the mathematical connection to the continuous construction. |
| N26c, meaning of carrying an attribute | Determines the link between tangent directions and attribute values. | Tangent subspaces and one representation family are established. | Supply the mathematical map or dependence that specifies that link. |
| N27c–N27d, distinguished mixing | Determines the particular transformation between selected physical bases. | General basis transformation is proved. | Supply the bases, their identification and the calculation determining the matrix entries. |
| N18c and N27f, response of the whole | Determines the mathematical content of the inertia clause. | The isolated quoted relation supplies no response mechanism. | Specify the states of the whole, the changing quantity and the derived dependence governing its response. |

**Final verdict register**

| Verdict | Items |
|---|---|
| TRUE | N4b, N5a, N5b, N5c, N6a, N9b, N9c, N9d, N9e, N9f, N9g, N9h, N9i, N11b, N11c, N11e, N12, N13b, N15b, N16b, N17b, N17c, N21b, N21c, N22, N23b, N24b, N25b, N26a, N27c |
| FALSE | N11d, N15a, N18b, N26b |
| TRUE BUT THE PROOF HAS A GAP | N3b |

**68 items checked — 35 labelled MATHEMATICS: 30 TRUE, 4 FALSE, 1 TRUE BUT THE PROOF HAS A GAP.**