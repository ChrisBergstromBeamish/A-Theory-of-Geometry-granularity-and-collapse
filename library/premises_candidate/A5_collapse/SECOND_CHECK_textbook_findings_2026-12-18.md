# Second check of Codex's textbook findings on the Collapse (axiom A5)

18 December 2026. Written by Claude (a second, independent checker; not the lead).

**What was checked.** Codex's reply `codex_check_v0.4\REPLY_textbook.md` (3,589 lines, read whole), against the mathematics `COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.4.md` (read whole), with the note and the task Codex was given (`codex_check_v0.4\MESSAGE_textbook.md`, lines 8 to 61). Order of work: for N22b (the one DISAGREES, and the one entry of list C), for the five AGREES IN A SPECIAL CASE, and for the places where I expected a difference that an AGREES or a SILENT could hide, I worked the comparison out from the document and from the textbook first, and read Codex's block after. Then every block of the reply, its lists A, B, C and D, its section 7 and its Appendix D were read and compared. Every number was recomputed in exact arithmetic (Python `fractions`; `sympy` for the symbolic identities). Scripts, in this folder: `check_scripts_textbook\check_textbook_exact.py` (its output: `check_scripts_textbook\check_textbook_exact_output.txt`) and `check_scripts_textbook\check_turn_composition.py`. Observations were searched in `..\fixing\OBSERVATIONS_ON_FILE_v0.1.md`, `..\fixing\readings\READ_AT_SOURCE.json`, the document's section 10, this premise's `premise.json` (its observed lines) and the ledger `LEDGER_collapse_on_file_2026-12-18.md`.

**What this is not.** It does not say which side is right. Agreement with a textbook is not a result here, and a difference is not an error of the document. Nothing in the document is weakened, changed or filled in, and no rule, convention or mechanism is offered. How the collapse works and which outcome is drawn are out of scope by the author's word (N4a to N4d): this check gives them nothing. General relativity is left out: where a textbook statement belongs to it, the entry says "not compared". No web was used: every textbook place below is from memory and is marked so; none was checked against the book.

