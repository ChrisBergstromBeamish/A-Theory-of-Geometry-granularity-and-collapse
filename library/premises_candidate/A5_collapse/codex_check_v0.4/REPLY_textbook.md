# Textbook comparison of Collapse v0.4

**Scope.** I have used section 0 and the 89 numbered items N1a through N25b. I have excluded the S passages, the DIFFERENCE passages, the introductory audit history, the toy calculations and sections 8–10 as independent sources of mathematics. No external files or web sources were consulted.

The comparison distinguishes a mathematical identity shared with textbook physics from a physical identification that would require an additional premise. This distinction matters particularly for probabilities, the state following a measurement, the meaning of a step and the conservation of totals in individual outcomes.

## 1. Premises, references and comparison conventions

### The setup

The document supplies the following mathematical objects.

\[
\begin{aligned}
E&=\mathbb R\times\mathbb R^3,\qquad s=ct,\\
G&=SU(2)\times SU(3)\times U(1),\\
H&=\langle h_1,h_2\rangle,\qquad |H|=9,\\
\mathcal X&=E\times G/H,\\
\Phi&:\mathcal X\longrightarrow V.
\end{aligned}
\]

Its finite settings include the point set \(\Omega\), the option set \(O\), the mode set \(J\), the frames \(F\), the configuration \(z\), the event time \(T\), the common label \(o\), and the maps

\[
\operatorname{after}_{T,o}(z)_i
=\operatorname{component}_i(T,o,z_i).
\]

The step setting is

\[
d_c(x,t)=\|x\|+c|t|,
\qquad
A(x,t)=\sum_jr_je^{i(k_j\cdot x-\omega_jt)},
\]

\[
\operatorname{Pass}(A,\eta)
=\{(x,t):|A(x,t)|\leq\eta\}.
\]

The point \(o\in\Omega\) and the label \(o\in O\) remain distinct throughout this comparison. The step index \(n\), the coordinate \(t\), the event time \(T\) and a member of \(F\) also remain distinct.

### Premise table

| Premise | Provenance label | Reference and dependence |
|---|---|---|
| Product geometry \(E\times G/H\) | UNTRACED as a physical premise | Section 0, N8b, N11b, N17a–b, N19d |
| Chart premise for \(E\) | UNTRACED | Section 0, N11b |
| Finite sets, vectors, norms, products and maps | EXPLANATION as mathematical definitions | Section 0 |
| Occurrence and one common draw | UNTRACED as a physical premise | N1b, N5a, N7a |
| Additivity, positivity and certainty for \(h\) | UNTRACED | N1d |
| Passing successors and NEAREST | UNTRACED as physical premises | N2d–g, N9a, N25b |
| One time and one label across the history | UNTRACED | N3b, N3c, N20b |
| Identification of action with weighted volume | UNTRACED | N6c–d |
| Particle's own frame for the step | UNTRACED as a physical premise | N10a |
| Threshold on successive pairings | UNTRACED | N16d |
| Action on both parts of the geometry | UNTRACED | N17b |
| Separate dependence of the blocks | UNTRACED | N20a–b |
| Conservation of each weighted total in every outcome, and occurrence of every roll | UNTRACED as physical premises | N22b–e |
| Existence of a passing successor | UNTRACED as a physical premise | N25a–b |
| Mathematical consequences of the stated definitions and hypotheses | DERIVED, conditional on the indicated hypotheses | Individual N items |
| Textbook measurement, evolution, relativity and conservation statements | IMPORT | References below, used exclusively for comparison |

No raw observation is a premise of the numbered mathematics. The physical premises above remain distinct from the mathematical consequences established under them.

### Textbook reference key

The following abbreviations identify the places used in the individual blocks. Chapter references are sufficient where several adjoining sections supply the statement. More specific results for which I cannot identify a reliable location are marked **from memory**.

| Key | Source |
|---|---|
| **Q1** | Nielsen and Chuang, *Quantum Computation and Quantum Information*, Chapter 2, §2.1, linear algebra |
| **Q2** | Nielsen and Chuang, Chapter 2, §2.2, postulates of quantum mechanics |
| **Q3** | Nielsen and Chuang, §2.2.3 and §§2.2.5–2.2.6, general and projective measurements |
| **Q4** | Nielsen and Chuang, §§2.2.7–2.2.8, phase and composite systems |
| **Q5** | Nielsen and Chuang, Chapter 2, §2.4, statistical mixtures and reduced states |
| **Q6** | Nielsen and Chuang, Chapter 8, §8.2, general quantum processes |
| **Q7** | Nielsen and Chuang, Chapter 2, §2.6, Bell inequalities |
| **G1** | Griffiths and Schroeter, *Introduction to Quantum Mechanics*, third edition, Chapter 1 |
| **G2** | Griffiths and Schroeter, Chapter 2, stationary states and time evolution |
| **G3** | Griffiths and Schroeter, Chapter 3, mathematical formulation and statistical interpretation |
| **G4** | Griffiths and Schroeter, Chapter 4, including §4.4 on spin |
| **P** | Ross, *A First Course in Probability*, Chapters 2–4 and 6–7, probability, conditioning, discrete distributions, joint distributions and expectation |
| **F** | Feynman, *Space-Time Approach to Non-Relativistic Quantum Mechanics*, Reviews of Modern Physics **20**, 367–387 (1948) |
| **FH** | Feynman and Hibbs, *Quantum Mechanics and Path Integrals*, Chapter 2 |
| **E** | Einstein, *On the Electrodynamics of Moving Bodies* (1905), §§1–4 |
| **R** | Taylor and Wheeler, *Spacetime Physics*, second edition, Chapters 3 and 7 |
| **W** | Wald, *General Relativity*, Chapters 4, 8 and 12 |
| **C** | Goldstein, Poole and Safko, *Classical Mechanics*, third edition, Chapter 1 |
| **S** | Weinberg, *The Quantum Theory of Fields* [SOURCE TERM], Volume I, Chapters 2–3 |

### Exact textbook comparison formulas

These formulas are referenced throughout the blocks.

For a normalized quantum state \(\psi\),

\[
\langle\psi,\psi\rangle=1.
\]

A general measurement is specified by linear maps \(M_o\) satisfying

\[
\sum_oM_o^\dagger M_o=I.
\]

Its probabilities and conditional states are

\[
p(o)=\|M_o\psi\|^2,
\qquad
\psi_o=\frac{M_o\psi}{\sqrt{p(o)}}\quad(p(o)>0).
\tag{Q}
\]

For a statistical mixture \(\rho\),

\[
p(o)=\operatorname{Tr}(M_o\rho M_o^\dagger),
\qquad
\rho_o=\frac{M_o\rho M_o^\dagger}{p(o)}.
\tag{D}
\]

For an ideal projective measurement,

\[
M_o=P_o,\qquad
P_o^\dagger=P_o,\qquad
P_oP_j=\delta_{oj}P_o,\qquad
\sum_oP_o=I.
\tag{J}
\]

For a closed quantum system,

\[
\psi(t_2)=U(t_2,t_1)\psi(t_1),
\qquad U^\dagger U=I,
\tag{U}
\]

with

\[
i\hbar\frac{\partial}{\partial t_2}U(t_2,t_1)
=\mathsf H(t_2)U(t_2,t_1).
\]

Here \(\mathsf H\) denotes the Hamiltonian.

All of these are **IMPORT** for comparison. None is inserted into the document's derivations.

### Meaning of the verdicts

- **AGREES** includes an exact mathematical identity in the two settings, with its hypotheses retained.
- **AGREES IN A SPECIAL CASE** requires the stated additional identification or restriction.
- **DISAGREES** requires incompatible mathematical statements on a common domain.
- **SILENT** means textbook physics supplies no corresponding physical statement. A general theorem of mathematics can still apply.
- The two additional verdicts follow the instructions for this run.

An agreement on a conditional theorem does not establish agreement on the physical premises of that theorem.

---

# 2. The 89 individual comparisons

## N1. Occurrence and the first form of the odds

### N1a

**1. Textbook.** For mutually exclusive alternatives with amplitudes \(b_o\), conditioning on a set \(K\) of accepted alternatives gives

\[
P(o\mid K)=
\frac{\mathbf1_K(o)\|b_o\|^2}
{\sum_{j\in K}\|b_j\|^2},
\qquad \sum_{j\in K}\|b_j\|^2>0.
\]

Q3, P.

**2. AGREES.** The dictionary is

\[
K=\{o:\operatorname{passes}(o)\},\qquad
B_o=\mathbf1_K(o)b_o.
\]

Every finite collection of such vectors with positive total can also be represented as the components of a normalized vector in their orthogonal direct sum.

**3. Kind.** The squared-norm probability assignment is a postulate. The normalization after conditioning is derived from the definition of conditional probability.

### N1b

**1. Textbook.** For one measurement with mutually exclusive outcomes,

\[
\Pr\left(o\in\{j:p(j)>0\}\right)=1,
\qquad \sum_op(o)=1.
\]

A joint measurement can return one label for a composite system. Q2–Q4.

**2. AGREES IN A SPECIAL CASE.** One measurement with one joint outcome, where every block and frame in question is represented in that single outcome record. Textbook quantum mechanics makes no universal identification of one draw with an entire history \(F\).

**3. Kind.** Measurement postulate, followed by a consequence of normalization and positivity. The identification with a whole history is absent.

### N1c

**1. Textbook.**

\[
\sum_oa_o>0\iff\exists o:a_o>0,
\qquad a_o\geq0,
\]

\[
p_o=\frac{a_o}{\sum_ja_j}
\implies
0\leq p_o\leq1,\quad
\sum_op_o=1,\quad
p_o>0\iff a_o>0.
\]

Conditioning on an event of probability zero is undefined by the finite quotient formula. P, Q3.

**2. AGREES.** Set \(a_o=\|B_o\|^2\). The empty and zero cases coincide.

**3. Kind.** Derived from nonnegativity, finite summation and the definition of normalization.

### N1d

**1. Textbook.** The corresponding probability identity is

\[
h(p+q)=h(p)+h(q),\quad h\geq0,\quad h(1)=1
\Longrightarrow h(p)=p.
\]

The probability premises occur in P, Chapter 2. The exact scalar theorem is **from memory**.

**2. AGREES.** The argument applies to the same domain \([0,1]\), including irrational arguments. The dictionary is the identity.

**3. Kind.** Derived mathematical result under the three premises. Textbook quantum mechanics separately postulates the connection between the quantum state and squared-norm probabilities. The scalar theorem does not by itself establish that connection.

### N1e

**1. Textbook.** For an ideal measurement in an orthonormal basis indexed by a finite set,

\[
P_o=|o\rangle\langle o|,
\qquad
\psi_{\mathrm{after}}\sim |o\rangle,
\]

where \(\sim\) identifies a common phase. Subsequent evolution gives

\[
\psi_n(b)=\langle b|U_n|o\rangle.
\]

Q2–Q3, F.

**2. AGREES IN A SPECIAL CASE.** The basis labels must be the points of \(\Omega\), the measurement must select a one-dimensional subspace, and

\[
G_n^\tau(b,o)=\langle b|U_n|o\rangle
\]

must hold for the physical evolution. General turn-weighted sums are not automatically such maps.

**3. Kind.** Measurement postulate and evolution postulate, followed by expansion in a basis.

### N1f

**1. Textbook.**

\[
U(t,t)=I,\qquad
\langle b|I|o\rangle=\delta_{bo}.
\]

Q1–Q2, F.

**2. AGREES.** The dictionary is \(G_0^\tau=I\) and \(\psi_0^o(b)=\delta_{bo}\). The equality holds independently of the table and turn factors.

**3. Kind.** Derived from the identity map, orthonormality and zero-duration evolution.

### N1g

**1. Textbook.** Outcomes index measurement maps. In a discrete position measurement one may have

\[
o\longleftrightarrow x_o,\qquad
P_o=|x_o\rangle\langle x_o|.
\]

For a general measurement the labels need not be positions. Q3, G3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definition of a measurement and its outcome labels. The position assignment belongs to a specified measurement.

### N1h

**1. Textbook.** A discrete measurement has a specified outcome set and positive maps

\[
E_o=M_o^\dagger M_o,\qquad E_o\geq0,\qquad
\sum_oE_o=I.
\]

For a state \(\rho\), \(p(o)=\operatorname{Tr}(\rho E_o)\). Q3, Q5.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definition of a general measurement together with the probability postulate.

---

## N2. Passing and the least step

### N2a

**1. Textbook.**

\[
o\notin K,\quad P(K)>0
\implies P(o\mid K)=0.
\]

P, Chapter 3.

**2. AGREES.** The dictionary is \(K=\{o:\operatorname{passes}(o)\}\), with the positive denominator required.

**3. Kind.** Derived from conditional probability.

### N2b

**1. Textbook.**

\[
P(i\mid K)=\frac{P_i}{P(K)}
\quad(i\in K),
\qquad P(K)=\sum_{j\in K}P_j>0.
\]

Equivalently, for an accepted distribution \(Q\),

\[
Q_iP_j=Q_jP_i\quad(i,j\in K).
\]

P, Chapter 3. The cross-product characterization follows by summation.

**2. AGREES.** The dictionary is \(s=P(K)\), \(Q_i=P(i\mid K)\). Zero-probability alternatives and \(s=1\) are included.

**3. Kind.** Definition of conditional probability and a derived uniqueness result. This concerns removal of whole mutually exclusive outcomes. Removal of interfering amplitudes before their addition is a different mathematical operation.

### N2c

