# Second check of Codex's textbook findings on premise 2

18 December 2026. Written by Claude (a second, independent checker; not the lead).

**What was checked.** Codex's two textbook comparisons (`codex_check_v0.1/REPLY_textbook.md`, of version 0.1; `codex_check_v0.3/REPLY_textbook.md`, of version 0.3) and the lead's summary `..\..\mapping\CANDIDATES_from_premise2_textbook_check_2026-12-18.md`, against the current mathematics `PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.4.md`. Each finding was worked out first, then compared with Codex's argument. Numbers were recomputed in exact arithmetic (Python `fractions`) or at 40 significant digits (`mpmath`); matrix claims were checked on random symmetric unitary matrices (`numpy`). Scripts: the scratchpad files `check1.py`, `check2.py`, `check3.py` (not kept; every result they gave is written below).

**What this is not.** It does not say which side is right. Agreement with a textbook is not a result here and a difference is not an error. Nothing in the document is weakened, changed or filled in. No web was used: every textbook place is from memory, and places marked "from memory" could not be checked against the book.

**Verdicts.** CONFIRMED, WRONG (with what is right), PARTLY (with which part), NOT CHECKED (with why).

**Words.** Where this report names a theory whose usual title holds a word it may not use, it names the object instead (for example "the time-ordered two-point function of a free real scalar").

---

## 1. The boundaries

### 1.0 Summary

| # | Source | Verdict | One line |
|---|---|---|---|
| C1 | candidates; v0.1 C1; v0.3 C3 row 1 | CONFIRMED | Exact; the textbook side is the nonrelativistic time-sliced form only. |
| C2 | candidates; v0.1 C2; v0.3 C3 row 2 | CONFIRMED | Exact; rests on the lead's general setting, not on a premise. |
| C3 | candidates; v0.1 C3; v0.3 C3 row 4 | CONFIRMED | Exact; the textbook's second-order wave has the same property (note 1.3). |
| C4 | candidates; v0.1 C4 | PARTLY | The mathematics is right; "the textbook's: (none)" is not: Wigner time reversal and the common phase speak to it. |
| C5 | candidates; v0.1 C5 | CONFIRMED | Exact; version 0.4 now states the conserved flow itself. |
| C6 | candidates; v0.1 C6 | CONFIRMED | Exact; the textbook's negative-time factor is the factor M16b chooses (see C7). |
| C7 | candidates; v0.3 C3 row 6 | PARTLY | Exact against inverse evolution; the textbook also has the M16b factor (C6), and the document does not say the author chose M16b. |
| C8 | candidates; v0.3 C3 row 8 | PARTLY | Exact against a single-valued scalar wave; the textbook also has parts that close over two turns (half-whole spin; conical intersections), and twisted conditions. |
| C9 | candidates; v0.3 C3 row 3 | CONFIRMED | Exact. |
| L1 | v0.3 C3 row 5, left out of the candidates file | CONFIRMED | M9b against Wigner time reversal; a sharper instance below. |
| L2 | v0.3 C3 row 7, left out | PARTLY | Written for v0.3's "Pψ ≠ 0"; restated here for v0.4's Cψ = ψ; it rests on the author's chosen meaning. |
| L3 | v0.3 C3 row 2 | CONFIRMED | The same boundary as C2. |
| L4 | v0.3 C1 (M11c) | CONFIRMED | The candidates file is right that this was an error of mathematics, corrected in v0.4. |
| L5 | v0.3 C2 (M13c) | CONFIRMED | The same: an error of mathematics, corrected in v0.4. |
| R1 | candidates, "For the requirements document" (1) | CONFIRMED | Same as C2. |
| R2 | candidates, "For the requirements document" (2) | CONFIRMED | The rotation formula is exact. |

### 1.1 C1. M2b against the time-sliced formula

- **(a) Our side.** M2b (MODEL PREMISE): for every i ∈ ι there are ω, ω′ with U(ω′, ω) ≠ 0 and δ_i(ω′, ω) > 0, and there are ω, ω′ with U(ω′, ω) ≠ 0 and δ_i(ω′, ω) < 0; in particular for i = t. M11b repeats it for t. Stated correctly.
- **(b) The textbook's side.** Feynman, Rev. Mod. Phys. 20, 367 (1948), and Feynman and Hibbs (1965), chapter 2: the times of a sliced path increase, Δt_k = t_k − t_{k−1} > 0. Correct, and the textbook's. It is the textbook's nonrelativistic time-sliced form, not all of textbook physics: paths ordered by another parameter, along which x⁰ goes both ways, are in Stueckelberg, Helv. Phys. Acta 14 (1941); Feynman, Phys. Rev. 76, 749 (1949); Schwinger, Phys. Rev. 82, 664 (1951) (all from memory). Codex says this in its M2b blocks.
- **(c) The exact difference.** "∃ ω, ω′: U(ω′, ω) ≠ 0 and δ_t(ω′, ω) < 0" and "∀ ω, ω′: U(ω′, ω) ≠ 0 ⇒ δ_t(ω′, ω) > 0" cannot both hold for one table. Correct; M2c proves the second for Level 1.
- **(d) What it rests on.** M2b and M11b, labelled MODEL PREMISE (S11: "So this part is your model premise"; `premise.json` lists "steps both ways in every coordinate, t included (M2b, M11b)" as a part of the model, anchor msg_2149).
- **Verdict: CONFIRMED.**

### 1.2 C2. Any step table against a step that keeps the total

- **(a)** Section 0: U : Ω × Ω → ℂ with no condition. Stated correctly. (Sections 2 and 4 take V and C unitary.)
- **(b)** A closed system's step is unitary, U†U = UU† = 1: Sakurai and Napolitano, *Modern Quantum Mechanics*, chapter 2; Nielsen and Chuang, §2.2, postulate 2 (from memory). Correct. The textbook also has steps that do not keep the total outside closed systems (Kraus matrices with Σ_r M_r†M_r = 1, Nielsen and Chuang §2.2 and chapter 8), so the boundary is with closed-system evolution.
- **(c)** K = 2·1 gives K†K = 4·1 ≠ 1. Correct. Two further exact instances inside the document: the Level 1 table satisfies U^(M+1) = 0 even when every K_k is unitary (Codex v0.1 B2, v0.3 B1.5; true, since each step raises k by one), so the document's U is never unitary in Level 1; and the M11c table loses half the total in one step for every τ (section 6, item 6.3).
- **(d)** The lead's choice of a general setting (section 0 was written by the lead). No MODEL PREMISE and no sentence of the author's asks for a table that does not keep the total.
- **Verdict: CONFIRMED.**

