# Candidates for the two mapping documents, from the textbook check of premise 2

18 December 2026. Written by Claude (the lead) from Codex's comparison (gpt-6.3-astra, effort high; run `premise2_textbook`; the whole reply is `trial1\premise2\codex_check_v0.1\REPLY_textbook.md`). **Nothing here is placed in `ideas.json` or `requirements.json`.** A mapping entry is written only from the author's words or from what is on file; these are candidates waiting on his word. The author asked for the comparison (msg_2152): "ask Codex to tell us if the math agrees/disagrees with textbook physics. I think some of it will disagree, and we need to update out textbook physics accordingly."

## The result

42 items of `PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.1.md`: 29 agree with textbook physics, 9 agree in a special case, 4 the textbooks are silent on, 0 disagree. Codex's sentence: "There are no unconditional contradictions among the 42 M items when their stated hypotheses and definitions are retained."

The lead has read the tally, the list of mathematics with no textbook counterpart (the reply's part A) and the list of boundaries (part C). Parts B and D and the 42 item blocks have NOT been read by the lead yet, and no finding of the textbook check has had a second check.

## Where our mathematics leaves textbook physics (the reply's part C, six boundaries)

| | Ours | The textbook's | The exact difference |
|---|---|---|---|
| C1 | M2b: steps both ways in t | the tested formula steps only forward in t | the two cannot hold for one table (M2c says so) |
| C2 | any step table U | a closed system's step K keeps the total: K†K = 1 | our setting allows K = 2·1 |
| C3 | the two-way step in t, ½(Vⁿ + V⁻ⁿ) = Re(Vⁿ) | every step in t keeps the total | (Re Vⁿ)†(Re Vⁿ) = cos²(H·nε/ℏ), equal to 1 for every n only when every eigenvalue of V is +1 or −1; for V = i·1 the two-way step at n = 1 is 0 |
| C4 | a real wave of M12 | (none) | real and "the same at −t as at t" are different conditions: φ = 2 sin(Et/ℏ) |
| C5 | M13c's flow between neighbouring places | the conserved flow −(2/ℏ)·Im(conj(ψ_a)·H_ab·ψ_b) | they differ for a general real symmetric H |
| C6 | M11c: the step back in t is V⁻¹, factor e^{+iEε/ℏ} | the textbook's relativistic two-point function at a negative time, factor e^{−iE\|t\|/ℏ} | equal only when Eε/ℏ is a whole multiple of π |

C3 and C6 are the two that bear on the author's premise that the wave is a standing wave in t. Both rest on choices of the lead's in M9a and M11c (the two-way sum with equal factors; the step back as V⁻¹), not on the author's words.

## Mathematics of ours with no textbook counterpart (the reply's part A, in short)

Steps both ways in every coordinate, t and the internal ones included (M2b, M11b); a factor for each turn in each coordinate (M5a) and what would fix it (M5b); the three parts of the wave that carries its direction (M6); "standing" as "one trip leaves it as it is" for every trip (M7d) and as "the same at step −n as at step n" (M9b, M9c); a collapse as one point of all coordinates (M8); the walk in t with a turn factor (M11c); the real wave of M12 and M13 taken as the wave itself.

## For the requirements document

Two requirements of the textbook that our general setting does not carry, each a candidate entry: (1) the step of a closed system keeps the total (K†K = 1); (2) two waves that differ by one common phase are the same state, so a real wave φ = ψ + conj(ψ) is not fixed by the state: under a common phase α it becomes φ·cos α − χ·sin α with χ = ℏH⁻¹φ′.

## Added from the second comparison (version 0.3 of the mathematics; run `premise2_v03_textbook`; reply `trial1/premise2/codex_check_v0.3/REPLY_textbook.md`)

49 items: 33 agree, 9 agree in a special case, 5 silent, 2 disagree. The two "disagree" are two false clauses of the lead's in M11c and M13c, both corrected in version 0.4; they are errors of mathematics, not places where our physics leaves the textbook's. The new section (M16a to M19b): five agree, M19a agrees in a special case, M17a silent.

Three more boundaries, from the reply's part C3:

| | Ours | The textbook's | The exact difference |
|---|---|---|---|
| C7 | M16b: the step back in t is the same table V as the step forward | going back in t undoes the step: V to the power −1 | equal exactly when V² = 1 |
| C8 | M19b: a part may close over k trips, factor μ with μ^k = 1 | a single-valued wave on a closed direction: μ = 1 | for μ = e^(2πi/k), k ≥ 2, the first holds and the second fails |
| C9 | M6: the parts of the wave for the directions are added and then squared | a direction label that is not observed: the squares are added | the difference is 2·Σ Re(Ψ_d·conj(Ψ_e)) over pairs of directions |

C7 and C8 are the two places where the author's answers of 18 December (msg_2153, msg_2154) leave textbook physics: the round trip in t that does not undo itself, and parts whose wavelength closes only over several trips.

## After the second check (a Claude checker, Opus 5.5; its report is `trial1/premise2/SECOND_CHECK_textbook_findings_2026-12-18.md`)

159 of Codex's findings checked: 120 confirmed, 39 confirmed in part, none wrong. Every formula and small instance it recomputed came out right. The textbook places it names are from memory; none was read at a source.

**Corrections to the table above.**
- C4: the textbook does have a side: its reversal of time, and its statement that a common phase is not observable. The document's waves 2·cos and 2·sin are one textbook state.
- C7: the difference is exact against the textbook's evolution run backward (the step undone). The textbook's time-ordered two-point function of its relativistic theory steps back with the same factor as forward, as M16b does. So M16b agrees with that textbook form and leaves only the other. The line "C7 and C8 are the two places where the author's answers leave textbook physics" is too strong for C7; and the mathematics file does not say that the author chose M16b.
- C8: exact against a single-valued wave with one value at each place. Textbook physics already has parts that close over two turns and not one: a half-whole spin (factor −1 after one turn, observed with neutrons in 1975) and the sign change round a crossing of two energy surfaces; and waves made to close with a set phase. So k = 2 is in the textbooks; M18 at k = 2 has that form.

**Five more boundaries, none in Codex's replies.**

| | Ours | The textbook's | The exact difference |
|---|---|---|---|
| L1 | M9b: the same at step −n as at step n | reversal of time: for a real ψ₀, Φ at −n is the conjugate of Φ at n | Φ₋ₙ = Φₙ only when V²ψ₀ = ψ₀ |
| L2 | M17a with M16b: stable for a trip in t means V^(2n)ψ = ψ | adding one number E₀ to every energy changes nothing that can be observed | under H → H + E₀ the stable waves change; so do the two-way odds of M9a and the real wave of M12 (instance: odds (1, 0) become (0, 1), while the forward-only odds stay (½, ½)) |
| L3 | M11c: steps ½V and ½V⁻¹ in t | a step keeps the total | the total after N steps with τ = 1 is C(2N, N)/4^N, which is 3/8 at N = 2 and tends to 0 |
| L4 | M3d with t among the coordinates: odds over events | odds over places at a fixed t; t is not an outcome | bears on M8, a collapse as one point of x, y, z, t |
| L5 | M12: a real wave φ = ψ + conj(ψ) | for a real wave the textbook's conserved amount of its relativistic wave equation is zero | the second-order equation keeps ‖φ‖² + ‖ℏH⁻¹φ′‖² |

L2 and L4 rest on the author's own words (stable as "a round trip leaves the wave as it is", msg_2153 and msg_2154; "At every collapse, the wave function is at on place in x,y,z,t", msg_2150). L3 rests on the lead's choice of the two factors ½.

**A textbook counterpart of the turn factor (M5a), from the checker's memory, not read at a source:** the textbook's sum over zig-zag paths for a particle in one direction of space gives each turn the factor i·ε·m·c²/ℏ and each straight step the factor 1 (Feynman and Hibbs, problem 2-6); it keeps the total only as ε goes to 0, and the form that keeps it exactly has the ratio −i·tan(m·c²·ε/ℏ) of turn to straight.

## The standing-wave axiom against textbook physics (Codex run `standing_wave_v01_textbook`; reply `trial1/premise_standing_wave/codex_check_v0.1/REPLY_textbook.md`; no second check yet)

14 items: 10 agree, 3 agree in a special case (N4, N5a, N5b), 1 silent (N9a, which joint trips are closed paths), 0 disagree. Codex's sentence: "No unconditional mathematical contradiction is established by the supplied items." Two boundaries from its part C:

| | Ours | The textbook's | The exact difference |
|---|---|---|---|
| W1 | N1: a wave exists for a trip when Cψ = ψ exactly | a wave and the same wave times a number of size 1 are one state | for Cψ = e^(iθ)ψ with θ not a whole number of turns, ours says Cψ ≠ ψ, and the textbook says the state after the trip is the state before |
| W2 | N6: the reading is a whole number of units, J = n·s | the textbook's oscillator, its action taken at its exact energies: ℏ·(n + ½) | a half unit; in the textbook it comes from a factor at each of the two turning points |
