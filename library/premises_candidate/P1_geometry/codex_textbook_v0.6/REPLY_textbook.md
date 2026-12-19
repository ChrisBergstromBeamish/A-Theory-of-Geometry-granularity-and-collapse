# Textbook comparison of The Geometry, version 0.6

**Scope:** Section 0 and all 75 numbered N items, including the six primed items. The S sentences, the DIFFERENCE passages and the accounts of earlier checks are excluded.

I have used only the supplied message and mathematical and physical knowledge from memory. I have not accessed any files or external sources.

There are **two distinct comparisons** throughout this report.

1. Whether textbook mathematics gives the same result for the mathematical objects specified in the document.
2. Whether textbook physics assigns those objects the same physical role.

The distinction is particularly important for \(H\), \(G/H\), the metric, the returns and the multiplicities of the waves.

## 1. Premises, provenance and comparison conventions

### 1.1 Premise table

| Reference | Premise or input | Provenance | Use in this comparison |
|---|---|---|---|
| N1a | \(E=\mathbb R\times\mathbb R^3\) | MODEL PREMISE | Event set |
| N2b, N3a, N7 | \(E\times G/H\) | MODEL PREMISE | Total space |
| Section 0, N9a | \(G,\zeta,h_1,h_2,H,\pi\) | Definitions supplied in the document | Exact mathematical objects |
| N3b | Global smooth chart on \(E\) | Explicit conditional premise | Dimension and continuity results |
| N13a | Orthogonal metric with three positive lengths | Definition | One specified metric |
| N15a | General positive, left-invariant metric | DERIVED from the specified quotient | Metric comparison |
| N18a, N27a | Allocation of the sixteen directions | MODEL PREMISE | Physical interpretation |
| N17a, N18b | Specified transformations of functions | Definitions and conditional mathematics | Representation comparison |
| Textbooks and original papers below | Independent comparison statements | IMPORT | Comparison only |
| Instrumental observations | None supplied as numbered items | — | No numerical observational test performed |

The Geometry is taken as the premise specified by the author. No textbook premise is used to establish any part of it.

### 1.2 Verdict conventions

- **AGREES** means the mathematical statement or definition is the same.
- **AGREES IN A SPECIAL CASE** means an identified restriction, specialization or specified mathematical construction gives the agreement. The restriction is stated in the block.
- **DISAGREES** requires incompatible mathematical statements about the same object under the same conditions.
- **SILENT** means there is no textbook counterpart to the specific construction or physical identification. A familiar mathematical ingredient alone does not establish that counterpart.
- **THE DOCUMENT STATES NOTHING** is used for the specified NOT FIXED and NOT STATED ON FILE items.
- **NOT COMPARED IN THIS RUN** applies to the excluded subject. Where an item contains several distinct subjects, that exclusion applies to the relevant part.

Section 11 contains a separate register of omissions. I address it separately without counting its eleven entries as additional N items.

### 1.3 Principal references

The abbreviations below identify the sources used in the individual blocks. References marked *from memory* have not been independently checked in this run.

| Key | Reference |
|---|---|
| **SR** | A. Einstein, *On the Electrodynamics of Moving Bodies* (1905), §§1–3. E. F. Taylor and J. A. Wheeler, *Spacetime Physics*, 2nd ed., chapters 1–3. |
| **SI** | BIPM, *The International System of Units*, 9th ed., §2.2 and Table 1. |
| **QM** | J. J. Sakurai and J. Napolitano, *Modern Quantum Mechanics*, 3rd ed., chapters 1–3. |
| **SPIN** | E. P. Wigner, *On Unitary Representations of the Inhomogeneous Lorentz Group*, Annals of Mathematics **40** (1939), 149–204. S. Weinberg, vol. I, §2.5. |
| **PART** | D. Griffiths, *Introduction to Elementary Particles*, 2nd ed., chapters 4, 7, 9–11. |
| **GLOBAL** | D. Tong, JHEP **07** (2017), 104, §§2–3. |
| **MIX** | M. Kobayashi and T. Maskawa, Progress of Theoretical Physics **49** (1973), 652–657. Griffiths, chapter 10. |
| **TOPO** | J. Munkres, *Topology*, 2nd ed., §§15–19, 23 and 26. |
| **COVER** | A. Hatcher, *Algebraic Topology*, §§1.1, 1.3 and 2.B, including Proposition 1.30. |
| **SMOOTH** | J. M. Lee, *Introduction to Smooth Manifolds*, 2nd ed., chapters 1, 3, 7 and 21. |
| **LIE** | B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., chapters 1–3 and 13. |
| **GEOM** | M. Nakahara, *Geometry, Topology and Physics*, 2nd ed., chapters 5, 7, 9 and 10. |
| **METRIC** | M. P. do Carmo, *Riemannian Geometry*, chapters 1 and 7. S. Kobayashi and K. Nomizu, *Foundations of Differential Geometry*, vol. II, chapter X. |
| **REP** | F. Peter and H. Weyl, Mathematische Annalen **97** (1927), 737–755. G. B. Folland, *A Course in Abstract Harmonic Analysis*, chapter 5. |
| **PATH** | R. P. Feynman, *Space-Time Approach to Non-Relativistic Quantum Mechanics*, Reviews of Modern Physics **20** (1948), 367–387, §§2–4. |
| **LIMIT** | H. F. Trotter, Proceedings of the American Mathematical Society **10** (1959), 545–551. |
| **REL** | R. P. Feynman, *The Theory of Positrons*, Physical Review **76** (1949), 749–759. J. Schwinger, Physical Review **82** (1951), 664–679. |
| **MULTI** | J. S. Dowker, Journal of Physics A **5** (1972), 936–943. General applicability of the covering-space construction from memory. |
| **RANK** | J. Sherman and W. J. Morrison, Annals of Mathematical Statistics **21** (1950), 124–127. |

The mathematical references establish the mathematics used in textbook physics. They do not establish a physical identification of the document's particular internal space.

---

# 2. Section 0 — The setting and symbols

## 2.1 Events

The special-relativistic textbook construction uses an affine space \(A\) modelled on a four-dimensional real vector space \(V\).

\[
A-A=V,\qquad V\simeq\mathbb R^4.
\]

In an inertial coordinate system,

\[
X=(ct,x,y,z).
\]

With one conventional choice of sign,

\[
\eta=\operatorname{diag}(-1,1,1,1),
\]

and

\[
\eta(\Delta X,\Delta X)
=-c^2(\Delta t)^2
 +(\Delta x)^2+(\Delta y)^2+(\Delta z)^2.
\]

The document's event set agrees with the coordinate set. Its event premise does not include all the additional textbook structure.

**Source:** SR. The explicit affine formulation is from memory.

## 2.2 Spin

For a massive particle of spin \(j\), the textbook rotation group acting on its spin amplitudes is represented through

\[
SU(2)\longrightarrow SO(3),
\]

with kernel

\[
\{I_2,-I_2\}.
\]

The irreducible complex representation has dimension

\[
2j+1,\qquad j=0,\frac12,1,\frac32,\ldots.
\]

For \(j=\frac12\),

\[
D^{(1/2)}(S)=S,\qquad S\in SU(2).
\]

Consequently,

\[
\dim_{\mathbb R}SU(2)=3,\qquad
\dim_{\mathbb C}V_{1/2}=2.
\]

The textbook also connects spin transformations to transformations of spacetime and momentum through the relativistic representation construction.

**Sources:** SPIN, QM.

## 2.3 Colour

The textbook colour group is

\[
SU(3)_C.
\]

For a quark triplet,

\[
v\in\mathbb C^3,\qquad v\longmapsto Uv.
\]

For its conjugate representation,

\[
v\longmapsto\overline Uv.
\]

The adjoint representation has real dimension eight.

\[
X\longmapsto UXU^{-1},
\qquad X\in\mathfrak{su}(3).
\]

**Source:** PART, chapter 9.

## 2.4 Electric charge

Choose the integer normalization

\[
n=\frac{3Q}{e_+},
\]

where \(e_+>0\) is the elementary charge magnitude.

Then

\[
u=e^{i\theta}\in U(1),\qquad
\rho_n(u)=u^n.
\]

In this normalization,

\[
n_u=2,\quad n_d=-1,\quad n_e=-3,\quad n_\nu=0.
\]

The group has one real dimension. Each irreducible complex representation has complex dimension one.

**Sources:** PART, chapters 7 and 11. LIE.

## 2.5 The product and its quotient

The spin, colour and electric transformations can act together as

\[
\rho_{j,C,n}(S,U,u)
=D^{(j)}(S)\otimes D_C(U)\,u^n.
\]

For the representations used in N17e and N18b, the textbook mathematics therefore contains the same product-group representations.

The familiar electroweak and colour group has a different interpretation of its \(SU(2)\) factor.

Using integer hypercharge \(\widehat Y=6Y\), its covering product is

\[
G_{\rm SM}
=SU(3)_C\times SU(2)_L\times U(1)_{\widehat Y},
\]

with

\[
\frac{Q}{e_+}=T_L^3+\frac{\widehat Y}{6}.
\]

The global group can be written

\[
G_{\rm SM}/\Gamma,
\]

where

\[
\Gamma\leq
\left\langle
(\zeta I_3,-I_2,e^{i\pi/3})
\right\rangle
\simeq\mathbb Z/6.
\]

The possible orders of \(\Gamma\) are

\[
1,\quad 2,\quad 3,\quad 6.
\]

This \(SU(2)_L\) acts on weak doublets. It is distinct from the spin \(SU(2)\) in the document.

**Source:** GLOBAL.

### The exact common subgroup in the document's notation

For colour and electric transformations on the ordinary particle representations, consider

\[
h_2=(I_2,\zeta I_3,\zeta).
\]

On a colour triplet with \(n\equiv2\pmod3\),

\[
\rho_n(h_2)=\zeta^{n+1}I_6=I_6.
\]

On a colour singlet with \(3\mid n\),

\[
\rho_n(h_2)=\zeta^nI_2=I_2.
\]

Thus the colour–electric identification

\[
\langle h_2\rangle\simeq\mathbb Z/3
\]

has an exact textbook counterpart in the common kernel of these representations.

The full subgroup

\[
H=\langle h_1,h_2\rangle
\]

has a different mathematical role.

Indeed,

\[
\rho_{-3}(h_1)=
\begin{pmatrix}
\zeta&0\\0&\zeta^{-1}
\end{pmatrix}
\neq I_2
\]

on the lepton doublet of spin amplitudes, and

\[
\rho_2(h_1)
=\operatorname{diag}(\zeta^2,1)\otimes I_3
\neq I_6
\]

on the quark amplitudes.

A stabilizer of a point need not be the kernel of an action. This distinction determines several verdicts below.

---

# 3. Item-by-item comparison

## Section 1 — A1 and A2

### N1a — MODEL PREMISE

**1. Textbook statement**

In any global inertial coordinate system,

\[
X\leftrightarrow(t,\mathbf x)
\in\mathbb R\times\mathbb R^3.
\]

Source: SR.

**2. AGREES.**

Dictionary:

\[
E\leftrightarrow A
\]

after choosing an origin and inertial coordinates,

\[
(t,x,y,z)_{\rm document}
=(t,x,y,z)_{\rm textbook}.
\]

The agreement concerns the event set and its coordinate count.

**3. Kind:** The four-dimensional spacetime description is a physical postulate. The coordinate ordering is a definition.

---

### N1b — DEFINITION

**1. Textbook statement**

\[
t:E\to\mathbb R,\qquad
x_i:E\to\mathbb R,\quad i=1,2,3,
\]

with

\[
x^0=ct.
\]

Source: SR.

**2. AGREES.**

Dictionary:

\[
s=x^0,\qquad (x,y,z)=(x^1,x^2,x^3).
\]

**3. Kind:** Coordinate definitions.

---

### N1c — NOT STATED ON FILE

**1. Textbook statement**

For the special-relativistic flat spacetime construction,

\[
A\simeq\mathbb R^4
\]

with the usual topology, smooth affine structure and metric

\[
\eta=-c^2dt^2+dx^2+dy^2+dz^2.
\]

An orientation can be specified by

\[
dt\wedge dx\wedge dy\wedge dz.
\]

A time orientation selects one of the two connected components of

\[
\{v:\eta(v,v)<0\}.
\]

Sources: SR, GEOM. Explicit orientation formulation from memory.

**2. THE DOCUMENT STATES NOTHING.**

The excluded treatment of the metric is **NOT COMPARED IN THIS RUN**.

**3. Kind:** Mathematical structure specified in the special-relativistic spacetime postulate, together with orientation conventions.

---

### N2a — DEFINITION

**1. Textbook statement**

SILENT on the particular seven-space expression

\[
M^3+M^1+K_Q+K_S+K_C+K_F+K_I+K_G+K_E
\]

with the document's meaning of \(+\).

Textbooks separately use representation spaces such as

\[
V_{\rm spin},\quad V_{\rm colour},\quad
V_{\rm generation}
\]

and numerical parameters such as \(m\) and \(Q\).

Sources: QM, PART.

**2. SILENT.**

**3. Kind:** The separate textbook representation spaces are definitions within the particle description. There is no counterpart to the particular seven-space declaration.

---

### N2b — MODEL PREMISE

**1. Textbook statement**

SILENT on the physical assignment

\[
E\times
\frac{SU(2)_{\rm spin}\times SU(3)_C\times U(1)_Q}
{\langle h_1,h_2\rangle}.
\]

The general mathematical construction of a product over \(E\) is

\[
p:E\times K\to E,\qquad p(X,\xi)=X.
\]

Source: GEOM, chapter 9.

**2. SILENT.**

The general product construction contains no textbook identification of the specified \(G/H\) as the physical internal point over every event.

**3. Kind:** The general product is a mathematical definition. The particular physical assignment has no textbook counterpart.

---

## Section 2 — The Geometry and its dimension

### N3a — MODEL PREMISE

**1. Textbook statement**

SILENT on the exact physical point space

\[
\{(X,\xi):X\in E,\ \xi\in G/H\}
\]

with the document's \(H\).

For a trivial bundle with fibre \(K\),

\[
p^{-1}(X)=\{X\}\times K.
\]

Source: GEOM, chapter 9.

**2. SILENT.**

**3. Kind:** The bundle expression is a mathematical definition. The specified physical choice of \(K\) has no textbook counterpart.

---

### N3b — MATHEMATICS

**1. Textbook statement**

For smooth manifolds,

\[
\dim(A\times B)=\dim A+\dim B.
\]

For nonempty open sets

\[
U\subset\mathbb R^m,\qquad V\subset\mathbb R^n,
\]

a homeomorphism \(U\to V\) requires

\[
m=n.
\]

Also,

\[
|\mathbb R^d|=|\mathbb R|
\]

for every finite integer \(d\geq1\).

Sources: SMOOTH, chapter 1. COVER, §2.B. The cardinality result is from memory.

**2. AGREES IN A SPECIAL CASE.**

With the stated chart premise,

\[
A=E,\quad B=G/H,\quad
\dim A=4,\quad \dim B=12,
\]

so

\[
\dim(E\times G/H)=16.
\]

The transport of structure by a bijection and the discontinuity of the stated point exchange agree with the general topology.

The specific sixteen-dimensional physical assignment remains N3a.

**3. Kind:** Derived from the definitions of manifolds and product charts, invariance of dimension and the stated chart premise.

---

## Section 3 — Events and number of arguments

### N4a — DEFINITION

**1. Textbook statement**

\[
x^0=ct,\qquad
X=(ct,x,y,z).
\]

Source: SR.

**2. AGREES.**

The coordinate permutation is

\[
(ct,x,y,z)\longleftrightarrow(x,y,z,ct).
\]

