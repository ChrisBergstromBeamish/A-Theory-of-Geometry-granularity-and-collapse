# Textbook comparison — Standing-wave axiom v0.5

The document contains **16 numbered items**, of which eight are labelled MATHEMATICS. Section 0 supplies the common setting and is compared separately, outside the count.

The comparison uses only section 0, the mathematics of the numbered items, and the mathematical setting of section 2. The cited register, Lean files and scans are unavailable in the supplied material. Their contents beyond what is printed here remain unchecked.

The central distinction throughout this comparison is between three mathematical conditions.

\[
C\psi=\psi,
\qquad
C\psi=e^{i\theta}\psi,
\qquad
\lim_{R\to\infty}\frac1R\sum_{r=0}^{R-1}C^r\psi=0.
\]

Textbook physics gives different meanings to these conditions.

## Premises and provenance

| Premise or construction | Document reference | Status in this comparison |
|---|---|---|
| Finite complex vector space and unitary trip table | §0 | Given mathematical setting |
| Existence for a specified trip means exact return | N1 | DEFINITION |
| Phase of a trip is \(e^{iA/s}\) | N4 | MODEL PREMISE |
| \(J=A/(2\pi)\) | N5a | DEFINITION |
| \(s=\hbar\) | N5b | MODEL PREMISE. AN-1 unavailable |
| Exact SI value of \(h\) | N5c | IMPORT, SI definition |
| Millikan's measurements | N5d | OBSERVED, cited primary papers. Numerical records unavailable |
| Independent tensor factors and commuting trips | §2 | Given mathematical setting |
| Which trips have to close | N9a | NOT FIXED |
| Textbook statements below | Sources named individually | IMPORT, used exclusively for comparison |
| Algebraic consequences of the supplied premises | N2–N9, as individually identified | DERIVED within the stated mathematical setting |

The two explicit model premises are retained as premises throughout. No textbook statement supplies either premise inside the document.

---

# Section 0 — The common setting

### Textbook statement

Finite-dimensional quantum mechanics uses

\[
\mathcal H=\mathbb C^d,\qquad
\langle\phi,\psi\rangle=\sum_{j=1}^{d}\overline{\phi_j}\psi_j,
\]

with closed-system evolution represented by

\[
U^\dagger U=UU^\dagger=I.
\]

A normalized pure state satisfies

\[
\langle\psi,\psi\rangle=1.
\]

Multiplication by a common phase preserves the physical pure state.

\[
\psi\sim e^{i\alpha}\psi,\qquad \alpha\in\mathbb R.
\]

**Source.** Nielsen and Chuang, *Quantum Computation and Quantum Information*, Chapter 2, especially §§2.1–2.2.

**Dictionary.**

\[
d=|X|,\qquad \mathcal H=\mathbb C^X,\qquad U=C.
\]

The finite geometric sum

\[
S_R(\mu)=\sum_{r=0}^{R-1}\mu^r
\]

is ordinary mathematics, also used in textbook interference calculations.

**Source.** Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, Volume I, Chapter 30, *Diffraction*.

The document's arbitrary real \(A\) has no unique textbook physical identification until the particular action and trip have been specified.

The document does not impose normalization or identify vectors differing by a common phase. Neither omission contradicts its stated mathematical setting.

---

# 1. Individual items

## N1 — DEFINITION

**1. Textbook statement**

For a scalar wave on a ring of circumference \(L\), with ordinary periodic identification,

\[
\phi(x+L)=\phi(x).
\]

Writing

\[
(C_L\phi)(x)=\phi(x+L)
\]

gives

\[
C_L\phi=\phi.
\]

A textbook stationary quantum state satisfies

\[
H\phi=E\phi,
\qquad
\psi(t)=e^{-iEt/\hbar}\phi.
\]

Consequently,

\[
\psi(t+T)=e^{-iET/\hbar}\psi(t).
\]

Exact return of the vector requires the additional condition

\[
ET\in h\mathbb Z.
\]

Stationarity itself does not require that condition.

**Sources.** Griffiths and Schroeter, *Introduction to Quantum Mechanics*, 3rd ed., §§2.1 and 4.1.2. The latter gives the periodic azimuthal condition.

**2. Verdict — AGREES IN A SPECIAL CASE**

The exact case is a trip representing an ordinary periodic identification of a scalar wave, with no additional return phase.

\[
C=C_L,\qquad \psi=\phi.
\]

There is no general textbook definition of physical existence requiring \(C\psi=\psi\) for an arbitrary unitary trip table.

**3. Kind**

Periodic identification is a boundary condition on the chosen configuration space. The stationary-state formula is derived from the time-dependent Schrödinger equation with a time-independent \(H\).

---

## N2 — MATHEMATICS

**1. Textbook statement**

Coherent copies of an amplitude add by vector addition.

\[
\Psi_R=\sum_{r=0}^{R-1}U^r\psi.
\]

For identical copies,

\[
U^r\psi=\psi
\quad\Longrightarrow\quad
\Psi_R=R\psi.
\]

Conversely,

\[
\Psi_2=2\psi
\quad\Longrightarrow\quad
\psi+U\psi=2\psi
\quad\Longrightarrow\quad
U\psi=\psi.
\]

**Sources.** Feynman, *The Feynman Lectures on Physics*, Volume III, Chapters 1 and 3, for amplitude addition. Nielsen and Chuang, Chapter 2, for linear evolution. The exact biconditional follows directly from these statements.

**2. Verdict — AGREES**

\[
U=C,\qquad \Psi_R=\sum_{r=0}^{R-1}C^r\psi.
\]

The equivalence holds throughout the document's stated setting. Unitarity is unnecessary for this particular equivalence.

**3. Kind**

A mathematical result from linearity and finite addition. The physical use of coherent amplitude addition is a textbook postulate.

