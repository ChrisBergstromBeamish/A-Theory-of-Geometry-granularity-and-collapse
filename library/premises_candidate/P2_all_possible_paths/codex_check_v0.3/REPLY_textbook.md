# Textbook comparison of Premise 2, version 0.3

I count **49 mathematical items**, including M9.0 and M8a.

I have used section 0 and the M items exclusively. I have excluded the S sentences and every DIFFERENCE line.

There are two distinctions that matter throughout this comparison.

- A mathematical identity can have an exact textbook counterpart even when the physical interpretation attached to the quantities has no textbook counterpart.
- A textbook theory that does not contain a particular variable or construction makes no prediction for that construction unless a correspondence between the two setups has been established.

I use **SILENT** where the textbook supplies no corresponding assertion about the specified object. I use **AGREES IN A SPECIAL CASE** where an established textbook construction gives the document's mathematics under identifiable additional conditions.

All references are from existing knowledge. I have used no external sources. In particular, I cannot independently verify the 2026 Wen paper or its reported measurements. I distinguish its contents as supplied from independently identifiable textbook results.

## Premise and provenance table

| Reference | Premise | Label | What rests on it |
|---|---|---|---|
| §0 | Finite nonempty \(\Omega\), finite \(\iota\), antisymmetric signed steps | UNTRACED, mathematical setting | General finite path construction |
| §0 | Arbitrary complex matrix \(U\) | UNTRACED, mathematical setting | M1–M8a |
| §0 | \(\hbar>0\) | UNTRACED as a parameter, IMPORT when identified with the physical reduced Planck constant | Action phases and continuous evolution |
| §0, Level 1 | Successive increasing coordinate times and tables \(K_k\) | UNTRACED as a general model, IMPORT as the textbook time-slicing construction | M2c, M3f, M10, M11a |
| M2b, M11b | Nonzero transitions in both directions of every coordinate, including \(t\) | UNTRACED, model premise | General bidirectional path model |
| M3d | Normalized squared complex amplitude | IMPORT, Born rule | Interpretation as probabilities |
| M3f, M10e | Experimental readings and reported comparisons | OBSERVED as reported in the supplied material, independently unverified here | Experimental comparison |
| M5a | Independent complex factors for coordinate turns | UNTRACED, model definition | M5–M6, M11c |
| §2 | Unitary symmetric \(V\) | UNTRACED as a restriction on the model | M9 and discrete M12–M13 |
| M11c | Equal step factors, inverse backward step, position-independent \(\tau\) | UNTRACED, specified construction | Factorization in M11c |
| M12 | Schrödinger equation | IMPORT | Continuous reconstruction |
| M13c | Lattice probability current | IMPORT | Current interpretation |
| M14 | Quadratic optical propagation phase | IMPORT | Optical phase comparison |
| M15 | Heat and oscillatory continuum kernels | IMPORT as mathematical kernels | Inverse-distance integrals |
| §4 | Unitary trip matrix | UNTRACED as a model restriction | M16–M19 |
| M17a | Stability defined by a nonzero invariant projection | UNTRACED, model definition | M17–M18 |
| M19a | Wavelength defined through a round-trip phase | IMPORT in its monochromatic special case | M19b |

The mathematical consequences below labelled as derived are conditional on their explicitly stated premises. No general-relativistic field equation, event-horizon premise or gravitational dynamics occurs in the supplied mathematics. None is required for the comparisons.

## Reference key

These abbreviations identify the textbook locations used below.

- **F48** — R. P. Feynman, *Space-Time Approach to Non-Relativistic Quantum Mechanics*, Reviews of Modern Physics **20**, 367–387 (1948), particularly Postulates I and II and the construction of the kernel.
- **FH** — Feynman and Hibbs, *Quantum Mechanics and Path Integrals* (1965), Chapters 2–4, including the checkerboard construction in Problem 2-6.
- **G** — Griffiths and Schroeter, *Introduction to Quantum Mechanics*, third edition, Chapters 1–3.
- **NC** — Nielsen and Chuang, *Quantum Computation and Quantum Information*, Chapter 2, §§2.1–2.2, linear algebra and the postulates of quantum mechanics.
- **VN** — J. von Neumann, *Proof of the Quasi-Ergodic Hypothesis*, Proceedings of the National Academy of Sciences **18**, 70–82 (1932).
- **Goodman** — J. W. Goodman, *Introduction to Fourier Optics*, third edition, Chapters 3–4, scalar diffraction and Fresnel propagation.
- **Evans** — L. C. Evans, *Partial Differential Equations*, second edition, Chapter 2, §§2.2–2.3, Laplace's equation and the heat equation.
- **PS** — Peskin and Schroeder, *An Introduction to Quantum Field Theory*, Chapter 2, particularly §§2.2–2.4.
- **Wen** — Wen and others, *Science Advances* **12**(35), eaeh1011 (2026), as identified and reported in M3f.

Where I know the mathematical counterpart but cannot identify its precise published location, I write **from memory**.

---

# 1. Individual mathematical items

## M1 — Paths and their ordering

**Textbook statement.** In a discrete basis, a history with \(n\) successive transitions is a sequence

\[
(q_0,q_1,\ldots,q_n)\in Q^{n+1}.
\]

For a finite basis,

\[
\#\{\text{histories}\}=|Q|^{n+1}.
\]

In a parametrized path integral the path is instead written

\[
x^\mu=x^\mu(\sigma),
\]

where the ordering parameter \(\sigma\) can be distinct from every spacetime coordinate.

**Place.** FH, Chapter 2, for the time-sliced construction. Relativistic worldline parametrization, from memory.

**Verdict — AGREES.**

The dictionary is

\[
Q=\Omega,\qquad q_k=\gamma(k),\qquad \sigma_k=k.
\]

The finite sequence construction does not require any particular physical interpretation of its ordering index.

**Kind.** Definition and elementary counting result.

---

## M2a — Direction of a step

**Textbook statement.** For a transition matrix \(A\) and a real coordinate \(q_i\),

\[
\Delta q_i=q_i(b)-q_i(a).
\]

Positive and negative coordinate displacements are characterized by

\[
\Delta q_i>0,\qquad \Delta q_i<0.
\]

A directed transition support can be written

\[
E=\{(a,b):A_{ba}\ne0\}.
\]

Its restriction to increasing coordinate values is

\[
E\subseteq\{(a,b):\Delta q_i>0\}.
\]

The same definitions apply to a specified signed edge displacement without a globally defined coordinate.

**Place.** Discrete transition and lattice notation, from memory.

**Verdict — AGREES.**

\[
A_{ba}=U(b,a),\qquad \Delta q_i=\delta_i(b,a).
\]

The existence of both signs is precisely the existence of nonempty positive and negative subsets of the support.

**Kind.** Definition.

---

## M2b — Both directions in every coordinate, including \(t\)

**Textbook statement.**

For the ordinary nonrelativistic time-sliced propagator,

\[
t_0<t_1<\cdots<t_M,
\]

and

\[
\Delta t_k=t_k-t_{k-1}>0.
\]

Relativistic parametrized worldline integrals can instead contain coordinate histories with

\[
\frac{dx^0}{d\sigma}>0
\quad\text{and}\quad
\frac{dx^0}{d\sigma}<0.
\]

Neither construction supplies a general requirement that a finite step table on arbitrary event and internal coordinates satisfy

\[
\forall i\in\iota,\quad
E_i^+\ne\varnothing
\land E_i^-\ne\varnothing.
\]

**Place.** F48, FH Chapter 2, and Feynman's *The Theory of Positrons*, Physical Review **76**, 749–759 (1949). Parametrized worldline integral, from memory.

**Verdict — SILENT.**

There is a textbook counterpart to coordinate-time reversal within particular relativistic constructions. There is no universal textbook counterpart to M2b's quantified premise on \(U\).

The standard increasing-time construction and M2b cannot both describe the same nonempty support in \(t\). M2c already distinguishes those settings.

**Kind.** The increasing time slicing is a construction of the nonrelativistic propagator. The relativistic worldline prescription belongs to relativistic quantum theory. M2b is an additional model premise.

---

## M2c — Level 1 is forward only in \(t\)

**Textbook statement.**

\[
K(x_k,t_k;x_{k-1},t_{k-1})
\]

is composed on a partition satisfying

\[
t_k-t_{k-1}>0.
\]

The corresponding extended table is

