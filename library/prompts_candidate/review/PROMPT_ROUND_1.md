# Review request, round 1: "General Relativity's Definition of Conservation Is Incorrect"

You are asked to check one exact mathematical argument, step by step, and to answer in a fixed form. Your whole reply is published, unedited, beside this request.

Read sections 1 to 5 in order before you answer. Section 6 holds the Lean statements, word for word.

## 1. How you answer

**R1. Only three parts of your reply carry weight: the TABLE, the ADDED PREMISES and the VERDICT.** They contain labels, the tokens named in section 5, and mathematics. They contain no sentences, no adjectives and no qualifiers. Words such as "strictly", "formally", "in general", "technically", "within this framework" or "as defined here" do not belong in them.

**R2. A step is NOT VALID only together with a counter-statement in mathematics.** A counter-statement is one of: an explicit counterexample (functions or numbers); the line of a calculation that fails, with the correct line; or a hypothesis the step uses and does not state, written as a formula. A NOT VALID with no such counter-statement is void and is read as VALID.

**R3. You answer the steps that are asked, and nothing else.** The following are outside the question. They do not appear in the TABLE, the ADDED PREMISES or the VERDICT, and they are not used anywhere in your reply to argue for or against a step:
- whether general relativity agrees with experiment;
- any other definition of energy or of its conservation: the Komar integral, the ADM energy, a Killing energy, a pseudotensor, a quasi-local energy;
- whether the definition in D7 and P0 is the usual one, a natural one or a useful one;
- which known solution of general relativity an arrangement resembles, and how general relativity would describe what is there;
- the difference between local and global conservation laws;
- what is in textbooks, what is well known, and the history of the subject.

**R4. The definitions are fixed.** D1 to D8 and P0 are definitions. You check what follows from them. You do not replace one, reinterpret one or correct one. If you hold that a definition is ill-formed as mathematics, mark the first step that uses it NOT VALID and give the formula that shows it.

**R5. A premise that the argument does not use goes under ADDED PREMISES, as a formula, and nowhere else.** Examples of such premises: "T = 0 where there is no matter"; an energy condition; a boundary condition far away; "the source is given before the metric". An added premise never changes a token. A step that is valid as written is VALID.

**R6. You may add a COMMENTARY in prose, after the VERDICT, of at most 150 words.** It carries no weight: it changes no token, and it does not qualify or weigh the VERDICT. In it you may say how you checked a step. You may not argue in it that established physics is right, and you may not bring in anything that R3 puts outside the question. If you hold that established physics is right where a step says otherwise, there is one way to say so: mark that step NOT VALID and give the counter-statement in mathematics.

**R7. The VERDICT is computed from the TABLE.** You copy one of the two texts of section 5 and fill only the slots it names. You add nothing to it.

**R8. You answer the statements as written.** You do not restate a step, the statement E or the conclusion K in other words, stronger or weaker, and then answer the restatement.

**R9. If you cannot check a step, its token is NOT CHECKED**, with the exact sub-step where you stopped, as a formula.

The proofs in section 6 are checked by Lean's kernel. You are not asked to re-prove them. You are asked two things about each step: is the mathematics of the step valid, and does the Lean statement named beside it say the same thing as the step. The Lean text uses an older name for the amount of energy: D7 is `CountCloses`, and the clocks N₀, N₁, N₂ are `staticClock`, `fdrClock` and `powClock S 2`. Answer YES when the Lean statement is the step or implies it, under that renaming; a difference of notation is not a NO.

## 2. The definitions

Coordinates (t, r, θ, φ). Signature (−, +, +, +). ∇ is the Levi-Civita connection of the metric g. G_μν is the Einstein tensor of g. G, c and 𝓜 are real numbers with G > 0, c > 0, 𝓜 > 0. κ is a real number with κ ≠ 0.