---

## N3a — MATHEMATICS

**1. Textbook statement**

For a unitary \(U\),

\[
U\psi=\mu\psi,\qquad \psi\ne0
\quad\Longrightarrow\quad
|\mu|=1.
\]

For \(\mu=e^{i\delta}\ne1\),

\[
\sum_{r=0}^{R-1}\mu^r
=
\frac{1-\mu^R}{1-\mu}
=
e^{i(R-1)\delta/2}
\frac{\sin(R\delta/2)}{\sin(\delta/2)}.
\]

Consequently,

\[
\left\|\sum_{r=0}^{R-1}U^r\psi\right\|
\leq
\frac{2\|\psi\|}{|1-\mu|}.
\]

Exact cancellation occurs precisely when

\[
\mu^R=1.
\]

**Sources.** Feynman, Volume I, Chapter 30, for the equal-amplitude interference sum. Nielsen and Chuang, Chapter 2, for the unitary eigenvalue result.

**2. Verdict — AGREES**

\[
U=C,\qquad \mu=e^{i\delta}.
\]

Both the bound and the exact condition for zero agree.

**3. Kind**

Derived from unitarity, the finite geometric sum and the triangle inequality.

---

## N3b — MATHEMATICS

**1. Textbook statement**

The discrete mean ergodic theorem for a unitary map \(U\) gives

\[
\underset{R\to\infty}{\operatorname{s-lim}}
\frac1R\sum_{r=0}^{R-1}U^r
=
P_{\ker(I-U)}.
\]

Here the limit means convergence in norm for each vector.

In finite dimensions,

\[
U=\sum_{\mu}\mu P_\mu
\]

gives

\[
\frac1R\sum_{r=0}^{R-1}U^r
=
P_1+
\sum_{\mu\ne1}
\frac{1-\mu^R}{R(1-\mu)}P_\mu.
\]

The second term tends to zero. When \(1\) is absent from the spectrum, \(P_1=0\).

**Sources.** Von Neumann, *Proof of the Quasi-Ergodic Hypothesis*, PNAS **18**, 70–82 (1932), for the mean ergodic result. The discrete formulation is from memory. The finite-dimensional spectral decomposition is given in Nielsen and Chuang, Chapter 2.

**2. Verdict — AGREES**

\[
U=C,\qquad P_{\ker(I-U)}=P.
\]

The document's statement is exactly the finite-dimensional result.

**3. Kind**

A mathematical theorem derived from unitarity. Its application to a physical wave requires identifying the quantity being averaged.

In particular, the same textbook mathematics gives

\[
\frac1R\sum_{r=0}^{R-1}\|U^r\psi\|^2
=
\|\psi\|^2
\]

for every \(R\).

The two averages concern different quantities.

---

## N4 — MODEL PREMISE

**1. Textbook statement**

In Feynman's formulation, the contribution associated with a path \(q\) carries the phase

\[
\exp\left(\frac{i}{\hbar}S[q]\right),
\qquad
S[q]=\int_{t_i}^{t_f}L(q,\dot q,t)\,dt.
\]

The total transition amplitude has the form

\[
K(b,a)=\int_{q(a)=a}^{q(b)=b}
e^{iS[q]/\hbar}\,\mathcal Dq,
\]

with the integration prescription and normalization belonging to the formulation.

For a single spatial travelling component of constant momentum \(p\),

\[
\phi(x)=Be^{ipx/\hbar},
\]

one has exactly

\[
\phi(x+L)=e^{ipL/\hbar}\phi(x).
\]

For that trip,

\[
A=\int_x^{x+L}p\,dx=pL.
\]

**Sources.** Feynman, *Space-Time Approach to Non-Relativistic Quantum Mechanics*, Reviews of Modern Physics **20**, 367–387 (1948), §§II–III. Griffiths and Schroeter, §2.4, for free travelling components.

**2. Verdict — AGREES IN A SPECIAL CASE**

The exact textbook case is a wave that returns proportional to itself and for which the entire return phase is the stated action divided by \(\hbar\).

For the travelling component,

\[
C=C_L,\qquad A=pL,\qquad s=\hbar.
\]

More generally, the textbook path phase

\[
e^{iS[q]/\hbar}
\]

does not by itself imply the vector equation

\[
C\psi=e^{iS[q]/\hbar}\psi.
\]

A contribution associated with one path and the transformation of an entire wave are distinct mathematical objects in that formulation.

**3. Kind**

The weighting of paths by the action phase is a postulate in Feynman's formulation. The constant-momentum example follows from the free Schrödinger equation.

The document supplies N4 as a model premise. Its action \(A\) has no further specification in the supplied mathematical setting.

---

## N4a — MATHEMATICS

**1. Textbook statement**

For \(x\in\mathbb R\),

\[
|e^{ix}|^2=e^{ix}e^{-ix}=1.
\]

For a unitary \(U\),

\[
\|U\psi\|^2
=
\langle\psi,U^\dagger U\psi\rangle
=
\|\psi\|^2.
\]

Thus

\[
U\psi=\mu\psi,\qquad\psi\ne0
\quad\Longrightarrow\quad
|\mu|^2=1.
\]

**Source.** Nielsen and Chuang, Chapter 2, §§2.1–2.2.

**2. Verdict — AGREES**

\[
x=A/s,\qquad U=C.
\]

**3. Kind**

Derived from complex arithmetic and the definition of unitarity.

---

## N5a — DEFINITION

**1. Textbook statement**

For a periodic classical motion, a conventional normalized action variable is

\[
I=\frac1{2\pi}\oint p\,dq.
\]

For several independent cycles,

\[
I_j=\frac1{2\pi}\oint_{\gamma_j}
\sum_k p_k\,dq_k.
\]

**Source.** Landau and Lifshitz, *Mechanics*, 3rd ed., §§49–50.

