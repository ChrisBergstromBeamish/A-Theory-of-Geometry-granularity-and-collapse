# Second check of Codex's textbook findings on the standing-wave axiom

19 December 2026. Written by Claude (a second, independent checker; not the lead).

**What was checked.** Codex's comparison of `STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.5.md` with textbook physics (`codex_textbook_v0.5/REPLY_textbook.md`, 1,765 lines; what Codex was asked: `codex_textbook_v0.5/MESSAGE_textbook.md`, its note and task). Codex's totals: 16 items; AGREES 12, AGREES IN A SPECIAL CASE 3 (N1, N4, N5a), DISAGREES 0, SILENT 0, THE DOCUMENT STATES NOTHING 1 (N9a), NOT COMPARED IN THIS RUN 0. Its list C has no entry; it gives a table of three places that are not contradictions and one further distinction.

**How.** The document was read whole first. For each item the verdict line was read, the item was worked out, and only then Codex's block was opened. As the addendum asks, every AGREES was checked (12, not a sample), with every special case, N9a, Codex's comparison of sections 0 and 2, every row of lists A, B, C and D, and its two premise tables. Numbers were recomputed in exact arithmetic (Python `fractions`, `sympy`) or at 80 digits (`mpmath`); statements about matrices were checked on random unitary matrices (`numpy`, double precision, every residual given). The scripts are kept in `check_scripts_textbook_2026-12-19/`: `check_numbers.py` (N5c, B14 and the printed numbers behind N5d) and `check_identities.py` (the identities behind N2 to N9, the special cases, and lists B and C). Every result they gave is written below.

**The earlier run.** The lead's file `..\..\mapping\CANDIDATES_from_premise2_textbook_check_2026-12-18.md` (its last section) names two boundaries, W1 and W2, from Codex's run on version 0.1. I did not read that old reply; I used the mapping file's summary of it, and only to say whether W1 and W2 still stand in version 0.5 (section 9).

**What this is not.** It does not say which side is right. Agreement with a textbook is not a result here, and a difference is not an error. Nothing in the document is weakened, changed or filled in, and no wording is proposed. "Only standing waves exist" is an axiom by the author's word; no textbook derivation is offered in its place, and why whole units is not raised. General relativity is left out; no item of this document touches it, and nothing was compared with it. No web was used: every textbook place below is from memory and could not be checked against the book. Observations called "on file" were checked in `fixing/OBSERVATIONS_ON_FILE_v0.1.md`, `fixing/readings/READ_AT_SOURCE.json` and the document's own N5d.

**Verdicts.** CONFIRMED, WRONG (with what is right), PARTLY (with which part), NOT CHECKED (with why).

**Words.** Codex's command for upright names in its formulas is not copied; names are written in plain text. No title of a source that holds a word this work does not use is copied. B is the magnetic vector of the textbook's theory of the electric and magnetic vectors.

---

## 1. Summary

**Tally: 65 findings of Codex checked. CONFIRMED 51, PARTLY 14, WRONG 0, NOT CHECKED 0.** By part: Codex's comparison of section 0 and of section 2's setting, 2 (both CONFIRMED); the three AGREES IN A SPECIAL CASE, 3 (all CONFIRMED); the twelve AGREES, 12 (all CONFIRMED); N9a, 1 (CONFIRMED); list A, 9 rows (5 CONFIRMED, 4 PARTLY); list B, 14 entries (13 CONFIRMED, 1 PARTLY); list C, 5 findings (all CONFIRMED); list D, 17 rows and its closing remark, 18 (9 CONFIRMED, 9 PARTLY); the two premise tables, 1 (CONFIRMED). Every formula and every instance in the reply came out right when recomputed. The places it names are from memory; none was read at a source.

**The PARTLY verdicts are of three kinds.** Four rows of list A give the document a claim its mathematics does not make ("universal", "unconditional", "choice"). Eight rows of list D are mathematics that the document proves in the item itself, and one more (the sum of the trips) names a textbook statement about a different object; the closing remark of list D misses the relation that makes N5d's observations a test. One place in B7 does not match the book.

**Differences that stand.** Codex's list C is right that no textbook statement contradicts the mathematics as written. Two differences stand on readings that the document leaves open (section 9):
- **Entry 1. N4 (with N5a, N6), on the reading A = ∮p dq.** The textbook's whole return factor round a closed cycle has e^{−iπ/2} at each smooth turning point; for the oscillator N4 gives −1 where the textbook gives +1, and N6 gives levels nħω above the bottom of the well where the textbook gives ħω(n + ½). This is the earlier run's W2; it still stands on this reading.
- **Entry 2. N1 (with N6, N7a, N9), on the readings that a spin turn's trip is the rotation by 2π and that Λ holds it alone.** The textbook's spin-½ wave returns from that rotation with the factor −1. Not in Codex's reply. On the reading that the closed path of the spin turn is the rotation by 4π, there is no difference.
- **The earlier run's W1** (N1 against "a wave and the same wave times a factor of size 1 are one state") does not stand as a difference on the mathematics of version 0.5 as written; it becomes entry 2 through a named trip.

