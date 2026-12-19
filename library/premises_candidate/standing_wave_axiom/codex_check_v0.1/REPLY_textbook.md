# Textbook comparison of the standing-wave mathematics

**Scope.** I have considered section 0, the mathematical setting of section 2, and all 14 numbered mathematical items, N1 through N9a. I have excluded the S sentences and every DIFFERENCE line.

The comparison uses the mathematics as supplied. M16a, M16b and M17a of the other document are unavailable. The cited Lean statements are also unavailable. I distinguish what can be checked directly here from what depends on those missing sources.

A verdict of AGREES concerns mathematical equivalence. It establishes no physical premise. A verdict of SILENT means that textbook physics supplies no corresponding statement about the particular object in question.

## Premise table and law audit

| Premise | Provenance | What rests on it | Status |
|---|---|---|---|
| Finite nonempty \(X\), \(\psi\in\mathbb C^X\) | Section 0, UNTRACED as a physical representation | The entire calculation | Mathematical setting. Physical identification remains a premise. |
| \(C^\dagger C=I\) | Section 0, UNTRACED as a physical law. Textbook counterpart in unitary evolution | N3a, N3b, N4a and the unit-modulus results in section 2 | Conditional on unitarity. |
| \(C\psi=\psi\) defines existence for \(C\) | N1, UNTRACED as a physical identification | N2, N6–N9 | Exact definition. Its physical identification goes to the author for review. |
| \(C\psi=e^{iA/s}\psi\) | N4, UNTRACED | N6 and the action interpretation of N8 | Independent physical premise. |
| \(J=A/(2\pi)\) | N5a, definition | N6 and N8 | Exact rescaling. |
| Planck-action calibration | N5b, OBSERVED for the underlying stopping-potential measurements. IMPORT for their textbook interpretation | Physical magnitude of \(s\) | The numerical calibration and its conversion to \(s\) are unavailable here. |
| Tensor-product representation and factorwise trips | Section 2, UNTRACED as physical premises | N7a–N9 | Commutation follows mathematically from the specified representation. |
| Which trips constitute closed paths | N9a, UNTRACED and explicitly unfixed | Which N9 condition applies physically | Unresolved. |

The algebraic consequences below are DERIVED **within the stated mathematical setting**. Their derivation from Geometry, Granularity and Collapse cannot be audited from this document alone.

All textbook laws cited below are IMPORT for comparison only. None is used to complete the document's physics.

No supplied equation specifies a spacetime metric, gravitational field equation, causal boundary or event horizon. Consequently, these items do not furnish a direct mathematical test of a particular general-relativistic horizon premise.

---

# Item-by-item comparison

## Section 0 — Mathematical setting

**Textbook statement**

Finite-dimensional quantum mechanics uses a complex Hilbert space

\[
\mathcal H=\mathbb C^d,
\qquad
\langle\phi,\psi\rangle
=\sum_{j=1}^{d}\overline{\phi_j}\psi_j.
\]

An isolated system undergoing unitary evolution satisfies

\[
|\psi'\rangle=U|\psi\rangle,
\qquad U^\dagger U=I.
\]

In particular,

\[
\|U\psi\|^2
=\langle\psi,U^\dagger U\psi\rangle
=\|\psi\|^2.
\]

**Source:** Nielsen and Chuang, *Quantum Computation and Quantum Information*, §§2.1–2.2, particularly the state-space and evolution postulates.

**Correspondence:** \(d=|X|\), \(\mathcal H=\mathbb C^X\), \(U=C\).

**Kind:** State-space and unitary-evolution postulates. Norm preservation is derived.

The textbook additionally identifies normalized vectors differing by a global phase as representatives of the same pure quantum state. Section 0 makes no such identification.

The finite geometric sum is a mathematical definition common to both treatments.

This unnumbered setting is excluded from the final count.

---

## N1 — The fixed-vector condition

### 1. Textbook statement

For a closed, lossless quantum graph with unitary bond evolution matrix \(U(k)\), the stationary mode amplitudes \(a\) satisfy

\[
a=U(k)a,\qquad a\ne0.
\]

Equivalently, the secular equation is

\[
\det[I-U(k)]=0.
\]

**Source:** Kottos and Smilansky, “Periodic Orbit Theory and Spectral Statistics for Quantum Graphs,” *Annals of Physics* **274**, 76–124 (1999), construction of the quantum evolution operator and secular equation.

An analogous self-consistency equation occurs for lossless optical resonators.

### 2. Verdict — AGREES

The dictionary is

\[
U(k)\longleftrightarrow C,
\qquad
a\longleftrightarrow\psi.
\]

Both select

\[
\ker(C-I)\setminus\{0\}.
\]

This is an exact correspondence with the textbook return-operator condition.

The textbook definition of a general quantum state is a separate matter. It does not require every evolution operator to fix its representing vector.

### 3. Kind

A derived mode-consistency condition in the quantum graph, obtained from propagation, scattering and the specified boundary conditions.

N1 introduces the condition by definition.

---

## N2 — Coherent addition over repeated trips

### 1. Textbook statement

For repeated applications of a linear evolution operator \(U\), the coherent amplitude sum is

\[
\Psi_R=\sum_{r=0}^{R-1}U^r\Psi.
\]

An invariant amplitude satisfies

\[
U\Psi=\Psi
\quad\Longrightarrow\quad
\Psi_R=R\Psi.
\]

Conversely,

\[
\Psi_2=2\Psi
\quad\Longrightarrow\quad
U\Psi=\Psi.
\]

**Source:** The scalar coherent-addition treatment is in Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, Vol. I, Chapter 30, “Diffraction.” The general operator equivalence is from memory as a direct linear-algebra consequence.

### 2. Verdict — AGREES

\[
U=C,\qquad \Psi=\psi.
\]

The exact equivalence is

\[
\left(\forall R\ge1,\;
\sum_{r=0}^{R-1}C^r\psi=R\psi\right)
\iff C\psi=\psi.
\]

Unitarity is unnecessary for this particular equivalence. Linearity suffices.

### 3. Kind

Derived result of linear superposition and repeated application of an operator.

A physical experiment realizing the coherent sum requires a specification of how the contributions are combined. The algebraic identity itself requires none.

---

## N3a — Finite interference sum

### 1. Textbook statement

For \(R\) equal coherent amplitudes separated by phase \(\delta\),

\[
F_R(\delta)
=\sum_{r=0}^{R-1}e^{ir\delta}.
\]

For \(\delta\notin2\pi\mathbb Z\),