\[
U_{(b,k'),(a,k)}
=\delta_{k',k+1}K_{k+1}(b,a).
\]

Consequently,

\[
U_{(b,k'),(a,k)}\ne0
\implies t_{k'}-t_k>0.
\]

**Place.** F48. FH, Chapter 2.

**Verdict — AGREES.**

The dictionary is identical to Level 1.

**Kind.** Derived from the definition of the ordered time partition and the one-slice kernel.

---

## M3a — Product of step amplitudes

**Textbook statement.**

\[
\mathcal A[q_0,\ldots,q_n]
=
\prod_{k=1}^{n}
\langle q_k|\widehat U_k|q_{k-1}\rangle .
\]

For no transitions,

\[
\prod_{k=1}^{0}(\cdots)=1.
\]

**Place.** F48. FH, Chapter 2. NC, §2.2.

**Verdict — AGREES.**

\[
\phi_U[\gamma]=\mathcal A[\gamma],
\qquad
U(\gamma(k),\gamma(k-1))
=\langle q_k|\widehat U_k|q_{k-1}\rangle .
\]

Time-dependent tables are represented by including the slice index in the point.

**Kind.** Amplitude-composition postulate in the path formulation. Derived by operator composition in the Hilbert-space formulation.

---

## M3b — Sum over all paths

**Textbook statement.**

\[
K(b,a)=
\sum_{q_1,\ldots,q_{n-1}}
\prod_{k=1}^{n}
K_k(q_k,q_{k-1}),
\]

with \(q_0=a\) and \(q_n=b\).

Each sequence of intermediate labels contributes separately.

**Place.** F48, Postulate I. FH, Chapter 2.

**Verdict — AGREES.**

\[
K(b,a)=G_n(b,a)
\]

for the corresponding finite kernel.

**Kind.** Superposition of amplitudes is a quantum postulate. The finite matrix expansion also follows by inserting complete sets of basis states.

---

## M3c — Sum over paths equals matrix powers

**Textbook statement.**

\[
I=\sum_m|m\rangle\langle m|,
\]

and hence

\[
\langle b|U^{n+1}|a\rangle
=
\sum_m
\langle b|U|m\rangle
\langle m|U^n|a\rangle .
\]

Iteration gives the complete path expansion.

**Place.** NC, §§2.1–2.2. FH, Chapters 2–3.

**Verdict — AGREES.**

\[
G_n(b,a)=\langle b|U^n|a\rangle=(U^n)_{ba}.
\]

This identity holds for arbitrary finite complex matrices. Unitarity is unnecessary.

**Kind.** Derived mathematical result from matrix multiplication and completeness.

---

## M3d — Normalized squared amplitudes

**Textbook statement.**

For a nonzero state vector \(|v\rangle\) measured in an orthonormal basis,

\[
p(b)=
\frac{|\langle b|v\rangle|^2}
{\langle v|v\rangle}.
\]

**Place.** G, Chapters 1 and 3. NC, §2.2. Born's probability interpretation originates in *Zur Quantenmechanik der Stoßvorgänge* (1926).

**Verdict — AGREES.**

\[
|v\rangle=U^n|a\rangle,
\qquad
\langle v|v\rangle=Z_n(a).
\]

The correspondence is exact whenever \(Z_n(a)>0\).

It establishes the same probability normalization. It does not establish that every \(U\) is the time evolution of an isolated quantum system.

**Kind.** Born-rule postulate, combined with vector normalization.

---

## M3e — Single-path and pairwise terms

**Textbook statement.**

\[
I=\left|\sum_j A_je^{i\theta_j}\right|^2
=
\sum_j A_j^2+
2\sum_{j<l}A_jA_l
\cos(\theta_j-\theta_l).
\]

For common \(A_j=A\),

\[
I=A^2\left[
|J|+2\sum_{j<l}\cos(\theta_j-\theta_l)
\right].
\]

**Place.** FH, Chapter 2. Hecht, *Optics*, Chapter 9, interference.

**Verdict — AGREES.**

\[
z_j=A_je^{i\theta_j}.
\]

The first identity in M3e also covers unequal magnitudes and zero amplitudes.

**Kind.** Derived from complex multiplication and, for its probability interpretation, the Born rule.

---

## M3f — Experimental path formula

**Textbook statement.**

Feynman's postulates give

\[
P=\left|\sum_j\phi_j\right|^2,
\]

with the action-phase prescription

\[
\phi_j=Ae^{iS_j/\hbar}
\]

in the equal-weight time-sliced construction.

For the nonrelativistic free particle in one spatial dimension,

\[
K(x',t+\epsilon;x,t)
=
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{1/2}
\exp\left[
\frac{im(x'-x)^2}{2\hbar\epsilon}
\right].
\]

The prefactor is independent of the two endpoint positions.

**Place.** F48, Postulates I and II. FH, Chapters 2–3. Wen, equations (2)–(5), as supplied.

**Verdict — AGREES IN A SPECIAL CASE.**

The equal-magnitude action prescription applies directly when the step prefactors have a path-independent product. The free-particle kernel with fixed time slices has this property.

The optical quadratic phase agrees under

\[
\frac{m}{2\hbar\epsilon}
=
\frac{\pi}{\lambda c\epsilon},
\qquad
m=\frac{2\pi\hbar}{\lambda c}.
\]

This is the effective mass dictionary for the quadratic propagation equation. It does not assign a nonzero invariant rest mass to the photon.

An arbitrary interacting kernel or arbitrary complex \(U\) need not have equal path magnitudes.

**Kind.**

- Amplitude summation and action-phase weighting are postulates of the original path formulation.
- The free kernel is derived from the free Schrödinger Hamiltonian.
- The experimental comparison is an observation and reconstruction reported in Wen.

**Observation record.** The supplied experimental values are \(795\,\mathrm{nm}\), 17 places and five steps, with single-step fidelity \(98.5\%\), error \((8.17\pm3.50)\%\), Postulate I figures \(4.45\%\) and \(94.4\%\), with \(94.9\%\) also reported in the Introduction, and Postulate II figures \(17.4\%\), \(18.0\%\) and \(94.7\%\). I cannot independently resolve or verify those figures here.

---

## M4 — Counting turns

**Textbook statement.**

In the one-space-dimensional relativistic checkerboard construction, the permitted directions are

\[
s_k\in\{-1,+1\}.
\]

The reversal count is

\[
R=\sum_{k=1}^{n-1}
\mathbf1_{\{s_{k+1}\ne s_k\}}.
\]

**Place.** FH, Chapter 2, Problem 2-6.

**Verdict — AGREES IN A SPECIAL CASE.**

The counts agree exactly when every step moves in the coordinate being counted.

The textbook checkerboard has no zero spatial displacement per step. It therefore does not supply the general prescription of retaining the previous nonzero sign across intervening zero displacements.

**Kind.** Definition within a particular relativistic path construction.

---

## M5a — Independent complex factors for turns

**Textbook statement.**

In the Feynman checkerboard construction, a path with \(R\) reversals receives a factor of the form

\[
(i m c^2\epsilon/\hbar)^R,
\]

up to the chosen phase convention and overall normalization.

The original construction takes a continuum limit of the checkerboard sum to obtain the \(1+1\)-dimensional Dirac propagator.

A finite exactly unitary two-direction step can also be formed with the coin matrix

\[
B(\alpha)=
\begin{pmatrix}
\cos\alpha&i\sin\alpha\\
i\sin\alpha&\cos\alpha
\end{pmatrix}.
\]

Where \(\cos\alpha\ne0\), its path product contains

\[
(\cos\alpha)^n(i\tan\alpha)^R.
\]

**Place.** FH, Chapter 2, Problem 2-6. The finite unitary quantum-walk formulation, from memory.

**Verdict — AGREES IN A SPECIAL CASE.**

For one moving coordinate with no zero steps,

\[
\operatorname{turns}_i(\gamma)=R,
\]

and either

\[
\tau=imc^2\epsilon/\hbar
\]

in the checkerboard prescription, or

\[
\tau=i\tan\alpha
\]

with the common finite-step factor absorbed into \(U\).

There is no corresponding universal textbook prescription for independent arbitrary

\[
\tau_i\in\mathbb C
\]

on every event and internal coordinate.

**Kind.** A specified weighting prescription in the checkerboard construction. The finite coin formula is derived from matrix multiplication.

---

## M5b — Whether the turn factors are fixed

**Textbook statement.**

For the ordinary Schrödinger kernel,

\[
\mathcal A[\gamma]=\prod_k K_k,
\]

with no separately specified coordinate-turn multiplier.

In the checkerboard construction, the reversal weight is related to the mass and step duration by the specified checkerboard prescription.

There is no standard Schrödinger parameter called \(\tau_t\) satisfying a general equation

\[
\tau_t=F(H,\psi).
\]

**Place.** FH, Chapters 2–4.

**Verdict — SILENT.**

Textbook physics does not determine the document's independent \(\tau_i\) for general \(U\). Particular models determine their own reversal weights.

**Kind.** Absence of a corresponding general physical parameter. The checkerboard relation is model-specific.

---

## M6 — Three-component direction memory

**Textbook statement.**

A standard two-direction quantum walk has

\[
\Psi_n(x)=
\begin{pmatrix}
\Psi_{n,+}(x)\\
\Psi_{n,-}(x)
\end{pmatrix},
\]

with an evolution such as

\[
\Psi_{n+1}=S_{\mathrm{shift}}
(I\otimes B)\Psi_n.
\]

The direction label stores the direction required for the next transition.

More generally, a finite history-dependent transition can be represented on an extended state space by

\[
W_{(b,d'),(a,d)}
=
U_{ba}\,
\mathbf1_{\{d'=f(d,a,b)\}}\,
w(d,a,b).
\]

**Place.** FH, Chapter 2, Problem 2-6, for two-direction propagation. General transfer-matrix and finite-memory construction, from memory.

**Verdict — AGREES IN A SPECIAL CASE.**

The dictionary for the extended representation is

\[
f=\operatorname{upd},
\qquad
w=\tau^{\mathbf1_{\{\mathrm{turn}\}}}.
\]

For no zero displacements, after the first step the accessible direction states reduce to \(+\) and \(-\).

The complete physical three-part wave

\[
\Psi(\omega,+),\quad
\Psi(\omega,-),\quad
\Psi(\omega,\varnothing)
\]

with the exact prescribed initialization, zero-step memory and coherent final sum is not a general textbook quantum-mechanical requirement.

In particular, the textbook operation of ignoring an orthogonal internal label in a measurement generally gives

\[
p(b)=\sum_d|\Psi(b,d)|^2,
\]

whereas M6 computes the amplitude

\[
\sum_d\Psi(b,d).
\]

Those are different operations. M6 specifically defines the latter.

**Kind.** Derived transfer-matrix representation. The physical interpretation of its three components is an additional model construction.

---

## M7a — Closed paths and factor one

**Textbook statement.**

For a monochromatic wave completing a circuit of length \(L\),

\[
A_{\mathrm{out}}=zA_{\mathrm{in}},
\qquad
z=e^{ikL}
\]

in a lossless scalar example.

Exact return of the complex amplitude requires

\[
z=1.
\]

More generally, a round-trip gain and phase give

\[
z=g e^{i\theta},
\]

and exact amplitude return requires

\[
g=1,\qquad \theta\in2\pi\mathbb Z.
\]

**Place.** Optical resonator self-consistency conditions, from memory. Hecht, *Optics*, Chapter 9, for multiple-beam phase accumulation.

**Verdict — AGREES IN A SPECIAL CASE.**

The identification is exact for a scalar circuit whose total multiplier is the product of its step factors.

A general quantum history satisfying

\[
\gamma(0)=\gamma(m)
\]

has no textbook requirement that its individual amplitude equal one.

**Kind.** Definition of a closed history, together with the amplitude self-consistency condition in the scalar resonator case.

---

## M7b — Repetition of a closed path

**Textbook statement.**

If one circuit multiplies an amplitude by \(z\), then

\[
A_r=z^rA_0.
\]

**Place.** Hecht, *Optics*, Chapter 9. FH, Chapter 2.

**Verdict — AGREES.**

\[
A_r/A_0=\phi_U[\lambda^r],
\qquad z=\phi_U[\lambda].
\]

**Kind.** Derived from repeated multiplication.

---

## M7c — Cancellation of repeated phases

**Textbook statement.**

For \(z=e^{i\theta}\),

\[
\sum_{r=0}^{R-1}e^{ir\theta}
=
e^{i(R-1)\theta/2}
\frac{\sin(R\theta/2)}{\sin(\theta/2)}
\]

when \(\theta\notin2\pi\mathbb Z\).

At \(\theta\in2\pi\mathbb Z\), the sum is \(R\).

Consequently,

\[
\left|\frac1R\sum_{r=0}^{R-1}z^r\right|
\le \frac{2}{R|1-z|}
\]

for \(z\ne1\).

**Place.** Hecht, *Optics*, Chapters 9–10, multiple-beam interference and diffraction gratings.

**Verdict — AGREES.**

The sine expression and M7c's geometric expression are algebraically identical.

**Kind.** Derived mathematical result.

---

## M7d — Standing for a trip

**Textbook statement.**

An exactly self-reproducing field of a round-trip operator satisfies

\[
C|\psi\rangle=|\psi\rangle.
\]

For an eigenmode with general multiplier,

\[
C|\psi\rangle=\mu|\psi\rangle,
\]

exact complex-amplitude return requires \(\mu=1\).

**Place.** Optical resonator eigenmode theory, from memory. The corresponding fixed-vector space appears in VN.

**Verdict — AGREES.**

\[
\operatorname{Fix}(C)=\ker(C-I).
\]

The equation is the exact fixed-vector condition. The separate textbook concept of a stationary quantum state permits other phase multipliers.

**Kind.** Definition of an invariant vector and a resonator self-consistency condition.

---

## M7e — Projection by averaging trips

**Textbook statement.**

The mean ergodic theorem for a unitary operator gives

\[
\lim_{R\to\infty}
\frac1R\sum_{r=0}^{R-1}C^r\psi=P\psi,
\]

where

\[
P=P_{\ker(I-C)}.
\]

For a finite-dimensional unitary operator,

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r-P
\right\|
=
\max_{\mu\ne1}
\left|\frac{1-\mu^R}{R(1-\mu)}\right|
\le
\frac{2}{R\min_{\mu\ne1}|1-\mu|}.
\]

**Place.** VN for the mean ergodic theorem. NC, §2.1, for the spectral theorem. The explicit finite-dimensional bound follows directly.

**Verdict — AGREES.**

The projection, spectral separation \(g\), and operator norm coincide exactly.

The finite-dimensional hypothesis gives operator-norm convergence with the stated bound. The general infinite-dimensional mean ergodic theorem gives strong convergence without that universal bound.

**Kind.** Derived theorem from unitarity, the spectral theorem and the geometric sum.

---

## M8 — Collapse as one point and the wave from that point

**Textbook statement.**

An ideal rank-one projective measurement with outcome \(o\) has projector

\[
P_o=|o\rangle\langle o|,
\]

and conditional state

\[
|\psi_{\mathrm{after}}\rangle
=
\frac{P_o|\psi_{\mathrm{before}}\rangle}
{\sqrt{\langle\psi_{\mathrm{before}}|P_o|
\psi_{\mathrm{before}}\rangle}}.
\]

Up to a global phase, the resulting state is \(|o\rangle\).

Subsequent evolution gives

\[
\psi_n(b)=\langle b|U^n|o\rangle.
\]

**Place.** G, Chapter 3. NC, §2.2.

**Verdict — AGREES IN A SPECIAL CASE.**

The exact correspondence requires a rank-one outcome in the chosen point basis, followed by the corresponding evolution. For the ordinary path sum,

\[
\tau_i=1
\]

gives the direct matrix-power correspondence.

The textbook measurement postulate does not generally identify collapse with one event in a joint spacetime-and-internal-coordinate set. It also allows degenerate projectors and more general measurement operators.

**Kind.** Measurement postulate and subsequent derived propagation.

---

## M8a — Point initial condition

**Textbook statement.**

A state prepared in basis state \(|o\rangle\) satisfies

\[
\langle b|o\rangle=\delta_{bo}.
\]

The zero-duration propagator satisfies

\[
K(b,t;a,t)=\delta_{ba}
\]

for a discrete orthonormal basis.

**Place.** NC, §§2.1–2.2. FH, Chapters 2–3.

**Verdict — AGREES.**

\[
\psi_0^o(b)=\delta_{bo}.
\]

The mathematics requires no particular number of coordinates.

**Kind.** Derived from basis orthonormality and the identity operator.

---

# 2. Evolution, temporal direction and reconstruction

## M9.0 — Symmetric unitary step matrices

**Textbook statement.**

For unitary \(V\),

\[
V^{-1}=V^\dagger.
\]

If additionally \(V^T=V\),

\[
V^{-1}=\overline V.
\]

Writing

\[
V=C+iS,
\]

with real \(C,S\), gives

\[
C^2+S^2=I,\qquad [C,S]=0.
\]

For a time-independent real symmetric Hamiltonian,

\[
V=e^{-iH\epsilon/\hbar},
\]

and

\[
V^T=V,\qquad V^\dagger V=I.
\]

**Place.** NC, §§2.1–2.2. G, Chapter 2, for time-independent Hamiltonian evolution.

**Verdict — AGREES.**

All symbols correspond directly.

The symmetry restriction is material. A general Hermitian \(H\) gives a unitary propagator without necessarily giving a symmetric one.

**Kind.** Derived from unitarity, transpose symmetry and the spectral theorem.

---

## M9a — Equal sum of forward and inverse evolution

**Textbook statement.**

For self-adjoint \(H\),

\[
\frac12\left(
e^{-iHt/\hbar}+e^{iHt/\hbar}
\right)
=\cos(Ht/\hbar).
\]

For real \(H\), the cosine matrix is real.

Also,

\[
\cos(Ht/\hbar)^\dagger\cos(Ht/\hbar)
=
\cos^2(Ht/\hbar).
\]

This equals \(I\) precisely when every spectral value obeys

\[
Et/\hbar\in\pi\mathbb Z.
\]

**Place.** NC, §2.1, matrix functions and spectral decomposition. Time evolution in G, Chapter 2.

**Verdict — AGREES.**

\[
t=n\epsilon,\qquad
V=e^{-iH\epsilon/\hbar}.
\]

For the condition to hold at every integer \(n\), it suffices and is necessary that it hold at \(n=1\), giving

\[
\operatorname{spec}(V)\subseteq\{1,-1\}.
\]

The minus combination gives

\[
\frac12(V^n-V^{-n})=i\operatorname{Im}(V^n).
\]

**Kind.** Derived mathematical identities from the spectral representation of time evolution.

---

## M9b — Standing in \(t\) defined by temporal evenness

**Textbook statement.**

Temporal evenness is defined by

\[
f(-t)=f(t).
\]

A standard classical standing-wave solution can have the form

\[
u(x,t)=A\cos(kx+\alpha)\cos(\omega t+\beta).
\]

It is even about \(t=0\) only under the corresponding restriction on \(\beta\).

Quantum time reversal for a spinless particle in a real, time-reversal-invariant Hamiltonian is represented by

\[
(\mathcal T\psi)(x,t)=\psi^*(x,-t).
\]

**Place.** Classical standing waves, from memory. Wigner's time-reversal formulation and Sakurai, *Modern Quantum Mechanics*, chapter on symmetry in quantum mechanics.

**Verdict — SILENT.**

The mathematical property

\[
\Phi_{-n}=\Phi_n
\]

is ordinary evenness.

Textbook physics does not generally define a wave as standing in coordinate time if and only if it has this property.

It differs from both spatial standing-wave conditions and quantum time-reversal symmetry.

**Kind.** The textbook evenness condition is a definition. Quantum time reversal is a symmetry operation. M9b supplies a separate definition.

---

## M9c — Exact criterion for temporal evenness

**Textbook statement.**

For an invertible evolution operator,

\[
V^n\psi=V^{-n}\psi
\quad\forall n\in\mathbb Z
\]

if and only if

\[
V^2\psi=\psi.
\]

For a unitary operator,

\[
\psi\in\ker(V-I)\oplus\ker(V+I).
\]

The symmetrized sequence satisfies

\[
\frac12(V^{-n}+V^n)\psi
=
\frac12(V^n+V^{-n})\psi.
\]

**Place.** Spectral theorem in NC, §2.1. The particular evenness criterion follows directly, from memory as a combined statement.

**Verdict — AGREES.**

For \(V=e^{-iH\epsilon/\hbar}\), the forward sequence is even exactly on spectral components satisfying

\[
E\epsilon/\hbar\in\pi\mathbb Z.
\]

If evenness is required continuously for all real \(t\), the corresponding condition becomes

\[
H\psi_0=0.
\]

That continuous statement has a different domain from the discrete result.

**Kind.** Derived algebraic result. The identification of evenness with standing in \(t\) remains specific to M9b.

---

## M10a — Finite Schrödinger evolution

**Textbook statement.**

For an isolated quantum system,

\[
i\hbar\frac{d}{dt}|\psi(t)\rangle
=H(t)|\psi(t)\rangle,
\]

and

\[
|\psi(t_k)\rangle
=
U(t_k,t_{k-1})|\psi(t_{k-1})\rangle,
\]

where

\[
U(t_k,t_{k-1})
=
\mathcal T\exp\left[
-\frac{i}{\hbar}
\int_{t_{k-1}}^{t_k}H(s)\,ds
\right].
\]

In a finite orthonormal basis,

\[
\psi_k(b)
=
\sum_m
\langle b|U(t_k,t_{k-1})|m\rangle
\psi_{k-1}(m).
\]

**Place.** G, Chapters 1–2. NC, §2.2. Time-ordered evolution, from memory.

**Verdict — AGREES IN A SPECIAL CASE.**

The isolated-system correspondence is exact when

\[
K_k=U(t_k,t_{k-1}),
\qquad K_k^\dagger K_k=I.
\]

The document's definition allows arbitrary complex \(K_k\), including nonunitary and singular matrices.

Such matrices can occur in other textbook constructions, including conditional measurements and effective propagation. They are not all isolated-system Schrödinger propagators.

**Kind.** Schrödinger evolution is a dynamical postulate. Its finite matrix representation is derived.

---

## M10b — Whole evolution as the full path sum

**Textbook statement.**

\[
\begin{aligned}
\psi_M(b)
&=\langle b|K_M\cdots K_1|\psi_0\rangle\\
&=\sum_{a,x_1,\ldots,x_{M-1}}
K_M(b,x_{M-1})\cdots K_1(x_1,a)\psi_0(a).
\end{aligned}
\]

**Place.** F48. FH, Chapters 2–4.

**Verdict — AGREES.**

\[
G_M((b,M),(a,0))
=(K_M\cdots K_1)_{ba}.
\]

The identity is exact for any finite matrices.

**Kind.** Derived from matrix multiplication and completeness.

---

## M10c — Removing spatial reversals

**Textbook statement.**

The two-step composition is

\[
K(b,a)=\sum_mK_2(b,m)K_1(m,a).
\]

A restriction to intermediate positions between the endpoints gives

\[
K_{\mathrm{restricted}}(b,a)
=
\sum_{\min(a,b)\le m\le\max(a,b)}
K_2(b,m)K_1(m,a).
\]

Therefore,

\[
K-K_{\mathrm{restricted}}
=
\sum_{m<\min(a,b)\,\lor\,m>\max(a,b)}
K_2(b,m)K_1(m,a).
\]

**Place.** FH, Chapter 2, for unrestricted composition. Goodman, Chapter 4, for the quadratic optical kernel.

**Verdict — AGREES.**

The restriction is exactly

\[
(m-a)(b-m)\ge0.
\]

With the supplied grid and quadratic phase, the unrestricted amplitude is

\[
1+2\sum_{k=1}^{8}
\exp\left(
2\pi i\frac{41209k^2}{13250000}
\right),
\]

and the restricted amplitude is exactly \(1\).

The supplied six-decimal-place values are

\[
|G_2|=15.563771,\qquad
|G_2|^{-2}=0.004128
\]

when displayed at that precision. The exponential sum is the exact specification.

The quadratic optical kernel is the Fresnel kernel. The finite sum is exact for that kernel.

**Kind.** Derived from unrestricted composition and partition of a finite sum. The quadratic optical phase has a separate physical derivation and domain.

---

## M10d — Number of histories containing spatial turns

**Textbook statement.**

For \(n\) transitions among \(q\) sites from a fixed start, the number of unrestricted sequences is

\[
q^n.
\]

For a weakly increasing sequence of length \(n\) drawn from \(p\) ordered values,

\[
N_{\mathrm{increasing}}=
\binom{p+n-1}{n}.
\]

**Place.** Elementary combinatorics, from memory. The equivalent occupation-number counting appears in standard statistical mechanics.

**Verdict — AGREES.**

Here

\[
q=17,\qquad p=9,\qquad n=5.
\]

Consequently,

\[
17^5=1,419,857,
\]

\[
2\binom{13}{5}-1=2,573,
\]

and

\[
1,419,857-2,573=1,417,284.
\]

The subtraction of one removes the duplicated constant sequence.

**Kind.** Derived combinatorial result.

---

## M10e — Experimental comparison with the complete sum

**Textbook statement.**

\[
P(b)=
\left|
\sum_{x_1,x_2,x_3,x_4}
K_5(b,x_4)\cdots K_1(x_1,a)
\right|^2
\]

with the appropriate common normalization.

For 17 choices of each intermediate position,

\[
17^4=83,521
\]

terms contribute to each final position.

**Place.** F48, Postulate I. Wen, as supplied in M3f.

**Verdict — AGREES.**

The mathematical probability formula is the textbook coherent sum. The experimental agreement is the reported observation in Wen.

The record supplied does not include an experimental comparison with the restricted sum in M10c.

**Kind.** Born-rule and amplitude-superposition postulates, finite counting, and a reported experimental observation.

---

## M11a — Forward temporal propagation gives the finite wave

**Textbook statement.**

For ordered time slices,

\[
\psi(t_M)=U(t_M,t_{M-1})\cdots U(t_1,t_0)\psi(t_0).
\]

Inserting intermediate spatial resolutions of identity gives

\[
\psi_M(b)=\sum_aG_M((b,M),(a,0))\psi_0(a),
\]

with every contributing temporal increment positive.

**Place.** F48. FH, Chapters 2–4.

**Verdict — AGREES IN A SPECIAL CASE.**

The identification with textbook isolated-system Schrödinger evolution requires the \(K_k\) of M10a to be the corresponding propagators.

The forward-only composition identity itself holds for every Level 1 matrix table.

**Kind.** Derived from ordered time evolution and completeness.

---

## M11b — Temporal steps in both directions

**Textbook statement.**

For ordered nonrelativistic histories,

\[
t_{k+1}>t_k.
\]

For relativistic field propagators, both time orderings occur. For example, the free complex scalar Feynman propagator contains

\[
D_F(x-y)=
\theta(x^0-y^0)D^+(x-y)
+
\theta(y^0-x^0)D^+(y-x).
\]

No general consequence of this formula is the requirement

\[
\exists(a,b):U(b,a)\ne0,\ \delta_t(b,a)>0,
\]

together with

\[
\exists(c,d):U(d,c)\ne0,\ \delta_t(d,c)<0
\]

for the document's specified step table.

**Place.** FH, Chapter 2. PS, §2.4. Feynman, *The Theory of Positrons* (1949).

**Verdict — SILENT.**

The textbook contains theories with both temporal orderings and parametrized histories with reversed coordinate-time increments. It supplies no universal law requiring M11b's finite-table support.

**Kind.** M11b is a model premise. The textbook Feynman propagator is derived from time-ordered field products and the field's mode expansion.

---

## M11c — Bidirectional time walk, inverse steps and turn factors

**Textbook statement.**

Commuting forward and inverse matrices give

\[
V^{s_N}\cdots V^{s_1}
=
V^{\sum_ks_k},
\qquad s_k\in\{-1,1\}.
\]

The ordinary symmetric walk has multiplicity

\[
N_N(j)=
\begin{cases}
\displaystyle\binom N{(N+j)/2},&N+j\text{ even},\\
0,&N+j\text{ odd}.
\end{cases}
\]

A direction-dependent transfer matrix generates the weighted multiplicity

\[
T_N(j;\tau)=
\sum_{\sum s_k=j}\tau^{\operatorname{changes}(s)}.
\]

These mathematical constructions occur in random walks, transfer matrices and reversible computational clock constructions.

The textbook distinction between a complex amplitude and its magnitude is

\[
A=\rho e^{i\theta},
\qquad |A|=\rho.
\]

**Place.** NC, §§2.1–2.2. Feynman, *Quantum Mechanical Computers*, Foundations of Physics **16**, 507–531 (1986), for reversible computational propagation. The particular weighted temporal walk, from memory.

**Verdict — DISAGREES**, specifically on the assertion that the **size** of the return wave fixes complex \(\tau\).

The main factorization agrees exactly with the stated matrix algebra:

\[
G_N^\tau((b,j),(a,0))
=
2^{-N}T_N(j;\tau)(V^j)_{ba}.
\]

For \(N=2\),

\[
G_2^\tau((a,0),(a,0))=\frac{\tau}{2}.
\]

Therefore,

\[
\boxed{
|G_2^\tau((a,0),(a,0))|
=\frac{|\tau|}{2}
}
\]

and

\[
\boxed{
|G_2^\tau((a,0),(a,0))|^2
=\frac{|\tau|^2}{4}.
}
\]

For instance,

\[
\tau_1=1,\qquad \tau_2=-1
\]

give identical return sizes,

\[
|G_2^{\tau_1}|=|G_2^{\tau_2}|=\frac12,
\]

and different complex amplitudes,

\[
G_2^{\tau_1}=\frac12,\qquad
G_2^{\tau_2}=-\frac12.
\]

The complex return amplitude fixes \(\tau\) exactly. Its magnitude fixes \(|\tau|\).

There is a further distinction concerning distributions over \(j\). Because \(T_N\) has real coefficients,

\[
T_N(j;\overline\tau)
=
\overline{T_N(j;\tau)}.
\]

Consequently,

\[
|T_N(j;\overline\tau)|^2=
|T_N(j;\tau)|^2
\]

for every \(N,j\). Even the entire collection of separate intensity distributions cannot, in general, distinguish \(\tau\) from \(\overline\tau\).

The textbook has no universal physical counterpart to the complete finite temporal-walk construction in M11c.

**Kind.** The factorization is a derived result. The underlying step construction is a model specification. The distinction between magnitude and phase is a definition of complex numbers, with squared magnitude entering the Born postulate.

**Deciding observation.** No distinct return-size prediction exists between the two descriptions, since the document's own amplitude equation gives the equality above.

An operational distinction is available through interference with a coherent reference of amplitude \(1/2\). For the two stated values,

\[
\left|\frac12+\frac12\right|^2=1,
\]

\[
\left|\frac12-\frac12\right|^2=0.
\]

The isolated return intensity is \(1/4\) in both cases. A phase-sensitive observation distinguishes amplitudes that the return magnitude alone cannot distinguish.

---

## M12a — Real second-order wave constructed from Schrödinger evolution

**Textbook statement.**

For a time-independent real Hamiltonian,

\[
i\hbar\dot\psi=H\psi
\]

implies

\[
\hbar^2\ddot\psi=-H^2\psi,
\]

and

\[
\hbar^2\ddot{\overline\psi}
=-H^2\overline\psi.
\]

Thus

\[
\phi=\psi+\overline\psi
\]

satisfies

\[
\hbar^2\ddot\phi+H^2\phi=0.
\]

In a real eigenbasis,

\[
\psi_\alpha(t)=a_\alpha e^{-iE_\alpha t/\hbar},
\]

\[
\phi_\alpha(t)=
a_\alpha e^{-iE_\alpha t/\hbar}
+\overline{a_\alpha}e^{iE_\alpha t/\hbar}.
\]

**Place.** G, Chapter 2, for Schrödinger evolution. Classical normal-mode decomposition and real-field frequency decomposition, from memory. PS, Chapter 2, for the corresponding real-field mode decomposition.

**Verdict — AGREES.**

The correspondence is exact for the stated time-independent real \(H\).

The relation

\[
\overline{\psi(t)}=\psi(-t)
\]

holds for all \(t\) exactly when \(\psi(0)\) is real.

A real \(\phi\) can contain sine components, including the document's exact example

\[
\phi(t)=2\sin(Et/\hbar).
\]

**Kind.** Derived from Schrödinger evolution, reality of \(H\), and differentiation.

---

## M12b — Recovery from a real wave and its derivative

**Textbook statement.**

For a real oscillator coordinate satisfying

\[
\ddot q+\omega^2q=0,\qquad \omega\ne0,
\]

one complex component is

\[
a(t)=\frac12\left(q+\frac{i}{\omega}\dot q\right).
\]

It satisfies

\[
\dot a=-i\omega a.
\]

For a real symmetric invertible matrix \(H\), apply this separately to its eigenspaces with signed frequency

\[
\omega_\alpha=E_\alpha/\hbar.
\]

**Place.** Classical oscillator normal modes and complex amplitude decomposition, from memory. PS, Chapter 2, for positive- and negative-frequency decomposition in the positive-frequency case.

**Verdict — AGREES.**

The matrix form is exactly

\[
\psi=
\frac12\left(\phi+i\hbar H^{-1}\dot\phi\right).
\]

For negative eigenvalues of \(H\), the selected frequency branch is determined by the signed \(E_\alpha\). It need not be the textbook positive-frequency branch.

The recovery requires the specified invertibility.

**Kind.** Derived oscillator decomposition and spectral theorem.

---

## M12c — Recovery in discrete time

**Textbook statement.**

For a scalar unitary eigenvalue

\[
\mu=e^{i\alpha},
\]

a real sequence assembled from the two conjugate modes satisfies

\[
q_{n+1}+q_{n-1}=2\cos\alpha\,q_n.
\]

When \(\sin\alpha\ne0\),

\[
a_n=
\frac12\left[
q_n+i\frac{\cos\alpha\,q_n-q_{n+1}}
{\sin\alpha}
\right]
\]

satisfies

\[
a_{n+1}=e^{i\alpha}a_n.
\]

**Place.** Discrete harmonic oscillator and linear recurrence theory, from memory. NC, §2.1, for simultaneous spectral decomposition.

**Verdict — AGREES.**

The matrix dictionary is

\[
\cos\alpha\longleftrightarrow C,
\qquad
\sin\alpha\longleftrightarrow S.
\]

Because \(C,S\) are commuting real symmetric matrices, the scalar calculation applies simultaneously on their common eigenbasis.

The inversion condition is exactly

\[
\det S\ne0,
\]

equivalently

\[
\operatorname{spec}(V)\cap\{1,-1\}
=\varnothing.
\]

**Kind.** Derived recurrence and spectral decomposition.

---

## M13a — Real and imaginary parts from neighboring temporal data

**Textbook statement.**

For the complex oscillator amplitude,

\[
\operatorname{Re}a=\frac q2,
\qquad
\operatorname{Im}a=\frac{\dot q}{2\omega}.
\]

For the discrete counterpart,

\[
\operatorname{Re}a_n=\frac{q_n}{2},
\]

\[
\operatorname{Im}a_n=
\frac{\cos\alpha\,q_n-q_{n+1}}
{2\sin\alpha}.
\]

**Place.** Normal-mode and recurrence decomposition, from memory.

**Verdict — AGREES.**

The matrix substitutions are exactly those of M12b and M12c.

The real wave at a single time does not, in general, determine the imaginary quadrature. Its temporal derivative or the specified next sample supplies that missing data under the stated inversion conditions.

**Kind.** Derived from M12b and M12c's reconstruction identities.

---

## M13b — Phase reconstructed from the two quadratures

**Textbook statement.**

For a nonzero complex number,

\[
\psi=|\psi|e^{i\theta},
\]

with

\[
\theta=
\operatorname{atan2}
(\operatorname{Im}\psi,\operatorname{Re}\psi)
\pmod{2\pi}.
\]

**Place.** G, Chapters 1–2, for complex wavefunctions and phase. The polar representation is elementary complex analysis.

**Verdict — AGREES.**

Upon using M12b,

\[
\theta(x)=
\operatorname{atan2}
\left(
\hbar(H^{-1}\dot\phi)(x),
\phi(x)
\right)
\pmod{2\pi}.
\]

The common positive factor \(1/2\) cancels.

**Kind.** Definition of complex phase and derived substitution.

---

## M13c — Probability current

**Textbook statement.**

The continuum Schrödinger equation with real scalar potential and kinetic operator

\[
-\frac{\hbar^2}{2m}\partial_x^2
\]

gives

\[
j_{\mathrm{continuum}}
=
\frac{\hbar}{m}
\operatorname{Im}
(\overline\psi\,\partial_x\psi).
\]

For a general discrete Hermitian Hamiltonian with site probabilities

\[
P_a=|\psi_a|^2,
\]

the directed probability current from \(a\) to \(b\) is

\[
J_{a\to b}
=
-\frac{2}{\hbar}
\operatorname{Im}
(\overline{\psi_a}H_{ab}\psi_b),
\]

and

\[
\dot P_a=-\sum_bJ_{a\to b}.
\]

For grid wavefunctions normalized by

\[
\sum_xh|\psi(x)|^2=1
\]

and the centered finite-difference kinetic Hamiltonian

\[
H_{x,x+h}=-\frac{\hbar^2}{2mh^2},
\]

the current is

\[
j_{x+h/2}
=
\frac{\hbar}{mh}
\operatorname{Im}
(\overline{\psi(x)}\psi(x+h)).
\]

**Place.** G, Chapter 1, for the continuity equation and continuum probability current. The discrete bond-current result, from memory, follows exactly from the discrete Schrödinger equation.

**Verdict — DISAGREES**, specifically on the stated sufficiency of one common nearest-neighbor strength.

The algebraic transformation in M13c agrees exactly:

\[
j=
\frac{\hbar}{4mh}
(\phi_x\chi_{x+h}-\chi_x\phi_{x+h}).
\]

The general discrete current in M13c also agrees exactly with the site-probability convention.

The remaining issue is the coefficient. Write the common real nearest-neighbor coupling as

\[
H_{x,x+h}=-\kappa.
\]

Under the grid-density normalization, the exact current is

\[
j_{x+h/2}
=
\frac{2h\kappa}{\hbar}
\operatorname{Im}
(\overline{\psi(x)}\psi(x+h)).
\]

Equality with the stated current for every wave requires

\[
\boxed{
\kappa=\frac{\hbar^2}{2mh^2}.
}
\]

Nearest-neighbor support and a common strength alone do not impose this equation.

Under site-probability normalization, the corresponding equality instead requires

\[
\kappa=\frac{\hbar^2}{2mh}.
\]

The normalization convention and coupling coefficient determine the comparison.

The result

\[
\dot\phi=0\implies j=0
\]

holds exactly in the stated real, invertible setting.

**Kind.** The current is derived from Schrödinger evolution, the Born rule and the continuity equation. The coefficient in the particular lattice expression additionally uses the specified kinetic coupling.

**Deciding observation.** Measure the instantaneous probability transfer between two sites with known hopping strength.

Take \(m>0\),

\[
H=
\begin{pmatrix}
0&-\hbar^2/(mh^2)\\
-\hbar^2/(mh^2)&0
\end{pmatrix},
\]

and

\[
\psi=
\frac1{\sqrt{2h}}
\begin{pmatrix}1\\i\end{pmatrix}.
\]

This matrix is real, symmetric and invertible, with a common nearest-neighbor strength.

The particular current definition gives

\[
j_{\mathrm{M13c}}=\frac{\hbar}{2mh^2}.
\]

The probability derivative from the stated Hamiltonian gives

\[
-\frac{d}{dt}\left(h|\psi_1|^2\right)
=
\frac{\hbar}{mh^2}.
\]

The second expression is twice the first. The general bond-current expression already present in M13c produces the Hamiltonian-dependent result when used with its corresponding normalization.

---

# 3. Optical and continuum integrals

## M14 — Quadratic optical phase and exact geometric length

**Textbook statement.**

For monochromatic propagation in a homogeneous medium,

\[
k=\frac{2\pi}{\lambda},
\]

and the geometric propagation phase of a spherical wave is

\[
kL,\qquad L=\sqrt{\Delta z^2+\Delta x^2}.
\]

Relative to the axial phase, it is

\[
\Delta\Phi_{\mathrm{exact}}
=
\frac{2\pi}{\lambda}
\left(
\sqrt{\Delta z^2+\Delta x^2}-\Delta z
\right).
\]

The Fresnel quadratic phase is

\[
\Delta\Phi_{\mathrm F}
=
\frac{\pi(\Delta x)^2}{\lambda\Delta z}.
\]

**Place.** Goodman, Chapters 3–4.

**Verdict — AGREES.**

The Fresnel term is the term through second order in

\[
u=\Delta x/\Delta z.
\]

The exact difference is

\[
\Delta\Phi_{\mathrm F}-\Delta\Phi_{\mathrm{exact}}
=
\frac{2\pi}{\lambda}
\frac{(\Delta x)^4}
{4\Delta z^3
\left(
1+\frac{(\Delta x)^2}{2\Delta z^2}
+\sqrt{1+\frac{(\Delta x)^2}{\Delta z^2}}
\right)}.
\]

Therefore,

\[
0\le
\Delta\Phi_{\mathrm F}-\Delta\Phi_{\mathrm{exact}}
\le
\frac{2\pi}{\lambda}
\frac{(\Delta x)^4}{8\Delta z^3}.
\]

This bound holds for every real \(\Delta x\) and positive \(\Delta z\).

At the stated grid values the exact length bound is

\[
\frac{(97.44\times10^{-6}\,\mathrm m)^4}
{8(15\times10^{-3}\,\mathrm m)^3}.
\]

Its supplied decimal display begins

\[
3.338761039\ldots\times10^{-12}\,\mathrm m.
\]

**Kind.** Scalar propagation phase and Fresnel propagation derived from wave optics. The inequality is an exact mathematical result.

---

## M15a — Integrated heat kernel

**Textbook statement.**

The heat kernel on \(\mathbb R^d\) is

\[
K_D(r,t)
=
(4\pi Dt)^{-d/2}
e^{-r^2/(4Dt)},
\qquad D>0,\ t>0.
\]

Its time integral for \(d>2\) and \(r>0\) is the zero-frequency Green function

\[
\int_0^\infty K_D(r,t)\,dt
=
\frac{\Gamma(d/2-1)}
{4\pi^{d/2}D}\,r^{2-d}.
\]

For \(d=3\),

\[
G(r)=\frac1{4\pi Dr}.
\]

**Place.** Evans, Chapter 2, §§2.2–2.3.

**Verdict — AGREES.**

The dictionary is identical.

The textbook additionally identifies this kernel with the fundamental solution of

\[
-D\nabla^2G=\delta^{(d)}.
\]

**Kind.** Derived from the heat equation and the Green-function construction.

---

## M15b — Oscillatory time integral

**Textbook statement.**

The Fourier–Gamma integral is

\[
\int_0^\infty s^{\nu-1}e^{\pm is}\,ds
=
e^{\pm i\pi\nu/2}\Gamma(\nu),
\qquad 0<\nu<1,
\]

as an ordinary improper integral.

In particular,

\[
\int_0^\infty s^{-1/2}e^{\pm is}\,ds
=
\sqrt\pi\,e^{\pm i\pi/4}.
\]

**Place.** Fourier–Gamma and Fresnel integral formulas, from memory. FH, Chapter 3, for the free-particle oscillatory kernel.

**Verdict — AGREES.**

With

\[
a=\frac{mr^2}{2\hbar},
\]

the document's integral is exactly

\[
\frac{e^{i\,\operatorname{sign}(m)\pi/4}}
{8\pi D^{3/2}r}
\sqrt{\frac{2\hbar}{|m|}}.
\]

For the general power \(t^{-d/2}\),

\[
\nu=\frac d2-1,
\]

so ordinary improper convergence requires

\[
0<\frac d2-1<1
\iff
2<d<4.
\]

The standard normalized free Schrödinger kernel for \(m>0\) is instead

\[
K_{\mathrm{free}}(r,t)
=
\left(\frac{m}{2\pi i\hbar t}\right)^{3/2}
e^{imr^2/(2\hbar t)}.
\]

Its ordinary improper integral in three dimensions is

\[
\int_0^\infty K_{\mathrm{free}}(r,t)\,dt
=
-\frac{im}{2\pi\hbar r}.
\]

The difference in coefficients follows exactly from the different prefactors.

**Kind.** Derived integral identity. The physical free kernel is derived from the free Schrödinger Hamiltonian.

---

# 4. Round trips, stability and wavelengths

## M16a — Backward step is the inverse

**Textbook statement.**

Unitary evolution satisfies

\[
U(t_0,t_1)
=
U(t_1,t_0)^{-1}
=
U(t_1,t_0)^\dagger.
\]

Consequently,

\[
U(t_0,t_1)U(t_1,t_0)=I.
\]

For repeated identical steps,

\[
(V^{-1})^nV^n=I.
\]

**Place.** NC, §2.2. G, Chapter 2.

**Verdict — AGREES.**

The document's algebra is more general than the unitary physical construction because invertibility alone suffices.

Every vector is fixed by this trip.

**Kind.** Derived from invertibility. The physical unitary step follows from closed-system quantum dynamics.

---

## M16b — Backward step specified as the same matrix

**Textbook statement.**

Applying the same unitary operation \(2n\) times gives

\[
C=V^{2n}.
\]

With

\[
V=\sum_\mu\mu P_\mu,
\]

the invariant subspace is

\[
\ker(V^{2n}-I)
=
\bigoplus_{\mu^{2n}=1}\operatorname{ran}P_\mu.
\]

**Place.** NC, §2.1, spectral theorem.

**Verdict — AGREES.**

This is exactly the stated conditional matrix result.

The textbook inverse evolution coincides with the same one-step matrix only when

\[
V^{-1}=V
\iff
V^2=I.
\]

M16b explicitly specifies its own operation, so its conditional spectral result does not assert that the ordinary inverse propagator always equals \(V\).

**Kind.** Derived from repeated multiplication and the spectral theorem. The choice of backward operation is a separate model specification.

---

## M17a — Stability as a nonzero invariant projection

**Textbook statement.**

The mean ergodic theorem gives

\[
\lim_{R\to\infty}
\frac1R\sum_{r=0}^{R-1}C^r\psi=P\psi.
\]

Textbook unitary evolution also satisfies

\[
\|C^r\psi\|=\|\psi\|
\]

for every \(r\).

Neither statement defines general physical stability by

\[
P\psi\ne0.
\]

**Place.** VN. NC, §2.2.

**Verdict — SILENT.**

The stated equivalence

\[
P\psi\ne0
\iff
\frac1R\sum_{r=0}^{R-1}C^r\psi
\not\longrightarrow0
\]

is exactly the mean ergodic result.

The designation of this property as stability is specific to M17a.

For example,

\[
C=-I,\qquad\psi\ne0
\]

gives

\[
\|C^r\psi\|=\|\psi\|,
\qquad P\psi=0.
\]

The two mathematical conditions measure different properties.

**Kind.** The textbook projection statement is derived. M17a's stability criterion is a definition.

---

## M17b — Eigenvectors, invariant averages and multiple-trip cancellation

**Textbook statement.**

For an eigenvector,

\[
C^r\psi=\mu^r\psi.
\]

Hence

\[
\frac1R\sum_{r=0}^{R-1}C^r\psi
=
\begin{cases}
\psi,&\mu=1,\\[2mm]
\displaystyle
\frac{1-\mu^R}{R(1-\mu)}\psi,&\mu\ne1.
\end{cases}
\]

If \(\mu^k=1\) and \(\mu\ne1\), then for every positive integer \(l\),

\[
\sum_{r=0}^{lk-1}C^r\psi=0.
\]

**Place.** VN and the geometric sum. Multiple-beam interference in Hecht, Chapter 9.

**Verdict — AGREES.**

The bound is exactly

\[
\left\|
\sum_{r=0}^{R-1}C^r\psi
\right\|
\le
\frac{2\|\psi\|}{|1-\mu|}.
\]

Under M17a's definition, stability of an eigenvector is precisely \(\mu=1\).

**Kind.** Derived from the eigenvalue equation and the geometric sum.

---

## M18 — Cancellation of phase multipliers in a product state

**Textbook statement.**

For tensor-product evolution,

\[
(U_A\otimes U_B)
(|a\rangle\otimes|b\rangle)
=
U_A|a\rangle\otimes U_B|b\rangle.
\]

If

\[
U_A|a\rangle=\mu_A|a\rangle,\qquad
U_B|b\rangle=\mu_B|b\rangle,
\]

then

\[
(U_A\otimes U_B)|a,b\rangle
=
\mu_A\mu_B|a,b\rangle.
\]

**Place.** NC, §2.1, tensor products, and §2.2, composite systems.

**Verdict — AGREES.**

The product state is an exact fixed vector if and only if

\[
\mu_A\mu_B=1.
\]

For unit-modulus eigenvalues this is equivalent to

\[
\mu_B=\overline{\mu_A}.
\]

The result applies to all unit phases, including every root of unity specified in M18.

**Kind.** Derived from the tensor-product definition and the specified factorized evolution.

---

## M19a — Wavelength from the one-trip phase

**Textbook statement.**

For a monochromatic traveling component,

\[
u(s)=Ae^{iks},
\]

with positive wave number

\[
k=\frac{2\pi}{\lambda},
\]

translation through \(L\) gives

\[
u(s+L)=e^{2\pi iL/\lambda}u(s).
\]

**Place.** Hecht, *Optics*, chapter on wave motion. G, Chapter 2, for plane-wave phases.

**Verdict — AGREES IN A SPECIAL CASE.**

The correspondence is exact for a component with uniform spatial phase gradient along the closed direction.

The round-trip multiplier alone does not determine a unique textbook wavelength. If

\[
\mu=e^{i\theta},
\]

then every admissible integer \(j\) with positive denominator gives

\[
\lambda_j=
\frac{2\pi L}{\theta+2\pi j}.
\]

All these wavelengths have the same multiplier.

The textbook wavelength is ordinarily fixed by the local spatial wave number or spatial periodicity, which contains more information than the one-trip multiplier.

**Kind.** Definition of wave number and wavelength, followed by evaluation of the translation phase.

---

## M19b — Rational multiples and multiple-trip closure

**Textbook statement.**

For a traveling component,

\[
e^{ikL}=1
\iff
kL=2\pi j,\qquad j\in\mathbb Z.
\]

With positive wavelength,

\[
\lambda=\frac Lj,\qquad j\ge1.
\]

Closure after \(k_{\mathrm{trips}}\) circuits requires

\[
e^{2\pi i k_{\mathrm{trips}}L/\lambda}=1
\iff
\lambda=\frac{k_{\mathrm{trips}}L}{j},
\quad j\ge1.
\]

**Place.** Periodic boundary conditions and Fourier modes, G, Chapter 2, and standard wave theory, from memory for the multiple-circuit statement.

**Verdict — AGREES.**

The exact set of wavelengths satisfying closure over some positive integer number of trips is

\[
\boxed{
\{\lambda:\lambda/L\in\mathbb Q_{>0}\}.
}
\]

The exact set satisfying one-trip closure is

\[
\boxed{
\left\{\frac Lj:j\in\mathbb N,\ j\ge1\right\}.
}
\]

If

\[
\lambda/L=p/q
\]

in lowest positive terms, then

\[
\mu=e^{2\pi iq/p},
\]

and the smallest positive number of trips giving closure is exactly \(p\).

A separate textbook boundary condition requiring a single-valued scalar field on the original circle imposes one-trip closure. The multiple-trip identity itself requires no such boundary condition.

**Kind.** Derived from the exponential phase and integer periodicity.

---

# A. Mathematics with no general textbook counterpart

The following list distinguishes genuinely additional constructions from established mathematics used in a new physical role.

| Item | Document's mathematics without a general textbook counterpart |
|---|---|
| §0 | A single arbitrary finite \(\Omega\) carrying event and internal directions, arbitrary antisymmetric signed displacements and a common unconstrained complex table \(U\). |
| §0 | Treating arbitrary nonintegrable signed edge displacements as coordinates of the same physical path construction. Differential forms and lattice connections supply mathematical counterparts, without this general physical identification. |
| M2b | The universal support requirement \(\forall i,\ E_i^+\ne\varnothing\land E_i^-\ne\varnothing\), including coordinate time. |
| M4 | The particular reversal convention that retains the previous nonzero direction through any number of zero displacements, for every coordinate. |
| M5a | The general independent complex multiplier \(\prod_i\tau_i^{\operatorname{turns}_i(\gamma)}\) for arbitrary event and internal coordinates. |
| M5b | A general Schrödinger-determined value of the document's \(\tau_t\) or the other independent \(\tau_i\). |
| M6 | The physical three-part wave on \(\Omega\times\{+,-,\varnothing\}\) with exactly the specified initialization and memory. |
| M6 | The universal prescription that the physical endpoint amplitude is the coherent sum over those three direction labels. |
| M7a | Identifying the individual arbitrary path-product condition \(\phi_U[\lambda]=1\) with a general physical closure criterion. |
| M7d | Identifying a general standing wave exclusively through the exact vector condition \(C\psi=\psi\), independently of the type of trip or field. The invariant-vector mathematics has a counterpart. |
| M8 | Identifying collapse itself with an element \(o\) of the joint event-and-internal-point space. |
| M8 | The universal post-collapse amplitude \(G_n^\tau(b,o)\) with arbitrary coordinate-turn factors. |
| M9a | Choosing the equal coherent sum of forward and inverse propagators as the physical two-direction propagation operator. The cosine identity has an exact counterpart. |
| M9b | Defining standing in coordinate time exclusively as \(\Phi_{-n}=\Phi_n\). |
| M9c | Interpreting the evenness criterion \(V^2\psi_0=\psi_0\) as a physical standing-in-time classification. The algebraic criterion has a counterpart. |
| M11b | General compulsory backward coordinate-time support in the specified finite step table. |
| M11c | The complete temporal walk with step amplitudes \(V/2\) and \(V^{-1}/2\), an independent complex temporal-turn factor, and final coordinate time \(j\) distinct from path length \(N\). |
| M11c | The particular physical separation into a temporal envelope \(2^{-N}T_N(j;\tau)\) and a spatial wave \(V^j\psi_0\). |
| M12a–c | A physical identification of the real reconstructed field as the underlying wave from which the Schrödinger wave is obtained. The mathematical representation is an established oscillator decomposition. |
| M13a–b | Identifying the physical content of the imaginary quadrature exclusively with neighboring values of the underlying real temporal field. The reconstruction formulas have mathematical counterparts. |
| M13c | A general physical determination of the current from the real field independently of the specified Hamiltonian and spatial coupling. |
| M15a–b | A derivation connecting the particular continuum kernels to the document's arbitrary finite step table. Neither identification follows from the finite path sum alone. |
| M16b | Assigning the same \(V\) as the physical operation for a backward coordinate-time step in general. Repeating \(V\) is established mathematics. |
| M17a | Defining physical stability of an arbitrary state by \(P_{\ker(I-C)}\psi\ne0\). |
| M17b | Interpreting vanishing coherent trip averages as the general criterion for absence of physical stability. |
| M18 | Assigning the tensor-product compensation mechanism a compulsory physical role for a component that closes only after several trips. The tensor-product identity has an exact counterpart. |
| M19a | Defining the wavelength of an arbitrary component entirely through one round-trip multiplier, without additional local phase information. |
| M19b | Identifying all positive rational multiples of \(L\) as physically available wavelengths of a given closed system solely through multiple-trip closure. The arithmetic set itself is exact. |

### Particularly important distinctions

**M2b and M11b.** Backward coordinate-time segments already have counterparts in relativistic quantum theory. The additional content is the universal finite-table premise and its precise application to the document's coordinates.

**M5a and M6.** Turn-dependent quantum amplitudes and direction-dependent propagation already have textbook counterparts. The independent factors for all coordinates and the specified three-part memory construction extend beyond those counterparts.

**M12 and M13.** The real-field reconstruction is mathematically reversible under the given conditions. Textbook quantum mechanics does not infer from this equivalence which representation constitutes the underlying physical wave.

**M8.** Textbook rank-one localization supplies a special case of point preparation. The joint spacetime-and-internal-coordinate collapse identification has additional physical content.

---

# B. Textbook statements absent from the document

This list covers the textbook structures directly relevant to the mathematical matters in the document. Each is an **IMPORT** for purposes of this comparison. None is being added to the document's model.

## B1. What fixes the step table

### 1. The Hamiltonian fixes isolated-system evolution

For time-independent \(H=H^\dagger\),

\[
\boxed{U(\epsilon)=e^{-iH\epsilon/\hbar}.}
\]

For time-dependent \(H(t)\),

\[
\boxed{
U(t_2,t_1)=
\mathcal T\exp\left[
-\frac{i}{\hbar}\int_{t_1}^{t_2}H(s)\,ds
\right].
}
\]

The infinitesimal generator obeys

\[
H(t)=i\hbar
\left.
\frac{\partial}{\partial t_2}U(t_2,t)
\right|_{t_2=t}.
\]

**Source.** NC, §2.2. G, Chapters 1–2.

M9 and M12 use particular Hamiltonian representations. Section 0 does not determine its general \(U\) from a Hamiltonian.

### 2. The Hamiltonian itself contains the physical dynamics

For a nonrelativistic particle in a scalar potential,

\[
H=\frac{\hat{\mathbf p}^{\,2}}{2m}+V(\hat{\mathbf x},t),
\qquad
\hat{\mathbf p}=-i\hbar\nabla.
\]

Thus

\[
H=-\frac{\hbar^2}{2m}\nabla^2+V.
\]

With electromagnetic coupling,

\[
H=
\frac{1}{2m}
\left(-i\hbar\nabla-q\mathbf A\right)^2+q\Phi.
\]

**Source.** G, Chapters 1–2 and the treatment of electromagnetic interactions, from memory for the latter location.

These equations supply specific step amplitudes after a Hamiltonian, fields and boundary conditions are given. Textbook quantum mechanics does not supply one universal numerical table for every physical system.

### 3. Unitarity constrains transition amplitudes jointly

\[
U^\dagger U=UU^\dagger=I.
\]

In entries,

\[
\sum_b\overline{U(b,a)}U(b,a')
=\delta_{aa'}.
\]

Consequently,

\[
\sum_b|U(b,a)|^2=1
\]

and distinct columns have zero inner product.

**Source.** NC, §2.2.

For the general \(U\) in section 0, M3d normalization does not imply these equations.

### 4. Composition in physical time

\[
U(t_3,t_2)U(t_2,t_1)=U(t_3,t_1),
\]

\[
U(t,t)=I,
\qquad
U(t_1,t_2)=U(t_2,t_1)^\dagger.
\]

**Source.** Standard unitary time evolution, NC, §2.2.

M3c establishes fixed-step composition. It does not assign an arbitrary physical-time interval to every matrix power.

### 5. The Level 1 extended table and the spatial propagators differ

Even when every \(K_k\) is unitary, the extended finite Level 1 table satisfies

\[
U^{M+1}=0.
\]

Its terminal-slice columns vanish. In particular,

\[
U^\dagger U\ne I
\]

for a nonempty finite grid.

The textbook unitary propagators in this representation are the spatial \(K_k\) and their products.

**Source.** Direct application of matrix multiplication to section 0 and textbook unitarity.

### 6. Step phases do not uniquely fix a continuous generator

For

\[
V=\sum_\alpha e^{-i\theta_\alpha}P_\alpha,
\]

a family of Hamiltonians giving the same step is

\[
H=
\frac{\hbar}{\epsilon}
\sum_\alpha
(\theta_\alpha+2\pi n_\alpha)P_\alpha,
\qquad n_\alpha\in\mathbb Z.
\]

The spectral logarithm contains branch information absent from the single step.

**Source.** Spectral calculus, NC, §2.1.

---

## B2. What fixes the action and path weights

### 7. Classical action in the nonrelativistic path formulation

\[
S[x]=\int_{t_a}^{t_b}
L(x,\dot x,t)\,dt,
\]

with

\[
L=\frac12m\dot{\mathbf x}^{\,2}-V(\mathbf x,t).
\]

The corresponding action phase is

\[
e^{iS[x]/\hbar}.
\]

**Source.** F48, Postulate II. FH, Chapter 2.

### 8. Free-particle normalization

In \(d\) spatial dimensions and \(T>0\),

\[
K_0(\mathbf b,T;\mathbf a,0)
=
\left(\frac{m}{2\pi i\hbar T}\right)^{d/2}
\exp\left[
\frac{im|\mathbf b-\mathbf a|^2}
{2\hbar T}
\right]
\]

for \(m>0\), with the standard continuous phase convention.

**Source.** FH, Chapter 3.

The normalization fixes the kernel's composition and delta-function initial condition.

### 9. General amplitudes need not have equal magnitudes

For a general basis,

\[
K_{ba}(t)=
\sum_\alpha
e^{-iE_\alpha t/\hbar}
\langle b|\alpha\rangle\langle\alpha|a\rangle.
\]

There is no general identity

\[
|K_{ba}(t)|=\mathrm{constant}
\]

over all \(a,b\).

**Source.** G, Chapter 2. NC, §2.1.

### 10. The semiclassical action formula contains amplitude factors

Where the semiclassical construction is valid, the Van Vleck expression has the form

\[
K_{\mathrm{sc}}(\mathbf b,\mathbf a;T)
=
\frac{1}{(2\pi i\hbar)^{d/2}}
\sum_{\mathrm{classical\ paths}}
\left|
\det\left(
-\frac{\partial^2S_{\mathrm{cl}}}
{\partial\mathbf b\,\partial\mathbf a}
\right)
\right|^{1/2}
e^{iS_{\mathrm{cl}}/\hbar-i\pi\nu/2}.
\]

This is the leading semiclassical expression away from its singularities, with its usual index convention. It is exact for the appropriate quadratic systems.

**Source.** Van Vleck propagator, from memory.

---

## B3. How nonfinite path sums acquire mathematical meaning

### 11. Continuous resolutions of identity

For position eigenstates,

\[
I=\int_{\mathbb R^d}d^dx\,
|\mathbf x\rangle\langle\mathbf x|,
\]

\[
\langle\mathbf x|\mathbf x'\rangle
=\delta^{(d)}(\mathbf x-\mathbf x').
\]

The kernel composition becomes

\[
K(\mathbf b,t_b;\mathbf a,t_a)
=
\int_{\mathbb R^d}d^dx\,
K(\mathbf b,t_b;\mathbf x,t)
K(\mathbf x,t;\mathbf a,t_a).
\]

**Source.** FH, Chapters 2–3. G, Chapter 3.

### 12. Time-sliced path integral

For equal slices

\[
\epsilon=\frac{T}{N},
\]

one free-plus-potential construction is

\[
\begin{aligned}
K(\mathbf b,T;\mathbf a,0)
={}&\lim_{N\to\infty}
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{Nd/2}\\
&\times
\int\prod_{k=1}^{N-1}d^dx_k\\
&\times\exp\left\{
\frac{i}{\hbar}
\sum_{k=1}^{N}
\left[
\frac{m|\mathbf x_k-\mathbf x_{k-1}|^2}{2\epsilon}
-\epsilon V(\mathbf x_{k-1})
\right]
\right\}.
\end{aligned}
\]

The meaning of the limit depends on operator hypotheses and the chosen oscillatory-integral construction.

**Source.** F48. FH, Chapters 2–4.

The symbol

\[
\int\mathcal D x\ e^{iS[x]/\hbar}
\]

does not generally denote an ordinary countably additive positive measure assigning equal weight to individual real-time paths.

### 13. Operator-product definition of the limit

Under the appropriate self-adjointness hypotheses,

\[
e^{-i(T_{\mathrm{op}}+V)t/\hbar}
=
\operatorname*{s-lim}_{N\to\infty}
\left(
e^{-iT_{\mathrm{op}}t/(N\hbar)}
e^{-iVt/(N\hbar)}
\right)^N.
\]

**Source.** H. F. Trotter, *On the Product of Semi-Groups of Operators* (1959).

This supplies an operator definition independently of treating the continuum as an ordinary sum over individual paths.

### 14. Imaginary-time and Wiener-measure construction

For

\[
H=-\frac{\hbar^2}{2m}\nabla^2+V
\]

under suitable potential hypotheses, the Feynman–Kac formula has the form

\[
(e^{-tH/\hbar}f)(x)
=
\mathbb E_x\left[
\exp\left(
-\frac1\hbar\int_0^t V(X_s)\,ds
\right)
f(X_t)
\right],
\]

where the process has generator

\[
D\nabla^2,\qquad D=\frac{\hbar}{2m}.
\]

**Source.** Feynman–Kac theorem, from memory.

The free positive kernel is then

\[
(4\pi Dt)^{-d/2}e^{-r^2/(4Dt)}.
\]

This supplies one established continuum construction related to M15a. The document does not derive that continuum process from its general finite \(U\).

### 15. Summing over path lengths

For a finite matrix with spectral radius

\[
\rho(U)<1,
\]

\[
\sum_{n=0}^\infty U^n=(I-U)^{-1}.
\]

For a unitary matrix, the ordinary series cannot converge in operator norm because

\[
\|U^n\|=1.
\]

For \(0<r<1\),

\[
\sum_{n=0}^\infty r^nU^n=(I-rU)^{-1}.
\]

The normalized Abel average satisfies

\[
\lim_{r\uparrow1}
(1-r)(I-rU)^{-1}=P_{\ker(I-U)}
\]

in finite dimension.

**Source.** Geometric resolvent formula and spectral theorem, from memory.

M7e uses the distinct Cesàro averaging operation.

---

## B4. Relativistic forms when speed is not small compared with \(c\)

### 16. Relativistic energy and momentum

For a free massive particle,

\[
E^2=p^2c^2+m^2c^4,
\]

\[
E=\gamma mc^2,\qquad
\mathbf p=\gamma m\mathbf v,
\]

\[
\gamma=\frac1{\sqrt{1-v^2/c^2}}.
\]

**Source.** Einstein, *On the Electrodynamics of Moving Bodies* (1905), and standard special-relativistic mechanics.

The positive-energy branch is exactly

\[
E=\sqrt{m^2c^4+p^2c^2}.
\]

The nonrelativistic kinetic expression is the quadratic term in the expansion

\[
E
=
mc^2+\frac{p^2}{2m}
-\frac{p^4}{8m^3c^2}
+\cdots
\]

about \(p=0\). The displayed terms are through fourth order in momentum. The square-root expression gives the exact value.

### 17. Relativistic action

For a free massive particle on a timelike trajectory,

\[
S=-mc^2\int d\tau,
\]

with

\[
d\tau=dt\sqrt{1-v^2/c^2}.
\]

Hence

\[
L=-mc^2\sqrt{1-v^2/c^2}.
\]

The terms through fourth order in \(v/c\) are

\[
L=-mc^2+\frac12mv^2+\frac{mv^4}{8c^2}+\cdots.
\]

**Source.** Landau and Lifshitz, *The Classical Theory of Fields*, chapter on relativistic mechanics.

### 18. Positive-energy square-root evolution

The spinless positive-energy free equation can be written

\[
i\hbar\partial_t\psi
=
\sqrt{m^2c^4-\hbar^2c^2\nabla^2}\,\psi.
\]

Its momentum representation is

\[
\widetilde\psi(\mathbf p,t)
=
e^{-it\sqrt{m^2c^4+p^2c^2}/\hbar}
\widetilde\psi(\mathbf p,0).
\]

**Source.** Relativistic quantum mechanics, from memory.

### 19. Klein–Gordon equation

\[
\boxed{
\left(
\frac1{c^2}\partial_t^2-\nabla^2+
\frac{m^2c^2}{\hbar^2}
\right)\phi=0.
}
\]

Its modes satisfy

\[
\omega^2=c^2|\mathbf k|^2+
\frac{m^2c^4}{\hbar^2}.
\]

**Source.** Klein and Gordon's 1926 equations. PS, Chapter 2.

M12a gives this second-order equation exactly when the chosen operator satisfies

\[
H^2=m^2c^4-\hbar^2c^2\nabla^2.
\]

M12a itself permits general real \(H\). It does not supply this specific operator equality.

### 20. Dirac equation

\[
\boxed{
i\hbar\partial_t\Psi
=
\left(
c\boldsymbol\alpha\cdot\hat{\mathbf p}
+\beta mc^2
\right)\Psi,
}
\]

with

\[
\{\alpha_i,\alpha_j\}=2\delta_{ij}I,
\]

\[
\{\alpha_i,\beta\}=0,\qquad
\beta^2=I.
\]

Thus the free Dirac Hamiltonian satisfies

\[
H_D^2=(c^2\mathbf p^2+m^2c^4)I.
\]

**Source.** P. A. M. Dirac, *The Quantum Theory of the Electron* (1928). PS, Chapter 3.

The two-direction checkerboard sum is related to the \(1+1\)-dimensional case. It does not determine arbitrary independent turn coefficients in higher dimensions.

### 21. Massless propagation

For a free massless mode,

\[
E=c|\mathbf p|,
\qquad
\omega=c|\mathbf k|.
\]

Electromagnetic vacuum modes satisfy

\[
\left(
\frac1{c^2}\partial_t^2-\nabla^2
\right)\mathbf E=0,
\]

together with the Maxwell constraints, including

\[
\nabla\cdot\mathbf E=0.
\]

**Source.** Maxwell's electromagnetic theory. Goodman, Chapter 3, for scalar wave propagation.

### 22. Exact optical propagation beyond the Fresnel form

For transverse wave vector \(\mathbf k_\perp\),

\[
k_z=\sqrt{k^2-|\mathbf k_\perp|^2}.
\]

The angular-spectrum propagation factor is

\[
e^{iz\sqrt{k^2-|\mathbf k_\perp|^2}},
\]

with the forward, decaying branch for evanescent components.

The Fresnel phase arises from retaining terms through second order in \(|\mathbf k_\perp|/k\),

\[
k_z=k-\frac{|\mathbf k_\perp|^2}{2k}
+\text{terms of fourth and higher order}.
\]

**Source.** Goodman, Chapters 3–4.

This is a separate expansion from taking a massive particle's speed to be small compared with \(c\).

---

## B5. What a backward step in \(t\) is in textbook theories

There are several mathematically distinct textbook operations.

### 23. Inverse Schrödinger evolution

For time-independent \(H\),

\[
U(-t)=e^{iHt/\hbar}=U(t)^\dagger.
\]

Therefore,

\[
U(-t)U(t)=I.
\]

**Source.** G, Chapter 2. NC, §2.2.

This is the particular backward operation in M16a and M11c.

### 24. Quantum time reversal

The time-reversal operator \(\Theta\) is antiunitary,

\[
\Theta i\Theta^{-1}=-i.
\]

For a time-reversal-invariant Hamiltonian,

\[
\Theta H\Theta^{-1}=H,
\]

which gives

\[
\Theta U(t)\Theta^{-1}=U(-t).
\]

For a spinless real-coordinate representation,

\[
(\Theta\psi)(\mathbf x)=\psi^*(\mathbf x).
\]

For spin \(1/2\), up to phase convention,

\[
\Theta=-i\sigma_yK,
\qquad \Theta^2=-I,
\]

where \(K\) denotes complex conjugation.

**Source.** Wigner's time-reversal formulation. Sakurai, *Modern Quantum Mechanics*, chapter on symmetry.

The operations \(\Theta\), \(U^{-1}\), and the evenness condition in M9b are mathematically distinct.

### 25. Negative coordinate-time ordering of relativistic propagators

In units \(c=\hbar=1\),

\[
D_F(x-y)
=
\int\frac{d^4p}{(2\pi)^4}
\frac{i\,e^{-ip\cdot(x-y)}}{p^2-m^2+i0}.
\]

Equivalently,

\[
D_F(x-y)
=
\int\frac{d^3p}{(2\pi)^3\,2E_{\mathbf p}}
\left[
\theta(x^0-y^0)e^{-ip\cdot(x-y)}
+
\theta(y^0-x^0)e^{ip\cdot(x-y)}
\right],
\]

where

\[
E_{\mathbf p}=\sqrt{\mathbf p^2+m^2}.
\]

**Source.** PS, §2.4.

For a charged field the two orderings involve particle and antiparticle contributions.

This is a Green function with specified time ordering. Its second term is not generally the matrix inverse of its first term.

### 26. Backward electron propagation and positrons

The relativistic charged-fermion propagator has, in the same natural units,

\[
S_F(x-y)
=
\int\frac{d^4p}{(2\pi)^4}
\frac{i(\gamma^\mu p_\mu+m)}
{p^2-m^2+i0}
e^{-ip\cdot(x-y)}.
\]

The reversed-time contribution is associated with the antiparticle sector.

**Source.** Feynman, *The Theory of Positrons* (1949). PS, Chapter 3.

The spinor numerator, charge interpretation and time-ordering prescription are absent from M11c.

### 27. Parametrized relativistic worldlines

A worldline construction can integrate over

\[
x^\mu(\sigma),
\]

with

\[
x^\mu(0)=a^\mu,\qquad x^\mu(T)=b^\mu.
\]

A free scalar proper-time representation in natural units has the structure

\[
D_F(x-y)
=
\int_0^\infty dT\,
e^{-i(m^2-i0)T}
\int_{x(0)=y}^{x(T)=x}\mathcal D x\,
\exp\left[
-\frac{i}{4}\int_0^T\dot x^2\,d\sigma
\right],
\]

with the path-measure normalization corresponding to the momentum-space propagator above and metric convention \(+---\).

**Source.** Schwinger's proper-time representation and relativistic worldline formulation, from memory.

The parameter \(\sigma\) is ordered. The integrated coordinate \(x^0(\sigma)\) need not be monotonic.

This construction is especially close to M1 and the temporal part of M2b. It supplies particular dynamical weights and a proper-time integral that the document does not specify.

---

## B6. Measurement, direction components and probability

### 28. General projective measurement

For orthogonal outcome projectors,

\[
P_rP_s=\delta_{rs}P_r,\qquad
\sum_rP_r=I,
\]

the outcome probability is

\[
p_r=\langle\psi|P_r|\psi\rangle,
\]

and the conditional postmeasurement state is

\[
|\psi_r\rangle=
\frac{P_r|\psi\rangle}{\sqrt{p_r}}.
\]

**Source.** G, Chapter 3. NC, §2.2.

Neither rank one nor a joint point in all coordinates is required.

### 29. General measurement operators

\[
\sum_rM_r^\dagger M_r=I,
\]

\[
p_r=\langle\psi|M_r^\dagger M_r|\psi\rangle,
\]

\[
|\psi_r\rangle=
\frac{M_r|\psi\rangle}{\sqrt{p_r}}.
\]

**Source.** NC, §2.2.

This supplies the physical consistency conditions for using nonunitary conditional tables. M3d alone supplies normalized endpoint probabilities.

### 30. Coherent addition and unobserved direction labels

For

\[
|\Psi\rangle=\sum_{b,d}\Psi(b,d)|b,d\rangle,
\]

measurement of \(b\) alone gives

\[
p(b)=\sum_d|\Psi(b,d)|^2.
\]

Projection onto

\[
|s\rangle=\frac1{\sqrt3}
\left(|+\rangle+|-\rangle+|\varnothing\rangle\right)
\]

instead gives the joint probability

\[
p(b,s)=\frac13
\left|\sum_d\Psi(b,d)\right|^2.
\]

**Source.** NC, §2.2, measurement and composite systems.

The latter operation contains the coherent amplitude sum of M6 with its projection normalization. The two operations differ by the cross terms.

### 31. Density matrices and coherence

For a density operator,

\[
\rho\ge0,\qquad \operatorname{tr}\rho=1,
\]

\[
p(b)=\operatorname{tr}(\rho P_b).
\]

Unitary evolution gives

\[
\rho(t)=U(t)\rho(0)U^\dagger(t).
\]

Ignoring a subsystem gives

\[
\rho_X=\operatorname{tr}_D\rho_{XD}.
\]

**Source.** NC, §2.4.

These statements govern whether physically distinguishable path records retain interference.

### 32. Position preparation in continuous space

Formally,

\[
\langle x|o\rangle=\delta(x-o).
\]

The distribution \(\delta(x-o)\) is not an ordinary square-integrable state, since it does not have a finite \(L^2\) norm.

**Source.** G, Chapter 3.

The finite initial condition of M8a has no such normalization problem.

---

## B7. Real waves, phase, momentum and temporal data

### 33. The physical ray of a quantum state

A normalized state and its global-phase multiple have identical isolated-state measurement probabilities,

\[
|\psi\rangle\sim e^{i\alpha}|\psi\rangle.
\]

For every observable \(A\),

\[
\langle e^{i\alpha}\psi|A|e^{i\alpha}\psi\rangle
=
\langle\psi|A|\psi\rangle.
\]

**Source.** NC, §2.2. G, Chapter 3.

Under M12's real-field construction,

\[
\phi_\alpha
=
e^{i\alpha}\psi+e^{-i\alpha}\overline\psi
=
\cos\alpha\,\phi-\sin\alpha\,\chi,
\]

where

\[
\chi=2\operatorname{Im}\psi.
\]

Thus a textbook global-phase change produces a different real quadrature. M12 and M13 do not give a separate observation of absolute quadrature orientation.

### 34. Stationary quantum states

For

\[
H|E\rangle=E|E\rangle,
\]

\[
|\psi(t)\rangle=e^{-iEt/\hbar}|E\rangle.
\]

Therefore,

\[
|\psi(x,t)|^2=|\psi(x,0)|^2
\]

and, for a time-independent observable,

\[
\langle A\rangle_t=\langle A\rangle_0.
\]

**Source.** G, Chapter 2.

Exact vector return at a time \(T\) adds the stronger condition

\[
ET/\hbar\in2\pi\mathbb Z.
\]

### 35. Energy-origin freedom

For a real constant \(E_0\),

\[
H'=H+E_0I
\]

gives

\[
\psi'(t)=e^{-iE_0t/\hbar}\psi(t).
\]

The ordinary isolated-state probabilities are unchanged.

The one-trip operator becomes

\[
C'=e^{-iE_0T/\hbar}C.
\]

Its fixed-vector space is

\[
\ker(C'-I)
=
\ker\left(C-e^{iE_0T/\hbar}I\right).
\]

**Source.** Standard Schrödinger evolution and global-phase equivalence, G, Chapters 2–3.

This bears directly on M7d and M17a when the trip is ordinary time evolution. An absolute fixed-phase criterion requires information about the phase reference if it is to have a distinct observational interpretation.

### 36. Zero-frequency modes in M12

Let

\[
P_0=P_{\ker H}.
\]

Schrödinger evolution gives

\[
P_0\psi(t)=P_0\psi(0).
\]

The second-order real equation instead allows

\[
P_0\phi(t)=A+Bt.
\]

A real field produced from the Schrödinger solution necessarily has

\[
B=0.
\]

Even then,

\[
\operatorname{Im}P_0\psi(0)
\]

is absent from the real field.

**Source.** Spectral decomposition and the zero-frequency oscillator equation, from memory.

M12b excludes this sector through invertibility. The equations above specify what happens in the excluded sector.

### 37. Discrete singular modes in M12c

For \(\mu=1\),

\[
q_{n+1}-2q_n+q_{n-1}=0,
\]

which admits

\[
q_n=A+Bn.
\]

For \(\mu=-1\),

\[
q_{n+1}+2q_n+q_{n-1}=0,
\]

which admits

\[
q_n=(-1)^n(A+Bn).
\]

First-order unitary sequences in these sectors supply only the \(B=0\) parts. The imaginary initial components remain unrecovered from the real sequence.

**Source.** Linear recurrence theory, from memory.

### 38. Momentum operator and phase gradient

For a scalar Schrödinger particle without a vector potential,

\[
\hat{\mathbf p}=-i\hbar\nabla.
\]

Writing

\[
\psi=\sqrt\rho\,e^{i\theta},
\]

the current is

\[
\mathbf j=\frac{\hbar}{m}\rho\nabla\theta.
\]

Where \(\rho>0\),

\[
m\frac{\mathbf j}{\rho}
=\hbar\nabla\theta.
\]

With electromagnetic coupling,

\[
\mathbf j=
\frac{\rho}{m}(\hbar\nabla\theta-q\mathbf A).
\]

**Source.** G, Chapters 1 and 3 for the momentum and current operators. The phase-gradient form follows by substitution.

The document's M13c gives a current formula without an independent momentum operator.

### 39. Specific nearest-neighbor Hamiltonian

The centered finite-difference kinetic operator is

\[
(H\psi)_x=
-\frac{\hbar^2}{2mh^2}
(\psi_{x+h}-2\psi_x+\psi_{x-h})
+V_x\psi_x.
\]

For a free lattice plane wave,

\[
\psi_x=e^{ikx},
\]

the energy is exactly

\[
E_h(k)=
\frac{\hbar^2}{mh^2}(1-\cos kh)
=
\frac{2\hbar^2}{mh^2}\sin^2(kh/2).
\]

The continuum quadratic dispersion is obtained in the \(h\to0\) limit at fixed \(k\).

**Source.** Finite-difference Schrödinger equation, from memory.

This Hamiltonian supplies the coefficient needed for the particular grid-density current of M13c.

---

## B8. Temporal integration, Green functions and dimension

### 40. Resolvent representation

For self-adjoint \(H\) and \(\eta>0\),

\[
(E-H+i\eta)^{-1}
=
-\frac{i}{\hbar}
\int_0^\infty
e^{i(E+i\eta)t/\hbar}
e^{-iHt/\hbar}\,dt.
\]

**Source.** Time-dependent Green-function theory, from memory.

At zero energy the free three-dimensional kernel gives the inverse-distance expression associated with M15b.

### 41. Dimension and convergence of the positive kernel

For \(d>2\),

\[
\int_0^\infty
(4\pi Dt)^{-d/2}e^{-r^2/(4Dt)}\,dt
=
\frac{\Gamma(d/2-1)}
{4\pi^{d/2}D}r^{2-d}.
\]

For \(d\le2\), the unrestricted positive time integral diverges at its upper endpoint.

In two dimensions, the Green function of \(-D\nabla^2\), after specifying a reference length \(r_0\), has the form

\[
G_2(r)=-\frac1{2\pi D}\log\frac r{r_0}.
\]

In one dimension,

\[
G_1(x)=-\frac{|x|}{2D}
\]

up to homogeneous solutions.

**Source.** Evans, §2.2.

### 42. Ordinary convergence and regulated oscillatory kernels

For \(\eta>0\) and \(\nu>0\),

\[
\int_0^\infty
s^{\nu-1}e^{-(\eta\mp i)s}\,ds
=
\Gamma(\nu)(\eta\mp i)^{-\nu}.
\]

Consequently,

\[
\lim_{\eta\downarrow0}
\int_0^\infty
s^{\nu-1}e^{-(\eta\mp i)s}\,ds
=
e^{\pm i\pi\nu/2}\Gamma(\nu).
\]

This regulated value exists for positive \(\nu\) beyond the ordinary improper convergence interval \(0<\nu<1\).

**Source.** Gamma-function Laplace transform, from memory.

The distinction preserves M15b's exact ordinary-convergence result. Regulated convergence and ordinary improper convergence are different mathematical questions.

---

## B9. Stability, phase and closed directions

### 43. Coherent vector average versus average probability

For an eigenvector,

\[
C\psi=\mu\psi,\qquad |\mu|=1,
\]

\[
\frac1R\sum_{r=0}^{R-1}C^r\psi\longrightarrow0
\]

when \(\mu\ne1\).

Nevertheless,

\[
\frac1R\sum_{r=0}^{R-1}
|C^r\psi\rangle\langle C^r\psi|
=
|\psi\rangle\langle\psi|.
\]

**Source.** VN and textbook density-matrix evolution, NC, §2.4.

The first expression is the coherent vector average in M17a. The second is the corresponding statistical mixture over trip counts.

### 44. Average density matrix of a general state

For

\[
C=\sum_\mu\mu P_\mu,
\]

finite-dimensional unitary evolution gives

\[
\lim_{R\to\infty}
\frac1R\sum_{r=0}^{R-1}
C^r\rho C^{-r}
=
\sum_\mu P_\mu\rho P_\mu.
\]

**Source.** Spectral theorem and the mean ergodic theorem applied to conjugation.

All eigenphase sectors retain their diagonal density-matrix contributions.

### 45. General tensor-product invariant space

For unitary \(C_A,C_B\),

\[
\ker(C_A\otimes C_B-I)
=
\bigoplus_{\mu}
E_A(\mu)\otimes E_B(\overline\mu),
\]

where

\[
E_A(\mu)=\ker(C_A-\mu I).
\]

This space also contains superpositions of compensating product eigenvectors, including entangled states.

**Source.** NC, §2.1.

M18 gives the individual product-eigenvector criterion. The displayed equation gives the full invariant subspace.

### 46. Periodic and phase-twisted boundary conditions

Ordinary single-valued scalar periodicity is

\[
\psi(s+L)=\psi(s),
\]

giving

\[
k=\frac{2\pi n}{L}.
\]

A phase-twisted boundary condition is

\[
\psi(s+L)=e^{i\theta}\psi(s),
\]

giving

\[
k=\frac{2\pi n+\theta}{L}.
\]

Here \(n\in\mathbb Z\).

**Source.** Quantum motion on a ring and twisted boundary conditions, from memory.

If

\[
\frac{\theta}{2\pi}=\frac pq
\]

in lowest terms, closure occurs after \(q\) trips.

If

\[
\frac{\theta}{2\pi}\notin\mathbb Q,
\]

there is no exact finite-trip closure, even though the unitary phase evolution is defined for every trip.

### 47. Spatial wavelength and temporal frequency

For a monochromatic plane wave,

\[
\psi(x,t)=Ae^{i(kx-\omega t)},
\]

\[
\lambda=\frac{2\pi}{|k|},
\qquad
T=\frac{2\pi}{|\omega|}.
\]

The quantum relations are

\[
p=\hbar k,\qquad E=\hbar\omega.
\]

A dispersion relation specifies \(\omega(k)\).

**Source.** G, Chapters 1–2. Standard wave theory.

M19 does not specify a dispersion relation, energy spectrum or dynamical coupling between the wavelength and the trip table.

---

# C. Textbook statements contradicted by the supplied mathematics

There are **two direct discrepancies within the M items under their stated general domains**.

## C1. M11c — Magnitude does not determine a complex turn factor

The document specifies

\[
\tau\in\mathbb C
\]

and

\[
G_2^\tau=\frac{\tau}{2}.
\]

It also states that the size of that return wave fixes \(\tau\).

The exact textbook complex-number relation is

\[
\left|\frac{\tau}{2}\right|
=\frac{|\tau|}{2}.
\]

The proposed determination would require the implication

\[
|G_2^{\tau_1}|=|G_2^{\tau_2}|
\implies
\tau_1=\tau_2.
\]

The explicit counterexample is

\[
\boxed{
\tau_1=1,\quad \tau_2=-1,\quad
|G_2^{\tau_1}|=|G_2^{\tau_2}|=\frac12,
\quad \tau_1\ne\tau_2.
}
\]

The factorization itself remains exact.

The complex amplitude fixes \(\tau\). A magnitude measurement does not supply its phase.

**Unreviewed laws or imports supporting this discrepancy:** none for the complex-number identity. The observation interpretation uses the IMPORT Born rule.

---

## C2. M13c — Common nearest-neighbor strength alone does not fix the stated current

For common coupling

\[
H_{x,x+h}=-\kappa,
\]

the exact Hamiltonian current with grid-density normalization is

\[
j_{\mathrm{Hamiltonian}}
=
\frac{2h\kappa}{\hbar}
\operatorname{Im}(\overline{\psi_x}\psi_{x+h}).
\]

The specified current is

\[
j_{\mathrm{M13c}}
=
\frac{\hbar}{mh}
\operatorname{Im}(\overline{\psi_x}\psi_{x+h}).
\]

Their difference is

\[
\boxed{
j_{\mathrm{Hamiltonian}}-j_{\mathrm{M13c}}
=
\left(
\frac{2h\kappa}{\hbar}
-\frac{\hbar}{mh}
\right)
\operatorname{Im}(\overline{\psi_x}\psi_{x+h}).
}
\]

For every wave, equality requires

\[
\boxed{
\kappa=\frac{\hbar^2}{2mh^2}.
}
\]

The restriction to a common nearest-neighbor strength permits other values of \(\kappa\).

The general current formula and the real-quadrature identity already written in M13c remain exact under their corresponding definitions.

**Unreviewed laws or imports supporting this discrepancy:** IMPORT Schrödinger equation and IMPORT Born probability interpretation. Both are already used in the supplied mathematics.

---

## C3. Exact incompatibilities that arise only if different setups are identified

These are important to the comparison. They do not constitute additional contradictions between statements made under identical hypotheses in the supplied M items.

| Items | First mathematical statement | Other mathematical statement | Exact incompatibility |
|---|---|---|---|
| M2b, M11b versus Level 1 | \(\exists U(b,a)\ne0:\delta_t(b,a)<0\) | \(U(b,a)\ne0\Rightarrow\delta_t(b,a)>0\) | Cannot hold for the same step support |
| M3d versus unrestricted isolated-system evolution | Arbitrary \(U\), followed by normalization | \(U^\dagger U=I\) | Normalization alone does not imply unitarity |
| M6 versus an unobserved orthogonal direction label | \(\left|\sum_d\Psi_d\right|^2\) | \(\sum_d|\Psi_d|^2\) | Difference \(2\sum_{d<e}\operatorname{Re}(\Psi_d\overline{\Psi_e})\) |
| M9a versus generic closed-system evolution | \(C_n=\cos(Hn\epsilon/\hbar)\) | \(U_n^\dagger U_n=I\) | \(C_n^\dagger C_n-I=-\sin^2(Hn\epsilon/\hbar)\) |
| M9b versus quantum time reversal | \(\Phi_{-n}=\Phi_n\) | \(\Phi_{-n}=\Theta\Phi_n\) for a time-reversal-symmetric history | Equality requires the corresponding invariance under \(\Theta\) |
| M16b versus inverse time evolution | Back step \(V\) | Back step \(V^{-1}\) | Equal exactly when \(V^2=I\) |
| M17a versus norm preservation | \(P\psi\ne0\) | \(\|C^r\psi\|=\|\psi\|\) | \(C=-I\) preserves every norm and has \(P=0\) |
| M19b versus single-valued scalar periodicity | \(\mu^k=1\) | \(\mu=1\) | For \(\mu=e^{2\pi i/k}\), \(k\ge2\), the first holds and the second fails |

The document explicitly distinguishes several of these setups. The table records the exact mathematical boundaries between them.

---

# D. Textbook statements used without explicit textbook attribution

This list identifies mathematical and physical correspondences. A correspondence alone cannot establish the historical origin of the document's construction.

## D1. Physical postulates and established physical definitions

| Item | Textbook content used | Textbook source |
|---|---|---|
| M3a | Multiplication of successive transition amplitudes, \(\mathcal A[\gamma]=\prod_kK_k\) | F48, FH Chapter 2 |
| M3b | Coherent addition of alternative amplitudes, \(\mathcal A=\sum_\gamma\mathcal A[\gamma]\) | F48, Postulate I |
| M3d | Born normalization, \(P_b=|v_b|^2/\langle v|v\rangle\) | G Chapters 1 and 3, NC §2.2 |
| M7a | Scalar round-trip amplitude and phase self-consistency, \(z=1\) | Optical resonator theory, from memory |
| M8a | Point-basis initial state, \(\psi_0(b)=\delta_{bo}\) | NC §2.1, FH Chapters 2–3 |
| M9.0 | Unitary time evolution generated by a Hamiltonian, \(V=e^{-iH\epsilon/\hbar}\) | NC §2.2, G Chapter 2 |
| M9a | Symmetric combination of opposite evolution phases, \((e^{-iA}+e^{iA})/2=\cos A\) | Spectral treatment of evolution |
| M10a | Propagation by a linear matrix acting on the state vector | G Chapters 1–2, NC §2.2 |
| M11c | Inverse propagation, \(U(-t)=U(t)^{-1}\), in the specified time-independent case | Standard unitary time evolution |
| M12a | Schrödinger equation, \(i\hbar\dot\psi=H\psi\) | Schrödinger's wave mechanics, G Chapter 1 |
| M12b–c | Complex quadratures of real normal modes | Classical oscillator and mode decomposition, from memory |
| M13b | The complex phase \(\theta=\arg\psi\) | Standard quantum wavefunction representation |
| M13c | General Hamiltonian bond current, \(J_{a\to b}=-(2/\hbar)\operatorname{Im}(\overline\psi_aH_{ab}\psi_b)\) | Discrete Schrödinger continuity equation |
| M14 | Monochromatic propagation phase \(2\pi L/\lambda\) | Goodman Chapters 3–4 |
| M15a | Free diffusion kernel \((4\pi Dt)^{-d/2}e^{-r^2/(4Dt)}\) | Evans §2.3 |
| M15b | Free-particle action phase \(mr^2/(2\hbar t)\) | FH Chapter 3 |
| M16a | Composition of forward evolution with inverse evolution | NC §2.2 |
| M18 | Tensor-product composition of independent subsystems | NC §§2.1–2.2 |
| M19a | Translation phase \(e^{2\pi iL/\lambda}\) of a monochromatic component | Standard wave theory |

The Schrödinger name is present in the document. M3f identifies its experimental source, and M13c explicitly acknowledges the particular current as textbook content. Those acknowledgments distinguish these cases from wholly unattributed physical assumptions.

## D2. Established mathematical results used without named theorem attribution

| Item | Mathematical result |
|---|---|
| §0 | Exactness of an antisymmetric edge difference characterized by zero circulation around every triangle of the complete graph |
| M1 | Cardinality of a finite Cartesian power |
| M3c | Matrix-power expansion by walks |
| M3e | Expansion of a Hermitian squared norm |
| M6 | Conversion of finite history dependence to a transfer matrix on an extended state space |
| M7b–c | Repeated products and the finite geometric series |
| M7e | Finite-dimensional mean ergodic theorem and spectral gap bound |
| M9.0 | Spectral properties of symmetric unitary matrices and commuting real and imaginary parts |
| M9a | Matrix exponential and trigonometric functional calculus |
| M9c | Invariant-subspace criterion for sampled even evolution |
| M10b | Repeated resolution of the identity |
| M10d | Combinations with repetition and inclusion–exclusion |
| M11c | Binomial displacement multiplicity and weighted persistent-walk enumeration |
| M12a–b | Conversion between first-order complex evolution and second-order real normal modes |
| M12c | Second-order recurrence associated with conjugate unit-modulus characteristic roots |
| M13a–b | Reconstruction of a complex number from its two real quadratures |
| M14 | Square-root remainder identity and quadratic bound |
| M15a | Gamma integral and the fundamental solution of the Laplacian |
| M15b | Oscillatory Gamma integral and ordinary improper-convergence criterion |
| M16b | Spectral characterization of periodic vectors |
| M17a–b | Projection by Cesàro averages and roots-of-unity cancellation |
| M18 | Multiplication of eigenvalues under tensor products |
| M19b | Integer periodicity of the complex exponential and rational classification of finite-order phases |

These mathematical results are available independently of their physical interpretations. Their use does not establish that a physical law has been derived from Geometry, Granularity or Collapse.

---

# Consolidated law and dependency register

The following register separates laws used inside the supplied mathematics from textbook laws introduced solely for comparison.

| Law or physical identification | Label | What rests on it | Premise-rule disposition |
|---|---|---|---|
| Arbitrary event-table path amplitudes obtained by sums of products | UNTRACED as general physics, IMPORT in the standard path formulation | Physical interpretation of M3 | Author review for the general extension |
| Both directions in every coordinate | UNTRACED | M2b, M11b | Author review |
| Born probability interpretation | IMPORT | M3d and probability comparisons | Author review as a load-bearing import |
| Equal-magnitude action weighting | IMPORT | M3f and the specified action comparison | Conditional on the stated kernel construction |
| Independent coordinate-turn factors | UNTRACED | M5–M6, M11c | Author review |
| Direction-memory update | UNTRACED as physical content | M6 | Algebraically derived representation conditional on M4–M5 |
| Coherent projection of direction components | UNTRACED | Physical endpoint interpretation of M6 | Author review |
| Collapse as one point of the complete point space | UNTRACED | M8 | Author review |
| Unitary symmetric temporal step | UNTRACED as a general model restriction | M9 and M12c | Conditional on the specified matrix setting |
| Temporal evenness as standing | UNTRACED | M9b–c | Definition, with physical identification for author review |
| Linear Schrödinger evolution | IMPORT | M10–M13 | Author review as a load-bearing import |
| Equal forward/backward coefficients \(1/2\) | UNTRACED | M11c | Author review |
| Backward operation \(V^{-1}\) | IMPORT in ordinary inverse evolution, UNTRACED as the temporal-path prescription | M11c, M16a | Conditional on the specified operation |
| Position-independent temporal-turn factor | UNTRACED | M11c factorization | Author review |
| Real-field reconstruction | DERIVED conditionally on the Schrödinger equation and stated matrix restrictions | M12–M13 | Physical identification remains separate |
| Probability-current law | IMPORT | M13c | Author review as a load-bearing import |
| Geometric monochromatic phase and Fresnel phase | IMPORT | M14 | Conditional on the corresponding optical propagation equations |
| Heat kernel and oscillatory continuum kernel | IMPORT as specified functions | M15a–b | Integral identities derived, finite-model connection unspecified |
| Same-table backward operation | UNTRACED | M16b | Conditional mathematical construction |
| Stability as nonzero invariant projection | UNTRACED | M17–M18 | Definition, with physical identification for author review |
| Factorized trip operation \(C_A\otimes C_B\) | UNTRACED as a physical restriction, IMPORT as a composite-system construction | M18 | Conditional on factorization |
| Round-trip wavelength identification | IMPORT in monochromatic wave theory | M19 | Conditional on the specified identification |
| Textbook laws appearing only in list B | EXPLANATION, with their external origins identified | Textbook comparison alone | Criterion 2 |

The algebraic proofs establish their consequences under the stated premises. No derivation of the load-bearing physical premises from the three objects is contained in the supplied mathematical items.

---

# Appendix D. Open gaps and what is required to close each

This appendix records the mathematical information absent from the comparison. It assigns no additional physical law to the document.

| Exact gap | What depends on it | Current mathematical status | Information or derivation that would close it |
|---|---|---|---|
| §0 does not determine the general \(U\) | Numerical path amplitudes and physical predictions | Arbitrary finite complex table | A derivation of \(U(b,a)\) in the model's own objects and anchored parameters |
| M2b does not determine the magnitudes or phases of negative-\(t\) transitions | Observable consequences of temporal reversals | Existence of both signs | The corresponding matrix entries or relations deriving them |
| M5b does not determine the \(\tau_i\) | Turn-weighted path predictions | Independent complex parameters | Equations or observations identifying their magnitudes and relative phases |
| M6 gives no independent measurement interpretation of its direction labels | Physical interpretation of coherent endpoint addition | Exact extended-space identity | A derivation identifying what the detector couples to in the extended state |
| M8 identifies the collapse point without a general outcome-selection derivation | Which point occurs and with what probability | Point initialization and the separately specified M3d probabilities | A mathematical connection between the collapse object, the pre-collapse wave and the selected point |
| M11c's temporal distribution does not generally identify complex \(\tau\) from magnitudes | Parameter identification | Exact amplitude factorization and magnitude degeneracy | Phase-sensitive data or a mathematical restriction resolving the degeneracy |
| M12a–c do not specify which mathematically equivalent representation has independent physical observables | Physical identification of the real and complex waves | Exact reconstruction on the stated domains | An observable expressed in the model's variables that distinguishes the competing identifications |
| M13c's particular current lacks a specified coupling-normalization relation for the entire stated nearest-neighbor class | Quantitative current | General bond-current formula and particular defined current | The relation between the physical site normalization, \(H_{x,x+h}\), \(m\) and \(h\) |
| M15 does not connect its continuum kernels to the finite \(U\) | Physical origin of the inverse-distance results | Exact continuum integrals | A specified sequence of finite tables, scalings, normalizations and a demonstrated kernel limit |
| M16a and M16b specify different backward operations | Whether the trip selects every state or particular eigenspaces | Both conditional operator results are exact | A derivation identifying the physical operation corresponding to a negative coordinate-time step |
| M17a does not connect invariant coherent averages to a particular measured stability observable | Physical meaning of the projection criterion | Exact coherent-average theorem | An observation or mathematical coupling that identifies the measured quantity with that projection |
| M18 does not determine a physical factorization or compensating phase spectrum | Which paired modes are available | Exact tensor-product result | A derivation of \(C_A,C_B\), their spectra and the physical factorization |
| M19 does not specify the phase accumulated locally or the physical boundary condition on a closed direction | Which wavelengths actually occur | Exact classification of finite-trip phase closure | The relation between the local wave, its translation operator, the closed direction and the trip condition |

---

**49 items — AGREES: 33 · AGREES IN A SPECIAL CASE: 9 · DISAGREES: 2 · SILENT: 5**