**1. Textbook. SILENT** on a sequence of successive collapses defined by translations

\[
s_k=\operatorname{cfg}_{k+1}-\operatorname{cfg}_k
\in\mathbb R^3\times\mathbb R
\]

of the whole wave configuration, each equipped with a physical acceptance set determined by its preceding packet.

Textbook sequential measurements instead have specified times and measurement maps. Q2–Q3.

**2. SILENT.**

**3. Kind.** No corresponding physical postulate or definition. The textbook sequential-measurement construction is a separate definition.

### N2d

**1. Textbook. SILENT** on the universal prescription

\[
s_k\in\underset{|A_k(s)|\leq\eta}{\arg\min}
\bigl(\|x\|+c|t|\bigr).
\]

Textbook quantum mechanics gives a state at a specified measurement time and probabilities for a specified measurement. Q2–Q3.

**2. SILENT.** Neither the passing-successor identification nor minimization over spacetime translations is a textbook measurement premise.

**3. Kind.** No textbook counterpart.

### N2e

**1. Textbook. SILENT** on a physical collapse length given by

\[
d_c(s_k)=\inf_{s\in\operatorname{Pass}_k}d_c(s).
\]

The corresponding general mathematical identity is

\[
s_*\in\arg\min_{s\in K}d(s)
\Longrightarrow
d(s_*)=\inf_{s\in K}d(s).
\]

**2. SILENT.** The mathematical identity applies exactly. Textbook physics supplies no corresponding collapse optimization.

**3. Kind.** Definition of an attained minimum in mathematics. No textbook physical premise.

### N2f

**1. Textbook. SILENT** on a positive attained least passing collapse step. The underlying mathematical result is

\[
K\ne\varnothing,\quad K\text{ closed},\quad 0\notin K
\Longrightarrow
0<\min_{s\in K}d_c(s)
\]

for the specified finite-dimensional norm.

**2. SILENT.** The compactness argument has no separate textbook physical counterpart identifying its minimum with a collapse step.

**3. Kind.** Mathematical consequence of continuity, closedness, finite-dimensional compactness and exclusion of the origin.

### N2g

**1. Textbook. SILENT** on the physical distinction between SUCC-OPT and NEAREST.

The general set-theoretic statement is

\[
\begin{aligned}
&\exists(s_k)_k\ 
\bigl[\forall k,\ s_k\in K_k,\ 
\exists k,\ s_k\notin\arg\min_{s\in K_k}d(s)\bigr]\\
&\iff
\exists k,\exists u,v\in K_k:\ d(u)\ne d(v),
\end{aligned}
\]

for nonempty \(K_k\) with the selections available.

**2. SILENT.** Textbook physics contains neither member of this pair of physical premises.

**3. Kind.** Mathematical consequence of the definitions of membership and minimization. It establishes the exact distinction between the document's two requirements.

### N2h

**1. Textbook. SILENT** on an absolute collapse resolution expressed as the size of an internal space \(G/H\). A specified quantum observable may have a discrete spectrum,

\[
A=\sum_a aP_a,
\]

with measurement outcomes determined by that spectrum. G3, Q3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** The spectral decomposition is mathematical. Its association with measurement outcomes is a postulate. No universal internal-space resolution is supplied.

### N2i

**1. Textbook. SILENT** on a physical step length on this particular \(E\times G/H\). Textbook quantum mechanics permits internal state spaces, for example

\[
\mathcal H=L^2(\mathbb R^3)\otimes\mathbb C^2,
\]

for a nonrelativistic particle with spin \(1/2\). G4, Q4.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definition of a system's state space using the composite-system postulate. No corresponding combined step length is specified.

### N2j

**1. Textbook. SILENT** on the threshold parameters \(\eta,\eta_{\max}\) and their connection to the document's Granularity. For two normalized pure states the textbook transition probability is

\[
P_{\psi\to\phi}=|\langle\phi,\psi\rangle|^2.
\]

Q3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Measurement postulate for the indicated projective measurement. No universal acceptance threshold follows from it.

---

## N3. One event acting on all frames

### N3a

**1. Textbook. SILENT** on an event of the type

\[
\mathbb R\times O\times W_i^F\longrightarrow W_i^F
\]

with the physical meaning of updating an entire history at one time.

The textbook state update at a measurement time is (D). Q3, Q5.

**2. SILENT.**

**3. Kind.** The textbook measurement update is a postulate. A map on a complete history is absent.

### N3b

**1. Textbook. SILENT** on one time \(T\) and one outcome \(o\) universally serving every frame of a complete history.

For successive measurements, the textbook assigns a joint distribution to a sequence,

\[
p(o_1,\ldots,o_n)
=\|M_{o_n}^{(n)}U_{n,n-1}\cdots
M_{o_1}^{(1)}U_{1,0}\psi_0\|^2.
\]

Q2–Q3.

**2. SILENT.** A particular sequence may be encoded in one composite label. The universal history premise remains additional.

**3. Kind.** The sequence formula is derived from the evolution and measurement postulates.

### N3c

**1. Textbook. SILENT** on the specified physical alternatives of one history update versus separate draws at every frame.

The finite counting identities are

\[
|\operatorname{im}f|\leq|C|,
\qquad |C^F|=|C|^{|F|}.
\]

P, Chapter 1, supplies the underlying counting principles.

**2. SILENT.** The cardinality calculation is exact under the stated injectivity condition. Textbook quantum mechanics supplies no corresponding universal choice between those two history constructions.

**3. Kind.** Elementary counting result. No physical premise about complete histories follows from it.

### N3d

**1. Textbook.** Conditional on outcome \(o\) at \(T\), with subsequent closed evolution and no intervening measurement,