\[
F_R(\delta)
=\frac{1-e^{iR\delta}}{1-e^{i\delta}}
=e^{i(R-1)\delta/2}
\frac{\sin(R\delta/2)}{\sin(\delta/2)}.
\]

Consequently,

\[
|F_R(\delta)|^2
=\frac{\sin^2(R\delta/2)}
{\sin^2(\delta/2)}.
\]

Exact cancellation occurs when

\[
R\delta\in2\pi\mathbb Z,
\qquad
\delta\notin2\pi\mathbb Z.
\]

**Source:** Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, Vol. I, Chapter 30, §30-1, addition of equal oscillators.

### 2. Verdict — AGREES

Set

\[
\mu=e^{i\delta}.
\]

For the specified eigenvector,

\[
C^r\psi=\mu^r\psi.
\]

Therefore,

\[
\left\|\sum_{r=0}^{R-1}C^r\psi\right\|
=\frac{|1-\mu^R|}{|1-\mu|}\|\psi\|
\le\frac{2\|\psi\|}{|1-\mu|}.
\]

The exact zero condition is

\[
\mu^R=1,\qquad\mu\ne1.
\]

In particular, when \(\delta/(2\pi)\) is irrational, no positive finite \(R\) gives an exact zero.

### 3. Kind

Derived interference result from linear superposition and equal successive phase increments.

The unit-modulus eigenvalue condition follows from unitarity.

---

## N3b — Projection obtained by averaging trips

### 1. Textbook statement

The discrete mean ergodic theorem for a unitary operator \(U\) on a Hilbert space gives

\[
\operatorname*{s-lim}_{R\to\infty}
\frac1R\sum_{r=0}^{R-1}U^r
=P_{\ker(I-U)}.
\]

Here the strong limit means convergence on every vector.

In finite dimension the convergence also holds in operator norm.

**Source:** The discrete unitary mean ergodic theorem, from memory. The foundational reference is von Neumann, “Proof of the Quasi-Ergodic Hypothesis,” *Proceedings of the National Academy of Sciences* **18**, 70–82 (1932).

### 2. Verdict — AGREES

\[
U=C,\qquad P_{\ker(I-U)}=P.
\]

Indeed, in the document's finite-dimensional setting,

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r-P
\right\|
=
\max_{\substack{\mu\in\sigma(C)\\\mu\ne1}}
\frac{|1-\mu^R|}{R|1-\mu|},
\]

with zero understood when there are no nonunit eigenphases.

Thus

\[
\left\|
\frac1R\sum_{r=0}^{R-1}C^r-P
\right\|
\le
\frac2R
\max_{\substack{\mu\in\sigma(C)\\\mu\ne1}}
\frac1{|1-\mu|}.
\]

### 3. Kind

Mathematical theorem derived from unitary-operator theory.

Its identification with a physical selection process would be an additional physical statement. N3b establishes the average itself.

---

## N4 — Action determines the trip eigenphase

### 1. Textbook statement

There are two distinct textbook formulas relevant here.

**Quantum time evolution**

For a time-independent Hamiltonian,

\[
U(T)=e^{-iHT/\hbar}.
\]

If

\[
H\psi=E\psi,
\]

then

\[
U(T)\psi=e^{-iET/\hbar}\psi.
\]

**Source:** Griffiths and Schroeter, *Introduction to Quantum Mechanics*, third edition, Chapters 1 and 2.

**Path-integral phase**

For the usual nonrelativistic configuration-space path integral, the action-dependent phase of a path is

\[
e^{iS[q]/\hbar},
\]

where

\[
S[q]=\int_{t_i}^{t_f}L(q,\dot q,t)\,dt.
\]

The full propagator contains the sum or integral over the paths, with its measure and normalization.

**Source:** Feynman, “Space-Time Approach to Non-Relativistic Quantum Mechanics,” *Reviews of Modern Physics* **20**, 367–387 (1948).

### 2. Verdict — AGREES IN A SPECIAL CASE

The time-evolution eigenphase agrees exactly when

\[
C=U(T),\qquad s=\hbar,
\]

and

\[
A=-ET+2\pi n\hbar,
\qquad n\in\mathbb Z.
\]

More generally, equality of the two phase factors requires

\[
\frac A s+\frac{ET}{\hbar}\in2\pi\mathbb Z.
\]

The path-integral phase agrees when

\[
A=S[q],\qquad s=\hbar.
\]

The path-integral expression alone does not establish

\[
C\psi=e^{iS[q]/\hbar}\psi
\]

for the complete trip operator. A path contribution and an eigenvalue of the complete evolution operator are mathematically different objects.

N4 provides no functional definition of \(A\) from which to determine their general relationship.

### 3. Kind

- Schrödinger evolution is a textbook dynamical postulate.
- The energy-eigenstate formula is derived from that postulate.
- The action-dependent path amplitude is a starting postulate of Feynman's path-integral formulation.
- The complete trip eigenphase in N4 is an independent model premise.

---

## N4a — Unit modulus

### 1. Textbook statement

For real \(\theta\),

\[
|e^{i\theta}|^2=e^{-i\theta}e^{i\theta}=1.
\]

For a unitary operator,

\[
U\psi=\lambda\psi,\qquad\psi\ne0
\]

implies

\[
\|\psi\|^2
=\|U\psi\|^2
=|\lambda|^2\|\psi\|^2,
\]

and hence

\[
|\lambda|=1.
\]

**Source:** Nielsen and Chuang, *Quantum Computation and Quantum Information*, §2.1, adjoints, unitary operators and eigenvalues.

### 2. Verdict — AGREES

\[
\theta=A/s,\qquad U=C,\qquad\lambda=\mu.
\]

Both statements hold exactly.

Norm preservation on the specified eigenvector establishes norm preservation on its one-dimensional span. Global unitarity is separately supplied by section 0.

### 3. Kind

Derived mathematical identities.

They establish the modulus of the phase and eigenvalue. They do not establish the action dependence of the phase.

---

## N5a — The action reading

### 1. Textbook statement

For a periodic one-degree-of-freedom classical system, a common action-variable convention is

\[
I=\frac1{2\pi}\oint p\,dq.
\]

For appropriate integrable systems with independent cycles \(\gamma_a\),

\[
I_a=\frac1{2\pi}
\oint_{\gamma_a}\mathbf p\cdot d\mathbf q.
\]

**Source:** Landau and Lifshitz, *Mechanics*, third edition, Chapter VII, particularly §49 on adiabatic invariants and the subsequent treatment of action-angle variables.

Another textbook convention omits \(1/(2\pi)\) and calls the entire closed integral the action variable.

### 2. Verdict — AGREES IN A SPECIAL CASE

The normalized action-variable convention coincides exactly when