**2. Verdict — AGREES IN A SPECIAL CASE**

The dictionary is

\[
J=I,\qquad A=\oint p\,dq.
\]

The factor \(1/(2\pi)\) agrees exactly.

The textbook identification of the action with a specified cycle integral supplies additional mathematical content. Section 0 of the document gives \(A\) as an arbitrary real number.

**3. Kind**

Definition of the normalized action variable. Its dynamical properties are derived from the Hamiltonian description of periodic motion.

---

## N5b — MODEL PREMISE

**1. Textbook statement**

Quantum phase is conventionally expressed using

\[
\hbar=\frac{h}{2\pi}.
\]

In particular,

\[
e^{iS/\hbar}=e^{2\pi iS/h}.
\]

The energy and momentum relations for a plane wave are

\[
E=\hbar\omega=h\nu,
\qquad
p=\hbar k=\frac h\lambda.
\]

**Sources.** Feynman (1948), §§II–III. De Broglie, *Recherches sur la théorie des quanta* (1924 thesis, published 1925). Griffiths and Schroeter, §§1.5 and 2.4.

**2. Verdict — AGREES**

The dictionary for the phase unit is exactly

\[
s=\hbar=\frac h{2\pi}.
\]

The agreement concerns the value and role of the action unit in the exponential. It makes no additional identification of the document's \(A\).

The register's AN-1 is unavailable for independent examination.

**3. Kind**

The relation \(\hbar=h/(2\pi)\) is a definition. The appearance of \(\hbar\) as the scale of quantum phase belongs to the physical postulates of the textbook formulation.

Its numerical value in present SI units is fixed by definition, as distinguished in N5c.

---

## N5c — DEFINITION

**1. Textbook statement**

The SI fixes

\[
h=6.62607015\times10^{-34}\ \mathrm{J\,s}
\]

exactly.

Consequently,

\[
\hbar
=
\frac{6.62607015\times10^{-34}}{2\pi}\ \mathrm{J\,s}
=
\frac{662607015}{2\pi\,10^{42}}\ \mathrm{J\,s}.
\]

**Source.** BIPM, *The International System of Units (SI)*, 9th ed., §2.2, Table 1. Also the 26th CGPM, Resolution 1 (2018).

**2. Verdict — AGREES**

Both exact expressions coincide with the document.

The document's displayed decimal

\[
1.0545718176461563912624280033
\times10^{-34}\ \mathrm{J\,s}
\]

agrees at its displayed 29 significant digits.

The exact expression above carries the full value. The SI defining value has zero uncertainty by definition.

**3. Kind**

Definition of the SI, followed by exact arithmetic.

---

## N5d — OBSERVED

**1. Textbook statement**

For photoelectric stopping potentials, with \(e>0\) denoting the magnitude of the elementary electric charge,

\[
eV_{\rm stop}=h\nu-W
\]

under the ideal photoelectric relation with a fixed work function \(W\) and the relevant voltage offsets accounted for.

Thus

\[
\frac{dV_{\rm stop}}{d\nu}=\frac he.
\]

The oil-drop experiment measures drop motion under applied voltages. In its terminal-speed description, writing \(W_{\rm eff}\) for weight corrected for buoyancy, \(b\) for the drag coefficient, \(v_f\) for downward speed and \(v_r\) for upward speed,

\[
W_{\rm eff}=bv_f,
\]

\[
|q|\mathcal E-W_{\rm eff}=bv_r,
\]

and therefore

\[
|q|=\frac{b(v_f+v_r)}{\mathcal E}.
\]

The measured charges are investigated for the relation

\[
|q_i|=n_i e,\qquad n_i\in\mathbb N.
\]

The two experimental determinations combine through

\[
h=e\frac{dV_{\rm stop}}{d\nu},
\qquad
\hbar=\frac e{2\pi}\frac{dV_{\rm stop}}{d\nu}.
\]

**Sources.**

- Millikan, *A Direct Photoelectric Determination of Planck's “h”*, Physical Review **7**, 355–388 (1916).
- Millikan, *On the Elementary Electrical Charge and the Avogadro Constant*, Physical Review **2**, 109–143 (1913).
- Einstein, *Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt*, Annalen der Physik **17**, 132–148 (1905), §8.

**2. Verdict — AGREES**

The textbook accounts identify the same experimental observations.

The stopping-potential measurements determine a slope associated with \(h/e\). The oil-drop measurements provide a determination of \(e\) through the drop-motion analysis. Together they permit a test of the numerical action scale.

The observations do not define the present SI value of \(h\).

The register's wording and the numerical slopes read from the scans cannot be independently checked from this message.

**3. Kind**

- **OBSERVED** — stopping potentials, spectral frequencies, timings and applied voltages.
- **IMPORT** — the photoelectric energy relation, terminal-speed force balance, drag description and buoyancy correction.
- **DERIVED within that textbook account** — the inferred values of \(e\), \(h/e\), \(h\) and \(\hbar\).

The two experiments supply complementary quantities in this calculation.

---

## N6 — MATHEMATICS

**1. Textbook statement**

For a scalar return phase,

\[
\phi_{\rm final}=e^{i\theta}\phi_{\rm initial},
\qquad \phi_{\rm initial}\ne0,
\]

ordinary periodic return requires

\[
e^{i\theta}=1
\iff
\theta=2\pi n,\qquad n\in\mathbb Z.
\]

On a ring with a constant wave number \(k\),

\[
e^{ikL}=1
\iff
kL=2\pi n.
\]

For \(k\ne0\), with \(\lambda=2\pi/|k|\),

\[
L=|n|\lambda.
\]

Putting \(p=\hbar k\),

\[
pL=nh,
\qquad
\frac{pL}{2\pi}=n\hbar.
\]

