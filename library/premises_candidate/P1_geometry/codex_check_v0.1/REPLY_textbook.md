# Textbook comparison and mathematical audit of Geometry v0.1

I count **57 numbered mathematical items**, from N1a through N24d. There are also eleven entries in section 11, which I check separately.

Three mathematical discrepancies emerge under a literal reading of the formulas. They concern the product structure of the quotient, the determinant of the electric factor, and the parameter intervals of the closed paths. None of these three is an experimentally established disagreement between two physical predictions.

The particular internal geometry, its identification group and its physical interpretation have no complete counterpart in textbook physics.

## 1. Scope, premises and sources

I have used only section 0, the numbered N items and the mathematical statements in section 11. I have excluded the S sentences and every DIFFERENCE passage.

The external files, site pages, proof instructions and source documents named in the supplied material are unavailable. I have used the mathematics reproduced in the message. I have neither assumed nor verified anything else in those sources.

### The setup

The supplied mathematics specifies

\[
\begin{aligned}
E&=\mathbb R\times\mathbb R^3,\\
G&=SU(2)_{\rm spin}\times SU(3)_{\rm colour}\times U(1)_{\rm electric},\\
\zeta&=e^{2\pi i/3},\\
h_1&=(\operatorname{diag}(\zeta,\zeta^{-1}),\zeta I_3,1),\\
h_2&=(I_2,\zeta I_3,\zeta),\\
H&=\langle h_1,h_2\rangle,\\
K&=G/H,\\
\mathcal G&=E\times K.
\end{aligned}
\]

Here \(K\) and \(\mathcal G\) are abbreviations used in this audit.

### Premise table

| Premise | Provenance label | Reference | What rests on it |
|---|---|---|---|
| Events constitute \(\mathbb R\times\mathbb R^3\) | UNTRACED as a physical premise | N1a | Event coordinates and external dimension |
| The internal point belongs to \(G/H\) | UNTRACED as a physical premise | N2b, N3a, N7 | All results concerning the chosen internal geometry |
| The specific generators \(h_1,h_2\) define the physical identification | UNTRACED as a physical premise | Section 0, N9a | Returns, multiplicities and invariant metrics |
| Ordinary real, complex, matrix, Lie-group and manifold mathematics | Mathematical definitions and theorems | References below | Mathematical deductions |
| The usual topology and smooth structure of \(\mathbb R^4\) belong to \(E\) | UNTRACED where used physically | N1c, N5b, section 11.1 | Statements about the manifold dimension and smoothness of the full product |
| The positive inner products in N13 and N15 describe physical lengths | UNTRACED as a physical choice | N13a, N15a–d | Physical internal distances |
| The wave's domain is the full product | UNTRACED as a physical premise | N16a | Wave interpretation |
| The wave's representation and transformation behaviour | UNTRACED as physical choices | N17, N18b | Physical interpretation of multiplicities and twists |
| Textbook physical laws used for comparison | IMPORT, comparison only | Named individually below | Textbook side of the comparison |
| Raw instrument observations | None supplied | — | No numerical physical calibration follows |

UNTRACED here concerns the provenance of a physical premise. It does not qualify the validity of the mathematical deductions from a specified object.

### Law list

| Statement | Label | What depends on it | Disposition |
|---|---|---|---|
| The specified space and identification are the physical Geometry | UNTRACED | Physical interpretation of \(E\times G/H\) | Starting object in this document. Its physical provenance cannot be independently checked |
| Group products, finite covering, dimension, lifting and invariant-form results | DERIVED from the specified mathematical objects, subject to the individual findings below | Internal geometry | Criterion 1 for the deductions demonstrated |
| Choosing one invariant metric as the physical metric | UNTRACED | Physical lengths and spectra | Unsettled |
| Identifying the three-dimensional invariant multiplicity space with physical flavour | UNTRACED | Flavour interpretation | For review separately from the dimension calculation |
| Choosing a scalar, twisted scalar or twisted one-form as the physical wave | UNTRACED | Wave predictions | Unsettled |
| Interpreting unrestricted paths as physically contributing histories | UNTRACED | Sum over paths | N24 supplies the domain only |
| \(m=E_{\rm rest}/C^2\) as mentioned in N18c | IMPORT, special relativity | Nothing calculated in this document | Criterion 2 here |
| Textbook equations of relativity, quantum mechanics and quantum field theory below | IMPORT, comparison only | No model derivation | Criterion 2 |

There is no use of Einstein's field equations in the mathematical calculations of this document.

### Reference key

I use the following named references throughout. Where I cannot place a statement sufficiently precisely, I explicitly write **from memory**.

| Key | Reference |
|---|---|
| SR | Einstein, *On the Electrodynamics of Moving Bodies* (1905), §§1–3, 10 |
| GR | Wald, *General Relativity* (1984), chapters 2, 3 and 8, and §12.1 |
| GT | Nakahara, *Geometry, Topology and Physics*, 2nd ed., chapters 4–6 and 9–10 |
| LG | Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., chapters 2–3, with individual further results identified below |
| SM | Lee, *Introduction to Smooth Manifolds*, 2nd ed., chapters 1, 3 and 21 |
| AT | Hatcher, *Algebraic Topology*, chapter 1, particularly §1.3 and Proposition 1.30 |
| QFT | Peskin and Schroeder, *An Introduction to Quantum Field Theory*, chapters 2, 3, 9, 15 and 20 |
| REP | Weinberg, *The Quantum Theory of Fields*, vol. I, §2.5 |
| PI | Feynman and Hibbs, *Quantum Mechanics and Path Integrals*, chapters 2–3 |
| FP | Feynman, *Space-Time Approach to Non-Relativistic Quantum Mechanics* (1948), §§2–4 |
| MC | Laidlaw and Morette DeWitt, *Feynman Functional Integrals for Systems of Indistinguishable Particles* (1971) |
| HG | Besse, *Einstein Manifolds*, chapter 7, homogeneous spaces |

### Meaning of the verdicts

A mathematical theorem used in textbook physics counts as an agreement when the document gives an exact instance of that theorem. This does not attribute the choice of \(H\), or its physical interpretation, to the textbook.

SILENT includes cases where the textbook has mathematics for a wider class of objects and makes no corresponding physical selection.

For NOT STATED ON FILE entries, SILENT records the restricted check requested in the question. It does not assert that all textbooks are silent on the subject.

---

# 2. Section 0 — independent checks

## 2.1 The groups

The textbook definitions are

\[
SU(n)=\{A\in M_n(\mathbb C):A^\dagger A=I_n,\ \det A=1\},
\]

\[
U(1)=\{u\in\mathbb C:|u|=1\}.
\]

Their direct product has multiplication

\[
(S,U,u)(S',U',u')=(SS',UU',uu').
\]

The identity is exactly

\[
(I_2,I_3,1).
\]

These are mathematical definitions. See LG, chapters 2–3.

The assignment of the first factor to spin, the second to colour and the third to electric charge is an additional physical identification.

In particular, the familiar Standard Model expression

\[
SU(3)_C\times SU(2)_L\times U(1)_Y
\]

has different physical assignments. Its \(SU(2)_L\) is weak isospin. Its \(U(1)_Y\) is weak hypercharge. This distinction persists even though the dimensions of the covering groups agree.

## 2.2 The cube root

Exactly,

\[
\zeta=\cos(2\pi/3)+i\sin(2\pi/3)
      =-\frac12+\frac{\sqrt3}{2}i,
\]

\[
\zeta^2=-\frac12-\frac{\sqrt3}{2}i=\zeta^{-1},
\]

\[
\zeta^3=1,\qquad
1+\zeta+\zeta^2=0.
\]

For \(k\in\mathbb Z\),

\[
\zeta^k=1
\iff
\frac{2\pi k}{3}\in2\pi\mathbb Z
\iff
3\mid k.
\]

All these statements check exactly.

## 2.3 The complete small-group calculation

Put

\[
A=\operatorname{diag}(\zeta,\zeta^{-1}).
\]

Then

\[
h_1^ah_2^b=(A^a,\zeta^{a+b}I_3,\zeta^b).
\]

The complete table, with exponents reduced modulo three, is

| \(a\) | \(b\) | Spin | Colour | Electric | Factors necessarily moved |
|---:|---:|---|---|---|---|
| 0 | 0 | \(I_2\) | \(I_3\) | \(1\) | None |
| 1 | 0 | \(A\) | \(\zeta I_3\) | \(1\) | S, C |
| 2 | 0 | \(A^2\) | \(\zeta^2I_3\) | \(1\) | S, C |
| 0 | 1 | \(I_2\) | \(\zeta I_3\) | \(\zeta\) | C, E |
| 0 | 2 | \(I_2\) | \(\zeta^2I_3\) | \(\zeta^2\) | C, E |
| 1 | 2 | \(A\) | \(I_3\) | \(\zeta^2\) | S, E |
| 2 | 1 | \(A^2\) | \(I_3\) | \(\zeta\) | S, E |
| 1 | 1 | \(A\) | \(\zeta^2I_3\) | \(\zeta\) | S, C, E |
| 2 | 2 | \(A^2\) | \(\zeta I_3\) | \(\zeta^2\) | S, C, E |

Multiplication and inversion are

\[
(a,b)(a',b')=(a+a',b+b')\pmod3,
\]

\[
(a,b)^{-1}=(-a,-b)\pmod3.
\]

Thus

\[
|H|=9,\qquad H\cong \mathbb Z_3\oplus\mathbb Z_3,
\]

with exactly eight nonidentity elements, each of order three.

The following distinction will matter.

\[
H\not\trianglelefteq G.
\]

Indeed, conjugating \(A\) by a general spin matrix changes its eigendirections, whereas every spin entry of \(H\) is diagonal. Consequently \(G/H\) has the stated homogeneous-space structure. The ordinary multiplication of representatives does not make it a quotient group.

## 2.4 Lie algebra

The textbook result is

\[
\mathfrak g
=\mathfrak{su}(2)\oplus\mathfrak{su}(3)\oplus i\mathbb R,
\]

\[
\operatorname{Ad}(k)Y=kYk^{-1}.
\]

These agree exactly with section 0.

## 2.5 Paths

The standard topological definition is

\[
\gamma:[0,1]\longrightarrow M
\]

continuous, with

\[
\gamma(0)=\gamma(1)
\]

for a closed path.

See AT, chapter 1.

This definition requires a topology on \(M\). The document supplies the quotient topology of \(G/H\). It separately records the missing specification of the topology of \(E\).

---

# 3. Item-by-item comparison

## N1a — The event set

**Textbook statement**

In special relativity, choosing an inertial origin and inertial coordinates identifies Minkowski spacetime as an affine space with coordinate set

\[
\mathbb R^4\cong\mathbb R\times\mathbb R^3.
\]

SR, §§1–3. GR, chapter 2, for the more general spacetime construction.

**Verdict — AGREES.**

The dictionary is

\[
x^0=ct,\qquad (x^1,x^2,x^3)=(x,y,z).
\]

The comparison here concerns the event set and its coordinate count. Minkowski's metric is additional textbook structure.

**Kind.** Special-relativistic spacetime postulate and coordinate construction.

---

## N1b — The four coordinate functions

**Textbook statement**

\[
x^\mu=(ct,x,y,z),
\qquad \mu\in\{0,1,2,3\}.
\]

SR, §3.

**Verdict — AGREES.**

The document puts the time coordinate last. The textbook ordering is obtained by a permutation of coordinates.

**Kind.** Definition.

---

## N1c — Additional structure on the event set

**Textbook statement.** Restricted NOT STATED ON FILE check.

**Verdict — SILENT.**

The entry is well formed. A topology, smooth structure, orientation and metric are distinct structures.

N5b uses manifold dimensions. N24a uses continuous paths. These applications presuppose some relevant structure and do not independently specify it.

Section 11.2 supplies a restricted static metric. No numbered item supplies the general metric mentioned here.

The original external-source searches cannot be verified.

**Kind.** Document completeness finding.

---

## N2a — Seven separate internal spaces

**Textbook statement**

SILENT on the particular seven-space decomposition

\[
K_Q+K_S+K_C+K_F+K_I+K_G+K_E
\]

with the stated meaning of \(+\).

The textbook bundle construction is

\[
\pi_P:P\rightarrow M,\qquad P_x=\pi_P^{-1}(x),
\]

or an associated bundle

\[
P\times_\rho V\longrightarrow M.
\]

GT, chapters 9–10.

**Verdict — SILENT.**

The identified list of seven attributes and the interpretation of the formal plus signs have no corresponding textbook physical definition known to me.

**Kind.** The comparison construction is a mathematical definition.

---

## N2b — One internal quotient over every event

**Textbook statement**

A trivial fibre bundle has the form

\[
p:M\times F\rightarrow M,\qquad p(x,f)=x.
\]

GT, chapter 9.

Textbook physics makes no corresponding general selection

\[
F=
\frac{SU(2)_{\rm spin}\times SU(3)_{\rm colour}
\times U(1)_{\rm electric}}{H}
\]

with the specified \(H\).

**Verdict — SILENT.**

The product-bundle construction has an exact mathematical counterpart. The asserted physical fibre does not.

**Kind.** Bundle definition. The physical choice of fibre is model-specific.

---

## N3a — Points of the Geometry

**Textbook statement**

For a product bundle,

\[
p^{-1}(X)=\{X\}\times F.
\]

GT, chapter 9.

**Verdict — SILENT.**

The ordered-pair mathematics is standard. The textbook has no corresponding universal physical identification of a point of Geometry with

\[
(X,\xi)\in E\times G/H
\]

for this particular \(G/H\).

**Kind.** Mathematical product definition, with an additional physical premise in the document.

---

## N3b — Sixteen dimensions

**Textbook statement**

For finite-dimensional smooth manifolds,