\[
A=\oint p\,dq,\qquad J=I.
\]

The document's definition

\[
J=\frac A{2\pi}
\]

applies to every supplied real \(A\).

The textbook cycle integral imposes additional mathematical structure on \(A\). That structure is absent here.

In particular, two familiar action expressions are

\[
W=\oint p\,dq
\]

and

\[
S=\int_0^T(p\dot q-H)\,dt.
\]

For a closed orbit of constant energy \(E\),

\[
S=W-ET.
\]

Consequently, identifying the document's \(A\) with either expression cannot be decided by its normalization alone.

### 3. Kind

Definition of an action variable in Hamiltonian mechanics. Its dynamical properties follow from Hamiltonian mechanics and the relevant periodicity or integrability hypotheses.

---

## N5b — Calibration by Planck's action

### 1. Textbook statement

Einstein's photoelectric relation is

\[
K_{\max}=h\nu-\Phi.
\]

For stopping potential \(V_s\), with \(e>0\) the magnitude of the electron charge,

\[
eV_s=h\nu-\Phi.
\]

For a fixed effective intercept,

\[
\frac{dV_s}{d\nu}=\frac he.
\]

Thus

\[
h=e\frac{dV_s}{d\nu},
\qquad
\hbar=\frac h{2\pi}.
\]

**Sources:**

- Einstein, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt,” *Annalen der Physik* **17**, 132–148 (1905), §8.
- Millikan, “A Direct Photoelectric Determination of Planck's ‘\(h\)’,” *Physical Review* **7**, 355 (1916).

### 2. Verdict — AGREES IN A SPECIAL CASE

The cited experiment is the textbook experiment determining the photoelectric slope associated with \(h/e\).

For the textbook action phase written in radians,

\[
e^{iA/\hbar}=e^{2\pi iA/h}.
\]

Consequently, the corresponding calibration of N4 is

\[
s=\hbar=\frac h{2\pi}.
\]

N5b does not supply an explicit equation distinguishing

\[
s=h
\]

from

\[
s=\frac h{2\pi}
\]

or another stated conversion from Planck's action.

The register AN-1, its measured slopes, uncertainties and calibration calculation are unavailable. No numerical comparison can therefore be performed.

### 3. Kind

| Statement | Kind |
|---|---|
| Measured stopping potentials and spectral frequencies | Observation |
| Linear relation between stopping potential and frequency | Experimental finding |
| \(eV_s=h\nu-\Phi\) | Photoelectric energy relation derived using Einstein's light-quantum hypothesis and the stopping-potential interpretation |
| \(\hbar=h/(2\pi)\) | Definition |
| Identification of the measured action scale with the document's \(s\) | Physical calibration requiring the missing relation |

---

## N6 — Integer action condition

### 1. Textbook statement

For a periodic angular variable,

\[
\Phi(\varphi)=Be^{im\varphi},
\qquad B\ne0,
\]

ordinary periodic boundary conditions give

\[
\Phi(\varphi+2\pi)=\Phi(\varphi).
\]

Therefore,

\[
e^{2\pi im}=1
\iff m\in\mathbb Z.
\]

For

\[
L_z=-i\hbar\frac{\partial}{\partial\varphi},
\]

the corresponding eigenvalues are

\[
L_z=m\hbar.
\]

**Source:** Griffiths and Schroeter, *Introduction to Quantum Mechanics*, third edition, §§4.1.2 and 4.3.

### 2. Verdict — AGREES

The exact dictionary for the phase condition is

\[
m=\frac Js,
\qquad
e^{2\pi im}=e^{2\pi iJ/s}.
\]

Thus

\[
C\psi=\psi
\iff e^{2\pi iJ/s}=1
\iff J\in s\mathbb Z.
\]

This implication is exact for all real \(J\), positive \(s\), and nonzero eigenvectors satisfying N4.

For the angular-momentum application,

\[
J=L_z,\qquad s=\hbar.
\]

The general phase equivalence requires no identification of \(J\) with a particular mechanical observable.

The Lean statements `wave_exists_iff_wholeTurn`, `wave_exists_iff_int` and `wholeTurn_iff` were not supplied. The displayed proof establishes the equivalence independently.

### 3. Kind

The periodic boundary condition is a physical or geometric specification of the textbook problem.

Integer phase winding is derived from it.

The document's corresponding physical premises are N1 and N4.

---

## Section 2 — Several-turn setting

**Textbook statement**

For a composite system,

\[
\mathcal H=\bigotimes_{a\in\mathcal A}\mathcal H_a.
\]

An operator acting only on factor \(a\) has the representation

\[
U_a=I\otimes\cdots\otimes C_a
\otimes\cdots\otimes I.
\]

For distinct factors,

\[
[U_a,U_b]=0.
\]

For a product eigenvector,

\[
\Psi=\bigotimes_a\psi_a,
\qquad C_a\psi_a=u_a\psi_a,
\]

one obtains

\[
U_a\Psi=u_a\Psi.
\]

**Source:** Nielsen and Chuang, *Quantum Computation and Quantum Information*, §§2.1.7 and 2.2.8.

**Correspondence:** The canonical finite-dimensional identification is

\[
\mathbb C^{\prod_a X_a}
\cong
\bigotimes_a\mathbb C^{X_a}.
\]

**Kind:** The composite-state representation is a textbook postulate. Commutation of the specified factor operators and the product eigenvalue formula are derived.

The document gives no mathematical construction establishing that the physical turns have this tensor-product relationship. It supplies the relationship as its setting.

This unnumbered setting is excluded from the final count.

---

## N7a — Separate and joint invariance

### 1. Textbook statement

For commuting transformations acting on the indicated product eigenvector, separate invariance is

\[
\Psi\in\bigcap_a\ker(U_a-I).
\]

Joint invariance under one application of every transformation is

\[
\Psi\in\ker\left(\prod_aU_a-I\right).
\]

On a product eigenvector these become, respectively,

\[
u_a=1\quad\forall a
\]

and

\[
\prod_a u_a=1.
\]

**Source:** Nielsen and Chuang, §§2.1.7 and 2.2.8, for the tensor-product identities. The general invariant-subspace formulation is from memory. The common \(+1\) eigenspace construction also appears in §10.5 on stabilizer codes.

### 2. Verdict — AGREES

\[
U_a=T_a,\qquad\Psi=\psi.
\]

The two definitions coincide exactly with separate invariance under the generators and invariance under their specified product.

The Lean definitions `DSpace` and `DJoint` are quoted in the item. Their surrounding source and any further theorems about them are unavailable.

### 3. Kind