\[
\rho(t')=U(t',T)\rho_oU(t',T)^\dagger,
\qquad t'>T.
\]

Textbook quantum mechanics does not assign a universal interval between successive measurements. Q2–Q3, Q5.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Derived from the measurement and evolution postulates. The measurement schedule is specified separately.

### N3e

**1. Textbook.** In ordinary continuous-time quantum mechanics,

\[
t\in\mathbb R,\qquad
\psi:\mathbb R\longrightarrow\mathcal H.
\]

For a specified sampling sequence,

\[
t_k=t_0+k\Delta t,\qquad\Delta t>0,
\]

is a possible sampling definition. G1–G2, Q2.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Choice of time parameter and, when used, definition of sampling times. The textbook does not prescribe the document's \(F\).

---

## N4. Items excluded by the author

### N4a

**1. Textbook.**

\[
p(o)=\operatorname{Tr}(\rho E_o),
\qquad
E_o=M_o^\dagger M_o.
\]

The standard measurement postulate supplies a probability distribution. It supplies no deterministic function of \(\rho\) alone selecting the individual outcome. Q3.

**2. OUT OF THE DOCUMENT'S SCOPE.**

**3. Kind.** Probability postulate.

### N4b

**1. Textbook.** For a specified measurement with outcome \(o\),

\[
\rho_o=
\frac{M_o\rho M_o^\dagger}
{\operatorname{Tr}(M_o\rho M_o^\dagger)}.
\]

For a specified transition between initial and final particle states,

\[
\mathcal A_{fi}=\langle f|\mathsf S|i\rangle.
\]

Q3, Q6, S.

**2. OUT OF THE DOCUMENT'S SCOPE.**

**3. Kind.** Measurement postulate and definition of a transition amplitude in scattering theory.

### N4c

**1. Textbook.** For a composite system with Hamiltonian

\[
\mathsf H=\mathsf H_A+\mathsf H_B+\mathsf H_{\mathrm{int}},
\]

the subsystem energy expectation satisfies, under closed evolution,

\[
\frac{d}{dt}\langle\mathsf H_A\rangle
=
\frac{i}{\hbar}\langle[\mathsf H,\mathsf H_A]\rangle
+\left\langle\frac{\partial\mathsf H_A}{\partial t}\right\rangle.
\]

G3. The measurement comparison is (D).

**2. OUT OF THE DOCUMENT'S SCOPE.**

**3. Kind.** Derived from the evolution postulate and the definition of expectation. The conditional measurement update is a postulate.

### N4d

**1. Textbook.** For a spin-\(1/2\) measurement along unit vector \(\mathbf n\),

\[
P_\pm=\frac{I\pm\mathbf n\cdot\boldsymbol\sigma}{2},
\qquad
p_\pm=\operatorname{Tr}(\rho P_\pm).
\]

For a pure state polarized along unit vector \(\mathbf m\),

\[
p_\pm=\frac{1\pm\mathbf m\cdot\mathbf n}{2}.
\]

G4, Q3.

**2. OUT OF THE DOCUMENT'S SCOPE.**

**3. Kind.** Definition of spin projections and probabilities derived from the measurement postulate and spin algebra.

---

## N5. Normalization at a collapse

### N5a

**1. Textbook.** For an exhaustive finite measurement with support

\[
C=\{o:p_o>0\},
\]

\[
\sum_{o\in C}p_o=1,\qquad
\sum_{o\notin C}p_o=0.
\]

Q3, P.

**2. AGREES.** Set \(C=\operatorname{Choice}\) at a collapse where N1b holds. The positive denominator is retained.

**3. Kind.** Derived from completeness, positivity and normalization. Within the document, occurrence supplies the nonempty support required for its quotient.

---

## N6. The second form of the odds

### N6a

**1. Textbook.** Conditioning a distribution \(p_o\) on outcome-dependent acceptance probabilities \(a_o\) gives

\[
P(o\mid\mathrm{accepted})
=\frac{p_oa_o}{\sum_jp_ja_j}.
\]

P, Chapter 3. The corresponding quantum version is obtained by a specified measurement and postselection, Q3.

**2. AGREES IN A SPECIAL CASE.** For a finite set choose a common positive scale \(\lambda\) such that

\[
a_o=\lambda m_ow_o\leq1
\]

for every \(o\), and normalize \(p_o\) initially if necessary. Then the quotient is exactly N6a. Textbook physics does not universally identify the \(w_o\) with the document's geometric factors.

**3. Kind.** Conditional probability derived from a specified acceptance experiment. The geometric interpretation of \(w_o\) has no textbook derivation here.

### N6b

**1. Textbook.** For normalized nonnegative weights,

\[
P_i=\frac{p_iw_i}{p_iw_i+R},
\qquad
\frac{\partial P_i}{\partial w_i}
=\frac{p_iR}{(p_iw_i+R)^2},
\]

with \(m_i=1\), \(p_i>0\) and all competing weights fixed. P, Chapters 2–3. The differentiation is elementary.

**2. AGREES.** The derivative is positive exactly when \(R>0\). For \(R=0\), \(P_i=1\). Positivity and support agree exactly.

**3. Kind.** Derived from normalization and differentiation. No specific physical origin for \(w_i\) is needed for this result.

### N6c

**1. Textbook.** For nonnegative weights of positive total,

\[
\frac{a_i}{\sum_ja_j}=\frac{v_i}{\sum_jv_j}
\ \forall i
\iff
a_i=\lambda v_i\ \forall i,\qquad \lambda>0.
\]

The identity follows from normalization. P, Chapter 2.

**2. AGREES.** The dictionary is

\[
a_i=\|b_i\|^2,\qquad v_i=p_iw_i,
\qquad
\lambda=\frac{\sum_Ka_i}{\sum_Kv_i},
\]

on the passing set \(K\) only.

**3. Kind.** Derived mathematical identity. A physical relation between action and volume is an additional premise.

### N6d

**1. Textbook.** For a normalized position wave in the usual nonrelativistic Euclidean setting,

\[
P(D)=\int_D|\psi(x)|^2\,d^3x.
\]

For a configuration space with a specified volume measure \(\mu\),

\[
P(D)=\int_D|\psi|^2\,d\mu,
\qquad
\int|\psi|^2\,d\mu=1.
\]

G1, G3. The general measure formulation is **from memory**. Textbook physics is silent on a universal identification with the document's multi-body \(w_o\).

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Probability postulate together with the specified state-space measure. The underlying geometry and dynamics determine which mathematical representation is being used.

### N6e

**1. Textbook. SILENT** on a physical volume factor for the document's particular \(G/H\). Mathematically, a compact homogeneous space admits an invariant probability measure,

\[
\mu(A)=\mu_G(\pi^{-1}(A)),
\]

where \(\mu_G\) is normalized invariant measure on \(G\). **From memory.**

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Mathematical result about integration on compact homogeneous spaces. It does not identify that measure with physical volume.

---

## N7. Selection from passing options

### N7a

**1. Textbook.**

\[
C=\{o:p(o)>0\}\subseteq K,\qquad
\Pr(o\notin K)=0
\]

when all excluded alternatives have zero probability and the accepted distribution is normalized. P, Q3.

**2. AGREES.** The dictionary is \(C=\operatorname{Choice}\) and \(K=\{o:\operatorname{passes}(o)\}\). At a collapse N1b supplies the drawn label.

**3. Kind.** Derived from support, normalization and the stipulated outcome space.

---

## N8. Internal resolution and lifted paths

### N8a

**1. Textbook. SILENT** on an absolute resolution limit defined by this \(G/H\). For a specified periodic coordinate of period \(L\), a single-valued scalar wave satisfies

\[
\psi(x+L)=\psi(x)
\Longrightarrow kL=2\pi n
\]

for a mode \(e^{ikx}\), \(n\in\mathbb Z\). G2, with the periodic-coordinate application **from memory**.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Derived from a specified boundary condition. The condition itself is part of the physical setup.

### N8b

**1. Textbook. SILENT** on the particular nine-element subgroup and its collapse significance.

General covering-space mathematics gives

\[
\widetilde c(1)=\widetilde c(0)h,\qquad h\in H.
\]

For the supplied subgroup,

\[
h=(\Delta^a,\zeta^{a+b}I_3,\zeta^b),
\]

the number of nonidentity factors is at least two for every \(h\ne e\).

**2. SILENT.** The exact subgroup calculation is specific to the document's geometry. Textbook quantum mechanics does not impose this subgroup on its internal states.

**3. Kind.** Mathematical consequence of the subgroup definition and path lifting. No corresponding quantum measurement premise.

---

## N9. Derivation of NEAREST

### N9a

**1. Textbook. SILENT** on deriving

\[
s_k\in\arg\min_{s\in\operatorname{Pass}_k}d_c(s)
\]

from the document's other definitions.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** No textbook counterpart.

---

## N10. The frame of the step

### N10a

**1. Textbook. SILENT** on the prescription that a least passing collapse translation must be measured in a particle's own frame.

For a massive particle with four-momentum \(p^\mu\), a rest frame satisfies

\[
p^\mu=(mc,\mathbf0).
\]

For a nonzero null four-momentum,

\[
p^\mu p_\mu=0,
\]

there is no inertial rest frame. R, Chapter 7.

**2. SILENT.** The rest-frame construction has a textbook counterpart. Its compulsory use in NEAREST has none.

**3. Kind.** Definition of a rest frame and consequence of relativistic energy-momentum kinematics.

### N10b

**1. Textbook.** For a boost of speed \(v\) in the \(x\) direction,

\[
\Delta x'=\gamma(\Delta x-v\Delta t),
\qquad
\Delta t'=\gamma\left(\Delta t-\frac{v\Delta x}{c^2}\right),
\]

\[
\gamma=\frac1{\sqrt{1-v^2/c^2}},
\qquad |v|<c.
\]

A system with future-directed timelike total four-momentum \(P^\mu\) has a centre-of-momentum frame satisfying

\[
\mathbf P'=0.
\]

Relatively moving massive particles do not possess a common individual rest frame. E §§3–4, R Chapter 7.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Lorentz transformation derived from the special-relativity premises. The centre-of-momentum frame is a definition and a consequence of timelike total momentum.

---

## N11. Collapse as a point

### N11a

**1. Textbook.** For a finite orthonormal basis indexed by configurations \(a\),

\[
P_a=|a\rangle\langle a|,
\qquad
P_a\psi/\|P_a\psi\|\sim|a\rangle.
\]

Q3. For ordinary quantum mechanics, time is ordinarily the evolution parameter in \(\psi(x,t)\). G1–G2.

**2. AGREES IN A SPECIAL CASE.** The Level 2 or Level 3 points must be used as orthogonal basis labels for a specified one-dimensional projective measurement. Textbook quantum mechanics does not universally make spacetime events or points of this quotient the basis labels.

**3. Kind.** Measurement postulate applied to a specified basis.

### N11b

**1. Textbook. SILENT** on localization at a point of this particular \(E\times G/H\) with the stated representative and chart structure.

The shared discrete identity is

\[
\langle X,\xi|X_0,\xi_0\rangle
=\delta_{(X,\xi),(X_0,\xi_0)}
\]

when those labels form an orthonormal basis. Q1.

**2. SILENT.** The point-source identity has the counterpart given in N1f. The nine representatives and impossibility of a continuous injection \(G/H\to\mathbb R^{12}\) follow from the document's subgroup and topology, with no corresponding textbook collapse geometry.

**3. Kind.** Basis identity, finite group action and invariance of domain. The latter two are mathematical results.

### N11c

**1. Textbook.** For a specified finite quantum system with a time-independent Hamiltonian,

\[
U_{ba}(\Delta t)
=\langle b|e^{-i\mathsf H\Delta t/\hbar}|a\rangle.
\]

For time dependence,

\[
i\hbar\partial_tU(t,t_0)
=\mathsf H(t)U(t,t_0),\qquad U(t_0,t_0)=I.
\]

Q2, G2. Textbook physics supplies no specific finite \(\Omega\subset E\times G/H\) or Hamiltonian on that set.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Evolution postulate and its solution once the system, basis and Hamiltonian are specified.

---

## N12. The centre

### N12a

**1. Textbook.**

\[
\langle x\rangle=\sum_iP_ix_i,
\qquad
P_i=\frac{a_i}{\sum_ja_j}.
\]

For masses \(m_i\),

\[
X_{\rm cm}=\frac{\sum_im_ix_i}{\sum_im_i}.
\]

P, Chapter 4, C, Chapter 1.

**2. AGREES.** Set \(a_i=p_iw_i\). This is exactly a weighted barycentre. Identification as a mass centre additionally requires the weights to represent masses up to a common positive factor.

**3. Kind.** Definition of an expectation or weighted centre.

### N12b

**1. Textbook.**

\[
\lambda_i\geq0,\quad\sum_i\lambda_i=1
\Longrightarrow
\sum_i\lambda_ix_i\in\operatorname{conv}\{x_i:\lambda_i>0\},
\]

\[
\sum_i\lambda_i(x_i+D)=\sum_i\lambda_ix_i+D.
\]

C, Chapter 1, P, Chapter 4. The convex-hull statement is elementary mathematics.

**2. AGREES.** The dictionary is

\[
\lambda_i=\frac{p_iw_i}{\sum_jp_jw_j}.
\]

A common \(w_i\) on the occupied support cancels exactly.

**3. Kind.** Derived from a convex combination and linearity.

### N12c

**1. Textbook. SILENT** on a physically distinguished centre in the document's \(G/H\).

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** No corresponding textbook definition.

---

## N13. The numerical histories

### N13a

**1. Textbook.** For equally spaced times, a path is affine on three samples exactly when

\[
z_2-2z_1+z_0=0.
\]

A common translation satisfies

\[
z'_j-z_j=D\quad\forall j.
\]

Elementary kinematics, **from memory**.

**2. AGREES.** The exact second differences of the two after-readings are

\[
0.52-2(0.5)-0.56=-1.04,
\]

\[
1.52-2(0.5)-0.56=-0.04.
\]

Neither is zero. The respective displacement lists are

\[
(0.44,0.5,-0.48),\qquad(0.44,0.5,0.52).
\]

Neither is constant. These are exact terminating decimals as supplied. No physical unit is specified.

**3. Kind.** Derived mathematical tests for an affine path and a translation.

### N13b

**1. Textbook. SILENT** on which of the two numerical readings the author intended.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** This is a matter of provenance, outside textbook physics.

---

## N14. Compensation at separated places

### N14a

**1. Textbook.** For two changes and no other contribution to the total,

\[
Y(T)=Y_0+d\mathbf1_{T\geq T_1}
-d\mathbf1_{T\geq T_2},
\]

\[
Y(T)=Y_0\quad\forall T
\iff T_1=T_2
\qquad(d\ne0).
\]

The underlying accounting of additive totals is in C, Chapter 1. This exact two-jump formulation is **from memory**.

**2. AGREES.** The dictionary is identical. For \(T_1<T_2\), the residual is exactly \(d\) throughout \([T_1,T_2)\). For \(T_2<T_1\), it is exactly \(-d\) throughout \([T_2,T_1)\).

The theorem retains its restriction to two compensating changes in the entire total.

**3. Kind.** Derived accounting identity. It supplies no independent prescription for synchronization between separated places or for which contributions constitute the complete total.

### N14b

**1. Textbook.** In special relativity, simultaneous separated events satisfying

\[
\Delta t=0,\qquad\Delta x\ne0
\]

have

\[
\Delta t'=-\gamma\frac{v\Delta x}{c^2}
\]

under a boost along their separation. E §3.

In general relativity, a chosen time function \(T\) defines level sets

\[
\Sigma_\tau=\{X:T(X)=\tau\}.
\]

A globally defined suitable time function requires corresponding causal conditions. W, Chapter 8.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** The first statement is derived from the Lorentz transformation. The second is a definition with geometric existence conditions. Neither supplies a universally preferred \(T^*\) for a correlated configuration.

---

## N15. Earlier frames

### N15a

**1. Textbook. SILENT** on unrestricted maps changing an arbitrary coordinate of an entire history.

For a fixed earlier measurement with recorded outcome \(a\), subsequent measurements satisfy

\[
\sum_bp(a,b)=p(a).
\]

Q3, Q6.

**2. SILENT.** N15a establishes the existence of maps in an unrestricted function type. It does not select a map that changes an actual earlier record. There is consequently no equation here contradicting the textbook marginal identity.

**3. Kind.** The document's existence result is set-theoretic. The textbook marginal identity follows from completeness of the later measurement.

### N15b

**1. Textbook.** For a recorded earlier outcome and a later measurement,

\[
p(a)=\sum_bp(a,b),
\qquad
p(a\mid b)=\frac{p(a,b)}{p(b)}
\quad(p(b)>0).
\]

If a stored record occupies orthogonal states \(|a\rangle_R\), a process preserving it satisfies

\[
\mathcal E\bigl(|a\rangle\langle a|_R\otimes\rho\bigr)
=|a\rangle\langle a|_R\otimes\rho'_a.
\]

Q3, Q5–Q6, P.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Marginalization and conditioning are probability identities. Preservation of a particular physical record is a property of the specified dynamics.

---

## N16. Pairing old and new configurations

### N16a

**1. Textbook.**

\[
A=\frac{\langle b^-,b^+\rangle}
{\|b^-\|\|b^+\|}
=
\frac{\sum_j\overline{b^-_j}b^+_j}
{\sqrt{\sum_j|b^-_j|^2\sum_j|b^+_j|^2}}
\]

for nonzero vectors in a common orthonormal basis. Q1, G3.

**2. AGREES.** The dictionary is identical, with \(Q^\pm=\|b^\pm\|^2\).

**3. Kind.** Definition of normalized complex inner product.

### N16b

**1. Textbook.** For a diagonal unitary map

\[
D_{jj}=e^{i\theta_j},
\]

\[
\frac{\langle b,Db\rangle}{\|b\|^2}
=\sum_j\frac{|b_j|^2}{\|b\|^2}e^{i\theta_j}.
\]

For momentum and energy modes the plane-wave phase is

\[
\theta_j=\frac{p_j\cdot x-E_jt}{\hbar}.
\]

G2–G3, Q1–Q2.

**2. AGREES.** Set

\[
b=b^-,\quad b^+=Db^-,
\quad k_j=p_j/\hbar,\quad\omega_j=E_j/\hbar.
\]

The equality of norms and pairing identity are exact.

**3. Kind.** Derived from unit-modulus phases and the inner product. The momentum-energy interpretation uses the corresponding textbook translation and evolution representations.

### N16c

**1. Textbook.** For complex numbers of lengths \(r_j\) with total length one,

\[
\left|\sum_jr_je^{i\theta_j}\right|\leq1,
\]

\[
\left|\sum_jr_je^{i\theta_j}\right|\geq2r_m-1.
\]

For two equal shares,

\[
|A|^2=
\frac{1+\cos(\theta_1-\theta_2)}2.
\]

Q1, G1–G2. The general lower-bound argument is the reverse triangle inequality.

**2. AGREES.** All four parts coincide exactly. In particular,

\[
r_m>\tfrac12\Longrightarrow A\ne0,
\]

and equal phases give \(|A|=1\).

**3. Kind.** Derived from complex arithmetic, normalization and triangle inequalities.

### N16d

**1. Textbook. SILENT** on a universal condition

\[
|A_k(s_k)|\leq\eta<1
\]

for successive physical collapses.

For normalized states the textbook assigns

\[
P_{\psi\to\phi}=|\langle\phi,\psi\rangle|^2
\]

to the corresponding projection. For wave superposition,

\[
\|\psi+\phi\|^2
=\|\psi\|^2+\|\phi\|^2
+2\operatorname{Re}\langle\psi,\phi\rangle.
\]

Q1, Q3, G1.

**2. SILENT.** Textbook physics supplies the pairing and interference identities. It supplies no universal threshold on the spacetime translations of successive registered configurations. A bound with \(\eta>0\) permits nonzero pairing.

**3. Kind.** The transition probability is a postulate applied to a particular measurement. The interference identity is derived algebraically.

### N16e

**1. Textbook.** In a specified common state space,

\[
A(t_1,t_2)
=\langle\psi(t_1),U(t_2,t_1)\psi(t_1)\rangle
\]

for normalized closed evolution. For a specified measurement,

\[
A_o=\frac{\langle\psi,M_o\psi\rangle}
{\sqrt{\langle\psi,M_o^\dagger M_o\psi\rangle}}
\]

when \(p(o)>0\). Q2–Q3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Derived from the state update or evolution postulate and the inner product. No universal \(\eta\) follows.

---

## N17. Domain of the collapse

### N17a

**1. Textbook. SILENT** on the collapse domain

\[
\mathcal D_P\times G/H
\]

with arbitrary observer-indexed spatial slices \(B_P(t)\).

Relativistic causal sets include

\[
J^-(P),\qquad J^+(P),
\]

and, for a worldline \(\gamma\),

\[
J^-(\gamma)=\bigcup_{P\in\gamma}J^-(P).
\]

W, Chapter 8.

**2. SILENT.** These causal sets have mathematical definitions in terms of the spacetime geometry. The document's domain is given in terms of the unspecified \(B_P(t)\).

**3. Kind.** Definitions of causal sets. No textbook identification with this collapse domain.

### N17b

**1. Textbook. SILENT** on the universal physical premise that collapse acts on both \(E\) and this \(G/H\).

A measurement on one part of a composite quantum system may have

\[
M_o=M_o^{(A)}\otimes I_B.
\]

A joint measurement may have general \(M_o\) on \(\mathcal H_A\otimes\mathcal H_B\). Q3–Q4.

**2. SILENT.** Textbook composite systems do not identify their parts with the document's two geometric factors. Acting on the joint state also does not require every measured quantity of every part to change.

**3. Kind.** Composite-system and measurement postulates.

### N17c

**1. Textbook.** A local measurement can be associated with a specified apparatus region \(\mathcal R\). Relativistic causal influence from that region is restricted by the causal future,

\[
J^+(\mathcal R)=\bigcup_{X\in\mathcal R}J^+(X).
\]

W, Chapter 8. Textbook quantum mechanics has no unique universal spacetime domain for the conditional state assignment.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definition of causal future and a separate locality premise for physical influence. The measurement region belongs to the experimental specification.

### N17d

**1. Textbook.** In flat spacetime, for an event \(P=(t_P,x_P)\), the causal past has spatial sections

\[
B^-_P(t)=
\begin{cases}
\{x:\|x-x_P\|_2\leq c(t_P-t)\},&t\leq t_P,\\
\varnothing,&t>t_P.
\end{cases}
\]

The causal future has the corresponding formula with \(t\geq t_P\).

For an asymptotically flat spacetime, the future event horizon is defined by

\[
\mathcal H^+=\partial J^-(\mathscr I^+).
\]

An observer's causal boundary can instead involve

\[
\partial J^-(\gamma_P).
\]

R, W Chapters 8 and 12.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definitions of distinct causal constructions and their geometric consequences. Equality between these boundaries is an additional mathematical question.

---

## N18. Common moves and internal attributes

### N18a

**1. Textbook.** A common translation gives

\[
(x_a+D)-(x_b+D)=x_a-x_b,
\]

and hence

\[
\|(x_a+D)-(x_b+D)\|=\|x_a-x_b\|.
\]

C, Chapter 1.

**2. AGREES.** The dictionary is identical. The result holds for every norm and every common vector \(D\).

**3. Kind.** Derived from vector subtraction and the definition of distance by a norm.

### N18b

**1. Textbook.** For specified boundary conditions and a Hamiltonian, stationary modes satisfy

\[
\mathsf H\phi_n=E_n\phi_n.
\]

For a prescribed closed periodic coordinate,

\[
\phi(u+L)=\phi(u).
\]

G2–G3. Textbook physics is silent on the tie to the document's Granularity test.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Stationary-state equation derived from time evolution. The allowed domain and boundary conditions are part of the system specification.

### N18c

**1. Textbook.** Different intrinsic attributes can be represented by spaces and maps carrying corresponding group representations,

\[
D(g_1g_2)=D(g_1)D(g_2).
\]

For composite attributes one may have

\[
\mathcal H=\mathcal H_1\otimes\mathcal H_2\otimes\cdots.
\]

Q4, G4, S Chapter 2. Textbook physics is silent on an attribute-by-attribute collapse on the specified quotient.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definitions of representations and composite-system postulate.

---

## N19. Per-space and per-dimension maps

### N19a

**1. Textbook. SILENT** on these two unrestricted classes of configuration maps as fundamental classes of collapse.

Product quantum processes can have

\[
M_{\boldsymbol o}=\bigotimes_aM_{o_a}^{(a)}.
\]

Q4, Q6.

**2. SILENT.** Dependence of a coordinate on its own input in a Cartesian product is a different condition from factorization of a linear map on a tensor product.

**3. Kind.** The textbook product construction follows from the composite-system representation. The document's two classes are set-theoretic definitions.

### N19b

**1. Textbook. SILENT** on the characterization

\[
\{\text{per-dimension maps}\}
\subsetneq
\{\text{per-space maps}\}
\]

exactly when one block contains two distinct dimensions with at least two values each, under the nonempty-configuration condition.

**2. SILENT.** The characterization is an unrestricted result about Cartesian products and functions.

**3. Kind.** Mathematical consequence of dependence on coordinates. No textbook collapse postulate.

### N19c

**1. Textbook. SILENT** on candidate reachability by the document's families of unrestricted maps.

A quantum process preparing a specified state \(\sigma\) independently of the input can be written

\[
\mathcal E(\rho)=\operatorname{Tr}(\rho)\sigma.
\]

Q6. This does not establish reachability subject to the document's block structure and candidate definitions.

**2. SILENT.** The constant-map argument applies to the specified function families for every permitted candidate set. Textbook physics does not make that argument a universal physical reachability criterion.

**3. Kind.** Set-theoretic existence result. The textbook preparation example is a mathematically defined quantum process.

### N19d

**1. Textbook. SILENT** on this particular internal quotient and its single-factor moves.

The relevant general quotient mathematics is

\[
L_k(gH)=kgH,
\]

\[
R_m(gH)=gmH
\quad\text{well defined iff}\quad
m^{-1}Hm\subseteq H.
\]

For finite \(H\), that inclusion is equality. General homogeneous-space mathematics, **from memory**.

**2. SILENT.** Applying the general criterion to the supplied subgroup gives exactly

\[
M\Delta=\Delta M,
\]

and therefore

\[
M=
\begin{pmatrix}
e^{i\alpha}&0\\
0&e^{-i\alpha}
\end{pmatrix}.
\]

Left multiplication by \((k_S,I_3,1)\) is defined for every \(k_S\in SU(2)\). These exact asymmetric possibilities have no textbook collapse counterpart on the given quotient.

**3. Kind.** Derived from equivalence classes, group multiplication and the distinct eigenvalues of \(\Delta\).

### N19e

**1. Textbook. SILENT** on which dimensions of this \(G/H\) constitute the blocks of a physical collapse.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** No corresponding textbook definition.

---

## N20. Separate dependence and joint outcomes

### N20a

**1. Textbook. SILENT** on the universal requirement

\[
z'_i=\operatorname{component}_i(T,o,z_i)
\]

for every block of a collapse on an entire history.

Textbook measurements allow general joint maps \(M_o\), including maps that do not factor into individual subsystem maps. Q3–Q4, Q6.

**2. SILENT.** The document permits a shared label whose selection can depend on the joint configuration. Its separate dependence condition alone therefore establishes neither a particular tensor-product factorization nor the absence of joint quantum correlations.

**3. Kind.** The textbook general measurement is a postulate. Particular factorizations are properties of specified measurements.

### N20b

**1. Textbook.** For a joint probability \(P\),

\[
P_1(y_1)=\sum_{y_2}P(y_1,y_2),
\qquad
P_2(y_2)=\sum_{y_1}P(y_1,y_2),
\]

\[
Y_1\text{ and }Y_2\text{ independent}
\iff
P(y_1,y_2)=P_1(y_1)P_2(y_2).
\]

A common variable \(\lambda\) produces

\[
P(y_1,y_2)
=\sum_\lambda p_\lambda
\mathbf1_{f_1(\lambda)=y_1}
\mathbf1_{f_2(\lambda)=y_2}.
\]

P, Chapters 3 and 6. Q3–Q4 supply joint quantum measurement probabilities.

**2. AGREES.** With \(T,z\) fixed, take

\[
\lambda=o,\qquad
f_i(o)=\operatorname{component}_i(T,o,z_i).
\]

The diagonal-support example in the theorem gives exactly

\[
P(y,y')=0<P_1(y)P_2(y')
\]

under its stated positivity conditions. This comparison concerns one fixed joint distribution.

**3. Kind.** Definition of independence and derived statements about joint distributions and functions of one random variable.

---

## N21. Dependence between waves

### N21a

**1. Textbook.** For a product state

\[
\rho_{AB}=\rho_A\otimes\rho_B,
\]

a measurement confined to \(A\) gives, conditional on any positive-probability outcome,

\[
\rho_{B|a}=\rho_B.
\]

For a general joint state,

\[
\rho_{B|a}
=\frac{\operatorname{Tr}_A[
(M_a\otimes I)\rho_{AB}(M_a^\dagger\otimes I)]}{p(a)}.
\]

The conditional state can depend on \(a\). The unconditioned state satisfies

\[
\sum_ap(a)\rho_{B|a}=\rho_B.
\]

Q3–Q6.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Derived from the composite-system postulate, conditional measurement update, partial trace and completeness. Spatial overlap alone does not imply a change in every other wave's probabilities.

### N21b

**1. Textbook.** For normalized weighted probabilities,

\[
P_i^\pm=\frac{a_iv_i^\pm}{\sum_ja_jv_j^\pm},
\]

one has, on \(a_i>0\),

\[
\frac{P_i^+}{P_i^-}
=\frac{v_i^+}{v_i^-}\frac{Z^-}{Z^+}.
\]

Consequently,

\[
P_i^+=P_i^-\ \forall i:a_i>0
\iff
\frac{v_i^+}{v_i^-}=\rho
\ \forall i:a_i>0.
\]

P, Chapter 2, with the characterization obtained by division.

**2. AGREES.** Set \(a_i=m_ip_i\). The support restriction, fixed mask, fixed shares, positivity and one-occupied-option case agree exactly.

**3. Kind.** Derived from normalization. It does not establish the physical origin or magnitude of the changes \(v_i^+\).

### N21c

**1. Textbook.** For separated subsystems under a local measurement, the unconditional identity is

\[
\rho'_B=\rho_B.
\]

For interacting systems, the evolution is determined by the specified joint Hamiltonian,

\[
i\hbar\partial_t\rho_{AB}
=[\mathsf H_{AB},\rho_{AB}].
\]

Quantum states can have zeros in their components or spatial wavefunctions,

\[
\exists x:\psi(x)=0.
\]

Q2–Q6, G2. Textbook physics is silent on the document's \(w_o\) everywhere on \(G/H\).

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Derived measurement and evolution results. The existence of states with nodes follows from explicit solutions of specified quantum systems.

---

## N22. Conservation in single outcomes

### N22a

**1. Textbook.** Let a measurable quantity be diagonal in a specified orthonormal basis,

\[
\mathsf Q=\sum_jq_j|j\rangle\langle j|.
\]

For a normalized state \(b\),

\[
\langle\mathsf Q\rangle_b=\sum_jq_j|b_j|^2.
\]

A rank-one basis measurement with outcome \(j\) gives

\[
c=e^{i\phi}e_j,
\qquad p(j)=|b_j|^2.
\]

G3, Q3.

**2. AGREES IN A SPECIAL CASE.** The readings \(q_j\) must be the diagonal entries of the quantity in the measurement basis, and the roll must represent a rank-one measurement outcome restricted to the accepted support. The weighted total is then the quantum expectation.

**3. Kind.** Definition of expectation and consequence of the projective measurement postulate.

### N22b

**1. Textbook.** For a time-independent conserved quantity \(\mathsf Q\) of closed evolution,

\[
[\mathsf H,\mathsf Q]=0
\Longrightarrow
U^\dagger\mathsf Q U=\mathsf Q.
\]

For an ideal measurement in the basis of \(\mathsf Q\),

\[
p(j)=|b_j|^2,\qquad
\langle\mathsf Q\rangle_{e_j}=q_j.
\]

The expectation averaged over those outcomes satisfies

\[
\sum_jp(j)\langle\mathsf Q\rangle_{e_j}
=\langle\mathsf Q\rangle_b.
\]

Textbook quantum mechanics does not require

\[
q_j=\langle\mathsf Q\rangle_b
\]

for every positive-probability measurement outcome. G3, Q2–Q3.

**2. DISAGREES.** The disagreement is exact on the common rank-one measurement setting of N22a–b.

Write

\[
\bar q=\sum_jq_j|b_j|^2.
\]

N22b, including ROLLS-OCCUR, requires

\[
\forall j:\ 
\operatorname{passes}(j)\land b_j\ne0
\Longrightarrow q_j=\bar q.
\tag{22-D}
\]

The textbook permits a normalized preparation with every occupied mode passing and

\[
\operatorname{Var}_b(\mathsf Q)
=\sum_j|b_j|^2(q_j-\bar q)^2>0,
\tag{22-Q}
\]

together with a projective measurement of that conserved quantity.

For such a preparation,

\[
(22\text{-D})\Longrightarrow
\operatorname{Var}_b(\mathsf Q)=0,
\]

in direct conflict with (22-Q).

This comparison is confined to the mathematical `Roll` setting stated in N22b. N22f leaves its application to the physical collapse unsettled.

**3. Kind.** The closed-evolution conservation result is derived from unitary evolution and commutation. The probabilities and conditional outcome states follow from the measurement postulate. Conservation of the input expectation in each individual roll is an additional document premise.

**4. Deciding observation.** Prepare a system with two distinct conserved energy readings \(E_1<E_2\), both occupied and both passing, with normalized shares \(p\) and \(1-p\), where \(0<p<1\). Use an ideal energy measurement preserving the energy eigenspaces. The exact input mean is

\[
\bar E=pE_1+(1-p)E_2,\qquad E_1<\bar E<E_2.
\]

The textbook gives

\[
\Pr(E_1)=p,\qquad \Pr(E_2)=1-p,
\qquad
\Pr(E_{\rm result}\ne\bar E)=1.
\]

The individual-total requirement in N22b gives

\[
\Pr(E_{\rm result}\ne\bar E)=0.
\]

Its occurrence requirement simultaneously requires both occupied rolls to occur. Thus the two document premises admit no joint distribution on this preparation.

The comparison can also include an ideal record with degenerate record energies, so that the measurement correlates a record with each energy without changing the energy in that branch. The distinction remains between a definite conserved eigenvalue in a branch and the input expectation across branches.

N22f and N22g leave the identification of the document's physical energy readings and complete system unspecified. The observation decides the common `Roll` comparison when those quantities are identified as above.

### N22c

**1. Textbook.** For a normalized vector and diagonal quantity,

\[
\langle\mathsf Q\rangle_{e_j}=q_j.
\]

Consequently, if every accessible basis outcome preserves the input expectation, then

\[
\forall j\in K,\quad q_j=\langle\mathsf Q\rangle_b.
\]

G3, Q3.

**2. AGREES.** The conditional implication is identical, with

\[
K=\{j:\operatorname{passes}(j),\ b_j\ne0\}.
\]

The physical premise producing the antecedent is the disagreement recorded in N22b.

**3. Kind.** Derived mathematical consequence of the expectation definition and the explicitly assumed individual equality.

### N22d

**1. Textbook.** For accessible basis outcomes,

\[
\forall j\in K,\ 
\langle\mathsf Q\rangle_{e_j}
=\langle\mathsf Q\rangle_b
\iff
\forall j\in K,\ q_j=\bar q.
\]

If all occupied modes pass,

\[
\operatorname{Var}_b(\mathsf Q)=0
\iff
q_j=\bar q\quad\forall j:b_j\ne0.
\]

G3, Q3.

**2. AGREES.** For two occupied passing modes of unequal reading, the mean lies strictly between their readings. The rank-one selection condition alone does not preserve the input mean in each outcome.

**3. Kind.** Derived from expectation, support and the nonnegativity of the squared deviations.

### N22e

**1. Textbook.** For a normalized basis eigenstate,

\[
b=e^{i\theta}e_j,
\qquad
P(j)=1,
\qquad
c=e^{i\phi}e_j,
\]

\[
\langle\mathsf Q\rangle_c
=\langle\mathsf Q\rangle_b=q_j
\]

for every quantity diagonal in that basis. Q3–Q4, G3.

**2. AGREES.** The document's weighted totals are diagonal in precisely this sense. Its phase freedom is retained.

**3. Kind.** Derived from normalization, the measurement postulate and invariance under common phase.

### N22f

**1. Textbook.** For a closed composite system, the complete quantity entering a conservation statement can include all participating parts,

\[
\mathsf Q_{\rm tot}
=\mathsf Q_A\otimes I+
I\otimes\mathsf Q_B+\mathsf Q_{\rm int},
\]

where any interaction contribution depends on the quantity and model.

For an exact initial eigenvalue \(q\),

\[
\mathsf Q_{\rm tot}\psi=q\psi,\qquad
[U,\mathsf Q_{\rm tot}]=0
\Longrightarrow
\mathsf Q_{\rm tot}U\psi=qU\psi.
\]

Q2, Q4, G3, S Chapter 3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Definition of the total in a specified physical system and derived preservation of an eigenspace under commuting evolution. The textbook distinguishes a sharp total from a general expectation.

### N22g

**1. Textbook.** For a free relativistic particle of mass \(m\),

\[
E^2=c^2|\mathbf p|^2+m^2c^4.
\]

For momentum eigenmodes,

\[
\mathbf p=\hbar\mathbf k,\qquad E=\hbar\omega.
\]

Electric charge and baryon number, where assigned to particle species \(a\), are counted by

\[
Q=\sum_aq_aN_a,\qquad
B=\sum_aB_aN_a,
\]

with antiparticle signs included in the species readings. R, S. The species-counting notation is **from memory**.

Textbook physics gives no corresponding complete assignment of these readings to the document's modes on \(E\times G/H\).

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Relativistic energy-momentum relation, translation eigenvalue definitions and specified particle quantum numbers. Whether a total is conserved depends on the stated dynamics and symmetry.

---

## N23. What is present afterwards

### N23a

**1. Textbook.** The conditional state of a specified measurement is

\[
\rho_o=\frac{M_o\rho M_o^\dagger}
{\operatorname{Tr}(M_o\rho M_o^\dagger)}.
\]

When a reported outcome combines several unresolved alternatives,

\[
\rho_o=
\frac{\sum_\alpha M_{o\alpha}\rho M_{o\alpha}^\dagger}
{\sum_\alpha\operatorname{Tr}
(M_{o\alpha}\rho M_{o\alpha}^\dagger)}.
\]

Q3, Q6.

For a one-dimensional ideal projective measurement,

\[
\rho_o=|o\rangle\langle o|.
\]

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Measurement postulate and its generalization to unresolved alternatives.

### N23b

**1. Textbook.**

For a diagonal phase change,

\[
b'_j=e^{i\theta_j}b_j
\Longrightarrow |b'_j|^2=|b_j|^2.
\]

For translation and multiplication by a position-dependent phase,

\[
\psi'(y)=e^{i\vartheta(y)}\psi(y-D),
\]

\[
\|\psi'\|_2=\|\psi\|_2,\qquad
\langle y\rangle_{\psi'}
=\langle y\rangle_\psi+D
\]

when the first moment exists.

For a one-dimensional projective outcome,

\[
c=e^{i\phi}e_j.
\]

Q1–Q3, G1–G3.

**2. AGREES.** All three mathematical statements are exact. The first concerns totals diagonal in the specified mode basis. The second preserves the translated spatial density. The third leaves one occupied mode.

These properties do not identify which transformation occurs physically.

**3. Kind.** The first two are consequences of unit-modulus multiplication and translation invariance of Lebesgue measure. The third follows from rank-one projection and normalization.

---

## N24. Survival and splitting

### N24a

**1. Textbook.** For conditional split probabilities

\[
p_k=\Pr(N=k\mid N\geq k)
\]

at reachable opportunities,

\[
S_n=\Pr(N>n)=\prod_{k=1}^{n}(1-p_k).
\]

P, Chapter 3.

**2. AGREES.** The dictionary is identical. The products remain defined after survival has reached zero, independently of arbitrary subsequent numerical factors in \([0,1]\).

**3. Kind.** Definition of conditional hazard and consequence of the multiplication identity for probabilities.

### N24b

**1. Textbook.** For a geometric distribution with \(0<p\leq1\),

\[
\Pr(N=n)=(1-p)^{n-1}p,\qquad n\geq1,
\]

\[
\Pr(N>n)=(1-p)^n,\qquad
\Pr(N<\infty)=1,\qquad
\mathbb EN=\frac1p.
\]

Also,

\[
S_n=1\ \forall n\iff p_k=0\ \forall k.
\]

P, Chapter 4.

**2. AGREES.** The same conditional chance is used at every reachable opportunity. The result includes \(p=1\) exactly.

**3. Kind.** Derived from the probability multiplication identity, geometric series and the tail-sum identity for the mean.

### N24c

**1. Textbook.** For an initial normalized state \(\psi\) evolving under a time-independent Hamiltonian, its return probability is

\[
S_{\rm return}(t)
=\left|\langle\psi,e^{-i\mathsf Ht/\hbar}\psi\rangle\right|^2.
\]

For a specified undecayed subspace with projection \(P_{\rm whole}\),

\[
S_{\rm whole}(t)
=\|P_{\rm whole}e^{-i\mathsf Ht/\hbar}\psi\|^2.
\]

These two quantities need not coincide.

A physical transition into two specified daughters has amplitude

\[
\mathcal A_{fi}=\langle f|\mathsf S|i\rangle,
\qquad
p_i^\mu=p_1^\mu+p_2^\mu
\]

when total four-momentum is conserved. G2–G3, S Chapter 3.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Derived survival probabilities from evolution and measurement. Transition amplitudes depend on the specified dynamics. No universal opportunity rate and split probability are furnished by textbook quantum mechanics.

### N24d

**1. Textbook. SILENT** on a physical splitting distance in the document's \(G/H\). For normalized quantum states, a possible distance between rays is

\[
d_{\rm FS}([\psi],[\phi])
=\arccos|\langle\psi,\phi\rangle|.
\]

The convention with this normalization is **from memory**.

**2. THE DOCUMENT STATES NOTHING.**

**3. Kind.** Mathematical definition of a distance on quantum-state rays. It is distinct from a specified physical distance between points of the document's quotient.

---

## N25. Existence of the next step

### N25a

**1. Textbook. SILENT** on the universal existence requirement

\[
\forall k,\quad
\operatorname{Pass}_k\ne\varnothing.
\]

Textbook unitary evolution, when defined for every real duration, gives

\[
\psi(t+\Delta t)=U(t+\Delta t,t)\psi(t).
\]

It does not require that any translated copy satisfy a fixed pairing threshold. Q2, G2.

**2. SILENT.** Existence of a future quantum state and existence of a passing translation are different mathematical assertions.

**3. Kind.** The textbook statement follows from the evolution postulate under its existence conditions. No matching passing-successor premise.

### N25b

**1. Textbook. SILENT** on the joint physical conclusion concerning a least passing collapse step and the permitted packet class.

The shared phase identity for a common wave vector and frequency is

\[
A(x,t)=e^{i(k\cdot x-\omega t)}
\Longrightarrow |A(x,t)|=1.
\]

G2, Q1.

**2. SILENT.** The identity implies exactly

\[
\eta<1\Longrightarrow
\operatorname{Pass}(A,\eta)=\varnothing
\]

under the document's definition. The exclusion of such packets wherever N25a applies has no corresponding textbook restriction.

The existence proof for a least passing step remains conditional on the pairing hypotheses and nonempty acceptance set.

**3. Kind.** Unit-modulus phase identity and finite-dimensional compactness argument, combined with the document's physical existence premise.

---

# 3. List A — Mathematics with no textbook physical counterpart

The following list separates the document-specific constructions from mathematical ingredients that are also used elsewhere.

| Items | Document mathematics without a corresponding textbook physical statement |
|---|---|
| Section 0, N8b, N11b, N19d | The physical geometry \(E\times G/H\) with the supplied nine-element subgroup, quotient and associated representative structure. |
| Section 0 | The wave \(\Phi:E\times G/H\to V\) with this complete argument space and unspecified value set. |
| Section 0 | The definition of a reference frame through zero work between its places. |
| Section 0, N1e–f | The general finite path construction with independent coordinate turn factors \(\prod_i\tau_i^{\operatorname{turns}_i(\gamma)}\), including its treatment of intervening zero steps. |
| N1a–b | A physical collapse option represented by an arbitrary passing label, with one draw universally serving all historical frames. |
| N1b | The full statement combining nonempty Choice, one draw and universal sharing across the entire history. |
| N1d | A separate scalar chance function subject to precisely the three named premises as the physical foundation for the odds. The mathematical uniqueness theorem itself is shared. |
| N1e, N11a–b | The unrestricted identification of a collapse with a point of a finite set of complete events or event–internal-point pairs. |
| N2c | Successive translations of the whole wave configuration in \(\mathbb R^3\times\mathbb R\) as collapse steps. |
| N2d | The acceptance set \(\{|A_k|\leq\eta\}\) as the set of physical successors. |
| N2d | The universal minimization of \(\|x\|+c|t|\) over those successors. |
| N2e–f | The attained minimum of that particular spacetime quantity as a collapse length. |
| N2g | The physical distinction between all passing successors being available and only least passing successors being taken. |
| N3a | A physical event acting on whole functions \(F\to W_i\). |
| N3b | One \(T\) and one \(o\) serving every block and frame. |
| N3c | The comparison of the two history-update constructions, with the respective bounds \(|\operatorname{Choice}|\) and \(|\operatorname{Choice}|^{|F|}\). |
| N6a–d | A universal geometric weighting \(w_o\) in collapse probabilities, including the specified one-body identification \(w=1/f\). |
| N6c | A physical identification of the action of an accepted option with a common multiple of its weighted volume. |
| N8b | The restriction that every nonclosing lifted loop in this physical internal geometry moves at least two group factors. |
| N10a | The particle's own frame as the compulsory frame for evaluating NEAREST. |
| N11b | The ninefold representative structure and local twelve-coordinate description of the internal part of a collapsed point. |
| N14a | The physical interpretation of a two-jump total on one chosen clock as a universal account of separated compensation. The two-jump identity itself is shared. |
| N15a | The unrestricted history-map type permitting a prescribed replacement at any individual frame. |
| N16d | A fixed upper bound on the overlap of translated successive registered configurations, extending to both temporal directions as specified. |
| N17a | The observer-indexed collapse domain \(\mathcal D_P\times G/H\) with arbitrary spatial sections. |
| N17b | The universal statement that a collapse acts on both parts of this geometry. |
| N19a–b | Per-space and per-dimension collapse maps defined by Cartesian coordinate dependence and the exact characterization of their unequal expressive power. |
| N19c | Reachability of every candidate through unrestricted constant maps as a physical comparison between the two families. |
| N19d | The asymmetric permissions for left and right moves of the spin factor on the document's quotient. |
| N20a | Separate input dependence of every block while sharing a single label across all blocks and frames. |
| N20b | The assignment of all varying dependence, at fixed \(T,z\), to the single collapse label for the entire configuration. Its probability identities are shared. |
| N21b | The application of the normalized-weight ratio test to geometric factors changed by another collapse. |
| N22b | Preservation of the incoming weighted expectation in every physically occurring roll combined with occurrence of every passing occupied roll. This also appears in List C. |
| N25a | Universal existence of at least one passing successor wherever collapse acts. |
| N25b | The resulting exclusion, in that setting, of packets with one common wave vector and frequency. |

### Three particularly important distinctions in List A

**1. N2g establishes a genuine additional restriction.**

For the specified acceptance sets,

\[
\mathrm{SUCC\!-\!OPT}
\Longrightarrow\mathrm{NEAREST}
\]

holds for every permitted sequence exactly when \(d_c\) is constant on each acceptance set. Where two passing lengths differ, the implication fails. Textbook quantum mechanics has no corresponding selection between those lengths.

**2. N19d distinguishes two directions of multiplication.**

With

\[
m=(M,I_3,1),
\]

the left action is always defined, while the right action is defined exactly when

\[
M\in
\left\{
\operatorname{diag}(e^{i\alpha},e^{-i\alpha}):
\alpha\in\mathbb R
\right\}.
\]

This distinction follows from the exact subgroup chosen in section 0.

**3. N20b does not impose the full set of hypotheses of a Bell comparison.**

A joint distribution at fixed settings can always be encoded by

\[
o=(y_1,y_2),\qquad
f_1(o)=y_1,\qquad f_2(o)=y_2.
\]

The additional question of whether one distribution of labels works across independently variable measurement settings is absent from the numbered mathematics.

---

# 4. List B — Textbook mathematics absent from the document

Each entry is a comparison statement. None supplies an unstated premise to the document.

## B1. The mathematical state space

Q1–Q2, Q5.

A pure state is represented by a ray of a complex Hilbert space,

\[
\psi\sim e^{i\alpha}\psi,\qquad
\langle\psi,\psi\rangle=1.
\]

A general quantum state satisfies

\[
\rho^\dagger=\rho,\qquad
\rho\geq0,\qquad
\operatorname{Tr}\rho=1.
\]

A pure state has

\[
\rho=|\psi\rangle\langle\psi|,
\qquad
\rho^2=\rho.
\]

Section 0 does not fix \(V\) or give these conditions on \(\Phi\).

## B2. What fixes the step table

Q2, G2.

For a specified time-independent Hamiltonian and time step,

\[
U=e^{-i\mathsf H\Delta t/\hbar},
\qquad
U_{ba}=\langle b|U|a\rangle.
\]

For a time-dependent Hamiltonian,

\[
U(t_2,t_1)
=\mathcal T\exp\left[
-\frac{i}{\hbar}\int_{t_1}^{t_2}\mathsf H(u)\,du
\right],
\]

where \(\mathcal T\) denotes ordering by time.

The resulting table satisfies

\[
\sum_b\overline{U_{ba}}U_{ba'}=\delta_{aa'},
\]

and the evolution composes,

\[
U(t_3,t_1)=U(t_3,t_2)U(t_2,t_1).
\]

The system's Hamiltonian must itself be specified. Textbook quantum mechanics does not determine a unique table from the finite set alone.

The document does not state these conditions for its \(U\) or \(G_n^\tau\).

## B3. Composition of path sums

F, FH, Q2.

For a finite basis and ordinary repeated evolution,

\[
\langle b|U^n|a\rangle
=
\sum_{x_1,\ldots,x_{n-1}}
U_{bx_{n-1}}\cdots U_{x_1a}.
\]

Consequently,

\[
G_{n+m}(b,a)
=\sum_cG_m(b,c)G_n(c,a).
\]

The turn-weighted construction has an additional issue at a join. For two concatenated paths \(\gamma_1,\gamma_2\),

\[
\operatorname{turns}_i(\gamma_2\circ\gamma_1)
=
\operatorname{turns}_i(\gamma_1)
+\operatorname{turns}_i(\gamma_2)
+\chi_i,
\]

where \(\chi_i=1\) precisely when the last nonzero sign of the first path and the first nonzero sign of the second path both exist and differ.

Its weight therefore includes the additional factor

\[
\prod_i\tau_i^{\chi_i}.
\]

Ordinary composition on the endpoint set alone does not follow for unrestricted turn factors. The document does not assert that it does.

## B4. Meaning of a sum over continuously many paths

F, FH, Trotter, *On the Product of Semi-Groups of Operators* [SOURCE TERM], Proceedings of the American Mathematical Society **10**, 545–551 (1959).

For a particle in a potential,

\[
\mathsf H=\frac{\mathbf p^2}{2m}+V(\mathbf x),
\]

a suitable product-limit theorem gives, under its domain and convergence hypotheses,

\[
e^{-i\mathsf Ht/\hbar}
=
\operatorname*{s-lim}_{N\to\infty}
\left(
e^{-i\mathbf p^2t/(2mN\hbar)}
e^{-iV(\mathbf x)t/(N\hbar)}
\right)^N.
\]

Here the strong limit means convergence on each state vector.

For the free particle in three spatial dimensions and positive duration \(t\),

\[
K_0(x_b,t;x_a,0)
=
\left(\frac{m}{2\pi i\hbar t}\right)^{3/2}
\exp\left(\frac{im|x_b-x_a|^2}{2\hbar t}\right).
\]

A time-sliced expression for the potential problem is

\[
\begin{aligned}
K_N={}&
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{3N/2}
\int_{\mathbb R^{3(N-1)}}\prod_{j=1}^{N-1}d^3x_j\\
&\times
\exp\left[
\frac{i}{\hbar}
\sum_{j=0}^{N-1}
\left(
\frac{m|x_{j+1}-x_j|^2}{2\epsilon}
-\epsilon V(x_j)
\right)
\right],
\end{aligned}
\]

with

\[
\epsilon=t/N,\qquad x_0=x_a,\quad x_N=x_b.
\]

The finite-\(N\) expression is a splitting construction. Equality with exact evolution is a limit statement under the required hypotheses. The oscillatory integrals require a specified mathematical interpretation. There is no general prescription to add one ordinary complex number for each member of an uncountable path set.

The document's setting remains finite.

## B5. Relativistic descriptions when speeds are not small

R, S, Dirac, *The Quantum Theory of the Electron*, Proceedings of the Royal Society A **117**, 610–624 (1928).

The exact free-particle energy relation is

\[
E^2=m^2c^4+c^2|\mathbf p|^2.
\]

For the positive-energy massive branch,

\[
E=\sqrt{m^2c^4+c^2|\mathbf p|^2}.
\]

The exact kinetic energy is

\[
K=\sqrt{m^2c^4+c^2|\mathbf p|^2}-mc^2.
\]

The nonrelativistic expression satisfies the limit

\[
\lim_{|\mathbf p|/(mc)\to0}
\frac{K}{|\mathbf p|^2/(2m)}=1.
\]

For a free scalar relativistic wave,

\[
\left(
\frac1{c^2}\partial_t^2-\nabla^2+
\frac{m^2c^2}{\hbar^2}
\right)\phi=0.
\]

For a free spin-\(1/2\) wave,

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
\{\alpha_i,\alpha_j\}=2\delta_{ij}I,\quad
\{\alpha_i,\beta\}=0,\quad \beta^2=I.
\]

The document supplies plane-wave phases and no corresponding dispersion or evolution equation.

## B6. Backward coordinate-time steps

Q2, G2, Feynman, *The Theory of Positrons*, Physical Review **76**, 749–759 (1949).

For ordinary reversible quantum evolution,

\[
U(t_1,t_2)=U(t_2,t_1)^\dagger.
\]

For a time-independent Hamiltonian,

\[
U(-\Delta t)=e^{+i\mathsf H\Delta t/\hbar}
=U(\Delta t)^\dagger.
\]

This is inverse evolution.

In the relativistic propagator description, a time-ordered fermionic two-point function has the structure

\[
\begin{aligned}
S_F(x-y)
={}&\theta(x^0-y^0)
\langle0|\psi(x)\bar\psi(y)|0\rangle\\
&-\theta(y^0-x^0)
\langle0|\bar\psi(y)\psi(x)|0\rangle,
\end{aligned}
\]

with conventions for overall factors varying between texts. The second term carries the antiparticle contribution in the usual positive-energy interpretation.

These two textbook uses of reversed time ordering do not assign a universal meaning to a signed coordinate step in an arbitrary finite path.

The document does not connect its \(n\), negative coordinate-\(t\) steps and physical measurement ordering.

## B7. Outcomes and measurement completeness

Q3.

For general discrete outcomes,

\[
E_o\geq0,\qquad
\sum_o E_o=I,\qquad
p(o)=\operatorname{Tr}(\rho E_o).
\]

For measurable sets \(D\) of continuous outcomes,

\[
E(D)\geq0,\qquad E(\mathcal O)=I,
\]

\[
E\left(\bigcup_nD_n\right)=\sum_nE(D_n)
\]

for pairwise disjoint \(D_n\), with the corresponding weak convergence,

\[
P(D)=\operatorname{Tr}[\rho E(D)].
\]

The document normalizes option weights and does not provide a corresponding state-independent measurement completeness condition.

## B8. Probabilities before and after conditioning

P, Q3.

For a specified accepted set \(K\),

\[
P(K)=\sum_{o\in K}P(o),
\]

\[
P(o\mid K)=\frac{P(o)}{P(K)}
\quad(o\in K).
\]

Keeping rejected events as physical outcomes gives

\[
P(\mathrm{rejected})=1-P(K).
\]

The document states the accepted distribution. It does not specify an external population of attempted measurements with rejected records.

For coherent alternatives the textbook instead gives

\[
P(b)=\left|\sum_aA_{ba}\right|^2
=\sum_a|A_{ba}|^2
+2\operatorname{Re}\sum_{a<a'}A_{ba}\overline{A_{ba'}}.
\]