\[
\dim(M\times N)=\dim M+\dim N.
\]

SM, chapter 1. GT, chapter 5.

**Verdict — AGREES IN A SPECIAL CASE.**

The exact case is that \(E\) carries a four-dimensional manifold structure and the product has the product manifold structure.

Then

\[
\dim\mathcal G=4+(3+8+1)=16.
\]

The arithmetic is exact.

N1a by itself specifies a set. Manifold dimension is a statement about additional structure.

**Kind.** Derived mathematical theorem.

---

## N4a — The coordinate \(s=ct\)

**Textbook statement**

\[
x^0=ct.
\]

SR, §3, together with the conventional length-valued time coordinate.

**Verdict — AGREES.**

\[
s=x^0.
\]

The dimensions are

\[
[c]=LT^{-1},\qquad [t]=T,\qquad [s]=L.
\]

**Kind.** Coordinate definition.

---

## N4b — The bijection between coordinate conventions

**Textbook statement**

The linear transformation

\[
D_c=\operatorname{diag}(1,1,1,c)
\]

is invertible when \(c\ne0\), with

\[
D_c^{-1}=\operatorname{diag}(1,1,1,c^{-1}).
\]

Elementary linear algebra, from memory.

**Verdict — AGREES.**

For every \(c>0\),

\[
D_c^{-1}D_c=D_cD_c^{-1}=I_4.
\]

The stated coordinate transformation preserves the underlying set of events.

**Kind.** Derived mathematical identity.

---

## N4c — Identification with the register's \(C\)

**Textbook statement**

Special relativity introduces the invariant propagation speed \(c\).

\[
c_{\rm light}=c
\]

in vacuum in inertial frames. SR, §2.

The SI definition assigns

\[
c=299\,792\,458\ {\rm m\,s^{-1}}
\]

exactly.

The textbook has no statement identifying its constant with the independent, unavailable register entry A6.

**Verdict — SILENT.**

The equation

\[
c=C_{\rm A6}
\]

cannot be checked without the definition and provenance of \(C_{\rm A6}\).

**Kind.** The textbook invariant-speed statement is a postulate of special relativity. The numerical SI assignment is a definition.

---

## N5a — Twelve internal dimensions

**Textbook statement**

\[
\dim_{\mathbb R}U(1)=1,
\]

\[
\dim_{\mathbb R}SU(n)=n^2-1,
\]

\[
\dim(G/H)=\dim G-\dim H
\]

for a closed Lie subgroup.

LG, chapters 2–3. SM, chapter 21.

**Verdict — AGREES.**

The finite subgroup has dimension zero. Hence

\[
1+(2^2-1)+(3^2-1)=1+3+8=12,
\]

\[
\dim G/H=12-0=12.
\]

**Kind.** Derived mathematical result.

---

## N5b — Dimensions of the full and fixed-place spaces

**Textbook statement**

\[
\dim(M\times N)=\dim M+\dim N.
\]

A singleton has dimension zero as a zero-dimensional manifold.

SM, chapter 1.

**Verdict — AGREES IN A SPECIAL CASE.**

With the usual manifold structures on the event coordinates,

\[
\dim(E\times K)=4+12=16,
\]

and

\[
\dim(\{(x_0,y_0,z_0)\}\times\mathbb R\times K)
=0+1+12=13.
\]

Both numbers check exactly.

The special-case condition is the same one identified in N3b.

**Kind.** Derived mathematical result.

---

## N5c — No single chart on the internal space

**Textbook statement**

A coordinate chart of an \(n\)-manifold is a homeomorphism

\[
\varphi:U\rightarrow V\subset\mathbb R^n
\]

onto an open set.

No nonempty compact manifold of positive dimension admits a chart covering the entire manifold.

SM, chapter 1. GT, chapter 5.

**Verdict — AGREES.**

If the image of \(K\) were open and compact in \(\mathbb R^{12}\), it would also be closed. Connectedness gives

\[
\varphi(K)=\mathbb R^{12},
\]

which is noncompact.

The separate representative count is

\[
|\pi^{-1}(\xi)|=|H|=9.
\]

**Kind.** Definition of chart and derived topological theorem.

---

## N6a — Dimensions of the three groups

**Textbook statement**

\[
\mathfrak{su}(n)
=\{X:X^\dagger=-X,\ \operatorname{tr}X=0\},
\]

\[
\mathfrak u(1)=i\mathbb R.
\]

LG, chapters 2–3.

**Verdict — AGREES.**

Independent count for an anti-Hermitian matrix:

- \(n\) real diagonal parameters.
- \(n(n-1)/2\) complex off-diagonal parameters.
- One real trace condition.

Hence

\[
n+2\frac{n(n-1)}2-1=n^2-1.
\]

For the two special unitary groups,

\[
\dim SU(2)=4-1=3,
\]

\[
\dim SU(3)=9-1=8.
\]

For \(SU(3)\),

\[
\dim(\text{diagonal})=3-1=2,
\]

\[
\dim(\text{off-diagonal})=2\binom32=6.
\]

For the second check put

\[
M(a,b)=
\begin{pmatrix}
a&-\bar b\\
b&\bar a
\end{pmatrix}.
\]

Then

\[
M^\dagger M=(|a|^2+|b|^2)I_2,
\]

\[
\det M=|a|^2+|b|^2.
\]

On the unit sphere in \(\mathbb C^2\), both requirements hold. Conversely, the determinant fixes the otherwise free phase of the second column. Thus

\[
SU(2)\cong S^3
\]

as smooth manifolds.

**Kind.** Derived Lie-group and linear-algebra results.

---

## N7 — The same internal set at every event

**Textbook statement**

For a trivial bundle,

\[
E\times F\longrightarrow E
\]

has fibre \(F\) at every event.

GT, chapter 9.

**Verdict — SILENT.**

The specific physical assertion

\[
F=G/H
\]

with this \(H\), at every physical event, has no corresponding textbook prescription.

**Kind.** Bundle definition on the textbook side.

---

## N9a — The identification subgroup

**Textbook statement**

For a subgroup \(H\leq G\), the homogeneous space of left cosets is

\[
G/H=\{gH:g\in G\},
\]

with

\[
gH=g'H\iff g^{-1}g'\in H.
\]

SM, chapter 21.

There is no textbook physical selection known to me of the exact pair

\[
h_1=(A,\zeta I_3,1),\qquad
h_2=(I_2,\zeta I_3,\zeta)
\]

for spin, colour and electric charge.

**Verdict — SILENT.**

The coset definition agrees. The particular identification is the new input.

**Kind.** Mathematical definition.

---

## N9b — Membership of the two generators

**Textbook statement**

A unitary matrix belongs to \(SU(n)\) precisely when its determinant is one.

LG, chapter 2.

**Verdict — AGREES.**

Direct calculation gives

\[
A^\dagger A=I_2,
\]

\[
\det A=\zeta\zeta^{-1}=1,
\]

\[
(\zeta I_3)^\dagger(\zeta I_3)=I_3,
\]

\[
\det(\zeta I_3)=\zeta^3=1.
\]

Also \(|\zeta|=1\).

Consequently

\[
h_1,h_2\in G.
\]

**Kind.** Definition applied by exact calculation.

---

## N9c — Commutation, orders and powers

**Textbook statement**

Direct-product multiplication is componentwise, and powers of commuting elements satisfy

\[
(ab)^m=a^mb^m.
\]

LG, chapter 2.

**Verdict — AGREES.**

Direct multiplication gives

\[
h_1h_2=h_2h_1=(A,\zeta^2I_3,\zeta).
\]

The general product is

\[
h_1^ah_2^b=(A^a,\zeta^{a+b}I_3,\zeta^b).
\]

Also

\[
h_1^3=h_2^3=e.
\]

Neither generator is the identity. Both therefore have order exactly three.

**Kind.** Derived group identities.

---

## N9d — The group of nine elements

**Textbook statement**

For a homomorphism \(\varphi:L\rightarrow G\),

\[
L/\ker\varphi\cong\operatorname{im}\varphi.
\]

First isomorphism theorem, from memory.

**Verdict — AGREES.**

Here define

\[
\varphi:\mathbb Z^2\rightarrow H,\quad
(a,b)\mapsto h_1^ah_2^b.
\]

The spin coordinate requires

\[
a\equiv0\pmod3
\]

for an element of the kernel. The electric coordinate requires

\[
b\equiv0\pmod3.
\]

These two conditions also make the colour coordinate trivial.

Thus

\[
\ker\varphi=3\mathbb Z\oplus3\mathbb Z,
\]

and

\[
H\cong
\mathbb Z^2/(3\mathbb Z)^2
\cong\mathbb Z_3\oplus\mathbb Z_3.
\]

The number of elements is exactly \(3^2=9\).

**Kind.** Derived mathematical result.

---

## N9e — Nine representatives and a free action

**Textbook statement**

For the right action of a subgroup on a group,

\[
gh=g\implies h=e.
\]

The orbit-stabilizer theorem gives

\[
|gH|=\frac{|H|}{|\operatorname{Stab}_H(g)|}.
\]

Group-action theorem, from memory.

**Verdict — AGREES.**

Here the stabilizer has order one. Consequently

\[
|gH|=\frac91=9.
\]

**Kind.** Derived mathematical result.

---

## N9f — Smooth quotient and covering

**Textbook statement**

A free, proper smooth action of a discrete group on a smooth manifold gives a smooth quotient for which the projection is a covering and a local diffeomorphism.

SM, chapter 21. AT, §1.3.

**Verdict — AGREES.**

A finite group acts properly. The action is free by N9e.

An identity neighbourhood satisfying

\[
U^{-1}U\cap H=\{e\}
\]

exists because the other eight elements form a finite closed set separated from the identity.

The inverse image of the corresponding quotient neighbourhood is

\[
\pi^{-1}(\pi(gU))
=\coprod_{h\in H}gUh.
\]

There are nine disjoint sheets.

The differential

\[
d\pi_g:T_gG\longrightarrow T_{\pi(g)}K
\]

is a linear isomorphism.

Hence

\[
\dim K=12.
\]

**Kind.** Derived mathematical theorem.

---

## N9g — Compactness and connectedness

**Textbook statement**

The groups \(SU(n)\) and \(U(1)\) are compact and connected, and a continuous image of a compact or connected space has the corresponding property.

LG, chapters 2–3. GT, mathematical preliminaries, from memory.

**Verdict — AGREES.**

For \(U\in SU(n)\),

\[
\sum_{i,j}|U_{ij}|^2=n.
\]

The defining equations give a closed subset of finite-dimensional Euclidean space, and the displayed identity gives boundedness.

For connectedness, diagonalize

\[
U=V\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_n})V^{-1}.
\]

The determinant condition gives

\[
\sum_j\theta_j=2\pi m
\]

for \(m\in\mathbb Z\). Replace one representative angle by

\[
\theta_1-2\pi m.
\]

The eigenvalues are unchanged, and the new angle sum is zero. The interpolating path therefore stays in \(SU(n)\).

It follows exactly that \(G\), and then its continuous image \(K\), are compact and path-connected.

**Kind.** Derived mathematical result.

---

## N9h — Whether the quotient is a product

**Textbook statement**

Two distinct questions occur here.

For the original factorwise quotient projection,

\[
\ker\bigl(G\rightarrow
SU(2)/H_S\times SU(3)/H_C\times U(1)/H_U\bigr)
=H_S\times H_C\times H_U,
\]

where the kernel means the fibre over the identity cosets.

For the abstract smooth-manifold structure, an invariant map inducing a smooth bijection with smooth inverse gives a diffeomorphism, independently of whether it preserves the original factors.

SM, chapters 3 and 21. GT, chapters 5 and 9.

**Verdict — DISAGREES.**

The first assertion of N9h checks exactly:

\[
H\ne H_S\times H_C\times H_U.
\]

The concluding assertion about the quotient itself has a different answer when read as a statement about the underlying smooth space.

### Exact calculation

Let

\[
A=\operatorname{diag}(\zeta,\zeta^{-1})
\]

and define

\[
F(S)=
\begin{pmatrix}
S&0\\
0&1
\end{pmatrix}
\begin{pmatrix}
1&0\\
0&S^{-1}
\end{pmatrix}
\in SU(3).
\]

The first embedding places \(S\) in positions \(1,2\), and the second places \(S^{-1}\) in positions \(2,3\).

Then

\[
\begin{aligned}
F(SA)
&=
\operatorname{diag}(S,1)
\operatorname{diag}(A,1)
\operatorname{diag}(1,A^{-1})
\operatorname{diag}(1,S^{-1}).
\end{aligned}
\]

The middle product is

\[
\begin{aligned}
&\operatorname{diag}(\zeta,\zeta^{-1},1)
\operatorname{diag}(1,\zeta^{-1},\zeta)\\
&=\operatorname{diag}(\zeta,\zeta^{-2},\zeta)\\
&=\zeta I_3.
\end{aligned}
\]

Consequently

\[
F(SA)=\zeta F(S).
\]

Now put

\[
D(u)=\operatorname{diag}(u^{-1},u^{-1},u^2)\in SU(3).
\]

Its determinant is one, and

\[
D(\zeta u)=\zeta^{-1}D(u).
\]

Define

\[
\Psi([S,U,u])
=
\left(
[S],\,F(S)^{-1}UD(u),\,u^3
\right)
\]

with target

\[
SU(2)/\langle A\rangle\times SU(3)\times U(1).
\]

Under \(h_1\), the middle coordinate becomes

\[
F(SA)^{-1}\zeta UD(u)
=F(S)^{-1}UD(u).
\]

Under \(h_2\), it becomes

\[
F(S)^{-1}\zeta UD(\zeta u)
=F(S)^{-1}UD(u).
\]

The other coordinates are invariant as well.

