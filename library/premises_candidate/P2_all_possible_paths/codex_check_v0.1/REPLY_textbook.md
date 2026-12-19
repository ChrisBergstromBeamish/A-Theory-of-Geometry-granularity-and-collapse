# Premise 2 — Mathematical comparison with textbook physics

## Scope and method

I have examined section 0 and all 42 mathematical items, including M9.0 and M8a. I have excluded every S sentence and every DIFFERENCE line.

The setup, in the document's words, is **“every set is finite”**, with **“Ω, a finite nonempty set: the points”** and **“U : Ω × Ω → ℂ, the step table”**. The continuum calculations in M12, M14 and M15 are examined in their separately stated domains.

Three distinctions determine several verdicts.

- An identity derived from matrix algebra can agree exactly with textbook mathematics even when its physical interpretation has no textbook counterpart.
- A textbook theory that uses a more restricted class of matrices supplies a special case of a more general mathematical construction.
- Two theories with different starting premises contradict each other only where they make incompatible statements about the same object under the same conditions.

References are given from existing knowledge without external lookup. Where I cannot confidently identify a chapter, section or original paper, I write **from memory**. The Wen experiment is available here only through the supplied account.

## Premise table and law audit

| Premise or law | Label | Source and status |
|---|---|---|
| Finite sets, signed steps, complex tables | EXPLANATION | Section 0. Mathematical setting. |
| Path amplitudes multiply and alternative amplitudes add | IMPORT | Feynman, 1948, and Feynman and Hibbs, Chapter 2. Physical use requires the amplitude postulates. |
| Normalized squared amplitudes give probabilities | IMPORT | Born's probability prescription. Physical use requires the measurement postulate. |
| Nonzero steps in both directions in every coordinate | UNTRACED | M2b and M11b. Independent model premise. |
| Independent complex turn factors | UNTRACED | M5a. Mathematical parameters whose general physical origin is unspecified. |
| Symmetric unitary forward evolution | IMPORT | Section 2. A restricted class of textbook quantum evolution. |
| Inverse evolution for negative time steps, with equal coefficients | UNTRACED | M11c as a combined physical construction. Inverse evolution itself has a textbook source. |
| Schrödinger equation | IMPORT | M12a. Schrödinger, 1926. |
| Nearest-neighbour probability current | IMPORT | M13c. Explicitly identified in the document as textbook mathematics. |
| Optical quadratic phase | IMPORT | M14. Fresnel propagation, with the experimental attribution supplied by M3f. |
| Experimental camera readings | OBSERVED | M3f and M10e, as reported in the supplied account. The raw readings are unavailable here. |
| Algebraic identities and bounds | DERIVED | Conditional on their displayed mathematical hypotheses. No additional physical premise is needed to establish the identities themselves. |

The physical laws labelled IMPORT or UNTRACED remain identified on the law list. Their use below is for comparison or for identifying the exact dependencies of an equation. No derivation from Geometry, Granularity and Collapse is supplied in the material under examination.

No item introduces a spacetime metric, Einstein field equation, event horizon or observer-dependent causal boundary. Consequently, none establishes a point at which a premise of general relativity ceases to hold. The relativistic comparisons below concern quantum mechanics, relativistic mechanics and quantum field theory.

---

# 1. Item-by-item comparison

## M1

**1. THE TEXTBOOK'S STATEMENT**

For a finite basis \(X\), a history with \(n\) transitions is specified by

\[
(x_0,x_1,\ldots,x_n)\in X^{n+1}.
\]

Consequently,

\[
|\mathrm{Path}_n|=|X|^{n+1}.
\]

With both endpoints specified and \(n\geq1\), there are \(|X|^{n-1}\) intermediate sequences.

Source — Feynman and Hibbs, *Quantum Mechanics and Path Integrals*, Chapter 2, finite time slicing.

**2. VERDICT — AGREES**

Dictionary:

\[
X\leftrightarrow\Omega,\qquad
x_k\leftrightarrow\gamma(k).
\]

The indexing and counting mathematics are identical. Textbook time slicing additionally associates the index with prescribed times. The abstract counting does not require that association.

**3. KIND**

Definition, followed by elementary counting.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M2a

**1. THE TEXTBOOK'S STATEMENT**

**SILENT** on precisely these two general support definitions for an arbitrary antisymmetric function \(\delta_i\).

Related textbook mathematics distinguishes positive and negative coordinate increments,

\[
\Delta x_i=x_i'-x_i,
\]

and defines support restrictions such as

\[
K_{\mathrm{ret}}(t',t)=0\qquad(t'<t).
\]

Source — retarded Green functions, from memory.

**2. VERDICT — SILENT**

The document's definitions include arbitrary signed steps and require strict positivity for every supported transition in the forward-only case. The related retarded condition alone does not impose that strict condition at equal times.

**3. KIND**

The related textbook statements are definitions of coordinate differences and retarded support.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M2b

**1. THE TEXTBOOK'S STATEMENT**

There are two relevant textbook constructions.

For ordinary Schrödinger time slicing,

\[
t_0<t_1<\cdots<t_M,
\qquad
\Delta t_k>0.
\]

For a relativistic particle described using an independent parameter \(s\), a worldline is

\[
x^\mu=x^\mu(s),
\]

and the path integral can include histories with either sign of

\[
\frac{dx^0}{ds}.
\]

For example, in units \(\hbar=c=1\) and signature \(+---\), the free scalar proper-time representation contains

\[
\frac{i}{p^2-m^2+i0}
=
\int_0^\infty
e^{is(p^2-m^2+i0)}\,ds.
\]