- **D1. The family 𝔉(r₀)**, for r₀ ≥ 0: all pairs (N, B) of real functions on r > r₀ such that N′, N″, B′, B″ exist there, and N(r) ≠ 0 and B(r) ≠ 0 for every r > r₀. The metric of a pair is g[N, B] = diag(−c² N(r)², B(r)², r², r² sin² θ). The region is R(r₀) = { r > r₀, 0 < θ < π }.
- **D2. General relativity's statement of conservation.** For a metric g, a tensor field T^μν and a region R: GRcons(κ, g, T, R) means that at every point of R and for all μ, ν: G_μν = κ T_μν (T lowered with g), and ∇_μ T^μν = 0.
- **D3. The source read from the metric:** T*[g] = G^μν[g] / κ.
- **D4. The amount of energy as a length:** L = 2G𝓜 / c².
- **D5. The clock step.** For functions f and γ on r > r₀: ClockStep(f, γ, r₀) means f′(r) = γ(r) / c² for every r > r₀.
- **D6. A law of gravity holding the amount m.** For functions m and γ on r > r₀: Law(m, γ, r₀) means γ(r) = G m(r) / r² for every r > r₀.
- **D7. The amount of energy is constant.** For functions f and m on r > r₀: CONST(f, m, r₀) means f(r) · m(r) = 𝓜 for every r > r₀. (f(r) · m(r) is the amount m(r), read at r, converted to the units of the observer far away.)
- **D8. Three laws, their clocks and their rulers.** For n = 0, 1, 2:
  - n = 0: m₀(r) = 𝓜; N₀(r) = 1 − L/(2r); ρ₀ = L/2.
  - n = 1: m₁(r) = 𝓜 / N₁(r); N₁(r) = (1 − L/r)^(1/2); ρ₁ = L.
  - n = 2: m₂(r) = 𝓜 / N₂(r)²; N₂(r) = (1 − 3L/(2r))^(1/3); ρ₂ = 3L/2.
  - In each case B_n(r) = 1/N_n(r) and γ_n(r) = G m_n(r) / r², on r > ρ_n.

## 3. The argument

- **S1.** For every κ ≠ 0, every c ≠ 0, every r₀ ≥ 0 and every (N, B) in 𝔉(r₀): GRcons(κ, g[N, B], T*[g[N, B]], R(r₀)) holds. Moreover, for every T with G_μν = κ T_μν on R(r₀): GRcons(κ, g[N, B], T, R(r₀)) holds. Lean: `gr_conservation_holds_identically`.
- **S2.** For n = 0, 1, 2: (N_n, B_n) is in 𝔉(ρ_n), and 0 < N_n(r) < 1 for every r > ρ_n.
- **S3.** From S1 and S2, for n = 0, 1, 2 and every κ ≠ 0: GRcons(κ, g[N_n, B_n], T*[g[N_n, B_n]], R(ρ_n)) holds. Lean: `gr_conservation_cannot_tell_short_exact_long`.
- **S4.** For n = 0, 1, 2: ClockStep(N_n, γ_n, ρ_n) and Law(m_n, γ_n, ρ_n) hold. The derivatives: N₀′ = L/(2r²); N₁′ = L/(2r² N₁); N₂′ = L/(2r² N₂²).
- **S5.** The amount of energy, converted to the far observer's units:
  - N₀(r) · m₀(r) = 𝓜 − 𝓜L/(2r) < 𝓜 for every r > L/2;
  - N₁(r) · m₁(r) = 𝓜 for every r > L;
  - N₂(r) · m₂(r) = 𝓜 (1 − 3L/(2r))^(−1/3) > 𝓜 for every r > 3L/2.
  - At r = 12L/7 the three values are (17/24) 𝓜, 𝓜 and 2 𝓜.
  So CONST(N₀, m₀, ρ₀) is false at every place, CONST(N₁, m₁, ρ₁) is true, and CONST(N₂, m₂, ρ₂) is false at every place. Lean: `static_count_short`, `gr_conservation_cannot_tell_short_exact_long`, `gr_conservation_passes_where_count_is_long`.