Removing amplitudes from this sum need not preserve the ratios of the probabilities at different destinations. N2b concerns removal of whole options.

## B9. The state after a measurement

Q3, Q5, Q6.

For a single resolved outcome,

\[
\rho_o=
\frac{M_o\rho M_o^\dagger}{p(o)}.
\]

For an unread measurement,

\[
\rho'=\sum_oM_o\rho M_o^\dagger.
\]

For an ideal measurement of a degenerate observable,

\[
\mathsf A=\sum_a aP_a,
\]

the ideal conditional update is

\[
\rho_a=\frac{P_a\rho P_a}{\operatorname{Tr}(\rho P_a)}.
\]

A second immediate ideal measurement of the same quantity gives

\[
P(a'\mid a)=\delta_{aa'}.
\]

If \(\operatorname{rank}P_a>1\), a pure input can retain a superposition within the selected subspace.

The document gives several mathematical forms in N23b and leaves the physical form unspecified in N23a. The individual mechanism remains outside N4a–d.

## B10. Continuous position measurements

G1, G3.

In the Euclidean position representation,

\[
P(X\in D)=\int_D|\psi(x)|^2\,d^3x.
\]

For a finite region \(D\) of positive probability, an ideal yes-or-no position measurement can give

\[
\psi_D(x)=
\frac{\mathbf1_D(x)\psi(x)}
{\sqrt{\int_D|\psi(u)|^2\,d^3u}}.
\]