### 1.3 C3. The two-way family in t against a step that keeps the total

- **(a)** M9a: ½(Vⁿ + (V⁻¹)ⁿ) = Re(Vⁿ) for V symmetric and unitary; M9a's (v0.2) and (v0.4) text states the norm property itself. Stated correctly.
- **(b)** Unitarity of U(t, t₀) (Sakurai and Napolitano, chapter 2). Correct for first-order evolution.
- **(c)** Every symmetric unitary V is e^{−iHε/ℏ} with H real symmetric (M9.0: C and S are commuting real symmetric matrices, so one real orthogonal matrix diagonalises both). Then Re(Vⁿ) = cos(Hnε/ℏ) and (Re Vⁿ)†(Re Vⁿ) = cos²(Hnε/ℏ) = 1 − sin²(Hnε/ℏ). It is 1 for every n exactly when cos²(Eε/ℏ) = 1 for every eigenvalue E, that is when every eigenvalue of V is +1 or −1. V = i·1 gives Re V = 0 (recomputed). All correct.
- **Note.** The textbook has an object of exactly this form: the solution of the second-order equation ℏ²φ″ = −H²φ with φ′(0) = 0, which is cos(Ht/ℏ)φ(0) (the Klein–Gordon equation when H² = m²c⁴ − ℏ²c²∇², Codex v0.3 B4.19). For that equation ‖φ‖ is not kept either; what is kept is ‖φ‖² + ‖ℏH⁻¹φ′‖² (its derivative is 2⟨φ, φ′⟩ − 2⟨H⁻¹φ′, Hφ⟩ = 0 for H real symmetric), which equals 4‖ψ‖² when φ = 2 Re ψ. So the boundary is with first-order evolution; against the textbook's second-order equation there is no difference in this respect. Neither reply says this.
- **(d)** The lead's: S9 is the lead's sentence; the equal factors ½, the same sign and the back step V⁻¹ are the lead's (M9c DIFFERENCE; M11c DIFFERENCE). The candidates file says so.
- **Verdict: CONFIRMED.**

### 1.4 C4. A real wave and "the same at −t as at t"

- **(a)** M12a: φ = ψ + conj(ψ) is real; its (v0.2) note gives ψ(t) = i·e^{−iEt/ℏ}, φ(t) = 2 sin(Et/ℏ). Stated correctly.
- **(b)** The candidates file writes "(none)" for the textbook. That is not so. (i) Wigner time reversal (Sakurai and Napolitano, chapter 4, from memory): for spinless motion with a real H, the time-reversed solution of ψ is conj(ψ(−t)), and a path symmetric under time reversal has ψ(−t) = conj(ψ(t)) up to a common phase. (ii) The common phase (Nielsen and Chuang §2.2): ψ and e^{iα}ψ are one state.
- **(c)** 2 sin(Et/ℏ) is right: i e^{−ix} − i e^{ix} = 2 sin x. The general exact statement: for H real symmetric, φ(−t) − φ(t) = −4 sin(Ht/ℏ)·Im ψ(0), so φ is the same at −t as at t exactly when H·Im ψ(0) = 0, that is (H invertible, as in M12b) exactly when ψ(0) is real. The document's two waves ψ = e^{−iEt/ℏ} (φ = 2 cos(Et/ℏ), even) and ψ = i·e^{−iEt/ℏ} (φ = 2 sin(Et/ℏ), odd) differ by the common factor i: in the textbook they are one state. Checked numerically for a random real symmetric 3 × 3 H: the difference φ(−t) − φ(t) is 5.1 × 10⁻¹⁶ for ψ(0) real and 1.29 for ψ(0) times i.
- **(d)** The lead's: S12 is the lead's sentence and M9b the lead's definition. Section 4 says that the author chose the meaning of M7d, not M9b.
- **Verdict: PARTLY.** The mathematics and the difference are right; "the textbook's: (none)" is wrong (Wigner time reversal and the common phase are the textbook's statements on exactly this).

### 1.5 C5. M13c's flow against the conserved flow

- **(a)** M13c takes j(x) = (ℏ/(m·h))·Im(conj(ψ(x))·ψ(x + h)) as a DEFINITION ("the textbook's expression"). Version 0.4 adds the conserved flow J and the condition κ = ℏ²/(2mh). Stated correctly.
- **(b)** J(a, b) = −(2/ℏ)·Im(conj(ψ(a))·H(a, b)·ψ(b)) with d|ψ(a)|²/dt = −Σ_b J(a, b) follows from iℏψ′ = Hψ for every Hermitian H (re-derived: d|ψ_a|²/dt = 2 Re(conj ψ_a · (−i/ℏ)Σ_b H_ab ψ_b) = (2/ℏ)Σ_b Im(conj ψ_a H_ab ψ_b); J(b, a) = −J(a, b)). It is the textbook's lattice current (place from memory: lattice transport texts such as Datta, *Electronic Transport in Mesoscopic Systems*, 1995). The textbook lattice Hamiltonian −(ℏ²/(2mh²))(ψ_{x+h} − 2ψ_x + ψ_{x−h}) has κ = ℏ²/(2mh²) and gives j in the density convention Σ_x h|ψ_x|² = 1.
- **(c)** Codex's instance recomputed: H = E·1, ψ = (1, i)/√2: J = 0 and j = ℏ/(2mh). Correct. In general, J(x, x + h) = j(x) for every ψ exactly when H(x, x + h) = −ℏ²/(2mh) with |ψ|² the odds at a place (the document's v0.4 clause), or H(x, x + h) = −ℏ²/(2mh²) with |ψ|² a density per length (Codex v0.3 C2); both recomputed.
- **(d)** The lead's: M13c takes the expression as a definition.
- **Verdict: CONFIRMED.**

### 1.6 C6. The step back as V⁻¹ against the textbook's negative-time factor