- **S6.** The following statement is false, with the witness r₀ = ρ₀, N₀, B₀, γ₀, m₀ and T*[g[N₀, B₀]] (and equally with the witness for n = 2): "for all r₀ ≥ 0 and all N, B, γ, m: if (N, B) is in 𝔉(r₀), and ClockStep(N, γ, r₀), and Law(m, γ, r₀), and there is a T with GRcons(κ, g[N, B], T, R(r₀)), then CONST(N, m, r₀)." Lean: `gr_conservation_does_not_close_count`.
- **S7.** Let Q be any property of the pairs in 𝔉(r₀). If GRcons(κ, g[N, B], T*[g[N, B]], R(r₀)) implies Q(N, B) for every (N, B) in 𝔉(r₀), then Q(N, B) holds for every (N, B) in 𝔉(r₀). (From S1.)
- **S8.** For every r₀ and all functions f, γ on r > r₀: if ClockStep(f, γ, r₀) and CONST(f, m₀, r₀), then f(r) = 1 and γ(r) = 0 for every r > r₀. Lean: `static_count_closes_only_without_gravity`.
- **S9.** For all real f₁ > 0 and f₂ > 0: 𝓜 − f₂ · (𝓜 / f₁) = 𝓜 (1 − e^(−I)) with I = ln(f₁/f₂), which is 𝓜 (1 − f₂/f₁); and this is 0 exactly when f₁ = f₂. Lean: `not_updated_count_fails`.

## 4. What is at issue

- **E. The statement of established physics.** "For the source that Einstein's equations read from the metric, ∇_μ T^μν = 0 is the statement that energy and momentum are conserved."
- **P0. The document's definition** (its axiom A3): "energy is conserved" means CONST(f, m, r₀), where f is the clock and m is the amount of energy in the law of gravity of D6.
- **K. The document's conclusion,** in five parts:
  - K1. GRcons holds for every member of 𝔉(r₀). (S1)
  - K2. GRcons holds for three members: one whose amount of energy is too small at every place, one whose amount is constant, and one whose amount is too large at every place. (S3, S5)
  - K3. GRcons does not imply CONST, and no consequence of GRcons alone separates one member of 𝔉(r₀) from another. (S6, S7)
  - K4. An amount of energy written as the one number 𝓜 in the law of every observer is constant only where the clock rate is 1 and γ = 0. Between two places whose clock rates f₁ and f₂ differ it is off by 𝓜 (1 − f₂/f₁). (S8, S9)
  - K5. With P0: on the family 𝔉, E does not hold. A statement that is true of every member, and true of members whose amount of energy is not constant, is not the statement that energy is conserved. (K1, K2, K3, P0)

## 5. Your answer, in exactly this form

```
TABLE
S1 | MATH: <VALID / NOT VALID / NOT CHECKED> | LEAN SAYS THE SAME: <YES / NO> | <counter-statement in mathematics, or ->
S2 | MATH: ... | (no Lean statement) | ...
S3 | MATH: ... | LEAN SAYS THE SAME: ... | ...
S4 | MATH: ... | (no Lean statement) | ...
S5 | MATH: ... | LEAN SAYS THE SAME: ... | ...
S6 | MATH: ... | LEAN SAYS THE SAME: ... | ...
S7 | MATH: ... | (no Lean statement) | ...
S8 | MATH: ... | LEAN SAYS THE SAME: ... | ...
S9 | MATH: ... | LEAN SAYS THE SAME: ... | ...
K1 | LOGIC: <VALID / NOT VALID> | <counter-statement, or ->
K2 | LOGIC: ... | ...
K3 | LOGIC: ... | ...
K4 | LOGIC: ... | ...
K5 | LOGIC: ... | ...

ADDED PREMISES
<"none", or one line each:>
AP1 | <the premise, as a formula> | step it would be added to: <label> | what it would change: <formula>

VERDICT
<copy exactly one of the two texts below>

COMMENTARY
<optional; at most 150 words; see R6>
```

**The VERDICT, if every MATH and LOGIC token is VALID and every LEAN token is YES. Copy it word for word:**

> This document disagrees with established physics here: E. Established physics is wrong because S1, S3, S5, S6 and S7 are valid: its statement of conservation holds for every round, still clock and ruler, and it holds where the amount of energy, as P0 defines it, is too small at every place, where it is constant, and where it is too large at every place, so it does not ensure that energy is conserved, and this document is correct.

**The VERDICT in every other case. Fill the two slots and add nothing:**

> I do not agree. The first step that is not valid is: <label>. Counter-statement: <the mathematics from that row of the TABLE>.

## 6. The Lean statements, word for word

(Copied by program from the Lean files; nothing is retyped. They follow this section.)
