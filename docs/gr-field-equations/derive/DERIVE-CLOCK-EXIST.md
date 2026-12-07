# DERIVE-CLOCK-EXIST · For every rulers of Document 6's class and every distribution whose density read at each place is nonnegative, bounded and of finite total, law (P) with the clock step and f → 1 at infinite distance has exactly one clock rate, and it is positive and below 1 at every place; the clock rate has two continuous derivatives where the density read is Hölder continuous, and never where it jumps

**State:** DONE, Sunday 6 December 2026, written from 20:40 PST (by `date`), by HOLD-DERIVE-G (the 2026 Laptop). THEORY_COMMON read; GR_PROMPT.md read (the derivation uses A3.1 and A3.2 through law (T) and law (P); the conversion of an amount read at a place into A's units by f at that place, A3.2, is the step on which the result turns: section 4.4). Template T1 of `specs\THEORY_STEP_BRIEFS.md` with its model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`; `PROOF_GATE.md`, `PREMISE_RULE.md`, `specs\PRE_PROOF_GATE.md` whole. The row: R266 CLOCK-EXIST (`plan\OPEN_PROOFS_REGISTER.json`; members FGO14, GRC10; held by `gr-field-equations`, Document 6's NU-7); what the gate found owed: `reviews\PRE-PROOF-GATE-W1.json` (check 1 HOLD: "a derivation is owed before any card"; pseudo code step 2: "which equation the clock step is for an arbitrary distribution, and its condition at infinity (the clocks agree only at infinity)"; step 3: the existence theorem and its Mathlib gap). Checks of steps on instances: `scripts\clock_exist_checks.py`, output `scripts\clock_exist_checks_output.txt` ("all checks pass"; not load bearing, double precision, as section 11 says). The card: `TR\proof_cards\R266_CLOCK-EXIST.md`, updated in place. No Lean written (the statement waits on Mathlib, section 8); no page, register, FROZEN file or registry changed. **Next:** the independent check (T2); then the controller's freeze of the rewritten statement (section 8) and the decision on the class clause (For the controller, 1).

---

## 0. The result in brief

