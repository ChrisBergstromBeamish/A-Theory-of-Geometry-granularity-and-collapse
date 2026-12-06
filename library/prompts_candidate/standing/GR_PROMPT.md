# GR prompt: which definition of conservation is used here (version 0.1)

Written 3 December 2026 on the author's idea (a reusable prompt that says which definition of conservation Einstein used, what it covers, and which definition every computation here uses). Installed on his yes of the same evening. Rule 13 of the physics rules points here. The files it names by a short path (`doc2`, `doc3`) are in the working folder `GR-Dec 3` on the Desktop (`GR-Dec 3`). When a proof named below changes its state, this file is brought up to date; it is changed only on the author's word otherwise. States brought up to date: 3 December 2026, 20:35 PST (the f · dr requirement is proved in Lean, `General/Circumstances.lean`; the counterexamples of `CE_I.md` are corrected after their independent check) 21:12 PST (circumstance 2: the general at-once proof is corrected after its independent check) 21:48 PST (the two counterexamples proved in Lean, `General/CircumstancesCounterexamples.lean`) and 22:28 PST (circumstance 2 proved in Lean, `General/AtOnce.lean`); 4 December 2026, 07:45 PST (the independent reviews REV-11 and REV-11B are done and their corrections applied: `General/Circumstances.lean`, `General/CircumstancesCounterexamples.lean`, `General/AtOnce.lean`; Theorem B is stated with the condition its reviewed Lean statement carries, "by more than one common acceleration"; all of it public in release v2.23.0).

**Who reads this, and when.** Every AI agent, before any work on general relativity in this project: deriving, checking, writing Lean, writing or reviewing a page. The mathematics below is load bearing. The prose only explains it. Where this file says "not yet shown", that is the state of the proofs, not a doubt about the idea: do not fill the gap with a standard result, and do not claim it either.

## 1. The definition of conservation that Einstein used

- **His test.** The source has zero covariant divergence: ∇_μ T^μν = 0. He prints it with no condition (Sitzungsberichte, 25 November 1915, pp. 845 to 847).
- **His amount.** His derivation writes the amount of energy of the source as ONE number, fixed at infinite distance and the same for every observer (1915, p. 833: "α eine durch die Sonnenmasse bestimmte Konstante"; 1916, p. 818 (69), p. 819 (70a)). He fixes it "für eine erste Näherung", and he prints the conditions of that approximation: the components of the metric differ from constants only by quantities small against 1; "v gegen die Lichtgeschwindigkeit klein"; the matter producing the field moves only slowly and derivatives in time are neglected (1916, pp. 816 to 818).
- Where the printed lines are, character for character: Document 2's exhibit (`EXHIBIT.md`) and `EXHIBIT.md`.

## 2. What that definition covers, and what it does not

| Statement | Mathematics | Lean | State |
|---|---|---|---|
| His test passes for EVERY arrangement of clocks and rulers. It cannot fail, so it cannot show that energy is conserved | for every metric g of the class and every κ ≠ 0: ∇_μ(G^μν/κ) = 0 | `gr_test_passes_every_metric` (BianchiGeneral.lean) | proved, reviewed |
| With his one number in every observer's law, the amount is conserved exactly where the clock rate is 1 | f · 𝓜 = 𝓜 on a set D exactly when f = 1 at every moment and place of D | `conservedOn_fixed_iff` (General/DoesNotImply.lean) | proved, reviewed |
| The clock rates at places a and b agree exactly when the integral of f · dr between them is zero | f(a) = f(b) exactly when ∫ g·dr/(C²f) = 0 along a path from a to b | `same_clock_iff_fdr_integral_zero` (FieldEquations/SameClock.lean), `clock_eq_exp_neg_fdr_integral_path` (AnyClock.lean) | proved, reviewed |
| An observer in motion has the clock rate f/γ, and reads every amount at γ times the reading of the observer on the platform at its place | f_O = f/γ; equal to f exactly when its velocity is zero | `moving_observer_reads` (General/Motion.lean) | proved, review pending |
| In one statement: his one number is the amount in every observer's law exactly when the integral of f · dr is zero between all objects in the frame of reference of the calculation, its own observers included | I(O, O′) = W/C² − ln(γ′/γ) = 0 between every two | `fixed_amount_conserved_iff_fdr_zero`, with the algebra for members of any index `conservedAmong_fixed_iff` (General/Circumstances.lean); derivation `CIRC_I_GENERAL.md` | proved, reviewed (REV-11B) |
| His test passes and the amount is not conserved, together | for every still arrangement, and for every arrangement that changes in time without a term joining the time and a place | `gr_test_passes_and_amount_not_conserved`, `moving_gr_test_passes_and_amount` (General/DoesNotImply.lean) | proved, reviewed |

So his definition holds only in these circumstances (the author, 3 December 2026):