For the inverse, choose \(S\) representing \([S]\) and \(u\) satisfying \(u^3=z\). Given \(([S],V,z)\), set

\[
U=F(S)VD(u)^{-1}.
\]

Changing \(S\) to \(SA^a\) and \(u\) to \(\zeta^b u\) changes this \(U\) to

\[
\zeta^{a+b}U.
\]

That is exactly the equivalence relation generated by \(H\).

Local smooth choices of representatives give a smooth inverse on the quotient. Therefore

\[
\boxed{
G/H\cong_{\rm diff}
\bigl(SU(2)/\langle A\rangle\bigr)
\times SU(3)\times U(1).
}
\]

This is a product of the form excluded by the final sentence of N9h, with

\[
H_S=\langle A\rangle,\qquad
H_C=\{I_3\},\qquad
H_U=\{1\}.
\]

The original identification still joins the three given factor coordinates. The displayed diffeomorphism mixes those coordinates. It establishes neither a factor-preserving quotient identification nor a product isometry for the metrics of N13 or N15.

**Kind.** Derived mathematical result using quotient manifolds and explicit smooth maps.

**Deciding observation.** None known. This is an exact mathematical distinction. Both descriptions can represent the same smooth manifold, with the original identification and factor structure carried separately.

---

## N9i — Left translations

**Textbook statement**

The homogeneous-space action is

\[
L_k(gH)=(kg)H.
\]

SM, chapter 21.

**Verdict — AGREES.**

For every \(h\in H\),

\[
k(gh)=(kg)h,
\]

so

\[
\pi(kgh)=\pi(kg).
\]

No normality of \(H\) is required.

**Kind.** Derived group-action result.

---

# 4. Paths and returns

## N11a — Definition of movement and return

**Textbook statement**

For a covering \(p:\widetilde M\rightarrow M\), a based loop has a unique lift from a specified starting point. Its endpoint belongs to the same fibre.

AT, §1.3.

**Verdict — AGREES.**

The dictionary is

\[
p=\pi,\quad \widetilde M=G,\quad M=K,
\]

\[
\widetilde c(0)=g,\qquad \widetilde c(1)=gh.
\]

The definition of movement as nonconstancy of a projected component is an ordinary mathematical definition.

**Kind.** Definition using the covering-space theorem.

---

## N11b — Lifts and representative independence

**Textbook statement**

Path lifting is unique for a fixed starting point. Changing the starting point by \(h'\) changes the relative endpoint by conjugation,

\[
h\longmapsto h'^{-1}hh'.
\]

AT, Proposition 1.30 and §1.3.

**Verdict — AGREES.**

The new lift is

\[
\widetilde c'(t)=\widetilde c(t)h'.
\]

Its endpoint is

\[
ghh'=(gh')(h'^{-1}hh').
\]

Since \(H\) is abelian,

\[
h'^{-1}hh'=h.
\]

For the converse,

\[
\pi(g\gamma(0))=\pi(g),
\]

\[
\pi(g\gamma(1))=\pi(gh)=\pi(g).
\]

Multiplication by a fixed invertible matrix is injective. A component is therefore constant before multiplication exactly when it is constant afterwards.

All four parts check.

**Kind.** Derived covering-space result.

---

## N11c — Which factors must move

**Textbook statement**

Endpoints differing in any projected component force that component of the path to be nonconstant.

A unitary \(1\times1\) matrix satisfies

\[
U(1)=\{(u):|u|=1\},
\]

\[
\det(u)=u.
\]

LG, chapter 2.

**Verdict — DISAGREES.**

The necessary-factor calculation and the construction of paths check exactly.

The statement in the proof that each factor is unitary with determinant one fails for the electric factor.

Write the three paths as

\[
S(t)=\operatorname{diag}
(e^{2\pi ir_St/3},e^{-2\pi ir_St/3}),
\]

\[
U(t)=\operatorname{diag}
(e^{2\pi ir_Ct/3},
e^{2\pi ir_Ct/3},
e^{-4\pi ir_Ct/3}),
\]

\[
u(t)=e^{2\pi ir_Ut/3}.
\]

The determinants are exactly

\[
\det S(t)=1,
\]

\[
\det U(t)=
e^{(2+2-4)\pi ir_Ct/3}=1,
\]

\[
\boxed{\det(u(t))=e^{2\pi ir_Ut/3}.}
\]

For example, take \(r_U=1\) and \(t=1\). Then

\[
\det(u(1))=\zeta\ne1.
\]

The electric path does satisfy the actual \(U(1)\) membership condition,

\[
|u(t)|=1.
\]

At the endpoint,

\[
e^{-4\pi ir_C/3}
=e^{2\pi ir_C/3}e^{-2\pi ir_C}
=\zeta^{r_C}.
\]

Thus all three endpoint calculations and all four listed examples are exact.

**Kind.** Derived endpoint condition and definition of the matrix groups.

**Deciding observation.** None known. The difference is decided by the determinant identity. It introduces no distinct physical prediction in the supplied mathematics.

---

## N11d — Classification of the eight nonidentity returns

**Textbook statement**

The componentwise endpoint condition is

\[
p_i(\gamma(1))\ne p_i(\gamma(0))
\implies p_i\circ\gamma
\text{ is nonconstant}.
\]

Elementary topology, from memory.

**Verdict — AGREES.**

The complete calculation is in section 2.3 above.

Exactly,

\[
\begin{aligned}
N_{SC}&=2,\\
N_{CE}&=2,\\
N_{SE}&=2,\\
N_{SCE}&=2.
\end{aligned}
\]

Therefore

\[
2+2+2+2=8.
\]

No nonidentity element has support in only one factor.

The stated example for the identity return has

\[
e^{2\pi i\cdot0}=e^{2\pi i\cdot1}=1
\]

and is nonconstant between the endpoints.

This result remains true in the original factors even with the smooth-product result of N9h.

**Kind.** Derived group and path result.

---

## N11e — Joining and repeating paths

**Textbook statement**

Covering-space monodromy gives an action of the fundamental group on the fibre. For the present abelian return group, concatenation multiplies returns,

\[
r(c_1*c_2)=r(c_1)r(c_2).
\]

AT, §1.3. MC for the physical use of homotopy classes.

**Verdict — AGREES.**

For \(k=h_1^ah_2^b\),

\[
k^m=h_1^{am}h_2^{bm},
\]

and

\[
k^3=h_1^{3a}h_2^{3b}=e.
\]

All returns have exponent dividing three.

This result concerns closure in \(G\). It does not imply that the repeated loop is contractible.

In fact, the product calculation of N9h yields

\[
\pi_1(K)
\cong\mathbb Z_3\oplus\mathbb Z.
\]

The map to the nine returns is

\[
\mathbb Z_3\oplus\mathbb Z
\rightarrow\mathbb Z_3\oplus\mathbb Z_3,
\]

\[
(a,k)\mapsto(a,k\bmod3),
\]

using the corresponding generator choices. Its kernel is

\[
\{0\}\oplus3\mathbb Z.
\]

**Kind.** Derived topological result.

---

## N12 — Ordered displacements

**Textbook statement**

Group-valued displacements obey the ordered composition equation

\[
(g_0^{-1}g_1)(g_1^{-1}g_2)\cdots
(g_{m-1}^{-1}g_m)=g_0^{-1}g_m.
\]

The same ordering principle occurs in parallel transport and Wilson lines,

\[
U(\gamma_2\circ\gamma_1)=U(\gamma_2)U(\gamma_1)
\]

under the usual left-action convention.

GT, chapter 10. QFT, chapter 15.

**Verdict — AGREES.**

The document uses right displacements. Direct cancellation gives

\[
d_1\cdots d_m
=g^{-1}gh=h.
\]

The order is essential for general legs even though the final return group \(H\) is abelian.

**Kind.** Derived group identity. The textbook parallel-transport expression comes from its definition and composition law.

---

# 5. The internal metric

## N13a — Orthogonal product metric

**Textbook statement**

The customary defining-representation normalization for the generators of \(SU(n)\) is

\[
\operatorname{tr}(T_aT_b)=\frac12\delta_{ab}.
\]

For the defining \(SU(2)\) and \(SU(3)\) representations,

\[
T_j=\frac{\sigma_j}{2},
\qquad
T'_a=\frac{\lambda_a}{2}.
\]

QFT, chapter 15.

An invariant inner product on the Lie algebra can be transported to a left-invariant metric,

\[
\langle v,w\rangle_g
=B(g^{-1}v,g^{-1}w).
\]

HG, chapter 7.

**Verdict — AGREES.**

The explicit trace checks are

\[
\operatorname{tr}(\sigma_j\sigma_k)=2\delta_{jk},
\]

\[
\operatorname{tr}(\lambda_a\lambda_b)=2\delta_{ab}.
\]

Therefore

\[
2\operatorname{tr}(T_jT_k)=\delta_{jk},
\]

\[
2\operatorname{tr}(T'_aT'_b)=\delta_{ab}.
\]

The positive weighted direct sum is exactly an invariant product inner product,

\[
B=B_S\oplus B_C\oplus B_E.
\]

The textbook construction does not fix the three physical lengths.

**Kind.** Generator normalization convention and mathematical metric definition.

---

## N13b — Trace formula, lengths and descent

**Textbook statement**

For an anti-Hermitian matrix \(Y\),

\[
-\operatorname{tr}(Y^2)
=\operatorname{tr}(Y^\dagger Y).
\]

An \(\operatorname{Ad}(G)\)-invariant inner product gives a bi-invariant metric on \(G\). A discrete subgroup acting by isometries induces a quotient metric.

HG, chapter 7. GT, chapter 6.

**Verdict — AGREES.**

For the spin part,

\[
\begin{aligned}
\operatorname{tr}(Y_S^2)
&=-\sum_{j,k}s_js_k\operatorname{tr}(T_jT_k)\\
&=-\frac12\sum_js_j^2.
\end{aligned}
\]

The same calculation for colour gives

\[
\operatorname{tr}(Y_C^2)
=-\frac12\sum_ac_a^2.
\]

Thus the stated metric is exactly

\[
B(Y,Y)
=-2R_S^2\operatorname{tr}(Y_S^2)
-2R_C^2\operatorname{tr}(Y_C^2)
+R_E^2\phi^2.
\]

For

\[
\gamma(t)=g\exp(tY)
\]

one has

\[
\gamma(t)^{-1}\dot\gamma(t)=Y.
\]

Hence for \(0\leq\theta\),

\[
L(\gamma|_{[0,\theta]})
=\theta\sqrt{B(Y,Y)}.
\]

A normalized generator has length \(R_S\theta\), \(R_C\theta\) or \(R_E\theta\), respectively.

Under right translation,

\[
(gk)^{-1}(vk)=k^{-1}(g^{-1}v)k,
\]

and cyclicity of trace gives

\[
\operatorname{tr}((k^{-1}Yk)^2)=\operatorname{tr}(Y^2).
\]

The metric therefore descends to \(K\), with \(\pi\) a local isometry.

**Kind.** Derived mathematical result.

---

## N15a — All left-invariant metrics on the quotient

**Textbook statement**

For a homogeneous space \(G/H\), invariant Riemannian metrics correspond to positive-definite symmetric bilinear forms invariant under the isotropy representation of \(H\) on

\[
\mathfrak g/\mathfrak h.
\]

HG, chapter 7.

Here

\[
\mathfrak h=0.
\]

**Verdict — AGREES.**

### Independent calculation

The spin matrix is

\[
Y_S=
\begin{pmatrix}
ix&w\\
-\bar w&-ix
\end{pmatrix}.
\]

Conjugation gives

\[
AY_SA^{-1}
=
\begin{pmatrix}
ix&\zeta^2w\\
-\overline{\zeta^2w}&-ix
\end{pmatrix}.
\]

Therefore the two-dimensional real plane of \(w\) is rotated by

\[
\frac{4\pi}{3}.
\]

The exact trigonometric values are

\[
\cos(4\pi/3)=-\frac12,
\]

\[
\sin(4\pi/3)=-\frac{\sqrt3}{2}.
\]

The remaining fixed subspace has dimension

\[
1+8+1=10.
\]

The second generator acts trivially by conjugation.

On the rotating plane write

\[
M=
\begin{pmatrix}
a&b\\
b&d
\end{pmatrix},
\qquad
J=
\begin{pmatrix}
0&-1\\
1&0
\end{pmatrix}.
\]

Then

\[
MJ=
\begin{pmatrix}
b&-a\\
d&-b
\end{pmatrix},
\]

\[
JM=
\begin{pmatrix}
-b&-d\\
a&b
\end{pmatrix}.
\]

Equality implies

\[
b=0,\qquad a=d.
\]

Thus

\[
M=pI_2,\qquad p>0.
\]

For the mixed blocks,

\[
\det(R-I)
=2-2\cos(4\pi/3)
=3.
\]

Consequently \(R-I\) is invertible, and the mixed blocks vanish.

A real symmetric \(10\times10\) matrix has

\[
10+\frac{10\cdot9}{2}=10+45=55
\]

independent entries.

Adding the rotating-plane scale gives

\[
\boxed{1+55=56}.
\]

Positive definiteness restricts these parameters to an open cone and leaves the parameter-space dimension equal to 56.

For the product metric,

\[
Y_S^2=-|w|^2I_2
\]

on the rotating plane, so

\[
-2R_S^2\operatorname{tr}(Y_S^2)
=4R_S^2|w|^2.
\]

All printed dimensions, coefficients and rotation angles check exactly.

**Kind.** Derived homogeneous-space metric theorem and linear algebra.

---

## N15b — The rank-one inverse metric

**Textbook statement**

The Sherman–Morrison formula is

\[
(A+uv^\mathsf T)^{-1}
=A^{-1}-
\frac{A^{-1}uv^\mathsf TA^{-1}}
{1+v^\mathsf TA^{-1}u}.
\]

