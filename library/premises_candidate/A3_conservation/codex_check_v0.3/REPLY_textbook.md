# Conservation v0.3 — comparison with textbook physics

**Scope.** There are 116 numbered items in scope. Section 0 supplies their mathematical setting. I have excluded the prose sentences, the difference notes, the two illustrative calculations identified for exclusion, and the excluded comparison item.

I have used only the supplied mathematics and existing knowledge. References have not been checked against external copies.

## 1. Basis of the comparison

An agreement in algebra and an agreement in physical content are distinguished throughout.

For example, the identity
\[
\sum_i a_ix_i=\sum_i x_ia_i
\]
has a textbook mathematical counterpart for arbitrary real numbers. Whether the \(a_i\) and \(x_i\) represent particular physical quantities is a separate question.

The following conventions apply to the verdicts.

- **AGREES** includes exact mathematical identities, with the indicated dictionary.
- **AGREES IN A SPECIAL CASE** identifies the additional restrictions under which the statements coincide.
- **DISAGREES** identifies incompatible mathematical requirements on a common physical setting.
- **SILENT** means that there is no corresponding textbook statement about the particular object or construction. Familiar mathematical ingredients can still occur in it.
- **THE DOCUMENT STATES NOTHING** applies to the three categories of expressly missing mathematics identified in the instructions.
- **NOT COMPARED IN THIS RUN** observes the specified exclusion.

A reference to textbook mathematics establishes the mathematical counterpart. It does not attribute the document's particular construction or discovery to the textbook.

### 1.1 Reference key

The following references supply the locations used in the individual blocks.

| Key | Reference and location |
|---|---|
| **M1** | Goldstein, Poole and Safko, *Classical Mechanics*, 3rd ed., chapter 1, §§1.1–1.3, mechanics of particles and systems of particles |
| **M2** | Goldstein, Poole and Safko, chapter 2, variational principles and the Lagrange equations |
| **M3** | Goldstein, Poole and Safko, chapter 7, special relativity in classical mechanics |
| **M4** | Taylor, *Classical Mechanics*, chapters 3–4, momentum, angular momentum and energy |
| **M5** | Noether, *Invariante Variationsprobleme* (1918), first theorem |
| **E1** | Griffiths, *Introduction to Electrodynamics*, 4th ed., chapter 2, particularly §2.4, electrostatic energy and work |
| **E2** | Griffiths, chapter 5, magnetostatics and magnetic forces |
| **E3** | Griffiths, chapter 7, electrodynamics and the continuity equation |
| **E4** | Griffiths, chapter 8, §§8.1–8.2, energy and momentum |
| **E5** | Griffiths, chapter 10, §§10.1–10.3, potentials and retarded solutions |
| **E6** | Griffiths, chapter 12, special relativity and electrodynamics |
| **R1** | Einstein, *Zur Elektrodynamik bewegter Körper* (1905), §§1–3, simultaneity and coordinate transformations |
| **R2** | Einstein, *Ist die Trägheit eines Körpers von seinem Energieinhalt abhängig?* (1905) |
| **Q1** | Nielsen and Chuang, *Quantum Computation and Quantum Information*, 10th anniversary ed., chapter 2, §2.2, particularly §§2.2.3 and 2.2.5 |
| **Q2** | Nielsen and Chuang, chapter 2, §2.4, ensembles and density matrices |
| **Q3** | Shankar, *Principles of Quantum Mechanics*, 2nd ed., chapter 4, postulates of quantum mechanics |
| **Q4** | Sakurai and Napolitano, *Modern Quantum Mechanics*, chapter 2, time evolution and expectation values |
| **P1** | Griffiths, *Introduction to Elementary Particles*, 2nd ed., chapters 2–4, particle interactions, relativistic kinematics and symmetries |
| **P2** | ’t Hooft, *Symmetry Breaking through Bell-Jackiw Anomalies*, Physical Review Letters **37**, 8–11 (1976) |
| **P3** | Kuzmin, Rubakov and Shaposhnikov, *On anomalous electroweak baryon-number non-conservation in the early universe*, Physics Letters B **155**, 36–42 (1985) |
| **P4** | Wick, Wightman and Wigner, *Superselection Rule for Charge*, Physical Review D **1**, 3267 (1970) |
| **A1** | Rudin, *Principles of Mathematical Analysis*, 3rd ed., chapters 1, 3–5, real arithmetic, limits, continuity and differentiation |
| **A2** | Axler, *Linear Algebra Done Right*, 3rd ed., chapters 1–3, vector spaces and linear maps |
| **A3** | Spivak, *Calculus on Manifolds*, chapters 2 and 4, differentiation and alternating multilinear forms |
| **A4** | Folland, *Real Analysis*, 2nd ed., §§1.2 and 3.1, measures and signed measures |
| **A5** | Blitzstein and Hwang, *Introduction to Probability*, 2nd ed., chapters 2, 4, 7 and 9, conditioning, expectation and joint distributions |
| **A6** | Rosen, *Discrete Mathematics and Its Applications*, chapters 2 and 6, sets, sums and counting |

### 1.2 Premise and provenance register

This register separates the premises of the supplied mathematics from the premises of the comparison.