**Sources.** Griffiths and Schroeter, §4.1.2, for periodic angular waves. De Broglie (1924 thesis), for the matter-wave relation.

**2. Verdict — AGREES**

The exact conditional mathematics agrees under

\[
\theta=\frac{2\pi J}{s},
\qquad
s=\hbar.
\]

In particular,

\[
e^{2\pi iJ/s}=1
\iff
J/s\in\mathbb Z.
\]

The physical ring example additionally identifies \(A=pL\). That identification is unnecessary for the document's stated biconditional.

The cited Lean results are unavailable. The printed biconditional can be compared directly.

**3. Kind**

Derived from periodic identification, the assumed scalar return phase and the periodicity of the complex exponential.

The identification \(p=\hbar k\) is an additional textbook physical premise in the ring example.

---

# 2. Several turns

## Mathematical setting of section 2

Textbook composite systems use

\[
\mathcal H=\bigotimes_{a\in\mathcal A}\mathcal H_a.
\]

An independent transformation of factor \(a\) is represented by

\[
T_a=I_1\otimes\cdots\otimes C_a
\otimes\cdots\otimes I_d.
\]

For distinct factors,

\[
T_aT_b=T_bT_a.
\]

For a product of eigenvectors,

\[
\psi=\bigotimes_a\psi_a,\qquad
C_a\psi_a=u_a\psi_a,
\]

one has

\[
T_a\psi=u_a\psi.
\]

**Source.** Nielsen and Chuang, §§2.1.7 and 2.2.8.

The document's tensor-product and commutation mathematics agrees exactly with this construction.

---

## N7a — DEFINITIONS

**1. Textbook statement**

For translations along independent periodic directions, a simultaneous eigenfunction can satisfy

\[
\phi(x+\mathbf a_j)=u_j\phi(x),
\qquad |u_j|=1.
\]

Ordinary periodic identification along every independent direction gives

\[
u_j=1\quad\forall j.
\]

Periodic identification along the combined displacement gives

\[
\phi\left(x+\sum_j\mathbf a_j\right)=\phi(x)
\iff
\prod_j u_j=1.
\]

**Sources.** Ashcroft and Mermin, *Solid State Physics*, Chapter 8, for translation eigenvalues and periodic identifications. Nielsen and Chuang, Chapter 2, for the corresponding tensor-product mathematics.

**2. Verdict — AGREES**

The dictionary is

\[
u_j=u_a,\qquad
T_{\mathbf a_j}=T_a.
\]

The two definitions specify different sets of required transformations.

The cited Lean definitions are unavailable. Their printed mathematical content is sufficient for this comparison.

**3. Kind**

Definitions of invariance under separate transformations and under their product. The phase multiplication follows from the composition of commuting transformations.

---

## N7b — MATHEMATICS

**1. Textbook statement**

For commuting independent transformations,

\[
\operatorname{Fix}(T_1)\cap\cdots\cap
\operatorname{Fix}(T_d)
\subseteq
\operatorname{Fix}(T_1\cdots T_d).
\]

The inclusion can be strict.

On a simultaneous eigenvector,

\[
T_a\psi=u_a\psi,
\]

the distinction is exactly

\[
(\forall a,\ u_a=1)
\Longrightarrow
\prod_a u_a=1.
\]

For two factors,

\[
u_a=u_b=-1
\]

gives

\[
u_au_b=1,
\qquad
u_a\ne1,\quad u_b\ne1.
\]

For specified factor matrices, strict inclusion on product eigenvectors occurs precisely when

\[
\exists (u_a)_a\in\prod_a\sigma(C_a):
\quad
\prod_a u_a=1,\quad
(u_a)_a\ne(1)_a.
\]

**Source.** Nielsen and Chuang, Chapter 2, for spectral decomposition and tensor products. The displayed criterion is a direct consequence of those results.

**2. Verdict — AGREES**

The spaces, eigenvalues and product transformations have the same mathematical meanings.

The document's distinction between unrestricted choices of phases and phases actually available from given matrices agrees exactly.

**3. Kind**

Derived from tensor-product multiplication and finite-dimensional spectral decomposition.

---

## N8 — MATHEMATICS

**1. Textbook statement**

For a product eigenvector,

\[
(T_aT_b)(\psi_a\otimes\psi_b)
=
u_au_b(\psi_a\otimes\psi_b).
\]

Therefore,

\[
T_aT_b\psi=\psi
\iff
u_au_b=1
\iff
u_b=\overline{u_a}.
\]

For phase readings,

\[
u_a=e^{2\pi iJ_a/s},
\qquad
u_b=e^{2\pi iJ_b/s},
\]

this gives

\[
J_a+J_b\in s\mathbb Z.
\]

A textbook example uses two angular phases,

\[
\phi(\theta_a,\theta_b)
=
e^{i(\alpha\theta_a+\beta\theta_b)}.
\]

Under the simultaneous displacement

\[
(\theta_a,\theta_b)
\mapsto
(\theta_a+2\pi,\theta_b+2\pi),
\]

periodicity requires

\[
\alpha+\beta\in\mathbb Z.
\]

Separate periodic identifications would require

\[
\alpha\in\mathbb Z,\qquad
\beta\in\mathbb Z.
\]

**Sources.** Nielsen and Chuang, Chapter 2, for the product result. Ashcroft and Mermin, Chapter 8, for the corresponding translation-phase construction.

**2. Verdict — AGREES**

\[
\alpha=J_a/s,\qquad
\beta=J_b/s.
\]

The combined return condition, including the possibility of nontrivial individual phases, agrees exactly.

For \(u_a\ne1\), the bounded sum and zero limiting average also agree by N3a and N3b.

The physical identification of the simultaneous displacement as a closed path is a separate question, assigned to N9a by the document.

**3. Kind**