The corresponding fixed-\(s\) position kernel has nonzero support for both signs of \(x'^0-x^0\).

Sources — Feynman and Hibbs, Chapter 2. Schwinger, “On Gauge Invariance and Vacuum Polarization,” 1951. Feynman, “An Operator Calculus Having Applications in Quantum Electrodynamics,” 1951.

**2. VERDICT — AGREES IN A SPECIAL CASE**

The special case is relativistic parameterized propagation with the path index corresponding to an independent evolution parameter and \(t=x^0/c\) an integrated coordinate.

Ordinary fixed-time Schrödinger propagation instead has

\[
\Delta t_k>0.
\]

No general textbook postulate requires both signs of nonzero transition in **every** coordinate of every finite configuration space, including arbitrary internal coordinates.

**3. KIND**

The fixed-time ordering is part of the definition of the time-sliced propagator. The proper-time construction follows from the relativistic propagator and its integral representation.

**4. DECIDING OBSERVATION**

Not applicable to the mathematical special-case agreement. The universal support premise supplies no particular transition probabilities by itself.

---

## M2c

**1. THE TEXTBOOK'S STATEMENT**

For an ordered time slicing,

\[
U((x',k'),(x,k))
=
\delta_{k',k+1}K_{k+1}(x',x).
\]

Thus,

\[
U((x',k'),(x,k))\ne0
\Longrightarrow
t_{k'}-t_k=t_{k+1}-t_k>0.
\]

Source — Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES**

The dictionary is the identity on \(x,k,t_k,K_k\). The enlarged matrix is the block representation of the ordered sequence of kernels.

**3. KIND**

Derived from the prescribed ordering of times and the definition of the block matrix.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M3a

**1. THE TEXTBOOK'S STATEMENT**

For a specified sequence of intermediate alternatives,

\[
\mathcal A[x_0,\ldots,x_n]
=
\prod_{k=1}^{n}
\langle x_k|\widehat U_k|x_{k-1}\rangle .
\]

The empty product is \(1\).

Sources — Feynman, “Space-Time Approach to Non-Relativistic Quantum Mechanics,” 1948. Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES**

\[
\phi_U[\gamma]\leftrightarrow\mathcal A,
\qquad
U(\gamma(k),\gamma(k-1))
\leftrightarrow
\langle x_k|\widehat U_k|x_{k-1}\rangle.
\]

**3. KIND**

The physical multiplication of successive amplitudes is an amplitude-composition postulate. Its matrix form follows by inserting intermediate basis states.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M3b

**1. THE TEXTBOOK'S STATEMENT**

For indistinguishable alternatives,

\[
K(b,a)=
\sum_{x_1,\ldots,x_{n-1}}
\prod_{k=1}^{n}K_k(x_k,x_{k-1}),
\]

where \(x_0=a,\ x_n=b\).

Source — Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES**

\[
G_n(b,a)\leftrightarrow K(b,a).
\]

The sum includes every intermediate sequence, including sequences whose product vanishes.

**3. KIND**

Physical superposition is a postulate. The displayed finite sum is its application to the sequence of alternatives.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M3c

**1. THE TEXTBOOK'S STATEMENT**

\[
\langle b|\widehat U^{\,n}|a\rangle
=
\sum_{x_1,\ldots,x_{n-1}}
U(b,x_{n-1})\cdots U(x_1,a).
\]

Also,

\[
\widehat U^0=I.
\]

Sources — Nielsen and Chuang, *Quantum Computation and Quantum Information*, §2.1, matrix multiplication and resolutions of the identity. Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES**

\[
G_n(b,a)=(U^n)(b,a).
\]

No unitarity, symmetry or positivity assumption is required for this equality.

**3. KIND**

Derived from matrix multiplication.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M3d

**1. THE TEXTBOOK'S STATEMENT**

For a nonzero state vector \(|\Psi\rangle\),

\[
P(b)=
\frac{\langle\Psi|b\rangle\langle b|\Psi\rangle}
{\langle\Psi|\Psi\rangle}.
\]

For

\[
|\Psi\rangle=U^n|a\rangle,
\]

this becomes

\[
P(b|a)=
\frac{|\langle b|U^n|a\rangle|^2}
{\langle a|(U^n)^\dagger U^n|a\rangle}.
\]

Source — Nielsen and Chuang, §2.2, measurement postulate.

**2. VERDICT — AGREES**

\[
Z_n(a)=\langle a|(U^n)^\dagger U^n|a\rangle.
\]

The equality is exact for every nonzero resulting vector.

For closed unitary evolution, the additional textbook statement is \(Z_n(a)=1\). For a nonunitary operation, the normalized expression can represent a conditional probability.

**3. KIND**

Born probability postulate and normalization.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M3e

**1. THE TEXTBOOK'S STATEMENT**

\[
\left|\sum_j A_j\right|^2
=
\sum_j|A_j|^2+
2\sum_{j<l}|A_j||A_l|
\cos(\theta_j-\theta_l),
\]

where \(A_j=|A_j|e^{i\theta_j}\).

Source — Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, Volume I, Chapter 30, and Volume III, Chapters 1–3.

**2. VERDICT — AGREES**

\[
A_j\leftrightarrow z_j.
\]

For equal moduli, the expression reduces exactly to the document's second identity.

**3. KIND**

Derived from complex multiplication and conjugation.

The physical interpretation as interference additionally uses the squared-amplitude probability prescription.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M3f

**1. THE TEXTBOOK'S STATEMENT**

Feynman's path-amplitude prescription includes

\[
\phi_j=Ae^{iS_j/\hbar},
\qquad
P=\left|\sum_j\phi_j\right|^2
\]

with appropriate normalization.

For the free nonrelativistic particle in one spatial dimension,

\[
K(x',t+\epsilon;x,t)=
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{1/2}
\exp\left[
\frac{im(x'-x)^2}{2\hbar\epsilon}
\right],
\qquad \epsilon>0.
\]

Its modulus is independent of \(x,x'\).

Sources — Feynman, 1948. Feynman and Hibbs, Chapters 2 and 3. Wen and others, *Science Advances* 12(35), eaeh1011 (2026), equations (2)–(5), according to the supplied account.

**2. VERDICT — AGREES IN A SPECIAL CASE**

The common-modulus statement holds for the free quadratic kernel with fixed time increments and common normalization. The document's finite optical realization is a particular experimental implementation of that mathematical form.

Arbitrary textbook transition tables need not satisfy

\[
|\phi_j|=|\phi_l|.
\]

The reported experimental numbers are observations or reconstructed quantities, rather than universal predictions of the amplitude postulates.

The supplied account gives \(98.5\%\), \((8.17\pm3.50)\%\), \(4.45\%\), \(94.4\%\), \(94.9\%\), \(17.4\%\), \(18.0\%\) and \(94.7\%\). The two printed values \(94.4\%\) and \(94.9\%\) remain distinct. Their origin cannot be resolved from the supplied mathematics.

**3. KIND**

Amplitude postulates, an exactly derived free-particle kernel, optical propagation theory and reported experimental observations.

The reconstructed \(K\) and calculated \(\phi_j\) depend on the measurement reconstruction and multiplication procedure.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M4

**1. THE TEXTBOOK'S STATEMENT**

In the one-dimensional relativistic checkerboard construction, successive spatial directions satisfy

\[
s_k\in\{+1,-1\},
\]

and the number of direction reversals is

\[
R=\sum_{k=1}^{n-1}[s_{k+1}\ne s_k].
\]

Source — Feynman and Hibbs, Chapter 2, Problem 2-6, relativistic checkerboard paths.

**2. VERDICT — AGREES IN A SPECIAL CASE**

When every step moves in the coordinate,

\[
R=\operatorname{turns}_i(\gamma).
\]

The general operation that deletes zero increments before comparing signs extends that particular checkerboard definition.

**3. KIND**

Definition of the reversal count in the checkerboard representation.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M5a

**1. THE TEXTBOOK'S STATEMENT**

In the relativistic checkerboard construction, a path with \(R\) reversals receives a factor of the form

\[
\phi[\gamma]\propto
\left(\frac{imc^2\epsilon}{\hbar}\right)^R,
\]

with the sign of \(i\) depending on the evolution and spinor convention.

In a convention obtained directly from the first-order Dirac evolution expansion, the corresponding reversal factor is

\[
-\frac{imc^2\epsilon}{\hbar}.
\]

The continuum Dirac result concerns the limit of the construction.

Source — Feynman and Hibbs, Chapter 2, Problem 2-6.

**2. VERDICT — AGREES IN A SPECIAL CASE**

The dictionary for a single reversing spatial coordinate is

\[
\tau_x\leftrightarrow
\frac{imc^2\epsilon}{\hbar}
\]

in the first convention, with all other turn factors equal to \(1\).

The textbook construction does not supply the general family

\[
\prod_{i\in\iota}\tau_i^{\operatorname{turns}_i(\gamma)}
\]

with independently adjustable complex factors for every coordinate, including \(t\).

**3. KIND**

The checkerboard weighting is a representation of a particular relativistic evolution equation. Its physical parameters come from that equation.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M5b

**1. THE TEXTBOOK'S STATEMENT**

**SILENT** on the values of the document's independent parameters \(\tau_i\), including \(\tau_t\).

The ordinary product of measured kernels is

\[
\prod_k K_k(x_k,x_{k-1}),
\]

which contains no independently specified turn multiplier.

Source — Feynman and Hibbs, Chapter 2.

**2. VERDICT — SILENT**

The absence of an additional multiplier can be represented by \(\tau_i=1\). It does not determine the values of parameters in another construction.

The checkerboard parameter in M5a belongs to a specified Dirac representation and supplies no general determination of \(\tau_t\).

**3. KIND**

The ordinary product is amplitude composition. There is no corresponding general textbook parameter determination.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M6

**1. THE TEXTBOOK'S STATEMENT**

A directed quantum walk can be written on

\[
\mathcal H_{\mathrm{position}}\otimes
\mathcal H_{\mathrm{direction}}.
\]

In a one-dimensional two-direction representation,

\[
\Psi_k(x)=
\begin{pmatrix}
\psi_k^+(x)\\
\psi_k^-(x)
\end{pmatrix},
\]

with evolution of the form

\[
\psi_{k+1}^{d'}(x')
=
\sum_{x,d}
W((x',d'),(x,d))\psi_k^d(x).
\]

Sources — Feynman and Hibbs, Chapter 2, Problem 2-6. Aharonov, Davidovich and Zagury, “Quantum Random Walks,” 1993.

**2. VERDICT — AGREES IN A SPECIAL CASE**

When every transition moves in the coordinate and an initial direction has already been supplied, the document's construction reduces to a two-direction transfer matrix.

In the document's full construction,

\[
D=\{+,-,\varnothing\},
\]

with

\[
d'=d\quad\text{when }s=0,
\]

and an initially empty direction register.

The exact three-state update, its empty-direction sector, and its arbitrary \(\tau\) are additional specifications.

There is a second distinction. The final summation in M6 is coherent:

\[
G_n^\tau=\sum_{d'}(W^n)_{(b,d'),(a,\varnothing)}.
\]

A textbook measurement that ignores an orthogonal direction register instead gives a probability proportional to

\[
\sum_{d'}|\psi_{d'}(b)|^2.
\]

Coherent summation corresponds to a specified projection onto a superposition of direction states.

**3. KIND**

The extended state space is a representation. Its propagation follows from matrix multiplication. Its physical measurement probabilities require the measurement postulate.

**4. DECIDING OBSERVATION**

Not applicable to the transfer-matrix special case.

---

## M7a

**1. THE TEXTBOOK'S STATEMENT**

For a closed sequence of transitions,

\[
x_m=x_0,
\qquad
z=\prod_{k=1}^m K(x_k,x_{k-1}).
\]

The scalar self-reproduction condition after a round trip is

\[
z=1.
\]

For nonzero scalar amplitude this is equivalently

\[
|z|=1,\qquad \arg z=2\pi q,\quad q\in\mathbb Z.
\]

Source — optical resonator round-trip conditions, Siegman, *Lasers*, from memory.

**2. VERDICT — AGREES**

The document's \(z\) is the complex round-trip multiplier.

The condition includes both modulus and phase.

**3. KIND**

Definition of exact scalar self-reproduction.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M7b

**1. THE TEXTBOOK'S STATEMENT**

For repeated identical round trips,

\[
A_r=z^rA_0.
\]

Source — multiple-beam interference, Hecht, *Optics*, Chapter 9.

**2. VERDICT — AGREES**

For \(A_0=1\),

\[
A_r=\phi_U[\lambda^r]=z^r.
\]

**3. KIND**

Derived from multiplication of successive identical factors.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M7c

**1. THE TEXTBOOK'S STATEMENT**

For \(R\) equally phased successive contributions with phase increment \(\alpha\),

\[
\sum_{r=0}^{R-1}e^{ir\alpha}
=
e^{i(R-1)\alpha/2}
\frac{\sin(R\alpha/2)}{\sin(\alpha/2)}
\]

when \(\alpha\notin2\pi\mathbb Z\). At \(\alpha\in2\pi\mathbb Z\), the sum is \(R\).

Source — *The Feynman Lectures on Physics*, Volume I, Chapter 30.

**2. VERDICT — AGREES**

With \(z=e^{i\alpha}\),

\[
|1-z|=2|\sin(\alpha/2)|.
\]

The textbook expression gives exactly

\[
|S_R(z)|\leq\frac{2}{|1-z|}.
\]

It also gives the exact finite cancellation condition

\[
S_R(z)=0
\iff
z^R=1,\quad z\ne1.
\]

**3. KIND**

Derived from the finite geometric series.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M7d

**1. THE TEXTBOOK'S STATEMENT**

An exactly self-reproducing state of a round-trip operator satisfies

\[
C|\psi\rangle=|\psi\rangle.
\]

More generally, a mode of that operator satisfies

\[
C|\psi\rangle=\lambda|\psi\rangle.
\]

Source — optical resonator eigenmode theory, Fox and Li, “Resonant Modes in a Maser Interferometer,” 1961. Exact self-reproduction convention, from memory.

**2. VERDICT — AGREES**

The document defines the eigenvalue-\(1\) subspace,

\[
\ker(C-I).
\]

The broader textbook category of eigenmodes also includes \(\lambda\ne1\).

**3. KIND**

Definition of exact self-reproduction and the eigenvector equation.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M7e

**1. THE TEXTBOOK'S STATEMENT**

For unitary \(C\), the mean ergodic theorem gives

\[
\lim_{R\to\infty}
\frac1R\sum_{r=0}^{R-1}C^r
=P_{\ker(I-C)}
\]

in the strong operator topology.

In finite dimension, spectral decomposition gives exactly

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r-P
\right\|
=
\max_{\mu\ne1}
\left|
\frac{1-\mu^R}{R(1-\mu)}
\right|
\]

when the complement is nonempty.

Source — von Neumann, “Proof of the Quasi-Ergodic Hypothesis,” 1932, for the mean ergodic result. Finite-dimensional spectral theorem, Nielsen and Chuang, §2.1.

**2. VERDICT — AGREES**

With

\[
g=\min_{\mu\ne1}|1-\mu|,
\]

the exact expression implies

\[
\|E_R\|\leq\frac{2}{Rg}.
\]

The finite-dimensional hypothesis supplies the positive spectral separation when the complement is nonempty.

**3. KIND**

Derived from the unitary spectral theorem and the geometric sum.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M8

**1. THE TEXTBOOK'S STATEMENT**

For a discrete rank-one projective measurement with outcome \(o\),

\[
P_o=|o\rangle\langle o|,
\]

\[
|\psi\rangle\longmapsto
\frac{P_o|\psi\rangle}
{\sqrt{\langle\psi|P_o|\psi\rangle}}.
\]

For an outcome of nonzero probability, the resulting state is \(|o\rangle\) up to an overall phase. Subsequent evolution gives

\[
\psi_n(b)=\langle b|\widehat U_n|o\rangle.
\]

Source — Lüders, “Über die Zustandsänderung durch den Meßprozeß,” 1951. Nielsen and Chuang, §2.2.

**2. VERDICT — AGREES IN A SPECIAL CASE**

The matching case is a complete rank-one measurement in the basis indexed by \(\Omega\), followed by an evolution whose kernel is \(G_n^\tau\).

The identification

\[
\text{collapse}=o\in\Omega
\]

for the entire event-and-internal-coordinate space is an additional physical identification.

Textbook projection can also leave a multidimensional subspace,

\[
\operatorname{rank}P_o>1.
\]

**3. KIND**

Measurement postulate, followed by evolution from the resulting state.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M8a

**1. THE TEXTBOOK'S STATEMENT**

For an orthonormal discrete basis,

\[
\langle b|o\rangle=\delta_{bo},
\qquad
\widehat U(0)=I.
\]

Source — Nielsen and Chuang, §§2.1–2.2.

**2. VERDICT — AGREES**

\[
\psi_0^o(b)=\delta_{bo}.
\]

The equality holds for any chosen discrete basis, irrespective of how many labels specify a basis element.

**3. KIND**

Derived from orthonormality and identity evolution.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M9.0

**1. THE TEXTBOOK'S STATEMENT**

For a time-independent real symmetric Hamiltonian,

\[
H^\dagger=H,\qquad H^T=H,
\]

\[
V=e^{-iH\epsilon/\hbar},
\]

\[
V^\dagger=V^{-1},\qquad V^T=V.
\]

Writing \(V=C+iS\),

\[
C=\cos(H\epsilon/\hbar),
\qquad
S=-\sin(H\epsilon/\hbar).
\]

Therefore,

\[
C^2+S^2=I,\qquad CS=SC.
\]

Source — Sakurai and Napolitano, *Modern Quantum Mechanics*, Chapter 2, time evolution. Matrix spectral calculus, Nielsen and Chuang, §2.1.

**2. VERDICT — AGREES**

The dictionary is exact.

In finite dimension the converse representation also exists. Commuting real symmetric \(C,S\) can be simultaneously diagonalized by a real orthogonal matrix. Their joint eigenvalues satisfy

\[
c_j^2+s_j^2=1.
\]

Choosing real angles with \(c_j+is_j=e^{-i\alpha_j}\) constructs a real symmetric \(H\) for any fixed \(\epsilon>0\).

**3. KIND**

Derived from unitarity, symmetry and the spectral theorem.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M9a

**1. THE TEXTBOOK'S STATEMENT**

For \(A=Hn\epsilon/\hbar\),

\[
\frac{e^{-iA}+e^{iA}}2=\cos A.
\]

For real \(H\),

\[
\cos A=\operatorname{Re}(e^{-iA}).
\]

Source — matrix functions and spectral calculus, Nielsen and Chuang, §2.1. Harmonic evolution, Sakurai and Napolitano, Chapter 2.

**2. VERDICT — AGREES**

\[
V^n=e^{-iA},\qquad V^{-n}=e^{iA}.
\]

The reality assertion concerns the matrix. Its action on a general complex vector need not produce a real vector.

**3. KIND**

Derived from the matrix exponential and the real-Hamiltonian hypothesis.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M9b

**1. THE TEXTBOOK'S STATEMENT**

**SILENT** on this exact general definition of a wave standing in \(t\).

The related textbook definition of an even function is

\[
f(-t)=f(t).
\]

A textbook spatial standing wave can have the form

\[
u(x,t)=F(x)\cos(\omega t+\alpha).
\]

Quantum time reversal involves an antiunitary operator \(\Theta\),

\[
\psi_T(t)=\Theta\psi(-t).
\]

Source — classical standing waves, *The Feynman Lectures on Physics*, Volume I, Chapters 47–48. Quantum time reversal, Sakurai and Napolitano, Chapter 4.

**2. VERDICT — SILENT**

The document's condition is exactly temporal evenness about a specified origin.

Neither general spatial standing-wave terminology nor the quantum time-reversal operation supplies that definition for arbitrary complex vector families.

**3. KIND**

The related statements are definitions and the textbook symmetry representation of time reversal.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M9c

**1. THE TEXTBOOK'S STATEMENT**

For invertible discrete evolution,

\[
V^n\psi_0=V^{-n}\psi_0\quad\forall n\in\mathbb Z
\]

is equivalent to

\[
V^2\psi_0=\psi_0.
\]

For unitary \(V\), the spectral form is

\[
\psi_0\in
\ker(V-I)\oplus\ker(V+I).
\]

The even component of any family \(f_n\) is

\[
f_n^{\mathrm{even}}=\frac{f_n+f_{-n}}2.
\]

Source — finite-dimensional spectral theorem, Nielsen and Chuang, §2.1. Even-function decomposition, from memory.

**2. VERDICT — AGREES**

The algebra is exact under M9b's definition.

When

\[
V=e^{-iH\epsilon/\hbar},
\]

the allowed energy components satisfy

\[
E\epsilon/\hbar\in\pi\mathbb Z.
\]

For continuous time, requiring

\[
e^{-iHt/\hbar}\psi_0
=
e^{iHt/\hbar}\psi_0
\quad\forall t\in\mathbb R
\]

instead gives

\[
H\psi_0=0.
\]

The discrete and continuous conditions are therefore distinguishable.

**3. KIND**

Derived from invertibility, the spectral theorem and even-function decomposition.

The physical designation introduced in M9b remains separate.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M10a

**1. THE TEXTBOOK'S STATEMENT**

For a closed quantum system,

\[
\psi_k=U(t_k,t_{k-1})\psi_{k-1},
\]

where

\[
U(t_k,t_{k-1})
=
\mathcal T\exp\left[
-\frac{i}{\hbar}
\int_{t_{k-1}}^{t_k}H(s)\,ds
\right],
\]

with \(H(s)^\dagger=H(s)\).

In components,

\[
\psi_k(b)=\sum_m U_{bm}(t_k,t_{k-1})\psi_{k-1}(m).
\]

Source — Sakurai and Napolitano, Chapter 2, time evolution and time-dependent Hamiltonians.

**2. VERDICT — AGREES IN A SPECIAL CASE**

The dictionary is

\[
K_k=U(t_k,t_{k-1}).
\]

The component equation is identical. The document's definition allows arbitrary complex \(K_k\), including matrices outside closed-system Schrödinger evolution.

**3. KIND**

Derived from the Schrödinger evolution postulate and expansion in a complete basis.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M10b

**1. THE TEXTBOOK'S STATEMENT**

\[
\psi_M(b)
=
\sum_a
\langle b|K_MK_{M-1}\cdots K_1|a\rangle\psi_0(a).
\]

Repeated insertion of

\[
I=\sum_m|m\rangle\langle m|
\]

gives the full sum over intermediate sequences.

Source — Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES**

\[
G_M((b,M),(a,0))
=
(K_M\cdots K_1)(b,a).
\]

This is an exact identity for arbitrary finite matrices.

**3. KIND**

Derived from linear composition and basis completeness.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M10c

**1. THE TEXTBOOK'S STATEMENT**

For any partition of intermediate alternatives into \(A\) and \(A^c\),

\[
\langle b|K_2K_1|a\rangle
=
\langle b|K_2P_AK_1|a\rangle+
\langle b|K_2P_{A^c}K_1|a\rangle,
\]

where

\[
P_A=\sum_{m\in A}|m\rangle\langle m|.
\]

Source — Feynman and Hibbs, Chapter 2, amplitude composition over alternatives.

**2. VERDICT — AGREES**

Take

\[
A=\{m:(m-a)(b-m)\geq0\}.
\]

Then the second term is exactly the document's omitted contribution.

For the numerical calculation, the exact spacing is

\[
h=\frac{97.44\ \mu\mathrm m}{16}
=6.09\ \mu\mathrm m.
\]

With the supplied numerical inputs treated as written, the complete central-return amplitude is exactly

\[
G_2=
1+2\sum_{q=1}^{8}
\exp\left(
2\pi i\,\frac{41209}{13250000}q^2
\right).
\]

The restricted amplitude is exactly \(1\). Hence the exact squared-amplitude ratio in the smaller-to-larger direction is

\[
\frac{|G_2^{\mathrm{no\ turn}}|^2}{|G_2|^2}
=
\left|
1+2\sum_{q=1}^{8}
e^{2\pi i(41209/13250000)q^2}
\right|^{-2}.
\]

The document's \(15.563771\) and \(0.004128\) are finite decimal displays. The expression above retains the full mathematical value.

**3. KIND**

Derived from partitioning a finite sum. The numerical application additionally uses the specified optical phase.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M10d

**1. THE TEXTBOOK'S STATEMENT**

**SILENT** on the particular count of reversing histories for this experimental grid.

The underlying combinatorial result for weakly increasing sequences of length \(n\) chosen from \(q\) ordered values is

\[
\binom{q+n-1}{n}.
\]

Source — combinations with repetition, from memory.

**2. VERDICT — SILENT**

The specific count is an exact consequence of the document's path and turn definitions.

Independently,

\[
17^5=1,419,857,
\]

\[
2\binom{13}{5}-1
=2(1287)-1
=2573,
\]

\[
1,419,857-2573=1,417,284.
\]

No additional physical postulate is required.

**3. KIND**

Derived combinatorics. No separate textbook physical statement about this grid.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M10e

**1. THE TEXTBOOK'S STATEMENT**

For five transitions on 17 available sites, the amplitude at fixed final site \(b\) is

\[
A_b=
\sum_{x_1,x_2,x_3,x_4}
K_5(b,x_4)\cdots K_1(x_1,a).
\]

The probability is

\[
P_b=\frac{|A_b|^2}{\sum_c |A_c|^2}.
\]

Sources — Feynman and Hibbs, Chapter 2. Wen and others, equation (2) and Figure 3, according to M3f.

**2. VERDICT — AGREES**

There are exactly

\[
17^4=83,521
\]

terms for a specified endpoint and

\[
17^5=1,419,857
\]

over all endpoint labels.

The mathematical prediction is the coherent sum. The reported experimental agreement is the empirical comparison, subject to the numerical information supplied in M3f.

**3. KIND**

Derived application of amplitude composition and the Born postulate, compared with reported camera observations.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M11a

**1. THE TEXTBOOK'S STATEMENT**

For increasing times,

\[
K(t_M,t_0)
=
K(t_M,t_{M-1})\cdots K(t_1,t_0),
\]

and

\[
\psi(t_M)=K(t_M,t_0)\psi(t_0).
\]

Source — Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES**

The Level 1 sum and its finite recurrence are exactly the same composition. Every nonzero term respects the ordering of times.

**3. KIND**

Derived from the ordered propagation definition and matrix multiplication.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M11b

**1. THE TEXTBOOK'S STATEMENT**

The relevant relativistic proper-time construction permits

\[
\Delta x^0>0
\quad\text{and}\quad
\Delta x^0<0
\]

along paths parameterized independently of \(x^0\).

Ordinary time-sliced Schrödinger evolution fixes

\[
\Delta t_k>0.
\]

Sources — Schwinger, 1951. Feynman, 1951. Feynman and Hibbs, Chapter 2.

**2. VERDICT — AGREES IN A SPECIAL CASE**

The matching case is an independently parameterized worldline with coordinate time integrated among the path variables.

A universal premise about the document's event table \(U\) has no corresponding general textbook requirement.

**3. KIND**

Property of a particular relativistic propagator representation.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M11c

**1. THE TEXTBOOK'S STATEMENT**

Unitary evolution satisfies

\[
V^{-1}=V^\dagger,
\qquad
V^{s_N}\cdots V^{s_1}
=
V^{\sum_k s_k},
\quad s_k\in\{-1,+1\}.
\]

A related textbook construction uses a clock register and reversible computation, with a propagation operator containing

\[
A=
\sum_j\left(
|j+1\rangle\langle j|\otimes V+
|j\rangle\langle j+1|\otimes V^\dagger
\right).
\]

Source — Feynman, “Quantum Mechanical Computers,” 1985/1986.

The ordinary symmetric random-walk count is

\[
\#\{s:\sum_ks_k=j\}
=
\binom{N}{(N+j)/2}
\]

for the allowed parity.

Source — random-walk combinatorics, from memory.

**2. VERDICT — AGREES IN A SPECIAL CASE**

For \(\tau=1\), with the clock propagation operator divided by \(2\), the matrix-power calculation gives exactly

\[
G_N((b,j),(a,0))
=
2^{-N}\binom{N}{(N+j)/2}(V^j)(b,a)
\]

on the allowed parity.

The general turn-weighted finite polynomial

\[
T_N(j;\tau)=
\sum_{\sum s_k=j}\tau^{\operatorname{changes}(s)}
\]

also has a mathematical counterpart in one-dimensional Ising-chain counting with fixed total spin. That correspondence does not identify its parameter with physical time reversal.

The complete physical interpretation of \(j\) as coordinate time with the stated turn factor has no general textbook counterpart.

One exact consequence deserves separation. Put

\[
a_j=2^{-N}T_N(j;\tau).
\]

For normalized initial \(\psi_0\),

\[
\Psi_j=a_jV^j\psi_0.
\]

If \(a_j\ne0\),

\[
P(b\mid j)=|(V^j\psi_0)(b)|^2.
\]

If \(a_j=0\), the entire slice vanishes and this conditional probability is undefined.

Across slices, normalization over the enlarged space gives

\[
P(j)=
\frac{|T_N(j;\tau)|^2}
{\sum_l|T_N(l;\tau)|^2}.
\]

For \(N=2\),

\[
T_2(-2;\tau)=1,\quad
T_2(0;\tau)=2\tau,\quad
T_2(2;\tau)=1,
\]

so

\[
P(0)=\frac{2|\tau|^2}{1+2|\tau|^2}.
\]

Thus the place dependence at a specified nonvanishing slice leaves \(\tau\) undetermined. The relative weights of different slices retain dependence on \(\tau\).

**3. KIND**

Inverse evolution follows from unitarity. The factorization follows from matrix multiplication and commutation of powers. The equal coefficients and turn parameter belong to the particular construction.

**4. DECIDING OBSERVATION**

Not applicable to the special-case agreement. A measurement of relative slice probabilities would contain additional information if the enlarged-space probability prescription were physically implemented.

---

## M12a

**1. THE TEXTBOOK'S STATEMENT**

For a time-independent Hamiltonian,

\[
i\hbar\dot\psi=H\psi
\]

implies

\[
\hbar^2\ddot\psi=-H^2\psi.
\]

For real \(H\),

\[
\hbar^2\frac{d^2}{dt^2}\operatorname{Re}\psi
=
-H^2\operatorname{Re}\psi.
\]

Sources — Schrödinger evolution, Sakurai and Napolitano, Chapter 2. Normal-mode equations, Goldstein, Poole and Safko, *Classical Mechanics*, Chapter 6.

**2. VERDICT — AGREES**

\[
\phi=2\operatorname{Re}\psi.
\]

The equality is exact, including zero and negative eigenvalues of \(H\).

This is an equation for a real component. A separate assertion that this real component is the physical wave itself requires a physical identification beyond the identity.

**3. KIND**

Derived from the Schrödinger equation, time independence and reality of \(H\).

**4. DECIDING OBSERVATION**

Not applicable.

---

## M12b

**1. THE TEXTBOOK'S STATEMENT**

For a real normal mode satisfying

\[
\ddot q+\omega^2q=0,
\]

the complex amplitude

\[
a=\frac12\left(q+\frac{i}{\omega}\dot q\right)
\]

satisfies

\[
i\dot a=\omega a
\]

for real nonzero signed \(\omega\).

Source — harmonic oscillator and normal-mode mathematics, Goldstein, Poole and Safko, Chapter 6. Complex-amplitude convention, from memory.

**2. VERDICT — AGREES**

Diagonalize

\[
H=O\operatorname{diag}(E_j)O^T.
\]

For each mode set

\[
\omega_j=E_j/\hbar.
\]

The componentwise reconstruction becomes exactly

\[
\psi=\frac12(\phi+i\hbar H^{-1}\dot\phi).
\]

The sign of \(E_j\) matters. The second-order equation alone contains \(E_j^2\); the supplied \(H\) determines which signed first-order evolution is reconstructed.

**3. KIND**

Derived from the real oscillator equation and the invertible signed frequency operator.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M12c

**1. THE TEXTBOOK'S STATEMENT**

A real sampled harmonic mode with phase increment \(\alpha\) obeys

\[
q_{n+1}+q_{n-1}=2\cos\alpha\,q_n.
\]

Writing \(v=e^{i\alpha}=c+is\), its complex amplitude can be reconstructed, for \(s\ne0\), as

\[
a_n=\frac12\left[
q_n+i\frac{cq_n-q_{n+1}}s
\right].
\]

Then

\[
a_{n+1}=va_n.
\]

Source — sampled harmonic evolution and second-order difference equations, from memory. Simultaneous spectral decomposition, Nielsen and Chuang, §2.1.

**2. VERDICT — AGREES**

The real symmetric commuting matrices \(C,S\) allow the scalar result to be applied to every joint eigenmode.

The dictionary is

\[
c\leftrightarrow C,\quad
s\leftrightarrow S,\quad
q_n\leftrightarrow\phi_n.
\]

Recovery fails by this inverse formula precisely when \(S\) has a zero eigenvalue, equivalently when \(V\) has an eigenvalue \(+1\) or \(-1\).

**3. KIND**

Derived from the scalar recurrence and simultaneous spectral decomposition.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M13a

**1. THE TEXTBOOK'S STATEMENT**

A real second-order oscillator requires two real initial data per normal mode,

\[
(q(t_0),\dot q(t_0)).
\]

A complex first-order oscillator requires one complex datum,

\[
a(t_0).
\]

Their relationship for nonzero signed frequency is

\[
\operatorname{Re}a=\frac q2,
\qquad
\operatorname{Im}a=\frac{\dot q}{2\omega}.
\]

Source — harmonic oscillator initial-value problem, Goldstein, Poole and Safko, Chapter 6.

**2. VERDICT — AGREES**

With

\[
\omega\leftrightarrow H/\hbar,
\]

the continuous formula is identical. The discrete formula follows from M12c.

For example,

\[
\psi_1=u+iv_1,\qquad
\psi_2=u+iv_2
\]

have the same \(\phi=2u\) whenever \(v_1\ne v_2\), while their derivatives differ if \(H\) is invertible.

**3. KIND**

Derived from the equivalence of the two initial-value representations.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M13b

**1. THE TEXTBOOK'S STATEMENT**

For nonzero complex wave amplitude,

\[
\psi(x)=R(x)e^{i\theta(x)},
\]

\[
\theta(x)=
\operatorname{atan2}
\big(\operatorname{Im}\psi(x),\operatorname{Re}\psi(x)\big)
\pmod{2\pi}.
\]

Source — complex polar representation, from memory.

**2. VERDICT — AGREES**

The substitution gives

\[
\theta(x)=
\operatorname{atan2}
\left(
\hbar(H^{-1}\dot\phi)(x),\phi(x)
\right)
\pmod{2\pi}.
\]

The positive common factor \(1/2\) does not change the angle.

**3. KIND**

Definition of complex phase, followed by substitution.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M13c

**1. THE TEXTBOOK'S STATEMENT**

For a nearest-neighbour discretization of the scalar Schrödinger Hamiltonian,

\[
(H\psi)_j=
-\frac{\hbar^2}{2mh^2}
(\psi_{j+1}-2\psi_j+\psi_{j-1})
+V_j\psi_j,
\quad V_j\in\mathbb R,
\]

the link current in a density convention is

\[
j_{j+1/2}=
\frac{\hbar}{mh}
\operatorname{Im}(\psi_j^*\psi_{j+1}).
\]

It satisfies

\[
\frac{d|\psi_j|^2}{dt}
+
\frac{j_{j+1/2}-j_{j-1/2}}h=0.
\]

Source — lattice Schrödinger current, from memory. General lattice propagation, *The Feynman Lectures on Physics*, Volume III, Chapter 13.

**2. VERDICT — AGREES**

The expression used as a definition is exactly the textbook link-current formula in that convention.

With

\[
\psi_j=\frac12(\phi_j+i\chi_j),
\]

one obtains

\[
j_{j+1/2}
=
\frac{\hbar}{4mh}
(\phi_j\chi_{j+1}-\chi_j\phi_{j+1}).
\]

Under the stated invertibility assumption,

\[
\dot\phi=0\Longrightarrow\chi=0
\Longrightarrow j_{j+1/2}=0.
\]

For general real symmetric \(H\), the displayed algebraic identity remains exact. Its interpretation as the conserved current of that general \(H\) requires a separate continuity calculation.

**3. KIND**

The textbook current is derived from the Schrödinger equation with its specified lattice Hamiltonian. M13c adopts the expression as a definition and derives the substitution identity.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M14

**1. THE TEXTBOOK'S STATEMENT**

For homogeneous monochromatic propagation,

\[
k=\frac{2\pi}{\lambda},
\qquad
L=\sqrt{\Delta z^2+\Delta x^2}.
\]

The exact excess propagation phase of the straight segment is

\[
\Delta\Phi_{\mathrm{exact}}
=
\frac{2\pi}{\lambda}(L-\Delta z).
\]

The Fresnel quadratic phase is

\[
\Delta\Phi_{\mathrm F}
=
\frac{\pi\Delta x^2}{\lambda\Delta z}.
\]

Source — Goodman, *Introduction to Fourier Optics*, Chapter 4, Fresnel and Fraunhofer diffraction.

**2. VERDICT — AGREES**

The quadratic phase is exactly the second-order term in the transverse displacement expansion of the straight-segment excess phase.

The document's bound follows from the exact identity

\[
\frac{\Delta x^2}{2\Delta z}-(L-\Delta z)
=
\frac{\Delta x^4}
{2\Delta z(L+\Delta z)^2}.
\]

Because \(L+\Delta z\geq2\Delta z\),

\[
0\leq
\frac{\Delta x^2}{2\Delta z}-(L-\Delta z)
\leq
\frac{\Delta x^4}{8\Delta z^3}.
\]

Using the printed inputs without intermediate rounding,

\[
\frac{(97.44\times10^{-6}\,\mathrm m)^4}
{8(15\times10^{-3}\,\mathrm m)^3}
=
3.33876103938048\times10^{-12}\,\mathrm m.
\]

This is the exact arithmetic value of the bound for the printed inputs. Their measurement uncertainties are unspecified.

The quadratic and exact excess phases are equal for \(\Delta x=0\). For nonzero transverse displacement, the difference is strictly positive in the direction shown.

**3. KIND**

The straight-segment length is Euclidean geometry. The propagation phase uses the monochromatic wave relation. The Fresnel expression is a quadratic truncation. The error bound is derived mathematics.

**4. DECIDING OBSERVATION**

Not applicable. The document explicitly retains the difference through its bound.

---

## M15a

**1. THE TEXTBOOK'S STATEMENT**

The free heat kernel in \(d\) spatial dimensions is

\[
K_D(r,t)=
(4\pi Dt)^{-d/2}
\exp\left(-\frac{r^2}{4Dt}\right).
\]

For \(d>2\),

\[
\int_0^\infty K_D(r,t)\,dt
=
\frac{\Gamma(d/2-1)}
{4\pi^{d/2}D}r^{2-d}.
\]

Equivalently, the resulting Green function satisfies

\[
-D\nabla^2G(\mathbf r)=\delta^{(d)}(\mathbf r).
\]

Source — Evans, *Partial Differential Equations*, Chapter 2, Laplace and heat equations.

**2. VERDICT — AGREES**

For \(d=3\),

\[
\Gamma(1/2)=\sqrt\pi
\]

gives exactly

\[
G(r)=\frac1{4\pi Dr}.
\]

The dictionary is the identity on \(D,r,t,d\).

**3. KIND**

Derived from the heat kernel and the gamma integral.

**4. DECIDING OBSERVATION**

Not applicable.

---

## M15b

**1. THE TEXTBOOK'S STATEMENT**

The three-dimensional free nonrelativistic Schrödinger kernel is

\[
K_{\mathrm{Sch}}(r,t)=
\left(\frac{m}{2\pi i\hbar t}\right)^{3/2}
e^{imr^2/(2\hbar t)},
\qquad t>0.
\]

Source — Feynman and Hibbs, Chapter 3.

For the literal replacement of the exponential in M15a, put

\[
a=\frac{mr^2}{2\hbar}>0.
\]

Then

\[
\int_0^\infty
\left|t^{-3/2}e^{ia/t}\right|dt
=
\int_0^\infty t^{-3/2}dt
=\infty.
\]

The ordinary oscillatory improper integral nevertheless satisfies

\[
\int_0^\infty t^{-3/2}e^{ia/t}\,dt
=
e^{i\pi/4}\sqrt{\frac{\pi}{a}}.
\]

Source — Fresnel integral and free-particle Green function, from memory.

**2. VERDICT — AGREES**

The document's assertion of failure of absolute convergence is exact.

The remaining integral can also be evaluated exactly. Substitution \(u=a/t\) gives

\[
\begin{aligned}
I
&=(4\pi D)^{-3/2}
\int_0^\infty t^{-3/2}e^{ia/t}\,dt\\
&=(4\pi D)^{-3/2}a^{-1/2}
\int_0^\infty u^{-1/2}e^{iu}\,du\\
&=(4\pi D)^{-3/2}a^{-1/2}
e^{i\pi/4}\sqrt\pi\\
&=
\frac{e^{i\pi/4}}{8\pi D^{3/2}r}
\sqrt{\frac{2\hbar}{m}}.
\end{aligned}
\]

Thus the literal exponential replacement retains the exact \(1/r\) dependence in three dimensions, with a different coefficient.

Using the full textbook Schrödinger prefactor instead gives

\[
\boxed{
\int_0^\infty K_{\mathrm{Sch}}(r,t)\,dt
=
-\frac{im}{2\pi\hbar r}
}
\]

for \(m>0,\ r>0\), with the usual branch of the free propagator.

The result is conditionally convergent. In spatial dimension \(d\), the transformed oscillatory integrand is proportional to

\[
u^{d/2-2}e^{iu}.
\]

Ordinary improper convergence at both endpoints requires

\[
2<d<4.
\]

Among integer spatial dimensions, this selects \(d=3\). The higher-dimensional oscillatory case requires an additional convergence prescription.

**3. KIND**

Derived from the free Schrödinger propagator, change of variables and the Fresnel integral.

**4. DECIDING OBSERVATION**

Not applicable.

---

# A. Mathematics with no complete textbook counterpart

The following list distinguishes the absence of a complete counterpart from the existence of related textbook mathematics.

| Item | Mathematics without a complete counterpart |
|---|---|
| Section 0 | A single unrestricted finite event-and-internal-point table with independently specified antisymmetric signed increments for all coordinates. |
| M2a | The exact pair of general support classifications for arbitrary \(\delta_i\), including strict positive support and the existence of opposite-signed supported transitions. |
| M2b | The universal requirement that every coordinate, including \(t\) and all internal coordinates, has supported transitions of both signs. |
| M4 | The general deletion of zero increments before counting reversals independently in each coordinate. |
| M5a | Independent complex turn multipliers \(\tau_i\) for every coordinate of an arbitrary finite path space. Particular reversal-weight models have counterparts. |
| M5b | A physical determination of the document's independent \(\tau_i\), especially \(\tau_t\). |
| M6 | The full three-part register \(+,-,\varnothing\), with zero-step retention, unrestricted complex turn multiplier, initially empty direction and final coherent summation. |
| M7d | The universal use of eigenvalue \(1\) as the definition of standing for an arbitrary trip operator. Exact self-reproduction has a counterpart. Broader textbook standing-mode definitions differ. |
| M8 | The identification of a collapse with one complete event-and-internal-point label across the entire coordinate set. |
| M9b | The general physical definition of standing in \(t\) by \(\Phi_{-n}=\Phi_n\). |
| M9c | The designation of the even component of arbitrary quantum evolution as a physical standing-in-time wave. Its algebra has an exact counterpart. |
| M10d | The particular reversing-path count for the 17-place, five-step grid. |
| M11b | The universal coordinate-time support premise applied to the document's event table. |
| M11c | The complete physical construction consisting of the coordinate-time walk, \(\frac12V\), \(\frac12V^{-1}\), the independent time-turn factor and the interpretation of its slice amplitudes. Reversible clock-register walks supply a related special case. |
| M12a–c | The physical identification of the real second-order wave as the underlying wave, if that identification is intended. The displayed mathematical equivalences have textbook counterparts. |
| M13a–b | The physical identification of the real wave and its temporal data as the underlying carriers of quantum phase. The reconstruction equations have textbook counterparts. |
| M13c | The general attribution of all physical motion to the stated real-wave data without specifying the kinetic Hamiltonian. The displayed link-current identity has a counterpart. |

### A.1. Coordinate time

The closest relativistic counterpart to M2b is an independently parameterized path integral,

\[
x^\mu=x^\mu(s).
\]

The closest discrete algebraic counterpart to M11c is a reversible clock-register construction.

These two counterparts have different physical roles. Neither supplies the complete document premise that coordinate time is an ordinary turn-weighted coordinate of a universal finite table.

### A.2. The three parts of M6

The third component has a distinct mathematical meaning. It consists of histories satisfying

\[
\delta_i(\gamma(k),\gamma(k-1))=0
\quad\text{for every }k
\]

up to the current index.

It can therefore persist beyond the initial step whenever supported zero-increment transitions exist. Two-component textbook checkerboard propagation supplies no such sector.

### A.3. M12 and M13 as statements of what the wave is

The exact reconstruction

\[
\psi=\frac12(\phi+i\hbar H^{-1}\dot\phi)
\]

makes the real second-order description and the specified complex first-order description mathematically equivalent in their stated domain.

Two additional physical identifications do not follow from this equivalence.

First, reality and temporal evenness are independent conditions. For one mode with \(E\ne0\), choose

\[
\psi(t)=ie^{-iEt/\hbar}.
\]

Then

\[
\phi(t)=2\sin(Et/\hbar),
\]

which is real and satisfies M12a, while

\[
\phi(-t)=-\phi(t).
\]

Second, textbook quantum states are rays,

\[
\psi\sim e^{i\alpha}\psi.
\]

The associated real representations transform according to

\[
\phi_\alpha
=
\phi\cos\alpha-\chi\sin\alpha,
\]

\[
\chi_\alpha
=
\phi\sin\alpha+\chi\cos\alpha,
\qquad
\chi=\hbar H^{-1}\dot\phi.
\]

The physical identification of individual real representatives therefore requires specifying which quantities distinguish representatives. The displayed mathematics establishes the transformation exactly.

---

# B. Textbook statements absent from the document

## B1. What fixes the step table

For closed finite-dimensional quantum mechanics,

\[
H(t)^\dagger=H(t),
\]

\[
i\hbar\frac{\partial}{\partial t}
U(t,t_0)=H(t)U(t,t_0),
\]

\[
U(t_0,t_0)=I,
\]

\[
U(t_2,t_0)=U(t_2,t_1)U(t_1,t_0).
\]

Consequently,

\[
U(t,t_0)=
\mathcal T\exp\left[
-\frac{i}{\hbar}\int_{t_0}^tH(s)\,ds
\right].
\]

For constant \(H\),

\[
U(t,t_0)=e^{-iH(t-t_0)/\hbar}.
\]

The Hamiltonian contains the particular physical dynamics. For example, the nonrelativistic scalar particle has

\[
H=\frac{\mathbf p^2}{2m}+V(\mathbf x,t).
\]

Source — Sakurai and Napolitano, Chapter 2.

The document supplies neither a general generator for its event table nor a derivation fixing all its entries.

## B2. Unitarity and orthogonality of columns

For closed quantum evolution,

\[
U^\dagger U=UU^\dagger=I.
\]

In components,

\[
\sum_b U(b,a)^*U(b,a')=\delta_{aa'}.
\]

Consequently,

\[
\sum_b |U(b,a)|^2=1.
\]

M3d's normalization establishes normalized endpoint probabilities whenever its denominator is positive. It does not imply the column-orthogonality equation.

The Level 1 enlarged table has the exact property

\[
U^{M+1}=0.
\]

A nonempty finite-dimensional unitary matrix cannot have this property. Textbook unitarity applies to the evolution maps between slices, rather than to this nilpotent bookkeeping matrix.

## B3. General quantum operations

A general isolated measurement outcome described by operator \(M_r\) has

\[
p_r=\langle\psi|M_r^\dagger M_r|\psi\rangle,
\]

\[
|\psi_r\rangle=\frac{M_r|\psi\rangle}{\sqrt{p_r}},
\]

and the complete set satisfies

\[
\sum_r M_r^\dagger M_r=I.
\]

For a density operator,

\[
\rho'=\sum_r M_r\rho M_r^\dagger.
\]

Source — Nielsen and Chuang, §§2.2 and 8.2.

This supplies physical operation and outcome constraints beyond normalization of one resulting column.

## B4. The action and the short-time kernel

For a nonrelativistic particle,

\[
S[x]=
\int_{t_a}^{t_b}
\left[\frac m2\dot x^2-V(x,t)\right]dt.
\]

For a free particle, the exact kernel is

\[
K_0(x',t+\epsilon;x,t)
=
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{d/2}
e^{im|\mathbf x'-\mathbf x|^2/(2\hbar\epsilon)}.
\]

For a general potential, a time-sliced product can be defined using the operator limit

\[
e^{-i(T+V)t/\hbar}
=
\operatorname*{s-lim}_{N\to\infty}
\left(
e^{-iTt/(N\hbar)}
e^{-iVt/(N\hbar)}
\right)^N
\]

under the applicable self-adjointness and product-formula hypotheses.

Sources — Feynman and Hibbs, Chapters 2–3. Trotter, “On the Product of Semi-Groups of Operators,” 1959.

The finite product inside the limit need not equal the exact full evolution for any particular finite \(N\) when \(T\) and \(V\) do not commute.

## B5. Meaning of an infinite path sum

For a continuous position basis,

\[
I=\int_{\mathbb R^d}
|\mathbf x\rangle\langle\mathbf x|\,d^d x.
\]

The finite-slice expression becomes

\[
K_N(b,a)=
\int
\left(\prod_{k=1}^{N-1}d^d x_k\right)
\prod_{k=1}^N K_k(x_k,x_{k-1}).
\]

The limiting construction requires a topology or convergence prescription,

\[
K=\lim_{N\to\infty}K_N,
\]

with interpretation as an operator, distribution or suitable regulated integral according to the problem.

For Euclidean time, a separate well-defined representation is the Feynman–Kac formula,

\[
(e^{-\beta H}f)(x)=
\mathbb E_x\left[
e^{-\int_0^\beta V(B_s)\,ds}f(B_\beta)
\right],
\]

where the Brownian generator is chosen to match the kinetic operator and the potential satisfies the required hypotheses.

Source — Kac, “On Distributions of Certain Wiener Functionals,” 1949.

A real-time phase integral does not generally define an ordinary positive measure over continuous paths.

## B6. Summing over every number of steps

For a finite matrix with spectral radius

\[
\rho(U)<1,
\]

the ordinary infinite series satisfies

\[
\sum_{n=0}^\infty U^n=(I-U)^{-1}.
\]

For unitary \(U\), the undamped operator series cannot converge ordinarily because

\[
\|U^n\|=1.
\]

An Abel-regulated sum is

\[
\sum_{n=0}^\infty r^nU^n=(I-rU)^{-1},
\qquad 0\leq r<1.
\]

A normalized Abel limit in finite dimension gives

\[
\lim_{r\uparrow1}
(1-r)(I-rU)^{-1}=P_{\ker(I-U)}.
\]

The document gives the Cesàro mean in M7e. It does not specify a general infinite-duration propagator prescription.

## B7. Evolution at speeds where the nonrelativistic kinetic energy is insufficient

Special-relativistic free-particle mechanics gives

\[
E^2=\mathbf p^2c^2+m^2c^4,
\]

\[
E=\frac{mc^2}{\sqrt{1-v^2/c^2}},
\]

\[
\mathbf p=\frac{m\mathbf v}{\sqrt{1-v^2/c^2}}.
\]

For a timelike path,

\[
S=-mc^2\int dt\,\sqrt{1-v^2/c^2}.
\]

The exact kinetic energy is

\[
T=\sqrt{\mathbf p^2c^2+m^2c^4}-mc^2.
\]

The exact expansion coefficients at low momentum are specified by

\[
T=\frac{\mathbf p^2}{2m}
-\frac{(\mathbf p^2)^2}{8m^3c^2}
+\frac{(\mathbf p^2)^3}{16m^5c^4}+\cdots,
\]

with the binomial series converging for \(|\mathbf p|<mc\).

Source — Landau and Lifshitz, *The Classical Theory of Fields*, Chapter 1.

The nonrelativistic quadratic action is the leading velocity-dependent term after removing the constant rest-energy contribution. None of these relativistic forms fixes the document's general table without an additional identification.

## B8. Relativistic quantum wave equations

The free scalar Klein–Gordon equation is

\[
\left(
\frac1{c^2}\partial_t^2-\nabla^2+
\frac{m^2c^2}{\hbar^2}
\right)\phi=0.
\]

The free Dirac equation is

\[
i\hbar\partial_t\psi=
\left(
c\boldsymbol\alpha\cdot\mathbf p+
\beta mc^2
\right)\psi,
\]

where

\[
\{\alpha_i,\alpha_j\}=2\delta_{ij}I,
\]

\[
\{\alpha_i,\beta\}=0,\qquad\beta^2=I.
\]

Consequently,

\[
H_D^2=
(c^2\mathbf p^2+m^2c^4)I.
\]

Sources — Dirac, “The Quantum Theory of the Electron,” 1928. Peskin and Schroeder, *An Introduction to Quantum Field Theory*, Chapters 2–3.

M12a contains the general squared-Hamiltonian identity. The displayed relativistic form of \(H^2\) is an additional physical specification.

## B9. What a negative step in coordinate time means

There are several separate textbook constructions.

### B9.1. Inverse evolution

\[
U(t_1,t_2)=U(t_2,t_1)^\dagger.
\]

This reconstructs the earlier state from the later state in reversible unitary evolution.

### B9.2. Physical time reversal

For an antiunitary time-reversal operator,

\[
\Theta i\Theta^{-1}=-i.
\]

If

\[
\Theta H\Theta^{-1}=H,
\]

then

\[
\Theta U(t)\Theta^{-1}=U(-t).
\]

For spinless position-space evolution with the appropriate real Hamiltonian,

\[
(\Theta\psi)(x)=\psi(x)^*.
\]

For spin-\(\frac12\), one conventional representation is

\[
\Theta=i\sigma_y\mathcal K,
\qquad
\Theta^2=-I,
\]

where \(\mathcal K\) denotes complex conjugation.

Source — Sakurai and Napolitano, Chapter 4.

### B9.3. Time-ordered quantum field propagation

In units \(\hbar=c=1\), for a real scalar field,

\[
\Delta_F(x-y)=
\langle0|T\phi(x)\phi(y)|0\rangle
\]

\[
=
\theta(x^0-y^0)
\langle0|\phi(x)\phi(y)|0\rangle+
\theta(y^0-x^0)
\langle0|\phi(y)\phi(x)|0\rangle.
\]

Equivalently,

\[
\Delta_F(x-y)=
\int\frac{d^4p}{(2\pi)^4}
\frac{i\,e^{-ip\cdot(x-y)}}{p^2-m^2+i0}.
\]

For charged fields, the two orderings involve the particle and antiparticle field components.

Sources — Feynman, “The Theory of Positrons,” 1949. Peskin and Schroeder, Chapter 2.

### B9.4. Parameterized paths

\[
x^\mu=x^\mu(s),\qquad
\frac{dx^0}{ds}
\]

can change sign within the integrated histories of a proper-time representation.

These constructions give different mathematical meanings to negative coordinate-time increments. They do not jointly imply the M11c weighting prescription.

## B10. Relativistic causal support

For a local scalar quantum field, the textbook spacelike commutator condition is

\[
[\phi(x),\phi(y)]=0
\qquad
\text{when }(x-y)^2<0.
\]

The Feynman propagator can nevertheless satisfy

\[
\Delta_F(x-y)\ne0
\]

at spacelike separation.

Source — Peskin and Schroeder, Chapter 2.

The document does not contain a corresponding distinction between transition-amplitude support and causal signalling.

## B11. Probability current for general Hamiltonians

For a Hermitian finite matrix,

\[
i\hbar\dot\psi_x=\sum_yH_{xy}\psi_y,
\]

one has

\[
\frac{d|\psi_x|^2}{dt}
=
\frac2\hbar\sum_y
\operatorname{Im}(\psi_x^*H_{xy}\psi_y).
\]

Defining outward bond current by

\[
J_{x\to y}=
-\frac2\hbar
\operatorname{Im}(\psi_x^*H_{xy}\psi_y)
\]

gives

\[
J_{x\to y}=-J_{y\to x},
\]

\[
\frac{d|\psi_x|^2}{dt}+
\sum_yJ_{x\to y}=0.
\]

Source — derived directly from the textbook Schrödinger equation.

For the continuum scalar Hamiltonian with no vector potential,

\[
\mathbf j=
\frac{\hbar}{m}\operatorname{Im}(\psi^*\nabla\psi).
\]

With electromagnetic coupling,

\[
\mathbf j=
\frac1m\operatorname{Re}
\left[
\psi^*(-i\hbar\nabla-q\mathbf A)\psi
\right].
\]

M13c includes one particular lattice current.

## B12. Momentum and phase

In the continuum position representation,

\[
\widehat{\mathbf p}=-i\hbar\nabla,
\]

\[
\langle\mathbf p\rangle=
\int\psi^*(-i\hbar\nabla)\psi\,d^3x.
\]

For

\[
\psi=Re^{i\theta},
\]

in the absence of vector potential,

\[
\mathbf j=\frac{\hbar}{m}R^2\nabla\theta.
\]

Source — Griffiths and Schroeter, *Introduction to Quantum Mechanics*, Chapters 1–3.

M13b defines phase through the components of \(\psi\). M13c supplies a link current. A separate momentum operator is absent.

## B13. General initial data and zero modes

For a zero eigenvalue of \(H\),

\[
Hq=0,
\]

the second-order equation allows

\[
\phi_0(t)=A+Bt.
\]

The corresponding first-order Schrödinger sector satisfies

\[
\dot\psi_0=0.
\]

Its real image therefore has \(B=0\), and the imaginary constant cannot be recovered from \(\phi_0\).

For \(V=I\), the second-order discrete recurrence permits

\[
\phi_n=A+Bn.
\]

For \(V=-I\), it permits

\[
\phi_n=(-1)^n(A+Bn).
\]

The corresponding first-order images have \(B=0\).

These are exact descriptions of the sectors excluded by the inverse formulas.

## B14. The physical quantum state and observables

Textbook pure states satisfy

\[
|\psi\rangle\sim e^{i\alpha}|\psi\rangle.
\]

For an observable \(A=A^\dagger\),

\[
\langle A\rangle=
\frac{\langle\psi|A|\psi\rangle}
{\langle\psi|\psi\rangle}.
\]

A generalized measurement outcome has

\[
P(r)=\operatorname{Tr}(\rho E_r),
\qquad
E_r\geq0,\quad\sum_r E_r=I.
\]

Source — Nielsen and Chuang, §2.2 and Chapter 8.

These identify which changes of the wave alter observable quantities.

## B15. Exact wave propagation outside the Fresnel regime

For a monochromatic scalar field in a homogeneous medium,

\[
(\nabla^2+k^2)u=0.
\]

In the angular-spectrum representation,

\[
\widetilde u(k_x,k_y,z)
=
\widetilde u(k_x,k_y,0)
e^{iz\sqrt{k^2-k_x^2-k_y^2}},
\]

with the branch chosen for the relevant propagation and evanescent boundary conditions.

The Fresnel longitudinal wavenumber is

\[
k_z^{\mathrm F}
=
k-\frac{k_x^2+k_y^2}{2k}.
\]

For \(k_x^2+k_y^2<k^2\), the exact difference follows from

\[
\sqrt{k^2-k_\perp^2}
=
k-\frac{k_\perp^2}{2k}
-\frac{k_\perp^4}{8k^3}-\cdots.
\]

Source — Goodman, *Introduction to Fourier Optics*, Chapters 3–4.

M14 contains the segment-length error bound. The full propagation operator, including amplitude factors and evanescent components, is absent.

## B16. The duration integral and the energy Green function

For a self-adjoint Hamiltonian, the outgoing resolvent is

\[
G^+(E)=
\lim_{\eta\downarrow0}
(E-H+i\eta)^{-1}.
\]

Its regulated time representation is

\[
G^+(E)=
\lim_{\eta\downarrow0}
\frac1{i\hbar}
\int_0^\infty
e^{i(E+i\eta)t/\hbar}e^{-iHt/\hbar}\,dt.
\]

For a free nonrelativistic particle in three dimensions,

\[
G^+(E;r)=
-\frac{m}{2\pi\hbar^2}
\frac{e^{ikr}}r,
\qquad
k=\frac{\sqrt{2mE}}{\hbar},
\quad E>0.
\]

At zero energy,

\[
G^+(0;r)=-\frac{m}{2\pi\hbar^2r}.
\]

Source — scattering Green functions, Sakurai and Napolitano, Chapter 7, edition-dependent chapter numbering.

This supplies the energy-resolved version of M15b.

---

# C. Textbook statements contradicted by the document's mathematics

**There are no unconditional contradictions among the 42 M items when their stated hypotheses and definitions are retained.**

There are, however, exact incompatibilities between particular additional identifications. These locate the boundaries of the agreements.

## C1. M2b applied to the Level 1 table

M2b for \(t\) requires

\[
\exists\,\omega,\omega':
\quad U(\omega',\omega)\ne0,\quad
\delta_t(\omega',\omega)<0.
\]

Level 1 requires

\[
\forall\,\omega,\omega':
\quad U(\omega',\omega)\ne0
\Longrightarrow
\delta_t(\omega',\omega)>0.
\]

The conjunction is inconsistent.

M2c establishes this incompatibility explicitly. The document distinguishes the Level 1 table from the extended premise, so it does not assert that both conditions hold for one table.

## C2. Treating every arbitrary step table as closed quantum evolution

Textbook closed evolution requires

\[
K^\dagger K=I.
\]

The general document setting permits, for example,

\[
K=2I,\qquad K^\dagger K=4I.
\]

The conditions differ exactly.

The document defines an unrestricted finite recurrence. It does not assert that every such matrix preserves the norm of a closed physical system.

## C3. Treating the even evolution operator as general unitary evolution

For

\[
F_n=\frac12(V^n+V^{-n}),
\]

with \(V=e^{-iH\epsilon/\hbar}\),

\[
F_n^\dagger F_n=
\cos^2(Hn\epsilon/\hbar).
\]

Unitary evolution would require

\[
\cos^2(Hn\epsilon/\hbar)=I.
\]

This holds for every integer \(n\) precisely when the spectrum of \(V\) lies in \(\{+1,-1\}\).

For example, \(V=iI\) gives

\[
F_1=0,
\qquad
V^\dagger V=I.
\]

M9a–c define and analyze the even component. They do not assert its general unitarity.

## C4. Treating every real M12 wave as temporally even

M12a permits

\[
\phi(t)=2\sin(Et/\hbar),\qquad E\ne0.
\]

M9b's evenness condition would require

\[
2\sin(-Et/\hbar)=2\sin(Et/\hbar)
\quad\forall t.
\]

These are incompatible.

The M12 mathematics does not impose M9b's evenness condition. The incompatibility arises only upon equating reality with evenness.

## C5. Treating the particular M13c current as the conserved current for every real symmetric Hamiltonian

Take the two-site Hamiltonian

\[
H=EI,\qquad E\ne0,
\]

and normalized state

\[
\psi=\frac1{\sqrt2}
\begin{pmatrix}1\\i\end{pmatrix}.
\]

The general Hamiltonian bond current is

\[
J_{1\to2}=
-\frac2\hbar\operatorname{Im}(\psi_1^*H_{12}\psi_2)=0.
\]

The M13c expression gives

\[
j_{3/2}=
\frac{\hbar}{mh}\operatorname{Im}(\psi_1^*\psi_2)
=
\frac{\hbar}{2mh}.
\]

The two quantities cannot be identified as the same conserved flow for this Hamiltonian.

M13c explicitly takes its expression as a definition. Its algebraic substitution remains exact.

## C6. Treating all negative-time contributions as the inverse one-particle propagator

A textbook relativistic scalar two-point function includes

\[
\Delta_F(-t,\mathbf r)
\]

with its field ordering and frequency decomposition. For a free real scalar field at fixed spatial momentum, in natural units,

\[
\Delta_F(t,\mathbf p)
=
\frac{e^{-iE_{\mathbf p}|t|}}{2E_{\mathbf p}},
\qquad
E_{\mathbf p}=\sqrt{\mathbf p^2+m^2}.
\]

By contrast, inverse one-particle unitary evolution gives

\[
V^{-1}=e^{+iE_{\mathbf p}\epsilon}.
\]

With \(\epsilon>0\), the normalized field-propagator time factor at \(-\epsilon\) is

\[
e^{-iE_{\mathbf p}\epsilon}.
\]

These factors coincide exactly when

\[
E_{\mathbf p}\epsilon\in\pi\mathbb Z.
\]

M11c specifies inverse evolution. It does not identify the resulting table with the relativistic Feynman two-point function.

### Empirical status of these boundaries

None of C1–C6 constitutes a pair of incompatible physical predictions asserted by the supplied M items under identical conditions. Consequently there is no unconditional DISAGREES verdict to which an experimental adjudication can be attached.

The mathematical differences themselves are exact.

---

# D. Textbook statements used without explicit textbook attribution

The following are identifiable mathematical and physical overlaps. Overlap alone cannot establish the historical source from which an author obtained a formula.

| Item | Textbook mathematics used | Textbook status |
|---|---|---|
| Section 0 | \((UV)_{ba}=\sum_mU_{bm}V_{ma}\) | Matrix multiplication definition. |
| M1 | Ordered intermediate-state histories | Path-integral and discrete-history representation. |
| M2c | \(t_{k+1}>t_k\) with consecutive propagation | Fixed-time slicing convention. |
| M3a | \(\phi[\gamma]=\prod_kK_k\) | Successive-amplitude multiplication postulate. |
| M3b | \(G=\sum_\gamma\phi[\gamma]\) | Coherent amplitude superposition postulate. |
| M3c | \(G_n=U^n\) | Matrix composition theorem. |
| M3d | \(P_b=|\psi_b|^2/\langle\psi|\psi\rangle\) | Born measurement prescription. |
| M3e | Pairwise interference expansion | Complex algebra underlying textbook interference theory. |
| M4 | Counting changes between successive directions | Checkerboard-path reversal count in its matching domain. |
| M5a | Weighting a path by a factor raised to its reversal count | Related Dirac checkerboard representation. The unrestricted factors are additional. |
| M6 | Enlarging the state space to retain a direction label | Transfer matrices and directed quantum walks. |
| M7a–b | Round-trip complex multipliers and their powers | Multiple-beam interference and resonator propagation. |
| M7c | Finite coherent geometric sum | Diffraction and multiple-source interference. |
| M7d | \(C\psi=\psi\) | Exact round-trip self-reproduction. |
| M7e | Spectral decomposition and averaged unitary projection | Mean ergodic theorem. |
| M8 | Evolution from a selected discrete basis state | Rank-one state preparation in its matching domain. |
| M8a | \(\psi_0^o(b)=\delta_{bo}\) | Identity kernel and orthonormal basis. |
| M9.0 | \(V=e^{-iH\epsilon/\hbar}\), \(V^\dagger V=I\) | Closed-system Schrödinger evolution. |
| M9a | \((e^{-iA}+e^{iA})/2=\cos A\) | Matrix exponential identity. |
| M9c | Even-component projection and eigenvalue-\(\pm1\) condition | Spectral theory and even-function decomposition. |
| M10a | \(\psi_k=K_k\psi_{k-1}\) | Linear quantum propagation in its matching domain. |
| M10b–c | Insertion and partition of complete intermediate alternatives | Resolution of identity and amplitude superposition. |
| M11a | Ordered kernel composition | Propagator composition. |
| M11c | \(V^{-1}=V^\dagger\), \(V^{s_N}\cdots V^{s_1}=V^{\sum s_k}\) | Reversible quantum evolution and matrix powers. |
| M12a | \(i\hbar\dot\psi=H\psi\) | Schrödinger evolution postulate. |
| M12a–c | Second-order normal-mode equations and complex reconstruction | Harmonic-oscillator mathematics. |
| M13a | Equivalence between two real initial data and one complex initial datum | Normal-mode initial-value theory. |
| M13b | \(\arg\psi=\operatorname{atan2}(\operatorname{Im}\psi,\operatorname{Re}\psi)\) | Complex phase definition. |
| M14 | \(k=2\pi/\lambda\), straight-segment phase \(kL\), quadratic Fresnel phase | Monochromatic wave and diffraction theory. |
| M15a | Gaussian heat kernel | Diffusion equation fundamental solution. |
| M15b | \(e^{imr^2/(2\hbar t)}\) | Free nonrelativistic quantum propagator phase. |

M3f and M10e explicitly identify the experimental paper. M13c explicitly identifies its current expression as textbook mathematics. Those attributions are already present.

The principal physical imports on which the comparison depends are the amplitude postulates, Born normalization, Schrödinger dynamics, measurement theory, the specified lattice kinetic operator, monochromatic optical propagation, and the heat and free-particle kernels. The algebraic identities themselves require no unreviewed physical law beyond their displayed hypotheses.

---

## Appendix D. Open Gaps and What Is Required to Close Each

This appendix records the mathematical extent of the missing information. It introduces no additional physical law.

| Location | Exact gap | Why it matters | Current mathematical status | What would close it |
|---|---|---|---|---|
| Section 0 | General determination of \(U(\omega',\omega)\) | All path amplitudes depend on it. | Arbitrary complex finite table. | A derivation of its entries from the model's objects and numerical anchors. |
| Section 0 | Whether every \(\delta_i\) is a coordinate difference | Determines whether increments telescope along paths. | Antisymmetry alone is specified. | Establish or distinguish the condition \(\delta_i(c,a)=\delta_i(c,b)+\delta_i(b,a)\). |
| M2b, M11b | Physical origin of bidirectional coordinate-time support | Determines which transitions contribute. | Independent model premise. | Derivation of the support of \(U\) in the event variables. |
| M3d | Physical meaning of normalization for arbitrary nonunitary tables | Determines whether the probabilities describe unconditional or selected outcomes. | Column normalization is exact when \(Z_n(a)>0\). | Derivation of the correspondence between the computed amplitudes and registered outcomes. |
| M3f, M10e | Raw optical data and reconstruction | Determines the empirical precision of the comparison. | Printed summary values and a reconstruction description. | Camera readings, calibration, uncertainty information and the reconstruction map. |
| M5a–b | Values and origin of \(\tau_i\) | Determine relative amplitudes of reversing histories. | Independent complex parameters. | Their derivation or observations identifying the independent parameter combinations. |
| M6 | Physical treatment of direction components | Coherent summation and unobserved orthogonal directions yield different probabilities. | Final amplitudes are coherently summed. | A derivation of the relationship between the direction register and the registered outcome. |
| M7e | Conditions ensuring the trip operator is unitary | The stated projection theorem depends on unitarity. | Exact theorem for unitary \(C\). | A derivation of \(C^\dagger C=I\) for the physical trip operator under examination. |
| M8 | Relationship between a collapse event and the selected complete coordinate label | Determines which observables become definite together. | Collapse is defined as \(o\in\Omega\). | A derivation connecting the coordinate label to the collapse object and observations. |
| M9b–c, M12 | Relationship between temporal evenness and the real reconstructed wave | A real solution can contain temporally odd components. | Both definitions and reconstruction identities are exact. | Establish which initial data yield \(\Phi_{-n}=\Phi_n\), or its continuous counterpart, for the physical wave under examination. |
| M11c | Origin of the backward table and equal coefficients | The factorization depends on their particular form. | Exact result for \(V/2,V^{-1}/2\) and position-independent \(\tau\). | Derivation of these entries from the model's physical variables. |
| M11c | Access to relative time-slice weights | Determines whether \(\tau\) can be identified beyond the conditional place distribution. | Exact weights proportional to \(|T_N(j;\tau)|^2\) under enlarged-space normalization. | An observational correspondence for the slice amplitudes or relative slice probabilities. |
| M12–13 | Physical status of the real representative under global phase changes | Determines which wave differences correspond to physical distinctions. | Exact invertible reconstruction in the specified sectors. | Identification of observables in the real-wave variables and their transformation under the displayed phase rotation. |
| M13c | General relationship between the specified current and \(H\) | Determines conservation and the flow assigned to each link. | Exact algebra using a defined current. | Derivation of the continuity equation associated with the actual \(H_{xy}\). |
| M14 | Complete propagation outside the quadratic optical regime | Determines the wave amplitude and phase for larger transverse displacements. | Exact geometric error bound. | A propagation kernel expressed in the model's variables with its amplitude and phase specified. |
| M15a–b | Relationship between the finite step table and the continuum kernels | Determines when the inverse-distance result belongs to the finite model's continuum limit. | The heat-kernel integral and three-dimensional oscillatory integral are evaluated exactly. | A limiting derivation connecting the finite \(U\), its scaling and its duration measure to the stated continuum kernel. |

**42 items — 29 AGREES, 9 AGREES IN A SPECIAL CASE, 0 DISAGREES, 4 SILENT.**