1. **The f · dr requirement:** the integral of f · dr is zero between all objects in the frame of reference in which the calculation is done. A force between places breaks it. Relative motion breaks it too (the author: "This would violate the f dot dr requirement of all frames of all objects in the frame of reference that we're calculating.").
2. **Nothing changes during the time light takes between the parts** (the author: "which implies nothing can change (their can be no motion). But, let's prove it."). Derived in the general case and independently checked (`ATONCE_GENERAL.md`, corrected after `CHECK-ATONCE.md`); proved in Lean, reviewed (REV-11) (`General/AtOnce.lean`). What the derivation carries, each with its hypotheses:
   - **Theorem S:** his implication, proved as he wrote it, with no hypothesis of physics: if at every moment nothing changes during the time light takes between the parts, no part moves.
   - **Theorem B (the general counterexample):** for every law in which a change of one body acts on the others only after the time light takes, with any dependence on the present velocities, the amount of energy is not the same at every moment after a change that the earlier state does not fix, wherever that change alters, by more than one common acceleration, what the present arrangement gives the parts of another body (the condition of the Lean statement; without it Theorem B gives no failure). Its main hypothesis: only the bodies and light hold energy, with the potential energy a function of the places at that moment. That is a HYPOTHESIS, never to be written as settled: without it, an entry given to the clocks and rulers can take up the missing amount, and Einstein's printed law of 25 November 1915 has such an entry (his (8) and (8a), p. 846). Whether his entry takes up exactly that amount on a solution is not computed.
   - **Theorem B2** (independently checked, `CHECK-B2.md`): where such changes can occur in any body at any moment with outcomes in every direction, conservation of the amount of energy under a delayed law leaves no body acting on another through the potential energy (at every arrangement reached, what the present arrangement gives the parts of each body does not change as any other body moves, and gives that body no total push and no total turning); where what acts does not depend on the present velocities, no body acts on another at all; where each part responds where it is, nothing acts on anything. Without the hypothesis that what acts does not depend on the present velocities, the energy alone does not exclude a coupling that does no work (a force across the velocity): never write "nothing acts between bodies" without naming that hypothesis.
   - "No motion" follows from the circumstance itself (Theorem S), not from the conservation laws under a delay. The two circumstances do not merge into one statement: circumstance 1 at every moment ⟹ nothing moves ⟹ circumstance 2.
   - `delayed_force_changes_momentum` (HiddenStaticConstant/Damage.lean) is one arrangement: never cite it as general.

These are the same conditions that his own printed approximation names: small differences of the clock rates, small speeds, slow change.

## 3. Where his equations are valid

The author (3 December 2026): "Becauase Einstiens definition of conservation only applies to these set of circumstances, the field equations are not valid for circumstances that aren't covered by that definition of conservation."

What the proofs carry today, exactly:

- **Shown:** his test passes while the conservation laws fail (Document 1). His one fixed number breaks the conservation laws exactly where the f · dr requirement fails (Document 2; the two counterexamples of `CE_I.md`, proved in Lean, reviewed (REV-11B): `constant_runs_a_machine_that_creates_energy`, `fixed_number_balance_kept_iff_nothing_exchanged`, General/CircumstancesCounterexamples.lean). A conversion of the readings closes every pattern of energies that the clock rate closes exactly when it, divided by the clock rate, is the same at every place (the same Lean, conjunct (iii)); so any entry added beside the fixed number closes the cycles only by turning it into the variable 𝓜/f (Theorem CE-I-C of the derivation, independently checked).
- **Derived and independently checked, no Lean statement yet** (`CE_I.md`, section 3.6; check `CHECK-CE-I.md`): for arrangements in which every part is still: every solution of his equation for empty space gives each observer on a platform 𝓜/f around the whole source (his equation, and the reading of his time–time component as the clock rate, are IMPORTS on the comparison side). So a solution of his equations can be tested against the conservation laws only where something moves or changes in time.
- **Not yet shown:** any statement that a SOLUTION of his equations breaks the conservation laws (it would have to be shown where something moves or changes in time). In the textbook solution the observers on platforms hold 𝓜/f (`schwarzschild_holding_acceleration_carries_function`, a textbook case).

So, for every agent:

- Never use ∇_μ T^μν = 0 as a proof that energy is conserved, and never write that an arrangement "conserves energy because its divergence is zero".
- Never carry one number for the amount of energy from one observer to another. Never fix a constant through his first approximation.
- Never write that a solution of his equations breaks the conservation laws unless a computed result carries it. Say which of his three objects a result tests: his test, his one fixed number, or a solution.
- Agreement with general relativity is never a result and never a reason to accept or to reject a step. The burden is on general relativity's premise.

## 4. The definition every computation in this project uses

Axiom A3 of the axioms page, in full:

- **A3.1** Every form of energy is added in once, every potential energy included, and the complete amount 𝓜 is the same at every moment (`complete_amount`, General/Source.lean).
- **A3.2** A reading belongs to the observer who makes it. An energy E read at a place comes to f · E in the units of A, the observer at infinite distance, with f the clock rate at that place.
- **A3.3** Each observer's law of gravity holds the amount of energy AS THAT OBSERVER READS IT: m = 𝓜/f for an observer on a platform (for an observer in motion, 𝓜·γ/f: `moving_observer_reads`), so that f · m = 𝓜 at every moment and place (`ConservedOn`, `conservedOn_iff_law_holds_amountRead`, ConservationGeneral.lean).
- **A3.4** Momentum is conserved at every moment, and every change acts at once.