- **(a)** M11c: the back step is ½V⁻¹; with V = e^{−iHε/ℏ} its factor on an eigenvector of energy E is e^{+iEε/ℏ}. Stated correctly.
- **(b)** Free real scalar at fixed spatial momentum, ℏ = c = 1: the time-ordered two-point function is e^{−iE_p|t|}/(2E_p), E_p = √(p² + m²) (Peskin and Schroeder §2.4, from memory). Correct; the same time factor e^{−iE|t|} holds for the complex scalar and in Feynman's positron picture (Phys. Rev. 76, 749 (1949), from memory).
- **(c)** e^{iEε/ℏ} = e^{−iEε/ℏ} exactly when e^{2iEε/ℏ} = 1, that is Eε/ℏ ∈ πℤ. Correct (checked at E = 1.3, ε = 0.4: the two factors are conjugates, 0.8678… ± 0.4969…i). Note: the textbook factor at t = −ε, e^{−iEε/ℏ}, is the forward factor of V; it is M16b's choice (see C7).
- **(d)** The lead's: M11c's DIFFERENCE names the back step V⁻¹ as one of three choices of the lead's.
- **Verdict: CONFIRMED.**

### 1.7 C7. The step back as the same V against inverse evolution

- **(a)** M16b: for "n steps forward, then n steps back, each step back being V", C = V^(2n), and V^(2n)ψ = ψ exactly when ψ is a sum of eigenvectors with μ^(2n) = 1. Stated correctly.
- **(b)** Inverse evolution U(t₀, t₁) = U(t₁, t₀)⁻¹ = U(t₁, t₀)† (Sakurai and Napolitano, chapter 2). Correct and the textbook's, but not the textbook's only statement on a back step: the time-ordered two-point function at negative time carries e^{−iE|t|} (C6), the same factor per step as forward; at fixed spatial momentum its value at −nε is (2E)⁻¹ times the nth power of V's factor, which is M16b's back step, and it is the same at −nε as at +nε (M9b's "standing in t"). It is the value of a two-point function, not a product of step tables, and no textbook calls it the back step of a trip.
- **(c)** V⁻¹ = V exactly when V² = 1. Correct.
- **(d)** In the document M16b is MATHEMATICS about a trip the lead wrote down; S16 is the lead's sentence, chosen by the author, and its DIFFERENCE says "The sentence does not say what a step back in t is." Nothing in v0.4 labels M16b MODEL PREMISE or says that the author chose it. `premise.json` lists "the step back in t being the same table as the step forward (M16b)" among the parts of the model (anchor msg_2149); I cannot read that message. The candidates file's line "C7 and C8 are the two places where the author's answers of 18 December (msg_2153, msg_2154) leave textbook physics: the round trip in t that does not undo itself" is not supported by the v0.4 document for C7.
- **Verdict: PARTLY.** The difference is exact against inverse evolution; the textbook side omits the textbook's own M16b-type factor; and the document does not carry the attribution to the author.

### 1.8 C8. Parts that close over k trips against a single-valued wave

- **(a)** M19a (DEFINITION): a part on a closed direction of length L has wavelength λ when one trip multiplies it by μ = e^{2πiL/λ}. M19b: μ^k = 1 exactly when λ = kL/j; the set is all positive rational multiples of L; for λ = (p/q)L in lowest terms the least number of trips is p (recomputed: μ = e^{2πiq/p}). Version 0.4 adds: such a part with μ ≠ 1 is not stable alone (M17b) and is stable with a second part of factor conj(μ) (M18). Stated correctly.
- **(b)** A single-valued scalar wave on a ring, ψ(s + L) = ψ(s), so k = 2πn/L (the bead-on-a-ring problem of Griffiths and Schroeter, chapter 2, from memory). Correct for a scalar wave of position. Not the textbook's whole statement:
  - Half-whole spin: a rotation by 2π multiplies a spin-½ state by −1 and a rotation by 4π by +1 (Sakurai and Napolitano, chapter 3, from memory). Observed with neutrons: Rauch and others, Phys. Lett. A 54, 425 (1975); Werner, Colella, Overhauser and Eagen, Phys. Rev. Lett. 35, 1053 (1975) (from memory). This is a part that closes over two turns, μ = −1, k = 2.
  - Conical intersections (Longuet-Higgins, Öpik, Pryce and Sack, Proc. R. Soc. A 244, 1 (1958); Mead and Truhlar, J. Chem. Phys. 70, 2284 (1979); Berry, Proc. R. Soc. A 392, 45 (1984); from memory): on one loop of the nuclear coordinates round the intersection, the real electronic part changes sign, so the nuclear part must change sign too and the whole wave is single-valued; the E⊗e Jahn–Teller levels carry half-whole quantum numbers of the pseudo-rotation. This is M18 with k = 2 and μ_A = μ_B = −1 = conj(−1), one trip acting on both parts.
  - Twisted conditions ψ(s + L) = e^{iθ}ψ(s) (an Aharonov–Bohm ring, Bloch waves), with closure after q trips when θ/(2π) = p/q in lowest terms: Codex's own v0.3 B9.46 (recomputed).
- **(c)** μ = e^{2πi/k}, k ≥ 2: μ^k = 1 and μ ≠ 1. Correct. Under v0.4's M17a, stability of the whole wave is Cψ = ψ, which is single-valuedness of the whole wave when a trip is a loop; the difference then holds only for a part taken alone, which v0.4 itself says is not stable alone.
- **(d)** The author's words S18 ("My gut feeling is that the carrier wave can close over multiple trips") and S19, and the lead's DEFINITION M19a; the document says "The reading 'the carrier is ψ_A and the signal is ψ_B' is the lead's." Nothing here is labelled MODEL PREMISE.
- **Verdict: PARTLY.** The arithmetic and the scalar statement are right; the textbook side leaves out the textbook's parts that close over two turns, observed for spin ½, and the conical-intersection pairing that has M18's form.

### 1.9 C9. Parts added then squared against squares added

- **(a)** M6: G_n^τ(b, a) = Σ_{d′} (Wⁿ)((b, d′), (a, ∅)); M3d squares this sum. M6 proves it equals M5a's path sum: the D-part is fixed by the Ω-path, it is not a free variable of its own. Stated correctly.
- **(b)** For an orthogonal label that is not observed, P(b) = Σ_d |Ψ(b, d)|² (Nielsen and Chuang §2.4, partial trace). In the zig-zag path sum of Feynman and Hibbs, Problem 2-6, the direction is the spinor index and the density is |ψ₊|² + |ψ₋|² (the Dirac density ψ†ψ). Correct and the textbook's.
- **(c)** |Σ_d Ψ_d|² − Σ_d |Ψ_d|² = 2 Σ_{d<e} Re(Ψ_d conj(Ψ_e)) (M3e). Correct (checked on random complex numbers: 0.78122056973254… both sides).
- **(d)** The lead's DEFINITION M5a with M3b, and S6 (the lead's sentence).
- **Verdict: CONFIRMED.**