Definitions of invariant subspaces, followed by mathematical consequences of the eigenvector equations.

Textbook mathematics distinguishes these two conditions. It supplies no universal requirement selecting one for the document's Geometry.

---

## N7b — Separate invariance implies joint invariance

### 1. Textbook statement

For linear operators,

\[
\bigcap_a\ker(U_a-I)
\subseteq
\ker\left(\prod_aU_a-I\right).
\]

The reverse inclusion does not hold generally.

For example, on two factors take

\[
C_a=-I_a,\qquad C_b=-I_b.
\]

Then

\[
C_a\otimes C_b=I_a\otimes I_b,
\]

while neither factor has a nonzero fixed vector.

**Source:** Tensor-product multiplication in Nielsen and Chuang, §2.1.7. The invariant-subspace inclusion and counterexample follow directly.

### 2. Verdict — AGREES

The document's counterexample is precisely

\[
u_a=u_b=-1,
\qquad
u_c=1\quad(c\ne a,b).
\]

It gives

\[
\prod_cu_c=1
\]

with

\[
u_a\ne1,\qquad u_b\ne1.
\]

This disproves the general converse for every number of turns at least two. The example does not require every particular prescribed pair of trip tables to possess eigenvalue \(-1\).

### 3. Kind

Derived mathematical result of operator multiplication and tensor-product structure.

---

## N8 — Compensation of two eigenphases

### 1. Textbook statement

If

\[
U_a\psi_a=e^{i\alpha}\psi_a,
\qquad
U_b\psi_b=e^{i\beta}\psi_b,
\]

then

\[
(U_a\otimes U_b)(\psi_a\otimes\psi_b)
=e^{i(\alpha+\beta)}
(\psi_a\otimes\psi_b).
\]

Consequently, the product vector is fixed exactly when

\[
\alpha+\beta\in2\pi\mathbb Z.
\]

Equivalently,

\[
e^{i\beta}=e^{-i\alpha}.
\]

**Source:** Nielsen and Chuang, §2.1.7, tensor-product identities. The corresponding addition of phases under product representations of \(U(1)\) is from memory.

### 2. Verdict — AGREES

Set

\[
u_a=e^{i\alpha},\qquad
u_b=e^{i\beta}.
\]

Then

\[
u_au_b=1
\iff u_b=\overline{u_a}.
\]

With the document's action readings,

\[
\alpha=\frac{2\pi J_a}s,
\qquad
\beta=\frac{2\pi J_b}s,
\]

so that

\[
u_au_b=1
\iff J_a+J_b\in s\mathbb Z.
\]

In particular,

\[
J_a\notin s\mathbb Z
\]

is compatible with

\[
J_a+J_b\in s\mathbb Z.
\]

The reference in N8 to cancellation under N3a carries N3a's exact conditions. For a finite sum these are

\[
u_a\ne1,\qquad u_a^R=1.
\]

For every \(u_a\ne1\), the averaged sum tends to zero by N3b.

### 3. Kind

Derived result of tensor-product multiplication, unit-modulus eigenvalues and phase addition.

No probability estimate for the occurrence of compensating eigenphases follows from this calculation.

---

## N9 — Invariance under a specified collection of joint trips

### 1. Textbook statement

For a representation \(U\) of a group \(G\), the invariant subspace under a subgroup \(H\) is

\[
\mathcal H^H
=\{\Psi:U(h)\Psi=\Psi\ \forall h\in H\}.
\]

For a simultaneous eigenvector of commuting unitary generators,

\[
U_a\Psi=e^{i\theta_a}\Psi,
\]

one has

\[
U(p)\Psi
=\exp\left(i\sum_ap_a\theta_a\right)\Psi.
\]

The invariance condition is therefore

\[
\sum_ap_a\theta_a\in2\pi\mathbb Z
\qquad\forall p\in H.
\]

A physical application is periodic translation symmetry, where

\[
\Psi(\mathbf x+\mathbf R)
=e^{i\mathbf k\cdot\mathbf R}\Psi(\mathbf x)
\]

and periodicity under selected translations requires

\[
\mathbf k\cdot\mathbf R\in2\pi\mathbb Z.
\]

**Source:** Ashcroft and Mermin, *Solid State Physics*, Chapter 8, Bloch's theorem and Born–von Karman boundary conditions. The general representation-theoretic form is from memory.

### 2. Verdict — AGREES

Set

\[
u_a=e^{i\theta_a},
\qquad
U(p)=T^p.
\]

Then

\[
U(p)\psi=\psi
\iff
\prod_a u_a^{p_a}=1.
\]

The document restricts its trip counts to nonnegative integers. Because the \(T_a\) are unitary, the invariance condition automatically extends algebraically to the integer subgroup

\[
H=\operatorname{span}_{\mathbb Z}\Lambda
\subseteq\mathbb Z^{|\mathcal A|}.
\]

Indeed, invariance under \(T^p\) and \(T^q\) implies invariance under

\[
T^p(T^q)^{-1}=T^{p-q}.
\]

This algebraic extension makes no assertion that inverse trips are physically made.

For the first specified case,

\[
\{e_a:a\in\mathcal A\}\subseteq\Lambda
\]

implies

\[
H=\mathbb Z^{|\mathcal A|}
\]

and hence

\[
u_a=1\quad\forall a.
\]

For the second specified case,

\[
\Lambda=\{\mathbf1,2\mathbf1,3\mathbf1,\ldots\}
\]

gives

\[
H=\mathbb Z\mathbf1
\]

and hence

\[
\prod_a u_a=1.
\]

Both conclusions follow exactly.

### 3. Kind

Derived result of the representation of commuting operators and the definition of invariance.

The physical determination of the closed paths is a separate geometric question.

---

## N9a — Which joint trips are closed

### 1. Textbook statement

**SILENT** concerning the particular set \(\Lambda\) of this document.

Textbook mathematics provides general constructions once the relevant geometry has been specified.

For example, a closed path in a configuration space \(Q\) satisfies

\[
\gamma:[0,1]\to Q,
\qquad
\gamma(0)=\gamma(1).
\]

For a quotient geometry

\[
Q=\mathbb R^d/L,
\]

closure of a lifted path requires

\[
\widetilde\gamma(1)-\widetilde\gamma(0)\in L.
\]

**Source:** General covering-space and configuration-space constructions, from memory.

Neither construction determines which of the document's lists \(p\) close without a map between the trip counts and the Geometry.

### 2. Verdict — SILENT

The supplied mathematics leaves

\[
\Lambda\subseteq\mathbb N_0^{|\mathcal A|}
\]

undetermined.

There is no textbook value of this particular \(\Lambda\) to compare against it.