1. **Which equation, and its condition at infinity** (the gate's step 2). The clock step from A3.1 and A3.2 is C²∇f = f·w (Document 6 3.1 (i)); it fixes the derivative of f from the readings. What fixes f from the distribution is law (T) on every region, at a place law (P): C²Δ_h f = 4πG·ρ_read·f, with ρ_read the amount per own volume the observer on a platform reads at its place (Document 6 3.2 (iii)); in a grid, ∂ᵢ(Kᵢⱼ∂ⱼf) = (4πG/C²)·ρ̃ with K = √(det h)·h⁻¹ and ρ̃ = f·ρ_read·√(det h), the amount per grid volume in A's units (A3.2). The condition at infinity is f → 1 (A's units, DEFINITION). Section 2.
2. **Existence, uniqueness and positivity (CE-1).** In every number n ≥ 3 of distance coordinates (three the case the author allows), for every rulers h of the class and every distribution whose density read is nonnegative, bounded and of finite total, there is exactly one clock rate f with f − 1 of finite gradient energy, law (P) holding in the integral form of law (T) on every region, and f → 1 at infinite distance. It is positive at every place, and below 1 at every place where any amount lies anywhere (f = 1 only at infinite distance). Sections 3, 4.1 to 4.3.
3. **The class clause, exactly (CE-2).** That f has two continuous derivatives (Document 6's class, the register's wording) holds wherever the density read and the first derivatives of the rulers are Hölder continuous; it fails at every place where the density read jumps: with f > 0 of two continuous derivatives and rulers of one, law (P) makes the density read continuous. So for every body whose density changes by a step across a surface, no clock rate is in the class, for any rulers of the class. What holds for every distribution: f has continuous first derivatives, its second derivatives are p-integrable on every bounded region for every p, law (P) holds at almost every place and law (T) on every bounded region with a Lipschitz boundary. Section 4.5. **The register's statement as worded is false on that whole class; section 8 gives the statement to freeze.**
4. **The other reading, and where the two meet (CE-3, CE-4).** If instead the amount per grid volume in A's units ρ̃ is given independently of the clock rates, the equation is linear with a fixed source and its one solution is 1 − f = u = 4π(G/C²)∫𝒢_h(·, y)ρ̃(y)d³y; f > 0 at every place exactly when u < 1 at every place, and for every nonzero ρ̃ ≥ 0 and every rulers, ρ̃ scaled by any factor at least 1/sup u has a place with f ≤ 0. The two readings meet exactly on the amounts with sup u < 1: A3.2's conversion ρ̃ = f·ρ_read·√(det h) is a one-to-one correspondence between the nonnegative bounded densities read and those amounts. An amount in A's units with sup u ≥ 1 is the conversion of no distribution read at its places. Section 4.4.
5. **Dimensions (CE-5).** With one or two distance coordinates, no clock rate tends to 1 at infinite distance around a nonzero distribution of nonnegative density read (for rulers that are A's outside a bounded region): the amount read through a large closed surface stays positive while the surface grows, and f grows without bound. Section 4.6.
6. **A density read of either sign (CE-6).** Where the density read is negative at some places (where a potential energy's rest-energy equivalent sits is NU-3), a positive clock rate tending to 1 exists when the energy form of section 4.7 is positive with a margin, and only if it is not negative. Section 4.7.
7. **Rule 8.** The premise of the comparison side this touches: that the amount of the source is given in A's units independently of the clock rates at its places (E1 of Document 6, place by place). With it (reading A) the clock rate reaches zero at a finite place for concentrated amounts; with A3.2 at every place (reading B, the files' law (P)) it is positive at every place for every distribution. Section 6.

**Unreviewed laws and imports any result rests on:** H-P (HINT, Document 6's law list L1), through law (T) and law (P); the law of gravity at infinite distance (OBSERVED, L5), through the constant G. No IMPORT of physics. Mathematics named in section 5 (theorems are free; each is named).

---

## 1. The setup, and the author's words (each a HINT: they say where to look and carry nothing)

**The row, word for word** (register R266): "Every distribution of bounded density has a positive clock rate in Document 6's class (f > 0 with two continuous derivatives)." Its "missing": "An existence proof (uniqueness for given rulers is derived, Document 6 3.1 (vii))." Document 6's NU-7, word for word: "Existence: whether a positive clock rate exists at every place for every distribution. Uniqueness for given rulers is derived (3.1 (vii))." Its Appendix B row: "an existence statement for law (T) with the clock step and f → 1 at infinite distance".

**The setup, unchanged:** the class of Document 6 (3.1, 3.2): an arbitrary distribution of energy, spread or concentrated, N bodies of any form an instance; every observer on a platform; the rulers h of the class; A3.1 to A3.4 as the axioms page states them; f → 1 at infinite distance. The statement is for given rulers, as the uniqueness it pairs with (3.1 (vii)) is.

- The author (3 December 2026), on where clocks agree: "N=1 ONLY in the special case at infinity or where there is a path of f dot dr where the integral is zero" (Document 6 3.1 (iv)). Section 4.3 derives that f = 1 at no place of ℝⁿ once any amount lies anywhere; the hint is not used as a reason.
- The author (3 December 2026), on an arrangement of any form: "Basically, it's an arbitrary distribution of mass and energy. I think the way to solve it is to show how for any point in space, this can be modelled with a point mass when we do the integral of f dot dr." (Document 6 3.1 (vi)). The class here is every distribution of nonnegative bounded density of finite total; the point amounts of 3.1 (vi) and (vii) apply to the solution once it exists.
- THEORY_COMMON 2a, the rulers ("it's just f dot dr"): the rulers of a given arrangement are Document 6's 3.3 (the bridge from the integral of f · dr, `bridge_between_two_places`). This derivation takes the rulers as given, as 3.1 (vii) does, and says nothing about them beyond the class.

**The class of every statement below:** every number n ≥ 3 of distance coordinates (three the case the author allows; n ≤ 2 in CE-5); every rulers h of the class (section 2); every distribution of the stated density, of any number of bodies of any form; every place; no number of bodies, no chosen clock, no place singled out, no approximation; L enters nowhere (there is no difference between inside and outside L).

## 2. Definitions and the equation (DEFINITION, and what Document 6 derives)

- **The rulers of the class** (Document 6 3.2 (iii), 3.4; the class it states): h a symmetric positive definite matrix function on ℝⁿ with one continuous derivative, equal to A's at infinite distance (h → identity). Then K = √(det h)·h⁻¹ is continuous, positive definite at every place and tends to the identity, so its least eigenvalue has a positive lower bound λ_h and its greatest an upper bound Λ_h on all of ℝⁿ (a continuous positive function tending to 1 is bounded below by a positive number): K is uniformly elliptic (Document 6 7.1 step 5 asks exactly this).
- **The density read** ρ_read ≥ 0: the amount per own volume the observer on a platform reads at its place (Document 6 3.2 (iii), Section 6). Its weight per grid volume: W := (4πG/C²)·ρ_read·√(det h). Bounded and of finite total: W ∈ L^∞ ∩ L¹ (so W ∈ Lᵖ for every p from 1 to ∞).
- **Law (T)** (Document 6 3.2 (iii), DERIVED there on H-P, HINT, and the law of gravity at infinite distance, OBSERVED): K(V) = (C²/4π)∫_V Δ_h f dV_h = G·𝓜_inside(V) for every bounded region V; read on the boundary, (C²/4π)∮_{∂V}⟨∇_h f, ν⟩_h dA_h = G·𝓜_inside(V). **Law (P)** at a place: C²Δ_h f = 4πG·ρ_read·f, where Δ_h f = (1/√det h)∂ᵢ(√det h·hⁱʲ∂ⱼf) (`laplacian_divergence_form`, General/FieldEquations.lean:320). In the grid:

  (P) ∂ᵢ(Kᵢⱼ ∂ⱼ f) = W·f, f → 1 at infinite distance.

  The amount inside V in A's units is 𝓜_inside(V) = ∫_V f·ρ_read dV_h (A3.2: an amount read at a place comes to f times it in A's units); ρ̃ := f·ρ_read·√(det h) is Document 6's "amount per grid volume in A's units, read by the curvature, never placed".
- **The clock step** (3.1 (i), `clockStep_from_conservation`): C²∇f = f·w at every place where an observer can be on a platform. It gives w from f; (P) fixes f. So "which equation the clock step is for an arbitrary distribution" (the gate's step 2) is (P), with the clock step reading its solution.
- **The energy space** D^{1,2}(ℝⁿ): the completion of the smooth functions of bounded support under ‖∇φ‖_{L²}. For n ≥ 3 it sits inside L^{2n/(n−2)} with ‖φ‖_{L^{2n/(n−2)}} ≤ S_n‖∇φ‖_{L²} (the Sobolev inequality; mathematics).
- **A solution** of (P): f with f − 1 ∈ D^{1,2} and ∫Kᵢⱼ∂ⱼf ∂ᵢφ + ∫W f φ = 0 for every smooth φ of bounded support. Integrating (P) against φ is law (T) on every region in its integral form; section 4.5 shows the solution is regular enough that law (T) holds on every bounded region with a Lipschitz boundary as Document 6 writes it.

## 3. The general statement (Theorem CE)

For every n ≥ 3, every rulers h of the class and every W = (4πG/C²)ρ_read√(det h) with ρ_read ≥ 0 and W ∈ L¹ ∩ L^∞:

- **CE-1 (existence, uniqueness, positivity).** (P) has exactly one solution f. It is continuous, 0 < f ≤ 1 at every place, f(x) → 1 as |x| → ∞, and if W is not zero almost everywhere, f < 1 at every place.
- **CE-2 (regularity, exactly where it can be said).** (i) For every p < ∞, f has second derivatives in Lᵖ on every bounded region, so first derivatives Hölder continuous of every order below 1; law (P) holds at almost every place, law (T) on every bounded region with a Lipschitz boundary. (ii) If ρ_read and the first derivatives of h are Hölder continuous on an open set U, f has two continuous derivatives on U (and Hölder continuous second derivatives). (iii) If f > 0 has two continuous derivatives on U and h has one, then ρ_read = C²Δ_h f/(4πG·f) is continuous on U. So **every distribution whose density read is not equal almost everywhere to a continuous function on U has no clock rate with two continuous derivatives on U**, for any rulers of the class: in particular every body whose density changes by a step across a surface, at every place of that surface.
- **CE-3 (the amount given in A's units).** For ρ̃ ≥ 0 bounded of finite total given independently of f: the one solution of ∂ᵢ(Kᵢⱼ∂ⱼu) = −(4πG/C²)ρ̃ with u → 0 is u = 4π(G/C²)∫𝒢_h(·, y)ρ̃(y)d³y ≥ 0 (𝒢_h the Green's function of the operator, symmetric and positive); f = 1 − u is positive at every place exactly when u < 1 at every place. For every nonzero ρ̃ ≥ 0 and every rulers of the class, λρ̃ has a place with f ≤ 0 for every λ ≥ 1/sup u[ρ̃].
- **CE-4 (the two readings meet).** The map ρ_read ↦ ρ̃ = f[ρ_read]·ρ_read·√(det h) is one-to-one from the nonnegative bounded densities read of finite total onto the set of ρ̃ ≥ 0 bounded of finite total with sup u[ρ̃] < 1 (its inverse ρ_read = ρ̃/((1 − u[ρ̃])√(det h))).
- **CE-5 (one or two distance coordinates).** For n ∈ {1, 2}, rulers equal to A's outside a bounded region, ρ_read ≥ 0 bounded, of bounded support and not zero almost everywhere: (P) has no solution with f → 1 at infinite distance.
- **CE-6 (a density read of either sign).** For ρ_read bounded of finite total and of either sign, put q(φ) = ∫Kᵢⱼ∂ᵢφ∂ⱼφ + ∫Wφ² on D^{1,2}. If q(φ) ≥ δ‖∇φ‖²_{L²} for some δ > 0 and every φ, (P) has exactly one solution and it is positive at every place. If (P) has a solution positive at every place with f → 1, then q ≥ 0 on D^{1,2}.

## 4. The derivation (every step for the whole class)

### 4.1 Existence and uniqueness (CE-1, first part)

Write f = 1 − v. Then (P) is: find v ∈ D^{1,2} with a(v, φ) = ℓ(φ) for every φ, where a(v, φ) = ∫Kᵢⱼ∂ⱼv ∂ᵢφ + ∫W v φ and ℓ(φ) = ∫W φ.
1. a is bounded on D^{1,2}: |∫K∂v∂φ| ≤ Λ_h‖∇v‖‖∇φ‖; |∫Wvφ| ≤ ‖W‖_{L^{n/2}}‖v‖_{L^{2n/(n−2)}}‖φ‖_{L^{2n/(n−2)}} ≤ ‖W‖_{L^{n/2}}S_n²‖∇v‖‖∇φ‖ (Hölder; Sobolev), and W ∈ L^{n/2} since W ∈ L¹ ∩ L^∞.
2. a is coercive: a(v, v) ≥ λ_h‖∇v‖² because W ≥ 0.
3. ℓ is bounded: |ℓ(φ)| ≤ ‖W‖_{L^{2n/(n+2)}}S_n‖∇φ‖, and W ∈ L^{2n/(n+2)}.
4. Lax–Milgram (mathematics) gives exactly one v ∈ D^{1,2} with a(v, ·) = ℓ. So (P) has exactly one solution with f − 1 ∈ D^{1,2}. [DERIVED, mathematics on the class]

This is Document 6's uniqueness for given rulers (3.1 (vii)) and the existence NU-7 asks for, in one step.

### 4.2 Bounds: 0 ≤ f ≤ 1 (truncation)

5. v ≥ 0: φ = v⁻ = max(−v, 0) lies in D^{1,2} with ∇v⁻ = −∇v on {v < 0} and 0 elsewhere (Stampacchia's truncation; mathematics). Then a(v, v⁻) = −∫K∂v⁻∂v⁻ − ∫W(v⁻)² and ℓ(v⁻) = ∫Wv⁻ ≥ 0, so ∫K∂v⁻∂v⁻ ≤ 0, ∇v⁻ = 0, v⁻ = 0. So f ≤ 1.
6. v ≤ 1: φ = (v − 1)⁺ lies in D^{1,2} (it is at most v⁺ and its gradient is ∇v on {v > 1}). a(v, (v−1)⁺) − ℓ((v−1)⁺) = ∫K∂(v−1)⁺∂(v−1)⁺ + ∫W(v − 1)(v − 1)⁺ = 0, both terms nonnegative, so (v − 1)⁺ = 0. So f ≥ 0. [DERIVED]

### 4.3 Positive at every place, below 1 at every place, 1 only at infinite distance

7. Continuity and the limit (De Giorgi–Nash–Moser; mathematics): a solution of a divergence-form equation with bounded measurable uniformly elliptic coefficients and a bounded term W is Hölder continuous, and sup over B(y, 1) of |v| ≤ c(‖v‖_{L²(B(y,2))} + ‖W‖_{Lᵖ(B(y,2))}) for any p > n/2, with c depending only on n, λ_h, Λ_h and ‖W‖_∞. As |y| → ∞, ‖v‖_{L²(B(y,2))} ≤ c'‖v‖_{L^{2n/(n−2)}(B(y,2))} → 0 (v ∈ L^{2n/(n−2)}) and ‖W‖_{Lᵖ(B(y,2))} ≤ ‖W‖_∞^{1−1/p}‖W‖_{L¹(B(y,2))}^{1/p} → 0 (W ∈ L¹). So v → 0: **f → 1 at infinite distance**.
8. f > 0 at every place: f ≥ 0 solves the equation (P), so by the Harnack inequality (mathematics: for nonnegative solutions of such equations, sup over B_R of f ≤ c_R·inf over B_R of f), if f(x₀) = 0 then f = 0 on a ball around x₀; the zero set of f is open and closed in ℝⁿ, so it is empty or all of ℝⁿ, and f → 1 excludes all of ℝⁿ.
9. f < 1 at every place when W is not zero almost everywhere: v ≥ 0 satisfies −∂(K∂v) + Wv = W ≥ 0 (a nonnegative supersolution), so by the weak Harnack inequality (mathematics) v = 0 at one place forces v = 0 on a ball around it; v is continuous (step 7), so its zero set is open and closed, and it is empty or all of ℝⁿ. If v = 0 everywhere, then 0 = a(0, φ) = ℓ(φ) = ∫Wφ for every φ, so W = 0 almost everywhere. Hence, when W is not zero almost everywhere, v > 0 and f < 1 at every place. [DERIVED]

**What this says** (a statement of the mathematics; the hint of section 1 is not its reason): the clock rate of an observer on a platform equals A's at no place of the arrangement's space; it tends to A's only at infinite distance.

### 4.4 The amount given in A's units (CE-3) and where the readings meet (CE-4)

10. With ρ̃ given independently of f, the equation for u = 1 − f is ∂ᵢ(Kᵢⱼ∂ⱼu) = −(4πG/C²)ρ̃, linear with a fixed source. Steps 1 to 4 with W = 0 and ℓ(φ) = (4πG/C²)∫ρ̃φ give exactly one u ∈ D^{1,2}; its kernel representation with the Green's function 𝒢_h (Littman–Stampacchia–Weinberger, Grüter–Widman: for uniformly elliptic divergence-form operators on ℝⁿ, n ≥ 3, 𝒢_h exists, is symmetric, positive, and comparable to |x − y|^{2−n}; mathematics) is u = 4π(G/C²)∫𝒢_h(·, y)ρ̃(y)d³y: Document 6's 3.1 (vii). f = 1 − u > 0 exactly where u < 1.
11. Scaling: u[λρ̃] = λu[ρ̃]. For ρ̃ ≥ 0 not zero, u[ρ̃] > 0 at every place (𝒢_h > 0) and is bounded and continuous with u → 0, so sup u[ρ̃] is a positive number reached at some place; for λ ≥ 1/sup u[ρ̃], f[λρ̃] ≤ 0 there. [DERIVED, a general counterexample: every nonzero ρ̃, every rulers]
12. The readings meet: given ρ_read, CE-1's f gives ρ̃ := f·ρ_read·√(det h), bounded, of finite total; the u it gives (step 10) solves the same equation as 1 − f, so by uniqueness u = 1 − f < 1. Conversely, given ρ̃ with sup u < 1: f := 1 − u is continuous, positive, tends to 1, so it has a positive lower bound on ℝⁿ, and ρ_read := ρ̃/(f√det h) is bounded and of finite total; f solves (P) with this ρ_read, so by CE-1's uniqueness f = f[ρ_read]. The two maps are inverse. [DERIVED]

**What this says.** Reading B, law (P) with the density each observer reads at its own place converted by A3.2 at that place, gives a positive clock rate for every distribution. Reading A, an amount in A's units placed without its conversion, gives a positive clock rate only below a size fixed by the rulers (sup u < 1), and every amount beyond it is the conversion of no distribution read at its places. The files' law (P) is reading B (Document 6 3.2 (iii): "ρ_read the amount per own volume the observer reads at its place"); 3.1 (vii)'s superposition is reading A read on a solution, where the two agree (step 12). The checks: `clock_exist_checks.py` (1) to (3) on radial instances (positive and below 1, rising outward; at the scaled amount with sup u = 1 the centre's clock reaches 0 and beyond it f < 0; the readings meet to 8.6 × 10⁻⁹ in the instance's units, double precision).

### 4.5 Regularity, and the class clause (CE-2)

13. (i) Interior regularity (mathematics): since K has one continuous derivative, the weak solution has second derivatives in L² on every bounded region (difference quotients); then (P) can be written Kᵢⱼ∂ᵢ∂ⱼf = W f − (∂ᵢKᵢⱼ)∂ⱼf, whose right side is in Lᵖ on bounded regions for every p (bootstrapping), and the Calderón–Zygmund estimates for operators with continuous coefficients give second derivatives in Lᵖ on bounded regions for every p < ∞; by Morrey's embedding the first derivatives are Hölder continuous of every order below 1. Law (P) holds at almost every place, and the divergence theorem for such f gives law (T) on every bounded region with a Lipschitz boundary.
14. (ii) Where ρ_read and ∂h are Hölder continuous on U, the coefficients and the right side are Hölder there, and the Schauder estimates (mathematics) give f with Hölder continuous second derivatives on U.
15. (iii) Conversely, if on U f > 0 has two continuous derivatives and h one, then Δ_h f = (1/√det h)∂ᵢ(√det h hⁱʲ∂ⱼf) is continuous (it uses second derivatives of f and first derivatives of h only), and law (P) at every place of U gives ρ_read = C²Δ_h f/(4πG f), continuous. So a density read that jumps across a surface (a body whose density changes by a step at its surface, at every place of that surface) admits no clock rate with two continuous derivatives there, for any rulers of the class. [DERIVED: a general counterexample to the register's wording, for the whole class of distributions with a jump]
16. Between continuous and Hölder continuous densities, whether f has two continuous derivatives depends on the modulus of continuity of ρ_read (for the Laplacian, Dini continuity suffices, and some continuous densities admit no solution with two continuous derivatives: mathematics). Not computed here for the operator of every rulers.

The check: `clock_exist_checks.py` (1) on a radial instance with two jumps of the density: the second derivative of f jumps at each (0.882 to −0.400 and 0.375 to −0.618, in the instance's units); the law through every sphere holds to 0 in double precision.

**Document 6's class and the bodies it holds.** Document 6 states its class as "the clock rate with two continuous derivatives, the rulers with one" (3.2 (iii)) and asks three for the curvature (3.4). By step 15 that class holds no body whose density read changes by a step at a surface. Every statement of Document 6 that uses law (P) at a place holds at almost every place on the wider class of step 13, and every statement that uses law (T) on regions holds on every bounded region with a Lipschitz boundary; whether each of Document 6's Lean statements, written for two continuous derivatives, carries over to the wider class is a question for each statement (For the controller, 1). Nothing here weakens any of them on the class they state.

### 4.6 One or two distance coordinates (CE-5)

17. Let the rulers be A's outside the ball B_{R₀}, W ≥ 0 of support inside B_{R₀}, not zero almost everywhere, and suppose a solution f with f → 1. By CE-1's steps 5 to 8 in these dimensions (which use no Sobolev embedding once f is bounded) f > 0. The amount read through the sphere of radius R ≥ R₀, Φ(R) = ∮ K∂f·ν = ∫_{B_R} W f > 0, does not depend on R. Outside B_{R₀} the equation is Δf = 0 and the mean of f over spheres m(R) obeys m′(R) = Φ/(ω R^{n−1}), ω the area of the unit sphere: for n = 2, m(R) = m(R₀) + (Φ/2π)ln(R/R₀) → ∞; for n = 1, m′ = Φ/2 is a positive constant on one side and −Φ/2 on the other, so f grows without bound on both sides. Either way f does not tend to 1. [DERIVED]

So the existence statement asks three or more distance coordinates; the proof gate's allowed case (three) is inside it, and every n ≥ 3 is covered. The check: `clock_exist_checks.py` (4), two coordinates: the flux stays 2.4315248895 from r = 100 to r = 2000 and f grows as a logarithm.

### 4.7 A density read of either sign (CE-6)

18. With W of either sign, steps 1 and 3 hold as before, and coercivity is the hypothesis q(φ) ≥ δ‖∇φ‖². Lax–Milgram gives one solution. f⁻ = max(−f, 0) has bounded support (f → 1) and lies in D^{1,2}; testing (P) with it gives q(f⁻) = 0, so f⁻ = 0, f ≥ 0; the Harnack argument of step 8 (W bounded) gives f > 0. Conversely, if f > 0 solves (P) with f → 1, then for every smooth φ of bounded support, with φ = fψ, q(φ) = ∫Kᵢⱼ∂ᵢψ∂ⱼψ f² ≥ 0 (the ground-state identity; mathematics). Between "q ≥ 0" and "q ≥ δ‖∇φ‖²" (the critical case) the statement is not settled here. Whether the density read is negative at any place is where a potential energy's rest-energy equivalent sits, Document 6's NU-3, not this row's.

## 5. Conservation (A3.1 to A3.4), premise table, law list

**Which part of A3 each step uses.** A3.1 (the complete amount, every form of energy added once, the same at every moment): the total 𝓜_inside(V) in law (T). A3.2 (a reading belongs to its observer; an energy read at a place comes to f·E in A's units): the conversion ρ̃ = f·ρ_read·√det h, the step on which CE-1 against CE-3 turns (4.4). A3.3 (each observer's law holds the amount as that observer reads it, m = 𝓜/f): law (T) read in p's units (Document 6 3.2 (iii), (iv)); used only through law (T). A3.4 (momentum at every moment; every change acts at once): not used; the statement is about the arrangement at one moment, and that the clock rate at a moment is fixed by the arrangement at that moment is Document 5's Corollary A3, cited, not used.

**Premise table.**

| # | Premise | Label | Where used |
|---|---|---|---|
| P1 | A3.1, A3.2 (the axioms page) | AXIOM (DEFINITION of conservation as this project uses it) | 2; 4.4 |
| P2 | Law (T), law (P) | DERIVED in Document 6 3.2 (iii) on H-P and the law of gravity at infinite distance | the equation (P) |
| P3 | H-P: the curvature inside a region is determined by the complete amount inside it, by one function for every arrangement and every bounded region | HINT (Document 6 law list L1) | through P2 |
| P4 | The law of gravity at infinite distance, r²·\|a\| → G·𝓜 | OBSERVED (L5) | the constant G in W |
| P5 | f → 1 at infinite distance | DEFINITION (A's units) | the condition at infinity |
| P6 | The rulers h: symmetric positive definite, one continuous derivative, A's at infinite distance | DEFINITION of the class (Document 6 3.2 (iii)); given, as for 3.1 (vii) | every step |
| P7 | ρ_read ≥ 0, bounded, of finite total | a hypothesis carried in the statement (MATH); the sign is NU-3's (CE-6 without it) | CE-1 to CE-4 |
| P8 | n ≥ 3 distance coordinates | the allowed case (n = 3) and every n ≥ 3; n ≤ 2 is CE-5 | 4.1 step 1 |
| M | Lax–Milgram; the Sobolev inequality; Stampacchia's truncation; De Giorgi–Nash–Moser (Hölder continuity, local bound, Harnack); the Green's function of uniformly elliptic divergence-form operators (Littman–Stampacchia–Weinberger; Grüter–Widman); difference quotients, Calderón–Zygmund and Schauder estimates; Morrey's embedding; the ground-state identity | mathematics (rule 12 of PREMISE_RULE: free; no physics inside) | 4.1 to 4.7 |

**Law list.**

| Law | Label | What rests on it | Criterion |
|---|---|---|---|
| Law (T) / law (P) | DERIVED in Document 6 on H-P (HINT) and L5 (OBSERVED) | the whole statement | criterion 1 for its derivation from A3.1, A3.2 and H-P; H-P itself goes to the author (Document 6's law list) |
| H-P | HINT | through law (T) | on the author's list already (Document 6 L1); nothing new here |
| f → 1 at infinite distance | DEFINITION | the condition at infinity | not a law of physics: the choice of A's units |

No other law is met or used. No IMPORT of physics.

## 6. Exactly where this goes against established physics (bridge, then extension)

- **Premise (the comparison side; Document 6's E1, GR_PROMPT section 1):** the amount of energy of the source is one number fixed in A's units, the same for every observer; read place by place, the amount per grid volume is given in A's units independently of the clock rates at its places (reading A).
- **Bridge:** for every amount with sup u < 1, the two readings give the same clock rate (CE-4).
- **What the mathematics shows (extension):** with A3.2's conversion at every place (reading B, the files' law (P)), the clock rate of the observers on platforms is positive at every place for every distribution of nonnegative bounded density read, for every rulers of the class, and equals A's at no place (CE-1). With reading A, it reaches zero at a place exactly when u reaches 1 there, which every amount does once scaled by 1/sup u (CE-3). So the place where a clock rate reaches zero comes from placing an amount in A's units without its conversion; the burden is on that premise. Nothing here places a causal boundary: each observer's causal boundary stays at a finite value of the integral of f · dr between the observer and the place (Document 6 3.6; `own_length_surface_of_every_observer`).
- **The observation that could decide:** the one Document 6 3.6 names, the largest redshift factor at which any quantum from a place is registered; under reading B it is finite for every place of every distribution.
- The step that feels obviously right because it is standard (a fixed source ρ̃ in the equation for 1 − f) is exactly the premise under test here; it is named, not used, in CE-1.

## 7. What is not yet understood, exactly (rule 10: nothing offered to close it)

1. **The critical case of a signed density read** (CE-6): whether a positive clock rate tending to 1 exists when q ≥ 0 but q is not bounded below by a positive multiple of ‖∇φ‖². And whether the density read is negative anywhere is NU-3 (Document 6), not this row's.
2. **Densities that are continuous but not Hölder continuous** (CE-2 (ii) against (iii)): whether f has two continuous derivatives there, for the operator of a given rulers. Mathematics; not computed here.
3. **Whether each Lean statement of Document 6 written for two continuous derivatives holds on the wider class of step 13.** A question per statement, for its checker; not a gap in this derivation.

The rulers of a given arrangement are not an item here: they are Document 6's 3.3, from the integral of f · dr (THEORY_COMMON 2a), and every statement above holds for every rulers of the class.

Searched (archive): `git grep -l -i --no-index -E "exist(s|ence) of a (positive )?clock|clock rate (exists|reaches zero)|positive clock|clock.{0,20}zero"` in both archives (`wp10_gr\chris_words_2026-11-12\`, `GR-Dec 3\chris_words\`): msg_1162 (where clocks agree, the HINT of section 1), msg_1215 (the causal boundary at a finite value of the integral of f · dr), msg_1373 (what makes a largest distance of observation), msg_357 (an older introduction); none is on whether a clock rate exists for every distribution.
Catalog: searched "existence of a positive clock rate for every distribution of energy"; nearest: DER:doc11/FIELD_EQUATIONS_COMPARED:h99f2e03d (GR\doc11\derive\FIELD_EQUATIONS_COMPARED.md:350, which lists NU-7 as open); DER:doc6/RULERS_FROM_CYCLES:Q4 (GR\doc6\derive\RULERS_FROM_CYCLES.md:145, "6.1's existence question"); DER:doc6/RULERS_DERIVATION:h67d766e8 (GR\doc6\derive\RULERS_DERIVATION.md:138, item 4 "Existence"). Also "law (P) solution exists with f tending to 1 at infinite distance elliptic"; nearest: ROOT-G `still_solution_amount_over_clock` (a statement about solutions, not existence). And "clock rate reaches zero at a finite place for a concentrated amount"; nearest: MSG:1213, MSG:1405 (author's words, not on this question). None closes NU-7; this derivation is new.

## 8. The Lean obligations (the card, `TR\proof_cards\R266_CLOCK-EXIST.md`)

**The statement to freeze in place of the row's wording (REWRITE of the class clause; physics item 9: the row's "f > 0 with two continuous derivatives" is false on every distribution with a jump, CE-2 (iii), so the statement is widened in its regularity and kept at full strength in everything else):**

`clock_rate_exists` (ROOT-G, a new general file, for example `Proofs/General/ClockExists.lean`): for every n ≥ 3, every K : ℝⁿ → symmetric matrices, continuous, with λ|ξ|² ≤ ξᵀK(x)ξ ≤ Λ|ξ|² (0 < λ ≤ Λ) and K → identity at infinity, every W : ℝⁿ → ℝ with 0 ≤ W, W ∈ L¹ ∩ L^∞: ∃! v ∈ D^{1,2}(ℝⁿ) with ∫K∇(1 − v)·∇φ + ∫W(1 − v)φ = 0 for every φ ∈ C_c^∞; and the continuous representative of f = 1 − v has 0 < f ≤ 1 everywhere, f → 1 at infinity, and f < 1 everywhere when W ≠ 0 a.e.

`clock_class_needs_continuous_density` (ROOT-G, beside `lapBeltrami`, `Proofs/FieldEquations/CurvatureForm.lean:511`): for every f : ℝ³ → ℝ with two continuous derivatives and f > 0, every h with one continuous derivative and positive definite, every ρ with C²·lapBeltrami h f = 4πG·ρ·f at every place: ρ is continuous. (The general counterexample CE-2 (iii) in its direct form.)

Chance: `clock_rate_exists` BLOCKED (Mathlib gap, size L; the parts on file and missing are listed in the card); `clock_class_needs_continuous_density` POSSIBLE (continuity of `lapBeltrami` for the stated regularity; no analysis beyond Mathlib's `ContDiff` lemmas). CE-3, CE-4 are ONE-LINE once the kernel representation stands as Document 6's `superposition_and_point_amount` carries it (a named hypothesis there); CE-5 and CE-6 are not proposed for the library (G7: no page claim needs them until the controller places one).

## 9. Gate lines G1 to G10

- G1: Document 6 NU-7 (its line 1, "existence"); `force-gravity-overlap` C5 "for every distribution"; `gr-compared-our-definition` 3.3 (vi), A.3 (the system closes).
- G2: searched the catalog, both roots by name (the gate's `find_frag.py` run stands) and Mathlib (LaxMilgram, Sobolev): nothing on file gives existence; Document 6 3.1 (vii) gives uniqueness only.
- G3: GENERAL: every n ≥ 3, every rulers of the class, every distribution of the stated density, every place. The number test: no number but the dimension's threshold 3, which the mathematics produces (CE-5), and the allowed case n = 3 inside every n ≥ 3.
- G4: no place singled out; L nowhere.
- G5: not an objection.
- G6: not weaker: existence, uniqueness and positivity at full strength; the class clause is widened where the row's wording is false (CE-2 (iii)), and kept (two continuous derivatives) wherever the density read is Hölder continuous.
- G7: needed: NU-7 and C5 for every distribution rest on it.
- G8: new proofs proposed N = 2 (both general), S = 0, W = 0, T = 0. The radial instances of the script are checks of steps, not worked examples, and are in no document.
- G9: one physics derivation for each Lean proof: this file.
- G10: the checker's brief carries G1 to G9.

## 10. For the author (told, not asked; plain words; not load bearing)

1. For every arrangement of energy, each observer's clock rate exists, is unique for given rulers, is above zero at every place and below A's at every place, and equals A's only at infinite distance. This holds when each observer's reading of the amount at its own place is converted into A's units at that place, as your axiom A3.2 says. If instead the amount is placed in A's units without that conversion, a clock rate reaches zero wherever the arrangement is concentrated enough.
2. A body with a sharp surface (its density changing by a step) has a clock rate with continuous first derivatives but not continuous second derivatives at the surface. So Document 6's class "the clock rate with two continuous derivatives" leaves out every such body; Document 6's results that use law (T) on regions hold for them, and the class's wording is a matter for the controller (below).

## 11. For the controller; for Codex; files

**For the controller.** (1) The class clause: Document 6 (3.2 (iii), 3.4) and the register's R266 wording ask two continuous derivatives of f; CE-2 (iii) shows no body whose density read jumps is in that class. Proposed: R266's statement as in section 8; and a check, per Lean statement of Document 6 that is written for two continuous derivatives, of whether it carries over to the class of step 13 (not a weakening: the statements stand on the class they state). (2) `force-gravity-overlap` C5 "today: every distribution whose clock rate is in the class": with CE-2 that class excludes every body with a sharp surface; C5's reading on the class of step 13 is that document's to state.

**For Codex.** None: the content is the clock rate (general relativity's subject) and goes against the comparison side's premise (section 6).

**Files.** This file; `scripts\clock_exist_checks.py` (sha256 `79ffa729e7c3c4815d7ef5a905bf462e502afc9f365fe0229b6bfed97d4e02ff`, before its tail fix; the run's output is `scripts\clock_exist_checks_output.txt`, "all checks pass"); the card `TR\proof_cards\R266_CLOCK-EXIST.md`. Precision: no number of physics is computed (G and C stand as symbols); the script is a check of steps in double precision, not load bearing (the author, msg_1450).
