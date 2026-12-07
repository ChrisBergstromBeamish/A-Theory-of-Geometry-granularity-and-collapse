**State (Sunday 6 December 2026, started 18:03 PST, written 18:18 to 18:23 PST, by `date`).** DONE: the derivation (template T1) of the registration floor ε, steps 1 to 5 of the brief, with the author's addition of msg_1474 (A4 against ε, section 5). THEORY_COMMON's read-first list as the brief names it: `PHYSICS_RULES.md` items 7 to 14, `GR_PROMPT.md` (whole), `specs\THEORY_STEP_BRIEFS.md` (whole, its three standing additions included), `specs\PRE_PROOF_GATE.md`. Checks: `scripts\eps_floor_checks.py`, 31 checks, 31 PASS (exact arithmetic with sympy; one comparison at 60 digits with mpmath), output `scripts\eps_floor_checks_output.txt`. One Lean card (statement only): `TR\proof_cards\R675_registration_floor_of_window.md`. No Lean written, no `lake`; no page, SPEC, register, object file (`LEDGER_*.json`), FROZEN, registry or Lean file changed. Not independently checked yet (next: CHECK-EPSILON-FLOOR, template T2). `DERIVE-SHARED-TICK.md` is not on disk (searched `TR\docs\objects-framework\derive\`: only DERIVE-T); nothing here rests on it, and the one reading that needs a shared moment (W2, section 6.4) says so.

# DERIVE-EPSILON-FLOOR · The registration floor ε from Granularity's smallest transition: an action over each observer's own window; how every observer reads another's floor; where general relativity's merge stops holding

TR = `TR\`; GR = its parent folder. Sources read for this task, beyond the read-first list: `library\COLLAPSE_LIST_FOR_THE_AUTHOR.md` (question 9 and the head of the list); rows C58 and G44 (`library\LEDGER_COLLAPSE.json`, `LEDGER_GRANULARITY.json`); `library\CENTRAL_INSIGHTS_v0.8.md` insights 29, 30, 67, 73; register rows R056 CAPS, R168 (JOIN-1), R649 ONE-CLASS, R672 UG-2, R675 EPS-FLOOR, R835 IX-1 (`plan\OPEN_PROOFS_REGISTER.json`); `docs\cosmo-closure\derive\EDGE_CLOCK.md` (whole); `docs\collapse-minimum-step\SPEC.md` (lines 1 to 218: the premise table, 3.1 to 3.6, the cards); `docs\object-granularity\derive\DERIVE-TICK.md` (sections 0, 1, 8.4, 8.5, 9, 10, by heading); `docs\units-distance-velocity\SPEC.md` (3.6, by search) and `derive\DERIVE-UNITS-A2.md` (its results 1 to 8 and steps 7 to 10, by search); the registry v0.9 (whole; entries 2.6 and 2.7 added at 18:08 PST) [Fix C1]; the scratch Lean `LEAN\patterns_codex2\check_derive_tick\CheckTick.lean` (the statements of `zero_energy_floor`, `class_floor_zero`, `duo`, `duo_facts`, `class_tick_attained`, `pure_time_five_fourths`, `class_floor_strict`) and the declaration list of `derive_tick\DeriveTick.lean`; the author's words named in section 1 at their archive files; Pound and Rebka 1960, page 340, read at the page image on disk (`LEAN\patterns\evidence\_fetched\PR\page340_render.png`), with `LEAN\patterns\reports\unified\axioms_premises\OBSERVATIONS_v0.1.md` lines 60 to 78 and `library\CHECK-ANCHORS.md` (by search) for its place on file. The first paper was not opened. No Downloads folder was opened or listed.

---

## 0. The answers, step by step

1. **ε from Granularity's smallest transition (DERIVED in its form, on named premises).** Granularity's smallest transition is an action, one whole unit ħ (A1 at n = 1, anchored by registry 3.1). An action alone gives no energy floor: for every packet and every positive energy, a packet with the same action and the same shares has a smaller energy (EF-1, general). What gives the floor is the Collapse's comparison with its threshold (A3, A4) read over a window: if an observer O registers a packet only through a pure-time passing step at its own place within a duration T_O on its own clock, then **O registers no energy below ε_O = κ(η_max,O)·ħ/T_O**, where κ(η) is a pure number fixed by the threshold: **κ(0) = π/2 exactly** (a bound for every packet, attained by the two-mode packet with modes at 0 and π/T_O), and for 0 < η < 1, **(1 − η)/κ_c ≤ κ(η) ≤ (π/2)(1 − η) < arccos η** [Fix C4] (the middle end attained by a named packet, the lower end reached as η → 1, with (5/4)(1 − η) carried in Lean; so κ(η) is strictly below arccos η at every 0 < η < 1, and the arccos packet attains a floor, not the least floor). This is the inequality of the minimum collapse step read the other way: E·|t| ≥ κ(η)·Q gives the least step from the cap E_cap and the floor ε from the window T (EF-3). The author's form ε = ħ/T_H (msg_317) is this form, with κ a pure number of the Collapse.
2. **Energy or action (DERIVED).** The floor's content is an action: ε_O·T_O = κ(η_max,O)·ħ, the same number on every clock. Its form is an energy, ε_O = κħ/T_O, and, for observers of one threshold (one κ), every difference between their floors is a difference between their windows (in general, of κ(η_max)/T) [Fix C7]. Three statements carry the answer at full strength: (a) a condition on a quantum's own action sets no edge anywhere, because the share keeps every quantum's action and shares (EA-2); (b) an action condition with each observer's window sets the registration edge: P registers a quantum exactly when its least passing time, stretched by 1/s on P's clock, lies within P's window (EA-3); (c) the edge is one for observers of different clock rates exactly when their windows are one number on A's clock, and each observer's own exactly when their windows are one number on each own clock, and for different clock rates the two exclude each other (`clock_map` (X) with ħ replaced by κħ). So "an edge in whole units of action is one edge for every observer" (insight 30) holds only where the window paired with the action is one number on one clock for every observer; insight 30 is sharpened, not set aside.
3. **How ε reads across observers (DERIVED for the conversion; the value decided by the window).** Every observer reads another's floor exactly as it reads that observer's rest amounts: P on a platform reads O's floor as (f_O/f_P)·ε_O, O's window as (f_P/f_O)·T_O, and the floor's frequency ε_O/ħ by the same factor as O's clocks; an observer moving across O's platform at O's place reads it γ·ε_O; the action κħ is the same number for every reader (on platforms, DERIVED; in motion, on SHARE-M). The author's sentence, "relativity also effects ε the same way it effects clock, mass and scale", made exact (every reader's reading of O's floor in one fixed proportion to its reading of a clock of one make at O's place, the same proportion for every O), holds **exactly when ε is one number in every observer's own units (D8)**, given that clocks of one make read one own rate (ONE-RATE for that make). With it, each observer's registration edge is its own: one for observers exactly where the integral of f · dr between them, the work that changes the motion included, is zero.
4. **The merge (physics item 8).** [Fix C11, C6] General relativity holds, for a black hole, the boundary of what can reach an observer who stays outside to the end as one surface of the spacetime, derived from the metric alone, the same for every such observer and for light of every frequency: the frames' different values are merged into one surface (general relativity also has boundaries that are each observer's own, for an accelerated observer and in an expanding universe; the merge in focus is the black hole's). Light of every frequency follows the same paths and is shifted by the same fraction, with no least value; general relativity states no least registrable energy (the continuum), and its description of what an observer outside the one surface sees rests on that. Every local quantity of a make reads one own value at every place (its local premise, GR3). Where they stop holding: the continuum stops holding exactly where an observer's window is finite and its threshold keeps a margin below one (ε > 0); and once ε > 0, the local premise applied to a floor of a make gives each observer its own registration edge, [Fix C6] so general relativity's local premise and one registration edge for every observer exclude each other wherever the clock rates differ: the one surface is not the edge of what observers register there. General relativity does not hold one registration edge; it takes its one surface as the edge of what an observer sees through GR-C, and the burden is on that. The one surface as the edge of what can reach an observer at every energy is not tested by ε (7.3). The deciding observation: the smallest own energy (or the longest own period) registered by detectors of one make at different clock rates: one number with D8; in inverse proportion to the clock rates under one registration edge for every observer (W2; GR-L expects W1's outcome for detectors of a make) [Fix C6]. Not on file for the floor itself. On file and read at its source: Pound and Rebka 1960, for a registration energy of one make (the absorber's frequency of maximum absorption): read as R*·f^p in A's units, **p = 171/164 ± 17/164**; [Fix C5] one own number (p = 1) lies 7/17 (printed ratio: 1/2) of their rms statistical deviation away; it excludes p = 0 for a registration energy of a make (171/17 = 10.0588235294117647…, or 21/2 on the printed ratio, of their rms statistical deviation), and with it one registration edge for every observer built on a floor of a make; p = 1 is general relativity's own printed prediction, so the experiment is no test between general relativity and this account. The page's own ratio: "(Δν)exp/(Δν)theor = +1.05 ± 0.10" (page 341): p = 1 at 1/2 and p = 0 at 21/2 of its error. 171/17 = 5.13/0.51 is the net shift's distance from zero. For ε it decides only on the reading that ε's window is a duration of the observer's make.
5. **What follows.** EPS-FLOOR (R675): derived in form, not a "just is" candidate; what is not yet understood is the window T_O (what fixes it, and on whose clock it is one number). CAPS (R056) and ONE-CLASS (R649): the cap and the window are the two caps of one inequality; ONE-CLASS and D8 are statements of one kind. JOIN-1 (R168): E_cap/ε = E_cap·T/(κħ), a pure number the same for every reader. UG-2 (R672): its premise D8 becomes a statement on the window; `clock_map` holds with κħ (one line). IX-1 (R835): its registration statement is derived as the window statement, quantum by quantum. A4 (msg_1474): a different property from ε, one of the three things ε is made of; a positive floor on the classes that reach frequency zero needs exactly its margin η_max < 1 (section 5).

---

## 1. The author's words (HINTS; read at their archive files, quoted exactly)

The task's own (6 December 2026, msg_1473, `GR\chris_words\msg_1473_2026-12-06_epsilon_frame_dependent_like_clock_mass_scale.txt`), answering item 1 of the open list, after quoting the session's recommendation ("My recommendation: derive ε from Granularity's smallest transition, anchored on Planck's constant. The derivation would show whether the floor is one of energy or of action. The observation that could decide it is comparing the smallest energy observers register at different clock rates."):

> Yeah, and I think you'll find that it's dependent on the frame of reference. I feel like that's important.
>
> What I mean is that relativity also effects ε the same way it effects clock, mass and scale.

The addition (6 December 2026, msg_1474, `GR\chris_words\msg_1474_2026-12-06_collapse_compares_logic_life_needs_a_next_step.txt`), on folding A4 into this derivation:

> Agreed, but I don't know if we can derive them, this is more just like logic.
>
> For example, life can't exist if there isn't a next step. So, if collapse is allowed to choose that, then life can't exist.

(His second paragraph is about A8, a next step exists; it is not touched here.)

The smallest transition (3 December 2026, msg_1241), quoting the session's three words "the smallest transition" from the registration statement "a quantum registers exactly when its energy in the observer's units is at least the smallest transition":

> This is held by granularity and collapse. You can reference these object and say that we will be releasing a manuscript abou them in the near future

The anchor (20 November 2026, msg_317): "ε is anchored at ħ/T_H. It connects planks constant to the big bang."

Planck's constant across frames (17 November 2026, msg_139): "It's what the math says. Planck's constant stays the same in every frame This is what we observe when we use the the ruler the photon uses. But, the ruler the photon uses changes .compared to the ruler from the far observer's frame. So, the photon will see growing granularity until it's impossible to make a single observation."

The two surfaces, first the causal boundary for a photon. The author (16 November 2026, msg_127): "My memory says that for a photon, the event horizon is independent of photon energy because the decrease in energy as a percentage of the f.dr and is independent of the energy." (His word for that boundary is the one this project replaces with "causal boundary".) And the registration edge (18 November 2026, msg_151): "Then, it's a simple planks constant to show that we stop being able to observe particles as they become too red shifted, and a change of rulers." And (msg_151): "no the big bang isn't the start of the universe, it's the start of the observable universe."

W-0051 (17 October 2026, as EDGE-CLOCK section 1 quotes it): "I'm happy to accept that the observable universe (radius cT_H) corresponds to the smallest possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest."

Physics item 7: each of these says where to look. The mathematics below carries every result; where a result meets a hint, section 7.4 says how, with the premises first.

---

## 2. Notation and the class

- A **packet** as an observer O reads it on its own clock (DEFINITION, from MS and DERIVE-TICK section 2): coefficients b_j over any mode measure μ (finite, countable or continuous), frequencies ω_j ≥ 0; action Q = ∫|b_j|²dμ, energy E = ∫ω_j|b_j|²dμ, shares p_j = |b_j|²/Q; the pure-time pairing A(0, t) = ∫p_j e^{−iω_j t}dμ. A **pure-time passing step at η** is a delay t with |A(0, t)| ≤ η.
- O's class: threshold η ≤ η_max,O < 1 (A4, A7), cap E ≤ E_cap,O (A6), and, introduced here, a **window T_O**: the longest duration, on O's own clock, of one registration (REG-WINDOW, P6).
- **κ(η)**: the infimum, over every packet and every pure-time passing step at η, of E·|t|/Q. For one packet P, κ_P(η) = E·t_P(η)/Q with t_P(η) its least pure-time passing delay (attained where a passing step exists: `least_step_attained`, DeriveTick).
- **ε_O**: the infimum of the energies of the packets O registers (O's floor, in O's own units).
- Clock rates in A's units: φ_O = f(x_O) on a platform, f/γ in any motion (`moving_observer_reads`). A is the observer at infinite distance (DEFINITION of A's units). The share of a quantum at P: s = σ·c_P/φ_P (Document 6, 6.6 (I4) (ii)), σ = f(x_S) for a sender still on a platform at x_S.
- **The class of every statement here:** every observer (any index set, each on a platform or in any motion below C at its place, each with its own clock, rulers, threshold, cap and window: N observers, N places, N clocks); every packet over every mode measure; every arrangement of energy (N bodies of arbitrary shape, entering only through f); every positive ħ, T, E_cap and every 0 ≤ η < 1. No place is singled out; there is no difference between inside and outside L, and L enters no statement. No approximation is made in any load-bearing step.

---

## 3. Premise table and law list

| # | Premise | Label | Where it acts |
|---|---|---|---|
| P1 | The standing-wave axiom; s = ħ (AN-1); A1: Q = nħ, n ≥ 1, for a complete packet | AXIOM (msg_1047); A1 DERIVED through `calibrated_packet` with K-X.7 UNTRACED and CAL OBSERVED as the anchor (registry 3.1) | every floor |
| P2 | A2: E = ∫ω_j\|b_j\|²dμ, every ω_j ≥ 0 | DERIVED on each named free positive-frequency family; UNTRACED for an interacting pattern | every floor |
| P3 | A3: the Collapse compares the packet with its translate (the pairing) | REGISTRY 2.7 (v0.9, 6 December 2026; msg_1475, msg_1476): "It compares a wave with itself one step before and one step after"; its measure, the pairing, X-20 [Fix C1] | every passing step |
| P4 | A4: a registered change has \|A\| ≤ η ≤ η_max,O < 1 | UNTRACED; HINT msg_1474 ("more just like logic"); section 5 | every floor; section 5 |
| P5 | REG-PURE (with P6): O registers a packet exactly when it has a pure-time passing step at a threshold η ≤ η_max,O at O's own place, on O's own clock, with \|t\| ≤ T_O (the "if" direction carries ε_O as an equality, EA-3's "exactly when" and section 5's "only if"; with the "only if" direction alone, EF-2 gives ε_O ≥ κ(η_max,O)ħ/T_O). Registrations through steps with x ≠ 0 (registry 2.2's passing successors in space) are outside it [Fix C3] | DEFINITION of "registers" here (A3 and A4 read at the observer); UNTRACED as physics | EF-2, EA-3 |
| P6 | REG-WINDOW: every registration by O is completed within a duration T_O < ∞ on O's own clock | UNTRACED; its value NOT FIXED; what fixes it is not yet understood (section 6.4) | EF-2 onward |
| P7 | A3.2 with the clock step (an energy at O is f_O·E in A's units; ω_A = f_O·ω with the same shares) | AXIOM (A3.2); DERIVED (`clockStep_from_conservation`, from A3.1 and A3.2) | section 7; EA-2 |
| P8 | An observer in motion: clock rate f/γ; every amount γ times the platform's reading | PROVED, review pending (`moving_observer_reads`); special relativity at a place, IMPORT reduced | section 7 |
| P9 | The share's form s = σ·c_P/φ_P; σ = f(x_S) for a still sender | DERIVED (Document 6, 6.6 (I4) (ii)), the boost an IMPORT reduced | EA-3, section 7.3 |
| P10 | SHARE-M: each mode's action the same for readers in relative motion at a place | HYPOTHESIS, UNTRACED (light along the motion: SR-L26) | the motion clauses only |
| P11 | D8: ε one number in every observer's own units | HINT (msg_151, msg_139, msg_175 item 8, with D3 DEFINITION); SA-4 holds it as DEFINITION | tested here; no DERIVED step uses it |
| P12 | ONE-RATE: a quantity of one make reads one own value at every place | UNTRACED in general; not given by A3 with the standing-wave axiom (DERIVE-UNITS-A2, step 7); OBSERVED for the resonance of iron 57 at Pound and Rebka's precision through P14, and for the clock makes of Chou 2010 and Bothwell 2022 [Fix C8] | sections 6.4, 7.4 |
| P13 | ε = ħ/T_H (msg_317, W-0051) | HINT | section 4.4 |
| P14 | The γ ray of a still arrangement keeps its energy in A's units along its path | DERIVED (A3.1, A3.2; Document 6, 6.6: σ = f(x_S)) | section 8.3 |
| P15 | Pound and Rebka 1960, net shift −(5.13 ± 0.51) × 10⁻¹⁵ against −4.92 × 10⁻¹⁵ predicted (page 340) | OBSERVED, through their temperature correction and a Doppler conversion linear in the speed (the moving clock, IMPORT reduced) and the Earth taken as still (IMPORT reading) | section 8.3 |
| P16 | General relativity's premises GR-M, GR-C, GR-L (section 8.1) | IMPORT, comparison side only, never a premise | section 8 |
| P17 | Integrals, logarithms, arccos, limits; Mathlib | mathematics | throughout |

Uses of conservation: A3.1 and A3.2 through the clock step (P7), the share (P9) and P14; A3.3 is not used; A3.4 enters only in reading W2, as the moment shared by the observers (section 6.4).

**Law list.**

| Law met | Label | What rests on it | Verdict |
|---|---|---|---|
| A3, A4 (the Collapse's comparison and its threshold) | UNTRACED | every passing step; every floor | on the author's law list already (OPL-0055, OPL-0056); A4's place, section 5 |
| REG-WINDOW (a finite window for each observer) | UNTRACED, new here | the floor's existence and value | to the author's law list; three readings in 6.4, none adopted |
| REG-PURE | a definition of "registers" | EF-2, EA-3 | listed |
| D8 | HINT | nothing DERIVED here; the derivation reduces it to a statement on the window (6.3) | on the author's law list already |
| ONE-RATE | PREMISE | 6.4 (W1), 7.4 | on the list (DERIVE-UNITS-A2) |
| Special relativity at a place (γ, the boost) | IMPORT reduced | the motion clauses of 7.2 | on the author's list through M-4 |
| SHARE-M | UNTRACED | the motion clause of EA-2 | on the list (`collapse-minimum-step` a8) |
| GR-M, GR-C, GR-L | IMPORT, comparison side | nothing | examined in section 8 |

No law is offered to be imposed (physics item 10). Where the derivation stops, section 10 says what is not yet understood.

---

## 4. Step 1: ε from Granularity's smallest transition

### 4.1 EF-1. Granularity's smallest transition alone sets no energy floor (a general counterexample)

**Statement.** For every packet P over any mode measure, every λ > 0: the packet P_λ with every frequency λ·ω_j and the same coefficients has the same action Q and the same shares, energy λE, and pure-time pairing A_λ(0, t) = A(0, λt), so every pure-time passing step of P at t is one of P_λ at t/λ. Hence for every e > 0 there is a packet with action nħ (any n ≥ 1, so with the smallest transition itself, n = 1) and energy below e.

*Proof.* Q and the shares do not involve the frequencies; E is linear in them; the phase of each mode is ω_j t, so scaling ω by λ is scaling t by λ (script E4a to E4c; DERIVE-TICK's script L1). Take λ < e/E. ∎

*What it shows.* The smallest transition is an action, ħ. It reads the same number on every platform clock (DERIVED: A3.2 with the clock step, DERIVE-TICK section 9). An action has no energy until it is divided by a duration. So the floor ε, an energy, needs a duration, and that duration is the window of 4.2. *Carrier on file:* this is GC-4 (i) of `collapse-minimum-step` (g2 of `granularity-the-grain` at d = 1, every λ > 0) read with λ < 1: cited, no new proof.

### 4.2 EF-2. The floor over a window

**Statement (every observer, every packet, every mode measure).** Let 0 ≤ η ≤ η_max,O < 1 and T_O > 0. Every packet with Q ≥ ħ and E > 0 that has a pure-time passing step at η with |t| ≤ T_O has

  **E ≥ κ(η)·Q/|t| ≥ κ(η_max,O)·ħ/T_O, with κ(η) ≥ (5/4)(1 − η).**

So, on P5 and P6, **O registers no energy below ε_O = κ(η_max,O)·ħ/T_O**, and ε_O ≥ (5/4)(1 − η_max,O)·ħ/T_O.

*Proof.* `pure_time_five_fourths` (CheckTick, scratch, checked by CHECK-DERIVE-TICK): every pure-time passing step at η of every packet with Q, E > 0 has (5/4)(1 − η)·Q/E ≤ |t|. Rearranged, E·|t| ≥ (5/4)(1 − η)·Q. With Q ≥ ħ, |t| ≤ T_O and 1 − η ≥ 1 − η_max: E ≥ (5/4)(1 − η_max)·ħ/T_O (script E1: the difference is a polynomial with nonnegative coefficients in the nonnegative excesses). The same reading of `class_floor_strict` at cap := E gives it in one line. κ(η) is nonincreasing in η (a larger threshold admits more delays), so the least floor over the class is at η_max,O. ∎

### 4.3 EF-3. The pure number κ, exactly where it is known

- **κ(0) = π/2 exactly.** Lower end: `zero_energy_floor` (CheckTick) at ω_lo = 0: every zero of A(0, t) has (E/Q)·|t| ≥ π/2. Attained: the two-mode packet `duo`(ħ, 0, Δ) has Q = ħ, E = ħΔ/2 and A(0, t) = (1 + e^{−iΔt})/2, zero at t = π/Δ (`duo_facts`); at Δ = π/T_O its zero is at T_O and its energy is (π/2)·ħ/T_O (script E2). So at η_max,O = 0, **ε_O = (π/2)·ħ/T_O = h/(4T_O)** exactly where O's class admits modes at 0 (as an infimum, the optical domain) and at π/T_O; on a class whose least frequency ω_floor is positive (every internal space on file, DERIVE-TICK section 10 item 2) the floor is at least ħ·ω_floor besides.
- [Fix C4] **0 < η < 1: (1 − η)/κ_c ≤ κ(η) ≤ (π/2)(1 − η) < arccos η.** Lower end: (5/4)(1 − η) in Lean; (1 − η)/κ_c from 1 − cos x ≤ κ_c·x for x ≥ 0, κ_c = max (1 − cos x)/x, and it is reached as η → 1 (the two-mode packet at 0 and Y/T, tan(Y/2) = Y). Middle end attained by the packet with share (1 + η)/2 at frequency 0 and (1 − η)/2 at π/T_O (E·T_O = (π/2)(1 − η)ħ; T_O its least passing delay). The packet `duo`(ħ, 0, 2·arccos(η)/T_O) attains E·T_O = ħ·arccos η, a floor above the least: |A(0, t)| = |cos(Δt/2)|, equal to η at T_O, with E·T_O = ħ·arccos η (script E3a to E3c; DERIVE-TICK T2, the band floor attained by half the action at each end, `family_attains_ae`). The two ends are consistent for every η in [0, 1]: (5/4)(1 − η) ≤ √(2(1 − η)) ≤ arccos η (script E3d: the first is w(32 − 25w)/16 ≥ 0 for w = 1 − η ≤ 1; the second is cos x ≥ 1 − x²/2 at x = arccos η). By hand, the lower end sharpens to (1 − η)/κ_c, with 1/κ_c = 1.3800501396893009480056300032072293857094039304015 (50 digits shown; CHECK-DERIVE-TICK addition A-1; script E3f recomputes it from tan y = 2y). The exact value of κ(η) for 0 < η < 1 is not derived (DERIVE-TICK 8.5 says the same of the least step where the cap binds).
- **κ(η) → 0 as η → 1** (the upper end arccos η → 0; script E3e). This is section 5's point.

### 4.4 What the form is, and msg_317

The floor is **an action divided by the observer's window**: ε_O·T_O = κ(η_max,O)·ħ. The anchor is Planck's constant (registry 3.1); κ is a pure number fixed by the Collapse's threshold; T_O is the window. The author's "ε is anchored at ħ/T_H" (msg_317) is this form with κ in place of 1: κ = 1 exactly lies in the reach of a threshold with 1 − κ_c ≤ η_max ≤ 1 − 2/π, that is 0.275388646223291524261009546474 ≤ η_max ≤ 0.36338022763241865692446494651 (30 and 29 digits shown) [Fix C4] (a necessary range from the bounds of 4.3 only; script E11 computes the older range with cos 1, the check's script F1 this one); at η_max = 0 the factor is π/2. Which duration T_H is, the form does not say: section 6.4.

### 4.5 One inequality, two floors (the minimum step's cap and the registration floor)

E·|t| ≥ κ(η)·Q is one inequality between an energy and a duration on one clock. Bounded in energy by the cap E_cap,O, it gives the least step in time, τ ≥ κ(η_max)·ħ/E_cap,O (`class_floor_strict`; the minimum collapse step's floor (1 − η_max)ħ/E_cap with its factor 5/4). Bounded in duration by the window T_O, it gives the floor in energy, ε_O = κ(η_max)·ħ/T_O. So **the minimum step and the registration floor are the two faces of one action floor**, and the cap and the window are its two caps. The registration edge's depth for O, E_cap,O/ε_O = E_cap,O·T_O/(κħ), is a pure number, the same for every reader of O (both energies convert by one factor: script E9).

**State of step 1.** DERIVED in its form (EF-1, EF-2, EF-3) on P1 to P6, every step carried by a statement on file (scratch, checked) or by exact arithmetic. What is not derived: the window T_O itself (P6, section 6.4), A3 and A4 (P3, P4: section 5), and κ(η) at 0 < η < 1 beyond its two ends.

---

## 5. Step 1b (msg_1474): is A4's distinguishability the same property as ε?

**No: they are different properties, and one is an ingredient of the other.**

- **A4 is a pure number on the pairing; ε is an energy each observer reads in its own units.** A4 says a registered change has |A| ≤ η ≤ η_max < 1. The pairing is the same number on every platform clock (`retime_pairing`, SO-READ 3.2 (i)) and every phase is the same number in relative motion at a place (`boost_phase`): A4 holds for one reader exactly when it holds for every reader. ε_O is an energy, converted between readers by f and γ (section 7). [mathematics on P3, P4, P7, P8]
- **ε is A4 read through the smallest transition over a window.** ε_O = κ(η_max,O)·ħ/T_O: A4 supplies η_max, Granularity supplies ħ, the window supplies T_O (4.2, 4.3).
- **A4's margin is exactly what a positive floor needs on the classes that reach frequency zero.** For every class that admits the two-mode packets with modes at 0 (as an infimum) and at every small positive Δ (the optical domain on file): **ε_O > 0 holds exactly when T_O < ∞ and η_max,O < 1.** If: EF-2. Only if: without a finite window, EF-1 gives no floor; without a margin (thresholds reaching up to 1), the attained upper end ħ·arccos(η)/T_O goes to 0 as η → 1 (script E3e), so the floor is 0. On a class whose least frequency ω_floor is positive (every internal space on file), a positive least energy ħ·ω_floor exists without A4; it is the class's least energy, not a floor set by registration. [mathematics on P1 to P6]
- **What is not derived, and where his "logic" stands.** A4 itself is not derived here from the Geometry, Granularity or the Collapse, and nothing here forces it. The mathematics separates two parts of it. "A registered change differs from the state before" (|A| < 1 for each registered change) is what the words "registers a change" say: the author's "this is more just like logic" holds of this part. That part alone gives no positive floor: with each change distinguishable but the thresholds of the class reaching up to 1, the infimum is 0 (the last bullet). The **uniform margin** η_max < 1 over the class is more than the words say, and it is exactly what a positive registration floor needs. So A4's margin stays UNTRACED (on the law list, OPL-0056), with this equivalence as its content: on the optical domain, the margin and a positive floor (with a finite window) come together or not at all. Nothing is offered to close it (physics item 10).
- [Fix C2] **Registry 2.7 (v0.9) and A4.** Entry 2.7 holds that a configuration the Collapse registers "does not interfere with its own past and its own future", and leaves to this derivation whether that carries A4. The interference term of the configuration with its translate at relative phase φ is 2·Re(e^{iφ}A), zero at every φ exactly when A = 0. Read so, every registered change has A = 0: A4 holds with η_max = 0, κ = π/2 for every observer, and ε_O = (π/2)ħ/T_O = h/(4T_O) exactly, attained. Read as "distinguishable" only (\|A\| < 1 for each change), it gives no uniform margin, and the equivalence above applies. The entry's words do not say which; nothing here chooses.

---

## 6. Step 2: energy or action

### 6.1 EA-1. The floor's content is an action, the same on every clock

ε_O·T_O = κ(η_max,O)·ħ with both factors on O's own clock. ħ is one number on every platform clock (DERIVED: A3.2 with the clock step; DERIVE-TICK section 9); κ is a pure number of the pairing; so the product is the same number for every observer on a platform of one threshold [Fix C7], and every reader's reading of O's floor times its reading of O's window is κħ (script E6a). In relative motion at a place, ħ is one number exactly when SR-L26's scale is 1 (`planck_fixes_scale`), and each mode's action is kept on SHARE-M (P10).

### 6.2 EA-2. A condition on a quantum's own action sets no edge anywhere

The share s carried by a quantum from its sender to a receiver multiplies its energy and every frequency by one factor and keeps its action and its shares (A3.2 with the clock step on platforms: P7, P9; script E4a, E4b), and every passing delay of the quantum is divided by s (E4c). So for every n, the condition Q ≥ nħ holds at every receiver or at none: **no registration edge can be set by a quantum's own action.** The product of its energy and its least passing delay is the same at every receiver (E4d). This is the mathematics behind msg_127's memory for the causal boundary ("the decrease in energy as a percentage ... is independent of the energy"): what the share changes, it changes in proportion. [DERIVED on P7, P9; in motion, on P10]

### 6.3 EA-3. The edge is set by the action over the receiver's window

For every quantum of own energy E0 at sending, with its own least product κ_q·Q_q = E0·t_q (t_q its least pure-time passing delay at the receiver's threshold, on its sender's clock; κ_q ≥ κ(η), Q_q ≥ ħ), every receiver P with window T_P and share s:

  **P registers it exactly when t_q/s ≤ T_P, that is exactly when E0·s ≥ κ_q·Q_q/T_P** (script E5: the two conditions have one sign).

So the quantum leaves what P registers where its least passing delay, stretched by 1/s on P's clock, no longer lies within P's window: msg_139's "the photon will see growing granularity until it's impossible to make a single observation", in mathematics. D8's form "E0·s ≥ ε_P" is the case of the least quanta, κ_q·Q_q = κ(η_max,P)·ħ; every other quantum has its own edge, set by its own invariant product (IX-1's "the edge for each quantum ... depends on E0", carried quantum by quantum). For a still sender on a platform and P on a platform, the edge lies at ln(f_P/f_S) = ln(E0·T_P/(κ_q·Q_q)): the logarithm of an action ratio, the quantum's own energy times P's window over its least product. [DERIVED on P3 to P7, P9]

### 6.4 EA-4. The window decides; what fixes the window is not yet understood

With ε_i = κħ/T_i in each observer's own units and φ_i·ε_i in A's units (script E7, `clock_map` with ħ replaced by κħ, one line):

- **one own floor for observers i and j (D8)** exactly when κ_i/T_i = κ_j/T_j: their windows are one number on each own clock (with one κ);
- **one registration edge for i and j** exactly when φ_i·ε_i = φ_j·ε_j: T_i/φ_i = T_j/φ_j, their windows are one number on A's clock;
- **for φ_i ≠ φ_j the two exclude each other.**

So the question "energy or action" has this answer at full strength: **the floor is an action in what it is and an energy in where it acts; whether one floor or one edge serves observers of different clock rates is decided by the window alone, and by nothing in the action.** Three readings of the window are on file; none is derived from the three objects, and none is chosen here:

| Reading | The window T_O | What it gives | Premise and label |
|---|---|---|---|
| W1 | a duration of a given make on O's own instruments: a constant of O's class, as E_cap,O and η_max,O are | ε_O a constant of the class; one own number for observers of one make exactly where ONE-RATE holds for the window's make (D8); each observer's own edge | REG-WINDOW as a class constant (UNTRACED) with ONE-RATE (PREMISE; not given by A3 with the standing-wave axiom, DERIVE-UNITS-A2 step 7) |
| W2 | O's own time since one moment shared by the observers (msg_317's "connects planks constant to the big bang"; W-0051's T_H read as the time since the start) | for observers whose clock rates in A's units have not changed since that moment, T_O = φ_O·t_A, so φ_O·ε_O = κħ/t_A for every one: one floor in A's units and one registration edge for every observer, which general relativity does not hold (script E8) [Fix C6]; ε_O in own units in inverse proportion to φ_O | the moment shared (A3.4's at once; which time carries it: DERIVE-T, the onset observations; DERIVE-SHARED-TICK not on disk); HINT reading of msg_317, UNTRACED |
| W3 | the depth of O's own registration edge on O's own clock, φ_O·τ_O (msg_151: "the start of the observable universe"; EDGE-CLOCK's P-ID) | a fixed point: the edge sets the window and the window sets the edge; one own floor exactly when φ_i·τ_i is one number (EDGE-CLOCK (O4)); for observers receding toward infinite distance, on EDGE-CLOCK's named premises, no one window and the floors go to zero ((O5)) | P-ID, UNTRACED |

**Insight 30, sharpened.** "Action reads the same on every clock ... so any edge Granularity sets in whole units of ħ is one edge for every observer". What the mathematics gives: an edge set by a quantum's own action is no edge (6.2); an edge set by an action with a window is one edge for every observer exactly when the windows are one number on A's clock (W2 for observers whose clock rates have not changed), and each observer's own when the windows are one number on each own clock (W1 with ONE-RATE). The insight's dichotomy (energy floor own, action edge shared) becomes one statement about the window. Reported for the insights file; not edited (the brief).

**State of step 2.** DERIVED (EA-1 to EA-4) on P1 to P10. Not yet understood: what fixes the window, and so which reading holds; the observation of section 8.2 decides between W1 and W2.

---

## 7. Step 3: how ε reads across observers

### 7.1 Observers on platforms (A3.2 with the clock step)

For all observers O and P on platforms, every arrangement: P reads O's floor as **(f_O/f_P)·ε_O**, O's window as **(f_P/f_O)·T_O**, and the floor's frequency ε_O/ħ by the factor f_O/f_P, the factor by which P reads every clock of O (script E6a, E6b). A reads O's floor as f_O·ε_O. The action κħ is the same number for every reader (EA-1). The window's own length C·T_O reads on P's rulers as O's rulers do: the same number in A3.2's change of units, with the comparison speed converted (SO-READ 3.2 (i): `units_change_step`, `retime_floor`), and within the bridge's factors along a relative motion (3.2 (ii), (iii)). [DERIVED on P7; the rulers on SO-READ, scratch, checked]

### 7.2 Observers in relative motion

An observer moving across O's platform at O's place has the clock rate f/γ and reads every amount of O's platform γ times (`moving_observer_reads`): it reads O's floor as **γ·ε_O**, exactly as it reads O's rest amounts. In A's units, an observer P in any motion holds its floor at φ_P·ε_P = (f_P/γ_P)·ε_P. The window's action content, read through the phase, is the same number on SHARE-M (P10). [on P8, IMPORT reduced; P10 for the action clause]

### 7.3 What it gives for each observer's registration edge

P registers a quantum of own energy E0 sent from x_S exactly when E0·s ≥ ε_P (for the least quanta; 6.3 for every quantum), s = σ·c_P/φ_P. In A's units: **E0·σ·c_P ≥ φ_P·ε_P.** So each observer's edge is set by its own floor as A reads it, φ_P·ε_P: P and Q have one edge exactly when φ_P·ε_P = φ_Q·ε_Q (`clock_map` (S)). With D8 (W1 with ONE-RATE), φ_P·ε_P = φ_P·ε, and P and Q have one edge exactly where φ_P = φ_Q: **exactly where the integral of f · dr between them, the work that changes the motion included, is zero** (`clock_map` (I); `fdrBetween`); each observer's edge lies at ln(f_P/f_S) = ln(E0/ε) below it (platforms, a still sender). Under W2, one edge for every observer whose clock rate has not changed. ε sets the registration edge only, never each observer's own surface, the causal boundary, which holds for every quantum's energy (insight 67; JOIN-1 is where the two meet).

### 7.4 The author's sentence, made exact

"relativity also effects ε the same way it effects clock, mass and scale." Every reader converts a clock of O, a rest amount of O and O's floor by one factor (7.1, 7.2): in that sense, **in every reading, relativity affects ε exactly as it affects O's clocks, rest amounts and rulers** (DERIVED, the conversion law). What the sentence adds is a statement on values: a clock of one make reads one own rate at every place (that is what "relativity affects the clock" means: each clock runs at its own rate and every other reader converts it), and a rest amount of one make reads one own value. Made exact: **every reader's reading of O's floor stands in one fixed proportion to its reading of a clock of one make at O's place, the same proportion for every O.** The reading factor cancels, so the proportion is ε_O/ν_O in O's own units (script E12a); with ν_O one own number (ONE-RATE for the clock's make) it is one number exactly when ε_O is: **the author's sentence is D8** (W1 with ONE-RATE). Under W2 the proportion is one number only where the clock rates agree (E12b): W2 makes ε "dependent on the frame of reference" in own units (ε_O ∝ 1/φ_O), but not "the same way" as clocks: under W2 every observer reads every other observer's floor as the same number as its own.

**Alarm check (physics item 7: a conflict with a hint is an alarm).** None: the mathematics holds his sentence exactly in reading W1, with ONE-RATE; it does not derive W1. With his sentence, by `clock_map` (X), the observers' registration edges are their own, and one registration edge for every observer stops holding wherever the clock rates differ: the one surface is not the edge of what observers register there (section 8) [Fix C6].

**State of step 3.** The conversion law: DERIVED (platforms, on A3.2 with the clock step; motion, on P8 with P10 for the action). The values: decided by the window (6.4). His sentence: equivalent to D8, DERIVED as an equivalence (given ONE-RATE for the clock's make).

---

## 8. Step 4: the merge (physics item 8)

### 8.1 General relativity's premises, as general relativity holds them (IMPORT, comparison side)

- **GR-M (the merge).** [Fix C11] For a black hole, the boundary of what can reach an observer who stays outside to the end is one surface of the spacetime, derived from the metric alone, the same for every such observer and for light of every frequency: the frames' different values are merged into one surface (general relativity also has boundaries that are each observer's own, for an accelerated observer and in an expanding universe; the merge in focus is the black hole's). This is the step in focus (physics item 8).
- **GR-C (the continuum).** [Fix C11] Light of every frequency follows the same paths and is shifted by the same fraction, with no least value; general relativity states no least registrable energy, and its description of what an observer outside the one surface sees rests on that: what an observer receives is fixed by the light's paths alone, the same for every energy. In this project's terms, GR-C sets ε = 0.
- **GR-L (the local premise; GR3, its local position invariance).** Every clock, and every local quantity of a given make, reads one own value at every place: "every clock at one place runs at one rate, whatever it is made of" (GR3, as the units SPEC 3.6 quotes it), with the same make reading the same at every place.

### 8.2 Where they stop holding

1. **GR-C stops holding exactly where an observer's window is finite and its threshold keeps a margin below one** (EF-2 with section 5): there ε_O > 0, and every quantum whose stretched least passing delay exceeds the window is not registered (EA-3). The edge this sets lies at a finite integral of f · dr, depends on the quantum's energy and its invariant product, and is a second surface beside each observer's causal boundary, which does not depend on the energy (insight 67). Merging "what an observer receives" into the light-path boundary is the step that GR-C carries and the mathematics here does not.
2. [Fix C6] **Once ε > 0, GR-L and one registration edge for every observer exclude each other wherever clock rates differ.** GR-L, applied to a floor of a make (W1), gives one own floor for every observer (D8); by `clock_map` (X) observers whose clock rates in A's units differ then have different registration edges. So one registration edge for every observer needs a floor that is not of a make: the window taken from one moment on each own clock (W2), the cosmic time that insight 73 names under E6. **The burden is on GR-M read with GR-C** (the one surface taken as the edge of what an observer sees; one registration edge would need the one shared moment of W2), not on the observer-own floor: the own floor follows from general relativity's own local premise.
3. **Exactly where the observer-own floor departs from one registration edge for every observer** [Fix C6]**:** between observers i and j with I(i, j) ≠ 0 (the integral of f · dr between them, the work that changes the motion included): there, with D8, their registration edges differ; where I(i, j) = 0 they share one (`clock_map` (I), with κħ).

### 8.3 The observation that decides, and the one on file

**The deciding observation (named).** The smallest own energy registered, or the longest own period registered, by detectors of one make held at different clock rates (or one on a platform and one moving across it at the same place). With D8 (W1): one number for every detector. Under one registration edge for every observer (W2; GR-L expects W1's outcome for detectors of a make) [Fix C6]: in inverse proportion to their clock rates in A's units (φ_P·ε_P one number). Not on file for the floor itself (searched: the catalog's insights 29, 30, 67, 73; `OBSERVATIONS_v0.1.md`; the anchors files: no observation of a floor at two clock rates).

**On file, read at its source: Pound and Rebka 1960 (Phys. Rev. Lett. 4, page 340, the page image on disk).** Their words: "The negative signs mean that the γ ray has a frequency lower than the frequency of maximum absorption at the absorber." "If the frequency-shift inherent in our source-absorber combination is not affected by inversion of the relative positions, the difference between shifts observed with rising and falling γ rays measures the effect of gravity. All data collected since recognizing the need for temperature correction, yield a net fractional shift, −(5.13 ± 0.51) × 10⁻¹⁵." "The shift observed agrees with −4.92 × 10⁻¹⁵, the predicted gravitational shift for this "two-way" height difference."

What it is, in this derivation's terms: the absorber's frequency of maximum absorption is **a registration energy of one make** (iron 57 in source and absorber). Write that energy, read in A's units at a place of clock rate f, as R*·f^p: p = 1 is one own number at every place (GR-L, D8's kind), p = 0 is one number in A's units (which one registration edge for every observer would need of a floor of a make, and which general relativity does not hold) [Fix C5]. The γ ray keeps its energy in A's units along its still path (P14), so the source emits at R*·f_S^p and the absorber takes most at R*·f_P^p; rising minus falling is −2·sinh(p·X), X = ln(f_top/f_bottom), and their printed −4.92 × 10⁻¹⁵ is the p = 1 value. Then (script E10, exact):

- [Fix C5] **p = 5.13/4.92 = 171/164 = 1.042682926829268292682926829268292682927**, their rms statistical deviation (the page: "The error assigned is the rms statistical deviation including that of independent sensitivity calibrations ...") **17/164 = 0.1036585365853658536585365853658536585366** (40 digits shown; the sinh form changes p by 9.2 × 10⁻³², below every printed digit);
- **p = 1 lies 7/17 = 0.4117647058823529411764705882352941176471 of their rms statistical deviation away;** [Fix C5]
- **p = 0 lies 171/17 = 10.05882352941176470588235294117647058824 of their rms statistical deviation away** (40 digits shown) [Fix C5].

[Fix C5] The page's own ratio: "(Δν)exp/(Δν)theor = +1.05 ± 0.10" (page 341): p = 1 at 1/2 and p = 0 at 21/2 of its error. 171/17 = 5.13/0.51 is the net shift's distance from zero. The observation fixes p − q, q the exponent of the γ ray's energy in A's units along its still path; p = 1 follows with P14 (q = 0), which general relativity also holds. p = 1 is general relativity's own printed prediction (their −4.92 × 10⁻¹⁵, Einstein 1911, their reference 2), so the observation agrees with general relativity and is no test between it and this account.

With the anchors file's g·h/C² (g = 9.796 m/s², h = 148 ft = 45.1104 m exactly, C exact): 4.916817047119368548472204816409396465893 × 10⁻¹⁵, p = 1.04335791851468820367721132295 ± 0.103725641021928067032237382983, p = 1 at 0.418005789962022453976068987433 of their rms statistical deviation [Fix C5] (30 digits shown; the value CHECK-ANCHORS gives). [Fix C10] g = 9.796 m/s² is the survey value of Bothwell's laboratory, rounded to 4 digits at its source, not the g of the tower in which Pound and Rebka worked: this line is not load bearing, and its digits are not carried.

**What it decides, at its strength.** For a registration energy fixed by a make, p = 0 (one number in A's units, which one registration edge for every observer would need of a floor of a make, and which general relativity does not hold) is excluded by an observation on file [Fix C5], and the own kind (p = 1) holds within its uncertainty. For ε, it decides only on reading W1 (the window a duration of the observer's make): it does not test W2, whose window is taken from one moment, not fixed by a make. Chou 2010 and Bothwell 2022 (clocks of one make at two heights, on disk, read at source by CHECK-ANCHORS) bear on the same p for clock frequencies; not reread here. That these readings also agree with general relativity is not a result (physics item 8); they are used here only to show which of general relativity's own premises, GR-L or GR-M, a floor of a make keeps.

**State of step 4.** DERIVED (where GR-C stops holding; the exclusion between GR-L and one registration edge for every observer once ε > 0, by `clock_map` (X): the one surface is not the edge of what observers register wherever the clock rates differ, the burden on GR-M read with GR-C) [Fix C6]; the observation that decides for the floor: named, not on file; the nearest on file: read at source, decided for registration energies of a make (p = 1, general relativity's own printed prediction; no test between general relativity and this account) [Fix C5].

---

## 9. Step 5: what follows for the six register rows and the Collapse list's question 9

| Row | Before | What follows here (at its strength) |
|---|---|---|
| **R675 EPS-FLOOR** | owed derivation; JUST IS candidate or DERIVABLE | **Derived in its form:** ε_O = κ(η_max,O)·ħ/T_O, κ(0) = π/2 exactly, (5/4)(1 − η) ≤ κ(η) ≤ arccos η (EF-2, EF-3), on A1, A2, A3, A4, REG-PURE, REG-WINDOW. Not a "just is": its anchor is registry 3.1 (ħ); κ is the Collapse's threshold; what stays is the window T_O, what fixes it (not yet understood) and its value (an observation, as for E_cap). Card: R675 `registration_floor_of_window` (section 11). |
| **R056 CAPS** | owed; values NOT FIXED | NARROWED: the cap E_cap,O and the window T_O are the two caps of one inequality, E·\|t\| ≥ κ(η)·Q (4.5): the cap gives the least step, the window gives ε. Whether each class has a window is the same kind of question as whether it has a cap; the relation of E_cap to ε is E_cap/ε = E_cap·T/(κħ), a pure number for every reader (E9). |
| **R649 ONE-CLASS** | a hypothesis; an observation decides | NARROWED: ONE-CLASS ((1 − η_max)/E_cap one own number) and D8 (κ(η_max)/T one own number) are statements of one kind: ONE-RATE for a class constant (6.4, W1). Pound and Rebka decide that kind (p = 1) for a registration energy of a make (8.3); the floor and the cap themselves are not observed at two clock rates. |
| **R168 JOIN-1** | frozen; its physics waits on EPS-FLOOR and R056 | NARROWED: Λ_x/R(x) = E_cap/ε = E_cap·T/(κħ): the physics that would supply it now needs the two caps, E_cap and T, and no separate ε; the ratio is the same number for every reader of the observer (E9). |
| **R672 UG-2** | proved in scratch; its premise D8 waits on EPS-FLOOR | NARROWED: D8 becomes "κ(η_max)/T one number in every observer's own units" (6.4); msg_317's ε = ħ/T_H is derived in form with κ (4.4); every theorem of `clock_map` holds with ħ replaced by κħ > 0 (ONE-LINE substitution). |
| **R835 IX-1** | owed derivation, on D8 | NARROWED: IX-1 (i), "P registers it exactly when E0·s_γ ≥ ε", is derived as the window statement t_q/s ≤ T_P, quantum by quantum (EA-3), with D8's form the case of the least quanta; the edge at W/C² = ln(E0/ε) holds on D8 (W1); under W2, one edge for the observers whose clock rates have not changed. |

**The Collapse list, question 9** ("Is this something that just is, or should we look for its derivation from the Geometry, Granularity or the Collapse?"). Answer from the mathematics: derived from Granularity (its smallest transition, ħ) and the Collapse (its comparison and threshold, A3 and A4), over a window; not a "just is". What it still waits on: the window T_O, which no object on file fixes (REG-WINDOW: what fixes it is not yet understood); A3 and A4 themselves (UNTRACED); and the one observation of 8.3, which decides between W1 (each observer's own floor and edge, the author's sentence) and W2 (one floor in A's units and one registration edge for every observer, which general relativity does not hold) [Fix C6].

---

## 10. What is not yet understood (exact statements; nothing offered to close them)

1. **The window.** What fixes T_O, the longest duration of one registration on O's own clock: a constant of O's class (W1), O's own time since one shared moment (W2), or the depth of O's own edge (W3). No statement on file derives any of them from the Geometry, Granularity or the Collapse.
2. **κ(η) for 0 < η < 1.** [Fix C4] Known between (1 − η)/κ_c (reached as η → 1; (5/4)(1 − η) in Lean) and (π/2)(1 − η) (attained), strictly below arccos η; its exact value is not derived.
3. **A3 and A4's margin** (section 5): the margin η_max < 1 is exactly what a positive floor needs on the optical domain; it is not derived.
4. **ONE-RATE for the window's make** (W1's premise): not given by A3 with the standing-wave axiom (DERIVE-UNITS-A2 step 7); Pound and Rebka bear on it for a registration energy of iron 57.
5. **The shared moment** (W2's premise): which time carries "at once" (DERIVE-T; the onset observations), and DERIVE-SHARED-TICK (not on disk).
6. **Motion:** SHARE-M for the action clause of 7.2 and EA-2 (P10).

---

## 11. The Lean obligations: the minimum-chain audit (msg_1441) and one card

| Statement | Verdict | Why |
|---|---|---|
| EF-1 (no floor from ħ alone) | ALREADY | GC-4 (i) of `collapse-minimum-step` (g2 at d = 1, every λ > 0), read at λ < 1 |
| EF-2 (the floor over a window) | ONE-LINE | `class_floor_strict` at cap := P.E, or `pure_time_five_fourths` rearranged, with \|t\| ≤ T |
| EF-3 at η = 0 (κ(0) = π/2, bound and attainment) | ONE-LINE | `zero_energy_floor` at ω_lo = 0; `duo_facts` at Δ = π/T |
| EF-3 upper end at η (attained ħ·arccos(η)/T) | ONE-LINE | `family_attains_ae` with `duo`(ħ, 0, 2·arccos(η)/T) |
| EA-2 (the share keeps action and shares; delays divided by s) | ONE-LINE | SO-READ's `retime_pairing` (every action and share the same number); the scaling identity of g2 |
| EA-3 (registered exactly when t_q/s ≤ T_P) | ONE-LINE | EA-2 with the definition of t_q |
| EA-4 (the window decides; exclusion) | ONE-LINE | `clock_map` (D8), (S), (X), (I) with ħ replaced by κħ > 0 |
| Section 5's equivalence (positive floor ⟺ finite window and margin, on the optical domain), with the packaging of EF-2 and EF-3 as R675's one statement | **WRITE (S)** | R675 asks for ε "in mathematics as a property of the two objects"; no statement on file names the window floor or gives the limit at η → 1; a composition of the calls above with one limit, no new mathematics |
| The Pound and Rebka exponent | not Lean | arithmetic on printed values (script E10) |

The card: `TR\proof_cards\R675_registration_floor_of_window.md` (statement only, the form of `specs\PRE_PROOF_GATE.md`'s last section). Gate (this deriver's reading): G1 PASS (R675's claim); G2 general (every mode measure, every ħ, T, η_max < 1; no number in a hypothesis but those the mathematics produces: 5/4, π/2, arccos); G3 to G4 PASS (no place); new general proofs N = 1 (the composition), S = 0, worked examples W = 0, toy calculations T = 0.

---

## 12. Unfounded objections, each with the place that answers it (the standing addition of 6 December, 00:13 PST)

1. *"ε is just ħ/T_H; nothing is derived."* The form is derived with its pure number κ, exact at η = 0 (π/2) and bounded otherwise, from the smallest transition and A4 (4.2, 4.3); EF-1 shows ħ alone gives no floor.
2. *"An action floor is one for every observer, so the edge is one."* A quantum's own action sets no edge at all (6.2); an action over a window sets one edge only where the windows are one number on A's clock (6.4).
3. *"The floor must be one number in A's units, as general relativity's surfaces are."* That is W2, and it needs the window taken from one shared moment; with general relativity's own local premise (GR-L) applied to a floor of a make, the floors are each observer's own (8.2 item 2). The burden is on GR-M read with GR-C (the one surface taken as the edge of what an observer sees; one registration edge would need the one shared moment of W2) [Fix C6].
4. *"Frame dependence of ε contradicts one ħ in every frame."* ħ is one number on every platform clock (EA-1); every difference between floors is a difference between windows (6.4).
5. *"Pound and Rebka only confirm general relativity, so they decide nothing."* [Fix C9] Agreement is not the result; with P14 they decide p for a registration energy of a make: p = 1, general relativity's own prediction, and p = 0 at 171/17 (printed ratio: 21/2) of their rms statistical deviation. So one registration edge for every observer cannot be built on a floor of a make. They bear on ε only on W1, and they do not decide between this account and general relativity.
6. *"A4 is logic, so ε follows from logic."* The logical part (|A| < 1 per change) gives no positive floor; the uniform margin is what a positive floor needs, and it stays UNTRACED (section 5).
7. *"The floor is the threshold η."* η is a pure number on the pairing, the same for every reader; ε is an energy each observer reads in its own units (section 5, first bullet; insight 29's "not the threshold η").
8. *"The registration edge is the causal boundary."* ε sets the registration edge only; each observer's own surface holds for every energy (7.3; insight 67).

---

## 13. Strength of each statement (physics item 9)

Nothing here is written weaker than its carrier. EF-1, EF-2, EF-3's ends, EA-1 to EA-4, the conversion law and the equivalence of 7.4 are stated as derived, each with its premises. Where a statement is conditional (W1, W2, W3; the motion clauses on P10), the condition is named as a premise and not as a doubt. Where a result could be read as weaker than a hint: the author expects frame dependence "the same way" as clocks, rest amounts and scales; the mathematics gives it as an exact equivalence with D8 (7.4) and does not derive W1 from the three objects; that is the state of the window (10.1), not a caveat on his sentence. No result is set against a hint of his (7.4's alarm check).

---

## 14. For the author (plain words; not load bearing)

Granularity's smallest step is a unit of action, ħ: an energy multiplied by a time. On its own it sets no lowest energy, because a wave can carry one unit of action at any energy if it is slow enough. What sets the lowest energy an observer can register is how long the observer has to register one change: the floor is ħ, times a pure number fixed by how distinct a change must be, divided by that time. So the floor is an action in what it is and an energy in where it acts. Every observer reads another's floor exactly as it reads that observer's clocks and rest amounts. Your sentence, made exact, says each observer's floor is the same in its own units, like a clock of one make; the mathematics shows that this gives every observer its own edge of what it registers, and that one shared edge would need the time to be taken from one moment on everyone's clock instead. [Fix C6] So general relativity's single surface cannot be the edge of what observers register wherever clocks run at different rates: its own premise that a thing of one make reads the same everywhere gives each observer its own floor. General relativity does not hold one registration edge for every observer; it takes its single surface as the edge of what an observer sees, and the burden is on that. What would settle it is the lowest energy that detectors of one make register at different clock rates. [Fix C5] The nearest observation on file, Pound and Rebka's, shows that an absorption energy of one make behaves the way your sentence needs. General relativity predicts the same shift they measured: their page prints its own ratio, 1.05 ± 0.10, which agrees with general relativity's own printed prediction of 1, so the experiment does not decide between the two accounts, and it is not evidence against general relativity. Its 171/17 (about ten) of their deviations is the shift's distance from zero. What is not yet understood is what fixes each observer's time to register.

---

## 15. Scripts, checks, and what was not done

- `scripts\eps_floor_checks.py`, output `scripts\eps_floor_checks_output.txt`: 31 checks, 31 PASS (18:16 PST). E1 to E12 as cited above. One check was corrected before it passed: E5's expected positive factor was first written as κħ/(t0·T_P) instead of κħ·s/(t0·T_P) (an error in the script's expectation, not in the mathematics: the ratio is positive either way).
- `GR\project\tools\check_words.py` on this file and on the card (18:22 PST): 0 in our own sentences (after ten rewordings: two file names of the object lists, the author's msg_127 quotation marked with "The author (", "horizons" in general relativity's premise, four uses of "counted", one "rule" in section 14); 5 in the author's quoted words ("mass" in msg_1473, "event horizon" and "horizon" in msg_127, kept as he wrote them). `check_numbers.py`: APPROX 1 ("No approximation is made", section 2); CHOICE 23, each read: statements over every pair or set ("all observers", "different clock rates"), the names "the three objects", "two surfaces" (insight 67's), and "one surface", "one metric" (general relativity's premise as it holds it); VALUE 21, each read: a file version (v0.8), the mathematics' own numbers (n = 1, d = 1, ε = 0 for GR-C), and the source digits and full-precision results of 4.3, 4.4 and 8.3, with digits shown stated.
- Not done: no Lean (none written; the card is a statement); no independent check (T2 owed).

---

## 16. Corrections applied

Applied Sunday 6 December 2026, 18:46 to 18:54 PST (by `date`), from `docs\object-granularity\reviews\CHECK-EPSILON-FLOOR.md` (C1 to C11), in the checker's words, each marked [Fix Cn] where the check places it; nothing else changed. The text before the fixes: `DERIVE-EPSILON-FLOOR.before_fix.md` (beside this file) and `TR\proof_cards\R675_registration_floor_of_window.before_fix.md`. Two corrections narrow a claim (C5, C6; physics item 9, said in so many words below); C1, C2 and C4 strengthen; C3, C7 to C11 correct without weakening.

- **C1.** Row P3: A3 labelled REGISTRY 2.7 (v0.9), no longer UNTRACED; the sources line reads the registry v0.9. Not placed by the check, left as written: the law list's "A3, A4 ... UNTRACED", section 9's "A3 and A4 themselves (UNTRACED)", section 10 item 3 and the card's Anchor.
- **C2.** Section 5, a new bullet (a strengthening): entry 2.7 read as no interference term at any relative phase gives A = 0, so A4 holds with η_max = 0, κ = π/2 for every observer, and **ε_O = (π/2)ħ/T_O = h/(4T_O) exactly, attained**; read as "distinguishable" only, it gives no uniform margin. Which reading holds, the entry's words do not say.
- **C3.** Row P5 written in both directions (with P6): ε_O as an equality, EA-3's "exactly when" and section 5's "only if" stand on the "if" direction; registrations through steps with x ≠ 0 named as outside it. Every result kept.
- **C4.** 4.3, section 0 item 1, section 10 item 2 and 4.4 (a strengthening): (1 − η)/κ_c ≤ κ(η) ≤ (π/2)(1 − η) < arccos η, the middle end attained by the unequal-share pair, the lower end reached as η → 1; the range for κ = 1 narrowed to 1 − κ_c ≤ η_max ≤ 1 − 2/π; the card's optional conjunct (iv′). Not placed by the check, left as written: section 9's R675 row, which still states the bracket (5/4)(1 − η) ≤ κ(η) ≤ arccos η (true, and looser).
- **C5 (a narrowing, claim 4b).** What was narrowed: "one own number at 7/17 σ, the merge at 171/17 σ" with "standard error(s)", "It decides against the merge for registration energies of a make" and "the merge's kind (p = 0)", in section 0 item 4, 8.3 (its terms, its three bullets, the g·h/C² line, "What it decides"), the State of step 4 and section 14. They now say: the error is their rms statistical deviation; the page prints its own ratio, +1.05 ± 0.10 (p = 1 at 1/2, p = 0 at 21/2 of its error), which agrees with general relativity's own printed prediction p = 1, so the experiment is no test between general relativity and this account; it excludes p = 0 for a registration energy of a make, and with it one registration edge for every observer built on a floor of a make; 171/17 = 5.13/0.51 is the net shift's distance from zero; the observation fixes p − q, and p = 1 rests on P14 (q = 0), which general relativity also holds. Why: the page prints −4.92 × 10⁻¹⁵ as "the predicted gravitational shift" and its agreement; general relativity's one surface predicts nothing for this experiment, and p = 0 is a premise general relativity does not hold; the page names its error "the rms statistical deviation including that of independent sensitivity calibrations". Where derived: 8.3 (script E10; the check's H1 to H5).
- **C6 (a narrowing, claim 4a).** What was narrowed: "general relativity's local premise and its one surface exclude each other wherever the clock rates differ. The burden is on the one surface" (section 0 item 4), "GR-L and GR-M exclude each other" and "The burden is on GR-M (and on the one cosmic time it needs)" (8.2 item 2), and the same statement in 6.4's W2 row, 7.4's alarm check, 8.2 item 3, 8.3's "Under the merge (W2)", the State of step 4, section 9's question 9, objection 3 and section 14. They now say: general relativity's local premise and **one registration edge for every observer** exclude each other wherever the clock rates differ, so the one surface is not the edge of what observers register there; general relativity does not hold one registration edge; the burden lies on GR-M read with GR-C (the one surface taken as the edge of what an observer sees); the one surface as the edge of what can reach an observer at every energy is not tested by ε (7.3). General relativity's premises are stated as it holds them (C11's words, in section 0 item 4 too). Where derived: 8.2 item 2 by `clock_map` (X), whose SameEdge is the registration edge set by ε, and 7.3 (ε never sets the causal boundary). Why: that mathematics carries the exclusion for the registration edge, and general relativity's one surface, as general relativity holds it, is the edge of what can reach an observer at every energy, which ε does not test. The narrower wording assumes no premise of general relativity; the earlier wording assumed general relativity holds one registration edge, which it does not. The burden stays on general relativity's premise (GR-C and the identification). Left as written: the title's "where general relativity's merge stops holding" (titles are not edited in the first pass).
- **C7.** Section 0 item 2 and 6.1: the one-κ condition (in general ε_i/ε_j = (κ_i/κ_j)(T_j/T_i)); a condition 6.4 already carries, and with C2's zero reading it holds for every observer. Not placed by the check, left as written: objection 4's "every difference between floors is a difference between windows (6.4)".
- **C8.** Row P12: ONE-RATE labelled UNTRACED in general, OBSERVED for the resonance of iron 57 (through P14) and for the clock makes of Chou 2010 and Bothwell 2022. Not placed by the check, left as written: "PREMISE" in the law list and in 6.4's W1 row.
- **C9.** Objection 5 in the check's words.
- **C10.** The check's second option: the g·h/C² line kept and labelled not load bearing (g is Bothwell's laboratory's, rounded to 4 digits at its source); its own sentence "This calculation is load bearing for the sentence below and is carried at full precision" taken out, since the label states the opposite.
- **C11.** 8.1, GR-M and GR-C in the check's words (and section 0 item 4's restatement, under C6).
- **Scripts.** C4 and C5 touch computed lines, so the derivation's script was run again (18:48 PST, unchanged, sha256 begins bca415c3318fa345): `scripts\eps_floor_checks.py`, 31 checks, 31 PASS, its output identical to the stored `eps_floor_checks_output.txt`; its E3 and E11 compute the older bracket and the cos 1 range, which stay true. The new computed values (4.3's middle and lower ends, κ_c, 4.4's 1 − 2/π, 8.3's printed ratio, entry 2.7's interference term) are those of the check's `reviews\scripts\check_eps_floor.py`, run again just after it: 36 checks, 36 PASS (D2a to D5, F1, H1 to H5, I1 among them). `GR\project\tools\check_words.py` after the fixes: 0 in our own sentences on this file and on the card (8 in the author's quoted words, as before the fixes).
