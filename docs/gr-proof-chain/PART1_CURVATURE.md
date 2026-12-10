# Part 1 of the proof chain: the curvature from the conservation laws

Wednesday 9 December 2026, by the Part 1 agent (the 2026 Laptop). Mathlib only; nothing from the older library (msg_1806). Lean: `Part1Curvature.lean` in this folder, checked, with Lean's output in `Part1Curvature_lean_check_2026-12-09.txt`. Gate run: `theory_repo\reviews\PRE-PROOF-GATE-PART1-CURVATURE.md`. Cards: `theory_repo\proof_cards\P1S1_…`, `P1S2_…`, `P1S4_…`.

## The headline

While potential energy turns into kinetic energy, the curvature built from the clock rate keeps its total at every moment, so the amount the force outside holds does not change. Its balance, which is the potential energy's amount, changes by exactly −ΔK/C² at every moment.

## His words

- msg_1810: "Curvature balances out the mass equivalent of kinetic energy when potential energy is converted into kinetic energy."
- msg_1811, his route, which this chain follows: "Here's what I think. The curvature between two places is the integral of f dot dr. This means the curavature as a function of r in any place is just f(r). Agreed."
- msg_1190: "The kinetic energy has a mass, and the curvature needs to cancel the mass." And: "Don't even compare. If you do that, you might drift." No equation of general relativity was used or compared while deriving.

There are two f's. In "f dot dr", f is the force; below, its integrand is the work per unit rest amount, w. In "f(r)", f is the clock rate.

## The premises, word for word

- **A1** (axioms page): "Events x = (t, x) ∈ ℝ × ℝ³ = M3,1." Its line element (Part 1 page): "ds² = −C²f² dT² + 2 b·dx dT + h(dx, dx), with clock rate f > 0, joining term b, and rulers h symmetric and positive definite." AXIOM.
- **A3.1**: "𝓜 = (1/C²) · Σe ∈ 𝓔 Ee, where 𝓔 is the set of every entry of the arrangement: the rest energy of each of the N bodies, the energy of motion of each, and every potential energy of the arrangement, the binding of a bound arrangement included (its entry negative). Each entry is in 𝓔 exactly once, and Ee is its value in A's units (A3.2). No entry is given a place." AXIOM.
- **A3.2**: "An energy E read by the observer on a platform at the place x at the moment T comes to f(T, x) · E in A's units." AXIOM.
- **A3.3**: "f(T, x) · m(T, x) = 𝓜 at every moment T and every place x, where m(T, x) is the amount of energy that the law of gravity of the observer on a platform at x holds at T: the acceleration ghold(T, x) that holds that observer is what that observer's law gives with the amount m(T, x), and no form of the law is assumed. Where f ≠ 0 this is m(T, x) = 𝓜/f(T, x)." AXIOM.
- **A's units**: "A is the observer at infinite distance, where f = 1." DEFINITION.
- **The observation**: "From every origin and along every direction, r²·g → G𝓜 as r → ∞, with 𝓜 the total amount of energy, represented there as a point amount." OBSERVED.
- **H1 and H2** (Document 5, 3.1 (v)): "E(T) = Σ_a ε_a(T) + 𝒰(x(T)) + E_light(T) … each a sum of entries of the bodies and light as they are at T; nothing else holds any of them, and the clocks and the rulers hold none. The potential energy is the entry 𝒰 of the arrangement at T, one function of the places of all the parts at that moment (H2)." HYPOTHESES, never written as settled.
- **H-P**, his hint: "The curvature is determined by the rest-energy equivalent of the energy inside, its motion included." HINT. It says where to look. No step rests on it: S2 gets the total from the observation with A3.3.

## The chain