### 3. Kind

Textbook closed-path conditions are geometric definitions and consequences of the specified space and its identifications.

N9a records an unfixed physical input.

---

# A. Mathematics with no textbook counterpart

The distinction here is between an equation having a familiar mathematical counterpart and its particular physical identification having one.

| Location | Mathematics or identification without a general textbook counterpart |
|---|---|
| Section 0 | The particular finite set \(X\) representing the document's physical wave and its Geometry. |
| Section 0 | A universally applicable physical trip table \(C\) for the specified Geometry, with no generating dynamics supplied. |
| N1 | Identification of existence for a trip table with exact vector invariance as a fundamental physical selection condition. The fixed-vector equation itself has textbook counterparts. |
| N2 | Identification of the sum over repeated trips as the physical test of existence, independently of how those amplitudes are physically combined. |
| N3a | No missing counterpart for the finite geometric sum, its bound or its exact zero condition. |
| N3b | Identification of the Cesàro average with a physical existence-selection process. The projection theorem itself has an exact counterpart. |
| N4 | A general equation assigning the complete trip eigenvalue from an otherwise unspecified real action \(A\). |
| N4a | None for the mathematical modulus statements. |
| N5a | The particular turn reading \(J\) when \(A\) has no specified mechanical or geometric construction. |
| N5b | The particular calibration in register AN-1 and its identification with \(s\). |
| N6 | No missing counterpart for the integer-phase equivalence. Its application to every physical turn depends on N1 and N4. |
| Section 2 | Identification of these particular internal turns with independent tensor factors. |
| N7a | No textbook selection between separate and joint invariance for the author's particular Geometry. |
| N7b | None for the implication or counterexample. |
| N8 | No missing counterpart for compensating phases. Textbook physics supplies no determination that these particular physical turns occur together as the relevant closed trip. |
| N9 | No missing counterpart for the invariance calculation. The mapping from the document's physical Geometry to the count lists is unspecified. |
| N9a | The particular set \(\Lambda\) of physically closed trips. |

### The coordinate \(t\), turns and paths

There is no mathematical coordinate \(t\) in the supplied numbered items or their settings.

There are also no supplied mathematical definitions of

\[
\Delta t,\quad
\Delta x,\quad
\gamma(t),\quad
v,\quad
c
\]

or of a step backward in \(t\).

A trip exponent

\[
C^r,\qquad r\in\mathbb N_0,
\]

does not specify any of those quantities.

M16a, M16b and M17a are unavailable. A comparison of their particular mathematics with textbook time evolution or backward-time propagation cannot be made.

---

# B. Textbook statements absent from the document

The following are the directly relevant textbook structures within the scope of the supplied mathematics. They are comparison material throughout.

## B1. What constitutes a quantum state

Textbook pure quantum states are rays,

\[
[\psi]=\{z\psi:z\in\mathbb C\setminus\{0\}\}.
\]

For normalized representatives,

\[
\psi\sim e^{i\alpha}\psi.
\]

The corresponding density operator is

\[
\rho_\psi=\frac{|\psi\rangle\langle\psi|}
{\langle\psi,\psi\rangle}.
\]

For every eigenvector satisfying

\[
C\psi=e^{i\alpha}\psi,
\]

one obtains

\[
C\rho_\psi C^\dagger=\rho_\psi.
\]

This differs mathematically from the more restrictive condition

\[
C\psi=\psi.
\]

The document specifies its fixed-vector predicate. It supplies no equivalence relation on state vectors and no density-operator definition.

**Source:** Nielsen and Chuang, Chapter 2.

---

## B2. What constitutes a standing wave in ordinary wave mechanics

For the one-dimensional wave equation

\[
\frac{\partial^2 y}{\partial t^2}
=v^2\frac{\partial^2 y}{\partial x^2},
\]

a standing-wave solution is

\[
y(x,t)=2B\sin(kx)\cos(\omega t),
\qquad
\omega^2=v^2k^2.
\]

The spatial nodes satisfy

\[
kx=n\pi.
\]

For the temporal period

\[
T=\frac{2\pi}{\omega},
\]

both a standing wave and a travelling wave can satisfy

\[
y(x,t+T)=y(x,t).
\]

Thus a temporal return condition alone does not distinguish the two textbook wave types.

**Source:** Feynman, Leighton and Sands, Vol. I, Chapters 47–49, normal modes, beats and wave propagation.

The document supplies no spatial wave equation or node condition.

---

## B3. What fixes the evolution or trip table

For a time-dependent Hamiltonian,

\[
i\hbar\frac{\partial}{\partial t}U(t,t_0)
=H(t)U(t,t_0),
\qquad U(t_0,t_0)=I.
\]

Its formal solution is

