# R276 MEMBER-TWISTED: the function card

Written by PRE-PROOF-GATE-W1, Sun Dec  6 16:54:34 PST 2026 (by `date`; the 2026 Laptop), from `reviews/MIN-CHAIN-BATCH-B.json` (verdict WRITE) and the gate `specs/PRE_PROOF_GATE.md`. One card per statement: a later run updates this file in place and says what changed. The prover and the Lean writer start FROM this card: its pseudo code goes, word for word, into the theorem's docstring above the statement, and the proof follows its steps; a step that cannot be followed is reported against the card (msg_1463).

**Gate verdict: GO** (POSSIBLE). Order: after R271's GEN-PARSEVAL. Does not wait on DT-3.

- **Name:** twisted_isMember (proposed)
- **Root and file:** ROOT-L; the same file as R265
- **Inputs (hypotheses, labelled):**
  - V, b, coeff, speed, size > 0, any θ₀ (MATH)
  - circleForm b true ... : φ(θ + 2π) = −φ(θ), modes √2·cos((n + ½)(θ − θ₀))·b_i, √2·sin((n + ½)(θ − θ₀))·b_i, λ = (n + ½)² (DEFINITION, frozen)
- **Output:** (circleForm b true coeff speed size θ₀ hc hs hr turn).IsMember
- **Anchor:** Mathematics; K_C (A2, registry 1.2).

## Pseudo code (numbered steps: include / call / step / GAP)

1. include FreezeGeoDefs (docs/object-geometry/derive/FreezeGeoDefs.lean, frozen: QuadraticForm, IsSpectral, ModesComplete, IsMember, the constructors); Patterns/Analysis/Colour.lean (harmonic_twisted_iff:82, twisted_reconstruction:164).
2. IsSpectral: as R273 with m = n + ½; the end terms of the integration by parts cancel because ⟨mode′, ψ⟩ is 2π-periodic (a product of two sign-reversing functions); call twisted_spectrum (Patterns/Analysis/Spectra.lean:323) for the eigen equation.
3. ModesComplete (a): for g_i = ⟪b_i, φ⟫, h_i(θ) := e^(iθ/2)·g_i(θ) is 2π-periodic; call hasSum_sq_fourierCoeffOn (Mathlib) on h_i: its coefficients are those of g_i against e^(i(n − ½)θ); pair n − ½ with −(n − ½) for real g_i into the cos and sin modes (as R265's step (a)).
4. ModesComplete (b): call fourierCoeffOn_of_hasDerivAt (Mathlib) on h_i (h_i(2π) = h_i(0)); h_i′ = e^(iθ/2)(g_i′ + (i/2)g_i), so the coefficients of g_i′ against e^(i(n − ½)θ) are i(n − ½) times those of g_i; Parseval for e^(iθ/2)·g_i′ (periodic, continuous).
5. call GEN-PARSEVAL (card R271); twisted_reconstruction as a cross-check of the coefficient map.

**Mathlib lemmas:** Found: hasSum_sq_fourierCoeffOn, fourierCoeffOn_of_hasDerivAt. Gap: none.

**Test case (is it possible to do; how to tell that it worked):** Possible; a single half-whole mode gives one term (pair 1, energy (n + ½)²).

**SPEC card:** No SPEC card. The register's route ('completeness through space-colour c2, conditional on file', and the audit's 'waits on DT-3 (R485)') is replaced by the direct route: DT-3 asks whether every physical wave is a finite sum of modes, which is the use beyond the C¹ core, not this statement on the core.

## The eight checks

| Check | Result | Reason |
|---|---|---|
| 1 Questions answered | PASS | DT-3 (R485) is not a premise of the statement on the core. |
| 2 General | PASS | Every V, b, constant, phase. |
| 3 On the chain | PASS | object-geometry 2.5, 3.5 (audit). |
| 4 Not already proved | PASS | No statement on file gives it: searched by name in the patterns and gemini roots (find_frag.py, find_decls.py in this run's work folder) and plan/FROZEN.json; the audit's ONE-LINE / ALREADY search re-confirmed. |
| 5 Anchor | PASS | Mathematics; A2. |
| 6 Function card | PASS | Written here. |
| 7 A good chance it works | PASS | POSSIBLE: the half-whole reindexing is new work, size M. |
| 8 Not weaker, not one objection | PASS | Carries the membership claimed. |