The continuous position kernel satisfies

\[
\langle x|x'\rangle=\delta^{(3)}(x-x').
\]

A point has zero Lebesgue measure,

\[
P(X=x_0)=0
\]

for an ordinary square-integrable position density.

A formal exact position ket is a generalized state. The finite Kronecker delta of N1f is an ordinary normalized vector on its finite set. The two mathematical settings are distinct.

## B11. When and where a measurement takes place

Q2–Q3, Q6.

A specified sequence of measurements at

\[
t_1<t_2<\cdots<t_n
\]

has joint probability

\[
p(o_1,\ldots,o_n)
=\operatorname{Tr}(K\rho_0K^\dagger),
\]

\[
K=M_{o_n}^{(n)}
U(t_n,t_{n-1})\cdots
M_{o_1}^{(1)}U(t_1,t_0).
\]

For a specified apparatus interaction,

\[
\mathsf H(t)=
\mathsf H_S+\mathsf H_A+\mathsf H_{\rm int}(t).
\]

An idealized measurement correlation can have

\[
U(|a\rangle|R_0\rangle)=|a\rangle|R_a\rangle,
\qquad
\langle R_a|R_b\rangle=\delta_{ab}.
\]

The textbook measurement postulate takes a measurement as part of the physical specification. It does not supply a universal intrinsic tick, a universal spacetime threshold or a unique trigger for every measurement.