Derived from multiplication of phases, unitarity, and the specified identification of the combined displacement.

---

## N9 — MATHEMATICS

**1. Textbook statement**

For commuting transformations with common eigenvalues

\[
u_a=e^{i\theta_a},
\]

the transformation for a list of repetitions \(p\) gives

\[
T^p\psi
=
\exp\left(i\sum_a p_a\theta_a\right)\psi.
\]

Invariance under every required identification is equivalent to

\[
\sum_a p_a\theta_a\in2\pi\mathbb Z
\qquad\forall p\in\Lambda.
\]

In a translation description, writing

\[
\mathbf R_p=\sum_a p_a\mathbf a_a,
\]

the equivalent condition is

\[
e^{i\mathbf k\cdot\mathbf R_p}=1
\qquad\forall p\in\Lambda.
\]

For independent periodic directions,

\[
\mathbf k\cdot\mathbf a_a\in2\pi\mathbb Z
\qquad\forall a.
\]

For one combined periodic displacement and its repetitions,

\[
\sum_a\mathbf k\cdot\mathbf a_a\in2\pi\mathbb Z.
\]

**Source.** Ashcroft and Mermin, Chapter 8, including the Born–von Karman periodic conditions and the mathematics of lattice translations.

**2. Verdict — AGREES**

The dictionary is

\[
\theta_a=\arg u_a\pmod{2\pi},
\qquad
\theta_a=\mathbf k\cdot\mathbf a_a\pmod{2\pi}.
\]

Both particular cases in the document agree exactly.

The document uses nonnegative repetition counts. Textbook translations also admit inverses. For unit phases this creates no difference in the invariance conditions, since

\[
\prod_a u_a^{p_a}=1
\Longrightarrow
\prod_a u_a^{-p_a}=1.
\]

**3. Kind**

Derived from commuting transformations, multiplication of their eigenvalues and the specified periodic identifications.

---

## N9a — NOT FIXED

**1. Textbook statement**

In textbook models of periodic configuration spaces, the closed identifications are part of the specification of the space.

For instance, given a translation lattice

\[
\Gamma=
\left\{
\sum_{j=1}^{d}n_j\mathbf L_j:
n_j\in\mathbb Z
\right\},
\]

the quotient space is

\[
Q=\mathbb R^d/\Gamma.
\]

Two points represent the same point of \(Q\) precisely when

\[
x'-x\in\Gamma.
\]

For a displacement described by a list \(p\), its closure condition is

\[
\sum_a p_a\mathbf a_a\in\Gamma.
\]

More generally, a path \(\gamma\) in a specified configuration space is closed when

\[
\gamma(1)=\gamma(0).
\]

**Source.** Ashcroft and Mermin, Chapters 4 and 8, for lattices and periodic identifications. The general path definition is elementary topology.

**2. Verdict — THE DOCUMENT STATES NOTHING**

The particular \(\Lambda\) of the document is explicitly unfixed.

**3. Kind**

Definition of the configuration space and its identifications. For a specified space, determining whether a particular path closes is a mathematical result.

---

# A. Document mathematics with no general textbook counterpart

| Item | Exact extent of the missing counterpart |
|---|---|
| N1 | A general definition of existence for an arbitrary unitary trip table by \(C\psi=\psi\). Textbook physics uses this condition in specified periodic and recurrence problems. |
| N4 | A general assignment of the entire transformation of a wave to the single factor \(e^{iA/s}\), with the document's unrestricted real trip action \(A\). |
| N5a | A universal physical meaning for \(J=A/(2\pi)\) independently of the definition of \(A\). Textbook action variables have specified cycle integrals. |
| N5b | The particular status of \(s=\hbar\) as a premise of this standing-wave axiom. The numerical identification and quantum phase scale have textbook counterparts. |
| N7a | A universal physical choice between separate and combined closure for unspecified internal turns. Both mathematical conditions have textbook counterparts. |
| N8 | An unconditional physical interpretation of a jointly fixed product as an admissible wave in unspecified internal spaces. The product-phase identity itself has an exact counterpart. |
| N9 | A universal specification of the document's Geometry through the abstract collection of permitted trips. The invariance criterion has an exact textbook counterpart. |
| N9a | No particular counterpart can be identified for the unfixed \(\Lambda\) of this Geometry. |

### What remains of every other wave

N3a and N3b have complete textbook mathematical counterparts.

For an eigenvector with \(\mu\ne1\),

\[
\|C^r\psi\|=\|\psi\|
\qquad\forall r\geq0,
\]

\[
\left\|\sum_{r=0}^{R-1}C^r\psi\right\|
\leq
\frac{2\|\psi\|}{|1-\mu|},
\]

and

\[
\lim_{R\to\infty}
\frac1R\sum_{r=0}^{R-1}C^r\psi=0.
\]

All three statements hold simultaneously.

The numbered mathematics makes no additional assertion that the individual vector becomes zero under repeated unitary trips. There is consequently no such assertion to compare.

---

# B. Textbook statements absent from the document

## B1. The physical identification of quantum states

Textbook pure states carry the equivalence

\[
\psi\sim z\psi,\qquad z\in\mathbb C\setminus\{0\}.
\]

For normalized representatives,

\[
\psi\sim e^{i\alpha}\psi.
\]

Consequently,

\[
C\psi=e^{i\theta}\psi
\]

preserves the same pure state, including when

\[
e^{i\theta}\ne1.
\]

The document's exact vector-return criterion makes a different specification.

**Source.** Nielsen and Chuang, Chapter 2.

## B2. The distinction between standing, stationary and travelling waves

A classical one-dimensional standing wave can be expressed as

\[
y(x,t)=2B\cos(kx)\cos(\omega t),
\]

obtained from

\[
B\cos(kx-\omega t)+B\cos(kx+\omega t).
\]