Sherman and Morrison, *Adjustment of an Inverse Matrix Corresponding to a Change in One Element of a Given Matrix* (1950).

**Verdict — AGREES IN A SPECIAL CASE.**

The exact positive-metric case requires a real coefficient column \(Y\), the stated generator basis, and

\[
\alpha>0.
\]

Then

\[
M=\alpha I_{12}+YY^\mathsf T
\]

has eigenvalues

\[
\alpha\quad\text{with multiplicity }11,
\]

\[
\alpha+Y^\mathsf TY\quad\text{with multiplicity }1
\]

for \(Y\ne0\).

The inverse is

\[
M^{-1}
=\frac1\alpha
\left(I_{12}
-\frac{YY^\mathsf T}{\alpha+Y^\mathsf TY}\right).
\]

Direct multiplication verifies this expression exactly.

For the displayed

\[
m=\frac{p+q}{3},
\]

the traceless colour matrix is

\[
D=
\frac13
\operatorname{diag}
(-p-q,2p-q,2q-p).
\]

Its trace is zero.

An independent squared-length calculation gives

\[
\operatorname{tr}(D^2)
=\frac23(p^2-pq+q^2).
\]

With the N13 normalization, the squared Euclidean norm of the corresponding colour coefficient vector \(d\) is

\[
d^\mathsf Td
=2\operatorname{tr}(D^2)
=\frac43(p^2-pq+q^2).
\]

Consequently, if the column uses precisely those normalized coefficients,

\[
Y^\mathsf TY=
\frac43(p^2-pq+q^2)
+\frac{(p+q)^2}{36}.
\]

The colour-electric block of \(M\) is

\[
\frac m2\,d,
\]

and the corresponding block of \(M^{-1}\) is

\[
-\frac{m\,d}
{2\alpha(\alpha+Y^\mathsf TY)}.
\]

Both are nonzero when \(m\ne0\) and \(D\ne0\).

The absence of spin entries makes \(Y\) invariant under the isotropy representation. Both matrices therefore meet the invariance condition of N15a.

The external Article 4.1 is unavailable. Its numerical values and the sign of its \(\alpha\) cannot be independently checked.

**Kind.** Derived linear-algebra identity and invariant-metric criterion.

---

## N15c — Selection of an internal metric

**Textbook statement**

SILENT on which member of this particular 56-parameter family is the physical metric.

The comparison theorem gives the entire invariant family,

\[
\mathcal M_G(K)
\cong
\mathbb R_{>0}\times\operatorname{Sym}_{10}^{+}(\mathbb R).
\]

**Verdict — SILENT.**

The three-scale product metrics, the equal-scale restriction and the mixed metric of N15b are distinguishable choices within the stated family.

The two quoted external spectral-fit conclusions cannot be recomputed. The relevant operators, target spectra, fitting conditions and triangle test are absent.

**Kind.** Mathematical classification theorem. No textbook physical selection of this metric.

---

## N15d — The three radii

**Textbook statement**

SILENT on

\[
R_S,\quad R_C,\quad R_E
\]

as physical radii of this particular internal geometry.

**Verdict — SILENT.**

The numerical inputs and outputs reproduced in this item permit the following exact unit checks.

The stated hypothetical energy is

\[
10\ {\rm meV}=10^{-2}\ {\rm eV}.
\]

Using the exact SI definition of the elementary charge,

\[
10\ {\rm meV}
=1.602176634\times10^{-21}\ {\rm J}.
\]

The printed radius values convert as

\[
17.1\ \mu{\rm m}
=\frac{171}{10^7}\ {\rm m},
\]

\[
1.16\ {\rm pm}
=\frac{116}{10^{14}}\ {\rm m}.
\]

Their ratio, using the printed values alone, is exactly

\[
\frac{17.1\ \mu{\rm m}}{1.16\ {\rm pm}}
=\frac{427\,500\,000}{29}.
\]

Both source outputs show three significant digits.

If the source rounded to nearest at the displayed decimal place, their corresponding rounding intervals are

\[
17.05\ \mu{\rm m}
\leq R_S<17.15\ \mu{\rm m},
\]

\[
1.155\ {\rm pm}
\leq R_E<1.165\ {\rm pm},
\]

subject to the source's tie convention.

These are rounding intervals, not measurement uncertainties.

The equations connecting the hypothetical energy and the electron to the two radii are absent. The two numerical predictions therefore cannot be recomputed from the supplied mathematics. No particular value of \(R_C\) follows.

**Kind.** The hypothetical energy and the choice of speed are model inputs. The SI unit conversions are definitions. No raw observation establishing the radii is supplied.

---

# 6. The wave

## N16a — The map on the full Geometry

**Textbook statement**

A classical field in a trivial bundle is a section

\[
s:M\to M\times V,
\qquad
s(q)=(q,\phi(q)),
\]

equivalently a map

\[
\phi:M\rightarrow V.
\]

GT, chapter 9.

A first-quantized wavefunction in a configuration-space representation has the form

\[
\psi:\mathbb R\times Q\to\mathbb C,
\]

subject to its state-space and evolution conditions.

PI, chapters 2–3.

**Verdict — AGREES IN A SPECIAL CASE.**

Take

\[
M=E\times K
\]

with a trivial value bundle and an everywhere-defined classical field, or take

\[
Q=\mathbb R^3\times K
\]

with an appropriate globally defined wavefunction.

These give the displayed map.

A general twisted field is a section of an associated bundle. A quantum field in relativistic quantum field theory has further operator structure.

The textbook does not identify this particular map, without a fixed value space or evolution law, as a complete physical wave.

**Kind.** Field definition and quantum-state representation.

---

## N16b — Passing between the quotient and invariant maps

**Textbook statement**

For a quotient projection \(p:Y\rightarrow Y/{\sim}\), maps out of the quotient correspond to maps constant on equivalence classes,

\[
\operatorname{Map}(Y/{\sim},V)
\cong
\{f:Y\rightarrow V:y\sim y'\Rightarrow f(y)=f(y')\}.
\]

Quotient-space universal property, from memory. GT, chapter 9 for bundle applications.

**Verdict — AGREES.**

Here

\[
\widetilde\Phi(X,g)=\Phi(X,\pi(g)).
\]

Conversely,

\[
\Phi(X,gH)=\widetilde\Phi(X,g)
\]

is independent of the representative exactly when

\[
\widetilde\Phi(X,gh)=\widetilde\Phi(X,g).
\]

The result holds for set maps. It has the corresponding continuous and smooth versions when the structures and regularity are supplied.

**Kind.** Derived mathematical equivalence.

---

## N16c — The angular label and nine representatives

**Textbook statement**

\[
U(1)\cong\mathbb R/(2\pi\mathbb Z),
\]