\[
U(t,t_0)=
\mathcal T\exp\left[
-\frac i\hbar\int_{t_0}^{t}H(t')\,dt'
\right].
\]

For time-independent \(H\),

\[
U(T)=e^{-iHT/\hbar}.
\]

For quantum graphs one instead constructs an evolution matrix from specified propagation and scattering matrices, for instance

\[
U(k)=D(k)S(k),
\qquad
D_{bb}(k)=e^{ikL_b}.
\]

The lengths \(L_b\), connectivity and vertex conditions enter the construction.

**Sources:** Griffiths and Schroeter, Chapters 1–2, for ordinary Schrödinger evolution. Time ordering from memory. Kottos and Smilansky (1999) for quantum graphs.

Even within finite dimensions, unitarity alone does not specify a unique Hamiltonian. If

\[
C=\sum_j e^{i\theta_j}P_j,
\]

then for any \(T>0\),

\[
H_{\mathbf n}
=-\frac{\hbar}{T}
\sum_j(\theta_j+2\pi n_j)P_j,
\qquad n_j\in\mathbb Z,
\]

satisfies

\[
e^{-iH_{\mathbf n}T/\hbar}=C.
\]

Neither the generator nor a trip duration is fixed by section 0.

---

## B4. What fixes the action

Textbook Hamiltonian and Lagrangian mechanics supply expressions such as

\[
S[q]=\int_{t_i}^{t_f}L(q,\dot q,t)\,dt,
\]

\[
S[q,p]=\int_{t_i}^{t_f}
\left(\sum_jp_j\dot q_j-H\right)dt,
\]

and

\[
W_\gamma=\oint_\gamma\sum_jp_j\,dq_j.
\]

These expressions have different arguments and physical uses.

**Source:** Landau and Lifshitz, *Mechanics*, Chapters I and VII.

The document supplies \(A\in\mathbb R\), without selecting a functional of the path, the Geometry or the trip table.

---

## B5. Which phases contribute to a complete return

For a scalar propagation path composed of segments and scattering events, a textbook amplitude can have the form

\[
\mathcal A_\gamma=
\left(\prod_jr_j\right)
e^{i\sum_jk_jL_j}.
\]

When

\[
r_j=|r_j|e^{i\phi_j},
\]

the resultant phase is

\[
\arg\mathcal A_\gamma
=\sum_jk_jL_j+\sum_j\phi_j
\pmod{2\pi}.
\]

For a closed, unit-modulus return, the consistency condition is

\[
\sum_jk_jL_j+\sum_j\phi_j
=2\pi n.
\]

**Source:** Optical multiple-beam interference and quantum-graph propagation, from memory and Kottos and Smilansky (1999).

The document does not specify whether any separate propagation, reflection, scattering, geometric or internal phases enter \(A/s\).

---

## B6. Exact quantum spectra and action quantization

For the quantum harmonic oscillator,

\[
H=\frac{p^2}{2m}+\frac12m\omega^2q^2,
\]

the exact energy spectrum is

\[
E_n=\hbar\omega\left(n+\frac12\right),
\qquad n\in\mathbb N_0.
\]

The corresponding classical cycle integral at energy \(E\) is exactly

\[
\oint p\,dq=\frac{2\pi E}{\omega}.
\]

Consequently, at the quantum eigenenergies,

\[
\frac1{2\pi}\oint p\,dq
=\hbar\left(n+\frac12\right).
\]

Over the classical period

\[
T=\frac{2\pi}{\omega},
\]

the exact quantum evolution is

\[
U(T)|n\rangle
=e^{-2\pi i(n+1/2)}|n\rangle
=-|n\rangle,
\]

and hence

\[
U(T)=-I,\qquad U(2T)=I.
\]

**Source:** Griffiths and Schroeter, §2.3, together with the classical oscillator in Landau and Lifshitz, *Mechanics*.

The document does not identify \(A\) with this oscillator's cycle integral, identify the trip with \(T\), or specify this Hamiltonian. Thus the oscillator supplies a precise comparison with a possible identification of the symbols. It does not furnish a contradiction with the supplied equations.

---

## B7. How coherent sums give measured probabilities

The textbook Born rule for an orthogonal projection \(P_E\) is

\[
\Pr(E|\psi)
=\frac{\langle\psi,P_E\psi\rangle}
{\langle\psi,\psi\rangle}.
\]

For coherent alternatives with scalar amplitudes \(a_r\),

\[
\left|\sum_ra_r\right|^2
=\sum_r|a_r|^2
+\sum_{r\ne s}a_r\overline{a_s}.
\]

For mutually orthogonal records of the alternatives,

\[
\left\|\sum_ra_r|r\rangle\right\|^2
=\sum_r|a_r|^2,
\qquad
\langle r|s\rangle=\delta_{rs}.
\]

**Source:** Feynman, Leighton and Sands, Vol. III, Chapters 1–3. Nielsen and Chuang, §2.2.

N2–N3b give an amplitude sum and an amplitude average. They supply no detector, record, normalization or measurement probability.

---

## B8. Infinite sets and infinite sums over paths

Several mathematically distinct constructions occur in textbook physics.

### Countable configurations

For a countable configuration set,

\[
\ell^2(X)
=
\left\{\psi:
\sum_{x\in X}|\psi(x)|^2<\infty
\right\}.
\]

### Continuous configurations

For a measure space \((X,\mathcal B,\mu)\),

\[
L^2(X,\mu)
=
\left\{\psi:
\int_X|\psi(x)|^2\,d\mu(x)<\infty
\right\}/\!\sim
\]

where equality is understood almost everywhere.

### Time-sliced path integrals

Under the hypotheses of the unitary Trotter product formula, for suitable self-adjoint operators \(K,V\),

\[
e^{-i(K+V)T/\hbar}
=
\operatorname*{s-lim}_{N\to\infty}
\left(
e^{-iKT/(N\hbar)}
e^{-iVT/(N\hbar)}
\right)^N.
\]

For

\[
K=\frac{\hat p^2}{2m},
\qquad \epsilon=\frac TN,
\]

the corresponding configuration-space time slicing uses

\[
K_N(x_f,x_i;T)
=
\left(\frac{m}{2\pi i\hbar\epsilon}\right)^{dN/2}
\int\prod_{j=1}^{N-1}d^dx_j
\]

\[
{}\times
\exp\left[
\frac i\hbar
\sum_{j=0}^{N-1}
\left(
\frac{m|x_{j+1}-x_j|^2}{2\epsilon}
-\epsilon V(x_j)
\right)
\right],
\]

with

\[
x_0=x_i,\qquad x_N=x_f.
\]

The real-time integrals require the appropriate oscillatory interpretation. Strong operator convergence does not by itself establish pointwise convergence of every kernel.

**Sources:** Feynman (1948). Trotter, “On the Product of Semi-Groups of Operators,” *Proceedings of the American Mathematical Society* **10**, 545–551 (1959). The corresponding unitary product formula is from memory.

### Infinite repetitions

For a unitary matrix \(C\) and \(|z|<1\),

\[
\sum_{r=0}^{\infty}z^rC^r=(I-zC)^{-1}.
\]

In contrast,

\[
\sum_{r=0}^{\infty}C^r\psi
\]

cannot converge in norm for nonzero \(\psi\), since

\[
\|C^r\psi\|=\|\psi\|\ne0.
\]

The document's N3b already supplies a specific meaning for the limit of the **averaged** repetitions,

\[
\lim_{R\to\infty}\frac1R
\sum_{r=0}^{R-1}C^r\psi=P\psi.
\]

It supplies no measure or limiting construction over an infinite configuration space or an infinite family of distinct physical paths.

---

## B9. Relativistic motion at arbitrary subluminal speed

For a free massive particle in flat spacetime, the exact textbook relations are

\[
d\tau=dt\sqrt{1-\frac{v^2}{c^2}},
\]

\[
S=-mc^2\int d\tau,
\]

\[
L=-mc^2\sqrt{1-\frac{v^2}{c^2}},
\]

\[
\mathbf p=
\frac{m\mathbf v}{\sqrt{1-v^2/c^2}},
\]

\[
E=\frac{mc^2}{\sqrt{1-v^2/c^2}},
\]

\[
E^2=p^2c^2+m^2c^4.
\]

The nonrelativistic kinetic-action expression is related by the exact limit

\[
\lim_{v/c\to0}
\frac{
mc^2\left(1-\sqrt{1-v^2/c^2}\right)
}{
mv^2/2
}=1.
\]

The relativistic and nonrelativistic expressions are distinct at finite nonzero \(v/c\).

**Source:** Landau and Lifshitz, *The Classical Theory of Fields*, §§8–9.

The document contains no speed variable, mass, duration, relativistic dispersion relation or velocity-dependent action. Its phase algebra therefore does not select a speed regime.

---

## B10. Relativistic wave equations

The free scalar Klein–Gordon equation is

\[
\left(
\frac1{c^2}\frac{\partial^2}{\partial t^2}
-\nabla^2
+\frac{m^2c^2}{\hbar^2}
\right)\phi=0.
\]

The free Dirac equation is

\[
i\hbar\frac{\partial\psi}{\partial t}
=
\left(
-i\hbar c\,\boldsymbol\alpha\cdot\nabla
+\beta mc^2
\right)\psi.
\]

Both give the free relativistic dispersion relation

\[
E^2=p^2c^2+m^2c^4.
\]

**Source:** Bjorken and Drell, *Relativistic Quantum Mechanics*, early chapters on the Klein–Gordon and Dirac equations, from memory.

Neither differential dynamics nor a corresponding discrete evolution formula is supplied in the document.

---

## B11. What a step backward in \(t\) means in textbook theories

Textbook treatments distinguish several operations.

### Inverse time evolution

For reversible unitary evolution,

\[
U(t_1,t_2)
=U(t_2,t_1)^{-1}
=U(t_2,t_1)^\dagger.
\]

For a time-independent Hamiltonian,

\[
U(-T)=e^{iHT/\hbar}.
\]

### Time reversal

For an antiunitary time-reversal operator \(\Theta\),

\[
\Theta i\Theta^{-1}=-i.
\]

For a time-reversal invariant Hamiltonian,

\[
\Theta H\Theta^{-1}=H
\]

implies

\[
\Theta U(T)\Theta^{-1}=U(-T).
\]

### Relativistic causal trajectories

In an inertial frame, a future-directed massive trajectory parametrized by proper time satisfies

\[
\frac{dt}{d\tau}
=\frac1{\sqrt{1-v^2/c^2}}>0.
\]

### Time ordering and antiparticle propagation

For a complex scalar field, the Feynman two-point function has the structure

\[
\begin{aligned}
\langle0|T\{\phi(x)\phi^\dagger(y)\}|0\rangle
={}&\theta(x^0-y^0)
\langle0|\phi(x)\phi^\dagger(y)|0\rangle\\
&+\theta(y^0-x^0)
\langle0|\phi^\dagger(y)\phi(x)|0\rangle.
\end{aligned}
\]

The two time orderings admit the usual particle and antiparticle interpretation.

**Sources:** Sakurai and Napolitano, *Modern Quantum Mechanics*, Chapter 4, time reversal. Landau and Lifshitz, *The Classical Theory of Fields*, Chapters I–II. Peskin and Schroeder, *An Introduction to Quantum Field Theory*, Chapter 2.

These are different mathematical meanings of reversed temporal order. The supplied document contains no equation identifying its trips with any of them.

---

## B12. General composite waves

Textbook composite systems permit

\[
\Psi=\sum_{i,j}c_{ij}|i\rangle\otimes|j\rangle,
\]

including states for which no product decomposition

\[
\Psi=\psi_a\otimes\psi_b
\]

exists.

For the commuting normal operators in section 2, the joint spectral decomposition gives

\[
\mathcal H
=\bigoplus_{\mathbf u}\mathcal H_{\mathbf u},
\]

where

\[
\mathcal H_{\mathbf u}
=\{\Psi:T_a\Psi=u_a\Psi\ \forall a\}.
\]

Consequently, the complete common fixed subspace for \(\Lambda\) is

\[
\bigcap_{p\in\Lambda}\ker(T^p-I)
=
\bigoplus_{\substack{\mathbf u\\
\prod_a u_a^{p_a}=1\;\forall p\in\Lambda}}
\mathcal H_{\mathbf u}.
\]

**Source:** Finite-dimensional simultaneous spectral theory and the composite-state formalism, Nielsen and Chuang, Chapter 2. The displayed decomposition follows directly.

N7a–N9 establish their results for the stipulated product waves. The full invariant subspace can include superpositions of different permitted product eigenvectors.

---

## B13. Geometry, topology and boundary phases

For a periodic coordinate of period \(L\), ordinary periodic boundary conditions are

\[
\psi(x+L)=\psi(x).
\]

Twisted boundary conditions have the form

\[
\psi(x+L)=e^{i\alpha}\psi(x).
\]

For

\[
\psi(x)=Be^{ikx},
\]

they give

\[
kL=2\pi n+\alpha,
\qquad n\in\mathbb Z.
\]

More generally, scalar holonomies can be represented by

\[
\chi:\pi_1(Q)\to U(1),
\]

with

\[
\chi(\gamma_1\gamma_2)
=\chi(\gamma_1)\chi(\gamma_2).
\]

**Source:** Periodic boundary conditions in Ashcroft and Mermin, Chapter 8. Quantum mechanics on multiply connected configuration spaces, from memory.

The document supplies neither a configuration-space topology nor a mapping from its physical closed paths to such a representation.

N9 supplies an exact algebraic criterion once its own \(\Lambda\) is given.

---

# C. Textbook statements contradicted by the document's mathematics

**No unconditional mathematical contradiction is established by the supplied items.**

Three comparisons deserve an explicit equation because they distinguish a contradiction from an identification that has not been supplied.

## C1. Fixed vectors and physically identical quantum rays

For

\[
C\psi=e^{i\theta}\psi,
\qquad
\theta\notin2\pi\mathbb Z,
\]

the document gives

\[
C\psi\ne\psi.
\]

Textbook pure-state mathematics gives

\[
[C\psi]=[\psi],
\]

and

\[
C\rho_\psi C^\dagger=\rho_\psi.
\]

Both equations hold simultaneously.

The two predicates compare exact vector equality and equality of rays. The supplied N1 does not assert their mathematical equivalence.

A contradiction would require the additional identification

\[
C\psi=\psi
\iff
[C\psi]=[\psi].
\]

That identification is absent.

## C2. Integer action and oscillator action

The document establishes conditionally

\[
J\in s\mathbb Z.
\]

For the harmonic oscillator's classical action evaluated at its exact quantum energies, textbook mathematics gives

\[
I_n=\hbar\left(n+\frac12\right).
\]

Under all three additional identifications

\[
J=I_n,\qquad s=\hbar,
\qquad C=U(2\pi/\omega),
\]

the corresponding equations would be

\[
\frac J s\in\mathbb Z,
\]

and

\[
\frac J s=n+\frac12\notin\mathbb Z.
\]

However, N6 already conditions its integer result on exact fixed-vector existence. The textbook return operator in this example is exactly

\[
C=-I.
\]

The document does not supply the oscillator identification or assert fixed-vector existence for that particular trip.

There is therefore no contradiction between the supplied mathematical statements.

## C3. Exact finite cancellation

For an eigenvalue

\[
\mu=e^{2\pi i\alpha},
\qquad\alpha\notin\mathbb Q,
\]

textbook interference gives

\[
S_R(\mu)\ne0
\qquad\forall R\in\mathbb N,\ R\ge1.
\]

N3a gives exactly the same result.

N3b gives

\[
\lim_{R\to\infty}\frac{S_R(\mu)}R=0.
\]

These equations distinguish finite cancellation from vanishing averaged amplitude.

No supplied numbered item establishes a competing universal finite-zero equation.

### Deciding observations

There are no DISAGREES verdicts requiring a deciding observation with incompatible predicted readings.

The supplied mathematics does not yet assign competing numerical detector outcomes to the possible physical identifications in C1 or C2.

---

# D. Textbook statements used without explicit textbook attribution

The following list records mathematical use and provenance separately. An identical mathematical expression does not establish that its author obtained it from a textbook.

| Location | Shared textbook statement | Provenance classification |
|---|---|---|
| Section 0 | \(\mathcal H=\mathbb C^X\) | Standard finite-dimensional quantum state-space construction. Physical origin here UNTRACED. |
| Section 0 | \(C^\dagger C=I\) | Standard unitary-evolution condition. Physical origin here UNTRACED. |
| Section 0 | \(\|\psi\|^2=\sum_x|\psi_x|^2\) | Standard Hilbert-space norm implicit in the subsequent proofs. Mathematical definition. |
| N1 | \((C-I)\psi=0\) | Standard closed-mode self-consistency equation. Physical identification here UNTRACED. |
| N2 | \(\Psi_R=\sum_r C^r\psi\) | Coherent linear superposition. Mathematical use is explicit. Physical realization is unspecified. |
| N3a | \(C^\dagger C=I\Rightarrow|\mu|=1\) | DERIVED mathematical theorem. |
| N3a | \(\sum_{r=0}^{R-1}\mu^r=(1-\mu^R)/(1-\mu)\) | DERIVED geometric-series identity. |
| N3b | \(C=\sum_\mu\mu P_\mu\) | Finite-dimensional spectral theorem. Mathematical theorem used without a separate attribution. |
| N3b | \(R^{-1}\sum_{r=0}^{R-1}C^r\to P\) | Mean ergodic theorem in finite dimension. Independently proved in the item. |
| N4 | \(e^{iA/s}\) | Same functional form as the textbook action phase when \(s=\hbar\). Physical origin and general trip identification UNTRACED. |
| N4a | \(|e^{i\theta}|=1\) | DERIVED mathematical identity. |
| N5a | \(J=A/(2\pi)\) | Same normalization as a common classical action-variable convention. Identification of \(A\) with the cycle integral is absent. |
| N5b | Action scale inferred from photoelectric measurements | The experiment is explicitly attributed to Millikan. The physical conversion to \(s\) is unavailable. |
| N6 | \(e^{2\pi ix}=1\iff x\in\mathbb Z\) | Mathematical identity used in textbook periodic quantization. Independently proved here. |
| Section 2 | \(\mathcal H=\bigotimes_a\mathcal H_a\) | Standard composite-system representation. Physical application to these particular turns UNTRACED. |
| Section 2 | \(T_a=I\otimes\cdots\otimes C_a\otimes\cdots\otimes I\) | Standard factorwise operator construction. |
| Section 2 | \([T_a,T_b]=0\) | DERIVED from the factorwise construction. |
| N7a | Individual and joint invariant subspaces | Standard definitions in operator and representation theory. |
| N7b | Separate invariance implies product invariance | DERIVED mathematical implication. |
| N8 | Eigenvalues multiply under tensor products | DERIVED mathematical theorem. |
| N8 | \(u^{-1}=\bar u\) for \(|u|=1\) | DERIVED mathematical identity. |
| N9 | \(\chi(p)=\prod_a u_a^{p_a}\) | Standard one-dimensional character of commuting transformations. Independently derived in the item. |
| N9a | No supplied textbook determination of \(\Lambda\) | No identifiable textbook law used to determine it. |

The load-bearing physical premises requiring provenance review are the selection of a finite complex wave space, unitarity of physical trips, the physical meaning of exact fixed-vector existence, the action-eigenphase equation, the calibration of \(s\), and the tensor-factor representation of the turns.

The geometric-series identities, spectral decomposition, phase arithmetic and tensor-product calculations do not themselves introduce additional physical laws.

### Appendix D. Open Gaps and What Is Required to Close Each

| Exact gap | Why it matters | Current mathematical status | What would close it |
|---|---|---|---|
| Section 0, construction of \(C\) | Determines the permitted eigenvectors and eigenphases | Arbitrary finite unitary matrix | A derivation of the matrix entries from the specified objects and trip geometry. |
| N1, physical identification of existence | Determines what is physically selected by the fixed space | Exact mathematical definition | A derivation connecting the physical existence condition to \(\ker(C-I)\). |
| N2–N3b, physical combination of trips | Determines whether the mathematical average represents a physical process | Exact finite sums and limiting projection | A derivation of the physical quantity represented by the sums or averages, including its observation. |
| N4, action and eigenphase | Determines whether action quantization follows physically | Independent model premise | A construction of \(A\) from the trip and a derivation of its relation to \(C\psi\). |
| N5b, action calibration | Determines the physical magnitude of the integer spacing | Millikan experiment cited without the register calculation | The complete measured quantities, uncertainties and equation mapping the anchor to \(s\). |
| Section 2, tensor-factor structure | Determines whether independent turn operators describe the physical internal spaces | Supplied mathematical representation | A derivation of the factor spaces and their trip operators from the Geometry. |
| N9a, closed-path set | Determines whether separate or compensated phases are permitted | Both cases proved conditionally | A characterization of \(\Lambda\) from the Geometry's actual closure conditions. |
| Temporal trips | Determines the meaning of forward and backward traversal | No temporal mathematics supplied | The missing mathematical definitions and constructions in M16a, M16b and M17a, wherever applicable. |

No imported gravitational field equation or general-relativistic horizon premise is needed for any of the finite-dimensional algebraic results checked here.

**14 items — AGREES 10 · AGREES IN A SPECIAL CASE 3 · DISAGREES 0 · SILENT 1**