The document does not supply the corresponding measurement schedule, interaction or state-to-record relation.

## B12. Sharp conservation, expectation conservation and individual outcomes

G3, Q2–Q3, S.

For a time-independent quantity \(\mathsf Q\),

\[
\frac d{dt}\langle\mathsf Q\rangle
=\frac i\hbar\langle[\mathsf H,\mathsf Q]\rangle.
\]

When \([\mathsf H,\mathsf Q]=0\),

\[
\langle\mathsf Q\rangle_t=\langle\mathsf Q\rangle_0.
\]

More strongly, the distribution of its spectral readings is preserved under the closed evolution,

\[
U^\dagger P_qU=P_q.
\]

For an initial sharp total,

\[
P_{q_0}\psi=\psi,
\]

a transition preserving that total satisfies

\[
P_qU\psi=0\quad(q\ne q_0).
\]

For scattering,

\[
[\mathsf S,\mathsf Q]=0
\Longrightarrow
(q_f-q_i)\langle f|\mathsf S|i\rangle=0
\]

between eigenstates of \(\mathsf Q\).

For an input spanning different eigenvalues, individual projection outcomes instead have

\[
\Pr(q)=\langle\psi,P_q\psi\rangle,
\]

with

\[
\sum_qq\,\Pr(q)=\langle\mathsf Q\rangle_\psi.
\]

These are separate exact textbook statements. The document's N22b identifies the incoming weighted mean with the required reading in every accessible roll.

## B13. Local conservation and transport between separated places