A stationary quantum state has

\[
\psi(x,t)=\phi(x)e^{-iEt/\hbar},
\]

and therefore

\[
|\psi(x,t)|^2=|\phi(x)|^2.
\]

A travelling wave around a ring can satisfy

\[
\phi_n(x)=\frac1{\sqrt L}e^{2\pi inx/L},
\]

\[
\phi_n(x+L)=\phi_n(x),
\]

while carrying a nonzero probability current

\[
j_n
=
\frac{\hbar}{m}
\operatorname{Im}
\left(\overline{\phi_n}\frac{d\phi_n}{dx}\right)
=
\frac{2\pi n\hbar}{mL^2}
\]

for \(n\ne0\).

Thus ordinary periodic return alone does not distinguish these textbook concepts.

**Sources.** Feynman, Volume I, Chapters 47–49. Griffiths and Schroeter, §§1.4 and 2.1.

## B3. Where the whole-number wavelength condition comes from

For a uniform travelling component on a ring,

\[
\phi(x)=Be^{ikx},
\]

the imposed identification

\[
\phi(x+L)=\phi(x)
\]

gives

\[
kL=2\pi n.
\]

For \(k\ne0\),

\[
L=|n|\lambda.
\]

For a string with two fixed endpoints, the conditions instead are

\[
y(0,t)=y(L,t)=0.
\]

The separated spatial modes satisfy

\[
\phi_n(x)=B_n\sin\frac{n\pi x}{L},
\qquad n=1,2,\ldots,
\]

giving

\[
L=\frac{n\lambda_n}{2}.
\]

The permitted wavelength condition depends on the mathematical boundary problem.

**Sources.** Feynman, Volume I, Chapters 47–49. Griffiths and Schroeter, §2.2.

## B4. Single-valuedness and phase winding

For a continuous scalar wave nonzero along a closed path \(\gamma\), write

\[
\psi=\rho e^{i\theta},\qquad \rho>0.
\]

Single-valued return gives

\[
\oint_\gamma d\theta=2\pi n,
\qquad n\in\mathbb Z.
\]

Equivalently,

\[
\frac1{2\pi i}\oint_\gamma\frac{d\psi}{\psi}
\in\mathbb Z.
\]

This statement concerns phase winding. Connecting it to a mechanical action requires a separate relation between phase and momentum.

**Source.** Griffiths and Schroeter, §4.1.2, for ordinary angular single-valuedness. The general winding formula is a mathematical theorem.

## B5. Other admissible return phases

Textbook quantum mechanics also admits specified boundary conditions of the form

\[
\phi(L)=e^{i\alpha}\phi(0),
\]

\[
\phi'(L)=e^{i\alpha}\phi'(0).
\]

For the free spatial equation,

\[
k_n=\frac{2\pi n+\alpha}{L},
\qquad n\in\mathbb Z.
\]

Ordinary periodicity is the case

\[
\alpha\in2\pi\mathbb Z.
\]

**Source.** Bonneau, Faraut and Valent, American Journal of Physics **69**, 322–331 (2001).

The supplied document does not specify such a boundary problem for its Geometry.

## B6. How textbook bound states are selected

For a time-independent potential, the textbook spatial equation is

\[
-\frac{\hbar^2}{2m}\nabla^2\phi+V\phi=E\phi.
\]

A normalizable bound state satisfies

\[
\int|\phi(x)|^2\,d^dx<\infty
\]

together with the domain and boundary conditions of the specified problem.

For the infinite square well,

\[
E_n=\frac{\pi^2\hbar^2n^2}{2mL^2},
\qquad n=1,2,\ldots.
\]

For the harmonic oscillator,

\[
E_n=\hbar\omega\left(n+\frac12\right),
\qquad n=0,1,\ldots.
\]

These are exact results for the respective textbook systems.

**Source.** Griffiths and Schroeter, §§2.2–2.3.

## B7. Mechanical action and additional return phases

The historical whole-action condition is

\[
\oint p\,dq=nh.
\]

In semiclassical quantization, a closed cycle with index \(\nu\) instead carries the condition

\[
\exp\left(
\frac{i}{\hbar}\oint p\,dq
-\frac{i\pi\nu}{2}
\right)=1,
\]

or

\[
\frac1{2\pi}\oint p\,dq
=
\hbar\left(n+\frac{\nu}{4}\right).
\]

This is a leading semiclassical quantization condition for its stated class of systems. It is not an exact general expression for arbitrary bound systems.

For the harmonic oscillator, the exact classical action variable is

\[
I(E)=\frac E\omega.
\]

The exact quantum spectrum therefore gives

\[
I(E_n)=\hbar\left(n+\frac12\right).
\]

Thus

\[
e^{2\pi iI(E_n)/\hbar}=-1.
\]

The oscillator example is an exact distinction between the mechanical cycle integral alone and the complete return phase used in the textbook account.

The supplied document does not identify its \(A\) with that oscillator integral. Consequently this example supplies no contradiction with N4 or N6.

**Sources.** Keller, Annals of Physics **4**, 180–188 (1958). Griffiths and Schroeter, §§2.3 and 8.2.

## B8. What happens to a wave that fails a return condition

Textbook physics distinguishes several mathematically different situations.

**Failure of a prescribed periodic boundary condition**

\[
\phi(x+L)\ne\phi(x).
\]

Such a function fails that periodic boundary problem.

**Failure to be an energy eigenvector**

A normalized superposition

\[
\psi(0)=\sum_n c_n\phi_n,
\qquad
\sum_n|c_n|^2=1,
\]

evolves as

\[
\psi(t)=\sum_n c_ne^{-iE_nt/\hbar}\phi_n.
\]

Its norm remains one.

**Failure of coherent reinforcement**

For \(\mu\ne1\),