**3. Kind:** Definition of a time coordinate measured in length units.

---

### N4b — MATHEMATICS

**1. Textbook statement**

For the linear map

\[
L_c=\operatorname{diag}(1,1,1,c),
\]

\[
\det L_c=c,
\]

and

\[
L_c^{-1}=\operatorname{diag}(1,1,1,c^{-1})
\]

exists exactly when \(c\neq0\).

Source: Elementary linear algebra, from memory.

**2. AGREES.**

\[
s=ct,\qquad t=s/c.
\]

For \(c=0\),

\[
\operatorname{im}L_0=\mathbb R^3\times\{0\}.
\]

**3. Kind:** Derived mathematical result from linear algebra.

---

### N4c — DEFINITION

**1. Textbook statement**

The SI definition gives

\[
c=299\,792\,458\ {\rm m\,s^{-1}}
\]

exactly.

Source: SI.

**2. AGREES.**

The dictionary is

\[
C=c
\]

for the specified speed. The register's A6 is unavailable, so its separate numerical contents cannot be checked.

**3. Kind:** The symbol is a definition. The numerical value in SI units is fixed by definition. Its invariant role in special relativity belongs to that theory's postulates.

---

### N5a — MATHEMATICS

**1. Textbook statement**

\[
\dim_{\mathbb R}U(1)=1,\qquad
\dim_{\mathbb R}SU(n)=n^2-1.
\]

For a closed subgroup \(H\) of a Lie group \(G\),

\[
\dim(G/H)=\dim G-\dim H.
\]

Sources: LIE, SMOOTH, chapter 21.

**2. AGREES IN A SPECIAL CASE.**

Here \(H\) is finite, so

\[
\dim H=0,
\]

and

\[
\dim G/H=1+3+8=12.
\]

The dimension is the dimension of the specified manifold.

**3. Kind:** Derived from the Lie algebra dimensions and the smooth quotient theorem.

---

### N5b — MATHEMATICS

**1. Textbook statement**

\[
\dim(A\times B)=\dim A+\dim B.
\]

At fixed spatial coordinates,

\[
\dim\bigl(\{(x_0,y_0,z_0)\}\times\mathbb R\bigr)=1.
\]

Source: SMOOTH, chapter 1.

**2. AGREES IN A SPECIAL CASE.**

For \(B=G/H\) of dimension twelve and the chart premise of N3b,

\[
4+12=16,\qquad 1+12=13.
\]

The non-product chart example also agrees with the definition of a smooth atlas.

**3. Kind:** Derived from product charts and the stipulated dimensions.

---

### N5c — MATHEMATICS

**1. Textbook statement**

For any nonempty compact \(d\)-manifold without boundary, \(d>0\), there is no continuous injection

\[
M\longrightarrow\mathbb R^d.
\]

Indeed, invariance of domain would make its image open. Compactness would make its image closed and bounded.

Sources: COVER, §2.B. TOPO, §§23 and 26.

**2. AGREES IN A SPECIAL CASE.**

\[
M=G/H,\qquad d=12.
\]

The number of representatives is additionally fixed by

\[
|H|=9.
\]

Set-theoretic labelling by twelve real numbers and continuous coordinates are distinct mathematical constructions.

**3. Kind:** Derived from compactness, connectedness of Euclidean space and invariance of domain.

---

### N6a — MATHEMATICS

**1. Textbook statement**

\[
SU(n)=
\{A\in M_n(\mathbb C):A^\dagger A=I,\ \det A=1\},
\]

\[
\mathfrak{su}(n)=
\{X:X^\dagger=-X,\ \operatorname{tr}X=0\}.
\]

Consequently,

\[
\dim_{\mathbb R}\mathfrak{su}(n)
=n+n(n-1)-1=n^2-1.
\]

For \(n=3\),

\[
(3-1)+3(3-1)=2+6=8.
\]

Also,

\[
SU(2)\simeq S^3,\qquad U(1)\simeq S^1.
\]

Source: LIE, chapters 1–3.

**2. AGREES.**

The document's matrices and real dimension counts are the standard ones, including the first-column parametrization of \(SU(2)\).

**3. Kind:** Definitions of the matrix groups and results derived by differentiation, dimension counting and explicit smooth parametrization.

---

## Section 4 — The internal space

### N7 — MODEL PREMISE

**1. Textbook statement**

SILENT on the specific universal physical fibre

\[
K=G/H
\]

for the document's nine-element \(H\).

For a product bundle,

\[
p^{-1}(X)\simeq K
\]

for every \(X\).

Source: GEOM, chapter 9.

**2. SILENT.**

**3. Kind:** The general bundle statement follows from its definition. The specific physical assignment has no textbook counterpart.

---

### N9a — DEFINITION

**1. Textbook statement**

For an arbitrary subgroup \(H\leq G\), the left coset space is

\[
G/H=\{gH:g\in G\}.
\]

The familiar colour–electric identification has generator

\[
(I_2,\zeta I_3,\zeta)
\]

in the document's normalization.

Sources: LIE, GLOBAL. The conversion to the document's normalization follows from the representations in Section 2.5 of this report.

There is no corresponding textbook physical identification by the additional element

\[
(\Delta,\zeta I_3,1).
\]

**2. SILENT.**

The specific definition of the physical nine-element identification has no complete textbook counterpart.

**3. Kind:** Cosets are a mathematical definition. The colour–electric common kernel is derived from the transformation of the particle representations.

---

### N9a′ — MATHEMATICS

**1. Textbook statement**

For every subgroup \(H\leq G\),

\[
g\sim g'
\iff g^{-1}g'\in H
\]

defines an equivalence relation.

Source: LIE, chapter 1. Elementary group theory, from memory.

**2. AGREES.**

\[
g'=gh\iff g^{-1}g'=h\in H.
\]

**3. Kind:** Derived from the identity, inverse and closure properties of a subgroup.

---

### N9b — MATHEMATICS

**1. Textbook statement**

\[
\zeta=e^{2\pi i/3},\qquad
|\zeta|=1,\qquad \zeta^3=1.
\]

Hence

\[
\det\operatorname{diag}(\zeta,\zeta^{-1})=1,
\]

\[
\det(\zeta I_3)=\zeta^3=1.
\]

Source: LIE, definitions of \(SU(n)\) and \(U(1)\).

**2. AGREES.**

The stated matrices satisfy exactly the defining conditions of the respective textbook groups.

**3. Kind:** Derived from the definitions and elementary complex arithmetic.

---

### N9c — MATHEMATICS

**1. Textbook statement**

For direct products,

\[
(A,B,u)(C,D,v)=(AC,BD,uv).
\]

For commuting elements \(a,b\),

\[
a^rb^s=b^sa^r.
\]

Source: LIE, chapter 1.

**2. AGREES.**

Applying the direct-product multiplication to the specified matrices gives exactly

\[
h_1^ah_2^b
=(\Delta^a,\zeta^{a+b}I_3,\zeta^b),
\]

\[
h_1h_2=h_2h_1,\qquad h_1^3=h_2^3=e.
\]

**3. Kind:** Derived group identities.

---

### N9d — MATHEMATICS

**1. Textbook statement**

If commuting elements \(a,b\) have order three and

\[
\langle a\rangle\cap\langle b\rangle=\{e\},
\]

then

\[
\langle a,b\rangle
\simeq\mathbb Z/3\times\mathbb Z/3.
\]

Source: Elementary finite-group theory, from memory.

**2. AGREES IN A SPECIAL CASE.**

The specified \(h_1,h_2\) meet the hypotheses because the spin and electric entries separately determine their exponents modulo three.

Therefore,

\[
H\simeq(\mathbb Z/3)^2,\qquad |H|=9.
\]

The physical choice of this subgroup is specific to the document.

**3. Kind:** Derived from the internal direct-product theorem for groups.

---

### N9e — MATHEMATICS

**1. Textbook statement**

The right action of \(H\) on \(G\) is free:

\[
gh=g\Longrightarrow h=e.
\]

For finite \(H\),

\[
|\pi^{-1}(gH)|=|H|.
\]

Source: SMOOTH, chapter 21.

**2. AGREES IN A SPECIAL CASE.**

For the document's \(H\),

\[
|\pi^{-1}(\xi)|=9.
\]

Path-connectedness of \(G\) gives paths to each representative.

**3. Kind:** Derived from cancellation, the coset definition and path-connectedness.

---

### N9f — MATHEMATICS

**1. Textbook statement**

A free smooth action of a finite group on a smooth manifold gives a smooth quotient with a covering projection.

Locally,

\[
\pi^{-1}(U)=\coprod_{h\in H}U_h,
\qquad
\pi|_{U_h}:U_h\to U
\]

is a diffeomorphism.

Source: SMOOTH, chapter 21. COVER, §1.3.

**2. AGREES IN A SPECIAL CASE.**

The specified action has nine elements and acts freely. Thus

\[
\deg\pi=9,\qquad \dim G/H=12.
\]

The local transition

\[
\phi_2\circ R_h\circ\phi_1^{-1}
\]

is the corresponding chart transition for a locally constant choice of \(h\).

**3. Kind:** Derived from the smooth quotient and covering theorems.

---

### N9g — MATHEMATICS

**1. Textbook statement**

\[
SU(n),\ U(1)
\]

are compact and path-connected.

Finite products of compact spaces are compact, and continuous images of compact or path-connected spaces retain the corresponding property.

Sources: LIE, TOPO.

**2. AGREES IN A SPECIAL CASE.**

The specified product \(G\) is compact and path-connected, and

\[
\pi(G)=G/H
\]

is compact and path-connected.

**3. Kind:** Derived from the matrix-group properties and continuous-image theorems.

---

### N9h — MATHEMATICS

**1. Textbook statement**

General homogeneous-space mathematics gives

\[
\operatorname{Stab}_G(gH)=gHg^{-1}.
\]

For a product with the factorwise action,

\[
\operatorname{Stab}_G
(S_0H_S,U_0H_C,u_0H_U)
=
S_0H_SS_0^{-1}
\times U_0H_CU_0^{-1}
\times H_U.
\]

Sources: SMOOTH, chapter 21. GEOM, chapter 9.

SILENT on the complete combination of results for the specified physical \(H\), including the explicit diffeomorphism

\[
G/H\simeq
(SU(2)/\langle\Delta\rangle)
\times SU(3)\times U(1)
\]

constructed from \(\Lambda\) and \(\Theta\).

**2. SILENT.**

The stabilizer argument is standard mathematics. The specific failure of factorwise identification, together with this particular smooth product construction, has no complete textbook physics counterpart.

**3. Kind:** The stabilizer identity is a derived theorem. The specified construction is particular to the supplied mathematics.

---

### N9i — MATHEMATICS

**1. Textbook statement**

For every subgroup \(H\leq G\),

\[
k\cdot(gH)=(kg)H
\]

is a well-defined transitive action.

The inherited multiplication