\[
e^{i\theta}=e^{i\theta'}
\iff
\theta-\theta'\in2\pi\mathbb Z.
\]

LG, chapter 2.

**Verdict — AGREES.**

For a label interpreted as an element of \(G\), the nine representatives are

\[
\left(
SA^a,\,
\zeta^{a+b}U,\,
e^{i(\theta+2\pi b/3)}
\right),
\qquad a,b\in\{0,1,2\}.
\]

The number is exactly nine after identifying angular representatives modulo \(2\pi\), as N16c explicitly does.

If one counts unreduced real numerical values of \(\theta\), each electric group element has infinitely many numerical representatives.

**Kind.** Definition of \(U(1)\) and derived quotient count.

---

## N17a — A character-twisted wave

**Textbook statement**

A section of an associated line bundle can be represented by an equivariant function,

\[
f(gh)=\rho(h)^{-1}f(g).
\]

GT, chapter 9. MC for character phases in quantum mechanics.

**Verdict — AGREES.**

The dictionary is

\[
\rho(h)=\chi(h)^{-1}.
\]

Then

\[
f(gh)=\chi(h)f(g).
\]

The trivial character gives ordinary invariant functions.

**Kind.** Definition of an associated bundle and its equivariant-function representation.

---

## N17b — The characters of \(H\)

**Textbook statement**

The character group of a direct product of finite abelian groups is the product of their character groups,

\[
\widehat{\mathbb Z_3\oplus\mathbb Z_3}
\cong
\mathbb Z_3\oplus\mathbb Z_3.
\]

Finite-group representation theory, from memory.

**Verdict — AGREES.**

The complete character family is

\[
\chi_{r,s}(h_1^ah_2^b)=\zeta^{ra+sb},
\]

\[
r,s\in\{0,1,2\}.
\]

There are exactly

\[
3\cdot3=9
\]

characters.

The possible ordered generator values are

\[
\begin{array}{ccc}
(1,1)&(1,\zeta)&(1,\zeta^2)\\
(\zeta,1)&(\zeta,\zeta)&(\zeta,\zeta^2)\\
(\zeta^2,1)&(\zeta^2,\zeta)&(\zeta^2,\zeta^2).
\end{array}
\]

The specified example has

\[
\chi(h_1)=\zeta^{-1}=\zeta^2,\qquad
\chi(h_2)=1,
\]

so it is exactly \(\chi_{2,0}\).

**Kind.** Derived character-group result.

---

## N17c — Invariance, twists and sizes

**Textbook statement**

For two distinct characters \(\chi\) and \(1\), the corresponding scalar equivariance spaces intersect in zero,

\[
\mathcal F_\chi\cap\mathcal F_1=\{0\}.
\]

For a unitary character,

\[
|f(gh)|=|f(g)|.
\]

Associated-bundle theory, GT, chapter 9.

**Verdict — AGREES IN A SPECIAL CASE.**

The exact case established by the displayed proof is a complex-valued scalar \(F\).

If it obeys both transformation equations,

\[
(\chi(h)-1)F(g)=0.
\]

Taking any \(h\) with \(\chi(h)\ne1\) gives

\[
F(g)=0
\]

for every \(g\).

For every twisted scalar,

\[
|F(gh)|^2
=\overline{\chi(h)}\chi(h)|F(g)|^2
=|F(g)|^2.
\]

The scalar norm therefore descends.

The final extension to a twisted one-form requires its tensor transformation law. In textbook notation the relevant equation is

\[
(R_h)^*\beta=\chi(h)\beta.
\]

A descending pointwise norm also requires a compatible metric, as available for the metrics in N13 and N15.

A nonzero twisted scalar is not an ordinary complex-valued function on the quotient. It is represented by a section of its associated line bundle over the quotient.

The unavailable external passages cannot be checked for their full field definitions.

**Kind.** Derived scalar equivariance result. The tensor extension uses an additional representation and metric structure.

---

## N17d — Selection of the wave type

**Textbook statement**

Textbook physics contains distinct constructions,

\[
\phi:M\to\mathbb R,
\]

\[
\phi:M\to\mathbb C,
\]

\[
\phi\in\Gamma(L),
\]

\[
\beta\in\Gamma(T^*M\otimes L).
\]

GT, chapters 5 and 9. QFT, chapters 2–3.

It gives no universal selection among those objects for this particular \(G/H\).

**Verdict — SILENT.**

The four possibilities differ mathematically. The available N items do not choose one as the physical wave.

**Kind.** Mathematical field definitions and theory-specific physical choices.

---

# 7. The four roles without separate coordinates

## N18a — Flavour, inertia and the two couplings

**Textbook statement**

In the Standard Model, flavour multiplets and mixing are described using representation and multiplicity spaces. For example,

\[
\begin{pmatrix}
d'\\s'\\b'
\end{pmatrix}
=
V_{\rm CKM}
\begin{pmatrix}
d\\s\\b
\end{pmatrix},
\qquad V_{\rm CKM}^\dagger V_{\rm CKM}=I_3.
\]

Mass and interaction strengths appear as parameters or derived quantities in the appropriate theory.

QFT, chapter 20. The precise CKM section is from memory.

**Verdict — SILENT.**

There is a textbook counterpart to describing flavour without adding spacetime coordinates.

There is no textbook statement selecting the particular sixteen arguments of N18a and assigning all four listed roles to that geometry.

The count still checks,

\[
4+3+8+1=16.
\]

**Kind.** Textbook representation construction and physical model specification.

---

## N18b — The three-dimensional invariant space

**Textbook statement**

For compact \(G\) and closed \(H\), the Peter–Weyl decomposition and Frobenius reciprocity give the multiplicity of an irreducible representation in functions on \(G/H\) through its \(H\)-fixed vectors,

\[
\operatorname{mult}_{L^2(G/H)}(V_\rho)
=\dim V_\rho^H,
\]

with the corresponding dual convention for matrix coefficients.

Folland, *A Course in Abstract Harmonic Analysis*, chapter 5, and the homogeneous-space representation theorem, from memory.

**Verdict — AGREES.**

### Independent calculation

The representation space has complex dimension

\[
\dim_{\mathbb C}V=2\cdot3=6.
\]

For the first generator,

\[
\begin{aligned}
\rho_n(h_1)
&=A\otimes\zeta I_3\\
&=\begin{pmatrix}
\zeta^2I_3&0\\
0&I_3
\end{pmatrix}.
\end{aligned}
\]

The first eigenvalue \(\zeta^2\) has multiplicity three, and the second eigenvalue \(1\) has multiplicity three.

For the second generator,

\[
\rho_n(h_2)=\zeta^{n+1}I_6.
\]

When

\[
n=3k+2,
\]

one has

\[
n+1=3(k+1),
\qquad
\zeta^{n+1}=1.
\]

Thus

\[
\boxed{
W=e_2\otimes\mathbb C^3,\qquad
\dim_{\mathbb C}W=3.
}
\]

The complete congruence calculation is

| \(n\bmod3\) | \(\rho_n(h_2)\) | \(\dim_{\mathbb C}V^H\) |
|---:|---|---:|
| 0 | \(\zeta I_6\) | 0 |
| 1 | \(\zeta^2 I_6\) | 0 |
| 2 | \(I_6\) | 3 |

An independent projector calculation gives

\[
P_H=\frac19\sum_{a,b=0}^{2}
\rho_n(h_1)^a\rho_n(h_2)^b.
\]

For \(n\equiv2\pmod3\),

\[
P_H=
\begin{pmatrix}
0_{3\times3}&0\\
0&I_3
\end{pmatrix},
\]

so

\[
\operatorname{tr}P_H=3.
\]

For the matrix coefficient,

\[
f_{w,v}(gh)
=w^\dagger\rho_n(h)^{-1}\rho_n(g^{-1})v
=(\rho_n(h)w)^\dagger\rho_n(g^{-1})v.
\]

If \(\rho_n(h)w\ne w\), choose

\[
v=\rho_n(h)w-w.
\]

Then

\[
f_{w,v}(h)-f_{w,v}(e)
=\|\rho_n(h)w-w\|^2>0.
\]

All these steps check exactly.

A three-dimensional multiplicity space follows directly from the chosen \(H\) and representation. The further physical identification of those multiplicities with the observed generations of flavour is not a textbook theorem.

The unavailable Article 4.1 cannot be checked beyond its reproduced equations.

**Kind.** Derived representation-theory result. The physical assignment of multiplicities is an additional model interpretation.

---

## N18c — Geometry of inertia and the two couplings

**Textbook statement.** Restricted NOT STATED ON FILE check.

**Verdict — SILENT.**

The entry is well formed.

No other numbered mathematical item supplies a geometric derivation of inertia, gravitational coupling or electric response.

N13 and N15 describe internal lengths and inner products. N18b describes representation multiplicity. Neither supplies the missing response equations.

The occurrence of

\[
m=E_{\rm rest}/C^2
\]

inside this entry does not constitute a derivation from the specified internal geometry.

The external searches cannot be independently checked.

**Kind.** Document completeness finding.

---

# 8. Compact internal geometry and circular paths

## N20 — The geometric definition of the internal point

**Textbook statement**

A fibre over an event is

\[
F_X=p^{-1}(X),
\]

and a field may be defined through sections or functions on such a bundle.

GT, chapter 9.

**Verdict — SILENT.**

The choice to identify physical internal properties with a point of this particular quotient and the dependence of the wave on that point has no complete textbook counterpart.

**Kind.** Bundle mathematics supplies definitions. The physical meaning of the fibre is model-specific.

---

## N21a — Compactness

**Textbook statement**

\[
M\text{ is compact}
\iff
\left[
M=\bigcup_{\alpha\in A}U_\alpha
\Rightarrow
M=\bigcup_{j=1}^nU_{\alpha_j}
\right]
\]

for every open cover.

GT, mathematical preliminaries, from memory.

**Verdict — AGREES.**

The definitions are identical.

**Kind.** Definition.

---

## N21b — Remaining at one event

**Textbook statement**

For a product projection

\[
p_E:E\times K\to E
\]

and a path \(\gamma\),

\[
p_E\circ\gamma=X_0
\]

implies

\[
p_E(\gamma(0))=p_E(\gamma(1))=X_0.
\]

Elementary product topology, from memory.

**Verdict — AGREES.**

Writing

\[
\gamma(t)=(X_0,\eta(t))
\]

gives the assertion immediately.

Compactness of \(K\) follows independently from N9g.

No condition that \(\eta(0)=\eta(1)\) is required for the event endpoints to agree.

**Kind.** Derived mathematical identity.

---

## N21c — Twelve periodic directions, nonperiodic directions and rank four

**Textbook statement**

For a one-parameter subgroup,

\[
\gamma_Y(t)=\exp(tY),
\]

periodicity with period \(T>0\) means

\[
\exp(TY)=e.
\]

On a homogeneous space the return condition is

\[
\exp(TY)\in H.
\]

The rank of \(SU(n)\) is \(n-1\). The rank of a direct product is the sum of the ranks.

LG, maximal-torus and rank results, from memory.

**Verdict — DISAGREES.**

The printed period calculations and the commuting-dimension calculation check exactly.

The literal formula in part (i), with the path convention of section 0, has a parameter-domain discrepancy.

### Part (i)

Section 0 defines a path on \([0,1]\). The printed expression is

\[
\gamma_k(t)=\pi(g\exp(tY_k)).
\]

It is closed on that interval precisely when

\[
\exp(Y_k)\in H.
\]

For instance, for the electric generator \(Y=i\),

\[
\gamma(0)=\pi(g),
\]

\[
\gamma(1)=\pi(g(I_2,I_3,e^i)).
\]

By the group table, the only element of \(H\) with identity spin and colour entries is \(e\). Since

\[
e^i\ne1,
\]

the two endpoints differ.

The same issue applies to the other eleven displayed unit generators.

The exact full periods computed in the document are nevertheless valid.

For the three Pauli generators and the first seven Gell-Mann generators,

\[
\operatorname{spec}(T)
\subseteq\{-1/2,0,1/2\}.
\]

Thus

\[
e^{4\pi iT}=I.
\]

There are exactly

\[
3+7=10
\]

such generators.

For the eighth colour generator,

\[
T_8'=\frac1{2\sqrt3}
\operatorname{diag}(1,1,-2),
\]

so

\[
e^{4\sqrt3\pi iT_8'}
=\operatorname{diag}(e^{2\pi i},e^{2\pi i},e^{-4\pi i})
=I_3.
\]

For the electric generator,

\[
e^{2\pi i}=1.
\]

The full-period calculation gives

| Directions | Number | Full period |
|---|---:|---|
| Spin | 3 | \(4\pi\) |
| Colour, generators 1–7 | 7 | \(4\pi\) |
| Colour, generator 8 | 1 | \(4\sqrt3\,\pi\) |
| Electric | 1 | \(2\pi\) |
| Total | 12 | — |

Because no nonidentity element of \(H\) occupies just one original factor, projection to \(K\) does not shorten these individual periods.

The textbook distinction is exact:

\[
\exp(T_kY_k)=e
\]

holds for the displayed \(T_k\), whereas

\[
\exp(Y_k)\notin H.
\]

Thus the existence of twelve independent periodic directions is established. The printed unit-interval paths themselves are not closed.

### Part (ii)

For the displayed irrational direction,

\[
Y=(0,i\operatorname{diag}(1,\sqrt2,-1-\sqrt2),0),
\]

the trace vanishes exactly. A return requires

\[
e^{it}=1,\qquad e^{i\sqrt2t}=1.
\]

Therefore

\[
t=2\pi k,\qquad \sqrt2t=2\pi m.
\]

For \(t\ne0\),

\[
\sqrt2=\frac mk,
\]

which is impossible in the integers.

Thus this one-parameter orbit never returns at nonzero parameter.

### Part (iii)

For commuting anti-Hermitian matrices, simultaneous unitary diagonalization gives the exact bound

\[
\dim A\leq(2-1)+(3-1)+1=4.
\]

The four displayed diagonal generators are independent and commute. The bound is attained.

**Kind.** Definitions of paths and periods, spectral calculation, simultaneous diagonalization and rank theorem.

**Deciding observation.** None known. The discrepancy is between the specified parameter interval and the period of the displayed exponential. It is settled by evaluation at the endpoints.

---

## N22 — Tori and nonabelian groups

**Textbook statement**

\[
T^n=U(1)^n
\]

is abelian,

\[
[\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k,
\]

\[
\pi_1(T^n)=\mathbb Z^n,
\]

\[
\pi_1(SU(n))=0,\qquad n\geq2.
\]

LG, chapters 2–3 and the simply-connectedness result cited in the document. AT, chapter 1.

**Verdict — AGREES.**

For each of \(\sigma_1,\sigma_2\),

\[
(i\sigma_j)^\dagger(i\sigma_j)=I_2,
\]

\[
\det(i\sigma_j)=i^2(-1)=1.
\]

Products give

\[
(i\sigma_1)(i\sigma_2)=-i\sigma_3,
\]

\[
(i\sigma_2)(i\sigma_1)=i\sigma_3.
\]

Since these differ, \(SU(2)\) is nonabelian. The block embedding into \(SU(3)\) preserves this difference and the determinant.

The first topological distinction is

\[
\dim T^2=2,\qquad\dim SU(2)=3.
\]

The second is

\[
\pi_1(T^8)=\mathbb Z^8,\qquad
\pi_1(SU(3))=\{0\}.
\]

Both exclude the stated homeomorphisms.

**Kind.** Derived Lie-group and topological results.

---

## N23a — The three tori

**Textbook statement**

For independent circle coordinates,

\[
T^{n_1}\times T^{n_2}\times T^{n_3}
\cong T^{n_1+n_2+n_3}.
\]

Lie-group product identity, from memory.

There is no corresponding textbook prescription selecting the particular three physical spaces as these three rides.

**Verdict — SILENT.**

The mathematical dimension checks exactly,

\[
T^1\times T^2\times T^8\cong T^{11},
\]

\[
1+2+8=11.
\]

The identification of those tori with the three intended physical roles has no textbook counterpart established by this item.

**Kind.** Mathematical definition and product identity.

---

## N23b — Independent loops and linked returns

**Textbook statement**

In a product \(M_1\times M_2\times M_3\), a loop in one factor embeds by holding the other factor coordinates fixed,

\[
\gamma(t)\mapsto(\gamma(t),q_2,q_3).
\]

For the fundamental groups,

\[
\pi_1(M_1\times M_2\times M_3)
\cong
\prod_{j=1}^3\pi_1(M_j).
\]

AT, chapter 1.

**Verdict — AGREES IN A SPECIAL CASE.**

Every nonconstant loop in one of the original tori embeds as a loop moving in that factor alone.

The restriction to nonconstant loops follows from the document's own meaning of movement. A constant loop moves in zero factors.

For the original cover \(G\rightarrow K\), the return calculation remains

\[
h\ne e\implies
|\operatorname{supp}(h)|\geq2.
\]

Both assertions compare the specified original factor coordinates.

The diffeomorphism in N9h means that the second property is not an obstruction to the existence of a different smooth product description.

**Kind.** Derived product-space result and derived endpoint classification.

---

# 9. Paths through the whole Geometry

## N24a — Unrestricted direction of coordinate time

**Textbook statement**

In nonrelativistic path-integral mechanics, the usual histories have the form

\[
\mathbf x:[t_i,t_f]\to\mathbb R^3.
\]

Time is the path parameter.

FP, §§2–4. PI, chapters 2–3.

In a relativistic worldline representation the variables instead include

\[
x^\mu(\lambda),\qquad \mu=0,1,2,3,
\]

where \(\lambda\) is an auxiliary parameter. Off-shell histories can include segments with

\[
\frac{dx^0}{d\lambda}<0.
\]

Feynman, *The Theory of Positrons* (1949), together with the relativistic proper-time path-integral construction, from memory.

**Verdict — AGREES IN A SPECIAL CASE.**

At the kinematic level of parameterized relativistic histories, coordinate time can be a component of the path rather than its parameter.

The exact common mathematical structure is a map

\[
\lambda\mapsto(t(\lambda),\mathbf x(\lambda)).
\]

The model additionally permits a simultaneous internal component

\[
\xi(\lambda)\in G/H.
\]

No textbook law selects the entire specified \(G/H\) as the physical configuration space of all such histories.

The document gives no measure, action, propagator, causality condition, antiparticle interpretation or criterion determining which histories contribute.

The comparison therefore concerns the permitted form of a path.

The missing topology of \(E\) also matters for the word continuous.

**Kind.** Textbook kinematic definition in a worldline formulation. Physical weighting comes from additional dynamical postulates.

---

## N24b — The product covering

**Textbook statement**

If

\[
p:Y\to Z
\]

is a covering, then

\[
\operatorname{id}_X\times p:X\times Y\to X\times Z
\]

is a covering in the product topology, with the same sheet count.

AT, §1.3 and the product-topology construction.

**Verdict — AGREES.**

For every evenly covered neighbourhood \(V\subset K\),

\[
\pi^{-1}(V)=\coprod_{j=1}^9U_j.
\]

Then

\[
(\operatorname{id}_E\times\pi)^{-1}(W\times V)
=
\coprod_{j=1}^{9}(W\times U_j).
\]

There are exactly nine sheets.

A path

\[
\gamma(t)=(\gamma_E(t),\gamma_K(t))
\]

has the lift

\[
\widetilde\gamma(t)
=(\gamma_E(t),\widetilde\gamma_K(t)).
\]

Its closure condition is exactly

\[
\gamma(0)=\gamma(1)
\iff
\begin{cases}
\gamma_E(0)=\gamma_E(1),\\
\gamma_K(0)=\gamma_K(1).
\end{cases}
\]

This theorem works for any topology chosen on \(E\) with the product construction. A particular physical topology is not selected by the theorem.

N11c and N11d determine the factors necessarily moved. Additional excursions in other factors remain possible.

**Kind.** Derived covering-space theorem.

---

## N24c — Pointer to the path contributions

**Textbook statement**

In ordinary quantum mechanics,

\[
K(q_f,t_f;q_i,t_i)
=
\langle q_f|
e^{-i\widehat H(t_f-t_i)/\hbar}
|q_i\rangle.
\]

A finite intermediate configuration set gives matrix multiplication,

\[
K^{(N)}(q_N,q_0)
=
\sum_{q_1,\ldots,q_{N-1}}
\prod_{j=0}^{N-1}
K_j(q_{j+1},q_j).
\]

FP, §§2–4. PI, chapters 2–3.

**Verdict — SILENT.**

N24c points to an unavailable file. It supplies no corresponding summand, product, transition amplitude or rule for taking a limit.

The textbook comparison cannot determine agreement or disagreement with that file.

**Kind.** The textbook propagator is derived from quantum evolution and insertion of complete sets of intermediate states.

---

## N24d — A finite sample and the step table

**Textbook statement.** Restricted NOT STATED ON FILE check.

**Verdict — SILENT.**

The entry is well formed.

No other N item supplies a collection

\[
K_{\rm grid}=\{\xi_1,\ldots,\xi_N\}\subset K
\]

together with a transition table

\[
T((X',\xi'),(X,\xi)).
\]

The nine group elements of \(H\) do not provide such a grid. They are nine representatives of one quotient point.

The unavailable premise-2 file and the unexamined article cannot be checked.

**Kind.** Document completeness finding.

---

# 10. Section 11 — Independent check of all eleven missing statements

These checks concern the content supplied here. They cannot establish the contents of external files.

| Entry | Finding |
|---|---|
| **11.1 — Topology, smooth structure and orientation of \(E\)** | Well formed. No other N item explicitly specifies these structures. N3b, N5b and the continuous-path definitions use some of them. |
| **11.2 — General metric and signature of \(E\)** | Well formed. The quoted restricted metric is present. No N item supplies a general spacetime metric. |
| **11.3 — Product as a premise of the Geometry** | The historical claim about the external sources cannot be verified. Within this document the product **is explicitly stated as a model premise** by N2b, N3a and N7. Thus this particular absence does not hold for the document itself. |
| **11.4 — Whether the internal metric is the same at every event** | Well formed. N7 fixes the internal set. None of N13 or N15 explicitly quantifies a physical metric field \(B_X\) over all events and states that \(B_X=B_{X'}\). |
| **11.5 — Metric relating the event and internal directions** | Well formed. The internal metric is present. No full metric on \(T_XE\oplus T_\xi K\) is specified. |
| **11.6 — Dimensions of separate spaces for the four remaining roles** | The historical search is unverifiable. N18a explicitly assigns no separate arguments to those roles. In the selected geometry the spaces have not been introduced, so an unspecified dimension and an absent space are distinct cases. |
| **11.7 — Closed path domains and wave returns** | The geometric factor classification is present in N11c–d. The physical choice of the domain on which the wave must close remains unspecified. N17d explicitly leaves the field choice unsettled. The external standing-wave file is unavailable. |
| **11.8 — Full metric on \(E\times K\)** | Well formed. No other N item defines a full sixteen-dimensional metric or excludes one. |
| **11.9 — Mathematical meaning of encoded** | The general term has no explicit mathematical definition in the included N items. N18b supplies one concrete representation-theory construction. |
| **11.10 — Geometry of inertia and the two couplings** | Confirmed within the supplied mathematics, as in N18c. |
| **11.11 — Finite internal sample and step table** | Confirmed within the supplied mathematics, as in N24d. |

### Independent check of the static signature mentioned in section 11.2

The mathematical expression supplied there is

\[
g=-C^2f^2\,dT^2+h.
\]

At a point, choose a spatial basis diagonalizing the positive-definite \(h\), with eigenvalues

\[
\lambda_1,\lambda_2,\lambda_3>0.
\]

The full matrix in that basis is

\[
\operatorname{diag}
(-C^2f^2,\lambda_1,\lambda_2,\lambda_3).
\]

For \(Cf\ne0\), the inertia is exactly

\[
(1\text{ negative},3\text{ positive}).
\]

Its determinant is

\[
-C^2f^2\lambda_1\lambda_2\lambda_3<0.
\]

At \(Cf=0\), the form is degenerate.

This calculation establishes the signature on the stated nondegenerate domain. It does not determine the general metric outside that domain.

---

# A. Mathematics with no counterpart in textbook physics

The following list distinguishes the particular physical constructions from the general mathematics that happens to be available for them.

## A1. The seven-space account

**N2a**

\[
K_Q+K_S+K_C+K_F+K_I+K_G+K_E
\]

with the stated physical assignment and specified weak meaning of \(+\).

There is no corresponding textbook decomposition known to me.

## A2. The specific physical internal point

**N2b, N3a, N7, N20**

\[
\xi\in
\frac{SU(2)_{\rm spin}\times SU(3)_{\rm colour}
\times U(1)_{\rm electric}}
{\langle h_1,h_2\rangle}
\]

as an internal point over every event.

General fibre bundles and homogeneous spaces are standard. This physical selection has no complete counterpart.

## A3. The exact identification joining spin, colour and electric charge

**Section 0, N9a**

\[
(S,U,u)\sim
(SA^a,\zeta^{a+b}U,\zeta^bu).
\]

The centre of colour and electric charge have related constructions in textbook particle physics. The additional specified spin-colour return is a distinct physical selection.

## A4. The designated physical interpretations of the twelve internal dimensions

**N3b, N5a–b, N18a**

\[
4+1+3+8=16
\]

with these particular physical roles and a twelve-dimensional internal argument of the wave.

The group-dimension arithmetic is standard. Its physical use here has no corresponding requirement in textbook physics.

## A5. The physical significance of the nine returns

**N9d–e, N11a–e**

The group

\[
H\cong\mathbb Z_3^2
\]

and the return classification

\[
2_{SC}+2_{CE}+2_{SE}+2_{SCE}=8
\]

follow mathematically from the selected generators.

No textbook physical law requires these eight linked returns or gives them the proposed roles.

## A6. A physical internal metric selected from the 56-parameter family

**N13a–b, N15a–d**

The family

\[
\mathbb R_{>0}\times\operatorname{Sym}_{10}^{+}(\mathbb R)
\]

is derived exactly from the selected isotropy action.

The textbook classification theorem does not prescribe this particular family as the physical internal geometry.

In particular it does not assign physical values to

\[
R_S,\qquad R_C,\qquad R_E.
\]

## A7. The particular mixed colour-electric metric

**N15b**

\[
M=\alpha I_{12}+YY^\mathsf T,
\qquad
Y=(0,D,m/2),
\]

with the specified physical colour-electric interpretation.

The rank-one identity and invariant-metric mathematics have textbook counterparts. The particular physical choice has none known to me.

## A8. The quoted joint spectral-fit exclusion

**N15c**

The reported conclusion concerns the inability of every invariant metric of this particular geometry to achieve a specified joint fit under a specified scalar operator.

No corresponding textbook statement is supplied or known to me. Its external proof is unavailable.

## A9. The two numerical radius predictions

**N15d**

The claims

\[
R_S\approx17.1\ \mu{\rm m},
\qquad
R_E\approx1.16\ {\rm pm}
\]

under the stated hypothetical calibration have no corresponding textbook predictions for these internal radii.

## A10. The physical identification of the wave with a function on the whole product

**N16a, N20**

\[
\Phi:E\times K\rightarrow V
\]

as the physical wave, with the chosen \(K\).

Field theory and configuration-space quantum mechanics have the broader map and section constructions. They do not select this particular domain as universal.

## A11. The particular character used for the physical wave

**N17a–d**

\[
\chi(h_1)=\zeta^{-1},
\qquad
\chi(h_2)=1.
\]

Unitary character twists are standard. This specific physical assignment on this specific \(H\) has no corresponding textbook selection.

## A12. Obtaining three flavour copies from this identification

**N18b**

The mathematical result

\[
\dim_{\mathbb C}(\mathbb C^2\otimes\mathbb C^3)^H=3
\]

for \(n\equiv2\pmod3\) is exact.

Textbook representation theory supplies the fixed-space method. Textbook particle physics does not derive the observed number of generations from these two generators.

## A13. The three designated tori

**N23a**

\[
T^1\times T^2\times T^8
\]

with the intended physical labels.

The product is standard mathematics. The particular physical assignment is absent from textbook physics.

## A14. Simultaneous unrestricted event and internal histories

**N24a–b**

\[
\gamma:[0,1]\to
\mathbb R^4\times
\frac{SU(2)_{\rm spin}\times SU(3)_{\rm colour}\times U(1)_{\rm electric}}H
\]

with no direction restriction on coordinate time.

A relativistic parameterized worldline has a textbook counterpart. There is no corresponding universal physical path prescription on the full specified sixteen-dimensional configuration space.

N24c and N24d do not supply enough mathematics to compare the actual sum.

---

# B. Textbook statements on these matters absent from the document

The following list covers the textbook mathematical structures and physical laws directly relevant to the subjects raised by the N items. Every physical law here is an **IMPORT for comparison**. None is inserted into a derivation of the document.

## B1. Spacetime structure and special relativity

### B1.1 The Minkowski metric

SR, §§2–3. GR, chapter 2.

With the time coordinate first and signature \((-+++)\),

\[
\eta_{\mu\nu}=\operatorname{diag}(-1,1,1,1),
\]

\[
d\ell^2=-c^2dt^2+dx^2+dy^2+dz^2.
\]

The supplied global event-set definition does not specify this metric.

### B1.2 Lorentz transformations

\[
\Lambda^\mathsf T\eta\Lambda=\eta.
\]

For motion along the \(x\)-axis,

\[
x'=\gamma(x-vt),
\]

\[
t'=\gamma\left(t-\frac{vx}{c^2}\right),
\]

\[
\gamma=\frac1{\sqrt{1-v^2/c^2}},
\qquad |v|<c.
\]

SR, §3.

### B1.3 Proper time

For a timelike worldline,

\[
d\tau^2
=dt^2-\frac{d\mathbf x^2}{c^2}.
\]

Equivalently,

\[
\frac{d\tau}{dt}
=\sqrt{1-\frac{v^2}{c^2}}.
\]

SR, from memory.

### B1.4 Causal classification

For a metric of signature \((-+++)\),

\[
g(v,v)<0\quad\text{timelike},
\]

\[
g(v,v)=0\quad\text{null},
\]

\[
g(v,v)>0\quad\text{spacelike}
\]

for nonzero \(v\).

GR, chapters 2 and 8.

The document has no corresponding classification of a general sixteen-dimensional path.

---

## B2. General relativity

### B2.1 General spacetime metric

GR, chapters 2–3.

\[
g=g_{\mu\nu}(X)\,dx^\mu dx^\nu,
\qquad
\operatorname{signature}(g)=(-+++).
\]

This is a general Lorentzian metric, which can contain

\[
g_{0i}\ne0
\]

and time-dependent coefficients.

The static expression in section 11 supplies a restricted case.

### B2.2 Connection and curvature

\[
\Gamma^\rho_{\mu\nu}
=\frac12g^{\rho\sigma}
\left(
\partial_\mu g_{\sigma\nu}
+\partial_\nu g_{\sigma\mu}
-\partial_\sigma g_{\mu\nu}
\right),
\]

\[
R^\rho{}_{\sigma\mu\nu}
=
\partial_\mu\Gamma^\rho_{\nu\sigma}
-\partial_\nu\Gamma^\rho_{\mu\sigma}
+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}
-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}.
\]

GR, chapter 3.

### B2.3 Metric field equations

\[
R_{\mu\nu}
-\frac12Rg_{\mu\nu}
+\Lambda g_{\mu\nu}
=\frac{8\pi G_{\rm N}}{c^4}T_{\mu\nu}.
\]

Einstein's general-relativistic field equation, with the cosmological term included. GR, chapter 4.

### B2.4 Free-fall equation

For a freely falling massive test particle,

\[
\frac{d^2x^\mu}{d\tau^2}
+\Gamma^\mu_{\alpha\beta}
\frac{dx^\alpha}{d\tau}
\frac{dx^\beta}{d\tau}=0.
\]

GR, chapter 3.

### B2.5 Event horizons and observer-dependent causal boundaries

For an asymptotically flat spacetime with the specified future null infinity,

\[
\mathcal B=M\setminus J^-(\mathscr I^+),
\]

\[
\mathcal H^+=\partial J^-(\mathscr I^+).
\]

GR, §12.1.

For an individual observer worldline \(\gamma\), there is also the observer-dependent causal boundary

\[
\partial J^-(\gamma).
\]

These definitions involve different target sets in the causal-past operation.

The supplied N items do not define \(J^-\), \(\mathscr I^+\), an observer worldline's limiting causal access, or a general causal metric. They establish no equation equating or separating these two boundaries.

The premise of GR relevant to this question is the selection of the causal target and the spacetime's causal structure. The present geometry document supplies no mathematical point at which that premise ceases to hold.

---

## B3. Textbook spin, colour and electric charge

### B3.1 Physical spin and spacetime symmetry

For massive particles in relativistic quantum theory the little group of a rest momentum is

\[
SO(3),
\]

with double cover

\[
SU(2)\to SO(3),
\qquad
\ker=\{I_2,-I_2\}.
\]

A spin-\(j\) irreducible representation has dimension

\[
2j+1,
\]

and the central element acts as

\[
D^{(j)}(-I_2)=(-1)^{2j}I_{2j+1}.
\]

REP, §2.5.

The document's independent spin factor does not establish how its left action relates to the physical Lorentz or Poincaré action.

### B3.2 Lorentz spinors

The proper orthochronous Lorentz group has double cover

\[
SL(2,\mathbb C)\longrightarrow SO^+(1,3).
\]

The spinor transformation generators satisfy the Lorentz algebra.

QFT, chapter 3. REP, §2.5.

### B3.3 The Standard Model gauge algebra

QFT, chapters 15 and 20.

\[
\mathfrak g_{\rm SM}
=
\mathfrak{su}(3)_C
\oplus
\mathfrak{su}(2)_L
\oplus
\mathfrak u(1)_Y.
\]

The physical electric generator, in one conventional hypercharge normalization, is

\[
Q=T_3+\frac Y2.
\]

The spin group and the weak-isospin group are distinct in this construction.

### B3.4 Global gauge-group identifications

With conventional Standard Model matter representations, possible global forms involve a central subgroup,

\[
G_{\rm SM}
=
\frac{SU(3)\times SU(2)\times U(1)}{\Gamma},
\qquad
\Gamma\leq\mathbb Z_6.
\]

Tong, *Line Operators in the Standard Model* (2017).

An ordinary gauge-group quotient requires

\[
\Gamma\trianglelefteq G.
\]

The document's \(H\) is nonnormal, and its \(G/H\) is used as a homogeneous space.

The two constructions therefore have different mathematical purposes. There is no contradiction merely from the difference of global form.

### B3.5 Gauge connection and curvature

For a representation with Hermitian generators,

\[
D_\mu=\partial_\mu-igA_\mu^aT_a,
\]

\[
[D_\mu,D_\nu]=-igF_{\mu\nu},
\]

\[
F_{\mu\nu}
=\partial_\mu A_\nu-\partial_\nu A_\mu
-ig[A_\mu,A_\nu].
\]

QFT, chapter 15.

The specification of \(G/H\) alone gives none of these connection fields or their equations.

---

## B4. Textbook mathematics of the internal manifold

### B4.1 Fundamental group and universal cover

The Lie groups satisfy

\[
\pi_1(SU(2))=\pi_1(SU(3))=0,
\]

\[
\pi_1(U(1))=\mathbb Z.
\]

The universal cover of \(G\) is

\[
\widetilde G=SU(2)\times SU(3)\times\mathbb R.
\]

The composite universal covering of \(K\) has discrete fibre

\[
\widetilde H
=
\left\{
\left(
A^a,\zeta^{a+k}I_3,\frac{2\pi k}{3}
\right)
:
a\in\mathbb Z_3,\ k\in\mathbb Z
\right\}.
\]

Consequently

\[
\boxed{\pi_1(K)\cong\mathbb Z_3\oplus\mathbb Z.}
\]

This also follows independently from N9h's explicit diffeomorphism.

AT, §1.3, supplies the covering theorem. The displayed group is its exact application to the document's \(H\).

### B4.2 All flat unitary scalar holonomies

For the full fundamental group,

\[
\operatorname{Hom}(\pi_1(K),U(1))
\cong\mathbb Z_3\times U(1).
\]

Explicitly,

\[
\chi_{r,\theta}(a,k)
=\zeta^{ra}e^{ik\theta},
\]

\[
r\in\mathbb Z_3,\qquad
\theta\in\mathbb R/(2\pi\mathbb Z).
\]

The nine characters in N17b are exactly the subset that factors through the finite return group,

\[
e^{3i\theta}=1.
\]

Thus

\[
\theta\in
\left\{0,\frac{2\pi}{3},\frac{4\pi}{3}\right\}
\pmod{2\pi}.
\]

MC and associated-bundle theory give the general construction.

N17b correctly classifies characters of \(H\). It does not classify every flat line bundle allowed by the full fundamental group of \(K\).

### B4.3 Integration measure

A compact group has normalized Haar measure

\[
\int_Gdg=1.
\]

The pushforward to the quotient is

\[
\int_Kf(\xi)\,d\mu(\xi)
=
\int_Gf(\pi(g))\,dg.
\]

For the Riemannian volume of a nine-sheeted local isometry,

\[
\operatorname{Vol}(G)
=9\operatorname{Vol}(K).
\]

Haar measure and quotient integration, Folland, from memory.

A normalization of the measure on the physical wave domain is absent.

### B4.4 Laplace–Beltrami operator

For a Riemannian metric \(B_{ab}\),

\[
\Delta_B f
=
\frac1{\sqrt{\det B}}
\partial_a
\left(
\sqrt{\det B}\,B^{ab}\partial_bf
\right).
\]

GT, chapter 6.

The N items define classes of metrics. They do not select the physical differential operator.

### B4.5 Casimir eigenvalues for the product metric

For the conventional generator normalization,

\[
C_2^{SU(2)}(j)=j(j+1),
\]

\[
C_2^{SU(3)}(a,b)
=
\frac{a^2+b^2+ab+3a+3b}{3}.
\]

Lie-group representation theory, from memory.

For the mathematical scalar Laplacian of the product metric in N13, a surviving product harmonic has eigenvalue of \(-\Delta_B\)

\[
\lambda
=
\frac{j(j+1)}{R_S^2}
+
\frac{a^2+b^2+ab+3a+3b}{3R_C^2}
+
\frac{n^2}{R_E^2}.
\]

This follows from the specified product metric and the standard Casimir construction.

Identification of this eigenvalue with a physical energy or frequency requires a wave law. The supplied N items do not make that identification.

---

## B5. Textbook quantum states and waves

### B5.1 Hilbert space and normalization

For ordinary position-space quantum mechanics,

\[
\mathcal H=L^2(Q,d\mu),
\]

\[
\langle\psi,\phi\rangle
=\int_Q\overline{\psi(q)}\phi(q)\,d\mu(q).
\]

A normalized pure state satisfies

\[
\|\psi\|^2=1.
\]

Quantum-mechanics postulates, from memory.

### B5.2 Probability

For a position region \(A\subseteq Q\),

\[
P(A,t)=\int_A|\psi(q,t)|^2\,d\mu(q).
\]

More generally,

\[
P(a)=\langle\psi,\Pi_a\psi\rangle.
\]

Born probability postulate, from memory.

N17c proves invariance of the scalar magnitude. That invariance alone supplies no probability law.

### B5.3 Time evolution

For a time-independent self-adjoint Hamiltonian,

\[
i\hbar\frac{\partial\psi}{\partial t}
=\widehat H\psi,
\]

\[
U(t_f,t_i)
=e^{-i\widehat H(t_f-t_i)/\hbar},
\]

\[
U^\dagger U=I.
\]

PI, chapters 2–3.

### B5.4 Field sections

A field with a nontrivial transformation law belongs to a section space,

\[
\psi\in\Gamma(P\times_\rho V).
\]

For a one-form with a line-bundle twist,

\[
\beta\in\Gamma(T^*K\otimes L_\chi).
\]

GT, chapter 9.

### B5.5 Relativistic quantum fields

A quantum field is represented mathematically through operator-valued distributions. The smeared field is

\[
\widehat\phi(f)=
\int d^4x\,f(x)\widehat\phi(x).
\]

QFT, chapters 2–3, with the distributional formulation from memory.

For a scalar field, microcausality requires

\[
[\widehat\phi(x),\widehat\phi(y)]=0
\]

at spacelike separation.

Neither the operator character nor this causal condition appears in N16–N17.

---

## B6. What fixes a textbook step table

### B6.1 Hamiltonian evolution

For a discrete configuration basis \(\{|a\rangle\}\),

\[
T_{ba}(\epsilon)
=
\langle b|
e^{-i\epsilon\widehat H/\hbar}
|a\rangle.
\]

This is the exact time-independent quantum step table.

The Hamiltonian, time interval and basis determine its entries.

The resulting composition is

\[
(T^N)_{ba}
=
\sum_{a_1,\ldots,a_{N-1}}
T_{ba_{N-1}}\cdots T_{a_1a}.
\]

PI, chapters 2–3.

### B6.2 The free nonrelativistic kernel

For

\[
\widehat H=\frac{\widehat{\mathbf p}^2}{2m}
\]

in \(d\) Euclidean spatial dimensions,

\[
K_0(\mathbf x',t+\epsilon;\mathbf x,t)
=
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{d/2}
\exp\left[
\frac{im|\mathbf x'-\mathbf x|^2}
{2\hbar\epsilon}
\right],
\qquad \epsilon>0.
\]

This expression is exact for the free nonrelativistic Hamiltonian.

FP, §§2–4. PI, chapters 2–3.

### B6.3 A potential term

For

\[
\widehat H=\widehat T+\widehat V,
\]

the exact evolution operator is

\[
e^{-i\epsilon(\widehat T+\widehat V)/\hbar}.
\]

The separate product

\[
e^{-i\epsilon\widehat T/\hbar}
e^{-i\epsilon\widehat V/\hbar}
\]

equals it for all \(\epsilon\) when the operators strongly commute.

For general noncommuting finite matrices, the leading difference is

\[
e^{-i\epsilon \widehat T/\hbar}
e^{-i\epsilon \widehat V/\hbar}
-
e^{-i\epsilon(\widehat T+\widehat V)/\hbar}
=
-\frac{\epsilon^2}{2\hbar^2}
[\widehat T,\widehat V]
+O(\epsilon^3).
\]

The exact product-limit statement, under the appropriate self-adjointness hypotheses, is

\[
e^{-iT(\widehat T+\widehat V)/\hbar}
=
\operatorname*{s-lim}_{N\to\infty}
\left(
e^{-iT\widehat T/(N\hbar)}
e^{-iT\widehat V/(N\hbar)}
\right)^N.
\]

Trotter, *On the Product of Semi-Groups of Operators* (1959), and the unitary product formula, from memory.

A metric or adjacency relation alone does not determine such a table in textbook quantum mechanics.

---

## B7. How a continuum sum over paths is given a meaning

### B7.1 Finite time slicing

Let \(T=t_f-t_i\), \(\epsilon=T/N\) and \(q_0=q_i,\ q_N=q_f\).

For prescribed kernels the finite expression is

\[
K_N
=
\int_{Q^{N-1}}
\prod_{j=1}^{N-1}d\mu(q_j)
\prod_{j=0}^{N-1}
K_\epsilon(q_{j+1},q_j).
\]

The integration measure and intermediate kernels are part of the definition.

### B7.2 Real-time limit

The familiar expression

\[
K(q_f,t_f;q_i,t_i)
=
\int\mathcal Dq\,
e^{iS[q]/\hbar}
\]

is implemented through an appropriate limiting prescription, operator definition or oscillatory integral.

In general there is no ordinary finite translation-invariant measure on an infinite-dimensional linear path space furnishing this expression as an ordinary probability integral.

The propagator operator supplies an exact definition when the Hamiltonian and its domain are fixed.

### B7.3 Imaginary time

For a nonrelativistic Hamiltonian

\[
H=-\frac{\hbar^2}{2m}\Delta+V,
\]

with a suitable potential, for example bounded continuous real \(V\), the Feynman–Kac formula gives

\[
(e^{-\tau H/\hbar}f)(x)
=
\mathbb E_x
\left[
\exp\left(
-\frac1\hbar\int_0^\tau V(B_s)\,ds
\right)f(B_\tau)
\right],
\]

where the Brownian motion has generator

\[
\frac{\hbar}{2m}\Delta.
\]

Kac, *On Distributions of Certain Wiener Functionals* (1949), with the displayed normalization from memory.

This is an exact probabilistic construction on its stated domain.

### B7.4 Multiply connected configuration spaces

The scalar homotopy-sector construction has the form

\[
K(q_f,q_i)
=
\sum_{[\gamma]\in\pi_1(Q)}
\chi([\gamma])K_{[\gamma]}(q_f,q_i),
\]

with the usual choice of reference paths for unequal endpoints and

\[
\chi:\pi_1(Q)\to U(1)
\]

a unitary character.

MC.

The finite return group \(H\) classifies only part of the homotopy information of the document's \(K\).

---

## B8. Textbook expressions when speeds are not small compared with \(c\)

### B8.1 Exact relativistic energy and momentum

For a massive free particle,

\[
E=\gamma mc^2,
\]

\[
\mathbf p=\gamma m\mathbf v,
\]

\[
E^2=\mathbf p^2c^2+m^2c^4.
\]

SR, §10 and relativistic mechanics, from memory.

The exact kinetic energy is

\[
K=mc^2
\left(
\frac1{\sqrt{1-v^2/c^2}}-1
\right).
\]

The nonrelativistic expression is the leading term of the expansion

\[
K=
\frac12mv^2
+\frac38m\frac{v^4}{c^2}
+\frac5{16}m\frac{v^6}{c^4}
+\cdots,
\qquad |v|<c.
\]

The exact limit is

\[
\lim_{v/c\to0}\frac{K}{mv^2/2}=1.
\]

### B8.2 Relativistic free-particle action

For a timelike path,

\[
S=-mc^2\int d\tau
=-mc^2\int dt\sqrt{1-\frac{v^2}{c^2}}.
\]

The low-speed Lagrangian expansion is

\[
L=-mc^2+\frac12mv^2
+\frac18m\frac{v^4}{c^2}
+\frac1{16}m\frac{v^6}{c^4}
+\cdots,
\qquad |v|<c.
\]

The kinetic expansion and Lagrangian expansion have different higher-order coefficients.

### B8.3 Klein–Gordon equation

For a free scalar field in flat spacetime,

\[
\left(
\frac1{c^2}\partial_t^2
-\nabla^2
+\frac{m^2c^2}{\hbar^2}
\right)\phi=0.
\]

QFT, chapter 2.

### B8.4 Dirac equation

Using the \(+---\) gamma-matrix convention,

\[
(i\hbar c\gamma^\mu\partial_\mu-mc^2)\psi=0,
\]

\[
\{\gamma^\mu,\gamma^\nu\}
=2\eta^{\mu\nu}I.
\]

QFT, chapter 3.

The document's N items contain none of these dynamical equations. They therefore give no speed-dependent prediction against which to compare them.

---

## B9. What a step backwards in \(t\) means in textbook theories

There are several mathematically distinct textbook constructions.

### B9.1 Ordinary backward unitary evolution

For a time-independent self-adjoint Hamiltonian,

\[
U(-\Delta t)
=
e^{+iH\Delta t/\hbar}
=
U(\Delta t)^\dagger.
\]

This is the inverse evolution operator.

### B9.2 Time reversal

For a time-reversal-invariant system, the time-reversal operator is antiunitary,

\[
\Theta i\Theta^{-1}=-i,
\]

\[
\Theta H\Theta^{-1}=H,
\]

\[
\Theta U(t)\Theta^{-1}=U(-t).
\]

Quantum-mechanics symmetry theory, from memory.

### B9.3 Relativistic parameterized histories

A parameterized spacetime path can contain

\[
\dot x^0(\lambda)<0.
\]

No such component exists in the ordinary nonrelativistic construction

\[
\gamma(t)=(t,\mathbf x(t)),
\]

since

\[
\frac{dt}{dt}=1.
\]

### B9.4 The Feynman propagator and antiparticles

For this subsection use \(c=\hbar=1\) as an exact unit convention and signature \(+---\).

The scalar Feynman propagator in momentum space is

\[
\widetilde D_F(p)
=
\frac{i}{p^2-m^2+i0}.
\]

Its time decomposition is

\[
D_F(x-y)
=
\theta(x^0-y^0)D^+(x-y)
+
\theta(y^0-x^0)D^+(y-x),
\]

where

\[
D^+(x)
=
\int\frac{d^3p}{(2\pi)^3\,2E_{\mathbf p}}
e^{-ip\cdot x},
\]

\[
E_{\mathbf p}=\sqrt{\mathbf p^2+m^2}.
\]

For charged fields, the reversed time ordering has the antiparticle interpretation through the appropriate field operators.

Feynman, *The Theory of Positrons* (1949). QFT, chapters 2–3.

### B9.5 Proper-time representation

With the same unit convention,

\[
\frac{i}{p^2-m^2+i0}
=
\lim_{\epsilon\downarrow0}
\int_0^\infty d\sigma\,
e^{i\sigma(p^2-m^2)-\epsilon\sigma}
\]

in the distributional sense.

The parameter \(\sigma\) is distinct from the coordinate \(x^0\).

Schwinger, *On Gauge Invariance and Vacuum Polarization* (1951), proper-time method.

N24a defines an unrestricted coordinate path. It selects none of the preceding interpretations as its physical meaning.

---

# C. Textbook statements contradicted by the document's mathematics

There are three literal mathematical discrepancies. The first concerns an important distinction in the structure of the quotient. The other two concern exact formulas inside otherwise successful calculations.

## C1. N9h — Product structure of the quotient

The document's concluding claim, read as an exclusion of any smooth product of the indicated type, is

\[
G/H\not\cong
(SU(2)/H_S)\times
(SU(3)/H_C)\times
(U(1)/H_U)
\]

for all choices of subgroups.

The explicit calculation gives

\[
\boxed{
G/H\cong_{\rm diff}
(SU(2)/\langle A\rangle)
\times SU(3)\times U(1).
}
\]

At the same time,

\[
\boxed{
H\ne H_S\times H_C\times H_U.
}
\]

Both boxed equations hold.

The directly linked identification, endpoint table and minimum-factor movement results survive the diffeomorphism calculation.

**Observation.** None known. The distinction is mathematical.

## C2. N11c — Determinant of the electric factor

The statement under check is

\[
\det u(t)=1.
\]

The exact calculation gives

\[
\boxed{
\det u(t)=e^{2\pi ir_Ut/3}.
}
\]

At \(r_U=1,\ t=1\),

\[
\det u(1)=\zeta\ne1.
\]

The group membership condition

\[
|u(t)|=1
\]

holds throughout.

**Observation.** None known. The distinction is mathematical.

## C3. N21c — Unit-interval closure

Section 0 and the displayed formula together give the condition

\[
\pi(g\exp(Y_k))=\pi(g)
\]

for each of the twelve paths on \([0,1]\).

The exact condition is

\[
\exp(Y_k)\in H.
\]

For the stated generators,

\[
\boxed{\exp(Y_k)\notin H.}
\]

For their printed full periods,

\[
\boxed{\exp(T_kY_k)=e}
\]

with

\[
T_k\in\{4\pi,4\sqrt3\pi,2\pi\}.
\]

The existence of twelve independent periodic directions is established by these full periods.

**Observation.** None known. The distinction is mathematical.

## C4. Physical contradictions

No pair of mutually exclusive quantitative physical predictions can be extracted from the supplied N items and the textbook laws.

In particular, none of the following differences by itself supplies such a contradiction:

- Using a different physical internal space.
- Introducing sixteen arguments.
- Using a nonnormal identification subgroup in a homogeneous space.
- Giving spin, colour and electric charge a joint geometric representation.
- Allowing paths whose time coordinate is nonmonotonic.
- Obtaining three invariant copies from the selected \(H\).
- Leaving the internal metric and the wave type unsettled.

An empirical disagreement would require both sides to give definite values or exclusive outcomes for the same identified observation.

---

# D. Textbook statements used without being identified as textbook statements

This list distinguishes shared mathematical content from actual historical borrowing. With the unavailable source documents, the latter cannot be established.

## D1. Physical definitions and conventions

| Item | Shared textbook statement |
|---|---|
| N1a | A spacetime event can be represented by \(x^\mu\in\mathbb R^4\) in the special-relativistic setting |
| N1b, N4a | \(x^0=ct\) is a length-valued time coordinate |
| N4c | The conventional use of \(c\) for a speed with dimensions \(LT^{-1}\), subject to the unavailable A6 identification |
| Section 0, N6a | \(SU(2)\) is used for spin representations and \(SU(3)\) for colour representations |
| Section 0, N16c | \(U(1)\cong\mathbb R/(2\pi\mathbb Z)\) supplies a periodic phase |
| N13a | \(T_j=\sigma_j/2,\ T'_a=\lambda_a/2\) |
| N13a | \(\operatorname{tr}(T_aT_b)=\delta_{ab}/2\) |
| N16a | A field can be represented by a map assigning values at its arguments |
| N17a | A unitary character can describe a phase change under an identification |
| N18b | The charge normalization \(n=3Q/e\) uses a charge unit \(e/3\) |
| N18b | The tensor-product representation \(S\otimes U\) represents separate group actions on a common state space |

The mathematical assignment \(n=3Q/e\) produces the familiar normalized values

\[
Q=\frac{2e}{3}\implies n=2,
\]

\[
Q=-\frac e3\implies n=-1.
\]

Both satisfy

\[
n\equiv2\pmod3.
\]

The N18b invariant-space calculation is consequently applicable to both charge values under this convention.

## D2. Mathematical definitions and theorems

| Items | Shared mathematics |
|---|---|
| N3b, N5b | \(\dim(M\times N)=\dim M+\dim N\) |
| N4b | Inversion of a nonsingular linear coordinate transformation |
| N5c | A continuous image of a compact space is compact |
| N5c | A compact subset of Euclidean space is closed |
| N5c | Connectedness excludes nonempty proper subsets that are both open and closed |
| N6a | \(\det(e^X)=e^{\operatorname{tr}X}\) |
| N6a | Differentiation of a one-parameter matrix subgroup at the identity |
| N6a | The anti-Hermitian, traceless description of \(\mathfrak{su}(n)\) |
| N9b–d | Direct-product group operations and cyclic-group arithmetic |
| N9e | Freeness of translation actions and orbit size |
| N9g | Spectral theorem for unitary matrices |
| N9g | Closed and bounded subsets of finite-dimensional Euclidean space are compact |
| N9i | The canonical left action on a homogeneous space |
| N11b | Change of lift by a covering transformation |
| N11c–e | Endpoint conditions, concatenation and inversion of paths |
| N12 | Ordered group-valued displacements |
| N13a–b | Left translation of an inner product to a Lie-group metric |
| N13b | Cyclic invariance of the matrix trace |
| N13b | A bi-invariant metric descends through an isometric discrete action |
| N15a | Classification of homogeneous metrics by isotropy-invariant inner products |
| N15a | The dimension \(n(n+1)/2\) of real symmetric matrices |
| N15b | Rank-one matrix inversion |
| N16b | The universal property of a quotient |
| N17a–b | Characters and equivariant functions |
| N17c | Unitary transformations preserve magnitude |
| N18b | Tensor-product representations and invariant multiplicity spaces |
| N18b | Unitary adjoint relation \(\rho(h)^{-1}=\rho(h)^\dagger\) |
| N21a | Open-cover definition of compactness |
| N21c | Matrix exponentiation and spectral periodicity |
| N21c | Simultaneous diagonalization of commuting normal matrices |
| N22 | Pauli-matrix multiplication identities |
| N22 | Invariance of manifold dimension and fundamental group under homeomorphism |
| N23a–b | Torus products and embedded factor loops |
| N24b | Product coverings and componentwise closure |

N6a, N9f, N11b and N22 already identify some of their mathematical references explicitly. Those citations are evidence of mathematical provenance for the cited steps. They do not establish the physical origin of the selected Geometry.

## D3. The mass-energy identity mentioned in N18c

The textbook equation is

\[
E_{\rm rest}=mc^2.
\]

Einstein, *Does the Inertia of a Body Depend Upon Its Energy Content?* (1905), with the exact modern rest-energy formulation in relativistic mechanics.

N18c explicitly records the equation as a law outside the geometry calculation. No mathematical conclusion in this document depends on it.

## D4. Textbook laws that are not used in these N items

I find no load-bearing use in the supplied numbered mathematics of

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{8\pi G_{\rm N}}{c^4}T_{\mu\nu},
\]

\[
\nabla_\mu T^{\mu\nu}=0,
\]

\[
i\hbar\partial_t\psi=\widehat H\psi,
\]

\[
P=|\psi|^2
\]

as a probability law,

\[
S=\int L\,dt,
\]

\[
K=\int\mathcal Dq\,e^{iS[q]/\hbar},
\]

or a prescribed physical transition matrix.

The absence of these equations is important when assessing what this particular document establishes by Geometry alone.

---

# Appendix D. Open Gaps and What Is Required to Close Each

The table records the exact mathematical dependencies of the findings. It does not select additional physical laws.

| Exact gap | Why it matters | Current status | What would establish the missing result |
|---|---|---|---|
| N1c, N3b, N5b — Structure of \(E\) | Manifold dimension and continuous paths | The set and its coordinates are specified | Identification of the topology and smooth structure used by the physical event set |
| Section 11.2 — General event metric | Causality, clock comparisons and the domain of time reversal | A restricted static form is supplied | A derivation of the event metric in the model's variables over the intended domain |
| N4c — Meaning of \(C_{\rm A6}\) | Physical interpretation of the coordinate conversion | Only the identification \(c=C\) is reproduced | The missing definition and its mathematical or observational provenance |
| N15b — External rank-one metric data | Whether the external example is positive definite and has its claimed coefficients | Exact conditional matrix calculation completed | The source values and coefficient convention, including the sign of \(\alpha\) |
| N15c — Physical metric | Lengths, spectra and internal differential operators | The complete 56-parameter invariant family is established | Derivation or independent observations determining the physical member of the family |
| N15c — Reported two-spectrum exclusion | Its scope depends on the operator, eigenvectors and fit conditions | Only the reported conclusion is supplied | The missing spectral equations, targets and proof |
| N15d — Numerical radii | Physical scale of the internal geometry | Two rounded outputs and a hypothetical energy | The source equations, full numerical inputs, uncertainties and physical identification of the anchors |
| Section 11.4 — Variation over events | Whether internal spectra or lengths vary over spacetime | The same internal set is specified everywhere | Mathematical determination of \(X\mapsto B_X\) or its constancy |
| Section 11.5 and 11.8 — Full metric | Relative lengths and mixed directions in the sixteen-dimensional space | Internal metrics only | Derivation of the full bilinear form on \(T_XE\oplus T_\xi K\), insofar as the Geometry determines one |
| N16–N17 — Wave type | Determines what a wave value is and how returns act | Multiple mathematical possibilities are recorded | Derivation of the value bundle and its return representation |
| N17c — One-form norm | Scalar equivariance alone does not establish the tensor result | Scalar modulus calculation completed | The tensor transformation law and the associated invariant norm |
| N18b — Physical flavour | Connects the exact multiplicity three to measured flavour states | The three-dimensional fixed space is established | Identification of the physical states, their distinguishing observables and the relevant operators on \(W\) |
| N18c — Inertia and coupling | Their physical response cannot be calculated from the displayed geometry alone | No response mathematics is supplied | Derivation of the corresponding response quantities from the model's objects |
| Section 11.7 — Physical return domain | Determines which loops and phases enter the wave | The finite return group and its characters are known | Identification of the physical domain and transformation character, including the treatment of the infinite winding sector |
| N24a — Physical meaning of backward coordinate time | Distinguishes allowed mathematical curves from contributing physical histories | No direction restriction is imposed | The relation between path parameter, coordinate time and the model's contribution to observable amplitudes |
| N24c — Path contribution and continuum sum | Required for a numerical propagation prediction | Pointer to an unavailable file | The actual amplitude expression and the mathematical meaning of its sum |
| N24d — Finite internal sample and step table | Required for the referenced discrete calculation | No grid or transition matrix is specified | The finite configuration set and the transition amplitudes derived or defined in the missing calculation |

## Final assessment of the comparison

The principal exact results obtained from the supplied internal geometry are

\[
\boxed{
\begin{gathered}
H\cong\mathbb Z_3\oplus\mathbb Z_3,\\
|H|=9,\\
\dim G/H=12,\\
\dim\mathcal M_G(G/H)=56,\\
\dim_{\mathbb C}V^H=3
\quad(n\equiv2\pmod3),\\
\operatorname{rank}G=4,\\
\pi_1(G/H)\cong\mathbb Z_3\oplus\mathbb Z,\\
G/H\cong_{\rm diff}
(SU(2)/\mathbb Z_3)\times SU(3)\times U(1).
\end{gathered}
}
\]

These are deductions from the specified mathematical objects. They require no Einstein field equations, quantum evolution equation, collapse law, probability law or observationally fitted physical constant.

The physical selection of the objects remains the model premise. The choice of metric, the wave's physical type, the response quantities and the path contributions remain separate matters.

**57 items — AGREES 31 · AGREES IN A SPECIAL CASE 7 · DISAGREES 3 · SILENT 16**