### 1.10 Boundaries in the replies' parts C that the candidates file left out

- **L1. M9b against Wigner time reversal (v0.3 C3, row 5).** (a) M9b: Φ_{−n} = Φ_n (the lead's definition). (b) Time reversal for spinless motion with real H: a path symmetric under it has Φ_{−n} = conj(Φ_n) (Sakurai and Napolitano, chapter 4, from memory). (c) Sharper than Codex's row: for every real ψ₀ and every symmetric unitary V, the forward-only family Vⁿψ₀ satisfies Φ_{−n} = conj(Φ_n) for every n (V⁻¹ = conj(V)), while it satisfies M9b only when V²ψ₀ = ψ₀ (M9c). Both hold for every n exactly when every Φ_n is real. Checked: on a random 3 × 3 case, |Φ_{−n} − conj Φ_n| ≤ 3.4 × 10⁻¹⁵ and |Φ_{−n} − Φ_n| between 1.8 and 4.6 for n = 1, 2, 3. (d) The lead's. **CONFIRMED.**
- **L2. M17a against norm preservation (v0.3 C3, row 7).** Codex's row is written for v0.3's "Pψ ≠ 0". For v0.4's "Cψ = ψ": C = −1 keeps every norm and no nonzero wave is stable; still exact. The textbook statements that bear on v0.4 more directly are Codex's own v0.3 M7d block and B7.34–35: a stationary state has Cψ = μψ with any |μ| = 1; and adding a constant E₀ to H changes the wave only by the common phase e^{−iE₀t/ℏ} with no observable effect (Griffiths and Schroeter, Problem 1.8, from memory), while it turns a trip in t into e^{−iE₀T/ℏ}C, so which waves are stable under a trip in t depends on the zero of energy. (d) M17a is "the meaning the author chose" (section 4): this is the one boundary found that rests on the author's chosen meaning. **PARTLY** (out of date as written; it stands in the revised form).
- **L3. M3d against closed-system evolution (v0.3 C3, row 2).** The same as C2. **CONFIRMED.**
- **L4. v0.3 C1 (M11c).** Version 0.3 said "the size of the wave back at step 0 fixes τ"; |τ/2| is the same for τ = 1 and τ = −1. An error of mathematics, corrected in v0.4, not a boundary with the textbook; the candidates file says so. Codex's further statement T_N(j; conj τ) = conj(T_N(j; τ)) (real coefficients), so no set of sizes separates τ from conj(τ), is correct. **CONFIRMED.**
- **L5. v0.3 C2 (M13c).** Version 0.3 said j "is the flow of the odds for the tables whose only links are between neighbouring places with one common strength"; that needs the strength ℏ²/(2mh) (or ℏ²/(2mh²) in the density convention). An error of mathematics, corrected in v0.4. **CONFIRMED.**

### 1.11 The two candidate requirements

- **R1.** "The step of a closed system keeps the total (K†K = 1)": as C2. **CONFIRMED.**
- **R2.** Under ψ → e^{iα}ψ, φ = ψ + conj(ψ) becomes φ cos α − χ sin α with χ = ℏH⁻¹φ′: by M13a, Im ψ = ½ℏH⁻¹φ′, so χ = 2 Im ψ and 2 Re(e^{iα}ψ) = 2 cos α Re ψ − 2 sin α Im ψ. **CONFIRMED.**

---

## 2. Parts B (textbook statements absent from the document)

### 2.1 First reply (version 0.1), B1 to B16

| Item | Correct textbook statement? | Absent from v0.4? | Verdict |
|---|---|---|---|
| B1 Generator: U = T exp(−(i/ℏ)∫H), H = p²/2m + V | Yes | Yes (V = e^{−iHε/ℏ} appears only as a parenthesis in section 2) | CONFIRMED |
| B2 Unitarity; columns orthonormal; Level 1 U^(M+1) = 0 | Yes (nilpotency recomputed) | Yes for the general U; sections 2 and 4 assume unitarity of V and C | CONFIRMED |
| B3 Kraus matrices, Σ M†M = 1 | Yes | Yes | CONFIRMED |
| B4 Action; free kernel; Trotter product | Yes | Yes (the action appears only as Wen's in M3f and M14) | CONFIRMED |
| B5 Continuum path integral needs a limit; Feynman–Kac | Yes | Yes (the document is finite) | CONFIRMED |
| B6 Σ Uⁿ = (1 − U)⁻¹ for spectral radius < 1; Abel mean (1 − r)(1 − rU)⁻¹ → projection | Yes (recomputed on eigenvalues) | Yes (M7e uses the Cesàro mean) | CONFIRMED |
| B7 E² = p²c² + m²c⁴; S = −mc²∫dt √(1 − v²/c²); T series | Yes; the series also converges at \|p\| = mc, not only for \|p\| < mc | Yes | CONFIRMED |
| B8 Klein–Gordon and Dirac; H_D² = (c²p² + m²c⁴)·1 | Yes | Yes | CONFIRMED |
| B9 Four meanings of a negative step in t | Yes (Θ² = −1 for spin ½ recomputed) | B9.2–B9.4 absent; B9.1 (inverse evolution) is present: M11c, and M16a in v0.4 | PARTLY |
| B10 Spacelike commutator zero; Δ_F ≠ 0 at spacelike separation | Yes | Yes | CONFIRMED |
| B11 Bond current J for any Hermitian H | Yes (re-derived) | Absent from v0.1; present in v0.4's M13c for real symmetric H | PARTLY |
| B12 −iℏ∇ for momentum; j = (ℏ/m)R²∇θ | Yes | Yes (the document says momentum has no definition in it) | CONFIRMED |
| B13 Zero modes: φ = A + Bt; V = ±1 give A + Bn and (−1)ⁿ(A + Bn) | Yes (recomputed) | Yes (excluded by invertibility, not described) | CONFIRMED |
| B14 Common phase; expectation values; POVMs | Yes | Yes | CONFIRMED |
| B15 Angular spectrum; k_z = √(k² − k⊥²) series | Yes | Yes | CONFIRMED |
| B16 G⁺(E) time form; G⁺(E; r) = −(m/(2πℏ²))e^{ikr}/r; G⁺(0; r) = −m/(2πℏ²r) | Yes (sign recomputed; consistent with Codex's ∫K dt = −im/(2πℏr), also recomputed) | Yes | CONFIRMED |

### 2.2 Second reply (version 0.3), B1 to B9 (items 1 to 47)

| Group | Items | Correct? | Absent? | Verdict |
|---|---|---|---|---|
| B1 What fixes the step table | 1–6 | Yes; item 6 recomputed: H = (ℏ/ε)Σ(θ_α + 2πn_α)P_α all give V | Yes; item 5 is a property of the document's own Level 1 table, true | CONFIRMED |
| B2 Action and path factors | 7–10 | Yes (Van Vleck form from memory) | Yes | CONFIRMED |
| B3 Infinite path sums | 11–15 | Yes; item 14's D = ℏ/(2m) recomputed | Yes | CONFIRMED |
| B4 Relativistic forms | 16–22 | Yes; item 17's L = −mc² + ½mv² + mv⁴/(8c²) + … and item 19's condition H² = m²c⁴ − ℏ²c²∇² recomputed | Yes | CONFIRMED |
| B5 Backward step in t | 23–27 | Yes | Items 24–27 absent; item 23 is present (Codex says so itself) | CONFIRMED |
| B6 Measurement and direction labels | 28–32 | Yes; item 30's ⅓\|Σ_d Ψ(b, d)\|² recomputed | Yes | CONFIRMED |
| B7 Real waves, phase, momentum | 33–39 | Yes; item 33's rotation, item 35's C′ = e^{−iE₀T/ℏ}C, item 39's E_h(k) = (2ℏ²/(mh²))sin²(kh/2) recomputed | Yes | CONFIRMED |
| B8 Time integrals and dimension | 40–42 | Yes; 2D −(1/(2πD))log(r/r₀) and 1D −\|x\|/(2D) recomputed; item 42's e^{±iπν/2}Γ(ν) recomputed | Yes | CONFIRMED |
| B9 Stability, phase, closed directions | 43–47 | Yes; item 45's invariant space checked on a 16-dimensional case (dimension 5 = 2·1 + 1·1 + 1·2) | Yes (v0.4's S18 DIFFERENCE says M18 does not show every trip table has product form, but the full invariant space is not in the document) | CONFIRMED |

---

## 3. Parts D (textbook statements used without attribution)

Reading of "uses" and "says so": CONFIRMED when the document uses the statement and names no source (for an identity the document proves, "uses" means it is proved there); PARTLY when the document names a source (Wen's paper through M3f, or Schrödinger's name) or when the row is only an overlap and the document does not use the textbook statement.

### 3.1 First reply (version 0.1)

| Row | Verdict | Note |
|---|---|---|
| Section 0, matrix product | CONFIRMED | Defined in section 0. |
| M1 ordered paths | CONFIRMED | The document's own DEFINITION; no source. |
| M2c, t_{k+1} > t_k | PARTLY | Level 1 is "the tested formula", tied to Wen in M3f; no textbook named. |
| M3a product of steps | PARTLY | M3f: "its equation (5) … which is M3a in Level 1" (Wen); Feynman not named. |
| M3b coherent sum | PARTLY | M3f: Wen's postulate I. |
| M3c Uⁿ | CONFIRMED | Proved in the document. |
| M3d Born odds | PARTLY | DEFINITION; M3f ties it to Wen's postulate I; Born not named. |
| M3e pair expansion | CONFIRMED | Proved. |
| M4 reversal number | PARTLY | Overlap only: the document defines it; it does not use the zig-zag sum. |
| M5a factor to the number of turns | PARTLY | Overlap only: DEFINITION. |
| M6 extended space | CONFIRMED | Proved; no source. |
| M7a–b round-trip factor | PARTLY | DEFINITION and a proved identity; no resonator statement used. |
| M7c geometric sum | CONFIRMED | Proved. |
| M7d Cψ = ψ | PARTLY | DEFINITION; no textbook statement used. |
| M7e spectral decomposition, mean ergodic theorem | CONFIRMED | Spectral theorem used unnamed; the finite form proved. |
| M8 evolution from a basis point | PARTLY | DEFINITION; the measurement postulate is not used. |
| M8a ψ₀ = δ | CONFIRMED | Proved from M3a. |
| M9.0 V = e^{−iHε/ℏ}, V†V = 1 | CONFIRMED | A hypothesis and a parenthesis; no source. |
| M9a cos identity | CONFIRMED | Proved. |
| M9c even part | CONFIRMED | Proved. |
| M10a ψ_k = K_kψ_{k−1} | PARTLY | Named "the Schrödinger wave in finite form". |
| M10b–c resolution of identity | CONFIRMED | Proved via M3c. |
| M11a composition | CONFIRMED | Proved via M2c and M10b. |
| M11c V⁻¹ = V† | PARTLY | The proof uses only that V is invertible (the document says so); the back step V⁻¹ is named a choice of the lead's. |
| M12a iℏψ′ = Hψ | PARTLY | A hypothesis of a conditional statement; "Schrödinger" is named in S12 and S13. |
| M12a–c normal modes | CONFIRMED | Proved. |
| M13a two data for one complex datum | CONFIRMED | Proved. |
| M13b angle of ψ | CONFIRMED | Used unnamed. |
| M14 2π/λ, kL, Fresnel phase | PARTLY | The Fresnel phase is quoted from Wen (M3f, M14); 2πL/λ is used unnamed. |
| M15a Gaussian kernel | PARTLY | Used only as an integrand; the document does not say it is the diffusion kernel. |
| M15b e^{imr²/(2ℏt)} | PARTLY | Used as an integrand; the DIFFERENCE ties the phases to "the tested formula". |

### 3.2 Second reply (version 0.3), D1

| Row | Verdict | Note |
|---|---|---|
| M3a | PARTLY | Wen, via M3f. |
| M3b | PARTLY | Wen's postulate I. |
| M3d | PARTLY | Wen's postulate I. |
| M7a z = 1 | PARTLY | DEFINITION only. |
| M8a | CONFIRMED | Proved. |
| M9.0 | CONFIRMED | As above. |
| M9a | CONFIRMED | Proved. |
| M10a | PARTLY | Schrödinger named. |
| M11c inverse propagation | PARTLY | Named the lead's choice; only invertibility used. |
| M12a | PARTLY | Hypothesis; Schrödinger named in the sentences. |
| M12b–c | CONFIRMED | Proved. |
| M13b | CONFIRMED | Used unnamed. |
| M13c bond current J | PARTLY | v0.4 states J as following from iℏψ′ = Hψ (derivation not written out); j is attributed as "the textbook's expression". |
| M14 | PARTLY | As above. |
| M15a | PARTLY | As above. |
| M15b | PARTLY | As above. |
| M16a inverse evolution | PARTLY | Only the algebra (V⁻¹)ⁿVⁿ = 1; no physical claim. |
| M18 composite systems | PARTLY | The Kronecker product is used; the composite-systems postulate is not. |
| M19a e^{2πiL/λ} | CONFIRMED | Used as a DEFINITION; no source. |

### 3.3 Second reply (version 0.3), D2 (mathematics used without naming the theorem)

All 23 rows CONFIRMED except one. Checked in particular: section 0's triangle condition is stated without proof and is true (if the sum round every triangle is 0, c_i(ω) = δ_i(ω, o) for a fixed o gives δ_i(ω′, ω) = c_i(ω′) − c_i(ω)); M10d's 2·C(13, 5) − 1 = 2,573 is stated without proof and is true (exhaustive enumeration of all 1,419,857 paths gave 2,573 with no turn in x; 1,419,857 − 2,573 = 1,417,284); M11c's binomial number is stated without proof and is true; M15a's d-dimensional formula and M15b's ∫₀^∞ s^(−1/2)e^{±is} ds = √π e^{±iπ/4} are stated without proof and are true. **PARTLY:** the M15a row's "fundamental solution of the Laplacian": the document uses only the Gamma integral, not that statement.

---

## 4. Parts A (mathematics with no textbook counterpart)

"CONFIRMED" means: no complete textbook counterpart, as Codex says. A nearest counterpart Codex did not name is given where I know one (all from memory).

### 4.1 First reply (version 0.1)

| Row | Verdict | Nearest counterpart Codex did not name |
|---|---|---|
| Section 0 | CONFIRMED | — |
| M2a | CONFIRMED | — |
| M2b | CONFIRMED | (Codex named the proper-time path integral.) |
| M4 | CONFIRMED | Persistent random walks (Goldstein 1951; Kac 1974, telegrapher's equation), the real-probability twin of the zig-zag sum; three-direction quantum walks with a rest direction (Inui and Konno 2005). |
| M5a | CONFIRMED | Persistent walks above; Gaveau, Jacobson, Kac and Schulman, Phys. Rev. Lett. 53, 419 (1984). |
| M5b | CONFIRMED | — |
| M6 | CONFIRMED | Three-direction quantum walks (a rest direction, not M6's "no move yet"). |
| M7d | CONFIRMED | Resonator self-consistency (Fox and Li 1961). |
| M8 | CONFIRMED | Pauli's argument that no self-adjoint time is conjugate to a Hamiltonian bounded below (Pauli, *Handbuch der Physik*, 1933 and 1958): textbook t is a parameter, not an outcome; this bears on "one point of x, y, z, t". |
| M9b | CONFIRMED | Two-point functions of a free real scalar that are even in t at fixed spatial momentum: the time-ordered one, e^{−iE\|t\|}/(2E), and Hadamard's function, cos(Et)/E. |
| M9c | CONFIRMED | The Cauchy solution cos(Ht/ℏ)φ(0) of ℏ²φ″ = −H²φ with φ′(0) = 0; Hadamard's function. |
| M10d | CONFIRMED | (Pure arithmetic.) |
| M11b | CONFIRMED | — |
| M11c | CONFIRMED | (Codex named Feynman's clock.) |
| M12a–c | CONFIRMED | Schrödinger, Ann. Phys. 81, 109 (1926), paper IV: a real equation second order in t, equal to ℏ²φ″ = −H²φ for a potential constant in t, written before the complex first-order one; Stueckelberg's quantum theory on a real space (1960). |
| M13a–b | CONFIRMED | Re ψ and Im ψ as conjugate variables of a classical Hamiltonian system (Strocchi, Rev. Mod. Phys. 38, 36 (1966); Heslot, Phys. Rev. D 31, 1341 (1985)); for real H, ℏ(Re ψ)′ = H·Im ψ, which is M13a. |
| M13c | CONFIRMED | — |

### 4.2 Second reply (version 0.3)

| Row | Verdict | Note |
|---|---|---|
| §0 (one table) | CONFIRMED | — |
| §0 (displacements without values) | CONFIRMED | (Codex named lattice connections.) |
| M2b | CONFIRMED | — |
| M4 | CONFIRMED | As in 4.1. |
| M5a | CONFIRMED | As in 4.1. |
| M5b | CONFIRMED | — |
| M6 (three parts) | CONFIRMED | As in 4.1. |
| M6 (coherent sum) | CONFIRMED | The zig-zag sum does the opposite: \|ψ₊\|² + \|ψ₋\|². |
| M7a | CONFIRMED | Bohr–Sommerfeld and Einstein–Brillouin–Keller closure of a periodic orbit's phase, with the Maslov index; Gutzwiller's trace formula sums the repetitions r of a periodic orbit with phase r(S/ℏ − μπ/2), the counterpart of M7b–c (Gutzwiller, J. Math. Phys. 12, 343 (1971)). The textbook has a Maslov phase and a factor that changes with r; M7a–c do not. |
| M7d | CONFIRMED | — |
| M8 (collapse) | CONFIRMED | Pauli, as in 4.1. |
| M8 (post-collapse amplitude) | CONFIRMED | — |
| M9a | CONFIRMED | Hadamard's function cos(E_p t)/E_p is exactly an equal-size, same-sign sum of e^{−iEt} and e^{+iEt}; Wheeler and Feynman's ½(retarded + advanced) is also real and even in t but has the factor sin(E\|t\|)/(2E), not cos (checked). |
| M9b | CONFIRMED | As in 4.1. |
| M9c | CONFIRMED | As in 4.1. |
| M11b | CONFIRMED | — |
| M11c (walk) | CONFIRMED | — |
| M11c (envelope times V^j) | CONFIRMED | — |
| M12a–c | CONFIRMED | As in 4.1. |
| M13a–b | CONFIRMED | As in 4.1. |
| M13c | CONFIRMED | — |
| M15a–b | CONFIRMED | Lattice Green functions of random walks in three dimensions, which fall as 1/r at large r (Spitzer, *Principles of Random Walk*, 1964); not exact at finite r. |
| M16b | PARTLY | The time-ordered two-point function's negative-time factor e^{−iE\|t\|} is the same factor per step as forward: a textbook object of M16b's form (section 1.7). |
| M17a | PARTLY | Written for v0.3's "Pψ ≠ 0"; v0.4's Cψ = ψ is the fixed-vector condition, whose counterpart Codex itself names under M7d. |
| M17b | PARTLY | Out of date: v0.4's M17b does not make vanishing averages the criterion; stability is Cψ = ψ. |
| M18 | PARTLY | The conical-intersection pairing (section 1.8) gives a part with −1 per loop a compulsory partner with −1: M18's form at k = 2. Two spin-½ parts together, (−1)(−1) = 1 under a 2π rotation, are another instance. |
| M19a | CONFIRMED | — |
| M19b | CONFIRMED | Born–von Kármán conditions over N cells make the Bloch factor per cell an Nth root of unity; twisted conditions with θ/(2π) rational; spin ½ (k = 2). None makes every rational multiple of L available. |

---

## 5. What Codex got wrong

No error of mathematics was found in any formula of Codex's that I recomputed: the v0.1 and v0.3 M11c values (T₂, P(0) = 2|τ|²/(1 + 2|τ|²), T_N(j; conj τ) = conj T_N(j; τ)); C3, C5, C6; M13c's two strengths and its "twice" instance; M14's identity Δx²/(2Δz) − (L − Δz) = Δx⁴/(2Δz(L + Δz)²) and the bound 3.33876103938048 × 10⁻¹² m (exact for the printed inputs: 5094545043/1525878906250000000000 m); M10c's 41209/13250000, |G₂| = 15.56377124513449086635300692042186722848… and 1/|G₂|² = 0.004128291183523986138995590086680623227996… (40 digits; Codex's digits agree as far as they go); M15b's coefficient and the full-prefactor value −im/(2πℏr); B6, B13, B16; v0.3 B1.6, B4.17, B4.19, B7.33, B7.35, B7.39, B8.41, B8.42, B9.45, B9.46; M19a's λ_j = 2πL/(θ + 2πj); M19b's least number of trips p.

What is wrong or out of place:

1. v0.1 B9.1 (inverse evolution) is listed under "textbook statements absent from the document"; it is present in M11c, and in v0.4 in M16a.
2. v0.1 B7 gives the series domain as |p| < mc; the series also converges at |p| = mc. Minor.
3. Several D rows (v0.1 M4, M5a, M7a–b, M7d, M8; v0.3 M7a, M16a, M18) are overlaps, not uses; several (M2c, M3a, M3b, M3d, M10a, M12a, M14) are attributed in the document, to Wen through M3f or by Schrödinger's name. Codex says in its own preamble that overlap does not show a source; the table heading claims more than its rows carry.
4. v0.1 D, M11c: "V⁻¹ = V†" is not used; the proof uses only that V is invertible.
5. v0.3 D2, M15a: "the fundamental solution of the Laplacian" is not used by the document.
6. The textbook sides of v0.3's C3 rows for M16b (inverse evolution only) and M19b (single-valued scalar only) are incomplete: Codex's own v0.1 C6 has the textbook's same-factor back step, and its own v0.3 B9.46 has twisted conditions. The two replies put the textbook on opposite sides of the back step without saying so. These incompletions pass into the candidates file's C7 and C8.
7. v0.3's M2b verdict (SILENT) differs from v0.1's (AGREES IN A SPECIAL CASE) for the same mathematics. Both readings can be defended; the inconsistency is not explained.
8. Out of date only (not errors when written): v0.1 B11 (now in v0.4's M13c); v0.3's M17a block, its C3 row on M17a, and its A rows on M17a and M17b (written for "Pψ ≠ 0").

In the candidates file (not Codex): C4's "the textbook's: (none)"; C7's attribution to the author's answers, which the v0.4 document does not carry; the incomplete textbook sides of C7 and C8; and the two left-out rows L1 and L2.

---

## 6. What Codex missed (differences from textbook physics that neither reply lists)

**6.1 The textbook has M16b's back step.** At fixed spatial momentum, the time-ordered two-point function of a free real scalar is e^{−iE|t|}/(2E) (ℏ = c = 1): its value at −nε carries the nth power of the forward factor, which is M16b's "step back is the same table V", and it is the same at −nε as at +nε, which is M9b's "standing in t about step 0". The forward-only family is standing only when V²ψ₀ = ψ₀ (M9c); this textbook family is standing for every momentum. It is not a product of step tables, and the textbook does not call it a back step. Codex v0.1 C6 has the factor; neither reply connects it to M16b or M9b.

**6.2 The zero of energy.** In the nonrelativistic textbook, H → H + E₀·1 changes ψ only by the common phase e^{−iE₀t/ℏ} and changes no observation (Griffiths and Schroeter, Problem 1.8, from memory). Three pieces of the document change with E₀:
- the two-way family of M9a and M9c: with V = diag(1, e^{−iπ/2}) and ψ₀ = (1, 1)/√2, the odds of M3d at n = 1 are (1, 0); with E₀ε/ℏ = π/2 they are (0, 1). The forward-only odds are (½, ½) in both cases (computed);
- the real wave of M12: φ = 2 cos(Et/ℏ) becomes 2 cos((E + E₀)t/ℏ), and its equation becomes ℏ²φ″ = −(H + E₀)²φ;
- the trip test of M16b and M17a for a trip in t: C = V^(2n) becomes e^{−2inE₀ε/ℏ}V^(2n), so the waves that pass change.

The relativistic textbook fixes the zero of energy (E² = p²c² + m²c⁴; for Klein–Gordon, ω² = c²k² + m²c⁴/ℏ²), so there the absolute frequency is part of the equation. Codex's v0.3 B7.35 notes this for M7d and M17a only.

**6.3 M11c's table in t does not keep the total, for any τ.** For unitary V, G₁ = ½V at j = 1 and ½V⁻¹ at j = −1, so the total after one step is ¼ + ¼ = ½ of the start for every τ (no turn is possible in one step). For τ = 1 the total after N steps is Σ_j |2^(−N)C(N, (N + j)/2)|² = C(2N, N)/4^N: exactly 1/2, 3/8, 5/16, 35/128, 63/256, 231/1024 for N = 1 to 6 (computed exactly; the M11c factorisation was also checked numerically to 1.1 × 10⁻¹⁶ for τ = 1, −1, 0.3 + 0.7i, −2 at N = 4). C(2N, N)/4^N tends to 0; its ratio to 1/√(πN) tends to 1 as N → ∞. With τ = 1 and V unitary, the M11c table is Hermitian (½V forward, ½V† back), and it is ½ times the clock matrix of Feynman's *Quantum Mechanical Computers* (Found. Phys. 16, 507 (1986)). Feynman uses that matrix as a Hamiltonian, with evolution e^{−iAt/ℏ}, which keeps the total; the document takes its powers, which do not.

**6.4 The odds over events, and t as an outcome.** With t a coordinate of Ω (Level 2, Level 3, M11c), M3d's P_n(b | a) is a distribution over events (place and t) at a fixed path index n. The textbook's Born odds are over places at a fixed t, normalised at every t, and t is a parameter, not an outcome (Pauli's argument, section 4.1). M8's "a collapse is one point of x, y, z, t" puts a value of t in the outcome; the textbook has no such outcome except through POVMs for times of arrival. Codex's v0.1 M11c block and its Appendix D note the enlarged-space normalisation; neither reply lists the difference.

**6.5 Parts that close over two turns (C8, M18, M19b).** These are textbook and observed: a spin-½ state picks up −1 per 2π rotation (neutron interferometry, 1975), and at conical intersections a part with −1 per loop is paired with a second part with −1 (section 1.8), which is M18's form at k = 2. Single-valuedness in the textbook applies to the whole wave, and for a scalar wave of position to every loop of configuration space, including a loop on which one part moves alone. M18's trip moves both parts at once. Whether the document's parts A and B are positions on the same closed direction is not stated in the document, so which form of single-valuedness applies is not fixed by it.

**6.6 The real wave and the common phase.** The rotation φ → φ cos α − χ sin α is in both replies. Its consequences are not: the document's own two waves 2 cos(Et/ℏ) and 2 sin(Et/ℏ) are one textbook state; and M9b's "same at −t as at t" holds for the M12 wave exactly when H·Im ψ(0) = 0 (section 1.4). For invertible H, the standing-in-t condition therefore fixes the common phase of ψ up to a sign, which the textbook says is not observable. It also depends on the choice of the origin of t ("about step 0").

**6.7 The zig-zag path sum, exactly.** Feynman and Hibbs, Problem 2-6 (from memory): a particle moves at speed c in one direction of space, a step of time ε each step, t only forward; a path with R corners gets (iε)^R in units ℏ = m = c = 1, that is (iεmc²/ℏ)^R, and a straight step gets 1. The kernel is a 2 × 2 matrix sorted by the first and last direction; the density is |ψ₊|² + |ψ₋|². At finite ε that step does not keep the total: the direction matrix [[1, iε], [iε, 1]] has eigenvalues 1 ± iε, of size √(1 + ε²) (computed: 1.0012492197250393 at ε = 0.05). The 1 + 1 Dirac kernel comes only in the limit ε → 0 at fixed t. The exactly norm-keeping step e^{−iσ_x mc²ε/ℏ} has straight factor cos(mc²ε/ℏ) and turn factor −i sin(mc²ε/ℏ), a ratio of −i tan(mc²ε/ℏ) per turn (computed: −0.05004170837553879i at mc²ε/ℏ = 0.05); the sign of i depends on the convention. Against M5a: the textbook factor is fixed by m and goes to 0 with ε, while M5a's τ is a free constant; there is no τ_t; there is no "no move yet" part; and the parts are not added before squaring. Codex has the factor and the unitary coin; it does not give the 2 × 2 structure, the loss of norm at finite ε, or the dependence on ε.

**6.8 The two-way family has textbook counterparts (M9a, M9c).** These are the Cauchy solution of the second-order equation and Hadamard's function (sections 1.3 and 4.2). For the second-order equation the kept quantity is ‖φ‖² + ‖ℏH⁻¹φ′‖², not ‖φ‖². The Klein–Gordon conserved quantity i(φ*φ̇ − φ̇*φ) is identically zero for every real φ: a real wave carries none of it (Peskin and Schroeder, chapter 2, from memory).

**6.9 Earlier counterparts for M12 and M13** (section 4.1): Schrödinger's 1926 real equation second order in t, and Re ψ and Im ψ as conjugate variables.

**6.10 Repetitions of a closed path (M7a–c)** have a counterpart in Gutzwiller's sum over repetitions of periodic orbits, with a Maslov phase and an amplitude that changes with r (section 4.2).

---

## 7. What I did not read, and what I could not check

**Not read.**
- First reply, item blocks M3b to M3e (lines 251–405) and M7a to M7e (lines 659–874).
- Second reply, item blocks M1 and M2a (lines 60–139), M3a to M3e (lines 222–382), the end of M7b and M7c (lines 712–744), M10b to M10e (lines 1169–1343), and M14 to M15b (lines 1972–2182).

All of these carry the verdict AGREES. Everything else in both replies was read, including parts A, B, C and D and every block whose verdict is not a plain AGREES. Also not read: the MESSAGE files (Codex's briefs), the REPLY_check_math files, the Lean file, the Wen and Bach sources, and the versions 0.1 to 0.3 of the document, except the M11c to M13c passage of version 0.3 (read to confirm the two corrected clauses).

**Could not check.**
- Every textbook place (chapter, problem and equation numbers, paper citations), mine and Codex's: no web and no books here. They are marked "from memory" and are not verified.
- In particular I am confident of, but have not verified, the sign convention and the four-kernel form of Feynman and Hibbs, Problem 2-6.
- The author's messages msg_2149, msg_2153 and msg_2154, which the candidates file and `premise.json` cite for M16b and for C7 and C8: not in the files given.
- Wen's printed numbers (M3f).

**Scope.** No item or boundary checked here contains a premise of general relativity. I did not look further for one.