What follows from it and is used everywhere:

- The clock step, C²∇f = f·w, from A3.1 and A3.2 (`clockStep_from_conservation`, General/Clock.lean).
- The bridge between any places P and Q: Γ = exp(−W/C²), with W the integral of f · dr between them, is the ratio of the clock rates and of the amounts read, and the factor of the rulers along the relative motion (`bridge_between_two_places`, General/Scale.lean).
- The law of gravity each observer writes, with one G for every observer (`law_from_point_amount`, General/Source.lean), and conservation as a condition on the curvature of M3,1, region by region (`conserved_iff_clock_curvature_totals`, General/FieldEquations.lean).

In every computation: name the observer of every amount; convert by the clock rate (and by γ for an observer in motion) whenever an amount read by one observer is used by another; work in the general case (N bodies of arbitrary shape, N places, N clocks, no approximation); take no mathematics of general relativity as a premise. Einstein's side is stated only from his printed lines and labelled as the comparison side.

## 5. The Lean proofs

Repository: the public repository `lean-proofs` (folder `general-relativity/Proofs`); the physics proof of each is in the public repository `physics-proofs` under the same path. Each builds, rests on the three standard axioms only and has been replayed in Lean's kernel checker.

| Lean proof | File | What it proves |
|---|---|---|
| `gr_test_passes_every_metric` | BianchiGeneral.lean | his test passes for every metric |
| `every_divergence_free_source`, `fails_every_kappa_lambda` | General/DoesNotImply.lean | his law of conservation and the Bianchi identity do not give his equations |
| `conservedOn_fixed_iff`, `not_conserved_where_clock_ne_one` | General/DoesNotImply.lean | the one fixed number is conserved exactly where the clock rate is 1 |
| `gr_test_passes_and_amount_not_conserved`, `moving_gr_test_passes_and_amount` | General/DoesNotImply.lean | the test passes and the amount is not conserved, together |
| `conservedOn_iff_law_holds_amountRead`, `static_conserved_only_without_gravity` | ConservationGeneral.lean | conservation holds exactly when every observer's law holds 𝓜/f; where the one number is conserved on an open set, the clock rate is 1 and no force acts there |
| `same_clock_iff_fdr_integral_zero`, `clock_one_iff_fdr_integral_to_infinity_zero` | FieldEquations/SameClock.lean | equal clock rates exactly when the integral of f · dr is zero |
| `constant_runs_a_machine_that_creates_energy`, `fixed_number_balance_kept_iff_nothing_exchanged` | General/CircumstancesCounterexamples.lean | the two counterexamples of the f · dr requirement: a probe-and-light cycle returns σε(y − 1 + e^(−y)) with one scale σ and nothing with the variable; with one fixed number for each body's energy, a momentum balance kept on one platform is kept by observers in relative motion only when nothing is exchanged (reviewed: REV-11B) |
| `circumstance_implies_no_motion`, `delayed_law_breaks_energy`, `delayed_law_leaves_no_potential_coupling`, `delayed_law_breaks_momentum`, `at_once_from_energy` | General/AtOnce.lean | circumstance 2: the author's implication (no motion); every delayed law breaks the amount of energy; under a delay no body acts on another through the potential energy; the momentum; what acts just after a change (reviewed: REV-11) |
| `fixed_amount_conserved_iff_fdr_zero`, `conservedAmong_fixed_iff` | General/Circumstances.lean | one fixed number is the amount in every observer's law exactly when the integral of f · dr between every two observers, the work that changes the motion included, is zero (reviewed: REV-11B) |
| `clock_eq_exp_neg_fdr_integral_path`, `clock_compare_one_iff_fdr_integral` | AnyClock.lean | the clock rate from the integral of f · dr along any path |
| `clockStep_from_conservation` | General/Clock.lean | the clock step from A3.1 and A3.2 |
| `bridge_between_two_places` | General/Scale.lean | the bridge between any places P and Q |
| `moving_observer_reads` | General/Motion.lean | what an observer in any motion reads |
| `complete_amount`, `law_from_point_amount` | General/Source.lean | the complete amount; the law each observer writes |
| `conserved_iff_clock_curvature_totals`, `free_path` | General/FieldEquations.lean | conservation as a condition on the curvature; the paths |
| `own_length_surface_of_every_observer` | General/CausalBoundary.lean | each observer's own surface at a finite value of the integral of f · dr |

## When a step feels obviously right because it is standard

That feeling is the trained habit of the textbook. Stop, list the premises of the step with their labels, and check each against sections 2 to 4. If a premise is Einstein's definition (section 1) outside its circumstances (section 2), the step does not stand.