| Premise | Label | Reference | What depends on it |
|---|---|---|---|
| Conservation as A3 | HINT concerning its status as an axiom | msg_956 and msg_966, as identified in N1b | The document's starting point, which this comparison accepts as given |
| Exact formal content of A3 | UNTRACED where the mathematical formulation is the writer's | N1b, N4a, N17c, N20a, N21b, N30c | The physical scope of the corresponding comparisons |
| \(p_i'=F_i\) | IMPORT | N21c, M1, M3 | N21d–N21f |
| Forces obtained by differentiating an amount | IMPORT | N21g, M1–M2 | Physical interpretation of the derivative in N21g |
| Product odds and the specified pass shares | UNTRACED as physical premises | N22a–N22c | The two-body filter result |
| Fixed positive amounts in the options | UNTRACED as a physical hypothesis | N27a | N27b–N28c |
| The formal per-outcome reading and occurrence relation | UNTRACED | N30a–N30c | Physical interpretation of N30d–N30h |
| Registered observations | OBSERVED to the extent specified in each item | N30m, N30n, N46a–N46c, N47a | The observational comparisons |
| Textbook mechanics, electrodynamics, quantum mechanics and particle physics | IMPORT | Reference key | Comparison only |
| Finite sums, differentiation, linear algebra, measure theory and probability identities | DERIVED as mathematical consequences of their stated hypotheses | A1–A6 | The algebraic comparisons |

The comparison uses no additional physical premise to establish a result of the document. Where a physical interpretation depends on an untraced assumption, that dependence is identified separately from the algebra.

### 1.3 Section 0 — dictionary and scope

The setup is the supplied event set
\[
E=\mathbb R\times\mathbb R^3,
\]
with \(N\in\mathbb N\), including zero, a finite entry set \(\mathcal E\), and
\[
\mathcal M=\frac1{C^2}\sum_{e\in\mathcal E}E_e.
\]

The momentum functions are \(p_i:\mathbb R\to\mathbb R^3\). The collapse calculation uses complex vectors \(b,c\), real readings \(q_j\), and the finite option calculations use the places, amounts and pass shares of O17.

| Object | Textbook counterpart and limits |
|---|---|
| **O1** | \(X=(t,\mathbf x)\in\mathbb R^4\), or \(X=(ct,\mathbf x)\). R1, M3. A coordinate representation. |
| **O2** | The particle-physics symmetry group contains \(SU(3)\times SU(2)\times U(1)\), subject to choices concerning the global group. P1, and from memory for the global quotient. No textbook identification of the supplied \(E\times G/H\) with the document's complete Geometry. |
| **O3** | A finite collection of particles can be specified by \((\mathbf x_i,\mathbf p_i)_{i=1}^N\). M1. Extended bodies generally require further variables. |
| **O4** | \(E_{\rm tot}=\sum_e E_e\), or an integral of an energy density. M1, E4. The available entries depend on the physical system. |
| **O5** | \(C=c\) in the energy-to-mass dictionary. Textbook \(c>0\). The document's algebra generally requires only \(C\ne0\). |
| **O6** | Work along a path is \(W_\gamma=\int_\gamma\mathbf F\cdot d\mathbf r\). M1. The zero-work connected set is not the textbook definition of a frame. |
| **O7** | An observer is ordinarily represented by a trajectory \(\mathbf x(t)\), with further specifications for the observer's measuring equipment. R1, M3. A single event does not specify that trajectory. |
| **O8** | NOT COMPARED IN THIS RUN for the physical role assigned to A. The mathematical limit \(f(r)\to1\) is an ordinary limit. |
| **O9** | R1 supplies \(t'=\gamma(t-vx/c^2)\) for inertial coordinates in relative motion along \(x\). The identification of the document's \(T\) is expressly missing. |
| **O10** | \(d\tau=f\,dT\) is an ordinary reparametrization where the derivative exists. Its stated physical role is excluded from this comparison. |
| **O11** | An arbitrary \(m:E\to\mathbb R\) is a mathematical function. The specified physical reading is excluded. |
| **O12** | \(E_{\rm tot}/c^2\) is an energy equivalent in mass units. Its distinction from invariant mass is given below. |
| **O13** | The relation \(g(p)=\Lambda(p)(m(p))\) is a functional relation. Its inverse may be empty, single-valued or multiple-valued. A2. |
| **O14** | \(\mathbf p=m\mathbf v\) in nonrelativistic particle mechanics, \(\mathbf p=\gamma m\mathbf v=E\mathbf v/c^2\) for a free massive particle in special relativity. M1, M3. |
| **O15** | \(\sum_jq_j|b_j|^2=b^\dagger Qb\), \(Q=\operatorname{diag}(q_j)\). Q1, Q3. The normalized expression has the textbook expectation-value interpretation. |
| **O16** | Quantum measurement supplies possible outcomes and probabilities. Q1. The particular structure of `Roll` and `Occurs` has no universal textbook counterpart. |
| **O17** | Conditional means, weighted centres, and \(u\wedge w\) have textbook mathematical counterparts. A2, A3, A5. Their combination as the specified physical filter is particular to the document. |

---

# 2. Every numbered item

## 2.1 A3's row and the head of the note

### N1a — SILENT

**Textbook statement.** SILENT concerning the identification of precisely these five items as one named object.

**Kind.** The identification is peculiar to the document.

### N1b — DISAGREES

**Textbook statement.** For an isolated system with the requisite symmetries, textbook mechanics and electrodynamics give
\[
\frac{dE_{\rm tot}}{dt}=0,\qquad
\frac{d\mathbf P_{\rm tot}}{dt}=0,\qquad
\frac{dQ_{\rm tot}}{dt}=0.
\]

In electrodynamics,
\[
\mathbf P_{\rm tot}
=\sum_i\mathbf p_i+
\epsilon_0\int_{\mathbb R^3}\mathbf E\times\mathbf B\,d^3x.
\]

Consequently,
\[
\sum_i\mathbf F_i
=-\frac d{dt}
\left(\epsilon_0\int_{\mathbb R^3}\mathbf E\times\mathbf B\,d^3x\right)
\]
when the boundary contribution vanishes. E3–E4.

**Exact difference.** N1b includes N21b, which requires the left side to vanish at every moment. The textbook equation allows it to be nonzero. N1b also includes the restriction in N20a examined below.

**Kind.** Derived from the respective equations of motion and interaction, or from continuous symmetries of an action. M1, M5, E4. The textbook statements about baryon number have the additional qualifications in N30c.

**Deciding observation.** Measure mechanical momentum transferred to matter by an electromagnetic pulse while measuring the change of the pulse's momentum. For the same collection of material bodies, N21b gives \(\Delta\mathbf P_{\rm bodies}=0\). E4 gives
\[
\Delta\mathbf P_{\rm bodies}=-\Delta\mathbf P_{\rm em}.
\]
This comparison requires the same identification of the indexed bodies on both sides.

### N2a — AGREES

**Textbook statement.**
\[
M_E=\frac{E_{\rm tot}}{c^2}.
\]
M3, R2.

**Dictionary.** \(M_E=\mathcal M\), \(c=C\), \(E_{\rm tot}=\sum_e E_e\).

**Kind.** Definition of an energy equivalent in mass units, using the energy–mass relation. The invariant mass of a moving system has a separate expression.

### N3a — NOT COMPARED IN THIS RUN

**Textbook statement.** The physical conversion between the specified platform observer and A falls within the exclusion.

**Kind.** The abstract multiplication used for the conversion is compared at N12c and N15a.

### N4a — AGREES IN A SPECIAL CASE

**Textbook statement.**
\[
E_{\rm tot}(t_2)-E_{\rm tot}(t_1)
=W_{\rm ext}+Q_{\rm heat}+E_{\rm transferred},
\]
with the terms defined over the interval and without overlapping contributions. Equivalently, for a complete isolated system,
\[
E_{\rm tot}(t_2)=E_{\rm tot}(t_1).
\]
M1, M4, E4.

**Case.** The entries cover the whole isolated system and every contribution is included once. \(T=t\), \(C=c\) and \(E_{\rm tot}=C^2\mathcal M\).

**Kind.** Derived in mechanics from the equations of motion for an autonomous conservative system, or from time-translation symmetry of the action. M2, M5.

N4a itself does not specify the mathematical condition of isolation.

### N4b — AGREES

**Textbook statement.** For a finite family of real numbers,
\[
\sum_{i=1}^n a_i=S
\quad\Longleftrightarrow\quad
a_j=S-\sum_{i\ne j}a_i.
\]
For \(n=1\), \(a_1=S\). For \(n=0\), the sum is zero. A1, A6.

**Dictionary.** \(S=C^2K\), \(a_i=E_i(T)\).

**Kind.** Derived from real arithmetic and finite addition.

The freedom to choose the functions algebraically is exactly as stated. This identity supplies no equation of motion for the entries.

### N4c — NOT COMPARED IN THIS RUN

**Textbook statement.** The specified physical interpretation of \(f(T,x)m(T,x)=\mathcal M\) is excluded.

**Kind.** Its constant-product algebra is treated in N17a and N17d–N18a.

### N5a — SILENT

**Textbook statement.** SILENT concerning this particular cross-reference.

**Kind.** Document-specific naming.

### N6a — AGREES

**Textbook statement.**
\[
Q_{\rm tot}=\sum_j Q_j,\qquad
B_{\rm tot}=\sum_j B_j,
\]
with, for example,
\[
B_{\rm baryon}=1,\quad B_{\rm antibaryon}=-1,
\quad B_q=\frac13,\quad B_{\bar q}=-\frac13.
\]
P1, chapters 2 and 4.

**Dictionary.** \(q_j\) denotes the corresponding signed reading.

**Kind.** Definitions of additive quantum numbers. The physical restrictions on their allowed values are additional textbook statements.

### N7a — SILENT

**Textbook statement.** SILENT concerning this particular conjunction as the definition of conservation.

**Kind.** The conjunction is a definition of A3. The individual mathematical claims receive their own verdicts.

---

## 2.2 The complete amount

### N8a — SILENT

**Textbook statement.** SILENT concerning this heading as an identifier.

**Kind.** Document-specific naming.

### N9a — AGREES IN A SPECIAL CASE

**Textbook statement.** In particle mechanics with an additive potential description,
\[
E_{\rm tot}=\sum_i(R_i+K_i)+\sum_k U_k.
\]
For massive free particles,
\[
R_i=m_ic^2,\qquad
K_i=\sqrt{m_i^2c^4+c^2|\mathbf p_i|^2}-m_ic^2.
\]
For a bound system, with the energy of separated constituents as reference,
\[
E_{\rm bound}-E_{\rm separated}=-B,\qquad B>0.
\]
M1, M3, P1.

**Case.** The system admits the stated decomposition, including any independent interaction energy and excluding duplicated contributions. The negative binding entry uses the separated-state reference and represents the binding deficit.

**Kind.** Definitions of rest, kinetic and binding energies, together with the relativistic energy–momentum relation.

Textbook physics also describes configurations whose energy includes independently propagating radiation or other contributions that are not represented by this finite particle-potential decomposition.

### N9b — AGREES

**Textbook statement.**
\[
|A\sqcup B\sqcup D|=|A|+|B|+|D|.
\]
A6, chapter 6.

**Dictionary.** The three disjoint sets have cardinalities \(N,N,|\mathcal U|\).

**Kind.** Derived from finite-set counting, including the empty-set and singleton cases.

### N9c — THE DOCUMENT STATES NOTHING

**Textbook statement.** Particular textbook systems have particular potential energies. Examples include
\[
U_{\rm N}=-G\sum_{i<j}\frac{m_im_j}{r_{ij}},
\]
\[
U_{\rm E}=\frac1{4\pi\epsilon_0}
\sum_{i<j}\frac{q_iq_j}{r_{ij}},
\]
\[
U_{\rm spring}=\frac12k(\ell-\ell_0)^2.
\]
M1, M4, E1.

**Kind.** The first two follow by integrating the corresponding inverse-square forces with a specified reference. The third follows by integrating the specified linear restoring force. Each has its own domain.

There is no single textbook function of amounts and places alone that gives every possible interaction energy.

### N9d — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a specified many-body potential one can have
\[
U=\sum_iU_i+\sum_{i<j}U_{ij}
+\sum_{i<j<k}U_{ijk}+\cdots+U_{1\ldots N}.
\]
From memory, general many-body mechanics.

For a purely pairwise interaction,
\[
\mathcal U=\{\{i,j\}:1\le i<j\le N\}.
\]

**Kind.** Specification of the interaction model. Pairwise additivity is an additional physical restriction.

### N10a — AGREES

**Textbook statement.**
\[
\sum_{e\in\mathcal E}E_e
=\sum_e\mathbf1_{\mathcal E}(e)E_e.
\]
A6.

**Dictionary.** The membership indicator has value one for each member.

**Kind.** Definition of summation over a set.

### N10b — AGREES

**Textbook statement.**
\[
\sum_e\mu_eE_e-\sum_eE_e
=\sum_e(\mu_e-1)E_e.
\]
A1, A6.

**Dictionary.** Divide both sides by \(C^2\).

**Kind.** Derived by distributivity. The stated effects of duplication and omission follow exactly, including zero-valued entries.

### N10c — AGREES

**Textbook statement.**
\[
a(x+y+z)=ax+ay+az,\qquad
a=\frac{2G}{c^4}.
\]
A1.

**Dictionary.** \((x,y,z)=(E_1,E_2,U_{12})\).

**Kind.** Derived by distributivity for \(c\ne0\).

The additional convention assigning a value to division by zero belongs to the specified formal arithmetic. Ordinary real division is defined for nonzero denominators.

### N10d — AGREES

**Textbook statement.**
\[
(x+s)+(y+t)+(z-s-t)=x+y+z.
\]
A1.

**Dictionary.**
\[
(x,y,z)=\frac1{c^2}(E_1,E_2,U),\qquad
(s,t)=(\sigma_1,\sigma_2).
\]

**Kind.** Derived from addition of real numbers. No restriction on \(G\) or the total is needed.

### N11a — AGREES

**Textbook statement.**
\[
M_E=\frac1{c^2}\sum_eE_e.
\]
M3, R2.

**Dictionary.** \(M_E=\mathcal M,\ c=C\).

**Kind.** Definition of total energy in mass units. The algebra holds for any finite signed family and any real \(C\ne0\).

### N11b — AGREES

**Textbook statement.** For a finite signed energy measure \(\mu\),
\[
E_{\rm tot}=\int_\alpha d\mu=\mu(\alpha),
\qquad M_E=\frac{\mu(\alpha)}{c^2}.
\]
A4. The density version occurs in E4.

**Dictionary.** \(\mu=E,\ M_E=\mathcal M,\ c=C\).

**Kind.** Definition of a total measure and conversion of units.

### N11c — AGREES

**Textbook statement.**
\[
\sum_{e\in\varnothing}E_e=0.
\]
A6.

**Dictionary.** Divide by \(C^2\).

**Kind.** Empty-sum convention. The assertion requires that the entire entry set be empty.

### N11d — AGREES

**Textbook statement.** For \(a>0\),
\[
ax>0\Longleftrightarrow x>0,\qquad
\{ax:x\in\mathbb R\}=\mathbb R.
\]
A1.

**Dictionary.** \(a=1/C^2\), \(x=\sum_e E_e\).

**Kind.** Ordered real arithmetic.

Surjectivity concerns the specified family of arbitrary real entries. It makes no assertion that every member of that mathematical family is physically realizable.

### N12a — AGREES

**Textbook statement.** For a finite matrix \(S=(s_{ej})\) satisfying
\[
S\mathbf1=\mathbf1,
\]
and a column \(v\) of entry values,
\[
\mathbf1^{\mathsf T}S^{\mathsf T}v
=(S\mathbf1)^{\mathsf T}v
=\mathbf1^{\mathsf T}v.
\]
A2, A6.

**Dictionary.** \(s_{ej}=\sigma_{ej}\), \(v_e=E_e/C^2\). An assignment \(\pi\) gives \(s_{ej}=\mathbf1_{\{\pi(e)=j\}}\).

**Kind.** Derived from linearity and finite summation. Nonnegative shares are unnecessary for the identity.

The invariance of the total under redistribution is exact. The piece totals themselves can differ.

### N12b — AGREES

**Textbook statement.** For a finite signed measure and a measurable partition,
\[
\mu\left(\bigsqcup_iA_i\right)=\sum_i\mu(A_i).
\]
A4, §3.1.

**Dictionary.** \(\mu=E\), \(\bigsqcup_iA_i=\alpha\), followed by division by \(C^2\).

**Kind.** Countable additivity. For a finite signed measure the partition series is absolutely convergent, since
\[
\sum_i|\mu(A_i)|\le|\mu|(\alpha)<\infty.
\]

### N12c — AGREES

**Textbook statement.** Algebraically, a change of scalar units is
\[
x_{\rm new}=a\,x_{\rm old}.
\]
A2, chapters 1–3.

**Dictionary.** \(x_{\rm new}=E_e,\ x_{\rm old}=E_e^{\rm loc},\ a=f(T,x)\).

**Kind.** Scalar multiplication. An invertible change of units requires \(a\ne0\). The physical identification of the multiplier is excluded.

### N12d — THE DOCUMENT STATES NOTHING

**Textbook statement.** SILENT concerning a choice of \(f(T,x)\) for this unlocated entry.

Outside the excluded comparison, electrostatic interaction energy can be evaluated directly as
\[
U=\frac12\int\rho(\mathbf x)V(\mathbf x)\,d^3x.
\]
E1.

**Kind.** Derived representation of the electrostatic work of assembly. It supplies no choice of the document's \(f\).

### N12e — THE DOCUMENT STATES NOTHING

**Textbook statement.** For electrostatics, with suitable boundary behaviour and finite integrals,
\[
\frac12\int \rho V\,d^3x
=\frac{\epsilon_0}{2}\int|\mathbf E|^2\,d^3x.
\]
E1, §2.4.

For point charges with self-contributions excluded, the interaction energy is also
\[
U=\frac1{4\pi\epsilon_0}\sum_{i<j}\frac{q_iq_j}{r_{ij}}.
\]

**Kind.** Derived by integration by parts and the electrostatic equations. The statements concern specified representations of electrostatic energy.

---

## 2.3 Readings and conversion

### N13a — SILENT

**Textbook statement.** SILENT concerning this heading.

**Kind.** Document-specific naming.

### N14a — AGREES

**Textbook statement.** A numerical reading of a scalar quantity in a chosen unit \(u\) is
\[
E^{\rm loc}=\frac{E_{\rm quantity}}u\in\mathbb R.
\]
From memory, dimensional analysis and metrology.

**Dictionary.** The numerical reading is \(E^{\rm loc}\).

**Kind.** Definition of a numerical reading. No conversion between the specified observers is being compared here.

### N14b — AGREES IN A SPECIAL CASE

**Textbook statement.** For a differentiable reparametrization and phase \(\phi\),
\[
f=\frac{du}{dT},\qquad
\omega_T=\frac{d\phi}{dT}
=\frac{d\phi}{du}\frac{du}{dT}
=f\omega_u.
\]
A1, chapter 5.

If \(E=\hbar\omega\) in both parametrizations, then
\[
E_T=fE_u,\qquad
\frac{E_T}{\omega_T}=\frac{E_u}{\omega_u}=\hbar
\]
where the ratios exist. Q3.

**Case.** The differential relations hold for the same phase and differentiable time transformation. For finite intervals the exact general statement is
\[
\int_{T_1}^{T_2}\omega_T\,dT
=\int_{u_1}^{u_2}\omega_u\,du.
\]
The stated product of frequencies and finite intervals holds for constant frequencies over the respective intervals, or for the corresponding interval averages.

**Kind.** Chain rule, with the textbook energy–frequency relation as a separate physical input.

### N15a — AGREES

**Textbook statement.**
\[
L_a:\mathbb R\to\mathbb R,\qquad L_a(x)=ax.
\]
A2.

**Dictionary.** \(a=f(T,x)\), \(L_a=\mathrm{conv}_{(T,x)}\).

**Kind.** Definition of scalar multiplication. Only the algebra is compared.

### N15b — AGREES

**Textbook statement.**
\[
L_a(x+y)=L_a(x)+L_a(y),\qquad
L_a(\lambda x)=\lambda L_a(x),
\]
\[
\ker L_a=
\begin{cases}
\{0\},&a\ne0,\\
\mathbb R,&a=0.
\end{cases}
\]
A2, chapter 3.

**Dictionary.** \(a=f(T,x)\).

**Kind.** Derived from linearity and the definition of injectivity.

### N15c — AGREES

**Textbook statement.**
\[
ax=by,\quad a\ne0
\quad\Longleftrightarrow\quad
x=\frac ba y.
\]
A1.

**Dictionary.** \(a=f(T,x)\), \(b=f(T,y)\), with the numerical readings in place of \(x,y\) on the left.

**Kind.** Real arithmetic. The case \(b=0\) gives \(x=0\).

### N15d — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a mathematical function,
\[
f:D_f\longrightarrow\mathbb R,
\]
its domain is part of its specification. A1, chapter 4.

**Kind.** Definition of a function. Mathematics supplies no particular domain for this physical \(f\).

### N15e — THE DOCUMENT STATES NOTHING

**Textbook statement.** A real function may take either sign. For a differentiable time parametrization,
\[
f=\frac{d\tau}{dT}.
\]
An everywhere positive derivative implies a strictly increasing parametrization on an interval. A1, chapter 5.

**Kind.** Definition and the mean value theorem. A strictly increasing differentiable parametrization alone can still have zero derivative at individual points.

---

## 2.4 The same total at every place and moment

### N16a — SILENT

**Textbook statement.** SILENT concerning this heading.

**Kind.** Document-specific naming.

### N17a — AGREES

**Textbook statement.** A level-set condition on a product of real functions can be written
\[
D\subseteq(fm)^{-1}(\{K\})
\quad\Longleftrightarrow\quad
\forall p\in D,\ f(p)m(p)=K.
\]
A1, A6.

**Dictionary.** \(K=\mathcal M\), with the right side equal to \(\mathrm{Cons}(D)\).

**Kind.** Definition of a preimage and a constant-value condition. Only the algebra is compared.

### N17b — AGREES

**Textbook statement.** For a map \(L:D\to\{\mathbb R\to V\}\),
\[
g(p)=L(p)(m(p))
\]
defines a relation among \(L,m,g\). A2, A6.

**Dictionary.** \(L=\Lambda\) and
\[
V=\operatorname{Hom}_{\mathbb R}(\mathbb R^3,\mathbb R).
\]

**Kind.** Function evaluation. The form of \(L(p)\) as a function of its scalar argument is unrestricted.

### N17c — NOT COMPARED IN THIS RUN

**Textbook statement.** The universal physical reading
\[
f(T,x)m(T,x)=\mathcal M
\]
for the specified platform observers falls within the exclusion.

**Kind.** The document states a model premise. Its mathematical consequences are compared separately below.

### N17d — AGREES

**Textbook statement.**
\[
ab=K\ne0\quad\Longrightarrow\quad a\ne0,\ b\ne0.
\]
A1, chapter 1.

**Dictionary.** \(a=f(p)\), \(b=m(p)\), \(K=\mathcal M\).

**Kind.** Derived from real multiplication.

### N17e — AGREES

**Textbook statement.**
\[
ab=0\quad\Longleftrightarrow\quad a=0\ \lor\ b=0.
\]
A1.

**Dictionary.** \(a=f(p)\), \(b=m(p)\).

**Kind.** The zero-product property of real numbers, applied pointwise.

### N17f — AGREES

**Textbook statement.** For \(D\ne\varnothing\),
\[
\forall p,q\in D,\ h(p)=h(q)
\quad\Longleftrightarrow\quad
\exists K\in\mathbb R\ \forall p\in D,\ h(p)=K.
\]
A6.

**Dictionary.** \(h=fm\). The document additionally fixes the value \(K=\mathcal M\).

**Kind.** Definition of a constant function and elementary quantification. For an empty domain the universal conditions hold for every \(K\).

### N17g — AGREES

**Textbook statement.** For an arbitrary function \(L:\mathbb R\to V\),
\[
L\text{ injective}
\quad\Longleftrightarrow\quad
\forall y\in V,\ |L^{-1}(\{y\})|\le1.
\]
A2, A6.

A unique inverse value at one target requires precisely
\[
|L^{-1}(\{y_0\})|=1.
\]
Global injectivity is unnecessary for that condition.

**Dictionary.** \(L(a)=\Lambda(p)(a)\), \(y_0=g(p)\).

The supplied example has
\[
L(a)=(a-a_0)^2\ell,\qquad \ell\ne0,
\]
so
\[
L^{-1}(\{0\})=\{a_0\},\qquad
L(a_0+1)=L(a_0-1).
\]

**Kind.** Derived from the definition of injectivity and elementary algebra. Independence of \(\mathrm{Cons}(D)\) from symbols absent from its definition is a logical fact.

### N18a — AGREES

**Textbook statement.**
\[
ab=K\quad\Longleftrightarrow\quad b=K/a,\qquad a\ne0.
\]
A1.

**Dictionary.** \(a=f(p)\), \(b=m(p)\), \(K=\mathcal M\).

**Kind.** Real division. Every real \(K\) is covered. No premise about \(\Lambda\) is required.

---

## 2.5 Momentum and the time of changes

### N19a — AGREES

**Textbook statement.**
\[
\mathbf P(t)=\sum_{i=1}^N\mathbf p_i(t),
\qquad
\mathbf P(t_1)=\mathbf P(t_2)
\]
is the definition of constant total particle momentum. M1, §1.2.

**Dictionary.** \(T=t\), \(P=\mathbf P\), \(p_i=\mathbf p_i\).

**Kind.** Definition of total particle momentum and its constancy. The empty sum is zero.

### N20a — DISAGREES

**Textbook statement.** An electromagnetic force on a point charge is
\[
\mathbf F_i(t)
=q_i\left[\mathbf E(\mathbf x_i,t)
+\mathbf v_i(t)\times\mathbf B(\mathbf x_i,t)\right].
\]
E2–E3.

For outgoing solutions with specified sources and no independent incoming contribution,
\[
V(\mathbf x,t)=\frac1{4\pi\epsilon_0}
\int\frac{\rho(\mathbf x',t_r)}{R}\,d^3x',
\]
\[
\mathbf A(\mathbf x,t)=\frac{\mu_0}{4\pi}
\int\frac{\mathbf J(\mathbf x',t_r)}{R}\,d^3x',
\]
where
\[
R=|\mathbf x-\mathbf x'|,\qquad t_r=t-R/c.
\]
E5.

**Exact difference.** For the document's proposed dependence on places and energy amounts alone,
\[
Z_1(T)=Z_2(T)
\quad\Longrightarrow\quad
F_i^{(1)}(T)=F_i^{(2)}(T).
\]

Textbook electrodynamics admits states with the same material positions, the same speeds, and equal electromagnetic energy density
\[
u=\frac{\epsilon_0}{2}|\mathbf E|^2+
\frac1{2\mu_0}|\mathbf B|^2
\]
under \(\mathbf B\mapsto-\mathbf B\), while
\[
\mathbf F_i^{(+)}-\mathbf F_i^{(-)}
=2q_i\mathbf v_i\times\mathbf B.
\]

This can be nonzero. A divergence-free magnetic initial configuration and its negative both satisfy the magnetic initial constraint.

**Kind.** Textbook force prescription and electromagnetic evolution equations. The retarded solutions are derived from those equations with the stated boundary condition.

**Deciding observation.** Compare the deflection of identically moving charges through regions with equal magnetic energy densities and opposite magnetic directions. Textbook physics gives opposite magnetic deflections. A common \(\Phi_i\) receiving identical places and energy amounts gives identical forces.

The comparison concerns the stated information restriction on \(Z\). N20b leaves the precise contents of \(Z\) unresolved.

### N20b — THE DOCUMENT STATES NOTHING

**Textbook statement.** Examples of textbook force maps include
\[
\mathbf F_i=-\nabla_iU(\mathbf x_1,\ldots,\mathbf x_N)
\]
and
\[
\mathbf F_i=q_i(\mathbf E+\mathbf v_i\times\mathbf B).
\]
M1, E2–E3.

**Kind.** The first is derived for a specified conservative potential. The second is a force prescription in electrodynamics. Their state variables differ.

### N20c — AGREES

**Textbook statement.** With the right-continuous step function \(H\),
\[
d[H(t-a)-H(t-b)]\equiv0,\quad d\ne0
\quad\Longleftrightarrow\quad a=b.
\]
From memory, elementary step-function arithmetic.

**Dictionary.** \(a=T_1,\ b=T_2,\ d\) is the document's nonzero vector.

**Kind.** Derived by evaluating the function between the two jump times.

The equivalence applies to the two specified opposite changes with no other term. A further contribution \(Y_{\rm other}(T)\) changes the equation being tested.

### N20d — THE DOCUMENT STATES NOTHING

**Textbook statement.** In special relativity,
\[
\Delta t'=\gamma\left(\Delta t-\frac{v\Delta x}{c^2}\right),
\qquad
\gamma=\frac1{\sqrt{1-v^2/c^2}}.
\]
R1, §§1–3.

For \(\Delta t=0\),
\[
\Delta t'=-\gamma v\Delta x/c^2.
\]

**Kind.** Derived from the relativity postulates and the specified synchronization convention. Simultaneity for separated events depends on the chosen inertial coordinates.

### N21a — AGREES

**Textbook statement.**
\[
\mathbf F_i:I\longrightarrow\mathbb R^3.
\]
M1.

**Dictionary.** \(I=\mathbb R\) for the document's chosen time domain.

**Kind.** Definition of a time-dependent force vector.

### N21b — DISAGREES

**Textbook statement.** For particles whose internal forces cancel pairwise,
\[
\mathbf F_{ij}=-\mathbf F_{ji}
\quad\Longrightarrow\quad
\sum_i\mathbf F_i=\mathbf F_{\rm ext}.
\]
M1.

For an isolated electromagnetic system,
\[
\sum_i\mathbf F_i
=-\frac{d\mathbf P_{\rm em}}{dt},
\qquad
\mathbf P_{\rm em}
=\epsilon_0\int\mathbf E\times\mathbf B\,d^3x,
\]
with no boundary transfer. E4.

**Exact difference.**
\[
\boxed{\text{N21b}\ \Longrightarrow\ \sum_i\mathbf F_i=0}
\]
whereas textbook electrodynamics permits
\[
\boxed{\sum_i\mathbf F_i\ne0,\qquad
\frac d{dt}(\mathbf P_{\rm bodies}+\mathbf P_{\rm em})=0.}
\]

The two statements coincide when \(d\mathbf P_{\rm em}/dt=0\) and boundary transfer vanishes, or when the indexed momentum already includes every momentum contribution in the appropriate partition.

**Kind.** The particle result follows from pairwise cancellation. The electromagnetic result is derived from the electromagnetic equations and the force on matter.

**Deciding observation.** A freely suspended absorber receives a pulse with incoming momentum \(\mathbf p_{\rm in}\). For complete absorption, with no other momentum transfer,
\[
\Delta\mathbf P_{\rm absorber}=\mathbf p_{\rm in}
\]
in textbook physics. N21b and N21c give zero change for the indexed material bodies alone. For a unidirectional pulse in vacuum,
\[
|\mathbf p_{\rm in}|=E_{\rm pulse}/c.
\]

### N21c — AGREES IN A SPECIAL CASE

**Textbook statement.**
\[
\frac{d\mathbf p_i}{dt}=\mathbf F_i.
\]
M1, M3.

For constant rest mass at arbitrary subluminal speed,
\[
\mathbf F_i
=m_i\gamma_i\mathbf a_i+
\frac{m_i\gamma_i^3}{c^2}
(\mathbf v_i\cdot\mathbf a_i)\mathbf v_i.
\]

**Case.** The particle momentum is differentiable at every moment under consideration and the force is the total force on that particle.

**Kind.** A basic dynamical postulate in the Newtonian formulation, or a definition of three-force together with a separate dynamical prescription in the relativistic formulation.

The textbook impulse statement
\[
\Delta\mathbf p=\int\mathbf F\,dt
\]
also admits idealized descriptions with jumps. Those descriptions exceed the everywhere-differentiable domain of N21c.

### N21d — AGREES

**Textbook statement.**
\[
\frac d{dt}\sum_i\mathbf p_i
=\sum_i\mathbf F_i=0
\quad\Longrightarrow\quad
\sum_i\mathbf p_i=\text{constant}
\]
on an interval. M1, A1.

**Dictionary.** \(P=\sum_i p_i\), \(T=t\).

**Kind.** Derived from N21c's textbook counterpart, the zero sum of forces and the mean value theorem.

### N21e — AGREES

**Textbook statement.**
\[
\sum_i\mathbf p_i=\text{constant}
\quad\Longrightarrow\quad
\sum_i\mathbf F_i=0
\]
where every derivative exists and \(\mathbf F_i=\mathbf p_i'\). M1, A1.

**Dictionary.** As in N21d.

**Kind.** Differentiation of a finite sum and a constant function.

### N21f — AGREES

**Textbook statement.** If \(I\) is an interval and \(P'=0\) on its interior, with the required endpoint continuity, then \(P\) is constant on \(I\). A1, chapter 5.

For an open set
\[
U=\bigsqcup_\alpha I_\alpha,
\]
the conclusion becomes
\[
P|_{I_\alpha}=C_\alpha.
\]
The constants need not agree.

At an isolated point the punctured-domain limit does not determine a unique derivative.

**Dictionary.** \(U=\mathcal T\), \(P=\sum_i p_i\).

**Kind.** Derived from the mean value theorem and the definition of differentiation. The empty-sum exception follows by definition.

### N21g — AGREES

**Textbook statement.** Translation invariance of a differentiable potential gives
\[
U(\mathbf x_1+t\mathbf u,\ldots,\mathbf x_N+t\mathbf u)
=U(\mathbf x_1,\ldots,\mathbf x_N),
\]
hence
\[
0=\sum_i\nabla_iU\cdot\mathbf u.
\]
M1–M2, A3.

**Dictionary.** \(U=c^2B\), and
\[
\nabla_iU\cdot\mathbf u=c^2B'(\mathbf u\text{ at }i).
\]

**Kind.** Derived by differentiating the translation identity. The physical identification \(\mathbf F_i=-\nabla_iU\) is a separate input.

---

## 2.6 The two-body filter

### N22a — AGREES IN A SPECIAL CASE

**Textbook statement.** For independent discrete random variables,
\[
P_0(i,j)=p_A(i)p_B(j).
\]
For a pass event with conditional probability \(g(i,j)\),
\[
P_1(i,j)=
\frac{P_0(i,j)g(i,j)}
{\sum_{r,s}P_0(r,s)g(r,s)}.
\]
The weighted centre is
\[
X=\frac{E_Ax_A+E_Bx_B}{E_A+E_B}.
\]
A5, M3.

**Case.** The entries classified as probabilities are nonnegative, \(0\le g\le1\), and the necessary denominators are nonzero. The centre has its energy interpretation when the weights are the corresponding energies.

**Kind.** Independence, conditional probability, expectation and weighted-centre definitions.

The document's real-valued algebra has a wider domain than textbook probability. Its particular shift moment is examined separately.

### N22b — AGREES

**Textbook statement.** For a partition into retained and removed portions,
\[
\mu=(1-\rho)\mu_{\rm kept}+\rho\mu_{\rm removed},
\]
so
\[
\mu_{\rm kept}-\mu
=-\frac{\rho}{1-\rho}(\mu_{\rm removed}-\mu).
\]
A5, chapters 4 and 9.

**Dictionary.** \(\mu=\bar x_A\) or \(\bar x_B\), and \(\mu_{\rm removed}=x_{\rm ov}\) for the specified diagonal removal.

**Kind.** Derived by splitting a finite weighted sum. The algebra extends to the signed weights in the document whenever the denominators exist.

### N22c — AGREES

**Textbook statement.** The exact mathematical counterparts are the weighted-centre identity and the change-of-origin identity for moments,
\[
\Delta X=\frac{\sum_a E_a\Delta_a}{\sum_aE_a},
\]
\[
M(O')=M(O)+(O-O')\times\sum_aE_a\Delta_a.
\]
M1, A2–A3.

With the common removed mean \(x_{\rm ov}\), substitution gives
\[
\Delta X=-k(x_{\rm ov}-X_0),
\]
\[
M(O)=-k(E_A+E_B)(X_0-O)\times(x_{\rm ov}-O).
\]

**Dictionary.** The vectors whose moments are taken are \(E_a\Delta_a\).

**Kind.** Derived from weighted means and bilinearity of the cross product. The three-way equivalence follows exactly on the stated domain.

This is a mathematical agreement. The identification of these particular shifts with a physical collision mechanism has no textbook counterpart.

### N22d — THE DOCUMENT STATES NOTHING

**Textbook statement.**
\[
\mathbf a(t)=\frac{d^2\mathbf x(t)}{dt^2}.
\]
M1.

A displacement between two observations satisfies
\[
\Delta\mathbf x
=\mathbf v(t_0)\Delta t+
\int_{t_0}^{t_0+\Delta t}
(t_0+\Delta t-s)\mathbf a(s)\,ds.
\]

**Kind.** Definition of acceleration and integration of the kinematic derivatives. One displacement alone does not uniquely determine an acceleration history.

### N23a — AGREES

**Textbook statement.** With the hypotheses of N22c,
\[
\Delta X=0
\quad\Longleftrightarrow\quad
x_{\rm ov}=X_0
\quad\Longleftrightarrow\quad
\forall O,\ M(O)=0.
\]
The mathematical counterparts are those of N22c. M1, A2–A3.

**Dictionary.** The same weighted centre and shift moment as N22c.

**Kind.** Derived algebraically. The textbook definitions of physical linear and angular momentum are additional statements given in List B.

### N24a — THE DOCUMENT STATES NOTHING

**Textbook statement.** SILENT concerning a physical mechanism that imposes
\[
x_{\rm ov}=X_0
\]
for the supplied filter.

**Kind.** No textbook counterpart for that mechanism. In probability language the equality is a restriction on a conditional mean.

### N25a — SILENT

**Textbook statement.** SILENT concerning the list of hypotheses of this particular formal theorem.

**Kind.** The item is an inspection of the supplied theorem's assumptions. Its claim concerns the contents of that list.

### N26a — SILENT

**Textbook statement.** SILENT concerning this internal reference.

**Kind.** Document-specific location.

---

## 2.7 The general filter and moments

### N27a — AGREES IN A SPECIAL CASE

**Textbook statement.** For a finite probability space and event \(R\),
\[
P_1(o)=P_0(o\mid R^c)
=\frac{P_0(o)\mathbf1_{R^c}(o)}{1-\rho},
\qquad \rho=P_0(R),
\]
\[
m_a=\mathbb E[X_a\mid R],\qquad
\bar x_a=\mathbb E[X_a].
\]
A5.

For fixed weights,
\[
X=\frac{\sum_a\mathcal E_a x_a}{\sum_a\mathcal E_a}.
\]
M3.

**Case.** \(P_0(o)\ge0\), \(0<\rho<1\), and the amounts are fixed across options. The centres require a nonzero sum of weights.

**Kind.** Conditional probability, expectation and weighted-centre definitions. The particular \(S\) and \(M(O)\) are constructed from these objects and the exterior product.

### N27b — AGREES

**Textbook statement.**
\[
\mathbb E[X_a]
=\rho\mathbb E[X_a\mid R]
+(1-\rho)\mathbb E[X_a\mid R^c].
\]
A5.

**Dictionary.** Rearrangement gives
\[
\Delta_a=-\frac{\rho}{1-\rho}(m_a-\bar x_a).
\]

**Kind.** Derived by partitioning the sum. No independence hypothesis is required. The signed-weight extension is the same finite-sum identity.

### N27c — AGREES

**Textbook statement.** For arbitrary vectors \(D_a\) and places \(r_a\), the moment translation identity is
\[
\sum_a(r_a-O)\wedge D_a
=\sum_a(r_a-X_0)\wedge D_a
+(X_0-O)\wedge\sum_aD_a.
\]
M1 for the three-dimensional form, A3 for exterior products.

**Dictionary.**
\[
D_a=\mathcal E_a\Delta_a,\qquad r_a=\bar x_a,
\qquad W=\sum_a\mathcal E_a.
\]

N27b then gives
\[
\sum_aD_a=-kW(X_R-X_0),
\]
\[
\sum_a(r_a-X_0)\wedge D_a=-kS.
\]

Consequently,
\[
X_1-X_0=-k(X_R-X_0),
\]
\[
M(O)=-k[S+W(X_0-O)\wedge(X_R-X_0)].
\]

**Kind.** Derived from conditional means, linearity and alternation. The domain \(N\ge1\) is necessary under the specified positive weights.

There is no additional physical identification in these algebraic identities.

### N27d — AGREES

**Textbook statement.** For two weighted contributions with
\[
\mathcal E_A(\bar x_A-X_0)
=-\mathcal E_B(\bar x_B-X_0),
\]
bilinearity gives
\[
S=\mathcal E_A(\bar x_A-X_0)\wedge(m_A-m_B).
\]
A2–A3.

**Dictionary.** Same symbols. The removal condition gives \(m_A=m_B\) directly from the finite sums.

**Kind.** Derived by the two-term moment identity. With \(d\ge2\), the all-origins condition is then equivalent to \(X_R=X_0\). For \(d=1\), every exterior product of two vectors is zero.

### N27e — SILENT

**Textbook statement.** SILENT concerning this particular quantified construction of two options for every choice of unequal centres, positive amounts and \(0<\rho<1\).

The relevant textbook algebra is
\[
u\wedge v\ne0
\quad\Longleftrightarrow\quad
u,v\text{ are linearly independent}.
\]
A3.

**Kind.** The exterior-product statement is a mathematical theorem. The particular existence construction is the document's.

### N28a — AGREES

**Textbook statement.** For \(d\ge2\), define
\[
D=\sum_aD_a,\qquad
L(O)=\sum_a(r_a-O)\wedge D_a.
\]
Then
\[
\forall O,\ L(O)=0
\quad\Longleftrightarrow\quad
D=0,\quad L(O_0)=0.
\]
M1 for the vector-moment form, A3 for the general algebra.

**Dictionary.**
\[
D=-kW(X_R-X_0),\qquad L(X_0)=-kS.
\]

**Kind.** Derived from the change-of-origin identity and the existence of a vector independent of any specified nonzero vector in dimension at least two.

The zero-body and one-dimensional qualifications are exactly those of the document.

### N28b — SILENT

**Textbook statement.** SILENT concerning the specified cyclic option construction and its general counterexample.

Its ingredients have textbook counterparts,
\[
P(A\mid A\cup B)=\frac{P(A)}{P(A)+P(B)}
\]
for mutually exclusive \(A,B\), and
\[
A_{\rm signed}
=\frac12\sum_a(x_ay_{a+1}-x_{a+1}y_a).
\]
A5 and the polygon-area formula, from memory.

**Kind.** Conditional probability and a derived geometric identity.

The supplied result
\[
M(O)=-(\beta-\alpha)\sum_a\mathcal E_ap_a\wedge p_{a+1}
\]
for this constructed family is specific to the document. The wedge sum is a bivector, with the displayed area as its plane-coordinate coefficient after the factor of two.

### N28c — SILENT

**Textbook statement.** SILENT concerning the asserted existence for every \(N\ge3\), every positive set of amounts, every noncoincident collection of centres and every \(0<\rho<1\).

The mathematical ingredients include the fact that a finite union of proper affine subspaces of a real finite-dimensional vector space has empty interior. From memory, elementary linear algebra and topology.

**Kind.** Mathematical existence argument using weighted affine constraints and exterior products.

The combined existence theorem belongs to the document's particular option construction.

### N28d — THE DOCUMENT STATES NOTHING

**Textbook statement.** SILENT concerning which options are produced by the document's Collapse and Granularity.

**Kind.** The textbook conditional-probability identities impose no mechanism selecting those options.

---

## 2.8 Charge and signed baryon number

### N29a — SILENT

**Textbook statement.** SILENT concerning this heading as the identifier of the document's fifth item.

**Kind.** Document-specific naming.

### N30a — AGREES IN A SPECIAL CASE

**Textbook statement.** In an orthonormal basis, let
\[
Q=\operatorname{diag}(q_1,\ldots,q_n).
\]
Then
\[
b^\dagger Qb=\sum_jq_j|b_j|^2.
\]
For \(b^\dagger b=1\), a complete rank-one projective measurement in that basis gives
\[
P(j)=|b_j|^2,\qquad
c=e^{i\theta}e_j
\]
for a selected outcome of nonzero probability. Q1, Q3.

**Case.** A normalized input, a rank-one measurement, and a pass set representing the allowed outcomes. A restriction to passing outcomes requires its own probability normalization when conditioning.

**Kind.** Quantum measurement postulates and the definition of a diagonal expectation value.

The document also defines its quadratic expression for unnormalized vectors. Textbook physical expectation values then use
\[
\langle Q\rangle_b=\frac{b^\dagger Qb}{b^\dagger b},
\qquad b\ne0.
\]

### N30b — SILENT

**Textbook statement.** SILENT concerning the unrestricted relation
\[
\mathrm{Occurs}\subseteq\mathbb C^n\times\mathbb C^n
\]
and the particular predicates \(\mathrm{Cons5}\) and \(\mathrm{RollsOccurAt}\).

Textbook measurement theory can specify outcome maps \(M_j\) with
\[
\sum_jM_j^\dagger M_j=I,\qquad
p_j=b^\dagger M_j^\dagger M_jb
\]
for normalized \(b\). Q1.

**Kind.** Measurement postulates. The document's relation is more general than that particular prescription.

### N30c — AGREES IN A SPECIAL CASE

**Textbook statement.** For an initial state with definite total charge \(q\),
\[
Qb=qb,
\]
and measurement maps preserving that charge sector,
\[
[Q,M_j]=0,
\]
every nonzero resulting normalized state satisfies
\[
Q\frac{M_jb}{\|M_jb\|}
=q\frac{M_jb}{\|M_jb\|}.
\]
Q1, P4.

For signed baryon number, perturbative Standard Model interactions preserve \(B\). The electroweak anomaly also gives, for transitions of integer topological number \(\nu\) with three generations and the usual conditions on the other contribution,
\[
\Delta B=3\nu,\qquad
\Delta L=3\nu,\qquad
\Delta(B-L)=0.
\]
P2–P3.

**Case.** The readings describe the complete relevant system, the input has definite totals, and each allowed outcome preserves both corresponding sectors. For baryon number this restricts the comparison to the \(B\)-preserving transitions.

**Kind.** Electric-charge preservation is associated with electromagnetic symmetry and charge-sector restrictions. Perturbative baryon preservation follows from the interaction content of the renormalizable Standard Model. The anomalous selection statement is a derived quantum result.

The document does not identify `Occurs` with the complete set of textbook particle transitions, or fix the physical scope of a face. The unrestricted physical statement \(\Delta B=0\) and the textbook allowance \(\Delta B=3\nu\ne0\) are distinct wherever those domains are identified.

### N30d — AGREES

**Textbook statement.** For \(Q=\operatorname{diag}(q_j)\),
\[
(e^{i\theta}e_j)^\dagger Q(e^{i\theta}e_j)=q_j.
\]
Consequently, for an allowed index set \(J\),
\[
\forall j\in J,\ q_j=b^\dagger Qb
\quad\Longleftrightarrow\quad
\forall c\in\{e^{i\theta}e_j:j\in J\},
\ c^\dagger Qc=b^\dagger Qb.
\]
A2, Q1.

**Dictionary.** \(J=\{j:j\text{ passes},\ b_j\ne0\}\).

**Kind.** Direct evaluation of a diagonal quadratic form. The empty allowed set makes both universal statements true.

### N30e — AGREES

**Textbook statement.** For relations \(R\subseteq A\) and a function \(W\),
\[
[\forall(b,c)\in A,\ W(b)=W(c)]
\Longrightarrow
[\forall(b,c)\in R,\ W(b)=W(c)].
\]
A6, elementary quantification.

**Dictionary.** \(A=\mathrm{Occurs}\), \(R\) is the set of rolls at the specified input, and \(W(b)=b^\dagger Qb\).

Together with N30d,
\[
q_j=W(b)=q_k
\]
for every two allowed occupied faces.

**Kind.** Logical implication and the quadratic-form identity. No extra physical premise enters the inference.

### N30f — AGREES

**Textbook statement.** If
\[
b=e^{i\theta}e_j,
\]
then
\[
b^\dagger Qb=q_j.
\]
A repeated rank-one measurement of the same basis leaves the same occupied index with probability one. Q1.

**Dictionary.** The document's whole normalized input is such a vector. Every roll, when one exists, has that same occupied index.

**Kind.** Linear algebra and repeatability of the specified projective measurement.

### N30g — AGREES

**Textbook statement.** For \(q_j\ne q_k\), no single real number \(w\) can satisfy
\[
w=q_j,\qquad w=q_k.
\]
Thus
\[
q_j\ne b^\dagger Qb
\quad\lor\quad
q_k\ne b^\dagger Qb.
\]
A1, A2.

**Dictionary.** \(w=\mathrm{wtotal}(q,b)\).

**Kind.** Real equality and diagonal quadratic-form evaluation. The proof does not require a normalized input. For normalized quantum states it also distinguishes an expectation value from individual possible readings.

### N30h — AGREES

**Textbook statement.** Quadratic forms satisfy
\[
W_q(\lambda b)=|\lambda|^2W_q(b).
\]
A2, Q3.

If \(W_q(2e_j)=W_q(e_j)\), then
\[
4q_j=q_j\Longrightarrow q_j=0.
\]
If also \(W_q(e_j+e_i)=W_q(e_j)\), then
\[
q_j+q_i=q_j\Longrightarrow q_i=0.
\]

**Dictionary.** \(W_q=\mathrm{wtotal}(q,\cdot)\).

**Kind.** Homogeneity and diagonal addition. The result follows exactly under the unrestricted occurrence premise.

Textbook normalized expectation values satisfy
\[
\langle Q\rangle_{\lambda b}=\langle Q\rangle_b,\qquad\lambda\ne0.
\]
The physical reading of unnormalized inputs therefore requires separate treatment.

### N30i — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a species basis,
\[
Q_{\rm tot}=\sum_s q_s(N_s-N_{\bar s}),
\]
\[
B_{\rm tot}=\frac13\sum_{\text{quark flavours }s}
(N_s-N_{\bar s}).
\]
P1, chapters 2 and 4.

**Kind.** Additive quantum-number definitions, using the textbook assignments to particle species. The readings on the document's particular spaces are unspecified.

### N30j — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a composite quantum system,
\[
\mathcal H=\mathcal H_A\otimes\mathcal H_B,
\]
\[
Q_{\rm tot}=Q_A\otimes I_B+I_A\otimes Q_B.
\]
Q1, §2.2.

**Kind.** Definition of an additive observable on a composite system. A measurement can refer to one subsystem or to the composite system, depending on its specified maps.

### N30k — THE DOCUMENT STATES NOTHING

**Textbook statement.** For normalized \(b\), textbook measurement theory gives
\[
p_j=\|M_jb\|^2,\qquad
c_j=\frac{M_jb}{\sqrt{p_j}},\quad p_j>0,
\]
with
\[
\sum_jM_j^\dagger M_j=I.
\]
Q1.

**Kind.** Measurement postulates. These formulas have no stated identification with a future specification of the document's `Roll`.

### N30l — THE DOCUMENT STATES NOTHING

**Textbook statement.** In one common electroweak convention,
\[
\frac Qe=T_3+\frac Y2,
\]
and the signed baryon assignments are
\[
B_q=\frac13,\qquad B_{\bar q}=-\frac13,\qquad
B_{\rm lepton}=0.
\]
P1, and from memory for the hypercharge convention.

**Kind.** Representation assignments and the definition of baryon number. The mapping to the specified quotient \(G/H\) is absent from textbook physics.

### N30m — AGREES

**Textbook statement.** Borexino, Physical Review Letters **115**, 231802 (2015), arXiv:1509.01223v2, reports the search for
\[
e^-\longrightarrow\gamma+\nu
\]
with no identified signal and the quoted bounds
\[
N_{\rm signal}<379\quad(90\%\ {\rm C.L.}),
\]
\[
\tau_e>6.6\times10^{28}\ {\rm yr}
\quad(90\%\ {\rm C.L.}).
\]

**Dictionary.** The same decay channel and reported limits as N30m.

**Kind.** Experimental search and statistically inferred upper and lower bounds. The supplied efficiency \(0.264\), response model and statistical construction enter the inference.

The observation constrains this channel. It supplies a finite lower bound on the lifetime.

### N30n — AGREES

**Textbook statement.** The established experimental account contains no confirmed reaction or decay demonstrating a net change of signed baryon number:
\[
\text{no confirmed observed event with }\Delta B\ne0.
\]
P1. An example of a primary experimental search is Takenaka et al., Physical Review D **102**, 112011 (2020).

**Dictionary.** The document's signed baryon reading corresponds to \(B\) for the identified particle content.

**Kind.** Experimental status, with particle identification and signed-number assignment entering its interpretation. The document supplies a named-only report.

The absence of a confirmed observation and the theoretical selection condition of P2–P3 are separate statements.

---

## 2.9 Remaining numbered mathematics

### N31a — SILENT

**Textbook statement.** SILENT concerning the identification of the five A3 items as this particular complete definition.

**Kind.** Document-specific naming.

### N32a — AGREES IN A SPECIAL CASE

**Textbook statement.**
\[
E_{\rm tot}(t_1)=E_{\rm tot}(t_2)
\]
for a complete isolated system with time-independent underlying dynamics. M1–M2, M5.

**Case.** The energy entries are complete for that system and no net energy is transferred across its boundary.

**Dictionary.** \(E_{\rm tot}=C^2\mathcal M\).

**Kind.** Derived from the textbook dynamical premises or time-translation symmetry.

### N33a — AGREES

**Textbook statement.**
\[
\frac{dE_{\rm tot}}{dt}=0
\quad\Longrightarrow\quad
E_{\rm tot}(t_1)=E_{\rm tot}(t_2)
\]
for the complete energetically isolated system. M1–M2, M5, E4.

**Dictionary.** The document's complete closed system corresponds here to an energy-isolated system, and
\[
E_{\rm tot}(T)=C^2\mathcal M(T).
\]

**Kind.** Textbook result derived from the relevant dynamics and isolation conditions.

N33b separately records that the document has no mathematical specification of closure. The textbook thermodynamic term *closed* can also mean no matter exchange while permitting energy exchange.

### N33b — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a fixed region \(V\), a no-transfer condition for a conserved energy current \(\mathbf j_E\) is
\[
\oint_{\partial V}\mathbf j_E\cdot\mathbf n\,dA=0.
\]
A stronger pointwise boundary condition is
\[
\mathbf j_E\cdot\mathbf n=0
\quad\text{on }\partial V.
\]
E4.

**Kind.** Boundary conditions defining an energy-isolated region. The first permits compensating transfers at different boundary places.

### N33c — THE DOCUMENT STATES NOTHING

**Textbook statement.**
\[
Q_{\rm tot}=Q_A\otimes I_B+I_A\otimes Q_B.
\]
Q1.

**Kind.** Composite-system definition. The scope of the measured outcome depends on which system the measurement describes, as at N30j.

### N34a — DISAGREES

**Textbook statement.** The conjunction includes the requirements of N20a and N21b. E3–E5 instead give, in the electromagnetic setting,
\[
\mathbf F_i=q_i(\mathbf E+\mathbf v_i\times\mathbf B),
\]
\[
\frac d{dt}(\mathbf P_{\rm bodies}+\mathbf P_{\rm em})=0.
\]

**Exact difference.**
\[
\frac{d\mathbf P_{\rm bodies}}{dt}
=-\frac{d\mathbf P_{\rm em}}{dt}
\]
can be nonzero, and equal instantaneous energy amounts need not determine the forces.

**Kind.** Derived electromagnetic momentum balance and the textbook force prescription. The verdict concerns the conjunction's mathematical content.

**Deciding observation.** The mechanical recoil measurement in N21b and the direction-reversal measurement in N20a distinguish the corresponding restrictions.

### N34b — AGREES

**Textbook statement.** For diagonal readings, both of the following classes exist:
\[
b=e^{i\theta}e_j
\quad\Longrightarrow\quad
W_q(c)=W_q(b)
\]
for every allowed outcome from that occupied index, and
\[
b_jb_k\ne0,\quad q_j\ne q_k
\quad\Longrightarrow\quad
\exists c,\ W_q(c)\ne W_q(b)
\]
when both corresponding rank-one outcomes are allowed. A2, Q1.

**Dictionary.** \(W_q=\mathrm{wtotal}\).

**Kind.** Derived from diagonal quadratic forms and the specified support restrictions. The two classes establish both directions of the stated logical independence relative to those premises.

### N35a — AGREES

**Textbook statement.**
\[
R\subseteq A,\quad
\forall(b,c)\in A,\ W(c)=W(b)
\Longrightarrow
\forall(b,c)\in R,\ W(c)=W(b).
\]
A6.

**Dictionary.** Same as N30e.

**Kind.** Logical implication. The result applies to each reading in the specified conserved set.

### N35b — THE DOCUMENT STATES NOTHING

**Textbook statement.** Preservation of a total is expressed by
\[
\sum_i q_i^{\rm out}=\sum_i q_i^{\rm in}.
\]
Preservation of each constituent would require a substantially different statement, for example a specified matching \(\pi\) satisfying
\[
q_{\pi(i)}^{\rm out}=q_i^{\rm in}.
\]
P1 for additive quantum-number accounting. From memory for the general matching formulation.

**Kind.** Definition of total preservation versus a separate constituent-by-constituent requirement.

### N36a — AGREES

**Textbook statement.** The logical implication of N30e, with
\[
q_j=W_q(b)=q_k
\]
for all allowed occupied faces.

**Dictionary.** Same as N30d–N30e.

**Kind.** Derived from inclusion of relations and evaluation on unit vectors. A2, A6.

### N37a — AGREES

**Textbook statement.** For a finite exhaustive set of mutually exclusive outcomes,
\[
\sum_{o\in\Omega}P(o)=1.
\]
A5, chapter 1. In quantum measurement theory,
\[
\sum_jp_j
=b^\dagger\left(\sum_jM_j^\dagger M_j\right)b=1
\]
for normalized \(b\). Q1.

**Dictionary.** \(\mathrm{odds}(o)=P(o)\).

**Kind.** Probability normalization, or its consequence under the quantum measurement postulates.

### N37b — AGREES

**Textbook statement.**
\[
\sum_jp_j=1
\quad\not\Longrightarrow\quad
q_j=\sum_kp_kq_k
\quad\text{for every }j\text{ with }p_j>0.
\]
A5, Q1.

**Dictionary.** \(p_j=|b_j|^2\) in the normalized reading comparison.

**Kind.** Derived from the distinction between a weighted mean and its individual possible values. The stronger unnormalized result is covered by N30g.

### N38a — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a decay into specified physical particles,
\[
P_{\rm in}^{\mu}=\sum_a p_a^\mu,\qquad
p_a^\mu p_{a\mu}=m_a^2c^2,
\qquad E_a>0
\]
using signature \(+---\), for outgoing free particles. P1, chapter 3.

**Kind.** Four-momentum conservation, the relativistic energy–momentum relation and the specification of available particle states. Textbook physics supplies no mapping from these conditions to the document's standing-wave axiom.

### N39a — AGREES IN A SPECIAL CASE

**Textbook statement.**
\[
M_E=\frac1{c^2}
\left(\sum_iR_i+\sum_iK_i+\sum_kU_k\right).
\]
M1, M3, R2.

**Case.** The system admits the complete energy decomposition in N9a, with each independent interaction contribution included exactly once.

**Kind.** Definition of the energy equivalent in mass units, together with the specified energy decomposition.

### N40a — THE DOCUMENT STATES NOTHING

**Textbook statement.** For the electrostatic example,
\[
U=\frac12\int\rho V\,d^3x
=\frac{\epsilon_0}{2}\int|\mathbf E|^2\,d^3x,
\]
subject to the conditions identified at N12e. E1.

**Kind.** Derived energy representations. They do not identify a universal location for every kind of potential energy.

### N40b — AGREES

**Textbook statement.** For a partition induced by a map \(\pi:\mathcal E\to J\),
\[
\sum_{j\in J}\sum_{\pi(e)=j}E_e
=\sum_{e\in\mathcal E}E_e.
\]
A6.

**Dictionary.** Divide by \(C^2\) to obtain the document's total.

**Kind.** Derived from disjoint finite summation. The result is independent of which assignment is chosen.

### N41a — THE DOCUMENT STATES NOTHING

**Textbook statement.** Outside the excluded clock comparison, a textbook electromagnetic perturbation with localized changes of its sources and fixed incoming data has retarded dependence through
\[
t_r=t-\frac{|\mathbf x-\mathbf x'|}{c}.
\]
E5.

For a quantum subsystem \(B\), a local trace-preserving operation on \(A\) gives
\[
\rho'_B
=\operatorname{Tr}_A\left[
\sum_j(M_j\otimes I)\rho_{AB}
(M_j^\dagger\otimes I)
\right]
=\rho_B.
\]
Q1–Q2.

**Kind.** The first is derived from electromagnetic propagation with the specified boundary conditions. The second follows from composite-system mathematics and measurement completeness. A state conditioned on a particular outcome obeys a different expression.

### N41b — THE DOCUMENT STATES NOTHING

**Textbook statement.** For a direct vacuum signal over distance \(R\) between stationary endpoints in the same inertial coordinates,
\[
t_{\rm arrival}-t_{\rm emission}=\frac Rc.
\]
More generally, a causal response satisfies
\[
t_{\rm response}-t_{\rm source}\ge\frac Rc
\]
for fixed endpoints and no shorter causal route, with any additional apparatus delay counted separately. R1, E5.

**Kind.** Light propagation and causal response under the specified textbook dynamics.

### N42a — DISAGREES

**Textbook statement.** N20a is repeated. The textbook electromagnetic example has
\[
\mathbf F_i=q_i(\mathbf E+\mathbf v_i\times\mathbf B),
\]
with the retarded source expressions of E5 and independent initial data where present.

**Exact difference.**
\[
Z_+(T)=Z_-(T),\qquad
\mathbf F_+(T)-\mathbf F_-(T)
=2q_i\mathbf v_i\times\mathbf B\ne0
\]
for the energy-and-place comparison of N20a.

**Kind.** Electromagnetic interaction and evolution equations.

**Deciding observation.** The magnetic reversal measurement of N20a gives equal forces under an identical-input \(\Phi_i\) and different forces under the textbook expression.

The separate question of a detectable change at a distance is limited by the absence of the maps in N20b and N41a–N41b.

### N43a — SILENT

**Textbook statement.** SILENT concerning the document's five-item definition as one complete object.

**Kind.** Document-specific naming.

### N44a — SILENT

**Textbook statement.** The ordinary mechanics expression for work is
\[
W_\gamma=\int_\gamma\mathbf F\cdot d\mathbf r.
\]
M1.

Textbook physics is SILENT concerning the document's particular combined reference and the meaning of its unspecified path integrand.

**Kind.** Work is a textbook definition. N44a supplies no mathematical identification of its integrand with \(\mathbf F\).

### N45a — SILENT

**Textbook statement.** SILENT concerning the internal list of dependencies on the document's \(f\).

**Kind.** Document-specific classification.

---

## 2.10 Observations and the final filter summary

### N46a — AGREES

**Textbook statement.** Hofstadter and McIntyre, *Simultaneity in the Compton Effect*, Physical Review **78**, 24–28 (1950), is the stated experimental source.

The account supplied for comparison is
\[
N=89,\qquad
\Delta t_{\rm measured}\text{ consistent with coincidence within }
\pm1.5\times10^{-8}\ {\rm s}.
\]

**Dictionary.** The same recoil electron, scattered quantum and reported timing resolution.

**Kind.** Coincidence observation. The single-event scattering model associates the two registrations with a common interaction. The measured quantity is timing.

### N46b — AGREES

**Textbook statement.** Compton and Simon, Physical Review **26**, 289–299 (1925), tested the relation
\[
\tan\frac{\phi}{2}
=-\frac1{(1+\alpha)\tan\theta},
\qquad
\alpha=\frac{h}{mc\lambda},
\]
with the experiment's signed-angle conventions.

The reported account in N46b contains
\[
18\text{ of }38,\qquad
20^\circ,\qquad
7.9\pm0.7,\qquad
P_{\rm chance}=\frac1{250}.
\]

**Dictionary.** The same angles, window and directional excess.

**Kind.** Observed directional association and a statistical comparison with chance. The angle relation is derived from energy and momentum conservation for the specified Compton-scattering kinematics.

### N46c — AGREES

**Textbook statement.** Bothe and Geiger, *Die Naturwissenschaften* **13**, 440–441 (1925), reported the coincidence rate identified in the document after subtraction of accidental coincidences.

The supplied result is
\[
\frac{N_{\rm coincidences}}{N_{h\nu}}
\text{ reported as about }\frac1{11},
\]
against a reported expectation of about \(1/10\).

**Dictionary.** Same coincidence and deflection categories.

**Kind.** Experimental coincidence rate and an apparatus-dependent expected rate. The source's approximate reporting is preserved. Neither fraction is promoted to an exact measured ratio.

### N47a — AGREES

**Textbook statement.**
\[
\text{No confirmed observed transition with }\Delta B\ne0.
\]
Same experimental account as N30n, P1 and the cited proton-decay search.

**Dictionary.** The same signed baryon assignment.

**Kind.** Experimental status. The document's reference remains named only.

### N48a — SILENT

**Textbook statement.** SILENT concerning the entire collected family of overlap-filter theorems, including the cyclic counterexample and the existence theorem for arbitrary noncoincident centres.

The textbook mathematical ingredients include
\[
\bar x_a=(1-\rho)x_a^{\rm kept}+\rho m_a,
\]
\[
M(O')-M(O)
=(O-O')\wedge\sum_a\mathcal E_a\Delta_a,
\]
and
\[
\sum_a\mathcal E_a(p_{a+1}-p_a)=0
\quad\Longleftrightarrow\quad
\sum_a\mathcal E_ap_{a+1}=\sum_a\mathcal E_ap_a.
\]
A2–A5.

**Kind.** Conditional-mean identities, moment translation and finite addition. The combined filter results are specific to the document.

N25a inspects the hypotheses of the two-body theorem. Its inspection does not extend to all the hypotheses of the subsequent general constructions.

---

# 3. List A — Mathematics having no textbook physics counterpart

This list distinguishes the absence of a physical counterpart from the availability of mathematical tools capable of treating the expression.

| Items | Mathematics without the corresponding textbook physical statement |
|---|---|
| O2 | The identification of the complete physical Geometry with \(E\times G/H\) for the supplied \(H=\langle h_1,h_2\rangle\), including the functions and readings particular to this construction. |
| O6 | A frame defined by connectedness and \(\int_\gamma\mathbf F\cdot d\mathbf r=0\) along every internal path. |
| O9 | The particular global \(T\) whose physical identification is missing. A real coordinate itself has an ordinary counterpart. |
| O13 | The unrestricted amount-to-holding-acceleration map \(\Lambda(p):\mathbb R\to\operatorname{Hom}(\mathbb R^3,\mathbb R)\) with the document's specified physical reading. |
| O15–O16 | The unspecified charge and baryon readings on the document's own internal spaces and its particular face and occurrence structure. |
| N1a, N1b, N7a, N31a, N34a, N43a | The five-item conjunction as a single physical axiom with precisely these contents. |
| N3a, N4c, N12c, N15a, N17a–N18a | The specific physical conversion and universal platform reading are outside this run's physical comparison. Their scalar and inverse-map algebra has textbook counterparts. |
| N4a, N32a | Constancy for an arrangement whose mathematical boundary and exchange conditions have not been specified. Textbook physics has the corresponding complete isolated-system result. |
| N4b | Arbitrary functions for every entry except one constitute a complete algebraic parameterization of the sum constraint. Textbook physics supplies additional dynamics in individual systems. There is no general physical freedom to prescribe all those functions independently. |
| N9a, N39a | The universal enumeration of all energy by the listed finite entry types, independently of the interaction and independent radiation content of a physical system. |
| N10c | The particular scaling \(2G/c^4\) applied to these three energy entries has an ordinary distributive identity. No additional conserved quantity follows from that identity in the textbook comparison. |
| N11d | Every real \(y\) is reachable by an arbitrary mathematical energy family. Textbook physical systems have specified energy spectra and permitted states. |
| N12a, N40b | The unrestricted assignment of arbitrary shares, including signed shares, to arbitrary pieces as a physical description of where energy resides. The total-sum invariance itself is ordinary mathematics. |
| N17g | A completely unrestricted inverse problem for the physical amount carried by \(\Lambda\), without a specified response function. The injectivity result itself is standard. |
| N20a, N42a | Universal determination of every force from simultaneous places and energy amounts alone. Particular instantaneous potential models have that form. There is no universal textbook restriction to those arguments. |
| N20c | The two-jump identity has an ordinary exact counterpart. Its use as a universal physical description of transfer between separated places would additionally require the absence of every intermediary contribution. |
| N21b | A universal zero sum of the indexed material forces at every moment, including situations in which other momentum contributions change. |
| N21f | The interval result is ordinary calculus. The physical identification of the allowed moments with the document's possible discrete or continuous time is missing. |
| N22a–N23a | The prescribed two-body overlap filter as a physical mechanism and its identification of centre preservation and the shift moment with the two kinds of momentum. |
| N24a | A physical mechanism selecting \(x_{\rm ov}=X_0\). |
| N25a–N26a | The premise inspection and internal reference of this particular theorem. |
| N27a–N27d | The specified removal of options, fixed amounts across options, and the interpretation of the resulting exterior-product moment as a physical conservation mechanism. |
| N27e | The two-option existence construction with \(X_R=X_0\) and \(S\ne0\) for arbitrary unequal centres. |
| N28a | The exact criterion \(X_R=X_0,\ S=0\) as a filter condition for preserving physical momentum. Its moment algebra is standard. |
| N28b | The cyclic family with \(\beta=\alpha^N/[\alpha^N+(1-\alpha)^N]\) and the supplied nonzero moment. |
| N28c | The general existence result for every permitted set of amounts and noncoincident centres. |
| N28d | Selection of the realizable members of those families by the document's Collapse and Granularity. |
| N30a–N30b | `Roll`, `Occurs`, `Cons5`, `RollsOccurAt` as the supplied unrestricted physical relations. |
| N30c | Preservation of the document's unnormalized quadratic totals in every occurrence, with the unspecified scope of the faces and without an identified dynamics for the occurrence relation. |
| N30d–N30g | The physical role assigned to the face condition and the support restrictions. Their implications as diagonal quadratic-form mathematics have counterparts. |
| N30h | Occurrence of every roll at every unnormalized input as a physical premise. Textbook normalized states identify nonzero scalar multiples representing the same ray. |
| N34b–N37b | The specified logical relationship between the document's dice premises, conserved readings and occurrence relation. The logical implications and counterexamples use familiar mathematics. |
| N38a | The identification of every energy entry with a permitted wave of the document's standing-wave construction. |
| N41a–N41b | The particular combination of a change of the document's objects at the same \(T\) and the as-yet-unspecified registration formula. |
| N44a–N45a | The unspecified path integrand and the internal classification of dependencies on \(f\). |
| N48a | The collection of overlap results as a proposed route from the document's objects to momentum. |

The heading-only entries N5a, N8a, N13a, N16a and N29a are internal identifiers. They introduce no additional physical mathematics.

**Important distinction for List A.** N4b, N12a, N17g, N20c and N21f have complete textbook mathematical counterparts. Their presence in this list records the separate physical interpretation or missing physical identification.

---

# 4. List B — Textbook mathematics absent from the document

## B1. Total conservation and conservation place by place

For a quantity \(A\) with density \(\rho_A\), current \(\mathbf j_A\) and source \(s_A\), textbook continuum accounting uses
\[
\frac{\partial\rho_A}{\partial t}
+\nabla\cdot\mathbf j_A=s_A.
\]

For a fixed region \(V\),
\[
\frac d{dt}\int_V\rho_A\,d^3x
=-\oint_{\partial V}\mathbf j_A\cdot\mathbf n\,dA
+\int_Vs_A\,d^3x.
\]

For \(s_A=0\), the change inside a region equals the negative of the net outward transfer rate through its boundary.

For all space, with the boundary term vanishing,
\[
\frac d{dt}\int_{\mathbb R^3}\rho_A\,d^3x=0.
\]

E3–E4, and M5 for the symmetry origin in theories admitting the corresponding action.

The document supplies total constraints and the product condition of item 3. It does not supply the above general density-current equations.

In particular,
\[
\frac d{dt}\int_{\mathbb R^3}\rho_A\,d^3x=0
\]
alone does not determine either \(\rho_A(\mathbf x,t)\) or \(\mathbf j_A(\mathbf x,t)\).

## B2. Energy — total statement

For a Lagrangian \(L(q,\dot q,t)\), define
\[
p_i=\frac{\partial L}{\partial\dot q_i},
\qquad
E_L=\sum_i\dot q_ip_i-L.
\]

Along solutions of
\[
\frac d{dt}\frac{\partial L}{\partial\dot q_i}
=\frac{\partial L}{\partial q_i},
\]
one obtains
\[
\frac{dE_L}{dt}=-\frac{\partial L}{\partial t}.
\]

Hence
\[
\frac{\partial L}{\partial t}=0
\quad\Longrightarrow\quad
\frac{dE_L}{dt}=0.
\]

M2, M5.

**Kind.** Derived from the variational dynamics and time-translation symmetry. This identifies the textbook derivation of its own statement.

## B3. Energy — place-by-place statement

In vacuum electrodynamics with charged matter,
\[
u_{\rm em}
=\frac{\epsilon_0}{2}|\mathbf E|^2
+\frac1{2\mu_0}|\mathbf B|^2,
\]
\[
\mathbf S_{\rm em}=\frac1{\mu_0}\mathbf E\times\mathbf B.
\]

The energy equation is
\[
\frac{\partial u_{\rm em}}{\partial t}
+\nabla\cdot\mathbf S_{\rm em}
=-\mathbf J\cdot\mathbf E.
\]

The matter contribution satisfies the complementary equation,
\[
\frac{\partial u_{\rm matter}}{\partial t}
+\nabla\cdot\mathbf j_{\rm matter}
=\mathbf J\cdot\mathbf E,
\]
when the displayed exchange is the only one present.

Adding gives
\[
\frac{\partial(u_{\rm matter}+u_{\rm em})}{\partial t}
+\nabla\cdot(\mathbf j_{\rm matter}+\mathbf S_{\rm em})=0.
\]

E4, §8.1.

**Kind.** Derived from electromagnetic evolution, the work on charged matter and the corresponding matter dynamics.

## B4. Momentum — total statement

For a translation-invariant particle Lagrangian,
\[
L(\mathbf x_i+\mathbf a,\dot{\mathbf x}_i,t)
=L(\mathbf x_i,\dot{\mathbf x}_i,t),
\]
one obtains
\[
\frac d{dt}\sum_i
\frac{\partial L}{\partial\dot{\mathbf x}_i}=0.
\]

M2, M5.

The textbook electromagnetic momentum is
\[
\mathbf P_{\rm em}
=\epsilon_0\int\mathbf E\times\mathbf B\,d^3x
=\frac1{c^2}\int\mathbf S_{\rm em}\,d^3x.
\]

Thus for the isolated composite system,
\[
\frac d{dt}
\left(\sum_i\mathbf p_i+\mathbf P_{\rm em}\right)=0.
\]

E4, §8.2.

**Kind.** Spatial-translation symmetry and the electromagnetic momentum balance.

## B5. Momentum — place-by-place statement

Define
\[
\mathbf g_{\rm em}=\epsilon_0\mathbf E\times\mathbf B
\]
and
\[
\sigma_{ij}
=\epsilon_0\left(E_iE_j-\frac12\delta_{ij}|\mathbf E|^2\right)
+\frac1{\mu_0}
\left(B_iB_j-\frac12\delta_{ij}|\mathbf B|^2\right).
\]

The electromagnetic force density on matter is
\[
\mathbf f_{\rm matter}=\rho\mathbf E+\mathbf J\times\mathbf B.
\]

The textbook equation is
\[
f_{{\rm matter},i}
=\sum_j\partial_j\sigma_{ij}
-\partial_tg_{{\rm em},i}.
\]

E4, §8.2.

For a complete system, writing \(\Pi_{ij}\) for the total momentum-transfer tensor with the corresponding sign convention,
\[
\partial_tg_i+\sum_j\partial_j\Pi_{ij}=0.
\]

This supplies a place-by-place account of momentum exchange even when the sum of material forces is nonzero.

## B6. Electric charge — total and place by place

The textbook statements are
\[
Q(t)=\int_{\mathbb R^3}\rho(\mathbf x,t)\,d^3x,
\]
\[
\partial_t\rho+\nabla\cdot\mathbf J=0.
\]

For a fixed region,
\[
\frac{dQ_V}{dt}
=-\oint_{\partial V}\mathbf J\cdot\mathbf n\,dA.
\]

E3.

The electromagnetic equations include
\[
\nabla\times\mathbf B
=\mu_0\mathbf J+\mu_0\epsilon_0\partial_t\mathbf E,
\]
\[
\nabla\cdot\mathbf E=\frac{\rho}{\epsilon_0}.
\]

Taking a divergence of the first gives
\[
0=\mu_0\nabla\cdot\mathbf J
+\mu_0\partial_t\rho,
\]
and therefore the continuity equation.

The symmetry formulation associates electric charge with phase transformations of charged matter. P1, M5.

**Kind.** Derived consistency condition of the electromagnetic equations, and a symmetry result in the corresponding action formulation.

## B7. Baryon number — total and place by place

The signed assignment is
\[
B=\frac13(N_q-N_{\bar q}),
\]
where the sum runs over the quark species and internal states included in the system.

In the textbook perturbative domain,
\[
\partial_\mu j_B^\mu=0,\qquad
B(t)=\int j_B^0\,d^3x
\]
in units with \(c=1\).

The corresponding global transformation of quark amplitudes is
\[
q_s\mapsto e^{i\alpha/3}q_s.
\]

At the quantum level, the electroweak anomaly gives an additional contribution. In a common convention, and displaying the \(SU(2)\) contribution,
\[
\partial_\mu j_B^\mu
=N_g\frac{g^2}{32\pi^2}
W^a_{\mu\nu}\widetilde W^{a\mu\nu}
+\text{the hypercharge contribution}.
\]

For the specified transitions with integer changes \(\nu\) and no integrated hypercharge contribution,
\[
\Delta B=N_g\nu,\qquad
\Delta L=N_g\nu.
\]

With \(N_g=3\),
\[
\Delta B=\Delta L=3\nu.
\]

P1–P3.

**Kind.** Baryon preservation in the perturbative interactions follows from their particle content and accidental phase symmetry. The anomalous selection statement is derived from the quantum treatment of that symmetry.

The document contains the conserved reading in N30c. It contains neither of these place-by-place textbook equations.

## B8. Changes at separated places

Textbook mechanics contains several mathematically distinct cases.

### Instantaneous particle potential

For
\[
U=U(\mathbf x_1(t),\ldots,\mathbf x_N(t)),
\]
one has
\[
\mathbf F_i(t)=-\nabla_iU.
\]

For the Newtonian gravitational potential,
\[
\mathbf F_i(t)
=-\sum_{j\ne i}
Gm_im_j
\frac{\mathbf x_i(t)-\mathbf x_j(t)}
{|\mathbf x_i(t)-\mathbf x_j(t)|^3}.
\]

This is simultaneous dependence on particle positions in the model's time coordinate. M1.

### Retarded electromagnetic response

For the outgoing electromagnetic solution,
\[
t_r=t-\frac{R}{c},
\]
with the source integrals given at N20a. E5.

A change in a localized source, with unchanged independent incoming data, cannot change the corresponding distant electromagnetic observables before its causal arrival.

### Equal-time specification of a complete state

A differential evolution can have the form
\[
\frac{dZ}{dt}=\mathcal F(Z(t))
\]
while its disturbances propagate at finite speed.

For example,
\[
\partial_t^2u-c^2\nabla^2u=0
\]
can be written
\[
\partial_tu=v,\qquad
\partial_tv=c^2\nabla^2u.
\]

Both right sides use data at the current time. The solution has finite propagation speed. From memory, the standard wave equation and its domain-of-dependence theorem.

This distinction matters for N20a. Equal-time dependence of a sufficiently complete state and instantaneous influence between separated bodies are different mathematical conditions.

## B9. Intermediate storage during transfer

The two-jump model of N20c has the textbook extension
\[
Y_{\rm tot}(T)
=Y_A(T)+Y_B(T)+Y_{\rm transit}(T).
\]

For a transfer \(d\) departing at \(T_1\) and arriving at \(T_2>T_1\),
\[
Y_A(T)=Y_A^0-d[T\ge T_1],
\]
\[
Y_B(T)=Y_B^0+d[T\ge T_2],
\]
\[
Y_{\rm transit}(T)
=d\big([T\ge T_1]-[T\ge T_2]\big).
\]

Then
\[
Y_{\rm tot}(T)=Y_A^0+Y_B^0
\]
at every \(T\).

This is an exact bookkeeping identity. Textbook radiation provides a physical instance of intermediate energy and momentum storage. E4.

The document's N20c has exactly two changing contributions.

## B10. Potential energies included in textbook systems

| Interaction or description | Textbook mathematics | Domain and origin |
|---|---|---|
| Newtonian gravitational interaction | \(\displaystyle U=-G\sum_{i<j}\frac{m_im_j}{r_{ij}}\) | Newtonian pair interaction, zero at infinite separation. M1. |
| Electrostatic pair interaction | \(\displaystyle U=\frac1{4\pi\epsilon_0}\sum_{i<j}\frac{q_iq_j}{r_{ij}}\) | Static point charges, self-contributions excluded. E1. |
| Continuous electrostatic distribution | \(\displaystyle U=\frac12\int\rho V\,d^3x\) | Finite work of assembly with specified boundary behaviour. E1. |
| Electrostatic energy density | \(\displaystyle u_E=\frac{\epsilon_0}{2}|\mathbf E|^2\) | Equivalent integrated representation under the corresponding conditions. E1. |
| Magnetic energy density in vacuum | \(\displaystyle u_B=\frac1{2\mu_0}|\mathbf B|^2\) | Electromagnetic energy accounting. E4. |
| Ideal linear spring | \(\displaystyle U=\frac12k(\ell-\ell_0)^2\) | Exact within the linear-force model. M4. |
| General conservative interaction | \(\displaystyle U(\mathbf x)-U(\mathbf x_0)=-\int_{\mathbf x_0}^{\mathbf x}\mathbf F\cdot d\mathbf r\) | Path independence on the applicable domain. M1. |
| Permanent electric dipole | \(\displaystyle U=-\mathbf p\cdot\mathbf E\) | Prescribed external configuration and permanent ideal dipole. E1, from memory for the dipole subsection. |
| Permanent magnetic dipole | \(\displaystyle U=-\boldsymbol\mu\cdot\mathbf B\) | Prescribed external configuration and permanent ideal dipole. E2. |
| Many-body interactions | \(\displaystyle U=\sum_iU_i+\sum_{i<j}U_{ij}+\sum_{i<j<k}U_{ijk}+\cdots\) | Specified many-body Hamiltonian. From memory. |
| Binding deficit | \(\displaystyle E_{\rm bound}-\sum_i m_ic^2=-B\) | Bound system in its centre-of-momentum frame, relative to separated constituents. P1. |

These expressions are alternatives or components according to the physical system.

For example, adding the electrostatic pair interaction energy to the complete integral representing that same interaction would count the interaction twice.

Likewise, the binding deficit can already include kinetic and potential contributions:
\[
-B=K_{\rm internal}+U_{\rm internal}
\]
in a model with precisely those internal contributions.

N9c and N9d leave the corresponding entry selection and numerical functions open.

## B11. The freedom to change an energy reference

In a fixed mechanical system,
\[
U'(\mathbf x)=U(\mathbf x)+K
\]
for constant \(K\) gives
\[
-\nabla U'=-\nabla U.
\]

Consequently,
\[
E'_{\rm tot}=E_{\rm tot}+K,
\qquad
\frac{dE'_{\rm tot}}{dt}=\frac{dE_{\rm tot}}{dt}.
\]

M1, M4.

A binding energy defined by a difference remains invariant under a common shift,
\[
(E_{\rm separated}+K)-(E_{\rm bound}+K)
=E_{\rm separated}-E_{\rm bound}.
\]

The document fixes the negative sign of a binding entry. It does not specify a general reference convention for each potential.

## B12. Energy and momentum at arbitrary speed

For a free massive particle,
\[
\gamma=\frac1{\sqrt{1-v^2/c^2}},
\]
\[
E=\gamma mc^2,\qquad
\mathbf p=\gamma m\mathbf v,
\]
\[
E^2=c^2|\mathbf p|^2+m^2c^4,
\]
\[
K=(\gamma-1)mc^2,
\qquad
\mathbf p=\frac{E}{c^2}\mathbf v.
\]

For a massless free particle of positive energy,
\[
E=c|\mathbf p|.
\]

M3, P1.

For a collection with complete total energy and momentum,
\[
M_{\rm inv}^2c^4
=E_{\rm tot}^2-c^2|\mathbf P_{\rm tot}|^2.
\]

Therefore,
\[
M_{\rm inv}=\frac{E_{\rm tot}}{c^2}
\]
for positive energy exactly in the centre-of-momentum frame, where \(\mathbf P_{\rm tot}=0\).

The energy equivalent \(E_{\rm tot}/c^2\) itself is defined in any chosen frame.

For comparison, the exact limits are
\[
\lim_{v/c\to0}\frac{K}{\frac12mv^2}=1,
\qquad
\lim_{v/c\to0}\frac{|\mathbf p|}{mv}=1
\]
for positive \(m\) and nonzero speeds approaching zero.

The document's N11a defines an energy equivalent. O14 does not fix the momentum functions by these equations.

## B13. Momentum derived from an energy-dependent Lagrangian

Textbook canonical momentum is
\[
p_i^{\rm can}=\frac{\partial L}{\partial\dot q_i}.
\]

For a charged particle with
\[
L=-mc^2\sqrt{1-v^2/c^2}
+q\mathbf v\cdot\mathbf A-qV,
\]
one obtains
\[
\mathbf p^{\rm can}=\gamma m\mathbf v+q\mathbf A.
\]

The mechanical momentum is
\[
\mathbf p^{\rm mech}=\gamma m\mathbf v.
\]

M2–M3, and from memory for the charged-particle Lagrangian.

A sum of momenta must identify which of these quantities it uses. O14 leaves that identification open.

## B14. Centre of energy and linear momentum

For an isolated system with a complete energy density \(u\), define
\[
E=\int u\,d^3x,\qquad
\mathbf X_E=\frac1E\int\mathbf x\,u\,d^3x.
\]

Using local energy conservation and vanishing boundary contributions,
\[
\frac d{dt}(E\mathbf X_E)=\int\mathbf j_E\,d^3x.
\]

Where the total energy current and momentum density satisfy
\[
\mathbf j_E=c^2\mathbf g,
\]
one obtains
\[
\frac d{dt}(E\mathbf X_E)=c^2\mathbf P.
\]

For constant \(E\),
\[
\dot{\mathbf X}_E=\frac{c^2\mathbf P}{E}.
\]

M3, E4, and from memory for the general centre-of-energy theorem.

This is a dynamical relation involving a time derivative and complete energy and momentum densities.

N22c and N27c establish conditions for an instantaneous weighted centre to have zero jump. They do not state this velocity equation.

## B15. Angular momentum

The orbital angular momentum of material particles about \(O\) is
\[
\mathbf L_O=\sum_i(\mathbf x_i-O)\times\mathbf p_i.
\]

For a complete physical system additional contributions can include intrinsic angular momentum and electromagnetic momentum,
\[
\mathbf J_O=
\sum_i(\mathbf x_i-O)\times\mathbf p_i
+\sum_i\mathbf S_i
+\int(\mathbf x-O)\times\mathbf g_{\rm em}\,d^3x.
\]

M1, E4, P1.

With the relevant rotational symmetry,
\[
\frac{d\mathbf J_O}{dt}=0
\]
for an isolated system.

The document's shift moment is
\[
M(O)=\sum_a\mathcal E_a(\bar x_a-O)\wedge\Delta_a.
\]

Its dimensions are
\[
[M]=[\text{energy}][\text{length}]^2.
\]

The physical orbital angular momentum has dimensions
\[
[L]=[\text{energy}][\text{time}].
\]

Their mathematical change-of-origin identities correspond exactly. An identification between the two physical quantities requires an additional relation between the shifts and momenta. N22d records the related missing dynamics.

## B16. Conservation through time evolution in quantum mechanics

For a normalized state satisfying
\[
i\hbar\frac{d}{dt}|\psi\rangle=H|\psi\rangle,
\]
and a Hermitian linear map \(Q\),
\[
\frac d{dt}\langle Q\rangle
=\frac{i}{\hbar}\langle[H,Q]\rangle
+\left\langle\frac{\partial Q}{\partial t}\right\rangle.
\]

Q4, chapter 2.

Thus
\[
[H,Q]=0,\qquad \partial_tQ=0
\]
imply
\[
\frac d{dt}\langle Q\rangle=0.
\]

With \(Q=H\),
\[
\frac d{dt}\langle H\rangle
=\left\langle\frac{\partial H}{\partial t}\right\rangle.
\]

**Kind.** Derived from quantum time evolution and the expectation-value definition.

The document uses an occurrence relation and a per-outcome equality. It does not state this time-evolution equation.

## B17. Conservation of individual quantum outcomes and conservation of a mean

For normalized \(b\), consider a measurement with maps \(M_j\). The probability and normalized output are
\[
p_j=b^\dagger M_j^\dagger M_jb,
\qquad
c_j=\frac{M_jb}{\sqrt{p_j}}.
\]

The outcome-averaged reading is
\[
\sum_jp_jc_j^\dagger Qc_j
=b^\dagger\left(\sum_jM_j^\dagger QM_j\right)b.
\]

Therefore average preservation for every input is equivalent to
\[
\sum_jM_j^\dagger QM_j=Q
\]
for Hermitian \(Q\).

Individual-outcome preservation requires
\[
c_j^\dagger Qc_j=b^\dagger Qb
\]
for every nonzero-probability outcome of the specified input.

Q1–Q2.

The latter condition implies the former at that input. The converse does not generally hold.

These are distinct mathematical statements. N30c adopts the individual-occurrence form for its conserved readings.

## B18. Degenerate readings

A textbook projective measurement can have projectors \(P_\lambda\) of rank greater than one:
\[
Q=\sum_\lambda\lambda P_\lambda,
\]
\[
P_\lambda P_\mu=\delta_{\lambda\mu}P_\lambda,
\qquad\sum_\lambda P_\lambda=I.
\]

The outcome state may then be
\[
c_\lambda=\frac{P_\lambda b}{\|P_\lambda b\|}.
\]

Q1, §2.2.5.

Such an outcome can have several occupied basis components while having one definite reading,
\[
Qc_\lambda=\lambda c_\lambda.
\]

The whole-share requirement of N30a describes a more particular outcome representation.

## B19. Signed weights and allowed probabilities

Textbook probabilities satisfy
\[
0\le P(o)\le1,\qquad
\sum_oP(o)=1.
\]

Conditional probabilities satisfy
\[
0\le g(o)\le1.
\]

A5.

The real-valued finite-sum hypotheses of N22a and N27a do not, as printed, impose every one of these inequalities. Their algebra remains meaningful on the broader domain specified there.

## B20. Continuous histories and nonfinite option sets

For a general probability measure \(P\) and an event \(R\) satisfying \(0<P(R)<1\),
\[
\mathbb E[X\mid R]
=\frac{\int_R X\,dP}{P(R)}.
\]

For a nonnegative pass function \(g\) with
\[
0<\int g\,dP<\infty,
\]
the updated measure is
\[
P_1(A)=\frac{\int_Ag\,dP}{\int g\,dP}.
\]

A4–A5.

For vector-valued positions, the corresponding expectation requires the applicable integrability condition, for example
\[
\int\|X\|\,dP<\infty.
\]

N11b–N12b supply a continuum treatment of energy entries. The printed filter mathematics of N22a and N27a is finite.

There is no path amplitude, step table or backward-time step among the mathematical objects of this document. Consequently there is no additional comparison of those constructions in this run.

---

# 5. List C — Exact contradictions

## C1. Dependence of force on places and energy amounts alone

**Items:** N20a, N42a, and the conjunctions N1b and N34a.

The document requires
\[
F_i(T)=\Phi_i(Z(T)).
\]

Therefore,
\[
Z_+(T)=Z_-(T)
\quad\Longrightarrow\quad
F_i^{(+)}(T)-F_i^{(-)}(T)=0.
\]

Textbook electrodynamics admits
\[
\mathbf B_+=\mathbf B,\qquad
\mathbf B_-=-\mathbf B,
\]
with
\[
u_+=u_-,
\]
and the same positions, velocities and electric configuration.

Its prediction is
\[
\boxed{
\mathbf F_i^{(+)}-\mathbf F_i^{(-)}
=2q_i\mathbf v_i\times\mathbf B.
}
\]

For
\[
q_i\ne0,\qquad\mathbf v_i\times\mathbf B\ne0,
\]
the difference is nonzero.

**Observation.** Magnetic reversal with equal energy density and a fixed incoming charged-particle velocity.

**Scope.** The contradiction is with the restriction to equal places and energy amounts as sufficient input. N20b leaves open the detailed specification of the arrangement.

## C2. The zero sum of material forces

**Items:** N21b, N1b and N34a.

The document requires
\[
\boxed{\sum_i\mathbf F_i=0.}
\]

Textbook electrodynamics gives, for the complete isolated system with vanishing outer boundary contribution,
\[
\boxed{
\sum_i\mathbf F_i
=-\frac d{dt}
\left(\epsilon_0\int\mathbf E\times\mathbf B\,d^3x\right).
}
\]

The statements give different predictions whenever
\[
\frac{d\mathbf P_{\rm em}}{dt}\ne0
\]
and the indexed momenta are those of the material bodies.

**Observation.** Absorption or reflection of a pulse by a freely moving material body. Measure the material recoil and the change in electromagnetic momentum.

For complete absorption of an otherwise isolated unidirectional pulse,
\[
\Delta\mathbf P_{\rm bodies}=
\begin{cases}
0,&\text{N21b with N21c for the material bodies},\\[2mm]
(E_{\rm pulse}/c)\hat{\mathbf n},&\text{textbook electrodynamics}.
\end{cases}
\]

**Scope.** If the indexed momentum includes the changing electromagnetic contribution, the object being summed is different. O14 does not complete that identification.

## C3. Universal preservation of signed baryon number

**Item:** N30c.

The document's conserved reading gives
\[
\Delta B=0
\]
for every occurrence in its specified domain.

The textbook electroweak selection condition includes
\[
\boxed{\Delta B=3\nu,\qquad \nu\in\mathbb Z.}
\]

For \(\nu\ne0\),
\[
3\nu\ne0.
\]

**Observation.** A confirmed transition with identified complete initial and final particle content and
\[
\Delta B=3\nu\ne0
\]
would distinguish universal preservation from the corresponding textbook allowance.

The textbook selection condition specifies the allowed change. It does not by itself give an observable event rate.

**Scope.** This is a conditional physical contradiction. N30j–N30l leave the occurrence domain and the reading assignment unspecified. The item-level verdict therefore records the exact common sector where the statements agree.

## C4. What does not constitute a contradiction

Several exact differences in scope do not constitute incompatible equations on the supplied mathematics.

- **N4b:** Free algebraic redistribution of a fixed total does not assert that every redistribution is a physical trajectory.
- **N11d:** Mathematical families realizing negative \(\mathcal M\) do not assert that every family is physically realizable.
- **N12a:** Invariance of the total under partition does not assert uniqueness or absence of physical places for energy.
- **N17g:** Lack of a specified inverse does not assert that every possible \(\Lambda\) describes a physical measurement.
- **N20c:** The two-term jump identity is exact. An account with an intermediary contribution contains another term.
- **N21c:** Everywhere differentiable momentum functions form a definite class. Textbook impulse descriptions extend beyond it.
- **N22c–N28c:** The shift moment and physical angular momentum have different definitions. The document supplies no equation equating their numerical values.
- **N30g:** Quantities with unequal possible readings need not equal their expectation in every outcome.
- **N30h:** The quadratic-form result is exact on unnormalized inputs. The corresponding textbook physical expectation divides by the norm squared.
- **N46a–N46c:** Coincidence registrations and separate calorimetric measurements are distinct experimental quantities.

No additional unconditional contradiction follows from those items.

---

# 6. List D — Textbook mathematics used without explicit textbook attribution

This list identifies mathematical content shared with textbook treatments. Shared content establishes correspondence. It does not establish that the writer obtained the mathematics from a particular book.

## D1. Physical definitions and constructions

| Items | Shared textbook mathematics | Kind and origin |
|---|---|---|
| O1 | \(E=\mathbb R\times\mathbb R^3\), \(s=ct\) | Coordinate representations, R1 and M3 |
| O2 | \(SU(2)\times SU(3)\times U(1)\) | Familiar particle-physics symmetry factors, P1. The complete quotient construction remains distinct. |
| O3, N19a | Bodies indexed by \(1,\ldots,N\) | Conventional particle-system description, M1 |
| O4, N9a | \(E_{\rm tot}=\sum_iR_i+\sum_iK_i+\sum_kU_k\) | Particle energy accounting in applicable potential models, M1 and M3 |
| O5, O12, N2a, N11a, N11b, N39a | \(M_E=E_{\rm tot}/c^2\) | Energy equivalent in mass units, R2 and M3 |
| N9a | \(\Delta E_{\rm binding}=-B,\ B>0\) | Binding-energy convention using separated constituents, P1 |
| O6 | \(\int_\gamma\mathbf F\cdot d\mathbf r\) | Work integral, M1. The frame definition is additional. |
| O14, N19a | \(\mathbf P=\sum_i\mathbf p_i\) | Definition of total particle momentum, M1 |
| O14 | \(\mathbf p=E\mathbf v/c^2\) for a free particle | Relativistic momentum relation, M3. The supplied history sum is separately labelled UNTRACED. |
| N21d–N21e | \(\dot{\mathbf P}=\sum_i\mathbf F_i\) | Summed particle dynamics, M1 |
| N21g | Differentiation under common translation | Translation-invariance argument, M1–M2 |
| O15, N30a | \(\sum_jq_j|b_j|^2=b^\dagger Qb\) | Diagonal quadratic form and its normalized expectation, Q1 and Q3 |
| O17, N22a, N27a | \(X=\sum_aE_ax_a/\sum_aE_a\) | Energy-weighted centre, M3 |
| N22a, N27a | \(P_1=P_0g/\sum P_0g\) | Conditional reweighting, A5 |
| N37a | \(\sum_oP(o)=1\) | Probability normalization, A5 |
| N6a, N30c | Signed additive electric and baryon readings | Additive quantum-number definitions, P1 |

N21c already identifies its physical import. N21g also expressly identifies the physical step from the derivative to a force. Those attributions are therefore present in the supplied mathematics.

N46b expressly labels the scattering-angle prediction as an import. The experimental account is separately identified.

## D2. Mathematical definitions and theorems

| Items | Shared textbook mathematics |
|---|---|
| N4b, N9b, N10a–N10d, N11c | Finite-set summation, cardinality, distributivity and empty sums |
| N11d | Positivity of \(1/C^2\) for \(C\ne0\) and surjectivity of nonzero scalar multiplication |
| N12a, N40b | Exchange of finite sums and partitions of unity |
| N11b, N12b | Finite signed measures and countable additivity |
| N14b | Chain rule under time reparametrization |
| N15a–N15c | Scalar linear maps, injectivity and division by a nonzero scalar |
| N17a–N17f, N18a | Constant functions, preimages, zero products and division |
| N17g | Injectivity characterized by the cardinality of preimages |
| N20c | Indicator functions and cancellation of equal jumps |
| N21d–N21f | Differentiation of finite sums, the mean value theorem and connectedness of intervals |
| N21g | Directional differentiation and decomposition of a linear map over coordinate directions |
| N22a–N22b, N27a–N27b | Product distributions, conditional means and partition of expectation |
| N22c, N23a, N27c–N28a | Alternating bilinear products and translation of a moment between origins |
| N27e | Linear independence characterized by a nonzero exterior product |
| N28b | Product probabilities, cyclic indexing, conditional reweighting and the polygon-area identity |
| N28c | Weighted affine constraints and the fact that finitely many proper affine subspaces cannot cover an open set |
| N30a, N30d–N30h | Diagonal quadratic forms, normalization, support, homogeneity and evaluation on coordinate vectors |
| N34b–N37b | Logical implication, the distinction between universal preservation and existence of a preserving outcome, and the distinction between a mean and possible values |
| N48a | The weighted-sum and moment identities collected in the preceding items |

These mathematical ingredients are standard results of A1–A6. Their use introduces no additional physical prediction by itself.

## D3. Physical premises whose provenance remains separate from textbook correspondence

The following statements are not established as textbook imports merely by the presence of familiar mathematical notation.

\[
f(T,x)m(T,x)=\mathcal M
\]

\[
F_i(T)=\Phi_i(Z(T))
\]

\[
\forall T,\quad\sum_iF_i(T)=0
\]
with the document's unrestricted physical scope,

\[
X_R=X_0,\qquad S=0
\]
as conditions selected by a physical filter,

and
\[
\mathrm{Occurs}(b,c)
\Longrightarrow
\sum_jq_j|c_j|^2=\sum_jq_j|b_j|^2
\]
for every reading in the specified conserved set.

Their respective statuses remain those identified in the premise register. The textbook comparisons supply no derivation of these particular physical premises.

---

# 7. Register of physical dependencies and missing identifications

This final register records which physical statements the comparisons depend on and which mathematical identifications remain absent. It introduces no additional premise into the document.

| Result or issue | Physical dependency | Status in this comparison |
|---|---|---|
| N4a, N32a, N33a | Energy constancy | Document axiom. Textbook comparison uses isolation and the specified dynamics. |
| N4b, N10b–N10d, N11c–N12b | Sum and repartition identities | No additional physical import. |
| N9a, N39a | Complete enumeration of independent energy contributions | Conditional on entry selection and the energy reference. N9c–N9d remain open. |
| N14b–N18a | Scalar conversion and product algebra | No additional physical import in the algebra. Physical comparison excluded where specified. |
| N17g | Inverse uniqueness | No additional physical import. A particular response function is unspecified. |
| N20a, N42a | Same-moment places and amounts as sufficient force inputs | Document premise. Electromagnetic comparison uses E2–E5. The exact \(Z\) remains unspecified. |
| N20c | Two opposite changes and no other changing contribution | Mathematical hypothesis. No additional physical import. |
| N21b | Zero sum of indexed forces | Document premise. Physical comparison depends on the identification of the indexed bodies and the remaining momentum contributions. |
| N21c–N21f | \(p_i'=F_i\) | Explicit IMPORT for the physical derivative premise. Subsequent calculus is exact on its stated domain. |
| N21g | Force obtained from the derivative of an amount | Explicit IMPORT for the physical identification. Translation differentiation is mathematical. |
| N22b–N23a | Product weights, overlap removal, positive fixed amounts | Mathematical results conditional on those hypotheses. Their physical origin remains UNTRACED. |
| N27b–N28c | Fixed amounts, removed options, available joint odds | Exact conditional mathematics. Realizability by the document's objects remains unresolved at N28d. |
| N30c–N30h | Conserved readings, occurrence relation and support conditions | Per-outcome physical formalization UNTRACED. The implications are exact on the specified relations. |
| N30m | Electron-decay bound | OBSERVED search outcome with the stated response and statistical imports. |
| N30n, N47a | Experimental status of signed baryon preservation | Named-only observational account, with signed baryon assignments imported in the experimental interpretation. |
| N46a–N46c | Timing, angular association and coincidence rate | OBSERVED to the extent reported. The kinematic template and apparatus expectations are separate imports. |
| N48a | Filter results and relationship to physical momentum | Exact stated mathematics. N22d and the physical selection question in N28d remain open. |

**Principal mathematical distinction.** The document establishes exact finite-sum, inverse-map, conditional-mean, exterior-product and quadratic-form results on their stated hypotheses. Textbook physics adds specified local transfer equations, interaction-dependent momentum contributions, restrictions on physical states, and dynamical relationships between positions, energy and momentum. The exact physical differences in the common comparison domains are those recorded in List C.

**Totals — 116 items · AGREES 58 · AGREES IN A SPECIAL CASE 10 · DISAGREES 5 · SILENT 18 · THE DOCUMENT STATES NOTHING 22 · NOT COMPARED IN THIS RUN 3**

**Source-term marks written — 0**