\[
(gH)(g'H)=gg'H
\]

is well defined exactly when

\[
H\trianglelefteq G.
\]

Source: LIE, chapter 1. SMOOTH, chapter 21.

**2. AGREES IN A SPECIAL CASE.**

For the specified \(H\),

\[
(i\sigma_2,I_3,1)h_1(i\sigma_2,I_3,1)^{-1}
=(\Delta^{-1},\zeta I_3,1)\notin H.
\]

Thus the quotient is a homogeneous space with the transitive action stated in the document.

**3. Kind:** Derived from coset multiplication, normality and the explicit conjugation.

---

## Section 5 — Closed paths

### N11a — DEFINITIONS

**1. Textbook statement**

For a product path

\[
\gamma(t)
=(\gamma_1(t),\ldots,\gamma_r(t)),
\]

movement in factor \(j\) means that the projection \(\gamma_j\) is nonconstant.

For a regular covering, the endpoint of a lifted loop differs from its initial point by a covering transformation.

Source: COVER, §1.3.

**2. AGREES IN A SPECIAL CASE.**

Here the covering transformations are right multiplications

\[
R_h:g\mapsto gh.
\]

The document's return is the endpoint label \(h\) for this covering.

**3. Kind:** Definitions of projected motion and the endpoint label of a lifted loop.

---

### N11b — MATHEMATICS

**1. Textbook statement**

For a covering \(p:\widetilde M\to M\), a path \(c\) and a prescribed starting lift \(\widetilde x\), there exists a unique lift

\[
\widetilde c(0)=\widetilde x,\qquad
p\circ\widetilde c=c.
\]

When a lift beginning at \(g\) ends at \(gh\), the lift beginning at \(gh'\) ends at

\[
(gh')(h'^{-1}hh').
\]

Source: COVER, Proposition 1.30 and §1.3.

**2. AGREES IN A SPECIAL CASE.**

For abelian \(H\),

\[
h'^{-1}hh'=h.
\]

The stated representative independence follows exactly.

Multiplication of a component by a fixed invertible matrix preserves whether that component is constant.

**3. Kind:** Derived from path lifting, uniqueness and the abelian structure of \(H\).

---

### N11c — MATHEMATICS

**1. Textbook statement**

For the colour–electric quotient with generator

\[
h_2=(I_2,\zeta I_3,\zeta),
\]

a lift from the identity to \(h_2^b\) must move in colour and electric phase when

\[
b\not\equiv0\pmod3.
\]

In a product group, a path from the identity to

\[
(A,B,u)
\]

must move in every factor whose endpoint differs from its identity.

Sources: GLOBAL for the colour–electric identification. COVER and elementary product topology for the path statement.

**2. AGREES IN A SPECIAL CASE.**

The textbook colour–electric case is exactly

\[
a=0.
\]

The general mathematical endpoint test extends to the supplied \(H\) as

\[
a\not\equiv0,\qquad
a+b\not\equiv0,\qquad
b\not\equiv0\pmod3.
\]

The physical spin–colour return and its combinations have no corresponding textbook identification.

**3. Kind:** Derived from endpoint inequality and the chosen identification subgroup.

---

### N11d — MATHEMATICS

**1. Textbook statement**

For the colour–electric subgroup,

\[
\langle h_2\rangle=\{e,h_2,h_2^2\},
\]

both nonidentity returns require two factors.

A lift with identity return can move in one factor alone.

Sources: GLOBAL, COVER.

**2. AGREES IN A SPECIAL CASE.**

The common return classes are

\[
h_2,\quad h_2^2.
\]

The complete eight-return classification,

\[
2+2+2+2=8,
\]

depends on the document's two-generator subgroup.

The distinction between necessary movement and additional movement along a chosen lift agrees with ordinary path mathematics.

**3. Kind:** Derived from the specified subgroup and product-path definitions.

---

### N11e — MATHEMATICS

**1. Textbook statement**

The endpoint transformation of concatenated loops is given by composition of their covering transformations.

For an abelian covering group written multiplicatively,

\[
r(c_1*c_2)=r(c_1)r(c_2).
\]

If the group has exponent three,

\[
r(c^m)=r(c)^m,\qquad r(c^3)=e.
\]

A transformation identity holding on generators extends to their products when preserved under multiplication.

Sources: COVER, §1.3. LIE.

**2. AGREES IN A SPECIAL CASE.**

The document's \(H\) is abelian of exponent three.

For its character,

\[
F(gh_i)=\chi(h_i)F(g),\quad i=1,2,
\]

implies

\[
F(gh)=\chi(h)F(g)
\]

for every \(h\in H\).

The assertion is about the return in \(G\). It does not assert that three traversals are contractible.

**3. Kind:** Derived from covering transformations, group multiplication and the homomorphism property of \(\chi\).

---

### N12 — MATHEMATICS

**1. Textbook statement**

For an arbitrary sequence \(g_0,\ldots,g_m\) in any group,

\[
\prod_{k=1}^{m}(g_{k-1}^{-1}g_k)
=g_0^{-1}g_m,
\]

with the factors in increasing order.

Source: Elementary group theory, from memory.

**2. AGREES.**

With

\[
d_k=g_{k-1}^{-1}g_k,\qquad g_m=g_0h,
\]

the result is

\[
d_1\cdots d_m=h.
\]

The empty product gives \(e\).

**3. Kind:** Derived by associativity and cancellation. Noncommutativity explains the need to preserve order.

---

## Section 6 — The metric

### N13a — DEFINITION

**1. Textbook statement**

A standard normalization of the defining generators is

\[
T_j=\frac{\sigma_j}{2},\qquad
T'_a=\frac{\lambda_a}{2},
\]

\[
\operatorname{tr}(T_jT_k)=\frac12\delta_{jk},
\qquad
\operatorname{tr}(T'_aT'_b)=\frac12\delta_{ab}.
\]

An invariant positive inner product on the product algebra can be chosen as

\[
B(Y,Y)=
-2a\,\operatorname{tr}(Y_S^2)
-2b\,\operatorname{tr}(Y_C^2)
+d\phi^2,
\]

for positive \(a,b,d\).

Sources: PART, chapters 9 and 11. METRIC. General product formula from memory.

**2. AGREES IN A SPECIAL CASE.**

The dictionary is

\[
a=R_S^2,\qquad b=R_C^2,\qquad d=R_E^2.
\]

The electric generator is \(i\) with period \(2\pi\).

The physical assignment of these three lengths to the specified internal manifold is particular to the document.

**3. Kind:** Generator normalization is a convention. The invariant metric is a mathematical construction from positive inner products on the factors.

---

### N13a′ — MATHEMATICS

**1. Textbook statement**

For the circle metric

\[
ds^2=R^2d\theta^2,
\]

the positive Laplacian is

\[
\Delta=-R^{-2}\frac{d^2}{d\theta^2},
\]

and

\[
\Delta e^{in\theta}
=\frac{n^2}{R^2}e^{in\theta},
\qquad n\in\mathbb Z.
\]

For a one-dimensional Hermitian generator,

\[
2\operatorname{tr}(T^2)=1
\iff T=\pm\frac1{\sqrt2}.
\]

Sources: QM, angular momentum on a circle. GEOM, chapter 7. Exact normalization conversion from memory.

**2. AGREES.**

For

\[
\theta=\pm a/\sqrt2,
\]

one has

\[
R_E^2da^2=2R_E^2d\theta^2,
\]

and hence

\[
\Delta e^{in\theta}
=\frac{n^2}{2R_E^2}e^{in\theta}.
\]

The basis statement follows from orthonormality and the dimensions three and eight.

**3. Kind:** Derived from the circle metric, Fourier functions and finite-dimensional inner-product mathematics.

---

### N13b — MATHEMATICS

**1. Textbook statement**

For an adjoint-invariant positive inner product \(B\),

\[
\|v\|_g^2=B(g^{-1}v,g^{-1}v)
\]

defines a metric invariant under both left and right translations.

For a finite group of isometries acting freely,

\[
d_{G/H}(\pi(a),\pi(b))
=\min_{h\in H}d_G(a,bh).
\]

Sources: METRIC, COVER. The displayed distance form follows from path lifting.

**2. AGREES IN A SPECIAL CASE.**

The trace metric of N13a is adjoint-invariant. For the specified covering the minimum runs over exactly nine distances.

For

\[
\gamma(t)=g\exp(tY),
\]

\[
\gamma(t)^{-1}\dot\gamma(t)=Y,
\]

so

\[
L(\gamma|_{[0,\theta]})
=|\theta|\sqrt{B(Y,Y)}.
\]

Existence of a minimizing curve follows from compactness, connectedness and Hopf–Rinow.

**3. Kind:** Derived from adjoint invariance, the covering, the Riemannian length definition and completeness.

---

### N15a — MATHEMATICS

**1. Textbook statement**

An invariant Riemannian metric on a homogeneous space \(G/H\) corresponds to an \(\operatorname{Ad}(H)\)-invariant positive inner product on

\[
\mathfrak g/\mathfrak h.
\]

For finite \(H\),

\[
\mathfrak h=0.
\]

If the stabilizer acts by a nontrivial rotation through \(2\pi/3\) on a real plane \(P\), and trivially on \(Q\), the invariant positive forms have the structure

\[
B=pI_P\oplus B_Q,
\qquad p>0,\quad B_Q=B_Q^{\mathsf T}>0.
\]

Source: METRIC, Kobayashi and Nomizu, vol. II, chapter X. The block calculation follows by elementary linear algebra.

**2. AGREES IN A SPECIAL CASE.**

For the specified \(H\),

\[
\dim P=2,\qquad \dim Q=10,
\]

\[
\operatorname{Ad}(h_1)|_P:w\mapsto\zeta^2w,
\qquad
\operatorname{Ad}(h_2)=I.
\]

The parameter count is exactly

\[
1+\frac{10(10+1)}2=56.
\]

The orthogonal product metric is the specified three-parameter subfamily.

**3. Kind:** Derived from the homogeneous-space metric theorem and the specified stabilizer representation.

---

### N15b — MATHEMATICS

**1. Textbook statement**

The rank-one inverse identity is

\[
(A+uv^{\mathsf T})^{-1}
=A^{-1}-
\frac{A^{-1}uv^{\mathsf T}A^{-1}}
{1+v^{\mathsf T}A^{-1}u},
\]

when the displayed inverses and denominator exist.

Source: RANK.

SILENT on the particular physical metric determined by

\[
\alpha=\frac{12}{73},\quad
p=\sqrt{506^2-1},\quad
q=\sqrt{140098^2-1},
\]

\[
m=\frac{p+q}{3},\qquad
Y=(0,D,m/2).
\]

**2. SILENT.**

The identity gives exactly

\[
(\alpha I+YY^{\mathsf T})^{-1}
=
\frac1\alpha
\left(I-\frac{YY^{\mathsf T}}{\alpha+Y^{\mathsf T}Y}\right).
\]

The positivity and nonzero mixed entries follow mathematically as stated.

There is no textbook assignment of the complete specified matrix and exact numerical construction to the document's internal geometry.

Article 4.1 is unavailable for checking its independent numerical origin.

**3. Kind:** The inverse identity is a derived algebraic result. The particular numerical metric has no identified textbook physical counterpart.

---

### N15c — NOT FIXED

**1. Textbook statement**

For the colour algebra, a conventional invariant quadratic form is proportional to

\[
-\operatorname{tr}(XY).
\]

Ordinary spin representations use a positive Hermitian inner product,

\[
\langle v,w\rangle=v^\dagger w.
\]

For the particular 56-parameter family of physical metrics on the document's \(G/H\), textbook physics is SILENT.

Sources: QM, PART, METRIC.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** Inner products and normalizations in the respective textbook constructions are definitions or consequences of the specified symmetry and representation.

The site passages cited for the metric selection are unavailable.

---

### N15d — NOT FIXED

**1. Textbook statement**

SILENT on the three physical lengths

\[
R_S,\quad R_C,\quad R_E
\]

as lengths per generator radian on this \(G/H\).

Textbook group angles are dimensionless, with the normalized transformations

\[
S=e^{i\alpha_jT_j},\qquad
U=e^{i\beta_aT'_a},\qquad
u=e^{i\theta}.
\]

Sources: QM, PART.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** The angular parametrizations are definitions. No textbook values for the specified three lengths follow from them.

The site's hypothetical numerical inputs have not been used.

---

## Section 7 — The wave

### N16a — DEFINITION

**1. Textbook statement**

For a quantum system with configuration space \(K\), a scalar wave can be written

\[
\psi:\mathbb R\times K\to\mathbb C.
\]

For finite-dimensional internal amplitudes,

\[
\psi:\mathbb R\times K\to\mathbb C^r.
\]

At a fixed time, the usual normalization for a single particle is

\[
\int_K\psi^\dagger(t,q)\psi(t,q)\,d\mu(q)=1.
\]

Sources: QM, PATH.

**2. AGREES IN A SPECIAL CASE.**

The form of the arguments agrees when

\[
K=\mathbb R^3\times G/H
\]

and a scalar or vector-valued wave is selected.

The document's arbitrary set \(V\) and the specified physical internal manifold are more general than that textbook wave definition.

**3. Kind:** The wave representation and state normalization are part of the quantum postulates. The domain and codomain are mathematical definitions within that representation.

---

### N16b — MATHEMATICS

**1. Textbook statement**

For every quotient map of sets

\[
p:A\to A/{\sim},
\]

there is a bijection

\[
\operatorname{Maps}(A/{\sim},V)
\cong
\{f:A\to V:
a\sim b\Rightarrow f(a)=f(b)\}.
\]

Source: General quotient construction, TOPO, chapter 2. Set formulation from memory.

**2. AGREES.**

Take

\[
A=E\times G,\qquad
p=\operatorname{id}_E\times\pi.
\]

Then

\[
\widetilde\Phi(X,gh)=\widetilde\Phi(X,g)
\]

is exactly the condition for the stated factorization.

**3. Kind:** Derived from surjectivity and constancy on equivalence classes.

---

### N16c — DEFINITION

**1. Textbook statement**

\[
u=e^{i\theta},\qquad
\theta\sim\theta+2\pi k,\quad k\in\mathbb Z.
\]

An element of the product group is

\[
(S,U,u).
\]

Source: LIE.

SILENT on the complete physical labelling of an internal point by the document's \(H\)-class of \((\theta,S,U)\).

**2. SILENT.**

The phase parametrization is shared. The actual identification of labels as points of the specified internal space is particular to the document.

**3. Kind:** The phase parametrization is a mathematical definition.

---

### N16c′ — MATHEMATICS

**1. Textbook statement**

For a circle,

\[
e^{i\theta'}=e^{i\theta}
\iff
\theta'-\theta\in2\pi\mathbb Z.
\]

For a finite coset quotient,

\[
\pi^{-1}(gH)=\{gh:h\in H\}.
\]

Sources: LIE, COVER.

**2. AGREES IN A SPECIAL CASE.**

For the specified subgroup the complete labels are exactly

\[
\left(
\theta+\frac{2\pi b}{3}+2\pi k,\;
S\Delta^a,\;
\zeta^{a+b}U
\right).
\]

There are nine group representatives and countably infinitely many labels.

The colour–electric textbook subset has \(a=0\).

**3. Kind:** Derived from the periodic exponential and the supplied coset structure.

---

### N17a — DEFINITION

**1. Textbook statement**

For a covering group \(H\) and a one-dimensional unitary representation \(\chi\), equivariant functions satisfy

\[
F(gh)=\chi(h)F(g).
\]

The inverse character is used in the alternative convention for the associated bundle.

Sources: GEOM, chapter 9. MULTI.

**2. AGREES.**

The dictionary in the alternative convention is

\[
\chi_{\rm other}=\chi^{-1}.
\]

At

\[
\chi=1
\]

the functions descend to ordinary scalar functions on the quotient.

**3. Kind:** Definition of equivariant functions and the corresponding complex line construction.

---

### N17b — MATHEMATICS

**1. Textbook statement**

For a finite abelian group,

\[
\operatorname{Hom}((\mathbb Z/3)^2,U(1))
\simeq(\mathbb Z/3)^2.
\]

Its characters are

\[
\chi_{r,s}(a,b)=\zeta^{ra+sb},
\quad r,s\in\{0,1,2\}.
\]

Source: Finite abelian representation theory, REP. Specific chapter treatment from memory.

**2. AGREES IN A SPECIAL CASE.**

For

\[
H=\langle h_1,h_2\rangle
\]

the document's character is

\[
(r,s)=(2,0),
\]

because

\[
\chi(h_1)=\zeta^{-1},\qquad
\chi(h_2)=1.
\]

The selection of this character for the cited wave is specific to the unavailable Article 4.3.

**3. Kind:** Derived from the direct-product structure and the character definition.

---

### N17c — MATHEMATICS

**1. Textbook statement**

For distinct characters \(\chi,\chi'\),

\[
F(gh)=\chi(h)F(g)=\chi'(h)F(g)
\]

implies

\[
F=0.
\]

For unitary \(\chi\),

\[
|F(gh)|=|F(g)|.
\]

A pulled-back one-form satisfies

\[
R_h^*(\pi^*\beta_0)=\pi^*\beta_0.
\]

An equivariant one-form with an invariant norm satisfies

\[
R_h^*\beta=\chi(h)\beta
\Longrightarrow
|\beta|(gh)=|\beta|(g).
\]

Sources: GEOM, chapters 5, 7 and 9. MULTI.

**2. AGREES.**

All the scalar and one-form assertions follow with the document's transformation convention, including the zero map and the required invariant metric.

The interpretation of the site's one-form statement as the pullback identity depends on the document's explicit reading.

**3. Kind:** Derived from distinct characters, absolute values, the composition of pullbacks and invariance of the covector norm.

---

### N17d — NOT FIXED

**1. Textbook statement**

Textbook constructions distinguish, for example,

\[
\phi:M\to\mathbb R,
\qquad
\psi:M\to\mathbb C,
\]

\[
\psi:M\to\mathbb C^r,
\]

and sections satisfying

\[
s(x)\in E_x.
\]

A scalar, spinor and one-form transform in different representations.

Sources: QM, GEOM, PART.

There is no unique textbook choice for the document's specific \(G/H\).

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** Definitions of different mathematical types of physical quantities. Their selection belongs to the postulates of the corresponding physical description.

---

### N17e — MATHEMATICS

**1. Textbook statement**

For a colour-singlet spin-\(\frac12\) representation,

\[
\rho_n(S,U,u)=u^nS.
\]

For

\[
n=-3,\quad 0,
\]

the colour–electric generator acts as

\[
\rho_n(h_2)=I_2.
\]

For an arbitrary stabilizer \(H\), an ordinary matrix coefficient with right vector \(\xi\) descends when

\[
\rho(h)\xi=\xi.
\]

The character version requires

\[
\rho(h)\xi=\overline{\chi(h)}\,\xi
\]

with the document's coefficient convention.

Sources: QM, PART, REP.

**2. AGREES IN A SPECIAL CASE.**

For the specified additional \(h_1\),

\[
\rho_n(h_1)=\Delta,
\]

\[
\ker(\Delta-I_2)=\{0\},
\]

and

\[
\ker(\Delta-\zeta I_2)=\mathbb C e_1.
\]

Consequently the stated twisted coefficient exists exactly for

\[
\xi\in\mathbb C e_1,\qquad 3\mid n,
\]

with the stated nonzero conditions.

This is a result for the document's right-character restriction. Ordinary textbook lepton amplitudes have no such additional right-\(h_1\) condition.

**3. Kind:** The particle representation is part of the physical particle assignment. The fixed-vector and character tests are derived representation theory.

---

## Section 8 — The four roles without coordinates

### N18a — MODEL PREMISE

**1. Textbook statement**

Textbook particle descriptions can use

\[
\psi_{\alpha ai}(x),
\]

where

\[
\alpha=\text{spin index},\quad
a=\text{colour index},\quad
i=\text{generation index}.
\]

The mass and electric charge can occur as parameters

\[
m_i,\qquad q_i.
\]

No independent continuous spacetime coordinate is required for a generation label, mass or electric response parameter.

Sources: PART, QM.

The excluded response is **NOT COMPARED IN THIS RUN**.

**2. AGREES IN A SPECIAL CASE.**

The common statement is the absence of additional continuous coordinates for the specified roles.

The document additionally allocates twelve continuous internal directions to the three named groups. That allocation is absent from the ordinary textbook particle description.

**3. Kind:** The index structure and physical parameters belong to the particle description and its representation assignments.

---

### N18b — MATHEMATICS

**1. Textbook statement**

For a compact group \(G\) and closed subgroup \(H\), the multiplicity of an irreducible representation \(V_\rho\) in scalar functions on \(G/H\), in the usual square-integrable construction, is

\[
m_\rho=\dim V_\rho^H.
\]

For finite \(H\),

\[
P_H=\frac1{|H|}\sum_{h\in H}\rho(h),
\]

\[
m_\rho=\operatorname{tr}P_H
=\frac1{|H|}\sum_{h\in H}\operatorname{tr}\rho(h).
\]

Sources: REP. The homogeneous-space specialization follows from compact-group representation theory and Frobenius reciprocity, from memory.

**2. AGREES IN A SPECIAL CASE.**

Take

\[
V=\mathbb C^2\otimes\mathbb C^3,
\qquad
\rho_n(S,U,u)=u^n(S\otimes U).
\]

Then

\[
\rho_n(h_1)=
\operatorname{diag}(\zeta^2,1)\otimes I_3,
\]

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

The averaging map factors exactly as

\[
P_H=
\frac{I+\rho_n(h_1)+\rho_n(h_1)^2}{3}
\frac{I+\rho_n(h_2)+\rho_n(h_2)^2}{3}.
\]

For the first factor,

\[
\frac{1+\zeta^2+\zeta^4}{3}
=\frac{1+\zeta^2+\zeta}{3}=0,
\]

while the second spin entry gives

\[
\frac{1+1+1}{3}=1.
\]

The second factor equals \(I_6\) when \(3\mid n+1\) and zero otherwise.

Therefore,

\[
P_H=
\begin{cases}
|e_2\rangle\langle e_2|\otimes I_3,
&n\equiv2\pmod3,\\
0,&n\not\equiv2\pmod3.
\end{cases}
\]

Hence

\[
\dim_{\mathbb C}W=
\begin{cases}
3,&n\equiv2\pmod3,\\
0,&\text{otherwise}.
\end{cases}
\]

For the nonzero case,

\[
\overline W\otimes V
\]

has dimension

\[
3\cdot6=18.
\]

This gives the same multiplicity independently of the document's span argument.

The textbook particle description also contains three generations of triplets with two spin amplitudes per massive spin-\(\frac12\) particle. The textbook does not obtain the generation count from this \(H\)-fixed space.

**3. Kind:** The multiplicity theorem is derived representation theory. The textbook generation assignment is an empirical input to the particle description.

---

### N18c — NOT STATED ON FILE

**1. Textbook statement**

For an isolated massive system with total energy \(E\) and total momentum \(\mathbf P\),

\[
M^2c^4=E^2-c^2|\mathbf P|^2.
\]

In its rest frame,

\[
M=\frac{E_{\rm rest}}{c^2}.
\]

For electric response, a point particle with charge \(q\) has the textbook equation

\[
\frac{d\mathbf p}{dt}
=q(\mathbf E+\mathbf v\times\mathbf B).
\]

Here \(\mathbf E\) and \(\mathbf B\) denote the electric and magnetic vectors in the textbook description.

Sources: SR. D. Griffiths, *Introduction to Electrodynamics*, 4th ed., §5.1 and chapter 12.

The remaining excluded response is **NOT COMPARED IN THIS RUN**.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** The mass expression follows from relativistic energy-momentum geometry and the definition of invariant mass. The electric response equation is a physical postulate supported by measurements of charged-particle motion.

---

## Section 9 — Where, when and what

### N20 — DEFINITION

**1. Textbook statement**

For a bundle

\[
p:B\to E,
\]

the fibre over \(X\) is

\[
B_X=p^{-1}(X).
\]

A section satisfies

\[
s(X)\in B_X.
\]

Source: GEOM, chapter 9.

SILENT on the particular definition of the physical attributes through the internal point of the document's \(G/H\) and the wave's dependence on that point.

**2. SILENT.**

**3. Kind:** Fibre and section are mathematical definitions. The particular physical identification is specific to the document.

---

### N21a — DEFINITION

**1. Textbook statement**

A topological space \(K\) is compact when

\[
K\subseteq\bigcup_{\alpha\in A}U_\alpha
\]

for open \(U_\alpha\) implies that there is a finite \(F\subseteq A\) with

\[
K\subseteq\bigcup_{\alpha\in F}U_\alpha.
\]

Source: TOPO, §26.

**2. AGREES.**

The definitions are identical.

**3. Kind:** Definition.

---

### N21b — MATHEMATICS

**1. Textbook statement**

For a product space \(E\times K\),

\[
\operatorname{pr}_E\gamma(t)=X_0
\]

implies

\[
\gamma([0,1])\subseteq\{X_0\}\times K.
\]

A compact space has a compact continuous image.

Sources: TOPO, §§15, 18 and 26.

**2. AGREES IN A SPECIAL CASE.**

Take

\[
K=G/H.
\]

The conclusion about remaining at the same event follows independently of compactness.

There is no implication that

\[
\gamma_K(0)=\gamma_K(1).
\]

**3. Kind:** Derived from product projections and the definition of the path.

---

### N21c — MATHEMATICS

**1. Textbook statement**

For a compact Lie group, the maximal number of linearly independent commuting generators is its rank.

\[
\operatorname{rank}SU(n)=n-1,
\qquad
\operatorname{rank}U(1)=1.
\]

For the product,

\[
\operatorname{rank}G=1+2+1=4.
\]

A one-parameter subgroup on a torus closes exactly when a nonzero common period exists.

For diagonal phases,

\[
e^{i\omega_jT}=1\quad\text{for all }j
\]

requires

\[
\omega_jT\in2\pi\mathbb Z.
\]

Source: LIE, chapter 13. Torus periodicity from memory.

**2. AGREES IN A SPECIAL CASE.**

For the normalized generators specified in N21c,

\[
T_{\sigma_j/2}=4\pi,
\]

\[
T_{\lambda_a/2}=4\pi,\qquad 1\leq a\leq7,
\]

\[
T_{\lambda_8/2}=4\sqrt3\,\pi,
\]

\[
T_i=2\pi.
\]

They remain the least periods on the specified quotient because

\[
H\cap G_j=\{e\}
\]

for each single embedded factor \(G_j\).

For the irrational diagonal direction, closure would require

\[
T=2\pi k,\qquad
\sqrt2\,T=2\pi m.
\]

For nonzero \(T\), this implies

\[
\sqrt2=m/k,
\]

which has no integer solution.

The maximum commuting dimension is exactly four. A closed curve with any prescribed initial tangent can be constructed by the stated sine parametrization.

**3. Kind:** Derived from exponentiation, the spectra of the chosen matrices, rational dependence, maximal tori and the supplied quotient.

---

### N22 — MATHEMATICS

**1. Textbook statement**

\[
T^n=U(1)^n,\qquad ab=ba
\]

for all \(a,b\in T^n\).

For \(SU(2)\),

\[
[\sigma_i,\sigma_j]
=2i\epsilon_{ijk}\sigma_k.
\]

Also,

\[
\pi_1(T^n)=\mathbb Z^n,
\qquad
\pi_1(SU(n))=\{e\},\quad n\geq2.
\]

Sources: LIE, COVER, QM.

**2. AGREES.**

\[
\dim T^2=2\neq3=\dim SU(2),
\]

and

\[
\pi_1(T^8)=\mathbb Z^8
\neq\{e\}=\pi_1(SU(3)).
\]

The displayed noncommuting matrices in the document give the same group distinction.

**3. Kind:** Derived from the direct product, matrix multiplication, invariance of dimension and fundamental-group calculations.

---

### N23a — DEFINITION

**1. Textbook statement**

\[
T^n=(S^1)^n.
\]

Source: TOPO, COVER.

SILENT on the physical identification

\[
\{X\}\times(T^1\times T^2\times T^8)
\]

as the three particular internal spaces under consideration.

**2. SILENT.**

The torus definition is standard. The particular reading of the three spaces depends on the supplied document's interpretation of the unavailable article.

**3. Kind:** The torus is a mathematical definition. The specified three-space interpretation has no identified textbook physical counterpart.

---

### N23a′ — MATHEMATICS

**1. Textbook statement**

\[
\dim T^n=n,
\]

\[
\dim(T^1\times T^2\times T^8)=11.
\]

A compact Lie group can have a basis of periodic generators without being a torus.

For \(SU(3)\),

\[
\dim SU(3)=8,\qquad
\operatorname{rank}SU(3)=2.
\]

Sources: LIE, SMOOTH.

**2. AGREES.**

The eight periodic Gell-Mann directions give the specified example.

\[
SU(3)\not\simeq T^8
\]

as topological spaces.

**3. Kind:** Derived from the product dimension theorem, the generator spectra and the topology of \(SU(3)\).

---

### N23b — MATHEMATICS

**1. Textbook statement**

For a product,

\[
\gamma(t)=(\gamma_1(t),q_2,q_3)
\]

is closed exactly when \(\gamma_1\) is closed.

For the colour–electric quotient, a lift with nonidentity centre return must move in the two linked factors.

Sources: TOPO, COVER, GLOBAL.

**2. AGREES IN A SPECIAL CASE.**

The product-path assertion agrees without restriction.

For the quotient assertion, the common physical case is

\[
H=\langle h_2\rangle.
\]

The further spin-linked returns and the complete combination with N9h depend on the specified nine-element subgroup.

**3. Kind:** Derived from the product topology and the chosen quotient identifications.

---

## Section 10 — Paths through all coordinates

### N24a — DEFINITION

**1. Textbook statement**

The ordinary nonrelativistic path construction uses

\[
\mathbf x:[t_i,t_f]\to\mathbb R^3
\]

with time as the path parameter.

Relativistic worldline constructions can instead use

\[
x^\mu:[0,1]\to\mathbb R^4
\]

with an independent parameter \(\lambda\), for which

\[
\frac{dx^0}{d\lambda}
\]

need not have a prescribed sign in the integration over histories.

Sources: PATH, REL. General worldline interpretation from memory.

**2. AGREES IN A SPECIAL CASE.**

The unrestricted event projection has a counterpart in parametrized relativistic path constructions.

The document's path is exactly the mathematical extension

\[
\gamma:[0,1]\to E\times G/H
\]

with both projections continuous.

Textbook physics does not supply this particular sixteen-dimensional path domain as the ordinary particle path domain.

**3. Kind:** A choice of integration domain and parametrization in the corresponding quantum construction. N24a itself defines a set of continuous curves.

---

### N24a′ — MATHEMATICS

**1. Textbook statement**

For the product topology,

\[
f:Y\to A\times B
\]

is continuous exactly when

\[
\operatorname{pr}_A\circ f,\qquad
\operatorname{pr}_B\circ f
\]

are continuous.

Source: TOPO, §§15, 18 and 19.

**2. AGREES.**

The dictionary is

\[
Y=[0,1],\quad A=E,\quad B=G/H.
\]

**3. Kind:** Derived from the definition of the product topology.

---

### N24b — MATHEMATICS

**1. Textbook statement**

If

\[
p:\widetilde K\to K
\]

is a covering of degree \(d\), then

\[
\operatorname{id}_E\times p:
E\times\widetilde K\to E\times K
\]

is a covering of degree \(d\).

A path in a product is closed exactly when all its projections are closed.

Source: COVER, §1.3. TOPO.

**2. AGREES IN A SPECIAL CASE.**

For

\[
\widetilde K=G,\qquad K=G/H,\qquad d=9,
\]

the stated degree and unique lifting result follow.

The restrictions on the factors of the lift specialize to those of the supplied \(H\).

**3. Kind:** Derived from the definition of a covering, product neighbourhoods and unique lifting.

---

### N24c — DEFINITION BY REFERENCE

**1. Textbook statement**

For a finite set \(F\) with a one-step complex amplitude table \(T\), the amplitude for \(m\) steps is

\[
(T^m)_{fi}
=
\sum_{x_1,\ldots,x_{m-1}\in F}
T_{f x_{m-1}}\cdots T_{x_1i}.
\]

For continuous configuration spaces the familiar formal expression is

\[
K(b,a)=
\int_{q(a)=q_a}^{q(b)=q_b}
\exp\!\left(\frac{i}{\hbar}S[q]\right)\mathcal Dq.
\]

Source: PATH. Finite-dimensional composition from QM.

**2. SILENT.**

N24c points to M3a and M3b in an unavailable document. It supplies no amplitude formula or summation expression of its own that can be compared with the displayed textbook expressions.

**3. Kind:** Finite-step composition follows from linear evolution and insertion of a complete basis. The continuous expression requires a specified quantum construction and definition of the limit.

---

### N24d — NOT STATED ON FILE

**1. Textbook statement**

For a finite-dimensional quantum system with a time-independent Hermitian energy matrix \(H_{\rm qm}\),

\[
T(\epsilon)
=\exp\!\left(-\frac{i\epsilon H_{\rm qm}}{\hbar}\right),
\]

\[
T^\dagger T=I.
\]

The entries are

\[
T_{ab}(\epsilon)
=\langle a|
e^{-i\epsilon H_{\rm qm}/\hbar}
|b\rangle.
\]

Source: QM, chapters 1–2.

SILENT on a unique finite discretization of the document's \(G/H\) or on a unique table for its sixteen-dimensional domain.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** Derived from the textbook time-evolution postulate after an energy matrix, basis and time interval are supplied.

---

# 4. Section 11 — Register of omissions

These eleven entries are cross-references and additional specifications of missing mathematics. Their dispositions are given separately from the 75-item count.

| Entry | Textbook statement | Kind and disposition |
|---|---|---|
| 11.1 | \(E\simeq\mathbb R^4\) with its usual smooth topology. An orientation is represented by a nonvanishing four-form. | Structure and convention. **THE DOCUMENT STATES NOTHING.** |
| 11.2 | In flat special relativity, \(\eta=-c^2dt^2+d\mathbf x^2\). | Physical postulate. **THE DOCUMENT STATES NOTHING.** The excluded subject is **NOT COMPARED IN THIS RUN**. |
| 11.3 | A bundle is a projection \(p:B\to E\) with local forms \(p^{-1}(U)\simeq U\times K\). A global product has \(B\simeq E\times K\). | Mathematical definition. The present document explicitly makes the product a premise. Its attribution to the unavailable source files cannot be checked. |
| 11.4 | A family of fibre metrics is a map \(X\mapsto B_X\). Constancy means \(B_X=B_{X'}\) for all \(X,X'\). | Mathematical definition. **THE DOCUMENT STATES NOTHING** about constancy of its chosen metric. |
| 11.5 | A metric on \(A\times B\) can have blocks \(g_{AA},g_{AB},g_{BA},g_{BB}\). A distance between points in unrelated sets requires a common metric space or additional definition. | Mathematical construction. **THE DOCUMENT STATES NOTHING** about the remaining cross-space comparisons. |
| 11.6 | Generation coefficients can occupy \(\mathbb C^3\). Mass can enter through \(m\in\mathbb R_{\geq0}\). Electric charge can enter through \(q\in\mathbb R\) with a specified spectrum. | Representation and parameter definitions. **THE DOCUMENT STATES NOTHING** about dimensions of additional spaces for those roles. The excluded role is **NOT COMPARED IN THIS RUN**. |
| 11.7 | Ordinary single-valued functions have trivial return character. Equivariant functions satisfy \(F(gh)=\chi(h)F(g)\). | Alternative mathematical constructions. **THE DOCUMENT STATES NOTHING** about which global return requirement is selected. |
| 11.8 | A product metric has \(g=g_E\oplus g_K\). A more general metric may contain nonzero mixed entries \(g_{\mu a}\). | Mathematical definition. **THE DOCUMENT STATES NOTHING.** |
| 11.9 | A representation defines transformation content by \(\psi\mapsto\rho(g)\psi\). Invariant numerical labels are obtained from specified representation data. | Definition and representation theory. **THE DOCUMENT STATES NOTHING** about a general encoding prescription. |
| 11.10 | \(M^2c^4=E^2-c^2|\mathbf P|^2\), and electric response can be specified by \(d\mathbf p/dt=q(\mathbf E+\mathbf v\times\mathbf B)\). | Relativistic kinematics and electric-response postulate. **THE DOCUMENT STATES NOTHING.** The excluded role is **NOT COMPARED IN THIS RUN**. |
| 11.11 | \(T_{ab}=\langle a|e^{-i\epsilon H_{\rm qm}/\hbar}|b\rangle\) for the specified finite-dimensional textbook construction. | Derived from quantum evolution. **THE DOCUMENT STATES NOTHING** about the finite set and table for this Geometry. |

Sources: SR, QM, PART, GEOM, METRIC, MULTI.

---

# 5. Section 12 — Revised A2

### N25a — DEFINITION

**1. Textbook statement**

For a smooth manifold \(K\), its tangent space at \(\xi\) is

\[
T_\xi K
=
\{\dot\gamma(0):\gamma(0)=\xi\},
\]

with velocities identified through smooth charts.

Source: SMOOTH, chapter 3.

**2. AGREES IN A SPECIAL CASE.**

Taking

\[
K=G/H
\]

gives the document's definition of internal directions.

The physical identification of those tangent directions with the complete internal attributes is particular to the document.

**3. Kind:** Definition of tangent space. The physical interpretation is separate.

---

### N25b — MATHEMATICS

**1. Textbook statement**

For a Lie group,

\[
d(L_g)_e:\mathfrak g\to T_gG
\]

is a linear isomorphism.

For a local diffeomorphism,

\[
d\pi_g:T_gG\to T_{\pi(g)}(G/H)
\]

is a linear isomorphism.

Sources: SMOOTH, chapters 3, 7 and 21.

**2. AGREES IN A SPECIAL CASE.**

For the given finite quotient,

\[
Y\longmapsto d\pi_g(gY)
\]

is precisely

\[
Y\longmapsto
\left.\frac{d}{dt}\right|_{t=0}
\pi(g\exp(tY)).
\]

Its domain and codomain have dimension twelve.

**3. Kind:** Derived from translation in a Lie group and the local diffeomorphism of the covering.

---

### N26a — MATHEMATICS

**1. Textbook statement**

\[
\operatorname{Lie}
(U(1)\times SU(2)\times SU(3))
=
i\mathbb R\oplus
\mathfrak{su}(2)\oplus
\mathfrak{su}(3).
\]

Its real dimension is

\[
1+3+8=12.
\]

Source: LIE, chapters 1–3.

**2. AGREES IN A SPECIAL CASE.**

The Lie algebra statement agrees exactly.

For the specified finite \(H\),

\[
\dim G/H=\dim\mathfrak g=12.
\]

The physical use of those twelve dimensions as internal point directions depends on the document's Geometry premise.

**3. Kind:** Derived from the direct-product Lie algebra and the dimension formula for a discrete quotient.

---

### N26b — MATHEMATICS

**1. Textbook statement**

For homogeneous-space tangent vectors,

\[
d\pi_{gh}\circ d(L_{gh})_e
=
d\pi_g\circ d(L_g)_e\circ\operatorname{Ad}(h).
\]

Consequently, a fixed vector expressed using two representatives has components related by

\[
Y_{gh}=\operatorname{Ad}(h^{-1})Y_g.
\]

Sources: SMOOTH, chapter 21. METRIC.

**2. AGREES IN A SPECIAL CASE.**

For the specified \(h_1^ah_2^b\),

\[
w\mapsto\zeta^{2a}w
\]

when comparing a common generator at different representatives.

For a fixed tangent vector expressed using those representatives,

\[
w\mapsto\zeta^{-2a}w.
\]

The fixed subspace has dimension

\[
1+8+1=10.
\]

All three factor subspaces survive as well-defined subspaces. The two transverse spin directions individually depend on the representative.

**3. Kind:** Derived from the differential of the quotient map and the specified adjoint representation.

---

### N26c — NOT STATED ON FILE

**1. Textbook statement**

For spin,

\[
\mathbf J^2|j,m\rangle
=\hbar^2j(j+1)|j,m\rangle,
\]

\[
J_3|j,m\rangle=\hbar m|j,m\rangle.
\]

For electric charge,

\[
\rho_n(e^{i\theta})=e^{in\theta}.
\]

For colour,

\[
v\mapsto D_{(p,q)}(U)v,
\]

where \((p,q)\) labels an irreducible representation of \(SU(3)\).

Sources: QM, PART, LIE.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** The group representations are definitions within the physical assignment. Their spectra and classification follow from representation theory.

---

### N27a — MODEL PREMISE

**1. Textbook statement**

For a three-generation quark description,

\[
\psi_{\alpha ai}(x),
\qquad
i=1,2,3,
\]

uses a discrete generation index.

For a massive particle,

\[
p_\mu p^\mu=-m^2c^2
\]

in the signature used here.

Neither requires a new continuous argument of the spacetime wave for the generation label or mass.

Sources: PART, SPIN, SR.

**2. AGREES IN A SPECIAL CASE.**

The shared statement is the absence of independent continuous coordinates for flavour and inertia.

The total count

\[
4+1+3+8=16
\]

uses the document's additional internal-space assignment.

**3. Kind:** The textbook generation assignment is an empirical input. The invariant-mass relation follows from the physical representation of relativistic translations and transformations.

---

### N27b — DEFINITION

**1. Textbook statement**

For \(r\) equivalent copies of a representation \(V\), the amplitude space has the form

\[
\mathbb C^r\otimes V,
\]

with group action

\[
I_r\otimes\rho(g).
\]

An element can be written

\[
\Psi=\sum_{j=1}^r e_j\otimes v_j.
\]

Sources: REP, QM.

**2. AGREES IN A SPECIAL CASE.**

Here

\[
r=3,\qquad V=\mathbb C^6,
\]

and the appropriate multiplicity space is

\[
\overline W.
\]

The coordinate list is

\[
(v_1,v_2,v_3).
\]

The particular origin of \(W\) as the right-fixed subspace of the specified \(H\) belongs to N18b.

**3. Kind:** Definition of a multiplicity index and a basis expansion.

---

### N27b′ — MATHEMATICS

**1. Textbook statement**

The compact-group decomposition separates a scalar function into irreducible representation sectors.

For a given representation appearing \(r\) times, the associated coefficient space has dimension

\[
r\dim V.
\]

A fixed \(U(1)\) character does not generally determine the irreducible representation of the remaining factors.

Source: REP.

**2. AGREES IN A SPECIAL CASE.**

For the specified sector,

\[
r=3,\qquad \dim V=6,
\]

so the expansion has unique coefficient vectors and dimension eighteen.

For the document's example,

\[
f(S,U,u)=u^{-n}S_{11}\overline{U_{11}}|S_{11}|^2,
\]

the return multiplier is

\[
\zeta^{-(n+1)b}=1
\]

when \(n\equiv2\pmod3\).

The restriction

\[
\cos^3t=\frac{3\cos t+\cos3t}{4}
\]

contains a harmonic outside the linear span of \(\cos t,\sin t\).

For arbitrary integer \(n\), the stated choices

\[
k\equiv n,\qquad j\equiv-n\pmod3
\]

give

\[
\zeta^{a(k+j)+b(k-n)}=1.
\]

Thus the specified functions exist at every integer winding, while the selected triplet sector has its stated restriction.

**3. Kind:** Derived from representation decomposition, uniqueness of coefficients and the explicit subgroup action.

---

### N27c — MATHEMATICS

**1. Textbook statement**

For a basis transformation

\[
w'_k=\sum_jM_{jk}w_j,
\]

the conjugate-linear appearance of \(w_j\) requires the coefficient transformation

\[
v'=(\overline M)^{-1}v.
\]

For orthonormal bases,

\[
M^\dagger M=I,
\]

so

\[
(\overline M)^{-1}=M^{\mathsf T}.
\]

The textbook quark mixing matrix is

\[
V_{\rm CKM}=U_{uL}^\dagger U_{dL}.
\]

Sources: QM, MIX.

**2. AGREES.**

For the passive basis transformation,

\[
\sum_k w_k'{}^\dagger\rho(g^{-1})v'_k
=
\sum_jw_j^\dagger\rho(g^{-1})v_j.
\]

The coefficient transformation commutes with

\[
I_3\otimes\rho(g).
\]

For the overlap of two orthonormal bases of a common space,

\[
M=U_u^\dagger U_d.
\]

With

\[
U_u=U_{uL},\qquad U_d=U_{dL},
\]

the overlap has the textbook matrix form.

The textbook transition matrix and the passive change of coefficients have different uses. N27c explicitly supplies the passive transformation and the conditional overlap identity.

The site's identification \(T\) is unavailable.

**3. Kind:** The basis transformation follows from complex linear algebra. The textbook mixing expression is derived from diagonalizing two mass matrices and expressing the charged weak transition in those bases.

---

### N27d — NOT FIXED

**1. Textbook statement**

For three generations,

\[
V_{\rm CKM}=U_{uL}^\dagger U_{dL},
\qquad
V_{\rm CKM}^\dagger V_{\rm CKM}=I_3.
\]

After the permitted phase redefinitions, the usual three-generation matrix contains

\[
3\ \text{angles}+1\ \text{phase}.
\]

The entries are determined from measurements of flavour-changing processes within the specified physical description.

Sources: MIX, PART, chapter 10.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** The overlap form is derived. The numerical parameters are empirical inputs. No rounded numerical mixing entries have been introduced.

---

### N27e — NOT STATED ON FILE

**1. Textbook statement**

The ordinary three-generation particle assignment contains

\[
\begin{pmatrix}u\\d\end{pmatrix},
\quad
\begin{pmatrix}c\\s\end{pmatrix},
\quad
\begin{pmatrix}t\\b\end{pmatrix}
\]

and

\[
\begin{pmatrix}\nu_e\\e\end{pmatrix},
\quad
\begin{pmatrix}\nu_\mu\\\mu\end{pmatrix},
\quad
\begin{pmatrix}\nu_\tau\\\tau\end{pmatrix}.
\]

For a representation occurring \(r\) times,

\[
\mathcal V=\mathbb C^r\otimes V.
\]

Source: PART, chapters 1, 4 and 10.

**2. THE DOCUMENT STATES NOTHING.**

The geometry-wide multiplicity is unspecified. The separate scalar-sector result of N18b remains exact.

The cited result for twisted lepton one-forms depends on the unavailable Article 4.3.

**3. Kind:** The ordinary textbook generation count is an empirical particle assignment. The multiplicity notation is mathematical representation theory.

---

### N27f — NOT STATED ON FILE

**1. Textbook statement**

For an isolated system with total four-momentum

\[
P^\mu=(E/c,\mathbf P),
\]

its invariant mass satisfies

\[
M^2c^4=E^2-c^2|\mathbf P|^2.
\]

In the rest frame,

\[
\mathbf P=0,\qquad M=E_{\rm rest}/c^2.
\]

For an isolated composite system, \(E_{\rm rest}\) includes internal kinetic energy and interaction energy.

Sources: SR. Griffiths, *Introduction to Elementary Particles*, chapter 3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind:** Definition of the invariant mass of a system and a result derived from the relativistic energy-momentum construction. The composition of total energy requires the dynamics of the specified system.

---

# 6. List A — Mathematics with no textbook physical counterpart

This list distinguishes a construction's physical role from the mathematics used to calculate its consequences.

## A1. The seven-space declaration — N2a

The particular expression

\[
M^3+M^1+K_Q+K_S+K_C+K_F+K_I+K_G+K_E
\]

with the declared meaning of \(+\) has no identified textbook counterpart.

## A2. The particular total physical space — N2b, N3a, N7

\[
E\times
\frac{SU(2)_{\rm spin}\times SU(3)_C\times U(1)_Q}
{\langle h_1,h_2\rangle}
\]

as the common physical Geometry over every event.

The ordinary particle description assigns representations and amplitudes to events. It does not make this particular quotient the universal internal point space.

## A3. The physical sixteen-dimensional allocation — N3b, N5a, N5b, N18a, N26a, N27a

\[
4+3+8+1=16
\]

as the number of continuous arguments of the specified physical Geometry.

The corresponding count at a fixed spatial point,

\[
1+3+8+1=13,
\]

has the same status.

The group dimensions and product-dimension calculation have textbook mathematical counterparts.

## A4. The additional spin–colour identification — N9a–N9d

\[
h_1=(\Delta,\zeta I_3,1),
\qquad
\Delta=\operatorname{diag}(\zeta,\zeta^{-1}).
\]

There is no ordinary textbook physical identification by this particular transformation on the spin, colour and electric product.

The colour–electric identification \(h_2\) has the common-kernel counterpart already calculated.

## A5. The full nine-element stabilizer — N9d–N9i

\[
H\simeq\mathbb Z/3\times\mathbb Z/3,
\]

with

\[
H\not\trianglelefteq G,
\]

acting as the stabilizer of the reference internal point.

The nine representatives per physical internal point are particular to the specified choice.

## A6. Failure of factorwise decomposition together with smooth product form — N9h

The following combination has no identified textbook physical counterpart:

\[
H\neq H_S\times H_C\times H_U,
\]

absence of an injective \(G\)-equivariant map to the stated factorwise coset product, and

\[
G/H\simeq
(SU(2)/\langle\Delta\rangle)\times SU(3)\times U(1)
\]

as a smooth manifold.

The explicit maps built from

\[
\Lambda(S),\qquad \Theta(u)
\]

are specific to the supplied construction.

## A7. The full return structure — N11a–N11e, N12, N24b

The return labels

\[
(a,b)\in(\mathbb Z/3)^2
\]

give the movement test

\[
\begin{array}{c|c}
\text{Factor}&\text{Necessary movement}\\ \hline
\text{Spin}&a\not\equiv0\\
\text{Colour}&a+b\not\equiv0\\
\text{Electric}&b\not\equiv0
\end{array}
\pmod3.
\]

The full classification is

| Required factors | Returns |
|---|---|
| Spin and colour | \(h_1,h_1^2\) |
| Colour and electric | \(h_2,h_2^2\) |
| Spin and electric | \(h_1h_2^2,h_1^2h_2\) |
| All three | \(h_1h_2,h_1^2h_2^2\) |

The second row has the textbook colour–electric counterpart.

The other three rows and the complete eight-return classification depend on the additional identification.

## A8. Physical internal lengths — N13a, N13a′, N13b

\[
R_S,\quad R_C,\quad R_E
\]

as lengths per generator radian on the specified common internal Geometry.

Their particular physical use and the associated physical internal distances have no identified textbook counterpart.

## A9. The 56-parameter physical metric family — N15a

\[
B'=pI_2\oplus Q_{10},
\qquad
p>0,\quad Q_{10}=Q_{10}^{\mathsf T}>0.
\]

The decomposition into a two-dimensional rotating plane and ten-dimensional fixed complement is particular to the specified \(H\).

The dimension

\[
1+55=56
\]

follows exactly from that stabilizer.

## A10. The rank-one numerical internal metric — N15b

The complete specified construction

\[
M=\frac{12}{73}I_{12}+YY^{\mathsf T},
\]

with

\[
Y=(0,D,m/2),
\]

\[
p=\sqrt{506^2-1},\qquad
q=\sqrt{140098^2-1},
\]

and the stated \(D,m\), has no identified textbook physical counterpart.

The exact inverse and positivity calculations have standard mathematical counterparts.

## A11. The ordinary wave on the specified point space — N16a–N16c′, N20

\[
\Phi:E\times G/H\to V
\]

with this particular quotient acting as the common physical internal argument.

Its nine representatives and complete infinite label family are particular to the document.

## A12. The selected return character — N17a–N17e

The particular selection

\[
\chi(h_1)=\zeta^{-1},\qquad
\chi(h_2)=1
\]

for the stated physical lepton construction.

The corresponding restriction

\[
\xi\in\mathbb Ce_1,\qquad 3\mid n
\]

depends on that assignment.

The mathematics of character-valued returns has a textbook counterpart.

## A13. The absence of ordinary scalar lepton coefficients in the specified representation — N17e

\[
(\mathbb C^2)^H=\{0\}
\]

for

\[
\rho_n(S,U,u)=u^nS
\]

for every integer \(n\), as a consequence of this particular \(h_1\).

The ordinary textbook particle representation does not impose the right-\(H\) scalar-function requirement.

## A14. Three copies obtained from this stabilizer — N18b, N27b, N27b′

\[
W=e_2\otimes\mathbb C^3,
\qquad
\dim_{\mathbb C}W=3
\]

for

\[
n\equiv2\pmod3,
\]

obtained through the specified \(H\)-fixed subspace.

The textbook multiplicity theorem gives the same mathematical calculation when supplied with this subgroup.

The ordinary textbook generation count has a different source.

## A15. The sector-dependent disappearance of copies — N18b, N27b′

\[
W=0\quad\text{for }n\not\equiv2\pmod3
\]

in the selected \(\mathbb C^2\otimes\mathbb C^3\) scalar sector.

At the same time, the document gives nonzero scalar functions on \(G/H\) for every winding.

The combination is specific to the supplied representation and quotient.

## A16. The complete periodic-direction assignment — N21c

The twelve specified independent periodic directions on this quotient, their least periods, the absence of a common closure condition for arbitrary directions and their relationship to the physical internal Geometry have no complete textbook physical counterpart.

The Lie-group periods and rank have mathematical counterparts.

## A17. The particular three-torus interpretation — N23a, N23b

\[
T^1\times T^2\times T^8
\]

as three proposed internal spaces over an event and its comparison with the specified linked quotient.

## A18. The full continuous path domain — N24a, N24b

\[
\gamma:[0,1]\to E\times G/H
\]

with unrestricted direction of coordinate time and the document's internal return structure.

Parametrized relativistic event paths have a textbook counterpart. The full sixteen-dimensional physical path domain is specific to this Geometry.

## A19. The finite-step version of this domain — N24c, N24d

No textbook supplies the particular finite set, amplitude table or path sum of the referenced Level 3.

The referenced definitions are unavailable.

## A20. The representative-dependent spin directions — N25b, N26b

The physical tangent-direction assignment in which

\[
\dim\mathfrak g^H=10,
\]

and the remaining two directions transform by

\[
w\mapsto\zeta^{2a}w,
\]

is specific to the supplied stabilizer.

## A21. The particular connection between the copy space and flavour — N18b, N27b–N27e

The document mathematically constructs

\[
\overline W\otimes V.
\]

Its cited identification of these particular copies with physical flavours has no identified textbook derivation from this subgroup.

The basis-overlap expression itself has a textbook counterpart.

## A22. Roles with no continuous coordinates — N18a, N27a

The absence of independent continuous coordinates for flavour and inertia has a textbook counterpart.

What is specific to the document is the simultaneous allocation

\[
16=4+1+3+8
\]

and the attempt to carry the flavour multiplicity through the selected internal wave coefficients.

The mathematical treatment of the remaining responses is absent from the supplied Geometry.

---

# 7. List B — Textbook statements absent from the document

These are independent comparison statements. None is being introduced as part of the Geometry.

## B1. The affine structure of events

Special relativity distinguishes an event from a displacement.

\[
X,Y\in A,\qquad Y-X\in V,
\]

\[
X+v\in A,\qquad v\in V.
\]

No preferred event is required as the origin of the affine space.

Source: SR, affine formulation from memory.

## B2. The flat spacetime metric

With signature \((-+++)\),

\[
ds^2=-c^2dt^2+dx^2+dy^2+dz^2.
\]

For a timelike path,

\[
d\tau^2
=dt^2-\frac{d\mathbf x^2}{c^2}.
\]

Source: SR.

## B3. Lorentz transformations

For

\[
X'=\Lambda X+a,
\]

the linear part satisfies

\[
\Lambda^{\mathsf T}\eta\Lambda=\eta.
\]

For a boost of speed \(v\) along \(x\),

\[
\gamma_v=\frac1{\sqrt{1-v^2/c^2}},
\]

\[
t'=\gamma_v\left(t-\frac{vx}{c^2}\right),
\]

\[
x'=\gamma_v(x-vt),\qquad y'=y,\qquad z'=z.
\]

These formulas are exact for

\[
|v|<c.
\]

Source: SR.

## B4. The Poincaré group

The spacetime symmetry group is

\[
\mathbb R^{3,1}\rtimes O(3,1)
\]

with the appropriate connected subgroup and covering selected for particular particle representations.

The connected spin covering uses

\[
SL(2,\mathbb C)\longrightarrow SO^+(3,1).
\]

Its kernel is

\[
\{\pm I_2\}.
\]

Source: SPIN.

## B5. Spin as a relativistic particle label

For a massive particle with rest momentum

\[
k^\mu=(mc,0,0,0),
\]

the transformations preserving \(k^\mu\) form the rotation subgroup, with spin covering \(SU(2)\).

A massive spin-\(j\) representation has

\[
2j+1
\]

spin amplitudes at fixed momentum.

The action of a general spacetime transformation involves the momentum-dependent rotation

\[
W(\Lambda,p)
=L_{\Lambda p}^{-1}\Lambda L_p.
\]

Source: SPIN.

The document gives the rotation group and particular representations. It does not give this momentum-dependent construction.

## B6. Massless particle representations

For positive-energy massless particles with discrete helicity, the physical transformation of a helicity amplitude includes

\[
e^{-i\lambda\theta},
\]

where \(\lambda\) is helicity.

The massless little group has the structure associated with

\[
ISO(2).
\]

The physical discrete-helicity construction takes its translation part to act trivially.

Source: SPIN.

## B7. Spin spectra

For the angular momentum maps,

\[
[J_i,J_j]=i\hbar\epsilon_{ijk}J_k,
\]

\[
\mathbf J^2|j,m\rangle
=\hbar^2j(j+1)|j,m\rangle,
\]

\[
J_3|j,m\rangle=\hbar m|j,m\rangle,
\]

\[
m=-j,-j+1,\ldots,j.
\]

Source: QM, chapter 3.

These statements distinguish the three-dimensional rotation group from the \(2j+1\)-dimensional complex amplitude space.

## B8. Colour representations

The textbook contains, among others,

\[
\mathbf3,\qquad\overline{\mathbf3},\qquad
\mathbf8,\qquad\mathbf1.
\]

The tensor products satisfy

\[
\mathbf3\otimes\overline{\mathbf3}
=\mathbf1\oplus\mathbf8,
\]

\[
\mathbf3\otimes\mathbf3
=\overline{\mathbf3}\oplus\mathbf6,
\]

\[
\mathbf3\otimes\mathbf3\otimes\mathbf3
=\mathbf1\oplus\mathbf8\oplus\mathbf8\oplus\mathbf{10}.
\]

Source: PART, chapter 9. LIE.

## B9. General \(SU(3)\) dimensions and centre action

For highest-weight labels \((p,q)\),

\[
\dim_{\mathbb C}V_{(p,q)}
=\frac{(p+1)(q+1)(p+q+2)}2.
\]

The centre acts as

\[
D_{(p,q)}(\zeta I_3)
=\zeta^{p+2q}I.
\]

Equivalently, the centre exponent is

\[
\tau\equiv p-q\pmod3.
\]

Source: Lie-algebra representation theory, from memory.

This distinguishes the eight real dimensions of \(SU(3)\) from the dimensions of its different complex representations.

## B10. The electric group and the electric generator

With integer normalization \(n\),

\[
\rho_n(e^{i\theta})=e^{in\theta},
\]

\[
Q=\frac{e_+}{3}n.
\]

In the electroweak description,

\[
\frac{Q}{e_+}=T_L^3+Y.
\]

Source: PART, chapter 11.

## B11. The weak \(SU(2)\) and its action

The textbook electroweak \(SU(2)_L\) acts on weak doublets such as

\[
Q_L=
\begin{pmatrix}u_L\\d_L\end{pmatrix},
\qquad
L_L=
\begin{pmatrix}\nu_L\\e_L\end{pmatrix}.
\]

For \(V\in SU(2)_L\),

\[
Q_L\mapsto VQ_L,\qquad
L_L\mapsto VL_L.
\]

The corresponding right-handed charged singlets transform trivially under this factor.

Source: PART, chapters 10–11.

This is a separate group action from spin rotations.

## B12. The possible central quotients of the electroweak and colour product

In the integer hypercharge normalization,

\[
z=(\zeta I_3,-I_2,e^{i\pi/3}),
\]

\[
z^6=e.
\]

The possible subgroups are

\[
\{e\},\quad
\langle z^3\rangle,\quad
\langle z^2\rangle,\quad
\langle z\rangle.
\]

The corresponding possible global groups are

\[
\frac{SU(3)_C\times SU(2)_L\times U(1)_{\widehat Y}}
{\Gamma}.
\]

Source: GLOBAL.

## B13. The common kernel of the usual spin, colour and electric representations

For the document's ordering of groups, take

\[
\rho_{-3}(S,U,u)=u^{-3}S,
\]

\[
\rho_{2}(S,U,u)=u^2S\otimes U,
\]

\[
\rho_{-1}(S,U,u)=u^{-1}S\otimes U.
\]

Suppose all three transformations are identities.

The second and third equations give

\[
u^3=1.
\]

The first then gives

\[
S=I_2.
\]

The third gives

\[
U=uI_3.
\]

Consequently the common kernel is exactly

\[
\ker\rho_{-3}\cap\ker\rho_2\cap\ker\rho_{-1}
=
\{(I_2,\zeta^bI_3,\zeta^b):b=0,1,2\}.
\]

Therefore,

\[
\boxed{K_{\rm common}=\langle h_2\rangle.}
\]

This follows from the textbook representation assignments and the document's generator definitions.

It is a three-element subgroup.

## B14. The kernel of the document's own left action

General group-action mathematics gives

\[
\ker(G\curvearrowright G/H)
=\bigcap_{g\in G}gHg^{-1}.
\]

This is the largest normal subgroup of \(G\) contained in \(H\).

For a connected group, every finite normal subgroup is central. Indeed, for fixed \(h\) in that subgroup, the continuous map

\[
g\longmapsto ghg^{-1}
\]

has connected image in a finite set. Its image is therefore the singleton \(\{h\}\).

For the document's \(H\),

\[
h_1^ah_2^b\in Z(G)
\]

requires

\[
\Delta^a\in Z(SU(2))=\{\pm I_2\}.
\]

Since \(\Delta\) has order three,

\[
a\equiv0\pmod3.
\]

Every \(h_2^b\) is central.

Hence

\[
\boxed{\ker(G\curvearrowright G/H)=\langle h_2\rangle.}
\]

The effective left transformation group of the specified quotient is therefore

\[
G/\langle h_2\rangle.
\]

This is a mathematical consequence of the supplied Geometry that is not stated among the numbered items.

The nine-element point stabilizer and the three-element action kernel remain distinct.

## B15. Dimensions given to internal objects

The textbook distinguishes the dimension of a transformation group from the dimension of a vector of amplitudes.

| Object | Dimension |
|---|---:|
| \(U(1)\) | \(1\) real |
| \(SU(2)\) | \(3\) real |
| \(SU(3)\) | \(8\) real |
| Electric irreducible representation | \(1\) complex |
| Spin-\(\frac12\) amplitude space | \(2\) complex |
| Colour triplet | \(3\) complex |
| Colour adjoint, complexified | \(8\) complex |
| Generation multiplicity in the ordinary three-generation assignment | \(3\) complex |
| Spin-\(\frac12\) colour triplet | \(6\) complex |
| Three copies of the preceding representation | \(18\) complex |

Sources: QM, PART, LIE.

A textbook principal bundle for a twelve-dimensional group over four-dimensional spacetime can itself have dimension sixteen.

\[
\dim P=4+\dim G=16.
\]

That total-space dimension follows from the bundle construction. The document assigns a particular coset point space to the arguments of its wave.

## B16. The complete fundamental group of the specified quotient

The general covering-space calculation gives more information than the nine possible returns.

The simply connected covering group is

\[
\widetilde G=SU(2)\times SU(3)\times\mathbb R.
\]

Define

\[
p(S,U,\theta)=(S,U,e^{i\theta}).
\]

The preimage of \(H\) is

\[
p^{-1}(H)=
\left\{
\left(
\Delta^a,\zeta^{a+b}I_3,\frac{2\pi b}{3}
\right):
a\in\mathbb Z/3,\ b\in\mathbb Z
\right\}.
\]

Multiplication gives

\[
(a,b)(a',b')=(a+a'\bmod3,b+b').
\]

Therefore,

\[
\boxed{\pi_1(G/H)\simeq\mathbb Z/3\times\mathbb Z.}
\]

The return map to \(H\) is

\[
(a,b)\longmapsto(a,b\bmod3).
\]

Its kernel is

\[
\{(0,3k):k\in\mathbb Z\}\simeq\mathbb Z.
\]

The exact sequence is

\[
0\longrightarrow\mathbb Z
\longrightarrow\mathbb Z/3\times\mathbb Z
\longrightarrow(\mathbb Z/3)^2
\longrightarrow0,
\]

with the first map

\[
k\longmapsto(0,3k).
\]

Thus, for example,

\[
3(0,1)=(0,3)\neq(0,0)
\]

in the fundamental group, although its return in \(H\) is the identity.

Source: COVER, §1.3, applied to the supplied quotient.

This does not conflict with N11e, whose conclusion concerns the return.

## B17. All one-dimensional unitary characters of the fundamental group

For

\[
\pi_1(G/H)\simeq\mathbb Z/3\times\mathbb Z,
\]

all one-dimensional unitary representations have the form

\[
\eta_{r,\alpha}(a,b)
=\zeta^{ra}e^{i\alpha b},
\]

with

\[
r\in\{0,1,2\},\qquad
\alpha\in\mathbb R/(2\pi\mathbb Z).
\]

Those that factor through the nine-element return group satisfy

\[
\eta_{r,\alpha}(0,3)=1,
\]

or

\[
e^{3i\alpha}=1.
\]

Hence

\[
\alpha\in
\left\{0,\frac{2\pi}{3},\frac{4\pi}{3}\right\}
\pmod{2\pi}.
\]

The nine characters of N17b constitute exactly this subset.

Sources: COVER, MULTI, elementary character theory.

No selection of these additional characters is implied.

## B18. The general representation test for the specified returns

Let the spin representation have weight \(m\), the colour representation have centre exponent \(\tau\), and the electric representation have integer winding \(n\).

Then

\[
D^{(j)}(\Delta)|j,m\rangle
=\zeta^{2m}|j,m\rangle.
\]

For the supplied subgroup,

\[
\rho(h_1^ah_2^b)
=
\zeta^{a(2m+\tau)+b(\tau+n)}
\]

on that weight and colour subspace.

An ordinary fixed vector requires

\[
2m+\tau\equiv0\pmod3,
\]

\[
\tau+n\equiv0\pmod3.
\]

For

\[
\chi(h_1)=\zeta^r,\qquad
\chi(h_2)=\zeta^s,
\]

the coefficient convention of N17e gives

\[
2m+\tau\equiv-r\pmod3,
\]

\[
\tau+n\equiv-s\pmod3.
\]

Consequently the scalar multiplicity for a colour representation \(C\) is

\[
\dim V_\rho^H
=
\dim C\,
\mathbf 1_{\tau+n\equiv0}
\sum_{m=-j}^{j}
\mathbf 1_{2m+\tau\equiv0}.
\]

The sum advances \(m\) in unit increments.

This contains N17e and N18b as exact cases.

Sources: QM, REP, LIE, applied to the specified \(H\).

## B19. The complete compact-group decomposition

With normalized invariant measure,

\[
L^2(G/H)
\simeq
\widehat{\bigoplus}_{\rho\in\widehat G}
\overline{V_\rho^H}\otimes V_\rho
\]

in the document's coefficient convention.

The multiplicity is

\[
m_\rho=\dim V_\rho^H.
\]

For the twisted construction, the fixed space is replaced by

\[
W_{\rho,\chi}
=
\{w:\rho(h)w=\overline{\chi(h)}w\}.
\]

Source: REP, homogeneous-space version from memory.

The document establishes particular finite-dimensional sectors without stating this complete decomposition.

## B20. Integration and normalization on the compact space

There is a normalized invariant measure on \(G\) satisfying

\[
\int_G f(kg)\,dg
=
\int_G f(g)\,dg
=
\int_G f(gk)\,dg.
\]

Its pushforward to \(G/H\) satisfies

\[
\int_{G/H}f(\xi)\,d\mu(\xi)
=
\int_G f(\pi(g))\,dg.
\]

For scalar functions,

\[
\langle f_1,f_2\rangle
=
\int_{G/H}\overline{f_1(\xi)}f_2(\xi)\,d\mu(\xi).
\]

Source: REP.

Neither a probability interpretation nor a particular physical normalization is fixed by those mathematical identities alone.

## B21. General metric dependence of the Laplacian

On a Riemannian manifold with metric matrix \(g_{ab}\), inverse \(g^{ab}\) and determinant \(g\), the positive scalar Laplacian is

\[
\Delta f
=
-\frac1{\sqrt{|g|}}
\partial_a\!\left(
\sqrt{|g|}\,g^{ab}\partial_b f
\right).
\]

Source: GEOM, chapter 7.

For the bi-invariant product metric of N13a, the representation eigenvalue on a matrix coefficient is

\[
\lambda_{j,(p,q),n}
=
\frac{j(j+1)}{R_S^2}
+
\frac{C_2(p,q)}{R_C^2}
+
\frac{n^2}{R_E^2},
\]

where, with the stated generator normalization,

\[
C_2(p,q)
=
\frac{p^2+q^2+pq+3p+3q}{3}.
\]

The coefficient must belong to a sector that descends to the chosen quotient or satisfies its specified character condition.

Sources: QM, PART, LIE. Combined spectral expression from memory.

For a colour triplet and spin-\(\frac12\),

\[
j(j+1)=\frac34,\qquad C_2(1,0)=\frac43.
\]

Thus the mathematical eigenvalue in that particular metric is

\[
\lambda
=
\frac{3}{4R_S^2}
+\frac{4}{3R_C^2}
+\frac{n^2}{R_E^2}.
\]

No physical energy or frequency assignment follows here without additional physical mathematics.

## B22. Choice of wave space

For ordinary quantum states, the textbook construction uses a complex Hilbert space

\[
\mathcal H,
\]

with nonzero vectors representing the same pure state when

\[
|\psi'\rangle=z|\psi\rangle,
\qquad z\in\mathbb C\setminus\{0\}.
\]

Normalized vectors satisfy

\[
\langle\psi|\psi\rangle=1.
\]

An outcome represented by an orthogonal projection \(P_a\) has probability

\[
\Pr(a|\psi)=\langle\psi|P_a|\psi\rangle.
\]

Source: QM, chapter 1.

N16a permits a general set \(V\) without specifying this structure.

## B23. Time evolution

For a time-independent Hermitian energy map \(H_{\rm qm}\),

\[
i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle
=H_{\rm qm}|\psi(t)\rangle,
\]

\[
|\psi(t)\rangle
=
e^{-iH_{\rm qm}(t-t_0)/\hbar}|\psi(t_0)\rangle.
\]

For an explicitly time-dependent energy map,

\[
U(t,t_0)
=
\mathcal T
\exp\!\left(
-\frac{i}{\hbar}\int_{t_0}^t H_{\rm qm}(s)\,ds
\right),
\]

under the conditions required for that evolution to exist.

Source: QM, chapter 2.

N16a specifies the wave's domain. It supplies no evolution equation.

## B24. What fixes a finite step table

For a finite set of orthonormal states \(|a\rangle\),

\[
H_{ab}=\langle a|H_{\rm qm}|b\rangle,
\]

\[
T_{ab}(\epsilon)
=\langle a|e^{-i\epsilon H_{\rm qm}/\hbar}|b\rangle.
\]

Unitarity gives

\[
\sum_c\overline{T_{ca}}T_{cb}=\delta_{ab}.
\]

For equal time steps,

\[
U(m\epsilon)=T(\epsilon)^m.
\]

The textbook requires the energy matrix and the specification of the basis and time interval to determine that table.

Source: QM.

There is no unique step table determined solely by the cardinality or dimension of a configuration space.

## B25. The finite sum over paths

For \(m\) steps,

\[
K_m(f,i)=
\sum_{x_1,\ldots,x_{m-1}}
\prod_{k=1}^{m}
T_{x_kx_{k-1}},
\]

where

\[
x_0=i,\qquad x_m=f.
\]

For a step-dependent table,

\[
K_m=T_mT_{m-1}\cdots T_1.
\]

Source: QM, PATH.

The mathematical identity follows by repeated matrix multiplication.

## B26. Meaning of the sum for continuous configuration spaces

For the nonrelativistic Hamiltonian

\[
H_{\rm qm}=
\frac{\mathbf p^2}{2m}+V(\mathbf x),
\]

write

\[
T=\frac{\mathbf p^2}{2m}.
\]

Under the hypotheses of the Trotter product theorem,

\[
e^{-it(T+V)/\hbar}
=
\operatorname*{s-lim}_{N\to\infty}
\left(
e^{-itT/(N\hbar)}
e^{-itV/(N\hbar)}
\right)^N.
\]

Here the strong limit means convergence on every vector in the Hilbert space.

For example, a bounded continuous real potential \(V\) gives a standard setting for the self-adjoint sum with the free kinetic term.

With

\[
\epsilon=\frac{t_f-t_i}{N},
\]

the associated time-sliced expression in \(d\) spatial dimensions is

\[
K_N=
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{dN/2}
\int_{\mathbb R^{d(N-1)}}
\prod_{k=1}^{N-1}d^dx_k
\]

\[
{}\times
\exp\!\left[
\frac{i}{\hbar}
\sum_{k=0}^{N-1}
\left(
\frac{m|x_{k+1}-x_k|^2}{2\epsilon}
-\epsilon V(x_k)
\right)
\right].
\]

The oscillatory integrals require their specified interpretation.

The strong limit of the evolution maps does not by itself establish pointwise convergence of every kernel expression.

Sources: PATH, LIMIT.

The document supplies no corresponding limiting construction for \(E\times G/H\).

## B27. Imaginary-time construction

For

\[
H_{\rm qm}
=-\frac{\hbar^2}{2m}\nabla^2+V
\]

and a bounded continuous real potential, one exact probabilistic representation is

\[
\left(e^{-\tau H_{\rm qm}/\hbar}f\right)(x)
=
\mathbb E_x\left[
\exp\!\left(
-\frac1\hbar\int_0^\tau V(B_s)\,ds
\right)
f(B_\tau)
\right],
\]

where the Brownian process has covariance

\[
\mathbb E[(B_s^i-B_0^i)(B_t^j-B_0^j)]
=
\frac{\hbar}{m}\min(s,t)\delta^{ij}.
\]

Source: Feynman–Kac formula. M. Kac, Transactions of the American Mathematical Society **65** (1949), 1–13. Precise modern formulation from memory.

This is an imaginary-time construction. Its positive measure is distinct from the oscillatory real-time expression.

## B28. Relativistic energy and momentum at arbitrary subluminal speed

For a massive free particle,

\[
\gamma_v=(1-v^2/c^2)^{-1/2},
\]

\[
E=\gamma_vmc^2,
\]

\[
\mathbf p=\gamma_vm\mathbf v,
\]

\[
E^2=m^2c^4+c^2|\mathbf p|^2.
\]

The kinetic energy is exactly

\[
K=(\gamma_v-1)mc^2.
\]

The nonrelativistic energy expression is the limit

\[
\lim_{v/c\to0}\frac{K}{mv^2/2}=1.
\]

Source: SR.

## B29. Relativistic action

For a massive free particle on a future-directed timelike path,

\[
S=-mc^2\int d\tau.
\]

Using coordinate time,

\[
S=-mc^2\int_{t_i}^{t_f}
\sqrt{1-\frac{|\dot{\mathbf x}|^2}{c^2}}\,dt.
\]

After removing the constant rest-energy contribution, the exact kinetic Lagrangian is

\[
L_{\rm kin}
=
mc^2\left(
1-\sqrt{1-\frac{v^2}{c^2}}
\right).
\]

It satisfies

\[
\lim_{v/c\to0}
\frac{L_{\rm kin}}{mv^2/2}=1.
\]

Source: Classical relativistic mechanics, from memory.

This timelike action does not define the value contributed by every continuous event path of N24a.

## B30. Relativistic wave equations

For a free scalar particle, one conventional relativistic equation is

\[
\left(
\frac1{c^2}\frac{\partial^2}{\partial t^2}
-\nabla^2+\frac{m^2c^2}{\hbar^2}
\right)\phi=0.
\]

For a free spin-\(\frac12\) particle, a Hamiltonian form is

\[
i\hbar\partial_t\psi
=
\left(
-i\hbar c\,\boldsymbol\alpha\cdot\nabla
+\beta mc^2
\right)\psi,
\]

with

\[
\{\alpha_i,\alpha_j\}=2\delta_{ij}I,
\]

\[
\{\alpha_i,\beta\}=0,\qquad \beta^2=I.
\]

Source: P. A. M. Dirac, Proceedings of the Royal Society A **117** (1928), 610–624. Scalar equation from memory.

The supplied Geometry defines no corresponding spacetime evolution for its wave.

## B31. A step backwards in coordinate time

Three separate textbook constructions must be distinguished.

### Ordinary quantum evolution

For a time-independent Hermitian energy matrix,

\[
U(-\epsilon)=U(\epsilon)^{-1}=U(\epsilon)^\dagger.
\]

A negative time interval reverses the evolution map.

### Parametrized relativistic paths

A history can satisfy

\[
\frac{dx^0}{d\lambda}<0
\]

on an interval without reversing the auxiliary parameter \(\lambda\).

A sign change of that derivative is a statement about the coordinate history being integrated.

### Relativistic propagation

In units \(\hbar=c=1\), let

\[
E_{\mathbf p}=\sqrt{\mathbf p^2+m^2}.
\]

The time-ordered free scalar expression is

\[
D_F(t,\mathbf x)
=
\int\frac{d^3p}{(2\pi)^3\,2E_{\mathbf p}}
\left[
\Theta(t)e^{-iE_{\mathbf p}t+i\mathbf p\cdot\mathbf x}
+
\Theta(-t)e^{iE_{\mathbf p}t-i\mathbf p\cdot\mathbf x}
\right].
\]

For a charged scalar, the two time orderings admit the particle and antiparticle interpretation.

Sources: REL. Exact scalar expression from memory.

A negative coordinate-time step in N24a is only a permitted piece of a continuous curve. The document assigns it none of these three additional mathematical meanings.

## B32. The textbook generation space

For the three-generation assignment,

\[
V_{\rm generation}=\mathbb C^3.
\]

For the stated spin and colour representation,

\[
\mathcal V
=
\mathbb C^3_{\rm generation}
\otimes\mathbb C^2_{\rm spin}
\otimes\mathbb C^3_{\rm colour}.
\]

Thus

\[
\dim_{\mathbb C}\mathcal V=18.
\]

The textbook physical assignment includes the same number of generations for the ordinary quark and lepton families.

Source: PART.

## B33. Mass matrices and physical mixing

For quarks, write

\[
U_{uL}^\dagger M_u U_{uR}
=
\operatorname{diag}(m_u,m_c,m_t),
\]

\[
U_{dL}^\dagger M_d U_{dR}
=
\operatorname{diag}(m_d,m_s,m_b).
\]

The weak transition contains

\[
V_{\rm CKM}=U_{uL}^\dagger U_{dL}.
\]

In a column notation,

\[
\overline{u_L}\gamma^\mu V_{\rm CKM}d_L
\]

contains the transition amplitudes.

Source: MIX, PART.

The textbook mass matrices and the physical transition are absent from N27c's passive change of copy basis.

## B34. Neutrino mixing and propagation

In a three-active-neutrino unitary mixing description,

\[
|\nu_\alpha\rangle
=\sum_iU_{\alpha i}^*|\nu_i\rangle.
\]

For a specified common momentum \(\mathbf p\), free propagation over time \(t\) gives

\[
A_{\alpha\to\beta}(t)
=
\sum_i
U_{\beta i}U_{\alpha i}^*
e^{-iE_it/\hbar},
\]

\[
E_i=\sqrt{|\mathbf p|^2c^2+m_i^2c^4},
\]

\[
P_{\alpha\to\beta}(t)=
|A_{\alpha\to\beta}(t)|^2.
\]

Source: Griffiths, *Introduction to Elementary Particles*, chapter 12. Common-momentum plane-wave formulation from memory.

These formulas retain the exact energies for the stated preparation. No high-energy expansion has been used.

## B35. Inertia of a composite system

For total energy \(E\) and total momentum \(\mathbf P\),

\[
M=\frac1{c^2}
\sqrt{E^2-c^2|\mathbf P|^2}.
\]

For a bound system at rest with specified separated constituents,

\[
E_{\rm rest}
=
\sum_i m_ic^2-E_{\rm bind},
\]

where \(E_{\rm bind}\) is defined as the positive energy required for the specified separation.

Then

\[
M=\sum_i m_i-\frac{E_{\rm bind}}{c^2}.
\]

Source: SR, PART, chapter 3.

For a fixed-rest-mass point particle, the exact momentum response is

\[
\mathbf F=\frac{d}{dt}(\gamma_vm\mathbf v).
\]

Resolving the acceleration parallel and perpendicular to the velocity,

\[
F_\parallel=\gamma_v^3ma_\parallel,
\qquad
F_\perp=\gamma_vma_\perp.
\]

This follows by differentiating the momentum formula.

## B36. Electric response

For a point particle,

\[
\frac{d\mathbf p}{dt}
=
q(\mathbf E+\mathbf v\times\mathbf B).
\]

The energy transfer satisfies

\[
\frac{dE}{dt}=q\mathbf E\cdot\mathbf v.
\]

For a conserved electric current,

\[
\partial_t\rho+\nabla\cdot\mathbf J=0.
\]

For a neutral composite object in a linear static electric-response regime,

\[
p_i=\sum_j\alpha_{ij}E_j.
\]

The last expression is exact within the stipulated linear-response description. It is not a universal expression at arbitrary applied strength.

Source: Griffiths, *Introduction to Electrodynamics*, chapters 4, 5 and 7.

There is no response mathematics of this kind in N18c or N27f.

## B37. The excluded response

**NOT COMPARED IN THIS RUN.**

No version of that response is supplied here.

---

# 8. List C — Textbook statements contradicted by the document

**No direct contradiction is established by the supplied N items.**

There are substantial differences in the physical objects used. The following are the places where treating two distinct mathematical roles as identical would produce an apparent contradiction.

## C1. Nine-element stabilizer versus three-element kernel

The document gives

\[
\operatorname{Stab}_G(\pi(e))=H,
\qquad |H|=9.
\]

The textbook particle representations give

\[
K_{\rm common}=\langle h_2\rangle,
\qquad |K_{\rm common}|=3.
\]

The general mathematical relationship is

\[
\ker(G\curvearrowright G/H)
=
\bigcap_{g\in G}gHg^{-1}
=
\langle h_2\rangle.
\]

There is therefore no equation in the supplied document requiring

\[
9=3.
\]

The precise difference is that \(h_1\) is included among the identifications of the reference internal point.

It is absent from the common kernel of transformations.

## C2. A nonnormal subgroup versus a central quotient

The document gives

\[
H\not\trianglelefteq G.
\]

The familiar textbook global quotients use

\[
\Gamma\leq Z(G_{\rm SM}).
\]

The mathematical objects are respectively a homogeneous point space and a quotient transformation group.

N9i expressly states the failure of the natural group multiplication on its quotient. It does not assert that the specified \(H\) gives the ordinary textbook quotient transformation group.

## C3. Twelve internal directions versus finite-dimensional amplitudes

The document gives

\[
\dim_{\mathbb R}G/H=12.
\]

The textbook gives, for example,

\[
\dim_{\mathbb C}V_{\rm spin}=2,
\qquad
\dim_{\mathbb C}V_{\rm colour}=3.
\]

These dimensions refer to different mathematical spaces.

Indeed, N18b itself contains

\[
\dim_{\mathbb C}V=6,
\qquad
\dim_{\mathbb C}(\overline W\otimes V)=18.
\]

There is no assertion of an equality between the dimension of the point space and the dimension of the amplitude space.

## C4. Absence of an ordinary scalar lepton sector

The document derives

\[
(\mathbb C^2)^H=0
\]

for the specified ordinary scalar matrix coefficients.

The textbook contains nonzero lepton spin amplitudes in

\[
\mathbb C^2.
\]

The textbook amplitudes are not required to satisfy

\[
\rho_n(h_1)\xi=\xi.
\]

The document also explicitly considers the nonzero twisted alternative.

It makes no assertion that all physical lepton states must be represented by the excluded ordinary scalar coefficients.

## C5. Three copies from \(H\) versus three textbook generations

The document derives

\[
\dim W=3
\]

in a specified sector.

The textbook uses

\[
N_{\rm generation}=3
\]

as an empirical particle assignment.

There is an exact numerical agreement and a distinct source for the count. Neither statement asserts the negation of the other.

## C6. Backwards coordinate-time movement

The document permits paths with

\[
t(\lambda_2)<t(\lambda_1),
\qquad \lambda_2>\lambda_1.
\]

Ordinary future-directed classical massive trajectories satisfy

\[
\frac{dt}{d\tau}>0.
\]

N24a defines the path domain. It does not identify every continuous curve in that domain with a realized classical massive-particle trajectory.

The relativistic textbook also contains parametrized path integration with unrestricted coordinate-time histories.

The statements therefore address different path classes.

## C7. Arbitrary metric versus a selected invariant quadratic form

The document derives a 56-parameter family.

The textbook uses particular invariant inner products for particular representations and physical constructions.

Neither N13 nor N15 asserts an equality between the document's general metric and every textbook quadratic form.

## C8. Flavour basis change versus physical transition

The document gives

\[
v'=(\overline M)^{-1}v
\]

for the same wave.

The textbook gives

\[
V_{\rm CKM}=U_{uL}^\dagger U_{dL}
\]

inside an actual weak transition.

N27c includes the overlap relationship under its stated conditions. It does not identify the passive coefficient change with an evolution or transition amplitude.

### Observational consequences of List C

There are no DISAGREES items requiring a two-sided observational prediction.

In particular, the different physical Geometry of N2b, N3a and N7 does not yet supply a competing numerical prediction for a specified measurement solely through its point set, covering structure and possible metrics.

The unavailable dynamics, metric selection and wave selection prevent such a numerical comparison from being made from this document alone.

---

# 9. List D — Textbook mathematics used without identification as textbook physics

A distinction is needed between standard mathematics, shared physical conventions and a physical premise imported from a textbook.

The presence of a familiar formula does not establish where its writer obtained it. The classifications below identify mathematical correspondence and the attribution available in the supplied material.

## D1. Shared physical conventions

| Items | Shared statement | Textbook provenance | Status in the supplied mathematics |
|---|---|---|---|
| N1a, N1b | \(E=\mathbb R\times\mathbb R^3\) in global coordinates | SR | Attributed to the document's own premise and cited files |
| N4a | \(s=ct\) | SR | Attributed to the site |
| N4c | \(c=C\) for the named speed | SR, SI | Attributed to the register and site |
| Section 0, N9a | \(SU(2)\) named for spin | QM, SPIN | Group naming supplied by the document |
| Section 0, N9a | \(SU(3)\) named for colour | PART | Group naming supplied by the document |
| Section 0, N9a | \(U(1)\) named for electric charge | PART | Group naming supplied by the document |
| N13a | \(T_j=\sigma_j/2\), \(T'_a=\lambda_a/2\) | QM, PART | Named matrices and normalization, without textbook physics attribution |
| N13a | \(2\operatorname{tr}(T_iT_j)=\delta_{ij}\) | QM, PART | Attributed to site conventions |
| N17e | \(u^nS\) for the singlet spin-\(\frac12\) representation | QM, PART | Attributed to Article 4.3 |
| N18b | \(u^n(S\otimes U)\) for a spin-\(\frac12\) colour triplet | QM, PART | Attributed to Article 4.1 |
| N18b | \(n=3Q/e_+\) | Electric representation normalization | Appears in the cited representation formula |
| N27c | \(M=U_u^\dagger U_d\) as an overlap of orthonormal bases | MIX | Attributed to the site, with the mathematical condition explicitly stated |

These are shared constructions or conventions. The available text does not establish direct historical borrowing from a particular textbook.

## D2. Shared mathematical results used with explicit mathematical attribution

The following are already accompanied by mathematical references in the document.

- N5c — Brouwer's invariance of domain.
- N6a — the closed-subgroup theorem and the matrix-group construction.
- N9f — the smooth quotient theorem.
- N11b — path lifting.
- N13b — the covering argument and Hopf–Rinow.
- N22 — simple connectedness of \(SU(n)\).

They are standard mathematical results. Their use supplies no additional physical premise.

## D3. Shared mathematics used without a separate textbook attribution

| Items | Mathematical content |
|---|---|
| N3b | Cardinality of finite-dimensional real coordinate spaces and transported topology |
| N4b | Invertibility of a linear scaling |
| N5a, N5b | Dimension of products and discrete quotients |
| N6a | Matrix exponential, \(\det e^X=e^{\operatorname{tr}X}\), real dimension counting |
| N9a′–N9e | Cosets, direct products, cyclic groups and free actions |
| N9g | Spectral decomposition of a unitary matrix |
| N9h | Stabilizers and equivariant maps |
| N9i | Normality criterion for quotient multiplication |
| N11a–N11e | Covering transformations, character multiplication and endpoint tests |
| N12 | Ordered telescoping products |
| N13a′ | Fourier functions on a circle |
| N13b | Trace invariance under conjugation |
| N15a | Invariant inner products under a stabilizer representation |
| N15b | Rank-one matrix inversion |
| N16b | Universal property of a quotient |
| N16c′ | Periodicity of the complex exponential |
| N17a–N17c | Character equivariance and invariance of norms |
| N17e, N18b | Fixed-vector criteria for matrix coefficients |
| N18b | Complex spans of defining representations and conjugate multiplicity spaces |
| N21a, N21b | Compactness and product projections |
| N21c | Periodic matrix exponentials, simultaneous diagonalization and rank |
| N22 | Fundamental group of a torus |
| N23a′ | Dimension of products of circles |
| N24a′, N24b | Product topology and products of coverings |
| N25a, N25b | Tangent spaces and the differential of a quotient |
| N26a, N26b | Direct sums and adjoint transformations |
| N27b–N27c | Multiplicity spaces and changes of complex basis |

These are mathematical identities, definitions or theorems. Their appearance does not establish an unacknowledged physical postulate.

## D4. Physical assumptions for which direct textbook provenance cannot be established

The supplied mathematics does not establish that any of the following came from textbook physics:

\[
h_1=(\Delta,\zeta I_3,1),
\]

\[
H=\langle h_1,h_2\rangle,
\]

\[
E\times G/H
\]

as the physical Geometry,

\[
R_S,\quad R_C,\quad R_E
\]

as physical lengths per generator radian,

the numerical metric of N15b, the selected lepton character, or the site identification of the N18b multiplicity with flavour.

Their stated provenance is the document's premises, definitions and cited site material. The site material is unavailable for an independent provenance check.

## D5. Statements mentioned and expressly unused

The appearances of

\[
m=E_{\rm rest}/C^2
\]

in N18c and N27f report a relation found elsewhere and expressly exclude it from the mathematics used here.

It is therefore not an unacknowledged load-bearing textbook import in this document.

The same distinction applies to the referenced wave equations and external path-sum definitions.

---

# 10. Provenance of physical restrictions and unresolved comparisons

## 10.1 Register of physical restrictions encountered

| Restriction or assignment | Label | What depends on it | Disposition |
|---|---|---|---|
| Four real event coordinates | MODEL PREMISE, N1a | Event set | Accepted as the specified starting object |
| Global smooth event chart | Explicit conditional premise, N3b | Dimensions, topology and paths | Conditional wherever used |
| \(E\times G/H\) | MODEL PREMISE, N2b, N3a, N7 | Total space and wave domain | Accepted as the specified starting object |
| Spin, colour and electric naming of the three groups | Supplied physical assignment | Physical interpretation of the group factors | Mathematical group results remain independent of the naming |
| Right identification by \(H\) | Definition within the Geometry | Returns, quotient, fixed spaces and tangent transformations | Its mathematical consequences are derived from the displayed matrices |
| Orthogonal metric | Definition, N13a | Particular lengths and spectra | One specified mathematical choice |
| Left invariance of the metric | Explicit hypothesis, N15a | The 56-parameter classification | Conditional on left invariance |
| Numerical inverse metric | Site-dependent construction, N15b | Particular mixed lengths | Algebra supplied, external numerical provenance unverified |
| Ordinary scalar or specified character | Definition and conditional choice, N16–N17 | Allowed coefficient sectors | No global choice fixed |
| Identification of the copies with physical flavours | Site attribution, N18b | Physical interpretation of multiplicity | External identification unverified |
| Selection of two mass bases and their identification | Site attribution, N27c | Physical overlap interpretation | Conditional on a common identified space |
| Special-relativistic metric and kinematics | IMPORT, SR | Textbook comparisons only | No Geometry conclusion rests on them |
| Textbook particle assignments | IMPORT, PART, SPIN | Representation comparisons only | No Geometry premise rests on them |
| Textbook quantum dynamics | IMPORT, QM, PATH, REL | Wave and path comparisons only | No Geometry conclusion rests on them |

No additional imported physical restriction was needed to obtain the group, covering, metric-classification or multiplicity calculations in this report.

## Appendix D. Open Gaps and What Is Required to Close Each

This appendix records the mathematical information absent from the supplied document. The final column identifies the unavailable information needed for a complete comparison. It does not prescribe a choice.

| Exact gap | Why it matters | Current status | Information required for comparison |
|---|---|---|---|
| N1c, N3b — event topology and smooth structure | Determines the mathematical meaning of dimension and continuity | Global-chart calculation is conditional | The actual topology and smooth structure assigned to \(E\) |
| N1c — general event metric | Determines spacetime intervals outside the specified static discussion | No general metric supplied | The model's own metric assignment and domain |
| N15c — internal metric | Determines lengths, distances and spectral values | Exact 56-parameter classification | Which \(B\) is physically selected, if any |
| N15d — three lengths | Determines the dimensional scale of the orthogonal metric | Symbolic positive lengths | Their values, units, uncertainties and underlying observations |
| Section 11.4 — variation with event | Determines whether a single internal metric applies everywhere | Common set \(G/H\) at every event | The dependence, if any, of \(B_X\) on \(X\) |
| Section 11.5 and 11.8 — joint metric | Determines comparisons between event and internal tangent directions | No joint metric specified | The model's mathematical relation between those tangent spaces |
| N17d — kind of wave | Determines which functions or one-forms are present | Several separate constructions | The selected space of waves and transformation conditions |
| Section 11.7 — allowed returns | Determines which coefficients descend or acquire phases | General character mathematics available | The actual return requirement for each physical sector |
| N18b, N27e — physical meaning and number of copies | Determines the claimed generation content | Three copies proved for the specified scalar sector | The physical sector assignment and the unavailable twisted one-form calculation |
| N18c, N27f — inertia | Determines what constitutes the whole system and how it responds | No response mathematics supplied | The model's definition of the system and its response |
| N18c — electric response | Determines the connection between electric winding and measured response | No response mathematics supplied | The model's quantitative relationship between its wave and measured response |
| N24c — path contribution | Determines the amplitude assigned to a history | Definition resides in an unavailable file | The actual M3a and M3b expressions |
| N24d — finite domain and table | Determines a finite path calculation | No finite set or table supplied | The specified finite points, transitions and complex entries |
| N24a–N24d — continuous path sum | Determines the meaning of an unrestricted path integral | Continuous path domain supplied | The model's own relation between finite sums and continuous histories |
| N26c — physical encoding | Determines how tangent directions produce measured attributes | Particular representation examples supplied | The general mathematical correspondence claimed for those attributes |
| N27c, N27d — mixing | Determines physical transition amplitudes | Passive basis calculation and conditional overlap proved | The common-space identification, selected bases and physical transition mathematics |
| Remaining excluded response | Outside the comparison scope | NOT COMPARED IN THIS RUN | Outside this run |

---

# 11. Final findings

The most substantial exact mathematical distinction is between the **nine-element stabilizer of an internal point** and the **three-element kernel of the transformation action**.

The supplied mathematics gives

\[
\boxed{
\operatorname{Stab}_G(\pi(e))
=\langle h_1,h_2\rangle
\simeq\mathbb Z/3\times\mathbb Z/3
}
\]

and

\[
\boxed{
\ker(G\curvearrowright G/H)
=\langle h_2\rangle
\simeq\mathbb Z/3.
}
\]

The ordinary spin, colour and electric representations used in the comparison also have common kernel

\[
\boxed{\langle h_2\rangle.}
\]

The additional \(h_1\) identification changes the internal point space, its possible returns, its invariant metrics and its coefficient multiplicities.

The supplied quotient also has

\[
\boxed{\pi_1(G/H)\simeq\mathbb Z/3\times\mathbb Z,}
\]

which distinguishes the full homotopy classes of closed paths from the nine return labels.

For the selected scalar quark representation, the multiplicity is exactly

\[
\boxed{
\dim_{\mathbb C}W=
\begin{cases}
3,&n\equiv2\pmod3,\\
0,&n\not\equiv2\pmod3.
\end{cases}}
\]

The nonzero sector contains exactly

\[
\boxed{18\text{ complex amplitudes}.}
\]

These calculations require no imported physical premise beyond the specified mathematical objects and representation choices. Their physical interpretation depends on the assignments identified in the individual blocks.

No numbered item consists exclusively of mathematics belonging to the excluded subject. Its excluded parts have been marked individually.

**75 items — AGREES: 19 | AGREES IN A SPECIAL CASE: 35 | DISAGREES: 0 | SILENT: 11 | THE DOCUMENT STATES NOTHING: 10 | NOT COMPARED IN THIS RUN: 0**

**Source-term marks written: 0**