**Not opened.** The folder `premise_collapse\lean\` (a Lean writer's work in progress). The author's messages, OC, REF and the other source files the document cites (the document quotes them; its quotations were taken as given).

**Verdicts.** CONFIRMED, WRONG (with what is right), PARTLY (with which part), NOT CHECKED (with why).

**Names.** Two titles in the reply hold a word this work does not use: Weinberg's textbook of 1995, volume I (reply line 92), and Trotter's paper of 1959 (reply line 2434). They are cited here by author, year and line. Codex's key letters for its places (Q1 to Q7 for Nielsen and Chuang, G1 to G4 for Griffiths and Schroeter, P for Ross, F for Feynman 1948, FH for Feynman and Hibbs, E for Einstein 1905, R for Taylor and Wheeler, W for Wald, C for Goldstein, S for Weinberg) are its own (reply lines 72 to 92).

---

## 0. Summary

### 0.1 Tally of my verdicts

| Group | Findings | CONFIRMED | PARTLY | WRONG | NOT CHECKED |
|---|---|---|---|---|---|
| N22b (the DISAGREES) | 1 | 0 | 1 | 0 | 0 |
| List C: C1, and the 13 rows of its table of non-contradictions | 14 | 12 | 1 | 0 | 1 |
| AGREES IN A SPECIAL CASE | 5 | 4 | 1 | 0 | 0 |
| List A: 35 rows and its 3 notes | 38 | 36 | 2 | 0 | 0 |
| List B: B1 to B20 | 20 | 19 | 0 | 0 | 1 |
| List D: D1 to D16 | 16 | 14 | 2 | 0 | 0 |
| AGREES (all 26 checked; the 9 of the required sample marked) | 26 | 26 | 0 | 0 | 0 |
| SILENT | 22 | 19 | 2 | 0 | 1 |
| THE DOCUMENT STATES NOTHING (30 blocks) | 30 | 28 | 0 | 0 | 2 |
| OUT OF THE DOCUMENT'S SCOPE | 4 | 4 | 0 | 0 | 0 |
| The totals line; the [SOURCE TERM] number; section 7 (premise table; comparison with general relativity) | 4 | 2 | 1 | 0 | 1 |
| **All** | **180** | **164** | **10** | **0** | **6** |

No formula of Codex's that I recomputed is wrong. The ten PARTLY verdicts are places where Codex's textbook side is too wide or too narrow, where a row says more than the document states, or where a number is off.

### 0.2 The main findings

| # | Codex's finding | Verdict | One line |
|---|---|---|---|
| 1 | N22b DISAGREES (reply lines 1780 to 1876) | PARTLY | Exact for energy and momentum. For electric charge the textbook states that superpositions of different charges are not states; there its single outcomes keep the input's one value, which is N22c's condition. Codex does not say so. |
| 2 | List C, C1 (lines 3130 to 3214) | PARTLY | As 1. The formulas, the agreement domain and the case with occupied modes that do not pass are right. |
| 3 | N11a, AGREES IN A SPECIAL CASE (line 947) | PARTLY | The case named lies inside textbook physics only when every event of Ω has one value of t (Level 2); at events with two or more values of t, and at Level 3, the textbook has no such outcome. |
| 4 | N1b, N1e, N6a, N22a, AGREES IN A SPECIAL CASE | CONFIRMED | Cases stated exactly in section 2. |
| 5 | List A, the turn factors (line 2241) | PARTLY | Feynman and Hibbs' sum over zig-zag paths gives a factor per turn in one coordinate (from memory). |
| 6 | List A, N14a (line 2259) | PARTLY | The row reads N14a as a universal description of compensation at separated places, which no item states; N14b keeps the clock NOT FIXED. |
| 7 | D12 (line 3402) | PARTLY | The document does name the roll as the textbook's: N22f quotes OC, "the textbook projection collapse". |
| 8 | D16 (line 3464) | PARTLY | Leaves out that the textbook gives the SU(2) factor to weak isospin and the U(1) factor to weak hypercharge, and spin to the rotation group of space; the document names them spin and electric. For the Geometry premise. |
| 9 | N3a and N15a, SILENT | PARTLY | The textbook has statements on the same question (its update acts from the time of the measurement on; later outcomes leave the marginal of an earlier one as it was); Codex gives them itself. They are of the document's type; no difference stands. |
| 10 | The totals line (line 3587) | PARTLY | 88 blocks, not 89: N20c has no block. The blocks give 30 THE DOCUMENT STATES NOTHING, not 31. |
| 11 | Everything else | CONFIRMED, or NOT CHECKED where general relativity | Section 0.1. |

Missed by Codex (section 10): the textbook's superselection of electric charge (bears on N22b); the observation on file for single scattering events (Hofstadter and McIntyre 1950) does not decide N22b; Pauli's argument that t is not an outcome (bears on N1e and N11a); repeatability and the quantum Zeno observation against N2d and N16d, under identifications the document leaves NOT FIXED; the N2g toy attains the textbook's bound of B17 exactly (an agreement; it decides nothing); the textbook's global form of SU(2) × SU(3) × U(1) (for the Geometry premise).

---

## 1. N22b (the one DISAGREES) and list C

### 1.1 My working, before Codex's block

**The common setting.** A finite set J of modes; a coefficient vector b on J with Σ_j |b_j|² = 1; a reading q_j ∈ ℝ on each mode; a test passes : J → {true, false}.

**The document.** N22a: wtotal(q, b) = Σ_j q_j |b_j|²; a roll from b is c with Σ_j |c_j|² = 1, every |c_j|² ∈ {0, 1}, and c_j ≠ 0 only where passes(j) and b_j ≠ 0. So a roll is e^{iφ}·e_j at one passing j with b_j ≠ 0, and wtotal(q, c) = q_j. N22b (MODEL PREMISE): for every conserved q, every outcome c that occurs from b has wtotal(q, c) = wtotal(q, b); with it, ROLLS-OCCUR at b: every roll from b occurs. Together (N22c): q_j = wtotal(q, b) at every passing j with b_j ≠ 0. Its scope: the setting `Roll`, which N22f quotes OC as calling "Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out")"; on the author's model it is NOT FIXED. The conserved totals are A3's: energy, momentum, electric charge, the signed baryon number (OC X-10, quoted in N22b).

**The textbook.** Let Q = Σ_j q_j |j⟩⟨j|, diagonal in the mode basis. Born's postulate with the projection postulate: an ideal measurement in the mode basis gives j with probability |b_j|², leaves e^{iφ}e_j, and its value is q_j; the mean over outcomes is Σ_j |b_j|² q_j = ⟨b, Qb⟩ = wtotal(q, b). (Born, Z. Phys. 37, 863 (1926); von Neumann, *Mathematische Grundlagen der Quantenmechanik* (1932), chapters III and VI; Lüders, Ann. Phys. (Leipzig) 8, 322 (1951); Nielsen and Chuang §2.2.5; all from memory.) Conservation in the textbook: for a Hamiltonian H constant in time, [H, Q] = 0 gives U†QU = Q and U†P_qU = P_q for every spectral projection P_q: the closed evolution keeps the distribution of Q, and a sharp total stays sharp (Sakurai and Napolitano, chapter 2, Heisenberg's equation; from memory). The textbook has no statement that each outcome carries the input's mean. Inputs with spread, Σ_j |b_j|²(q_j − q̄)² > 0, are states by the superposition postulate, with one exception the textbook states: superpositions of different electric charges are not states (Wick, Wightman and Wigner, Phys. Rev. 88, 101 (1952); from memory; Aharonov and Susskind, Phys. Rev. 155, 1428 (1967), from memory, argue that this exception holds only relative to a reference body, so not every text states it the same way). For baryon number textbooks differ (some state the same exception, from memory); I leave it open.

**The difference.** On inputs whose occupied modes all pass: the document gives Σ_j |b_j|²(q_j − q̄)² = 0; the textbook admits a positive value for energy and for momentum. Exact instance (N22d's toy numbers, recomputed): b = (1/√2, 1/√2), q = (0, 2), both passing: q̄ = 1 and the spread is 1, exactly. Textbook: the value 0 with probability 1/2 and the value 2 with probability 1/2; never 1. Document: neither roll keeps 1, so N22b admits no roll at this b, while ROLLS-OCCUR requires both; the two premises have no common model at this input. With an occupied mode that does not pass, the document's condition uses the mean over all occupied modes: if the passing occupied modes all read q_p and carry the share s with 0 < s < 1, the condition holds exactly when the mean over the occupied modes that do not pass is also q_p (computed). The textbook's filtered measurement conditions on the passing set (reply B8), and its conditional mean is over the passing modes alone.

**For electric charge** there is no difference: under the textbook's exception every occupied mode carries one charge, every outcome carries it, and that is N22c's condition.

### 1.2 Codex's argument (lines 1780 to 1876; list C, lines 3130 to 3214)

Codex's (22-D) is N22c; its (22-Q) is the textbook's spread; its agreement domain, Var_b(Q) = 0 when every occupied mode passes, is right; its remark that with occupied modes outside the passing set the document's condition uses the mean over the whole input is right; its scope sentence ("confined to the mathematical `Roll` setting ... N22f leaves its application to the physical collapse unsettled") matches N22f. Its deciding case: two energies E_1 < E_2 with shares p and 1 − p, 0 < p < 1: Ē = pE_1 + (1 − p)E_2, and Ē − E_1 = (1 − p)(E_2 − E_1) > 0, E_2 − Ē = p(E_2 − E_1) > 0 (computed), so E_1 < Ē < E_2; the textbook gives E_1 with probability p and E_2 with probability 1 − p, and the value Ē with probability 0; under N22b no roll occurs there, and with ROLLS-OCCUR the two premises admit no joint distribution. All right.

**What is too wide.** Codex states the textbook side for every conserved quantity: "Textbook quantum mechanics permits nonzero variance of a conserved quantity in the incoming state" (line 3579; also lines 1829 and 3149). For electric charge the textbook does not permit it (section 1.1). The difference stands for energy and momentum, which are the totals Codex's own deciding case uses.

**Is the textbook's statement the textbook's?** Yes (places in 1.1; Codex's keys Q2, Q3 and G3 agree with them). **Is the document's statement what the item says?** Yes: N22b is a MODEL PREMISE and ROLLS-OCCUR is part of it ("With it, ROLLS-OCCUR at b"); the roll as a unit vector is N22a's reading ("this reading of the three names is this file's"); the setting is retired as physics (N22f). Codex labels the premise UNTRACED; that is the label set of rule 7; the document's own label is MODEL PREMISE, with A3 "the author's AXIOM (msg_963, msg_966)".

### 1.3 The three things for the difference that stands

1. **The textbook's premise it rests on.** (a) Every unit vector of the state space is a possible state, except where the textbook states otherwise (electric charge): a postulate. (b) Born's postulate and the projection postulate: postulates. (c) Conservation is a statement about the distribution of a total under the closed evolution, and about each single event only when the input's total has one value: a result derived from the Schrödinger equation (a postulate) and [H, Q] = 0. The textbook has no premise that each event keeps the input's mean.
2. **The observation that could decide.** A closed system prepared with two passing occupied values E_1 ≠ E_2 of its energy (or two values of its momentum), shares p and 1 − p with 0 < p < 1, the total registered event by event. Textbook: E_1 in a fraction p of the events, E_2 in the rest, never Ē. Document: under N22b no roll can occur at this input; with ROLLS-OCCUR the two premises have no outcome there. **On file: not on file.** The nearest on file: Hofstadter and McIntyre, Phys. Rev. 78, 24 (1950) (`premise.json`, observed line 4; read in full text, as `premise.json` says): in each of 89 measured traces of single scattering events of gamma rays in a crystal, the recoil electron's pulse and the scattered photon's pulse lie within ±1.5×10⁻⁸ second of the set delay. It registers that the two pulses agree in time, not the totals of energy and momentum, and its input is not prepared with two values of a total; it does not decide this difference. (The textbook's case for single-event conservation with a sharp input rests on observations of this kind: Bothe and Geiger 1925, Compton and Simon 1925, against Bohr, Kramers and Slater 1924; from memory.)
3. **Statement or reading.** N22b is a statement of the document (a MODEL PREMISE). The roll as a unit vector is the document's own reading of OC's three names (N22a). Its setting is retired as physics, and the physical form of the outcome is NOT FIXED (N22f, N23a).

**Verdict on N22b DISAGREES: PARTLY** (exact for energy and momentum; not for electric charge). **Verdict on C1: PARTLY** (the same).

### 1.4 List C, the table "Statements that do not supply further contradictions" (lines 3216 to 3234)

| Row | Verdict | Note |
|---|---|---|
| N1b, N3a–c | CONFIRMED | — |
| N2d, N16d, N25a–b | CONFIRMED | Under identifications the document leaves NOT FIXED, the textbook's repeatability parts from N16d (section 10.3). |
| N6a–c | CONFIRMED | — |
| N10a | CONFIRMED | — |
| N11a–b | CONFIRMED | No equation contradicts; the difference in what an outcome is (section 2.4) is not an equation of this document. |
| N14a | CONFIRMED | N14b keeps the clock NOT FIXED. |
| N15a | CONFIRMED | — |
| N17a–d | NOT CHECKED | Its textbook side is general relativity's: not compared. |
| N19d | CONFIRMED | — |
| N20a–b | CONFIRMED | — |
| N21a–c | CONFIRMED | — |
| N23b | CONFIRMED | — |
| N24a–b | CONFIRMED | — |

I found no other exact contradiction in the numbered mathematics. Every other place where the textbook says something the document does not depends on an item the document keeps NOT FIXED or NOT STATED ON FILE (section 10.3).

---

## 2. The five AGREES IN A SPECIAL CASE

### 2.1 N1b (line 208): CONFIRMED

The case, exactly. (i) F has one member: one ideal measurement of all blocks together at one time gives exactly one outcome, of positive probability (Pr(outcome in the support) = 1), and that outcome is the outcome of every block; N1b holds. (ii) F has two or more members: the textbook's sequence of measurements at the moments of F gives one sequence (o_f) with p(o_1, …, o_n) = ‖M_{o_n}U⋯M_{o_1}Uψ‖² (Codex's N3b block); this is one draw of one label only when the label is the whole sequence, and what an option is stays NOT FIXED (N1h). In the textbook each update acts from its own moment on and leaves earlier moments as they were. Codex's wording at line 208 says (i) and (ii) in short.

### 2.2 N1e (line 268): CONFIRMED

The case, exactly: Ω a finite set of places at one time; U the textbook's one-step evolution e^{−iHΔt/ℏ} on them; every turn factor τ_i = 1, so that G_n^τ = Uⁿ; a rank-one measurement with outcome o. Then ψ_n^o(b) = ⟨b|Uⁿ|o⟩, which is N1e. With some τ_i ≠ 1 the sums with turn factors need not compose (reply B3; checked in section 4). P2's steps both ways in t (P2's M2b, a MODEL PREMISE of premise 2) are outside the case; that is premise 2's boundary C1.

### 2.3 N6a (line 712): CONFIRMED

The case: acceptance chances a_o = λ·m_o·w_o ≤ 1 (for a finite set a λ > 0 with λ·max_o w_o ≤ 1 exists) and shares p_o with Σ_o p_o = 1. The conditioned probability p_o a_o / Σ_j p_j a_j equals m_o p_o w_o / Z at every o (checked symbolically on three options with one mask 0). The textbook form is a registration with a chance a_o for each outcome (a detector efficiency). The document's own reading of w, "w = 1/f for one body on the held rulers" (section 0), is the Geometry's factor; its textbook side would be general relativity's: not compared.

### 2.4 N11a (line 947): PARTLY

Codex's case: "The Level 2 or Level 3 points must be used as orthogonal basis labels for a specified one-dimensional projective measurement." In textbook quantum mechanics t is the parameter of the state ψ(x, t), not an outcome; the outcomes of a position measurement are places at the time of the measurement, with probabilities normalized at each t; no self-adjoint time is conjugate to a Hamiltonian bounded below (Pauli, *Handbuch der Physik* 24/1 (1933); from memory). So the case is inside textbook physics only when every event of Ω has one value of t, which turns Level 2 into places at one time. When Ω holds events at two or more values of t, the textbook has no measurement whose outcomes are those events (the time at which a detector registers a particle is handled outside the projective postulate; Muga and Leavens, Phys. Rep. 338, 353 (2000); from memory). At Level 3 the textbook has no outcome that is a point of G/H. **Right:** the finite identity ψ_0^o = δ (N11b) and the agreement when Ω lies at one t. **Not right:** that the stated case is a case of the textbook at Level 2 in general and at Level 3. The difference that stands is section 10.4 and candidate 2 of the candidates file; it is premise 2's boundary L4.

### 2.5 N22a (line 1776): CONFIRMED

The case: Q = Σ_j q_j |j⟩⟨j| diagonal in the mode basis; then wtotal(q, b) = ⟨b, Qb⟩ exactly, and a roll is the vector e^{iφ}e_j left by a rank-one measurement in the mode basis, at a passing j with b_j ≠ 0. For a Q with entries off the diagonal, ⟨b, Qb⟩ carries the cross terms Σ_{j≠l} conj(b_j) Q_{jl} b_l, which wtotal does not have.

---

## 3. List A (mathematics with no textbook equivalent, reply lines 2232 to 2316)

"CONFIRMED" means: textbook physics has no statement that is the same, as Codex says. A nearest textbook statement Codex did not name is given where I know one (all from memory).

| # | Row (items) | Verdict | Note |
|---|---|---|---|
| 1 | Section 0, N8b, N11b, N19d: E × G/H, H of nine elements | CONFIRMED | Nearest: the global form of the Standard Model's group, (SU(3) × SU(2) × U(1))/Z₆ with Z₆ central (Baez and Huerta, Bull. Amer. Math. Soc. 47, 483 (2010); from memory), a group, not a set of points on which the wave lives. Here H has order 9 and is not central: its central part is {e, h₂, h₂²} (computed: h₁^a h₂^b is central exactly when 3 divides a). For the Geometry premise. |
| 2 | Section 0: Φ : E × G/H → V | CONFIRMED | — |
| 3 | Section 0: a frame as places with zero work between them | CONFIRMED | Nearest: an inertial frame, in which a free body moves uniformly (Einstein 1905, §1; from memory). |
| 4 | Section 0, N1e–f: turn factors ∏ τ_i^{turns_i} | PARTLY | Feynman and Hibbs, problem 2-6 (from memory): the sum over zig-zag paths in one coordinate gives each turn the factor iεmc²/ℏ. That is a textbook factor per turn, fixed by m and ε, in one coordinate; τ here is free and in every coordinate. Premise 2's second check, section 6.7, has the details. |
| 5 | N1a–b: options as passing labels; one draw for all frames | CONFIRMED | — |
| 6 | N1b in full | CONFIRMED | — |
| 7 | N1d: a chance function h(p) with three premises | CONFIRMED | Nearest: Gleason, J. Math. Mech. 6, 885 (1957) (from memory), Born's form from additivity over orthogonal projections in dimension 3 or more; other premises. |
| 8 | N1e, N11a–b: a collapse as a point of events or of event–internal pairs | CONFIRMED | Pauli's argument (section 2.4). |
| 9 | N2c: successive translations as collapse steps | CONFIRMED | — |
| 10 | N2d: {\|A_k\| ≤ η} as the successors | CONFIRMED | — |
| 11 | N2d: least ‖x‖ + c\|t\| | CONFIRMED | d_c is not kept by the textbook's Lorentz boosts; the document fixes the frame (N10a). |
| 12 | N2e–f: the attained least value as a collapse length | CONFIRMED | Nearest: the bound of B17 (section 4). |
| 13 | N2g | CONFIRMED | — |
| 14 | N3a | CONFIRMED | — |
| 15 | N3b | CONFIRMED | — |
| 16 | N3c | CONFIRMED | Numbers recomputed: one label gives at most \|Choice\| configurations; separate draws give 4, 8, 9, 27 for (\|Choice\|, \|F\|) = (2, 2), (2, 3), (3, 2), (3, 3). |
| 17 | N6a–d: the factor w_o, w = 1/f | CONFIRMED | The textbook side of w = 1/f would be general relativity's: not compared. |
| 18 | N6c: action as a common multiple of p_o w_o | CONFIRMED | — |
| 19 | N8b | CONFIRMED | All nine elements recomputed: e differs in no factor; h₂, h₂² in colour and electric; h₁, h₁² in spin and colour; h₁h₂², h₁²h₂ in spin and electric; h₁h₂, h₁²h₂² in all three. |
| 20 | N10a | CONFIRMED | The textbook (special relativity) has no inertial frame that moves with a massless particle (Codex's N10a block); N10a does not say which particles it covers (section 10.3). |
| 21 | N11b | CONFIRMED | — |
| 22 | N14a | PARTLY | The two-change identity is shared (right). The row reads N14a as a universal description of compensation at separated places on one chosen clock; no item states that: N14a is a theorem about a given total, and N14b keeps whose clock NOT FIXED. Codex's own D15 says the same. |
| 23 | N15a | CONFIRMED | — |
| 24 | N16d | CONFIRMED | — |
| 25 | N17a | CONFIRMED | Its textbook side (causal sets, W chapter 8) is general relativity's: not compared. |
| 26 | N17b | CONFIRMED | — |
| 27 | N19a–b | CONFIRMED | — |
| 28 | N19c | CONFIRMED | — |
| 29 | N19d | CONFIRMED | — |
| 30 | N20a | CONFIRMED | — |
| 31 | N20b | CONFIRMED | — |
| 32 | N21b | CONFIRMED | — |
| 33 | N22b | CONFIRMED | As section 1. |
| 34 | N25a | CONFIRMED | — |
| 35 | N25b | CONFIRMED | On ℝ³ a single (k, ω) mode is a plane wave, which the textbook does not include among normalizable states; in a closed box it does. The textbook's identity agrees: a one-mode packet has \|A\| = 1 at every translation. |

The three notes (lines 2274 to 2316): **N2g** (SUCC-OPT gives NEAREST for every sequence exactly when d_c takes one value on each passing set): CONFIRMED. **N19d** (the move by right multiplication with m = (M, I₃, 1) is defined on G/H exactly when m⁻¹Hm ⊆ H, here exactly when MΔ = ΔM, that is M = diag(e^{iα}, e^{−iα})): CONFIRMED; recomputed: MΔ − ΔM has the entries ±(ζ − ζ⁻¹)·β off the diagonal and 0 on it, for M = [[α, β], [−conj β, conj α]], and ζ − ζ⁻¹ ≠ 0; the Weyl element W = [[0, 1], [−1, 0]] has W⁻¹ΔW = Δ², which the colour factor excludes (it would need a = 2 against ζ^{a} = ζ). **N20b and Bell's comparison** (a fixed-setting joint distribution is always one label's image; setting independence is not in the items): CONFIRMED.

---

## 4. List B (textbook mathematics the document does not have, reply lines 2320 to 3124)

| Entry | Textbook statement right? | Absent from the document? | Verdict |
|---|---|---|---|
| B1 State space: rays; ρ ≥ 0, Tr ρ = 1 | Yes | Yes (V NOT FIXED, section 0) | CONFIRMED |
| B2 What fixes the step table: U = e^{−iHΔt/ℏ}; time-ordered exponential; unitarity; composition | Yes | Yes | CONFIRMED |
| B3 Composition of path sums; turns at a join | Yes. turns_i(γ₂∘γ₁) = turns_i(γ₁) + turns_i(γ₂) + χ_i checked by enumeration on one coordinate, steps in {−1, 0, +1}, both parts of 0 to 5 steps: 132,496 pairs, no failure. A step +1 then a step −1: one turn, none in either part | Yes (the document does not assert composition) | CONFIRMED |
| B4 Sums over continuously many paths: Trotter 1959 (line 2434); the free kernel (m/(2πiℏt))^{3/2} e^{im\|x_b−x_a\|²/(2ℏt)}; the time-sliced form | Yes | Yes (the document is finite) | CONFIRMED |
| B5 E² = m²c⁴ + c²\|p\|²; the second-order scalar wave equation; Dirac 1928 with its anticommutation relations | Yes | Yes | CONFIRMED |
| B6 Back steps in t: U(t₁, t₂) = U(t₂, t₁)†; Feynman 1949's time-ordered two-point function | Yes | Yes (in this document) | CONFIRMED |
| B7 Completeness Σ E_o = I of a measurement | Yes | Yes | CONFIRMED |
| B8 Conditioning; removing amplitudes before squaring changes ratios, N2b removes whole options | Yes | Yes | CONFIRMED |
| B9 State after a measurement; an immediate repeat gives P(a′ \| a) = δ_{aa′} | Yes | Yes | CONFIRMED (bears on N16d under identifications: section 10.3) |
| B10 Continuous position; P(X = x₀) = 0 for a square-integrable density | Yes | Yes | CONFIRMED |
| B11 When and where: sequential measurement at t₁ < ⋯ < t_n; no universal tick | Yes | Yes | CONFIRMED |
| B12 Sharp totals, means, single outcomes; [S, Q] = 0 gives (q_f − q_i)⟨f\|S\|i⟩ = 0 | Yes (⟨f\|SQ − QS\|i⟩ = (q_i − q_f)⟨f\|S\|i⟩) | Yes | CONFIRMED |
| B13 Local conservation, ∂_tρ + ∇·j = 0 and its integral over a closed surface | Yes for its flat form; its lines on curved spacetime are general relativity's: not compared | Yes (N14a states a total only) | CONFIRMED (flat form) |
| B14 Separated places: [M_a ⊗ I, I ⊗ N_b] = 0; Σ_b p(a, b) independent of the far setting; commutation at spacelike separation | Yes (signature (+, −, −, −)) | Yes | CONFIRMED |
| B15 Clauser, Horne, Shimony and Holt 1969: the bound 2; the singlet E(a, b) = −a·b reaches 2√2 | Yes | Yes | CONFIRMED |
| B16 Earlier outcomes: Σ_b p(a, b) = p(a); conditioning on a later outcome | Yes | Yes | CONFIRMED |
| B17 Mandelstam and Tamm 1945; Fleming 1973: arccos\|⟨ψ(0), ψ(t)⟩\| ≤ ΔE\|t\|/ℏ; overlap ≤ η needs \|t\| ≥ ℏ arccos(η)/ΔE | Yes | Yes | CONFIRMED (note in section 10.5) |
| B18 Survival: lim_{t→0}(1 − S(t))/t² = (ΔE)²/ℏ²; (1 − p)ⁿ = e^{−λnτ} with λ = −ln(1 − p)/τ; Khalfin's long-time result | Yes (the limit checked symbolically on three energies; the identity checked) | Yes | CONFIRMED |
| B19 Two-body decay: E₁ = (M² + m₁² − m₂²)c²/(2M), \|p\| = (c/(2M))√([M² − (m₁ + m₂)²][M² − (m₁ − m₂)²]) | Yes (E₁ + E₂ = Mc² and E_i² = c²p² + m_i²c⁴ checked symbolically) | Yes | CONFIRMED |
| B20 Causal boundaries | General relativity | — | NOT CHECKED (not compared) |

**Textbook statements on these questions that list B does not have** (from memory; each bears on an item named):
- The superselection of electric charge (Wick, Wightman and Wigner 1952): bears on N22b (section 1).
- Pauli's argument that t is not an outcome (Pauli 1933): bears on N1e and N11a (section 2.4).
- The quantum Zeno observation: with n equally spaced ideal measurements during a π pulse, the textbook gives the chance ½(1 − cosⁿ(π/n)) of the upper level at the end: 1, 1/2, 3/8 for n = 1, 2, 4 (computed exactly); observed by Itano, Heinzen, Bollinger and Wineland, Phys. Rev. A 41, 2295 (1990). Bears on N2d and N16d under identifications (section 10.3). Not on file.

---

## 5. List D (textbook mathematics the document uses without naming it, reply lines 3238 to 3474)

"CONFIRMED" means: the document uses the statement and names no textbook source for it.

| Entry | The document's sentence that uses it | Verdict |
|---|---|---|
| D1 Squared norms as probabilities | N1a: "When Q_pass > 0, odds(o) = ‖B_o‖²/Q_pass for o ∈ O" (Born's postulate restricted to the passing outcomes; the document cites OC COL-7 (a) and the Lean `odds`) | CONFIRMED |
| D2 Normalization and conditioning | N2b: "Q_o = P_o/s for o ∈ K and Q_o = 0 otherwise" | CONFIRMED |
| D3 Additivity | N1d (1)–(3): "h(p + q) = h(p) + h(q) whenever p, q ≥ 0 and p + q ≤ 1; (2) h(p) ≥ 0; (3) h(1) = 1" (Kolmogorov's axioms written for a function of the share; Kolmogorov 1933, from memory); OC's names for them are quoted UNTRACED | CONFIRMED |
| D4 Paths as sums of products | Section 0: "the sums G_n^τ(b, a) over all paths with turn factors (P2 section 0, M1, M3b, M5a)"; Feynman 1948 not named | CONFIRMED |
| D5 A point source | N1f: "ψ_0^o(b) = 1 if b = o, and 0 otherwise" (the initial value of the textbook's kernel; proved in the document) | CONFIRMED |
| D6 Centres and first moments | N12a: "centre = Σ_i p_i w_i x_i / Σ_i p_i w_i"; N23b (ii): "the centre ∫y\|ψ′(y)\|² dy/∫\|ψ′\|²" | CONFIRMED |
| D7 Normalized overlaps | N16a: "A(−, +) = Σ_j conj(b⁻_j)·b⁺_j / √(Q⁻Q⁺)" | CONFIRMED |
| D8 Plane-wave phases | Section 0: "A(x, t) = Σ_j r_j e^{i(k_j·x − ω_j t)} (9.9 line 313 ...)" | CONFIRMED |
| D9 Phases keep squares | N16b and N23b (i): "\|e^{iθ_j}\| = 1" (proved) | CONFIRMED |
| D10 A translated density | N23b (ii): "\|ψ′(y)\|² = \|ψ(y − D)\|²" (proved) | CONFIRMED |
| D11 The mean of a diagonal quantity | N22a: "wtotal(q, b) = Σ_j q_j \|b_j\|²" | CONFIRMED |
| D12 The rank-one outcome | N22a's roll. **The document does name it as the textbook's**: N22f quotes OC, "Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out")" | PARTLY: the identity is right; "without saying so" is not. |
| D13 Independence | N20b: "Two independent separate draws with the probabilities P₁ and P₂ give (y₁, y₂) with probability P₁(y₁)·P₂(y₂)" | CONFIRMED |
| D14 Conditional survival; the geometric case | N24a: "S_n = ∏_{k=1}^{n}(1 − p_k)"; N24b: "the mean of N is 1/p" (recomputed exactly for p = 1/3, 1/2, 1: S_n = (2/3)ⁿ, (1/2)ⁿ, 0 for n ≥ 1; Σ_{n≥0}(1 − p)ⁿ = 1/p) | CONFIRMED |
| D15 Additive totals | N14a: "Y(T) = Y₀ + d·[T ≥ T₁] − d·[T ≥ T₂]" | CONFIRMED |
| D16 The group names | Section 0: "G = SU(2) × SU(3) × U(1)"; N8b: the "spin", "colour" and "electric" factors; N19d: "the spin factor" | PARTLY: the use of the textbook's names without a source is right. Left out: in the textbook's Standard Model the SU(2) factor is weak isospin and the U(1) factor weak hypercharge, with Q = T₃ + Y/2 (Glashow 1961, Weinberg 1967, Salam 1968; from memory), and spin is a representation of the rotation group of space (Wigner 1939; from memory). The document names the SU(2) factor spin and the U(1) factor electric. A difference in which attribute each factor carries; for the Geometry premise. |

A further use not in list D: N14a's example "energy and momentum together, OC's Y_A = (E_A, P_A)" is the textbook's grouping of energy and momentum into one vector (special relativity); an example only, nothing rests on it.

---

## 6. AGREES (all 26 checked)

The required sample, every third AGREES in the reply's order starting with the first, is marked S: N1a, N1f, N5a, N7a, N13a, N16b, N20b, N22d, N24a (9 of 26). No item labelled MODEL PREMISE has the verdict AGREES (N1b has AGREES IN A SPECIAL CASE, N22b DISAGREES, the other seven SILENT).

| Item | Check | Verdict |
|---|---|---|
| N1a (S) | Conditional Born probability over the passing outcomes; an option with a vector b_o is a degenerate outcome, p(o) = ‖P_o ψ‖². Example recomputed exactly: shares 1/2, 1/3 (passing), 1/6 (not passing), 0 (passing): Q_pass = 5/6, odds 3/5, 2/5, 0, 0, sum 1 | CONFIRMED |
| N1c | Finite sums of nonnegative terms; the empty and zero cases | CONFIRMED |
| N1d | Cauchy's equation with h ≥ 0 on [0, 1] gives h(p) = p; Codex: the scalar theorem from memory, and the textbook's link from states to squares is a separate postulate | CONFIRMED |
| N1f (S) | U(t, t) = I; ⟨b\|o⟩ = δ_{bo}; independent of the table and the turn factors (N1f's proof) | CONFIRMED |
| N2a | P(o \| K) = 0 off K with P(K) > 0 | CONFIRMED |
| N2b | Conditioning; Q′_i P_j = Q′_j P_i characterizes it; s = 1 and zero shares included | CONFIRMED |
| N5a (S) | Σ over the support = 1, off it 0; at a collapse N1b gives the support | CONFIRMED |
| N6b | ∂P_i/∂w_i = p_i R/(p_i w_i + R)² (recomputed); P_i = 1 when R = 0 | CONFIRMED |
| N6c | Proportional vectors give equal normalized vectors, and only they; on the passing set | CONFIRMED |
| N7a (S) | Support inside the passing set; at a collapse N1b gives the drawn label | CONFIRMED |
| N12a | A barycentre with the factors p_i w_i. Against the textbook's position mean Σ_i p_i x_i the two agree when w is one number on the occupied places (N12b (ii)); w = 1/f is the Geometry's factor, and its textbook side would be general relativity's: not compared | CONFIRMED |
| N12b | Convex hull; a common factor cancels; a common shift D moves the centre by D | CONFIRMED |
| N13a (S) | Exact: changes 11/25, 1/2, −12/25 (0.44, 0.5, −0.48) under reading (i) and 11/25, 1/2, 13/25 under (ii); successive differences 53/50, 1/50 and 53/50, 51/50; second differences −26/25 = −1.04 and −1/25 = −0.04, as Codex prints | CONFIRMED |
| N14a | The two-change identity; residual d on [T₁, T₂) and −d on [T₂, T₁) | CONFIRMED |
| N16a | Normalized inner product | CONFIRMED |
| N16b (S) | ⟨b, Db⟩/‖b‖² = Σ_j (\|b_j\|²/‖b‖²) e^{iθ_j}; with k = p/ℏ, ω = E/ℏ the overlap of a packet with its translate (the textbook's survival amplitude when x = 0) | CONFIRMED |
| N16c | \|A\| ≤ 1; \|A\| ≥ 2r_m − 1; two equal shares: \|A\|² = (1 + cos(θ₁ − θ₂))/2 (checked symbolically), zero exactly when e^{i(θ₁−θ₂)} = −1 | CONFIRMED |
| N18a | A common shift keeps every difference | CONFIRMED |
| N20b (S) | One common label λ = o with f_i(o) = component_i(T, o, z_i); independence is the product of the marginals; P(y, y′) = 0 < P₁(y)P₂(y′) under the item's positivity | CONFIRMED |
| N21b | The ratio test with a_i = m_i p_i; one occupied passing option always keeps its odds | CONFIRMED |
| N22c | The conditional implication; its antecedent is N22b (section 1) | CONFIRMED |
| N22d (S) | Every roll keeps the mean exactly when every passing occupied mode reads the mean; toy recomputed: mean 1, readings 0 and 2 | CONFIRMED |
| N22e | An eigenvector of the mode basis: every outcome is e^{iφ}e_j and keeps every diagonal total | CONFIRMED |
| N23b | Phases keep \|b_j\|²; a translation keeps the norm and moves the centre by D when the first moment exists; a roll leaves one occupied mode | CONFIRMED |
| N24a (S) | S_n = ∏(1 − p_k) with p_k the conditional chance at a reached opportunity | CONFIRMED |
| N24b | Geometric distribution, P(N > n) = (1 − p)ⁿ, finite with probability 1 for p > 0, mean 1/p; S_n = 1 for every n exactly when every p_k = 0. The textbook's quantum survival is not exactly exponential at short and long times (B18); N24b is conditional on a constant p and makes no claim for a named parent, so no difference stands | CONFIRMED |

---

## 7. SILENT (22 blocks)

| Item | Verdict | Note |
|---|---|---|
| N2c | CONFIRMED | — |
| N2d (MODEL PREMISE) | CONFIRMED | Nearest textbook statement: the bound of B17, a bound and not a selection. |
| N2e | CONFIRMED | — |
| N2f | CONFIRMED | — |
| N2g | CONFIRMED | — |
| N3a | PARTLY | The textbook has a statement on the same question: its update acts from the time T of the measurement on and leaves the state at earlier times as it was (Codex's own N3d block: ρ(t′) for t′ > T). That map is of N3a's type in the case where the components leave every frame before T unchanged; the type allows more and requires no change (N15a). No difference stands; "SILENT" is not exact. |
| N3b (MODEL PREMISE) | CONFIRMED | — |
| N3c | CONFIRMED | — |
| N8b | CONFIRMED | See list A row 1. |
| N10a (MODEL PREMISE) | CONFIRMED | See list A row 20. |
| N11b | CONFIRMED | — |
| N15a | PARTLY | As N3a: the textbook's marginal identity Σ_b p(a, b) = p(a), which Codex gives, is a statement on the same question; no equation of the document contradicts it (Codex says so). "SILENT" is not exact. |
| N16d (MODEL PREMISE) | CONFIRMED | Section 10.3 for repeatability. |
| N17a | NOT CHECKED | Its textbook side is general relativity's causal sets: not compared. |
| N17b (MODEL PREMISE) | CONFIRMED | — |
| N19a | CONFIRMED | — |
| N19b | CONFIRMED | — |
| N19c | CONFIRMED | — |
| N19d | CONFIRMED | List A note. |
| N20a (MODEL PREMISE) | CONFIRMED | — |
| N25a (MODEL PREMISE) | CONFIRMED | — |
| N25b | CONFIRMED | List A row 35. |

---

## 8. THE DOCUMENT STATES NOTHING (30 blocks) and OUT OF THE DOCUMENT'S SCOPE (4)

For these Codex was to give the textbook's statement and its kind, and nothing more. I checked that each statement is the textbook's and that none is offered to fill the item.

| Items | Verdict | Note |
|---|---|---|
| N1g, N1h, N2h, N2i, N2j, N3d, N3e, N6d, N6e, N8a, N9a, N10b, N11c, N12c, N13b, N15b, N16e, N18b, N18c, N19e, N21a, N21c, N22f, N22g, N23a, N24c, N24d | CONFIRMED (27) | The statements are the textbook's (POVM completeness; the update; P_{ψ→φ} = \|⟨φ, ψ⟩\|²; ρ(t′) after T; ∫_D \|ψ\|² dμ; the invariant measure on G/H; kL = 2πn; the Lorentz transformation and the centre-of-momentum frame; e^{−iHΔt/ℏ}; ρ_{B\|a} = ρ_B for a product state and Σ_a p(a)ρ_{B\|a} = ρ_B in general; Q_tot and an eigenvalue kept under a commuting U; E² = c²p² + m²c⁴, p = ℏk, E = ℏω; Lüders's update; return and survival probabilities; arccos\|⟨ψ, φ⟩\|). None is offered as a fill. N23a is one of the four items the document's section 10 lists as near "how it works", and the author marked it "not solvable until de have fully defined N5"; Codex's block gives the textbook's update as the textbook's statement only. |
| N14b | CONFIRMED | Its special-relativity part: Δt′ = −γvΔx/c² at Δt = 0 (computed: −vΔx/(c√(c² − v²))). Its line on time functions is general relativity's: not compared. |
| N17c, N17d | NOT CHECKED (2) | Their textbook sides are general relativity's (W chapters 8 and 12): not compared. (N17d's flat formula for the sections of the causal past, ‖x − x_P‖ ≤ c(t_P − t), is right.) |
| N4a, N4b, N4c, N4d | CONFIRMED (4) | Textbook statements only (p(o) = Tr(ρE_o); the conditional state and ⟨f\|S\|i⟩; Heisenberg's equation for a part's energy; for spin ½, p_± = (1 ± m·n)/2, checked symbolically). None is offered as a way to fill the items, none is called a gap, and no mechanism is proposed. |

---

## 9. The totals, the [SOURCE TERM] marks, section 7 and Appendix D of the reply

- **The totals line** (line 3587): "89 items — AGREES 26 | AGREES IN A SPECIAL CASE 5 | DISAGREES 1 | SILENT 22 | THE DOCUMENT STATES NOTHING 31 | OUT OF THE DOCUMENT'S SCOPE 4". The reply has 88 item blocks: N20c (NOT STATED ON FILE: the split of the internal directions that "its own block" is read in) has none; it appears only in Appendix D (line 3570). The blocks give 26, 5, 1, 22, **30** and 4. **PARTLY.** Had N20c been given a block, its verdict by the note would be THE DOCUMENT STATES NOTHING, and the line would be right.
- **The [SOURCE TERM] number** (line 3589): 2 marks, at lines 92 and 2434. **CONFIRMED.** Note: at lines 1410, 3229 and 3550 the reply uses general relativity's two-word name for a black hole's boundary, and it uses a LaTeX command for upright names throughout. Neither was on the word list Codex was given; both are on the author's.
- **Section 7, the premise table** (lines 3480 to 3502): the physical premises, their dependents and their labels match the items; "Raw observations carrying the comparison: none" is right. **CONFIRMED.**
- **Section 7, "General relativity comparison"** (lines 3504 to 3550): **NOT CHECKED** (general relativity: not compared). Its special-relativity formula for simultaneity is the one checked under N14b.
- **Appendix D** (lines 3554 to 3573): outside the task Codex was given. It offers no textbook statement and no mechanism, and it leaves N4a to N4d out. It calls the NOT FIXED and NOT STATED ON FILE items "open gaps" and gives a column "What would establish the missing identification". That column is not a proposal of the document's and is not for the author as one; the items stand as the document labels them. Its row on N23a touches one of the four items the document's section 10 lists as near "how it works". No verdict.

---

## 10. What Codex missed

### 10.1 The textbook's superselection of electric charge (N22b)

Section 1.1. It narrows the DISAGREES of N22b and list C to energy and momentum.

### 10.2 The single-event observation on file does not decide N22b

Hofstadter and McIntyre 1950, on file (`premise.json`, observed line 4): single scattering events of gamma rays, the two pulses within ±1.5×10⁻⁸ second of the set delay. It registers agreement in time, not the totals, and its input is not prepared with two values of a total; where an input's total has one value, both sides give the same. The deciding observation needs an input with two passing occupied values of one total (section 1.3); not on file.

### 10.3 Textbook statements whose document side is NOT FIXED or NOT STATED ON FILE

No difference stands in the mathematics for any of these; each would stand only under an identification the document does not make.

- **Repeatability and the Zeno observation, against N2d and N16d.** In N2f's proof (0, 0) is not in Pass(A, η), since |A(0, 0)| = 1 > η: the configuration never stays where it was from one collapse to the next. The textbook: an immediately repeated ideal measurement leaves the state as it was (B9, P(a′ | a) = δ_{aa′}), and measurements may be as close as one likes (the Zeno formula in section 4; Itano and others 1990, from memory, not on file). These part only if a registration is a collapse (a model part in `premise.json`), the textbook state is the document's packet, and the textbook overlap is the pairing; the physical pairing is NOT FIXED (N16e) and η is NOT FIXED (N2j).
- **Earlier frames (N3a, N15a; the author's S15).** The textbook's update acts from T on; later outcomes leave an earlier outcome's marginal as it was (B16). The type of N3a allows a change at an earlier frame and requires none (N15a); which earlier readings a collapse keeps is NOT FIXED (N15b). The author's S15, "collapse changes things in the past, future and present", is a sentence; no item gives it mathematics. Observation: a durable reading made before T, read again after T; not on file.
- **One reading T at separated places (N14a, N14b).** Special relativity (Einstein 1905, §§1 and 2; from memory): two separated events with Δt = 0 in one frame have Δt′ = −γvΔx/c² in another. Whose time T is across separated bodies is NOT FIXED (N14b), so no difference stands. The document's section 10 lists this premise among those of general relativity, as OC names them; it is not developed here. The files name "clocked onsets at separated sites" and "the swapped-site comparison" (section 10, item 6: named only, no reading on file).
- **One-mode packets (N25a, N25b).** The textbook admits a state with one wave vector and one frequency in a closed box and admits measurements on it; N25b (ii) shows that no next step passes for such a packet, so under N25a the collapse does not act there. Where the collapse acts is NOT FIXED (N17c). Not on file.
- **Massless particles (N10a).** The textbook has no inertial frame that moves with a massless particle. N10a does not say which particles it covers. No observation known to me would decide this as it stands.

### 10.4 Pauli's argument (N1e, N11a)

Section 2.4. The textbook's outcomes are places at one time; Level 2's are events. This is premise 2's boundary L4 seen from the Collapse.

### 10.5 The N2g toy attains the textbook bound (an agreement; it decides nothing)

For two modes with equal shares and frequencies ω₁, ω₂, ΔE = ℏΩ_Δ/2 with Ω_Δ = |ω₂ − ω₁|, and the textbook bound of B17 gives |t| ≥ ℏ·arccos(η)/ΔE = 2·arccos(η)/Ω_Δ, which is N2g's t_η exactly (checked symbolically); the overlap |cos(Ω_Δ t/2)| equals the bound cos(ΔE·t/ℏ) for |t| ≤ πℏ/(2ΔE). Codex's B17 says the textbook "gives neither universal attainment of the bound"; the document's toy is a case of attainment. The toy is not load bearing.

### 10.6 The group G (for the Geometry premise)

List A row 1 and D16: the textbook's global form (SU(3) × SU(2) × U(1))/Z₆ with Z₆ central, against H of order 9 with central part {e, h₂, h₂²}; and the textbook's attributes of the SU(2) and U(1) factors against the document's names. Both belong to the Geometry premise; not candidates of this premise.

---

## 11. What Codex got wrong or only partly right

1. N22b, C1 and the final assessment: the textbook side "permits nonzero variance of a conserved quantity" is too wide; not for electric charge.
2. N11a: the special case named is inside textbook physics only when every event of Ω has one value of t (Level 2); not at Level 3.
3. List A, turn factors: the textbook has a factor per turn in one coordinate (Feynman and Hibbs).
4. List A, N14a: the row gives the document a reading no item states.
5. D12: the document does name the roll as the textbook's projection (N22f).
6. D16: leaves out that the textbook's SU(2) and U(1) factors carry weak isospin and weak hypercharge, and spin belongs to the rotation group of space.
7. N3a and N15a, SILENT: the textbook has statements on the same question; they are of the document's type.
8. The totals: 88 blocks (N20c has none), 30 THE DOCUMENT STATES NOTHING.

No formula and no number of Codex's that I recomputed is wrong.

---

## 12. What I did not read, and what I could not check

**Not read.** The folder `premise_collapse\lean\` (by the brief). The author's messages, OC, REF, MAP, P2 and GEO beyond what the document quotes. The REPLY_check_math files. Everything in the reply was read.

**Could not check.** Every textbook place, Codex's and mine (chapters, sections, papers, years): no web and no books here; all are from memory. In particular: that baryon number is excluded from superpositions in the textbook (textbooks differ); the details of Itano and others 1990; the exact form of Feynman and Hibbs problem 2-6; the place and wording of the superselection statement of Wick, Wightman and Wigner 1952.