W, Chapter 4. For the flat-spacetime integral form, **from memory**.

For a locally conserved density and current,

\[
\partial_t\rho+\nabla\cdot\mathbf j=0.
\]

For a fixed spatial region \(V\),

\[
\frac d{dt}\int_V\rho\,d^3x
=-\int_{\partial V}\mathbf j\cdot\mathbf n\,dS.
\]

Thus for a complete additive accounting with an intermediate contribution,

\[
Y_{\rm tot}(T)=Y_A(T)+Y_B(T)+Y_{\rm between}(T),
\]

\[
\Delta Y_A(T)+\Delta Y_B(T)+\Delta Y_{\rm between}(T)=0.
\]

In general relativity the local energy-momentum relation is

\[
\nabla_\mu T^{\mu\nu}=0.
\]

A conserved current can be obtained from a suitable spacetime symmetry,

\[
J^\mu=T^{\mu\nu}\xi_\nu,
\qquad
\nabla_{(\mu}\xi_{\nu)}=0
\Longrightarrow
\nabla_\mu J^\mu=0
\]

for symmetric \(T^{\mu\nu}\).

An arbitrary curved spacetime need not supply a global timelike symmetry or a corresponding conserved global energy of this form.

N14a specifies exactly two changes in the entire total. It does not assume or derive a spatial transport equation.

## B14. Events at separated places

Q3–Q7, E, W. The explicit relativistic commutation statement is also in S, with the detailed location **from memory**.

For local measurements on distinct tensor factors,

\[
[M_a\otimes I,I\otimes N_b]=0.
\]

Their joint probability is

\[
p(a,b)=\operatorname{Tr}
\bigl[\rho_{AB}(E_a\otimes F_b)\bigr].
\]

Completeness gives

\[
\sum_bp(a,b)=\operatorname{Tr}
\bigl[\rho_{AB}(E_a\otimes I)\bigr].
\]

For spacelike-separated compatible local quantities,

\[
(x-y)^2<0
\Longrightarrow
[A(x),B(y)]=0
\]

using signature \((+,-,-,-)\).

The textbook therefore distinguishes joint correlations, conditional assignments and changes in locally available unconditional probabilities.

The document does not state these three relationships for its labelled collapses.

## B15. Dependence across different measurement settings

Q7. Clauser, Horne, Shimony and Holt, Physical Review Letters **23**, 880–884 (1969).

For two parties with settings \(a,a'\) and \(b,b'\), outcomes in \(\{-1,+1\}\), a common probability distribution \(\rho(\lambda)\) independent of those settings, and locally determined outcomes,

\[
A=A(a,\lambda),\qquad B=B(b,\lambda),
\]

one obtains

\[
|E(a,b)+E(a,b')+E(a',b)-E(a',b')|\leq2.
\]

For the spin singlet,

\[
E(\mathbf a,\mathbf b)=-\mathbf a\cdot\mathbf b,
\]

and suitable settings give exactly

\[
2\sqrt2.
\]

N20a–b do not state setting independence of the common label or a joint distribution covering all four setting combinations. The textbook inequality and its quantum comparison therefore cannot be applied directly to those items.

## B16. Time ordering and earlier records

Q3, Q6, P.

For sequential measurement records,

\[
p(a,b)=\operatorname{Tr}
\left(N_bUM_a\rho M_a^\dagger U^\dagger N_b^\dagger\right),
\]

\[
\sum_bp(a,b)
=\operatorname{Tr}(M_a\rho M_a^\dagger).
\]

Conditioning on a later outcome gives

\[
p(a\mid b)=\frac{p(a,b)}{\sum_{a'}p(a',b)}.
\]

The conditional distribution concerning the earlier measurement can differ from its original marginal. The marginal identity remains exact.

N15a proves that the document's function type admits arbitrary replacements at individual frames. N15b leaves the physical treatment of records unspecified.

## B17. Quantum bounds on a change of state

Mandelstam and Tamm, *The Uncertainty Relation Between Energy and Time in Non-relativistic Quantum Mechanics* (1945). The following overlap form is associated with Fleming, *A Unitarity Bound on the Evolution of Nonstationary States* (1973), **from memory**.

For normalized closed evolution with time-independent Hamiltonian and finite energy variance,

\[
\Delta E=
\sqrt{\langle\mathsf H^2\rangle-\langle\mathsf H\rangle^2},
\]

\[
\arccos|\langle\psi(0),\psi(t)\rangle|
\leq\frac{\Delta E\,|t|}{\hbar}.
\]

For a state reaching overlap at most \(\eta\), with \(\Delta E>0\),

\[
|t|\geq\frac{\hbar\arccos\eta}{\Delta E}.
\]

For orthogonality,

\[
|t|\geq\frac{\pi\hbar}{2\Delta E}.
\]

This textbook result bounds the time required for the stated change under the specified evolution. It gives neither universal attainment of the bound nor compulsory collapse at its first attainment.

N2d instead requires an attained minimum of a combined spatial and temporal quantity over an acceptance set.

## B18. Decay and survival

G2–G3, S, Khalfin, *Contribution to the Decay Theory of a Quasi-Stationary State* (1958), **from memory** for the long-time result.

For a normalized initial state with energy probability measure \(\mu_\psi\),

\[
A(t)=\int e^{-iEt/\hbar}\,d\mu_\psi(E),
\qquad
S_{\rm return}(t)=|A(t)|^2.
\]

For finite energy variance,

\[
\lim_{t\to0}
\frac{1-S_{\rm return}(t)}{t^2}
=\frac{(\Delta E)^2}{\hbar^2}.
\]

For an exactly constant continuous hazard \(\lambda>0\),

\[
\frac{dS}{dt}=-\lambda S,\qquad S(0)=1
\]

gives

\[
S(t)=e^{-\lambda t}.
\]

For independent equal-duration intervals with constant conditional split chance \(p\), \(0<p<1\),

\[
(1-p)^n=e^{-\lambda n\tau}
\iff
\lambda=-\frac{\ln(1-p)}{\tau}.
\]

This equality is exact on the sampled times \(t=n\tau\).

For a nontrivial quantum preparation with the usual lower-bounded energy spectrum, a strictly exponential return probability for all positive times is excluded under the hypotheses of the spectral results on long-time decay.

N24a–b give a discrete survival theorem. They do not postulate a universal exponential return probability or identify a continuous-time hazard.

## B19. Relativistic decay kinematics

R, S Chapter 3.

For a parent of mass \(M\) at rest decaying into two daughters of masses \(m_1,m_2\), with conserved four-momentum,

\[
Mc^2=E_1+E_2,\qquad
\mathbf p_1+\mathbf p_2=0,
\]

\[
E_i^2=c^2|\mathbf p_i|^2+m_i^2c^4.
\]

Consequently,

\[
E_1=\frac{M^2+m_1^2-m_2^2}{2M}c^2,
\]

\[
E_2=\frac{M^2+m_2^2-m_1^2}{2M}c^2,
\]

\[
|\mathbf p_1|=|\mathbf p_2|
=
\frac{c}{2M}
\sqrt{
[M^2-(m_1+m_2)^2]
[M^2-(m_1-m_2)^2]
}.
\]

The positive-energy decay channel requires

\[
M\geq m_1+m_2.
\]

These statements specify kinematic possibilities. The transition probability additionally depends on the dynamics.

The document gives no corresponding daughter momentum, mass or transition-amplitude assignment.

## B20. Causal boundaries and observer dependence

W, Chapters 8 and 12.

For a specified asymptotic future,

\[
\mathcal B=M\setminus J^-(\mathscr I^+),
\qquad
\mathcal H^+=\partial J^-(\mathscr I^+).
\]

For an observer worldline \(\gamma_P\),

\[
\mathcal C_P=\partial J^-(\gamma_P).
\]

The two constructions use different target sets. Their equality would require

\[
\partial J^-(\gamma_P)=\partial J^-(\mathscr I^+).
\]

For two observers, equality of their own causal boundaries would require

\[
\partial J^-(\gamma_P)=\partial J^-(\gamma_Q).
\]

Neither equality follows from the definitions alone.

N17a supplies a family of sets indexed by \(P\). N17d supplies no equation for their spatial slices. Consequently the numbered mathematics provides neither equality nor inequality between its boundaries and these textbook constructions.

---

# 5. List C — Exact contradictions with textbook statements

## C1. N22b — Individual preservation of an incoming expectation

**There is one direct contradiction in the numbered mathematics on an explicitly comparable domain.**

### Textbook statement

For a rank-one measurement of a conserved diagonal quantity,

\[
p_j=|b_j|^2,\qquad
q_{\rm after}=q_j.
\]

For the incoming state,

\[
\bar q=\sum_jp_jq_j.
\]

The textbook permits

\[
\sum_jp_j(q_j-\bar q)^2>0.
\]

Its exact average identity is

\[
\sum_jp_jq_j=\bar q.
\]

### Document statement

N22b requires every occurring outcome to satisfy

\[
\operatorname{wtotal}(q,c)
=\operatorname{wtotal}(q,b).
\]

It also requires every passing occupied roll to occur. Therefore N22c gives

\[
q_j=\bar q
\quad\forall j:\operatorname{passes}(j)\land b_j\ne0.
\]

### Exact contradiction

On the common domain where all occupied modes pass,

\[
\boxed{
\begin{aligned}
\text{Document N22b:}\quad&
\sum_jp_j(q_j-\bar q)^2=0,\\
\text{Textbook permits:}\quad&
\sum_jp_j(q_j-\bar q)^2>0.
\end{aligned}}
\]

The equality and strict inequality cannot hold for the same state and readings.

### Exact agreement domain

When all occupied modes pass, the individual equality and textbook outcomes agree exactly when

\[
\operatorname{Var}_b(\mathsf Q)=0.
\]

When some occupied modes do not pass, the document's requirement is precisely

\[
q_j=\bar q
\quad\forall j\in K,
\qquad
K=\{j:\operatorname{passes}(j),\ b_j\ne0\}.
\]

This condition uses the incoming mean over the entire input, including occupied modes outside \(K\).

### Physical scope

The comparison concerns the mathematical setting explicitly defined in N22a–e. N22f leaves its physical replacement and complete accounting unspecified. The mathematical disagreement is established within the stated comparison domain. Its extension to the eventual physical form of the Collapse is not established by the numbered mathematics.

## Statements that do not supply further contradictions

The following distinctions are necessary to keep List C exact.

| Items | Why no additional contradiction follows |
|---|---|
| N1b, N3a–c | One label for a history does not specify the joint distribution for a sequence of actual textbook measurements. |
| N2d, N16d, N25a–b | The existence and minimization requirements apply to the document's own passing configurations. The correspondence between those configurations and arbitrary textbook preparations is unspecified. |
| N6a–c | A geometric weighting changes probabilities relative to unweighted shares when the relevant factors differ. N6c separately gives the exact condition under which the squared-norm formula and weighted formula agree. The physical relation remains unspecified. |
| N10a | The particle frame prescription is absent from textbook collapse theory. The document gives no transformation between frames with which to establish incompatible predictions. |
| N11a–b | A finite point-source identity is compatible with finite orthogonal basis states. A continuous exact-position measurement would be a different mathematical setting. |
| N14a | Two-jump conservation on a named clock is an exact identity. N14b does not assert universal simultaneity across inertial frames. |
| N15a | Existence of a history map that changes an earlier value does not assert that the physical map changes an observed earlier record. |
| N17a–d | Observer-indexed domains do not establish that the domains differ, coincide or equal a particular event horizon. |
| N19d | The quotient permits some single-factor transformations and excludes others. No textbook transformation on this same physical quotient is specified for comparison. |
| N20a–b | Fixed-setting joint distributions do not entail the setting-independence and locality assumptions needed for a Bell contradiction. |
| N21a–c | Universal change of other waves' probabilities is not asserted as established mathematics. N21b derives an exact condition for change. |
| N23b | The three transformations are compared as mathematical possibilities. No universal physical outcome form is selected. |
| N24a–b | The geometric survival distribution is conditional on constant opportunity probabilities. The document makes no all-time exponential claim for a named quantum preparation. |

---

# 6. List D — Textbook mathematics used without identifying it as textbook physics

This list distinguishes shared mathematical content from physical provenance. The occurrence of a familiar formula does not establish that its author obtained it from a particular textbook.

## D1. Squared complex amplitudes as probabilities

**Items:** Section 0, N1a, N1c, N2a–b, N5a, N7a, N22a.

The shared assignment is

\[
P_o=
\frac{\sum_i|b_{oi}|^2}
{\sum_{j,i}|b_{ji}|^2}
\]

on the accepted support.

This is the finite squared-norm probability form used in textbook quantum measurement, Q3. Within the document, N1a defines the odds and N1d proves a scalar uniqueness theorem under explicit premises. The separate identification of squared amplitudes as physical shares remains load-bearing wherever that interpretation is used.

**Provenance assessment:** IMPORT as a textbook comparison. The document's independent physical derivation of the squared-amplitude identification is UNTRACED within the supplied items.

## D2. Normalization and conditioning

**Items:** N1c, N2a–b, N5a, N6a–c, N7a, N21b.

\[
P(o\mid K)=
\frac{\mathbf1_K(o)P_o}{\sum_{j\in K}P_j}.
\]

P, Chapters 2–3.

**Provenance assessment:** Shared probability mathematics. Its use as a mathematical normalization identity is DERIVED from the definitions. The physical identification of \(K\) is separate.

## D3. Additivity of mutually exclusive probabilities

**Item:** N1d.