\[
\frac{S_R(\mu)}R\longrightarrow0,
\]

while

\[
|\mu^r|=1.
\]

**A driven resonator with round-trip amplitude retention \(0\leq\rho<1\)**

\[
\sum_{r=0}^{\infty}\rho^re^{ir\theta}
=
\frac1{1-\rho e^{i\theta}}.
\]

The off-resonance response is generally nonzero.

These are distinct textbook answers to distinct physical questions.

**Sources.** Griffiths and Schroeter, Chapter 2. Feynman, Volume I, Chapter 30. Hecht, *Optics*, Chapter 9.

## B9. What determines an evolution table

For a time-independent, finite-dimensional Hermitian matrix \(H\),

\[
i\hbar\frac{d\psi}{dt}=H\psi
\]

gives

\[
U(T)=e^{-iHT/\hbar}.
\]

For time-dependent \(H(t)\),

\[
U(t_2,t_1)=
\mathcal T
\exp\left(
-\frac i\hbar\int_{t_1}^{t_2}H(t)\,dt
\right),
\]

where \(\mathcal T\) arranges the factors in time order.

The document supplies \(C\) directly. It specifies neither a trip duration nor such a generator.

**Source.** Sakurai and Napolitano, *Modern Quantum Mechanics*, Chapter 2.

## B10. Finite and infinite path sums

For finite matrices, repeated evolution has the exact expansion

\[
(C^R)_{x_Rx_0}
=
\sum_{x_1,\ldots,x_{R-1}\in X}
\prod_{j=0}^{R-1}C_{x_{j+1}x_j}.
\]

This differs from the document's sum

\[
\sum_{r=0}^{R-1}C^r\psi,
\]

which adds waves after different numbers of trips.

For a continuous configuration space with

\[
H=K+V,\qquad K=\frac{p^2}{2m},
\]

one precise textbook construction, under the hypotheses of the product theorem, is

\[
e^{-iHT/\hbar}
=
\underset{N\to\infty}{\operatorname{s-lim}}
\left(
e^{-iKT/(N\hbar)}
e^{-iVT/(N\hbar)}
\right)^N.
\]

For example, this holds for the free kinetic energy on \(L^2(\mathbb R^d)\) and a bounded real multiplication potential.

Inserting position resolutions into the finite products supplies time-sliced integrals. The limiting prescription is part of their mathematical meaning.

**Sources.** Feynman and Hibbs, *Quantum Mechanics and Path Integrals*, Chapters 2–3. Trotter, Proceedings of the American Mathematical Society **10**, 545–551 (1959).

The document explicitly uses finite index sets and finite sums before its stated limit. It makes no assertion about integration over continuous paths.

## B11. Relativistic action and momentum

For a free massive particle in special relativity,

\[
S=-mc^2\int_{t_i}^{t_f}
\sqrt{1-\frac{v^2}{c^2}}\,dt,
\qquad |v|<c.
\]

The exact energy and momentum relations are

\[
E=\frac{mc^2}{\sqrt{1-v^2/c^2}},
\]

\[
\mathbf p=
\frac{m\mathbf v}{\sqrt{1-v^2/c^2}},
\]

\[
E^2=c^2|\mathbf p|^2+m^2c^4.
\]

The nonrelativistic kinetic expression satisfies the exact limiting relation

\[
\lim_{v/c\to0}
\frac{E-mc^2}{mv^2/2}=1.
\]

The document does not specify a speed-dependent expression for \(A\).

**Source.** Goldstein, Poole and Safko, *Classical Mechanics*, 3rd ed., Chapter 7.

## B12. Reversal of a time step

For ordinary unitary time evolution,

\[
U(t_1,t_2)
=
U(t_2,t_1)^{-1}
=
U(t_2,t_1)^\dagger.
\]

For constant \(H\),

\[
U(-T)=e^{iHT/\hbar}.
\]

In the relativistic electron–positron formulation, the time-ordered propagation prescription contains positive-energy propagation for positive time difference and the corresponding negative-energy contribution for negative time difference, interpreted through positron propagation.

For a free Dirac Hamiltonian \(H_D\), the spectral separation is

\[
H_D^2=E_{\mathbf p}^2I,
\qquad
E_{\mathbf p}=\sqrt{c^2|\mathbf p|^2+m^2c^4},
\]

\[
P_\pm=\frac12\left(I\pm\frac{H_D}{E_{\mathbf p}}\right).
\]

The two time dependences are

\[
e^{-iE_{\mathbf p}T/\hbar}P_+
\quad(T>0),
\]

\[
e^{iE_{\mathbf p}T/\hbar}P_-
\quad(T<0),
\]

with their relative sign determined by the fermionic time-ordering prescription.

**Sources.** Sakurai and Napolitano, Chapter 2. Feynman, *The Theory of Positrons*, Physical Review **76**, 749–759 (1949).

No numbered mathematical item in this document introduces a time coordinate or a backward time step.

## B13. General composite states

The textbook composite space contains arbitrary superpositions

\[
\psi=\sum_{i,j}c_{ij}\,e_i\otimes f_j.
\]

A product representation exists precisely when the nonzero coefficient matrix has rank one.

For general simultaneous spectral projections,

\[
P_{\boldsymbol\mu}=\bigotimes_a P_{a,\mu_a},
\]

the space fixed by every required trip is

\[
\bigcap_{p\in\Lambda}\ker(T^p-I)
=
\bigoplus_{\substack{\boldsymbol\mu\\
\prod_a\mu_a^{p_a}=1\ \forall p\in\Lambda}}
\operatorname{ran}P_{\boldsymbol\mu}.
\]

This includes superpositions of different permitted phase tuples.

N7a–N9 explicitly address product waves.

**Source.** Nielsen and Chuang, Chapter 2, for composite states and spectral decomposition. The displayed fixed-space formula follows from those results.