| # | Finding | Verdict | One line |
|---|---|---|---|
| S0 | section 0 compared (lines 39 to 88) | CONFIRMED | Finite state space and unitary steps; the document does not normalize or identify a common factor, as Codex says. |
| S2 | section 2's setting (lines 706 to 742) | CONFIRMED | Tensor product, commuting factors, product eigenvectors. |
| N1 | AGREES IN A SPECIAL CASE | CONFIRMED | The case (a scalar wave on a closed path, single-valued) is exact; the textbook's other cases (spin ½, twisted conditions, a trip in t) are outside it; spin ½ gives entry 2. |
| N4 | AGREES IN A SPECIAL CASE | CONFIRMED | The case ("the entire return phase is the stated action divided by ħ") is exact; on A = ∮p dq it excludes cycles with smooth turning points: entry 1. |
| N5a | AGREES IN A SPECIAL CASE | CONFIRMED | J = I exactly when A = ∮p dq. |
| N2 | AGREES | CONFIRMED | Same biconditional; unitarity unused. Note on what the textbook's amplitude addition adds. |
| N3a | AGREES | CONFIRMED | Bound and zero condition recomputed exactly. |
| N3b | AGREES | CONFIRMED | Finite mean theorem recomputed; the mathematics asserts no vanishing. |
| N4a | AGREES | CONFIRMED | |
| N5b | AGREES (MODEL PREMISE) | CONFIRMED | No difference in s; the half units of entries 1 and 2 are not differences of s. |
| N5c | AGREES | CONFIRMED | ħ recomputed at 80 digits; the 29-digit display is right. |
| N5d | AGREES | CONFIRMED | The test needs the textbook's photoelectric relation (list D addition); the printed numbers against the SI's are given. |
| N6 | AGREES | CONFIRMED | Conditional on N4's factor; the textbook's half units touch N4's hypothesis, not N6. |
| N7a | AGREES | CONFIRMED | A textbook system that closes only along a combined displacement exists (a nanotube). |
| N7b | AGREES | CONFIRMED | Recomputed on random tables. |
| N8 | AGREES | CONFIRMED | A named textbook system has N8's form with u_a = u_b = −1 (a conical intersection); Codex does not give it. |
| N9 | AGREES | CONFIRMED | Including Codex's remark on inverse trips. |
| N9a | THE DOCUMENT STATES NOTHING | CONFIRMED | Codex does not offer the textbook's lattice to fix Λ. |
| A | list A, 9 rows | 5 CONFIRMED, 4 PARTLY | PARTLY: N5a, N7a, N8, N9 (claims the mathematics does not make). |
| B | list B, B1 to B14 | 13 CONFIRMED, 1 PARTLY | PARTLY: B7's place in Griffiths and Schroeter. Two textbook statements added (B15 spin ½, B16 identical parts). |
| C | list C, 5 findings | 5 CONFIRMED | Row 3 is a difference on the reading A = ∮p dq (entry 1). |
| D | list D, 17 rows and remark | 9 CONFIRMED, 9 PARTLY | PARTLY: mathematics proved in the item; the sum of the trips; the closing remark (N5d's relation). |
| P | the two premise tables | CONFIRMED | |

---

## 2. Codex's comparison of sections 0 and 2, and the three special cases

### 2.0 Section 0 (lines 39 to 88) and section 2's setting (lines 706 to 742)

- **Worked first.** Section 0: X finite and nonempty; ψ ∈ ℂ^X; C unitary, C†C = 1 (for a finite square matrix this gives CC† = 1 as well); s > 0; A real; J = A/(2π); S_R(μ) = Σ_{r=0}^{R−1} μ^r. Section 2: the wave on the product of the X_a; T_a is C_a on factor a and the identity elsewhere; the T_a commute; a product wave ψ = ⊗_a ψ_a with C_aψ_a = u_aψ_a has T_aψ = u_aψ.
- **The textbook.** A finite quantum system has states in ℂ^d with the standard inner product, and its closed-system step is a unitary matrix; a state is fixed only up to a common factor of size 1; a composite system lives on the tensor product (Nielsen and Chuang, *Quantum Computation and Quantum Information*, chapter 2, §2.2, postulates 1, 2 and 4; from memory). Codex's dictionaries d = |X|, U = C, and T_a = 1 ⊗ … ⊗ C_a ⊗ … ⊗ 1 are right; T_aT_b = T_bT_a was recomputed (residual 1.3 × 10⁻¹⁶ on random tables).
- **Note.** The document calls ψ a wave and C a trip table; nothing in section 0 says a trip is a step in t (S7's DIFFERENCE line puts a trip in t in premise 2's file). Reading C as the textbook's closed-system evolution is the dictionary's choice. Codex says as much: "The document's arbitrary real A has no unique textbook physical identification until the particular action and trip have been specified." Its remark that the document neither normalizes nor identifies vectors that differ by a common factor is right.
- **Verdict: CONFIRMED** (both).

### 2.1 N1 (DEFINITION): AGREES IN A SPECIAL CASE (lines 94 to 152)

- **(a) Worked first.** N1: for a trip table C, a wave ψ ≠ 0 exists for C when Cψ = ψ. It names the set ker(C − 1) without 0. The textbook's statements on which waves on a closed path are admitted:
  - a scalar wave on a ring of length L is single-valued, φ(x + L) = φ(x); with (C_Lφ)(x) = φ(x + L) this is C_Lφ = φ (for the angle of a wave in three dimensions, Φ(φ + 2π) = Φ(φ): Griffiths and Schroeter, *Introduction to Quantum Mechanics*, 3rd ed., §4.1.2; from memory);
  - a stationary state, Hφ = Eφ and ψ(t) = e^{−iEt/ħ}φ, comes back after a time T only up to the factor e^{−iET/ħ}, and is the same vector exactly when e^{−iET/ħ} = 1, that is ET/ħ ∈ 2πℤ, that is ET ∈ hℤ (Griffiths and Schroeter §2.1; from memory);
  - a state is fixed only up to a common factor (Nielsen and Chuang §2.2);
  - two that Codex does not give at N1: a spin-½ state comes back from a rotation by 2π with the factor −1 and from one by 4π with +1 (B15, section 6); and a wave of two identical parts of half-whole spin changes sign when the two are exchanged (B16).
- **(b) Codex's case.** "a trip representing an ordinary periodic identification of a scalar wave, with no additional return phase", C = C_L, ψ = φ. In that case the textbook's condition is N1's condition, under the dictionary "exists for C" ↔ "is a single-valued wave on the closed path". Correct. Its sentences "There is no general textbook definition of physical existence requiring Cψ = ψ for an arbitrary unitary trip table" and "Stationarity itself does not require that condition" are right; ET ∈ hℤ recomputed above.
- **(c) Is a difference hidden?** Outside the case the textbook admits waves whose factor after a closed trip is not 1: stationary states under a trip in t (not taken up in this document; premise 2's second check has it, its L2), the twisted conditions of B5, and the spin-½ factor −1 at 2π. The last is a difference on named readings (section 9, entry 2). None of them is inside Codex's stated case.
- **Verdict: CONFIRMED.**

### 2.2 N4 (MODEL PREMISE): AGREES IN A SPECIAL CASE (lines 314 to 383)

- **(a) Worked first.** N4: a wave ψ that makes a trip of action A satisfies Cψ = e^{iA/s}ψ. Section 0 gives A as a real number, and "the trip's action" has no definition in the file (S5, DIFFERENCE). So N4 says something physical only once A is named. The textbook's statements on the factor of a wave round a closed path:
  - Feynman's sum over paths gives each path the factor e^{iS[q]/ħ}, S[q] = ∫L dt (Feynman, Rev. Mod. Phys. 20, 367 (1948); from memory). That is a factor of one path, not a factor of the whole wave.
  - A component e^{ipx/ħ} of one momentum p: φ(x + L) = e^{ipL/ħ}φ(x), and ∫_x^{x+L} p dx = pL (Griffiths and Schroeter §2.4). Exact.
  - The whole return factor of a semiclassical wave round a closed cycle γ is exp(i∮_γ p dq/ħ − iπν/2), with ν the number of smooth turning points on γ plus twice the number of reflections at a hard wall; so (1/2π)∮_γ p dq = ħ(n + ν/4) (Keller, Ann. Phys. 4, 180 (1958); from memory).
  - Exact cases, recomputed (`check_identities.py`): a ring, ∮p dq = pL = 2πħn (ν = 0); a box with two hard walls, ∮p dq = 2Lp_n = 2πħn with p_n = nπħ/L (the two reflections give (−1)² = 1; ν = 4); the oscillator, ∮p dq = 2πE/ω, so I(E) = E/ω and, from the exact levels E_n = ħω(n + ½) (Griffiths and Schroeter §2.3), I(E_n) = ħ(n + ½) exactly; then e^{2πiI(E_n)/ħ} = −1 for every n (checked for n = 0 to 5), while the textbook's whole return factor e^{i∮p dq/ħ − iπ} = +1.
- **(b) Codex's case.** "a wave that returns proportional to itself and for which the entire return phase is the stated action divided by ħ", with the instance C = C_L, A = pL, s = ħ. Correct, and stated exactly. Its sentence "the textbook path phase e^{iS[q]/ħ} does not by itself imply the vector equation Cψ = e^{iS[q]/ħ}ψ" is right. B7 gives the turning-point term and the oscillator; list C (row 3) says this "supplies no contradiction with N4 or N6" because "The document supplies no identification J = I(E_n)". Right for the document as written.
- **(c) Is a difference hidden?** Yes, on one reading. With A = ∮p dq (the textbook's action of a closed path, and Codex's own dictionary at N5a, "A = ∮p dq"), N4's factor differs from the textbook's whole return factor by e^{−iπν/2}: for the oscillator e^{iA/ħ} = −1 where the textbook's factor is +1. Codex's case excludes exactly these cycles; it does not draw the difference. Section 9, entry 1.
- **Verdict: CONFIRMED.** The case is right; the difference on the reading is an addition of this check.

### 2.3 N5a (DEFINITION): AGREES IN A SPECIAL CASE (lines 429 to 462)

- **(a)** J = A/(2π). The textbook's action variable of a periodic motion is I = (1/2π)∮p dq (Landau and Lifshitz, *Mechanics*, 3rd ed., §49; several independent cycles in §52; from memory). With A = ∮p dq, J = I and the factor 1/(2π) is the same.
- **(b)** Codex: J = I, A = ∮p dq; "The textbook identification of the action with a specified cycle integral supplies additional mathematical content. Section 0 of the document gives A as an arbitrary real number." Correct. Its place §§49–50 holds the one-cycle definition (§50 adds the angle variable).
- **Verdict: CONFIRMED.**

---

## 3. The twelve AGREES

### 3.1 N2 (lines 156 to 196)

- **(a)** N2: (Σ_{r=0}^{R−1} C^rψ = Rψ for every R ≥ 1) ⟺ Cψ = ψ. Forward: every term is ψ. Back: R = 2 gives ψ + Cψ = 2ψ. The proof uses neither unitarity nor finiteness. Instance: C = 2·1 (not unitary), ψ = (1, 2, 3): ψ + Cψ − 2ψ = ψ, of norm √14 = 3.7416573867739413 (double precision).
- **(b)** Codex: the same biconditional with U = C; "Unitarity is unnecessary for this particular equivalence." Right. Places: Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume III, chapters 1 and 3 (amplitudes of alternatives add) and volume I, chapter 30 (n equal oscillators); from memory.
- **(c) Note, not a difference of the mathematics.** The textbook adds the amplitudes of alternative routes to one outcome (volume III, chapter 1) or of waves present together (n slits; the round trips of a driven cavity, Codex's B8 with ρ < 1). It does not say that the wave of a closed system is the sum of its own successive trips. In the document, that "its trips add in step" means this sum is the reading under S2 ("So 'its trips add in step' is: R trips add up to R times the wave"), in prose. N2's mathematics is the same as the textbook's.
- **Verdict: CONFIRMED.**

### 3.2 N3a (lines 200 to 249)

- **(a)** Cψ = μψ, ψ ≠ 0, C unitary give |μ| = 1; Σ_{r<R} C^rψ = S_R(μ)ψ with S_R(μ) = (1 − μ^R)/(1 − μ) for μ ≠ 1; |1 − μ^R| ≤ 2 gives ‖Σ‖ ≤ 2‖ψ‖/|1 − μ|; the sum is zero exactly when μ^R = 1. Recomputed: the bound held in 200 random cases (R up to 399); S_R(μ) = 0 ⟺ μ^R = 1 checked exactly (sympy) for every root of unity of order 2 to 8 and R from 1 to 3 times the order.
- **(b)** Codex: the same, and S_R(e^{iδ}) = e^{i(R−1)δ/2} sin(Rδ/2)/sin(δ/2). Right (exact algebra; worst residual 1.05 × 10⁻¹² over 200 double-precision cases). Place: Feynman I, chapter 30.
- **Verdict: CONFIRMED.**

### 3.3 N3b (lines 253 to 310)

- **(a)** C = Σ_μ μP_μ; the average (1/R)Σ_{r<R} C^rψ = Σ_μ (S_R(μ)/R)P_μψ tends to P_1ψ = Pψ; each other term is at most 2‖P_μψ‖/(R|1 − μ|). Recomputed on a 5 × 5 unitary with eigenvalues 1, 1, e^{0.3i}, e^{2.1i}, −1: ‖average − Pψ‖ = 1.177, 8.440 × 10⁻³, 1.056 × 10⁻⁴ at R = 10, 1,000, 100,000 (4 significant digits shown), each under the document's bound, 1.403, 1.403 × 10⁻², 1.403 × 10⁻⁴.
- **(b)** Codex: the mean theorem with limit the projection onto ker(1 − U), and its finite form. Right. Place: von Neumann, Proc. Natl. Acad. Sci. 18, 70 (1932) (from memory; stated there for groups with a real parameter; Codex says the discrete form is from memory). Its added identity (1/R)Σ_{r<R}‖U^rψ‖² = ‖ψ‖² is right (residual −8.3 × 10⁻¹⁴ at R = 50), and so is "The two averages concern different quantities": N3b speaks of the average of the waves, not of their sizes.
- **(c)** The document's mathematics does not say that a wave that is not in step becomes zero: N3a bounds its sum and N3b sends its average to zero, and the DIFFERENCE line under S3 says "'Cancels' is exact only for the R with μ^R = 1". Codex says the same (list A, last paragraph). No difference.
- **Verdict: CONFIRMED.**

### 3.4 N4a (lines 387 to 425)

- |e^{ix}|² = 1 for real x (exact, sympy); ‖Cψ‖ = ‖ψ‖ and Cψ = μψ, ψ ≠ 0, give |μ| = 1. Codex: the same, with x = A/s, U = C.
- **Verdict: CONFIRMED.**

### 3.5 N5b (MODEL PREMISE) (lines 466 to 508)

- **(a)** N5b: s = ħ, ħ = h/(2π), as the register's row AN-1 has it ("One unit, s = ħ, by the standing-wave axiom"; "Planck's action: OBSERVED, used as the anchor (msg_874)"). The textbook: ħ = h/(2π) is a definition; ħ is the unit of the phase in e^{iS/ħ} (Feynman 1948) and in E = ħω, p = ħk (de Broglie, thesis, 1924); it enters through the textbook's postulates, the equation iħ∂ψ/∂t = Hψ and [x, p] = iħ (Sakurai and Napolitano, *Modern Quantum Mechanics*, chapters 1 and 2; from memory).
- **(b)** Codex: s = ħ = h/(2π); "The agreement concerns the value and role of the action unit in the exponential. It makes no additional identification of the document's A." Right. It says AN-1 was not before it.
- **(c) Is a difference hidden?** Not in s. The two places where the textbook's whole-number statements are not "J a whole multiple of ħ" (the oscillator's ħ(n + ½), and spin readings ħ/2) are not differences of the unit; they are a difference of N4's factor on a reading (entry 1) and of N1 on named trips (entry 2). What differs is which premise carries ħ (here a premise of the axiom; in the textbook a constant of its postulates), as Codex's list A row says.
- **Verdict: CONFIRMED.**

### 3.6 N5c (lines 512 to 553)

- Recomputed (`check_numbers.py`): h = 662607015 × 10⁻⁴² J s = 132521403/(2 × 10⁴¹) J s exactly; ħ = 662607015/(2π × 10⁴²) J s = 1.05457181764615639126242800330228074472282633002041312242192 × 10⁻³⁴ J s (80-digit evaluation, 60 significant digits shown). The document's display, 1.0545718176461563912624280033 × 10⁻³⁴ J s, has 29 significant digits and equals ħ rounded to 29 digits; the digits after it are 0228…, so it is also the cut. Codex: "agrees at its displayed 29 significant digits"; "The SI defining value has zero uncertainty by definition." Both right. Places: BIPM, SI Brochure, 9th ed. (2019), §2.2, Table 1; 26th CGPM (2018), Resolution 1 (from memory).
- **Verdict: CONFIRMED.**

### 3.7 N5d (OBSERVED) (lines 557 to 627)

- **(a)** N5d names Millikan 1916 (stopping potentials against the frequencies of spectral lines; the printed slopes on file) and Millikan 1913 (oil-drop timings and voltages), and quotes the register: they "do not fix it": "ħ fixes, by the axiom; Millikan's two routes test it". The textbook's account: eV_stop = hν − W (Einstein, Ann. Phys. 17, 132 (1905), §8; from memory), so dV_stop/dν = h/e; and from the drop's two terminal speeds, |q| = b(v_f + v_r)/𝓔 (b the drag coefficient, 𝓔 the strength between the plates), the charges being whole multiples of e (Millikan, Phys. Rev. 2, 109 (1913)).
- **(b)** Codex: the same; "The observations do not define the present SI value of h" (right: N5c); its kinds OBSERVED, IMPORT and DERIVED within the textbook's account are right. Its two drop equations give |q| = b(v_f + v_r)/𝓔 (recomputed by adding them). Codex's name for the drop's downward force corrected for buoyancy is a word this work does not use; it is not copied.
- **(c) What the test gives on the printed numbers** (on file: O-158, O-161 and `premise.json`), through the textbook's photoelectric relation, which the inventory labels IMPORT (O-158: "L5 (the photoelectric relation) ... all IMPORT"). Exact fractions; 30 significant digits shown:
  - the printed sodium slope, 4.128 × 10⁻¹⁵ V s, against the SI's h/e = 44173801/10681177560000000000000 V s = 4.135667696923858646162230824294994680343 × 10⁻¹⁵ V s (40 shown): ratio 0.998145959132654217371966700353; the paper gives "maximum uncertainty in the slope at about 1 in 200 or 0.5 per cent" (O-158);
  - the printed h = 6.569 × 10⁻²⁷ erg s against the SI's h: ratio 0.991387029006929544807188616921; the paper's final "6.57 × 10^-27" (O-161): 0.991537948024893759991357773355;
  - the 1913 e = 4.774 × 10⁻¹⁰ esu against the SI's e in esu, 1.602176634 × 10⁻¹⁹ × 2997924580 = 4.80320471257026372 × 10⁻¹⁰ esu (exact): ratio 0.993919744354465404514071346083; and 4.774 × 10⁻¹⁰ × 4.128 × 10⁻¹⁵/300 = 6.569024 × 10⁻²⁷ erg s, the paper's h with its conversion 300 (O-158: "the volt conversion with 3 × 10¹⁰").
  These are numbers of the test. They are not a difference with the textbook, and they say nothing on which side is right.
- **Verdict: CONFIRMED.** The relation that makes these observations a test is not printed in N5d (list D, section 8).

### 3.8 N6 (lines 631 to 700)

- **(a)** N6: for ψ ≠ 0 with Cψ = e^{2πiJ/s}ψ: Cψ = ψ ⟺ e^{2πiJ/s} = 1 ⟺ J ∈ sℤ. Exact; proved in the item.
- **(b)** Codex: e^{iθ} = 1 ⟺ θ ∈ 2πℤ; on a ring kL = 2πn, L = |n|λ, pL = nh; dictionary θ = 2πJ/s, s = ħ. Right (Griffiths and Schroeter §4.1.2; de Broglie 1924). "The physical ring example additionally identifies A = pL. That identification is unnecessary for the document's stated biconditional." Right.
- **(c)** N6 is conditional on N4's factor. The textbook's whole-number statements that are not J = nħ, the oscillator's ħ(n + ½) and spin's ħ/2, leave N6's biconditional true; they bear on N4's hypothesis (entry 1) and on N1 for a named trip (entry 2). With Codex's N5a dictionary J = I, the textbook's oscillator wave has whole return factor +1 and I = ħ(n + ½): what fails is N6's hypothesis (factor e^{2πiJ/s} = −1), not N6.
- **Verdict: CONFIRMED.**

### 3.9 N7a (lines 746 to 788)

- **(a)** Two definitions for a product wave: each turn alone, u_a = 1 for every a; all turns together, Π_a u_a = 1.
- **(b)** Codex: translations along independent periodic directions with factors u_j; closure along each, u_j = 1 for every j (the Born–von Karman conditions, Ashcroft and Mermin, *Solid State Physics*, chapter 8; from memory; there each direction closes after N_j cells, so Codex's a_j are the whole periods); closure along the combined displacement Σ_j a_j ⟺ Π_j u_j = 1 (mathematics, right). "The two definitions specify different sets of required transformations." Right.
- **(c)** A textbook system that closes only along a combined displacement, which Codex does not give: a carbon nanotube with chiral vector C_h = n a₁ + m a₂, where the wave must satisfy exp(ik·C_h) = 1, that is u₁ⁿu₂ᵐ = 1 (Saito, Dresselhaus and Dresselhaus, *Physical Properties of Carbon Nanotubes*, 1998, chapter 3; from memory). It is N9 with Λ the multiples of (n, m). It gives "all turns together" a named textbook instance; it does not fix Λ for the document's Geometry.
- **Verdict: CONFIRMED.**

### 3.10 N7b (lines 792 to 854)

- **(a)** Each turn alone implies all turns together; the converse fails with u_a = u_b = −1; for given tables it fails exactly when some choice of eigenvalues, not all 1, has product 1, and every choice has a product wave. Recomputed: C_a with eigenvalues −1, e^{0.7i}, e^{1.9i} and C_b with −1, e^{−0.7i} (random unitary tables): the product waves with factors (−1, −1) and (e^{0.7i}, e^{−0.7i}) are fixed by T_aT_b (residuals 1.7 × 10⁻¹⁶ and 4.0 × 10⁻¹⁶) and not by T_a (2.000 and 0.686); the one with (e^{1.9i}, −1) is fixed by neither (1.163 and 1.627).
- **(b)** Codex: Fix(T_1) ∩ … ∩ Fix(T_d) ⊆ Fix(T_1⋯T_d), strict exactly when some (u_a) ∈ Π_a σ(C_a) has Π_a u_a = 1 and is not (1, …, 1). Right, for all waves as well as for product waves (B13).
- **Verdict: CONFIRMED.**

### 3.11 N8 (lines 858 to 940)

- **(a)** T_aT_bψ = u_au_bψ; ψ exists for T_aT_b ⟺ u_au_b = 1 ⟺ u_b = conj(u_a), since |u_a| = 1; in readings, J_a + J_b ∈ sℤ. Recomputed in 3.10.
- **(b)** Codex: the same, and two angles with e^{i(αθ_a + βθ_b)}: α + β ∈ ℤ under the joint shift by 2π, α, β ∈ ℤ under separate shifts. Right. "The physical identification of the simultaneous displacement as a closed path is a separate question, assigned to N9a by the document." Right.
- **(c)** A named textbook system of N8's form, which Codex does not give: the wave of a molecule near a crossing of two energy surfaces of its electrons (a conical intersection). On one loop of the nuclear coordinates round the crossing, the real electronic part changes sign (u_a = −1), and the nuclear part must change sign too (u_b = −1), so that the whole wave comes back to itself (Longuet-Higgins, Öpik, Pryce and Sack, Proc. R. Soc. A 244, 1 (1958); Mead and Truhlar, J. Chem. Phys. 70, 2284 (1979); Berry, Proc. R. Soc. A 392, 45 (1984); all from memory). The sign was recomputed: the real eigenvector of [[cos θ, sin θ], [sin θ, −cos θ]], followed continuously from θ = 0 to 2π, ends with overlap −1.0 with its start. There the loop acts on both parts at once, and a trip of the electronic part alone is not among the loops (N9's second case). It does not fix Λ for the document's Geometry, and it is not offered to.
- **Verdict: CONFIRMED.**

### 3.12 N9 (lines 944 to 1019)

- **(a)** T^pψ = (Π_a u_a^{p_a})ψ; the two cases in the bullets follow. Exact.
- **(b)** Codex: with u_a = e^{iθ_a}, Σ_a p_aθ_a ∈ 2πℤ for every p ∈ Λ; for lattice translations exp(ik·R_p) = 1 (Ashcroft and Mermin, chapter 8). Right. Its remark on p_a ≥ 0 against inverse translations, Π_a u_a^{p_a} = 1 ⇒ Π_a u_a^{−p_a} = 1, is right (checked); more generally the condition for a set Λ is the condition for the group of whole-number combinations it generates.
- **Verdict: CONFIRMED.**

---

## 4. N9a (NOT FIXED): THE DOCUMENT STATES NOTHING (lines 1023 to 1071)

Codex gives the textbook's specification of a periodic space by its lattice of identifications Γ, the quotient Q = ℝ^d/Γ, and the closure of a list p as Σ_a p_a a_a ∈ Γ, with its kind (a definition of the space; whether a given path closes is then mathematics). It does not offer this to fix Λ. Right. **Verdict: CONFIRMED.**

---

## 5. List A (lines 1075 to 1114)

| Row | Verdict | Why |
|---|---|---|
| N1 | CONFIRMED | A general definition of "exists" by Cψ = ψ for every unitary trip table has no textbook counterpart; the textbook uses the condition for named closed paths. |
| N4 | CONFIRMED | One factor e^{iA/s} for the whole wave, with A any real number, has none; the textbook's factor is of one path (Feynman 1948), or, for the whole wave, the semiclassical factor with its turning-point term (2.2). |
| N5a | PARTLY | The item is a definition with an exact counterpart (Codex's own N5a block: J = I, "The factor 1/(2π) agrees exactly"); it states no "universal physical meaning". What has no counterpart is section 0's A, a real number with no definition, and that is N4's row. |
| N5b | CONFIRMED | s = ħ as a premise of this axiom; in the textbook ħ enters through its postulates. The value and its role in the phase have counterparts, as Codex says. |
| N7a | PARTLY | N7a makes no choice: it defines both readings (the DIFFERENCE under S7 says the sentence does not say which; N9a leaves Λ NOT FIXED). What has no counterpart is the two readings applied to internal turns. |
| N8 | PARTLY | N8 is a conditional equivalence and states no physical interpretation, conditional or not. The textbook has a named system of N8's form (3.11), whose parts are not internal directions. What has no counterpart is N8 for internal turns. |
| N9 | PARTLY | N9 does not specify the Geometry; it is conditional on Λ, which N9a leaves NOT FIXED. The textbook specifies a periodic space by its set of closed displacements (the lattice Γ of Codex's own N9a block; the nanotube of 3.9). What has no counterpart is Λ for internal turns. |
| N9a | CONFIRMED | |
| "What remains of every other wave" | CONFIRMED | ‖C^rψ‖ = ‖ψ‖, the bound and the zero average hold together; the mathematics asserts no vanishing (3.3). |

**Not in list A, and not in the mathematics.** `premise.json` lists among the parts of the model "that every wave that exists is of this kind (S1, "only")". The sentence S1 carries it; the mathematics has the definition N1 and the condition N9, and no item that states the "only". Codex read only the mathematics, as it was asked, so its comparison reached N1 and N9 and not the "only" itself (its "There is consequently no such assertion to compare" is right for the mathematics). Where the textbook has a wave that is not standing for a named trip, the difference is with S1's "only" on that reading (entry 2). This is a fact about where the comparison could reach; no item is proposed.

---

## 6. List B (lines 1118 to 1689)

| Entry | Verdict | Check |
|---|---|---|
| B1 | CONFIRMED | ψ ∼ zψ, z ≠ 0 (Nielsen and Chuang §2.2). |
| B2 | CONFIRMED | B cos(kx − ωt) + B cos(kx + ωt) = 2B cos kx cos ωt and the current (ħ/m) Im(conj(φ_n)φ_n′) = 2πnħ/(mL²) of φ_n = e^{2πinx/L}/√L, both exact (sympy). Note: φ_n with n ≠ 0 is "standing for C_L" in N1's sense, while the textbook's word "standing" names 2B cos kx cos ωt, which has fixed nodes and no current. One word for two objects; not a difference of mathematics. |
| B3 | CONFIRMED | kL = 2πn on a ring; sin(nπx/L) and L = nλ_n/2 for fixed ends. For fixed ends the round trip is 2L with two reflections, each −1, so the round-trip factor is e^{ik·2L}: the form of N4 with A = 2Lp (2.2). |
| B4 | CONFIRMED | ∮dθ = 2πn and (1/2πi)∮dψ/ψ ∈ ℤ need ψ ≠ 0 on γ, as Codex says (ρ > 0). |
| B5 | CONFIRMED | k_n = (2πn + α)/L gives e^{ik_nL} = e^{iα} (exact). Place: Bonneau, Faraut and Valent, Am. J. Phys. 69, 322 (2001) (from memory). |
| B6 | CONFIRMED | E_n = π²ħ²n²/(2mL²); E_n = ħω(n + ½) (Griffiths and Schroeter §§2.2–2.3). |
| B7 | PARTLY | The mathematics is right (recomputed: EBK with ν = 2 gives ∮p dq = πħ(2n + 1); I(E) = E/ω; e^{2πiI(E_n)/ħ} = −1), and so is "It is not an exact general expression for arbitrary bound systems" (it is exact for the oscillator, the ring and the box). The place "Griffiths and Schroeter §§2.3 and 8.2" does not hold for the turning-point term: in the 3rd edition the chapter on the WKB approximation is chapter 9, and §8.2 belongs to the chapter on the variational principle; in the 2nd edition §8.2 is tunnelling and the connection formulas are §8.3 (all from memory). Keller 1958 is the right place for the general form. |
| B8 | CONFIRMED | Σ_{r≥0} ρ^r e^{irθ} = 1/(1 − ρe^{iθ}) for 0 ≤ ρ < 1 (400 terms at ρ = ½, θ = 1: residual below 10⁻⁵⁰). Hecht, *Optics*, chapter 9 (from memory). |
| B9 | CONFIRMED | U(T) = e^{−iHT/ħ}; the time-ordered exponential (Sakurai and Napolitano, chapter 2). Codex: "The document supplies C directly. It specifies neither a trip duration nor such a generator." Right. |
| B10 | CONFIRMED | (C^R)_{x_R x_0} = Σ Π C_{x_{j+1}x_j} (residual 3.2 × 10⁻¹⁶ at R = 3), and it is not the document's Σ_r C^rψ, as Codex says. Trotter, Proc. Amer. Math. Soc. 10, 545 (1959) (from memory); the free kinetic energy with a bounded real potential meets the theorem's conditions. |
| B11 | CONFIRMED | lim_{v→0} (E − mc²)/(mv²/2) = 1 and E² − c²p² − m²c⁴ = 0, both exact (sympy). Goldstein, Poole and Safko, 3rd ed., chapter 7. |
| B12 | CONFIRMED | H_D² = (c²|p|² + m²c⁴)·1, exact with the 4 × 4 Dirac matrices (sympy); P± are its two projections. "No numbered mathematical item in this document introduces a time coordinate or a backward time step." Right. |
| B13 | CONFIRMED | In the instance of 3.10 the fixed space of T_aT_b has dimension 2, the number of eigenvalue pairs with product 1, as Codex's formula gives; a fixed wave whose coefficient matrix has rank 2, so not a product, was built (residual 4.2 × 10⁻¹⁶). N7a to N9 speak of product waves only, as Codex says. |
| B14 | CONFIRMED | h/e = (662607015/1602176634) × 10⁻¹⁴ V s = 44173801/10681177560000000000000 V s in lowest terms (gcd(662607015, 1602176634) = 3), = 4.135667696923858646162230824294994680343 × 10⁻¹⁵ V s (40 significant digits shown). |

**Two textbook statements added** (on the points the note asked list B to cover, and absent from Codex's list):

- **B15. Half-whole spin.** A rotation by θ about an axis multiplies a spin state of reading mħ along that axis by e^{−imθ}; at θ = 2π the factor is (−1)^{2j}; for spin ½ it is −1 at 2π and +1 at 4π (recomputed: exp(−iθσ_z/2) is −1 at θ = 2π and +1 at θ = 4π). In N6's terms a reading J = ħ/2 gives e^{2πiJ/ħ} = −1 and J/s = ½. A spin-½ wave is single-valued on SU(2), the 3-sphere, on which the rotation by 2π is not a closed path and the rotation by 4π is (Sakurai and Napolitano, chapter 3; from memory). Observed with neutrons whose spin precesses in one arm of an interferometer (Rauch and others, Phys. Lett. A 54, 425 (1975); Werner, Colella, Overhauser and Eagen, Phys. Rev. Lett. 35, 1053 (1975); from memory). Codex's B4 and B5 treat a scalar wave only. Bears on N1, N6, N7a and N9: section 9, entry 2.
- **B16. Identical parts.** The textbook's wave of two identical parts changes sign when the two are exchanged if their spin is half-whole, and keeps its sign if it is whole (Griffiths and Schroeter, chapter 5; from memory). The document has no item on several identical parts, so this is no difference; it is a textbook statement on which waves are admitted that the document does not have. On file, read at source: Dennison 1927 (`READING_dennison_1927.md`: the ratio ρ = ⅓ of the two kinds of hydrogen molecule, through a model; the step to the nuclear spin through an antisymmetry the paper does not print).

---

## 7. List C (lines 1693 to 1719)

| Finding | Verdict | Check |
|---|---|---|
| "None identified in the supplied numbered mathematics." | CONFIRMED | Every item is a definition, a MODEL PREMISE whose A is not named, an OBSERVED item, or a theorem; none contradicts a textbook statement without a reading the document does not make. |
| Row 1: N1, Cψ = ψ against Cψ = e^{iθ}ψ | CONFIRMED | For Cψ = e^{iθ}ψ with θ ∉ 2πℤ, "Cψ ≠ ψ" and "Cψ is the same state as ψ" hold together: N1 is a definition, the textbook's statement is about states. This is the earlier run's W1 (section 9). |
| Row 2: N3a–N3b against ‖C^rψ‖ = ‖ψ‖ | CONFIRMED | Both hold (3.3). |
| Row 3: N4–N6 against the oscillator's ħ(n + ½) | CONFIRMED | Right for the document as written. On the reading A = ∮p dq the difference is exact: entry 1. |
| The further distinction in N8–N9 | CONFIRMED | u_au_b = 1 with u_a, u_b ≠ 1 is N8, and N9's first case excludes it. |

---

## 8. List D (lines 1723 to 1747)

| Row | Verdict | The sentence that uses it, and the check |
|---|---|---|
| §0, ψ ∈ ℂ^X | CONFIRMED | Section 0: "A wave is a vector ψ ∈ ℂ^X." The textbook's state space of a finite system (Nielsen and Chuang §2.2, postulate 1), not named. |
| §0, C†C = 1 | CONFIRMED | Section 0: "A trip table is a unitary X × X complex matrix", with N4a's gloss "'With no loss' is: the factor has size 1; equivalently the trip table is unitary on that wave." The textbook's closed-system step (postulate 2), not named. |
| §0 and N2, Σ_r C^rψ ("Coherent amplitude addition") | PARTLY | The sum is mathematics, and the textbook's addition of amplitudes is of alternatives or of waves present together, not of one wave's successive trips (3.1). The use is in S2's reading, in prose. |
| N1, Cψ = ψ | CONFIRMED | N1: the textbook's single-valued condition on a named closed path, used as a definition without naming it. |
| N3a, S_R(μ) | PARTLY | Named by the document as mathematics ("The sum is the finite geometric sum") and its bound proved in the item. |
| N3a, N4a, \|μ\| = 1 | PARTLY | Proved in N4a. |
| N3b, C = Σ_μ μP_μ | CONFIRMED | Used in N3b's proof without proof or name: the spectral theorem for unitary matrices, a theorem of linear algebra, not a statement of physics. |
| N3b, the mean theorem | PARTLY | The finite case is proved in N3b itself; the general theorem is not used. |
| N4, e^{iA/s} with s = ħ | CONFIRMED | N4 with N5b: the textbook's action phase (Feynman 1948; Dirac, Phys. Z. Sowjetunion 3, 64 (1933), from memory), not named as the textbook's. |
| N5a, J = A/(2π) | CONFIRMED | N5a: the textbook's normalization of the action variable (Landau and Lifshitz §49), not named. |
| N5b, ħ = h/(2π) | CONFIRMED | N5b; named only by the textbook's own symbol. |
| N6, e^{2πiJ/s} = 1 ⟺ J/s ∈ ℤ | PARTLY | The biconditional is proved in N6. Its form with A = 2πJ and s = ħ, A = nh, is the form of the textbook's old quantum condition ∮p dq = nh (Codex's B7, "historical"; Wilson 1915, Sommerfeld 1916, from memory), not named; but the document does not say that A is ∮p dq. |
| §2, ⊗_a | CONFIRMED | Section 2: "The wave is on the product of the X_a." The textbook's composite systems (postulate 4), not named. |
| §2, T_aT_b = T_bT_a | CONFIRMED | Section 2: "The T_a commute with one another", stated without proof (linear algebra). |
| N7a–N7b | PARTLY | Defined in N7a and proved in N7b. |
| N8, u_b = conj(u_a) | PARTLY | Proved in N8. |
| N9, Π_a u_a^{p_a} = 1 | PARTLY | Proved in N9. |
| Closing remark: N5c and N5d are attributed | PARTLY | N5c names the SI: right. N5d names the papers, but "Millikan's two routes test it" needs the textbook's photoelectric relation eV_stop = hν − W, slope h/e (Einstein 1905, §8), and the drop analysis (Stokes's drag on a sphere with a correction for buoyancy, Millikan 1913), which N5d neither prints nor names. The inventory on file labels the first IMPORT (O-158). |

**Additions to list D:** the photoelectric relation and the drop analysis behind N5d (the closing remark); the form A = nh of the old quantum condition (row N6).

---

## 9. The differences that stand, and the earlier run's W1

### 9.1 Entry 1. N4 (with N5a, N6), on the reading A = ∮p dq

- **The difference.** On the reading A = ∮_γ p dq for a closed cycle γ: N4 gives the whole wave the factor e^{iA/ħ}; the textbook's whole return factor is e^{iA/ħ − iπν/2}. For the oscillator (ν = 2) on its level n, A = 2πħ(n + ½), N4 gives −1 and the textbook +1; N6 with N4 then gives levels E = nħω above the bottom of the well (n = 0, 1, 2, …), the textbook E_n = ħω(n + ½): a difference of ħω/2 at every level, with the same spacing ħω on both sides. For a ring (ν = 0) and a box with hard walls (two reflections, (−1)² = 1) there is no difference: both give ∮p dq = nh exactly.
- **(1) The textbook's premise.** The wave's whole return factor round a closed cycle carries, besides e^{i∮p dq/ħ}, a factor e^{−iπ/2} at each smooth turning point and −1 at each hard wall. Kind: a result derived from the Schrödinger equation with H = p²/(2m) + V (a postulate), through the connection of the wave across a turning point (Kramers 1926, from memory) in the semiclassical form of Keller 1958; for the oscillator it is exact, from the levels E_n = ħω(n + ½) derived from the same equation (Griffiths and Schroeter §2.3).
- **(2) The observation that could decide.** An oscillator's levels measured from the bottom of its well, not their spacings (both sides give the spacing ħω, so spectral lines between levels do not decide). Instance: the isotope shift of the band between the lowest vibrational levels (the 0–0 band) of two isotopic diatomic molecules, in the harmonic model on both sides, with ρ the square root of the ratio of the two reduced masses: the textbook gives a shift ½(ρ − 1)(ω′ − ω″) (in angular-frequency units, times ħ for energy); the reading A = ∮p dq gives 0 (both recomputed, sympy). The textbook's first such observation: Mulliken, Nature 114, 349 (1924), the band spectrum of boron monoxide (from memory). **Not on file:** no row of `OBSERVATIONS_ON_FILE_v0.1.md` and no reading in `READ_AT_SOURCE.json` holds a vibrational isotope shift or a zero-point level; its section 4 lists "AN-3, one registered vibration: "NOT YET REGISTERED"".
- **(3) Statement or reading.** N4 is the document's MODEL PREMISE. That A is the closed-path integral ∮p dq is a reading the document does not make: "The trip's action" has no definition in this file: A is a given real number (S5, DIFFERENCE). On the reading in which A is s times the whole return phase, turning-point factors included, there is no difference. This is the earlier run's W2 (the lead's mapping file); it stands in version 0.5 on this reading.

### 9.2 Entry 2. N1 (with N6, N7a, N9): a part whose factor after one trip round its turn is −1

- **The difference.** On two readings: (i) the trip round a spin turn is the rotation by 2π, and (ii) Λ holds that trip alone (N9's first case, each turn alone). Then N1 requires u = 1 for the spin turn's part, and in N6's terms J ∈ sℤ. The textbook's spin-½ part has u = −1 for that rotation: e^{2πi(ħ/2)/ħ} = −1, J = s/2. With (i) and with Λ holding the trip only together with other turns (N9's second case), the part can exist when the other turns' factors multiply to −1 (N8); the document names no such partner, and the textbook's rotation by 2π gives the whole state of a spin-½ body the factor −1 (its orbital part +1; from memory). On reading (iii), that the closed path of the spin turn is the rotation by 4π (the textbook's SU(2), the 3-sphere), the textbook's factor is +1 and N1 holds for the spin-½ wave: no difference.
- **(1) The textbook's premise.** The state of a body with spin is fixed only up to a common factor; rotations act on it through SU(2), the double cover of the rotations, so a rotation by 2π may multiply a state by −1, and it does so for half-whole spin, (−1)^{2j}. Kind: postulates (a state is fixed up to a common factor; rotations act through SU(2); Wigner's theorem on symmetries of states, from memory) together with observed half-whole spins.
- **(2) The observation that could decide.** Neutron interferometry with the spin of one arm precessing by an angle θ in a region where B is not zero: the textbook gives an exit signal that varies with θ with period 4π (the factor −1 at θ = 2π). On readings (i) and (ii) the document gives no wave with factor −1 for the 2π trip (N1, N9) and states nothing on the period; on reading (iii) both sides give +1 at 4π. (Rauch and others 1975; Werner, Colella, Overhauser and Eagen 1975; from memory.) **Not on file:** O-115 names a neutron interference experiment of 1975 without saying which, NAMED ONLY. **On file, read at source:** Gerlach and Stern 1922 (two discrete deposits, none undeflected) and Phipps and Taylor 1927 (two deflected lines; one Bohr magneton within 10 per cent, through a model). They do not decide alone: two parts with none undeflected fit spin readings ±ħ/2 (the textbook, through its 2j + 1 parts) and also two whole readings ±s with none at 0; the reading of Phipps and Taylor on file says that the step from two lines to J = ½ is the census row's premise.
- **(3) Statement or reading.** Readings (i) and (ii) are not the document's. The document names no trip table of a spin turn and leaves Λ NOT FIXED (N9a). Outside this document, `fixing/TO_FIX_v0.1.md` (lines 285 to 286) quotes the candidate object file for the spin turn: "the Form's choices: S³, round metric, Haar measure, k = 1, M1, continuum dynamics (choices)" and "the sign of a 2π turn": "g = −1 at 2π, +1 at 4π (on M1; DERIVED)". This check did not compare that file; it bears on which of the readings holds.
- **Not in Codex's reply** (its lists B and C have no spin).

### 9.3 The earlier run's W1: not a difference on version 0.5's mathematics as written

W1 (the lead's mapping file): "N1: a wave exists for a trip when Cψ = ψ exactly" against "a wave and the same wave times a number of size 1 are one state". In version 0.5, N1 is a definition (it "names an object, claims nothing", the document's label) and the textbook's statement is about states; for Cψ = e^{iθ}ψ, θ ∉ 2πℤ, both hold together (Codex's list C, row 1; section 7). In the textbook the common factor of a whole wave changes nothing that can be observed, so no observation of one whole wave decides; the factor of a part, against another part, is observed, and that is entry 2. So W1 stands only through a named trip.

---

## 10. The two premise tables (lines 19 to 35 and 1749 to 1762)

The labels match the document's (N5c's "IMPORT" is the register's word the document quotes), and each result rests on what its row says; N9 rests on Λ, which stays NOT FIXED. **Verdict: CONFIRMED.**

---

## 11. For the lead, in order of how much rests on it

1. **Entry 1** rests on what "the trip's action" A is; the document gives it no definition (S5). On A = ∮p dq, N4 and N6 put the oscillator's levels at nħω above the bottom of its well, the textbook at ħω(n + ½). The deciding observation (the zero-point half unit, for example an isotope shift of a 0–0 band) is not on file. This is W2 of the mapping file, still standing on this reading.
2. **Entry 2** rests on Λ (N9a, NOT FIXED) and on what the trip of a spin turn is. The candidate object file's spin row ("S³"; "g = −1 at 2π, +1 at 4π") bears on it and was not compared here. The deciding observation (neutron interferometry with spin precession) is not on file; the two on file do not decide alone.
3. **W1** of the mapping file does not stand as a difference on version 0.5's mathematics as written; it stands only through a named trip (entry 2).
4. **The "only" of S1** has no item of its own (it is a model part in `premise.json`); the comparison of the mathematics could not reach it. Fact only; no item is proposed.
5. **Codex's list A rows N5a, N7a, N8 and N9** give the document claims its mathematics does not make ("universal", "unconditional", "choice").
6. **N5d's test on the printed numbers:** the sodium slope is 0.998145959132654217371966700353 of the SI's h/e; Millikan's h is 0.991387029006929544807188616921 of the SI's h, through his e, 0.993919744354465404514071346083 of the SI's e (30 significant digits shown), all through the photoelectric relation that the inventory labels IMPORT.

*Written by Claude.*