\[
h(p+q)=h(p)+h(q),
\qquad p,q\geq0,\quad p+q\leq1.
\]

P, Chapter 2.

**Provenance assessment:** The document explicitly marks the three scalar premises UNTRACED. The conclusion \(h(p)=p\) is DERIVED under them.

## D4. Path amplitudes as sums of products

**Items:** Section 0, N1e–f, N11a–b.

\[
G_n(b,a)=
\sum_{\gamma:a\to b}
\prod_{k=1}^nU(\gamma(k),\gamma(k-1)).
\]

F, FH, Q2.

**Provenance assessment:** The ordinary finite sum-of-products construction is shared. The independent coordinate turn factors are an additional document construction. The finite zero-step identity is DERIVED.

## D5. A point-source basis state

**Items:** N1e–f, N11a–b.

\[
\psi_0^o(b)=\delta_{bo}.
\]

Q1–Q3.

**Provenance assessment:** Shared finite-basis mathematics. Its interpretation as the physical result of collapse requires the identification described in N1e and N11a.

## D6. Weighted centres and first moments

**Items:** N12a–b, N23b(ii).

\[
\bar x=\sum_iP_ix_i,
\qquad
\bar x=
\frac{\int x|\psi(x)|^2\,d^3x}
{\int|\psi(x)|^2\,d^3x}.
\]

C, P, G1.

**Provenance assessment:** Shared definitions of a weighted centre and a position expectation. The use of \(p_iw_i\) as the physical weights requires its own identification.

## D7. Complex inner products and normalized overlaps

**Items:** N16a–c.

\[
A=\frac{\langle b^-,b^+\rangle}
{\|b^-\|\|b^+\|}.
\]

Q1, G3.

**Provenance assessment:** Shared mathematical definition. Its use as a physical comparison between successive collapse configurations is UNTRACED in the supplied mathematics.

## D8. Plane-wave phases

**Items:** Section 0, N16b–d, N25b.

\[
e^{i(k\cdot x-\omega t)}.
\]

G2–G3.

**Provenance assessment:** The complex exponential is mathematical. Its interpretation as a spatial and temporal wave mode is shared with textbook physics. The document does not import the corresponding textbook dispersion relation.

## D9. Invariance of squared amplitudes under phase changes

**Items:** N16b, N23b(i).

\[
|e^{i\theta_j}b_j|^2=|b_j|^2.
\]

Q1, Q4.

**Provenance assessment:** DERIVED from complex arithmetic. Independent changes in relative phase can change other measurement probabilities, while preserving precisely the document's diagonal totals.

## D10. Translation of spatial probability density

**Item:** N23b(ii).

\[
|\psi'(y)|^2=|\psi(y-D)|^2,
\]

\[
\int|\psi'|^2=\int|\psi|^2,\qquad
\bar y'=\bar y+D.
\]

G1, G3.

**Provenance assessment:** DERIVED from translation invariance of the stated measure and unit-modulus multiplication.

## D11. Expectation of a diagonal quantity

**Items:** N22a–e, N23b(i).

\[
\operatorname{wtotal}(q,b)
=\sum_jq_j|b_j|^2
=\langle b,\mathsf Qb\rangle
\]

when

\[
\mathsf Q=\operatorname{diag}(q_1,\ldots,q_{|J|}).
\]

G3.

**Provenance assessment:** The mathematical expression is exactly the textbook expectation in a diagonal basis. N22a identifies its own physical provenance as UNTRACED. The use of that expression as the conserved total of each individual event is the separate issue in List C.

## D12. Rank-one projection

**Items:** N22a–e, N23b(iii).

\[
c_j\ne0,\qquad
|c_j|^2=1,\qquad
c_\ell=0\quad(\ell\ne j).
\]

Equivalently,

\[
c=e^{i\phi}e_j.
\]

Q3.

**Provenance assessment:** The `Roll` outcome form coincides mathematically with a rank-one projective outcome. N22f explicitly identifies its retired physical status. Its occurrence in the mathematical comparisons remains relevant.

## D13. Joint distributions and statistical independence

**Item:** N20b.

\[
P(y_1,y_2)=P_1(y_1)P_2(y_2)
\]

as the condition for independence.

P, Chapter 6.

**Provenance assessment:** Shared probability definition. The comparison with independent separate draws is DERIVED.

## D14. Conditional survival and geometric waiting times

**Items:** N24a–b.

\[
S_n=\prod_{k=1}^n(1-p_k),
\qquad
\mathbb EN=\frac1p
\]

in the constant-chance case.

P, Chapters 3–4.

**Provenance assessment:** Shared probability mathematics. The physical opportunity process and values of the split chances are unspecified.

## D15. Additive conservation accounting

**Item:** N14a.

\[
Y_{\rm tot}=\sum_aY_a.
\]

C, Chapter 1.

**Provenance assessment:** The two changes in N14a are explicitly assumed in its definition of \(Y(T)\). The cancellation result is DERIVED. Identification of those two contributions as the whole physical accounting would be an additional premise.

## D16. Group names and physical attributes

**Items:** Section 0, N8b, N18c, N19d.

\[
SU(2),\qquad SU(3),\qquad U(1).
\]

These groups also occur in textbook descriptions of intrinsic quantum attributes and particle interactions. S, Chapter 2, with the particular particle-physics assignments **from memory**.

**Provenance assessment:** The groups are mathematical objects. Their association with specified physical attributes needs independent provenance. The document's subgroup \(H\), quotient \(G/H\) and permitted single-factor actions are additional constructions.

---

# 7. Premise audit and exact limits of the comparison

## Physical premises carrying the results

The following table records which statements supply physical content beyond shared mathematics. A reference to author acceptance establishes the document's chosen premise. It does not constitute a derivation from the three objects.

| Items | Physical premise | What depends on it | Audit disposition |
|---|---|---|---|
| N1b | Nonempty Choice and one common draw at a collapse | N5a, N7a and physical occurrence | UNTRACED as a derivation. Retained as the stated model premise. |
| N1d | Additivity, nonnegativity and certainty for the scalar chance function | \(h(p)=p\) | UNTRACED premises. Conditional theorem DERIVED. |
| N2d | Passing successors and least passing length | N2e, physical application of N2f, N2g | UNTRACED physical premises. N2g distinguishes them exactly. |
| N3b | One time and label for all frames | Full-history interpretation of N3a–c | UNTRACED formalization. |
| N6c–d | Proportionality of action and weighted volume | Equality of both physical probability assignments | UNTRACED. The necessary and sufficient condition is DERIVED. |
| N10a | Evaluation in the particle's own frame | Physical evaluation of NEAREST | UNTRACED as a derivation. |
| N16d | Successive pairing threshold | Passing sets and successor restriction | UNTRACED physical identification. |
| N17b | Action on both geometric parts | Physical scope of collapse | UNTRACED as a derivation. |
| N20a | Separate dependence of each block | N20b at fixed \(T,z\) | UNTRACED physical premise. Conditional result DERIVED. |
| N22b | Equality of the incoming and outgoing weighted total in each event, with all rolls occurring | N22c and the contradiction in List C | UNTRACED individual-event premise. Exact conditional consequence DERIVED. |
| N25a | Nonempty passing set wherever collapse acts | N25b and successor existence | UNTRACED physical premise. Conditional packet restriction DERIVED. |

**Textbook imports carrying the document's mathematical deductions:** none required for the algebraic deductions as deductions from their printed definitions and premises.

**Textbook imports carrying this comparison:** Q1–Q7, G1–G4, P, F, FH, E, R, W, C, S and the specifically named papers in List B. They establish the comparison side exclusively.

**Raw observations carrying the comparison:** none. The proposed comparison experiment in N22b is a discriminator, not a reported measurement.

## General relativity comparison

The numbered mathematics touches three precise relativistic questions.

### 1. Simultaneity

The special-relativity comparison premise is

\[
\Delta t'=\gamma\left(
\Delta t-\frac{v\Delta x}{c^2}
\right).
\]

For nonzero separation along the boost direction, equality of clock readings in one inertial frame ceases to imply equality in another exactly when

\[
v\Delta x\ne0.
\]

N14a establishes simultaneous compensation in its named two-jump accounting. N14b leaves the inter-site clock identification unspecified. A comparison of clocked onsets at separated sites by relatively moving observers would bear on the distinction once the document assigns its clock readings.

### 2. Local versus complete additive accounting

The local relativistic comparison premise is

\[
\nabla_\mu T^{\mu\nu}=0.
\]

N14a instead supplies an explicitly complete two-jump total. Equality at every reading requires simultaneous compensation for precisely that total.

A measurement resolving both participant changes together with any intermediate contributions would distinguish the relevant accounting possibilities. No spatial transport equation occurs in N14a.

### 3. Causal boundaries

The two textbook constructions are

\[
\partial J^-(\mathscr I^+)
\quad\text{and}\quad
\partial J^-(\gamma_P).
\]

Their equality is a geometric condition requiring a derivation for the specified spacetime and observer. N17a introduces observer-indexed domains. N17d leaves the corresponding boundary equation unspecified.

The supplied numbered mathematics therefore gives no location at which the textbook event-horizon construction and the document's observer boundary can yet be compared numerically. The relevant comparison would use the reachability of signals from specified emission events to the specified observer histories and asymptotic destination.

---

# Appendix D. Open Gaps and What Is Required to Close Each

This appendix records only matters within the numbered mathematical scope. N4a–d are excluded.

| Exact open question | Why it matters | Current mathematical status | What would establish the missing identification |
|---|---|---|---|
| N1g–h, N11c. Relation of labels, points, modes and the finite table | Determines whether the odds and point-source statements describe the same physical outcomes | Separate finite sets and valid formulas on each | A specified relation between \(O,\Omega,J\), their amplitudes and the physical reading of \(U\) |
| N2h–j, N8a, N9a, N16e. Meaning of the acceptance test | Determines which configurations pass and which translations enter NEAREST | Exact minimization and existence results conditional on the pairing and acceptance hypotheses | A mathematical identification of the physical pairing, acceptance threshold and the relation to Granularity |
| N2i, N24d. Internal part and size of a displacement | Determines what a step or separation means in the complete geometry | A four-coordinate step and the separate quotient structure | A specified mathematical description of displacement and comparison of points in the complete geometry |
| N3d–e. Relation between \(F,t,T\) and the step index | Determines the temporal meaning of the history and successive steps | Each object is separately defined to the extent stated | The correspondence between the time labels and the quantities that determine their intervals |
| N6d–e, N21a–c. Geometric weights | Determines whether the odds coincide and whether another collapse changes them | Exact proportionality and ratio tests | A derivation of the weights for the stated configurations, including their changes between the two compared situations |
| N10b, N14b. Multiple particles and separated clocks | Determines the frame of NEAREST and the physical meaning of simultaneous compensation | One particle frame premise and one-clock two-jump identity | The relation between the named clocks, between relatively moving participants and between their step descriptions |
| N12c. Internal centre | Determines whether a centre has a specified internal meaning | Spatial weighted centre only | A mathematical definition identifying the intended internal quantity, if one is used |
| N13b. Third numerical reading | Determines which exact numerical history is intended | Both arithmetic readings evaluated | Provenance resolving the intended number |
| N15b. Earlier records | Determines which history changes correspond to changes of physical records | Existence of maps in the event type | The mathematical correspondence between the histories and the readings being compared |
| N17c–d. Observer domain | Determines where the event acts and whether different observers have different boundaries | Family of sets \(B_P(t)\) | A derivation or specification of those sets for the observers and geometry under comparison |
| N18b–c, N19e, N20c. Internal attributes and block split | Determines the meaning of separate dependence on \(G/H\) | Exact product-map and quotient results | Identification of the blocks, their variables and their relation to the quotient |
| N22f–g. Physical conservation readings | Determines the physical reach of the individual-outcome comparison in List C | Exact results on `Roll`, with physical replacement unsettled | The readings of the conserved totals on the actual modes and the complete system to which they apply |
| N23a. Physical outcome form | Determines which of the mathematical properties in N23b describe the physical outcome | Three conditional results, with no selected form | Identification of the outcome form on the physical state space. The excluded mechanism is outside this comparison. |
| N24c. Survival, stability and separation of daughters | Determines the survival prediction for a specified parent | Exact discrete survival identity and constant-chance theorem | The correspondence between a named preparation, its opportunity sequence, its conditional split chances and its observed survival quantity |

---

## Final assessment

The most consequential exact divergence occurs in **N22b**, where the document's individual-outcome preservation of an incoming weighted expectation and its requirement that every occupied passing roll occur jointly force the face condition of N22c. Textbook quantum mechanics permits nonzero variance of a conserved quantity in the incoming state and individually resolved outcomes carrying different eigenvalues.

The strongest document-specific constructions without a textbook physical counterpart are **NEAREST, the threshold-defined successor set, the common complete-history event, the particular internal quotient and its asymmetric single-factor moves, and the universal existence of a passing successor**.

The shared mathematics includes normalization and conditioning, the scalar additivity theorem, finite point-source identities, weighted centres, normalized overlaps, phase identities, the two-jump accounting theorem, joint probability identities, diagonal expectations, rank-one outcome mathematics and geometric survival probabilities.

The distinction between those three classes is exact within the supplied mathematical scope.

**89 items — AGREES 26 | AGREES IN A SPECIAL CASE 5 | DISAGREES 1 | SILENT 22 | THE DOCUMENT STATES NOTHING 31 | OUT OF THE DOCUMENT'S SCOPE 4**

**Source-term marks written — 2**