## B14. What fixes the action scale in the textbook account

Historically, the physical scale entered through observed quantum phenomena and the relations

\[
E=h\nu,\qquad p=\frac h\lambda.
\]

The use of radians gives

\[
\omega=2\pi\nu,\qquad k=\frac{2\pi}{\lambda},
\]

and consequently

\[
\hbar=\frac h{2\pi}.
\]

Present SI definitions fix both

\[
h=6.62607015\times10^{-34}\ \mathrm{J\,s}
\]

and

\[
e=1.602176634\times10^{-19}\ \mathrm C
\]

exactly.

The corresponding ideal photoelectric slope is therefore expressed exactly as

\[
\frac he=
\frac{6.62607015\times10^{-34}}
{1.602176634\times10^{-19}}
\ \mathrm{V\,s}.
\]

The historical experimental determination, the physical phase postulate, and the present definition of measurement units have distinct roles.

**Sources.** Planck (1900), Einstein (1905), de Broglie (1924), Millikan (1913, 1916), BIPM SI Brochure, §2.2.

---

# C. Textbook statements contradicted by the document

**None identified in the supplied numbered mathematics.**

Three potential differences require particular care.

| Items | Exact mathematical distinction | Why it is not a contradiction between the supplied statements |
|---|---|---|
| N1 | \(C\psi=\psi\) versus \(C\psi=e^{i\theta}\psi\) | N1 defines existence for a specified trip. The textbook also defines physical equivalence of vectors up to phase. |
| N3a–N3b | \(\displaystyle\lim_{R\to\infty}R^{-1}\sum_r C^r\psi=0\) versus \(\|C^r\psi\|=\|\psi\|\) | Both results hold simultaneously for a nonfixed eigenvector. |
| N4–N6 | \(J=n\hbar\) versus the oscillator's \(I(E_n)=(n+\tfrac12)\hbar\) | The document supplies no identification \(J=I(E_n)\) for that physical system. |

A further exact distinction arises in N8–N9.

\[
u_au_b=1
\]

can hold while

\[
u_a\ne1,\qquad u_b\ne1.
\]

This agrees with textbook composite-phase mathematics. It would fail a requirement of separate periodic identifications, and N9 explicitly states that consequence.

No item receives DISAGREES. Consequently there is no item requiring a deciding observation under answer 4.

---

# D. Textbook statements used without explicit textbook attribution

The following mathematics is shared with textbook physics. Shared mathematics establishes a correspondence. It does not establish the historical origin of the document's premises.

| Document location | Shared mathematical content | Textbook status |
|---|---|---|
| §0 | \(\psi\in\mathbb C^X\) | Finite-dimensional quantum state representation |
| §0 | \(C^\dagger C=I\) | Unitary transformation |
| §0, N2 | \(\sum_r C^r\psi\) | Coherent amplitude addition |
| N1 | \(C\psi=\psi\) | Ordinary periodic return in specified problems |
| N3a | \(\displaystyle S_R(\mu)=\frac{1-\mu^R}{1-\mu}\) | Finite interference sum |
| N3a, N4a | \(|\mu|=1\) for a unitary eigenvalue | Derived spectral property |
| N3b | \(C=\sum_\mu\mu P_\mu\) | Spectral decomposition |
| N3b | \(\displaystyle R^{-1}\sum_{r=0}^{R-1}C^r\to P_1\) | Mean ergodic theorem |
| N4 | \(e^{iA/s}\) with \(s=\hbar\) | Quantum action-phase expression, with the distinction concerning the entire wave stated under N4 |
| N5a | \(J=A/(2\pi)\) | Conventional normalization of a specified cycle action |
| N5b | \(\hbar=h/(2\pi)\) | Definition of the reduced Planck constant |
| N6 | \(e^{2\pi iJ/s}=1\iff J/s\in\mathbb Z\) | Periodic phase quantization |
| §2 | \(\mathcal H=\bigotimes_a\mathcal H_a\) | Composite-system representation |
| §2 | \(T_aT_b=T_bT_a\) for independent factors | Derived tensor-product identity |
| N7a–N7b | Separate and combined invariance | Commuting transformation mathematics |
| N8 | \(u_b=\overline{u_a}\) for joint return | Inverse unit phases |
| N9 | \(\prod_a u_a^{p_a}=1\) | Periodic translation and phase invariance |

N5c explicitly attributes its numerical definition to the SI. N5d explicitly names the experimental sources. Neither belongs among unattributed numerical or experimental inputs.

## Premise dependency record

| Result | What it rests on | Additional unreviewed physical premises or imports required by its printed mathematics |
|---|---|---|
| N2 | N1 and finite addition | None |
| N3a | Unitarity and the eigenvector hypothesis | None |
| N3b | Unitarity and finite spectral decomposition | None |
| N4a | Real action, positive unit and unitarity | None |
| N6 | N1, N4, N5a and complex periodicity | N4 is the explicit model premise. N5b supplies the physical unit when \(s=\hbar\) is used |
| N7b | Product waves and independent transformations | None |
| N8 | Product waves and unit phases | N4 for the action-reading interpretation. N5b for the physical unit |
| N9 | Specified \(\Lambda\) and product eigenvalues | None for the conditional theorem. The particular \(\Lambda\) remains unfixed |

The textbook comparisons introduce no additional premise into these results. The exact unresolved physical identification in N9a is which trips close in the document's Geometry. The exact unspecified quantity relevant to N4 is the action assigned to a particular physical trip.

**16 items — AGREES 12 · AGREES IN A SPECIAL CASE 3 · DISAGREES 0 · SILENT 0 · THE DOCUMENT STATES NOTHING 1 · NOT COMPARED IN THIS RUN 0**

**Source-term marks used — 0**