**S1 · The work integral fixes the clock rate.** DERIVED from A3.1 and A3.2 (the probe's balance), A1 and A's units. A probe of rest amount μ has the entry μC²f in A's units (A3.2). Along any path at one moment, that entry changes by exactly the work the observer there reads, converted by f (A3.1): d(μC²f) = f · μ · w·dr. So, along every path between two places P and Q,

ln f(Q) − ln f(P) = (1/C²) ∫_P^Q w·dr,

and, out to infinite distance where f = 1, f(x) = exp(−(1/C²) ∫_x^∞ w·dr) at every place. The value is the same along every path. This holds for every arrangement and every moment, moving parts included.
Lean: `clock_rate_between_two_places`, `clock_rate_from_work_integral`. GO; proved.

**S2 · The curvature built from the clock rate holds the whole amount, at every moment.** From A1, S1, A3.3, the observation, A's units, and the definition of curvature. By S1, C²∇f = f·w = g, the holding acceleration in A's units. By the divergence theorem on the rulers h, over all places,

𝒦(T) := (C²/4πG) ∫ Δ_h f dV_h = (1/4πG) lim_{r→∞} ∮ g·ν dA,

and the observation with A3.3 makes the right side the complete amount 𝓜(T). Here Δ_h f = (1/√det h) ∂_i(√det h · h^{ij} ∂_j f).
- For a line element that does not change in time and has no joining term, C²Δ_h f = R₀₀/f exactly: the time–time curvature of A1's line element. So 𝒦 is that curvature's total. This is mathematics, checked exactly by script for rulers of arbitrary diagonal form and with an off-diagonal entry (gate run, section 5).
- At a moment when parts move, R₀₀/f = C²Δ_h f + E/f, where E holds the terms with the change in time and the joining term.
Lean: none. HOLD: Mathlib has neither the divergence theorem on the rulers nor the Riemann tensor of a metric. It is carried openly, word for word, as the hypothesis `hcurv` of S4.

**S3 · The amount inside.** AXIOM A3.1 with HYPOTHESES H1 and H2. With rest amounts μ_a that stay the same (potential energy turning into kinetic energy), kinetic energy K, potential energy 𝒰(x(T)) and light L, all in A's units:

𝓜(T) = Σ_a μ_a + K(T)/C² + 𝒰(x(T))/C² + L(T)/C².

The clocks and rulers hold no entry, and A3.1 makes 𝓜 the same at every moment. No proof: these are premises.

**S4 · The balance (the headline).** DERIVED from S2 (carried), S3 and the observation. The curvature's balance is B(T) := 𝒦(T) − Σ_a μ_a − K(T)/C². It is what the curvature total holds beyond the bodies' own amounts. For any number of bodies, any arrangement and every moment:
- (i) the amount is the same at every moment (A3.1) exactly when B(T) − B(T₀) = −(K(T) − K(T₀))/C² at every moment;
- (ii) then the curvature total 𝒦, and the amount the force at infinite distance holds, are the same at every moment;
- (iii) B(T) = (𝒰(x(T)) + L(T))/C²: the potential energy's amount, set by where the bodies are at that moment, plus the light's.

So, with the light unchanged, 𝒰(x(T)) − 𝒰(x(T₀)) = −(K(T) − K(T₀)).
Lean: `curvature_balances_kinetic_amount`. GO; proved. Its amount part is `FourConstraints.constraint1` with M_curvature := B. What this adds is the link from that amount to the curvature and to the force outside, and conjunct (iii).

## How the chain is consistent with H1

Conjuncts (i) and (ii) use neither H1 nor H2. Conjunct (iii) is where they enter: the balance is the arrangement's potential energy, a function of the places at that moment. It is not an entry of the curvature.

The curvature reads the potential energy's amount; it does not hold it. The arrangement's force does work. By S1 that work fixes the clock rate at every place, and by S2 the curvature built from the clock rate totals the whole amount. The wording "the curvature's amount, which holds gravity's potential energy" becomes: **the curvature's balance, the potential energy's amount, which the arrangement holds and the curvature reads.**

## What the mathematics shows about his sentence (msg_1811)

- **"The curvature between two places is the integral of f dot dr."** Shown in Lean (S1), at every moment, for every arrangement, along every path, moving parts included. The work integral between two places is C² times the log of the ratio of their clock rates, and it fixes the clock rate at every place in A's units. The curvature is built from the clock rate's second derivatives on the rulers (R₀₀ = C² f Δ_h f for a line element that does not change in time). So the work integral fixes what the curvature is built from.
- **"The curvature as a function of r in any place is just f(r)."** For every round arrangement whose parts are still, outside it, it holds in full:
  - S1 along the radius and law (T) at every areal radius give the radial ruler dℓ/dr = C²r²f′(r)/(G𝓜);
  - every component of the curvature is a function of r, f, f′, f″ and G𝓜;
  - G𝓜 = lim r²C²f′(r) comes from f too;
  - the components are checked exactly by script: the two time–space planes across the radius are G²𝓜²/(C⁴r⁵ff′) each, the time–radius plane is −2 times that, and R₀₀ = 0 outside.

  ROUND and STILL is a specific case. It is flagged to you here (proof gate, point 6) and not proved in Lean. You decide whether it goes in.

  In general:
  - f is fixed at every place by the work integral (S1).
  - The curvature built from f carries the whole amount at every moment (S2).
  - The rulers along the force are fixed by f with the work reading, dℓ = C² d ln f / |w|.

  What f does not yet fix (not yet understood):
  - the shape of the rulers across the force, and so the space–space curvature beyond the area;
  - inside an arrangement, the radial ruler, which needs the amount inside the sphere as well;
  - when parts move, the curvature's terms with the change in time and the joining term.

## What is shown

- S1, in Lean, in the general case.
- S4, in Lean, in the general case, with S2 named as a hypothesis.
- S2's step from the clock rate to the force at infinite distance holds at every moment. The step that names its integrand the time–time curvature of A1's line element is mathematics, checked by script.

The headline therefore holds at every moment for the curvature built from the clock rate and the rulers. For the full time–time curvature of A1's line element, it holds at every moment at which the line element does not change in time and has no joining term.

## What is not yet understood

1. Whether the total over all places of E/f is zero at moments when parts move. E holds the terms of R₀₀/f that carry ∂_T f, ∂_T h and the joining term b. Without it, the headline for the full time–time curvature at such moments is not shown. The headline for the curvature built from the clock rate is shown.
2. The shape of the rulers across the force (Part 3), and the time–space and space–space relations when parts move.
3. How A3.2's conversion of each reading into A's units is shared among the entries for parts that move (Part 4). Part 1 takes each entry in A's units, as A3.1 states it.
4. Law (T) through a closed surface at a finite distance at a moment when parts move, beyond the first term. The headline does not use it: it uses the force at infinite distance, which the observation gives at every moment.

No rule is offered in their place.

## Lean

| Statement | Lean name | State |
|---|---|---|
| S1 | `Part1Curvature.clock_rate_between_two_places` | proved |
| S1 | `Part1Curvature.clock_rate_from_work_integral` | proved |
| S2 | none: carried as `hcurv` | HOLD (Mathlib gaps) |
| S4 | `Part1Curvature.curvature_balances_kinetic_amount` | proved |

`#print axioms`: each of the three depends only on propext, Classical.choice and Quot.sound. No sorry, no admit, no axiom declaration. The file's sha256 is `b96e6fb0…c1a9e`.

## The premise of general relativity it touches

This was written after the derivation, with no comparison of equations. His printed law of conservation gives the clocks and rulers an energy of their own (25 November 1915, (8) with (8a)). That is the denial of H1 (Document 5). Here the balance is the arrangement's potential energy, which the curvature reads (S4 (iii)). The observation that decides is the one Document 5 names: whether an instrument registers a distant change at its moment, or only after the light-time.
